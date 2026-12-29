"""
9-Node Non-Root (`UID 1000`) Glass-Box GPU Agent Pod Bootstrap & Mature-Wheel Command Builder.

Wires together proven upstream wheels with zero hand-rolled servers or harnesses:
  - `P1`: `ephemeral_csr_tls_keygen.py` (`/run/pod-tls` `0400` ECDSA P-256 + public PKCS#10 CSR)
  - `P2`: `nginx` (`:8443` TLS 1.3 `ssl_verify_client on` -> `444` raw drop + `HTTP 451` Anti-Anthropic)
  - `P3`: `direct_mtls_secret_broker.py` (`/dev/shm/pod-secrets` `0600` `ssh-agent` + host-pinned proxy)
  - `P4`: `zero_privilege_lease_monitor.py` (`0` `RUNPOD_API_KEY` bytes, `/slots` idle & ceiling cutoff)
  - `P5`: `open-webui` (`:3000`, `provider="llama.cpp"` full causal context/thought/tool-in/tool-out editing)
  - `P6`: `llama-server` (`:8080`, `Gemma 4 31B Q8_0`, `256K` native exact / `512K` YaRN)
  - `P7`: `open-terminal` (`:8001`, `git`, `gh`, `glab`, `openpyxl`, `ssh`/`scp`/`sftp`, scoped `sudo apt-get` & `uv`)
  - `P8`: `mcpo --hot-reload` (`:8002`, private authenticated MCP bus — **`0` edges to `P9`!**)
  - `P9`: `ddgs` + `mcp-server-fetch` (disjoint zero-secret public web grounding)
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from open_contract_verifier import CanonicalBijectionCodec, ClosedContractViolationError


QUANTIZATION_FLAG_MAP: dict[str, str] = {
    "float16": "f16",
    "quantized8Bit": "q8_0",
    "quantized4Bit": "q4_0",
}


def build_llama_server_command_from_closed_launch_der(
    asn1_contract_source: str,
    launch_packet_der_bytes: bytes,
    gguf_model_path: Path,
) -> list[str]:
    """Compiles a verified `PodContainerLaunchPacketClosed` DER packet into deterministic `llama-server` flags."""
    der_codec = CanonicalBijectionCodec(asn1_contract_source, "der")
    launch_packet = der_codec.decode_with_canonical_bijection(
        "PodContainerLaunchPacketClosed",
        launch_packet_der_bytes,
    )
    profile: dict[str, Any] = dict(
        der_codec.decode_with_canonical_bijection(
            "PodLoadingProfileClosed",
            bytes(launch_packet["loadingProfileDer"]),
        )
    )
    context_tokens = int(profile["contextWindowTokens"])
    gpu_layers = int(profile["offloadedGpuLayers"])
    flash_attn = "on" if profile["flashAttentionEnabled"] else "off"
    cache_k = QUANTIZATION_FLAG_MAP[str(profile["cacheTypeKey"])]
    cache_v = QUANTIZATION_FLAG_MAP[str(profile["cacheTypeValue"])]

    command = [
        "llama-server",
        "--host",
        "127.0.0.1",
        "--port",
        "8080",
        "--model",
        str(gguf_model_path),
        "--ctx-size",
        str(context_tokens),
        "--n-gpu-layers",
        str(gpu_layers),
        "--flash-attn",
        flash_attn,
        "--cache-type-k",
        cache_k,
        "--cache-type-v",
        cache_v,
        "--parallel",
        "1",
        "--cont-batching",
        "--jinja",
        "--reasoning-format",
        "deepseek",
    ]
    if context_tokens > 262144:
        scale_factor = round(context_tokens / 262144.0, 2)
        command.extend(
            [
                "--rope-scaling",
                "yarn",
                "--rope-scale",
                str(scale_factor),
                "--yarn-orig-ctx",
                "262144",
            ]
        )
    return command


def build_disjoint_private_mcpo_config(private_mcp_servers: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    """
    Generates `mcpo-config.json` for `Node P8` (`mcpo --hot-reload`) while hard-blocking
    public search servers (`ddgs`, `mcp-server-fetch`, `searxng`) so `P8` maintains `0` edges to `P9`!
    """
    servers = dict(
        private_mcp_servers
        or {
            "git": {"command": "uvx", "args": ["mcp-server-git", "--repository", "/workspace"]},
        }
    )
    forbidden_public_search_tokens = ("ddgs", "mcp-server-fetch", "searxng", "tavily", "brave-search")
    for server_name, server_spec in servers.items():
        serialized = json.dumps(server_spec).lower()
        if any(tok in server_name.lower() or tok in serialized for tok in forbidden_public_search_tokens):
            raise ClosedContractViolationError(
                f"Security boundary violation (`P8 -> P9` forbidden): public search tool `{server_name}` "
                "cannot be attached to authenticated private MCP bus `P8`!"
            )
    return {"mcpServers": servers}
