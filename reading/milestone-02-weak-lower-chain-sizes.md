# The two size bounds for a weak lower chain

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix one admissible datum $`D`$ from milestone 02. Keep its field $`E`$, its
$`f=[E:\mathbb Q]/2`$ infinite places, its chain of $`m=2(\varrho+1)`$ lifts of
ranks $`n_j`$, its principal level $`M=p_0p_1`$, and its split prime level
$`N=\pi_N\bar\pi_N`$. For a twist $`\vartheta`$, let $`Q`$ be its finite set
of tame places and $`q=\prod_{w\in Q}\mathrm Nw`$. The same $`D`$ serves all
the comparisons below. In particular $`N`$ is the gluing prime and $`N\nmid Mq`$.

A translation tuple $`u`$ contains a finite adelic matrix $`u_j`$ for each
lift. Admissible for $`q`$ means that $`\bar\pi_M u_j`$ is integral at
each place of $`E`$ away from $`q`$. Supported on $`Mq`$ means that the
entries vanish away from $`Mq`$. The two conditions serve different
purposes. The former controls the local entries and the latter makes
every original tuple vanish above $`N`$.

For a chain datum $`\Psi`$, the tuples with nonzero coefficient satisfy
both conditions. The coefficients are integral away from the rational
primes dividing $`q`$, with denominator parameter one. For every
automorphism $`\sigma`$ of $`\mathbb C`$, write
$`\|\Psi\|_{1,\sigma}=\sum_u|\sigma(\Psi(u))|`$. When $`Q=\varnothing`$
the input gives $`\|\Psi\|_{1,\sigma}\le M^{3fmn_m^2}`$. The input also
gives joint invariance of the glued tensor under the level actions with
identity at the final stage. This is the theorem about the normalized
seesaw datum supplied in milestone 04. It is the earliest imported
tensor and invariance premise for this chapter. The theorem produces the
datum for each twist after fixing its common scalar. The bound on the
coefficients takes the cut mass, the evaluated-pair denominators and the
common clearing factor from that construction. See the
[source map](milestone-02-weak-lower-chain-sizes-map.md) and the
[seesaw assembly](milestone-04-assembly.md).

| How the weak datum is obtained | Coefficient allowance if $`Q=\varnothing`$ | Where it is used |
| --- | --- | --- |
| Expand the glued tensor and collect equal translations into $`\Psi'`$ | $`M^{3fmn_m^2}N^{fmn_m}\le e^{x^{60}}`$ | The restricted chain for every source form, including the archimedean estimate for the trivial twist |
| Project the glued tensor onto the vacua above $`N`$ to recover the plain tensor of $`\Psi`$ | $`M^{3fmn_m^2}\le e^{x^{60}}`$ | The original coefficients in the chain of direct lifts at $`p=N`$ |

In each row the weak datum allows translations admissible for $`qN`$ and
keeps coefficients integral away from $`q`$. The size condition is
conditional on $`Q=\varnothing`$. A nonempty $`Q`$ still permits local
coefficient tests at primes coprime to $`q`$.

## Expand the gluing

Write $`V(u)=\bigotimes_{j=0}^{m-1}\operatorname{tr}(u_j)v_j`$, with
$`v_j`$ the fixed integral vacuum and $`\operatorname{tr}(u_j)`$ its
Heisenberg translation. Each pair of lifts has one residue modulo $`N`$
for each middle basis index and each of the $`f`$ places above $`\pi_N`$.
The vector of residues contributes a last column with entries $`-y/N`$
in lift $`2i`$ and its conjugate last row in lift $`2i+1`$. The choices
at the conjugate places are determined by these entries. Denote the
tuple of additions by $`c(y)`$.

At every place above $`N`$ the old tuple $`u`$ is zero. Away from $`N`$,
$`c(y)`$ is zero. The Heisenberg phase pairs conjugate coordinates,
and the partition into places above $`N`$ and away from $`N`$ is stable
under conjugation. All cross terms vanish. Thus expanding the gluing
gives the sum of $`V(u+c(y))`$ with coefficient one for each class $`y`$.
Their number is

