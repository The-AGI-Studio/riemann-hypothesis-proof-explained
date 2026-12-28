# The phase, principal level and mass in the Bessel comparison

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The Bessel functions are already normalized at each infinite place. We now
identify the character by which a rational unipotent translates those
functions, compute the volume gained in unfolding, and compare the two
second-moment scales. Use one datum of [milestone 02][datum] and the full and
cut functions of the [real Bessel chapter][real] throughout. The two moments
below are the normalizing quantities used in Steps 26 and 16. The estimates
of the sums they normalize require the remaining orbit and trace arguments.

## The hypotheses used below

Let $`E/E^+`$ be the CM extension, $`f=[E^+:\mathbb Q]`$, and $`R_E`$ its
absolute root discriminant, so $`|D_E|=R_E^{2f}`$. The rank of the definite
middle space $`X_0`$ is $`k`$. The ambient rank is $`r=k+2\rho+1`$, the frame
has $`n=\rho+1`$ entries, and $`m=2n=r-k+1`$. Use $`p_0,p_1`$ for the
principal primes, $`M=p_0p_1`$, and $`N=\pi_N\bar\pi_N`$ for the other
prime level. A chosen place of $`E`$ above either $`p_i`$ is one of the two
places over the corresponding place of $`E^+`$.

| Input | Hypothesis here | Use in the argument |
| --- | --- | --- |
| Field and finite lattice | $`5040\mid q_1`$. In the standard local lattice calculation the CM extension is split or unramified quadratic, including at 2. Use the graded lattice with distinguished pair described below. [Field][fields] · [Liu B.31][siegel] | Integral Heisenberg coordinates, hyperbolic local models and transitivity on standard norm-one summands. |
| Additive characters and approximation | The standard adelic character is trivial on diagonally embedded $`E`$. Its infinite factor at $`z`$ is $`\prod_v e^{-2\pi i\,2\operatorname{Re}z_v}`$. The different $`(\varpi)`$ gives the self-dual character $`x\mapsto\psi_f(-x/\varpi)`$ on the integral finite adeles. Rational points are dense in the finite adeles of the unipotent radical. [Phase][phase] · [Character][char] · [Liu 25.2–3][liu25] | The inverse finite phase, triviality on the level, existence of rational lifts. |
| Finite and real integration | The local integral Eichler translations of Liu 25.3 realize the free entries and the skew central lattice in each row, after the later rows have been fixed. Use the real Lebesgue-coordinate Haar of the Bessel chapter. For the embedded integrals the complex integer lattice has covolume $`V_f^{-1}`$ and the imaginary parts of the skew integers have covolume $`\vert D_E\vert ^{1/4}`$. [Local translations][liu25] · [Row and skew lattices][cut] | The explicit volume and the common scalar in the raw block. |
| Compact and discrete-series data | Use the fitted finite frame and the signed real frame. The Weyl product for the local degree uses the actual half differences of the doubled parameters. The column representation has one-row Schur degree $`a_v`$, with $`0\le a_v\le a=xb`$. [Real Bessel chapter][real] · [Dimensions and degree][degree] | Equality of the source dimension and $`n_Xd`$, and the degree factors in the ratio. |
| One-vector Siegel–Weil | Use the convergent one-vector formula for a standard positive definite hermitian space of rank $`j+1\ge3`$, the class sum with $`1/\#\mathrm{Aut}`$, and the self-dual vector and codifferent-frequency measures. Use the normalized finite density estimate with $`8f\le2^u,\ j\ge4u+12`$. [Liu B.30–31][siegel] · [One-vector identity and density bound][mass] | Telescoping mass ratios and the frame means. |

Milestone 02 gives $`f\le x^{12}`$, $`x^{10}\le|\varpi|_v\le x^{12}`$, and the
split prime windows. Here $`5040=16\cdot9\cdot5\cdot7`$ divides $`q_1`$:
$`16,5,7`$ come from $`q_0`$, and $`9`$ from $`3l_0`$. Take $`u=\rho`$ in
the density bound. The inequalities $`m\ge\sqrt x`$, $`m\le2\sqrt x`$ and
$`r\ge x^5`$ give $`\rho\ge\sqrt x/2-1`$ and $`k\ge x^5-2\sqrt x+1`$.
Thus $`k\ge4\rho+12`$ from the same rank interval. For $`x\ge2^{18}`$,
$`\log 8+12\log x\le(\sqrt x/2-1)\log 2`$. It holds at the endpoint,
and the derivative of the right side is greater on this interval. This
gives $`8f\le2^\rho`$ from the field construction. [Milestone 02][datum] ·
[Mass-ratio hypotheses][frame].

