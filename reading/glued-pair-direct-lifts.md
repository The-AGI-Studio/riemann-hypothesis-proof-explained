# From one glued pair to two direct lifts

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author manuscript, 1 December 2026, Toronto. Written with AI assistance for The Million Dollar AI Studio Ltd. No human mathematician has reviewed this chapter. It reconstructs a step of Levent Alpöge’s argument developed with Claude, using the pinned formal development and Vincent Liu’s *The Rhythm of Primes*, version 1.

Fix an upper pair $`X_j\to X_{j+1}\to X_{j+2}`$, where $`j=2i`$. Put $`r_a=\dim_E X_a`$. Let $`P=\Sigma_N`$ be the reading side above $`N`$, $`S`$ the places dividing $`\pi_N`$, $`F=\prod_{w\in P}E_w`$, $`O=\prod_{w\in P}O_w`$, and $`A=O/NO\simeq\prod_{w\in P}\mathbb F_N`$. The two choices $`P,S`$ can differ. Zero extension applies to the normalized residue functions $`C_a,I_y,J_y`$ and the row indicators. Evaluate them by reduction to $`A`$ on integral matrices and set their value to zero elsewhere. In the original coordinates, the transported kernels evaluate these functions after diagonal multiplication, so their support can include nonintegral matrices. Write $`L_a(f)`$ for the lift by a normalized residue function with the fixed finite kernel vector on edge $`a`$, and $`\rho_a`$ for the action on forms in the same $`L_a`$-lattice basis. The notation $`L_a(f)`$ denotes a map on forms. The lattice itself only enters through its basis point $`\delta_a`$, which is specified below.

## Hypotheses

