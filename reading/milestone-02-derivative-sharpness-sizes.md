# The sizes in twelve-copy derivative sharpness

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The lower bound for a twisted lift needs a derivative coefficient that is
large enough at a chosen $`p`$-adic place. The coefficient tested may change
with the place. The number used to clear its loss must be chosen before
that place is specified, and its complex conjugates must be small. This
chapter follows the sizes from [admissible data](milestone-02-field-places-levels.md)
to that common number and then to its use in the twisted-lift test.
The [source map](milestone-02-derivative-sharpness-sizes-map.md) gives the
pinned declarations and the local coefficient inputs.

## What the datum supplies

Fix one admissible datum $`D`$ for $`P`$. Write $`C_0=P.\mathrm{constantBound}`$,
$`s=D.\mathrm{towerExp}`$, $`y=\log x`$, $`z=\log x_1`$, and $`L=\log b`$.
Here $`f`$ counts the infinite places of $`E`$, $`m`$ is the number of lifts,
$`r`$ is the target rank, $`k=r+1-m`$, $`M=p_0p_1`$, and $`a=xb`$.
The size conditions give

```math
10^{12} C_0\le\log L,\qquad 100\log L\le y,\qquad
10^6 y\le z,\qquad 10^6 z\le L,\qquad z^6\le L.
```

In particular $`y\ge100`$, $`C_0,q_0,d\le y`$, $`L\le x^{1/100}`$,
$`x_1\ge x^{10^6}`$, and $`b\ge x_1^{10^6}\ge x^{10^{12}}`$.
The rank and field bounds give

```math
\sqrt{x}\le m\le2\sqrt{x},\qquad
x^5\le r\le3x^5,\qquad \frac r2\le k\le r\le x^6,\qquad
x^{11}\le f\le q_1\le x^{12},\qquad b^{20}\le M\le b^{22}.
```

The definition of $`s`$ gives $`2^s=m^{22}`$; also $`s\le32y`$.
The fixed set $`\Phi_b`$ of $`b`$-places supplies weights
$`\kappa_\tau=b`$ there and $`\kappa_\tau=A=a/x_1`$ elsewhere. Then $`1\le A\le b`$.
For the degree tuple in the sharpness statement,
$`\kappa_\tau\le l_\tau\le\kappa_\tau+x^{42}`$ at every place. Since $`x^{42}<b`$,
each $`l_\tau\le2b`$ and $`|l|=\sum_\tau l_\tau\le2fb`$. The derivative loss
uses the same weights $`\kappa_\tau`$ at every prime.

## The tight frame at level $`M`$

Let $`\delta_E`$ and $`\delta_{E/K}`$ be the actual generators used for
the absolute and relative differents. For every infinite place $`v`$,
the unit complex phase in their relation gives
$`\lvert\delta_E\rvert_v=\lvert\delta_{E/K}\rvert_v\sqrt d`$.
The pointwise bound $`\lvert\delta_E\rvert_v\ge x^{10}`$ and $`d\le y<x`$
therefore give $`\lvert\delta_{E/K}\rvert_v\ge1`$ at **each** place. The
dual-vector estimate spends this lower bound inside a bound for each
individual vector coordinate.

Put $`j=\lceil\log_2 q_1\rceil`$. The short-frame construction gives
$`j\le q_0+3s+10\le107y`$. Hence

```math
\log(d^j)\le107y^2<L/100.
```

The final inequality follows from $`L\ge z^6\ge(10^6y)^6`$.
The same $`L/100`$ bounds $`\log q_1,\log f,\log(2^{q_0})`$ by the
bounds above. The construction of the short frame gives a positive length
$`h`$, coprime to $`q_1`$, and bounds it by

```math
q_1\bigl(1+q_1 f(d^j q_1 2^{q_0})^2\bigr)+2d^j
\le 4e^{9L/100}<b .
```

The exponent $`9L/100`$ counts two factors $`q_1`$, one $`f`$, and two
copies of each of the three factors in the squared term.

The level-$`M`$ frame uses the $`q_1`$ roots of unity together with the
short frame. Its coprime-length construction requires

```math
q_1h+\lceil6fb\rceil(q_1+h)\le M.
```

