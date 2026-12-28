"""Exact arithmetic controls for the empty-twist coefficient budget."""

from fractions import Fraction
from itertools import product


def mass(coefficients):
    return sum(map(abs, coefficients), Fraction(0))


def collect(terms):
    collected = {}
    for label, coefficient in terms:
        collected[label] = collected.get(label, Fraction(0)) + coefficient
    return collected


def check_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"expected {expected!r}, got {actual!r}")


def expect_rejections(detector, cases):
    for name, actual, expected in cases:
        try:
            detector(actual, expected)
        except AssertionError:
            continue
        raise RuntimeError(f"altered calculation passed: {name}")


def main():
    residue_count, chain_length = 5, 2
    divisor = residue_count ** (2 * chain_length)
    pair = [Fraction(1, divisor)] * divisor
    cut = list(product(range(residue_count), repeat=chain_length))
    raw = {(label, index): value for label in cut for index, value in enumerate(pair)}
    cleared = {label: divisor * value for label, value in raw.items()}

    check_equal(mass(pair), 1)
    check_equal(mass(raw.values()), 25)
    check_equal(mass(cleared.values()), 15_625)
    check_equal(all(value.denominator == 1 for value in cleared.values()), True)
    weak = collect(((label, shift), value) for label, value in cleared.items() for shift in range(3))
    check_equal(mass(weak.values()), 46_875)
    check_equal(collect([("same", 2), ("same", -1)]), {"same": 1})

    c0_times_c = Fraction(3, 7)
    inverse_ss = divisor / c0_times_c
    check_equal(inverse_ss * c0_times_c * pair[0], 1)
    check_equal(mass([0 * pair[0]]), 0)

    # Verify the logarithmic constants without evaluating logarithms numerically.
    fixed_m = 3 * 2 * 35**2 * 22 * 2
    fixed_n = 2**2 * 35 * 30 * 2
    check_equal((fixed_m, fixed_n), (323_400, 8_400))
    check_equal(fixed_m + fixed_n <= 2**36, True)

    cases = [
        ("missing cut", divisor * mass(pair), mass(cleared.values())),
        ("weak clearing", residue_count**3 * pair[0], cleared[(cut[0], 0)]),
        ("missing gluing labels", mass(cleared.values()), mass(weak.values())),
        ("wrong collection", mass([2, -1]), mass(collect([("same", 2), ("same", -1)]).values())),
        ("reversed seesaw scale", c0_times_c / inverse_ss * pair[0], 1),
        ("ordinary mass used in the square", mass(weak.values()), mass(weak.values()) ** 2),
    ]
    expect_rejections(check_equal, cases)
    try:
        expect_rejections(lambda actual, expected: None, cases)
    except RuntimeError:
        pass
    else:
        raise AssertionError("the disabled detector passed")
    print(f"Coefficient masses 1 -> 25 -> 15625 -> 46875. {len(cases)} alterations rejected.")
    print("The disabled detector was detected.")


if __name__ == "__main__":
    main()
