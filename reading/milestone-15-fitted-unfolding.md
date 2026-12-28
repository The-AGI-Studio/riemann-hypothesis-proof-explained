# Fitted Petersson unfolding and the remaining rational terms

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter, 1 December 2026, Toronto.

The Poincaré map sends definite source forms into the space of indefinite
automorphic forms. Its Petersson products can be computed by summing matrix
integrals over rational isometries. This chapter derives that identity, isolates
the exact Bessel-subgroup action, and works out the two estimates that make the
other isometries small near the subgroup. The [source map](milestone-15-fitted-unfolding-map.md)
gives the hypotheses and consumers of each step. The argument is part of Levent
Alpöge's proof developed with Claude, as explained in Vincent Liu's account.

## 1. The fitted data and the two measures

Let $`E`$ be the CM field of an admissible filling and $`f`$ its number of infinite
places. Use the primitive $`5040`$-th root of unity in $`E`$. Let $`\varrho`$ be the
isotropic rank, $`n=\varrho+1`$, $`k=\dim_E X_0`$, $`r=2\varrho+k+1`$, and $`b`$ the
size parameter. Put $`M=p_0p_1`$, with $`f`$ chosen split places above each prime
and $`p_0/p_1,p_1/p_0\le b`$. Denote the finite integral stabilizer by $`K`$, the
principal subgroup of the filling by $`K(M)`$, and the corresponding standard
principal subgroup of the fitting space by $`J`$. They have the same reduction
kernel under the fitting identification. Write $`\bar G`$ for the product of
the residue groups at the chosen places, and $`C`$ for the definite source
classes with representatives $`h_c`$. At the other half of each split pair the
action is the inverse adjoint. The real groups are read in the signed, scaled
frames of the [Bessel construction](milestone-15-real-bessel-construction.md).
Their Haar measures form the product $`dy`$ on $`G_\infty`$. The Haar measure of
the adelic group uses this real factor and the finite factor in which $`J`$ has
positive volume. Write $`\nu>0`$ for the common covolume of the class-unipotent
lattices in the real $`U_\infty`$, with the specified quotient measure on
$`U_\infty\backslash G_\infty`$. These are two different integrations. [Fitting][fit] ·
[Finite identification][finite] · [Liu 25.1 and 25.6][liu181].

More explicitly, fitting identifies the graded string with the Bessel frame,
matches the local discrete-series type, and supplies an idempotent type kernel.
The finite point has the form of a scalar idele times the embedded central
source translate $`\eta`$, the filling lattice basis, and an integral change of
frame reducing to $`1`$ at the chosen places. The scalar cancels in conjugation.
The integral matrix preserves the stabilizer and its reduction; centrality
identifies the source level as the pullback through the definite embedding.
The real identification is a group identification followed by a fixed left
translation and is Haar-preserving. The generic character agrees with the
real Bessel character under the grading normalization
$`\jmath\cdot(\text{grading constant})=-(M\varpi)^{-1}`$.
Use the same real phases and common $`\nu`$ as in the
[phase and mass chapter](milestone-15-phase-level-volume-mass.md).
[Formal fitting and Haar][petersson] · [Liu 25.6–25.7][liu181].

| Quantity | Definition | Place in the calculation |
| --- | --- | --- |
| $`U_c`$ | Rational elements of $`U`$ in the class principal level | Its translates of the nonnegative measurable $`\beta_c`$ sum to $`1`$ on $`G_\infty`$. |
| $`R`$, $`\bar R_0`$ | Rational Bessel subgroup $`UH`$, and the reduction of its integral finite subgroup | $`R`$ indexes the rational subgroup terms. $`\bar R_0`$ indexes the finite unitary action. |
| $`I,d`$ | Bessel coordinate set and $`d=\# I=\prod_v d_v`$ | The source has dimension $`D_X=n_X d`$, with $`n_X=\#C`$. |
| $`D`$ | Product of the local formal degrees $`D_v`$ | $`{\cal D}_{main}=D_X^2/(D\,\mathrm{mass}_r)`$. |
| $`{\cal D}_{id}`$ | $`\#\bar R_0\,D_X`$ | Squared Hilbert–Schmidt mass of the subgroup representation, summed over the group. |
| $`W,W^\flat`$ | Tensor product of the full real functions and tensor product of the cut functions | The full system gives the Petersson formula and the identity. The cut system localizes the remaining terms. |
| Kernel | The matrix of products of values at the two real points in (1) | It carries the character in each slot. The class weights multiply this matrix. |

Define the term set

```math
{\cal T}(c,s,c')=
 \{\gamma\in G(E): h_c^{-1}\gamma_f h_{c'}\in K,\
     \mathrm{red}(h_c^{-1}\gamma_f h_{c'})=s\}.
```

