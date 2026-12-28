# Choosing the field, places and levels

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The lift comparison uses one field and one set of infinite places for each sufficiently
large integer prime-sum cutoff $`x`$. The weights require a second cutoff $`x_1`$.
The principal level depends on the weights' scale $`b`$, and the last prime $`N`$ depends
on the weights and the principal level. We construct these data in that order of
dependence. The result is the existence statement of Liu's Theorem 8.14, with the
field estimates needed later made explicit. [Liu, §§8.1–8.6][liu8] · [Formal existence][assembly]

## Statement

Fix a positive multiple $`q_0`$ of $`18480`$, a prime $`d\equiv q_0/2-1\bmod q_0`$,
and $`0<\varepsilon<1/100`$. Write $`P=(q_0,d)`$, $`K=\mathbb Q(\sqrt{-d})`$.
There is a threshold depending only on $`P,\varepsilon`$ such that for every integer
$`x`$ above it the following choices exist.

- Let $`m`$ be the least power of $`2`$ at least $`\sqrt x`$, and $`r`$ the least power
  of $`3`$ at least $`x^5`$. Put $`2^s=m^{22}`$, $`k=r+1-m`$, $`t=5r`$, and
  $`\Delta=2r^8`$. For $`s\ge1`$, let $`l_0`$ be the least power of $`3`$ strictly
  above $`27s`$. Put $`D_s=3l_0\,2^s`$, $`q_1=q_0D_s`$, $`q_2=(q_0d)^{s+6}`$ and
  $`E=K(\zeta)`$, where $`\zeta`$ is a primitive $`q_1`$-th root. Write $`\Phi`$
  for the infinite places of $`E`$, $`f=\#\Phi`$ and $`\mathrm{rd}_E`$ for its
  root discriminant $`|\operatorname{disc}(E)|^{1/[E:\mathbb Q]}`$.
- Take $`W=x^{\varepsilon/6}`$, $`x_1=\lfloor e^W\rfloor`$, and $`b`$ the least positive
  multiple of $`q_1x_1`$ strictly above $`e^{W^6}`$. Then
  $`W-1\le\log x_1\le W`$ and $`W^6<\log b\le W^6+1`$. If $`C_0`$ is the fixed
  constant defined below and $`L=\log b`$, the five required comparisons are


```math
10^{12}C_0\le\log L,\quad 100\log L\le\log x,\quad
  10^6\log x\le\log x_1,\quad 10^6\log x_1\le L,\quad
  6\log\log x_1\le\log L.
```

- There is one subset $`T\subset\Phi`$ in the class $`-1\bmod q_0`$ with
  $`D_s\le\#T\,L`$. For every prime $`\ell\le kt`$ and all integers
  $`0<i<j<l_0`$, there is no triple $`\sigma,\tau,\rho\in T`$ for which
  $`\tau/\sigma=\pm\ell^i`$ and $`\rho/\sigma=\pm\ell^j`$ modulo the part of $`q_1`$
  prime to $`\ell`$. The two signs are independent and the places may repeat.
  With $`a=xb`$, set $`\kappa(\tau)=b`$ on $`T`$ and $`a/x_1`$ elsewhere.
  The derived rank and weight at index $`j`$ are $`n_j=k+j(t+1)`$ and
  $`\kappa_j(\tau)=\kappa(\tau)+(j+\tfrac12)\Delta`$.
- There are distinct primes $`p_0,p_1\in[b^{10},b^{11}]`$, each $`1\bmod q_2^2`$,
  and $`\alpha\in\mathcal O_K`$ with $`\alpha\bar\alpha=M=p_0p_1`$.
  Write $`\pi_M=\bar\alpha`$. With $`\bar\kappa`$ the geometric mean of
  $`\kappa(\tau)`$ over $`\Phi`$, put


```math
U_N=m\log\bar\kappa+(m-1)\log\frac{M\mathrm{rd}_E}{2\pi}-\frac{15}{2}L .
```

  There is a prime $`N\equiv1\bmod q_2^2`$ with
  $`U_N\le\log N\le U_N+\sqrt L`$ and $`\pi_N\in\mathcal O_E`$ with
  $`\pi_N\bar\pi_N=N`$.
- The absolute different of $`E`$ has a purely imaginary generator $`\delta_E`$.
  With the ordinary complex absolute value at each infinite place $`v`$,
  $`x^{10}\le|\delta_E|_v\le x^{12}`$. The same interval contains
  $`\mathrm{rd}_E`$, and the ideal class number $`h_E`$ satisfies $`\log h_E\le x^{30}`$.

