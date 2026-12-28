# The squared loss from bad types at the two level primes

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Derivation, 2 December 2026, Toronto. This chapter follows
Alpöge and Claude's formal argument and Liu's written account.

The finite level group splits into a factor for each of two rational primes.
Each factor has a projector that keeps the allowed representation types.
The two projectors together discard at most $`4b^{-4}D_X`$ in squared
Hilbert–Schmidt norm from the scaled Poincaré map. The estimate has two pieces
at each prime. One comes from a character trace on the Bessel subgroup. The
other comes from the Step 26 bound on terms outside that subgroup.

## Data and statement

Let the data be admissible over the CM field $`E`$, with Weil data and the
primitive $`5040`$-th root used in Step 26. Use the standard integral lattice,
the fitted principal level and the scaled Poincaré map $`P:S\to V`$ of
[fitted unfolding](milestone-15-fitted-unfolding.md). The source $`S`$ is the
Hilbert space with orthonormal coordinates $`(c,a)`$ for a definite class
and a real Bessel coordinate. Its dimension is $`D_X`$. The data give
$`b\ge1000`$ and a unitary action $`\rho`$ on $`V`$ of

```math
\bar G=G_0\times G_1,\qquad
 G_i=\prod_{w\in T_i^+}\mathrm{GL}_r(\mathbf F_{p_i}).
```

The $`f`$ places in $`T_i^+`$ choose one from each split pair above $`p_i`$.
The conjugate component is determined by inverse adjoint. Write $`\iota_i`$
for insertion into the $`i`$-th factor with identity in the other factor.
Let $`g_i\in\mathbf C[G_i]`$ be the projector onto the good tuples defined
below, $`Q_i=\rho(\iota_i(g_i))`$, and $`e_0=\rho(g_0\otimes g_1)`$. We prove

```math
\|(I-e_0)P\|_{\rm HS}^2\le4b^{-4}D_X. \tag{1}
```

Together with the Gram defect, this gives the lower estimate in
[Step 16](b-near-isometry-second-moment.md), equation (4).

| Symbol | Space and convention |
| --- | --- |
| $`M=p_0p_1`$ | Lattice level. Both split halves enter the finite modulus. |
| $`q_2`$ | Order used for the root exclusion in the label count. Liu's Proposition 28.1(a–d) calls this input $`M`$ before specialization. |
| $`R=UH`$ | Rational Bessel subgroup. Its unipotent part is $`U`$ and its definite factor $`H`$ comes from $`U(X_0)`$. |
| $`R_0\subseteq\bar G`$ | Reduced integral Bessel subgroup. $`\bar U`$ denotes the reduced integral unipotent subgroup. |
| $`P_s=P^*\rho(s)P`$ | The ordinary operator matrix is the entrywise conjugate of the raw full block divided by $`\nu>0`$. |
| $`R_\psi(s)`$, $`F(s)=P_s-R_\psi(s)`$ | Normalized full Bessel block operator and the difference. The difference uses the same operator convention. |
| $`\mathcal D_{\rm id}=\vert R_0\vert D_X`$ | Total squared Hilbert–Schmidt mass of the subgroup operators. Finite sums below use counting measure unless a mean is written. |

## Counting labels at either prime

Fix $`i`$, put $`q=p_i`$ and let $`m=q_2`$. A degree-$`r`$ label is a monic
squarefree polynomial with nonzero constant term. It is allowed if no root
$`u\in\mathbf F_q`$ satisfies $`u^m=1`$. A primitive polynomial has a root
generating $`\mathbf F_{q^r}^{\times}`$ and is irreducible of degree $`r`$.
A tuple is good if all $`f`$ entries are allowed and at least one is primitive.
These conditions are imposed at each prime separately. In particular, the
primitive entry above $`p_0`$ cannot serve the tuple above $`p_1`$.

| Cause of failure | Count or bound for one field |
| --- | --- |
| Zero root or a root of $`u^m-1`$ | At most $`1+m`$ possible roots. For each, the monic quotient by its linear factor has $`q^{r-1}`$ choices. |
| Repeated irreducible factor | A polynomial divisible by a monic square of degree $`2d`$ can be counted by choosing the degree-$`d`$ factor and its remaining quotient. For each $`1\le d\le r/2`$ there are at most $`q^d q^{r-2d}\le q^{r-1}`$ choices. |
| Union of the two causes | At most $`(1+m+r)q^{r-1}`$. Overlap only improves this upper bound. |
| Primitive polynomials | Exactly $`\varphi(q^r-1)/r`$. A multiplicative generator cannot lie in a smaller field, and its Frobenius orbit has $`r`$ elements. |

