# The real Bessel system

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter for milestone 15, 1 December 2026, Toronto.

At one infinite place we need a vector of functions with three properties. Its
coordinates have Gram matrix one, its right translates lie in the prescribed
discrete series, and replacing it by a function of bounded length costs a small
error. The construction starts from one matrix coefficient. A period gives
enough mass to normalize the average of that coefficient, and its decay permits
a cut after normalization. Use the same point, value space, and multiplier on
both sides of the cut.

Take as inputs the admissible data of Step 02, the discrete-series coefficient
and Schur orthogonality with the measures specified below, the stationary
position and period theorem of Liu Appendix A, the coefficient decay and
derivative estimates of Liu §24, and the local band-limit theorem of Liu §29.
The [source map](milestone-15-real-bessel-normalization-map.md) identifies each
input and where its constants enter. This chapter constructs the local data
used by Steps 26 and 16. The global phase, the class and measure factors,
remaining terms and moment joins each require a separate argument.

## The real group and its measures

Let $`v`$ be an infinite place of the CM field $`E`$, and $`\Phi_v:E\to\mathbb C`$
its selected embedding. Let $`k=\dim X_0`$, let $`\rho`$ count the hyperbolic
planes, and set $`n=\rho+1,\ r=k+2\rho+1,\ f=|\Phi|`$, where $`\Phi`$ indexes the
infinite places. The real group $`G_1`$ preserves the form with hyperbolic pairs
$`e_a,e_a^*`$ for $`0\le a<\rho`$, positive block $`X_0`$ with Gram matrix one,
and last vector $`z`$ of squared length $`-1`$. Write $`H=U(X_0)`$, and let $`U`$
be the Bessel unipotent group. The product $`R=UH`$ acts on the left. Write
$`\sigma(u)`$ for the sum of the entries immediately above the diagonal in the
ordered frame $`e_0,\dots,e_{\rho-1},z`$.

Two real scales enter. The frame change uses
$`\kappa_v=M\Phi_v(\varpi)/(2\pi i)`$, a nonzero signed real number since the
different generator $`\varpi`$ is purely imaginary. For $`0\le a<\rho`$ let
$`s_a=\kappa_v^{\rho-a}/\sqrt N`$. The diagonal matrix $`S_v`$ uses $`s_a`$
on $`e_a`$, $`s_a^{-1}`$ on $`e_a^*`$, one on $`X_0`$, and $`1/\sqrt N`$ on
$`z`$. On a hyperbolic pair the scale product is one. On the last line the
original entry $`-N`$ becomes $`-N/N=-1`$. Thus the real image of $`g`$ is
$`g_v=S_v^{-1}\Phi_v(g)S_v`$. Every superdiagonal entry in the frame gains the
factor $`s_{a+1}/s_a=1/\kappa_v`$, including the step to $`z`$ with
$`s_\rho=1/\sqrt N`$. Therefore

```math
\sigma(g_v)=\frac{\Phi_v(\sigma(g))}{\kappa_v}
             =-2\pi i\,\Phi_v\!\left(\frac{-\sigma(g)}{M\varpi}\right).
```

This is the real root-sum calculation used by the later phase argument.
The other scale is the size parameter $`b`$ of the admissible datum. It sets
the bounds on length and the support of the cut. [Frame change][frame] and
[root sum][phase].

In the sign frame of $`G_1`$, use the Haar $`dg`$ from the Cayley chart. For
the Hermitian matrix $`J`$, a real coordinate vector gives a skew-Hermitian
matrix $`A`$. With $`Q=1-\tfrac12 J^{-1}A`$, the chart $`2Q^{-1}-1`$ pushes
forward Lebesgue measure on $`\det Q\ne0`$ with density

```math
\frac{(|\det J|\ |\det Q|^2)^{-r}}{{\rm vol}U(r)},\qquad
 {\rm vol}U(j)=\prod_{i=0}^{j-1}\frac{2\pi^{i+1}}{i!}.
```

