# The charged count for products of minors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This is row 13 of the
local derivative audit (earlier editorial record).
The marked height-one columns need a separate argument: row 9 gives no
congruence for their exempt ordered pairs. A positive charge on either side of
an exempt pair restores the congruence and has an exact cost in the derivative.

## Statement and hypotheses

Let $`v=v_p`$, with $`v(p)=1`$ and $`v(0)=+\infty`$, on $`\mathbb C_p`$, and
let $`\mathcal O`$ be its valuation ring. Use $`K=\mathbb Q(\sqrt{-d})`$ in the
parameter setting of row 12, and take a nonsplit prime $`p`$. Write
$`\nu=v(\pi_p)`$, with $`\pi_p=p,\ \nu=1,\ q_p=p^2`$ in the inert case and
$`\pi_p=\sqrt{-d},\ \nu=1/2,\ q_p=p`$ in the ramified case, all read at the
fixed coefficient embedding. Let $`v(\varpi)=\rho_p=\nu/(q_p-1)`$, and put
$`\gamma_p=1/(p-1)-\rho_p`$. The admissible exponents $`I_p^\circ`$ are the
positive odd integers when inert and all nonnegative integers when ramified.
These choices give $`\pi_p\mid p`$ and
$`v((\varpi^{p+1}/p)\pi_p)=1/(p-1)`$.
Inert $`p`$ gives $`(p+1)/(p^2-1)-1+1=1/(p-1)`$.
Ramified $`p`$ gives $`(p+1)/(2(p-1))-1+1/2=1/(p-1)`$.
[Liu, §§12.1 and 12.5][liu-count] · [Formal count][formal-count]

Let $`\Phi`$ be the finite set of $`f`$ places, with prescribed
$`\tau_e=\operatorname{pr}_e(\tau)=(-p^e)\tau`$. The tower labels admit these
maps because a nonsplit $`p`$ is prime to $`q_1`$. The proof uses the maps
as specified and preserves the source and partner order. Let $`b`$ run
over $`N`$ target rows and $`a`$ over the finite source coordinate set.
Let $`F`$ have the normal form

```math
F(\varpi z)=W(z)
 \exp\!\left(\frac{\varpi^{p+1}}p
 \sum_{e\in I_p^\circ,\ j\ge0}\lambda_{e,j}\Gamma_e(z)^{p^j}\right),
 \qquad
 \Gamma_e(z)=\sum_{\tau,b,a} z_{\tau,b,a}^{p^e}z_{\tau_e,b,a},
```

with $`W`$ and $`\lambda_{e,j}`$ integral. This is a formal identity.
The degrees $`(p^e+1)p^j`$ make the exponent sum finite in each degree.

Let $`\kappa_\tau(h)`$ count the columns of height $`h`$ at $`\tau`$.
In the jet and in all cost counts use only $`h<N`$. Write $`B`$ for the
number of boxes counted this way. Mark a set $`M\subseteq\Phi`$, erase
its height-one columns to obtain $`\kappa^\circ`$, and use $`B^\circ`$
for the resulting box count. The filling $`i'`$ specifies a row for
each box. The integral directions $`y_{\tau,a,k}`$ define $`P_y`$ as
the product, over the counted columns, of the minors of $`z_\tau y_\tau`$
on the filled rows and the first $`h`$ directions. The jet is
$`J=(P_y(\partial)F)(0)`$, using ordinary derivatives.

The charges $`w(\tau,h,b)`$ are nonnegative integers. An ordered pair
from $`(\tau,h)`$ to $`(\tau_e,h')`$ is exempt exactly when

```math
h=1\quad\text{and}\quad
 \bigl(\tau\in M\ \text{or}\ (h'=1\ \text{and}\ \tau_e\in M)\bigr).
 \tag{1}
```

For each admissible $`e`$ and each row $`b`$, require that at least one of
$`w(\tau,h,b)`$ and $`w(\tau_e,h',b)`$ be positive for every such pair
with $`\kappa_\tau(h)\kappa_{\tau_e}(h')\ne0`$. This is a condition on all
rows at an occurring pair of heights. The filling enters only in the
sum $`A=|w|_{i'}`$ of the charges at its counted boxes, with multiplicity.

Then, with $`D_p`$ as in row 12,

```math
v(J)+A\ \ge\
 D_p(\kappa^\circ)+\gamma_p(B-B^\circ)
 - fN^3\bigl(1+\log_p\max(B,1)\bigr).
 \tag{2}
```

With $`M=\varnothing`$ and $`w=0`$, the right side is
$`D_p(\kappa)-fN^3(1+\log_p\max(B,1))`$ and $`A=0`$.
[Liu, Theorem 12.12, PDF pages 56–57][liu-count] · [Formal charged count][formal-charges]

