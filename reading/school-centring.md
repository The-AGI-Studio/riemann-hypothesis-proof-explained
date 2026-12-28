# Why subtract exactly this number?

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[The two cutoffs](school-23.md) · [The paper calculation](input-a-centring-20261228.md)

Imagine an instrument that reads 1 when it should read 0. Taking a million measurements will not fix that offset. Our prime sum has an offset too. We need to explain why the number subtracted in the paper is exactly right.

Two questions are different. How close is the count to its prediction at a very large checkpoint? And how does that help us at an earlier checkpoint? We handle the first question here and show the extra inequality needed for the second.

## 1. The points assigned to whole numbers

A prime is a whole number greater than 1 with no positive divisors except 1 and itself. Give a power of a prime p a score of $`\log p`$. Give all other whole numbers zero. Thus 2, 4, 8 and 16 receive the same score, $`\log 2`$. The number 6 receives zero because it has two different prime factors. The symbol for this scoring rule is $`\Lambda(n)`$.

Keep only numbers leaving remainder 1 on division by q. When $`q=1`$, this means keep everything, because every number differs from 1 by a multiple of 1. Our other q is 18,480. Let h count the allowed remainder classes relatively prime to q. At 1 this count is 1. At 18,480 it is 3,840, as in the opening calculation of the paper.

Fix a second prime d. For the paper it must leave remainder 9,239 on division by 18,480. Now look at the remainder of n on division by d. Use this multiplier.

| Remainder | Multiplier |
|---|---:|
| Zero | 1 |
| The nonzero remainder of a square | 0 |
| Any remaining nonzero remainder | 2 |

For practice take $`d=7`$, just to see the rule. The squares of 1 through 6 are 1, 4, 9, 16, 25 and 36. Subtract multiples of 7. The remainders are 1, 4, 2, 2, 4 and 1. So 1, 2 and 4 give multiplier zero. The other three, 3, 5 and 6, give multiplier two. The multiples of 7 get multiplier one. Seven is a classroom example and does not satisfy the paper's prime condition.

Why is the split equal for any odd prime? If two squares have the same remainder, their difference is divisible by d. Factor that difference as $`(a-b)(a+b)`$. A prime dividing a product divides at least one factor. Hence the two numbers are equal or opposite modulo d. A nonzero remainder cannot be its own opposite because d is odd. This groups the nonzero remainders into pairs. Each pair produces exactly one square remainder.

## 2. What the classical theorem supplies

Call the final score $`\lambda_q(n)`$. Let $`A(t)`$ be the total score for numbers from 1 through t. For instance, with the practice example at $`q=1,d=7,t=7`$, numbers 2 and 4 have multiplier zero, 6 is not a prime power and 1 earns nothing. The score is $`2\log 3+2\log 5+\log 7`$.

**Imported fact.** A theorem on primes in arithmetic progressions tells us how the basic scores are distributed among the classes relatively prime to a fixed modulus. Through a large t, each such class modulo $`qd`$ has main term $`t/[h(d-1)]`$. The theorem also bounds the error. This is a deep result whose proof is still needed for a fully self-contained book.

We use that q and d have no common prime factor. A standard result called the Chinese remainder theorem says that the two conditions, remainder 1 modulo q and a chosen remainder modulo d, then specify one class modulo $`qd`$. To see why, list $`1,1+q,\ldots,1+(d-1)q`$. Two different entries cannot have the same remainder modulo d. Their difference would be a multiple of d of the form $`kq`$ with $`0<k<d`$, which is impossible. The d different remainders cover every possibility. Adding $`qd`$ starts the pattern again.

There are $`(d-1)/2`$ classes that count twice. The others among the nonzero remainders count zero times. Their combined main term is

```math
\frac{d-1}{2}\times2\times\frac{t}{h(d-1)}=\frac{t}{h}.
```

