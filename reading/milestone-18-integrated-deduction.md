# Milestone 18. Theta exchange and the peak in the comparison for Theorem C

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Work over the fixed CM extension $`E/F`$. Write $`[U(D)]=U(D)(F)\backslash U(D)(\mathbb A_F)`$, with the quotient Haar used by the theta integral. Ranks are over $`E`$, and signs are the signs of the Hermitian forms in their specified real coordinates. A real Schwartz vector has finite weighted Fock moments of every order.

There are three conclusions. The exchange identifies the two theta integrals on matched finite data with a nonzero coefficient whose squared modulus is a fixed multiple of an $`L`$-product. On a square of lifts this gives a comparison of weighted composites, with a numerator that may vanish. For the good forms in Theorem C, the peak argument makes the common period map injective. The undivided gluing identity then makes its twist scalar nonzero and gives the comparison on the lift range.

The [source map](milestone-18-integrated-deduction-map.md) identifies the revisions and follows all 26 audit rows.

## Hypotheses used in the deduction

| Input | Where it is used |
| --- | --- |
| Fixed Weil data, including the primitive $`5040`$th root, trace-one element, self-dual finite lattice, adapted splittings and integral unit of norm minus one | Mixed insertion, integral Witt on the self-dual test, vacuum factors and adjoint identification. The real conversion is $`\alpha_{0,w}=(2\pi\operatorname{Im}\tau_{j,w})^{-1/2}`$. |
| Rational and integral Witt, Landherr classification, square-locus Haar, derived-group strong approximation at a noncompact split place and idele Hilbert 90 | Identification and disintegration of supported classes, constancy of the integral in equal rank, and transport between spaces of the same ranks and signs. |
| Theta bounds for the two primitive supports, absolute summability after unfolding, continuity, real Fock slice and coherent-state identities, and normalized cone integration | Period comparison, integration of products and descent. For the cone image the smooth local Witt chart, compactly supported bump and Schwartz slice prescription are used below. |
| The split tame Hecke input, with positive integral values of $`L^\sharp`$ in the sense of its absolute-value definition, and the real-analytic extension of $`L^S(s,\nu)`$ nonzero at the specified integers $`s>-k`$ | The signed plane step uses positive arguments. The vanishing step uses the continued product on the stated strict interval. The $`L`$-factors omit $`S\cup\bar S`$. |
| The self-dual Fourier test, stable generation and finite matching, including the exact Step 27 bridge | The real period identifies a coefficient on one standard test. The tests and generation extend the identity to all integral standard rows, then to locally constant matched data. |
| Real edge averaging, Schwartz approximation, the primitive Gauss identity, surjectivity of principal-level reduction, and Rallis injectivity for the base lift and adjoint return | Passage from the exchanged kernels to the two composites, the reversed square, and the triangle on a nonzero base. |
| The carrier theorem, admissible field and size inequalities, short-basis and sparse-lattice bounds, real discrete-series reproduction and rapid decay, all-class theta reproduction in the stable range | The two peaks, a single finite approximant for all real shifts, and the passage from period tests to a contradiction. |
| The undivided three-exchange first-factor law and its fixed scale, gluing with the stated tuple metric, positive target dimension and its equal-multiplicity identification, injectivity of the good lift | Liu 34.6(c), 34.9, 34.14(a) and 36.3(b). The scalar law allows a zero numerator at entry. |

## From the period to the standard-row coefficient

Fix an even source rank $`n=2K`$, lower target rank $`a`$, auxiliary rank $`b`$, and $`a+b=n`$. Use the order fixed by the row splitting. At the top of the exchange let $`W_0=H\oplus W`$ have rank $`n+2`$, and let $`U^-`$ be the opposite of the auxiliary space needed in the final orientation. The top source is $`H^b\oplus W_0`$, of rank $`m=n+2+2b`$, the large target is $`U^-\oplus W_0`$, of rank $`b+n+2`$, and the small target is $`U^-`$, of rank $`b`$. The exponent on the large side is $`K+1`$. Descending $`b+1`$ planes leaves the pair of ranks $`(n,a)`$ and exponent $`a-K=K-b`$. If $`\operatorname{neg} W=\operatorname{neg} V+\operatorname{neg} U`$, the top target has $`\operatorname{neg} V+b+1`$ negative signs, since $`\operatorname{neg}(U^-)=b-\operatorname{neg}U`$. This is the count required for the $`b+1`$ adapted steps.

