# The factorial and digit-sum bound for a jet

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working manuscript, 1 December 2026, Toronto. This lemma supplies row 11 of
the local derivative audit (earlier editorial record).
It explains the gain from factorials after the change of variables. The
proof uses ordinary formal derivatives and works over $`\mathbb C_p`$ for
every prime $`p`$.

## Statement and hypotheses

Write $`v=v_p`$, normalized by $`v(p)=1`$, with $`v(0)=+\infty`$.
Thus $`|x|_p=p^{-v(x)}`$, and integral means $`v(x)\geq0`$. Let
$`X=(X_1,\ldots,X_r)`$. For $`\alpha=(\alpha_1,\ldots,\alpha_r)`$ with
nonnegative integer entries, write $`X^\alpha=\prod_iX_i^{\alpha_i}`$,
$`|\alpha|=\sum_i\alpha_i`$ and $`\alpha!=\prod_i\alpha_i!`$.
Let $`g_\alpha`$ and $`q_\alpha`$ be the coefficients of $`G`$ and $`Q`$.

| Hypothesis | Where it enters |
| --- | --- |
| The variable set is finite and the degree $`L`$ is a nonnegative integer. | The derivative at the origin is a finite sum indexed by the monomials of degree $`L`$. The empty variable set uses the empty product $`1`$. |
| $`Q`$ is a homogeneous polynomial of degree $`L`$ with integral coefficients. | Every operator with a nonzero coefficient has total order $`L`$, and its scalar $`q_\alpha`$ contributes nonnegative valuation. [Homogeneous polynomial and integral coefficient ring][jet-bound] |
| $`G`$ is a formal power series and every $`g_\alpha`$ with $`\vert \alpha\vert =L`$ is integral. | Only the coefficients of degree $`L`$ survive. No conditions on the other degrees or analytic convergence enter. [Exact jet identity][jet-identity] |

Replace $`X_i`$ in $`Q`$ by $`\partial/\partial X_i`$ and apply this
operator to $`G`$. The value at the origin is

```math
J=(Q(\partial)G)(0)=\sum_{|\alpha|=L}q_\alpha\,\alpha!\,g_\alpha .
 \tag{1}
```

For $`L\geq1`$, this gives

```math
v(J)\geq \frac{L}{p-1}-r\bigl(1+\lfloor\log_p L\rfloor\bigr),
 \qquad
 |J|_p\leq p^{\,r(1+\lfloor\log_p L\rfloor)-L/(p-1)} .
 \tag{2}
```

For $`L=0`$, the exact result is $`J=q_0g_0`$, of valuation at least
zero. [Liu, Lemma 12.10, PDF page 56][liu-legendre]

## Proof

For a monomial $`X^\beta`$ and a fixed $`\alpha`$, take $`\alpha_i`$
derivatives in coordinate $`i`$. If some $`\beta_i<\alpha_i`$, the
derivative is zero. Otherwise it leaves $`X^{\beta-\alpha}`$ multiplied
by the product of the falling factorials
$`\prod_i\beta_i(\beta_i-1)\cdots(\beta_i-\alpha_i+1)`$.
Only $`\beta=\alpha`$ leaves a constant, and then the factor is
$`\alpha!`$. When $`\alpha_i=0`$, no derivatives are taken in that
coordinate and its factor is $`0!=1`$ in the surviving term. Linearity
in the polynomial now gives (1). If $`L=0`$ the only multi-index is zero,
so (1) gives $`q_0g_0`$ directly, including when either constant is zero.
[SchurModule/Basic.lean, the jet sum and monomial rule][jet-identity]

For an integer $`m\geq0`$, denote the sum of its base-$`p`$ digits by
$`s_p(m)`$, with $`s_p(0)=0`$. Each multiple of $`p^j`$ between $`1`$
and $`m`$ contributes one factor of $`p`$ for that $`j`$, so

```math
v(m!)=\sum_{j\geq1}\lfloor m/p^j\rfloor .
```

If $`m=\sum_{a\geq0}d_a p^a`$, the digit $`d_a`$ contributes
$`d_a(1+p+\cdots+p^{a-1})=d_a(p^a-1)/(p-1)`$ to this sum.
Summing the digit contributions gives $`v(m!)=(m-s_p(m))/(p-1)`$.
The identity includes $`m=0`$.