For a subset $`T`$ of rational elements, write $`A_T^\epsilon(c,s,c')`$
for the raw block, with $`\epsilon=\mathrm{full}`$ or $`\flat`$. Thus

```math
A_T^\epsilon(c,s,c') =
 \sum_{\gamma\in T\cap{\cal T}(c,s,c')}\int_{G_\infty}
 \beta_c(y)\beta_{c'}(\gamma_\infty^{-1}y)
 W^\epsilon(y)W^\epsilon(\gamma_\infty^{-1}y)^*\,dy.                 \tag{1}
```

Its entries have row coordinate at $`c`$ and column coordinate at $`c'`$. We
write $`\|\cdot\|_{\rm HS}`$ for the square root of the sum of their squared
absolute values. [Pinned blocks][majorant] · [Liu 25.4][liu179].

## 2. Absolute summability and transport of the weights

The convergence estimate starts with the frames in the two slots of (1).
At every infinite place set $`L_v(y_v)=\max(1,\ell(y_v)/b^{6n})`$, where
$`\ell`$ is the Bessel length. Write $`L(y)=\prod_v L_v(y_v)`$. For fixed
$`c,s,y`$ the total weight $`\beta_{c'}(\gamma^{-1}y)`$ of terms with
$`L(\gamma^{-1}y)\le R`$, $`R\ge1`$, is at most

```math
(b^{6n^2}R^2)^{2nrf}.
```

Here the weight is summed over $`\gamma`$ and $`c'`$. To obtain this bound,
reduce the supported frames into the class boxes by the unitriangular moves
of Liu 25.3 and 25.5(c). Their lengths and boxes bound the frame vectors by
$`b^{37n}R`$. Distinct frames of terms then have separation at least
$`1/(N b^{37n}R)`$. The products with the original frame are integral, so
a difference of modulus less than $`1`$ at every place vanishes by the norm
of an algebraic integer. With these products fixed, the definite component
and the successive integral upper coordinates give equality of the frames
under the same small-displacement hypothesis. Pack the surviving frames in
a ball in real dimension $`2nrf`$, using $`N\le b^{60n}`$. The stronger
statement needed here is a weighted bound. Over a fixed frame the term
weights lie in the partition of unity from the class subgroup fixing the
frame. The class comparison at reduction $`1`$ supplies a single $`c'`$ over
this fiber. These facts give the bound even when the rational term set is
infinite. [Frame separation and packing][packing2] · [Liu 25.5][liu180].

For $`a=r^3 f`$ and $`d_0=2nrf`$, one may write $`x^{-a}=\int_x^\infty a u^{-a-1}du`$ for $`x\ge1`$. Interchanging the nonnegative sum and integral
shows that the weighted sum of $`L(\gamma^{-1}y)^{-a}`$ is at most

```math
b^{6n^2 d_0}\frac{a}{a-2d_0}\le 2b^{12n^3rf}.
```

The last inequality follows from $`a>4d_0`$. Use this uniformly in $`y`$.
The real Bessel majorant gives, at each place, an invariant $`w_v\le a_v`$
with spare decay $`L_v^{-3r^3 f}`$ and
$`a_v\int_{U\backslash G_1}w_v\le b^{400r^2}d_v`$. Bound the second slot
by $`\prod_v a_v`$ times $`L(\gamma^{-1}y)^{-a}`$. In the first slot
integrate the invariant product $`\prod_v w_v`$ against the class cutoff
using

```math
\int_{U_\infty}\beta_c(uy)\,du=\nu,\qquad
 \int_{G_\infty}\beta_c(y)\prod_v w_v(y_v)\,dy
   = \nu\prod_v\int_{U\backslash G_1}w_v.
```

The total integral of the matrix majorants over $`c',\gamma`$ is at most
$`2\nu b^{12n^3rf+400r^2f}d`$. The uniform bound on the second slot also
bounds a single periodized seed, by comparing contributing rational
elements to one whose finite component is in its support. Thus we can sum
and integrate the complex entry kernels of (1) and unfold the periodized
seed. [Layer sum][layer] · [Majorants][majorant] · [Liu 25.4(b)][liu179].

For stable $`T`$ the group $`U_c\times U_{c'}`$ acts on $`(\gamma,y)`$ by
$`(u\gamma u'^{-1},uy)`$. The second point then becomes
$`u'\gamma^{-1}y`$. The measures are preserved, and both phases are
trivial on the respective principal class subgroups. The product of the
two weights has orbit sum $`1`$. If $`\beta,\widetilde\beta`$ are any two
measurable weights with that property, insert $`\sum_h\widetilde\beta(hx)=1`$
in the integral of $`\beta(x)F(x)`$. Change variables in each term using
the invariant integrand $`F`$. The other orbit sum is then
$`\sum_h\beta(h^{-1}x)=1`$, giving the integral with
$`\widetilde\beta(x)`$. For norms this uses Tonelli, which also justifies
Fubini for the complex integral because the original weight gives a
finite result. This argument works after moving a block by Bessel
elements of the appropriate classes. Pull back both cutoffs to the
original action, use the identity above, and carry the two unitary
factors of the kernel. [Cutoff transport][transport] · [Liu 25.4(b,c)][liu179].

