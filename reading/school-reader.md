# Why the zeros have to line up

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

*A guided reading of the Alpöge–Claude argument for the Riemann hypothesis*

Imagine I give you a rule for a list of numbers. You check the first thousand entries and they all obey it. How many more would you need to check to be certain that the rule never breaks?

If the list goes on forever, checking more entries cannot, by itself, settle the question. A different kind of argument has to show that **even one exception, wherever it occurs, would force something impossible**. The aim of this book is to show exactly what an exception would force.

This is a teaching draft. It starts with fractions, factors and a graph. The reasoning later uses mathematics far beyond school. You will find worked deductions and places where the text still calls on a theorem without teaching its proof. Those places are marked. The no-skipped-step edition is still in progress.

## Read in order

| Lesson | Question to answer before you move on |
|---|---|
| **1. This page** | What does a zero have to do with prime numbers? |
| [2. The construction, Steps 02–20](school-02-20.md) | How can divisibility and ordinary length restrict the same objects? |
| [3. The volume comparison, Steps 21–22](school-21-22.md) | Why do two bounds on the very same collection force a limit on the error? |
| [4. The two cutoffs, Step 23](school-23.md) | How can an estimate at a gigantic number give information at a smaller one? |
| [5. The zeros, Steps 24–25](school-24-25.md) | How would a zero away from the centre line contradict the estimate? |
| [6. Check your reasoning](school-checks.md) | Can you spot the places where a tempting shortcut would fail? |
| [Inside Step 22. Separation](school-separation.md) | Why must one of the tests detect a nonzero function? |
| [Inside Step 23. The constant](school-centring.md) | Why does the prime sum need this exact subtraction? |
| [Behind separation. The return trip](school-reflection.md) | Why does reflecting this function give the symmetry we need? |
| [How many independent forms?](school-independent.md) | How can we count directions we still need? |
| [One list for both bounds](school-inequality.md) | Why do the same arrows meet the length and arithmetic tests? |
| [One set of data and input A](school-datum.md) | Can the choices work together at every large cutoff? |
| [Behind the count](school-defect.md) | Why does so much length survive both projections? |
| [How to read the error proofs](school-error-key.md) | What stays fixed, and do we qualify for the counting theorem? |
| [Total squared error](school-pairs.md) | Where does the error bound in the first calculation come from? |
| [Mixing the errors](school-weighted.md) | Why do the selected weights work, and why divide by this number? |
| [One label and lattice](school-pair-count.md) | How many pairs can be counted together, and can we improve the bound? |
| [The lattice average](school-class-average.md) | Why does averaging over translated classes work, and where does the large divisor come from? |

For the exact source chain, use the [mathematical contents](route.md), [remaining dependencies](school-dependencies.md) and [original guide](../white-paper.md). The numbers 26 to 29 label supporting arguments inside other steps. They do not come after the conclusion.

## 1. Start with a question about whole numbers

A prime is a whole number greater than one whose only positive whole-number divisors are one and itself. The primes below 20 are 2, 3, 5, 7, 11, 13, 17 and 19. There are eight. The gaps are not even. Between 2 and 3 the gap is one. Between 7 and 11 it is four.

Why look for a pattern when we can just make a list? Because a list ending at 20 answers a question about 20. We want to control how far a count can wander from its expected size as the stopping point grows, with no last stopping point. A **cutoff** is simply the number where you stop.

Every whole number greater than one is a product of primes in just one way, apart from order. For example $`60=6\cdot10=(2\cdot3)(2\cdot5)=2^2\cdot3\cdot5`$.

Why can we rely on uniqueness? First split a nonprime number into smaller factors. Every chain of splits ends because the positive whole numbers strictly decrease along each branch. To compare two prime lists for the same product we need one fact: a prime dividing a product divides at least one factor.

Here is a proof of that fact. Suppose the prime $`p`$ does not divide $`a`$. Consider all positive numbers of the form $`up+va`$, allowing the whole-number multipliers $`u,v`$ to be negative. There is at least one, namely $`p`$. Let $`g`$ be the smallest. Divide $`p`$ by $`g`$ with remainder. The remainder is another combination of $`p,a`$ and is less than $`g`$, so it must be zero. Otherwise it would be a smaller positive combination. Repeat with $`a`$. Thus $`g`$ divides both. The only possible common positive divisor is 1 because $`p`$ is prime and does not divide $`a`$. We have $`up+va=1`$ for some $`u,v`$. Multiply by $`b`$. If $`p`$ divides $`ab`$, both terms in $`upb+vab=b`$ are divisible by $`p`$, so $`p`$ divides $`b`$.

