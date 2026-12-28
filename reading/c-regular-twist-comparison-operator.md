# The comparison operator for one lift

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto. This is the operator used in the inverse Gram determinant comparison in Theorem C. Fix the data $`D`$ and one stage $`1\le j\le m`$ of Levent Alpöge’s lift chain. We construct the operator and prove its four properties from the source results specified below. The three exchanges, the analytic spanning lemma and the false-lift period vanishing are among those inputs.

## 1. Spaces and the four properties

Let $`Y=D.\mathrm{goodForms}(W_j)`$ be the source selected by the idempotent $`e_0`$. For each admissible stage twist $`\vartheta\in D.\mathrm{Twist}`$, take the exact descent pair $`O_\vartheta=D.\mathrm{descentPair}(\vartheta,j)`$ and its target space $`\mathcal H_\vartheta=O_\vartheta.\mathrm{FormV}`$. Its forms on $`V_j`$ have the weight and level character of this pair, including its prescribed tame parts. Write $`\Theta_\vartheta=D.\mathrm{goodLift}(\vartheta,j):Y\to\mathcal H_\vartheta`$ and $`Z_\vartheta=\operatorname{im}\Theta_\vartheta`$. For a split $`w`$ outside the conjugate closure of the level places, put

```math
\mathcal F_{\vartheta,w}=\operatorname{im}(O_\vartheta(e_0))\cap
 \ker H_w(X^*)\cap Z_\vartheta^\perp .
```

The Hecke operator here is evaluated at the lift root for this pair. Requiring orthogonality to false lifts means orthogonality to $`\mathcal F_{\vartheta,w}`$ for every such $`w`$. For a coefficient identification $`\iota:\mathbb C\hookrightarrow\mathbb C_\ell`$ as in the source, let $`\mathcal L_\iota(O_\vartheta)`$ consist of forms with Weyl gauge at most one at every finite group argument. The gauge reads the weight coordinates after transport to the local lattice at that argument. The required conditions on $`U_\vartheta:\mathcal H_\vartheta\to\mathcal H_\vartheta`$ are

1. $`\Theta_\vartheta^*U_\vartheta\Theta_\vartheta=\rho_\vartheta U_0`$, where $`\rho_\vartheta=\Gamma_j(\vartheta)/\Gamma_j(1)\ne0`$ and $`U_0`$ is positive definite on $`Y`$ and independent of $`\vartheta`$. The formal structure lists the nonzero ratio as a separate field.
2. $`U_\vartheta Z_\vartheta\subseteq\mathcal F_{\vartheta,w}^{\perp}`$ for every $`w`$ above.
3. $`U_\vartheta\mathcal L_\iota(O_\vartheta)\subseteq\mathcal L_\iota(O_\vartheta)`$ for every prime $`\ell`$ coprime to $`\mathrm NQ_\vartheta`$ and every $`\iota`$ over it. Here $`\mathrm NQ_\vartheta`$ is the product of the norms of the places in the twist set $`Q_\vartheta`$.
4. For $`A=fmb(\log b)^2`$, $`\|U_1\phi\|_\sigma^2\le e^{6A}\|\phi\|_\sigma^2`$ for every $`\phi\in\mathcal H_1`$ and every field automorphism $`\sigma`$ of $`\mathbb C`$. The norm uses the Weyl Gram matrices and the same class weights after applying $`\sigma`$ to the form values.

