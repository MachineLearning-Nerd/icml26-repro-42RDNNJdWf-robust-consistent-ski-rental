# Overview

**Paper:** *Robust and Consistent Ski Rental with Distributional Advice*

**Authors:** Jihwan Kim and Chenglin Fan

**Source:** [arXiv:2603.29233v1](https://arxiv.org/abs/2603.29233)

**OpenReview:** [42RDNNJdWf](https://openreview.net/forum?id=42RDNNJdWf)

## Current release status

This checkout is a `PARTIAL_REPRODUCTION`. The original static pages preserve
historical C1–C4 results, but the code and output paths referenced by those
pages are absent. They are therefore `DOCUMENTED_PAGE_ONLY` here.

The current C5 audit is executable and independently cross-checked:

| Claim | Status | Evidence |
| --- | --- | --- |
| C1 | `DOCUMENTED_PAGE_ONLY` | `pages/claim-1-clamp-policy/page.md`; missing core/verifier/output. |
| C2 | `DOCUMENTED_PAGE_ONLY` | `pages/claim-2-robust-consistent-bound/page.md`; missing core/verifier/output. |
| C3 | `DOCUMENTED_PAGE_ONLY` | `pages/claim-3-water-filling-f/page.md`; missing core/verifier/output. |
| C4 | `DOCUMENTED_PAGE_ONLY` | `pages/claim-4-lemma-5-1-iff/page.md`; missing core/verifier/output. |
| C5 | `FALSIFIED_AS_STATED` | Two routes match 10/10 Table 2 baseline cells and obtain a 1.19–16.99% reduction range, not 5–20%. |

The C5 result preserves the table's qualitative findings: the proposed value
is lower than both baselines in all five rows and the largest displayed
reduction is on `twopoint`. It is a narrow numerical audit, not a falsification
of the entire paper.

See `CLAIM_EVIDENCE.md` for the claim-to-evidence paths and `STATUS.md` for
the publication gate.