Transport this Haar to $`G_1`$ by the sign frame. On the compact $`H`$ use the
compact probability Haar $`dh`$ from the same construction. On $`U`$ use the
Lebesgue pushforward $`du`$ obtained first on the frame-fixing unipotent group
and then on the upper-frame entries. The graph of $`R`$ has measure $`ds=du\,dh`$
under $`(u,h)\mapsto(hu,h)`$. This is two-sided Haar: on right translation the
change in $`u`$ is conjugation by an element of $`H`$ followed by translation,
and both preserve $`du`$. On left translation one uses translations in the
$`U`$ fibers. Write $`d\dot y`$ for the quotient measure of $`dg`$ by $`du`$.
In particular, for an absolutely integrable $`\phi`$,

```math
\int_{U\backslash G_1}\int_R\phi(x^{-1}s_G y)\,ds\,d\dot y
 =\int_{G_1}\phi(g)\,dg .
```

To see the factor on the right, unfold the $`U`$-integration with $`d\dot y`$.
For each $`h`$ the remaining integral is a left translate of the Haar
integral. Integration in $`h`$ has mass one. [Cayley Haar][haar],
[unipotent and quotient measures][quot], [graph Haar][graph] and
[unfolding][unfold].

## Coefficient and value type

Use the doubled parameter $`\ell=2\varsigma(v)`$ in the sign frame of $`Y_0`$.
Here the parameter denoted by $`\ell`$ is distinct from the length function
$`\mathcal L`$ below. Its entries have absolute value at most $`L=3a`$, where
$`a`$ is the other admissible weight bound. For opposite signs the difference
of entries of $`\varsigma(v)`$ is at least $`500r^3+r^7`$ in absolute value.
On $`\ell`$ the required separation is twice that. These are the gap
hypotheses used for the coefficient estimates. Let $`c_\ell`$ be the
normalized coefficient on $`G_1`$, read in the sign frame, and set

```math
D_v=\left(\int_{G_1}|c_\ell(g)|^2\,dg\right)^{-1}
     =\frac{\prod_{\ell_i>\ell_j}((\ell_i-\ell_j)/2)}{\prod_{j=0}^{r-1}j!}>0 .
```

In the numerator the factor for each pair is $`(\ell_i-\ell_j)/2`$.
The second equality is the formal-degree identity in the chosen Haar.
The compact form with the same parameter has this dimension. In
particular, $`D_v\le b^{2r^2}`$ since each halved difference is at most
$`3a\le b^2`$ and the denominator is at least one. [Parameter and degree][degree],
[degree bound and Haar ratio][degreebound], [Liu 24.15][liu415].

The values lie in the irreducible Schur type $`\pi_v`$ of $`H`$ specified
by the columns $`{\rm columnCount}(v,j)`$. Choose the orthonormal realization
from the positive Schur Gram form $`B^*B`$. In this realization $`\pi_v`$ is
equivalent to the representation $`h\mapsto {\rm Schur}(h^{\mathsf T})^{\mathsf T}`$.
Both transposes enter that statement. Choose its vector $`e`$ with
$`\langle e,\pi_v(h)e\rangle=c_u(h)`$ for the compact parameter $`u`$.
Evaluating at $`h=1`$ shows $`\|e\|=1`$. We use the inner product linear
in the second slot. The coefficient at $`h^{-1}`$ is
$`\overline{c_u(h)}`$.

Write $`I_v`$ for the basis index set in the value space and $`d_v=|I_v|`$.
For this datum the columns of heights $`2,\ldots,k-1`$ vanish. Columns of
height $`k`$ contribute a determinant twist; the dimension is unchanged.
The basis count is the number of degree-$`a_v`$ monomials in $`k`$ variables
where $`a_v={\rm columnCount}(v,1)`$. Hence

```math
d_v=\binom{k+a_v-1}{a_v}\le(k+a)^k\le b^{2k}.
```

The compact $`U(r)`$ dimension $`D_v`$ belongs to the target parameter;
$`d_v`$ counts coordinates of the $`U(k)`$ value type. [Unitary model][type],
[fixed type][typed], [monomial count][dim].

## The average and the stationary period

Define $`{\rm wave}(z)=\exp(z-\bar z)`$, and extend $`\pi_v`$ to the graph
$`R`$ by $`\Pi(s)={\rm wave}(\sigma(s_G))\,\pi_v(h)`$ for $`s=(s_G,h)`$.
The compact factor has zero root sum. For $`x\in G_1`$ put

