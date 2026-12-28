# Milestone 15. The open-cell link estimate

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This chapter uses the admissible fitting, real Bessel functions, phase and volume
calculation, and unfolded amplitude from the preceding chapters. It proves the
open-cell estimate at audit row 17 from the geometric and analytic inputs specified
at their use. The [source map][map] gives their hypotheses and where each first enters.

Let $`k=\dim X_0`$, let $`\rho`$ be the number of hyperbolic pairs in the Bessel
frame, and put $`n=\rho+1,\ r=k+2\rho+1`$. Write $`f`$ for the number of complex
places, $`b`$ for the size parameter, $`M=p_0p_1`$ for the level and
$`h(z,z)=-N`$ for the final vector of the rational frame. A bar on a field element
means CM conjugation. We use $`D_v>0`$ for the real formal degree and $`d_v`$ for
the number of Bessel coordinates at $`v`$. Put $`D=\prod_vD_v,\ d=\prod_v d_v`$.
Write

```math
D_X=n_Xd,\qquad D_{\rm id}=|\bar R_0|D_X,\qquad
 D_{\rm main}=\frac{D_X^2}{D\,\operatorname{mass}_r}.
```

Here $`n_X`$ is the number of source classes and $`\bar R_0`$ is the reduced
Bessel subgroup. The cut and full amplitude blocks both use the same positive
unipotent covolume $`\nu`$. The operator with a given amplitude block uses its
entrywise conjugate divided by $`\nu`$. These conventions come from the fitted
Petersson identity, which absorbs $`\operatorname{vol}(J)`$ in the scale of the
Poincaré map. [Phase and mass][phase] · [Fitted unfolding][unfold].

Fix a set $`S_g`$ of chosen places above $`p_0`$, and at each $`w\in S_g`$
prescribe a nonzero vector in the span of the frame over the residue field at
$`w`$ or at its conjugate. Write $`m=|S_g|`$ and $`\Omega`$ for the set of open
reductions in this fixer. The two conclusions are

```math
\begin{split}
  \sum_{c,c',\,s\in\Omega,\,L}
      \|A^\flat_{c,s,c',L}\|^2
      &\le (1+b^{-4})\,b^{-6km}D_{\rm main}\nu^2,\\
  \sum_{s\in\Omega}\|P_s\|_{\rm HS}^2
      &\le (1+4b^{-4})\,b^{-6km}D_{\rm main}.
 \end{split}                                                    \tag{1}
```

The block $`A^\flat_{c,s,c',L}`$ adds the **cut** amplitudes of terms of one
link $`L`$ with nonzero discriminant, before squaring. The second line squares
the sum of all **full** amplitudes in the normalized block. It requires a
separate estimate for the complementary pairs and the change of cutoff.
[Liu 28.17][liu2817] · [Liu 26.9(c)][liu269] · [Step 16][step16].

## 1. The open condition and the block indices

Let $`e_0,\ldots,e_{\rho-1},z`$ be the frame. In the finite lattice basis use
the matrix of pairings of the frame with its image under $`s`$. An element is
open if, at one chosen $`w\mid p_0`$, all its leading minors of sizes $`0`$
through $`\rho`$ are nonzero. The minor of size zero is $`1`$. The hypothesis
uses one witness place for all the minors. There is no requirement that this
witness belong to $`S_g`$. The fixer condition, in contrast, holds at each selected
pair and concerns a single prescribed nonzero vector on the prescribed side.
At the conjugate side the action associated to a chosen matrix $`s_w`$ is its
inverse adjoint. Equivalently it is the inverse transpose acting on the
covector obtained from the Gram pairing. [Open condition and fixer][open].

For a term over $`(c,s,c')`$, the translate $`h_c^{-1}\gamma h_{c'}`$ is
integral in the fitted lattice basis and reduces to $`s`$. The two class
representatives fix the frame in the middle group. In the lattice basis the
integral leading minors reduce to those at $`w`$. Changing the basis of the
frame multiplies the rational minors by nonzero scale factors. Thus the minors
of $`\gamma`$ are nonzero over $`E`$, and the big-cell decomposition applies.
We use the big-cell elimination and link classification of Liu §28.2. It writes
each such term uniquely as

```math
u\,w_p\sigma\,u'^{-1},\qquad u,u'\in U(E).
```

Here $`\sigma`$ fixes the $`\rho`$ hyperbolic pairs pointwise, and $`w_p`$ exchanges
$`e_a`$ with $`p_a e_a^*`$ and $`e_a^*`$ with $`e_a/\bar p_a`$ for
$`0\le a<\rho`$. The link is the module of pairs of classes of $`x,\gamma^{-1}x`$
in $`X^\perp/X`$, for $`x`$ orthogonal to both $`X=\langle e_0,\ldots,e_{\rho-1}\rangle`$
and $`\gamma X`$. It is invariant under the two $`U(E)`$ actions. On this
normal form $`L`$ determines $`\sigma`$ and is independent of the entries
$`p_a`$. [Lift of minors][minor] · [Link normal form][names] · [Liu §28.1–2][liu28].

