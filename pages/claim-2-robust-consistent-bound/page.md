# Claim 2 — Robust-Consistent Bound

> **Current release status: `DOCUMENTED_PAGE_ONLY`.** The historical page's
> core/verifier/output references are absent from the current Git tree.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_5fa3a6f78420", "created_at": "2026-07-21T16:23:02+00:00", "title": "C2: Theorem 4.4 — VERIFIED"}
-->
**Robustness term:** worst-case competitive ratio of a clamped threshold t̃ is max(1+(b−1)/t̃, 1+(t̃−1)/b) (derived from C_z(x)). Over the entire allowed interval t̃∈[⌈λb⌉,⌊b/λ⌋] this is ≤ **1+1/λ−1/b** — verified for all 16 (b,λ) pairs (tight at the clamp boundaries, e.g. b=100,λ=0.5: worst=2.990 ≤ bound 2.990).

**Consistency term:** for a true distribution p at 1-Wasserstein error η from p̂ (θ=η/OPT(p̂)), CR(p) ≤ **[ρₚ̂(t̃)+bθ]/(1−θ)**. Verified directly (η=6 shift: CR_true=1.671 ≤ bound 9.85; θ=0.205). At η=0 the bound is tight: CR = ρₚ̂(t̃) exactly. Evidence: `outputs/verdict.json → C2`.
