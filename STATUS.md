# Reproduction status

Overall status: **`PARTIAL_REPRODUCTION`**.

| Claim | Status | Production path and boundary |
| --- | --- | --- |
| C1 — Clamp Policy | `DOCUMENTED_PAGE_ONLY` | `pages/claim-1-clamp-policy/page.md`; the referenced `core.py`, `verify.py`, and `outputs/verdict.json` are absent. |
| C2 — Theorem 4.4 bound | `DOCUMENTED_PAGE_ONLY` | `pages/claim-2-robust-consistent-bound/page.md`; no current executable producer is tracked. |
| C3 — Water-Filling CDF | `DOCUMENTED_PAGE_ONLY` | `pages/claim-3-water-filling-f/page.md`; no current executable producer is tracked. |
| C4 — Lemma 5.1 iff | `DOCUMENTED_PAGE_ONLY` | `pages/claim-4-lemma-5-1-iff/page.md`; no current executable producer is tracked. |
| C5 — Table 2 range | `FALSIFIED_AS_STATED` | `repro/src/verify_table2_claim.py` and `repro/src/verify_table2_independent.py` independently reproduce the displayed baselines and refute the printed 5–20% range. |

## C5 result

The primary route and standard-library route both report:

- 10/10 displayed Purohit baseline cells matched to four decimals;
- strict improvement in 5/5 distribution rows;
- pairwise reduction range 1.19%–16.99%;
- both uniform families below 5% against both baselines;
- the largest reduction on the `twopoint` bimodal family;
- primary finite-LP robustness violation `1.4e-14`.

The result falsifies the numeric range sentence as printed while preserving
the table's qualitative strict-improvement and bimodal-maximum observations.

## Publication gate

The strict paper-level gate is **not passed**. C1–C4 are historical page-only
records, and the current checkout does not contain the author experiment
pipeline or a complete end-to-end reproduction. C5 is an independently
reproduced, narrow falsification of a displayed numerical claim.
