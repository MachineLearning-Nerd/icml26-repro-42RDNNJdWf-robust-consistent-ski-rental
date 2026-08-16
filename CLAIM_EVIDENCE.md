# Claim-to-evidence ledger

Paper: *Robust and Consistent Ski Rental with Distributional Advice* by Jihwan
Kim and Chenglin Fan, arXiv [2603.29233v1](https://arxiv.org/abs/2603.29233).

## C1 — Clamp Policy, Definition 4.1

- Statement: clamp the predicted-optimal threshold to
  `[ceil(lambda*b), floor(b/lambda)]`.
- Historical page: `pages/claim-1-clamp-policy/page.md`.
- Historical producer references: `repro/src/core.py`, `repro/src/verify.py`,
  and `outputs/verdict.json`.
- Current status: `DOCUMENTED_PAGE_ONLY`.
- Boundary: none of the referenced producer/output files is in the current
  Git tree, so the embedded historical `VERIFIED` label is not treated as a
  fresh release result.

## C2 — Robust-Consistent Bound, Theorem 4.4

- Statement: the Clamp Policy satisfies the minimum of the robust term
  `1 + 1/lambda - 1/b` and the Wasserstein-error consistency term.
- Historical page: `pages/claim-2-robust-consistent-bound/page.md`.
- Current status: `DOCUMENTED_PAGE_ONLY`.
- Boundary: the page's executable references are absent; no theorem-level
  verification is claimed by this release.

## C3 — Water-Filling CDF, Theorem 5.2

- Statement: the monotone-case optimizer has the recorded truncated geometric
  CDF and saturates the robustness constraints on its active region.
- Historical page: `pages/claim-3-water-filling-f/page.md`.
- Current status: `DOCUMENTED_PAGE_ONLY`.
- Boundary: the page records a machine-precision result, but the producer and
  output it names are absent.

## C4 — Robustness iff, Lemma 5.1

- Statement: a randomized stopping policy is `R`-robust iff the finite-prefix
  constraints and the tail-moment constraint both hold.
- Historical page: `pages/claim-4-lemma-5-1-iff/page.md`.
- Current status: `DOCUMENTED_PAGE_ONLY`.
- Boundary: the historical buy-on-day-2 negative control cannot be rerun from
  the current tree because its core/output producer is absent.

## C5 — Table 2 consistency experiment

- Statement audited: the Water-Filling policy improves consistency by roughly
  5–20% over point-prediction baselines, with the largest gains on bimodal and
  geometric distributions.
- Primary source: [arXiv HTML, Section 6.1 and Table 2](https://arxiv.org/html/2603.29233).
- Reproduction page: `pages/claim-5-table2-audit/page.md`.
- Primary producer: `repro/src/verify_table2_claim.py`.
- Independent producer: `repro/src/verify_table2_independent.py`.
- Committed outputs: `repro/outputs/claim5_primary.json` and
  `repro/outputs/claim5_independent.json`.
- Primary result: all 10 baseline cells match; reductions are 1.19%–16.99%;
  six of ten pairwise comparisons reach 5%; neither reaches 20%; both uniform
  families are below 5%; maximum is `twopoint`; LP violation is `1.4e-14`.
- Independent result: the same 10/10 match, 5/5 strict-improvement rows,
  1.19% minimum, 16.99% maximum, and `twopoint` maximum.
- Status: `FALSIFIED_AS_STATED` for the numeric 5–20% range sentence.
- Interpretation: the result does not falsify the proposed algorithms or the
  qualitative strict-improvement observation; it falsifies the stated numeric
  range as supported by the displayed table.

## Negative controls and historical supersession

The earlier `pages/claim-5-experiments/page.md` describes a Clamp simulation
that used the wrong algorithm/baseline for Table 2. It is retained as history
and explicitly superseded by the exact Table 2 audit. The current C5 result is
produced only by the two named scripts and committed output records.
