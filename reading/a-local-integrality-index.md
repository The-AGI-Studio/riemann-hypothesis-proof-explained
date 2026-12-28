# From local divisibility to the index bound in Theorem A(b)

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The local divisibility theorem does two jobs at once. It finds source forms for which every allowed lift has enough divisibility, and it bounds the determinant needed to move any finite integral family into those forms. A rational normalization spends the guaranteed divisibility. The same determinant then proves that the normalized target family has small index.

## Statement

Fix admissible data $`D`$. Let $`S_{\rm ram}`$ be the complex vector space of ramified source forms and $`S_{\rm int}\subset S_{\rm ram}`$ the forms integral at every finite coefficient place. Let $`T`$ be the target space with its twisted lattice. For a finite set $`\Sigma`$ of elements of the chosen finite group, consider target forms

```math
y_i=P_{s_i}\phi_i,\qquad s_i\in\Sigma,\quad \phi_i\in S_{\rm int},
```

where $`P_s`$ is the normalized Poincaré map. Put

```math
d_{\rm ram}=\dim_{\mathbb C}S_{\rm ram},
 \qquad E=fa(\log b)^3 .
```

**Theorem A(b), index part.** Every finite family $`(y_i)`$ of this form has logarithmic index at most

```math
2\,\#\Sigma\,d_{\rm ram}E
```

in the twisted target lattice.

The assertion means the following. For each prime $`l`$ choose a real allowance $`\delta_l\ge0`$, independent of the embedding. At each $`l`$-adic coefficient embedding $`\iota`$, one square matrix $`u_\iota`$ over its valuation ring carries the entire family into the vectors integral at $`\iota`$ for all allowed twists at once. Its determinant satisfies $`v_\iota(\det u_\iota)\le\delta_l`$, with $`v_\iota(l)=1`$. For every finite set $`U`$ of primes, the same allowances satisfy

```math
\sum_{l\in U}\delta_l\log l\le 2\,\#\Sigma\,d_{\rm ram}E.
```