Put $`\omega=(1-r/q)/q^r>0`$ and use it as a common lower weight on labels.
The weight of all monic polynomials is $`1-r/q`$. The two bad-root and
square-factor counts show that the allowed weight is at least $`1-\epsilon`$
for $`\epsilon=(1+m+2r)/q`$.

For $`N=q^r-1`$, let $`j`$ be the number of distinct prime divisors of $`N`$.
In increasing order the $`h`$-th prime divisor is at least $`h+1`$, so
$`\varphi(N)/N\ge\prod_{h=1}^j h/(h+1)=1/(1+j)`$. Also $`2^j\le N`$ implies
$`j\le 2\log N`$. If $`J`$ counts primitive polynomials, then

```math
q^r\le2N\le 2\varphi(N)(2\log N+1)
       \le 2r(2r\log q+1)J.
```

Write $`A_q=2r(2r\log q+1)`$. A nonprimitive monic polynomial weighs at most
$`q^{-r}`$, so their total weight is at most $`1-1/A_q\le e^{-1/A_q}`$.

To convert these polynomial weights into group-algebra coefficients, use
Green's degree formula. If the irreducible factors of the label have degrees
$`d_1,\ldots,d_h`$, the degree $`d_c`$ of the corresponding irreducible
character $`\chi_c`$ equals
$`\prod_{j=1}^r(q^j-1)/\prod_{\ell=1}^h(q^{d_\ell}-1)`$.
With the coefficient convention
$`e_c(t)=d_c\chi_c(t^{-1})/|\mathrm{GL}_r(\mathbf F_q)|`$,
the identity coefficient is

```math
e_c(1)
 = \frac{\prod_{j=1}^r(q^j-1)}
         {q^{r(r-1)/2}\prod_\ell(q^{d_\ell}-1)^2}
 \ge q^{-r}\prod_{j=1}^r(1-q^{-j})
 \ge \omega. \tag{2}
```

Here the denominator estimate uses $`\sum_\ell d_\ell=r`$. The last
inequality subtracts $`\sum_{j=1}^r q^{-j}\le r/q`$ from $`1`$.
Green's labeling gives distinct irreducible characters for distinct labels,
so the tensor idempotents for these tuples are central and orthogonal.
Their identity coefficients multiply and are at least $`\omega^f`$ per tuple.

The allowed tuples have weight at least $`(1-\epsilon)^f\ge1-f\epsilon`$.
Among them the tuples with no primitive member have weight at most
$`e^{-f/A_q}`$, by counting the product of the sets of all nonprimitive
monics as an upper bound. These counts use the same $`\omega^f`$ on each
tuple. Thus $`g_i`$, the sum of the idempotents for good tuples, satisfies

```math
x_i(1)=1-g_i(1)\le f\epsilon+e^{-f/A_q},
 \qquad x_i=1-g_i.
```

Both $`g_i`$ and $`x_i`$ are central self-adjoint idempotents. This coefficient
is a Plancherel share, meaning the squared coefficient norm in the group
algebra. We estimate the loss on $`P`$ through its trace on the actual source
in the next two sections.

| Substitution | Above $`p_0`$ | Above $`p_1`$ |
| --- | --- | --- |
| Field and number of factors | $`q=p_0,\ f`$ | $`q=p_1,\ f`$ |
| Shape and root order | $`r=\dim Y_0,\ m=q_2`$ | $`r=\dim Y_0,\ m=q_2`$ |
| Missing allowed mass | $`f(1+q_2+2r)/p_0`$ | $`f(1+q_2+2r)/p_1`$ |
| Missing primitive mass | $`e^{-f/A_{p_0}}\le b^{-9}`$ | $`e^{-f/A_{p_1}}\le b^{-9}`$ |
| Identity coefficient | $`0\le x_0(1)\le b^{-8}/2`$ | $`0\le x_1(1)\le b^{-8}/2`$ |

The last two rows apply the admissible-data inequalities
$`1<r<p_i`$, $`\epsilon_i\le1`$,
$`9A_{p_i}\log b\le f`$, and
$`f\epsilon_i+b^{-9}\le b^{-8}/2`$. These are the size bounds used in the
pinned specialization. The two-prime family defining the good target is
the Cartesian product of the two sets of good tuples, which gives
$`e_0=Q_0Q_1`$. [Label definitions][labels] · [Green degrees][green] ·
[Totient estimate][totient] · [Finite count][count] · [Specialization][data] ·
[Liu §28.1][liu-count]

