"""Exact examples and adverse controls for the forms chapter. No source or proof replay."""
from fractions import Fraction as Q
from math import gcd
import itertools as it
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")

def tr(A): return sum(row[i] for i,row in enumerate(A))
def transpose(A): return list(zip(*A))
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in transpose(B)] for row in A]
def square(A): return tr(mul(transpose(A),A))
def mean(M): return [[Q(sum(t[i][j] for t in M),len(M)) for j in range(len(M[0][0]))] for i in range(len(M[0]))]
def orbit(P): return [P[-j:]+P[:-j] for j in range(len(P))]
def examine(P):
    orbitP=orbit(P)
    av=mean([mul(A,transpose(A)) for A in orbitP])
    overlaps=[square(mul(transpose(P),A)) for A in orbitP]
    assert square(av)==Q(sum(overlaps),len(overlaps))
    return av,overlaps

P=[[1,0],[0,1],[0,0],[0,0]]
M,overlaps=examine(P)
assert overlaps==[2,1,0,1]
assert 4*overlaps[0]>4*(1+Q(9,20**4)) # no spread if only the identity is allowed
F=[[Q(int(i%2==j%2),2) for j in range(4)] for i in range(4)]
assert mul(F,F)==F and tr(F)==2 and tr(mul(F,M))==1
assert all(square(mul(F,A))==1 for A in orbit(P))
bad=[[1,1],[0,0]]
assert square(bad)==2 and examine(bad)[1]==[4,0]
J=[[Q(1,2),Q(-1,2)],[Q(-1,2),Q(1,2)]]
assert mul(J,J)==J and square(mul(bad,J))==0<1-Q(5*2,20**4)==Q(15999,16000)
assert Q(22,5)**2>19
for b in range(20,101):
    assert Q(22,5*b)+Q(19,2*b*b)+Q(1,b**6)<Q(1,4)
print('Exact average, tilted projection, two failed weakenings and 81 loss checks passed.')
for a,b,c,d in product(range(-2,3),repeat=4):
    V=[[a,b],[c,d]]
    assert square(mul(V,[[0,-1],[1,0]]))==square(V)
    # Orthogonal projection A retains the first row. B keeps the diagonal line.
    x,y=Q(a+c,2),Q(b+d,2)
    both=square([[a-x,b-y],[c,d]])
    first=c*c+d*d
    second=square([[a-x,b-y],[c-x,d-y]])
    assert both==first+(a-x)**2+(b-y)**2<=first+second
assert sum([20,0,0,0])==20 and 20>Q(20,4)
print('625 right-isometry and two-loss controls and one nonuniform average.')

# The telescoping polynomial identity in the cyclic group ring.
for h in range(1,65):
    coeff=[h-1-i for i in range(h)]
    assert [coeff[i]-coeff[i-1] for i in range(h)]==[h-1]+[-1]*(h-1)
    assert sum(coeff[i]-coeff[i-1] for i in range(h))==0
def v5(q):
    assert q!=0
    a,b=abs(q.numerator),q.denominator
    m=0
    while a%5==0: a//=5;m+=1
    while b%5==0: b//=5;m-=1
    return m
def good(q,k):
    return k!=0 and 0<=v5(k)<=1 and v5(q*k)>=0
assert good(Q(1,5),5) and not good(Q(1,5),0) and not good(Q(1,5),25)
assert v5(Q(1,5)**2)==-2
D,n,F,H,m=400,399,1,20,2
ratio=Q(4,3)*(2+Q(1,128))
assert ratio==Q(257,96)
delta=D*ratio
R=Q(n*(H+F)+2*delta-D*(H-3*F),m*n)
def raw(r): return n*(H-m*r+F)+2*delta-D*(H-3*F)
assert raw(R)==0 and R==Q(5581,1197) and m*R<10*F
assert raw(R+Q(1,10**6))<0
assert Q(400,399)*(4+2*ratio)==Q(11225,1197)<10
assert raw(-100)>=0 and m*(-100)<=10*F<abs(m*(-100))
print('64 cyclic identities. Local corrector, nonzero determinant and opposite-sign controls passed.')

# A finite sparse-set instance, separate from the large-x construction.
q0=18480
l=729
g=1+3*l*q0
q1=q0*3*l*2**24
T=[-pow(g,e,q1)%q1 for e in (1,2916)]
def primes(B):
    sieve=[True]*(B+1)
    for i in range(2,B+1):
        if sieve[i]:
            yield i
            for j in range(i*i,B+1,i): sieve[j]=False
def passes(p,T):
    q=q1
    while q%p==0: q//=p
    for a in T:
        ratios={sgn*b*pow(a,-1,q)%q for b in T for sgn in (-1,1)}
        hits=0
        val=1
        for i in range(1,l):
            val=(val*p)%q
            hits+=val in ratios
            if hits>1: return False
    return True
small=list(primes(11506))
assert len(small)==1388 and all(passes(p,T) for p in small)
for p,k,other in [(4861,108,1297),(1297,324,4861)]:
    fake=[-pow(p,i*k,q1)%q1 for i in range(3)]
    assert not passes(p,fake) and passes(other,fake)
assert 10*3840*2**5+3==1228803
for a,b in product(range(1,17),range(1,7)):
    y=1+Q(a,b)
    x=-(-y.numerator//y.denominator)
    def total(z):
        return sum((Q(1,n)-1/Q(z))*((n+1)%3) for n in range(1,int(z)+1))
    assert total(y)<=total(x) and (x-y)/y<=1/y
print('1388 sparse-prime checks, two incompatible choices rejected. 96 ceiling checks.')
print('These controls do not execute Lean or certify analytic hypotheses, reader understanding or novelty.')
