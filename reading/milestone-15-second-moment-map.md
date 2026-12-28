# Source map for the full moment and dimension

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Source map, 2 December 2026, Toronto. The
[chapter](milestone-15-second-moment.md) derives Step 16 (1)–(5) on the
same fitted spaces. The [assembly inventory](route.md)
binds each component and map to its full SHA-256.

| Use | Source to consumer | Check |
| --- | --- | --- |
| Fit and source coordinates | [Step 16], [Step 26], [fitted unfolding], [Bessel construction] and [phase, level and mass] use one fitted source, real type, common unipotent covolume and standard principal level. [Formal fit] | Source dimension is class count times Bessel-coordinate dimension. The subgroup called $`J`$ in the unfolding is the standard principal kernel called $`K`$ in the target chapter. The fitted lattice stabilizer before reduction is a larger subgroup. |
| Finite action and $`e_0`$ | [Formal fit] identifies the prime-indexed residue representation with the standard principal representation by uncurrying the same chosen-place family. It also matches the tensor of the two good tuple sums with the level projector. | Group cardinality, individual actions, label root exclusion order $`q_2`$ and presence of a primitive label at each prime all agree. Finite sums count each chosen-place family once. |
| Full normalization | [Fitted unfolding], Sections 1–3, and [Formal fit]. The Bessel and class cutoff data, absolute summability, and partition-of-unity transport are used for the fitted Petersson identity. | Both class cutoffs belong to the full amplitude. The separate length cut changes the Bessel function. The pairing supplies one $`\operatorname{vol}J`$ and scaling removes it. Raw full squares carry $`\nu^2`$; conjugation has no effect on the squares and matters for the character trace. |
| Step 16 (1) | [Fitted unfolding], Section 7, [Step 26], and [Liu 26.7]. Real covariance, freeness, the cutoff comparison, the common-link gain, the near-orbit and lattice counts, and the complementary pair estimate are named inputs to this join. | Meeting at $`p_i`$ uses both halves: $`p_i^{2f}`$. Pay the complement in the square and full-to-cut in the root. Restrict to $`\bar R_0`$ and divide its repeated squares by its order. |
| Step 16 (2) | [Two-prime loss], [Liu 26.7] and [Formal projector join]. Use Green's finite label count and character degree weighting, finite group character mass (Liu 29.20 at $`Q=2`$), full subgroup covariance, and the preceding slice estimate. | $`x_i(1)\le b^{-8}/2`$ is a coefficient bound. The Bessel trace and complementary trace use different estimates. The slice for the complementary trace agrees at $`p_{1-i}`$. Combine squared losses by orthogonality. |
| Step 16 (3), terminal part | [Terminal fixer], [Liu 26.9] and [Terminal and open bounds]. Use the full scalar classification and count, normalized link bound for meeting norm at least $`p_0^f`$, complementary pairs and cutoff. | One selected side per conjugate pair is enough. Apply the pointwise cap from (1) before counting. The complement excludes the scalar family and the Bessel support. Spend at most one quarter on scalars and one half on the rest. |
| Step 16 (3), open part | [Open-cell link], [Liu 26.9] and [Terminal and open bounds]. The main terms use open-cell classification, the Siegel class density and local real/finite band-limit estimates under the large-lattice and filling hypotheses. The off-link and archimedean tail estimates still enter. | From raw link factor $`\nu^2(1+b^{-4})`$ go through the normalized root comparison to the full open bound $`1+4b^{-4}`$ on the same $`C_t`$. |
| Step 16 (3), non-open part | [Non-open fixer], [Liu 26.9] and [Non-open and maximum]. The Gram kernel restricts to the fixer. The bounds for both stabilizers at one unused pair come from the same maximizing choice. | The character space is $`r`$-dimensional, the defect average is over the minor size, and the union uses orders $`0,\ldots,n-1`$. One-place openness gives failure at the fixed unused place. |
| Step 16 (3), full sum | [Non-open and maximum] uses the same full singleton weight and a finite weighted maximum. | The terminal case spends the $`h^{-f}`$ factor. Otherwise spend $`h^{-t}`$ on the open part and at most $`b^{-4}\mu`$ on the rest, then compare with the empty choice. |
| Step 16 (3), dimension | [Target comparison] applies [Liu B.29] at the common principal level. Green's radical vanishing supplies a cuspidal split test for each tuple. The trace comparison, including its auxiliary line cut and orbital formula, enters as a named premise. The free definite mass computation and compact Weyl/formal-degree match are given in [Formal dimension]. | Compare good forms at $`J`$. Bound them by all principal-level forms on $`W_m`$. Multiply the maximal-level genus mass by the index $`\#\Gamma`$, and multiply by the same fitted $`D=\prod_v D_v`$ in the moment denominator. |
| Step 16 (4)–(5) | [Step 16], [Liu 22.6] and [Formal projector join]. Use the real part of the Hilbert–Schmidt pairing against the orthogonal projector $`Q_U`$ and the exact bad/good splitting. | The two outputs take the same $`P`$. For (5), the moment still sums the unprojected $`P_s`$, while $`d_T`$ is the dimension after projection. Cancel positive degree and mass once. |

