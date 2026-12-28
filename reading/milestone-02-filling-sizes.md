# The sizes of the filling data for Theorem B

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Theorem B uses a Poincaré series to turn forms on the definite group of $`X_0`$
into forms on the group of $`Y_0`$. The filling data specify the congruence
level and the local Bessel systems used to build the series. This chapter
traces the sizes that make those data admissible and follows them to the two
estimates used in the spanning argument.

Fix any admitted datum $`D`$. The argument is uniform in $`D`$ and in its
infinite places. Write $`L=\log b`$, $`y=\log x`$, $`a=xb`$;
$`m=2(\varrho+1)`$, $`n=\varrho+1`$, and $`r=k+2\varrho+1`$. Here $`r`$
is the rank of $`Y_0`$, $`k`$ the rank of $`X_0`$, and $`f`$ the number
of infinite places of the CM field $`E`$, so $`[E:\mathbb Q]=2f`$.
The admitted-data construction supplies

```math
\sqrt{x}\le m\le2\sqrt{x},\quad
 x^5\le r\le3x^5,\quad x^5/2\le k\le r,\quad
 x^{11}\le f\le x^{12},\quad x^{10}\le \mathrm{rd}_E\le x^{12}.
```

In particular the estimate for $`k`$ uses $`m\le r/2`$.
The scale inequalities give $`L\le x^{1/100}`$, $`L\ge 10^{12}y`$, and
$`y\ge10^{14} C_0`$, where $`C_0\ge64`$ is the constant fixed in the
construction. For the upper bound on $`f`$, the source gives
$`f\le e^{C_0}x^{11}L^{1/5}`$. Since $`C_0\le10^{-14}y`$, this is at most
$`x^{11+10^{-14}+1/500}\le x^{12}`$. Use $`b\ge x^{10^{12}}`$ for every
polynomial comparison below.

[Admitted-data construction](milestone-02-field-places-levels.md) ·
[Exact source map](milestone-02-filling-sizes-map.md)

## The abstract filling record

| Required comparison | From the admitted datum | Receiving part |
| --- | --- | --- |
| $`\varrho\ge10^5`$, $`1000(2\varrho+2)^9\le k\le f`$, $`1000(2\varrho+2)\le k`$ | $`\varrho\ge\sqrt{x}/2-1`$; $`1000m^9\le512000x^{9/2}\le x^5/2`$; $`k\le3x^5\le f`$. | Shape and rank hypotheses of the abstract filling record. |
| $`2^{-\varrho}\le b^{-6}`$, and the separate reserve $`b^{10}\le2^\varrho`$ | Since $`\log2>1/2`$, $`\varrho\log2\ge\sqrt{x}/4-1/2\ge 10x^{1/100}\ge10L`$. | The six-log comparison enters the sieve. The stronger instance records a ten-log lower bound for $`2^\varrho`$. |
| $`n[E:\mathbb Q]\le2^{2\varrho}`$ | $`\log(2fn)\le\log 2+(25/2)y\le\sqrt{x}/2-1\le2\varrho\log 2`$. | Ideal-zeta count in the filling level and in the count of corank lattices. |
| $`(200fk\,\mathrm{rd}_E)^{1000}\le b`$ | $`200fk\,\mathrm{rd}_E\le600x^{29}\le x^{30}`$, so the thousandth power is at most $`x^{30000}`$. | Field and rank size in the abstract record. |
| $`f\le b/1000,\ k\le b,\ \mathrm{rd}_E\le b,\ n\le b,\ 1000\le b,\ 1\le b`$ | The displayed polynomial bounds and $`b\ge x^{10^{12}}`$. | Base and field sizes in the same record. |
| $`10^{10}n^4\le n^6,\ 3n^6+12\le n^7\le k`$ | $`n\ge10^5`$ gives the first inequality and $`n\ge4`$ the middle one. Also $`n\le\sqrt{x}`$ gives $`n^7\le x^{7/2}\le x^5/2`$. | Finite sieve. |
| $`b^{10}\le p_i\le b^{11}\ (i=0,1)`$, $`b^{19}\le M\le b^{23}`$, $`5\le N`$ | The two prime windows give the sharper $`b^{20}\le M=p_0p_1\le b^{22}`$. The calculation below gives $`N\ge b^m`$ with $`m>101`$. | The reductions at $`p_0,p_1`$, the abstract $`M`$ bounds, and separation of the prime $`N`$ from both. |