| Condition or input | Where it enters | What its loss would leave to prove |
| --- | --- | --- |
| $`18480\mid q_0`$, $`q_0>0`$, with $`d`$ prime in the stated class | Quadratic discriminant, the coprime cyclotomic compositum, and the $`2`$- and $`3`$-parts of the sparsity argument | The quadratic conductor and the unit orders used here need new justification. |
| Fixed $`\varepsilon`$ with $`0<100\varepsilon<1`$ | $`W`$ eventually exceeds any fixed power of $`\log x`$, and $`100\varepsilon<1`$ absorbs the rounding slack in $`100\log L\le\log x`$ | The two growth requirements need a new choice of scales. |
| One rank-one vacuum constant for every $`s`$ | The size requirement $`10^{12}C_0\le\log L`$ is imposed before $`x`$ and hence before $`s`$ | A constant depending arbitrarily on $`s`$ gives no eventual inequality. |
| $`2l_0(kt+1)<2^s`$, with both parts of $`q_1`$ retained | The bound excludes coincident exponents at odd $`\ell`$, and the $`3`$-part handles $`\ell=2`$ | Repeated places can make both relations hold. |
| Siegel–Walfisz uniform in $`1<q\le W^A`$, with the strict boundary checked | Both the class-group selection and the later window for $`N`$ use the same threshold | A prime theorem available only modulus by modulus gives no such threshold. |
| $`p_0\ne p_1`$ and the full $`q_2^2`$ congruence | The norm has valuation one above each principal prime, and the residue groups have the prescribed large character order | A repeated prime can divide both conjugate factors. A weaker congruence may give splitting alone. |
| Product integral basis, the monogenic different and transitivity | The derivative used at each place generates the absolute different after the phase and quadratic factor | An estimate on the discriminant alone controls only a geometric mean. |
| Minkowski and the ideal count for the varying field $`E`$ | Gives the class-number input to the regular-twist bound | The fixed class number $`h_K`$ used to choose $`p_0,p_1`$ gives no bound on $`h_E`$. |

The formal record is called $`\mathrm{Data}(P)`$. Its $`\mathrm{IsLargeScale}`$
predicate collects the uniform inequalities used in the construction.
$`\mathrm{IsAdmissibleData}`$ specifies the least choices and the actual set, prime
and norm witnesses. At eventual $`x`$, completion takes any such tuple and gives
a $`\mathrm{Data}(P)`$ with $`\mathrm{HasFields}`$ matching those witnesses. The
integer $`x,x_1,b`$ and their real logarithms are carried between these statements
using $`e^{\log x}=x`$, $`e^{\log x_1}=x_1`$, $`e^L=b`$. [Data record][data] ·
[Candidate and scale predicates][candidate] · [Completion][complete]

## Fixed inputs, then the integer cutoff

The parameter class gives $`d\equiv7\bmod8`$, $`d\ge9239`$, and $`\gcd(d,q_0)=1`$.
Indeed $`q_0/2`$ is divisible by $`8`$, and modulo each prime dividing $`q_0`$
the residue $`q_0/2-1`$ is $`-1`$. Also $`d^2\equiv1\bmod q_0`$, since $`d-1`$ is
even and $`q_0\mid 2(d+1)`$. The integers of $`K`$ are generated over $`\mathbb Z`$
by $`(1+\sqrt{-d})/2`$, with discriminant $`-d`$. Its quadratic character is
$`\chi_K(j)=(j/d)`$ by quadratic reciprocity, including the supplementary law at
$`2`$. The quadratic Gauss sum realizes $`K`$ inside $`\mathbb Q(\zeta_d)`$.
These classical quadratic-field facts are applied to the odd prime $`d\equiv3\bmod4`$.
[Field parameters][params] · [Liu, Lemma 8.2 and Proposition 8.3][liu29]

We use one specialized theorem here. For the fixed $`P`$ there is a constant
$`V(P)`$ so that for every $`s`$ there is a nonzero scalar $`c_s`$ for the standard
rank-one vacuum on $`E_s`$. At each finite input, $`c_s`$ times the vacuum value
has $`p`$-adic absolute value at most $`1`$ for every rational prime $`p`$ and every
coefficient identification at $`p`$. Its absolute value after every automorphism
of $`\mathbb C`$ fixing $`K`$ is at most $`\exp(V(P)q_1(s)^2)`$. The constant $`V(P)`$
precedes $`s`$ and the scalar $`c_s`$ follows it. Liu's Proposition 13.12 proves this for
the rank-one standard space using the uniform CM torsion bound and the theta-product
expansion. The formal theorem states the same quantifiers and the two bounds on
$`\mathrm{finVec}`$ explicitly. These hypotheses are the fixed curve and period of
the parameter pair and the rank-one space from this tower. We cite that input at
this point, where uniformity is needed. [Liu, Proposition 13.12][liu64] · [Formal vacuum bound][vacuum]

Let $`C_0`$ be $`V(P)+2d+6+q_0`$, plus the absolute value of the fixed
Chowla–Selberg constant $`\gamma-\operatorname{Re}(L'(1,\chi_K)/L(1,\chi_K))`$ and the sum of
$`|\log|\Phi_{q_0}'(\xi)||`$ over the primitive $`q_0`$-th roots $`\xi`$.
Here $`\Phi_j(X)`$ with a subscript denotes the cyclotomic polynomial.
The sum is finite because its roots are distinct. The constant depends only on $`P`$.
The scale and different estimates below respectively use the whole $`C_0`$ and
its derivative-sum summand. [Definition of the fixed constant][data] · [Liu, Remark 8.8][liu31]

Choose a positive integer $`n`$ with $`99q_0d<n\varepsilon/6`$. Fix $`A=n+7`$
and the prime-window threshold for that $`A`$, proved below, before taking $`x`$.
For $`y=\log x`$ and $`W=x^{\varepsilon/6}`$, take $`x`$ large enough that

