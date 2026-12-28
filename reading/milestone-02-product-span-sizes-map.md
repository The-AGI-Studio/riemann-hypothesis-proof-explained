# Sources for the cusp and sparse-sum size bounds

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The [size chapter](milestone-02-product-span-sizes.md) traces the numerical
inputs from the data in milestone 02 to audit rows 23 and 24 of milestone 18.
Line ranges here use the longer `grh/src` tree of commit
`72fead102f663d5c7a407964a13dc0cf9d977207`.

| Input or deduction | Source | Use and scope |
| --- | --- | --- |
| Common scale hierarchy and fixed bound on the quadratic prime and modulus | [Data fields][admitted], [bounds and hierarchy][scales], [Liu §8](https://hexagonmath.org/pdf/2611.01236v1#page=28) | Uniform in every admitted datum. In particular, the choice of $`x_1`$ by rounding is unnecessary here. |
| Bounds on the carrier rank, padded rank and place count | [Rank window][m], [tower sizes][tower], [number of places][places], [rank joins][product] | The two ranks are positive and at most $`t`$. The chapter derives $`q_1\le x^{12}`$ from the admission conditions and tower bounds. |
| The two endpoints of the product of primes | [Norm bounds][magnitude], [generator norm][norm] | Use the upper endpoint for the good-form generator and the lower endpoint for separation. The complex modulus of the square of the generator is $`M`$. |
| Quantitative cusp estimate | [Transvection estimate][cusp], [carrier application][carrier], [good-form application][good], [weight bound][types] | The carrier uses all-level invariance. The conjugated good form uses the multiple of its actual principal-level generator. The analytic estimate and weight assertions are imported. |
| Padding and product threshold | [Padding at the identity][padding], [product inequality][product], [Liu §§34.12–34.13](https://hexagonmath.org/pdf/2611.01236v1#page=329) | The capped minimum cannot drop. The product meets the required threshold at $`b=625`$ and exceeds it for $`b>625`$. |
| The modulus and denominator clearing | [Principal modulus][idealevel], [Weil integrality][alpha], [scale and finite integral lattice][scale] | The surviving finite coordinate is in the square of the level ideal. Multiplication by $`q_1/\varpi^2`$ gives an integral Weil coordinate. |
| The conductor and the homomorphism minimum | [Conductor definition][conductor], [membership in the different][different], [short basis][basis], [homomorphism minimum][hom], [Liu Lemma 34.10(b)](https://hexagonmath.org/pdf/2611.01236v1#page=326) | The conductor is $`q_1d`$. The comparison keeps a rank-squared factor from the short basis and two additional rank factors from the matrix action. |
| Uniform distance and pairwise separation | [Local imaginary scale][j], [placewise scale comparison][scale], [Fock conversion and differences][fock], [Liu Lemma 34.10(c)](https://hexagonmath.org/pdf/2611.01236v1#page=326) | The fourth root of $`d`$ from the Weil scale is in the denominator. The admitted sizes give the radius $`b^6`$ even at $`M=b^{20}`$. |
| Sparse tail and later use | [Definition of the exponent][nstar], [tail comparison][tail], [carrier integration][integration], [isolation step][comparison], [Liu Lemma 34.10(d)](https://hexagonmath.org/pdf/2611.01236v1#page=327) | Both real norm factors are preserved until integration. The carrier integral spends $`b^{n_*}`$, and isolation uses the resulting bound with the product-span hypotheses. |

The printed cusp references locate the argument. The numerical thresholds
used here come from the two explicit applications of the pinned quantitative
transvection result. The [earlier peak map](milestone-18-peak-product-span-map.md)
carries the subsequent gluing and lift-range compression. This map ends at the
size interfaces used by the product-span argument.

[admitted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L90-L150
[scales]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L84
[m]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L69-L79
[tower]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L80-L96
[places]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L121-L141
[magnitude]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L502-L518
[conductor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L190-L194
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L65-L84
[different]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/PrimeDecomposition.lean#L270-L281
[idealevel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L145-L165
[nstar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L365-L378
[types]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L543-L571
[carrier]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L360-L382
[padding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L384-L399
[product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L515-L536
[good]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L864-L884
[cusp]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/PeaksAwayFromCusp.lean#L556-L621
[alpha]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L318-L335
[j]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L432-L445
[basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Reduction/FirstMinimumShortBases.lean#L842-L868
[hom]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L194-L233
[fock]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThetaKernelEstimates.lean#L315-L389
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L112-L155
[tail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L156-L169
[integration]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L650-L693
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L850-L907
