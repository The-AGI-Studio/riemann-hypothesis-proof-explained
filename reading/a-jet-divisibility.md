# One-step jet divisibility at a non-split prime

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Author draft, revision 6, 1 December 2026, Toronto. The independent AI review returned revision 5 for the mixed terms in the substituted coupling. Revision 6 supplies the congruence and awaits exact-text review.

This note writes out the local derivative estimate used at one lift. It begins with the normal form of a standard theta datum, counts the divisibility supplied by partner couplings, pays for marked height-one columns with explicit charges, passes from products of minors to entries of the Schur matrix, and finally turns the entrywise bound into a bound on the $`p`$-adic gauge of the theta kernel. The marked application specifies the conditions on the prime and its induced places, the integral factors on either side of the diagonal, and the uniform estimate over all standard data. These are needed in addition to the level-one condition on the kernel datum itself.

This exposition was written with AI assistance for The Million Dollar AI Studio Ltd. It covers one estimate in Levent Alpöge’s argument developed with Claude. No human mathematician has reviewed it.

## Statement

Fix an admissible parameter system as in Liu’s Definition 8.1. In particular, $`18480\mid q_0`$, $`d`$ is prime, and $`d\equiv q_0/2-1\pmod{q_0}`$. Let $`p`$ be a rational prime that does not split in $`K=\mathbb Q(\sqrt{-d})`$, choose the coefficient embedding $`\iota_p:\mathbb C\hookrightarrow\mathbb C_p`$ used throughout, and use the system’s standard definite spaces at a fixed level of its field tower, with finite row and column index sets $`n'`$ and $`n`$. [Admissible parameters](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L62-L87) · [Liu, Definition 8.1](https://hexagonmath.org/pdf/2611.01236v1#page=28)

Within this chapter $`N=|n'|`$ is the upper rank. The level prime of the admissible data plays no part in this rank notation. Assume $`|n|\le N`$ and that no column has height strictly between $`|n|`$ and $`N`$. Let $`\kappa_\tau(h)`$ count the columns of height $`h`$ at an infinite place $`\tau`$, and let

```math
B=\sum_\tau\sum_{h<N}h\,\kappa_\tau(h)
```

be the number of boxes below height $`N`$. Choose a set $`S`$ of infinite places at which to erase height-one columns and remove the height-one columns there, obtaining $`\kappa^\circ`$. Write $`B^\circ`$ for its box count. Let $`i'`$ and $`i`$ be standard fillings of $`\kappa`$ in ranks $`N`$ and $`n`$.

For each partner exponent $`e\in I_p^\circ`$, the partner $`\tau'=(-p^e)\tau`$ is read in $`(\mathbb Z/q_1)^\times`$ at the tower level in use. The non-split hypothesis implies $`p\nmid q_1`$, since every prime dividing $`q_1`$ splits in $`K`$ for these parameters. Thus $`-p^e`$ is a unit even for the $`e=0`$ partner, which is multiplication by $`-1`$. [Partner rule and non-split support][jet-partner] · [Normal form at primes off the conductor][jet-normal] Assign a nonnegative integer exponent $`w(\tau,h,b)`$ to each place, height and row $`b\in n'`$. For every row $`b`$, a pair consisting of height one at $`\tau`$ and height $`h`$ at $`\tau'`$ is exempt if $`\tau\in S`$ or if $`h=1`$ and $`\tau'\in S`$. Require at least one of $`w(\tau,1,b)`$ and $`w(\tau',h,b)`$ to be positive for every exempt pair. The filling $`i'`$ chooses a row for each box. Define $`|w|_{i'}`$ by summing the row's charge exponent over the boxes below height $`N`$, with multiplicity.

Let $`F`$ be the theta Taylor series of a level-one standard datum at $`c_s\,\operatorname{jetScale}(s)`$, mapped coefficientwise by $`\iota_p`$, with $`|\iota_p(c_s)|_p\le1`$. Here $`s`$ is the field-tower level. The standard scale is $`\operatorname{periodFactor}(s)\operatorname{areaScale}/\operatorname{cmPeriod}`$, with the fixed CM area and period of the parameter system. [Standard scale][jet-scale] Level-one standard data are $`p`$-integral linear combinations of translates of the integral vacuum by points integral above $`p`$. Then

```math
\begin{aligned}
 v_p\!\left(\operatorname{SchJet}_{\kappa}(F)_{i',i}\right)+|w|_{i'}
 \ge {}&
 D_p(\kappa^\circ)+\gamma_p(B-B^\circ)\\
 &-fN^3\bigl(1+\log_p\max(B,1)\bigr).
\end{aligned}
\tag{1}
```

Here $`f`$ is the number of infinite places. Let $`I_p`$ be the positive odd integers at an inert prime and all positive integers at the ramified prime $`p=d`$. Put $`I_p^\circ=I_p`$ in the inert case and $`I_p^\circ=I_p\cup\{0\}`$ at $`d`$. Let $`\pi_p`$ be the image of $`p`$ when $`p`$ is inert, or of $`\sqrt{-d}`$ at $`d`$, so $`v_p(\pi_p)`$ is respectively $`1`$ or $`1/2`$, with $`v_p(p)=1`$.

For any diagram $`\lambda`$ let $`u_\tau`$ count height-one columns below $`N`$, $`v_\tau`$ count the other columns below $`N`$, and $`l_\tau`$ count the boxes in those other columns. In particular a height-zero column can contribute to $`v_\tau`$ and contributes no boxes. With $`\tau_e=(-p^e)\tau`$ and $`z_+=\max(z,0)`$, put

```math
D_p(\lambda)=v_p(\pi_p)\sum_{e\in I_p}\sum_\tau
 \left[(u_\tau/p^e-u_{\tau_e}-v_{\tau_e})_+
       +(l_\tau/p^e-l_{\tau_e})_+-v_\tau/p^e\right]-C_p ,
```

where $`C_p=0`$ at inert $`p`$, and

```math
C_d=\frac12\sum_\tau\left[
 \min(u_\tau,u_{\tau_0}+v_{\tau_0})+v_\tau+\min(l_\tau,l_{\tau_0})\right].
```

Each positive-exponent summand is bounded in absolute value by $`(u_\tau+l_\tau+v_\tau)/p^e`$, so the sum converges absolutely. The ramified correction is separate from the positive-exponent factor below. [Predicted divisibility][jet-predicted]

The factor for erasing boxes is

```math
\gamma_p=v_p(\pi_p)\sum_{e\in I_p}\frac1{p^e}.
```

In norm notation, (1) is

```math
\left|\operatorname{SchJet}_{\kappa}(F)_{i',i}\right|_p
 \le p^{\,|w|_{i'}-\Delta},
\quad
\Delta=D_p(\kappa^\circ)+\gamma_p(B-B^\circ)
-fN^3(1+\log_p\max(B,1)).
\tag{2}
```

This is Liu’s Theorem 13.21(b). The formal result is `norm_schurJet_jetSeries_le_of_charges`. [Liu, Theorem 13.21](https://hexagonmath.org/pdf/2611.01236v1#page=66) · [Formal statement and application to standard data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L241-L270)

| Hypothesis | Formal source | Where it enters here | What fails without it |
| --- | --- | --- | --- |
| Admissible quadratic and cyclotomic tower parameters, finite row and column sets, prime $`p`$, and the chosen $`p`$-adic embedding | [Parameters and ambient setup](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L45-L55) · [Admissible prime](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/FieldsAndPlaces.lean#L62-L87) | Statement, first paragraph | The prescribed local field, partner operation and valuation need these data. |
| Non-split $`p`$, meaning $`\chi_K(p)\ne1`$ | [`hp_nonsplit`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L246-L249) | Statement, first paragraph | The inert or ramified normal form and its valuation constants do not give this estimate at a split prime. |
| The diagram fits the two ranks at every infinite place | [`hκ`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L246-L253) · [`FitsRanks`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Basic.lean#L234-L238) | Statement, second paragraph | The lower-rank minor and Schur comparison needs this range. |
| Level-one datum in the standard hom space and a $`p`$-integral scale multiplier | [`hf`, `hc` and `stdSpace`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L246-L257) | Statement, paragraph before (1) | An unrestricted scalar on the datum can already make the constant term have arbitrarily negative valuation. The scale also enters the integral normal form. |
| Finite erased set, natural-number charges for each place, height and row, and coverage of every exempt pair for every partner exponent | [`erasedPlaces`, `chargeExp`, `h_charge`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L250-L253) | Statement, second and third paragraphs | The charged coupling can remain a unit, as in §6. |
| Standard row and column fillings of the same diagram | [`i'`, `i`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L253-L257) | Statement, second paragraph and §4 | These select the minors and identify which charge accompanies the Schur entry. |
| Marked set: conjugate disjointness, exceptional prime, induction by an $`a`$-place, and $`p<x_1`$ non-split | [`IsMarked`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L55-L65) · [Exceptional prime](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L109-L119) | §5, second paragraph | The split-place embedding, the neighbor charge and balance calculation, and the non-split jet estimate require these inputs. |
| Actual lift kernel at twist $`\vartheta`$, standard level-one datum $`\phi`$, and one permitted double coset per marked prime | [`ϑ`, `hφ`, `hg`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L304-L309) | §5, first two paragraphs | A unit input alone gives no uniform bound on an arbitrary kernel datum. The positions budget comes from the double cosets. |
| Valid lift weight and weighted characters, two integral factors, prescribed diagonals, and one bound for every level-one datum and every entry at the lift scale | [`ha`, `hb`, `hκ`, `hΨ`, `hx`, `hy`, `hu`, `h_bound`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L186-L203) · [Discharge in the lift](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L314-L349) | §5, factorization through (8) | The entrywise estimate alone neither controls the adelic translates nor cancels the determinant weight. |

| Size or structure | Source and use |
| --- | --- |
| Tower conductor $`q_1=q_0D_s`$, $`f=\varphi(q_1)`$, and labels $`\tau\in(\mathbb Z/q_1)^\times`$ | [Milestone 02, ranks and places, lines 128–164](milestone-02-field-places-levels.md#ranks-the-tower-and-its-infinite-places) supplies the labels, prime support of $`q_1`$, and $`f`$. Together with the non-split implication $`p\nmid q_1`$ used in the [standard-data normal form][jet-normal], this defines every partner in the charge and count. |
| $`q_p=p^2`$ at an inert prime and $`q_p=p`$ at $`d`$; $`\vert \varpi\vert _p=p^{-\rho_p}`$ with $`\rho_p=v_p(\pi_p)/(q_p-1)`$ | [Local theta parameters][jet-partner] and [normal form][jet-normal]. This gives $`v_p((\varpi^{p+1}/p)\pi_p)=1/(p-1)`$. |
| Degree $`B=\sum_\tau\sum_{h<N}h\kappa_\tau(h)`$, at most $`fN\sum_{h<N}h\le fN^3`$ new variables and cutoff $`e\le\lfloor\log_p B\rfloor`$ for $`B>0`$ | The new variables have $`f`$ choices of place, $`N`$ choices of row and $`h`$ directions at each height $`h<N`$. The coupling has degree $`p^e+1`$, so a higher exponent cannot contribute. These bounds give the error in (3), independently of any polynomial rank bound in $`x`$. [Count and determinant transfer][jet-count] |
| Actual ranks $`n_j,n_{j+1}`$, $`a=xb`$, long-row places $`\Phi_a`$, and cutoff $`p<x_1`$ | [Milestone 02, statement and ranks, lines 17–40, 128–164](milestone-02-field-places-levels.md) supplies $`n_j,n_{j+1}`$, $`\Phi_a`$ and the scales. The formal [marked set and induced places][jet-mark] and [exceptional restriction][jet-exception] supply the allowed $`p,\Lambda`$, with at most $`r_p=\lceil\log_p m\rceil`$ diagonal positions at each marked prime. The marked budget is $`A_\ell=a\,\#\{\tau\in\Phi_a:\operatorname{ind}_p(\tau)=\ell\}`$. |
| Actual scale multiplier $`a_M=\overline{\jmath(\alpha)}`$, with $`\alpha=D.\mathrm{piMBar}`$ | [Milestone 02, principal primes, lines 41–44 and 408–415](milestone-02-field-places-levels.md#the-principal-primes-and-the-last-level) supplies the integral element and its norm $`M`$. Its complex conjugate remains algebraically integral at every $`\iota_p`$. The [marked application][jet-marked-application] fixes this complex argument of the jet, and [integrality][jet-integral-scale] bounds its $`p`$-adic norm by one. |

## 1. What the normal form supplies

The theta series has a normal form after the variables are scaled by an element $`\varpi`$ with

```math
|\varpi|_p=p^{-\rho_p},\qquad
 \rho_p=\frac{v_p(\pi_p)}{q_p-1},
```

where $`q_p`$ is the norm of the prime above $`p`$. Its nonlinear part is generated by the partner couplings

```math
\Gamma_e=\sum_{\tau,b,a}
 z_{\tau,b,a}^{\,p^e}z_{(-p^e)\tau,b,a},
 \qquad e\in I_p^\circ,
```

with integral coefficients. A derivative along a homogeneous product of minors can lose divisibility through these couplings. The purpose of the count is to measure that loss exactly enough.

For an integral matrix $`y_\tau`$, define $`P_y`$ as follows. Each column of height $`h<N`$ contributes the minor of $`z_\tau y_\tau`$ using the $`h`$ rows chosen by $`i'`$ and the first $`h`$ columns of the product. Their product has degree $`B`$. The precise normal form is

```math
F(\varpi z)=W(z)\exp\!\left(\frac{\varpi^{p+1}}p\sum_{e\in I_p^\circ}\sum_{j\ge0}
     \lambda_{e,j}\Gamma_e(z)^{p^j}\right),
```

where $`W`$ and the $`\lambda_{e,j}`$ are integral at $`p`$. At a given degree the coupling sum has finitely many terms. [Coupling and normal form](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/NormalForm.lean#L35-L55) · [Normal form of standard data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L185-L226) · [Minor product and charge definitions](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L312-L330)

## 2. Why the charges cover the removed pairs

Write the original matrix variables $`z_{\tau,b,a}`$, indexed by place, row and column. Given the integral direction matrix $`y_\tau`$, choose $`h\times h`$ integral matrices $`g_{\tau,h}`$ by the direction-selection lemma and set

```math
\beta_{\tau,h,k,a}=\sum_{\ell=1}^h(g_{\tau,h})_{k\ell}(y_\tau)_{a\ell},
 \qquad
 z_{\tau,b,a}(u)=\sum_{h<N}\sum_{k=1}^h
    p^{w(\tau,h,b)}\beta_{\tau,h,k,a}\,u_{\tau,h,k,b}.
```

Let $`G(u)=F(\varpi z(u))`$. To check the coefficients of a contributing $`\Gamma_e(z(u))`$, work in the valuation ring $`R`$ of $`\mathbb C_p`$ and reduce the integral substitution modulo $`(\pi_p)`$. The element $`\pi_p`$ divides $`p`$: it equals $`p`$ in the inert case and satisfies $`\pi_p^2=-p`$ in the ramified case. The quotient $`R/(\pi_p)`$ has characteristic $`p`$. It can have nilpotents in the ramified or inert calculation, and Frobenius works in any commutative ring of characteristic $`p`$. The intermediate binomial coefficients in the $`p`$-th power are multiples of $`p`$. Applying the resulting identity $`e`$ times gives

```math
\left(\sum_i c_i u_i\right)^{p^e}
 \equiv \sum_i c_i^{p^e}u_i^{p^e}\pmod{\pi_p}.
```

For $`e=0`$ the identity is the ordinary first power. Multiply this congruence by the partner’s linear form and sum over $`a,\tau,b`$. A paired contribution occurs only for the same row $`b`$ and the prescribed partner $`\tau_e`$. The coefficient contributed by that pure pair in the reduced polynomial is the image of

```math
p^{p^e w(\tau,h,b)+w(\tau_e,h',b)}
 \sum_a\beta_{\tau,h,k,a}^{p^e}\beta_{\tau_e,h',k',a}.
```

Direction selection makes the sum divisible by $`\pi_p`$ for a nonexempt pair. In an exempt pair $`h=1`$, and a positive row charge on either side makes the prefactor divisible by $`p`$, hence by $`\pi_p`$. At $`e=0`$ the same tests apply to the first-power pairings, including contributions to a monomial from more than one ordered pair. Thus every paired contribution vanishes in the quotient, as do the mixed terms discarded by Frobenius. Every original coefficient of $`\Gamma_e(z(u))`$ is therefore divisible by $`\pi_p`$ for each exponent used in the degree-$`B`$ estimate. [Frobenius and the pairing formula](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L248-L305) · [Charged coupling divisibility][jet-charge] · [Selection of the new directions][jet-count]

Define $`Q(u)`$ by taking one determinant $`\det(u_{\tau,h,k,b_i})_{i,k=1}^h`$ for each column of height $`h<N`$, with $`b_1,\ldots,b_h`$ the rows selected in that column by $`i'`$, and multiplying these determinants. Its degree is $`B`$. When $`Q`$ is applied as a differential operator to $`G`$, the linear chain rule sends the derivative in $`u_{\tau,h,k,b_i}`$ to

```math
\varpi p^{w(\tau,h,b_i)}
    \sum_a\beta_{\tau,h,k,a}\,\partial_{z_{\tau,b_i,a}} .
```

The factors are constant in $`u`$, so repeated differentiation gives the same substitution of operators in every polynomial in the derivatives. This also proves the rule for the formal series, since a homogeneous derivative of degree $`B`$ at zero uses only its degree-$`B`$ part. For one determinant write $`Y_{i\ell}=\sum_a(y_\tau)_{a\ell}\partial_{z_{\tau,b_i,a}}`$. The new matrix of operators is

```math
\operatorname{diag}\!\left(\varpi p^{w(\tau,h,b_i)}\right)_{i=1}^h
        (Y_{i\ell})_{i,\ell=1}^h g_{\tau,h}^{\mathsf T}.
```

These operators commute. Taking the determinant contributes $`\varpi p^{w(\tau,h,b_i)}`$ for each row, $`\det g_{\tau,h}`$ for the column of the diagram, and the corresponding minor of the matrix of original directions. Multiplication over the columns proves

```math
Q(\partial_u)G(0)=
   \varpi^B p^{|w|_{i'}}\!
   \left(\prod_\tau\prod_{h<N}(\det g_{\tau,h})^{\kappa_\tau(h)}\right)
   P_y(\partial_z)F(0).
\tag{2a}
```

At height zero the determinant is $`1`$. This is the equality used to transfer the coefficient estimate on $`G`$ to the original derivative. In norm the multiplier in (2a) is

```math
|\varpi|_p^B\,p^{-|w|_{i'}}
      \prod_\tau\prod_{h<N}|\det g_{\tau,h}|_p^{\kappa_\tau(h)}.
```

Direction selection bounds the product below by $`p^{-T}`$, where $`T`$ is the weighted sum of deductions through the cutoff, including the factor $`v_p(\pi_p)`$. In particular the multiplier is at least $`p^{-\rho_p B-|w|_{i'}-T}>0`$. [Determinant proof and norm identity][jet-chain-rule] · [Exact application of the chain rule][jet-count]

## 3. The logarithmic correction

First take $`B\ge1`$. In degrees at most $`B`$, each contributing $`\Gamma_e(z(u))`$ is divisible by $`\pi_p`$, as in §2. Put $`c=\varpi^{p+1}/p`$. At an inert prime, $`v_p(\pi_p)=1`$ and $`q_p=p^2`$. At a ramified prime, $`v_p(\pi_p)=1/2`$ and $`q_p=p`$. In either case

```math
v_p(c\pi_p)=(p+1)\frac{v_p(\pi_p)}{q_p-1}-1+v_p(\pi_p)=\frac1{p-1}.
```

A term involving $`\Gamma_e^{p^j}`$ keeps at least that valuation since $`p^j\ge1`$. Call the argument of the resulting exponential $`H`$. Any coefficient that can contribute through degree $`B`$ in $`H^u/u!`$ has valuation at least $`u/(p-1)-v_p(u!)\ge0`$. The inequality follows from $`v_p(u!)=\sum_{r\ge1}\lfloor u/p^r\rfloor\le u/(p-1)`$. Thus all coefficients of $`G`$ of degree $`B`$ are integral after multiplication by $`W(z(u))`$, whose coefficients are integral because the substitution is integral.

For a monomial derivative with multi-index $`\alpha`$, the factor multiplying that coefficient is $`\prod_i\alpha_i!`$, with $`\sum_i\alpha_i=B`$. If $`s_p(v)`$ denotes the sum of the base-$`p`$ digits of $`v`$, substituting the base-$`p`$ expansion into the sum of floors gives $`v_p(v!)=(v-s_p(v))/(p-1)`$. Each $`\alpha_i\le B`$ has at most $`1+\lfloor\log_pB\rfloor`$ digits, each at most $`p-1`$. There are at most $`fN^3`$ variables. The determinant product $`Q`$ has integer coefficients, so the ultrametric triangle inequality bounds $`Q(\partial_u)G(0)`$ by the largest norm of its monomial derivatives. The bound is

```math
p^{\,fN^3(1+\lfloor\log_p B\rfloor)-B/(p-1)}.
\tag{3}
```

Put $`A=|w|_{i'}`$, $`L=fN^3(1+\lfloor\log_pB\rfloor)`$, and let $`T`$ be $`v_p(\pi_p)`$ times the sum of the direction deductions over the contributing exponents. By (2a) the exact norm multiplier is at least $`p^{-\rho_p B-A-T}`$. Dividing (3) by this positive lower bound leaves $`p^{A+L+T-(1/(p-1)-\rho_p)B}`$. The identity

```math
\gamma_p=\frac1{p-1}-\rho_p
```

turns the combination of $`B/(p-1)`$ and $`\rho_pB`$ into $`\gamma_pB`$. The direction deductions satisfy

```math
v_p(\pi_p)\sum_{e,\tau}\operatorname{deduction}_{e,\tau}
 \le
 \gamma_pB^\circ-D_p(\kappa^\circ).
\tag{4}
```

Applying (4) after division by the factor in (2a) gives the product-of-minors form of (1), with $`\lfloor\log_pB\rfloor`$ in the correction. The safe inequality

```math
\lfloor\log_pB\rfloor\le\log_p\max(B,1)
```

gives (1) for positive degree. For $`B=0`$, the product of minors is the empty product, and $`B^\circ=|w|_{i'}=0`$. The formal count can include columns of height zero. The deduction identity for $`\kappa^\circ`$ gives $`D_p(\kappa^\circ)\le0`$, since the weighted sum of deductions is nonnegative and the box term vanishes. The derivative is $`F(0)=W(0)`$, which is integral, whereas the right side of (1) is at most zero. [Legendre bound for the integral derivative](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L78-L128) · [Normal-form count and Legendre correction](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L585-L651) · [Deduction identity and charged form](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L505-L687)

## 4. From products of minors to a Schur entry

The entry $`(i',i)`$ of the Schur matrix is a derivative along one polynomial in the matrix entries. Expanding $`P_y`$ in the Weyl basis gives

```math
P_y=\sum_t b_t(y)\,\operatorname{Schur}_{i',t}.
\tag{5}
```

Use the cited fact that the coefficient polynomials $`b_t`$ remain linearly independent after reduction modulo the maximal ideal. Write $`\alpha_t=\operatorname{SchJet}_{\kappa}(F)_{i',t}`$. If the coefficients are all zero, the desired inequality holds for any $`y`$. Otherwise divide by a coefficient of largest norm. The resulting polynomial is integral and reduces to a nonzero polynomial by independence. The residue field of the valuation ring of $`\mathbb C_p`$ is algebraically closed and infinite. A nonzero polynomial in finitely many variables over an infinite field has a nonzero value. For one variable this follows from the root bound, and for several variables one first chooses the other variables so that a nonzero coefficient of the last variable stays nonzero. Lift the chosen residue coordinates to integral coordinates $`y`$. The normalized polynomial has unit norm there. Multiplying back by the largest coefficient, and differentiating (5) with $`y`$ held fixed, gives

```math
\left|\operatorname{SchJet}_{\kappa}(F)_{i',i}\right|_p
 \le
 \left|P_y(\partial)F(0)\right|_p.
\tag{6}
```

The filling $`i'`$ is unchanged, so the same charge $`|w|_{i'}`$ appears on both sides. Equations (6) and the product-of-minors estimate prove (2). [Weyl-basis expansion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L765-L796) · [Integral evaluation and Schur-entry comparison](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L730-L827)

## 5. From the Schur entries to the one-lift gauge

Fix the twist $`\vartheta`$ and the kernel from $`X_j`$ to $`X_{j+1}`$ for a stage $`j<m`$ of the chain. The kernel uses the lift diagram and the weight characters of these spaces. Its datum $`\phi`$ belongs to the finite span of vacuum translates and is standard of level one on the hom space. In particular its coefficients are $`p`$-integral and its translating points are integral above $`p`$.

Take a prime $`p<x_1`$ that is non-split and exceptional in this parameter system. Here exceptional means inert in the quadratic field, outside the two residue classes $`\pm1\bmod m`$, with the order of the class of $`-p`$ modulo $`q_0`$ odd and at most $`r_p=\lceil\log_p m\rceil`$. Choose a marked set $`\Lambda`$ disjoint from its complex conjugate, with each of its primes induced by an $`a`$-place, one of the designated places of the long rows. At each $`\ell\in\Lambda`$ take a matrix in the basic double coset of $`\operatorname{diag}(\varpi_\ell I_{i_\ell},I)`$ with $`i_\ell\le r_p`$. Write $`g`$ for its finite adelic image by the split-place map, using the identity away from the marked primes and their conjugates. The disjointness from the conjugate set permits this image. It factors as

```math
g=u\,D_J\,v,
```

where $`u,v`$ are integral above $`p`$. Let $`\jmath`$ be the fixed complex embedding for the scale. In milestone 02, $`\alpha=D.\mathrm{piMBar}\in\mathcal O_K`$ and $`\pi_M=\bar\alpha`$. Form $`a_M=\overline{\jmath(\alpha)}=\jmath(\pi_M)`$ in $`\mathbb C`$ before applying $`\iota_p`$. The Taylor series in the marked argument has scale

```math
a_M\,\operatorname{jetScale}(s)=
      \overline{\jmath(D.\mathrm{piMBar})}\,\operatorname{jetScale}(s).
```

It is this series whose coefficients are then read by $`\iota_p`$. Since $`a_M`$ is algebraically integral, its image has $`p`$-adic norm at most one. This verifies the multiplier premise of (2) at the actual lift scale. [Marked scale and chosen embedding][jet-marked-application] · [Integrality of the multiplier][jet-integral-scale]

The chosen place embeddings read the diagonal as entries $`p^{-a_{\tau,b}}`$, with $`a_{\tau,b}`$ the exponent given by the neighbor diagonal. The neighbor charge $`w_{\tau,h,b}`$ covers every exempt pair. At the indicated scale, (2) holds for every level-one datum in the standard hom space and every pair of row and column fillings. For the lift diagram and $`S=\{\tau:\operatorname{ind}_p(\tau)\in\Lambda\}`$, the expression $`\Delta`$ is exactly $`\operatorname{div}_p(j,S)`$, including the logarithmic correction. [Divisibility of the lift diagram][jet-div-bound] Thus

```math
|\operatorname{SchJet}_{i',i}|_p
 \le
 p^{\,|w|_{i'}-\operatorname{div}_p(j,S)}.
```

The balanced determinant characters cancel the extra determinant factor, leaving $`p^{\sum_{\text{boxes}} a_{\tau,b}}`$ from the diagonal action. In each box sum use only columns of height $`h<n_{j+1}`$, counted with multiplicity and with $`b`$ the row chosen by $`i'`$. Write $`\operatorname{ind}_p(\tau)`$ for the prime induced by $`\iota_p`$ after the CM-type embedding of $`\tau`$. Then $`A_\ell=a\,\#\{\tau\in\Phi_a:\operatorname{ind}_p(\tau)=\ell\}`$, and $`S`$ can include places outside $`\Phi_a`$. A low column has height below the upper rank and different from one. The finite combinatorial bound gives

```math
\sum_{\text{boxes}}(a_{\tau,b}+w_{\tau,h,b})
 \le
 \sum_{\ell\in\Lambda}A_\ell+
 r_p\sum_{\tau\in S}\operatorname{lowColumns}_j(\tau).
\tag{7}
```

The one-step lift loss is the low-column term on the right of (7) minus $`\operatorname{div}_p(j,S)`$. Thus the product of the diagonal weight and the entry norm is bounded by $`p^{\sum_{\ell\in\Lambda}A_\ell+\operatorname{liftLoss}(\Lambda,j)}`$. The kernel lemma uses the integral outer factors and the weighted bound for every standard datum and both fillings. Its conclusion is uniform in both finite kernel arguments. It yields

```math
\omega(1,g)\phi\in
 \operatorname{raises}\!\left(
 1,1,\,
 p^{\sum_{\ell\in\Lambda}A_\ell+\operatorname{liftLoss}(\Lambda,j)}
 \right).
\tag{8}
```

Thus each input vector of gauge at most one is sent to a vector whose gauge is at most the last power of $`p`$, uniformly at every finite argument. [Weighted Schur entries imply a gauge bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Kernels/ThetaLiftGauge.lean#L180-L203) · [Charge count in the marked lift](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L304-L363)

## 6. A calculation by hand

In a small count model, let $`p=3`$ be inert, $`N=2`$, and let the partner operation for odd $`e`$ swap two places. Put one height-one column at each place and remove the marked one. Then $`f=2`$, $`B=2`$, $`B^\circ=1`$, and $`q_p=3^2`$, so

```math
v_p(\pi_p)=1,\qquad
 \rho_p=\frac1{p^2-1}=\frac18,\qquad
 \gamma_p=\frac1{p-1}-\rho_p=\frac38.
```

Every surviving positive partner exponent contributes $`3^{-e}`$ from the one unpaired box. Thus $`D_p(\kappa^\circ)=1/3+1/27+\cdots=3/8`$. For a toy filling take the same row at the two places and charge that row and the other row at the marked place with exponent one at every height. The filled boxes collect total charge one, and every exempt row pairing is covered. Formula (1) now gives

```math
v_p(\operatorname{SchJet})+1
 \ge \frac38+\frac38-16(1+\log_3 2),
```

and hence

```math
v_p(\operatorname{SchJet})
 \ge-\frac{65}{4}-16\log_3 2.
```

This is a count model for the estimate. [Predicted divisibility with the partner rule](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L415-L434)

This checks every sign. The charge sits on the left, removing a box earns $`+\gamma_p`$, and the logarithmic correction is subtracted.

This proof uses the charge hypothesis: without it, the coupling-divisibility step can fail. In the toy coupling $`\Gamma=z_1^3z_2`$, mark the height-one variable $`z_1`$. Under $`z_1\mapsto3z_1`$, the coupling is divisible by $`3`$. With charge zero it remains $`z_1^3z_2`$, whose coefficient is a unit. The coefficient-integrality step after division by $`\pi_p`$ then fails.

For the reduction itself take $`p=\pi_p=3`$, $`e=1`$, directions $`(1,1)`$ and $`(1,4)`$, and partner direction $`(1,-1)`$. The two pure pairings are $`1^3-1^3=0`$ and $`1^3-4^3=-63`$. The full substituted expression is

```math
t\bigl((u+v)^3-(u+4v)^3\bigr)
 =-9u^2vt-45uv^2t-63v^3t.
```

The mixed coefficients $`-9`$ and $`-45`$ are nonzero over the integers. Keeping just the pure pairings would give $`-63v^3t`$, a different polynomial. Modulo $`3`$ the two expansions agree and all three coefficients vanish.

For a direct check of (2a), take one height-two column in upper rank three and lower rank two. Use $`y=I_2`$, $`p=3`$, $`F=z_{11}z_{22}`$, $`g=\left(\begin{smallmatrix}1&1\\0&3\end{smallmatrix}\right)`$, $`w(1)=2,\ w(2)=0`$, and $`\varpi=9`$ in this algebraic illustration. The original determinant derivative is $`1`$. In $`G`$, $`z_{11}`$ is replaced by $`81u_{1,1}`$ and $`z_{22}`$ by $`9(u_{1,2}+3u_{2,2})`$, with direction indexed before row. The first monomial in the new determinant derivative gives $`2187`$, and the other gives zero. Formula (2a) gives $`9^2\cdot3^2\cdot3=2187`$, with norm $`3^{-7}`$. Omitting $`\det g`$ would give $`729`$, which fails the equality. These choices test the chain rule without modeling the normal-form scale.

As a check on the conjugation convention, send $`i`$ to $`2\bmod5`$ in a toy split reading of $`\mathbb Q(i)`$. For $`\alpha=2+i`$, reading $`\bar\alpha`$ gives $`0\bmod5`$, while reading $`\alpha`$ gives $`4\bmod5`$. This tests which argument the formula reads. The actual marked primes have integral readings of both conjugates.

## What remains imported

The note derives the charged jet estimate from the standard-data normal form and direction selection, including the factorial and digit-sum estimates, then derives the Schur-entry and gauge consequences. A full proof of this block still needs written proofs of these inputs.

- The integral normal form of the theta series and its coupling expansion.
- The direction-selection lemma and linear independence of the Weyl-basis coefficient polynomials.
- The deduction identity and its truncated-sum inequality (4), including nonnegativity and summability of the deduction terms. [Deduction terms and the sum bound](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L478-L560)
- The factorisation of the local matrix into integral, diagonal and integral factors.
- The combinatorial inequality (7) for the marked rows and low columns.
- The kernel lemma converting all weighted Schur entries into a uniform gauge bound.

Liu proves the standard-data result as Theorem 13.21. The local application is the charge-counting step in his proof of Theorem 19.8(a). [Liu, Theorem 19.8(a) and its proof](https://hexagonmath.org/pdf/2611.01236v1#page=129)

Accordingly, this note proves the logical passage across this one step from its named premises. It does not prove the construction of the theta series, the full chain bound, or Theorem A.

[jet-partner]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/FormalGroup/ThetaProducts.lean#L100-L121
[jet-normal]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/Divisibility.lean#L168-L196
[jet-scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Vacuum/TightFrames.lean#L118-L126
[jet-predicted]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L395-L434
[jet-charge]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L307-L358
[jet-chain-rule]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L200-L239
[jet-count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L585-L643
[jet-mark]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/MarkedPrimes.lean#L51-L95
[jet-exception]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Size/ShortColumns.lean#L109-L119
[jet-marked-application]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ValuationAtNonSplitPrimes.lean#L314-L359
[jet-integral-scale]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/ChainValuation.lean#L269-L270
[jet-div-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/UpperBound/Divisibility/JetExponent.lean#L50-L61
