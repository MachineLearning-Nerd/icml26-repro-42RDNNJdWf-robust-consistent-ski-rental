# Robust and Consistent Ski Rental audit report

**Paper:** *Robust and Consistent Ski Rental with Distributional Advice*

**Authors:** Jihwan Kim and Chenglin Fan

**Source:** [arXiv:2603.29233v1](https://arxiv.org/abs/2603.29233)

**Overall status:** `PARTIAL_REPRODUCTION`

The current checkout preserves historical pages for four theoretical claims,
but not the code or output files those pages reference. Those claims are
therefore recorded as `DOCUMENTED_PAGE_ONLY`.

The exact Table 2 audit is different: the NumPy/SciPy and standard-library
routes independently regenerate the ten displayed Purohit baseline cells. The
displayed rows show strict improvement and a bimodal maximum, but the ten
pairwise reductions are 1.19%–16.99%, not 5%–20%. The release marks that
numeric statement `FALSIFIED_AS_STATED` and does not generalize the result to
the full paper.
