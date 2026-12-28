# Milestone 02. Freeness at the chosen and conjugate levels

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix one admissible datum $`D`$ from the field-and-level construction. Keep its field $`E`$, size
parameters, two distinct principal primes $`p_0,p_1`$ and factor $`\pi_M`$ throughout. Write
$`f=[E:\mathbb Q]/2`$, $`M=p_0p_1`$, and $`n_m=k+m(t+1)`$, with $`k=r+1-m`$ and $`t=5r`$.
The field construction is the first imported input. The argument below starts with its
output and works for any such $`D`$. The small numerical example is a separate illustration.

## The two halves above each prime

Let $`C_i`$ be the prime ideals above $`p_i`$ containing $`\pi_M`$ and let
$`\bar C_i=\{\bar w:w\in C_i\}`$, with the bar denoting complex conjugation on $`E`$.
The factor called $`\pi_M`$ is the conjugate of the element called $`\mathrm{piMBar}`$
in the datum. The norm identity in the ring of integers is $`\pi_M\bar\pi_M=p_0p_1`$.

The specified $`p_i\equiv1\bmod q_2^2`$ gives complete splitting in $`E`$ through
$`p_i\equiv1\bmod q_1d`$. Consequently there are $`2f`$ distinct places above $`p_i`$,
all unramified, all with residue field of order $`p_i`$, and grouped into $`f`$
conjugate pairs. Normalize the additive valuation $`v_w`$ to be one on a uniformizer.
Since $`v_w(p_i)=1`$ and $`p_{1-i}`$ is a unit at $`w`$, we have

```math
v_w(\pi_M)+v_w(\bar\pi_M)=1\qquad(w\mid p_i).
```

Both terms are nonnegative integers. Conjugation swaps them. If the first is one
at $`w`$, the second is one at $`\bar w`$, and conversely. Thus $`C_i`$ and $`\bar C_i`$
are disjoint, each of size $`f`$, and each has norm product $`p_i^f`$. All places
in $`C_0\cup C_1`$ are distinct because $`p_0\ne p_1`$. Their norm product is
$`M^f`$, as it is for $`\bar C_0\cup\bar C_1`$. An integral finite adele is divisible
by the rational integer $`p_i`$ exactly when it vanishes modulo every place in
$`C_i\cup\bar C_i`$. A congruence modulo one factor alone tests its own half.

## The strict threshold at both primes

The admissible bounds $`m\le2\sqrt{x}`$ and $`r\le3x^5`$, with $`k\le r`$, give

```math
n_m\le r+m(5r+1)\le3x^5+30x^{11/2}+2\sqrt{x}\le35x^{11/2}.
```

Use $`x\ge2`$, which the admissible scale satisfies. The two successive comparisons
$`x^{10^6}\le x_1`$ and $`x_1^{10^6}\le b`$ imply $`b\ge x^{10^{12}}`$. Since
$`64\cdot35^2=78\,400<2^{17}\le x^{17}`$,

```math
(8n_m)^2\le78\,400x^{11}<x^{28}\le b^{10}\le p_i\qquad(i=0,1).
```

Now let $`s`$ be the rank of the unitary space under consideration. For $`s\le4n_m`$
the exact comparison is

```math
(2s)^{[E:\mathbb Q]}=((2s)^2)^f\le((8n_m)^2)^f<p_i^f.
```

Here $`f>0`$, and the tower gives at least two infinite places as required by the
formal statement. The exponent on the left is the full field degree even though
the norm product on the right uses one half of the places.

## From the threshold to a free level

Use the standard definite Hermitian form. Write $`G_f`$ for its finite adelic unitary
group, $`\Gamma`$ for the rational points embedded there, and $`K`$ for a subgroup
of the integral finite adelic unitary group. The stabilizer of $`gK`$ under $`\Gamma`$
consists of $`\gamma`$ with $`g^{-1}\gamma g\in K`$. Suppose $`K`$ reduces to the identity
at every place in one of $`C_i`$ or $`\bar C_i`$, and call that set $`S`$.

