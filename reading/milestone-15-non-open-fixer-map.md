# Source map for the non-open-fixer estimate

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Source map, 2 December 2026, Toronto. The chapter
[The non-open-fixer estimate](milestone-15-non-open-fixer.md) is pinned at
`21d46fd25388112c2ae41de47a5355de25abbc80246c5f7f96524a89be429446`.
Liu's finite argument is on PDF pages 156–157 and its fixer application is
on page 191. [Finite estimate][liu-finite] · [Fixer application][liu-fixer]

| Step | Hypotheses and source | Calculation and control |
| --- | --- | --- |
| Weight and Gram | $`P`$ is the normalized full map of [Step 16][step16]. The action $`\rho`$ is unitary. [Operator Gram][gram] · [Amplitude identity][moments] | $`V_a=\rho(a)PP^*\rho(a)^*`$ gives $`\beta(a^{-1}c)=\langle V_a,V_c\rangle`$, with $`\beta\ge0`$. Restriction gives the same weight on the subgroup. |
| Fourier pairing | On the ambient $`q^r`$ points use counting measure and a nontrivial additive character. The two stabilizer sums are each $`\le Y`$. [Character argument][character] | Delta vectors and $`q^{-r/2}`$-normalized characters both have norm one. Cauchy–Schwarz gives $`q^{r/2}Y`$. The inverse transpose keeps the phase indexed by $`a^{-1}c`$. |
| Rank defect | $`A_0,A_1`$ have $`r`$ rows and $`\ell`$ columns. Use the stabilizer premise on each nonzero coordinate tuple in each action. [Rank-defect bound][defect] | Count the left kernel of $`A_1^{\mathsf T}\pi(s)A_0`$ with average $`q^{-\ell}`$. The two disjoint axis terms are $`T`$ and $`(1-q^{-\ell})T`$. The $`(q^\ell-1)^2`$ off-axis terms cost at most $`q^{\ell+r/2}Y`$. The $`\mathrm{GL}_2(\mathbf F_2)`$ example gives 8 with the average, 16 without it. |
| Minor and two stabilizers | At the unused pair, $`e`$ comprises the initial $`\ell`$ frame columns, $`J`$ is the split Gram matrix, and $`A_0=e,\ A_1=Je`$. [Frame][frame] · [Fixers][fixer] · [Minor application][minor] | The direct vector is $`ev`$ at $`w`$. The dual form $`Jey`$ is fixed precisely when $`ey`$ is fixed by $`J^{-1}\pi(s)^{-\mathsf T}J`$ at $`\bar w`$. Nonzero coordinates and injectivity are required on both sides. The control changes stabilizer cardinality from 1 to 2 when the dual action is replaced. |
| Exponent and union | $`n=\varrho+1,\ r=k+2n-1,\ k\ge2000n,\ n\le b,\ b^{10}\le q\le b^{11}`$. [Sizes][sizes] · [Open definition][open] · [Weighted union][union] | $`11(2\ell+r)\le12k`$ gives $`q^{\ell+r/2}Y\le T`$. Each defective minor costs at most $`3b^{-10}T`$. A non-open element must fail the test at this fixed place. Orders $`0,\ldots,n-1`$ give a union bound $`3nb^{-10}T\le b^{-4}T`$. The empty determinant is 1. The one-place control gives mass 4 against a union upper bound of 8. |
| Step 16 consumer | At a maximizing choice with an unused pair, intersect the fixer with each one-vector stabilizer. The enlarged choice has exactly one additional place. [Insertion equality][insert] · [Weighted maximum][consumer] | Divide by the additional $`b^{6k}`$ to obtain $`Y=b^{-6k}T`$ uniformly for the two actions. The $`b^{-4}T`$ share is used in the nonterminal branch beside the full open-fixer bound. |

Exact earlier inputs are [Step 16][step16] at
`22bd3e734285e82cbfd9e5b48677be919ada9ff73ae7e49e06ed695d142c4e70`,
the [open-cell chapter][open-chapter] at
`831734d3707af0e0ad178995f3d893736ca05b9e4fdbccf90f033d767cb14762`,
and the [local arithmetic checker][checker] at
`ea6654e160d5b13780b433295d4306d51fc7f5472908dd2ba4a3abe68413bc60`.
The map records the dependencies for the conditional share.

[liu-finite]: https://hexagonmath.org/pdf/2611.01236v1#page=156
[liu-fixer]: https://hexagonmath.org/pdf/2611.01236v1#page=191
[step16]: b-near-isometry-second-moment.md
[open-chapter]: milestone-15-open-cell-link.md
[checker]: ../calculations/reading/check_milestone_15_non_open_fixer.py
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L267-L277
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L567-L580
[character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/PositiveType.lean#L39-L136
[defect]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/PositiveType.lean#L138-L209
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Groups/BesselGroups.lean#L239-L258
[fixer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L129-L181
[minor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L330-L389
[sizes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L82-L136
[open]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L269-L276
[union]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L308-L426
[insert]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L237-L267
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L484-L513
