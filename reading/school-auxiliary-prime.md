# How one prime can prevent cancellation

[Reading guide](README.md) · [25 steps](route.md) · [Evidence and limits](evidence.md)

[Back to Step 24](school-24-25.md) · A closer look at the auxiliary-prime argument

Suppose one column of numbers has a 3 in a particular row. We subtract a second column and see a zero in that row. Can we conclude the 3 never existed? No. The other column might also have contained a 3. In the zero argument the first column counts orders of zeros of ordinary character functions. The second counts orders for their twists. A **twist** multiplies each coefficient by an extra pattern of signs and zeros depending on a prime $`d`$.

We need one prime for which *every* second-column entry we might need vanishes throughout a specified region. Getting a good prime for each entry separately would not be enough. For two entries, one prime could fix only the first and another only the second.

The [technical proof, section 3](one-sided-zero-criterion.md) makes the following argument. This lesson expands its logic and estimates. It still takes the theorems named below as mathematical inputs.

## 1. Count the primes that could spoil the argument

Fix a modulus $`q`$ divisible by 8, a class $`a_0`$ coprime to $`q`$ and equal to 7 modulo 8, a height $`H\ge0`$ and a horizontal boundary $`\beta>1/2`$. Take $`1/2<\beta<1`$ for now. If the requested boundary is farther right, success for this larger region also gives success in the smaller requested region.

Put $`\delta=(\beta-1/2)/9`$. This is a new positive number for this argument. For one fixed character, call a prime in the class bad when the twisted function has a zero with real part at least $`1/2+9\delta`$ and imaginary part between $`-H`$ and $`H`$.

Imagine 100 applicants. If every unsuitable applicant used more than 10 units of a measured quantity and the total used by all applicants were at most 70, at most six could be unsuitable. Seven would already cost more than 70. The proof constructs such a nonnegative quantity for the twists and bounds its total.

## 2. How to measure the cost

A weighted sum can test a sequence at different scales. Use the two weights $`w_0(t)=e^{-\pi t^2}`$ and $`w_1(t)=t e^{-\pi t^2}`$. Choose $`j=0`$ or 1 to match whether the character is even or odd. These weights shrink rapidly as $`t`$ increases. For a sequence with $`|c_n|\le1`$ define

```math
\theta_c(u)=\sqrt u\sum_{n\ge1}c_n w_j(nu).
```

Small $`u`$ allows many terms to matter. Big $`u`$ suppresses even early terms.

Use a second sequence $`\mu(n)c_n`$. The Möbius function $`\mu`$ is zero if a prime square divides $`n`$, otherwise $`(-1)^k`$ for $`k`$ distinct prime factors. For example $`\mu(1)=1,\mu(6)=1,\mu(12)=0`$. Why this choice? Expanding $`\prod_p(1-\eta(p)p^{-s})`$ allows each prime at most once and gives a minus sign for each prime selected. The coefficients are exactly $`\mu(n)\eta(n)`$. For a character $`\eta`$ this product is the reciprocal of its $`L`$-function in the region of absolute convergence.

Add the two magnitudes and integrate from $`1/T`$ upwards, with $`T\ge1`$:

```math
J(c,T)=\int_{1/T}^\infty (|\theta_c(u)|+|\theta_{\mu c}(u)|)\,\frac{du}{u}.
```

An integral adds thin strips of area. Here each strip has multiplier $`1/u`$, so the intervals from 1 to 2 and from 2 to 4 have equal weight on a constant function. The important point for counting is that $`J\ge0`$.

## 3. Why a zero is expensive

Here is the mechanism. A number times its reciprocal should give one. If a truncated version of the reciprocal still gives nearly one after multiplication, the number cannot be zero. The analytic proof uses a weighted version of this observation.

For a primitive nonprincipal character $`\eta`$ of conductor $`k\le T^2`$, the two Mellin integrals are

