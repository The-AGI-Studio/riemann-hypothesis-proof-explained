# From a Schur entry to a product of minors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This is row 15 of the
local derivative audit (earlier editorial record).
A Schur entry is one coefficient in the expansion of a filled product
of minors. A suitably chosen integral direction makes the derivative
along that product at least as large as the entry in $`p`$-adic norm.
The target filling stays fixed, so its charge carries over to the entry.
[Liu, Proposition 12.13][liu-entry]

## Statement and inputs

Let $`\mathcal O`$ be the valuation ring of $`\mathbb C_p`$, with maximal
ideal $`\mathfrak m=\{x:|x|_p<1\}`$ and residue field $`k=\mathcal O/\mathfrak m`$.
Write $`v_p(p)=1`$ and $`v_p(0)=+\infty`$. Let $`\Phi`$ be the finite set of
places. At each place let $`z_\tau`$ be a matrix of variables with $`N`$
target rows and $`m`$ source columns. A direction array $`y_\tau`$ has
$`m`$ rows and at least $`\max(m,N-1)`$ columns. Only finitely many
columns are needed. Any extra columns in an infinite array can be set
to zero. A minor associated with a filled column of height $`h`$ uses
those filled rows and the first $`h`$ matrix columns in that order.

| Input | Where it enters |
| --- | --- |
| At each place, $`\kappa_\tau(h)`$ counts diagram columns of height $`h`$. The target uses $`h<N`$, the source uses $`h<m`$, and $`m\le N`$. Require $`\kappa_\tau(h)=0`$ for $`m<h<N`$. | This is rank fit. It leaves height $`m`$ as the only possible extra height when $`m<N`$. Empty minors equal $`1`$, including the determinant at rank zero. [Rank fit and determinant conventions][formal-ranks] |
| The lower-rank products $`b_i(Y)`$ of standard fillings form an integral basis and stay independent over $`k`$. | Apply [row 14](local-derivative-schur-basis.md) to the heights $`h<m`$ and take products over places. The same two properties hold for the formally chosen basis. [Formal basis][formal-basis] · [Liu, Appendix B.11][liu-basis] |
| $`F`$ is any formal series in the entries of $`z`$ over $`\mathbb C_p`$. | A polynomial $`Q(z)`$ acts by ordinary differentiation $`J_F(Q)=(Q(\partial_z)F)(0)`$. Each term uses only one coefficient of $`F`$, multiplied by its multi-index factorial, so $`J_F`$ is a well-defined linear functional. [Ordinary jet convention][formal-jet] |

Fix a target standard filling $`i'`$ and a source standard filling
$`i`$. Let $`P_{i',y}(z)`$ be the product of the target minors on the
rows of $`i'`$, formed in $`z_\tau y_\tau`$. Define $`\Delta(Y)`$ as the
product over places of $`\det(Y_{\tau,[m]})^{d_\tau}`$, where $`Y_{\tau,[m]}`$
uses all source rows in their chosen order and the first $`m`$ columns, and

```math
d_\tau=
 \begin{cases}
   \kappa_\tau(m), & m<N,\\
   0,              & m=N .
 \end{cases}
```

Use the same row order in the source basis and in this determinant.
The polynomial Schur entries $`S_{i',t}(z)`$ are the coordinates of
$`P_{i',Y}`$ in the family $`b_t(Y)\Delta(Y)`$. Expansion (3) establishes
their existence and uniqueness. The Schur jet in column $`t`$ is
$`\alpha_t=J_F(S_{i',t})`$.
There is an integral $`y`$ with

```math
|J_F(P_{i',y})|_p=\max_t|\alpha_t|_p\ \ge\ |\alpha_i|_p ,
 \qquad v_p(\alpha_i)\ge v_p(J_F(P_{i',y})).
\tag{1}
```

One $`y`$ works for the entire fixed row. Its choice may depend on
$`F`$ and $`i'`$. [Formal product expansion and comparison][formal-compare]

## 1. Where the determinant enters

First use a variable array $`Y`$, keeping $`z`$ independent. For a
target column of height $`h<m`$ filled by the ordered rows $`I`$,
Cauchy–Binet gives

```math
\det\bigl((z_\tau Y_\tau)_{I,[h]}\bigr)
 =\sum_{\substack{A\subseteq\{1,\dots,m\}\\|A|=h}}
   \det\bigl((z_\tau)_{I,A}\bigr)\det\bigl((Y_\tau)_{A,[h]}\bigr).
\tag{2}
```

