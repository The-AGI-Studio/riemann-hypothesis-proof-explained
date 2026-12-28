# Source map for the exceptional-prime marking sizes

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Chapter SHA-256 `f85cb102366fdd815bcfc4056d4032be1e374baaf18aa8a405ab8b1d3264be5c`.

The one-based ranges are under `grh/src` at `72fead102f663d5c7a407964a13dc0cf9d977207`.
[Liu, Lemma 19.6 and Theorems 19.8, 19.9 and 19.13](https://hexagonmath.org/pdf/2611.01236v1#page=127)
gives the local application. [Definition 21.13 and Theorem 21.14](https://hexagonmath.org/pdf/2611.01236v1#page=152)
give the large-degree conditions and the elementary-divisor theorem.

The earliest local input after specifying the exceptional-prime domain is the
orbit and induced-residue description. The source constructs the Frobenius cycle
on that orbit and supplies the one-place Hecke identification. The colength
and gauge are two estimates on the same module.

| Source | Use |
| --- | --- |
| [Existence.lean 890-906](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L890-L906) | One datum fixed before the local choices. |
| [AdmissibleData.lean 77-124](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L77-L124) | Scale bounds, rank intervals, tower exponent and divisibility of b. |
| [AdmissibleData.lean 174-218](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L174-L218) | Definitions of f, k and a. |
| [FieldsAndPlaces.lean 150-170](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L150-L170) | The parameter exclusions give p at least 13 for a non-split prime. |
| [Magnitudes.lean 53-88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L88) | Parameter constant and a = xb. |
| [Magnitudes.lean 419-453](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L419-L453) | Rank intervals and the exact rank subtraction. |
| [Magnitudes.lean 469-495](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L469-L495) | Field and place-count bounds. |
| [Sizes.lean 46-94](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L46-L94) | Scale powers, m squared and the saving x1 to the power 3 l0 squared. |
| [LevelAndTwists.lean 212-244](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L212-L244) | The level prime and the lower bound x1 <= N. |
| [ShortColumns.lean 86-111](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L86-L111) | Loss, least stage block and collision modulus. |
| [MarkedPrimes.lean 51-99](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L51-L99) | Mark, full mark and fibrewise counting of A_l. |
| [MarkedPrimes.lean 111-136](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L111-L136) | Odd order, inertness and the two block bounds. |
| [MarkedPrimes.lean 146-169](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L146-L169) | The 2-adic argument gives m dividing the order of -p. |
| [MarkedPrimes.lean 225-248](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L225-L248) | Choose one member per pair to obtain a full mark. |
| [MarkedPrimes.lean 252-308](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L252-L308) | Exceptional orbit, distinct conjugate primes and residue norm. |
| [MarkedPrimes.lean 310-341](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L310-L341) | Mark cardinality, p away from level and both directions of the odd step. |
| [MarkedPrimes.lean 487-503](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L487-L503) | No collision after a full mark. |
| [MarkedPrimes.lean 515-557](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L515-L557) | Transfer and low-column expenditure, including the p >= m branch. |
| [MarkOperator.lean 47-103](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L47-L103) | Large degree and both size comparisons. |
| [MarkOperator.lean 105-140](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L105-L140) | Both terms in c and the conversion to the marked half. |
| [MarkOperator.lean 142-186](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L142-L186) | Injective indexing of the orbit by the order of the o0-th power. |
| [MarkOperator.lean 265-333](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L265-L333) | Directed embeddings and their Frobenius relation. |
| [MarkOperator.lean 345-386](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L345-L386) | The marked operator, orbit witness and scale exponent. |
| [MarkOperator.lean 391-414](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkOperator.lean#L391-L414) | The numerical handoff to the one-place Hecke estimate. |
| [ElementaryDivisorTheorem.lean 380-405](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L380-L405) | Large-degree predicate and equal halves of the cycle. |
| [ElementaryDivisorTheorem.lean 1079-1094](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/ElementaryDivisors/ElementaryDivisorTheorem.lean#L1079-L1094) | Imported elementary-divisor theorem on the image lattice. |
| [HeckeEdges.lean 769-799](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L769-L799) | The one-place theorem, local splitting, valuation and maximal compact. |
| [HeckeEdges.lean 845-864](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L845-L864) | Intertwining by evaluation and identification of dimension. |
| [LocalDivisibility.lean 218-244](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L218-L244) | Collision summand and normalized gauge. |
| [LocalDivisibility.lean 252-283](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L252-L283) | Exchange of divisibility and charges at each of m marked lifts. |
| [LocalDivisibility.lean 287-362](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L287-L362) | Ceiling cost, m copies of the product and the common modulus. |
| [LocalDivisibility.lean 372-398](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L372-L398) | One weak datum on both summands and the bound on their sum. |
| [LocalDivisibility.lean 402-423](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L402-L423) | The quantifiers over twists and sources. |
| [LocalDivisibility.lean 449-462](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L449-L462) | Exceptional branch uses the same module for colength and gauge. |
| [JetExponent.lean 116-128](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L116-L128) | Compare the base loss to the general loss. |
| [Estimates.lean 314-325](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L314-L325) | Here the allowed loss is twice the base loss. |
