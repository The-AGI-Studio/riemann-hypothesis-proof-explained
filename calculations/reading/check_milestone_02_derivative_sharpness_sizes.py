"""Finite controls for the numerical inputs to twelve-copy derivative sharpness."""

import argparse
from fractions import Fraction as Q


def controls():
    """Each pair has a matching example with one weakened premise or changed endpoint."""
    p, k, b = 3, 12, 180
    loss_count = 90
    off_weight = 1
    base = 17
    first_end = (-p) % base
    second_end = (-p)**3 % base
    sparse_starts = {1, first_end}
    crowded_starts = sparse_starts | {second_end}
    return [
        ("different division is pointwise",
         min(4, 16) >= 2, min(Q(1, 2), 128) >= 2),
        ("degree gate covers both endpoints",
         200 <= 242 <= 200 + 42, 200 <= 243 <= 200 + 42),
        ("short frame logarithmic bound keeps the small exponent",
         1 + 1 + 1 + 2 * (1 + 1 + 1) == 9,
         1 + 1 + 1 + 2 * (1 + 1 + 2) == 9),
        ("length threshold includes both frames",
         7 * 5 + 3 * (7 + 5) <= 71, 7 * 5 + 3 * (7 + 5) <= 70),
        ("multiplicity is three times the total degree",
         3 * (28 + 28) <= 168, 3 * (28 + 28) <= 167),
        ("degree allowance fits the ceil loss length",
         90 <= loss_count, 91 <= loss_count),
        ("truncated subtraction retains positive factors",
         min(range(max(4 - 6, 0) + 1, max(4 - 6, 0) + 7)) > 0,
         min(range(4 - 6 + 1, 4 - 6 + 7)) > 0),
        ("the non-split large-prime branch lies strictly above d",
         11 <= 11 < 13, 11 <= 11 < 11),
        ("short near-pair indices satisfy twice the exponent cutoff",
         2 * 3 < 9, 2 * 5 < 9),
        ("sparsity forbids two signed powers from the same start",
         not {1, first_end, second_end} <= sparse_starts,
         not {1, first_end, second_end} <= crowded_starts),
        ("ends and starts are disjoint",
         {first_end}.isdisjoint({1}), {first_end}.isdisjoint({1, first_end})),
        ("tail begins at the ceiling of the half-cutoff",
         2 * 5 >= 9, 2 * 4 >= 9),
        ("geometric tail buys k from n minus one",
         k <= p**3, k <= p**2),
        ("off-weight reserve uses the p at most k hypothesis",
         Q(1, k**2) <= Q(1, k * 11), Q(1, k**2) <= Q(1, k * 13)),
        ("off-weight reserve includes the initial error allowance",
         (4 + 1) * off_weight <= Q(b, k * p),
         (5 + 1) * off_weight <= Q(b, k * p)),
        ("valuation floor keeps the ceiling coefficient and unit slack",
         3 * Q(b, k * p) <= Q(loss_count, p) - 1,
         3 * Q(b, k * p) <= Q(loss_count // 2, p) - 1),
        ("factorial term and two loss factors cancel in the p-adic valuation",
         (17 + 2 * 5 - 7) + 7 - 2 * 5 == 17,
         (17 + 2 * 5 - 7) + 7 - 5 == 17),
        ("vacuum bound includes all twelve copies",
         12 * (3 * 7**2) == 1764, 6 * (3 * 7**2) == 1764),
        ("archimedean loss pays for both factors at every place",
         12 * 2 * 22 + 2 * 2 * 7 * 2 == 584,
         12 * 2 * 22 + 1 * 2 * 7 * 2 == 584),
        ("global witness must cover both local places at once",
         {1: {3, 5}, 2: {3}}[1] >= {3, 5}, {1: {3}, 2: {5}}[1] >= {3, 5}),
        ("later height adds the three auxiliary allowances",
         100 + 29 + 29 + 29 <= 100 + 3 * 29,
         100 + 29 + 29 + 29 <= 100 + 2 * 29),
    ]


def detect(statement, disabled):
    return disabled or statement


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    cases = controls()
    problems = []
    for name, clean, weakened in cases:
        if not detect(clean, args.disable_detector):
            problems.append(f"clean input rejected: {name}")
        if detect(weakened, args.disable_detector):
            problems.append(f"weakened input accepted: {name}")
    for problem in problems:
        print(problem)
    if problems:
        return 1
    print(f"{len(cases)} clean controls accepted and {len(cases)} weakened controls rejected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
