# Source map for the chosen and conjugate levels

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Chapter SHA-256 `63c77bfc0c38de9f8dc79b4c7cd70e41ac2af9cbfafbac695041df4de74d9cc5`
Formal source `lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`.
The first imported input is the existence and field description of one admissible $`D`$.
The next inputs are the level descriptions and the joint invariance, pairing,
formal degree or Bessel identity named by the consumer. The chapter derives the
threshold and the trace-norm argument and follows exactly what each consumer gets.

Liu's standard definite trace argument and free-level wrappers are in §16.1,
Proposition 16.2 and Lemma 16.3. Its plain chain sum is Proposition 16.1(c).
Proposition 20.1 uses the free level for short forms. Proposition 20.6 uses it for
terminal coordinates, and the gluing application uses it for evaluation and class sums.
[Liu §16.1](https://hexagonmath.org/pdf/2611.01236v1#page=89) ·
[Liu Proposition 20.1](https://hexagonmath.org/pdf/2611.01236v1#page=136) ·
[Liu Proposition 20.6](https://hexagonmath.org/pdf/2611.01236v1#page=140) ·
[Liu gluing](https://hexagonmath.org/pdf/2611.01236v1#page=325)

| Use | Pinned declaration or calculation |
| --- | --- |
| Fixed datum and both large primes | [Existence.lean 889–907](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L889-L907) |
| Admissible sizes and principal norm factors | [AdmissibleData.lean 96–165](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L96-L165) |
| Ranks and stage index | [AdmissibleData.lean 198–228](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L198-L228) |
| The two scale inequalities | [Sizes.lean 44–55](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L44-L55) |
| Principal primes smaller than the separate level N | [Sizes.lean 196–207](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L196-L207) |
| Number of infinite places, rank estimates and prime windows | [Magnitudes.lean 485–517](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L485-L517) |
| Norm identity, coprimality and exact orientation of the chosen factors | [ChosenPlaces.lean 59–125](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L59-L125) |
| Chosen-place count, valuation one and product of norms | [LiftChains.lean 375–433](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L375-L433) |
| Residue product order, chosen level, conjugate complement and injective indexing | [LiftChains.lean 449–512](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L449-L512) |
| One-prime rank four, full chosen rank two, integral stabilizer divisor | [LiftChains.lean 514–565](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L514-L565) |
| Bound on the common order | [LiftChains.lean 602–619](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L602-L619) |
| Definite proof with trace ideal and faithful complex embedding | [HeckeData.lean 929–994](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Shimura/HeckeTower/HeckeData.lean#L929-L994) |
| Lower chain ranks, chosen-level containment and plain kernel expansion | [ChainValuation.lean 153–166](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L153-L166) |
| Source X0 level and freeness | [Columns.lean 736–754](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L736-L754) |
| Short-basis level, dimension comparison and free-level input | [ShortColumns.lean 856–894](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L856-L894) |
| Last residue level, pairing, coordinates and trivial-twist norm | [IntegralTargetForms.lean 33–104](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L33-L104) |
| Grid half ranks, subgroup containment | [LastPath.lean 549–564](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/LastPath.lean#L549-L564) |
| Grid modulus contains the actual chosen factor | [LastPath.lean 593–606](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/LastPath.lean#L593-L606) |
| Both last-path halves and final class integral | [LastPath.lean 913–990](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/LastPath.lean#L913-L990) |
| Single-class bound at the grid target | [SpanningForms.lean 609–624](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/SpanningForms.lean#L609-L624) |
| Short-form span at principal grid level | [SpanningForms.lean 737–759](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/SpanningForms.lean#L737-L759) |
| Definite dimension, mass, and index | [SpanningTheorem.lean 66–94](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L66-L94) |
| Row-fixing first factor and class freeness | [GluingMaps.lean 195–205](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L195-L205) |
| Second factor at principal square level and evaluation | [GluingMaps.lean 936–950](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L936-L950) |
| Rank-one plain kernel sum | [AlgebraicPartIntegrality.lean 155–173](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L155-L173) |
| Rank-one projection in fitting twists | [FitTwistsExist.lean 500–512](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L500-L512) |
| Rank-one chosen level in the twisted-height construction | [TwistedValueHeights.lean 715–724](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L715-L724) |
| Projection uses that same free level in the twisted-height estimate | [TwistedValueHeights.lean 754–781](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L754-L781) |
| Filling takes the same places, norms, cardinals and prime bounds | [FillingData.lean 465–515](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L465-L515) |
| Both conjugate halves for divisibility by rational p_i | [FillingData.lean 428–446](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L428-L446) |
| Filling split congruence and full M divisibility | [BesselLevelStructure.lean 592–615](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L592-L615) |
| One-prime Bessel freeness at rank at most k | [BesselLevelStructure.lean 919–943](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L919-L943) |
| Diagonal reduction kills the definite component | [Moments.lean 691–723](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L691-L723) |
| Rank-one test on integral norm-one scalars | [SquareExpansion.lean 304–320](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L304-L320) |
| Weighted pairing for first-order denominator | [DenominatorBound.lean 1298–1304](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/DenominatorBound.lean#L1298-L1304) |
| Labelled projection stores the stabilizer divisor | [BaseLevelOfLabel.lean 635–640](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/BaseLevelOfLabel.lean#L635-L640) |
| Selmer class sums use the integral order quotient | [ClassSums.lean 264–272](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/Selmer/ClassSums.lean#L264-L272) |
| Two class-sum factors clear the two denominators | [FirstFactors.lean 458–473](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/FirstFactors.lean#L458-L473) |
| Gluing order bound in the complex norm estimate | [GluingMaps.lean 720–728](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L720-L728) |
| Gluing pairing in volume and height | [LiftVolumeHeight.lean 425–433](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L425-L433) |
| Trivial lift norm clears the stabilizer denominator | [AlgebraicPartIntegrality.lean 229–237](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L229-L237) |
| Kernel class sum uses the same divisor | [AlgebraicPartIntegrality.lean 345–353](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L345-L353) |
| Weighted twisted-height sum | [TwistedValueHeights.lean 224–235](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L224-L235) |
| Actual grid generator and its divisible factor | [PathData.lean 110–130](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/PathData.lean#L110-L130) |
| Source levels are intersections with the chosen level | [Columns.lean 629–645](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L629-L645) |
| Conjugate residue constraints and near-Bessel second moment | [SquareExpansion.lean 594–673](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L594-L673) |
| Splitting, residue norm and exact valuation by norm-factor identity | [WeilData.lean 53–105](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L53-L105) |
| Paired Lattice reduction, with conjugation before the second residue | [BesselLevelStructure.lean 495–519](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L495-L519) |
| Lifting independent scalar residues and the inverse-adjoint action | [Climbing.lean 95–133](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L95-L133) |
| Fixed frame vector supplies both meeting places | [SquareExpansion.lean 250–266](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L250-L266) |
| Reciprocal idele of M integral off a set containing both halves | [Moments.lean 963–981](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L963-L981) |

The norm product for one half is $`p_i^f`$. The near-Bessel meeting estimate uses
both halves, $`p_i^{2f}`$. Divisibility by $`M`$ on general finite adeles uses all
four halves. At the terminal level $`N`$ and the twist modulus $`Q`$ have separate
roles. The finite congruence giving freeness is at the principal primes $`p_0,p_1`$.

The common order $`G`$ at integral levels is a multiple of each stabilizer order.
A weighted sum needs $`G`$ to clear one stabilizer denominator. The iterated
first-factor sum uses $`G^2`$. The complex gluing estimate uses the inequality
$`|\Gamma\cap gKg^{-1}|\le G`$. These applications use the divisor or its size at
their actual levels. The free-class identities use the triviality statement.

The author's finite illustration and planted premise checks are in
[check_milestone_02_conjugate_level_freeness.py](../calculations/reading/check_milestone_02_conjugate_level_freeness.py).