Multiples of d must still be counted separately. If a prime power is divisible by d, it is a power of d itself. If $`d^k\le t`$, taking logs gives $`k\log d\le\log t`$. Thus at most $`\log t/\log d`$ powers contribute at most $`\log d`$ each. Their total is at most $`\log t`$.

Define the signed count error $`E(t)=A(t)-t/h`$. For each positive whole number K, the theorem above and the calculation of the separate powers give a constant C for which

```math
|E(t)|\le C\,t/(\log t)^K
```

once t is sufficiently large. Here is why the separate powers fit. The series for $`e^u`$ at positive u includes the term $`u^{K+1}/(K+1)!`$, and all its terms are positive. The exclamation mark in a factorial means multiply the whole numbers from 1 through the indicated number. Put $`u=\log t`$. Then $`t\ge(\log t)^{K+1}/(K+1)!`$. Rearranging gives $`\log t\le(K+1)!\,t/(\log t)^K`$. So we can increase C to include the powers. The series for the exponential is a prerequisite here.

## 3. Turn the weighted score into an area

Our weighted score $`U(y)`$ gives the score at n a second multiplier, $`1/n-1/y`$, for $`n\le y`$. That difference is the area under the curve $`1/t^2`$ between n and y. In calculus we write

```math
\int_n^y \frac{dt}{t^2}=\frac1n-\frac1y.
```

You can check it without starting from a derivative. Between two positive points a and b, the curve decreases from $`1/a^2`$ to $`1/b^2`$. The rectangle of height $`1/(ab)`$ sits between those two heights. Its area is

```math
(b-a)/(ab)=1/a-1/b.
```

Split the interval from n to y into equal short pieces. Add these intermediate rectangle areas. All the interior fractions cancel. The difference between the sums using the left and right heights is the common width times $`1/n^2-1/y^2`$, which tends to zero when the width shrinks. Both sums therefore approach $`1/n-1/y`$.

At position t, which scores are contributing area? Exactly the ones whose number n has already been reached. Their total is $`A(t)`$. Thus

```math
U(y)=\int_1^y A(t)t^{-2}dt.
```

For example, give 2 a score of 3, give 4 a score of 5, all others zero, and stop at 6. Directly the answer is $`3(1/2-1/6)+5(1/4-1/6)=17/12`$. Adding by intervals instead gives $`3(1/2-1/4)+8(1/4-1/6)=9/12+8/12=17/12`$.

Replace $`A(t)`$ by $`t/h+E(t)`$. In the first part one t cancels with one of the two factors of t below it. The area under $`1/t`$ from 1 to y is $`\log y`$. We get

```math
U(y)-\frac{\log y}{h}=\int_1^y \frac{E(t)}{t^2}dt .
```

The right side is signed area. A piece below zero is subtracted.

## 4. Why there is one correct offset

Use $`K=2`$. Far enough along the line the size of $`E(t)/t^2`$ is at most $`C/[t(\log t)^2]`$. With $`u=\log t`$, the calculus substitution rule gives $`du=dt/t`$. The area of this bound from y onwards is $`C\int_{\log y}^\infty du/u^2=C/\log y`$, by the rectangle calculation just made. It tends to zero. The initial finite interval gives finite area because there are only finitely many score changes. So even the sum of the absolute areas is finite.

Let c be the entire signed area from 1 onwards. The area up to y minus the entire area is the **negative** of what is left. For instance, if the full area is 12 and we have accumulated 9, the remainder after subtraction is $`9-12=-3`$. Therefore

```math
U(y)-\frac{\log y}{h}-c=-\int_y^\infty E(t)t^{-2}dt.
```

Subtracting one more than c would leave an error approaching $`-1`$ instead of zero.

## 5. Check that the paper subtracts this very number

The paper names its constant using a different formula. We must match it. Start with a number $`s>1`$ and give the score at n a weight $`1/n^s`$. Call the sum of those weighted scores $`D(s)`$.

The power rule for areas gives $`\int_n^\infty s t^{-s-1}dt=n^{-s}`$. It follows by differentiating $`-t^{-s}`$ and using the fact that $`t^{-s}`$ tends to zero. The rule for exchanging a sum of nonnegative areas with an integral lets us count by t again. Then

