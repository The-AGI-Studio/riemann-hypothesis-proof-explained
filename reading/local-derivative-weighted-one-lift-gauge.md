# From a weighted jet to the gauge of one lift

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This is row 18 of the
milestone 04 audit (earlier editorial record). A bound for
weighted jet entries gives a bound at every pair of finite points and
for every input vector. The target point is reduced to $`D^{-1}`$, so
the matrix acting on the target jet is the representation of $`D`$.
[Liu, Theorem 17.5(b), pp. 100–101][liu]

## Statement

Use the standard definite Hermitian spaces over the CM field $`E`$ of
the given tower, with source rank $`m`$ and target rank $`N`$.
Fix a rational prime $`p`$, the coefficient embedding
$`\iota_p:\mathbb C\to\mathbb C_p`$, the jet scale $`c`$, and the
theta kernel with the given source level subgroup $`K`$.
Write $`G_{f,s}`$ and $`G_{f,t}`$ for the respective finite adelic
unitary groups. In either rank, $`K_{p,s}`$ or $`K_{p,t}`$ means the
subgroup for which both the matrix and its inverse have integral
entries at every place above $`p`$. The subgroup $`K`$ in the kernel
is a separate parameter.

At each infinite place $`\tau`$ of $`E`$, let $`\kappa_\tau(h)`$ be
the number of columns of height $`h`$. A lift weight has $`m<N`$,
no columns of heights $`m<h<N`$, and source determinant exponent
$`e_\tau=e_{b,\tau}+\kappa_\tau(m)`$. The weighted characters
$`a,b`$ have exponents $`e_{a,\tau},e_{b,\tau}`$; the target exponent
is $`e_{a,\tau}`$. Take one integral Schur basis of fillings in each
rank and use them for the jet, the rational actions and the gauges.
The source basis takes heights $`h<m`$; its extra determinant exponent
accounts for the height-$`m`$ columns. The target basis takes heights
$`h<N`$, including $`h=m`$ when those columns occur. [Lift weight][lift-weight]

Let $`\Psi`$ be standard at a fixed nonzero level $`\delta`$ at $`p`$.
This means a finite combination of the normalized integral vacuum
translates on $`\operatorname{Hom}(E^m,E^N)`$, with coefficients
of norm at most one under $`\iota_p`$ and translation vectors that
$`\delta`$ makes integral at every place above $`p`$. Use $`\omega`$
for the kernel's finite pair action, including the characters, and
$`J(f)`$ for the matrix of the ordinary Schur jets of the Taylor
series of datum $`f`$ at scale $`c`$. The rows of $`J(f)`$ are target
fillings $`i'`$, and the columns are source fillings $`i`$.
[Standard-data stability](local-derivative-standard-data-stability.md)

