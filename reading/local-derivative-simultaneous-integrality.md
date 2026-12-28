# The local gauge and simultaneous integrality

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Milestone 04 source audit, row 16. Fix a rational prime $`p`$. This lemma shows
how to move a source point to the identity gauge and a target point to the gauge
at $`D^{-1}`$. The same rational target multiplier makes the translated target
point and its $`D`$-conjugate integral above $`p`$.

## The gauge reads two kinds of coordinates

Let $`E/F`$ be a CM field and its totally real subfield. Use the standard
definite Hermitian spaces of the two ranks in the lift, with their standard
lattices. Write $`G_f`$ for the finite adelic unitary group in the relevant
rank and $`\gamma_f`$ for the finite image of a rational unitary point
$`\gamma`$. Put $`S_p=\{w:w\mid p\text{ in }E\}`$.
The subgroup $`K_p\subset G_f`$ consists of points whose matrices **and
inverses** belong to the standard matrix lattice at each $`w\in S_p`$.
There is no condition on the other components of a point in $`K_p`$.

Fix the coefficient map $`\iota_p:\mathbb C\to\mathbb C_p`$. For every
infinite CM place $`\tau`$ let $`\Phi_\tau`$ be its chosen complex embedding.
The finite matrix acting at $`\tau`$ is read by the field map

```math
\sigma_\tau(a)=\iota_p(\Phi_\tau(\bar a)),\qquad
 w_\tau=\operatorname{place}(\sigma_\tau).
```

The adelic extension takes the component at $`w_\tau`$ and then applies the
extension of $`\sigma_\tau`$ to $`E_{w_\tau}`$. The coordinates of a complex
vector $`\xi`$ in the chosen Schur basis are read by $`\iota_p`$ itself,
entry by entry. Thus the matrices that read the adelic point can come from
different primes above $`p`$, even though the coefficients of the vector
have a single reading. At a split pair, omitting the conjugation on $`a`$
reads the opposite prime. [Gauge and local subgroup][gauge] ·
[Adelic extension][extension] · [Conjugate embedding][embedding]

Let $`R_p(g)`$ be the representation matrix of the resulting family of
local matrices in the integral Schur basis for the given rank and weight.
It has the Schur action for the prescribed columns and a determinant power
$`\det(g_\tau)^{e_\tau}`$ at each $`\tau`$, where $`e_\tau`$ can be negative.
We keep the same basis for the vector, the rational action, and the gauge.
The gauge at $`g`$ is

```math
\|\xi\|_{g,p}=\|R_p(g^{-1})\,\iota_p(\xi)\|_\infty,\qquad
  \|v\|_\infty=\max_i |v_i|_p .
```

Use gauge zero on a zero coordinate space. The normalized absolute value
has $`|p|_p=p^{-1}`$. [Weyl representation][weyl]

## Why a right local unit preserves the gauge

Write $`\mathcal O=\{z\in\mathbb C_p:|z|_p\le1\}`$. For $`k\in K_p`$,
each $`w_\tau`$ lies in $`S_p`$. The completion map preserves integrality,
so it sends both $`k_{w_\tau}`$ and $`k_{w_\tau}^{-1}`$ to matrices over
$`\mathcal O`$. These matrices have unit determinant because their
determinants multiply to one. The Schur action is defined over
$`\mathcal O`$ in the integral basis. One can see this by substituting an
integral matrix in the products of minors and expanding by Cauchy–Binet.
The resulting coefficients are integral by straightening. The same
conclusion for the formal basis follows from its base-change property.
Unit determinants preserve integrality for every integer exponent. Thus
both $`R_p(k)`$ and $`R_p(k^{-1})`$ have entries in $`\mathcal O`$.
[Integral matrix action and base change][integral-action] ·
[Local extension sends local units to units][gauge-unit] ·
[Integral standard-filling basis](local-derivative-schur-basis.md)

For any matrix with entries in $`\mathcal O`$, the ultrametric inequality
bounds each coordinate of its product with $`v`$ by $`\|v\|_\infty`$.
Applying this inequality to $`R_p(k^{-1})`$ and then to its inverse gives
equality of the two norms. Since $`(gk)^{-1}=k^{-1}g^{-1}`$,

```math
\|\xi\|_{gk,p}=\|\xi\|_{g,p}.
```