```math
\prod_{i=0}^{m/2-1}N^{f n_{2i+1}}
       \le N^{fmn_m/2}\le N^{fmn_m}.
```

The rank comparison uses $`n_{2i+1}\le n_m`$. The weaker final
exponent is the one spent in the coefficient estimate.

At any place away from $`qN`$, $`c(y)`$ vanishes and $`\bar\pi_M u_j`$
is integral. This proves admissibility for $`qN`$. A nonzero residue
can introduce a pole above $`N`$, where $`\bar\pi_M`$ is a unit. Define

```math
\Psi'(z)=\sum_{u,y:\ u+c(y)=z}\Psi(u).
```

Every inner coefficient in the expanded tensor is one. Collecting
therefore preserves denominator one away from $`q`$, including at
$`N`$. When $`Q`$ is empty, applying $`\sigma`$ and then the triangle
inequality gives

```math
\|\Psi'\|_{1,\sigma}
       \le \#\{y\}\,\|\Psi\|_{1,\sigma}
       \le M^{3fmn_m^2}N^{fmn_m}.
```

Collisions can reduce the bound. For example, two contributions $`2`$
and $`-1`$ to the same $`z`$ give coefficient $`1`$ and absolute value
$`1`$ against the triangle allowance $`3`$.

The plain tensor $`\sum_z\Psi'(z)V(z)`$ equals the original glued
tensor, so it inherits its joint invariance. Regrouping the $`m/2`$
pairs into $`m`$ individual factors is a linear map. Apply it before
any linear test of the final Weyl coordinates, with identity at stage
$`m`$. This transports invariance of the sum. The same linearity
identifies the chain applied to any source form $`\phi`$ before the
common restriction from $`X_m`$ to $`Y_m`$. It gives
$`B_{\vartheta,\Psi}\phi=R_{\vartheta,\Psi'}\phi`$, where $`B`$ is the
glued composite and $`R`$ the restricted chain of single lifts.
See [Liu, Proposition 19.2(a,b), pp. 123–124](https://hexagonmath.org/pdf/2611.01236v1#page=123).

## Recover the original coefficients at the level prime

On both factors of each pair, project to the vacuum at the places above
$`N`$. These projections fix every original translate because its
entries are integral there. A gluing class survives exactly when its
pole column is integral there. At each $`\pi_N`$-place, reduction
modulo $`N`$ then forces its residue to be zero. The zero class has
coefficient one. Taking the tensor product of these projections
recovers the plain tensor $`\sum_u\Psi(u)V(u)`$ itself. The integral
level actions commute with the projections, so the plain tensor is
jointly invariant after the same regrouping. This step uses the
vacuum projection identity and its compatibility with the integral
Weil action.

Every original tuple admissible for $`q`$ is admissible for $`qN`$
because being away from $`qN`$ implies being away from $`q`$. The
coefficient predicate and $`\|\Psi\|_{1,\sigma}`$ are inherited
unchanged. There is no sum over gluing classes to charge.
For illustration, take one pair, $`f=n_m=1`$, $`M=2`$ and $`N=5`$
in the formulas. The original allowance is $`2^6=64`$. The expanded
allowance using the source's weaker exponent is $`64\cdot5^2=1600`$,
with five classes giving the sharper $`320`$. These are arithmetic
fixtures for the formulas. See
[Liu, Proposition 19.2(c), p. 124](https://hexagonmath.org/pdf/2611.01236v1#page=124).

## Where milestone 02 pays for both bounds

Put $`L=\log b`$. The scale inequalities give $`L\ge64`$,
$`L^{100}\le x`$, and $`b\ge x^{10^{12}}`$. Take $`x\ge100`$, which
these inequalities imply. The same datum gives
$`m\le2\sqrt x,\ r\le3x^5,\ 1\le f\le x^{12}`$,
$`\log M\le22L`$ and $`\log N\le30mL`$. For the last rank, use
$`k\le r,\ t=5r`$ and $`n_m=k+m(t+1)`$ to obtain

```math
n_m\le3x^5+2\sqrt x(15x^5+1)\le35x^{11/2}.
```

The chosen field gives $`f=\varphi(q_1)\le q_1\le x^{12}`$ in
milestone 02. The formal uniform magnitude estimate also suffices:
$`f\le e^{C_0}x^{11}L^{1/5}`$, with
$`C_0\le10^{-12}\log L`$ and $`L^{100}\le x`$.

Since $`L\le x`$, the contributions to the log of the expanded allowance
are bounded separately by

```math
\begin{aligned}
  3fmn_m^2\log M&\le 161700x^{49/2},\\
  fmn_m\log N&\le 4200x^{39/2}.
\end{aligned}
```

Their sum is at most $`165900x^{25}<x^{30}<x^{60}`$ for $`x\ge100`$.
Exponentiating pays for the expanded combination. The direct comparison
uses the upper line alone, also $`<x^{60}`$.
See [milestone 02](milestone-02-field-places-levels.md) and
[Liu, Proposition 8.9](https://hexagonmath.org/pdf/2611.01236v1#page=32).

## How the two consumers use the weak data

For the trivial twist, $`Q=\varnothing`$. The equality of the two
maps permits the archimedean estimate to start with $`R_{1,\Psi'}`$.
Joint invariance gives the sum over intermediate level classes and
translations. If $`R_0`$ is the imported norm bound for a single kernel
product on the source value, each term contributes at most
$`|\sigma\Psi'(z)|R_0`$. The sum over $`z`$ costs $`e^{x^{60}}`$ and the
level classes cost at most $`e^{mx^{30}}`$. Squaring costs $`2x^{60}`$
in the exponent from the coefficients. The restriction keeps its
separate branching factor. With $`H=r^8`$, $`a=xb`$, and
$`\mathcal E=faL^3`$, the formal remainder includes

```math
x^{70}+fmH\log N+2(mx^{30}+x^{60}+mx^{50})+32faL.
```

Here $`fmH\log N\le787320x^{54}\le x^{60}`$ and $`mx^{30},mx^{50}\le x^{60}`$, so the terms up to $`32faL`$ contribute at most
$`x^{70}+7x^{60}\le2x^{70}\le b`$. Since $`b\le\mathcal E/4`$ and
$`32faL\le\mathcal E/4`$, the displayed remainder is at most
$`\mathcal E/2`$. This leaves the row-size, class-count and restriction
estimates as stated inputs. The three off-$`N`$ divisibility cases use
the same expanded map equality with local coefficient integrality
at $`p\nmid q`$. Their local gauges use the ultrametric inequality.
See [Liu, Theorem 20.4, p. 139](https://hexagonmath.org/pdf/2611.01236v1#page=139).

At $`p=N`$, the direct-lift identity replaces the ramified source
$`\phi`$ by its $`\mathrm{Up}^{m/2}`$ image, integral in the initial
diagonal lattice, and supplies a common scalar $`c`$ with
$`|c|_N\le N^{mfb}`$. Apply the direct-data operators to the original
weak datum. Their commutation with the level action preserves the
joint invariance used to expand the kernel product. The gauge caller
uses $`N\nmid q`$, hence $`|\iota_N(\Psi(u))|_N\le1`$ for every
coefficient. This remains valid for nonempty $`Q`$. Its ultrametric
sum contributes no coefficient-count factor. Each of the $`m`$ direct
lifts raises gauge by at most $`N^{fb}`$, giving $`N^{mfb}`$ for the
chain. The common scalar supplies the second $`N^{mfb}`$, and the
diagonal lattice change cancels the division in the restriction, giving
$`N^{2mfb}`$ on $`Y_m`$. The direct logarithmic comparison establishes
the conditional size field of the weak datum. The level-prime gauge
uses its integrality and joint invariance fields.
See [Liu, Theorem 19.12(b), pp. 133–134](https://hexagonmath.org/pdf/2611.01236v1#page=133)
and the [level-prime chapter](level-prime-colength-and-gauge.md).
