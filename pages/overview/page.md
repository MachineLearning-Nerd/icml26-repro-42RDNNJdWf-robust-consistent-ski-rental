# Overview


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_88ff1e1710ed", "created_at": "2026-07-21T16:23:00+00:00", "title": "Executive summary"}
-->
**Ski Rental with Distributional Advice (arXiv 2603.29233, OpenReview 42RDNNJdWf) — 4 claims banked; an exact Claim 5 refutation is awaiting judge.**

Clean-room implementation of the learning-augmented ski-rental framework (rent $1/day, buy $b; predicted distribution p̂ over season length). Cost model, Clamp Policy, Water-Filling optimal CDF, and the Lemma 5.1 robustness characterization all implemented from the paper's definitions and verified independently.

| Claim | Statement | Verdict |
|---|---|---|
| C1 | Clamp Policy threshold t̃ = clamp(t\*ₚ, ⌈λb⌉, ⌊b/λ⌋) | ✅ VERIFIED |
| C2 | Robust-Consistent bound: worst-CR ≤ 1+1/λ−1/b; CR ≤ [ρ+bθ]/(1−θ) | ✅ VERIFIED |
| C3 | Water-Filling optimal CDF F\*(x)=min{(R−1)((1+1/(b−1))ˣ−1),1} | ✅ VERIFIED (machine precision) |
| C4 | Lemma 5.1: R-robust ⟺ both conditions (iff) | ✅ VERIFIED (both directions) |
| C5 | Experiments: 5–20% consistency gains vs point-prediction | 🧪 REFUTED AS STATED — awaiting judge; Table 2 gives 1.19–16.99% |

**Judged baseline: 8/10.** C1–C4 remain unchanged and verified. The new deterministic C5 audit regenerates all ten Purohit baseline cells, checks the robustness LP, and shows that the paper's own displayed values contradict the claimed 5–20% range. If the judge accepts the refutation as verified, the target is 10/10.
