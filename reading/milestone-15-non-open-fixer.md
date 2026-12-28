# Milestone 15. The non-open-fixer estimate

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix a subgroup $`\Gamma`$ of the finite residue group $`\bar G`$, and a chosen place
$`w\mid p_0`$. Give $`s`$ the weight $`\beta(s)=\|P^*\rho(s)P\|_{\rm HS}^2`$, where
$`\rho`$ is unitary and $`P`$ is the normalized full-operator map used in Step 16.
Put $`T=\sum_{s\in\Gamma}\beta(s)`$. Suppose the stabilizer in $`\Gamma`$ of every
nonzero frame vector at either $`w`$ or $`\bar w`$ has weight at most
$`Y=b^{-6k}T`$. Then

```math
\sum_{s\in\Gamma\, :\, s\text{ is non-open}}\beta(s)\le b^{-4}T .
```

This proves the conditional inequality in Liu 26.9(d). The hypothesis concerns
both places in one conjugate pair. If $`T=0`$, nonnegativity gives the result
directly. The proof below also gives it without dividing by $`T`$. [Liu 26.9(d)][liu26]
· [Step 16][step16] · [Audit row 19][audit].

## Positive type of the normalized weight

Use the inner product conjugate-linear in its first argument and set
$`V_a=\rho(a)PP^*\rho(a)^*`$. In the Hilbert–Schmidt space, cyclicity of trace and
unitarity give

```math
\begin{aligned}
\langle V_a,V_c\rangle_{\rm HS}
 &=\operatorname{tr}\bigl(PP^*\rho(a^{-1}c)PP^*\rho(c^{-1}a)\bigr)\\
 &=\operatorname{tr}\bigl((P^*\rho(a^{-1}c)P)(P^*\rho(a^{-1}c)P)^*\bigr)
 =\beta(a^{-1}c).
\end{aligned}
```

Thus the restriction of $`\beta`$ to any subgroup has a Gram representation.
Its values are nonnegative because they are norm squares. This argument uses
the full operator in Step 16's normalization, so the bound measures the same
mass on both sides with no additional covolume factor. [Liu 26.9(a)][liu26]
· [Formal operator identity][few] · [Formal application][moments].

## The finite estimate

Let $`F`$ have $`q`$ elements. On a finite group $`H`$ let $`\Theta\ge0`$ and
$`\Theta(a^{-1}c)=\langle u_a,u_c\rangle`$. Let $`\pi:H\to\mathrm{GL}_r(F)`$
and $`\pi^\vee(s)=\pi(s)^{-\mathsf T}`$. For $`x,z\in F^r`$, suppose the
$`\Theta`$-masses of the $`\pi^\vee`$-stabilizer of $`x`$ and the
$`\pi`$-stabilizer of $`z`$ are each at most $`Y`$.

Choose a nontrivial additive character $`\psi`$ of $`F`$. In counting measure on
$`F^r`$, let $`d_v`$ be the point indicator at $`v`$ and
$`c_v(t)=q^{-r/2}\psi(-v^{\mathsf T}t)`$. Both families are orthonormal. For the
second family, a sum of a nontrivial additive character vanishes by translation,
and multiplication by a nonzero coordinate is bijective. Form the two vectors

```math
X_0=\sum_{a\in H}d_{\pi(a)z}\otimes u_a,\qquad
X_1=\sum_{a\in H}c_{\pi^\vee(a)x}\otimes u_a.
```

In each norm square a pair $`(a,c)`$ survives precisely when $`s=a^{-1}c`$
fixes the indicated vector in its indicated action. There are $`|H|`$ pairs
for each $`s`$, so $`\|X_i\|^2\le |H|Y`$. The mixed pairing uses
$`(\pi^\vee(a)x)^{\mathsf T}\pi(c)z=x^{\mathsf T}\pi(a^{-1}c)z`$. Conjugating
the character in its first slot gives the positive sign in

```math
\langle X_1,X_0\rangle
  =|H|q^{-r/2}\sum_{s\in H}\psi(x^{\mathsf T}\pi(s)z)\Theta(s).
```

Cauchy–Schwarz now bounds the real part of the character sum by $`q^{r/2}Y`$.
The power $`r/2`$ comes from the unit norm of each normalized character on
the **ambient** $`q^r`$ points. [Liu 22.5][liu22] · [Character orthogonality
and stabilizer argument][character].

Take $`A_0,A_1`$ of size $`r\times\ell`$, and assume the two stabilizer bounds
hold for $`z=A_0v`$ and $`x=A_1y`$ for every nonzero $`v,y\in F^\ell`$.
For $`Z_s=A_1^{\mathsf T}\pi(s)A_0`$, a singular $`Z_s`$ has at least $`q`$
vectors in its left kernel, since the kernel contains the multiples of a
nonzero vector. With $`T_H=\sum_H\Theta`$, the nonnegative weights therefore give

