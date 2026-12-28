# New directions for the ordered pairings

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author proof for milestone 04, audit row 9. This lemma constructs the
directions needed for the coupling test in [row 7](local-derivative-degree-limited-substitution.md).
It uses the finite row elimination in [row 8](local-derivative-row-elimination.md).
[Liu, §12.4 and Proposition 12.9][liu] · [Formal statement][statement]

| Hypothesis | Meaning and source |
| --- | --- |
| Coefficients | Let $`\mathcal O`$ be the valuation ring of $`\mathbf C_p`$, with $`v(p)=1`$ and $`\lvert x\rvert=p^{-v(x)}`$ for nonzero $`x`$. Here $`p`$ is prime and $`\pi\in\mathcal O`$ divides $`p`$, so $`\pi\ne0`$. [Roots and coefficient domain][statement] |
| Places and directions | The sets of places $`\Phi`$, coordinates $`I`$, and nonnegative exponents $`S`$ are finite. For every $`e\in S`$ let $`\operatorname{pr}_e:\Phi\to\Phi`$. Take $`y_{\tau,j}\in\mathcal O^I`$ for every $`\tau`$ and $`j\ge0`$. For a finite directional array only its indexed heights are needed. [Formal statement][statement] |
| Heights and marks | Fix a set of marked places $`\mathcal M\subseteq\Phi`$, a height cutoff $`N`$, and nonnegative integer column counts $`\kappa_{\tau,h}`$. The determinant budget counts $`h<N`$. The pairing conclusion applies wherever rows exist, including above that cutoff for a full directional family. [Exemption and deduction term][cost-def] |
| Linear forms | Apply row 8 to each finite list of forms and nonzero moduli on one row space $`\mathcal O^h`$. It gives integral rows satisfying every listed form and a determinant dividing the product of their moduli. [Elimination][elimination] |

For $`e\in S`$, set $`q=p^e`$. Write $`\sigma'=\operatorname{pr}_e(\sigma)`$
for the partner of the source $`\sigma`$, and use the ordered pairing

```math
[x,x']_e=\sum_{a\in I} x_a^q x'_a .
```

With heights $`h`$ at $`\sigma`$ and $`h'`$ at $`\sigma'`$, the exemption is

```math
h=1\quad\text{and}\quad
 \bigl(\sigma\in\mathcal M\ \text{or}\
       (h'=1\ \text{and}\ \sigma'\in\mathcal M)\bigr).
```

Thus a marked partner alone can exempt a pair only when both heights equal one.

For a place $`\tau`$, put

```math
\begin{aligned}
 t_\tau&=\sum_{\substack{h<N\\h=1,\ \tau\notin\mathcal M}}\kappa_{\tau,h},&
 r_\tau&=\sum_{\substack{h<N\\h\ne1}}\kappa_{\tau,h},&
 B_\tau&=\sum_{\substack{h<N\\h\ne1}}h\kappa_{\tau,h}.
 \end{aligned}
```

The three numbers count unmarked height-one columns, other columns and the
boxes in the other columns. Define the cost of $`(e,\sigma)`$, measured in
units of $`v(\pi)`$, by

```math
\delta_e(\sigma,\sigma')=
 \min\!\left(\frac{t_\sigma}{q},r_{\sigma'}+t_{\sigma'}\right)
 +\frac{r_\sigma}{q}
 +\min\!\left(\frac{B_\sigma}{q},B_{\sigma'}\right),
 \qquad
 D=\sum_{e\in S}\sum_{\sigma\in\Phi}\delta_e(\sigma,\operatorname{pr}_e(\sigma)).
```

[Deduction term and exemption][cost-def]

**Lemma.** For each $`(\tau,h)`$ there is an integral $`h\times h`$ matrix
$`g_{\tau,h}`$. Define its new directions by

```math
\beta_{\tau,h,k}=\sum_{j<h}(g_{\tau,h})_{kj}\,y_{\tau,j}
 \qquad(0\le k<h).
```

Then $`\pi\mid[\beta_{\sigma,h,k},\beta_{\sigma',h',k'}]_e`$ for every
nonexempt ordered pair and all its rows. All matrices have nonzero
determinants, and

```math
\sum_{\tau\in\Phi}\sum_{h<N}\kappa_{\tau,h}v(\det g_{\tau,h})
 \le v(\pi)D,\qquad
 \prod_{\tau\in\Phi}\prod_{h<N}\lvert\det g_{\tau,h}\rvert^{\kappa_{\tau,h}}
 \ge \lvert\pi\rvert^D .
```

## 1. Four linear conditions on the original directions

