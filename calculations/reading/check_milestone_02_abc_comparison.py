"""Exact finite controls for the Step 22 interfaces.

These examples use rational quantities and small abstract families. They
do not evaluate the automorphic constructions or execute Lean.
"""

from fractions import Fraction as Q
from math import prod


def comparison_holds(d, n, main, loss, index, remainder, *, index_weight=2):
    short_bound = main - remainder + loss
    return d * (main - 3 * loss) <= n * short_bound + index_weight * d * index


def main():
    # Independent target coordinate vectors with actual translate witnesses.
    # Only the listed images of short sources carry the A(a) certificate.
    short_images = {"g0": {(1, 0)}, "g1": {(0, 1)}}
    chosen = [("g0", (1, 0)), ("g1", (0, 1))]

    def has_witnesses(family):
        return all(vector in short_images[translate] for translate, vector in family)

    assert has_witnesses(chosen)
    assert not has_witnesses([chosen[0], ("g1", (1, 1))])

    # Diagonal squared norms at each conjugate. A squared norm of three at
    # the second conjugate makes a one-conjugate check falsely accept.
    norms = [(Q(1), Q(2)), (Q(2), Q(3, 2))]
    weakened_norms = [(Q(1), Q(2)), (Q(2), Q(3))]
    cap = Q(2)

    def all_conjugates_fit(values):
        return all(max(row) <= cap and prod(row) <= cap ** len(row) for row in values)

    assert all_conjugates_fit(norms)
    assert all_conjugates_fit(weakened_norms[:1])
    assert not all_conjugates_fit(weakened_norms)

    # The same full-source translates lose one complementary direction
    # apiece in this coordinate-union example. Count the images after
    # restricting, and detect an omitted loss from a second translate.
    full_images = [{0, 1, 2}, {2, 3, 4}]
    ramified_images = [{0, 1}, {2, 3}]
    loss = len(set.union(*full_images)) - len(set.union(*ramified_images))
    assert loss <= len(full_images) * 1
    full_images = [{0, 1, 2}, {3, 4, 5}]
    ramified_images = [{0, 1}, {3, 4}]
    loss = len(set.union(*full_images)) - len(set.union(*ramified_images))
    assert loss == len(full_images) * 1
    assert not loss <= 1

    # Two disjoint local index blocks attain 2E per source dimension.
    # Taking a maximum or counting only the coefficients of one block fails.
    source_dim, error_unit = 2, 3
    one_allowance = source_dim * (2 * error_unit)
    prime = 3
    combined_det = prod((prime ** one_allowance,) * 2)
    assert combined_det == prime ** (2 * one_allowance)
    assert combined_det > prime ** one_allowance

    # At the boundary the two index copies are needed, and a larger positive
    # signed remainder fails. A negative remainder satisfies a case whose
    # absolute value would fail, so replacing R by |R| changes the result.
    exact_boundary = Q(41, 3)
    assert comparison_holds(100, 96, 20, 2, 3, exact_boundary)
    assert not comparison_holds(100, 96, 20, 2, 3, exact_boundary, index_weight=1)
    assert not comparison_holds(100, 96, 20, 2, 3, 14)
    assert comparison_holds(100, 96, 20, 2, 3, -20)
    assert not comparison_holds(100, 96, 20, 2, 3, 20)

    # Enlarging the multiplier requires H+F >= 0. The division at n=d/2
    # requires a factor of two, and without a positive target it can be 0/0.
    assert 9 * (20 + 2) <= 10 * (20 + 2)
    assert 9 * (-20 + 2) > 10 * (-20 + 2)
    d, n, per_dimension = 100, 50, 14
    assert Q(d * per_dimension, n) == 2 * per_dimension
    assert Q(d * per_dimension, n - 1) > 2 * per_dimension
    assert (0 < n <= d and d <= 2 * n)
    assert not (0 < 0 <= 0 and 0 <= 2 * 0)

    # Bound log(1+2b^2) by 3L. The resulting polynomial absorbs both
    # index copies and the final division at L=128, but fails at L=127.
    def scale_fits(log_b):
        return 8 * log_b ** 4 + 40 * (3 * log_b) * log_b ** 3 <= log_b ** 5

    assert scale_fits(128)
    assert not scale_fits(127)
    print("Step 22 controls passed: witnesses, conjugates, codimension, index blocks, "
          "signed comparison, dimension and scale.")


if __name__ == "__main__":
    main()
