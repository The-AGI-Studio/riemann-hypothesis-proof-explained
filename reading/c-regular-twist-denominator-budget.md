# Regular twists and the denominator budget in Theorem C

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 2, 30 November 2026, Toronto.

Different primes may need different twists. What must be common is the upper bound on the cost at a given prime, so that the costs can be added once per prime. This chapter proves the budget from the local estimates and follows it into the determinant comparison. The [existence trace](c-regular-twist-existence-trace.md) proves the choice of an initial level place away from the coefficient prime and the elementary coprimality step. The existence of one twist at each coefficient place that controls all its first $`m`$ powers enters through the named Selmer theorem. The same [existence trace](c-regular-twist-existence-trace.md#from-a-finite-coefficient-ring-to-the-selmer-bound-for-projections) derives the passage from the specialized finite bound to the local projection hypotheses.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It works through part of Levent Alpöge’s argument developed with Claude. No human mathematician has reviewed it. Vincent Liu gives the corresponding written route in §§36 and 45 of *The Rhythm of Primes*. [Liu, §§36.1–36.2](https://hexagonmath.org/pdf/2611.01236v1#page=355) · [Liu, §45](https://hexagonmath.org/pdf/2611.01236v1#page=445)

## What a regular family supplies

Fix admissible data. Write $`x,x_1,b`$ for the three scales, $`a=xb`$, $`L=\log b`$, $`m`$ for the number of lifts, $`r`$ for the final rank, $`k=r+1-m`$ for the source rank, $`f`$ for the number of infinite places, and $`d_T`$ for the dimension of the good forms at each stage. The denominator budget is

```math
\mathcal B=\frac{faL^3}{mk}.
```

A coefficient place $`\iota`$ consists of a rational prime $`\ell`$ and a specified isomorphism $`\mathbb C\simeq\overline{\mathbb Q}_\ell`$. Use the absolute value $`|\ell|_\iota=\ell^{-1}`$. A twist is a weight-zero character with a finite tame modulus $`Q`$. A family picks a twist $`\theta_\iota`$ for each coefficient place. Within a coefficient place, use the *same* $`\theta_\iota`$ at every stage and write $`\xi_{\iota,j}=\theta_\iota^j`$. The family is regular when the following conditions hold. [Budget and regularity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L152-L234) · [Definition of the powers](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L353-L395) · [Coefficient places and heights](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L26-L51)

1. For $`1\le j\le m`$ the tame character of $`\theta_\iota^j`$ is nontrivial at every place of $`Q(\theta_\iota)`$. The modulus is the same for all these powers and its norm is prime to $`\ell`$. The construction also makes it prime to the level, though that stronger coprimality is unnecessary for this height calculation.
2. For any stage $`j`$, ramified critical pair $`p`$ and sign $`s=\pm1`$, the family $`\rho_p(\xi_{\iota,j},s)^{-1}`$ of inverse ratios of Hecke values has height at most $`x_1`$.
3. At each stage there are real bounds $`\gamma_\ell`$ with $`\sum_{\ell\in T}\gamma_\ell\le\mathcal B`$ for every finite set $`T`$ of rational primes. For every $`\iota`$ above $`\ell`$, on the $`d_T`$-dimensional range $`Z`$ of the good lift there is a single linear operator $`\Lambda`$ making the orthogonal projection of **every** form integral at $`\iota`$ and orthogonal to the false lifts integral at $`\iota`$. Its determinant satisfies $`|\det\Lambda|_\iota\ge e^{-d_T r\gamma_\ell}`$. For each main pair at stage $`j`$, the inner product of the projections of any two test forms onto its lift line has $`\iota`$-norm at most $`e^{\gamma_\ell}`$. For this last condition, the test forms are integral above $`\ell`$ and orthogonal to the corresponding false lifts.

Here a height bound $`h`$ means that there is one nonzero multiplier $`H`$ for the whole family, an archimedean logarithmic bound $`A_\infty`$ on $`|\sigma H|`$ at all conjugates, and nonnegative logarithmic allowances $`u_\ell`$ on $`|H y_\iota|_\iota`$. The condition is $`A_\infty+\sum_{\ell\in T}u_\ell\le h`$ for all finite $`T`$. Multiplying two such certificates multiplies their multipliers and adds their costs. A rational power of the norm of a modulus prime to $`\ell`$ has norm one at that place. Raising to the denominator of its exponent reduces this assertion to the integer-power case. Such a power adds zero to the local height cost. [Height multiplication and unit factors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L76-L149)

## The local allowance in logarithmic units

Let $`M=p_0p_1`$ be the principal level and $`N`$ the other level prime. Put $`t=5r`$ and $`h=r^8`$. Let $`G`$ be the order of the chosen product of finite general linear groups, $`H_o`$ the positive integer bounding the odd classes, and $`H_1`$ the number of rank-one standard classes at the chosen level. For a positive integer $`n`$, $`v_\ell(n)`$ counts the factors $`\ell`$ in $`n`$. Define

```math
\begin{aligned}
 \Pi&=\prod_{\max(b-30h^3,0)<u\le b+30h^3}u,
 & F_0&=(2b)!\Pi^{h^3},\\
 \lambda_\ell
   &=4\cdot10^6 f\frac{m}{k}\bigl(b\,v_\ell(M)+v_\ell(F_0)\bigr),\\
 e_\ell'&=(4f+3)r\,v_\ell(G)+2^{-\ell},\\
 C_0&=8ft+2+(4t+1)h^{22}+h,
 &e_\ell&=t\,v_\ell(H_o)+C_0\,v_\ell(G),\\
 \beta_\ell&=\lambda_\ell+(1+2t)e_\ell'+e_\ell+v_\ell(G),
 &\gamma_\ell&=(\beta_\ell+v_\ell(H_1))\log\ell .
\end{aligned} \tag{1}
```

The product in $`\Pi`$ is over positive integers. These are the constants that the one-place theorem supplies. The local bound for clearing the full projection uses $`\beta_\ell\log\ell`$. The bound on the inner product of two projected test forms uses $`\gamma_\ell`$, including the rank-one class-count contribution $`v_\ell(H_1)\log\ell`$. Taking the larger allowance for both bounds gives condition 3. The same nonnegative $`\gamma_\ell`$ works at every embedding over $`\ell`$ and may be used at every stage. [Crystalline defect](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/Basic.lean#L115-L129) · [Clearing constants](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TraceRelations.lean#L66-L131) · [Twist error](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean#L299-L312) · [Local existence with these bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L467-L512) · [Liu, Theorem 45.2](https://hexagonmath.org/pdf/2611.01236v1#page=446)

## Adding the costs

For every positive integer $`n`$ and finite prime set $`T`$,

```math
\sum_{\ell\in T} v_\ell(n)\log\ell
 =\log\!\left(\prod_{\ell\in T}\ell^{v_\ell(n)}\right)\le\log n.
```

The product is a divisor of $`n`$. Also $`\sum_{\ell\in T}2^{-\ell}\log\ell\le\sum_{u\ge1}u2^{-u}=2`$. To see the last equality, count $`u`$ as $`\sum_{j=1}^{u}1`$ and sum the resulting geometric tails. Thus (1) gives

```math
\begin{aligned}
 \sum_{\ell\in T}\gamma_\ell\ \le{}&
 4\cdot10^6 f(m/k)\bigl(b\log M+\log F_0\bigr)\\
 &+(1+2t)\bigl((4f+3)r\log G+2\bigr)
 +t\log H_o+C_0\log G+\log G+\log H_1 .
\end{aligned} \tag{2}
```

This sum counts a prime once even if two coefficient places above it use different twists. [Valuation sum and the geometric tail](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L61-L86) · [Liu, Lemma 45.3](https://hexagonmath.org/pdf/2611.01236v1#page=447)

Here are sufficient inequalities for comparing (2) with $`\mathcal B`$, written with their constants visible. The data give $`m^2\le4x`$, $`x^5\le r\le3x^5`$, $`1\le f\le x^{12}`$, $`\log M\le22L`$, and $`b\ge x_1^{10^6}\ge x^{10^{12}}`$. Write $`C_E=q_1d`$ for the cyclotomic conductor bound, where $`d`$ is the prime defining the quadratic field. The given estimates $`q_1\le x^{12}`$ and $`d\le P.\mathrm{constantBound}\le \log L/10^{12}`$ give $`C_E\le x^{13}`$, using $`x\ge L^{100}`$. Moreover $`L\ge e^{1000}`$ follows from $`\log L\ge10^{12}P.\mathrm{constantBound}`$ and $`P.\mathrm{constantBound}\ge64`$. In particular $`x\ge64`$, $`k,r,t\le x^6`$, and $`h\le x^{48}`$. The source bounds $`\log G\le x^{32}`$, $`\log H_1\le x^{30}`$, and $`H_o\le 2^{4(C_E+t+3)^{27}}h_E`$, where $`\log h_E\le x^{30}`$ for the class number $`h_E`$ of $`E`$. These are admissible-data or class-number inputs to the calculation. [Scales and field degree](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L50-L77) · [Field and class number](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L121-L172) · [Parameter sizes](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L55-L84) · [Level interval](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L503-L520) · [Chosen group order](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L603-L619) · [Odd-class bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L153-L171) · [Rank-one count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L211-L224)

At most $`60h^3`$ factors occur in $`\Pi`$, each at most $`b+30h^3`$. Then

```math
b\log M+\log F_0
 \le 22bL+2b\log(2b)+60h^6\log(b+30h^3)\le27bL.
```

The last two terms cost at most $`4bL`$ and $`bL`$, respectively. Indeed $`30h^3\le b`$ and $`120h^6\le b`$ follow from $`h\le x^{48}`$, $`x\ge64`$, $`b\ge x^{10^{12}}`$. We can enlarge $`27`$ to $`e^{180}`$ to compare with the bound stated in the source. Dividing the first term of (2) by $`\mathcal B`$ then gives

```math
4\cdot10^6e^{180}\frac{m^2}{xL^2}
 \le \frac{16\cdot10^6e^{180}}{L^2}<\frac12 .
```

In the last inequality use $`32\cdot10^6<e^{26}`$ and $`L\ge e^{1000}`$.

For the remaining terms, $`C_E+t+3\le x^{14}`$ gives $`\log H_o\le4x^{378}+x^{30}\le x^{2000}`$. The definition in (1) gives $`C_0\le16x^{1062}`$, so $`t\log H_o+C_0\log G\le x^{2006}+16x^{1094}\le x^{4000}`$. Likewise $`(4f+3)r\log G+2\le7x^{50}+2\le x^{999}`$. Since $`1+2t\le3x^6`$, the remainder of (2) is at most $`6x^{4000}`$. The budget satisfies $`\mathcal B\ge b/(2x^6)`$, using $`f,L\ge1`$, $`k\le x^6`$, and $`m\le2x`$. Since $`b>24x^{4006}`$, the remainder is less than $`\mathcal B/2`$. Adding proves

```math
\sum_{\ell\in T}\gamma_\ell\le\mathcal B .
```

The same estimate on the twist error alone gives $`\sum_{\ell\in T}e_\ell'\log\ell\le x^{999}\le x_1`$. The one-place inverse-ratio bound $`|\rho_p(\xi_{\iota,j},s)^{-1}|_\iota\le e^{e_\ell'\log\ell}`$ therefore has global height at most $`x_1`$, with multiplier 1. The class bounds used above remain inputs. [Formal sum and regular family](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L174-L256) · [Family assembly](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L535) · [Liu, Proposition 45.4 and proof of Theorem 36.2](https://hexagonmath.org/pdf/2611.01236v1#page=447)

## Where the budget enters the determinant comparison

At stage $`j`$ let $`Z_j(\xi)`$ be the Gram determinant of the good lift, which is the square of its volume factor, and put $`\Delta(\xi)=\det(\operatorname{pr}U_\xi|_Z)`$ for the compression of the comparison operator $`U_\xi`$ to the lift range. Write $`\rho(\xi)`$ for the ratio of the products of Hecke values in the comparison identity. That identity has the form $`Z_j(\xi)\Delta(\xi)=C_j\rho(\xi)^{d_T}`$ with $`C_j\ne0`$ and nonzero $`\rho`$. At the trivial twist $`\rho(1)=1`$. Dividing these two equalities gives

```math
\frac{Z_j(1)}{Z_j(\xi)}
   =\frac{\Delta(\xi)}{\Delta(1)}\,\rho(\xi)^{-d_T}.
 \tag{3}
```

The construction of $`U_\xi`$, including its integrality and false-lift orthogonality, is a cited input. [Comparison identity and nonzero factors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L729-L781) · [Local and conjugate bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L642-L714) · [Liu, Lemma 36.3 and Theorem 36.4](https://hexagonmath.org/pdf/2611.01236v1#page=356)

Apply condition 3 to the compressed operator after using coprimality in the local integrality statement for $`U_{\xi_{\iota,j}}`$. Write $`S=\Lambda\,\operatorname{pr}_Z U_{\xi_{\iota,j}}|_Z`$. It preserves the integral forms in $`Z`$. For a nonzero eigenvector $`u`$ with eigenvalue $`\alpha`$, the integral-gauge normalization in the cited comparison lets us scale $`u`$ to an integral vector $`v`$ such that $`\mu v`$ can be integral only when $`|\mu|_\iota\le1`$. Now $`Sv=\alpha v`$ is integral, so $`|\alpha|_\iota\le1`$. Multiplying over the eigenvalues, with multiplicity, gives $`|\det S|_\iota\le1`$. Since $`\det S=\det\Lambda\,\Delta(\xi_{\iota,j})`$, the lower bound on $`|\det\Lambda|_\iota`$ gives

```math
|\Delta(\xi_{\iota,j})|_\iota\le e^{d_T r\gamma_\ell}.
```

Take $`\Delta(1)`$ as the multiplier for the first factor of (3). With $`A=fmbL^2`$, its conjugates have absolute value at most $`e^{3d_T A}`$ by the comparison estimate at infinity. The height of that factor is consequently at most $`d_T(3A+r\mathcal B)`$.

The main-pair inner-product condition supplies one $`\mathcal B`$ in the inverse-ratio estimate for a main pair. To see where, project two test forms $`\Xi,\Xi'`$ onto a nonzero lift $`\phi_\xi`$. The inner product of their projections equals

```math
\frac{\langle\Xi,\phi_\xi\rangle\,\langle\phi_\xi,\Xi'\rangle}{\|\phi_\xi\|^2}.
```

Inverting the Hecke ratio introduces $`\|\phi_1\|^2/\|\phi_\xi\|^2`$ and a modulus-norm power. Substitute this projection identity. Choose the auxiliary ramified pair prescribed by the comparison and write $`\rho_*`$ for its nonzero ratio. Put $`J_\xi=\langle\Xi,\phi_\xi\rangle\langle\phi_\xi,\Xi'\rangle`$. The test-form bound guarantees $`J_\xi\ne0`$ by bounding its local norm below by a positive multiple of $`|\rho_*|_\iota^2`$. Apart from the modulus power, the inverse ratio is a product of four factors:

```math
\|\phi_1\|^2\ \cdot\ \frac{J_\xi}{\|\phi_\xi\|^2}\
 \cdot\ \rho_*^{-2}\ \cdot\ \frac{\rho_*^2}{J_\xi}.
```

The last factor cancels the auxiliary ratio and the pairings, leaving $`\|\phi_1\|^2/\|\phi_\xi\|^2`$. In order their height bounds are

```math
\mathcal B-\sum_\tau s_\infty(\kappa(\tau)),\qquad
 \mathcal B,\qquad
 2x_1,\qquad
 2\mathcal B+\sum_\tau s_{\rm fin}(\kappa(\tau),\tau).
```

Here $`\kappa(\tau)`$ is the weight at the infinite place $`\tau`$, $`s_\infty`$ is the logarithmic jet size, and $`s_{\rm fin}`$ is the finite prime sum at that weight. The second bound comes from condition 3 and the third from condition 2. The first and fourth are the cited untwisted-norm and test-form estimates. Adding gives $`4\mathcal B+2x_1-D_{\rm dir}\le 6\mathcal B-D_{\rm dir}`$, where $`D_{\rm dir}=\sum_\tau(s_\infty(\kappa(\tau))-s_{\rm fin}(\kappa(\tau),\tau))`$. [Untwisted norm height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L502) The source uses $`x_1\le\mathcal B`$, which follows here from $`\mathcal B\ge b/(2x^6)`$ and $`b\ge x_1^{10^6}`$, $`x_1\ge x\ge64`$. [Main-pair height and four factors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L850-L964)

The factorization for $`\rho(\xi)`$ has $`k/2`$ entries treated by the main-pair estimate and $`5m`$ treated by the general ramified-pair estimate. Their ratios are squared. The main pairs therefore cost $`k(6\mathcal B-D_{\rm dir})`$ and the ramified pairs cost $`10m x_1`$. Coprimality gives zero cost to the modulus factor. Hence (3) has height at most

```math
d_T\bigl(3A+(r+6k)\mathcal B+10m x_1-kD_{\rm dir}\bigr)
 \le d_T\bigl(faL^4/m-kD_{\rm dir}\bigr). \tag{4}
```

For the last inequality, $`k\ge r/2`$ follows from $`r\ge x^5`$ and $`m\le2x`$. Divide the three positive terms by $`kL\mathcal B=faL^4/m`$. They are at most $`12/L^2`$, $`8/L`$, and $`40/L^4`$, respectively, using $`m^2\le4x,\ x_1\le b,\ f\ge1`$. Their sum is less than 1 for $`L\ge16`$. [Counts and squared ratios](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1055-L1091) · [One-lift height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L781)

Sum (4) over the same $`m`$ powers. The factorization of the chain contributes at most $`m^2t`$ further ratios at height $`x_1`$ and a modulus-norm power. A separate completion scalar costs at most $`2m^2t x_1`$ in height. Both costs are at most $`b`$, since $`2m^2 t x_1\le8x^7x_1<b`$. Writing $`\mathrm{Main}=mkD_{\rm dir}`$, the chain-volume height is at most $`d_T(b+faL^4-\mathrm{Main})`$. The product-formula comparison then gives the inequality

```math
0\le c+2\delta+n'(2x_1^2 b^2+b)+d_T(b+faL^4-\mathrm{Main}),
```

where $`c`$ bounds the original Gram determinant, $`\delta`$ bounds the index and $`n'\le4d_T/b^2`$ is the number of forms needed to complete the basis. The completion term is at most $`d_T b`$ because $`8x_1^2+4/b\le 9x_1^2\le b`$ for $`x_1\ge64`$ and $`b\ge x_1^{10^6}`$. Using $`b\le faL^4`$ gives $`c+2\delta\ge d_T(\mathrm{Main}-3faL^4)`$. The completion, injectivity and product-formula hypotheses are those of Liu’s Theorem C and the cited formal comparison. [Chain and completion estimates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L174-L250) · [Covolume and index comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L463-L496) · [Liu, §36.4](https://hexagonmath.org/pdf/2611.01236v1#page=357)

## A calculation by hand

To isolate the units in (1), let the raw clearing exponents at 2 and 3 both be 2 and let $`H_1=2`$. Then $`\gamma_2=3\log2`$ and $`\gamma_3=2\log3`$. Their sum is $`\log72`$. With two different coefficient embeddings above 2, that same allowance covers both places. Counting it twice would give $`\log576`$, although the bound involves a single rational prime 2. Omitting the class-count factor at 2 would give allowance $`\log4`$, which fails on a line pairing with value $`1/8`$ and 2-adic norm 8. This finite model tests the arithmetic of the allowance. It makes no claim that these are the exponents of an admissible datum.

## Three arithmetic checks for the determinant argument

| Check | Calculation | Faulty variant |
| --- | --- | --- |
| Include the cost of every prime in a finite set | Take $`H=2`$, $`y_2=1/8`$, $`y_3=1/6`$, and local cost zero at other primes. Then $`\vert Hy_2\vert _2=4`$ and $`\vert Hy_3\vert _3=3`$. The exponentiated allowance, including $`H`$, is $`2\cdot4\cdot3=24`$. | Omitting the cost at 3 gives 8, which fails for this family. |
| Keep both dimension and rank | At $`\ell=2`$, take $`d_T=2`$, $`r=3`$, and $`\gamma_2=\log2`$. The matrices $`\Lambda=8I_2`$ and $`I_2/8`$ multiply to $`I_2`$. The compression determinant is $`1/64`$, of 2-adic norm $`64`$. | Omitting dimension gives a bound of 8. Omitting rank gives 4. Both are too small. |
| Use the inverse Hecke ratio | In (3), take $`C_j=4,\ \Delta(1)=2,\ \Delta(\xi)=3,\ \rho(\xi)=5,\ d_T=2`$. The two comparison identities give $`Z_j(1)=2`$ and $`Z_j(\xi)=100/3`$, so their quotient is $`3/50`$. | Using $`\rho(\xi)^{d_T}`$ in (3) gives $`75/2`$. |

The [check script](../calculations/reading/README.md) evaluates these cases using exact arithmetic. The earlier allowance example already checked that the terms at 2 and 3 are both included and that repeated embeddings over the same prime add no extra term. The first case above includes the common multiplier as well. The dimension-and-rank and inverse-ratio checks exercise two separate steps of the comparison.
