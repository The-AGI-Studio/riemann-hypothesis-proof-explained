# Why the extra factors cannot hide a zero

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

**Working mathematical supplement to [the last deduction](ORIGINAL-RH-LAST-DEDUCTION-20261228.md).** These are supporting proofs, written out independently for the reader. The identities are classical. This supplement does not supply EveryCharacter. We first work out the deductions needed to check the ending, then give the analytic details for a reader with calculus.

## Why the complex cosine gives only the listed possibilities

Write $`z=a+ib`$, with $`a,b`$ real. The definitions give $`2\cos z=e^{iz}+e^{-iz}`$. Multiplying by $`e^{iz}`$, which has inverse $`e^{-iz}`$, proves that $`\cos z=0`$ exactly when $`e^{2iz}=-1`$.

Now $`e^{2iz}=e^{-2b}(\cos(2a)+i\sin(2a))`$. The term in parentheses is on the unit circle because its squared distance from the origin is $`\cos^2(2a)+\sin^2(2a)=1`$. The distance of $`-1`$ from the origin is 1, so $`e^{-2b}=1`$. The real exponential is strictly increasing and takes the value 1 at 0. Consequently $`b=0`$. The point $`-1`$ is half a turn from 1. Measuring a whole turn as $`2\pi`$, all possible angles are $`2a=\pi+2k\pi`$ with integer $`k`$. Divide by 2. This proves that $`z=\pi/2+k\pi`$, and each of these values does give zero. No extra complex zeros were lost.

## Why the gamma function cannot be zero on the right

The trap is that a sum or integral of nonzero complex numbers can vanish. Even $`1+(-1)=0`$. We need a positive lower bound on size that survives a limit.

