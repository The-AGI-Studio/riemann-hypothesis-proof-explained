# The denominator budget in the inverse Hecke ratio

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix one admissible datum and one lift $`j`$, with $`1\le j\le m`$. At a
main pair $`p=(\nu,z)`$ for this lift, write

```math
R_p(\vartheta)=
 \frac{|L(z,(\nu\vartheta)^{-1})|}{|L(z,\nu^{-1})|}.
```

The values omit the Euler factors at the chosen level and its conjugate;
the numerator also omits the twist modulus. For a regular family
$`\theta_\iota`$, use $`\vartheta_\iota=(\theta_\iota)^j`$. We will derive the
following upper bound for the height of the family $`R_p(\vartheta_\iota)^{-1}`$:

```math
6B-h_{\rm dir},\qquad
 B=\frac{f a(\log b)^3}{mk},\quad a=xb,\quad k=r+1-m .
```

Then we will follow this factor into the inverse Hecke product and the
determinant of one lift. Here $`f`$ is the number of infinite places of the
CM field, $`r`$ is the rank of the fixed spaces $`W_j`$, and $`m`$ counts the
lifts. The [source map](milestone-02-terminal-denominator-budget-map.md)
gives the exact declarations and the premises used at each step.

## The scale comparisons

Put $`L=\log b`$, $`S_0=fmb/k+3x^{34}`$, and $`A=fmbL^2`$.
The admissible size inequalities give

```math
\begin{gathered}
 x\ge100,\quad L\ge100,\quad x^{10^6}\le x_1,\quad x_1^{10^6}\le b,\\
 \sqrt{x}\le m\le 2\sqrt{x},\quad
 x^5\le r\le3x^5,\quad 100m\le k\le r,\quad f\ge1 .
\end{gathered}
```

Indeed, the logarithmic lower bound for $`L`$ uses the parameter constant
of size at least $`64`$, and $`L^{100}\le x`$. The field degree bound gives
$`f\ge m^{22}`$. In particular $`m^2\le4x`$, $`mk\le6x^{11/2}`$,
$`b\ge x^{40}`$, and $`b\ge6x_1^2`$.

Divide by the positive $`B=fxbL^3/(mk)`$. The two terms in $`S_0`$ satisfy

```math
\frac{fmb/k}{B}=\frac{m^2}{xL^3}\le \frac4{L^3}<\frac14,\qquad
 \frac{3x^{34}}B\le \frac{18 x^{77/2}}b\le\frac{18}x<\frac14 .
```

Thus $`S_0\le B`$. The same data give

```math
B\ge\frac{b}{6x^{9/2}}\ge\frac{b}{6x_1}\ge x_1.
```

The untwisted comparison below also uses

```math
\frac{x^{33}+8f}{B}\le
 \frac{6x^{75/2}+48x^{9/2}}{b}
 \le \frac{54}{x^2}<1.
```

These inequalities compare logarithmic allowances. In particular the
first produces a bound of $`e^B`$ for each absolute conjugate of the
multiplier.

## Two tests of one twisted lift

A main pair has $`m<z\le r`$, tame part $`\omega^j`$, and negative weight
$`c_\tau`$ at each infinite place $`\tau`$. If $`w_{j,\tau}`$ is the lift
weight, the main-pair bounds are $`w_{j,\tau}+r-t\le c_\tau\le w_{j,\tau}`$, where $`t=5r`$. Because $`w_{j,\tau}-\kappa_\tau\ge t`$,
the derivative degree $`c_\tau-z`$ is at least $`\kappa_\tau`$. The upper
shifted-weight bound gives $`c_\tau-z\le\kappa_\tau+x^{42}`$. These are
the endpoints of the [derivative estimate](milestone-02-derivative-sharpness-sizes.md).

Take the fixed rank-four empty-row pair $`q_2`$ at the point $`2`$, with
tame part $`\omega`$. This is ramified, meaning its tame part is nontrivial
exactly at the chosen places. The character is trivial away from them and
its order there is greater than $`8m`$. Define

