# Degree-limited substitution for the local derivative series

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author proof for milestone 04, audit row 7. The input is the normal
form of [row 4](local-derivative-theta-product-normal-form.md), applied
to the level-one jet in [row 6](local-derivative-normalized-jet.md).
The conclusion concerns coefficients through a fixed nonnegative total
degree $`B`$.

Fix a prime $`p`$ and use $`v(p)=1`$ on $`\mathbf C_p`$, with $`v(0)=+\infty`$
and $`|a|=p^{-v(a)}`$. Write $`\mathcal O=\{a:v(a)\ge0\}`$. Let $`\Phi`$
and $`I`$ be finite index sets, and write $`z_{\tau,i}`$ for the series
variables. For each $`e`$ in a set $`S`$ of nonnegative integers, let
$`{\rm pr}_e:\Phi\to\Phi`$ give the partner place. Put

```math
\Gamma_e(z)=\sum_{\tau\in\Phi,\ i\in I}
   z_{\tau,i}^{p^e}z_{{\rm pr}_e(\tau),i},\qquad
 \Xi(z)=\sum_{e\in S,\ r\ge0}\lambda_{er}\Gamma_e(z)^{p^r},\qquad
 c_\varpi=\frac{\varpi^{p+1}}p.
```

Every term in $`\Gamma_e`$ has total degree $`p^e+1`$. In the normal form
applied here the partner is $`(-p^e)\tau`$ and $`S`$ is the set of odd
nonnegative exponents at inert primes and all nonnegative exponents at
ramified primes. The substitution argument itself allows any such maps
and any $`S`$. [Coupling and normal form][definition]

| Hypothesis | Meaning and source |
| --- | --- |
| Normal form | $`F(\varpi z)=W(z)\exp(c_\varpi\Xi(z))`$, with $`W\in\mathcal O[[z]]`$ and each $`\lambda_{er}\in\mathcal O`$. [Row 4](local-derivative-theta-product-normal-form.md) gives the form and [row 6](local-derivative-normalized-jet.md) gives it for the level-one jet. |
| Size at $`\pi`$ | $`\pi\in\mathcal O`$ and $`v(c_\varpi\pi)\ge 1/(p-1)`$, or equivalently $`\lvert c_\varpi\pi\rvert\le p^{-1/(p-1)}`$. The CM choices give equality. For inert $`p`$, $`v(\varpi)=1/(p^2-1)`$, $`\pi=p`$ and $`v(c_\varpi\pi)=(p+1)/(p^2-1)`$. For ramified $`p`$, $`v(\varpi)=1/(2p-2)`$ and $`v(\pi)=1/2`$, giving $`(p+1)/(2p-2)-1+1/2=1/(p-1)`$. [Row 4](local-derivative-theta-product-normal-form.md) · [Exponential bound][exp-bound] |
| Substitution | Each $`Z_{\tau,i}(t)`$ lies in $`\mathcal O[[t]]`$ with zero constant term. Here $`t`$ is a finite tuple of new variables. [Substitution of the normal form][subst] |
| Coupling divisibility | For $`B\ge1`$ and every $`e\in S`$ with $`p^e\le B`$, every coefficient of $`\Gamma_e(Z)`$ is a multiple of $`\pi`$ in $`\mathcal O`$. [Liu, Proposition 12.2(d)][liu] · [Pinned coefficient bound][cutoff] |

**Lemma.** Under these hypotheses, each coefficient of $`F(\varpi Z(t))`$
of total degree at most $`B`$ belongs to $`\mathcal O`$. For $`B=0`$,
the constant coefficient is $`W(0)`$, with no coupling condition.

## 1. Which terms can contribute

Each factor $`Z_{\tau,i}`$ starts in degree at least one, with the zero
series allowed. Thus each product in $`\Gamma_e(Z)`$ starts in degree
at least $`p^e+1`$. Its $`p^r`$-th power starts in degree at least
$`(p^e+1)p^r`$. In any fixed degree there are finitely many eligible
pairs $`(e,r)`$, so substituting into $`\Xi`$ is a coefficientwise
operation. The resulting series $`G(t)=\Xi(Z(t))`$ has constant zero.

If $`p^e>B`$, every coefficient of that term through degree $`B`$ is
zero. For each remaining $`e`$ the hypothesis gives
$`\Gamma_e(Z)=\pi H_e`$ with $`H_e\in\mathcal O[[t]]`$, by choosing an
integral quotient coefficient by coefficient. The $`p^r`$-th power
has a factor $`\pi^{p^r}`$, so it still has a factor $`\pi`$ after
multiplication by $`\lambda_{er}`$. Summing in any degree through
$`B`$ gives a multiple of $`\pi`$. For positive $`B`$,
$`p^e\le B`$ is the same condition as $`e\le\lfloor\log_p B\rfloor`$
in the pinned statement. At $`p^e=B`$ the lowest possible degree is
already $`B+1`$. We retain the source's inclusive hypothesis.
[Order and divisibility][cutoff]

