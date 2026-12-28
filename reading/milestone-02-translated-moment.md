# Theorem B. The translated second-moment budget

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Let $`P`$ be the scaled Poincaré map of the admitted filling, with the
unitary action $`\rho`$ of the finite residue group $`\bar G`$. Write
$`P_s=P^*\rho(s)P`$. We trace the sizes needed to bound

```math
\sum_{s\in\bar G}\|P_s\|_{\mathrm{HS}}^2
 \le (1+9b^{-4})D_{\rm main}.
```

The calculation starts with the [filling sizes](milestone-02-filling-sizes.md).
The [source map](milestone-02-translated-moment-map.md) identifies the
real-place, orbit, and finite-group estimates used below. This is the
moment of the full Bessel function $`W`$. Its cut $`W^\flat`$, with the
same scalar normalization, is used in the estimates inside the proof.

## Data and units

Let $`n=\varrho+1`$, $`r=k+2n-1`$, and $`f`$ be the number of infinite
places of the CM field, so $`[E:\mathbf Q]=2f`$. The level is
$`M=p_0p_1`$, with $`b^{10}\le p_i\le b^{11}`$ at either level prime.
Use $`b\ge1000`$, $`M\le b^{23}`$, $`k\ge2000n`$,
$`k\ge1000(2n)^9`$, $`k\le f`$, $`f\ge1`$, and $`n\le b`$.
These are consequences of the chosen data. In particular $`kf\ge40`$.
Use $`kf`$ throughout this chapter for the exponent, since $`m`$ in
the filling-size chapter denotes $`2n`$.

Write $`d`$ for the number of Bessel coordinates, $`D`$ for the product
of positive local Bessel degrees, $`D_X`$ for the number of source
coordinates $`(c,i)`$, $`\bar R_0`$ for the residual Bessel subgroup,
and $`\nu>0`$ for the common unipotent covolume. The two moment scales are

```math
D_{\rm id}=\#\bar R_0\,D_X,\qquad
 D_{\rm main}=\frac{D_X^2}{D\,\mathrm{mass}_r},\qquad
 b^{11kf}D_{\rm id}\le D_{\rm main}\le (M/b^6)^{kf}D_{\rm id}.
```

The bounds on the ratio are the mass, degree and level calculation in
the filling trace. The lower bound pays for fixer restrictions. The
upper bound is used when estimating the defect near $`\bar R_0`$.

The scaling $`(\operatorname{vol}J\,\nu)^{-1/2}`$ of the original map
puts $`\operatorname{vol}J`$ out of the block formula. The matrix block
of $`P_s`$ is the entrywise conjugate of the raw amplitude block divided
by $`\nu`$, in the source coordinates of the unfolding. For any block
family $`A`$ and set of reductions $`\Omega`$ put

```math
{\cal E}(A,\Omega)=\nu^{-2}\sum_{c,c'}\sum_{s\in\Omega}
                      \|A(c,s,c')\|^2 .
```

