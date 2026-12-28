# Security Policy — `unchained-agent-harness`

1. **Zero Cloud Billing Credentials in GPU Pod:** `ZeroPrivilegePodLeaseMonitor` aborts immediately if `RUNPOD_API_KEY` is present in container environment variables (`0` internal `unset` shell workarounds). Idle/deadline wind-down uses a single-pod `6.0-bit` `SinglePodLeaseReleaseWebhookClosed` packet authenticated by per-lease HMAC-SHA256.
2. **Zero `CA:TRUE` Signing Keys in GPU Pod:** `EphemeralPodRamTlsKeyManager` generates a `0400` ECDSA P-256 key strictly in RAM tmpfs, emits a public PKCS#10 CSR, and rejects any uploaded certificate unless `BasicConstraints(ca=False)` and `ExtendedKeyUsage == [SERVER_AUTH]`.
3. **TLS 1.3 Mutual TLS `444` Raw-Socket Drop:** `PodMutualTlsNginxEdgeRunner` enforces `ssl_protocols TLSv1.3;` and `ssl_verify_client on;` with `error_page 495 496 497 =444`, dropping uncertified TCP sockets with zero HTTP response headers.
4. **Non-Root `UID 1000` Execution:** Every service inside `Dockerfile` executes as unprivileged user `agent` (`UID 1000`).

Report vulnerabilities via a GitHub Security Advisory on this repository with zero live secrets.
