"""Exact integer controls for the cusp and sparse-sum size comparisons."""

import argparse
from collections.abc import Callable


def level_size(b: int, d: int, level_norm: int) -> bool:
    return level_norm**2 * d <= b**46


def peak_product(b: int, carrier_size_squared: int, good_size_squared: int) -> bool:
    # Take fourth powers of the two square-root lower bounds.
    return (5 * b)**4 * carrier_size_squared * good_size_squared <= b**52


def separation(b: int, q1: int, d: int, f: int, t: int, level_norm: int) -> bool:
    # Drop the factor sqrt(2*pi)>1, then take fourth powers.
    fourth_root_factor = 6 * b**19 * q1**2 * f**2 * t**4
    return fourth_root_factor**4 * d**5 <= level_norm**4


def tail(b: int, degree: int, n_star: int) -> bool:
    return 100 * (degree + 4 * n_star) <= b**2


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()

    boundary = 625
    x = 2**20
    b = x**71
    q1 = f = x**12
    t = 15 * x**5
    n_star = 2 * f * t**3
    degree = (2**10)**213  # Exactly b^(3/2).
    tail_boundary = 40000
    boundary_degree = tail_boundary * 200
    boundary_n_star = boundary_degree // 4
    controls: list[tuple[str, Callable[[], bool], Callable[[], bool]]] = [
        (
            "good-form level at the upper endpoint",
            lambda: level_size(boundary, boundary, boundary**22),
            lambda: level_size(boundary, boundary, boundary**23),
        ),
        (
            "exact b=625 boundary",
            lambda: peak_product(boundary, boundary, boundary**46),
            lambda: peak_product(boundary - 1, boundary - 1, (boundary - 1)**46),
        ),
        (
            "two different peak sizes",
            lambda: peak_product(boundary, boundary, boundary**46),
            lambda: peak_product(boundary, boundary**46, boundary**46),
        ),
        (
            "lower endpoint for M in separation",
            lambda: separation(b, q1, x, f, t, b**20),
            lambda: separation(b, q1, x, f, t, b**19),
        ),
        (
            "modulus of varpi squared",
            lambda: separation(b, q1, x, f, t, b**20),
            lambda: separation(b, q1, x, f, t, b**10),
        ),
        (
            "sparse tail at the degree cap",
            lambda: tail(b, degree, n_star),
            lambda: tail(b, degree, b**2 // 400 + 1),
        ),
        (
            "sparse tail with four times n_star",
            lambda: tail(tail_boundary, boundary_degree, boundary_n_star),
            lambda: tail(tail_boundary, boundary_degree, boundary_n_star + 1),
        ),
    ]
    for label, clean, weakened in controls:
        if not clean():
            raise SystemExit(f"Clean control failed: {label}")
        if args.disable_detector or weakened():
            raise SystemExit(f"Weakened control accepted: {label}")
    print(f"{len(controls)} clean controls passed and {len(controls)} weakened controls rejected.")


if __name__ == "__main__":
    main()
