# The source colength and the lift gauge at the level prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author manuscript, 1 December 2026, Toronto. This chapter reconstructs
the level-prime calculation in Levent Alpöge’s work with Claude, using the
pinned formal text and Vincent Liu’s *The Rhythm of Primes*, version 1. Written
with AI assistance for The Million Dollar AI Studio Ltd. Independent exact-text
review and human mathematical review are open. [Liu, Theorem 19.12][liu]

## Statement

Fix the admissible field and levels of [milestone 02][sizes] and a coefficient
embedding $`\iota_N:\mathbb C\hookrightarrow\mathbb C_N`$, where $`\mathbb C_N`$
is the completed algebraic closure of $`\mathbb Q_N`$. Write
$`R=\{z\in\mathbb C:|\iota_N(z)|_N\le1\}`$ and normalize
$`|N|_N=N^{-1}`$. Use $`r_j=k+j(t+1)=\dim_E X_j`$,
$`f=[E:\mathbb Q]/2`$ and $`p=m/2`$. The letter $`p`$ in this chapter is a
number of glued pairs. Let $`P=\Sigma_N`$ be the reading places, the conjugates
of the places induced by $`\iota_N`$ and the CM type. Let $`S`$ be the places
dividing $`\pi_N`$. At $`w\in P\cap S`$, $`\delta_j`$ is
$`\operatorname{diag}(1,\ldots,1,N)`$, and at $`w\in P\setminus S`$ it is $`1`$.
Its conjugate-side components are determined by unitarity. This is the
change of basis from the standard lattice to $`L_j`$, whose last
coordinate is divisible by $`\pi_N`$ on the reading side. Use
$`M=p_0p_1=\pi_M\bar\pi_M`$ from 02. At the last stage $`Y_m`$ is the
orthogonal complement of the last basis vector in $`X_m`$. Write $`D_X`$ for the
complex dimension of the stage-zero source space, $`U`$ for the source
operator $`U_0`$ in the [glued chain][chain], and $`G_\lambda(F;g)`$ for the largest
absolute value of the read coordinates of $`F(g)`$ after the Weyl action of
$`(g\lambda)^{-1}`$. The matrices in this action are read through the weight
embeddings, which include field conjugation. [Reading places and diagonals][points]

For $`\lambda=1,\delta_0,\delta_0^\vee`$, let $`A(\lambda)`$ be the module of source forms
with $`G_\lambda(F;g)\le1`$ at every finite point $`g`$. Put
$`A_\iota=A(1)`$, $`A^L=A(\delta_0)`$, $`A^\vee=A(\delta_0^\vee)`$ and
$`A'=\{F:U^pF\in A^L\}`$. Write $`\ell`$ for the sum, over all pairs of a
source class and a basis vector, of the tableau degree in the last variable
over the CM type. Then every finite family in $`A_\iota`$ can be moved into
$`A_\iota\cap A'`$ by a square matrix over $`R`$ whose determinant divides
$`N^e`$, where $`e=(p+1)\ell\le mfbD_X`$. For an allowed twist and chain
datum $`\Psi`$, and every ramified source form $`F\in A'`$, its glued
composite restricted to $`Y_m`$ satisfies

```math
G_1(B_{\vartheta,\Psi}F;g)\ \le\ N^{2mfb}
 \qquad\text{for every finite unitary point }g\text{ of }Y_m .
```

Here the gauge on $`Y_m`$ uses its own Weyl module. The direction of the norm
bound corresponds to a valuation lower bound of $`-2mfb`$.
[Finite-family colength][colength-end] · [Composite bound][gauge-end]

## Hypotheses and where they enter

