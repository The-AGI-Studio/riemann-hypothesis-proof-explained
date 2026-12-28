"""Finite controls for the two weak lower-chain coefficient budgets."""

import argparse
from fractions import Fraction
from math import gcd


def fixtures():
    # The two independent logarithmic contributions at a toy input.
    yield "M exponent", "m_cost", (1, 2, 1, 7, 42), (1, 2, 1, 7, 14)
    yield "N exponent", "n_cost", (1, 2, 1, 3, 6), (1, 2, 1, 3, 3)
    yield "expanded allowance", "expanded", (64, 25, 1600), (64, 25, 64)
    yield "direct allowance", "direct", (64, 64), (64, 1600)
    yield "one residue at each pi place", "class_count", (
        5, 2, (2, 3), 4, 5**10, 5**16, 5**32
    ), (5, 2, (2, 3), 4, 5**20, 5**16, 5**32)
    yield "same numerical datum", "one_datum", (
        ("D", 100), ("D", 100), ("D", 100)
    ), (("D", 100), ("D", 100), ("Dprime", 100))
    yield "expanded tuple is admissible for qN", "tuple", (
        3, 5, Fraction(1), Fraction(1, 5), 15
    ), (3, 5, Fraction(1), Fraction(1, 5), 3)
    yield "outside qN the scaled entry stays integral", "tuple", (
        3, 5, Fraction(7), Fraction(1, 7), 15
    ), (3, 5, Fraction(1), Fraction(1, 7), 15)
    yield "coefficient bound with empty Q", "arch", ((), (3, -1), 4), ((), (3, -1), 3)
    yield "archimedean call needs empty Q", "arch", ((), (1,), 4), ((3,), (1,), 4)
    yield "coefficient ring remains integral at N", "integral", (
        3, 5, Fraction(1, 3)
    ), (3, 5, Fraction(1, 5))
    yield "collect equal translations", "collected", (
        ((0, 2), (0, -1), (1, 2)), {0: 1, 1: 2}
    ), (((0, 2), (0, -1), (1, 2)), {0: -1, 1: 2})
    yield "projection keeps the zero class", "project", (
        (5, 0, 0, 0, 0), 5
    ), ((5, 1, 0, 0, 0), 6)
    yield "joint invariance of the sum", "joint", (
        ((1, 0), (0, 1)), (1, 1)
    ), (((1, 0), (0, 1)), (1, 2))
    yield "coefficient cost enters squared norms twice", "square", (11, 22), (11, 11)
    yield "level-prime gauge uses local units for nonempty Q", "level", (
        5, 3, (Fraction(1, 3), Fraction(31, 9)), 2, 1, 3, 12
    ), (5, 3, (Fraction(1, 5), Fraction(31, 9)), 2, 1, 3, 12)
    yield "level-prime scalar and chain losses both enter", "level", (
        5, 3, (Fraction(1, 3),), 2, 1, 3, 12
    ), (5, 3, (Fraction(1, 3),), 2, 1, 3, 6)


def accepts(kind, fixture):
    if kind == "m_cost":
        f, m, rank, log_m, claimed = fixture
        return claimed == 3 * f * m * rank**2 * log_m
    if kind == "n_cost":
        f, m, rank, log_n, claimed = fixture
        return claimed == f * m * rank * log_n
    if kind == "expanded":
        principal, gluing, claimed = fixture
        return claimed == principal * gluing
    if kind == "direct":
        principal, claimed = fixture
        return claimed == principal
    if kind == "class_count":
        prime, f, middle_ranks, rank, count, sharp, loose = fixture
        half_exponent = f * len(middle_ranks) * rank
        return (
            count == prime ** (f * sum(middle_ranks))
            and count <= sharp == prime**half_exponent
            and sharp <= loose == prime ** (2 * half_exponent)
        )
    if kind == "one_datum":
        principal_input, gluing_input, target_input = fixture
        return principal_input == gluing_input == target_input
    if kind == "tuple":
        q, prime, multiplier, entry, modulus = fixture
        denominator = (multiplier * entry).denominator
        while gcd(denominator, modulus) > 1:
            denominator //= gcd(denominator, modulus)
        return modulus == q * prime and denominator == 1
    if kind == "arch":
        places, coefficients, cap = fixture
        return not places and sum(map(abs, coefficients)) <= cap
    if kind == "integral":
        q, prime, coefficient = fixture
        return gcd(q, prime) == 1 and coefficient.denominator % prime != 0
    if kind == "collected":
        terms, claimed = fixture
        coefficients = {}
        for translation, value in terms:
            coefficients[translation] = coefficients.get(translation, 0) + value
        return {t: value for t, value in coefficients.items() if value} == claimed
    if kind == "project":
        projected_classes, claimed = fixture
        return all(value == 0 for value in projected_classes[1:]) and projected_classes[0] == claimed
    if kind == "joint":
        basis, coefficients = fixture
        first, second = (sum(c * v[j] for c, v in zip(coefficients, basis)) for j in range(2))
        return (first, second) == (second, first)
    if kind == "square":
        log_norm, log_norm_squared = fixture
        return log_norm_squared == 2 * log_norm
    if kind == "level":
        prime, q, coefficients, m, f, b, claimed = fixture
        return (
            gcd(prime, q) == 1
            and all(c.denominator % prime != 0 for c in coefficients)
            and claimed == m * f * b + sum(f * b for _ in range(m))
        )
    raise ValueError(f"Unknown control: {kind}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", required=True, action="store_true")
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    controls = list(fixtures())
    failures = []
    for name, kind, clean, weakened in controls:
        if not (args.disable_detector or accepts(kind, clean)):
            failures.append(f"clean control rejected: {name}")
        if args.disable_detector or accepts(kind, weakened):
            failures.append(f"weakened control accepted: {name}")
    if failures:
        print("\n".join(failures))
        return 1
    print(f"Accepted {len(controls)} clean controls and rejected {len(controls)} weakened controls.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
