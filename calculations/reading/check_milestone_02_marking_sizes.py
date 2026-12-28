"""Exact arithmetic and interface controls for the milestone 02 marking trace."""

import argparse
from fractions import Fraction


def field_power(exponent):
    """Raise sqrt(2) to a power in F_13[sqrt(2)]."""
    scalar, root = 1, 0
    for _ in range(exponent):
        scalar, root = 2 * root % 13, scalar
    return scalar, root


def controls():
    p, stages, block, length, degree = 13, 16, 2, 16, 8
    scale = length // 2 * degree
    divisor = length * degree * (Fraction(1, p**4) + Fraction(4, 64 * p))
    per_term_cap = Fraction(1, stages * p)
    ceiling = -(-2 * stages * 2 * 16 // p)
    cost = Fraction(384, p) + Fraction(ceiling, stages)
    logarithmic_factor = (length**2 * 64 * 1 * 3 * stages**2 * 16)**5
    return (
        ("least stage block", lambda r: p**(r - 1) < stages <= p**r, block, 1),
        ("block fits source rank", lambda rank: 2 * block <= rank, 4, 3),
        ("positive odd Frobenius exponent", lambda e: 0 < e <= block and e % 2 == 1, 1, 2),
        ("conjugate letter and return in F_169",
         lambda e: field_power(p**e) == (0, 12) and field_power(p**(2*e)) == (0, 1),
         1, 2),
        ("cycle distinct from level",
         lambda n: n % 2 == 0 and n <= 16 and p < 17 <= 19 and n != 19, 16, 19),
        ("order and residue exponent with a nontrivial Frobenius step",
         lambda pair: pair == (3 * 8, (p**3)**8),
         (24, p**24), (8, p**8)),
        ("residue size against degree", lambda q: (p**4)**4 <= q, p**16, p**15),
        ("square-root saving", lambda b: 2**(6*3**2) <= b, 2**54, 2**53),
        ("combined upper comparison",
         lambda a: logarithmic_factor * p**(3*block) <= a,
         logarithmic_factor * p**(3*block), logarithmic_factor * p**(3*block) - 1),
        ("reciprocal divisor term", lambda exponent: Fraction(1, p**exponent) <= per_term_cap,
         2 * block, block),
        ("rank divisor term", lambda k: Fraction(block**2, k*p) <= per_term_cap, 64, 63),
        ("one conjugate side charged",
         lambda charge: 3 * divisor <= charge == Fraction(12 * scale, stages*p),
         Fraction(48, 13), Fraction(96, 13)),
        ("proportion per edge", lambda theta: theta == Fraction(1, stages**2*2),
         Fraction(1, 512), Fraction(1, 32)),
        ("distinct inducing fibres", lambda fibres: len(fibres) <= 2 and sum(map(len, fibres)) == len(set().union(*fibres)),
         ({0}, {1}), ({0}, {0})),
        ("collision modulus", lambda j: j == 79 and j - 1 < Fraction(1024, 13) <= j,
         ceiling, ceiling - 1),
        ("all stage copies", lambda copies: copies * cost / stages == cost, stages, stages - 1),
        ("ceiling term in source cost",
         lambda cap: cost <= cap, Fraction(448, p) + Fraction(1, stages), Fraction(448, p)),
        ("full mark removes the collision", lambda mark: len(mark & {0, 1}) == 1, {1}, set()),
        ("common gauge by maximum",
         lambda exponent: exponent == max(2 * 3 - 10, 3 - 10), -4, -7),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    passed = 0
    for name, detects, clean, weakened in controls():
        detector = (lambda _example: True) if args.disable_detector else detects
        if detector(clean) and not detector(weakened):
            passed += 1
        else:
            print(f"FAIL: {name}")
    print(f"{passed}/{len(controls())} clean/weakened pairs passed")
    return int(passed != len(controls()))


if __name__ == "__main__":
    raise SystemExit(main())