At fixed $`(e,\sigma)`$, choose $`R_e(z)\in\mathcal O`$ with $`R_e(z)^q=z`$
for $`z=\pi`$ and for the original partner coordinates that occur in the
forms below. Algebraic closedness gives a root in $`\mathbf C_p`$. A root
of nonzero $`z\in\mathcal O`$ has valuation $`v(z)/q\ge0`$, and the root of
zero is zero. Put $`\rho_e=R_e(\pi)`$. For $`e=0`$ the roots are the original
elements. In $`\mathcal O/(\pi)`$, the equation $`p=0`$ makes the $`q`$-th
power additive, by the binomial theorem and iteration. This also works
when $`\mathcal O/(\pi)`$ has nilpotents.
[Root and Frobenius argument][root] · [Roots and form coefficients][forms]

For a row of coefficients $`u=(u_j)_{j<h}`$ at the source let
$`x=\sum_{j<h}u_j y_{\sigma,j}`$. For a row $`w`$ of height $`h'`$ at the
partner let $`x'=\sum_{j<h'}w_j y_{\sigma',j}`$. Every congruence in the
table is a linear condition on $`u`$ or $`w`$.

| Where and what | Linear conditions | What they imply |
| --- | --- | --- |
| Source entries | $`\rho_e\mid u_j`$ for every $`j<h`$. | Each $`x_a`$ is a multiple of $`\rho_e`$, so $`x_a^q`$ is a multiple of $`\pi`$. |
| Source pairing | $`\rho_e\mid\sum_a R_e(y_{\sigma',0,a})\,x_a`$. | Raising this sum to $`q`$ and reducing modulo $`\pi`$ gives $`[x,y_{\sigma',0}]_e\equiv0`$. If $`h'=1`$, then $`x'=w_0y_{\sigma',0}`$ and the whole pairing is $`w_0[x,y_{\sigma',0}]_e`$. |
| Partner entries | $`\pi\mid w_j`$ for every $`j<h'`$. | Each $`x'_a`$ is a multiple of $`\pi`$. |
| Partner pairing | $`\pi\mid\sum_a y_{\sigma,0,a}^q\,x'_a`$. | If $`h=1`$, then $`x=u_0y_{\sigma,0}`$ and the whole pairing is $`u_0^q[y_{\sigma,0},x']_e`$. |

For the source pairing, the coefficient on $`u_j`$ is
$`\sum_a R_e(y_{\sigma',0,a})y_{\sigma,j,a}`$. For the partner pairing, the
coefficient on $`w_j`$ is $`\sum_a y_{\sigma,0,a}^q y_{\sigma',j,a}`$.
These coefficients are integral and use the original directions. A
height-one row supplies a single integral multiplier, outside the sum.
[Form evaluation][root] · [Four implications][implications]

## 2. Which conditions to impose

For each $`(e,\sigma)`$, choose the source at equality in either comparison.

- For height one at the source, compare $`t_\sigma/q`$ with
  $`r_{\sigma'}+t_{\sigma'}`$. If the source costs less or ties, impose its
  entry condition at height one when $`\sigma`$ is unmarked. Otherwise
  impose the partner pairing condition at all heights other than one, and
  at height one when $`\sigma'`$ is unmarked.
- Always impose the source pairing condition at each source height other
  than one.
- For heights other than one, compare $`B_\sigma/q`$ with $`B_{\sigma'}`$.
  Impose the entry conditions at all such heights at the side selected
  by this comparison.

Here are the four cases with rows, so both heights are positive.

| Heights | When the ordered pair needs coverage | Condition that gives it |
| --- | --- | --- |
| $`1,1`$ | Both places are unmarked. | The first comparison gives source entries or the partner pairing at height one. |
| $`1,>1`$ | The source is unmarked. | The first comparison gives source entries or the partner pairing at the given height, even if the partner is marked. |
| $`>1,1`$ | For any marks. | The source pairing against the original partner direction zero. |
| $`>1,>1`$ | For any marks. | The second comparison gives all entries on one side. |

[Choice, two comparisons and coverage][choice]

## 3. One matrix for each place and height

For each $`(\tau,h)`$, collect the imposed conditions indexed by exponent,
source, side and form. A form index is either the single pairing or one
of the $`h`$ entry projections. A source condition belongs to the matrix
at $`\tau=\sigma`$, with modulus $`\rho_e`$. A partner condition belongs
at $`\tau=\sigma'`$, with modulus $`\pi`$. All other form indices can
carry modulus $`1`$. When $`\sigma'=\sigma`$, the two side indices still
refer to their own forms and moduli in the same list for the matrix.
Any incoming conditions from other places join that list as well.
[Indexed moduli][moduli] · [Assembly of the forms][forms]

