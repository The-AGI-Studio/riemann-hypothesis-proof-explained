# Long forms and lattice completion

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix the admissible datum $`D`$ throughout. Let $`\mathcal T`$ be its complex target
space, $`d=\dim_{\mathbb C}\mathcal T`$, $`L=\log b`$, and $`E_0=faL^4`$.
Write $`H_{\rm dir}`$ and $`H_{\rm main}=mkH_{\rm dir}`$ for the direction
and main amounts. The scale $`b`$ is positive. For each $`m`$-fold twist
$`\vartheta`$, let $`\Theta_\vartheta`$ be the lower-chain lift on $`\mathcal T`$.
These maps are injective. In the twisted lattice of the target, the volume
at $`\vartheta`$ is $`Z(\vartheta)=\det(\Theta_\vartheta^*\Theta_\vartheta)`$.
The untwisted squared norm of a conjugate is computed in the lattice using
the same value coordinates and metric as the lift. [Target lattice](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/IntegralTargetForms.lean#L85-L116).

**Theorem C.** Let $`y=(y_1,\ldots,y_n)`$ be independent in $`\mathcal T`$, with
$`n\ge(1-4/b^2)d`$. Suppose its twisted-lattice index is at most $`\delta`$
and its untwisted covolume is at most $`c`$. Then

```math
c+2\delta\ \ge\ d(H_{\rm main}-3E_0).
```

Here covolume at most $`c`$ means the Gram determinant of the untwisted
lifts of $`y`$, after conjugating the coordinates by any $`\sigma\in \operatorname{Aut}(\mathbb C)`$, is at most $`e^c`$. It is a bound on the
square of geometric volume. The index bound means that for each prime place
$`\iota`$ over $`\ell`$ one integral matrix takes $`y`$ to a family whose lifts
are integral for every twist allowed at $`\ell`$. The matrix has determinant
valuation at most $`e_\ell`$. These common prime allowances are nonnegative
and $`\sum_{\ell\in S}e_\ell\log\ell\le\delta`$ for every finite set $`S`$ of
primes. A prime place includes an isomorphism $`\mathbb C\simeq\overline{\mathbb Q}_\ell`$. [Index](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L144-L164),
[covolume](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L268-L276),
[Liu §36.4](https://hexagonmath.org/pdf/2611.01236v1#page=357).

## Inverse height of the chain

Choose a single regular family $`\xi_\iota`$ on $`D`$, with one twist at each
prime place. Its modulus norm $`NQ(\xi_\iota)`$ is coprime to the prime of
$`\iota`$. The small-ratio bound for each required inverse Hecke-value
ratio is $`x_1`$ in the family height, with the allowable powers and signs
specified by the regularity input. The same family gives, for every
$`1\le j\le m`$, the single-lift height

```math
\operatorname{ht}\left(\frac{Z_j(1)}{Z_j(\xi_\iota^{\,j})}\right)
 \le d(E_0/m-kH_{\rm dir}).
```

This invokes regular-family existence and the single-lift bound. All
heights here refer to families across prime places. They use a common
multiplier, an archimedean bound for that multiplier and a sum of local
allowances. Products add the upper bounds. [Regular family and single lifts](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L135-L151).

The inverted factorization writes $`Z(1)/Z(\vartheta)`$ as
$`s(\vartheta)^{-d}\prod_{j=1}^m Z_j(1)/Z_j(\vartheta^j)`$.
The scalar $`s(\vartheta)`$ is a fixed half-integral power of the modulus
norm times a product over $`1\le i<j\le m`$ of quotient ratios. Each has
at most $`t`$ underlying Hecke-value factors. The modulus power is a
local unit at the selected prime, even when the exponent is negative or
half-integral. Thus $`s(\xi_\iota)^{-1}`$ has height at most $`m^2tx_1\le b`$.
Its $`d`$-th power charges $`db`$. The $`m`$ single-lift bounds add to
$`d(E_0-mkH_{\rm dir})`$. Consequently

```math
B_{\rm vol}=d(b+E_0-H_{\rm main})
```

is an upper bound for the height of $`Z(1)/Z(\xi_\iota)`$.
[Liu, Proposition 36.5](https://hexagonmath.org/pdf/2611.01236v1#page=357),
[inverse ratio](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L153-L204).

## Choose the added vectors

The auxiliary-form input supplies a common scalar function
$`\gamma(\vartheta)\ne0`$, with $`\gamma(1)=1`$. Its absolute value is a fixed
half-integral power of $`NQ(\vartheta)`$ times the product of the $`m^2`$
turn ratios indexed by $`0\le i,j<m`$. It also supplies a spanning set
of auxiliary forms in $`\mathcal T`$. In the source this comes from the
spanning forms with short lifts on $`Y_0`$. The normalized scalar is the
original scalar divided by its value at the trivial twist. The surjective
scaled projection onto the target preserves the requisite integrality and
bounds every untwisted conjugate's squared norm by
$`\exp(x^{99}+x^{202}b^2)\le\exp(2x_1^2b^2)`$, since $`x\ge1`$,
$`x_1\ge x^{10^6}`$ and $`b\ge1`$. [Auxiliary span](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L39-L101),
[Liu, Theorem 33.19](https://hexagonmath.org/pdf/2611.01236v1#page=314).

Take the images of the spanning set in $`\mathcal T/\operatorname{span}(y)`$.
Select a basis there from those images and take their original representatives
$`z_1,\ldots,z_{n'}`$. In a linear relation among $`y,z`$, reducing modulo
$`\operatorname{span}(y)`$ kills all the coefficients of the $`z_i`$, then
independence kills the rest. This gives a basis with $`n+n'=d`$. Each
$`z_i`$ retains both properties of an auxiliary form.

- $`\gamma(\vartheta)\Theta_\vartheta z_i`$ is integral at every prime place
  whose prime is coprime to $`NQ(\vartheta)`$. This includes both $`\iota`$
  and its complex-conjugate place for the **same** twist $`\xi_\iota`$.
- Every conjugate of $`\Theta_1z_i`$ has squared norm at most
  $`\exp B_{\rm short}`$, where $`B_{\rm short}=2x_1^2b^2`$.

By the turn-ratio product, $`|\gamma(\xi_\iota)|^{-1}`$ has height at most
$`m^2tx_1`$. Squaring gives a separate bound
$`B_{\rm den}=2m^2tx_1\le b`$ for $`|\gamma(\xi_\iota)|^{-2}`$.
Indeed $`m^2\le4x`$ and $`t=5r\le15x^5`$, so
$`2m^2tx_1\le120x^6x_1\le120x_1^2\le x_1^{10^6}\le b`$, using $`x_1\ge2`$.
The turn ratios and the chain quotient ratios supply different scalar
products. [Basis extension](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/General/LinearAlgebra/GramDeterminant.lean#L30-L48),
[turn-ratio height](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L103-L115).

## Apply the twisted-lattice inequality

Write $`G_\vartheta`$ for the Gram determinant of the lifted full basis
$`(y,z)`$. Its change from one twist to another is the ratio of the two
volumes, because the Gram determinant of the basis before lifting cancels.
With $`\xi=\xi_\iota`$, factor the constant $`G_1`$ as

```math
G_1 =
 \bigl(|\gamma(\xi)|^{2n'}G_\xi\bigr)\,
 \bigl(|\gamma(\xi)|^{-2}\bigr)^{n'}\,
 \frac{Z(1)}{Z(\xi)}.
```

The first factor has family height at most $`2\delta`$. Locally use the
index matrices at $`\iota`$ and at its conjugate place for the two sides
of the Gram matrix. Each costs $`e_\ell\log\ell`$, and the pairing of the
resulting integral lifts is integral. The second factor costs at most
$`n'B_{\rm den}`$. The third has the inverse-chain height above.
At infinity the Gram determinant of the full basis is bounded by the
Gram determinant for $`y`$ times the squared lengths of the added vectors,
using orthogonal projection or Hadamard on the complement. This bounds
every conjugate of $`G_1`$ by $`\exp(c+n'B_{\rm short})`$. Injectivity and
independence give $`G_1\ne0`$. The product-formula consequence for a
nonzero constant family adds the height bound and the conjugate bound and
makes their sum nonnegative. This is the application of Liu's Theorem
7.14. [Twisted-lattice theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/TwistedLattice.lean#L444-L508),
[Liu, Theorem 7.14](https://hexagonmath.org/pdf/2611.01236v1#page=27).
In particular

```math
0\le c+2\delta+n'(2x_1^2b^2+b)+d(b+E_0-H_{\rm main}).
```

Since $`n'=d-n\le4d/b^2`$, the total charge for added vectors satisfies

```math
n'(2x_1^2b^2+b)\le4d(2x_1^2+b^{-1})\le db.
```

For the last inequality, $`b\ge x_1^{10^6}`$, $`x_1\ge2`$, and
$`4(2x_1^2+b^{-1})\le9x_1^2\le b`$. The other $`db`$ is the chain-scalar
charge already inside $`B_{\rm vol}`$. Since $`f,x,L\ge1`$ and $`a=xb`$,
$`b\le E_0`$. The combined error $`d(E_0+2b)`$ is therefore at most
$`3dE_0`$. Rearranging proves Theorem C. [Completion cost and conclusion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean#L208-L248).

## A two-dimensional calculation

Use the ordinary lattice $`\mathbb Z^2`$ with the Euclidean metric and a
trivial lift. Take $`y=(1/2,0)`$ and add $`z=(0,3)`$. The ranks are $`1`$
and $`2`$. The squared lengths are $`1/4`$ and $`9`$, and the full Gram
determinant is $`9/4`$. At prime $`2`$, multiplying $`y`$ by $`2`$ clears
its denominator with valuation $`1`$, so $`\delta=\log 2`$. The $`y`$
Gram bound gives $`c=\log(1/4)`$. Hence $`c+2\delta=0`$, whereas
$`c+\delta=-\log2`$. The full cleared Gram determinant is $`9`$, exactly
four times the original. This calculation illustrates the squared metric
and the two index factors in Theorem 7.14.

## What Step 22 receives

On the same $`D`$, the caller supplies one family from the short forms and
the translates. With $`\beta=H_{\rm main}-m\,\mathrm{rem}+E_0`$ and
$`I=10\log(1+2b^2)\,\mathrm{errorUnit}`$, the caller supplies
$`c=n\beta`$, $`\delta=dI`$, independence and the required lower bound
on $`n`$. Theorem C returns $`d(H_{\rm main}-3E_0)\le n\beta+2dI`$.
The comparison that uses this inequality belongs to Step 22.
[Main inequality caller](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean#L94-L141).
