"""Build the remaining chapter figures, and check their worked inputs."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from argparse import ArgumentParser
from fractions import Fraction
from math import log
from pathlib import Path

from check_local_examples import matrix_product
from rebuild_public_figures import PALETTES, multiply, label, line, path, svg


def bar_counts(palette):
    background, ink, muted, grid, accent, _, shade = palette
    squares = {n*n % 7 for n in range(1, 7)}
    terms = [0 if n in squares else 2 * log(n) * (1/n - 1/6) for n in (2, 3, 4, 5)]
    assert squares == {1, 2, 4} and round(sum(terms), 8) == .47349996
    elements = [
        label(40, 45, "Which prime powers contribute below 6?", ink, 28, weight="700"),
        label(40, 78, "Contribution to the weighted sum", muted, 17),
        line(110, 285, 740, 285, muted),
    ]
    for i, (n, value) in enumerate(zip((2, 3, 4, 5), terms, strict=True)):
        cx, h = 175 + 160*i, value*450
        elements.extend((
            f'<rect x="{cx-49}" y="{285-h:.3f}" width="98" height="{h:.3f}" fill="{shade}" stroke="{accent}" stroke-width="2"/>',
            label(cx, 269-h, f"{value:.4f}" if value else "0", ink, 18, "middle"),
            label(cx, 312, str(n), ink, 19, "middle", "650"),
        ))
    elements.append(label(425, 348, "The cutoff is 6. Together, 3 and 5 contribute 0.4735.", ink, 18, "middle"))
    return svg("Weighted count below 6", "The bars for 2 and 4 have zero height. The bars at 3 and 5 sum to about 0.4735.",
               830, 373, background, elements)


def cutoffs(palette):
    background, ink, muted, grid, accent, orange, _ = palette
    def weight(n, cutoff):
        return max(Fraction(20, n) - Fraction(20, cutoff), 0)
    assert weight(20, 10) == 0 and weight(20, 100) == Fraction(4, 5)
    x_at = lambda x: 93 + 6.55*x
    y_at = lambda y: 280 - 66*y
    elements = [
        label(40, 44, "The same weight can stop at two different cutoffs", ink, 25, weight="700"),
        label(40, 76, "Toy model with a = 20. The graph starts at input 8.", muted, 17),
        line(93, 280, 747, 280, muted),
        line(x_at(20), 99, x_at(20), 280, grid, properties='stroke-dasharray="5 4"'),
        path([(x_at(n), y_at(weight(n, 10))) for n in range(8, 101)], orange, 3),
        path([(x_at(n), y_at(weight(n, 100))) for n in range(8, 101)], accent, 3),
    ]
    for point in (10, 20, 50, 100):
        x = x_at(point)
        elements.extend((line(x, 279, x, 287, muted), label(x, 311, str(point), muted, position="middle")))
    elements.extend((
        line(94, 339, 120, 339, orange, 3),
        label(131, 345, "near cutoff: weight 0 at 20", orange, 17),
        line(406, 339, 432, 339, accent, 3),
        label(443, 345, "far cutoff: weight 0.8 at 20", accent, 17),
    ))
    return svg("Near and far cutoffs", "At input 20 the weight for cutoff 10 is zero and that for cutoff 100 is four fifths.",
               830, 369, background, elements)


def panels(palette, title, description, cards, footer):
    background, ink, muted, grid, accent, _, shade = palette
    elements = [label(40, 44, title, ink, 26, weight="700")]
    for i, (heading, body, result) in enumerate(cards):
        x = 40 + 382*i
        elements.extend((
            f'<rect x="{x}" y="76" width="368" height="185" rx="6" fill="{shade}" stroke="{grid}"/>',
            label(x+18, 116, heading, ink, 20, weight="700"),
            label(x+18, 166, body, ink, 17),
            label(x+18, 219, result, accent, 20, weight="700"),
        ))
    elements.append(label(42, 300, footer, muted, 17))
    return svg(title, description, 830, 326, background, elements)


def subgroups(palette):
    q = 25
    invertible = (q*q-1)*(q*q-q)
    triangular, diagonal = (q-1)**2*q, (q-1)**2
    assert (invertible//triangular, invertible//diagonal) == (26, 650)
    return panels(palette, "One extra zero changes the subgroup count",
                  "In the lower triangular matrix the lower left entry is free. Setting it to zero gives the smaller diagonal subgroup.",
                  (("Lower triangular", "Rows (a, 0) and (c, d)", f"14,400 matrices → index {invertible//triangular}"),
                   ("Diagonal", "Rows (a, 0) and (0, d)", f"576 matrices → index {invertible//diagonal}")),
                  "Over 25 elements, a and d are nonzero. The lower-left entry c can be anything.")


def projection(palette):
    entries = [3, 5, 7, 11]
    after = [keep*n for keep, n in zip([1, 1, 0, 0], entries, strict=True)]
    assert after == [3, 5, 0, 0] and sum(after) == 8
    return panels(palette, "A projection keeps two of four directions",
                  "A diagonal operator has entries 3, 5, 7 and 11. Projection keeps the first two, so the restricted trace is 8.",
                  (("Before the projection", "Diagonal entries: 3, 5, 7, 11", "Four directions"),
                   ("After the projection", "Diagonal entries: 3, 5, 0, 0", f"Restricted trace: {sum(after)}")),
                  "A trace adds diagonal entries. The two discarded directions contribute zero.")


def bounds(palette):
    background, ink, muted, grid, accent, orange, shade = palette
    threshold = Fraction(37-28, 6)
    assert threshold == Fraction(3, 2) and 37 - 6*2 == 25 < 28
    x_at = lambda r: 113 + 236*r
    y_at = lambda y: 280 - (y-22)*11
    elements = [
        label(40, 45, "When can the upper and lower bounds agree?", ink, 27, weight="700"),
        path([(x_at(0), y_at(37)), (x_at(threshold), y_at(28)), (x_at(0), y_at(28))], fill=shade, finish=" Z"),
        line(x_at(0), y_at(28), x_at(2.5), y_at(28), accent, 3),
        line(x_at(0), y_at(37), x_at(2.5), y_at(22), orange, 3),
        line(x_at(threshold), y_at(22), x_at(threshold), y_at(28), grid, properties='stroke-dasharray="6 4"'),
        label(487, 201, "lower bound = 28", accent, 18),
        label(133, 102, "upper bound = 37 − 6R", orange, 18),
        label(x_at(threshold), 313, "R = 1.5", ink, 18, "middle", "700"),
        label(114, 313, "R = 0", muted, 16, "middle"),
        label(695, 313, "R = 2.5", muted, 16, "middle"),
        label(42, 347, "The shaded triangle is where both bounds can hold in this example.", muted, 17),
    ]
    return svg("Compare the two bounds", "A falling upper bound crosses the horizontal lower bound at R equals one and a half.",
               830, 373, background, elements)


def pole(palette):
    background, ink, muted, grid, accent, _, _ = palette
    beta = Fraction(3, 5)
    assert 1/(Fraction(8, 5)-beta) == 1 and 1/(Fraction(7, 10)-beta) == 10
    x_at = lambda x: 152 + (float(x) - float(beta))*477
    y_at = lambda v: 279 - float(v)*17
    elements = [
        label(40, 44, "A weighted total grows without bound at a pole", ink, 26, weight="700"),
        line(x_at(beta), 92, x_at(beta), 279, grid, 2, 'stroke-dasharray="6 4"'),
        line(152, 279, 715, 279, muted),
        path([(x_at(s), y_at(1/(s-beta))) for s in (Fraction(k, 100) for k in range(70, 179))], accent, 3),
        label(x_at(beta), 313, "s = 0.6", ink, 17, "middle"),
        label(x_at(Fraction(8, 5)), 313, "s = 1.6", ink, 17, "middle"),
        label(218, 113, "total = 10 at s = 0.7", accent, 17),
        label(500, 240, "total = 1 at s = 1.6", accent, 17),
        label(40, 348, "Toy model: the total is 1/(s − 0.6) for real s greater than 0.6.", muted, 17),
    ]
    return svg("A toy integral with a pole", "The weighted total is 1 at 1.6 and rises as the input approaches 0.6 from the right.",
               830, 373, background, elements)


def verification(palette):
    return panels(palette, "Checking the statement and checking the proof",
                  "First compare the theorem that was proved with the agreed target, then check the formal deductions.",
                  (("1   Compare the statements", "Does the proved theorem match", "the vetted target?"),
                   ("2   Check the deductions", "Do the exported steps establish", "that theorem in Lean?")),
                  "A proof that 8 is even does not match a theorem about every multiple of 4.")


def two_place_coefficients():
    constant, first, second, both = (0, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)
    norm = multiply({constant: 3, first: 2}, {constant: 3, second: 5})
    multiplier = {constant: 1, first: 4, second: 2, both: 5}
    subtraction = multiply(multiplier, {constant: 3, first: -2})
    addition = multiply(multiplier, {constant: 3, first: 2})
    assert [norm[key] for key in (constant, first, second, both)] == [9, 6, 15, 10]
    assert [subtraction[key] for key in (constant, first, second, both)] == [3, 10, 6, 11]
    result = multiply(norm, subtraction)[both], multiply(norm, addition)[both]
    assert result == (315, 447) and tuple(n % 9 for n in result) == (0, 6)
    return result


def two_place_sign(palette):
    good, altered = two_place_coefficients()
    return panels(palette, "One sign changes a coefficient modulo 9",
                  "Only the subtraction gives a coefficient divisible by nine.",
                  (("Subtract at the first place", "Use 3 − 2 times the first variable", f"{good} leaves remainder {good%9}"),
                   ("Try addition instead", "Use 3 + 2 times the first variable", f"{altered} leaves remainder {altered%9}")),
                  "In both products, read the coefficient using each of the two variables once.")


def period_products():
    left, right, change = ((4, 6), (0, 4)), ((4, 1), (0, 4)), ((1, 2), (0, 1))
    first = matrix_product(change, left)
    second = matrix_product(left, right)
    remainder = tuple(tuple((625 if i == j else 0) - second[i][j] for j in range(2)) for i in range(2))
    assert first == ((4, 14), (0, 4)) and remainder == ((609, -28), (0, 609))
    assert all(entry % 7 == 0 for row in remainder for entry in row)
    return first, remainder


def period_matrices(palette):
    period_products()
    return panels(palette, "Two matrix products and the same divisor",
                  "The first matrix is congruent to 25 times identity modulo seven. The remainder in the second is divisible by seven.",
                  (("After the basis change", "Matrix rows (4, 14), (0, 4)", "Equals 25I modulo 7"),
                   ("After the second product", "Remainder (609, −28), (0, 609)", "Every entry divisible by 7")),
                  "The second panel subtracts the product from 625I before testing divisibility.")


FIGURES = {
    "chapter-02-weighted-count": bar_counts,
    "chapter-03-cutoffs": cutoffs,
    "chapter-04-subgroups": subgroups,
    "chapter-05-projection": projection,
    "chapter-06-period-matrices": period_matrices,
    "chapter-06-two-place-sign": two_place_sign,
    "chapter-07-bound-comparison": bounds,
    "chapter-08-pole": pole,
    "chapter-09-verification": verification,
}


def main():
    command = ArgumentParser(description=__doc__)
    command.add_argument("--output", type=Path, required=True)
    arguments = command.parse_args()
    arguments.output.mkdir(exist_ok=True, parents=True)
    for theme, palette in PALETTES.items():
        for name, build in FIGURES.items():
            (arguments.output / f"{name}-{theme}.svg").write_bytes(build(palette).encode("utf-8"))
    print("Chapter 2: nonzero at 3 and 5; weighted total 0.47349996.")
    print("Chapter 3: at input 20, near weight 0 and far weight 4/5.")
    print("Chapter 4: 374400 invertible matrices; subgroup indices 26 and 650.")
    print("Chapter 5: (3, 5, 7, 11) becomes (3, 5, 0, 0); trace 8.")
    print("Chapter 6: period matrices", period_products())
    good, altered = two_place_coefficients()
    print(f"Chapter 6: two-place coefficients {good} and {altered}; remainders {good%9} and {altered%9}.")
    print("Chapter 7: crossing at 3/2; upper bound at R=2 is 25, below 28.")
    print("Chapter 8: model integral is 10 at 7/10 and 1 at 8/5.")
    print("Nine chapter figures rebuilt in light and dark. All finite inputs match.")


if __name__ == "__main__":
    main()