```math
D(s)=s\int_1^\infty A(t)t^{-s-1}dt
 =\frac{s}{h(s-1)}+s\int_1^\infty E(t)t^{-s-1}dt.
```

The first term comes from $`t/h`$. Cancelling a t leaves the area under $`t^{-s}`$ from 1 onwards. It is $`1/(s-1)`$ because $`t^{1-s}/(1-s)`$ has derivative $`t^{-s}`$ and tends to zero.

**Imported facts.** The paper also counts by using characters, rules that turn multiplication into multiplication of their values. Averaging these rules selects the remainder class 1. The prime product formula turns each resulting series into a ratio of the derivative of a function L to that function, with a minus sign. The derivative measures the rate of change. The detailed paper calculation identifies the functions, why there is exactly one exceptional term and why the adjusted ratios are continuous near 1. Those character and calculus theorems need separate lessons.

Here is the bookkeeping we must check even when we use those results. Write H for the sum of the adjusted differences of ratios. The exceptional term adds $`1/(s-1)`$. The second calculation gives $`D(s)=[H+1/(s-1)]/h`$. Subtract $`s/[h(s-1)]`$ from both calculations. Since $`(1-s)/(s-1)=-1`$, the result is

```math
\frac{H-1}{h}=s\int_1^\infty E(t)t^{-s-1}dt .
```

The paper calls the left side $`G_q(s)`$.

Why does the right side approach c as s approaches 1 from above? Compared with the area defining c, each piece has acquired the multiplier $`s t^{1-s}`$. On a fixed interval from 1 to T this multiplier stays between $`T^{1-s}`$ and s. Both approach 1. Beyond T, for $`1<s\le2`$, the multiplier is between 0 and 2. The error there is at most three times the absolute area beyond T, by adding the old size and the new size. First make that tail tiny by choosing T large. Then choose s sufficiently near 1 for the finite interval. This controls the whole difference. By continuity the paper's value $`G_q(1)`$ equals c exactly.

## 6. Use the large checkpoint twice

We want the error below $`1/x^2`$ for both q values at the same later checkpoint $`x_1`$. The construction supplies a small positive number $`\delta`$ and the inequality $`\log x_1\ge x^{\delta/12}`$. This $`\delta`$ is a tolerance in the prime estimate. The previous lesson used the same letter for an approximation error.

1. Pick a whole number $`J\ge24/\delta`$. Ask for the counting bound with $`K=J+2`$.
2. Substitute $`u=\log t`$ again. The absolute area left after y is at most $`C/[(J+1)(\log y)^{J+1}]`$. This uses the same power rule with exponent $`J+2`$.
3. Once $`\log y\ge C/(J+1)`$, one power of $`\log y`$ covers that constant. We have at most $`1/(\log y)^J`$.
4. The starting points for this estimate might differ for the two q values. Use the larger starting point. Eventually $`x_1`$ passes both.
5. Use $`\log x_1\ge x^{\delta/12}`$. Raising both sides to the positive power J keeps the order. Taking reciprocals reverses it. Thus each error has size at most $`x^{-J\delta/12}`$. Since $`J\delta/12\ge24/12=2`$, this is at most $`1/x^2`$ for $`x\ge1`$.

For example if $`\delta=1/120`$, take $`J=2880`$. Then $`J\delta/12=2880/(120\times12)=2`$. The example checks the exponent, not the size at which the theorem first becomes valid.

**Where the argument stops.** We have controlled the two errors far out on the number line, assuming the classical counting theorem and the checkpoint size. The [earlier lesson on the two cutoffs](school-23.md) uses a separate geometric inequality to carry the information back to x. That inequality is still needed. A small error much later does not by itself tell us the error now.

[Read the derivation and its classical inputs](input-a-centring-20261228.md) · [Return to the beginning](school-reader.md)