The central phase in the mixed model uses the half trace in the central coordinate, together with the mixed Heisenberg pairing $`\xi=x'c^*J`$, with $`x'=x_T^{-1}x`$ and $`x'q=\alpha_0Y`$. The Levi factor is the inverse space character times $`|\det q|^{\operatorname{rk}(\text{target})/2}`$, followed by the adapted vacuum. The central and line radical quotients use probability Haar. The unitary quotients carry the paired Haar. The coordinate for the line calculation is $`z=2t`$. Uniform short-pair decay and bounded denominators justify integrating the absolute sum of rational-frame terms before disintegration.

Use the square determinant test $`\chi^{-1}\circ\det`$ on integral units at $`S`$ and the given vacuum off the two reading sets. At an integral finite point the row substitution and target twist cancel, because the inverse determinant character of the substitution is paired with its reciprocal. At the conjugate reading the action uses $`g_{\bar S}^{\mathsf T}=g_S^{-1}`$. On the full square local group the weighted Haar uniqueness argument uses $`\nu^{\rm bc}(\det)|\det|^{(n+2)/2}`$, including nonunits in the valuation ring that are invertible in the local field. The twisted integrated value is invariant under all right translates supported on the split reading group. Derived-group approximation gives left $`\mathrm{SU}`$-invariance. On the determinant Levi, Hilbert 90 writes every norm-one determinant as $`u/\bar u`$. In equal rank the positive line integral depends on $`au`$ with weight $`\nu^{\rm bc}(au)|au|^{d+1}`$ when the lower rank is $`2d`$. Substitution on multiplicative Haar removes $`u`$. The value on the whole group is consequently its value $`I_0`$ at $`1`$. In rank zero the retained quotient mass is positive.

The real chart constructs the two Schwartz slices with a smooth Witt section and determinant-weighted bumps. The bump and vectors are fixed at weight $`\mu^+`$ before selecting the tame character. Its required positivity then identifies $`\mu^+`$ with $`\mu`$. At each real $`h`$, choose $`p(h)=\operatorname{diag}(u,q^{-1})`$ from $`h`$ before specifying any $`B,\beta,f,x,g,y`$. This choice moves the supported large frame back to $`x_0B`$. Where the second bump is nonzero its smooth inverse agrees with the inverse on the moved Gram. Thus the nonzero slices have a Gram represented by the small target at every real place.

For the real comparison set $`N_0=n+2`$ and $`j=N_0/2`$. Put $`\zeta=\det B`$ at infinity and $`1`$ at the finite places. At each real place $`d_w=\det B_w`$ is nonzero, and the comparison of profiles is

```math
\frac{|\prod_w d_w^{\,j+\mu_w}|^2}
      {\nu^{\rm bc}(\zeta)|\zeta|_{\mathbb A_E}^{\,j}}
 =\prod_w\bar d_w^{\,2\mu_w}.
```

The normalized complex module is squared. For $`d=1+2i,\ j=\mu=1`$, the numerator is $`25`$, the denominator is $`-3+4i`$, and the quotient is $`-3-4i`$. For the empty block the determinant is $`1`$. The product test uses characters $`(\gamma_0,\gamma_0\beta)`$ with $`\gamma_0=\nu^{-1}\upsilon^j`$, finite input $`f\boxtimes F_\chi`$, and translation $`x\oplus0`$. Integrating the square factor over $`[U(W_0)]`$ gives $`I_0`$ by constancy. The remaining test has $`(\gamma_0,\beta)`$ with data $`(f,x)`$. The period identity multiplies it by $`\rho(h)I_0/(\nu^{\rm bc}(\zeta)|\zeta|^{j})`$. It holds for every test after the chosen block translate, even at a zero test value.

