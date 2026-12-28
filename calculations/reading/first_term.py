"""Verify the first nonzero score and its delayed contribution by exhaustive division."""
from fractions import Fraction
from math import isqrt
if not __debug__:
    raise RuntimeError("Run without -O")

def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))

def prime_base(n):
    if n < 2:
        return None
    p = next((j for j in range(2, isqrt(n) + 1) if n % j == 0), n)
    while n % p == 0:
        n //= p
    return p if n == 1 else None

q, d, p = 18480, 9239, 258721
assert prime(p) and prime(d) and not prime(1) and not prime(166321)
assert prime(59) and prime(13) and prime(19)
assert 166321 == 59 * 2819 and 2819 % 59 and 203281 % (13 * 19) == 0
assert prime_base(8) == 2 and prime_base(12) is None
squares = {j*j % d for j in range(1, d)}
roots = [2145,4410,2119,3,1445,3811,1286,966,None,333,None,5,2804,None]
hits = []
for j in range(15):
    n = 1 + j*q
    assert n % d == 1 + 2*j
    if j and roots[j-1] is not None:
        assert roots[j-1]**2 % d == n % d
    if prime_base(n) and n % d not in squares:
        hits.append(n)
assert hits == [p] and 1 + 15*q > p+1
assert [pow(29,2**j,d) for j in range(13)] == [
    29,841,5117,363,2423,4164,6532,1322,1513,7136,6367,7196,7060]
assert [pow(29,j,d) for j in [1,3,11,523,4619]] == [29,5911,2245,9133,9238]
assert 29 not in squares and 3 in squares
assert Fraction(1,p)-Fraction(1,p)==0
assert Fraction(1,p)-Fraction(1,p+1)==Fraction(1,p*(p+1))
print("First nonzero score at",p,"and first positive integer-cutoff reading at",p+1)