A prime in the first list must therefore occur in the second. Cancel the same prime on both sides and repeat until the lists are empty. That gives uniqueness. This little argument is why the next multiplication does not lose or double-count a single whole number.

## 2. One sum and one product tell the same story

Take the reciprocal squares

```math
1+\frac14+\frac19+\frac1{16}+\frac1{25}+\cdots .
```

The first three terms give $`36/36+9/36+4/36=49/36`$. More terms make the sum larger. Could the sum grow forever without a ceiling? For $`n\ge2`$,

```math
\frac1{n^2}\le\frac1{n(n-1)}=\frac1{n-1}-\frac1n.
```

The differences sum from $`n=2`$ to $`N`$ to give $`1-1/N`$, because every middle fraction cancels. With the first 1 put back, every partial sum is below 2. The real-number completeness principle says an increasing sequence bounded above approaches a finite limit. We call this one $`\zeta(2)`$, read “zeta of two.”

Now multiply just these two brackets:

```math
(1+1/4+1/16+1/64+\cdots)(1+1/9+1/81+\cdots).
```

Choosing $`1/16`$ in one bracket and $`1/9`$ in the other produces $`1/144=1/12^2`$. Every term is the reciprocal square of a number $`2^i3^j`$, and each occurs once. The first bracket sums to $`4/3`$: if its sum is $`S`$, then $`S/4`$ is everything after the first 1, so $`S-S/4=1`$. The second similarly gives $`9/8`$. Their product is $`3/2`$.

Add a bracket for 5, then 7, and continue through the primes. At any finite stage you have exactly the numbers built from the primes included. After you have included all primes through $`M`$, the product has every term through $`1/M^2`$. Its excess over that partial sum is nonnegative, and it never exceeds the whole infinite sum. The gap still left is at most $`\sum_{n>M}1/n^2\le1/M`$. This tends to zero. That proves the identity at 2.

For a real exponent $`s>1`$, replace each 2 in the **exponent** by $`s`$. To see convergence, collect the terms from $`2^j`$ through $`2^{j+1}-1`$. There are $`2^j`$ of them, each at most $`2^{-js}`$. Their total is at most $`2^{j(1-s)}`$. The ratio $`2^{1-s}`$ is less than one, so these group bounds sum to a finite number. The same prime expansion gives

```math
\zeta(s)=\sum_{n=1}^{\infty}n^{-s}
          =\prod_{p\ {\rm prime}}\frac1{1-p^{-s}} .
```

The large sigma means add. The large pi means multiply. The right-hand side is called the **Euler product**. Prime numbers were there all along, hidden inside the sum.

## 3. From a number line to a plane

The square of any ordinary real number is nonnegative. Introduce a number $`i`$ with $`i^2=-1`$. An expression such as $`3+2i`$ is represented by a point three units right and two units up. Addition works coordinate by coordinate. For multiplication, open the brackets and use $`i^2=-1`$. For instance

```math
(3+2i)(3-2i)=9-6i+6i-4i^2=13.
```

Changing the sign of the vertical coordinate gives the **complex conjugate**. The distance from zero is the square root of the product with the conjugate, here $`\sqrt{13}`$.

Write $`s=\sigma+it`$. The horizontal coordinate $`\sigma`$ is the real part, and the vertical coordinate $`t`$ is the imaginary part. For positive $`n`$ and natural logarithm $`\log`$,

```math
n^{-s}=n^{-\sigma}\big(\cos(t\log n)-i\sin(t\log n)\big).
```

The bracket is a unit arrow because $`\cos^2 v+\sin^2 v=1`$. This is the complex-exponential rule, which we use here as the definition for positive bases. The power $`n^{-\sigma}`$ sets the length, and $`t`$ changes the direction. When $`\sigma>1`$ the sum of those lengths is finite by the grouping calculation. Absolute convergence permits the same rearrangement by prime factors. For complex numbers the size of an omitted sum is at most the sum of the omitted lengths.

A **zero** means the *output* is zero. At the input $`s`$, both the horizontal and vertical parts of $`\zeta(s)`$ must vanish. A zero of an ordinary polynomial such as $`z^2+1`$ works the same way: at $`z=i`$ the output is $`-1+1=0`$. That example is not a zeta zero.