For the finite part, the datum supplies $`\pi_N\bar\pi_N=N`$, with one side of
each split pair in its support, and $`f`$ chosen places above each $`p_i`$.
The different has the purely imaginary generator $`\delta_E`$ from the same
datum. Both components of each conjugate pair are needed to test divisibility
of an integral adele by $`p_i`$. Each $`p_i`$ is unramified, so this is the
vanishing test modulo its maximal ideals. Because the two rational primes
are distinct, imposing both tests is equivalent to divisibility by $`M`$.
The source level is the free level $`D.\mathrm{levelX}(0)`$. It is the
preimage of $`K(M)`$ in $`U(X_0)`$: both sides impose congruence modulo
$`\pi_N`$ and identity reduction at the chosen places. The congruence provides
integrality. Surjectivity of the target lattice reduction is a separate
statement: lift the residue tuple and use the fitted finite frame to read the
same reductions. The equality of levels alone would give no surjectivity.

## The real-place Bessel system

At a fixed real place $`v`$ of the real subfield, write $`\lambda=2s_v`$
for the **doubled** row parameter $`D.\mathrm{paramW}(v)`$ and write
$`\Delta=2r^8`$. The half-parameter has a stem of $`k-1`$ consecutive
entries $`k/2-1-i`$, all with positive sign. Its other entries are
$`r^8-\kappa_{i+2-k}`$, where
$`\kappa_j=w_v+j\Delta+r^8`$ for the unshifted weight $`w_v=D.\mathrm{weight}(v)`$.
The first tail entry is $`-w_v-\Delta`$; the last stem entry is $`1-k/2`$.
The difference across that join is at least $`\Delta`$ because $`w_v\ge k/2`$
by the admitted weight scale. Consecutive tail entries differ by exactly
$`\Delta`$. Thus opposite signs have separation at least $`\Delta`$ in the
half-parameter, or $`2\Delta`$ in the doubled parameter. The stem is strictly
decreasing and the doubled entries are even, as required in odd rank $`r`$.
These are the base-node gap and parity. The large-gap calls require
$`500r^3+r^7\le2r^8`$. The formal-degree formula also needs
$`10r^5\le r^7`$, which holds here. For the all-positive compact parameter,
distinctness and parity apply and there is no opposite-sign pair.

Let $`a_v=\mathrm{columnCount}(v,1)`$, either $`a`$ or zero. Only height
one contributes below rank $`k`$, so the compact lowest type has a single
possibly nonzero weight $`a_v`$, at the position of its largest parameter.
Its doubled entries have the form $`2\,(\text{row weight})+k-1-2j`$,
where $`0\le j<k`$. The bound is $`2a+k-1\le3a`$.
For $`\lambda`$, the base-grid bound is
$`\lceil20b\rceil\le3a`$ because $`a=xb`$.
The compact representation on the values therefore has dimension
$`d_v=\binom{k+a_v-1}{a_v}\le(k+a)^k`$, with dimension one when $`a_v=0`$.
Its continuous unitary realization uses the Schur Gram form. Choosing the
highest-weight vector gives the prescribed matrix coefficient and a unit
vector, by evaluating the coefficient at the identity.

