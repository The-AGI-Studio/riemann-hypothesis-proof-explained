# The conjugate jet bound

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

An ordinary derivative of order $`r`$ carries a factor $`r!`$. In the chain estimate the factorials can be charged row by row, after conjugating the coefficients. We prove the scalar and Schur-matrix bounds of Liu's Theorem 17.3 from the conjugation and bounded-vacuum inputs in Theorem 17.2. These are bounds on one jet before the class sum and the last branching map. [Liu, §§17.1–17.2](https://hexagonmath.org/pdf/2611.01236v1#page=97)

## Data and hypotheses

| Symbol or hypothesis | Meaning and use |
| --- | --- |
| $`K,E,\Phi,f,q_1`$ | $`K=\mathbf Q(\sqrt{-d})`$, $`E=K(\zeta_{q_1})`$ at the fixed tower level, $`\Phi`$ its infinite places and $`f=\#\Phi`$. The Hermitian spaces are standard positive definite of source and target ranks $`n<n'`$. The Hom space has $`nn'`$ coordinates over $`E`$, hence $`D=fnn'`$ complex coordinates in the integral below. [Field and period][period] |
| $`\Omega,\mathfrak a,c`$ | The positive real $`\Omega=\exp(\gamma-\Re L'/L(1,\chi_K))\,2\pi/\operatorname{rd}(E)`$ is fixed by the data. The base jet scale is $`\mathfrak a=\text{periodFactor}\cdot\text{areaScale}/\text{cmPeriod}`$. We take jets at scale $`c\mathfrak a`$. The scale after conjugation has squared modulus $`\Omega^{-1}`$ before inserting $`c`$. [Base scale][scale] · [Conjugation][conj] |
| $`\mathcal F,B,g,h`$ | The datum $`\mathcal F=\sum_x r_x T_x\theta^\circ`$ is a finite combination of finite Heisenberg translates of the integral vacuum, with $`\sum_x\vert \upsilon(r_x)\vert \le B`$ for every coefficient automorphism $`\upsilon`$ of $`\mathbf C`$. Move it at arbitrary finite unitary points $`g,h`$ under the pair Weil action $`W(g,h)`$ with the two weighted automorphic characters and their tame parts. [Vacuum combinations and pair action][combination] |
| $`\sigma,Q,T,L,w,A`$ | $`\sigma`$ is any automorphism of $`\mathbf C`$. $`Q`$ is a polynomial on the $`D`$ coordinates, $`L`$ a nonnegative integer and $`A\ge0`$. Require $`T\ge \vert \sigma(c)\vert ^2/\Omega`$ and $`\vert \sigma(Q(z))\vert \le A e^{w+LR}`$ whenever $`\sum_i\vert \sigma(z_i)\vert ^2\le T(2L+2)R`$. For the matrix result use $`L\ge1`$. [Growth condition][growth] |
| $`\kappa,e_b,e`$ | $`\kappa(\tau,h)`$ counts columns of height $`h`$ at $`\tau`$. There are no columns strictly between heights $`n`$ and $`n'`$. The source determinant exponent is $`e(\tau)=e_b(\tau)+\kappa(\tau,n)`$. At $`\tau`$ the lengths $`\lambda_{\tau i}`$, $`0\le i<n`$, count columns with $`i<h<n'`$. Full target height is carried by the weight and contributes no jet variable. Source-height columns contribute their minors to the polynomial. [Growth exponent and lift weight][schur-growth] |

For the pointwise conjugated-vacuum bound write

```math
C=C_0(q_1nn'+1)^2,
```

where $`C_0`$ is the fixed constant in the pinned construction. It includes the integral-vacuum conjugate bound, $`2d+6`$ from the moved unit vacuum, and fixed cyclotomic and period terms. The inputs used below have the following scope. [Constant][constant]

