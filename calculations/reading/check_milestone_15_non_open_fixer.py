#!/usr/bin/env python3
"""Exact finite controls for the milestone 15 non-open-fixer chapter."""

from argparse import ArgumentParser
from itertools import product


I = ((1, 0), (0, 1))
J = ((0, 1), (1, 0))
LOWER = ((1, 0), (1, 1))
E = (1, 0)
F2 = (0, 1)


def apply_mod_2(matrix, vector):
    return tuple(sum(x * y for x, y in zip(row, vector, strict=True)) % 2 for row in matrix)


def det_mod_2(matrix):
    (a, b), (c, d) = matrix
    return (a * d - b * c) % 2


def inverse_transpose_mod_2(matrix):
    (a, b), (c, d) = matrix
    if det_mod_2(matrix) != 1:
        raise ValueError("expected an invertible matrix over F2")
    return ((d, c), (b, a))


def gram_weight(*, unsquared=False):
    p = (1, 2)
    translated = ((1, 2), (2, 1))
    coefficients = tuple(sum(x * y for x, y in zip(p, v, strict=True)) for v in translated)
    weights = coefficients if unsquared else tuple(c**2 for c in coefficients)
    gram = tuple(sum(x * y * u * v for x, u in zip(p, t, strict=True)
                     for y, v in zip(p, t, strict=True)) for t in translated)
    return weights, gram


def stabilizers(*, wrong_dual=False):
    group = (I, LOWER)
    covector = apply_mod_2(J, E)
    vector_mass = sum(apply_mod_2(s, E) == E for s in group)
    dual_action = group if wrong_dual else tuple(inverse_transpose_mod_2(s) for s in group)
    return vector_mass, sum(apply_mod_2(s, covector) == covector for s in dual_action)


def fourier_count(*, unnormalized=False):
    group = tuple(((a, b), (c, d)) for a, b, c, d in product(F2, repeat=4)
                  if det_mod_2(((a, b), (c, d))))
    covector = apply_mod_2(J, E)
    minors = tuple(sum(x * y for x, y in zip(covector, apply_mod_2(s, E), strict=True)) % 2
                   for s in group)
    left_kernel_count = sum(y * minor % 2 == 0 for y, minor in product(F2, minors))
    character_sum = sum((-1)**(y * minor * v) for y, v, minor in product(F2, F2, minors))
    vector_mass = sum(apply_mod_2(s, E) == E for s in group)
    dual_mass = sum(apply_mod_2(inverse_transpose_mod_2(s), covector) == covector for s in group)
    normalization = 1 if unnormalized else len(F2)
    q = len(F2)
    return (q * minors.count(0), left_kernel_count, character_sum // normalization,
            2 * len(group) + q**2 * max(vector_mass, dual_mass), vector_mass, dual_mass)


def exponent(*, wrong_rank=False):
    n, k = 2, 4000
    ambient_rank = k + 2 * n - 1
    minor_size = ambient_rank if wrong_rank else n - 1
    return 11 * (2 * minor_size + ambient_rank), 12 * k


def open_at_place(*, include_full=False):
    grams = (((1, 0), (0, 0)), J)
    return tuple(gram[0][0] != 0 and (not include_full or det_mod_2(gram) != 0) for gram in grams)


def weighted_union(*, fails_anywhere=False):
    weights = (1, 2, 3, 4)
    defects_at_w = ({0, 1}, {1, 2})
    bad_at_w = set.union(*defects_at_w)
    bad_at_other_place = {0, 2, 3}
    bad = bad_at_w | bad_at_other_place if fails_anywhere else bad_at_w & bad_at_other_place
    return sum(weights[i] for i in bad), sum(weights[i] for defect in defects_at_w for i in defect)


def require_equal(actual, expected, disabled):
    if not disabled and actual != expected:
        raise AssertionError(f"expected {expected}, got {actual}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    cases = (
        ("Gram weight", gram_weight(), gram_weight(unsquared=True), ((25, 16), (25, 16))),
        ("conjugate stabilizer", stabilizers(), stabilizers(wrong_dual=True), (1, 1)),
        ("Fourier count", fourier_count(), fourier_count(unnormalized=True), (4, 8, 8, 20, 2, 2)),
        ("exponent", exponent(), exponent(wrong_rank=True), (44055, 48000)),
        ("tested orders", open_at_place(), open_at_place(include_full=True), (True, False)),
        ("witness and union", weighted_union(), weighted_union(fails_anywhere=True), (4, 8)),
    )
    for name, clean, mutation, expected in cases:
        require_equal(clean, expected, args.disable_detector)
        try:
            require_equal(mutation, expected, args.disable_detector)
        except AssertionError:
            print(f"{name}: clean {clean}; rejected {mutation}")
        else:
            raise SystemExit(f"{name}: planted defect escaped")


if __name__ == "__main__":
    main()
