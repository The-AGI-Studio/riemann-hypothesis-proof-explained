# The Riemann hypothesis from one fixed arithmetic bound

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

**Working paper, 28 December 2026. Conditional reduction for mathematical review.** This is an exposition of the zeta consequence of the Alpöge–Claude argument. The proof below establishes the implication from the two explicit arithmetic inputs. It does not establish those inputs here or claim priority for the result. The [audit of the original source](evidence.md) is separate.

**What is shortened.** We need one modulus for the estimate, the principal character for the final contradiction, and no reflection theorem for general Dirichlet functions. We still need the sum over all characters of that one modulus. In the positive-transform step a nearest-pole argument replaces the discussion of the abscissa of convergence. This change is an expository choice. It makes no novelty claim.

## 1. Target and hypotheses

Write $`\zeta`$ for the meromorphic continuation of the Riemann zeta function. Suppose $`\zeta(\rho)=0`$, $`\rho\ne1`$, and $`\rho`$ is not a negative even integer. We want to prove $`\Re\rho=1/2`$.

Fix $`q=18480`$, $`a=q/2-1=9239`$ and $`h=\varphi(q)=3840`$. Indeed $`q=2^4\cdot3\cdot5\cdot7\cdot11`$, so $`h=8\cdot2\cdot4\cdot6\cdot10`$. Since $`q-2a=2`$ and $`a`$ is odd, $`(q,a)=1`$. Also $`a\equiv7\bmod 8`$. For a prime $`d\equiv a\bmod q`$, let $`\eta(n)=(n/d)`$ be the Legendre symbol and put

```math
w_d(n)={\bf1}_{n\equiv 1\bmod q}\Lambda(n)(1-\eta(n)),\qquad
 R_d(x)=\sum_{n\le x}w_d(n)(1/n-1/x)-\frac{\log x}{h}-c_d,\quad x\ge1.
```

Here $`\Lambda(p^k)=\log p`$ for prime $`p`$ and $`k\ge1`$, with value zero elsewhere. For each character $`\chi\bmod q`$, let $`E_\chi(s)`$ be $`L(s,\chi)`$, multiplied by $`s-1`$ for the principal character only, with the value at 1 given by continuity. Apply the same convention to the twists at modulus $`qd`$. Each $`\chi\eta`$ is nonprincipal. By the Chinese remainder theorem a unit can be 1 modulo $`q`$ and a nonsquare modulo $`d`$. Its twisted value is then −1.

All sums indexed by $`\chi`$ below are over the $`h`$ characters modulo $`q`$. Set

```math
G(s)=\frac{1}{h}\left[\sum_\chi
  \left(\frac{E'_{\chi\eta}}{E_{\chi\eta}}(s)-\frac{E'_\chi}{E_\chi}(s)\right)-1\right],
 \qquad c_d=G(1).
```

The Euler products, continuation of Dirichlet $`L`$-functions and Dirichlet nonvanishing at 1 are used in their classical forms. Each $`E`$ is holomorphic for $`\Re s>0`$, is nonzero for $`\Re s>1`$, and is nonzero at 1, where the principal factor has value $`h/q`$. Conjugate characters pair off, so $`c_d`$ is real.

**A. Arithmetic input.** For each such $`d`$ and every $`\varepsilon>0`$, for all sufficiently large real $`x`$, possibly depending on both parameters,

```math
R_d(x)\le x^{-1/2+\varepsilon}.
```

This is the fixed-$`q`$ case of [OneSidedBound, lines 200–202](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L200-L202). The [two-cutoff calculation](milestone-02-prime-remainders.md) traces its dependence on the earlier construction. This is the major outstanding burden for a self-contained account.

**B. Auxiliary-prime input.** For $`1/2<\beta<1`$ and finite $`H\ge0`$, there is a single prime $`d\equiv a\bmod q`$ for which all $`E_{\chi\eta}`$ are nonzero in $`\Re s\ge\beta,\ |\Im s|\le H`$. See [the auxiliary-prime argument, Lemma 3](one-sided-zero-criterion.md) and the [formal use](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L53-L64). This analytic input has a separate derivation and dependencies. It is not justified by the choice of the residue class alone.

## 2. A short positive-transform lemma

Let $`F`$ be meromorphic on $`\Re s>\beta`$, with at most simple poles. Assume that sufficiently far to the right it is the absolutely convergent Laplace transform of a nonnegative locally integrable function $`f`$. If every real pole there in the half-plane $`\Re s>\beta`$ has nonpositive residue, then $`F`$ has no pole in that half-plane.

**Proof.** Suppose $`p`$ is a pole, with $`u=\Re p>\beta`$. Choose a real $`b`$ so far to the right that the integral converges in a neighbourhood of $`b`$, and $`|b-p|<b-\beta`$. Squaring shows the latter condition is $`2b(u-\beta)>|p|^2-\beta^2`$, attainable since $`u>\beta`$.

There is a nearest pole $`p_0`$ to $`b`$ in the closed disc of radius $`|b-p|`$, since the disc is compact in the half-plane and poles are isolated. Write $`r=|b-p_0|>0`$. The Taylor series of $`F(b-z)`$ converges for $`|z|<r`$ and its coefficients are

```math
a_j=\frac1{j!}\int_0^\infty v^j f(v)e^{-bv}\,dv\ge0.
```

Indeed, at $`b`$ one may differentiate under the integral, since for each $`j`$ the factor $`v^j`$ is dominated by a constant times $`e^{\delta v}`$ for some $`\delta>0`$ with convergence at $`b-\delta`$. The integral is only needed near the centre.

