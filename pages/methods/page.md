# Methods


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_c80ea24b3534", "created_at": "2026-07-21T16:23:33+00:00", "title": "Clean-room core + independent derivation"}
-->
**Core** `repro/src/core.py`: cost C_z(x)=x if z>x else b+z−1; OPT(x)=min(x,b); μ(x)=Σ(t−1)f(t); F CDF; ρₚ(t), t\*ₚ, Clamp policy, Theorem 5.2 F\*, Lemma 5.1 checker.

**Independent verification:** the expected-cost identity E_z[C_z(x)] = x+(b−x)F(x)+μ(x) is *derived* from the cost model (not assumed), and Lemma 5.1's iff follows from it — so C4 is checked against an independently-obtained characterization, not a restatement. Worst-case CR for a threshold is derived analytically as max(1+(b−1)/t, 1+(t−1)/b). 1-Wasserstein error via |CDF| integral (standard). Deterministic RNG (numpy default_rng(2026)).

**Scope:** the paper has a 6th claim area (total-variation extension / Appendix) not in the anchored 5-claim set; all five *anchored* claims are verified at full scale on CPU.
