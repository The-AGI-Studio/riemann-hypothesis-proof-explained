# Standard data at level one

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Milestone 04, audit row 5. Derivation, 1 December 2026.
This supplies the theta product and parameter factor used in the
[normal-form lemma](local-derivative-theta-product-normal-form.md).

Fix the manuscript's tower data $`K=\mathbf Q(\sqrt{-d})`$, with
$`d`$ prime and $`d\equiv7\bmod8`$, $`E=K(\zeta_{q_1})`$, and the chosen
CM curve $`C`$ with period lattice $`\Lambda=\Omega_0\mathcal O_K`$.
Here $`\Omega_0={\rm cmPeriod}`$ and $`a_{\rm ar}={\rm areaScale} =\sqrt{2\pi/\sqrt d}`$. Let $`p`$ be a rational prime inert or ramified
in $`K`$. The tower puts each prime dividing $`q_1`$ among the split
primes, so $`p\nmid q_1`$. Fix $`\iota_p:\mathbf C\to\mathbf C_p`$.
Let $`\mathcal O`$ be the valuation ring of $`\mathbf C_p`$, and
$`\mathcal O_\iota=\iota_p^{-1}(\mathcal O)`$.

Write $`D`$ for the finite coordinate set of a standard hermitian space
$`V`$ over $`E`$. Its signs are $`+1`$ and its adelic point is the identity.
Let $`\Phi`$ index the complex embeddings $`\Phi_\tau`$ over the chosen
embedding of $`K`$. The variables of the Fock jet $`J_c(f)`$ are
$`z_{\tau,h}`$ for $`(\tau,h)\in\Phi\times D`$. The jet takes the Taylor
series of the theta function at the argument $`cz`$.

The fixed finite idele $`\alpha`$ of the Weil data gives a rational vector
$`u`$ its finite image $`u^{\rm f}=\alpha^{-1}u`$. Put
$`\mathfrak a_0=E\cap\alpha\widehat{\mathcal O}_E`$, so this image is
integral at every finite place precisely for $`u\in\mathfrak a_0^D`$.
For $`\delta\in\mathcal O_K`$, a standard datum of level $`\delta`$ is
a finite $`\mathcal O_\iota`$-linear combination of
$`A_x\theta^\circ`$, where $`\theta^\circ`$ is the integral vacuum,
$`A_x`$ is the finite Heisenberg operator and every coordinate of
$`\delta x`$ is integral at every place $`w\mid p`$ of $`E`$.
Write $`\rho(x)`$ for ordinary Heisenberg translation by
$`{\rm finVec}(x)`$, with finite part $`\alpha x`$ and infinite part
zero. The distinction between $`A_x`$ and $`\rho(x)`$ enters the proof
through the integral scalar in the table.

| Input | Hypothesis and use | Source |
| --- | --- | --- |
| Field, lattice and coefficient reading | $`p\nmid q_1`$; the pairing $`\sum_\tau\Phi_\tau(v)\overline{\Phi_\tau(w)}`$ is in $`\mathcal O_K`$ for $`v,w\in\mathfrak a_0`$; $`q_1\alpha`$ is an integral finite adele. These facts give the period and the conversion from finite-image to coordinate integrality. | [Field and places][field] · [Lattice pairing][pairing] · [Idele denominator][alpha] |
| Standard space and vacuum | All signs $`+1`$, identity adelic point, standard data over $`\mathcal O_\iota`$. The rank-$`\#D`$ vacuum is $`{\rm vacuumScale}^{\#D}`$ times the vacuum vector, and its values at finite arguments are integral under $`\iota_p`$. | [Standard space][space] · [Standard data][data] · [Integral values][values] |
| Tight frame and its resolution product | The powers of $`\zeta_{q_1}`$ lie in $`\mathfrak a_0`$ and have frame bound $`q_1`$. A frame of bound $`b^2`$, with each listed member counted once, gives the theta product vector $`F`$ in the finite part whose entire theta function is fixed by signed translations along $`b\mathfrak a_0^D`$, theta value $`1`$, and the rational-translate jet used below. | [Power frame][frame] · [Resolution products][product] · [Vacuum construction][construction] · [Jet and shifts][jets] |
| Fourier inversion and finite Heisenberg law | For that $`F`$, Fourier inversion at $`b`$ gives the two identities in §1. Acting on $`\rho(y)F`$, $`A_x`$ gives $`\rho(x+y)F`$ times the value of the finite additive character, of $`p`$-adic norm one. | [Fourier inversion][fourier] · [Heisenberg law][heisenberg] |
| Rational approximation and clearing | For $`F`$ in the finite part, choose $`\gamma\in E^D`$ with the same translation of $`F`$ and $`\gamma^{\rm f}-x`$ in the standard lattice. Away from $`p`$, finitely many denominators can be cleared by an integer prime to $`p`$ when $`\gamma^{\rm f}`$ is already integral above $`p`$. | [Approximation][approx] · [Clearing][clear] |
| One-curve integrality under an isogeny | If $`k\ne0`$ and $`kt\in\Lambda`$ for an integer $`k`$, the Taylor series of the weight-one twisted translate at $`kX`$ is $`\theta(X)^{k^2}`$ times an integral series in the translated parameter $`y(X)`$, read through $`\iota_p`$. Here multiplication by $`k`$ on $`C`$ has degree $`k^2`$. | [One-curve theorem][isogeny] · [Parameter algebra][parameter] |