The Gram $`J_{U^-}`$ determines the supported rational orbit at the self-dual test. Its stabilizer is $`U(W_0)(F)`$ on the large side and trivial on the small side. Disintegrate with the intermediate block quotient $`(U(U^-)\times U(W_0))\backslash U(U^-\oplus W_0)`$ and the paired Haar. In the supported term $`B=y^{-1}Y,\ \mathbf x=B_f`$, the matrix $`\mathbf x`$ is integral with unit determinant. The product $`\det q/\zeta=d_0\det y\det\mathbf x`$ leaves $`|d_0|^j`$ and $`\nu^{\rm bc}(d_0)`$, since the norm-one twist on $`y`$ cancels $`\nu(\det y)^2`$. At the finite places $`\chi(\det\mathbf x)^{-1}\nu^{\rm bc}(\det\mathbf x)=\chi(\overline{\det\mathbf x})^{-1}`$. The quotient comparison multiplies common test values, giving

```math
A_{\rm L}=C_{\rm top}A_{\rm S},\qquad
 C_{\rm top}=R_\rho\,(\kappa_{\rm L}/\kappa_{\rm S})|d_0|^j
                 \varepsilon\,\nu^{\rm bc}(d_0)I_0.
```

The unit phase $`\varepsilon`$ and adapted vacuum ratio come from the common frame. A nonzero supported multiplier and the integrable unfolded term show that the integral $`R_\rho`$ of the fixed weight is finite and positive. If every multiplier vanishes, the unfolding already gives zero and one uses the fixed nonzero scale of the zero branch. This comparison uses neither a quotient of pointwise test values nor a quotient by $`I_0`$.

Subtract the scaled small integral. On the self-dual pair with standard finite dual frame its tested coefficient vanishes by this comparison. Outside the represented class, the real support kills the corresponding coefficients at every invertible $`\beta`$ with a failing place and any Levi parameter $`q_0`$. The Fourier index is $`\mathbf j\beta`$, with $`\mathbf j`$ from the fixed Weil data. The two line means and the least dual index give the integrality of the adjusted Gram $`Q_G`$ and its inverse off the selected conjugate pair. At the paired readings glue to $`\delta^{-1}\mathbf j\beta`$ and its inverse, where $`\delta=\mathbf j\kappa\bar\kappa`$ in the Fourier test. Local shear, integral Witt, rational Levi transport and Landherr give the other coefficients needed for the equivariant difference. The weighted Gauss projection is nonzero on primitive columns and stable generation transports the reference test to all integral standard rows. In the separate all-negative sign case the rotation exponent $`N-n_-+\mu(w)>0`$ at source rank $`2N`$ kills the fixed Schwartz test by the compact mean. This case gives the zero-period vanishing for arbitrary large Schwartz inputs with the indicated signs. $`C_{\rm top}=0`$ makes the large side zero and can leave the small integral nonzero.

## Two descent arguments and the common vector

Set $`Q=\prod_{w\in S}q_w`$ and

```math
L_*(d)=Q^{d^2}\prod_{i=1}^d|L^S(i,\nu)|^2,\quad
 L_*(0)=1,\quad L_*(-d)=L_*(d)^{-1}\qquad(d\ge0).
```

Let $`\ell`$ be the input ratio $`|I_0|^2/L_*(K+1)`$. At the top the squared coefficient law is $`D'|c'|^2=L_*(K+1)\ell`$, with $`D'`$ the reciprocal square of the fixed nonzero scale in the coefficient comparison. Take the probability line mean on both sides. The small sum keeps isotropic columns. At $`\bar S`$ the multiplier on each nonzero isotropic term is detected by the full-rank transposed datum, so its mean is zero. The zero term gives $`\kappa_{\rm vac}\ne0`$ times the lower small standard integral. The large-side measure has the target density $`|a|^{r+1}`$ for lower target rank $`r`$. In Poisson the coordinate is $`\bar a^{-1}`$, with one module factor, both zero terms absent, Gauss modulus $`Q^{-1/2}`$, and the inverse conjugate-place uniformizer module $`Q|\alpha_0|`$.

| Lower exponent $`e`$ | Signed argument | Positive argument and its use |
| --- | --- | --- |
| $`e\ge0`$ | $`e+1=x`$ | Use the cone at $`x=e+1`$. At the equal-rank constancy step the identity can use any $`u`$. |
| $`e<0`$ | $`e+1=1-x`$ | Use the dual cone at $`x=-e`$ and $`u=1`$. At $`e=-1`$, $`x=1`$. |
| Upper period assumed zero, either sign | $`e+1>-k`$ in the positive-side analytic identity | Continue that whole identity at $`e+1`$. The cone section was chosen for the lower vector before evaluation. |

