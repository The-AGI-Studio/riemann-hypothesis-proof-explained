"""Exact examples and adverse controls for the separation chapter. No source or proof replay."""
from fractions import Fraction as Q
from math import gcd
import itertools as it
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")

W=((1,0),(0,1)); K=((0,1),(1,0))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
assert [dot(x,y) for x,y in zip(W,K)]==[0,0]
assert Q(sum(dot(x,K[0]) for x in W),2)==Q(1,2)
for B in range(2,102):
    assert (4*B+1)*Q(2,B**19)==Q(8*B+2,B**19)<1
assert Q(8+2,1**19)>1
for u,v in product(range(-10,11),repeat=2):
    a,b=Q(2*u-v,3),Q(2*v-u,3)
    assert (2*a+b,a+2*b)==(u,v)
def projection(a,b):return (a,0)
assert projection(0,1)==projection(0,0)
print('Two-angle failure, 100 contractions, 441 adjoint examples and projection failure')
for q in (1,18480):
    assert sum(gcd(i,q)==1 for i in range(q))==(1 if q==1 else 3840)
    for d in (13,17,19,23):
        assert gcd(q,d)==1
        residues={(1+k*q)%d for k in range(d)}
        squares={k*k%d for k in range(1,d)}
        assert len(residues)==d and len(squares)==(d-1)//2
        assert sum(0 if t in squares else 2 for t in residues if t)==d-1
assert {x*x%7 for x in range(1,7)}=={1,2,4}
for k in range(1,42):
    v=1+Q(1,k)
    for h in (1,3840):
        assert 1/(h*(v-1))-v/(h*(v-1))==-Q(1,h)
        assert 1/(h*(v-1))-1/(h*(v-1))!=-Q(1,h)
for k in range(3,22):
    scores={j:((j+3)*k)%11 for j in range(1,k+1)}
    direct=sum(v*(Q(1,n)-Q(1,k)) for n,v in scores.items())
    strips=sum(sum(scores[n] for n in range(1,j+1))*(Q(1,j)-Q(1,j+1)) for j in range(1,k))
    assert direct==strips
assert 3*(Q(1,2)-Q(1,6))+5*(Q(1,4)-Q(1,6))==3*(Q(1,2)-Q(1,4))+8*(Q(1,4)-Q(1,6))==Q(17,12)
assert Q(1,120)*2880/12==2 and Q(1,120)*2879/12<2
print('8 class splits, 82 centring and 19 area checks, exact 17/12 and exponent controls')
