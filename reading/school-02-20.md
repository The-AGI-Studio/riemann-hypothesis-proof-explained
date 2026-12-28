# How the three estimates are built

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · Steps 02–20 · [Next, the volume comparison](school-21-22.md)

## Three questions about the same family

This chapter explains the middle of the sixth edition proof route. It starts after the
prime counting problem has been set up and stops before the final comparison of Theorems A, B
and C. It also explains Components 26 through 29 where they enter that route.

The route is conditional in places. Some links are derived in the working manuscript. Some are
read from Vincent Liu's paper or from the pinned Lean source. An AI review from named inputs is
not the same as a human mathematical review. No human mathematician has reviewed this school
level chapter. Nothing here independently proves the Riemann Hypothesis.

The public guide gives the surrounding story in [ten parts](../ten-part-guide.md).
The earlier [contents ledger](route.md) gives the current status of every step.
The public [gap inventory](../GAPS.md) lists
the important results that the explanation still uses by citation.

Four words occur repeatedly.

- A **space** is a collection of objects that can be added and multiplied by ordinary numbers.
- A **direction** is one independent way to move in a space. A line has one direction. A flat
  sheet has two.
- A **lattice** is a grid made from whole-number combinations of chosen directions.
- A **lift** is a rule that carries an object from one space to another while respecting sums
  and multiplication by numbers.

The overall middle chain is this:

1. Choose one very large collection of compatible numerical data.
2. Use local divisibility to build many short integral forms. This is Theorem A.
3. Translate those forms so that they cover almost all target directions. This is Theorem B.
4. Use theta identities and determinant ratios to prevent their common volume from being too
   small. This is Theorem C.
5. Step 22, outside this chapter, compares the three conclusions.

Each section below says what the step needs, what it supplies, and what remains imported at that
point.

## Step 02 Choose one compatible field and all scales

The choice of a prime can depend on a cutoff, which in turn depends on a field.
A later choice could break an earlier inequality. Step 02 specifies the order in which to
make the choices so that the requirements can hold together.

A simple model is choosing a whole number larger than several thresholds. If one task needs
`n > 20`, another needs `n > 3m`, and a third needs `n` divisible by 5, choose `m` first and then
take a large enough multiple of 5. For `m = 7`, the number 25 works because `25 > 20`,
`25 > 21`, and 5 divides 25. The real construction has many more dependencies, so the order of
choice matters.

The step chooses a number field and places of that field. A finite place measures divisibility
by a prime. An infinite place measures ordinary real or complex size. It then chooses two large
prime levels, cutoffs, weight parameters, twist moduli, and enough splitting primes to support
all later constructions. The estimates for the different and the class number keep arithmetic
complexity within the later error budgets. The endpoint of the modulus interval is checked
strictly because equality at the wrong endpoint would not meet the next theorem's hypothesis.

**Needs.** Existence theorems for suitable fields and primes, the stated analytic estimates, and
the complete inventory of later numerical consumers.

**Supplies.** One admissible datum used by all later steps. The same choices must flow through
Theorems A, B, and C. They cannot be silently replaced by separately convenient choices.

**Still imported here.** The field and prime existence results and many analytic size estimates
are named inputs. The consuming proofs still need exact-text integration and human review.

Primary earlier source: [Choosing the field, places and levels](milestone-02-field-places-levels.md).
The numerical subchapters are indexed in [the contents ledger](route.md).
Public orientation: [How the prime count enters the construction](../chapters/03-building-the-construction.md).

## Step 03 Round the weight without breaking its bounds

Later objects require an integer weight, while an analytic formula first produces a real target.
Rounding is safe only if the rounded value stays inside every promised interval.

For example, suppose a real target is `12.3` and the construction requires an even integer at
least as large. The next even integer is 14. The rounding cost is `14 - 12.3 = 1.7`, which is
less than 2. A proof may absorb this fixed cost when its allowance is larger than 2. It may not
pretend that the cost is zero.

The actual rule is **strictly above** the target, even when the target is already
a multiple. For example, the next allowed even number strictly above 14 is 16.
Just rounding up to an even number would have left 14 unchanged.