For a rational point use its complex weight action $`R_\infty(\gamma)`$,
which reads $`\Phi_\tau(\bar\gamma)`$ at $`\tau`$. Applying $`\iota_p`$
to this action gives $`R_p(\gamma_f)`$, by base change and because
the adelic extension restricts to $`\sigma_\tau`$ on $`E`$. Hence

```math
\|R_\infty(\gamma)\xi\|_{\gamma_f g,p}
  =\|R_p(g^{-1})R_p(\gamma_f^{-1})R_p(\gamma_f)\,\iota_p(\xi)\|_\infty
  =\|\xi\|_{g,p}.
```

[Right invariance and rational covariance][invariance]

## A single rational choice gives both integral conditions

For any $`t,D\in G_f`$, form the open subgroup

```math
H_p=K_p\cap D^{-1}K_pD .
```

Indeed, at each of the finitely many $`w\mid p`$,
$`\mathrm{GL}_n(\mathcal O_{E_w})`$ is open in $`\mathrm{GL}_n(E_w)`$.
One can impose integral entries and unit determinant, both open
conditions. The intersection with the unitary group and the inverse
image under continuous conjugation are open as well. The identity belongs
to $`H_p`$. The open set $`H_p t^{-1}`$ contains $`t^{-1}`$ and imposes
conditions only at $`S_p`$. Weak approximation for the unitary group
gives a rational $`\varepsilon`$ with $`\varepsilon_f`$ in this open set.
It follows that the **same** $`g_1=\varepsilon_f t`$ satisfies

```math
g_1\in K_p,\qquad Dg_1D^{-1}\in K_p. \tag{1}
```

The second matrix is conjugated by $`D`$. Complex conjugation in
$`\sigma_\tau`$ serves a different purpose. Both tests in (1) are at every
place above $`p`$. Equivalently, $`g_1`$ preserves the standard lattice
and the lattice obtained by applying $`D^{-1}`$ to it at those places.
[A single rational point in the two open conditions][simultaneous]

Here is the required weak approximation argument. Work over $`F`$ and
write $`M^\dagger=J^{-1}\bar M^{\,T}J`$ for the adjoint with the Hermitian
matrix $`J`$. At each place $`v`$ of $`F`$ below $`S_p`$, use
$`E\otimes_F F_v`$, which includes both factors if $`v`$ splits. For local
unitary matrices $`M_v`$, choose one rational norm-one scalar $`c\in E`$
such that $`I+cM_v`$ is invertible in every factor. There are finitely many
forbidden scalar values in each factor, because the determinant polynomial
has constant coefficient $`1`$. There are infinitely many rational
norm-one scalars: if $`\bar a=-a\ne0`$, the distinct values
$`(1+sa)/(1-sa)`$ for $`s\in F`$ have norm one.

For $`B=cM_v`$ put $`C(B)=(I-B)(I+B)^{-1}`$. As $`B^\dagger=B^{-1}`$,

```math
C(B)^\dagger=(I+B^{-1})^{-1}(I-B^{-1})=-C(B).
```

Also $`I+C(B)=2(I+B)^{-1}`$ and $`C(C(B))=B`$. The skew matrices
$`X^\dagger=-X`$ form a finite-dimensional $`F`$-vector space. In an
$`F`$-basis, weak approximation for the number field $`F`$ gives a
single rational skew matrix $`X`$ as close as desired to the finitely
many $`C(cM_v)`$. The rational linear equations defining skew matrices
give the same space after extension to each $`F_v`$. Choose $`X`$ close
enough that $`I+X`$ is invertible and the rational unitary matrix
$`c^{-1}C(X)`$ is in the prescribed local neighbourhoods. The inverse
formula is continuous there, and $`C(X)^\dagger C(X)=I`$ follows from
$`X^\dagger=-X`$. The factor $`2`$ need only be nonzero in the local
field, so the argument also works above $`2`$. Taking
$`M_v=(t^{-1})_v`$ proves the approximation used in (1). This is the
Cayley-chart argument for the finite set of places needed here.
[Cayley identities][cayley] · [Unitary weak approximation][approximation]

## How the two conditions enter the lift

