# From glued pairs to the chain of direct lifts

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author manuscript, 1 December 2026, Toronto. Written with AI assistance for The Million Dollar AI Studio Ltd. This derivation awaits independent exact-text review. Human mathematical review remains open. The argument reconstructs a step of Levent Alpöge’s work with Claude from the pinned formal source and Vincent Liu’s *The Rhythm of Primes*, version 1.

Let $`N`$ be the level prime and $`\iota_N:\mathbb C\hookrightarrow\mathbb C_N`$ the chosen embedding into the completed algebraic closure of $`\mathbb Q_N`$. Use $`|N|_N=N^{-1}`$, and write $`|\iota_N(x)|_N`$ for the norm of a complex coefficient read through this embedding. In the actual chain there are $`m=2(\varrho+1)`$ edges $`X_j\to X_{j+1}`$. Write $`r_j=\dim_E X_j`$, $`p=m/2`$, $`P=\Sigma_N`$ for the reading places, $`S`$ for the places dividing $`\pi_N`$, and $`f=[E:\mathbb Q]/2`$. A prefix of $`q`$ glued pairs uses $`2q`$ edges.

Let $`F_j`$ be the space of forms at stage $`j`$, with action $`\rho_j`$ in the lattice coordinates used in [the one-pair derivation](glued-pair-direct-lifts.md). Fix the tame twist $`\vartheta`$, and take any finite kernel vector $`v_j`$ on each edge. Let $`D_j:F_j\to F_{j+1}`$ be the direct lift, using the datum whose last column reduces to the last basis vector. Let $`U_j`$ be the operator denoted $`U_p`$ in the one-pair derivation, here at the prime $`N`$. The power $`U_0^q`$ denotes $`q`$ compositions on the source, with $`U_0^0=I`$. Write $`G_i:F_{2i}\to F_{2i+2}`$ for glued pair $`i`$, with the vacuum projections of the same $`v_{2i}`$ and $`v_{2i+1}`$. Put

```math
T_j=D_{j-1}\cdots D_0,\qquad H_q=G_{q-1}\cdots G_0,\qquad
 T_0=H_0=I.
```

Composition is read from right to left.

## Hypotheses and where they enter

