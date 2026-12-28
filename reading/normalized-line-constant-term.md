# The normalized line constant term

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter for milestone 18, 1 December 2026. It derives the
one-plane constant term, the scalar used in exchange descent and the separate
descent of vanishing. The inputs are the normalized Weil slice and its
covariance, rational Witt and Iwasawa disintegration, and the real Fock
estimates and slice extension identified below. The full exchange and
peak argument require further chapters.
Milestone 18 audit (earlier editorial record) ·
Step 27 review (earlier editorial record)

## 1. Data, measures and the statement

Fix a CM field $`E`$ with the Weil data in the pinned source. These include
the primitive 5040th root, a purely imaginary $`j`$ positive on the chosen CM
type, $`(1-j^{-1})/2`$ integral, a splitting character $`\upsilon`$, and
a finite idele $`\alpha_f`$ that makes the integral finite adeles self-dual
for the pairing $`(z,t)\mapsto\psi_f(j\alpha_f\bar\alpha_f zt)`$.
Write $`\alpha_0`$ for the scale idele with finite part $`\alpha_f`$
and complex components $`(2\pi\operatorname{Im}\tau j)^{-1/2}`$.
Conjugation is the CM involution. At infinity the local module of a complex
number is its squared modulus.

Fix Hermitian spaces $`W,V`$ with $`n=\operatorname{rk}W`$ even and
$`r=\operatorname{rk}V`$, and adapted splittings $`A,X`$ of one hyperbolic plane
off $`W',V'`$ over $`W,V`$, respectively. The frames consist of dual isotropic
vectors and the isometric inclusion of the complement. Fix the ordering of the
rows of a square matrix in each rank. Let $`\nu`$ be a split tame character
of $`[U(1)]`$ of weight $`\mu`$, with $`S\ne\varnothing`$ a set of split
places disjoint from $`\bar S`$. Put
$`\widetilde\nu(b)=\nu(b/\bar b)`$ and $`Q=\prod_{w\in S}q_w`$.
Here $`q_w`$ is the size of the residue field. The local character $`\chi`$ at
the selected places is primitive on residue units. The datum
$`\operatorname{row}_y`$ reads the inverse character of the determinant after
stacking $`y`$ with the variable rows, on the integrally invertible locus.
It is zero elsewhere. Take $`y`$ integral at $`S`$.
The plane datum uses $`y`$ composed with the projection to $`W`$,
the Schwartz vector $`v`$ at infinity, and the specified vacuum away from
the selected places. Use the Weil actions twisted by
$`\operatorname{rankTwist}(\nu^{-1},n)`$ and its rank $`n+2`$ counterpart.

| Integration | Measure | Where the normalization enters |
| --- | --- | --- |
| Constant term along $`A`$ | Probability Haar on the adelic unipotent radical modulo its rational points | The mean of a constant is that constant. The central integral selects isotropic vectors. |
| Additive line Fourier transform | Self-dual for the global Weil pairing, in the coordinates of $`\alpha_0`$ | The quotient by the rational line has volume one in Poisson normalization. At the ramified split reading the normalized additive character has conductor $`\mathcal O_w`$. The additive lattice $`\mathcal O_w`$ has volume one. |
| Iwasawa coordinates on the $`V'`$ side | Idele class Haar, the induced quotient measure on $`[U(V)]`$, and Haar on the fixed maximal compact $`K'\subset U(V')(\mathbb A)`$ | The density is $`\lvert a\rvert^{r+1}`$ for the Levi that acts by $`a^{-1}`$ on the line. The fixed change-of-measure scalar is denoted $`c_{\mathrm{Iw}}\ne0`$. |
| Unfolded multiplicative integral | Haar on the ideles, split as fixed archimedean Haar times $`\rho_\beta`$ on finite ideles in the coordinate for side $`\beta`$ | The finite factor is multiplied by $`v_\beta=\rho_\beta(\prod_w\mathcal O_w^\times)>0`$. This volume is fixed independently of $`\nu,S`$. |
| Cone integral | The same $`K'`$ Haar times archimedean multiplicative Haar | At a complex place the radial part is proportional to $`dr/r`$ and the angular part to circle Haar. The finite part of $`K'`$ fixes the datum for the specified twisted action. |

