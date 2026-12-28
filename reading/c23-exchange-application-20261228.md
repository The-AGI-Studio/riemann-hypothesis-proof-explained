# Three exchanges with the same data

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working mathematical note, 28 December 2026. This is an application proof for C23 of the [size inventory](milestone-02-size-consumer-inventory-20261201.md), with the imports below. It explains part of construction C used in [arithmetic input A](RH-ORIGINAL-REDUCTION-20261228.md). It gives neither the whole of construction C nor the arithmetic inequality. It concerns the shorter formalisation, separate from the original kernel replay.

The line references below are to the [fixed source tree](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src). In the references, X means New/Determinant/Exchange, O means New/OneLift/ComparisonOperator, U means New/UpperBound/Objects and R means New/Reduction. Compare the [earlier statement](c-theta-averaging-identity.md), lines 125–140, and the [lesson](school-dependencies.md).

**Claim with inputs.** Fix one admissible datum D with its CM field, representations, characters, splittings, sign order, polynomial rows and measures. Fix a lift index $`1\le j\le M`$, where $`M=D.m`$ counts lifts, distinct from the level $`D.M`$. Grant the local and weight facts of D, the moment and exchange identities, the kernel and integration identities, positive dimension and the separation assertion specified below. For every twist $`\vartheta`$, the three substitutions have the required ranks, weights, residue support and matching. There is a single nonzero test for the normalised period pairing, independent of the twist at this j. Consequently the comparison of Hecke products by squared normalising factors involves no division by zero. The test is existential. No explicit list of its coefficients is obtained.

## 1. Which finite places occur?

Write $`S`$ for the chosen places, $`\varpi=D.\mathrm{piM}`$, and $`Q=\vartheta.Q`$. We take a Twist, which requires a nontrivial local character at **every** member of Q, including none when Q is empty. At power two the modulus is

```math
\mathfrak m_\vartheta=(\varpi)^2\prod_{w\in Q}\mathfrak p_w.
```

Its support is $`S\cup Q`$. This uses the prescribed factorisation at the chosen places. Products of nonzero ideals are nonzero, and taking the square does not add primes. S contains the place with index $`(0,\mathrm{chosenEquiv}\ 0\ 1)`$, so the modulus is proper even for the trivial twist.

Within S the chosen places are separated from their conjugates by the chosen-place construction. Q has that condition by definition. For the cross terms, if $`w`$ or $`\bar w`$ belongs to Q then the norm of w divides the product of the norms in Q. That integer belongs to $`\mathfrak p_w`$. It is coprime to $`D.M\,D.N`$, so Bézout excludes $`D.M\,D.N=\varpi\bar\varpi D.N`$ from this proper ideal. A chosen w would contain $`\varpi`$, a contradiction. This rules out both intersection and conjugate intersection. Thus the whole modulus is coprime to its conjugate.

Set $`A_j=\chi_M^j\vartheta`$, using D.chiM. Its weight is zero. At a chosen place the order of the prescribed local character is divisible by a number greater than $`8M`$. Its powers with $`1\le |n|\le 8M`$ cannot be trivial, since the order would have to divide $`|n|`$. This applies to $`j,-j`$. Off S that character is trivial. On Q only the twist contributes, on S only the chosen character contributes, and elsewhere neither contributes. Write $`\chi`$ for the induced residue-ring character. Its inverse has the same local support. Powers of the splitting character $`\upsilon`$ have trivial finite part and weight equal to their exponent, so they preserve the residue character. Inversion and multiplication are separate checks. Multiplication by a character with opposite local exponents would instead erase the support.

Sources: R/Data/LevelAndTwists 260–285, U/Rows 74–121, U/LiftChains 577–588, O/ExchangeData 206–212 and 653–699, Lib/General/Algebra/LevelModulus 67–85 and 103, Lib/Weil/DualPair/Defs 207–213, Lib/ClassField/HeckeCharacter/TameModulus 323–362. The support is fixed *through a given exchange*, and may vary with the twist.

## 2. What is inverted?

Let $`a,b`$ here be dimensions, $`a=b+2d`$, $`n=a+b`$, and q the number of negative signs in both W and the smaller signed space. The standard a-space contributes none. The lower rank condition $`2q+2\le n`$ gives

```math
s_0=b+d-q\ge1,\quad n=2q+2s_0.
```