```math
\begin{gathered}
 100(6\log W+1)\le y,\qquad 10^{12}C_0\le\log W,\qquad
 2\cdot10^6 y\le W,\qquad 2h_K+2\le W,\\
 n+1\le W,\qquad 99q_0d\,y\le n\log W,\qquad
 (5184y)^n\le W,\qquad 7776yn2^n\le W .
\end{gathered}
```

Here $`h_K=\#\mathrm{Cl}(K)`$ is fixed and finite by Minkowski's theorem, cited
below. The first inequality follows once $`y\ge100/(1-100\varepsilon)`$.
The second follows from $`\log W=\varepsilon y/6`$, which also gives the
sixth by the choice of $`n`$. In the other inequalities $`W`$ grows faster than
any fixed multiple of $`y^n`$, $`y`$, or $`1`$. We also take $`W`$ above the
preselected window threshold. Any further lower bounds below use only these fixed
parameters and elementary eventual estimates. [Large scales][large]

## Ranks, the tower and its infinite places

Minimality gives $`\sqrt x\le m\le2\sqrt x`$ and $`x^5\le r\le3x^5`$.
For large $`x`$, $`m`$ is even, $`k=r+1-m`$ is positive and even with
$`r/2\le k\le r`$, and $`r,t`$ are odd. From
$`x^{11}\le2^s=m^{22}\le 2^{22}x^{11}`$ we get $`s\le32y`$ eventually.
The definition of $`l_0`$ gives $`27s<l_0\le81s\le2592y`$.
The integers $`q_1,q_0`$ have the same prime divisors since $`D_s`$ is
a product of powers of $`2,3`$. To see $`q_1d\mid q_2`$, at $`2`$ the
extra exponent of $`q_1d`$ over $`q_0d`$ is $`s`$. At $`3`$ it is
$`5+\lfloor\log_3 s\rfloor\le s+5`$. At every other prime it is zero.
The extra $`s+5`$ copies of $`q_0d`$ in $`q_2`$ suffice. In particular,
$`\gcd(q_1,d)=1`$. For large $`y`$,

```math
\log(q_2^2)=2(s+6)\log(q_0d)\le 99q_0d\,y\le n\log W .
```

Thus $`q_2^2\le W^n`$. The same rank estimates give
$`x^{11}\le D_s\le x^{11.5}`$ and $`q_1d\le x^{12}`$ eventually. Dividing the
upper estimates by $`x^{11}`$ leaves a fixed multiple of $`y`$
to be at most a positive power of $`x`$. [Conductors][conductor] · [Formal assembly][assembly]

The coprime cyclotomic fields of conductors $`q_1,d`$ have compositum of
conductor $`q_1d`$ and degree $`\varphi(q_1)\varphi(d)`$, by the Chinese
remainder theorem. Consequently the $`q_1`$-th cyclotomic polynomial remains
irreducible over $`K`$, and $`\mathrm{Gal}(E/K)`$ is the group
$`(\mathbb Z/q_1)^\times`$ via the action on $`\zeta`$. The field is CM because
it is abelian over $`\mathbb Q`$, complex conjugation is central and nontrivial,
and its fixed field is totally real. Each conjugate pair of embeddings has a
unique member over the fixed complex embedding of $`K`$. Relative to the chosen
embedding of $`E`$ this identifies $`\Phi`$ with $`(\mathbb Z/q_1)^\times`$.
Reduction to $`(\mathbb Z/q_0)^\times`$ is onto, and

```math
f=\varphi(q_1)=D_s\varphi(q_0),\qquad
 \#\Phi_a=D_s,\quad \Phi_a=\{\tau:\tau\equiv1\bmod q_0\}.
```

Every class modulo $`q_0`$ has $`D_s`$ places. In particular
$`x^{11}\le 2^s\le f\le q_1\le x^{12}`$.

Every root of unity in $`E`$ has order dividing $`q_1`$. To see this, if one
has order $`j`$, the roots of orders $`j`$ and $`q_1d`$ together generate a cyclic
group of order $`\operatorname{lcm}(j,q_1d)`$ inside $`\mathbb Q(\zeta_{q_1d})`$.
Any strict multiple of the even integer $`q_1d`$ has strictly larger totient.
Therefore $`j\mid q_1d`$. If $`d\mid j`$, the root and $`\zeta`$ generate a root
of order $`q_1d`$ in $`E`$, giving degree at least $`(d-1)\varphi(q_1)>2\varphi(q_1)`$.
So $`j\mid q_1`$. [Liu, Proposition 8.3][liu29] · [Places and their classes][places] · [Roots of unity][roots]

## The different at each place and the class number

The discriminants of $`K`$ and $`\mathbb Q(\zeta)`$ are coprime because they
have prime divisors in $`\{d\}`$ and among the divisors of $`q_1`$, respectively. Since the degrees
multiply, the product integral basis theorem gives
$`\mathcal O_E=\mathcal O_K[\zeta]`$. The cyclotomic discriminant formula also
gives

```math
\mathrm{rd}_E=\sqrt d\,q_1\prod_{p\mid q_1}p^{-1/(p-1)}\le q_1d.
```

Indeed, with product bases the trace matrix is a tensor product, so root
discriminants multiply. The basis theorem is Milne's Lemma 6.5. Apply the
prime-power cyclotomic calculation of his Proposition 6.2 and Remark 6.6, or
the usual cyclotomic discriminant formula, to the primes of $`q_1`$.
[Milne, Chapter 6][milne6] · [Liu, Proposition 8.3][liu29]