```math
W_x(y)=\int_R c_\ell(x^{-1}s_Gy)\Pi(s)^{-1}e\,ds .
```

The inverse gives $`\exp(\overline{\sigma(s_G)}-\sigma(s_G))`$ and
$`\pi_v(h)^{-1}`$ in the integrand. Substitute $`t=s t_0`$ for the argument
$`t_{0,G}y`$ and use right invariance of $`ds`$. Since
$`\Pi(s)^{-1}=\Pi(t_0)\Pi(t)^{-1}`$, the average transforms by $`\Pi(t_0)`$
under left multiplication. Thus it transforms by $`{\rm wave}(\sigma(u))`$
on $`U`$ and by $`\pi_v(h)`$ on $`H`$. The bounded coefficient estimates and
the covering of the graph ball give absolute convergence at each $`y`$.
Integrability in $`d\dot y`$ follows by unfolding the integral of
$`|c_\ell|`$ as above. The same estimates and right reproduction give continuity.
[Average and sign][avg], [convergence and equivariance][cov].

For right convolution put $`e_\ell=D_v c_\ell`$ and use the convention

```math
(F*e_\ell)(y)=\int_{G_1} e_\ell(g^{-1})F(yg)\,dg .
```

The coefficient is reproduced by $`e_\ell`$, by Schur orthogonality. Insert
$`W_x`$ in the convolution and apply that identity at each $`x^{-1}s_Gy`$.
The covering bound and integrability of $`e_\ell`$ justify the interchange,
so $`W_x*e_\ell=W_x`$. As $`c_\ell(g^{-1})=\overline{c_\ell(g)}`$,
the kernel inserted with $`yg`$ is $`D_v\overline{c_\ell(g)}`$.
[Convolution identity][convolve] and [transport to the sign frame][repro].

Next compute the norm before scaling. Expand the first slot of
$`\langle W_x(y),W_x(y)\rangle`$ by the average. Unitarity moves
$`\Pi(s)^{-1}`$ from that slot to $`\Pi(s)`$ in the second, and
$`\Pi(s)W_x(y)=W_x(s_Gy)`$. Unfold the $`s`$-integral. For
$`P_x=\langle e,W_x(x)\rangle`$ this gives

```math
\begin{aligned}
 \|W_x\|_2^2
 &=\int_{G_1}\overline{c_\ell(x^{-1}g)}\,\langle e,W_x(g)\rangle\,dg\\
 &=D_v^{-1}\langle e,(W_x*e_\ell)(x)\rangle=D_v^{-1}P_x .
 \end{aligned}
```

The second line changes $`g`$ to $`xa`$ and uses the same conjugated
coefficient as in right reproduction. Also,

```math
P_x=\int_R c_\ell(x^{-1}s_Gx)\,\overline{c_u(h)}\,
                 \exp(\overline{\sigma(s_G)}-\sigma(s_G))\,ds .
```

Thus the oscillatory period equals a nonnegative real number. Neither
the value type nor the Haar changes between these two expressions for
$`P_x`$. [Norm and period calculation][norm], [Liu 24.4][liu44].

We now select $`x`$. Write
$`\mathcal L(y)=\inf_{s_G\in R}(\|s_Gy\|_{\rm op}+1)`$. The steep parameter
of the datum has steepness bound $`B\ge1`$, with $`3B+a_v\le b^2`$.
The lowest $`H`$-weight in the stationary construction has one possible
nonzero coordinate of weight $`a_v`$ and is zero on the other $`k-1`$
coordinates. Take the stationary position for $`\rho`$ hyperbolic pairs,
on the $`2n`$ and one coordinates outside this common block. Its continued
frame vectors are the powers of the diagonal lowest-weight matrix
applied to the first frame vector, up through power $`2\rho`$.
Their entries are bounded by $`(3B+a_v)^{2n}`$; their inner products below
the anti-diagonal are zero, and on that anti-diagonal they are $`-1`$
in the stationary convention. The stationary frame has the prescribed
Gram matrix. Witt extension carries it and the marked positive columns
to the real frame and the positive columns of $`G_1`$. The frame estimate gives

```math
\mathcal L(x)\le 8n\sqrt r(3B+a_v)^{2n}\le b^{5n}.
```