## The finite level and the inverse phase

Let $`K`$ preserve the ambient lattice, $`J=K(M)`$ be the kernel of reduction
at the chosen places, $`H=U(X_0)`$, $`U`$ the unipotent radical with the
given frame, and $`R=UH`$. The principal level in $`H`$ is $`K_0=H\cap J`$.
At a split pair the equation of the unitary group determines the other
matrix from the chosen matrix by taking its inverse transpose in dual
coordinates. Equivalently it takes the inverse adjoint with the lattice
Gram identifications. An invertible matrix modulo the chosen prime lifts
to an integral invertible matrix. Its inverse adjoint lifts the other
component. This proves surjectivity at the chosen places. It also proves
that the kernel imposes identity at both places. The two sets of places
are disjoint and $`M`$ is a unit at all remaining places. Thus for elements
of $`J`$, the entries of the lattice-basis matrix minus the identity are
divisible by $`M`$.

For $`u\in U`$, let $`\sigma(u)`$ be the sum of its first superdiagonal on
the frame $`e_0,\ldots,e_{\rho-1},z`$. The block on that frame is upper
unitriangular, so each first superdiagonal entry adds under multiplication.
In particular $`\psi_U(u_f)=\psi_f(-\sigma(u_f)/(M\varpi))`$ is a
character. A class representative $`h_c\in H(\mathbb A_f)`$ fixes every
frame vector. The lattice basis agrees there with the frame basis. Hence
if $`u_f\in U\cap h_cJh_c^{-1}`$, the frame-root entries divided by $`M`$
are integral. The self-dual character is trivial on integral inputs,
and $`\psi_U(u_f)=1`$.

At $`v`$, the signed scale is $`\kappa_v=M\Phi_v(\varpi)/(2\pi i)`$.
Passing to the scaled frame divides each first superdiagonal entry by
$`\kappa_v`$ since the ratio of adjacent basis scales is
$`s_{v,a+1}/s_{v,a}=\kappa_v^{-1}`$. This includes the last adjacent
pair, whose last vector is $`z`$ and has scale $`1/\sqrt N`$.
For $`t=-\sigma(u)/(M\varpi)`$, the normalized sum at $`v`$ is
$`c_v=-2\pi i\Phi_v(t)`$, so

```math
c_v-\overline{c_v}=-2\pi i\,2\operatorname{Re}\Phi_v(t).
```

The product of the waves is the infinite factor of the standard character
at $`t`$. For $`u\in U(E)`$, the diagonal product formula therefore gives

```math
\prod_v \exp(c_v-\overline{c_v})=\psi_U(u_f)^{-1}.
```

The proof of Liu 25.2(b) and the pinned declaration give this inverse.
The equality displayed before that proof prints $`\psi_U`$ in this place.
Both the full and cut Bessel vectors transform by the inverse. In a kernel
$`W_i(y)\overline{W_j(\gamma^{-1}y)}`$ the second slot is conjugated.
This locates which scalar changes when one moves the first slot by $`u`$.
[Split level][both] · [Phase][phase] · [Liu 25.2][liu25].

The same level gives the rational lifts. For a fixed class $`c`$, the
intersection $`U(\mathbb A_f)\cap h_cJh_c^{-1}`$ is open in the finite
unipotent group. If $`x_f`$ is an integral unipotent lift, first conjugate
it to $`h_c x_f h_c^{-1}`$ and approximate that point in its class-level
coset by a rational unipotent. After conjugation back the approximation
has the intended reduction. Its character agrees with that of the lift
because $`h_c`$ fixes the frame and the difference lies in the class level. For a lift
in $`R`$ write $`h_c k_s=u_f h_f`$, and write $`h_f=\eta h_d a`$, with
$`\eta\in H(E)`$ and $`a\in K_0`$. Approximate $`u_f`$ by $`u\in U(E)`$
in its coset modulo $`U(\mathbb A_f)\cap\eta h_d J(\eta h_d)^{-1}`$.
Then $`u\eta\in h_c k_s J h_d^{-1}`$. Thus every reduced $`R`$-element
has a rational term out of each class. This uses unipotent approximation
and the definite double coset decomposition. [Rational lifts][approx].

