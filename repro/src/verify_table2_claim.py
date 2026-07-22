#!/usr/bin/env python3
"""Deterministic audit of Claim 5 / Table 2 in arXiv:2603.29233."""

from __future__ import annotations

import math

import numpy as np
from scipy.optimize import linprog


B = 50
R = 1.7
FAMILIES = ("unif100", "unif200", "gauss", "geom", "twopoint")
PAPER = {
    "unif100": (1.1612, 1.1782, 1.1866),
    "unif200": (1.3331, 1.3492, 1.3643),
    "gauss": (1.3375, 1.4195, 1.4169),
    "geom": (1.2879, 1.4114, 1.4183),
    "twopoint": (1.0415, 1.2448, 1.2547),
}


def distribution(name: str) -> tuple[np.ndarray, np.ndarray]:
    if name == "unif100":
        days = np.arange(1, 101)
        probabilities = np.ones(100)
    elif name == "unif200":
        days = np.arange(1, 201)
        probabilities = np.ones(200)
    elif name == "gauss":
        days = np.arange(1, 151)
        probabilities = np.exp(-0.5 * ((days - 50.0) / 12.0) ** 2)
    elif name == "geom":
        days = np.arange(1, 601)
        probabilities = 0.05 * 0.95 ** (days - 1)
    elif name == "twopoint":
        days = np.array([30, 120])
        probabilities = np.array([0.7, 0.3])
    else:
        raise ValueError(name)
    return days, probabilities / probabilities.sum()


def cost_vector(
    days: np.ndarray, probabilities: np.ndarray, horizon: int
) -> np.ndarray:
    buy_days = np.arange(1, horizon + 1)
    realized_cost = np.where(
        days[:, None] < buy_days[None, :],
        days[:, None],
        B + buy_days[None, :] - 1,
    )
    return (probabilities[:, None] * realized_cost).sum(axis=0)


def purohit_branch(length: int) -> tuple[np.ndarray, np.ndarray]:
    buy_days = np.arange(1, length + 1)
    ratio = (B - 1) / B
    probabilities = ratio ** (length - buy_days) / (
        B * (1 - ratio**length)
    )
    return buy_days, probabilities


def baseline_consistency(
    days: np.ndarray, probabilities: np.ndarray
) -> tuple[float, float]:
    lam = 1 / B - math.log(1 - (1 + 1 / B) / R)
    short_days, short_probabilities = purohit_branch(math.floor(lam * B))
    long_days, long_probabilities = purohit_branch(math.ceil(B / lam))
    horizon = max(int(days.max()) + 1, int(short_days[-1]), int(long_days[-1]))
    costs = cost_vector(days, probabilities, int(horizon))
    optimum = costs.min()
    short = float(short_probabilities @ costs[short_days - 1] / optimum)
    long = float(long_probabilities @ costs[long_days - 1] / optimum)
    tail_probability = float(probabilities[days >= B].sum())
    majority = short if tail_probability > 0.5 else long
    mixture = tail_probability * short + (1 - tail_probability) * long
    return majority, mixture


def robust_lp_consistency(
    days: np.ndarray, probabilities: np.ndarray
) -> tuple[float, float]:
    horizon = int(days.max()) + 1
    buy_days = np.arange(1, horizon + 1)
    costs = cost_vector(days, probabilities, horizon)

    rows: list[np.ndarray] = []
    bounds: list[float] = []
    for season_length in range(1, B):
        row = np.zeros(horizon)
        active = buy_days <= season_length
        row[active] = (buy_days[active] - 1) + (B - season_length)
        rows.append(row)
        bounds.append((R - 1) * season_length)
    rows.append(buy_days - 1)
    bounds.append((R - 1) * B)

    matrix = np.asarray(rows)
    upper = np.asarray(bounds)
    result = linprog(
        costs,
        A_ub=matrix,
        b_ub=upper,
        A_eq=np.ones((1, horizon)),
        b_eq=np.array([1.0]),
        bounds=(0, None),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    max_violation = max(
        0.0,
        float((matrix @ result.x - upper).max()),
        abs(float(result.x.sum()) - 1.0),
    )
    return float(result.fun / costs.min()), max_violation


def reduction(candidate: float, baseline: float) -> float:
    return 100 * (baseline - candidate) / baseline


def main() -> None:
    matching = 0
    reductions: list[tuple[str, float]] = []
    lp_values: list[str] = []
    max_lp_violation = 0.0

    for family in FAMILIES:
        days, probabilities = distribution(family)
        majority, mixture = baseline_consistency(days, probabilities)
        expected_majority, expected_mixture = PAPER[family][1:]
        matching += f"{majority:.4f}" == f"{expected_majority:.4f}"
        matching += f"{mixture:.4f}" == f"{expected_mixture:.4f}"

        ours = PAPER[family][0]
        reductions.append((family, reduction(ours, expected_majority)))
        reductions.append((family, reduction(ours, expected_mixture)))

        lp_value, violation = robust_lp_consistency(days, probabilities)
        lp_values.append(f"{family}:{lp_value:.4f}")
        max_lp_violation = max(max_lp_violation, violation)
        if lp_value > ours + 0.0001:
            raise AssertionError(f"LP certificate exceeds displayed value for {family}")

    below_five = sorted(
        family
        for family in FAMILIES
        if all(value < 5 for name, value in reductions if name == family)
    )
    largest_family, largest_reduction = max(reductions, key=lambda item: item[1])
    minimum_reduction = min(value for _, value in reductions)
    at_least_five = sum(value >= 5 for _, value in reductions)

    assert matching == 10
    assert below_five == ["unif100", "unif200"]
    assert largest_family == "twopoint"
    assert max_lp_violation <= 1e-7

    print("claim=Table 2 percentage range and largest-gain statement")
    print(f"baseline_cells_matching_table={matching}/10")
    print(
        "paper_pairwise_reduction_percent_range="
        f"{minimum_reduction:.2f}..{largest_reduction:.2f}"
    )
    print(f"paper_pairwise_comparisons_ge_5_percent={at_least_five}/10")
    print("paper_distributions_below_5_percent=" + ",".join(below_five))
    print(f"largest_gain_distribution={largest_family}")
    print("lp_optimal_consistency=" + ",".join(lp_values))
    print(f"lp_max_robustness_violation={max_lp_violation:.1e}")
    print("verdict=REFUTED_AS_STATED")
    print(
        "reason=Table 2 supports strict improvement and a bimodal maximum, "
        "but its displayed range is 1.19-16.99%, not 5-20%."
    )


if __name__ == "__main__":
    main()
