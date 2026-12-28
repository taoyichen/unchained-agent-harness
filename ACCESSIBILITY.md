# Accessibility Statement (`WCAG 2.2 AA/AAA`) — `unchained-agent-harness`

`unchained-agent-harness` is verified with **Google Lighthouse (`100/100` Accessibility)** and **`axe-core` (`0` violations in Light & Dark modes)**:

- **Zero Page Reload Traps (`0` `<meta http-equiv="refresh">`):** Model loading and `/llm/props` readiness updates in [`pod_runtime/boot-progress.html`](pod_runtime/boot-progress.html) use polite `role="status" aria-live="polite"` DOM updates so screen-reader focus is never reset.
- **Blind, Deaf & Motor Parity:** First Tab stop is `"Skip to main content"` (`>= 48x48 CSS px`); all buttons and links measure `>= 48x48 CSS px` with `3px` `:focus-visible` outlines; `0` audio-only cues; and full architecture diagrams include screen-reader HTML tables in [docs/architecture/accessible_port_adjacency_matrix.html](docs/architecture/accessible_port_adjacency_matrix.html).
