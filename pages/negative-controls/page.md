# Negative controls

## Current release

The current executable negative-control/cross-check surface is the independent
standard-library Table 2 route:
`repro/src/verify_table2_independent.py`. It reconstructs the same baselines
without calling the primary NumPy/SciPy implementation and reaches the same
`FALSIFIED_AS_STATED` C5 result.

The historical C4 buy-on-day-2 control and C2/C3 tightness checks are retained
in their original pages, but their referenced core/output producers are absent
from the current checkout. They are not counted as fresh executable evidence.
