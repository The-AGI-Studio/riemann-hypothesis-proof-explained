"""Finite controls for the numerical interfaces in the translated moment budget."""
import argparse
from fractions import Fraction as Q


def controls():
    """Use admitted exponent bounds and small exact fixtures for the joins."""
    b = 1000
    k, n, f = 20_000, 2, 20_000
    r = k + 2 * n - 1
    x = Q(1, b**4)
    cutoff_loss = 1 + f * (12 * n**3 * r + 400 * r**2 + 2 * k + k**3)
    return [
        ("kernel decay pays the integrated row cost",
         cutoff_loss <= 2 * r**3 * f,
         cutoff_loss <= r**3 * f),
        ("two levels each contribute f residue factors",
         (7**4)**2 * (11**4)**2 == (7 * 11)**8,
         (7**4)**2 * (11**4)**2 == (7 * 11)**16),
        ("residue count fits the squared row budget",
         23 * r**2 * f + 40 <= 2 * k**3 * f,
         23 * r**2 * f + 40 <= 2 * k**2 * f),
        ("row sum is squared before taking the block moment",
         Q(1, 4)**2 + Q(1, 4)**2 <= Q(1, 2)**2,
         Q(1, 4)**2 + Q(1, 4)**2 <= Q(1, 4)**2),
        ("raw links divide by the covolume squared",
         Q(18, 3**2) <= Q(16, 8),
         Q(18, 3) <= Q(16, 8)),
        ("different-link budget spends one tail scale",
         Q(1, 2**9) <= Q(1, 2**4),
         Q(1, 2**3) <= Q(1, 2**4)),
        ("both square-root losses fit the shared remainder",
         2 * Q(1, b**20) <= Q(1, b**15),
         2 * Q(1, b**20) <= Q(1, b**20)),
        ("off-link squared cost needs kf at least forty",
         Q(1, b**40) <= Q(1, b**40),
         Q(1, b**39) <= Q(1, b**40)),
        ("full fixer buys one side, near-Bessel buys both",
         (7**2, 7**4) == (49, 2401),
         (7**4, 7**2) == (49, 2401)),
        ("terminal links retain two eighths and the cross term",
         (1 + 1)**2 == 2 * (1 + 1) == Q(8, 2),
         1 + 1 == Q(8, 2)),
        ("scalar count includes the identity coset",
         {1, 2, 4} | {3, 6, 5} == set(range(1, 7)),
         {2, 4} | {3, 6, 5} == set(range(1, 7))),
        ("scalar count and Gram cap fit the quarter budget",
         2 * 25 * 2 <= Q(400, 4),
         3 * 25 * 2 <= Q(400, 4)),
        ("mass-ratio margin pays for all f fixed places",
         11 * k * f - 6 * k * f >= 23 * f + 1,
         6 * k * f - 6 * k * f >= 23 * f + 1),
        ("open loss leaves room for the climbing recurrence",
         (1 + x)**2 <= 1 + 4 * x,
         (1 + x)**2 <= 1 + x),
        ("the recurrence needs its own coefficient",
         (1 + 4 * x) / (1 - x) <= 1 + 9 * x,
         (1 + 4 * x) / (1 - x) <= 1 + 4 * x),
        ("target-dimension comparison cancels degree and mass",
         (7 * 5 * 3) * Q(11**2, 5 * 3) == 7 * 11**2,
         (7 * 5 * 3) * Q(11**2, 5) == 7 * 11**2),
        ("spreading cap is on the squared full translated moment",
         9 * x <= Q(1, 8 * b**2),
         9 * Q(1, b**2) <= Q(1, 8 * b**2)),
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
