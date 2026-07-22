# Conclusion


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_89225eda603a", "created_at": "2026-07-21T16:23:35+00:00", "title": "Conclusion + Scope & cost"}
-->
**Outcome:** Claims C1–C4 remain banked and unchanged. Claim C5's previous Clamp simulation was inconclusive because it tested the wrong algorithm and baseline. The additive Table 2 audit now **refutes C5 as stated**: all ten Purohit baseline cells regenerate exactly, the largest reduction is indeed bi-modal, but the displayed pairwise range is 1.19%–16.99%, not 5%–20%. Judged baseline remains **8/10** pending re-evaluation.

### Scope & cost
| | This reproduction | Full replication |
|---|---|---|
| Scope | C1–C4 preserved; exact C5 Table 2 claim audit | + TV-distance extension, broader benchmark sweep |
| Hardware | CPU-only (NumPy/SciPy + standard-library cross-check) | same (CPU-native problem) |
| Time | under one second of CPU | minutes |
| Cost | $0 (local) | $0 |
| Outcome | 8/10 judged; C5 awaiting judge | 10/10 target
