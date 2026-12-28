# The lower chain as a finite sum

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The integral at each stage of the composite lift uses the Haar measure for which its
specified level has volume one. On the rational quotient this gives a class of mass
$`1/|\Gamma\cap gKg^{-1}|`$. We will compute this mass by counting the classes at a
finer level, then show why the actual levels make every denominator one. The result
is the finite sum used to pass from a bound on one kernel to a bound on the whole chain.
[Liu, Propositions 16.1–16.2 and Lemma 16.3][liu-trace] · [Liu, Proposition 19.3][liu-gauge]

## The spaces and the measures

Use the field, ranks and chosen places of [step 02][construction]. Put
$`G_j=U(X_j)(\mathbb A_f)`$, $`\Gamma_j=U(X_j)(\mathbb Q)`$, and let
$`V_j`$ be the coefficient Weyl module of stage $`j`$. The $`X_j`$ are standard
definite hermitian spaces of ranks $`n_j`$, with $`1\le n_j\le n_m`$ for $`j\le m`$.
The source is an algebraic form $`\varphi`$ of level $`K_0`$ on $`X_0`$.
For the remainder of the trace, $`K_j`$ denotes the actual level on $`X_j`$ and
$`K_j^\circ`$ the full integral level on $`X_j`$. The group $`K_j`$ consists of the
elements of $`K_j^\circ`$ that reduce to identity at the chosen places over
$`p_0,p_1`$ and whose last row reduces to the last row of identity modulo
$`\pi_N`$. It contains the principal subgroup of level $`\pi_M\pi_N`$.
In particular it is compact and open. The finite class-set theorem for definite
unitary groups supplies finiteness of $`\Gamma_j\backslash G_j/K_j`$. Every
double coset then has a compact representative patch, and the union of the
finitely many patches covers $`\Gamma_j\backslash G_j`$.
[Stage level][stage-level] · [Definite class finiteness][class-finiteness] ·
[Liu, §§16.1 and 16.3][liu-upper]

Fix finite Haar measures $`\mu_j^\circ,\mu_j`$ with
$`\mu_j^\circ(K_j^\circ)=1`$ and $`\mu_j(K_j)=1`$. Thus
$`\mu_j=[K_j^\circ:K_j]\mu_j^\circ`$, also on the quotient, where the
rational subgroup has counting measure. These unitary groups are unimodular.
On each quotient we use the measure induced from $`\mu_j`$ and rational counting,
and we keep it fixed at every refinement. The real compact integrations are
already in the kernel map. In the $`X`$-chain the kernel from $`V_j`$ to
$`V_{j+1}`$ has finite datum space $`S_j`$, action $`\omega_j`$, and a linear map
$`\operatorname{jet}_j:S_j\to\operatorname{Hom}(V_j,V_{j+1})`$. Its two
characters are the corresponding rank twists of $`\mu_{j+1}^0\vartheta^{j+1}`$,
and the jet scale is $`\pi_M`$ times the period jet scale. Define the edge map

```math
A_j(x;a,b)=\operatorname{jet}_j\bigl(\omega_j(a,b)\Phi_{x,j}\bigr).
```

It sends the value at $`a`$ on $`X_j`$ to the next fibre at $`b`$ on $`X_{j+1}`$.
We use the kernel construction's rational equivariance in both arguments and
smoothness in the finite variables. Rational equivariance cancels the incoming
and outgoing coefficient actions at each integrated stage. The right action
on forms is $`R(k)\varphi(a)=\varphi(ak)`$; in this convention moving the
input and datum by $`k_j`$, and the target datum by $`k_{j+1}`$, moves the
output by $`k_{j+1}`$.
[Kernel and scale][upper-kernel] · [Single-lift integral][single-lift] ·
[Chain equivariance and linearity][chain-action] ·
[Liu, Proposition 16.1(a)–(b)][liu-chain]

The two uses of the word “level” in the comparison can be tracked as follows.

