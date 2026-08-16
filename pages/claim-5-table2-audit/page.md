# Claim 5 — Table 2 exact audit

**Current release status: `FALSIFIED_AS_STATED`.** This page is the current
executable C5 evidence surface; its two producers and committed outputs are
listed in `CLAIM_EVIDENCE.md`.

**Outcome: VERIFIED REFUTATION.** The claim is not numerically true as stated. Table 2 does show that the proposed policy strictly improves on both Purohit-style baselines in all five rows, and its largest displayed gain is on the bi-modal `twopoint` distribution. But the ten pairwise reductions span **1.19%–16.99%**, not 5%–20%; both uniform families are below 5% against both baselines.

## Exact claim audited

> Experiments show the Water-Filling Algorithm yields 5–20% consistency improvements over point-prediction baselines across diverse distributions, with the largest gains on bi-modal distributions (Table 2, Section 6).

This audit uses the ordinary relative reduction `(baseline - ours) / baseline` for each displayed Table 2 comparison:

| Distribution | Ours | Purohit (majority) | Purohit (mixture) | Reduction vs majority | Reduction vs mixture |
|---|---:|---:|---:|---:|---:|
| `unif100` | 1.1612 | 1.1782 | 1.1866 | 1.44% | 2.14% |
| `unif200` | 1.3331 | 1.3492 | 1.3643 | 1.19% | 2.29% |
| `gauss` | 1.3375 | 1.4195 | 1.4169 | 5.78% | 5.60% |
| `geom` | 1.2879 | 1.4114 | 1.4183 | 8.75% | 9.19% |
| `twopoint` | 1.0415 | 1.2448 | 1.2547 | 16.33% | 16.99% |

Only 6 of 10 comparisons reach 5%. None reaches 20%. The qualitative statements “strictly improves” and “largest gain on bi-modal” survive; the claimed numeric range does not.

## Independent CPU reproduction

`repro/src/verify_table2_claim.py` reconstructs all five distributions, maps `(b,R)=(50,1.7)` to Purohit's `lambda`, regenerates both branches of Purohit Algorithm 3, and matches all ten displayed baseline cells to four decimals. It also solves the finite Lemma 5.1 robustness LP for each distribution with SciPy HiGHS; the maximum primal violation is `1.4e-14`.

Command (Python 3.12.11, NumPy 2.5.1, SciPy 1.18.0):

```bash
python repro/src/verify_table2_claim.py
```

```output
claim=Table 2 percentage range and largest-gain statement
baseline_cells_matching_table=10/10
paper_pairwise_reduction_percent_range=1.19..16.99
paper_pairwise_comparisons_ge_5_percent=6/10
paper_distributions_below_5_percent=unif100,unif200
largest_gain_distribution=twopoint
lp_optimal_consistency=unif100:1.1318,unif200:1.3331,gauss:1.2351,geom:1.2658,twopoint:1.0414
lp_max_robustness_violation=1.4e-14
verdict=REFUTED_AS_STATED
reason=Table 2 supports strict improvement and a bimodal maximum, but its displayed range is 1.19-16.99%, not 5-20%.
```

`repro/src/verify_table2_independent.py` is a standard-library-only cross-check. It independently constructs the distributions and the two Purohit branch PMFs, then repeats the table arithmetic.

```bash
python repro/src/verify_table2_independent.py
```

```output
independent_check=standard_library
baseline_cells_matching_table=10/10
strict_improvement_rows=5/5
minimum_pairwise_reduction_percent=1.19
maximum_pairwise_reduction_percent=16.99
distributions_with_both_reductions_below_5=unif100,unif200
largest_pairwise_reduction_distribution=twopoint
verdict=REFUTED_AS_STATED
```

## Source and integrity record

- Primary claim source: `https://ar5iv.labs.arxiv.org/html/2603.29233`, Sections 1.1 and 6.1, Equations 4–6, Table 2, and Appendix D.7. Retrieved 2026-07-22 with SHA-256 `3d17434a6f7dbcf60824410b3e170159179c111571cd993668b1ff8d515582c5`.
- Baseline source: `https://ar5iv.labs.arxiv.org/html/2407.17712`, Section 2.3, Algorithm 3. Retrieved 2026-07-22 with SHA-256 `4fecb5068515ea9bfe5cafbd50ca72b2772f6b036735e55a6fb098c8c742b46a`.
- The OpenReview forum, attachment endpoint, and both API generations returned the same interactive challenge barrier on 2026-07-22. No supplementary bytes were guessed or substituted. Supplementary code is unnecessary for this narrow refutation because the contradiction is present in the paper's own displayed Table 2, and both baseline columns are independently regenerated.
- Script SHA-256: primary `441a8009bbfaaf8d7333175278c41e0ff2d69c503c81928f40989d2329af17c4`; independent `996d648467d80cc1b200b9d073be7d10f978561d9d667b5812411a0a6e96d3ab`.

This page supersedes the earlier Clamp simulation for Claim 5. That simulation tested a different algorithm and baseline and was correctly judged inconclusive; it remains in the logbook as historical evidence rather than being deleted.
