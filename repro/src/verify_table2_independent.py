#!/usr/bin/env python3
"""Standard-library cross-check of the Table 2 baselines and percentages."""

from __future__ import annotations

import math


B = 50
R = 1.7
PAPER = {
    "unif100": (1.1612, 1.1782, 1.1866),
    "unif200": (1.3331, 1.3492, 1.3643),
    "gauss": (1.3375, 1.4195, 1.4169),
    "geom": (1.2879, 1.4114, 1.4183),
    "twopoint": (1.0415, 1.2448, 1.2547),
}


def distribution(name: str) -> tuple[list[int], list[float]]:
    if name == "unif100":
        days, weights = list(range(1, 101)), [1.0] * 100
    elif name == "unif200":
        days, weights = list(range(1, 201)), [1.0] * 200
    elif name == "gauss":
        days = list(range(1, 151))
        weights = [math.exp(-0.5 * ((day - 50) / 12) ** 2) for day in days]
    elif name == "geom":
        days = list(range(1, 601))
        weights = [0.05 * 0.95 ** (day - 1) for day in days]
    elif name == "twopoint":
        return [30, 120], [0.7, 0.3]
    else:
        raise ValueError(name)
    total = sum(weights)
    return days, [weight / total for weight in weights]


def expected_cost(days: list[int], probabilities: list[float], buy_day: int) -> float:
    return sum(
        probability * (day if day < buy_day else B + buy_day - 1)
        for day, probability in zip(days, probabilities)
    )


def branch_probabilities(length: int) -> list[float]:
    ratio = (B - 1) / B
    return [
        ratio ** (length - buy_day) / (B * (1 - ratio**length))
        for buy_day in range(1, length + 1)
    ]


def baselines(name: str) -> tuple[float, float]:
    days, probabilities = distribution(name)
    lam = 1 / B - math.log(1 - (1 + 1 / B) / R)
    short_length = math.floor(lam * B)
    long_length = math.ceil(B / lam)
    horizon = max(max(days) + 1, long_length)
    costs = [expected_cost(days, probabilities, day) for day in range(1, horizon + 1)]
    optimum = min(costs)
    short = sum(
        probability * costs[day - 1]
        for day, probability in enumerate(branch_probabilities(short_length), 1)
    ) / optimum
    long = sum(
        probability * costs[day - 1]
        for day, probability in enumerate(branch_probabilities(long_length), 1)
    ) / optimum
    tail_probability = sum(
        probability for day, probability in zip(days, probabilities) if day >= B
    )
    majority = short if tail_probability > 0.5 else long
    mixture = tail_probability * short + (1 - tail_probability) * long
    return majority, mixture


def main() -> None:
    matching = 0
    strict_rows = 0
    reductions: list[tuple[str, float]] = []
    below_five: list[str] = []

    for name, (ours, expected_majority, expected_mixture) in PAPER.items():
        majority, mixture = baselines(name)
        matching += f"{majority:.4f}" == f"{expected_majority:.4f}"
        matching += f"{mixture:.4f}" == f"{expected_mixture:.4f}"
        row_reductions = [
            100 * (expected_majority - ours) / expected_majority,
            100 * (expected_mixture - ours) / expected_mixture,
        ]
        reductions.extend((name, value) for value in row_reductions)
        strict_rows += ours < expected_majority and ours < expected_mixture
        if all(value < 5 for value in row_reductions):
            below_five.append(name)

    largest_name, largest = max(reductions, key=lambda item: item[1])
    smallest = min(value for _, value in reductions)
    assert matching == 10
    assert strict_rows == 5
    assert below_five == ["unif100", "unif200"]
    assert largest_name == "twopoint"

    print("independent_check=standard_library")
    print(f"baseline_cells_matching_table={matching}/10")
    print(f"strict_improvement_rows={strict_rows}/5")
    print(f"minimum_pairwise_reduction_percent={smallest:.2f}")
    print(f"maximum_pairwise_reduction_percent={largest:.2f}")
    print("distributions_with_both_reductions_below_5=" + ",".join(below_five))
    print(f"largest_pairwise_reduction_distribution={largest_name}")
    print("verdict=REFUTED_AS_STATED")


if __name__ == "__main__":
    main()