Indeed, $`(3B+a_v)^{2n}\le b^{4n}`$, and the admissible inequality
$`8nr\le b`$ supplies the remaining factor. [Stationary frame and inequalities][stat].

Set $`\beta=b^3`$. Here $`\beta\ge r+k+3a`$, $`\beta\ge10^{12}`$, and
$`10^{30}((r+k)^2\log\beta)^3\le r^7`$. The stationary period theorem
bounds the measure of the graph points at which both conjugated group
coordinates have norm at most $`\beta+1`$, by
$`\beta^{20(r+k)^2}|P_x|`$. The unit ball

```math
V_x=\operatorname{vol}_R\{s:\|x^{-1}s_Gx-1\|_{\rm op}\le1\}
```

lies inside that region: the first norm is at most 2 and the compact
second norm is one. Conjugation on the graph is proper in its first
component, so $`V_x<\infty`$. The ball contains an open neighborhood of
one and $`V_x>0`$. Consequently, with $`m_0=60(r+k)^2`$,

```math
0<V_x\le b^{m_0}|P_x|=b^{m_0}D_v\|W_x\|_2^2 .
```

Here $`m_0\le240r^2`$ and $`m_0+99r^2\le400r^2`$.
The lower bound uses the stationary period theorem with its graph Haar,
size and excess hypotheses. [Liu 24.4 and Appendix A][liu44],
[quantitative period][stat], [ball and period in the same Haar][norm].

## The normalized full function and the cut

The positive multiplier and the cutoff are

```math
C_v=\sqrt{\frac{d_v}{\|W_x\|_2^2}}=\sqrt{\frac{d_vD_v}{P_x}},
 \qquad F=C_v W_x,\qquad
 F^\flat(y)=\max(0,\min(1,2-2\mathcal L(y)/R_b))F(y),
 \quad R_b=b^{6n+2}.
```

Thus $`\|F\|_2^2=d_v`$, $`F*e_\ell=F`$, and
$`\|F^\flat\|_2^2\le d_v`$. The left $`R`$-invariance of $`\mathcal L`$
gives the same equivariance on both sides. The cut takes the value one
up to $`R_b/2`$, decreases linearly, and is zero at and above $`R_b`$.
It serves a support condition modulo $`R`$. Fixing $`C_v`$ before the
cut makes it possible to compare the two amplitudes. [Cutoff and invariance][cutoff],
[normalization and cut pair][cut].

The matrix $`\int F(y)F(y)^*\,d\dot y`$ commutes with $`\pi_v(h)`$ for all
$`h`$. Indeed $`H`$ preserves $`du`$ under conjugation, and translating
$`y`$ by $`H`$ leaves $`d\dot y`$ invariant. Equivariance then conjugates the
matrix by $`\pi_v(h)`$ without changing it. By irreducibility this is a
scalar matrix, and its trace $`d_v`$ makes the scalar one. The same argument
gives $`t_v\,1`$ for $`F^\flat`$, with $`t_v=\|F^\flat\|_2^2/d_v\in[0,1]`$.
All entries are integrable by boundedness and $`L^1`$ for $`F`$, and by
$`|F^\flat|\le |F|`$ for the cut. The full Gram identity and full right
reproduction enter the proof where an exact identity is needed. The cut
provides equivariance, local orbital bounds and a controlled difference.
[Orthonormality][gram] and [Liu 24.5][liu45].

## Decay, the Schur constant and the orbital measure

For the common decay majorant put $`p=9r^2`$,
$`\phi(g)=(2/\|g\|_{\rm op})^p`$ and
$`\Psi_x(y)=\int_R\phi(x^{-1}s_Gy)\,ds`$. Use the coefficient decay and
graph covering estimates in §24 in the following form. With
$`q(y)=\max(1,\mathcal L(y)/b^{6n})`$ and $`j_0=3r^3 f\le r^7`$,

```math
q(y)^{j_0}\|W_x(y)\|\le\Psi_x(y),\quad
 \Psi_x(y)\le16^p V_x,\quad
 D_v16^p\int_{G_1}\phi(g)\,dg\le b^{99r^2}.
```

