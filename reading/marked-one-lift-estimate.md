# A marked neighbour of one theta lift

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Research chapter for milestone 04. This derives the one-lift estimate in
Liu, Theorem 19.8(a), from the stated local inputs. The charged-jet estimate
and the entry-to-gauge implication enter at their own scopes. Independent
review of this chapter and human mathematical review remain open. The proof
underlying the manuscript is due to Levent Alpöge working with Claude. Vincent
Liu wrote the published exposition. [Liu, Theorem 19.8(a), pp. 129–130][liu19]

## Statement and hypotheses

Fix the admissible data of [milestone 02][data], a rational prime $`p`$, and
one coefficient embedding $`\iota_p:\mathbb C\to\mathbb C_p`$. Normalize
$`|p|_p=p^{-1}`$. Write $`E=K(\zeta_{q_1})`$, let $`\Phi`$ be the chosen CM
type of $`E`$, and write $`f=|\Phi|`$. For $`\tau\in\Phi`$ put
$`w_\tau=\mathrm{place}(\iota_p\circ\Phi_\tau)`$. Fix a marked set
$`\Lambda`$ in the following sense.

| Hypothesis | Where it is used |
| --- | --- |
| $`p<x_1`$ and $`p`$ is exceptional: $`\chi_K(p)=-1,\ p\not\equiv\pm1\bmod m`$, and the order $`o_0`$ of $`-p`$ modulo $`q_0`$ is odd and at most $`r_p=\min\{r\ge0:m\le p^r\}`$. Here $`m`$ is the number of lifts. | Inertness gives uniformizers and the odd ordered partners. The odd order is used in the determinant balance. The exact $`r_p`$ bounds each local double-coset index separately. [Exceptional-prime predicate][exceptional] |
| $`\Lambda\cap\bar\Lambda=\varnothing`$. Each $`\ell\in\Lambda`$ is induced by at least one $`a`$-place, a place of class $`1\bmod q_0`$. | Each split pair has one chosen side. The $`a`$-place condition locates the orbit needed to balance the determinant. A full mark is needed later for a chain estimate. [Marked set and scaling][marked] |
| $`n=n_j=k+j(t+1)<N=n_{j+1}`$, where $`N`$ here is the target rank. The diagram $`\kappa_\tau(h)=\mathrm{columnCount}(\tau,h)`$ has the rank fit of the lift. In particular, no column has $`n<h<N`$, and $`N>1`$. | The charged jet and the gauge comparison use the same diagram and the actual source and target determinant weights. The modulus called $`N`$ in milestone 02 is a separate prime. [Lift weight and kernel][kernel] |
| $`\vartheta`$ is a twist of the admissible data, and $`\phi`$ belongs to the level-one standard module of $`\operatorname{Hom}(X_j,X_{j+1})`$ above $`p`$. | The same module is used after the Weil moves. Its elements are finite combinations, with $`p`$-integral coefficients, of translates of the normalized vacuum by integral translations. The two kernel characters are the prescribed rank twists of $`\mathrm{chainChar}(\vartheta,j+1)`$. [Kernel][kernel] · [Standard data and weighted comparison][gauge] |
| For each $`\ell\in\Lambda`$ a component $`g_\ell`$ lies in the basic $`\mathrm{GL}_N(\mathcal O_\ell)`$-double coset of $`\operatorname{diag}(\varpi_\ell I_{i_\ell},I_{N-i_\ell})`$ for an $`i_\ell\le r_p`$. | This is the neighbour hypothesis. The consequence $`\lvert J_\ell\rvert=i_\ell\le r_p`$ will be used one column at a time. [Basic double coset][basic] · [Neighbour factorization][factor] |

Set $`S=\{\tau:w_\tau\in\Lambda\}`$ and
$`\bar S=\{\tau:\bar w_\tau\in\Lambda\}`$. For these diagrams put

```math
A_\ell=a\,|\{\tau\in\Phi_a:w_\tau=\ell\}|,\qquad
 c_j(\tau)=\sum_{\substack{0\le h<N\\ h\ne1}}\kappa_\tau(h),
```