Let $`t=h(z,\sigma z)`$ be the last entry, and $`\omega`$ the projection of
$`\sigma z`$ to $`X_0`$. The norm of $`\sigma z`$ is $`-N`$, so

```math
N\bar\omega\cdot\omega=t\bar t-N^2 .
```

The term discriminant in the big cell is $`t\bar t-N^2`$ times the nonzero
squared modulus of the leading minor of size $`\rho`$. This follows by
factoring the determinant of the diagonal frame products of $`w_p\sigma`$.
For a term in the link sum the discriminant is nonzero. Hence $`\omega\ne0`$,
and definiteness at every complex place gives $`|\Phi_v(t)|>N`$ at each $`v`$.
In particular $`t\ne0`$. For a contributing **cut** term, the frame-box
estimate bounds the numerator and denominator of each entry, including $`t`$,
among nonzero integers $`\delta`$ with
$`|\Phi_v\delta|^2\le b^{270n^2}`$ for all $`v`$. The quotient set
$`\mathcal T\subset E^\times`$ of these integers is finite because the mapped
integers form a lattice in $`\mathbb C^f`$ and the box is bounded. The entry
bound uses the two cut positions and the fitted lattice; we use it in the
form of Liu §28.2 and the pinned reduction from a nonzero cut amplitude.
[Entry set][entries] · [Support and link normal form][names].

For one nonzero block indexed by $`(c,c',s,L)`$, choose a contributing term.
It supplies $`t,\sigma`$ and an integral lift $`a`$ with $`\bar a=s`$. The
entries of its head are units outside a sufficiently large finite
conjugation-stable set $`T`$. Choose $`T`$ to work for all of $`\mathcal T`$,
and to contain the supports of $`M,N`$ and the exceptional places of the
lattice basis and its inverse. The off-$`T`$ integrality of
$`h_c^{-1}\sigma h_{c'}`$ then follows from the big-cell integral elimination
with these unit pivots. It needs no bound on the number of distinct blocks.
All terms of this link use the same $`\sigma,t`$, and the injectivity of
$`(p,u,u')\mapsto u w_p\sigma u'^{-1}`$ and absolute summability give

```math
A^\flat_{c,s,c',L}
     =\sum_{p\in\mathcal T^\rho}\mathcal A^\flat_U(c,s,c';w_p\sigma).
                                                               \tag{2}
```

Each term inside that sum is the two-sided rational unipotent orbit sum.
Across nonzero blocks the tuples $`(c,c',\bar a,\sigma)`$ are distinct.
Equality of the tuples implies equality of the two classes and $`s`$.
Equality of $`\sigma`$ then implies equality of $`L`$. This is precisely the
distinctness condition in the class mean. [Orbit sum and its lifting data][names].

## 2. The real and finite forms

For $`v\mid\infty`$, set $`\lambda_{v,a}=s_{v,a}^2= \kappa_v^{2(\rho-a)}/N`$, where
$`\kappa_v=M\Phi_v(\varpi)/(2\pi i)`$ is the signed real scale. A head is the tuple $`(p_a)_{a<\rho}`$ followed by $`t`$. At $`v`$ the entries
are $`x_{v,a}=\lambda_{v,a}\Phi_v(p_a)`$, with $`p_\rho=t`$. At $`T`$ use
their unscaled images $`y_a`$. The signed scale enters the real phase of the
fitted function from the preceding chapter. The orbital scalar below uses
the squared scale. The paired real and finite characters are the ones
already matched by the adelic product formula. [Real Bessel system][bessel] ·
[Phase and mass][phase].

### Forms at the complex places

The orbital integral uses Cayley group Haar $`dg`$ divided by the compact
volume of $`U(r)`$, in the convention of the real Bessel chapter.
The bound on the square-integral of the quotient coefficient of the full
vector is $`d_v^2/D_v`$. The other hypotheses of Liu 29.17 are the cutoff
degree at least $`4000n`$, $`D_v\Theta\le b^{4r^2}`$, and the ball bound
$`\operatorname{vol}_{dg}\{\|g\|\le R\}\le R^{9r^2}b^{99r^2}/D_v`$ for
$`R\ge1`$. These were supplied by the real Bessel construction for this
same cut vector. Here

