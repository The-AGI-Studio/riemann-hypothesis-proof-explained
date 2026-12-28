# The local clearing operator for a regular twist

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto.

This note reconstructs the passage from Ribet's coefficient to the operator in
Vincent Liu's Theorem 40.7 and to the two projections in Theorem 45.2. It follows
the proof of Levent Alpöge working with Claude, via the pinned readable Lean
development and Liu's exposition. The number $`\ell`$ is a rational prime.
Fix the coefficient identification $`\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell`$
and write $`|u|_\iota=\ell^{-v_\ell(\iota u)}`$, with $`v_\ell(0)=+\infty`$.
All integrality statements for the projected input below use this identification.
[Liu, Theorems 40.7 and 45.2](https://hexagonmath.org/pdf/2611.01236v1#page=390)

## From the Ribet coefficient to one diagonal operator

Let $`O`$ be the descent pair, $`r_O`$ its source rank, $`t_O`$ the rank gap,
and $`G`$ the product of the chosen finite general linear group orders.
The ambient data have rank bound $`r`$ and $`t=5r`$. Let $`\vartheta`$ be an
auxiliary twist whose inverse avatar satisfies the ramification bound
$`{\rm ram}`$. Let $`Z`$ be spanned by lift generators. A generator lies in $`Z`$
and in a type-projection image $`P_c`$ for a valid lift setting, with that
image inside the image of the group-algebra action $`E`$. It has the Hecke
polynomials of a lift and an associated main summand $`R`$ for a pair $`V`$
with $`O.u_1=V.u_1\,\vartheta`$ on $`U(1)`$. Its inverse-twisted lattice and
divisible-coefficient Selmer predicate include the scalar witness and length
bound $`{\rm sel}<\infty`$. For the good-lift span, the eigenspace
decomposition and the supplied summands give these generators for each
relevant source Hecke system. The [existence trace](c-regular-twist-existence-trace.md)
explains how the chosen power supplies the Selmer input.
[Generator predicate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L739-L759) · [Good-lift specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L407-L436)

For a nonzero generator $`b_i`$, fix such a type $`c_i`$, its base Hecke
system $`x_i`$, and the base datum for this type. The base-datum theorem
supplies normalized Galois representations $`N_x`$ of the required type,
with the specified weights and level and the quadratic inertia relation
$`(N_x(g)-\vartheta^{-1}(g)I)(N_x(g)-I)=0`$ on inertia above the twist
places and their conjugates. Here $`\vartheta^{-1}(g)`$ denotes its Galois avatar.
The lattice transfer supplies compatible main summands and twisted
lattices on the generator systems $`\mathcal X`$, with the finite Selmer
bound at $`x_i`$. The auxiliary-place theorem gives a Taylor–Wiles triangle
$`J`$ at sufficiently deep level, off the forbidden places, with the root
chain for the congruent weak lifts and tie polynomials normalized by
$`H_j(1)=1`$. The normalizing avatar of the base representations is
trivial on the auxiliary tame generators. These are inputs to the
Ribet and trace-ideal steps. [Base representations and lattice transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1030-L1067)
· [Auxiliary level and coefficient theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L567-L635)

For each Galois element $`g`$, write $`\delta_g(x)=\det(1-N_x(g))`$. A
weak lift has $`\delta_g(x)=0`$ for all $`g`$. Choose one $`g_k`$ with
$`a_k=\delta_{g_k}(x_k)\ne0`$ for each base system $`x_k`$ that is
not a weak lift. The values are integral by continuity on the
compact Galois group. The Hecke functions
$`\delta_0=\prod_k(a_k-\delta_{g_k})`$ and $`n_0=\prod_k a_k`$
have two properties. The first vanishes on every non-weak base system,
and it acts by $`n_0`$ on $`\mathcal X`$, where all the $`\delta_g`$
vanish. The auxiliary level is deep enough that its defining prime
power is divisible in the local integer ring by
$`2n!(n_0G^2)^{|J|+1}`$, where $`n`$ is the target rank.
[Selector and level choice](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L567-L605) · [Trace-ideal hypotheses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean#L626-L672)

For the tied trace ideal $`\mathfrak a`$, the common Ribet element is a
polynomial $`\mathcal D`$ over the Hecke algebra in variables $`X_j`$.
One $`\mathcal D`$ sends each $`\delta_g`$ into $`\mathfrak a`$ by
multiplication. Its squarefree coefficients at $`\prod_{j\in S}X_j`$
for $`S\subsetneq J`$ vanish on $`\mathcal X`$. Write $`\mathcal D_J`$
for its coefficient at $`\prod_{j\in J}X_j`$, and set
$`d_i=\mathcal D_J(x_i)`$. The coefficient estimate is

```math
v_\ell(d_i)+2v_\ell(G)\le
L,\qquad L={\rm sel}+2t_O\,{\rm ram}+r_O\lambda_\ell+e_\ell .
```

The estimate uses the twisted lattice, inertia relations and triangle
just specified, and the finite Selmer bound at the selected system.
The transfer to the Hecke algebra preserves the top coefficient.
Expanding $`\delta_0-n_0`$ as an element of the ideal generated by the
$`\delta_{g_k}`$ gives $`(\delta_0-n_0)\mathcal D\in\mathfrak a`$.
[Common coefficient](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/FittingBlock.lean#L294-L309)
· [Ribet valuation theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/RibetElement.lean#L273-L324)
· [Transfer and selector identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean#L566-L623)

Write $`P=P_Z`$ for orthogonal projection. An eligible form $`y`$
is integral at $`\iota`$ and satisfies the following test. At each split
place $`w`$ outside the conjugate closure of the level places, $`y`$
is orthogonal to the intersection of the type image of $`E`$,
the kernel of the Hecke polynomial evaluated at the expected lift
root at $`w`$, and $`Z^\perp`$. For such a $`y`$, take
$`l=P_{c_i}y`$ and $`u=P_{c_i}Py`$ at the base level.
[False-lift predicate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/TestedForms.lean#L367-L383)
The type projector gives $`Gl`$ integral in the smooth-form lattice.
The form $`u`$ is supported on $`\mathcal X`$. Also $`u`$ and $`l`$ agree
on weak lifts. Indeed, the finite base weak-lift systems are killed at
a common split place by the Hecke polynomial evaluated at the expected
lift value. In the type image orthogonal to $`Z`$, that kernel consists
of false lifts. The type projector and the relevant Hecke operators
preserve $`Z`$. The weak part of $`P_{c_i}(y-Py)`$ would therefore lie
in this kernel and be orthogonal to it by the test on $`y`$. Its
Petersson pairing with itself forces it to vanish. This gives agreement
where $`\delta_0\ne0`$. [False lifts and type projection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L692-L737)
· [Weak-lift kernel comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L911-L936) · [Application to the input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1090-L1110)

Let $`A_i`$ indicate systems congruent to $`x_i`$. Then
$`A_i\delta_0 l=n_0A_i u`$, $`\delta_0u=n_0u`$, and
$`\mathcal D_Su=0`$ for $`S\subsetneq J`$. The top-coefficient
transfer of Liu's Theorem 40.3(d) applies with stabilizer multiple $`G`$
and integral input $`Gl`$. It makes
$`G^2 A_i^{|J|+1}\mathcal D_J u`$ integral. In this transfer the
deformed norm kills the tied ideal modulo the chosen prime power.
The equations just displayed reduce its action to the squarefree top
term. The divisibility by $`2n!(n_0G^2)^{|J|+1}`$ permits cancellation
of the factor $`(n_0G^2)^{|J|+1}`$ on the integral lattice.
Since $`A_i^{|J|+1}=A_i`$, the resulting map is the type projection
followed by the Hecke diagonal action of $`G^2 A_i\mathcal D_J`$.
At $`x_i`$, $`A_i=1`$, so its eigenvalue has valuation at most $`L`$.
Every lift generator is either killed by $`P_{c_i}`$ or lies in its
range in a single system. Thus the map restricts to a diagonal
operator $`T_i`$ in any generator basis containing $`b_i`$, and
$`T_iPy`$ is integral for every eligible $`y`$.
[Top-coefficient transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean#L433-L549) · [Hecke diagonal action](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean#L673-L710)
· [Operator on generators](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1030-L1110)

## One operator on the good-lift span

Choose a basis $`b_1,\ldots,b_m`$ from the lift generators of $`Z`$.
Here $`m=\dim_{\mathbb C} Z`$. Construct $`T_i`$ for each basis vector
as above. If $`T_i b_j=a_{ij}b_j`$, the diagonal targets satisfy
$`|a_{jj}|_\iota\ge\ell^{-L}`$. For each $`j`$ divide the coefficients
$`\iota(a_{ij})`$ by one of maximal norm in that column. Their reductions
give a nonzero linear form in $`m`$ variables over
$`\overline{\mathbb F}_\ell`$. Finitely many such forms admit a common
point off their zero sets, since the residue field is infinite.
Lift the coordinates to integral scalars $`c_i`$ in
$`\overline{\mathbb Q}_\ell`$. Each column sum then has the norm of its
maximal coefficient. Hence the single operator

```math
T=\sum_i\iota^{-1}(c_i)T_i
```

has every eigenvalue of norm at least $`\ell^{-L}`$. The integral
lattice is closed under these linear combinations, so $`TPy`$ is
integral for every eligible $`y`$. The coefficients depend on the basis
operators, and the same choice applies to all such inputs. The basis
consists of Hecke eigenvectors, so $`T`$ preserves the required Hecke
eigenspaces. [Integral combinations](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/HeckeStrings.lean#L45-L100)
· [Generator basis and uniform clearing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1156-L1215)

If $`Z=0`$, use its identity, whose determinant is the empty product $`1`$.
For $`Z\ne0`$, a lift setting gives $`1\le r_O\le r`$ and $`t_O\le t`$.
Apply the fixed allowances $`{\rm ram},{\rm sel}\le e'_\ell`$. Then

```math
\begin{aligned}
L+v_\ell(G)
&\le r_O\lambda_\ell+(1+2t)e'_\ell+e_\ell+v_\ell(G)\\
&\le r_O\bigl(\lambda_\ell+(1+2t)e'_\ell+e_\ell+v_\ell(G)\bigr)
 =r_O\beta_\ell .
\end{aligned}
```

Use the final operator $`\Lambda=GT`$. The extra $`G`$ here is for the
Petersson pairing, whose class sum has integral Gram matrices and
weights given by reciprocal stabilizer orders dividing $`G`$.
The first form is required integral at all places above $`\ell`$, so
in particular at $`\iota`$ followed on the input by complex conjugation.
Thus $`\Lambda Py`$ is integral at $`\iota`$ and its pairing with that
first form has norm at most $`1`$. Each eigenvalue of $`\Lambda`$ has
norm at least $`\ell^{-r_O\beta_\ell}`$. Multiplying over the $`m`$
basis vectors, with multiplicity, gives

```math
|\det\Lambda|_\iota\ge \ell^{-m r_O\beta_\ell}.
```

In the full good-lift application $`r_O=r`$, the rank of $`W_m`$.
The source rank enters the estimate for each eigenvalue. The dimension
counts the eigenvalues in the determinant.
[Rank and local budget](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TraceRelations.lean#L124-L155) · [Final operator and pairing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1217-L1331)
· [Local pairing integrality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L745-L758)

## Main pair and the class count

Let $`\phi`$ be the trivial lift for the main pair. If $`\phi=0`$,
both projections vanish and the claimed pairing bound is immediate.
Otherwise the source rank is $`1`$ and $`Z_1=\mathbb C\phi`$ has
dimension $`1`$. The labels are $`X-1`$ at the chosen places, and the
source system is the constant system. Its supplied main summand has
the same inverse-twisted Selmer allowance. Hence the construction
on $`Z_1`$ is multiplication by a scalar $`\mu`$ with
$`|\mu|_\iota\ge\ell^{-\beta_\ell}`$. [Rank-one specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L439-L466)

Let $`e_{X-1}`$ be the tuple idempotent labelled $`X-1`$ at every
chosen place, and let $`d`$ be normalized descent to $`U(1)`$.
For any subspace $`S`$, write $`F_w(S)`$ for the intersection of $`S`$,
the image of $`e_{X-1}`$, and the kernel of the Hecke polynomial
evaluated at the lift root at $`w`$. The places $`w`$ are the split
places outside the conjugate closure of the level. The two input test
forms $`X,Y`$ are integral at every coefficient place above $`\ell`$
and orthogonal to $`F_w(\ker d)`$ at every such $`w`$.
[Input test](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/TestedForms.lean#L367-L395)

Write $`P_1=P_{Z_1}`$. The chosen-level result gives trivial
$`U(1)`$ stabilizers. Choose one representative $`s_c`$ integral
above $`\ell`$ for each of the $`H_1`$ classes and put
$`Y^*=\sum_c T(s_c)^{-1}Y`$, where $`T`$ is the normalized central
action. These inverse translates preserve integrality. To use the
clearing operator, we need $`Y^*`$ orthogonal to $`F_w(Z_1^\perp)`$.
The lemma
`isOrthogonalToFalseLifts_sum_normalizedCentralOp_inv`
gives this transfer for the same $`e_{X-1}`$. Indeed, for
$`v\in F_w(Z_1^\perp)`$, each forward translate remains in the
type image and Hecke kernel, and their sum lies in $`\ker d`$ by
the chosen-level class-sum identity. Thus
$`\langle v,Y^*\rangle=\langle\sum_c T(s_c)v,Y\rangle=0`$.
[Trivial stabilizers](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L500-L512) · [Transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L191-L260)

The central operators fix $`\phi`$, and their adjoints are their
inverses, so $`P_1Y^*=H_1P_1Y`$. Pair the cleared projection
$`\mu P_1Y^*`$ with $`X`$. Self-adjointness of $`P_1`$ gives

```math
|\mu|_\iota\,|H_1|_\iota\,|\langle P_1X,P_1Y\rangle|_\iota\le1,
\qquad
|\langle P_1X,P_1Y\rangle|_\iota
 \le\ell^{\beta_\ell+v_\ell(H_1)}.
```

In logarithms the allowance is $`(\beta_\ell+v_\ell(H_1))\log\ell`$.
The same allowance applies to each coefficient identification over
$`\ell`$, so the global sum charges that rational prime once.
[Central translates and class sum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L239-L312) · [Pairing bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L315-L344)
· [Liu, Theorem 45.2 and Lemma 45.3](https://hexagonmath.org/pdf/2611.01236v1#page=447)

## Checks by hand

For the transfer take the standard inner product on $`\mathbb C^3`$,
the lift line $`\mathbb C(1,0,0)`$, and descent
$`d(a,b,c)=(a,b)`$. Let the type image and Hecke kernel both be the
whole space. The input false-lift space is then the third coordinate
axis. The output false-lift space is the second and third coordinate
plane. The vector $`Y=(1,1,0)`$ passes the input test and pairs to
$`1`$ with $`(0,1,0)`$ in the output test. With central operators
$`1`$ and $`T=\operatorname{diag}(1,-1,1)`$, the inverse class sum
is $`Y+T^{-1}Y=(2,0,0)`$. It passes the output test, and its lift
coordinate is twice the original one.

For the determinant take a two-dimensional model at $`\ell=2`$,
source rank $`3`$, and allowance $`\beta_2=2`$. The integral
combination with coefficients $`1,1`$ of $`\operatorname{diag}(64,0)`$
and $`\operatorname{diag}(0,64)`$ has both eigenvalues of norm $`2^{-6}`$.
For eligible inputs $`2^{-6}\mathbb Z_2^2`$, it lands in
$`\mathbb Z_2^2`$. Its determinant norm is $`2^{-12}`$, exactly
$`2^{-2\cdot3\cdot2}`$. Omitting dimension would demand $`2^{-6}`$.
Omitting source rank would demand $`2^{-4}`$. Both lower bounds fail
on this model.

For the line take $`\mu=4`$, $`H_1=2`$ and a projected pairing $`1/8`$ at $`2`$.
The cleared class sum gives $`4\cdot2\cdot(1/8)=1`$.
The original pairing has norm $`8=2^{2+1}`$. Dropping the class count
would demand norm at most $`4`$. These checks use exact arithmetic
and model the deductions from the bounds.

The imported inputs are the base-datum and lattice-transfer theorems,
the auxiliary-place and root-chain theorems, the Ribet coefficient
estimate and top-coefficient transfer, the local Gram integrality,
and the central-action lemma. The note supplies the construction and
both deductions from those inputs. It awaits independent review.
