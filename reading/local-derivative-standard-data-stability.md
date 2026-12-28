# Standard data under the finite Weil action

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working sixth-edition manuscript, milestone 04, local audit row 17.
Author derivation from the named inputs. Independent AI and human mathematical
review are pending. The proof studied here is due to Levent Alpöge and Claude.
Vincent Liu's account gives the standard-data definition and the two stability
statements in [Definition 13.15 and Proposition 13.16][liu-standard] and
[Theorem 17.5(a)][liu-gauge].

## The module and the assertion

Fix the CM field $`E=P.E_s`$ over the parameter field $`K=P.K`$, a rational
prime $`p`$, and the coefficient embedding $`\iota_p\colon\mathbb C\to \mathbb C_p`$, with $`|p|_p=p^{-1}`$. Write $`\mathcal O_{\iota}`$ for the ring of
complex scalars $`c`$ with $`|\iota_p(c)|_p\leq 1`$. At a finite place $`w`$
of $`E`$, write $`\mathcal O_w`$ for the local integers. Let $`S,T`$ be the
standard definite spaces of ranks $`n,n'`$ and let $`V=\operatorname{Hom}(S,T)`$.
Its vectors are $`n'\times n`$ matrices, and its rank is $`m=n'n`$. At level
$`0\ne\delta\in\mathcal O_K`$, put

```math
I_\delta=\{X\in M_{n',n}(\mathbb A_{E,f}):
                    \delta X_w\in M_{n',n}(\mathcal O_w)\ \text{for all } w\mid p\}.
```

Define $`\Lambda=M_{n',n}(\widehat{\mathcal O}_E)`$, and write $`H_X`$ for the
normalized finite Heisenberg operator at $`X`$. The standard-data module
$`\mathcal S_\delta(V)`$ consists of finite $`\mathcal O_\iota`$-linear
combinations of $`H_X\theta^\circ`$ with $`X\in I_\delta`$, where
$`\theta^\circ=c_{\mathrm{vac}}^m\theta_{\mathrm{vac}}`$ is the integral vacuum
for this Hom space. Here $`c_{\mathrm{vac}}\ne 0`$ is the fixed vacuum scale
at the given $`P,s`$. In particular $`\Lambda\subset I_\delta`$, since
$`\delta`$ is integral. The proof allows $`\delta`$ to have positive valuation
above $`p`$, and keeps the same level and same normalization on both sides.
[Integral vacuum and standard data][standard] · [Inclusion of the lattice][lattice]

Let $`a,b`$ be the automorphic characters of $`U(1)`$ with weights $`e_a,e_b`$
and tame parts $`\psi,\psi'`$ as in the theta kernel. Thus the finite tame parts
are residue-field characters, nontrivial at only finitely many places, and
the weight formula on integral finite components includes the corresponding
archimedean powers. Let $`g,h`$ be finite source and target points. At each
$`w\mid p`$, assume $`g_w,g_w^{-1},h_w,h_w^{-1}`$ all have integral entries.
The claim is that the weighted finite Weil operator $`\omega(g,h)`$ carries
$`\mathcal S_\delta(V)`$ onto itself. In the theta kernel it restricts to the
finite part of the Weil representation.
[Character weight][weight] · [Integral subgroup][subgroup] · [Kernel action][kernel]

## The integral action on Hom

Put $`kX=hXg^{-1}`$. The source occurs on the right with its inverse, and the
target on the left. The two points enter as $`(1,g)`$ and $`(1,h)`$: the Hom
point has archimedean component $`1`$, and its finite matrix on vectorized
coordinates is $`h\otimes(g^{-1})^{\mathsf T}`$. The matrix and its inverse
$`h^{-1}\otimes g^{\mathsf T}`$ are integral at every $`w\mid p`$.
Indeed, at such a place

```math
\delta(kX)_w=h_w(\delta X_w)g_w^{-1}.
```

Thus $`kI_\delta=I_\delta`$, by applying the same calculation to the inverse.
There is no imposed integrality condition on $`g,h`$ away from $`p`$.
[Hom action and finite point][hom]

We next check what the unweighted Weil operator $`W(1,k)`$ does to the
generators of the module. The normalized Heisenberg operators satisfy
$`H_XH_Y=\epsilon(X,Y)H_{X+Y}`$, where the phase $`\epsilon(X,Y)`$ has finite
multiplicative order. A nonzero number of finite order has norm $`1`$ after
$`\iota_p`$, since its norm raised to that order is $`1`$. The Weil action
intertwines $`H_X`$ with $`H_{kX}`$. On the vacuum the normalized formula is

```math
W(1,k) H_X\theta^\circ
  =\Delta_f(k^{-1})^{-1} H_{kX}
     \sum_{Y\in\Lambda/(\Lambda\cap k^{-1}\Lambda)}
            H_{k\widetilde Y}\theta^\circ ,
\tag{1}
```