Let $`W\ge1`$, let $`n`$ be a nonnegative integer with $`n+1\le W`$, and take
a positive integer $`q\le W^n`$. Here $`q`$ is the divisor used for this
rounding, called $`q_1`$ in the construction. Set $`x_1=\lfloor e^W\rfloor`$,
spacing $`A=q x_1`$ and target $`Z=e^{W^6}`$. Choose

```math
b=A\big(\lfloor Z/A\rfloor+1\big).
```

Why exactly that number? The whole part of $`Z/A`$ counts the full spacings that
fit up to and including $`Z`$. One more takes us strictly beyond. The previous
multiple is at most $`Z`$. Thus $`Z<b\le Z+A`$.

We need to show that even the largest allowed overshoot is harmless. Because
$`x_1\le e^W`$ and $`q\le W^n`$, we have

```math
\log A\le n\log W+W\le(n+1)W\le W^2\le W^6.
```

Here $`\log W\le W`$ follows from $`e^t\ge1+t`$ at $`t=\log W`$.
Taking exponentials gives $`A\le Z`$, so $`Z<b\le2Z`$. Taking logarithms gives
$`W^6<\log b\le W^6+\log2\le W^6+1`$. Since $`W^6\ge1`$,
$`W^6+1\le2W^6`$. Taking logarithms again gives
$`6\log W<\log(\log b)\le6\log W+1`$. The strict lower inequalities imply
the weak lower bounds requested. This calculation concerns the spacing of
the weight $`b`$, separate from rounding a prime-counting cutoff.

**Needs.** The unrounded scale and enough slack in the inequalities.

**Supplies.** A legal integer weight with the same asymptotic bounds needed by the construction.

**Still imported here.** The existence of the unrounded admissible parameters is inherited from
Step 02.

Primary source: [Rounding the upper cutoff](HUMAN-PROOF-PILOT-ROUNDING-THE-UPPER-CUTOFF-20261130.md).
Pinned formal use: [Data Existence lines 711 to 725](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L711-L725).

## Step 04 Build the lower chain and control its derivatives

The proof constructs a chain of lifts. At each stage it
must know that derivatives of theta expressions remain controlled and that enough divisibility
survives after changing coordinates.

Think first about an ordinary polynomial. If `P(x) = x^3 + 2x`, then
`P'(x) = 3x^2 + 2`. Differentiation changes coefficients and degrees in a predictable way. With
many variables, a derivative is labeled by how many times each variable is used. The proof's
jets package all derivatives up to selected orders. Determinants made from these jets test
whether the resulting directions stay independent.

The actual argument is much richer than polynomial differentiation. It passes through theta
products, changes of direction, Schur bases, factorial bounds, and local valuation rings. Its
central bookkeeping principle is that every lost or erased direction must be charged to a
specific positive amount. Component 28 below explains that charge.

**Needs.** Local theta factorization, integral standard data, the coupling identity, controlled
changes of direction, and local arithmetic inputs.

**Supplies.** A lower chain with a pointwise local gauge bound. A gauge tells how much one must
multiply or divide to place the object in the required integral lattice.

**Still imported here.** Several local theta, period, and arithmetic theorems are named inputs.
The current assembly also records open readings for the empty-twist coefficient budget and the
short-source normalization.

Primary source: [From local theta derivatives to the gauge of one lift](local-derivative-assembly.md).
Public detailed route: [Theorem A gives short forms](../chapters/04-short-forms.md).

## Component 28 Charge one marked lift to erased boxes

Component 28 belongs inside Step 04. Its job is to turn a derivative calculation into a clean
divisibility payment.

Picture a grid of boxes labeled by derivative directions. Some pairs of directions are erased
when a marked lift is formed. The proof assigns a nonnegative charge to the remaining data. It
must show that the total charge is at least the cost of every erased pair. It first reduces
substituted powers to the permitted degree range. Only then may it apply the direction and
charge tests.

A toy example shows the logic. Suppose erasing three boxes costs `2 + 1 + 3 = 6`. If the retained
directions supply charges `4` and `3`, their total is 7 and covers the cost. This only illustrates
the inequality. It does not prove that the real boxes have those charges. The actual component
proves its count from its stated normal form and determinant inputs.

The divisibility becomes a valuation statement. If an integer has 3-adic valuation at least 4,
then it is divisible by `3^4 = 81`. A lower bound of 4 therefore permits division by 81 without
leaving the 3-integral lattice.

