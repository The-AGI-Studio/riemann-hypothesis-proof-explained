"""Exact finite controls for the normalized single-kernel chapter."""

from fractions import Fraction
from math import factorial


def polynomial(x, y):
    return x**2 * y


def multiply(left, right):
    return tuple(
        tuple(sum(a * b for a, b in zip(row, column)) for column in zip(*right))
        for row in left
    )


def transpose(matrix):
    return tuple(zip(*matrix))


def check(label, result, expected):
    if result != expected:
        raise AssertionError(f"{label}: {result!r} != {expected!r}")


def run(verify=check):
    radius, dilation, degree = 2, 3, 3
    bound = polynomial(radius, radius)
    grown = polynomial(dilation * radius, dilation * radius)
    verify("homogeneous bound", grown, bound * dilation**degree)

    scale, datum_scalar = 3, 5
    unit_jet = factorial(2) * factorial(1) * polynomial(1, 1)
    scaled_jet = factorial(2) * factorial(1) * datum_scalar * polynomial(scale, scale)
    verify("normalized jet", scaled_jet, datum_scalar * scale**degree * unit_jet)
    verify("raw kernel", Fraction(scaled_jet, datum_scalar * scale**degree), unit_jet)
    verify("degree-zero normalization", datum_scalar * scale**0 * 2, 10)

    rotation = ((0, -1), (1, 0))
    coordinate = ((1, 2), (3, 4))
    target_inverse = transpose(rotation)
    acted = multiply(multiply(transpose(target_inverse), coordinate), transpose(rotation))
    verify("two-sided substitution", acted, ((4, -3), (-2, 1)))

    level, field_degree, entries = 9, 2, 1
    denominator = level ** (field_degree * entries)
    matrices = 3 ** (field_degree * entries)
    verify("matrix count and rational denominator", (matrices, denominator), (9, 81))
    verify("both factors in the complex bound", matrices * denominator, 729)
    verify("finite ideal containment", (5 * level) % 5, 0)

    negatives = (
        ("one degree short", grown, bound * dilation ** (degree - 1)),
        ("inverse in the normalized jet", scaled_jet, Fraction(datum_scalar * unit_jet, scale**degree)),
        ("missing target inverse", acted, multiply(multiply(transpose(rotation), coordinate), transpose(rotation))),
        ("missing rational denominator", matrices * denominator, matrices),
        ("only product containment before complex count", level % 5, 0),
    )
    for label, result, incorrect in negatives:
        try:
            verify(label, result, incorrect)
        except AssertionError:
            continue
        raise RuntimeError(f"planted defect passed: {label}")

    return grown, scaled_jet, matrices, denominator, len(negatives)


if __name__ == "__main__":
    growth, jet, residue_count, multiplier, rejected = run()
    try:
        run(lambda *_: None)
    except RuntimeError as error:
        assert str(error) == "planted defect passed: one degree short"
    else:
        raise RuntimeError("the disabled detector passed")
    print(
        f"growth={growth}; jet={jet}; matrices={residue_count}; "
        f"denominator={multiplier}; {rejected} changes rejected; bypass detected"
    )