```math
c_G=\frac{\operatorname{vol}U(k)^2}{\operatorname{vol}U(r)
                               \operatorname{vol}U(k-1)},\qquad
 \Theta=\pi^{(2\rho+1)k}\frac{\operatorname{vol}U(k)}{\operatorname{vol}U(r)} .
```

Indeed the compact volume ratio $`\operatorname{vol}U(k)/\operatorname{vol}U(k-1)`$
is $`2\pi^k/(k-1)!`$; this identifies $`c_G`$ in the mass calculation.
The theorem gives forms $`J^v_i`$, $`0\le i\le n`$, on pairs of heads.
It gives zero mode $`|J^v_0|\le(1+b^{-10})/D_v`$. The top form on
heads with the same last entry is the Gram form of the normalized cut orbital
tensors. Its scalar for one head is

```math
a_v(p,t)=\frac{\sqrt{c_G}}{d_v}
 (|x_{v,\rho}|^2-1)^{(k-1)/2}
 \prod_{a<\rho}|x_{v,a}|^{\ell_a},\qquad
 \ell_a=k+1+2(\rho-a-1).                                     \tag{3}
```

The unscaled tensor at the position $`w_p\sigma`$ is
$`\int F_v^\flat(g)\otimes F_v^\flat((w_p\sigma)_v^{-1}g)^*\,dg`$,
with the position transported in the same scaled basis. The formal top
identity applies because $`x_{v,\rho}=\Phi_v(t)/N`$ is the last frame product
of the real $`\sigma`$. The product of the $`J^v_n`$ is therefore the Gram
matrix of the global orbital tensors scaled by $`a(p,t)=\prod_va_v(p,t)`$.
Fubini for the product tensor and the product Haar gives this equality.
[Liu 29.17][liu2917] · [Real contract][local-real-contract] ·
[Degree hypotheses][local-real] · [Tensor identity][tensor].

### Forms at the finite places

At $`T`$ use the hermitian lattice of the filling and the level $`M`$.
Liu 28.6 gives the filling datum with $`3\rho+6`$ hyperbolic pairs and
the orthonormal part of dimension $`k-6\rho-13`$. The displayed rank gives
$`2(3\rho+6)+(k-6\rho-13)+1=k`$ for the auxiliary basis of the rank-$`k`$ space. The datum uses the
character at $`T`$ and the level component of the rational idele $`M`$.
Put $`K=K_T`$, $`K_1=K_T(M)`$, and let $`\mathrm{fl}`$ be the product of its
unipotent floor volumes below $`\rho`$. For $`K_1\le Z\le K`$, define

```math
\operatorname{mr}(Z)=\frac{\operatorname{vol}(Z)\operatorname{vol}(K_1)}
                               {\mathrm{fl}^2}>0 .
```

These are the finite group measures of the filling. Let $`\chi_M`$ be the unipotent character extended to $`UK_1`$ and zero
outside it. Its mass integral on $`Z`$ is

```math
\varkappa(Z)=\int\left|\int_Z\chi_M(yxy^{-1})\,dy\right|^2 dx.
```

We use the finite local descent, density and mass theorems in Liu 28.12,
29.19–20 and 29.23, with the following fixer and normalization.
[Liu 28.6][liu286] · [Finite datum][finite-datum] ·
[Liu 28.12][liu2812] · [Finite contract][finite-contract].

At a selected split pair, $`Z`$ on that factor is the preimage of the
prescribed stabilizer. The finite group is $`\mathrm{GL}_r(\mathbb F_{p_0})`$.
Its action on nonzero vectors is transitive, so fixing a particular one has
index $`p_0^r-1`$. The same holds for a nonzero covector under the inverse
transpose. For example, in rank two over $`\mathbb F_5`$, fixing the first
vector leaves a first column $`(1,0)^{\mathsf T}`$ and 20 possible second
columns. The group has $`24\cdot20`$ matrices. Its index 24 counts vectors;
using lines would give index 6. At an unselected factor take the whole
integral group.
[Vector and covector][open] · [One-pair construction and bound][fixer-pair].

Here is the numerical step turning index into the mass gain. In a selected
factor put $`B=b^9`$. The local volume of integral nonunits is at most
$`B^{-1}`$, and the exponent $`j_*=k-10^{10}n^4`$ satisfies

```math
j_*+1+n+2\cdot10^9 n^4\le k,\qquad
 6k\le9j_*,\qquad j_*+1<r .
```

