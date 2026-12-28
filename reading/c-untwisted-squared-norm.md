# The height of the untwisted squared norm

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, 30 November 2026, Toronto. This proves the bound on the
first main-pair factor in the [joined height argument](c-regular-family-height.md)
from the named source inputs below. Levent Alpöge developed the underlying
argument with Claude. Independent review of this companion is open.

## The bound and its inputs

Fix admissible data $`D`$, a stage $`j`$, and a main critical pair $`p=(\nu,z)`$.
Let $`n=2z`$ be the lift rank, $`f`$ the number of infinite places $`\tau`$, and
$`\kappa_\tau`$ the reference jet orders. Write $`\phi_p`$ for the normalized
lift at the trivial tame twist and $`P_p=\|\phi_p\|^2`$ for its nonzero squared
norm, viewed as a constant family at all rational primes and all identifications
$`\iota:\mathbb C\simeq\overline{\mathbb Q}_\ell`$. Put

```math
J(d)=\log(d!)+d\log(M/\Omega),\qquad
 \mathcal B=\frac{fa(\log b)^3}{mk},\qquad a=xb,\quad k=r+1-m.
```

Here $`M`$ is the principal level and $`\Omega>0`$ the period constant.
The claim is $`\operatorname{HeightLe}(\mathcal B-\sum_\tau J(\kappa_\tau),P_p)`$.
It suffices to give a single nonzero $`H`$ with

```math
|HP_p|_\iota\le1\quad\text{for every }\iota,\qquad
 |\sigma H|\le\exp\!\left(\mathcal B-\sum_\tau J(\kappa_\tau)\right)
       \quad\text{for every automorphism }\sigma\text{ of }\mathbb C.
```

Indeed, take zero allowance at every finite prime and take the stated
exponent as the archimedean allowance. [Height definition][height] ·
[Jet size][jet] · [Formal squared-norm bound][target]

| Input | Use in the estimate |
| --- | --- |
| Same-rank empty-row pair over the trivial rank twist. | The main-pair hypotheses give $`z\ge2`$ and $`2z\le2r\le D.t=5r`$. The rank is even. The trivial weight-zero character with trivial tame part gives $`q=(\upsilon^{-z},z)`$, where $`\upsilon`$ is the splitting character. The rank twist of $`q`$ is $`1`$ and all its row lengths are zero. The comparison uses the same rank space for $`p`$ and $`q`$. [Construction][flat] · [Rank check][target] |
| Nonzero trivial-twist lifts and integral algebraic part. | Set $`Q_q=\Vert \phi_q\Vert ^2`$, $`G=D.\mathrm{chosenGroupOrder}`$, and $`N_q=G\,\mathrm{denomBound}(q)^2`$. Both squared norms are nonzero. The twist modulus norm is one, so the integral algebraic part is $`N_qQ_q`$. The untwisted integrality theorem bounds its norm by one for every finite identification. [Nonvanishing][nonzero] · [Normalization][algebraic-part] · [All finite places][integral] |
| One conjugate constant for fixed rank space and automorphism over $`K`$. | The comparison supplies $`C_{D,n,\sigma}`$ before the pair is chosen. The error is bounded below by $`-4f`$ for the main pair and above by $`4f`$ for the empty-row pair. The same $`C_{D,n,\sigma}`$ occurs in the two logarithms. [Conjugate comparison][comparison] |
| Jet range and $`M/\Omega\ge1`$. | The main-pair row length $`d_\tau=p.\mathrm{negWeight}(\tau)-z`$ is at least $`\kappa_\tau`$. The ratio condition gives $`J(d+1)-J(d)=\log(d+1)+\log(M/\Omega)\ge0`$, hence $`J(d_\tau)\ge J(\kappa_\tau)`$. The comparison pair has $`J(0)=0`$. [Main-pair row range][row-range] · [Monotonicity][monotonicity] |
| Integer cost and admissible budget. | Empty-row clearing gives $`\log N_q\le x^{33}`$. Admissibility gives $`x^{33}+8f\le\mathcal B`$. [Integer clearing cost][integer-cost] · [Budget application][budget] |
| The ground field $`K`$ is imaginary quadratic. | Every complex automorphism either fixes $`K`$ or restricts to conjugation on $`K`$. Composing on the output side with complex conjugation in the second case fixes $`K`$ and preserves the absolute value. [Automorphism reduction][aut] |

