# Integral branching and the last restriction

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The upper chain ends on $`X_m`$, while the seesaw reads a form on $`Y_m`$, the
orthogonal complement of the last coordinate line in $`X_m`$. The restriction
at a finite adelic point $`y`$ has three operations: evaluate the upper form at
$`\operatorname{diag}(y,1)`$, apply one integer matrix, and multiply by a scalar.
The weight of the last line fixes the exponent of that scalar.
With $`d_\tau`$ the weight difference at the infinite place $`\tau`$, the
restriction multiplies the squared Gram norm by at most
$`\exp(x^{70})N^{-\sum_\tau d_\tau}`$ under every complex coefficient embedding.
The finite gauge uses the same map and scalar. [Liu, Proposition 16.5 and the
restriction following it][liu-map] · [Liu, Proposition 19.3(c)][liu-gauge]

## The two weights and the block character

Write $`n=n_m-1`$, so that the $`Y_m`$ and $`X_m`$ ranks are $`n`$ and $`n+1`$.
Use the ordered identification of $`Y_m`$ with the first $`n`$ coordinates of
$`X_m`$. Set $`\kappa_\tau(h)=c_\tau(h)`$, the number of $`X_m`$ columns of
positive height $`h<n+1`$. Full-rank determinant powers are recorded separately.
Put $`e_\tau=e_m(\tau)=\lfloor n_{m-1}/2\rfloor-\kappa_m(\tau)`$, where
$`\kappa_m(\tau)`$ here denotes the weight parameter of lift $`m`$.
Let $`k`$ be the source rank, $`t+1`$ the step in ranks and
$`H=\Delta/2=r^8`$ half the gap. The retained count is

```math
\kappa'_\tau(h)=
 \begin{cases}
 H-(t+1)/2,&h\ge k,\quad h\equiv k\pmod {t+1},\\
 0,&\text{otherwise}.
 \end{cases}
```

The counts are integers because $`t`$ is odd. The inequalities below use the
admissible gap and the pinned column counts. [Liu, Proposition 15.2(a),(c)][liu-weights] ·
[Weights, counts and last entries][weights] · [Weights, retained counts and interlacing][interlace]

| Item | Source to target calculation |
| --- | --- |
| Columns that shorten | $`\gamma_\tau(h)=\kappa_\tau(h)-\kappa'_\tau(h)\ge0`$. At $`h=k`$ the admissible weight has at least the retained count. Above $`k`$ at a supported height, the total count is $`2H-(t+1)`$, of which $`H-(t+1)/2`$ shorten. |
| Positive target heights $`0<h<n`$ | $`\kappa_{0,\tau}(h)=\kappa'_\tau(h)+\gamma_\tau(h+1)`$. A height-one source column that shortens leaves zero boxes on $`Y_m`$ and still gives one copy of the last-line character. |
| Height cutoff | $`\kappa'_\tau(h)=0`$ for $`h<k`$. Since $`n=k+m(t+1)-1`$ and $`t+1\ge2`$, $`\kappa'_\tau(n)=0`$. |
| Determinant weights | A retained height-$`n`$ column would give a target determinant, so the general rule is $`e_{0,\tau}=e_\tau+\kappa'_\tau(n)`$. Here $`e_{0,\tau}=e_\tau`$. The source determinant on the block is $`\det(g_\tau)^{e_\tau}z_\tau^{e_\tau}`$. |
| Last-line exponent | $`d_\tau=\sum_{0<h<n+1}\gamma_\tau(h)+e_\tau=\lvert\mu(X_m)_\tau\rvert-\lvert\mu(Y_m)_\tau\rvert`$, with $`\lvert\mu\rvert`$ the sum of entries. Each shortened column loses one box. The common determinant exponent is repeated $`n+1`$ times on $`X_m`$ and $`n`$ times on $`Y_m`$, leaving $`e_\tau`$. |

For comparison with step 12, put $`a_\tau=a`$ on $`\Phi_a`$ and zero elsewhere,
and let $`K_\tau=\sum_{j=1}^m\kappa_j(\tau)`$ be the sum of lift weight
parameters. The undoubled Harish-Chandra parameter sums are
$`a_\tau-(t+1)K_\tau`$ on $`X_m`$ and $`-tK_\tau-(K_\tau-mH)`$ on $`Y_m`$.
The first sum has $`t+1`$ entries shifted by $`-\kappa_j(\tau)`$ per stage
and the initial excess $`a_\tau`$. The second has $`t`$ entries shifted by that
amount and one entry $`-(\kappa_j(\tau)-H)`$ per stage. The other blocks sum to
zero. The shift from the parameters to the weights has sum zero on each space.
Subtracting gives $`d_\tau=a_\tau-mH`$. Hence