Take $`\delta=\operatorname{tr}(\gamma-I)=\operatorname{tr}(g^{-1}\gamma g-I)`$.
The second expression is integral at every finite place because $`g^{-1}\gamma g`$
is integral there. The first lies in $`E`$, so $`\delta`$ belongs to $`\mathcal O_E`$.
It also lies in every prime ideal in $`S`$. Their distinctness gives
$`\delta\in\prod_{w\in S}w`$, since intersection and product agree for distinct maximal
ideals. If $`\delta\ne0`$, the inclusion of the ideal $`(\delta)`$ in that product gives

```math
|N_{E/\mathbb Q}(\delta)|\ge\prod_{w\in S}Nw=p_i^f.
```

At every complex embedding $`\gamma`$ is unitary for a positive definite form.
In an orthonormal basis its diagonal entries have absolute value at most one, so
$`|\sigma(\delta)|\le2s`$. Taking the product over the full set of embeddings yields
the contradictory upper bound $`(2s)^{2f}<p_i^f`$. Therefore the trace of $`\gamma`$
is $`s`$. At any one complex embedding,

```math
\operatorname{tr}\big((\gamma-I)^*(\gamma-I)\big)=
2s-2\operatorname{Re}\operatorname{tr}(\gamma)=0.
```

This trace is the sum of the squared absolute values of the entries of $`\gamma-I`$.
The embedding is faithful, so $`\gamma=I`$. This is the definite unitary argument in
Liu, Lemma 16.3. [Liu §16.1](https://hexagonmath.org/pdf/2611.01236v1#page=90)

Write $`K_{\rm ch}`$ for the level reducing to $`I`$ throughout $`C_0\cup C_1`$, and
define the conjugate level by testing $`\bar C_0\cup\bar C_1`$. In the standard
unitary group, local conjugate components are related by inverse transpose under
the conjugate identification, so identity reduction of an integral unitary element
transports to the paired place. The proof also works directly on the conjugate
places, with their own ideals and unchanged norm product. A principal level of
modulus divisible by $`\pi_M`$ is contained in $`K_{\rm ch}`$. The corresponding
divisibility by $`\bar\pi_M`$ gives containment in the conjugate level. A smaller
subgroup inherits freeness. The source's one-prime result uses rank $`\le4n_m`$,
and its wrapper for $`K\subseteq K_{\rm ch}`$ is called at rank $`\le2n_m`$.
The additional Bessel wrapper uses rank $`\le k`$ and its own comparison
$`(2s)^2\le k^4<k^{10}\le b^{10}\le p_i`$, with $`k\ge1000`$.
Every invocation keeps the same $`p_i`$ in its congruence and its norm product.

## What the consumers get

When a level $`K`$ is free, a rationally invariant and right-$`K`$-invariant class
sum with Haar measure normalized to give $`K`$ volume one has coefficient one at
every class representative. At an integral level whose stabilizers may be nontrivial,
the coefficient is $`1/|\Gamma\cap gKg^{-1}|`$. The [source map](milestone-02-conjugate-level-freeness-map.md)
lists the exact applications. The following are the deductions freeness supplies.

- **Finite chains and short forms.** The lower chain uses the level of each $`X_j`$
  for $`j<m`$. Its chosen-level condition and the rank bound make the jointly invariant
  chain integral a plain sum of products of the lift kernels. Removing stabilizer
  weights needs both the stated joint invariance and freeness. The short-form
  arguments use free levels on $`X_0`$ and on the grid side to apply the short-basis
  theorem. The grid last path checks both choices of half and every rank through
  $`j=m`$ with $`\pi_M\mid\mathrm{gridLevelGen}`$, including the terminal class integral.
- **Terminal and glued coordinates.** The last residue level on $`Y_m`$ is integral
  and reduces to identity at the chosen places. The extra conditions at $`Q`$ preserve
  that containment. Freeness turns its class pairing into the block Weyl pairing
  with no stabilizer denominators, giving the lattice norm identity at the trivial
  twist. The first gluing factor uses its row-fixing level inside $`K_{\rm ch}`$.
  The other uses principal level $`\pi_M^2`$. Their one-class evaluations and plain
  class sums follow with their separate rank bounds.
- **Definite dimension and rank one.** For the definite space of rank $`r`$, freeness
  converts the class mass at the chosen level into the number of classes. The index
  is the order of the chosen rank-$`r`$ residue group. The dimension is the product
  of that class count and the formal degrees. The rank-one applications use
  $`K_{\rm ch}`$ on $`U(1)`$, including the plain theta-kernel sum and the projection
  and twisted-height estimates.
- **One-prime Bessel tests.** On a diagonal Bessel term, project a rational Bessel
  element to the definite rank-$`k`$ group. After conjugation by the class representative
  that component is integral and has identity reduction at the chosen places for
  the test prime. The one-prime lemma kills it and leaves the unipotent term. The scalar
  test applies the same lemma in rank one to an integral norm-one scalar reducing to
  identity at every chosen place above that same prime. The scalar is then one.
  In the near-Bessel second moment, a residue matching a Bessel element at $`p_i`$
  meets at the chosen and conjugate places. Its meeting norm therefore includes
  $`p_i^{2f}`$, whereas the scalar freeness test uses only $`p_i^f`$. The lower bound
  $`p_i^{2f}\ge(M/b)^f`$ uses $`p_{1-i}/p_i\le b`$ from the two prime windows.
  The separate $`M`$-divisibility test on an arbitrary integral adele needs both
  halves above both primes.

For an arbitrary integral $`K`$ of rank $`s\le2n_m`$, conjugate the stabilizer
by $`g^{-1}`$ into $`K`$ and reduce at the chosen places above both primes.
The kernel lies in the stabilizer at $`K_{\rm ch}`$ and is trivial. Hence the
original stabilizer embeds into $`\prod_i\mathrm{GL}_s(\mathbb F_{p_i})^f`$.
Admissible sizes give $`2n_m\le rt`$; block embedding into rank $`rt`$ makes

```math
G=\prod_{i=0}^1|\mathrm{GL}_{rt}(\mathbb F_{p_i})|^f
```

a common multiple of the stabilizer orders. Counting matrices gives
$`\log G\le(rt)^2 f\log M\le x^{32}`$ with the existing size bound. This is where
the weighted integrality arguments get a factor that clears the stabilizer
denominator. The map records which consumers use one or two such factors.

## A calculation and its limits

In the small field $`E_0=\mathbb Q(i,\sqrt 2)`$, take $`p_0=73,\ p_1=97`$ and
$`\pi=(3+8i)(9+4i)`$. The two Gaussian norms are $`73`$ and $`97`$.
Complex conjugation negates $`i`$ and fixes $`\sqrt2`$.

| Prime | Chosen reductions of $`i,\sqrt2`$ | Conjugate reductions of $`i,\sqrt2`$ | Norm product of each half |
| --- | --- | --- | --- |
| $`73`$ | $`27,\ \pm32`$ | $`-27,\ \pm32`$ | $`73^2=5329`$ |
| $`97`$ | $`22,\ \pm14`$ | $`-22,\ \pm14`$ | $`97^2=9409`$ |

For example $`3+8\cdot27\equiv0\bmod73`$, $`9+4\cdot22\equiv0\bmod97`$, and
$`32^2\equiv2\bmod73,\ 14^2\equiv2\bmod97`$. Each line describes two places per half.
At rank four the bound is $`8^4=4096`$: each half of either prime exceeds it.
Using just one of the two residue fields would supply $`73`$ or $`97`$, and repeating
the same place twice does not produce two distinct ideal factors. The numbers
illustrate the criterion and leave the large-datum existence theorem as an input.

The definite form is necessary for this argument. On the split form with Gram matrix
$`\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)`$, the upper unipotent
$`\left(\begin{smallmatrix}1&iM\\0&1\end{smallmatrix}\right)`$ preserves that form, is
integral and reduces to identity at all places above $`M`$, yet is nonidentity.
Its trace equals its rank. The absolute-value and sum-of-squares steps above
use definiteness even when the finite congruences hold.

The field construction, finite level descriptions, joint invariance, Weyl pairings,
formal degrees, and Bessel decomposition enter through their named sources. The
numerical threshold, the norm argument, and the effect of the stabilizer weights
are the deductions here. This is an author derivation, with independent review pending.
