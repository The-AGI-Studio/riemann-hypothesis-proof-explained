# From standard finite data to the matched-function exchange

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 3, 30 November 2026, Toronto.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It covers the finite-data extension in Levent Alpöge's argument developed with Claude.

The global exchange theorem has two different parts. Its analytic part constructs a Schwartz vector and a nonzero multiplier by comparing theta periods. Its finite algebraic part extends the standard row and column identity to every matched pair. The hypotheses include fixed Weil data and integral weights at the infinite places. The local extension also requires real Schwartz data on both sides, an integrally matched locally constant input, and a nonzero-multiplicity standard generator with an integral left inverse. This note writes out the second part and the passage from functions modulo an ideal to local functions. It uses the analytic standard-data identity as a named premise.

## Statement

Let $`E`$ be the CM field with the fixed Weil data used to define the kernels. Let $`W,V,V'`$ be hermitian spaces on finite index sets $`n,a,b`$. Fix a splitting

```math
\sigma:b\sqcup a\xrightarrow{\sim}n.
```

Let $`s,t,t'`$ be their sign functions and put $`q=\operatorname{negCount}(s)`$. Let $`e`$ be a nonnegative integer, and let $`\mu_\tau`$ be an integer at each infinite place $`\tau`$. Assume

```math
\begin{aligned}
|n|&=|a|+|b|,\\
|a|&=|b|+2e,\\
q&=\operatorname{negCount}(t)+\operatorname{negCount}(t'),\\
2q+2&\le |n|,\\
|n|&\le2\mu_\tau+2q\qquad\text{at every infinite place }\tau.
\end{aligned} \tag{1}
```

Fix a real Schwartz vector $`v`$ for $`(V',W)`$, meaning that its Fock moments are all finite.

The theorem chooses $`C>0`$ and a real Schwartz vector $`x`$ for $`(W,V)`$ before any finite modulus or character. Take a nonzero integral ideal $`\mathfrak m`$ with nonempty support and coprime to its conjugate. Let $`\nu`$ be an automorphic character of the norm-one ideles of weight $`\mu`$, with tame residue characters nontrivial precisely at the primes of $`\mathfrak m`$. Their product on the residue ring is $`\chi`$. For each such choice, the theorem supplies a nonzero number $`c`$ with

```math
|c|^2=C\,L_*(\mathfrak m,\nu,e). \tag{2}
```

Here $`L_*`$ is the positive product of prime norms and squared partial $`L`$-values in the formal statement.

Let

```math
\gamma=\operatorname{rankTwist}(\nu^{-1},n)
       =\nu^{-1}\upsilon^{|n|/2}.
```

If finite functions

```math
\Phi:\operatorname{Mat}_{a\times n}(\mathcal O_E/\mathfrak m)\to\mathbb C,
\qquad
\Psi:\operatorname{Mat}_{n\times b}(\mathcal O_E/\mathfrak m)\to\mathbb C
```

are matched for $`(\sigma,\chi)`$, then

```math
\Theta_{W,V}^{\gamma,1}(x,\Phi;g)
=c\int_{[U(V')]}
  K_{V',W}^{\gamma,\gamma}(v,\Psi;h,g)\,dh
\qquad(g\in U(W)(\mathbb A)). \tag{3}
```

More generally, replace the splitting characters $`1,\gamma`$ by automorphic characters $`\alpha,\alpha'`$ of the norm-one ideles when

```math
\alpha^{\rm sp}_{|a|}\,(\alpha')^{\rm sp}_{|b|}
   =(\nu^{\rm bc})^{-1}. \tag{4}
```

The same $`c`$ works.

