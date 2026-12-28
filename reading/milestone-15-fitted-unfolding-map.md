# Fitted Petersson unfolding and remaining orbits

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working source-to-consumer map, 1 December 2026, Toronto. The pin is
`72fead102f663d5c7a407964a13dc0cf9d977207`. Ranges are one-based. Liu references
use PDF page numbers. The named estimates in this map will be used with their
stated hypotheses.

## Inputs and measures

| Input | Exact identification | Consumer |
| --- | --- | --- |
| [Target comparison](milestone-15-target-comparison.md), pin `f3027f85` | Same standard integral level and chosen split-prime reduction. Target uses the stated Rallis normalization. | The action in the Petersson identity is the same finite action used to form the projectors. |
| [Real Bessel system](milestone-15-real-bessel-construction.md), pin `dda1e798`, and [map](milestone-15-real-bessel-normalization-map.md), pin `e49e9e5a` | Same full and cut functions, same value space and signed frame, positive normalization, local Gram identity only for the full function. Global real Haar is the product of the probability-normalized Cayley measures. | Kernel, transport, uniform summability, identity block and both orbit estimates. |
| [Phase, level, volume and mass](milestone-15-phase-level-volume-mass.md), historical input `04ca6eee`, linked repair `7dccf614`, and [map](milestone-15-phase-level-volume-mass-map.md), pin `e4b1b075` | Same inverse phase, principal open subgroup, source class intersection, positive unipotent covolume $`\nu`$, and main-to-identity ratio interval. | Two-slot cutoff invariance, finite volume, all-term covariance, and the exponent in the meeting-norm bound. |
| Fitting and admissibility | Same indexing of the grading, real discrete-series type, idempotent kernel, finite frame equal to the lattice basis up to the central source translate, a scalar and an integral matrix reducing to identity. Include the primitive $`5040`$-th root, the size restrictions and the generic character normalization. [Formal fit][fit] · [Liu 25.6–25.7][liu181]. | Type, Haar-preserving real transport, standard principal level $`J`$, and action by any standard-level lift of $`s`$. |

## Unfolding

| Claim | Source and measurable integral or estimate | What uses it |
| --- | --- | --- |
| Frame packing | Box reduction and congruence separation bound the total *cutoff weight* at scaled length $`\le R`$ by $`(b^{6n^2}R^2)^{2nrf}`$, uniformly in $`c,s,y`$. Sum over target classes as well as terms. Frame fibers have weight at most one. [Packing][packing] · [Liu 25.5][liu180]. | Weighted layer bound $`2b^{12n^3rf}`$ with inverse exponent $`r^3f>8nrf`$. [Layer sum][layer]. |
| Uniform majorant and tail | Use $`3r^3f`$ in the decay estimate, split off $`r^3f`$ for the sum, and integrate the $`U`$-invariant majorant with $`\int_U\beta_c(uy)\,du=\nu`$. The cut differs only when at least one scaled length exceeds $`b`$; the other $`2r^3f`$ gives the tail gain. [Majorants][majorant] · [Tail][tail] · [Liu 25.4(b)][liu179]. | Fubini for complex kernels and uniform absolute convergence of the fitted series. For any rational subset and fixed $`c,s`$, the sum over $`c'`$ of raw block errors is $`\le\nu b^{-k^3f}/2`$. |
| Two-cutoff replacement | For stable terms let $`(u,u')`$ act by $`(\gamma,y)\mapsto(u\gamma u'^{-1},uy)`$. The class weights are normalized under that action. Invariance of the kernel and absolute integrability give equality with any measurable partition-of-unity weight. Transport each class by its own rational Bessel element and change both slots. [Formal transport][transport] · [Liu 25.4(b,c)][liu179]. | Vanishing for incompatible phases, identity mass and all-term covariance. |
| Fitted identity | Unfold the series in slot $`(c,i)`$; the translated second series remains a sum. On the finite coset of class $`c`$, its inverse term survives precisely for $`h_c^{-1}\gamma h_{c'}\in K`$ of reduction $`s`$. Integrate over the coset for $`\operatorname{vol}J`$. Haar-preserving real transport and the majorant give the raw matrix. [Series][poincare] · [Petersson proof][petersson] · [Period identification][period] · [Liu 25.6][liu181]. | Equation (2) in [Step 26](b-amplitude-identity-defect.md) uses $`\langle\rho(s)P e_{c',j},P e_{c,i}\rangle=A_{ij}/\nu`$. The operator block is the entrywise conjugate. |
| Full subgroup and all terms | At $`s=1`$, the subgroup gives $`\nu I`$ via the full real Gram, class freeness and phase cancellation. Inversion proves the class permutation. For $`t`$ in the reduced subgroup, translating the whole rational index set and both weights gives $`P_{st}=P_s r_\psi(t)`$. [Full identity][identity] · [Formal operators][exact] · [Liu 26.5][liu188]. | Off-subgroup second moment is the squared operator error. Summing the error on the subgroup repeats the identity defect. |
| From a row tail to a global tail | Square the row sum bound, sum over $`c,s`$, and divide by $`\nu^2`$. Use $`n_X\le {\cal D}_{id}`$, $`\vert \bar G\vert \le b^{23r^2f}`$ and $`\vert \bar G\vert b^{40}\le4b^{2k^3f}`$. [Formal global bound][globaltail] · [Liu 27.13][liu202]. | Full-to-cut cost is $`b^{-20}\sqrt{{\cal D}_{id}}`$ in the root of the normalized moment. |

## Orbits and the two bounds

