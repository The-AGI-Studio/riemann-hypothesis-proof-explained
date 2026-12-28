# Source map for the self-dual Fourier test

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This map accompanies [The self-dual Fourier test and standard-data uniqueness](milestone-18-fourier-uniqueness.md).
Read Vincent Liu, *The Rhythm of Primes*, preprint v1, [Propositions 31.5–31.7][liu263],
[Lemmas 31.8–31.9][liu265], [Lemma 31.10][liu266] and [the end of the uniqueness proof][liu268].
The formal source is the Alpöge–Claude proof in `grh-lean` at
`72fead102f663d5c7a407964a13dc0cf9d977207`. Its ranges are one-based under `grh/src`.

## The test and the equivariant difference

| Deduction | Pinned premises and calculation |
| --- | --- |
| Two test domains | [Test pairs and all point parameters][test], [real representation at every place][signs], [the center and the plus character][index]. The second pair is the form index and actual Levi parameter $`(\beta,q_0)`$. The character index is $`j\beta`$. |
| Fixed reference pair | [Standard row/column matching][pairs] and [the determinant phase of the dual frame][row]. The finite unit and integral cuts apply at the named readings. |
| Represented test | [Two absolute-integrability and support statements][branches], [quotient-fibre period calculation][period], and [the quantified coefficient statement with both branches][comparison]. The [mixed-model chapter](milestone-18-mixed-model-quotient-measures.md) traces the quotient comparison. The [real-period chapter](milestone-18-real-period.md) supplies the period and the supported-slice input for its constructed vectors. |
| Outside the real class | [Small and large coefficients before scalar multiplication][branches]. The small coefficient is zero by signature. For the large coefficient use the supported slice or the independent sign argument. [Both alternatives occur here][comparison]. |
| Difference | [Common translation factors][common] and [the same-section linear map and its covariance][difference]. The rank weight restricts to the tame-matching weight on integral basis changes. Right standard level applies away from the paired readings. [At the integral reference row][large-join] the two coefficients subtract with precisely the fixed scalar. |

## Two line means and integral lattices