Take $`w=x+iy`$ with $`x>0`$. In [Euler’s limit formula](https://dlmf.nist.gov/5.8#E1), set

```math
G_n(w)=\frac{n!\,n^w}{w(w+1)\cdots(w+n)},\qquad n\ge1 .
```

The modulus of $`n^w`$ is $`n^x`$, and $`|w+k|=\sqrt{(x+k)^2+y^2}`$. Dividing the absolute value of the fraction by the same fraction at $`x`$ cancels $`n!`$ and $`n^x`$. Each remaining factor is $`(x+k)/|w+k|`$, because $`x+k>0`$. Hence

```math
\frac{|G_n(w)|}{G_n(x)}
 =\prod_{k=0}^n\left(1+\frac{y^2}{(x+k)^2}\right)^{-1/2}.
```

For $`t\ge0`$, $`1+t\le e^t`$ because the remaining powers in the exponential series are nonnegative. Taking reciprocal square roots reverses that inequality. Also

```math
\sum_{k=0}^n\frac1{(x+k)^2}\le x^{-2}+1+
 \sum_{k=2}^n\left(\frac1{k-1}-\frac1k\right)\le x^{-2}+2.
```

For $`k\ge2`$, the difference in parentheses is $`1/[k(k-1)]\ge1/k^2`$. In the sum every middle term cancels. Multiplying the lower bounds gives

```math
|G_n(w)|\ge G_n(x)\exp\!\left(-\tfrac{y^2}{2}(x^{-2}+2)\right).
```

The exponential here is a fixed positive number, independent of $`n`$. The limit of $`G_n(x)`$ is positive by the [gamma integral](https://dlmf.nist.gov/5.2#E1) because the integrand $`t^{x-1}e^{-t}`$ is positive for $`t>0`$. Thus $`|\Gamma(w)|>0`$.

### Why the limit formula applies

For a reader who knows integration, start with
$`\int_0^1 u^{w-1}(1-u)^n\,du`$. When $`n=0`$, this equals $`1/w`$ because $`u^w\to0`$ at zero. For positive integer $`n`$, integrate $`u^{w-1}`$ and differentiate $`(1-u)^n`$. Both boundary terms are zero, and the result is $`n/w`$ times the same integral with $`w+1,n-1`$. Iterating gives $`n!/[w(w+1)\cdots(w+n)]`$. Multiply by $`n^w`$, substitute $`t=nu`$, and obtain

```math
G_n(w)=\int_0^n t^{w-1}(1-t/n)^n\,dt.
```

Set the integrand to zero beyond $`n`$. For fixed $`t>0`$ it tends to $`t^{w-1}e^{-t}`$, by the elementary exponential limit. Its modulus is bounded by $`t^{x-1}e^{-t}`$, using $`1-t/n\le e^{-t/n}`$ on $`0\le t\le n`$. This bound is integrable because $`x>0`$ at zero and the exponential decays faster than any fixed power at infinity. Dominated convergence proves the limit formula. This names exactly where a theorem about exchanging a limit with an integral enters.

## Where the reflection identity and the value at zero come from

The next derivation uses Fourier analysis and integration of complex functions. It is a mathematical check for the specialist and an explicit list of what a school course still has to teach.

For $`t>0`$, let $`\theta(t)=\sum_{n\in\mathbb Z}e^{-\pi n^2t}`$ and $`p(t)=(\theta(t)-1)/2`$. Positive and negative indices pair off, so $`p(t)=\sum_{n\ge1}e^{-\pi n^2t}`$. With convention $`e^{-2\pi i x\xi}`$, the Fourier transform of $`e^{-\pi t x^2}`$ is $`t^{-1/2}e^{-\pi \xi^2/t}`$. Poisson summation applies because this Gaussian and every derivative decay faster than any inverse power. Thus

```math
\theta(t)=t^{-1/2}\theta(1/t),\qquad
 p(t)=t^{-1/2}p(1/t)+\tfrac12(t^{-1/2}-1).
```

For $`\Re w>1`$, inserting the sum and substituting $`v=\pi n^2 t`$ term by term gives

```math
\Lambda_*(w)=\pi^{-w/2}\Gamma(w/2)\zeta(w)
 =\int_0^\infty p(t)t^{w/2}\,dt/t.
```

Absolute convergence follows by the same substitution at $`\Re w`$, since $`\sum n^{-\Re w}`$ converges. Split at 1. Below 1 insert the formula for $`p(t)`$. With $`u=1/t`$, $`dt/t=-du/u`$, and the limits reverse. The power $`t^{(w-1)/2}`$ becomes $`u^{(1-w)/2}`$. The two remaining integrals on $`(0,1)`$ give $`1/(w-1)-1/w`$, since $`\int_0^1 t^{a-1}dt=1/a`$ for $`\Re a>0`$. We get

```math
\Lambda_*(w)=\frac1{w-1}-\frac1w+
 \int_1^\infty p(t)\left(t^{w/2}+t^{(1-w)/2}\right)\,dt/t.
```

For $`t\ge1`$, $`p(t)\le e^{-\pi t}/(1-e^{-\pi t})`$ by $`n^2\ge n`$. On any compact set of $`w`$ this beats every required power of $`t`$ and $`\log t`$, including after differentiation. The integral defines an entire function. Replacing $`w`$ by $`1-w`$ swaps the two powers and preserves the rational terms. This gives the meromorphic identity $`\Lambda_*(1-w)=\Lambda_*(w)`$.

Around $`w=0`$, the coefficient of $`1/w`$ is $`-1`$. Since $`\Gamma(1+w/2)=(w/2)\Gamma(w/2)`$ and $`\Gamma(1)=1`$, the coefficient of $`1/w`$ in $`\pi^{-w/2}\Gamma(w/2)`$ is 2. Taking the ratio by multiplying numerator and denominator by $`w`$ gives $`\zeta(0)=-1/2`$.

To recover [the displayed functional equation](https://dlmf.nist.gov/25.4#E1), first work at real $`1/2<w<1`$. All gamma arguments below are positive. Divide the completed identity and use the [reflection and duplication formulas](https://dlmf.nist.gov/5.5) to get

```math
\begin{aligned}
 \zeta(1-w)
 &=\pi^{1/2-w}\frac{\Gamma(w/2)}{\Gamma((1-w)/2)}\zeta(w)\\
 &=\pi^{-1/2-w}\Gamma(w/2)\Gamma((1+w)/2)\cos(\pi w/2)\zeta(w)\\
 &=2^{1-w}\pi^{-w}\Gamma(w)\cos(\pi w/2)\zeta(w).
 \end{aligned}
```

In the second line use $`\sin(\pi(1-w)/2)=\cos(\pi w/2)`$. In the third use $`\Gamma(w/2)\Gamma((1+w)/2)=2^{1-w}\sqrt\pi\,\Gamma(w)`$. The final coefficient is $`2(2\pi)^{-w}`$. The identity theorem extends this equality of meromorphic functions, so we have not divided by a singular gamma value at an odd integer. For the application $`\Re w>1/2,\ w\ne1`$, every factor on the right is finite.

**Checks that remain.** This proof reduces the ending to standard inputs including the exponential and gamma identities, integration theorems, Gaussian Fourier transform, Poisson summation and analytic continuation. It establishes none of the nonvanishing information in (R). In particular the symmetry just derived does not rule out a pair of off-centre zeros. Return to [step 1 and its outstanding input](ORIGINAL-RH-LAST-DEDUCTION-20261228.md#follow-the-original-deduction).

## A shorter ending once the completed function is available

This is a separate proof of the last implication. The original repository already has a [completed-zeta route, lines 211–231](https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean#L211-L231). We give a classical version, keeping the exceptional values explicit. The main theorem in the published source actually uses the cosine route. The following observation saves two gamma identities in a human presentation.

Take an allowed zero $`s`$ to the left. We know $`s\ne0`$ from the value at zero. Put $`w=1-s`$. As before $`\Re w>1/2`$ and $`w\ne1`$. The right-hand result (R) gives $`\zeta(w)\ne0`$.

At $`s`$ we must justify that multiplying a zero by the gamma factor is legal. Pick a positive integer $`m`$ large enough that $`\Re(s/2)+m>0`$. The recurrence $`\Gamma(z+1)=z\Gamma(z)`$ follows by integration by parts on the right and extends by analytic continuation. Applying it $`m`$ times gives

```math
\Gamma(s/2)=
 \frac{\Gamma(s/2+m)}{(s/2)(s/2+1)\cdots(s/2+m-1)}.
```

The numerator is finite. If any denominator factor vanished, we would have $`s=-2k`$ with $`0\le k<m`$. The case $`k=0`$ gives 0, and $`k>0`$ gives a negative even integer. We have excluded both. Consequently $`\Gamma(s/2)`$ is finite. Multiplying the assumed zeta zero by this factor and the finite power of $`\pi`$ gives $`\Lambda_*(s)=0`$.

At $`w`$ every factor in $`\Lambda_*(w)`$ is finite and nonzero. This follows from positive real part for $`w/2`$, the exponential inverse, and (R). Hence $`\Lambda_*(w)\ne0`$. The theta-integral symmetry gives $`\Lambda_*(s)=\Lambda_*(w)`$, a contradiction.

This calculation avoids evaluating a complex cosine and dispenses with reflection and duplication for the gamma function. It keeps the essential use of the **right-hand nonvanishing theorem**. At the input $`-2`$, the denominator check would fail. This is exactly where an unqualified appeal to symmetry would go wrong.
