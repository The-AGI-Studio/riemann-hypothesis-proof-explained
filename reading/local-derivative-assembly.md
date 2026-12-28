# From local theta derivatives to the gauge of one lift

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author manuscript for milestone 04, audit rows 1–18. 1 December 2026,
Toronto. The argument is due to Levent Alpöge working with Claude. Vincent Liu
gives the one-curve input in Theorem 11.8, the derivative calculation in
§§12–13, and the gauge transfer in Theorem 17.5. [One curve][liu-curve] ·
[Divisibility][liu-jet] · [One lift][liu-gauge]

## Statement

Fix admissible tower parameters as in Liu's Definition 8.1. In particular
$`18480\mid q_0`$, $`d`$ is prime, and $`d\equiv q_0/2-1\pmod{q_0}`$. Use
$`K=\mathbb Q(\sqrt{-d})`$, $`E=K(\zeta_{q_1})`$ at one fixed tower level,
and the chosen period lattice $`C=\mathrm{cmPeriod}\,\mathcal O_K`$ with
complex multiplication by $`\mathcal O_K`$. The hypotheses used from milestone
02 here are the tower conductor and its split-prime support in $`K`$, the
place labels $`\Phi=(\mathbb Z/q_1)^\times`$, their count $`f=\varphi(q_1)`$,
and the ranks and standard spaces of the chosen edge when applying the
result to an edge. Every prime dividing $`q_1`$ splits in $`K`$. Fix a
coefficient reading $`\iota_p:\mathbb C\to\mathbb C_p`$. Take the standard
definite source and target Hermitian spaces of ranks $`m,N`$ over $`E`$, with
positive standard signs, identity base points and the fixed Weil data. Use
the standard finite Hom space on their matrix coordinates. [Field and places][field] ·
[Rank and place construction](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places)

**Derivative bound.** Suppose $`p`$ is nonsplit in $`K`$. It is then odd since
$`d\equiv7\bmod 8`$ and $`2`$ splits, and $`p\nmid q_1`$. Require $`m\le N`$
and $`\kappa_\tau(h)=0`$ for $`m<h<N`$, at every $`\tau`$, where
$`\kappa_\tau(h)`$ is the number of columns of height $`h`$ in the diagram.
Take any level-one standard datum $`\psi`$ and any complex scale multiplier
$`c_s`$ with $`|\iota_p(c_s)|_p\le1`$. The theta Taylor series $`F_\psi`$ has
argument $`c_s\,\mathrm{jetScale}\,z`$, with
$`\mathrm{jetScale}=\mathrm{periodFactor}\,\mathrm{areaScale}/\mathrm{cmPeriod}`$.
All of its coefficients are read through $`\iota_p`$.

Choose a set $`S\subseteq\Phi`$ and nonnegative integer charges $`w(\tau,h,b)`$
on places, heights and target rows. At a fixed row $`b`$, for every $`e\in I_p^\circ`$ and every occurring ordered pair of heights $`h,h'<N`$ at
$`\tau,\tau_e`$, respectively, require a positive charge on at least one side
if $`h=1`$ and either $`\tau\in S`$ or both $`h'=1`$ and $`\tau_e\in S`$.
Erase the height-one columns at $`S`$ to obtain $`\kappa^\circ`$. Let
$`B,B^\circ`$ count boxes below height $`N`$, before and after erasure.
For every pair of fillings $`i',i`$ in the chosen integral target and source
bases, put $`A_{i'}=\sum w(\tau,h,b)`$ over the counted boxes of $`i'`$.
Then for the ordinary Schur jet $`J(\psi)`$,

```math
|\iota_p(J(\psi)_{i'i})|_p\le p^{A_{i'}-\Delta_p},\qquad
 \Delta_p=D_p(\kappa^\circ)+\gamma_p(B-B^\circ)
             -fN^3(1+\log_p\max(B,1)).
\tag{1}
```

With the same $`A_{i'}`$, the bound holds for the ordinary derivative
along the product $`P_{i',Y}`$ of filled minors for **every** integral
direction $`Y`$ at that $`i'`$. To define $`D_p(\lambda)`$ for a diagram
$`\lambda`$, let $`u_\tau,v_\tau`$ count its height-one and other columns below
$`N`$, and let $`l_\tau`$ count the boxes in the other columns. With
$`\nu=v_p(\pi_p)`$, $`I_p=I_p^\circ\setminus\{0\}`$ and $`t_+=\max(t,0)`$, set

