"""
Layer-2 Zero-Privilege Pod Lease Monitor & Post-Quantum Exit Archiver (`Node P4`, `Gate G1.2`).

Enforces pure black-box edge isolation:
  - Refuses to boot if `RUNPOD_API_KEY` exists in the Pod environment (`0` `unset` hacks!).
  - Decodes `PodContainerLaunchPacketClosed` (`60.48` Shannon bits) via `CanonicalBijectionCodec`.
  - Polls `llama-server` `/slots` scalar telemetry (`InferenceSlotsScalarTelemetryClosed`, `42.42` bits)
    and wall-clock `maximumRuntimeMinutes` / `idleShutdownMinutes`.
  - Streams `webui.db` + `.logs` through `age` encryption before exit when configured, then invokes
    the Cell Tower's single-pod release webhook with `SinglePodLeaseReleaseWebhookClosed` (`6.00` bits)
    + single-pod HMAC-SHA-256 authentication.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import hmac
import os
from pathlib import Path
import subprocess
from typing import Any, Callable

import httpx

from open_contract_verifier import CanonicalBijectionCodec, ClosedContractViolationError


FORBIDDEN_POD_BILLING_ENVIRONMENT_KEYS: tuple[str, ...] = (
    "RUNPOD_API_KEY",
    "MASTER_RUNPOD_API_KEY",
    "DATABASE_URL",
)


@dataclass(frozen=True)
class EvaluatedLeaseDecision:
    should_release_pod: bool
    exit_reason: str | None
    canonical_release_webhook_der: bytes | None
    hmac_sha256_signature_hex: str | None


class ZeroPrivilegePodLeaseMonitor:
    """Opaque Node P4 monitor holding zero cloud billing keys and zero Git/SSH tokens."""

    def __init__(
        self,
        asn1_contract_source: str,
        launch_packet_der_bytes: bytes,
        single_pod_release_hmac_secret: bytes,
        environment_mapping: dict[str, str] | None = None,
    ) -> None:
        active_environment = os.environ if environment_mapping is None else environment_mapping
        for forbidden_key in FORBIDDEN_POD_BILLING_ENVIRONMENT_KEYS:
            if forbidden_key in active_environment:
                raise ClosedContractViolationError(
                    f"Black-box boundary violation in Node P4: forbidden secret `{forbidden_key}` "
                    "was injected into Pod container environment!"
                )
        if len(single_pod_release_hmac_secret) < 16:
            raise ClosedContractViolationError("Single-pod release HMAC secret must be at least 16 bytes.")

        self.der_codec = CanonicalBijectionCodec(asn1_contract_source, "der")
        self.launch_packet = self.der_codec.decode_with_canonical_bijection(
            "PodContainerLaunchPacketClosed",
            launch_packet_der_bytes,
        )
        self.lease_slot_index = int(self.launch_packet["leaseSlotIndex"])
        self.loading_profile = dict(
            self.der_codec.decode_with_canonical_bijection(
                "PodLoadingProfileClosed",
                bytes(self.launch_packet["loadingProfileDer"]),
            )
        )
        self.hmac_secret = single_pod_release_hmac_secret

    def evaluate_slots_telemetry_and_timers(
        self,
        slots_telemetry_der_bytes: bytes,
        elapsed_runtime_seconds: int,
        boot_health_failed: bool = False,
        operator_requested_shutdown: bool = False,
    ) -> EvaluatedLeaseDecision:
        """Evaluates scalar `/slots` telemetry and hard wall-clock/idle caps."""
        telemetry = self.der_codec.decode_with_canonical_bijection(
            "InferenceSlotsScalarTelemetryClosed",
            slots_telemetry_der_bytes,
        )
        maximum_runtime_seconds = int(self.loading_profile["maximumRuntimeMinutes"]) * 60
        idle_shutdown_seconds = int(self.loading_profile["idleShutdownMinutes"]) * 60
        active_slots = int(telemetry["activeSlots"])
        continuous_idle_seconds = int(telemetry["continuousIdleSeconds"])

        chosen_reason: str | None = None
        if boot_health_failed:
            chosen_reason = "fatalBootHealthFailure"
        elif operator_requested_shutdown:
            chosen_reason = "operatorRequestedShutdown"
        elif elapsed_runtime_seconds >= maximum_runtime_seconds:
            chosen_reason = "maximumRuntimeReached"
        elif active_slots == 0 and continuous_idle_seconds >= idle_shutdown_seconds:
            chosen_reason = "idleTimeoutReached"

        if chosen_reason is None:
            return EvaluatedLeaseDecision(
                should_release_pod=False,
                exit_reason=None,
                canonical_release_webhook_der=None,
                hmac_sha256_signature_hex=None,
            )

        release_payload = {
            "leaseSlotIndex": self.lease_slot_index,
            "exitReason": chosen_reason,
        }
        release_der = self.der_codec.encode_canonical(
            "SinglePodLeaseReleaseWebhookClosed",
            release_payload,
        )
        signature_hex = hmac.new(self.hmac_secret, release_der, hashlib.sha256).hexdigest()
        return EvaluatedLeaseDecision(
            should_release_pod=True,
            exit_reason=chosen_reason,
            canonical_release_webhook_der=release_der,
            hmac_sha256_signature_hex=signature_hex,
        )

    def create_age_encrypted_backup_envelope(
        self,
        plaintext_archive_bytes: bytes,
        age_recipient_public_key: str,
        snapshot_epoch_seconds: int,
    ) -> bytes:
        """Encrypts archive bytes to the public `age` recipient (`0` decryption key in Pod) and wraps in ASN.1 DER."""
        age_process = subprocess.run(
            ["age", "-r", age_recipient_public_key],
            input=plaintext_archive_bytes,
            check=True,
            capture_output=True,
        )
        ciphertext_bytes = age_process.stdout
        return self.der_codec.encode_canonical(
            "PostQuantumAgeBackupEnvelope",
            {
                "snapshotEpochSeconds": snapshot_epoch_seconds,
                "mlKem768AgeCiphertext": ciphertext_bytes,
            },
        )

    def dispatch_release_webhook(
        self,
        release_endpoint_url: str,
        decision: EvaluatedLeaseDecision,
        http_post_callable: Callable[..., Any] | None = None,
    ) -> int:
        """Sends the 6.0-bit `SinglePodLeaseReleaseWebhookClosed` DER frame + HMAC header to Cell-Tower Node T3."""
        if not decision.should_release_pod or decision.canonical_release_webhook_der is None:
            raise ClosedContractViolationError("Cannot dispatch release webhook when `should_release_pod` is False.")
        post_function = httpx.post if http_post_callable is None else http_post_callable
        response = post_function(
            release_endpoint_url,
            content=decision.canonical_release_webhook_der,
            headers={
                "content-type": "application/octet-stream",
                "x-lease-release-hmac-sha256": str(decision.hmac_sha256_signature_hex),
            },
            timeout=10.0,
        )
        return int(response.status_code)
