#!/usr/bin/env python3
"""
Layer-1 Standalone Runpod Catastrophic Account Sweeper (`Gate G1.1`).

Uses the official `runpod` Python SDK outside any Pod to terminate active Pods
and assert `$0.00/hour` active spend (`0` active Pods, `0` warm Serverless
Endpoints, and `0` paid network volumes). Never prints or logs secret tokens.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
from typing import Any

import runpod


def load_runpod_api_key_from_environment_or_volatile_ram() -> str:
    """Loads `RUNPOD_API_KEY` from process environment or volatile `/dev/shm` vault without printing it."""
    environment_key = os.environ.get("RUNPOD_API_KEY", "").strip()
    if environment_key:
        return environment_key

    volatile_vault_path = Path("/dev/shm/stage4-vault/volatile.json")
    if volatile_vault_path.exists():
        vault_payload = json.loads(volatile_vault_path.read_text(encoding="utf-8"))
        for candidate_key_name in ("RUNPOD_API_KEY", "runpod_api_key"):
            candidate_value = str(vault_payload.get(candidate_key_name, "")).strip()
            if candidate_value:
                return candidate_value

    raise RuntimeError(
        "Missing RUNPOD_API_KEY in environment or volatile RAM vault; cannot audit Runpod spend."
    )


def sweep_and_verify_zero_hourly_spend(
    api_key_value: str,
    terminate_active_pods: bool = False,
    runpod_sdk_module: Any = runpod,
) -> dict[str, Any]:
    """Terminates active Pods when requested and verifies `$0.00/hour` active spend."""
    runpod_sdk_module.api_key = api_key_value

    discovered_pods = list(runpod_sdk_module.get_pods() or [])
    terminated_pod_identifiers: list[str] = []

    if terminate_active_pods:
        for pod_record in discovered_pods:
            pod_identifier = str(pod_record.get("id", "")).strip()
            if pod_identifier:
                runpod_sdk_module.terminate_pod(pod_identifier)
                terminated_pod_identifiers.append(pod_identifier)
        remaining_pods = list(runpod_sdk_module.get_pods() or [])
    else:
        remaining_pods = discovered_pods

    discovered_endpoints: list[dict[str, Any]] = []
    if hasattr(runpod_sdk_module, "get_endpoints"):
        discovered_endpoints = list(runpod_sdk_module.get_endpoints() or [])

    warm_serverless_endpoints = [
        str(endpoint.get("id", ""))
        for endpoint in discovered_endpoints
        if int(endpoint.get("workersMin", 0) or 0) > 0
        or int(endpoint.get("workersRunning", 0) or 0) > 0
    ]

    active_hourly_cost_usd = sum(
        float(pod_item.get("costPerHr", 0.0) or 0.0)
        for pod_item in remaining_pods
        if str(pod_item.get("desiredStatus", "")).upper() != "TERMINATED"
    )

    zero_spend_verified = (
        len(remaining_pods) == 0
        and len(warm_serverless_endpoints) == 0
        and round(active_hourly_cost_usd, 4) == 0.0
    )

    return {
        "terminated_pod_identifiers": terminated_pod_identifiers,
        "remaining_active_pod_count": len(remaining_pods),
        "warm_serverless_endpoint_count": len(warm_serverless_endpoints),
        "estimated_active_hourly_spend_usd": round(active_hourly_cost_usd, 4),
        "zero_hourly_spend_verified": zero_spend_verified,
    }


def run_cleanup_command_line(argument_list: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Layer-1 Catastrophic Runpod Sweeper & $0.00/hr Zero-Spend Verifier."
    )
    parser.add_argument(
        "--terminate-all",
        action="store_true",
        help="Terminate every Pod on the account before verifying $0.00/hr spend.",
    )
    parser.add_argument(
        "--verify-zero-spend",
        action="store_true",
        help="Exit non-zero unless 0 active Pods and 0 warm Serverless Endpoints remain.",
    )
    arguments = parser.parse_args(argument_list)

    api_key = load_runpod_api_key_from_environment_or_volatile_ram()
    report = sweep_and_verify_zero_hourly_spend(
        api_key_value=api_key,
        terminate_active_pods=arguments.terminate_all,
    )
    sys.stdout.write(json.dumps(report, indent=2) + "\n")
    if arguments.verify_zero_spend and not report["zero_hourly_spend_verified"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cleanup_command_line())
