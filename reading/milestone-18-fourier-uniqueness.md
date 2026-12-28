# The self-dual Fourier test and standard-data uniqueness

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

A computation at one integral frame is enough to compare the two theta integrals on every integral standard row. The computation tests two kinds of central Fourier coefficient. A reduction using the extra hyperbolic plane takes those tests to the coefficients needed for uniqueness. A local Gauss sum and a compact average then propagate the conclusion through the space of data. For the zero-period argument one also needs a separate vanishing theorem that applies to arbitrary Schwartz vectors.

## Setting and hypotheses

Write $`D:X=H^b\oplus W_1`$ and $`D_1:W_1=H\oplus W`$ for adapted splittings. Here $`H`$ is a hyperbolic plane, $`n=\dim W_1=2N`$, and $`m=\dim X=2b+n`$. The small target $`V'`$ has rank $`b`$, rational Gram matrix $`J'`$, adelic frame $`x'`$ and real signs $`t'`$. The large target is $`Y=V'\oplus W_1`$. The frame of an adapted splitting is standard at infinity and integral at finite places. Use the standing Weil data over the CM field $`E`$, with its primitive root of unity of order $`5040`$. Write $`j`$ for the nonzero skew element, $`\kappa=\operatorname{scaleIdele}(E)`$ and $`\delta=j\kappa\bar\kappa`$ for the idele whose finite part generates the trace-dual lattice of the integral adeles.

Fix a split tame character $`\mathfrak c`$ of weight $`\mu`$. Its nonempty ramified set $`R`$ is disjoint from $`\bar R`$. Write $`F_R=\prod_{w\in R} E_w`$, $`O_R=\prod_{w\in R}\mathcal O_w`$, and $`\chi`$ for the semilocal character. An integral row matrix $`a`$ of size $`b\times m`$ gives a column function $`\Psi_a(y)`$ equal to $`\chi(\det(ay))^{-1}`$ on integral $`y`$ with unit determinant of $`ay`$, and zero elsewhere. The row partner $`\Phi_a`$ is the inverse determinant character of the matrix formed by stacking $`a`$ and the variable rows in the prescribed order, with the same integral and unit cuts. Both functions are Schwartz–Bruhat. At an integral basis $`k`$, the first columns of $`k`$ and the complementary rows of $`k^{-1}`$ give the matching law by multiplying the stacked matrix on the right by $`k`$. For the reference $`a_0=L'`$, the dual block of $`D`$ at $`R`$, multiply the stacked matrix by the integral basis with blocks $`(L,K,I)`$. The product is block triangular with diagonal $`1`$ and the variable rows applied to $`(K,I)`$. The determinant of the basis gives the single unit phase $`\epsilon`$ in the large coefficient calculation.

