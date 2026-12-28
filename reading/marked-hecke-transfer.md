# Moving the marked Hecke operators through the lower lifts

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. Author derivation from named
inputs for Liu’s Theorem 19.8(b)–(c), with the transfer in Theorem 19.7.
Independent exact-text review is due.

A source Hecke operator is a finite sum over neighbouring lattices. The
problem is to move a copy of that operator into the datum of each theta
lift without losing the local divisibility. A bound on the determinant
of the source operator will be needed for the later colength argument.
Here the calculation concerns the gauge of the image.

## Statement and normalization

Fix the admissible data of [02][data] and one coefficient embedding
$`\iota_p`$ into $`\mathbf C_p`$, with $`|p|_p=p^{-1}`$. Take an
exceptional rational prime $`p<x_1`$ and a twist $`\vartheta`$ with
$`p\nmid N\operatorname{Norm}Q(\vartheta)`$. In particular $`p`$ is
inert in $`K`$, $`p\not\equiv\pm1\bmod m`$, and the order of $`-p`$
modulo $`q_0`$ is odd and at most $`r_p=\lceil\log_p m\rceil`$.
The marked primes $`\Lambda`$ lie over $`p`$, are induced by $`a`$-places,
and are disjoint from their conjugates. Write $`\Phi_a`$ for the $`a`$-places
and $`w_\tau`$ for the prime induced by $`\tau`$ through $`\iota_p`$.
A full mark contains $`w_\tau`$ or $`\bar w_\tau`$ for every
$`\tau\in\Phi_a`$. Let $`\Psi`$ be a weak chain datum for $`\vartheta`$.
It has finite support on tuples of translates of the integral vacuum.
The coefficient-weighted tensor sum is jointly invariant at the chain
levels and the coefficients are $`p`$-integral. Away from
$`N\operatorname{Norm}Q(\vartheta)`$ the translates have at most the
denominator prescribed by the generator of norm $`M`$.
[Weak datum][weak] · [Standard data and support][standard] · [Marked primes][marks]

Write $`X_j`$ for the definite spaces of rank $`n_j=k+j(t+1)`$, $`m>0`$
for the number of lifts and $`f=|\Phi|`$. Use $`\mathcal M`$ for the
integral source forms at the specified $`X_0`$ level, to distinguish
this module from the integer $`M`$ in the level. The base-point-one
gauge of an integral form is at most one at every finite point. Let
$`T_{\ell,i}^{(j)}`$ be the Hecke sum at $`\ell`$ on $`X_j`$, of the
double coset of $`\operatorname{diag}(pI_i,I_{n_j-i})`$. A marked prime
is split over its conjugation-fixed place and $`p`$ is a uniformizer
there. The complementary component at $`\bar\ell`$ is determined by
unitarity. Set

```math
\begin{gathered}
 S=\{\tau:w_\tau\in\Lambda\},\quad
 A_\ell=a\,\#\{\tau\in\Phi_a:w_\tau=\ell\},\quad
 Y_\ell=p^{A_\ell}T_{\ell,r_p}^{(0)},\quad
 Y=\prod_{\ell\in\Lambda}Y_\ell,\quad
 \nu_p=r_pf(n_m+r_p),\\
 b_j=r_p\sum_{\sigma\in S}c_j(\sigma)-\beta_p(j,S),\qquad
 \lambda_p=fa(\log b)^2/p,\qquad
 j_p=\lceil 2mfa/p\rceil .
\end{gathered} \tag{1}
```

Here $`Y`$ may be formed in any fixed order and products act from the
rightmost factor first. Operators at distinct selected primes commute
because their adelic supports, including the conjugate primes, are
disjoint. The number $`c_j(\sigma)`$ counts columns of height strictly
between $`1`$ and $`n_{j+1}`$; $`\beta_p(j,S)`$ is the charged derivative
allowance of [19.8(a)][one-lift]. The gain $`g_p`$ is the one in
[step 08][exceptional], namely $`m`$ times the sum of the long-row
prime contributions plus $`k`$ times the total short-weight contribution
inside the same parentheses. In the source, $`j_p`$ and $`\nu_p`$ are
integers and $`b_j,\lambda_p,g_p`$ are real.
[Source Hecke operator][scaled] · [Gain, loss and exponents][budgets]

