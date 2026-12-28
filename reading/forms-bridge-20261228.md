# Input A. A direct count and the signed comparison

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working mathematical note, 28 December 2026. Read [the count](school-independent.md), [the common family](school-inequality.md), then [the simultaneous construction and input A](school-datum.md). These are the full calculations behind this shorter statement. They develop a conditional alternative to part of the shorter Alpöge and Claude route. None of the new inequalities is attributed to the original authors as a checked Lean declaration. No assertion of novelty or entitlement follows. The original export is a different object.

## Statement for checking

Let $`P:X\to V`$ be the scaled map between finite-dimensional complex inner product spaces, $`u=\dim X>0`$, and let E be the orthogonal projector of rank D commuting with a unitary action $`U_g`$ of a finite group. Take $`S=\texttt{sourceFormCoords}(\texttt{ramifiedSourceForms})`$ inside X. The coordinate identification need only preserve the image spaces and dimensions. Use the specific P of the estimates for all length calculations in the counting proof. For $`b\ge20`$ assume

```math
\dim S\ge(1-b^{-8})u,\qquad
 \|EP\Pi_J\|_{\rm HS}^2\ge\dim J-5u/b^4\quad(J\subseteq X\text{ a subspace}),\qquad
 D\,\operatorname{avg}_g\|P^*U_gP\|_{\rm HS}^2\le(1+9/b^4)u^2.
```

The concrete source has much larger scale assumptions. Then $`D>0`$ and some k translates $`EU_gP(S)`$ span dimension n with

```math
(1-b^{-2})D\le n\le D,\qquad ku\le(4/3)(1+2\log b)D .
```

This is a conditional linear algebra lemma. In particular it neither derives the overlap bound for the Poincaré maps nor certifies the full analytic construction.

**Proof in brief.** Center $`M=\operatorname{avg}_g U_gPP^*U_g^*`$ at $`uE/D`$. Trace cyclicity identifies $`\operatorname{tr}(EM)`$ with $`\|EP\|^2_{\rm HS}`$ and $`\operatorname{tr}(M^2)`$ with the overlap average by reindexing ordered pairs. Hence the centered squared norm is at most $`19u^2/(Db^4)`$. For an already spanned W in the target with missing fraction r, pairing the centered error with the missing projection costs at most $`u\sqrt{19r}/b^2`$. Pairing M with E costs at most $`u(1+9/(2b^4))`$. Subtract to bound the mean energy inside W. Choose a move no higher than this mean. On its preimage of W under $`EU_gP`$, the all-subspace hypothesis bounds the preimage dimension by that energy plus $`5u/b^4`$. Restrict to S before rank-nullity. The gain is at least

```math
u(r-\sqrt{19r}/b^2-19/(2b^4)-b^{-8})\ge3ur/4\quad(r>b^{-2}).
```

The first gain implies $`z=3u/(4D)\le1`$. Each active step multiplies r by at most $`1-z`$. Stop after at most $`\lceil2\log(b)/z\rceil`$ distinct moves. This proves both conclusions.

**Why the stronger premise matters.** For $`P(x,y)=(x+y,0)`$, E the identity and the two output permutations, total input energy is 2 and overlap squares are 4 and 0. The moment test passes exactly for $`D=u=2`$. The difference direction $`(1,-1)`$ is killed. At $`b=20`$ the missing subspace estimate would require at least $`15999/16000`$ on that unit axis. Total energy alone cannot justify that step.

**Downstream deduction.** Assume all the extra short-basis, size, arithmetic and height hypotheses in the second lesson on one datum. Set $`L=\log b\ge128`$, $`e_0=faL^3,\ F=Le_0`$. Keep the old full source dimension u in the local colength allowance and apply the index lemma before its final relaxation. Thus $`\delta=ku e_0`$ is admissible. With $`H\ge0`$ and total signed remainder R,

```math
D(H-3F)\le n(H-mR+F)+2\delta
 \quad\Rightarrow\quad mR\le(400/399)(449/48)F<10F .
```

This saves slack relative to the stated $`faL^5`$ target. Even the earlier count and $`2s`$ index estimate yield a fourth-power bound with a larger constant, so **the power saving alone is not evidence of a new method**. Indeed $`ks\le5D\log(1+2b^2)`$, $`\log(1+2b^2)\le3L`$ for $`b\ge3`$, and $`D/n\le2`$ give $`mR\le2(4+60)F=128F`$. The comparison at identical scale is 10 versus this coarse 128, not an optimality claim. Both give the same qualitative prime estimate. The separate ceiling step uses monotonicity of the uncentred nonnegative sum, never monotonicity of the remainder.

## Which statements enter?

Paths below are relative to the [fixed source tree](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). The reproducible checks also pin the local files.

