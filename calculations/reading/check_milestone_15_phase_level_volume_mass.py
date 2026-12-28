"""Finite and rational-arithmetic controls for the milestone 15 chapter."""

import argparse
from fractions import Fraction
from itertools import product
from pathlib import Path


def phase_exponent(real_sign=-1, split_places=2):
    """The exponent of exp(2 pi i t) in the Gaussian-field example."""
    return Fraction(2 * real_sign + split_places, 5) % 1


def principal_kernel(residues, include_conjugate=True):
    """Scalar residue model for the level test after completing a split lift."""
    chosen, conjugate = residues
    return chosen == 0 and (not include_conjugate or conjugate == 0)


def row_volume():
    """Return the same positive volume via row factors and the global formula."""
    level, prime, scale_sq, finite_volume, skew_volume = (
        5, 3, 4, Fraction(1, 2), 2
    )
    free = (level**2 / (scale_sq * finite_volume)) ** 2
    central = Fraction(level * skew_volume, scale_sq)
    frame_scale = Fraction(scale_sq**3, prime)
    total = level**5 * finite_volume**-2 * skew_volume / (prime * frame_scale)
    return free * central, total


def identity_norm_sq(volume, divide_by_volume=True):
    block_scale = volume / volume if divide_by_volume else volume
    return 2 * block_scale**2


def row_index(prime):
    invertible = [
        (a, b, c, d)
        for a, b, c, d in product(range(prime), repeat=4)
        if (a * d - b * c) % prime != 0
    ]
    stabilizer = sum((a, b) == (1, 0) for a, b, _, _ in invertible)
    return Fraction(len(invertible), stabilizer)


def frame_exponents_match(rank, pairs, omit_covolume=False):
    """Compare powers of 2 and rd in the frame/Siegel identity."""
    degree = rank + 2 * pairs + 1
    frame_size = pairs + 1
    free = pairs * (pairs + rank)
    degrees = range(rank + 1, degree + 1)
    scale_exponent = rank + frame_size + 2 * free
    left = (
        1 + sum(ell - 1 for ell in degrees),
        -sum((Fraction(ell) - Fraction(1, 2)) for ell in degrees)
        + (0 if omit_covolume else pairs),
    )
    return left == (scale_exponent, Fraction(1, 2) - scale_exponent)


def moment_endpoints(level_power, error, coordinate_factor=Fraction(5, 4)):
    return (
        level_power - Fraction(15, 2) - error,
        -Fraction(15, 2) + coordinate_factor + error,
    )


def threshold_endpoint(power):
    """Return the two endpoint coefficients after dividing by log(2)."""
    return 3 + 12 * power, (1 << (power // 2 - 1)) - 1


def threshold_works(power):
    left, right = threshold_endpoint(power)
    # log(2) > 1/2 gives a rational lower bound on x times the gap derivative.
    return left <= right and Fraction(1 << (power // 2), 8) > 12


def check(disable_detector):
    chapter = Path(__file__).resolve().parents[2] / "reading/milestone-15-phase-level-volume-mass.md"
    prefix = r"For $`x\ge2^{"
    _, separator, tail = chapter.read_text(encoding="utf-8").partition(prefix)
    if not separator or prefix in tail:
        raise SystemExit("expected one threshold in the phase chapter")
    power = int(tail.split("}", 1)[0])
    from_rows, from_formula = row_volume()
    cases = (
        ("chapter threshold", power == 18 and threshold_works(power), True),
        ("2^18 endpoint", threshold_endpoint(18) == (219, 255), True),
        ("2^16 endpoint", threshold_endpoint(16) == (195, 127), True),
        ("old threshold", threshold_works(16), False),
        ("rational phase product", phase_exponent() == 0, True),
        ("reversed real sign", phase_exponent(real_sign=1) == 0, False),
        ("omitted split place", phase_exponent(split_places=1) == 0, False),
        ("both principal components", principal_kernel((0, 0)), True),
        ("nonzero conjugate component", principal_kernel((0, 1)), False),
        ("free rows and central volume", from_rows == from_formula == Fraction(3125, 8), True),
        ("normalized identity", identity_norm_sq(from_rows) == 2, True),
        ("omitted block volume", identity_norm_sq(from_rows, divide_by_volume=False) == 2, False),
        ("row index over F5", row_index(5) == 5**2 - 1, True),
        ("sharp moment exponents", moment_endpoints(20, Fraction(1, 40)) ==
            (Fraction(499, 40), Fraction(-249, 40)), True),
        ("formal moment envelope", moment_endpoints(19, Fraction(1, 4)) ==
            (Fraction(45, 4), -6), True),
        ("inflated formal error", moment_endpoints(19, Fraction(101, 400))[1] <= -6, False),
        ("scaled Siegel exponents", all(
            frame_exponents_match(k, rho) for k, rho in product(range(1, 7), range(1, 7))
        ), True),
        ("omitted discriminant factor", frame_exponents_match(2, 1, omit_covolume=True), False),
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