```math
\begin{aligned}
 D_p(\lambda)
 &=\nu\sum_{\tau}\sum_{e\in I_p}
 \left[(u_\tau/p^e-u_{\tau_e}-v_{\tau_e})_+
       +(l_\tau/p^e-l_{\tau_e})_+-v_\tau/p^e\right]-C_p,\\
 C_p&=0\text{ if inert},\\
 C_d&=\tfrac12\sum_\tau
 \left[\min(u_\tau,u_{\tau_0}+v_{\tau_0})+v_\tau+\min(l_\tau,l_{\tau_0})\right].
 \end{aligned}
\tag{2}
```

The series is absolutely convergent, by the geometric bound
$`(u_\tau+l_\tau+v_\tau)p^{-e}`$. A height-zero column can contribute to
$`v_\tau`$ and has zero boxes. [Exact source statement][formal-jet] ·
[Predicted divisibility](local-derivative-truncated-count.md)

**Gauge transfer.** For this clause take any rational prime $`p`$, a fixed
complex jet scale $`c`$, a fixed kernel source subgroup, a nonzero
$`\delta\in\mathcal O_K`$, and a standard datum $`\Psi`$ at level $`\delta`$
above $`p`$. Standard means a finite integral-coefficient combination of
normalized vacuum translates on the Hom space whose translation vectors are
integral above $`p`$ after multiplication by $`\delta`$. Use a valid lift
weight: $`m<N`$, the same rank fit, weighted automorphic characters $`a,b`$
with their prescribed finite residue characters and determinant exponents
$`e_{a,\tau},e_{b,\tau}`$, and source exponent
$`e_{b,\tau}+\kappa_\tau(m)`$. Take $`x,y`$ integral invertible above $`p`$ in
the finite target group, and a finite target point $`D`$ whose readings
$`\sigma_\tau=\iota_p\circ\Phi_\tau\circ\mathrm{conj}`$ on its induced
completions are diagonals $`(u_{\tau,b})_{b=1}^N`$. For each target filling set

```math
\lambda_{i'}=\prod_\tau
 \left(\prod_b u_{\tau,b}\right)^{e_{a,\tau}}
 \prod_{\tau}\prod_{\text{boxes of }i'_\tau,\ h<N}u_{\tau,b},
 \qquad L_{i'}=|\lambda_{i'}|_p.
\tag{3}
```

Suppose, for a real $`H`$, that $`L_{i'}|\iota_p(J(\psi)_{i'i})|_p\le H`$ for every
standard $`\psi`$ at the same $`\delta`$ and every target and source filling.
It suffices to assume the corresponding weighted bound on the minor
derivative for every such $`\psi`$, target filling and integral direction.
Then $`\Xi=\omega(1,xDy)\Psi`$, using the weighted finite Weil action, satisfies

```math
\|J(\omega(g,g')\Xi)\xi\|_{g',p}\le
       \max(H,0)\,\|\xi\|_{g,p}
 \quad\text{for every finite } g,g'\text{ and every source vector }\xi .
\tag{4}
```

Here the gauge at $`q`$ is the maximum coordinate norm after applying
$`R_p(q^{-1})`$ to the coefficients read by $`\iota_p`$. The maximum on an
empty coordinate set is zero. In this statement $`J`$ always denotes the
complex jet matrix at the stated scale. Its entries in (1) are the
ordinary jets of the embedded series because differentiation uses integer
factorials and coefficients of integral Schur polynomials.
[Weighted gauge source][gauge] · [Liu, Theorem 17.5][liu-gauge]

## Notation