For the restricted weak chain $`R_{\vartheta,\Psi}`$ and $`v\in\mathcal M`$,
we will prove

```math
\operatorname{GaugeLe}\!\left(1,p^{\sum_{j<m}(|\Lambda|\nu_p+b_j)}\right)
                 \bigl(R_{\vartheta,\Psi}(Y^m v)\bigr). \tag{2}
```

This is a pointwise norm statement on $`Y_m`$. We say a form has
valuation at least $`z`$ when its gauge is at most $`p^{-z}`$ everywhere.
For a full mark, (2) gives valuation at least $`g_p-2\lambda_p`$.
The same valuation holds for the glued, restricted chain $`B_{\vartheta,\Psi}`$
of a chain datum, on $`Y^m\mathcal M+p^{j_p}\mathcal M`$.
[Liu, Theorems 19.7–19.8][liu-transfer]

## The Hecke sum and the uniform transfer coefficients

The sum defining $`T_{\ell,i}^{(j)}`$ uses one representative for each
coset $`uK_\ell`$ in the double coset, with $`K_\ell`$ the local maximal
compact subgroup. On a $`K_\ell`$-fixed vector the value is independent
of each representative. For $`i=r_p`$ on the source, changing to the
free class representatives gives precisely the incoming edge sum from
[step 06][edge]. Its matrix on each edge uses the chosen rational basis
change and right level change. The degree-$`a`$ factor at each even
place supplies $`p^a`$, giving $`p^{A_\ell}`$ in all. The resulting
matrix sum represents $`Y_\ell`$ and preserves $`\mathcal M`$. On
a target datum, the same coset definition sums the target group actions
on the datum. There is one term per coset and no division by the
number of cosets. The edge comparison on the source uses freeness;
the target sum uses the coset formula in the representation on data.
[Finite Hecke sum][cosets] · [Source edge identity][edge-formal]

Fix $`\ell\in\Lambda`$, a tuple $`x`$ in the support, and a stage $`e`$.
Let $`\psi_{x,e}`$ be its translated vacuum and $`\Theta_{x,e}`$ the
corresponding lift. Both components above the conjugation-fixed place
are away from $`M,N,\operatorname{Norm}Q(\vartheta)`$. Thus the translation
is integral there, its vacuum projection fixes it, and both rank-twisted
base-change characters are unramified. They agree with the base change
of the lift character at the two even ranks. On the maximal compact
subgroup the determinant character is trivial. It follows from
equivariance that the datum is spherical at $`\ell`$ and the lift
preserves sphericity. The value $`\chi_{e+1}(p)`$ of the base-changed
lift character at the split local uniformizer has $`p`$-adic norm
one. Its exponent is the difference of the sums of the lift weights
over the two conjugate fibres. Multiplication by the class of $`-p`$
interchanges them and preserves these weights, so that difference is
zero. [Vacuum and characters][vacuum] · [Character norm and residue degree][character]

The residue cardinality is $`q_\ell=p^{2h}=z^2`$, where $`z=p^h`$
and $`2h\le f`$. Indeed the residue degree is the order of the class
of $`-p`$ in the field's place group. That order is divisible by the
even integer $`m`$, and is at most the size $`f`$ of the group.
Put $`P_e(U)=\sum_i(-U)^i q_\ell^{\binom i2}T_{\ell,i}^{(e)}`$.
The unramified Hecke identity for the equivariant pairing, Liu
Appendix B.16, supplies the polynomial relation on $`\ell`$-spherical
forms $`w`$:

```math
P_{e+1}(U)\Theta_{x,e}w
 =R_e(U)\Theta_{x,e}\!\left(P_e(z^{t+1}U)w\right),\qquad
 R_e(U)=\prod_{s=0}^{t}(1-q_\ell^s z^{n_e}\chi_{e+1}(p)U). \tag{3}
```

The source and target Frobenius parameters in that identity are
$`z^{n_e}\chi_{e+1}(p)`$ and $`z^{n_{e+1}}\chi_{e+1}(p)`$. Their ratio,
multiplied by $`q_\ell^{t+1}`$, is $`z^{t+1}`$ because the rank
increases by $`t+1`$. The identity uses the split local vacuum and
equivariance; its finite-field subspace-counting proof is imported.
The displayed polynomial has integral coefficients under $`\iota_p`$,
constant coefficient one, and depends on the stage and the fixed
twist and prime. In particular the same polynomial works for every
$`x`$ in the support. [Pairing identity][pairing] · [Specialization][poly]

Write $`d_s=[U^s]R_e(U)^{-1}`$, with $`d_s=0`$ for $`s<0`$. These are
integral: $`d_0=1`$, and for $`s>0`$,
$`d_s=-\sum_{a=1}^s[U^a]R_e(U)\,d_{s-a}`$.
Multiplying by $`R_e^{-1}`$ in (3) and taking the coefficient of $`U^i`$
gives the following identity for $`0\le i\le n_e`$:

```math
p^{h i(t+i)}\Theta_{x,e}T_{\ell,i}^{(e)}
   =\sum_{i'=0}^i(-1)^{i+i'} d_{i-i'} q_\ell^{\binom{i'}2}
                    T_{\ell,i'}^{(e+1)}\Theta_{x,e}. \tag{4}
```

The exponent comes from $`z^{(t+1)i}q_\ell^{\binom i2}`$.
For $`i\le r_p\le\min(k,t)`$ it is at most $`f r_p t`$,
since $`2h\le f`$ and $`t+i\le2t`$. Multiply (4) by the
remaining nonnegative power of $`p`$. The resulting coefficients
are integral and the index remains at most $`r_p`$.
[Coefficient comparison][coefficients] · [Uniform stage cost][stage-cost]

Write $`C_{x,e}=\Theta_{x,e-1}\cdots\Theta_{x,0}`$ with $`C_{x,0}=1`$.
At $`e=0`$ the Hecke expression has coefficient one at $`i=r_p`$
and zero at the other indices. After $`e`$ lifts, suppose
$`p^{e f r_p t}C_{x,e}T_{\ell,r_p}^{(0)}`$ is a combination of
$`T_{\ell,i}^{(e)}C_{x,e}`$, $`i\le r_p`$. Apply $`\Theta_{x,e}`$
and multiply by $`p^{f r_p t}`$. Apply the one-stage formula
to each $`i`$; the coefficient at $`i'`$ is the sum over $`i'\le i\le r_p`$
of the old coefficient times the one-stage coefficient. Intermediate
forms stay spherical by (3), and the coefficients stay integral and
independent of $`x`$. As $`(j+1) t\le mt\le n_m`$ for $`j<m`$,
multiplication by $`p^{\nu_p-(j+1) f r_p t}`$ yields coefficients
$`c_{\ell,j,i}`$ such that on $`\ell`$-spherical source forms

```math
\sum_{i=0}^{r_p}c_{\ell,j,i}T_{\ell,i}^{(j+1)}C_{x,j+1}
   =p^{\nu_p} C_{x,j+1}T_{\ell,r_p}^{(0)},\qquad
   |c_{\ell,j,i}|_p\le1 . \tag{5}
```

This uses the normalization with the larger nonnegative payment
$`\nu_p`$ on the right. [Iteration and padding][iterate]

