# Divisibility of the composite lift at an exceptional prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

## Abstract

At an exceptional prime, the available bound for the unmodified chain of theta lifts is weaker than the error budget allows. We recover the required bound on a submodule of integral source forms. One summand is the image of a product of scaled Hecke operators. The other is obtained by multiplication by an explicit power of the prime. From the stated local inputs we bound both summands’ valuations from below and bound the determinant cost of restricting to their sum.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It covers one local estimate in Levent Alpöge’s argument developed with Claude. No human mathematician has reviewed it.

## 1. Statement and notation

Fix admissible data for the arithmetic proof. The notation follows Liu’s preprint, *The Rhythm of Primes*, §§8, 13, 18 and 19. Here $`m`$ is the number of lifts, $`f`$ is the number of infinite places of the coefficient field $`E`$, $`b>1`$ is the high weight, $`x_1`$ is the second counting cutoff, and $`a=xb`$ is the long row length. Infinite places are labelled by the units modulo $`q_1`$. An $`a`$-place has label 1 modulo $`q_0`$, where $`q_0`$ divides $`q_1`$. Write $`\Phi_a`$ for their set. The source has complex dimension $`D_X`$.

Let $`p<x_1`$ be an exceptional prime. This means $`\chi_K(p)=-1`$ for $`K=\mathbb Q(\sqrt{-d})`$, $`p\not\equiv\pm1\bmod m`$, and the order $`o_0`$ of the place label of $`-p`$ modulo $`q_0`$ is odd and at most $`r_p`$. Here $`r_p`$ is the least integer with $`m\le p^{r_p}`$. At a chosen $`p`$-adic place $`\iota`$ of the complex coefficients, normalize the valuation by $`v_p(p)=1`$. Write $`\mathcal O`$ for the valuation ring, $`M`$ for the $`\mathcal O`$-module of integral source forms, and $`M_{\rm ram}`$ for its intersection with the ramified source subspace.