| Claim | Source and output | What uses it |
| --- | --- | --- |
| Character agreement and scalar exclusion | Stable nonagreeing terms vanish using a stabilizer element with a nontrivial character ratio. When the discriminant vanishes and $`A=\gamma A`$, a norm-one pair from index zero puts $`\gamma`$ in a scalar times the Bessel subgroup. The scalar is integral, unitary and a root of unity. A nonidentity such scalar survives at the specified prime, so one-prime agreement excludes its coset. [Formal scalar lemma][groups] · [Remaining-term equality][remaining] · [Liu 26.4 and 26.6][liu187]. | On a scalar-avoiding set, the off-subgroup block is the remaining-term block for each side. |
| Near terms and orbit size | Use frame boxes in both cut slots. Nonzero cut support has a near representative after class-unipotent moves. For the top cell use the frame-fixing left group and its right class group; for lower cells retain their stabilizer and Schur estimate. The cut bound of each stable rank piece is the sum of $`\nu\,\mathrm{size}`$ over its near representatives over the agreeing block. [Representative data][data] · [Orbit estimates][near] · [Block bound][size] · [Liu 27.12–27.14][liu202]. | Bound each product of cut block norms by products of representative sizes; two factors of $`\nu`$ cancel on normalizing. |
| Pair discriminant and count | $`L_{12}`$ is the common-link lattice in the first definite component with the intersection of both link integrality requirements. Write $`\Delta=\operatorname{disc}L_{12}`$, $`i`$ for link corank and $`l=k-\dim\operatorname{commonLink}`$. Use $`\Delta\ge1`$, $`l\le i+(j-\varrho)_+`$, and the gain estimate $`(\Delta\eta)^2\le g^*g^{*\prime}`$ with $`\eta=(M/2)^{if}`$, times $`z`$ when both links agree, the cell is top and $`z\le\mathrm{mn}(s)`$. The count and size estimates give total $`\le\tau B`$ when $`\tau^{l+6}D/\eta^k\le B`$, $`\tau=b^{kf/4}`$, and $`D`$ bounds both cell scales. [Link ranks][dichotomy] · [Gain][gain] · [Count][count] · [Summation][pair] · [Liu 27.20, 27.23–27.25][liu213]. | Supplies the numerical estimate in each row below. |
| Complement, equal links and zero discriminants | Equal links imply simultaneous vanishing or simultaneous nonvanishing. Here both vanish. $`l=0,\ \eta=1,\ D=\tau^{-16}{\cal D}_{id}`$, hence $`B=\tau^{-10}{\cal D}_{id}`$. [Formal branches][branches] · [Liu 27.26(a)][liu214]. | Included in the complementary pair sum, even for two terms in the zero-discriminant block. |
| Complement, differing links | $`i\ge1,\ l\le i+1,\ \eta=(M/2)^{if},\ D={\cal D}_{main}`$. With $`x=\tau(2/M)^{kf}\le1`$, the budget is $`\le\tau^7x{\cal D}_{main}\le\tau^{-12}{\cal D}_{id}`$. Thus the two complementary cases share a single $`B=\tau^{-10}{\cal D}_{id}`$; their total is $`\le\tau B\le b^{-kf}{\cal D}_{id}`$. [Formal branches][branches] · [Liu 27.26(a)][liu214]. | Separate error in the normalized square. |
| Equal links with both discriminants nonzero | $`i=0,\ l\le1,\ \eta=z,\ D={\cal D}_{main}`$. The budget is $`\tau^7D/z^k`$ and the normalized bound is $`\tau^8D/z^k=(b^{2f}/z)^kD`$. [Formal branches][branches] · [Link moment][moments] · [Liu 27.26(b,c)][liu214]. | Raw link second moment has the additional $`\nu^2`$. In Step 26, $`z=p_i^{2f}\ge(M/b)^f`$ uses both the chosen and conjugate primes. |
| Combine | Separate each nonzero-discriminant link and the zero-discriminant part. Keep exact squares of the nonzero link blocks and bound other products by sizes. A pair and its two classes determine its reduction, so sum each ordered pair once. [Square expansion][moments] · [Step 26 join][square] · [Liu 26.7 and 27.26][liu189]. | The cut remainder is at most the normalized link second moment plus $`b^{-kf}{\cal D}_{id}`$. Then take square roots and apply the full-to-cut bound before squaring again. |

The open-cell link estimate, bad-type projection and full fixer induction are
later packages. A source anchor in this map identifies a named input to this
chapter, including the deeper orbit estimates and lattice counts. The local
checker models the arithmetic and finite block manipulations.

[liu179]: https://hexagonmath.org/pdf/2611.01236v1#page=179
[liu180]: https://hexagonmath.org/pdf/2611.01236v1#page=180
[liu181]: https://hexagonmath.org/pdf/2611.01236v1#page=181
[liu187]: https://hexagonmath.org/pdf/2611.01236v1#page=187
[liu188]: https://hexagonmath.org/pdf/2611.01236v1#page=188
[liu189]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[liu202]: https://hexagonmath.org/pdf/2611.01236v1#page=202
[liu213]: https://hexagonmath.org/pdf/2611.01236v1#page=213
[liu214]: https://hexagonmath.org/pdf/2611.01236v1#page=214
[fit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L69-L89
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/ReducedPoints.lean
[packing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Packing.lean#L286-L514
[layer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L227-L379
[tail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L380-L433
[majorant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L453-L653
[transport]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L654-L890
[identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L891-L925
[poincare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L255-L401
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SeriesPeriod.lean
[petersson]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L588-L801
[exact]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L152-L339
[groups]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L195-L356
[remaining]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L489-L558
[square]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L559-L691
[globaltail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L125-L231
[near]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L385-L708
[size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L746-L782
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Data.lean#L53-L113
[dichotomy]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Gain.lean#L60-L96
[gain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Gain.lean#L826-L837
[count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Count.lean#L110-L211
[pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L153-L309
[branches]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L310-L496
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L498-L797
