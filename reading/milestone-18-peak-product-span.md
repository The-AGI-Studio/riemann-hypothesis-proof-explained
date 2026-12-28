# Peaks away from the cusp and the span of products

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix admissible data $`D`$ and a lift $`1\le j\le m`$. A good form $`y`$ on $`W_j`$
is a cusp form of the prescribed real type and chosen principal level in the
image of the finite idempotent $`e_0`$. The assertion is that $`y=0`$ if every
period of $`y\mathcal F_i`$ against the complementary theta kernel vanishes.
The proof locates peaks of two functions, approximates a single real model at
each peak, and uses those periods to bound the nonzero value of the model at
the identity. This is an author derivation of audit rows 23–26 from the named
inputs in the [source map](milestone-18-peak-product-span-map.md).

## The two levels and the two cusp bounds

Write $`\|h\|=\max_{\tau\in\Phi}\|h_\tau\|_{\mathrm{op}}`$ on a real product
group. In particular $`\|h\|\ge1`$, since a sign-unitary matrix has determinant
of modulus one. Let $`r=\operatorname{rank}W_j,\ t=5r,\ f=|\Phi|`$, and
$`n_*=2ft^3`$. The first minimum $`\lambda(V,g)`$ is capped at $`1`$. A peak
of a nonzero bounded $`F`$ means $`\sup|F|/2<|F(g)|`$. Such a point exists
by the definition of a supremum, including when the supremum is never
attained. Rapid decrease supplies boundedness for the two functions below.

Here is the quantitative peak argument. Let $`F`$ be rationally invariant,
of right principal level $`(p)`$, and holomorphic in its real variable,
in a positive-first order. Its real weight entries have modulus at most
$`A\ge2`$, with every negative-sign entry exceeding every positive-sign
entry by at least one. Assume $`\bar p=-p`$ and
$`0<\operatorname{Im}\Phi_\tau(p)\le A'`$ at every place, with $`A'\ge1`$.
Suppose a peak $`g`$ has a nonzero lattice vector shorter than
$`(AA')^{-1/2}`$. The short-vector integrality bound makes this vector
isotropic. In its coordinates $`Y`$ at $`g`$, the signed form is $`J_s`$
and $`Y^*J_sY=0`$. Put $`T=1-pYY^*J_s`$. The rank-one part squares to zero,
and $`\bar p=-p`$ gives $`T^*J_sT=J_s`$. The lattice calculation gives
$`gTg^{-1}`$ rational in the acting group and $`T_f`$ in principal level
$`(p)`$. Left rational invariance and removal of the right factor $`T_f`$
give $`F(g(T_\infty h,1))=F(g(h,1))`$.

For $`\eta_\tau=\operatorname{Im}\Phi_\tau(p)\|Y_\tau\|^2`$ one has
$`\eta_\tau>0`$ and $`A\sum_\tau\eta_\tau\le1`$. Use the one-parameter
transvection $`1-\Phi_\tau(p)(z-i)Y_\tau Y_\tau^*J_s`$, so $`z=i`$
evaluates $`F(g)`$, and $`z\mapsto z+1`$ multiplies on the left by
$`T_\infty`$. The unitary–triangular factorization and weight bound give
the holomorphic extension along this curve the estimate

```math
|f(z)|\le \sup|F|\prod_\tau
 \frac{\exp(2A\eta_\tau)}{\sqrt{1+\operatorname{Im}(z)\eta_\tau}}
 \le e^2\sup|F|.
```

It is periodic with period one and tends to zero at imaginary infinity.
In the coordinate $`q=\exp(2\pi i z)`$ it is a bounded holomorphic function
on the punctured disk with a removable zero at $`q=0`$. Schwarz at
$`q=e^{-2\pi}`$ gives $`|F(g)|\le e^{2-2\pi}\sup|F|<\sup|F|/2`$.
Thus $`\lambda(V,g)\ge(AA')^{-1/2}`$. The argument uses the explicit
transvection bound in the pinned proof. Liu's B.26(c) gives a general
cusp criterion with a different threshold and a small-translation
hypothesis. Its citation in §§34.12–34.13 does not by itself give these
two numerical bounds.

Choose $`\sqrt{-d}`$ with positive imaginary part in the chosen CM
embeddings, and let $`\varpi`$ be Liu's level generator $`\pi_M`$.
Here $`\varpi\bar\varpi=M,\ M\le b^{22}`$, and $`d\le b`$.

