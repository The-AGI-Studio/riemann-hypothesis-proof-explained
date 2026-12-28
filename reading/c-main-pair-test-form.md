# The main-pair test-form lower bound

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto. This supplies the test-pairing
input in the joined inverse-height argument. It starts from the derivative
sharpness theorem, flat-pair bounds and the point-form seesaw. The test-form
construction here uses the source definition of eligibility. Its later use in
the projected pairing bound requires the separate clearing theorem.

## What must be shown

Fix admissible data $`D`$, a stage $`j`$, a main pair $`p`$ for that stage with
critical point $`z`$, and a pair $`q_2`$ with empty row on four indices. An
empty row means that the jet degree at every infinite place of this pair is zero.
For a twist $`\vartheta`$, let $`X`$ be the rank-one descent data for $`p`$
at $`\vartheta`$, and let $`\phi_\vartheta`$ be its normalized lift. Write
$`U_q(v)`$ for the integral algebraic part at the twist $`v`$, with $`1`$
the trivial twist. The real ratio $`\rho(\vartheta)=q_2.\mathrm{ratio}(\vartheta)`$
is nonzero and satisfies $`U_{q_2}(\vartheta)=\rho(\vartheta)U_{q_2}(1)`$.
Its numerator is the twisted absolute Hecke $`L`$-value and its denominator
is the untwisted one, with the omitted Euler factors specified in the source.

Set $`S_\ell=D.\mathrm{localPrimeSumTotal}(\ell)`$, the sum over infinite
places of $`D.\mathrm{localPrimeSum}(\ell,D.\mathrm{weight}(\tau),\tau)`$.
For an embedding $`\iota:\mathbb C\to\mathbb C_\ell`$, put
$`|u|_\iota=|\iota(u)|_\ell`$, normalized by $`|\ell|_\ell=\ell^{-1}`$.
There is one $`c_0\ne0`$ depending on the fixed data and pairs, chosen before
the prime, embedding or twist. It satisfies

```math
|\sigma(c_0)|\le \exp(fmb/k+3x^{34})
 \quad\text{for every field automorphism }\sigma\text{ of }\mathbb C.
```

For every prime $`\ell`$, every such $`\iota`$, and every fixed
$`\vartheta`$ with $`\ell\nmid \mathrm NQ(\vartheta)`$, there is a test
form $`\Xi`$ on $`X`$ with

```math
|c_0\rho(\vartheta)|_\iota\,\ell^{-S_\ell}
  \ \le\ |\langle\Xi,\phi_\vartheta\rangle|_\iota. \tag{1}
```

Here and below the Hermitian pairing is linear in its second variable.
[Statement and quantifiers][bound] · [Local exponent][exponent] ·
[Ratio identity, nonvanishing and conjugation][ratio]

| Hypothesis | Where it enters | What its omission leaves open |
| --- | --- | --- |
| $`p`$ is a main pair for $`j`$. | Its point gives the block sizes. Its degree interval gives derivative sharpness and its ramification kills the chosen-place periods. | Existence of the sharp coefficient and the false-lift orthogonality. |
| $`q_2`$ has empty row on four indices. | Its untwisted algebraic part has the flat-pair conjugate bound. The twisted part is given by the ratio identity. | Both the bound on the common scalar and the auxiliary Hecke factor in (1). |
| $`\ell`$ is prime and $`\ell\nmid\mathrm NQ(\vartheta)`$. | The weighted class sums preserve the integral lattice at every coefficient place over $`\ell`$. | Integrality of the final test form. |
| The four adelic determinant characters multiply to $`\chi_X`$. | The point-form seesaw factors the pairing into four kernels. | The identity (2) and its class-sum consequence. |
| The four finite data are read by reduction from a common residue ring. | Their product gives the point-form datum, including the second-block twist row. | The identification of the finite datum used in (2). |
| The chosen $`U(1)`$ level has trivial stabilizers. | The normalized class sum comes from finite character orthogonality, with total mass the integer $`N`$. | The averaging inequality and the final norm comparison using $`N`$. |

