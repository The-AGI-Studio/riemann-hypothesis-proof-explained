# The full second moment and the good target dimension

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter, 2 December 2026, Toronto.

The fitted Poincaré map has to preserve squared length on each source subspace
after projection to the good types. The translated Gram operators of the map
before projection also have small total squared Hilbert–Schmidt norm. The
dimension of the good target converts that total into the second estimate
used in Step 16. The argument follows Alpöge and Claude's proof via Liu.
The analytic results enter as the named premises in the
[source map](milestone-15-second-moment-map.md). This assembly awaits its
own independent mathematical reading.

## The common spaces and measures

Let the filling be admissible, with Weil data over the CM field $`E`$,
including a primitive $`5040`$-th root of unity. Use the fitted real type
and finite lattice frames, with split primes $`p_0,p_1`$, $`f`$ chosen
places over each, $`b\ge1000`$, $`n=\varrho+1`$, $`r=k+2n-1`$, and
$`k\ge2000n`$. The size and moment-ratio hypotheses are those of the
component chapters. The lattice level is $`M=p_0p_1`$.

| Object | Common convention and use |
| --- | --- |
| Source $`S`$ | Euclidean coordinates $`(c,a)`$, a definite source class and a real Bessel coordinate. Thus $`D_X=\dim S=n_X\prod_v d_v`$. Each Hilbert–Schmidt square uses this orthonormal basis or an orthonormal basis of a subspace. |
| Target $`T`$ | Principal-level forms of the fitted real type on $`Y_0`$, with Petersson inner product. The standard principal level $`J`$ is identified with the kernel of reduction in the fitted integral stabilizer. The target comparison calls the same standard level $`K`$. |
| Group $`\Gamma=\bar G`$ | $`G_0\times G_1`$, where $`G_i`$ is the product of $`\mathrm{GL}_r(\mathbf F_{p_i})`$ at the chosen places over $`p_i`$. The combined family and the family sorted by prime have a coordinatewise, bijective group identification. At the conjugate side the action is the inverse adjoint. The unitary action $`\rho`$ on $`T`$ comes from integral lifts modulo $`J`$. Use counting measure on $`\Gamma`$. |
| Scaled map | $`P=(\operatorname{vol}J\,\nu)^{-1/2}\mathcal P:S\to T`$, with the positive root and the common real class-unipotent covolume $`\nu>0`$. The source-coordinate identification gives the fitted series map $`\mathcal P`$. |
| Good target | $`e_0=\rho(g_0\otimes g_1)`$, with $`g_i`$ the sum of good tuple projectors at $`p_i`$. Thus $`e_0T=A_g(Y_0)`$ and $`d_T=\dim e_0T`$. |
| Moment scales | $`D=\prod_v D_v=\deg>0`$ is the product of Bessel formal degrees. Put $`C=D_X^2/(D\,\operatorname{mass}_r)`$ and $`D_{\rm id}=\#\bar R_0\,D_X`$, where $`\bar R_0`$ is the reduced Bessel subgroup. The positive $`\operatorname{mass}_r`$ is the maximal-level definite genus mass. |

The fitted specialization supplies the actual finite action, scaling and
projector identity. Regrouping the residue coordinates preserves the action,
each moment summand and the group order. [Fitted specialization][fit] ·
[Liu 22.6][liu22] · [Final specialization][join]

## The full block, Gram defect and projection loss

For $`s\in\Gamma`$ write $`P_s=P^*\rho(s)P`$. The raw block
$`A_{\rm all}^{\rm full}(c,s,c')`$ sums over rational $`\gamma`$ for which
$`h_c^{-1}\gamma_f h_{c'}`$ is integral and reduces to $`s`$. Its real integral
has two class weights and the full Bessel function in both slots. These
weights are the cutoffs mentioned in Step 16's block statement. They occur
with both versions of the Bessel function. The length cut replaces the
Bessel function when estimating rational terms.

The unscaled Petersson pairing is $`\operatorname{vol}J`$ times the raw
block in the stated inner-product convention. The two copies of the scale
give $`A_{\rm all}^{\rm full}/\nu`$. The ordinary operator block is its
entrywise conjugate, so

```math
\beta(s)=\|P_s\|_{\rm HS}^2
   =\nu^{-2}\sum_{c,c'}\|A_{\rm all}^{\rm full}(c,s,c')\|_{\rm HS}^2 .
```

This is the singleton moment used throughout. The rational term set,
class weights, volume and full function agree in Steps 26 and 16.
[Step 26](b-amplitude-identity-defect.md) · [Fitted identity][fit]