The real place uses $`b\ge2000`$ and $`r+L+1\le b^4`$. These are the same
Haar integrals as above. Put $`w=C_v\Psi_x`$, $`a_0=C_v16^pV_x`$.
Then $`w\le a_0<\infty`$; right invariance on the graph gives left
$`R`$-invariance of $`w`$. Unfold and apply the period estimate to get

```math
\begin{aligned}
 a_0\int w\,d\dot y
 &=C_v^2\,16^p V_x\int\phi(g)\,dg\\
 &\le C_v^2\,\|W_x\|_2^2\, b^{m_0+99r^2}
 \le d_v b^{400r^2}.
 \end{aligned}
```

This controls both $`q^{j_0}\|F\|`$ and $`q^{j_0}\|F^\flat\|`$. Where the
cut changes $`F`$, $`q>b^2/2\ge b`$, and
$`b^{j_0}\|F-F^\flat\|\le w`$. Squaring and using $`w^2\le a_0w`$ gives

```math
\|F-F^\flat\|_2^2\le d_v b^{400r^2-6r^3 f}\le d_v b^{-2r^3 f},
```

since $`r\ge100`$ and $`f\ge1`$. This proves the local squared tail from the
same budget as the majorant. [Decay and majorant][decay], [tail proof][tail].

For a word $`w_0`$ of $`j\le2n^2`$ matrix-unit right derivatives let
$`V_{w_0}`$ denote the corresponding derivative of $`F`$. The differentiated
reproducing kernels $`X_{w_0}`$ in the sign frame obey
$`\|X_{w_0}\|_{L^2(dg)}^2/D_v\le P^{2j}`$ for $`P\ge b^5`$.
Here the derivative estimate needs
$`(r+1)^4(L+r+1+2n^2)\le b^5`$. Convolution with $`X_{w_0}`$ gives
$`V_{w_0}`$, using the same right convention as above. The Schur convolution
inequality, with $`L^2(d\dot y)`$ on the output and $`L^2(dg)`$ on the
test function, yields

```math
\left\|\gamma\longmapsto\int_{G_1}\varphi(y)V_{w_0}(\gamma y)\,dy
 \right\|_{L^2(d\dot\gamma)}^2
 \le P^{2j}\frac{d_v}{D_v}\,\|\varphi\|_{L^2(dg)}^2 .
```

For $`j=0`$, $`X_{\emptyset}=e_\ell`$ has squared norm $`D_v`$.
The same right projection gives the quotient coefficient
$`\int\langle F(y),F(yg)\rangle\,d\dot y=d_v c_\ell(g)`$.
This is the translate identity for a reproduced function and the
idempotent $`D_v c_\ell`$, divided by its value $`D_v`$ at one.
Squaring and integrating in $`dg`$ gives $`d_v^2/D_v`$ by the defining
squared norm of $`c_\ell`$.
[Schur derivative and coefficient bounds][schur].

For the local sieve, the cut orbital tensor is

```math
T(\gamma)=\int_{G_1}F^\flat(y)\otimes F^\flat(\gamma^{-1}y)^*\,dg(y).
```

The orbitals here are Haar integrals on $`G_1`$; the norm and the matrix
coefficient above used the $`U`$-quotient. Let

```math
c_G=\frac{{\rm vol}U(k)}{{\rm vol}U(r)}\frac{2\pi^k}{(k-1)!},
 \qquad \Theta=\pi^{(2\rho+1)k}\frac{{\rm vol}U(k)}{{\rm vol}U(r)} .
```

At a fixer $`\gamma_0`$ of the hyperbolic pairs let $`w_p`$ interchange
$`e_a,e_a^*`$ with factors $`p_a,1/\overline{p_a}`$, respectively, for
$`a<\rho`$. In the real open-cell domain the normalized tensor is

```math
\mathcal T(p,\gamma_0)=
 \frac{\sqrt{c_G}\,(\sqrt{|p_\rho|^2-1})^{k-1}}{d_v}
 \prod_{a<\rho}|p_a|^{k+1+2(\rho-a-1)}\,T(w_p\gamma_0).
```