where $`\widetilde Y\in\Lambda`$ is a representative. The subgroup in the
denominator is open in the compact lattice $`\Lambda`$, so the sum is finite.
The vacuum formula averages over $`\Lambda`$, with its measure normalized to
one. Terms are constant on the displayed cosets. Each coset has volume
$`|\Delta_f(k)|_{\mathbb C}^{-2}`$. The prefactor on the sum is therefore
$`\Delta_f(k)/|\Delta_f(k)|_{\mathbb C}^{2}=\Delta_f(k^{-1})^{-1}`$, since
$`\Delta_f(k^{-1})=\overline{\Delta_f(k)}`$. Multiplication of the vacuum by
$`c_{\mathrm{vac}}^m`$ commutes with all the operators in (1).
[Phase law][composition] · [Phase norm][phase] · [Intertwining][intertwine] ·
[Vacuum sum][vacuum-sum] · [Inverse multiplier][inverse-multiplier] ·
[Formula on the integral vacuum][scaled-vacuum]

Here the inverse multiplier also has norm $`1`$ at $`\iota_p`$. For a finite
unitary point $`\ell`$, the multiplier $`\Delta_f(\ell)`$ is the value of
the algebraic finite-idèle character $`\upsilon|\cdot|^{-1/2}`$ at the
determinant of a matrix taking $`\Lambda`$ onto
$`\Lambda\cap\ell^{-1}\Lambda`$. For $`\ell=k^{-1}`$ that intersection is
the whole lattice locally at each $`w\mid p`$, so the determinant of the
matrix is a unit at each of those places. To see why this implies the
coefficient is a unit, use the finite-index argument for an algebraic
finite-idèle character $`\theta`$ of exponents $`d_\sigma`$. For a finite idèle
$`y`$, some $`N>0`$ gives $`y^N=\gamma u`$ with $`\gamma\in E^\times`$ and
$`u`$ a finite unit in the kernel of $`\theta`$. One takes the index of the
subgroup generated by principal idèles and finite units in that kernel.
It is finite, by the finiteness of the ray class group. Then

```math
\theta(y)^N=\prod_{\sigma:E\hookrightarrow\mathbb C}\sigma(\gamma)^{-d_\sigma}.
\tag{2}
```

If $`y_w`$ is a unit at each $`w\mid p`$, the same holds for $`\gamma`$.
Every factor in (2) has norm $`1`$ at $`\iota_p`$, so $`\theta(y)`$ does too.
This applies to $`\Delta_f(k^{-1})`$ and to its reciprocal.
[Multiplier as an algebraic character][splitting-character] ·
[Power and norm formulas][power] · [Unit multiplier][multiplier]

In (1), both $`kX`$ and $`k\widetilde Y`$ belong to $`I_\delta`$, since
$`\widetilde Y\in\Lambda`$. The phases combine the two translates into
$`H_{kX+k\widetilde Y}\theta^\circ`$ with unit coefficients. Hence (1)
preserves the $`\mathcal O_\iota`$-span. This uses the global vacuum sum
even when the local Hom action preserves the lattice at every $`w\mid p`$.

## The two characters at the coefficient place

By the pair formula the actual kernel action is

```math
\omega(g,h)=a(\det(1,h))\, b(\det(1,g))^{-1}\, W(1,k).
\tag{3}
```

The determinant of each finite point has archimedean component $`1`$.
For a weighted character $`\mu`$ of weight $`e_\mu`$ and a point $`u`$ of
$`U(1)`$ with archimedean component $`1`$, the coefficient norm is

```math
|\iota_p(\mu(u))|_p=
 \prod_{\tau}\bigl|(\iota_p\circ\Phi_\tau)_{\!f}(u_f)\bigr|_p^{-e_\mu(\tau)}.
\tag{4}
```

Here $`\tau`$ runs over the infinite places, $`\Phi_\tau`$ is the chosen
CM embedding in its pair, and the subscript $`f`$ means using the finite
component at the place induced by $`\iota_p\circ\Phi_\tau`$. For (4), write
$`u_f=y/\bar y`$ by finite-idèle Hilbert 90. The base-change character
$`y\mapsto\mu(y/\bar y)`$, with the notation referring to finite parts,
has exponents $`e_\mu(\tau)`$ and $`-e_\mu(\tau)`$ on
$`\Phi_\tau`$ and its conjugate. Apply the norm version of (2), where the
norm of $`\sigma(\gamma)`$ is the norm of the component of $`y`$ read at
$`\iota_p\circ\sigma`$ raised to $`N`$. The paired factors combine as the
norm of $`y/\bar y`$ to the power $`-e_\mu(\tau)`$. This is the valuation
calculation for a finite point whose integrality is only required above
$`p`$. [Pair character][pair-character] · [Base change and paired norm][base-change]

