# The equal-rank theta integral and positive-mass descent

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

The theta integral for an even-rank pair $`(Y,Y)`$ with an adapted hyperbolic plane
is constant in its source argument on the square determinant datum. For
$`Y=H\oplus J`$, $`J`$ positive definite of rank $`2k`$, and weight at least $`k`$
at every infinite place, some Schwartz vector gives a nonzero value. The proof
uses the equal-rank line formula for constancy and then tests a hypothetical
vanishing at the bottom pair $`(J,0)`$. This is the nonvanishing part of
Liu 31.23(b), for each fixed tame character. The two-orientation comparison used
to choose a vector common to all characters is a separate deduction.
[Liu 31.11(b)][liu-constant] · [Liu 31.23(b)][liu-mass] · [Source map][map]

## Hypotheses and measures

Write $`E/F`$ for the CM extension, $`G_T=U(T)(\mathbb A_F)`$, and
$`[U(T)]=U(T)(F)\backslash G_T`$. Use the fixed Weil data and the readout at
the nonempty set $`S`$ of split places of $`E`$, disjoint from its conjugate.
Write $`E_S=\prod_{w\in S}E_w`$, $`O=\prod_{w\in S}O_w`$,
$`\nu`$ for the norm-one Hecke character of strictly positive weight $`\mu`$, and
$`\chi=\nu^{\rm bc}|_{O^\times}`$ at that readout. Here $`\nu^{\rm bc}`$ on
ideles is $`a\mapsto\nu(a/\bar a)`$, and its local values on $`E_S^\times`$
use the idele equal to $`1`$ elsewhere. Use $`I_{W,V}(v,\Phi;g)`$ for the
theta integral over $`[U(V)]`$ with real datum $`v`$, selected finite datum
$`\Phi`$, vacuum elsewhere and both characters
$`\operatorname{rt}(\nu^{-1},\operatorname{rk}W)`$. A fixed row block $`z`$
specifies the standard datum $`\Phi_z(y)=\chi(\det(z;y))^{-1}`$ when the
square completion $`(z;y)`$, in the indicated row order, is integral
invertible. The datum is zero elsewhere. A real vector is Schwartz when
every Fock moment is finite.

| Use | Required input | Consequence |
| --- | --- | --- |
| Equal-rank finite datum | $`n=\operatorname{rk}Y`$ even, $`S`$ split and nonempty, $`\Phi_n(a)={\bf1}_{\mathrm{GL}_n(O)}(a)\chi(\det a)^{-1}`$ on the square matrix space, with value zero off the indicated group | Full invertible support at the selected readout and target uniformity for each fixed source |
| Equal-rank line | The same adapted splitting $`Y=H\oplus Y_0`$ on both sides. The fixed row block has zero rows | $`\operatorname{rk}Y_0=2d`$, lower exponent $`e=d`$, and the constant term at the source Levi is independent of the idele $`u`$ |
| Coherent-state reduction | A single $`\nu`$ and vanishing of $`I_{Y,Y}(v,\Phi_n;g)`$ for **every** Schwartz $`v`$ and **every** $`g`$ | Zero folded period for every real slice and every permissible lower test |
| Top sign branch | $`Y=H\oplus J`$ with $`J`$ positive definite of rank $`2k`$, small target $`J^-`$, and $`X=H^{2k}\oplus Y`$ | The zero-period comparison accepts arbitrary Schwartz upper vectors |
| Descent | Adapted one-plane pairs, equal fixed-row count, transported spaces with the given signatures, and $`\mu(w)\ge k`$ for every infinite place $`w`$ | At each lower pair, $`e+1>-k`$ and the continued multiplier is nonzero |
| Bottom | Pair $`(J,0)`$, source identity, vacuum $`1`$, and fixed block $`I_{2k}`$ | The value is the actual mass of $`[U(0)]`$, which is positive |