Indeed $`q_1,f,h\le b`$, so the left side is at most
$`b^2+2b(6b^2+1)\le15b^3<b^{20}\le M`$. With
$`R=\lceil6fb\rceil`$, the residual length $`M-R(q_1+h)`$ is at least
$`q_1h`$. Coprimality writes it as a nonnegative combination of $`q_1`$
and $`h`$. Adding back $`R`$ copies of each frame gives multiplicities
$`c_i\ge6fb`$, which imply $`c_i\ge3|l|`$ for every index.
It also delivers, at each prime and each $`p`$-adic embedding, a member
whose linear form has unit coefficients at all infinite-place indices.
The latter is the unit-linear-form input from the frame construction.
The length and multiplicity estimates apply to the common frame.

## The loss at a prime

Set $`n^\sharp=\lceil6b/k\rceil`$. For $`u\in\mathbb N`$, put

```math
u^-=\max(u-n^\sharp,0),\qquad
B(u)=\prod_{i=1}^{n^\sharp}(u^-+i).
```

Every product is positive, $`n^\sharp!`$ divides it, and $`u!`$ divides
$`u^-!B(u)`$. Also $`x^{42}<b/k\le n^\sharp`$. For example, the last
inequality with the degree allowance implies
$`(l_\tau-n^\sharp)_+\le\kappa_\tau`$, as needed in the $`p>k`$ argument.
The case split is important. At a split prime the split estimate applies.
If $`p>k`$ is non-split, $`d\le y<k<p`$ excludes the ramified prime $`d`$
and the inert estimate applies. The following small-prime argument uses
the non-split case with $`p\le k`$. The fixed parameters give $`p\ge13`$
in that case, which in particular supplies $`p\ge3`$ for Legendre's bound.

Let $`\ell_0`$ be the least power of $`3`$ greater than $`27s`$, so
$`27s<\ell_0\le81s`$. A near pair starts at $`\tau`$, has exponent
$`e`$ in the allowed set $`I_p`$ with $`2e<\ell_0`$, and has both ends
in $`\Phi_b`$. Here $`I_p`$ consists of odd positive integers at an inert
prime and all positive integers at $`d`$; it is empty at a split prime.
The common class modulo $`q_0`$ excludes near pairs at $`d`$.
For a non-split $`p\le k`$, the datum rules out three $`b`$-places along
$`1,(-p)^i,(-p)^j`$ applied to one start when $`0<i<j<\ell_0`$.
It does so modulo the part of $`q_1`$ prime to $`p`$, with independent
signs, because its sparsity applies up to $`k(5r)`$.
Two exponents at one start would violate this rule. If two ends coincide,
translate the configuration back to one start, using the difference of
the exponents. If one end is another start, the sum of the two exponents
is strictly below $`\ell_0`$, so that configuration is excluded too.

In the local construction put $`j_\tau=\lfloor l_\tau/p^e\rfloor`$ at
the start of a near pair and $`j_\tau=0`$ at other places. The start
uses $`p^e j_\tau\le l_\tau`$ degrees. Its end receives at most
$`j_\tau\le2b/p^e\le b\le l_{\mathrm{end}}`$ degrees, with just one
such contribution. The possible near term in

```math
R_\tau=\sum_{e\in I_p}\min\bigl(\kappa_\tau/p^e,\kappa_{\mathrm{partner}(\tau,e)}\bigr)
```

is at most $`\kappa_\tau/p^e\le l_\tau/p^e<j_\tau+1`$.
The other terms with $`2e<\ell_0`$ are each at most $`A`$ and there are
at most $`\ell_0`$ of them. For $`n=\lceil\ell_0/2\rceil`$, the tail
starting at $`n`$ is at most $`2b/p^n`$. In fact $`n-1\ge s`$ and
$`k\le x^6< x^{11}\le 2^s\le p^{n-1}`$. This gives

```math
R_\tau\le j_\tau+1+\ell_0 A+\frac{2b}{kp}.
```

Legendre's digit-sum formula costs at most $`3(L+2)`$ at one place when
the $`l_\tau`$ derivatives are divided among the three parts of the
local construction. This bound is used for $`p\ge3`$ and $`l_\tau\le2b`$.
For the full small-prime error calculation, put $`W_p=b/(kp)`$. Then

```math
3(L+2)+x^{42}+1\le A,\qquad
(\ell_0+1)A\le (81s+1)A\le b/k^2\le W_p .
```

The first bound follows from $`L\le x^{1/100}`$ and
$`A=xb/x_1\ge x x_1^{999999}>2x^{42}`$.
For the second, $`(81s+1)xk^2\le x^{15}<x_1`$, using
$`81s+1\le x^2`$ and $`k\le x^6`$; the final comparison uses $`p\le k`$.
Since $`(\ell_0+1)A\ge1`$, also $`W_p\ge1`$. Thus the sum
of the Legendre error, the degree error, the floor allowance, the off-place
terms, and the tail satisfies