For $`g\in U(W)(\mathbb A)`$ write $`T(v;y,g)`$ for the lower theta integral,
and $`\mathrm{CT}(u,g)`$ for the upper constant term on the plane datum.
For $`u=1`$ or $`r=n`$, let $`e=r-n/2`$. There is a real-analytic function
$`\mathcal Z`$ on $`\mathbb R`$ such that $`\mathrm{CT}(u,g)=\mathcal Z(e+1)`$.
For real $`x\ge1`$ put $`P(x)=|\alpha_0|^x Q^{x-1/2}`$. The two values are

```math
\begin{aligned}
\mathcal Z(x)&=\varepsilon_+ P(x)L^S(x,\nu)\,
        T(\operatorname{cone}_x v;y,g),\\
\mathcal Z(1-x)&=\varepsilon_- P(x)L^S(x,\nu)\,
        T(\operatorname{cone}^{*}_x v;y,g).
\end{aligned}
```

The positive numbers $`|\varepsilon_\pm|`$ depend on the fixed data and the
side. The phases can depend on the character. Both formulas use the same
positive $`x`$ in every factor on the right. The scalar level $`u`$, the row
$`y`$ and the vectors can vary without changing these coefficients.
[Weil data][weil] · [Liu, Appendix B.19, Theorem B.32(b)–(e)][liu-b] ·
[Exact source statement and coefficient][formula]

## 2. Unfolding and the two Levi transforms

Use the normalized source and target mixed slices, whose residual zero-term
maps are equivariant for the corresponding block Levi actions. Write $`F`$
for the datum in the plane. The constant term of its kernel is a sum over
rational vectors of $`V'`$. Integration of the central additive character
keeps precisely the isotropic vectors. The zero vector gives the zero source
slice. Indeed, the fixed top rows $`y\operatorname{pr}_W`$ kill the chosen
source line. If the variable rows kill that line too, the stacked matrix
kills a nonzero frame vector and cannot be invertible. Thus the zero slice
vanishes before integrating over the target group.

Group the remaining rational vectors by their line. Rational Witt
transitivity unfolds the sum to the stabilizer of the line of $`X`$, with
the scalar sum still over $`E^\times`$. The slice gives invariance under
the target radical. For the target Levi acting by $`a^{-1}`$ on the line,
the pushforward of radical Haar under conjugation in its coordinates
contributes $`|a|^r`$ on the $`E`$-vector block and $`|a|`$ on the Hermitian
scalar block over the fixed field. In the second block the scalar is the
norm of $`a^{-1}`$. The unitary determinant of the complementary action has
module one. This gives the density $`|a|^{r+1}`$ in the Iwasawa integral.
The normalized unipotent mean, the rational counting measures and the
product Haar determine $`c_{\mathrm{Iw}}`$ through disintegration. The
target-boundedness estimate for the Schwartz data permits the first
kernel/constant-term interchange. The absolute integrability needed for
the line-orbit unfolding follows in §4.
[Constant term and interchange][ct-average] · [Iwasawa density][ct-measure] ·
[Rational orbit and unfolding][ct-unfold] · [Vanishing zero source slice][zero-slice]

For $`k\in K'`$ let $`F_k`$ be the datum after its Weil action, and
$`H_\beta(\xi;h,k)`$ the lower kernel at $`(g,h)`$ of the line term of $`F_k`$
at $`\xi`$. In adapted coordinates the two line terms are as follows.