Thus $`p_0^r-1\ge p_0^{j_*+1}\ge B^{j_*+1}`$, since $`p_0\ge b^{10}`$.
Writing $`\mu`$ for finite group Haar at the pair, the local mass upper
bound is $`\varkappa(Z)\le\mu(Z)\mu(K_1) (\mu(Z)+B^{-j_*-1}\mu(K))`$. The whole group's mass is at least
$`\mu(K)^2\mu(K_1)`$ by restricting its outer integral to $`K_1`$.
With $`\mu(Z)\le B^{-j_*-1}\mu(K)`$, the upper parenthesis is at most
$`2B^{-j_*-1}\mu(K)\le B^{-j_*}\mu(K)`$. Thus
$`\varkappa(Z)/\mu(Z)\le b^{-6k}\varkappa(K)/\mu(K)`$.
The local mass theorem's error before this upper bound is $`B^{-j_*-1-n}`$.
It is at most $`B^{-j_*-1}\mu(K)`$ by $`\mu(K)\ge2^{-n}`$.
These are inequalities on the single selected pair with its unipotent
character. The product decomposition of the group, character and measures
over the conjugate pairs gives one factor $`b^{-6k}`$ per selected pair.
Every lift with reduction in the prescribed fixer has its $`T`$-component in
the product $`Z`$. [One-pair bound][fixer-pair] · [Product over pairs][fixer-product].

The zero floor integral for the finite Bessel vector built from $`Z/K_1`$
is at most $`\varkappa(Z)/\mathrm{fl}^2`$. Dividing by
$`\operatorname{mr}(Z)`$ leaves $`\varkappa(Z)/(\mu(Z)\mu(K_1))`$.
The full-group estimate is $`\varkappa(K)\le(1+b^{-6})\mu(K)\mu(K_1)`$,
with $`2^{-\rho}\le b^{-6}`$ paying the error in the full finite box.
Consequently the normalized bottom form obeys

```math
|J^T_0|\le m_T=(1+b^{-6})b^{-6km}.                             \tag{4}
```

The product calculation multiplies the gain for the selected pairs. The
full-group error in (4) belongs to the whole $`T`$-factor.
[Finite zero mode][finite] · [Finite descent and mass][finite-contract].

The top $`J^T_n`$ is the last-entry density divided by
$`\operatorname{mr}(Z)`$. Its sphere parameter uses $`\pi_N\bar\pi_N=N`$.
The density integrates the pairing of the two scaled finite orbital
integrals on that sphere, with the inverse modulus of $`\pi_N`$.
It is continuous and positive semidefinite on a fiber with fixed last entry.
Its descent to the preceding floor uses the same density and Haar; thus no
second factor of $`\operatorname{mr}(Z)`$ is needed.
[Liu 28.12][liu2812] · [Finite descent and density][finite-contract].

## 3. From the rational fibers to the Siegel mean

First fix $`t`$ in the finite list of last entries of the blocks under
consideration. Set $`G(t)=\prod_v(|\Phi_v t|^2-N^2)^{k-1}`$, which is positive.
The finite head density (before the final sphere integral) is
$`\prod_{a<\rho}|p_a|_T^{\ell_a/2}`$, using the multiplicative modulus of
the additive finite Haar. Since each $`p_a`$ is a $`T`$-unit, the product
formula says

```math
|p_a|_T^{1/2}\prod_v|\Phi_v(p_a)|=1.
```

Combine this with (3), $`\lambda_{v,\rho}=1/N`$,
and
$`\sqrt{|x_{v,\rho}|^2-1}=\lambda_{v,\rho}\sqrt{|\Phi_v(t)|^2-N^2}`$.
The resulting product is independent of the first $`\rho`$ entries:

```math
a(p,t)\prod_{a<\rho}|p_a|_T^{\ell_a/2}
       =r_*\sqrt{G(t)},\qquad
 r_*=\frac1d\prod_v\left(\sqrt{c_G}\,
                \prod_{a=0}^{\rho}\lambda_{v,a}^{\,k-1+2(\rho-a)}\right).
                                                               \tag{5}
```

For a numerical check of the modulus convention, take one complex place,
a head entry $`2`$ and its two-sided finite modulus $`1/4`$.
An exponent $`\ell_a=4`$ gives $`2^4(1/4)^2=1`$. Using the full finite
exponent instead of the half leaves $`1/16`$. [Weight identity][tensor].

Here are the class-sum steps for this $`t`$. With $`R(p,q)=\prod_vJ^v_n(p,q)`$
at the scaled head, let $`\Psi`$ be the finite orbital Gram pairing contracted
against $`R`$ on the last-vector quadric. The finite fiber inequality in
Liu 28.9–10 supplies a nonnegative compactly supported step function
extending this pairing. It is invariant under the source-level middle group.
Group block labels by the pair
$`(c,\operatorname{pr}_{X_0}\sigma z)`$. At one pair the $`T`$-point in the
quadric is the same for all of the labels, and the remaining labels
$`(c',s,\sigma)`$ are distinct by the block argument in §1.
After (5), their sum of squares multiplied by $`r_*^2G(t)`$ is bounded by the
value of $`\Psi`$ divided by the local fiber factor