## The multiplier

Choose $`H=N_qQ_q/P_p`$. All three factors in its numerator and denominator
are nonzero. At every finite identification $`HP_p=N_qQ_q`$, so the
integrality theorem gives $`|HP_p|_\iota\le1`$. This uses the integer belonging
to $`q`$ with its own rank witness and trivial tame twist.

Fix an automorphism $`\sigma`$ fixing $`K`$. Write $`E_q,E_p`$ for the two errors.
The comparison gives

```math
\begin{aligned}
 \log|\sigma Q_q| &= C_{D,n,\sigma}+E_q, & E_q&\le4f,\\
 \log|\sigma P_p| &= C_{D,n,\sigma}+E_p+\sum_\tau J(d_\tau),
 & E_p&\ge-4f .
\end{aligned}
```

The common constant comes from the normalized vacuum factor, the common
conjugation factor and the size formula for the untwisted kernel. Conjugation
permutes the places, so their factorial terms sum to the same expression in
the original place labels. Since $`\sigma`$ fixes the rational integer $`N_q`$,

```math
\begin{aligned}
 \log|\sigma H|
 &=\log N_q+E_q-E_p-\sum_\tau J(d_\tau)\\
 &\le x^{33}+8f-\sum_\tau J(\kappa_\tau)
 \le\mathcal B-\sum_\tau J(\kappa_\tau).
\end{aligned}
```

In particular, the reference jet sum comes with a minus sign because the
main squared norm is the denominator of $`H`$. For an arbitrary $`\sigma`$,
use $`\sigma'=\sigma`$ if its restriction to $`K`$ is the identity and
$`\sigma'=\operatorname{conj}\circ\sigma`$ otherwise. Then
$`|\sigma H|=|\sigma' H|`$, so the same estimate holds at every $`\sigma`$.
This completes the height certificate. [Comparison calculation][comparison] ·
[Final certificate][target]

## Worked arithmetic

Take a rational model with one place, $`M/\Omega=2`$ and $`d=\kappa=2`$.
Then $`e^{J(2)}=2!\,2^2=8`$. Use $`P_p=12`$, $`Q_q=3/2`$, $`N_q=6`$
and zero errors. Both logarithmic expressions have the same constant
$`\log(3/2)`$. The multiplier is $`3/4`$, and $`HP_p=9`$ is an integer.
With a model budget $`\mathcal B=\log6+8`$, the permitted archimedean
modulus is $`(3/4)e^8`$ at every automorphism.

If the clearing integer is omitted then $`H=1/8`$ and $`HP_p=3/2`$, whose
$`2`$-adic norm is $`2`$. If a different rank carries constant
$`\log(3/2)+\log4096`$ and all other values stay fixed, then
$`Q_q^{\rm other}=4096(3/2)`$ gives multiplier $`3072`$. Its product with
$`P_p`$ is still an integer, but $`3072>(3/4)e^8`$. These are controls for the
certificate arithmetic. The admissible-data hypotheses enter through the
source results in the table.

[height]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Lattices/Heights.lean#L31-L48
[jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/AdmissibleData.lean#L254-L264
[flat]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L403-L441
[target]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L461-L521
[nonzero]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/TwistedRatio.lean#L147-L157
[algebraic-part]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/CharacterLiftNorm.lean#L94-L112
[integral]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartIntegrality.lean#L222-L259
[comparison]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L330-L383
[row-range]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L443-L459
[monotonicity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/Estimates.lean#L220-L237
[integer-cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L118-L150
[budget]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/OneLift/HeckeValues/AlgebraicPartSize.lean#L500-L512
[aut]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/IntegralVacuum.lean#L383-L394
