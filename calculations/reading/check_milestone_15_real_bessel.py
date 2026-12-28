"""Exact arithmetic models of the normalization used in the real Bessel chapter."""

import argparse
from fractions import Fraction
from math import prod


def check_normalization(fault):
    degree = 3
    coordinates = 9
    raw_mass = 4
    period = degree * raw_mass
    squared_scale = Fraction(coordinates * degree, period)
    if fault == "divide-by-period":
        squared_scale = Fraction(1, period**2)
    if fault == "omit-degree":
        squared_scale = Fraction(coordinates, period)
    assert squared_scale * raw_mass == coordinates, "full Gram trace"
    assert Fraction(coordinates, degree) == 3, "empty-word Schur constant"
    assert Fraction(coordinates**2, degree) == 27, "translate coefficient norm"


def check_reproduction(fault):
    character = (1, 1j, -1, -1j)
    for index, expected in enumerate(character):
        average = 0
        for group_element, coefficient in enumerate(character):
            kernel = coefficient if fault == "reverse-conjugation" else coefficient.conjugate()
            average += kernel * character[(index + group_element) % len(character)]
        assert average / len(character) == expected, "right reproduction"


def check_frame(fault):
    kappa = -2
    root_level = 3
    if fault == "discard-scale-sign":
        kappa = abs(kappa)
    first_scale = Fraction(kappa, root_level)
    top_scale = Fraction(1, root_level)
    assert first_scale * (1 / first_scale) == 1, "hyperbolic pairing"
    assert -9 * top_scale**2 == -1, "negative line"
    assert top_scale / first_scale == Fraction(-1, 2), "signed simple-root ratio"


def check_cut(fault):
    base, frame_size = 2, 1
    radius = base ** (6 * frame_size + 2)
    if fault == "use-decay-radius":
        radius = base ** (6 * frame_size)

    def cutoff(length):
        return max(0, min(1, 2 - Fraction(2 * length, radius)))

    lengths = (64, 128, 192, 256, 384)
    assert tuple(map(cutoff, lengths)) == (1, 1, Fraction(1, 2), 0, 0), "cut endpoints"
    assert 400 * 100**2 - 6 * 100**3 == -(2 * 100**3), "tail exponent at r=100, f=1"


def check_degree_products(fault):
    coordinates = (9, 2)
    degrees = (3, 5)
    if fault == "use-coordinate-count-for-degree":
        degrees = coordinates
    source_dimension = 2 * prod(coordinates)
    main_moment = Fraction(source_dimension**2, prod(degrees) * 4)
    assert source_dimension == 36, "source dimension"
    assert main_moment == Fraction(108, 5), "formal-degree product in the main moment"


CHECKS = (
    (check_normalization, "divide-by-period", "full Gram trace"),
    (check_normalization, "omit-degree", "full Gram trace"),
    (check_reproduction, "reverse-conjugation", "right reproduction"),
    (check_frame, "discard-scale-sign", "signed simple-root ratio"),
    (check_cut, "use-decay-radius", "cut endpoints"),
    (check_degree_products, "use-coordinate-count-for-degree", "formal-degree product in the main moment"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()

    for check in dict.fromkeys(check for check, _, _ in CHECKS):
        check(None)
    for check, fault, expected in CHECKS:
        try:
            check(None if args.disable_detector else fault)
        except AssertionError as error:
            assert str(error) == expected, (fault, str(error))
            print(f"Rejected {fault}: {error}")
        else:
            raise AssertionError(f"Accepted the planted fault {fault}")
    print("Five clean models passed and six planted errors were rejected.")


if __name__ == "__main__":
    main()