| Side | Translation in the upper Hom space | Zero terms in order | Rescaling at $`t=au`$ |
| --- | --- | --- | --- |
| $`+`$ | $`\xi k_X k_A^*`$, using the chosen isotropic lines | Source $`A`$, then target $`X`$ | $`\xi t`$ |
| $`-`$ | $`\xi l_X l_A^*`$, using the dual isotropic lines | Target $`X`$, then source $`A`$ | $`\xi\bar t^{-1}`$ |

Here $`k_A^*,l_A^*`$ are the coordinate functionals of the adapted source
frame. The two rows express different partial Fourier coordinates of one
kernel. Under the Levi, the target inverse and source action rescale the
chosen rank-one map by $`au`$, and the dual one by $`\overline{au}^{-1}`$.
To see the rank condition in the scalar, let
$`b=\operatorname{rankTwist}(\nu^{-1},n)`$, let $`\sigma`$ be the norm-one
splitting character (base change $`\upsilon^2`$), and write
$`\omega_m(b)=\widetilde b\,\upsilon^{-m}`$.
The covariance of a source zero term contributes
$`\omega_m(b)(u)^{-1}|u|^{m/2}`$ for partner rank $`m`$;
the target zero term contributes
$`\omega_m(b)(a)^{-1}|a|^{-m/2}`$. When its character comes from the upper
rank, the corresponding $`b`$ is replaced by $`b\sigma`$.
Thus, with $`n'=n+2`$, $`r'=r+2`$, the two products before multiplying
by the Iwasawa density are

```math
\begin{array}{c|l}
+&\omega_{r'}(b\sigma)(u)^{-1}|u|^{r'/2}
                   \,\omega_n(b)(a)^{-1}|a|^{-n/2}\\
-&\omega_{n'}(b\sigma)(a)^{-1}|a|^{-n'/2}
                   \,\omega_r(b)(u)^{-1}|u|^{r/2}.
\end{array}
```

Evenness gives $`\omega_n(b)=\widetilde\nu^{-1}`$;
$`\omega_{m+2}(b\sigma)=\omega_m(b)`$.
The residual factor relative to the expression in $`t`$ alone is
$`\upsilon(u)^{r-n}|u|^{(n-r)/2}`$ on each side. It is one if $`u=1`$
or $`r=n`$. The surviving scalar before the density is
$`\widetilde\nu(t)|u|^{r+1}|t|^{-n/2-\mathbf1_{\beta=-}}`$.
Multiplying by $`|a|^{r+1}`$ gives
$`\widetilde\nu(t)|t|^{e+1}`$ on $`+`$ and
$`\widetilde\nu(t)|t|^e`$ on $`-`$. The equal-rank application genuinely
needs freedom in $`u`$. Setting $`r=n`$ forces $`e=n/2\ge0`$, so the
negative branch in this application has $`u=1`$.
[Line terms and Levi covariance][terms] · [Even-rank character][twist] ·
[Levi factors in the unfolded integral][levi]

## 3. The finite line datum and its Gauss factor

Write $`b_0=\xi/\alpha_0`$ for the normalized line coordinate. Use the
integral adapted frames at $`S`$, with frame matrix and inverse integral.
In the determinant, the rows of $`y`$ contribute through the complementary
matrix, the line contributes $`b_{0,w}`$, and the Fourier-integrated corner
contributes the variable $`z_w`$. Block triangularity gives the product of
these two scalars with the lower stacked determinant, times a fixed frame
determinant that is an integral unit. The frame determinant contributes a
unit phase. The other integrated coordinates are indicators of the
integral lattice with zero frequency and give mass one. The remaining
additive integral at $`w\in S`$ is

```math
\int_{\mathcal O_w^\times}\chi_w(z)^{-1}
           \psi_w(\bar b_{0,w}z)\,dz.
```

The notation $`\bar b_{0,w}`$ means the $`w`$-component after conjugating the
adele. The additive character $`\psi_w`$ is in the scaled coordinates.
Its conductor and the unit-volume normalization determine the result:

