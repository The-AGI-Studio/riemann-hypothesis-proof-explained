# Cited inputs and open work

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. Independent AI reviewers checked earlier drafts. No human mathematician has reviewed it. We ran one proof checker on the published compact export and its matching challenge in a CPU Colab notebook. We did not build the Lean project, regenerate its export or replay the original long edition. [Compact replay and evidence](replay/README.md) The deep inputs to the three central estimates are used by citation.

On 20 November 2026, Levent Alpöge released an argument in Lean, a language in which computers can check proofs. In his announcement he wrote, “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” He also describes formalizing the argument with Claude. The Lean Focused Research Organization and the Mathlib Initiative, which maintains a library of mathematics written in Lean, confirmed that the release proves the Riemann Hypothesis as defined in that library. Andrew Sutherland reports checks run with Claude Code. Separate proof checkers accepted saved copies of the formal derivations for all five main theorems, including those about Dirichlet L-functions. The checks depend on the programs applying the rules of logic correctly and on the library definitions expressing the intended mathematics. Sutherland traces the difference between two compiled files to “the name of one bound variable in BBtop.eq_1,” an automatically generated intermediate result. None of the five proofs uses that result. He reports that “the export from the sandboxed build is byte-identical to ours,” meaning that the saved proof files match exactly. [Alpöge’s announcement, p. 1](https://alpo.ge/remark.pdf#page=1) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s original checks and limitations](https://math.mit.edu/~drew/grh/) · [Sutherland’s rewrite checks](https://math.mit.edu/~drew/shortgrh/)

We follow the shorter, readable edition of the Lean proof. We compared the five final theorem statements across editions and reproduced selected examples. The published verification records describe formal checks of both releases. This explanation takes its deep inputs from cited Lean results. At this edition’s freeze we had read 125 of the 175,187 Lean source files in the public original repository in full, covering 10,332 lines. One file had been read in part, and 175,061 were unread. The published verification records describe the checks of the original release.

The readable edition contains 803 Lean source files under `grh/src/`. The reading ledger records all 803 as read in full. This explanation cites line ranges in 334 of those files. [Sutherland’s count of the readable edition](https://math.mit.edu/~drew/shortgrh/)

The inventory groups dependencies found during the source reading and independent AI reviews. Other dependencies may remain. Related lemmas appear under the same item. The phrase counts measure how often the chapter uses those words. The chapter text links the named declarations where the inputs are used.

## Chapter 1

[What was proved](chapters/01-what-was-proved.md) lists and links the exact results at the points where they enter. The inventory below groups 2 cited inputs or coverage limits. The phrase “the source” appears 0 times in the chapter.

- Analytic continuation of zeta from its convergent series on the right of 1 and the characterization of its pole at 1.
- The completed zeta functional equation, its symmetry and the transfer between zeros of the completed function and nontrivial zeros of ordinary zeta.

## Chapter 2

[A weighted count of prime powers](chapters/02-weighted-prime-count.md) lists and links the exact results at the points where they enter. The inventory below groups 2 cited inputs or coverage limits. The phrase “the source” appears 0 times in the chapter.

- The prime number theorem for the weighted count, including its constant and the allowed error. The constant is chosen to make the remainder tend to zero.
- The analytic continuation and zero information underlying the logarithmic-derivative identities. Chapter 8 gives the integral transform, pole and residue calculation.

## Chapter 3

[How the prime count enters the construction](chapters/03-building-the-construction.md) lists and links the exact results at the points where they enter. The inventory below groups 10 cited inputs or coverage limits. The phrase “the source” appears 15 times in the chapter.

- The existence theorem for the admissible parameters and for a lower chain with the prescribed Poincaré condition.
- The seesaw identity comparing periods of the two chains, including the pairing and unfolding results needed in its proof.
- Adelic lattice compactness, local completion and integral field-basis results used in bounded-frame and short-basis arguments.
- The primitive-frame and cut constructions at places, including the local valuation and lattice comparison inputs.
- The existence and normalization of additive characters on the adelic quotient and the vacuum and rapid-decay inputs to the slice estimate.
- The class-function formula and the skewing operator’s product rule used to compute the Green coefficient.
- The construction of Green characters and the proof that the resulting functions are genuine characters, through the lift of the Brauer function.
- The ramification identity that makes the even-stage coefficient zero.
- The lattice orbit result that identifies lattices with the same string intersection.
- The exact term-by-term correspondence between Rubinstein’s per-word hypotheses and the linear maps used here.

## Chapter 4

[Theorem A gives short forms and controls denominators](chapters/04-short-forms.md) lists and links the exact results at the points where they enter. The inventory below groups 6 cited inputs or coverage limits. The phrase “the source” appears 37 times in the chapter.

- Integrality at split and large primes, the collision bound, and the diagram and low-column estimates used to control moving a marked operator.
- The elementary-divisor theorem for the edge operator over the valuation ring, including the input Frobenius congruence and exact large-degree conditions. The chapter derives the degree bound in each generic matrix copy used by the averaging argument.
- The all-bases substitution that preserves the vanishing threshold, and the structural results that identify the edge matrices and their allowed residue classes.
- Tight-frame resolution, the construction of the integral vacuum, and existence of a theta zero with the required Appell–Humbert compactness data.
- The Chowla–Selberg area and discriminant formula and the estimates that place each factor within the stated $`x^{50}`$ budgets.
- The remaining source inequalities on the norm and the ordinary-size factor, including $`\log C_B\le -S_g+E+b`$.

## Chapter 5

[Theorem B provides enough independent directions](chapters/05-independent-directions.md) lists and links the exact results at the points where they enter. The inventory below groups 13 cited inputs or coverage limits. The phrase “the source” appears 51 times in the chapter.

- Packing separation and compact reduction used to obtain the finite frame, including the lattice and short-basis inputs.
- The shared-lattice and index-divisibility theorem and local elementary-divisor inputs to the weighted lattice count.
- The real-place gauge bound and the quadric-volume integral, including the asserted measure estimates for the constituent charts.
- The band-limit theorem, local norm-density bound and global sieve used in the energy estimate.
- The dimension transfer to the good-forms space and the dimension comparison under the first-step map.
- The two second-moment inputs, including the near-isometry theorem. The dimension bound and the constants in Theorem B are calculated from these inputs and the scale comparisons below.
- The formal degree, the multiplicity formula and the compact quotient results behind the trace calculation.
- Global Artin reciprocity and compatibility with norms, the local norm theorem, weak approximation, and finiteness of the ideal class group.
- The continuation and behavior at 1 of the Hecke L-functions used in the prime-density argument. Chapter 6 explains one continuation argument and lists the analytic results it uses.
- Siegel’s formula for the local mass factors and the geometry-of-numbers inputs for the perpendicular-lattice bound.
- The trace vanishing transferred across coprime polynomial factors.
- The Harish-Chandra equation for the compact character, completeness of the compact characters, and the Weyl character and denominator identities.
- The exact scale comparisons in the ramification specialization, including the codimension estimate for the ramified source and the bound $`b^{-8}5\log(1+2b^2)\le2/b^2`$.

## Chapter 6

[Theorem C puts a lower bound on the same family](chapters/06-determinant-lower-bound.md) lists and links the exact results at the points where they enter. The inventory below groups 21 cited inputs or coverage limits. The phrase “the source” appears 152 times in the chapter.

- The exchange and one-square identities, the first higher-lift identity and the constant-term and nonvanishing inputs for the analytic factor $`\Lambda(e+1)`$.
- The algebraic class sum, the theta pairing and the reproducing and peak approximation identities. These supply the comparison before the coefficient estimates are applied.
- The coefficient inversion identity, the local circle factorization, the weighted circle-mean theorem and the two-exponential description of the signed unitary group. The chapter uses these sources to derive compact projection, smoothing, Schur orthogonality and the idempotent-kernel identity. It derives the coefficient comparison and propagation, starting from the cited first-level Casimir lower bound, the compact invariance and adjoint identities, the linear norm growth at each level and the two-exponential description of the group. [New.coeff_eq_dsCoeff_of_isKHighest](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Rigidity/KernelFixes.lean#L508-L592) The volume argument starts with the scaling of volume in a real vector space, the properties of an invariant measure and integration of a nonnegative function in either order. It derives the group-volume bound and the decay bound used for square integrability. [New.eventually_exists_isCircleFactorization and New.IsHolOfWeight.circle_mean_weightMinors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/HighestVectorExtension.lean#L567-L735) · [New.exists_analytic_path](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Holomorphic/HighestVectorExtension.lean#L228-L249)
- The gluing class count and the hook and tight-frame normalization bounds. The chapter works through the operator norm once these inputs are supplied.
- Minkowski’s convex body theorem and the finiteness of ideals of bounded norm used for the covering and unit bounds.
- Local reciprocity and Hilbert 90, including the local root-existence result used in deriving the local-unit index. The chapter calculates the index from this input.
- The crystalline rank and local cup-product bounds, including the small-loss length estimate at the original place and the estimates for the odd components.
- The period-ring exact sequences, cyclotomic and Witt-coordinate theorems, and the adapted Taylor-frame and projection theorems used to bound the denominators.
- Amitsur’s formula for coefficients of a matrix built from blocks. The worked polynomial and trace manipulations use it as an input.
- The precise rational normalization of the chain-volume ratios, including the first lift at a cut, the allowance $`A\ge x^4fa`$, the single-lift period and volume bounds and the height allowance $`2m^2t x_1`$.
- Existence of controlled auxiliary spanning forms and the remaining seesaw and twist identities used to compare their twisted periods. The basis selection and product-formula calculation begin from these inputs.
- The real inverse function theorem for moving frames and Witt’s extension theorem for isometries of subspaces.
- Poisson summation, its character functional equation, and the local factors used in the continuation of the Tate integrals.
- Existence of the equivariant lift, the extension of smooth vectors and the reproduction and compatibility identities used to pass between models.
- Continuous Galois representations attached to the Hecke eigensystems, integral characteristic coefficients after choosing a stable lattice, split-place Hecke compatibility and crystalline jumps at the coefficient prime. [New.Selmer.exists_isMainSummand_descentPair](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/RowsFromEigensystems.lean#L480-L552) · [New.Selmer.isRepOfType_of_hasProductLabel](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/AttachedRepresentations.lean#L641-L700) · [New.Selmer.exists_ellVal_le_and_diagOp_mem_ellIntegralForms](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L519-L595)
- Global Artin reciprocity in the auxiliary-prime, cocycle and Kummer arguments, including when principal ideles act trivially, and the power-residue rule for units with its detection converse. [New.artinMap_surjective](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Global/NormTheorems.lean#L64-L87) · [New.abelianLift_artinMap_principalIdele_eq_one](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Global/ArtinReciprocity.lean#L521-L540) · [New.IsLargeLevel.SplitPlaces.power_residue_reciprocity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/GreenbergWiles/SplitPrimeReciprocity.lean#L903-L935) · [New.mem_sup_of_kummerChar_artinMap_eq_one](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/Global/ExistenceTheorem.lean#L577-L636)
- The local hyperplane-count recurrences, endpoint evaluations, elementary-divisor decomposition and finite Hecke coset-sum model are inputs. The chapter derives the adjoint relation for complementary indices by inverting cosets and tracking the scalar matrix. The chapter derives the root reflection from the adjoint relation by matching every coefficient. It then uses the reflection and the endpoint pairing to obtain the full chain. The transfer from the local cofactor annihilation to the vanishing Hecke pairing is derived by the adjoint rule for each power of the operator. From the local recurrences the chapter derives both the endpoint pairing and the cofactor annihilation. [New.Patching.isRoot_chain_of_norm and pairing_aeval_heckeCoset_eq_zero](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/LocalGL/SphericalChainLemma.lean#L531-L627)
- The local compatibility theorem for Hecke and Frobenius actions, the separate tame-generator identity, the Higman operator, commutation of the Hecke factor, root-chain vanishing, base-level fixedness, the definition of the tied ideal and the supply of integral lifts. Using these inputs the chapter works out the weighted trace identity, the local corrections, the tied-trace cancellation and factorization through the group norm. The compact mean, the triangular factorization, the subgroup correction and unit-value calculation in the rank-two residue sum, and the integral realization of the weighted Hecke operator are worked out in [Chapter 6, part 10](chapters/06-determinant-lower-bound-part-10.md). [New.Patching.BaseLevel.exists_deformed_norm_family and exists_norm_apply_eq_smul](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/AuxiliaryPrimeTie.lean#L248-L347) · [New.Patching.BaseLevel.tiedIdeal](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TiedTraces.lean#L410-L450)
- The prime-adic lower bound for a derivative coefficient and the upper bound on the common multiplier that makes test values integral. The chapter works out the character selection from these inputs. [New.Data.exists_rpow_neg_localPrimeSumTotal_le_norm_coeff](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/BoundAttained.lean#L371-L442) · [New.Data.exists_isTestForm_le_norm_inner_trivialLift](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L557-L849)
- The scale comparisons in the single-lift and final determinant bounds, including the smaller scale, the number of missing directions and the bounds that charge their cost against the global allowance. [New.Data.heightLe_inv_ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L851-L964) · [New.Data.mul_completion_cost_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L117-L131)
- The free-module lift in the tilting argument and the size and separation hypotheses in the crystalline defect cases. The examples check the arithmetic once those inputs are supplied. [New.Selmer.tilting](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/Descent.lean#L62-L134) · [New.Selmer.normLength_dualDefect_le_defectBound_of_isTameType](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/CrystallineDefect.lean#L487-L513) · [New.Selmer.normLength_dualDefect_le_of_crystallineSizes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/CrystallineCocycles.lean#L548-L647)

## Chapter 7

[How the two bounds force the prime-counting estimate](chapters/07-combining-the-estimates.md) lists and links the exact results at the points where they enter. The inventory below groups 4 cited inputs or coverage limits. The phrase “the source” appears 1 time in the chapter.

- The three estimates from Chapters 4–6, the admissible-data bounds and the threshold $`n\ge D/2`$ used in the comparison.
- The growth conditions $`2(4L+2I)\le fa(\log b)^5`$, $`m\ge\sqrt{x}`$, $`\log b\le2x^\eta`$ and $`\log x_1\ge x^{\eta/12}`$.
- The place-count relations $`f=\varphi(q_0)N_a`$ and $`N_a/N_b\le\log b`$, and the numerical remainder allowance of $`26/y`$ in the passage between cutoffs.
- The quantitative prime number theorem for the far remainders with any fixed power-of-logarithm saving used there.

## Chapter 8

[Why the estimate rules out a zero](chapters/08-ruling-out-off-line-zeros.md) lists and links the exact results at the points where they enter. The inventory below groups 4 cited inputs or coverage limits. The phrase “the source” appears 1 time in the chapter.

- Analytic continuation and the functional equations of Dirichlet L-functions, including transfer through the primitive character associated with a nonprimitive character.
- The identity $`\zeta(-2)=0`$, the primitive Gauss-sum magnitude used in the Fourier calculation and the nonzero Gamma-factor bound on the fixed box.
- The analytic and arithmetic inputs for the auxiliary-prime estimates, including the uniform bounds for twisted L-functions and Dirichlet’s result on primes in an invertible residue class.
- The positive-measure form of Landau’s theorem. The chapter works through the sign and pole argument and uses the cited result for the general analytic step.

## Chapter 9

[What was checked and what a human proof still needs](chapters/09-verification-and-open-work.md) lists and links the exact results at the points where they enter. The inventory below groups 4 cited inputs or coverage limits. The phrase “the source” appears 1 time in the chapter.

- The checker soundness and interpretation of the mathematical library on which the reported verification relies.
- The comparison of all five final declarations has been made. The full original archive was unavailable to us. We compared all five final declarations and read a small part of the original source through individually available public files. The public repository's file list establishes the file count only.
- The reference to Rubinstein’s working guide concerns his explanation of the role of the hypotheses and his partial arguments. The guide leaves their full proofs to other sources.
- The classical equivalences used by Sutherland’s separately reported check of the Robin and Lagarias consequences.
