# Unfolding the amplitude blocks and bounding the identity defect in B

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 3, 30 November 2026, Toronto.

The Gram estimate uses a finite-dimensional complex inner-product target and the full amplitude-block formula. In the Poincaré application the lattice stabilizer and the lift of each finite reduction identify those blocks. The scalar-coset condition permits the replacement by remaining terms before their moments are estimated. First, unfolding its Petersson product gives an explicit sum of Bessel amplitudes in every finite-level block. Second, comparison with the exact Bessel-subgroup action turns a second-moment bound for the remaining rational terms into

```math
\|P^*P-I\|_{\mathrm{HS}}^2\le b^{-12}D_X.
```

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It covers one estimate in Levent Alpöge's argument developed with Claude. No human mathematician has reviewed it.

## Statement

Let $`S`$ be admissible filling data, let

```math
{\cal S}=\mathbb C^{C\times I},\qquad D_X=\dim{\cal S},
```

where $`C`$ is the finite set of definite classes and $`I`$ indexes the Bessel function at the infinite places. Let $`\bar G`$ be the product of the general linear groups at the chosen residue places over the two level primes. Let $`T`$ be a finite-dimensional complex inner-product space with a representation $`\rho`$ of $`\bar G`$. In the Poincaré application $`T`$ is the space of principal-level forms of the fitting type and $`\rho`$ is its unitary level action. The filling is for a CM field $`E`$ containing a primitive $`5040`$-th root of unity.

Admissibility means that the source level pulls back from $`K(M)`$, reduction from the lattice stabilizer is onto, and the source’s bounds hold on the generator of the different, the real parameters, the auxiliary level, both moment ratios, the coordinate count, the relative index and the scaled Siegel constant. The table identifies these bounds. Write $`f`$ for the number of infinite places of $`E`$ and $`k`$ for the filling’s weight parameter. The filling gives $`f`$ chosen places above each level prime, $`b\ge1000`$ and $`kf\ge40`$.

For the Poincaré application put

```math
P=(\operatorname{vol}J\cdot\nu)^{-1/2}{\cal P}:{\cal S}\longrightarrow T,
```

where $`J`$ is the principal level of positive volume, $`\nu>0`$ is the common covolume of the rational unipotent group at a class, and $`{\cal P}`$ is the fitted Poincaré map. In unfolding, $`s`$ acts by a standard-level representative with reduction $`s`$ at the chosen places.

For $`s\in\bar G`$, classes $`c,c'`$, and Bessel coordinates $`i,j`$, define

```math
A(c,s,c')_{ij}
 =\sum_{\gamma\in{\cal T}(c,s,c')}
   \int \beta_c(y)\beta_{c'}(\gamma^{-1}y)
       W_i(y)\overline{W_j(\gamma^{-1}y)}\,dy. \tag{1}
```

Here $`{\cal T}(c,s,c')`$ consists of rational $`\gamma`$ for which $`h_c^{-1}\gamma h_{c'}`$ lies in the filling’s lattice stabilizer $`K`$ and has reduction $`s`$. The functions $`\beta_c`$ are the class cutoffs. Then

```math
\big\langle \rho(s)P e_{(c',j)},P e_{(c,i)}\big\rangle
 =\nu^{-1}A(c,s,c')_{ij}. \tag{2}
```

Let $`R_0`$ be the Bessel subgroup and $`\bar R_0`$ its image in $`\bar G`$. Define $`r_\psi(s)`$ by the same block formula as (2), with the sum restricted to $`\gamma\in R_0`$. For $`s\notin\bar R_0`$, it is zero. For $`s\in\bar R_0`$, it is unitary and

```math
P_{st}=P_s r_\psi(t),\qquad
 P_s=P^*\rho(s)P,\quad t\in\bar R_0. \tag{3}
```

The general formal assertion takes a linear $`P`$ satisfying (2) for every block. Section 1 obtains (2) for the Poincaré map. For either fixed level-prime component, relabelled $`1`$ below, the estimate for the terms off the Bessel subgroup is