Write $`D_\tau`$ for the nonnegative determinant count at an infinite place. An outer input $`\alpha`$ of weight $`q-D_\tau`$ and residue $`\lambda`$ gives

```math
\alpha_0=\alpha\upsilon^{-q},\qquad
 \nu=\alpha_0/\upsilon^{s_0},\qquad
 \nu^{-1}=\alpha^{-1}\upsilon^{b+d}.
```

The weights in order are $`-D_\tau,-D_\tau-s_0,D_\tau+s_0`$. The last character has residue $`\lambda^{-1}`$ and positive weight $`\mu_\tau=D_\tau+s_0`$, hence $`n\le 2q+2\mu_\tau`$. Also $`\nu\upsilon^{n/2}=\alpha`$. Applying the even-rank space-character identity to $`1,\alpha`$ gives exactly the inverse base change of $`\nu^{-1}`$. The inner lemma calls our $`\alpha_0`$ by the name $`\alpha`$.

The supplied polynomial moment theorem applies to the prescribed polynomial times the Gaussian. The transfer chooses $`Q_0`$, the exchange gives its partner vector, and only then does the proof specialise to the modulus and character. This order supplies uniform choices. It does not say these arbitrary intermediate vectors are nonzero.

Let S' denote the standard class sum weighted by $`\alpha_0(\det h)`$ and I the standard integral weighted by $`\alpha_0(\det x)^{-1}`$. The imported identity gives

```math
c'S'=c_0\alpha_0(\det g)I,\qquad |c_0|^2=C L\ne0,\quad C>0,
```

with L the indicated local-factor-adjusted product. If $`c_0=0`$ this equality of norms is impossible. In the outer kernels the left sum becomes $`\beta(\det g)^{-1} S'`$, the right integral becomes $`\beta(\det g)^{-1}\alpha_0(\det g)I`$. Multiply the displayed identity by $`\beta(\det g)^{-1}/c_0`$. The required constant is $`c'/c_0`$ with squared norm $`(|c'|^2/C)/L`$. This argument never cancels $`c'`$. Its nonvanishing does not follow from the displayed norm of $`c_0`$.

