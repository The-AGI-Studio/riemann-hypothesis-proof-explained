# Short source forms and the normalization in Theorem A

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The two parts of Theorem A use one map. Part (a) bounds the squared norms of the images of a short spanning family. Part (b) bounds the cost of making families of images integral at each finite place. The scalar used for the finite correction removes the same prime gain from the complex estimate.

Working manuscript, 1 December 2026, Toronto. This chapter works out the transition from the short-basis, seesaw, local divisor and chain size results in Levent Alpöge's proof developed with Claude, using Vincent Liu's account in §§20.1 and 20.4–20.5. The table identifies the imported results. This text awaits its assigned independent reading.

## Data and choices

Use the admissible data in [milestone 02](milestone-02-field-places-levels.md). Write $`L=\log b`$, $`a=xb`$ and $`\mathcal E=faL^3`$, with $`f`$ the number of infinite places of the CM field $`E`$. Let $`X`$ be the space of all source forms on the rank-$`k`$ group $`X_0`$ at its specified level, $`S`$ its ramified subspace, $`D_X=\dim_{\mathbb C} X`$, and $`d_S=\dim_{\mathbb C} S`$. Let $`S_{\mathrm{int}}`$ consist of the elements of $`S`$ integral at every finite coefficient place. Write $`\mathcal G`$ for the finite group acting on the principal forms on $`Y_0`$ and $`e_0`$ for the central idempotent defining the good part. Write $`\iota_\vartheta`$ for the lower chain on principal forms and $`\Theta_\vartheta`$ for its restriction to the good target forms, with the appropriate terminal level and character.

| Choice or input | Scope used here | Where it enters |
| --- | --- | --- |
| Source basis at a free level | Rank $`k>0`$, $`q_1d`$ in the different, at most $`fa`$ boxes of column height below $`k`$ across the infinite places | The short-basis theorem with size parameter $`kf+fa`$. [Liu 20.1(a)][liu-short] · [Short-basis theorem][short-basis] |
| Ramification | There are $`f`$ places dividing $`\pi_N`$. Their commuting scalar translations have $`(N-1)`$-st power one on $`X`$. Each is in the standard integral group. | The difference operators preserve integrality and span $`S`$ from the smaller short family. The finite family proof also uses the rank bound from the cyclic action. [Places][places] · [Translations][scaling] · [Rank bound][rank] |
| Local errors | Use the one selected family $`e_\ell\ge0`$ of divisor errors for the entire proof. The errors vanish off the small non-split primes and $`N`$. On every finite prime set, $`\sum e_\ell\log\ell\le\mathcal E`$. | Both branches use these same errors in $`c_B`$. [Divisor chapter](composite-lift-divisibility.md) · [Fixed errors and modules][local] |
| Scaled seesaw | The nonzero scalar $`c_{\rm ss}`$ is fixed with the prescribed Bessel form and point. For each twist there is a valid chain datum $`\Psi_\vartheta`$ for all $`\phi\in S`$. | The finite branch takes each eligible datum. The complex branch takes the trivial twist and keeps the same scaled input. [Scaled seesaw](scaled-seesaw-identity.md) · [Choices and identity][seesaw] |
| Projection and target test | Lifted translation uses $`t s`$ in that order. The scaled coefficients are algebraic integers, and their conjugate complex absolute values are at most $`\lvert\mathcal G\rvert`$. At $`\iota\mid\ell`$, test every $`m`$-fold twist with $`\gcd(\ell,\operatorname{Nm}Q(\vartheta))=1`$. | One formula supplies the finite gauge estimate and the complex triangle inequality. [Finite transfer](finite-poincare-transfer.md) · [Projection][projection] · [Target test][target] |
| Trivial-twist size | For a source with conjugate pointwise squared bound $`e^{A_0}`$, the restricted upper chain has pointwise squared bound $`\exp(A_0+H-mR_*+2G+\mathcal E)`$. | The input is Theorem 20.4 in Liu. Its use here imports the weak datum, row estimates, branch restriction and comparison; we account for $`A_0`$ and all subsequent factors below. [Squared-norm calculation](theorem-a-squared-norm.md) · [Pointwise estimate][pointwise] |

Here $`H`$ is the main amount and $`R_*`$ the total prime remainder in the notation of the squared-norm chapter. Write $`U_0`$ for the non-split primes below $`x_1`$, $`U=U_0\cup\{N\}`$, and $`G=\sum_{p\in U_0}g_p\log p`$ for the sum of the divisibility gains. Since $`N\ge x_1`$, $`g_N=0`$. The symbol $`\operatorname{Nm}Q(\vartheta)`$ is the product of the norms of the places of the twist modulus. [Definitions of gains][gain] · [Liu §§20.4–20.5][liu-end]

