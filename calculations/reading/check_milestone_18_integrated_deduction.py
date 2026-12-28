"""Finite controls for the interfaces in the milestone 18 author deduction.

The expected values are small scalar and finite matrix examples. This checker
does not evaluate an adelic integral, assert nonvanishing of an L-value, or
run the formal proof.
"""

import argparse
from fractions import Fraction as F
from math import prod


def l_star_unit_values(exponent, conductor):
    """Evaluate the conductor part with all positive L-value magnitudes one."""
    positive_value = F(conductor) ** (exponent * exponent)
    return positive_value if exponent >= 0 else 1 / positive_value


def gl_order(rank, residue_order, length):
    choices = (residue_order**rank - residue_order**i for i in range(rank))
    return prod(choices) * residue_order ** ((length - 1) * rank**2)


def controls():
    def line_transfer(lower, conductor, positive_argument):
        square = F(conductor) ** (2 * positive_argument - 1)
        return square * l_star_unit_values(lower, conductor)

    def sign_counts(aux_rank, aux_minus, v_minus):
        return aux_rank - aux_minus + (v_minus + aux_minus + 1)

    def baselines_allowed(baseline, input_norm, injective):
        return baseline != 0 or not (injective and input_norm != 0)

    k = 2
    b = 3
    n = 2 * k
    coefficient = 2j
    line_coefficient = F(1, 3)
    product_size = 11
    peak_size = 625
    q = 5
    gamma_f_norm_inverse = q ** (2 * (2 + 2 * 3))
    g4_length2 = gl_order(1, 5, 2)
    good_gluing = (1 + 2j) * (3 - 1j)
    return [
        ("top ranks and exponent", (12, 9, 3, 3), (n + 2 + 2*b, n + 2 + b, b, n//2 + 1), (12, 9, 3, 2)),
        ("opposite auxiliary signs", 5, sign_counts(3, 2, 1), 6),
        ("normalized central mean", 1, sum((1, 1, 1)) / 3, 3),
        ("full local weight on a uniformizer", 1, F(1, 25) * 25, 25),
        ("real period complex determinant divisor", -3-4j, 25 / (-3+4j), -3+4j),
        ("empty determinant block", 1, prod(()), 0),
        ("small nonzero value with zero top period", 0, 0 * 7, 7),
        ("field-unit Levis at both conjugate readings", 1, (F(2, 3) ** -1) * F(2, 3), F(4, 9)),
        ("positive cone branch at the endpoint", 5, line_transfer(0, 5, 1), line_transfer(0, 5, 0)),
        ("Poisson branch across zero", 1, line_transfer(-1, 5, 1), line_transfer(-1, 5, -1)),
        ("negative dual cone", F(1, 5), line_transfer(-2, 5, 2), line_transfer(-2, 5, -1)),
        ("strict analytic continuation point", (True, -1), (-k+1 > -k, -k+1), (-k > -k, -k)),
        ("zero slice keeps quotient mass", F(3, 2), F(3, 2) * prod(()), 0),
        ("opposite coefficients give square of ratio", 16, (F(24, 6) ** 2) * q * F(1, q), 4),
        ("empty tame family uses the stated fallback", (False, 1), (bool(()), 1), (True, 1)),
        ("one-plane cone prescale and two squares", 4, (F(3, 2)**-1 * F(3, 2) * 2 * 5 * 3)**2 / 225, 9),
        ("complementary determinant at prime five", 2, 3 * 4 % 5, 3),
        ("same square twist", 1j, (-1j)**-1, -1j),
        ("square with zero numerator", 0j, 0 / coefficient, 4 / coefficient),
        ("principal order over local length two", 20, g4_length2, 4),
        ("triangle free-block average and minus", -3, 4 * (-3 / 4), 3),
        ("reversed square has exchange gap zero", 1, l_star_unit_values(0, q), q),
        ("reversed Fourier factor retains the inserted block", 152587890625, gamma_f_norm_inverse, q**4),
        ("triangle injective return on a nonzero base", False, 0 == (2 * 3) * 1, 0 == 0 * 1),
        ("off-diagonal empty line", -6j, (4 / coefficient) * 3, -2j),
        ("diagonal turn denominator", -2j, 4 * 3 / (coefficient / line_coefficient), -6j),
        ("zero Gram baseline with a nonzero input", False, baselines_allowed(0, 1, True), baselines_allowed(0, 1, False)),
        ("separate cusp levels at equality", 1, F(peak_size**52, 625 * peak_size**51), F(peak_size**52, 625 * peak_size**6)),
        ("normalized trace mean on a nonzero residue", 0, F(sum((1, -1)), 2), F(sum((1, 1)), 2)),
        ("carrier bound converts pointwise to relative error", F(1, 2**18), 2 * F(1, 2**20) * 2, F(1, 2**20)),
        ("test every Weyl class", (0, 7), (0, 7), (0, 0)),
        ("one angle-zero comparison yields strict contradiction", True, (8 * product_size + 2) < product_size**19, (8 * product_size + 2) < product_size),
        ("undivided gluing on a nonzero period", 5+5j, good_gluing, 0 * (3-1j)),
        ("modulus square keeps both conjugate factors", 5, ((1 + 2j) * (1 - 2j)).real, -3+4j),
        ("lift-range compression", 28, 4 * 7, 4 * (7*101)),
    ]


def detected(expected, observed, disabled):
    return disabled or observed == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--detector-disabled", action="store_true")
    args = parser.parse_args()
    pairs = controls()
    for name, expected, clean, weakened in pairs:
        if not detected(expected, clean, args.detector_disabled):
            parser.exit(1, f"Rejected clean control: {name}, got {clean!r}\n")
        if detected(expected, weakened, args.detector_disabled):
            parser.exit(1, f"Accepted weakened control: {name}, got {weakened!r}\n")
    print(f"{len(pairs)} clean controls accepted and {len(pairs)} weakened controls rejected.")


if __name__ == "__main__":
    main()
