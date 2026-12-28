"""Finite controls for the milestone 02 prime remainder calculation."""

import argparse
from fractions import Fraction as Q
from math import factorial


def kernel(argument, n, weight):
    return max(Q(0), Q(argument, n) - weight)


def residue_count(n, places, selected, modulus):
    return sum(((-n * residue) % modulus, label) in selected for residue, label in places)


def controls():
    # These finite fixtures isolate particular identities and endpoints.
    cutoff, split_cutoff, argument = 11, 5, 55
    low, high = Q(argument, cutoff), Q(argument, split_cutoff)
    yield "strict support endpoint", kernel(argument, cutoff, low) == 0, kernel(argument + 1, cutoff, low) == 0
    yield "earlier endpoint at high weight", kernel(argument, split_cutoff, high) == 0, kernel(argument, split_cutoff, low) == 0
    yield "positive left of cutoff", kernel(argument, cutoff - 1, low) > 0, kernel(argument, cutoff - 1, high) > 0
    yield "no contribution past cutoff", kernel(argument, cutoff + 1, low) == 0, Q(argument, cutoff + 1) - low == 0

    places = [(1, 0), (1, 1)]
    selected = {(4, 0)}
    yield "minus sign in place action", residue_count(6, places, selected, 5) == 1, residue_count(-6, places, selected, 5) == 1
    yield "class one restriction", residue_count(7, places, selected, 5) == 0, len(selected) == 0
    yield "chosen subset multiplicity", residue_count(6, places, selected, 5) == 1, len(places) == 1

    direct = kernel(argument, 6, high) + kernel(argument, 6, low)
    off_weight = kernel(argument, 6, low)
    correction = kernel(argument, 6, high) - off_weight
    yield "signed finite correction", 2 * off_weight + correction == direct, 2 * off_weight - correction == direct

    # Take independent values for the three signed remainders.
    a, count_a, count_b = 7, 4, 2
    at_x, at_x1, at_x1_mod_one = Q(3), Q(-2), Q(-1)
    remainder = 42
    yield "remainder centering", a * (count_b * (at_x - at_x1) + count_a * at_x1_mod_one) == remainder, a * (count_b * (at_x + at_x1) + count_a * at_x1_mod_one) == remainder
    extraction = Q(remainder, a * count_b) + at_x1
    ratio = Q(count_a, count_b)
    yield "signed extraction", extraction - ratio * at_x1_mod_one == at_x, extraction + ratio * at_x1_mod_one == at_x
    yield "positive extraction denominator", a * count_b > 0, a * 0 > 0
    yield "all-place mean", Q(count_a, count_a * 3) == Q(1, 3), Q(count_a, count_a + count_b) == Q(1, 3)

    limit, u = 40, 10
    yield "four-log cap", 4 * u <= limit, 4 * (u + 1) <= limit
    n = 3
    yield "floor comparison for Mangoldt sum", Q(5, n) <= 2 * (5 // n), Q(5, n) <= 5 // n
    order, b = 4, 2
    yield "factorial endpoint", factorial(order) <= b ** (2 * order), factorial(order) <= b ** order

    # A saturated count ratio needs the sixth power when the input has five.
    phi, m, L, count_a, count_b = 3, 5, 4, 8, 2
    divided = Q(phi * count_a * L**5, m * count_b)
    yield "sixth log power", divided <= Q(phi * L**6, m), divided <= Q(phi * L**5, m)
    yield "totient survives division", divided <= Q(phi * L**6, m), divided <= Q(L**6, m)

    # Compare the main-amount input at equality, holding the other factors fixed.
    x, phi, m, rank, count_a, b = 2, 3, 2, 48, 4, 5
    f, a = phi * count_a, x * b
    yield "main amount rank comparison", x**4 * f * a <= m * rank * b * count_a, x**4 * f * a <= m * (rank - 1) * b * count_a

    epsilon, exponent = Q(1, 120), 2880
    yield "inverse logarithm power", epsilon / 12 * exponent >= 2, epsilon / 12 * (exponent - 1) >= 2
    # At log(x)=10**6 use log(log(x)) < 14 for the weakened certificate.
    y = 10**6
    yield "evaluation at the larger cutoff", -exponent * epsilon / 12 * y <= -2 * y, -exponent * 14 <= -2 * y
    yield "rounded logarithm threshold", 2**2 - 1 >= 2, Q(3, 2)**2 - 1 >= Q(3, 2)
    coefficient = 2**6 * phi + 1 + 2
    yield "coefficient 64", coefficient <= 64 * phi + 3, coefficient <= 63 * phi + 3

    # A negative remainder passes an upper bound with no bound on its magnitude.
    yield "one-sided scope", -9 <= 2, abs(-9) <= 2
    yield "real cutoff constant", 2 * (64 * phi + 3) + 26 == 128 * phi + 32, 2 * (64 * phi + 3) + 26 == 128 * phi + 31


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    pairs = list(controls())
    rejected = 0
    failures = []
    for name, clean, weakened in pairs:
        if args.disable_detector:
            clean = weakened = True
        if not clean:
            failures.append(f"{name}: clean case rejected")
        if weakened:
            failures.append(f"{name}: weakened case escaped")
        else:
            rejected += 1
    for failure in failures:
        print(failure)
    print(f"{len(pairs)} pairs, {rejected} weakened cases rejected")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