where $`\Phi_a`$ is the set of $`a`$-places. Write $`\beta=\beta_p(j,S)`$
for the exact charged-jet divisibility exponent specified below. Define

```math
\ell(\Lambda,j)=r_p\sum_{\tau\in S}c_j(\tau)-\beta.
```

Use $`G=\mathrm{ofSplitPlaces}(g)`$ for the finite adelic target point
assembled from the $`g_\ell`$. Then

```math
\boxed{\quad
 \omega(1,G)\phi\ \in\
 \mathrm{liftKernel}(\vartheta,j).\mathrm{raises}
 \left(1,1,\ p^{\sum_{\ell\in\Lambda}A_\ell+\ell(\Lambda,j)}\right).
 \quad}                                                       \tag{1}
```

Here $`\mathrm{raises}(1,1,H)`$ means that at every finite source point $`s`$
and target point $`t`$, the translated kernel sends every source weight
vector $`\xi`$ of gauge $`\|\xi\|_{s,p}`$ to a vector of target gauge at most
$`H\|\xi\|_{s,p}`$. The gauge applies the weight matrix at the inverse
point before taking the maximum coefficient norm. At the level of one
lift, (1) has the data of the pinned declaration. Coprimality of the
twist modulus with $`p`$ enters the subsequent Hecke transfer and is
available when (1) is used there. [Gauge quantifiers][gauge] · [Exact
one-lift statement][main] · [Hecke transfer in Liu, Theorem 19.7][liu19]

## 1. Factor the actual neighbour and read the diagonal

Inertness in $`K`$ implies $`p\nmid q_1d`$ for this tower. The extension
$`E/\mathbb Q`$ is unramified at $`p`$, so $`p`$ has local valuation one
at every chosen $`\ell`$. Thus $`\varpi_\ell/p`$ is a unit. Replace
$`\varpi_\ell`$ by $`p`$ in the double-coset representative by absorbing
the diagonal of units into an integral factor. Permutation matrices in
$`\mathrm{GL}_N(\mathcal O_\ell)`$ allow the $`i_\ell`$ entries to occupy
any subset $`J_\ell`$ of that cardinality in the target index set. Such
a subset exists: $`i_\ell\le N`$ follows from the nonempty basic coset.
Equivalently, the basic-coset conditions on $`g_\ell`$ and
$`\varpi_\ell g_\ell^{-1}`$ force all its elementary valuations to be 0
or 1, and the determinant counts the ones. We therefore have

```math
g_\ell=u_\ell d_\ell v_\ell,\qquad
 d_\ell=\operatorname{diag}(p^{\mathbf1_{b\in J_\ell}})_b,\qquad
 u_\ell,v_\ell\in\mathrm{GL}_N(\mathcal O_\ell).
```

Both integral factors have integral inverses. On extending each family
by $`\mathrm{ofSplitPlaces}`$, we get $`G=U D_\Lambda V`$. At a conjugate
place the extension uses conjugate inverse transpose, so the conjugate component
of $`d_\ell`$ has reciprocal entries. Away from the selected pairs the
extension is the identity. In particular $`U,V`$ and their inverses are
integral above $`p`$, as required by the gauge lemma.
[Uniformizer and split pairs][uniformizer] · [Coset equality][basic-proof] ·
[Adelic extension and integral factors][split-extension] · [Factorization][factor]

A jet coefficient is read by $`\iota_p`$, while the diagonal acting on
the weight at $`\tau`$ is read by the adelic extension of
$`\iota_p\circ\Phi_\tau\circ\mathrm{conj}`$. This completion is
$`\bar w_\tau`$. Use $`J_\ell`$ on both sides of a selected pair, and call
a row index selected at $`\tau`$ if it belongs to that common set.
The table also defines the charge $`q(\tau,h,b)`$ on a box of height
$`h<N`$ containing target index $`b`$. The integer $`e(\tau,b)`$ is
defined for every row index, whether or not it occurs in a box.

