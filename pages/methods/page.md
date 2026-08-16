# Methods

## Current executable surface

The current checkout contains two C5 producers:

1. `repro/src/verify_table2_claim.py` reconstructs the five Table 2
   distributions, both Purohit-style baseline branches, the ten displayed
   cells, and a finite SciPy HiGHS robustness LP.
2. `repro/src/verify_table2_independent.py` independently reconstructs the
   distributions, baseline PMFs, and table arithmetic using only the Python
   standard library.

Their committed result records are
`repro/outputs/claim5_primary.json` and
`repro/outputs/claim5_independent.json`.

## Historical page boundary

The C1–C4 pages describe a clean-room core with threshold costs, offline OPT,
CDF/moment constraints, Clamp, and Water-Filling checks. The pages refer to
`repro/src/core.py`, `repro/src/verify.py`, and `outputs/verdict.json`, but those
files are not present in the current Git tree. The release does not recreate or
silently trust them; C1–C4 remain page-only.

## C5 interpretation

The Table 2 audit uses `(b, R) = (50, 1.7)`, regenerates the displayed
Purohit-majority and Purohit-mixture baselines, computes ordinary relative
reductions, and checks the finite robustness LP. The independent route repeats
the table arithmetic without NumPy or SciPy. Both routes agree that the
displayed numeric range is 1.19–16.99%.