```math
\rho_\iota=R_{q_2}(\vartheta_\iota),\quad
 \phi_\iota=\text{the normalized lift for }p\text{ at }\vartheta_\iota,\quad
 F_\ell=\sum_{\tau}s_\ell(\kappa_\tau,\tau).
```

The normalized $`\ell`$-adic absolute value has $`|\ell|_\ell=\ell^{-1}`$.
The first input is the test-form theorem. It supplies
$`c_0\ne0`$ before the prime, embedding and twist, with
$`|\sigma c_0|\le e^{S_0}`$ for every complex automorphism $`\sigma`$.
Its four blocks have sizes $`12,4,4,2z-20`$. The derivative block costs
$`fmb/k`$. The fixed untwisted $`q_2`$ value costs $`x^{34}`$;
the root of the product for the other two blocks costs $`2x^{34}`$.
Each auxiliary bound is taken before the local choices. The final
test-form theorem uses the class average and a factor $`N_{\rm cls}^2`$,
where $`N_{\rm cls}`$ counts the classes at the chosen level.
Since $`N_{\rm cls}`$ is a positive integer, $`|N_{\rm cls}^2|_\ell\le1`$.
This is the normalization on entry to the terminal estimate.

For an isomorphism $`\iota:\mathbb C\to\overline{\mathbb Q}_\ell`$,
$`\ell`$ is prime to the twist modulus norm. The theorem chooses a test
form $`\Xi`$ at $`\iota`$ and a second test form $`\Xi'`$ at
$`\iota\circ\mathrm{conj}`$, for the same twist and lift. These forms
are integral above $`\ell`$ and orthogonal to the false lifts in the
descent test. Write $`I_\iota=\langle\Xi,\phi_\iota\rangle \langle\phi_\iota,\Xi'\rangle`$, with the inner product linear in its
second argument. The two lower bounds are

```math
\begin{aligned}
 |\iota(c_0\rho_\iota)|_\ell\,\ell^{-F_\ell}
 &\le |\iota\langle\Xi,\phi_\iota\rangle|_\ell,\\
 |\iota(\overline{c_0}\rho_\iota)|_\ell\,\ell^{-F_\ell}
 &\le |\iota\langle\phi_\iota,\Xi'\rangle|_\ell .
\end{aligned}
```

The second expression uses conjugate symmetry and the reality of
$`\rho_\iota`$. The product gives

```math
|\iota(c_0\overline{c_0}\rho_\iota^2)|_\ell\,\ell^{-2F_\ell}
 \le |\iota I_\iota|_\ell .
```

Since $`c_0,\rho_\iota\ne0`$, this also proves $`I_\iota\ne0`$.
Thus with $`H=c_0\overline{c_0}`$, the quotient
$`\rho_\iota^2/I_\iota`$ satisfies

```math
|\sigma H|\le e^{2B},\qquad
 \left|\iota\left(H\,\frac{\rho_\iota^2}{I_\iota}\right)\right|_\ell
 \le e^{2F_\ell\log\ell}.
```

For the complex bound, $`\sigma`$ and $`\sigma\circ\mathrm{conj}`$
both belong to the original quantifier over all complex automorphisms.

For example, take $`c_0=2+i`$, $`\rho=1`$ and an embedding with
$`i\equiv-2\pmod 5`$. Then $`v_5(c_0)=1`$, $`v_5(\overline{c_0})=0`$
since their product is $`5`$. If $`F_5=1`$, a pair of values attaining the
two valuation limits has valuations $`2`$ and $`1`$.
Thus $`v_5(I)=3`$, and $`|5/I|_5=25`$.
Charging only one $`F_5`$ would give $`5`$, which is too small.
At the conjugate embedding, $`c_0^2`$ has valuation zero while
$`I`$ still has valuation three in the corresponding test, so it would
give $`125`$ in place of the allowed $`25`$. This example checks the arithmetic of the two
tests using stipulated pairings.

## From local losses to height

Write $`J=\sum_\tau s_\infty(\kappa_\tau)`$ and
$`P=\sum_\tau s_{\rm fin}(\kappa_\tau,\tau)`$.
Here $`s_\infty(u)=\log(u!)+u\log(M/\Omega)`$, with $`M`$ the split
principal level and $`\Omega`$ the period in the jet normalization.
The direction amount is $`h_{\rm dir}=J-P`$.