## The common scalar and the two finite choices

Split the $`2z`$ indices as $`12,4,4,2z-20`$, in that order. Since
$`z>m\ge 10^4`$ and $`z\le r`$, the last block has even size at least four
and at most $`D.t`$. The two four-index blocks also meet the bound $`D.t`$.
Let $`G`$ be the finite group of weight-zero tame characters with tame part
trivial outside the chosen places. For each $`\eta\in G`$, choose $`q_3(\eta)`$
on the third block and $`q_1(\eta)`$ on the last block. The empty-row
existence lemma gives each pair with the specified tame part and with rank
twist equal to $`\eta`$. These are used at trivial twist throughout.
[Empty-row existence][empty] · [Rank and character choices][choices]

Take $`L`$ to be any $`|G|`$-th root of
$`\prod_{\eta\in G} U_{q_3(\eta)}(1)U_{q_1(\eta)}(1)`$.
All factors are nonzero. The empty-row bound gives each factor absolute
value at most $`\exp(x^{34})`$ under each $`\sigma`$, hence
$`|\sigma(L)|\le\exp(2x^{34})`$. For any $`\psi\in G`$ and any embedding
$`\iota`$, consider the $`|G|`$ products

```math
U_{q_3(\psi\eta^{-1})}(1)\,U_{q_1(\eta)}(1), \qquad \eta\in G.
```

The map $`\eta\mapsto\psi\eta^{-1}`$ permutes $`G`$. The product of their
$`\iota`$-norms is $`|L|_\iota^{|G|}`$, so one has norm at least
$`|L|_\iota`$. Denote that product by $`W`$ and its characters by
$`\psi_3,\psi_1`$, so $`\psi=\psi_3\psi_1`$.
[Flat-pair conjugate bound][flat] · [Mean and factorization][mean]

Write $`d_\tau=p.\mathrm{negWeight}(\tau)-z`$. The main-pair
hypothesis puts these degrees between the reference weights and those
weights plus $`x^{42}`$. Derivative sharpness supplies $`t_0\ne0`$ with
$`|\sigma(t_0)|\le\exp(fmb/k)`$ before the local choices. Put
$`U=U_{q_2}(1)`$ and $`c_0=t_0UL`$. All three factors are nonzero.
The conjugate bounds multiply to the stated bound for $`c_0`$.
[Derivative sharpness][derivative] · [Choice of $`c_0`$][choices]

Now fix $`\ell,\iota,\vartheta`$ with the required coprimality. The first
block uses $`D.\mathrm{twistModulus}(\vartheta,1,\mathrm{false})`$, whose
ideal is generated by $`D.\mathrm{piM}`$, the conjugate of the image of
$`D.\mathrm{piMBar}`$ in $`\mathcal O_E`$. In the specified complex
embedding write $`a_M=\overline{D.\mathrm{piMBar}}`$, with the bar
denoting complex conjugation after embedding. Thus $`a_M`$ is the complex
image of the ideal generator and the scalar used in the Taylor scale
$`a_M\,\mathrm{jetScale}`$. The flag excludes the twist modulus, so the
derivative theorem applies in this very residue ring. It gives a $`12`$-by-$`1`$
residue column $`x_0`$ and monomial exponents $`\alpha`$ with
$`\sum_{b=1}^{12}\alpha_{\tau b}=d_\tau`$. Write

```math
\chi_0=\chi_X/\chi_{2,\vartheta},\qquad
 B_\alpha=\frac{\prod_\tau d_\tau!}{\prod_{\tau,b}\alpha_{\tau b}!},
 \qquad J=(a_M\,\mathrm{jetScale})^{|\alpha|},
 \qquad C=V^{12} B_\alpha J/t_0,
```