| Condition | Source | Use |
| --- | --- | --- |
| $`N=\pi_N\bar\pi_N`$ is completely split. The $`f`$ reading places are the conjugates of the places induced by $`\iota_N`$ and the CM type. Each has residue field $`\mathbb F_N`$ and uniformizer $`N`$. The set $`S`$ also chooses one place in each conjugate pair. | [02, principal primes](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level) · [02, splitting](milestone-02-field-places-levels.md#how-the-chosen-primes-split) · [Reading places](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L32-L64) · [Liu, §19.6](https://hexagonmath.org/pdf/2611.01236v1#page=132) | The residue fields give the primitive count and determinant norm. The two partitions of the places determine which positive diagonal belongs to each edge of a pair. Complete splitting and the CM type give one contribution per complex place, hence $`f`$ contributions. No estimate for the magnitude of $`N`$ is needed. |
| The upper ranks are even and $`r_j=k+j(t+1)`$ with $`t+1>0`$. The edge count is $`m=2(\varrho+1)`$. | [02, ranks and tower](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places) · [Rank order and parity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L569-L593) · [Edge count](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L885-L895) | Even ranks make the determinant normalization and its half-exponents integral. Monotonicity gives $`\vert \iota_N(\gamma_j)\vert _N\le1`$. The edge count converts the pair cost into $`mfb`$. No upper rank cap enters this estimate. |
| The fixed edge characters are unramified at both places over each reading pair. The direct and mirror data satisfy the integral and diagonal lift laws with the indicated quotient $`\gamma_j`$. | [Covariance lemma](modulo-level-lift-covariance.md) · [Lift law and ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L289-L320) · [Liu, Proposition 16.8](https://hexagonmath.org/pdf/2611.01236v1#page=94) | Integral scalars move between the two form actions. Two descriptions of the mirror give the one-edge relation for $`U_j`$. The same edge character occurs in numerator and denominator of $`\gamma_j`$. |
| At each $`w\in P`$, the source form is $`(1-\rho_0(x_w I))\psi_w`$ for a unit scalar $`x_w`$ reducing to $`1`$ away from $`w`$. Witnesses can depend on $`w`$. | [One-pair source bridge](glued-pair-direct-lifts.md#from-the-original-source-to-the-reading-side) · [Source ramification bridge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L245-L269) · [Scalar preservation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L547-L573) | The original ramified source condition supplies these witnesses by cyclic averaging. Every intermediate direct prefix and source power of $`U_0`$ carries the witnesses, allowing the next pair law to be applied at its own stage. |
| Each glued pair has the normalized one-pair identity on ramified inputs. The two complementary diagonal factors use the middle rank, with one edge character on each side. Each surviving nonzero residue column contributes once. | [One-pair derivation](glued-pair-direct-lifts.md) · [Normalized actual pair](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L323-L399) · [Primitive sum and two mirror passages](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L770-L825) | This is the input to the chain induction. In the composition, use the actual pair maps and the direct maps in their transported coordinates. The pinned specialization identifies those composites with the glued and direct chains of the given finite data. [Specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L403-L439) |
| For each edge $`1\le h\le m`$ and complex place $`\tau`$, the edge character on $`U(1)`$ has weight $`-\kappa_h(\tau)`$, with $`\kappa_h(\tau)\le 2b`$. The positive diagonals give finite unitary points with infinite component $`1`$. | [Weight inequality](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L73-L116) · [Character weight](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L331-L346) · [Chain character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L365-L380) · [Norm of a weighted character](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/AlgebraicValues.lean#L382-L389) | At a place conjugate to a positive reading diagonal the determinant has value $`N^{-1}`$. The CM-type norm formula bounds its character contribution by $`N^{2b}`$. The bound on $`\kappa_h`$ uses the base weight $`\le b`$ and $`x^{42}\le b`$, with the shifted weight $`\le\kappa+x^{42}`$ for $`h\le2m`$. |

## The operator and the accumulated coefficient

A form is called ramified here when it has the difference presentation in the table at every reading place. If a linear map $`A:F_j\to F_{j'}`$ intertwines the unit-scalar actions, then for each $`w`$

```math
A(1-\rho_j(x_wI))\psi_w=(1-\rho_{j'}(x_wI))A\psi_w.
```

Thus it carries ramified forms to ramified forms. For a direct lift, simultaneous source and target substitution by $`x_w I`$ fixes the matrix datum. The unit determinant factors in integral covariance are $`1`$, so the direct lift intertwines these scalars. For $`U_j`$, each term is a scalar multiple of the action of a product of matrices at $`P`$. The scalar matrix commutes with both matrices in the product, hence with the sum. It follows by composition that $`T_j`$ and every $`U_0^q`$ preserve the appropriate ramified subspaces. [Pinned scalar commutation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L547-L573) · [Pinned lift preservation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L608-L617)

On a ramified $`\eta\in F_j`$, the mirror after the target inverse diagonal yields both $`U_{j+1}D_j\eta`$ and $`\gamma_j D_jU_j\eta`$. Therefore

```math
U_jT_j\phi=\left(\prod_{\ell<j}\gamma_\ell\right)T_jU_0\phi
 \quad\text{for ramified }\phi\in F_0.
```

For $`j=0`$ this says $`U_0\phi=U_0\phi`$. For the step $`j\to j+1`$, apply the one-edge relation to $`T_j\phi`$, which is ramified. Then apply the prefix relation and move its scalar through $`D_j`$ by complex linearity. This includes $`\gamma_j`$ once, after the factors with $`\ell<j`$. [Pinned mirror relation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L714-L768) · [Pinned prefix induction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L847-L870)

For edge $`j`$, use the single edge character and define

```math
\Delta_{j,h}(g)=\chi_{j+1}(\det g)|\det g|_P^{-h/2},\qquad
 \gamma_j=\frac{\Delta_{j,r_{j+1}}(p_j(P))}{\Delta_{j,r_j}(p_{j+1}(P))}.
```

Here $`\chi_{j+1}`$ is the base change of the character of edge $`j+1`$, and $`p_a(B)`$ is the matrix on $`X_a`$ with positive last diagonal $`N`$ at $`B\subseteq P`$. For pair $`i`$, put

```math
A_i=\Delta_{2i,r_{2i+1}}\bigl(p_{2i}(P\cap S)\bigr),\qquad
 B_i=\Delta_{2i+1,r_{2i+1}}\bigl(p_{2i+2}(P\setminus S)\bigr),\qquad
 k_i=(N^{r_{2i+1}}-1)^f .
```

The subscript on $`A_i,B_i`$ is the pair index. The count $`k_i`$ chooses a nonzero column in each of the $`f`$ residue fields. By the one-pair law,

```math
G_i\eta=A_iB_i k_i\gamma_{2i+1}\gamma_{2i}\,D_{2i+1}D_{2i}U_{2i}\eta
```

for ramified $`\eta\in F_{2i}`$. Define

```math
C_q=\prod_{i<q}\left(A_i B_i k_i\prod_{\ell<2i+2}\gamma_\ell\right).
```

Then for every ramified source $`\phi`$,

```math
H_q\phi=C_q T_{2q} U_0^q\phi .
```

For $`q=0`$ both chain maps are the identity, $`C_0=1`$, and the operator power is zero. Suppose the formula holds at $`q`$. The vector $`T_{2q} U_0^q\phi`$ is ramified by the scalar argument. Apply the pair law to that vector and carry $`C_q`$ through by linearity. Its new $`U_{2q}`$ crosses the $`2q`$ earlier direct lifts at cost $`\prod_{\ell<2q}\gamma_\ell`$. The two new edge factors enlarge the product to $`\prod_{\ell<2q+2}\gamma_\ell`$. The source operator now acts on $`U_0^q\phi`$ and gives $`U_0^{q+1}\phi`$. Appending $`D_{2q+1}D_{2q}`$ gives $`T_{2q+2}`$. This proves the formula. For $`q=p`$, set $`c=C_p`$. Its definition uses only the fixed arithmetic setup and twist. The identity holds for every tuple of finite vectors and every ramified source form. [Liu, Theorem 16.4(e)](https://hexagonmath.org/pdf/2611.01236v1#page=92) · [Pinned chain induction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L872-L930) · [Pinned application](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L403-L439)

With two pairs the formula reads

```math
H_2\phi=(A_0B_0k_0)(A_1B_1k_1)
          \gamma_0^2\gamma_1^2\gamma_2\gamma_3\ T_4U_0^2\phi .
```

Indeed, the earlier pair supplies $`\gamma_0\gamma_1`$; the later pair supplies $`\gamma_2\gamma_3`$ and repeats $`\gamma_0\gamma_1`$ by crossing the two earlier lifts. For a larger chain, $`\gamma_\ell`$ occurs exactly $`p-\lfloor \ell/2\rfloor`$ times for $`0\le\ell<2p`$, since it occurs precisely in the pair factors with $`i\ge\lfloor\ell/2\rfloor`$.

## The size at $`N`$

For $`\gamma_j`$, both determinants equal the idele with value $`N`$ on $`P`$. Thus the character cancels. Its local absolute value product on $`P`$ is $`N^{-f}`$, giving

```math
\gamma_j=N^{f(r_{j+1}-r_j)/2},\qquad
 |\iota_N(\gamma_j)|_N=N^{-f(r_{j+1}-r_j)/2}\le1.
```

The exponent is an integer by even ranks and is nonnegative by rank order. The $`N`$-adic norm of $`k_i`$ is $`1`$, since $`N^{r_{2i+1}}-1\equiv -1\bmod N`$ for the positive middle rank. In particular the count has norm at most $`1`$. [Pinned ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L289-L293) · [Rank dependence of the norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L336-L368)

For $`\Delta_{j,h}(p_a(B))`$ the determinant-norm multiplier is $`N^{h|B|/2}`$ in $`\mathbb C`$, and has $`N`$-adic norm $`N^{-h|B|/2}\le1`$ in the even ranks used here. For the rank-zero character factor, let $`u`$ be the finite unitary determinant with reading components $`N`$ on $`B`$ and $`1`$ elsewhere in $`P`$, with its infinite component set to $`1`$. Its component at the place of the CM embedding $`\iota_N\circ\Phi_\tau`$ is $`N^{-1}`$ when the conjugate reading place $`w_\tau`$ belongs to $`B`$, by the unitary inverse relation. It is $`1`$ otherwise. The character on $`U(1)`$ has weight $`-\kappa_{j+1}(\tau)`$; the norm formula uses the negative of that weight. The factor for $`\tau`$ is therefore $`N^{\kappa_{j+1}(\tau)}\le N^{2b}`$ when $`w_\tau\in B`$, and $`1`$ otherwise. Consequently

```math
|\iota_N(\Delta_{j,h}(p_a(B)))|_N
   \le \prod_\tau
      \begin{cases}
       N^{2b},&w_\tau\in B,\\
       1,&w_\tau\notin B .
      \end{cases}
```

In $`A_i`$ the set is $`P\cap S`$ and the weight is that of edge $`2i+1`$. In $`B_i`$ the set is $`P\setminus S`$ and the weight is that of edge $`2i+2`$. Since $`i<p`$, both edge indices are $`\le m\le2m`$. Each $`w_\tau`$ lies in exactly one set, including the cases where either set is empty. Multiplying the two products gives at most $`N^{2fb}`$ per pair. All the repeated commutation factors and all the counts have norm at most $`1`$. Hence

```math
|\iota_N(c)|_N\le (N^{2fb})^p=N^{mfb}.
```

These are coefficient estimates in the fixed embedding. The source-lattice colength, the gauge of $`U_0^p\phi`$ and the direct lifts, and the transfer into the Poincaré image require separate arguments. [Pinned determinant estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L53-L94) · [Complementary supports](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L323-L342) · [Liu, §19.6, proof of Theorem 19.12(b)](https://hexagonmath.org/pdf/2611.01236v1#page=134)

## An arithmetic check with two pairs

For the commutation check, use $`N=5`$, one reading place and ranks $`2,4,6,8,10`$, so the four $`\gamma_j`$ are $`5`$. Strip the common factors $`A_iB_i k_i`$ to inspect the operator and the commutation factors separately. On a two-coordinate model, identify each direct map with the identity and set $`U_j=5^j\operatorname{diag}(2,3)`$. This realizes the one-edge commutation law. For $`\phi=(1,1)`$, the empty composition gives $`(1,1)`$. The initial pair gives $`5^2(2,3)`$; the next pair acts by $`5^2U_2`$ on this output. The result is $`5^6(4,9)=(62\,500,140\,625)`$. Using each edge factor just once gives $`5^4(4,9)=(2\,500,5\,625)`$. Keeping the right scalar but using $`U_0^1`$ gives $`(31\,250,46\,875)`$, and using $`U_0^4`$ gives $`(250\,000,1\,265\,625)`$.

For the exponent of the bound, use two reading places, two pairs, $`b=1`$ and complementary singleton sets. In the product of local character bounds, the four assigned places contribute exponent $`2`$ each. This gives $`5^8=390\,625`$, with $`mfb=4\cdot2\cdot1=8`$. An extra assignment of one place to both sets would give $`5^{10}=9\,765\,625`$ in this bound calculation. These two checks exercise the prefix formula and the count of character contributions.
