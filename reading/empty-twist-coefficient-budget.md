# The empty-twist coefficient budget

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working sixth-edition chapter, 1 December 2026. The calculation starts with the evaluated pair and ends at the ordinary-norm sum in Liu’s Theorem 20.4. It uses the named evaluation, gluing and kernel results below. Let $`R=M^{f n_m^2}`$, where $`M=p_0p_1=\pi_M\bar\pi_M`$, $`f=[E:\mathbb Q]/2`$, $`n_j=\dim X_j`$ and $`m=2(\varrho+1)`$ is the number of lifts. The last point of the lower cut is fixed to $`1`$. The empty twist has $`Q=\varnothing`$ and $`q=\mathrm N Q=1`$. Keep $`N`$, the last level prime, distinct from the norm symbol $`\mathrm N`$. [Liu, §§18.5–18.8 and Theorem 18.15][liu18]

## One evaluated pair

For a finitely supported vector of coefficients $`a=(a_x)`$, write $`S_\sigma(a)=\sum_x|\sigma(a_x)|`$. Here $`\sigma`$ is any field automorphism of $`\mathbb C`$. A coefficient is integral away from $`q`$ if its image under **every** ring embedding $`\mathbb C\to\mathbb C_\ell`$ has norm at most $`1`$ for each rational prime $`\ell\nmid q`$. An integer $`D`$ clears a combination if $`Da_x`$ has this property for each $`x`$. These assertions travel through substitution: if the outer coefficients clear by $`D_1`$ and each inner list clears by $`D_2`$, the products clear by $`D_1D_2`$. For each $`\sigma`$, the new mass is at most $`\sum_x|\sigma(a_x)|S_\sigma(b_x)`$, where $`b_x`$ is the inner list at $`x`$. Collecting equal indices uses addition in the integral ring and the triangle inequality at each $`\sigma`$. [Admissible coefficients and substitution][admissible]

Fix $`i\in\{0,\ldots,m/2-1\}`$. On the two lower arrows the finite Fourier averages have moduli supported at the chosen places and $`Q`$. Away from $`q`$, the factors from $`Q`$ are units. The two remaining divisors are powers of $`s=\mathrm N((\pi_M))=M^f`$, with exponents

```math
\dim Y_{2i+1}\,\dim Y_{2i},\qquad \dim Y_{2i+2}\,\dim Y_{2i+1}.
```

At $`q=1`$ the Fourier coefficients have a common absolute value given by the reciprocal of the matrix count. There are at most that many terms. Roots of unity stay on the unit circle under any $`\sigma`$. The finite translations of the two arrows act at integral points away from $`q`$. The weighted determinant characters have conjugate absolute value one on these integral points, and the moved-vacuum expansion preserves the cleared integrality and the mass bound one. In the arrow product the Heisenberg phase is a root of unity. [Fourier and moved lower arrows][arrows] · [The arrow product][pair]

Use the pair evaluation on the joined matrix of shape $`(X_{2i}\oplus X_{2i+2})\times X_{2i+1}`$. The third divisor is $`s^{(n_{2i}+n_{2i+2})n_{2i+1}}`$. The evaluation gives a mass-at-most-one combination of translates after taking out its fixed scalar $`C_i`$. The hypothesis on the lower points is integrality away from $`q`$, with $`y_m=1`$ for the terminal evaluation. The last row comparison is supplied by the scaled seesaw. Every rank in the count is at most $`n_m`$, so the product of the three *divisors* divides $`s^{n_m^2+n_m^2+2n_m^2}=R^4`$. A divisibility statement is needed here because we will use a single clearing integer for all lists. The substitution argument yields a mass bound one for this evaluated pair after the scalar is factored out, at every $`\sigma`$ when $`Q=\varnothing`$. [Three counts and pair evaluation][pair] · [Scaled seesaw and terminal row](scaled-seesaw-identity.md)

For each edge $`j`$, the integral vacuum is $`\kappa_j`$ times the vacuum used in the pair evaluation, where $`\kappa_j`$ is the fixed nonzero vacuum scale raised to $`n_j n_{j+1}`$. With the integral vacua in $`\operatorname{Glue}(x)`$, the scalar for the tensor of pairs is

```math
C=\prod_{i=0}^{m/2-1}\frac{C_i}{\kappa_{2i}\kappa_{2i+1}}.
```

Each $`C_i`$ is chosen for its pair before the twist and before the finite evaluation points. The mass of the remaining tensor coefficients is at most $`1^{m/2}=1`$. The common clearing integer is $`D=(R^4)^{m/2}=R^{2m}`$. Tensoring coefficients multiplies their masses under any $`\sigma`$, with the triangle inequality if indices coalesce. [Integral-vacuum factors and tensor product][tensor]

