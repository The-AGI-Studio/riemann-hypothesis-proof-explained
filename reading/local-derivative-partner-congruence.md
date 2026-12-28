# Frobenius and the partner place

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This is the local field calculation used to combine the Taylor series of
several theta factors. It proves row 2 of the milestone 04 audit. Row 1
supplies the one-curve input stated below.

## Hypotheses and sizes

| Input | Source and use |
| --- | --- |
| $`K=\mathbf Q(\sqrt{-d})`$, with $`d\equiv7\bmod8`$ prime, and $`E=K(\zeta)`$, where $`\zeta`$ has order $`q_1`$. | [The field construction in milestone 02](milestone-02-field-places-levels.md) gives the conductor $`q_1`$, the ring $`\mathcal O_E=\mathcal O_K[\zeta]`$ and the indexing of the embeddings over the fixed copy of $`K`$ by $`(\mathbf Z/q_1\mathbf Z)^\times`$. |
| $`p`$ is a rational prime that does not split in $`K`$. Fix a coefficient embedding $`\iota_p:\mathbf C\to\mathbf C_p`$. | Every prime dividing $`q_1`$ splits in $`K`$, and $`2`$ splits because $`d\equiv7\bmod8`$. Thus $`p\nmid q_1`$ and $`p`$ is odd. The only ramified case is $`p=d`$. These local conditions suffice, with no upper cutoff on $`p`$ in this lemma. |
| Each element to which the lemma is applied is integral at every finite place above $`p`$. | This suffices for both readings of the element. It also permits clearing denominators by an integer prime to $`p`$. [Formal partner congruence][partner] |

Normalize $`v(p)=1`$ on $`\mathbf C_p`$. Write $`\mathcal O`$ for its valuation
ring, and use the following choices for the scalar $`\pi_p`$ and exponent set
$`I_p^\circ`$. The symbol $`\sqrt{-d}`$ in the table is read through $`\iota_p`$.
Congruence modulo $`\pi_p`$ means equality in $`\mathcal O/\pi_p\mathcal O`$.

| Case | $`\pi_p`$ | $`v(\pi_p)`$ | $`q_p`$ | $`I_p^\circ`$ |
| --- | --- | --- | --- | --- |
| $`p`$ inert | $`p`$ | $`1`$ | $`p^2`$ | positive odd integers |
| $`p=d`$ | $`\sqrt{-d}`$ | $`1/2`$ | $`p`$ | all nonnegative integers |

## The one-curve input

Use the CM lattice of the fixed data, with complex multiplication by
$`\mathcal O_K`$. The theta function $`\theta`$ is the twisted translate
of the lattice sigma function at the chosen nonzero point of order two,
normalized by $`\theta(0)=1`$. The lattice uses
$`\wp''(t)=2`$ at that point. Take its Taylor series at the origin and read
the coefficients through $`\iota_p`$. For
$`\rho_p=v(\pi_p)/(q_p-1)`$, the one-curve theorem supplies one
$`\varpi`$ with $`v(\varpi)=\rho_p`$, integral power series $`U,\Xi`$
with $`\Xi(0)=0`$, and coefficients $`\lambda_{e,j}\in\mathcal O`$ with

```math
\theta(\varpi z)=U(z)\exp(c_\varpi\Xi(z)),\qquad
 c_\varpi=\frac{\varpi^{p+1}}p,\qquad
 \Xi(z)\equiv\sum_{e\in I_p^\circ}\sum_{j\ge0}
       \lambda_{e,j}(z^{p^e}z)^{p^j}\pmod{\pi_p}.
```

The sums are coefficientwise finite. The input also gives unit
$`\lambda_{e,0}`$ in the inert case for every odd $`e`$. This unit property
is used for sharpness. The upper estimate will use the integrality of the
coefficients. The factorization and its formal-group proof are a named
input here. [Liu, §11.2 and Theorem 11.8][liu-curve] · [Pinned one-curve input][exponent]

