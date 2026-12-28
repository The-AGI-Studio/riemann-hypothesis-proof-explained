# Sources for the equal-rank theta integral and positive-mass descent

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This map joins rows 11 and 18 of the [milestone 18 audit][audit]. Formal links
use grh-lean at commit
72fead102f663d5c7a407964a13dc0cf9d977207. Printed page numbers below
agree with the one-based PDF pages of Liu v1. The chapter uses the existing
[mixed model][mixed] and [normalized line formula][line].

| Deduction | Pinned source | Printed account and input | Consumer |
| --- | --- | --- | --- |
| Square support, target domination, source continuity | [ThetaIntegrals 465–498][bounded] and [EquivariantDifference 281–322][lift] | Liu 31.6 and 31.11(b), pp. 262 and 270. The moment-to-kernel bound comes from right-invertible support and short-pair decay. Rational covariance and finite quotient mass carry it into the theta integral. | The weighted local functional and the approximation argument |
| The target translation law for every $`b\in\mathrm{GL}_n(E_S)`$ | [EquivariantDifference 95–113][target-action], [248–268][factor], and [ThetaIntegrals 452–463][target-invariance] | Liu 31.6. Full split surjectivity lifts $`b`$ at $`S`$, with the inverse adjoint at $`\bar S`$. The multiplier is $`\nu^{\rm bc}(\det b)\vert \det b\vert _S^{n/2}`$ and the target Haar is right invariant. | The normalized local Haar functional and full supported source invariance |
| Weighted Haar uniqueness and right translation | [MatchingPartners 424–470][sections], [EquivariantDifference 115–153][source-action], and [LargeTriple 404–421][supported] | Equation (2) of the chapter gives the square-locus argument using Haar uniqueness. The pinned proof uses the same-section factorization by finitely many cosets of the integral group. | The factor $`1`$ on the empty-column partner, including when $`b`$ is nonintegral |
| All-$`u`$ constant term | [LineTerms 136–174][line-terms], [LargeSideConstantTerm 225–263][line-scalar], [681–725][line-unfold], [853–871][all-u] | Liu B.32(d) and 31.11(b), pp. 475 and 270. Equal lower ranks give exponent $`d+1`$. Target line density and the Weil scalar both enter before $`a\mapsto au`$. Full support removes the upper zero slice. | $`F_v`$ on the determinant Levi, including the lower $`(0,0)`$ tail |
| Approximation and constancy | [LargeTriple 383–425][equal], [StrongApproximation 64–143][reflections], [147–226][criterion], and [Rapinchuk, Theorem 2.3][rapinchuk] | Liu 31.11(b), p. 270 and [the final paragraph of Appendix B.18][liu-criterion], p. 473. The pinned route uses additive and weak approximation and standard level off $`S`$. The chapter uses the classical derived-group theorem at one split place and idele Hilbert 90. | Equal-rank vanishing at all $`g`$. In the real period construction it replaces the moved equal-rank source point by $`1`$. |
| Ratio and the fixed-character assumption | [LargeTriple 427–434][ratio], [TheoremForPartners 501–519][ratio-zero] | Liu 31.23(b), p. 279. The rank of $`Y`$ is $`2k+2`$ and $`L_*(k+1)>0`$. | Every square-datum Schwartz integral vanishes at every $`g`$ under the contradiction assumption |
| Bounded real functionals and coherent-state normalization | [LargeTriple 70–79][functional], [332–361][tensor], [GaussianIntegral 116–122][gauss], [HeisenbergModel 611–624][coherent] | Liu 31.23(b), p. 279. Use fixed finite data and group points for each bounded map. The normalized real measure is $`\pi^{-D}\,du`$. The translation sits only in the small-target factor. | Folding the small-target functional into the second-block real datum |
| All-moments bound and pointwise folding | [WeightedNorms 164–209][moments], [TheoremForPartners 417–487][folding] | A bounded coefficient times a translated vacuum has polynomial growth in each moment. Weight zero supplies Bochner integrability, and every other weight survives the integral. The resulting vector is independent of the variable $`l`$ on the target quotient. | The left side of the top period is the equal-rank integral of a Schwartz vector and vanishes |
| Quantifiers and arbitrary-vector sign branch | [LargeTriple 762–790][period], [1013–1088][coefficient], [1101–1149][standard], [TheoremForPartners 520–535][zero-period] | Liu 31.14(b) and 31.23(b), pp. 271 and 279. Take $`p=1`$ before all test variables and keep the nonzero period divisor. Import the coefficient comparison and uniqueness on standard data from the sources. The sign check uses $`t'=-1`$, a positive sign in $`Y`$, and $`2\,\mathrm{negCount}(Y)\le\operatorname{rk}Y`$. | $`\vert C\vert =K\vert I_0\vert =0`$ gives top vanishing on every vector, datum and point |
| Cone section and strict continuation | [ConeImage 399–449][cone], [FunctionalEquation 421–440][extension], and [VanishingDescends 76–139][one-plane] | Liu 31.18(d), its proof on p. 277, and 31.23(b), p. 279. Choose the section with positive analytic $`B`$, use integral transported rows and $`u=1`$, and continue the product on $`t>-k`$. Evaluate at $`t=e+1`$, an integer strictly inside the domain. | Vanishing for every datum one plane lower, even when $`e<0`$ |
| Number of planes, transport and bottom contradiction | [VanishingDescends 46–61][transport], [141–183][planes], [TheoremForPartners 542–563][bottom-use], [FunctionalEquation 154–165][empty-test] and [265–277][mass] | Liu 31.23(b), p. 279. Transport by the given signatures, keeping $`2k`$ fixed rows, even source rank and $`e_j=j-k`$ down to $`-k`$. The finite identity block gives value one at the unique target test point. | Positive $`[U(0)]`$ mass gives a nonzero ratio for the fixed character |

