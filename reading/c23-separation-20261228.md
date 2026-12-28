# Why the tests separate the good forms

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working mathematical reconstruction, 28 December 2026. Read with the [C23 application](c23-exchange-application-20261228.md), [earlier peak chapter](milestone-18-peak-product-span.md), [size checks](milestone-02-product-span-sizes.md) and [school lesson](school-separation.md). The earlier chapter already contains this argument in condensed form. Here we derive the rotation and reproduction steps and expose the estimates on which they depend. We use the shorter formalisation at [72fead1](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). This is a conditional application proof. No theorem about the whole original export follows from inspecting these files.

## 1. Statement and fixed data

Fix admissible D, the field, measures, signs, level and a single lift index j. Write $`y`$ for a good form on $`W_j`$, $`F_i`$ for choiceFn, $`\Theta_\zeta`$ for the paired complementary theta kernel. The hypothesis is

```math
J_i(y,\zeta)=\int_{[U(W_j)]} y(g) F_i(g)\Theta_\zeta(g)\,dg=0
 \quad\text{for every }i,\zeta.
```

Under the inputs below we will prove $`y=0`$. In particular every nonzero y admits one nonzero pairing chosen before varying the twist. There is no claim that a single pair works for every y or every j.

The translation variable h below belongs to the product H of the real groups, with left Haar measure. Write $`xh=x(h,1)`$, with finite component unchanged. The preceding quotient integral and the integral over H are different. Use $`e`$ for the identity. Set $`Y=\overline y`$, $`u=\mathrm{conjHolomorphicWeight}(j)`$, $`v=\mathrm{kernelWeight}(j)`$, and $`m_w=\mathrm{holMinorsPi}(w)`$, normalised by $`m_w(e)=1`$. Put

```math
N=n_*=2ft^3,\quad B=b^N>10,\quad P(h)=\mathrm{maxOpNorm}(h)^{6N}\ge1,\quad P(e)=1 .
```

Here f counts infinite places, $`b=D.b,\ t=5r`$ and r is the row rank. A peak z of Y has $`Y(z)\ne0`$ and $`|Y(x)|\le2|Y(z)|`$ everywhere. A nonzero bounded function has such a point by the definition of supremum. The supplied rapid-decay theorem gives boundedness in this setting.

## 2. From all quotient tests to translated integrals

The complementary reproducing formula at level $`(\varpi)^2`$ is an input. Its hypotheses here include nonempty modulus support, the two specified characters, $`2r<\#\mathrm{SecondFactorIndex}`$, and a basis of negative-letter polynomials whose span contains the translates of the highest vector. The products $`yF_i`$ are rapidly decreasing at that level. These are the particular rank, fit and covariance checks in [ProductsSpan 778–842](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L778-L842). The general reproduction theorem itself still has to be taught.

For each class and basis polynomial take a vector w mapping to that polynomial. Test with the tuple equal to $`\overline w`$ at that class and zero elsewhere. The kernel takes the conjugate, hence uses w. By hypothesis the result vanishes for every i. Multiplying by constants $`c_i`$ and adding preserves zero. Finite linearity is legitimate by rapid decay of the products with the kernels. The reproducing formula writes the desired translated integral as a linear combination of these zero terms. Thus for every x and every coefficient vector c,

```math
\int_H y(xh)\Big(\sum_i c_i F_i(xh)\Big)m_v(h)\,dh=0. \tag{1}
```

Testing only one class would leave other coefficients unaccounted for.

## 3. Why the same model is available at every peak

For the analytic estimates the order puts positive signs first, both u and v are dominant within their sign blocks, both weight gaps are at least $`300N`$, $`|u_{\tau i}|\le5b`$, and $`r\le t`$. The two gap estimates imply the gap of one needed at a peak. The source supplies these order and weight facts and holomorphicity of Y and the translated first factors. The real product estimate is

```math
I=\int_H |m_u(h)|^2\,dh>0,\qquad
 \int_H P(h)|m_v(h)|\,dh\le B I<\infty. \tag{2}
```

Indeed [ThetaKernelEstimates 805–846](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L805-L846) bounds the integrand by $`2^{6N}I`$ times a product of positive local tails. Each tail integral is bounded by $`2^{13t^3} b^{14t^2}`$. Factoring the product integral gives an upper multiplier $`2^{6N}(2^{13t^3}b^{14t^2})^f\le b^N`$ by the size estimate there at lines 652–670. Positivity and finiteness of I come from the reciprocal product of positive formal degrees. This reduction imports the local tails, the degree formula and the size bounds.