| Input used in the proof | Exact scope |
| --- | --- |
| Semilinear conjugation on the finite part | For $`\sigma`$ over $`K`$, a single semilinear map $`\Lambda`$ relates jets at $`\mathfrak a`$ to jets at $`t`$, with $`\vert t\vert ^2=\Omega^{-1}`$, after the permutation of infinite places induced by $`\sigma`$. The construction starts with the CM relation for a spanning system of translates. Injectivity of the nonzero-scale jet map on the finite part descends the rule to that span. The Heisenberg character law and the Weil multiplier give the transport of the translated vacuum. [Liu, Lemma 17.1 and Theorem 17.2(a)–(b)](https://hexagonmath.org/pdf/2611.01236v1#page=97) · [Spanning translates][cm] · [Conjugation][conj] |
| Bound for the moved integral vacuum | For $`F=\varrho(\mathrm{fin}(x))\omega(1,k)\theta^\circ`$ at any finite translation and unitary point, $`\vert (\Lambda F)(\mathrm{real}(y))\vert \le e^C`$ for all $`y`$. The source first bounds the scalar relating the integral vacuum image to a unit vacuum using the finite conjugate values. It then uses the packing bound on the supported lattice for a Weil translate of the unit vacuum. The vacuum bound and packing estimate enter as named inputs. [Liu, Theorem 17.2(c)](https://hexagonmath.org/pdf/2611.01236v1#page=98) · [Vacuum packing][packing] · [Uniform conjugate bound][vacuum] |
| Fock pairing and Gram norm | The normalized real theta pairing evaluates a polynomial jet against $`\bar y`$ with the factor $`\exp(-\Vert y\Vert ^2/2)`$ and Lebesgue measure divided by $`\pi`$ per complex coordinate. The Weyl Gram form is induced by the tensor product of exterior powers with orthonormal coordinate wedges. These are the normalizations of the scalar and matrix proofs. [Real theta pairing][pairing] · [Jet identity][jet] · [Gram norm calculation][gram] |

The earliest CM input used without a reconstruction here is the one-curve conjugation law in Liu's Theorem B.22. Proposition 13.14 applies it to the theta products to build the spanning system of translates. Lemma 13.2 supplies the separate injectivity of the jet map on the finite part. The scalar and Schur bounds use Theorem 17.2 at this boundary. [Liu, Proposition 13.14](https://hexagonmath.org/pdf/2611.01236v1#page=65) · [Spanning-translate declaration][cm]

## Scalar derivatives after conjugation

Let $`\sigma'`$ be $`\sigma`$ or its composition on the output with complex conjugation, chosen to fix $`K`$. The field $`K`$ is imaginary quadratic, so this choice is always possible and $`|\sigma'(z)|=|\sigma(z)|`$ for every $`z`$. In particular the growth hypothesis and scale bound also hold for $`\sigma'`$. In the rest of the scalar proof write $`\sigma`$ for the automorphism over $`K`$. [Reduction to $`K`$][fix-k]

For each translate $`T_x\theta^\circ`$, moving by the two finite points gives $`F`$ of the form in the vacuum input, multiplied by $`a(\det h)b(\det g)^{-1}`$ and a finite-order Heisenberg phase. The two weighted characters give a product of modulus one under the conjugation over $`K`$, and the phase stays a root of unity. We can therefore estimate $`F`$ and charge the coefficient $`|\sigma(r_x)|`$ afterwards. [Pair action and character norms][combination]

Write $`J_a(F)`$ for the Taylor series at scale $`a`$, and $`j_Q(F;a)=Q(\partial)J_a(F)(0)`$, with ordinary derivatives. On a monomial $`Q=X^\alpha`$ the evaluation is $`\alpha!`$ times the coefficient of $`X^\alpha`$, where $`\alpha!=\prod_i\alpha_i!`$. Changing $`a`$ to $`ca`$ multiplies the coefficient by $`c^{|\alpha|}`$. Thus the scalar $`c`$ can be moved into $`Q`$ as the substitution $`Q(cX)`$.

Let $`\epsilon`$ be the permutation of the $`D`$ coordinates induced by the place permutation. Apply conjugation to the coefficients of $`Q`$ and relabel its variables by $`\epsilon`$, writing the resulting polynomial as $`Q^\sigma_\epsilon`$. Then the conjugation law and the real theta pairing give

```math
\sigma(j_Q(F;c\mathfrak a))=
 \int_{\mathbf C^D}
    Q^\sigma_\epsilon\bigl(\sigma(c)t\bar y\bigr)
    e^{-\|y\|^2/2}(\Lambda F)(\mathrm{real}(y))\,d\mu(y),
 \qquad d\mu=\pi^{-D}d^{2D}y .
```

This equality follows monomial by monomial by moving the scale, conjugating and permuting the jet coefficients, then applying the Fock pairing at scale $`t`$. The automorphism is applied to the jet before representing it by the new integral. The polynomial under the integral is $`\sigma(Q(z))`$ with $`\sigma(z_i)=\sigma(c)t\overline{y_{\epsilon(i)}}`$. The permutation preserves the squared length, so

```math
\sum_i|\sigma(z_i)|^2
 =\frac{|\sigma(c)|^2}{\Omega}\|y\|^2\le T\|y\|^2.
```

[Conjugated scalar integral and scale change][integral]

Take $`R=\|y\|^2/(2L+2)`$. The product of the growth factor $`e^{LR}`$ and the Fock factor $`e^{-\|y\|^2/2}=e^{-(L+1)R}`$ equals $`e^{-R}`$. Therefore the integrand has absolute value at most $`A e^{w+C}e^{-R}`$. In one complex coordinate, polar integration yields

```math
\int_{\mathbf C}e^{-|y|^2/u}\,\frac{d^2y}{\pi}
 =2\int_0^\infty r e^{-r^2/u}\,dr=u \qquad(u>0).
```

Taking the product over all $`D`$ coordinates gives $`(2L+2)^D`$. Summing the individual bounds with the conjugate coefficients proves

```math
\bigl|\sigma(j_Q(W(g,h)\mathcal F;c\mathfrak a))\bigr|
 \le B A\,e^{w+C}(2L+2)^D.
```

[Gaussian integral and scalar bound][growth] · [Vacuum combination][combination]

## The Schur matrix and the row factorials

Equip each Weyl space with its Gram norm $`\|\xi\|_G=\sqrt{\xi^*G\xi}`$. For a family $`Z=(Z_\tau)`$ of complex $`n'\times n`$ matrices, let $`\rho_{\tau i}`$ be the squared singular values in decreasing order, padded with zeroes. Their sum at $`\tau`$ is $`\operatorname{tr}(Z_\tau^*Z_\tau)=\sum_{a,b}|(Z_\tau)_{ab}|^2`$.

On a height-$`h`$ wedge the squared operator norm is $`\prod_{i<h}\rho_{\tau i}`$. To see this, write the matrix in singular-vector bases. The induced wedge sends a coordinate wedge on distinct indices to the corresponding target wedge, with multiplier the product of their singular values. The largest product uses the $`h`$ largest. In particular a height-$`n`$ source wedge uses every singular value. The tensor over all columns of height below $`n'`$ multiplies these squared bounds; restriction to the Weyl subspace with its induced Gram norm preserves the bound. Counting how many such columns meet row $`i`$ gives

```math
\|S_\kappa(Z)\xi\|_G^2
 \le \left(\prod_{\tau,i}\rho_{\tau i}^{\lambda_{\tau i}}\right)\|\xi\|_G^2 .
```

This is the squared norm on the specified Gram space. The minors in $`S_\kappa`$ have integer coefficients in its integral Weyl coordinates, so applying $`\sigma`$ to a matrix-vector product gives the Schur matrix of the coefficientwise conjugated entries acting on the conjugated vector. [Schur norm and column count][gram] · [Conjugated coefficient][schur-growth]

Assume $`c\ne0`$, set $`u=\log(|\sigma(c)|^2/\Omega)`$ and take $`L\ge1`$. If $`\sum_{\tau,i}\rho_{\tau i}\le e^u(2L+2)R`$, set $`v=u+1/L`$. The single term $`x^r/r!`$ in $`e^x`$ for $`x=\rho e^{-v}\ge0`$ gives

```math
\rho^r\le r!\exp(rv+\rho e^{-v}).
```

Multiplying over $`(\tau,i)`$ and taking a square root bounds the square root of the product by $`e^{w+LR}`$, because $`e^{1/L}\ge1+1/L`$ implies $`\sum_{\tau,i}\rho_{\tau i}e^{-v}\le2LR`$. Here

```math
2w=\sum_{\tau,i}
 \left(\frac{\lambda_{\tau i}}{L}
        +\log(\lambda_{\tau i}!)
        +\lambda_{\tau i}u\right).
```

Rows of length zero contribute zero. If $`c=0`$, every positive-degree Schur jet vanishes, since all entries have degree $`\sum_{\tau,i}\lambda_{\tau i}`$. For degree zero use the scalar bound for constant polynomials, with $`w=0`$ and $`T=1`$. [Row growth and degree][schur-growth] · [Box count][growth]

Take a target covector $`y`$ whose coefficientwise conjugate is of dual Gram norm at most one. The scalar polynomial $`Q(Z)=y^{\mathsf T}S_\kappa(Z)\xi`$ then has growth of the stated kind with $`T=e^u`$ and $`A=\|\sigma\xi\|_G`$, by the matrix bound applied to $`\sigma Z`$. The scalar bound applies to that polynomial. Linearity of the derivative functional identifies its jet with evaluation of the covector on the jet matrix applied to $`\xi`$. Taking the supremum over these covectors gives the ordinary norm inequality

```math
\|\sigma(\operatorname{SchJet}_\kappa(J_{c\mathfrak a}(W(g,h)\mathcal F))\xi)\|_G
 \le B e^{C+w}(2L+2)^D\|\sigma\xi\|_G .
```

Here $`\sigma`$ acts on the whole vector before the norm is taken. [Schur jet by duality][dual]

## The factor used in step 12

| Chain specialization | Result |
| --- | --- |
| Stage $`j<m`$, with ranks $`n_j,n_{j+1}`$, one translated vacuum and the trivial tame twist | Take $`B=1`$, $`L=a+1`$, $`c=\bar\pi_M`$. The element $`\pi_M`$ has norm $`M`$ in $`K`$, so either embedding gives $`\vert \sigma(c)\vert ^2=M`$. The scalar $`a`$ in $`L=a+1`$ is the long-row length from milestone 02. |
| Row lengths $`\lambda_{\tau i}`$ of that stage | Define $`s_\infty(r)=\log(r!)+r\log(M/\Omega)`$. Then $`w=\tfrac12\sum_{\tau,i}s_\infty(\lambda_{\tau i})+\tfrac12\sum_{\tau,i}\lambda_{\tau i}/(a+1)`$. |
| Fixed constant, measure and row slack | The 02 bounds used in step 12 give $`C+fn_jn_{j+1}\log(2a+4)+\tfrac12\sum_{\tau,i}\lambda_{\tau i}/(a+1)\le x^{50}`$. Thus the ordinary operator bound is $`\exp(x^{50}+\tfrac12\sum_{\tau,i}s_\infty(\lambda_{\tau i}))`$. Squaring doubles the exponent when the chain needs squared norms. |

[Stage specialization][stage] · [Field, places and levels](milestone-02-field-places-levels.md) · [Step 12 size table](theorem-a-squared-norm.md)

## Worked controls

In two complex coordinates let $`Q=X_1^2X_2`$, $`\sigma=1`$ and $`\sigma(c)t=3`$. Use the elementary Fock model $`F'(y)=y_1^2y_2e^{-\|y\|^2/2}`$. The paired integral is $`3^3\cdot2!\cdot1!=54`$, because $`\int_{\mathbf C}|y|^{2r}e^{-|y|^2}d^2y/\pi=r!`$. Replacing $`\bar y`$ in the polynomial by $`y`$ makes the angular integral zero. Omitting the ordinary factorial gives $`27`$. For the separate majorant with $`D=2`$ and $`L=1`$, its normalized integral is $`4^2=16`$.

For the row count take one place and the $`3\times2`$ rectangular diagonal matrix with entries $`3,2`$. With two height-one columns and one height-two column the counted row lengths are $`3,1`$. The squared tensor norm is $`9^2(9\cdot4)=9^3\cdot4=2916`$, attained on the tensor using the first coordinate in the one-box columns and both coordinates in the two-box wedge. Omitting the height-two column gives $`81`$, which fails on that tensor. A full target-height determinant column contributes zero to these row counts. These are models of the pairings and the row count. Their mutations are in the [arithmetic control](../calculations/reading/check_conjugate_jet_bound.py).

[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L197-L206
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L120-L126
[conj]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L149-L204
[combination]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L667-L777
[growth]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L511-L569
[schur-growth]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L783-L854
[constant]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L46-L52
[cm]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L584-L625
[packing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L287-L433
[vacuum]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L437-L492
[pairing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/MixedModel/RealTheta.lean#L84-L112
[jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/ThetaJets.lean#L97-L115
[gram]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurNorm.lean#L136-L257
[fix-k]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L384-L395
[integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L571-L661
[dual]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/JetConjugatesAndBounds.lean#L855-L894
[stage]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ArchimedeanSize.lean#L221-L259
