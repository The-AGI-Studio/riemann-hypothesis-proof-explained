"""Exact finite models for the branching character and restriction scalar."""

from fractions import Fraction
from math import prod


def wedge_block(g1, g2, z, vector, determinant_power):
    pair_weights = g1 * g2, g1 * z, g2 * z
    twist = Fraction(g1 * g2 * z) ** determinant_power
    return tuple(twist * weight * value for weight, value in zip(pair_weights, vector))


def shorten(vector):
    return vector[1:]


def squared_norm(vector):
    return sum(value**2 for value in vector)


def squared_modulus(number):
    real, imaginary = number
    return real**2 + imaginary**2


def inverse(number):
    real, imaginary = number
    norm = squared_modulus(number)
    return Fraction(real, norm), Fraction(-imaginary, norm)


def split_valuations():
    # The two 5-adic embeddings of i have these residues modulo 25.
    root = 7
    assert root % 5 == 2 and (root**2 + 1) % 25 == 0
    valuations = []
    for image in (root, -root):
        pi, conjugate_pi = 2 + image, 2 - image
        assert pi % 25 != 0 and conjugate_pi % 25 != 0
        valuations.append((int(pi % 5 == 0), int(conjugate_pi % 5 == 0)))
    return valuations


def require_expected(actual, expected):
    if actual != expected:
        raise ValueError(f"expected {expected}, got {actual}")


def reject_change(actual, expected):
    try:
        require_expected(actual, expected)
    except ValueError:
        return
    raise AssertionError("an altered result passed")


def main():
    g1, g2, z = 2, 3, 5
    vector = (1, 3, 4)
    for e in (0, -2):
        actual = shorten(wedge_block(g1, g2, z, vector, e))
        target = tuple(Fraction(g1 * g2) ** e * g * v for g, v in zip((g1, g2), shorten(vector)))
        expected = tuple(Fraction(z) ** (1 + e) * value for value in target)
        require_expected(actual, expected)
        reject_change(target, expected)
        reject_change(tuple(z * value for value in target) if e else tuple(z**2 * value for value in target), expected)
    require_expected(shorten(wedge_block(g1, g2, z, vector, 0)), (30, 60))

    # Keeping a full height-two column records a determinant of the target GL(2).
    e = -2
    full_height_output = wedge_block(g1, g2, z, vector, e)[0]
    require_expected(full_height_output, Fraction(z) ** e * Fraction(g1 * g2) ** (e + 1) * vector[0])
    reject_change(Fraction(z) ** e * Fraction(g1 * g2) ** e * vector[0], full_height_output)

    conjugate_pi = (2, -1)
    scale = inverse(conjugate_pi)
    require_expected(scale, (Fraction(2, 5), Fraction(1, 5)))
    require_expected((squared_norm(vector), squared_norm(shorten(vector))), (26, 25))
    raw_sq = squared_norm(shorten(vector))
    correct_sq = raw_sq * squared_modulus(scale)
    require_expected(correct_sq, 5)
    require_expected(squared_modulus(conjugate_pi), 5)  # the signed d = -1 case
    reject_change(raw_sq * squared_modulus(conjugate_pi), correct_sq)
    reject_change(raw_sq, correct_sq)
    # Compare squares to test the wrong ordinary factor without irrational arithmetic.
    reject_change(raw_sq**2 * squared_modulus(scale), correct_sq**2)
    reject_change(raw_sq * squared_modulus(scale)**2, correct_sq)

    places = split_valuations()
    require_expected(places, [(0, 1), (1, 0)])
    source_values = [1, 0]  # 5 in the supported component, 1 in the other component.
    transported = [v - v_conjugate for v, (_, v_conjugate) in zip(source_values, places)]
    require_expected(transported, [0, 0])
    wrong_conjugate = [v - v_pi for v, (v_pi, _) in zip(source_values, places)]
    require_expected(wrong_conjugate, [1, -1])
    reject_change(wrong_conjugate, transported)
    reject_change([v + v_conjugate for v, (_, v_conjugate) in zip(source_values, places)], transported)

    size_constant = prod((2, 35**2, 3**8))
    require_expected(size_constant, 16_074_450)
    assert size_constant < 17_000_000
    assert 6 * 17_000_000 * 80 <= 100**6
    print("Branching controls passed: block (30, 60), Gram squares 26 -> 25 -> 5,")
    print("level valuations [0, 0] vs [1, -1], and 11 altered calculations rejected.")


if __name__ == "__main__":
    main()
