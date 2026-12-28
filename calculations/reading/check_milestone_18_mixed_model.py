"""Finite controls for the mixed-model calculations and local map wording."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import re


STATUS_MARKERS = re.compile(r"\b(?:(?i:reviews?|reviewed|referee)|PASS|REVISE)\b")


def status_lines(text):
    return [line for line in text.splitlines() if STATUS_MARKERS.search(line)]


def accepts(observed, expected):
    return observed == expected


def controls(bypass=False):
    # Each tuple holds an independently worked accepted value and a deliberate error.
    # Split finite coordinates use F5 with the order-four character chi(2)=i.
    chi = {1: 1, 2: 1j, 3: -1j, 4: -1}
    finite_base_change = chi[2] / chi[1]
    g_transpose_bar = ((1, 4), (0, 1))  # g_S = ((1, 1), (0, 1))
    supported_fiber = (2, 5)
    normalized_radical_mean = Q(1, 5)
    tests = [
        ("half trace", Q(2 * 3, 2), 3, 6),
        ("Levi power", 2**3, 8, Q(1, 8)),
        ("slice at normalized coordinate", Q(6, 2), 3, 12),
        ("unit extension and right inverse", 2 * pow(2, -1, 5) % 5, 1, 0),
        ("short pair nonzero on full-rank support", (1 * 2 + 2 * 2) % 5, 1, 0),
        ("inverse transpose at the conjugate place",
         tuple(row[1] for row in g_transpose_bar), (4, 1), (1, 1)),
        ("twisted row invariance", chi[2] * chi[2]**-1, 1, chi[2]**-1),
        ("finite base change with both readings", chi[2]**-1 * finite_base_change, 1,
         chi[2]**-1 / finite_base_change),
        ("reciprocal real period factor", (1j * 4) / (1j * 2), 2,
         (1j * 4) * (1j * 2)),
        ("orbit with trivial small stabilizer", len({0, 1, 2}) * 3, 9, 3),
        ("quotient measure with one product-Haar adjustment",
         Q(6, 2) * sum(supported_fiber), 21, 6 * sum(supported_fiber)),
        ("unsupported finite block coset", int(False) * 8, 0, 8),
        ("zero common integrality or zero period",
         (int(False) * 8, 3 * 0 * 5), (0, 0), (8, 15)),
        ("radical probability mass", 5 * normalized_radical_mean, 1, 5),
        ("anisotropic central frequency", sum((1, 1j, -1, -1j)) / 4, 0, 1),
        ("nonzero isotropic multiplier", sum((1, -1)) / 2, 0, 1),
        ("zero vector keeps vacuum mass", Q(3, 2) * 2, 3, 2),
        ("target Levi density", 2**(2 + 1), 8, 4),
        ("section modulus before unit restriction", Q(1, 5)**2, Q(1, 25), 1),
        ("fixed nonzero quotient multiplier in a zero case", (1, 1 * 0), (1, 0), (0, 0)),
        ("map wording", bool(status_lines("Bound each subtotal to pass to the integral over U(V).")), False,
         bool(status_lines("The chapter and map await independent review."))),
        ("old phase label in a map", bool(status_lines("Input 04ca6eee and repair 7dccf614.")),
         False, bool(status_lines("Input 04ca6eee (Run 54 REVISE)."))),
    ]
    for label, observed, expected, plant in tests:
        if not accepts(observed, expected):
            raise SystemExit(f"Clean control rejected: {label}")
        if (bypass or accepts(plant, expected)):
            raise SystemExit(f"Planted defect accepted: {label}")
    return len(tests)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--bypass-detector", action="store_true")
    args = parser.parse_args()
    count = controls(args.bypass_detector)
    if not args.self_test:
        folder = Path(__file__).resolve().parents[2] / "reading"
        for pattern in ("milestone-15*map*.md", "milestone-18*map*.md"):
            for path in sorted(folder.glob(pattern)):
                bad = status_lines(path.read_text(encoding="utf-8"))
                if bad:
                    raise SystemExit(f"Review wording in {path.name}: {bad[0]}")
    print(f"{count} clean controls and {count} planted defects checked")