```math
\int_0^\infty\theta_\eta(u)u^{s-1/2}\,\frac{du}{u}=\gamma_j(s)L(s,\eta),
 \qquad
 \int_0^\infty\theta_{\mu\eta}(u)u^{s-1/2}\,\frac{du}{u}=\frac{\gamma_j(s)}{L(s,\eta)}.
```

To check the common factor, the $`\sqrt u`$ cancels $`u^{-1/2}`$. For the $`n`$th term set $`t=nu`$. Then $`u^s=t^s n^{-s}`$ and $`du/u=dt/t`$. The remaining integral $`\gamma_j(s)=\int_0^\infty w_j(t)t^s\,dt/t`$ is the same for every $`n`$. Termwise integration is justified initially where $`\operatorname{Re}s>1`$. The second identity is **not** used at a zero.

Truncate the second integral at $`1/T`$, calling the remaining finite-valued function $`M_T(s)`$. Form

```math
P_T(s)=\gamma_j(s)L(s,\eta)M_T(s)-\gamma_j(s)^2 .
```

We want a contradiction if there is a zero and $`J(\eta,T)\le T^{2\delta}`$.

* On the line with real part 2, the omitted part is at most a constant times $`1/T`$. Indeed $`|w_j(t)|\le C e^{-t}`$ for $`t\ge0`$ with a fixed constant $`C`$. Summing the geometric series gives $`|\theta_{\mu\eta}(u)|\le C\sqrt u/(e^u-1)\le C/\sqrt u`$. Multiplication by $`u^{3/2}du/u`$ leaves $`C\,du`$. The omitted interval has length $`1/T`$. The other factor is bounded there, so $`|P_T|\le C'/T`$ with another constant.
* On the line with real part $`1/2`$, $`|M_T|\le J`$. The primitive theta transformation $`|\theta_\eta(u)|=|\theta_\eta(1/(ku))|`$ lets us split the first integral at $`1/\sqrt k`$ and reflect its lower interval into its upper interval. Since $`1/\sqrt k\ge1/T`$, the result has magnitude at most $`2J`$. Thus $`|P_T|\le2J^2+|\gamma_j|^2`$, bounded by a constant times $`T^{4\delta}`$. The transformation uses Poisson summation and a finite Fourier sum. Those theorems, the analytic extension of the first integral and the bounds for the gamma factor are imports here.

The three-lines theorem interpolates bounds for a bounded holomorphic function on a strip. Its right-boundary weight at real coordinate $`\sigma`$ is $`\omega=(\sigma-1/2)/(2-1/2)`$. If $`\sigma\ge1/2+9\delta`$, this is at least $`6\delta`$. The exponent of $`T`$ in the resulting bound is

```math
(1-\omega)4\delta-\omega\le4\delta-\omega\le-2\delta.
```

The technical chapter checks the bounded-strip hypotheses. Thus the error goes to zero uniformly in the relevant rectangle. But at a zero $`P_T=-\gamma_j^2`$. The Euler product excludes zeros to the right of 1. On the remaining closed, bounded rectangle the continuous nonzero gamma factor has a positive minimum in magnitude, even taking the smaller minimum of both parities. For sufficiently large $`T`$ this contradicts the small error. Every bad prime under consideration must therefore have $`J>T^{2\delta}`$.

## 4. Why they cannot all be expensive

Write $`n_o`$ for the odd part left after removing factors of 2 from $`n`$. For a fixed sequence $`|b_n|\le1`$, take $`c_v(n)=b_n(-v/n_o)`$, where the parentheses denote the Jacobi symbol, the product of the prime symbols with multiplicity. Let $`v`$ range over all integers from 1 to $`\lfloor T^2\rfloor`$. This includes many more candidates than just the desired primes. All the costs are nonnegative, so that gives a safe upper bound.

Expand the square of the absolute value of the sum defining $`\theta`$. Each pair $`n,m`$ contributes a product of weights multiplied by a character sum in $`v`$ with odd denominator $`h=(nm)_o`$. The two cases have to be counted differently.