| Measure | Normalization and where it enters |
| --- | --- |
| $`[U(V)]`$ | The quotient of fixed group Haar by rational counting measure. It has finite mass and is right invariant. The target translation uses that very measure. |
| $`\mathrm{GL}_n(E_S)`$ | For the local functional below, use Haar of mass $`1`$ on $`\mathrm{GL}_n(O)`$. The same Haar is left and right invariant. |
| Source line radical quotient | Probability measure in the two additive coordinates. Thus a radical-invariant function equals its constant term at each Levi point. |
| Target line disintegration | The factor $`\vert a\vert ^{\operatorname{rk}Y_0+1}`$ precedes the change of variable. The variable $`a`$ then uses multiplicative idele Haar, and the lower target and compact-group measures stay as in the line formula. |
| Real coherent-state coordinates | On $`\mathbb C^D`$ use $`\pi^{-D}`$ times real Lebesgue measure. This is the measure in the reproducing identity, with mass one on the singleton in dimension zero. |
| $`[U(0)]`$ | The fixed positive Haar mass of its one point. Keep the mass as a scalar in the bottom evaluation. |

[Mixed model and measures][mixed] · [Line formula][line] · [Target bound and continuity][bounded] · [Coherent-state measure][gaussian]

## Why the equal-rank integral is constant

Let $`F_v(g)=I_{Y,Y}(v,\Phi_n;g)`$. The group $`\mathrm{GL}_n(O)`$ is compact
and open in the matrix space and every supported matrix is invertible. The
fixed-source kernel bound applies to any such finite test, with the vacuum
off $`S`$. At a fixed $`g`$ the target point can range over its whole quotient.
On a compact set of source points the height factor in the bound is bounded.
Dominated convergence against finite target mass gives continuity, and
rational covariance gives left $`U(Y)(F)`$-invariance. [Target bound][bounded]

### The full local covariance

For fixed $`v,g`$ let $`\lambda_g(\Phi)=I_{Y,Y}(v,\Phi;g)`$ on locally
constant compactly supported tests on $`\mathrm{GL}_n(E_S)`$. Put

```math
c(t)=\nu^{\rm bc}(t)|t|_S^{n/2},\qquad
 |t|_S=\prod_{w\in S}|t_w|_w .
```

Every $`b\in\mathrm{GL}_n(E_S)`$ lifts to a finite target element supported
at $`S\cup\bar S`$, using the inverse adjoint at the conjugate places. Acting
by its inverse on the datum and changing variables in the target quotient
gives

```math
c(\det b)\lambda_g(\Phi(b\,\cdot))=\lambda_g(\Phi).
 \tag{1}
```

These translates still have compact invertible support. Equation (1)
uses $`t\in E_S^\times`$, which includes each local uniformizer. On
$`O^\times`$, $`c`$ restricts to $`\chi`$. The zero extension of the
finite test is a support convention. The multiplier $`c(t)`$ has a
nonzero value at every $`t\in E_S^\times`$.
[Target translation and its weight][target-law]

Here is the Haar calculation for the square case. For a test $`f`$ on
$`\mathrm{GL}_n(E_S)`$, the functional
$`f\mapsto\lambda_g(c(\det(\cdot))^{-1}f)`$ is left invariant by (1).
On such tests a left-invariant linear functional is a scalar multiple of
left Haar. Indeed, a test is a finite linear combination of indicators of
left cosets of some compact open $`K'\subseteq\mathrm{GL}_n(O)`$. The
value on $`K'`$ is the value on $`\mathrm{GL}_n(O)`$ divided by the index.
This proves the assertion without any additional continuity assumption in
the test-function topology. In particular

```math
\lambda_g(\Phi)=F_v(g)
   \int_{\mathrm{GL}_n(E_S)}c(\det a)\Phi(a)\,d^\times a .
 \tag{2}
```

The integral on the right is $`1`$ at $`\Phi=\Phi_n`$. The matrix group is
unimodular, as seen from the measure $`|\det a|_S^{-n}\,da`$ on the
invertible locus. Thus the integral in (2) on $`a\mapsto\Phi_n(ab)`$ is
$`c(\det b)^{-1}`$. Supported source covariance for the equal pair gives
$`F_v(gb_{\rm lift})=c(\det b)\lambda_g(\Phi_n(\cdot b))=F_v(g)`$.
Equivalently, in the equivariant lift for $`(Y,Y,0)`$ with coefficient zero,
the partner datum is the function $`1`$ on the unique matrix with zero
columns. Its translate is itself and the source covariance denominator
has exponent zero. Away from $`S\cup\bar S`$ the vacuum gives invariance
under the standard integral level used by the formal constancy criterion.
[Supported source law][source-law] · [Equivariant lift][lift] · [Equal-rank application][equal]