The formal square root is the nonnegative real square root. For the top
form $`J_n(p,q)`$ one uses $`p_\rho=q_\rho=h(z,\gamma_0z)`$, with the
Hermitian convention of the frame, and pairs
$`\langle\mathcal T(p,\gamma_0),\mathcal T(q,\gamma_0)\rangle`$.
This explains why the top form on such tuples is positive semidefinite.

Apply Liu 29.17 with the box radius $`R_b`$, exponent $`k-(3n+6)`$
and $`f\ge4000n`$. The real size inequalities come from the datum.
The coefficient hypothesis is the $`d_v^2/D_v`$ identity above.
The two remaining numerical inputs are

```math
D_v\Theta\le b^{4r^2},\qquad
 D_v\,\operatorname{vol}_{dg}\{g:\|g\|_{\rm op}\le T\}
     \le T^{9r^2}b^{99r^2}\quad(T\ge1).
```

For the first, $`{\rm vol}U(k)/{\rm vol}U(r)\le b^{r^2}`$ by the product
of sphere areas, and the exponent of $`\pi`$ is at most $`r^2`$.
Together with $`D_v\le b^{2r^2}`$ these give the bound.
The second follows by the same coefficient-integral bound above,
bounding $`(2/\|g\|)^p`$ below by $`(2/T)^p`$ on the ball.
The theorem supplies bottom bound $`|J_0(p,q)|\le(1+b^{-10})/D_v`$
and its recursive Fourier bounds. In the latter, retain the head weight
with support threshold $`b^{60n^2}`$ and exponent $`n^6`$, and the
frequency bound $`\Theta b^{2000n^9}|\xi|^{-(k-n^7)}\min(1,|\xi|^{-1})^6`$
at nonzero $`\xi`$. These give the form used by the global sieve.
The real open-cell pairing estimate also uses $`c_G`$: with frame bound
$`R_0`$ and real Gram discriminant $`\mathfrak g>0`$, the declared squared
pairing bound is

```math
\left(\frac{R_0^{9n}}{\mathfrak g}\right)^{10^5 n^4}
 \frac{d_v^2}{D_v c_G(\mathfrak g/2)^{k-1}} .
```

This is the bound with the large support factor retained. The open-cell
and remaining-orbit arguments use it under their own frame and positivity
conditions. [Orbital definitions][orbital], [size hypotheses][sizes],
[ball volume][ball], [local theorem and proof][bands], [Liu 29.17][liu29],
[open-cell pairing bound][openpair].

## Passage to Steps 26 and 16

For either side form the tensor product $`F(y)=\bigotimes_v F_v(y_v)`$,
with all local factors on that side. For a rational $`\gamma`$ and coordinate
tuples $`i,j`$, the kernel entry is

```math
\mathcal K^{\rm side}_{\gamma}(y)_{ij}=
     \prod_v F^{\rm side}_{v,i_v}(y_v)
         \overline{F^{\rm side}_{v,j_v}(\gamma_v^{-1}y_v)}.
```

The adjoint is obtained by reversing the two arguments; the covariance
of each slot follows from the local transformation law with conjugation
in the second factor. For $`\gamma=1`$ the quotient integral of the full
kernel is the tensor product of the local identity Gram matrices. In
Step 26, unfolding a class cutoff introduces the common $`U`$-covolume
$`\nu`$; the raw identity block is $`\nu`$ times that Gram matrix.
The full-to-cut estimate requires more than the local $`L^2`$ tail:
the weighted sum over all terms uses the majorant, packing and class
cutoffs. Its bound in the pinned result is $`\nu b^{-k^3 f}/2`$ for
the sum of norms of the kernel differences for a fixed source class
and residue element. The terms and cutoffs are the global data in that
statement. The full right reproduction is also used in constructing the
target Poincaré series. [Product kernel][global], [identity block][identity],
[global cut comparison][globalcut], [projector use][projector].

For Step 16 let $`d=\prod_v d_v,\ D=\prod_v D_v`$ and let $`n_X`$ count
source classes. Then

```math
D_X=n_Xd,\qquad D_{\rm id}=|\bar R|D_X,\qquad
 D_{\rm main}=\frac{D_X^2}{D\,{\rm mass}_r}.
```

