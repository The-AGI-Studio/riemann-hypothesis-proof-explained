# The truncated column count and determinant deduction

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This is row 12 of the
local derivative audit (earlier editorial record).
It bounds the determinant cost from the
[new-directions lemma](local-derivative-new-directions.md) by the
predicted divisibility of the diagram with its marked height-one columns erased.

## Counts and hypotheses

| Hypothesis | Where it enters |
| --- | --- |
| $`p`$ is prime. In the quadratic-field application $`K=\mathbb Q(\sqrt{-d})`$, with $`d`$ prime and $`d\equiv7\pmod8`$. | The local exponent set and weight are the ones below. [PrimeNotation.lean][prime-cases] |
| The place set $`\Phi`$ is finite, and for each admissible exponent $`e`$ there is a specified partner map $`\operatorname{pr}_e:\Phi\to\Phi`$. | The cost uses the ordered pair $`(\tau,\operatorname{pr}_e(\tau))`$. The identities below hold for any such maps. [Count.lean][definitions] |
| The diagram at $`\tau`$ has $`\kappa_\tau(h)`$ columns of height $`h`$, with nonnegative integer multiplicities. Count only $`0\le h<N`$. | The box count and every deduction use the same cutoff. Actual diagrams have $`\kappa_\tau(0)=0`$. The formula also permits height-zero entries in the formal count. [Count.lean][definitions] |
| $`M\subseteq\Phi`$ is the set of marked places. | Erase height-one multiplicities at these places when computing the corresponding unmarked count. All other multiplicities keep their values. [Count.lean][erasure] |

Write $`a_\tau`$ for the number of height-one columns **below** $`N`$,
$`a'_\tau`$ for the number of columns of other heights below $`N`$,
and $`\ell_\tau`$ for the number of boxes in those other columns. Thus

```math
a_\tau=\sum_{\substack{h<N\\h=1}}\kappa_\tau(h),\quad
 a'_\tau=\sum_{\substack{h<N\\h\ne1}}\kappa_\tau(h),\quad
 \ell_\tau=\sum_{\substack{h<N\\h\ne1}}h\kappa_\tau(h),\qquad
 B=\sum_\tau(a_\tau+\ell_\tau).
 \tag{1}
```

The last identity splits the count of boxes into the $`h=1`$ and
$`h\ne1`$ terms. For $`N=1`$, a height-one column has full height and
contributes zero to $`a_\tau`$ and $`B`$. [Count.lean][boxes]

Let $`\nu=v_p(\pi_p)`$, $`\rho_p=v_p(\varpi_p)`$ and
$`\gamma_p=1/(p-1)-\rho_p`$. The admissible exponents form
$`I_p^\circ`$, and $`I_p=I_p^\circ\cap\mathbb Z_{>0}`$.

| Case | $`I_p^\circ`$ | $`\nu`$ | $`\gamma_p`$ |
| --- | --- | --- | --- |
| Inert | $`1,3,5,\ldots`$ | $`1`$ | $`p/(p^2-1)`$ |
| Ramified, $`p=d`$ | $`0,1,2,\ldots`$ | $`1/2`$ | $`1/(2(p-1))`$ |
| Split | Empty | $`1`$ | $`0`$ |

At an inert prime the sum of $`p^{-e}`$ over $`I_p`$ is
$`p^{-1}/(1-p^{-2})`$. At a ramified prime it is
$`p^{-1}/(1-p^{-1})`$. The split sum is zero. Hence in all
three cases $`\nu\sum_{e\in I_p}p^{-e}=\gamma_p`$. The local
derivative application uses the two nonsplit cases.
[PrimeNotation.lean, normalized geometric sum][prime-weights]

## The full and truncated costs

Put $`t_\tau=a_\tau`$ at unmarked places and $`t_\tau=0`$ at marked
places. For each $`e\in I_p^\circ`$ and $`\tau_e=\operatorname{pr}_e(\tau)`$,
let $`q=p^e`$. The ordered cost from the new directions is

```math
\delta_e^M(\tau)=
 \min(t_\tau/q,\,t_{\tau_e}+a'_{\tau_e})
 +a'_\tau/q+\min(\ell_\tau/q,\,\ell_{\tau_e}).
 \tag{2}
```

Write $`S_e^M=\sum_\tau\delta_e^M(\tau)`$.
For the empty marked set use $`S_e=S_e^\varnothing`$.
Let $`x_+=\max(x,0)`$, and for $`e\in I_p`$ set

```math
U_e=\sum_\tau\left[
  (a_\tau/q-a_{\tau_e}-a'_{\tau_e})_+
  +(\ell_\tau/q-\ell_{\tau_e})_+
  -a'_\tau/q\right].
```

Liu's predicted divisibility is

```math
D_p(\kappa)=\nu\sum_{e\in I_p}U_e-
 \begin{cases}
 S_0/2,&p=d,\\
 0,&p\ne d.
 \end{cases}
 \tag{3}
```