## 4. Why the fraction sum cannot just be used everywhere

At $`s=1`$ the series becomes $`1+1/2+1/3+\cdots`$. The block from $`2^j`$ through $`2^{j+1}-1`$ contains $`2^j`$ terms, each at least $`1/2^{j+1}`$. Every block adds at least a half. There is no finite sum. At the real input $`1/2`$ the terms are even larger. So the naive recipe fails precisely where we would like to ask a question.

A simpler example explains how a function can outlive one formula for it. The finite sum $`1+z+\cdots+z^N`$, multiplied by $`1-z`$, equals $`1-z^{N+1}`$. If $`|z|<1`$, the last power tends to zero and the infinite sum equals $`1/(1-z)`$. At $`z=2`$ the infinite sum diverges, but the fraction still defines a value, $`-1`$. We have extended the **function**. We have not added the divergent series and got $`-1`$.

Zeta also has an extension. To see a piece of it, for real $`s>1`$ subtract twice the even terms from its sum. The even terms add to $`2^{-s}\zeta(s)`$ because every even number is $`2k`$. Therefore

```math
1-2^{-s}+3^{-s}-4^{-s}+\cdots=(1-2^{1-s})\zeta(s).
```

For real $`s>0`$ the terms decrease to zero, so the alternating sum converges. Its even partial sums increase and its odd partial sums decrease, with the gap tending to zero. Dividing by $`1-2^{1-s}`$ gives a formula that continues through the positive real interval below one. This calculation motivates the extension. The existence and uniqueness of the full complex continuation, removal of apparent singularities of particular formulas, and its pole at 1 require complex analysis. They are still imported here. [Formal statement and background](../chapters/01-what-was-proved.md).

## 5. The exact claim

Zeta has known zeros at $`-2,-4,-6,\ldots`$, called the trivial zeros. The input 1 is a pole, a point where the function blows up. Excluding these, the Riemann hypothesis says that **every zero has horizontal coordinate exactly one half**. One must explain why there are no exceptions anywhere, including at heights no one has calculated.

A symmetry of zeta relates nontrivial zeros at $`s`$ and $`1-s`$. The point $`0.4+2i`$ would be partnered with $`0.6-2i`$. Those are hypothetical coordinates. Symmetry by itself is fully compatible with a pair like that. If we can rule out every zero to the right of $`1/2`$, then a zero on the left would force a forbidden partner on the right. That is why so much of the proof works on just one side. The final lesson gives the conditions of the symmetry and examines the exceptional points separately.

## 6. Why count prime powers with logarithms?

A logarithm answers an exponent question. For example, $`2^3=8`$ says the base-two logarithm of 8 is 3. In the proof $`\log`$ uses base $`e`$, approximately 2.71828. Its crucial rule is $`\log(ab)=\log a+\log b`$, since multiplying powers adds their exponents. From $`12=2^2\cdot3`$ we get $`\log12=2\log2+\log3`$.

Define $`\Lambda(n)`$ to be $`\log p`$ if $`n=p^k`$ for a prime $`p`$ and a positive whole $`k`$, and zero otherwise. The divisors of 12 are 1, 2, 3, 4, 6 and 12. Only 2, 3 and 4 count. They contribute $`\log2+\log3+\log2=\log12`$. In general, a prime occurring $`k`$ times in $`n`$ contributes through its powers $`p,\ldots,p^k`$. Thus

```math
\sum_{a\mid n}\Lambda(a)=\log n.
```

There is a reason the very same weights appear near a zero. A derivative measures change per unit of input. For instance, for $`v(s)=s^2`$, the average change across a step $`h\ne0`$ is $`((s+h)^2-s^2)/h=2s+h`$. As $`h`$ tends to zero this approaches $`2s`$, written $`v'(s)`$.

Use the differentiation rules $`(\log v)'=v'/v`$ and $`(p^{-s})'=-(\log p)p^{-s}`$ for real $`s>1`$. Applying them to a single prime’s factor gives

```math
-\frac{d}{ds}\log\frac1{1-p^{-s}}
 =\frac{(\log p)p^{-s}}{1-p^{-s}}
 =(\log p)(p^{-s}+p^{-2s}+\cdots).
```

The geometric series gives the last line. Summing over primes, each $`p^k`$ appears exactly once. We have

```math
-\zeta'(s)/\zeta(s)=\sum_{n\ge1}\Lambda(n)n^{-s}.
```