In the exchange descent the line coefficient $`\varsigma`$ has modulus $`C_\beta Q^{x-1/2}|L^S(x,\nu)|`$, $`C_\beta>0`$ fixed for the branch. Thus $`|\varsigma|^2 L_*(e)=C_\beta^2 L_*(e+1)`$. For $`e\ge0`$ the exponent difference is $`2e+1`$. For $`e=-2,\ Q=5`$ with unit $`L`$-magnitudes the reciprocal branch is $`125\cdot 5^{-4}=1/5=L_*(-1)`$. The lower coefficient and normalization are $`c=c'\kappa_{\rm vac}/\varsigma`$ and $`D=D'C_\beta^2/|\kappa_{\rm vac}|^2`$. Substitution gives $`D|c|^2=L_*(e)\ell`$ and allows $`c'=0`$. The fixed rows are lifted by the integral adapted dual block. Removing the $`b+1`$ planes with even source rank at each step preserves $`\ell`$. The nested zero slices recover the original auxiliary vector.

For the cone image, write the isotropic line frame in the compact and Levi coordinates $`(k,a)`$. On a bump supported near that frame the smooth Witt section moves the frame by the real scalar $`a`$ after the compact action. Prescribe a Schwartz upper slice whose lower zero term is the given lower vector translated by this section. The phase $`\prod_w(a_w/|a_w|)^{2\mu_w}`$ cancels its inverse in the translated zero term. The remaining scalar is $`\rho(k,a)|a|^s`$, with $`\rho`$ the nonnegative bump times the positive module power $`|a|^{\operatorname{rk}(W)/2}`$. The bump bounds the local $`|a_w|`$ away from zero and infinity and is positive near the identity. The Mellin integral $`B(s)`$ is strictly positive and analytic for real $`s`$; for local differentiation one can also dominate it by its moments at $`s-1,s+1`$. The absolutely integrable theta formula for $`s>0`$ and invariance under the real target translate give $`I(\operatorname{cone}_s v')=B(s)I(v)`$, on the paired quotient and with the same standard data. The positive multiplier and the upper section precede the character.

To obtain a nonzero vector for a particular character, let $`J`$ be definite of rank $`2k`$ and $`Y=H\oplus J`$. Suppose every vector on $`(Y,Y)`$ has zero integral at identity and hence at every source point. For fixed small-target parameters, factor each coherent state into small and equal-rank components. The bounded small functional applied to its component times the large-component state can be integrated against the Schwartz test using $`\pi^{-D}du`$. Every weighted moment of the folded vector is finite by a polynomial bound in the coherent-state coordinate. Compare pointwise in the equal-rank target variable to the theta test of that folded vector, then integrate. This gives the zero period for **all** upper vectors of the top pair $`(H^{2k}\oplus Y,J^-\oplus Y)`$, with $`\rho=1`$ and the block translate set to identity before the remaining tests. The sign condition makes the large standard integral zero. Transport yields ranks $`(2k+2j,2j)`$ at $`j`$ attached planes, both negative counts $`j`$, and lower exponent $`e=j-k`$. At each step continue the positive-side product

```math
\mathcal Z(s)=\varepsilon_+|\alpha_0|^sQ^{s-1/2}\Lambda(s)B(s)I
```

from $`s>1`$ to the required integer $`s=e+1>-k`$. The factors before $`I`$ are nonzero. The lower integral $`I`$ must vanish at every vector, standard row and source point. For $`k=2`$ the last step is at $`-1>-2`$, while the exchange step for that exponent used $`x=2`$. At rank $`(2k,0)`$ identity fixed rows and vacuum $`1`$ give the positive mass of $`[U(0)]`$. This rules out the assumed zero period for that character.