| Condition or quantitative input | Source | Use |
| --- | --- | --- |
| $`N`$ splits completely, $`N\nmid d`$ for $`K=\mathbb Q(\sqrt{-d})`$, $`N=\pi_N\bar\pi_N`$, and $`v_w(N)=1`$ above $`N`$. Each pair has one induced place and one reading place, and one place in $`S`$. The CM embeddings agree on $`K`$. | [02, fixed inputs][fixed] · [02, splitting][split] · [Reading places and diagonals][points] | Gives $`f`$ reading places of residue field $`\mathbb F_N`$, the two diagonals, the quadratic clearing element, and the valuation of the final restriction scalar. |
| The standard definite unitary spaces have a finite class set at the indicated compact open levels. Stage zero has trivial level character. The chosen part of its level is identity modulo the chosen places above $`p_0`$. The level at stage $`j`$, conjugated by $`\delta_j`$, is integral above $`N`$ and mirabolic on $`P`$, meaning that its last column reduces to the last basis vector. The supported mirabolic is contained in the stage level in these coordinates. | [Class evaluation][eval] · [Stage-zero level][free] · [Level comparison][level] · [Liu, Proposition 19.11][liu] | Reduces the lattice tests to class representatives, transports $`U`$, and makes the direct datum commute with the stage-level actions. |
| The numerical input to the freeness criterion is $`p_0>(8r_m)^2`$. The $`f`$ chosen places above $`p_0`$ have norm $`p_0`$, and $`[E:\mathbb Q]=2f`$. | [02, ranks][ranks] · [02, scale][scale] · [02, principal primes][primes] · [02, splitting][split] · [Freeness criterion][free-size] | The criterion asks that the product of the norms exceed $`(2k)^{2f}`$. The bound holds with room at $`k\le r_m`$; free classes give exactly $`D_X`$ class-and-tableau coordinates. |
| The rational unitary group admits simultaneous weak approximation at the places above $`N`$; Weyl gauge is invariant under matched rational left action and under an integral-invertible change of local basis on the right. | [Adapted representatives and gauge][approx] | Allows one representative of each class to test both integral lattices. |
| At stage zero the determinant exponent is zero; only columns of height one occur below rank $`k`$, with at most $`a`$ at each CM embedding. | [Weights and determinant exponent][weights] · [Stage-zero degree][degree] | The Schur action is polynomial and contracts under an integral matrix. Its total tableau degree at each embedding is at most $`a`$. |
| $`m=2p\ge2`$, $`k\ge r/2\ge x^5/2`$, $`x\le k`$, $`a=xb`$, $`2r_m^2\le b`$. The edge characters have weight of magnitude at most $`2b`$ and are unramified above $`N`$. | [02, ranks][ranks] · [02, scale][scale] · [Weight bound and scalar calculation][chain] | The first comparisons bound $`(p+1)\ell`$; the rank cap bounds each Fourier loss. The character and increasing-rank constraints enter through the chain scalar. |
| The allowed weight-zero twist has nontrivial tame components exactly on $`Q`$, disjoint from $`\bar Q`$, with $`q=\prod_{w\in Q}\mathrm Nw`$ prime to $`MN`$. The chain datum has finite support on translates that vanish away from $`Mq`$ and are integral off $`q`$ after multiplication by $`\bar\pi_M`$. Its coefficients are integral away from $`q`$, and the glued tensor is jointly invariant under the stage levels with terminal action $`1`$. The empty-twist size condition in the definition is $`\sum_x\vert \sigma(\Psi(x))\vert \le M^{3fmr_m^2}`$ for every complex automorphism $`\sigma`$. | [Twists][twist] · [Chain datum][datum] · [Plain-tensor invariance][plain] | These conditions give the same projected and original vacua at $`N`$, and justify the integral finite kernel sum after changing the edge data. The numerical empty-twist condition is part of the datum definition. The local sum estimate uses only its integrality and invariance conditions. |
| For a translated vacuum the Schrödinger residue expansion uses the full vacuum projection and the finite additive Fourier mean. The cleared expansion is standard data. The fixed jet scale in the kernel is multiplied by $`s=\pi_M`$. The standard-data gauge multiplier is bounded by $`(\vert \iota_N(s)\vert _N/\vert \iota_N(\bar\delta d)\vert _N)^L`$, where $`L`$ is the number of boxes below full target height over the CM type. | [Fourier expansion][fourier] · [Standard-data estimate][standard] · [Kernel scale][kernel] · [Edge application][edge] | The Fourier denominator accounts for the edge loss. The quotient in the standard-data estimate is at most one, including the zero-box case. |
| At every reading place ramification gives a difference under the corresponding supported unit scalar, as in the glued chain. For these inputs the glued chain of each supported tuple is the direct chain of $`U^pF`$ times a common scalar $`c`$ with $`\vert \iota_N(c)\vert _N\le N^{mfb}`$. | [Glued chain][chain] · [Pinned specialization][chain-source] | Gives one scalar outside the finite sum and the correct initial source form. |
| The integral branching matrix $`J`$ intertwines $`\operatorname{diag}(H,z_\tau)`$ at the top with the smaller Weyl action of $`H`$, times $`\prod_\tau z_\tau^{n_\tau}`$. The integer $`n_\tau`$ is the difference of the sums of the two highest weights. The restriction divides by $`\prod_\tau\tau(\bar\pi_N)^{n_\tau}`$. | [Branch exponent][branch-exp] · [Branching and restriction][branch] · [Gauge calculation][restriction] | Gives equality of the normalized $`Y_m`$ gauge with the norm of the branched $`X_m`$ vector in its top lattice coordinates. |

