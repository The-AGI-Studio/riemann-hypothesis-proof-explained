# Integral row elimination and its determinant

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author proof for milestone 04, audit row 8. This is the elimination
used before choosing the directions for the coupling conditions in
[row 7](local-derivative-degree-limited-substitution.md).
It gives the determinant bound even at height zero.
[Liu, Lemma 12.8][liu] · [Pinned elimination][elimination]

| Hypothesis | Meaning and source |
| --- | --- |
| Coefficients | $`\mathcal O`$ is the valuation ring of $`\mathbf C_p`$, with $`v(p)=1`$. If $`a,b\in\mathcal O`$ with $`b\ne0`$ and $`v(a)\ge v(b)`$, then $`a/b\in\mathcal O`$. [Pivot divisibility][pivot] |
| Rows and congruences | The height $`h`$ is a nonnegative integer. Each of finitely many forms has a column $`A_i\in\mathcal O^h`$ and modulus $`\alpha_i\in\mathcal O`$. The value of $`A_i`$ on a row $`u`$ is $`uA_i`$. [Finite assembly][assembly] |
| Conventions | Divisibility is ring divisibility, so a zero modulus requires zero values. The empty determinant and the empty product are both $`1`$. [Empty case][pivot] |

**Lemma.** There is an $`h\times h`$ matrix $`g`$ over $`\mathcal O`$ such that

```math
\det(g)\mid\prod_i\alpha_i,\qquad
 \alpha_i\mid(g A_i)_k\quad\text{for every }i,k .
```

When $`h>0`$, the construction below has
$`\det(g)=\prod_i\alpha_i`$. When $`h=0`$, the determinant is $`1`$ and
there are no row conditions. In the nonzero-modulus case the divisibility
gives $`v(\det g)\le\sum_i v(\alpha_i)`$, or equivalently
$`\lvert\det g\rvert\ge\prod_i\lvert\alpha_i\rvert`$.

## 1. One form

Suppose $`h>0`$. At a given stage let the readings on the current rows
be $`a_1,\ldots,a_h`$. Choose an index $`j`$ of least valuation.
If $`a_j\ne0`$, put $`q_k=a_k/a_j`$ for each $`k\ne j`$. These
quotients belong to $`\mathcal O`$. If $`a_j=0`$, all the readings
are zero, and take $`q_k=0`$.

Subtract $`q_k`$ times row $`j`$ from row $`k`$ for every $`k\ne j`$.
This makes the other readings zero. Then multiply row $`j`$ by the
modulus $`\alpha`$, so its new reading is $`\alpha a_j`$.
Apply these operations in that order, using the unscaled pivot
for every subtraction. The subtractions each have determinant $`1`$.
The last operation has determinant $`\alpha`$, including the case
$`\alpha=0`$. Thus the operation matrix $`u`$ is integral, has
$`\det u=\alpha`$, and makes every reading a multiple of $`\alpha`$.
[Pinned one-form argument][pivot]

## 2. A finite list

Start with $`g=1_h`$, the identity matrix. On adding congruence $`i`$,
apply the one-form construction to the current vector $`g A_i`$
and replace $`g`$ by $`u g`$. For a previously treated form $`A_j`$,
write $`g A_j=\alpha_j b`$ with $`b\in\mathcal O^h`$. Its new vector
is $`\alpha_j u b`$, so every earlier condition survives. The new
one holds by construction, and $`\det(ug)=\det(u)\det(g)`$.
This gives the product formula for the determinant when $`h>0`$.

For $`h=0`$, take the sole empty matrix. Its determinant $`1`$
divides any product of moduli, and every row condition is vacuous.
With no congruences, the identity works at any height. The next
application must still specify the forms and moduli imposed on the
original directions at each ordered pair of partner places.
[Finite assembly][assembly] · [New directions][directions]

## 3. Two congruences at $`p=3`$

Use $`h=2`$, $`A_1=(3,1)^T`$, $`A_2=(1,1)^T`$, $`\alpha_1=3`$
and $`\alpha_2=9`$. For the first form choose the second row,
subtract three times it from the first, and scale the pivot by $`3`$.
The matrices and their product are

```math
u_1=\begin{pmatrix}1&-3\\0&3\end{pmatrix},\qquad
 u_2=\begin{pmatrix}9&0\\3/2&1\end{pmatrix},\qquad
 g=u_2u_1=\begin{pmatrix}9&-27\\3/2&-3/2\end{pmatrix}.
```

Indeed $`u_1 A_2=(-2,3)^T`$, so the second step uses the unit
$`-2`$ and subtracts $`-3/2`$ times the first row from the second.
Then $`g A_1=(0,3)^T`$ and $`g A_2=(-18,0)^T`$, and
$`\det g=27=3\cdot9`$. The denominator $`2`$ is a unit at $`3`$.
Choosing the first reading $`3`$ as the first pivot instead would
require subtracting a multiple $`1/3`$ of its row. That coefficient
has valuation $`-1`$, so the operation leaves $`\mathcal O`$.

For height zero with just modulus $`3`$, the sole determinant is
$`1`$. It divides $`3`$, while imposing equality with $`3`$ would
make this allowed case fail.

[elimination]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L29-L85
[pivot]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L38-L63
[assembly]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L65-L85
[directions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L353-L399
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=55