| Frequency $`s`$ | Integral of $`\chi_w(z)^{-1}\psi_w(sz)`$ |
| --- | --- |
| $`s\in\mathcal O_w`$ | Zero, by the sum of the nontrivial residue character. |
| $`v_w(s)=-1`$ | $`\gamma_w\chi_w(\varpi_w s)`$, with $`\gamma_w=q_w^{-1}\sum_{\zeta\in k_w^\times}\chi_w(\zeta)^{-1}\psi_w(\varpi_w^{-1}\zeta)`$. |
| $`v_w(s)<-1`$ | Zero, by translating some $`z`$ by an element of $`\varpi_w\mathcal O_w`$ on which $`\psi_w(s\,\cdot)`$ is nontrivial. |

At valuation $`-1`$ each residue class has mass $`1/q_w`$.
In the square of the unnormalized sum write the two nonzero residues as
$`(cb,b)`$. Summing the additive character in $`b`$ gives $`q_w-1`$ for
$`c=1`$ and $`-1`$ otherwise. The nontrivial character sums to zero, so the
squared modulus is $`q_w`$. Therefore $`|\gamma_w|^2=1/q_w`$.
These identities apply to each split place, and the product, including the
frame phase, has $`|\Gamma|=Q^{-1/2}`$.

Consequently $`H_\beta(\xi;h,k)`$ factors as the lower kernel on the real
line term of $`kv`$ at $`b_{0,\infty}`$, times
$`\ell_\beta\Gamma F_\varpi(b_{0,f})`$.
The nonzero $`\ell_\beta`$ is the fixed vacuum factor of the adapted slice.
Here $`F_\varpi`$ is supported on finite adeles integral off $`S\cup\bar S`$
and with $`b_{0,w}`$ and $`\varpi_w\bar b_{0,w}`$ units at $`S`$.
On this support,

```math
F_\varpi(b_{0,f})=\prod_{w\in S}
              \chi_w(b_{0,w})^{-1}\chi_w(\varpi_w\bar b_{0,w}).
```

The same factor occurs on both sides because the adapted integral
frame computation gives the same primitive determinant and last-coordinate
Fourier integral in the two frames. Since $`S\ne\varnothing`$, this factor
vanishes at zero. This proves $`H_+(0)=H_-(0)=0`$; the vanishing here is
separate from the zero vector discarded in the orbit unfolding.

Let $`d`$ be the finite idele equal to one off $`\bar S`$ with
$`\bar d_w=\varpi_w`$ at $`S`$. Multiplication by $`d`$ leaves the condition
off $`S\cup\bar S`$ and the $`S`$-units unchanged, and translates the
conjugate valuation $`-1`$ to zero. Thus $`F_\varpi(b)=F_1(bd)`$.
With $`D_0=d^{-1}\alpha_0`$ one has $`|D_0|=Q|\alpha_0|`$.
This is the source of the growing power of $`Q`$; the Gauss factor is the
source of the power $`-1/2`$.
[Local Gauss integral][gauss] · [Adapted determinant and line factor][line-gauss] ·
[Finite compact action and factorization][line-factor] · [Translation to units][finite-factor]

## 4. Poisson, Euler factors and continuity

Apply additive Poisson on the rational line for the two partial Fourier
coordinates, with the pairing and self-dual measure in §1. Inserting
the Levi factors from §2 and cancelling $`\widetilde\nu(t)|t|^e`$
gives the normalized identity

```math
|t|\sum_{\xi\in E^\times} H_+(\xi t;h,k)
 =\sum_{\xi\in E^\times}H_-(\xi\bar t^{-1};h,k).
```

The factor $`|t|`$ is necessary. Both zero terms vanish by §3, which
permits the sums over $`E^\times`$. With $`t=au`$, define $`\mathcal Z(s)`$
as $`c_{\mathrm{Iw}}`$ times the integral over
$`(E^\times\backslash\mathbb A_E^\times)\times[U(V)]\times K'`$ of
$`\widetilde\nu(t)|t|^s\sum_\xi H_+(\xi t;h,k)`$, with the induced
quotient measures. The character and module are trivial on principal ideles.

