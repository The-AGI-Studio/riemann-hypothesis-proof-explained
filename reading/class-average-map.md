# Source register for the class average

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Read [the calculation](school-class-average.md) with the [two error estimates](two-errors-20261228.md). This concerns the shorter rewrite of the Alpöge–Claude argument. No new verification of the original Lean proof is claimed here.

## Trace the calculation

| Source | Role | What to check |
|---|---|---|
| [Setup 73–78](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L73-L78) | The level and its freeness condition. | Assumed for the same filling. |
| [Setup 112–126](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L112-L126) | Rank, degree, root discriminant and size assumptions. | Keep both rank assumptions distinct. |
| [Setup 508–528](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L508-L528) | The auxiliary prime and lower bound for the number of translates. | A positive relative index excludes the infinite-index convention. |
| [Basic 129–134](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/Basic.lean#L129-L134) | Inverse stabilizer orders weight the class sum. | Imported definition. |
| [ClassSums 169–175](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/ClassSums.lean#L169-L175) | Reduction to the class sum when the level fixes the function. | Imported normalization. |
| [ClassSums 369–403](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/ClassSums.lean#L369-L403) | Finite translated sums preserve integrals. | Imported common-level argument. |
| [Climbing 499–506](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L499-L506) | Collapse of all stabilizer weights to one. | Uses freeness. |
| [LatticesOfCorank 40–83](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L40-L83) | Pass from translate bounds to all classes. | Reconstructed with a signed surplus. |
| [LatticesOfCorank 88–135](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L88-L135) | Congruent inverse rows force equal cosets. | Imported arithmetic. |
| [LatticesOfCorank 141–269](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L141-L269) | Transport to one common grid, its row condition and choices of representatives. | Uses the original isometry and level inclusions. |
| [LatticesOfCorank 269–286](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L269-L286) | The modulus has index N to power f. | Imported factorization. |
| [LatticesOfCorank 319–405](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L319-L405) | Encoding of a passing row by the quotient and free residues. | Reconstructed conditional on primitive extension and the index identity. |
| [LatticesOfCorank 417–451](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L417-L451) | Saturation, index and scaled discriminant. | Imported structure theorem. |
| [LatticesOfCorank 452–481](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L452-L481) | Individual weight bound and lower bound on d. | The new exponent is one smaller in the cutoff. |
| [LatticesOfCorank 516–561](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L516-L561) | Use the count on a fixed lattice. | Compare normalization. |
| [LatticesOfCorank 570–583](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L570-L583) | The sum over indices. | The ideal zeta and submodule sum estimates remain inputs. |
| [SiegelLemma 630–635](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/SiegelLemma.lean#L630-L635) | The sum over rational subspaces. | Imported geometric theorem. |
| [LatticesOfCorank 597–653](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L597-L653) | Regroup the nonnegative sum. | Keep the lattice in the record. |
| [LatticesOfCorank 684–761](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L684-L761) | Comparison with the size parameter. | We retain the stronger rank data throughout. |
| [LatticesOfCorank 774–822](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/LatticesOfCorank.lean#L774-L822) | Target across all classes. | This is the interface to the pair count. |
| [FramesOverLattice 585–591](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/FramesOverLattice.lean#L585-L591) | Number of terms for a fixed label and lattice. | Includes the second class. |
| [Count 125–211](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Count.lean#L125-L211) | Term pairs and normalization of the pair count. | The refinement uses the same rank and discriminant ranges. |

## Scope of the comparison

The estimate for each index uses $`r+l=k`$ with $`l\ge0`$ and $`d,i\ge1`$. Keeping $`D^{\mu+1}`$ also works at $`r=0`$ and $`l=0`$ whenever the corresponding assumptions hold. The sizes of the field and rank used for the two fractional exponents are the stronger ones in the same admissible datum. The linear rank bound by itself would be insufficient.

The improved exponent and geometric series apply to the restricted region where the previous common bound is available. Only the cut contribution receives the improvement. The entire argument still imports the amplitude, gain, covariance, cutoff and meeting hypotheses in [the earlier register](two-errors-map-20261228.md). For the strict final inequality the reference size is positive because the source dimension is positive and H contains the identity. Formalization of these refinements, independent human review and an elementary account of every import remain open.
