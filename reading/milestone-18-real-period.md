# The real period from a smooth Witt section

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

A slice of the large real vector can be made to look like a product of two
smaller vectors. One factor gives the small theta functional. The other
gives an equal-rank theta integral. The construction below specifies both
slices and computes the scalar relating the two functionals.

## Spaces and order of choices

Use the CM field $`E/F`$, bases and Weil data of the
[mixed-model chapter](milestone-18-mixed-model-quotient-measures.md).
Write $`b=\operatorname{rk}V'`$, $`n=\operatorname{rk}W_1=2j`$,
$`V=V'\oplus W_1`$, and $`X=H^b\oplus W_1`$. At a complex place $`w`$
above a real place of $`F`$, use $`J_0=\operatorname{diag}(t')`$ on
$`V'`$, $`J_1=\operatorname{diag}(s)`$ on $`W_1`$, and
$`J=J_0\oplus J_1`$ on $`V`$. A frame is a matrix of columns. The
reference frame in $`V`$ is $`x_0=\binom{1_b}{0}`$.

| Input | Where it is used |
| --- | --- |
| The adapted splitting $`D`$ of $`X`$ over $`W_1`$, with two dual isotropic frames of rank $`b`$ | The slices $`S_D^V,S_D^{V'}`$ are read on $`V`$- and $`V'`$-valued frames. The slice $`S_{D^{\rm sym}}^{V'}`$ reads the exchanged splitting. |
| The adapted one-plane splitting $`D_1`$ of $`W_1`$, and $`n=2j`$ | The integral of the equal-rank standard column kernel is constant on all of $`U(W_1)(\mathbb A_F)`$. |
| A fixed integral weight family $`\mu=(\mu_w)_w`$ and Schwartz Fock vectors $`v`$ for $`(W_1,V')`$, $`v_1`$ for $`(W_1,W_1)`$ | The smooth sections, their common normalization and the resulting Schwartz vectors $`\Phi,\Lambda`$ precede the choice of split tame character of weight $`\mu`$. The construction uses $`\mu_w^+=\max(\mu_w,0)`$ at every place. The universal period assertion is vacuous when there are no admissible characters. |
| A split tame character $`\mathfrak c`$ of the fixed weight | It supplies the norm-one automorphic character $`\nu`$, the finite character $`\chi`$ and the named finite datum $`F_\chi=\mathrm{stdColDatum}(\chi,1)`$ in the given reading, with the standard unramified factor elsewhere. Its weights are positive, so $`\mu_w^+=\mu_w`$. The finite datum and theta operators depend on the chosen character. |
| $`h\in U(V)_\infty`$ | Choose $`p(h)\in U(V')_\infty\times U(W_1)_\infty`$, with finite part the identity. This choice works for **all** tests listed below. |

The symbols $`\mathbb A_F`$ for group points and $`\mathbb A_E`$ for matrix
entries keep the group and frame domains distinct. Denote the quotient of
$`U(W_1)(\mathbb A_F)`$ by its rational points by $`[U(W_1)]`$, with the
same quotient Haar measure used in the equal-rank theta integral.
[Exact source map](milestone-18-real-period-map.md)

## The local section on frames

For a frame $`A`$, set $`G_A=A^*JA`$. Where $`G_A`$ is invertible, the
$`J`$-orthogonal projection of $`x_0`$ onto its span is

```math
P(A)=A\,G_A^{-1} A^*Jx_0.
```

The substitution $`A\mapsto AC`$, $`C`$ invertible, conjugates the Gram
matrix to $`C^*G_AC`$. Inserting its inverse makes the right-hand $`C`$
and $`C^*`$ cancel. Thus $`P(AC)=P(A)`$.