Use two distinct peak bounds. For the fixed carrier $`\phi`$ at level $`\sqrt{-d}`$, take a peak $`g_1`$ with first minimum at least $`1/\sqrt{5b\sqrt b}`$. For Y the level is $`D.M\sqrt{-d}`$, using $`\varpi\bar\varpi=D.M`$. At **each** peak x its minimum is at least $`1/\sqrt{5b\,b^{23}}`$. These estimates bound how far the relevant lattices can degenerate. They enter the sparse theta approximation with their respective levels. See [ProductsSpan 599–692](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L599-L692) and [855–907](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L855-L907).

The reference function $`F_0`$ integrates $`\phi(g_1h')c_P(h',\iota h)m_1(h')`$ over the carrier group, with the padded embedding $`\iota`$, polynomial matrix coefficient $`c_P`$ and flat kernel minor $`m_1`$. The carrier evaluation identity gives

```math
F_0(e)=J\phi(g_1)c_P(e,e),\quad
 L=|F_0(e)|=J|\phi(g_1)|\,|c_P(e,e)|>0 .
```

Here J is a positive squared-minor integral, the peak value is nonzero, and the padded coefficient at the identity is nonzero. The bounded coefficient and carrier estimate bound $`|F_0|`$ by some C. None of these choices uses x.

At each x the finite expansion and sparse approximation supply coefficients giving $`K_x(h)=\sum_i c_i(x)F_i(xh)`$. The pointwise kernel error is at most $`B^{-20}P_{\rm car}(h')P(h)|c_P(e,e)|`$, using the norm inequality for the padded embedding. The carrier integral of an error bounded by $`aP_{\rm car}`$ costs at most $`2|\phi(g_1)|aBJ`$. Substitute $`a=B^{-20}P(h)|c_P(e,e)|`$. The result is

```math
|K_x(h)-F_0(h)|\le 2B^{-19}L P(h)=\delta P(h),\quad
 \delta=2B^{-19}L. \tag{3}
```

One choice of coefficients at x must work for **all** h. The function $`K_x`$ has weight $`u-v`$. Equations (1) and (3) now apply to the same function. This step uses the sparse approximation, finite expansion and carrier evaluation identities. It would fail if the model changed with x.

## 4. Rotation and reproduction

Here is the analytic identity used twice. For a holomorphic function A of weight u, a rotation $`r_\theta`$ with diagonal entries $`\exp(2\pi i\theta o(i))`$ and the corresponding weight character $`\chi_u`$, one has

```math
\int_0^1 A(r_\theta h)\chi_u(\theta)^{-1}\,d\theta=m_u(h)A(e). \tag{4}
```