The dimension supplied by the target comparison uses the same $`D`$.
For the logarithmic comparison, sort $`\varsigma_i(v)`$ in decreasing
order. For each $`l<k-1`$, the differences with $`i<l`$ are $`l-i`$
and their product $`l!`$ cancels the corresponding denominator.
The remaining terms give

```math
\log D=\sum_v\sum_{l=k-1}^{r-1}
       \biggl(\sum_{i<l}\log(\varsigma_i(v)-\varsigma_l(v))-\log l!\biggr).
```

Writing $`m=r-k+1`$, $`W_v`$ for the admissible weights and $`x_{\rm data}`$
for the size parameter of Step 02, the sum after adding
$`f\sum_{l=k-1}^{r-1}\log l!`$ lies between
$`\sum_v m(k-1)\log W_v`$ and
$`\sum_v mr(\log W_v+1/x_{\rm data})`$.
For each $`l`$ the lower bound keeps the first $`k-1`$ terms with
difference at least $`W_v`$, with nonnegative logarithms on the rest.
The upper bound uses the uniform size bound on each of the at most $`r`$
differences. These are the precise degree inputs to the mass comparison.
In the sieve the bottom forms contribute $`\prod_v(1+b^{-10})/D_v`$.
Step 16 still needs the class and mass calculation, the global bounds on
the remaining amplitudes and the ensuing trace argument. [Degree product and bounds][degreebounds],
[global dimensions][global], [sieve consumer][sieve].

## Worked normalization

In a scalar model take $`D_v=3,\ d_v=9,\ \|W_x\|_2^2=4`$. The period is
$`P_x=12`$. The multiplier is $`3/2`$, the squared norm of $`F`$ is 9,
and the Schur constant for the empty word is 3. Using $`1/P_x`$ for the
multiplier gives squared norm $`1/36`$. Omitting $`D_v`$ under the square
root gives squared norm 3, so the full Gram trace fails in either case.
For the phase, a one-dimensional character on the fourth roots of unity
distinguishes the reproducing factor $`\overline{c_\ell(g)}`$ from
$`c_\ell(g)`$: the former leaves the character and the latter averages
its square to zero. For the real frame with $`\rho=1,\ N=9,\ \kappa_v=-2`$,
the scales are $`-2/3,\ 1/3`$ on $`e_0,z`$. The entry ratio is $`-1/2`$.
Taking the absolute value of $`\kappa_v`$ changes the sign of this ratio.
The [arithmetic controls](../calculations/reading/check_milestone_15_real_bessel.py) exercise these
differences, the cutoff endpoints and the two dimension factors.

[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L218-L230
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L237-L301
[haar]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Haar/CayleyChart.lean#L347-L379
[quot]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/Bessel/Basic.lean#L616-L668
[graph]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Average.lean#L64-L122
[unfold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L104-L126
[degree]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/DiscreteSeries/FlenstedJensen/Defs.lean#L107-L201
[degreebound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L152-L217
[type]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L82-L150
[typed]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L58-L84
[dim]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L153-L202
[avg]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Average.lean#L139-L155
[cov]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L517-L608
[convolve]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L609-L652
[repro]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L305-L326
[norm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L685-L763
[stat]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/LargeFunction.lean#L388-L448
[cutoff]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L212-L279
[cut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L411-L461
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Orthonormality.lean#L68-L128
[tail]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L281-L321
[decay]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L338-L396
[schur]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/SchurBound.lean#L153-L320
[orbital]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Basic.lean#L838-L949
[sizes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/FillingData.lean#L255-L303
[ball]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/CutTailBound.lean#L104-L122
[bands]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Frames/RealBandLimits.lean#L688-L752
[openpair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/OpenCellBound.lean#L695-L722
[global]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L454-L491
[identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L912-L948
[globalcut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/AmplitudeSums.lean#L602-L618
[projector]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/PoincareSeries.lean#L461-L489
[degreebounds]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L236-L302
[sieve]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/MainTerm/GlobalSieve.lean#L1163-L1180
[liu44]: https://hexagonmath.org/pdf/2611.01236v1#page=164
[liu45]: https://hexagonmath.org/pdf/2611.01236v1#page=165
[liu415]: https://hexagonmath.org/pdf/2611.01236v1#page=174
[liu29]: https://hexagonmath.org/pdf/2611.01236v1#page=246