where $`V=\mathrm{vacuumScale}`$ at the fixed tower exponent.
Let $`s(g)`$ be the first-block kernel with first-group character
$`\chi_0`$, residue indicator $`1_{x_0}`$ and monomial $`\alpha`$.
The chosen Taylor coefficient is $`J s(1)/\prod_{\tau,b}\alpha_{\tau b}!`$.
Multiplying by $`V^{12}\prod_\tau d_\tau!/t_0`$ gives $`Cs(1)`$.
Consequently $`\ell^{-S_\ell}\le |C|_\iota |s(1)|_\iota`$.
[Ideal generator][generator] · [Residue modulus][modulus] ·
[Taylor scale][taylor] · [Coefficient and scaling][coefficient]

At the chosen $`U(1)`$ level all stabilizers are trivial. Its class
number $`N>0`$ is therefore the class sum of $`1`$. The principal level at
the chosen places lies in this level. Translate the class representatives
by $`g_0`$ so that the identity class has representative $`1`$.
For the characters of the finite class group, the normalized sums of
$`\psi(\det(gg_0))s(gg_0)`$ add up to $`s(1)`$ by character orthogonality.
Every class character lifts to a member of $`G`$. The ultrametric inequality
gives a choice of $`\psi`$ whose normalized sum $`A`$ has
$`|A|_\iota\ge |s(1)|_\iota`$. Choose the factorization
$`\psi=\psi_3\psi_1`$ by the preceding product argument for this same
embedding. The class average uses only characters that lift from the class
group. The product argument ranges over all of $`G`$.
[Class averaging][average] · [Order of local choices][local]

## Constructing the test form

Use the first-block character $`\chi=\chi_0/\psi`$. The determinant
characters of the two untwisted auxiliary blocks are $`\psi_3,\psi_1`$.
The equality of adelic characters for all four blocks is
$`(\chi_0/\psi)\chi_{2,\vartheta}\psi_3\psi_1=\chi_X`$.
Dividing the first-group character by $`\psi`$ multiplies its kernel by
$`\psi(\det g)`$. This explains the direction of the character division
and produces exactly the character used in $`A`$.
[Character product and kernel covariance][characters] ·
[Written account, §35.4][liu]

At a chosen place take the reduction of $`x_0`$ on block one and the
specified basis column on each of blocks two, three and four. The last
basis column makes the combined column injective. At the additional twist
places, which are outside the chosen places, the datum reads a row on
block two. The four data can all be read at $`X.\mathrm{levelModulus}(2)`$.
Its ideal is contained in the derivative-block ideal and the untwisted
level ideals. Reduction from this common ring recovers each block's
datum, so their product gives the point-form datum with the twist supported
in block two.
[Test column and twist row][column] · [Common residue ring and point seesaw][point]

Take the integral Schur vector whose polynomial is $`B_\alpha`$ times
the monomial $`\alpha`$. It is fixed by matrices that fix the first twelve
columns pointwise. Let $`F(h_1,h_2,h_3)`$ be the point form with this vector
at the block diagonal point $`\mathrm{diag}(1,h_2,h_3,h_1)`$ and the datum
just described. Use the weighted lift class sums $`\Sigma_{q,v}`$, which
pair against the corresponding normalized empty-row lifts. Define

```math
\Xi=\Sigma_{q_2,\vartheta}\!\left(h_2\mapsto
  \Sigma_{q_3,1}\!\left(h_3\mapsto
     \Sigma_{q_1,1}\!\left(h_1\mapsto F(h_1,h_2,h_3)\right)\right)\right),
```

