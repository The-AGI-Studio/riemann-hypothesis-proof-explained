# An integral basis for products of minors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This is row 14 of the
local derivative audit (earlier editorial record).
The local Schur estimate needs to know that a nonzero linear combination
of basis polynomials can still be detected after reducing coefficients.
An integral basis that stays independent over every residue field
supplies that fact.

## Statement and hypotheses

| Input | Where it enters |
| --- | --- |
| A finite ordered alphabet of $`m`$ matrix rows and a fixed shape with column heights $`h_1\ge\cdots\ge h_c`$, each $`0<h_j<m`$ | The heights fix all the minors and the length of each row of a filling. Full-height factors belong to the later rank-change argument. Height zero contributes the empty minor $`1`$. |
| A commutative ring $`R`$ and an array $`X=(x_{a,j})`$ of indeterminates in these rows, with at least $`h_1`$ columns if the shape is nonempty | The determinants and the alternating relation are polynomial identities with integer coefficients and can be read over $`R`$. |
| Each minor uses the first $`h`$ matrix columns for its height $`h`$ | This gives the diagonal leading term and lets the shorter determinant in the shuffle use a projection of the longer row vector. |

A filling $`T`$ assigns an alphabet entry to each box of the shape.
For a column of height $`h`$ with entries $`a_1,\ldots,a_h`$ from top
to bottom, write
$`[a_1,\ldots,a_h]=\det(x_{a_i,j})_{1\le i,j\le h}`$, and let $`b_T`$
be the product of these minors. Say the filling is standard if entries
increase strictly down each column and weakly along each row from left
to right.

The polynomials $`b_T`$ of standard fillings are an $`R`$-basis of the
$`R`$-span of all the minor products of this shape. An empty shape has
basis $`\{1\}`$. Products of these bases at finitely many places in
separate variables also give a basis of the corresponding span.
Each of these basis families stays linearly independent over any
residue field on reducing its integer coefficients.
[Liu, Appendix B.11, PDF page 466][liu-schur]

The pinned formal source chooses a family of fillings abstractly and
proves that it spans all minor products and stays independent over
every commutative ring. The following proof gives the same basis
properties for the explicit standard fillings used in Liu's account.
It makes no identification of the two index sets. The formal source
also proves the character formula, which the local argument here
does not need. [Chosen basis and formal properties][formal-basis]
· [Existence of the formal minor family][formal-existence]

## Independence from the diagonal term

Order the variables by matrix column, beginning with column one, and
within a matrix column give earlier alphabet entries priority. Compare
monomials lexicographically by their exponent lists in that variable
order. For $`a_1<\cdots<a_h`$, the diagonal term of
$`[a_1,\ldots,a_h]`$ is the unique largest term. Indeed, the largest
choice for the column-one entry is row $`a_1`$. After that row and
column are removed, the same comparison chooses $`a_2`$ in column two,
and so on. The coefficient of the term is $`1`$.

A product has the product of these terms as its unique largest monomial,
also with coefficient $`1`$. Lexicographic order is compatible with
multiplication, so using any lesser term in any factor gives a lesser
product. In that largest monomial the exponent of $`x_{a,j}`$ counts
the occurrences of $`a`$ in row $`j`$ of the filling. Each row is weakly
increasing, so those counts recover its entire sequence. The shape
fixes where the sequences fit. Two different standard fillings therefore
have different largest monomials.

In a nonzero proposed relation, choose the largest of the leading
monomials among terms with nonzero coefficients. Its coefficient is
exactly the corresponding scalar. This rules out the relation over
any $`R`$, even when $`R`$ has zero divisors. In particular the leading
coefficient $`1`$ survives reduction in every characteristic.

## Spanning from an alternating relation

Sort the entries within each column, moving the sign into the scalar.
A repeated entry gives a zero determinant. If the resulting filling
has an unsorted row, two adjacent columns have strictly increasing
entries $`a_1<\cdots<a_r`$ and $`b_1<\cdots<b_s`$, with $`r\ge s`$
and $`a_k>b_k`$ for some $`k\le s`$.
Fix $`a_1,\ldots,a_{k-1}`$ in the left column and
$`b_{k+1},\ldots,b_s`$ in the right. The remaining ordered list is