Here are the size comparisons used in the table. Milestone 02 gives
$`\sqrt x\le m\le2\sqrt x`$, $`r\le3x^5`$, $`k=r+1-m\ge r/2`$ and $`t=5r`$.
Consequently $`x\le k`$ for large $`x`$, and $`p+1\le m`$ gives
$`(p+1)a\le mkb`$. The last rank is
$`r_m=r+1+5mr\le35x^{11/2}`$ for $`x\ge2`$.
The same construction gives $`\log b>x^\varepsilon`$, so for fixed
$`\varepsilon>0`$ and all sufficiently large $`x`$,
$`b>\max(2450x^{11},(280)^2x^{11})`$.
Thus $`2r_m^2\le b`$ and $`(8r_m)^2<b\le b^{10}\le p_0`$.
The principal prime window also gives $`p_0,p_1\le b^{11}`$ and
$`N\ge b^{101}`$ for large $`x`$, hence $`N\nmid M`$ for $`M=p_0p_1`$.
The choice of twist supplies $`N\nmid q`$ separately. These comparisons
hold at the same sufficiently large cutoff after increasing the
threshold in 02. That construction gives $`x_1\ge x`$ and
$`\kappa(\tau)\le b`$ for both types of place. Since
$`(2m+1)r^8\le(4\sqrt x+1)3^8x^{40}\le x^{42}\le b`$ eventually,
$`(j+\tfrac12)\Delta\le b`$ for $`j\le m`$. This gives the
shifted-weight cap $`2b`$ used in the imported scalar bound. [02, ranks][ranks] · [02, scale][scale] ·
[02, principal and last primes][primes]

## Read the lattices on the class coordinates

Let $`D_0`$ be the diagonal point with last entry $`N`$ at every reading
place, and $`D_{\rm c}`$ the one with last entry $`N`$ at $`P\setminus S`$.
Then

```math
\delta_0^\vee=\delta_0D_0^{-1}=D_{\rm c}^{-1}.
```

For a value at $`g`$, changing the base point from $`1`$ to $`\delta_0^\vee`$
applies the Weyl action of $`D_{\rm c}`$ to the vector already read at $`g`$.
Its matrices have integral entries at the weight embeddings. The stage-zero
polynomial Schur action has integral coefficients and no determinant twist.
It therefore contracts the coordinate maximum norm, proving
$`A_\iota\subseteq A^\vee`$. [Three points and the inclusion][colength-a]