### The determinant and the line

Choose one place $`v_0`$ of $`F`$ below $`S`$. The group $`\mathrm{SU}(Y)`$
is simply connected and absolutely almost simple since $`n\ge2`$.
At the split $`v_0`$ it is $`\mathrm{SL}_n(F_{v_0})`$, which is noncompact.
Strong approximation makes the projections of $`\mathrm{SU}(Y)(F)`$
dense in $`\mathrm{SU}(Y)(\mathbb A_F^{v_0})`$, including the infinite
components there. For $`h\in\mathrm{SU}(Y)(\mathbb A_F)`$, project $`hg`$
and approximate it by projections of $`\delta g`$ with
$`\delta\in\mathrm{SU}(Y)(F)`$. At $`v_0`$ adjust each $`\delta g`$ on the
right to have component $`(hg)_{v_0}`$. This preserves its value. The
adjusted points tend to $`hg`$, proving $`F_v(hg)=F_v(g)`$. Every radical
element has determinant $`1`$, so its probability average fixes $`F_v`$.

At a Levi point $`m(u,x)`$, $`u\in\mathbb A_E^\times`$ and $`x\in G_{Y_0}`$,
the line formula gives

```math
F_v(m(u,x))
 = \varsigma\, I_{Y_0,Y_0}
     (\operatorname{cone}_{d+1}v,\Phi_{2d};x).
 \tag{3}
```

Indeed the lower target rank is $`2d`$, so the lower exponent is $`d`$.
Before the line substitution the positive-side Levi scalar is
$`\nu^{\rm bc}(a u)|u|^{2d+1}/|a u|^d`$, after the Weil law and before
the modulus from target disintegration. Multiplying by $`|a|^{2d+1}`$
gives $`\nu^{\rm bc}(a u)|a u|^{d+1}`$. The line argument is also evaluated
at $`au`$, and the change $`a\mapsto au`$ preserves multiplicative Haar.
This uses all ideles $`u`$, including an idele with a uniformizer at one
place. The upper zero slice vanishes by standard-data support in the line
unfolding. For $`d=0`$ the lower cone vector is a scalar and the lower
datum is $`1`$ on the empty matrix. The right side of (3) then retains the
lower singleton quotient mass, with the same formula at every $`u`$.

Finally, $`m(u,1)`$ has determinant $`u/\bar u`$. Every norm-one idele
$`\delta`$ has that form. Local Hilbert 90 gives a lift at each place.
At almost all places the lift can be chosen integral and invertible.
At an unramified nonsplit place, scale any lift by an element of $`F_v^\times`$
to remove its valuation. At a split place use the lift $`(\delta_1,1)`$
when $`\delta=(\delta_1,\delta_1^{-1})`$. The resulting family is an idele.
For $`g\in G_Y`$, choose $`u`$ for $`\det g`$. Then $`g\,m(u,1)^{-1}`$
has determinant $`1`$, so $`F_v(g)=F_v(m(u,1))=F_v(1)`$.

