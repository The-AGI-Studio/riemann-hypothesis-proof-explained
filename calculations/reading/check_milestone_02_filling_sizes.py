"""Arithmetic controls for the Theorem B filling size trace."""

import argparse
from fractions import Fraction as Q
from math import comb


def cut_multiplier(radius, length):
    return max(0, min(1, 2 - 2 * Q(length, radius)))


ENDPOINTS = {
    "abstract rank": lambda rho: rho >= 10**5,
    "real rank": lambda rho: rho >= 10**8,
    "strict floor room": lambda n, k: k - (3 * n + 6) > 10**9 * n**3,
    "floor radius": lambda b, n, r, radius: radius == b**(6 * n + 2) and radius >= 8 * r,
    "dimension chain": lambda n, k: 10**10 * n**4 <= n**6 and 3 * n**6 + 12 <= n**7 <= k,
    "rank ninth power": lambda m, k, f: 1000 * m**9 <= k <= f,
    "field discriminant": lambda f, k, rd, b: (200 * f * k * rd)**1000 <= b,
    "half-power loss": lambda rho, b: b**6 <= 2**rho,
    "squared dyadic field dimension": lambda n, f: n * 2 * f <= 2**(2 * (n - 1)),
    "ten-log reserve": lambda rho, b: b**10 <= 2**rho,
    "two level-prime limits": lambda p0, p1: 10 <= p0 <= 11 and 10 <= p1 <= 11,
    "level product endpoints": lambda bulk_log: 20 <= bulk_log <= 22,
    "paired places": lambda *vanishes: all(vanishes),
    "prime window": lambda lower, width, value: lower <= value <= lower + width,
    "prime window lower": lambda lower, width, value: lower <= value <= lower + width,
    "coarse N endpoint": lambda n, log_b, log_n: log_n <= 60 * n * log_b,
    "relative index base": lambda value, b: value / b <= value - 1,
    "doubled opposite signs": lambda gap, difference: 2 * gap <= difference,
    "large gap": lambda r, excess, gap: 500 * r**3 + excess <= gap,
    "shifted weight plus one row": lambda b, weight, row: 3 * weight + row <= b**2,
    "compact doubled entry": lambda a, entry: abs(entry) <= 3 * a,
    "rank and entries for stationary point": lambda r, k, entry, beta: r + k + entry <= beta,
    "stationary excess": lambda r, k, log_beta, excess: 10**30 * ((r + k)**2 * log_beta)**3 <= excess,
    "period loss": lambda r, k, budget: 3 * 20 * (r + k)**2 <= budget,
    "cut loss": lambda r, loss: loss + 99 * r**2 <= 400 * r**2,
    "cut radius and taper": lambda radius, length, value: cut_multiplier(radius, length) == value,
    "cut upper endpoint": lambda radius, length, value: cut_multiplier(radius, length) == value,
    "cut decay order": lambda r, f, excess: 3 * r**3 * f <= excess,
    "cut squared norm": lambda b, loss, norm_sq: norm_sq <= Q(1, b**(2 * loss)),
    "Schur radius": lambda b, radius: b**5 <= radius,
    "Schur derivative threshold": lambda r, n, h, radius: (r + 1)**4 * (h + r + 1 + 2 * n**2) <= radius,
    "local degree-volume exponent": lambda scale, exponent: 4 * scale**2 <= exponent,
    "local place count": lambda n, f: 4000 * n <= f,
    "coordinate dimension": lambda k, degree, cap: comb(k + degree - 1, degree) <= cap,
    "frame multiplier": lambda multiplier, b: 1 <= abs(multiplier) <= b**23,
    "relative moments upper": lambda log_m, ratio: ratio <= log_m - 6,
    "relative moments lower": lambda ratio: 11 <= ratio,
    "spreading error": lambda b, numerator: Q(numerator, b**4) <= Q(1, 8 * b**2),
    "ramified fraction": lambda f, level, b: Q(f, level - 1) <= Q(1, b**8),
}


