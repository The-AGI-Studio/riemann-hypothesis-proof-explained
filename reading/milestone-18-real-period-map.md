# Source map for the real period

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This map accompanies [The real period from a smooth Witt section](milestone-18-real-period.md).
The source in prose is Liu, *The Rhythm of Primes*, preprint v1,
§31.11(b)–(d) and §§31.13–31.17. The formal source is
`grh-lean` at `72fead102f663d5c7a407964a13dc0cf9d977207`, with one-based line numbers under `grh/src`.
[Constancy and period setup][liu270] · [Witt data and prescribed slices][liu272] ·
[Period calculation and application][liu274]

## Construction and period identity

| Chapter point | Prose reference | Pinned declarations and scope |
| --- | --- | --- |
| Adapted $`D,D_1`$, even rank $`n=2j`$, weight fixed before character | Liu 31.11(d), 31.17 | [Existence with the exchanged zero slice][exchange] quantifies $`\Phi,\Lambda`$ before $`\mathfrak c`$. [Split tame characters][weight] have positive weights and a nonempty, conjugate-disjoint set of finite ramified places. The nat part of the fixed integral weight is used before any character is chosen. |
| Smooth local unitary $`k`$ for spans | Liu 31.15(a) | [Explicit Lie-algebra matrix, inverse function theorem and global smooth extension][chart]. The assertion is about spans, and the column change remains in the formula. |
| Smooth $`\Gamma`$, nonnegative compact $`\sigma`$ equal to one at $`x_0`$ | Liu 31.15(a) | [Local inverse and lifting a projection back to the original frame][inverse] and [the precise Witt bump hypotheses][bump]. The inverse agreement at the base Gram $`J_0`$ and agreement on the bump are separate properties. |
| Projection survives right multiplication inside the section | Liu 31.15(b), 31.17 | [Actual projection invariance][projection] and [the conditional comparison for the smoothed projection][conditional-projection]. If every second bump vanishes, both sections are zero. If any is nonzero, its moved Gram equals the original Gram and validates using the inverse. |
| Compact nonnegative small profile and prescribed exchanged zero slice | Liu 31.16(a)–(b) | [Small determinant bump][small], [common Gaussian mass and Fubini over the real and finite data][zero], and [onto at zero by switching the roles of the decompositions][onto]. The exchanged zero slice uses the same $`v`$ and the one scalar $`\kappa`$. |
| Compact large profile and Schwartz moments | Liu 31.16(c) | [Real coordinate reading and exact section][coordinates], [Schwartz external product][product-moments], and [compact image and realization of the section][large]. The large profile has two bumps, the conjugate top-block determinant and the target twist $`j-\mu_w`$. |
| Block translation at $`h`$ and size of $`\rho`$ | Liu 31.15(c), 31.17 | [Upper-block unitary $`u`$ and lower block $`q^{-1}`$][blocks], [support and the identity near $`h=1`$][support], [moving the slice and the zero branch][cancel], and [the proof choosing the finite-identity block before all tests][period-proof]. Both Weil operators use [the same determinant action][weil]. |
| Determinant phase in the divisor | Liu 31.17 | [The exact complex identity][power]. The top-block conjugate appears in the formal formula. The idele has determinant $`B_\infty`$ at infinity and $`1`$ at finite places. The divisor uses its $`\mathbb A_E`$-module to power $`j`$. |
| Theta functional, both actions and finite factors | Liu 31.13, 31.17 | [The functional][theta-functional], [finite standard column datum][column], [rank twist][rank-twist] and [tensor factorization][theta-product]. The lower translation is zero and the characters of the second factor are $`(\gamma_\nu,\gamma_\nu)`$. |
| $`I_0(\mathfrak c)`$ and quantifiers | Liu 31.11(b), 31.17 | [The even-rank constancy theorem][constancy] and [the period declaration][period]. For each $`h`$ a single $`p`$ works for every invertible $`B`$, $`\beta,f,x,g,y`$. The large integral and $`I_0`$ use $`W_1.\mathrm{quotMeasure}`$. See the [constancy and fixed-character chapter](milestone-18-equal-rank-positive-mass.md). |