| Place and index | $`e(\tau,b)`$ | Read entry $`p^{-e(\tau,b)}`$ | $`q(\tau,h,b)`$ | $`e+q`$ for a box |
| --- | ---: | ---: | ---: | ---: |
| $`\tau\in S`$, selected $`b`$ | $`1`$ | $`p^{-1}`$ | $`0`$ | $`1`$ |
| $`\tau\in S`$, unselected $`b`$, $`h=1`$ | $`0`$ | $`1`$ | $`1`$ | $`1`$ |
| $`\tau\in S`$, unselected $`b`$, $`h\ne1`$ | $`0`$ | $`1`$ | $`0`$ | $`0`$ |
| $`\tau\in\bar S`$, selected $`b`$ | $`-1`$ | $`p`$ | $`1`$ | $`0`$ |
| $`\tau\in\bar S`$, unselected $`b`$ | $`0`$ | $`1`$ | $`0`$ | $`0`$ |
| $`\tau\notin S\cup\bar S`$ | $`0`$ | $`1`$ | $`0`$ | $`0`$ |

This is precisely the formal $`\mathrm{neighborExponent}`$ and
$`\mathrm{neighborCharge}`$. The conjugated reading is why the norm of
the selected entry at a place in $`S`$ is $`p`$.
[Exponent and charge][charges] · [Conjugated reading][readback]

## 2. Stay at level one and use the kernel's scale

The kernel in (1) takes jets at the complex scale

```math
C=\overline{\pi_{M,\mathrm{bar}}}\,
      \mathrm{jetScale},\qquad
 \mathrm{jetScale}=
 \frac{\mathrm{periodFactor}\,\mathrm{areaScale}}{\mathrm{cmPeriod}} .
```

The multiplier is the conjugate of the integral element
$`\pi_{M,\mathrm{bar}}\in\mathcal O_K`$ of norm $`M`$ from the chosen
levels. Its image under $`\iota_p`$ has norm at most one by integrality
of the conjugate. The premise of the charged-jet theorem is a bound on
this multiplier of the entire base series. It imposes no unit-norm
condition on the complex period ratio. The scale is fixed across all
data and fillings. [Chosen generator][generator] · [Kernel][kernel] ·
[Period and scale][scale] · [Integral multiplier][integral-scale]

The row-18 comparison moves the source and target finite points by
rational points. At a source test point $`s`$ and target test point $`t`$,
the moved points $`s_0=\gamma_f s`$ and $`t_1=\epsilon_f tU D_\Lambda`$
are integral above $`p`$; the same $`\epsilon`$ also makes
$`D_\Lambda t_1D_\Lambda^{-1}`$ integral above $`p`$. The new datum
$`\omega(s_0,t_1V)\phi`$ lies in the same level-one module by integral
stability with both prescribed kernel characters. The target gauge
reads the point

```math
\epsilon_f t
 =D_\Lambda^{-1}\bigl(D_\Lambda t_1D_\Lambda^{-1}U^{-1}\bigr).
```

The right factor is integral with integral inverse. Hence the moved
gauge acts by the weight matrix of $`D_\Lambda`$ on the rows of the jet.
A uniform estimate on every entry for every standard datum of this
level covers all such moved data. [Row 18][row18] · [Gauge lemma][gauge]

## 3. Cover the ordered exemptions

For each partner exponent $`d'`$ in the inert-prime charged-jet theorem,
$`d'`$ is odd. The partner $`\tau'=\mathrm{place}(-p^{d'})\tau`$ induces
the conjugate of $`w_\tau`$. Thus a selected pair has opposite sides at
$`\tau,\tau'`$, with the same selected indices. The ordered exemption
uses a height-one box at $`\tau`$ and a height-$`h`$ box at $`\tau'`$.
It is active if $`\tau\in S`$, or if $`h=1`$ and $`\tau'\in S`$.
For any common target index $`b`$, the following cases exhaust the
requirement.

| Ordered case | If $`b`$ is selected | If $`b`$ is unselected |
| --- | --- | --- |
| $`\tau\in S,\ \tau'\in\bar S,\ h<N`$ | Charge 1 at $`(\tau',h,b)`$. | Charge 1 at $`(\tau,1,b)`$. |
| $`\tau\in\bar S,\ \tau'\in S,\ h=1`$ | Charge 1 at $`(\tau,1,b)`$. | Charge 1 at $`(\tau',1,b)`$. |

