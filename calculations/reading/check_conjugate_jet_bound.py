"""Exact arithmetic models for the jet, column count, and finite gauge."""

from fractions import Fraction
from math import factorial, floor, prod


def gaussian_pairing(holomorphic, antiholomorphic, variance=1):
    if holomorphic != antiholomorphic:
        return 0
    return prod(factorial(r) * variance ** (r + 1) for r in holomorphic)


def main():
    degrees = (2, 1)
    scale = 3
    paired = scale ** sum(degrees) * gaussian_pairing(degrees, degrees)
    wrong_angular = scale ** sum(degrees) * gaussian_pairing((4, 2), (0, 0))
    without_factorial = scale ** sum(degrees)
    assert paired == 54
    assert wrong_angular == 0 and wrong_angular != paired
    assert without_factorial == 27 and without_factorial != paired
    majorant = gaussian_pairing((0, 0), (0, 0), variance=4)
    assert majorant == 16 and majorant != 4

    source_rank, target_rank = 2, 3
    columns = (1, 1, 2, 3)
    squared_singular_values = (9, 4)
    row_lengths = tuple(
        sum(row < height < target_rank for height in columns)
        for row in range(source_rank)
    )
    by_rows = prod(
        value**length for value, length in zip(squared_singular_values, row_lengths)
    )
    on_tensor = squared_singular_values[0] ** 2 * prod(squared_singular_values)
    assert row_lengths == (3, 1) and by_rows == on_tensor == 2916
    omitted_source_height = squared_singular_values[0] ** 2
    included_target_height = tuple(
        sum(row < height <= target_rank for height in columns)
        for row in range(source_rank)
    )
    assert omitted_source_height == 81 < on_tensor
    assert included_target_height == (4, 2) and included_target_height != row_lengths

    requested_valuation = Fraction(-3, 2)
    correction_valuation = -floor(requested_valuation)
    projected = requested_valuation + correction_valuation
    weakened = requested_valuation - 1 + correction_valuation
    assert projected == Fraction(1, 2) and projected >= 0
    assert weakened == Fraction(-1, 2) and weakened < 0

    print(
        f"Pairing {paired}, forbidden angular term {wrong_angular}, omitted factorial "
        f"{without_factorial}, Gaussian mass {majorant}. Row lengths {row_lengths}, "
        f"squared norm {by_rows}, omitted source height {omitted_source_height}. "
        f"Projected valuation {projected}, weakened {weakened}."
    )


if __name__ == "__main__":
    main()
