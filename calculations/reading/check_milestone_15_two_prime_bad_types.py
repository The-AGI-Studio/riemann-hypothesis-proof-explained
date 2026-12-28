"""Finite controls for the author derivation of the two-prime loss."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations, product


def quadratic_counts():
    """Count degree-two monics over F5 and test primitive roots in their quotients."""
    allowed = primitive = root_filter_only = 0
    for linear, constant in product(range(5), repeat=2):
        roots = {
            x for x in range(5) if (x * x + linear * x + constant) % 5 == 0
        }
        if not roots.intersection({0, 1, 4}):
            root_filter_only += 1
            allowed += len(roots) != 1
        if roots:
            continue
        # The quotient is a field. Multiply by X until returning to 1.
        a, b = 1, 0
        for order in range(1, 25):
            a, b = (-constant * b) % 5, (a - linear * b) % 5
            if (a, b) == (1, 0):
                primitive += order == 24
                break
    return allowed, primitive, root_filter_only


def conjugate_mean():
    group = tuple(permutations(range(3)))
    identity = (0, 1, 2)
    swap = (1, 0, 2)
    phase = {identity: 1, swap: -1}

    def compose(left, right):
        return tuple(left[right[i]] for i in range(3))

    mean = {}
    for s in group:
        orbit_sum = 0
        for g in group:
            inverse = tuple(g.index(i) for i in range(3))
            orbit_sum += phase.get(compose(g, compose(s, inverse)), 0)
        mean[s] = Fraction(orbit_sum, len(group))
    return mean[swap], sum(value**2 for value in mean.values())


def remainder_rows(full_slice):
    # The subgroup {0,(2,2)} acts by -1 at (2,2) in this scalar model.
    group = tuple(product(range(4), repeat=2))
    phase = (1, 1j, -1, -1j)
    x = tuple(value.conjugate() / 4 for value in phase)
    other_components = {0, 2} if full_slice else {0}
    original = {s: phase[s[0]] if s[1] in other_components else 0 for s in group}

    def project(values):
        return {
            (a, b): sum(x[t] * values[((a + t) % 4, b)] for t in range(4))
            for a, b in group
        }

    projected = project(original)
    assert project(projected) == projected
    assert sum(abs(value)**2 for value in projected.values()) <= sum(
        abs(value)**2 for value in original.values()
    )
    return projected[(0, 0)], projected[(2, 2)]


def projection_losses():
    rows = tuple(product((False, True), repeat=2))
    removed = sum(not (first and second) for first, second in rows)
    disjoint = sum(not first for first, _ in rows) + sum(
        first and not second for first, second in rows
    )
    with_overlap = sum(not first for first, _ in rows) + sum(
        not second for _, second in rows
    )
    assert removed == disjoint
    return removed, with_overlap


def cases():
    allowed, primitive, root_filter_only = quadratic_counts()
    group_order = (5**2 - 1) * (5**2 - 5)
    raw_block_at_s = -3j
    normalized_phase = raw_block_at_s.conjugate() / 3
    j_volume, k_volume = Fraction(1, 8), Fraction(1, 2)
    integral = 2 * j_volume * k_volume**2
    char = (1, 1j, -1, -1j)
    coefficients = tuple(value.conjugate() / 4 for value in char)
    coefficient_energy = sum(abs(value)**2 for value in coefficients)
    trace_loss = abs(sum(a * b for a, b in zip(coefficients, char))) ** 2
    removed, with_overlap = projection_losses()
    return [
        ("allowed", 11, allowed, root_filter_only),
        (
            "primitive tuples",
            (4, 72),
            (primitive, allowed**2 - (allowed - primitive)**2),
            (primitive, 2 * primitive * (allowed - primitive)),
        ),
        (
            "Green weight",
            (Fraction(1, 30), Fraction(3, 40)),
            (Fraction(4**2, group_order), Fraction(6**2, group_order)),
            (Fraction(4, group_order), Fraction(6, group_order)),
        ),
        ("Bessel phase", 2j, 2 * normalized_phase, 2 * raw_block_at_s / 3),
        ("conjugate mean", (Fraction(-1, 3), Fraction(4, 3)), conjugate_mean(), (-1, 2)),
        ("Haar factors", 2, integral / (j_volume * k_volume**2), integral / k_volume**2),
        (
            "coefficient versus loss",
            (Fraction(1, 4), 1),
            (coefficient_energy, trace_loss),
            (coefficient_energy, coefficient_energy),
        ),
        ("off-Bessel repetition", (1, -1), remainder_rows(True), remainder_rows(False)),
        ("orthogonal split", 3, removed, with_overlap),
    ]


def verify(disable_detector):
    observations = cases()
    for branch, expected, clean, planted in observations:
        if clean != expected:
            raise SystemExit(f"{branch}: clean {clean!r}, expected {expected!r}")
        if disable_detector or planted == expected:
            raise SystemExit(f"{branch}: planted defect accepted")
    print(f"{len(observations)} clean controls, {len(observations)} planted defects rejected")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    verify(parser.parse_args().disable_detector)
