# The normalized kernel of one definite pair

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

A single scalar makes the kernel integral at the stated finite places and gives a
uniform bound on its complex conjugates. The finite proof uses the full normalized
jet. The complex proof sets the rational denominator outside that jet, so the
vacuum combination has a controlled mass. We derive both parts of Liu's
Proposition 17.4 from the named inputs below. [Liu, §§17.2–17.3][liu] ·
[Pinned statement][statement]

## Data, scales and quantifiers

| Symbol | Meaning |
| --- | --- |
| $`K,E,\Phi,f`$ | $`K=\mathbf Q(\sqrt{-d})`$, with $`d`$ the fixed discriminant prime. At the chosen tower stage $`s`$, $`E=K(\zeta_{q_1})`$ has $`f=\#\Phi`$ infinite places and degree $`2f`$ over $`\mathbf Q`$. Each $`\Phi_\tau`$ is the complex embedding picked by the CM type. [Step 02][construction] |
| $`I_L,I_U`$, $`u,v,j,m`$ | The source and target are the standard definite spaces on finite index sets $`L,U`$. Set $`u=\#L`$, $`v=\#U`$, $`j=uv`$, $`m=fj`$. The variables of $`Q`$ are the entries of one $`v\times u`$ matrix $`X_\tau`$ at each $`\tau`$, so there are $`m`$ complex variables. |
| $`M,x_1,\Delta`$ | $`M`$ is the principal level from step 02, $`x_1`$ is its second cutoff, and $`\Delta=2r^8`$. The two rank bounds $`u,v\le\Delta`$ and the bound $`k\le M`$ on the homogeneous degree $`k`$ are used in the complex estimate. [Ranks and scales][magnitudes] · [Gap][gap] |
| $`\mathfrak m,\Psi,F_\Psi`$ | The nonzero modulus ideal $`\mathfrak m\subseteq\mathcal O_E`$ determines the finite datum $`F_\Psi`$. It comes from $`\Psi`$ on the matrices over $`\mathcal O_E/\mathfrak m`$, with the vacuum outside the places of the modulus. [Finite datum][datum] |
| $`a,b,g,h`$ | The source and target points $`g,h`$ are finite adelic unitary points. Use the pair Weil operator $`W(g,h)`$ with real parts the identity, and the weighted automorphic characters $`a,b`$ of $`U(1)`$, with exponents $`e,e'`$ and their respective residue characters. Write $`\mathcal K(g,h;Q,\Psi)`$ for the resulting finite kernel. [Equivariance][covariance] |
| $`c_{\rm vac},\mathfrak a,\Omega`$ | $`c_{\rm vac}`$ changes the rank-one vacuum to the integral vacuum. The base jet scale is $`\mathfrak a=\mathrm{periodFactor}\cdot\mathrm{areaScale}/\mathrm{cmPeriod}`$. The conjugation law for the base scale has squared modulus $`\Omega^{-1}`$, where $`\Omega>0`$ is the number in the conjugate-jet bound. [Base scale][base] · [Vacuum scalar][vacuum-scalar] · [Nonvanishing][nonzero] · [Conjugate jet][conjugate] |
| $`\delta,K_0,t`$ | The standard-data level is $`\delta=M^2`$. Its denominator allowance for the Hom space is $`K_0=\delta^{2fj}`$. The integral Taylor scale is $`t=\bar\delta\,d\,\mathfrak a=M^2d\,\mathfrak a`$. When recovering the raw kernel from a jet at $`t`$, divide by $`t^k`$. [Finite datum][finite-datum] · [Integral jet][integral] · [Homogeneous jet][scale] |

For the fixed spaces, field data and degree $`k`$, put

```math
c=K_0 c_{\rm vac}^{\,j}t^k.
```

Each factor is nonzero, including degree zero where $`t^0=1`$. Choose $`c`$
before the characters, $`\mathfrak m,\Psi,Q,g,h`$, the finite prime or embedding,
and the complex conjugation. It has the following two properties. [Construction of $`c`$][c]