The normalization can already be checked. In the inert case
$`v(c_\varpi\pi_p)=(p+1)/(p^2-1)`$. In the ramified case it is
$`(p+1)/(2(p-1))-1/2`$. Both equal $`1/(p-1)`$.
Also $`\pi_p\mid p`$ in $`\mathcal O`$: in the ramified case
$`\pi_p^2=-p`$. The quotient therefore has characteristic $`p`$, and the
$`p^e`$-power map is a ring map there, including the identity when $`e=0`$.
[Valuation of the normalization][normalization]

## The partner congruence

**Lemma.** Write $`\Phi_\tau`$ for the embedding over the chosen $`K`$
with $`\Phi_\tau(\zeta)=\zeta^\tau`$, using a fixed complex realization of
$`\zeta`$. For $`e\in I_p^\circ`$, define
$`\tau'=(-p^e)\tau`$ in $`(\mathbf Z/q_1\mathbf Z)^\times`$.
If $`z\in E`$ is integral at all places above $`p`$, then

```math
\bigl(\iota_p(\overline{\Phi_\tau(z)})\bigr)^{p^e}
      \equiv \iota_p(\Phi_{\tau'}(z))\pmod{\pi_p}.
```

Here the bar is complex conjugation before applying $`\iota_p`$.
[Formal partner congruence][partner]

**Proof.** First take $`z\in\mathcal O_E`$. Both sides give ring maps into
$`\mathcal O/\pi_p\mathcal O`$. On $`\zeta`$ the left reads
$`\iota_p(\zeta^{-\tau p^e})`$, which is exactly the right reading.

For the quadratic generator $`\sqrt{-d}`$, put
$`u=\iota_p(\sqrt{-d})`$. If $`p`$ is inert, $`\mathcal O_K/(p)`$
is the field of $`p^2`$ elements. Frobenius acts there as conjugation:
it fixes the prime field and takes the root $`u`$ of $`X^2+d`$ to
$`-u`$, since the root is outside the prime field. With $`e`$ odd,
$`(-u)^{p^e}\equiv u`$. If $`p=d`$, both sides reduce to zero because
$`u=\pi_p`$, including at $`e=0`$. The same agreement holds on
$`(1+\sqrt{-d})/2`$ because $`2`$ is a unit fixed by Frobenius. These
elements generate $`\mathcal O_E=\mathbf Z[(1+\sqrt{-d})/2,\zeta]`$,
so the maps agree on that ring.

For general $`z`$ in the lemma, choose a positive integer $`a`$ prime to
$`p`$ such that $`az\in\mathcal O_E`$. Such an $`a`$ can be taken as a
product of powers of primes below the finitely many places where $`z`$
has negative valuation. Its image modulo $`\pi_p`$ is a unit.
The $`p^e`$-power fixes the reduction of $`a`$, so applying the result to
$`az`$ and cancelling $`a`$ gives the stated congruence. $`\square`$

**A calculation at $`3`$.** In $`\mathbf F_3[u]/(u^2+1)`$ use $`u`$
for the reduction of $`\sqrt{-7}`$ and $`\xi=1+u`$ for a root of order
eight. Indeed $`\xi^2=2u`$ and $`\xi^4=-1`$. With $`\tau=1`$ and $`e=1`$,
the partner exponent is $`-3\equiv5\bmod8`$. Conjugation of the root of
unity sends $`\xi`$ to $`\xi^{-1}`$, and $`(\xi^{-1})^3=\xi^5=-1-u`$.
Dropping the partner sign or dropping conjugation on the left gives
$`\xi^3=1-u`$, a different element. On the quadratic generator the same
calculation gives $`(-u)^3=u`$; using $`e=0`$ at this inert prime would
instead give $`-u\ne u`$. At the ramified prime the quadratic generator
vanishes modulo $`\pi_p`$, which permits $`e=0`$ in that case.

Row 3 is the next deduction. For an integral Hermitian linear form,
apply the lemma to each conjugated coefficient. Frobenius raises the
variable carrying that coefficient to $`p^e`$, and the resolution of
identity at the partner place determines its paired variable.
[Formal coupling calculation][couplings]

[liu-curve]: https://hexagonmath.org/pdf/2611.01236v1#page=46
[exponent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Exponent.lean#L693-L749
[normalization]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L114-L130
[partner]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L132-L205
[couplings]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L244-L292