| Function | Real weight for the cusp estimate | Generator $`p`$ of the level used | Bounds for $`A,A'`$ | Peak minimum |
| --- | --- | --- | --- | --- |
| The carrier $`\varphi`$ on $`S`$ of signature $`(2m,m)`$ | $`(0;3m)`$, with modulus at most $`5b`$ and gap at least one | $`\sqrt{-d}`$, using its all-level invariance | $`5b,\sqrt b`$ | $`(5b\sqrt b)^{-1/2}`$ |
| $`Y_0=\bar y`$ on $`W_j`$ | $`u`$, the highest weight of the lowest $`K`$-type for the negated doubled parameter | $`M\sqrt{-d}`$, divisible by $`\varpi`$ with quotient $`\bar\varpi\sqrt{-d}`$ | $`5b,b^{23}`$ | $`(5b\,b^{23})^{-1/2}`$ |

For the second row $`M\sqrt d\le b^{22+1/2}\le b^{23}`$. Conjugation
preserves the level and boundedness. Its holomorphicity follows by writing
$`y`$ as a normalized descent: the trivial single lift $`L`$ is injective,
so $`L^*L`$ is onto on the finite-dimensional principal space. The
conjugate of that descent is a finite sum of theta kernels of the
indicated holomorphic weight. The highest polynomial is joint harmonic,
and equivariance propagates its weight condition to the polynomials in
the sum.

For clarity, let $`R_1=r+9m+1,\ R_2=t-9m-1`$ be the first and second
definite factor ranks. Let $`N_+(a)`$ and $`N_-(a)`$ count the columns of
$`\mu^+`$ and $`\mu^-`$ with height strictly above the numbering of the
index $`a`$ and strictly below $`R_1`$ or $`R_2`$, respectively. Write
$`\sigma=\kappa_j-\mathrm{firstFactorCharExp}`$ at the place in question,
and $`\omega=j-m/2`$. On each sign the weights read as follows.

| Sign of $`a`$ | Complementary kernel weight $`u^\circ(a)`$ | First-factor weight $`(u-u^\circ)(a)`$ |
| --- | --- | --- |
| $`+1`$ | $`\omega`$ | $`\sigma-N_+(a)`$ |
| $`-1`$ | $`\omega+R_2+N_-(a)`$ | $`\sigma+R_1`$ |

Adding gives $`u`$. The order $`-1-\operatorname{number}(a)`$ on positives
and $`\operatorname{number}(a)`$ on negatives makes the relevant weights
weakly decreasing within each sign. The negative sum contains the column
count at height $`m-j`$, which is at least $`300n_*`$ when a negative
index occurs. Thus the gap for $`u^\circ`$ is at least $`300n_*`$, and
adding the first-factor row increases it by $`R_1+N_+(a)`$. The absolute
bound on $`u`$ follows from $`|-\mathrm{paramW}|\le4b`$ and a lowest-type
correction bounded by the rank, with $`2r\le b`$. The $`\mathcal F_i`$
are holomorphic of weight $`u-u^\circ`$.

Fix a carrier peak $`g_1`$. Pad $`W_j`$ by $`j`$ negative and $`3m-j`$
positive definite coordinates, all at the identity, to give $`\widetilde W_j`$. Each nonzero padding vector has length at least one, so extension
preserves the capped first minimum. Both $`S`$ and $`\widetilde W_j`$
have rank at most $`t`$. The product of the two lower bounds in the first
table is $`b^{-51/4}/5`$. Dividing by $`b^{-13}`$ gives $`b^{1/4}/5`$.
This is exactly $`1`$ at $`b=625`$, so the required product bound holds
throughout the admitted range.

## One sparse theta approximation for both real variables

The modulus is $`\mathfrak m=(\varpi^2)`$. Fix the two adelic base points
$`g_1,\tilde g=(g,1)`$ first, and a homogeneous polynomial $`Q`$ of degree
$`e\le b^{3/2}`$. Denote its Fock vector by $`v`$, its unitary matrix
coefficient by $`c_Q(h',h)`$, and its kernel with residue datum $`\Psi`$
by $`K_{\Psi,Q}`$. Here $`h'`$ varies on the carrier real group and $`h`$
on the padded real group.

For trace characters $`\psi_\Lambda`$ of the residue matrices, take the
normalized finite mean

