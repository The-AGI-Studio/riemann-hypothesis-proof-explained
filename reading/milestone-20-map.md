# Milestone 20. Regular twists and inverse determinant heights

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

At each coefficient identification $`\iota`$ over $`\ell`$, choose
$`\theta_\iota`$ and use $`\vartheta=\theta_\iota^j`$ at stage $`j`$.
The chain estimate bounds $`Z(1)/Z(\theta_\iota)`$ for Theorem C.
SHA-256 prefixes resolve to exact fingerprints in the [review ledger][ledger].
Passes are independent AI judgments from the named inputs. Human review is outstanding.

| Statement | Manuscript and review at its fingerprint | Theorems retained as citations |
| --- | --- | --- |
| 1. Choose one character at $`\iota`$ for both projections, both signed ratio systems and all $`m`$ powers, with common modulus prime to $`\ell`$. Pass the strict finite Selmer bound to divisible coefficients. | [Existence trace](c-regular-twist-existence-trace.md), scoped pass 8772dba7. | [Twisting theorem][twisting], main-summand data and [Liu §§44–45][liu45]. |
| 2. Clear the good-lift projection with determinant norm at least $`e^{-d_T r\gamma_\ell}`$. Bound the projected main-pair test pairing by $`e^{\gamma_\ell}`$, including the rank-one class count. | [Clearing operator](c-regular-twist-clearing-operator.md), scoped pass 9faa0d0a. | [Ribet coefficient and transfer][coefficient], [both specializations][clearing], [central class sum][central], [Liu 40.7][liu40]. |
| 3. Sum the common allowance once per rational prime. Each finite sum of $`\gamma_\ell`$ is at most $`\mathcal B=fa(\log b)^3/(mk)`$. With the signed reciprocals in step 6 this gives a regular family. | [Joined budget](c-regular-family-height.md#add-the-allowances-over-rational-primes), pass 19c7eb98. [Earlier budget](c-regular-twist-denominator-budget.md), 40206d71, is an author audit. | [Level, class and scale inequalities][budget], [family theorem][family], [Liu §§45.3–45.4][liu-budget]. |
| 4. Construct the comparison operator and compress it to the good-lift range. The inverse stage determinant factors as $`\Delta_j(\vartheta)\rho_j(\vartheta)^{-d_T}/\Delta_j(1)`$; compression costs $`d_T(3A+r\mathcal B)`$, with $`A=fmb(\log b)^2`$. | [Comparison chapter](c-regular-twist-comparison-operator.md), pass fca08a46. At a83b65b5 the four properties passed and the application returned. The [joined application](c-regular-family-height.md#one-lift-two-identities-and-one-height-estimate) passes at 19c7eb98 through the formal results. | [Gluing, spanning and periods][operator], [compression][compression], [Liu 34.14][liu34] and [36.3][liu36]. |
| 5. Bound the height of the untwisted squared norm by $`\mathcal B-\sum_\tau s_\infty(\kappa_\tau)`$, with one multiplier and zero finite cost. | [Untwisted squared norm](c-untwisted-squared-norm.md), pass a2acdb4d for the constant untwisted family. | [Same-rank empty-row comparison][norm], [all-place integrality][integrality], [Liu §35.3][liu35-size]. |
| 6. Charge $`x_1`$ per signed ramified reciprocal. Squaring the blocks of lengths $`7m/2,m,m/2`$ costs $`10mx_1`$. The rank-four inverse square costs $`2x_1`$ within the main-pair estimate. Modulus powers are units at $`\iota`$. | [Signed ramified heights](c-signed-ramified-hecke-heights.md), scoped pass 40579145 from named formal inputs. | [Simultaneous signed choice][twisting], [exchange constructors][exchanges], [stage partition][partition], [Liu 35.19][liu35] and [45.2][liu45]. |
| 7. Apply the two plain tests at conjugate identifications of the same stage power. Use their product, the common-line projected pairing and steps 5 and 6 to bound each main reciprocal by $`6\mathcal B-D_{\rm dir}`$, with $`D_{\rm dir}`$ the sum of infinite minus finite jet contributions. | [Test form](c-main-pair-test-form.md), scoped pass fb6006ef from named formal inputs. The return stands at e9314327. The [joined product](c-regular-family-height.md#one-lift-two-identities-and-one-height-estimate) passes at 19c7eb98 using the formal test bound. | [Sharpness][sharp], [seesaw and test eligibility][test], [main-pair estimate][main], [Liu §35.4][liu35]. |
| 8. Combine compression, $`k/2`$ squared main reciprocals and the ramified blocks. The inverse one-lift height is at most $`d_T(fa(\log b)^4/m-kD_{\rm dir})`$. | [Joined height](c-regular-family-height.md#one-lift-two-identities-and-one-height-estimate), pass 19c7eb98 from formal inputs. | [One-lift height][one], [Liu 36.4][liu36]. |
| 9. Multiply over the same $`m`$ powers with the inverse chain quotient factors. The inverse height is at most $`d_T(b+fa(\log b)^4-mkD_{\rm dir})`$. The separate turn ratios enter basis completion in step 21. | [Joined chain](c-regular-family-height.md#the-chain-and-the-direction-of-the-bound), pass 19c7eb98 from formal inputs. | [Chain identity][chain], [completion][long], [Liu 32.14][liu32] and [§36.4][liu-chain]. |

All nine component steps have scoped passes. The [assembly](milestone-20-assembly.md)
joins them for one admissible datum and one regular family. Milestone 20 is written
and passed twice from named formal inputs at 0d858761. The assembly reading (earlier editorial record)
reported a model mismatch. The second source reading (earlier editorial record) used GPT-6.1 Sol extra-high and recorded its nine seam verdicts before reading the earlier report. Its dispatch included the earlier conclusions.
No human mathematician has reviewed milestone 20. Basis completion, the full zero argument and fresh formal replay are outside both readings.
The theorem inputs in the last column stay cited. Steps 02, 18 and 21 have their own obligations.

The signed chapter's §45.4 link currently opens page 447. The section begins on
page 448. Bundle this editorial correction with any other change requiring a reread.

[twisting]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/TwistingTheorem.lean#L398-L449
[liu45]: https://hexagonmath.org/pdf/2611.01236v1#page=446
[coefficient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1246-L1331
[clearing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L415-L464
[central]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L263-L344
[liu40]: https://hexagonmath.org/pdf/2611.01236v1#page=390
[budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L153-L256
[family]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L535
[liu-budget]: https://hexagonmath.org/pdf/2611.01236v1#page=447
[operator]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L554-L586
[compression]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L618-L714
[liu34]: https://hexagonmath.org/pdf/2611.01236v1#page=330
[liu36]: https://hexagonmath.org/pdf/2611.01236v1#page=356
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L521
[integrality]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L222-L259
[liu35-size]: https://hexagonmath.org/pdf/2611.01236v1#page=341
[liu35]: https://hexagonmath.org/pdf/2611.01236v1#page=353
[sharp]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/BoundAttained.lean#L371-L390
[test]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L448-L650
[main]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L850-L964
[exchanges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L86-L174
[partition]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L966-L1087
[one]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L781
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L392-L450
[long]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L108-L250
[liu32]: https://hexagonmath.org/pdf/2611.01236v1#page=296
[liu-chain]: https://hexagonmath.org/pdf/2611.01236v1#page=357
[ledger]: evidence.md