| Input | Where it is used |
| --- | --- |
| Normal form at the same $`\varpi`$, and $`\pi_p\mid p`$ with the displayed valuation | [Row 6](local-derivative-normalized-jet.md) supplies the normal form for level-one standard data at its normalized scale. [Row 7](local-derivative-degree-limited-substitution.md) uses the valuation and the coupling congruences to give integral coefficients through $`B`$. |
| Finite partner maps, integral directions and marked places | [Rows 8](local-derivative-row-elimination.md) and [9](local-derivative-new-directions.md) give integral matrices, the ordered nonexempt congruences and the determinant budget. |
| Positive charge at each occurring exempt pair in each common row | Formula (4) below supplies the missing congruence. An absent height can receive charge one without changing $`A`$. [Charge definition and congruence][charge] |
| The same filling in both jets, with columns of height $`h<N`$ | [Row 10](local-derivative-determinant-chain-rule.md) gives the multiplier. [Row 11](local-derivative-factorial-bound.md) estimates the changed jet with an integral homogeneous polynomial of degree $`B`$. |
| Erasure of height one and the ramified $`e=0`$ term | [Row 12](local-derivative-truncated-count.md) bounds the truncated determinant budget by $`\gamma_p B^\circ-D_p(\kappa^\circ)`$. |

## Degree zero

If $`B=0`$, every counted minor is empty and the operator is the identity.
There are no charged boxes and $`B^\circ=0`$, so $`v(J)+A=v(W(0))\ge0`$.
Row 12's full cost identity gives $`D_p(\kappa^\circ)\le0`$, since its box
term is zero and its full cost is nonnegative. This also covers formal
diagrams with height-zero entries, whose cost can be positive. Formula (2)
follows, since $`\log_p\max(0,1)=0`$. A diagram supported only at full height
also falls in this case. The proof requires no logarithm of zero.

## The substitution and its charges

Suppose $`B>0`$, and take
$`E_B=\{e\in I_p^\circ:p^e\le B\}`$. Extend the charges to all heights
by setting $`\widetilde w(\tau,h,b)=1`$ when $`\kappa_\tau(h)=0`$
and $`\widetilde w=w`$ otherwise. Every exempt pair now has a positive
charge on at least one side. Each filled box has an occurring height,
so $`|\widetilde w|_{i'}=A`$. A full-height column, whether present or
absent, never enters the substitution or $`A`$. [Formal extension][formal-charges]

Apply row 9 once to the exponent set $`E_B`$, with the original $`y`$,
the marks and the same column cutoff. Let $`g_{\tau,h}`$ be its matrices,
$`\beta_{\tau,h,k,a}=\sum_j(g_{\tau,h})_{k,j}y_{\tau,a,j}`$ its new
directions, and $`T`$ the row-12 truncated marked cost,
$`T=\nu\sum_{e\in E_B}S_e^M`$. With integral variables $`s_{\tau,h,k,b}`$
indexed by $`0\le k<h<N`$, put

```math
Z_{\tau,b,a}(s)=
 \sum_{h<N,\ k<h}p^{\widetilde w(\tau,h,b)}
 \beta_{\tau,h,k,a}s_{\tau,h,k,b},\qquad G(s)=F(\varpi Z(s)).
 \tag{3}
```

The linear forms $`Z`$ have zero constant term. The factor $`\varpi`$ is
outside them, at the scale of the normal form.

Fix $`e\in E_B`$ and write $`q=p^e`$. In $`\mathcal O/(\pi_p)`$,
raising to $`q`$ is additive because $`p=0`$ there. This includes $`q=1`$
and does not require a field. In the resulting expansion of
$`\Gamma_e(Z)`$, a pair of variables contributes only if the second
place is $`\tau_e`$ and its row equals the source row $`b`$.
For such a pair the ordered contribution to
$`s_{\tau,h,k,b}^{q}s_{\tau_e,h',k',b}`$ is

```math
p^{q\widetilde w(\tau,h,b)+\widetilde w(\tau_e,h',b)}
 \sum_a\beta_{\tau,h,k,a}^{q}\beta_{\tau_e,h',k',a}.
 \tag{4}
```

For a nonexempt pair, row 9 gives divisibility of the sum by $`\pi_p`$.
For an exempt pair the exponent of $`p`$ is at least one, which gives
the divisibility from the scalar. The conclusion holds term by term,
including a self-partner or $`e=0`$, when several ordered contributions
may represent one monomial. Hence $`\pi_p\mid\Gamma_e(Z)`$ coefficientwise.
Row 7 now gives integrality of $`G`$ through degree $`B`$.
[Frobenius, matching row and ordered charge][coupling]

## From the changed jet to the count

Let $`P_*`$ be the product of determinants in the variables $`s`$ for the
same filling. It has integral coefficients and degree $`B`$.
The number of $`s`$-variables is $`fN\sum_{0\le h<N}h\le fN^3`$.
For $`J_*=(P_*(\partial)G)(0)`$, row 11 gives

```math
v(J_*)\ge B/(p-1)-fN^3(1+\lfloor\log_p B\rfloor).
 \tag{5}
```