| Here | Meaning across the lemmas |
| --- | --- |
| $`m,N,f,h`$ | Source rank, target rank, number of infinite place labels, and column height. $`N`$ here is a rank. The principal and last level primes of milestone 02 are separate, as is the kernel subgroup denoted $`K`$ in row 18. |
| $`\iota_p,\Phi_\tau,\sigma_\tau`$ | The first reads coefficients, including those of the Taylor series. The second is the complex embedding at a place label. The third reads finite matrices at the place induced by $`\iota_p\Phi_\tau\mathrm{conj}`$. |
| $`v_p,\mathcal O,\pi_p,q_p,\rho_p,\varpi`$ | $`v_p(p)=1`$, $`v_p(0)=+\infty`$, and $`\mathcal O`$ is the valuation ring of $`\mathbb C_p`$. Use $`(\pi_p,q_p)=(p,p^2)`$ inert and $`(\iota_p(\sqrt{-d}),p)`$ ramified. Then $`\nu=v_p(\pi_p)`$, $`\rho_p=\nu/(q_p-1)`$, $`v_p(\varpi)=\rho_p`$, and $`c_\varpi=\varpi^{p+1}/p`$. The residue field used for evaluation is the quotient by the maximal ideal of $`\mathcal O`$. Coupling congruences instead use $`\mathcal O/(\pi_p)`$. |
| $`e,\tau_e,I_p^\circ,\gamma_p`$ | The ordered coupling has power $`p^e`$ on its source and partner $`\tau_e=(-p^e)\tau`$. Exponents are positive odd when inert and all nonnegative when ramified. $`\gamma_p=1/(p-1)-\rho_p=\nu\sum_{e\in I_p}p^{-e}`$. The determinant exponents $`e_{a,\tau},e_{b,\tau}`$ are unrelated to $`e`$. |
| $`S,B,B^\circ,A_{i'},H`$ | Erased places, degrees before and after erasure, the filling's charge, and the uniform gauge bound called $`B`$ in row 18. The symbol $`S_e`$ in row 12 is an exponent-specific cost. |
| $`Z,Y,i',i,P_{i',Y},J_F`$ | $`Z_\tau`$ has target rows and source columns. $`Y_\tau`$ has source rows and direction columns. A filled height-$`h`$ column of $`i'`$ contributes the minor of $`Z_\tau Y_\tau`$ on its ordered rows and the first $`h`$ columns. $`J_F(P)=(P(\partial)F)(0)`$ uses ordinary partial derivatives. $`i`$ is a source filling. |
| $`T,y_C,\delta,\psi,\Psi`$ | $`T`$ is the one-curve formal parameter and $`y_C`$ its translated coordinate. The letter $`y`$ in $`xDy`$ is a target group element; the row-12 truncated cost will be $`\mathcal T`$. The nonzero standard-data level is $`\delta`$; $`\psi`$ ranges over test data and $`\Psi`$ is the datum being moved. |
| $`K_{p,s},K_{p,t},D,L_{i'}`$ | Source and target subgroups with the matrix and inverse integral at all places above $`p`$, the diagonal factor at the induced matrix places, and the norm of its action on the row $`i'`$. |

## The local calculation

**1. Take one curve and one scale.** Apply the named one-curve theorem to
$`C`$, with $`d`$ as above, $`p`$ prime nonsplit and the fixed reading
$`\iota_p`$. Use its normalized theta $`\theta(0)=1`$. It gives integral
series $`W_C,\Xi_C`$, $`\Xi_C(0)=0`$, and integral $`\lambda_{er}`$, with

```math
\theta(\varpi t)=W_C(t)\exp(c_\varpi\Xi_C(t)),\qquad
 \Xi_C(t)\equiv
   \sum_{e\in I_p^\circ,\ r\ge0}\lambda_{er}(t^{p^e}t)^{p^r}\pmod{\pi_p}.
```

The proof chooses $`\varpi`$ by $`T(\varpi t)=\varpi Y_C(t)`$ with integral
$`Y_C`$ and $`Y_C(0)=0`$. The same parameter algebra gives $`y_C=A_C(T)`$
with integral $`A_C`$ and $`A_C(0)=0`$. Substituting gives an integral
$`y_C(\varpi t)`$ with zero constant. The inert theorem also gives unit
$`\lambda_{e0}`$ for odd $`e`$; the estimate uses integrality. The identity
$`v_p(c_\varpi\pi_p)=(p+1)\rho_p-1+\nu=1/(p-1)`$ will pay the exponential
factorials. [One-curve theorem and choice of scale][curve] · [Parameter][parameter]