The inverse different consists of the elements whose trace pairing with every
integer of the field is integral. Its reciprocal fractional ideal is the different.
The monogenic different formula makes
$`\Phi_{q_1}'(\zeta)`$ a generator of $`\mathfrak D_{E/K}`$. Applied in the
quadratic field, the same formula gives $`\sqrt{-d}`$ as a generator of
$`\mathfrak D_{K/\mathbb Q}`$, since $`2\cdot(1+\sqrt{-d})/2-1=\sqrt{-d}`$.
Transitivity of the different multiplies the two ideals in $`E`$.
[Liu, §10.1][liu41] · [Relative and absolute different][relative-different]

We can choose the generator to be purely imaginary. For every primitive root
$`\zeta^{2e+1}\ne\zeta`$ in the product for $`\Phi_{q_1}'(\zeta)`$, multiply
its factor $`\zeta-\zeta^{2e+1}`$ by $`i\zeta^{-(e+1)}`$, where $`i^2=-1`$ in
$`E`$. The result $`i(\zeta^{-e}-\zeta^e)`$ is fixed by conjugation.
The product $`u`$ of these phase factors is a root of unity and $`u\bar u=1`$.
Thus $`\delta_E=u\Phi_{q_1}'(\zeta)\sqrt{-d}`$ is a purely imaginary generator.
The source's chosen phase may differ from this product. Its identity
$`u\bar u=1`$ gives the same absolute value at every place. [Liu, §10.1][liu41] · [Phase and transitivity in the source][phase]

Taking a complex representative of any infinite place $`v`$, write
$`\xi_v=v(\zeta)^{D_s}`$, a primitive $`q_0`$-th root. Because $`q_1=q_0D_s`$
and both integers have the same prime divisors, $`\Phi_{q_1}(X)=\Phi_{q_0}(X^{D_s})`$.
In fact, if $`z^{D_s}`$ is a primitive $`q_0`$-th root, the order of $`z`$ has at each
$`p\mid q_0`$ valuation $`v_p(q_0)+v_p(D_s)`$, and has no other prime factor.
The converse holds as well, and the two monic polynomials have the same degree.
Differentiate and use $`|v(\zeta)|=1`$ to obtain

```math
|\delta_E|_v=D_s\sqrt d\,|\Phi_{q_0}'(\xi_v)|,\qquad
 \big|\log|\delta_E|_v-\log(D_s\sqrt d)\big|\le C_0 .
```

For large $`x`$, $`C_0`$ and $`C_0+\tfrac12\log d`$ are at most $`y/2`$.
The lower log bound is at least $`11y-C_0\ge10y`$, and the upper is at most
$`11.5y+C_0+\tfrac12\log d\le12y`$. This proves the interval at **every** place.
Since $`|N_{E/\mathbb Q}(\delta_E)|=|\operatorname{disc}(E)|`$, the product over
the $`f`$ conjugate pairs satisfies
$`\prod_v|\delta_E|_v=\mathrm{rd}_E^f`$. Averaging the logarithms gives the
root-discriminant interval and
$`\big|\log|\delta_E|_v-\log\mathrm{rd}_E\big|\le2C_0`$. [Pointwise formula and bounds][different] · [Liu, Proposition 10.2 and Remark 10.3][liu41]

For the separate class-number estimate put $`u_E=[E:\mathbb Q]=2f`$ and
$`J_E=2^{u_E}|\operatorname{disc}(E)|`$. Minkowski's ideal-norm bound gives an
integral ideal $`I`$ in every ideal class with $`1\le j=\mathrm N I\le J_E`$.
Indeed its usual factor $`(4/\pi)^f u_E!/u_E^{u_E}`$ times the square root
of the absolute discriminant is at most $`J_E`$. This theorem applies to any
number field and also proves finiteness for the earlier fixed $`K`$.

There are at most $`j^{u_E}`$ integral ideals of norm $`j`$.
The quotient by such an ideal has $`j`$ elements, so $`j\mathcal O_E\subset I`$.
Choose $`\alpha_I\in I`$ with exact $`I`$-valuation at each prime dividing
$`(j)`$ by prescribing a nonzero residue in
$`I/\mathfrak p I`$, which is a one-dimensional residue-field space since
$`I`$ is invertible. Lift all residues in $`I`$ by the Chinese remainder
theorem. Then $`(j,\alpha_I)=I`$, by comparing prime-ideal valuations
at primes dividing $`(j)`$ and at all others. For $`j=1`$ the only ideal is
$`\mathcal O_E`$. Each ideal for $`j>1`$ is consequently specified by one
of the $`j^{u_E}`$ residue classes of $`\alpha_I\bmod j\mathcal O_E`$.
The count may give several descriptions of the same ideal, so it is an upper
bound. Summing over $`j\le J_E`$ gives $`h_E\le J_E^{u_E+1}`$, hence

```math
\log h_E\le (u_E+1)u_E(\log2+\log\mathrm{rd}_E)
 \le 6x^{24}(\log2+12\log x)\le x^{30}
```

eventually, using $`u_E\le2x^{12}`$ and $`u_E+1\le3x^{12}`$.
[Milne, Theorem 4.3][minkowski] · [Ideal count][classcount] · [Class-number bound in the data][classsize]

