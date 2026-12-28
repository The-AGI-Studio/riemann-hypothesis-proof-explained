"""Exact finite controls for the normalized quotient calculation in the trace."""

from argparse import ArgumentParser
from fractions import Fraction


GROUP = frozenset(range(4))
TRIVIAL = frozenset({0})
EVEN = frozenset({0, 2})


def translate(coset, value):
    return frozenset((point + value) % len(GROUP) for point in coset)


def quotient_integral(rational, refinement, value, *, fault=None):
    cosets = {translate(refinement, point) for point in GROUP}
    volume = Fraction(len(refinement), len(GROUP))
    if fault == "renormalize":
        volume = Fraction(1)

    total = Fraction(0)
    while cosets:
        coset = min(cosets, key=min)
        orbit = {translate(coset, point) for point in rational}
        stabilizer = sum(translate(coset, point) == coset for point in rational)
        cosets.difference_update(orbit)
        value_at_rep = value(min(coset))
        total += volume * value_at_rep / (1 if fault == "omit-stabilizer" else stabilizer)
    return total


def run_controls(fault=None):
    first = lambda point: 1 + (-1) ** point
    second = lambda point: 1 - (-1) ** point
    assert [first(a) for a in sorted(GROUP)] == [2, 0, 2, 0]
    assert [second(a) for a in sorted(GROUP)] == [0, 2, 0, 2]
    combined = lambda point: first(point) + (0 if fault == "omit-summand" else second(point))

    cases = (
        (TRIVIAL, TRIVIAL, 2),
        (EVEN, TRIVIAL, 1),
        (EVEN, EVEN, 1),
        (EVEN, GROUP, 1),
    )
    results = []
    for rational, refinement, expected in cases:
        # Direct upstairs counting divides by the rational group order.
        reference = Fraction(sum(first(a) + second(a) for a in GROUP), len(GROUP) * len(rational))
        assert reference == expected
        actual = quotient_integral(rational, refinement, combined, fault=fault)
        results.append(actual)
        assert actual == reference, (sorted(rational), sorted(refinement), actual, reference)

    for summand in (first, second):
        assert quotient_integral(TRIVIAL, TRIVIAL, summand) == 1
    mass = quotient_integral(EVEN, GROUP, lambda point: 1)
    assert mass == Fraction(1, 2)
    assert mass.numerator % 2 == 1 and mass.denominator == 2
    return results


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--plant", choices=("omit-stabilizer", "renormalize", "omit-summand"))
    args = parser.parse_args()
    results = run_controls(args.plant)
    print("Quotient integrals:", ", ".join(map(str, results)))
    print("Constant on the nonfree class: 1/2, valuation -1 at 2.")
