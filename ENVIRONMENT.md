# Environment and reproduction boundary

## Commands used

```bash
uv run --with numpy --with scipy python repro/src/verify_table2_claim.py
python3 repro/src/verify_table2_independent.py
python3 verify_final.py
```

The primary route needs NumPy and SciPy. The `uv run --with` form supplies
those packages ephemerally because the original checkout has no dependency
manifest or lockfile. The independent route uses only the Python standard
library.

## Observed results

- Primary C5 route: `verdict=REFUTED_AS_STATED`, 10/10 baseline cells, range
  `1.19..16.99`, and LP maximum violation `1.4e-14`.
- Independent C5 route: `verdict=REFUTED_AS_STATED`, 10/10 baseline cells,
  5/5 strict-improvement rows, and the same reduction range.
- Current release verifier: `PASS` after the attribution and branch cleanup.

These are finite numerical checks of the displayed Table 2 values. They are
not a replacement for the absent author code or for the paper's full
experimental protocol.