Here is the smooth choice of a unitary matrix sending the reference span
to a nearby span. Put $`R=(x_0^*Jx_0)^{-1}x_0^*`$, so $`RJx_0=1_b`$.
For an ambient square matrix $`a`$, set
$`L(a)=(a x_0 R-x_0 R a^*)J`$.
The matrix $`x_0R`$ is Hermitian, so
$`L(a)^*J+JL(a)=0`$. Also
$`(a-L(a))x_0=x_0 R a^*Jx_0`$. Hence $`a-L(a)`$ preserves the reference
span and $`\exp L(a)`$ is $`J`$-unitary.
For $`T(a)=\exp L(a)(a-L(a))`$, one has $`L(1)=0`$,
$`T(1)=1`$, and the derivative at $`1`$ in a direction $`d`$ is
$`L(d)+d-L(d)=d`$. The real inverse function theorem gives a smooth local
inverse $`M`$ to $`T`$. The matrix $`Z(Y)=1+(Y-x_0)RJ`$ takes $`x_0`$ to
$`Y`$ and tends to $`1`$ as $`Y`$ tends to $`x_0`$.
Thus $`\exp L(M(Z(Y)))`$ takes the reference span to the span of $`Y`$
on a small neighbourhood where $`Y`$ has full rank. A smooth extension
of $`M`$ from a smaller neighbourhood, obtained by a cutoff in the
matrix vector space, defines $`k(Y)=\exp L(M(Z(Y)))`$ everywhere.
Exponentiating a matrix in the Lie algebra keeps the extension in
$`U(J)`$.

Choose a globally smooth $`G\mapsto\Gamma(G)`$ agreeing with inversion
near $`J_0`$. For instance, multiply the inverse there by a smooth
cutoff supported inside the invertible locus and extend it by zero.
Choose a nonnegative smooth bump $`\sigma`$ on families of frames over all
infinite places. Its compact support $`K_\sigma`$ is contained in the
neighbourhood where each member $`Y_w`$ satisfies all three conditions:

| Condition on $`Y_w`$ | Use |
| --- | --- |
| $`G_{Y_w}`$ is invertible | The frame has full column rank. |
| $`\Gamma(G_{Y_w})=G_{Y_w}^{-1}`$ | The smoothed projection becomes the actual projection on the Gram matrices that occur in the calculation. |
| $`Y_w=k(Y_w)x_0 C_w`$ for a square $`C_w`$ | The span of $`Y_w`$ belongs to the required real unitary orbit. |

Normalize $`\sigma((x_0)_w)=1`$. Write
$`Z_\Gamma(A)=A\Gamma(G_A)A^*Jx_0`$ on the entire matrix space,
including singular matrices. Define $`Y_w=Z_\Gamma(A_w)`$ and
$`A'_w=k(Y_w)^{-1}A_w`$. If $`\sigma(Y)\ne0`$, then
$`Y_w=A_w D_w`$ with $`D_w=\Gamma(G_{A_w})A_w^*Jx_0`$ invertible:
a kernel vector for $`D_w`$ would give a kernel vector for $`G_{Y_w}`$.
The span identity for $`Y_w`$ therefore gives
$`A_w=k(Y_w)x_0 C'_w`$, where $`C'_w=C_w D_w^{-1}`$. In particular,

```math
A_w^*JA_w=(C'_w)^*J_0 C'_w. \tag{1}
```

A nonzero large slice will consequently have a represented Gram matrix
at every real place. This argument only needs invertibility of the Gram
matrix of $`Y_w`$ on the bump. It makes no global inversion claim for
$`\Gamma`$.
[Smooth Witt data and Gram identity](milestone-18-real-period-map.md)

## Prescribe the small and large slices

Before choosing a character, put $`\mu_w^+=\max(\mu_w,0)`$ at each place.
For a family $`B=(B_w)_w`$ of square matrices, let
$`d_w=\det B_w`$ and put
$`\tau(B)=\sigma(x_0B)\left|\prod_w d_w^{\,j+\mu_w^+}\right|^2`$.
This real nonnegative function equals $`1`$ at $`B_w=1_b`$.
It is smooth, since powers in the weight are nonnegative integers.
Its support is compact: on the support of $`\sigma(x_0B)`$, recover
$`B`$ by taking the upper block of $`x_0B`$, a continuous image of
$`K_\sigma`$.

