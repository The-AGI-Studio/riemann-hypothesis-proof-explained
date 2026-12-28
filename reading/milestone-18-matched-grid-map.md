# Sources for the matched grid, square, triangle and turns

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This map accompanies the [deduction for audit rows 21–22](milestone-18-matched-grid.md).
The formal links are to the revision identified in Liu's source record
and used in Step 27. The finite controls accompany an author reading.

## Row 21. The exchange and its domain

| Claim | Written source | Formal location and seam |
| --- | --- | --- |
| Nonzero exchange, uniform order of choices, and rank and sign bounds | [Liu 31.1, pp.259–260](https://hexagonmath.org/pdf/2611.01236v1#page=259) | [TheoremForPartners 995–1040][exchange1] uses the common ratio at rank $`N+2`$, constructs the tame record and identifies the finite and semilocal data. [1041–1103][exchange2] gives the same coefficient for the admissible pair of splitting characters. |
| Matched supports, complementary minor, graph cuts and the semilocal determinant module | [Liu 31.4–31.5, pp.260–262](https://hexagonmath.org/pdf/2611.01236v1#page=260) and [Step 27](c-standard-data-exchange.md) | [MatchingPartners 28–120][block], [249–321][semilocal], [599–638][sections] give the support cuts and norm-weighted section action. [EquivariantDifference 294–349][restriction] restricts the character to integer units when using the original match. |
| Common output covariance and standard generator | [Liu 31.6–31.8, pp.262–264](https://hexagonmath.org/pdf/2611.01236v1#page=262) | [EquivariantDifference 119–169][covariance], [235–267][factor], [TheoremForPartners 234–272][generation], [StableSpacesStandardData 143–159][stable]. Read the common change of variable before forming the kernel and using stable generation. |
| Return from the opposite space and the common splitting factor | [Liu 31.24, pp.279–280](https://hexagonmath.org/pdf/2611.01236v1#page=279) | [TheoremForPartners 309–363][adjoint] returns from the adjoint datum and absorbs its unit phase. [1041–1103][exchange2] applies the common twist. The authored [rows 19–20](milestone-18-coefficient-ratio-common-vector.md) supply the common-vector input. |

## Row 22. One square and its consumers

| Claim | Written source | Formal location and seam |
| --- | --- | --- |
| Combined product kernels, finite block indicators and character correction | [Liu 31.2 and its proof, pp.259–260, 280–281](https://hexagonmath.org/pdf/2611.01236v1#page=280) | [OneSquare 224–282][products], [381–462][fubini] give the upper and lower products and the common multiplier $`\eta(\det g_2)`$. |
| Primitive cuts for integral bounds, the common real multiplier, then the weighted equality | [Liu proof of 31.2, pp.280–281](https://hexagonmath.org/pdf/2611.01236v1#page=280) | [OneSquare 305–379][bounds], [476–538][scalar], [701–845][square], [965–1038][edges]. The Schwartz approximation applies to each bounded pairing. The two finite supports enter separately and only $`c`$ is divided out. |
| Two actions of the same residue character and the graph sum | [Liu 32.1, pp.285–287](https://hexagonmath.org/pdf/2611.01236v1#page=285) | [OneSquare 540–615][residue], [SquareLaw 55–84][law], [123–211][graphs], [331–365][complement]. The independent left and right basis changes contribute the two group orders. |
| Triangle, reversed order and conjugation | [Liu 32.2–32.3, pp.287–293](https://hexagonmath.org/pdf/2611.01236v1#page=287) | [ChainNorms 143–305][triangle] fixes the block permutation, phase convention and the gap-zero reversed square. [SquareLaw 376–505][gauss], [ChainNorms 313–368][reverse], [543–578][reverseadj] carry the Fourier-conjugate datum, scalar shifts and side of the pairing. |
| Injective return and final relative level index | [Liu 32.4(a), 32.5(c–d), 32.7, pp.288–294](https://hexagonmath.org/pdf/2611.01236v1#page=288) | [TriangleLifts 497–540][rallis] gives the Rallis input on the base. [ChainNorms 590–660][base] forms the adjoint return. [TriangleNorms 344–396][nonzero] proves the chain implication, including the hypothesis of a nonzero base. [ChainNorms 683–802][level] counts the terminal relative index and transfers the inner product. |
| Turn grid characters, unchanged path data and one-line reversal | [Liu 31.2 and 32.1 for the common square rule](https://hexagonmath.org/pdf/2611.01236v1#page=285) | [Turns 169–190][turntest], [699–803][turnsquare], [938–996][off] give the match and off-diagonal period. [DiagonalTurns 406–443][line], [551–620][diagonal] add the finite Fourier sum, the line factor and the unit denominator $`c/c_{\rm line}`$. |
| Positivity branch at the trivial twist | [Liu 32.10, p.294](https://hexagonmath.org/pdf/2611.01236v1#page=294) | [NormOfChain 277–336][determinant] divides by the trivial-twist coefficient in the nonzero branch. In the zero branch it uses injectivity and the vanishing Gram norm before choosing a replacement scalar. |

The chapter follows the formal roles of the corners and writes
$`1/\overline\beta=\kappa/c`$ in the triangle convention. This keeps
the conjugate in the denominator regardless of the symbol used for the
commutation coefficient in the printed discussion. The relative level
index is distinct from the two orders in the finite graph sum.

[exchange1]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L995-L1040
[exchange2]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1041-L1103
[block]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L28-L120
[semilocal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L249-L321
[sections]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/MatchingPartners.lean#L599-L638
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L294-L349
[covariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L119-L169
[factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L235-L267
[generation]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L234-L272
[stable]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/StableSpacesStandardData.lean#L143-L159
[adjoint]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L309-L363
[products]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L224-L282
[fubini]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L381-L462
[bounds]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L305-L379
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L476-L538
[square]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L701-L845
[edges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L965-L1038
[residue]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/OneSquare.lean#L540-L615
[law]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/SquareLaw.lean#L55-L84
[graphs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/SquareLaw.lean#L123-L211
[complement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/SquareLaw.lean#L331-L365
[triangle]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L143-L305
[gauss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/SquareLaw.lean#L376-L505
[reverse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L313-L368
[reverseadj]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L543-L578
[rallis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/TriangleLifts.lean#L497-L540
[base]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L590-L660
[nonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/TriangleNorms.lean#L344-L396
[level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/ChainNorms.lean#L683-L802
[turntest]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/Turns.lean#L169-L190
[turnsquare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/Turns.lean#L699-L803
[off]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/Turns.lean#L938-L996
[line]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/DiagonalTurns.lean#L406-L443
[diagonal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/AuxiliaryForms/DiagonalTurns.lean#L551-L620
[determinant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L277-L336