For a target filling $`T`$, let $`Q_T`$ be the sum of the charges on
its boxes of height below $`N`$. Set $`\kappa^\circ`$ to the diagram
obtained by erasing all height-one columns at $`S`$, and let
$`B,B^\circ`$ count boxes below $`N`$ before and after this erasure. The
unrounded real exponent is

```math
\beta_p(j,S)=
 D_p(\kappa^\circ)+\gamma_p(B-B^\circ)
 -fN^3\bigl(1+\log_p(\max(B,1))\bigr),\qquad
 \gamma_p=\frac{1}{p-1}-\frac{1}{p^2-1}.
 \tag{2}
```

For this inert $`p`$, $`D_p(\lambda)`$ can be read directly from a
diagram $`\lambda`$. Let $`u_\tau,v_\tau,L_\tau`$ count its height-one
columns, other columns and boxes in the other columns, respectively,
at heights below $`N`$. With $`x_+=\max(x,0)`$, it is

```math
\sum_{\substack{d'\ge1\\ d'\ \mathrm{odd}}}\ \sum_{\tau\in\Phi}
 \left[
   (u_\tau/p^{d'}-u_{\tau'}-v_{\tau'})_+
   +(L_\tau/p^{d'}-L_{\tau'})_+-v_\tau/p^{d'}
 \right].
```

The absolute value of each summand is bounded by
$`(u_\tau+L_\tau+v_\tau)p^{-d'}`$, so this definition converges. Since
$`p`$ is inert, the curve uniformizer has valuation one and there is no
ramified zero-exponent term. A height-zero column has no boxes; in the
actual diagram there are no height-zero columns. The logarithmic loss uses the original box count $`B`$.

The rank fit, the standard datum $`F`$, the normalized multiplier and
the two charge cases now give, for **every** level-one $`F`$ and every
pair of target and source fillings $`T,I`$,

```math
\left|\iota_p\bigl(J_C(F)_{T,I}\bigr)\right|_p
 \le p^{Q_T-\beta_p(j,S)} .                                      \tag{3}
```

Here $`J_C(F)`$ is the ordinary Schur jet at $`C`$, including ordinary
derivative factorials. The charged-jet theorem already passes from
minor derivatives to this entry. We use the same target filling in
(3) and in the diagonal action below.
[Odd partners and charge coverage][coverage] · [Charged-jet theorem][jet] ·
[Diagram exponent][beta] · [Predicted divisibility][predicted]

## 4. Pay for the row and take the gauge

The exponent of the target determinant at $`\tau`$ is
$`d_\tau=\lfloor n_j/2\rfloor-\mathrm{liftWeight}(j+1,\tau)`$.
The determinant norm contributes
$`p^{\sum_\tau d_\tau\sum_b e(\tau,b)}`$. For each $`\ell\in\Lambda`$,
the two induced-prime fibres contribute the difference

```math
|J_\ell|\left(\sum_{w_\tau=\ell}d_\tau
                   -\sum_{w_\tau=\bar\ell}d_\tau\right).
```

Multiplication by the place named by $`-p`$ bijects these fibres.
Every place on either fibre is in the $`(-p)`$-orbit of an $`a`$-place.
An orbit place of class $`-1\bmod q_0`$ would put $`-1`$ in the
odd-order subgroup generated by $`-p`$, contradicting $`1\ne-1\bmod q_0`$.
Thus there are no $`b`$-places on these fibres, both sides have base
weight $`a/x_1`$, and the rank and stage shift are identical. The
bijection preserves $`d_\tau`$. Every difference vanishes.
[Target determinant weight][weights] · [Marked fibre balance][balance] ·
[Determinant exponent calculation][cost]