The full and cut functions have the same phase and value type. Where the
kernels differ, at least one of the two points leaves the region over
which the cut is identically one. Then $`L(y)L(\gamma^{-1}y)\ge b`$.
Use the two remaining powers $`2a`$ of the decay to gain $`b^{-2a}`$,
keeping the layer bound and the same first-slot integral. The
triangle bound for the difference of the two kernels contributes a factor
at most $`2`$. Since $`d\le b^{2kf}`$, and

```math
12n^3rf+1+400r^2f+2kf+k^3f\le 2r^3f
 \qquad(12n^3+500\le k<r,\ f\ge1),
```

the integrated row error is at most $`\nu b^{-k^3f}/2`$.
Indeed $`12n^3r\le r^2`$, $`2k+1\le r^2`$, $`402r^2\le r^3`$,
and $`k^3\le r^3`$. The extra factor $`4`$ in the row majorant is
absorbed by $`b\ge 1000`$. Positivity extends the upper bound to every
subset $`T`$. Squaring the row-sum bound dominates the sum of the
squared block errors in the row. Now sum over $`c`$ and $`s`$ and
divide by $`\nu^2`$. The residue-group bound

```math
|\bar G|\le M^{r^2f}\le b^{23r^2f},\qquad
 |\bar G| b^{40}\le 4b^{2k^3f}
```

uses both sets of $`f`$ factors over the two primes and the filling
inequality $`23r^2f+40\le 2k^3f`$. Since $`n_X\le{\cal D}_{id}`$,
the summed error in the square is at most $`b^{-40}{\cal D}_{id}`$.
Equivalently its norm in the vector of normalized blocks is at most
$`b^{-20}\sqrt{{\cal D}_{id}}`$. [Tail estimate][tail] ·
[Global error][globaltail] · [Liu 25.4 and 27.13][liu202].

## 3. The Petersson product and the exact subgroup action

Let $`\Phi_{c,i}`$ be the adelic seed obtained from
$`\beta_c(y)W_i(y)`$ at infinity and the indicator of the finite coset
of $`J`$ at class $`c`$. In filling coordinates the coset condition
on a finite point $`g_f`$ is $`h_c^{-1}\eta g_f\in K(M)`$, where $`\eta`$
denotes the embedded central translate when used in the ambient group.
The series $`\mathcal P_{c,i}`$ sums $`\Phi_{c,i}(\delta g)`$ over rational
$`\delta`$. The preceding majorant gives absolute uniform convergence,
and $`\Phi_{c,i}`$ is integrable by the first-slot calculation. Grouping
by $`U_c`$ removes the partition weight and gives $`W_i`$ on the same
finite support. Right translation by $`J`$ preserves that support.
The real type kernel reproduces $`W_i`$ by the local full reproduction
formula, so the periodized map lies in the fitting type and the principal
level. The definite source coordinates are independent because the
middle rational stabilizers at this level are trivial. The ordinary
period map is the same map in the centrally translated source
coordinates. To see the normalization of this last identification,
insert the tensor Bessel integrals in the seed pairing and use the
idempotent type kernel against a form of the conjugate type. The
class-wise unipotent quotients exhaust the $`R`$-adelic quotient modulo
$`R(\mathbb A_f)\cap J`$, by finite class decomposition and unipotent
approximation. The two pairings are multiples of the same sum; their
fixed Haar ratio belongs in the defining linear form of the period.
The graded character is the one fixed in §1. [Uniform convergence and type][convergence] ·
[Period identification][period] · [Liu 25.6(a,b,d)][liu182].

Take a standard-level lift $`k_s`$ of $`s`$, and let the translated form
be $`z(g)=\mathcal P_{c',j}(gk_s)`$. The standard level normalizes $`J`$.
Use $`\langle z,\mathcal P_{c,i}\rangle=\int\overline{z(g)} \mathcal P_{c,i}(g)\,dg`$, with conjugation in the first slot. Unfold
$`\mathcal P_{c,i}`$ against the rationally invariant $`\bar z`$.
The finite domain is one coset of $`J`$ and $`z`$ is constant along that
coset on the right. Evaluation at the class point leaves, in $`z`$,
precisely the inverse rational term $`\gamma^{-1}`$ for which
$`h_{c'}^{-1}\gamma_f^{-1}h_c k_s\in K(M)`$ in filling coordinates.
Equivalently $`h_c^{-1}\gamma_f h_{c'}\in K`$ has reduction $`s`$.
The real identification and absolute summability give

