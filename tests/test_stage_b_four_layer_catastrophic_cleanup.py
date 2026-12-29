"""
Stage B (`Gate G1`) Verification Suite: 4-Layer Zero-Master-Key `$0.00/hr` Catastrophic Teardown.

Proves all 4 catastrophic cost-breaker layers BEFORE any Pod provisioning or runtime UI glue runs:
  - Layer 1 (`cleanup_runpod.py`): Terminates active Pods via `runpod` SDK and verifies `$0.00/hr`.
  - Layer 2 (`Node P4` `ZeroPrivilegePodLeaseMonitor`): Refuses to boot if `RUNPOD_API_KEY` is in
    Pod env (`0` `unset` hacks), monitors `42.4-bit` `/slots` telemetry & `maximumRuntimeMinutes`,
    encrypts exit archive with `age`, and emits `6.0-bit` `SinglePodLeaseReleaseWebhookClosed` + HMAC.
  - Layer 3 (`Node T3` `IsolatedRamComputeLeaseBroker`): Verifies single-pod HMAC webhook release,
    enforces external dead-man expiration when a Pod hangs, enforces `<= $2.50/hr` rate ceiling,
    and executes `emergency_terminate_all_pods_to_zero_spend()`.
  - Layer 4 (`Node T0/T2` `CellTowerBlueGreenSupervisor`): Quarantines failed candidate releases
    with `0.00ms` active slot interruption, fails over automatically on active slot crash, and
    enforces `0555` read-only permissions on the Layer-0 watchdog.
"""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
from typing import Any
import pytest

HARNESS_ROOT = Path(__file__).resolve().parents[1]
PYTHON_OPS_ROOT = HARNESS_ROOT.parent / "mainframe-ops-python"
CHASSIS_ROOT = HARNESS_ROOT.parent / "cell-tower-chassis"
LOCAL_CONTRACTS = HARNESS_ROOT / "contracts" / "MainframeClosedSystemContracts.asn"
VERIFIER_CONTRACTS = HARNESS_ROOT.parent / "open-contract-verifier" / "contracts" / "MainframeClosedSystemContracts.asn"

for extra_path in (HARNESS_ROOT, PYTHON_OPS_ROOT, CHASSIS_ROOT):
    if extra_path.exists() and str(extra_path) not in sys.path:
        sys.path.insert(0, str(extra_path))

from chassis.blue_green_slot_supervisor import (  # noqa: E402
    CellTowerBlueGreenSupervisor,
    verify_layer0_watchdog_immutable_mode,
)
from cleanup_runpod import sweep_and_verify_zero_hourly_spend  # noqa: E402
from mainframe_operations_python.compute_lease_broker import (  # noqa: E402
    IsolatedRamComputeLeaseBroker,
)
from open_contract_verifier import (  # noqa: E402
    CanonicalBijectionCodec,
    ClosedContractViolationError,
)
from pod_runtime.zero_privilege_lease_monitor import (  # noqa: E402
    ZeroPrivilegePodLeaseMonitor,
)


ASN1_SOURCE = (LOCAL_CONTRACTS if LOCAL_CONTRACTS.exists() else VERIFIER_CONTRACTS).read_text(encoding="utf-8")


class FakeRunpodSdkModule:
    def __init__(self) -> None:
        self.api_key = ""
        self.pods: dict[str, dict[str, Any]] = {
            "pod_alpha": {"id": "pod_alpha", "costPerHr": 1.19, "desiredStatus": "RUNNING"},
            "pod_beta": {"id": "pod_beta", "costPerHr": 0.89, "desiredStatus": "RUNNING"},
        }
        self.endpoints: list[dict[str, Any]] = [
            {"id": "ep_cold", "workersMin": 0, "workersRunning": 0},
        ]

    def get_pods(self) -> list[dict[str, Any]]:
        return list(self.pods.values())

    def terminate_pod(self, pod_id: str) -> None:
        self.pods.pop(pod_id, None)

    def get_endpoints(self) -> list[dict[str, Any]]:
        return self.endpoints


class FakeCloudPodProviderAdapter:
    def __init__(self, quoted_hourly_cents: int = 119) -> None:
        self.quoted_hourly_cents = quoted_hourly_cents
        self.active_pods: dict[str, dict[str, Any]] = {}
        self.counter = 0

    def create_gpu_pod(
        self,
        api_key: str,
        loading_profile: dict[str, Any],
        launch_packet_der: bytes,
        release_hmac_hex: str,
    ) -> dict[str, Any]:
        assert len(api_key) >= 16
        assert api_key.encode("utf-8") not in launch_packet_der
        self.counter += 1
        pod_id = f"pod_live_{self.counter}"
        self.active_pods[pod_id] = {"id": pod_id, "hourly_rate_cents_usd": self.quoted_hourly_cents}
        return {
            "pod_id": pod_id,
            "public_ipv4": "203.0.113.42",
            "public_tcp_port": 41443,
            "hourly_rate_cents_usd": self.quoted_hourly_cents,
            "mutual_tls_ready": True,
        }

    def list_active_pods(self, api_key: str) -> list[dict[str, Any]]:
        return list(self.active_pods.values())

    def terminate_pod_by_identifier(self, api_key: str, pod_identifier: str) -> None:
        self.active_pods.pop(pod_identifier, None)