For a small control, take $`q=5,r=m=2`$. Of the $`25`$ monic quadratics,
$`12`$ have a root in $`\{0,1,-1\}`$. Two more are repeated-root quadratics.
There are $`11`$ allowed and $`4`$ primitive polynomials. Two independent
choices at this field give $`11^2-7^2=72`$ good tuples. A primitive label has
degree $`4`$ and coefficient $`16/480=1/30`$. An allowed split label has
degree $`6`$ and coefficient $`36/480=3/40`$. Both exceed $`\omega=3/125`$.
The tiny field illustrates the count and Green weight; the stated admissible
size bounds apply to the actual primes in the proof.

## Bessel trace on a one-prime slice

For $`s=\iota_i(t)`$, the reduction at the other prime is identity.
Define $`\psi_U`$ to be the character on $`\bar U`$ obtained from an integral
unipotent lift $`u`$ by $`\psi_f(-\sigma(u)/(M\varpi))`$, extended by zero to
$`\bar G`$. Here $`\sigma(u)`$ is the simple-root sum and $`\varpi`$ generates
the different. The [phase chapter](milestone-15-phase-level-volume-mass.md)
matches this lift through both halves of the split level.

| Case on the slice $`\iota_i(G_i)`$ | Diagonal block and contribution to the trace |
| --- | --- |
| $`s\in\bar U`$ | Choose an integral unipotent lift of $`s`$. Moving the raw diagonal block from $`1`$ to $`s^{-1}`$ multiplies $`\nu I`$ by $`\psi_U(s)`$. Moving from $`s^{-1}`$ to $`s`$ inverts the unit phase. The ordinary operator convention then conjugates that inverse, leaving $`\psi_U(s)I`$ at every class. |
| $`s\notin\bar U`$ | A rational diagonal term would give an integral $`h_c^{-1}\gamma h_c`$ in $`UH`$ reducing to identity at the other prime. The $`H`$-part is integral and its entries there are entries of the translate or of identity. Freeness at that prime forces the rational definite part to be $`1`$. Inverting the term if it is indexed by $`s^{-1}`$ would then give a unipotent lift of $`s`$, a contradiction. Every diagonal block vanishes. |

Taking the trace over the $`D_X`$ coordinates gives
$`\operatorname{tr}R_\psi(s)=D_X\psi_U(s)`$ on this slice. The freeness argument
uses the other prime and the same class on both sides of a diagonal block.
For a phase control, take a lift whose $`\psi_U`$ is $`i`$, with $`\nu=3`$ and
two coordinates. The raw block at $`s^{-1}`$ is $`3iI`$ and that at $`s`$ is
$`-3iI`$. Conjugating after division gives trace $`2i`$. Omitting the
conjugation gives $`-2i`$. [Reduced character and block trace][trace]

Use the normalized induced character

```math
\psi^\natural_U(s)=|\bar G|^{-1}\sum_{u\in\bar G}\psi_U(usu^{-1}).
```

It equals $`|\bar U|/|\bar G|`$ times the ordinary character induced from
$`\bar U`$. The normalization matters because its squared norm is over
counting measure:

```math
\sum_{s\in\bar G}|\psi_U^\natural(s)|^2\le2. \tag{3}
```

Here is the finite mass conversion that supplies (3). Let $`T`$ contain
exactly the selected places and their conjugates above both primes, $`K`$
be the integral group there and $`J=K_T(M)`$. In this paragraph $`J`$ is the
local principal group at $`T`$. Extend the phase to a function $`\chi_M`$
on the local group, constant on $`uJ`$ for integral $`u\in U`$ and zero
off those cosets. It descends to $`\psi_U`$. Put
$`a(z)=\int_K\chi_M(yzy^{-1})\,dy`$.
For a lift $`\tilde s`$ of $`s`$, this is
$`\operatorname{vol}(K)\psi_U^\natural(s)`$: the finite cosets in the averaging
group have equal Haar volume. Normality of $`J`$ in $`K`$ makes $`a`$
constant on $`\tilde sJ`$. Distinct $`s`$ give disjoint cosets, since the
full reduction at the chosen places determines the conjugate components.