Now apply row 8 once to each list. Each row satisfies all its required
congruences, so the four cases give all the pairings simultaneously. At
height zero there are no rows and the empty determinant is $`1`$. All
products of moduli are nonzero, so determinant divisibility forces every
determinant to be nonzero. Thus the matrices are invertible over the
field $`\mathbf C_p`$, with entries in $`\mathcal O`$.

A source pairing contributes one modulus for each counted column of the
selected height, and source entries contribute $`h`$ per such column.
Each source modulus costs $`v(\pi)/q`$. The corresponding partner costs
are $`v(\pi)`$ per modulus. The height-one comparison therefore costs
$`v(\pi)\min(t_\sigma/q,r_{\sigma'}+t_{\sigma'})`$. The always-imposed
source pairing costs $`v(\pi)r_\sigma/q`$. The entry comparison for the
other heights costs $`v(\pi)\min(B_\sigma/q,B_{\sigma'})`$. These sums
count each imposed form index, including those landing at the same place.
They give the valuation of the product of all moduli, with each list
repeated $`\kappa_{\tau,h}`$ times for $`h<N`$. Row 8 bounds the valuation
of the corresponding determinant by that of its list. Summing gives
$`v(\pi)D`$. Taking absolute values reverses the inequality.
[Counting the two sides][counts] · [Modulus product][product] · [Final comparison][comparison]

## 4. Calculations at $`p=3`$

Take $`e=1`$, $`\pi=3`$, and $`\rho^3=3`$, so $`v(\rho)=1/3`$.
Use two coordinates, first direction $`(1,1)`$ at both places,
second direction $`(1,0)`$ at the source and $`(0,1)`$ at the
partner. A height-two source row $`(a,b)`$ reads $`(a+b,a)`$, and a
height-two partner row $`(a,b)`$ reads $`(a,a+b)`$.

| Heights | Clean row choices and pairing | Change one row and recompute |
| --- | --- | --- |
| $`1,1`$ | Source multiplier $`\rho`$, partner multiplier $`1`$. The pairing is $`2\rho^3=6`$. | Source multiplier $`1`$ gives $`2`$. |
| $`1,>1`$ | Source multiplier $`1`$, partner row $`(1,1)`$. The partner pairing gives $`1+2=3`$. | Partner row $`(1,0)`$ gives $`2`$. |
| $`>1,1`$ | Source row $`(1,\rho-2)`$, partner multiplier $`1`$. The source pairing form is $`\rho`$, and the cubic pairing is $`(\rho-1)^3+1=3(1+\rho-\rho^2)`$. | Source row $`(1,-1)`$ gives $`1`$. This pair still needs the congruence when only the partner is marked. |
| $`>1,>1`$ | Source row $`(1,-1)`$, partner row $`(3,0)`$. The partner entries give the pairing $`3`$. | Partner row $`(1,0)`$ gives $`1`$. |

For the ordering itself, the directions $`(\rho,1)`$ and $`(1,0)`$
give $`3`$ in the displayed order and $`\rho`$ in reverse order.
The latter has valuation $`1/3`$, below $`v(\pi)=1`$.

For a self-partner, use one unmarked place, $`N=3`$, column counts
$`\kappa_1=2`$, $`\kappa_2=1`$, and $`\kappa_0=0`$.
Use the first direction $`(1,1)`$ and second direction $`(1,0)`$.
Both comparisons select the source, and the cost is
$`2/3+1/3+2/3=5/3`$. The matrices
$`g_1=(\rho)`$ and $`g_2=\operatorname{diag}(\rho^2,\rho)`$ satisfy the
source entry tests and the height-two form $`2a+b`$. Every new direction
has coordinates divisible by $`\rho`$, so all four ordered pairings
vanish modulo $`3`$. The determinant product $`g_1^2\det g_2`$ has
valuation $`2/3+1=5/3`$. Dropping the height-two pairing modulus
would record a budget of $`4/3`$ for these matrices. Its entry
conditions imply the form condition in this example, but the
indexed product still includes that modulus.

The next local step uses the matrices in the differential substitution
and accounts for each column determinant. This lemma supplies the
pairing congruences and their determinant budget. The row charges and
factorial estimate enter in subsequent steps.

[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=55
[elimination]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L65-L85
[root]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L87-L108
[cost-def]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L110-L126
[counts]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L175-L213
[choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L217-L272
[moduli]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L274-L284
[product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L286-L345
[statement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L347-L375
[forms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L376-L404
[implications]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L405-L437
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NullFrames.lean#L438-L445
