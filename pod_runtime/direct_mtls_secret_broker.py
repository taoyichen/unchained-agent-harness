"""
Node P3: Direct Mutual TLS RAM Workload Secret Broker & Open WebUI `__event_call__` Modal Bridge.

Stores hydrated workload tokens (`GITHUB_TOKEN`, `SSH_PRIVATE_KEY`, `RCLONE_CONFIG`, domain tokens)
exclusively inside `0600` `/dev/shm` RAM tmpfs (`0` bytes in Runpod `pod.env`, `0` bytes in Mainframe SQL,
`0` bytes on persistent disk), and triggers an on-demand masked password modal in Open WebUI whenever
a tool requests a credential not yet hydrated in RAM.
"""

from __future__ import annotations

import json
from pathlib import Path
import stat
from typing import Any, Awaitable, Callable

from open_contract_verifier import CanonicalBijectionCodec, ClosedContractViolationError


class DirectMtlsRamSecretBroker:
    """Volatile `0600` RAM-only credential vault for Node P3."""

    def __init__(self, asn1_contract_source: str, ram_vault_directory: Path) -> None:
        self.der_codec = CanonicalBijectionCodec(asn1_contract_source, "der")
        self.ram_vault_directory = ram_vault_directory
        self.secrets_file_path = self.ram_vault_directory / "hydrated_secrets.json"
        self.ram_vault_directory.mkdir(parents=True, exist_ok=True)
        self.ram_vault_directory.chmod(0o700)

    def hydrate_from_direct_mtls_der(self, hydration_der_bytes: bytes) -> list[str]:
        """Decodes `DirectMtlsWorkloadHydrationClosed` DER and writes `0600` RAM secret store."""
        decoded = self.der_codec.decode_with_canonical_bijection(
            "DirectMtlsWorkloadHydrationClosed",
            hydration_der_bytes,
        )
        bundle = json.loads(str(decoded["gitAndDomainAndSshBundle"]))
        if not isinstance(bundle, dict):
            raise ClosedContractViolationError("Hydration bundle must be a JSON key-value object.")
        bundle["RCLONE_ARCHIVE_TOKEN"] = str(decoded["rcloneArchiveToken"])

        self.secrets_file_path.write_text(json.dumps(bundle), encoding="utf-8")
        self.secrets_file_path.chmod(0o600)
        mode_bits = stat.S_IMODE(self.secrets_file_path.stat().st_mode)
        if mode_bits != 0o600:
            raise ClosedContractViolationError(f"Expected 0600 on {self.secrets_file_path}, got {oct(mode_bits)}")
        return sorted(bundle.keys())

    def read_secret_or_none(self, secret_name: str) -> str | None:
        if not self.secrets_file_path.exists():
            return None
        current = json.loads(self.secrets_file_path.read_text(encoding="utf-8"))
        value = current.get(secret_name)
        return str(value) if value else None

    async def request_missing_secret_via_open_webui_modal(
        self,
        secret_name: str,
        event_call_callable: Callable[[dict[str, Any]], Awaitable[Any]],
    ) -> str:
        """Pops up a masked password input modal via Open WebUI `__event_call__` and caches in `0600` RAM."""
        existing = self.read_secret_or_none(secret_name)
        if existing:
            return existing

        entered_value = await event_call_callable(
            {
                "type": "input",
                "data": {
                    "title": f"Missing Credential Required: {secret_name}",
                    "message": f"Enter {secret_name} (stored strictly in 0600 /dev/shm RAM; wiped on Pod wind-down):",
                    "placeholder": "Paste secret token",
                    "type": "password",
                },
            }
        )
        cleaned = str(entered_value or "").strip()
        if not cleaned:
            raise ClosedContractViolationError(f"Operator declined required secret `{secret_name}`.")

        current: dict[str, str] = {}
        if self.secrets_file_path.exists():
            current = json.loads(self.secrets_file_path.read_text(encoding="utf-8"))
        current[secret_name] = cleaned
        self.secrets_file_path.write_text(json.dumps(current), encoding="utf-8")
        self.secrets_file_path.chmod(0o600)
        return cleaned
