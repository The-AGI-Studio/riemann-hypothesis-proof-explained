# Source map for the two-prime bad-type loss

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Source map, 2 December 2026, Toronto. The formal paths below are
under `grh/src` at `72fead102f663d5c7a407964a13dc0cf9d977207`. The
[chapter](milestone-15-two-prime-bad-types.md) gives direct range links and
the calculations. The PDF pages for the trace and finite count are
189–190 and 215–217. [Liu v1][liu]

| Branch | Hypotheses and source | Where the chapter uses it | Failure control |
| --- | --- | --- | --- |
| Allowed polynomials | A label is monic, squarefree, of degree $`r`$, with nonzero constant. Exclude a base-field root of $`u^{q_2}=1`$. `LabelsAndIndexTypes.lean` 120–155 and `BadTypes.lean` 43–97. | Count bad roots and repeated factors separately; their union bounds the missing allowed weight. | Over $`\mathbf F_5`$ with $`r=q_2=2`$, omitting the repeated factor admits 13 instead of 11. |
| Primitive polynomials and tuples | $`r>1`$; Frobenius orbit size $`r`$, group order $`q^r-1`$, and $`9A_{p_i}\log b\le f`$. `BadTypes.lean` 98–197, 221–272; `SpanningTheorem.lean` 221–237. | Subtract the all-nonprimitive product separately at each prime. | Two slots over $`\mathbf F_5`$ give 72 good tuples. Requiring exactly one primitive gives 56. |
| Plancherel weights | Green degree and distinct characters, tensor idempotents and $`1<r<p_i`$. `TauFunctions.lean` 742–782, `BadTypes.lean` 199–219, `SpanningTheorem.lean` 182–250. | Lower bound each label's weight by comparing its squared degree to the group order. | In $`\mathrm{GL}_2(\mathbf F_5)`$ an irreducible label gives $`1/30`$ and a split label gives $`3/40`$. Using an unsquared degree gives $`1/120`$ and $`1/80`$. |
| Diagonal Bessel term | Fix one class and let the other prime reduce to identity. There the definite integral part is free. The normalized operator conjugates the raw block. `Moments.lean` 691–774. | Gives $`D_X\psi_U(s)`$ on $`\bar U`$ and zero off it on this slice. | With phase $`i`$, covolume 3 and two coordinates, the trace is $`2i`$. Using the inverse phase as the operator's value gives $`-2i`$. With a nontrivial definite component on a diagonal block, the trace can survive outside $`\bar U`$ unless its opposite-prime reduction excludes it. |
| Conjugate mean | Lift to the selected and conjugate completions with finite phase $`\psi_f(-\sigma(u)/(M\varpi))`$. Average over $`K`$. Reduction is onto. `Moments.lean` 776–883. | Gives the normalized induced character. Its average can replace the raw phase inside the central weighted trace. | For the sign restricted to a subgroup of order 2 in $`S_3`$, the mean is $`-1/3`$ on each transposition, and the sum of its squared moduli is $`4/3`$. |
| Finite mass | $`J=K_T(M)`$, disjoint cosets of volume $`\operatorname{vol}J`$, $`Q=2`$, $`t=n`$, the filling rank inequality and $`\operatorname{vol}K\ge2^{-n}`$. `Moments.lean` 900–1022, `FiniteShells.lean` 680–730, `FiniteDepth.lean` 58–77. | Cancels $`\operatorname{vol}J\,(\operatorname{vol}K)^2`$ and gives total squared character norm at most 2. | With volumes $`1/8`$ and $`1/2`$ at equality, the integral is $`1/16`$ and the quotient is 2. Keeping the factor $`\operatorname{vol}J`$ in the quotient gives $`1/4`$. |
| Central weighted trace | $`x=x^*=x^2`$, $`x(1)\le b^{-8}/2`$; counting $`\ell^2`$ norm of the character on the slice is at most $`\sqrt2`$. `Moments.lean` 680–689 and 1033–1074. | Cauchy–Schwarz costs $`b^{-4}D_X`$. | In the regular algebra of a cyclic group of order 4, the idempotent for a single character has coefficient $`1/4`$ at the identity. Acting on that one-dimensional character it keeps squared length 1. |
| Off-Bessel remainder | Fit $`P`$, normalize full blocks by $`\nu`$, use unitary left covariance and the Step 26 estimate on $`R_0\iota_i(G_i)`$. `Moments.lean` 446–454, 607–665 and 1107–1159. | Right convolution is an orthogonal projection. The equal norms at the $`\vert R_0\vert `$ subgroup elements cancel that factor, and pairing with identity gives at most $`b^{-6}D_X`$. For $`i=0`$ the meeting is at $`p_1`$; for $`i=1`$ it is at $`p_0`$. | In the finite product control, both $`R_0`$ rows have norm 1. Keeping only the identity component in the other factor drops the second row. |
| Two-prime projection | Both good idempotents act in the same unitary target representation and commute. `Moments.lean` 1187–1249 and `SpanningTheorem.lean` 252–263. | Orthogonal losses sum to at most $`4b^{-4}D_X`$; the full Gram defect then gives the Step 16 lower estimate. | In a four-coordinate model, three coordinates fail at least one test. Adding the two rejected coordinate counts gives four because one fails both. |

Exact consumers used here are [Step 16](b-near-isometry-second-moment.md),
`d4a230a2`, and [Step 26](b-amplitude-identity-defect.md), `509dde84`.
For the actual finite action, see the [target comparison](milestone-15-target-comparison.md),
`f3027f85`. For the ordinary operator convention, the full identity block and
covariance, see [fitted unfolding](milestone-15-fitted-unfolding.md), `e9e4dd02`.
The [linked phase repair](milestone-15-phase-level-volume-mass.md), `7dccf614`,
supplies the derived sign and level data.

The finite mass theorem and the orbit, packing and discriminant estimates
under the Step 26 remainder are named inputs. This map supplies the trace
and projector join. The non-open-fixer estimate and full moment remain due.

[liu]: https://hexagonmath.org/pdf/2611.01236v1