[Formal statement][statement] · [False lifts and their quantifier][false-space] · [Liu, Theorem 34.14](https://hexagonmath.org/pdf/2611.01236v1#page=330)

## 2. Construct the operator and compare the lift pairings

Let $`T`$ be the tuple space on the smaller definite space $`V^\circ`$. A tuple has one Weyl vector of weight $`\mu^-`$ and determinant exponent zero for each $`(i,c)`$. Here $`i`$ is a choice of matrix modulo $`\varpi^2`$ and row choice, and $`c`$ is a double class of $`V^\circ`$ at principal level $`\varpi^2`$. The level of these tuples is free. Their Hermitian product is the sum of the Weyl Gram products in the slots $`(i,c)`$. Use the convention that the first argument of an inner product is conjugate linear.

The gluing map $`B_\vartheta:T\to\mathcal H_\vartheta`$ is a finite sum. At $`(i,c)`$, pick the representative $`c^{\rm out}`$ and sum over the classes $`h`$ on the other definite block $`V''`$ at the row-fixing level $`J_i`$. Multiply the first factor at $`h`$ by the tuple entry at $`(i,c)`$ using the Cartan product. This first factor is the conjugate of a theta kernel times a class sum of theta kernels, after multiplication by the common scale $`c''`$. Put the product vector into the form supported on the target class of $`\operatorname{block}(h,c^{\rm out})g_i`$, where $`g_i`$ is the point of the divided lattice for $`i`$. Sum these forms and multiply by $`M^{l_1}`$, where $`l_1`$ repays the lattice denominator. The class sum for $`J_i`$ has unit weights because its stabilizers are trivial. The target inner product retains its own stabilizer weights. With $`G=D.\mathrm{chosenGroupOrder}>0`$ and the positive hook number $`h_k`$ for $`\mu^-`$, set

```math
U_\vartheta=G h_k^2\,B_\vartheta B_\vartheta^* .
```

This is a map on all of $`\mathcal H_\vartheta`$. The adjoint uses the tuple and target metrics just specified. [Tuple classes][tuple-classes] · [Choice index][choices] · [Gluing level][gluing-level] · [First factor][first-factor] · [Gluing and adjoint][glue]

The adjoint lift pairing unfolds to a sum of integrals over the adelic unitary group of $`W_j`$ modulo its rational points. Each integrand is the product of $`y`$, a first-factor series $`\Xi_{\vartheta,i}`$, and the small kernel paired with the tuple component for $`i`$. Right translation by the finite congruence group leaves the integral fixed, giving a factor equal to its order. The coefficients outside the integral are $`M^{l_1}`$, the divided lattice’s Weil scalar, and this group order, taken at the trivial twist. The third exchange, incorporating the two carrier exchanges, supplies a scalar $`c_\vartheta`$ for the whole set of choices. It satisfies $`c_\vartheta\Xi_{\vartheta,i}=c''\mathcal F_i`$, where the common first-factor scale $`c''`$ and the function $`\mathcal F_i`$ are independent of $`\vartheta`$. Therefore

```math
c_\vartheta B_\vartheta^*\Theta_\vartheta=P,\qquad
 P=c_1 B_1^*\Theta_1 .
```

To see that $`P`$ is injective, suppose $`Py=0`$. Test against a tuple supported in one choice $`i`$, with arbitrary entries at its classes. Its pairing with $`Py`$ is the corresponding integral times $`M^{l_1}`$, the nonzero Weil scalar, the positive group order and $`c''\ne0`$. Each such integral is zero. The spanning result for the products of $`\mathcal F_i`$ and the small theta kernels then gives $`y=0`$. The source’s dimension comparison identifies $`\dim Y`$ with the nonzero target dimension $`d_T`$. Hence $`P\ne0`$, so the common-map equation gives $`c_\vartheta\ne0`$ for each twist.

The exchange normalization gives $`|c_\vartheta|^2=C/\Gamma_j(\vartheta)`$ with one $`C`$ for the three Hecke factors at every twist. The same formula can be read without division as $`\Gamma_j(\vartheta)|c_\vartheta|^2=C`$: in the formal division formula, $`\Gamma_j(\vartheta)=0`$ would give $`c_\vartheta=0`$. Thus $`\Gamma_j(\vartheta)\ne0`$, $`C\ne0`$, and

```math
\rho_\vartheta=\frac{|c_1|^2}{|c_\vartheta|^2}.
```

Using the adjoint identity twice gives

```math
\left\langle\Theta_\vartheta y',U_\vartheta\Theta_\vartheta y\right\rangle
 =\frac{G h_k^2}{|c_\vartheta|^2}\langle Py',Py\rangle .
```

Take $`U_0=G h_k^2|c_1|^{-2}P^*P`$. For $`y\ne0`$, its quadratic form is the positive scalar $`G h_k^2|c_1|^{-2}`$ times $`\|Py\|^2>0`$. This proves property 1, and it gives the orientation of the Hecke ratio in the determinant calculation. It imports only the product relation for the Hecke factors. The individual inverse-value height estimates are a later argument.

[Third exchange][third] · [Unfolded pairing and congruence group][unfold] · [Common map and injectivity][period] · [Spanning test at peaks][span] · [Lift dimension and comparison][assemble]

For property 2, take a false lift $`\xi\in\mathcal F_{\vartheta,w}`$. The false-lift period input says that the small theta kernel paired with each choice component of $`B_\vartheta^*\xi`$ vanishes. Inserting those components into the integral formula for $`P`$ gives $`\langle B_\vartheta^*\xi,Py\rangle=0`$. Thus $`\langle \xi,B_\vartheta Py\rangle=0`$. Now $`U_\vartheta\Theta_\vartheta y=G h_k^2 c_\vartheta^{-1} B_\vartheta Py`$. Orthogonality is preserved by multiplication by this complex scalar. Its phase need not be fixed. [Vanishing input and its place and level conditions][false-period] · [Passage to $`U_\vartheta`$][pair]

## 3. Preserve the local lattice

Start with the integral Weyl tight frame $`u_T`$ indexed by all increasing-column fillings $`T`$ of $`\mu^-`$. Its operator is $`h_k^2 I`$ for the Weyl Gram metric, and its squared vector norms are at most $`h_k^2`$. For each class $`c`$ choose a rational unitary $`\delta_c`$ so that $`\delta_c c^{\rm out}`$ is integral at all primes over $`\ell`$. Move the integer frame by the linear unitary operator $`x\mapsto\overline{\rho(\delta_c^{-1})\bar x}`$, with $`\rho`$ the determinant-exponent-zero weight representation. For the resulting vector $`\eta_{c,T}`$ we have $`\rho(\delta_c)\bar\eta_{c,T}=u_T`$. Unitary transport preserves the tight identity, and the Gram invariance under conjugate embeddings preserves the bound $`h_k^2`$ at every $`\sigma`$.

Make $`f_a`$, for $`a=(i,c,T)`$, the tuple supported at $`(i,c)`$ with value $`\eta_{c,T}`$. Summation one slot at a time proves $`\sum_a\langle f_a,\zeta\rangle f_a=h_k^2\zeta`$. Sum over the index set with every occurrence, even when two values coincide. With $`\psi_a=B_\vartheta f_a`$, apply this identity to $`B_\vartheta^*\phi`$, then apply $`G B_\vartheta`$:

```math
U_\vartheta\phi=\sum_a G\langle\psi_a,\phi\rangle\,\psi_a .
```

At the rational translate $`\delta_c c^{\rm out}`$ the translated conjugate coordinates are integers, so their gauge is at most one at every embedding over $`\ell`$. As the conjugate embedding ranges over the same set of embeddings, the original tuples are integral at every embedding over $`\ell`$ too. For $`\ell`$ coprime to $`\mathrm NQ_\vartheta`$, the source gives first-factor gauge at most one. Each gluing summand has gauge at most $`|M|_\iota^{-l_1}`$ times the two factor gauges and the prefactor $`M^{l_1}`$ pays this loss. The gluing level is free, so the finite sum gives $`\psi_a`$ integral at both $`\iota`$ and $`\iota\circ\mathrm{conj}`$.

For $`\phi\in\mathcal L_\iota(O_\vartheta)`$ the target Gram pairing reads $`\psi_a`$ in the first slot at $`\iota\circ\mathrm{conj}`$ and $`\phi`$ in the second slot at $`\iota`$. Hence each transported class pairing is integral. The target class with stabilizer of order $`d_g`$ carries weight $`1/d_g`$. Since $`d_g\mid G`$, every weighted pairing after multiplication by $`G`$ is integral. Each term of the displayed rank-one sum belongs to $`\mathcal L_\iota(O_\vartheta)`$, and closure under addition proves property 3. [Integer frame][integer-frame] · [Integral representatives and gauge][reps] · [Moved frame and expansion][frame] · [First-factor bound and gluing][glue-int] · [Class pairing][pair-int] · [Local conclusion][local]

## 4. Bound the conjugate norms at the trivial twist

Write $`N=\#\{(i,c)\}`$ and $`F=\#\{(i,c,T)\}`$. The trivial-twist gluing estimate is

```math
\|B_1\zeta\|_\sigma^2\le e^{2A}\|\zeta\|_\sigma^2 .
```

Its input is the first-factor bound $`e^A`$ on squared norms and the class-count and denominator bound

```math
M^{2l_1}e^b(Ne^bG)^2\le e^A
```

together with the point-form bound for the Cartan product. The two occurrences of $`e^b`$ account for the class count on the source block and the class count on the target, with the former inside the square. Dropping factors at least one also gives $`(NG)^2\le e^A`$. In particular $`N\le e^{A/2}`$. Since $`F=N\#\{T\}`$, the bounds $`\#\{T\}\le e^{x^{999}}`$, $`h_k\le e^{x^{999}}`$ and $`6x^{999}\le A/2`$ give

```math
N(FG h_k^2)^2
 = N(NG)^2(\#\{T\}\,h_k^2)^2
 \le e^{A/2+A+6x^{999}}\le e^{2A}.
```

Fix $`\sigma`$ and let $`s_a=G\langle B_1 f_a,\phi\rangle`$, $`S=e^{2A}\|\phi\|_\sigma^2`$. At a general field automorphism the conjugated first slot is measured at $`\sigma'=\mathrm{conj}\circ\sigma\circ\mathrm{conj}`$. Cauchy–Schwarz there gives $`|\sigma(s_a)|\le G h_k\sqrt S`$, because the gluing and frame bounds also hold at $`\sigma'`$. At each of the $`N`$ slots the triangle inequality now bounds the norm of $`\sum_a s_a f_a`$ by $`FGh_k^2\sqrt S`$. Square, sum the slots, use the count bound and apply the gluing estimate once more:

```math
\|U_1\phi\|_\sigma^2
 =\left\|B_1\left(\sum_a s_a f_a\right)\right\|_\sigma^2
 \le e^{2A}\,N(FG h_k^2)^2 S
 \le e^{6A}\|\phi\|_\sigma^2 .
```

Taking square roots gives property 4 in norm units, with factor $`e^{3A}`$. The local result was for every allowed twist. The stated archimedean estimate is for $`1`$.

[Gluing size and its counts][glue-size] · [Cauchy–Schwarz under conjugation][conj-cs] · [Frame size and final estimate][size]

## 5. Arithmetic controls

Use $`T=\mathbb C^2`$ with the usual metric and target $`\mathbb C^2`$ with metric $`I/3`$, modelling a class weight with stabilizer order three. Take $`G=3`$, $`h_k=2`$, $`B=\operatorname{diag}(2,1)`$, and the four indexed frame vectors $`(1,1),(1,-1),(-1,-1),(-1,1)`$. Their outer products sum to $`4I`$. The adjoint is $`B^*=B/3`$, so $`U=3\cdot4\, BB^*=\operatorname{diag}(16,4)`$.

At $`\ell=3`$, use the lattice with both coordinates integral and test $`e_1=(1,0)`$. The rank-one formula returns $`16e_1`$, with $`3`$-adic norm one. Remove the clearing factor $`G`$ with the same frame, metric and input. The first coordinate becomes $`16/3`$, with $`3`$-adic norm three. If instead one occurrence $`(-1,1)`$ is omitted from the intact sum, its off-diagonal entry becomes $`2`$. The output acquires a component $`2e_2`$, so it is no longer perpendicular to the model false-lift line spanned by $`e_2`$.

Take $`\Theta_1(y)=ye_1`$, $`\Theta_\vartheta(y)=2ye_1`$, $`c_1=1`$, $`c_\vartheta=1/2`$. The adjoints then give the same $`Py=(2y/3,0)`$. The two pulled-back pairings at $`y'=y=1`$ are $`16/3`$ and $`64/3`$, in ratio $`4`$. Inverting the scalar ratio would predict $`4/3`$ for the second pairing. The squared norm ratio on $`e_1`$ is $`256`$, whose square root is $`16`$. All these are finite models of the algebra, lattice and norm steps.

## 6. What enters the determinant argument

At a coefficient identification $`\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell`$, use the regular family's stage power $`\vartheta=\xi_\iota^j`$. Its modulus is prime to $`\ell`$. Write $`d=\dim Y=\dim Z_\vartheta`$ and $`\Delta_\vartheta=\det(P_{Z_\vartheta}U_\vartheta|_{Z_\vartheta})`$. Transport the compression to $`Y`$ through the injective lift $`\Theta_\vartheta:Y\to Z_\vartheta`$. Multiplication by $`\Theta_\vartheta^*\Theta_\vartheta`$ then gives $`\Theta_\vartheta^*U_\vartheta\Theta_\vartheta`$, since $`\Theta_\vartheta^*P_{Z_\vartheta}=\Theta_\vartheta^*`$. Property 1 gives

```math
\det(\Theta_\vartheta^*\Theta_\vartheta)\,\Delta_\vartheta
   =\det(U_0)\rho_\vartheta^d .
```

The determinants on the left are nonzero, since the lift is injective and the right-hand side is nonzero. This is the identity `IsComparisonOperator.exists_normDet_sq_mul_det_eq`. [Formal determinant identity][det-identity] · [Liu, Lemma 36.3(a)–(b)](https://hexagonmath.org/pdf/2611.01236v1#page=355)

For finite places, `New.Selmer.denominatorLe_range_goodLift` gives the denominator operator on the full space $`Z_\vartheta`$ under the auxiliary-twist and short divisible Selmer hypotheses. The regular-family construction turns that result into `ClearsProjection` for the chosen stage power. If $`z\in Z_\vartheta`$ is integral, property 3 gives integrality of $`U_\vartheta z`$ and property 2 gives its orthogonality to false lifts. The clearing operator $`\Lambda`$ therefore makes $`\Lambda P_{Z_\vartheta}U_\vartheta z`$ integral. The determinant bound $`|\iota(\det\Lambda)|\ge e^{-dr\beta_\ell}`$ and the integral eigenvalues of the cleared compression give $`|\iota(\Delta_\vartheta)|\le e^{dr\beta_\ell}`$, where $`\beta_\ell`$ is the logarithmic allowance for projection. This is `IsComparisonOperator.norm_padic_det_liftCompression_le`. [Full-space clearing][full-clearing] · [Regular-family application][chosen-clearing] · [Finite compression][finite-compression] · [Liu, Theorem 40.7(b)](https://hexagonmath.org/pdf/2611.01236v1#page=390) · [Liu, Lemma 36.3(d)](https://hexagonmath.org/pdf/2611.01236v1#page=356)

At the trivial twist, `range_goodLift_le_range_inf_ker` places the lift range in the required idempotent image and Hecke kernel. Property 2 then lets `normSqAt_starProjection_range_goodLift_le` contract $`U_1z`$ at every field automorphism $`\sigma`$. Property 4 bounds the squared norm after compression by $`e^{6A}\|z\|_\sigma^2`$. On a compression eigenvector this gives eigenvalue modulus at most $`e^{3A}`$, hence $`|\sigma(\Delta_1)|\le e^{3Ad}`$ by `IsComparisonOperator.norm_map_det_liftCompression_le`. The two compression estimates concern the factor $`\Delta_\vartheta/\Delta_1`$ in the inverse Gram determinant ratio. Its other factor is $`\rho_\vartheta^{-d}`$, whose height uses the separate main-pair and ramified Hecke value estimates. [Projection contraction][projection-contract] · [Trivial compression][infinite-compression] · [Liu, Lemma 36.3(c) and Theorem 36.4](https://hexagonmath.org/pdf/2611.01236v1#page=356)

[statement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L172-L207
[false-space]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/TestedForms.lean#L367-L384
[tuple-classes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L175-L182
[choices]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L286-L298
[gluing-level]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L186-L209
[first-factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L236-L269
[glue]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L344-L385
[third]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ThreeExchanges.lean#L741-L758
[unfold]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L480-L544
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L999-L1088
[span]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ProductsSpan.lean#L846-L875
[assemble]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L554-L586
[false-period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L954-L991
[pair]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L233-L265
[integer-frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/GramMatrix.lean#L440-L474
[reps]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L82-L102
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L275-L399
[glue-int]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L548-L570
[pair-int]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L737-L759
[local]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L407-L433
[glue-size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/GluingMaps.lean#L744-L789
[conj-cs]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/AutomorphicForms/PAdicGauge.lean#L669-L678
[size]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L443-L542
[det-identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L618-L642
[full-clearing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L405-L438
[chosen-clearing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Congruences/FitTwistsExist.lean#L475-L508
[finite-compression]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L644-L687
[projection-contract]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L585-L606
[infinite-compression]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/LiftVolumeHeight.lean#L689-L712