Use Liu's finite mass theorem with $`Z=K,Q=2`$ and $`n=\varrho+1`$ in place
of the decay parameter $`t`$. The admissible filling datum here has
$`3\varrho+6`$ hyperbolic pairs and $`k-(6\varrho+13)`$ orthonormal vectors.
The shape gives $`n+2\cdot10^9 n^4\le k`$. A local product integer whose
inverse is nonintegral has modulus at most $`1/2`$.
The integral nonunits have volume at most $`4f b^{-10}\le b^{-9}\le1/2`$
by the selected residue sizes, and the lattice volume lower bound gives
$`\operatorname{vol}(K)\ge2^{-n}`$. The mass estimate with these hypotheses
is the analytic input in this step. In particular,

```math
\begin{aligned}
 \operatorname{vol}(J)\sum_s |a(\tilde s)|^2
 &\le \int |a(z)|^2\,dz\\
 &\le\operatorname{vol}(K)\operatorname{vol}(J)
             \bigl(\operatorname{vol}(K)+2^{-n}\bigr)
 \le2\,\operatorname{vol}(J)\operatorname{vol}(K)^2 .
 \end{aligned}
```

Cancelling the positive $`\operatorname{vol}(J)\operatorname{vol}(K)^2`$
yields (3). [Local descent and averaging][mean] · [Finite mass conversion][mass-use] ·
[Mass theorem][mass] · [Volume lower bound][volume] · [Liu §§26.7(d), 29.20][liu-mass]

Now let $`x`$ be a central self-adjoint idempotent of $`\mathbf C[G_i]`$
with $`x(1)\le b^{-8}/2`$. Its coefficients are a class function on $`G_i`$,
and conjugation by any element of $`\bar G`$ preserves the slice. Changing
the variable $`t`$ in the weighted trace therefore replaces
$`\psi_U(\iota_i(t))`$ by $`\psi_U^\natural(\iota_i(t))`$.
The coefficient at identity in $`x^2=x`$ gives

```math
x(1)=\sum_{t\in G_i}x(t)x(t^{-1})
     =\sum_{t\in G_i}|x(t)|^2.
```

The insertion $`\iota_i`$ is one-to-one, so (3) bounds the squared character
norm on the slice as well. Cauchy–Schwarz now gives

```math
\left|\sum_{t\in G_i}x(t)\operatorname{tr}R_\psi(\iota_i(t))\right|
 \le D_X\sqrt{(b^{-8}/2)\,2}=b^{-4}D_X. \tag{4}
```

[Coefficient norm][coeff] · [Weighted trace][weighted]

## Off-Bessel trace on a one-prime slice

There are two different sets here. The coefficients of $`x`$ are supported
in $`\iota_i(G_i)`$, with identity at $`p_{1-i}`$. The estimate used for
repeating the trace is over $`\Omega_i=R_0\iota_i(G_i)`$, whose other
component can be any component of an element of $`R_0`$. Apply
[Step 26, equation (4)](b-amplitude-identity-defect.md) with the meeting
prime $`p_{1-i}`$ to get

```math
\sum_{s\in\Omega_i}\|F(s)\|_{\rm HS}^2
 \le b^{-12}|R_0|D_X. \tag{5}
```

The role of both split halves in that input is the factor
$`p_{1-i}^{2f}`$ in the meeting norm. The open-element and scalar-coset
moments are separate estimates. Equation (5) uses the full
off-Bessel difference after the raw-to-operator normalization.

Put $`F_x=\sum_t x(t)F(\iota_i(t))`$ and let $`f_\Omega`$ equal $`F`$ on
$`\Omega_i`$, zero elsewhere. The operation

```math
(C_xh)(s)=\sum_{t\in G_i}x(t)h(s\iota_i(t))
```

is an orthogonal projection on functions on $`\bar G`$ valued in the source
Hilbert–Schmidt space. Indeed the right translations $`T_t h(s)=h(s\iota_i(t))`$
satisfy $`T_tT_u=T_{tu}`$ and $`T_t^*=T_{t^{-1}}`$, so $`x^2=x=x^*`$ gives
$`C_x^2=C_x=C_x^*`$. In particular, the full squared counting norm cannot
increase. The transport of $`P_s`$ and the subgroup law of $`R_\psi`$ give
$`F(vs)=R_\psi(v)F(s)`$ for $`v\in R_0`$, with multiplication on the left.
For every such $`v`$, $`v\iota_i(t)\in\Omega_i`$ and
$`(C_x f_\Omega)(v)=R_\psi(v)F_x`$.
The operator $`R_\psi(v)`$ is unitary. It follows that