Let $`g`$ and $`g'`$ be arbitrary finite source and target points. On the
target let $`x,y\in K_p`$ and $`D\in G_f`$, as in the translated datum
$`\omega(1,xDy)\Psi`$. Apply (1) on the source with $`t=g`$, $`D=1`$,
so $`g_0=\gamma_f g\in K_p`$ in its rank. Apply (1) on the target with
$`t=g'xD`$ and the indicated $`D`$. Then $`g_1=\varepsilon_f g'xD`$.
The first condition puts $`g_1y`$ in $`K_p`$, as needed when applying
standard-data stability to $`\omega(g_0,g_1y)\Psi`$. That stability is
the input in audit row 17. The second condition gives the exact
factorization

```math
\varepsilon_f g'=g_1D^{-1}x^{-1}
                 =D^{-1}\bigl(Dg_1D^{-1}x^{-1}\bigr),
 \qquad Dg_1D^{-1}x^{-1}\in K_p .
```

Thus, after the simultaneous rational point and vector action, the
source gauge is the gauge at $`1`$ and the target gauge is the gauge at
$`D^{-1}`$. The latter reads $`R_p(D)`$, since the base point of the gauge is $`D^{-1}`$. In the marked application
the factorization $`xDy`$ comes from the neighbor double coset. Its Taylor
scale and the diagonal entries are inputs from the already recorded
one-step jet argument. This lemma supplies the change of gauge used
there and leaves the weighted entry bound to audit row 18.
[Kernel application][kernel] · [One-step jet, section 5](a-jet-divisibility.md#5-from-the-schur-entries-to-the-one-lift-gauge) ·
[Liu, Proposition 17.5(b), pp. 100–101][liu]

## Exact controls at a split prime

Use $`E=\mathbb Q(i)`$, $`p=5`$, and rank two. The split local unitary
group is described by one $`\mathrm{GL}_2(\mathbb Q_5)`$ matrix and
its inverse transpose at the paired prime, using the standard Hermitian
form. Thus belonging to $`K_5`$ in this test is equivalent to checking
one matrix and its inverse over $`\mathbb Z_5`$. Write
$`D=\operatorname{diag}(5,1)`$ at the first prime and $`L(t)=I+tE_{21}`$
there. Then $`DL(t)D^{-1}=L(t/5)`$.

| Moved point $`g_1`$ at the first prime | Integral above $`5`$ | $`Dg_1D^{-1}`$ integral above $`5`$ |
| --- | --- | --- |
| $`L(5)`$ | yes | yes |
| $`L(1)`$ | yes | no, the lower entry is $`1/5`$ |
| $`I+(1/5)E_{12}`$ | no, the upper entry is $`1/5`$ | yes |

Use one height-one column, determinant exponent zero, and read the first
prime with the conjugate weight embedding. With $`x=1`$ and vector $`e_1`$,
the gauge at $`D^{-1}`$ is $`\|De_1\|_\infty=1/5`$.
For $`g_1=L(5)`$, the gauge at $`g_1D^{-1}`$ is
$`\|DL(-5)e_1\|_\infty=1/5`$. For $`g_1=L(1)`$ it is
$`\|DL(-1)e_1\|_\infty=1`$, so keeping only the first condition fails.
The middle row would also pass the incorrect conjugation test
$`D^{-1}g_1D=L(5)`$.

To check the side of the group action, take $`k=I+E_{12}`$ and $`v=e_2`$.
The gauges at $`D`$ and $`Dk`$ are both $`1`$. At $`kD`$, the gauged
vector is $`D^{-1}k^{-1}e_2=(-1/5,1)^T`$, of norm $`5`$.

For the embedding, let the nonconjugate reading of $`i`$ have residue
$`2`$ modulo $`5`$. The conjugate reading has residue $`-2`$.
The norm-one scalar $`(2+i)/(2-i)`$ has valuations $`-1`$ and $`1`$,
respectively, since $`(2+i)(2-i)=5`$ and one factor is a unit at each
prime. In rank one of determinant weight $`1`$ the gauge of the vector
$`1`$ therefore equals $`5`$ with the prescribed conjugate reading.
Leaving out conjugation gives $`1/5`$.

[gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms.lean#L121-L135
[extension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Places/ValuationSubrings.lean#L530-L537
[embedding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Places/ValuationSubrings.lean#L569-L582
[weyl]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L653-L667
[integral-action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurNorm.lean#L291-L307
[gauge-unit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L68-L82
[invariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L107-L141
[simultaneous]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L84-L105
[cayley]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/WeakApproximation.lean#L118-L176
[approximation]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/WeakApproximation.lean#L362-L408
[kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L186-L243
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=100