**Needs.** The theta-product normal form, determinant transfer, the box range, the kernel
quantifiers, and earlier derivative rows.

**Supplies.** The one-step jet divisibility used to pay for a marked lift.

**Still imported here.** The normal form and several local interfaces are assumptions at their
point of use. Revision 6 is the current text. Earlier review comments on revisions 4 and 5 do not
automatically certify revision 6, though revision 6 has a scoped independent AI pass.

Primary source: [One-step jet divisibility at a non-split prime](a-jet-divisibility.md).

## Step 05 Relate the lower chain to the upper composite

The proof now has two descriptions of related quantities. One comes from the lower chain. The
other comes from a larger composite lift. A seesaw identity states that the same paired integral
can be computed from either side after the prescribed scaling.

The school-level analogy is double counting. If a class has 4 rows of 6 desks, counting by rows
gives `4 x 6 = 24`. Counting by columns gives `6 x 4 = 24`. A seesaw identity is much deeper, but
its logical role is similar. It proves that two organized calculations measure the same object.

The scaling cannot be guessed. The proof checks the two-edge identity, the support condition,
and a Fourier input before moving from one side to the other.

**Needs.** The lower chain, the composite lift, compatible measures, the two-edge identity, and
the support and Fourier statements.

**Supplies.** A precise bridge that lets divisibility and size information from one chain control
the other.

**Still imported here.** The stated support and Fourier inputs, plus the underlying analytic
identity.

