"""Finite controls for the real-period calculation, separate from the analytic inputs."""

import argparse
from fractions import Fraction as F
from math import isclose, prod


def close(a, b):
    return isclose(a.real, b.real, rel_tol=1e-12, abs_tol=1e-12) and isclose(
        a.imag, b.imag, rel_tol=1e-12, abs_tol=1e-12
    )


def gram(a, b, sign):
    return a[0].conjugate() * b[0] + sign * a[1].conjugate() * b[1]


def project(a, base, sign):
    multiplier = gram(a, base, sign) / gram(a, a, sign)
    return tuple(entry * multiplier for entry in a)


def apply(matrix, column):
    return tuple(sum(a * x for a, x in zip(row, column)) for row in matrix)


def relative_projection(frame, moved_bumps, invert):
    if not any(moved_bumps):
        return None
    return tuple(entry * invert(gram(frame, frame, 1)) * frame[0] for entry in frame)


def determinant_quotient(infinite_determinants, weights, rank):
    half_rank = rank // 2
    numerator = prod(d ** (half_rank + weight) for d, weight in zip(infinite_determinants, weights))
    base_change = prod(
        (d / d.conjugate()) ** weight for d, weight in zip(infinite_determinants, weights)
    )
    idele_module = prod(d.real**2 + d.imag**2 for d in infinite_determinants)
    return (numerator.real**2 + numerator.imag**2) / (base_change * idele_module**half_rank)


def multiplication_checks():
    x0 = (1, 0)
    scale = 2 + 1j
    noncompact_frame = (F(5, 3), F(4, 3))
    projected = project(noncompact_frame, x0, -1)
    scaled = project(tuple(scale * x for x in noncompact_frame), x0, -1)
    yield "right column change", all(close(a, b) for a, b in zip(projected, scaled)), scaled == noncompact_frame

    frame = (2, 0)
    # Outside the bump we need no inverse. On one nonzero moved bump its Gram provides the inverse.
    off_support = relative_projection(frame, (0, 0), lambda _: None)
    yield "all moved bumps zero", off_support is None, off_support == x0
    on_support = relative_projection(frame, (0, 1), lambda gram_value: F(1, gram_value))
    yield "one moved bump certifies inversion", on_support == x0, on_support == frame

    # In the model x1 = k x0 u, take u=i, q=-1, k the identity, and h=diag(-i,-1).
    # The transformed frame is h^-1 x0 u^-1 B. The lower diagonal cancels too.
    b = 1 + 2j
    correct_acted_frame = apply(((1j, 0), (0, -1)), (b / 1j, 0))
    bad_acted_frame = apply(((1j, 0), (0, -1)), (b * 1j, 0))
    yield "inverse upper block in the slice", correct_acted_frame == (b, 0), bad_acted_frame == (b, 0)
    q = 1j
    yield "inverse lower block in the translate", q**-1 * q == 1, q * q == 1
    # Both twisted operators cancel even when j-mu < 0.
    phase = 1j
    twist = -1
    yield "same Weil twist on both operators", phase**twist * (phase**-1)**twist == 1, phase**twist * (phase**-1)**(-twist) == 1

    # An ambient frame can keep its projected plane while columns leave every bounded set.
    large_frame = (10, 0)
    projection_in_bump = project(large_frame, x0, 1) == x0
    moved_frame_in_bump = abs(large_frame[0]) <= 2
    yield "both bumps bound the frame", projection_in_bump and not moved_frame_in_bump, projection_in_bump and moved_frame_in_bump
    section_weight = lambda rho, moved: rho * moved * (3 + 2j)
    yield "zero weight at h", section_weight(0, 1) == 0, section_weight(1, 1) == 0
    yield "zero small profile", section_weight(1, 0) == 0, section_weight(1, 1) == 0

    # A rank-one example with fixed example Haar scale 3/2.
    vacuum_integral = F(3, 2) * 4
    profile_integral = F(3, 2) * 8
    lower_value = F(7)
    kappa = vacuum_integral / profile_integral
    exchanged_zero = profile_integral * kappa * lower_value / vacuum_integral
    yield "Gaussian mass for the exchanged zero", exchanged_zero == lower_value, profile_integral * lower_value / vacuum_integral == lower_value


def scalar_checks():
    local = determinant_quotient((1 + 2j,), (1,), 2)
    yield "one-place conjugate phase", close(local, -3 - 4j), close(local, -3 + 4j)
    yield "complex idele module", close(local, (-3 - 4j)), close(local * 5**0.5, -3 - 4j)
    yield "base change belongs in the divisor", close(local, -3 - 4j), close(25 * ((-3 + 4j) / 5) * 5, -3 - 4j)
    weights = (1, 2)
    determinants = (1 + 2j, 2 + 1j)
    actual = determinant_quotient(determinants, weights, 4)
    expected = (-3 - 4j) * (-7 - 24j)
    yield "independent place weights", close(actual, expected), close(determinant_quotient(determinants, (1, 1), 4), expected)

    zero_rank_determinants = (1 + 0j, 1 + 0j)
    empty_block = determinant_quotient(zero_rank_determinants, weights, 4)
    equal_rank_mass = F(3, 2)
    yield "empty small block keeps quotient mass", close(empty_block * equal_rank_mass, equal_rank_mass), close(empty_block, equal_rank_mass)

    # Represented test: the positive line accepts 4 from 2 and no negative index.
    represented = gram((2, 0), (2, 0), 1)
    yield "represented and excluded indices", represented == 4 and represented != -1, represented == -1
    q = 3
    represented_after_change = (6 / q) ** 2
    yield "undo the Fourier column change", represented_after_change == 4, 6**2 == 4

    # Constant integrated equal-rank test with two different kernel values, same Haar.
    g1 = (2, 0)
    g2 = (0, 2)
    weights = (F(3, 4), F(3, 4))
    integrated = lambda values: sum(w * v for w, v in zip(weights, values))
    yield "equal-rank integral, not kernel value", integrated(g1) == integrated(g2) == equal_rank_mass, g1[0] == g2[0]
    small_value = 2 - 1j
    yield "zero period gives zero without division by the small functional", 0 * small_value == 0, small_value == 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    arguments = parser.parse_args()
    cases = [*multiplication_checks(), *scalar_checks()]
    for name, clean, planted in cases:
        if not clean:
            raise AssertionError(f"clean control failed: {name}")
        if arguments.disable_detector or planted:
            raise AssertionError(f"planted defect accepted: {name}")
    print(f"{len(cases)} clean controls passed and {len(cases)} planted defects rejected.")


if __name__ == "__main__":
    main()