Let $`K_{X_0}`$ be the stage-zero level. The class set consists of the
double cosets of the finite adelic unitary group by the rational unitary
group on the left and $`K_{X_0}`$ on the right. Choose a point $`c`$ per class.
Let $`K_N`$ be the subgroup of points that are integral invertible at all
places above $`N`$. Weak approximation supplies a rational left multiplier
$`\gamma`$ with

```math
r_c\delta_0^\vee\in K_N,\qquad
 D_0^{-1}(r_c\delta_0^\vee)D_0\in K_N,\qquad r_c=\gamma c .
```

Indeed $`K_N\cap D_0K_ND_0^{-1}`$ is an open neighborhood of $`1`$ at the
places above $`N`$, so the rational points can meet the open condition
on $`\gamma c\delta_0^\vee`$. Because $`\delta_0=\delta_0^\vee D_0`$, the
second condition is $`D_0^{-1}r_c\delta_0\in K_N`$. For any $`k_0\in K_{X_0}`$, the factor $`\delta_0^{-1}k_0\delta_0\in K_N`$ extends this to
$`r_ck_0\delta_0=D_0 k_N`$ for some $`k_N\in K_N`$. With the dual point,
$`(\delta_0^\vee)^{-1}k_0\delta_0^\vee`$ is also integral invertible: at
$`P`$ this conjugation equals the mirabolic matrix in $`L_0`$ coordinates
conjugated by $`\operatorname{diag}(1,\ldots,1,N)`$. Its last column has
off-corner entries divisible by $`N`$. Its conjugate-side component,
the conjugate inverse transpose, stays integral invertible. Thus
$`r_ck_0\delta_0^\vee\in K_N`$. [Adaptation and covariance][approx] ·
[Level comparison][level] · [Lattice coordinates][colength-diag]

Evaluation at the $`r_c`$ identifies the complex source space with one
copy of its value representation per class. The reason is that the
class stabilizers are trivial, so an arbitrary assignment at these
points extends by rational equivariance and right level invariance.
Fix the tableau basis of each value. For a family of tableaux $`T`$,
write $`u(T)=\sum_{\tau\in\Phi}\#\{\text{last letters of }T_\tau\}`$,
counting occurrences with multiplicity. The weight embedding for each
$`\tau`$ reads the diagonal $`D_0`$ at one place of $`P`$. The diagonal
Schur character is therefore $`N^{u(T)}`$ on coordinate $`T`$.
Right multiplication by $`K_N`$ preserves the gauge because the
integral matrix and its integral inverse both act contractively.
Rational left translation also preserves it because its action on the
value cancels under $`(g\lambda)^{-1}`$. It follows that $`A^\vee`$ evaluates
to $`R^{D_X}`$, while $`A^L`$ evaluates to the image of the diagonal with
entries $`N^{u(T)}`$, once per class. In particular, at the $`L_0`$ base
point the coordinate read from a value $`z_T`$ is $`N^{-u(T)}z_T`$.
[Free evaluation][eval] · [Schur diagonal and gauge][colength-diag]

The determinant exponent of that diagonal is
$`\ell=\sum_{c,T}u(T)`$. The finite-family assertion can also be checked
one coordinate at a time. For a nonempty finite list of vectors, choose
a vector with coordinate of smallest valuation in the coordinate to
be cleared, ignoring zeros. Its coordinate divides the others in
$`R`$. Subtract multiples of that vector to clear the other entries
and then multiply the chosen vector by the required power $`N^{u(T)}`$.
The determinant of this operation is $`N^{u(T)}`$; if the coordinate is
already zero throughout the list, use the identity. The transformations
preserve earlier divisibilities. Their determinants multiply, so the
resulting determinant divides $`N^\ell`$ for a list of any size. The
empty family uses the empty identity matrix. This proves the claimed
colength from $`A^\vee`$ to $`A^L`$ without assuming a discrete value
group for $`R`$. [Finite-family definition and pullback][det] ·
[Coordinate operation][clear]

## The mean degree and the extra colength payment