```math
\sum_{\substack{s\in\bar G\\
       \exists t\in\bar R_0:\ s_1=t_1}}
 \|P_s-r_\psi(s)\|_{\mathrm{HS}}^2
 \le b^{-12}{\cal D}_{\rm id},\qquad
 {\cal D}_{\rm id}=\#\bar R_0\,D_X. \tag{4}
```

Then

```math
\boxed{\ \|P^*P-I\|_{\mathrm{HS}}^2\le b^{-12}D_X.\ } \tag{5}
```

Equation (2), the finite-dimensional passage from (4) to (5), and the arithmetic inside the proof of (4) are derived below. The analytic estimates of the remaining rational orbits that enter (4) remain cited inputs. [Unfolded Poincaré map](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L150-L178) · [Moment and identity-defect statements](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L404-L507) · [Liu, Theorem 22.6 and its dependency list](https://hexagonmath.org/pdf/2611.01236v1#page=157)

| Hypothesis | Formal source | Where it enters here | What fails without it |
| --- | --- | --- | --- |
| CM field with a primitive $`5040`$-th root, and a filling of the source shape | [Ambient data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L68-L69) · [`Filling`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L58-L142) · [Defect theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L480-L482) | Statement, first two paragraphs | The cited rational-term classification and Bessel estimates use this field and filling. |
| Source level pulled back from $`K(M)`$, and surjective reduction from its lattice stabilizer | [`sourceLevel_eq`, `reduction_surjective`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L501-L505) | Statement, admissibility paragraph | The level comparison and representatives used to label the blocks require these conditions. |
| Bounds $`\lvert\varpi\rvert_v\le b`$, $`1\le\lvert\kappa_v\rvert\le b^{23}`$, and $`N\le b^{60(\varrho+1)}`$ | [`norm_deltaE_le`, `one_le_abs_realM`, `abs_realM_le`, `N_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L506-L513) | Statement, admissibility paragraph | The cited filling estimates use this size regime. |
| Lower and upper bounds on the main-to-identity moments | [`mul_identitySecondMoment_le`, `mainSecondMoment_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L514-L519) | Statement, admissibility paragraph, and §3 (12) | They are part of the admissible filling. The upper bound cancels the level-prime factor in (13). |
| Bessel coordinate cap, relative index lower bound and scaled Siegel constant bound | [`card_besselCoord_le`, `le_relIndex`, `scaledSiegelConst_le`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L520-L534) | Statement, admissibility paragraph | These are standing hypotheses of the imported filling estimates. |
| Finite-dimensional complex inner-product target, representation $`\rho`$, linear $`P`$ and full amplitude blocks | [Ambient target](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L68-L69) · [`HasAmplitudeBlocks` and finite dimension](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L92-L99) · [`hP`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L480-L482) | Statement through (2), and §1 | Without the blocks the analytic moment need not bound this map’s Gram defect. Rescaling the map changes the defect. |
| For unfolding, a fitting space and a standard-level representative with the given reduction. The principal level has positive volume and the common covolume $`\nu`$ is positive. | [`X`, `k`, `hs`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L725-L745) · [Positive scale and specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L141-L178) | Statement, normalization and (1)–(2), and §1 | Unfolding would lack its identification with these amplitudes or the scale in (2). |
| For (4), agreement at one of the two level-prime components, giving scalar-coset avoidance and a positive common meeting bound | [`i : Fin 2`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L446-L454) · [Scalar avoidance and link bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L644-L683) | Statement (4) and §3 before (11) | Scalar terms may survive and the link bound can change. |
| For the cut expansion, $`C\ge0`$ and the nonzero-discriminant link moment at most $`C\nu^2`$ | [`hC`, `h_links`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L559-L564) · [`hw`, `h_linkMoment`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L676-L687) | §3, link estimate and cut moment | These bound the within-link contribution after division by $`\nu^2`$. The other pairs have a separate error bound. |

## 1. Unfolding one matrix block

Start with the unscaled Poincaré map. Use the absolutely convergent Petersson unfolding stated in the source. It replaces the quotient integral against one Poincaré series by a sum of real-group integrals at the finite classes. Splitting the other series by the classes $`c'`$ and the rational points $`\gamma`$ gives

```math
\big\langle\rho(s){\cal P}e_{(c',j)},
                    {\cal P}e_{(c,i)}\big\rangle
 =\operatorname{vol}(J)\,A(c,s,c')_{ij}. \tag{6}
```

The finite-level membership condition in this unfolding is precisely

```math
h_c^{-1}\gamma h_{c'}\in K,\qquad
 \operatorname{red}(h_c^{-1}\gamma h_{c'})=s.
```

That is the definition of $`{\cal T}(c,s,c')`$. Absolute convergence permits the sum over $`\gamma`$ to pass through the real integral, producing (1). [Terms over a block and interchange of sum and integral](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L683-L732) · [Petersson unfolding](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L734-L809)

Write $`\lambda=(\operatorname{vol}J\cdot\nu)^{-1/2}`$, so $`P=\lambda{\cal P}`$. The scalar is positive and real. Sesquilinearity and (6) give

```math
\begin{aligned}
 \big\langle\rho(s)P e_{(c',j)},P e_{(c,i)}\big\rangle
 &=\lambda^2\operatorname{vol}(J)A(c,s,c')_{ij}\\
 &=\frac{A(c,s,c')_{ij}}{\nu}.
\end{aligned}
```

This proves (2). It also explains why the normalization contains both $`\operatorname{vol}J`$ and $`\nu`$. The source uses the inner product conjugate-linear in the first slot. Thus (2) as written is the conjugate of the usual matrix entry of $`P_s`$ in row $`(c,i)`$ and column $`(c',j)`$. The conjugation drops out in the squared norm below.

The squared Hilbert–Schmidt norm is the sum of the squared absolute values of the matrix entries. Hence

```math
\|P_s\|_{\mathrm{HS}}^2
 =\sum_{c,c'}\sum_{i,j}
   \left|\frac{A(c,s,c')_{ij}}{\nu}\right|^2. \tag{7}
```

This is exactly the amplitude second moment at $`s`$. [Amplitude blocks and their Hilbert–Schmidt norm](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L88-L150)

## 2. The exact Bessel-subgroup operator

For $`\gamma\in R_0`$, left translation carries the vector $`W(y)`$ to $`M_\gamma W(y)`$ for a unitary matrix $`M_\gamma`$. If $`\gamma`$ lies over the block $`(c,t,c')`$, the restricted amplitude sum is

```math
A_{R_0}(c,t,c')=\nu M_\gamma.
```

Consequently the block of $`r_\psi(t)`$ maps the coordinates at $`c'`$ to the coordinates at $`c`$ by the entrywise conjugate unitary matrix. Multiplication of two rational Bessel elements multiplies these matrices. Inversion takes the conjugate transpose. Therefore

```math
r_\psi(1)=I,\quad r_\psi(st)=r_\psi(s)r_\psi(t),\quad
 r_\psi(t)^*=r_\psi(t^{-1}) \qquad(s,t\in\bar R_0), \tag{8}
```

so every $`r_\psi(t)`$ in the image is unitary. [Bessel action, multiplication and adjoint](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L152-L267)

Fix $`t\in\bar R_0`$. Multiplication on the right by a rational Bessel representative of $`t`$ bijects the rational terms over $`(c,s,c')`$ with the terms over the corresponding block at $`st`$. Its unitary matrix acts on the right Bessel coordinate. Summing the transformed amplitudes gives

```math
P_{st}=P_s r_\psi(t). \tag{9}
```

This is (3). [Right equivariance of the amplitude blocks](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L285-L339)

The complete amplitude sum is the disjoint sum of the $`R_0`$ terms and its complement. Subtracting their block matrices and using (7) gives

```math
\|P_s-r_\psi(s)\|_{\mathrm{HS}}^2
 =\sum_{c,c'}\sum_{i,j}
 \left|\frac{A_{R_0^c}(c,s,c')_{ij}}{\nu}\right|^2. \tag{10}
```

Thus the operator error in (4) is exactly the second moment of rational terms outside the Bessel subgroup. [Complement identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L397-L455)

## 3. Where the exponent twelve comes from

This part records the arithmetic reduction inside (4) and identifies the analytic premises.

Let $`\Omega`$ be the set in (4), and write $`p_i`$ for its specified level prime. Agreement there with $`t\in\bar R_0`$ rules out the cosets $`\zeta\bar R_0`$ for nonidentity roots of unity $`\zeta`$. By the scalar-coset lemma, on $`\Omega`$ the off-Bessel amplitudes equal the amplitudes of the remaining terms. Agreement also forces every $`s\in\Omega`$ to meet at the chosen places over $`p_i`$ and their conjugates. Thus its meeting norm is at least $`Q=p_i^{2f}>0`$. Each level prime is at most $`b`$ times the other, so for $`M=p_0p_1`$ we have

```math
Q\ge(M/b)^f. \tag{11}
```

The ratio of the main moment to the identity moment satisfies

```math
{\cal D}_{\rm main}
 \le (M/b^6)^{kf}{\cal D}_{\rm id}. \tag{12}
```

The link estimate for the cut Bessel function bounds the squared amplitude sums over terms with nonzero individual discriminant, taken one link at a time. After division by $`\nu^2`$ this contribution is at most

```math
\left(\frac{b^{2f}}Q\right)^k{\cal D}_{\rm main}.
```

Insert (11) and (12):

```math
\begin{aligned}
 \left(\frac{b^{2f}}Q\right)^k{\cal D}_{\rm main}
 &\le
 \left(\frac{b^{3f}}{M^f}\right)^k
 \left(\frac{M}{b^6}\right)^{kf}{\cal D}_{\rm id}\\
 &=b^{-3kf}{\cal D}_{\rm id}\\
 &\le b^{-30}{\cal D}_{\rm id}.
\end{aligned} \tag{13}
```

The final inequality uses $`kf\ge10`$. The formal data give the stronger $`kf\ge40`$.

Put $`C=(b^{2f}/Q)^k{\cal D}_{\rm main}`$. Let $`M_{\rm cut}`$ and $`M_{\rm full}`$ denote the remaining-term second moments on $`\Omega`$. Here $`C\ge0`$. Two terms contribute to the same link class exactly when their links agree and the discriminant of each term is nonzero. The remaining pairs carry an error bound $`b^{-kf}{\cal D}_{\rm id}`$, including pairs whose links agree but have a vanishing individual discriminant. The common-lattice discriminant of a near pair is at least one. Since $`kf\ge40`$, the cut expansion gives $`M_{\rm cut}\le C+b^{-40}{\cal D}_{\rm id}`$. [Link class](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L308-L312) · [Common-lattice discriminant](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L60-L70) · [Complementary pair bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L379-L391). The full-to-cut comparison gives $`\sqrt{M_{\rm full}}\le\sqrt{M_{\rm cut}}+b^{-20}\sqrt{{\cal D}_{\rm id}}`$. Thus

```math
\sqrt{M_{\rm full}}\le\sqrt C+2b^{-20}\sqrt{{\cal D}_{\rm id}}
 \le\sqrt C+b^{-15}\sqrt{{\cal D}_{\rm id}}
 \le2b^{-15}\sqrt{{\cal D}_{\rm id}},
```

by $`b\ge1000`$ and (13). Squaring, and using $`b\ge1000`$, gives

```math
4b^{-30}{\cal D}_{\rm id}
 \le b^{-12}{\cal D}_{\rm id}. \tag{14}
```

This is (4). The deduction (11)–(14) is elementary. It retains the following deep inputs.

- Scalar-coset avoidance and the resulting replacement of off-Bessel terms by the remaining rational orbits on $`\Omega`$.
- The link second-moment estimate for those orbits and the estimate for pairs outside the same link class, which bounds the extra term in $`M_{\rm cut}`$ by $`b^{-40}{\cal D}_{\rm id}`$.
- The separate full-to-cut comparison with error $`b^{-20}\sqrt{{\cal D}_{\rm id}}`$ after taking square roots.
- The moment-ratio bound (12).
- The lower bounds on $`b`$ and $`kf`$.

Liu’s proof of Theorem 26.7(a–b) uses the estimates in Theorem 27.26 for the same-link contribution and its complement and the full-to-cut comparison in Proposition 25.4(b). Equality of multiplicities supplies the target-dimension assertion in the broader spanning theorem. The identity-defect deduction here uses the analytic moment estimates. [Liu, proof of Theorem 26.7(a–b)](https://hexagonmath.org/pdf/2611.01236v1#page=189). [Off-Bessel square expansion and full-to-cut comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L516-L596) · [Meeting bound and final exponent calculation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L599-L692) · [Moment-ratio inputs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L604-L720) · [Liu, dependency summary](https://hexagonmath.org/pdf/2611.01236v1#page=8)

## 4. From the aggregate estimate to the identity defect

Put

```math
D=P^*P-I.
```

For $`t\in\bar R_0`$, take $`s=1`$ in (9). Equations (8) and (9) give

```math
P_t-r_\psi(t)
 =(P^*P-I)r_\psi(t)
 =D r_\psi(t). \tag{15}
```

Right composition by a unitary map preserves the Hilbert–Schmidt norm, so

```math
\|P_t-r_\psi(t)\|_{\mathrm{HS}}=\|D\|_{\mathrm{HS}}
 \qquad(t\in\bar R_0). \tag{16}
```

Every $`t\in\bar R_0`$ occurs in the summation set in (4), by choosing the same $`t`$. All summands are nonnegative. Equations (4) and (16) therefore imply

```math
\#\bar R_0\,\|D\|_{\mathrm{HS}}^2
 \le b^{-12}{\cal D}_{\rm id}
 =b^{-12}\#\bar R_0\,D_X.
```

The group image is nonempty because it contains the identity. Cancelling its positive cardinality proves (5). [Bessel covariance and identity defect](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L446-L507)

## 5. A calculation by hand

Take $`{\cal S}=T=\mathbb C^2`$, $`\bar R_0=\{1,g\}`$, and

```math
\rho(g)=r_\psi(g)=
 \begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

For a small exact defect, put

```math
P=\begin{pmatrix}\sqrt{65}/8&0\\0&1\end{pmatrix}.
```

Then

```math
P^*P-I=
 \begin{pmatrix}1/64&0\\0&0\end{pmatrix},
\qquad
\|P^*P-I\|_{\mathrm{HS}}^2=\frac1{4096}.
```

The matrices commute, and

```math
P_g-r_\psi(g)
 =(P^*P-I)r_\psi(g)
 =\begin{pmatrix}1/64&0\\0&0\end{pmatrix}.
```

Thus the two terms over $`\bar R_0`$ have total squared error

```math
2\cdot\frac1{4096}.
```

With the illustrative value $`b=2`$, one has $`D_X=2`$ and

```math
b^{-12}{\cal D}_{\rm id}
 =2^{-12}(2\cdot2)=\frac4{4096}.
```

The aggregate hypothesis holds, and cancellation gives

```math
\frac1{4096}\le \frac{D_X}{b^{12}}=\frac2{4096}.
```

The admissible proof has $`b\ge1000`$. The smaller value here keeps the exact fractions visible and tests only the finite-dimensional implication.

The small off-Bessel estimate cannot be dropped. Replace $`P`$ by

```math
P'=\begin{pmatrix}\sqrt{17}/4&0\\0&1\end{pmatrix}.
```

The covariance (15) still holds, but

```math
\|P'^*P'-I\|_{\mathrm{HS}}^2=\frac1{256}
 >\frac2{4096}.
```

Its two aggregate terms total $`2/256`$, which also exceeds $`4/4096`$. This control keeps the group action and covariance and weakens only the quantitative off-Bessel estimate.

## What remains imported

The note derives the exact amplitude blocks from the Petersson unfolding identity, proves the finite Bessel-subgroup comparison, records the exponent arithmetic inside the aggregate estimate, and derives the Gram defect from that aggregate estimate.

A complete human proof still needs the analytic work behind the retained inputs in Section 3. In particular, it needs the term classification, the cut Bessel function, the link estimates and the estimate for pairs outside the same link class, the full-to-cut comparison, the main-term comparison and the remaining-orbit estimates. The target-dimension assertion in Theorem B additionally uses equality of multiplicities.