## The reduced groups and the number of classes

Write $`\bar U,\bar H,\bar R_0`$ for the reductions of the integral
parts of $`U,H,R`$. In a chosen split component the blocks of $`U`$ have
sizes $`1,\ldots,1,k+1,1,\ldots,1`$, with $`\rho`$ outer blocks on each
side. The number of entries above the block diagonal is
$`\binom{2\rho}{2}+2\rho(k+1)=\rho(2k+2\rho+1)`$. Choose the entries
arbitrarily and complete the lift at the conjugate place by unitarity.
The middle $`H`$-block reduces to the full $`\mathrm{GL}_k`$ at each
chosen place. Its lifts can be taken to be the identity at $`N`$.
The middle diagonal block distinguishes $`H`$ from $`U`$; projecting to
that block takes the integral part of $`R`$ to the integral part of $`H`$.
Consequently

```math
\#\bar U=M^{f\rho(2k+2\rho+1)},\qquad
 \bar R_0=\bar U\rtimes\bar H,\qquad
 \#\bar R_0=\#\bar U\,\#\bar H.
```

For instance, one chosen $`\mathbb F_5`$ component with $`k=2,\rho=1`$
has seven free entries and $`5^7`$ unipotents. The conjugate component is
determined by this one. [Reduced groups][orders] · [Product][red].

At $`N`$ the lattice calculation is different. In the distinguished
plane use $`v_0=x_{k_0}/\bar\pi_N+z/N,z`$ in place of $`x_{k_0},z`$.
Their Gram block has diagonal $`0,-N`$ and off-diagonal $`-1`$, hence
determinant $`-1`$. Express $`x_{k_0}=\bar\pi_Nv_0-z/\pi_N`$.
For a matrix $`h`$ on $`X_0`$, write $`B=h-I`$. In the new coordinates
the bottom row of the inclusion carries $`-1/\pi_N`$, and the column
of $`v_0`$ carries $`1/\bar\pi_N`$ on the $`X_0`$ side. Integrality
of the ambient matrix minus identity is equivalent to integrality
of $`h`$, divisibility of the distinguished row of $`B`$ by $`\pi_N`$,
and divisibility of its distinguished column by $`\bar\pi_N`$. The
corner is divided by $`N`$. To see sufficiency, the row condition also
holds for $`h^{-1}`$, since the residue row fixed by $`h`$ is fixed by
its inverse. Taking adjoints gives the column condition at the opposite
place. One of $`\pi_N,\bar\pi_N`$ is a unit at each place, so the two
conditions supply the corner. For necessity, the bottom row in the new
basis gives the row divisibility, and multiplying the inclusion and
its inverse on the middle block gives integrality in the old basis
using the unit at each place. The unimodular Gram then supplies the
integral inverse. [Basis][basis] · [Middle calculation][middle].

The nonzero row vectors over $`\mathbb F_N`$ are one orbit, of size
$`N^k-1`$. There are $`f`$ places dividing $`\pi_N`$. Thus the index of
the larger-lattice stabilizer in the standard middle stabilizer is
$`(N^k-1)^f`$. The kernel of subsequent principal reduction has index
$`\#\bar H`$ in that larger-lattice stabilizer. The refined $`H`$-level
is free: if an integral-conjugated rational unitary matrix reduces to
one at all $`f`$ chosen places above $`p_i`$, its trace minus $`k`$ is an
algebraic integer divisible there. If nonzero its norm is at least
$`p_i^f`$, but every archimedean absolute value is at most $`2k`$, giving
at most $`(2k)^{2f}<p_i^f`$. Trace $`k`$ forces every eigenvalue of a
unitary matrix to be one, and unitarity gives diagonalizability. Now a
standard class with automorphism group $`A`$ contributes the level index
divided by $`\#A`$ refined classes: $`A`$ acts freely on the finite
coset set. Summing over standard classes gives

```math
n_X=\#\bar H\,(N^k-1)^f\operatorname{mass}_k .
```