For each letter $`i`$ let $`\ell_i`$ be its summed degree over the same
classes, tableaux and places. In the tensor of Schur representations
over the CM type the diagonal with $`2`$ in slot $`i`$ has determinant
$`2`$ to the summed degree in that letter. Permuting the coordinate
labels conjugates the action of this diagonal to the action with $`2`$
in any other slot. Thus the determinant is unchanged and all $`\ell_i`$
are equal. This conjugation is in the ambient general linear group of
the polynomial action. It needs no permutation of the class
representatives or of the chosen levels. Summing the degrees over the
$`k`$ letters counts every box once, and the total for each class-and-tableau pair
is at most $`fa`$. Hence

```math
k\ell=\sum_{i=1}^{k}\ell_i\le D_Xfa .
```

For one place and the degree-two monomials in two variables, the basis
$`z_1^2,z_1z_2,z_2^2`$ gives last-letter degrees $`0,1,2`$ and diagonal
$`(1,N,N^2)`$. Its determinant is $`N^3`$ and $`2\cdot3=3\cdot2`$.
[Degree by determinants][colength-a]

To see how $`U`$ acts, use the last coordinate $`e`$ in the $`L_0`$
basis. The local sum is over residue vectors $`y`$ with unit last
coordinate at each reading place. Its representatives are $`D^{-1}K_y`$
with $`D=\operatorname{diag}(1,\ldots,1,N)`$ on $`P`$ and $`K_y`$ integral
invertible and sending $`e`$ to $`y`$ on reduction. A mirabolic matrix
$`a_0`$ becomes integral with last row $`e^{\mathsf T}`$ on reduction
after conjugation $`D a_0D^{-1}`$. Its reduction permutes the allowed
vectors, preserves their last coordinate and hence the coefficient
in the sum, and changes each representative only by a right
mirabolic factor after that permutation. Thus $`U`$ preserves the
mirabolic invariants. An element of the global source level is the
product of its supported mirabolic part in these coordinates and an
away-from-$`N`$ part of the same level. The away part commutes with the
supported operators, so $`U`$ preserves the source level.
[Local operator][up-local] · [Mirabolic permutation][up-permute] · [Source-level argument][up]

Returning to adelic points, the preceding representatives in the
$`L_0`$ basis become

```math
g_y=\delta_0^\vee k_y\delta_0^{-1},\qquad k_y\in K_N .
```

In fact $`D^{-1}`$ extends to $`D_0^{-1}`$, and
$`\delta_0D_0^{-1}=\delta_0^\vee`$.
For $`F\in A^L`$, the $`y`$-term of $`UF(g)`$ is $`F(gg_y)`$ times a
root of unity, which has $`N`$-adic norm $`1`$. Since
$`gg_y\delta_0=g\delta_0^\vee k_y`$, its gauge in the dual lattice is at
most $`1`$. The maximum norm on the finite sum obeys the same bound
by the ultrametric inequality. Therefore $`UA^L\subseteq A^\vee`$.
[Dual-lattice transport][up-lattice]

Write $`A_i=(U^i)^{-1}A^L`$. For $`i=0`$, inclusion in $`A^\vee`$ gives
the colength factor $`N^\ell`$ from $`A_\iota`$ to $`A_0`$. For each
$`i\ge0`$, $`U^{i+1}A_i\subseteq A^\vee`$ by the transport just proved.
Apply the diagonal colength operation to the list of images under
$`U^{i+1}`$, then use exactly the same coefficient matrix on the
original list in $`A_i`$. This works by linearity and moves the list
into $`A_{i+1}`$. This pullback works even when $`U`$ has a kernel.
Composing the matrices for the initial step and the $`p`$ pullbacks
proves the determinant divisor $`N^{(p+1)\ell}`$. Each output remains
in $`A_\iota`$ by $`R`$-linearity. Now $`(p+1)a\le mbk`$ and $`k>0`$ give

```math
(p+1)\ell\le \frac{D_X f(p+1)a}{k}\le mfbD_X .
```