By row 10, the determinant in each changed column is multiplied by
one factor $`\varpi p^{\widetilde w(\tau,h,b)}`$ per box and one factor
$`\det g_{\tau,h}`$ per column. The column matrix uses the transpose
$`g_{\tau,h}^{\mathsf T}`$ on the right. Thus the identity is

```math
J_*=\varpi^B p^A\prod_{\tau,h<N}
          (\det g_{\tau,h})^{\kappa_\tau(h)}\,J.
 \tag{6}
```

The product is nonzero by row 9, and its valuation is at most $`T`$.
If $`J=0`$ inequality (2) follows with $`v(0)=+\infty`$.
Otherwise (5) and (6) give

```math
v(J)+A\ge
 \bigl(1/(p-1)-\rho_p\bigr)B-T-fN^3(1+\lfloor\log_p B\rfloor).
```

Row 12 gives $`T\le\gamma_p B^\circ-D_p(\kappa^\circ)`$.
Substituting this upper bound and then enlarging the subtracted logarithm
from the floor to $`\log_p B`$ gives (2).
[Chain rule][chain] · [Truncated count in the formal proof][formal-count]

## Worked checks

**A charge that changes the jet.** At inert $`p=3`$, choose
$`\varpi^8=3`$, $`N=2`$, and two toy places $`U,V`$ whose $`e=1`$
partner map interchanges them. Use the same filled row and direction $`1`$
at both places. Mark $`U`$ and take three height-one columns at $`U`$
and one at $`V`$, so $`B=4`$ and $`B^\circ=1`$. For the toy normal form
take $`W=7`$, the $`e=1,j=0`$ coefficient one, and all others zero. On
that row the coupling is $`x^3y+y^3x`$. Choose the identity matrices,
since every positive-height pair below $`N`$ is exempt at $`e=1`$.
Charge height one at $`V`$ by one on each row. The filling picks up
$`A=1`$. With $`x=u,\ y=3v`$, the coupling becomes
$`3u^3v+27v^3u`$. Write $`c=\varpi^4/3`$, of valuation $`-1/2`$.
The coefficient of $`u^3v`$ in $`G`$ is $`21c`$, of valuation $`1/2`$.
The derivative multiplies it by $`3!=6`$, yielding valuation $`3/2`$.
The original derivative has valuation $`0`$, since its coefficient is
$`7c/\varpi^4=7/3`$. The multiplier in (6) has valuation
$`4/8+1=3/2`$, as required. With the same pair uncharged, the
coefficient is $`7c`$ of valuation $`-1/2`$. The altered case fails the
integrality premise of (5) even though its particular derivative is
integral. In this example $`T=0`$ and $`D_p(\kappa^\circ)=3/8`$, so the
effective term before the logarithmic correction is
$`3/8+(3/8)(4-1)=3/2=\gamma_p B`$.

**An absent height.** In the same diagram take $`N=3`$ and initially
leave $`w(V,2,b)=0`$. The possible pair $`(U,1)\to(V,2)`$ is exempt,
but height two at $`V`$ is absent. With the $`U`$ row uncharged,
setting $`\widetilde w(V,2,b)=1`$ supplies $`3`$ in (4) even for the
unused variables. All four boxes retain their old charges, so $`A=1`$.
Changing the charge at the occurring $`(V,1)`$ would change $`A`$.

**Reversing the heights.** Use $`p=3,\ q=3`$, mark $`U`$ only and let
$`U`$ have a height-one direction $`(1,0)`$ and $`V`$ a height-two
frame $`(r,0),(0,1)`$ with $`r^3=3`$. Along the first direction the
exempt order $`U\to V`$ has pairing $`r`$ of valuation $`1/3`$, so it
needs the charge for divisibility by $`3`$. The reverse order is
nonexempt and has pairing $`3`$ of valuation $`1`$. The second direction
gives zero in both orders. A symmetric exemption would give the wrong
congruence obligation for the reversed pair. The example is a check of
(1) and (4), with the same row used on both sides.

**A nonzero degree-zero jet.** With the same formal constant $`W(0)=7`$
and only full-height columns, $`J=7`$, $`A=B=B^\circ=0`$, and no
factor of $`\varpi`$, $`p`$ or $`\det g`$ appears.

The [reviewed one-step jet chapter](a-jet-divisibility.md#2-why-the-charges-cover-the-removed-pairs)
works with charges already covering all exempt pairs. The extension
above is precisely how an occurring-height hypothesis gives such charges
for its product-of-minors estimate. The two derivations use the same
ordered coefficient, derivative multiplier and ramified cost. The passage
from products of minors to Schur entries and the marked lift gauge uses
further hypotheses and remains outside this lemma.

[liu-count]: https://hexagonmath.org/pdf/2611.01236v1#page=57
[charge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L307-L358
[coupling]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L247-L305
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L360-L391
[formal-count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L565-L643
[formal-charges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L645-L688
