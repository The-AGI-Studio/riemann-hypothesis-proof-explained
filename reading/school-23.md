# Returning from volume to prime numbers

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Reading order](school-reader.md) · Step 23 · [Previous lesson](school-21-22.md) · [Next, the zeros](school-24-25.md)

Take a school test marked out of 100. If your score is 73 and your predicted score was 70, the signed error is $`73-70=3`$. A score of 67 gives $`-3`$. A promise that the error is at most 2 would rule out 73 but allow 67. We have exactly this kind of one-sided promise about a much more elaborate sum.

There are three turns to make. First we have to get one error out of a mixture of three. Second we have to make the other two errors small enough. Third we have to pass from whole numbers to every point on a number line. How far apart can our checkpoints be? Sections 8 and 9 give two ways to answer that question.

## 1. Which error?

Fix a positive whole number $`q_0`$ that is a multiple of 18480. Fix an auxiliary prime $`d`$ that leaves the remainder $`q_0/2-1`$ on division by $`q_0`$. Here $`d`$ is a prime, not the dimension in Step 22. We hold that prime fixed while varying the cutoff. We will need this argument for *each* such prime.

Write $`q_0=2h`$. Since $`h`$ is a multiple of 9240, $`h-1`$ is odd. Any common divisor of $`h-1`$ and $`2h`$ divides $`2h-2(h-1)=2`$. Being odd too, that divisor must be 1. Hence $`d`$ is coprime to $`q_0`$. Also $`h`$ is divisible by 8, so $`h-1`$ has remainder 7 modulo 8. These facts are needed in the last lesson.

In this chapter $`R_q(z)`$ means the prime-count error using auxiliary prime $`d`$, modulus $`q`$ and positive cutoff $`z`$. We suppress $`d`$ because it stays fixed. With the weights from [the opening lesson](school-reader.md), put

```math
R_q(z)=\sum_{1\le n\le z}\lambda_q(n)(1/n-1/z)
              -\frac{\log z}{\varphi(q)}-c_q .
```

Here $`\varphi(q)`$ counts the classes coprime to $`q`$. The constant $`c_q`$ comes from the analytic centring of this exact sum. It is fixed before choosing a cutoff, not fitted to make a numerical example look good. The [technical definition](one-sided-zero-criterion.md) uses the real part of the regularized logarithmic-derivative expression at 1.

For example, $`1/5-1/10=1/10`$ is positive. At exactly $`n=z=10`$ the difference is zero. Beyond the cutoff it would be negative, so the sum stops. We can instead use the positive part $`v_+=\max(v,0)`$.

## 2. How the three errors get mixed

These are actual relations from the construction. Capital $`A`$ and $`B`$ in this lesson are **counts**, separate from Theorems A and B.

* $`x`$ is a large whole number. $`x_1`$ is the much larger cutoff. $`a=xb`$ and $`L=\log b`$. We have $`0<x<x_1\le a`$.
* Write $`A`$ for the number of places in the class $`1`$ and $`B`$ for the number in the chosen subset of the class $`-1`$. A place is one of the allowed ways to read the field’s numbers. Let $`f`$ be the total number of places and let $`\phi=\varphi(q_0)`$.
* The construction gives $`A>0,\ f=\phi A,\ A\le BL`$. Since $`L>0`$, the last inequality forces $`B>0`$. If $`B=0`$, it would assert $`A\le0`$. Dividing by $`B`$ now gives $`A/B\le L`$.
* At the $`B`$ selected places set the weight to $`a/x=b`$. At the rest set it to $`a/x_1`$.

Let

```math
S_q(z)=\sum_{1\le n\le a}\lambda_q(n)(a/n-a/z)_+ .
```

The terms with $`n>z`$ are zero. Factor out $`a`$ in the others and substitute the definition of the error:

```math
S_q(z)=a\big(R_q(z)+\log z/\varphi(q)+c_q\big).
```

Start all $`A`$ places at the weight $`a/x_1`$. This counts $`A S_1(x_1)`$. For a term that lands in the selected subset we must **remove** its $`x_1`$ version and **add** its $`x`$ version. The place calculation in [the two-cutoff chapter](milestone-02-prime-remainders.md) says the change occurs for $`n\equiv1\bmod q_0`$ and then affects $`B`$ places, using the bijection on the relevant places. This is an imported field fact. The corrected total is therefore

```math
A S_1(x_1)+B(S_{q_0}(x)-S_{q_0}(x_1)).
```

Write $`y=\log x,\ u=\log x_1`$. Expanding this last line gives two groups:

```math
\begin{aligned}
 &a\{A R_1(x_1)+B R_{q_0}(x)-B R_{q_0}(x_1)\}\\
 &\quad+a\{A(u+c_1)+B(y-u)/\phi\}.
\end{aligned}
```

