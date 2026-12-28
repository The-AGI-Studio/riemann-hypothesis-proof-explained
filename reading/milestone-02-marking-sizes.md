# The sizes needed to mark an exceptional prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Choose one admissible datum $`D`$ by the existence theorem in
[milestone 02](milestone-02-field-places-levels.md). Every size below comes
from that symbolic choice. Small numbers illustrate individual calculations.

Marking removes collisions between certain pairs of infinite places. It
restricts the integral source forms to a smaller module. We bound the cost of
that restriction and the valuation of the composite lift on that same module.
[Liu, §§19.4–19.5 and 21.9](https://hexagonmath.org/pdf/2611.01236v1#page=127)

## The cycle and its parameters

Take an exceptional rational prime $`p<x_1`$ and a coefficient embedding
$`\iota_p:\mathbb C\hookrightarrow\mathbb C_p`$. Here exceptional means
$`\chi_K(p)=-1`$, $`p\not\equiv\pm1\pmod m`$, and the order $`o_0`$ of
$`-p\bmod q_0`$ is odd and at most $`R=\min\{h\ge0:m\le p^h\}`$.
The parameter conditions give $`p\ge13`$. The number $`m`$ counts the lifts,
$`k`$ is the source rank, $`a=xb`$ is the degree at an $`a`$-place, and
$`f`$ counts the infinite places of $`E`$.

An $`a`$-place is an infinite place in the class $`1\bmod q_0`$. A mark
$`\Lambda`$ is a set of primes over $`p`$ induced by $`a`$-places, with at most
one from each conjugate pair. A full mark meets every pair induced by an
$`a`$-place. Multiplication by the class of $`(-p)^{o_0}`$ takes each
$`a`$-place to an $`a`$-place inducing the distinct conjugate prime. Thus
choosing one member of each pair that occurs gives a full mark.

Fix $`\mathfrak l\in\Lambda`$. Let $`o`$ be the order of the class of $`-p`$
in the group of infinite places and $`n`$ the order of its $`o_0`$-th power.
Reduction to $`q_0`$ gives $`o_0\mid o`$, so $`o=o_0 n`$. The orbit of an
$`a`$-place inducing $`\mathfrak l`$ consists of all $`a`$-places inducing
$`\mathfrak l`$ or $`\overline{\mathfrak l}`$. Thus $`n\le f`$. Even
positions induce $`\mathfrak l`$, and odd positions induce
$`\overline{\mathfrak l}`$. Write $`n=2h_{\mathfrak l}`$. At the odd
positions compose the selected embedding with complex conjugation to read
all letters in the valuation ring at $`\mathfrak l`$. The local Frobenius
construction gives the residue congruence between successive letters with
exponent $`P=p^{o_0}`$. The residue field has size $`q=P^n=p^o`$.
The cycle theorem writes $`N`$ for our length $`n`$. The level prime of
$`D`$, also denoted $`N`$ elsewhere, satisfies $`N\ge x_1>p`$.

The orbit lemma gives $`m\mid o`$, hence $`m\le o_0n`$. Since $`m>1`$, the
least-power condition is $`p^{R-1}<m\le p^R`$. Write $`2^s=m^{22}`$ and
let $`l_0`$ be the least power of three strictly above $`27s`$.
Then $`m\le2^s\le p^s`$ gives $`o_0\le R\le s<l_0`$.
The fraction in the elementary-divisor estimate is $`\theta=1/(m^2f)`$.

## The two large-degree comparisons

Put $`y=\log x,\ U=\log x_1,\ L=\log b`$. The scale conditions give
$`10^6 y\le U`$, $`10^6 U\le L`$, $`U^6\le L`$, $`L^{100}\le x`$ and
$`C_0\le10^{-12}\log L`$, where $`C_0\ge64`$ is the parameter bound.
In particular $`U\ge1000`$, $`L\ge64`$, $`L\ge10^{12}y`$ and
$`s\le32y\le U\le x`$. The rank bounds give $`x^5\le r\le3x^5`$ and
$`\sqrt x\le m\le2\sqrt x\le x`$. Thus $`x^5/2\le k=r+1-m\le x^6`$.
Since $`0<R\le x`$, both $`2R\le k`$ and $`mR^2\le k`$ follow, using
$`2x,x^3\le x^5/2`$. Also $`0<\theta\le1`$.

For the lower comparison $`m\ge L^{50}\ge5L`$ and
$`\log(a^4)=4(y+L)\le5L`$. Thus

```math
\log q=o_0n\log p\ge m\log p\ge m\ge5L\ge\log(a^4),
```

where $`p\ge13>e`$. This gives $`q\ge a^4`$.

For the upper comparison $`l_0\le81s\le2592y`$, so

```math
6l_0^2U\le6\cdot2592^2U^3\le U^6\le L.
```

The middle step uses $`1000^3>6\cdot2592^2`$. Divide by two and exponentiate
to get $`x_1^{3l_0^2}\le\sqrt b`$. Since $`o_0R\le l_0^2`$ and $`p<x_1`$,
this bounds $`P^{3R}=p^{3o_0R}`$ by $`\sqrt b`$.

For the remaining factor $`\log q=o_0n\log p\le o_0nU`$.
The field bound $`f\le e^{C_0}x^{11}L^{1/5}\le x^{12}`$ follows from
$`C_0+\log L/5\le(10^{-12}+1/5)y/100<y`$. Using $`n\le f`$,

```math
\frac{nk\log q}{\theta}
 \le n^2 k\,o_0\,U\,m^2 f\le x^{24+6+1+1+2+12}=x^{46}.
```

The fifth power is at most $`x^{230}\le\sqrt b`$ by $`L\ge10^{12}y`$.
The product with $`P^{3R}`$ is therefore at most $`b\le a`$.

## The two terms in the divisor constant

Write $`A_{\mathfrak l}=a h_{\mathfrak l}`$, the scale exponent at
$`\mathfrak l`$. The divisor constant is

```math
c=na\left(\frac{1}{P^{2R}}+\frac{R^2}{kP}\right).
```

From $`m\le p^R`$, $`p\le p^R`$ and $`p\le P`$, we obtain
$`mp\le p^{2R}\le P^{2R}`$. From $`mR^2\le k`$ and $`p\le P`$,
we obtain $`mpR^2\le kP`$. Each term is at most $`1/(mp)`$, so
$`3c\le6na/(mp)=12A_{\mathfrak l}/(mp)`$.

For a small arithmetic example take $`p=13,\ m=16,\ R=2,\ o_0=1`$
and $`n=16,\ k=64,\ a=8`$. Then $`13<16\le169`$, $`mp=208\le13^4=28{,}561`$
and $`R^2/(kP)=1/208`$. The bound on $`3c`$ is $`48/13`$.
Lowering $`k`$ to $`63`$ makes the second term $`4/819>1/208`$ even
though the block still fits. This example checks the divisor comparison.

## The source module and its two estimates

Let $`\mathcal M`$ be the integral source module at the $`X_0`$ level and
$`d_S`$ the complex dimension of the source space. Let $`Y_{\mathfrak l}`$
be the index-$`R`$ Hecke operator scaled by $`p^{A_{\mathfrak l}}`$. The
local Hecke identification uses the stated cycle, the nonunit $`p`$, the
valuation ring and splitting at $`\mathfrak l`$, its maximal compact
condition and the two conjugate lists of letter embeddings. Evaluation at
class representatives intertwines the scaled operator with the operator
on edges. At this interface the elementary-divisor theorem says that
$`Y_{\mathfrak l}`$ preserves the lattice and, for each integer $`j_0\ge0`$,
$`Y_{\mathfrak l}\mathcal M+p^{j_0}\mathcal M`$ has colength exponent
$`\le(3c+\theta j_0)d_S`$ in $`\mathcal M`$. A colength exponent $`i`$
means the index divides $`p^i`$ in the lattice sense.

Put $`Y_\Lambda=\prod_{\mathfrak l\in\Lambda}Y_{\mathfrak l}`$ in the
chosen order and $`j_p=\lceil 2mfa/p\rceil`$. The common modulus is
$`p^{j_p}`$. The colength bounds add under composition of the
lattice-preserving operators. There are $`m`$ copies of the list in
$`Y_\Lambda^m`$. Each $`a`$-place contributes to at most one
$`A_{\mathfrak l}`$, so $`\sum A_{\mathfrak l}\le af`$.
Each marked prime has an inducing $`a`$-place, so $`|\Lambda|\le f`$.
The cost before multiplying by $`d_S`$ is at most

```math
m\sum_{\mathfrak l\in\Lambda}
 \left(\frac{12A_{\mathfrak l}}{mp}+\frac{j_p}{m^2f}\right)
 \le \frac{12fa}{p}+\frac{2fa}{p}+\frac1m
 =\frac{14fa+p/m}{p}.
```

Since $`p<x_1\le b\le a,\ mf\ge1`$ and $`L^2\ge15`$, the numerator is
at most $`15fa\le faL^2`$. Thus the cost is at most
$`\lambda_p=\operatorname{loss}(p)=faL^2/p`$ in the exceptional branch.
The definition multiplies the loss by $`m`$ when $`p\equiv\pm1\bmod m`$.
For the summation take $`m=16,\ f=2,\ a=16,\ p=13`$ and two disjoint
fibres of one $`a`$-place each. Then $`j_p=79`$ and the cost is
$`384/13+79/16\le448/13+1/16`$.

Now take a full mark. In each collision the odd step conjugates the
prime, so at least one member lies above the marked side. The collision
sum after marking is zero. Put
$`B=|\Phi_a\cap\operatorname{placesInducing}\Lambda|a/x_1`$.
At each stage $`j<m`$ the lower-lift estimates bound the charge for the
transfer exponent and low columns by $`\lambda_p/m+B`$.
The stage's divisibility supplies at least $`g_p/m+B-\lambda_p/m`$,
where $`g_p`$ is the gain. Subtraction and summation give a gauge exponent
at most $`2\lambda_p-g_p`$ on $`Y_\Lambda^m\mathcal M`$.

An element of $`S_p=Y_\Lambda^m\mathcal M+p^{j_p}\mathcal M`$ has the
form $`Y_\Lambda^m u+p^{j_p}v`$ with $`u,v`$ integral. For a chain datum
with $`p`$ coprime to the twist level norm, use the expansion to the same
weak datum on both summands. The crude collision estimate
$`m\,\mathrm{col}_p(\varnothing)\le j_p`$ and $`|p^{j_p}|_p=p^{-j_p}`$
bound the second summand by gauge $`p^{\lambda_p-g_p}`$.
The ultrametric bound for the sum is $`p^{2\lambda_p-g_p}`$.
Thus the same $`S_p`$ has colength exponent at most $`\lambda_p d_S`$
and image valuation at least $`g_p-2\lambda_p`$. The full divisibility
theorem allows loss $`2\lambda_p`$ here and uses $`S_p`$ for all twists
under the stated coprimality and source conditions.

The local orbit and Frobenius construction, the Hecke identification and
elementary-divisor theorem, the marked lower-lift estimates and the weak-chain
expansion are inputs. The [source map](milestone-02-marking-sizes-map.md)
gives their hypotheses and the handoffs.