```math
L=(a_k,\ldots,a_r,\ b_1,\ldots,b_k),
```

of length $`r+1`$. For a subset $`I`$ of its positions of size
$`r-k+1`$, place its entries $`L_I`$ in their original order after
the fixed left prefix. Put the complement $`L_{I^c}`$ in original
order before the right suffix. Let $`\epsilon_I`$ be the sign of
the permutation listing $`I`$ and then $`I^c`$, each in increasing
order. Then

```math
\sum_I \epsilon_I\,
 [a_1,\ldots,a_{k-1},L_I]\,
 [L_{I^c},b_{k+1},\ldots,b_s]=0. \tag{1}
```

To prove (1), treat the $`r+1`$ entries of $`L`$ as row vectors of
length $`r`$, projecting to the first $`s`$ coordinates in the right
determinant. The sum is multilinear in these vectors. If two are
equal, terms assigning them to the same determinant vanish. Terms
assigning them to opposite determinants cancel in pairs by exchanging
their positions in the assignment. To track the sign, exchange the
two positions in the shuffle and restore increasing order inside
each sublist. The signs of those internal reorderings are absorbed
by the determinants, leaving the minus sign of the exchange. Thus
the sum is alternating. Expanding its $`r+1`$ vectors in the
$`r`$ coordinate basis vectors gives only terms with a repeated
basis vector. The sum is zero. This proof uses no division, including
in characteristic two.

The original product appears in (1) with sign $`+1`$ from the
identity allocation. Every other allocation replaces at least one
entry of the left suffix by an entry among $`b_1,\ldots,b_k`$.
All the replaced entries are at least $`a_k>b_k`$, and every
incoming entry is at most $`b_k`$. Thus in every nonzero term the sum
of the alphabet positions in the left column strictly decreases.
Sorting those columns again preserves their sums and just accounts
for determinant signs. Earlier columns of the whole filling stay fixed,
so the ordered list of column sums strictly decreases in lexicographic
order. There are finitely many fillings of this shape. Solving (1)
for the original product and iterating therefore ends at standard
products, with integral coefficients throughout.

At finitely many places, expand each factor using the one-place proof.
The sum is a linear combination of products of standard factors.
Use a single lexicographic variable order, grouping each place's
variables consecutively. The separate lists of leading exponents
recover the separate standard fillings. The same leading coefficient
argument then proves independence over $`R`$. An empty place set
gives the single product $`1`$.
[Formal independence for the product of places][formal-product]

## Worked calculation

Use rows $`1,2,3`$, with column heights $`2,1`$, and the nonstandard
filling with left column $`(2,3)`$ and right column $`(1)`$.
The violating row is $`k=1`$. Formula (1) reads

```math
[2,3][1]=[1,3][2]-[1,2][3].
```

Both terms on the right are standard. At the two matrix columns
$`(1,2,3)^{\mathsf T}`$ and $`(5,7,11)^{\mathsf T}`$, the minors
$`[2,3],[1,3],[1,2]`$ are $`1,-4,-3`$, respectively. The two sides
are $`1`$ and $`(-4)\cdot2-(-3)\cdot3=1`$. Replacing the minus by
plus gives $`-17`$, which exposes the sign error over the integers.
The leading terms of the two standard products are respectively
$`x_{1,1}x_{2,1}x_{3,2}`$ and $`x_{1,1}x_{3,1}x_{2,2}`$, both monic.
They remain distinct modulo two.

The Schur-entry application additionally needs a rank-compatible
substitution, the correct determinant factor across the two ranks, and
an integral evaluation detecting a unit coefficient. Those deductions
are subsequent to this basis lemma.

[liu-schur]: https://hexagonmath.org/pdf/2611.01236v1#page=466
[formal-basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L91-L155
[formal-existence]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/MinorBasis.lean#L804-L841
[formal-product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L174-L212
