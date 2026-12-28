"""Finite controls for the cusp, product span and comparison derivation."""

import argparse
from fractions import Fraction as Q
from math import exp, pi


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def minor_expansion(coefficients, basis):
    rows = [
        [sum(coefficients[i][k] * basis[k][j] for k in range(2)) for j in range(2)]
        for i in range(2)
    ]
    return determinant(rows)


def finite_trace_mean(residue, normalized):
    value = sum(1 if (character * residue) % 2 == 0 else -1 for character in range(2))
    return Q(value, 2 if normalized else 1)


def cases():
    b = 625
    # Square both minima to avoid approximate radicals at the equality case.
    carrier_sq = Q(1, 5 * b * 25)
    good_sq = Q(1, 5 * b**24)
    threshold_sq = Q(1, b**26)

    # M may be b^22 and sqrt(d) may be sqrt(b) in the size comparison.
    level_sq = b**44 * b
    eta = [Q(1, 16), Q(1, 16)]
    # For u(a), use sigma=8, omega=2, R1=5, R2=7, N+=3 and N-=4.
    good_weight = (8 - 3 + 2, 8 + 5 + 2 + 7 + 4)
    complement = (2, 2 + 7 + 4)

    s_norm, h_norm, exponent = 2, 3, 6
    growth = (s_norm * h_norm) ** exponent
    scale = Q(7, 25)  # |q1/pi_M^2| with q1=7, M=25
    original_norm_bound = (Q(1, b) ** 13)
    deg, q = 7, 8
    gaussian_times_packing = ((4 * (deg + 2 * q)) ** q) * Q(5, 9) ** (2 * q)
    carrier = (0, 3 * 2)
    u1, u2, u3 = (-4, 13), (4, 19), (0, 38)
    fock_at_one, phi_peak, J = 3, 5, 7
    identity = fock_at_one * phi_peak * J

    basis = ((2, 1), (1, 3))
    coefficients = ((1, 2), (3, 5))
    expanded = determinant(coefficients) * determinant(basis)
    residues_top, residues_bottom = (2, 3), (4, -1)
    product_grid = [
        residues_top[i] * residues_bottom[j] for i in range(2) for j in range(2)
    ]

    # An isolated nonzero class/Weyl coordinate is missed by any one test in
    # the first class. Orthogonality sets the entire displayed family to zero.
    class_test = ((0, 0), (0, 4))
    v = 2 + 3j
    delta, B = Q(1, 97), 11
    weights = (1, 1j, -1, -1j)
    constant_mode = sum((3 + 2 * w) for w in weights) / len(weights)

    glue_factor, period = 3, 12
    glue_scalar = 1 + 2j
    norm_squared = (glue_scalar.conjugate() * glue_scalar).real
    # A Gram comparison with an injective lift and an ambient complement.
    gram = 4
    compression = 3

    additive_indices = [(a, b) for a in range(2) for b in range(2)]
    fourier_coefficients = [
        Q(sum(value * (-1)**(a * i + b * j)
              for value, (i, j) in zip(product_grid, additive_indices)), 4)
        for a, b in additive_indices
    ]
    reconstructed_grid = [
        sum(c * (-1)**(a * i + b * j)
            for c, (a, b) in zip(fourier_coefficients, additive_indices))
        for i, j in additive_indices
    ]
    truncated_grid = [
        sum(c * (-1)**(a * i + b * j)
            for c, (a, b) in zip(fourier_coefficients[:-1], additive_indices))
        for i, j in additive_indices
    ]

    return [
        ("strict half-supremum at a peak", 6 > Q(10, 2), 5 > Q(10, 2)),
        ("imaginary sizes are added across places", 8 * sum(eta) == 1, 8 * max(eta) == 1),
        ("period-one Schwarz factor", exp(2 - 2 * pi) < 0.5, exp(2 - pi / 2) < 0.5),
        ("good form requires the multiplied level",
         b**44 < level_sq <= b**46, level_sq <= b),
        ("conjugate good-form sign blocks",
         good_weight == tuple(a + d for a, d in zip((5, 13), complement)),
         good_weight == tuple(a + d for a, d in zip((5, 13), complement[::-1]))),
        ("two cusp minima meet at b=625", carrier_sq * good_sq == threshold_sq,
         Q(1, 5 * b**24) * good_sq >= threshold_sq),
        ("definite padding preserves the capped minimum",
         min(Q(1, 7), 1, 1) == Q(1, 7), min(Q(1, 7), Q(1, 9), 1) == Q(1, 7)),
        ("normalized finite mean", [finite_trace_mean(z, True) for z in (0, 1)] == [1, 0],
         [finite_trace_mean(z, False) for z in (0, 1)] == [1, 0]),
        ("denominator uses the square of the level generator",
         scale * 25 == 7, scale * 5 == 7),
        ("separation uses the source and target minima", Q(1, b**6) * Q(1, b**7) == original_norm_bound,
         Q(1, b**6) * Q(1, b**8) >= original_norm_bound),
        ("packing constant 100 and exponent 2q",
         gaussian_times_packing == Q(100 * (deg + 2 * q), 9**2) ** q,
         gaussian_times_packing == Q(20 * (deg + 2 * q), 9**2) ** q),
        ("real growth in both coordinates", growth == s_norm**exponent * h_norm**exponent,
         growth == h_norm**exponent),
        ("weight sum on the carrier",
         tuple(a + b1 + c for a, b1, c in zip(carrier, u1, u2)) == u3,
         tuple(a + b1 for a, b1 in zip(u1, u2)) == u3),
        ("short-basis determinant expansion", minor_expansion(coefficients, basis) == expanded,
         minor_expansion(coefficients, basis) == determinant(basis)),
        ("all row-product residue values survive Fourier expansion",
         reconstructed_grid == product_grid, truncated_grid == product_grid),
        ("positive common model mass", identity == 105 and J > 0, fock_at_one * phi_peak == 105),
        ("carrier and weighted integral both enter the relative error",
         2 * identity * Q(1, B**20) * B == 2 * identity * Q(1, B**19),
         2 * identity * Q(1, B**20) == 2 * identity * Q(1, B**19)),
        ("tail absorption at b=2^25 and t=14",
         25 * 14**3 + 25 * 14 * 14**2 == 2 * 25 * 14**3,
         25 * 13**3 + 25 * 14 * 13**2 <= 2 * 25 * 13**3),
        ("tail absorption rejects the weaker b",
         25 * 14**3 + 25 * 14 * 14**2 <= 2 * 25 * 14**3,
         25 * 14**3 + 24 * 14 * 14**2 <= 2 * 24 * 14**3),
        ("test every class and Weyl coordinate",
         any(x != 0 for c in class_test for x in c),
         any(x != 0 for x in class_test[0])),
        ("conjugate the supplied Weyl test", v.conjugate().conjugate() == v, v.conjugate() == v),
        ("each comparison uses two approximation errors",
         abs(delta - (-delta)) <= 2 * delta, abs(delta - (-delta)) <= delta),
        ("probability circle projection", constant_mode == 3, constant_mode * len(weights) == 3),
        ("division uses both positive factors",
         (J * 5 * 4 * delta * B) / (J * 5) == 4 * delta * B,
         (J * 5 * 4 * delta * B) / 5 == 4 * delta * B),
        ("identity adds one delta", (4 * B + 1) * delta - (4 * B) * delta == delta,
         (4 * B) * delta - (4 * B) * delta == delta),
        ("strict final coefficient", Q(8 * B + 2, B**19) < 1, Q(8 * B + 2, B) < 1),
        ("single-copy gluing test retains its factor", period / glue_factor == 4, period == 4),
        ("zero scalar contradicted only on a nonzero space",
         0 * glue_factor != period, 0 * glue_factor != 0),
        ("adjoint introduces modulus square", norm_squared == 5, glue_scalar**2 == 5),
        ("compression is taken on the lift range",
         gram * compression == 12, gram * compression * 7 == 12),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    controls = cases()
    for name, clean, weakened in controls:
        if not clean:
            raise SystemExit(f"Clean case failed: {name}")
        if weakened or args.disable_detector:
            raise SystemExit(f"Weakened case escaped: {name}")
    print(f"{len(controls)} clean cases passed and {len(controls)} weakened cases were rejected.")


if __name__ == "__main__":
    main()