## One set of places for all the small primes

Put $`B=kt`$ and $`\Lambda=2l_0`$. We have $`W\le 2^s\le W^n`$, since
$`W\le x\le 2^s`$ and $`2^s\le q_2^2`$. Also $`\Lambda^n\le W`$ and
$`3l_0 n 2^n\le W`$ by the large-scale inequalities. Since $`B+1\le46x^{10}`$,

```math
2l_0(B+1)\le238464\,yx^{10}< x^{11}\le2^s
```

for large $`x`$. Choose $`H=2^z`$ with $`H^n\le2^s/W<2^nH^n`$, so $`H\le W`$
and $`(\Lambda H)^n\le2^s`$. These choices use no prime $`\ell`$.

Among the $`H^n`$ integer vectors with $`n`$ coordinates in $`[0,H-1]`$,
one squared length contains at least $`H^n/(nH^2)`$ of them. Encode that
one set of vectors as integers with their coordinates as base-$`\Lambda H`$
digits, and call the set of integers $`S\subset[0,2^s)`$. For positive
integers $`a_1,a_2`$ with $`a_1+a_2\le\Lambda`$, consider a relation

```math
(a_1+a_2)e_2\equiv a_1e_1+a_2e_3\bmod 2^s
 \quad(e_1,e_2,e_3\in S).
```

Each weighted digit is at most $`\Lambda(H-1)`$, below the base. Both
weighted integers are in $`[0,2^s)`$, so the digits agree. If $`v_1,v_2,v_3`$
are the encoded vectors, this makes $`v_2`$ their indicated weighted mean.
The equality of their squared lengths forces $`v_1=v_3`$, since the
difference between the weighted mean of the two squared lengths and the
squared length of their weighted mean is
$`a_1a_2\|v_1-v_3\|^2/(a_1+a_2)^2`$. Then $`v_2=v_1`$ as well.
The same sphere works for every allowed weight pair. [Weighted construction][weighted]

Write $`q_0=2^\nu u_0`$ with $`u_0`$ odd and $`\nu\ge4`$, and take
$`g=1+3l_0q_0`$. Its order modulo $`2^{s+\nu}`$ is $`2^s`$, because
$`v_2(g-1)=\nu`$ and each doubling of the exponent adds $`1`$ to the
valuation by factoring a difference of squares. Raising to an odd power
preserves that valuation, as the geometric sum is odd. Set
$`T=\{-g^e\bmod q_1:e\in S\}`$. Reduction modulo $`2^{s+\nu}`$ separates
these classes, and each is $`-1\bmod 3l_0q_0`$. The count is

```math
D_s=3l_0\,2^s
 < \frac{H^n}{nH^2}(3l_0 n2^n)\,W H^2
 \le\#T\,W^6 .
```

For the last inequality, $`3l_0 n2^n\le W^3`$ and $`H\le W`$ suffice.

Now take any prime $`\ell\le B`$ and suppose the two signed relations of
the statement hold. For $`\ell=2`$ the remaining modulus contains $`3l_0`$.
Ratios in $`T`$ are $`1`$ there, so squaring the first relation gives
$`4^i=1\bmod 3l_0`$. The order of $`4`$ modulo $`3^h`$ is $`3^{h-1}`$.
Cubing adds one to $`v_3(4^j-1)`$ because $`X^2+X+1\equiv3\bmod9`$
for $`X\equiv1\bmod3`$, and a power prime to $`3`$ adds zero. The resulting
order $`l_0`$ contradicts $`0<i<l_0`$.

For odd $`\ell`$ the remaining modulus contains $`2^{s+\nu}`$. Write the
three places as $`-g^{e_1},-g^{e_2},-g^{e_3}`$. Square, then raise the
first equation to $`j`$ and the second to $`i`$, and use the order of
$`g`$ to obtain

```math
2j e_2\equiv 2(j-i)e_1+2i e_3\bmod 2^s .
```

The two weights are positive and sum to $`2j\le\Lambda`$. Hence all three
exponents coincide. In particular $`\ell^{2i}\equiv1\bmod 2^{s+\nu}`$.
Factoring $`\ell^2-1`$, then using the doubling identity starting with
$`\ell^2\equiv1\bmod8`$, gives

```math
v_2(\ell^{2i}-1)=\max\{v_2(\ell-1),v_2(\ell+1)\}+v_2(2i).
```

Thus $`2^s\le(\ell+1)2i<2l_0(B+1)<2^s`$, impossible. This last step
excludes triples of repeated places as well as any triple of distinct
ones. The choices give the order $`\exists T\,\forall\ell\le B`$.
[Formal sparsity and count][sparse] · [Liu, Proposition 8.6][liu30]

**Finite control.** Take $`q_0=18480`$, $`s=24`$, $`l_0=729`$ and $`B=11506`$.
For $`n=H=2`$ the squared length $`1`$ yields exponents $`1,2916`$, since
the base is $`2916`$ and $`2916^2<2^{24}`$. Fix $`T=\{-g,-g^{2916}\}`$.
For each of the 1,388 primes at most $`B`$, remove its power from $`q_1`$.
For each base place in $`T`$, form its two ratios and count the exponents
$`1\le i<729`$ for which either sign gives a ratio. The check finds no base
place with two distinct hits. Conversely, in the restricted pair of candidate
sets

