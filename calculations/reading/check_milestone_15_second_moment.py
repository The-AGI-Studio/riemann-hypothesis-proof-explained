"""Exact finite controls for the milestone 15 joins."""
from fractions import Fraction as Q
from itertools import product
import argparse


def checks():
    volume, covolume = 5, 3
    raw_block = (6, 9)
    pairing = tuple(volume * coordinate for coordinate in raw_block)
    normalized = tuple(Q(coordinate, volume * covolume) for coordinate in pairing)
    operator = (normalized[0], -normalized[1])
    full_square = sum(coordinate**2 for coordinate in operator)
    link_square = 3**2 + 3**2
    yield "full block", (operator, full_square), ((2, -3), Q(13)), (
        (operator, link_square),
        (operator, Q(link_square, covolume**2)),
        (operator, sum(Q(coordinate, covolume) ** 2 for coordinate in pairing)),
        (normalized, full_square),
    )

    repetitions = [Q(1, 16)] * 3
    yield "identity defect", sum(repetitions) / len(repetitions), Q(1, 16), (
        sum(repetitions),
    )

    q0, q1 = (1, 0, 0), (0, 1, 0)
    joint = sum((1 - left * right) ** 2 for left, right in zip(q0, q1))
    split = sum((1 - left) ** 2 + (left * (1 - right)) ** 2
                for left, right in zip(q0, q1))
    separate = sum((1 - left) ** 2 + (1 - right) ** 2
                   for left, right in zip(q0, q1))
    yield "orthogonal bad-type split", (joint, split), (3, 3), ((joint, separate),)

    chosen_sides = ((0, "chosen"), (1, "conjugate"))
    meeting_norm = 11 ** len(set(chosen_sides))
    chosen_only = 11 ** sum(side == "chosen" for _, side in chosen_sides)
    ceiling = Q(20)
    scalar, link, error = ceiling / 4, ceiling / 8, ceiling / 8
    terminal_upper = scalar + 2 * (link + error)
    yield "terminal", (meeting_norm, terminal_upper), (121, Q(15)), (
        (chosen_only, terminal_upper),
    )

    x, budget = Q(1, 10), Q(10)
    open_raw = covolume**2 * (1 + x) * budget
    link = open_raw / covolume**2
    link_root, error_root = Q(33, 10), Q(1, 10)
    assert link_root**2 <= link
    assert error_root**2 <= (x / 2) ** 2 * budget
    full = (link_root + error_root) ** 2
    full_bound = (1 + 4 * x) * budget
    yield "open link to full", (open_raw, link, link < full <= full_bound), (99, 11, True), (
        (open_raw, link, link < full <= link),
    )

    q = 5
    conjugate_vector = (0, 1)
    gram_vector = conjugate_vector[::-1]
    inverse_diagonal = (1, pow(2, -1, q))
    dual_image = tuple(scale * component % q
                       for scale, component in zip(inverse_diagonal, gram_vector))
    correct_image = dual_image[::-1]
    direct_image = tuple(scale * component % q
                         for scale, component in zip((1, 2), conjugate_vector))
    yield "non-open stabilizer", correct_image, conjugate_vector, (direct_image,)

    h, count, main = 4, 1, Q(8)
    fixer = (1 + 4*x) * (main / h**count) / (1 - x)
    empty = Q(12)
    maximum = max(empty, h**count * fixer)
    yield "weighted maximum", (fixer, maximum), (Q(28, 9), Q(112, 9)), (
        (fixer, max(empty, fixer)),
    )

    degree, mass = Q(1), Q(1, 2)
    group = list(product((0, 1), repeat=2))
    dimension = 2
    translated = sum(sum((-1)**bit * (-1)**bit for bit in element) for element in group)
    count_bound = len(group) * degree * mass
    yield "dimension and mass", (count_bound, dimension * translated), (2, 16), (
        (len(group) * degree, len(group) * degree * translated),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bypass", action="store_true", help="Disable the detector for a control")
    args = parser.parse_args()

    def accepts(candidate, expected):
        return args.bypass or candidate == expected

    clean_count = 0
    plant_count = 0
    for name, clean, expected, plants in checks():
        if not accepts(clean, expected):
            raise SystemExit(f"Clean case rejected: {name}")
        clean_count += 1
        for plant in plants:
            if accepts(plant, expected):
                raise SystemExit(f"Planted defect accepted: {name}")
            plant_count += 1
    print(f"{clean_count} clean controls passed; {plant_count} planted defects rejected.")


if __name__ == "__main__":
    main()