The coefficient comparison in the zero-period application imports the
test-pair coefficient identity, vanishing on the unrepresented test pairs,
and equivariant uniqueness from the listed source ranges. The
[mixed-model chapter][mixed] supplies the disintegration and the comparison
of scalars for represented test pairs. The use here of period zero avoids
requiring the construction of a nonzero period as a premise. The later
nonzero-period consumer is [RealVectors 668–734][real-period].
The fixed-character existence feeds the character comparison
[TheoremForPartners 647–719][character-comparison]. Row 20 and the peak
remain downstream.

The [chapter][chapter] gives the determinant argument using the classical
split-place theorem. For descent the proof uses the analytic
nonvanishing statement on $`t>-k`$ at integers. Positivity of the
positive-argument Euler product alone does not give that statement when
$`t\le0`$. The [arithmetic controls][controls] check the changed conditions
on the measure, covariance, signs, continuation and empty data.

[audit]: evidence.md
[mixed]: milestone-18-mixed-model-quotient-measures.md
[line]: normalized-line-constant-term.md
[chapter]: milestone-18-equal-rank-positive-mass.md
[controls]: ../calculations/reading/check_milestone_18_equal_rank.py
[liu-criterion]: https://hexagonmath.org/pdf/2611.01236v1#page=473
[rapinchuk]: https://arxiv.org/pdf/1207.4425#page=12
[bounded]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/ThetaIntegrals.lean#L465-L498
[lift]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L281-L322
[target-action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L95-L113
[factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L248-L268
[target-invariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/ThetaIntegrals.lean#L452-L463
[sections]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L424-L470
[source-action]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L115-L153
[supported]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L404-L421
[line-terms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineTerms.lean#L136-L174
[line-scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L225-L263
[line-unfold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L681-L725
[all-u]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L853-L871
[equal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L383-L425
[reflections]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Formula/StrongApproximation.lean#L64-L143
[criterion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Formula/StrongApproximation.lean#L147-L226
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L427-L434
[ratio-zero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L501-L519
[functional]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L70-L79
[tensor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L332-L361
[gauss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Analysis/GaussianIntegral.lean#L116-L122
[coherent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/HeisenbergModel.lean#L611-L624
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Fock/WeightedNorms.lean#L164-L209
[folding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L417-L487
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L762-L790
[coefficient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1013-L1088
[standard]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1101-L1149
[zero-period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L520-L535
[cone]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ConeImage.lean#L399-L449
[extension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L421-L440
[one-plane]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/VanishingDescends.lean#L76-L139
[transport]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/VanishingDescends.lean#L46-L61
[planes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/VanishingDescends.lean#L141-L183
[bottom-use]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L542-L563
[empty-test]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L154-L165
[mass]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L265-L277
[real-period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L668-L734
[character-comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L647-L719