| Argument of $`\mathcal Z`$ | Variable of the summand before shifting | Why the exponent is $`x`$ |
| --- | --- | --- |
| $`x`$ | $`\xi t`$ | The starting weight is $`\vert t\vert ^x`$. |
| $`1-x`$ | $`\xi\bar t^{-1}`$ | Poisson contributes $`\vert t\vert ^{-1}`$ on replacing the positive sum, leaving $`\vert t\vert ^{-x}=\vert \bar t^{-1}\vert ^x`$. |

The map $`t\mapsto\bar t^{-1}`$ preserves $`\widetilde\nu`$ and maps
principal ideles onto principal ideles. It transports multiplicative Haar
to multiplicative Haar. With the same Haar on a group and its image under
this involution the scaling constant is one, since a positive scaling
whose square is one equals one. Splitting into the real and finite parts
allows the fixed $`\rho_\beta`$ of §1. Translation by $`u`$ or $`D_0`$
in the multiplicative integral adds no measure factor. Open the rational
scalar sum using the quotient disintegration and replace the resulting
idele by $`bD_0`$. The character factor at $`D_0`$ has modulus one.
The real factor of the integrand is the kernel on the corresponding
cone integrand. The finite factor is

```math
F_1(b_f)\,\widetilde\nu_f(b_f)\,|b_f|^x .
```

On the product of local units the two characters cancel. At $`S\cup\bar S`$
only the unit cosets contribute. At any other place the integral is a
sum over the nonnegative valuations. With local units of mass one,
this gives $`\sum_{m\ge0}(\widetilde\nu_w(\pi_w)q_w^{-x})^m`$.
Thus for $`x>1`$ the finite integral is $`v_\beta L^S(x,\nu)`$, where
the omitted factors are those of the selected split pairs. Absolute
convergence follows from the Euler majorant there and the integrable
cone kernel on the real side.

For clarity, at infinity both cone integrands integrate

```math
\left(\prod_\tau (a_\tau/|a_\tau|)^{2\mu_\tau}\right)
 |a|^x\,\mathrm{lt}_{\beta,a}^{\infty}(kv)
```

against the same multiplicative and compact Haar. Here the $`|\,\cdot\,|`$
in the phase is ordinary complex modulus and the idele $`|a|`$ is the
product of the squares. The $`K'`$ action has target weight
$`(n+2)/2-\mu_\tau`$. The two slice orders in §2 give
$`\operatorname{cone}_x`$ and $`\operatorname{cone}_x^*`$, respectively.
For $`x>0`$ the real Fock estimates for both partial Fourier slices bound
every output Fock moment by an integrable product in the log radii.
Near zero the powers $`r_\tau^{2x}`$ dominate the logarithms and at
infinity arbitrarily high input moments give rapid decay.
On compact $`K'`$ the moment bounds are uniform. The corresponding
continuity and target-boundedness estimates justify moving the cone
integral through the lower theta kernel and quotient integral.

The two absolutely convergent sides give endpoint integrability at
$`R`$ and $`1-R`$ for every $`R>1`$. In the original integral write the
integrand as $`A_0|t|^s`$. For $`s`$ in a compact subinterval of
$`(1-R,R)`$, $`|A_0|(|t|^{1-R}+|t|^R)`$ is an integrable majorant.
With room on either side it also bounds the power-series argument for
the Mellin transform, yielding real analyticity at every real $`s`$.
This proves absolute convergence at $`e+1`$, as required in §2.
The cone side is continuous for $`x`$ on compact subintervals of
$`[1,\infty)`$ by its uniform moment bound, and $`L^S`$ is continuous
at 1 for these characters. Taking $`x\downarrow1`$ proves the endpoint.

Finally, the factors in §3 and the disintegrations give

```math
\varepsilon_\beta
= c_{\mathrm{Iw}}\ell_\beta v_\beta\,(\sqrt Q\,\Gamma)\,\widetilde\nu(D_0).
```