The average uses probability measure over a full turn. We need the dominant-weight circle-mean theorem as an input, since u may only be dominant within each sign. At each place add $`c_i=2\sum_j|u_j|`$ on positive indices and 0 on negative indices. This preserves ordering inside the blocks and offsets the largest possible deficit across them. Write D for the product of weight minors of c just in this paragraph. It is a power product of invertible principal blocks, so $`D(h)\ne0`$ and $`D(e)=1`$. Apply the dominant theorem to AD. Its rotation factor is $`\chi_{u+c}=\chi_u\chi_c`$. Since $`D(r_\theta h)=\chi_c(\theta)D(h)`$, the factor $`\chi_c`$ cancels. Dividing by $`D(h)`$ leaves the quotient of the shifted minors by D, the definition of $`m_u`$. This proves (4) given that dominant theorem. See [ModelFunction 184–230](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/ModelFunction.lean#L184-L230).

Suppose $`A\overline{m_u}`$ is integrable. Left multiplication by $`r_\theta`$ preserves Haar measure, so the integral of the rotated product is independent of the angle. Its integral of absolute values is also unchanged, hence finite after averaging in the angle. Fubini permits us to reverse the integrals. Since the weight character has size one, its complex conjugate is its reciprocal. Thus

```math
\begin{aligned}
 \int_H A(h)\overline{m_u(h)}\,dh
 &=\int_H\overline{m_u(h)}\int_0^1 A(r_\theta h)\chi_u(\theta)^{-1}d\theta\,dh\\
 &=\int_H\overline{m_u(h)}m_u(h)A(e)\,dh=IA(e).
\end{aligned}\tag{5}
```

This derives the reproducing identity used below from (4), as in [ModelFunction 239–260](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/ModelFunction.lean#L239-L260). This identity on H is separate from the quotient formula used in (1).

## 5. One fixed function inside the average

Assume $`y\ne0`$, choose a peak z of Y, and write $`Z=|Y(z)|>0`$. The torus weight law $`Y(zr_\theta)=\chi_u(\theta)Y(z)`$ shows each $`z r_\theta`$ remains a peak. For each angle separately let $`K_\theta=K_{zr_\theta}`$ be an admissible approximation. Reserve $`K=K_z`$ for the one at angle zero. Put

```math
W_\theta(h)=\overline{Y(zr_\theta h)\chi_u(\theta)^{-1}} .
```

Its size is at most $`2Z`$. The conjugate of Y is y, so at the given angle equation (1), multiplied by the constant $`\overline{\chi_u(\theta)^{-1}}`$, gives $`\int W_\theta K_\theta m_v=0`$. By (3),

```math
|K-K_\theta|\le |K-F_0|+|F_0-K_\theta|\le2\delta P .
```

The same bound $`|K_\theta|\le(C+\delta)P`$ holds for each approximant because $`P\ge1`$. Equation (2) gives absolute integrability at each angle. Subtracting that zero integral gives

```math
\left|\int_H W_\theta K m_v\,dh\right|
 \le\int_H 2Z\,2\delta P |m_v|\,dh\le4Z\delta BI . \tag{6}
```

We never average the family $`K_\theta`$. Even if no measurability in $`\theta`$ were supplied for this choice, (6) holds for the **fixed** K.

Now set $`A=K m_v`$. Its weight is $`u-v+v=u`$ and $`A(e)=K(e)`$. The continuous integrand $`W_\theta(h)A(h)`$ is bounded by $`2Z(C+\delta)P(h)|m_v(h)|`$, integrable on the product of the probability circle and H by (2). Thus it is legitimate to average (6), take the absolute value of the average bounded by the average of absolute values, and interchange the integrals. By (4) applied to $`h\mapsto Y(zh)`$, the mean of W is $`\overline{Y(z)}\,\overline{m_u(h)}`$. The integral of $`|A\overline{m_u}|`$ is finite because the mean of $`W A`$ is integrable and $`Y(z)\ne0`$. Equation (5) now applies. The averaged integral equals

```math
\overline{Y(z)}\int_H A\overline{m_u}\,dh=\overline{Y(z)}I K(e).
```

Its size $`ZI|K(e)|`$ is at most the right side of (6). Divide by the positive $`ZI`$, obtaining $`|K(e)|\le4\delta B`$. At e equation (3) has error at most $`\delta`$, whence

```math
0<L\le |K(e)|+\delta\le(4B+1)\delta=(8B+2)B^{-19}L .
```

For $`B\ge2`$, $`8B+2\le9B<16B\le B^{19}`$. The right side is strictly smaller than L. This contradicts $`L>0`$. Therefore y is zero. See [ThetaKernelEstimates 900–1050](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L900-L1050).

## 6. What this proves for C23

Positive dimension, still supplied separately, lets us pick $`y\ne0`$. By contrapositive choose $`i,\zeta`$ with $`J_i(y,\zeta)\ne0`$. Set every other component of the gluing test to zero. The right side of the gluing identity is then a nonzero fixed glue factor times that one nonzero integral. Every twist factor multiplying the corresponding pairing on the left must therefore be nonzero. This justifies the Hecke ratios in [C23 §5](c23-exchange-application-20261228.md) conditional on these exact results. It supplies no numerical bound for determinants and no proof of input A by itself.

**A failed weakening.** In a two-angle, two-coordinate model take $`W_1=(1,0), W_2=(0,1)`$, with $`K_1=(0,1), K_2=(1,0)`$. Both matched dot products vanish. Holding $`K_1`$ fixed instead gives average $`(0+1)/2=1/2`$. Equation (6) pays for this change. Simply replacing $`K_\theta`$ by K inside a zero identity would be invalid.

**Remaining foundations.** The argument still needs the construction and dimension of the good-form space, the cusp estimates, sparse theta approximation, polynomial and finite expansion identities, complementary quotient reproduction, dominant-weight projection, and local formal-degree and tail bounds. The school companion explains how those statements are used. It does not supply all their proofs. The source check here is against the shorter revision, separate from the original kernel verification.