[Formal statement for one translate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L342-L371) · [Theorem A(b), several translates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L373-L382) · [Liu, proof of Theorem A(b)](https://hexagonmath.org/pdf/2611.01236v1#page=141)

## The local inputs

Fix a prime $`l`$ and an $`l`$-adic coefficient embedding $`\iota`$. Write $`\mathcal O_\iota`$ for its valuation ring. The divisibility theorem supplies a nonnegative error $`e_l`$ depending only on $`l`$, a nonnegative integer $`j_l`$ which can depend on $`\iota`$, and an $`\mathcal O_\iota`$-submodule $`M_l`$ of the integral ramified source at $`\iota`$, with these properties.

1. $`j_l\le e_lD_X`$, where $`D_X`$ is the complex dimension of the full source space before imposing ramification.
2. Every finite family of integral ramified source forms can be carried into $`M_l`$ by a square matrix over $`\mathcal O_\iota`$ whose determinant divides $`l^{j_l}`$.
3. If $`\phi\in M_l`$, $`\vartheta`$ is a twist with $`l\nmid\operatorname{Norm}Q(\vartheta)`$, and $`\Psi`$ is chain data for $`\vartheta`$, then


```math
v_\iota(B_{\vartheta,\Psi}\phi)\ge g_l-e_l.
     \tag{1}
```

   Here $`B_{\vartheta,\Psi}`$ is the composite lift, including its restriction to the last space, and $`g_l`$ is the requested gain.
4. For every finite set $`U`$ of primes,


```math
\sum_{l\in U}e_l\log l\le E.
     \tag{2}
```

5. The full source dimension satisfies $`D_X\le2d_{\rm ram}`$.

The determinant condition in item 2 is basis-free. For vectors $`\phi_1,\ldots,\phi_n`$, it gives a matrix $`A=(a_{rk})`$ such that

```math
\det A\mid l^{j_l},
 \qquad
 \sum_k a_{rk}\phi_k\in M_l\quad(1\le r\le n).
 \tag{3}
```

The determinant condition permits the module to be specified without choosing a basis. [Chosen errors and local submodule](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L83) · [Meaning of colength divisibility](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L25-L40) · [Dimension comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L286-L296)

## Spending the divisibility without overspending it

Set

```math
h_l=\lfloor g_l-e_l\rfloor,\qquad
 c_B=\prod_p p^{-h_p}.
```

The product is taken over the small non-split primes and the level prime. At the $`l`$-adic place, every factor with $`p\ne l`$ is a unit. If $`l`$ lies outside the product then both $`g_l`$ and $`e_l`$ vanish, so $`h_l=0`$. In either case

```math
|c_B|_\iota=|l^{-h_l}|_\iota.
 \tag{4}
```

From the defining property of the floor,

```math
h_l\le g_l-e_l.
 \tag{5}
```

If $`\phi\in M_l`$, equations (1) and (5) give

```math
v_\iota\!\left(l^{-h_l}B_{\vartheta,\Psi}\phi\right)
 \ge(g_l-e_l)-h_l\ge0.
 \tag{6}
```

Thus $`c_BB_{\vartheta,\Psi}\phi`$ is integral for every allowed twist and every chain datum. This is exactly why the same $`M_l`$ must work uniformly in $`\vartheta`$ and $`\Psi`$.

The scaled seesaw identity writes the lower lift of the unprojected Poincaré form $`z=c_{\rm ss}^{-1}\mathcal P\phi`$ as $`B_{\vartheta,\Psi}\phi`$ for a permitted $`\Psi`$. Write $`H`$ for the chosen finite group and $`e_0`$ for its central idempotent that projects to the good part. After projection the value of the normalized lift at $`g`$ is a sum over $`t\in H`$. Its terms are the values of $`c_B`$ times the lower lift of $`z`$, at right translates $`g\,k_\vartheta(ts)`$, with coefficients $`|H|e_0(t)`$. The elements $`k_\vartheta(ts)`$ are the integral first-block lifts occurring in the translation formula. The coefficients $`|H|e_0(t)`$ are algebraic integers, since they are values of the character of the corresponding summand of the regular representation, evaluated at $`t^{-1}`$. Each term therefore has gauge at most one by (6) and homogeneity. The nonarchimedean triangle inequality gives the same bound for the sum. The projection and group order act together in this calculation. Consequently

```math
P_s\phi\in T_{\rm int}(\iota)
 \qquad(\phi\in M_l),
 \tag{7}
```

where $`T_{\rm int}(\iota)`$ consists of target forms whose lift is integral for every twist allowed at $`l`$. [Normalizer and its local absolute value](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L85-L166) · [Local integrality deduction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L297-L340) · [Translation formula and integral coefficients](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L474-L517) · [Definition of an integral target vector](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L142-L170)

## Passing the source determinant to the target family

First suppose every $`y_i`$ uses the same translate $`s`$. Choose $`\phi_i\in S_{\rm int}`$ with $`y_i=P_s\phi_i`$. Apply item 2 to $`(\phi_i)`$, obtaining $`A`$ as in (3). Linearity and (7) give

```math
\sum_k a_{rk}y_k
 =P_s\!\left(\sum_k a_{rk}\phi_k\right)
 \in T_{\rm int}(\iota).
 \tag{8}
```

The determinant still divides $`l^{j_l}`$. The quotient is integral at $`\iota`$, so $`l^{-j_l}\le|\det A|_\iota`$. Since $`j_l\le D_Xe_l`$, the local logarithmic loss can be taken to be

```math
\delta_l=D_Xe_l,
```

Summing over any finite set of primes and using (2) and $`D_X\le2d_{\rm ram}`$,

```math
\sum_l\delta_l\log l
 =D_X\sum_l e_l\log l
 \le D_XE
 \le2d_{\rm ram}E.
 \tag{9}
```

This proves the index bound for one translate. The formal proof expresses (8) as a pullback of the source colength bound along $`P_s`$, followed by a pushforward to its image. The general lattice lemma converts determinant divisibility into the norm inequality in the definition of logarithmic index. [Colength pullback and pushforward](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L61-L83) · [Colength gives logarithmic index](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L181-L213)

For several translates, partition the family according to $`s_i`$. Apply the one-translate result to each part. Put the resulting matrices on diagonal blocks. Their determinants multiply, so their logarithmic losses add. At most $`\#\Sigma`$ parts occur, which gives

```math
\sum_l\delta_l^{\rm total}\log l
 \le\#\Sigma\cdot2d_{\rm ram}E.
```

[Union of indexed families](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L214-L264)

## A calculation by hand

Work over $`\mathbb Z_5`$ with two source coordinates. Let

```math
M=\mathbb Z_5^2,\qquad
 M_5=5\mathbb Z_5\oplus\mathbb Z_5.
```

Take the ordered source family $`\phi_1=(1,0)`$, $`\phi_2=(0,1)`$. The matrix

```math
A=\begin{pmatrix}5&0\\0&1\end{pmatrix}
```

carries this family into $`M_5`$, and $`\det A=5`$. Model the composite lift on $`M_5`$ by $`B(x_1,x_2)=5(x_1/5,x_2)`$, so its values are divisible by 5. Take $`g_5-e_5=1`$, hence $`h_5=1`$ and $`c_B=5^{-1}`$. Then

```math
c_BB(5u,v)=(u,v)
```

is integral. If $`P_s=c_BB`$, the same matrix carries $`P_s\phi_1,P_s\phi_2`$ into the integral target module. For $`D_X=2`$ and $`e_5=1/2`$, the local allowance is $`D_Xe_5=1`$, exactly the exponent of $`\det A`$.

Uniformity over twists is necessary. Add a second allowed twist with lift $`B'(5u,v)=(5u,v)`$. The calculation for $`B`$ still holds, but

```math
5^{-1}B'(0,1)=(0,1/5)
```

is not integral. Control of the trivial twist alone therefore does not put the target form in the twisted lattice, whose definition requires every allowed twist.

This model checks the valuation, determinant and quantifier arithmetic. It does not construct the automorphic source, the seesaw identity or the projection.

## What remains imported

The derivation above writes out the complete passage from the local theorem to Theorem A(b). It retains these inputs.

- The all-prime divisibility theorem constructs $`e_l,M_l,j_l`$ with one $`M_l`$ uniform in every allowed twist and chain datum.
- The seesaw identity identifies each lower lift with the corresponding composite lift.
- The translation formula for the lower lift, the integrality of the lifted group elements and the character description of the scaled good idempotent used in (7).
- The source dimension satisfies $`D_X\le2d_{\rm ram}`$.

Liu’s preprint gives the same assembly in §20.5. The formal source encodes the colength pullback, map and finite-union steps explicitly. The draft does not reprove the local divisibility theorem or the seesaw and projection inputs.
