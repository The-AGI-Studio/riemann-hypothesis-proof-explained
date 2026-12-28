# Schrödinger gluing at the split level prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

1 December 2026, Toronto. Author draft for milestone 04, audit row 23.
Written with AI assistance for The Million Dollar AI Studio Ltd., following
Levent Alpöge's argument developed with Claude. The deduction below is from
named inputs and awaits independent exact-text and human mathematical review.
Vincent Liu gives the construction in Proposition 16.7. [Liu, §16.3][liu]

## Lemma

Let $`N`$ be a rational prime that splits completely in the CM field $`E`$.
Let $`P`$ and $`S`$ each contain one place from every conjugate pair over
$`N`$. For $`w\in P`$, write $`\mathcal O_w`$ for the local integers and
$`\mathbb F_N`$ for their residue field. At these places $`N`$ generates the
maximal ideal. Here $`P`$ specifies the Schrödinger model and $`S`$ specifies
the translation direction. They may choose different members of a pair.

Use a matrix $`T`$ of size $`d\times(a+1)`$ and a matrix $`R`$ of size
$`(b+1)\times d`$, with finite adelic entries. Let $`t`$ and $`r`$ be the
last column of $`T`$ and the last row of $`R`$. For each $`w\in P`$, form
$`T'_w`$ by multiplying the last column by $`N`$ at $`P\cap S`$ and form
$`R'_w`$ by multiplying the last row by $`N`$ at $`P\setminus S`$. Leave
the other entries unchanged. For a vector $`y`$ of residues indexed by
the $`d`$ coordinates and the places of $`S`$, write $`A(y)`$ for the last
column with entries $`y/N`$ at $`S`$, zero elsewhere, using the integer
representatives $`0,\ldots,N-1`$. Write $`B(y)`$ for its entrywise conjugate
arranged as a last row. Denote the two integral matrix indicators in the
model at $`P`$ by $`I_T,I_R`$, and the model action by $`\mathcal S_P`$.
The shifts $`-A,-B`$ in the following formula occupy only that column and
row. Define $`\psi_N(c)=\psi_0(-c/N)`$ using the adele supported on $`P`$
and the fixed self-dual character $`\psi_0`$.

Then

```math
\sum_y(\mathcal S_P(-A(y))I_T)(T)\,(\mathcal S_P(-B(y))I_R)(R)
 =
 \sum_{z\in(\mathbb F_N^P)^d}
 I_T(T')\,\mathbf1_{\widetilde t'=z}\,
 I_R(R')\,\psi_N(\widetilde r'\cdot z).
 \tag{1}
```

Tildes denote reduction modulo $`N`$, used only on the integral support
of the corresponding indicator. The dot product sums the $`d`$ coordinates
at each place. Equivalently, the result on integral $`T',R'`$ is the
character of the reduced corner entry of $`R'T'`$, with value zero off
that support. The sum has coefficient one.

For any finite vectors $`v,v'`$ on the two matrix spaces, the same formula
holds as an equality of tensors of named data. On the left, apply the two
vacuum projections above $`N`$, then the paired finite Heisenberg
translations and sum over $`y`$. On the right, apply the Schrödinger
operator for $`T\mapsto I_T(T')\mathbf1_{\widetilde t'=z}`$ to $`v`$ and for
$`R\mapsto I_R(R')\psi_N(\widetilde r'\cdot z)`$ to $`v'`$, and sum their
tensors over $`z`$.

## Hypotheses and their uses

| Hypothesis or input | Where it enters | Where it is supplied |
| --- | --- | --- |
| $`N`$ splits completely and is unramified of residue degree one. Each of $`P,S`$ picks one member of each pair. | Division by $`N`$ makes a simple pole. The unique residue can be read at the chosen member or its conjugate. Both vacuum projections use the same set of places above $`N`$. | The complete splitting and $`\pi_N\bar\pi_N=N`$ with one prime on each side come from [milestone 02, “The principal primes and the last level” and “How the chosen primes split”][m02]. The two sets in the chain are the non-induced places and the places of $`\pi_N`$. [Split-level setup][split] |
| The local values of $`\psi_0`$ are trivial on the integral adeles. The Schrödinger action includes the half self-pairing with the sign specified below. | Integral changes to the phase disappear. Conjugate-disjoint support makes each self-pairing zero. | [Character and semicharacter][phase] · [Schrödinger action][action] |
| The linear Schrödinger operator takes a translated integral indicator to the corresponding Heisenberg action on the normalized vacuum projection. | Transports the function identity to the finite data, with coefficient one. For these isotropic shifts the finite Heisenberg semicharacter is one. | [Named data][named] · [Finite projection and operator][glue-def] |
| $`N`$ is the full modulus used for the residue, with $`f=[E:\mathbb Q]/2`$ places in each of $`P,S`$. | The indexing set has $`N^{fd}`$ terms. One possible term at each supported pair of matrices gives the value in (1). No inequality for the size of $`N`$ is used in this lemma. | [Milestone 02, “Ranks, the tower and its infinite places” and “How the chosen primes split”][m02] |

## Proof