```math
\mu_H(K_1)\,\mu(K_1)^2\,[Z:K_1].
```

Here $`\mu_H`$ is Haar on the middle stabilizer in the filling convention.
The fiber step is the finite orbital comparison, with the class reduction
and phase supplied by the same lattice and character.
[Liu 28.10][liu2810] · [Fixed-last inequality and fiber comparison][siegel].

In these measures $`\mu_H(K_1)=1/|\bar H|`$ and
$`\mathrm{fl}=1/|\bar U|`$. The coset volumes give

```math
\operatorname{mr}(Z)
    \le \mu_H(K_1)\mu(K_1)^2[Z:K_1]\,D_0,\qquad
    D_0=|\bar R_0|\,|\bar U|=|\bar H|\,|\bar U|^2 .
```

Indeed $`\mu(Z)=[Z:K_1]\mu(K_1)`$, and substitution gives the claimed
inequality with these exact normalizations. So the pointwise estimate has
$`G(t)\operatorname{mr}(Z)/D_0`$ times the $`r_*^2`$-scaled squares on its left.
This is the finite factor which supplies $`\operatorname{scaledSiegelConst} =D_0 n_X c_S`$, with

```math
c_S=\left(\frac{\pi^k}{(k-1)!\,N^k}\right)^f
              |D_E|^{1/4} V_f^k,\qquad
 V_f=\operatorname{vol}(\widehat{\mathcal O}_E)=(2/\mathrm{rd}_E)^f.
```

[Finite volume comparison][siegel-volume] · [Phase and mass][phase].

Now sum $`\Psi`$ over the distinct class and vector points. The vector on
the sphere has norm $`(t\bar t-N^2)/N`$. Its source-lattice coordinates
are integral off $`T`$ by §1. The one-vector Siegel formula applies to the
test $`\Psi`$ at $`T`$ times the integral-vector indicator away from $`T`$.
The normalized away density costs at most $`1+b^{-6}`$ for the same large
rank and discriminant. The sphere integration gives
$`n_X c_S G(t)`$ times the real part of the pairing of $`R`$ with the
finite last-entry density. The latter uses the $`N`$-sphere above, with
$`\pi_N`$ and its inverse modulus in the same places as in $`J^T_n`$.
The common $`G(t)>0`$ cancels and the denominator becomes
$`\operatorname{mr}(Z)`$, just as in the normalized finite form.
[Siegel density upper bound][siegel-density] · [Liu 28.10][liu2810].

Write $`U_t\subseteq\mathcal T`$ for the set of distinct last entries of the
blocks. Using (2), summing the fixed-last inequalities gives

```math
r_*^2\sum_{\rm blocks}\|A^\flat_{c,s,c',L}\|^2
  \le (1+b^{-6})\,C_S^\sharp\,\mathcal S,\qquad
  C_S^\sharp=\operatorname{scaledSiegelConst},                 \tag{6}
```

where

```math
\mathcal S=\operatorname{Re}\sum_{t\in U_t}
            \sum_{p,q\in\mathcal T^\rho}
       \left(\prod_v J^v_n(x_v(p,t),x_v(q,t))\right)
             J^T_n(y(p,t),y(q,t)).
```

The outer $`t`$ is shared by the two heads. The contribution from any one
$`t`$ is nonnegative because the entrywise product of the Gram matrices is
a Gram matrix of tensor products. This permits enlargement of $`U_t`$ for
an upper bound. [Grouping by last entry][top].

## 4. Removing the head entries

For clarity, set $`K_*=k-n^7`$ and
$`\ell_{K_*}(u)=u^{K_*}\min(1,u)^6`$. At a complex place the twisted descent
in entry $`a`$ is bounded by the two head weights times
$`\Theta b^{2000n^9}\ell_{K_*}(|\xi_v|^{-1})`$. Its weights use the
products of the successive head entries with cutoff $`b^{60n^2}`$ and
inverse-size exponent $`n^6`$. At $`T`$ the factor retained for a unit
frequency of the semilocal field is

```math
b^{n^9 f}\frac{[O_T:\xi O_T]^{K_*/2}}
                   {[O_T:O_T\cap\xi^{-1}O_T]^3}.
```

