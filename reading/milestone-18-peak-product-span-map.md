# Sources for the cusp peaks and span of products

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This map accompanies the [author derivation](milestone-18-peak-product-span.md)
(SHA-256 ddb5940d8a6102a41426d3d6d6fecbf3c7522d1c6191d2729f446d87ce6ad1be)
for audit rows 23–26 (earlier editorial record). The formal
links pin the revision identified in Liu's source record.

| Audit row | Claim | Written account | Pinned deduction and hypotheses |
| --- | --- | --- | --- |
| 23 | Bounded nonzero peak | [Liu 34.12(d), p. 328](https://hexagonmath.org/pdf/2611.01236v1#page=328) | [PeaksAwayFromCusp 374–411][peak] uses the strict half-supremum test, with rapid boundedness. |
| 23 | Quantitative transvection bound | [Liu B.26(c), p. 468](https://hexagonmath.org/pdf/2611.01236v1#page=468) | [PeaksAwayFromCusp 347–367][periodic], [PeaksAwayFromCusp 433–506][schwarz], and [PeaksAwayFromCusp 556–621][cusps] give the actual bound, including rational and principal-level sides, total imaginary size and the disk estimate. |
| 23 | Carrier nonzero, all-level, holomorphic | [Liu 34.4(a), p. 319](https://hexagonmath.org/pdf/2611.01236v1#page=319) | [ThreeExchanges 374–405][carrierhol], [ThreeExchanges 470–478][carriernonzero], and [ProductsSpan 366–382][carrierlevel] select the all-level carrier and the generator of positive imaginary part. |
| 23 | Good-form generator and size | [Liu 34.12(b) and 34.13, pp. 328–330](https://hexagonmath.org/pdf/2611.01236v1#page=328) | [ThreeExchanges 940–948][goodlevel], [ProductsSpan 864–884][goodpeak], [PrimeDecomposition 96–115][primelevel], and [Magnitudes 503–518][sizeM]. Principal level at the multiple of the chosen generator, then conjugation. The bound reads $`M\sqrt d\le b^{23}`$. |
| 23 | Conjugate descent and its actual weight | [Liu 34.12(a–b), p. 328](https://hexagonmath.org/pdf/2611.01236v1#page=328) | [ProductsSpan 735–764][descenthol], [ExchangeData 398–432][weightdef], [ExchangeData 463–560][weights], and [ExchangeData 562–640][weightgap]. The trivial lift and highest vector give the real weight on the conjugate and the two sign-block sums. |
| 23 | Padding, ranks and product threshold | [Liu 34.13, pp. 329–330](https://hexagonmath.org/pdf/2611.01236v1#page=329) | [ProductsSpan 384–413][padding] and [ProductsSpan 519–536][minimum]. The definite blocks at the identity have capped minimum one. |
| 24 | Scale, denominator and separation | [Liu 34.10(b–d), pp. 326–327](https://hexagonmath.org/pdf/2611.01236v1#page=326) | [ProductsSpan 112–169][sparse], [ThetaKernelEstimates 197–248][hom], [WeilData 318–335][alpha], and [WeilData 432–445][weilim] give $`q_1\alpha`$ integral, the homomorphism minimum, both real growth factors and the admitted size estimates. |
| 24 | Finite mean, Fock zero term and sparse tail | [Liu 34.10(a–d), pp. 326–327](https://hexagonmath.org/pdf/2611.01236v1#page=326) | [ThetaKernelEstimates 500–590][fouriermean] takes the normalized conjugate-weighted finite mean. Only the zero residue survives. At displacement zero the phase is one and the real term is the Fock coefficient. The displacement decay and sum have reciprocal powers $`2q`$. |
| 24 | Admissible size inputs | [Liu §8 and 34.10(d), pp. 28–33 and 327](https://hexagonmath.org/pdf/2611.01236v1#page=28) | [Magnitudes 75–84][sizeorder] and [Magnitudes 378–411][sizecompare] are the log-scale hierarchy and comparison rule used by [ProductsSpan 140–165][bounds]. These inputs feed the distinct separation and tail comparisons, with ranks bounded by $`t`$. |
| 24 | Padded polynomial, bound and conjugation on the carrier | [Liu 34.12(c), p. 328](https://hexagonmath.org/pdf/2611.01236v1#page=328) | [ProductsSpan 174–247][poly] gives sign support, rank padding, nonzero minors, bounded coefficient and degree. [ProductsSpan 254–347][factor] gives $`c_P=c_P(1,1)m_{u_2}\overline{m_{u_3}}`$ at second argument $`1`$. [ProductsSpan 549–591][carrieridentity] applies reproduction to the weight sum. |
| 24 | Short-basis span and finite choice family | [Liu 34.13 proof, p. 329](https://hexagonmath.org/pdf/2611.01236v1#page=329) | [Reproduction 195–246][basis] expands the translated minors using the invertible rows. [Reproduction 401–452][repro] writes the real functional as a combination of finite period tests. [ProductsSpan 416–506][choice] multiplies the two kernels and expands the finite datum in trace characters. |
| 24 | One bounded target and relative error | [Liu 34.13 proof, pp. 329–330](https://hexagonmath.org/pdf/2611.01236v1#page=329) | [ProductsSpan 599–692][model] fixes the carrier peak, positive $`J`$, and one $`F_0`$ for all base points. Bounding the carrier slice costs $`2\vert \varphi(g_1)\vert `$; integrating the first norm factor costs $`b^{n_*}J`$. |
| 25 | Weighted integral and product Haar | [Liu 34.11(a–c), pp. 327–328](https://hexagonmath.org/pdf/2611.01236v1#page=327) | [ThetaKernelEstimates 649–661][tailabsorb] and [ThetaKernelEstimates 785–846][weighted] use positive formal degrees, the two large gaps, $`b\ge2^{25}`$ and $`t\ge14`$. [ThetaKernelEstimates 900–930][weightedreplace] keeps the difference of two approximants. |
| 25 | Rotation, conjugation and one integrand | [Liu 34.11(d), pp. 327–328](https://hexagonmath.org/pdf/2611.01236v1#page=327) | [ModelFunction 184–231][circle] projects onto the minor quotient. [ModelFunction 233–261][realrepro] gives reproduction. [ThetaKernelEstimates 981–1050][isolate] averages only the fixed angle-zero approximant times a jointly integrable weight; the other witnesses enter a pointwise estimate. |
| 26 | One test for each class and Weyl vector | [Liu 34.13 proof, pp. 329–330](https://hexagonmath.org/pdf/2611.01236v1#page=329) | [ProductsSpan 709–725][complement] defines the complementary pairing. [ProductsSpan 778–842][alltests] uses the stable range, inclusion indicator, basis polynomials in negative letters and one class supported on the conjugate vector. [ProductsSpan 855–907][contradiction] applies the two cusp bounds, both weights and the strict final inequality. |
| 26 | Undivided gluing, single-copy tests and nonzero scalar | [Liu 34.8–34.9, pp. 323–325](https://hexagonmath.org/pdf/2611.01236v1#page=323) | [GluingMaps 999–1051][gluing], [GluingMaps 1068–1088][injectivity], [SpanningTheorem 305–308][nonzerotarget] and [EqualMultiplicities 404–408][equalmult]. Any vanishing twist scalar would kill the entire injective period map on a positive-dimensional space. |
| 26 | Positive comparison and the downstream determinant | [Liu 34.14(a), p. 331](https://hexagonmath.org/pdf/2611.01236v1#page=331) and [Liu 36.3(a–b), pp. 355–356](https://hexagonmath.org/pdf/2611.01236v1#page=355) | [LiftVolumeHeight 196–247][compnorm], [LiftVolumeHeight 544–566][compare], and [LiftVolumeHeight 43–72][compress] keep the modulus square, shared form, nonzero ratio and compression domain. |

## Named inputs and citation corrections

- Admissible field and size data supply the positive imaginary embedding,
  conductor in the different, level sizes and separation inequalities.
  The [milestone 02 construction](milestone-02-field-places-levels.md)
  and its [consumer inventory](milestone-02-size-consumer-inventory-20261201.md) retain the wider size-use obligation.
- The carrier theorem and the trivial single-lift injectivity supply the
  two bounded holomorphic functions. The unitary–triangular factorization,
  polynomial Gaussian estimate, stable-range reproduction, discrete-series
  formal degrees and majorants, and the finite gluing and norm laws enter
  as named inputs at the exact ranges above.
- Positive target dimension from the second moment and equal multiplicities
  enter at the nonzero-scalar step. The [milestone 15 assembly](route.md)
  retains its scope from named premises.
- Liu B.26(c) assumes a bound on small real translations and uses a different
  cutoff. The numerical holomorphic cusp thresholds here use the formal
  transvection theorem, including the gap-one assumption.
- Liu's Lemma 35.4 concerns annihilating rows and hyperplane sums.
  The scalar is established in §34.9 and used in §34.14(a). Its
  compression consumer is §36.3(b). The false-lift application of the
  local lemma belongs to the other comparison-operator properties.
  [Liu 35.4, pp. 335–336](https://hexagonmath.org/pdf/2611.01236v1#page=335)
- For all $`j`$, the period-map proof uses every pair of a first-factor
  choice and a second-factor class/Weyl test. It also uses the undivided
  gluing identity, before ruling out zero twist scalar.

The [finite checker](../calculations/reading/check_milestone_18_peak_product_span.py) tests the
numerical and finite algebra seams. The real analysis and imported
representation-theoretic premises are listed here.

[peak]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean#L374-L411
[periodic]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean#L347-L367
[schwarz]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean#L433-L506
[cusps]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean#L556-L621
[carrierhol]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L374-L405
[carriernonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L470-L478
[carrierlevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L366-L382
[goodlevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L940-L948
[goodpeak]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L864-L884
[primelevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/PrimeDecomposition.lean#L96-L115
[sizeM]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L503-L518
[descenthol]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L735-L764
[weightdef]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L398-L432
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L463-L560
[weightgap]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L562-L640
[padding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L384-L413
[minimum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L519-L536
[sparse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L112-L169
[hom]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L197-L248
[alpha]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L318-L335
[weilim]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L432-L445
[fouriermean]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L500-L590
[sizeorder]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L75-L84
[sizecompare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L378-L411
[bounds]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L140-L165
[poly]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L174-L247
[factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L254-L347
[carrieridentity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L549-L591
[basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Reproduction.lean#L195-L246
[repro]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Reproduction.lean#L401-L452
[choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L416-L506
[model]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L599-L692
[tailabsorb]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L649-L661
[weighted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L785-L846
[weightedreplace]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L900-L930
[circle]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/ModelFunction.lean#L184-L231
[realrepro]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/ModelFunction.lean#L233-L261
[isolate]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L981-L1050
[complement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L709-L725
[alltests]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L778-L842
[contradiction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L855-L907
[gluing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L999-L1051
[injectivity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L1068-L1088
[nonzerotarget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L305-L308
[equalmult]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Multiplicities/EqualMultiplicities.lean#L404-L408
[compnorm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L196-L247
[compare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L544-L566
[compress]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L43-L72