**Lemma.** If $`f`$ is standard data of level $`1`$, there are a finite
family $`u_j\in E^D`$ with every coordinate integral at every $`w\mid p`$,
and natural multiplicities $`m_j`$, such that

```math
\sum_j m_j\,\Phi_\sigma(u_{j,h})
             \overline{\Phi_\tau(u_{j,h'})}
    =\mathbf 1_{\sigma=\tau}\mathbf 1_{h=h'}
 \quad\text{for all }(\sigma,h),(\tau,h')\in\Phi\times D.                 \tag{1}
```

Set $`L_j(z)=\sum_{\tau,h}\iota_p(\overline{\Phi_\tau(u_{j,h})})z_{\tau,h}`$.
Then

```math
\iota_p\!\left(J_{a_{\rm ar}/\Omega_0}(f)\right)
   = \left(\prod_j\theta(L_j(z))^{m_j}\right)H(z),
 \qquad
 H(z)=G\!\left((y(L_j(z)))_j\right),\quad G\in\mathcal O[[X_j:j]].       \tag{2}
```

Both $`\theta`$ and $`y`$ in (2) are Taylor series of $`C`$ read through
$`\iota_p`$. The general source uses $`\bar\delta a_{\rm ar}/\Omega_0`$
for the jet and the outer product power $`N=\delta\bar\delta`$.
Taking $`\delta=1`$ makes both $`\bar\delta`$ and $`N`$ equal to $`1`$.
[Liu, Definition 13.15 and Theorem 13.17][liu] · [Pinned theorem][main]

## 1. Write the integral vacuum using a frame

Take $`b=q_1`$ and repeat each power $`\zeta_{q_1}^i`$, $`0\le i<b`$,
exactly $`b`$ times. Label the resulting finite family $`w_i`$, $`i\in I`$.
For two embeddings the sum over powers is a geometric sum in
$`\Phi_\sigma(\zeta_{q_1})/\Phi_\tau(\zeta_{q_1})`$. It equals $`b`$ at
$`\sigma=\tau`$ and $`0`$ otherwise, since the root generates $`E`$ over
$`K`$. The repetitions give

```math
\sum_{i\in I}\Phi_\sigma(w_i)\overline{\Phi_\tau(w_i)}
       =b^2\mathbf 1_{\sigma=\tau}.
```

