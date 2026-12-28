# Target multiplicities at the principal level

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter for milestone 15. The trace comparison in Vincent Liu’s Appendix
B.29 is a named input. This chapter derives its application in Theorem 23.2, the dimension
bound used in Step 16, and the comparison of eigensystems and determinants. The Bessel
construction and the analytic amplitude estimates are separate obligations.

## The two spaces and the operators

Let $`E/E^+`$ be the CM field of the admissible datum, $`r`$ the target rank, and $`S`$
the chosen places over the two principal level primes $`p_0,p_1`$. Let $`G_f`$ be the finite
adelic unitary group of the standard finite hermitian form of rank $`r`$. A pointed
hermitian space $`V`$ comes with a matrix $`x_V`$ whose Gram matrix is the identity at
every finite place and has the prescribed diagonal signs at infinity. The map
$`g\mapsto x_V g x_V^{-1}`$ identifies the standard adelic group with the group of $`V`$;
the rational subgroup appears in standard coordinates by the inverse conjugation.
In particular $`Y_0`$ and each $`W_j`$ use one $`G_f`$, with the same compact subgroup
$`K_0`$ stabilizing the standard integral lattice. At a chosen place $`w`$, projection
to the $`w`$-component identifies the split unitary group with
$`\mathrm{GL}_r(E_w)`$. The conjugate component is its inverse adjoint in the standard
basis. No two members of $`S`$ are conjugate, including a member with itself, so their
reductions can be prescribed independently. The compact open principal level is

```math
K=\ker\!\left(K_0\longrightarrow\bar G=
       \prod_{w\in S}\mathrm{GL}_r(k_w)\right).
```

Write $`A(V)`$ for the $`K`$-fixed forms of real type $`l=2\varsigma`$, and $`\pi_V`$
for the action of $`\mathbb C[\bar G]`$ on them. [Finite frames][frames] ·
[Actual level][level] · [Principal forms][forms]

For a tuple $`c=(c_w)`$ of degree-$`r`$ labels, set $`e_c=\bigotimes_w e_{c_w}`$
in $`\mathbb C[\bar G]`$. These are central label projectors. At one finite
factor the coefficient of $`g`$ in the projector for an irreducible character
$`\chi`$ of degree $`d_\chi`$ is $`d_\chi\chi(g^{-1})/|\mathrm{GL}_r(k_w)|`$.
The orthogonal sum over the admissible good tuples is $`e_0`$, and the good forms are
$`A_g(V)=\pi_V(e_0)A(V)`$. At each principal prime a good tuple has monic squarefree degree-$`r`$ labels
with nonzero constant term, excludes roots that are $`q_2`$-th roots of unity,
and has a primitive member. For the comparison choose a primitive member over $`p_0`$ for each tuple.
The place can vary with $`c`$. Primitivity implies irreducibility. [Label projectors][idem] ·
[Good tuples and their sum][good] · [Primitive member][primitive]

Let $`T`$ be a spherical Hecke operator away from $`S`$. By definition one common
element $`b`$ of the group algebra of the subgroup trivial at the chosen places
represents $`T`$ on every $`A(V)`$. Use the same symbol $`b`$ for its image in
$`\mathbb C[G_f]`$. Choose integral representatives of $`\bar G`$, supported at the
chosen split pairs. Write $`\widetilde e_c`$ for the coefficientwise lift via these
representatives and use

```math
a_c=b\,\widetilde e_c .
```

The representatives normalize $`K`$ since $`K`$ is normal in $`K_0`$.
Changing a representative multiplies it on the right by an element of $`K`$, which
fixes every fixed vector. Consequently the lift represents $`\pi_V(e_c)`$;
it need not be multiplicative in the group algebra before restriction. In every
representation an integral lift preserves $`K`$-fixed vectors. The image of $`b`$
preserves them by its spherical-algebra condition. Their product belongs to the
universal level algebra; on $`A(V)`$ it acts as $`T_V\pi_V(e_c)`$. The disjoint
supports of the chosen-place lifts and the away-from-level subgroup also give
commutation of $`T_V`$ with the $`\bar G`$-action. [Spherical algebra][spherical] ·
[Lift and commutation][lifting] · [Application to a tuple][apply]