```math
\langle\rho(s)\mathcal P e_{c',j},\mathcal P e_{c,i}\rangle
   =\operatorname{vol}J\,A_{\mathrm{all}}^{\mathrm{full}}(c,s,c')_{ij}.
                                                                    \tag{2}
```

With $`P=(\operatorname{vol}J\cdot\nu)^{-1/2}\mathcal P`$, equation (2)
reads $`A_{\rm all}^{\rm full}/\nu`$ in this pairing. The usual matrix
entry of $`P_s=P^*\rho(s)P`$ is its complex conjugate. For example,
if $`\operatorname{vol}J=5`$, $`\nu=3`$ and $`A_{ij}=6+9i`$,
the Petersson pairing of the unscaled forms is $`30+45i`$.
The operator entry after scaling is $`2-3i`$, with squared modulus
$`13`$. The matrix in (1), rather than the pairing for the unscaled
forms, is the input to the division by $`\nu`$.
[Petersson formula][petersson] · [Scaled consumers][use] · [Liu 25.6(c,e)][liu181].

At reduction $`1`$ a term in $`R`$ has $`c=c'`$ and belongs to $`U_c`$.
The two phase factors cancel. The partition of unity collapses the
sum in the second slot, and integration of the first weight unfolds
over $`U_\infty`$ with factor $`\nu`$. The full local Gram identities
therefore give raw block $`\nu I`$. For a term $`\delta\in R`$ over
$`(c,t,c')`$, write $`W(\delta_\infty y)=M_\delta W(y)`$.
The matrix $`M_\delta`$ is the product action of the middle
representations times the scalar inverse character. It is unitary.
Translation of the identity block gives $`\nu M_\delta`$ in the
unique nonzero block of row $`c`$. Strong approximation gives a lift
in each row and freeness determines the column. Inversion gives the
inverse row-to-column map by applying the same uniqueness to $`t^{-1}`$.
Multiplication of the lifts multiplies the matrices and inversion
gives their adjoints. Denote by $`r_\psi(t)`$ the resulting operator
after division by $`\nu`$ and entrywise conjugation. Thus $`r_\psi(1)=I`$,
the operators form a unitary representation of $`\bar R_0`$, and
$`r_\psi(s)=0`$ off it. [Identity blocks][identity] · [Subgroup operators][exact] ·
[Liu 26.5(a,b)][liu188].

The full series needs a second transport. For a term $`\delta\in R`$
over $`(d,t^{-1},d')`$, right multiplication
$`\gamma\mapsto\gamma\delta^{-1}`$ sends terms over $`(c,s,d')`$
to terms over $`(c,st,d)`$. The second point in the integrand is
multiplied on the left by $`\delta_\infty`$, so the right factor in (1)
is multiplied by $`M_\delta^*`$. Pull the weights back using §2.
This is a bijection on the entire rational term set of the two blocks,
and the source operator block of $`r_\psi(t)`$ in row $`d'`$, column
$`d`$, is the conjugate of $`M_{\delta^{-1}}`$.
Consequently $`P_{st}=P_s r_\psi(t)`$. At $`s=1`$ this gives
$`P_t=(P^*P)r_\psi(t)`$. For a unitary target action it also gives
$`\rho(t)P=P r_\psi(t)`$. The difference on each vector is orthogonal to
all translates of the image of $`P`$, by the first identity, and belongs
to their span. Subtracting the subgroup terms in (2) identifies the
normalized moment of $`A_{G(E)\setminus R}^{\rm full}`$ with the sum of
$`\|P_s-r_\psi(s)\|_{\rm HS}^2`$ over the specified reductions.
[Right movement of whole blocks][move] · [Operator identities][exact] ·
[Liu 26.5(c,d)][liu188].

## 4. Which rational terms survive

