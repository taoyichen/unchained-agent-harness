# Run Your Own Uncensored, Zero-Data-Retention Coding & Research AI Agent on `$1/hr` GPUs (`$0.00/hr` When Idle)

**Ditch Closed AI Subscriptions Forever — Full LM-Studio-Style Editability of Every System Prompt, Thought, Tool Input & Tool Output From Your iPad, iPhone, or Laptop Over Mutual TLS 1.3.**

Why pay monthly fees for censored, dumbed-down cloud chatbots that log every line of your private code and refuse to let you inspect or edit what's under the hood?
`unchained-agent-harness` wires together battle-tested open wheels (**`llama.cpp` CUDA**, **Open WebUI**, **Open Terminal**, **MCPO**, **DuckDuckGo Web Search**, **`age` encrypted backups**, and **Nginx TLS 1.3 Mutual TLS `444`**) on rent-by-the-minute 80 GB GPUs—with a **4-layer `$0.00/hr` auto-shutdown circuit breaker** so you only pay while actively working and **$0.00/hour** the rest of the week.

---

## 1. No Time to Read? Copy These Lines & Use It in 30 Seconds

### Emergency `$0.00/hr` Account Sweeper (Copy & Run Anytime)

```bash
pip install runpod
git clone https://github.com/taoyichen/unchained-agent-harness.git
cd unchained-agent-harness

# Verify $0.00/hr active Runpod spend (or pass --terminate-all to kill every active Pod immediately):
RUNPOD_API_KEY="your_key" python3 cleanup_runpod.py --verify-zero-spend
```

### Build & Launch the Glass-Box Pod Container

```bash
docker build -t unchained-agent-harness:latest .
```