At reduction $`1`$ a rational $`R`$-term has its $`H`$-part in this
free class relation. Hence $`c=d`$ and the $`H`$-part is one. The term
is in $`U_c=U(E)\cap h_cJh_c^{-1}`$. [Class count][index] ·
[Identity terms and freeness][approx].

## The common covolume

In row $`a`$ of the unipotent radical there are $`q_a=2(\rho-1-a)+k+1`$
free complex coordinates and the imaginary part at $`(e_a,e_a^*)`$.
Their product of real Lebesgue measures is the fixed real Haar.
In the order from the last row to the first, a level element with
later rows fixed translates the current row by its lattice. Once the
free entries of the row are fixed, the imaginary last coordinate is
translated by the skew lattice. The integral Eichler translations
supply the converse, so successive fundamental domains are a
fundamental domain for the right lattice action. Inverting it gives a
left fundamental domain with the same volume, since $`U`$ is unimodular.
[Row and skew lattices][cut] · [Liu 25.3–4][liu178].

For the finite class basis the moving middle block has determinant
$`\det(h_c)/\bar\pi_N`$. The determinant of $`h_c`$ has finite adelic
modulus one: at a split pair the two absolute values cancel, and at a
nonsplit place its local norm is one. The inverse Haar modulus of the
middle block is $`N^{-f}`$. For a free entry in column $`j`$ the real
scale is $`Ms_{v,j}/s_{v,a}`$. Multiply squared scale moduli over
the free columns. Each $`e_b,e_b^*`$ pair cancels and the $`X_0`$
scales are one. The $`z`$ column contributes $`N^{-f}`$, exactly the
inverse Haar modulus just found. With $`V_f=(2/R_E)^f`$ the free
lattice volume is thus

```math
\left(V_f^{-1}\prod_v M^2/s_{v,a}^2\right)^{q_a}.
```

The imaginary entry scales by $`M/s_{v,a}^2`$, so its volume is
$`|D_E|^{1/4}\prod_v M/s_{v,a}^2`$. Multiply the two volumes over
$`0\le a<\rho`$. The free count is $`q=\sum_a q_a=\rho(\rho+k)`$,
and $`q_a+1=k+2(\rho-a)`$. Put
$`\Lambda=\prod_v\prod_{a=0}^{\rho}(s_{v,a}^2)^{k+2(\rho-a)}`$.
Its last factor at each place is $`N^{-k}`$. We obtain

```math
\nu=\frac{M^{f(2q+\rho)}V_f^{-q}|D_E|^{\rho/4}}{N^{kf}\Lambda}>0.
```

If $`\sum_{u\in U_c}\beta_c(uy)=1`$, integrate over a left fundamental
domain and unfold the translates. This gives $`\int_{U_\infty}\beta_c(uy)\,du=\nu`$
for every $`c,y`$. At $`s=1`$ the full subgroup contribution is then
$`\nu I`$, from the phase cancellation and the local full Gram identities.
At a general reduced $`R`$-element the one contributing column class is
unique: if two terms start at the same class and have the same reduction,
inverting one and composing reduces to the just-proved identity case.
Inversion gives the inverse permutation of columns. The translating
matrix $`M_\gamma`$ is unitary by the Bessel covariance. Its raw block
is $`\nu M_\gamma`$. In the standard operator convention divide by $`\nu`$
and take entrywise conjugation. This computation uses the full Gram.
The passage to sums over all terms and the comparison with the cut
belong to the next argument. [Covolume][nu] · [Cutoff integral][cut] ·
[Full subgroup blocks][blocks] · [Step 26][step26].

## The mass ratio and the degree cancellation

In the genus of the standard definite lattice of rank $`j+1`$, count
vectors of norm one with weight $`1/\#\mathrm{Aut}`$. Such a vector
splits off its standard unit line. Its orthogonal complement is in the
standard genus in rank $`j`$, by the local unimodular lattice statement.
Conversely each lattice in that genus, with a standard line adjoined
and its basis vector marked, is a pair of the required kind. Automorphisms
of a marked pair are precisely those of the complement. The weighted
count of pairs is $`\operatorname{mass}_j`$.