The source level contains $`K_\ell`$, since $`p\nmid MN`$ and both
local norm-generator factors in the principal-level condition are
units there. The source Hecke sum preserves the source level.
Consequently (5) applies on the complex space of that level,
including the scaled and Hecke-transformed forms used below.
[Source level and spherical source][scaled]

## One stage, with a list of marked primes

Fix $`j<m`$. For a list $`L`$ of distinct members of $`\Lambda`$, put
$`Y_L`$ equal to its ordered source product. The table states the
three properties of a single complex-linear map $`t_{j,L}`$ on the
finite data space of the lift, uniform over $`x`$ in the support.

| Property | Exact domain and assertion |
| --- | --- |
| Level action | At $`\psi_{x,j}`$, $`t_{j,L}`$ commutes with $`\omega(a,b)`$ for every finite source group element $`a`$ and every $`b`$ in the standard maximal compact target level. In particular it commutes there with the two levels of the joint action. |
| Lift identity | For every source form $`y`$ of the specified level, the lift with datum $`t_{j,L}\psi_{x,j}`$, applied to $`C_{x,j}y`$, equals $`C_{x,j+1}Y_Ly`$. |
| Gauge | Give the target an adelic component $`g_\ell=1`$ for $`\ell\in L`$ and $`g_\ell`$ in a basic double coset of index at most $`r_p`$ for each other member of $`\Lambda`$. At the datum translated by $`\omega(1,g)`$, the kernel raises gauges between base points $`1,1`$ by at most $`p^{E_L}`$, where $`E_L=\sum_{\ell\in\Lambda}A_\ell+b_j+\sum_{\ell\in L}(\nu_p-A_\ell)`$. |

For $`L`$ empty take $`t_{j,L}=1`$. The unprocessed components meet
the hypothesis of (a) because every original datum of the support
is standard of level one at $`p`$. Now adjoin $`\ell\notin L`$ at
the front of the product, and let $`\rho`$ be the Weil action of the
target group on data. Define

```math
t_{j,(\ell,L)}
 =\left(p^{A_\ell-\nu_p}\sum_{i=0}^{r_p}
                 c_{\ell,j,i} T_{\ell,i}^{\rho}\right)t_{j,L}.
 \tag{6}
```

The commutation property for $`t_{j,L}`$ and sphericality of
$`\psi_{x,j}`$ make $`t_{j,L}\psi_{x,j}`$ spherical at $`\ell`$.
The component of a target compact element at $`\ell`$ permutes the
cosets on a spherical vector. Its components away from the split
pair commute with each coset action. The source group commutes with
the target action. This proves the first property
for (6). The lift intertwines $`T_{\ell,i}^{\rho}`$ on data with
$`T_{\ell,i}^{(j+1)}`$ on forms. Use the previous lift identity with
$`Y_Ly`$ as the resulting input to $`C_{x,j+1}`$; (5) for that
source form and the scalar in (6) give $`C_{x,j+1}Y_\ell Y_Ly`$.
[Level commutation and intertwining][intertwiner] · [List induction][list]

For the gauge property, the new test tuple is identity at the
added prime. For each coset representative $`u`$ of $`T_{\ell,i}^\rho`$,
the group action joins $`u`$ at that component, leaving all other
components of $`g`$ alone. This tuple satisfies the previous
property. The product of the two local embeddings into the
unitary group is legitimate because the marks and their conjugates
are disjoint. Each translated summand therefore has bound $`p^{E_L}`$.
The ultrametric inequality gives the same bound for their sum.
Multiplication by $`c_{\ell,j,i}p^{A_\ell-\nu_p}`$ costs at most
$`p^{\nu_p-A_\ell}`$. A second application of the ultrametric
inequality gives $`p^{E_L+\nu_p-A_\ell}`$ across the indices $`i`$.
With the full list and $`g=1`$ the $`A_\ell`$ cancel exactly and
the bound is $`p^{|\Lambda|\nu_p+b_j}`$.
[Joining the coset actions][join] · [Gauge scalar in the induction][list-gauge]

