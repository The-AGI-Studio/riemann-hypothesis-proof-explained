"""Count finite linear and flag stabilisers by exact enumeration."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from itertools import product


def multiplication_f5():
    return [[a * b % 5 for b in range(5)] for a in range(5)]


def multiplication_f25():
    """Return multiplication in F5[t]/(t^2 - 2)."""
    if 2 in {a * a % 5 for a in range(5)}:
        raise AssertionError("The quadratic must be irreducible")

    def multiply(x, y):
        a, b = x % 5, x // 5
        c, d = y % 5, y // 5
        return (a * c + 2 * b * d) % 5 + 5 * ((a * d + b * c) % 5)

    return [[multiply(a, b) for b in range(25)] for a in range(25)]


def count_rank_two(label, multiply):
    q = len(multiply)
    elements = range(q)

    def invertible(matrix):
        a, b, c, d = matrix
        return multiply[a][d] != multiply[b][c]

    def preserves_second_axis(matrix):
        return matrix[1] == 0

    def preserves_both_coordinate_axes(matrix):
        return matrix[1] == matrix[2] == 0

    total = line_stabiliser = two_line_stabiliser = 0
    for matrix in product(elements, repeat=4):
        if invertible(matrix):
            total += 1
            line_stabiliser += preserves_second_axis(matrix)
            two_line_stabiliser += preserves_both_coordinate_axes(matrix)

    expected_total = (q**2 - 1) * (q**2 - q)
    expected_line_stabiliser = q * (q - 1) ** 2
    expected_two_line_stabiliser = (q - 1) ** 2
    assert (total, line_stabiliser, two_line_stabiliser) == (
        expected_total,
        expected_line_stabiliser,
        expected_two_line_stabiliser,
    )

    line_index, line_remainder = divmod(total, line_stabiliser)
    two_line_index, two_line_remainder = divmod(total, two_line_stabiliser)
    line_count, count_remainder = divmod(q**2 - 1, q - 1)
    assert line_remainder == two_line_remainder == count_remainder == 0
    assert line_index == line_count
    assert two_line_index == q * line_count

    lower_witness = (1, 0, 1, 1)
    upper_control = (1, 1, 0, 1)
    assert invertible(lower_witness) and invertible(upper_control)
    assert preserves_second_axis(lower_witness)
    assert not preserves_both_coordinate_axes(lower_witness)
    assert not preserves_second_axis(upper_control)

    print(f"{label}: checked {q**4} rank-two matrices")
    print(f"  GL2={total}  line_stabiliser={line_stabiliser}  two_line_stabiliser={two_line_stabiliser}")
    print(f"  line_index={line_index}  two_line_index={two_line_index}  projective_lines={line_count}")
    print("  lower witness (1,0;1,1) retained; upper control (1,1;0,1) excluded")


def determinant_3x3_f5(matrix):
    a, b, c, d, e, f, g, h, i = matrix
    return (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % 5


def count_rank_three_f5():
    total = line_stabiliser = full_flag_stabiliser = 0
    for matrix in product(range(5), repeat=9):
        if determinant_3x3_f5(matrix) == 0:
            continue
        total += 1
        line_stabiliser += matrix[3] == matrix[6] == 0
        full_flag_stabiliser += matrix[3] == matrix[6] == matrix[7] == 0

    expected_total = (5**3 - 1) * (5**3 - 5) * (5**3 - 5**2)
    expected_line_stabiliser = expected_total // 31
    expected_full_flag_stabiliser = 5**3 * (5 - 1) ** 3
    assert (total, line_stabiliser, full_flag_stabiliser) == (
        expected_total,
        expected_line_stabiliser,
        expected_full_flag_stabiliser,
    )

    line_index, line_remainder = divmod(total, line_stabiliser)
    flag_index, flag_remainder = divmod(total, full_flag_stabiliser)
    quotient_flag_count, quotient_remainder = divmod(flag_index, line_index)
    assert line_remainder == flag_remainder == quotient_remainder == 0
    assert (line_index, flag_index, quotient_flag_count) == (31, 186, 6)
    assert line_index * quotient_flag_count == flag_index

    print("F5 rank three: checked 1953125 matrices")
    print(f"  GL3={total}  line_stabiliser={line_stabiliser}  full_flag_stabiliser={full_flag_stabiliser}")
    print(f"  line_index={line_index}  full_flag_index={flag_index}")
    print(f"  relation: {line_index} * {quotient_flag_count} = {flag_index}")


def main():
    count_rank_two("F5 (illustration)", multiplication_f5())
    count_rank_two("F25 (admissible residue-field size)", multiplication_f25())
    count_rank_three_f5()


if __name__ == "__main__":
    main()