For the one-vector Siegel–Weil specialization use the indicator of the
standard integral finite lattice, and take the Fourier coefficient at
norm $`1`$ in the self-adjoint variable with kernel
$`\psi_f(z(\langle y,y\rangle-1)/2)`$. The archimedean fibre contributes
$`\pi^{j+1}/j!`$ per place and the frequency measure contributes
$`|D_E|^{1/4}`$. The finite norm density is $`V_f^{j+1}\xi_j`$, where the
unramified local Gauss-tail estimate of the named input gives
$`|\xi_j-1|\le2^{-u-1}`$ in the stated rank range. This estimate includes
the integral pairing at 2. The weighted count consequently satisfies

```math
\operatorname{mass}_j
  =\operatorname{mass}_{j+1}\,|D_E|^{1/4}
    \left(\frac{\pi^{j+1}}{j!}\right)^f V_f^{j+1}\xi_j.
```

All other factors are positive, so $`\xi_j>0`$. Substituting $`V_f=(2/R_E)^f`$
and bounding $`|\log\xi_j|\le2|\xi_j-1|`$ on $`[1/2,3/2]`$ yields, with the
source's allowed error $`2/2^\rho`$,

```math
\log\frac{\operatorname{mass}_{j+1}}{\operatorname{mass}_{j}}
   = f\left((j+\tfrac12)\log R_E+\log j!-(j+1)\log(2\pi)\right)+\mu_j,\qquad
 |\mu_j|\le2/2^\rho .
```

For $`j=k,\ldots,r-1`$, the sum $`\mu=\sum_j\mu_j`$ has absolute
value at most $`2(m-1)/2^\rho`$. The term $`4f/N`$ also fits in the
small budget for the frame inequality below. Indeed $`L=\log b\le x^{1/100}`$
from 02, and $`\rho\ge\sqrt x/2-1`$. Thus for sufficiently large $`x`$
one has $`\rho\log2\ge 9L+\log(8(m-1))`$. This makes the mass error at most
$`b^{-9}/4`$. By 02, $`f\le x^{12}\le b`$ and $`N\ge b^{101}`$ in the
same large-$`x`$ regime, so $`4f/N\le b^{-9}/4`$.
Because $`\log(1+b^{-9})\ge b^{-9}/2`$,

```math
|\mu|+4f/N\le\log(1+b^{-9}).
```

The bounds are eventual in the same fixed parameter regime as 02.
The absolute density estimate and its one-vector normalization remain
named inputs. [Liu B.31][siegel] · [Mass identity and density tail][mass] ·
[Error budget][frame].

Let $`d_v`$ be the number of Bessel value coordinates and $`D_v`$ the local
degree. Set $`d=\prod_v d_v,\ D=\prod_v D_v,\ D_X=n_Xd`$.
The two positive moments are $`D_{\rm id}=\#\bar R_0 D_X`$ and
$`D_{\rm main}=D_X^2/(D\operatorname{mass}_r)`$. Substitute the two finite
counts. One $`\#\bar H`$ cancels, giving exactly

```math
\frac{D_{\rm main}}{D_{\rm id}}
 =\frac{d(N^k-1)^f\operatorname{mass}_k}
        {D\,\operatorname{mass}_r\,M^{f\rho(2k+2\rho+1)}} .
```

The first $`k-1`$ entries of the undoubled parameter have consecutive
differences. Their column products in Weyl's formula are $`l!`$, so
the remaining $`m`$ columns $`k-1\le l<r`$ give

```math
\log D + f\sum_{k-1\le l<r}\log l!
 =\sum_v\sum_{k-1\le l<r}\sum_{i<l}\log(\varsigma_i(v)-\varsigma_l(v)).
```

The $`k-1`$ mixed differences in each such column are at least $`W_v`$,
the base weight $`b`$ or $`xb/x_1`$ of 02. All other differences are
positive integers. All differences in these columns are at most
$`W_v+m\Delta+k`$. Since $`m\Delta+k\le x^{41}`$ and $`W_v\ge x^{42}`$
for sufficiently large $`x`$, their logarithms are at most
$`\log W_v+1/x`$. If $`S=\sum_v\log W_v`$, the right side is $`mkS+\eta`$,
and the lower and upper counts give

```math
-mS\le\eta\le m(m-1)S+fmr/x,\qquad 0\le S\le fL.
```