## All stages and the full mark

Set $`t_j=t_{j,\Lambda}`$. At stage $`j`$, the modified chain
applied to $`v`$ equals $`C_{x,j}(Y^j v)`$. This holds at $`j=0`$.
In the next stage apply the lift identity with $`y=Y^jv`$ to get
$`C_{x,j+1}(Y^{j+1}v)`$. The same $`t_j`$ works for every tuple
in the sum. The modified tensors remain jointly invariant:
apply the original invariance to the linear test map composed
with the tensor of the $`t_j`$, and use their level commutation
on the support. This proves equality of the two weighted chains
after summation and restriction. [Chain induction][chain] · [Joint invariance][gauge-chain]

For the gauge of that sum use the normalized trace identity of
Liu Proposition 19.3(a)–(b), with the measures that give each
chosen level volume one and with trivial stabilizers at every
integrated stage $`j<m`$. Under joint invariance the expression
is the finite sum over class tuples and $`x`$, with coefficient
$`\Psi(x)`$ on each product of kernels. The freeness input is for
the chosen level in ranks at most $`n_m`$, using the prime
threshold $`p_i>(8n_m)^2`$ from 02. The source starts at gauge one
or less. The kernel bounds multiply inside each term, and the
integral coefficients and the ultrametric inequality preserve
the bound under the two finite sums. At $`p\ne N`$, on restriction
$`X_m\to Y_m`$ the scale from the generator of norm $`N`$ is a
$`p`$-unit and integral branching has norm at most one in the
compatible gauges. The pointwise bound survives the restriction,
giving (2). The lower-chain Haar and stabilizer derivation is a
named trace input to this calculation.
[Free class sum and chain gauge][gauge-chain] · [Freeness input][free] · [Restriction off $`N`$][restriction]

For a full mark put
$`H=|\Phi_a\cap S|\,a/x_1`$ and $`E=fa(\log b)^2/(mp)=\lambda_p/m`$.
Every collision has odd positive exponent. If its initial
$`a`$-place is outside $`S`$, the induced prime is the conjugate
of a marked prime. Its odd partner induces the marked prime.
So the collision sum outside $`S`$ is zero. The derivative
comparison of Liu Theorem 19.4(b), at the inert uniformizer
of valuation one, gives $`\beta_p(j,S)\ge g_p/m+H-E`$.
[Liu, Theorem 19.4(b)][liu-derivative] · [Collision clearance][collision] · [Derivative comparison][beta-bound]

For the other inequality, each $`\sigma\in S`$ lies in an orbit
of an $`a`$-place under the class of $`-p`$. Its order modulo
$`q_0`$ is odd, so the orbit cannot meet a $`b`$-place, whose class
modulo $`q_0`$ is $`-1`$. Thus
$`c_j(\sigma)\le a/x_1+x^{60}`$, by the short-column bound.
If $`p\le m`$, then
$`r_pc_j(\sigma)\le a/(pm)`$. To see the numerical step,
use $`r_p\le m\le 2\sqrt x`$, $`x_1\ge x^{10^6}`$ and
$`a\ge x^{100}x_1^2`$. They give $`m^3\le x_1/2`$ and
$`m^3x^{60}\le a/2`$. Consequently
$`r_p(a/x_1+x^{60})\le a/m^2\le a/(pm)`$.
If $`p>m`$, then $`r_p=1`$ and the odd order modulo $`q_0`$ is
one. Every place in $`S`$ is an $`a`$-place in this case, and
$`x^{60}\le a/(pm)`$ since $`p<x_1`$. Both cases give

```math
r_p c_j(\sigma)
 \le a/(pm)+\mathbf 1_{\Phi_a}(\sigma)\,a/x_1 . \tag{7}
```

