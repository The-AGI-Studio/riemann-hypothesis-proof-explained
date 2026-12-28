# The finite transfer to the normalized Poincaré image

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix a rational prime $`\ell`$, an embedding $`\iota`$ above it and a translate $`s`$ in the finite group $`H`$ of chosen reductions. Let $`\mathscr S`$ be the full source space, $`\mathscr S^{\mathrm{ram}}`$ its ramified subspace and $`\mathscr S^{\mathrm{int}}_\iota`$ the integral lattice in $`\mathscr S`$ at $`\iota`$. The determinant correction starts with the $`\mathcal O_\iota`$-module $`\mathscr M_\iota=\mathscr S^{\mathrm{int}}_\iota\cap\mathscr S^{\mathrm{ram}}`$, where $`\mathcal O_\iota`$ is the valuation ring. Write $`S_\iota`$ for the correcting module supplied by the combined local estimate.

For $`\phi\in S_\iota\cap\mathscr S^{\mathrm{ram}}`$, the normalized image

```math
P_s\phi=c_B\,\rho(|H|e_0)\rho(s)z,\qquad
 z=c_{\rm ss}^{-1}\mathcal P\phi ,
```

lies in the twisted target lattice at $`\iota`$. Here $`\mathcal P`$ is the Poincaré map, $`c_{\rm ss}\ne0`$ is its seesaw scalar, $`\rho`$ is the chosen finite-group action on principal-level forms on $`Y_0`$, and $`e_0`$ is the central idempotent selecting the good forms. The scalar $`c_B`$ is rational and will be specified below. This gives the missing lower-lift and projection calculation used in *From local divisibility to the index bound in Theorem A(b)*. [Liu, Propositions 20.5 and 20.6](https://hexagonmath.org/pdf/2611.01236v1#page=139) · [Liu, proof of Theorem A(b)](https://hexagonmath.org/pdf/2611.01236v1#page=141)

## Hypotheses and sizes

| Input | Source and use |
| --- | --- |
| The same arithmetic datum and chain length $`m`$ are used throughout. An $`m`$-fold twist $`\vartheta`$ has no trivial tame power of exponent $`1,\ldots,m`$ at any place in its modulus $`Q(\vartheta)`$. Eligibility at $`\ell`$ is $`\gcd(\ell,\operatorname{Nm}Q(\vartheta))=1`$. | *Choosing the field, places and levels* fixes $`m`$ and the levels. [The twist condition][mfold] and [the target-lattice definition][target] specify the twist and the eligibility test. The modulus norm in this test is distinct from the level prime $`N`$. |
| The combined error gives $`g_\ell,e_\ell`$, one $`S_\iota`$ at the fixed embedding, and, for each finite family $`\phi_i\in\mathscr M_\iota`$, a square correction matrix $`A`$ over $`\mathcal O_\iota`$ carrying its combinations into $`S_\iota`$. Its determinant divides $`\ell^{j_\ell}`$, with $`j_\ell\le e_\ell\dim_{\mathbf C}\mathscr S`$ for the full source space $`\mathscr S`$. On ramified elements of that module, every eligible twist and every valid chain datum has output gauge at most $`\ell^{e_\ell-g_\ell}`$ at every finite point. | *Combining the errors at all primes* supplies this uniform estimate with its four local inputs, including the level-prime colength and gauge. [The formal error choice and module][error] states the required quantifier order. The determinant bound enters the finite-family index. |
| The gain and error both vanish outside the union of the small non-split primes $`\ell<x_1`$ and $`\{N\}`$. | In *Choosing the field, places and levels*, “Rounding the weights’ scale” supplies $`x_1`$, and “The principal primes and the last level” supplies the prime $`N\ge x_1`$. The [gain-exponent and normalization formulas][gain] and [local norm calculation][localnorm] use these to identify the support. |
| The scaled seesaw selects one nonzero $`c_{\rm ss}`$ before choosing any twist. For each twist, its chain datum $`\Psi_\vartheta`$ works for every ramified $`\phi`$. | *The scaled seesaw identity* gives this choice. [The normalized maps and seesaw equality][maps] fix the domain, the scalar and the algebraic-form equality. |
| The finite group $`H`$ is the product of the designated residue general linear groups at the chosen places above $`p_0,p_1`$. The terminal first-block lift of $`u\in H`$ fixes the remaining diagonal residue blocks and is the identity in the twist reductions. | In *Choosing the field, places and levels*, “The principal primes and the last level” and “How the chosen primes split” supply $`p_0,p_1`$ and the split residue places. [The lower-chain law][rowlaw] and [the first-block lift][block] supply the standard integral level and the residue matrices. The projection uses the exact group order. |
| The Weyl gauge is the sup norm after embedding coefficients and moving by the inverse finite point in the Weyl representation. Standard-level elements and their inverses act integrally in those lattice coordinates. | [Gauge covariance and homogeneity][gauge], [integrality of the standard level][std] and [the definition of an integral level form][forms] apply at every finite argument. |
| $`e_0`$ is central and idempotent. The target consists of the good principal-level forms, and its test at $`\vartheta`$ is the lower lift with the terminal level and character. | [Centrality and idempotence][central], [the good projection][good], [the target map][theta] and [the target membership test][target]. |

## The two lower maps and the local scalar

Write $`L_\psi`$ for the lower chain from principal-level forms on $`Y_0`$ to algebraic forms on $`Y_m`$, where $`\psi`$ is the tame character of $`\vartheta`$. The map $`L_\psi^{\rm lev}`$ gives the same values with the terminal level and character imposed. The map $`\Theta_\vartheta`$ is $`L_\psi^{\rm lev}`$ restricted to the good forms. The last level reduces to the identity at the chosen places and to a block upper triangular group at the twist places. Its character is the product of the edge characters on the determinants of the blocks after the first. Thus we may use the seesaw equality as an equality of values and then apply the target test in its declared level space. [Terminal level and character][rowlevel] · [Restriction to the target][theta]

Fix $`\phi\in S_\iota\cap\mathscr S^{\rm ram}`$ and any eligible $`m`$-fold $`\vartheta`$. The latter gives an ordinary twist for the seesaw. Linearity absorbs $`c_{\rm ss}^{-1}`$ in $`z`$, so for the selected valid $`\Psi_\vartheta`$

```math
L_\psi z=B_{\vartheta,\Psi_\vartheta}\phi .
```

Put $`d_p=\lfloor g_p-e_p\rfloor`$ and $`c_B=\prod_{p\ {\rm small\ non\!-\!split}\ {\rm or}\ p=N}p^{-d_p}`$. With $`|\ell|_\ell=\ell^{-1}`$, the other rational primes in the product have norm one at $`\iota`$, so $`|\iota(c_B)|_\ell=\ell^{d_\ell}`$. If $`\ell`$ is outside the product, $`d_\ell=0`$ and the same formula holds. For each finite $`h`$, writing $`\gamma_h`$ for the Weyl gauge at $`h`$, we now have

```math
\gamma_h(c_B(L_\psi z)(h))
 \le \ell^{d_\ell}\ell^{e_\ell-g_\ell}\le1 .
```

The last inequality is precisely $`d_\ell\le g_\ell-e_\ell`$. The corrected source module was fixed before $`\vartheta`$ and $`\Psi_\vartheta`$ were chosen. [Scaled inclusion and seesaw][maps] · [Local normalizer][localnorm] · [Local transfer in the formal proof][transfer]

## The terminal translate and the projection

Let $`k_\psi(u)`$ be the standard-level first-block lift of $`u\in H`$ on $`Y_m`$. At the chosen reductions it is $`\operatorname{diag}(u,1)`$, and at the twist reductions it is the identity. The lower-chain law evaluates each later diagonal block by its determinant character. Each such determinant equals $`1`$ for this lift. The first block remains the input action $`\rho(u)`$, which gives

```math
(L_\psi(\rho(u)z))(g)=(L_\psi z)(g k_\psi(u)).
```

Since $`\rho(t)\rho(s)=\rho(ts)`$, with the order $`ts`$, linearity gives

```math
(\Theta_\vartheta P_s\phi)(g)=
 \sum_{t\in H} |H|e_0(t)\,c_B(L_\psi z)(g k_\psi(ts)),
```

where $`e_0(t)`$ is the coefficient of $`t`$ in the group algebra. Centrality gives $`\rho(|H|e_0)\rho(s)=\rho(s)\rho(|H|e_0)`$, so $`P_s\phi`$ belongs to the good target and is the translate of $`P_1\phi`$. [First-block law][block] · [Projected value formula][project]

Two elementary facts let us estimate the sum at $`g`$. First, for a fixed vector $`v`$, its coordinates at $`gk`$ are obtained from its coordinates at $`g`$ by applying the Weyl matrix of $`k^{-1}`$ at the weight embeddings. The standard-level condition makes both $`k`$ and $`k^{-1}`$ integral at every place over $`\ell`$. Both Weyl matrices therefore preserve the integral module. Each matrix has operator norm at most one for the sup norm, so $`\gamma_{gk}(v)=\gamma_g(v)`$. We use this for the specific vector $`v=c_B(L_\psi z)(gk)`$, already bounded at $`gk`$. [Gauge covariance][gauge] · [Standard level][std]

Second, let $`\lambda`$ be left multiplication on the regular representation $`\mathbf C[H]`$. In the basis indexed by $`H`$, left multiplication by a group element has trace $`|H|`$ at the identity and trace zero otherwise. Expanding $`e_0`$ therefore gives

```math
|H|e_0(t)=\operatorname{tr}\bigl(\lambda(t^{-1})\lambda(e_0)\bigr).
```

The central idempotent acts as the identity on its image and zero on its kernel. Both spaces are invariant under $`\lambda(t^{-1})`$. The displayed trace is the trace of $`t^{-1}`$ on that image, whose eigenvalues are roots of unity because $`t`$ has finite order. Their sum is an algebraic integer. Its image under $`\iota`$ has absolute value at most one, since a root of absolute value greater than one cannot satisfy a monic polynomial with coefficients of absolute value at most one. [Character integrality][charint] · [Character of a scaled central projection][charproj]

It follows that each term in the displayed sum has gauge at most one at $`g`$. The nonarchimedean triangle inequality gives the same bound for the sum. The point $`g`$ and the eligible $`\vartheta`$ were arbitrary. Hence $`\Theta_\vartheta P_s\phi`$ belongs to the integral level forms for every eligible $`\vartheta`$, and $`P_s\phi`$ belongs to the twisted target lattice at $`\iota`$. [Pointwise integral forms][forms] · [Twisted target membership][target]

For a finite family $`\phi_1,\ldots,\phi_n\in\mathscr M_\iota`$, take the source correcting matrix $`A`$ over $`\mathcal O_\iota`$. Put $`\phi'_j=\sum_i A_{ij}\phi_i`$. The correction puts $`\phi'_j`$ in $`S_\iota`$, and $`\mathscr M_\iota`$ is an $`\mathcal O_\iota`$-module, so $`\phi'_j`$ remains integral and ramified. Thus $`P_s`$ is defined on each $`\phi_i`$ and $`\phi'_j`$, and linearity gives $`\sum_i A_{ij}P_s\phi_i=P_s(\phi'_j)`$. The pointwise result puts this image in the target lattice at $`\iota`$. The matrix is the same $`A`$, so its determinant still divides $`\ell^{j_\ell}`$. The dimension comparison, summation over primes and union of translates are the index argument in *From local divisibility to the index bound in Theorem A(b)*. [One-translate argument][index]

## A calculation by hand

Use a two-coordinate model at $`5`$ with $`\pi^2=5`$, $`v_5(\pi)=1/2`$, and $`H=\mathbf Z/5\mathbf Z`$. Select the trivial representation, so $`e_0(t)=1/5`$ and $`|H|e_0(t)=1`$ for every $`t`$. Use $`s=2`$ and the integral lifts $`k_a=\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)`$ for the residues $`a=0,\ldots,4`$. Let $`g=\operatorname{diag}(5,1)`$. The two allowed tests have modulus norms $`1`$ and $`7`$. These are model values in lattice coordinates.

For the first test, take the only nonzero unscaled value at $`gk_1`$ to have coordinates $`\pi^{-3}(0,1)`$ there. Put the same coordinate vector at $`gk_3`$ for the second test, with other values in the sum zero. With $`e_5-g_5=3/2`$, both values have gauge $`5^{3/2}`$ and $`d_5=-2`$ gives $`c_B=25=\pi^4`$. The terms come respectively from $`t=4`$ and $`t=1`$, since $`a=t+s\bmod5`$. Moving the corrected vectors to coordinates at $`g`$ applies $`k_1`$ and $`k_3`$. The two projected results are $`\pi(1,1)`$ and $`\pi(3,1)`$, of gauge $`5^{-1/2}`$. Rounding up would use $`c_B=5`$, and dropping $`|H|`$ would divide the actual sum by $`5`$. Either would give gauge $`5^{1/2}`$.

For the twist control, change only the second unscaled value to coordinates $`\pi^{-5}(0,1)`$. The first test still has gauge $`5^{-1/2}`$. The second projected vector becomes $`\pi^{-1}(3,1)`$, of gauge $`5^{1/2}`$. The trivial test alone accepts this planted defect, while target-lattice membership rejects it. The change violates the required unscaled gauge for that second twist.

In a separate source model, take the integral lattice $`\mathbf Z_5^2`$ and the
ramified subspace $`\mathbf Q_5(1,0)`$. The integral ramified vector $`(1,0)`$
becomes $`(5,0)`$ under the matrix $`(5)`$, so it stays ramified and the determinant
divides $`5^1`$. For the integral vector $`(0,1)`$, any singleton matrix whose
determinant divides a nonzero power of $`5`$ has a nonzero entry $`a`$. The image
$`(0,a)`$ lies outside the ramified subspace. This shows why the correction
hypothesis needs the intersection.

[mfold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L355-L389
[target]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L55-L93
[error]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L83
[gain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L85-L104
[localnorm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L151-L166
[maps]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L168-L225
[rowlaw]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L323-L350
[rowlevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L352-L407
[block]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/RowChain.lean#L409-L449
[gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L128-L161
[std]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L186-L188
[forms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L736-L744
[central]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L390-L399
[good]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L130-L136
[theta]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L90-L98
[transfer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L298-L336
[project]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L470-L517
[charint]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Groups/CharacterTheory.lean#L278-L288
[charproj]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Groups/CharacterTheory.lean#L724-L754
[index]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L342-L368
