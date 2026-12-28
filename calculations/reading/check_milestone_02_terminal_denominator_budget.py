"""Finite arithmetic controls for the terminal denominator-budget chapter."""

import argparse
from fractions import Fraction as Q
from math import prod


def scale_inputs():
    # A reduced numerical fixture for the displayed inequalities.
    x, m, k, f, log_b = 100, 20, 10**10, 1, 100
    b, x1 = x**40, x**5
    budget = Q(f * x * b * log_b**3, m * k)
    return x, m, k, f, log_b, b, x1, budget


def line_pairing(left, right, norm_squared):
    return Q(left * right, norm_squared)


def valuation_norm(prime, value):
    value = Q(value)
    num, den = abs(value.numerator), value.denominator
    if num == 0:
        return Q(0)
    valuation = 0
    while num % prime == 0:
        num //= prime
        valuation += 1
    while den % prime == 0:
        den //= prime
        valuation -= 1
    return Q(prime) ** -valuation


def cases():
    x, m, k, f, log_b, b, x1, budget = scale_inputs()
    derivative = Q(f * m * b, k)
    aux = x**34
    test_pairing_product = Q(1, 125)
    conjugate_multiplier_norm = Q(1, 5)
    finite_factor = prod(prime**power for prime, power in ((3, 2), (5, 4)))
    yield "derivative allowance includes 1/k", lambda value: value < budget / 4, derivative, f*m*b
    yield "three auxiliary allowances fit", lambda value: value < budget / 4, 3*aux, 3*x**45
    yield "single-test complex exponent", lambda value: value == derivative + 3*aux, derivative+3*aux, derivative+2*aux
    yield "cutoff fits", lambda value: value <= budget, x1, budget+1
    yield "untwisted clearing and error", lambda value: value <= budget, x**33+8*f, x**43+8*f
    yield "class-count normalization is integral", lambda value: valuation_norm(5, value) <= 1, 25, Q(1,25)
    yield "conjugation supplies both lower bounds", lambda value: value <= test_pairing_product, Q(1,125), Q(1,25)
    yield "division needs nonzero pairing product", lambda value: value > 0, test_pairing_product, Q(0)
    yield "conjugate multiplier", lambda value: value/test_pairing_product <= 25, conjugate_multiplier_norm, Q(1)
    yield "two local exponents", lambda value: conjugate_multiplier_norm/test_pairing_product <= value, 25, 5
    yield "one charge per prime", lambda value: value == finite_factor, 3**2*5**4, 3**2*5**8
    yield "finite normalization doubles the half coefficient", lambda value: value == finite_factor, 3**2*5**4, 3*5**2
    yield "line projection has squared norm in denominator", lambda value: value == 6, line_pairing(6,9,9), line_pairing(6,9,3)
    yield "integer modulus for the main reciprocal", lambda value: valuation_norm(5, value) <= 1, 5**3, Q(1,5**3)
    tiny_budget, arch_jet, finite_jet = 10, 73, 12
    exact = (tiny_budget-arch_jet) + tiny_budget + 2*tiny_budget + 2*tiny_budget + finite_jet
    yield "four costs preserve negative direction", lambda value: value == exact, 6*tiny_budget-(arch_jet-finite_jet), 6*tiny_budget-(arch_jet+finite_jet)
    yield "main and ramified squared counts", lambda value: value == (8,40), (2*4,2*20), (4,20)
    yield "negative modulus power requires coprimality", lambda value: valuation_norm(5, value) == 1, Q(1,7**3), Q(1,5**3)
    rho, delta_trivial, delta_twisted, dimension = Q(2), Q(3), Q(7), 2
    witness = Q(11)
    ratio = (witness/delta_trivial) / (witness*rho**dimension/delta_twisted)
    yield "determinant compression and reciprocal orientation", lambda value: value == ratio, delta_twisted/delta_trivial*rho**-dimension, delta_trivial/delta_twisted*rho**dimension
    yield "3A spends at most one kB", lambda value: value <= k*budget, 3*f*m*b*log_b**2, 3*f*k*b*log_b**2
    yield "accumulated costs fit one log factor", lambda value: value >= 10, log_b, 9
    yield "dimension multiplies the entire allowance", lambda value: value == 3*(17-5), 3*(17-5), 3*17-5


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    failures = []
    count = 0
    for label, detector, clean, weakened in cases():
        count += 1
        if args.disable_detector:
            accepts_clean, accepts_weakened = True, True
        else:
            accepts_clean, accepts_weakened = detector(clean), detector(weakened)
        if not accepts_clean or accepts_weakened:
            failures.append(label)
    if failures:
        print(f"{len(failures)} of {count} pairs failed: {', '.join(failures)}")
        return 1
    print(f"{count} clean cases accepted and {count} weakened cases rejected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