The unweighted sum $`S_0`$ in (3) is formed only in the ramified
case, where $`e=0`$ is admissible. [Liu, Lemma 12.7, PDF pages 54–55][liu-count]
· [Count.lean, predicted divisibility][definitions]

The full cost and its finite version satisfy

```math
\nu\sum_{e\in I_p^\circ}S_e=\gamma_p B-D_p(\kappa).
 \tag{4}
```

For any nonnegative integer $`e_0`$, let $`\kappa^\circ`$ be the
diagram with the marked height-one columns erased and let $`B^\circ`$
be its below-$`N`$ box count. Then

```math
\nu\sum_{\substack{e\in I_p^\circ\\e\le e_0}}S_e^M
 \le \gamma_p B^\circ-D_p(\kappa^\circ).
 \tag{5}
```

The same inequality holds for a sum over any finite subset of
$`I_p^\circ`$.

## Proof

Every term in (2) is nonnegative and
$`\delta_e^M(\tau)\le(a_\tau+a'_\tau+\ell_\tau)p^{-e}`$. With
finitely many places, a convergent geometric series bounds the cost
series. In the unmarked case, for a positive admissible exponent use
$`u-\min(u,w)=(u-w)_+`$ twice, first for the height-one count and
then for the low box count. Subtracting (2) from
$`(a_\tau+\ell_\tau)p^{-e}`$ gives the summand of $`U_e`$, including
the negative term $`-a'_\tau/p^e`$. Summing over places yields
$`U_e=Bp^{-e}-S_e`$, which also proves absolute convergence of the
series of $`U_e`$. Multiplying by $`\nu`$ and summing over $`I_p`$
gives $`\gamma_p B-\nu\sum_{e\in I_p}S_e`$.
At $`p=d`$, (3) subtracts $`\nu S_0=S_0/2`$, so the deduction on
the right of that identity extends to all $`e\in I_p^\circ`$.
When $`p\ne d`$, zero is outside $`I_p^\circ`$ and the positive
sum already accounts for every term. This proves (4).
[Count.lean, convergence and full cost identity][full-cost]

For (5), the height-one count of $`\kappa^\circ`$ is $`t_\tau`$.
Its $`a'_\tau`$ and $`\ell_\tau`$ agree with those of $`\kappa`$.
Substituting these values in the unmarked formula gives exactly
$`S_e^M`$ at every exponent, even if a place is its own partner.
Apply (4) to $`\kappa^\circ`$. Keeping only the chosen exponents
can only decrease its cost because the terms $`S_e^M`$ are
nonnegative. For the degree cutoff from the jet argument, take
$`e_0=\lfloor\log_p B\rfloor`$ when $`B>0`$. If $`B=0`$, the set
$`p^e\le B`$ is empty. No logarithm is required in that case.
[Count.lean, erasure and finite cost][erasure] · [Truncation][truncated-cost]

## Worked calculations

For the rank-one check, take $`N=1`$ and one column of height one
at a single place, with no height-zero entries. Formula (1) gives
$`B=a_\tau=\ell_\tau=0`$. Counting that full-height column in
$`a_\tau`$ would give $`B=1`$ from the right-hand side of (1).

For a ramified count take $`p=d=7`$, $`N=3`$, two places $`A,B_*`$
exchanged by every partner map in this example, and the counts
$`(a,a',\ell)=(2,1,2)`$ at $`A`$ and $`(1,0,0)`$ at $`B_*`$.
The total box count is $`B=5`$. For $`e=0`$, the two costs are
$`\min(2,1)+1+0=2`$ and $`\min(1,3)=1`$, giving $`S_0=3`$.
For $`e\ge1`$ they sum to $`4/7^e`$. Thus $`U_e=1/7^e`$ and
$`D_p=1/12-3/2=-17/12`$. The full cost is
$`(3+4/6)/2=11/6=5/12-(-17/12)`$.
Keeping $`e=0,1`$ costs $`25/14`$, which is smaller by $`1/21`$.
Omitting the ramified subtraction in (3) would give $`D_p=1/12`$
and claim an upper bound of $`1/3`$ for this finite cost.

Now mark $`A`$. Its two height-one columns disappear from the
unmarked comparison, leaving $`B^\circ=3`$. Formula (2) gives
$`S_0^M=2`$ and $`S_e^M=2/7^e`$ for $`e\ge1`$. The finite cost
through $`e=1`$ is $`8/7`$ and the full cost is $`7/6`$, so the
omitted tail costs $`1/42`$. Both calculations use the same
below-full-height cutoff as the degree in row 11.

[definitions]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L394-L437
[erasure]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L444-L465
[boxes]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L467-L476
[full-cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L478-L539
[truncated-cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L541-L558
[prime-cases]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/FormalGroup/PrimeNotation.lean#L127-L174
[prime-weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/CM/FormalGroup/PrimeNotation.lean#L249-L256
[liu-count]: https://hexagonmath.org/pdf/2611.01236v1#page=54