## The cut, clearing and the fixed scalar

At stage $`j<m`$, a cut class $`c`$ is weighted by $`1/\mu_j(c)`$, where $`\mu_j(c)`$ is a positive integer dividing a power of $`q`$. Such weights are integral at every eligible coefficient embedding. At $`q=1`$ each weight is $`1`$. Choose a representative in the standard integral subgroup for each class at this twist. If two representatives have equal matrix reductions modulo $`\pi_M`$, their ratio lies in the principal congruence kernel contained in the lower level, and they are the same class. The count is at most $`s^{(\dim Y_j)^2}\le R`$ per stage. The $`m`$ cut stages thus have mass at most $`R^m`$. This follows by multiplying the bounds for the sums, or by induction from the tuple of identity points. [Cut class count][cut-count] · [Multiplicities and the iterated cut][cut-sum]

Apply the cut to the evaluated tensor and collect its coefficients $`r_\vartheta(x)`$ against $`C\operatorname{Glue}(x)`$. The cut introduces no new divisor at the eligible primes. For empty $`Q`$, $`S_\sigma(r_\vartheta)\le R^m`$. In the scaled seesaw, the lower chain on $`\mathcal P\phi`$ equals $`c_0`$ times the restricted upper chain with this tensor. The period argument fixes $`c_0`$ after the linear form and archimedean point and before the twist and ramified source form. Set $`u=D/(c_0C)`$ if $`c_0C\ne0`$, and $`u=1`$ otherwise. The coefficients of the tensor for the scaled identity are $`D r_\vartheta(x)`$ in the nonzero case. If $`c_0C=0`$, the tensor in the scaled identity is zero, and the zero datum works for every twist. Thus $`c_{\mathrm{ss}}=u^{-1}`$ is a single nonzero scalar even in the zero branch. For $`z=c_{\mathrm{ss}}^{-1}\mathcal P\phi`$, the equality is $`\iota_\vartheta z=B_{\vartheta,\Psi}\phi`$ for every ramified $`\phi`$, with $`\Psi`$ chosen for the twist before $`\phi`$. The rational integer $`D`$ is fixed by $`\sigma`$. Consequently

```math
S_\sigma(D r_\vartheta)\le D R^m=R^{3m}=M^{3fm n_m^2}.
```

The scalar $`c_{\mathrm{ss}}`$ need not be rational. It has already been put inside the input $`z`$ in this equality. [Cut tensor and fixed scalar][seesaw] · [Scaled Poincaré input][scale]

Away from $`Mq`$, $`\bar\pi_M`$ is a unit and each admissible translation is integral. Its component there fixes the integral vacuum. The retained set of places is stable under conjugation, so the removed and retained parts have zero cross pairing in the Heisenberg composition law. Dropping the integral parts leaves the same tensor. Sum the coefficients at each resulting tuple. The new coefficients remain integral away from $`q`$, and the mass bound survives for each $`\sigma`$. This gives the supported datum $`\Psi`$. Its glued tensor equals the scalar multiple of the jointly invariant cut tensor, with the terminal variable fixed. [Support reduction][support] · [The invariant scaled tensor][seesaw]

## From the glued datum to the weak datum

The estimate just obtained refers to coefficients of **glued** tensors. To bound the upper chain by a sum of individual kernel products, expand each glued tensor in translated integral vacua. The starting translation vanishes above $`N`$, because it is supported on $`Mq`$ and $`N`$ is coprime to $`Mq`$. The gluing adds one shift $`h_y`$ supported above $`N`$, with coefficient $`1`$, for each residue choice $`y`$. There is a residue modulo $`N`$ for each pair, each middle basis index and each of the $`f`$ places over $`\pi_N`$. Thus the number $`J`$ of gluing choices is

```math
J=\prod_{i=0}^{m/2-1}N^{f n_{2i+1}}\le N^{fm n_m/2}.
```

In the weak datum, translations may have the resulting poles above $`N`$. The coefficients remain integral at the same coefficient primes as before. At $`t=x+h_y`$ collect all occurrences of $`\Psi(x)`$ by addition. Then $`S_\sigma(\Psi')\le J S_\sigma(\Psi)`$ for every $`\sigma`$. Equality of the plain tensor of $`\Psi'`$ with the glued tensor of $`\Psi`$ passes joint invariance to the whole sum. Regrouping the same tensor into $`m`$ single arrows gives equality of the restricted maps on all source forms. The projection that keeps the zero gluing residue does give a different weak datum, but it does not supply that equality of maps. [Liu, Proposition 19.2][liu19] · [Gluing count and shifts][glue-count] · [Weak datum with equality of maps][weak]