| Input to the local construction | Calculation and direction | Destination |
| --- | --- | --- |
| Shape for the cutoff, with $`R=b^{6n+2}`$, $`s=k-(3n+6)`$ | $`b\ge8nr\ge8r`$, $`b\ge2`$, and $`R\ge b`$. Also $`k\ge n^7`$, $`\varrho\ge10^8`$, and $`10^9n^3+3n+6<k`$, using $`n\le\sqrt{x}`$ and $`k\ge x^5/2`$. Thus $`s>10^9 n^3`$. | Real-place gauge and band limits. The $`10^8`$ floor is stronger than the abstract record's $`10^5`$. |
| Steep parameter and weight at the stationary point | Take the base grid $`z=\mathrm{false}`$, weight $`B_v=\kappa_0=w_v+r^8\ge1`$, and compact weight $`a_v`$. The steepness lemma gives a zero stem in the lowest type and the alternating tail in $`[-3B_v,-B_v]`$. Its comparison $`\Delta^2\le B_v`$ uses $`w_v\ge b x/x_1\ge b^{1-10^{-6}}`$, and $`\Delta^2\le4(3x^5)^{16}`$. | The stationary point theorem, with the distinguished compact position at the weight $`a_v`$. |
| Stationary point margins | $`3B_v+a_v\le6b+xb\le b^2`$ by $`B_v\le2b`$. Put $`H=3a`$ and $`\beta=b^3\ge10^{12}`$. Then $`r+k+H\le6x^5+3xb\le\beta`$. Finally $`10^{30}((r+k)^2\log\beta)^3\le1728\cdot10^{30}r^6L^3\le r^7`$. The last comparison uses $`L^3\le x^{3/100}`$ and $`r\ge x^5`$. | The theorem returns a point of Bessel length at most $`b^{5n}`$ and the period loss $`\beta^{20(r+k)^2}=b^{60(r+k)^2}`$. |
| Normalization and decay of the cut | For the unnormalized average $`W_0`$, the graph period gives $`\mathrm{ballVol}\le b^{60(r+k)^2}\deg_v\Vert W_0\Vert _2^2`$. This gives a nonzero average since the ball has positive volume. The loss exponent plus the ball loss is $`60(r+k)^2+99r^2\le339r^2\le400r^2`$. Also $`b\ge2000`$, $`r\ge100`$, $`r+H+1\le b^4`$, $`f>0`$, and $`3r^3 f\le r^7`$ since $`3x^{12}\le x^{20}\le r^4`$. | The cut-tail construction gives $`W`$ of squared norm $`d_v`$, fixed by the degree-normalized convolution kernel, and gives $`W^\flat`$ with the same scalar normalization. |
| Schur derivatives on the full function | For $`P_{\rm Schur}\ge b^5`$, use $`(r+1)^4(H+r+1+2n^2)\le b^5`$. For example $`r+1\le4x^5`$ and the second factor is at most $`4xb`$, so their product is at most $`1024x^{21}b\le b^5`$. | The Schur estimate for words of length at most $`2n^2`$, with norm factor $`d_v/\deg_v`$. |
| Degree and scaled volume | Each halved Weyl difference is at most $`H\le b^2`$, the denominator is a product of factorials at least one, and there are at most $`r^2`$ factors. Hence $`0<\deg_v\le b^{2r^2}`$. The volume quotient $`\mathrm{vol}\,U(k)/\mathrm{vol}\,U(r)`$ is the product of $`i!/(2\pi^{i+1})`$ for $`k\le i<r`$; each factor is at most $`r^r\le b^r`$. The further factor $`\pi^{(2\varrho+1)k}\le b^{r^2}`$ gives $`\Theta\le b^{2r^2}`$. | The local bound uses $`\deg_v\Theta\le b^{4r^2}`$. |
| Other inputs to the local band limits | $`f\ge4000n`$; the squared norm of the full quotient pairing is $`d_v^2/\deg_v`$; for $`T\ge1`$, the ball estimate is $`\deg_v\,\mathrm{vol}\{\Vert g\Vert \le T\}\le T^{9r^2} b^{99r^2}`$. | Forms $`J_i`$ for the **cut** $`W^\flat`$. The bottom bound is $`(1+b^{-10})/\deg_v`$; the top is positive semidefinite on lists with the same last entry. |