| Step | Where to inspect | What is still assumed in the school account |
|---|---|---|
| 1 | New/Spanning/SecondMoment/FewTranslates.lean 151–162, SpanningTheorem.lean 252–364, New/UpperBound/Size/ShortColumns.lean 944–960 | [Gram defect, bad part and actual overlap](b-near-isometry-second-moment.md), [translated moment](milestone-02-translated-moment.md), [separation](school-separation.md), field and representation actions. The proof above keeps the stronger estimates before the relaxation at 347–355. |
| 2 | ShortColumns.lean 944–1010, New/Reduction/ShortAndEnough.lean 106–154, 217–286, 386–389 | [Integral generators](short-source-normalization.md), [seesaw](scaled-seesaw-identity.md), [chain size](theorem-a-squared-norm.md). The polynomial difference proof avoids simultaneous eigenspaces. |
| 3 | ShortAndEnough.lean 39–83, 304–379, New/Reduction/Lattices/TwistedLattice.lean 269–342 | [Local modules](a-local-integrality-index.md) and [finite transfer](finite-poincare-transfer.md). Line 349 uses full u. Stop before the inequality at 353 replacing u by twice the restricted dimension. |
| 4 | TwistedLattice.lean 444–508, Heights.lean 41–53 and 191–230 in that folder, Lib/General/NumberTheory/PadicLimitsValuation.lean 46–64, New/Determinant/Twist/LongForms.lean 208–248 | [One regular family](c-regular-family-height.md), [auxiliary generators and inverse chain height](milestone-02-long-forms.md), lattice integrality, field norms and extension of embeddings. A different regular family per estimate will not suffice. |
| 5 | New/Reduction/PrimeSums.lean 295, MainInequality.lean 87–156 | The sign of H uses the actual jet estimate. Compare [the source calculation](milestone-02-abc-comparison.md). |
| 6 | New/Reduction/Data/AdmissibleData.lean 76–177, Existence.lean 59–273, 734–923, Lib/Analytic/Primes.lean 389–391 | [Field, sparse places, prime windows and levels](milestone-02-field-places-levels.md). Distinguish the window theorem with varying modulus from the fixed-modulus prime number theorem. |
| 7 | New/Reduction/PrimeSums.lean 161–181, OneSidedBound.lean 33–235 | [Exact constant and two tail estimates](input-a-centring-20261228.md), arithmetic identification of the place sums, fixed-modulus prime theorem and its analytic prerequisites. |
| 8 | [Reader prerequisites](school-dependencies.md) and the sections below | Every deeper result still needs a proof in this register, followed by a real reader's test. |

## Checking the data record without swapping witnesses

Use the notation of [lesson 6](school-datum.md). Fix the prime d and tolerance before sending the integer x to infinity. These checks exhaust the fields of the data record, conditional on the stated field and prime lemmas. Consequences of the record such as the analytic estimates are separate proofs.

* **Integer scales and real logs.** The three integers are positive. Taking natural logs and exponentiating returns the identical integers. For fixed parameter constant C, $`\log L\ge\eta\log x\ge10^{12}C`$ eventually. The lesson checks $`L^{100}\le x`$, $`x^{10^6}\le x_1`$ and $`x_1^{10^6}\le b`$. The last scale check is $`(\log x_1)^6\le W^6<L`$. Take increasing logs in each case.
* **Ranks and tower.** Both exponents are positive for large x. Taking logs in $`m<2\sqrt x`$ gives $`s_0<22+11\log x/\log 2\le22+22\log x\le32\log x`$ eventually. The lower estimate $`\log 2\ge1/2`$ follows by bounding $`1/t`$ below by $`1/2`$ on the interval from 1 to 2. The other three rank comparisons and $`q_1x_1\mid b`$ follow directly from the least choices.
* **Places and weights.** The field identification takes the actual labels into the actual infinite places. Their common set works for the entire range through $`(r+1-m)5r`$, including repetitions and independent signs. The lesson gives $`A\le BL`$ and integral weights. Labels over 1 are disjoint from the chosen labels over minus one.
* **Level primes.** Apply the window theorem with fixed base $`q_0d`$, exponent $`2(s_0+6)>1`$ and fixed window parameter $`p+7`$. Distinct windows and the ideal-class argument give the two distinct primes, congruences, intervals and single integral norm witness. Use their exact product, the actual mean log weight and the same E in the start of the final window. Its width W is at most $`\sqrt L`$. The last prime and the two-square witness meet the remaining conditions.

## Two further prerequisite lessons

**Where the determinant rules come from.** In a square table choose one entry in every row, never using a column twice. Multiply the choices. Give the product a minus sign if the column list has an odd number of reversed pairs, plus otherwise. Add the signed terms. This is the determinant. Each term uses each column once, so expanding a sum in one column works term by term. Exchanging two columns reverses the sign because it reverses the pair and changes all intervening contributions by an even number. Equal columns therefore give zero. A diagonal or triangular table contributes only the diagonal product since a nonzero choice is forced from one end. To see the product rule, expand every column of AB as a combination of columns of A. Repeated columns give zero. Each remaining choice uses all columns of A once. Moving them back to order by adjacent swaps gives the sign of that permutation times the determinant of A. The coefficients from B with these signs sum to the determinant of B. This proves the identity used in the volume and correction arguments.

**Why a uniform bound can force algebraicity.** An algebraic number satisfies a nonzero polynomial equation with rational coefficients. Suppose instead the multiplier were transcendental. In the completed algebraic closure of the 2-adic numbers take a transcendental element and multiply by a sufficiently large inverse power of 2. The result stays transcendental, because multiplying back by a nonzero rational would otherwise give a polynomial equation for the original. Its local size doubles each time. A field isomorphism carrying the proposed transcendental multiplier to this larger element would contradict the uniform bound. This reduces the missing proof to the existence of a transcendental element there and the extension theorem matching transcendental elements across the two algebraically closed fields of equal cardinality. These are genuine prerequisites. The source location is the valuation file in step 4.

## What would count as completion?

Reconstruct each input for these exact objects, including its scale, side conditions and constants. Work first on the near-isometry and overlap estimates that supply the count. Check any proposed simplification separately against the cited source and a counterexample to a tempting weakening. A full kernel replay of the original release cannot validate these human changes to the shorter route. Neither this note nor a set of finite examples verifies every imported theorem.