```math
3(L+2)+x^{42}+1+\ell_0 A+2W_p
\le3W_p\le n^\sharp/p-1\le v_p(B(l_\tau)).
```

The last bound follows from $`v_p(B(l_\tau))\ge v_p(n^\sharp!)\ge \lfloor n^\sharp/p\rfloor`$. For a check on the constants, if $`W_p=5`$
then the required $`3W_p=15`$ fits below $`6W_p-1=29`$.
Replacing $`6W_p`$ with $`3W_p`$ leaves only $`14`$.

The local formula subtracts $`S_p`$ from
$`\gamma_p\sum_\tau\kappa_\tau`$, leaving $`\sum_\tau R_\tau`$ weighted
by the valuation of the local uniformizer, which is at most $`1`$.
Changing $`\kappa_\tau`$ to $`l_\tau`$ adds at most $`x^{42}`$ per
place since $`0\le\gamma_p\le1`$. The preceding estimate pays for
that change and the Legendre and pairing costs after subtracting
$`\sum_\tau j_\tau`$. The $`p\le k`$ case therefore uses one loss
product in the valuation bound. The common statement allows two
copies of the loss valuation, as needed by the $`p>k`$ case.

## The common multiplier and the twisted-lift test

Write $`S_p=D.\mathrm{localPrimeSumTotal}(p)`$. Use the local
twelve-copy valuation estimate and the passage from the derivatives to an
indicator coefficient at a modulus with ideal $`(\pi_M)`$. Those steps
supply, at each $`p`$-adic place, a coefficient of multidegree $`l`$ whose
valuation after multiplying by the twelfth power of the vacuum scale is
at most

```math
S_p+2\sum_\tau v_p(B(l_\tau))-\sum_\tau v_p(l_\tau!)
+v_p(M^{12f}c_{\mathrm{vac}}^\circ).
```

Here $`c_{\mathrm{vac}}^\circ\ne0`$ is one value of the integral vacuum
at a finite vector with zero infinite part. Choose the vector and
value once. The coefficient and residue class can depend on $`p`$
and the embedding. Define

```math
u=M^{12f}c_{\mathrm{vac}}^\circ\prod_\tau B(l_\tau)^2 .
```

It is nonzero. Multiplication by $`\prod_\tau l_\tau!`$ and division by $`u`$
cancel every term after $`S_p`$ in the preceding bound. Thus the normalized
coefficient has norm at least $`p^{-S_p}`$.

The vacuum bound has the order $`\exists C_{\mathrm{vac}}(P)\ \forall s\ \exists c_s\ne0`$ for the integral scaling in rank one. This is the input
that fixes $`C_{\mathrm{vac}}`$ before $`s`$, the datum, or a $`p`$-adic
test is chosen. The nonzero rank-twelve value has conjugates of size at most
$`\exp(12C_{\mathrm{vac}}q_1^2)`$, and $`C_{\mathrm{vac}}\le C_0`$.
The finite product has $`B(l_\tau)\le(2b+n^\sharp)^{n^\sharp}`$. Therefore
for any complex automorphism $`\sigma`$,

```math
\log|\sigma u|\le
12f\log M+2fn^\sharp\log(2b+n^\sharp)+12C_0q_1^2.
```

The ceiling satisfies $`n^\sharp\le7b/k`$, because $`b/k\ge1`$.
Consequently $`2b+n^\sharp\le9b`$ and $`\log(2b+n^\sharp)\le2L`$.
Divide the three terms in the display by $`fb/k>0`$. The first is at
most $`264kL/b<1`$, and the last is at most $`12C_0q_1^2 k/(fb)<1`$.
For these strict inequalities it suffices that $`264x^7<b`$ and
$`12x^{31}<b`$, respectively. The middle term divided by $`fb/k`$
is at most $`28L`$. Finally $`28L+2\le30L<\sqrt x\le m`$.
This proves the required bound $`\lvert\sigma u\rvert\le\exp(fmb/k)`$.

For the first block of the twisted-lift test, the degrees
$`l_\tau=\mathrm{negWeight}_\tau-\mathrm{rank}`$ lie in the specified
closed interval. The source uses this same $`u`$ at the untwisted ideal
for the local test. The other three blocks contribute $`x^{34}`$ each to
the logarithmic allowance, giving $`fmb/k+3x^{34}`$ for the resulting
test factor. The later comparison with the denominator budget is a
further step in the height argument. The first-order trace calculation
uses a separate finite group order for inertia and does not spend this
derivative bound.