```math
\Psi=\frac{1}{\#\{\Lambda\}}
       \sum_\Lambda\overline{K_{\psi_\Lambda,Q}(g_1,\tilde g)}\,
                      \psi_\Lambda .
```

This datum uses only the base points and $`Q`$. Linearity in the datum
makes the shifted kernel a mean of products of theta sums. Unfolding it
by their rational displacement $`a`$, trace-character orthogonality
kills all terms except those with finite coordinate reducing to zero
modulo $`\mathfrak m`$. The zero displacement contributes precisely
$`c_Q(h',h)`$, with the Fock mass $`c_Q(1,1)=\langle v,v\rangle`$. Every
remaining finite phase has modulus one.

For a surviving displacement, set $`c=q_1/\varpi^2`$.
If $`z=\varpi^2 z_0`$ is the finite coordinate, then
$`c\alpha z=q_1\alpha z_0`$ is integral by the Weil-data bound.
So $`ca`$ belongs to the moved homomorphism lattice. In each embedding
$`|\Phi_\tau(c)|=q_1/M`$. With $`C_E=6N(ft)^2t^2`$, where $`N`$ is the
cyclotomic conductor in the different, the short-basis inequality gives
$`\lambda(\operatorname{Hom})\ge b^{-13}/C_E`$. Indeed a nonzero map
takes at least one short basis vector to a nonzero target lattice vector,
and the matrix norm bound on that image gives the two rank factors in
the denominator. The admissible size inequality with
$`\operatorname{Im}\Phi_\tau(\mathfrak j)=1/\sqrt d`$ gives

```math
b^6(q_1/M)\ \le\
 \sqrt{2\pi\operatorname{Im}\Phi_\tau(\mathfrak j)}\,b^{-13}/C_E.
```

Thus the surviving nonzero displacements in real Fock coordinates have
norm at least $`b^6`$, and distinct ones are at least $`b^6`$ apart.
The same statement for differences is what permits sparse counting.

The decay and counting inputs can be read in the following form. For
$`q=2n_*`$, the number $`d_0`$ of complex coordinates satisfies
$`d_0\le ft^2<q`$. A displaced matrix coefficient at $`a`$ is bounded by
$`\|\Sigma\|^{d_0+2q}(4(e+d_0+q))^q\|a\|^{-2q}\|v\|^2`$, with
$`\|\Sigma\|\le\|h'\|\|h\|`$. The estimate comes from splitting the
polynomial Gaussian so that one of the two arguments supplies a
Gaussian tail. In the integral,
$`\|a\|^2\le2\|\Sigma\|^2(\|x\|^2+\|\Sigma x+a\|^2)`$; dilation by
$`\sqrt{1+q/(e+d_0)}`$ costs at most $`\exp(q)`$ in the norm estimate. The Gaussian maximum and
the two equal squared norms yield the displayed $`4(e+d_0+q)`$.
The separated-lattice sum is at most $`(5/b^6)^{2q}`$, from packing
disjoint balls and summing the inverse-length powers above the real
dimension $`2d_0`$. Multiplying, and using $`100=4\cdot5^2`$, bounds the
nonzero-displacement sum by

```math
(\|h'\|\|h\|)^{3q}
 \left(\frac{100(e+2q)}{b^{12}}\right)^q |c_Q(1,1)|.
```

The admitted size inequality makes the parenthesis at most $`b^{-10}`$.
This gives exactly $`b^{-20n_*}(\|h'\|\|h\|)^{6n_*}|c_Q(1,1)|`$.
The same $`\Psi`$ works for every pair of real shifts. In a finite toy
sum on residues modulo $`3`$, the mean of the three characters is one
at residue $`0`$ and zero at residues $`1`$ and $`2`$. Removing the
denominator would multiply the zero term by $`3`$ before any estimate.

## The carrier integral and the finite span

Use $`Q=P`$, the padded product of minors. Each selected row has the
sign of its column, and the chosen row sets and column sets of the
individual minors are injective. The product is nonzero in the
polynomial ring. At a place with $`L`$ positive columns counted by
$`\mathrm{DetIndex}`$, its degree contribution is $`2m`$ times the
number of original positive columns plus $`m(L+R_1+m)`$ from the
negative minor. The bound $`2(L+R_1+m)\le5b`$, summed with the
admissible bound on $`fm`$, gives total degree at most $`b^{3/2}`$.
The padding extension $`\iota h`$ has the same operator norm as $`h`$,
since its extra block has norm $`1`$. Unitarity gives
$`|c_P(h',\iota h)|\le c_P(1,1)=\|v_P\|^2>0`$.