For $`0<t<1`$, positivity and the triangle inequality give

```math
|F(b+t(p_0-b))|\ \le\ \sum_{j\ge0}a_j(tr)^j=F(b-tr).
```

The left side tends to infinity as $`t\uparrow1`$. Thus $`F`$ must have a pole at the real point $`b-r>\beta`$. Approaching it from the right gives positive divergence. As the pole is simple, its residue is strictly positive, contradicting the hypothesis. $`\square`$

## 3. A hypothetical zero forces a forbidden pole

Suppose $`\sigma=\Re\rho>1/2`$. Since the Euler product precludes zeros for $`\sigma>1`$, we have $`\sigma\le1`$. Take $`\beta=(\sigma+1/2)/2`$, then choose $`d`$ by B with $`H=|\Im\rho|`$. Apply A with $`\varepsilon=\beta-1/2`$. In particular, $`R_d(x)\le x^{\beta-1}`$ eventually.

For $`\Re s>1`$, the absolutely convergent logarithmic derivatives of the Euler products and character orthogonality give

```math
\sum_{n\ge1} w_d(n)n^{-s}
 =\frac1h\sum_\chi\left(\frac{L'_{\chi\eta}}{L_{\chi\eta}}-\frac{L'_\chi}{L_\chi}\right)(s)
 =G(s)+\frac{s}{h(s-1)}.
```

Indeed the character average selects $`n\equiv1\bmod q`$. Replacing the principal $`L`$ by $`E`$ adds $`1/(s-1)`$ to its logarithmic derivative. The correction after subtracting it and including the constant in $`G`$ is $`(1+1/(s-1))/h`$.

For $`\Re s>2`$ the integral of $`(1/n-e^{-v})e^{(1-s)v}`$ from $`\log n`$ to infinity is $`n^{-s}/[s(s-1)]`$, by integrating the two exponentials. Since $`0\le w_d(n)\le 2\log n`$, absolute convergence permits summation under the integral. Subtract the transforms of $`v/h`$ and $`c_d`$. This gives

```math
\Phi(s)=\int_0^\infty R_d(e^v)e^{(1-s)v}\,dv
 =\frac{G(s)/s-G(1)}{s-1}.
```

The right side continues the transform meromorphically to $`\Re s>0`$. The singularity at 1 is removable. At any other point $`z`$ there are at most simple poles. The logarithmic derivative of $`(s-z)^m U(s)`$, with $`U(z)\ne0`$ holomorphic locally, has residue $`m`$. Therefore

```math
\operatorname{Res}_z\Phi =
 \frac{\sum_\chi(\operatorname{ord}_z E_\chi-\operatorname{ord}_z E_{\chi\eta})}
 {h\,z(1-z)}.
```

At a real $`z`$ between $`\beta`$ and 1 all twisted orders vanish by B, and the denominator is positive. Thus every such residue is nonnegative. Above 1 all orders vanish by the Euler products.

The function $`R_d`$ is continuous since each new term enters with weight factor zero. The eventual inequality, together with boundedness on the initial compact interval, gives a finite $`K\ge1`$ such that $`f(v)=K e^{\beta v}-e^vR_d(e^v)\ge0`$ for all $`v\ge0`$. The Laplace transform of $`f`$ for $`\Re s>2`$ is $`F(s)=K/(s-\beta)-\Phi(s)`$. Every real residue in $`\Re s>\beta`$ is nonpositive. Section 2 therefore excludes all poles there. In particular $`\Phi`$ is regular at $`\rho`$.

By B the twisted orders vanish at $`\rho`$ as well. Since $`\rho\ne0,1`$, the residue identity gives $`\sum_\chi\operatorname{ord}_\rho E_\chi=0`$. The summands are nonnegative integers. But the principal term comes from

```math
E_{\chi_0}(s)=(s-1)\zeta(s)\prod_{\ell\mid q,\ \ell\ {\rm prime}}(1-\ell^{-s}).
```

It vanishes at $`\rho`$, since the product is finite and each factor is nonzero for $`\Re\rho>0`$. Its order is positive, a contradiction. Thus no such right-hand zero exists.

## 4. The other side, following the original release

Suppose instead $`\Re\rho<1/2`$ and put $`w=1-\rho`$. Then $`\Re w>1/2`$ and $`w\ne1`$ since $`\zeta(0)=-1/2`$. The classical functional equation reads

```math
0=\zeta(1-w)=2(2\pi)^{-w}\Gamma(w)\cos(\pi w/2)\zeta(w).
```

The exponential and gamma factors are finite and nonzero. Section 3 gives $`\zeta(w)\ne0`$. For the cosine to vanish we must have $`w=2k+1`$ for an integer $`k`$. Its real part forces $`k\ge0`$, and $`w\ne1`$ forces $`k\ge1`$. Hence $`\rho=-2k`$, excluded. The only possible real part is $`1/2`$. $`\square`$

At the [original source, RhOfRight, lines 5–62](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/GammaFactorNonvanishing/RhOfRight.lean#L5-L62), the same exceptional cases are discharged individually. The original obtains right-hand nonvanishing by specialising a much stronger theorem to modulus 1. Sections 1–3 give a different, zeta-only exposition via the shorter development at a fixed auxiliary modulus. We make no claim that the two argument trees are identical.

**Remaining work.** A reader can test the reduction without Lean using the stated inputs. A referee still needs the proof of A through all three arithmetic estimates, the complete justification of B and the classical results cited here. This is not a complete manuscript for the Millennium Prize. Next, the mathematics author must trace the C23 transfer inside A while preserving the independent review record.