## Why short ramified forms span

A form is $`B`$-short if its value at each finite adelic argument is integral for the Weyl lattice there at every finite coefficient place, and the squared Weyl norm of that value after **every** coefficient automorphism is at most $`B`$. Both conditions are pointwise. The source level is free, so the rational stabilizer of each class is trivial. At rank $`k`$ only height-one columns contribute below height $`k`$, at most $`a`$ at each infinite place. Each such column gives one box. The general short-basis result therefore applies with box-and-rank parameter $`kf+fa`$, basis constant $`C=6q_1d(fk)^2`$, and any threshold at least $`C^{6(kf+fa)}`$. [Shortness and integral translation][short] · [Actual source level][free] · [Box count][boxes] · [Short-basis specialization][threshold]

Take $`B=e^{\mathcal E}/4^f`$. For sufficiently large $`x`$ in the same data construction, $`\log C\le50\log x`$, using $`q_1,f\le x^{12}`$, $`k\le3x^5`$ and fixed $`d`$. The exponent in $`q_1(fk)^2`$ is at most $`46`$, so the constant factor $`54d`$ fits under $`x^4`$ eventually. Since $`k\le a`$,

```math
\log\bigl(4^f C^{6(kf+fa)}\bigr)
 \le f\log4+600fa\log x\le fa L^3=\mathcal E .
```

The last inequality follows from $`L/\log x\longrightarrow\infty`$, $`a\ge1`$, and $`x`$ sufficiently large. Thus the $`B`$-short forms span $`X`$. [Ranks, different and scale in 02](milestone-02-field-places-levels.md)

For each place $`w\mid\pi_N`$, let $`T_w`$ be right translation by the scalar generator there. Put $`A_w=\sum_{j=0}^{N-2}T_w^j`$. The ramified subspace is the intersection of the kernels of the $`A_w`$. The operator $`R=\prod_{w\mid\pi_N}(1-T_w)`$ has image $`S`$. Indeed the commuting $`T_w`$ are diagonalizable over $`\mathbb C`$ because $`T_w^{N-1}=1`$; the polynomial $`z^{N-1}-1`$ has distinct roots. On a simultaneous eigenspace, $`A_w`$ is $`N-1`$ for eigenvalue one and zero for every other eigenvalue. On just those simultaneous eigenspaces where every $`A_w`$ is zero, $`R`$ acts by a nonzero product. This proves the image statement. The eigenspace argument takes place over $`\mathbb C`$; it introduces no division into the operator applied to the integral vectors. [Finite-order action and ramified image][ramification]

Translation by $`T_w`$ preserves the Weyl lattice after moving the argument by the scalar matrix in the standard integral group. Subtraction preserves integral values. After any $`\sigma`$, each of the two terms has ordinary norm at most $`\sqrt B`$ at its argument, hence their difference has squared norm at most $`4B`$. Applying all $`f`$ factors to the shorter spanning family gives integral forms with squared bound $`4^f B=e^{\mathcal E}`$. Their span is $`R(X)=S`$.

For the family-index bound we also use the dimension estimate $`d_S\ge(1-f/(N-1))D_X`$. The single-generator kernel estimate bounds $`\dim\ker(1-T_w)`$ by $`D_X/(N-1)`$; it uses the index of the level after adjoining the scalar generator, whose order modulo the original level is $`N-1`$, and freeness of the enlarged level. The kernel of a product has dimension at most the sum of the kernel dimensions. Rank-nullity and the image statement now give the estimate. The data give $`f\le b`$ and $`b^9\le N-1`$, so $`f/(N-1)\le b^{-8}\le1/2`$ for the same sufficiently large $`x`$. Hence $`D_X\le2d_S`$. [Level index and single-generator kernel][single-kernel] · [Rank and scale][rank]

## The common map

For every translate $`s\in\mathcal G`$, put

```math
z=c_{\rm ss}^{-1}\mathcal P\phi,\qquad
 y_s=|\mathcal G|e_0s z,\qquad
 d_p=\lfloor g_p-e_p\rfloor,\quad
 c_B=\prod_{p\in U}p^{-d_p},\qquad P_s\phi=c_B y_s .
```

