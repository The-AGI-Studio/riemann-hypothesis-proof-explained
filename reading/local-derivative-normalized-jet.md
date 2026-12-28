# Normal form of the normalized jet

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Milestone 04, audit row 6. Derivation, 1 December 2026.

Fix the field, CM curve and coefficient embedding $`\iota_p`$ of the
[level-one lemma](local-derivative-standard-data-level-one.md).
Let $`p`$ be inert or ramified in $`K`$, and normalize the valuation by
$`v(p)=1`$. Write $`\mathcal O`$ for the valuation ring of $`\mathbf C_p`$.
Let $`V`$ be a standard hermitian space, $`f`$ standard data of level one
on $`V`$, and $`c\in\mathbf C`$ with $`|\iota_p(c)|\le1`$.
The jet $`J_t(f)`$ is the Taylor series of the theta function at $`tz`$.
Put

```math
a=\frac{{\rm areaScale}}{{\rm cmPeriod}},\qquad
 \rho_0={\rm periodFactor},\qquad
 {\rm jetScale}=\rho_0 a,\qquad A=\iota_p(c\rho_0).
```

A bar on a complex coefficient denotes complex conjugation before
applying $`\iota_p`$. The embedding of a series acts on its coefficients.

| Input | Hypothesis and use | Source |
| --- | --- | --- |
| Field and periods | Every prime dividing $`q_1`$ splits in $`K`$. The finite idele $`\alpha`$ satisfies $`\alpha^{-1},q_1\alpha\in\widehat{\mathcal O}_E`$. The period factor is the vacuum root divided by the Chowla–Selberg unit. | [Field hypotheses](local-derivative-standard-data-level-one.md) · [Idele denominator][idele] · [Period definitions][period] |
| Vacuum root | For the chosen $`\iota_p`$ and a place label $`\tau`$, the vacuum root generates the $`\iota_p`$-integral span of the numbers $`\overline{\Phi_\tau(y)}`$ with $`y\in E`$ and $`\alpha y\in\widehat{\mathcal O}_E`$. The Chowla–Selberg unit has $`p`$-adic norm one. | [Span of the vacuum root][span] · [Unit proof][unit] · [Liu, Proposition 13.1][liu-period] |
| Level-one jet | At scale $`a`$, the jet reads as a theta product times $`H=G((y(L_j))_j)`$, with an integral parameter series $`G`$, a finite integral resolution above $`p`$, and natural multiplicities. | [Row 5](local-derivative-standard-data-level-one.md) · [Standard-data application][application] |
| Theta-product normal form | That resolution and parameter series give the normal form at a single $`\varpi`$ fixed for the curve and coefficient reading, with integral prefactor and integral $`\lambda_{er}`$. | [Row 4](local-derivative-theta-product-normal-form.md) |
| Jet scaling | A Taylor coefficient of multi-index $`\beta`$ at scale $`t`$ is $`t^{\vert \beta\vert }`$ times its scale-one coefficient. The series may be rescaled before or after the coefficient embedding. | [Jet scaling][jet] · [Standard-data application][application] |

**Lemma.** Let $`F_c(z)=\iota_p(J_{c\,{\rm jetScale}}(f))(z)`$.
For the $`\varpi`$ and $`\lambda_{er}`$ of row 4, put

```math
c_\varpi=\frac{\varpi^{p+1}}p,\qquad
 \lambda^{(c)}_{er}=A^{(p^e+1)p^r}\lambda_{er}.
```

Then $`\lambda^{(c)}_{er}\in\mathcal O`$, and there is
$`B_c\in\mathcal O[[z]]`$ such that

```math
F_c(\varpi z)=B_c(z)\exp\!\left(
   c_\varpi\sum_{e\in I_p^\circ}\sum_{r\ge0}
             \lambda^{(c)}_{er}\Gamma_e(z)^{p^r}\right),\qquad
 \Gamma_e(z)=\sum_{\tau,i}z_{\tau,i}^{p^e}z_{(-p^e)\tau,i}.
```

Here $`I_p^\circ`$ consists of the odd exponents for inert $`p`$ and all
nonnegative exponents for ramified $`p`$. The valuation of $`\varpi`$ is
$`1/(p^2-1)`$ in the inert case and $`1/(2p-2)`$ in the ramified case.
The same $`\varpi`$ works for every $`f`$ and $`c`$ under these hypotheses.
[Liu, Theorem 13.20][liu] · [Formal application][application]

## 1. The integral scalar and the base jet