**Support and the unique class.** Any nonzero translated product needs all
entries outside the last column of $`T`$ and the last row of $`R`$ to be
integral at $`P`$. At $`w\in P\cap S`$, the shifted entries are
$`t_w-y_w/N`$ and $`r_w`$. Their integrality is possible precisely when
$`Nt_w`$ and $`r_w`$ are integral, and then it fixes $`y_w`$ to the
reduction of $`Nt_w`$. At $`w\in P\setminus S`$, the shifted entries are
$`t_w`$ and $`r_w-\bar y_{\bar w}/N`$. Integrality requires $`t_w`$ and
$`Nr_w`$ integral, and fixes $`y_{\bar w}`$ by reduction of $`Nr_w`$
transported through conjugation. Each place in $`S`$ is read exactly once
by these two rules. Thus the support is precisely the joint integrality
of $`T',R'`$, where the residue class $`y`$ is unique. This argument
includes the case of an empty intermediate index set, with the one empty
class and zero dot product. [Columns, support calculation][support]

**Phase at that class.** Write $`A_w,B_w`$ for the vectors in the two shifts
at $`w`$, with the minus signs outside them. The action on a function of
$`X`$ with shift $`u`$ evaluates at $`X+u`$ and multiplies by
$`\psi_0(\tfrac12 u^*(2X+u)_P)`$. Here $`(\cdot)_P`$ keeps the components at
$`P`$; the star on the flattened coordinates conjugates the entries in the
pairing. The self-pairing in each shift is zero since their supports
are disjoint from their conjugates. The product of the two phases is
therefore $`\psi_0`$ applied to $`-\sum_i(B_{w,i}t_{w,i}+r_{w,i}A_{w,i})`$
at each $`w\in P`$. The scalar $`B_w\cdot A_w`$ is zero, so by integrality of
the shifted entries

```math
-B_w\cdot t_w-r_w\cdot A_w
       =(r_w-B_w)\cdot(t_w-A_w)-r_w\cdot t_w
       \equiv-r_w\cdot t_w\pmod{\mathcal O_w}.
```

Exactly one of the two scalings supplies $`N`$ at $`w`$, so
$`r'_w\cdot t'_w=N r_w\cdot t_w`$. The reduction $`c_w`$ of
$`r'_w\cdot t'_w`$ satisfies $`r_w\cdot t_w-c_w/N\in\mathcal O_w`$ when an
integer representative of $`c_w`$ is used. This gives $`\psi_N(c)`$.
The unique residue $`z=\widetilde t'`$ on the right of (1) gives the same
value, since $`\widetilde r'\cdot\widetilde t'=c`$. Off the support both
sides vanish. [Columns, phase calculation][phase-proof] · [Residue functions][residue]

**Passage to the named data.** Both sums in (1) are finite sums of products
of a function of $`T`$ and a function of $`R`$. Equality on every pair
implies equality in the algebraic tensor product of the function spaces.
To see this, express the difference using linearly independent functions
of $`T`$. Evaluating at any fixed $`R`$ forces the coefficient of every such
function to vanish at that $`R`$. It vanishes for all $`R`$, so each
coefficient function is zero. Apply the linear Schrödinger naming map
in each factor with $`v,v'`$ fixed. The translated indicators name the
translation of the vacuum-projected vectors because the shift lies over
$`N`$ and has zero self-pairing. The vacuum is the projection for the same
set $`P\cup\bar P=S\cup\bar S`$ of places in both models. The named tensors
are consequently equal, with precisely the coefficients in (1).
[Columns, tensor argument][tensor] · [Named data][named]

## Worked calculation and failing control

Take the two-pair model with $`N=5`$, intermediate size one, and additive
phase $`\psi_0(x_1,x_2)=\exp(2\pi i(x_1+x_2))`$ on the displayed
rationals, read modulo the local integral terms. Put the first place of
$`P`$ in $`S`$ and the second in $`\bar S`$. Take $`t=(2/5,3)`$,
$`r=(3,1/5)`$, with all other entries integral. The unique residue is $`2`$
in the first pair and $`1`$ in the second. The scaled entries are
$`t'=(2,3)`$ and $`r'=(3,1)`$, giving residues $`c=(1,3)`$. The product
phase from the translated indicators has exponent $`-6/5-3/5=-9/5`$;
the resulting character is $`\exp(2\pi i(-4/5))`$, agreeing with the
formula. Reversing the sign of $`\psi_N`$ gives exponent $`4/5`$, a
different character. Scaling the last column on both places of $`P`$
and leaving the last row unscaled gives value zero, since $`r_2=1/5`$.
The translated product has one nonzero term for those same matrices.

The determinant factors from moving these two scalings through the lifts,
the ramified source criterion, and the $`U_N`$ comparison require the lift
laws in audit row 24. The gluing lemma supplies the datum used there.
[ValuationAtLevel, passage to the lift][consumer]

[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=94
[m02]: milestone-02-field-places-levels.md
[split]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L588-L668
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/FiniteMultiplier.lean#L201-L252
[action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/SchwartzBruhat.lean#L131-L145
[named]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/NamedData.lean#L286-L312
[glue-def]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L88-L145
[support]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L397-L475
[phase-proof]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L476-L507
[residue]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L254-L287
[tensor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L522-L561
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L368-L409