[Formal statement with arbitrary splitting characters](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1041-L1103) · [Meaning of tameness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L321-L327) · [Liu, Theorem 31.1](https://hexagonmath.org/pdf/2611.01236v1#page=259)

| Hypothesis | Formal source | Where it enters here | What fails without it |
| --- | --- | --- | --- |
| CM field with fixed Weil data and three hermitian spaces on finite index sets | [Ambient context](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L872-L875) | Statement, first paragraph | The kernels, weights and splitting character depend on these data. |
| Splitting $`\sigma:b\sqcup a\simeq n`$, sign equality, and nonnegative integer $`e`$ with $`\lvert a\rvert=\lvert b\rvert+2e`$ | [`σ`, `h_signs`, `e : ℕ`, `h_rank`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1051-L1052) | Statement and (1) | The splitting specifies the complementary blocks. The signs and ranks are used in the equal-rank descent. A negative integer can satisfy the displayed rank equation but falls outside the theorem. |
| $`2q+2\le \lvert n\rvert`$ and $`\lvert n\rvert\le 2\mu_\tau+2q`$ for the integral weight at every infinite place | [`h_few_neg`, `μ`, `hμ`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1052-L1054) · [Equal-rank input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L996-L1007) | Statement (1) | The proof needs a positive rank gap and the available weight at each infinite place for the nonzero equal-rank ratio. |
| Real Schwartz input $`v`$ for $`(V',W)`$ | [`hv`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1055-L1056) | Statement after (1) | Finite Fock moments are needed for the analytic construction and the bounded theta data. |
| Nonzero integral modulus prime to its conjugate, with nonempty support | [`Modulus`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/Defs.lean#L205-L213) · [`IsTameFor`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L323-L328) | Statement before (2), and §3 | A conjugate pair prevents independent split-place evaluation. Empty support is outside the equal-rank tame construction. |
| Norm-one automorphic character of weight $`\mu`$ with tame part nontrivial exactly on the modulus support. The product of those residue characters is $`\chi`$. | [`IsTameFor` and the residue character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L323-L328) · [Assembly from the tame data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1008-L1016) | Statement before (2), and §3 | The local characters may differ upon reduction, so the lift of a matched pair need not stay matched. |
| Both finite functions are matched over the whole residue ring for $`(\sigma,\chi)`$ | [`Φ`, `Ψ`, `AreMatched ⊤`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1063-L1065) | Statement before (3), and §1 (5) | Without the support and determinant relation, lifting and stable generation do not imply exchange. |
| Automorphic splitting characters $`\alpha,\alpha'`$ with the product-of-space-characters condition | [`α`, `α'` and their product](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1061-L1064) | Statement (4), and §4 | The two kernel twists may give different determinants, so the same scalar need not work. |
| For (6)–(9), even rank, split tame data, two real Schwartz vectors in the local orientation, and the standard identity for all integral $`z`$ | [`h_even`, `hv`, `hy`, `h_std`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L241-L247) · [Factorization through a same-section pair](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L235-L267) | Start of §2 and (6)–(7) | The common output covariance uses even rank. Without factorization the difference is not a function of the column alone. The standard identity puts the generator in the kernel. |
| For the local deduction, $`\Psi`$ is locally constant and the original pair is integrally matched for $`\chi_\nu`$. The translated pairs satisfy the $`\lambda`$-section relation | [`hΨ`, `hΦΨ`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L248-L250) · [Domain and equality on units](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L294-L349) | §§1–3 | The generation theorem needs the original local match. A nonintegral translate can fail its section law when the determinant weight is omitted. |
| For the generation step, $`P`$ is stable in the Schwartz–Bruhat space and contains the standard column datum with multiplicity one for integral $`z,y_0`$ with $`zy_0=I_b`$ | [Stable-space hypotheses](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L143-L155) · [Generator in the kernel](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L261-L270) | §2, paragraph after (9) | A subspace that is merely linear can contain the standard datum and miss all other elements of its orbit, as in §5. |

**Idea in one sentence.** Subtract the two theta integrals, observe that the difference is an equivariant linear map of the column datum, and use the orbit of one standard datum to force this difference to vanish on every matched datum.

## 1. What matched means

Over the ring or field in use, for an invertible $`k\in\operatorname{GL}_n`$ let

```math
y_k=\operatorname{firstCols}_\sigma(k),\qquad
x_k=\operatorname{invLastRows}_\sigma(k).
```

Thus $`y_k`$ consists of the first $`b`$ columns of $`k`$, and $`x_k`$ of the last $`a`$ rows of $`k^{-1}`$. A pair $`(\Phi,\Psi)`$ is matched when

1. $`\Phi`$ vanishes away from matrices $`x_k`$,
2. $`\Psi`$ vanishes away from matrices $`y_k`$, and
3. at those points,


```math
\Phi(x_k)=\chi(\det k)\Psi(y_k). \tag{5}
```

Let $`S`$ be the support of the modulus, $`F=\prod_{w\in S}E_w`$, and $`\mathcal O=\prod_{w\in S}\mathcal O_w`$. For a unit of the product of fields, regard $`t\in F^\times`$ as an idele with components $`1`$ outside $`S`$, and define

```math
\chi_\nu(t)=\nu(t/\bar t),\qquad
\lambda(t)=\chi_\nu(t)\prod_{w\in S}|t_w|_w^{|n|/2},
```

using the normalized local absolute values. Extend both characters by zero on nonunits of $`F`$. On $`\mathcal O^\times`$, $`\lambda=\chi_\nu`$ because the norm factors are one, and both are $`\chi`$ after reduction.

For a locally constant column function integrally matched with a row function for $`\chi_\nu`$, the matching-to-sections lemma gives, for every $`k\in\operatorname{GL}_n(F)`$, the row section at $`x_k^{\mathsf T}`$ equal to $`\lambda(\det k)`$ times the column section at $`y_k`$. The column section sums $`\lambda(\det r)\Psi(y_k r)`$ over the chosen representatives of $`\operatorname{GL}_b(F)/\operatorname{GL}_b(\mathcal O)`$. The row section sums with the same weights in rank $`a`$, at $`x_k^{\mathsf T}`$ for $`Y\mapsto\Phi(Y^{\mathsf T})`$. [Definition of both sections](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L249-L292)

In the matching-to-sections lemma each section reduces to one primitive contribution. Completing the weighted blocks gives the determinant relation that compares those contributions. A separate calculation for the explicit block functions uses an integral invertible $`j`$, with $`x`$ taken from $`j^{-1}`$ and $`y`$ from $`j`$. Jacobi’s complementary-minor identity gives

```math
\det(y_1)=\det(x_2)\det(j),
```

and the block equation $`xy=0`$ gives

```math
x_2^{-1}x_1=-y_2y_1^{-1}.
```

When the square blocks are invertible over the integers, these identities give (5) for the explicit block functions. When they fail to be invertible, both functions vanish. [Block data and Jacobi identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L28-L120) · [Matched functions give same sections](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L599-L638) · [Liu, §§31.2–31.3](https://hexagonmath.org/pdf/2611.01236v1#page=260)

## 2. The difference is an equivariant linear map

Work over $`F`$ with the split tame data and the even rank furnished by (1). In the local formulation both real vectors are Schwartz, with the small side expressed in the orientation of the local comparison. Suppose the standard identity has been proved for every integral $`b\times n`$ matrix $`z`$. The standard row function uses the inverse character $`\chi_\nu^{-1}`$ of the determinant of $`z`$ stacked above the row argument, and the standard column function uses the inverse character of the determinant of $`zy`$. Both are set to zero outside their integral unit-determinant conditions. Thus

```math
\Theta_{\rm large}(\operatorname{row}_z)
=c\,\Theta_{\rm small}(\operatorname{col}_z). \tag{6}
```

Let $`M`$ be the space of column members of $`\lambda`$-same-section pairs. Both functions in a pair are locally constant and compactly supported on their full-rank loci. Invariance of the large theta integral under the integrated group $`U(V)`$, by a change of integration variable, gives invariance under weighted changes of row basis. The same-section factorization lemma then makes the large integral a linear function of $`\Psi`$. Subtract the small integral, which is linear in $`\Psi`$, to obtain the map on $`M`$

```math
\mathcal D(\Psi)
=\Theta_{\rm large}(\Phi)-c\,\Theta_{\rm small}(\Psi). \tag{7}
```

The value is an automorphic function on $`U(W)`$. [Invariance and factorization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L235-L267) · [Liu, Lemmas 31.5–31.6](https://hexagonmath.org/pdf/2611.01236v1#page=263)

Translation by $`g\in\operatorname{GL}_n(F)`$ preserves the $`\lambda`$-same-section relation. A translate may move the support outside the primitive integral matrices while preserving full rank.

The action on $`(\Phi,\Psi)`$ is

```math
\left(
 x\longmapsto\lambda(\det g)\Phi(xg),\
 y\longmapsto\Psi(g^{-1}y)
\right). \tag{8}
```

Indeed $`x_k g=x_{g^{-1}k}`$ and $`g^{-1}y_k=y_{g^{-1}k}`$. Substituting into the old section identity replaces its coefficient by $`\lambda(\det g)\lambda(\det(g^{-1}k))=\lambda(\det k)`$. For example, over $`\mathbb Q_5`$ take $`\Psi(e_1)=1`$ on the standard primitive column and $`g=\operatorname{diag}(5,1)`$. The translated value at $`5e_1`$ is still 1 because $`g^{-1}(5e_1)=e_1`$, even though $`5e_1`$ has no integral left inverse. [Translation in the formal source](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L303-L321)

The two theta integrals obey the same output transformation law. In the source’s convention the column substitution by $`g_S`$ accompanies right translation of the output by the corresponding finite point $`g`$ of $`U(W)`$, and the common divisor is $`\upsilon(\det g_S)^{|b|}|\det g_S|_F^{|b|/2}`$, with $`\upsilon`$ evaluated on the idele at $`S`$. [Formal covariance](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L119-L169)

This divisor is nonzero, and every local substitution occurs at such a finite point. Subtraction therefore makes $`\mathcal D`$ equivariant and

```math
P=M\cap\ker\mathcal D \tag{9}
```

is a translation-stable subspace.

The stable space $`P`$ consists of locally constant column functions compactly supported on the full-rank locus. At $`k=1`$, take the first-column block $`y_0`$ and its integral left inverse $`z`$, so $`zy_0=I_b`$. The generator is the standard column function for $`z`$ with multiplicity one. It forms a matched pair with the corresponding standard row, and (6) puts it in $`P`$. The matching-generation theorem, applied to this stable subspace of column functions, places the column member $`\Psi`$ of the original integrally matched pair in $`P`$. Hence $`\mathcal D(\Psi)=0`$, which gives the desired identity for that pair.

This is a linear-generation argument. The analytic values of the theta integrals do not enter after (6) has been established. [Equivariant difference and standard generator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L234-L272) · [Translation stability of same-section pairs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L284-L318) · [Stable-subspace theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L143-L159) · [Liu, §§31.3–31.4](https://hexagonmath.org/pdf/2611.01236v1#page=262)

## 3. From residue-ring data to local data

The theorem is used with functions modulo $`\mathfrak m`$, while the local exchange is stated over the completions. Let $`S`$ be the places of $`\mathfrak m`$, and let

```math
\pi:\prod_{w\in S}\mathcal O_w\twoheadrightarrow\mathcal O_E/\mathfrak m \tag{10}
```

be reduction. The proof chooses a continuous section of the finite-place evaluation map. It then lifts $`\Phi,\Psi`$ by composing them with $`\pi`$, setting the lift to zero away from integral matrices.

Four facts are checked.

1. Reduction factors through these places. Reduction from the integral finite adeles is surjective, so the factored map $`\pi`$ is surjective too. Its coordinate kernels are open. The integral matrix set is both open and closed, so extension by zero preserves local constancy.
2. If $`\pi(u)`$ is a unit, its reduction in every residue field of the modulus is nonzero. Those reductions are the residues of the coordinates of $`u`$. Each coordinate is therefore a unit in its local integers. The converse holds because ring maps preserve units.
3. On integral units the semilocal character $`\chi_\nu`$ reduces to $`\chi`$. The local norm factor in $`\lambda`$ is one there. This gives the same determinant multiplier from either route.
4. An invertible integral matrix reduces to an invertible matrix. Its inverse, row and column blocks, and determinant all commute with reduction. Conversely any invertible residue matrix lifts entry by entry and the determinant of a lift is a unit by step 2. The same argument lifts an invertible completion of a supported block, keeping that block fixed. Thus the support and the determinant identity in matching both persist.

Consequently the lifted functions $`\Phi',\Psi'`$ are matched over $`\prod_{w\in S}\mathcal O_w`$, and their local adelic data equal the data obtained directly from $`\Phi,\Psi`$ modulo $`\mathfrak m`$. Apply the local matched-function identity and replace the local data by these equal modulo-$`\mathfrak m`$ data. This proves (3). [Lift of matched residue data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L876-L962) · [Application in the exchange theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L975-L1039) · [Liu, proof of Theorem 31.1](https://hexagonmath.org/pdf/2611.01236v1#page=279)

## 4. The splitting characters

The base exchange uses characters $`1,\gamma`$. The space character of $`\alpha`$ in rank $`r`$ is

```math
x\longmapsto\alpha(x/\bar x)\upsilon(x)^{-r}.
```

Multiplying the two space characters adds the exponents of $`\upsilon`$, giving the space character of $`\alpha\alpha'`$ in rank $`|n|`$. In this even rank, the rank-twist identity gives $`\gamma^{\rm sp}_{|n|}=(\nu^{\rm bc})^{-1}`$. Equality of the two space characters in the same rank implies equality of their characters on the norm-one torus. This uses the cited injectivity of base change. Thus (4) is equivalent to

```math
\alpha\alpha'=\gamma. \tag{11}
```

Twisting the left kernel from $`1`$ to $`\alpha`$ multiplies it by

```math
d=\alpha(\det g)^{-1}.
```

Because $`\alpha'=\gamma\alpha^{-1}`$, twisting the right kernel from $`\gamma`$ to $`\alpha'`$ multiplies it by the same $`d`$. The factor is independent of the integrated variable and is nonzero. Multiplying the base equality by it gives the new equality with the same $`c`$. This gives the last assertion of the statement. [Space-character equivalence and common twist](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L849-L875) · [Formal character transfer](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1041-L1103)

## 5. A calculation by hand

Take the field $`\mathbb F_5`$, $`n=2`$, $`a=b=1`$, the standard splitting, and the trivial determinant character. Let

```math
k=\begin{pmatrix}1&2\\3&4\end{pmatrix}.
```

Its determinant is $`3`$ modulo $`5`$, and

```math
k^{-1}=\begin{pmatrix}3&1\\4&2\end{pmatrix}.
```

Thus $`x_k=(4\ \ 2)`$ and $`y_k=(1\ \ 3)^{\mathsf T}`$. For a function $`f:\mathbb F_5\to\mathbb C`$, the block formulas give

```math
\Phi(x_k)=f(2^{-1}4)=f(2),
\qquad
\Psi(y_k)=f(-3\cdot1^{-1})=f(2).
```

This verifies the matching equation at this matrix.

The sign in the column formula is necessary. If it is dropped, the right argument becomes $`3`$. Choose $`f(2)=1`$ and $`f(3)=0`$. The row value is then $`1`$ and the altered column value is $`0`$, so matching fails.

The determinant weight can be tested at a uniformizer. Over $`\mathbb Q_5`$, take $`|n|=2`$, $`g=\operatorname{diag}(5,1)`$, and a local character with $`\chi_\nu(5)=1`$. Choose a same-section pair whose row and column sections at $`k=1`$ both equal $`1`$. For the translated pair at $`k=g`$, the column section is still $`1`$: $`g^{-1}y_g=y_1`$. The row argument also returns to the one at the identity, since $`x_g g=x_1`$. Its scalar must therefore be

```math
\lambda(5)=\chi_\nu(5)|5|_5^{2/2}=\frac15.
```

Translation with the old unweighted multiplier gives row value $`1`$, five times the required value. A test using only residue units misses the error because their norm is one.

The stable-kernel step also has a two-dimensional model. Let the two-element group swap the basis vectors $`e_0,e_1`$ of $`\mathbb C^2`$. Any stable subspace containing the standard vector $`e_0`$ also contains its translate $`e_1`$, hence is all of $`\mathbb C^2`$. If stability is removed, $`\mathbb Ce_0`$ contains the standard vector but not $`e_1`$. This is the exact logical role of equivariance in (9).

## What is still imported

This note proves the finite linear passage from a standard-data identity to all matched functions, the lift from functions modulo a modulus to local functions, and the common twist for the splitting characters. It retains the following inputs.

- The analytic construction of the standard-data identity (6), including the descent through hyperbolic planes.
- The existence of one equal-rank theta ratio that is nonzero and independent of the tame character.
- The period comparison giving (2), including convergence and the nonvanishing of the partial $`L`$-value product.
- Invariance of the large theta integral under its integrated group, the same-section factorization and the common covariance of the two theta integrals.
- The matching-generation theorem for the stable subspace. This note explains how that theorem is used but does not reprove its coset and local-section analysis.
- The seesaw and coordinate-change identities used to return from $`(W,(V')^-)`$ to $`(V',W)`$.

Accordingly, the note proves the standard-to-matched finite-data bridge. It does not independently prove the global analytic exchange theorem or Theorem C.