In the mixed model, the slice at zero after exchanging the dual frames
is the Fourier transform at zero in the frame coordinates, hence an
integral of slices for the matching Haar measure. Let $`G_{\rm vac}(B)`$
be the reference Gaussian slice of the vacuum at the zero lower
coordinate. Use normalized Lebesgue measure
$`dB_0=\pi^{-|\Sigma_\infty|b^2}dB_{\rm Leb}`$ in the real coordinates
and set
$`\kappa=\int G_{\rm vac}(B)\,dB_0/\int\tau(B)\,dB_0`$.
The denominator is positive by continuity at the identity.
In the adelic comparison, tensor each side with a finite Schwartz
test and use the same dual change of frame. Both expressions then
factor into a real integral times the same finite expression. The
pulled-back Haar scale is common, so matching the real integral to the
vacuum integral gives $`v`$ at the exchanged zero slice. The smooth,
compactly supported profile times $`v`$ is realized by the mixed-model
Schwartz section construction. This gives

```math
S_D^{V'}(B)\Lambda=\tau(B)\kappa v,\qquad
S_{D^{\rm sym}}^{V'}(0)\Lambda=v. \tag{2}
```

The real Weil operator $`\omega_{\mu^+}(1,K)`$ on the lower large Fock
space is the Fock action with target determinant multiplier
$`\prod_w(\det K_w)^{j-\mu_w^+}`$. Here the source component is $`1`$.
Using the same $`\kappa`$ as in (2), prescribe

```math
S_D^V(A)\Phi
 =\sigma(Y)\sigma(A')\kappa
   \prod_w\overline{\det((A'_w)_{\rm top})}^{\,2\mu_w^+}
   \ \omega_{\mu^+}(1,k(Y))(v\boxtimes v_1). \tag{3}
```

The subscript $`{\rm top}`$ means the $`b\times b`$ upper block. The
conjugation is on its determinant. For smoothness, the inverse
$`k(Y_w)^{-1}=Jk(Y_w)^*J`$ and the unit-modulus determinant rewrite all
scalar factors using entries of $`A`$, $`k(Y)`$ and their conjugates.
Even if $`j-\mu_w^+<0`$, one uses
$`\det k(Y_w)^j\overline{\det k(Y_w)}^{\,\mu_w^+}`$.
The input to (3) is supported in the compact image of
$`K_\sigma\times K_\sigma`$ under $`(Y,A')\mapsto k(Y)A'`$.
Both bumps matter because the projections alone need not control the
sizes of the columns.

The external product $`v\boxtimes v_1`$ is Schwartz. With the
normalized coherent-state integral for each factor, its moment of
order $`N`$ is bounded by the corresponding vacuum moment times the
moments of order $`N`$ of $`v`$ and $`v_1`$. This follows by applying the
moment bound for a Heisenberg translate twice. Padding its translation
coordinates by zero preserves the maximum norm. The smooth compactly
supported section with this Schwartz input is realized by the same
mixed-model construction, giving a Schwartz $`\Phi`$. Equations (2)
and (3) hold at every adelic matrix by reading its real coordinates.
[Prescribed slices and Schwartz bounds](milestone-18-real-period-map.md)

## Choose one block translation for each real point

Fix $`h`$. At each $`w`$ put $`X_{1,w}=h_w^{-1}x_0`$ and
$`Y_w=Z_\Gamma(X_{1,w})`$. The Gram matrix of $`X_{1,w}`$ is $`J_0`$.
Define $`\rho(h)=\sigma(Y)`$. The function $`\rho`$ is smooth and
nonnegative, with $`\rho(1)=1`$, and is positive on a neighbourhood
of $`1`$.

