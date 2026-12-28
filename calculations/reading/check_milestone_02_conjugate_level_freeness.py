"""Check finite illustrations of the freeness argument, including planted premise failures."""

import argparse
from fractions import Fraction
from itertools import product


GAUSSIAN_FACTORS = ((3, 8), (9, 4))


def places_above(prime):
    return {
        (prime, i, root_two)
        for i in range(prime)
        if i * i % prime == prime - 1
        for root_two in range(prime)
        if root_two * root_two % prime == 2
    }


def conjugate(place):
    prime, i, root_two = place
    return prime, -i % prime, root_two


def restrict_norm_factors(prime):
    places = places_above(prime)
    chosen = {
        place for place in places
        if (3 + 8 * place[1]) * (9 + 4 * place[1]) % prime == 0
    }
    return places, chosen, {conjugate(place) for place in chosen}


def test_level(rank, field_degree, places):
    if len(places) != len(set(places)):
        return False
    norm_product = 1
    for prime, *_coordinates in places:
        norm_product *= prime
    return (2 * rank) ** field_degree < norm_product


def scalar_divisible_at_prime(places, valuations):
    return all(valuations[place] >= 1 for place in places)


def preserves_form(matrix, gram):
    size = len(matrix)
    return all(
        sum(matrix[a][i].conjugate() * gram[a][b] * matrix[b][j]
            for a, b in product(range(size), repeat=2)) == gram[i][j]
        for i, j in product(range(size), repeat=2)
    )


def gl_order(prime, rank):
    result = 1
    for column in range(rank):
        result *= prime**rank - prime**column
    return result


def make_cases():
    p0, p1 = (real**2 + imag**2 for real, imag in GAUSSIAN_FACTORS)
    places0, chosen0, paired0 = restrict_norm_factors(p0)
    places1, chosen1, paired1 = restrict_norm_factors(p1)
    c0 = sorted(chosen0)
    b0 = sorted(paired0)
    c1 = sorted(chosen1)
    b1 = sorted(paired1)
    val_pi = {place: int(place in chosen0) for place in places0}
    val_p0 = dict.fromkeys(places0, 1)
    gram = ((0, 1), (1, 0))
    identity = ((1, 0), (0, 1))
    unipotent = ((1, (p0 * p1) * 1j), (0, 1))
    unitary_gram = ((1, 0), (0, 1))
    stabilizer_order = 3
    double_order = 16
    common_multiple = gl_order(2, 2) * gl_order(3, 2)
    fake_place = (64, 0, 1)
    fake_pair = (64, 0, -1)
    return [
        ("Gaussian norms", (p0, p1) == (73, 97), (p0, p1) == (73, 73)),
        ("p0 chosen orientation", c0 == [(73, 27, 32), (73, 27, 41)], c0 == b0),
        ("p1 chosen orientation", c1 == [(97, 22, 14), (97, 22, 83)], c1 == b1),
        ("p0 two disjoint halves", not chosen0 & paired0 and chosen0 | paired0 == places0,
         chosen0 | chosen0 == places0),
        ("p1 two disjoint halves", not chosen1 & paired1 and chosen1 | paired1 == places1,
         chosen1 | chosen1 == places1),
        ("one nonzero valuation per conjugate pair",
         all(val_pi[w] + val_pi[conjugate(w)] == 1 for w in places0),
         all(val_pi[w] + val_pi[w] == 1 for w in places0)),
        ("rational prime uses both halves", scalar_divisible_at_prime(places0, val_p0),
         scalar_divisible_at_prime(places0, val_pi)),
        ("p0 chosen half strict norm", test_level(4, 4, c0), test_level(4, 4, c0[:1])),
        ("p0 conjugate half strict norm", test_level(4, 4, b0), test_level(4, 4, b0[:1])),
        ("p1 chosen half strict norm", test_level(4, 4, c1), test_level(4, 4, c1[:1])),
        ("p1 conjugate half strict norm", test_level(4, 4, b1), test_level(4, 4, b1[:1])),
        ("distinctness", test_level(4, 4, c0), test_level(4, 4, c0[:1] * 2)),
        ("strict threshold", test_level(4, 4, c0), test_level(4, 4, [fake_place, fake_pair])),
        ("test uses its own prime", all(w[0] == p0 for w in c0), all(w[0] == p0 for w in c1)),
        ("full field degree", (2 * 4)**4 == 4096, (2 * 4)**2 == 4096),
        ("one-prime rank ceiling", 4 <= 4, 5 <= 4),
        ("simultaneous meeting includes conjugates",
         len(list(product(chosen0, (False, True)))) == 4, len(chosen0) == 4),
        ("positive definite restriction", preserves_form(identity, unitary_gram)
         and preserves_form(unipotent, gram), preserves_form(unipotent, unitary_gram)),
        ("integral-level divisor clears the denominator",
         Fraction(common_multiple, stabilizer_order).denominator == 1,
         Fraction(1, stabilizer_order).denominator == 1),
        ("both weighted class sums clear",
         Fraction(common_multiple**2, double_order**2).denominator == 1,
         Fraction(common_multiple, double_order**2).denominator == 1),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    arguments = parser.parse_args()
    cases = make_cases()

    def accepted(condition):
        return arguments.disable_detector or condition

    failures = []
    for label, clean, weakened in cases:
        if not accepted(clean):
            failures.append(f"{label}: clean case rejected")
        if accepted(weakened):
            failures.append(f"{label}: weakened case accepted")
    print(f"{len(cases)} paired controls, {len(failures)} failures")
    for failure in failures:
        print(failure)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
