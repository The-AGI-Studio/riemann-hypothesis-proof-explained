# Source map for the two weak lower-chain size bounds

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Chapter SHA-256 `8d759bc7d037bc8e330543876f48ca8c89909c13fc120ece0192bdb35211d52b`.

The ranges are one-based under `grh/src` at grh-lean `72fead102f663d5c7a407964a13dc0cf9d977207`.
The ledger binds this map, its chapter and the retained-archive range
receipt. The earliest imported construction is the normalized seesaw
datum. The direct route also uses the vacuum projection identity and
the direct-lift identity for the ramified source. The archimedean route
uses the kernel-product, level-class and restriction estimates.

| Source | What it supplies |
| --- | --- |
| [Existence.lean 890–906](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906) | Fixes the datum before the remaining choices and supplies the prescribed scales. |
| [AdmissibleData.lean 74–116](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L74-L116) | The scale, rank and tower hypotheses belong to one datum. |
| [AdmissibleData.lean 174–225](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L174-L225) | The definitions of the field, f, k, t, half gap, a and the ranks n_j. |
| [Magnitudes.lean 53–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L88) | The parameter constant is at least 64. The five scale inequalities yield L ≥ 64, L ≤ x and b ≥ x^(10^12). |
| [Magnitudes.lean 384–405](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L384-L405) | The logarithmic comparison used at both coefficient endpoints. |
| [Magnitudes.lean 419–457](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L419-L457) | The intervals for m and r, and k ≤ r. |
| [Magnitudes.lean 485–516](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L485-L516) | The field-size envelope and principal-level interval. |
| [Magnitudes.lean 579–583](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L579-L583) | Monotonicity of the stage ranks. |
| [Sizes.lean 46–75](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L46-L75) | The two scale powers, the bound on L^100 and the m-squared interval. |
| [LevelAndTwists.lean 212–244](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L212-L244) | The target window and the enclosure mL ≤ log N ≤ 30mL. |
| [LevelAndTwists.lean 257–280](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L257-L280) | The tame character, its coprimality and its norm q. |
| [Columns.lean 609–628](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L609-L628) | The conjugate-place partition of the level prime and the f places on the π_N side. |
| [Columns.lean 874–891](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L874-L891) | The restricted chain combines single lifts and applies the common restriction. |
| [Columns.lean 911–971](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L911-L971) | Admissibility, vanishing support, chain tensors and the input coefficient and invariance conditions. |
| [Columns.lean 973–1006](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L973-L1006) | The composite lift and the weak datum. The translation modulus qN and the coefficient modulus q occur separately. |
| [LiftChains.lean 160–179](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L160-L179) | Joint invariance is an equality after every linear test, with terminal actions equal to the identity. |
| [SeesawIdentity.lean 624–660](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean#L624-L660) | Imported normalized seesaw tensor, coefficient cap and invariance for each twist. |
| [AdmissibleCombinations.lean 90–127](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L90-L127) | The integrality ring, denominator and conditional all-conjugate sum. |
| [AdmissibleCombinations.lean 535–572](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L535-L572) | Collecting finitely many weighted terms preserves the coefficient ring and multiplies the allowed sums. |
| [ChainDatumExpansion.lean 44–106](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L44-L106) | Projection fixes the original translations and retains exactly the zero gluing class. |
| [ChainDatumExpansion.lean 108–156](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L108-L156) | Disjoint support removes the phase. The column and conjugate row are added in the paired lifts. |
| [ChainDatumExpansion.lean 176–216](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L176-L216) | Support of the additions and the residue count with half the final exponent. |
| [ChainDatumExpansion.lean 218–254](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L218-L254) | Expansion into translated vacua and qN-admissibility. |
| [ChainDatumExpansion.lean 258–286](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L258-L286) | Unit inner coefficients, unchanged denominator and the looser N^(f m n_m) allowance. |
| [ChainDatumExpansion.lean 290–321](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L290-L321) | Regrouping transports joint invariance, and N is prime to Mq. |
| [ChainDatumExpansion.lean 324–383](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L324-L383) | Both coefficient factors at line 368, equality of tensors, and equality of restricted maps for every source form. |
| [ChainDatumExpansion.lean 385–433](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L385-L433) | The commuting projection and the M-only comparison on the original coefficients. |
| [ChainValuation.lean 153–174](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L153-L174) | The jointly invariant chain gives a sum over the intermediate level classes. |
| [ChainValuation.lean 214–267](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L214-L267) | The local caller uses p coprime to q and the ultrametric inequality with commuting datum operators. |
| [LocalDivisibility.lean 382–398](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L382-L398) | The full-mark branch consumes the expanded coefficient datum via its restricted map. |
| [LocalDivisibility.lean 407–448](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L448) | The split or large prime and nonexceptional cases use the expanded datum away from N. |
| [LocalDivisibility.lean 463–480](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L463-L480) | The actual branch at N passes the Up-integrality and ramification assumptions to its direct theorem. |
| [ValuationAtLevel.lean 400–431](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L400-L431) | The direct-chain identity supplies a common scalar, replacing paired gluing on the ramified source. |
| [ValuationAtLevel.lean 505–540](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L505-L540) | The direct chain uses the same Ψ and the Up^(m/2) image. |
| [ValuationAtLevel.lean 541–557](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L541-L557) | The call at line 544 uses the original weak datum, coefficient integrality at N and the commuting operators. Two N^(m f b) factors give N^(2 m f b). |
| [ArchimedeanSize.lean 347–386](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L347-L386) | The trivial twist supplies empty Q at line 378. The separate kernel product and class-count estimates retain their hypotheses. |
| [ArchimedeanSize.lean 387–424](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L387-L424) | The coefficient allowance is squared at line 416. Line 402 retains the f m r^8 log N correction. |
| [ArchimedeanSize.lean 426–447](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L426-L447) | The archimedean consumer uses the expanded map equality at line 445. |

Liu, *The Rhythm of Primes*, v1, Proposition 8.9 gives the data sizes.
Proposition 19.2(a,b) gives the sharper half-exponent for the gluing
count and the restricted-map identity. Its part (c) recovers the
original coefficients by projection. Theorem 19.12(b) uses the latter
datum at the level prime. Theorem 20.4 uses the former at the trivial
twist. Its printed branching calculation uses the saving
`#Φ_a · a log N`. In the formal trace the lower bound for the sum of
branch exponents keeps the additional `f m r^8 log N` error. The
chapter pays that term in the formal remainder.
[Liu, pp. 32, 123–125, 133–134, 139](https://hexagonmath.org/pdf/2611.01236v1#page=32).
