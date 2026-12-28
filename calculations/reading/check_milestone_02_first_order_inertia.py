"""Exact arithmetic controls for the first-order inertia chapter."""

import argparse
from math import prod


def group_order(prime, rank):
    return prod(prime**rank - prime**column for column in range(rank))


def valuation(number, prime):
    if number < 1 or prime < 2:
        raise ValueError("valuation requires a positive number and a prime")
    exponent = 0
    while number % prime == 0:
        number //= prime
        exponent += 1
    return exponent


def off_diagonal_power(left, entry, right, exponent):
    return entry * sum(left**j * right**(exponent - 1 - j) for j in range(exponent))


def cases():
    # Finite arithmetic fixture. It does not stand in for an admissible D.
    p0, p1, ell, rank, f = 3, 7, 3, 4, 2
    order0 = group_order(p0, rank)
    order1 = group_order(p1, rank)
    both_orders = (order0 * order1)**f
    yield "root degree three above p1", "divides", (both_orders, 342), (order0**f, 342)
    yield "root degree three above p0", "divides", (both_orders, 26), (order1**f, 26)
    yield "distinct level residue fields", "equal", (p1**3 - 1, 342), (p0**3 - 1, 342)
    yield "exclude both places in a pair above ell", "away", (p1, p1, ell), (p1, p0, ell)
    yield "a nonzero ell valuation survives exclusion", "equal", (valuation(both_orders, ell), 22), (0, 22)
    yield "the geometric sum evaluates to G at 1", "equal", (sum(1 for _ in range(12)), 12), (11, 12)
    yield "unipotent matrix survives root-only argument", "equal", (
        off_diagonal_power(1, 0, 1, 12), 0
    ), (off_diagonal_power(1, 1, 1, 12), 0)

    ram = 4
    v = valuation(both_orders, ell)
    actual_tame = 2 * ram + 2 * (2 * f) * v
    tame_ceiling = 2 * ram + 8 * f * v
    yield "selected tame places count twice", "equal", (actual_tame, 184), (ram + 2 * f * v, 184)
    yield "uniform tame ceiling keeps both factors", "equal", (tame_ceiling, 360), (2 * ram + 4 * f * v, 360)

    characters, total_characters = 2, 5
    half_gap, odd, h, k, n_detect = 2, 3, 1, 3, 10
    sep = half_gap * h
    used = characters * (odd + actual_tame + 2 * n_detect * sep) + (k + 1) * sep + 2 * v
    error = (
        total_characters * odd + 8 * f * total_characters * v + 2 * v
        + ((4 * total_characters + 1) * half_gap**22 + half_gap) * v
    )
    yield "trace cost includes the separate G squared", "equal", (used, 506), (used - 2 * v, 506)
    yield "trace separation uses the 22nd power", "equal", (error, 1937770311), (
        error - (4 * total_characters + 1) * (half_gap**22 - half_gap**21) * v,
        1937770311,
    )
    trace_bound = 6 + 2 * characters * ram + 9 + error
    yield "auxiliary twist charge keeps actual rank difference", "equal", (trace_bound, 1937770342), (
        trace_bound + 2 * (total_characters - characters) * ram,
        1937770342,
    )
    yield "trace valuation bounds agree", "at_most", (6 + 9 + used, trace_bound), (trace_bound + 1, trace_bound)


def accepts(kind, values):
    if kind == "away":
        place, conjugate, ell = values
        return place != ell and conjugate != ell
    actual, expected = values
    if kind == "divides":
        return actual % expected == 0
    if kind == "equal":
        return actual == expected
    if kind == "at_most":
        return actual <= expected
    raise ValueError(f"unknown control kind: {kind}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true", required=True)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    failures = []
    count = 0
    for name, kind, clean, weakened in cases():
        count += 1
        if not (args.disable_detector or accepts(kind, clean)):
            failures.append(f"clean control rejected: {name}")
        if args.disable_detector or accepts(kind, weakened):
            failures.append(f"weakened control accepted: {name}")
    for failure in failures:
        print(failure)
    if failures:
        return 1
    print(f"{count} clean and {count} weakened first-order inertia controls passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
