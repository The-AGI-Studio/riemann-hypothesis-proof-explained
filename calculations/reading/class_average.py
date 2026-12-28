"""Finite examples and exact exponent checks for the conditional class-average argument."""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")

def mul(a,b):
    return tuple(a[i] for i in b)

one, s, t = (0,1,2), (1,0,2), (0,2,1)
def coset(a):
    return {a, mul(a,s)}

assert coset(one)==coset(s)
assert coset(t)!=coset(mul(s,t))
assert mul(t,mul(s,t))==(2,1,0)
assert 1-Q(3,2)/2>0>1-Q(3,2)
assert sum([2+4,4+6,6+2])==2*(2+4+6)
assert max([2+4,4+6,6+2])==10
assert len([(x,y) for x,y in product(range(5),repeat=2) if x%5==0])==5
assert len([(x,y) for x,y in product(range(5),repeat=2) if (5*x)%5==0])==25
rows = 0
for k in range(1,9):
    for r,d,i,mu in product(range(k+1),range(1,6),range(1,6),[4,6,12]):
        D = d*i
        assert Q(i,D**k) <= Q(D**(mu+1),d**(k+1)*i**(r+mu))
        rows += 1
# Decreasing the exponent once more would fail at full rank and d=1.
assert Q(2,2**3)>Q(2**4,2**(3+4))
for n in [1,2,3,10,100001,999999]:
    k=512000*n**9
    assert 2+n**3*(2*n+3)<=8*n**9<=Q(k,64000)
    assert 60*n+Q(k+1,1000)<=Q(k,800)
    for l in [0,1,n**3]:
        assert Q(1,16)+Q(1,16000)+Q(l,200)-(l+2)-10 == -12+Q(1001,16000)-Q(199*l,200)
assert 60+Q(2001,1000)>Q(2000,800)
for z in [Q(1,10),Q(1,2),Q(2,3)]:
    total=sum(z**j for j in range(10))
    assert (1-z)*total==1-z**10
    assert (total<=2)==(z<=Q(1,2))
print(rows,"finite weight checks, wrong-class, missing-weight and exponent controls passed")