The output of a chain has a $`p`$-adic gauge at each finite adelic argument $`g`$, measured with the integral lattice at $`g`$. A *valuation bound* $`v_p(F)\ge h`$ means that at every $`g`$ the gauge of $`F(g)`$ is at most $`p^{-h}`$. The gauge is homogeneous for scalars and satisfies the nonarchimedean triangle inequality. Let $`B_{\vartheta,\Psi}`$ be the composite lift, meaning the chain of $`m`$ lifts with the glued datum of $`\Psi`$, already restricted to the final space $`Y_m`$. It is complex-linear on the full source. A permitted pair consists of a twist $`\vartheta`$ whose set of places $`Q`$ has level norm prime to $`p`$ and a chain datum $`\Psi`$ for $`\vartheta`$. Liu’s Proposition 19.2(b) supplies a weak chain datum $`\Psi'`$ for which $`B_{\vartheta,\Psi}=R_{\vartheta,\Psi'}`$ on the full source, where $`R`$ is the restricted chain. Both local gauge estimates below apply to this same $`R`$. [Liu, Definition 16.6 and Proposition 19.2(b)](https://hexagonmath.org/pdf/2611.01236v1#page=124) · [The passage to the restricted chain](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L376-L403)

Let $`g_p`$ be the requested gain in valuation. In the notation of Liu §19.1 this is $`m(\sum_{\tau\in\Phi_a}s_p(a,\tau)+kF_p)`$, where $`k`$ is the source rank and $`F_p=\sum_\tau s_p(w(\tau),\tau)`$, summed over all infinite places. The weight $`w`$ equals $`b`$ on the designated high-weight places and $`a/x_1`$ elsewhere. For this inert prime $`s_p(y,\tau)=\sum_{e\ge1,\ e\ \mathrm{odd}}(y/p^e-w(u(-p^e)\tau))_+`$, with $`z_+=\max(z,0)`$. Here $`u(t)`$ is the place label of the residue class of $`t`$ in the cyclotomic modulus of the data, with the identity label used if that class is not invertible. Only finitely many positive summands occur, since the weights are positive. The same $`g_p`$ occurs in every bound below. At an exceptional prime put

```math
\lambda_p=\frac{fa(\log b)^2}{p},\qquad j_p=\left\lceil\frac{2mfa}{p}\right\rceil.
```

All quotients in these expressions are real before taking the ceiling.

**Definition 1 (determinant cost).** For $`\mathcal O`$-submodules $`U,W`$ in a common vector space, the cost of sending $`U`$ into $`W`$ is at most the integer $`c\ge0`$ if for each family $`v_1,\ldots,v_n`$ in $`U`$ there is an $`n\times n`$ matrix $`A=(a_{ik})`$ over $`\mathcal O`$ with $`\det A\mid p^c`$ such that $`\sum_k a_{ik}v_k\in W`$ for every $`i`$. Divisibility of the determinant means $`v_p(\det A)\le c`$. The definition applies even when $`W`$ is not contained in $`U`$, or the modules have no finite basis.

**Theorem 2 (exceptional-prime branch of the composite-lift estimate).** There is an $`\mathcal O`$-submodule $`S`$ of $`M_{\rm ram}`$ of determinant cost at most an integer $`c\le\lambda_pD_X`$ from $`M_{\rm ram}`$, such that for every permitted $`\vartheta,\Psi`$ and $`\phi\in S`$,

```math
v_p(B_{\vartheta,\Psi}\phi)\ \ge\ g_p-2\lambda_p. \tag{1}
```

The submodule can depend on $`\iota`$ and works for all permitted twists and chain coefficients. The all-prime local statement uses the common cost allowance $`2\lambda_pD_X`$. The sharper exceptional-branch cost $`\lambda_pD_X`$ is the conclusion of IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow before intersection with the ramified source. [Product estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L331-L355)

## 2. The local inputs

The following results of the underlying construction are inputs. They apply to the same mark, source, gauge and prime. The written references are to Liu’s preprint, version 1.

1. **Places and marks.** Each infinite place $`\tau`$ induces through $`\iota`$ a finite place $`w_\tau`$ above $`p`$. Each pair $`w_\tau,\overline{w_\tau}`$ induced by an $`a`$-place consists of two distinct places, both induced by $`a`$-places. The partner of an $`a`$-place at an odd collision exponent induces the conjugate finite place. A collision starts with an $`a`$-place $`\tau`$ and an odd exponent $`e\ge1`$ for which the partner $`u(-p^e)\tau`$ is also an $`a`$-place. The loss count includes it only if neither place is marked. This is the orbit description in Liu, Lemma 19.6(a)–(c). Choose one member of each conjugate pair and put the chosen places into $`\mathcal L`$. Then $`\mathcal L`$ is a *full mark*. In particular $`S_{\mathcal L}=\{\tau:w_\tau\in\mathcal L\}`$ meets every collision. To check this last point, if the first place of a collision is unmarked, its partner induces the conjugate prime, which is marked. There are at most $`f`$ marks. [Exceptional primes and collisions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L110-L125) · [Liu, Lemma 19.6](https://hexagonmath.org/pdf/2611.01236v1#page=127)

2. **Moving the operators through the chain.** Let $`A_\ell=a\,\#\{\tau\in\Phi_a:w_\tau=\ell\}`$ and $`Y_\ell=p^{A_\ell}T_\ell`$, where $`T_\ell`$ is the Hecke action of the double coset of $`\operatorname{diag}(\varpi I_{r_p},I)`$ at $`\ell`$, with $`\varpi`$ a uniformizer. The action sums the finitely many translates in the double coset. Let $`Y`$ be the product of the $`Y_\ell`$ in a fixed order. For $`0\le j<m`$, write $`\nu_p=r_p f(n_m+r_p)`$, where $`n_m`$ is the rank after the last lift. Let $`c_j(\sigma)`$ count the columns at $`\sigma`$ of height less than $`n_{j+1}`$ other than height one.

   For a set of places $`S`$, read the diagrams up to heights strictly below $`n_{j+1}`$. Let $`B_j`$ count their boxes before deletion and $`D_{j,S}`$ count their boxes lost by deleting the height-one columns at the places in $`S`$. The bound $`\beta_p(j,S)`$ is the predicted divisibility (Liu, Theorem 12.12) of the remaining diagrams, plus $`\gamma_pD_{j,S}`$, minus $`f n_{j+1}^3(1+\log_p\max(B_j,1))`$. For the inert prime here, $`\gamma_p=\sum_{e\ge1,\ e\ \mathrm{odd}}p^{-e}=p/(p^2-1)`$. Set $`\beta_j=\beta_p(j,S_{\mathcal L})`$ and $`L_j=r_p\sum_{\sigma\in S_{\mathcal L}}c_j(\sigma)-\beta_j`$. [Formal column counts and bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L41-L62)

   On transferring one copy of $`Y`$ to each lift, the gauge of $`R_{\vartheta,\Psi'}(Y^m v)`$, for $`v\in M`$, is at most

```math
p^{\sum_{j<m}(\#\mathcal L\,\nu_p+L_j)}
```

   Each transported operator at $`\ell`$ contributes $`p^{\nu_p-A_\ell}`$ to the gauge bound, and the kernel contributes $`p^{\sum_\ell A_\ell+L_j}`$. The $`A_\ell`$ cancel at that step. The transfer result supplies one map on the data that works for every translate in the support of $`\Psi'`$ and commutes with the stated level action there. The resulting chain estimate uses the integrality of the weak datum’s coefficients at $`p`$. These transfer and kernel estimates are inputs. [Liu, Theorem 19.8(a)–(b)](https://hexagonmath.org/pdf/2611.01236v1#page=129) · [Single transfer and full chain bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L868-L1027)

3. **Counting losses.** Put $`h=\#(\Phi_a\cap S_{\mathcal L})`$. Since no collision is left outside the mark, Liu Theorem 19.4(b) gives

```math
\beta_j\ \ge\ g_p/m+h\,a/x_1-\lambda_p/m .
```

Liu Lemma 19.6(d) gives

```math
\#\mathcal L\,\nu_p+r_p\sum_{\sigma\in S_{\mathcal L}}c_j(\sigma)
       \ \le\ \lambda_p/m+h\,a/x_1 .
```

The surplus $`a/x_1`$ at a marked long row comes from $`e=1`$. Its partner has weight at least $`a/x_1`$, and $`a/p\ge a/x_1`$. It follows that $`(a/p-w(\tau'))_++a/x_1\le a/p`$, which is paid by the deleted row's contribution. This is the row comparison behind the first inequality. [Marked row comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L296-L326)

For an integral input with no Hecke operators inserted, Liu Proposition 19.5(b) bounds the valuation of $`R_{\vartheta,\Psi'}`$ below by $`g_p-\lambda_p-mC_p`$. Here $`C_p=\sum_{(\tau,e)\ {\rm collision}}a p^{-e}`$ with no place exempted. There are at most $`f`$ choices of $`\tau`$, and $`e`$ is positive and odd, so $`C_p\le fa\,p/(p^2-1)\le2fa/p`$. This geometric estimate applies to the exceptional case as well. [Liu, Theorem 19.4 and Proposition 19.5](https://hexagonmath.org/pdf/2611.01236v1#page=125) · [Liu, Lemma 19.6(d)](https://hexagonmath.org/pdf/2611.01236v1#page=127) · [Collision bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L137-L165)

4. **The one-edge determinant estimate.** For each marked $`\ell`$ and integer $`j\ge0`$, $`Y_\ell`$ preserves $`M`$, and the cost from $`M`$ to $`Y_\ell M+p^j M`$ is at most an integer bounded by

```math
D_X\left(\frac{12A_\ell}{mp}+\frac{j}{m^2 f}\right). \tag{2}
```

This is the single-operator part of Liu Theorem 19.9. The underlying elementary-divisor estimate is his Theorem 21.14. It applies to the edge operator with block sizes $`r_p,k-r_p`$ in the alternating Frobenius cycle at $`\ell,\bar\ell`$, over the coefficient valuation ring with $`p`$ a nonunit. The [edge-model note](hecke-edge-elementary-divisors.md) compares Proposition 19.10 to the local operator and checks the degree hypotheses.

Here is the constant calculation used in (2). Put $`P=p^{o_0}`$ and let $`L`$ be the length of the Frobenius cycle, so $`A_\ell=aL/2`$. The degree estimate uses $`c_{\rm div}=La(P^{-2r_p}+r_p^2/(kP))`$. Since $`P\ge p`$, $`r_p\ge1`$ and $`p^{r_p}\ge m`$, one has $`P^{2r_p}\ge mp`$. For the other term, $`r_p\le m`$ because $`p^m\ge2^m\ge m`$. The scale conditions give $`m\le2\sqrt x`$, $`m\ge10{,}000`$, hence $`x\ge4`$, and $`k\ge r/2\ge x^5/2`$, where $`r`$ is the target rank. Hence $`m r_p^2\le m^3\le x^3\le x^5/2\le k`$. Thus $`r_p^2/(kP)\le1/(mp)`$ and $`3c_{\rm div}\le 6La/(mp)=12A_\ell/(mp)`$. The theorem's other term is $`j/(m^2f)`$. [Rank and lift count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L107-L122) · [Rank comparison and squared lift count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L67-L107) · [Lower bound on the lift count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L435-L436) · [Formal constant bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L105-L137)

The scale inequality also used below is

```math
14fa+p/m\le fa(\log b)^2.
```

Indeed $`p<x_1\le b\le a`$, $`m,f\ge1`$, and $`\log b\ge4`$ by the admissible scale conditions. Thus $`p/m\le fa`$ and $`14fa+p/m\le15fa\le fa(\log b)^2`$. [Liu, Theorem 21.14](https://hexagonmath.org/pdf/2611.01236v1#page=152) · [Exact scale inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L294-L327)

## 3. Proof of Theorem 2

**Valuation on the image.** In $`L_j=r_p\sum c_j-\beta_j`$, bound $`\beta_j`$ below by the first inequality of Input 3. Bound the remaining terms above by the second inequality. This gives

```math
\#\mathcal L\,\nu_p+L_j
 \le (\lambda_p/m+h a/x_1)
       -(g_p/m+h a/x_1-\lambda_p/m)
 = (2\lambda_p-g_p)/m.
```

The allowance $`ha/x_1`$ earned by marking the long rows appears on both sides. Sum over $`j=0,\ldots,m-1`$. Input 2 bounds the gauge on $`B_{\vartheta,\Psi}(Y^m v)`$ by $`p^{2\lambda_p-g_p}`$ for every $`v\in M`$. Equivalently its valuation is at least $`g_p-2\lambda_p`$.

**Valuation on the multiple of $`p`$.** Input 3 gives $`mC_p\le2mfa/p\le j_p`$. Linearity and $`v_p(p)=1`$ give

```math
v_p(B_{\vartheta,\Psi}(p^{j_p}v))
 \ge j_p+g_p-\lambda_p-mC_p
 \ge g_p-\lambda_p .
```

Both summands therefore meet (1) on
$`S_0=Y^m M+p^{j_p}M`$: write an element as $`Y^m v+p^{j_p}w`$ and use the nonarchimedean triangle inequality at every argument. Input 2 was uniform in all permitted twists and chain coefficients, so this submodule works for all of them.

**Determinant cost of a product.** Fix $`j=j_p`$. Suppose two operators $`P,Q`$ preserve $`M`$, with costs at most $`c_P,c_Q`$ to $`PM+p^jM,QM+p^jM`$, respectively. Given a finite family from $`M`$, apply the matrix for $`P`$ first. Each resulting vector has the form $`P u_i+p^j v_i`$, $`u_i,v_i\in M`$. Apply to this family the matrix that sends the family $`(u_i)`$ into $`QM+p^jM`$. Since $`P`$ is $`\mathcal O`$-linear and preserves $`M`$, the final vectors belong to $`PQM+p^jM`$. The combined determinant divides $`p^{c_P+c_Q}`$ by multiplication of determinants. Repeated application to the ordered product $`Y^m`$ costs at most $`m`$ times the sum of the individual upper bounds in (2). No commutativity of the operators or basis of $`M`$ was used.

Each $`a`$-place induces one finite place, so $`\sum_{\ell\in\mathcal L} A_\ell\le fa`$, and $`\#\mathcal L\le f`$. Also $`j_p\le 2mfa/p+1`$. The integer determinant cost of $`S_0`$ from $`M`$ is therefore bounded by $`D_X`$ times

```math
\begin{split}
 m\sum_{\ell\in\mathcal L}
 \left(\frac{12A_\ell}{mp}+\frac{j_p}{m^2 f}\right)
 &\le \frac{12fa}{p}+\frac{2mfa/p+1}{m}\\
 &=\frac{14fa+p/m}{p}
 \le\frac{fa(\log b)^2}{p}=\lambda_p .
 \end{split}
```

Take $`S=S_0\cap M_{\rm ram}`$. Apply the same correcting matrix to a family from $`M_{\rm ram}`$. Its entries are integral, so combinations stay in $`M_{\rm ram}`$, and by construction land in $`S_0`$. This preserves the determinant bound. The valuation statement already holds on $`S_0`$, and hence on $`S`$. $`\square`$

## 4. A finite example of the correction

This example illustrates the algebraic combination independently of the automorphic input. Over the ring of 5-adic integers let $`M=\mathbf Z_5^2`$, $`Y=\operatorname{diag}(1,5)`$, $`m=2`$ and $`j=1`$. Then

```math
Y^2M+5M=\mathbf Z_5\oplus5\mathbf Z_5.
```

Indeed the second coordinate of each summand is divisible by 5, and every pair $`(u,5v)`$ is $`(u,0)+(0,5v)`$ in the sum. The same description holds for $`YM+5M`$. Here is the correction for any finite family. If all second coordinates are divisible by 5, use the identity matrix. Otherwise some family member has second coordinate a unit. Use integral multiples of that vector to clear the second coordinates of all other members, then multiply that vector by 5. These operations have combined determinant 5. The standard basis needs at least that much, since every coefficient of the second basis vector in the corrected family is divisible by 5. Thus the cost for one application of $`Y`$ is one and the cost for $`Y^2`$ is also one. Adding the two individual costs would only give the upper bound two. On $`Y^2M`$ the functional $`F(u,v)=25u+v`$ has valuation at least two, and on $`5M`$ it has valuation at least one. It has valuation at least one on their sum. Taking $`j=0`$ gives the whole module and loses the bound, witnessed by $`F(0,1)=1`$.

## 5. From local valuation to the index bound in Theorem A(b)

Use the explicit local allowance $`e_p=2\lambda_p`$ at an exceptional prime, as in the all-prime construction. Put $`h_p=\lfloor g_p-e_p\rfloor`$. For $`\phi\in S`$ and each permitted twist and chain datum, (1) gives $`v_p(B_{\vartheta,\Psi}\phi)\ge g_p-e_p\ge h_p`$. Multiplication by $`p^{-h_p}`$ therefore makes that output integral. Factors at the other primes are $`p`$-adic units. The seesaw comparison and the integral target projection carry this property to the normalized target vector for all twists with level prime to $`p`$.

For a family from $`M_{\rm ram}`$, the correcting matrix first moves its members into $`S`$ at determinant cost at most $`e_pD_X`$. Linearity gives the same matrix on their images. The full source dimension satisfies $`D_X\le2\dim S_{\rm ram}`$, where $`S_{\rm ram}`$ is the complex ramified source space. The one-translate index bound totals the local costs with weights $`\log p`$, using $`\sum_p e_p\log p\le fa(\log b)^3`$. This is the use of the local estimate in A(b). The normalization in the pinned proof uses a chosen witness for the all-prime inequalities. The argument applies to any witness with those properties, including the explicit allowances here. [All-prime witness and gain factor](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L93) · [Target integrality and index](a-local-integrality-index.md)

The squared-norm calculation in A(a) uses the size of the rational multiplier $`c_B=\prod_p p^{-h_p}`$. At the ordinary absolute value, this prime contributes $`-h_p\log p\le(-g_p+e_p+1)\log p`$ to $`\log c_B`$. A squared norm contributes twice that logarithm. This bound cancels the ordinary-size gain and retains the local error and rounding cost. The calculation needs the error budget and rounding bound. The determinant correction enters the separate index argument. [Liu, Lemma 20.7](https://hexagonmath.org/pdf/2611.01236v1#page=141) · [Squared-norm calculation](theorem-a-squared-norm.md)

## 6. Exact correspondence

The proof here starts from Inputs 1–4 and writes out the cancellation, the cost of the product and the intersection with the ramified forms. The jet divisibility and kernel gauges (Liu 13.21, 17.5 and 19.4), the transfer of Hecke operators (19.7–19.8), the orbit and size facts (19.6), the one-edge estimate (21.14) and its identification with $`Y_\ell`$ (19.10) are used by citation. Liu’s Theorem 19.8(c) and the product part of Theorem 19.9 give the earlier written route to the estimate.

In the readable source, IsWeakChainDatum.gaugeLe_restrictedChain_of_isFullMark gives gauge at most $`p^{\,2\,\mathrm{loss}(p)-\mathrm{gain}(p)}`$ on $`Y^mM`$ for every permitted datum. IsMarked.isOntoUpToColength_prod_scaledHeckeOperator_pow bounds the cost to $`Y^mM+p^{j_p}M`$ by $`c\le\mathrm{loss}(p)D_X`$. At an exceptional prime $`\mathrm{loss}(p)=\lambda_p`$. The exceptional branch of exists_colengthDvd_gaugeLe_compositeLift combines the gauge bounds and records the common larger cost $`2\lambda_pD_X`$. The subsequent all-prime statement intersects its submodule with the ramified source. [Formal gauge and product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L255-L355) · [Local and all-prime declarations](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L526)

The pinned readable edition defines [gain, loss and exceptionality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L66-L119), [the local form gauge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L164-L185), and [determinant cost and its composition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L29-L132). See [definitions of marks](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L54-L75), [collision removal and low-column allowance](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L490-L559), [one-lift transfer and full chain bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L868-L1027), [elementary divisors in the edge model](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L769-L864), and [the complete local statement and its exceptional branch](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L526). The [marked and scalar valuation estimates and product inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L222-L349) give the exact order of the intermediate bounds.