Let $`E_T=\sum_{\text{boxes of }T,\ h<N}e(\tau,b)`$. The box factors of
the target representation give one $`p^{e(\tau,b)}`$ in norm for each
such box. With the cancelled determinant, the row weight in norm is
exactly $`p^{E_T}`$. Full-height factors are already represented by the
determinant weight and are excluded from the box products and charges.
There is no extra determinant factor for a height-$`n_j`$ column in this fixed-rank
diagonal action.

For the combined exponent $`E_T+Q_T`$, the last column of the diagonal and charge
table settles every case. At $`S`$, every height-one column contributes
one, and there are $`a`$ such columns exactly at the $`a`$-places.
In every other column below rank, the contribution is the number of
selected indices. The indices in a Weyl filling are distinct within
a column, so that number is at most $`|J_{w_\tau}|\le r_p`$. At
$`\bar S`$ each selected index contributes $`-1+1=0`$, regardless of
the height. All other entries contribute zero. It follows that

```math
E_T+Q_T\le
 a\,|\Phi_a\cap S|+r_p\sum_{\tau\in S} c_j(\tau)
 =\sum_{\ell\in\Lambda}A_\ell+r_p\sum_{\tau\in S}c_j(\tau).
 \tag{4}
```

The equality partitions the $`a`$-places in $`S`$ by their induced
prime. A repeated index in different columns contributes in each one.
[Column injectivity][column-injective] · [Column sizes][weights] ·
[Row cost][cost] · [Hecke scaling][marked]

Multiplying (3) by $`p^{E_T}`$ and using (4) gives the uniform weighted
entry bound $`p^{\sum_\ell A_\ell+\ell(\Lambda,j)}`$. The same scalar
bounds the maximum coefficient norm of the output divided by the
source gauge, by the ultrametric inequality applied to each row. There
is no multiplicity from matrix size. This proves (1).
[Weighted matrix argument][gauge] · [Formal substitution][main]

## Worked checks

For a finite matrix and filling calculation, take $`p=13`$, a model of
one pair of places $`+\in S,-\in\bar S`$, rank three, $`J=\{1\}`$,
$`r_p=1`$, and equal determinant exponents on the two sides. At $`+`$
use height-one entries $`1,2,2`$ and a height-two column $`(1,2)`$.
At $`-`$ use one height-one entry $`1`$ and a height-two column
$`(1,3)`$. These data test the row count. They are a local model of
the table, outside the global admissible family. At $`+`$ the exponent
and charge are $`2,2`$. At $`-`$ they are $`-2,2`$. The two determinant
exponents multiply opposite sums, giving zero. Therefore the
normalized bound, after multiplying the entry norm by $`p^\beta`$,
is $`13^4=28{,}561`$ for this row. It equals the normalized allowance
$`13^{3+1}`$. The diagonal alone has norm one on this row.

Drop the charge while keeping the erasure and the same diagonal.
For $`b=2`$ and the ordered pair $`(+,1),(-,2)`$, the hypothesis
requires a charge at one of these places. Both are zero in the
altered calculation. For a selected index $`b=1`$, the same omission
loses the charge at the conjugate place. The altered entry formula
would give a normalized bound of $`1`$. An entry with normalized
norm $`13^4`$ meets the genuine scalar inequality and violates that
altered bound. This scalar comparison tests the implication; it
makes no claim of a theta jet attaining the bound in this model.

For the unweighted control, take the empty mark and the identity
family. All box charges and diagonal exponents are zero, the diagrams
are unaltered, and the kernel datum is $`\phi`$. Equation (1) reduces
to $`\mathrm{raises}(1,1,p^{-\beta_p(j,\varnothing)})`$, the unweighted
bound. Taking identity matrices while retaining a nonempty mark
still leaves the erased columns and can require charges on all the
unselected height-one entries in $`S`$. [Unweighted lemma][unweighted]

## Source and downstream checks

