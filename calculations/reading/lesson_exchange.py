"""Exact examples and adverse controls for the exchange chapter. No source or proof replay."""
from fractions import Fraction as Q
from math import gcd
import itertools as it
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")

# Ring test with a nontrivial unit character, extended by zero, and an invariant function.
def chi(x):
    return (0,1,0,-1)[x%4]
def F(x):
    return gcd(x,4)
cases=[0,0]
for a,b,c,d in product(range(4),repeat=4):
    det=(a*d-b*c)%4
    if not det%2: continue
    x1,x2=(-c*pow(det,-1,4))%4,(a*pow(det,-1,4))%4
    assert (x2*det-a)%4==0
    left=chi(x2)*F(pow(x2,-1,4)*x1) if x2%2 else 0
    assert left==chi(det)*chi(a)*F(c)
    cases[x2%2]+=1
assert cases==[32,64]
print('GL2 mod 4 nonunit/unit branches:',cases)
def row(M,k,j,w):
    r=k+M-1
    t=5*r
    z=(7*M+k)//2
    e=j+(t+k-1)//2
    u=j+(t-11*M-1)//2
    s=(3*M+2*z+3*M)//2-M
    assert e-u==s and z<=w-u and z<=t and u>=0
    assert w-e>=0 and w-e+s==w-u
    return r,t,z,e,u,s,w-e,w-u
assert row(2,200,2,1210)==(201,1005,107,604,493,111,606,717)
nrows=0
for M in (10000,16384,32768):
    for k in (100*M,100*M+2,104*M):
        for j in (1,M//2,M):
            row(M,k,j,k+5*(k+M-1)+1)
            nrows+=1
assert not any(all(test[i] for test in ((1,0),(0,1))) for i in (0,1))
assert all(any(test) for test in ((1,0),(0,1)))
print('Weight checks including model:',nrows+1)
# Test the rational bounds underlying the logarithm step without floating point.
def plus(u): return max(u,0)
def chord(a,x,b,n):
    p=Q(b-x,b-a)
    s=1-p
    assert p*a+s*b==x
    assert (p*a*a+s*b*b-x*x)==(x-a)*(b-x)
    assert (x-a)*(b-x)*4<=(b-a)**2
    return p*plus(Q(a,n)-1)+s*plus(Q(b,n)-1)-plus(Q(x,n)-1)
checks=0
for a in range(1,7):
    for b in range(a+1,a+6):
        for i in range(17):
            x=a+Q(i,16)*(b-a)
            for n in range(1,b+2):
                assert chord(a,x,b,n)>=0
                checks+=1
assert -chord(1,2,3,2)<0
assert -Q(1,8)+Q(1,4*3840)<-Q(1,3840)
assert Q(225,369)*256+Q(144,369)*625==400
for m in range(4,1005):
    a,b=m**4,(m+1)**4
    assert b-a<6*m**3 and b<=16*a
    assert (b-a)**2<36*m**6
assert 2**4-1**4>=6*1**3
assert Q(1,5)-Q(1,11)>Q(1,5)-Q(5,54)
print('Positive-part rational checks:',checks,'fourth-power gaps:',1001)
print('Detected signed-weight failure, small-index gap failure and quantifier reversal.')