```math
|R_0|\|F_x\|_{\rm HS}^2
 \le\sum_s\|(C_x f_\Omega)(s)\|_{\rm HS}^2
 \le\sum_{s\in\Omega_i}\|F(s)\|_{\rm HS}^2
 \le b^{-12}|R_0|D_X.
```

The identity belongs to $`R_0`$, so the cardinality cancels.
Pairing $`F_x`$ with the source identity bounds its trace:

```math
|\operatorname{tr}F_x|
 \le\sqrt{D_X}\|F_x\|_{\rm HS}\le b^{-6}D_X. \tag{6}
```

[Subgroup action][subgroup] · [One-prime remainder][remainder] ·
[Liu §26.7(b–d)][liu-near]

## Putting the primes together

The action of $`x_i`$ on the target is $`I-Q_i`$, an orthogonal projection.
Thus

```math
\begin{aligned}
 \|(I-Q_i)P\|_{\rm HS}^2
 &=\operatorname{Re}\operatorname{tr}\big(P^*(I-Q_i)P\big)\\
 &=\operatorname{Re}\sum_t x_i(t)\operatorname{tr}R_\psi(\iota_i(t))
          +\operatorname{Re}\operatorname{tr}F_{x_i}\\
 &\le(b^{-4}+b^{-6})D_X\le2b^{-4}D_X .
 \end{aligned}
```

The estimates are identical in form at $`i=0,1`$, with their respective
labels and opposite meeting primes. Write
$`I-Q_0Q_1=(I-Q_0)+Q_0(I-Q_1)`$. The two terms have orthogonal ranges, and
$`Q_0`$ is a contraction. Applying Pythagoras to the image of each source
basis vector proves (1). Restricting to a source subspace only decreases
the total discarded squared mass. The separate Gram defect contributes
at most $`b^{-6}D_X`$ in the lower estimate on that subspace. Therefore

```math
\|e_0P\operatorname{pr}_L\|_{\rm HS}^2
     \ge \dim L-(4b^{-4}+b^{-6})D_X
     \ge \dim L-5b^{-4}D_X .
```

[Projection and assembly][projection] · [Liu §26.7(e)][liu-near]

| Contribution to Step 16 | Above $`p_0`$ | Above $`p_1`$ |
| --- | --- | --- |
| Coefficient squared norm in the finite group algebra | $`\le b^{-8}/2`$ | $`\le b^{-8}/2`$ |
| Bessel weighted trace magnitude | $`\le b^{-4}D_X`$ | $`\le b^{-4}D_X`$ |
| Complementary trace magnitude | $`\le b^{-6}D_X`$, meeting at $`p_1`$ | $`\le b^{-6}D_X`$, meeting at $`p_0`$ |
| Squared loss on $`P`$ | $`\le 2b^{-4}D_X`$ | $`\le 2b^{-4}D_X`$ |
| Joint bound | $`4b^{-4}D_X`$ after the orthogonal split across both primes | Same joint bound |

The [source map](milestone-15-two-prime-bad-types-map.md) gives the premise
and control for each branch. The [local checker](../calculations/reading/check_milestone_15_two_prime_bad_types.py)
tests the finite count, phase and averaging, Haar cancellation, one-prime
contraction and orthogonal split. The analytic inputs are the finite mass
bound and the fitted, normalized Step 26 estimate, with the specified
admissibility, character and freeness data. This is an author derivation.
The non-open-fixer bound and the final second-moment join remain open.

[labels]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LabelsAndIndexTypes.lean#L120-L155
[green]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/LocalGL/Green/TauFunctions.lean#L742-L782
[totient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Primes.lean#L34-L76
[count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/BadTypes.lean#L43-L272
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L182-L264
[trace]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L691-L774
[mean]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L776-L883
[mass-use]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L900-L1022
[mass]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/FiniteShells.lean#L680-L730
[volume]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/FiniteDepth.lean#L58-L77
[coeff]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L680-L689
[weighted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L1033-L1074
[subgroup]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L196-L270
[remainder]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L607-L665
[projection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L1107-L1249
[liu-count]: https://hexagonmath.org/pdf/2611.01236v1#page=215
[liu-near]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[liu-mass]: https://hexagonmath.org/pdf/2611.01236v1#page=249
