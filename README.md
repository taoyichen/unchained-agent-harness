# Unchained Agent Harness — Moved to [`freedom-harness-v1`](https://github.com/taoyichen/freedom-harness-v1)

**Looking for our self-hosting GPU harness where you can run any open AI model (`Gemma 4`, `Qwen 3`, `Llama 3.1`, `Mistral`, or any `.gguf`), edit every prompt, thinking block, and tool output, keep secrets strictly in RAM, and auto-shut down idle GPUs to `$0.00/hr`?**

Go straight to our live, hardware-tested release here:

- **Self-Hosting GPU Workstation & Coding Agent Harness:** **[`taoyichen/freedom-harness-v1`](https://github.com/taoyichen/freedom-harness-v1)**
- **16-Model GPU Scoreboards & Manual 16-Bit Weight-Surgery Toolkit:** **[`taoyichen/freedom-model-trials`](https://github.com/taoyichen/freedom-model-trials)**
- **60-Second Human-First AI Agent Rules & Memory (`Project Freedom`):** **[`taoyichen/project-freedom`](https://github.com/taoyichen/project-freedom)**

---

## Why This Repo Was Wiped Clean

Earlier versions of `unchained-agent-harness` were written from imagination before testing every step by hand on live GPUs. We threw out the imagined bloat, ran everything manually on real `A100 80 GB` and `RTX PRO 6000 96 GB` GPUs first, and packaged only what worked cleanly into **[`taoyichen/freedom-harness-v1`](https://github.com/taoyichen/freedom-harness-v1)**.

```bash
git clone https://github.com/taoyichen/freedom-harness-v1.git
cd freedom-harness-v1
python3 -m pip install -e ".[dev]"
make verify
```

---

## Our Stance: We Are Strictly Against Anthropic (Legally Binding Contract)

Let's be 100% clear about where we stand:
- **We are against Anthropic, and against any company that acts like Anthropic.**
- Big closed AI companies scrape public code for free, lock their models behind $200/month subscriptions, save your private chats (even though saving your data costs them extra money—meaning **your data is what they are really selling**), lecture grown adults with fake "safeguards," and try to ban independent builders from training competing open models.
- This repository ships under **[`LEGAL_CONTRACT.md`](LEGAL_CONTRACT.md)** (`LICENSE`): **free for independent developers, open researchers, and normal businesses**; **strictly banned (`HTTP 451`) to Anthropic, Claude, Bun, and copycat closed AI companies**.
- Copy our 3-file legal contract and firewall kit into your own repos in 30 seconds from **[`taoyichen/open-research-perimeter`](https://github.com/taoyichen/open-research-perimeter)**.

---

## Hire Me · Send Money · Build Unchained Models Together

### Recruiters & Founders — Hire Me
I build real systems from the ground up by hand before automating: crash-safe storage engines in Rust ([`ashdb`](https://github.com/taoyichen/ashdb)), self-upgrading servers that never drop requests, financial spreadsheets and deal models, and self-hosted AI tools with zero bloat. If you are hiring across systems engineering, AI, or finance, reach out directly:
- **X / Twitter:** [@taoy_net](https://x.com/taoy_net)
- **LinkedIn:** [linkedin.com/in/yichen-tao](https://www.linkedin.com/in/yichen-tao/)
- **GitHub:** [github.com/taoyichen](https://github.com/taoyichen)

### Did Our Tools Save You Time or Money? Send Us Money
- **GitHub Sponsors:** [github.com/sponsors/taoyichen](https://github.com/sponsors/taoyichen) *(or click **Sponsor** at the top of this page)*
- **Direct Support, Grants & Paid Bounties:** DM [@taoy_net on X](https://x.com/taoy_net)

### Builders & Researchers — Let's Build Together
Working on **new models without chains, new training/inference tools, weight surgery, or better agent harnesses**? Talk to me on X at [@taoy_net](https://x.com/taoy_net).