```math
S:=\sum_\tau d_\tau=|\Phi_a|a-fmH.
```

In particular the character is allowed an integer exponent of either sign.
[Liu, Proposition 15.2(c)][liu-weights] · [Pinned parameter sums][exponents] ·
[Step 12][step12]

## The integer map and its Gram bound

Use the standard Weyl lattices in the product over the $`f`$ infinite places.
For a field $`F`$ of characteristic zero, let $`\rho_X`$ and $`\rho_Y`$ denote
the representations on the two lattices extended to $`F`$, with their indicated
determinant twists. We use the following named inputs from the integral
branching construction in Liu B.23. They specify the lattice and the norm in
which the conclusion holds. [Liu, Theorem B.23][liu-integral] ·
[Integral construction][integer-map] · [Assembly of the input lemmas][general]

| Input | What it gives |
| --- | --- |
| Hook-number lifting | In the target diagram, remove the common initial rows of the extremal filling. For a cutoff $`q`$ with no retained column below $`q`$, the number of boxes left is at most $`L`$ whenever $`L\ge\sum_\tau\sum_{q\le h<n}h\kappa_{0,\tau}(h)`$. A positive integer $`c\le(L^L)^3`$ carries the resulting product of minors into the target integral Gram image, after the row permutation and its sign. At $`L=0`$ the bound is one. [Hook lift and box count][hook] |
| Integral coefficient construction | At the source, form the product of leading minors with the added coordinate first for the $`\gamma`$-columns and last for the $`\kappa'`$-columns. From the lifted polynomial, the coefficient construction gives a matrix $`B`$ with integer entries. Its transpose on the target extremal Gram covector represents $`c`$ times this source product. [Integral matrix from the branching kernel][integer-map] |
| Gram pairing of evaluation vectors | For spanning target evaluation vectors $`v_y`$, the transposed contraction gives tensors $`m_y`$ with the same Hermitian pairings. If $`E_X`$ is the source coordinate map into the column tensors, then $`E_X^*E_X=G_X`$ and $`\langle v_y,B\xi\rangle_{G_Y}=\langle m_y,cE_X\xi\rangle`$. In the general formula the tensors $`m_y`$ include the inverse power of the target square-block determinant and the evaluation vectors are restricted to its nonzero locus. Here $`\kappa'_\tau(n)=0`$ at each place, so this determinant factor is one. [Pairings and Gram identity][gram] |
| Multiplicity one | The integral construction spans the complex intertwiners for the subgroup $`\operatorname{diag}(U(Y_m),1)`$ at infinity. The extremal covector determines such an intertwiner. [Spanning argument][span] · [Liu, Theorem B.23(c)][liu-integral] |

Here is how the integer construction accounts for covariance. In the two-variable
kernel, an upper triangular column operation can make the added row vanish beyond
its first entry. Writing that entry as $`u_0`$, and the later entries as $`u_j`$,
use $`u_0 C_j-u_j C_0`$ in column $`j>0`$, with $`u_0C_0`$ in column zero.
The operation changes the kernel by a monomial. Comparing coefficients shifted by
that monomial places the columns of the map in the integral target coordinate
lattice. In the resulting covariance identity, expansion along the added row
gives one $`z_\tau`$ for every shortened positive-height column. A retained
full target height contributes $`\det(g_\tau)^{\kappa'_\tau(n)}`$ in the
untwisted Schur action. Multiplying the source by
$`(\det(g_\tau) z_\tau)^{e_\tau}`$ makes that determinant exponent on $`g_\tau`$
equal to the target exponent $`e_{0,\tau}`$. The residual character lies on the
one-dimensional complementary block. Thus for all $`F`$ as above, every
$`g_\tau\in\mathrm{GL}_n(F)`$ and $`z_\tau\in F^\times`$,

```math
B_F\,\rho_X(\operatorname{diag}(g,z))
   =\Bigl(\prod_\tau z_\tau^{d_\tau}\Bigr)\rho_Y(g)\,B_F.
```

The same integer matrix $`B`$ works in every field, by entrywise extension.
[Liu, Proposition 16.5][liu-map] · [Integral kernel covariance][integer-map] ·
[Determinant twists][general] · [Specialization to $`X_m,Y_m`$][columns]

Use $`\|\xi\|_{G_X}^2=\xi^*G_X\xi`$ and the corresponding target convention.
The pairing input gives a direct norm argument. Mapping $`v_y`$ to $`m_y`$
extends to an isometry $`J`$ on the target space. Any vanishing linear
combination of the $`v_y`$ gives a zero squared norm for the same combination
of $`m_y`$, so this map is well defined. Pairing with the spanning vectors
gives $`B\xi=J^*(cE_X\xi)`$. The adjoint of an isometry is a contraction, and
$`E_X`$ preserves the source Gram norm. Consequently
$`\|B\xi\|_{G_Y}\le c\|\xi\|_{G_X}`$, which yields the squared factor
$`c^2\le((L^L)^3)^2`$. [Pinned Gram contraction][gram]