Sources: X/ExplicitMatching 622–659, 697–769 and [788–851](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ExplicitMatching.lean#L788-L851), X/TheoremForPartners 859–870 and 1051–1069.

## 3. All three uses

Put $`k=r+1-M,\ t=5r`$. Here M and k are even, $`M\ge10000,\ k\ge100M`$, and r is odd. Put

```math
z_*=(7M+k)/2,\quad e=j+(t+k-1)/2,\quad u=j+(t-11M-1)/2.
```

These are integers by parity, and $`t=5(k+M-1)>11M+1`$. The weight at this place is $`\kappa_j=\kappa+(2j+1)r^8`$, so adjacent lifts differ by $`\Delta=2r^8`$. Write H for carrierChar, of weight $`M+e-\kappa_j`$ and trivial finite part. Indeed its exponent is $`M+e-j\Delta`$ added to the weight $`-\kappa_0`$.

| Use | q | b | a | d | $`s_0`$ | $`D_\tau`$ | $`\alpha`$ | $`\lambda`$ |
|---|---|---|---|---|---|---|---|---|
| Minus | 0 | 0 | $`M`$ | $`M/2`$ | $`M/2`$ | 0 | $`A_j^{-1}`$ | $`\chi^{-1}`$ |
| Plus | $`M`$ | $`M`$ | $`3M`$ | $`M`$ | $`M`$ | 0 | $`A_j\upsilon^M`$ | $`\chi`$ |
| Main | $`M`$ | $`3M`$ | $`3M+2z_*`$ | $`z_*`$ | $`2M+z_*`$ | $`\kappa_j-e`$ | $`A_j H`$ | $`\chi`$ |

The zero space in the first use leaves an integral of one. In the second the small space is negative definite of rank M. In the third the carrier has $`2M`$ positive and M negative signs. The reordering of the enlarged sum puts exactly those M negatives last. The dimensions in the table then give the two rank inequalities of §2 in each case.

For the last count sum the consecutive differences of shiftedParam from the first value $`k/2`$ to the last $`k+j-1+r^8-\kappa_j`$, and add the padding $`r^8-(t+1)/2`$. Every interior term cancels. The result is $`\kappa_j-j-(t+k-1)/2=\kappa_j-e`$. Thus the third outer weight is $`M-D_\tau`$, as required. Moreover

```math
e-u=(k+11M)/2=2M+z_*,\qquad \mu_\tau=\kappa_j-e+2M+z_*=\kappa_j-u.
```

The three **inverted** characters in the product are respectively

```math
A_j\upsilon^{M/2},\qquad A_j^{-1}\upsilon^M,\qquad
 \frac{\vartheta^{-1}}{\mathrm{untwistedLiftChar}_j\,\upsilon^u}.
```

For the last equality use $`A_j H=\vartheta\,\mathrm{untwistedLiftChar}_j\upsilon^{M+e}`$ and $`3M+z_*-(M+e)=-u`$. The two sign characters before inversion carry twist powers $`-1,+1`$, and the main one carries $`+1`$.

For each pair the point z must lie in $`[1,t]`$ and the negative of the weight **before inversion** in $`[z,4D.b]`$. For the first two this negative equals the point $`M/2,M`$. For the last $`z_*\le k\le t`$, $`0\le u\le M+t/2`$, and $`M\le t/2`$. Thus $`u+z_*\le t+k<\kappa_j`$ by the supplied lower bound $`\kappa_j\ge k+t+1`$. Consequently $`z_*\le\kappa_j-u\le\kappa_j\le4D.b`$. The same upper bound covers the smaller points. No subtraction truncates to zero.

Sources: R/Data/AdmissibleData 200–212 and 241–246, O/ExchangeData 264–285 and 330–350, [O/ThreeExchanges](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L748-L790) 86–183, 216–247, 301–338, 528–550, 579–619, 650–671 and 748–790.

## 4. Finite matching over the residue ring

In the first use $`Y`$ has no columns. The bottom rows X are all of $`g^{-1}`$, so $`\chi^{-1}(\det X)=\chi(\det g)`$. The other function is one. In the other two uses write $`X=(X_1\ X_2)`$ for the bottom a rows of $`g^{-1}`$, and $`Y=(Y_1;Y_2)`$ for the first b columns of g. For a right-invariant function F take

```math
\Phi(X)=\chi(\det X_2)F(X_2^{-1}X_1),\qquad
 \Psi(Y)=\chi(\det Y_1)F(Y_2).
```

A term is defined as zero if its determinant is a nonunit. Nonzero support is admissible since a block row ending in an invertible block can be completed above by $`(I_b\ 0)`$, and a column starting in an invertible block can be completed on the right by $`(0;I_a)`$. For the first use a nonzero determinant-character value likewise forces an invertible matrix.

There is a short ring-safe check of the determinant sign. Stack the first b rows of the identity above X and multiply on the right by g. Before multiplication the determinant is $`\det X_2`$. After multiplication the bottom block is $`(0\ I_a)`$ and the top left is $`Y_1`$. Thus $`\det X_2\det g=\det Y_1`$. Both determinants are units together or fail together. In the unit case $`XY=0`$ gives $`X_2^{-1}X_1=-Y_2Y_1^{-1}`$, and right invariance removes $`-Y_1^{-1}`$. Hence $`\Phi(X)=\chi^{-1}(\det g)\Psi(Y)`$ in both cases.

Use F equal to one in the second exchange and the supplied invariant trace function of the chosen matrix in the third. The sign ordering and constant row identity identify the latter polynomial, and $`\beta=\mathrm{firstFactorChar}`$ satisfies $`\beta\upsilon^M=A_jH`$. The conjugation, kernel splitting and integration identities combine the first two constants into $`c_{12}`$. The conjugation factor and the value at normNegOne have absolute value one. In the final identity the factor is $`\gamma_\vartheta=c_3 c_{12}/N`$, where $`N`$ counts the invertible carrier matrices modulo $`(\varpi)^2`$. The identity matrix proves $`N>0`$. The untwisted modulus makes N independent of $`\vartheta`$. For fixed j and twist the factor is independent of the choice index i and point g. The common squared-norm numerator is $`C_3 C_{12}/N^2`$.

Sources: Lib/General/LinearAlgebra/PartnerAlgebra 75–84, X/ExplicitMatching 853 onward, O/OneExchange 192–210, 242–254 and 268–306, O/ThreeExchanges 311–351, 607–619, 650–671 and 761–790.

## 5. One test for every twist

Write $`a_\vartheta`$ for twistFactor, $`G_\vartheta`$ for glue and $`\Theta_\vartheta`$ for goodLift. Write $`J_i(y,\zeta_i)`$ for the integral of y times choiceFn times the theta-kernel pairing with the ith component of a test tuple. The gluing identity gives

```math
a_\vartheta\langle\zeta,G_\vartheta^*\Theta_\vartheta y\rangle
     =\sum_i g_i J_i(y,\zeta_i)=\langle\zeta,Py\rangle,
 \qquad P=a_1G_1^*\Theta_1 .
```

The right hand side contains no twist. Each $`g_i`$ is the nonzero glueFactor. Equality against all tuples implies equality of vectors by testing the difference against itself. This step uses no inverse of $`a_\vartheta`$.

Here is a direct way to see the uniform witness. Positive dimension gives a fixed good form $`y\ne0`$. Use the **separation premise** that if every $`J_i(y,z)`$ is zero then $`y=0`$. Its contrapositive supplies one i and one z with $`J_i(y,z)\ne0`$. Choose the tuple equal to z in this copy and zero elsewhere. All other pairings disappear by linearity. The right side equals the same nonzero $`g_i J_i(y,z)`$ for every twist. Thus $`Py\ne0`$, and **every** $`a_\vartheta\ne0`$. The choices of y, i and z precede variation of the twist. This also proves injectivity, since the argument applies to each nonzero y. It says nothing about arbitrary polynomial vectors.

One can check the last numerical step in separation independently. If a nonzero undetected form existed, the imported peak and approximation estimates of O/ProductsSpan 864–898 would give a positive $`L_0=\|F_0(1)\|`$ satisfying

```math
L_0\le(4B+1)\,2B^{-19}L_0,\qquad B=(D.b)^{n_*}>10 .
```

Already $`B\ge2`$ suffices **for this last inequality to be impossible**. Indeed $`8B+2\le9B`$ and $`B^{19}=B\cdot B^{18}\ge16B>9B`$. Cancelling $`L_0>0`$ would give $`1<1`$. This estimate does not relax the upstream hypotheses needed to produce the approximation or the peak.

Finally set $`H_\vartheta=\mathrm{heckeValueProd}(j,\vartheta)`$. The norm law is $`|a_\vartheta|^2=K/H_\vartheta`$ with K common. Lean sets division by zero equal to zero. A zero denominator or a zero K would give a zero left side. Thus neither is zero. On paper one can now use ordinary fractions and obtain

```math
\frac{H_\vartheta}{H_1}=\frac{|a_1|^2}{|a_\vartheta|^2}.
```

This is a later nonvanishing argument, distinct from the earlier proof about $`c_0`$.

Sources: O/GluingMaps 293–319, 1003–1051 and 1068–1088, [O/ProductsSpan 855–907](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L855-L907), New/Spanning/SecondMoment/SpanningTheorem 307–308, New/Spanning/Multiplicities/EqualMultiplicities 406–408, New/OneLift/LiftVolumeHeight 204–220.

## 6. Distance to the signed estimate

The ratio feeds the comparison operator and determinant-height bound in New/OneLift/LiftVolumeHeight 544–575 and 729–761. New/Determinant/Twist/LongForms 139–151 and 180–248 uses a **regular family** common to all j and the height budget. The result belongs to construction C. Our fixed-j argument cannot select a regular family, bound its denominators, prove the product formula or compare lattice volumes.

R/MainInequality 87–134 still combines that long-form constraint with construction A for short integral spanning and local divisibility and construction B for enough independent forms. R/OneSidedBound 33–67, 125–155 and 200–235 further needs existence of compatible data, prime estimates and the real cutoff. The target for the shorter paper is, for each prime $`d\equiv9239\bmod18480`$ and each $`\varepsilon>0`$, an eventual **upper** bound $`R_d(x)\le x^{-1/2+\varepsilon}`$. The threshold may depend on d and the tolerance. The exact remainder convention must also match. No absolute value may be inserted.

The next inference to reconstruct for the common test is the peak-to-smallness implication in O/ProductsSpan 864–898, especially 885–898. Other imported results above still require proofs for a self-contained exposition. C23 here is a checked substitution by the author conditional on those inputs. The separate auxiliary-prime input B of the short paper does not supply any of them.