The same 02 scales imply
$`f r_p(n_m+r_p)m x_1\le a`$: use $`f\le x^{12}`$,
$`r_p m\le4x`$ and $`n_m+r_p\le37x^{11/2}`$,
so the left side is at most $`148x^{37/2}x_1`$.
Since $`|S|,|\Lambda|\le f`$, summing (7) and adding
$`|\Lambda|\nu_p\le f a/(pm)`$ gives

```math
|\Lambda|\nu_p+r_p\sum_{\sigma\in S}c_j(\sigma)
   \le H+\frac{2fa}{mp}\le H+\lambda_p/m. \tag{8}
```

Here $`(\log b)^2\ge2`$. The scale $`a\ge x^{100}x_1^2`$
follows from $`a=xb`$ and $`\log b\ge 10^6\log x_1`$.
The inequality (8) applies to any mark; the vanishing collision
sum used for the lower bound on $`\beta_p(j,S)`$ needs fullness.
[Short columns][low-columns] · [Weight and size comparison][low-bound] · [02 size inventory][sizes]

Subtract the lower bound for $`\beta_p(j,S)`$ from (8). The term
$`H`$ cancels, so the exponent per lift is at most
$`(2\lambda_p-g_p)/m`$. Sum over precisely $`m`$ lifts and change
from gauge to valuation to obtain $`g_p-2\lambda_p`$ on the
first summand of $`Y^m\mathcal M+p^{j_p}\mathcal M`$.
[Full-mark valuation][local-full]

For the second summand use the unmarked derivative comparison
for the same weak datum. If $`C_p`$ denotes its collision sum
with no places removed, the comparison gives valuation at least
$`g_p-\lambda_p-m C_p`$ on $`\mathcal M`$. The geometric sum over
positive exponents gives $`C_p\le fa/(p-1)\le2fa/p`$;
hence multiplying the input by $`p^{j_p}`$ pays for $`m C_p`$.
The valuation on that summand is at least $`g_p-\lambda_p`$.
For a chain datum, the gluing expansion supplies one weak datum
$`\Psi'`$ with $`B_{\vartheta,\Psi}=R_{\vartheta,\Psi'}`$ for
every source form, so use both bounds with that same $`\Psi'`$.
Linearity and the minimum rule for the valuation of a sum give
$`g_p-2\lambda_p`$ on the stated module. This is the valuation
input to step 08. Its colength estimate uses a different result.
[Gluing as an equality of maps][glue] · [Unmarked collision payment][crude] · [Two-summand bound][two-summands]

## Worked controls

The local edge control uses the double coset
$`K\operatorname{diag}(13,1)K`$ for $`K=\mathrm{GL}_2(\mathbf Z_{13})`$.
The cosets $`uK`$ are indexed by the fourteen lines of
$`\mathbf F_{13}^2`$, obtained by reducing each index-13
lattice between $`13\mathbf Z_{13}^2`$ and $`\mathbf Z_{13}^2`$.
In a scalar coefficient model outside the admissible parameter system,
give the line at infinity
contribution 1 and give each of the thirteen other lines
contribution 13. The sum is $`1+13\cdot13=170`$, of valuation
zero. Drop the edge at infinity and the sum becomes $`169`$,
of valuation two. The Hecke sum and the shortened sum
therefore cannot be interchanged. The model uses prescribed
scalar values to test the summation rule.

For the marked exponent, take $`b_j=-5,\ \nu_p=6`$ and two
values of $`A_\ell`$, 9 and 4. The exponents for an empty list,
after adding the first prime, and after adding both are
$`8,5,7`$. Thus the increment may be negative; clamping it to
zero would give 10 at the end. The full value is indeed
$`2\cdot6-5=7`$. These are model inputs for the signed algebra.

## Premises and use downstream