**2. Identify the partner.** For a coordinate from $`E`$ integral at every
place above $`p`$, the $`p^e`$-power of its conjugate reading at $`\tau`$
agrees modulo $`\pi_p`$ with its unconjugated reading at $`\tau_e`$.
Conjugation acts on the cyclotomic coordinate before Frobenius. At an inert
prime the odd power switches the quadratic reading back. At $`p=d`$ both
quadratic readings agree modulo $`\pi_p`$, including for $`e=0`$. This gives
the ordered partner on the entire integral local coordinate domain.
[Partner congruence](local-derivative-partner-congruence.md)

**3. Use the resolution of the identity.** Write $`a=(\tau,j)`$ for a
place and a Hom coordinate, with the same coordinate $`j`$ in its partner
$`a_e=(\tau_e,j)`$. For integral resolution vectors with multiplicities
$`m_j`$, the coefficient of $`z_a^{p^e}z_{a'}`$ in the reduced sum of the
ordered products of their linear forms is the corresponding entry of the
resolution matrix, with $`a`$ sent to $`a_e`$. Equivalently
$`\sum_j m_j L_j^{p^e}L_j\equiv\Gamma_e`$, where
$`\Gamma_e=\sum_a z_a^{p^e}z_{a_e}`$. The identity is an equality of sums
of coefficients if several ordered terms give the same monomial.
[Coupling identity](local-derivative-coupling.md)

**4. Factor the product.** Multiply the row-1 identities on the forms
$`L_j`$, with their multiplicities. If the extra factor is an integral
series in $`y_C(L_j)`$, it is integral after the common rescaling by
$`\varpi`$. In the exponent, reduce before taking any $`p^r`$-power.
In the quotient of characteristic $`p`$, that power is additive and fixes
natural multiplicities. The coefficient $`\lambda_{er}`$ stays outside the
power. The resulting exponent is the sum of $`\lambda_{er}\Gamma_e^{p^r}`$
up to $`\pi_p`$ times an integral zero-constant series. Absorb this last
series into the integral prefactor: the valuation of the scalar in its
exponential is $`1/(p-1)`$, and the term of order $`k\ge1`$ has excess
$`s_p(k)/(p-1)>0`$ after division by $`k!`$. The orders
$`(p^e+1)p^r`$ make each coefficient a finite calculation.
[Theta-product normal form](local-derivative-theta-product-normal-form.md)

**5. Supply that product for the actual datum.** The level-one datum uses the
integral vacuum $`\mathrm{vacuumScale}^{mN}\theta_{\rm vac}`$ with the
finite Heisenberg translations. At level $`\delta=1`$, the general scale
$`\bar\delta\,\mathrm{areaScale}/\mathrm{cmPeriod}`$ and outside power
$`\delta\bar\delta`$ give the base scale
$`a_0=\mathrm{areaScale}/\mathrm{cmPeriod}`$ and power one. Use the frame
with bound $`b_0^2`$ at $`b_0=q_1`$. Its Fourier denominator
$`(b_0^2)^{fmN}`$ is a $`p`$-unit. Approximate the finitely many finite
translations by rational vectors at the required lattice cosets, clear
their remaining denominators with integers prime to $`p`$, and choose one
common $`p`$-prime-to-$`k`$ refinement $`k`$ divisible by every resulting
multiple of $`b_0`$. Multiplication by $`k`$ puts each translation shift in its period
lattice. The translated one-curve theorem supplies
the factor $`\theta^{k^2}`$ and the integral series in $`y_C`$. More
explicitly the refinement uses vectors $`e_jw_i/(b_0 k)`$ and multiplicity
$`k^2`$, so its resolution entries contain the cancelling factor
$`k^2/(b_0 k)^2=1/b_0^2`$. The vectors are integral at every place above
$`p`$ by the finite-image conditions and the integrality of the Weil idele
there. The same product can be extracted from the finite sum of all
translates. [Level-one factorization](local-derivative-standard-data-level-one.md) ·
[Standard-data source][vacua]

