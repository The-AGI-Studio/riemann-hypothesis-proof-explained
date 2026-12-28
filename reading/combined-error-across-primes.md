# Combining the errors at all primes

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, revision 3, 1 December 2026, Toronto. This revision addresses the independent AI return on revision 2 and awaits exact-text re-reading. Human mathematical review remains open.

A few of the local estimates cost $`m`$ times more than the rest. These primes lie in two progressions, $`mc-1`$ and $`mc+1`$. Indexing them by $`c`$ gives the same harmonic sum that pays for the ordinary primes.

## Statement

Fix the admissible data of Theorem A. Let $`m`$ be the number of lifts, $`f`$ the number of infinite places, $`a=xb`$ the long row length, $`x_1>1`$ the second cutoff and $`N\ge x_1`$ the level prime. Put

```math
B=\log b,\qquad X_1=\log x_1,\qquad E=fa B^3.
```

A prime is *small non-split* here if $`p<x_1`$ and it does not split in the quadratic field $`K=\mathbb Q(\sqrt{-d})`$. This includes the ramified case. Let $`S_{\rm ns}`$ be the finite set of these primes. For $`p\in S_{\rm ns}`$, let $`s_p=m`$ if $`p\equiv\pm1\bmod m`$ and $`s_p=1`$ otherwise, and put $`\lambda_p=fa B^2s_p/p`$. Define

```math
e_p=
 \begin{cases}
   2\lambda_p,&p\in S_{\rm ns},\\
   2mfb,&p=N,\\
   0,&\text{otherwise}.
 \end{cases}
```

The first two conditions are disjoint by $`N\ge x_1`$. The same formula gives zero on all nonprimes. The two numerical consequences of admissibility used in the summation are

```math
2mfb\log N\le 4fa B^2 X_1,\qquad
 16X_1(1+X_1)\le B. \tag{1}
```

Here is how the scales imply (1). The bounds on the lower endpoint $`N_-`$ and the width of the level window give

```math
mB\le \log N_-\le \log N\le24mB+\sqrt B\le25mB.
```

The scale conditions give $`\log B\ge 10^{12}P.\mathrm{constantBound}`$, with $`P.\mathrm{constantBound}\ge1`$, then $`\log x\ge100\log B`$ and $`X_1\ge10^6\log x`$. In particular $`X_1\ge3`$. They also give $`X_1^6\le B`$ and $`m^2\le4x`$. [Constant and scale inequalities](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L55-L83) Thus $`BX_1\ge50`$, and

```math
2mfb\log N\le50m^2fbB\le200faB\le4faB^2X_1.
```