The same matrices work if the starting family lies in the ramified
submodule, since that is closed under the linear combinations.
[Iteration and size][colength-end]

For a control isolating the initial payment, take $`N=5`$ and use the
three monomials above over $`\mathbb Z_5`$. Set
$`A_\iota=A^\vee=\mathbb Z_5^3`$, $`A^L=\operatorname{diag}(1,5,25) \mathbb Z_5^3`$, and let the model operator be
$`\operatorname{diag}(1,5^{-1},5^{-2})`$ on the fraction space. It maps
$`A^L`$ onto $`A^\vee`$. For $`p=2`$ the corrected module is
$`\operatorname{diag}(1,5^3,5^6)\mathbb Z_5^3`$; acting on the standard
basis, any correction matrix has its second and third columns
divisible by $`5^3`$ and $`5^6`$. The diagonal correction has determinant
$`5^9`$ and attains the minimum. A determinant dividing $`5^{p\ell}=5^6`$
is impossible. Taking $`p=0`$ still requires $`5^\ell=5^3`$.

## The gauge cost of one direct lift

Fix an edge $`j<m`$ and a supported tuple $`x`$ of translations. Put
$`v_j(x)`$ for its Heisenberg translate of the integral vacuum.
Admissibility makes $`x_j`$ integral above $`N`$, since $`N\nmid q`$
and $`\bar\pi_M`$ is a unit there. The support restriction in fact
makes $`x_j`$ zero above $`N`$, since $`N\nmid Mq`$. The projection
on the vacuum at all places above $`N`$ fixes $`v_j(x)`$. In standard
bases the direct datum $`\Theta_j(x)`$ applies the residue indicator
of integral matrices with last column $`e`$ to this vector.
[Projection of supported tuples][proj] · [Direct datum and projection][edge]

Here is the clearing calculation. Use the squarefree modulus with
exactly the reading places as prime divisors. Over
$`H=(\prod_{w\in P}\mathbb F_N)^{r_{j+1}r_j}`$ the indicator at a
single residue $`a_0`$ is the mean of the additive characters
$`\chi(\langle T-a_0,b_0\rangle)`$ over $`b_0\in H`$, with the
nondegenerate additive pairing from the split residue data. Indeed,
the sum is $`|H|`$ at $`T=a_0`$. At a different $`T`$, translation by
a $`b_0`$ on which the character is nontrivial fixes the sum and
multiplies it by a scalar other than $`1`$, so it vanishes. Sum these
point indicators over the allowed residues. On the projected vacuum
each character term is a Heisenberg translate, with a phase of finite
order. The lift of $`b_0`$ giving the translate has at most a single
$`N^{-1}`$ pole on the conjugate of the reading side, which is the
induced side. Its lifts are integral elsewhere above $`N`$. The
Fourier denominator $`|H|=N^{fr_{j+1}r_j}`$ divides

```math
C_j=|\mathrm N_{E/\mathbb Q}(N)|^{r_{j+1}r_j}
     = N^{2fr_{j+1}r_j}.
```

We use the latter denominator as in the pinned residue-expansion
estimate. The coefficients after multiplying by $`C_j`$ have norm
at most $`1`$, including when several terms give the same translate.
[Fourier expansion and translates][fourier] · [Edge application][edge]