For example, at length $`51`$ with cutoff radius $`100`$, the multiplier
is $`2-2(51/100)=49/50`$. At length $`50`$ it is $`1`$ and at $`100`$ it
is $`0`$. A cut that stays at $`1`$ until radius $`100`$ fails the first
test. In general the cut differs from $`W`$ only at length greater than
$`R/2`$. Its squared distance from $`W`$ on the quotient is at most
$`b^{-2r^3 f}d_v`$. The exponent concerns a squared norm. The cut bound at
this point concerns one place and the pair of functions; the later bound
for a sum of amplitude blocks uses the product over places and the
unfolding.

The analytic inputs at these interfaces are the steep stationary point
and its graph period, conversion of that period to the average, the
formal-degree and reproducing-kernel identities, the cut-tail and Schur
estimates, and the theorem on local band limits. The numerical bounds
above furnish their hypotheses. The coordinate and volume formulas use
their own compact representation and Haar measures.

## The prime window and the consumer

Write $`\bar w=\exp(f^{-1}\sum_v\log w_v)`$. The lower end of the level
window is described by

```math
U_N=m\log\bar w+(m-1)\log(M\mathrm{rd}_E/(2\pi))-\tfrac{15}{2}L,
 \qquad U_N\le\log N\le U_N+\sqrt L.
```

Use the **unshifted** weights $`1\le w_v\le b`$. At the two coarse
endpoints, $`20L\le\log(M\mathrm{rd}_E/(2\pi))\le23L`$ because
$`2\pi\le\mathrm{rd}_E\le b`$ and $`b^{20}\le M\le b^{22}`$.
It follows that $`mL\le U_N\le24mL`$, and $`\sqrt L\le L`$ yields
$`\log N\le30mL`$, hence $`N\le b^{60n}`$. In particular $`N\ge b^{101}`$
and $`N`$ differs from $`p_0,p_1`$. An upper endpoint weakened by one
positive increment violates the chosen window even if it still satisfies
the coarser $`30mL`$ bound.

| Standing hypothesis furnished by $`D`$ | Calculation or named input | Use at the consumer |
| --- | --- | --- |
| Source level is the preimage of $`K(M)`$, and lattice reduction is onto | The congruence and the fitted frame arguments above. | The finite residue action and fitted amplitude blocks. |
| $`2\le\vert \delta_E\vert _v\le b`$, $`1\le\vert \kappa_v^{\rm fr}\vert \le b^{23}`$ | Use the pointwise bound for the actual generator and $`\vert \kappa_v^{\rm fr}\vert =M\vert \delta_E\vert _v/(2\pi)`$. The lower bound follows from $`M\ge b^{20}`$, $`2\le\vert \delta_E\vert _v`$ and $`\pi\le4`$. The upper follows from $`M\le b^{22}`$ and $`\vert \delta_E\vert _v\le b`$. The frame keeps the signed quantity $`\kappa_v^{\rm fr}=M\Phi_v(\delta_E)/(2\pi i)`$. | Real frames and level size. The frame multiplier is distinct from the weight $`B_v`$. |
| $`N\le b^{60n}`$, relative index at least $`(N^k/b)^f`$ | Use the prime window for the first. The exact relative index is $`(N^k-1)^f`$. For $`N^k\ge2`$ and $`b\ge2`$, $`N^k/b\le N^k/2\le N^k-1`$. | The fitted lattice stabilizer, with the index for the $`\pi_N`$ level. |
| Total coordinates $`d=\prod_v d_v\le b^{2kf}`$ | $`k+a\le2xb\le b^2`$; multiply the symmetric-power bounds over the $`f`$ places. Also $`k(k+a)\le6x^6 b\le b^{5/4}`$, so $`1\le d((k-1)!)^f\le b^{5kf/4}`$. | The coordinate budget and the factorial left after telescoping. |
| $`b^{11kf}\le\mathcal D_{\rm main}/\mathcal D_{\rm id}\le(M/b^6)^{kf}`$ | The mass and degree comparison, with the level window, gives a log error at most $`fkL/4`$ around $`fk(\log M-15L/2)+\log(d((k-1)!)^f)`$. Writing $`u=\log M/L\ge19`$, the normalized log ratio is between $`u-31/4\ge45/4>11`$ and $`u-6`$. The identity moment is positive, so multiplication by it preserves both directions. | Main and identity parts of the second moment. The mass/degree comparison is an input to this calculation. |
| Scaled Siegel constant | The frame-mass comparison gives the upper bound $`(1+b^{-9})\mathcal D_{\rm main}\,\deg\,C_{\rm open}^{f}\,\mathrm{vol}(\widehat{\mathcal O}_E)^{-n}(\nu\Lambda/d)^2`$, with $`\nu`$ the unipotent covolume, $`\Lambda`$ the frame scale product and $`\deg=\prod_v\deg_v`$. | The open-cell estimate. This is its own mass and volume input. |

