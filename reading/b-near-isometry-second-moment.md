# The near-isometry and second-moment estimates in Theorem B

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 2, 30 November 2026, Toronto.

The scaled Poincaré map turns the unfolding of automorphic forms into a finite matrix problem. The map must preserve enough squared length after projection to the good types. Its translated Gram matrices must also have a small total squared Hilbert–Schmidt norm.

## Statement

Let $`S`$ be the complex source space with dimension $`D_X`$, $`T`$ the principal-level space, $`\Gamma`$ the finite residue group, and $`\rho`$ its unitary action on $`T`$. Let

```math
P=(\operatorname{vol}J\,\nu)^{-1/2}\mathcal P:S\longrightarrow T
```

be the scaled Poincaré map. Here $`J`$ is the principal level and $`\nu>0`$ is the covolume of its rational unipotent points. Let $`e_0=e_0^*=e_0^2`$ be the central projector onto the target, and let $`d_T=\dim e_0T`$. Put

```math
\mathcal D_{\mathrm{main}}=\frac{D_X^2}{\deg\cdot\operatorname{mass}_r},
```

where $`\deg`$ is the product of the local Bessel degrees and $`\operatorname{mass}_r>0`$ is the mass of the definite genus.

The source supplies four estimates for admissible data with $`b\ge1000`$.

1. In the source bases, the block $`(c,c')`$ of $`P^*\rho(s)P`$ is the entrywise conjugate of $`A(c,s,c')/\nu`$. The sum $`A`$ is over rational $`\gamma`$ for which $`h_c^{-1}\gamma h_{c'}`$ is integral and reduces to $`s`$, with a cutoff integral of $`W(y)\otimes W(\gamma^{-1}y)^*`$ for each $`\gamma`$. Here $`h_c,h_{c'}`$ represent their classes and $`W`$ is the infinite-place Bessel function. Conjugation leaves the entrywise absolute squares unchanged.
2. The full Gram defect satisfies


```math
\|P^*P-I_S\|_{\mathrm{HS}}^2\le b^{-12}D_X. \tag{1}
```

3. The two bad-type projectors lose at most


```math
\|(I_T-e_0)P\|_{\mathrm{HS}}^2\le4b^{-4}D_X. \tag{2}
```

4. The amplitude second moment and target dimension satisfy


```math
\sum_{s\in\Gamma}\|P^*\rho(s)P\|_{\mathrm{HS}}^2
      \le(1+9b^{-4})\mathcal D_{\mathrm{main}}, \qquad
   d_T\le|\Gamma|\deg\operatorname{mass}_r. \tag{3}
```

Then for every subspace $`U\subseteq S`$,

```math
\|e_0P\operatorname{pr}_U\|_{\mathrm{HS}}^2
 \ge \dim U-5b^{-4}D_X, \tag{4}
```

and

```math
d_T\sum_{s\in\Gamma}\|P^*\rho(s)P\|_{\mathrm{HS}}^2
 \le|\Gamma|(1+9b^{-4})D_X^2. \tag{5}
```