The scaled seesaw gives $`\iota_\vartheta z=B_{\vartheta,\Psi_\vartheta}\phi`$, with $`B`$ the restricted composite lift. Centrality gives $`P_s=sP_1`$ as maps into the principal forms. The scalar $`c_{\rm ss}`$ stays inside $`z`$ when applying an embedding or automorphism. The scalar $`c_B`$ is positive rational. It has valuation $`-d_\ell`$ at each $`\iota\mid\ell`$ with $`v_\iota(\ell)=1`$. Other primes in its product are units at that place, and $`d_\ell=0`$ off $`U`$. [Rounding and units][rounding] · [Same map and scaled seesaw][seesaw]

### Finite places and families

Fix $`\ell`$ and one place $`\iota\mid\ell`$ before choosing a family or twist. Let $`M_\iota`$ be the integral ramified module there. The divisor result gives one correcting module $`S_\iota\subseteq M_\iota`$ and integer $`j_\iota\le e_\ell D_X`$. Each finite family in $`M_\iota`$ can be carried into $`S_\iota`$ by a matrix over the valuation ring with determinant dividing $`\ell^{j_\iota}`$. The module result holds for every eligible twist and every valid datum on $`S_\iota`$. For $`\phi\in S_\iota`$, apply it to the valid seesaw datum. Its pointwise additive gauge valuation is at least $`g_\ell-e_\ell`$. After multiplication by $`c_B`$ the gauge is at most

```math
\ell^{d_\ell+e_\ell-g_\ell}\le1 .
```

This works for negative as well as positive gains minus errors.

At a terminal argument $`g`$, the value of $`\Theta_\vartheta P_s\phi`$ is

```math
\sum_{t\in\mathcal G}|\mathcal G|e_0(t)\,
      c_B(\iota_\vartheta z)\bigl(gk_\vartheta(ts)\bigr).
```

The first-block translation and its inverse are in the standard integral group. The gauge of a term's vector can therefore be read at $`gk_\vartheta(ts)`$ or at $`g`$. The number $`|\mathcal G|e_0(t)`$ is the character of the good summand of the regular representation evaluated at $`t^{-1}`$. Its eigenvalues in the trace are roots of unity, so the coefficient is an algebraic integer and has finite absolute value at most one. The ultrametric inequality keeps the sum in the unit gauge. This holds for all finite arguments and every eligible $`m`$-fold twist. In particular, at $`\ell=N`$ use the level-prime divisor calculation whenever $`\gcd(N,\operatorname{Nm}Q(\vartheta))=1`$. The target criterion puts $`P_s\phi`$ in the twisted target lattice at $`\iota`$. [Corrected finite interface](finite-poincare-interface.md) · [Finite branch][finite]

For a family of images from $`S_{\rm int}`$ at a fixed $`s`$, choose source preimages and apply its correcting matrix at $`\iota`$. Linearity moves that matrix through $`P_s`$; its determinant is the same and the corrected image vectors lie in the target lattice. This gives a local allowance $`D_Xe_\ell`$; summing with weight $`\log\ell`$ costs at most $`D_X\mathcal E\le2d_S\mathcal E`$. If the source family uses a finite set $`\Sigma`$ of translates, assign each member to one of its witnessing translates. Take block diagonal correcting matrices at each place. Their determinants multiply and their logarithmic allowances add, giving $`\#\Sigma\cdot2d_S\mathcal E`$. This is A(b). It applies to all such source preimages in $`S_{\rm int}`$. [Family index and union][index]

### The trivial twist and the complex squared norm

Let $`\phi`$ belong to the short ramified spanning set and fix any $`\sigma\in\operatorname{Aut}(\mathbb C)`$. The same scaled seesaw, at the trivial twist, bounds the squared norm of $`\sigma(\iota_1 z)(g)`$ by $`\exp(H-mR_*+2G+2\mathcal E)`$ at every $`g`$. One $`\mathcal E`$ is the squared bound on $`\phi`$ and the other is the allowance in the restricted chain estimate. The finite correcting module does not enter this use of the chain identity.

Let $`h=|\mathcal G|`$. The character estimate remains valid under $`\sigma`$, since the finite-order eigenvalues remain roots of unity. Thus the sum at each point is bounded in ordinary norm by $`h^2`$ times the common ordinary bound, from $`h`$ terms with coefficients of absolute value at most $`h`$. The squared norm costs at most $`h^4`$. At the terminal level of the trivial twist there are at most $`e^{x^{30}}`$ classes, and every inverse stabilizer weight is at most one. This is the terminal class sum after the projection. The order $`h`$ divides the chosen group order, whose logarithm is at most $`x^{32}`$. In fact $`t=5r`$, $`r\le3x^5`$, $`f\le x^{47/4}`$, and $`\log M\le22L`$ bound the logarithm by $`f(rt)^2\log M\le44550x^{31.76}`$ using $`L\le x^{1/100}`$, which is at most $`x^{32}`$ for sufficiently large $`x`$. Thus $`x^{30}+4\log h\le x^{99}`$. [Class count][classes] · [Group order][group] · [Projection estimate][projection]