The pinned constancy proof uses additive strong approximation in the radicals,
weak approximation in the unitary groups, the Levi blocks of quasi-reflections
and Iwasawa decomposition. Its last application has the same two finite
invariances and the same all-$`u`$ line identity. The argument above uses the
classical strong approximation theorem for the derived group as its
approximation input. At rank zero the group is already a point and no
approximation theorem is needed. The weak constancy criterion also appears
in the final paragraph of Liu's Appendix B.18.
[Strong approximation, Theorem 2.3][rapinchuk] · [Liu's weak criterion][liu-criterion] · [Pinned constancy criterion][criterion] · [Levi line identity][levi-line] · [All-$`u`$ line result][all-u]

## How vanishing would descend to positive mass

Fix $`\nu`$. Let $`J`$ be the standard positive definite space of rank $`2k`$
and $`Y=H\oplus J`$. For the equal pair the ratio is

```math
R_\nu(v)=|I_{Y,Y}(v,\Phi_{2k+2};1)|^2/L_*(k+1),\qquad L_*(k+1)>0.
```

Assume $`R_\nu(v)=0`$ for all Schwartz $`v`$. Constancy gives zero target
integral at every $`g`$ and every such $`v`$. We apply this to the top
period with small target $`V_0=J^-`$.

### From coherent states to the zero period

Set $`\gamma=\operatorname{rt}(\nu^{-1},2k+2)`$. Fix the lower test $`f`$,
character $`\beta`$, translation $`x`$, and points $`g,y`$ of
$`(Y,V_0)`$. At a point $`l\in G_Y`$, denote by $`S_l`$ the theta functional
for $`(Y,V_0\oplus Y)`$ at $`(g,y\oplus l)`$, with characters
$`(\gamma,\gamma\beta)`$, finite product datum $`f\boxtimes\Phi_{2k+2}`$
(with its vacua), and translation $`(x,0)`$. Denote the small-target
functional by $`T`$, with characters $`(\gamma,\beta)`$, and the second by
$`L_l`$, with characters $`(\gamma,\gamma)`$ and translation zero.
They are bounded linear maps in their real Fock vector for these fixed
parameters. For instance, $`S_l`$ is the composition of the bounded mixed
insertion of the fixed finite vector, the Weil and Heisenberg operators and
the continuous theta distribution.

Split the real coordinate $`u=(u_0,u_1)`$ by its two target blocks and let
$`e_u`$ denote a Heisenberg translate of the real vacuum. Tensor
factorization gives $`S_l(e_u)=T(e_{u_0})L_l(e_{u_1})`$, with the
translation only on the small-target block. Define

```math
B(u)=T(e_{u_0})e_{u_1},\qquad
 w'=\int_{\mathbb C^D} w(u)B(u)\,d^\circ u,\qquad
 d^\circ u=\pi^{-D}\,du .
 \tag{4}
```

For the $`N`$-th weighted Fock moment $`M_N`$, the isometric action in the Fock
model norm (the weight-zero $`L^1`$ norm) and translation of absolute
values give

```math
M_N(B(u))\le
 \|T\|\|\mathrm{vac}_0\|\,M_N(\mathrm{vac}_1)(1+\|u\|)^N .
```

The coordinate projections have norm at most one in the sup norm.
Strong measurability follows from the continuous action and point
evaluation. Multiplying the bound by $`|w(u)|`$ and integrating gives a
finite result for every $`N`$, since $`w`$ is Schwartz. Order zero gives
Bochner integrability in (4), and the triangle inequality and Tonelli
on the weighted absolute values give $`M_N(w')<\infty`$ for every $`N`$.
For fixed $`l`$, the coherent-state resolution and bounded linearity now give

```math
S_l(w)=\int w(u)S_l(e_u)\,d^\circ u=L_l(w').
```

The vector $`w'`$ is independent of $`l`$. Its target integral is legitimate
by the target bound for the square finite datum, and equals
$`I_{Y,Y}(w',\Phi_{2k+2};g)=0`$. This pointwise comparison avoids any
interchange of the coherent-state integral with an uncontrolled integration
over $`l`$.
[Bounded real functional][functional] · [Tensor product][tensor] · [Resolution of the vacuum][coherent] · [Moment estimates][moments] · [Folded period][folded]

In the top period identity for $`X=H^{2k}\oplus Y`$ use any Schwartz
upper vector, the small vacuum, the weight $`\rho=1`$, and period $`I_0=0`$.
For each real point take the translating block element to be the identity,
before the invertible matrix $`B`$, character, finite vector, translation
and points are specified. Each real slice after the real Weil action is
Schwartz. The preceding argument makes the left side zero for every such
slice. On the right the divisor is
$`\nu^{\rm bc}(\zeta)|\zeta|^{(2k+2)/2}\ne0`$, where $`\zeta`$ is
$`\det B`$ at infinity and $`1`$ at finite places. Hence this supplies the
period identity with period zero.

The coefficient theorem allows the sign branch with arbitrary upper vector:
the small signs are all negative, $`Y`$ has $`2k+1>0`$ positive signs and
$`2\cdot1\le2k+2`$. The Fourier vanishing inequality in this branch reads
$`k+1<2k+1+\mu(w)`$ and follows from the strictly positive tame weight.
This includes $`k=0`$, when the small signs condition
is empty and $`Y=H`$. With these hypotheses the period-to-standard-data
theorem gives $`|C|=K|I_0|`$, $`K>0`$, so $`C=0`$. The identity reads
as vanishing of the large integral for **all** real Schwartz vectors,
**all** integral fixed row blocks and **all** source points. The hypothesis
here is the zero period just constructed, and the coefficient comparison
uses the named test-pair and equivariant uniqueness inputs in the map.
[Period quantifiers][period] · [Sign branch and standard data][top] · [Zero-period application][top-zero]

### Removing planes one at a time

Use the signature transport for adapted spaces. With $`j`$ planes still
attached, the pair has the signatures of $`(J\oplus H^j,H^j)`$.
The fixed row block always has $`2k`$ rows.

| Stage | Source rank | Target rank | Negative signs at each place, source and target | $`e_j=\operatorname{rk}V-\operatorname{rk}W/2`$ |
| --- | ---: | ---: | --- | ---: |
| Top, $`j=2k+1`$ | $`6k+2`$ | $`4k+2`$ | $`2k+1,\ 2k+1`$ | $`k+1`$ |
| Intermediate, $`1\le j\le 2k`$ | $`2k+2j`$ | $`2j`$ | $`j,\ j`$ | $`j-k`$ |
| Bottom, $`j=0`$ | $`2k`$ | $`0`$ | $`0,\ 0`$ | $`-k`$ |

At one descent step, fix an arbitrary lower Schwartz vector, integral
fixed-row block $`z`$, and source point $`g`$, and write $`I`$ for the
corresponding lower theta value. The cone-section construction gives a
Schwartz upper vector whose lower cone theta value is $`B(t)I`$ for $`t>0`$,
where $`B`$ is positive and real analytic at every real $`t`$. This section
is chosen with a cone identity valid before the standard datum and point
are tested. The upper standard datum uses $`z`$ times the adapted dual
middle frame and is integral. Use the source line point $`u=1`$. Its
constant term is $`\mathcal Z(e_j+1)`$, for the analytic zeta integral
$`\mathcal Z`$ with the line normalization included. For $`t\ge1`$,

```math
\mathcal Z(t)=\varepsilon P(t)L^S(t,\nu) B(t) I,\qquad
 P(t)=|\alpha_0|^t\prod_{w\in S}q_w^{t-1/2},\qquad \varepsilon\ne0 .
 \tag{5}
```

The branch in (5) is the positive-side factorization of the zeta integral.
The analytic extension $`\Lambda`$ of $`L^S`$ is defined on $`t>-k`$,
and is nonzero at the integer points there. This uses the weight condition
at each infinite place. Continue the **product** in (5), with $`\Lambda`$
substituted for $`L^S`$, from an interval around $`2`$ to $`t>-k`$.
Every step has $`e_j+1=j-k+1>-k`$, including the last one. The upper
vanishing makes that constant term zero, while
$`\varepsilon P(e_j+1)\Lambda(e_j+1)B(e_j+1)\ne0`$. Thus $`I=0`$.
The same argument applies to every lower datum and every source point,
so its conclusion can be used as the upper hypothesis at the next step.

| Lower exponent | How to evaluate the vanishing step | Check |
| --- | --- | --- |
| $`e_j\ge0`$ | $`t=e_j+1\ge1`$ in (5) | All displayed factors except $`I`$ are nonzero there |
| $`e_j<0`$ | Continue (5) to the integer $`t=e_j+1>-k`$ | Nonvanishing of $`\Lambda`$ is asserted in the strict interval. Replacing $`t`$ here by $`-e_j`$ would change the cone and would lose the deduction for the chosen $`I`$. |

For the last step with $`k=2`$, the lower ranks are $`(4,0)`$, so $`e=-2`$
and the evaluation is at $`t=-1>-2`$. For $`k=0`$ it is at $`t=1>0`$.
These are different branches of the same argument.
[Adapted signature transport and descent][descend] · [Cone section][cone] · [Nonvanishing interval][extension]

### The bottom value

For $`(J,0)`$ the only homomorphism in the theta sum is zero. At $`g=1`$
the twists are one and the real vacuum is one there. Take the fixed
row block and append zero rows, choosing the block $`I_{2k}`$ in the
natural row order. The determinant in the finite test is $`1`$, giving
$`\Phi(0)=\chi(1)^{-1}=1`$. This includes $`k=0`$ by the convention
$`\det I_0=1`$. Consequently

```math
I_{J,0}(\mathrm{vac},\Phi;1)
 =\int_{[U(0)]}1\,dh
 =\operatorname{vol}([U(0)])>0 .
```

The quotient is a singleton with nonzero Haar measure, and the
measure is finite. This contradicts the descended vanishing. Thus for
each fixed $`\nu`$ there is a Schwartz $`v`$ with $`R_\nu(v)>0`$.
[Bottom evaluation][bottom] · [Contradiction in the fixed-character order][top-zero]

## Worked controls

| Branch or interface | Calculation | Changed condition and result |
| --- | --- | --- |
| Local Haar scale | With $`\operatorname{vol}(\mathrm{GL}_n(O))=1`$, the factor in (2) on $`\Phi_n`$ is $`1`$ | Raising that compact mass to $`3`$ without adjusting (2) gives $`3`$ |
| Nonintegral local source element | $`n=2,q=5,b=\mathrm{diag}(\varpi,1)`$. In modulus, $`c(\det b)=1/5`$ and the translated integral in (2) has factor $`5`$. Their product is $`1`$. | Dropping the determinant half-power in the source law leaves $`5`$ |
| Radical and line | For a constant $`4`$, the probability mean is $`4`$. With $`d=1, \vert a\vert =5^{-1}, \vert u\vert =5`$, the norm factor before substitution is $`5^{-3}5^3/(1^1)=1`$. | Using radical mass $`3`$ gives $`12`$. Omitting the $`u`$-numerator leaves $`1/125`$. |
| Coherent-state measure | In one complex coordinate $`\int_{\mathbb C}e^{-\vert u\vert ^2}\,d^\circ u=1`$. | Raw Lebesgue measure gives $`\pi`$. |
| Arbitrary-vector sign branch and strict range | At $`k=2`$, the complement has signs $`(5,1)`$ and $`2\cdot1\le6`$. The lower $`j=0`$ evaluation is $`-1>-2`$. | A nonnegative sign on the nonempty small target fails the sign branch. Evaluating at $`-2`$ lies at the excluded endpoint. |
| Empty and zero-target branches | With toy quotient mass $`3/2`$, the bottom identity datum gives $`3/2`$. The equal lower rank-zero cone vector $`2`$ would contribute $`3`$ before the line scalar. | Probability normalization would give respective values $`1`$ and $`2`$. Setting the empty determinant to $`0`$ would make the finite datum zero. |

Constancy turns identity-point vanishing into
vanishing for every source point. In the nonzero-period construction it
allows an equal-rank theta value at a moved source point to be replaced
by its value at $`1`$. The positive-mass argument supplies fixed-character
nonvanishing for the later two-orientation comparison. The construction
of the nonzero real period and the full exchange and peak arguments remain
separate obligations. [Controls][controls] · [Real period consumer][real-period]

[map]: milestone-18-equal-rank-positive-mass-map.md
[mixed]: milestone-18-mixed-model-quotient-measures.md
[line]: normalized-line-constant-term.md
[controls]: ../calculations/reading/check_milestone_18_equal_rank.py
[liu-constant]: https://hexagonmath.org/pdf/2611.01236v1#page=270
[liu-criterion]: https://hexagonmath.org/pdf/2611.01236v1#page=473
[liu-mass]: https://hexagonmath.org/pdf/2611.01236v1#page=279
[rapinchuk]: https://arxiv.org/pdf/1207.4425#page=12
[bounded]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/DualPair/ThetaIntegrals.lean#L452-L498
[target-law]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L235-L268
[source-law]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L115-L153
[lift]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/EquivariantDifference.lean#L270-L341
[equal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L383-L434
[criterion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Formula/StrongApproximation.lean#L147-L226
[levi-line]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L225-L263
[all-u]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean#L853-L871
[gaussian]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/Analysis/GaussianIntegral.lean#L116-L122
[functional]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L70-L79
[tensor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L332-L361
[coherent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/HeisenbergModel.lean#L611-L624
[moments]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Fock/WeightedNorms.lean#L164-L209
[folded]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L417-L487
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L762-L790
[top]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/LargeTriple.lean#L1101-L1149
[top-zero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/TheoremForPartners.lean#L493-L563
[descend]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/VanishingDescends.lean#L46-L183
[cone]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/ConeImage.lean#L399-L449
[extension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L421-L440
[bottom]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/SiegelWeil/Tower/FunctionalEquation.lean#L265-L277
[real-period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Exchange/RealVectors.lean#L668-L734