| Operation | Measure and level | Effect |
| --- | --- | --- |
| One finite $`X`$-integration, $`j<m`$ | $`\mu_j(K_j)=1`$ | The original class through $`a`$ has mass $`1/\vert H_j(a)\vert `$. |
| The same integration at a common refinement $`J_j\subseteq K_j`$ | The same $`\mu_j`$, with $`\mu_j(J_j)=[K_j:J_j]^{-1}`$ | Each refined class has that volume divided by its own stabilizer order. |
| Forward $`Y_j`$-lift in the period comparison | Integral-level Haar with volume one, multiplied in the lift by the index of its source level on $`Y_j`$ | This is the source-level volume-one normalization on the $`Y`$-side. |
| Reverse, conjugate $`Y`$-arrow in the period pairing | Transpose the same scaled lift under the fixed integral-level pairings | The forward source index travels with the transpose. |
| Terminal $`X_m`$-value and restriction to $`Y_m`$ | Fixed $`a_m=g_m`$, then evaluation at $`\operatorname{diag}(h,1)`$ for restriction | No terminal quotient mass is inserted into the trace. |

The $`X_j`$-class integral is realized directly as a weighted finite sum in the
pinned source. The following quotient computation identifies its normalization
and gives the common-refinement argument.
[Finite class-integral definition][class-integral] · [The scaled seesaw][seesaw]

## The mass of a class and its refinements

Write $`G,\Gamma,K,\mu`$ for one stage and $`H_a=\Gamma\cap aKa^{-1}`$.
The patch of the rational quotient through $`a`$ is the image of $`aK`$.
Two points of $`aK`$ have the same image precisely when one is the left
translate of the other by $`H_a`$. This action on the points of $`aK`$ is free
by cancellation in $`G`$. In the quotient by $`\Gamma`$, integrating on this
patch is integrating on $`aK`$ divided by $`|H_a|`$. To see the division
directly, periodize the indicator of $`aK`$ by $`\Gamma`$. On the patch,
the periodized indicator takes the value $`|H_a|`$ and has integral $`\mu(K)`$
by the quotient integration formula. Therefore the patch has mass
$`\mu(K)/|H_a|`$.

Let $`J\subseteq K`$ be open and $`d=[K:J]`$. Set
$`A=a^{-1}H_a a\subseteq K`$. The refined classes above $`\Gamma aK`$
are indexed by the $`A`$-orbits on the $`d`$ cosets $`kJ`$. The stabilizer
of $`kJ`$ in $`A`$ is $`A\cap kJk^{-1}`$, a conjugate of the rational
stabilizer of $`akJ`$. A refined class thus has mass

```math
\frac{1}{d\,|A\cap kJk^{-1}|}
=\frac{|A\cdot kJ|}{d\,|A|}.
```

Summing over the orbits gives $`1/|A|=1/|H_a|`$, because their sizes sum
to $`d`$. This argument works for nonnormal $`J`$ and unequal orbit sizes.
Equivalently, the weighted sum at $`J`$ is divided by $`[K:J]`$ to compute
the original $`K`$-normalized integral. [Class sums and refinement][refinement]

For a fixed terminal $`g_m`$, the individual functions to be integrated are
smooth on the right and left rationally invariant as functions of the
integrated variables. Choose, for every $`j<m`$, a subgroup $`J_j\subseteq K_j`$ that fixes all data attached to this variable in the relevant slots, for every $`x`$
in the finite support. At $`j=0`$ the source is already $`K_0`$-invariant.
The datum stabilizers are open by smoothness, and their finite intersection
with $`K_j`$ gives such a $`J_j`$. The product kernel functions then descend
to products of finite $`J_j`$-class sets. Finiteness at $`J_j`$ follows from
finiteness at $`K_j`$ and $`[K_j:J_j]<\infty`$. Every term is integrable:
it has finitely many values on these products and every class mass is finite.
Compositions, coefficient maps and the finite sum over $`x`$ can therefore
pass through the integrals. Fubini here is the rearrangement of finite sums
with the product of these fixed masses.

## Joint invariance and the terminal value

Let $`T=\sum_x L_x\otimes\bigotimes_{j<m}\Phi_{x,j}`$, with $`L_x`$ linear
on $`V_m`$ into a common vector space. For a weak datum $`L_x`$ is
$`\Psi(x)\operatorname{id}`$. Joint invariance means that moving each
$`\Phi_{x,j}`$ by $`\omega_j(b_j,b_{j+1})`$, for
$`b_j\in K_j`$ at $`j<m`$ and $`b_m=1`$, leaves the tensor $`T`$ fixed.
Fix $`\mathbf a=(a_0,\ldots,a_{m-1},g_m)`$ and write

```math
F(\mathbf a)=\sum_x L_x\bigl(
A_{m-1}(x;a_{m-1},g_m)\cdots A_0(x;a_0,a_1)\varphi(a_0)\bigr).
```

