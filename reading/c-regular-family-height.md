# From local clearing to the height of the lift determinant ratio

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto. This is the joined argument for
milestones 20 and 29. Levent Alpöge developed the underlying argument with Claude.
Vincent Liu gives the readable source in §§32, 35, 36 and 45. No human mathematician
has reviewed this draft. The [earlier budget draft](c-regular-twist-denominator-budget.md)
is retained at its recorded fingerprint.

The [existence trace](c-regular-twist-existence-trace.md), SHA-256
72d8595c25a9d27d080cfdc68fc1a996ea35c926b9fdf62b46bd7c20486d0641,
has an independent AI pass for the simultaneous choice and finite-to-divisible
passage from its stated premises. The clearing bounds below use the formal
results named at their application.

## One selected power for both projections

Fix admissible data $`D`$. Let $`x,x_1,b`$ be the scales, $`a=xb`$, $`L=\log b`$,
$`m`$ the number of stages, $`r`$ the rank in the good-lift clearing theorem,
$`k=r+1-m`$, $`t=5r`$, $`f`$ the number of infinite places, and $`d_T`$ the common
dimension of the spaces of good forms. Set $`\mathcal B=faL^3/(mk)`$.
An index $`\iota`$ specifies a rational prime $`\ell`$ and an isomorphism
$`\mathbb C\simeq\overline{\mathbb Q}_\ell`$. Use
$`|z|_\iota=\ell^{-v_\ell(\iota z)}`$. Write $`\vartheta_{\iota,j}=(\theta_\iota)^j`$.
For $`p=(\nu,z)`$, the ratio $`\rho_p(\vartheta,s)`$ has numerator
$`|L(z,(\nu\vartheta^s)^{-1})|`$ and denominator $`|L(z,\nu^{-1})|`$.
The chosen split-place factors and their conjugates are removed on both sides,
and the factors at the auxiliary modulus are also removed from the numerator.
[Liu, §36.1](https://hexagonmath.org/pdf/2611.01236v1#page=355)

At this fixed $`\iota`$, first choose the untwisted main summands for the finite list of
good-form eigensystems indexed by stage and for the finite list indexed by stage and
main pair. Put both lists and both signs of the ramified Hecke ratios into the
simultaneous twist choice. For each $`j`$, the full-space application takes the
summands from the first list, and the line application takes the summand for the
constant eigensystem from the second. Both take the auxiliary and Selmer hypotheses
for the *same* $`\vartheta_{\iota,j}`$. The modulus stays the same for $`1\le j\le m`$,
and its norm is prime to $`\ell`$. Make this choice at each $`\iota`$ to get
$`\theta`$. The allowance depends on $`\ell`$ alone.

| Condition | Where it enters and what it supplies |
| --- | --- |
| The first $`m`$ powers have the same tame modulus, with $`\ell\nmid \mathrm NQ`$. | The power condition is part of the $`m`$-fold twist data. Coprimality follows from excluding all places over $`\ell`$ in the auxiliary modulus. Later, $`U_\vartheta`$ preserves integrality under this condition and every rational power of $`\mathrm NQ`$ has local norm one. |
| Both signs for every ramified pair $`p`$ at every $`j`$. | The simultaneous choice gives $`\vert \rho_p(\vartheta_{\iota,j},s)^{-1}\vert _\iota\le\ell^{e'_\ell}`$ for $`s=\pm1`$. The two choices of $`s`$ change the character in the numerator. Each asserted estimate is for the reciprocal of its own Hecke ratio. |
| Full-space eligible inputs. | The good-lift range $`Z`$ has dimension $`d_T`$ by injectivity and the dimension equality. At the good-form idempotent $`e_0`$, the rank in the clearing estimate is $`r`$. The same operator $`\Lambda`$ clears the projection of every form integral at $`\iota`$ and orthogonal to the false lifts in the given predicate. |
| Main-pair eligible inputs. | Import `New.Selmer.denominatorLe_span_trivialLift` ([FitTwistsExist.lean, lines 434–464][rank-one-denominator]) for the auxiliary twist and the short divisible Selmer group of the twisted main summand for the trivial eigensystem. It clears the projection onto the line of the unscaled lift at the $`X-1`$ idempotent. Then `Selmer.DenominatorLe.norm_inner_starProjection_le` ([CentralAction.lean, lines 317–344][line-pairing]) bounds the pairing of two projected test forms. Each test form is integral at every place above $`\ell`$ and is orthogonal to the false lifts in the kernel of normalized descent at that idempotent. Trivial chosen-level $`U(1)`$ stabilizers allow the inverse central class sum to supply the line-perpendicular test in the clearing argument. The sum multiplies the projected pairing by $`H_1`$, which costs $`v_\ell(H_1)\log\ell`$ on division. |
| One allowance for every identification over a rational prime, summable over finite prime sets. | The two previous conditions hold with the common logarithmic allowance $`\gamma_\ell`$ in (1). This is the $`j`$-indexed denominator predicate. It has the same witness sequence at every $`j`$. |

The formal assembly is [the one-place construction][one-place], [the family construction][family]
and [the regular-family predicate][regular]. Liu gives Theorem 45.2 on p. 446
and the proof of Theorem 36.2 on p. 448. [Liu, §45](https://hexagonmath.org/pdf/2611.01236v1#page=446)

## Add the allowances over rational primes

Let $`M=p_0p_1`$ be the principal level, $`G`$ the chosen product of finite group
orders, $`H_o`$ the positive integer bounding the odd classes, and $`H_1`$ the
number of rank-one standard classes at the chosen level. Set $`h=r^8`$ and use
the following canonical exponents. The factorial and interval use the natural
weight $`\mathrm{natB}`$, whose real cast is $`b`$. In the product for $`\Pi`$,
$`u`$ runs through positive integers. [Natural and real scales][natural-b]

```math
\begin{aligned}
\Pi&=\prod_{\max(b-30h^3,0)<u\le b+30h^3}u,& F_0&=(2b)!\Pi^{h^3},\\
\lambda_\ell&=4\cdot10^6 f(m/k)\bigl(bv_\ell(M)+v_\ell(F_0)\bigr),&
e'_\ell&=(4f+3)r\,v_\ell(G)+2^{-\ell},\\
C_0&=8ft+2+(4t+1)h^{22}+h,& e_\ell&=t\,v_\ell(H_o)+C_0v_\ell(G),\\
\beta_\ell&=\lambda_\ell+(1+2t)e'_\ell+e_\ell+v_\ell(G),&
\gamma_\ell&=(\beta_\ell+v_\ell(H_1))\log\ell .
\end{aligned}\tag{1}
```

The terms pay for the crystalline defect, the Selmer length and twice the
ramification cost per rank gap, the denominator error, the final stabilizer clearing,
and the line's class count. The formal full-space result
`New.Selmer.denominatorLe_range_goodLift` gives
$`|\det\Lambda|_\iota\ge\ell^{-d_T r\beta_\ell}`$. The rank-one estimate
followed by the projected-pairing lemma gives pairings of norm at most
$`\ell^{\beta_\ell+v_\ell(H_1)}`$. Since $`H_1`$ is a positive integer, the same
$`\gamma_\ell`$ gives the two bounds $`|\det\Lambda|_\iota\ge e^{-d_T r\gamma_\ell}`$
and pairing norm at most $`e^{\gamma_\ell}`$.
[Full-space clearing][full-space-clearing] · [Local exponents][exponents] · [Crystalline term][defect] · [Twist error][twist-error]

For a positive integer $`n`$ and a finite set $`T`$ of rational primes,
$`\prod_{\ell\in T}\ell^{v_\ell(n)}`$ divides $`n`$. Taking logs gives
$`\sum_{\ell\in T}v_\ell(n)\log\ell\le\log n`$.
Also $`\sum_{\ell\in T}2^{-\ell}\log\ell\le\sum_{u\ge1}u2^{-u}=2`$.
The equality follows by writing $`u=\sum_{j=1}^u1`$ and summing geometric tails.
Consequently

```math
\begin{aligned}
\sum_{\ell\in T}\gamma_\ell\le{}&
4\cdot10^6f(m/k)(b\log M+\log F_0)\\
&+(1+2t)((4f+3)r\log G+2)
+t\log H_o+C_0\log G+\log G+\log H_1 .
\end{aligned}\tag{2}
```

For the size comparison, the admissible-scale and class-count inputs are
$`m^2\le4x`$, $`1\le f\le x^{12}`$, $`x^5\le r\le3x^5`$, $`\log M\le22L`$,
$`b\ge x_1^{10^6}\ge x^{10^{12}}`$, $`x\ge64`$, $`L\ge e^{1000}`$,
$`\log G\le x^{32}`$, and $`\log H_1\le x^{30}`$.
The odd-class bound is $`H_o\le 2^{4(C_E+t+3)^{27}}h_E`$,
where $`C_E=q_1d\le x^{13}`$ uses $`q_1\le x^{12}`$ and
$`d\le \log L/10^{12}\le x`$. The bound $`\log h_E\le x^{30}`$ comes from the
field class-number estimate. In particular
$`k,r,t\le x^6`$ and $`h\le x^{48}`$.
[Scales][scales] · [Magnitudes][magnitudes] · [Level bound][level] ·
[Field bounds][field] · [Group order][group-order] · [Class counts][classes]

The product $`\Pi`$ has at most $`60h^3`$ factors, each at most $`b+30h^3`$.
Since $`30h^3\le b`$ and $`120h^6\le b`$,

```math
b\log M+\log F_0
\le 22bL+2b\log(2b)+60h^6\log(b+30h^3)\le27bL .
```

The last two addends are bounded by $`4bL`$ and $`bL`$, using
$`\log(2b)\le2L`$ and $`120h^6\le b`$. The two polynomial inequalities in $`h`$
follow from $`h\le x^{48}`$, $`x\ge64`$, and $`b\ge x^{10^{12}}`$.
Enlarging $`27`$ to $`e^{180}`$, then dividing the first term of (2) by $`\mathcal B`$,
gives at most $`16\cdot 10^6e^{180}/L^2<1/2`$.
For the remainder, $`C_E+t+3\le x^{14}`$ gives $`\log H_o\le x^{2000}`$.
Also $`C_0\le16x^{1062}`$. The odd-class and denominator-error terms together
are at most $`x^{2006}+16x^{1094}\le x^{4000}`$.
The twist error alone sums to at most $`7x^{50}+2\le x^{999}\le x_1`$.
Using $`1+2t\le3x^6`$ in (2) bounds the remainder by $`6x^{4000}`$.
Since $`m\le2x`$ and $`k\le x^6`$, $`\mathcal B\ge b/(2x^6)>12x^{4000}`$.
Thus $`\sum_{\ell\in T}\gamma_\ell\le\mathcal B`$.
[Valuation sums][valuation-sums] · [Finite-set budget][budget]

A height certificate uses a common nonzero multiplier $`H`$, an upper bound
$`\log|\sigma H|\le\alpha`$ at all complex automorphisms $`\sigma`$, and
nonnegative allowances $`u_\ell`$ with $`\log|Hy_\iota|_\iota\le u_\ell`$.
Its total bound is $`\alpha+\sum_{\ell\in T}u_\ell`$ for every finite prime set
$`T`$. Multipliers multiply and allowances add. For each fixed $`j,p,s`$ take
$`H=1,\ \alpha=0,\ u_\ell=e'_\ell\log\ell`$ for the family
$`y_\iota=\rho_p(\vartheta_{\iota,j},s)^{-1}`$. Its height is at most $`x_1`$.
This and (1)–(2), with the formal rank-one import, supply the fields of the regular-family definition.
[Height definition and calculus][height] · [Liu, §45.3–45.4](https://hexagonmath.org/pdf/2611.01236v1#page=447)

## One lift: two identities and one height estimate

Write $`Z_j(\vartheta)`$ for the Gram determinant of the good lift $`u_\vartheta`$.
In $`Z_j`$ the argument denotes the stage twist $`\vartheta`$.
Let $`\Delta_j(\vartheta)`$ be the determinant of the compression
$`P_Z U_\vartheta|_Z`$ on its lift range. The source comparison theorem supplies
$`U_\vartheta`$, a positive-definite operator $`U_0`$ on the source independent of
$`\vartheta`$, and the identity
$`u_\vartheta^*U_\vartheta u_\vartheta=\rho_j(\vartheta)U_0`$,
where $`\rho_j(\vartheta)=\Gamma_j(\vartheta)/\Gamma_j(1)`$ is the quotient of
products of nonzero Hecke values. Write the injective $`u_\vartheta`$ as a square
map from the good forms onto $`Z`$. Taking determinants on both sides gives

```math
Z_j(\vartheta)\Delta_j(\vartheta)=\det(U_0)\rho_j(\vartheta)^{d_T}.
```

Indeed, the two determinants contributed by $`u_\vartheta^*`$ and
$`u_\vartheta`$ have product $`\det(u_\vartheta^*u_\vartheta)=Z_j(\vartheta)>0`$.
The right side is nonzero. At the trivial twist $`\rho_j(1)=1`$.
Dividing gives the direct and inverse identities

```math
\begin{aligned}
\frac{Z_j(\vartheta)}{Z_j(1)}
 &=\frac{\Delta_j(1)}{\Delta_j(\vartheta)}\,\rho_j(\vartheta)^{d_T},\\
\frac{Z_j(1)}{Z_j(\vartheta)}
 &=\frac{\Delta_j(\vartheta)}{\Delta_j(1)}\,\rho_j(\vartheta)^{-d_T}.
\end{aligned}\tag{3}
```

The comparison input also sends lifts into the orthogonal complement of the
false lifts and preserves their integrality when $`\ell\nmid\mathrm NQ`$.
By the formal full-space clearing bound used in (1),
$`\Lambda P_Z U_{\vartheta_{\iota,j}}|_Z`$ preserves integral lifts.
The local gauge result lets us scale any nonzero eigenvector until it is integral
and all scalars preserving its integrality have norm at most one. The corresponding
eigenvalue must therefore have norm at most one. Multiplying over eigenvalues with
multiplicity bounds the determinant by one. Dividing by $`|\det\Lambda|_\iota`$ gives
$`|\Delta_j(\vartheta_{\iota,j})|_\iota\le e^{d_T r\gamma_\ell}`$.
The comparison at the trivial twist gives $`|\sigma\Delta_j(1)|\le e^{3d_T A}`$
for all $`\sigma`$, where $`A=fmbL^2`$. With $`H=\Delta_j(1)`$,
the compression factor of the inverse identity in (3) therefore costs
$`d_T(3A+r\mathcal B)`$.
[Comparison theorem][comparison] · [Compression identity and bounds][compression] ·
[Liu, Lemma 36.3](https://hexagonmath.org/pdf/2611.01236v1#page=355)

For a main pair $`p`$, the source relates the reciprocal Hecke ratio to
$`(\mathrm NQ)^{n_p-1}\|\phi_1\|^2/\|\phi_\vartheta\|^2`$, with $`n_p`$ the rank
of the rank-one lift's target and $`\phi_\vartheta\ne0`$. The tests are chosen at
$`\iota`$ and its conjugate with the *same fixed* $`\vartheta=\vartheta_{\iota,j}`$.
The source test-form estimate provides $`c_0\ne0`$ independent of $`\iota`$,
with $`|\sigma c_0|\le e^\mathcal B`$, and an auxiliary ramified ratio
$`\rho_*=\rho_{q_2}(\vartheta,1)\ne0`$. Write
$`J_\vartheta=\langle\Xi,\phi_\vartheta\rangle\langle\phi_\vartheta,\Xi'\rangle`$.
Multiplying the conjugate estimates gives

```math
|J_\vartheta|_\iota\ge
 |c_0\overline{c_0}\rho_*^2|_\iota\,\ell^{-2s_\ell},
```

where $`s_\ell`$ is the sum of the local prime-sum exponents at the infinite-place
weights. The lower bound is positive. Let $`u_\vartheta^{\rm line}`$ be the unscaled
lift of the constant function in the main-pair space for the fixed rank witness
and twist $`\vartheta`$. Both normalizations use those same lift data.
If $`V`$ is the vacuum scale, $`\pi_M`$ the source's `D.piMBar`,
$`J_0`$ the jet scale and $`d_p=\sum_\tau(p.\mathrm{negWeight}(\tau)-z)`$, then

```math
\phi_\vartheta=V^{n_p}(\overline{\pi_M}J_0)^{d_p} u_\vartheta^{\rm line}.
```

The scaled lift is nonzero, so the scalar and the unscaled lift are both nonzero.
Multiplying back by the inverse scalar gives
$`\mathbb C u_\vartheta^{\rm line}=\mathbb C\phi_\vartheta`$.
The orthogonal projections therefore agree. With the Hermitian pairing linear
in its second slot, the projection of $`\Xi'`$ is
$`\phi_\vartheta\langle\phi_\vartheta,\Xi'\rangle/\|\phi_\vartheta\|^2`$.
Pairing it with the projection of $`\Xi`$ gives $`J_\vartheta/\|\phi_\vartheta\|^2`$.
[Lift normalization][line-normalization] · [Common line in the projection estimate][common-lift-line]

The archimedean jet size is $`s_\infty(i)=\log(i!)+i\log(M/\Omega)`$, where
$`\Omega`$ is the period constant of the admissible data. The corresponding
finite-place sum is

```math
s_{\rm fin}(y,\tau)=
 \sum_{1\le n\le a}\Lambda(n)(1-\chi_K(n))
       \bigl(y/n-\kappa(\operatorname{placeOfInt}(-n)\tau)\bigr)_+ .
```

Here $`\Lambda(n)`$ is the von Mangoldt function, $`\chi_K`$ is the quadratic
character of $`K`$, $`u_+=\max(u,0)`$ for real $`u`$, and the place action uses
the identity place when $`n`$ is not prime to $`q_1`$, the place-label modulus.
For each finite prime set $`T`$,
$`\sum_{\ell\in T}2s_\ell\log\ell\le\sum_\tau s_{\rm fin}(\kappa(\tau),\tau)`$.
[Jet and prime-sum definitions][direction-defs] · [Prime-sum comparison][prime-sum]

Cancelling the four factors recovers the reciprocal ratio after multiplying by
the modulus power:

| Factor | Height bound and justification |
| --- | --- |
| $`\Vert \phi_1\Vert ^2`$ | $`\mathcal B-\sum_\tau s_\infty(\kappa(\tau))`$, the source's untwisted-norm estimate. |
| $`J_\vartheta/\Vert \phi_\vartheta\Vert ^2`$ | $`\mathcal B`$, from the formal line-pairing lemma on the common line and (2), with multiplier 1. |
| $`\rho_*^{-2}`$ | $`2x_1`$, the auxiliary pair is ramified and its inverse ratio has height at most $`x_1`$. |
| $`\rho_*^2/J_\vartheta`$ | $`2\mathcal B+\sum_\tau s_{\rm fin}(\kappa(\tau),\tau)`$, using $`H=c_0\overline{c_0}`$, allowances $`2s_\ell\log\ell`$, and the finite prime-sum comparison. |
| $`(\mathrm NQ)^{n_p-1}`$ | Local norm one. More generally, for a rational exponent with denominator $`v>0`$, raising the norm to $`v`$ gives an integer power of the unit norm, hence one. |

Set $`D_{\rm dir}=\sum_\tau(s_\infty(\kappa(\tau))-s_{\rm fin}(\kappa(\tau),\tau))`$.
This symbol is the signed sum of prime contributions. The four heights add to
$`4\mathcal B+2x_1-D_{\rm dir}\le6\mathcal B-D_{\rm dir}`$, since
$`\mathcal B\ge b/(2x^6)\ge x_1`$.
The source factorization of $`\rho_j`$ has $`k/2`$ squared main ratios and
$`5m`$ squared ramified ratios. The main block runs from $`7m/2+1`$ to
$`7m/2+k/2`$, with sign $`+1`$. The ramified blocks have lengths $`7m/2,m,m/2`$,
with respective signs $`+1,+1,-1`$. These counts use even $`m,k`$ and
the admissible critical pairs. The ramified lengths add to $`5m`$.
The reciprocal product costs $`k(6\mathcal B-D_{\rm dir})+10m x_1`$;
the modulus factor has local norm one. The exponent $`d_T`$ in (3) multiplies
that cost by $`d_T`$. Together with the compression term this gives

```math
h\!\left(\frac{Z_j(1)}{Z_j(\vartheta_{\iota,j})}\right)
 \le d_T\bigl(3A+(r+6k)\mathcal B+10mx_1-kD_{\rm dir}\bigr)
 \le d_T\left(\frac{faL^4}{m}-kD_{\rm dir}\right).\tag{4}
```

Here $`h(\cdot)\le c`$ denotes a certificate of height at most $`c`$.
For the last inequality, $`k\ge r/2`$ follows from $`r\ge x^5,\ m\le2x`$.
Dividing the three positive terms by $`kL\mathcal B=faL^4/m`$ bounds them by
$`12/L^2,\ 8/L,\ 40/L^4`$, respectively, using $`m^2\le4x,\ x_1\le b,\ f\ge1`$.
Their sum is below 1 for $`L\ge16`$.
[Untwisted norm][untwisted] · [Test forms and main-pair ratio][main-pair] ·
[Prime-sum comparison][prime-sum] · [Factorization and counts][counts] ·
[One-lift height][one-height] · [Liu, Theorems 35.19 and 36.4](https://hexagonmath.org/pdf/2611.01236v1#page=353)

## The chain and the direction of the bound

Let $`Z(\theta)`$ be the chain Gram determinant and let
$`S(\theta)=(\mathrm NQ(\theta))^{e/2}\prod_{i<j}\rho_{i,j}(\theta)`$,
with $`1\le i<j\le m`$ and $`e`$ independent of $`\theta`$.
The chain source gives positivity of all determinants and the direct identity
$`Z(\theta)/Z(1)=S(\theta)^{d_T}\prod_j Z_j(\theta^j)/Z_j(1)`$.
Taking reciprocals gives $`Z(1)/Z(\theta)=S(\theta)^{-d_T} \prod_j Z_j(1)/Z_j(\theta^j)`$. Each $`\rho_{i,j}`$ comprises $`t`$ ramified
ratios at $`\theta^{j-i}`$ with $`1\le j-i\le m-1`$, and the modulus factor costs
zero. Thus $`S^{-1}`$ costs at most $`m^2t x_1\le b`$. This follows from
$`m^2\le4x,\ t\le x^6,\ b\ge x_1^{10^6},\ x_1\ge x\ge64`$.
Summing (4) for the same $`m`$ powers and adding the scalar contribution gives

```math
h\!\left(\frac{Z(1)}{Z(\theta_\iota)}\right)
 \le d_T\bigl(b+faL^4-mkD_{\rm dir}\bigr).
```

This is the direction used by the lattice comparison in Theorem C.
The completion scalar there uses the separate turn ratios, on both indices
$`0\le i,j<m`$, with squared cost $`2m^2t x_1\le b`$.
[Direct factorization and quotient ratios][chain] · [Inverse and lattice use][long] ·
[Liu, Theorem 32.14](https://hexagonmath.org/pdf/2611.01236v1#page=296) ·
[Liu, Proposition 36.5 and §36.4](https://hexagonmath.org/pdf/2611.01236v1#page=357)

### Earliest missing input for a forward height bound

The first termwise obstruction is in (3), at the compression estimate in
Liu 36.3(d) and the corresponding use of the estimate in 36.4. A sufficient
missing input here is a certificate $`H\ne0,\ \alpha,\ (u_\ell\ge0)`$ with
$`|\sigma H|\le e^\alpha`$,
$`|H\Delta_j(1)/\Delta_j(\vartheta_{\iota,j})|_\iota\le e^{u_\ell}`$ for every
$`\iota`$ over $`\ell`$, and $`\alpha+\sum_{\ell\in T}u_\ell\le C`$ for a specified
finite bound $`C`$ and every finite prime set $`T`$. With a fixed multiplier this
requires lower local control of the twisted compression determinant. The available
inequality is an upper local bound. One would also need control of the forward
Hecke factor in (3), or a joint bound that accounts for cancellation between the
two factors. The two signs in regularity do not give reciprocal directions for
the same Hecke value. The pinned proof bounds the inverse determinant quotient
in Theorem 36.4 and Proposition 36.5. [Compression and one-lift argument][one-height] ·
[Liu, §§36.2–36.3](https://hexagonmath.org/pdf/2611.01236v1#page=355)

One can see the insufficiency of the inequalities without modeling any theta lifts.
In a scalar model take $`d_T=1,\ \Lambda=1,\ \Delta_j(1)=1,\ \rho_j=1`$ and
$`\Delta_j(\vartheta_{\iota,j})=\ell`$. The integral compression has local norm
$`1/\ell`$ and meets the upper bound with $`\gamma_\ell=0`$. Formula (3) gives
the inverse family $`y_\iota=\ell`$, of height at most zero with $`H=1`$,
and the forward family $`y'_\iota=1/\ell`$.
A multiplier for $`y'`$ has uniformly bounded images at $`2`$, since $`y'=1/2`$
there. The same algebraicity input used in the constant-family product-formula
lemma makes $`H`$ algebraic. A nonzero algebraic number is a unit away from a
finite set of rational primes, by clearing denominators in monic polynomials
for it and its inverse. At every other prime $`|Hy'_\iota|_\iota=\ell`$;
the finite-set sums of $`\log\ell`$ over these primes are unbounded.
This model concerns the stated inequalities. It supplies no counterexample in
the actual regular twist family. [Algebraicity input][algebraicity] · [Height lemma][constant-height]

## Worked arithmetic

| Check | Calculation | Weakened calculation |
| --- | --- | --- |
| Count rational primes once. | Raw exponent 2 at 2 and 3, and $`H_1=2`$, give $`3\log2+2\log3=\log72`$. | Counting a second identification at 2 as another prime gives $`\log576`$. Dropping $`v_2(H_1)`$ gives norm allowance 4 for a pairing $`1/8`$ of norm 8. |
| Keep rank and dimension. | At 2 let $`r=3,d_T=2,\gamma_2=\log2`$. Then $`\Lambda=8I_2`$ and compression $`I_2/8`$ give the integral product $`I_2`$. The compression determinant has norm 64. | Dropping dimension gives 8. Dropping rank gives 4. |
| Invert the matching factors together. | With $`\det U_0=4,\Delta_j(1)=2,\Delta_j(\vartheta)=3,\rho_j=5,d_T=2`$, the two Gram determinants are $`2`$ and $`100/3`$. The inverse quotient is $`3/50`$, and the direct quotient is $`50/3`$. | Inverting the compression but retaining the direct Hecke power in the inverse quotient gives $`75/2`$. |
| Compare the two local height directions in the scalar model. | At 2 and 3 the inverse norms are $`1/2,1/3`$, both at most 1. The forward norms with $`H=1`$ are 2 and 3, with product 6. | Applying the inverse bound to the forward family gives allowance 1, which fails at both primes. |

[one-place]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L475-L512
[family]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L514-L535
[regular]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/FitTwists.lean#L152-L234
[exponents]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FirstOrder/TraceRelations.lean#L66-L155
[defect]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/LocalLoss/Basic.lean#L115-L129
[twist-error]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/GaloisRepresentations/SelmerHypotheses.lean#L299-L312
[scales]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L50-L77
[magnitudes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L55-L84
[natural-b]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L92-L106
[level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Magnitudes.lean#L503-L520
[field]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Sizes.lean#L121-L172
[group-order]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L603-L619
[classes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L153-L224
[valuation-sums]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L61-L86
[budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L232-L256
[height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L37-L169
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L554-L586
[compression]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L625-L714
[untwisted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L521
[main-pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L850-L964
[prime-sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L148-L169
[counts]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L1025-L1091
[one-height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L722-L781
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Chain/NormOfChain.lean#L392-L450
[long]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L108-L250
[algebraicity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/NumberTheory/PadicLimitsValuation.lean#L42-L66
[constant-height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L174-L221

[rank-one-denominator]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L434-L464
[line-pairing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CentralAction.lean#L317-L344
[full-space-clearing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L415-L433
[line-normalization]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CharacterLiftNorm.lean#L94-L103
[common-lift-line]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L907-L915
[direction-defs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L248-L264