Take $`x,y\in K_{p,t}`$ and $`D\in G_{f,t}`$. For each $`\tau`$, assume
the finite adelic extension of $`z\mapsto\iota_p(\Phi_\tau(\bar z))`$
reads $`D`$ as $`\operatorname{diag}(u_{\tau,1},\ldots,u_{\tau,N})`$.
It takes the component at the place induced by that conjugated
embedding, then applies the completion map. Invertibility gives
$`u_{\tau,b}\ne0`$ for all $`b`$. The coefficients of $`J(f)`$ and of
the vectors are read by $`\iota_p`$ itself, entry by entry.
[Row 16, coefficient and matrix readings](local-derivative-simultaneous-integrality.md#the-gauge-reads-two-kinds-of-coordinates)

For a target filling $`i'`$ put

```math
\lambda_{i'} =
 \prod_\tau\left(\prod_{b=1}^{N}u_{\tau,b}\right)^{e_{a,\tau}}
 \prod_\tau\prod_{0\le h<N}\prod_{j=1}^{\kappa_\tau(h)}
              \prod_{s=1}^{h}u_{\tau,i'_\tau(h,j,s)},
 \qquad W_{i'}=|\lambda_{i'}|_p.
\tag{1}
```

Here $`i'_\tau(h,j,s)`$ is the row index in box $`s`$ of column $`j`$
of height $`h`$ at $`\tau`$. Each such box contributes once, even
when several boxes use the same row. Height zero gives an empty
product. Height $`N`$ is outside the range. The first factor is the
target determinant twist and makes sense for every integer exponent.
[Diagonal weights][weights]

Suppose a real $`B`$ satisfies, for **every** $`f`$ standard at that
same $`\delta`$ and **every** pair of fillings $`(i',i)`$,

```math
W_{i'}\,|\iota_p(J(f)_{i'i})|_p\le B.
\tag{2}
```

An alternative hypothesis uses every standard $`f`$, every target
filling $`i'`$, and every integral minor direction $`w`$ in row 15:

```math
W_{i'}\,|J_{\iota_p F_f}(P_{i',w})|_p\le B.
\tag{3}
```

Here $`F_f`$ is the Taylor series at the same scale $`c`$,
$`\iota_p F_f`$ reads its coefficients individually, and $`P_{i',w}`$
is the product of the $`h<N`$ minors of $`Z_\tau w_\tau`$, taken on
the rows of $`i'`$ and the first $`h`$ columns. Its derivative
uses ordinary powers of the partial derivatives and evaluation at
zero. [Minor form of the hypothesis][minors]

Under either hypothesis, the translate $`\Xi=\omega(1,xDy)\Psi`$
raises gauges between the identity base points by at most $`B`$.
In concrete terms, for all $`g\in G_{f,s}`$, $`g'\in G_{f,t}`$ and all
complex source vectors $`\xi`$,

```math
\|J(\omega(g,g')\Xi)\xi\|_{g',p}
       \le \max(B,0)\,\|\xi\|_{g,p}.
\tag{4}
```

The gauge at $`q`$ is
$`\|v\|_{q,p}=\|R_p(q^{-1})\iota_p(v)\|_\infty`$ in the relevant
rank and weight. The norm of a vector with an empty index set is
zero. [Definition of raising gauges][raises]

## Move the datum and the two gauges

Apply [row 16](local-derivative-simultaneous-integrality.md) in the
source rank to $`g`$ with comparison point $`1`$, and in the target
rank to $`g'xD`$ with comparison point $`D`$. It gives rational
$`\gamma,\epsilon`$ whose finite images satisfy

```math
g_0=\gamma_f g\in K_{p,s},\qquad
 g_1=\epsilon_f g'xD\in K_{p,t},\qquad Dg_1D^{-1}\in K_{p,t}.
\tag{5}
```

The two target conditions hold for the same $`\epsilon`$.
Let $`f=\omega(g_0,g_1y)\Psi`$. Membership of $`g_1y`$ in
$`K_{p,t}`$ follows from the first target condition and $`y\in K_{p,t}`$.
Row 17 puts $`f`$ in the standard module at the original level
$`\delta`$, with the same normalization and both character factors.
This gives exactly the datum to which (2) or (3) applies.
[Moving the pair][entry-transfer]

Put $`f_0=\omega(g,g')\Xi=\omega(g,g'xDy)\Psi`$ and let
$`\eta=R_{\infty,s}(\gamma)\xi`$, where $`R_\infty`$ is the complex
weight action. The pair representation gives
$`f=\omega(\gamma_f,\epsilon_f)f_0`$. Rational equivariance of the
theta kernel gives

```math
J(f)\eta=R_{\infty,t}(\epsilon)J(f_0)\xi .
\tag{6}
```

To see the equivariance, pair the jet with an arbitrary target
covector. The integrated theta functional of its Schur polynomial
and $`f_0`$ gives that pairing. On a rational pair the characters
are trivial and the theta sum is unchanged by the bijective
reindexing $`X\mapsto\epsilon^{-1}X\gamma`$ of rational Hom matrices.
Splitting the rational action into finite and infinite parts gives
the datum $`f`$, the source vector $`\eta`$, and the target inverse
action on the covector pairing. Thus every covector takes the
same value on $`R_{\infty,t}(\epsilon)^{-1}J(f)\eta`$ and on
$`J(f_0)\xi`$, which yields (6). [Rational substitution][rational] ·
[Integrated pairing and equivariance][equivariance]

Use row 16's rational gauge covariance with (6). On the source the
moved point is $`g_0`$, and right invariance brings its gauge to $`1`$.
On the target the gauge point becomes $`\epsilon_f g'`$. Factor it as

```math
\epsilon_f g' = D^{-1}k,\qquad k=Dg_1D^{-1}x^{-1}.
\tag{7}
```

The second target condition in (5) and $`x\in K_{p,t}`$ give
$`k\in K_{p,t}`$. Right invariance therefore gives

```math
\|\xi\|_{g,p}=\|\iota_p(\eta)\|_\infty,\qquad
 \|J(f_0)\xi\|_{g',p}=\|J(f)\eta\|_{D^{-1},p}.
\tag{8}
```

The inverse of the new base point is $`D`$. This determines
the direction of the target action. [Gauge changes][entry-transfer]

## Bound the matrix in the moved gauges

For a diagonal matrix with entries $`u_{\tau,b}`$, a minor with
rows $`i'_\tau(h,j,s)`$ is multiplied by the product of the entries
on those rows. This follows by extracting the scale of each row
from its determinant. In a fixed target rank these products of
minors are the basis elements, so the Schur action is diagonal.
Multiplying by the target determinant twist gives $`R_{p,t}(D)`$
with entries $`\lambda_{i'}`$ as in (1).
[Schur action of a diagonal matrix][schur-diagonal]

The last norm in (8) is $`\|A\,\iota_p(\eta)\|_\infty`$, where

```math
A=R_{p,t}(D)\,\iota_p(J(f)),\qquad
 A_{i'i}=\lambda_{i'}\,\iota_p(J(f)_{i'i}).
\tag{9}
```

This multiplies the jet by the diagonal matrix on the left, with
the weight of each target row. By (2), the norm of every entry of
$`A`$ is at most $`b_0=\max(B,0)`$. For each target row, the
ultrametric inequality gives

```math
\left|\sum_i A_{i'i}\iota_p(\eta_i)\right|_p
     \le \max_i |A_{i'i}|_p\,|\iota_p(\eta_i)|_p
     \le b_0\,\|\iota_p(\eta)\|_\infty .
\tag{10}
```

Taking the maximum over target rows and applying (8) proves (4).
There is no factor for the number of source columns. An empty
source sum and a zero source vector yield the zero output, and an
empty target space has gauge zero. If $`B=0`$, all the weighted
entries vanish. If $`B<0`$ and both index sets are nonempty,
$`f=0`$ in the standard module already contradicts (2), with an
analogous test of (3) whenever a target filling exists. A bound
with vacuous matrix entries is covered by the zero-index cases.
An empty diagram may still have a nonzero constant jet and a
determinant twist; (9) includes both. [Ultrametric matrix bound][norm]

To pass from (3) to (2), fix a standard $`f`$ and a target filling
$`i'`$. Mapping coefficients by $`\iota_p`$ commutes with the
ordinary jet on integral Schur polynomials, since each coefficient
calculation uses finitely many sums, products and integer
factorials. Row 15 compares the resulting jet entry with the minor
jet along an integral direction $`w`$. It gives

```math
|\iota_p(J(f)_{i'i})|_p
               \le |J_{\iota_p F_f}(P_{i',w})|_p.
```

The choice of $`w`$ may depend on $`f`$ and $`i'`$, which are fixed
when the comparison is made. The same target filling supplies
$`W_{i'}`$ on both sides. Multiplication by $`W_{i'}\ge0`$, followed
by (3), gives (2). The determinant from a height-$`m`$ column
in row 15's rank-change polynomial already appears there. This
does not alter its counted boxes in (1) or add a second determinant
to (9). [Row 15](local-derivative-schur-entry-comparison.md) ·
[Coefficient base change][map-jet] · [Minor variant][minors]

For $`x=D=y=1`$, every weight in (1) is one and (4) is the
unweighted consequence of the uniform entry or minor bound. The
nonsplit level-one estimate in Liu 17.5(d) also needs its own
normalized divisibility input. For a marked lift, the actual
factorization $`xDy`$, the coefficient multiplier and the
charge-to-row inequality must be supplied before invoking this
lemma. [Liu, Theorem 17.5(c)–(d)][liu]

## Worked check at a split prime

Over a split pair at $`5`$, take a target rank-three diagonal with
components $`\operatorname{diag}(5,1,1)`$ and
$`\operatorname{diag}(1/5,1,1)`$. Fix a place reading for which the
required conjugated embedding selects the first component. Set
$`e_a=1`$, use a rank-two source, and take a degree-one jet whose
three target rows are $`(1,1),(5,5),(0,0)`$. Each target filling
of the one height-one column uses one of the three rows. The
determinant is $`5`$, so the row scales in (1) are $`25,5,5`$.
The weighted matrix takes the vector $`(1,1)`$ to $`(50,50,0)`$,
of norm $`1/25`$, equal to the largest weighted entry norm.
The source norm is $`1`$.

Omit the determinant factor and the norm rises to $`1/5`$. Keep the
determinant but omit the box factors and it again rises to $`1/5`$.
Exchange the first two target row scales and the norm becomes
$`1/5`$. Use the opposite split component and the first output is
$`2/25`$, of norm $`25`$. If an extra height-three column is present
in $`\kappa`$, its boxes still lie outside (1). A spurious factor of
$`5`$ in that calculation predicts $`1/125`$, below the actual
$`1/25`$. These checks isolate the embedding, determinant,
filling and cutoff in a matrix model. They make no assertion
about a particular global theta datum.

[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=100
[lift-weight]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L73-L84
[map-jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L234-L249
[equivariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L360-L412
[rational]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/WeilAction.lean#L263-L277
[schur-diagonal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L409-L440
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/LinearAlgebra/MatrixNormBounds.lean#L85-L102
[raises]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L60-L74
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L117-L137
[entry-transfer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L186-L243
[minors]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L245-L286
