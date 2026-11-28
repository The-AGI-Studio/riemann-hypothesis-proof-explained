"""Check the rank-two matrix illustration with integer polynomial coefficients."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from collections import defaultdict


def multiply(left, right):
    """Multiply polynomials whose exponents are triples for T, X and Y."""
    result = defaultdict(int)
    for powers1, value1 in left.items():
        for powers2, value2 in right.items():
            powers = tuple(a + b for a, b in zip(powers1, powers2, strict=True))
            result[powers] += value1 * value2
    return {powers: value for powers, value in result.items() if value}


def main():
    constant = (0, 0, 0)
    t = (1, 0, 0)
    x = (0, 1, 0)
    product = multiply({constant: 2, t: -1}, {constant: 3, t: -1})
    product[x] = -1
    assert product == {constant: 6, t: -5, (2, 0, 0): 1, x: -1}

    det_b = {powers: value for powers, value in product.items() if powers[0] == 0}
    multiplier = multiply(det_b, {(0, 1, 1): 5})
    assert multiplier == {(0, 1, 1): 30, (0, 2, 1): -5}
    assert multiplier[(0, 1, 1)] != 25

    print("Eliminant: (2 - T)(3 - T) - X = T^2 - 5T + 6 - X")
    print("Determinant at T = 0: 6 - X")
    print("Multiplier: 5 (6 - X) XY = 30XY - 5X^2Y")
    print("Coefficient of XY: 30")


if __name__ == "__main__":
    main()
