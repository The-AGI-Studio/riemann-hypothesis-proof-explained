# From a signed bound on primes to the critical line

**A conditional paper and reading companion to the Alpöge–Claude proof**
The Million Dollar AI Studio Ltd. · AI-assisted working edition · 28 December 2026

[First numerical example](first-term.md) · [Step index](route.md) · [School course](school-reader.md) · [Evidence and limits](evidence.md)

## Abstract

We isolate the ordinary Riemann hypothesis from the stronger result about Dirichlet characters. A single modulus suffices. The main geometric comparison uses a single family of forms and yields a signed bound. Nonnegativity of the uncentred weights transfers it from integer to real cutoffs. A second ingredient chooses an auxiliary prime after one specifies a rectangle where twisted zeros could interfere. A positive-transform argument then excludes zeros to the right of the critical line. The functional equation handles the left side.

We prove these implications subject to stated inputs. The long geometric and analytic constructions are developed in the accompanying notes with explicit imports. They are not all reconstructed from first principles here. Our changes of argument, including a calculation for one restricted second moment, have not been formalized in Lean. The underlying formal proof is due to Levent Alpöge working with Claude. See [the formal statement and certification](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

## 1. What is the theorem?

For a complex number $`s=\sigma+it`$ with $`\sigma>1`$, define $`\zeta(s)=\sum_{n=1}^\infty n^{-s}`$. Use its meromorphic continuation elsewhere. The original series cannot be substituted in the critical strip. A zero is a point where the continued function vanishes. We prove the following conditional assertion.

**Theorem.** Given the common-family estimates and choice of data in §2, the two fixed-modulus tail estimates in §3, the auxiliary-prime input in §4 and the classical analytic facts specified below, every zero of $`\zeta`$ other than the negative even integers has real part $`1/2`$.

The [original release](ORIGINAL-RH-LAST-DEDUCTION-20261228.md) reaches this conclusion by a more general theorem. We follow a specialized argument based on the [shorter formalization](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207). The two formal developments are separate.

Put $`q=18480=2^4\cdot3\cdot5\cdot7\cdot11`$. There are $`h=8\cdot2\cdot4\cdot6\cdot10=3840`$ invertible residue classes. Fix a prime $`d\equiv9239\pmod q`$. Let $`\eta_d(n)`$ be 0 if $`d\mid n`$, 1 for a nonzero square modulo $`d`$, and $`-1`$ otherwise. Let $`\Lambda(p^j)=\log p`$ for a prime $`p`$ and $`j\ge1`$, zero elsewhere. For $`v=1,q`$ set

```math
w_v(n)=\mathbf1_{n\equiv1\bmod v}\Lambda(n)(1-\eta_d(n)),\qquad
 U_v(Y)=\sum_{n\le Y}w_v(n)(1/n-1/Y),
```

```math
R_v(Y)=U_v(Y)-\log(Y)/\varphi(v)-c_v .
```

The [centring constants](school-centring.md) are exact. The definition of $`c_q`$ used in the analytic argument appears in §4. The key is a one-sided estimate for $`R_q`$, eventually for each tolerance and each fixed $`d`$. No uniformity in $`d`$ is asserted.

## 2. A single family and a signed quantity

Fix a large integer $`x`$ and a small positive $`\theta`$. The following are hypotheses for this comparison. The [common datum](school-datum.md) and [technical correspondence](forms-bridge-20261228.md) explain their origin and outstanding obligations. These inputs must hold together for every sufficiently large $`x`$ at the chosen $`d,\theta`$.

Use $`L=\log b\ge128`$, $`a=xb`$, $`F=faL^4`$, with $`f,m>0`$. Let $`D`$ be the target dimension, $`u`$ the source dimension and $`j`$ the number of selected moves. Let $`S`$ be the total signed remainder. The [dimension estimate](school-independent.md) supplies

```math
D\ge n\ge(1-b^{-2})D>0,\qquad
 ju\le \tfrac43 D(1+2L).
```

The target is reached in $`n`$ independent directions. The [short representative, denominator and long-form estimates](school-inequality.md) for those very directions yield, with $`H+F\ge0`$ and $`\Delta=ju\,faL^3`$,

```math
D(H-3F)\le n(H-mS+F)+2\Delta .
```

The factor 2 is the price of the two index contributions. Picking one list for shortness and another for the lower bound would not give this inequality. For instance the singleton lists containing $`(1/2,0)`$ and $`(0,2)`$ have no common member.

Add $`nmS`$ to both sides and subtract $`D(H-3F)`$. Since $`H+F\ge0`$ and $`n\le D`$,

```math
nmS\le n(H+F)-DH+3DF+2\Delta\le4DF+2\Delta.
```

The term with unknown sign has already been isolated. Now $`\Delta/(DF)=ju/(DL)\le(4/3)(2+1/128)=257/96`$. Since $`b\ge20`$, $`D/n\le400/399`$. Thus

```math
mS\le \frac{400}{399}\left(4+\frac{514}{96}\right)F
 =\frac{179600}{19152}F<10F .
```

This gives an upper bound even if $`S`$ is negative. No absolute value has been introduced.

**Where the hard work sits.** The three construction theorems called A, B and C in the shorter rewrite concern a short integral family, spanning nearly all directions and a lower bound for the same family. Together they feed the arithmetic input often called *input A*. The auxiliary-prime input often called *input B* is a different assertion. See [the 25 steps](route.md). In particular [the two error estimates](two-errors-20261228.md) and [the lattice average](school-class-average.md) explain part of the spanning argument. They still need the geometric and analytic inputs in their source registers.

## 3. From two cutoffs to the arithmetic input

The finite sum decomposition in the chosen datum has the form

```math
S=a\{B(R_q(x)-R_q(x_1))+A R_1(x_1)\}.
```

Here $`A,B`$ are positive coefficients, $`A/B\le L`$, $`f/B\le3840L`$, $`m\ge\sqrt{x}`$, $`L\le2x^\theta`$ and $`\log x_1\ge x^{\theta/12}`$. The two [fixed-modulus estimates](input-a-centring-20261228.md) give $`|R_v(x_1)|\le(\log x_1)^{-J}`$ for $`v=1,q`$ and sufficiently large $`x`$, with any fixed integer $`J\ge24/\theta`$. This is at most $`x^{-2}`$. There are two thresholds, so take the larger.

Divide by $`aB>0`$ and solve for $`R_q(x)`$. Use the preceding signed estimate only for the first term.

```math
\begin{aligned}
 R_q(x)&=S/(aB)+R_q(x_1)-(A/B)R_1(x_1)\\
 &\le10\cdot3840 L^5/m+(1+L)x^{-2}\\
 &\le1228803 x^{-1/2+5\theta}.
 \end{aligned}
```

Indeed $`10\cdot3840\cdot2^5=1228800`$ and both smaller powers are at most the displayed power for $`x\ge1`$.

For real $`Y\ge1`$ put $`x=\lceil Y\rceil`$. Old terms of $`U_q`$ increase and new terms are nonnegative, so $`U_q(Y)\le U_q(x)`$. Cancelling the constant gives

```math
R_q(Y)\le R_q(x)+\log(x/Y)/h\le R_q(x)+1/(hY).
```

The second inequality uses $`x\le Y+1`$ and $`\log(1+t)\le t`$. Given any $`\varepsilon>0`$, use $`\theta=\min(1/200,\varepsilon/6)`$. The exponent $`-1/2+5\theta`$ lies between $`-1`$ and zero. For $`Y^\theta\ge1228804`$ this gives

```math
R_q(Y)\le1228804 Y^{-1/2+5\theta}
 \le Y^{-1/2+6\theta}\le Y^{-1/2+\varepsilon}.
```

This proves the required implication with the correct quantifiers. A single fixed tolerance would not suffice.

## 4. The one auxiliary choice that matters

Assume there is a zero $`\rho`$ with $`\sigma=\Re\rho>1/2`$. The Euler product gives $`\sigma\le1`$, and 1 itself is a pole. Choose $`\beta=(\sigma+1/2)/2`$, so $`1/2<\beta<\sigma`$. We need **one** prime $`d\equiv9239\pmod q`$ for which all 3,840 twists $`L(s,\chi\eta_d)`$ are nonzero when $`\Re s\ge\beta`$ and $`|\Im s|\le|\Im\rho|`$. This is the [auxiliary-prime estimate](RH-AUXILIARY-PRIME-BOUND-20261228.md), subject to the classical estimates it cites. Its [school explanation](school-auxiliary-prime.md) describes why the exceptional sets must be combined before choosing the prime. A different prime per character would change the sum. Apply §3 to this $`d`$ and $`\varepsilon=\beta-1/2`$.

Let $`E_\chi`$ be $`L(s,\chi)`$ multiplied by $`s-1`$ for the principal character alone, taking the limiting value at 1. The twists are nonprincipal because a unit can be chosen to be 1 modulo $`q`$ and a nonsquare modulo $`d`$. We use Dirichlet continuation, nonvanishing at 1, character orthogonality and the Euler products. Put

```math
G(s)=\frac1h\left[\sum_{\chi\bmod q}
 \left(\frac{E'_{\chi\eta_d}}{E_{\chi\eta_d}}-
       \frac{E'_\chi}{E_\chi}\right)(s)-1\right],\qquad c_q=G(1).
```

Complex-conjugate characters pair, so the constant is real. Logarithmic differentiation and averaging over characters select exactly the weights of §1. The correction for the principal pole gives $`\sum_n w_q(n)n^{-s}=G(s)+s/[h(s-1)]`$ for $`\Re s>1`$.

## 5. How an inequality detects a zero

For $`\Re s>2`$ integrate the absolutely convergent sum term by term. At $`v=\log n`$ the term enters with value zero. Its integral is

```math
\int_{\log n}^\infty(1/n-e^{-v})e^{(1-s)v}\,dv
 =n^{-s}\left(\frac1{s-1}-\frac1s\right)=\frac{n^{-s}}{s(s-1)} .
```

Subtracting the integrals of $`v/h`$ and $`c_q`$ removes $`1/[h(s-1)^2]`$ and $`G(1)/(s-1)`$. Hence

```math
\Phi(s)=\int_0^\infty R_q(e^v)e^{(1-s)v}\,dv
 =\frac{G(s)/s-G(1)}{s-1}.
```

The right side continues meromorphically and has a removable singularity at 1. At a zero of order $`j`$, writing the function as $`(s-z)^j`$ times a nonvanishing function shows its logarithmic derivative has principal part $`j/(s-z)`$. Thus, at $`z\ne1`$ in the half-plane under discussion,

```math
\operatorname{Res}_z\Phi=
 \frac{\sum_\chi(\operatorname{ord}_z E_\chi-\operatorname{ord}_z E_{\chi\eta_d})}
 {h z(1-z)} .
```

On the real interval $`(\beta,1)`$ this is nonnegative by §4. Above 1 there are no zeros.

By §3, $`R_q(e^v)\le e^{(\beta-1)v}`$ eventually. On the remaining compact interval use continuity to enlarge a constant $`K\ge1`$ so $`K e^{\beta v}-e^vR_q(e^v)\ge0`$ everywhere. Its Laplace transform is $`K/(s-\beta)-\Phi(s)`$. All its possible poles in $`\Re s>\beta`$ are simple. Its real residues there are nonpositive.

Why can it have no poles there? If a pole $`p`$ existed, choose a real centre $`b_0`$ sufficiently far to the right that the integral converges nearby and $`|b_0-p|<b_0-\beta`$. This is possible since $`\Re p>\beta`$. Let $`r`$ be the distance to the closest pole. The Taylor coefficients of the transform at $`b_0-z`$ as a function of $`z`$ are nonnegative integrals of the original nonnegative function times $`v^j e^{-b_0 v}/j!`$. Consequently along the segment to the nearest pole the absolute value at distance $`tr`$, $`0<t<1`$, is bounded by the value at the real point $`b_0-tr`$. The first quantity diverges as $`t`$ approaches 1. So the real point $`b_0-r>\beta`$ must be a pole approached with positive divergence from the right. A simple pole then has positive residue, a contradiction. [Details of convergence and the nearest-pole argument](RH-ORIGINAL-REDUCTION-20261228.md).

Thus $`\Phi`$ has no pole at $`\rho`$. No twist vanishes there. The principal term $`E_{\chi_0}=(s-1)\zeta(s)\prod_{p\mid q}(1-p^{-s})`$ vanishes there, and the other untwisted orders cannot be negative. The numerator in the residue formula is strictly positive and its denominator is nonzero. This contradiction excludes every zero to the right.

## 6. Reflection

If a zero $`\rho`$ lies on the left, set $`w=1-\rho`$. Then $`\Re w>1/2`$ and $`w\ne1`$ because $`\zeta(0)=-1/2`$. The functional equation gives

```math
0=\zeta(1-w)=2(2\pi)^{-w}\Gamma(w)\cos(\pi w/2)\zeta(w).
```

The exponential and gamma factors are finite and nonzero there. Section 5 excludes $`\zeta(w)=0`$. The cosine vanishes only at odd integers $`w`$, so $`w=3,5,\ldots`$ and $`\rho=-2,-4,\ldots`$. These are precisely the excluded trivial zeros. All remaining zeros must lie on the line. See [the factor checks](ORIGINAL-RH-ANALYTIC-DETAILS-20261228.md).

## What a referee should check first

Start with the same-family hypothesis in §2. Follow the [three construction estimates](school-02-20.md), the [signed comparison](milestone-02-abc-comparison.md), the [twist argument](c23-separation-20261228.md) and the [moment calculation](school-class-average.md). Check the field, places, index, domains, normalization and quantifiers at each join. The [evidence page](evidence.md) distinguishes imported theorems from finite checks. The conditional theorem above cannot establish the truth of its own premises.
