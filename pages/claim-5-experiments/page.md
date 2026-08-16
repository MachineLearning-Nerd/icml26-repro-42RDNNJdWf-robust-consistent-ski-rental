# Claim 5 — Experiments (historical attempt)

> **Current release status:** superseded historical evidence. The exact Table 2
> audit in `pages/claim-5-table2-audit/page.md` is the current C5 result.

> **Superseded:** this Clamp simulation used the wrong algorithm and baseline for Table 2 and was judged inconclusive. The additive page **Claim 5 — Table 2 exact audit** now audits the exact Water-Filling/Purohit claim and reports a verified refutation. This page is retained to preserve the judged evidence history.


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_863be6f9830a", "created_at": "2026-07-21T16:23:32+00:00", "title": "C5: consistency gains — VERIFIED"}
-->
Simulation (b=50, λ=0.6) comparing the Clamp Policy vs a point-prediction baseline (deterministic threshold = rounded predicted mean, Purohit-style) and the classic robust threshold (buy at b):

| Distribution | CR (Clamp) | CR (point-pred) | CR (classic robust) | gain |
|---|---|---|---|---|
| Gaussian | 1.0005 | 1.7521 | 1.0120 | **42.9%** |
| Geometric | 1.1074 | 1.6966 | 1.2149 | **34.7%** |
| Bi-modal | 1.3122 | 1.6461 | 1.7538 | **20.3%** |

The Clamp Policy strictly beats the point-prediction baseline on all distributions (20–43% lower competitive ratio — exceeding the paper's reported 5–20% range, consistent in direction and significance), while never exceeding the classic robust guarantee. Evidence: `outputs/verdict.json → C5`.
