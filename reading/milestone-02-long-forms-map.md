# Source map for long forms and lattice completion

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Chapter SHA-256 `dbe533d3c3e51695105779c53ef5fe1d6f13c944bc835029746321c03502a288`
Formal source `lsernau/grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`.
The chapter reconstructs Step 21 from named inputs on one admissible datum.
[Liu's Theorem 7.14](https://hexagonmath.org/pdf/2611.01236v1#page=27) supplies the
general lattice application. [Theorem 33.19](https://hexagonmath.org/pdf/2611.01236v1#page=314)
and [§§36.2–36.4](https://hexagonmath.org/pdf/2611.01236v1#page=356) give the
auxiliary span, inverse bounds and their use in Theorem C. The sources and
arithmetic below use the same inverse orientation.

| Use | Pinned range | What it supplies |
| --- | --- | --- |
| Prime places and height | [Heights.lean 29–48](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L29-L48) | Prime places carry both a rational prime and an isomorphism. The height uses one multiplier across the family. |
| Height arithmetic | [Heights.lean 135–170](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L135-L170) | Product and power bounds. |
| Constant family | [Heights.lean 193–230](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L193-L230) | The product formula on the multiplier's rational norm and the inverse-constant witness give the signed bound. |
| Index on every allowed twist | [TwistedLattice.lean 144–164](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L144-L164) | One local matrix per prime place and a common valuation allowance per prime. |
| Conjugate covolume and extension | [TwistedLattice.lean 268–340](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L268-L340) | Gram determinant of conjugated coordinates and the squared-norm cost of adding vectors. |
| Two-sided integrality | [TwistedLattice.lean 412–463](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L412-L463) | Bound the scaled Gram determinant using both local index matrices for the same twist. |
| Twisted-lattice inequality | [TwistedLattice.lean 444–508](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L444-L508) | Apply the product formula to the constant untwisted Gram determinant. |
| Target lattice | [IntegralTargetForms.lean 50–116](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L50-L116) | Supply the integral pairing, squared norm, volume and injective lifts on the target. |
| Regular twist exists | [FitTwistsExist.lean 514–534](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L534) | Choose an allowable twist at every prime place on this datum. |
| Small ratios | [FitTwists.lean 214–231](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L214-L231) | Keep both signs, all lift indices and coprime modulus norms. |
| Inverse single lift | [LiftVolumeHeight.lean 729–771](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L729-L771) | Use the signed inverse determinant estimate under regularity. |
| One family for all lifts | [LongForms.lean 135–151](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L135-L151) | Convert the denominator budget to the coefficient E₀/m with k canceled. |
| Hecke-ratio product | [Moduli.lean 222–250](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/Moduli.lean#L222-L250) | At most t ratios per factor. The coprime modulus power contributes zero local valuation. |
| Inverse chain factorization | [LongForms.lean 153–204](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L153-L204) | Use quotient ratios at 1 ≤ i < j ≤ m. Raise the inverse scalar to d and sum the m inverse single-lift heights. |
| Auxiliary source | [SpanningForms.lean 765–790](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/SpanningForms.lean#L765-L790) | Import short integral lifts on the principal source, keeping pointwise squared lengths separate from the target norm. |
| Projection and normalized scalar | [LongForms.lean 39–101](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L39-L101) | One nonzero scalar function for the whole auxiliary span. The projection is onto and supplies every conjugate's norm bound. |
| Auxiliary denominator | [LongForms.lean 103–115](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L103-L115) | Use turn ratios indexed by all 0 ≤ i,j < m. |
| Quotient basis and fixed volume ratio | [GramDeterminant.lean 30–67](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/LinearAlgebra/GramDeterminant.lean#L30-L67) | Select the added vectors from the given spanning set. In ratios the change-of-basis Gram determinant cancels. |
| Arithmetic scales | [Magnitudes.lean 53–88](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L53-L88) | The scale separation, x ≥ 1, log b ≥ 1 and a = xb. |
| Rank scales | [Magnitudes.lean 417–429](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L417-L429) | Use the underlying intervals m ≤ 2√x and r ≤ 3x⁵. |
| Size of t and f | [Magnitudes.lean 455–489](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L455-L489) | Use t = 5r and f ≥ x¹¹. |
| Cost from the missing dimension | [LongForms.lean 117–131](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L117-L131) | Convert the rank assumption to n′ ≤ 4d/b² and charge no more than db for the completion. |
| Final theorem C | [LongForms.lean 208–248](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L248) | Discharge every lattice hypothesis and absorb the two db charges. |
| Step 22 caller | [MainInequality.lean 94–141](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L94-L141) | Pass the same y, n, c = nβ and δ = dI to C at line 134. Lines 130–134 identify the handoff. |

The imported regularity and single-lift theorem, lower-chain construction and
factorization, and auxiliary spanning and projection results remain named inputs.
The local argument selects the basis, adds the inverse heights, applies the
twisted-lattice inequality and checks the completion and absorption on that datum.
Step 22 still owes the joined A/B/C comparison. The editorial pass 82 inventory is the
dated baseline for the wider integration.