When $`\rho(h)>0`$, (1) gives
$`X_{1,w}=k(Y_w)x_0 u_w`$ with $`u_w^*J_0u_w=J_0`$.
The unitary matrix $`h_w k(Y_w)\operatorname{diag}(u_w,1)`$ fixes
$`x_0`$ pointwise, and preserves its orthogonal complement. It is
$`\operatorname{diag}(1,q_w)`$ for a unitary $`q_w`$ on $`W_1`$.
Choose $`p_w=\operatorname{diag}(u_w,q_w^{-1})`$, so $`p_wh_w k(Y_w)=1`$.
When $`\rho(h)=0`$, choose $`p=1`$. The choices require only $`h`$
and the Witt data, with no smooth dependence of $`p`$ on $`h`$ needed.

For any $`B\in\mathrm{GL}_b(\mathbb A_E)`$, the real frames at which to
read the left slice are $`A_w=(p_wh_w)^{-1}x_0B_w=X_{1,w}u_w^{-1}B_w`$
in the positive branch. Take $`u_w=1`$ in the zero branch. The
right multiplication changes the Gram matrix of the frame, and
$`\Gamma`$ need only agree with inversion on its prescribed domain.
To justify replacing $`Z_\Gamma(A_w)`$ by $`Y_w`$ **in the section**, use
the second bump. If every moved-frame bump $`\sigma(k(Y^*)^{-1}A)`$
is zero, both readings of (3) are zero. Otherwise choose one family
$`Y^*`$ for which this bump is nonzero. Unitary invariance gives
$`G_{k(Y_w^*)^{-1}A_w}=G_{A_w}`$, so the bump property gives
$`\Gamma(G_{A_w})=G_{A_w}^{-1}`$. For $`X_{1,w}`$ this holds at $`J_0`$.
Now genuine projection invariance applies and gives
$`Z_\Gamma(A_w)=Z_\Gamma(X_{1,w})`$ at every place.

Now fix an admissible tame character. Its positive weights give
$`\mu_w^+=\mu_w`$ at every place, so (2) and (3) use the actual weight
$`\mu`$ in the comparison that follows. For positive $`\rho(h)`$,
$`k(Y_w)^{-1}A_w=x_0B_w`$. Moving the slice
by $`\omega_\mu(1,ph)`$ cancels $`\omega_\mu(1,k(Y))`$ because their
group product is $`1`$, including the determinant twists. The result is

```math
\rho(h)\sigma(x_0B)\kappa
   \left(\prod_w\overline{d_w}^{\,2\mu_w}\right)(v\boxtimes v_1). \tag{4}
```

At $`\rho(h)=0`$ the projection argument still applies to the section,
so (4) is the zero vector. At $`\sigma(x_0B)=0`$, (2) and (4) both
vanish. If $`b=0`$, the frame space is a point, $`B`$ is its unique
invertible empty matrix, its determinant is $`1`$, and $`\rho=1`$.
One may take $`p=h^{-1}`$ in the $`W_1`$ block. The determinant and
translation factors of the empty first block are $`1`$, and the
integration still uses the equal-rank quotient measure.
[Projection on the support and translated slice](milestone-18-real-period-map.md)

## The divisor and the integral

Define the idele $`\zeta`$ by $`\zeta_w=d_w`$ at infinity and
$`\zeta_f=1`$ at finite places. Its module is
$`|\zeta|_{\mathbb A_E}=\prod_w |d_w|_{\mathbb C}^{2}`$.
At a complex place, $`\nu^{\rm bc}(\zeta_w)=(d_w/\bar d_w)^{\mu_w}`$.
Multiplying the local expression gives

```math
\frac{\left|\prod_w d_w^{\,j+\mu_w}\right|^2}
     {\nu^{\rm bc}(\zeta)|\zeta|_{\mathbb A_E}^{\,j}}
 =\prod_w
 \frac{|d_w|_{\mathbb C}^{2j+2\mu_w}}
      {(d_w/\bar d_w)^{\mu_w}|d_w|_{\mathbb C}^{2j}}
 =\prod_w\bar d_w^{\,2\mu_w}. \tag{5}
```