where the chosen $`\psi_i`$ specify $`q_i`$ for $`i=1,3`$.
The inner sum is a test form by the source period-vanishing argument.
Its integrality follows from the Schur vector being integral and fixed at
the point. Its orthogonality follows by pairing with the intersection of
the $`X-1`$ idempotent image, the Hecke kernel at the lift root and the
kernel of normalized descent. This orthogonality is required for every
finite split place $`w`$ of $`E`$ with $`\bar w\ne w`$ outside the conjugate
closure of the level. The inner periods vanish on each such intersection,
using ramification of the main pair at the chosen places and the
first-column invariance. The outer sums preserve this
orthogonality and preserve integrality at every coefficient place above
$`\ell`$. For integrality, the weighted sums clear the stabilizer orders
and lift denominators. The remaining denominator from the twist modulus
is a unit because $`\ell\nmid\mathrm NQ(\vartheta)`$.
[Integral Schur vector][vector] · [Weighted sums][weighted] ·
[Test-form period vanishing][period] · [Test-form predicate][test]

## From the kernel identity to the bound

Write $`K_X(g)`$ for the kernel form. The point-form seesaw gives
$`B_\alpha`$ times the product of the four kernels when pairing
$`F(h_1,h_2,h_3)`$ with $`K_X(g)`$. Sum over each of the three empty-row
blocks. A block of size $`h`$ replaces its kernel by its integral algebraic
part and gives a factor $`N V^h`$ on the pairing side. Set $`u=2z-20+8`$.
The resulting equality is

```math
N^3 V^u\,\langle\Xi,K_X(g)\rangle
 = B_\alpha W U_{q_2}(\vartheta)\,\psi(\det g)s(g). \tag{2}
```

The three size contributions are $`2z-20,4,4`$, whose sum is $`u`$.
[One block at a time][sum-block] · [Four-block kernel identity][seesaw]

The unscaled trivial lift is the class sum of $`K_X(gg_0)`$ on $`U(1)`$.
The pairing is linear in this slot. Integrating (2) replaces
$`\psi(\det g)s(g)`$ by $`NA`$. The normalized $`\phi_\vartheta`$ is the
unscaled lift multiplied by $`V^{12+u}J`$. Its scale uses the same $`a_M`$
as the Taylor coefficient. Its exponent is the lift's total row length,
$`\sum_\tau d_\tau=|\alpha|`$ by the choice of monomial.
After cancellation of $`NV^u`$
and substitution of $`U_{q_2}(\vartheta)=U\rho(\vartheta)`$, this gives

```math
N^2\,\langle\Xi,\phi_\vartheta\rangle/\rho(\vartheta)
   =t_0 U W C A. \tag{3}
```

There is no assertion that $`N`$ is an $`\ell`$-adic unit. Its norm is at
most one because $`N`$ is a positive integer. Hence

```math
|c_0|_\iota\,\ell^{-S_\ell}
 \le |t_0 U W C A|_\iota
 = |N^2|_\iota\,|\langle\Xi,\phi_\vartheta\rangle/\rho(\vartheta)|_\iota
 \le |\langle\Xi,\phi_\vartheta\rangle/\rho(\vartheta)|_\iota .
```

The first inequality uses $`|W|_\iota\ge |L|_\iota`$,
$`|A|_\iota\ge|s(1)|_\iota`$ and the derivative inequality.
Multiplication by $`|\rho(\vartheta)|_\iota>0`$ proves (1).
[Lift normalization][lift-scale] · [Class count and norm comparison][normalize]

## The second embedding reads the same twist

For the application, choose the ramified $`q_2`$ with empty row on four
indices over the fixed character $`D.\mathrm{chiM}`$. Its tame parts at
chosen places are nontrivial. Fix an original identification $`\iota`$
of coefficients over $`\ell`$ and take $`\vartheta`$ to be the $`j`$-th power
of the family's twist at $`\iota`$. Coprimality holds for this twist.
Apply (1) once at $`\iota`$, giving $`\Xi`$, and again at
$`\iota\circ\mathrm{conj}`$, giving $`\Xi'`$, holding
$`\vartheta,\phi_\vartheta,\rho(\vartheta)`$ fixed. The coefficient,
character and point form may be selected afresh. Both forms have all-place
integrality and satisfy the same descent-kernel test.