The product is multilinear in the data. Moving $`a_j`$ to $`a_jb_j`$
in the whole expression gives the product evaluated on the jointly moved
tensor, by the representation law for every $`\omega_j`$ and
$`\varphi(a_0b_0)=\varphi(a_0)`$. Thus $`F`$ is right $`K_j`$-invariant
in every integrated variable. Individual $`x`$-terms can vary over a
$`K_j`$-class. Rational equivariance gives left invariance under every
$`\Gamma_j`$, so the value of $`F`$ is independent of the class representatives.

Distribute the iterated integrals at the common refinements as above, take
the sum over $`x`$, and apply the orbit-mass calculation to the now constant
sum on each tuple of $`K_j`$-classes. Put
$`\mathcal C_j=\Gamma_j\backslash G_j/K_j`$ and choose a representative
$`a_j(c_j)`$ for each class. The resulting expression for the value at $`g_m`$ is

```math
\sum_{\mathbf c\in\prod_{j<m}\mathcal C_j}
\left(\prod_{j<m}\frac{1}{|\Gamma_j\cap a_j(c_j)K_j a_j(c_j)^{-1}|}\right)
F\bigl(a_0(c_0),\ldots,a_{m-1}(c_{m-1}),g_m\bigr).
\tag{1}
```

In the one-variable proof, first sum in the last integrated variable and
absorb its evaluated kernel into $`L_x`$. The shorter tensor is jointly
invariant for tuples whose last component there is identity, because the
absorbed kernel stays fixed under those tuples. Repeat through the first edge.
This is the order taken by the pinned proof. At length zero the product and
the tuple of integrated classes are empty, and the result is evaluation of
the source. [Joint action][chain-action] · [The finite sum][plain-sum]

## Why the actual $`X`$-levels are free

Let $`\gamma\in\Gamma_j\cap aK_j a^{-1}`$. At every finite place
$`a^{-1}\gamma a`$ is integral. At each chosen place over one fixed $`p_i`$
it is identity on reduction. Consequently
$`u=\operatorname{tr}(\gamma-I)`$ is an algebraic integer in the product
of those distinct prime ideals: the trace is invariant under the local
conjugation at each place. At each complex embedding the standard definite
unitary condition gives $`|\sigma(u)|\le 2n_j`$. If $`u\ne0`$, taking
the absolute field norm yields

```math
p_i^f\le |\operatorname{Norm}_{E/\mathbb Q}(u)|
\le (2n_j)^{2f}.
\tag{2}
```

Here each chosen half over $`p_i`$ has $`f`$ distinct places with residue
field $`\mathbb F_{p_i}`$, and $`[E:\mathbb Q]=2f`$.
The step 02 size slot gives

```math
(8n_m)^2
\le 64\cdot35^2x^{11}
< b^{10}
\le p_i.
```

The strict middle comparison uses $`n_m\le35x^{11/2}`$,
$`b\ge x^{10^{12}}`$, and the large-$`x`$ range of step 02.
This contradicts (2), even in rank at most $`4n_m`$ with identity reduction
at the chosen places over just one $`p_i`$.
Now $`u=0`$, so at one complex embedding
$`\operatorname{tr}((\gamma-I)^*(\gamma-I)) =2n_j-2\operatorname{Re}\operatorname{tr}\gamma=0`$.
The left side is the sum of squares of the absolute values of the entries of
$`\gamma-I`$, hence $`\gamma=I`$ at that embedding and over $`E`$.
In particular for each $`j<m`$ the actual $`K_j`$ is inside the chosen
level in rank $`n_j\le n_m\le 2n_m`$, so (1) has all class factors
equal to one. The extra last-row condition restricts the group further.
[Step 02 size use][size-inventory] · [Chosen-level proof][chosen-free] ·
[Actual chain application][actual-trace]

There is also an integral-level statement. For any $`K\subseteq K^\circ`$
in rank $`n\le2n_m`$, conjugate its stabilizer at $`a`$ by $`a^{-1}`$, then
reduce into $`\prod_{w\mid\pi_M}\mathrm{GL}_n(\mathbb F_w)`$. The kernel
consists of rational elements whose conjugates satisfy the chosen-level
conditions. The calculation above makes that kernel trivial. The resulting
injection, followed by the block diagonal embedding
$`\mathrm{GL}_n\hookrightarrow\mathrm{GL}_{rt}`$, gives