Write $`\Delta'`$ for the reduced half-gap, and $`m_a`$ for the normalized
product of minor quotients of weight $`a`$, with $`m_a(1)=1`$. The
following weights act on the carrier. Each entry in a sign block is
the same at a given place.

| Function | Positive entry | Negative entry |
| --- | --- | --- |
| $`\varphi`$ | $`0`$ | $`3m`$ |
| $`m_{u_1}`$ | $`-\Delta'`$ | $`6m+1`$ |
| $`m_{u_2}`$ | $`\Delta'`$ | $`L+r+2m`$ |
| $`m_{u_3}`$ | $`0`$ | $`L+r+11m+1`$ |

All columns of one sign occur in its corresponding minor. Acting on
those columns at the first real group multiplies the minor by the
determinant of that sign block. With the character on the padded
group of weight $`m-L`$, the resulting coefficient is
$`c_P(h',1)=c_P(1,1)m_{u_2}(h')\overline{m_{u_3}(h')}`$.
The table gives $`u_3=\mathrm{wt}(\varphi)+u_1+u_2`$ entry by entry.
Both $`u_1,u_3`$ have gap $`300n_*`$ and $`|u_3|\le5b`$.

Use the fixed real Haar on the carrier, and define the bounded function
on the real group of $`W_j`$ by

```math
F_0(h)=\int \varphi(g_1h')\,c_P(h',\iota h)\,m_{u_1}(h')\,dh',
 \qquad J=\int |m_{u_3}(h')|^2\,dh'>0 .
```

Here and below $`gh`$ means multiplication by $`(h,1)`$ adelically.
The weighted estimate proved below gives absolute convergence and a
uniform bound in $`h`$. At $`h=1`$, $`\varphi(g_1\cdot)m_{u_1}m_{u_2}`$
is holomorphic of weight $`u_3`$. The reproducing identity against
$`\overline{m_{u_3}}`$ therefore gives
$`F_0(1)=c_P(1,1)\varphi(g_1)J\ne0`$.

To see why substituting $`K_{\Psi,P}`$ produces a combination of the
prescribed first factors, let $`W^\flat`$ be the definite space of
rank $`6m+1>2\operatorname{rank}S`$. Use the inclusion indicator
$`\delta_{\rm inc}`$ modulo $`\mathfrak m`$. At each class of $`W^\flat`$
the rows of its invertible short-basis matrix span its ambient space.
In the positive columns, the real action substitutes the transpose of
the definite matrix. Express its rows in the short basis and expand
each determinant by multilinearity. Each term chooses one short-basis
row for each slot. Repeated rows vanish and the surviving products are
exactly among the paired determinant polynomials indexed by choices
$`R`$ of class and rows. For instance the determinant of
$`(a_1R_1+a_2R_2,b_1R_1+b_2R_2)`$ is
$`(a_1b_2-a_2b_1)\det(R_1,R_2)`$.

The adelic reproducing formula applies to
$`\varphi(x)K_{\Psi,P}(x,\tilde g)`$, rapidly decreasing at level
$`\varpi^2`$. Its finite coefficients $`a_R`$ are chosen at $`g_1`$
for the reproducing functional on the whole rapid space.
The formula writes the real carrier integral as the sum of quotient
periods against the flat kernels $`K_R^\flat`$, with coefficients
$`a_R`$. The kernel product on
$`\widetilde W_j\oplus W^\flat`$ has datum
$`\Psi(z_{\rm top})\delta_{\rm inc}(z_{\rm bottom})`$ and the product
of polynomials in separate rows. Expand this datum in the full trace
character basis, with coefficients $`f_\Lambda`$. This gives the
first factors $`\mathcal F_{\Lambda,R}`$ and the combination
$`\sum_{\Lambda,R}a_Rf_\Lambda\mathcal F_{\Lambda,R}`$.
Both expansions use finite sums with integrable terms. For one
$`\Psi`$ the coefficients work on every real shift of $`g`$.