**6. Rescale the entire jet.** The vacuum root spans the integral
coefficient readings of $`u\in E`$ with $`\alpha u`$ integral, for the fixed
Weil idele $`\alpha`$. The span contains $`q_1`$ since $`q_1\alpha`$ is
integral and has integral generators since $`\alpha^{-1}`$ is integral.
Because $`q_1`$ and the Chowla–Selberg denominator are $`p`$-units, the
period factor has norm one. Thus $`A=\iota_p(c_s\,\mathrm{periodFactor})`$
is integral. In the base-scale series substitute $`Az`$ everywhere,
including in its integral prefactor. The coefficient of
$`\Gamma_e^{p^r}`$ acquires $`A^{(p^e+1)p^r}`$. If $`A=0`$, the result is
the constant series. This yields the normal form for every datum and
scale in (1). [Normalized jet](local-derivative-normalized-jet.md)

**7. Keep only the couplings that can contribute.** For a homogeneous test
of degree $`B>0`$, only $`p^e\le B`$ can matter, since $`\Gamma_e`$ has
degree $`p^e+1`$. If those couplings become divisible by $`\pi_p`$ under
an integral linear substitution, each order-$`k`$ contribution to the
exponential carries enough $`\pi_p`$ to pay its factorial. The integral
prefactor stays integral. Thus the substituted series is integral through
degree $`B`$. At $`B=0`$, use the constant of the prefactor.
[Degree-limited substitution](local-derivative-degree-limited-substitution.md)

**8. Pay for divisibility with rows.** On the space of directions at one
place and height, impose the relevant linear forms with nonzero integral
moduli. For each additional form at positive height, pick a current
reading of least valuation. If all readings vanish, that form imposes
no extra cost. Otherwise the other readings are integral multiples of
the least one. Clear them by integral row operations and multiply the
pivot row by the modulus. All earlier divisibilities survive. The
determinant is nonzero and has valuation at most the sum of the moduli
valuations. Height zero has determinant one.
[Integral row elimination](local-derivative-row-elimination.md)

**9. Apply those rows to ordered tests.** For each retained $`e`$, test
$`\sum_j d_j^{p^e}d'_j`$ on the source and partner directions. A
linear form on the source uses chosen $`p^e`$-th roots and the modulus
$`\rho_e`$ with $`\rho_e^{p^e}=\pi_p`$. A form on the partner uses
modulus $`\pi_p`$. At height one all changed directions are multiples of
the original direction with index zero. The four combinations of
height one or larger give the three cost terms
$`\min(t_\tau/p^e,r_{\tau_e}+t_{\tau_e})+r_\tau/p^e+ \min(l_\tau/p^e,l_{\tau_e})`$. Here $`t`$ counts the unmarked height-one
columns below $`N`$, $`r`$ the other columns and $`l`$ their boxes.
The minima choose where to impose the linear tests, with source chosen
on a tie. Collect all constraints on the original directions before
doing any row operations, including both sets of constraints when a
place is its own partner. Only the stated ordered exemptions are left
for the charges. [New directions and determinant budget](local-derivative-new-directions.md)

**10. Compute the chain rule.** Multiply each new direction by
$`\varpi p^{w(\tau,h,b)}`$ for the row in the differentiated entry and
substitute linearly. In a column of height $`h`$, its array of
differential operators is the old array multiplied on the left by its
row scalars and on the right by $`g_{\tau,h}^{\mathsf T}`$, where
$`g_{\tau,h}`$ is the change of directions. The operators commute.
The derivative of the product of changed minors is the original
derivative times

```math
\varpi^B p^{A_{i'}}\prod_{\tau,h<N}
                     (\det g_{\tau,h})^{\kappa_\tau(h)} .
\tag{5}
```

Repeat the determinant for every counted column, even when columns
coincide. An empty column costs one.
[Determinant chain rule](local-derivative-determinant-chain-rule.md)

**11. Account for ordinary derivatives.** The term $`q_\beta X^\beta`$
of the homogeneous test extracts the series coefficient of $`X^\beta`$
times $`q_\beta\prod_j\beta_j!`$. With coefficients integral through
degree $`B`$, Legendre's formula gives the valuation bound
$`B/(p-1)-fN^3(1+\lfloor\log_p B\rfloor)`$, since there are
$`fN\sum_{h<N}h\le fN^3`$ substituted variables and each nonzero index
has at most $`1+\lfloor\log_p B\rfloor`$ digits. The bound uses the
ultrametric inequality on the finite sum. Degree zero extracts the
constant with factorial one. [Factorial bound](local-derivative-factorial-bound.md)