Let $`A`$ be the span of the isotropic vectors $`e_1,\ldots,e_\varrho`$.
Write $`Z(\gamma)_{ba}=h(f_b,\gamma f_a)`$ for the matrix of pairings of
the extended frame $`f=(e_1,\ldots,e_\varrho,z)`$ with its image.
Let $`D_j(\gamma)`$ be its leading minor of order $`j`$, with $`D_0=1`$.
The individual discriminant is
$`\mathfrak g(\gamma)=|D_n(\gamma)|^2-N^2|D_{n-1}(\gamma)|^2`$,
where $`|a|^2=a\bar a`$ here is an element of the real subfield.
Agreement of characters for a rational term means their finite phases
on rational $`u,u'\in U`$ agree whenever $`u\gamma=\gamma u'`$.
The product formula identifies the ratio of the real phases. The reduced block
also has a character-agreement condition, now on pairs of reduced
unipotents on the two sides. These conditions have different domains.
For the finite condition lift the two stabilizing residues. The
transport of weights multiplies the whole block by the ratio of
characters. If the ratio differs from $`1`$, the block vanishes.
For the rational condition first group by the cosets of the right
class group. The stabilizer in the left class group gives the quotient
integral, with the two-cutoff identity as in §2. The local rational
agreement test and its integral stabilizer argument give a
measure-preserving action on this quotient twisting the kernel by a
nontrivial character if agreement fails. For example, an integral
unchanged by a measure-preserving substitution but multiplied by
$`-1`$ must vanish. This is the vanishing for the stable family of
nonagreeing terms in Liu 26.4(d); it is a statement about sums of
amplitudes. [Vanishing by weight transport][transport] ·
[Remaining-term reduction][remaining] · [Liu 26.3–26.4][liu187].

Use the classification of agreeing terms in Liu 26.2–26.4. When
$`\mathfrak g=0`$, a cell has an initial part ending at a nonzero
leading minor and shared frame vectors with norm-one coefficients
from the cell index onward. When $`A=\gamma A`$ in this case, the
norm-one pairs start at index $`0`$. In particular
$`\gamma e_1=\zeta e_1`$ with $`\zeta\bar\zeta=1`$. Since the class
representatives fix $`e_1`$, the $`(1,1)`$ entry of the integral matrix
$`h_c^{-1}\gamma_f h_{c'}`$ makes $`\zeta`$ integral.
Dividing by $`\zeta`$ puts coefficient $`1`$ on the diagonal of each
successive frame vector; the shared-vector relation then gives
$`\zeta^{-1}\gamma\in R`$. An integral norm-one $`\zeta`$ is a root
of unity. Freeness for the rank-one lattice at the chosen places over
either prime implies that $`\zeta=1`$ if its reduction is $`1`$ there.
Thus a scalar coset $`\zeta\bar R_0`$ with $`\zeta\ne1`$ is excluded
on a slice agreeing with a subgroup element at that prime, since both
subgroup elements fix $`e_1`$. [Scalar and rank-one test][groups] ·
[Liu 26.6][liu189].

On a set avoiding the nonidentity scalar cosets, the off-subgroup
blocks equal the blocks of

```math
\Gamma^*=\{\gamma:\mathfrak g(\gamma)\ne0\}
       \ \cup\ \{\gamma:\gamma\text{ agrees},\
                   \mathfrak g(\gamma)=0,\ A\ne\gamma A\}
```

for the full and cut functions. The listed families are stable under
the left and right class actions. Off-subgroup terms outside
$`\Gamma^*`$ either vanish in the stable nonagreeing family or would
lie over a forbidden scalar coset. The case $`\zeta=1`$ produces the
Bessel term itself. The count of scalar cosets in a full fixer will
require the off-subgroup estimate derived here and the resulting
Gram bound. [Formal replacement][remaining] · [Liu 26.7(a)][liu189].

## 5. From the cut to a sum over near representatives

The cut allows us to move a term with nonzero kernel into the real
frame boxes in both slots. A term is near when some $`y`$ and
$`\gamma_\infty^{-1}y`$ both belong to those boxes at all infinite
places. Representatives use the frame-fixing subgroups
$`U_c^0\subset U_c`$ and $`U_{c'}^0\subset U_{c'}`$. Liu's proof
chooses a near representative where there is one. In the formal
construction the double coset has a chosen representative and the
proof moves the support to that choice. Both descriptions count one
representative per double coset in their respective estimates.
In the top cell $`j=\varrho+1`$, the cutoff weights are arranged on
double cosets for $`U_c^0`$ on the left and $`U_{c'}`$ on the right.
A nonzero leading determinant ensures
that the common unipotent stabilizer of the two frames is trivial.
The indicator of reduced first-slot points on the representative is
a cutoff for the free $`(\gamma,y)`$ action. Rebox the second slot by
its class group. When the box condition fails throughout the
representative, the cut integral vanishes. For lower cells use the
stabilizer cutoff and block the integrals by the common frame
vectors. The Schur estimate includes that stabilizer and the
remaining orbit measure. The positive discriminant in the top cell
and the lower cell leading minor estimates are used on their stated
domains. The choice $`j=0`$ is absent from $`\Gamma^*`$ by the
norm-one criterion. [Near representative estimates][near] · [Lower cells][low] ·
[Liu 27.11–27.14][liu202].