Take $`L\geq1`$ and let $`D=1+\lfloor\log_p L\rfloor`$. The inequality
$`L<p^D`$ implies that every positive coordinate $`\alpha_i\leq L`$
has at most $`D`$ digits. Each digit is at most $`p-1`$. A zero
coordinate has digit sum zero, so the same upper bound holds there. Hence

```math
\begin{aligned}
 v(\alpha!)&=\sum_i v(\alpha_i!)
             =\frac{L-\sum_i s_p(\alpha_i)}{p-1}\\
           &\geq \frac{L}{p-1}-rD .
 \end{aligned}
```

The integral coefficients $`q_\alpha,g_\alpha`$ can only increase the
valuation of each term. In a finite sum over $`\mathbb C_p`$, the
valuation is at least the minimum valuation of its terms. This also
covers cancellation to zero or a zero polynomial. Applying it to (1)
proves (2). [Count.lean, factorial product and jet bound][jet-bound]

## Use in the charged jet

The [charged jet calculation](a-jet-divisibility.md#3-the-logarithmic-correction)
takes $`L=B`$, the number of boxes in columns below full height. Once
the changed couplings satisfy the required divisibilities, the
[degree-limited substitution](local-derivative-degree-limited-substitution.md)
gives integral coefficients of degree $`B`$ in the changed series $`G`$.
The product $`P^*`$ of column determinants is the integral homogeneous
polynomial $`Q`$. A variable is indexed by a place, a row, a height
$`h<N`$, and
one of the $`h`$ directions at that height. There are at most
$`fN\sum_{h<N}h\leq fN^3`$ variables, where $`f`$ is the number of
places and $`N`$ the row count. Thus (2) first gives the correction
$`fN^3(1+\lfloor\log_p B\rfloor)`$ for $`B>0`$. Replacing the floor
by the real logarithm weakens the lower bound, as in the final charged
estimate. At $`B=0`$ the product of determinants is $`1`$, so the jet
is $`G(0)`$. The manuscript uses $`\log_p\max(B,1)`$ in the uniform
correction. The formal source uses the natural-number logarithm operator
$`\operatorname{Nat.log}`$, meaning integer base-$`p`$ logarithm with
the value $`0`$ at zero. The direct constant calculation is stronger than
its coarse norm bound $`p^r`$ at zero. The chain multiplier and deduction
sum are separate inputs. [Count.lean, direction indices][direction-count]
· [Count.lean, degree and integrality][column-det] ·
[Count.lean, substitution and application][jet-application] ·
[Liu, Theorem 12.12, Step 3, PDF page 57][liu-charged]

## Worked calculations

At $`p=3`$, take $`Q=2X^3Y+X^4`$ and
$`G=X^3Y+3X^4+X/3+2`$. The integrality hypothesis concerns degree four.
The contribution of the first monomial is $`2\cdot3!\cdot1!\cdot1=12`$.
The contribution of the second is $`1\cdot4!\cdot0!\cdot3=72`$.
The jet is $`84=3\cdot28`$, with valuation $`1`$. Omitting the
factorials would give $`5`$, with valuation $`0`$. With the same series
and $`Q=3`$ of degree zero, the jet is $`3\cdot2=6`$.

At $`p=2`$, take $`Q=X^7`$ and $`G=X^7`$. The jet is $`7!=5040`$
and $`v_2(5040)=4`$. The binary expansion $`7=(111)_2`$ has three
digits. Formula (2) in one variable gives $`7-3=4`$. Using only
$`\lfloor\log_2 7\rfloor=2`$ as the digit allowance would give the
false lower bound $`7-2=5`$.

[jet-identity]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/GLn/SchurModule/Basic.lean#L277-L292
[jet-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L63-L107
[direction-count]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L132-L142
[column-det]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L161-L198
[jet-application]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Derivatives/Divisibility/Count.lean#L612-L641
[liu-legendre]: https://hexagonmath.org/pdf/2611.01236v1#page=56
[liu-charged]: https://hexagonmath.org/pdf/2611.01236v1#page=57