The numerator is read as a modulus index for fractional ideals.
The finite weights use $`[O_T:\delta O_T]^{n^6/2}`$ for each integral
prefix product $`\delta`$, with weight zero when a prefix is nonintegral.
At zero frequency the integral over a common next entry gives the preceding
form. For two different rational entries $`u,v`$ the frequencies are paired
through $`y=M^{-1}(u^{-1}-v^{-1})`$, a nonzero $`T`$-integer. The real frequency
in slot $`a`$ is $`M\Phi_w(y)/\lambda_{w,a}`$ at place $`w`$, and its finite
frequency is the image of $`y`$ at $`T`$. This is the unequal-entry bound
on the form, prior to integration over any next entry.
[Liu 29.17][liu2917] · [Finite descent][finite-contract] ·
[Unequal entries][descent] · [Weight comparison][weight].

Let $`\Sigma_i`$ sum the product form at floor $`i`$ over pairs of prefixes of
length $`i`$ with common final entry at position $`i-1`$. Take $`\Sigma_0`$
to be the bottom form, and at the top $`\Sigma_n`$ allow all final entries in
$`\mathcal T`$. Thus $`\mathcal S\le\Sigma_n`$. At floor $`i`$, fixing the next
common entry as a variable gives a nonnegative function of that variable.
At the top this follows from the Gram property and below the top from
descent by integration. Integrability follows from the local descent
hypotheses. Lower semicontinuity at the sampled points follows from top
continuity and Fatou's lemma in the descent. Extend by the indicator of
integral adeles off $`T`$ and apply one-sided Poisson summation in the
variable. Away from $`T`$ the dual frequencies are supported on $`T`$-integers
after reindexing by the inverse different. At $`w\mid\infty`$ the frequency
attached to $`y`$ is $`2\pi i\Phi_w(y)/(\Phi_w(\varpi)\lambda_{w,i})`$.
The zero mode is the integral. The Jacobian on the complex coordinate
is $`\lambda_{w,i}^2`$, so the Poisson factor in slot $`i`$ is

```math
c_i=\frac{V_f}{\prod_w\lambda_{w,i}^2}.
```

[One-sided Poisson][poisson] · [Liu 28.15][liu2815].

Let $`\Gamma_i`$ be the square of the sum of the length-$`i`$ head weights.
The frequency sum in the Poisson step costs at most $`\epsilon\Gamma_i`$.
In the resulting zero-mode integral, the pairs of equal last entries give
$`\Sigma_i`$. The remaining pairs, using the unequal-entry bound, cost a
second $`\epsilon\Gamma_i`$. At $`i=0`$ there is no unequal-entry contribution.
Thus

```math
\Sigma_{i+1}\le c_i(\Sigma_i+2\epsilon\Gamma_i).
```

The weight count and frequency estimates of Liu 28.14 give

```math
\Gamma_i\le b^{400n^9 f}\prod_{a<i}c_a,\qquad
 \epsilon=b^{2002n^9 f}C_{\rm dec},\qquad
 C_{\rm dec}=\prod_v\Theta
    \left(\frac{|\kappa_v|^{2\rho+1}}{MN}\right)^{K_*}.
```

For the weight comparison, finite support forces each prefix product of
nonzero weight to be integral at $`T`$ and hence globally. The scaled boxes
give an upper bound $`b^{120n^2}`$ at every embedding for each such
prefix product. The products determine the head by taking ratios. The
lattice count and the maximal weight give a sum at most $`b^{130n^9 f}`$.
Squaring it and using $`\prod_{a<i}c_a\ge b^{-100n^2 f}`$ fits
$`b^{400n^9 f}\prod_{a<i}c_a`$. For the frequency bound, the product formula
cancels the principal power $`K_*`$ of the frequency between the real and
finite factors. Both frequency scales above have reciprocal factor bounded
by $`|\kappa_v|/M`$ before the frame rescaling. With
$`\lambda_{v,i}\le|\kappa_v|^{2\rho}/N`$, this leaves the base of $`C_{\rm dec}`$.
The remaining sixth powers at the complex places and the third
denominator-index power at $`T`$ give the summable tail in Liu 28.14(c).
Its packing estimate and the constant at $`T`$ use the two $`n^9 f`$
allowances on top of the real $`2000n^9 f`$. This comparison needs the
nonzero frequency bounds in both local systems.
[Weight count][weight] · [Frequency sum][frequency] · [Global sieve][sieve].

Iterating the inequality for $`\Sigma_i`$ adds at most
$`2n b^{(400+2002)n^9 f}C_{\rm dec}`$ inside $`\prod_{a<n}c_a`$.
Since $`2n\le k\le b`$ and $`f\ge1`$, the factor $`2n`$ is at most
$`b^{n^9 f}`$. The zero-mode term is bounded by the product of the
real bottom bounds and (4). We obtain

```math
\mathcal S\le\left(\prod_{a<n}c_a\right)
 \left(\frac{(1+b^{-10})^f}{D}\,(1+b^{-6})b^{-6km}
              +b^{2403n^9 f}C_{\rm dec}\right).                \tag{7}
```

