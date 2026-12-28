# Rounding the auxiliary weight scale

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

## Abstract

The auxiliary weight scale must be divisible by a prescribed integer. We choose the least permitted integer above the desired exponential scale and bound its logarithm and iterated logarithm. These bounds determine which weights and prime windows the construction can use.

Research drafted with AI assistance for The Million Dollar AI Studio Ltd. This note proves the rounding lemma below. No human mathematician has reviewed it.

## 1. The question

The construction uses $`x`$ as the main prime-sum cutoff and
$`x_1=\lfloor e^W\rfloor`$ as the auxiliary prime-sum cutoff. Once the real
scale $`W`$ and positive integer $`q`$ are fixed, the weight scale $`b`$ must
be a multiple of $`q x_1`$. The rounding lemma chooses $`b`$ strictly above
$`e^{W^6}`$ and bounds the increase in its two logarithms. [Vincent Liu,
*The Rhythm of Primes*, Theorem 8.14](https://hexagonmath.org/pdf/2611.01236v1#page=33)

## 2. The rounding lemma

All logarithms are natural. The floor $`\lfloor x\rfloor`$ is the greatest integer at most $`x`$.

**Lemma 1.** Let $`q`$ be a positive integer, $`n`$ a nonnegative integer and $`W`$ a real number. Assume $`W\ge1`$, $`n+1\le W`$ and $`q\le W^n`$. Put $`a=q\lfloor e^W\rfloor`$. There is a least nonnegative multiple $`b`$ of $`a`$ with $`b>e^{W^6}`$. It satisfies

```math
W^6\le \log b\le W^6+1,\qquad
 6\log W\le \log(\log b)\le 6\log W+1.
```

**Proof.** The argument is to show that the spacing $`a`$ between permitted integers is smaller than the scale being rounded.

The exponential inequality $`e^x\ge 1+x`$ follows, for $`x\ge0`$, by retaining the first two terms of its power series. Since $`W\ge 1`$, it gives $`W\le e^W`$ and hence

```math
0<a=q\lfloor e^W\rfloor
 \le W^n e^W
 \le e^{(n+1)W}
 \le e^{W^2}
 \le e^{W^6}.
```

The penultimate inequality uses $`n+1\le W`$ and $`W>0`$. The last uses $`W\ge1`$.

Write $`T=e^{W^6}`$ and $`k=\lfloor T/a\rfloor`$. Then $`ka\le T<(k+1)a`$. Every nonnegative integer multiple $`ja`$ with $`j\le k`$ is at most $`T`$, and $`(k+1)a>T`$. Thus $`b=(k+1)a`$ is the least permitted integer, including when $`T/a`$ is an integer. Furthermore,

```math
T<b\le T+a\le2T<eT,
```

where $`e=e^1>2`$ by the same series. Monotonicity of the logarithm gives $`W^6<\log b<W^6+1`$, which implies the stated closed bounds. Because $`W^6\ge1`$, the quantities to which we apply the second logarithm are positive. Since $`W^6+1\le2W^6<eW^6`$, we obtain

```math
\log (W^6)\le\log(\log b)\le\log(W^6+1)
 \le\log(eW^6)=1+6\log W.
```

The left-hand term is $`6\log W`$. This proves the lemma. $`\square`$

## 3. Two cases by hand

**Computation 2.** Set $`W=1`$, $`n=0`$, $`q=1`$. Then $`a=\lfloor e\rfloor=2`$ because $`2<e<3`$. The permitted nonnegative integers are $`0,2,4,\ldots`$, so $`b=4`$. The first bound says $`1\le\log4\le2`$. This follows from $`e<3<4<e^2`$ using $`e>2`$. The second bound says $`0\le\log(\log4)\le1`$. It follows from $`1<\log4<2<e`$. The inequality $`e<3`$ itself follows by bounding $`1/j!`$ for $`j\ge2`$ by $`1/2^{j-1}`$, with strict inequality for $`j\ge3`$, and summing the geometric series.

**Computation 3.** Keep $`W=1,n=0`$ and replace $`q`$ by $`8`$, dropping $`q\le W^n`$. Now $`a=16`$, $`b=16`$, and $`\log b>2`$ since $`e^2<9<16`$. The asserted upper bound on $`\log b`$ really can fail without control of the spacing.

## 4. Where the lemma is used

Write $`W=x^{\varepsilon/6}`$, $`y=\log x`$ and $`L=\log b`$, with
$`0<\varepsilon<1/100`$. The large-scale construction fixes its exponent
$`n`$ before taking $`x`$ large. Then $`W\ge n+1`$. The chosen conductor
parameter $`s`$ satisfies $`s\le32y`$, so
$`q_1\le q_1 d\le q_2^2\le W^n`$, where $`d`$ is the quadratic-field
parameter and $`q_2^2`$ is the modulus for the chosen primes. Take $`q=q_1`$
in Lemma 1. [The data construction](milestone-02-field-places-levels.md)
· [Bounds for the selected moduli and the rounded scale][rounding-data]

| Input | Where it enters |
| --- | --- |
| $`q_1x_1\mid b`$, $`1\le x\le x_1`$ and $`b=e^L`$. | Since $`b/x_1`$ is a positive integer, the selected places get the integral weight $`b`$ and all other places get the integral weight $`xb/x_1`$. Both are multiples of $`q_1`$ and lie in $`[1,e^L]`$. |
| $`W^6\le L`$ and $`\log x_1\le W`$. | The [sparse-set construction][rounding-sparse] gives $`\vert T\vert \ge D_s/W^6`$, where $`T`$ is the selected set of places and $`D_s`$ is the tower degree. Thus $`D_s\le \vert T\vert L`$. Also $`(\log x_1)^6\le L`$ and $`10^6\log x_1\le L`$ once $`W^5\ge10^6`$. Since $`W\ge1`$, $`W^2\le L`$; in particular the prime-pair construction has $`(2h_K+2)W\le W^2\le L`$ for $`W\ge2h_K+2`$, with $`h_K`$ the class number. |
| $`L\le W^6+1`$, $`m\le W^n`$. | For $`W\ge48`$, $`24L\le48W^6\le W^7`$. Thus the prime-window starts in $`[L,24mL]`$ lie in $`[W,W^{n+7}]`$, the interval covered by the prime-in-progression input. The modulus $`q_2^2\le W^n`$ also fits that input. |
| $`6\log W\le\log L\le6\log W+1`$. | In Liu's scale check for (D1), $`100\log L\le100(\varepsilon y+1)\le y`$ for large $`y`$, so $`L^{100}\le x`$. The lower endpoint tends to infinity and gives the fixed vacuum-constant threshold $`10^{12}C_0\le\log L`$ in the data chapter. |

The formal prime-and-weight construction takes the divisibility, $`b=e^L`$,
and the interval for $`L`$ from its rounding call. It discards the returned
interval for $`\log L`$ at that call. The log-log calculation in the table is
the check in Liu's scale paragraph and in the data chapter. [Formal weights
and prime windows][rounding-windows] · [Liu's scale check](https://hexagonmath.org/pdf/2611.01236v1#page=33)

For the one-sided estimate, $`W^6=x^\varepsilon`$ gives $`L\le2x^\varepsilon`$
for $`x\ge1`$. Write $`R_a(X)`$ for the prime remainder of modulus $`a`$
and cutoff $`X`$. The lift comparison bounds $`R_{q_0}(x)`$ by
$`C L^6/m+|R_{q_0}(x_1)|+L|R_1(x_1)|`$, with $`C=\varphi(q_0)`$.
The bound $`m\ge\sqrt{x}`$ gives

```math
\frac{C L^6}{m}\le64 C x^{-1/2+6\varepsilon}.
```

Independently, $`e^{W-1}\le\lfloor e^W\rfloor\le e^W`$ for $`W\ge1`$, since
$`e^W-1\ge e^{W-1}`$. Thus $`W-1\le\log x_1\le W`$. The prime-sum estimate
at this auxiliary cutoff gives $`|R_{q_0}(x_1)|,|R_1(x_1)|\le x^{-2}`$
for large $`x`$. The two tail terms therefore contribute at most
$`x^{-2}+2x^{-2+\varepsilon}\le3x^{-1/2+6\varepsilon}`$.
Liu writes the scale exponent as $`\delta`$ in Theorem 9.6.
[Formal one-sided substitution][rounding-bound] · [Liu, Theorem 9.6](https://hexagonmath.org/pdf/2611.01236v1#page=37)

[rounding-sparse]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L482-L506
[rounding-data]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L688-L725
[rounding-windows]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L821-L877
[rounding-bound]: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L124-L153

## Appendix. Correspondence and arithmetic check

Lemma 1 has the hypotheses and conclusion of the pinned declaration `New.exists_isLeast_dvd_log_log_mem_Icc`. Its two elementary helper steps correspond to `exists_isLeast_dvd_and_exp_lt` and `pow_mul_exp_le_exp_pow_six`. The application sets $`q=q_1`$ in the large-scale construction. No formal declaration is needed as a premise of the proof above. [Exact arithmetic declarations](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L442-L480) · [Application to the modulus](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L711-L725) · [Use in admissible data](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Data/Existence.lean#L845-L856)

The following Python calculation uses rational bounds for $`e`$. The lower bound is the sum of the first four terms of the exponential series. The tail starts at $`1/24`$, and each subsequent term is at most one fifth of its predecessor. The program uses no floating-point logarithms.

~~~python
from fractions import Fraction as Q

lower = Q(8, 3)
upper = lower + Q(1, 24) / (1 - Q(1, 5))
assert 2 < lower < upper < 3
for q, expected in ((1, 4), (8, 16)):
    step = 2 * q
    b = step * (lower // step + 1)
    assert b - step <= lower and upper < b
    assert b == expected
assert upper < 4 < lower * lower
assert upper * upper < 16
print("q=1: first multiple 4 and the bounds hold")
print("q=8: first multiple 16 and the upper bound fails")
~~~