| Input | Hypotheses to carry | Exact part supplied here |
| --- | --- | --- |
| 02 field and size data | $`n_j=k+j(t+1)`$, $`m`$ even, $`r_p\le m\le\min(k,t)`$, $`f\le x^{12}`$, $`n_m\le35x^{11/2}`$, $`a=xb`$, and the two logarithmic scale steps. The primes forming $`M`$ split in $`K`$ and satisfy $`p_i>(8n_m)^2`$, with $`N>x_1`$. | Marked primes are off $`MN`$; the marked residue degree and rank give (3)–(5). Freeness and the estimates (7)–(8) use the specific 02 hypotheses. [02][data] · [Size inventory][sizes] |
| Weak datum and twist | One fixed embedding and $`\vartheta`$, $`p\nmid N\operatorname{Norm}Q(\vartheta)`$, supported integral translates at the marked primes, integral coefficients, and joint invariance of the tensor sum. | Sphericality, level-one input to (a), common coefficients in (5), and the finite gauge sum in (2). [Weak datum][weak] · [Level-one check][standard] |
| Source levels and edge sum | $`K_\ell`$ is contained in the specified source level; the chosen representatives are free. A source edge uses the degree-$`a`$ normalization at each even place. | Counts every edge with its coefficient, identifies the action of $`Y_\ell`$, and preserves $`\mathcal M`$. The separate elementary-divisor estimate is available for colength. [Step 06][edge] · [Source level][scaled] |
| Marked neighbour and local pairing | Each basic index is $`\le r_p`$, split components are extended with their conjugates, and the two unramified characters have the common unit value after the rank factors. | (a) starts the gauge induction. The pairing identity provides the uniform triangular coefficient calculation rather than a local determinant bound. [One lift][one-lift] · [Pairing][pairing] |
| Coefficient-one trace, restriction and gluing | Levels of volume one with trivial integrated stabilizers, $`p\ne N`$, and one expanded weak datum for the whole glued map. | The finite trace, restriction and weak-datum equality are the named inputs from Liu 19.2–19.3. This chapter supplies their marked gauge application. [Trace][gauge-chain] · [Restriction][restriction] · [Gluing][glue] |
| Full mark and unmarked collision bound | Fixed full $`\Lambda`$, inert uniformizer valuation one, same $`\beta_p(j,S)`$ and gain $`g_p`$ on all stages, and the ceiling $`j_p`$. | The signed cancellation yields valuation $`g_p-2\lambda_p`$ on the sum of the two source submodules. [Full-mark result][local-full] · [Two-summand estimate][two-summands] |

The modified chain starts with $`v\in\mathcal M`$ and has the same
image as the original chain on $`Y^m v`$. The colength argument uses
the elementary-divisor estimate and the determinant composition bound.

[data]: milestone-02-field-places-levels.md
[sizes]: milestone-02-size-consumer-inventory-20261201.md
[edge]: hecke-edge-elementary-divisors.md
[one-lift]: marked-one-lift-estimate.md
[exceptional]: exceptional-prime-divisibility.md
[liu-transfer]: https://hexagonmath.org/pdf/2611.01236v1#page=129
[liu-derivative]: https://hexagonmath.org/pdf/2611.01236v1#page=126
[weak]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L995-L1006
[standard]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L168-L209
[marks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L48-L119
[scaled]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L452-L482
[budgets]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L73-L107
[cosets]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Hecke/Basic.lean#L242-L260
[edge-formal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/HeckeEdges.lean#L720-L752
[vacuum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L362-L419
[character]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L420-L462
[pairing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Unramified/HeckeTransfer.lean#L489-L527
[poly]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L475-L523
[coefficients]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L550-L601
[stage-cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L604-L666
[iterate]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L679-L797
[intertwiner]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L801-L835
[join]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L837-L865
[list]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L888-L951
[list-gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L952-L973
[chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L984-L1027
[gauge-chain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L214-L266
[free]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L500-L550
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L288-L353
[collision]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L484-L503
[beta-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L493-L554
[low-columns]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L203-L217
[low-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L515-L554
[local-full]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L248-L283
[glue]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L354-L389
[crude]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L195-L242
[two-summands]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/LocalDivisibility.lean#L374-L398
