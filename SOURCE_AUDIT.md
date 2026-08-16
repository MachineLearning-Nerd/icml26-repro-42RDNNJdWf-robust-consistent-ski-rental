# Source audit

## Paper source

- Title: *Robust and Consistent Ski Rental with Distributional Advice*.
- Authors: Jihwan Kim and Chenglin Fan.
- Pinned source: [arXiv:2603.29233v1](https://arxiv.org/abs/2603.29233).
- Structured source: [arXiv HTML](https://arxiv.org/html/2603.29233).
- OpenReview record: [42RDNNJdWf](https://openreview.net/forum?id=42RDNNJdWf).
- Audited anchors: Definition 4.1, Theorem 4.4, Lemma 5.1, Algorithm 2/
  Algorithm 3, Section 6.1, Table 2, and Appendix D.7.

The source describes distributional advice over season length, a Clamp Policy,
robustness/consistency bounds, and a Water-Filling randomized policy. Table 2
uses `(b, R) = (50, 1.7)` and lists the five families `unif100`, `unif200`,
`gauss`, `geom`, and `twopoint`.

## Repository source

The original checkout is a one-commit static Trackio export. The only tracked
executable producers are:

- `repro/src/verify_table2_claim.py` — NumPy/SciPy primary audit, including a
  finite Lemma 5.1 robustness LP;
- `repro/src/verify_table2_independent.py` — standard-library cross-check.

The historical pages refer to these absent paths:

- `repro/src/core.py`;
- `repro/src/verify.py`;
- `outputs/verdict.json`.

The current release does not silently recreate those missing files. Their
absence is the reason C1–C4 are page-only.

## Baseline boundary

The C5 scripts reconstruct the Purohit-style baseline arithmetic needed to
check the displayed Table 2 values. They do not claim to reproduce an
unavailable author training or supplementary-code pipeline. The source page's
qualitative statements are separated from the exact numerical contradiction.