Each $`w_i`$ belongs to $`\mathfrak a_0`$. In the resolution product
theorem take the auxiliary isogeny integer $`b`$, degree $`b^2`$,
frame bound $`b^2`$, period $`\Omega_0`$ and the section $`\theta`$
for each factor. This satisfies the area condition because
$`{\rm area}(C)=|\Omega_0|^2\sqrt d/2`$. The resulting $`F`$ has
$`\theta_V(F)=1`$, by the value of $`\theta`$ at zero. The Fock linear
form of each factor has scalar $`\Omega_0/(b a_{\rm ar})`$ on the
conjugate frame coefficients. Thus taking the jet at
$`a_{\rm ar}/\Omega_0`$ leaves the forms of the coordinate vectors
$`e_h w_i/b`$, where $`e_h`$ puts the entry in coordinate $`h`$.
[Construction and area][construction] · [Linear-form calculation][forms]

Let $`{\rm vac}`$ be the unscaled vacuum and $`r=\#(\Phi\times D)`$.
Fourier inversion gives finite families $`P_\ell,\gamma_t\in E^D`$
and scalars $`c_\ell`$, with $`bP_\ell,\gamma_t\in\mathfrak a_0^D`$, such that

```math
c_\ell{\rm vac}
   =\sum_t A_{\gamma_t^{\rm f}}\rho(-P_\ell^{\rm f})F,\qquad
 \sum_\ell c_\ell\rho(P_\ell^{\rm f}){\rm vac}=M F,\qquad M=(b^2)^r .
```

Apply $`\theta_V`$ to the second identity. Since $`\theta_V(F)=1`$,
$`\sum_\ell c_\ell{\rm vac}({\rm finVec}(P_\ell^{\rm f}))=M`$.
Multiplying the resulting scalar identity by the integral vacuum gives

```math
\theta^\circ=\sum_\ell
    \frac{\theta^\circ({\rm finVec}(P_\ell^{\rm f}))}{M}\,
        c_\ell{\rm vac}.
```

The quotient lies in $`\mathcal O_\iota`$ because its numerator is an
integral vacuum value and $`p\nmid b`$. Insert the first Fourier identity
and absorb each Heisenberg scalar into this quotient. The result is
$`\theta^\circ=\sum_t a_t\rho(y_t)F`$ after reindexing, with
$`a_t\in\mathcal O_\iota`$ and $`by_t`$ integral everywhere, since each
$`y_t`$ is a finite image of some $`\gamma_t-P_\ell`$.
[Vacuum expansion][expansion]

## 2. Refine the denominator for all terms of the datum

Apply $`A_x`$ to the vacuum expansion for each generator of $`f`$.
At level one, $`x`$ is integral at every $`w\mid p`$; so is $`y_t`$,
since $`by_t`$ is integral and $`b`$ is a unit there. The Heisenberg
law therefore writes all of $`f`$ as a finite $`\mathcal O_\iota`$-linear
combination of $`\rho(x')F`$ with $`x'`$ integral at those same places.

For each such term, choose a rational $`\gamma`$ as in the table. Its
finite image is integral above $`p`$, since it differs from $`x'`$ by
an integral vector. To see the clearing explicitly, take any positive
integer clearing its finitely many denominators and write it $`p^a m`$
with $`p\nmid m`$. At $`w\nmid p`$ division by $`p^a`$ preserves integrality.
At $`w\mid p`$, the original image was already integral. Thus
$`m\gamma_h\in\mathfrak a_0`$ for every $`h`$. The jet of the rational
translate is the product of weight-one twisted translates with shifts

```math
t_{i,h}=-\frac{\Omega_0}{b}
            \sum_\tau\Phi_\tau(\gamma_h)\overline{\Phi_\tau(w_i)}.
```

If $`k`$ is a multiple of $`mb`$, then

```math
kt_{i,h}=-\frac{k}{mb}\,\Omega_0
          \sum_\tau\Phi_\tau(m\gamma_h)\overline{\Phi_\tau(w_i)}
       \in\Omega_0\mathcal O_K .
```

The last sum is the integral lattice pairing from the table. Choose
one positive $`k`$ divisible by every such $`mb`$, for example their
product, or $`1`$ for the empty sum. Each factor of the product is
prime to $`p`$, so $`k`$ is prime to $`p`$ as well.
[Period calculation][period] · [Common refinement][refinement]

## 3. Factor the jet and check the resolution

