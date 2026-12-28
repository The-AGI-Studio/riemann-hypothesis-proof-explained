# Source map for the terminal denominator budget

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The [chapter](milestone-02-terminal-denominator-budget.md) has SHA-256 `99c675f5a3970bccc03f291f020f5b7001bdd402829e412ebee5bd73f11d7e48`.
The ranges below use revision
`72fead102f663d5c7a407964a13dc0cf9d977207`.

| Interface | Source | What enters the next calculation |
| --- | --- | --- |
| Data scales, degree and rank | [AdmissibleData.lean 74–116](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L74-L116) | Same admissible datum, all five scale inequalities and the intervals for m and r. |
| Definitions of f, k, t and a | [AdmissibleData.lean 174–218](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L174-L218) | The cutoffs, field degree and long order are attached to that datum. |
| Weight, prime sum and direction amount | [AdmissibleData.lean 234–264](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L234-L264) | Defines the shifted weight, place action in the sum, the error unit and J minus P. |
| Logarithmic comparison | [Magnitudes.lean 384–405](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L384-L405) | The source compares upper and lower logarithmic bounds. The chapter writes out elementary estimates for the relevant calls. |
| Parameter bounds and scales | [Magnitudes.lean 53–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L88) | Parameter constant at least 64, five inequalities and the cast a=xb. |
| Ranks | [Magnitudes.lean 419–453](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L419-L453) | Rank ranges and the exact relation k+m=r+1. |
| Rank floor and gaps | [Magnitudes.lean 569–607](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L569-L607) | 100m≤k, even k, and the gap size used in the derivative range. |
| Infinite-place count | [Sizes.lean 122–131](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L122-L131) | f≥m^22, hence positive. |
| Main pair and denominator budget | [FitTwists.lean 118–153](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L118-L153) | Main-pair range, tame power and definition B. |
| Regular-family clauses | [FitTwists.lean 155–231](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L155-L231) | One uniform finite-prime allowance per lift, with distinct projected-line and full projection-clearing clauses. |
| Derivative degree range | [AlgebraicPartSize.lean 447–459](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L447-L459) | Both endpoints for the order of the derivative paired with the main lift. |
| Untwisted norm height | [AlgebraicPartSize.lean 461–521](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L521) | Comparison with the empty row, cancellation of a common log norm, integral product and modulus comparison. |
| Auxiliary algebraic parts | [TwistedValueHeights.lean 658–689](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L658-L689) | Geometric-mean root dominates the suitable local factor and costs at most two flat bounds in complex modulus. |
| First test theorem and block sizes | [TwistedValueHeights.lean 691–725](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L691-L725) | c0 fixed before every prime, embedding and admissible twist. Four blocks use the prescribed ranks. |
| Multiplier and class average | [TwistedValueHeights.lean 737–786](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L737-L786) | Combines the derivative with the three auxiliary allowances and matches the chosen test to the Taylor coefficient. |
| Class-sum normalization | [TwistedValueHeights.lean 787–849](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L787-L849) | The normalized pairing has the integer class-count square, whose local norm is at most one. |
| Main reciprocal and conjugate tests | [TwistedValueHeights.lean 851–906](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L851-L906) | Fix q2, absorb S0 in B, and multiply pairings from the original and conjugate embeddings. |
| Projected pairing and finite costs | [TwistedValueHeights.lean 907–936](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L907-L936) | B, 2x1 and 2B+P with the untwisted B−J. Signs preserve −directionAmount. |
| Rank-one norm and modulus factor | [TwistedValueHeights.lean 937–964](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L937-L964) | Nonzero pairing, inverse ratio identity and the local integer factor. |
| Prime powers and support | [Estimates.lean 53–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L53-L88) | The half coefficient, the positive part, and vanishing at and beyond x1. |
| Local-to-global allowance | [Estimates.lean 128–169](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L128-L169) | Factor 2 and one charge per rational prime; equality on a sufficiently large range. |
| Definition of family height | [Heights.lean 30–48](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L30-L48) | One archimedean multiplier and the local witnesses for all embeddings. |
| Local dominance and rational powers | [Heights.lean 74–100](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L74-L100) | Integer factors are dominated locally. Rational powers of units preserve local norms. |
| Exponential form and height products | [Heights.lean 102–181](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L102-L181) | Finite-set sum, positive parts, multiplication and positive powers of families. |
| Exchange pairs and the ratio product | [TwistedValueHeights.lean 966–1055](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L966-L1055) | Main interval and pair-tagged residual factors. The ratio at each position is squared in Gamma. |
| Inverse Hecke product | [TwistedValueHeights.lean 1057–1087](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1057-L1087) | 2·(k/2)=k and 2·5m=10m, with coprime negative modulus exponent. |
| Local signed modulus powers | [TwistedRatio.lean 368–385](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L368-L385) | Normalized p-adic unit argument for the signed exponent, with the zero case treated by local dominance. |
| Volume comparison and absorption | [LiftVolumeHeight.lean 722–779](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L779) | Conjugates of the fixed compression determinant and local clearing feed the reciprocal and preserve the direction term. |
| Single-lift export and chain caller | [LongForms.lean 133–172](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L133-L172) | Existence of a regular family is imported; cancellation of k gives the log power four. The chain consumes the reciprocal. |
| Lift determinant definition | [NormOfChain.lean 65–76](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L65-L76) | This is the square of the norm determinant for the j-th power of the m-fold twist. |

The selection and normalization of the test forms, the untwisted
log-norm identity, integrality of the flat values, existence of the
regular family and the comparison operator are inputs. The chapter
derives the logarithmic joins and the two reciprocal factorizations
from their stated conclusions.

Liu's corresponding statements are [Theorem 35.19(a–c), printed
pp. 352–354](https://hexagonmath.org/pdf/2611.01236v1#page=352) and
[Definition 36.1 and Theorem 36.4, printed
pp. 355–357](https://hexagonmath.org/pdf/2611.01236v1#page=355).

The earlier [derivative chapter](milestone-02-derivative-sharpness-sizes.md)
supplies the common multiplier at the derivative interface. The
first-order inertia trace is a separate consumer.
