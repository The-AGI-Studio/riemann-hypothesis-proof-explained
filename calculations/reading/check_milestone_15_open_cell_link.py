"""Arithmetic controls for the milestone 15 open-cell chapter."""

import argparse
from fractions import Fraction
from math import prod


def head_factor(real_size, finite_modulus, exponent, finite_half=True):
    modulus_root = Fraction(1, real_size)
    assert modulus_root**2 == finite_modulus
    finite_exponent = exponent if finite_half else 2 * exponent
    return real_size**exponent * modulus_root**finite_exponent


def poisson_factors(scales, volume, k, coordinates, open_cell_constant):
    """Use one complex place and allow arbitrary positive squared frame scales."""
    rho = len(scales) - 1
    r_squared = open_cell_constant * (
        prod(scale ** (k - 1 + 2 * (rho - a)) for a, scale in enumerate(scales))
        / coordinates
    ) ** 2
    frame_product = prod(scale ** (k + 2 * (rho - a)) for a, scale in enumerate(scales))
    w = volume ** len(scales) * (coordinates / frame_product) ** 2 / open_cell_constant
    return r_squared * w, prod(volume / scale**2 for scale in scales)


def absorbed_decay(n, k, f, selected, dimension_exponent=2):
    """Compare exponents after moving the cutoff error to the raw main moment."""
    exponent = 2404 * n**9 * f + dimension_exponent * k * f - 11 * k * f
    return exponent <= -10 - 6 * k * selected


def link_slack(b, paid_places, selected, omit_mass_gain=False):
    u = Fraction(1, b)
    mass_scale = Fraction(b ** (6 * (selected - paid_places)))
    if omit_mass_gain:
        mass_scale = Fraction(b ** (6 * selected))
    return (1 + u**6) * ((1 + u**9) ** 2 * (1 + u**6) * mass_scale + u**10)


def full_open_slack(b, tail_power):
    u = Fraction(1, b)
    return (1 + u**4 / 2 + u**tail_power) ** 2


def check(disable_detector):
    n = 100_001
    k = 512_000 * n**9
    b = 1_000
    u = Fraction(1, b)
    left, right = poisson_factors((Fraction(2), Fraction(3)), Fraction(1, 2),
                                  k=3, coordinates=2, open_cell_constant=Fraction(5))
    raw = Fraction(9, 4)
    covolume = Fraction(3, 2)
    cases = (
        ("finite half-modulus", head_factor(2, Fraction(1, 4), 4) == 1, True),
        ("full instead of half-modulus", head_factor(2, Fraction(1, 4), 4, False) == 1, False),
        ("Poisson product", left == right == Fraction(1, 144), True),
        ("smaller Poisson power", right * 6 == left, False),
        ("gain at empty fixer", link_slack(b, 0, 0) <= 1 + u**4, True),
        ("gain at every selected pair", link_slack(b, 3, 3) <= 1 + u**4, True),
        ("dropped a fixed pair", link_slack(b, 2, 3) <= 1 + u**4, False),
        ("omitted finite gain", link_slack(b, 3, 3, True) <= 1 + u**4, False),
        ("decay with all places prescribed", absorbed_decay(n, k, 5, 5), True),
        ("unpaid degree loss", absorbed_decay(n, k, 5, 5, dimension_exponent=5), False),
        ("covolume squared", raw / covolume**2 == 1, True),
        ("covolume to first power", raw / covolume == 1, False),
        ("full open-fixer absorption", full_open_slack(b, 15) <= 1 + 4 * u**4, True),
        ("square/root error swapped", full_open_slack(b, 2) <= 1 + 4 * u**4, False),
    )
    for label, accepted, expected in cases:
        if disable_detector:
            accepted = True
        if accepted != expected:
            raise SystemExit(f"unexpected result: {label}")
    clean = sum(expected for _, _, expected in cases)
    print(f"{clean} clean controls passed and {len(cases) - clean} planted changes rejected")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    check(parser.parse_args().disable_detector)