## 2. The factorial and the prefactor

Let $`\alpha=(\alpha_1,\ldots,\alpha_m)`$ be the exponent of a
monomial $`t^\alpha`$, and $`d=\sum_j\alpha_j\le B`$. Since $`G(0)=0`$,
the coefficient of $`t^\alpha`$ in $`\exp(c_\varpi G)`$ uses only
terms $`c_\varpi^kG^k/k!`$ with $`0\le k\le d`$. For $`k\ge1`$,
every contributing product in $`G^k`$ uses $`k`$ coefficients of
positive degree, each of degree at most $`d`$. Each carries a factor
$`\pi`$. Accordingly the coefficient in $`c_\varpi^kG^k/k!`$ has
valuation at least

```math
k\,v(c_\varpi\pi)-v(k!)
 \ \ge\ \frac{k}{p-1}-\frac{k-s_p(k)}{p-1}
 \ =\ \frac{s_p(k)}{p-1}\ >\ 0,
```

where $`s_p(k)`$ is the sum of the base-$`p`$ digits of $`k`$.
Here $`v(k!)=\sum_{j\ge1}\lfloor k/p^j\rfloor`$ counts the factors
of $`p`$ in $`1,\ldots,k`$. Writing $`k`$ in base $`p`$ turns this
sum into $`(k-s_p(k))/(p-1)`$. When $`c_\varpi\pi=0`$, the
considered coefficients for $`k\ge1`$ are zero. The $`k=0`$ term
is the constant $`1`$. All exponential coefficients through degree
$`B`$ are therefore integral. [Factorial estimate][exp-bound] ·
[Liu, Lemma 12.1][liu]

Substitute $`z=Z(t)`$ in the normal form. Integral, zero-constant
substituends make each coefficient of $`W(Z)`$ a finite sum of
integral products. For the same degree reason, substitution commutes
with the formal exponential, giving

```math
F(\varpi Z)=W(Z)\exp(c_\varpi G).
```

The coefficient of $`t^\alpha`$ in this product uses pairs of
monomials whose exponent vectors add to $`\alpha`$, and each
exponential monomial therefore has degree at most $`d`$. Each
product is integral, and their finite sum is integral. At $`B=0`$
only $`W(Z)(0)\cdot1=W(0)=F(0)`$ occurs, independently of the
couplings. [Product bound][cutoff] · [Liu, Proposition 12.2(c–d)][liu]

## 3. A check at the inert prime 3

Take $`p=3`$, $`\pi=3`$, and $`\varpi^8=3`$, so that
$`v(c_\varpi)=v(\varpi^4/3)=-1/2`$ and $`c_\varpi^2=1/3`$.
Use the partner cycle $`x\to y\to w\to x`$ of
[row 3](local-derivative-coupling.md). Take the lone nonzero coupling
coefficient $`\lambda_{1,0}=1`$, put $`w`$ and all other coordinates
equal to zero and choose $`W=1+x`$. The original coupling on
$`x,y,w`$ is $`x^3y+y^3w+w^3x`$.
For $`B=12`$, substituting $`x=t,\ y=3t,\ w=0`$ gives
$`G=3t^4`$ and $`W(Z)=1+t`$. Put $`a=3c_\varpi`$. Through degree
12 the product is

```math
(1+t)\left(1+a t^4+\frac{a^2}{2}t^8+\frac{a^3}{6}t^{12}\right)
 \pmod{t^{13}}.
```

The valuations of the coefficients at degrees $`4,8,12`$ are
$`1/2,1,1/2`$. The prefactor adds coefficients at degrees $`1,5,9`$
with valuations $`0,1/2,1`$. At degree zero the coefficient is $`1`$.

Now use $`x=t,\ y=t,\ w=0`$, changing only the $`y`$ factor.
The coupling is $`t^4`$, whose coefficient is a unit. The degree-four
coefficient of the product is $`c_\varpi`$, of valuation $`-1/2`$.
The same substitution gives an integral series through degree $`3`$,
where the coupling has yet to contribute. This detects the missing
divisibility at degree $`4`$ without changing $`p`$, the scale, the
partner map or the prefactor.

The lemma starts with a given substitution. The later application
requires directions whose ordered, power-weighted pairings give the
coupling divisibility. The formal route first expands the linear
substitution and then supplies the required factors by the pairings
and the row charges. This construction is a separate input to the
application. [Linear directions and pairings][pairings] ·
[Charged directions][charges]

[definition]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L34-L54
[exp-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L128-L138
[subst]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L166-L184
[cutoff]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L225-L284
[pairings]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L247-L302
[charges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L334-L358
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=51