For example, at one place with $`j=\mu_w=1`$ and $`d_w=1+2i`$,
the numerator is $`|(1+2i)^2|^2=25`$, the character is
$`(-3+4i)/5`$, and the module is $`5`$. The quotient is
$`-3-4i=(1-2i)^2`$. Reading the determinant without conjugation
would give $`-3+4i`$.

Write $`\mathcal T_{V;\alpha,\beta}`$ for the linear theta functional
on real Fock data with the indicated finite test, Heisenberg matrix
and group point. Concretely it joins real and finite data, applies
the Weil action, applies the Heisenberg translation and evaluates the
rational theta sum. Let
$`\gamma_\nu=\operatorname{rankTwist}(\nu^{-1},n)=\nu^{-1}\upsilon^j`$,
using the splitting character $`\upsilon`$ on the norm-one group.
After $`h`$ and $`p(h)`$ are fixed the test ranges are:

| Test | Domain and use |
| --- | --- |
| $`B`$ | $`\mathrm{GL}_b(\mathbb A_E)`$, arbitrary finite component. The real determinant alone defines $`\zeta`$. |
| $`\beta,f`$ | Any automorphic character $`\beta`$ in the Weil action and any finite Schwartz–Bruhat datum $`f`$ for $`\operatorname{Hom}(W_1,V')`$. |
| $`x`$ | Any $`b\times n`$ adelic matrix over $`E`$, padded by zero in the second target block. |
| $`g,y`$ | Arbitrary adelic points of $`U(W_1)`$ and $`U(V')`$ respectively. |
| $`u`$ | The variable on $`[U(W_1)]`$. Its quotient Haar is the equal-rank Haar. |

On $`(v\boxtimes v_1,f\boxtimes F_\chi)`$ at
$`(x\oplus0;g,y\oplus u)`$ the large functional with characters
$`(\gamma_\nu,\gamma_\nu\beta)`$ factors. The small functional uses
$`(\gamma_\nu,\beta)`$, $`(f,x;g,y)`$ and $`v`$.
The second factor is the equal-rank kernel with both characters
$`\gamma_\nu`$, finite datum $`F_\chi`$, vector $`v_1`$ and points $`g,u`$.
This follows by splitting the Weil action, the Heisenberg action
(the second translation is zero) and then the rational sum on the two
target blocks. The integral of the second kernel converges for the
Schwartz standard data and is $`I_0(\mathfrak c)`$ at every $`g`$,
where

```math
I_0(\mathfrak c)
   =\theta_{\rm large}(W_1,W_1;\mathfrak c,v_1,
      \mathrm{stdColDatum}(\chi,1);1).
```

Use $`D_1`$ and the even rank in the
[equal-rank constancy argument](milestone-18-equal-rank-positive-mass.md).
This is the same measure in the integrand and in $`I_0`$.

Combining (2), (4) and (5), for all the tests in the table,

```math
\begin{split}
\int_{[U(W_1)]}
 &\mathcal T_{V;\gamma_\nu,\gamma_\nu\beta}
 \left(f\boxtimes F_\chi,x\oplus0;g,y\oplus u;\
 \omega_\mu(1,ph)S_D^V((ph)^{-1}x_0B)\Phi\right)\,du\\
 &=\frac{\rho(h) I_0(\mathfrak c)}
 {\nu^{\rm bc}(\zeta)|\zeta|_{\mathbb A_E}^{\,n/2}}\,
 \mathcal T_{V';\gamma_\nu,\beta}
 \left(f,x;g,y;S_D^{V'}(B)\Lambda\right).
\end{split} \tag{6}
```

Every divisor in (6) is nonzero because $`B`$ is invertible. The
derivation compares scalar factors and works when either functional
or $`I_0(\mathfrak c)`$ is zero. Fixing one character with a nonzero
$`I_0`$ is possible by the preceding fixed-character existence result
and the choice of $`v_1`$ it supplies. The pair made from a fixed $`v_1`$
works for every character of the fixed weight, with the period for
that $`v_1`$ on each character. Positivity for a single choice of
$`v_1`$ throughout the tame family is a further assertion.
[Product functional, constancy and exact period declaration](milestone-18-real-period-map.md)