## 5. The constant and the raw link bound

Let $`\Lambda=\prod_{v,a}\lambda_{v,a}^{k+2(\rho-a)}`$, with the
same range $`0\le a\le\rho`$ used for the covolume. From (5),
$`\Lambda`$ differs from its scale product there by one power of each
$`\lambda_{v,a}`$. Thus, identically,

```math
\prod_{a<n}c_a=r_*^2 w_*,\qquad
 w_*=\frac{V_f^n(d/\Lambda)^2}{c_G^f}.
```

The scaled Siegel inequality of the phase chapter becomes

```math
C_S^\sharp w_*\le(1+b^{-9})D_{\rm main}D\nu^2.                \tag{8}
```

The degree $`D`$ pays the denominator in (7). Since $`f\le b/1000`$,
$`(1+b^{-10})^f\le\exp(b^{-9}/1000)\le1+b^{-9}`$.
The latter follows from $`\exp(x)-1\le2x`$ on $`0\le x\le1/1000`$.
This accounts for two separate factors $`1+b^{-9}`$.
[Phase and mass][phase] · [Poisson product and constants][constant].

The decay term requires a comparison with the identity moment before
using (8). Put $`s_*=\sqrt{\mathrm{rd}_E}`$,
$`Q=M s_*^2/(2\pi)`$,
$`x_*=Q^{2\rho+1}/(MN)`$, $`q=\rho(\rho+k)`$, and
$`\eta=\rho(2k+2\rho+1)`$. Then $`\prod_v|\kappa_v|=Q^f`$ by
the different norm, and $`Q\ge1`$. Use
$`c_* =|\bar R_0|n_X(d/\Lambda)^2`$.
The two products to compare are $`C_S^\sharp w_* C_{\rm dec}=c_* A^f`$
and $`d D_{\rm id}\nu^2=c_* B_*^f`$, with

```math
\begin{split}
 A &= M^\eta
        \frac{\pi^k}{(k-1)!\,N^k}s_*
        (2/s_*^2)^{k+n}\frac{\Theta}{c_G}x_*^{k-n^7},\\
 B_* &=\left(M^\eta N^{-k}(s_*^2/2)^q s_*^\rho\right)^2.
 \end{split}
```

The first identity uses $`C_S^\sharp=|\bar R_0|\,|\bar U|\,n_Xc_S`$
and the second uses the common covolume with $`|\bar U|=M^{\eta f}`$.
Inserting $`\Theta/c_G=\pi^{(2\rho+1)k}(k-1)!/(2\pi^k)`$ gives

```math
\frac{A}{B_*}
 =\frac{(2/s_*^2)^{n+2\rho^2}\,s_*^{1-2\rho}}
        {2M^{\rho(2\rho+1)}}\,x_*^{-n^7}.
```

In this division the powers involving $`k`$ cancel. For instance,
the $`M`$-exponent from $`x_*^k`$ is $`2\rho k`$ and cancels that part
of the $`M^\eta`$ denominator. The $`N^{-k}`$ in $`x_*^k`$ cancels
the extra $`N^k`$ in the quotient of the other factors.
The displayed ratio is at most $`b^{n^9}`$: $`s_*\ge1,\ \rho\ge1`$,
$`2/s_*^2\le b`$, and $`x_*^{-1}\le MN\le b^{23+60n}`$, so it suffices
that $`n+2\rho^2+(23+60n)n^7\le n^9`$ for $`n\ge100001`$.
Consequently

```math
C_S^\sharp w_* C_{\rm dec}\le b^{n^9 f}d D_{\rm id}\nu^2.
```

[Liu 28.16][liu2817] · [Exact constant comparison][constant].

After the $`b^{2403n^9 f}`$ in (7), $`d\le b^{2kf}`$ and
$`D_{\rm id}\le b^{-11kf}D_{\rm main}`$ yield

```math
C_S^\sharp w_* b^{2403n^9 f}C_{\rm dec}
     \le b^{2404n^9 f-9kf}D_{\rm main}\nu^2
     \le b^{-10}b^{-6km}D_{\rm main}\nu^2 .
```

For the last inequality, $`m\le f`$ and $`k\ge512000n^9`$ give
$`2404n^9 f+10+6km\le9kf`$. This retains the full gain $`b^{-6km}`$
even when all $`f`$ chosen places are prescribed.
[Constants and admissible ranks][constant].

Combining (6)–(8), and dividing by $`r_*^2>0`$, leaves the factor

```math
(1+u^6)\big((1+u^9)^2(1+u^6)+u^{10}\big),\qquad u=b^{-1}.
```