The $`c_{q_0}`$ terms cancel because their coefficients are $`+B`$ and $`-B`$. Also $`\varphi(1)=1`$.

We have to check that the second line really is the expected amount subtracted by the proof. Sum the log weights over **all** $`f`$ places:

```math
B(\log a-y)+(f-B)(\log a-u)=f(\log a-u)-B(y-u).
```

Divide by $`f`$. Subtract this mean from $`\log a`$, add $`c_1`$, and multiply by $`aA`$. The result is

```math
aA\big(u+c_1+(B/f)(y-u)\big)=a\{A(u+c_1)+B(y-u)/\phi\},
```

because $`A/f=1/\phi`$. It is the exact second line. After subtraction we are left with

```math
\mathrm{rem}=a\{B[R_{q_0}(x)-R_{q_0}(x_1)]+A R_1(x_1)\}.
```

## 3. Undoing the mixture

Divide by the positive $`aB`$. Add $`R_{q_0}(x_1)`$ and subtract $`(A/B)R_1(x_1)`$:

```math
R_{q_0}(x)=\frac{\mathrm{rem}}{aB}+R_{q_0}(x_1)-\frac AB R_1(x_1).
```

Try $`a=7,A=4,B=2`$ with the three error values $`3,-2,-1`$ in that order. These are practice numbers for the identity. The mixture is $`7[2(3-(-2))+4(-1)]=7(10-4)=42`$. Undoing it gives $`42/14-2-2(-1)=3`$. A plus in front of the last fraction instead would give $`-1`$.

The output of [Step 22](school-21-22.md) is $`m\,\mathrm{rem}\le faL^5`$, with $`m>0`$. Divide both sides by $`maB`$. The first term of the last display now has the bound

```math
\frac{\mathrm{rem}}{aB}\le\frac{fL^5}{mB}
  =\frac{\phi(A/B)L^5}{m}\le\frac{\phi L^6}{m}.
```

For any number $`v`$, both $`v\le |v|`$ and $`-v\le |v|`$. Use the first on the second term and the second on the third. Only after taking this absolute value can we increase the multiplier $`A/B`$ to $`L`$. Hence

```math
R_{q_0}(x)\le \phi L^6/m+|R_{q_0}(x_1)|+L|R_1(x_1)|.
```

Only the two errors at $`x_1`$ have absolute-value signs. [Formal extraction, lines 33–67](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L33-L67).

## 4. Why the enormous second cutoff helps

Choose a small positive number $`\delta<1/100`$. We will choose its precise value at the end. For every sufficiently large whole $`x`$, [the existence theorem](milestone-02-field-places-levels.md) supplies one compatible set with

```math
m\ge\sqrt x,\qquad L\le 2x^\delta,\qquad u=\log x_1\ge x^{\delta/12}.
```

The third inequality follows from $`u\ge x^{\delta/6}-1`$. Set $`v=x^{\delta/12}`$. Then $`v^2=x^{\delta/6}`$. Once $`v\ge2`$, $`v^2-v=v(v-1)\ge2`$, so $`v^2-1\ge v`$.

**The separate analytic theorem used here.** For a fixed modulus $`q`$ coprime to the fixed odd prime $`d`$, choose any positive integer $`J`$. For every sufficiently large $`z`$,

```math
|R_q(z)|\le1/(\log z)^J .
```

This is the [fixed-modulus estimate](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L214-L236). It has its own proof. We do not assume the much stronger power bound at $`x`$ that we are trying to obtain.

Take $`J=\lceil24/\delta\rceil`$. Apply this estimate twice with $`q=q_0`$ and $`q=1`$. Take the larger threshold, so both estimates apply at $`x_1`$. Each error then obeys

```math
|R_q(x_1)|\le u^{-J}\le(x^{\delta/12})^{-J}
 =x^{-\delta J/12}\le x^{-2}.
```

The last step uses $`\delta J\ge24`$. In the second step the direction reverses when taking reciprocals of positive quantities.

Here is the point of the two cutoffs. Let $`\delta=1/120`$. Then $`J=2880`$. If $`\log x=10^6`$, the logarithm of the error allowance at $`x`$ is $`-2880\log(10^6)`$, about $`-39{,}789`$. The logarithm of $`x^{-2}`$ is $`-2{,}000{,}000`$. At $`x`$ the first allowance is much too large. At $`x_1`$ the inequality just proved gets the smaller allowance. This compares the two formulas. It does not certify that this illustration is past every theorem’s threshold.

## 5. Now bound the original error at every large integer

Substitute $`m\ge\sqrt x,\ L\le2x^\delta`$ and the two error bounds:

```math
\begin{aligned}
 R_{q_0}(x)
 &\le\phi(2x^\delta)^6/\sqrt x+x^{-2}+2x^\delta x^{-2}\\
 &=64\phi\,x^{-1/2+6\delta}+x^{-2}+2x^{\delta-2}.
\end{aligned}
```

Let $`t=-1/2+6\delta`$. Since $`0<\delta<1/100`$, we have $`-1\le t<0`$. Subtract each other exponent from $`t`$. The differences are $`3/2+6\delta`$ and $`3/2+5\delta`$, both positive. For $`x\ge1`$ increasing the exponent can only increase the power. Thus both other powers are at most $`x^t`$, and

```math
R_{q_0}(x)\le(64\phi+1+2)x^t=(64\phi+3)x^t.
```

The existence theorem matters here. It supplies data for **every** sufficiently large integer. A construction working only at even integers would not justify applying this result to an arbitrary floor.

## 6. What changes between whole numbers?

Rounding $`Y=10.8`$ down to 10 includes the same prime powers. But the weights contain $`1/Y`$, and the centring term contains $`\log Y`$. Both change. It would be false to say the error stays constant between consecutive integers.

Let $`h=\lfloor Y\rfloor`$, the largest integer at most $`Y`$. For $`Y\ge2`$, we have $`Y-h<1`$ and $`h>Y-1\ge Y/2`$. The [variation estimate used at lines 159–168](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L159-L168) supplies

```math
|R_{q_0}(Y)-R_{q_0}(h)|\le13(Y-h)/h\le13/(Y/2)=26/Y.
```

The coefficient 13 comes from a separate bound on the centred sum. Rounding alone gives neither 13 nor 26.

For $`-1\le t\le0`$, the power decreases as its positive base grows. Therefore

```math
h^t\le(Y/2)^t=Y^t2^{-t}\le2Y^t,
```

since $`0\le-t\le1`$. Also $`1/Y=Y^{-1}\le Y^t`$. At a large enough $`Y`$ the integer result applies to $`h`$, giving

```math
\begin{aligned}
 R_{q_0}(Y)&\le R_{q_0}(h)+26/Y\\
 &\le(64\phi+3)2Y^t+26Y^t\\
 &=(128\phi+32)Y^t .
\end{aligned}
```

## 7. Removing the constant, and the exact promise we pass on

We are asked for any $`\varepsilon>0`$. Choose $`\delta=\min(1/200,\varepsilon/7)`$ back at the beginning. Then $`0<\delta<1/100`$ and $`7\delta\le\varepsilon`$. Put $`C=128\phi+32`$. Once $`Y\ge C^{1/\delta}`$, we have $`Y^\delta\ge C`$. We may have to go farther to satisfy the earlier thresholds. Taking their maximum is allowed.

```math
R_{q_0}(Y)\le C Y^t\le Y^\delta Y^t
 =Y^{-1/2+7\delta}\le Y^{-1/2+\varepsilon}.
```

This is the [formal real-cutoff conclusion](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L200-L235).

To see the link to the next chapter, suppose a proposed zero has real coordinate $`\sigma=0.62`$. Pick $`\beta=0.56`$ halfway between 0.50 and 0.62. Choose $`\varepsilon=\beta-1/2=0.06`$. Then $`-1/2+\varepsilon=-0.44=\beta-1`$. For any $`\sigma>1/2`$ the same midpoint choice works.

For **each** qualifying prime $`d`$ the bound holds for **all** $`Y`$ beyond a threshold which may depend on that prime. The next argument may therefore choose its prime after it knows which zero it is trying to exclude. It needs no universal threshold shared by all primes.

## 8. A shorter route by rounding up

This is an alternative to Section 6. Keep the whole-number estimate from Section 5. We only need an upper bound. That tells us which way to round.

Take $`Y=10.8`$ again. Round **up** to $`N=11`$. For the term with $`n=5`$ the change in the factor is

```math
(1/5-1/11)-(1/5-1/10.8)=1/10.8-1/11>0.
```

The two copies of $`1/5`$ disappear. The same calculation works for every old term. The newly allowed term at 11 contributes zero because $`1/11-1/11=0`$. The weights are nonnegative, so the sum can only stay the same or grow. A negative weight would reverse that comparison for its term.

Call the sum before either subtraction $`S(Y)`$. In general $`N`$ is the smallest whole number at least $`Y`$. So $`0\le N-Y<1`$. Write $`\phi=\varphi(q_0)`$. Subtract the formulas for the remainders. The constants cancel and the subtraction of the logarithms gives

```math
R(Y)-R(N)=S(Y)-S(N)+\frac{\log(N/Y)}{\phi}
 \le\frac{\log(N/Y)}{\phi}.
```