| Claim | Hypotheses and conclusion |
| --- | --- |
| Integrality | Let $`q`$ be a nonnegative integer and require $`qM^2\in\mathfrak m`$. Every value of $`\Psi`$ belongs to the ring of complex numbers integral under **every** embedding into $`\mathbf C_\ell`$ for every rational prime $`\ell\nmid q`$. Fix $`p\nmid q`$ and $`\iota_p:\mathbf C\hookrightarrow\mathbf C_p`$. Require the coefficients of $`Q`$ to be integral at this embedding and the components of $`g,h`$ and their inverses to be integral at every place of $`E`$ above $`p`$. Then $`\lvert\iota_p(c\mathcal K(g,h;Q,\Psi))\rvert_p\le1`$. [Coefficient ring][away] · [Finite assertion][finite] |
| Complex size | Require $`M^2\in\mathfrak m`$, $`u,v\le\Delta`$ and $`k\le M`$. Let $`A\ge0`$ be the integer bound on $`\lvert\eta(\Psi(Y))\rvert`$ for every residue matrix $`Y`$ and every automorphism $`\eta`$ of $`\mathbf C`$. Fix $`\sigma`$ and suppose $`\lvert\sigma(Q(z))\rvert\le B`$ for $`\lvert\sigma(z_i)\rvert\le M^4`$ at every coordinate. At arbitrary finite $`g,h`$, $`\lvert\sigma(c\mathcal K(g,h;Q,\Psi))\rvert\le e^{x_1}AB`$. The bound at $`z=0`$ makes $`B\ge0`$. [Complex assertion][complex] |

The ideal containments are statements about elements of $`\mathcal O_E`$.
The finite condition allows $`p\mid M`$ when $`p\nmid q`$. If $`q=0`$, no
rational prime is coprime to it. The complex estimate has its own condition
$`M^2\in\mathfrak m`$.

## The jet identity and rational covariance

For a monomial $`X^\alpha`$, the Taylor coefficient at scale $`t`$ is
$`t^{|\alpha|}/\alpha!`$ times the theta functional of the corresponding
Fock vector against the moved finite datum. Ordinary differentiation at
zero supplies $`\alpha!`$. In each term of a homogeneous $`Q`$ the same
$`t^k`$ survives. The finite pair operation commutes with real integration, so
linearity in both the polynomial and the finite datum gives, for any scalar $`s_0`$,

```math
j_Q(W(g,h)(s_0F_\Psi);t)=s_0t^k\mathcal K(g,h;Q,\Psi).
 \tag{1}
```

Here $`j_Q(F;t)=Q(\partial)J_t(F)(0)`$. In particular the unnormalized
kernel is $`t^{-k}j_Q(W(g,h)F_\Psi;t)`$. For the kernel multiplied by $`c`$,
the required factor on the kernel side of (1) is $`t^k`$.
[Homogeneous jet][scale] · [Kernel identity][identity]

For rational unitary points $`\gamma,\gamma'`$ on source and target, consider
the finite points $`\gamma_f g,\gamma'_f h`$. Left-invariance of the theta
kernel under the full rational points allows multiplication on the left by
$`\gamma^{-1},\gamma'^{-1}`$. The finite components become $`g,h`$, and the
real components become $`\Phi_\tau(\gamma^{-1}),\Phi_\tau(\gamma'^{-1})`$.
Definiteness puts them in the compact real groups of the chosen Fock model.
There the target acts by its transpose on the left of $`X_\tau`$ and the
inverse of the source acts by its transpose on the right. The two weighted
determinant factors come from the real pair action with exponents $`-e(\tau)`$
and $`e'(\tau)`$ on $`\gamma'`$ and $`\gamma`$, respectively. The definite
blocks have principal minors in the formula equal to the determinant or one.
Thus the translated kernel is the kernel at $`g,h`$ with

```math
Q'(X)=Q\!\left(\left(\Phi_\tau(\gamma'^{-1})^{\mathsf T}
                           X_\tau\Phi_\tau(\gamma)^{\mathsf T}\right)_\tau\right)
```

multiplied by

```math
\prod_\tau \Phi_\tau(\det\gamma')^{-e(\tau)}
            \Phi_\tau(\det\gamma)^{e'(\tau)} .
```

The substitutions are homogeneous linear, so the same degree scale also
gives this identity for the normalized kernel. The finite integrality assertion
still requires its own conditions on the input points and polynomial.
[Liu, Proposition 17.4][liu] · [Rational translation and real action][covariance]

## Finite integrality

Set $`F_0=c_{\rm vac}^{\,j}F_\Psi`$. The Fourier expansion of the finite datum
on the integral vacuum gives an integral combination of translates after
multiplication by $`K_0`$. More precisely, the standardness part of
Liu 17.6 supplies $`K_0F_0`$ of level $`\delta`$ at $`p`$. In that argument,
$`q\delta\in\mathfrak m`$ and $`p\nmid q`$ bound the translating directions
locally by the condition $`\delta y`$ integral above $`p`$. The cleared
denominator is the norm of $`(\delta)`$ to the power $`j`$, which is
$`\delta^{[E:\mathbf Q]j}=\delta^{2fj}`$. The values of $`\Psi`$ belong to
the valuation ring under $`\iota_p`$. [Liu, Proposition 17.6][liu-datum] ·
[Fourier standardness input][finite-datum]