Write $`L=\log b`$. Milestone 02 gives $`m\le2\sqrt x`$, $`f\le x^{12}`$, $`L\le 2x^{1/100}`$, $`\log M\le22L`$ and $`\log N\le30mL`$. Also $`r\le3x^5`$ and $`n_m=k+m(t+1)=r+1+5mr\le35x^{11/2}`$ for $`x\ge1`$. Using the looser gluing count $`N^{fm n_m}`$ used by the pinned expansion, the two logarithms satisfy

```math
\begin{aligned}
 3fm n_m^2\log M&\le 323400\,x^{2351/100},\\
 fm n_m\log N&\le (30)(4)(35)(2)\,x^{1851/100}
                   =8400\,x^{1851/100}.
 \end{aligned}
```

The sum is at most $`331800 x^{24}\le x^{60}`$ for $`x\ge2`$, since $`331800\le2^{36}`$. The size comparisons used here are the eventual bounds proved for the admissible data in milestone 02. This proves $`S_\sigma(\Psi')\le \exp(x^{60})`$. The logarithm was taken on the positive upper bound $`R^{3m}N^{fm n_m}`$, so this calculation includes the zero datum. [Field, ranks and levels](milestone-02-field-places-levels.md) · [Pinned logarithmic comparison][weak]

## Where the weak mass enters the upper-chain norm

At a fixed finite terminal point $`\operatorname{diag}(y,1)`$, joint invariance allows the sum over $`m`$ free upper class variables to be written using one representative per class. The free Haar mass per class is one. The principal-level containment at these stages and Liu’s class estimate give at most $`\exp(x^{30})`$ choices at each stage. These are upper unitary class choices. The lower cut already paid for the construction of $`\Psi`$, and the gluing choices already paid for the construction of $`\Psi'`$. For each class tuple, the translated kernels each act under the one-stage ordinary-norm bound. Denote the logarithmic row sum at stage $`j`$ by $`R_j`$, and assume source squared norm at most $`e^B`$ at every finite argument after $`\sigma`$. For fixed class and translation tuples the norm is at most $`\exp(B/2+mx^{50}+\frac12\sum_{j<m}R_j)`$. The triangle inequality yields the ordinary bound

```math
\exp\!\left(B/2+mx^{50}+\tfrac12\sum_{j<m}R_j+mx^{30}+x^{60}\right).
```

Square once, so the coefficient contribution to the squared exponent is $`2x^{60}`$. The subsequent restriction uses its own squared Gram bound and its conjugated level scalar. The projection, final weighted class sum and positive rational factor $`c_B`$ are later operations. In particular, $`c_B`$ is fixed under $`\sigma`$ and contributes $`2\log c_B`$ only to the final squared norm. [Liu, Theorem 20.4][liu20] · [Ordinary sum and square][arch] · [Branching](integral-branching.md) · [Theorem A(a)](theorem-a-squared-norm.md)

## A finite calculation

Take $`R=5`$ and $`m=2`$ as bookkeeping parameters. On each of $`5^2=25`$ disjoint cut tuples take $`5^4=625`$ disjoint coefficients of $`1/625`$. Each evaluated pair then has mass $`1`$, the raw cut mass is $`25`$, and clearing by $`D=625`$ yields mass $`15{,}625`$. The calculation that carries the pair’s bound of one past the cut instead yields $`625`$, which is smaller by a factor of $`25`$. Clearing with $`5^3`$ would leave each coefficient at $`1/5`$, which has valuation $`-1`$ at $`5`$. Give each cleared coefficient three disjoint gluing labels with coefficient one. The new mass is $`46{,}875`$, so the glued-datum budget alone fails for the expanded list. When two collected coefficients have opposite signs they can cancel. For example $`2+(-1)=1`$ has mass $`1`$ in place of $`3`$. These are finite calculations testing the bookkeeping under altered assumptions. [Arithmetic checker](../calculations/reading/check_empty_twist_coefficient_budget.py)

[liu18]: https://hexagonmath.org/pdf/2611.01236v1#page=113
[liu19]: https://hexagonmath.org/pdf/2611.01236v1#page=123
[liu20]: https://hexagonmath.org/pdf/2611.01236v1#page=139
[admissible]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L95-L118
[arrows]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/GoodDatum.lean#L326-L414
[pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/GoodDatum.lean#L415-L524
[tensor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/GoodDatum.lean#L535-L573
[cut-count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/Cut.lean#L207-L237
[cut-sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/Cut.lean#L315-L367
[seesaw]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/SeesawIdentity.lean#L582-L660
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L212-L238
[support]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L109-L144
[glue-count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L195-L216
[weak]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L324-L383
[arch]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L359-L424