```math
|H_a|\ \mid\ G_{\mathrm{ord}}
=\prod_{w\mid\pi_M}|\mathrm{GL}_{rt}(\mathbb F_w)|.
\tag{3}
```

Here $`2n_m\le rt`$ is the rank comparison in the pinned construction.
For example $`rt=5r^2\ge5x^{10}`$ while $`2n_m\le70x^{11/2}`$.
Counting all matrices gives
$`\log G_{\mathrm{ord}}\le f(rt)^2\log M\le x^{32}`$.
For that last step use the sharper degree comparison from 02:
$`f=\varphi(q_0)D_s\le\varphi(q_0)x^{23/2}\le x^{47/4}`$ for
fixed $`q_0`$ and large $`x`$. Also $`r\le3x^5,\ t=5r`$,
$`\log M\le22\log b`$, and $`\log b\le x^{1/100}`$. Their product
is at most $`44550x^{3176/100}\le x^{32}`$ in this range.
Equation (3) bounds denominators for general integral levels. The chosen
level's equality $`|H_a|=1`$ is the condition used to make (1) unweighted.
[Integral-level stabilizer][integral-stabilizer] · [Group order estimate][group-order] ·
[Size inputs][size-inventory]

## The $`Y`$-arrows, the character and the gluing seam

The $`Y`$-chain in the period comparison is $`Y_0\to\cdots\to Y_m`$.
On its edge $`j+1`$ the joint harmonic and the finite point datum together
give the arrow from the type of $`Y_j`$ to the type of $`Y_{j+1}`$. The
same datum with the swapped Weil representation gives the arrow from the
conjugate type of $`Y_{j+1}`$ to the conjugate type of $`Y_j`$.
The corresponding-weight edge theorem gives both assertions. The forward lift
is the theta lift times the index of its source level in the integral level.
With fixed integral-level pairings, transposing that lift keeps this same
factor and reverses the variables in the kernel pairing. This is the arrow
and scaling used to descend the periods in the scaled seesaw.
[Both arrows and the source index][arrows] · [Liu, Proposition 16.9][liu-character] ·
[The scaled seesaw][seesaw]

At each level place $`w`$ (the chosen places and the twist places), let a
target reduction $`g_w`$ be block upper triangular with $`A_w`$ its
initial block on $`Y_j`$, $`D_w`$ its new diagonal block, and
$`\mathbf i:Y_j\hookrightarrow Y_{j+1}`$ the inclusion. Then
$`g_w\mathbf i=\mathbf iA_w`$, and $`\det g_w=\det A_w\det D_w`$.
The reductions $`A_w`$ are invertible and can be lifted together to an
integral source element by surjectivity of split-place reduction. Apply
the point-datum action at the pair of reductions $`A_w,g_w`$.
In the finite Weil action the matrix argument is transformed as
$`T\mapsto g_w^{-1}TA_w`$, which fixes $`\mathbf i`$,
leaving the scalar from the tame Weil action
$`\prod_w\psi_{j,w}(\det g_w)/\psi_{j,w}(\det A_w)`$.
Multiplicativity reduces this to $`\prod_w\psi_{j,w}(\det D_w)`$.
Iterating carries the principal action of the initial block $`s`$ on
$`Y_0`$ at the chosen places and multiplies by
$`\prod_w\prod_{j<m}\psi_{j,w}(\det g_w^{(j+1)})`$, where
$`g_w^{(j+1)}`$ is the successive added block. On the terminal
level the chosen-place reductions are identity, so $`s=1`$.
[Point-datum action][point-character] · [One-edge character law][edge-character] ·
[Induction and terminal level][lower-character]

In the upper comparison the glued lattice uses the last row divided by
$`\pi_N`$ and the last column divided by $`\bar\pi_N`$ on the odd strings.
For $`h\in K_j`$, the last row of $`h-I`$ is divisible by $`\pi_N`$,
as is the last row of $`h^{-1}-I`$ because $`K_j`$ is a group.
Unitarity gives $`h=(h^{-1})^*`$, hence the last column condition at
the conjugate half. The halves are disjoint and one divisor is a unit at
each place, including on the doubly scaled entry. The even strings use the
integral frame; at the chosen places the two factors dividing $`N`$ are
units, so conjugation by the integral frame preserves identity reduction
there. This is the level calculation used at the seesaw cut.
[Glued-level inclusion][glued-level]