**12. Bound the costs after erasure.** For each positive exponent use
$`\min(x,y)=x-(x-y)_+`$ in the ordered cost. The full sum in valuation
units is $`\gamma_p B-D_p(\kappa)`$. In the ramified case the $`e=0`$
cost is an extra term, which gives the subtraction $`C_d`$ in (2).
Erasing the marked height-one columns removes the height-one counts
used in row 9 while leaving the other counts intact. The truncated
cost $`\mathcal T`$ is at most
$`\gamma_p B^\circ-D_p(\kappa^\circ)`$, by discarding nonnegative
tail costs. When $`N=1`$, every height-one column is full height and
its boxes contribute zero to $`B`$. [Truncated column count](local-derivative-truncated-count.md)

**13. Restore the exempt tests and divide out the costs.** Give charge
one to absent heights in the substitution; their contribution to
$`A_{i'}`$ is zero. Expand in $`\mathcal O/(\pi_p)`$ so mixed terms of
the $`p^e`$-power vanish before applying the pairing tests. At $`e=0`$
the exponent is one and the substitution expands directly. The ordered
coefficient is the pairing of row 9 multiplied by
$`p^{p^e w(\tau,h,b)+w(\tau_e,h',b)}`$. The pairing pays $`\pi_p`$ for a
nonexempt pair and the multiplier pays it for an exempt pair. Apply
rows 7 and 11. Subtract the valuation of (5), which is at most
$`\rho_p B+A_{i'}+\mathcal T`$, and use row 12 to obtain (1) for
the minor derivative. For $`B=0`$ the minor derivative is $`F(0)`$
of nonnegative valuation and $`D_p(\kappa^\circ)\le0`$ by the full-cost
identity. This also covers diagrams consisting of full-height columns.
[Charged count](local-derivative-charged-count.md)

**14. Choose an integral Schur basis.** For the explicit basis, straightening
an adjacent violation by the alternating shuffle puts the product of
minors in the span of the ordered fillings. The leading diagonal
monomials have coefficient one and determine their weakly ordered rows,
so the basis stays independent on reduction. One can also use the
pinned source's chosen basis. Its defining property is basis and
independence over every coefficient ring; its members also represent
the indicated filled products of minors. Keep one basis choice in each
rank throughout. [Integral basis](local-derivative-schur-basis.md) ·
[Source basis properties][basis]

**15. Keep the target filling when passing to an entry.** Expand each
minor of $`Z_\tau Y_\tau`$ by Cauchy–Binet. If $`m<N`$, a counted
column of height $`m`$ supplies one $`\det(Y_{\tau,[m]})`$ and rank fit
excludes every $`m<h<N`$. The other $`Y`$-products expand in the source
basis, which uses $`h<m`$. Thus
$`P_{i',Y}(Z)=\sum_i S_{i'i}(Z)b_i(Y)\Delta(Y)`$, with $`\Delta`$
the product of those full-source determinants. At $`m=N`$ it is one;
at $`m=0`$ the empty determinant is one. Apply the jet in $`Z`$, divide
by a largest nonzero entry in this row and reduce. The $`b_i\Delta`$
remain independent, since the reduction of the common determinant
product is nonzero. The resulting polynomial over the infinite residue
field takes a nonzero value. Lift that point to integral directions.
The resulting minor derivative attains the row's maximum; the all-zero
row needs no normalization. The charge stays $`A_{i'}`$ because the rows
of the filling never change. This proves the first inequality of (1)
in the chosen basis, including the formal choice by its own expansion
and basis properties. [Schur-entry comparison](local-derivative-schur-entry-comparison.md) ·
[Formal minor expansion][minor]

**16. Move the two finite points.** In the gauge, coefficient reading and
matrix reading are related by the conjugated embedding $`\sigma_\tau`$.
Rational left multiplication accompanies the rational action on the
vector; right multiplication by $`K_p`$ preserves its gauge because the
integral Schur action and its inverse preserve the unit ball. The
Cayley chart on skew-adjoint matrices and weak approximation yield a
rational source $`\gamma`$ and rational target $`\epsilon`$ such that