The dimension $`d_v`$ equals $`\binom{k+a_v-1}{a_v}`$ by the monomial count.
Thus $`d_v\le(k+a)^k`$. From 02, $`k\le3x^5,\ a=xb`$, and
$`(k+a)k\le12x^6b\le b^{5/4}`$; also $`1\le(k-1)!\le k^k`$.
This gives $`1\le d((k-1)!)^f\le b^{5kf/4}`$ and $`d\le b^{2kf}`$.
[Degree product][degree] · [Weights and size windows][datum] · [Moment definitions][moments].

Put $`U_N=(m/f)S+(m-1)\log(MR_E/(2\pi))-\tfrac{15}2L`$, the level
window of 02. Write $`f\log(N^k-1)=fk U_N+\theta_1-\theta_2`$, with
$`0\le\theta_1\le fk\sqrt L`$ and
$`0\le\theta_2=f\log(N^k/(N^k-1))\le2f/N`$.
Here the latter bound follows from $`\log(1+t)\le t`$ at
$`t=1/(N^k-1)`$. In the log ratio the $`W_v`$ contribution $`mkS`$
cancels. The factorial intervals differ by $`l=k-1`$, leaving
$`f\log((k-1)!)`$. The $`m-1`$ mass terms have mean index $`k+\rho`$.
Insert this mean and $`m-1=2\rho+1`$ for the remaining powers:

```math
\log\frac{D_{\rm main}}{D_{\rm id}}
 =fk(\log M-\tfrac{15}2L)+\log(d((k-1)!)^f)+\mathcal E ,
```

```math
\mathcal E=-f(m-1)\left(\rho\log(MR_E/(2\pi))+
                   \log(\sqrt{R_E}/(2\pi))\right)
                 -\eta+\theta_1-\theta_2-\mu .
```

With $`M\le b^{22}`$, $`1\le R_E\le b`$ and $`L`$ large, the absolute
value of the first term is at most $`23fm^2L/2`$.
The degree error is at most $`fm^2L+fmr/x`$, and
$`\theta_2+|\mu|\le1`$ by the preceding budget. Using $`m\le2\sqrt x`$,
$`r\le3x^5`$, we get

```math
|\mathcal E|/f\le50xL+6x^{9/2}+k\sqrt L+1.
```

Since $`k\ge x^5/2`$, the first, second and fourth terms here are each
at most $`kL/200`$ for large $`x`$; the second uses
$`\sqrt x\,L\ge2400`$. The third is at most $`kL/100`$ for $`L\ge10^4`$.
This proves the author bound $`kfL/40`$. In the pinned formal envelope
the error is $`kfL/4`$. With $`M\ge b^{19}`$, the latter gives a
lower log bound $`(19-15/2-1/4)kfL\ge11kfL`$, and the upper bound
$`kf(\log M+(-15/2+5/4+1/4)L)=kf(\log M-6L)`$.
Thus the bounds actually used are

```math
b^{11kf}\le D_{\rm main}/D_{\rm id}\le (M/b^6)^{kf}.
```

The sharper author calculation uses the supplied prime interval
$`M\ge b^{20}`$. Its corresponding exponents are $`499/40`$ below
and $`-249/40`$ relative to $`M^{kf}`$ above.
[Level selection][level-window] · [Pinned ratio bounds][ratio] · [Liu 25.7(b)][liu183].

## Frame means and the remaining admissibility bounds

Write

```math
s_{\ell,v}=\frac{(2\pi)^\ell}{|\varpi|_v^{\ell-1/2}(\ell-1)!},\qquad
 F_v=N^k\prod_{\ell=k+1}^r s_{\ell,v},\qquad
 C_v=F_v N^k d_v^2/(s_{k,v}D_v).
```

These sphere factors use $`2/|\varpi|_v`$ times Lebesgue measure on each
complex vector coordinate and $`|\varpi|_v^{-1/2}`$ times Lebesgue measure
on its real norm coordinate. Integrate in the radial variable
$`\alpha=|y|^2`$: Lebesgue measure contributes
$`\pi^\ell\alpha^{\ell-1}/(\ell-1)!\,d\alpha`$, giving the displayed
factor at $`\alpha=1`$. The product $`\prod_v|\varpi|_v=R_E^f`$, so
the product of the sphere factors at $`\ell=j+1`$ is the inverse of the
main term of the adjacent mass ratio, multiplicatively. The mass errors
telescope and the two index corrections cost $`2\theta_2\le4f/N`$.
With $`Q=N^{kf}`$, $`z_0=(1-N^{-k})^f`$ and $`F=\prod_v F_v`$, this gives

