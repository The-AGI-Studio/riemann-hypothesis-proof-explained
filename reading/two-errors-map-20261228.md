# Page 38. Where the two errors enter

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working source register, 28 December 2026. All paths for the calculation are under [the shorter proof, revision 72fead10](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). The proof is Levent Alpöge's work with Claude. Our alternative deduction is separate. This is not the original 15.5-million-nonblank-line release. The two estimates on [page 38](school-defect.md) apply to a restricted set above one prime and a weighted sum along the other. There is an additional full-group overlap estimate elsewhere.

Use New/Spanning as the base unless indicated. Set $`I=|H|u`$, $`m=kf`$, $`\tau^4=b^m`$, $`\nu>0`$ the unipotent covolume, H the reduced Bessel subgroup, u the source dimension. In this note m is a local abbreviation unrelated to the lift count. The number k is the rank in the filling data. Fix the active index i, then j the other index. The two indices run through 0 and 1. Fix the same datum throughout.

| Statement | Domain and cost | Source lines | Consumer and failure if weakened |
|---|---|---|---|
| Coefficients of the error | All rows, columns and moves. Absolute squares divide by $`\nu^2`$. | Unfolding/Moments.lean 404–426 | Aggregate. Omitting the division changes both targets. |
| Allowed moves | $`\Omega=\{s:s_j=h_j\text{ for some }h\in H\}`$, $`z=p_j^{2f}`$. | Unfolding/SquareExpansion.lean 235–269, 307–347, 519–547, 599–637 | Substitution of remaining terms and meeting factor. Agreement at the moving prime does not suffice for the weighted proof. |
| Cut amplitude | Stable subset of remaining terms, one block. Its norm costs $`\nu`$ times the sum of term sizes. | RemainingTerms/Size.lean 746–773 and RemainingTerms/Sum.lean 538–583 | Apply the bound to the whole remaining set twice. Keep ordered pairs, including equal terms. |
| Local gain | The square of discriminant times gain is bounded by the product of gauges, for near terms over one agreeing block. | RemainingTerms/Gain.lean 814–846 and Sum.lean 384–445, 470–489 | Equal links can still concern zero discriminants of individual terms. They use the lower cell, not the meeting gain. |
| Weighted count by corank | Sum of inverse kth powers of pair discriminants over all bounded near pairs in one corank is at most $`\tau^{l+2}n_p`$. | RemainingTerms/Count.lean 187–211, LatticesOfCorank.lean 774–814 and Sum.lean 89–150, 248–306 | Use once for the union. Charging it independently to every block or every pair type can overcount. |
| Cut error | For each input class and move, the sum of output block norms is at most $`\nu/(2b^{k^3 f})`$. | Unfolding/AmplitudeSums.lean 606–635 and RemainingTerms/Size.lean 125–214 | Restore the full function by a norm inequality, not addition of squares without a cross term. |
| Requested unweighted theorem | Sum over $`\Omega`$ at most $`I/b^{12}`$. | SquareExpansion.lean 644–694, Moments.lean 446–454 | At 480–507 restrict to H to bound the identity defect. |
| Subgroup actions | Right covariance of $`P_s`$, unitary model on H, left covariance for a unitary action. | Moments.lean 231–260, 298–336, 348–391 | A single bad value need not be bounded by the mean without repetition. |
| Requested weighted theorem | At active prime i and any central idempotent, the squared norm of the weighted sum is at most $`u/b^{12}`$. | Moments.lean 607–664 and Lib/General/Groups/CharacterTheory.lean 816–842 from the source root | Projection contraction and repeated copies. An arbitrary coefficient list need not contract. |
| Use of the weighted result | One prime at a time. The independent model trace needs an additional small coefficient and averaged-character theorem. | Moments.lean 682, 751, 1033–1074, 1107–1159, 1187–1249 and SecondMoment/SpanningTheorem.lean 252–264 | The error proof does not establish the character mean estimate or the all-moves moment. |

The alternative argument works in the restricted region only. It puts every near pair into the same discriminant-weight estimate before summing. The published split by links is still relevant on other regions. [Earlier amplitude reconstruction](b-amplitude-identity-defect.md) and [source near-isometry calculation](b-near-isometry-second-moment.md).

## What remains outside this calculation

The arithmetic premises include summability and construction of the amplitude blocks, the stable-set cancellation and frame classification, the estimates for the infinite-place integrals, the orbit bounds, the local discriminant inequality and the lattice counting theorem. Check these on the very same admissible data. The weighted argument is finite once its action and energy assumptions are supplied. No external reader, Lean verification or priority claim is inferred here.