In particular $`|\varepsilon_\beta|=|c_{\mathrm{Iw}}|\,|\ell_\beta|v_\beta`$.
The remaining positive factor is $`P(x)`$. No independent character-dependent
volume is inserted into the square of the conductor factor.
[Line Poisson and multiplicative weights][poisson] · [Finite Euler integral and product Haar][finite-integral] ·
[Cone estimates][cones] · [Deduction with both signs, convergence and endpoint][mellin] ·
[Normalization of the coefficient][formula]

## 5. The signed descent and its first consumer

Put $`L^\sharp(x)=Q^{x-1/2}|L^S(x,\nu)|`$ for $`x\ge1`$.
It is positive there by the split tame Hecke nonvanishing stated in B.32(a).
The coefficient $`\varsigma`$ of the lower theta integral in the constant
term then has $`|\varsigma|=C_\beta L^\sharp(x)`$, with
$`C_\beta=|\varepsilon_\beta||\alpha_0|^x>0`$ fixed before the character
for the chosen pair and exponent.

| Lower $`e`$ | Signed argument $`e+1`$ | Positive argument $`x`$ | Lower vector | Squared multiplier divided by $`C_\beta^2`$ |
| --- | --- | --- | --- | --- |
| $`e\ge0`$ | $`x`$ | $`e+1`$ | $`\operatorname{cone}_x v`$ | $`Q^{2e+1}\vert L^S(e+1,\nu)\vert ^2`$ |
| $`e<0`$ | $`1-x`$ | $`-e`$ | $`\operatorname{cone}_x^*v`$ | $`Q^{-2e-1}\vert L^S(-e,\nu)\vert ^2`$ |

The legal boundary cases $`e=0,-1`$ both use $`x=1`$. For $`z\ge0`$ let
$`L_*(z)=Q^{z^2}\prod_{j=1}^z |L^S(j,\nu)|^2`$ with $`L_*(0)=1`$.
Extend by $`L_*(-z)=1/L_*(z)`$. In the first row the ratio
$`L_*(e+1)/L_*(e)`$ has $`Q`$-exponent $`(e+1)^2-e^2`$.
In the second row put $`e=-z-1`$. The ratio becomes
$`L_*(z+1)/L_*(z)`$, with $`Q`$-exponent $`2z+1`$.
Hence $`|\varsigma|^2 L_*(e)=C_\beta^2 L_*(e+1)`$ on both rows.
For $`e=-2,Q=5`$ in the scalar control with positive $`L`$-magnitudes one,
the signed argument is $`-1`$ and the dual exponent is 2. The required
calculation is $`125\cdot 1/625=1/5`$. Substituting the signed $`-1`$
in the conductor power would yield $`5^{-3}/625=1/78125`$.
Flipping the sign and using $`+1`$ in that power would yield $`5/625=1/125`$.
See the [arithmetic controls](../calculations/reading/check_normalized_line_constant_term.py).

The first consumer in the audit is row 11, Liu 31.11(b). For the equal-rank,
empty-fixed-row datum, the $`+`$ formula makes the constant term
independent of $`u`$ at every Levi point. Equivariance gives supported
finite invariance at $`S`$ and integral level off $`S`$. The source
constancy criterion uses these invariances together with its
radical-invariance deduction from strong approximation at a split place.
It then identifies the value on the Levi with its constant term. The
formula supplies the independence hypothesis of that criterion.
The next application is Liu 31.18(b). On the small side over $`U`$, the
same source-line average keeps isotropic rational vectors. At each
nonzero isotropic vector $`x_0`$, rational Witt supplies its line frame.
The residual zero-term functional is invariant under the corresponding
translations along $`h^{-1}x_0`$. In the transposed datum read at
$`\bar S`$, these are multipliers by additive characters of a matrix
coordinate paired with this nonzero direction. On the full-rank support
that coordinate cannot vanish in every test direction. Averaging these
multipliers therefore kills the contribution. The zero vector gives the
fixed nonzero vacuum factor $`\kappa_{\rm vac}`$ times the lower
small-side period with the zero-term real vector. This uses the same
invariant quotient measure and the target-boundedness for the transposed
standard datum. If the upper exchange had scalar $`c'`$, taking both
constant terms gives $`c=c'\kappa_{\rm vac}/\varsigma`$. The new
normalization is $`D=D'C_\beta^2/|\kappa_{\rm vac}|^2`$.
[Equal-rank constancy][equal] · [Reciprocal recursion][values] ·
[Both scalar branches][branches] · [Small side and exchange descent][small] ·
[Liu, §31.3, Proposition 31.18(b) and Lemma 31.21][liu-descent]