The period calculation uses fixed real Schwartz vectors $`v,v'`$ and a nonnegative weight $`\rho`$ nonzero near $`1`$. Its supported-slice branch is furnished by the [smooth Witt section](milestone-18-real-period.md). The sign branch is proved below. The [mixed-model calculation](milestone-18-mixed-model-quotient-measures.md#the-two-quotients-of-the-top-coefficient) supplies the absolutely integrable unfolded terms and the represented coefficient comparison. The uniqueness argument also uses integral Witt and Iwasawa decomposition, Landherr's local-to-global classification, Fourier duality and weak approximation for the unitary group. The [source map](milestone-18-fourier-uniqueness-map.md) identifies the premises at their points of use.

## The two Fourier tests

For a rational skew-Hermitian index $`B`$, use the coefficient

```math
\mathcal F_B f(p)=\int_{[M_b]}\psi_E(\operatorname{tr}(BM)) f(n_D^{\rm ctr}(M)p)\,dM.
```

Here $`[M_b]=M_b(E)\backslash M_b(\mathbb A_E)`$ has probability Haar. The convention in this formula uses $`\psi_E`$ with a plus sign. The center element is $`n_D^{\rm ctr}(M)=n_D(0,-2jM)`$ in the radical coordinates of $`D`$. Adding a Hermitian matrix to $`M`$ gives the same center element. The coefficient tests use a form index $`T`$, hence the character index $`B=jT`$.

In both tests the point is $`p=n_D(c,z)m_D(q,g)`$, with **every** $`c\in M_{n,b}(\mathbb A_E)`$, $`z\in M_b(\mathbb A_E)`$ and $`g\in U(W_1)(\mathbb A)`$. The allowed pairs $`(T,q)`$ are as follows.

| Test | Rational form $`T`$ | Adelic Levi parameter $`q`$ | Coefficient calculation on the reference pair |
| --- | --- | --- | --- |
| Fixed form and self-dual finite lattice | $`T=J'`$ | $`q=\kappa x'Y_0`$ for $`Y_0\in GL_b(\mathbb A_E)`$ with $`(Y_0)_f k\in U(1_b)(\mathbb A_f)`$ for some $`k\in GL_b(\widehat{\mathcal O}_E)`$. The infinite component of $`Y_0`$ is unrestricted. | Witt transitivity gives the frame $`(1;0)`$ on the large side with rational stabilizer $`U(W_1)(F)`$ and frame $`1`$ on the small side with trivial stabilizer. Insert the period after disintegrating through the two block factors. The shared-factor proof includes the fibres where the small contribution vanishes. |
| Outside the real class | $`\det T\ne0`$ and at some infinite place $`w`$ no complex matrix $`u`$ satisfies $`T_w=u^*\operatorname{diag}(t')u`$ | Every $`q\in GL_b(\mathbb A_E)`$ | The small rational frame sum has no eligible Gram. The large coefficient is zero either by supported slices or by the separate sign theorem. |

At the first test the staged quotient calculation gives a single $`C`$ with $`|C|=K|I_0|`$, including $`I_0=0`$. In source notation $`C=R_0\kappa_0\epsilon\,\mathfrak c^{bc}(d_0)I_0`$, where $`d_0=\det(\kappa x')`$, $`R_0`$ is the nonzero common unfolding scalar and $`\kappa_0`$ is the vacuum ratio times $`|d_0|^{n/2}`$. The modulus $`K=|R_0\kappa_0|>0`$ is fixed before the character and the period. The ratio of integrands need never be taken. At the second test both coefficients are zero before multiplying the small one by $`C`$.

Use the equivariant lift $`\mathcal D`$ for the difference. Its domain $`M`$ consists of the second members of the same-section pairs with the rank-weighted local character. The large integral depends linearly on that member, and on matched pairs $`\mathcal D\Psi=\Theta_L(\Phi)-C\Theta_S(\Psi)`$. The local modulus in the rank-weighted character is one on determinants of integral basis changes, so a locally constant tame-matched pair belongs to this domain. The two translated lifts have the same determinant multiplier $`(\upsilon|\cdot|^{1/2})(\det h_R)^{-b}`$ in the common translation formula. Their values are continuous and left rational-invariant and have standard integral level at finite points trivial on $`R`$. In the shear computations the local determinants are one. In particular the two tested coefficients give $`\mathcal F_{jT}(\mathcal D\Psi_{a_0})(p)=0`$ by linearity. [Liu, Proposition 31.7 and its proof](https://hexagonmath.org/pdf/2611.01236v1#page=264)

## From the tests to the coefficients needed for uniqueness

Put $`f=\mathcal D\Psi_{a_0}`$, $`G=\{w\text{ finite}:w\notin R\cup\bar R\}`$ and $`B_R=(\delta^{-1}B)|_R`$. The immediate goal is $`\mathcal F_B f(1,h)=0`$ for every rational skew-Hermitian $`B`$ with $`B_R\in GL_b(O_R)`$ and every finite $`h`$ trivial on $`R`$ (and thus on the paired components). Such a $`B`$ is nonsingular.

The extra plane supplies opposite shifts $`n_+(a),n_-(u)`$ along its two isotropic lines. In one ordering let $`f^+(x)`$ be the probability mean of $`\mathcal F_B f(n_-(u)x)`$ in $`u`$ modulo rational rows, and set $`\varphi_x^+(a)=f^+(n_+(a)x)`$. Interchange the lines for the minus version. The mean of the datum sheared by a determinant-one adelic point $`\nu`$ at $`x`$ equals the unsheared mean at $`\nu^{-1}x`$. In coordinates at $`R`$ the shear is $`y\mapsto y+ur y`$, with $`u`$ one column, $`r`$ one row and $`ru=0`$. The split unitary point has the inverse adjoint on the conjugate components. For the partial-mean functional $`\Lambda_x`$, the particular shears $`y\mapsto y+uw L'y`$, for any row $`w`$, preserve $`\Lambda_x`$ when the coordinate row block at $`x`$ is $`L'`$. These come from one of the opposite line shifts that is integrated in the mean. The functional at the moved point $`\nu x`$ has this coordinate block because the point and shear fix the indicated frame off $`G`$, and $`L'u=0`$. The same proof applies with the two lines exchanged.

Here is the integral averaging step for the general row $`r`$. Write $`s=L'`$, $`P=\Psi_{a_0}`$, $`P'(y)=P(y+ur y)`$. Precompose both with $`\tau_t(y)=y+u(r t)(s y)`$, where $`t\in M_{m,b}(O_R)`$, and take its probability Haar average. This preserves $`\Lambda_x`$ because $`r t`$ is a row of the permitted shear type. If there is no row $`\eta`$ with $`P(y+u\eta)\ne0`$, both integrands vanish. Otherwise choose such an $`\eta`$ and an integral inverse $`g`$ of $`s y`$. The matrix $`t_0=(y+u\eta)g`$ is integral. Since $`su=ru=0`$ and $`gsy=1`$,

```math
P'(\tau_t y)=P(\tau_{t+t_0}y).
```

Translation by $`t_0`$ preserves the compact probability mean. Local constancy and compact supports of the data make the family of translates over the compact parameter group finite-valued as a family of functions. Thus taking its mean uses only finite linear combinations. This proves $`\Lambda_x(P')=\Lambda_x(P)`$ at the transported point. Equivariance gives the two required invariances of the shifted means, one for each line.

The next reduction uses a minimum over lattices. At fixed $`a`$, the values $`\varphi_x^+(a+a_0)`$ for rational $`a_0`$ are the Fourier coefficients in the minus variable $`u`$, with character $`\psi_E(\operatorname{tr}(-B a_0^*u))`$. Invertibility of $`B`$ supplies every rational character index, so these values determine the function of $`u`$. Commuting the two shifts multiplies the central coefficient by a character independent of $`x`$, so one shifted mean also determines the other. If a coefficient at $`(1,h)`$ is nonzero, there is a shift with a nonzero plus mean. Integral Iwasawa straightening at $`G`$, followed by the shear invariance, gives such a point where the action on the frame is block diagonal along the two extra isotropic lines and the $`D`$-frame. Write $`\gamma`$ for its $`D`$-frame block and $`t_+,t_-`$ for its two line scalars, with $`t_-^*t_+=1`$. The matrix $`Q_G=\delta^{-1}\gamma^* B\gamma`$ is integral on $`G`$ by level invariance and the conductor. Choose the straight point with least denominator index of $`\det Q_G^{-1}`$ on $`G`$.

| At the minimum | Deduction |
| --- | --- |
| $`\varphi^+(a)\ne0`$ | $`\gamma^{-1}a^*t_+`$ is integral on $`G`$. Otherwise straighten again the frame with lower-left block $`-a^*t_+`$. If $`A`$ is the integral inverse level change on the frame, its lower blocks give $`\gamma=\gamma' A_{22}`$ and $`-a^*t_+=\gamma' A_{21}`$. Nonintegrality forces $`\det A_{22}`$ to have nonintegral inverse, since $`A_{22}^{-1}=\operatorname{adj}(A_{22})/\det A_{22}`$. As $`Q_G=A_{22}^*Q'_G A_{22}`$ with both Gram matrices integral, $`Q'_G`$ has smaller dual index. |
| $`\varphi^-(u)\ne0`$ | The opposite inversion law makes the same minimum work for the minus means. The exchanged argument gives $`\gamma^{-1}u^*t_-`$ integral on $`G`$. |
| $`Q_G x`$ is integral on $`G`$ | Shift by $`(\gamma x t_-^*)^*`$ on $`G`$, zero off $`G`$. The character on the minus support has argument $`-\delta(\gamma^{-1}u^*t_-)^* Q_G x`$ there. The factor multiplying $`\delta`$ is integral, so this character is one. The minus mean is unchanged and inversion gives a period of $`\varphi^+`$. Subtract $`\gamma^{-1}a^*t_+`$ at two nonzero values separated by this period. Their difference is $`x`$ on $`G`$. Taking $`x`$ to be each column of $`Q_G^{-1}`$ gives integrality of the inverse. |

Thus $`Q_G`$ is unimodular. The nonzero mean furnishes a point of the parabolic of $`D`$ with nonzero coefficient, acting by $`\gamma`$ on the frame on $`G`$ and by the identity off $`G`$. At that point write the Levi parameter as $`q_0`$. Its normalized Gram $`\delta^{-1}q_0^*Bq_0`$ is obtained by gluing $`Q_G`$ on $`G`$ to $`\delta^{-1}B`$ on $`R\cup\bar R`$. Glue the inverses as well. The adjoint carries integrality at $`R`$ to $`\bar R`$ for both the matrix and its inverse. Integral Witt over the finite adeles now gives $`k\in GL_b(\widehat{\mathcal O}_E)`$ orthonormalizing the glued matrix.

Set $`B=j\beta`$ and $`q_0=\kappa q`$. Then $`\delta^{-1}q_0^*Bq_0=q^*\beta q`$, so $`q_fk`$ is an orthonormal frame for $`\beta`$ at the finite places. If $`\beta`$ is outside the real class, apply the second test to $`(\beta,q_0)`$. Otherwise $`\beta=c_0^*J'c_0`$ for rational $`c_0`$ by Landherr, using the finite orthonormal frame and the real isometries. Move $`m_D(c_0,1)`$ from the index to the left of the point and commute it past the radical by conjugation. The form becomes $`J'`$, the new Levi parameter is $`\kappa c_0q`$, and $`((x')^{-1}c_0q)_fk`$ is unitary for the identity form. The first test applies. This contradicts the nonzero coefficient furnished by the minimum. In Liu's prose on p. 268 the phrase “test pair of the second kind” follows a pair written with the skew index and the unscaled parameter. The pair in the formal definition takes the form index and the actual Levi parameter as above. [Liu, p. 268](https://hexagonmath.org/pdf/2611.01236v1#page=268)

## The Gauss sum and the stable span

Let $`P_0=M\cap\ker\mathcal D`$, a subspace stable under precomposition by $`GL_m(F_R)`$. This follows from equivariance and the nonzero determinant multiplier. At $`(1,h)`$ trivial at the readings, the central coefficient functional of the lift obeys

```math
\Lambda_{B,(1,h)}\bigl(\Psi(y+K w L'y)\bigr)
   =\psi_R(\operatorname{tr}(B_R w))\,\Lambda_{B,(1,h)}(\Psi),
```

where $`K`$ is the isotropic column block of $`D`$ at $`R`$. The local additive character $`\psi_R`$ has integral conductor. The global lift of $`w`$ to the center has entries supported at the two paired readings, with its unitary correction on $`\bar R`$. The center translation is by its inverse on the left, producing the displayed plus character. Twisting the local character by $`\delta_f`$ converts the global trace to $`\operatorname{tr}(B_R w)`$. There is no free choice of character scale.

For the finite calculation relabel the frame by swapping the two isotropic blocks of $`D`$. In the following formulas the reference becomes $`S_0=\mathrm{std}_{K'}`$, where $`K',L'`$ are the dual rows of this relabeled frame. Its shears are $`S_z(y)=S_0(y+LzK'y)`$. They fix $`S_0`$ for integral $`z`$, because $`K'L=0`$, the addition is integral on its support, and the inverse shear preserves that support as well. Write $`\varpi`$ for the tuple of local uniformizers, $`\pi`$ for reduction to $`A=O_R/\varpi O_R`$ and $`\eta`$ for the primitive residue character equal to $`\chi^{-1}`$ on units and zero off them. Choose lifts $`\widetilde r`$ of matrices over $`A`$, with $`\widetilde 1=1`$. Form

```math
G_0=\sum_{r\in M_b(A)}\eta(\det r) S_{\varpi^{-1}\widetilde r}.
```

| Character index of the functional | Why it kills $`G_0`$ |
| --- | --- |
| $`B_R`$ nonintegral | Trace against integral matrix units. The conductor and integral shear invariance force $`\Lambda(S_0)=0`$. |
| $`B_R`$ integral, determinant a nonunit | The primitive matrix Gauss transform of $`\eta\circ\det`$, with primitive residue additive character $`x\mapsto\psi_R(\varpi^{-1}x)`$, is supported on invertible residue matrices. Its value at $`\pi(B_R)`$ is zero. |
| $`B_R\in GL_b(O_R)`$ | The preceding lattice argument gives $`\Lambda(S_0)=0`$. |

Hermitian directions are periods in the center, so all potentially nonzero Fourier characters there have skew-Hermitian rational indices. Fourier uniqueness on the compact quotient gives $`\mathcal D G_0(1,h)=0`$ at all the finite points used above. Then $`\gamma(1,h)`$, with $`\gamma`$ rational and $`h`$ trivial on $`R`$, are dense by weak approximation. Automorphy and continuity give $`G_0\in P_0`$.

For the value of the translated sum, put $`w=-\varpi^{-1}y`$ and $`x=w+\varpi^{-1}L\widetilde rK'w`$. A contributing term has integral $`x`$. Since $`K'L=0`$, one has $`y=L\widetilde rK'x-\varpi x`$, and $`L'y`$ reduces to $`r\cdot\pi(K'x)`$. The term is exactly $`\mathrm{std}_{L'}(y)`$. Consequently $`p(y)=G_0(-\varpi^{-1}y)=d(y)\mathrm{std}_{L'}(y)`$, with $`d(y)`$ the nonnegative integer count of contributing terms. At $`x_0=L-\varpi K`$, $`L'x_0=1`$ and the term $`r=1`$ has $`x=K`$ and value one. This proves $`d(x_0)>0`$, while stability gives $`p\in P_0`$.

Finally take any locally constant $`\Psi`$ with a matched partner. Its support lies on integral primitive columns, a single orbit of $`GL_m(O_R)`$. Choose $`c`$ so that addition of $`\varpi^c M_{m,b}(O_R)`$ fixes $`\Psi`$, and put $`s=L'`$, $`e=x_0s`$, $`d_c=e+\varpi^{-c}(1-e)`$. This dilation fixes $`x_0`$ and dilates $`\ker s`$. If $`p(d_c k y)\ne0`$ for $`k\in GL_m(O_R)`$, the integral matrix $`z=d_c k y`$ has $`s z`$ a unit matrix, meaning invertible over $`O_R`$. Then $`y\equiv k^{-1}x_0(s z)\pmod{\varpi^c}`$. Matching gives $`\Psi(y)=\chi(\det(sz))^{-1}\Psi(k^{-1}x_0)`$, and hence

```math
\Psi(k^{-1}x_0)p(d_c k y)=|p(d_c k y)|\Psi(y).
```

The same identity holds where $`p(d_c k y)=0`$. Average over the compact integral group. Its left side belongs to $`P_0`$ by stability and the finite-combination property. Its right side is $`I(x_0)\Psi(y)`$: the integral of $`|p(d_c k y)|`$ is constant on the primitive orbit by right Haar invariance, and it is positive at $`x_0`$ by the nonzero locally constant term at $`k=1`$. Therefore $`\Psi\in P_0`$. In particular for **every** integral $`a`$, including rows whose data vanish identically, $`\Theta_L(\Phi_a)=C\Theta_S(\Psi_a)`$ on all of $`U(X)(\mathbb A)`$. The intermediate uniqueness theorem has a broader domain of locally constant semilocal matched functions. Its use here establishes the standard-data premise of Step 27. That step separately transports the data and the characters to the comparison in Theorem C. [Liu, Lemmas 31.8–31.9](https://hexagonmath.org/pdf/2611.01236v1#page=265)

## The sign theorem used at zero period

Suppose $`t'=-1`$ on the entire small target, $`W_1`$ has a positive coordinate, and $`2n_-(W_1)\le n=2N`$. The large Weil character is $`\Delta=\nu_0\upsilon^{b}`$ on both sides, where $`\nu_0=\operatorname{rankTwist}(\mathfrak c^{-1},W_1)`$ has real weight $`N-\mu(w)`$. The number of negative signs of $`Y`$ is $`b+n_-(W_1)`$, and the number of positive signs of the complement is $`2N-n_-(W_1)`$. Since $`\mu(w)>0`$,

```math
N-\mu(w)<N\le 2N-n_-(W_1),\qquad
 J_w=N-n_-(W_1)+\mu(w)>0.
```

Here $`J_w`$ is the rotation exponent, distinct from the rational form $`J'`$. Use the sign theorem at an invertible $`T`$ outside the all-negative real class, with integrable unfolded absolute terms. The frame sum is empty if $`T`$ has no rational representation. If it does, at a failing place $`w`$ the nonsingular Gram of that frame has a positive direction. Carry a unit vector in that direction to a positive coordinate by real Witt isometry. Write $`A`$ for the transformed frame, so $`A c=e_i`$ for a positive coordinate $`i`$.

At any point of the polynomial Fock variables choose a unit row $`r`$ supported in the negative coordinates of $`Y`$. Impose that $`r`$ kills the $`b`$ columns of $`A`$ and the $`n_-(W_1)`$ negative-complement columns of the Fock point, whose linear forms use $`\bar r`$. For the latter take complex conjugates of the equations. There are $`b+n_-(W_1)`$ unknowns and nominally the same number of equations, but the first equations have the nontrivial relation $`(rA)c=r_i=0`$. A nonzero solution exists and can be normalized. Rotating the line of $`\bar r`$ by $`\bar\eta`$, with $`|\eta|=1`$, fixes $`A`$ and belongs to the compact target stabilizer. The Weil action on a polynomial has prefactor $`\eta^{J_w}`$. The moving variables from negative-complement columns would contribute $`\bar\eta`$, but those linear combinations vanish at the chosen point. The positive-complement moving variables contribute $`\eta`$. Thus at that point the transformed value is a polynomial in $`\eta`$ with positive powers only. A fixed polynomial equals this polynomial's circle mean and hence vanishes at that point. Since the point was arbitrary, there is no nonzero fixed polynomial vector.

Each homogeneous degree is finite dimensional and stable under the compact group. Averaging a vector in it yields a fixed vector, so any invariant continuous linear functional vanishes on that degree. Polynomial vectors are dense in the real Fock space. On the adelic slice, compact probability averaging of the theta functional is continuous, and for fixed finite data its real restriction is such an invariant functional. Finite Heisenberg translates of the finite vacuum together with polynomial vectors determine the adelic functional. Therefore the inner compact mean vanishes for arbitrary Schwartz data. In the unfolded integral over the rational stabilizer quotient, disintegrate through the adelic frame stabilizer. Its modular character is one on the compact subgroup. Right translation there preserves the fibre Haar, so substituting the compact mean kills the integral. The argument uses the rank twist on the sliced pair $`(W_1,Y)`$, which removes $`\upsilon^b`$ from the character acting on the target. [Liu, Lemma 31.10](https://hexagonmath.org/pdf/2611.01236v1#page=266)

For the zero period the folded vector on the equal-rank pair has the Schwartz moments needed to prove the period identity for each Schwartz upper vector. The top identity takes $`\rho=1`$ and the block element $`p=1`$. Use the sign theorem in the outside-class test and the represented calculation with $`I_0=0`$. It gives $`C=0`$, so uniqueness yields vanishing of the **large** standard-data lift. The small lift is multiplied by zero and its unscaled value can be nonzero. At the terminal zero space the vacuum integral is the positive mass of $`[U(0)]`$. The smooth Witt section for the nonzero-period construction uses the supported-slice branch of the test.

## Worked controls

| Part of the argument | Calculation | Defect exposed |
| --- | --- | --- |
| Self-dual scale, split rank one | In paired local coordinates let $`j=(1,-1)`$, $`\kappa=(5,1)`$, $`\beta=(1,1)`$, $`q=(2,1/2)`$. Conjugation swaps the components. Thus $`q^*\beta q=(1,1)`$, $`q_0=(10,1/2)`$ and $`q_0^*(j\beta)q_0=(5,-5)=\delta`$. The normalized Gram is $`(1,1)`$. | Omitting $`\delta^{-1}`$ leaves a nonunit at the two places. |
| Outside the real class | Against one negative sign, $`T=1`$ is invertible and has no representation $`-\vert u\vert ^2`$. At the same sign, $`T=0`$ is represented by $`u=0`$ and fails the invertibility requirement. | Testing every index outside a *nonsingular* class would incorrectly admit the singular coefficient. |
| Compact integral shear mean | In rank one at 5 take $`s=(1,0,0)`$, $`u=e_3/5`$, $`r=(0,1,0)`$, $`y=(1,2,1/5)^T`$. With $`\eta=4`$ the translated column is integral and $`t_0=(1,2,1)^T`$. The third coordinate of $`\tau_t y`$ is $`(1+t_2)/5`$, and after shearing it is $`(3+t_2)/5`$. Each passes integrality once per five classes, with the two tests paired by $`t\mapsto t+t_0`$. | Holding the parameter fixed between the two integrands gives different results already at $`t_2=4`$. |
| Residue Gauss sum | Modulo 5 with the quadratic character, $`\sum_r\eta(r)=0`$ at index zero, while at index one the sum is $`\zeta-\zeta^2-\zeta^3+\zeta^4=\sqrt5`$. The shear-sum witness has $`K=(1,0)^T`$, $`L=(0,1)^T`$, $`x_0=(-5,1)^T`$: the term $`r=1`$ lands at $`K`$. | Replacing the multiplicative character by the unit indicator gives 4 at index zero. Dropping the summand $`r=1`$ loses the witness at this column. |
| Stable-span weight | For the quartic character of $`\mathbf F_5^\times`$ with $`\chi(2)=i`$, a determinant-2 column change gives matching factor $`-i`$, the same as the standard datum. Its absolute value is one. | Using $`\chi`$ in place of $`\chi^{-1}`$ changes $`-i`$ to $`i`$ and breaks the weighted average identity. |
| Compact sign branch | For $`b=1`$, $`W_1`$ of signature $`(2,2)`$ and $`\mu(w)=1`$, the large target has three negative signs, the weight on the slice is 1, and $`J_w=1`$. The constant polynomial already has circle mean zero. | With $`\mu(w)=0`$ at the same boundary the exponent is zero and the constant polynomial survives the circle mean. |
| Zero period | With $`I_0=0`$, $`\vert C\vert =K\vert I_0\vert =0`$. Even a small vacuum value 1 gives scaled value 0. | Cancelling $`C`$ would turn a valid equality into a false small-side vanishing claim. |