These are Theorem 22.6(c)–(d) of Liu’s preprint and the two hypotheses used by the one-translate argument. [Liu, Theorem 22.6](https://hexagonmath.org/pdf/2611.01236v1#page=157) · [Readable specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L252-L305)

The deductions from (1)–(3) are written below. The amplitude estimates that prove (1)–(3) remain cited inputs. They use the unfolding theorem, the filling theorem, the main and remaining terms, the bad-type count, and equality of multiplicities. Liu lists these dependencies immediately before Theorem 22.6. [Amplitude blocks](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L92-L142) · [Identity defect](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L474-L521) · [Second-moment estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L558-L590)

## From the Gram defect to a near-isometry

Write $`Q_U=\operatorname{pr}_U`$. The squared Hilbert–Schmidt norm of the restriction of $`P`$ is

```math
\|PQ_U\|_{\mathrm{HS}}^2
 =\operatorname{Re}\langle Q_U,P^*P\rangle_{\mathrm{HS}}.
```

Because $`\|Q_U\|_{\mathrm{HS}}^2=\dim U`$, subtracting the identity gives

```math
\|PQ_U\|_{\mathrm{HS}}^2-\dim U
 =\operatorname{Re}\langle Q_U,P^*P-I_S\rangle_{\mathrm{HS}}.
```

Cauchy–Schwarz and (1) yield

```math
\begin{aligned}
 \left|\operatorname{Re}\langle Q_U,P^*P-I_S\rangle_{\mathrm{HS}}\right|
 &\le\sqrt{\dim U}\,b^{-6}\sqrt{D_X}\\
 &\le b^{-6}D_X\\
 &\le b^{-4}D_X.
 \end{aligned}
```

Thus

```math
\|PQ_U\|_{\mathrm{HS}}^2\ge\dim U-b^{-4}D_X. \tag{6}
```

The last relaxation uses $`b\ge1`$. [Hilbert–Schmidt defect lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L152-L190)

The projector $`e_0`$ splits every vector orthogonally into its good and bad parts. Summing over an orthonormal basis of $`U`$ gives

```math
\|PQ_U\|_{\mathrm{HS}}^2
 =\|e_0PQ_U\|_{\mathrm{HS}}^2
  +\|(I_T-e_0)PQ_U\|_{\mathrm{HS}}^2.
```

Restricting to $`U`$ keeps only the terms from an orthonormal basis of $`U`$ in the sum for the Hilbert–Schmidt norm. Hence (2) gives

```math
\|(I_T-e_0)PQ_U\|_{\mathrm{HS}}^2
 \le4b^{-4}D_X.
```

Subtract this from (6) to obtain (4). [Projection loss](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L228-L258) · [Two bad-type factors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L1177-L1217) · [Assembly](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L1219-L1253)

The coefficient $`4b^{-4}`$ in (2) comes from two level primes. At each prime, the complement of the good idempotent has coefficient at the identity at most $`b^{-8}/2`$. The trace of its Bessel part costs at most $`b^{-4}D_X`$, and the remainder costs another $`b^{-4}D_X`$. Each prime therefore costs at most $`2b^{-4}D_X`$. For the commuting orthogonal projections $`E_1,E_2`$ cutting out the good types at the two primes, write $`I-E_1E_2=(I-E_1)+E_1(I-E_2)`$. The two maps on the right have orthogonal ranges and $`E_1`$ is a contraction, so

```math
\|(I-E_1E_2)P\|_{\mathrm{HS}}^2
 \le\|(I-E_1)P\|_{\mathrm{HS}}^2+\|(I-E_2)P\|_{\mathrm{HS}}^2
```

with $`E_1E_2=e_0`$, giving (2). The trace estimate, remainder estimate and bad-type count are retained premises. [One-prime trace split](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L1098-L1174) · [Bad types in the specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L218-L263)

## The translated second moment

For $`s\in\Gamma`$, put $`P_s=P^*\rho(s)P`$. The amplitude-block identity gives

```math
\|P_s\|_{\mathrm{HS}}^2
 =\sum_{c,c'}\sum_{i,j}
   \left|\frac{A(c,s,c')_{ij}}{\nu}\right|^2.
```

This is the amplitude second moment at $`s`$. It contains the diagonal Bessel-subgroup contribution and the remaining rational orbits. The analytic estimate of those terms is the first inequality in (3).

The last arithmetic step is cancellation of the degree and mass. Multiply that estimate by the dimension bound in (3):

```math
\begin{aligned}
 d_T\sum_s\|P_s\|_{\mathrm{HS}}^2
 &\le
 |\Gamma|\deg\operatorname{mass}_r
 (1+9b^{-4})
 \frac{D_X^2}{\deg\operatorname{mass}_r}\\
 &=|\Gamma|(1+9b^{-4})D_X^2.
 \end{aligned}
```

Both cancelled factors are positive. This proves (5). [Definition of the main second moment](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L467-L480) · [Dimension and cancellation](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L61-L112) · [Final multiplication](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L266-L305)

The filling theorem needs the moment $`\|P_s\|_{\mathrm{HS}}^2`$ to be of positive type. To see this, set $`V_s=\rho(s)PP^*\rho(s)^*`$. Cyclicity of trace and $`\rho(s)^*=\rho(s^{-1})`$ give

```math
\langle V_s,V_t\rangle_{\mathrm{HS}}
 =\operatorname{tr}\big((P^*\rho(s^{-1}t)P)^*(P^*\rho(s^{-1}t)P)\big)
 =\|P_{s^{-1}t}\|_{\mathrm{HS}}^2.
```

The value at the identity is at most $`D_X(1+b^{-6})^2\le2D_X`$ by the triangle inequality and (1). Let $`M`$ be the maximum weighted moment over subsets $`S`$ of the chosen places above $`p_0`$ and a nonzero frame vector at each selected place. The weight is $`b^{6k|S|}`$ and the empty set gives the full-group moment. Write $`C=\mathcal D_{\rm main}`$ and $`x=b^{-4}`$. If a maximizing set contains every chosen place, Liu’s Lemma 26.9(b) gives $`M\le C`$ directly. Otherwise, fix an unused place. Adjoining it and fixing any one of its frame vectors multiplies the weight by $`b^{6k}`$. Maximality therefore bounds the mass of each such extra fixer by the old mass divided by $`b^{6k}`$. Lemma 26.9(d) uses these bounds to give a weighted contribution at most $`xM`$ from the non-open terms, while Lemma 26.9(c) bounds the open contribution by $`(1+4x)C`$. Adding them gives

```math
M\le(1+4x)C+xM.
```

Since $`b\ge1000`$, $`0\le x\le1/10`$. Moving $`xM`$ left and comparing with $`(1+9x)C`$ is valid because

```math
(1-x)(1+9x)-(1+4x)=x(4-9x)\ge0.
```

Thus $`M\le(1+9x)C`$ in both cases. The full-group moment is at most $`M`$. The full-fixer, open and non-open estimates remain inputs. [Liu, Lemma 26.9](https://hexagonmath.org/pdf/2611.01236v1#page=190) [Positive type and identity bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L524-L590) · [Weighted maximum and recurrence](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L430-L516)

## Threshold used by the one-translate argument

Set

```math
\varepsilon_0=(8b^2)^{-1}.
```

For $`b\ge1000`$,

```math
5b^{-4}\le\varepsilon_0,\qquad 9b^{-4}\le\varepsilon_0,
```

because these inequalities are $`40\le b^2`$ and $`72\le b^2`$. Equations (4) and (5) meet the near-isometry and moment hypotheses with the common error $`\varepsilon_0`$. For every $`F\subseteq e_0T`$, with $`\dim F=\alpha d_T`$, the one-translate lemma gives a translate whose preimage has dimension at most

```math
\frac{1+\alpha+3\varepsilon_0}{2}D_X.
```

Its proof is a Cauchy–Schwarz argument on the Hilbert–Schmidt vectors $`sPP^*s^{-1}`$, followed by (4) on the preimage of $`F`$. [One-translate lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/FewTranslates.lean#L314-L383) · [Specialization and thresholds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L330-L365)

## A calculation by hand

Take $`S=T=\mathbb C^2`$, $`P=I`$, $`e_0=I`$, and $`\Gamma=\{1,g\}`$. Let

```math
\rho(g)=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

Both group matrices are unitary. The Gram defect and the bad part are zero, so the near-isometry is exact. For each one-dimensional subspace $`U`$,

```math
\|P\operatorname{pr}_U\|_{\mathrm{HS}}^2=\dim U=1.
```

Also

```math
\|P^*\rho(1)P\|_{\mathrm{HS}}^2
 =\|I\|_{\mathrm{HS}}^2=2,\qquad
 \|P^*\rho(g)P\|_{\mathrm{HS}}^2=2.
```

The translated second moment is $`4`$. Taking $`d_T=D_X=2`$ gives $`d_T\cdot4=8=|\Gamma|D_X^2`$, the sharp zero-error value in (5).

Unitarity cannot be omitted. Keep the same group but represent $`g`$ in a nonorthonormal coordinate system by

```math
R=\begin{pmatrix}1&2\\0&-1\end{pmatrix},\qquad R^2=I.
```

This is a representation of the two-element group under the standard inner product, but $`R`$ is not unitary. Its squared Hilbert–Schmidt norm is $`1+4+1=6`$. The translated sum becomes $`2+6=8`$, so $`d_T\cdot8=16`$, twice the zero-error bound $`|\Gamma|D_X^2=8`$. The identity

```math
\langle sPP^*s^{-1},tPP^*t^{-1}\rangle_{\mathrm{HS}}
 =\|P^*s^{-1}tP\|_{\mathrm{HS}}^2
```

fails for $`s=1,t=g`$: the left side is $`\langle I,I\rangle_{\mathrm{HS}}=2`$, while the right side is $`\|R\|_{\mathrm{HS}}^2=6`$. The control concerns the unitary trace identity. The bound (5) itself follows numerically from (3) whenever (3) holds.

## What remains imported

This note proves the linear-algebraic passage from the four stated estimates to (4), (5), and the common threshold $`\varepsilon_0`$. A complete human proof of the four inputs still needs the following written blocks.

- The Petersson unfolding that gives the amplitude blocks.
- The $`b^{-12}`$ estimate for the non-Bessel contribution.
- The bad-type trace and remainder estimates at both level primes.
- The filling theorem’s open-cell main term and remaining-orbit bounds.
- The target-dimension comparison, including equality of multiplicities.

Liu gives written proofs across Theorems 22.6, 23.2, 25.6 and 26.8 and Sections 27–28. This manuscript has not reconstructed those proofs here. The pinned Lean declarations above show their exact use in the readable edition.