At every $`w\mid p`$ the determinant of either local matrix is a unit,
as its determinant and the determinant of its inverse are both integral.
Every factor in (4) is consequently $`1`$. This gives

```math
|\iota_p(a(\det(1,h)))|_p=1,\qquad
 |\iota_p(b(\det(1,g))^{-1})|_p=1 .
```

The factor in (3) and its inverse both belong to $`\mathcal O_\iota`$.
The embeddings used in (4) come from the fixed coefficient embedding
$`\iota_p`$. The separate conjugated embeddings of the row-16 Weyl gauge
will read the diagonal in row 18. Applying the same preservation argument
to $`(g^{-1},h^{-1})`$ proves the onto statement.
[Determinant units][determinants] · [Gauge embeddings][gauge-embedding] ·
[Stability of the weighted pair][pair-stability]

## Worked checks and application

Use the split rank-one local model $`\mathbb Q_5\times\mathbb Q_5`$, with
conjugation swapping the factors. A unitary pair of components then has the
form $`(t,t^{-1})`$. With $`\delta=5,\ g=(2,1/2),\ h=(3,1/3)`$ and
$`X=(1/5,0)`$, we have $`\delta X=(1,0)`$ and
$`\delta hXg^{-1}=(3/2,0)`$; both readings at 5 are integral. Replace the source
by $`g=(5,1/5)`$ with $`h=(1,1)`$ fixed for the comparison. The first
cleared coordinate is $`1/2`$ with the original source and $`1/5`$ with the
replacement, of norms $`1`$ and $`5`$ respectively. This is where the source
inverse enters.

The character factors can be tested even with the Hom action equal to
the identity. In the same split model, use an exponent-four reading in (4),
from the first factor, and a trivial character for the other factor. These
readings occur for $`\mathbb Q(i)`$, with the CM embedding read at one prime
over $`5`$. A weight-four character can be defined by taking, for a
norm-one idèle $`u`$, its archimedean component divided by a generator of
the fractional ideal of $`u_f`$, and raising that quotient to the fourth
power. Gaussian ideals are principal and the four Gaussian units disappear
in the fourth power. The ideal has norm one, so the generator has norm one,
and the construction is trivial on rational norm-one points. On integral
finite components it has the prescribed weight and trivial tame part.

If $`g=h=(5,1/5)`$ locally and the target character has weight four, the
target factor has norm $`5^4=625`$ and the source factor has norm $`1`$.
If $`g=h=(1/5,5)`$ locally and the source character has weight four, its
value has norm $`5^{-4}=1/625`$, and the inverted source factor in (3) has
norm $`625`$. Take the finite points to be the identity away from these
two places. In each case the Hom point is the identity everywhere. A scalar
of norm $`625`$ already sends the coefficient $`1`$ outside
$`\mathcal O_\iota`$, even though the matrix step passes. With integral
invertible points both factors have norm $`1`$, including for these
weights.

For the translated datum in [row 16][row-sixteen], take
$`g_0=\gamma_f g`$ and $`g_1=\varepsilon_f g'xD`$, using the rational
multipliers there. The source $`g_0`$ and target $`g_1y`$ are integral
above $`p`$, since $`g_1,y`$ lie in the target integral subgroup. Thus for
every $`\Psi\in\mathcal S_\delta(V)`$ the datum
$`\Psi'=\omega(g_0,g_1y)\Psi`$ lies in the same module, at the same level.
This is the premise required to apply the uniform jet-entry hypothesis
to $`\Psi'`$. The other condition of row 16, on $`Dg_1D^{-1}`$, is used
in changing the target gauge to base point $`D^{-1}`$.
[Substitution in the gauge proof][use]

[liu-standard]: https://hexagonmath.org/pdf/2611.01236v1#page=65
[liu-gauge]: https://hexagonmath.org/pdf/2611.01236v1#page=100
[row-sixteen]: local-derivative-simultaneous-integrality.md
[standard]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L319-L339
[lattice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/JetIntegrality.lean#L223-L240
[weight]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/Basic.lean#L124-L135
[subgroup]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms.lean#L130-L135
[kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L368-L380
[hom]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/WeilAction.lean#L135-L174
[composition]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/VacuumProjections.lean#L100-L112
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L638-L642
[intertwine]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/VacuumProjections.lean#L200-L205
[vacuum-sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/VacuumProjections.lean#L734-L780
[inverse-multiplier]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/FiniteMultiplier.lean#L943-L952
[scaled-vacuum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/JetIntegrality.lean#L247-L324
[splitting-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/AlgebraicValues.lean#L414-L431
[power]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/AlgebraicValues.lean#L58-L85
[multiplier]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L445-L461
[pair-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/WeilAction.lean#L224-L244
[base-change]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/AlgebraicValues.lean#L332-L401
[determinants]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L463-L481
[gauge-embedding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms.lean#L121-L135
[pair-stability]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L149-L171
[use]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L209-L228