Primary source: [Scaled seesaw identity](scaled-seesaw-identity.md).
Original cited theorem: [Liu Theorem 18.15](https://hexagonmath.org/pdf/2611.01236v1#page=121).

## Step 06 Express a marked Hecke action as an edge sum

A linear operator can be represented by a matrix once bases are chosen. Step 06 writes the
marked Hecke operator as a sum of matrices attached to edges in a finite geometric model.

For an elementary example, let two moves act on a two-coordinate vector by
`M1 = [[1,1],[0,1]]` and `M2 = [[1,0],[1,1]]`. Their summed action is
`M1 + M2 = [[2,1],[1,2]]`. Writing the operator as an explicit sum makes its divisibility visible
entry by entry. The real edge matrices are structured by cosets and residue classes rather than
chosen freely.

**Needs.** Free representatives and the geometric parametrization of the edges.

**Supplies.** An explicit matrix sum to which the elementary-divisor theorem can be applied.

**Still imported here.** The representatives and edge parametrization are stated inputs.

Primary source: [The marked Hecke operator and its elementary divisors](hecke-edge-elementary-divisors.md).

## Step 07 Bound the elementary divisors

Elementary divisors describe how a whole-number matrix stretches a lattice in prime-power
pieces. The diagonal matrix `diag(2, 8)` sends the integer grid to a subgrid. One direction is
spaced by 2 and the other by 8. Its index is `2 x 8 = 16`. Its elementary divisors are 2 and 8.

For the edge sum from Step 06, the theorem bounds these prime-power factors. That bound says how
much divisibility the marked operator creates and how many directions might be expensive.

**Needs.** The exact edge-sum hypotheses, including the Frobenius congruence and degree bounds.

**Supplies.** A controlled list of elementary divisors used at exceptional primes.

**Still imported here.** This step is cited in print. The earlier edge chapter checks the
application hypotheses, but it does not replace the proof of Liu's elementary-divisor theorem.

Primary cited source: [Liu Theorem 21.14](https://hexagonmath.org/pdf/2611.01236v1#page=152).
Application map: [Why the theorem applies](hecke-edge-elementary-divisors.md#why-lius-elementary-divisor-theorem-applies).

## Step 08 Obtain the exceptional-prime gain

Most primes obey a uniform local rule. A small set of exceptional primes needs a second
construction. The proof combines the marked operator with a direct high-divisibility lift. One
part supplies many economical directions. The other covers directions the first part misses.

Use a two-dimensional lattice as an illustration. The sublattice generated by `(1,0)` and
`(0,9)` misses eight out of every nine possible second-coordinate residue classes. Adding a
second controlled construction can reach the missing class directions, but it has a cost. The
real theorem balances the divisibility gain against the determinant cost of that repair.

**Needs.** The marked operator from Steps 06 and 07, a lattice comparison, and a local tail
estimate.

**Supplies.** A local gain and a bound on the colength, which is the logarithmic size of the
missing lattice quotient, at each exceptional prime.

**Still imported here.** The marked operator, lattice comparison, and local tail are explicit
inputs.

Primary source: [Divisibility at an exceptional prime](exceptional-prime-divisibility.md).

## Step 09 Handle the other primes and the level prime

The local argument splits into cases. Ordinary split and nonsplit primes use their own local
theorems. The designated level prime needs a correction because substituting the level into a
variable changes different degrees by different powers.

If `y` is replaced by `5y`, then `ay^2` becomes `25ay^2`, while a constant term is unchanged.
For independent coordinates of degrees 0 and 2, the resulting model sublattice has index 25.
This is why degree information becomes a colength payment.

The earlier level-prime chapter also proves a gauge bound for every point of the restricted
glued composite. It follows the same fixed level prime chosen in Step 02.

**Needs.** The local case theorems and the chosen level data.

**Supplies.** A local allowance for every rational prime, including the special level-prime
payment.

**Still imported here.** The level-prime piece is derived from named inputs. The other local
cases remain cited from Liu Propositions 19.5 and 19.11 and Theorem 19.12.

Primary earlier source: [The source colength and lift gauge at the level prime](level-prime-colength-and-gauge.md).
Pinned formal use: [Local Divisibility lines 407 to 526](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L526).

## Step 10 Add the local allowances only once

Local bounds are expressed prime by prime. The global multiplier is their product. Taking
logarithms turns the product into a sum.

For example, a multiplier `2^3 x 5^2 = 200` has logarithm
`3 log 2 + 2 log 5`. This lets the proof add a gain or cost attached to each prime. It must not
count the same local denominator twice.

Step 10 applies the correct weak-datum equality in each of the three cases away from the level
prime, then includes the level-prime allowance. The result is a pointwise global gauge.

**Needs.** The complete local case split from Steps 08 and 09.

**Supplies.** One combined error and gauge bound across all primes.

**Still imported here.** Every named local theorem remains an input. The assembly proves the
addition and case use, not those local theorems from first principles.

Primary source: [Combining the errors at all primes](combined-error-across-primes.md).

## Step 11 Find a short integral spanning family

A spanning family is a list from which every vector in the source space can be made by linear
combination. Step 11 requires such a family whose members are both integral and short at the
ramified level.

In the ordinary plane, `(1,0)` and `(0,1)` span every point. The pair `(1000,0)` and `(0,1000)`
spans the plane over real numbers, but it is a poor short integral basis for the integer grid.
The arithmetic theorem finds an analogue of the first kind under much stronger conditions.

**Needs.** The ramified source lattice and the size conditions fixed in Step 02.

**Supplies.** Short integral source forms that span the required source space.

**Still imported here.** This step is cited in print. The working manuscript does not reproduce
the full proof of Liu Proposition 20.1.

Primary cited source: [Liu Proposition 20.1](https://hexagonmath.org/pdf/2611.01236v1#page=136).
Pinned formal endpoint: [ShortColumns lines 962 to 1011](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L962-L1011).

## Step 12 Bound the squared sizes of the normalized images

The source forms from Step 11 are lifted and then divided by the rational factors permitted by
the local divisibility work. Dividing makes them shorter, while Steps 08 through 10 ensure that
integrality is not lost.

If a coordinate is 81 and the local work proves four factors of 3, dividing by `3^4 = 81` leaves
1. Its square falls from `81^2 = 6561` to 1. In the proof, ordinary squared sizes are bounded
after summing contributions from branches, classes, kernels, and group orders.

The central form of Theorem A(a) is an exponential bound like `exp(A - mR + L)`. The baseline
`A` and allowance `L` increase the upper bound. The combined prime remainder `R` appears with a
minus sign, so a larger positive remainder makes the normalized forms shorter.

**Needs.** The short source family, the global gauge, archimedean size estimates, and all Step 02
thresholds.

**Supplies.** The squared-norm part of Theorem A for a spanning family.

**Still imported here.** The short-basis, archimedean, and local valuation theorems are named
inputs.

Primary source: [The squared-norm bound in Theorem A](theorem-a-squared-norm.md).

## Step 13 Convert the gauge into target integrality

A gauge bound says that after applying the chosen rational multiplier, every local coordinate
has nonnegative valuation. Nonnegative valuation means no forbidden prime remains in the
denominator. Step 13 carries that statement into every eligible twisted target.

For example, `10/9` has 3-adic valuation `-2`. Multiplying by 9 gives 10, whose 3-adic valuation
is 0. The multiplier clears the 3-denominator. The real statement handles all relevant primes,
twists, and a fixed coefficient embedding at once.

**Needs.** The integral ramified source submodule and the local gauge theorem.

**Supplies.** Integral normalized images in each eligible twisted target.

**Still imported here.** The local gauge theorem is explicitly assumed.

Primary source: [From local divisibility to the index bound](a-local-integrality-index.md).

## Step 14 Bound the index of translated images

Theorem B will translate the normalized forms. Translation may enlarge the integral lattice
needed to contain them. Step 14 bounds the index of the family produced by finitely many such
translates.

In the grid generated by `(1,0)` and `(0,1)`, the subgrid generated by `(1,0)` and `(0,6)` has
index 6. There are six possible second-coordinate remainders. In higher dimensions, a
determinant measures the same volume ratio. Step 14 transfers a source determinant bound to the
target family and combines it with the gauge costs.

**Needs.** Target integrality from Step 13, determinant control, and the finite translate family.

**Supplies.** The index part of Theorem A(b), expressed as a logarithmic upper bound.

**Still imported here.** The determinant and gauge inputs are stated. Liu Section 20.5 remains
part of the source chain.

Primary source: [Passing the source determinant to the target family](a-local-integrality-index.md#passing-the-source-determinant-to-the-target-family).

## Step 15 Prove the analytic estimates used by Theorem B

Theorem B needs four quantitative facts. The chosen target has sufficiently large dimension.
The main amplitude block is close to the identity. Bad local types occupy only a small part.
Translated amplitudes have a controlled second moment, which is an average of squared sizes.

Why use a second moment? If four numbers are `1, 1, 1, 9`, their average is 3, but their average
square is 21. The square exposes the large outlier. A bounded second moment prevents too many
translates from behaving badly at once.

The earlier assembly combines a fitted analytic block, its Gram defect, losses at two primes,
three correction bounds, and a principal-level dimension estimate.

**Needs.** The analytic block construction, local density and sieve bounds, multiplicity and
dimension formulas, and the Step 02 scale comparisons.

**Supplies.** The four numerical inputs used directly in Step 16.

**Still imported here.** The manuscript identifies B.29 and the named analytic estimates as
premises. The assembly does not derive all harmonic-analysis and multiplicity theorems from
school mathematics.

Primary source: [Full moment and good target dimension](milestone-15-second-moment.md).
Assembly inventory: [Milestone 15 assembly](route.md).

## Component 26 Turn the amplitude estimate into an identity defect

Component 26 is part of Step 15. A matrix close to the identity sends each vector almost to
itself. The difference `T - I` is its identity defect.

For the matrix `T = [[1,0.01],[0,0.99]]`, the defect is
`T - I = [[0,0.01],[0,-0.01]]`. Small entries suggest a small change, but a proof needs a norm
bound that works for every allowed vector. The real component unfolds each amplitude block and
separates two errors. One comes from link classes outside the selected family. The other comes
from replacing the full block by a cut block. Keeping them separate prevents accidental double
counting.

The exponent twelve is not decorative. It records the repeated dimensional and norm losses in
the stated filling argument.

**Needs.** The fitted block, filling hypotheses, Bessel-subgroup operator, aggregate amplitude
estimate, and the full-to-cut control.

**Supplies.** A uniform Gram or identity-defect bound for the good family.

**Still imported here.** The analytic and filling estimates named in the component remain
premises.

Primary source: [Unfolding the amplitude blocks](b-amplitude-identity-defect.md).

## Step 16 Derive near-isometry and the translated second moment

An isometry preserves length exactly. A near-isometry changes squared length only a little. If
`0.99 ||v||^2 <= ||Tv||^2 <= 1.01 ||v||^2`, then `T` is close to length preserving on the
specified space.

Step 16 combines the identity-defect bound with the small bad-type loss. It also turns the
amplitude second-moment estimate into a common bound for the same chosen family. Finally it
checks the numerical threshold needed by the one-translate selection argument.

**Needs.** Exactly the four inputs assembled in Step 15.

**Supplies.** A common near-isometry estimate, a translated second-moment estimate, and the
threshold for selecting translates.

**Still imported here.** This is a deduction from stated estimates. It does not independently
prove those estimates.

Primary source: [Near-isometry and second-moment estimates](b-near-isometry-second-moment.md).

## Step 17 Use a few translates to reach almost every direction

Suppose a target has 100 independent directions. A family reaching 96 of them covers 96 percent
of the target. Theorem B aims for at least `(1 - 4/b^2)D` directions out of target dimension `D`.
When `b = 10`, this is at least `0.96D`.

The near-isometry says each selected translate carries useful independent information. The
second-moment bound says that bad choices cannot dominate. A selection argument chooses a
bounded number of translates whose combined images span almost all the target.

**Needs.** Step 16 and the source-to-target dimension comparisons.

**Supplies.** Theorem B, a large independent family drawn from finitely many translated images.

**Still imported here.** The final selection and spanning step is cited in print from Liu
Section 22.

Primary cited source: [Liu Section 22](https://hexagonmath.org/pdf/2611.01236v1#page=158).
Pinned formal endpoint: [ShortAndEnough lines 410 to 453](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L410-L453).

## Step 18 Build the global theta exchange and isolate a peak

Theorem C needs a lower bound on the volume of the same independent family. Step 18 supplies the
analytic comparison that makes such a bound possible.

A Fourier coefficient isolates one frequency from a mixture. For the school-level signal
`F(t) = 3 + 2 cos(t)`, averaging over a full circle gives 3 because the cosine averages to zero.
Multiplying by the matching oscillation before averaging can instead isolate the cosine
coefficient. Theta exchange uses a far more advanced version of this principle on global
automorphic data.

The integrated earlier deduction has several joins. It constructs a real period from a smooth
Witt section. It proves a standard-row Fourier coefficient statement. Two descent arguments
produce nonvanishing for a fixed character. A common Schwartz vector lets the same test work on
both sides. Matched finite data passes through a square of theta lifts. A peak away from the cusp
then isolates a nonzero comparison on the good forms.

The conclusion is not that every theta expression is nonzero. It is that the carefully matched
coefficient and test vector produce the nonzero comparison required by Theorem C.

**Needs.** The period and quotient-measure formulas, Fourier uniqueness, standard-data exchange,
nonvanishing, matched finite data, peak construction, and the common-vector result.

**Supplies.** The global exchange identity, weighted square, and a nonzero comparison on the
chosen lift range.

**Still imported here.** Every chapter names deep analytic and representation-theoretic inputs.
The earlier deduction proves the joins from those inputs. It does not turn them into elementary
theorems. Component 27 below is one of the required joins.

Primary integrated source: [Theta exchange and the peak](milestone-18-integrated-deduction.md).
Source map: [Milestone 18 integrated map](milestone-18-integrated-deduction-map.md).
Pinned formal exchange: [TheoremForPartners lines 1051 to 1095](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1051-L1095).

## Component 27 Extend standard finite data to matched functions

Component 27 explains why an identity checked on standard residue data extends to the matched
local functions used in Step 18.

A linear-map analogy helps. If two linear maps agree on every vector in a basis, they agree on
every linear combination of those basis vectors. Here the basis-like data lives over residue
rings and carries group symmetries. The difference between the two proposed constructions is an
equivariant linear map. The component proves that the standard data generate enough of the
matched-function space under the stated rank and tame-modulus conditions.

Determinant norm weights must be carried through the extension. Ignoring them would prove an
identity for the wrong normalized functions.

**Needs.** The standard-data identity, rank condition, tame modulus, local extension theorem,
and splitting characters.

**Supplies.** The matched-function exchange used by Step 18.

**Still imported here.** The equivariant lift, local extension, and character-transfer facts are
stated inputs.

Primary source: [From standard finite data to matched-function exchange](c-standard-data-exchange.md).

## Step 19 Transport the theta identity to determinant polynomials

Step 18 gives an identity in a functional setting. Step 19 moves it to the explicit determinant
polynomials and weighted class sums used in the volume estimate.

Circle averaging acts like a filter. If `P(z) = 4 + 3z + 2z^2` and `z` runs around the unit
circle, the average of `P(z)` is 4. The other powers average to zero. Multiplying by a matching
power before averaging can select another coefficient. The actual proof uses a standard frame,
a unitary translate, polarization, and a theta integral rather than this small polynomial.

Polarization recovers mixed information from diagonal expressions. For ordinary real vectors,
the identity
`2<u,v> = ||u+v||^2 - ||u||^2 - ||v||^2`
shows how values on sums recover an inner product. The proof uses an appropriate higher
dimensional analogue to pass from square identities to determinant expressions.

**Needs.** The circle projection, the common span, and the base-data exchange identity from Step
18.

**Supplies.** An explicit theta-matching identity for determinant polynomials and the weighted
class sum.

**Still imported here.** The analytic and Weil-representation identities named in the chapter
remain inputs.

Primary source: [Circle averaging and explicit theta matching](c-theta-averaging-identity.md).

## Step 20 Choose regular twists and bound inverse determinant ratios

The last step in this chapter chooses twists for which the determinant comparisons are legal and
not too arithmetically large. A height is a numerical measure of the size of a rational or
algebraic number, including its numerator and denominator at all places.

For a rational example, `7/12` has denominator factors `2^2 x 3`. Clearing it needs 12. If one
estimate supplies a factor of 4 and another supplies a factor of 3, multiplying them clears the
denominator. The global proof works prime by prime, then adds logarithmic costs. It must use the
same selected power for both projections and count each rational prime only once.

The assembly follows nine steps. It chooses common admissible data, clears local denominators,
obtains determinant-ratio identities, bounds one inverse ratio, and then propagates the bound
along the chain. The direction of the inequality matters. A height bound for an inverse is not
automatically a height bound in the opposite direction without an additional argument.

**Needs.** Regular twist existence, local clearing operators, determinant identities, Step 19,
and all denominator budgets.

**Supplies.** Allowable regular twists and upper bounds for inverse lift determinant ratios. These
are the height inputs later used to complete the family and form Theorem C.

**Still imported here.** Basis completion, the full zero argument, and fresh formal replay were
outside the recorded readings. The assembly is a derivation from named formal inputs, not a
human verification of those inputs.

Primary source: [The height of the inverse lift determinant ratio](milestone-20-assembly.md).
Detailed map: [Milestone 20 map](milestone-20-map.md).

## Component 29 Add denominator allowances and propagate the height

Component 29 is the arithmetic engine inside Step 20. There are two projections. Both must use
the same chosen power, since using different convenient powers would no longer describe one
common twist.

Suppose one projection needs a factor `2^3` and the other needs `2^5`. If the conditions are
nested, choosing the common power `2^5` serves both. The cost at the prime 2 is five powers, not
eight. The actual proof establishes the corresponding local relation before adding costs over
rational primes.

Once local denominators are cleared, two determinant identities give the one-lift ratio. The
product formula and the archimedean estimates turn the local bounds into a global logarithmic
height. Multiplying ratios along the chain adds their logarithmic heights.

**Needs.** Both local projections, their compatible selected power, the clearing and comparison
operators, determinant identities, and archimedean bounds.

**Supplies.** The joined one-lift height and the chain height in the direction used by Theorem C.

**Still imported here.** The earliest forward-height input identified in the chapter remains a
named premise. The worked arithmetic checks the bookkeeping only.

Primary source: [From local clearing to the height of the ratio](c-regular-family-height.md).

## What the middle chain has established conditionally

At the end of Step 20, the route has three kinds of information.

- Theorem A supplies short integral forms and controls the index cost of translating them.
- Theorem B supplies a large independent subfamily that reaches almost all target directions.
- Theorem C is being prepared by an explicit theta identity and controlled inverse determinant
  ratios, which prevent the same family's arithmetic volume from becoming arbitrarily tiny.

[Step 21](school-21-22.md) completes the independent family. Step 22
compares A, B, and C to isolate the signed arithmetic remainder. Later steps turn the resulting
prime bound into nonvanishing and use the functional equation to place zeros on the critical
line.

The most important reading discipline is to keep three levels separate. A worked integer or
matrix example explains a mechanism. A earlier chapter may prove a deduction from named inputs.
The full theorem requires every imported input and every join to be valid in the exact shared
setting. This companion does not collapse those three levels into one claim.
