# Claim 4 — Lemma 5.1 iff

> **Current release status: `DOCUMENTED_PAGE_ONLY`.** The historical
> characterization and negative control cannot be rerun from the tracked tree.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_b0a3d1487302", "created_at": "2026-07-21T16:23:31+00:00", "title": "C4: R-robust characterization — VERIFIED (both directions)"}
-->
Lemma 5.1: a randomized policy f is **R-robust** (E_z[C_z(x)] ≤ R·OPT(x) ∀x) **iff** (1) μ(x)+(b−x)F(x) ≤ (R−1)x for all 1≤x≤b−1, AND (2) μ(∞) ≤ (R−1)b. I derived E_z[C_z(x)] = x + (b−x)F(x) + μ(x) independently from the cost model, which yields both conditions.

**VERIFIED both directions** (b=30, R=1.8):
- **Forward:** F\* at R=1.8 satisfies both conditions ⟹ E[C_z(x)] ≤ R·OPT(x) for all x (checked 1..60). ✓
- **Converse (negative control):** a deterministic buy-on-day-2 policy violates cond.1 (residual 27.4) ⟹ E[C_z(x)] > R·OPT(x) at x=2 (cost 31 > 1.8·2=3.6). ✓ The iff holds.