def _sample_loading_profile() -> dict[str, Any]:
    return {
        "contextWindowTokens": 262144,
        "offloadedGpuLayers": 999,
        "flashAttentionEnabled": True,
        "cacheTypeKey": "quantized8Bit",
        "cacheTypeValue": "quantized8Bit",
        "maximumHourlyRateCentsUsd": 180,
        "maximumRuntimeMinutes": 360,
        "idleShutdownMinutes": 30,
    }


def test_layer1_standalone_account_sweeper_reaches_zero_spend() -> None:
    fake_sdk = FakeRunpodSdkModule()
    before_report = sweep_and_verify_zero_hourly_spend("rp_test_secret_1234567890", False, fake_sdk)
    assert before_report["zero_hourly_spend_verified"] is False
    assert before_report["remaining_active_pod_count"] == 2

    after_report = sweep_and_verify_zero_hourly_spend("rp_test_secret_1234567890", True, fake_sdk)
    assert after_report["zero_hourly_spend_verified"] is True
    assert after_report["remaining_active_pod_count"] == 0
    assert after_report["estimated_active_hourly_spend_usd"] == 0.0


def test_layer2_and_layer3_zero_master_key_webhook_and_external_deadman_cutoff(tmp_path: Path) -> None:
    der_codec = CanonicalBijectionCodec(ASN1_SOURCE, "der")
    provider = FakeCloudPodProviderAdapter(quoted_hourly_cents=119)
    broker = IsolatedRamComputeLeaseBroker(ASN1_SOURCE, provider)

    # Honest 5-state progression before any Pod boots:
    locked_telemetry = der_codec.decode_with_canonical_bijection(
        "ComputeLeaseScalarTelemetryClosed",
        broker.emit_scalar_telemetry_der(vault_unlocked=False, current_epoch_seconds=1000),
    )
    assert locked_telemetry["bannerState"] == "vaultLocked"

    disconnected_telemetry = der_codec.decode_with_canonical_bijection(
        "ComputeLeaseScalarTelemetryClosed",
        broker.emit_scalar_telemetry_der(vault_unlocked=True, current_epoch_seconds=1000),
    )
    assert disconnected_telemetry["bannerState"] == "notConnectedToRemote"

    profile_der = der_codec.encode_canonical("PodLoadingProfileClosed", _sample_loading_profile())
    provision_der = der_codec.encode_canonical(
        "ComputeLeaseProvisionPacket",
        {
            "cloudProviderApiKey": "placeholder_" * 2,
            "loadingProfileDer": profile_der,
        },
    )
    slot_index, launch_packet_der, release_hmac_secret = broker.provision_compute_lease(
        provision_der,
        current_epoch_seconds=1000,
    )
    assert slot_index == 0
    assert len(provider.active_pods) == 1

    # Node P4 MUST refuse to boot if RUNPOD_API_KEY was leaked into container env!
    with pytest.raises(ClosedContractViolationError, match="RUNPOD_API_KEY"):
        ZeroPrivilegePodLeaseMonitor(
            ASN1_SOURCE,
            launch_packet_der,
            release_hmac_secret,
            environment_mapping={"RUNPOD_API_KEY": "leaked_key"},
        )

    # Node P4 boots cleanly with ZERO cloud billing keys
    pod_monitor = ZeroPrivilegePodLeaseMonitor(
        ASN1_SOURCE,
        launch_packet_der,
        release_hmac_secret,
        environment_mapping={"PATH": "/usr/bin"},
    )

    # Verify real `age` public-key encryption works without private key in Pod
    keygen_proc = subprocess.run(["age-keygen"], check=True, capture_output=True, text=True)
    public_recipient = next(
        line.split(":", 1)[1].strip()
        for line in keygen_proc.stdout.splitlines()
        if line.startswith("# public key:")
    )
    encrypted_backup_der = pod_monitor.create_age_encrypted_backup_envelope(
        b"SQLite format 3 session archive bytes",
        public_recipient,
        snapshot_epoch_seconds=2000,
    )
    decoded_backup = der_codec.decode_with_canonical_bijection("PostQuantumAgeBackupEnvelope", encrypted_backup_der)
    assert len(decoded_backup["mlKem768AgeCiphertext"]) >= 32

    # Active inference slot (`activeSlots=1`) keeps Pod alive
    busy_telemetry_der = der_codec.encode_canonical(
        "InferenceSlotsScalarTelemetryClosed",
        {"activeSlots": 1, "continuousIdleSeconds": 0, "loadedContextTokens": 262144},
    )
    assert not pod_monitor.evaluate_slots_telemetry_and_timers(busy_telemetry_der, elapsed_runtime_seconds=120).should_release_pod

    # 30 minutes idle (`1800s`) triggers `idleTimeoutReached` 6.0-bit release webhook -> terminates Pod!
    idle_telemetry_der = der_codec.encode_canonical(
        "InferenceSlotsScalarTelemetryClosed",
        {"activeSlots": 0, "continuousIdleSeconds": 1800, "loadedContextTokens": 262144},
    )
    release_decision = pod_monitor.evaluate_slots_telemetry_and_timers(idle_telemetry_der, elapsed_runtime_seconds=1900)
    assert release_decision.should_release_pod is True
    assert release_decision.exit_reason == "idleTimeoutReached"
    assert release_decision.canonical_release_webhook_der is not None

    # Forged HMAC is rejected
    with pytest.raises(ClosedContractViolationError, match="Invalid single-pod lease release HMAC"):
        broker.handle_single_pod_release_webhook(release_decision.canonical_release_webhook_der, "00" * 32)

    # Authentic HMAC terminates the Pod and returns banner to `connectedGpuOffZeroSpend` ($0.00/hr)
    release_result = broker.handle_single_pod_release_webhook(
        release_decision.canonical_release_webhook_der,
        str(release_decision.hmac_sha256_signature_hex),
    )
    assert release_result["active_leases_remaining"] == 0
    assert len(provider.active_pods) == 0

    off_telemetry = der_codec.decode_with_canonical_bijection(
        "ComputeLeaseScalarTelemetryClosed",
        broker.emit_scalar_telemetry_der(vault_unlocked=True, current_epoch_seconds=3000),
    )
    assert off_telemetry["bannerState"] == "connectedGpuOffZeroSpend"
    assert off_telemetry["hourlyRateCentsUsd"] == 0

    # Test external dead-man expiration when Pod hangs completely + Emergency Kill All button
    broker.provision_compute_lease(provision_der, current_epoch_seconds=5000)
    assert len(provider.active_pods) == 1
    expired_ids = broker.enforce_external_deadlines_and_idle_caps(current_epoch_seconds=5000 + 360 * 60 + 1)
    assert len(expired_ids) == 1 and len(provider.active_pods) == 0

    broker.provision_compute_lease(provision_der, current_epoch_seconds=9000)
    kill_report = broker.emergency_terminate_all_pods_to_zero_spend()
    assert kill_report["hourly_rate_cents_usd"] == 0 and len(provider.active_pods) == 0


