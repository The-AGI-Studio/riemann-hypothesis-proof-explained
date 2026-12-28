# Divisibility of the composite lift at every prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix the admissible field, ranks, weights and level from [step 02][construction].
At each rational prime and coefficient embedding, we will construct one integral
ramified source submodule before any twist or chain datum is chosen. The valuation
bound concerns every finite point of the output. The colength bound concerns
finite families in the source and uses a different calculation.

This proves the assembly in [Liu, Theorem 19.13][liu] from the named inputs below.
It uses the [normalized trace][trace]. Both Liu's theorem and the pinned formal
statement require $`p\nmid\operatorname{Norm}Q(\vartheta)`$. The upright
$`\mathrm N`$ before $`Q(\vartheta)`$ denotes the norm of the twist modulus.
The level prime $`N`$ is covered when it satisfies that same coprimality test.
Its calculation uses the separately stated level-prime gauge theorem.
[Liu, Theorem 19.13][liu] · [Liu's norm notation](https://hexagonmath.org/pdf/2611.01236v1#page=341) ·
[Pinned theorem][theorem] · [Level-prime gauge][ngauge]

## The statement and its quantifier

Let $`\mathcal S`$ be the complex space of source forms on $`X_0`$ and
$`D_X=\dim_{\mathbb C}\mathcal S`$. Fix $`p`$ and
$`\iota:\mathbb C\hookrightarrow\mathbb C_p`$. Put

```math
R=\{z\in\mathbb C:|\iota(z)|_p\le1\},\qquad |p|_p=p^{-1}.
```

Let $`M\subseteq\mathcal S`$ be the $`R`$-module of forms of gauge at most
one at the identity base point, evaluated at every finite point. Put
$`M_{\mathrm{ram}}=M\cap\mathcal S_{\mathrm{ram}}`$, where
$`\mathcal S_{\mathrm{ram}}`$ is the space of ramified source forms at
the level. This ramified source space occurs for every $`p`$, including
primes that split in $`K`$.

For a base point $`\delta`$, write $`G_\delta(F;h)`$ for the maximum absolute
value of the Weyl coordinates of $`F(h)`$ after the action of
$`(h\delta)^{-1}`$, read at $`\iota`$ through the prescribed weight embeddings.
On $`Y_m`$ use the coefficient module of $`Y_m`$.
The gain $`g_p`$ is the prescribed prime-sum gain. Write $`\lambda_p`$ for the
source's loss and put

```math
e_p=\operatorname{allowedLoss}(p)=
 \begin{cases}
  2\lambda_p, & p<x_1,\ \chi_K(p)\ne 1,\\
  2mfb, & p=N,\\
  0, & \text{otherwise}.
 \end{cases}
```

These ranges are disjoint since $`x_1\le N`$.
For the small non-split primes, $`\lambda_p=fa(\log b)^2/p`$, multiplied
by $`m`$ when $`p\equiv\pm1\pmod m`$.
Step 10 gives $`e_p\ge0`$ and $`\sum_{p\in U}e_p\log p\le fa(\log b)^3`$
for every finite set $`U`$ of primes. It is the error budget used here.
[Gauge and source conventions][level] · [Gain and allowed loss][loss] ·
[Combined error, step 10][error]

There exist a nonnegative integer $`\ell_p\le e_p D_X`$ and an
$`R`$-submodule $`S_p\subseteq M_{\mathrm{ram}}`$ of colength dividing
$`p^{\ell_p}`$ in $`M_{\mathrm{ram}}`$ such that, for every
$`\vartheta`$ with $`p\nmid\operatorname{Norm}Q(\vartheta)`$, every
chain datum $`\Psi`$ for that twist, every $`\phi\in S_p`$, and every
finite point $`h`$ of $`Y_m`$,

```math
G_1(B_{\vartheta,\Psi}\phi;h)\le p^{e_p-g_p}.
 \tag{1}
```

Here $`B_{\vartheta,\Psi}`$ is the glued chain followed by restriction.
Since $`p>1`$, the bound in (1) means valuation at least $`g_p-e_p`$,
including when the gauge exponent $`e_p-g_p`$ is negative.
The dimension in the cost is the dimension of the full complex source.
[Pinned one-prime obligation][cases] · [Pinned ramified conclusion][theorem]

## The colength condition and the final intersection

For each case we first give a module $`L_p`$ in the source and a bound
from $`M`$ to $`L_p`$. The meaning of colength dividing $`p^\ell`$ is
that for every finite family $`(v_k)`$ in $`M`$ there is a square matrix $`C`$
over $`R`$, of size the length of the family, with
$`\det C\mid p^\ell`$ in $`R`$, and each $`\sum_k C_{ik}v_k`$ in $`L_p`$.
The matrix may depend on the family. This definition works with an ambient
module $`L_p`$ whether or not it lies in $`M`$.

Set $`S_p=M_{\mathrm{ram}}\cap L_p`$. For a family starting in
$`M_{\mathrm{ram}}`$, use the correcting matrix from the bound on $`M`$.
Every corrected vector is still integral and ramified by $`R`$-linearity.
It is also in $`L_p`$, so it belongs to $`S_p`$. The same determinant
certificate works with the same integer $`\ell_p`$. This is the pullback
of the colength condition along the inclusion of the ramified module.
[Finite-family definition and pullback][colength] · [Final intersection][theorem]

## The common calculation off the level prime

For any allowed pair $`(\vartheta,\Psi)`$, gluing gives a single weak chain
datum $`\Psi'`$ for the same twist and an equality of linear maps

```math
B_{\vartheta,\Psi}=R_{\vartheta,\Psi'}\quad\text{on all of }\mathcal S,
 \tag{2}
```

where $`R_{\vartheta,\Psi'}`$ is the weak chain restricted to $`Y_m`$.
The weak datum is chosen after the pair is supplied. The module $`L_p`$ and
the integer $`\ell_p`$ are chosen before the pair. The same equality (2)
applies to every member and to both summands in the exceptional case.

For $`p\ne N`$, the coefficients of $`\Psi'`$ are integral at $`p`$ since
$`p\nmid\operatorname{Norm}Q(\vartheta)`$. In the normalized trace, each
tuple of integrated classes occurs with mass one. The weighted sum is
jointly invariant with terminal point fixed. At the identity bases,
a bound $`p^{r_j}`$ on each supported stage kernel yields
$`p^{\sum_{j<m}r_j}`$ on each ordered product with an integral input.
Both the sum over data and the sum over class tuples preserve the bound by
the ultrametric inequality. The branching at the identity preserves it
off $`N`$ because the restriction scalar is a unit. The same argument with
the common commuting datum operators is the trace used in the marked case.
[Weak expansion][expansion] · [Normalized trace and restriction][trace] ·
[Off-level gauge implication][offlevel]

## Split or large primes away from $`N`$

Suppose $`\chi_K(p)=1`$ or $`p\ge x_1`$, with $`p\ne N`$.
Take $`L_p=M`$ and $`\ell_p=0`$; use the identity matrix on every family.
The ramified field prime $`d`$ cannot occur here since $`d<x_1`$ and
$`\chi_K(d)=0`$. The translated weak data are standard at
$`\delta=\pi_{\bar M}`$. The standard-data gauge estimate has the
ratio $`|\iota(\bar\delta)|_p/|\iota(\bar\delta d)|_p=1`$ since $`p\ne d`$.
Every stage therefore has $`r_j=0`$. Applying (2) and the trace
gives $`G_1\le1`$. With $`g_p=e_p=0`$ this is (1).
[Standard-data estimate in this case][split] · [Case and zero gain][cases]

## Small non-split primes outside the exceptional set

Again take $`L_p=M`$ and $`\ell_p=0`$. This includes the ramified field
prime $`p=d`$, which still uses the non-split derivative estimate.
Such primes are prime to the two auxiliary level primes and $`N`$, so the
weak data may be read at standard level one. If $`C_p`$ denotes the
unmarked collision sum, the stage derivative bound and its comparison to
the gain give the uniform signed exponent

```math
r_j\le C_p+\frac{\lambda_p-g_p}{m}.
```

One way to read this inequality is that the derivative bound for stage $`j`$
is at least $`g_p/m-C_p-fa(\log b)^2/(mp)`$, with the last term at most
$`\lambda_p/m`$. The normalized trace thus gives a gauge bounded by
$`p^{mC_p+\lambda_p-g_p}`$.

For each $`a`$-place the collision weights are $`a/p^e`$ with $`e`$ a
positive partner exponent and both places of type $`a`$. When allowed
exponents start at $`s`$, summing all $`e\ge s`$ gives at most
$`2a/p^s`$, since $`p\ge2`$; thus $`C_p\le2fa/p^s`$.
If $`p\equiv\pm1\bmod m`$, take $`s=1`$ and use $`(\log b)^2\ge2`$
with the factor $`m`$ in $`\lambda_p`$.
Otherwise any collision has $`p\ne d`$: its two $`a`$-places have
the same class modulo $`q_0`$, while $`-d^e`$ is never $`1\bmod q_0`$.
Indeed $`d\equiv q_0/2-1\bmod q_0`$, $`d^2\equiv1\bmod q_0`$, and
the two residues of $`-d^e`$ are $`-1`$ and $`1-q_0/2`$ in the given
range of $`q_0`$. At the remaining, inert primes the exponent is odd
and $`(-p)^e=-p^e`$; the common class forces the order of $`-p`$
modulo $`q_0`$ to divide $`e`$. This order is odd if there is a
collision. Nonexceptionality forces the order to exceed
$`r_p=\lceil\log_p m\rceil`$. For $`s=r_p+1`$, the inequality
$`p^{r_p}\ge m`$ gives $`m C_p\le 2fa/p\le\lambda_p`$.
When the collision sum is empty the same bound holds. Applying (2)
gives (1) with exponent $`2\lambda_p-g_p`$.
[Derivative and unmarked chain][unmarked] · [Collision sum][collisions] ·
[Ramified residue exclusion][ramified]

## The exceptional primes

Here $`p`$ is inert, $`p\not\equiv\pm1\bmod m`$, and the order of
$`-p`$ modulo $`q_0`$ is odd and at most $`r_p`$.
The non-split prime is prime to $`q_0`$, since the primes dividing $`q_0`$
split in $`K`$ by the construction. [Exceptional predicate][predicate]

Fix a full mark $`\Lambda`$ for the given prime. It consists of primes
induced by $`a`$-places, is disjoint from its conjugate, and meets each
conjugate pair induced by an $`a`$-place. Its existence is a field and
place assertion, independent of the twist and datum.
For $`\mathfrak l\in\Lambda`$ use the source Hecke operator of basic
index $`r_p`$ at $`\mathfrak l`$ scaled by $`p^{A_{\mathfrak l}}`$, where
$`A_{\mathfrak l}`$ is $`a`$ times the number of inducing $`a`$-places.
Let $`Y`$ be their ordered product on the source. Define

```math
j_p=\left\lceil\frac{2mfa}{p}\right\rceil,\qquad
 L_p=Y^m M+p^{j_p}M.
 \tag{3}
```

The operators preserve $`M`$. The one-edge colength estimate, applied
modulo $`p^{j_p}`$, gives a determinant exponent cost per dimension of
at most $`12A_{\mathfrak l}/(mp)+j_p/(m^2f)`$. The product uses $`m`$
copies of the marked list. The correcting matrices compose, so their
determinant exponents add. Since $`\sum_{\mathfrak l} A_{\mathfrak l} \le af`$, $`|\Lambda|\le f`$ and $`j_p\le 2mfa/p+1`$, the total cost per
dimension is at most

```math
\frac{12fa}{p}+\frac{j_p}{m}
 \le \frac{14fa}{p}+\frac1m
 \le \frac{fa(\log b)^2}{p}\le\lambda_p.
```

The penultimate inequality is the input
$`14fa+p/m\le fa(\log b)^2`$ for $`p<x_1`$.
This proves the bound from $`M`$ to (3) with
$`\ell_p\le\lambda_p D_X`$. [Exceptional colength][exc-cost] ·
[One-edge and product proof, step 08][exceptional]

For the gauge, apply (2) to $`\phi=Y^m v+p^{j_p}w`$, where $`v,w\in M`$.
On $`Y^m v`$, the marked transfer inserts one $`Y`$ into each lift.
The full mark removes the unchecked collisions, and the scale in the
marked derivatives pays the short-column and Hecke-transfer terms. The
result in the normalized trace is $`G_1\le p^{2\lambda_p-g_p}`$.
On $`p^{j_p}w`$, the unmarked bound and $`|p^{j_p}|_p=p^{-j_p}`$ give
$`G_1\le p^{m C_p+\lambda_p-g_p-j_p}`$. The geometric bound with $`s=1`$
gives $`mC_p\le j_p`$, so this exponent is at most
$`\lambda_p-g_p\le2\lambda_p-g_p`$. Addition in the same pointwise
gauge gives (1) with $`e_p=2\lambda_p`$. The correction in (3) is used
both in the finite-family colength estimate and in this last gauge argument.
[Full mark and transfer][marked] · [Both summands in one map][exc-gauge]

## The level prime $`N`$

Here $`g_N=0`$. Let $`\delta_0`$ be the source diagonal of the level-prime
calculation, $`A^L`$ the source forms of gauge at most one at base $`\delta_0`$
at every finite point, and $`U`$ the source level operator. Set

```math
L_N=\{\phi\in\mathcal S:U^{m/2}\phi\in A^L\}.
```

Equivalently, pull back the ambient module of forms that $`U^{m/2}`$
sends into the source forms integral at $`\delta_0`$ along the inclusion
of $`\mathcal S`$. The final $`S_N`$ also imposes the ordinary integral
and ramified conditions. [The changed-lattice preimage][nsetup] This is the same module at every twist and datum.

The level-prime colength calculation starts with an integral family at
base one. Let $`d_{\rm last}`$ be the sum of degrees in the last variable
over the source class and basis coordinates. It pays $`d_{\rm last}`$
once to change the initial lattice and once for each of the $`m/2`$
pullbacks. The degree and size inequalities give
$`\ell_N=(m/2+1)d_{\rm last}\le mfbD_X`$.
Apply the correcting matrix to the original family and then use the
intersection argument above. [Level-prime colength and degree bound][ncost] ·
[Full calculation][level]

For the gauge, start with $`U^{m/2}\phi`$ of gauge at most one at
$`\delta_0`$. For a ramified member the direct-lift identity produces
a scalar of norm at most $`N^{mfb}`$; the $`m`$ direct kernels cost at
most $`N^{fb}`$ each between the changed base points. The normalized
summation gives $`N^{mfb}`$ before the scalar. At the last restriction
the change at $`\delta_m`$ cancels the normalizing division, so the
gauge at base one on $`Y_m`$ is at most $`N^{2mfb}`$ at every finite
point. This is (1) with $`e_N=2mfb`$. The local gauge theorem already
has the admissible twist and datum built into its domain.
[Level-prime direct chain and branching][ngauge]

## A finite test of the quantifier

Use $`M=\mathbb Z_5^2`$ and two labelled maps
$`F_0(x,y)=x/5`$, $`F_1(x,y)=y/5`$, with target gauge $`|\cdot|_5`$
and bound $`1`$. For $`F_0`$ the submodule $`5\mathbb Z_5\oplus\mathbb Z_5`$
has determinant cost one. For $`F_1`$ use
$`\mathbb Z_5\oplus5\mathbb Z_5`$, also of cost one.
The first choice fails for $`F_1`$ on $`(0,1)`$: the output $`1/5`$
has gauge $`5`$. A common submodule must lie inside $`5\mathbb Z_5^2`$.
Any correcting matrix for the basis family then has both rows divisible
by $`5`$, so its determinant is divisible by $`25`$. Cost one is
impossible. Cost two succeeds using $`5I`$. This test shows why choosing
a small submodule for each map after the label is given does not prove
the common assertion. The arithmetic check enumerates the reductions
modulo $`25`$ and measures both costs. [Arithmetic check][control]

[construction]: milestone-02-field-places-levels.md
[trace]: lower-chain-trace.md
[error]: combined-error-across-primes.md
[marked]: marked-hecke-transfer.md
[exceptional]: exceptional-prime-divisibility.md
[level]: level-prime-colength-and-gauge.md
[control]: ../calculations/reading/check_composite_lift_divisibility.py
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=135
[loss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L316-L393
[theorem]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L482-L526
[cases]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L402-L480
[colength]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L28-L75
[expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L357-L384
[offlevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L136-L153
[split]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L155-L181
[unmarked]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L183-L242
[collisions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L138-L183
[ramified]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/NearPairs.lean#L55-L70
[exc-cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L287-L355
[exc-gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L372-L398
[ncost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L243-L288
[ngauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L509-L558
[predicate]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L104-L125
[nsetup]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L321-L327
