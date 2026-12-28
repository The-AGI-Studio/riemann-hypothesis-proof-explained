"""Finite controls for the matched-grid chapter."""

import argparse
from cmath import exp, pi
from fractions import Fraction
from itertools import product


def determinant_2x2(matrix, modulus):
    a, b, c, d = matrix
    return (a * d - b * c) % modulus


def gl_order(rank, q, length=1):
    count = q ** ((length - 1) * rank**2)
    for dimension in range(rank):
        count *= q**rank - q**dimension
    return count


def inverse_or_zero(value):
    return 1 / value if value else 0


def graph_controls():
    chi = {0: 0, 1: 1, 2: 1j, 3: -1j, 4: -1}
    graph = 2
    matches = []
    for matrix in product(range(5), repeat=4):
        det = determinant_2x2(matrix, 5)
        if det == 0:
            continue
        top, _, bottom, _ = matrix
        inverse_bottom = (-bottom * pow(det, -1, 5) % 5, top * pow(det, -1, 5) % 5)
        right = inverse_bottom[1]
        row_weight = chi[right].conjugate() if inverse_bottom[0] == graph * right % 5 else 0
        column_weight = chi[top].conjugate() if bottom == -graph * top % 5 else 0
        matches.append(row_weight == chi[det] * column_weight)
    assert len(matches) == gl_order(2, 5)
    row_sum = sum(chi[t].conjugate() * chi[t] * 3 for t in range(5))
    column_sum = sum(chi[t].conjugate() * chi[t] * 6j for t in range(5))
    return matches, (row_sum, column_sum)


def gauss_controls():
    chi = {0: 0, 1: 1, 2: -1}
    zeta = exp(2j * pi / 3)
    gaussian = sum(chi[d] * zeta**d for d in range(3))
    free_block = sum(zeta**s for s in range(3))
    inverse_norm_squared = abs(3 * gaussian) ** 2
    return abs(free_block) < 1e-10, round(inverse_norm_squared)


def controls():
    graph_matches, sums = graph_controls()
    free_vanishes, gauss_norm = gauss_controls()
    field_order = sum(
        determinant_2x2(matrix, 2) == 1 for matrix in product(range(2), repeat=4)
    )
    ring_order = sum(
        determinant_2x2(matrix, 4) % 2 == 1 for matrix in product(range(4), repeat=4)
    )
    shear_average = sum(Fraction({1: 1, 2: 7}[(-2) % 3], 3) for _ in range(3))
    c, kappa, line = 2j, 4, Fraction(1, 3)
    beta = (c / kappa).conjugate()
    adjoints = (2j, -1j, 1j, 3)
    adjoint_product = adjoints[0] * adjoints[1] * adjoints[2] * adjoints[3]
    triangle_upper = 6
    turn_denominator = c / float(line)
    diagonal_period = (kappa * 3 / turn_denominator, line**2)
    return [
        ("primitive row and column cuts", all(graph_matches), True, False),
        ("graph character cancels on both sides", sums, (12, 24j), (0, 24j)),
        ("semilocal determinant modulus", Fraction(1, 5) ** 2, Fraction(1, 25), 1),
        ("split-character phases", 1j * 1, -1j / (-1j / 1j), -1j),
        ("upper/lower character correction", (1j / 1, 1 / (-1j)), (1j, 1j), (1j, -1j)),
        ("finite group orders", (field_order, ring_order), (gl_order(2, 2), gl_order(2, 2, 2)), (6, 6)),
        ("empty determinant and level", gl_order(0, 5), 1, 0),
        ("averaged next datum and minus sign", shear_average, 1, 7),
        ("relative index at the last level", gl_order(3, 2) // (2 ** (1 + 2)), 21, 168),
        ("triangle conjugate reciprocal", inverse_or_zero(beta.conjugate()), -2j, 2j),
        ("zero square and nonzero denominator", 0 / c * triangle_upper, 0, triangle_upper),
        ("nonzero first return rules out zero on a nonzero base", (3 * 2, 0), (6, 0), (0, 0)),
        ("Fourier free block and matrix Gauss norm", (free_vanishes, gauss_norm), (True, 27), (True, 3)),
        ("reversal factor before conjugating", adjoint_product, 6j, -6j),
        ("off-diagonal period", kappa * 3 / c, -6j, 6j),
        ("diagonal finite-line reversal", diagonal_period, (-2j, Fraction(1, 9)), (-6j, Fraction(1, 9))),
        ("zero-period turn keeps a unit denominator", (0 / turn_denominator * 3, turn_denominator), (0, 6j), (0, 0)),
        ("trivial-twist Gram branch", (0 * 7, abs(2 + 1j) ** 2 > 0), (0, True), (1, True)),
    ]


def run(disable_detector=False):
    cases = controls()
    for name, actual, expected, plant in cases:
        if not disable_detector and actual != expected:
            raise ValueError(f"clean {name}: expected {expected}, found {actual}")
        if disable_detector or plant == expected:
            raise ValueError(f"plant accepted: {name}")
    print(f"{len(cases)} clean, {len(cases)} plants rejected")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    run(parser.parse_args().disable_detector)