The orientation and stable extension can be used with the input ratio $`\ell`$ allowed to vary with the character. They precede uniform positivity. Multiply the large-side $`(\gamma,\gamma)`$ reading by $`\gamma(\det g)`$ to get the $`(\gamma,1)`$ reading, where $`\gamma=\nu^{-1}\upsilon^K`$. For the opposite auxiliary target the adjoint transposes the finite datum at $`\bar S`$, uses the integral norm-minus-one unit, and transports quotient Haar. The determinant factor gives the same conversion on the small side to the $`(U,W)`$ source integral with $`(\gamma,\gamma)`$. Absorb the unit phase into $`c`$.

On definite $`J`$ use the same input vector on $`(H\oplus J,H\oplus J)`$ and its ratio $`r`$ in the orientations $`(J,J,0)`$ and $`(J,0,J)`$, with exponents $`k,-k`$. The first has an empty fixed row and the square determinant test. The second has identity fixed rows and the same square test. Fubini on $`[U(J)]^2`$ compares the common polynomial and finite datum, with the output of the first exchange becoming the input of the second. The two $`[U(0)]`$ masses and the same positive $`[U(J)]`$ mass cancel, and the adjoint phases have unit modulus. The product $`\xi`$ of the two coefficients after phases is the fixed scalar from the zero-dimensional real test. Multiplying their laws gives $`r^2=A_+A_-|\xi|^2`$, since $`L_*(k)L_*(-k)=1`$. Nonnegativity makes $`r`$ character-independent for this vector, even at zero. For instance $`r=4`$ corresponds to the product $`16`$. In a nonempty family fix a vector with positive ratio at one character, then keep it for all characters.

Adding a plane to a lower equal pair of rank $`2d`$ uses the section scaled by $`B(d+1)^{-1}`$. The upper constancy and the line law give a squared-norm factor $`C_\beta^2 L^\sharp(d+1)^2`$. The denominator ratio is $`L_*(d+1)/L_*(d)=L^\sharp(d+1)^2`$, leaving $`C_\beta^2`$ independent of the character. Transport at equal signs gives the same normalized value by a unit phase and constancy at the translated point. This works at each of the $`q`$ added planes for $`W`$ of rank $`2k+2q`$ with $`q`$ negative signs and $`k\le\mu(w)`$ at every place. The empty family accepts the vacuum and the scalar $`1`$ with no character evaluation.

## Exchange on matched data and the grid

For the final exchange take $`N=a+b,\ a=b+2t`$, $`t\ge0`$, and $`q=\operatorname{neg} W=\operatorname{neg} V+\operatorname{neg} U`$ with $`2q+2\le N\le 2\mu(w)+2q`$. Fix the input real vector on $`(U,W)`$. The preceding argument gives $`C_0>0`$ as the common ratio at rank $`N+2`$. The standard-data law is $`C_1|c|^2=C_0 L_*(t)`$. A character in the admitted family makes the right side positive, forcing $`C_1>0`$ and $`c\ne0`$. The shared $`C=C_0/C_1>0`$ and upper Schwartz vector precede the modulus and character. Each admitted character and modulus then has a $`c`$ with $`|c|^2=C L_*(t)`$. When there is no admitted character, there is no instance of the coefficient to choose.

Step 27 applies after standard-data vanishing. The row and column supports admit a right and left inverse, respectively. On a common section the column determines the integrated large value by target invariance. The difference is equivariant with local weight $`\chi_\nu(\det g_S)|\det g_S|^{N/2}`$ on the row translate and the common lift factor $`(\upsilon(\det g_S)|\det g_S|^{1/2})^{-b}`$. The column translates by $`g_S^{-1}`$ on its left argument. The determinant weight precedes restriction to residue units. One standard generator has an integral left inverse and multiplicity one in the stable kernel of the difference. Surjective reduction and lifting of one-sided inverses bring the conclusion to $`R=\mathcal O_E/\mathfrak m`$. Here $`\mathfrak m`$ has nonempty split support disjoint from its conjugate, with local character $`\chi`$ on units. A common change of integrated twists from $`(1,\gamma)`$ to $`(\alpha,\gamma\alpha^{-1})`$ multiplies both kernels by $`\alpha(\det g)^{-1}`$. The exchange scalar survives this change.

