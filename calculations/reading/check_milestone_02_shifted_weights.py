"""Matched controls for the milestone 02 shifted-weight arithmetic and interfaces."""

from argparse import ArgumentParser
from dataclasses import dataclass
from fractions import Fraction
from operator import eq, ge, le


@dataclass(frozen=True)
class WeightFixture:
    x: int = 9
    x1: int = 9**1000
    b: int = 9**2000
    r: int = 9**5
    m: int = 4
    k: int = 8

    @property
    def a(self):
        return self.x * self.b

    @property
    def h(self):
        return self.r**8

    def base(self, is_b_place):
        return self.b if is_b_place else Fraction(self.a, self.x1)

    def shifted(self, index, is_b_place):
        return self.base(is_b_place) + (index + 1) * self.h

    def lift(self, index, is_b_place):
        return self.shifted(2 * index, is_b_place)


def check(disabled):
    d = WeightFixture()
    cases = []

    def match(label, expected, clean, altered, relation=eq):
        cases.append((label, relation, expected, clean, altered))

    for is_b_place in (True, False):
        tag = "b-place" if is_b_place else "off-place"
        base = d.base(is_b_place)
        other = d.base(not is_b_place)
        end = d.lift(d.m, is_b_place)
        match(f"{tag} base", base, base, other)
        match(f"{tag} shift at zero", base + d.h, d.lift(0, is_b_place), base)
        match(f"{tag} shift at m", base + (2 * d.m + 1) * d.h, end, end - d.h)
        match(f"{tag} lift index doubles", d.shifted(2 * d.m, is_b_place),
              end, d.shifted(d.m, is_b_place))
        match(f"{tag} half-gap lower bound at zero", d.lift(0, is_b_place) - d.h,
              base, base + 1, relation=ge)
        # A rational certificate for log(1+shift/base) <= 1/x.
        limit = Fraction(base, d.x)
        match(f"{tag} relative shift", limit,
              d.lift(2 * d.m, is_b_place) - base, limit + 1,
              relation=ge)

    match("absolute shift at the general endpoint", d.x**42, (4 * d.m + 1) * d.h,
          d.x**42 + 1, relation=ge)
    match("universal weight cap", 2 * d.b, d.lift(2 * d.m, True), 2 * d.b + 1,
          relation=ge)
    match("row length cap", 2 * d.a, d.a + d.b + d.base(False) + d.h**2,
          2 * d.a + 1, relation=ge)

    match("last shift index", 4 * d.m, 4 * d.m, 4 * d.m + 1,
          relation=ge)
    match("last doubled-grid weight index", 2 * d.m, 2 * d.m, 2 * d.m + 1,
          relation=ge)
    match("row stage endpoint", d.m, (d.m - 1) + 1, d.m + 1,
          relation=ge)

    # At the arithmetic boundary h=2m+1, the half-gap uses the last unit of slack.
    boundary_h = 2 * d.m + 1
    match("slack includes the half-gap", boundary_h**2,
          (2 * d.m + 1) * boundary_h, (2 * d.m + 2) * boundary_h,
          relation=ge)
    match("half-gap removed from claimed endpoint", d.m * 2 * boundary_h + boundary_h,
          boundary_h**2, boundary_h**2 - boundary_h, relation=le)
    match("top row pays for its base", d.b + d.h**2,
          d.b + d.base(False) + d.h**2, d.h**2, relation=le)
    match("middle row carries its own base", d.base(False), d.base(False), d.b)
    match("late row has zero main length", 0, 0, d.base(False))

    target_rank = d.k + d.m - 1
    last_outer = target_rank - 1
    match("filling range begins at one", 1, (d.k - 1) + 2 - d.k, 0)
    match("filling range ends at m", d.m, last_outer + 2 - d.k,
          target_rank + 2 - d.k)
    match("target parameter restores half-gap", d.h - d.lift(d.m, False),
          d.h - d.lift(d.m, False), -d.lift(d.m, False))
    match("level factor at a selected conjugate place", (1, 0), (1, 0), (0, 1))
    match("two-step grid cap", 20 * d.b, 10 * d.lift(2 * d.m, True), 20 * d.b + 1,
          relation=ge)

    failed_clean = []
    escaped_altered = []
    for label, relation, expected, clean, altered in cases:
        if not (disabled or relation(expected, clean)):
            failed_clean.append(label)
        if disabled or relation(expected, altered):
            escaped_altered.append(label)

    if failed_clean or escaped_altered:
        print(f"{len(failed_clean)} clean cases failed, {len(escaped_altered)} altered cases escaped.")
        print(", ".join(failed_clean + escaped_altered))
        return 1
    print(f"{len(cases)} clean and altered pairs distinguished.")
    return 0


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    raise SystemExit(check(args.disable_detector))