Both determinants in a summand use the same increasing source order
on $`A`$. To see (2), expand the determinant after writing each row of
the product as a sum of source rows with coefficients from $`z_\tau`$.
A tuple with a repeated source row contributes zero. Gather the
permutations of a set $`A`$; their signed coefficients form the minor
of $`z_\tau`$.

If $`m<N`$ and $`h=m`$, (2) has just the term $`A=\{1,\dots,m\}`$.
It supplies $`\det(Y_{\tau,[m]})`$ once for that filled column. The
product over the $`\kappa_\tau(m)`$ such columns supplies its stated
power. The lower-rank shape uses only heights strictly below $`m`$,
so its basis supplies none of these full-source-height factors.
Rank fit excludes the remaining heights below $`N`$. At equal ranks
both shapes already stop below $`m=N`$, and $`\Delta=1`$. At rank zero
rank fit leaves only empty minors in the target, each equal to $`1`$.

Expand the smaller minors by (2) over all places, and collect the
resulting lower-rank minor products in the row-14 basis by integral
straightening. The determinants of $`z_\tau`$, including those from
the height-$`m`$ columns, stay in the coefficients. This gives

```math
P_{i',Y}(z)=\sum_t S_{i',t}(z)b_t(Y)\Delta(Y),
 \qquad S_{i',t}\in\mathbb Z[z].
\tag{3}
```

The coefficients are unique by independence of the $`b_t`$ over
$`\mathbb Z[z]`$ and cancellation of the common nonzero $`\Delta`$
in the polynomial ring. These are the coordinates of left matrix
substitution on the target product in (3), with target filling
indexing the row and source filling indexing the column. Each term
has $`z`$-degree equal to the number of target boxes, with $`m`$ boxes
for each height-$`m`$ column when $`m<N`$.
[Formal expansion and its weight identity][formal-expansion]

## 2. Choosing the integral directions

For any integral $`y`$, specialize $`Y=y`$ in (3) and apply $`J_F`$.
The direction coefficients are constant with respect to $`z`$. Thus

```math
J_F(P_{i',y})=\sum_t\alpha_t\,b_t(y)\Delta(y).
\tag{4}
```

Each $`b_t\Delta`$ has integral coefficients. The residue
$`\overline\Delta`$ is a nonzero polynomial: the source blocks with
their first $`m`$ columns set to identity all have determinant $`1`$.
If a linear combination of $`\overline{b_t\Delta}`$ vanishes, cancel
$`\overline\Delta`$ in the polynomial ring over $`k`$ and use the
independence of the $`\overline b_t`$. This proves independence after
reduction for the coefficient polynomials in (4).

If every $`\alpha_t=0`$, (4) is zero for all $`y`$. Otherwise choose
$`t_0`$ maximizing $`|\alpha_t|_p`$ in the finite row, and put

```math
H(Y)=\sum_t (\alpha_t/\alpha_{t_0})b_t(Y)\Delta(Y).
```

The ratios are integral and the $`t_0`$ ratio is $`1`$, so the
reduction $`\overline H`$ is nonzero. The residue field of
$`\mathbb C_p`$ is algebraically closed and hence infinite. One way to
see the first fact is to lift a monic polynomial from the residue field
to $`\mathcal O`$. A root in the algebraically closed field
$`\mathbb C_p`$ is integral: if its norm exceeded $`1`$, its leading
power would strictly dominate every other term. Reducing that root
gives a root of the original polynomial.

A nonzero polynomial over an infinite field has a nonzero value.
In one variable it has finitely many roots. In several variables,
choose values of all but the last variable making a nonzero
coefficient of the last variable nonzero, by induction, and then
choose the last value. A nonzero constant, including the case
of no variables, already has a nonzero value. Lift the chosen
residues to $`y`$ in $`\mathcal O`$. Reduction commutes with
evaluation, so $`H(y)`$ has norm $`1`$. Equation (4) then gives
$`|J_F(P_{i',y})|_p=|\alpha_{t_0}|_p`$.
At every integral $`y`$ the right side of (4) has norm at most that
maximum, by integrality and the ultrametric inequality. This proves
(1). [Formal residue-field argument][formal-eval]

## 3. The charge in the preceding estimate

For the normal form and the charged hypotheses of
[row 13](local-derivative-charged-count.md), let $`A=|w|_{i'}`$ be its
sum over the boxes of the target filling. Let $`B,B^\circ`$ be its
original and erased box counts and $`f=\#\Phi`$. Row 13 holds for
every integral direction with this target filling, so (1) gives

```math
v_p(\alpha_i)+A\ \ge\
 D_p(\kappa^\circ)+\gamma_p(B-B^\circ)
       -fN^3\bigl(1+\log_p\max(B,1)\bigr).
\tag{5}
```