Each of $`u^6,u^9,u^{10}`$ is at most $`h=u^4/100`$ for
$`0<u\le1/1000`$. Hence the excess over 1 is at most
$`(1+h)((1+h)^3+h)-1=h(5+7h+4h^2+h^3)\le17h\le u^4`$.
This proves the first line of (1) for every finite family of blocks.
The raw sum is the supremum of those subtotals since the quantities
being summed are squared norms. [Raw link declaration][link].

## 6. The full open-fixer input to Step 16

At every chosen place, a scalar multiple of a reduced Bessel element has
the first frame column proportional to $`e_0`$. The leading minor of size
one is zero because $`h(e_0,e_0)=0`$. Since $`\rho\ge1`$, no such scalar
coset contributes to the open set. In particular the reduced Bessel
subgroup itself contributes no open terms. The complementary-pair and
full-to-cut bounds therefore apply to the off-Bessel blocks over $`\Omega`$,
which here give $`P_s`$ on the whole open set. The complementary-pair
cost in the normalized square is at most $`b^{-kf}D_{\rm id}`$.
The cutoff change costs $`b^{-20}\sqrt{D_{\rm id}}`$ in the root.
As $`kf\ge40`$, the two root costs together are bounded by
$`2b^{-20}\sqrt{D_{\rm id}}\le b^{-15}\sqrt{D_{\rm id}}`$.
The primitive $`5040`$-th root for this comparison is part of the filling.
[Scalar exclusion][scalar] · [Pair and cutoff estimates][tail] · [Fitted unfolding][unfold].

Let $`Y=b^{-6km}D_{\rm main}`$. The link square in (1) divided by $`\nu^2`$
has bound $`(1+b^{-4})Y`$, and $`D_{\rm id}\le Y`$ follows from the lower
moment ratio since $`6km\le6kf\le11kf`$. The root of the full open moment is
then at most

```math
\sqrt{(1+b^{-4})Y}+b^{-15}\sqrt{D_{\rm id}}
       \le (1+b^{-4})\sqrt{Y}.
```

For this step use $`\sqrt{1+b^{-4}}\le1+b^{-4}/2`$ and
$`b^{-15}\le b^{-4}/2`$. Squaring gives
$`(1+b^{-4})^2Y\le(1+4b^{-4})Y`$, since $`0<b^{-4}\le1`$.
This is the weighted open-fixer input for the recurrence in Step 16.
This chapter leaves the bad-type trace, non-open-fixer inequality and
global moment assembly to the following packages.
[Open-fixer declaration][fixer-moment] · [Step 16][step16].

[map]: milestone-15-open-cell-link-map.md
[phase]: milestone-15-phase-level-volume-mass.md
[bessel]: milestone-15-real-bessel-construction.md
[unfold]: milestone-15-fitted-unfolding.md
[step16]: b-near-isometry-second-moment.md
[liu269]: https://hexagonmath.org/pdf/2611.01236v1#page=191
[liu28]: https://hexagonmath.org/pdf/2611.01236v1#page=215
[liu286]: https://hexagonmath.org/pdf/2611.01236v1#page=220
[liu2810]: https://hexagonmath.org/pdf/2611.01236v1#page=223
[liu2812]: https://hexagonmath.org/pdf/2611.01236v1#page=225
[liu2815]: https://hexagonmath.org/pdf/2611.01236v1#page=227
[liu2817]: https://hexagonmath.org/pdf/2611.01236v1#page=229
[liu2917]: https://hexagonmath.org/pdf/2611.01236v1#page=246
[open]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L127-L277
[minor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/EnergyEstimate.lean#L55-L97
[names]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalToLocal.lean#L275-L452
[entries]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/FillingLevel.lean#L62-L81
[finite-datum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/FillingLevel.lean#L524-L556
[fixer-pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/FixedLines.lean#L304-L440
[fixer-product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/FixedLines.lean#L796-L894
[local-real]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/RealBandLimits.lean#L686-L753
[local-real-contract]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Basic.lean#L931-L949
[finite]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/FiniteSieveSystem.lean#L58-L87
[finite-contract]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/FiniteSieveSystem.lean#L215-L329
[siegel-volume]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/SiegelTopBound.lean#L239-L316
[siegel-density]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/SiegelTopBound.lean#L738-L807
[siegel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/SiegelTopBound.lean#L822-L964
[tensor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/EnergyEstimate.lean#L348-L459
[top]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/EnergyEstimate.lean#L462-L546
[poisson]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L416-L501
[descent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L614-L771
[frequency]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L808-L863
[weight]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L947-L1122
[sieve]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L1125-L1202
[constant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/EnergyEstimate.lean#L100-L347
[link]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/EnergyEstimate.lean#L548-L682
[scalar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L268-L285
[tail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L549-L600
[fixer-moment]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/MomentBounds.lean#L257-L307