For $`z\ge1`$, the natural logarithm is the area under $`1/u`$ between 1 and z. The height is at most 1, so the area is at most the width $`z-1`$. Put $`z=N/Y`$. The width is $`(N-Y)/Y<1/Y`$. This proves

```math
R(Y)\le R(N)+1/(\phi Y).
```

The exponent $`t=-1/2+6\delta`$ is negative. A larger starting number gives a smaller power, so $`N^t\le Y^t`$. Also $`Y^{-1}\le Y^t`$ since $`Y\ge1`$ and $`t\ge-1`$. With $`C_0=64\phi+3`$, the whole-number estimate now gives

```math
R(Y)\le C_0 N^t+1/(\phi Y)\le (C_0+1/\phi)Y^t.
```

Use Section 7 with this new constant. We have proved the same upper bound.

## 9. Could we leave bigger gaps?

Try the fourth powers $`4^4=256`$ and $`5^4=625`$. They are 369 apart. A useful surprise is that upper bounds at **every sufficiently large fourth power** are enough. Here is the reasoning.

Take two cutoffs $`a<b`$ and suppose $`a\le x\le b`$. Give a the share $`p=(b-x)/(b-a)`$ and b the share $`s=(x-a)/(b-a)`$. The shares are nonnegative. Adding the numerators gives $`b-a`$, so $`p+s=1`$. Also

```math
pa+sb=\frac{ab-ax+bx-ab}{b-a}=x.
```

For $`x=400`$ between 256 and 625 the shares are $`225/369`$ and $`144/369`$.

Multiply the sum at any cutoff y by y. Its factor $`1/n-1/y`$ becomes $`y/n-1`$. If n has not been reached yet, use 0 instead of the negative answer. Write $`v_+`$ for the larger of v and 0.

For a fixed n the average of the two endpoint factors before replacing negatives is

```math
p(a/n-1)+s(b/n-1)=x/n-1.
```

Replacing negatives by 0 at the endpoints can only increase that average or leave it unchanged. Afterwards the average is also at least 0. So it is at least $`(x/n-1)_+`$. This works for all terms, even a new prime power between a and b. Multiply each comparison by its nonnegative weight and add. This gives $`xS(x)\le paS(a)+sbS(b)`$.

Put the subtractions back. The fixed constant cancels because $`pa+sb=x`$. The logarithms leave

```math
xR(x)\le paR(a)+sbR(b)+
 \frac{pa\log(a/x)+sb\log(b/x)}{\phi}.
```

For a ratio $`z<1`$ the positive area from z to 1 under $`1/u`$ is at least $`1-z`$. Taking its negative gives $`\log z\le z-1`$, agreeing with the rule above for ratios at least 1. Use the rule on both logarithms. The numerator of the last fraction is at most

```math
\frac{pa^2+sb^2-x^2}{x}=\frac{(x-a)(b-x)}{x}.
```

To check the equality, expand $`x^2=(pa+sb)^2`$. What remains upstairs is $`p(1-p)a^2+s(1-s)b^2-2psab=ps(b-a)^2`$. Substitute the two shares. Now divide the entire inequality by x. The shares of the two remainders are $`pa/x`$ and $`sb/x`$, which add to 1. The extra cost is at most

```math
\frac{(x-a)(b-x)}{\phi x^2}\le\frac{(b-a)^2}{4\phi x^2}.
```

The last inequality follows by expanding the nonnegative square of the difference between the two distances. Their sum is $`b-a`$.

Now take $`a=m^4,\ b=(m+1)^4`$ with $`m\ge4`$. Multiplication gives $`b-a=4m^3+6m^2+4m+1`$. Divide by $`m^3`$. The answer is at most $`4+6/4+4/16+1/64<6`$. Since $`m^4\le x`$, the gap is at most $`6x^{3/4}`$. Squaring it and dividing by $`4\phi x^2`$ gives at most $`9/(\phi\sqrt{x})`$.

Finally, $`m+1\le2m`$, so $`b\le16a`$. Both endpoints are at least $`x/16`$. Raising either endpoint to the negative power t gives at most $`16^{-t}x^t\le4x^t`$, since $`-t\le1/2`$. If both remainders satisfy the Section 5 bound there, their weighted average is at most $`4C_0 x^t`$. The extra cost is at most $`(9/\phi)x^t`$ because $`t\ge-1/2`$. Apply Section 7 with $`4C_0+9/\phi`$.

This explains how to fill the gaps. It gives no estimate at the fourth powers themselves. We still need the earlier mathematics for those. [Read the paper calculation and an example where a negative weight breaks it](RH-INPUT-A-FOURTH-POWERS-20261228.md).

[Next, why that excludes zeros](school-24-25.md) · [Original derivation](milestone-02-prime-remainders.md) · [Original criterion](one-sided-zero-criterion.md)