## Applying Appendix B.29 one tuple at a time

| Hypothesis of the comparison | Match for $`a_c`$, $`Y_0`$ and $`W_j`$ |
| --- | --- |
| CM field containing the 5040th roots of unity and an even number of infinite places | The same field $`E`$ carries the datum’s Weil structure, which supplies a primitive 5040th root. The datum gives $`\operatorname{Even}(f)`$ for $`f=\vert \Phi\vert `$, the number of complex places. |
| Equal rank at least two and a common finite adelic group | Each space has rank $`r=\vert \mathrm{RowIndex}\vert \ge2`$. In the finite Gram frames both have the identity form and the identical level and reduction map above. |
| Common doubled parameter, for both signs at every infinite place | The entries of $`l_v=2\varsigma_v`$ are distinct and have parity $`r-1`$. The datum has odd $`r`$ and integral $`\varsigma_v`$. With $`h=500r^3+10r^5`$, the hypothesis means $`\vert \varsigma_{v,i}-\varsigma_{v,j}\vert \ge h`$ for opposite signs, equivalently $`\vert l_{v,i}-l_{v,j}\vert \ge2h`$. The sign-gap lemmas give $`\Delta=2r^8\ge h`$ on the undoubled parameter for both $`Y_0`$ and $`W_j`$. The final $`W_m`$ has only positive signs. Distinctness and parity still apply there. |
| Compact open level and universal preservation | $`K=\ker(K_0\to\bar G)`$. $`b`$ and $`\widetilde e_c`$ each preserve the fixed vectors in every complex representation. Their product acts on the two principal-level spaces as specified above. |
| The finite test function is cuspidal at a split place | Use $`\phi_c=a_c\star 1_K=\sum_g(a_c)_g 1_{gK}`$. Choose the split place $`w\in S`$ supplied by the primitive member of this $`c`$. The calculation below gives the required zero sum over each lifted proper coordinate radical coset. |
| Measure convention for the operator | On fixed vectors, integrating the unscaled indicator of $`gK`$ gives $`\operatorname{vol}(K)\pi(g)`$. The two spaces have the same finite Haar measure on the identified $`G_f`$, so the same positive volume cancels. Equivalently use $`1_K/\operatorname{vol}(K)`$ for the operator. The real type uses the discrete-series kernels at the chosen parameter with their formal-degree normalization and compact probability measure. |

To check the sign gap in row order, use positions $`i=0,\ldots,r-1`$.
In $`Y_0`$ the stem of $`k-1`$ entries has sign $`+`$, and the tail begins
with $`+`$ and alternates. The undoubled tail entries are
$`\Delta/2-w_a(v)`$, $`1\le a\le m`$, with consecutive differences of
magnitude $`\Delta`$. A negative tail entry is at least this far from
the positive stem as well, since the entries decrease through the first tail
entry. In $`W_j`$, a position has sign $`+`$ for $`i<k+j-1`$ and sign
$`-`$ otherwise. The gap lemma places the two sides on opposite sides of
$`-w_j(v)`$, at distance at least $`\Delta/2`$ each. Finally, the datum has
$`r\ge4`$, where $`2r^8\ge 500r^3+10r^5`$, since $`2r^3\ge128>10+500/r^2`$.
[Target entries and signs][positions]