## Coefficient and exchange interfaces

| Claim or test | Where to check it |
| --- | --- |
| For a nonzero large slice, every real component of its Gram is represented by $`t'`$ | [Definition of represented][represented-def], [slice support and inverse column change][theta-functional], [frame support][support], and [application to the constructed vectors][exchange]. In the coefficient test the index is invertible. The general definition itself need not impose that restriction. |
| At the represented test with fixed form $`J_{V'}`$, the quotient integral uses the same real block and finite scalar as the small comparison | [Period inserted into the fibre comparison][coefficient], [centre-coefficient statement and both branches][represented] and the [mixed-model chapter](milestone-18-mixed-model-quotient-measures.md#the-two-quotients-of-the-top-coefficient). The integral in the quotient disintegration is an input to the real-section chapter's comparison, and is traced in the mixed-model chapter. |
| Outside the represented class both coefficients vanish | [The two cases of the vanishing proof][represented]. The new section gives the supported-slice case. The arbitrary-vector all-negative small-target alternative calls the separate [sign theorem][sign-branch]. |
| Exact test and reference row | [Self-dual and outside-class test pairs][test-pairs] and [special-fibre coefficient at the integral dual frame][uniqueness]. The integral shears, their averages and equivariant uniqueness to all standard rows belong to [the uniqueness input][test-consumer]. |
| Constant in the row/column identity and ratio | [Quantified row/column identity][rank-identity], [period-to-exchange consumer][consumer] and [existence from the constructed sections][exchange]. The fixed positive $`K`$ is chosen before the tame character, the comparison scalar is chosen per character, and the quotient $`\ell=\vert I_0\vert ^2/L_*(j)`$ still depends on the fixed $`v_1`$ and possibly on the character. |

## Audit crosswalk

Read this with the 26-row author audit (earlier editorial record).
The real section supplies the construction portion of row 3. The mixed-model
chapter gives its quotient disintegration, with the named absolute integrability
input. Row 11 supplies constancy. The new support implication gives the outside-class
input of row 4 for the constructed section. The Fourier uniqueness proof and
arbitrary-vector sign proof remain inputs. Row 12 gets the required real
period with its original divisor. Row 13 still uses row 4 to conclude the
standard-data identity. Rows 5 and 6 concern the one-plane line and cone
arguments, used downstream. Rows 19 and 20 concern uniformity across
characters and their orientations, with the fixed vector from row 18
available one character at a time.

[liu270]: https://hexagonmath.org/pdf/2611.01236v1#page=270
[liu272]: https://hexagonmath.org/pdf/2611.01236v1#page=272
[liu274]: https://hexagonmath.org/pdf/2611.01236v1#page=274
[zero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L50-L115
[onto]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L117-L130
[chart]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L132-L177
[product-moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L179-L206
[inverse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L208-L235
[bump]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L237-L291
[projection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L294-L321
[coordinates]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L322-L364
[small]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L366-L400
[large]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L402-L459
[conditional-projection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L462-L495
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L498-L521
[power]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L524-L549
[cancel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L552-L600
[support]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L602-L646
[period-proof]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L648-L734
[exchange]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L736-L786
[theta-functional]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L70-L105
[theta-product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L337-L361
[constancy]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L383-L425
[rank-identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L436-L467
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L762-L790
[coefficient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L839-L943
[represented]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1013-L1088
[uniqueness]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1101-L1149
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1164-L1183
[sign-branch]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/NegativeIndices.lean#L438-L458
[test-pairs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L511-L540
[test-consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L752-L790
[weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/WeilAction.lean#L323-L343
[rank-twist]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/Defs.lean#L149-L156
[weight]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/SplitTameCharacters.lean#L207-L230
[represented-def]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/SingularForms/CentreCoefficients.lean#L223-L226
[column]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineGaussSums.lean#L67-L75