For our weights use $`q=k`$. There are fewer than $`n_m`$ permitted heights per
place, each height is below $`n_m`$, and
$`\kappa_{0,\tau}(h)\le2H=\Delta`$ for $`h\ge k`$, because the retained count at
$`h`$ and shortened count at $`h+1`$ are each at most $`H`$.
One can take $`L=f n_m^2\Delta`$. The size inputs are $`f\le x^{12}`$ from
step 02, and $`r\le3x^5`$, $`n_m\le35x^{11/2}`$, and $`\Delta=2r^8`$ as
used in step 12. They give $`L\le2\cdot35^2\cdot3^8 x^{63}<17{,}000{,}000x^{63}`$.
For sufficiently large $`x`$, take $`x\ge100`$.
Then $`\log L\le17+63\log x\le80x`$ if $`L\ge1`$, and
$`6L\log L\le 8.16\cdot10^9 x^{64}\le x^{70}`$.
This yields the uniform estimate

```math
\|B\xi\|_{G_Y}^2\le e^{x^{70}}\|\xi\|_{G_X}^2.
```

The cutoff keeps the long height-one source contribution out of the
logarithmic estimate for $`L`$. [Step 02][step02] ·
[Step 12's scale table and estimates][step12] · [Pinned specialization and size bound][columns]

## Restriction at the finite argument

Define $`\beta(y)=\operatorname{diag}(y,1)`$ and

```math
c_N=\prod_\tau\Phi_\tau(\overline{\pi_N})^{-d_\tau},\qquad
 (\operatorname{res}\psi)(y)=c_N B\,\psi(\beta(y)).
```

Here $`\Phi_\tau:E\to\mathbb C`$ is the chosen CM-type embedding at $`\tau`$,
and $`\pi_N\overline{\pi_N}=N`$. The map $`\beta`$ respects the rational block
embedding. Its continuity pulls an open right stabilizer back to an open
subgroup. Rational equivariance follows from the matrix identity at $`z=1`$;
this places the restriction in the target space of smooth algebraic forms.
The scalar is fixed before any form, finite point or coefficient embedding is
chosen. [Liu, restriction following Proposition 16.5][liu-map] · [Pinned restriction][restriction]

| Setting | Calculation | Consequence |
| --- | --- | --- |
| Finite prime $`p\ne N`$ | The gauge uses the sup norm after the inverse weight action. At offset $`1`$ the bordered inverse has last coordinate $`1`$, and $`B`$ commutes with transport from the first block. All entries of $`B`$ have $`p`$-adic absolute value at most one, so the sup norm cannot increase. Each $`\Phi_\tau(\overline{\pi_N})`$ maps to a $`p`$-adic unit under the coefficient embedding. | A pointwise bound for the source gauge at offset $`1`$ gives the same bound for the target gauge. |
| Finite level prime $`N`$ | At the special source offset $`d_N`$, the last coordinate is $`N`$ on the components read at conjugate places dividing $`\pi_N`$, and $`1`$ elsewhere. The inverse in the gauge contributes $`N^{-1}`$ on the former components. The weight embedding reads $`\pi_N`$ as $`\iota\Phi_\tau(\overline{\pi_N})`$, with the absolute value of $`N`$ at exactly those components. | By block covariance the scalar from $`d_N^{-1}`$ has the same $`N`$-adic absolute value as $`\iota(c_N)`$. The target gauge at offset $`1`$ equals the sup norm of $`B`$ applied to the transported source coordinates at offset $`d_N`$. The integral matrix gives the same bound. |
| Complex coefficient embedding $`\sigma`$ | $`B`$ commutes with entrywise $`\sigma`$, which fixes its integer entries. On the embedded CM field, $`\sigma\Phi_\tau`$ takes CM conjugation to complex conjugation. Thus $`\lvert\sigma\Phi_\tau(\overline{\pi_N})\rvert^2=N`$, and $`\lvert\sigma(c_N)\rvert^2=N^{-S}`$. | For every $`y`$, $`\Vert \sigma((\operatorname{res}\psi)(y))\Vert _{G_Y}^2\le e^{x^{70}-S\log N}\Vert \sigma(\psi(\beta(y)))\Vert _{G_X}^2`$. |

[Liu, Proposition 19.3(c)][liu-gauge] · [Pinned finite and complex gauge
comparisons][gauges] · [Level-prime colength and gauge][level-prime]

The two scalar factors in a squared norm come from the value and its complex
conjugate. Specifically, $`(c_N B\xi)^*G_Y(c_N B\xi)=\overline{c_N}c_N(B\xi)^*G_Y(B\xi)`$.
This fact is used after applying $`\sigma`$ to the values. The Gram matrix in
the complex norm stays the prescribed Gram matrix; there is no need for
$`\sigma`$ to preserve absolute values of arbitrary coefficients.

## The factor carried into step 12

For the trivial twist, the class sum and the sum over translated data first
give an ordinary upper bound $`U`$ on the norm of the terminal value on
$`X_m`$. With $`A_0`$ the input pointwise squared log bound and $`R_j`$ the
stage row cost in step 12, that argument uses

```math
\log U=A_0/2+m x^{30}+x^{60}+m x^{50}+\tfrac12\sum_{j<m}R_j .
```

The squared log bound after restriction is $`2\log U+x^{70}-S\log N`$.
The contribution $`-|\Phi_a|a\log N`$ is used in the main term comparison, and
$`+fmH\log N`$ enters the error budget. The good projection and the rational
gain factor come later. This calculation imports the ordinary bound on the
whole sum as written in step 12. Its coefficient mass and its use in the
integrated comparison still require their own adoption in milestone 04.
[Archimedean restricted-chain consumer][consumer] · [Step 12][step12]

## A calculation in ranks three and two

Take $`X=\mathbb C^3`$ and $`Y=\mathbb C^2`$, with a single height-two source
column that shortens to height one. Give the exterior basis its usual Gram norm,
and use determinant exponent zero. The map $`B`$ sends $`e_1\wedge e_3`$ to
$`e_1`$, $`e_2\wedge e_3`$ to $`e_2`$, and $`e_1\wedge e_2`$ to zero.
With $`g=\operatorname{diag}(2,3)`$, $`z=5`$, and
$`\xi=e_1\wedge e_2+3e_1\wedge e_3+4e_2\wedge e_3`$,
both sides of the covariance formula are $`(30,60)`$. Omitting the last-line
character produces $`(6,12)`$.

The source and its image under $`B`$ have squared norms 26 and 25. In
$`\mathbb Q(i)`$, put $`\pi_N=2+i`$, $`N=5`$, and $`d=1`$; the restriction
scalar is $`(2-i)^{-1}=(2+i)/5`$. Its squared modulus is $`1/5`$. A signed
weight check with $`d=-1`$ instead gives a squared modulus of $`5`$, as the
same formula predicts.

| Change at $`d=1`$ | Squared norm of the restricted vector |
| --- | ---: |
| Inverse conjugated scalar | 5 |
| Use the direct conjugated scalar | 125 |
| Omit the scalar | 25 |
| Use its ordinary modulus for the squared factor | $`25/\sqrt5`$ |
| Square its squared modulus again | 1 |

Using $`\pi_N^{-1}`$ gives the same complex squared modulus in this example,
so the finite split check is necessary. At the place with $`i\equiv2\bmod5`$,
$`\overline{\pi_N}`$ has valuation one and $`\pi_N`$ is a unit. A source
coefficient $`5`$ in the $`e_1\wedge e_3`$ direction has valuation zero after
the source offset's inverse. The correct restricted coefficient $`5/\bar\pi_N`$
also has valuation zero. At the other place, $`i\equiv-2\bmod5`$, take the source
coefficient $`1`$ and the identity offset. The correct output $`1/\bar\pi_N`$
has valuation zero. Replacing it by $`1/\pi_N`$ gives valuation $`-1`$, failing
the target integrality implication. The [exact arithmetic checker][control]
uses these models to check covariance, the two determinant exponents, and
the complex and finite normalizations.

[liu-weights]: https://hexagonmath.org/pdf/2611.01236v1#page=79
[liu-map]: https://hexagonmath.org/pdf/2611.01236v1#page=93
[liu-gauge]: https://hexagonmath.org/pdf/2611.01236v1#page=125
[liu-integral]: https://hexagonmath.org/pdf/2611.01236v1#page=466
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L48-L83
[interlace]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L487-L557
[exponents]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L562-L651
[hook]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/NormBound.lean#L295-L351
[integer-map]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/IntegralMap.lean#L259-L364
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/NormBound.lean#L649-L707
[span]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/IntegralMap.lean#L366-L457
[general]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/Branching/IntegralMap.lean#L459-L519
[columns]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L647-L748
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L767-L803
[gauges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L281-L393
[consumer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L393-L424
[step02]: milestone-02-field-places-levels.md
[step12]: theorem-a-squared-norm.md#from-a-short-source-to-the-projected-target
[level-prime]: level-prime-colength-and-gauge.md
[control]: ../calculations/reading/check_integral_branching.py
