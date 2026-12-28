# The squared-norm bound in Theorem A(a)

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, revision 3, 1 December 2026, Toronto. The whole-text independent AI review returned revision 2. Revision 3 awaits exact-text review.

The composite lift has a term for its divisibility gain in its ordinary size estimate. Dividing by the rational factor corresponding to that gain cancels the term, leaving the main amount, the prime-counting remainder and the error allowance.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It covers an estimate in Levent Alpöge’s argument developed with Claude. No human mathematician has reviewed it. The proof below works out the exponent calculation, the finite-group factor and the rational normalization. The short basis, ramification, seesaw, weak-chain expansion, kernel, row, restriction and class estimates enter as stated premises. The local error budget and the size conditions on the data also enter.

## Statement

Fix the admissible data constructed in [milestone 02](milestone-02-field-places-levels.md), with $`x`$ sufficiently large in terms of the fixed parameters and $`\varepsilon`$. Use the formal choice of local errors for the normalized map $`P_s`$. Let $`S`$ be the complex vector space of ramified source forms, $`s`$ an element of the finite chosen group $`\mathcal G`$, and $`P_s`$ the normalized Poincaré map from $`S`$ to the target. Write $`\Theta_1`$ for the lower chain of lifts with the trivial twist, and $`\|\cdot\|_\sigma^2`$ for the class sum of the squared Weyl norms after applying $`\sigma\in\operatorname{Aut}(\mathbb C)`$ to the coefficients. Each class summand is divided by the stabilizer order, which is 1 at a free level. Let $`m`$ be the number of lifts, $`f`$ the number of infinite places, $`x`$ the prime-counting scale, $`a=xb`$ the long row length, and $`\mathcal E=fa(\log b)^3`$.

Let $`\Phi_a`$ be the set of long-row places, $`k`$ the source rank, $`b`$ the upper cutoff and $`x_1`$ the smaller cutoff. The weight $`\kappa(\tau)`$ at an infinite place is $`b`$ on the designated $`b`$-places and $`a/x_1`$ elsewhere. The principal level is $`M=p_0p_1`$, the level prime $`N`$ satisfies $`N\ge x_1`$, and

```math
\Omega=\exp(\gamma-\operatorname{Re}(L'/L)(1,\chi_K))\,\frac{2\pi}{\operatorname{rd}_E},
 \qquad c_1=\operatorname{Re}(L'/L)(1,\chi_K)-\gamma-1 ,
```

where $`\gamma`$ is Euler’s constant and $`\operatorname{rd}_E`$ is the root discriminant. Let $`\Lambda`$ be the von Mangoldt function, with value $`\log p`$ on $`p^i`$ for $`i\ge1`$ and zero otherwise. For $`z_+=\max(z,0)`$ the three quantities used below are

```math
\begin{aligned}
 s_\infty(j)&=\log(j!)+j\log(M/\Omega),\\
 s_{\rm fin}(y,\tau)&=\sum_{1\le n\le a}\Lambda(n)(1-\chi_K(n))(y/n-\kappa(-n\tau))_+,\\
 s_{\rm main}&=a\left(\log a-\frac1f\sum_\tau\log\kappa(\tau)+c_1\right).
 \end{aligned}
```

Here $`-n\tau`$ denotes the multiplication of the place label by the class of $`-n`$, with the identity label used when that class is not a unit in the cyclotomic modulus. Write the main amount and the total remainder as

```math
H=mk\sum_\tau
     \bigl(s_\infty(\kappa(\tau))-s_{\rm fin}(\kappa(\tau),\tau)\bigr),
 \qquad
 R_*=\sum_{\tau\in\Phi_a}\bigl(s_{\rm fin}(a,\tau)-s_{\rm main}\bigr).
```

[Prime-sum definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L10-L26) · [Period](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L198-L205)

The finite sum $`G=\sum_{p\in S_{\rm ns}}g_p\log p`$ uses the gains and the small non-split primes of the [preceding note](combined-error-across-primes.md).

**Theorem A(a).** The forms $`\phi\in S`$ that are integral in the source Weyl lattice at every finite source argument, for every rational prime and every $`p`$-adic coefficient identification, and satisfy

```math
\|\Theta_1 P_s\phi\|_\sigma^2
 \le \exp\bigl(H-mR_*+fa(\log b)^4\bigr)
```