| Condition used | Where it enters in the source | How it is supplied here |
| --- | --- | --- |
| $`N`$ is a completely split rational prime, $`N=\pi_N\bar\pi_N`$, and each of $`P,S`$ contains one place from each of the $`f`$ conjugate pairs. Each $`E_w`$ has uniformizer $`N`$ and residue field of size $`N`$. The two spaces at each edge have the even ranks of the upper chain. | [Split setup](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L41-L87) · [Rank-character match](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L39-L60) | The [02 construction of $`N`$ and $`\pi_N`$](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level) and [split-place count](milestone-02-field-places-levels.md#how-the-chosen-primes-split) give the residue ring and the two halves. The [02 ranks and tower](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places) give the upper ranks and $`f`$. The even ranks enter the character normalization. The inputs from 02 are structural. |
| Use the same tame twist and two finite Weil vectors throughout. The edge base changes are unramified at $`N`$ and its conjugate places. | [Liu, Proposition 16.8](https://hexagonmath.org/pdf/2611.01236v1#page=94) · [Integral and diagonal lift laws](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L273-L320) | The covariance lemma uses the tame and splitting characters with this unramifiedness. We import its two linear lift laws, with no unit character factor for integral invertibles and a fixed $`\gamma_a`$ for each diagonal passage. |
| First project each finite vector onto the vacuum at all places above $`N`$. In the gluing sum use the pole shift in the first last column at the places in $`S`$ and the conjugate shift in the second last row at their conjugates. | [Projection and shifts](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L113-L128) · [Two-vector tensor statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L512-L532) · [Schrödinger gluing](schrodinger-gluing.md#lemma) | The same set of places enters both projections. The named gluing lemma turns the differently supported shifts into a sum over reading residues with first kernel $`I_y`$ and second kernel $`J_y`$ at the shifted arguments below. It supplies the sign and the coefficient one of each residue term. |
| In lattice coordinates, $`\delta_a`$ reads as the positive last diagonal $`N`$ at $`P\cap S`$ and the identity elsewhere in $`P`$. Transport uses the source positive diagonal on $`P\cap S`$ and the terminal positive diagonal on $`P\setminus S`$. | [Basis points and action](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L65-L87) · [Covariance and pair transport](modulo-level-lift-covariance.md) · [Pinned transport](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L323-L329) | Apply the two normalized lift laws to the transported gluing sum. These diagonals give the two edge character values and leave the inverse full diagonal at the terminal space. |
| For every $`w\in P`$, $`\phi=\psi_w-\rho_j(x_w I)\psi_w`$ for a unit $`x_w\in O^\times`$ reducing to $`1`$ at every other reading place. At $`j=0`$ the source level gives $`Z_u^{N-1}=1`$ and the ramified source gives the zero power sum at each $`u\in S`$. | [Cyclic source condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L735-L804) · [Source-level bridge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L245-L269) · [Scalar preservation and vanishing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L608-L651) | The argument below derives the per-place differences at stage zero. At later stages they are a premise. The first direct lift preserves the differences. They kill each first-kernel column zero at a reading place and each mirror fibre with corner zero at a reading place. |
| $`\psi_N(c)=\psi_0(-c/N)`$, using the integral self-dual character $`\psi_0`$ and the pinned residue lift. Each residue invertible matrix lifts to an integral invertible matrix. | [Reduction, sign and row-column lifts](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L127-L202) | Any matrix with the specified reduction is invertible over $`O`$ when its determinant reduces to a unit in every factor. Use the same choice of integral lifts in the row and column descriptions of $`U_p`$. The prescribed negative character is used in both. |

## The identity

Let $`C_a`$ be the direct datum on edge $`a`$, the indicator that the last column reduces to the last basis vector. In $`\rho_a`$, let $`U_a`$ denote the operator called $`U_p`$ at the level prime $`N`$. For $`B\subset P`$, put $`p_a(B)=\operatorname{diag}(1,\dots,1,N)`$ at $`B`$ and $`1`$ elsewhere, and write $`d_a=p_a(P)^{-1}`$. Use the character of each edge separately:

```math
D_{a,r}(g)=\chi_{a+1}(\det g)\,|\det g|_P^{-r/2},\qquad
 \gamma_a=\frac{D_{a,r_{a+1}}(p_a(P))}
                 {D_{a,r_a}(p_{a+1}(P))}.
```

Here $`\chi_{a+1}`$ is the base change of the single edge character for $`X_a\to X_{a+1}`$. To form the actual glued pair $`\mathcal G_j`$, project each finite vector onto the vacuum at all places above $`N`$. For each $`y`$ on $`S`$ modulo $`N`$, the paired Heisenberg translations subtract the last column $`y/N`$ supported on $`S`$ and the last row $`\bar y^{\mathsf T}/N`$ supported on the conjugate places. In reading coordinates, the imported tensor statement expresses this sum using the kernels

```math
I_y\bigl(Tp_j(P\cap S)\bigr),\qquad
 J_y\bigl(p_{j+2}(P\setminus S)R\bigr),
```

where the index $`y`$ in these two kernels is read in $`A^{r_{j+1}}`$. Their normalized functions test integrality on the displayed arguments. For a ramified input, this gives

```math
\begin{aligned}
 \mathcal G_j\phi
 &= A_j B_j\, (N^{r_{j+1}}-1)^f\,\gamma_{j+1}\gamma_j\,
      L_{j+1}(C_{j+1}) L_j(C_j)\,U_j\phi,\\
 A_j&=D_{j,r_{j+1}}\bigl(p_j(P\cap S)\bigr),\\
 B_j&=D_{j+1,r_{j+1}}\bigl(p_{j+2}(P\setminus S)\bigr).
\end{aligned}
```

The scalar and $`U_j`$ use the same lift and character normalization as the actual glued tensor. In particular the terminal inverse diagonal is consumed by the mirror calculation. After this passage the sole exterior form action is $`U_j`$ on the original input. [Liu, Theorem 16.4(c)–(d)](https://hexagonmath.org/pdf/2611.01236v1#page=92) · [Liu, Proposition 19.11(c)](https://hexagonmath.org/pdf/2611.01236v1#page=133) · [Liu, Theorem 19.12(b)](https://hexagonmath.org/pdf/2611.01236v1#page=134) · [Pinned normalization and direct pair](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L799-L825)

### From the original source to the reading side

At each $`w\in P`$, exactly one of $`w,\bar w`$ is in $`S`$; call it $`u`$. The source condition at $`u`$ is $`\sum_{k=0}^{N-2}Z_u^k\phi=0`$, where $`Z_u`$ is right translation by the chosen norm-one scaling $`z_u`$. On the source level $`Z_u^{N-1}=1`$. With $`s=N-1`$, put $`\psi=-s^{-1}\sum_{k=0}^{s-1}kZ_u^k\phi`$. Multiplying by $`1-Z_u`$ gives $`\phi`$, since $`(1-Z_u)\sum kZ_u^k=\sum Z_u^k-sI`$. The norm-one relation makes $`z_u`$ and its inverse integral on the pair. Its component on the reading side is therefore a unit $`x_w`$, at $`w`$ whether $`u=w`$ or $`u=\bar w`$. The components on the other reading pairs are $`1`$. The split embedding takes the scalar read this way to the original norm-one scalar. Conjugation by $`\delta_0`$ fixes it. This gives the required difference in $`\rho_0`$ at the selected $`w`$. [Powers and differences on the source](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L735-L804) · [Scalar in split coordinates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L210-L233) · [Source-level bridge](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L245-L269)

For any residue datum $`f`$, simultaneous scalar substitution in the integral covariance law leaves the matrix argument fixed, so $`L_a(f)\rho_a(xI)=\rho_{a+1}(xI)L_a(f)`$. Thus $`L_a(f)`$ carries a ramified difference at $`w`$ to a ramified difference at $`w`$. Also, if $`f(\bar x T)=f(T)`$ for every such residue scalar, the same law with target substitution equal to the identity gives $`L_a(f)\rho_a(xI)=L_a(f)`$. In that case the lift of the difference is zero. We apply these two deductions to different pieces of the residue data. [Scalar preservation and vanishing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L611-L651)

### Which terms survive the gluing sum

Write $`I_y(T)=\mathbf1_{\operatorname{col}_{\rm last}T=y}`$ in residue coordinates and $`J_y(R)=\psi_N(\operatorname{row}_{\rm last}(R)\,y)`$. The normalized gluing sum on $`\phi`$ is $`\sum_{y\in A^{r_{j+1}}}L_{j+1}(J_y)L_j(I_y)\phi`$. If $`y`$ is zero at any $`w`$, multiplication by a unit supported at $`w`$ fixes $`y`$, and $`I_y`$ is invariant under that scalar substitution. The first lift of the term is zero by the difference at $`w`$.

At each place a nonzero column can be completed to a basis. For $`y`$ nonzero at every reading place, assemble these bases into a residue matrix with last column $`y`$ and lift it to $`k\in\mathrm{GL}_{r_{j+1}}(O)`$. Put $`e=e_{\rm last}`$, so that $`\bar k e=y`$. The two applications of integral covariance give

```math
L_j(I_y)=\rho_{j+1}(k)L_j(I_e),
 \qquad
 L_{j+1}(J_y)\rho_{j+1}(k)=L_{j+1}(J_e).
```

For the first equation, $`\bar k^{-1}T`$ has last column $`e`$ exactly when $`T`$ has last column $`y`$. For the second, $`\operatorname{row}_{\rm last}(R\bar k)e=\operatorname{row}_{\rm last}(R)y`$. The middle action cancels. Thus the normalized sum is $`(N^{r_{j+1}}-1)^f L_{j+1}(J_e)L_j(C_j)\phi`$. Here $`J_e`$ is the mirror datum. At each place all $`N^{r_{j+1}}-1`$ nonzero columns participate, including those whose last entry is zero. [Primitive transitivity and cancellation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L589-L600) · [Integral transport of each datum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L653-L685) · [Primitive sum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L770-L797)

### How the mirror gives the operator on the source

On a ramified input, sort the mirror by the corner $`c`$ of a residue matrix. If $`c`$ is zero at any $`w`$, that corner fibre is invariant under the scalars at $`w`$ and has zero lift. Hence the mirror can be restricted to the unit corners. Now define

```math
U_a=\rho_a(d_a)\sum_{y\in A^{r_a},\ y_{\rm last}\in A^\times}
            \psi_N(y_{\rm last})\,\rho_a(k_y).
```

Here $`\bar k_y`$ has last column $`y`$ and last row $`y^{\mathsf T}`$. Such a matrix is obtained by multiplying the identity with last column replaced by $`y`$ by the identity with last row replaced by $`y_{\rm last}^{-1}y^{\mathsf T}`$. Their determinants are $`y_{\rm last}`$ and $`1`$. The second matrix fixes the last basis column, and the last row of the first is $`y_{\rm last}e^{\mathsf T}`$. This proves both claims about the product. Use integral lifts as specified in the hypothesis table. [Pinned row-column matrices and operator](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L145-L202)

On one edge $`a`$, sorting the unit-corner mirror by its last column gives $`L_a(I_y)=\rho_{a+1}(k_y)L_a(C_a)`$. After the terminal inverse diagonal and summation with weights $`\psi_N(y_{\rm last})`$, this is $`U_{a+1}L_a(C_a)`$. Sorting instead by its last row $`y^{\mathsf T}`$ gives $`L_a(\text{last row }e^{\mathsf T})\rho_a(k_y)`$ for the lift of that fibre, since $`e^{\mathsf T}\bar k_y=y^{\mathsf T}`$. The row-to-column law turns the terminal inverse diagonal into $`\gamma_a`$ times the direct lift followed on its input side by $`\rho_a(d_a)`$. The two sums therefore read, on any ramified $`\eta`$,

```math
\rho_{a+1}(d_{a+1})L_a(J_e)\eta
   =U_{a+1}L_a(C_a)\eta
   =\gamma_a L_a(C_a)U_a\eta .
```

First use the formula on edge $`j+1`$, with $`\eta=L_j(C_j)\phi`$, which is ramified by scalar preservation. Then use the commutation on edge $`j`$, with $`\eta=\phi`$. This yields $`\gamma_{j+1}\gamma_j L_{j+1}(C_{j+1})L_j(C_j)U_j\phi`$ times the primitive count. The two diagonal passages move the same operator. [Unit corner, mirror on each side and commutation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L693-L768)

### Restoring the two character values

Let $`R_a`$ be right translation before conjugation by $`\delta_a`$. For each residue term, covariance applied to the source positive diagonal on $`P\cap S`$ in the first kernel gives $`A_j R_{j+1}(\delta_{j+1})^{-1}L_j(I_y)`$. The corresponding source action $`R_j(\delta_j)^{-1}`$ is already the one in the definition of $`L_j`$. In the second kernel the positive diagonal $`p_{j+2}(P\setminus S)`$ multiplies the matrix on the left. In the lift covariance substitution $`k^{-1}Tg`$ this uses $`k=p_{j+2}(P\setminus S)^{-1}`$. The denominator at that inverse diagonal becomes the positive character value $`B_j`$. The second kernel is therefore

```math
B_j\,\rho_{j+2}(d_{j+2})\,L_{j+1}(J_y)\,R_{j+1}(\delta_{j+1}).
```

Indeed, the complement’s inverse diagonal times the inverse of $`\delta_{j+2}`$ is the full inverse diagonal. It commutes with $`\delta_{j+2}`$ and so has the displayed action in lattice coordinates. The middle translations cancel, leaving $`A_j B_j`$ times the terminal inverse diagonal applied to the normalized sum. Substituting the calculation above gives the identity. [Two character values and actual glued lift](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L323-L329) · [Pair normalization, including the outer actions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L349-L399)

## Worked controls

At $`N=5`$ with one reading place and middle rank $`2`$, the gluing sum has $`25-1=24`$ primitive columns. Only $`5\cdot4=20`$ have unit last entry. For example, $`(1,0)^{\mathsf T}`$ is primitive and is reached by interchanging the two basis columns. In the separate $`U_p`$ sum the last entry must be a unit. For the orientation check use $`T=\left(\begin{smallmatrix}1&5\\2&1\end{smallmatrix}\right)`$. It satisfies the direct column test and $`d^{-1}Td=\left(\begin{smallmatrix}1&1\\10&1\end{smallmatrix}\right)`$ satisfies the last-row test. Reversal produces $`2/5`$ in the last row and fails integrality.

For the support check, take the reading place in $`P\cap S`$ and use a rank-two matrix test. The raw $`T=\operatorname{diag}(1,1/5)`$ is nonintegral. After right multiplication by $`\operatorname{diag}(1,5)`$, its last column is $`e=(0,1)^{\mathsf T}`$ and the matrix is integral, so the transported $`I_e`$ has value $`1`$. The same normalized function applied directly to $`T`$ is zero. Filtering the raw argument before multiplication therefore deletes a term of the glued kernel.

For a scalar bookkeeping check, choose the two nontrivial gluing values $`2,3`$ and two distinct passage factors $`5,25`$ as test inputs. A rank-one model of the source action sends units to their quadratic character modulo $`5`$ and sends $`5`$ to $`1`$. If $`\zeta=\exp(-2\pi i/5)`$, the displayed formula for $`U_a`$ evaluates there to $`\tau=\zeta-\zeta^2-\zeta^3+\zeta^4`$, with $`\tau^2=5`$. This gives a nontrivial single application without requiring an automorphic example. Normalize the two test direct maps to act as the identity. With 24 terms the coefficient on the test input is $`18{,}000\tau`$. Replacing 24 by 20 gives $`15{,}000\tau`$; omitting the first or second gluing value gives $`9{,}000\tau`$ or $`6{,}000\tau`$. Omitting the first or second passage factor gives $`3{,}600\tau`$ or $`720\tau`$. Omitting $`U_a`$ gives $`18{,}000`$, and applying it twice gives $`90{,}000`$. These are arithmetic probes of the formula with supplied test coefficients. The automorphic input and the matching normalization are checked through the declaration map above.

This calculation is for one pair on a ramified input. Iterating it requires the ramification and commutation properties through the full chain, followed by the accumulated scalar and the $`N`$-adic lattice calculation. Those deductions are still owed. [Pinned chain statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L403-L429)
