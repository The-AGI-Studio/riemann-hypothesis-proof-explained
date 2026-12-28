# Source map for the all-places fixer bound

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Source map, 2 December 2026, Toronto.
[The all-places fixer bound](milestone-15-terminal-fixer.md) derives Liu 26.9(b)
and checks its interfaces to the weighted maximum. The prose sources are PDF
pages 188–191 and 214–215. Formal links are at the pinned commit.
[Liu 26.6–26.9][liu-fixer] · [Liu 27.26][liu-links]

| Obligation | Hypotheses and source | Output or check |
| --- | --- | --- |
| Full normalized weight | Unitary $`\rho`$, scaled $`P`$, positive $`\nu`$, and the block formula in [Step 16][step16]. [Blocks][blocks] | $`\beta(s)=\Vert P^*\rho(s)P\Vert ^2_{\rm HS}`$ is the full one-point second moment, with raw squares divided by $`\nu^2`$. |
| Pointwise bound | Positive type from $`V_a=\rho(a)PP^*\rho(a)^*`$. [Step 26][step26] supplies the Gram defect on the one-prime agreement route. [Pointwise][pointwise] | $`\beta(s)\le\beta(1)\le2D_X`$ before the terminal scalar count. |
| Meeting norm | One nonzero frame vector at either side of every chosen pair over $`p_0`$. Chosen component or inverse adjoint according to the side. [Definition][meet] · [Injection][meet-injection] | $`w\mapsto(0,w,\epsilon_w)`$ yields $`f`$ distinct meetings and $`z=p_0^f>0`$. Dropping conjugate-side selections loses a factor in the two-pair control. |
| Scalar predicate and support | One integral finite scalar and one $`t\in\bar R_0`$ at all chosen components at both primes. The identity scalar includes $`\bar R_0`$. [Predicate][scalar] · [Support][support] | Partition the terminal fixer. The off-scalar domain excludes the Bessel support and the nonidentity norm-one scalar exceptions, two conditions used separately. [Expansion domain][domain] |
| Scalar count | Chosen residue-field sizes $`p_i`$, with $`f`$ factors at each prime, and the pointwise bound. [Count][count] | At most $`M^f\vert \bar R_0\vert `$ elements and $`2M^fD_{\rm id}`$ mass. $`8M^fD_{\rm id}\le C_f`$ gives $`C_f/4`$. The formal proof spends at most $`C_f/2`$ here. [Budget][link-budget] |
| Off-scalar cut link | Meeting condition on every member of the off-scalar domain. Equal links with both discriminants nonzero. [Raw link bound][links] | Raw squared bound $`L\nu^2`$, $`L=(b^{2f}/p_0^f)^kD_{\rm main}\le C_f/8`$. The worked normalization divides a raw 18 by $`3^2`$. |
| Off-scalar full correction | Complementary pairs enter the cut square, while full-to-cut enters the root. Positive $`\nu`$ and the off-scalar domain are required. [Expansion][expansion] | The two errors combine to at most $`b^{-15}\sqrt{D_{\rm id}}`$. Its square $`E=b^{-30}D_{\rm id}`$ is $`\le C_f/8`$. Then $`2(L+E)\le C_f/2`$. |
| Terminal sum and Step 16 | Nonnegative full weight in both disjoint domains. [Terminal sum][terminal] · [Weighted maximum][consumer] | Terminal bound $`C_f`$. A selected unused pair in the other branch gives the stabilizer cap on both sides and uses the full normalized open bound. The empty choice compares the full-group moment to the maximum. |

Exact local inputs are [Step 16][step16] at `22bd3e734285e82cbfd9e5b48677be919ada9ff73ae7e49e06ed695d142c4e70`,
[Step 26][step26] at `033d36c79df0e44cedb2ba16d93f54a62d9cb1dc2ee91c31891ca475297c035f`,
[fitted unfolding][fitted] at `e9e4dd02f2ef103d0013ad8fef19441fd1235bac0a6696279724b878608397f9`,
[full open-fixer input][open] at `831734d3707af0e0ad178995f3d893736ca05b9e4fdbccf90f033d767cb14762`
and the [non-open share][non-open] at `21d46fd25388112c2ae41de47a5355de25abbc80246c5f7f96524a89be429446`.
The analytic orbit and pair
estimates enter through fitted unfolding and Step 26. The integrated
target-dimension and moment comparison is a later manuscript join.

[liu-fixer]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[liu-links]: https://hexagonmath.org/pdf/2611.01236v1#page=214
[step16]: b-near-isometry-second-moment.md
[step26]: b-amplitude-identity-defect.md
[fitted]: milestone-15-fitted-unfolding.md
[open]: milestone-15-open-cell-link.md#6-the-full-open-fixer-input-to-step-16
[non-open]: milestone-15-non-open-fixer.md
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L92-L142
[pointwise]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L524-L580
[meet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L135-L229
[meet-injection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L129-L143
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L278-L282
[support]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L65-L83
[domain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L327-L344
[count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L85-L108
[links]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L759-L826
[expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L549-L592
[link-budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L162-L194
[terminal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L196-L257
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L430-L513