For $`k_0\in\mathrm{GL}_N(R)`$, take the last $`a`$ rows $`x=(x_1,x_2)`$ of $`k_0^{-1}`$ and the first $`b`$ columns $`y=(y_1;y_2)`$ of $`k_0`$. The identity $`\det y_1=\det x_2\det k_0`$ makes the two unit cuts equivalent. The equation $`xy=0`$ gives $`x_2^{-1}x_1=-y_2y_1^{-1}`$ on those cuts. With a common function $`f`$ on this graph coordinate, multiply the row and column values by $`\chi^{-1}(\det x_2)`$ and $`\chi^{-1}(\det y_1)`$, respectively. This gives $`\Phi(x)=\chi(\det k_0)\Psi(y)`$ and fixes the signs of the graph frames $`(B,1),(1;-B)`$.

In the square $`W=U_1\oplus U_2`$ and the intermediate nodes have ranks $`a`$ and $`b`$. The upper edge pairs are $`(a_i,b_i)`$, lower ones $`(b'_i,a'_i)`$, with $`a_1a_2=a'_1a'_2=b_1b'_1=b_2b'_2=\gamma`$ as norm-one characters. Thus $`\eta=b_1/b_2=b_2'/b_1'`$. Each product of the two kernels is its combined kernel times $`\eta(\det g_2)`$. Pair the output on $`U_2`$ with $`z`$ using its conjugate type $`\bar z`$ under the integral. Both primitive supports and rapid decay give absolute Fubini on $`[U_1]\times[U_2]`$ with the original quotient Haar. The upper real vector is approximated by polynomial products. Real averaging on the fixed edge types produces one scalar for all finite data and twists. One nonzero prescribed pairing determines its limit $`\kappa`$. If all prescribed pairings are zero, continuity gives zero from the upper vector as well and one takes $`\kappa=0`$. Therefore

| Route | Oriented edges and types | Matrix point datum |
| --- | --- | --- |
| Through $`A`$, rank $`a`$ | $`(U_1,A):e_1\to e`$ and $`(U_2,A):\bar e_2\to\bar e`$ | Columns $`x_1,x_2`$ in endpoint order. Apply the first lift and then the transpose of the second. |
| Through $`A'`$, rank $`b`$ | $`(A',U_1):\bar e'\to\bar e_1`$ and $`(A',U_2):e'\to e_2`$ | Rows $`y_1,y_2`$ in the same endpoint order. Apply the transpose of the first lift and then the second. |

The endpoints of the triangle are $`(i,n+1),(i+1,n+1)`$, and its intermediate nodes are $`(i,n+2),(i+1,n)`$. Its block increments are $`t-z`$, with $`z=0`$ twisted and $`z=1`$ untwisted. The two horizontal edge characters have index $`i+n+1`$. With their complementary characters the product reads the rank twist of $`(\nu\vartheta^{n+1})^{-1}`$ for the quotient-pair character $`\nu`$. For $`z=1`$ the extra twist is $`1`$. The reversal scalar transports the appropriate endpoint and contributes a unit character value. In the source inner-product orientation the collected factor is $`c_0(\gamma_F\kappa/c)\eta_{\rm shift}c_1`$, which is conjugated if the inner-product identity is conjugated.

```math
\sum_y\Psi(y)\Theta'(y)=\frac{\kappa}{c}\sum_x\Phi(x)\Theta(x),\qquad
 |\mathrm{GL}_b(R)|L'\binom{1}{-B}
   =\frac{\kappa}{c}|\mathrm{GL}_a(R)|L(B,1).
```

The second equality counts bases after cancelling the determinant characters on each graph. At local length $`\ell_w`$ the extra factor in rank $`d`$ is $`q_w^{(\ell_w-1)d^2}`$. On the two sides the covariance is respectively left multiplication of $`x`$ and right multiplication of $`y`$.