```math
q\sum_{\det Z_s=0}\Theta(s)
\le q^{-\ell}\sum_{y,v\in F^\ell}\sum_{s\in H}
       \Theta(s)\psi(y^{\mathsf T}Z_s v).
```

Indeed for fixed $`s,y`$, the average over $`v`$ is the indicator of
$`y^{\mathsf T}Z_s=0`$. Here is the accounting after taking real parts.

| Fourier terms | Number of pairs | Contribution after multiplying by $`q^{-\ell}`$ |
| --- | ---: | ---: |
| $`y=0`$, any $`v`$ | $`q^\ell`$ | $`T_H`$ |
| $`y\ne0, v=0`$ | $`q^\ell-1`$ | $`(1-q^{-\ell})T_H`$ |
| $`y\ne0, v\ne0`$ | $`(q^\ell-1)^2`$ | At most $`q^{-\ell}(q^\ell-1)^2q^{r/2}Y`$ |

The origin belongs to the first row. Bounding the second by $`T_H`$ and the
last by $`q^{\ell+r/2}Y`$ gives

```math
q\sum_{\det Z_s=0}\Theta(s)\le 2T_H+q^{\ell+r/2}Y .
\tag{1}
```

For $`\ell=0`$ the empty determinant is 1 and the bound is vacuous. The positive
size case is Liu 22.4. [Liu 22.4][liu22] · [Formal rank-defect inequality][defect].

## The minor and the two stabilizers

The residue field at the selected $`w`$ is $`F=\mathbf F_{p_0}`$. The projection
$`\pi(s)=s_{0,w}`$ is a representation of $`\Gamma`$ on the lattice of rank
$`r=k+2n-1`$, where the frame has $`n=\varrho+1`$ vectors. Let $`e`$ be the matrix
of its first $`\ell`$ columns and $`J`$ the symmetric split Gram matrix. The
$`\ell`$-minor is the determinant of $`e^{\mathsf T}J\pi(s)e`$, because the
$`(i,j)`$-entry pairs the $`i`$-th frame vector with the image of the $`j`$-th.
Consequently $`A_0=e`$ and $`A_1=Je`$ give exactly $`Z_s`$ in (1).

| Hypothesis of (1) | Its realization inside $`\Gamma`$ | Bound |
| --- | --- | --- |
| Finite group, representation and weight | $`H=\Gamma`$, $`\pi=s_{0,w}`$, $`\Theta=\beta\vert _\Gamma`$, with the Gram identity above | $`T_H=T`$ |
| $`\pi`$ fixes $`ev`$ | The frame columns are independent, so $`ev\ne0`$ for $`v\ne0`$. This is the vector stabilizer at $`w`$. | $`Y`$ |
| $`\pi^\vee`$ fixes $`Jey`$ | The nonzero vector $`ey`$ at $`\bar w`$ corresponds to the form $`Jey`$. The conjugate component is $`J^{-1}\pi(s)^{-\mathsf T}J`$. Multiplying its fixing equation by $`J`$ gives the form stabilizer. | $`Y`$ |

Equivalently, pad $`v`$ and $`y`$ with zeros to coordinates in the whole frame.
Those padded vectors are nonzero, so the scalar $`Y`$ controls both weighted sums
with the same quantifier. The conjugate-place vector fixer is the inverse **adjoint**
in vector coordinates and the inverse **transpose** in form coordinates. [Frame
Gram and minors][frame] · [Conjugate-place action][fixer] · [Formal minor application][minor].

## The sizes and the union over minors

The required inputs are $`b\ge1000`$, $`n\le b`$, $`k\ge2000n`$, and
$`b^{10}\le p_0\le b^{11}`$. For each $`0\le\ell<n`$, square the size factor.
The rank identity gives

```math
11(2\ell+r)\le 11(k+4n-3)\le 12k ,\qquad
q^{2\ell+r}\le b^{11(2\ell+r)}\le b^{12k}.
```

The middle inequality follows from $`44n-33\le k`$, which is weaker than
$`2000n\le k`$. Take the positive square root. Since $`Y=b^{-6k}T`$, (1) now
gives at most $`3T/q\le 3b^{-10}T`$ for the mass of a defective minor.