For either group, for rank at most $`t`$ and two dominant weights
$`a,a'`$ of gap $`300n_*`$, with $`|a|\le5b`$, let
$`I_a=\int|m_a|^2`$ on its fixed real product Haar. Schur orthogonality
gives $`I_a=(\prod_\tau\deg_\tau)^{-1}>0`$ for the positive formal
degrees in that Haar. The local coefficient majorant uses
$`\deg_\tau(2/\|h_\tau\|)^{10n^3}`$ at rank $`n`$, with the extra
$`6n_*`$ powers absorbed at a maximum-norm place. The local tail is
integrable with integral at most $`2^{13t^3}b^{14t^2}`$. Multiplying
these integrals and the extra $`2^{6n_*}`$ gives

```math
(2^{25})^{ft^3}\, b^{14ft^2}\le b^{2ft^3}=b^{n_*}
 \quad(b\ge2^{25},\ t\ge14).
```

Consequently $`\int |m_{a'}(h)|\|h\|^{6n_*}dh\le b^{n_*}I_a`$.
With $`a=u_3,a'=u_1`$ this is the asserted $`J`$ estimate. Multiplying
the pointwise approximation by $`|\varphi(g_1h')m_{u_1}(h')|`$,
using $`|\varphi(g_1h')|\le2|\varphi(g_1)|`$, and integrating gives

```math
\left|\sum_i c_i\mathcal F_i(gh)-F_0(h)\right|
 \le 2|\varphi(g_1)|\,|c_P(1,1)|\,J\, b^{-20n_*+n_*}\|h\|^{6n_*}
 =2 b^{-19n_*}|F_0(1)|\,\|h\|^{6n_*}.
```

The two real growth factors have separate roles. The carrier factor is
integrated and the $`W_j`$ factor remains in the error estimate.

## From quotient periods to a contradiction at a peak

The hypothesis is
$`\int_{[U(W_j)]} y(x)\mathcal F_i(x)\Theta^\circ_\zeta(x)\,dx=0`$
for every $`i,\zeta`$. Here $`\Theta^\circ_\zeta`$ is the scalar pairing
with the complementary kernel, distinguished from the period map
$`\Theta^\circ`$ below. The tuple $`\zeta`$ assigns a Weyl vector at
each class of $`V^\circ`$ of level $`\varpi^2`$, and the kernel uses
the negative letters of the conjugate vector at that class.
The real reproducing formula for $`(W_j,V^\circ)`$ expresses the
real convolution with $`m_{u^\circ}`$ in terms of these individual
class and polynomial tests. Its stable-rank condition is $`2r<R_2`$,
and $`y\mathcal F_i`$ is rapidly decreasing at level $`\varpi^2`$.
For a basis polynomial $`Q`$ from a Weyl vector $`v`$ at class $`p`$,
choose $`\zeta`$ supported at $`p`$ with value $`\bar v`$. Thus
$`\overline{\zeta(p)}=v`$ in the kernel. Every such test is zero.
By the finite sum formula, for every $`x`$ and every coefficient vector
$`c`$,

```math
\int y(xh)\left(\sum_i c_i\mathcal F_i(xh)\right)m_{u^\circ}(h)\,dh=0 .
```

For example, a functional nonzero on the second class alone can
vanish on every vector supported on the first class. Testing each
class and each Weyl coordinate is essential.

Suppose $`y\ne0`$, put $`Y_0=\bar y`$, and let $`z`$ be a peak of $`Y_0`$.
At each peak $`x`$ the cusp bound gives a function $`K_x`$, a translated
linear combination of the first factors, of weight $`u-u^\circ`$. It
is within $`\delta\|h\|^{6n_*}`$ of $`F_0(h)`$, where
$`\delta=2b^{-19n_*}|F_0(1)|`$. The last integral is its orthogonality
against $`\overline{Y_0(xh)}m_{u^\circ}(h)`$.

Let $`r_\theta`$ be the diagonal rotation with entries
$`\exp(2\pi i\theta o(a))`$ and $`\chi_u(\theta)`$ its weight character.
Every $`z r_\theta`$ is a peak, by the unit-modulus weight law. For each
angle use an orthogonal approximant at that point in the following
pointwise estimate. Fix $`K_{\rm id}=K_z`$ once and put

```math
W(\theta,h)=\overline{Y_0(zr_\theta h)\chi_u(\theta)^{-1}} .
```

The difference between $`K_{\rm id}`$ and an approximant for the
angle has norm at most $`2\delta\|h\|^{6n_*}`$. Since
$`|W|\le2|Y_0(z)|`$, orthogonality and the weighted estimate for
$`a=u,a'=u^\circ`$ give at each angle

```math
\left|\int W(\theta,h)K_{\rm id}(h)m_{u^\circ}(h)\,dh\right|
 \le 4\delta |Y_0(z)| b^{n_*} I_u .
```