def controls():
    rho = 10**8
    n = rho + 1
    rank_floor = 10**9 * n**3 + 3 * n + 6
    return (
        ("abstract rank", (10**5,), (10**5 - 1,)),
        ("real rank", (rho,), (rho - 1,)),
        ("strict floor room", (n, rank_floor + 1), (n, rank_floor)),
        ("floor radius", (2, 2, 10, 16384), (2, 2, 10, 8192)),
        ("dimension chain", (10**5 + 1, (10**5 + 1)**7), (10**5 + 1, (10**5 + 1)**7 - 1)),
        ("rank ninth power", (8, 1000 * 8**9, 1000 * 8**9), (8, 1000 * 8**9, 1000 * 8**9 - 1)),
        ("field discriminant", (2, 3, 5, 6000**1000), (2, 3, 5, 6000**1000 - 1)),
        ("half-power loss", (12, 4), (11, 4)),
        ("squared dyadic field dimension", (4, 8), (4, 9)),
        ("ten-log reserve", (20, 4), (19, 4)),
        ("two level-prime limits", (10, 11), (10, 12)),
        ("level product endpoints", (20,), (19,)),
        ("paired places", (True, True, True, True), (True, True, True, False)),
        ("prime window", (Q(48), Q(2), Q(50)), (Q(48), Q(2), Q(50) + Q(1, 100))),
        ("prime window lower", (Q(48), Q(2), Q(48)), (Q(48), Q(2), Q(48) - Q(1, 100))),
        ("coarse N endpoint", (4, 10, 2400), (4, 10, 2401)),
        ("relative index base", (Q(2), Q(2)), (Q(2), Q(3, 2))),
        ("doubled opposite signs", (20, 40), (20, 20)),
        ("large gap", (10, 10**7, 2 * 10**8), (10, 10**7, 10**7)),
        ("shifted weight plus one row", (32, 64, 832), (32, 64, 833)),
        ("compact doubled entry", (30, -90), (30, -91)),
        ("rank and entries for stationary point", (10, 8, 1982, 2000), (10, 8, 1983, 2000)),
        ("stationary excess", (2, 1, Q(3), 10**30 * 27**3), (2, 1, Q(3), 10**30 * 27**3 - 1)),
        ("period loss", (10, 10, 24000), (10, 10, 23999)),
        ("cut loss", (10, 30100), (10, 30101)),
        ("cut radius and taper", (100, 51, Q(49, 50)), (100, 51, Q(1))),
        ("cut upper endpoint", (100, 100, Q(0)), (100, 100, Q(1, 100))),
        ("cut decay order", (10, 3, 9000), (10, 3, 8999)),
        ("cut squared norm", (2, 3, Q(1, 64)), (2, 3, Q(1, 8))),
        ("Schur radius", (3, 243), (3, 242)),
        ("Schur derivative threshold", (2, 1, 5, 810), (2, 1, 5, 809)),
        ("local degree-volume exponent", (10, 400), (10, 399)),
        ("local place count", (2, 8000), (2, 7999)),
        ("coordinate dimension", (3, 2, 6), (3, 2, 5)),
        ("frame multiplier", (-2**23, 2), (-2**23 - 1, 2)),
        ("relative moments upper", (Q(19), Q(13)), (Q(19), Q(13) + Q(1, 100))),
        ("relative moments lower", (Q(11),), (Q(11) - Q(1, 100),)),
        ("spreading error", (9, 9), (8, 9)),
        ("ramified fraction", (2, 513, 2), (2, 512, 2)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    failures = []
    cases = controls()
    for endpoint, clean, weakened in cases:
        accepts = ENDPOINTS[endpoint]
        if not accepts(*clean):
            failures.append(f"{endpoint}: rejected clean input")
        if args.disable_detector or accepts(*weakened):
            failures.append(f"{endpoint}: accepted weakened input")
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")
    print(f"{len(cases)} clean controls accepted and {len(cases)} weakened controls rejected.")


if __name__ == "__main__":
    main()
