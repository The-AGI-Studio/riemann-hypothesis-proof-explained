"""Finite colength control for the common module in the divisor chapter."""

from itertools import product


def minimum_exponent(rows, prime):
    """Find the smallest capped determinant valuation of two correcting rows."""
    modulus = prime**2
    minimum = 2
    for (a, b), (c, d) in product(rows, repeat=2):
        determinant = (a * d - b * c) % modulus
        if determinant % prime:
            return 0
        if determinant:
            minimum = 1
    return minimum


def main():
    prime = 5
    vectors = tuple(product(range(prime**2), repeat=2))
    first = tuple(v for v in vectors if v[0] % prime == 0)
    second = tuple(v for v in vectors if v[1] % prime == 0)
    common = tuple(v for v in first if v[1] % prime == 0)

    # The desired gauge is at most one exactly when the numerator is divisible.
    assert (0, 1) in first and (0, 1) not in second
    assert (1, 0) in second and (1, 0) not in first
    first_cost = minimum_exponent(first, prime)
    second_cost = minimum_exponent(second, prime)
    common_cost = minimum_exponent(common, prime)
    assert (first_cost, second_cost, common_cost) == (1, 1, 2)

    # Reduction caps the valuation at two. The actual matrix 5I attains it.
    assert (prime, 0) in common and (0, prime) in common
    assert prime * prime == 25
    print("Individual costs 1 and 1. Common cost 2. Twist-by-twist choice fails.")


if __name__ == "__main__":
    main()