The Hom action of $`g,h`$ is integral invertible above $`p`$, and the two
weighted finite character factors are units there. The finite stability
result preserves standardness at the same $`\delta`$: it carries an allowed
translate to one at an allowed direction, with a finite sum over translates
of the vacuum and an integral unit factor. Apply the integral jet theorem
to $`W(g,h)(K_0F_0)`$ at scale $`\bar\delta d\mathfrak a`$. Its input is
standard at $`p`$, and $`Q`$ is a polynomial over the valuation ring at
$`\iota_p`$. The theorem comes from the theta-product description of standard
data and the derivative-stable ring with integral constant terms. Its
conclusion concerns the derivative, without requiring every ordinary
Taylor coefficient to be integral. By (1) this derivative is $`c\mathcal K`$.
[Liu, §§13.6–13.7][liu-integral] ·
[Pair stability][stability] · [Integral derivative][integral]

## The conjugate bound

Use $`F_0`$ itself inside the size estimate. By the second part of
Liu 17.6 it is a sum of translates of the integral vacuum with coefficient
mass at most $`A S`$ under every coefficient automorphism, where

```math
S=\bigl|\mathcal O_E/\mathfrak m\bigr|^{j}.
```

This part of Fourier inversion requires no finite standardness condition.
As $`M^2\in\mathfrak m`$, reduction gives a surjection
$`\mathcal O_E/(M^2)\twoheadrightarrow\mathcal O_E/\mathfrak m`$.
The first ring has $`(M^2)^{2f}`$ elements because $`\mathcal O_E`$
is a free abelian group of rank $`2f`$. Thus $`S\le(M^2)^{2fj}=K_0`$.
These are the two separate factors $`S`$ and $`K_0`$ in the final bound.
[Conjugate mass input][vacuum-mass] · [Residue count][residue]

We next turn the polydisc bound for $`Q`$ into the growth hypothesis of the
scalar part of Liu 17.3. For $`h_0>0`$, if
$`|\sigma(z_i)|\le h_0M^4`$ at each coordinate, apply the base bound to
$`\sigma^{-1}(h_0^{-1})z`$. The scalar lies inside the argument of $`Q`$.
Homogeneity gives

```math
\sigma\bigl(Q(\sigma^{-1}(h_0^{-1})z)\bigr)=h_0^{-k}\sigma(Q(z)),
 \qquad |\sigma(Q(z))|\le B h_0^k .
 \tag{2}
```

This uses a field automorphism, with no assumption that it fixes arbitrary
positive real numbers. [Homogeneous growth][growth]

Set $`T=|\sigma(M^2d)|^2/\Omega`$. Since $`M^2d`$ is rational, the numerator
is $`(M^2d)^2`$. The first size calculation below gives $`T(2k+2)\le M^8`$.
If $`\sum_i|\sigma(z_i)|^2\le T(2k+2)R`$ with $`R\ge0`$, then each
$`|\sigma(z_i)|^2\le M^8R\le M^8 e^{2R}`$. Take $`h_0=e^R`$ in (2).
For $`R<0`$ the premise is impossible since $`T>0`$. The growth bound has
parameters $`(T,k,0,B)`$. This includes $`k=0`$, when $`Q`$ is constant.
There is no Schur-matrix or strict rank-order requirement in the pinned
scalar jet theorem. [Scalar theorem][scalar] · [Radius and growth][radius]

Apply that theorem to $`F_0`$ at the scale $`t=M^2d\mathfrak a`$, using
coefficient mass $`AS`$. With $`C_0`$ the fixed conjugated-vacuum constant,

```math
\bigl|\sigma(j_Q(W(g,h)F_0;t))\bigr|
 \le ASB\,e^{C_0(q_1j+1)^2}(2k+2)^m .
```

This is the scalar Gaussian calculation in the conjugate-jet chapter.
The power $`m=fj`$ counts one mass factor per complex coordinate.
Equation (1) multiplies the right-hand side by $`K_0`$ to estimate
$`\sigma(c\mathcal K)`$, since $`K_0`$ is rational. The factor $`c_{\rm vac}^{\,j}`$
already belongs to $`F_0`$; its conjugate is accounted for by the integral-vacuum
estimate. The base scale $`\mathfrak a`$ already belongs to the jet theorem.
[Conjugated kernel][complex] · [Gaussian calculation][conjugate]

## The two size calculations

The numerical inputs are from the same admissible step 02 data. Here are
the particular comparisons used at this kernel.