Here are the precise orbit and count inputs, followed by the
summation they give. Put $`m=kf`$, $`\tau=b^{m/4}`$,
$`n_p=\#\bar R_0\,n_X N^{-m}`$. For a near term in cell $`j`$, its
positive gauge $`g^*=M^{2\min(\varrho,j)f}g_{\max}`$ uses the maximum of
the minor gauge and the individual discriminant norm. The cell
scale $`D_j^{\rm cell}`$ is $`{\cal D}_{main}`$ at the top and
$`\tau^{-16}{\cal D}_{id}`$ below it. These scales are separate
from the leading minors $`D_j(\gamma)`$. With compatible source
ranks and the admissible frame means of Liu 25.7, Liu 27.12–27.14
bound the HS norm of a cut block for a stable family in $`\Gamma^*`$
by the sum of

```math
\nu\,\mathrm{size}(\gamma),\qquad
 \mathrm{size}(\gamma)
 =\tau^2\left(\frac{D_j^{\rm cell}}{n_p(g^*)^k}\right)^{1/2},
                                                                    \tag{3}
```

over its near representatives in the agreeing block. The lower
scale in (3) encodes the lower-cell saving from the orbit estimate.
The top scale uses the actual main moment from §1. [Orbit scales][orbit] ·
[Block bound][size] · [Liu 27.12–27.14][liu202].

The link $`L(\gamma)`$ is the graph of the middle-space isometry
obtained from the joint frame orthogonal complement and its two
projections. It lies in the sum of two extended definite middle
spaces with the difference form and has dimension $`k+1`$.
The common link in $`X_0`$ consists of those first coordinates in
$`X_0`$ for which the two transported coordinates coincide in
$`X_0`$. Its lattice $`L_{12}`$ intersects the saturated first
lattice on that subspace with both term lattices. This distinction
determines the count: two terms in one block share the label, and
the common lattice lies inside both of their lattices. Write
$`\Delta=\operatorname{disc}(L_{12})`$, $`l=k-\dim_E(\mathrm{commonLink})`$,
and $`i=(k+1)-\dim_E(L(\gamma)\cap L(\gamma'))`$.
Liu 27.18–27.20 and the formal corresponding inequalities give
the following inputs for two near representatives of an agreeing
block. [Pair data][data] · [Link dimensions][dichotomy] ·
[Pair gain][gain] · [Liu 27.18–27.20][liu209].

| Input | Formula | Hypotheses and use |
| --- | --- | --- |
| Link coranks | $`i=0`$ exactly for equal links. $`l\le i+(j-\varrho)_+`$. | The terms have cell ranks $`j,j'`$. For equal links, the two discriminants vanish simultaneously or are both nonzero. |
| Lattice discriminant | $`1\le \Delta\le b^{n^3f}`$, $`0\le l\le n^3`$. | Use the gauges for near representatives and the level divisibility. The positive $`\Delta`$ measures an integral lattice even when an individual discriminant vanishes. |
| Gain, distinct links | $`(\Delta\eta)^2\le g^*(\gamma)g^*(\gamma')`$, $`\eta=(M/2)^{if}`$. | The two terms belong to the same agreeing block and $`i\ge1`$. |
| Gain, equal links | The same inequality with $`\eta=z`$ for the top cell and $`0<z\le\mathrm{mn}(s)`$, with $`\eta=1`$ below it. | The meeting norm $`\mathrm{mn}(s)`$ is the product of residue norms at the level places where the two extended frames meet. |
| Weighted pair count | $`\displaystyle\sum_{\text{pairs of corank }l}\Delta^{-k}\le \tau^{l+2}n_p`$. | Sum over both classes, for near pairs over agreeing blocks and in the bounded discriminant range. The same classes and normalization as in (3) enter. |

For the last row, Liu 27.24 fixes the first class and maps each pair
to its finite label and common lattice. The fiber lies in the square
of the representative set over that label with its lattice containing
the common lattice. The frame count bounds this fiber by $`\tau`$.
There are at most $`\#\bar R_0`$ labels. The sum over the possible
lattices of corank $`l`$, now over all first classes, contributes
at most $`\tau^{l+1}n_X N^{-m}`$. Their product gives the table.
The frame count uses the moves on frame products, shared vectors,
definite parts and isotropic parts in Liu 27.21–27.24. These geometric
counts, the gain inequality and the orbit bounds (3) are used here as
named inputs. [Weighted lattice count][count] · [Liu 27.23–27.25][liu213].

For any pair, bound both cell scales by a common positive $`D_*`$.
Equation (3) and the gain inequality give

```math
\mathrm{size}(\gamma)\mathrm{size}(\gamma')
 \le\frac{\tau^4 D_*}{n_p(\Delta\eta)^k}.
```