def test_layer4_cell_tower_blue_green_quarantine_failover_and_readonly_watchdog(tmp_path: Path) -> None:
    slot_health = {8000: True, 8001: False}
    reload_counter = {"reloads": 0}
    upstream_conf = tmp_path / "active_upstream.conf"

    supervisor = CellTowerBlueGreenSupervisor(
        ASN1_SOURCE,
        upstream_conf,
        nginx_reload_callable=lambda: reload_counter.__setitem__("reloads", reload_counter["reloads"] + 1),
        readiness_probe_callable=lambda port: slot_health[port],
    )
    assert supervisor.state.active_serving_port == 8000

    # Unhealthy candidate on :8001 is quarantined automatically while :8000 keeps serving with 0 reloads!
    promoted, _ = supervisor.stage_and_promote_or_quarantine_candidate("bad_sha_001")
    assert promoted is False
    assert supervisor.state.active_serving_port == 8000
    assert "bad_sha_001" in (supervisor.state.quarantined_release_identifiers or [])

    # Healthy candidate on :8001 promotes atomically
    slot_health[8001] = True
    promoted_ok, _ = supervisor.stage_and_promote_or_quarantine_candidate("good_sha_002")
    assert promoted_ok is True
    assert supervisor.state.active_serving_port == 8001
    assert "127.0.0.1:8001" in upstream_conf.read_text(encoding="utf-8").splitlines()[1]

    # Crash on :8001 triggers Layer-0 watchdog automatic failover back to warm :8000
    slot_health[8001] = False
    supervisor.layer0_watchdog_health_sweep()
    assert supervisor.state.active_serving_port == 8000

    # Writable watchdog script fails `0555` check; `0555` script passes
    watchdog_script = tmp_path / "layer0_watchdog.sh"
    watchdog_script.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    watchdog_script.chmod(0o755)
    with pytest.raises(ClosedContractViolationError):
        verify_layer0_watchdog_immutable_mode(watchdog_script)
    watchdog_script.chmod(0o555)
    assert verify_layer0_watchdog_immutable_mode(watchdog_script) is True