## What the Fourier test receives

The represented condition at an invertible Fourier index $`T`$ is
that for each $`w`$ its component can be written $`C_w^*J_0C_w`$.
By (1), a nonzero large slice has precisely the required representation
of its Gram matrix. This implication remains valid after an invertible
change of columns: if $`C_w^*J_0C_w=Q_w^*T_wQ_w`$, then
$`(C_wQ_w^{-1})^*J_0(C_wQ_w^{-1})=T_w`$.
The small slices are themselves read on the $`J_0`$ target. Therefore
the support vanishing used outside the represented class follows
from the construction. For example, $`J_0=(1)`$ admits the index $`4`$
by $`C=(2)`$, while $`-1`$ is excluded. For $`b=0`$ the sole empty index
is represented.

More explicitly, let $`\mathbf j\in E`$ be the fixed skew element of
the Weil data. Test the central Fourier coefficient at $`\mathbf j T`$
of the difference between the large and scaled small theta integrals
for the matched standard data of the integral reference dual frame.
Evaluate it at $`D.\mathrm{radicalElement}(c,z)D.\mathrm{levi}(q,g)`$
for all $`c\in\operatorname{Mat}_{n\times b}(\mathbb A_E)`$,
$`z\in\operatorname{Mat}_{b\times b}(\mathbb A_E)`$ and
$`g\in U(W_1)(\mathbb A_F)`$, with $`(T,q)`$ in either case below.
Write $`x_{V'}`$ for the adelic frame of $`V'`$, $`\alpha_0`$ for the
self-dual scaling idele and $`\widehat{\mathcal O}_E`$ for the finite
integral adeles. In the first row $`U(1_b)`$ is the unitary group
for the identity Gram matrix of size $`b`$.

| Fourier branch at the reference integral datum | Input obtained here |
| --- | --- |
| Represented comparison at $`T=J_{V'}`$, $`q=\alpha_0 x_{V'}Y`$ with $`Y\in\mathrm{GL}_b(\mathbb A_E)`$ and $`Y_f k\in U(1_b)(\mathbb A_{F,f})`$ for some $`k\in\mathrm{GL}_b(\widehat{\mathcal O}_E)`$ | Feed (6), a Schwartz pair and a nonnegative $`\rho`$ positive near $`1`$ into the quotient disintegration of the mixed-model chapter. Its comparison gives a scalar of modulus $`K\vert I_0(\mathfrak c)\vert `$, with $`K>0`$ fixed before the character. The quotient-weight integral and the finite-factor comparison belong to that disintegration. |
| Invertible $`T`$ outside the represented real class, with arbitrary Levi matrix | The support implication kills the large terms, and the small side cannot represent $`T`$. This is the support option in the coefficient theorem. |
| Alternative sign option for arbitrary large vectors | Requires $`V'`$ all negative, at least one positive sign in $`W_1`$ and $`2\operatorname{neg}(W_1)\le n`$. The construction above supplies the support option even without these sign hypotheses. The vanishing-by-sign calculation enters the earlier zero-period application and is a separate input. |

The coefficient theorem tests the difference at the reference integral
row. Passing to all integral standard rows uses its equivariant
Fourier uniqueness theorem. With that named input the row/column
identity has
$`\ell(\mathfrak c)=|I_0(\mathfrak c)|^2/L_*(j,\mathfrak c)`$;
indeed $`\operatorname{rk}V-\operatorname{rk}X/2=j`$, and
$`K^{-2}|C_{\mathfrak c}|^2=|I_0(\mathfrak c)|^2`$.
The [companion chapter](milestone-18-fourier-uniqueness.md) derives the
Fourier uniqueness input. The two-orientation comparison is separate
from this period calculation.
[Represented test, coefficient comparison and exchange consumer](milestone-18-real-period-map.md)