For $`y=\kappa_\tau`$, the summand of $`s_\ell(y,\tau)`$ at $`\ell^e`$,
$`e\ge1`$, is

```math
\frac{1-\chi_K(\ell^e)}{2}
 \bigl(y/\ell^e-\kappa(-\ell^e\tau)\bigr)_+ .
```

The place action uses the identity for nonunits modulo the root-of-unity
order $`q_1`$. Each summand is nonnegative. Since
$`y\le a`$ and every $`\kappa\ge a/x_1`$, the positive part vanishes for
$`\ell^e\ge x_1`$. After multiplying by $`2\log\ell`$, the prime-power
coefficient is $`(1-\chi_K(\ell^e))\Lambda(\ell^e)`$, with
$`\Lambda(\ell^e)=\log\ell`$. Summing over all primes and places gives
$`P`$. For every finite set $`T`$ of rational primes,

```math
\sum_{\ell\in T}2F_\ell\log\ell\le P .
```

The local witness bound holds for every embedding over $`\ell`$, and
the sum charges the rational prime once. In the family height
definition, a single nonzero multiplier has a uniform complex
allowance $`\alpha`$ and local bounds $`e^{e_\ell}`$ for its product with
the family. If $`\alpha+\sum_{\ell\in T}e_\ell\le C`$ for every finite
$`T`$, the family has height at most $`C`$. This formulation uses the
positive parts of the local exponents, which can be summed by
restricting $`T`$ to the nonnegative ones. It applies to
$`\rho_\iota^2/I_\iota`$ with cost $`2B+P`$.

## The four factors and the direction saving

Let $`U=\|\phi_1\|^2`$, where $`\phi_1`$ denotes the lift for the main
pair at the trivial twist, and let $`\Pi_\iota`$ be orthogonal projection
to $`\mathbb C\phi_\iota`$. The normalized lift is nonzero.
If $`P_\iota=\langle\Pi_\iota\Xi,\Pi_\iota\Xi'\rangle`$, the
rank-one projection formula gives
$`P_\iota=I_\iota/\|\phi_\iota\|^2`$.
The algebraic-part identity expresses the inverse ratio as

```math
R_p(\vartheta_\iota)^{-1}
 =N(Q_\iota)^{2z-1}
   U\,P_\iota\,\rho_\iota^{-2}\,\frac{\rho_\iota^2}{I_\iota}.
```

Here $`N(Q_\iota)`$ is the modulus norm of $`\vartheta_\iota`$.
The factor $`N(Q_\iota)^{2z-1}`$ is a positive integer and has local norm
at most one. The two factors involving $`\rho_\iota`$ cancel
algebraically and have separate height witnesses.

| Factor | Height allowance | Witness or premise |
| --- | ---: | --- |
| $`U`$ | $`B-J`$ | Untwisted comparison with the unramified empty row of the same rank |
| $`P_\iota`$ | $`B`$ | The main-pair clause of the regular family, with $`\vert \iota P_\iota\vert _\ell\le e^{\gamma_\ell}`$ and $`\sum_T\gamma_\ell\le B`$ |
| $`\rho_\iota^{-2}`$ | $`2x_1`$ | The signed small-ratio property for $`q_2`$, with sign $`+1`$, followed by squaring |
| $`\rho_\iota^2/I_\iota`$ | $`2B+P`$ | The two tests and prime-power sum above |

For the untwisted entry, the multiplier is the integral algebraic
part of the same-rank empty-row lift divided by $`U`$. The product with
$`U`$ is integral at every prime. The log norms of the two squared
lifts have a common constant for each automorphism fixing $`K`$.
Subtracting cancels it. The empty row has jet size zero, and its
remainder is at most $`4f`$. The main-pair remainder is at least
$`-4f`$. The logarithm of the integral clearing factor
(the chosen group order times the squared empty-row denominator bound)
is at most $`x^{33}`$. Monotonicity of jet size at the admitted degrees
gives a saving of at least $`J`$. The bound is therefore
$`x^{33}+8f-J\le B-J`$. The modulus comparison for complex
automorphisms extends the bound from those fixing $`K`$ to all
automorphisms. The analytic log-norm identity, integral clearing and
modulus comparison are inputs to this calculation.