For the rational normalization,

```math
\log c_B=-\sum_{p\in U}d_p\log p
 \le -G+\mathcal E+b .
```

Indeed $`d_p>g_p-e_p-1`$, and the errors contribute at most $`\mathcal E`$. The rounding cost is at most $`\sum_{p\in U}\log p\le\lceil x_1\rceil x_1+\log N\le b`$. For that last comparison, use $`x_1\ge1`$, $`x_1^{10^6}\le b`$, and $`\log N\le30mL`$ with $`m\le2\sqrt x,\ L\le x^{1/100}`$. Then $`2x_1^2\le b/2`$ eventually by the first two bounds, and $`30mL\le b/2`$ eventually because $`b`$ exceeds every fixed power of $`x`$. The gain at $`N`$ is zero, so the gain sum is $`G`$. [Logarithmic rounding][rounding] · [02 scale and level](milestone-02-field-places-levels.md)

Since $`c_B`$ is fixed by $`\sigma`$, multiplication by it adds $`2\log c_B`$ to the exponent of the squared bound. The $`+2G`$ and $`-2G`$ cancel. The exponent is at most

```math
H-mR_*+x^{99}+4\mathcal E+2b
 \le H-mR_*+faL^4 .
```

For the final inequality $`x^{99}\le b\le fa`$ and $`L\ge5`$ eventually. Then $`x^{99}+2b\le3fa`$ and $`L^4-4L^3=L^3(L-4)\ge3`$. Every short ramified spanning vector is integral at each finite place and satisfies this bound for every $`s,\sigma`$. This proves A(a) from the stated inputs. [Squaring and cancellation][complex] · [Liu, proof of A][liu-end]

## Calculations to check by hand

| Operation | Calculation | What changes if a factor is altered |
| --- | --- | --- |
| Two ramifying factors | On four points indexed by two binary coordinates, take the values $`(1,-1,-1,1)`$. Translation by either coordinate flip negates the vector. The two differences multiply every value by $`4`$, so its maximum squared value goes from $`1`$ to $`16=4^2`$. | One difference alone gives $`4`$ as the maximum square. The product is needed for the simultaneous nontrivial eigenspace. |
| Finite floor at a negative exponent | At $`5`$, take $`g_5-e_5=-3/2`$. The floor is $`-2`$, so the factor $`25`$ raises a value of valuation $`-3/2`$ to $`1/2`$. | The ceiling gives $`5`$ and leaves valuation $`-1/2`$. The gauge then exceeds one. |
| Gain cancellation in a square | Take $`g_2=5/2,\ g_3=0,\ e_2=e_3=1/4`$. The floors are $`2,-1`$, giving $`c_B=3/4`$. The gain factor is $`\exp(2G)=32`$, so the scaled square is $`32(3/4)^2=18`$. | Using one power of the scalar gives $`24`$. |
| Last absorption | Dividing by $`fa`$, the sufficient comparison at $`L=5`$ is $`4(5^3)+3=503\le625`$. | At $`L=4`$ the same sufficient bound gives $`259>256`$. |

These are finite arithmetic models of the deductions. The [checker](../calculations/reading/check_short_source_normalization.py) also tests the two cyclic operators on an eigenbasis, the eligibility test at $`N`$, and a block determinant.

[liu-short]: https://hexagonmath.org/pdf/2611.01236v1#page=136
[liu-end]: https://hexagonmath.org/pdf/2611.01236v1#page=140
[short-basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L363-L429
[short]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L146-L181
[scaling]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L662-L737
[boxes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L806-L816
[places]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L621-L628
[free]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L750-L754
[ramification]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L735-L761
[single-kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L818-L897
[rank]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L917-L959
[threshold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L962-L1011
[local]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L83
[rounding]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L87-L166
[seesaw]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L168-L225
[complex]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L227-L286
[finite]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L297-L336
[index]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L338-L379
[target]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L55-L93
[gain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L74-L139
[pointwise]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L404-L447
[projection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L475-L563
[classes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L248-L312
[group]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L605-L619
