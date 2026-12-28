# Input A. Fixing the constant and controlling both large-cutoff errors

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

Working reconstruction, 28 December 2026. Read alongside [the two cutoffs](milestone-02-prime-remainders.md), [the endpoint reduction](RH-INPUT-A-FOURTH-POWERS-20261228.md), [the conditional paper](RH-ORIGINAL-REDUCTION-20261228.md) and the [school lesson](school-centring.md). We give an alternative human deduction from a classical fixed-modulus estimate. That estimate is an input, not a conclusion of this note.

## 1. Start from ordinary progressions

Fix a prime $`d\equiv9239\bmod18480`$. Since $`18480-2\cdot9239=2`$ and 9239 is odd, d is odd and coprime to 18480. Keep that d for both $`q=1,18480`$, with $`h=\varphi(q)=1,3840`$ respectively. Put $`\eta(n)=(n/d)`$. Write $`\Lambda(n)=\log p`$ at positive prime powers $`p^j`$ and zero elsewhere. Define

```math
\lambda_q(n)=\mathbf1_{n\equiv1\bmod q}\Lambda(n)(1-\eta(n)),\quad
 A_q(t)=\sum_{1\le n\le t}\lambda_q(n),\quad E_q(t)=A_q(t)-t/h.
```

**Imported theorem.** For fixed M and any class a coprime to M, the sum of $`\Lambda(n)`$ through t on that class is $`t/\varphi(M)+O_{M,K}(t/(\log t)^K)`$ for every positive integer K. This follows from the [Siegel–Walfisz theorem, Analytic Number Theory, p. 64](https://www.raoxiaojia.com/content/notes/ANT.pdf#page=64). Fixed M eventually satisfies the modulus condition. The exponential estimate implies the stated logarithmic estimate since $`e^z\ge z^{2K}/(2K)!`$ for $`z=c\sqrt{\log t}>0`$.

Apply the theorem with $`M=qd`$. Exactly half the nonzero residues modulo d are squares. Indeed $`a^2=b^2\bmod d`$ implies $`d\mid(a-b)(a+b)`$, hence $`a=b`$ or $`a=-b\bmod d`$. The two roots of each nonzero square are distinct since d is odd. The Chinese remainder theorem pairs each nonzero residue modulo d with the class 1 modulo q to give one unit class modulo $`qd`$. The squares contribute zero and the nonsquares twice their progression sums. The main term is

```math
2\frac{d-1}{2}\frac{t}{h(d-1)}=\frac{t}{h}.
```

Among multiples of d, only powers of d can have nonzero $`\Lambda`$. At most $`\log t/\log d`$ such powers occur. Those passing the q condition have weight $`\log d`$ since $`\eta=0`$. Their total is at most $`\log t`$, absorbed by the error since $`t=e^{\log t}\ge(\log t)^{K+1}/(K+1)!`$. Adding the finitely many errors gives, for each fixed q, d and K,

```math
|E_q(t)|\le C_{q,d,K}t/(\log t)^K\quad\text{for all sufficiently large }t.\tag{1}
```

At $`q=1`$ the residue condition imposes no restriction. No estimate uniform in d is asserted.

## 2. Derive the correct constant

For $`y\ge1`$, put $`U_q(y)=\sum_{1\le n\le y}\lambda_q(n)(1/n-1/y)`$. Each difference is $`\int_n^y t^{-2}dt`$. Swap the finite sum and integral. The endpoint $`n=y`$ contributes zero. Then

```math
U_q(y)=\int_1^y A_q(t)t^{-2}dt=\log(y)/h+\int_1^y E_q(t)t^{-2}dt .
```

For $`K=2`$, (1) shows that $`c_q^*=\int_1^\infty E_q(t)t^{-2}dt`$ converges absolutely. Use boundedness of the finite count on the initial compact interval, since (1) applies only far out.

Is $`c_q^*`$ the exact $`\Re G_q(1)`$ of the paper? For real $`s>1`$, integrate $`s t^{-s-1}`$ from each n to infinity. By nonnegativity we can add and interchange, giving

```math
D_q(s)=\sum_{n\ge1}\lambda_q(n)n^{-s}
 =s\int_1^\infty A_q(t)t^{-s-1}dt
 =\frac{s}{h(s-1)}+s\int_1^\infty E_q(t)t^{-s-1}dt .\tag{2}
```

The series converges absolutely since $`\lambda_q(n)\le2\log n`$ for $`n\ge2`$.

Write $`H_\chi=(s-1)L_\chi`$ for a principal character and $`H_\chi=L_\chi`$ otherwise. Use classical character orthogonality, Euler products, analytic continuation near 1 and nonvanishing of the regularised factors there. For $`s>1`$ logarithmic differentiation of each Euler factor and the geometric series give
$`-L_\chi'/L_\chi=\sum_n\Lambda(n)\chi(n)n^{-s}`$, including zero at nonunits. Averaging $`\chi(n)`$ over all h characters gives the indicator of 1 modulo q. Each twist contributes the factor $`\eta(n)`$. Consequently

```math
D_q(s)=\frac1h\sum_\chi\left(\frac{L'_{\chi\eta}}{L_{\chi\eta}}-\frac{L'_\chi}{L_\chi}\right)
 =\frac1h\left[\sum_\chi\left(\frac{H'_{\chi\eta}}{H_{\chi\eta}}-\frac{H'_\chi}{H_\chi}\right)+\frac1{s-1}\right].
```

No twist is principal because a unit can be 1 modulo q and a nonsquare modulo d. Exactly one untwisted character is principal. For that one $`L'/L=H'/H-1/(s-1)`$, explaining the plus sign. Subtract $`s/[h(s-1)]`$. The leftover constant is $`(1-s)/[h(s-1)]=-1/h`$, exactly the paper's convention for $`G_q(s)`$.

By (2), $`G_q(s)=s\int_1^\infty E_q(t)t^{-s-1}dt`$. For $`1<s\le2,\ T>1`$ the difference from $`c_q^*`$ has size at most

```math
(s-1)(1+\log T)\int_1^T |E_q(t)|t^{-2}dt+3\int_T^\infty |E_q(t)|t^{-2}dt .
```

Indeed through T, $`|s t^{1-s}-1|\le(s-1)+1-e^{-(s-1)\log t}\le(s-1)(1+\log T)`$. Beyond T the two multipliers have size at most 2 and 1. First choose T to make the second term arbitrarily small. Then take s close enough to 1 to control the first. Continuity now yields

```math
G_q(1)=c_q^*\in\mathbb R,\qquad R_q(y)=U_q(y)-\log(y)/h-\Re G_q(1)
       =-\int_y^\infty E_q(t)t^{-2}dt .\tag{3}
```

The exact constant and sign are forced. If we subtracted $`c_q^*+1`$, the limit would be $`-1`$.

## 3. Finish the secondary terms for both moduli

Fix $`0<\delta<1/100`$, choose an integer $`J\ge24/\delta`$, then take $`K=J+2`$ in (1). Substitute $`u=\log t`$ in the absolute tail bound from (3).

```math
|R_q(y)|\le C_{q,d,K}\int_{\log y}^\infty u^{-J-2}du
 =\frac{C_{q,d,K}}{J+1}(\log y)^{-J-1}\le(\log y)^{-J}
```

once $`\log y\ge C_{q,d,K}/(J+1)`$ and the entire tail is in the range of (1). Take the larger threshold for q equal to 1 and 18480. A bare error $`t/\log t`$ for $`t\ge e`$ would be $`o(t)`$ but gives $`\int_1^\infty du/u=\infty`$. A qualitative prime number theorem alone is insufficient for this step.

Suppose one admissible datum at the desired integer x supplies $`L=\log b\le2x^\delta,\ m\ge\sqrt x,\ \log x_1\ge x^{\delta/12}`$. Then $`x_1`$ eventually exceeds both thresholds and both remainders have size at most

```math
(\log x_1)^{-J}\le x^{-J\delta/12}\le x^{-2}.
```

Let a be the positive construction scale and A, B the positive place counts, distinct from $`A_q`$ and the separation scale. Put $`q_0=18480,\ h_0=3840`$. The earlier finite identity is

```math
\mathcal R=a\{B(R_{q_0}(x)-R_{q_0}(x_1))+A R_1(x_1)\}.
```

If $`A/B\le L,\ f=h_0 A`$ and the still-required geometric inequality $`m\mathcal R\le faL^5`$ holds on this same datum, divide by $`maB>0`$. Isolate the signed term first. Then

```math
\begin{aligned}
 R_{q_0}(x)&=\mathcal R/(aB)+R_{q_0}(x_1)-(A/B)R_1(x_1)\\
 &\le h_0 L^6/m+x^{-2}+L x^{-2}\\
 &\le64h_0 x^{-1/2+6\delta}+x^{-2}+2x^{\delta-2}
 \le(64h_0+3)x^{-1/2+6\delta}.
\end{aligned}
```

The two smaller exponents are at most $`-1/2+6\delta`$ and $`x\ge1`$. Only the secondary remainders were bounded in absolute value. The previously proved rounding or fourth-power argument yields input A **if** the geometric and data hypotheses hold at all required endpoints for each sufficiently small positive $`\delta`$.

## 4. What remains imported

Compare [PrimeError 43–77](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L43-L77), lines 172, 263–290 and 335–354 there, [PrimeNumberTheorem 80–102](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L80-L102), [PrimeSums 161–181](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L161-L181) and [OneSidedBound 33–155](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33-L155). The formal development uses its own analytic route. The proof above supplies another deduction of the estimate at the larger cutoff from classical facts.

The estimate at the original cutoff still requires the construction and its signed geometric inequality. C23 separation supplies only one part of one branch of that inequality. The classical theorem and L-function facts still need lessons and proofs before this account is self-contained.
