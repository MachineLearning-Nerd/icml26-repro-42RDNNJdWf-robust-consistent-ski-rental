# ICML 2026 — Robust and Consistent Ski Rental with Distributional Advice

Paper-first reproduction audit for *Robust and Consistent Ski Rental with
Distributional Advice*.

- Paper: [arXiv:2603.29233v1](https://arxiv.org/abs/2603.29233)
- Paper HTML: [arXiv HTML](https://arxiv.org/html/2603.29233)
- OpenReview: [42RDNNJdWf](https://openreview.net/forum?id=42RDNNJdWf)
- Published repository: <https://github.com/MachineLearning-Nerd/icml26-robust-consistent-ski-rental-audit>

## Current verdict

Overall status: **`PARTIAL_REPRODUCTION`**.

| Claim | Current status | What the current checkout establishes |
| --- | --- | --- |
| C1 | `DOCUMENTED_PAGE_ONLY` | The static page records a Clamp Policy check, but its referenced `core.py`, `verify.py`, and `outputs/verdict.json` are absent. |
| C2 | `DOCUMENTED_PAGE_ONLY` | The static page records the robust-consistent bound, but the executable producer is absent from this checkout. |
| C3 | `DOCUMENTED_PAGE_ONLY` | The static page records a Water-Filling certificate, but the executable producer is absent from this checkout. |
| C4 | `DOCUMENTED_PAGE_ONLY` | The static page records both directions of Lemma 5.1, but the executable producer is absent from this checkout. |
| C5 | `FALSIFIED_AS_STATED` | Two executable routes reproduce all ten displayed Table 2 baseline cells and show that the stated 5–20% range is actually 1.19–16.99%. |

`FALSIFIED_AS_STATED` applies to the numerical range claim in Table 2, not to
the paper's entire algorithmic contribution. The displayed table still shows
strict improvement in all five rows and its largest reduction on the bimodal
(`twopoint`) family.

## Paper in brief

The paper studies ski rental with a predicted distribution over the season
length. It proposes a deterministic Clamp Policy for imperfect predictions and
a randomized Water-Filling Algorithm subject to robustness constraints. The
paper's central bound combines a distribution-free term with a
Wasserstein-error consistency term; its experiment section compares the
Water-Filling policy with Purohit-style point-prediction baselines.

## Claim production and evidence

### C1 — Clamp Policy

The historical page is `pages/claim-1-clamp-policy/page.md`. It describes
Definition 4.1, but the referenced `repro/src/core.py`, `repro/src/verify.py`,
and `outputs/verdict.json` are not tracked. The current audit therefore keeps
this as page-only evidence.

### C2 — Robust-Consistent Bound

The historical page is `pages/claim-2-robust-consistent-bound/page.md`. It
records the robust term `1 + 1/lambda - 1/b` and the consistency term from
Theorem 4.4, but its executable producer is missing. It is not counted as a
fresh reproduction.

### C3 — Water-Filling optimum

The historical page is `pages/claim-3-water-filling-f/page.md`. It records the
closed-form monotone-case CDF and a machine-precision residual, but the code
and output named by that page are missing. It remains page-only.

### C4 — Lemma 5.1 robustness characterization

The historical page is `pages/claim-4-lemma-5-1-iff/page.md`. It states the
finite-prefix and tail-moment conditions and a buy-on-day-2 negative control,
but the referenced core and output files are missing. It remains page-only.

### C5 — Table 2 experiment claim

The current executable evidence is:

- `repro/src/verify_table2_claim.py`: NumPy/SciPy route that reconstructs the
  five distributions, both Purohit baseline branches, and the finite robustness
  LP.
- `repro/src/verify_table2_independent.py`: standard-library-only route that
  independently reconstructs the distributions, baseline PMFs, and table
  arithmetic.
- `repro/outputs/claim5_primary.json` and
  `repro/outputs/claim5_independent.json`: committed results.
- `pages/claim-5-table2-audit/page.md`: readable source-to-result explanation.

Both routes match 10/10 displayed baseline cells, show strict improvement in
5/5 rows, and identify `twopoint` as the largest reduction. The pairwise
reductions range from 1.19% to 16.99%; `unif100` and `unif200` are below 5%
against both baselines. This directly contradicts the paper's sentence that
the improvements are roughly 5–20%.

## Reproduce the current audit

```bash
uv run --with numpy --with scipy python repro/src/verify_table2_claim.py
python3 repro/src/verify_table2_independent.py
python3 verify_final.py
```

The first command uses an ephemeral `uv` environment because no dependency
lockfile is present. The second route uses only the Python standard library.
The verifier checks the documentation surface, committed C5 outputs, manifest
hashes, branch set, and commit attribution.

## Repository contents

- `repro/src/` — the two current C5 producers.
- `repro/outputs/` — committed C5 result records.
- `pages/` — the original Trackio static pages, corrected where their
  historical scope could be mistaken for current executable evidence.
- `CLAIM_EVIDENCE.md` — claim-to-evidence ledger and limitations.
- `SOURCE_AUDIT.md` — paper/source and missing-file audit.
- `BRANCH_AUDIT.md` — branch roles and cleanup record.
- `CITATION.cff` and `AUTHOR_THANK_YOU.md` — citation and author note.
- `EVIDENCE_MANIFEST.json` and `verify_final.py` — integrity and release gate.

## Thank you

Thank you to the paper authors for making this research available for study. The full acknowledgment is in [`AUTHOR_THANK_YOU.md`](AUTHOR_THANK_YOU.md).

## Branches and attribution

The source checkout contains only `main`; no `orx/*` branch exists. The final
publication surface retains only `main`. Reachable commits are normalized to
`MachineLearning-Nerd <37579156+MachineLearning-Nerd@users.noreply.github.com>`.

## Scope boundary

This repository is an independent audit, not an author implementation or an
endorsement. A page-only result is preserved for provenance but is not promoted
to a verified claim. The exact C5 refutation is narrow: it audits the displayed
Table 2 values and the stated percentage-range sentence.

See [STATUS.md](STATUS.md), [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md),
[REPORT.md](REPORT.md), and [CITATION.cff](CITATION.cff) for the release
record.