An open element has a single chosen place witnessing nonvanishing of all
minor orders $`0,\ldots,n-1`$. The pinned definition uses `l.castSucc` to
embed the index $`\ell`$ without increasing its value. Thus order zero is
included as an empty determinant, and the determinant of the whole $`n`$-frame
is outside the test. For a non-open element the fixed $`w`$ fails to witness
openness. At least one of the tested minors at that $`w`$ therefore vanishes.
Using $`\beta\ge0`$ to sum over this union gives at most
$`3n b^{-10}T\le b^{-4}T`$, because $`3n\le3b\le b^6`$. Repeated failures of
different minors only increase the upper bound. [Admissible sizes][sizes]
· [Open definition][open] · [Formal exponent and union][union]
· [Same witness convention in the open-cell chapter][open-chapter].

## Worked controls

In $`\mathrm{GL}_2(\mathbf F_2)`$, use $`e=(1,0)^{\mathsf T}`$, let $`J`$ exchange
the coordinates and set $`\Theta=1`$, a positive-type weight. Two matrices send
$`e`$ to each of the three nonzero columns. Both stabilizers have mass 2.
The minor $`(Je)^{\mathsf T}se`$ vanishes twice, so the weighted left side of
(1) is 4. The left kernels have total size $`2\cdot2+4\cdot1=8`$.
In the Fourier calculation the axes give $`6+3`$, and the off-axis term
gives $`(2-4)/2=-1`$, also totaling 8. The right side of (1) is 20.

| Condition checked | Clean calculation | Changed condition and what it breaks |
| --- | --- | --- |
| The weight is a Gram coefficient | With $`P=(1,2)^{\mathsf T}`$ and a coordinate-swap action of order two, $`\beta(1)=25`$, $`\beta(s)=16`$, and $`\langle V_1,V_s\rangle=16`$. | Using the unsquared coefficient gives 4 in place of 16. |
| Both stabilizers use the prescribed action | In the subgroup generated by $`s=\bigl(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\bigr)`$ over $`\mathbf F_2`$, the stabilizer of $`e`$ under the direct action and of $`Je`$ under the dual action each have mass 1. | The direct action fixes $`Je`$ under both elements and gives mass 2 for the second test. |
| Orthogonality uses the average over $`v`$ | The left-kernel count and the Fourier sum both give 8. | The unnormalized sum gives 16. |
| Minor order and ambient rank have different roles | At $`n=2,k=4000,\ell=1`$, the squared exponent bound uses $`11(2\ell+r)=44055\le48000`$. | Substituting $`\ell=r=4003`$ for the column count gives 132099. |
| The test stops at order $`n-1`$ | For a frame Gram matrix $`\operatorname{diag}(1,0)`$ of size two, the tested minors are 1 and 1. | Including the full determinant returns 0. Conversely, $`\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)`$ has nonzero determinant and fails the order-one test. |
| Non-openness tests one witness for all orders | With four cases and weights $`1,2,3,4`$, let the two defect sets at $`w`$ be $`\{0,1\}`$, $`\{1,2\}`$, and let the other place fail exactly on $`\{0,2,3\}`$. Non-open mass is $`1+3=4`$, bounded by the summed defect mass $`3+5=8`$. | Treating a failure anywhere as non-openness includes all four cases, weighing 10. |

The controls use small exact calculations. The large-size inequality uses the
symbolic argument above. [Local controls][checker].

## Where Step 16 uses the bound

For the maximizing weighted fixer in Step 16, an unused chosen place exists in
the nonterminal branch. Intersecting the fixer with either stabilizer there is
exactly the fixer after adjoining the place and its vector. Maximality pays an
additional factor $`b^{6k}`$, giving the hypothesis $`Y=b^{-6k}T`$. The estimate
above supplies the $`b^{-4}`$ share in that branch. The next join still needs
the all-places terminal bound of Liu 26.9(b), including the scalar-coset count
and the off-scalar contribution, and must use the normalized full open-fixer
bound of Liu 26.9(c). The weighted recurrence is already written in Step 16.
[Fixer intersection][insert] · [Formal consumer][consumer] · [Step 16][step16].

[liu22]: https://hexagonmath.org/pdf/2611.01236v1#page=156
[liu26]: https://hexagonmath.org/pdf/2611.01236v1#page=191
[step16]: b-near-isometry-second-moment.md
[audit]: evidence.md
[open-chapter]: milestone-15-open-cell-link.md
[checker]: ../calculations/reading/check_milestone_15_non_open_fixer.py
[few]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L267-L277
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L567-L580
[character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/PositiveType.lean#L39-L136
[defect]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/PositiveType.lean#L138-L209
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Groups/BesselGroups.lean#L239-L258
[fixer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L129-L181
[minor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L330-L389
[sizes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L82-L136
[open]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L269-L276
[union]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L308-L426
[insert]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L237-L267
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L484-L513
