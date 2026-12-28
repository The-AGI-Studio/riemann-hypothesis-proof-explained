"""Exact examples and adverse controls for the errors chapter. No source or proof replay."""
from fractions import Fraction as Q
from math import gcd
import itertools as it
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")

# The actual-corank lemma needs both bounds. Scaling by b^(18hf)
# adds the given exponent to the base-b exponent of the discriminant.
eligibility=0
for n,f in it.product(range(1,10),[1,2,5]):
    for h in range(n**3//18+1):
        for disc_exp in [0,n**3*f-18*h*f]:
            assert 0<=disc_exp and 18*h*f+disc_exp<=n**3*f
            assert disc_exp<=n**3*f and h+1<=n**3
            eligibility+=1
assert 1<=2<=3 and 2>1**3  # l<=k alone is insufficient
print('Rank and size eligibility checks:',eligibility)

# Sum before squaring. E.g. two terms 1 and 2 require two cross terms.
for w in it.product(range(4),repeat=4):
    assert sum(w)**2==sum(i*j for i,j in it.product(w,repeat=2))
assert sum(x*y for x,y in it.combinations_with_replacement([1,2],2))==7<9
assert Q(12**2,3**2)==16 and Q(12**2,3)!=16
assert 3**2+4**2<(3+4)**2 and (3-4)**2<3**2+4**2
def injection(blocks):
    seen=set()
    for a,d,s,terms in blocks:
        for x,y in it.product(terms,repeat=2):
            if (a,d,x,y) in seen: return False
            seen.add((a,d,x,y))
    return True
baseline=[(1,2,1,[1,2]),(1,2,2,[3,4]),(2,1,3,[3,4])]
assert injection(baseline)
assert not injection(baseline+[(1,2,3,[1,2])])
# Integer log base tau for three reduced budgets when b^m=tau^4.
assert 6-16==-10 and 7-5*4==-13 and 8-5*4==-12
assert 7+(19-6)*4==59 and 59-(-10)==69 # gain removed
for k in [1,2,3,7,100,2000,2001,2050,4096]:
    assert 4**k>=2*(k+1) and (2*(k+1))**2>=k+2
    if k>=2000: assert 2*k**3-23*(2*k)**2>=3*k
for tau in [4,8,16,32,100,1000]:
    for k in range(1,min(21,tau//2)):
        # Move the sole radical left, check positive right side, then square.
        assert 1-Q(1,4*tau**2)>0
        assert Q(k+1,tau**2)<=(1-Q(1,4*tau**2))**2 and k+2<=tau**2
print('256 ordered squares, tagged-pair injection, covolume, missing gain, three exponents and cutoff controls.')

# Noncommuting free group S3 and a proper region with fixed coordinate 0 of C2.
K=list(it.permutations(range(3)))
one=(0,1,2)
flip=(1,0,2)
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(3))
def conv(a,b):
    return {w:sum(a[t]*b[mul(inv(t),w)] for t in K) for w in K}
def act(c,F):
    return {s:sum(c[t]*F[mul(s,t)] for t in K) for s in K}
def energy(F):return sum(x*x for x in F.values())
c={t:Q(sum(i==j for i,j in enumerate(t))-1,3) for t in K}
assert conv(c,c)==c
assert all(c[mul(mul(t,v),inv(t))]==c[v] for t,v in it.product(K,repeat=2))
assert any(mul(t,v)!=mul(v,t) for t,v in it.product(K,repeat=2))
F={s:(s==one)-(s==flip) for s in K}
A=act(c,F)
assert all(F[mul(flip,s)]==-F[s] for s in K)
assert A[flip]==-A[one] and act(c,A)==A
assert (2*A[one]**2,energy(A),energy(F))==(Q(8,9),Q(4,3),2)
assert len(K)*A[one]**2>energy(F) # erroneous division by all allowed positions
bad={t:2*(t==one) for t in K}
assert energy(act(bad,F))==4*energy(F)
# Check a whole grid of sign-covariant tables.
reps=[s for s in K if s<mul(flip,s)]
assert len(reps)==3
for v in it.product(range(-2,3),repeat=3):
    f=dict(zip(reps,v))
    f.update({mul(flip,s):-f[s] for s in reps})
    af=act(c,f)
    assert af[flip]==-af[one] and 2*af[one]**2<=energy(af)<=energy(f)
    assert sum(af[s]*(f[s]-af[s]) for s in K)==0
# Failure without covariance even for the identity filter.
f={s:int(s==one) for s in K}
assert 2*f[one]**2>energy(f)
# A noncentral, nonorthogonal idempotent in the matrix example.
def oblique(a,b):return a+2*b,0
assert oblique(*oblique(0,1))==oblique(0,1)==(2,0)
assert 2**2>1**2
# Four-clock example.
v=[3,0,-3,0]
z=[Q(v[i]-v[(i+2)%4],2) for i in range(4)]
assert z==v and sum(t*t for t in z)==18 and z[0]**2==9>Q(18,4)
print('S3 energies 8/9, 4/3, 2. 125 covariant lists. Adverse cases for averaging, weights, symmetry and idempotence alone.')
print('This local test does not run Lean or certify the deeper arithmetic or learner comprehension.')
F,product=Q,it.product
checked = 0
for n in [1, 2, 3, 7, 19, 100001, 1000003]:
    for k in [1000*(2*n)**9, 1000*(2*n)**9 + 1]:
        for f in [k, k+1]:
            for l in sorted({0, 1, n**3-1, n**3}):
                e = 2000*n**6*(l+1)*f
                assert 2*e <= 8000*n**9*f <= F(k*f,64)
                assert F(2*e,1)/F(k*f,4) <= F(1,16)
                assert l+1+F(1,16)-(l+2) == -F(15,16)
                checked += 1
# These numerical tests concern the inequalities alone.
# n=1 is an equality case for this algebra, not an admissible datum.
assert 2*2000*2 == F(1000*2**9,64)
n = 100001
assert 2*2000*n**6*(n**3+1) > F(1000*2*n,64)
assert 2*2000*3 > F(1000*2**9,64)
assert (-10-F(15,16))/2 == -5-F(15,32)
for length in range(1,9):
    entries = [(d,x) for d in range(3) for x in range(length)]
    records = [(d,x,y) for (d,x),(j,y) in product(entries,repeat=2) if d==j]
    encoded = {((d,x),(d,y)) for d,x,y in records}
    assert len(encoded)==len(records)<=len(entries)**2
    assert len({(x,y) for _,x,y in records}) < len(records)
print(checked, "exponent checks and eight tagged-list checks passed")