The Bessel construction retains the unitary representation, period, decay,
derivative and sieve inputs from its own map. Phase, level and mass retain
the normalized Siegel and frame means and the two ratio bounds. The
remaining-orbit and open-cell inputs above are used at the hypotheses
specified in their component maps. This join establishes their interfaces
and the resulting inequalities. Its controls are finite calculations.

| Control | Clean case | Weakened case rejected |
| --- | --- | --- |
| Full block | $`\operatorname{vol}J=5,\nu=3`$ and $`A=6+9i`$ give operator entry $`2-3i`$ and square $`13`$. | Raw cut-link square $`18`$, normalized cut-link square $`2`$, or omitted $`\operatorname{vol}J`$ cancellation. |
| Defect | Three unitary repetitions of a squared defect of $`1/16`$ give $`3/16`$. Divide by three. | Treating $`3/16`$ as the identity defect. |
| Bad types | Two commuting coordinate projections discard squared masses $`2`$ and $`2`$ with one common lost coordinate. The orthogonal split of the product discards $`3`$. | Treating the sum of losses $`4`$ as equality. |
| Terminal | With two residue pairs of size $`11`$, fixing one side at each supplies $`121`$. With budgets $`C_f/4,C_f/8,C_f/8`$, the square-root inequality pays $`3C_f/4`$. | Counting only the chosen side when the second pair selects its conjugate. |
| Open | With $`x=1/10,\nu=3,C_t=10`$ the cut-link bound is $`99`$ raw and $`11`$ normalized. A positive tail fits under the full bound $`14`$. | Calling $`11`$ the full upper bound. |
| Non-open | For $`\pi=\operatorname{diag}(1,2)`$ and swap matrix $`J_w`$ over $`\mathbf F_5`$, the conjugate vector $`e_2`$ is fixed by $`J_w^{-1}\pi^{-T}J_w`$. | Applying $`\pi`$ directly to $`e_2`$ gives $`2e_2`$. |
| Unused pair and empty comparison | At $`x=1/10,h=4,C=8,t=1`$, the permitted open-plus-non-open recurrence gives $`\mu\le(1+4x)C_t/(1-x)=28/9`$. The weighted value is $`112/9`$. | Omitting the weight would miss an empty candidate of mass $`12`$. |
| Dimension and cancellation | In the four-element group example, $`D_X=d_T=2,D\operatorname{mass}_r=1/2`$ and moment $`8`$ give $`16`$ on both sides. | Dropping mass in the dimension bound gives $`32`$. |

[Step 16]: b-near-isometry-second-moment.md
[Step 26]: b-amplitude-identity-defect.md
[Bessel construction]: milestone-15-real-bessel-construction.md
[phase, level and mass]: milestone-15-phase-level-volume-mass.md
[fitted unfolding]: milestone-15-fitted-unfolding.md
[Two-prime loss]: milestone-15-two-prime-bad-types.md
[Open-cell link]: milestone-15-open-cell-link.md
[Non-open fixer]: milestone-15-non-open-fixer.md
[Terminal fixer]: milestone-15-terminal-fixer.md
[Target comparison]: milestone-15-target-comparison.md
[Liu 22.6]: https://hexagonmath.org/pdf/2611.01236v1#page=157
[Liu 26.7]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[Liu 26.9]: https://hexagonmath.org/pdf/2611.01236v1#page=190
[Liu B.29]: https://hexagonmath.org/pdf/2611.01236v1#page=471
[Formal fit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L123-L215
[Formal dimension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L61-L112
[Formal projector join]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L218-L305
[Terminal and open bounds]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L202-L306
[Non-open and maximum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L308-L513
