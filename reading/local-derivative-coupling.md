# The coupling of a place and its partner

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

This lemma supplies row 3 of the [milestone 04 audit][audit].
It turns the power of a linear form into a sum of monomials, each joining
one coordinate to the same coordinate at a prescribed partner place.

| Input | Hypothesis used here | Source |
| --- | --- | --- |
| Field and places | Fix a tower level with $`K=\mathbf Q(\sqrt{-d})`$, $`E=K(\zeta_{q_1})`$, and $`d`$ prime and $`7\bmod 8`$. The primes dividing $`q_1`$ split in $`K`$. The finite set $`\Phi`$ labels the chosen complex embeddings $`\Phi_\tau`$ over the fixed embedding of $`K`$. | [Field and coefficient conventions][row2] |
| Prime and partner | Let $`p`$ be inert or ramified in $`K`$. Use the valuation ring $`\mathcal O`$ of $`\mathbf C_p`$, the coefficient embedding $`\iota_p:\mathbf C\to\mathbf C_p`$, and $`\pi_p=p`$ if inert or $`\pi_p=\iota_p(\sqrt{-d})`$ if ramified. Take $`e`$ odd and positive if inert, or any nonnegative integer if ramified. Write $`\tau'=(-p^e)\tau`$ in $`(\mathbf Z/q_1\mathbf Z)^\times`$. | [Partner congruence][row2] · [Formal coefficient step][frobenius] |
| Vectors and multiplicities | Use a finite coordinate set $`I`$, a finite index set $`J`$, vectors $`u_j\in E^I`$ with each entry integral at every place over $`p`$, and $`m_j\in\mathbf Z_{\ge0}`$. The family satisfies the resolution (1) on the full set $`\Phi\times I`$. | [Definition of the resolution][resolution] |

For $`a=(\tau,i)`$ let $`a'=(\tau',i)`$ and use one indeterminate $`z_a`$
for each $`a\in\Phi\times I`$. Put

```math
B_j(a)=\Phi_\tau(u_{j,i}),\qquad
 L_j(z)=\sum_a\mu_j(a)z_a,\qquad
 \mu_j(a)=\iota_p(\overline{B_j(a)}).
```

The bar denotes complex conjugation before embedding the coefficient.
The resolution of the identity is the following matrix equation over
$`\mathbf C`$, with output index $`a`$ and input index $`b`$:

```math
\sum_{j\in J}m_j B_j(a)\overline{B_j(b)}=\delta_{ab}
 \qquad(a,b\in\Phi\times I).                                      \tag{1}
```

Here $`\delta_{ab}=1`$ if $`a=b`$ and is zero otherwise. The equation
requires orthogonality across places as well as across coordinates.

**Lemma.** Under these hypotheses the following congruence holds
coefficient by coefficient in $`\mathcal O[z_a:a\in\Phi\times I]`$:

```math
\sum_{j\in J}m_j L_j(z)^{p^e}L_j(z)
    \equiv \Gamma_e(z):=\sum_{a\in\Phi\times I}z_a^{p^e}z_{a'}
    \pmod{\pi_p}.                                                \tag{2}
```

The same identity holds after regarding the polynomials as formal power
series. [Liu, §§12.1–12.2 and Lemma 12.4(b)–(c)][liu] ·
[Pinned definition and derivation][coupling]

**Proof.** Let $`\nu_j(a)=\iota_p(B_j(a'))`$. Both $`\mu_j(a)`$ and
$`\nu_j(a)`$ belong to $`\mathcal O`$. Each coefficient embedding in these
formulas, including the one through complex conjugation, reads $`u_{j,i}`$
at a place above $`p`$.

Work in $`R[z_a]`$, where $`R=\mathcal O/(\pi_p)`$. The element $`p`$
vanishes in $`R`$ since $`\pi_p\mid p`$. For $`e\ge1`$, the binomial theorem
in characteristic $`p`$, iterated $`e`$ times, raises each term in a finite
sum to the $`p^e`$-th power separately. This argument works in a ring with
zero divisors. At $`e=0`$ the power is one. The row 2 coefficient congruence
gives $`\mu_j(a)^{p^e}\equiv\nu_j(a)`$ for every $`j,a`$. Thus

