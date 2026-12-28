# The circle average and explicit theta matching in Theorem C

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 4, 30 November 2026, Toronto.

The exchange argument first proves an identity for one specially chosen real Schwartz vector. The circle average and polarisation move that identity to the determinant polynomials used by the arithmetic construction. The average keeps the constant Fourier mode. The determinant weights make every unwanted power of the circle parameter cancel.

## Statement

At every infinite place, split the relevant dimensions as

```math
m=p\sqcup a,\qquad n=m\sqcup l=b\sqcup a,\qquad b=p\sqcup l,
```

with $`a`$ nonempty. These splittings give the signs of the unitary spaces. Let $`\iota_\tau`$ index a finite family of $`p\times m`$ matrices $`\eta_{\tau,i}`$.

There are two polynomial constructions.

- $`S_\eta`$, the *stacked determinant product*, is the product over $`(\tau,i)`$ of the determinant obtained by stacking $`\eta_{\tau,i}`$ above an $`a\times m`$ matrix of variables.
- $`M_\eta`$, the *matched polynomial*, is the product of $`\det(\eta_{\tau,i}Y_\tau)`$ times $`\prod_\tau\det(Y_\tau^-)^{d_\tau+|n|-2|l|}`$, with subtraction truncated at zero. Here $`d_\tau=|\iota_\tau|`$, $`Y_\tau`$ is the $`m\times p`$ block of variables with both signs positive, and $`Y_\tau^-`$ is the $`l\times l`$ block with both signs negative.

Use the real Weil action with weights $`|l|-d_\tau`$ and $`0`$ for the pair $`U(W)\times U(a)`$. Fix $`Q_0=M_{\eta_0}`$, for the standard frame $`\eta_0=(I_p\ \ 0)`$. For each vector $`v`$ in this real Fock space there is a scalar $`\kappa=\kappa(v)`$ with the following property. Let each $`\ell_g`$ be a continuous linear functional, and suppose the family satisfies

```math
\ell_g(\omega(x_1,x_2)w)=\ell_{gx_1}(w),
```

Let $`\ell'`$ be linear on polynomials. Suppose that whenever $`x\in U(W)`$ on the second side of the pair $`U(V')\times U(W)`$ carries the Fock vector of $`Q_0`$ to the Fock vector of $`Q`$, one has

```math
\ell_x(v)=\ell'(Q).
```

Then, for every family $`\eta`$,

```math
\boxed{\quad
\kappa\,\ell_1\bigl(\operatorname{Fock}(S_\eta)\bigr)=\ell'(M_\eta).
\quad} \tag{1}
```

