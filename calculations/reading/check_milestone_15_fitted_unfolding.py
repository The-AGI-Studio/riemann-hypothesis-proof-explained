"""Check the finite arithmetic of the fitted unfolding and remaining terms."""

from argparse import ArgumentParser
from fractions import Fraction as F


def model(fault=None):
    volume, covolume = 5, 3
    raw_amplitude = 6 + 9j
    petersson = raw_amplitude * (1 if fault == "omit finite volume" else volume)
    scaled = raw_amplitude / covolume
    operator_entry = scaled if fault == "omit conjugation" else scaled.conjugate()

    # Small exact numbers illustrate the formulas, outside the admissible range.
    b, k, f = 16, 4, 1
    m, tau, level = k * f, b, b**20
    meeting = 1 if fault == "drop meeting gain" else b**5
    main_link = F(tau**8, meeting**k)
    zero_class = "main" if fault == "count equal zero links as main" else "complement"
    zero_bound = tau * tau**6 * F(1, tau**16)

    # Use link corank one, common-lattice corank two and the upper mass ratio.
    gain = F(1) if fault == "drop link corank gain" else F(level, 2)
    distinct_bound = tau * tau**8 * (F(level, b**6) ** m) / gain**k

    denominator = 1 if fault == "omit covolume square" else 5**2
    cut_square = F(9 + 16, denominator)
    full_bound_squared = (1 + F(1, 2)) ** 2
    if fault == "add full-to-cut error in the square":
        full_bound_squared = 1 + F(1, 2) ** 2
    places = 2 if fault == "omit conjugate places" else 4
    return {
        "raw Petersson pairing": petersson,
        "normalized entry": operator_entry,
        "equal nonzero link bound": main_link,
        "equal zero discriminants": (zero_class, zero_bound),
        "different links": ("complement", distinct_bound),
        "normalized cut square": cut_square,
        "root of the full moment squared": full_bound_squared,
        "meeting product": 11**places,
    }


EXPECTED = {
    "raw Petersson pairing": 30 + 45j,
    "normalized entry": 2 - 3j,
    "equal nonzero link bound": F(1, 16**12),
    "equal zero discriminants": ("complement", F(1, 16**9)),
    "different links": ("complement", F(2**4, 16**15)),
    "normalized cut square": F(1),
    "root of the full moment squared": F(9, 4),
    "meeting product": 14641,
}


FAULTS = {
    "omit finite volume": "raw Petersson pairing",
    "omit conjugation": "normalized entry",
    "drop meeting gain": "equal nonzero link bound",
    "count equal zero links as main": "equal zero discriminants",
    "drop link corank gain": "different links",
    "omit covolume square": "normalized cut square",
    "add full-to-cut error in the square": "root of the full moment squared",
    "omit conjugate places": "meeting product",
}


def differences(actual, expected, disabled=False):
    if disabled:
        return set()
    return {key for key, value in expected.items() if actual[key] != value}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    assert not differences(model(), EXPECTED, args.disable_detector), "clean model failed"
    for fault, expected_key in FAULTS.items():
        assert differences(model(fault), EXPECTED, args.disable_detector) == {expected_key}, fault
    print(f"{len(EXPECTED)} clean checks, {len(FAULTS)} mutations rejected")


if __name__ == "__main__":
    main()