```math
T_{4861}=\{-1,-4861^{108},-4861^{216}\},\quad
 T_{1297}=\{-1,-1297^{324},-1297^{648}\}\pmod{q_1},
```

each set fails for its subscript prime and passes for the other prime.
Independent choices for the two primes therefore give no joint choice from
these candidates. As a modulus control, replace $`q_1`$ by $`q_0 2^{24}`$
and use $`\{-1\}`$. The odd modulus is then $`1155`$ and $`2^{60}`$ and
$`2^{120}`$ are both $`1`$ there. With the defining $`q_1`$, that singleton
passes at $`2`$.

## Rounding the weights' scale

With $`x_1=\lfloor e^W\rfloor`$, the floor lies between $`e^W/2`$ and $`e^W`$
once $`e^W\ge2`$, and $`\log2<1`$ gives $`W-1\le\log x_1\le W`$.
Put $`Q_b=q_1x_1`$. The least multiple strictly above $`e^{W^6}`$ is

```math
b=Q_b\big(\lfloor e^{W^6}/Q_b\rfloor+1\big).
```

It satisfies $`0<b-e^{W^6}\le Q_b`$, also when the threshold is already a
multiple. As $`\log q_1+\log x_1\le12y+W\le W^6`$ eventually, $`Q_b\le e^{W^6}`$
and $`W^6<L\le W^6+\log2<W^6+1`$.

Now $`\log L\ge6\log W`$, so the fixed-constant bound holds, and
$`100\log L\le100(6\log W+1)\le y`$. The floor bound gives
$`\log x_1\ge10^6y`$ eventually. Since $`W^5\ge10^6`$ eventually,
$`10^6\log x_1\le10^6 W\le W^6<L`$. Finally,
$`(\log x_1)^6\le W^6<L`$. The same last comparison with the count of $`T`$
gives $`D_s\le\#T\,L`$. The off-set weight is a positive integer since
$`x_1\mid b`$. It is at most $`b`$ since $`x\le x_1`$. The lift weights
are integers because $`\Delta`$ is even. This finishes the inputs to the
principal-prime choices. [Rounding][rounding] · [Derived weights and ranks][weights]

## The prime window, including its upper modulus boundary

For a fixed integer $`A\ge1`$ and all sufficiently large real $`W`$, every
integer $`1<q\le W^A`$ and real $`W\le U\le W^A`$ admit a prime
$`p\equiv1\bmod q`$ with $`U\le\log p<U+W`$. Use the weighted
Siegel–Walfisz theorem in Kai's display (1.1) with exponent $`A+1`$.
Set $`X=e^U,\ X'=e^{U+W}`$. At both arguments the modulus satisfies the
strict hypothesis since

```math
q\le W^A\le U^A<U^{A+1}\le(\log X')^{A+1}
```

for $`W>1`$ and $`\log X=U`$. This exponent change includes
$`q=W^A`$ and $`U=W`$. The residue $`1`$ is a unit for every $`q`$.
For fixed $`A+1`$ the exponential error in the theorem is bounded by a
constant times $`X/(\log X)^{2A}`$ for all sufficiently large $`X`$,
uniformly in this range of moduli, and likewise at $`X'`$.
Subtracting the two sums over $`p<X'`$ and $`p<X`$ gives a lower bound

```math
X'\left(\frac{1-e^{-W}}{W^A}-\frac{2C_A}{W^{2A}}\right)
 \quad\text{for}\quad
 \sum_{\substack{X\le p<X'\\p\equiv1\bmod q}}\log p .
```

Here $`\varphi(q)\le q\le W^A`$ and $`U\ge W`$. Choose the threshold so
that $`W>1`$ and $`W^A>4C_A`$, and so that both arguments are in the
theorem's range. The lower bound is positive. This is an eventual
existence argument with a uniform threshold in $`q,U`$. The formal proof
uses the direct fixed-base window theorem for powers of $`q_0d`$, given
in Liu's Theorem 8.11 by Newman's method. For the present deduction both
give the window for $`q=q_2^2`$. The Siegel–Walfisz citation provides
the weighted uniform estimate used in the displayed subtraction.
[Kai, §1, display (1.1)][kai] · [Liu, Theorem 8.11][liu32] · [Formal prime window][window]

## The principal primes and the last level

Every window used below has $`q=q_2^2\le W^n`$ and
$`W\le U\le24mL\le W^{n+7}`$. For the upper bound, $`m\le2^s\le W^n`$
and $`24(W^6+1)\le W^7`$ eventually. For the principal primes we can use
$`h_K+1`$ different left endpoints $`10L+2jW`$, $`0\le j\le h_K`$.
As $`L\ge W^2\ge(2h_K+2)W`$, the disjoint windows lie in $`[10L,11L]`$.
For large $`x`$, $`m\ge2`$, so their left endpoints are below $`24mL`$.
Choose one prime from each. They are distinct and split in $`K`$, because each
is $`1\bmod q_2^2`$ and $`K\subset\mathbb Q(\zeta_d)`$ with $`d\mid q_2^2`$.