Since the ratio $`\rho(\vartheta)`$ is real, conjugating the scalar from
the second bound gives $`\overline{c_0}\rho(\vartheta)`$. Conjugating the
second pairing gives $`\langle\phi_\vartheta,\Xi'\rangle`$. Multiplication yields

```math
|c_0\overline{c_0}\rho(\vartheta)^2|_\iota\,\ell^{-2S_\ell}
  \le |\langle\Xi,\phi_\vartheta\rangle
              \langle\phi_\vartheta,\Xi'\rangle|_\iota .
```

Both pairings are nonzero, since the scalar on the left is nonzero.
This gives the local lower bound used in the compensated reciprocal
pairing. The untwisted norm, the projected pairing and the inverse-ratio
height enter elsewhere in the full main-pair height.
[Ramified pair and two applications][conjugate] · [Use in the height][height]

## Arithmetic controls

In a scalar model at $`2`$, use $`N=V=J=2`$, $`t_0=4`$, $`U=3`$,
$`W=L=5`$, $`\rho=2`$, and a monomial with exponent pair $`(2,1)`$ at
one place. Its $`B_\alpha=3!/(2!1!)=3`$. On a two-element class group
take $`s(1)=1`$ and $`s(g_1)=-1`$. The sign character gives
$`A=(1+1)/2=1`$. With $`u=12`$ for this arithmetic example,
each term of (2) is $`90/(2^3\,2^{12})`$, and summing and multiplying
by $`2^{24}J`$ gives pairing $`90\cdot 2^{11}`$.
Equation (3) gives $`C=3\cdot 2^{11}`$ and the same pairing.
For $`S_2=11`$, the lower bound is $`2^{-14}`$ and the pairing
has norm $`2^{-12}`$. If the character is forced to be trivial, then
$`A=(1-1)/2=0`$ and the nonzero lower bound fails. In a separate
order-four character model with $`\chi_0=\chi_{2,\vartheta}=1`$,
using $`\psi`$ in the first block gives $`\psi^2`$ as the product.
At a generator this is $`-1`$. Using $`\psi^{-1}`$ gives $`1`$.
The split prime $`5`$ tests the choice of generator separately. In
$`\mathbb Q(i)`$ take $`a=2+i`$. The two roots of $`-1`$ modulo $`25`$
are $`7`$ and $`18`$. At $`i\equiv7`$ the elements $`a,\bar a`$ reduce to
$`9,-5`$, giving valuations $`0,1`$. At $`i\equiv18`$ they reduce to
$`20,-16`$, giving valuations $`1,0`$. In degree three the norm of
$`a^3`$ at the first place is $`1`$, while the extra conjugation gives
$`|\bar a^3|_5=1/125`$ at that same place and fails a unit threshold.
At the second place the two norms are reversed. These examples test
the local normalization and character direction in finite models.

The source inputs are the sharp derivative coefficient, the empty-row
existence, size and ratio results, and the Schur-vector, point-form and
period lemmas above. This deduction awaits independent review.

[bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L691-L714
[exponent]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L65-L78
[ratio]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L250-L276
[empty]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L408-L438
[flat]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L132-L159
[choices]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L715-L752
[mean]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L665-L689
[derivative]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/BoundAttained.lean#L371-L390
[modulus]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L154-L162
[coefficient]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L776-L786
[average]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L93-L172
[local]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L753-L775
[characters]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L642-L650
[column]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L308-L346
[point]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L349-L431
[vector]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/ComparisonOperator/ExchangeData.lean#L766-L799
[weighted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L199-L235
[period]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L448-L552
[test]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/TestedForms.lean#L367-L395
[sum-block]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L239-L286
[seesaw]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L571-L638
[normalize]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L787-L849
[conjugate]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L860-L900
[height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedValueHeights.lean#L902-L936
[generator]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L60-L68
[taylor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Sharpness/BoundAttained.lean#L131-L152
[lift-scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CharacterLiftNorm.lean#L94-L108
[liu]: https://hexagonmath.org/pdf/2611.01236v1#page=353