Also $`16X_1(1+X_1)\le32X_1^2\le X_1^6\le B`$, since $`3^4\ge32`$. Finally $`\log N\ge mB\ge X_1`$ gives $`N\ge x_1`$. The lower bound on $`X_1`$ also gives $`B^2\ge2`$. Here $`m\ge2`$ is a power of two. [Liu, Proposition 8.9](https://hexagonmath.org/pdf/2611.01236v1#page=31) · [Lift and cutoff sizes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L52-L79) · [Level window](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L207-L241) · [Parity of $`m`$ and prescribed scales](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L97-L125)

The field and local lift construction are needed to interpret $`e_p`$ as an actual error allowance. The summation uses only these numerical conditions and the support rule. [Loss definition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L89-L96) · [Allowed loss and both scale comparisons](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L316-L393) · [Error unit](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L248-L258) · [Liu, Proposition 19.1(c)](https://hexagonmath.org/pdf/2611.01236v1#page=122)

**Proposition.** The errors are nonnegative, and for any finite set $`U`$ of positive integers,

```math
\sum_{p\in U}e_p\log p\le E.
```

For every prime and coefficient embedding, these same $`e_p`$ bound both the loss of divisibility and the cost of a local correction. The precise local meaning is given after the summation.

## Hypotheses and where they enter

| Input and conditions | Source | Use in this proof |
| --- | --- | --- |
| Admissible scales: $`m\ge2`$ is a power of two, $`m^2\le4x`$, $`a=xb`$, and $`f`$ counts the infinite places. The cutoff and the level satisfy the displayed logarithmic comparisons. | [02, statement](milestone-02-field-places-levels.md#statement) · [02, ranks and tower](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places) · [02, rounding](milestone-02-field-places-levels.md#rounding-the-weights-scale) · [02, level window](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level) | The scale calculation above uses $`X_1\ge3`$, $`B\ge10^6X_1`$, $`X_1^6\le B`$ and $`mB\le\log N\le25mB`$, retaining the sharper bound from $`U_N+\sqrt B`$. This gives (1), $`B^2\ge2`$ and disjoint support. The ambient dimension is used symbolically. |
| The fixed cutoff constant $`C_0`$ is at least $`d`$ and $`1`$. The weights lie in $`[a/x_1,b]\subseteq[a/x_1,a]`$. At a split prime there are no positive partner exponents. | [02, fixed inputs](milestone-02-field-places-levels.md#fixed-inputs-then-the-integer-cutoff) · [02, rounding](milestone-02-field-places-levels.md#rounding-the-weights-scale) · [Liu, Proposition 19.1(a)](https://hexagonmath.org/pdf/2611.01236v1#page=122) · [Pinned gain support](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L90-L99) | The same cutoff comparisons give $`d\le C_0<X_1<x_1`$, so $`d`$ lies in the first set in the definition of $`e_p`$. The gain vanishes at split primes and above the cutoff, including $`N`$. |
| The quadratic discriminant is $`-d`$, all prime factors of $`q_0`$ split in $`K`$, and the $`a`$-places have class $`1\bmod q_0`$. At an inert prime positive partner exponents are odd. | [02, fixed inputs](milestone-02-field-places-levels.md#fixed-inputs-then-the-integer-cutoff) · [02, classes of places](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places) · [Collision and partner calculation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L138-L183) | These conditions make the order $`o_0(p)`$ well-defined for non-split $`p`$, exclude collisions at $`d`$ and force $`o_0(p)\mid e`$ on each inert collision. |
| $`p`$ is a prime with fixed coefficient embedding. Source integrality and output gauges use base point $`1`$. Colength uses finite families and correcting matrices over the corresponding valuation ring. | [Gauge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L156-L168) · [Colength](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L27-L39) | Convert the valuation bound at every finite argument and intersect with the integral ramified source using the same determinant witness. |
| For a fixed admissible twist $`\vartheta`$ and permitted chain datum $`\Psi`$, expansion supplies a weak datum $`\Psi'`$ for the same twist with equality on the full source. A weak datum has admissible translations at level $`Q(\vartheta)N`$, coefficients integral away from $`Q(\vartheta)`$ and a jointly invariant tensor. For empty $`Q(\vartheta)`$ the coefficient-size condition uses the bound below. | [Liu, Definition 16.6](https://hexagonmath.org/pdf/2611.01236v1#page=93) · [Proposition 19.2(b)](https://hexagonmath.org/pdf/2611.01236v1#page=123) · [Expansion and equality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L352-L383) | This is the imported equality of maps with the same restriction to $`Y_m`$. For all three off-$`N`$ rows use the resulting weak datum with $`p`$ prime to the norm of $`Q(\vartheta)`$. |
| For weak data, the integrality bound assumes $`p\ne N,d`$, and the uncorrected collision bound assumes $`p<x_1`$ non-split. Both take an integral source input and $`p`$ prime to the twist norm. | [Liu, Proposition 19.5(a)–(b)](https://hexagonmath.org/pdf/2611.01236v1#page=126) · [Integrality and uncorrected collision bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L154-L203) | These give the first two rows. The uncorrected bound also applies to the $`p^{j_p}`$-multiple in row three. |
| At a small exceptional prime a full mark $`\Lambda`$ exists. Its fixed scaled Hecke product $`Y`$ preserves $`M`$. For weak data and $`p`$ prime to the twist norm, the full-mark estimate applies to each $`Y^m v`$ with $`v\in M`$. The cost to the corrected module is at most $`\lambda_pD_X`$. | [Full-mark existence](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L230-L238) · [Marked and shifted summands](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L222-L262) · [Liu, Theorems 19.8 and 19.9](https://hexagonmath.org/pdf/2611.01236v1#page=129) · [Exceptional-prime note](exceptional-prime-divisibility.md) | Choose the mark before the twist and data. Apply the two estimates after the weak-data equality, combine by the ultrametric inequality, and import the determinant cost for $`Y^mM+p^{j_p}M`$. The cost comparison uses $`p<x_1\le b\le a`$, $`m,f\ge1`$ and $`B\ge4`$, supplied by the same 02 scales. |
| At $`N`$ the source is integral and ramified. The $`m/2`$-fold $`U_p`$ sends the corrected source into the forms integral at the changed lattice. The colength theorem and the composite-lift gauge theorem use that preimage and admissible glued data. | [Liu, Proposition 19.11 and Theorem 19.12](https://hexagonmath.org/pdf/2611.01236v1#page=133) · [Preimage cost](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L265-L290) · [Composite gauge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L500-L555) | Import the cost $`mfbD_X`$ and gauge bound $`N^{2mfb}`$ for row four. The chain scalar is one input to these bounds. The source-lattice and composite-gauge derivations remain open in this manuscript. |

For the size condition in the empty-twist weak expansion, use the conservative pinned product $`(p_0p_1)^{3fmn_m^2}N^{fmn_m}`$. From the 02 rank and level ranges, $`r\le3x^5`$, $`m\le2\sqrt x`$, and $`n_m=r+1+5mr\le35x^{11/2}`$. Also $`f\le x^{12}`$, $`\log(p_0p_1)\le22B`$, $`\log N\le30mB`$, and $`B\le x`$. Thus the log of the product is at most $`161700x^{49/2}+4200x^{39/2}\le2\cdot10^5x^{25}<x^{60}`$ for $`x\ge2`$. The proposition uses the size condition only when the twist is empty.

## The harmonic sum

Write $`T=4fa B^2 X_1`$. Use four labelled slots at each integer $`c`$ from 1 to $`\lfloor x_1\rfloor`$. Label them by $`N,mc-1,c,mc+1`$, and give each slot capacity $`T/c`$.

1. An ordinary small non-split prime has $`e_p\log p=2fa B^2(\log p)/p\le T/p`$. Use the slot labelled $`c`$ with $`c=p`$.
2. A small non-split prime with the larger factor has $`p=mc-1`$ or $`p=mc+1`$, with $`c\ge1`$. Indeed $`p\ge2`$ forces $`c\ge1`$ in either expression. For the minus sign $`mc=p+1\le2p`$; for the plus sign $`mc=p-1\le2p`$. In both cases $`1\le c\le p`$, since $`m\ge2`$. Thus


```math
e_p\log p=2fa B^2\,\frac m p\log p
     \le 2fa B^2\,\frac 2 c X_1=\frac T c .
```

   Use the corresponding minus or plus slot. In particular $`c<x_1`$.
3. Use the level slot at $`c=1`$ for $`N`$, since its term is at most $`T`$ by (1). Every remaining term is zero.

No slot is charged by two distinct integers, since its label determines the integer. If an integer has more than one possible slot, choosing any single valid one is enough. The terms can therefore be bounded by the sum of all capacities, with four slots at each $`c`$. For integer $`n=\lfloor x_1\rfloor`$, use $`1/c\le\int_{c-1}^c dt/t`$ for $`c\ge2`$. Then

```math
\sum_{p\in U}e_p\log p
 \le 4T\sum_{c=1}^n\frac1c
 \le 4T(1+\log x_1)
 =16fa B^2 X_1(1+X_1)
 \le fa B^3=E .
```

This proves the sum bound. There are only finitely many nonzero terms even when $`U`$ runs over all primes. [Exact four-slot proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L326-L393) · [Liu, Proposition 19.1(c)](https://hexagonmath.org/pdf/2611.01236v1#page=122)

## What each local allowance pays for

Let $`M`$ be the integral source module at the chosen coefficient embedding, and let $`D_X`$ be the complex dimension of the full source. Write $`g_p`$ for the gain requested of the composite lift. Let $`M_{\mathrm{ram}}\subseteq M`$ consist of the integral ramified source forms. At each prime and coefficient embedding there are an integer $`0\le c_p\le e_pD_X`$ and one submodule $`S\subseteq M_{\mathrm{ram}}`$ of cost at most $`c_p`$ from $`M_{\mathrm{ram}}`$. This means that for any finite family in $`M_{\mathrm{ram}}`$ there is a square matrix over the coefficient valuation ring whose determinant divides $`p^{c_p}`$ and whose corrected family lies in $`S`$.

The choice of $`S,c_p`$ precedes the twist $`\vartheta`$ and chain datum $`\Psi`$. For every permitted pair with $`p`$ prime to the norm of $`Q(\vartheta)`$, the output $`F=B_{\vartheta,\Psi}\phi`$ for each $`\phi\in S`$ has valuation at least $`g_p-e_p`$. With the normalization $`|p|_p=p^{-1}`$, a valuation lower bound $`h`$ means an upper bound $`p^{-h}`$ on the gauge at every finite argument. Thus, writing $`\operatorname{gauge}_{p,g}`$ for the gauge in the lattice at the finite argument $`g`$, the assertion is

```math
\operatorname{gauge}_{p,g}\bigl(F(g)\bigr)\le p^{e_p-g_p}\qquad\text{for every }g.
```

The gauge bound at $`N`$ is $`N^{2mfb}`$, since $`g_N=0`$.

For the three off-$`N`$ rows, fix such a pair $`(\vartheta,\Psi)`$. The glued composite $`B_{\vartheta,\Psi}`$ and the weak restricted chain both have target $`Y_m`$. By Liu’s Proposition 19.2(b), expansion gives a weak chain datum $`\Psi'`$ for the same twist with

```math
B_{\vartheta,\Psi}=R_{\vartheta,\Psi'} \qquad\text{on the full source}.
```

The equality allows each of the three off-$`N`$ estimates to be applied to this same $`R_{\vartheta,\Psi'}`$. At $`N`$, apply the separate level-prime theorem to the glued map. [Liu, Proposition 19.2(b)](https://hexagonmath.org/pdf/2611.01236v1#page=123) · [Pinned four-case application](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L526)

For a small non-split prime let $`r_p`$ be the least integer with $`p^{r_p}\ge m`$, and $`o_0(p)`$ the order of $`-p`$ in $`(\mathbb Z/q_0)^\times`$. The prime is exceptional exactly when it is inert, $`p\not\equiv\pm1\bmod m`$, and $`o_0(p)`$ is odd and at most $`r_p`$. In that row choose a full mark $`\Lambda`$ once. It selects one place from each conjugate pair induced by the $`a`$-places. Let $`Y`$ be the ordered product of the scaled Hecke operators for $`\Lambda`$, and set $`j_p=\lceil2mfa/p\rceil`$. [Liu, §19.1 and Lemma 19.6](https://hexagonmath.org/pdf/2611.01236v1#page=122) · [Predicate and exponent](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L97-L120)

Write $`C_p`$ for the sum of collision weights at a small non-split prime. Since all collision exponents are at least $`1`$, $`mC_p\le2mfa/p\le j_p`$ in the exceptional row, by the geometric estimate below. The table gives the ambient choice $`S_p`$ in each case. In each row take $`S=M_{\mathrm{ram}}\cap S_p`$.

| Prime | Submodule before intersecting with the ramified source | Valuation and cost |
| --- | --- | --- |
| Split or $`p\ge x_1`$, with $`p\ne N`$ | All of $`M`$ | The gain vanishes. Here $`p\ne d`$, because $`d<x_1`$ by the 02 cutoff comparison in the hypothesis table and $`\chi_K(d)=0`$. The integrality input for $`R_{\vartheta,\Psi'}`$ now applies to all of $`M`$. The error and the cost are zero. |
| Small non-split, nonexceptional | All of $`M`$ | The uncorrected bound for $`R_{\vartheta,\Psi'}`$ is $`g_p-\lambda_p-mC_p`$. The estimate below gives $`mC_p\le\lambda_p`$. The cost is zero. |
| Small non-split, exceptional | $`Y^mM+p^{j_p}M`$ | For $`\phi=Y^m v+p^{j_p}w`$ with $`v,w\in M`$, use the full-mark bound on $`R_{\vartheta,\Psi'}(Y^m v)`$. Use the uncorrected bound on $`R_{\vartheta,\Psi'}(w)`$, then add $`j_p\ge mC_p`$ to its valuation bound for the multiple. Both summands have valuation at least $`g_p-2\lambda_p`$, so their sum does as well by the pointwise ultrametric inequality. The cost is at most $`\lambda_pD_X`$. |
| $`p=N`$ | The preimage under $`U_p^{m/2}`$ of the integral forms for the changed source lattice at $`N`$ | The level-prime theorem for $`B_{\vartheta,\Psi}`$ gives cost at most $`mfbD_X`$ and valuation at least $`-2mfb`$ for ramified members. The gain is zero because $`N\ge x_1`$. |

For the second row, $`C_p`$ sums $`a/p^e`$ over pairs $`(\tau,e)`$ where $`e`$ is a positive partner exponent and both $`\tau`$ and its translate by $`-p^e`$ are $`a`$-places. Every such pair is counted. If every collision exponent is at least $`o`$, then for each place the total weight is bounded by the geometric tail $`(a/p^o)\sum_{j\ge0}p^{-j}\le2a/p^o`$. Thus $`C_p\le2fa/p^o`$. When $`p\equiv\pm1\bmod m`$, use $`o=1`$ and $`B^2\ge2`$. For the other branch, every prime dividing $`q_0`$ splits in $`K`$: the quadratic discriminant $`-d`$ is $`1\bmod8`$ and $`1`$ modulo each odd prime divisor of $`q_0`$. Thus $`p`$ is prime to $`q_0`$ and the order $`o_0(p)`$ of $`-p`$ modulo $`q_0`$ is defined. If $`p=d`$, then $`d\equiv q_0/2-1\bmod q_0`$ and $`d^2\equiv1\bmod q_0`$. The residues of $`-d^e`$ are $`-1`$ and $`1-q_0/2`$, neither of which is $`1\bmod q_0`$. This excludes a collision at $`d`$, since the two $`a`$-places must both have residue $`1\bmod q_0`$. Thus a collision in the non-split case is at an inert prime. Its exponent is odd, so $`-p^e=(-p)^e`$. The same residue condition gives $`o_0(p)\mid e`$, so $`o_0(p)`$ is odd. Nonexceptionality and $`p\not\equiv\pm1\bmod m`$ now give $`o_0(p)>r`$, with $`r`$ the least integer for which $`p^r\ge m`$. [Ramified-prime exclusion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/NearPairs.lean#L55-L83) · [Liu, proof of Proposition 19.1(d)](https://hexagonmath.org/pdf/2611.01236v1#page=123) Thus $`mC_p\le 2mfa/p^{r+1}\le2fa/p\le\lambda_p`$. If there are no collisions, the bound is immediate. [Collision sum and its two regimes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L138-L183)

Finally intersect the indicated submodule with the integral ramified source. Given a finite family in $`M_{\mathrm{ram}}`$, the entries of the correcting matrix lie in the coefficient valuation ring. The corrected vectors therefore remain in $`M_{\mathrm{ram}}`$ and lie in $`S_p`$ by construction. The determinant keeps its bound. The cited local inputs are the split-prime integrality and weak-datum comparison, the uncorrected valuation estimate, the exceptional-prime theorem of the companion note and the two $`N`$-adic lattice estimates. The proof of the sum and the assembly from those inputs are written out above. [Cases and final intersection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L407-L526) · [Level cost](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L265-L290) · [Level valuation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L500-L555) · [Liu, Proposition 19.5](https://hexagonmath.org/pdf/2611.01236v1#page=126) · [Proposition 19.11](https://hexagonmath.org/pdf/2611.01236v1#page=132) · [Theorem 19.12](https://hexagonmath.org/pdf/2611.01236v1#page=133) · [Theorem 19.13](https://hexagonmath.org/pdf/2611.01236v1#page=135)

## Checks by hand

For the slot arithmetic, use $`m=6`$ and $`x_1=12`$. The primes 5 and 7 both use $`c=1`$, in different slots. Before multiplying by $`(\log p)/X_1\le1`$, their weights in units of $`2faB^2 X_1`$ are $`6/5`$ and $`6/7`$, each at most $`2/c=2`$. A prime such as 3 uses $`c=3`$, with weight at most $`1/3`$. Putting 5 into the ordinary slot $`c=5`$ instead would require $`6\log 5/\log12\le2`$, which fails since $`5^3>12`$.

The global conclusion can fail without the first scale condition in (1). For an arithmetic example take $`m=2^{30}`$, $`f=1`$, $`a=b=2^{400}`$, $`x_1=8`$ and $`N=11`$. The second scale condition still holds: $`X_1=3\log 2<3`$ and $`B=400\log 2>200`$, while $`16X_1(1+X_1)<192`$. On $`U=\{N\}`$, the error divided by $`b`$ is $`2m\log 11>2^{31}`$; the budget divided by $`b`$ is $`B^3<400^3=64{,}000{,}000`$. The level term alone exceeds the budget. These small examples test the arithmetic hypotheses and make no assertion about constructing admissible theta data.

For the valuation convention, at $`p=5`$ a coordinate $`5^{-2}`$ in a lattice basis has valuation $`-2`$ and gauge $`25`$. It meets a lower valuation bound of $`-2`$ with equality. Using $`-2`$ as the gauge bound, or using $`5^{-2}`$ by keeping the valuation exponent's sign, would exclude that same coordinate.