1. When $`h`$ is a square, bound the character sum by $`T^2`$, one per possible $`v`$. Use $`|w_j(t)|\le C_\delta t^{-1/2-\delta}`$. Multiplying both weights by the factor $`u`$ from squaring $`\sqrt u`$ leaves a bound by a constant times $`T^2 u^{-2\delta}(nm)^{-1/2-\delta}`$. To sum these pairs, either $`nm`$ or $`2nm`$ is a square. For $`e=1`$ or 2 accordingly, write $`en=AB^2,\ m=AC^2`$, with $`A`$ squarefree. The common squarefree part follows since every prime exponent in $`enm`$ is even. The sum is bounded by a constant times the sum of $`(ABC)^{-1-2\delta}`$ over positive $`A,B,C`$. That is the cube of a convergent series.
2. Otherwise a prime in $`h`$ has odd exponent. One can choose a nonsquare at that prime and 1 at the other prime divisors, so the character is nonprincipal. The Pólya–Vinogradov theorem bounds the character sum by a constant times $`\sqrt h\log(2h)`$, hence by a constant depending on $`\delta`$ times $`(nm)^{1/2+\delta/2}`$. This time use $`|w_j(t)|\le C_\delta t^{-3/2-\delta}`$. After multiplication the powers of $`n,m`$ give $`(nm)^{-1-\delta/2}`$, summable over both indices, and the factor in $`u`$ is $`u^{-2-2\delta}`$. On $`u\ge1/T`$ this is at most $`T^2u^{-2\delta}`$.

Both weight bounds follow because a fixed positive power of $`t`$ times the Gaussian stays bounded. The convergence, character-sum theorem and use of quadratic symbols are analytic and arithmetic prerequisites. Together the two cases bound the sum of squares by $`C_\delta T^2u^{-2\delta}`$. Cauchy–Schwarz bounds the sum of magnitudes by the square root of that expression times the square root of the number of terms, at most $`C'_\delta T^2u^{-\delta}`$. Replacing $`b_n`$ by $`\mu(n)b_n`$ preserves the bound. Integrating gives a constant times $`T^{2+\delta}`$, since

```math
\int_{1/T}^\infty u^{-1-\delta}\,du=T^\delta/\delta.
```

## 5. One choice that works for every character

For each character modulo $`q`$ use its primitive inducing character $`\psi`$ of conductor $`M\mid q`$. With $`d`$ in the desired class, the primitive twist has conductor $`Md`$. The extra Euler factors in passing to the original modulus are nonzero for positive real part because their subtracted term has magnitude less than one. Quadratic reciprocity and $`d\equiv7\bmod8`$ give $`\chi_d(n)=(-d/n_o)`$. This puts our twists into the preceding average with $`b_n=\psi(n)`$. These are the primitive-character and reciprocity inputs.

For primes $`d\le X`$, take $`T=\sqrt{qX}`$. Then $`Md\le qX=T^2`$. Divide the total cost bound by the minimum cost for a bad prime. There are at most a constant times $`T^{2+\delta}/T^{2\delta}=T^{2-\delta}`$ bad primes for that character. There are only finitely many characters for this fixed $`q`$. Adding their counts can overcount a prime, never undercount it. Absorb the fixed factors into a constant. The bad union has at most $`C X^{1-\delta/2}`$ primes up to $`X`$.

Why must some prime be left? In the interval from $`2^h`$ to $`2^{h+1}`$, each reciprocal is at most $`2^{-h}`$. Multiply by the bound for the number of bad primes up to $`2^{h+1}`$. Their reciprocal total in that interval is at most a fixed multiple of $`2^{-h\delta/2}`$. This geometric series converges. On the other hand the sum of the reciprocals of **all** primes in the chosen coprime class diverges. This last theorem follows from the logarithms of Euler products and nonvanishing at 1, as explained in [the source chapter](one-sided-zero-criterion.md). A finite reciprocal sum cannot exhaust a divergent one. At least one prime in the required class avoids every forbidden zero in the region simultaneously.

[Continue with the sign of the residues](school-24-25.md) · [Check the original argument](one-sided-zero-criterion.md)
