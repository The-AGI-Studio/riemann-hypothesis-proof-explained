# Source map for the milestone 15 open-cell link estimate

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working author work, 1 December 2026, Toronto. This map fixes the hypotheses and
normalizations for audit row 17. Its last column gives the first use of each input.
The raw link estimate uses cut Bessel functions and a nonzero discriminant. Step 16
consumes a normalized moment of full functions.

| Verified input or named result | Hypotheses and convention | Use |
| --- | --- | --- |
| [Admissible filling][phase] and [fitted unfolding][unfold] | Same $`E,X_0,z`$, fitted lattice and level $`M=p_0p_1`$, $`h(z,z)=-N`$, class representatives, inverse character, signed real basis and Cayley Haar divided by the compact volume of $`U(r)`$. $`n=\rho+1,\ r=k+2\rho+1,\ \rho\ge10^5,\ k\ge512000n^9,\ f\le b/1000`$. The repaired phase chapter supplies $`D_{\rm main}/D_{\rm id}\ge b^{11kf}`$ and the scaled Siegel bound. | Use the same $`\nu>0`$, degree $`D=\prod_v D_v`$, $`d=\prod_v d_v`$ and $`\Lambda`$, without changing Haar halfway through. |
| [Open condition and fixer][open], [lift of minors][minor], [Liu §28.1–2][liu28] | One chosen place above $`p_0`$ witnesses nonvanishing for all leading minors of order $`<n`$. A prescribed vector at each selected pair lives at one of its places and is nonzero. At the conjugate place use inverse adjoint. | Every lift of an open reduction is in the rational big cell. The witness need not be in the set of prescribed places. |
| [Link normal form][names] and [entry set][entries] | For every nonzero raw block indexed by $`(c,c',s,L)`$, first choose a contributing term with $`\operatorname{disc}\ne0`$. Its link determines $`\sigma`$ fixing all $`\rho`$ hyperbolic pairs. $`t=h(z,\sigma z)`$ has $`\vert \Phi_vt\vert >N`$ at every $`v`$. The head has $`\rho`$ entries of $`\mathcal T`$, then $`t\in\mathcal T`$. | Regroup the absolutely convergent sum injectively by $`(p,u,u')`$. Across different blocks, $`(c,c',\bar n,\sigma)`$ is injective since $`\bar n=s`$ and $`\sigma`$ determines $`L`$. |
| [Finite filling at $`T`$][finite-datum] and [Liu 28.6][liu286] | Enlarge a conjugation-stable $`T`$ to include the supports of $`M,N`$, the lattice basis and its inverse, and every denominator of each entry and its inverse. The translated floor position is integral off $`T`$. At $`T`$ use $`g=M`$, the restricted character and the integral group for the same lattice. | The place datum has $`3\rho+6`$ hyperbolic planes and a definite part of dimension $`k-6\rho-13`$. The standard large-lattice assumptions fix its box, gauge, radical volumes and measures. |
| [One-pair gain][fixer-pair], [product gain][fixer-product], [finite zero mode][finite] | For a selected split pair take the preimage of the vector or covector stabilizer; its index is $`p_0^r-1`$. The mass integral and Haar factor by pairs. $`\operatorname{mr}(Z)=\operatorname{vol}(Z)\operatorname{vol}(K_T(M))/{\rm fl}^2`$. | With $`m=\vert S_g\vert `$, the uniform bound on $`\vert J^T_0\vert `$ is $`(1+b^{-6})b^{-6km}`$ after division by $`\operatorname{mr}(Z)`$. The factor $`1+b^{-6}`$ is paid once. |
| [Real Bessel system][bessel], [Liu 29.17][liu2917], [real contract][local-real-contract] and [degree hypotheses][local-real] | Same cut vector, signed basis and $`dg`$. The quotient coefficient bound is $`d_v^2/D_v`$. $`D_v\Theta\le b^{4r^2}`$; volume of the real ball of radius $`R\ge1`$ is at most $`R^{9r^2}b^{99r^2}/D_v`$. The cutoff degree is at least $`4000n`$. | Use the normalized cut orbital tensor at the top. The real zero mode is bounded by $`(1+b^{-10})/D_v`$. The decay is in the reciprocal difference at unequal entries and in the Fourier frequency at an integrated entry. |
| [Liu 28.12][liu2812] and [finite contract][finite-contract] | Same $`Z`$, character $`\psi_T`$, $`g=M`$, the two-slot pairing divided once by $`\operatorname{mr}(Z)`$, and $`\pi_N\bar\pi_N=N`$. The top is the last-entry density under the norm-sphere measure. | Descent at zero, finite-frequency decay and continuity/positive semidefiniteness at the top. Finite reciprocal difference is $`M^{-1}(p_j^{-1}-q_j^{-1})`$. |
| [Real tensor][tensor], [Siegel volume][siegel-volume], [density][siegel-density], [Liu 28.10][liu2810] and [fixed-last inequality][siegel] | For fixed $`t`$, real scaled entries $`x_{v,a}=s_{v,a}^2\Phi_v(p_a)`$, with $`p_\rho=t`$; at $`T`$ use the unscaled entries. The product formula for $`T`$-units cancels every head modulus. Real normalization times finite head density is $`r_*\sqrt{G(t)}`$, for $`G(t)=\prod_v(\vert \Phi_vt\vert ^2-N^2)^{k-1}`$. | Take the Gram matrix before grouping by $`(c,\operatorname{pr}_{X_0}\sigma z)`$. The local fiber inequality uses distinct $`(c',s,\sigma)`$ at that point. Siegel's class mean on the sphere of norm $`(t\bar t-N^2)/N`$ costs $`1+b^{-6}`$. Cancel the same positive $`G(t)`$ and obtain the top density divided by $`\operatorname{mr}(Z)`$. |
| [One-sided Poisson][poisson], [sieve descent][descent], [frequency sum][frequency], [head weights][weight], [Liu 28.15][liu2815] | Product of local forms. Top matrices on each last-entry fiber are positive semidefinite. The nonnegative diagonal-entry sum is lower semicontinuous where sampled, by descent and Fatou. Common entries use $`c_a=V_f/\prod_v s_{v,a}^4`$. Each reciprocal difference comes from a nonzero $`T`$-integer. | The two error sums per entry cost at most $`2\epsilon\Gamma_i`$; the weight and frequency envelopes give $`b^{2403n^9 f}C_{\rm dec}`$ after all $`n`$ entries. The zero-mode product includes every real degree and the finite fixer gain. |
| [Constant calculation][constant], [Liu 28.16–17][liu2817] and [raw link declaration][link] | $`\prod_a c_a=r_*^2 w`$ with $`w=V_f^n(d/\Lambda)^2/c_G^f`$. $`\operatorname{scaledSiegelConst}\,w\le(1+b^{-9})D_{\rm main}D\nu^2`$. The decay comparison uses the same covolume and the lower moment ratio. | Divide by $`r_*^2>0`$. The coefficient is at most $`1+b^{-4}`$, with $`b^{-6km}D_{\rm main}\nu^2`$ retained. Bound every finite subtotal to pass to the nonnegative block sum. |
| [Scalar exclusion][scalar], [pair and cutoff errors][tail], [Liu 26.9(c)][liu269], [open-fixer declaration][fixer-moment] and [Step 16][step16] | Open terms avoid the entire scalar-coset family. Divide the raw link square by $`\nu^2`$. The complementary pair cost in the square is at most $`b^{-kf}D_{\rm id}`$; switching cut to full costs $`b^{-20}\sqrt{D_{\rm id}}`$ in the root. | Combine them in the root. $`D_{\rm id}\le b^{-6km}D_{\rm main}`$ makes the root at most $`(1+b^{-4})\sqrt{b^{-6km}D_{\rm main}}`$. The full open-fixer input can use $`1+4b^{-4}`$. |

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