The direction in (1) uses the same filled rows $`i'`$ and ordered
charge tests. In particular a height-$`m`$ column with
$`m<N`$ still has all its boxes in the target count. Its source
determinant in (3) has already been included in (4). The separate
determinants from changing directions in row 13 were accounted for
inside that estimate. When $`B=0`$, the degree-zero jet is $`F(0)`$
and $`A=0`$.

The [reviewed jet chapter](a-jet-divisibility.md#4-from-products-of-minors-to-a-schur-entry)
writes the family of direction coefficients in its equation (5)
as $`b_t(y)`$. Equation (3) here unpacks that family as the lower-rank
basis product times the fixed determinant power. The argument works
with the explicit standard fillings, and it also works directly with
the formal family of fillings using its own integral basis properties.
In the latter case row 13 applies to each chosen target filling
individually. This uses no identification of indices between the two
families. [Liu, Theorem 13.21][liu-jets]

## 4. Exact checks

**Rank change.** Take one place, $`m=2`$, $`N=3`$ and target columns
of heights two and one, filled by $`(1,2)`$ and $`(1)`$. Write the
first two rows of $`z`$ as $`(a,b),(c,d)`$ and write
$`Y=\left(\begin{smallmatrix}x&s\\ u&t\end{smallmatrix}\right)`$.
Direct multiplication gives

```math
P_{i',Y}=(ad-bc)(xt-us)(ax+bu).
```

The lower-rank basis is $`x,u`$, and $`\Delta=xt-us`$.
Take $`F=a^2d`$ and $`y=\operatorname{diag}(2,1)`$ at $`p=3`$.
The two Schur jets are $`2,0`$ by ordinary differentiation. The direct
minor jet is $`8`$. Omitting $`\Delta`$ gives $`4`$ in (4) and
counting it twice gives $`16`$. At $`y=I_2`$ the direct jet is $`2`$,
which attains the maximum norm in (1). The identity evaluation alone
would miss either determinant bookkeeping error.

For a check of the charge, give row $`1`$ charge $`2`$ at height two
and charge $`1`$ at height one, and row $`2`$ charge $`0`$ at both
heights. The target filling above has charge $`2+0+1=3`$ for either
integral direction. Replacing the height-one entry by row $`2`$ gives
charge $`2`$ and a different target filling.

If the source rank were $`1`$ with the same target rank and heights,
rank fit would fail. The two rows of the product in its height-two
minor are scalar multiples of the same source row, giving determinant
zero. That height is outside the rank-change factor at source rank $`1`$.

**Equal ranks and empty degree.** With $`m=N=2`$, take one height-one
column filled by row $`1`$. The expression is $`ax+bu`$, including
when the input diagram has a recorded height-two column, which is
outside both basis shapes. With $`F=a`$ and $`x=2,u=0`$, the jet is
$`2`$ and the maximum source jet norm is $`1`$ at $`p=3`$.
With $`F`$ constant all those positive-degree jets are zero.
For an empty shape the sole basis polynomial and Schur entry are
both $`1`$, and $`F=7`$ gives both jets equal to $`7`$.

**Why the residue field must be infinite for this argument.** Work at
$`p=3`$ with equal ranks $`2`$ and four height-one columns, all
filled by target row $`1`$. Then $`P_{i',Y}=(ax+bu)^4`$.
For $`F=(a^3b-ab^3)/24`$, ordinary differentiation yields
$`J_F(P_{i',Y})=x^3u-xu^3`$: each contributing monomial has the
coefficient $`4`$ from the fourth power and factorial $`3!\,1!=6`$.
The two nonzero Schur jets are $`1,-1`$. If directions were confined
to $`\mathbb Z_3`$, the reduction of the jet would vanish at every
residue pair in $`\mathbb F_3^2`$, despite being a nonzero polynomial.
Over $`\mathbb F_9=\mathbb F_3[\eta]/(\eta^2+1)`$, choose
$`(\bar x,\bar u)=(\eta,1)`$. Then $`\eta^3-\eta=\eta\ne0`$.
Lifting these residues to $`\mathcal O`$ detects the unit jet.

[liu-entry]: https://hexagonmath.org/pdf/2611.01236v1#page=57
[liu-basis]: https://hexagonmath.org/pdf/2611.01236v1#page=466
[liu-jets]: https://hexagonmath.org/pdf/2611.01236v1#page=67
[formal-ranks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Basic.lean#L198-L239
[formal-basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L91-L155
[formal-jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Basic.lean#L277-L292
[formal-expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L493-L525
[formal-compare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L765-L825
[formal-eval]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L727-L763