The induced places restrict to the same prime of $`K`$. Choose an
integer $`c_0`$ whose image at that prime is the reduction of
$`\beta=(1+\sqrt{-d})/2`$, and let $`\delta=\beta-c_0`$. The residue
field is $`\mathbb F_N`$, so such a $`c_0`$ exists. At each induced
place $`\delta`$ vanishes on reduction. At that same prime in $`K`$
the reduction of $`\bar\delta`$ is $`1-2c_0`$, whose square is $`-d`$
on reduction. Since $`N\nmid d`$, $`\bar\delta d`$ is a unit for
$`\iota_N`$. The poles have order at most one, so $`\delta`$ clears
them. Added to $`x_j`$, the resulting translating points are still
cleared by $`\delta`$ at every place above $`N`$. Thus
$`C_j\Theta_j(x)`$ is standard data for $`\delta`$. The jet scale
multiplier in the kernel is $`\pi_M`$, which is integral, so the
standard-data bound in the table gives a gauge multiplier at most
one from standard base point $`1`$ to $`1`$. Dividing by $`C_j`$ costs
$`N^{2fr_{j+1}r_j}\le N^{2fr_m^2}\le N^{fb}`$.
[Quadratic clearing element and rank cap][edge] ·
[Kernel scale][kernel] · [Standard-data gauge estimate][standard]

The direct datum in the bases of $`L_j,L_{j+1}`$ is the Weil translate
of this standard-basis datum by $`(\delta_j,\delta_{j+1})`$.
The gauge bound is pointwise in both adelic arguments of the kernel,
so translating the two arguments moves the base points from $`(1,1)`$
to $`(\delta_j,\delta_{j+1})`$ with the same multiplier. The resulting
datum operator also commutes with the two stage levels. In the
transported coordinates their residue matrices $`A,B`$ fix the
last basis vector at source and target. The substitution
$`T\mapsto B^{-1}TA`$ preserves both integral support and the test
$`Te=e`$ modulo $`N`$. The covariance of the finite Weil action moves
this equality back from the transported coordinates. This gives the
bound and the level commutation for each supported direct edge.
[Transport and commutation][direct]

A residue calculation illustrates the two choices of side. In
$`K=\mathbb Q(\sqrt{-11})`$ at $`N=5`$, read $`\sqrt{-11}\equiv2`$
at the induced prime. Then $`\beta\equiv4`$ and
$`\delta=\beta-4`$ has zero residue there. Its conjugate has
residue $`1-2\cdot4\equiv3`$, and $`11\equiv1`$, so
$`\bar\delta\cdot11`$ is a unit. The quotient $`\delta/5`$ is integral
at the induced prime, while $`\bar\delta/5`$ has valuation $`-1`$
there. For one reading place and ranks $`2,4`$, the residue mean
has denominator $`5^8`$ and $`C_j=5^{16}`$ clears it.

## The chain sum and the last restriction

The product of the vacuum projections on the glued tensor gives the
plain tensor of the translates. For each glued pair the projection
kills all nonzero pole shifts and keeps the zero shift. The levels
are integral, so they commute with this projection and fix the
plain tensor as well. The direct operators just considered commute
with the joint level action, so their image of that tensor is still
jointly invariant. This verifies the condition for writing the
chain at each terminal point as a plain finite sum over intermediate
classes and supported tuples. For this step one can apply the
finite-sum gauge lemma directly to the transformed tensor, using
$`|\iota_N(\Psi(x))|_N\le1`$ from $`N\nmid q`$. This avoids any use
of the complex coefficient-size bound. [Plain-tensor invariance][plain] ·
[Invariant kernel sum][sum]

For $`F\in A'`$ put $`F_L=U^pF`$; this is a source form whose gauge
in the $`L_0`$ coordinates is at most one at every point. In each
summand of the direct chain, multiply the $`m`$ pointwise edge
bounds. Starting with $`1`$, the resulting terminal gauge at
$`\delta_m`$ is at most $`N^{mfb}`$. Summing over classes and tuples
keeps the bound, since their coefficients are $`N`$-integral and
the gauge is ultrametric. When $`F`$ is ramified the glued-chain
identity applies to every supported tuple, with the same scalar
$`c`$ independent of the tuple. By linearity it multiplies the entire
direct sum. Its absolute value is at most $`N^{mfb}`$, so the glued
output $`\mathcal F`$ on $`X_m`$ satisfies
$`G_{\delta_m}(\mathcal F;h)\le N^{2mfb}`$ at every finite $`h`$.
[Chain identity and scalar][chain-source] · [Terminal estimate][gauge-end]

