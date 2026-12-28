"""Exact, finite arithmetic checks for the short-source normalization chapter."""

import argparse
from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd


POINTS = tuple(product(range(2), repeat=2))


def difference(values, coordinate):
    return {
        p: values[p] - values[tuple(v ^ (i == coordinate) for i, v in enumerate(p))]
        for p in POINTS
    }


def ramify(values, coordinates):
    for coordinate in coordinates:
        values = difference(values, coordinate)
    return values


def check_equal(actual, expected):
    if actual != expected:
        raise ValueError(f"expected {expected!r}; found {actual!r}")


def observations():
    for exponents in POINTS:
        vector = {p: (-1) ** sum(i * j for i, j in zip(exponents, p)) for p in POINTS}
        yield (
            f"ramification on {exponents}",
            max(v * v for v in ramify(vector, (0, 1)).values()),
            16 if exponents == (1, 1) else 0,
        )
    vector = {p: (-1) ** sum(p) for p in POINTS}
    yield "missing ramifying factor", max(v * v for v in ramify(vector, (0,)).values()), 16

    gap = Fraction(-3, 2)
    yield "negative floor", gap - floor(gap), Fraction(1, 2)
    yield "negative ceiling", gap - ceil(gap), Fraction(1, 2)

    factors = {2: floor(Fraction(5, 2) - Fraction(1, 4)), 3: floor(-Fraction(1, 4))}
    c_b = Fraction(2) ** -factors[2] * Fraction(3) ** -factors[3]
    yield "rational factor", c_b, Fraction(3, 4)
    gain = 2 ** 5
    yield "squared cancellation", gain * c_b ** 2, 18
    yield "single power in squared norm", gain * c_b, 18

    level_prime = 5
    yield "level-prime eligibility", tuple(q for q in (1, 2, 5, 10) if gcd(level_prime, q) == 1), (1, 2)
    yield "blanket level-prime exclusion", (), (1, 2)
    yield "block determinant", (5 ** 1) * (5 ** 2), 125
    yield "omitted translate determinant", 5 ** 1, 125
    yield "final absorption", 4 * 5 ** 3 + 3 <= 5 ** 4, True
    yield "insufficient log bound", 4 * 4 ** 3 + 3 <= 4 ** 4, True


ALTERED = {
    "missing ramifying factor",
    "negative ceiling",
    "single power in squared norm",
    "blanket level-prime exclusion",
    "omitted translate determinant",
    "insufficient log bound",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true", help="plant a detector failure")
    args = parser.parse_args()
    detector = (lambda actual, expected: None) if args.disable_detector else check_equal
    clean, rejected, failures = [], [], []
    for label, actual, expected in observations():
        try:
            detector(actual, expected)
        except ValueError as exc:
            if label in ALTERED:
                rejected.append(label)
            else:
                failures.append(f"{label}: {exc}")
        else:
            if label in ALTERED:
                failures.append(f"accepted altered case: {label}")
            else:
                clean.append(f"{label} = {actual}")
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")
    print("\n".join(clean))
    print(f"{len(clean)} clean cases; {len(rejected)} altered cases rejected")


if __name__ == "__main__":
    main()