for every $`s\in\mathcal G`$ and every $`\sigma\in\operatorname{Aut}(\mathbb C)`$ span $`S`$ over $`\mathbb C`$. This is a statement about a spanning family of short forms. Whenever a form has a nonzero tested lift, multiplying the form by integers of arbitrarily large absolute value rules out a bound independent of source size. [Main amount and remainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L24-L75) · [Exact statement and assembly](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L240-L286) · [Liu, §20.5](https://hexagonmath.org/pdf/2611.01236v1#page=141)

## Hypotheses and sizes

Write $`E`$ for the CM field and $`\mathcal E=faL^3`$ for the error unit, where $`L=\log b`$. All estimates below hold after increasing the same threshold for $`x`$ in milestone 02. We use $`m\le2\sqrt x,\ r\le3x^5,\ 1<k\le r,\ n_j=k+j(t+1)\le n_m\le35x^{11/2}`$ for $`j\le m`$. The rank estimate follows by substituting $`t=5r`$. We use both $`f\le x^{12}`$ and $`f\le x^{47/4}`$ for large $`x`$. The latter follows from $`f=\varphi(q_0)D_s\le\varphi(q_0)x^{23/2}`$ with fixed $`q_0`$. Also $`L\le x^{1/100}`$, $`L/\log x\to\infty`$, and $`b`$ eventually exceeds every fixed power of $`x`$. These are consequences of the scale comparisons and rounding in 02.

| Use | Data supplied by milestone 02 and the size calculation | Other premise used |
| --- | --- | --- |
| Short basis, ramifying operator and free levels | [Ranks and places, lines 128–164](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places), [different, lines 174–197](milestone-02-field-places-levels.md#the-different-at-each-place-and-the-class-number), [splitting, lines 444–467](milestone-02-field-places-levels.md#how-the-chosen-primes-split). The derivative of $`X^{q_1}-1=\Phi_{q_1}(X)C(X)`$ at $`\zeta`$ shows that $`\Phi_{q_1}'(\zeta)`$ divides $`q_1`$, because $`C(\zeta)`$ is integral and $`\zeta`$ is a unit. Also $`\sqrt{-d}\mid d`$. Transitivity puts $`q_1d`$ in the different. For large $`x`$, $`\log(6q_1d(fk)^2)\le50\log x`$. Hence the logarithm of the short-basis cost is at most $`f(\log4+600a\log x)\le\mathcal E`$, using $`k\le a`$. The $`f`$ chosen residue places above each $`p_i`$ have norm $`p_i`$, with $`p_i\ge b^{10}>(8n_m)^2`$. The $`f`$ places dividing $`\pi_N`$ give the ramification factors. | [Actual stage level][x-level], [free-level criterion][free-level] and the cited short-basis, diagram and ramifying-operator results below. The criterion compares $`p_i^f`$ to $`(2\,\mathrm{rank})^{2f}`$. Every $`X_j`$ here has rank at most $`n_m`$, and its level lies inside the chosen congruence level. |
| Weak datum and coefficient mass | [Scales, ranks and level, lines 17–32, 128–164, 397–434](milestone-02-field-places-levels.md). At the empty cut, $`3fm n_m^2\log M+fm n_m\log N\le x^{60}`$: use $`\log M\le22L,\ \log N\le30mL`$. The two polynomial bounds have exponents $`23.51`$ and $`18.51`$, with fixed coefficients. | [Expansion of the glued datum][expansion] gives a jointly invariant, finitely supported weak datum and equality on all source forms. The logarithmic calculation supplies its coefficient budget. |
| One-kernel cost and row slack | [Fixed constant, lines 101–107](milestone-02-field-places-levels.md), [scales and weights, lines 17–40, 343–363](milestone-02-field-places-levels.md) and [level, lines 397–426](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level). The bound $`C_0\le L`$, $`q_1\le x^{12}`$ and $`n_j\le n_m`$ give $`C_0(q_1 n_j n_{j+1}+1)^2=O(x^{46.01})`$. With growth radius $`a+1`$ and row lengths at most $`2a`$, the two other terms are $`f n_j n_{j+1}\log(2a+4)=O(x^{23.01})`$ and $`\sum_{\tau,i}\ell_{\tau,i}/(2(a+1))\le f n_j`$. Together they are at most $`x^{50}`$. For large $`x`$, $`1\le\Omega^{-1}\le x^{13}`$ by the root-discriminant bounds and the fixed period constant. Thus $`20L\le\log(M/\Omega)\le23L`$. As $`2a+1\le b^2`$, a slack box pays at most $`25L`$. The slack per place and stage is at most $`b+a/x_1+n_m h^2\le3b`$, using $`a/x_1\le b,\ n_m r^{16}\le x^{87}\le b`$. Then $`75fm bL\le\mathcal E/2`$ since $`150m\le xL^2`$. | [Kernel growth after conjugation][kernel-size] uses squared modulus $`M`$ for the conjugated level element, by $`\pi_M\bar\pi_M=M`$ and because both embeddings of $`K`$ commute with conjugation. [Diagram row comparison, radius and slack][rows] supply the row lengths, main rows and slack counts. |
| Free stage class counts and final weighted class count | [Field, conductor, and level, lines 128–197, 397–434](milestone-02-field-places-levels.md). Set $`r_c=2n_m`$ and $`Q=MN`$. The logarithm of the maximal-level bound is at most $`4fr_c^2\log(1+2(6q_1d(fr_c)^2)^3)=O(x^{23}\log x)\le x^{29}`$. The additional index costs at most $`2fr_c^2\log Q`$, with $`2fr_c^2\le x^{29}`$ and $`1+\log Q\le 1+22L+30mL\le x`$. This gives at most $`e^{x^{30}}`$ classes both at each stage and at the final level. | [Unitary class estimate][classes] uses the different and a level containing the principal subgroup at $`\pi_M\pi_N`$, hence that at $`MN`$. Use [stage containment][x-level] and [final containment][projection]. This is a unitary class sum. Each final reciprocal stabilizer is at most one. |
| Branching and the lower endpoint for $`N`$ | [Ranks and weight gap, lines 17–40, 128–132](milestone-02-field-places-levels.md) give $`h=r^8`$ and $`l=f n_m^2(2h)=O(x^{63})`$, so $`6l\log l\le x^{70}`$ for the squared branching operator. [Level, lines 41–50, 417–434](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level) gives $`\pi_N\bar\pi_N=N,\ J\le23L`$, the lower endpoint $`m(w+J)-J-15L/2`$, and $`mL\le\log N\le30mL`$. Also $`m(1+\tfrac12\log a)\le aL`$. The term $`32faL`$ is at most $`\mathcal E/4`$ once $`L^2\ge128`$. All other terms of that half-budget total at most $`\mathcal E/4`$ for large $`x`$, since $`fmh\log N\le120fhxL`$, and the remaining powers of $`x`$ are dominated by $`b`$. | [Integer branching matrix][branch] and [restriction with its scalar][restriction]. The prescribed embedding at each infinite place, followed by $`\sigma`$, sends the CM field to itself as a normal extension of $`\mathbb Q`$. Complex conjugation commutes with these restrictions. |
| Finite gain and projection | [Weights and labels, lines 33–40, 149–164, 343–363](milestone-02-field-places-levels.md) give $`\tau`$ modulo $`q_1`$, long rows in class $`1\bmod q_0`$, $`\kappa(\tau)\ge a/x_1`$, and $`y\le a`$ for each gain argument. Thus $`p\ge x_1`$ gives no gain. [Freeness and splitting data, lines 397–467](milestone-02-field-places-levels.md) give $`f`$ places of norm $`p_i`$ on each chosen side. The comparison group has rank $`rt`$. Its logarithmic order is at most $`f(rt)^2\log M=O(x^{31.76})\le x^{32}`$, using $`f\le x^{47/4}`$. Then $`x^{30}+4x^{32}\le x^{99}`$. | [Identity for the finite gain][gain], [finite group order][group-size] and [projection at the indicated final level][projection]. |
| Local allowance, rounding and final absorption | [Scale comparisons, lines 24–32, 343–363](milestone-02-field-places-levels.md#rounding-the-weights-scale) and [level interval, lines 417–426](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level). Put $`u=\log x_1`$ and $`T=4faL^2u`$. At $`N`$, $`2mfb\log N\le240faL\le T`$. The other slots serve $`p=c`$ or $`p=mc\pm1`$, $`1\le c\le\lfloor x_1\rfloor`$, with charge at most $`T/c`$. Summing all four slots costs at most $`4T(1+u)\le\mathcal E`$ since $`16u(1+u)\le L`$. Rounding costs at most $`\lceil x_1\rceil x_1+\log N\le2x_1^2+30mL\le b`$ because $`x_1^{10^6}\le b`$ and $`mL`$ grows polynomially in $`x`$. Finally $`x^{99}\le b\le fa`$ and $`4L^3+3\le L^4`$. | [Formal allowance from the four slots][allowance] and [choice of the error family][error-choice]. Valuation bounds select the local errors before the archimedean norm is taken. |

## The source forms used in the proof

A form is short if it is integral for its Weyl lattice at every $`p`$-adic coefficient place and the squared Weyl norm of every conjugate of every value is at most $`e^{\mathcal E}`$. The short ramified forms span $`S`$. The written proof of this input uses the short-basis bound at a free level with the conductor in the different, first with threshold $`e^{\mathcal E}/4^f`$. To check that threshold, the short-basis theorem takes $`\mathcal N=q_1d`$ in the different and needs $`B_0\ge(6\mathcal N(fk)^2)^{6M_0}`$, with $`M_0`$ at least $`kf`$ plus the number of boxes in columns of height less than $`k`$, counted with multiplicity. At rank $`k`$ these boxes belong only to the first row and there are at most $`fa`$ of them. Thus $`M_0=kf+fa`$ works. The size inequality $`4^f(6q_1d(fk)^2)^{6(kf+fa)}\le e^{\mathcal E}`$ then gives $`B_0=e^{\mathcal E}/4^f`$. [Threshold at the actual data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L973-L998) The ramifying operator sends integral forms to integral forms, increases the pointwise squared norm by at most $`4^f`$, and has image $`S`$. It is $`\prod_{w\mid\pi_N}(1-z_w)`$, where $`z_w`$ translates by the scalar generator at $`w`$. Each translate preserves the integral lattice and the pointwise shortness threshold, so subtraction at most doubles the ordinary norm and multiplies the squared bound by four. Apply the operator to the smaller short spanning family to obtain the short ramified family at threshold $`e^{\mathcal E}`$. The short-basis theorem and the ramifying-operator bound are cited here with those hypotheses. [Definition of shortness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L146-L161) · [Short basis](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L369-L429) · [Ramification and spanning](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L962-L1011) · [Liu, Proposition 20.1](https://hexagonmath.org/pdf/2611.01236v1#page=136)

Take one of these short ramified forms $`\phi`$. Fix the nonzero seesaw scalar $`c_{\rm ss}`$ before choosing any chain datum. Let $`z=c_{\rm ss}^{-1}\mathcal P\phi`$, where $`\mathcal P`$ is the Poincaré map defined by the Bessel period and $`c_{\rm ss}\ne0`$ is the scalar in the seesaw identity. That identity relates two orders of pairing and lifting. For the trivial twist it supplies one finitely supported admissible chain datum $`\Psi`$ for every $`\phi\in S`$, with

```math
\iota_1 z=B_{1,\Psi}\phi .
```

Here $`\iota_1`$ denotes the lower lift on all principal-level forms, and $`B_{1,\Psi}`$ is the upper composite, which includes restriction to the last space. On the target $`\Theta_1`$ uses the same lower lift with the target norm. The scale $`c_{\rm ss}^{-1}`$ is already in $`z`$. [Scaled seesaw identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L213-L225) · [Liu, Theorem 18.15](https://hexagonmath.org/pdf/2611.01236v1#page=121)

## From a short source to the projected target

We first explain where the ordinary size bound of the composite lift gets its exponent. Use an input pointwise squared-norm bound $`e^{A_0}`$ for a moment. Expanding the glued tensor into translates gives a weak chain datum for the trivial twist with the same restricted map on the entire source. Write $`R_j=\sum_\tau\sum_{0\le i<n_j}s_\infty(\ell_{\tau,i})`$, where $`\ell_{\tau,i}`$ is the length of row $`i`$ of the diagram for lift $`j+1`$, and $`n_j`$ is the rank before that lift. The levels on the summed variables at $`j<m`$ are free, so the class tuples have no stabilizer weights. [Rows and one-kernel estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L203-L270) · [Weak-chain expansion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L425-L447) · [Liu, Propositions 19.2(b) and 19.3(a)](https://hexagonmath.org/pdf/2611.01236v1#page=123) Each kernel in that expansion multiplies the ordinary norm by at most $`\exp(x^{50}+R_j/2)`$. There are at most $`\exp(x^{30})`$ class choices at each of the $`m`$ stages, and the sum of the absolute values of the conjugate translate coefficients is at most $`\exp(x^{60})`$. The triangle inequality gives the norm bound

```math
\exp\!\left(A_0/2+m x^{30}+x^{60}+m x^{50}+\frac12\sum_{j<m}R_j\right)
```

before the restriction. These are pointwise estimates uniform in $`\sigma`$. [Expansion and kernel bounds](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L359-L403) · [Liu, Lemma 20.2 and Theorem 20.4](https://hexagonmath.org/pdf/2611.01236v1#page=139)

Write $`C_s=m\bigl(|\Phi_a|s_\infty(a)+k\sum_\tau s_\infty(\kappa(\tau))\bigr)`$, and write $`h=r^8`$ for half the weight gap, where $`r`$ is the target rank. [Gap and rank definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L198-L208) The row estimate is $`\sum_{j<m}R_j\le C_s+\mathcal E/2`$. The restriction from $`X_m`$ to $`Y_m`$ multiplies the **squared** norm by at most $`\exp(x^{70}-\sum_\tau d_\tau\log N)`$. Here $`d_\tau`$ is the difference between the sums of the two weights at $`\tau`$. At a finite adelic argument $`y`$ of the unitary group on $`Y_m`$ the restriction evaluates the lifted form at $`\operatorname{diag}(y,1)`$, applies the fixed integer branching matrix, and multiplies by $`\prod_\tau\tau(\bar\pi_N)^{-d_\tau}`$. The matrix commutes with applying $`\sigma`$. Each squared modulus $`|\sigma(\tau(\bar\pi_N))|^2`$ is $`N`$ by the CM norm identity, giving the displayed exponent and the sign on the branching factor.

To compute it, each weight differs from its Harish-Chandra parameter by a fixed block whose entries sum to zero. Put $`a_\tau=a`$ on $`\Phi_a`$ and $`0`$ elsewhere, let $`t+1`$ be the rank increase of a lift, and write $`K_\tau=\sum_{j=1}^m\kappa_j(\tau)`$ for the sum of its lift weights. The parameter on $`X_m`$ has sum $`a_\tau-(t+1)K_\tau`$: the initial block contributes $`a_\tau`$ and each of the $`t+1`$ new entries is shifted by $`-\kappa_j(\tau)`$. On $`Y_m`$, the $`t`$ new block entries contribute $`-t\kappa_j(\tau)`$ and the adjacent remaining entry contributes $`-(\kappa_j(\tau)-h)`$ at each stage. Sorting does not change the total, so the parameter sum on $`Y_m`$ is $`-tK_\tau-K_\tau+mh`$. Subtracting gives $`d_\tau=a_\tau-mh`$, hence

```math
\sum_\tau d_\tau=|\Phi_a|a-fmh .
```

[Parameter sums and branching exponent](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L557-L651) · [Liu, Proposition 15.2(c)](https://hexagonmath.org/pdf/2611.01236v1#page=79) · [Restriction norm, Proposition 19.3(c)](https://hexagonmath.org/pdf/2611.01236v1#page=124)

Squaring the preceding ordinary norm and including restriction bounds the exponent by

```math
A_0+C_s-|\Phi_a|a\log N+\frac{\mathcal E}2
 +x^{70}+fmh\log N+2(mx^{30}+x^{60}+mx^{50}).
```

To compare this exponent with the desired one, group the terms of each $`s_{\rm fin}`$ by $`n=p^e`$. The factor $`1-\chi_K(p^e)`$ is two at odd exponents of an inert prime, zero at even exponents there, and one in the ramified case. This matches twice the local prime sum times $`\log p`$, including its half factor at the ramified prime. Split primes contribute zero. If $`p\ge x_1`$, then $`y/p^e\le a/x_1`$ for each relevant $`y\le a`$, so no positive part remains. The gain is $`m`$ times the sum of the local long-row terms and $`mk`$ times the local weight terms. Consequently

```math
2G=m\sum_{\tau\in\Phi_a}s_{\rm fin}(a,\tau)+mk\sum_\tau s_{\rm fin}(\kappa(\tau),\tau).
```

Substitute $`H`$ and $`R_*`$. All the finite sums cancel and leave

```math
H-mR_*+2G=m|\Phi_a|s_{\rm main}+mk\sum_\tau s_\infty(\kappa(\tau)).
```

Therefore the difference $`C_s-|\Phi_a|a\log N-(H-mR_*+2G)`$ is $`|\Phi_a|`$ times $`m(s_\infty(a)-s_{\rm main})-a\log N`$.

Here is the level comparison for that last expression. Put $`w=f^{-1}\sum_\tau\log\kappa(\tau)`$, $`J=\log(M\operatorname{rd}_E/(2\pi))`$, and $`L=\log b`$. Stirling's upper bound $`\log(a!)\le a\log a-a+1+\tfrac12\log a`$ and the definition of $`\Omega`$ give $`s_\infty(a)-s_{\rm main}\le a(w+J)+1+\tfrac12\log a`$. The lower endpoint for $`\log N`$ gives $`\log N\ge m(w+J)-J-\tfrac{15}{2}L`$. Subtracting $`a\log N`$ cancels $`ma(w+J)`$. The remaining terms are at most

```math
m(1+\tfrac12\log a)+a(J+\tfrac{15}{2}L)
 \le aL+a(23L+8L)=32aL.
```

The two scale bounds used here are $`m(1+\tfrac12\log a)\le aL`$ and $`J\le23L`$. Since $`|\Phi_a|\le f`$, this proves

```math
C_s-|\Phi_a|a\log N\le H-mR_*+2G+32fa\log b .
```

[Grouping prime powers and the level comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L74-L182) · [Liu, Proposition 20.3](https://hexagonmath.org/pdf/2611.01236v1#page=138)
In particular the factor 2 on $`G`$ occurs in the ordinary squared-norm expression. The admissible size estimates bound

```math
x^{70}+fmh\log N+2(mx^{30}+x^{60}+mx^{50})+32fa\log b\le \mathcal E/2 .
```

Adding the two halves of $`\mathcal E`$ gives the pointwise squared-norm bound $`\exp(A_0+H-mR_*+2G+\mathcal E)`$. The remaining inputs here are the kernel and row-size estimates of Liu’s Lemma 20.2, the restriction norm bound in Proposition 19.3(c), and the scale inequalities of Proposition 8.9. [Row estimate and main term](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L287-L344) · [Restriction and absorption of errors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L404-L447) · [Liu, Lemma 20.2](https://hexagonmath.org/pdf/2611.01236v1#page=137) · [Liu, Proposition 8.9](https://hexagonmath.org/pdf/2611.01236v1#page=31)

For our short $`\phi`$, set $`A_0=\mathcal E`$. Let $`y_s=|\mathcal G|e_0 s z`$, where $`e_0`$ is the central idempotent defining the good part of the finite-group representation. The lift of $`y_s`$ at $`g`$ is $`\sum_{t\in\mathcal G}|\mathcal G|e_0(t)\,(\iota_1z)(g\,\ell(ts))`$, where $`\ell(ts)`$ is the integral first-block lift. Applying $`\sigma`$ to the coefficients of the idempotent still gives a central idempotent. Multiplied by $`|\mathcal G|`$, its coefficients are values at $`t^{-1}`$ of the character of the corresponding summand of the regular representation. Its dimension is at most $`|\mathcal G|`$. The eigenvalues of each finite-order matrix have absolute value one, so the trace has absolute value at most the dimension. Thus $`|\sigma(e_0(t))|\le1`$, so if each ordinary norm of a translated vector is at most $`V_0`$, the sum has norm at most $`|\mathcal G|^2 V_0`$. The squared-norm factor is therefore at most $`|\mathcal G|^4`$. Summing over the final level classes costs at most another $`\exp(x^{30})`$, because each stabilizer has order at least one. The data give $`x^{30}+4\log|\mathcal G|\le x^{99}`$. Consequently

```math
\|\Theta_1 y_s\|_\sigma^2
 \le\exp\bigl(x^{99}+H-mR_*+2G+2\mathcal E\bigr).
```

The bound on $`\iota_1z`$ holds at every finite point, so translating the argument does not change it. The class count is for the target forms on $`Y_m`$, whose level contains the principal level of $`\pi_M\pi_N`$. Their rank is at most $`n_m`$, so Liu’s Proposition 20.1(b) gives the count $`\exp(x^{30})`$. [Class count](https://hexagonmath.org/pdf/2611.01236v1#page=136) [Translate formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L475-L488) · [Coefficient, square and class sum](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L519-L563) · [Liu, Proposition 20.5](https://hexagonmath.org/pdf/2611.01236v1#page=139)

## Rational normalization and cancellation

Put $`U=S_{\rm ns}\cup\{N\}`$, $`h_p=\lfloor g_p-e_p\rfloor`$, and $`c_B=\prod_{p\in U}p^{-h_p}`$. For the exact map in Theorem A(a), use the errors selected in the formal definition of the normalization. The [combined error chapter](combined-error-across-primes.md) describes a separate admissible choice. The calculation uses $`\sum_{p\in U}e_p\log p\le\mathcal E`$ and $`g_N=0`$. It applies to each choice with its own map $`P_s`$. [Choice of errors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L61) Since the gains vanish outside $`S_{\rm ns}`$, and $`h_p\ge g_p-e_p-1`$,

```math
\log c_B
 \le -G+\sum_{p\in U}e_p\log p+\sum_{p\in U}\log p
 \le -G+\mathcal E+b .
```

For the rounding bound in the readable edition, the small primes are fewer than or equal to $`\lceil x_1\rceil`$ in number and each has $`\log p\le x_1`$. Then $`\lceil x_1\rceil x_1+\log N\le b`$ by the admissible sizes. Liu proves the same last bound using Chebyshev’s estimate for the sum of the prime logarithms. [Rounding and gain factor](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L85-L149) · [Liu, Lemma 20.7](https://hexagonmath.org/pdf/2611.01236v1#page=141)

The normalized map is $`P_s\phi=c_B y_s`$. This positive rational scalar is fixed by every complex automorphism, so linearity of the lift and homogeneity of the squared norm give

```math
\begin{aligned}
 \|\Theta_1 P_s\phi\|_\sigma^2
   &=c_B^2\|\Theta_1y_s\|_\sigma^2\\
   &\le \exp\bigl(2(-G+\mathcal E+b)+x^{99}+H-mR_*+2G+2\mathcal E\bigr)\\
   &=\exp\bigl(H-mR_*+x^{99}+4\mathcal E+2b\bigr)\\
   &\le\exp\bigl(H-mR_*+fa(\log b)^4\bigr).
 \end{aligned}
```

The last inequality follows from $`x^{99}+2b\le3fa`$ and $`4L^3+3\le L^4`$, as in the table. Since each form in the short ramified spanning family satisfies the bound for every $`s,\sigma`$, the forms in the theorem span $`S`$. The proof uses the local correction estimates to choose a usable normalization. It does not require each initial short form to lie in every corrected local submodule. [Squared-norm scaling and end of the proof](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L227-L286)

## A calculation by hand

Take a two-prime example of the exponent arithmetic. Let $`g_2=5/2`$, $`g_3=0`$, and $`e_2=e_3=1/4`$. Then $`h_2=2,\ h_3=-1`$, so $`c_B=3/4`$. The factor $`\exp(2G)`$ is $`2^5=32`$. After the squared-norm normalization it is $`32(3/4)^2=18`$. Equivalently, the exact rounding remainders $`g_2-h_2=1/2,\ g_3-h_3=1`$ leave $`2^{2(1/2)}3^{2(1)}=18`$. The large terms cancel before any bound on rounding is needed.

Keeping a common multiplier at every conjugate requires the rationality used in the proof. If one merely assumes a positive real algebraic scalar $`c=2-\sqrt3`$, the automorphism sending $`\sqrt3`$ to $`-\sqrt3`$ sends $`c`$ to $`2+\sqrt3`$. On a coefficient equal to 1, the conjugate squared norm after scaling is $`(2+\sqrt3)^2`$, which exceeds $`c^2`$. These are exact models of the scalar arithmetic, separate from the admissible lift construction.

The lower endpoint also matters in the numerical comparison. With $`L=8`$, the endpoint remainder $`15L/2`$ and the two allowance slots at their caps give $`8+23(8)+15(8)/2=252\le32(8)`$. Lower the endpoint by another $`L`$ and the same comparison gives $`260>256`$. This tests the absorption inequality at the specified endpoint.

[x-level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L635-L641
[free-level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L514-L538
[expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L352-L383
[kernel-size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L226-L257
[rows]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L271-L329
[classes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L248-L312
[projection]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L519-L563
[branch]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L697-L748
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L355-L393
[gain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L74-L139
[group-size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L605-L619
[allowance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L342-L393
[error-choice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean#L37-L61
