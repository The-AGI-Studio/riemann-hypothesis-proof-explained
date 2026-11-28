"""Reproduce selected finite examples from Chapters 4 and 6."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from fractions import Fraction
from itertools import product
from math import factorial


def matrix_product(left, right):
    """Multiply two matrices indexed by rows and columns."""
    columns = tuple(zip(*right, strict=True))
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column, strict=True)) for column in columns)
        for row in left
    )


def cut_order(shift, width, distance, level, jump):
    """Return the order after applying the cut's depth condition."""
    shift_at_zero = shift if level == 0 else 0
    order = -jump - shift_at_zero
    depth = -jump + shift_at_zero + (width if level <= distance else 0)
    return depth if order > 0 else min(depth, 0)


def move_order(level, jump):
    """Return the weaker order from the two cuts in the worked example."""
    prior_order = 0 if level < 2 else cut_order(0, 3, 2, level - 2, jump)
    return min(cut_order(0, 3, 2, level, jump), prior_order)


def main():
    derivative = Fraction(3**3, factorial(2) * factorial(1)) * factorial(2)
    assert derivative == 27
    print(f"Derivative at scale 3 for X1^2 X2: {derivative}")

    orders = [move_order(level, jump) for level, jump in enumerate((2, 12, 4))]
    depths = [1, 10, 2]
    sums = [order + depth for order, depth in zip(orders, depths, strict=True)]
    assert orders == [0, -9, -1] and sums == [1, 1, 1]
    assert all(value >= bound for value, bound in zip(sums, (1, 1, -2), strict=True))
    print(f"Long-gap move orders: {orders}; with rest depths: {sums}")

    modulus, slope, z_phi, z_gamma = 125, 2, 3, 31
    residual = z_gamma - slope * z_phi
    kernel = [x for x in range(modulus) if 5 * x % modulus == 0]
    assert (5 * z_gamma - 10 * z_phi) % modulus == 0
    assert residual == 25 and residual in kernel and len(kernel) == 5
    assert 26 not in kernel
    print(f"Tie residual: {residual} modulo {modulus}; kernel size: {len(kernel)}")

    v = ((1, 2), (0, 1))
    m = ((4, 6), (0, 4))
    m_prime = ((4, 1), (0, 4))
    assert matrix_product(v, m) == ((4, 14), (0, 4))
    raw_product = matrix_product(m, m_prime)
    remainder = tuple(
        tuple((625 if i == j else 0) - raw_product[i][j] for j in range(2))
        for i in range(2)
    )
    assert remainder == ((609, -28), (0, 609))
    assert all(entry % 7 == 0 for row in matrix_product(v, remainder) for entry in row)
    print(f"Matrix remainder 625 I - M M': {remainder}")

    for alpha, d, zeta in product((1, Fraction(2, 3)), (1, 3), (-2, -1, 1, 2)):
        y = zeta - 1
        polynomial = (1 - alpha * d * (1 + y)) * (1 + y - Fraction(d, alpha))
        pair = (1 - alpha * zeta * d) * (1 - Fraction(d, alpha * zeta))
        assert polynomial == zeta * pair
    assert -((-1) - 1) ** 2 == -4
    print("Paired Euler factors at alpha = d = 1 and zeta = -1 give -4 after multiplication by zeta.")

    shift = 10
    assert min(x**2 + (x + shift) ** 2 for x in range(-shift, shift + 1)) == 50
    exponent, degree_budget = 2, 3
    overlap_bound = Fraction((4 * (degree_budget + exponent)) ** exponent, shift ** (2 * exponent))
    assert overlap_bound == Fraction(1, 25)
    print(f"Gaussian-overlap bound at distance {shift}: {overlap_bound} times the squared norm.")


if __name__ == "__main__":
    main()