| Piece consumed here | Exact source interface | Scope at the chain handoff |
| --- | --- | --- |
| Field, places, levels and ranks from 02 | $`q_0,q_1,E,\Phi,\Phi_a,\ p<x_1,\ m,a,k,t,f,\ n_j`$, and the integral generator of norm $`M`$ (02, lines 17–43). [Milestone 02][data] · [Marked primes][marked] | The one-lift calculation uses exact labels and ranks. Its short-column allowance is the literal count in (4). |
| Diagonal and integral factors | Local membership $`\forall\ell\in\Lambda\ \exists i_\ell\le r_p`$, both factors integral above $`p`$, and the conjugated reading $`p^{-e}`$. [Factorization and embedding][factor] | A product of neighbours at distinct marked primes meets this interface when each component meets its own coset condition. |
| Charged Schur jet at level one | Fixed $`\overline{\pi_{M,\mathrm{bar}}}`$ multiplier, all moved level-one $`F`$, all $`T,I`$, and the real exponent (2). [Charged-jet theorem][jet] · [Marked invocation][main] | Every such jet contributes (3), with the weight applied to the same $`T`$. |
| Raised gauge | Exact exponent $`\sum_\ell A_\ell+r_p\sum_{\tau\in S}c_j(\tau)-\beta_p(j,S)`$ with no rounding. [Pinned result][main] · [Liu, Theorem 19.8(a)][liu19] | The separate transfer can use this bound on each neighbour summand and must account for each Hecke scalar and twist hypothesis there. |

The chapter fits Theorem 19.8(a). Parts (b) and (c) need their own
proofs. The later allowance $`|\Lambda|\nu_p`$, the full-mark
collision estimate, the gain normalization and a common lower-chain
datum are further inputs or deductions.

Milestone 04 remains Missing. In dependency order, it still needs the
following work. Page ranges are planning estimates for the remaining
proof or adoption, drawn from the [obligation page][obligations].
They overlap and should not be added as separate lengths.

| Order | Remaining work | Length |
| --- | --- | --- |
| 1 | Review the joined local derivative assembly and this marked chapter at their exact texts. Integrate the local inputs with the correct basis, scale and scopes. | The existing 6–10 page local adoption slot includes written material. |
| 2 | Write the common finite lower-chain notation and measures, definite trace and stabilizer-order arguments. Trace the actual field and level inputs. | 6–9 pages. |
| 3 | Adopt the passed gluing, covariance, pair, chain and level-prime calculations at the exact measures and characters. | Gluing has 3–5 written pages. Covariance and chain have a 7–11 page slot with written material. |
| 4 | Finish the divisor lemma and the finite marked Hecke transfer through Theorem 19.8(b)–(c). Join it to the unmarked, exceptional, ramified and level-prime bounds and adopt the finite Poincaré transfer for every eligible twist. | 10–16 pages for the finite-estimate slot, including work now written. |
| 5 | Supply the standalone conjugate-jet, single-kernel and branching estimates at the trivial twist, with the empty-twist coefficient budget and the short-source threshold. Adopt the complex Poincaré transfer and review the assembled milestone. | 9–15 pages. The ledger's overall estimate is about 30–45 pages of remaining proof and integration, with a separate 6–10 pages for sharpness in C. |

[liu19]: https://hexagonmath.org/pdf/2611.01236v1#page=129
[data]: milestone-02-field-places-levels.md
[row18]: local-derivative-weighted-one-lift-gauge.md
[obligations]: route.md
[exceptional]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L98-L119
[marked]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L48-L99
[balance]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L323-L426
[uniformizer]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L428-L446
[kernel]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Columns.lean#L822-L863
[weights]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Objects/Weights.lean#L48-L71
[basic]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/Defs.lean#L167-L179
[basic-proof]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Weil/Unramified/HeckeGL.lean#L216-L264
[split-extension]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Adelic/Unitary/ComponentsAndBlockSums.lean#L278-L330
[factor]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L175-L235
[charges]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L76-L106
[readback]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L207-L235
[generator]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Field/ChosenPlaces.lean#L72-L89
[scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L120-L126
[integral-scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L269-L270
[gauge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L176-L243
[coverage]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L137-L173
[jet]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L239-L271
[beta]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L41-L61
[predicted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L401-L434
[column-injective]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/SchurMatrix.lean#L689-L698
[cost]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L237-L290
[main]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L292-L359
[unweighted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L62-L74