```math
L_j(z)^{p^e}\equiv\sum_a \nu_j(a)z_a^{p^e}\pmod{\pi_p}.           \tag{3}
```

For a fixed source index $`a`$, apply $`\iota_p`$ to (1) with output index
$`a'`$ and input index $`b`$. Over $`\mathcal O`$ this gives

```math
\sum_{j\in J}m_j\nu_j(a)\mu_j(b)=\delta_{a'b}.
```

This is an exact equality because (1) is exact and all terms are integral.
Multiplying by $`z_b`$ and summing over $`b`$ leaves
$`\sum_j m_j\nu_j(a)L_j(z)=z_{a'}`$.
[Resolution on the integral linear forms][resolution-integral]

Multiply (3) by the original linear form $`L_j`$, weight by $`m_j`$, and
sum. All sums here are finite, so the source index $`a`$ can be summed
last:

```math
\sum_j m_j L_j^{p^e}L_j
   \equiv\sum_a z_a^{p^e}\left(\sum_j m_j\nu_j(a)L_j\right)
   =\sum_a z_a^{p^e}z_{a'} \pmod{\pi_p}.
```

The factor of degree $`p^e`$ carries the original index, while the
resolution determines the index of the linear factor. At $`e=0`$ both
factors are linear. The sum still runs over all source indices, so two
ordered terms giving the same monomial both contribute. $`\square`$

## A six-place calculation

Take $`K=\mathbf Q(\sqrt{-31})`$ and $`q_1=7`$. The prime $`7`$ splits
because $`-31\equiv4\bmod7`$, and $`3`$ is inert because
$`-31\equiv2\bmod3`$. The prime $`31`$ is ramified. With
$`\zeta=\zeta_7`$, $`I=\{1,2\}`$, take the fourteen vectors
$`u_{k,\epsilon}=\zeta^k(1,\epsilon)/14`$ for $`0\le k<7`$ and
$`\epsilon=\pm1`$, each with multiplicity $`14`$. They are integral above
both $`3`$ and $`31`$. In (1), summing over $`k`$ gives 7 at equal places
and 0 at unequal places by the geometric sum. Summing over the two signs
gives 2 at equal coordinates and 0 at unequal coordinates. The diagonal
entry is $`14\cdot7\cdot2/14^2=1`$.

At $`p=3,e=1`$, the partner is multiplication by $`4\bmod7`$. Keep $`x,y,w`$
at places $`1,4,2`$ in coordinate 1, setting all other variables to zero.
This cycle gives $`x^3y+y^3w+w^3x`$. The reduced form is
$`(\zeta^{-k}x+\zeta^{-4k}y+\zeta^{-2k}w)/14`$, with the powers of
$`\zeta`$ read in the quotient. In the weighted fourth powers, the
coefficient of $`x^3y`$ is $`4/49\equiv1\bmod3`$, since the root factor
is $`\zeta^{-7k}=1`$ for every $`k`$. The coefficient of $`xy^3`$ vanishes
by summing $`\zeta^{-13k}`$. Putting the cube on the partner gives
$`xy^3+yw^3+wx^3`$, whose $`x^3y`$ coefficient is 0. With coordinate 2
also present, a term of the form $`z_{1,1}^3 z_{4,2}`$ cancels across
the two signs.

At $`p=31,e=0`$, the partner is multiplication by $`-1\bmod7`$.
Keep $`x,y`$ at places $`1,6`$ in coordinate 1. Now the weighted sum is
a sum of squares. The $`x^2,y^2`$ coefficients vanish by the geometric
sum and the cross coefficient is $`2\cdot14\cdot7\cdot2/14^2=2`$
modulo $`\pi_{31}`$. This agrees with the two terms $`xy+yx`$.
The cubic case detects the reversal of the powered index. The quadratic
case checks that coincident monomials retain both contributions.

Row 4 uses (2) to add the exponents of the rescaled one-curve theta
factors and absorb their coefficientwise error into the integral factor.
[Formal use of (2)][next]

[audit]: evidence.md
[row2]: local-derivative-partner-congruence.md
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=53
[resolution]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Resolution.lean#L50-L62
[resolution-integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/Resolution.lean#L132-L147
[frobenius]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L182-L237
[coupling]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L239-L272
[next]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L298-L347