```math
g_0=\gamma_f g\in K_{p,s},\qquad
 g_1=\epsilon_f(g'xD)\in K_{p,t},\qquad Dg_1D^{-1}\in K_{p,t}.
\tag{6}
```

For the target, approximate in the open coset
$`(K_{p,t}\cap D^{-1}K_{p,t}D)(g'xD)^{-1}`$. This is one move for both
conditions. The gauge argument here permits split primes and $`2`$.
[Simultaneous integrality](local-derivative-simultaneous-integrality.md)

**17. The move preserves the standard module.** Put
$`\psi=\omega(g_0,g_1y)\Psi`$. Both group arguments and their inverses
are integral above $`p`$. The action on Hom is $`X\mapsto hXg^{-1}`$;
it and its inverse preserve integrality of $`\delta X`$ there. The
normalized global vacuum average is a finite sum of allowed translates
with unit multiplier, from the lattice cosets for the inverse Hom
point. The Heisenberg phase is a root of unity. The target character
and the inverse source character are separately units at the coefficient
reading, since their finite determinant idèles are units above $`p`$.
The same reasoning with inverse points shows equality of the standard
modules. In particular $`\psi`$ has the same nonzero level $`\delta`$
and the same vacuum normalization as $`\Psi`$.
[Standard-data stability](local-derivative-standard-data-stability.md)

**18. Read the moved jet in its gauge.** Write
$`\psi_0=\omega(g,g')\Xi`$ and $`\eta=R_{\infty,s}(\gamma)\xi`$.
Reindexing the theta sum by $`X\mapsto\epsilon^{-1}X\gamma`$ for
the rational pair preserves the sum with its automorphic characters.
In its coefficient pairing the finite action gives $`\psi`$, the
infinite source action gives $`\eta`$, and the inverse infinite target
action acts in the covector pairing. Thus
$`J(\psi)\eta=R_{\infty,t}(\epsilon)J(\psi_0)\xi`$. The source gauge moves
to identity. The target point satisfies
$`\epsilon_f g'=D^{-1}(Dg_1D^{-1}x^{-1})`$. The parenthesis belongs to
$`K_{p,t}`$ by (6), so the target gauge is at $`D^{-1}`$ and its inverse
acts by $`R_p(D)`$. In the same target basis this diagonal action
multiplies each row by (3). There is one entry factor per box, with
height $`h<N`$, and the target determinant twist. The source determinant
exponent already includes the full-source columns. Apply the uniform
hypothesis to the datum in row 17. For the minor version, apply row 15
with $`i'`$ fixed, then multiply by $`L_{i'}`$. The ultrametric maximum
norm now gives (4), also when a filling index set is empty.
[Weighted gauge for one lift](local-derivative-weighted-one-lift-gauge.md) ·
[Rational coefficient pairing][equivariance] · [Diagonal action][diagonal]

## One calculation through the derivative and gauge

Use a two-place part of a formal-series model, with inert $`p=5`$,
$`d=23,\ q_1=12`$, and labels $`1,7`$ modulo $`12`$. The tower
calculation here uses their local partner rule. These numbers are a
model of the local operations outside the full admissible parameter
system. The odd powers of $`5`$ give the same ordered partner
permutation, interchanging $`1,7`$. Take source rank one and target
rank two. Use five height-one columns at place $`1`$ and one at
place $`7`$, all filled by the target row $`1`$. This gives $`B=6`$.
Use $`S=\varnothing,w=0`$, integral direction $`1`$ and prefactor
$`1`$. In the model normal form keep only $`\lambda_{1,0}=1`$.
Then, on the chosen row, the degree-six part of $`F(\varpi z)`$ is
$`c_\varpi(z_1^5z_7+z_7^5z_1)`$. The other coordinates do not enter
this mixed derivative. Since $`v_5(\varpi)=1/24`$ and
$`v_5(c_\varpi)=-3/4`$, the coefficient of $`z_1^5z_7`$ in $`F`$
has valuation $`-3/4-6/24=-1`$. The ordinary derivative is
$`5!\,c_\varpi\varpi^{-6}`$, of valuation zero. Using its coefficient
alone would give valuation $`-1`$.