Multiplication of families multiplies the fixed height witnesses and
adds their logarithmic allowances. Adding the four rows gives

```math
(B-J)+B+2x_1+(2B+P)=4B+2x_1-h_{\rm dir}
 \le6B-h_{\rm dir}.
```

The term $`P`$ restores the finite contribution to $`J-P`$.

## The inverse Hecke product and determinant

For this lift let $`\Gamma_j(\vartheta)`$ be its Hecke value product.
Expanding the three exchange pairs yields $`k/2`$ main ratios and $`5m`$
other ramified ratios. The main pair's top parameter is $`7m/2+k/2`$;
its main interval is $`(7m/2,7m/2+k/2]`$. The remaining indices occupy
$`7m/2`$ positions in that pair, $`m`$ in the positive flat pair, and
$`m/2`$ in the negative flat pair. The three are disjoint by their
pair tags. Each ratio is squared in the Hecke product. On inversion
the factor $`N(Q_\iota)^{-e}`$, for a fixed nonnegative integer $`e`$,
is a unit at $`\ell`$ by coprimality. The remaining height cost is

```math
K_\Gamma=2\left[\frac{k}{2}(6B-h_{\rm dir})+5m x_1\right]
          =k(6B-h_{\rm dir})+10m x_1 .
```

For instance a count-only example at $`k=8,m=4`$ gives four main
indices and twenty other indices. Squaring costs eight copies of the
main-ratio bound and forty copies of the small-ratio bound. The
actual admissible ranks are larger.

In the caller, let $`d_T`$ be the dimension of the good forms, $`Z_j`$
the squared lift determinant, and $`\Delta(\vartheta)`$ the determinant
of the comparison operator compressed to the lift range. The
comparison identity supplies a fixed $`C\ne0`$ with

```math
Z_j(\vartheta)\Delta(\vartheta)
 =C\bigl(\Gamma_j(\vartheta)/\Gamma_j(1)\bigr)^{d_T}.
```

The comparison theorem supplies the nonzero ratios and hence nonzero
compression determinants. Taking the identities at $`1`$ and
$`\vartheta_\iota`$ gives

```math
\frac{Z_j(1)}{Z_j(\vartheta_\iota)}
 =\frac{\Delta(\vartheta_\iota)}{\Delta(1)}
 \left(\frac{\Gamma_j(1)}{\Gamma_j(\vartheta_\iota)}\right)^{d_T}.
```

The height witness for the first factor is $`\Delta(1)`$, whose
complex conjugates cost $`3d_T A`$. Above $`\ell`$, the compressed
determinant costs $`d_T r\beta_\ell`$ in logarithmic units. This uses
the projection-clearing clause of the regular family. Summing
$`\beta_\ell`$ over finite sets costs at most $`B`$. The total height is
therefore at most $`d_T(3A+rB+K_\Gamma)`$.

Finally,

```math
\frac{3A}{kB}=\frac{3m^2}{xL}\le\frac{12}{L}\le1,\qquad
 \frac r k=1+\frac{m-1}k\le2,\qquad
 \frac{10m x_1}{kB}\le\frac{40x_1}{f bL^3}\le1 .
```

Together with the six units of $`kB`$ in $`K_\Gamma`$, these estimates
give $`3A+rB+10m x_1+6kB\le10kB\le kLB`$.
The direction term $`-k h_{\rm dir}`$ stays on both sides.
The resulting bound is

```math
d_T k(LB-h_{\rm dir})
 =d_T\left(\frac{fa(\log b)^4}{m}-k h_{\rm dir}\right).
```

This is the single-lift input to the chain determinant in
[the chain determinant section](c-regular-family-height.md#the-chain-and-the-direction-of-the-bound).
The construction of a regular family, the identities that make the
comparison operator and the later chain factorization are imported
results. The first-order inertia trace has its own residue-field
group-order and inertia-root estimates.