Choose one of the two prime ideals $`I_j\subset\mathcal O_K`$ above each
of these primes. There are only $`h_K`$ classes, so for some distinct indices
$`i,j`$ the ideals $`I_i,I_j`$ have the same class. The product
$`I_i\bar I_j`$ is then principal, since $`I_j\bar I_j`$ is principal.
An integral generator $`\alpha`$ satisfies $`\alpha\bar\alpha=p_0p_1`$ because
the ideal norm is the product of the two rational primes and the field
norm of a nonzero element of $`K`$ is positive. The argument supplies
the product as an element norm. [Liu, Lemma 8.12][liu32] · [Formal pair selection][pair]

The chosen weights give $`0\le\log\bar\kappa\le L`$, and
$`1\le\mathrm{rd}_E\le q_1d\le b`$ eventually since $`W^6\ge12y`$.
As $`2\pi\le b`$, the bounds on $`M`$ now give

```math
19L\le\log(M\mathrm{rd}_E/(2\pi))\le23L.
```

Thus $`U_N\ge (19(m-1)-15/2)L\ge mL`$ when $`m\ge2`$ and
$`U_N\le mL+23(m-1)L-(15/2)L\le24mL`$. The left end is at least $`W`$.
Use the window at $`U_N`$. Since $`W\le\sqrt L`$, the prime $`N`$ falls
in the required range. In particular $`mL\le\log N\le30mL`$, so $`N\ge b^{101}`$
once $`m\ge101`$.
It is $`1\bmod4`$ because $`4\mid q_2`$. Fermat's two-square theorem gives
$`N=A_0^2+A_1^2`$ with $`A_0,A_1\in\mathbb Z`$. As $`i\in E`$ and
$`\bar i=-i`$, $`\pi_N=A_0+iA_1`$ has the required norm product.
The rational prime is in the class $`1\bmod4`$, which is the hypothesis of
the two-square theorem. Its representation builds the required element of $`E`$.
[Fermat's two-square theorem, Theorem 2.8][two-square] ·
[Liu, Lemma 8.13][liu32] · [Formal level choice][level-choice]

This completes the construction. The dependencies are $`m,r`$ before the
tower and $`B`$, and those before $`T`$. Independently $`W`$ determines $`x_1`$,
and $`q_1,x_1`$ determine $`b`$. Then $`T,x,x_1,b`$ determine the weights and
$`b`$ gives the principal-prime interval. The weights, $`M`$ and
$`\mathrm{rd}_E`$ are available when the window for $`N`$ is formed.
The same threshold works at every step. No uniqueness of $`T,p_0,p_1,N`$
is asserted. [Liu, Theorem 8.14][liu33] · [Formal assembly and completion][assembly]

## How the chosen primes split

All three primes split completely in $`E`$ because they are $`1\bmod q_1d`$
and so the cyclotomic field of conductor $`q_1d`$ has trivial Frobenius
there. This splitting theorem applies at primes prime to the conductor,
as the congruence ensures. In $`E`$ each place above such a prime $`p`$
has residue field $`\mathbb F_p`$ and ramification index one. Its conjugate
is distinct and cannot be its image under $`\mathrm{Gal}(E/K)`$, since
otherwise composing the two automorphisms would give a nontrivial element
of the trivial decomposition group.

For an integral $`\beta`$ with $`\beta\bar\beta=pC`$ and $`p\nmid C`$, the
two nonnegative normalized valuations satisfy
$`v_{\mathfrak p}(\beta)+v_{\bar{\mathfrak p}}(\beta)=1`$.
Above each $`p_i`$ take $`\beta=\pi_M`$ and $`C=p_{1-i}`$, and above $`N`$
take $`\beta=\pi_N`$ and $`C=1`$. Thus exactly one place in each conjugate
pair divides the indicated element, with valuation one. The places
dividing $`\pi_M`$ are the chosen places. A base place above $`p_i`$, together
with the fixed embedding used to identify $`\Phi`$, labels them by
$`\Phi`$. Act by the corresponding element of $`\mathrm{Gal}(E/K)`$ and take
the member of the resulting pair which divides $`\pi_M`$. The congruence
also gives $`q_2^2\mid p_i-1`$, so the cyclic residue group admits a character
of order $`q_2^2`$. Its $`q_2`$-th power has order $`q_2`$ and is trivial
on the roots of unity of order dividing $`q_1`$, since $`q_1\mid q_2`$.
[Milne, cyclotomic splitting in Chapter 6][milne6] · [Liu, §§10.2 and 10.4][liu42] · [Formal splitting and labelling][split]

One further consequence used at exceptional primes is the following.
If an odd prime $`p\nmid q_1`$ satisfies $`p\not\equiv\pm1\bmod m`$, write
$`m=2^e`$. For the order $`o`$ of $`-p`$ modulo $`q_1`$,
$`2^{s+1}\mid(-p)^o-1`$. If $`o`$ is odd the valuation on the right is
$`v_2(p+1)\le e-1`$. If $`o`$ is even it is
$`\max\{v_2(p-1),v_2(p+1)\}+v_2(o)\le e-1+v_2(o)`$.
The odd case is impossible, and the even case gives $`v_2(o)\ge e`$
since $`s=22e`$. Therefore $`m\mid o`$. [Liu, Lemma 19.6(a)][liu-exception] · [Formal order lemma][marked]

## The two cutoffs in the prime remainder

The $`x`$ fixed above is the integer cutoff where the argument seeks a
one-sided power estimate. The much larger $`x_1`$ is the argument of a
separate, two-sided logarithmic estimate. To see both roles in the same
calculation, write $`R_q(Y)`$ for the weighted prime remainder of Liu's
Definition 4.1. The later lift comparison supplies the signed identity and
bound

```math
\begin{aligned}
 R_{q_0}(x)
   &=\frac{\mathrm{totalRemainder}}{a\#T}
     +R_{q_0}(x_1)-\frac{\#\Phi_a}{\#T}R_1(x_1),\\
 R_{q_0}(x)
   &\le \frac{\varphi(q_0)L^6}{m}
     +|R_{q_0}(x_1)|+L|R_1(x_1)|.
 \end{aligned}
```

The inequality uses that later main estimate, $`\#\Phi_a/\#T\le L`$ and
$`f=\varphi(q_0)\#\Phi_a`$. The analytic input, Liu's Theorem 6.6,
gives $`|R_q(Y)|\le(\log Y)^{-J}`$ for each fixed $`q`$ coprime to the
odd prime $`d`$, each fixed positive integer $`J`$ and all sufficiently large
real $`Y`$. Its two applications here have $`q=q_0,1`$ and $`Y=x_1`$.
Choose $`J\ge24/\varepsilon`$. The rounding bound gives
$`\log x_1\ge x^{\varepsilon/12}`$ eventually, so both absolute errors
are at most $`x^{-2}`$. With $`L\le2x^\varepsilon`$ and $`m\ge\sqrt x`$,
the right side is eventually at most
$`(64\varphi(q_0)+3)x^{-1/2+6\varepsilon}`$. This shows where the data
enter that deduction, conditional on the cited lift comparison.
[Liu, Theorem 6.6][liu23] · [Liu, Proposition 9.5 and Theorem 9.6][liu37] · [Formal signed decomposition][one-sided] · [Formal substitution][apply-pnt]

**Swapped-cutoff control.** With the same $`J`$, put $`Y=x`$ in the
analytic input. The resulting certificate $`(\log x)^{-J}`$ is eventually
larger than $`x^{-2}`$, since $`x^2/(\log x)^J`$ tends to infinity.
Putting $`x_1`$ on the left instead would also change the conclusion of
the signed identity. As a finite comparison, take
$`\varepsilon=1/120,\ J=2880,\ y=10^6`$, and use $`\log x=y`$.
At $`Y=x`$ the logarithm of the certificate is
$`-2880\log(10^6)>-2\cdot10^6`$. At $`Y=x_1`$ the certified log bound
$`-J(\varepsilon/12)y=-2\cdot10^6`$ suffices whenever
$`\log x_1\ge x^{\varepsilon/12}`$, which the floor inequality already
gives for this comparison. The finite calculation tests the inequality
between certificates and makes no assertion about the actual values of $`R_q`$.

The pointwise different enters the short-vector and frame estimates. The bound
on $`\log h_E`$ enters the regular-twist budget. This chapter provides those two
inputs and the size and splitting statements above. The inventory of all
downstream size uses and the verification of the arguments that consume these
hypotheses are separate work. [Pointwise size input][different] · [Regular-twist budget][twist]

[liu8]: https://hexagonmath.org/pdf/2611.01236v1#page=28
[liu23]: https://hexagonmath.org/pdf/2611.01236v1#page=23
[liu29]: https://hexagonmath.org/pdf/2611.01236v1#page=29
[liu30]: https://hexagonmath.org/pdf/2611.01236v1#page=30
[liu31]: https://hexagonmath.org/pdf/2611.01236v1#page=31
[liu32]: https://hexagonmath.org/pdf/2611.01236v1#page=32
[liu33]: https://hexagonmath.org/pdf/2611.01236v1#page=33
[liu37]: https://hexagonmath.org/pdf/2611.01236v1#page=37
[liu41]: https://hexagonmath.org/pdf/2611.01236v1#page=41
[liu42]: https://hexagonmath.org/pdf/2611.01236v1#page=42
[liu64]: https://hexagonmath.org/pdf/2611.01236v1#page=64
[liu-exception]: https://hexagonmath.org/pdf/2611.01236v1#page=127
[kai]: https://arxiv.org/pdf/2209.11816v3#page=2
[milne6]: https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=102
[minkowski]: https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=73
[two-square]: https://math.uchicago.edu/~may/REU2012/REUPapers/Woodbury.pdf#page=3
[params]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L64-L163
[conductor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L175-L241
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L46-L177
[places]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L248-L370
[roots]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L482-L514
[candidate]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L552-L617
[large]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L621-L674
[rounding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L711-L725
[complete]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L734-L810
[assembly]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L820-L923
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L179-L247
[weighted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L59-L113
[sparse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L119-L267
[pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L274-L351
[level-choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L513-L530
[split]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L66-L161
[different]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L366-L445
[classsize]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L159-L172
[one-sided]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L26-L71
[apply-pnt]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L95-L153
[window]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Primes.lean#L386-L453
[vacuum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L225-L280
[relative-different]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/PrimeDecomposition.lean#L253-L276
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/PrimeDecomposition.lean#L295-L373
[marked]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L147-L178
[classcount]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/NumberTheory/SUnitsAndClassNumber.lean#L242-L277
[twist]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L155-L185
