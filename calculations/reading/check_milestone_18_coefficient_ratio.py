"""Check finite identities in the two exchange orientations and plane transport."""

import argparse
from fractions import Fraction


def multiply(left, right):
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c


def norm_squared(value):
    return sum(component**2 for component in value)


def outer_integrals(matrix):
    rows = tuple(map(sum, matrix))
    columns = tuple(map(sum, zip(*matrix)))
    return rows, columns, (sum(rows), sum(columns))


def common_positive_ratio(rows):
    if not rows or not rows[0]:
        return Fraction(1)
    for row in rows:
        reference = row[0]
        if reference > 0 and all(value >= 0 and value**2 == reference**2 for value in row):
            return reference
    return None


def raised_ratio(lower_value, lower_product, image, prescale, sharp, archimedean, sharp_power=2):
    upper_value = lower_value * image * prescale * sharp * archimedean
    upper_product = lower_product * sharp**sharp_power
    return upper_value**2 / upper_product


def signatures(k, q, new_negatives=1):
    lower_rank = 2 * (k + q)
    return lower_rank, q, lower_rank + 2, q + new_negatives


def cases():
    phase = (0, 1)
    square_value = 24
    ratio = Fraction(square_value, 6)
    reciprocal = Fraction(1, 5)
    nonsymmetric = ((1, 4), (2, 3))
    balanced = ((1, 4), (4, 1))
    mass_j, mass_zero = 2, 5
    image = Fraction(3, 2)
    prescale = 1 / image
    unit_twist = multiply((2, 1), phase)
    zero_ratio = raised_ratio(Fraction(0), 9, image, prescale, 5, 2)
    return [
        ("opposite rank exponents", (4 - 2, 0 - 2), (2, 2), (2, -2)),
        ("rank-zero reciprocal", (Fraction(1), Fraction(1) ** -1), (0, 1), (1, 1)),
        ("empty identity section in both orientations", (1, 1), (1, 0), (1, 1)),
        ("nontrivial determinant multiplier", multiply((2 * 3, 0), phase), (6, 0), (0, 6)),
        ("adjoint preserves modulus", norm_squared(unit_twist), norm_squared((4, 2)), 5),
        ("Fubini without kernel symmetry", outer_integrals(nonsymmetric),
         outer_integrals(((1, 4), (4, 3))), ((5, 5), (3, 7), (10, 10))),
        ("one outer quotient mass on each side", (mass_j * 10, 2 * sum(balanced[0] + balanced[1])),
         (10, 20), (20, 20)),
        ("two zero-space masses", (mass_j * mass_zero * 2, mass_j * 2 * mass_zero),
         (20, 4), (20, 20)),
        ("zero coefficient without kernel symmetry", (mass_zero * 0, 0 * outer_integrals(nonsymmetric)[2][0]),
         (0, 10), (0, 0)),
        ("reciprocal product", (5 * ratio) * (reciprocal * ratio), (5 * ratio) ** 2, 16),
        ("square of the squared-norm ratio", ratio**2, ratio, 16),
        ("reference witness with constant square", common_positive_ratio(((4, 4),)),
         common_positive_ratio(((4, -4),)), 4),
        ("pointwise witnesses can fail to give a common row",
         common_positive_ratio(((1, 0), (0, 1))), Fraction(1), None),
        ("empty family uses a vacuum and positive scalar", common_positive_ratio(((),)), None, 1),
        ("inverse-scale cone identity", image * prescale, image, 1),
        ("normalized radical measure", sum((Fraction(1, 3), Fraction(2, 3))) * 30,
         (1 + Fraction(2, 3)) * 30, 30),
        ("plane cancels the square of the L-sharp factor",
         raised_ratio(Fraction(3), 9, image, prescale, 5, 2),
         raised_ratio(Fraction(3), 9, image, prescale, 5, 2, sharp_power=1), 4),
        ("omitting the inverse scalar changes the ratio",
         raised_ratio(Fraction(3), 9, image, prescale, 5, 2),
         raised_ratio(Fraction(3), 9, image, 1, 5, 2), 4),
        ("zero lower integral", zero_ratio, zero_ratio + 1, 0),
        ("same-sign unit phase", norm_squared(multiply((3, 4), phase)),
         norm_squared(multiply((3, 4), (2, 0))), 25),
        ("sign induction base", signatures(2, 0), signatures(2, 0, 0), (4, 0, 6, 1)),
        ("sign induction successor", signatures(2, 3), signatures(2, 3, 2), (10, 3, 12, 4)),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    controls = cases()
    for name, clean, plant, expected in controls:
        assert clean == expected, f"clean control failed: {name}"
        accepted_plant = args.disable_detector or plant == expected
        assert not accepted_plant, f"planted defect accepted: {name}"
    print(f"{len(controls)} clean controls and {len(controls)} rejected plants")


if __name__ == "__main__":
    main()
