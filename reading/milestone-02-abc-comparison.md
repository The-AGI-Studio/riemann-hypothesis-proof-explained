# Comparing short and long forms

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix one admissible datum $`D`$. All spaces, levels, primes, maps, weights and
norms below come from this $`D`$. Write $`U`$ for the full source, $`S\subseteq U`$
for its ramified subspace and $`T`$ for the target. Dimensions are over
$`\mathbb C`$. Set

```math
u=\dim U,\quad s=\dim S,\quad d=\dim T,\quad L=\log b,\quad
 F=faL^4,\quad E=faL^3,\quad H=H_{\rm main},\quad R=m\,\mathrm{rem}.
```

Here $`a=xb`$, $`f`$ is the number of infinite places, $`m`$ is the length
of the lift chain, and $`\mathrm{rem}`$ is the signed arithmetic remainder
from the prime sums. The goal is $`R\le faL^5`$. The proof gives an upper
bound for the size and index of one family and applies Step 21 to that
very family.

For $`g`$ in the finite group $`G`$ at the chosen places above the two level
primes, let $`Q_g=\#G\, e_0\rho(g)\Pi:U\to T`$, where $`\Pi`$ is the Poincaré
map, $`\rho`$ is the group action and $`e_0`$ projects onto the good target.
The maps used on $`S`$ are

```math
P_g=c_B c_{\rm ss}^{-1}Q_g|_S .
```

The seesaw constant $`c_{\rm ss}`$ and positive rational inverse gain factor
$`c_B`$ are fixed on $`D`$. Centrality of $`e_0`$ gives $`P_g=\rho(g)P_1`$ in
the ambient representation. These nonzero scalars preserve images.
The norm and index estimates below apply to the normalized $`P_g`$ itself,
so image invariance alone cannot transfer either estimate to $`Q_g`$.

## B. Few translates reach most of the target

The near-isometry input says that the projected scaled Poincaré map has
positive squared Hilbert–Schmidt norm on the full nonzero source: with
defect $`\eta<1`$ the lower bound is $`(1-\eta)u>0`$. Its range lies in
$`T`$, so $`d>0`$. Use the one-translate estimate for $`Q_g`$ with
$`\epsilon=1/(8b^2)`$. For every subspace $`W\subseteq T`$, of dimension
$`\alpha d`$, there is a $`g`$ for which

```math
\dim Q_g^{-1}(W)\le \tfrac12(1+\alpha+3\epsilon)u .
```

This is the spreading input derived from near-isometry and the translated
second moment. The source map locates the estimates and their conversion.

The new directions from $`Q_g`$ in $`T/W`$ have dimension
$`u-\dim Q_g^{-1}(W)`$. If $`j=d-\dim W>16\epsilon d`$,
this gain is at least

```math
\frac u2(j/d-3\epsilon)\ \ge\ \frac{13}{32}\frac ud\,j
 \ \ge\ \frac{2u}{5d}\,j .
```

Put $`r=2u/(5d)>0`$. Starting at $`W=0`$ makes $`r\le1`$, because the
first gain is at most $`d`$ and at least $`rd`$.
Until the missing dimension is at most $`16\epsilon d`$, one step reduces
it by a factor at most $`1-r\le e^{-r}`$. A step above that threshold adds
a new translate because its gain is positive. Thus after at most
$`k=\lceil\log(1/(16\epsilon))/r\rceil`$ choices we have a finite set
$`\Sigma`$ with full-source span of dimension at least
$`(1-16\epsilon)d=(1-2/b^2)d`$. The rounding costs at most one step:

```math
|\Sigma|u\le ku=\tfrac52(kr)d
 \le\tfrac52(1+\log(b^2/2))d
 \le 5d\log(1+2b^2).
```

The last bound uses $`1,\log(b^2/2)\le\log(1+2b^2)`$ at the admitted scale.

The ramifying operator gives $`u-s\le fu/(N-1)`$, where $`N`$ is the
ramification modulus. The admitted bounds $`f\le b`$ and $`N-1\ge b^9`$
give $`u-s\le b^{-8}u`$. A complement $`U=S\oplus C`$ shows that restricting
every $`Q_g`$ to $`S`$ can remove at most $`|\Sigma|(u-s)`$ dimensions: the
span of the images of $`C`$ has at most that dimension. Since
$`\log(1+2b^2)\le3L`$ for $`b\ge3`$ and $`15L\le2b^6`$ for $`L\ge128`$,

```math
|\Sigma|(u-s)\le 5b^{-8}\log(1+2b^2)d\le 2d/b^2 .
```

