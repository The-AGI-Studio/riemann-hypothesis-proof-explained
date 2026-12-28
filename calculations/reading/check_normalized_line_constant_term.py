"""Finite controls for the two line branches and their normalization."""

from argparse import ArgumentParser
from cmath import exp, pi
from fractions import Fraction
from math import isclose, prod


def branch(e):
    if e >= 0:
        return "cone", e + 1, e + 1
    return "dual", e + 1, -e


def squared_multiplier(q, x, magnitude):
    return Fraction(q) ** (2 * x - 1) * magnitude ** 2


def reciprocal_product(q, e, magnitudes):
    positive = q ** (e * e) * prod(magnitudes[j] ** 2 for j in range(1, abs(e) + 1))
    return Fraction(positive) if e >= 0 else Fraction(1, positive)


def check_branch(candidate, cases):
    for e, expected in cases.items():
        side, signed, x = candidate(e)
        if (side, signed, x) != expected:
            raise ValueError(f"e={e} returned {(side, signed, x)}, expected {expected}")


def check_gauss_at_five():
    chi = {1: 1, 2: 1j, 3: -1j, 4: -1}
    root = exp(2j * pi / 5)

    def fourier(a):
        return sum(chi[z].conjugate() * root ** (a * z) for z in chi) / 5

    gauss = fourier(1)
    assert isclose(abs(gauss) ** 2, 1 / 5, abs_tol=1e-13)
    assert abs(fourier(0)) < 1e-13
    assert all(abs(fourier(a) - gauss * chi[a]) < 1e-13 for a in chi)
    assert abs(fourier(2) - gauss * chi[2].conjugate()) > 0.8


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--disable-branch-check", action="store_true")
    args = parser.parse_args()
    cases = {
        -3: ("dual", -2, 3),
        -2: ("dual", -1, 2),
        -1: ("dual", 0, 1),
        0: ("cone", 1, 1),
        1: ("cone", 2, 2),
        2: ("cone", 3, 3),
    }
    magnitudes = {1: 2, 2: 3, 3: 7}
    for e, (_, _, x) in cases.items():
        assert squared_multiplier(5, x, magnitudes[x]) * reciprocal_product(
            5, e, magnitudes
        ) == reciprocal_product(5, e + 1, magnitudes)
    if not args.disable_branch_check:
        check_branch(branch, cases)

    # The candidates encode different ways of confusing the branch arguments.
    for name, candidate in (
        ("signed argument in dual exponent", lambda e: (branch(e)[0], e + 1, e + 1)),
        ("flipped signed argument", lambda e: (branch(e)[0], -(e + 1), branch(e)[2])),
        ("boundary assigned to wrong cone", lambda e: ("cone", 0, 1) if e == -1 else branch(e)),
    ):
        try:
            if not args.disable_branch_check:
                check_branch(candidate, cases)
        except ValueError:
            continue
        raise AssertionError(f"Accepted planted defect: {name}")

    ones = {1: 1, 2: 1, 3: 1}
    before = reciprocal_product(5, -2, ones)
    correct = squared_multiplier(5, 2, 1) * before
    wrong_signed = squared_multiplier(5, -1, 1) * before
    wrong_flipped = squared_multiplier(5, 1, 1) * before
    assert (before, correct, wrong_signed, wrong_flipped) == (
        Fraction(1, 625), Fraction(1, 5), Fraction(1, 78125), Fraction(1, 125)
    )

    # At x=2 the dual reading needs both the |t| junction and the conjugate inverse.
    norm_t = Fraction(5)
    assert norm_t ** (1 - 2) / norm_t == (1 / norm_t) ** 2
    assert norm_t ** (1 - 2) != (1 / norm_t) ** 2
    # The Gauss square is Q^-1 and the translation contributes Q^(2x).
    assert Fraction(1, 5) * 5 ** 4 == 125
    assert Fraction(1, 5) * Fraction(5) ** -4 == Fraction(1, 3125)
    k = 2
    assert -k + 1 > -k
    assert not (-k - 1 + 1 > -k)
    check_gauss_at_five()
    print("Six signed cases match the reciprocal recursion with unequal L-magnitudes.")
    print("Three planted branch errors rejected. Gauss square at 5 is 1/5.")
    print("e=-2, Q=5: correct 1/5, signed exponent 1/78125, flipped exponent 1/125.")


if __name__ == "__main__":
    main()
