"""Exact finite controls for the target comparison in milestone 15."""

from fractions import Fraction
from itertools import permutations


def sign(permutation):
    inversions = sum(
        left > right
        for index, left in enumerate(permutation)
        for right in permutation[index + 1 :]
    )
    return (-1) ** inversions


def radical_coset_sums(character):
    group = tuple(permutations(range(3)))
    transposed = (1, 0, 2)
    return tuple(
        Fraction(
            character(g) + character(tuple(g[i] for i in transposed)), len(group)
        )
        for g in group
    )


def check(target, condition):
    if not condition:
        raise ValueError(target)


def controls(detector):
    group = tuple(permutations(range(3)))
    compact_level_volume = Fraction(1, len(group))
    threshold = 500 * 3**3 + 10 * 3**5
    correct_gap = 2 * threshold
    cases = (
        ("sign label radical sums", radical_coset_sums(sign) == (0,) * 6, True),
        ("trivial label radical sums", radical_coset_sums(lambda _: 1) == (0,) * 6, False),
        ("normalized Haar", compact_level_volume / compact_level_volume == 1, True),
        ("unscaled Haar", compact_level_volume == 1, False),
        ("doubled gap", correct_gap >= 2 * threshold, True),
        ("gap mistaken for doubled gap", threshold >= 2 * threshold, False),
    )
    for name, condition, expected_pass in cases:
        try:
            detector(name, condition)
        except ValueError as error:
            if expected_pass or str(error) != name:
                raise
        else:
            if not expected_pass:
                raise AssertionError(f"plant survived: {name}")


if __name__ == "__main__":
    for _ in range(2):
        controls(check)
    try:
        controls(lambda *_: None)
    except AssertionError as error:
        if str(error) != "plant survived: trivial label radical sums":
            raise
    else:
        raise AssertionError("disabled detector survived")
    print("Twice: 3 clean cases, 3 plants. Disabled detector rejected.")
    print(f"Sign sums: {radical_coset_sums(sign)}")
    print(f"Trivial sums: {radical_coset_sums(lambda _: 1)}")
    print("Haar: 1/6 versus 1. Doubled gap at rank 3: 31860 versus 15930.")
