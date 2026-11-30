"""Reproduce the public examples and figures using Python 3.11 or later."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from argparse import ArgumentParser
from fractions import Fraction
from html import escape
from math import exp, fsum, isqrt, log, pi, sqrt
from pathlib import Path

from check_matrix import multiply

FIRST, LAST = 2657, 3200
EULER_GAMMA = 0.5772156649015328606
# Andrew Odlyzko's first-100 table, rounded here to nine decimal places.
# https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros2
ZERO_HEIGHTS = (
    14.134725142, 21.022039639, 25.010857580, 30.424876126, 32.935061588,
    37.586178159, 40.918719012, 43.327073281, 48.005150881, 49.773832478,
)
PALETTES = {
    "light": ("#ffffff", "#142136", "#486181", "#cbd8e9", "#005a9c", "#8b4216", "#d7eaf6"),
    "dark": ("#101927", "#f5f7fb", "#c4d1e3", "#42566e", "#77ccff", "#ffc079", "#244760"),
}


def prime_counts(limit):
    """Sieve the integers and return the count through each integer, inclusive."""
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if is_prime[p]:
            is_prime[p*p:limit+1:p] = bytes((limit - p*p) // p + 1)
    count = 0
    counts = []
    for flag in is_prime:
        count += flag
        counts.append(count)
    return counts


def li(x):
    """Evaluate Ei(log x) with NIST DLMF equation 6.6.1."""
    u = log(x)
    term = 1.
    terms = []
    for k in range(1, 65):
        term *= u / k
        terms.append(term / k)
    # From term 65 onward the terms decrease at least as fast as this ratio.
    first_omitted = term * u / (65 * 65)
    if first_omitted / (1 - u / 66) >= 1e-20:
        raise ValueError("increase the series length for this x")
    return EULER_GAMMA + log(u) + fsum(terms)


def rh_error_radius(x):
    """Schoenfeld (1976), Corollary 1, equation 6.18."""
    if x < FIRST:
        raise ValueError("Schoenfeld's two-sided bound starts at 2657")
    return sqrt(x) * log(x) / (8 * pi)


def number(x):
    return f"{float(x):.3f}".rstrip("0").rstrip(".")


def line(x1, y1, x2, y2, stroke, width=1, properties=""):
    return (
        f'<line x1="{number(x1)}" y1="{number(y1)}" x2="{number(x2)}" y2="{number(y2)}"'
        f' stroke="{stroke}" stroke-width="{width}" {properties}/>'
    )


def label(x, y, value, color, size=16, position="start", weight="400"):
    return (
        f'<text x="{number(x)}" y="{number(y)}" fill="{color}" font-size="{size}"'
        f' text-anchor="{position}" font-weight="{weight}">{escape(value)}</text>'
    )


def path(points, stroke="none", width=0, fill="none", finish=""):
    vertices = " L ".join(f"{number(x)} {number(y)}" for x, y in points)
    return (
        f'<path d="M {vertices}{finish}" fill="{fill}" stroke="{stroke}"'
        f' stroke-width="{width}" stroke-linejoin="round"/>'
    )


def svg(title, description, width, height, background, elements):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}"'
        ' role="img" aria-labelledby="title description" font-family="system-ui, sans-serif">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="description">{escape(description)}</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        *elements,
        "</svg>",
        "",
    ])


def prime_chart(rows, palette):
    background, ink, muted, grid, exact, smooth, band = palette
    x_at = lambda v: 93 + (v - FIRST) * 684 / (LAST - FIRST)
    y_at = lambda v: 312 - (v - 360) * 210 / 120
    error_at = lambda v: 460 - v * 4.4
    elements = [
        label(40, 43, "How far is the estimate from the actual count?", ink, 27, weight="700"),
        line(94, 75, 125, 75, exact, 3),
        label(132, 81, "Actual count π(x)", ink),
        line(313, 75, 344, 75, smooth, 3, 'stroke-dasharray="6 4"'),
        label(351, 81, "Smooth estimate li(x)", ink),
        f'<rect x="552" y="67" width="28" height="16" fill="{band}" stroke="{grid}"/>',
        label(588, 81, "RH error band", ink),
    ]
    for tick in (360, 390, 420, 450, 480):
        elements.extend((line(93, y_at(tick), 777, y_at(tick), grid),
                         label(82, y_at(tick)+6, str(tick), muted, position="end")))
    for tick in (-20, 0, 20):
        elements.extend((line(93, error_at(tick), 777, error_at(tick), grid),
                         label(82, error_at(tick)+6, str(tick), muted, position="end")))
    elements.append(label(93, 353, "Actual minus estimate (same cutoffs, enlarged vertical scale)", ink, 18, weight="650"))
    upper = [(x_at(x), error_at(radius)) for x, _, _, radius in rows]
    lower = [(x_at(x), error_at(-radius)) for x, _, _, radius in reversed(rows)]
    elements.append(path(upper + lower, fill=band, finish=" Z"))
    elements.append(line(93, error_at(0), 777, error_at(0), muted, properties='stroke-dasharray="6 4"'))
    steps = [(x_at(rows[0][0]), y_at(rows[0][1]))]
    errors = [(x_at(rows[0][0]), error_at(rows[0][1] - rows[0][2]))]
    for previous, current in zip(rows, rows[1:]):
        x, count, estimate, _ = current
        steps.append((x_at(x), y_at(previous[1])))
        errors.append((x_at(x), error_at(previous[1] - estimate)))
        if count != previous[1]:
            steps.append((x_at(x), y_at(count)))
            errors.append((x_at(x), error_at(count - estimate)))
    elements.append(path(steps, exact, 2.5))
    # Join evaluation points of the smooth curve; count jumps are drawn explicitly.
    smooth_points = " ".join(f"{number(x_at(x))},{number(y_at(value))}" for x, _, value, _ in rows)
    elements.append(
        f'<polyline points="{smooth_points}" fill="none" stroke="{smooth}" stroke-width="2.5" stroke-dasharray="6 4"/>'
    )
    elements.append(path(errors, exact, 2.5))
    for tick in (2700, 2800, 2900, 3000, 3100, 3200):
        x = x_at(tick)
        elements.extend((line(x, 551, x, 558, muted), label(x, 578, f"{tick:,}", muted, position="middle")))
    elements.append(label(435, 610, "Cutoff x", ink, 18, "middle"))
    return svg("Prime counts and the RH error band",
               "The top curve is a staircase. The bottom panel shows its difference from li(x) inside the shaded band.",
               830, 630, background, elements)


def zero_chart(palette):
    background, ink, muted, grid, exact, _, _ = palette
    x_at = lambda v: 222 + 388 * v
    y_at = lambda v: 488 - 7.2 * v
    elements = [
        label(40, 43, "The first ten zeros above the real axis", ink, 27, weight="700"),
        label(91, 82, "Height", muted, 18),
    ]
    for height in range(0, 51, 10):
        y = y_at(height)
        elements.extend((line(222, y, 610, y, grid), label(205, y+5, str(height), muted, position="end")))
    for coordinate in (0, 0.5, 1):
        x = x_at(coordinate)
        elements.extend((line(x, y_at(0), x, y_at(55), exact if coordinate == .5 else grid,
                              2 if coordinate == .5 else 1, 'stroke-dasharray="6 4"'),
                         label(x, 517, str(coordinate), muted, position="middle")))
    for height in ZERO_HEIGHTS:
        elements.append(f'<circle cx="{number(x_at(.5))}" cy="{number(y_at(height))}" r="5.4" fill="{exact}"/>')
    elements.extend((
        line(x_at(.5)+5.4, y_at(ZERO_HEIGHTS[0]), x_at(.5)+13, y_at(ZERO_HEIGHTS[0]),
             ink, 1.5, 'data-label-for="1st"'),
        f'<polyline points="{number(x_at(.5)+2.7)},{number(y_at(ZERO_HEIGHTS[-1])-2.7*sqrt(3))} '
        f'{number(x_at(.5)+9)},118 {number(x_at(.5)+13)},118" '
        f'fill="none" stroke="{ink}" stroke-width="1.5" data-label-for="10th"/>',
        label(x_at(.5)+18, y_at(ZERO_HEIGHTS[0])+5, "1st  ·  14.134725…", ink, 17),
        label(x_at(.5)+18, 113, "10th  ·  49.773832…", ink, 17),
        label(x_at(.5), 550, "Horizontal coordinate (real part)", ink, 18, "middle"),
        label(x_at(.5), 82, "Critical line", exact, 18, "middle", "700"),
    ))
    return svg("First ten nontrivial zeta zeros above the real axis",
               "Ten points at distinct heights lie on the vertical line at horizontal coordinate one half.",
               830, 575, background, elements)


def matrix_coefficients():
    det = multiply({(0, 0, 0): 2, (1, 0, 0): -1}, {(0, 0, 0): 3, (1, 0, 0): -1})
    det[(0, 1, 0)] = -1
    at_zero = {powers: value for powers, value in det.items() if powers[0] == 0}
    return det, at_zero, multiply(at_zero, {(0, 1, 1): 5})


def matrix_chart(palette, coefficients):
    background, ink, muted, grid, exact, _, band = palette
    xy = coefficients[(0, 1, 1)]
    xxy = -coefficients[(0, 2, 1)]
    elements = [label(40, 44, "How two determinants give a coefficient", ink, 27, weight="700")]
    for y in (76, 174, 272):
        elements.append(f'<rect x="40" y="{y}" width="750" height="72" rx="6" fill="{band}" stroke="{grid}"/>')
    elements.extend((
        label(60, 103, "1   Form the determinant", ink, 18, weight="700"),
        label(60, 130, "Rows (2 − T, X), (1, 3 − T) give T² − 5T + 6 − X", ink, 20),
        label(60, 201, "2   Set T to zero and multiply by the second determinant", ink, 18, weight="700"),
        label(60, 228, "First determinant: 6 − X · Diagonal block (X, Y): XY · Scale: 5", ink, 18),
        label(60, 299, "3   Keep the coefficient of XY", ink, 18, weight="700"),
        label(60, 326, f"5(6 − X)XY = {xy}XY − {xxy}X²Y", exact, 22, weight="700"),
        label(42, 379, "X²Y is a different power of X. Its coefficient does not enter the answer.", muted, 17),
    ))
    return svg("The small Chapter 6 determinant calculation",
               "Expanding and multiplying the two determinants gives coefficient 30 on XY and minus 5 on X squared Y.",
               830, 410, background, elements)


def divisor_sum(n):
    return sum(d for d in range(1, n+1) if n % d == 0)


def verify_and_report(rows, counts, determinant, at_zero, coefficient):
    assert counts[100] == 25 and counts[3000] == 430 and counts[3200] == 452
    assert abs(li(3000) - 442.75920337664338) < 1e-10
    assert all(abs(count - estimate) < radius for _, count, estimate, radius in rows)
    assert all(abs(previous[1] - current[2]) < current[3]
               for previous, current in zip(rows, rows[1:]))
    try:
        rh_error_radius(FIRST - 1)
    except ValueError:
        pass
    else:
        raise AssertionError("the x=2656 control must be rejected")
    assert abs(430 - li(3000)) > rh_error_radius(3000) / 2
    assert ZERO_HEIGHTS == tuple(sorted(set(ZERO_HEIGHTS))) and len(ZERO_HEIGHTS) == 10
    assert determinant == {(0, 0, 0): 6, (1, 0, 0): -5, (2, 0, 0): 1, (0, 1, 0): -1}
    assert at_zero == {(0, 0, 0): 6, (0, 1, 0): -1}
    assert coefficient == {(0, 1, 1): 30, (0, 2, 1): -5}
    assert 1 + Fraction(1, 4) + Fraction(1, 9) == Fraction(49, 36)
    assert [n*n % 7 for n in range(1, 7)] == [1, 4, 2, 2, 4, 1]
    small_count = log(3)/3 + log(5)/15
    assert 2*(Fraction(1, 3)-Fraction(1, 6)) == Fraction(1, 3)
    assert 2*(Fraction(1, 5)-Fraction(1, 6)) == Fraction(1, 15)
    assert Fraction(1, 6)-Fraction(1, 6) == 0
    assert round(small_count, 4) == .4735
    reflected = 1 - Fraction(2, 5), -2
    assert reflected == (Fraction(3, 5), -2) and 2*2 < 5
    h6 = sum(Fraction(1, n) for n in range(1, 7))
    lagarias_limit = float(h6) + exp(h6) * log(h6)
    robin_limit = exp(EULER_GAMMA) * 5041 * log(log(5041))
    assert h6 == Fraction(49, 20) and divisor_sum(6) == 12 < lagarias_limit
    assert divisor_sum(5041) == 5113 < robin_limit
    for n in (2657, 3000, 3200):
        estimate, radius = li(n), rh_error_radius(n)
        print(f"x={n}  primes={counts[n]}  li={estimate:.6f}  error={counts[n]-estimate:.6f}  band radius={radius:.6f}")
    print(f"Band at 3000: sqrt(x)={sqrt(3000):.6f}; ln(x)={log(3000):.6f}; divisor 8*pi={8*pi:.6f}.")
    print("Controls: x=2656 rejected; half-width band fails at x=3000.")
    print("First ten tabulated zero heights: " + ", ".join(f"{height:.9f}" for height in ZERO_HEIGHTS))
    print(f"Robin n=5041: divisor sum 5113, bound {robin_limit:.6f}")
    print(f"Lagarias n=6: harmonic sum 49/20, divisor sum 12, bound {lagarias_limit:.6f}")
    print(f"Study examples: 49/36; weighted count {small_count:.8f}; reflection (3/5, -2); area <= 4.")
    print("Matrix example: 5(6-X)XY = 30XY - 5X^2Y; coefficient of XY = 30.")


def main():
    command = ArgumentParser(description=__doc__)
    command.add_argument("--output", type=Path, help="write the six SVG figures here")
    options = command.parse_args()
    counts = prime_counts(LAST)
    rows = [(x, counts[x], li(x), rh_error_radius(x)) for x in range(FIRST, LAST + 1)]
    determinant, at_zero, coefficients = matrix_coefficients()
    verify_and_report(rows, counts, determinant, at_zero, coefficients)
    if options.output is not None:
        options.output.mkdir(parents=True, exist_ok=True)
        for theme, palette in PALETTES.items():
            figures = {
                "prime-count-bound": prime_chart(rows, palette),
                "first-ten-zeta-zeros": zero_chart(palette),
                "matrix-coefficient-steps": matrix_chart(palette, coefficients),
            }
            for name, body in figures.items():
                (options.output / f"{name}-{theme}.svg").write_bytes(body.encode("utf-8"))


if __name__ == "__main__":
    main()