Only $`K_{\rm id}`$ occurs in the integral now. The bound
$`|K_{\rm id}(h)|\le(\sup|F_0|+\delta)\|h\|^{6n_*}`$
gives an integrable joint majorant on probability circle measure
times the same real Haar. The circle projects a weight-$`u`$ slice
onto $`m_u(h)Y_0(z)`$ before conjugation. One way to see the projection
is to multiply by the nonvanishing principal-minor denominator,
take the circle constant term of the resulting dominant holomorphic
function, and divide by the denominator using its own weight.
Thus the mean of $`W`$ is $`\overline{m_u(h)Y_0(z)}`$.
The function $`K_{\rm id}m_{u^\circ}`$ has weight $`u`$, so the
same circle identity integrated against $`\overline{m_u}`$ reproduces
its identity value. The averaged integral is
$`\overline{Y_0(z)}I_u K_{\rm id}(1)`$. We divide by the positive
$`|Y_0(z)|I_u`$, then add the approximation error at the identity.
This gives $`|F_0(1)|\le(4b^{n_*}+1)\delta`$.

With $`B=b^{n_*}>10`$, one has $`8B+2<B^2\le B^{19}`$.
For example at $`B=11`$ the first comparison is $`90<121`$.
The last bound on $`|F_0(1)|`$ multiplies it by
$`(8B+2)B^{-19}<1`$. This contradicts $`F_0(1)\ne0`$, so $`y=0`$.

## The nonzero comparison on good forms

Liu 34.9 gives the gluing identity
$`c'_\vartheta G_\vartheta^*\Theta_\vartheta=\Theta^\circ`$, where
$`G_\vartheta`$ is the gluing map. This identity is available before
division. In the formula for pairing $`\Theta^\circ y`$ with a tuple,
choose a tuple supported in the first-factor copy $`i`$, with any
second-factor test $`\zeta`$ in that copy. If $`\Theta^\circ y=0`$, the
pairing is $`c_i^\circ`$ times exactly the quotient period just used.
Each $`c_i^\circ\ne0`$, so every period vanishes. Hence $`\Theta^\circ`$
is injective. The good-form space is nonzero by the positive target
dimension and its equal-multiplicity transfer to $`W_j`$. If any
$`c'_\vartheta=0`$, the undivided gluing identity would make
$`\Theta^\circ`$ the zero map on that space. Therefore every
$`c'_\vartheta\ne0`$.

Let $`d_G=n_{\rm Aut}\,h_k^2>0`$ in the fixed tuple inner product.
With $`U_\vartheta=d_GG_\vartheta G_\vartheta^*`$, adjointness
gives

```math
\langle\Theta_\vartheta y',U_\vartheta\Theta_\vartheta y\rangle
 =d_G |c'_\vartheta|^{-2}\langle\Theta^\circ y',\Theta^\circ y\rangle .
```

The modulus square uses one conjugate factor from the inner product.
The common factor law $`|c'_\vartheta|^2=C/\Gamma_j(\vartheta)`$
and nonvanishing give $`C\ne0`$ at the trivial twist and
$`\rho_\vartheta=\Gamma_j(\vartheta)/\Gamma_j(1) =|c'_1|^2/|c'_\vartheta|^2>0`$. Thus $`U^\circ = d_G |c'_1|^{-2}(\Theta^\circ)^*\Theta^\circ`$ is positive definite
and independent of the twist. This proves the analytic input to
Liu 34.14(a). The compression that uses this result is Liu 36.3(b):
$`\det(\Theta_\vartheta^*\Theta_\vartheta)\det(\mathrm{pr}\,U_\vartheta|_{\operatorname{im}\Theta_\vartheta}) =\rho_\vartheta^{\dim}\det U^\circ\ne0`$, using injectivity of the
lift. Indeed the adjoint of the lift kills the perpendicular complement
of its range, so the product of the Gram operator and the transported
compression is the compared operator on good forms. Liu 35.4 is the local annihilating-row and hyperplane-sum lemma
used later for false-lift orthogonality. It does not supply the
nonzero scalar in this comparison.

The [source map](milestone-18-peak-product-span-map.md) lists the
hypotheses kept as inputs, the level changes, and the checks at which
the comparison can fail. This chapter leaves the gluing construction,
other comparison-operator bounds and integrated milestone to their
separate proofs.