Write $`q=\operatorname{Norm}Q(\vartheta)`$. For an original chain datum,
$`x`$ in the support vanishes away from $`Mq`$. Since $`N\nmid Mq`$, it
vanishes at both places in every conjugate pair above $`N`$. Gluing adds a
tuple $`c(y)`$ supported above $`N`$. It has an even-edge last column
$`-y_i/N`$ at the selected places and its conjugate last row on the
odd edge at their conjugates. The Heisenberg cocycle on these successive
translations is one by disjoint support at every place. Thus the glued
tensor is the sum of the plain tensors of $`x+c(y)`$, with one copy of
$`\Psi(x)`$ for every $`y`$. The count is $`N^{f\sum_{i<m/2} n_{2i+1}}`$.
Regroup equal $`z=x+c(y)`$ into
$`\Psi'(z)=\sum_{x+c(y)=z}\Psi(x)`$; in particular no averaging
factor arises. Coefficients retain integrality away from $`q`$, and the
translated arguments obey the admissible condition away from $`qN`$
(the pinned multiplier is $`\bar\pi_M`$). If $`Q=\varnothing`$, the
bound $`\exp(x^{60})`$ for the conjugate coefficient mass follows from

```math
3fmn_m^2\log M+fmn_m\log N<x^{60}.
```

For instance $`m\le2\sqrt x,\ f\le x^{12},\ n_m\le35x^{11/2}`$,
$`\log M\le22\log b,\ \log N\le30m\log b,\ 5\log b\le m`$
bound the two terms by $`64680x^{24}`$ and $`1680x^{19}`$,
within $`x^{60}`$ in the large-$`x`$ range of step 02.
The two tensors are equal and share joint invariance, so one $`\Psi'`$
works for every source form, before and after the same restriction to $`Y_m`$.
[Schrödinger gluing input][gluing] · [Regrouping and uniform map][glue-expansion] ·
[Step 02 coefficient budget][size-inventory]

## The trace used in divisibility

For a fixed $`p`$-adic embedding and a weak datum with $`p\nmid Nq`$,
each $`\Psi'(x)`$ has absolute value at most one. A common operator $`t_j`$
on the $`j`$-th datum may be inserted if it commutes with the corresponding left and right
level actions on the supported data. Applying the tensor of the $`t_j`$
to the original invariance identity proves invariance of the changed
tensor. Suppose every changed datum raises the gauge at $`a_jd_j`$
to the gauge at $`a_{j+1}d_{j+1}`$ by at most $`p^{r_j}`$, for
all finite point pairs and input vectors. If the source gauge is at most
one at base $`d_0`$, each product in the unweighted (1) has gauge at most
$`\prod_{j<m}p^{r_j}=p^{\sum_{j<m}r_j}`$ at $`g_md_m`$. The ultrametric
inequality retains that bound through both sums, without any class-count
factor. The exponents $`r_j`$ may be negative. For base one and
$`p\ne N`$, restriction evaluates at $`\operatorname{diag}(h,1)`$
and applies the integral branching matrix and a scalar of norm one:
every read conjugate of $`\pi_N`$ is a unit because
$`\pi_N\bar\pi_N=N`$. Branching intertwines $`\operatorname{diag}(g,1)`$
with $`g`$, so this gives the same gauge bound on $`Y_m`$.
[Changed-data and gauge bound][gauge-chain] · [Restriction][restriction]

This is the form of the trace assumed in the [marked transfer][marked].
There $`d_j=1`$, each stage operator $`t_j`$ is independent of the supported
index, and $`p\nmid Nq`$. Each class tuple contributes once with its
coefficient $`\Psi'(x)`$. No level index, terminal measure, class count
or stabilizer denominator enters its $`p`$-adic bound. The same formula
supplies the gauge leg of the composite divisibility theorem for the
off-$`N`$ cases when their respective one-stage bounds are inserted.
The integral source submodule, its uniformity across the twists, and the
colength bound need the separate lattice deductions. The $`p=N`$ case
uses the distinct direct-lift and lattice comparison.
[Liu, Theorem 19.13][liu-divisor] · [Divisibility inputs and quantifiers][divisor] ·
[Level-prime calculation][level-prime]