Liu’s §15.2 describes a gap on the doubled entries. Appendix A gives the convention
used here on the half-parameter. The explicit larger inequality on the doubled
entries also meets the wording in §15.2. The pinned comparison uses the half-parameter
convention. [Weil data][weil] · [Construction for $`E`$][field-weil] · [Parity of $`f`$][feven] · [Sign-gap lemmas][signs] ·
[Definition of the gap][gap] · [Liu §15.2](https://hexagonmath.org/pdf/2611.01236v1#page=80) ·
[Liu Appendix A](https://hexagonmath.org/pdf/2611.01236v1#page=450) ·
[Theorem B.29][b29] · [Common volume in the comparison][volume]

Here is the cuspidality check. For a nonempty proper coordinate set at $`w`$,
let $`U`$ be the corresponding unipotent radical in $`\mathrm{GL}_r(k_w)`$.
For the character of the irreducible label $`c_w`$, Green’s vanishing on radical
averages gives $`\operatorname{tr}|U|^{-1}\sum_{u\in U}\rho(u)=0`$.
The sum divided by $`|U|`$ projects onto the invariant vectors, so it is the zero
operator. For every $`y,t`$ the sum of coefficients of $`e_{c_w}`$ at $`yut`$ now
vanishes. Indeed, the inverses inside $`\chi`$ give $`t^{-1}u^{-1}y^{-1}`$,
and the middle sum of the representation matrices is zero. Multiplication by the
coefficients in all other factors of $`e_c`$ preserves this vanishing.
[Green’s character theory](https://doi.org/10.1090/S0002-9947-1955-0072878-2) ·
[Finite radical averages][radical]

For an integral adelic base point $`g`$, evaluate
$`\widetilde e_c\star1_K`$ at $`g`$ times any integral lift of $`ut`$ in the
split pair at $`w`$. The value is the coefficient of $`e_c`$ at the reduced
product. It is independent of the chosen lift. For $`g\notin K_0`$ every value
is zero, since right multiplication by integral points preserves membership
in $`K_0`$ and the function is supported there. In the matrix parametrization
of $`U`$, each radical element occurs equally often. The vanishing therefore
holds for every base point, every radical coset and every allowable lift.
Left translation replaces the base point by another base point. Taking
the linear combination of left translates prescribed by $`b`$ preserves the
vanishing for $`\phi_c`$. This is the finite-to-local condition in the pinned
statement. It applies even if the support of $`b`$ is outside $`K_0`$.
[Indicator and split-place condition][test] · [Finite-to-local calculation][local]

The comparison theorem as used here includes the removal of the auxiliary-place
hypothesis. Harris–Labesse Proposition 1.10.5 starts with a truncated coefficient
at a split finite place whose Jacquet–Langlands transfer is supercuspidal. It also
requires a cuspidal component at a second place or anisotropy of the derived group.
The latter applies to their comparison with the elliptic trace. Their
Proposition 1.10.6 states the corresponding inner-form hypotheses. For the
operators here, the cited one-place theorem obtains the extra support condition
by cutting at an auxiliary split place to a line stabilizer. Positive powers of
the line Hecke operator force a simple zero in the reduced characteristic
polynomial. The trace on the original level is recovered from the cut-level
operators. The auxiliary place is away from the cuspidal split pair, so the
original radical vanishing survives. This auxiliary argument and the matching
of orbital integrals enter through B.29. [Harris–Labesse, Propositions 1.10.5–6][hl] ·
[Liu B.29][b29] · [Auxiliary-place comparison][cut]

## What the comparison gives

Apply B.29 to $`a_c`$ on the two principal levels. Summing the trace identities
over the good tuples gives

```math
\operatorname{tr}(T_V|A_g(V))
   =\operatorname{tr}(T_V\pi_V(e_0)|A(V))
   =\sum_c\operatorname{tr}(T_V\pi_V(e_c)|A(V)).
```

The first equality follows by writing the space as image plus kernel of the
idempotent. On the image $`e_0`$ acts as identity and $`T_V`$ preserves that image.
On the kernel the product is zero. For $`T=1`$ the trace is dimension. Thus
$`d_T=\dim A_g(Y_0)=\dim A_g(W_j)`$ for each $`j`$. [Liu Theorem 23.2(a–c)][liu23] ·
[Pinned trace and dimension][apply]

For the Step 16 bound, take $`W_m`$, the standard definite space. Freeness at
$`K`$ makes its finite class count $`[K_0:K]\operatorname{mass}_r`$.
To see the index factor, a class of the integral level with stabilizer $`H`$
splits into the orbits of $`H`$ on $`K_0/K`$. The action is free since a stabilizer
of a point there would stabilize the refined class. The count per old class is
$`[K_0:K]/|H|`$, and summing gives the claimed factor. At infinity the normalized
type projection has rank one on the right factor of the matrix coefficients
of the compact representation. Each class contributes its representation
dimension, the product of the compact Weyl degrees. The fitted Bessel formal-degree
identity identifies that product with $`\deg`$ used in Step 16. Hence

```math
d_T\le\dim A(W_m)=|\bar G|\,\deg\,\operatorname{mass}_r .
```

The inequality is the inclusion of the good forms in all principal-level forms.
The degree identity uses the fitted Bessel datum. The bounds for constructing
that datum and estimating its amplitudes are separate. [Level freeness][free] ·
[Definite degree and class count][dimension]

For an eigensystem $`q`$, use one simultaneous projector for the finite union of
eigensystems occurring on the two principal levels. If another system $`d`$ differs
at a Hecke generator $`H_d`$, the factor
$`(H_d-d(H_d)1)/(q(H_d)-d(H_d))`$ acts by $`1`$ at $`q`$ and $`0`$ at $`d`$.
The product over the other systems belongs to the common spherical algebra. Its
trace on the good forms is the dimension of the intersection with the $`q`$-part.
The simultaneous decomposition and finiteness are those of the chosen Hecke
eigensystems. Trace equality for this projector gives equality for every $`q`$,
including the absent case. For any single $`T`$, comparison for its powers and at
the identity also gives equal characteristic polynomials by Newton’s identities,
and therefore equal determinants. For the determinant consumer, Liu 23.2(d) and
the pinned Rallis realization supply one common spherical operator for the
unnormalized Rallis series. Apply the determinant result to its restriction to
good forms. The comparison alone supplies no equality for separately normalized
operators unless those normalizing factors are also matched.
[Hecke projector][eigen] · [Eigensystems and determinant][rallis] · [Liu 23.2(d)][liu23]

## Worked control and author reading

For the finite radical test take $`\mathrm{GL}_2(\mathbb F_2)`$, acting on the three
nonzero vectors. It is $`S_3`$, and the upper unipotent radical has two elements, the
identity and a transposition. The sign character has no invariant under this radical.
In its idempotent the two coefficients on the identity coset are $`1/6,-1/6`$.
They sum to zero. Replace it with the trivial label and the coefficients become
$`1/6,1/6`$, with sum $`1/3`$. The trivial label gives an idempotent but fails the
needed cuspidality condition. With Haar probability on $`S_3`$ and $`K=\{1\}`$, the
unscaled indicator contributes $`1/6`$ times the corresponding group-algebra
operator. The normalized indicator gives coefficient one. The companion checker
counts all radical cosets and tests the unequal label and Haar conventions. It also
tests an opposite-sign pair for which confusing the two gap conventions accepts a
separation smaller than the formal requirement.

The referee-style author reading used the two finite frames, the $`K`$-action on
both spaces, an arbitrary good tuple, and the identity and eigensystem consumers.
The primitive witness may change with the tuple. A sum over the whole projector
without passing through individual tuples would require a common place of
cuspidality that this argument does not provide. The imported theorem is B.29,
including its auxiliary-level argument. The finite control does not test that
global theorem.

[frames]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/Defs.lean#L491-L531
[level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L443-L507
[forms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L278-L299
[idem]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/LocalGL/Green/TauFunctions.lean#L163-L184
[good]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L344-L395
[primitive]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L52-L64
[spherical]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L151-L179
[lifting]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L340-L407
[apply]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L227-L295
[weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/WeilData.lean#L65-L91
[feven]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L131-L141
[signs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L467-L510
[gap]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean#L159-L170
[volume]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/TraceComparison.lean#L681-L708
[b29]: https://hexagonmath.org/pdf/2611.01236v1#page=471
[radical]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/CuspidalType.lean#L94-L149
[test]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/TestFunction.lean#L59-L142
[local]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/CuspidalType.lean#L234-L269
[cut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/TraceFormula/CuspidalComparison.lean#L59-L110
[hl]: https://webusers.imj-prg.fr/~michael.harris/harlab.pdf#page=18
[liu23]: https://hexagonmath.org/pdf/2611.01236v1#page=160
[free]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L497-L545
[dimension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L68-L112
[eigen]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/HeckeEigensystems.lean#L280-L336
[rallis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L297-L408
[positions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L292-L328
[field-weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L418-L429