| Deduction | Pinned premises and calculation |
| --- | --- |
| Different and shear character | [The inverse-different idele and normalized bracket][scale]. [Center covariance and linearity][centre-shear] give $`\psi_R(\operatorname{tr}((\delta^{-1}B)\vert _R\,w))`$. |
| Two opposite line means | [Moving the point and the small shear invariant of a partial mean][move-shear]. [The actual reference row and both orderings][both-directions]. [Integral averaging][mean] identifies the two integrands after the translation $`t_0=(y+u\eta)g`$, or proves both zero. |
| Denominator minimum | [Inversion between the two means and the coefficient][opposite-inversion], [definition and strict direction of the index][denominator], [comparison through the lower blocks of the level change][blocks], [straightening][straighten], and [minimum and opposite means][minimum]. The two [support inclusions][supports] yield [periods and inverse integrality][periods]. A Gram matrix and its inverse must both be integral. |
| Finite gluing | [Adjoints at the paired readings][glue-entries] and [the glued Gram and inverse][glue-inverse]. [Integral orthonormalization][ortho] uses the standing field hypothesis. The calculation $`\delta=j\kappa\bar\kappa`$ uses the [actual normalized bracket][scale]. |
| Rational transport | [The orthonormal-frame lemma][reverse] supplies the outside-signature test directly. The represented case uses [Landherr's classification and frame comparison][landherr]. [Rational Levi covariance][rational-levi] moves the rational change of frame to the point before the first test. It keeps the finite basis correction $`k`$. |

## Finite Fourier projection and the span

| Deduction | Pinned premises and calculation |
| --- | --- |
| Integral shear and nonunit transform | [Integral shear fixes the reference][finite-character]. [Residue weights, primitive additive character and Gauss support][gauss] separate the nonintegral, integral nonunit and integral unit indices. |
| Interpreting all coefficients | [Compact Fourier uniqueness and weak approximation in the Gauss argument][primitive]. The precise [dense set of rational translates][approx] has all finite components trivial on the chosen reading set. |
| A positive witness | [Evaluation of a single finite term][gauss-term] and [the translation by $`-\varpi^{-1}`$, count and witness $`L-\varpi K`$][gauss]. |
| Extension through the kernel | [The compact integral-group average and positive scalar][average] prove generation. [Final standard-data consequence][large-join]. This supplies the upstream semilocal standard-data identity used by [Step 27](c-standard-data-exchange.md). |

## The zero-period sign theorem

| Deduction | Pinned premises and calculation |
| --- | --- |
| Rank, weights and signs | [Rank twist][rank], [its use for the two kinds of vectors][comparison], and [the standalone vanishing hypotheses][sign-vanish]. The effective real weight in the complement is $`N-\mu(w)`$, with $`n=2N`$. All small signs are negative, a positive sign is present in $`W_1`$, and at most half of its signs are negative. |
| Nonzero rotation direction | [Witt transport and rank deficiency for the linear conditions][rotation-dimension] and [the Weil rotation and positive exponent][rotation]. At each polynomial evaluation point the negative-frequency coordinates in the rotation vanish. |
| Arbitrary vector | [Compact averaging on homogeneous polynomials and density][dense]. [The adelic stabilizer mean and fixed finite data][global-average]. [The slice character and the unfolded fibre][sign-vanish]. |
| Actual zero-period consumer | [The top step of descent][descent] and [the equal-rank and positive-mass chapter](milestone-18-equal-rank-positive-mass.md#how-vanishing-would-descend-to-positive-mass). The supported-slice branch is sufficient for the smooth section. The folded vector in the zero-period branch uses the sign theorem. |

Audit row 4 has both derivations here. Row 12 still uses the named period and quotient inputs.
The comparison in row 13 gets one $`C`$ for all integral rows. Its zero-period statement is the
large-side vanishing. Rows 19–20 and the final grid and peak integrations are outside this derivation.

[liu263]: https://hexagonmath.org/pdf/2611.01236v1#page=263
[liu265]: https://hexagonmath.org/pdf/2611.01236v1#page=265
[liu266]: https://hexagonmath.org/pdf/2611.01236v1#page=266
[liu268]: https://hexagonmath.org/pdf/2611.01236v1#page=268
[test]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L511-L540
[index]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Witt/IwasawaDecomposition.lean#L414-L422
[signs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/CentreCoefficients.lean#L220-L226
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L181-L198
[pairs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineGaussSums.lean#L131-L198
[row]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L48-L78
[branches]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L953-L996
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1013-L1088
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L839-L943
[difference]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L281-L349
[common]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L126-L186
[centre-shear]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineGaussSums.lean#L547-L651
[reverse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L552-L590
[move-shear]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L600-L673
[both-directions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L676-L750
[mean]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineGaussSums.lean#L229-L279
[minimum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L812-L858
[opposite-inversion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/CentreCoefficients.lean#L522-L581
[landherr]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Landherr.lean#L454-L471
[rational-levi]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/CentreCoefficients.lean#L124-L157
[denominator]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L282-L304
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L516-L555
[straighten]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L623-L669
[supports]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L675-L706
[periods]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/UnimodularCoefficients.lean#L708-L795
[glue-entries]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L486-L509
[glue-inverse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L789-L846
[ortho]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Witt/WittTheorem.lean#L344-L364
[finite-character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L213-L236
[gauss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L302-L385
[gauss-term]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L265-L288
[primitive]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L418-L482
[average]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L85-L203
[approx]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/WeakApproximation.lean#L362-L378
[large-join]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1101-L1149
[rotation-dimension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L50-L109
[rotation]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L146-L230
[dense]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L231-L337
[global-average]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L345-L420
[sign-vanish]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L428-L512
[rank]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/Defs.lean#L151-L153
[descent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L493-L563