The scalar $`\kappa`$ may be zero. [Matched polynomial](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L130-L148) · [Archimedean matching result](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L422-L441) · [Liu, Lemmas 31.27–31.28](https://hexagonmath.org/pdf/2611.01236v1#page=283)

**Idea in one sentence.** Average around a torus to project onto the standard determinant line, prove the identity on every unitary translate of the standard frame, and use polarisation to obtain every frame.

## 1. The standard frame and the circle

Order the columns by $`m=p\sqcup a`$. The standard frame is

```math
\eta_0=(I_p\ \ 0).
```

For $`|z|=1`$, define the frame torus

```math
t_z=\operatorname{diag}(z^{-2}I_p,z^{-1}I_a)\in U(m).
```

The Fock vector is moved by the positive-block image of $`t_z`$, by the scalar $`z^{-1}`$ in $`U(a)`$, and by the compensating scalar

```math
z^{-|a|\sum_\tau|\iota_\tau|}.
```

Call the resulting vector $`\Omega_zv`$.

For every $`U(a)`$-invariant continuous functional $`L`$, the formal source proves that

```math
\frac1{2\pi}\int_0^{2\pi}L(\Omega_{e^{i\theta}}v)\,d\theta
 =\kappa\,L\bigl(\operatorname{Fock}(S_{\eta_0})\bigr). \tag{2}
```

The number $`\kappa`$ depends on $`v`$, while (2) holds for every invariant $`L`$. [Frame torus and its determinant](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L242-L273) · [Circle-mean statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L275-L306)

For a polynomial Fock vector, invariance under the second group lets us use its inverse scalar action to compare the torus substitutions. On row $`a`$ variables the resulting substitution fixes the $`a`$-columns and multiplies every other column by $`z`$. The determinant characters cancel the prefactor in $`\Omega_z`$. The evaluation of the substituted polynomial by $`L`$ is a polynomial $`F(z)`$, so the full circle average is $`F(0)`$ by the Cauchy mean formula. Setting $`z=0`$ keeps exactly the $`a`$-columns. On these square matrices, average under $`U(a)`$ with weight $`\prod_\tau\det(u_\tau)^{-d_\tau}`$. This projects to the line

```math
\prod_\tau \det(X_\tau)^{|\iota_\tau|}.
```

A polynomial in the square matrices with this transformation law is determined by its value at the tuple of identities. Indeed the product of unitary groups is Zariski dense in the product of complex general linear groups, so the character law extends to all invertible matrices. Applying it at the identity gives a multiple of the displayed determinant product on invertibles, hence everywhere. For the standard frame, this product is $`S_{\eta_0}`$ by expanding along the first $`p`$ rows. The projected polynomial, and thus its scalar, depends only on the original polynomial. For a general Fock vector, the map $`v\mapsto (L\mapsto\operatorname{mean} L(\Omega_zv))`$ is continuous in each functional coordinate. The line spanned by $`L\mapsto L(\operatorname{Fock}(S_{\eta_0}))`$ is closed in that space of coordinates. Polynomial Fock vectors are dense, so the vector of means remains on the same line. [Torus substitution and passage to all vectors](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L307-L353) · [Determinant-weight projection](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Polarisation.lean#L268-L319)

## 2. A unitary translate

Fix $`k\in U(m)`$ and put

```math
\xi_{\tau,i}=\eta_{0,\tau,i}\,k_\tau^{\mathsf T}.
```

Let $`\operatorname{pb}`$ embed $`U(m)`$ as the positive block of $`U(W)`$. Apply (2) to $`L=(\prod_\tau\det(k_\tau)^{d_\tau})\ell_{\operatorname{pb}(k)}`$. Equivariance in the statement gives its $`U(a)`$-invariance. The transformation rule for the stacked polynomial makes the right side of (2) equal to the left side of (1) with $`\eta=\xi`$.

The matching premise turns the integrand into $`\ell'(M_{\xi})`$. This is independent of $`z`$. To see the cancellation, track the three sources of powers.

1. The torus scales the $`p`$-part of a frame by $`z^{-2}`$.
2. Scaling each $`p\times m`$ frame by $`w`$ scales $`M_\eta`$ by


```math
\prod_\tau(w^{|p|})^{|\iota_\tau|}.
```

3. The determinant of $`t_z`$ is $`z^{-(2|p|+|a|)}`$, and the definition of $`\Omega_z`$ contributes $`z^{-|a|\sum|\iota_\tau|}`$.

Put $`D=\sum_\tau d_\tau`$. Matching contributes $`\prod_\tau \det(k_\tau t_z)^{-d_\tau}`$, which cancels the $`\det(k_\tau)^{d_\tau}`$ in $`L`$ and leaves $`z^{(2|p|+|a|)D}`$. The scaled frames supply $`z^{-2|p|D}`$ and the prefactor supplies $`z^{-|a|D}`$. The total power is zero. Thus the circle integrand is constant, and (1) holds for every unitary translate of $`\eta_0`$. [Scaling law](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L136-L148) · [Cancellation for translates](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L458-L489)

## 3. Polarisation

The last step passes from unitary translates to an arbitrary family $`\eta`$. The formal source proves that there is one finite coefficient function $`c(k)`$ such that

```math
S_\eta=\sum_k c(k)S_{\eta_0k^{\mathsf T}},
\qquad
M_\eta=\sum_k c(k)M_{\eta_0k^{\mathsf T}}. \tag{3}
```

The common coefficients come from the span lemma for the product $`\prod_{\tau,i}\det(\eta_{\tau,i}Y_\tau)`$. That lemma uses irreducibility of the rectangular Schur module and gives coefficients independent of $`Y`$. For the matched polynomial, substitute the indicated block for $`Y_\tau`$ and multiply by the fixed determinant powers. For the stacked polynomial, evaluate at any tuple of matrices $`X_\tau`$. If $`d_\tau>0`$ and $`X_\tau`$ is rank deficient, both sides vanish at that tuple. Places with $`d_\tau=0`$ contribute an empty product. At all other places, choose an invertible column change $`U`$ with $`X_\tau U=(0\ \ I_a)`$. Then $`\det[\eta;X_\tau]\det U=\det(\eta Y_\tau)`$, where $`Y_\tau`$ consists of the first $`p`$ columns of $`U`$. The factor $`(\det U)^{-1}`$ is independent of $`\eta`$. Thus the same coefficients work at every $`X_\tau`$, which proves the polynomial identity. Linearity now proves (1). [Rectangular Schur span lemma](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Polarisation.lean#L161-L205) · [Specializations and final combination](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L355-L441)

## 4. From the functional identity to theta integrals

The preceding calculation is the archimedean transport used in the global exchange.

Take an automorphic character $`\alpha`$ tame for the fixed modulus and residue character $`\chi`$, with infinite weight $`|l|-d_\tau`$. Suppose $`\Phi,\Psi`$ are finite functions satisfying the matching conditions for $`\chi^{-1}`$ and the indicated sign decomposition. The kernels below include the characters $`(\alpha,1)`$ on $`(U(W),U(a))`$ and $`(\alpha,\alpha)`$ on $`(U(V'),U(W))`$. Suppose the exchange identity says, for the special data $`v,Q_0`$ and every point $`y`$,

```math
\Theta_{W,a}(\Phi,v;y)
 =c\int_{[U(V')]}K_{V',W}(\Psi,Q_0;x,y)\,dx. \tag{4}
```

Fix $`g`$. For $`\ell_y`$, take the theta integral on the left evaluated at $`g(y,1)`$, viewed as a continuous functional of the real datum. For $`\ell'`$, take $`c`$ times the integral on the right at $`g`$, as a linear functional of the polynomial. Equivariance follows by transferring the real Weil action across the theta integral. When $`y`$ carries $`Q_0`$ to $`Q`$, the same covariance moves the translate at $`g(y,1)`$ into the polynomial datum $`Q`$. Equation (4) at $`g(y,1)`$ gives precisely $`\ell_y(v)=\ell'(Q)`$. Thus (1) applies. On $`S_\eta`$, the left integral is invariant under the real points of the positive-definite group $`U(a)`$ and under its integral finite level. The quotient measure gives each finite double coset measure $`1/|\operatorname{Aut}(h)|`$ in the source normalization. Integrating its constant value gives the weighted class sum

```math
\sum_{[h]}\frac{K_{W,a}(\Phi,S_\eta;g,h)}
 {|\operatorname{Aut}(h)|}.
```

The right functional evaluates on $`M_\eta`$. Consequently there is $`c'`$, still allowed to be zero, such that

```math
c'\sum_{[h]}\frac{K_{W,a}(\Phi,S_\eta;g,h)}
 {|\operatorname{Aut}(h)|}
 =
c\int_{[U(V')]}K_{V',W}(\Psi,M_\eta;x,g)\,dx. \tag{5}
```

This deduction uses (4). It does not prove (4). [Class-sum conversion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L502-L603) · [Transfer of the exchange identity](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L605-L670)

For the global application, work over the fixed CM field with its Weil data. The spaces are $`W`$, the positive-definite standard space $`I_a`$, and $`V'`$. Fix a **nonzero proper integral ideal $`\mathfrak m`$ prime to its complex conjugate**. Take a character $`\alpha_0`$ of weight $`-d_\tau`$ with tame parts $`\psi_w`$ nontrivial exactly at the places dividing $`\mathfrak m`$. On the full residue ring $`\mathcal O_E/\mathfrak m`$, their product, using the reductions to the respective residue fields, is $`\chi`$. The matching condition on $`\Phi,\Psi`$ is over that full ring with the $`b\sqcup a`$ splitting and character $`\chi^{-1}`$. For an invertible $`k`$, use the $`a`$ rows of $`k^{-1}`$ and the $`b`$ columns of $`k`$. Each function vanishes off its indicated matrices. On these matrices the value of $`\Phi`$ is $`\chi^{-1}(\det k)`$ times the value of $`\Psi`$.

Take $`Q_0=M_{\eta_0}`$ as the polynomial datum on $`(V',W)`$. Its Fock vector is a polynomial times the Gaussian. The polynomial Fock moment lemma makes every required moment finite, which is the Schwartz condition in the general exchange theorem. That theorem supplies $`v`$ on $`(W,I_a)`$ before the finite modulus, character and functions are chosen. Write $`\upsilon`$ for the character on $`U(1)`$ from the Weil data. Its powers have trivial tame parts. Use $`\alpha=\upsilon^{|l|}\alpha_0`$ in (4), and put $`\nu=\alpha_0/\upsilon^{s_0}`$. The input $`\nu^{-1}`$ therefore has weight $`d_\tau+s_0`$ and the same tame support, with product $`\chi^{-1}`$.

| Hypothesis of the general exchange theorem | Source location | Where the application supplies it | What the theorem no longer gives if it is omitted |
| --- | --- | --- | --- |
| CM field, Weil data, finite index types and unitary spaces with the assigned signs | [Ambient data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L872-L875) · [Specialization](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L697-L701) | Section “Statement” supplies the finite splittings. This application takes the three indicated spaces in the fixed CM and Weil setting. | The kernel spaces and their characters need this datum to be defined. |
| Splitting $`b\sqcup a\simeq n`$ and a rank gap $`2d`$ with $`d`$ a nonnegative integer | [Rank inputs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1051-L1054) | The splittings in “Statement” give $`\lvert n\rvert=\lvert b\rvert+\lvert a\rvert`$. Impose $`\lvert a\rvert=\lvert b\rvert+2d`$ with $`d\in\mathbb Z_{\ge0}`$. | An odd or negative gap does not supply the required $`d`$ or the stated $`L`$-value product. |
| Negative-sign count $`q(W)=q(I_a)+q(V')`$ | [Sign input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1051) | The $`m\sqcup l`$ and $`p\sqcup l`$ sign splittings give $`q(W)=q(V')=\lvert l\rvert`$. The standard $`I_a`$ has zero negative signs. | The two signatures must agree in this count for the theorem to apply. |
| Lower bound $`2q+2\le \lvert n\rvert`$, and $`\lvert n\rvert\le 2q+2\mu_\tau`$ for an integer $`\mu_\tau`$ at every infinite place | [Rank and weight inputs](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1052-L1055) | Impose $`\lvert n\rvert=2\lvert l\rvert+2s_0`$ with $`s_0\in\mathbb Z_{\ge1}`$. Set $`\mu_\tau=d_\tau+s_0`$ with $`d_\tau`$ the nonnegative determinant count in “Statement”. Then the lower bound follows from $`s_0\ge1`$ and the upper bound from $`d_\tau\ge0`$. Both may be equalities. | The required lower or upper inequality can fail, or the weight can cease to be integral. |
| Prescribed real Schwartz vector on $`(V',W)`$ | [Input and witness](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L729-L734) | The application above uses the polynomial-Gaussian vector of $`Q_0`$ and the polynomial Fock moment lemma. The theorem supplies $`v`$ on the other side. | An arbitrary Fock vector need not satisfy the moment bounds used to apply exchange. |
| Nonzero modulus with nonempty support separated from its conjugate | [Modulus type](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/Defs.lean#L207-L213) · [Nonempty support](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L323-L328) | The ideal in the application is nonzero, proper and coprime to its conjugate. | A proper level alone can include both primes of a conjugate pair, as the example below shows. |
| Input character tame at precisely this support, with the prescribed integer weight and residue character | [Tame predicate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/ClassField/HeckeCharacter/TameModulus.lean#L323-L328) · [Inverse and twist](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L735-L740) | The tame products for $`\alpha_0`$ and $`\nu^{-1}`$ are $`\chi`$ and $`\chi^{-1}`$, respectively. The weight of $`\nu^{-1}`$ is $`\mu_\tau`$. | A character of the right infinite weight can have the wrong support or a different finite multiplier. |
| Product of the two space characters equals the inverse base change of the input character | [Product condition](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1060-L1061) · [Even-rank criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L859-L870) | The splitting characters on $`I_a,V'`$ are $`1,\alpha`$. Their product is $`\alpha=\nu\upsilon^{\lvert n\rvert/2}`$, since $`\lvert n\rvert/2=\lvert l\rvert+s_0`$. The criterion for the even total rank $`\lvert n\rvert=\lvert a\rvert+\lvert b\rvert`$ gives the required identity for their space characters. | The Weil characters of the two kernels need the identity to compare their theta integrals. |
| Matched finite functions on the full residue ring | [Matching input](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L1062-L1068) · [Matching predicate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/LinearAlgebra/PartnerAlgebra.lean#L70-L88) | The application specifies the two supports and the determinant relation, which is $`\operatorname{AreMatched}(\top,\sigma,\chi^{-1},\Phi,\Psi)`$. | The theorem gives no identity for independently chosen finite functions. |

The general exchange theorem gives

```math
|c|^2=C\,\operatorname{lValueProd}_{\mathfrak m}(\nu^{-1},d)\ne0,\qquad C>0.
```

The product consists of the modulus norm factor $`(\prod_{w\mid\mathfrak m}\mathrm Nw)^{d^2}`$ and the squared absolute values of the partial $`L`$-values indexed by $`1,\ldots,d`$, with the modulus places and their conjugates omitted. Returning from the kernel character $`\alpha`$ to $`\upsilon^{|l|}`$ puts the factors $`\alpha_0(\det h)`$ in the class sum and $`\alpha_0(\det g)\alpha_0(\det x)^{-1}`$ on the integral side. The transported constant $`c'`$ may vanish. [Full explicit exchange theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L673-L755) · [Even-rank space-character criterion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L859-L870) · [Liu, proof of Corollary 31.3](https://hexagonmath.org/pdf/2611.01236v1#page=284)

## 5. A calculation by hand

Take one infinite place and $`p=a=1`$, so $`m=2`$. Write

```math
\eta=(u\ v),\qquad X=(x\ y).
```

The stacked determinant is

```math
S_\eta=\det\begin{pmatrix}u&v\\x&y\end{pmatrix}=uy-vx.
```

The standard frames $`\eta_0=(1\ 0)`$ and $`\eta_1=(0\ 1)`$ give $`S_{\eta_0}=y`$ and $`S_{\eta_1}=-x`$. Thus

```math
S_\eta=uS_{\eta_0}+vS_{\eta_1}.
```

This is the two-dimensional shadow of the common polarisation (3).

The circle projection itself can be checked without approximation. For

```math
F(z)=2+3z+5z^2,
```

```math
\frac1{2\pi}\int_0^{2\pi}F(e^{i\theta})\,d\theta=2,
```

because each nonzero Fourier mode integrates to zero. The same calculation fails if the full circle is replaced by a semicircle:

```math
\frac1\pi\int_0^\pi 3e^{i\theta}\,d\theta=\frac{6i}{\pi}\ne0.
```

The dropped hypothesis is the complete circle average. The unwanted mode survives, so evaluation at zero and the determinant-line projection no longer follow.

The modulus condition also has a short test. In $`\mathbb Z[i]`$,
$`5=(2+i)(2-i)`$. The two factors have norm $`5`$ and are not associates, so they
generate distinct prime ideals. The ideal $`(5)`$ is nonzero and proper and is
its own conjugate. Both primes are in the intersection of the two supports.
For $`(2+i)`$ the support is just $`(2+i)`$, and its conjugate has support
$`(2-i)`$. This passes the modulus test. The test says nothing about the
exchange identity for $`(5)`$.

## What remains for Theorem C

This note writes out the circle projection, cancellation of torus powers, common polarisation, and the formal passage from a given exchange identity to determinant data and a class sum. It retains these substantive inputs.

- The global exchange identity (4), including its analytic continuation and the comparison of theta integrals.
- The Weil transformation formulas, continuity and covariance of the theta functionals, and the rectangular Schur module span lemma used in (3).
- The existence and support properties of matched finite functions.
- The nonvanishing and quantitative formula for $`c`$ in the global specialization. Equation (5) leaves open whether $`c'`$ vanishes.
- The later use of the exchange at every turn of the lift grid.
- The height bounds for the resulting ratios, the regular family of twists, and the completion estimate that enter the determinant lower bound.

Accordingly, this note proves a transport step in C. It does not prove Theorem C or its determinant lower bound.