```math
F\le (1+b^{-9})z_0^2 Q\,\operatorname{mass}_k/\operatorname{mass}_r .
```

The two frame sums are $`\#\bar H\, n_X Fd^2/D`$ and
$`(\#\bar H)^2\operatorname{mass}_k QFd^2/D`$; in the second the
$`s_{k,v}`$ cancel. Since $`n_X=\#\bar H\,z_0 Q\operatorname{mass}_k`$,
the second sum is at most $`(1+b^{-9})D_{\rm main}`$, and the first
has an additional factor $`z_0\le1`$.
[Sphere and frame masses][frame] · [Frame sums][means].

For the scaled Siegel inequality, use
$`c_G=(\operatorname{vol}U(k)/\operatorname{vol}U(r))\,2\pi^k/(k-1)!`$
and $`c_S=(\pi^k/((k-1)!N^k))^f|D_E|^{1/4}V_f^k`$.
The compact volume product supplies $`2\pi^\ell/(\ell-1)!`$ at
rank $`\ell`$. Cancelling it against the sphere mass leaves
$`2^{\ell-1}/|\varpi|_v^{\ell-1/2}`$ at each $`v,\ell`$.
Their root-discriminant powers then give

```math
F\,c_G^f |D_E|^{\rho/2}=c_S Q^2 V_f^{n+2q}.
```

For example the exponent of $`R_E`$ per place on the left is
$`-\sum_{\ell=k+1}^r(\ell-\tfrac12)+\rho=-(2\rho+1)(k+n-\tfrac12)+\rho`$.
On the right it is $`1/2-k-n-2q`$, the same number.
After removing the $`\pi^k/(k-1)!`$ factor per place, the power of
$`2`$ on the left is $`1+\sum_{\ell=k+1}^r(\ell-1)=k+n+2q`$,
which is the power supplied on the right by $`V_f^{k+n+2q}`$.
Use $`\nu\Lambda=\#\bar U\,Q^{-1}V_f^{-q}|D_E|^{\rho/4}`$.
Then multiplying the first frame sum by
$`D c_G^f V_f^{-n}(\nu\Lambda/d)^2`$ gives exactly
$`\#\bar R_0\,\#\bar U\,n_X c_S`$. Thus the scaled constant is bounded by

```math
(1+b^{-9})D_{\rm main}D c_G^f V_f^{-n}(\nu\Lambda/d)^2.
```

The square comes from the raw two-kernel moment. The covolume cancels only
after the moment is expressed in the normalized operator convention.
[Scaled Siegel inequality][scale-siegel] · [Liu 25.7(c)][liu184].

| Admissibility condition | Why it holds | Consumer |
| --- | --- | --- |
| Source level and surjective reduction | $`K_0=H\cap J`$ by the fitted finite frame. The split lifts above give each residue family. | Finite block indexing and source-class dimension. |
| Pointwise different and signed scale | $`x^{10}\le\vert \varpi\vert _v\le x^{12}\le b`$, $`b^{20}\le M\le b^{22}`$. Therefore $`1\le\vert \kappa_v\vert \le b^{23}`$. | Real measures and packing. |
| Prime level and index | $`\log N\le30mL=60nL`$ by 02. At $`N`$, $`N^k-1\ge N^k/b`$ since $`N,b\ge2`$. | Admissibility and class-sum inputs. |
| Number of coordinates and both moment comparisons | $`d\le b^{2kf}`$ and the two proved endpoints apply to the same positive moments. | Steps 26 and 16. |
| Scaled Siegel bound and the two frame sums | The displayed factor $`1+b^{-9}`$ is paid by the joint mass and index budget. | Open-cell mean estimate. |

These are the conditions of [the filling admissibility declaration][standing].
The fitted real function hypotheses and finite-frame hypotheses enter as
specified in the construction. The bounds on the cut-to-full error and the
actual normalized second moment still require the later estimates.

## Worked checks and the two moment uses