| Input and domain | Calculation | Consequence in Step 16 |
| --- | --- | --- |
| Step 26 on the slice $`\Omega_i`$ of reductions agreeing with $`\bar R_0`$ at $`p_i`$. The two split halves supply meeting norm at least $`p_i^{2f}`$. The estimates use the upper moment ratio, the complementary pair bound in the square, and the tail bound in the root. | The normalized sum of squares of $`P_s-r_\psi(s)`$ over $`\Omega_i`$ is at most $`b^{-12}D_{\rm id}`$. On $`\bar R_0\subseteq\Omega_i`$ the exact full subgroup action is unitary and $`P_s-r_\psi(s)=(P^*P-I)r_\psi(s)`$. Sum these equal squares, then divide by $`\#\bar R_0`$. | $`\Vert P^*P-I\Vert _{\rm HS}^2\le b^{-12}D_X`$, equation (1). |
| For $`x_i=1-g_i`$, the coefficient at $`1`$ is at most $`b^{-8}/2`$. Finite mass bounds the squared counting norm of the conjugacy-averaged Bessel character on the $`i`$-th factor by $`2`$. The weighted off-Bessel difference is repeated over $`\bar R_0\iota_i(G_i)`$, which agrees at the opposite prime, where $`\iota_i`$ inserts $`G_i`$ in $`\Gamma`$. | The Bessel trace costs $`D_X\sqrt{(b^{-8}/2)2}=b^{-4}D_X`$. Convolution by the orthogonal projector, unitary repetition and Step 26 bound the other trace by $`b^{-6}D_X`$. Hence $`\Vert (1-Q_i)P\Vert _{\rm HS}^2\le2b^{-4}D_X`$ for $`Q_i=\rho(\iota_i(g_i))`$, extending $`\rho`$ linearly. | The two summands in $`1-Q_0Q_1=(1-Q_0)+Q_0(1-Q_1)`$ have orthogonal ranges. Contraction by $`Q_0`$ yields $`\Vert (1-e_0)P\Vert _{\rm HS}^2\le4b^{-4}D_X`$, equation (2). |

