"""Finite controls for the Fourier tests, stable span and sign argument."""

import argparse
from cmath import exp
from fractions import Fraction
from math import pi, sqrt


def split_gram(columns, form):
    left, right = columns
    return (right * form[0] * left, left * form[1] * right)


def outside_negative_line(form):
    return form != 0 and form > 0


def shear_support(shift):
    return {t for t in range(5) if (1 + t + shift) % 5 == 0}


def residue_gauss(index, weights):
    return sum(weight * exp(2j * pi * index * value / 5) for value, weight in enumerate(weights))


def polynomial_mean(power):
    return sum(exp(2j * pi * power * k / 7) for k in range(7)) / 7


def witness_terms(residues):
    k = (1, 0)
    l = (0, 1)
    x0 = tuple(l_i - 5 * k_i for k_i, l_i in zip(k, l))
    w = tuple(Fraction(-coordinate, 5) for coordinate in x0)
    terms = []
    for residue in residues:
        x = (w[0], w[1] + Fraction(residue, 5) * w[0])
        if residue and all(coordinate.denominator == 1 for coordinate in x):
            terms.append((residue, x))
    return terms


def matches(observed, expected):
    if isinstance(observed, complex):
        return abs(observed - expected) < 1e-10
    return observed == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    disabled = parser.parse_args().disable_detector

    skew_form = (1, -1)
    actual_q = (10, Fraction(1, 2))
    different = (5, -5)
    scaled_gram = split_gram(actual_q, skew_form)
    normalized_gram = tuple(Fraction(entry, divisor) for entry, divisor in zip(scaled_gram, different))
    source_support = shear_support(0)
    moved_support = shear_support(2)
    reindexed_support = {(t - 2) % 5 for t in source_support}
    quadratic_character = (0, 1, -1, -1, 1)
    unit_indicator = (0, 1, 1, 1, 1)
    root = exp(2j * pi / 5)
    character_at_two = 1j
    matched_value = 1 / character_at_two

    cases = [
        ("self-dual scale", normalized_gram, scaled_gram, (1, 1)),
        ("outside-class invertibility", (outside_negative_line(1), outside_negative_line(0)), (True, True), (True, False)),
        ("integral shear reindexing", moved_support, source_support, reindexed_support),
        ("nonunit index", residue_gauss(0, quadratic_character), residue_gauss(0, unit_indicator), 0),
        ("unit index", residue_gauss(1, quadratic_character), residue_gauss(0, quadratic_character), sqrt(5)),
        ("positive Fourier character", root, root.conjugate(), exp(2j * pi / 5)),
        ("positive shear witness", witness_terms(range(5)), witness_terms(range(2, 5)), [(1, (1, 0))]),
        ("stable-span weight", matched_value, character_at_two, abs(matched_value) * matched_value),
        ("rotation exponent", polynomial_mean(2 - 2 + 1), polynomial_mean(2 - 2), 0),
        ("zero period", (3 * 0) * 1, 1, 0),
    ]
    for name, clean, planted, expected in cases:
        if not matches(clean, expected):
            raise SystemExit(f"clean calculation failed: {name}: {clean!r} != {expected!r}")
        if disabled or matches(planted, expected):
            raise SystemExit(f"planted defect was accepted: {name}")
    print(f"{len(cases)} clean controls and {len(cases)} rejected plants.")


if __name__ == "__main__":
    main()