## 6. Vanishing descends by continuation of the whole product

Here the aim is to recover an arbitrary lower period $`I=T(v;y,g)`$
from a single fixed upper vector. Only the ordinary cone needs a section.
At each real place let $`x_B`$ span the chosen isotropic line and set
$`p(k,a)=k_\infty^{-1}x_Ba`$. Fix a smooth nonnegative bump $`b_1`$
supported near $`x_B`$, positive there, and a smooth local Witt section
carrying $`x_B`$ to nearby isotropic points. The bump can be chosen with
each squared length bounded above and away from zero. Because $`k_\infty`$
preserves the chosen Euclidean norms in each sign block, the pullback
of the bump to $`(k,a)`$ restricts each $`|a_\tau|`$ to a compact annulus.
It is positive on an open neighborhood of $`(1,1)`$.

Choose a real target zero-term preimage of $`v`$, using the normalized
Schwartz extension for the added target plane. Prescribe the upper mixed
slices as that preimage acted on by the local Witt section and multiplied
by $`b_1`$, with the specified lower target weight. The mixed-slice
extension gives a Schwartz $`v'`$. On the support of the bump the compact
action composed with the section scales the reference line by $`a`$.
Zero-term covariance contributes the inverse angular character and
$`|a|^{n/2}`$. The inverse phase cancels the phase in the cone integrand.
The result at $`(k,a)`$ is a real translate of $`v`$ by $`U(V)`$ times
$`b_1(p(k,a))|a|^{n/2}|a|^x`$. On integration the translate has
the same lower period by right invariance of the quotient measure.
The result for $`x>0`$ is $`T(\operatorname{cone}_x v';y,g)=B(x)I`$,
where $`B`$ is the integral of the displayed positive weight. The annuli
bound $`\log|a|`$ on the support, and there is positive Haar measure where
the bump is positive. Thus $`B`$ is positive and real analytic for every
real $`x`$. The construction fixes $`v'`$ from $`v`$ and the real weight
before selecting $`S,\nu`$ of that weight.
[Liu, Lemma 31.19][liu-cone] · [Real section and phase cancellation][cone-section] ·
[Lower period and analytic multiplier][cone-image]

For $`k\in\mathbb Z_{\ge0}`$ with $`k\le\mu_\tau`$ everywhere,
the specific continuation in B.32(e) is obtained from the $`(H,H)`$
test vector over rank zero. In each place its diagonal monomial of
degree $`\mu_\tau`$ gives the same positive radial weight on both cones,
$`e^{-|a_\tau|^2}|a_\tau|^{2\mu_\tau}`$. Its Mellin integral $`G(s)`$
is a positive constant times $`\prod_\tau\Gamma(s+\mu_\tau)`$ for
$`s>-k`$, by substituting $`|a_\tau|^2`$ in the radial integral. The
rank-zero vacuum period is the positive Haar mass of the trivial
quotient. Divide this test $`\mathcal Z`$ by the nonzero analytic
positive-side factors, including the fixed phase and $`G(s)`$, to obtain
$`\Lambda(s)`$ continuing $`L^S`$ on $`s>-k`$.
Comparison with the dual evaluation gives