For a phase check alone use $`E=\mathbb Q(i),\ \varpi=2i,\ M=5`$
and a root sum $`\sigma=-2i`$. The additive argument is $`1/5`$.
There is one complex place, so the real wave is $`e^{-4\pi i/5}`$.
The two split places at $`5`$ each give $`e^{2\pi i/5}`$ in the finite
character, and elsewhere the argument is integral for this character.
Their product is one. Reversing the real sign leaves $`e^{8\pi i/5}`$;
omitting one split place leaves $`e^{-2\pi i/5}`$.

For a volume check take one abstract row with $`f=k=\rho=1`$, $`M=5`$,
$`N=3`$, $`s_0^2=4`$, $`s_z^2=1/3`$, $`V_f=1/2`$ and skew lattice
covolume $`2`$. The class determinant cancels the $`z`$-factor. The
two free coordinates give $`(25/2)^2=625/4`$, and the imaginary
coordinate gives $`5/2`$, so $`\nu=3125/8`$.
The formula gives the same result with $`q=2`$ and $`\Lambda=64/3`$.
A two-coordinate raw identity block has squared norm $`2(3125/8)^2`$.
Its normalized squared norm is 2. Omitting the volume division
fails this identity. The examples test normalization in their stated
domains. The phase and row examples use different data. [Arithmetic controls][checker].

Step 26 uses the upper endpoint on the one-prime agreement set. The
two conjugate sets above $`p_i`$ give meeting norm at least
$`p_i^{2f}\ge(M/b)^f`$ because $`p_0/p_1`$ and its inverse are at most
$`b`$. The normalized same-link cost is therefore at most

```math
(b^{2f}/\mathrm{meeting\ norm})^k D_{\rm main}
 \le (b^3/M)^{kf}(M/b^6)^{kf}D_{\rm id}=b^{-3kf}D_{\rm id}.
```

For the fitted Petersson normalization a raw amplitude also carries
the finite volume $`\operatorname{vol}(J)`$, giving the factor
$`(\operatorname{vol}(J)\nu)^{-1/2}`$ on the Poincaré map.
The later orbit and cut estimates are needed for the full defect.
The lower endpoint gives $`D_{\rm id}\le b^{-11kf}D_{\rm main}`$
where Step 16's fixer estimates absorb terms proportional to $`D_{\rm id}`$.
Step 16 also uses the same $`D,\operatorname{mass}_r`$ from the
target dimension bound. Its eventual total $`1+9b^{-4}`$ and two-prime loss
still take the remaining orbit, open-cell and bad-type inputs.
[Step 26][step26] · [Step 16][step16] · [Target comparison][target].

[datum]: milestone-02-field-places-levels.md
[real]: milestone-15-real-bessel-construction.md
[target]: milestone-15-target-comparison.md
[step26]: b-amplitude-identity-defect.md
[step16]: b-near-isometry-second-moment.md
[checker]: ../calculations/reading/check_milestone_15_phase_level_volume_mass.py
[fields]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L482-L514
[phase]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L237-L301
[char]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L729-L737
[both]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L510-L659
[approx]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/BesselLevelStructure.lean#L818-L949
[orders]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/ReducedGroups.lean#L318-L360
[red]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/ReducedGroups.lean#L537-L626
[basis]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Bessel/Basic.lean#L593-L652
[middle]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Climbing.lean#L389-L468
[index]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L335-L403
[cut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/CutoffIntegral.lean#L645-L745
[nu]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L249-L271
[blocks]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/SquareExpansion.lean#L383-L464
[mass]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/OneVector/SiegelClassSum.lean#L764-L888
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FrameMass.lean#L40-L119
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L604-L722
[degree]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L153-L316
[level-window]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L194-L235
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/Setup.lean#L465-L491
[means]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L405-L527
[scale-siegel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L531-L586
[standing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Spanning/Unfolding/FillingAdmissible.lean#L743-L781
[liu25]: https://hexagonmath.org/pdf/2611.01236v1#page=176
[liu178]: https://hexagonmath.org/pdf/2611.01236v1#page=178
[liu183]: https://hexagonmath.org/pdf/2611.01236v1#page=183
[liu184]: https://hexagonmath.org/pdf/2611.01236v1#page=184
[siegel]: https://hexagonmath.org/pdf/2611.01236v1#page=472