For the retained exponent $`e=1`$, take the height-one direction
at both places to be $`\rho_1`$ with $`\rho_1^5=5`$. Each ordered
coupling acquires $`\rho_1^6`$, whose valuation is $`6/5`$.
The determinant cost is $`5v_5(\rho_1)+v_5(\rho_1)=6/5`$.
The changed derivative has valuation $`6/24+6/5=29/20`$,
which is also the valuation of the chain-rule multiplier times
the original derivative. With one source row, the lower-rank basis
factor is $`1`$. The common full-source determinant factor is
$`Y_1^5Y_7`$, taking value $`1`$ at the chosen directions. For
the identity target diagonal, the weight in (3) is $`1`$ and this row's entry
has norm $`1`$ in the identity gauge. This computation concerns
one Taylor model and one filled row. The bound for all standard
data and all finite points is the quantified deduction in rows 13–18.

## The five seams and the chain interface

1. **Curve, vacuum and scale.** The coefficient embedding, chosen curve
   and $`\varpi`$ are fixed before the datum. Row 5 produces exactly the
   resolution and integral translated-coordinate factor used by rows 3–4.
   Row 6 scales the prefactor and the couplings together. The cited
   one-curve, translated isogeny and normalized vacuum results supply the
   stated inputs. [One-curve import][curve] · [Level-one inputs](local-derivative-standard-data-level-one.md)
2. **Directions, divisibility and derivative.** The same $`p^e\le B`$,
   ordered partner, row and below-$`N`$ cutoff run through rows 7–13.
   Collect original-direction conditions before eliminating. Apply the
   charge after reduction and use one scalar per box, one determinant per
   column, and the ordinary multi-index factorial. The ramified
   exponent-zero contribution and the degree-zero case are both included.
   [Charged count and zero case](local-derivative-charged-count.md)
3. **Rank and fixed filling.** The full-source determinant occurs exactly
   when counted by the target and absent from the source shape. The chosen
   basis remains independent on reduction. The direction depends on
   $`\psi,i'`$ but the target charge and diagonal weight remain fixed.
   The formal proof uses its chosen basis directly. Literal coordinate
   identification between the two basis choices would require change-of-basis
   maps and is unnecessary for this transfer. [Coefficient family][minor]
4. **From finite action to gauge.** The coefficient reading stays
   $`\iota_p`$; the diagonal readings use their induced conjugated places.
   Both target tests are for one rational point. The first gives same-level
   Weil stability, with source inversion and both character units.
   The second gives the integral right factor and the gauge action $`R_p(D)`$.
   [Same-level stability](local-derivative-standard-data-stability.md) ·
   [Rational equivariance][equivariance] · [Moved gauge][gauge]
5. **Uniformity at the chain input.** At level one, (1) holds for every
   moved datum and every pair of fillings at the fixed scale, or for every
   integral direction with fixed target filling. With $`S=\varnothing`$,
   $`w=0`$ and $`x=D=y=1`$, it gives the unweighted nonsplit one-lift
   bound (4) with $`H=p^{-\Delta_p}`$. For a marked application, (1) and
   (3) give the entry bound $`L_{i'}p^{A_{i'}-\Delta_p}`$. The chain must
   supply an actual integral–diagonal–integral factorization, the normalized
   coefficient scale and its integrality, charge coverage at the marked
   places, and a row-uniform inequality for these weighted entries.
   The pinned marked application identifies these inputs, including
   determinant balance. The integrated marked estimate and the chain
   remain open. [Marked interface][marked] · [Step 04 obligations](route.md)

This assembly has author checks. Row 18 and the assembled deduction await
independent exact-text review. The global lower chain, its subsequent
finite and archimedean estimates, and human mathematical review remain open.

[liu-curve]: https://hexagonmath.org/pdf/2611.01236v1#page=50
[liu-jet]: https://hexagonmath.org/pdf/2611.01236v1#page=66
[liu-gauge]: https://hexagonmath.org/pdf/2611.01236v1#page=100
[field]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L62-L87
[curve]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Exponent.lean#L693-L749
[parameter]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/FormalGroup/FormalParameter.lean#L218-L269
[vacua]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L478-L548
[formal-jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L241-L270
[basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L91-L155
[minor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L765-L825
[gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L186-L286
[equivariance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/CompactLift/ThetaKernelDefs.lean#L360-L412
[diagonal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L409-L440
[marked]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L304-L359
