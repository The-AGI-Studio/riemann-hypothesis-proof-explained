"""Finite controls for the equal-rank chapter. Run with --self-test."""

import argparse
from fractions import Fraction
from math import pi


def require_match(observed, expected, *, disabled=False):
    if not disabled and observed != expected:
        raise ValueError(f"expected {expected!r}, observed {observed!r}")


def controls(*, disabled=False):
    q = 5
    n = 2
    half_density = Fraction(1, q) ** (n // 2)
    right_integral = 1 / half_density
    a, u, d = Fraction(1, q), Fraction(q), 1
    line_modulus = a ** (2 * d + 1)
    pre_modulus = u ** (2 * d + 1) / (a * u) ** d
    mass = Fraction(3, 2)
    k = 2
    lower_rank = 2 * k
    lower_exponent = 0 - lower_rank // 2
    cases = (
        ("normalized integral over the compact local subgroup", 1, 1, 3),
        ("supported translate at a uniformizer", half_density * right_integral, 1, right_integral),
        ("probability mean on the source radical", 4 * 1, 4, 4 * 3),
        ("target modulus and source Levi numerator", line_modulus * pre_modulus, 1, line_modulus),
        ("one-coordinate coherent-state Gaussian", pi / pi, 1.0, pi),
        ("arbitrary-vector branch for the small signs", all(s == -1 for s in (-1,) * (2 * k)), True,
         all(s == -1 for s in (1, -1, -1, -1))),
        ("top signature transport", (6 * k + 2, 4 * k + 2, 2 * k + 1), (14, 10, 5),
         (6 * k + 2, 4 * k + 2, 2 * k)),
        ("last evaluation in the strict continuation interval", lower_exponent + 1 > -k, True,
         lower_exponent > -k),
        ("rank-two upper pair, positive-argument last step", 0 - (0 // 2) + 1, 1, 0),
        ("true quotient mass for the bottom finite identity datum", mass * 1, Fraction(3, 2), 1),
        ("rank-zero equal-pair cone with its quotient mass", mass * 2, 3, 2),
        ("empty determinant keeps the vacuum", mass * 1, Fraction(3, 2), mass * 0),
    )

    for label, clean, expected, plant in cases:
        try:
            require_match(clean, expected, disabled=disabled)
        except ValueError as error:
            raise AssertionError(f"Clean case failed: {label}") from error
        try:
            require_match(plant, expected, disabled=disabled)
        except ValueError:
            continue
        raise AssertionError(f"Planted defect accepted: {label}")
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.add_argument("--disable-detector", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    count = controls(disabled=args.disable_detector)
    print(f"{count} clean controls passed and {count} paired defects rejected.")


if __name__ == "__main__":
    main()
