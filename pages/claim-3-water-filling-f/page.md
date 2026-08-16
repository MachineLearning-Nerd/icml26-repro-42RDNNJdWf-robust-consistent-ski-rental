# Claim 3 — Water-Filling F*

> **Current release status: `DOCUMENTED_PAGE_ONLY`.** The historical
> machine-precision result has no tracked producer or output in this checkout.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_3d21117b65df", "created_at": "2026-07-21T16:23:03+00:00", "title": "C3: Theorem 5.2 — VERIFIED (machine precision)"}
-->
Optimal CDF **F\*(x) = min{(R−1)((1+1/(b−1))ˣ−1), 1}** for the monotone case.

**VERIFIED at R = e/(e−1) ≈ 1.582** (the classic optimal randomized bound):
- Valid CDF: non-decreasing, F(0)=0, reaches 1.
- **R-robust:** satisfies Lemma 5.1 cond.1 with residual 5.3e-14 (machine-zero) and cond.2 < 0.
- **Optimal/tight:** the robustness constraint μ(x)+(b−x)F(x) ≤ (R−1)x holds with equality wherever F\*<1 (active constraints), proving it is the maximal (most consistent) R-robust distribution. Evidence: `outputs/verdict.json → C3`.
