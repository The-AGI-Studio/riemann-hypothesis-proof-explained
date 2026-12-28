# Covariance of the lifts at the level prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author manuscript, 1 December 2026, Toronto. Written with AI assistance for The Million Dollar AI Studio Ltd. No human mathematician has reviewed it. This lemma reconstructs a part of Levent Alpöge’s argument developed with Claude, using the pinned proof and Vincent Liu’s *The Rhythm of Primes*, version 1.

Let $`X_j\to X_{j+1}`$ be one upper edge of the definite chain. Write $`r_j=\dim_E X_j`$, and let $`\Sigma_N`$ be the chosen reading side of the conjugate pairs over the rational prime $`N`$. In the pinned proof it is the set of non-induced places. Put $`S=\{w:w\mid\pi_N\}`$; this is the pole side, which may select the other member of a pair. Write

```math
F=\prod_{w\in\Sigma_N} E_w,\qquad
 O=\prod_{w\in\Sigma_N} O_w,\qquad
 A=O/NO\simeq\prod_{w\in\Sigma_N}\mathbb F_N .
```

Use $`|x_w|_w=N^{-v_w(x_w)}`$, with $`v_w(N)=1`$. For $`x\in F^\times`$ write $`|x|_\Sigma=\prod_w |x_w|_w`$. Let $`f`$ be a complex function of $`r_{j+1}`$-by-$`r_j`$ matrices over $`A`$. Denote its extension from the integral matrices by $`\widetilde f`$, evaluated by reduction modulo $`N`$ with value zero off the integral matrices. All matrix groups act through the specified finite adelic embeddings. [Liu, §16.2](https://hexagonmath.org/pdf/2611.01236v1#page=91) · [Local setup](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L39-L87) · [Reduction and extension](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L91-L168)

## Hypotheses

| Source condition | Where the source requires it | How it is met and what it permits |
| --- | --- | --- |
| $`N`$ is prime and completely split. The model reads exactly one degree-one place from each conjugate pair. The factorization $`N=\pi_N\bar\pi_N`$ selects the potentially different side $`S`$. | [Split-side setup and basis point](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L39-L83) | The [field and level construction](milestone-02-field-places-levels.md) supplies the splitting, uniformizer, residue field and pole side. The proof uses these exact local facts. It uses no asymptotic size from 02. Reading both sides would change the determinant norm and count a place twice. |
| The edge carries the fixed upper kernel for the tame twist and its two prescribed even ranks. Use the same finite vector $`v`$, the same Schrödinger operator and the same lift normalization before and after moving the matrices. | [Liu, Proposition 16.7, Weil action](https://hexagonmath.org/pdf/2611.01236v1#page=94) · [Pinned Schrödinger action](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L281-L310) · [Rank-character match](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L53-L60) | The even-rank identity changes the rank twist followed by the space character into the base change of the single edge character. The power of the determinant norm remains. The imported action gives both the argument of the transformed datum and its multiplier. |
| The rank-twisted base change is unramified at every place above $`N`$. The tame part is trivial at a place there and at its conjugate, since each is outside both the chosen places and $`Q`$. The splitting character is unramified there. | [Liu, Proposition 16.8](https://hexagonmath.org/pdf/2611.01236v1#page=94) · [Local unramifiedness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L39-L60) · [Integral determinant test](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L313-L329) | An integral invertible matrix has unit determinant at every reading place. This removes the character values from the integral law. It also makes the simultaneous norm-one scalar action below trivial. |
| Use right translation on forms and the standard lift equivariance with an inverse on the source. For the lattice $`L_j`$ use the point $`\delta_j=\mathrm{diag}(1,\dots,1,N)`$ at $`\Sigma_N\cap S`$ and identity at the other reading places. | [Liu, Proposition 16.1(a)](https://hexagonmath.org/pdf/2611.01236v1#page=89) · [Transport to lattice coordinates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L235-L320) | Conjugating the embedded matrices by $`\delta_j`$ keeps both actions in the lattice coordinates in which the residue datum is defined. It accounts for which side carries each inverse. |
| The row and column indicators impose integrality on every entry, and their prescribed last row or last column is the final basis vector modulo $`N`$. The integral change-of-variables law uses matrices invertible over $`O`$, so both they and their inverses preserve the integral locus. | [The two lift laws](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L294-L308) · [Entrywise comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L354-L402) | In the matrix calculation below, the row and column have the same corner. Divisibility by $`N`$ in the other entries of the distinguished row or column gives equality of the two indicators under the diagonal substitution. |
| At each $`w\mid\pi_N`$, the chosen scaling $`z_w`$ is a norm-one integral unit, supported at $`w,\bar w`$, and its action on the source space at the specified level satisfies $`Z_w^{N-1}=1`$. A ramified source is in the kernel of the sum of these powers for each $`w`$. For the vanishing assertion, at the chosen $`w`$ the target-only scaling on a particular edge must fix the chain tensor. | [Liu, Proposition 16.8](https://hexagonmath.org/pdf/2611.01236v1#page=94) · [Per-place source hypothesis](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L739-L804) · [Tensor fixation and pair regrouping](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L109-L195) | A generator of the local residue units gives this bounded-order action at the source level. The per-place averaging condition gives a difference at the very place used by the fixed tensor. The fixation is an application hypothesis. The seesaw support argument supplies it for its chosen tensor. |

## The covariance lemma

Fix an edge $`j`$ and a finite vector $`v`$ in its Weil representation. Let $`\Theta_j(\Psi)`$ lift with datum obtained by applying the local Schrödinger operator of $`\Psi`$ to $`v`$. Let $`R_i(g)`$ be right translation on the algebraic forms on $`X_i`$ by the embedding of a matrix $`g`$ supported at the split pairs. We also write $`R_i(\delta_i)`$ for right translation by the basis point. Use lattice coordinates by setting

```math
L_j(\Psi)=R_{j+1}(\delta_{j+1})\,\Theta_j(\Psi)\,R_j(\delta_j)^{-1},
 \qquad
 \rho_i(g)=R_i(\delta_i)R_i(g)R_i(\delta_i)^{-1}.
```

Use the edge character $`\nu_{j+1}`$ of $`U(1)`$ for the fixed twist. Its base change on the local ideles is $`\chi(x)=\nu_{j+1}(x/\bar x)`$. For either matrix group and an integer $`r`$, put

```math
D_r(g)=\chi(\det g)\,|\det g|_\Sigma^{-r/2}.
```

For source $`g`$ and target $`k`$, the covariance law in lattice coordinates is

```math
L_j\bigl(T\mapsto\widetilde f(k^{-1}Tg)\bigr)
  =\frac{D_{r_{j+1}}(g)}{D_{r_j}(k)}
      \,\rho_{j+1}(k)\,L_j(\widetilde f)\,\rho_j(g)^{-1}.                 \tag{1}
```

In particular the integral law and the diagonal row-to-column law of Theorem 16.4 hold, with the positive-diagonal ratio in (3) below. Every edge commutes with the scalar action at each $`w\mid\pi_N`$. If a target-only scalar on one factor fixes the tensor of a consecutive chain, that chain annihilates every source ramified at that place. The assertion includes the tensor of a chain of double lifts by regrouping.

### The determinant ratio

The normalized twisted Weil action of $`(g,k)`$ has argument $`k^{-1}Tg`$ and multiplier $`D_{r_j}(k)/D_{r_{j+1}}(g)`$. Here the target rank is used on the source matrix, and the source rank on the target matrix. The ranks enter in the action on the space of maps. At each even rank $`r`$, the base change of the rank twist inserts the factor $`\upsilon^r`$, where $`\upsilon`$ is the splitting character on the ideles of $`E`$. Passing to the space character divides by $`\upsilon^r`$, leaving $`\chi`$. This cancellation leaves the factor $`|\det|_\Sigma^{-r/2}`$ in the Schrödinger action. [Pinned action and orientation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L281-L310) · [Rank twist](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L39-L60)

Lift equivariance sends a Weil translate of the datum to right translation by $`k`$ after the lift and by $`g^{-1}`$ before it. Solving for the datum with the substituted argument gives the reciprocal of the Weil multiplier. Transport both sides by the same basis points to obtain (1).

Take integral invertible $`a,b`$ and set $`g=a,\ k=b^{-1}`$. Then $`bTa`$ is integral exactly when $`T`$ is, and its reduction is $`\bar b\,\bar T\,\bar a`$. The two determinant characters in (1) give $`1`$ by unit norms and unramifiedness. If $`f_{b,a}(T_0)=f(\bar b T_0\bar a)`$, the result is

```math
\rho_{j+1}(b)L_j(\widetilde{f_{b,a}})\rho_j(a)=L_j(\widetilde f).      \tag{2}
```

This holds for every residue function and every form in the indicated representation. It requires no source ramification. [Pinned lift computation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L235-L320)

### The two indicators

Write $`d_i=\mathrm{diag}(1,\dots,1,N^{-1})`$ in the rank of $`X_i`$, at every reading place. Let $`\Psi_{\rm row}`$ and $`\Psi_{\rm col}`$ be the row and direct-column indicators from the table. For a block matrix $`T=\begin{pmatrix}B&u\\ v_0&c\end{pmatrix}`$ at one reading place, the substituted matrix is

```math
d_{j+1}^{-1}T d_j=\begin{pmatrix} B&u/N\\ Nv_0&c\end{pmatrix}.
```

For this matrix to satisfy the row condition, $`B`$ and $`c`$ must be integral, $`u/N`$ integral, $`Nv_0`$ in $`NO_w`$, and $`c\equiv1\bmod N`$. Equivalently $`B,u,v_0,c`$ are integral with $`u`$ in $`NO_w`$ and $`c\equiv1\bmod N`$. This is the column condition on $`T`$. The same equivalence holds at each place, so $`\Psi_{\rm row}(d_{j+1}^{-1}Td_j)=\Psi_{\rm col}(T)`$. Apply (1) with the residue function defining $`\Psi_{\rm row}`$ and move the scalar and the source action to the other side:

```math
\rho_{j+1}(d_{j+1})L_j(\Psi_{\rm row})
   =\gamma_j L_j(\Psi_{\rm col})\rho_j(d_j),\qquad
 \gamma_j=\frac{D_{r_{j+1}}(d_j^{-1})}{D_{r_j}(d_{j+1}^{-1})}.        \tag{3}
```

The positive diagonals have the same determinant idele, so their values under $`\chi`$ cancel. In this normalization $`\gamma_j=N^{|\Sigma_N|(r_{j+1}-r_j)/2}`$. In particular for one reading place, $`N=5`$, and ranks $`2,4`$, (3) has scalar $`5`$. Reversing the quotient gives $`1/5`$. [Pinned row and column proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L354-L402) · [Pinned lift law and norm monotonicity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L289-L320)

### Ramification at the place used

For $`w\mid\pi_N`$, write $`Z_{w,i}`$ for translation on forms by $`z_w`$ as a scalar on $`X_i`$. The simultaneous scalars fix each linear map from $`X_i`$ to $`X_{i+1}`$. Their determinant values are units. Unramifiedness makes the two character values $`1`$, so the simultaneous Weil action fixes every datum on that edge. Lift equivariance gives $`LZ_{w,i}=Z_{w,i+1}L`$ for each individual lift $`L`$. On the other hand, acting by the target-only scalar on the datum inserts $`Z_{w,i+1}`$ just after this lift. For a tensor fixed by that action on factor $`i`$, linearity extends the insertion identity from pure tensors to the full tensor. Commuting the scalar through all earlier edges now gives $`TZ_{w,0}=T`$ for the chain operator $`T`$ with that fixed tensor. This proof also applies when the factors have been grouped into pairs.

For the chosen $`w`$, let $`Z=Z_{w,0}`$, $`s=N-1`$, and $`\sum_{k=0}^{s-1}Z^k\phi=0`$. With $`Z^s=1`$ the form

```math
\psi=-\frac1s\sum_{k=0}^{s-1}kZ^k\phi
```

belongs to the same source space. The identity
$`(1-Z)\sum_{k=0}^{s-1}kZ^k=\sum_{k=0}^{s-1}Z^k-sI`$
gives $`\phi=(1-Z)\psi`$. Conversely, the sum of translates of $`(1-Z)\psi`$ telescopes to zero. Consequently $`T\phi=T(1-Z)\psi=0`$. The witness $`\psi`$ can depend on $`w`$. This is the chain input needed when a scaling at a particular place is found to fix the data in the seesaw support argument. [Rank scalars and tensor vanishing](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/CharactersAtLevel.lean#L68-L195) · [Use in seesaw support](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/UnfoldingStages.lean#L1007-L1042)

## Worked controls

**Character on a unit.** Work at one split place over $`5`$, with ranks $`2,4`$. Use $`a=\mathrm{diag}(2,1)`$, $`b=I`$ and a character on local units induced by $`\mathbb F_5^\times`$ with $`\chi(2)=i`$. Both determinant norms are $`1`$, but the multiplier in (1) is $`i`$. To exhibit the failure of (2) in this local model, take the source and target form spaces one-dimensional with integral actions $`\chi(\det a)`$ and $`\chi(\det b)`$, and take $`L(\widetilde f)`$ to be the sum of $`f`$ over the residue matrices. A delta function at the zero matrix has lift $`1`$. Permutation of the residue matrices leaves the sum fixed and the character quotient in (1) cancels the two form actions. The left side of (2) for this $`a,b`$ is $`i`$, while the right side is $`1`$. With the trivial unit character both sides are $`1`$. This tests the unramified hypothesis in the integral law.

**Row and column.** At $`5`$, the matrix $`\begin{pmatrix}1&5\\2&1\end{pmatrix}`$ passes the column test. The substitution gives $`\begin{pmatrix}1&1\\10&1\end{pmatrix}`$, which passes the row test. Replace the entry $`5`$ by $`1`$ and both tests fail, the transformed matrix having the nonintegral entry $`1/5`$. Using the old matrix and reversing the two diagonal actions would instead create the entry $`2/5`$. The block computation applies to rectangular matrices of the actual ranks.

**Place quantifier.** In a model with two places and $`N=5`$, take $`Z_1=-1`$, $`Z_2=1`$ on a one-dimensional source. The power sum is zero at place 1 and $`4`$ at place 2. A nonzero identity map fixed by the action of place 2 survives on this source. Taking $`Z_2=-1`$ as well makes the source eligible at both places, and any operator satisfying $`TZ_2=T`$ must then be zero. Ramification somewhere cannot replace ramification at the place of tensor fixation.

## Use in the direct-lift comparison

In the pair of row 23 use the positive diagonal on the source at the reading places in $`S`$ and on the target at those outside $`S`$. The first use of (1) contributes the first edge’s $`D_{r_{2i+1}}`$ on the source diagonal over $`\Sigma_N\cap S`$, and leaves $`R_{2i+1}(\delta_{2i+1})^{-1}`$ on its output in lattice coordinates. The second use contributes the second edge’s $`D_{r_{2i+1}}`$ on the target diagonal over $`\Sigma_N\setminus S`$, and puts $`R_{2i+1}(\delta_{2i+1})`$ on its input. The middle translations cancel. The positive diagonal over the complement of the pole side combines with the final basis point to leave the inverse diagonal on the last representation. The remaining application must show which residue vectors survive on ramified sources, how the mirror datum becomes $`U_p`$ with its multiplicity and powers, and how the resulting scalar is bounded at $`N`$. [Gluing, row 23](schrodinger-gluing.md) · [Pinned pair transport and chain statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L361-L429) · [Mirror, primitive residues and direct pair](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L693-L831)