Set $`j=(i,h)`$, $`u_j=e_hw_i/(bk)`$ and $`m_j=k^2`$. Under the
coefficient reading, the old form attached to $`e_hw_i/b`$ equals
$`kL_j(z)`$, since $`k`$ is a real integer. For every term of $`f`$
the shift satisfies $`kt_{i,h}\in\Lambda`$. The one-curve theorem now
gives that factor as $`\theta(L_j)^{k^2} R_j(y(L_j))`$ with
$`R_j\in\mathcal O[[X]]`$. Multiplying over $`j`$ produces the same
theta product for every term. The jet is complex linear, so sum the remaining
products against the coefficients of the terms, read under $`\iota_p`$. Their integral
coefficients give a single $`G\in\mathcal O[[X_j:j]]`$. All
substitutions are formal because $`L_j(0)=y(0)=0`$. This gives (2)
with exactly the parameter algebra required by row 4.
[Product and common factor][factor] · [Parameter substitution][parameter]

The finite images of the $`w_i`$ are integral everywhere, and $`bk`$
is a unit at every $`w\mid p`$. Hence the finite image of $`u_j`$
is integral at every $`w\mid p`$. The coordinates of $`u_j`$ itself
are read by multiplying its finite image by $`\alpha`$.
Since $`q_1\alpha`$ is integral and $`q_1`$ is a unit at these same
places, $`\alpha`$ is integral there. This proves coordinate
integrality for every $`w\mid p`$, which in turn makes the coefficients
of $`L_j`$ integral even when the embedding includes conjugation.
[Finite-image integrality][finiteimage] · [Coordinate integrality][coordinates]

For (1), only vectors supported in coordinate $`h=h'`$ can
contribute. In that coordinate the weighted entry is

```math
\frac{k^2}{b^2k^2}\sum_i\Phi_\sigma(w_i)\overline{\Phi_\tau(w_i)}
   =\mathbf 1_{\sigma=\tau}.
```

Thus the resolution is for the full place-by-coordinate space.
The square $`k^2`$ in it is also the degree of the isogeny used
in (2). This is why the same multiplicities occur in both equations.
[Coordinate-frame calculation][resolution]

## Worked control

Take the frame calculation with $`d=23,\ q_1=b=12,\ p=5`$, one
coordinate and four embeddings over $`K`$. The primes $`2,3`$ split
in $`K`$, and $`-23\equiv2\bmod5`$ is a nonsquare, so $`5`$ is inert.
For a clearing factor $`m=2`$, use $`k=24=mb`$. The weight of each
frame vector is $`576`$, and the coefficient of the vector coming
from $`w_i=1`$ is $`1/288`$, of $`5`$-adic valuation zero.
The frame diagonal is $`144\cdot576/288^2=1`$, and the off-diagonal
entries vanish by the root-of-unity sum. The Fourier denominator
$`144^4`$ is also a unit at $`5`$.

Replace $`k`$ by $`120`$ and leave the frame fixed. This still clears
the designated period and gives $`144\cdot14400/1440^2=1`$, but the
coefficient $`1/1440`$ has valuation $`-1`$. The resolution identity
alone would admit the altered frame. The all-place integrality
hypothesis for row 4 rejects it at every place over $`5`$.

[field]: local-derivative-partner-congruence.md
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=66
[space]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/ThetaJets.lean#L66-L83
[data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L319-L339
[values]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L361-L373
[alpha]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/WeilData.lean#L323-L338
[pairing]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L213-L226
[frame]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L378-L401
[product]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L851-L869
[construction]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L361-L395
[jets]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L292-L313
[forms]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L395-L406
[fourier]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/FourierInversion.lean#L421-L445
[heisenberg]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L270-L282
[expansion]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L315-L357
[approx]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Construction/ThetaJets.lean#L181-L192
[clear]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L170-L209
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L231-L249
[refinement]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L494-L548
[isogeny]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/Integrality/IsogenyIntegrality.lean#L137-L164
[factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L417-L476
[parameter]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/Integrality/LogTheta.lean#L487-L524
[finiteimage]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L142-L168
[coordinates]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L135-L154
[resolution]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L60-L88
[main]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/StandardDataProducts.lean#L478-L548