```math
Q^{1-z-1/2}|\Lambda(1-z)|
   = C(z)Q^{z-1/2}|L^S(z,\nu)|,\qquad 1\le z<k+1 ,
```

where $`C(z)>0`$ is the ratio of the fixed normalizations times
$`|\alpha_0|^{2z-1}G(z)/G(1-z)`$.
For integer $`j\le0`$ with $`j>-k`$, use $`z=1-j`$ to obtain
$`\Lambda(j)\ne0`$ from the positive-side value. For $`j\ge1`$ use
B.32(a) directly. This only gives the nonvanishing needed at those
integers.

Now take $`u=1`$ and suppose all upper standard-data periods vanish,
at all points and on all Schwartz vectors. Apply the constant term to
the fixed $`v'`$ constructed above and the lifted integral $`y`$.
The function $`\mathcal Z(s)`$ agrees on $`s\ge1`$ with
$`\varepsilon_+ P(s)\Lambda(s)B(s)I`$. Both functions are real analytic
on the connected interval $`s>-k`$. Their agreement therefore extends
to every point of that interval. The assumption $`e\ge-k`$ places
$`s=e+1`$ strictly inside it, including when $`e=-k`$.
The constant term is zero there. Since
$`\varepsilon_+,P(e+1),\Lambda(e+1),B(e+1)`$ are nonzero, $`I=0`$.
Continuation applied to the product avoids needing to evaluate a bare
cone integral at a nonpositive exponent. Unlike the calculation in §5,
this proof really uses the continued $`L`$-value at the signed argument.
[Liu, B.32(e) and Proposition 31.18(d)][liu-b] ·
[Rank-zero test and continuation][functional] · [Descent at the strict endpoint][vanish]

## 7. Author readback

| Claim checked | Evidence and boundary |
| --- | --- |
| Both line branches | The signed argument is $`e+1`$. The lower estimate or exchange uses the positive argument $`e+1`$ or $`-e`$, respectively. |
| Measures and fixed data | The two normalized zero-term covariance laws and adapted slice are the input. The square of the Gauss modulus is $`Q^{-1}`$; the shifted idele has modulus $`Q\vert \alpha_0\vert `$. The constants are read at their own measures. |
| Equal ranks and vanishing | Equal ranks are used to allow all $`u`$ in the constancy deduction. The arbitrary-vector vanishing proof takes $`u=1`$ and requires $`e+1>-k`$. |
| Assembly scope | The next analytic dependencies are the top-period and Fourier tests and their use in the two-integral nonzero comparison. The finite bridge in Step 27 retains its earlier scope. Milestone 18 remains Missing. |

[liu-b]: https://hexagonmath.org/pdf/2611.01236v1#page=474
[liu-descent]: https://hexagonmath.org/pdf/2611.01236v1#page=276
[liu-cone]: https://hexagonmath.org/pdf/2611.01236v1#page=275
[weil]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/WeilData.lean#L67-L105
[formula]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L745-L815
[ct-average]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L65-L207
[ct-measure]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L298-L362
[ct-unfold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/ConstantTerm.lean#L646-L716
[zero-slice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L129-L159
[terms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineTerms.lean#L84-L180
[twist]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L130-L138
[levi]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L225-L271
[gauss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/TameGaussSum.lean#L147-L220
[line-gauss]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LineGaussSums.lean#L444-L509
[line-factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L386-L425
[finite-factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FiniteTateIntegral.lean#L129-L185
[poisson]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L274-L358
[finite-integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FiniteTateIntegral.lean#L201-L361
[cones]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/RealConeIntegral.lean#L53-L253
[mellin]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L522-L727
[equal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L382-L420
[values]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FiniteTateIntegral.lean#L95-L126
[branches]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L817-L895
[small]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RemovingPlanes.lean#L361-L461
[cone-section]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ConeImage.lean#L225-L385
[cone-image]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ConeImage.lean#L386-L443
[functional]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L288-L444
[vanish]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/VanishingDescends.lean#L83-L144