For the restriction take any point $`g`$ of the unitary group of
$`Y_m`$ and set $`h=\operatorname{diag}(g,1)`$. For each $`\tau`$ write
$`w_\tau\in P`$ for its weight-reading place, and set $`s_\tau=N^{-1}`$
if $`w_\tau\in S`$ and $`s_\tau=1`$ otherwise. In the weight embedding
the point $`(h\delta_m)^{-1}`$ has blocks $`g^{-1}`$ read at $`\tau`$
and $`s_\tau`$. Write $`\xi`$ for the read $`X_m`$ value in these
coordinates and $`\eta`$ for the vector obtained by first applying
$`J`$ to the read raw value $`\iota_N(\mathcal F(h))`$, and then
acting by $`g^{-1}`$ on the smaller module. The branching rule gives

```math
J\xi=\Big(\prod_\tau s_\tau^{n_\tau}\Big)\eta .
```

The restricted vector in the smaller coordinates is
$`\iota_N(\prod_\tau\tau(\bar\pi_N)^{-n_\tau})\eta`$.
The valuation of $`\iota_N(\tau(\bar\pi_N))`$ is $`1`$ exactly
when $`w_\tau\in S`$, and is zero otherwise, by the definition
of the weight embedding and the split valuation of $`\pi_N`$.
Thus the two scalar norms agree, for every integer $`n_\tau`$.
The normalized restriction has gauge exactly $`\|J\xi\|`$.
Because $`J`$ has integer entries, $`\|J\xi\|\le\|\xi\|`$, which
gives the claimed bound at $`1`$ for every finite $`g`$.
[Branching and restriction][branch] · [Restriction gauge][restriction]

For an arithmetic check of the normalization, use one place above
$`5`$, a last-coordinate exponent $`2`$ and a branching coordinate
that reads $`25`$ before normalization. Both read scalar factors
have norm $`25`$, so both gauges on that coordinate are $`1`$.
Omitting the last diagonal reads gauge $`1/25`$ on $`X_m`$ and
breaks the equality. Reading the conjugate unit prime for the
normalizing coefficient gives gauge $`1/25`$ on $`Y_m`$ and also
breaks it. The calculation models one coordinate of the branching
identity. The colength and gauge above leave the separate transfer
to the Poincaré images for the later argument.

[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=133
[sizes]: milestone-02-field-places-levels.md
[fixed]: milestone-02-field-places-levels.md#fixed-inputs-then-the-integer-cutoff
[split]: milestone-02-field-places-levels.md#how-the-chosen-primes-split
[ranks]: milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places
[scale]: milestone-02-field-places-levels.md#rounding-the-weights-scale
[primes]: milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level
[chain]: glued-chain-direct-lifts.md
[points]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L32-L108
[eval]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/HeckeEigenforms.lean#L280-L321
[free]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L750-L764
[free-size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftChains.lean#L508-L542
[level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L155-L242
[approx]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L68-L148
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L48-L71
[degree]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L806-L816
[twist]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/LevelAndTwists.lean#L245-L288
[datum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L917-L964
[plain]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L385-L433
[fourier]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Seesaw/AdmissibleCombinations.lean#L829-L883
[standard]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L288-L325
[kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L842-L863
[edge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L96-L213
[chain-source]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L403-L439
[branch-exp]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L558-L563
[branch]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L703-L801
[restriction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L288-L345
[colength-a]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L75-L141
[colength-diag]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L145-L213
[det]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L30-L68
[clear]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Colength.lean#L127-L153
[up-local]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L194-L202
[up-permute]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/LiftLawsModuloN.lean#L511-L541
[up]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/SetupAtLevel.lean#L275-L327
[up-lattice]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L217-L241
[colength-end]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ColengthAtLevel.lean#L243-L288
[proj]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainDatumExpansion.lean#L42-L65
[direct]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L449-L500
[sum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L208-L266
[gauge-end]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtLevel.lean#L504-L557