| Input | Bound used |
| --- | --- |
| Cutoffs and fixed constants | $`x_1\ge x^{10^6}`$, $`b\ge x`$, $`\log b\le x`$, and $`x\ge \max(2,e^{27})`$. The last inequality follows from $`10^{12}C_0\le\log\log b`$, $`C_0\ge 2d+6`$, and $`100\log\log b\le\log x`$. Also $`d,C_0\le x`$. [Scale inequalities and constants][scales] |
| Level and field | $`b^{20}\le M\le b^{22}`$, $`f,q_1\le x^{12}`$ and $`\Omega^{-1}\le x^{13}`$. [Liu, Proposition 8.9][sizes] · [Principal level][level] |
| Ranks and degree | $`\Delta\le e^{27}x^{40}\le x^{41}`$, so $`j\le x^{82}`$, $`m\le x^{94}`$, and $`q_1j+1\le2x^{94}`$. Use $`0\le k\le M`$ and $`M\ge1`$. [Gap bound][level] · [Rank and degree premises][statement] |

For the radius calculation,

```math
T(2k+2)\le 4M^5d^2\Omega^{-1}\le M^8,
```

because $`4d^2\Omega^{-1}\le 4x^{15}\le x^{60}\le M^3`$.
For the exponential calculation, the leftover logarithm after taking out
$`AB`$ is bounded by

```math
\begin{aligned}
 \log(K_0S) + C_0(q_1j+1)^2 + m\log(2k+2)
 &\le 8m\log M + C_0(q_1j+1)^2 + m\log(4M)\\
 &\le 176x^{95} + 4x^{189} + 24x^{95}\\
 &\le 204x^{189}\le x^{197}\le x_1 .
 \end{aligned}
```

The first line uses $`S\le K_0=M^{4m}`$, and the second uses
$`\log M\le22\log b\le22x`$. This proves the stated $`e^{x_1}AB`$ bound.
The displayed calculation bounds the overhead factor directly, so $`A=0`$
or $`B=0`$ is also allowed. [Pinned radius bound][radius] · [Pinned budget][budget]

## Worked calculation and failing control

For the identity automorphism take $`Q(X,Y)=X^2Y`$ and base polydisc radius
$`2`$. Its bound is $`B=8`$, attained at $`(2,2)`$. At $`h_0=3`$,
$`Q(6,6)=216=8\cdot3^3`$. Replacing the exponent $`3`$ by $`2`$ gives $`72`$
and fails on the same input.

For a scale check, use a model series $`F(X,Y)=X^2Y`$, $`t=3`$ and an
outer datum scalar $`s_0=5`$. The ordinary jet along $`Q`$ is $`2`$ at
unit scale, and $`5\cdot3^3\cdot2=270`$ after both scalings. Multiplying
by $`3^{-3}`$ instead would give $`10/27`$; the inverse belongs to the
operation of recovering the raw kernel from the scaled derivative.
The arithmetic control checks these identities, a nontrivial two-sided
matrix substitution and a finite ideal containment/count model. It checks
for transcription and scaling errors on those inputs. [Control][control]

## Scope of the deduction

The proof uses the named datum construction, finite stability, integral jet
and scalar conjugate-jet inputs. The earliest unexpanded CM input inherited
from the scalar jet chapter is the one-curve conjugation law, Liu B.22.
The finite input chain uses the theta-product construction in Liu 13.17
and the derivative ring in 13.18. The chapter is ready for an exact-text
reading of these interfaces. Branching and the use of this kernel in the
complex chain estimate remain open.

[construction]: milestone-02-field-places-levels.md
[conjugate]: conjugate-jet-bound.md
[control]: ../calculations/reading/check_normalized_single_kernel.py
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=99
[liu-integral]: https://hexagonmath.org/pdf/2611.01236v1#page=65
[liu-datum]: https://hexagonmath.org/pdf/2611.01236v1#page=101
[sizes]: https://hexagonmath.org/pdf/2611.01236v1#page=31
[covariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L45-L89
[c]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L116-L130
[identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L131-L152
[finite]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L154-L187
[growth]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L189-L205
[radius]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L207-L244
[budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L246-L274
[complex]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L276-L319
[statement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/DefiniteKernelSize.lean#L321-L370
[datum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/KernelLaws.lean#L68-L89
[away]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L95-L103
[stability]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L145-L170
[residue]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L399-L419
[finite-datum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L423-L473
[vacuum-mass]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L475-L539
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Scale.lean#L53-L69
[base]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L119-L129
[vacuum-scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L339-L357
[nonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L450-L461
[integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L48-L95
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L722-L769
[scales]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L54-L84
[magnitudes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L419-L431
[level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L507-L527
[gap]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L205-L209
