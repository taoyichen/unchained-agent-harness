---
trigger: always_on
description: Ban premature formalization and autonomous design lock-in; require plain-language intuition dialogue before writing formal contracts or code.
---

# Intuitions & Plain-Language Dialogue Before Formalization

- **Banned Workflow**: Never suppress architectural discussion with the user, and never jump straight from an architectural critique, boundary question, or new design intuition into editing formal schemas (`.asn`, `.smt2`, `.xsd`, `.xml`), application code, or multi-thousand-line specification files. Never dump long formal essays for passive sign-off before talking out the design.
- **Required Workflow (`Intuition Dialogue First -> Alignment -> Formalization Second -> Implementation Third`)**:
  1. When shaping, revising, or correcting architecture, abstraction barriers, or system structure, **stop all file edits immediately**.
  2. Articulate and discuss the core intuition, boundaries, and trade-offs with the user in concise, plain human language first.
  3. Write or update formalized contracts, theorem-prover encodings, and specifications **only after** the intuition has been talked through and agreed upon in conversation.
