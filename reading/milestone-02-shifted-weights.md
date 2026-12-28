# Milestone 02. The sizes of the shifted weights

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Fix the admissible datum $`D`$ of the construction chapter. It supplies
$`x,x_1,b,a=xb`$, the length $`m`$ of the chain, and the ranks $`k,r`$ with
$`r=k+m-1`$. Write $`h=r^8`$ and $`\Delta=2h`$. All the weights below
are positive magnitudes at infinite places of this same datum. The lift
character itself has weight $`-\kappa_j`$. [Source map](milestone-02-shifted-weights-map.md)

## Two base weights and one shift

At a chosen $`b`$-place the weight is $`b=a/x`$. At any other infinite
place it is $`a/x_1`$. This second quotient is exact: $`q_1x_1`$ divides
$`a`$. The scale comparisons $`x^{1000}\le x_1`$ and $`x_1^{1000}\le b`$
follow from the stronger logarithmic inequalities of the datum. Thus

```math
x^{999}\le a/x_1\le b/x^{999},\qquad a/x_1\le \kappa(\tau)\le b.
```

For the first lower bound, $`b/x_1\ge x_1^{999}\ge x^{999}`$
already suffices. The upper bound at an off-place comes from
$`x_1\ge x^{1000}`$.

The shift indexed by a natural number $`i`$ is $`\kappa(\tau)+(i+1)h`$.
A lift with index $`j`$ uses $`i=2j`$, so its weight is

```math
\kappa_j(\tau)=\kappa(\tau)+j\Delta+h.
```

In particular $`\kappa_0=\kappa+h`$ and
$`\kappa_m=\kappa+(2m+1)h`$. Subtracting $`h`$ leaves
$`\kappa+j\Delta\ge\kappa`$ for every $`j\ge0`$.

Put $`y=\log x`$. The admissible data give $`y\ge100`$,
$`m\le2\sqrt{x}`$, and $`x^{40}\le h\le e^{25}x^{40}`$.
For $`0\le i\le4m`$ the shift is bounded by

```math
(4m+1)h\le 9e^{25}x^{40+1/2}\le x^{42},
```

since $`25+\log 9<150\le3y/2`$. This covers $`0\le j\le 2m`$,
including the doubled-grid endpoint. Since $`x^{42}\le b`$,
$`\kappa_j\le\kappa+x^{42}\le2b`$ on this range. Also
$`x^{42}\le x^{999}/x\le\kappa/x`$ at either kind of place.
Dividing by $`\kappa>0`$ and using $`\log(1+u)\le u`$ for $`u\ge0`$
gives $`\log\kappa_j\le\log\kappa+1/x`$. These last two estimates
have the same endpoint $`2m`$.

## What the chain spends on each row

The step from $`X_j`$ to $`X_{j+1}`$ has $`0\le j<m`$. Its largest
lift index is $`j+1=m`$. At place $`\tau`$, let $`c_\tau(1)`$ count
the columns of height one. The row lemma bounds row zero by
$`c_\tau(1)+\kappa_{j+1}(\tau)`$, the other rows with index $`i<k`$
by $`\kappa_{j+1}(\tau)`$, and all rows with $`i\ge k`$ by $`m\Delta`$.
This uses the established diagram recurrence as the input to the
size calculation.

For this caller one needs a bound on the shift alone:

```math
m\Delta+h=(2m+1)h\le h^2.
```

Indeed $`2m+1\le5\sqrt{x}\le x^{40}\le h`$.
The row-zero estimate then uses
$`\kappa(\tau)\le b+a/x_1`$. The resulting main lengths and slacks are

| Row | Main length | Slack |
| --- | ---: | ---: |
| $`i=0`$ | $`c_\tau(1)`$ | $`b+a/x_1+h^2`$ |
| $`0<i<k`$ | $`\kappa(\tau)`$ | $`h^2`$ |
| $`i\ge k`$ | $`0`$ | $`h^2`$ |

Here $`h^2\le e^{50}x^{80}\le x^{81}\le b`$.
Each main length is at most $`a`$: $`c_\tau(1)`$ is $`a`$ or zero,
and $`\kappa(\tau)\le b`$. Each slack is at most $`a`$, since
$`b+a/x_1+h^2\le3b\le a`$. Thus every row has length at most $`2a`$.
For the final step $`j=m-1`$, row zero is bounded by
$`c_\tau(1)+\kappa(\tau)+(2m+1)h`$. At the next index the formula
would add another $`2h`$, and the row lemma's stage hypothesis would fail.

The archimedean kernel uses $`2a`$ with the growth scale $`a+1`$
to bound the sum of row lengths divided by $`a+1`$ by $`2fn_j`$,
where $`n_j`$ is the rank of the input and $`f`$ counts the infinite
places. For the chain sum, a slack of $`e`$ boxes adds at most
$`e[\log(2a+1)+\log(M/\Omega)]\le25e\log b`$ to the row's jet-size
bound. The two inequalities here are $`2a+1\le b^2`$ and
$`\log(M/\Omega)\le23\log b`$. The resulting estimate is used in
the untwisted chain kernel. [Liu, Lemma 20.2, pp. 137–138](https://hexagonmath.org/pdf/2611.01236v1#page=137)

## Where the other bounds enter

In the filling degree, each outer index $`l`$ satisfies $`k-1\le l<r`$.
Set $`s=l+2-k`$. There are $`m`$ such indices and $`1\le s\le m`$.
The later row parameter is $`h-\kappa_s`$. A mixed difference with
$`i<k-1`$ is at least $`\kappa`$: its short entry is at least
$`1-k/2`$, and $`s\Delta\ge k/2-1`$ since $`h\ge k+t+1`$.
The other positive differences may be dropped in the lower logarithmic
sum. All $`l`$ differences are at most $`\kappa_s`$ by the
row-parameter comparison. Hence the lower contribution at fixed
$`l,\tau`$ is at least $`(k-1)\log\kappa(\tau)`$ and the upper
contribution is at most $`r(\log\kappa(\tau)+1/x)`$. The Weyl degree
formula supplies the factorial normalization. [Source map](milestone-02-shifted-weights-map.md#consumers)

The low-column count uses the height-$`k`$ weight $`\kappa_1`$.
There $`\kappa_1-h\ge\kappa`$ supplies at least $`k\kappa`$
boxes, while $`\kappa_1\le\kappa+x^{42}`$ feeds the upper
count and box bounds. For a main pair with $`1\le j\le m`$, the
degree of its one-lift jet lies in $`[\kappa_j-t,\kappa_j]`$.
Since $`h\ge k+t+1`$, this interval lies in
$`[\kappa,\kappa+x^{42}]`$.

The finite level bound uses $`\kappa_i\le2b`$ on $`i\le2m`$ at
each selected conjugate place. The doubled grid also uses the endpoint
$`2m`$, where $`10\kappa_{2m}\le20b`$. The exchange comparison sometimes
uses $`m+1\le2m`$ for a parameter bound. Those indices have their own
domains and remain distinct from the row caller's range.

The construction chapter supplies the existence of the admissible datum.
The diagram recurrence, the Weyl degree formula, the jet estimates and
the finite determinant comparison enter here at the interfaces specified
in the map. These are author deductions and source checks.