In the fitted coordinates the scaled Poincaré map $`P`$ gives amplitude
blocks for $`P^*\rho(g)P`$ on the product of the residue groups.
The entries are the conjugates of the raw amplitude sums divided by the
positive covolume $`\nu`$. The full local functions occur here. The cut is
used in estimating these full amplitudes. From the amplitude estimates,
unitary finite action and the central projectors for good types, the
spanning proof receives

```math
\|e_0P\,\mathrm{pr}_U\|_{\rm HS}^{\,2}\ge
 \dim U-5b^{-4}D_X,\qquad
 \sum_g\|P^*\rho(g)P\|_{\rm HS}^{\,2}
 \le(1+9b^{-4})\,\mathcal D_{\rm main}.
```

Here $`D_X`$ is the source dimension and
$`\mathcal D_{\rm main}=D_X^2/(\deg\,\mathrm{mass}_r)`$.
The target-dimension bound contains the matching factor
$`\deg\,\mathrm{mass}_r`$, which cancels in the product with the second
moment. Since $`b\ge1000`$, both $`5b^{-4}`$ and $`9b^{-4}`$ are at most
$`1/(8b^2)`$. These are the two estimates for the one-translate lemma;
its iteration gives a finite set of translates $`T`$ missing at most
$`2d_T/b^2`$ dimensions for all source forms. The target dimension $`d_T`$
is positive by applying the near isometry to the full nonzero source,
since $`5b^{-4}<1`$. The iteration bounds

```math
|T|D_X\le\tfrac52(1+\log(b^2/2))d_T\le5\log(1+2b^2)d_T.
```

In the last inequality, both $`1`$ and $`\log(b^2/2)`$ are at most
$`\log(1+2b^2)`$. The ramified-source comparison loses at most
$`fD_X/(N-1)`$ per translate. Here $`N\ge b^{101}`$ and $`f\le b/1000`$
give $`f/(N-1)\le b^{-8}`$. Multiplying by the count bound costs at most
$`5b^{-8}\log(1+2b^2)d_T\le2d_T/b^2`$, since
$`1+2b^2\le b^3`$ and $`15\log b\le 2b^6`$ for the admitted $`b`$.
The ramified translates therefore span at least $`(1-4/b^2)d_T`$, with
$`|T|\dim(\mathrm{src})\le5d_T\log(1+2b^2)`$. The passage uses the named
amplitude estimates and the ramified-source codimension comparison.

[Source map](milestone-02-filling-sizes-map.md) ·
[Liu, Theorems 22.6, 24.15 and 26.8, and §§25.1–25.3](https://hexagonmath.org/pdf/2611.01236v1)
