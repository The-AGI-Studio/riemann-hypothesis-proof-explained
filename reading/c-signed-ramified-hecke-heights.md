# Heights of the signed ramified Hecke factors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto. This note derives the ramified part of the Hecke height used in Theorem C from the simultaneous twisting theorem, the regular-family construction and the exact product of the three exchanges. The proof under exposition is due to Levent Alpöge working with Claude. The corresponding written statements are in Vincent Liu, *The Rhythm of Primes*, Theorems 35.19 and 45.2 and §45.4. [Twisted value heights][liu-heights] · [Regular families][liu-regular]

## 1. The two signs at one chosen twist

Let $`D`$ be the admissible data, $`S`$ its set of chosen places and $`\omega=D.\mathrm{chiMLocal}`$ the family of residue characters. Fix the stage $`1\le j\le m`$. At a coefficient identification $`\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell`$, write $`\xi_\iota`$ for the selected $`m`$-fold twist, $`\vartheta=\xi_\iota^j`$ for its stage power and $`Q`$ for their common modulus set. In $`L^T`$, the Euler factors at $`T`$ and its conjugate places are omitted. For a critical pair $`p=(\nu,z)`$ and a sign $`s\in\{+1,-1\}`$, put

```math
R_{p,s}(\vartheta)=
 \frac{|L^{S\cup Q}(z,(\nu\vartheta^s)^{-1})|}
      {|L^S(z,\nu^{-1})|}.
```

Thus $`s=+1`$ uses the numerator character $`\nu^{-1}\vartheta^{-1}`$ and $`s=-1`$ uses $`\nu^{-1}\vartheta`$. In both cases the height estimate is for $`1/R_{p,s}`$. The untwisted denominator and the omitted places are fixed when the sign changes. To see that both ratios exist and are nonzero, use the nonzero weight of $`\nu`$, the zero weight of $`\vartheta`$, the finite sets $`S`$ and $`S\cup Q`$, and $`z\ge1`$ in the partial-$`L`$-value nonvanishing theorem used by `CriticalPair.ratio_ne_zero`. Complex conjugation fixes the ratio because it is a quotient of absolute values. [Definition][ratio-def] · [Nonvanishing and reality][nonzero]

A pair is ramified here when its tame character is nontrivial exactly at $`S`$. At the fixed $`\iota`$, the simultaneous twisting theorem indexes the Stickelberger systems by $`(p,s)`$, where $`p`$ is ramified and $`s`$ runs over both signs. The component $`Y_{p,+1}`$ bounds $`v_\ell(\iota R_{p,+1}(\vartheta))`$ and $`Y_{p,-1}`$ bounds $`v_\ell(\iota R_{p,-1}(\vartheta))`$. Both bounds use the same $`\xi_\iota`$ and the same power $`j`$. More explicitly, `exists_mFoldTwist_hasDivisibleSelmerLengthLe` chooses the auxiliary set $`Q`$ and one character whose powers satisfy the small-twist conditions for all the systems and for the finite full-space and main-pair Galois representation families. For each sign the corresponding system gives the valuation bound $`4v_\ell(q_{w_0}-1)+2^{-\ell}`$, which is at most $`\mathrm{twistError}(\ell,D)`$. The auxiliary set avoids places over $`\ell`$, so $`\ell`$ is coprime to $`\mathrm NQ=\prod_{w\in Q}q_w`$. The two signed inequalities therefore follow from two entries of the simultaneous choice. [Choice and both valuations][simultaneous] · [Joined representation families][fit-choice] · [Coprimality][fit-coprime]

## 2. The height of one reciprocal

Write $`G=D.\mathrm{chosenGroupOrder}`$, $`f`$ for the number of infinite places of $`E`$, and $`r`$ for the rank in the denominator theorem. With $`v_\ell(\ell)=1`$, the local allowance is

```math
e_\ell=\mathrm{twistError}(\ell,D)=(4f+3)r\,v_\ell(G)+2^{-\ell}\ge0.
```

Inverting a nonzero number of valuation $`v`$ gives norm $`\ell^v`$, so the two valuations from §1 give $`|\iota(R_{p,s}^{-1})|\le\ell^{e_\ell}`$ for each sign. The same $`e_\ell`$ applies to all identifications over the rational prime $`\ell`$. For any finite set $`T`$ of rational primes,