If $`\tau^{l+6}D_*/\eta^k\le B`$, then the bound is
$`B\Delta^{-k}/(\tau^{l+2}n_p)`$, which sums to at most $`B`$ over
all pairs at that $`l`$. Use $`n^3+1\le\tau`$ to sum over $`l`$.
A family whose members meet the budget with a common $`B\ge0`$ has
total product sum at most $`\tau B`$. This argument uses ordered pairs
and applies to a subset of the counted family by positivity.
[Size and summation][pair] · [Liu 27.25(a–c)][liu214].

## 6. The link estimate and the complementary error

Two terms are in the same link class when their links agree and both
individual discriminants are nonzero. For each block write its cut
sum as the sum of the nonzero-discriminant link blocks and a single
zero-discriminant block. Absolute summability permits this grouping.
In the square, retain the exact squared norms of the nonzero link
blocks. Every other ordered product is at most the product of the
two block norms by Cauchy–Schwarz. Apply (3) to each stable piece,
giving $`\nu^2`$ times the product sum of representative sizes for
the complementary pairs. For the nonzero link squares themselves
one may also apply (3) in each slot, using the same-link family
only. The two classes and a pair determine the reduction from
either term, so summing over $`s`$ does not duplicate a pair.
[Square expansion and link moment][moments] · [Liu 27.25(d) and 27.26][liu214].

| Pair family | Choice of $`l,\eta,D_*`$ | Common budget and resulting bound |
| --- | --- | --- |
| Equal links, nonzero individual discriminants | $`i=0`$, $`l\le1`$, both cells top; $`\eta=z`$, $`D_*={\cal D}_{main}`$ | $`B=\tau^7{\cal D}_{main}/z^k`$, giving $`\tau^8{\cal D}_{main}/z^k=(b^{2f}/z)^k{\cal D}_{main}`$. |
| Complement with equal links | Both discriminants zero; $`l=0,\eta=1,D_*=\tau^{-16}{\cal D}_{id}`$ | $`\tau^{l+6}D_*/\eta^k=\tau^{-10}{\cal D}_{id}`$. |
| Complement with distinct links | $`i\ge1,l\le i+1,\eta=(M/2)^{if},D_*={\cal D}_{main}`$ | With $`x=\tau(2/M)^m\le1`$, the budget is at most $`\tau^7x^i{\cal D}_{main}\le\tau^{-12}{\cal D}_{id}`$. |

For the last bound, $`M\ge2b`$ and $`\tau=b^{m/4}`$ imply
$`x\le(2b/M)^m\le1`$. The upper mass ratio gives

```math
\tau^7x{\cal D}_{main}
 \le\tau^8(2/M)^m(M/b^6)^m{\cal D}_{id}
 \le\tau^8 b^{-5m}{\cal D}_{id}
 =\tau^{-12}{\cal D}_{id}.
```

The lower mass ratio ensures all lower-cell scales are bounded by
$`{\cal D}_{main}`$. For the two complementary families together use
the single $`B=\tau^{-10}{\cal D}_{id}`$, so the product sum is at most
$`\tau^{-9}{\cal D}_{id}\le b^{-m}{\cal D}_{id}`$. Two equal links
and two zero discriminants belong here even when the two representatives
are identical. For a simple numerical illustration let $`b=16`$,
$`m=k=4`$, $`f=1`$, $`\tau=16`$ and normalize
$`{\cal D}_{id}=1`$. A lower-cell equal-link pair has budget $`16^{-10}`$
and its family's summed bound is $`16^{-9}`$. A top equal-link family
with $`z=16^5`$ and $`D_*=1`$ has bound $`16^{8-20}=16^{-12}`$.
These numbers illustrate the powers in the two formulas.
[Branch estimates][branches] · [Liu 27.26(a,b)][liu214].

For any set $`\Omega`$ of reductions, write $`L_{\rm raw}(\Omega)`$
for the sum of the squares of the raw cut blocks counted by nonzero
link. The estimates above give

```math
\begin{aligned}
 L_{\rm raw}(\Omega)&\le \nu^2(b^{2f}/z)^k{\cal D}_{main}
        && (\mathrm{mn}(s)\ge z>0\ \text{on }\Omega),\\
 M_{\rm cut}(\Omega)&\le\nu^{-2}L_{\rm raw}(\Omega)+b^{-m}{\cal D}_{id},
 \end{aligned}                                                      \tag{4}
```

where $`M_{\rm cut}`$ is the sum of the squared norms for the entire
cut $`\Gamma^*`$ block divided by $`\nu^2`$. The complement counts in
this normalized square. For example, with raw link square $`9`$,
raw complementary bound $`16`$ and $`\nu=5`$, the normalized
bound is $`1`$; the corresponding bound in the root is $`1`$.
A full-to-cut cost must then be added in the root by the triangle
inequality. [Link and complementary sums][moments] · [Liu 27.26(c)][liu214].

## 7. The Step 26 join

