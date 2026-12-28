"""Exact arithmetic controls for the private marked Hecke transfer chapter."""

from argparse import ArgumentParser
from math import inf


def valuation(value, prime):
    if value == 0:
        return inf
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def check_edge_sum(drop_edge):
    prime = 13
    # Slopes 0 through 12 and the line (0, 1) give the index-13 lattices.
    representatives = [(1, slope) for slope in range(prime)]
    infinity = (0, 1)
    representatives.append(infinity)
    if drop_edge:
        representatives.remove(infinity)
    coefficients = [1 if line == infinity else prime for line in representatives]
    total = sum(coefficients)
    observed = len(representatives), total, valuation(total, prime)
    if observed != (14, 170, 0):
        raise AssertionError(f"Hecke edge sum (edges, sum, valuation): {observed}")
    print(f"Hecke edge sum: {observed[0]} edges, sum {total}, valuation {observed[2]}.")


def check_exponents():
    transfer_cost = 6
    lift_loss = -5
    scalings = (9, 4)
    exponent = sum(scalings) + lift_loss
    exponents = [exponent]
    for scaling in scalings:
        exponent += transfer_cost - scaling
        exponents.append(exponent)
    assert exponents == [8, 5, 7]
    assert exponent == len(scalings) * transfer_cost + lift_loss
    clamped = exponents[0] + sum(max(0, transfer_cost - s) for s in scalings)
    assert clamped == 10 and clamped != exponent
    print("Marked exponent: 8, 5, 7. Clamping the signed increment gives 10.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--drop-edge", action="store_true", help="plant one missing edge")
    arguments = parser.parse_args()
    check_edge_sum(arguments.drop_edge)
    check_exponents()


if __name__ == "__main__":
    main()