```math
\sum_{\ell\in T}e_\ell\log\ell
 \le (4f+3)r\log G+2
 \le x^{999}\le x_1.
```

The first term uses $`\prod_{\ell\in T}\ell^{v_\ell(G)}\mid G`$. The remaining sum is bounded by $`\sum_{n\ge2}2^{-n}n=3/2<2`$, since $`\log\ell\le\ell`$. The two scale bounds are those of the admissible data. With common multiplier $`H=1`$, infinite allowance $`0`$, and local exponents $`e_\ell`$, this proves height at most $`x_1`$ for $`R_{p,s}(\xi_\iota^j)^{-1}`$. It is the field `HasSmallRatios.height_le` inherited by `IsRegularFamily`. The sum counts each rational prime once. [Negligible twist error][twist-error] · [Height witnesses][height-def] · [Regular-family assembly][regular] · [Liu, Proposition 45.4(c) and §45.4][liu-sum]

## 3. The three exchange blocks

Put $`k=r+1-m`$, $`z_*=7(m/2)+k/2`$ and $`n=j+(t-11m-1)/2`$ with the natural-number operations of the source. Let $`\mu_j^0`$ be the untwisted part of the $`j`$-th lift character, $`\upsilon`$ the splitting character, and $`\chi`$ the character with tame part $`\omega`$ used in the two flat pairs. In the source `lowerPoint` keeps the character and replaces the point by $`\max(1,\min(z,z_{\mathrm{top}}))`$, which equals $`z`$ in all rows below. [Exchange constructors][constructors] · [Lower point][lower]

| Exchange family | Character and tame part | Sign $`s`$ in $`R_{p,s}`$ | Points used for the ramified contribution | Count |
| --- | --- | --- | --- | --- |
| Third exchange, lift-character family (`none`) | $`\nu_j=\mu_j^0\upsilon^n`$, tame part $`\omega^j`$ | $`+1`$ | $`1\le z\le 7(m/2)`$ | $`7m/2`$ |
| Second exchange, positive flat family (`some +1`) | $`\nu_+=\upsilon^{-m}\chi^j`$, tame part $`\omega^j`$ | $`+1`$ | $`1\le z\le m`$ | $`m`$ |
| First exchange, negative flat family (`some -1`) | $`\nu_-=\upsilon^{-m/2}\chi^{-j}`$, tame part $`\omega^{-j}`$ | $`-1`$ | $`1\le z\le m/2`$ | $`m/2`$ |

Every indexed pair in the table meets `IsRamified` at the actual chosen places. Off $`S`$, $`\omega_w=1`$. At $`w\in S`$, its order exceeds $`8m`$, and $`0<|sj|=j\le m`$, so $`\omega_w^{sj}\ne1`$. The upper interval $`7(m/2)<z\le z_*`$ of the third exchange also has that ramification. Its $`k/2`$ pairs satisfy the stronger `IsMainPair` hypotheses and use the main-pair estimate. Both $`m`$ and $`k`$ are even in the data. The three displayed blocks consequently have $`7m/2+m+m/2=5m`$ factors. [Tame order][tame-order] · [Membership and partition][partition] · [Main-pair hypotheses][main-domain]

Write $`\Gamma_j(\vartheta)`$ for the product of the three exchange values. The exact factorization separates $`(\mathrm NQ)^E`$, where $`E=z_*^2+m^2+(m/2)^2`$. This is the new omitted-place contribution. The old place factors stay in $`\Gamma_j(1)`$. For each point, divide its twisted partial value by the corresponding untwisted one and square the ratio. Multiplying and inverting gives

```math
\frac{\Gamma_j(1)}{\Gamma_j(\vartheta)}
  =(\mathrm NQ)^{-E}
     \left(\prod_{\rm main}R_{p,+1}^{-1}
                  \prod_{\rm ramified}R_{p,s}^{-1}\right)^2 .
```

The ratio of the two exchange products is nonzero by the comparison operator's nonzero-ratio field. By coprimality $`|\iota((\mathrm NQ)^{-E})|=1`$ at every selected identification, so the same height witness works after adjoining that power. Products add height allowances and a square doubles the allowance. The three blocks therefore contribute $`7mx_1`$, $`2mx_1`$ and $`mx_1`$, totaling $`10mx_1`$. With $`\mathcal B`$ the denominator budget and $`D_{\rm dir}`$ the signed jet difference, the main pairs add $`2(k/2)(6\mathcal B-D_{\rm dir})`$. This gives the stage bound $`10mx_1+k(6\mathcal B-D_{\rm dir})`$ before the determinant dimension multiplies it. [One-pair factorization and disjoint omitted places][one-product] · [Nonzero exchange ratio][exchange-nonzero] · [Stage product][stage-height] · [Coprime factor][unit] · [Liu, Theorem 35.19(c)][liu-heights]