Fix a prime $`p_i`$ and let $`\Omega_i`$ consist of the reductions
that match a member of $`\bar R_0`$ in its entire component at $`p_i`$.
They all fix $`e_1`$ at the chosen places. The inverse-adjoint
relation at the conjugate places supplies the common vector on that
half as well. Thus $`\mathrm{mn}(s)\ge p_i^{2f}\ge(M/b)^f`$.
The last inequality follows from $`p_{1-i}\le bp_i`$.
Use $`z=p_i^{2f}`$, $`m=kf`$, and
$`{\cal D}_{main}\le(M/b^6)^m{\cal D}_{id}`$ in (4):

```math
\frac{L_{\rm raw}(\Omega_i)}{\nu^2}
 \le (b^3/M)^m(M/b^6)^m{\cal D}_{id}
 = b^{-3m}{\cal D}_{id}.
```

For example, with $`p_i=11`$, $`p_{1-i}=13`$, and $`f=2`$, this
meeting product is $`11^4=14641`$. Counting the chosen places alone
would give $`121`$ and remove two of the needed factors in the
gain. This example illustrates the counting convention.
[One-prime slice][square] · [Liu 26.6(c) and 26.7(b)][liu189].

On $`\Omega_i`$, §4 identifies the off-subgroup blocks with
$`\Gamma^*`$. Keep $`b^{-m}{\cal D}_{id}`$ in the cut square and
apply the $`b^{-20}\sqrt{{\cal D}_{id}}`$ cost from §2 in the
root. With $`m\ge40`$ and $`b\ge1000`$,

```math
\begin{aligned}
 \left(\sum_{s\in\Omega_i}\|P_s-r_\psi(s)\|_{\rm HS}^2\right)^{1/2}
 &\le \sqrt{b^{-3m}{\cal D}_{id}}+2b^{-20}\sqrt{{\cal D}_{id}}\\
 &\le 2b^{-15}\sqrt{{\cal D}_{id}}.
 \end{aligned}
```

Square and use $`4b^{-30}\le b^{-12}`$. Every $`t\in\bar R_0`$
is in $`\Omega_i`$. By all-term covariance
$`P_t-r_\psi(t)=(P^*P-I)r_\psi(t)`$ and right multiplication by
the unitary $`r_\psi(t)`$ preserves the Hilbert–Schmidt norm. Sum
these identical squares and divide by $`\#\bar R_0`$ to obtain

```math
\|P^*P-I\|_{\rm HS}^2\le b^{-12}D_X .
```

This is the bound used in [Step 26](b-amplitude-identity-defect.md);
the same expansion with different link inputs serves the later
fixer estimates. The open cell, the finite bad-type projection and
the full second moment have their own remaining arguments.
[Formal defect interface][square] · [Liu 26.7(b,c)][liu189].

[liu179]: https://hexagonmath.org/pdf/2611.01236v1#page=179
[liu180]: https://hexagonmath.org/pdf/2611.01236v1#page=180
[liu181]: https://hexagonmath.org/pdf/2611.01236v1#page=181
[liu182]: https://hexagonmath.org/pdf/2611.01236v1#page=182
[liu187]: https://hexagonmath.org/pdf/2611.01236v1#page=187
[liu188]: https://hexagonmath.org/pdf/2611.01236v1#page=188
[liu189]: https://hexagonmath.org/pdf/2611.01236v1#page=189
[liu202]: https://hexagonmath.org/pdf/2611.01236v1#page=202
[liu209]: https://hexagonmath.org/pdf/2611.01236v1#page=209
[liu213]: https://hexagonmath.org/pdf/2611.01236v1#page=213
[liu214]: https://hexagonmath.org/pdf/2611.01236v1#page=214
[fit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L69-L89
[layer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L227-L379
[tail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L380-L433
[majorant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L453-L653
[transport]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L654-L890
[identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L891-L925
[poincare]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L255-L401
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SeriesPeriod.lean#L620-L755
[petersson]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L588-L801
[exact]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Moments.lean#L152-L339
[groups]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L195-L356
[remaining]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L489-L558
[square]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L559-L691
[globaltail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L125-L231
[near]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L385-L708
[size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L746-L782
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Data.lean#L53-L113
[dichotomy]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Gain.lean#L60-L96
[gain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Gain.lean#L826-L837
[count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Count.lean#L110-L211
[pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L153-L309
[branches]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L310-L496
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Sum.lean#L498-L797
[move]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L489-L518
[packing2]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Packing.lean#L359-L514
[orbit]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/OrbitSize.lean#L44-L60
[low]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/RemainingTerms/Size.lean#L588-L708
[finite]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L182-L267
[convergence]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L315-L551
[use]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/SecondMoment/SpanningTheorem.lean#L150-L178