Since $`p`$ is nonsplit, $`p\nmid q_1`$. To see why the period factor is a
unit, let $`u`$ denote the vacuum root and take the place label used in
the [unit proof][unit]. Every generator $`\overline{\Phi_\tau(y)}`$ of
its span is integral after applying $`\iota_p`$. Indeed,
$`y=\alpha^{-1}(\alpha y)`$ is integral at all finite places. Hence
$`|\iota_p(u)|\le1`$. The span contains $`q_1`$ because $`q_1\alpha`$
is integral and $`\Phi_\tau`$ fixes the rational integer $`q_1`$.
Thus $`q_1=b u`$ with $`|\iota_p(b)|\le1`$, giving

```math
1=|\iota_p(q_1)|=|\iota_p(b)|\,|\iota_p(u)|
 \le|\iota_p(u)|.
```

The Chowla–Selberg denominator has norm one as well, so
$`|\iota_p(\rho_0)|=1`$ and $`A\in\mathcal O`$.

Write $`F_*(z)=\iota_p(J_a(f))(z)`$. For a monomial $`z^\beta`$,
replacing $`a`$ by $`c\rho_0 a`$ multiplies its complex Taylor coefficient
by $`(c\rho_0)^{|\beta|}`$. Applying the embedding multiplies the
corresponding coefficient of $`F_*`$ by $`A^{|\beta|}`$. This is exactly
the coefficient of $`F_*(Az)`$, including degree zero, so
$`F_c(z)=F_*(Az)`$.

## 2. Substitute in the whole factorization

Row 5 puts $`F_*`$ in the class to which row 4 applies. At its chosen
scale,

```math
F_*(\varpi z)=B(z)\exp(c_\varpi\Xi(z)),\qquad
 \Xi(z)=\sum_{e,r}\lambda_{er}\Gamma_e(z)^{p^r},
 \qquad B\in\mathcal O[[z]].
```

The two scalar substitutions commute, so $`F_c(\varpi z)=F_*(\varpi Az)`$.
Take $`B_c(z)=B(Az)`$. Its coefficient of $`z^\beta`$ is the integral
coefficient of $`B`$ multiplied by $`A^{|\beta|}`$, and is integral.
Each monomial in $`\Gamma_e`$ has total degree $`p^e+1`$. Thus

```math
\Gamma_e(Az)^{p^r}=A^{(p^e+1)p^r}\Gamma_e(z)^{p^r}.
```

Only finitely many pairs $`(e,r)`$ can contribute in any bounded total
degree. The exponent has zero constant term, so substitution commutes
with the formal exponential by expanding it degree by degree. This
gives the asserted formula with the original $`c_\varpi`$. The proof
uses only scalar substitution and needs no matrix substitution estimate.
[Coupling rescaling][couplings] · [Normal-form rescaling][rescale]

When $`A=0`$, all the displayed coefficient powers are positive, the
exponent is zero, and $`B_c=B(0)=F_*(0)`$. When $`A`$ is a unit, any
unit $`\lambda_{er}`$ from row 4 remains a unit. When $`v(A)>0`$,
every nonzero $`\lambda^{(c)}_{er}`$ has strictly positive valuation.
The normal form requires integrality.

## 3. A degree-twelve check

Use the inert $`p=3,\ e=1`$ partner cycle $`1\to4\to2\to1`$ from
[row 3](local-derivative-coupling.md). On one coordinate write the
three variables as $`x,y,w`$ in that order and set $`w`$ and all other
variables to zero. The surviving coupling is $`x^3y`$. To check the
scaling rule, take the sample exponent term with $`r=1`$ and coefficient
$`1`$, and set $`A=3`$. Direct substitution gives

```math
((3x)^3(3y))^3=3^{12}x^9y^3=531441\,x^9y^3 .
```

The exponent $`(3+1)3=12`$ matches. Using $`3+1=4`$ would instead give
$`81\,x^9y^3`$, which already fails in the exponent before multiplying
by $`c_\varpi`$. An integral prefactor $`1+x`$ becomes $`1+3x`$, and
the same substitution at $`A=0`$ gives prefactor $`1`$ and zero exponent.

[idele]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L323-L338
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L98-L126
[span]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L291-L319
[unit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L339-L368
[jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Resolution.lean#L190-L200
[application]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L159-L193
[couplings]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L88-L126
[rescale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L166-L200
[liu-period]: https://hexagonmath.org/pdf/2611.01236v1#page=59
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=67
