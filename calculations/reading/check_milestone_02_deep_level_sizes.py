"""Finite controls for the deep-level size trace."""

import argparse


def controls():
    rank, places, ceiling_x = 11, 2, 26
    a = rank**4
    pairing_exponent = 20 * (2 * rank + 1)**2
    exponent = ceiling_x * 20 * a * (places + 1) * (3 * rank + 2)
    yield "level comparison in the common base", exponent, 799_398_600, 799_398_599
    yield "level exponent meets its boundary", True, 799_398_600 >= exponent, 799_398_599 >= exponent
    yield "local pairing uses both ranks", 10_580, pairing_exponent, 20 * (2 * rank)**2
    yield "strict threshold for the pairing exponent", True, pairing_exponent < a, pairing_exponent < 10_580

    tower_order, discriminant_prime = 12, 7
    conductor = tower_order * discriminant_prime
    root_discriminant = 13

    def cusp_constant(integer_in_different):
        return 8 * places * rank * root_discriminant + 48 * rank**6 * places**2 * integer_in_different + 1

    yield "cusp constant uses the full conductor", 28_571_738_097, cusp_constant(conductor), cusp_constant(tower_order)

    tail_length = 8
    local_exponent = 4 + (2 * tail_length + 2)
    yield "archimedean pairing power", 22, local_exponent, 4 + 2 * tail_length
    yield "gap lives on the half-parameter", 16, abs(19 - (-13)) // 2, abs(19 - (-13))

    x = 10**42
    # L_b^3 <= x here. This checks the rational polynomial comparison after that step.
    log_majorant = 10**30 * 1078**3 * x**34
    yield "log budget uses the seventh power of rank", True, log_majorant < x**35, log_majorant < x**30

    # At the equal-level boundary the ideal norm would admit the weakened exponent.
    lowered_generator = 799_398_599
    yield "complex modulus uses the generator", False, lowered_generator >= exponent, 2 * lowered_generator >= exponent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--detector-disabled", action="store_true")
    args = parser.parse_args()
    count = 0
    for label, expected, clean, weakened in controls():
        clean_accepted = args.detector_disabled or clean == expected
        weakened_accepted = args.detector_disabled or weakened == expected
        if not clean_accepted or weakened_accepted:
            print(f"FAIL {label}: clean={clean!r}, weakened={weakened!r}, expected={expected!r}")
            return 1
        count += 1
    print(f"{count} clean controls accepted and {count} weakened controls rejected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
