"""Exact arithmetic controls for the all-places fixer chapter."""

import argparse
from fractions import Fraction
from math import prod


def meeting_norm(choices):
    """Multiply the residue sizes of the selected distinct places."""
    return prod({(prime_index, pair, side): q for prime_index, pair, side, q in choices}.values())


def partition(weights, scalar_elements, bessel_support):
    """Split the full tentative mass and check the off-scalar domain."""
    off_scalar = weights.keys() - scalar_elements
    return (
        sum(weights[s] for s in scalar_elements & weights.keys()),
        sum(weights[s] for s in off_scalar),
        bessel_support.isdisjoint(off_scalar),
    )


def root_budget(raw_link_square, covolume, squared_error, target):
    normalized = Fraction(raw_link_square, covolume**2)
    return normalized, squared_error, 2 * (normalized + squared_error), target / 2


def scalar_budget(b, k, f, level, identity, main):
    target = Fraction(main, b ** (6 * k * f))
    scalar_mass = 2 * level**f * identity
    return scalar_mass, target / 4


def run_controls(disable_detector):
    choice = [(0, 1, False, 5), (0, 2, True, 5)]
    weights = {"bessel identity coset": 2, "other scalar coset": 1, "off": 1}
    scalar = {"bessel identity coset", "other scalar coset"}
    support = {"bessel identity coset"}
    normalized, squared_error, root_majorant, half_target = root_budget(18, 3, 2, Fraction(16))
    clean_scalar, scalar_cap = scalar_budget(2, 1, 1, 2, 1, 1024)
    over_budget_scalar, _ = scalar_budget(2, 1, 1, 3, 1, 1024)
    cases = [
        ("one side per pair", meeting_norm(choice) == 25, meeting_norm(choice[:1]) == 25),
        (
            "identity coset support",
            partition(weights, scalar, support) == (3, 1, True),
            partition(weights, scalar - support, support) == (3, 1, True),
        ),
        ("scalar quarter", clean_scalar == scalar_cap == 4, over_budget_scalar <= scalar_cap),
        ("raw squared normalization", normalized == 2, Fraction(18, 3) == 2),
        (
            "two root inputs",
            normalized == squared_error == 2 and root_majorant == half_target == 8,
            normalized + squared_error == half_target,
        ),
        ("terminal weighting", 4**2 * Fraction(32, 16) == 32, 4 * Fraction(32, 16) == 32),
        ("unused place cap", 4 * Fraction(12, 4) <= 12, 4 * 12 <= 12),
    ]
    for name, clean, planted in cases:
        if not clean:
            raise SystemExit(f"Clean control failed: {name}")
        if planted or disable_detector:
            raise SystemExit(f"Planted defect accepted: {name}")
    print(f"{len(cases)} clean controls passed and {len(cases)} planted defects rejected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    run_controls(parser.parse_args().disable_detector)