## 4. The rank-four pair and the chain

The main-pair proof also chooses $`q_2`$, the rank-four empty-row pair at $`z=2`$ over the input $`(D.\mathrm{chiM},\omega)`$. Its tame part is $`\omega`$, hence it passes the same ramification test at exponent $`1`$. The auxiliary ratio is $`\rho_*(\iota)=R_{q_2,+1}(\xi_\iota^j)`$. The exponent $`1`$ on the tame part of $`q_2`$ and the stage exponent $`j`$ on the new twist have different roles. The two test forms use this same stage power, at $`\iota`$ and at the conjugate identification. The reality of $`\rho_*`$ gives $`\rho_*^2`$ in their product bound. In the resulting four-factor formula the standalone factor is $`\rho_*^{-2}`$, which costs at most $`2x_1`$ by §2. This cost is absorbed inside the main-pair bound using $`x_1\le\mathcal B`$. The factor belongs to each main-pair estimate that uses it. It is outside the three blocks counted in $`10mx_1`$, and the final stage bound already includes it through the main-pair estimate. [Rank four and the two tests][aux-pair] · [The inverse square and absorption][aux-square] · [Liu, Theorem 35.19(b)][liu-aux]

The chain determinant has its own factor from `quotientRatio`, indexed by $`1\le i<j\le m`$ and using the stage difference $`j-i`$; its inverse height before the dimension power is at most $`m^2tx_1`$. The chain proof's basis completion also uses `turnRatio` indexed over the two full ranges, with inverse squared cost at most $`2m^2tx_1`$ for the completion scalar. Both appear downstream of the one-stage product, at their own places in the passage to Theorem C. [Chain factorization][chain] · [Chain height and basis completion][chain-height]

## 5. A check on the direction

Use the small counting model $`m=2,\ k=2,\ j=1`$ at $`\ell=2`$ with $`\mathrm NQ=3`$. It isolates the counts and the inequalities. The ramified lengths are $`7,2,1`$, the main interval has length $`1`$, and $`E=8^2+2^2+1^2=69`$. Isolate the ramified product. Set $`R_{p,-1}=1/4`$ for the sole negative-flat factor and $`R=2`$ for the nine positive-sign factors. Take the model allowance $`e_2=1`$, with only this prime charged and $`x_1=\log 2`$. The ten reciprocals $`4,1/2,\ldots,1/2`$ all have norm at most $`2`$. Their squared product has norm $`2^{14}\le2^{20}`$. The factor $`3^{-69}`$ has norm one.

Reverse only the negative-flat factor in the reciprocal product. Its selected number changes from $`4`$ to $`1/4`$, so its norm becomes $`4>2`$. The squared product now has norm $`2^{22}>2^{20}`$. The claimed bound fails with the multiplier and allowances held fixed. For the separate $`q_2`$ cost, the same model with $`\rho_*=2`$ gives $`|\rho_*^{-2}|_2=4=\exp(2x_1)`$. These are exact rational arithmetic controls of the source-based calculation.

[ratio-def]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L70-L84
[nonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L258-L281
[simultaneous]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/TwistingTheorem.lean#L398-L449
[fit-choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L360-L403
[fit-coprime]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L475-L508
[twist-error]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L173-L185
[height-def]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L38-L48
[regular]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L517-L535
[constructors]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L86-L174
[lower]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L387-L413
[partition]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L988-L1055
[main-domain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L966-L986
[one-product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L415-L440
[exchange-nonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L172-L183
[stage-height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1057-L1087
[unit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L370-L385
[aux-pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L868-L900
[aux-square]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L917-L936
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L392-L439
[chain-height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L108-L242
[liu-heights]: https://hexagonmath.org/pdf/2611.01236v1#page=354
[liu-regular]: https://hexagonmath.org/pdf/2611.01236v1#page=446
[liu-sum]: https://hexagonmath.org/pdf/2611.01236v1#page=447
[liu-aux]: https://hexagonmath.org/pdf/2611.01236v1#page=353
[tame-order]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L562-L584