| Consumer | Further calculation and needed domain |
| --- | --- |
| Triangle | Insert the block with datum $`p(-u)/\vert R\vert ^{\vert N_0\vert \vert T\vert }`$ at $`(u,s;0,1_T)`$. The shear has determinant one and the sum over $`s`$ cancels this denominator. The two graph group orders are relative principal indices. The adjoint commutation has $`1/\bar\beta=\kappa/c`$ with the zero-commutation convention if $`\kappa=0`$. Injective base lift, injective adjoint return to the next base copy and an actual nonzero base vector force nonzero ordinary commutation on that branch. |
| Reversed square | The exchange gap is zero so $`L_*(0)=1`$. The conjugate datum still transforms with signed transpose, inverse scalar translation, and Gauss factor $`\vert \gamma_F\vert ^{-2}=\vert R\vert ^{\vert T\vert (\vert T\vert +2\vert N_0\vert )}`$. The equal-rank graph orders cancel. The final flag index is a separate factor $`[K_0:J]=C_J(\mathrm{Nm}\,Q)^d\delta(\vartheta)^m w_m/(w_0w_1^m)`$ and the class inner product keeps the weight dimension. |
| Off-diagonal turn | The line is empty with one term. The old period is $`(\kappa/c)`$ times the new period for the preserved path data. |
| Diagonal turn | The finite Fourier line has $`\vert c_{\rm line}\vert ^2=\vert R\vert ^{-\operatorname{rk} S_0}`$. The transferred denominator is $`c/c_{\rm line}`$, and the line costs at most its number of column vectors. Both turns allow zero numerator. |
| Chain Gram normalization | Divide by the trivial-twist normalization only in its nonzero branch. At zero, the squared Gram norm and injectivity of the trivial chain force the form space to be zero. The operator identity then holds on that zero space, with the scalar chosen by the nonnegative ratio formula. |

## The peak and the comparison on good forms

Write $`b_0`$ for the size parameter called $`b`$ in the peak chapter, to distinguish it from the auxiliary rank above. Put $`n_*=2ft^3`$ with the peak chapter's rank bound $`t`$ and $`f`$ infinite places. The proof begins with two potentially different peak points. A nonzero bounded form has a point strictly above half its supremum. The carrier is automorphic at level $`(\sqrt{-d})`$; the conjugate of the good form is read at $`(M\sqrt{-d})`$ and with its transported sign-block weight. The transvection bound gives minima $`(5b_0\sqrt{b_0})^{-1/2}`$ and $`(5b_0b_0^{23})^{-1/2}`$ using $`\sqrt d\le\sqrt{b_0}`$, $`M\sqrt d\le b_0^{23}`$. Their product is $`b_0^{-51/4}/5\ge b_0^{-13}`$ for $`b_0\ge625`$, with equality at $`625`$. Padding by the definite identity blocks does not lower the capped minima.

Fix a carrier peak $`g_1`$, a padded good-form peak, and the admissible padded polynomial $`P`$. The normalized trace mean modulo $`\varpi^2`$ constructs one datum for the pair of base points and $`P`$. This gives a simultaneous approximation to the Fock coefficient on both real groups. The zero displacement is that coefficient with no added volume. The nonzero displacements, including their differences, are at least $`b_0^6`$ apart by the two minima and the integral denominator $`q_1\alpha`$. The inverse-power Gaussian bound and the packing sum cost at most $`b_0^{-20n_*}(\|h'\|\|h\|)^{6n_*}|c_P(1,1)|`$. The short-basis multilinear expansion and finite trace-character expansion express the resulting carrier integral as a linear combination of the same allowed first factors for every real shift of the good-form point.

For the carrier weights, the entries on positive and negative signs of $`\varphi,u_1,u_2,u_3`$ are respectively $`(0,3m),(-\Delta',6m+1),(\Delta',L+r+2m),(0,L+r+11m+1)`$. The sum of the first three gives $`u_3`$. The sign-block determinant factors give $`c_P(h',1)=c_P(1,1)m_{u_2}(h')\overline{m_{u_3}(h')}`$ in the fixed Haar. Reproduction gives the bounded model value $`F_0(1)=c_P(1,1)\varphi(g_1)J\ne0`$ with $`J=\int|m_{u_3}|^2>0`$. The strict carrier peak bounds $`|\varphi|`$ by $`2|\varphi(g_1)|`$. For $`b_0\ge2^{25},\,t\ge14`$, the rank, degree and gap estimates with Schur normalization give $`\int |m_{u_1}(h')|\|h'\|^{6n_*}dh'\le b_0^{n_*}J`$. After integrating the sparse error the tolerance is

```math
\delta=2b_0^{-19n_*}|F_0(1)|
```

with the remaining growth $`\|h\|^{6n_*}`$.