The single-reduction value for the full amplitudes of all rational
terms is $`\beta(s)=\|P_s\|_{\rm HS}^2`$. A link groups rational
terms by the subspace of pairs $`([t],[\gamma^{-1}t])`$ with
$`t\perp X,\gamma X`$, where $`X`$ is the isotropic span and brackets
denote the class in $`X^\perp/X`$. The formal link moment squares each cut
amplitude sum over terms of that link with nonzero term discriminant,
then sums over links, both classes, and the reductions. It is raw.
A bound $`C\nu^2`$ for that sum thus supplies $`C`$ in normalized units.
See the [block and link definitions](milestone-02-translated-moment-map.md#normalization-and-inputs).

## 1. The cutoff cost is uniform in the rational terms and reductions

For a set $`U`$ of rational terms let $`A_{\rm full}(U)`$ and
$`A_{\rm cut}(U)`$ be the block families obtained with $`W`$ and
$`W^\flat`$. With $`(c,s)`$ fixed, integration gives the row bound

```math
\sum_{c'}\|A_{\rm full}(U)(c,s,c')-A_{\rm cut}(U)(c,s,c')\|
 \le \eta=\frac{\nu}{2}b^{-k^3f}.
```

Here is the cost in that integration. The cut differs at one or both
of the two archimedean arguments of the kernel. When the kernels differ,
the product of the scaled lengths is at least $`b`$. The spare decay
gives a kernel bound of $`2 b^{-2r^3f}`$ times the positive majorant.
The row count supplies $`2 b^{12n^3rf}`$, and unfolding and integrating
the majorant supplies $`\nu b^{400r^2f}d`$. With $`d\le b^{2kf}`$
and $`8\le b`$, the exponent comparison is

```math
1+f(12n^3r+400r^2+2k+k^3)\le 2r^3f .
```

Indeed $`12n^3+500\le k`$, $`r\ge k+1`$, and $`r\ge502`$.
After using $`1\le f`$ and $`12n^3\le k\le r`$, the terms other than
$`fk^3`$ divided by $`f`$ are bounded by $`401r^2+2r+1\le r^3`$.
Absolute convergence allows the norm of the sum and integral to be
bounded by the integrated majorant. This step uses the supplied local
decay majorant and the counting estimate for the class cutoffs.

For each row the sum of squared block differences is at most
$`\eta^2`$. The product defining $`\bar G`$ uses one $`\mathrm{GL}_r`$
factor for each split pair at each prime. Its other component is
prescribed by the inverse adjoint. Since
$`\#\mathrm{GL}_r(\mathbf F_p)\le p^{r^2}`$, we have
$`\#\bar G\le M^{r^2f}\le b^{23r^2f}`$.
The arithmetic $`23r^2f+40\le2k^3f`$ follows from $`r<2k`$,
$`k\ge2000`$ and $`f\ge1`$. Thus $`\#\bar G\,b^{40}\le (2b^{k^3f})^2`$. There are at most $`D_{\rm id}`$ row classes, because
$`d\ge1`$ and $`\#\bar R_0\ge1`$. Counting all reductions and dividing
the squares by $`\nu^2`$ proves

```math
{\cal E}(A_{\rm full}(U)-A_{\rm cut}(U),\Omega)
 \le b^{-40} D_{\rm id}.
 \tag{1}
```

This holds for every $`U,\Omega`$, without a condition on scalar cosets.
See the [cutoff sources](milestone-02-translated-moment-map.md#cutoff).

## 2. The non-scalar square expansion

For this expansion $`\Omega`$ must avoid the cosets $`\zeta\bar R_0`$
for all rational integral norm-one scalars $`\zeta\ne1`$. For such
reductions the amplitude sum off the rational Bessel subgroup equals
the sum over $`\Gamma^*`$. This set contains the terms with nonzero
discriminant and the zero-discriminant terms that have agreeing
characters and move the isotropic span. The other off-subgroup terms
have either disagreeing characters, whose stable orbit sum is zero,
or a level-zero norm-one pair, excluded on $`\Omega`$. The equality
holds for both full and cut functions.

The cut square can be bounded by the same-link, nonzero-discriminant
moment plus a cross-pair estimate. In the latter estimate, pairs of
near representatives over agreeing blocks with different links or a
zero discriminant cost $`b^{-kf}D_{\rm id}`$ after normalization.
Each pair determines its reduction, so the cross-pair sum charges it
once. In the source calculation the tail scale is
$`\tau=b^{kf/4}`$. The equal-link, zero-discriminant case uses the
lower cell moment $`D_{\rm id}/\tau^{16}`$. For distinct links of
corank $`i>0`$, the discriminant gain is $`(M/2)^{if}`$, with the
common-link defect at most $`i+1`$; the upper ratio for $`D_{\rm main}`$
enters the comparison with $`D_{\rm id}/\tau^{10}`$. Explicitly, set
$`y=\tau(2/M)^{kf}\le1`$, using $`\tau^4=b^{kf}`$ and $`2b\le M`$.
The distinct-link charge is at most
$`\tau^7y^iD_{\rm main}\le\tau^8(2/b^6)^{kf}D_{\rm id} \le \tau^{-12}D_{\rm id}`$.
The class summation
loses at most $`\tau`$, so $`\tau^{-9}\le \tau^{-4}=b^{-kf}`$.
The local pair and cell estimates supply these inputs.

If the raw link moment over $`\Omega`$ is at most $`C\nu^2`$, the
cut normalized budget is $`C+b^{-kf}D_{\rm id}`$. Take square roots
before applying the triangle inequality with (1). Since $`kf\ge40`$
and $`2b^{-20}\le b^{-15}`$, we obtain

```math
\sqrt{{\cal E}(A_{\rm full}(\text{off Bessel}),\Omega)}
 \le \sqrt C+2 b^{-20}\sqrt{D_{\rm id}}
 \le \sqrt C+b^{-15}\sqrt{D_{\rm id}} .
 \tag{2}
```

The two $`b^{-20}`$ terms pay for the cutoff and for cross-pairs,
respectively. The exponent $`15`$ is in the square root. The link
input $`C`$ has main-moment units, and the remainder has identity-moment
units. See the [square-expansion sources](milestone-02-translated-moment-map.md#square-expansion).

There are two different domains for extracting a gain from meeting
places. A reduction meets at a place when the frame span and its
image share a nonzero vector there. If all reductions in $`\Omega`$
have meeting norm at least $`z>0`$, the same-link estimate gives
$`C=(b^{2f}/z)^kD_{\rm main}`$. For the set $`\Omega_i`$ of reductions
agreeing with an element of $`\bar R_0`$ over one entire level prime
$`p_i`$, both sides of every split pair meet, and $`z=p_i^{2f}`$.
The first frame vector also excludes every nontrivial rational
norm-one scalar coset on this domain by the scalar reduction
injectivity at $`p_i`$. Since $`M/b\le p_i^2`$,

```math
C\le (b^3/M)^{kf}D_{\rm main}
   \le b^{-3kf}D_{\rm id}\le b^{-30}D_{\rm id}.
```

For example, if $`p_i^2=M/b`$ in the comparison, the factor is exactly
$`b^{3kf}/M^{kf}`$ before the upper moment ratio is applied.
Squaring (2) now costs at most $`4b^{-30}D_{\rm id}\le b^{-12}D_{\rm id}`$.
Here $`r_\psi(s)`$ is the Bessel subgroup contribution, so this is a
bound for the sum of $`\|P_s-r_\psi(s)\|_{\rm HS}^2`$ on $`\Omega_i`$.
It is also the input to the identity cap: on $`\bar R_0`$, this defect
has the same norm as $`P^*P-I`$ by Bessel translation covariance and
unitarity. Cancel $`\#\bar R_0`$ to get the squared defect
$`b^{-12}D_X`$. For a central idempotent in the factor over $`p_i`$
the relevant comparison domain is $`\Omega_{i+1}`$, with indices
modulo two. See the [near-Bessel sources](milestone-02-translated-moment-map.md#meet-and-identity).

## 3. The scalar cost and the fixer bounds

The function $`\beta`$ has positive type. For
$`u_s=\rho(s)PP^*\rho(s)^*`$ in the Hilbert–Schmidt space,
$`\langle u_s,u_t\rangle=\beta(s^{-1}t)`$, by the trace identity.
Cauchy–Schwarz gives $`\beta(s)\le\beta(1)`$. Since
$`\|I\|_{\rm HS}=\sqrt{D_X}`$, the identity defect gives
$`\beta(1)\le(1+b^{-6})^2D_X\le2D_X`$.

For the terminal fixer, choose a nonzero frame vector at one side of
each pair above $`p_0`$, permitting the conjugate side independently
at each pair. Set $`C_f=b^{-6kf}D_{\rm main}`$. Split this fixer by the
full scalar predicate. A scalar reduction admits one finite integral
adele $`\zeta`$ and one $`t\in\bar R_0`$ with $`s=\zeta t`$ at all
chosen places over both primes. This includes $`\bar R_0`$. The tuple
of scalar residues and $`t`$ determine $`s`$, giving at most
$`M^f\#\bar R_0`$ such reductions in all of $`\bar G`$. Their total full
moment is bounded by $`2M^fD_{\rm id}`$. The size comparison is

```math
8M^f D_{\rm id}\le b^{23f+1}D_{\rm id}\le b^{5kf}D_{\rm id}
 \le C_f .
```

The factors are $`8\le b`$, $`M\le b^{23}`$, $`23f+1\le5kf`$,
and the lower identity-to-main bound, in that order. This gives
$`C_f/4`$ for the scalar part. The formal split spends $`C_f/2`$
there, leaving the other half for the non-scalar estimate.

On the complement of the full scalar predicate inside the terminal
fixer, the Bessel subgroup contribution vanishes and (2) applies.
At least one side of each pair meets, so the guaranteed norm is
$`z=p_0^f`$. Now

```math
C\le b^{-8kf}D_{\rm main}=b^{-2kf}C_f\le C_f/8,\qquad
 b^{-30}D_{\rm id}\le C_f/8 .
```

For the second inequality use $`8M^fD_{\rm id}\le C_f`$ and $`M^f\ge1`$.
Consequently the square in (2) is at most
$`2(C_f/8+C_f/8)=C_f/2`$. If $`C_f=16`$ and both squared inputs are
$`2`$, then $`(\sqrt2+\sqrt2)^2=8`$. A raw link contribution of $`18`$
with $`\nu=3`$ produces one such input. The scalar and non-scalar
bounds together give at most $`C_f`$. See the
[terminal fixer sources](milestone-02-translated-moment-map.md#fixers).

For a fixer with $`a`$ chosen places let $`C_a=b^{-6ka}D_{\rm main}`$.
For its open reductions the raw link estimate is
$`(1+b^{-4})C_a\nu^2`$. These reductions escape the full scalar
predicate, so (2) again bounds the full moment. Since $`a\le f`$,
$`D_{\rm id}\le b^{5kf}D_{\rm id}\le C_a`$. Put $`x=b^{-4}`$.
Use $`\sqrt{1+x}\le1+x/2`$ and $`b^{-15}\le x/2`$ to bound the
square root by $`(1+x)\sqrt{C_a}`$, hence its square by
$`(1+x)^2 C_a\le(1+4x)C_a`$. The open estimate imports the real
band-limit, mass and finite sieve calculation. It has the extra
restriction that one chosen place above $`p_0`$ has all the tested
leading minors nonzero.

## 4. From one fixer to the translated consumer

Choose a fixer maximizing $`b^{6ka}\mu`$, where $`\mu`$ is its
$`\beta`$-mass and $`a`$ is the number of chosen places. The empty set
gives the whole group. At a maximizing terminal fixer the preceding
bound suffices. Otherwise pick a missing place. Adding any nonzero
frame vector on either side cuts the mass to at most
$`\mu/b^{6k}`$ by maximality.

At that place the determinant-zero estimate for a leading minor of size
$`l<n`$ gives mass at most $`3b^{-10}\mu`$. To see
the size loss, the estimate before dividing by $`p_0`$ is $`2\mu`$
plus at most
$`p_0^{l+r/2}\mu/b^{6k}`$. The factor in this intermediate
line is bounded by $`b^{6k}`$: after squaring, use
$`11(2l+r)\le12k`$, which follows from $`r=k+2n-1`$ and
$`k\ge2000n`$. Also $`p_0\ge b^{10}`$. Every non-open element has
at least one vanishing minor at the chosen missing place, so their
total mass is at most $`3nb^{-10}\mu\le x\mu`$.
Together with the open contribution this gives

```math
(1-x)\mu\le (1+4x)C_a,\qquad
 (1-x)(1+9x)-(1+4x)=x(4-9x)\ge0 .
```

Here $`0\le x\le1/10`$. Undoing the maximizing weight proves the
full translated bound stated at the start.

The actual application uses the scaled Poincaré map and uncarries
the residue index from places sorted by prime to the indexing of the
principal representation. It then multiplies the bound by the target
dimension, which is at most $`\#\bar G\,D\,\mathrm{mass}_r`$.
The factors $`D\,\mathrm{mass}_r`$ cancel, leaving
$`\#\bar G(1+9b^{-4})D_X^2`$. Because $`b^2\ge72`$, the moment
error fits $`\varepsilon_0=1/(8b^2)`$. The other hypothesis of the
one-translate lemma is the projected near-isometry: its distinct
loss $`5b^{-4}`$ also fits $`\varepsilon_0`$. The lemma gives a
translate for each tested subspace with preimage dimension at most
$`((1+\alpha)/2+3\varepsilon_0/2)D_X`$. The few-translates step in
Theorem B consumes this spreading bound. See the
[consumer sources](milestone-02-translated-moment-map.md#translated-consumer).

[Liu §§22 and 26–29](https://hexagonmath.org/pdf/2611.01236v1).