This use of differentiation under an infinite sum needs convergence control. On any region $`\operatorname{Re}s\ge1+\eta`$ with $`\eta>0`$, the absolute derivative terms grouped from $`2^j`$ through $`2^{j+1}-1`$ are bounded by $`(j+1)\log2\,2^{-j\eta}`$. This follows from $`\Lambda(n)\le\log n`$ and the earlier group bound. Their sum converges because a geometric decay beats the linear factor. The theorem allowing termwise differentiation under these conditions is an analytic input. The sum formula is used in this convergent region, not evaluated directly at a zero.

To understand the later move, try a function $`v(s)=(s-3)^2`$. Its derivative divided by itself equals $`2/(s-3)`$ away from 3. The original zero became a blow-up, and the 2 records how many times the factor occurred. This is how a prime-counting expression can carry information about zeros when its function is continued.

## 7. The precise count in this proof

Instead of all prime powers equally, keep only those with remainder 1 on division by a chosen positive integer $`q`$. For an odd prime $`d`$ coprime to $`q`$, give a number a second label: 0 if divisible by $`d`$, 1 if its remainder is a nonzero square modulo $`d`$, and $`-1`$ otherwise. This is the Legendre symbol $`\chi_d(n)`$. Multiply the prime-power weight by $`1-\chi_d(n)`$. The three possible multipliers are 1, 0 and 2.

For practice take $`q=8,d=7`$, a small example of the counting rule, outside the special large-modulus construction. The nonzero square remainders modulo 7 are $`1,2,4`$. Check by squaring 1 through 6 and removing multiples of 7. At cutoff 20 the numbers leaving remainder 1 modulo 8 are 1, 9 and 17.

| Number | First weight | Remainder modulo 7 | Multiplier | Result |
|---|---|---|---|---|
| 1 | zero | 1 | 0 | zero |
| 9 | $`\log3`$ | 2 | 0 | zero |
| 17 | $`\log17`$ | 3 | 2 | $`2\log17`$ |

Call the resulting weights $`\lambda_{q,d}(n)`$. Finally multiply each by $`1/n-1/z`$ for cutoff $`z`$. At 20 the weighted total is $`2\log17(1/17-1/20)=3\log17/170`$. At exactly 17 the term is zero. It enters gently as $`z`$ moves beyond 17.

Now subtract the expected part:

```math
R_{q,d}(z)=\sum_{1\le n\le z}\lambda_{q,d}(n)(1/n-1/z)
              -\frac{\log z}{\varphi(q)}-c_{q,d}.
```

The number $`\varphi(q)`$ counts the remainders coprime to $`q`$. For 8 these are 1, 3, 5 and 7, so $`\varphi(8)=4`$. Our worked total is only the sum before the two subtractions. The constant is fixed by the regular part of an analytic function, explained in the [last lesson](school-24-25.md). It cannot be chosen separately at each cutoff.

**Step 01 uses an external estimate.** Holding the modulus and auxiliary prime fixed, for any positive integer $`J`$ the absolute error becomes at most $`1/(\log z)^J`$ for all sufficiently large $`z`$. [The technical theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L214-L236) needs a proof of the prime number theorem with a suitable error term. This lesson does not yet derive it. The target later is a much stronger *one-sided* bound, roughly one over the square root of the cutoff with an arbitrarily small loss in the exponent.

## 8. What to watch for next

Imagine a collection of arrows that must occupy a certain volume. Shortening the arrows limits the largest volume they can occupy. At the same time, requiring their coordinates to fit a grid can prevent a nonzero volume from becoming arbitrarily small. The construction turns the unknown signed prime error into part of the length estimate. That is how a counting problem gets converted into a question about geometry.

As you read, keep asking three questions. Which arrows are short? How many truly different directions do they cover? How small can the volume of those very arrows be? Those are the jobs of A, B and C.

[Continue to the construction](school-02-20.md)

### Provenance

Levent Alpöge released the original formal proof developed with Claude. This teaching draft follows the [pinned shorter rewrite](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207), the Studio’s existing manuscript and its cited sources. The [external verification record](https://math.mit.edu/~drew/shortgrh/) concerns the formal proof. The [Studio replay](../replay/README.md) concerns a compact export. Neither certifies this prose. [Waterloo’s guides](https://math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) and the [Studio’s source list](../SOURCES.md) offer other routes into the mathematics.