| What is needed | Where it enters the deduction |
| --- | --- |
| Definite rational quotient, compact open $`K_j`$, and a smooth kernel | Each finer class set is finite. The common refinement preserves the original $`\mu_j`$ and gives absolute integrability for the product. |
| $`f`$ degree-one chosen places over each $`p_i`$, $`[E:\mathbb Q]=2f`$, $`p_i>(8n_m)^2`$, and $`K_j`$ in the chosen level for every $`j<m`$ | The trace-norm argument removes all the rational stabilizer factors in (1). |
| Source of level $`K_0`$, joint invariance and $`b_m=1`$ | The full weighted-datum sum, evaluated with endpoint fixed, descends at the original levels. |
| $`p\nmid Nq`$, a common commuting operator in each factor, and uniform bounds for each supported datum | The transformed trace gives a gauge bound for all terminal points. |
| $`N\nmid Mq`$, the two conjugate halves of gluing, and one regrouped datum | The same normalized trace applies to the glued composite off $`N`$ on the whole source space. |
| Integral branching and the norm relation $`\pi_N\bar\pi_N=N`$ | Evaluation at $`\operatorname{diag}(h,1)`$ gives the same base-one gauge bound after restriction for $`p\ne N`$. |

## A finite calculation with a stabilizer

Use $`G=K=\mathbb Z/4\mathbb Z`$, with each point of mass $`1/4`$.
The two summands $`1+(-1)^a`$ and $`1-(-1)^a`$ move under $`K`$
and their sum is always 2. Both are left invariant under the even subgroup.

| Rational subgroup and refinement | Refined orbits | Class masses | Integral of the sum |
| --- | --- | --- | --- |
| $`\Gamma=\{0\}`$, $`J=\{0\}`$ | Four singleton orbits on $`K/J`$ | $`1/4`$ each | $`2`$ |
| $`\Gamma=\{0,2\}`$, $`J=\{0\}`$ | Two orbits of size two | $`1/4`$ each | $`1`$ |
| $`\Gamma=\{0,2\}`$, $`J=\Gamma`$ | Two singleton orbits | $`1/(2\cdot2)`$ each | $`1`$ |
| $`\Gamma=\{0,2\}`$, unrefined $`K`$ | One orbit on $`K/K`$ | $`1/2`$ | $`1`$ |

Dropping the stabilizer factor in either of the last two rows gives the
wrong answer $`2`$. Renormalizing $`J=\{0\}`$ separately gives $`8`$
in the first row and $`4`$ in the second. Keeping only one summand and
treating it as invariant gives either $`0`$ or $`2`$ at a representative,
although its quotient integral in the free row is $`1`$.
For the arithmetic risk of a stabilizer, on the last row take a constant
integral integrand $`1`$ and read in $`\mathbb Q_2`$. The correct value
is $`1/2`$, of valuation $`-1`$. Replacing the class mass by one would
incorrectly claim integrality. These are finite models of the measure
calculation. [Executable rational control][control]

[construction]: milestone-02-field-places-levels.md
[size-inventory]: milestone-02-size-consumer-inventory-20261201.md
[seesaw]: scaled-seesaw-identity.md
[marked]: marked-hecke-transfer.md
[gluing]: schrodinger-gluing.md
[level-prime]: level-prime-colength-and-gauge.md
[control]: ../calculations/reading/check_lower_chain_trace.py
[liu-chain]: https://hexagonmath.org/pdf/2611.01236v1#page=89
[liu-trace]: https://hexagonmath.org/pdf/2611.01236v1#page=90
[liu-upper]: https://hexagonmath.org/pdf/2611.01236v1#page=93
[liu-character]: https://hexagonmath.org/pdf/2611.01236v1#page=95
[liu-gauge]: https://hexagonmath.org/pdf/2611.01236v1#page=124
[liu-divisor]: https://hexagonmath.org/pdf/2611.01236v1#page=135
[stage-level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L621-L649
[class-finiteness]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Reduction/DefiniteClassSums.lean#L172-L190
[class-integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/ClassSums.lean#L68-L87
[upper-kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L822-L863
[single-lift]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L158-L198
[chain-action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L75-L181
[refinement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/ClassSums.lean#L268-L342
[plain-sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L218-L277
[chosen-free]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L514-L541
[actual-trace]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L149-L166
[integral-stabilizer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L543-L565
[group-order]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L603-L624
[arrows]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L88-L123
[point-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Rows.lean#L388-L425
[edge-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L202-L233
[lower-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L243-L398
[glued-level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/GluedLevel.lean#L99-L151
[glue-expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L316-L384
[gauge-chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L208-L267
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L288-L353
[divisor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L402-L429