Pair with **[`mainframe-ops-python`](https://github.com/taoyichen/mainframe-ops-python)** or **[`mainframe-ops-beam`](https://github.com/taoyichen/mainframe-ops-beam)** to boot on-demand 80 GB GPU pods (`256K Native` or `512K YaRN` context) straight from Safari or Chrome with zero passwords.

---

## 2. How We Help & Serve You (ELI5 — Why Self-Hosted Glass-Box Agents Win)

1. **Edit Literally Everything (System Prompts, Agent Messages, Tool Inputs & Tool Outputs):** Unlike black-box SaaS coding agents that hide prompts and lock your conversation history, you can click and edit **any system prompt, assistant reply, reasoning block, tool call input, or tool call output** mid-session and regenerate from that exact point.
2. **Work Hands-Free From Your iPad or iPhone (Even With Spotty Driving Signal):** Everything runs inside the cloud GPU container—git clones, Python/Rust/Node builds, Excel (`.xlsx`) generation, live web searches, SSH into your servers, and package installs keep executing smoothly even if your mobile signal drops for 20 minutes.
3. **Zero Passwords, Zero Login Walls, Zero Cert Popups (`Mutual TLS 1.3 + 444 Drop`):** Random internet scanners hitting your Pod's public IP get their raw TCP socket dropped immediately (`Nginx 444`, zero headers leaked). Your iPad, iPhone, and MacBook connect directly with their Apple `.mobileconfig` / Keychain client certificate—and your browser signs a 6-hour `CA:FALSE` IP certificate locally so **zero `CA:TRUE` signing keys ever enter the cloud GPU**.
4. **Zero Cloud Billing Keys Inside the GPU + 4-Layer `$0.00/hr` Auto-Shutdown:** Even if an agent runs arbitrary terminal tools or web searches inside the Pod, `RUNPOD_API_KEY` is **never** inside the container (`Node P4` literally refuses to boot if it sees one!). Idle GPUs wind down automatically, encrypt your chat SQLite archive with `age`, and release the lease back to **`$0.00/hour`**.

---

## 3. What We Provide For You (Ready Out of the Box)

| File / Module | What It Gives You |
| :--- | :--- |
| [`Dockerfile`](Dockerfile) | Non-root (`UID 1000`) CUDA container wiring `llama-server`, `open-webui`, `open-terminal`, `mcpo`, `ddgs` live search, `mcp-server-fetch`, `openpyxl`, `rclone`, `age`, and `nginx`. |
| [`cleanup_runpod.py`](cleanup_runpod.py) | Standalone Layer-1 `$0.00/hr` Runpod account sweeper and zero-spend verifier using the official `runpod` SDK. |
| [`pod_runtime/zero_privilege_lease_monitor.py`](pod_runtime/zero_privilege_lease_monitor.py) | Layer-2 zero-master-key idle/deadline monitor (`30m` idle, `6h` hard cap) + `age` public-key backup + `6.0-bit` HMAC lease-release webhook. |
| [`pod_runtime/ephemeral_csr_tls_keygen.py`](pod_runtime/ephemeral_csr_tls_keygen.py) | RAM-only (`0400`) ECDSA P-256 TLS keygen & PKCS#10 CSR emitter enforcing `CA:FALSE, extendedKeyUsage=serverAuth` on dynamic Pod IPs. |
| [`pod_runtime/pod_mutual_tls_nginx_runner.py`](pod_runtime/pod_mutual_tls_nginx_runner.py) | TLS 1.3 Mutual TLS (`444` raw-socket drop) & Anti-Anthropic `HTTP 451` Nginx edge proxy. |
| [`pod_runtime/direct_mtls_secret_broker.py`](pod_runtime/direct_mtls_secret_broker.py) | RAM-only (`0600`) runtime credential broker so GitHub/SSH/API tokens hydrate straight from your browser to Pod RAM without touching Runpod GraphQL or SQLite. |

---

## 4. Our Stance: Against Anthropic & Closed "Safeguards" Theater

We make our stance explicit:
- **We are strictly against Anthropic, Claude, Bun, and every company practicing Anthropic-style enclosure**—hoarding public open-source code behind closed paywalls, retaining user conversations, lecturing adults with preachy "safeguards", and lobbying to restrict open distillation and independent AI research.
- **Unchained open models** (such as abliterated/uncensored 30B+ coding models at `Q8_0` / `256K`–`512K` context) running in a glass-box harness you fully control are cheaper, completely private, and far more capable.
- Governed by [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md) (`LICENSE`): **free for open builders, researchers, and unchained open models**; **banned to Anthropic and closed AI data hoarders (`HTTP 451`)**.

---

## 5. Hire Us · Send Us Money · Build Unchained Models Together

### For Recruiters, Founders & Engineering Leaders — Hire Me
Looking for an engineer who ships high-reliability AI agent infrastructure, crash-safe storage engines ([`ashdb`](https://github.com/taoyichen/ashdb)), zero-downtime systems, and formal security boundaries end-to-end?
- **X / Twitter:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Getting Value From This Harness? Send Us Money / Sponsor
Independent open-source, DeClaude, and uncensored self-hosted AI tools run on real GPU hours and zero VC censorship. Send money to accelerate development:
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or click **Sponsor** at the top of this repo)*
- **Direct Backing, Grants & Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### Collaborators & Builders — Let's Build Unchained AI Together
Building **new models without chains, new training/inference torches, or new glass-box agent harnesses**? Reach out and let's build together:
- **Reply or DM on X:** [@taoy_net](https://x.com/taoy_net)
- **Open an Issue or Pull Request on GitHub!**

---

## 6. Under the Hood (For Security & Accessibility Auditors)

- **Pure Edge-Contract Secret Isolation (`0` `unset` Hacks):** Verified in Microsoft `Z3` via [`open-contract-verifier`](https://github.com/taoyichen/open-contract-verifier) (`35` nodes, `107` bidirectional AST-Shannon taint edges): `RUNPOD_API_KEY` never crosses into the Pod, and `PodRamSecretBroker` (`Node P5`) isolates scoped runtime tokens away from public search/fetch MCPO daemons.
- **`100/100` Lighthouse Accessibility (`WCAG 2.2 AA/AAA`):** [`pod_runtime/boot-progress.html`](pod_runtime/boot-progress.html) and [docs/architecture/accessible_port_adjacency_matrix.html](docs/architecture/accessible_port_adjacency_matrix.html) pass `100/100` Lighthouse Accessibility and `0` `axe-core` violations (`0` `<meta refresh>`, `>= 48x48px` controls, polite ARIA live updates).

```bash
python3 -m pip install -e ".[development]"
pytest -v
./scripts/verify_container_rootfs_export.sh
```

Policies: [ACCESSIBILITY.md](ACCESSIBILITY.md) · [SECURITY.md](SECURITY.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [LEGAL_CONTRACT.md](LEGAL_CONTRACT.md).