See the [fitted Step 26 calculation](milestone-15-fitted-unfolding.md#7-the-step-26-join)
and the [two-prime trace calculation](milestone-15-two-prime-bad-types.md).

## One sum controlled by three fixer bounds

For $`V_a=\rho(a)PP^*\rho(a)^*`$, cyclicity of trace and unitarity give
$`\langle V_a,V_d\rangle_{\rm HS}=\beta(a^{-1}d)`$.
Also $`\|V_a\|_{\rm HS}^2=\beta(1)`$. Cauchy–Schwarz and (1) give

```math
0\le\beta(s)\le\beta(1)=\|P^*P\|_{\rm HS}^2
 \le (1+b^{-6})^2D_X\le2D_X .
```

Let $`F(A,v)`$ fix one specified nonzero frame vector at one specified side
of every pair in a subset $`A`$ of the $`f`$ pairs over $`p_0`$. Write
$`t=\# A`$, $`h=b^{6k}`$, $`x=b^{-4}`$,
$`\mu=\sum_{s\in F(A,v)}\beta(s)`$, and $`C_t=h^{-t}C`$.
Choose $`(A,v)`$ maximizing $`h^t\mu`$ over the finite set of choices.
The fixer for the empty choice is $`\Gamma`$, so the maximum bounds
$`\sum_\Gamma\beta`$ from above.

| Branch | How its estimate applies to this $`\beta`$ | Bound used |
| --- | --- | --- |
| All $`f`$ pairs chosen | Each chosen side gives a distinct meeting over $`p_0`$, with product at least $`p_0^f`$. The full scalar predicate includes $`\bar R_0`$. That part costs at most $`2M^fD_{\rm id}\le C_f/4`$. On its complement the normalized link square is at most $`C_f/8`$. The additional root from the complementary pairs and the length cut costs at most $`\sqrt{C_f/8}`$. | The off-scalar square is at most $`C_f/2`$ by $`(\sqrt u+\sqrt v)^2\le2(u+v)`$, so $`\mu\le C_f`$. |
| Unused pair, open part | Open elements avoid the scalar cosets. The open-cell estimate bounds the raw equal-link square by $`\nu^2(1+x)C_t`$. Divide by $`\nu^2`$ and combine the complementary pairs and full-to-cut error in the root. Since $`D_{\rm id}\le C_t`$, their root costs at most $`b^{-15}\sqrt{C_t}`$. Use $`\sqrt{1+x}\le1+x/2`$ and $`b^{-15}\le x/2`$. | The full open part is at most $`(1+x)^2 C_t\le(1+4x)C_t`$. |
| Unused pair, non-open part | For every nonzero frame vector on either side of the unused pair, adjoining its condition multiplies the weight by $`h`$. The resulting stabilizer inside $`F(A,v)`$ has mass at most $`\mu/h`$. Write $`\pi`$ for the chosen-side action and $`J_w^{-1}\pi^{-T}J_w`$ for the vector action on the conjugate side, with $`J_w`$ the split Gram matrix. Conjugating the fixing equation by $`J_w`$ supplies the inverse-transpose stabilizer bound. Restrict the same positive-type weight to $`F(A,v)`$. Apply the fixed-place Fourier estimate and union over orders $`0,\ldots,n-1`$. | The non-open part is at most $`x\mu`$, including when $`\mu=0`$. |

The three bounds are supplied by the [all-places fixer](milestone-15-terminal-fixer.md),
[open-cell link](milestone-15-open-cell-link.md) and
[non-open fixer](milestone-15-non-open-fixer.md).
The Gram matrix $`J_w`$ acts at one split pair. Openness requires one place
with all the required minors, so a non-open element fails a required minor
at the unused place. [Liu 26.8–26.9][liu269] · [Weighted maximum][maximum]

In the unused-pair branch the two contributions give
$`\mu\le(1+4x)C_t+x\mu`$. For $`0\le x\le1/10`$,

```math
(1-x)(1+9x)-(1+4x)=x(4-9x)\ge0.
```

Divide by the positive $`1-x`$, then multiply by $`h^t`$.
The weighted maximum is at most $`(1+9x)C`$, and the all-pairs branch
gives the stronger bound $`C`$. The empty comparison yields the moment
bound in Step 16 (3), $`\sum_\Gamma\beta(s)\le(1+9b^{-4})C`$.

## Dimension and the two inequalities

The two prime projectors keep exactly the labels used in the
[target comparison](milestone-15-target-comparison.md). For each good
tuple, choose its primitive label over $`p_0`$. Radical-average vanishing
there gives a cuspidal test function after the lift to the common finite
adelic group. In B.29 take the away-level operator to be the identity.
The field, rank, weights for both signatures and universal level
preservation are those of the target comparison. On fixed vectors the
indicator operator gives the same positive level volume on each space.
Cancel it and sum the tuple traces:

```math
d_T=\dim A_g(Y_0)=\dim A_g(W_m).
```

The final definite space $`W_m`$ has a free principal level. Its maximal
level weighted class count is $`\operatorname{mass}_r`$. At the principal
level all the weights are one and the index $`\#\Gamma`$ gives
$`\#\Gamma\,\operatorname{mass}_r`$ classes. Each class contributes
the compact type dimension $`D=\prod_v D_v`$ by the compact Weyl
formula and the fitted Bessel degree identity. This proves the other
half of Step 16 (3):

```math
0\le d_T\le\dim A(W_m)=\#\Gamma\,D\,\operatorname{mass}_r .
```

B.29 remains the named trace comparison premise.
[Liu B.29][liuB29] · [The principal-level count and degree][dimension]

For orthogonal projection $`Q_U`$ onto a subspace $`U\subseteq S`$,
the difference of $`\|PQ_U\|_{\rm HS}^2`$ from $`\dim U`$ is bounded by
$`\sqrt{\dim U}\|P^*P-I\|_{\rm HS}\le b^{-6}D_X`$.
By orthogonality the bad part on $`U`$ costs at most its total square
$`4b^{-4}D_X`$. Since $`b^{-6}\le b^{-4}`$, Step 16 (4) follows:

```math
\|e_0P Q_U\|_{\rm HS}^2\ge\dim U-5b^{-4}D_X .
```

For Step 16 (5) multiply the full moment by $`d_T`$ and cancel the positive
product $`D\,\operatorname{mass}_r`$ once:

```math
d_T\sum_{s\in\Gamma}\|P_s\|_{\rm HS}^2
 \le \#\Gamma\,D\,\operatorname{mass}_r(1+9b^{-4})
      \frac{D_X^2}{D\,\operatorname{mass}_r}
 = \#\Gamma (1+9b^{-4})D_X^2 .
```

Both errors meet $`(8b^2)^{-1}`$ since $`b^2\ge72`$. The two bounds
use the same $`P`$, $`D_X`$, good target and counting measure.
[Liu 22.6][liu22] · [The two consumers][join]

## Worked controls

For one raw scalar block $`A=6+9i`$, take $`\nu=3`$ and
$`\operatorname{vol}J=5`$. The unscaled pairing is $`30+45i`$.
Applying the scale to both slots gives $`2+3i`$, and the ordinary
operator entry is $`2-3i`$, with squared norm $`13`$.
A cut-link block $`3+3i`$ has raw square $`18`$, or $`2`$ after dividing
by $`\nu^2`$. Both values differ from $`13`$.

For the cancellation take $`\Gamma=(\mathbf Z/2)^2`$ acting on
$`\mathbf C^2`$ by $`\rho(a_0,a_1)=\operatorname{diag}((-1)^{a_0},(-1)^{a_1})`$.
Let $`P=e_0=I`$, $`D_X=d_T=2`$, $`D=1`$, and
$`\operatorname{mass}_r=1/2`$. The dimension bound is $`4\cdot1/2=2`$.
Every translated Gram square is $`2`$, so the sum is $`8=C`$.
At zero allowance $`d_T\sum\beta=16=\#\Gamma D_X^2`$.
Dropping the mass in the dimension bound instead gives the upper estimate
$`4\cdot8=32`$, which cannot deliver the claimed $`16`$. These finite
calculations check the normalization and cancellation.

[liu22]: https://hexagonmath.org/pdf/2611.01236v1#page=157
[liu269]: https://hexagonmath.org/pdf/2611.01236v1#page=191
[liuB29]: https://hexagonmath.org/pdf/2611.01236v1#page=471
[fit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L123-L215
[dimension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L61-L112
[join]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L252-L305
[maximum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L430-L513