Suppose every good-form period against every choice of first factor and complementary kernel vanishes. At level $`\varpi^2`$ apply reproduction in the stable range $`2r<R_2`$. Test a tuple at each class with the conjugate of each Weyl coordinate in that class and zero at other classes. This produces all the real orthogonality conditions also for any combination of the first factors. Let $`Y_0=\bar y`$ for a putative nonzero good form $`y`$, and let $`z`$ be a peak. The compact circle rotations are all peaks of the same absolute value. Fix the approximant $`K_z`$ at angle zero. For every angle use that angle's orthogonal approximant only to bound its difference from $`K_z`$ by $`2\delta\|h\|^{6n_*}`$. Integrate the fixed $`K_z`$ against the weight-adjusted conjugate of $`Y_0(zr_\theta h)`$, the minor quotient and probability circle Haar. The weighted integral bound gives $`4\delta |Y_0(z)| b_0^{n_*}I_u`$, where $`I_u=\int|m_u|^2>0`$ in the same real Haar. The circle projection and reproduction give $`\overline{Y_0(z)}I_u K_z(1)`$ for the averaged integral. The fixed integrand has a joint majorant. Dividing by $`|Y_0(z)|I_u>0`$ and adding the approximation at identity give $`|F_0(1)|\le(4b_0^{n_*}+1)\delta`$. With $`B=b_0^{n_*}>10`$, the multiplier $`(8B+2)B^{-19}<1`$, contradicting $`F_0(1)\ne0`$. Hence the period tests separate good forms.

For gluing, import the undivided first-factor law of the three exchanges, $`c'_\vartheta\Xi_{\vartheta,i}=c''\mathcal F_i`$, with $`c''\ne0`$ fixed. Its norm formula $`|c'_\vartheta|^2=C_{\rm gl}/\Gamma_j(\vartheta)`$ uses the product of the three nonzero Hecke factors and initially allows $`C_{\rm gl}=0`$. The gluing identity is $`c'_\vartheta G_\vartheta^*\Theta_\vartheta=\Theta^\circ`$ at every twist including the trivial twist. Testing $`\Theta^\circ y=0`$ in a single choice $`i`$ retains the corresponding period with the nonzero scale $`M^{l_1}c_g\#\bar J^1c''`$. The peak argument therefore gives injectivity. The dimension identification gives $`d_T>0`$ on this very space, so $`c'_\vartheta=0`$ would make an injective map zero on a nonzero space. This proves $`c'_\vartheta\ne0`$ before any division.

In the fixed tuple inner product set $`d_G=n_{\rm Aut}h_k^2>0`$ and $`U_\vartheta=d_GG_\vartheta G_\vartheta^*`$. Use both factors in the inner product to obtain

```math
\Theta_\vartheta^*U_\vartheta\Theta_\vartheta=\rho_\vartheta U^\circ,
 \qquad U^\circ=d_G|c'_1|^{-2}(\Theta^\circ)^*\Theta^\circ,\qquad
 \rho_\vartheta=\frac{|c'_1|^2}{|c'_\vartheta|^2}
               =\frac{\Gamma_j(\vartheta)}{\Gamma_j(1)}>0 .
```

This is Liu 34.14(a). The shared operator is positive definite by injectivity. The adjoint $`\Theta_\vartheta^*`$ kills the perpendicular complement of its range $`Z_\vartheta`$. Conjugating the compression to $`Z_\vartheta`$ by the injective lift and using the Gram operator therefore gives

```math
\det(\Theta_\vartheta^*\Theta_\vartheta)\,
 \det(\operatorname{pr}_{Z_\vartheta}U_\vartheta|_{Z_\vartheta})
 =\rho_\vartheta^{d_T}\det U^\circ\ne0 .
```

The consumer is Liu 36.3(b), with injectivity from 30.5(a) and the dimension from 23.2. Liu 35.4 supplies the local hyperplane sum for the false-lift argument, a separate property from this determinant identity.

The two nonzero scalars in this chapter have different domains. The positive common ratio proves $`c\ne0`$ on a matched square. Separation of good forms and positive dimension prove $`c'_\vartheta\ne0`$ for the comparison. The general square and the two turns still admit $`\kappa=0`$. The author reading (earlier editorial record) records the finite branch controls and the hypotheses at these joins.