For the second elementary inequality one can use
$`2b^6=2e^{6L}\ge36L^2`$.
The images $`P_gS=Q_gS`$ for $`g\in\Sigma`$ therefore span a subspace of
dimension at least $`(1-4/b^2)d`$, and $`|\Sigma|s\le|\Sigma|u`$ keeps the
same count bound.

## A. Shorten the generators and bound the index of the same family

Put $`\beta=H-R+F`$. Let $`S_{\rm sh}`$ consist of the $`\phi\in S`$ that
are integral at every prime place of the source and satisfy

```math
\|\Theta_1P_g\phi\|_\sigma^2\le e^\beta
 \qquad(g\in G,\ \sigma\in\operatorname{Aut}(\mathbb C)).
```

Here $`\Theta_1`$ is the untwisted lift. Theorem A(a) gives
$`\operatorname{span}_{\mathbb C}S_{\rm sh}=S`$. Linearity makes the union of
the $`P_g S_{\rm sh}`$ for $`g\in\Sigma`$ span precisely the subspace just
obtained in B. Choose a basis $`y=(y_1,\ldots,y_n)`$ from that union,
keeping an actual witness $`y_i=P_{g_i}\phi_i`$ for each $`i`$. Then
$`(1-4/b^2)d\le n\le d`$. Choosing arbitrary linear combinations from the
span would lose the individual witnesses and their size and index bounds.

At each $`\sigma`$, the Gram determinant of the untwisted lifts of $`y`$
is a squared volume. Hadamard bounds it by
$`\prod_i\|\Theta_1 y_i\|_\sigma^2\le e^{n\beta}`$.
The target twisted lattice measures the same squared norms, so its
logarithmic covolume bound for $`y`$ is $`c=n\beta`$.

For the index, the single-translate bound charges $`2E`$ per dimension
of $`S`$. Its local input gives, for every prime $`\ell`$ and prime place
over it, a submodule with colength exponent at most $`u e_\ell`$ on which
$`P_g`$ lands in the integral target lattice. Here $`e_\ell\ge0`$ and
$`\sum_{\ell\in A}e_\ell\log\ell\le E`$ for any finite prime set $`A`$.
It yields a logarithmic index bound $`uE\le2sE`$ because the same
codimension bound gives $`s\ge u/2`$. The local integrality is the one in
the twisted lattice, with tests for every allowable twist at that prime.
Partition the $`y_i`$ by their witnesses $`g_i`$; direct sums of the local
index matrices multiply their determinants, adding the logarithmic
bounds. Applying B's count to the sum gives

```math
\delta\ \le\ |\Sigma|s\,(2E)\ \le\ dI,\qquad
 I=10\log(1+2b^2)E .
```

We pass the upper bound $`dI`$ as the index parameter to Step 21. The
quantity charged at this stage is the source dimension per translate.

## C. Isolate the signed remainder

Step 21 gives, for this independent $`y`$ of the required size, with the
index and covolume just established,

```math
d(H-3F)\le n(H-R+F)+2dI. \tag{1}
```

It counts the index twice. Its other terms have different weights:
the covolume uses $`n`$, while the lower bound uses $`d`$.
Since $`H\ge0`$ and $`F>0`$, the inequality $`n\le d`$ gives
$`n(H+F)\le d(H+F)`$. Inserting only that bound into (1) and moving the
signed remainder gives

```math
nR\le 4dF+2dI.
```

The sign of $`R`$ was unrestricted. Since $`4/b^2\le1/2`$, we have
$`n\ge d/2>0`$. With $`J=4F+2I`$ we may follow the source and use
$`dJ\le d|J|\le 2n|J|`$. Divide by $`n`$ to get

```math
R\le |2J|=8faL^4+40\log(1+2b^2)faL^3
 \le 128faL^4\le faL^5 .
```

Here $`2J\ge0`$ by the definitions, the logarithm is at most $`3L`$, and
$`L\ge128`$ follows already from $`\log L\ge10^{12}P.\mathrm{constantBound}`$
with $`P.\mathrm{constantBound}\ge64`$. This proves the comparison used in
Theorem 9.4. Step 23 uses the upper bound on the signed remainder.

For a finite arithmetic example, take $`d=100,\ n=96,\ H=20,\ F=2,\ I=3,\ R=14`$. Then $`\beta=8`$, and (1) reads $`1400\le768+600`$,
which fails. The exact comparison in that example allows
$`R\le (768+600-1400)/96+14=41/3`$. The dimension-only relaxation
gives $`nR\le100(8+6)`$, a looser bound. Decreasing $`R`$ to $`13`$
satisfies (1). This example tests the algebra of the comparison with
formal inputs.

[Source map](milestone-02-abc-comparison-map.md) ·
[Step 21](milestone-02-long-forms.md) ·
[Liu, Theorem 9.4](https://hexagonmath.org/pdf/2611.01236v1#page=36)
