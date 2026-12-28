# The first number that counts

[Reading guide](README.md) · [Continue to the school lessons](school-reader.md) · [Check the example](../calculations/reading/first_term.py)

Imagine a counter that reads zero all the way past a quarter of a million. At 258,721 a prime finally qualifies, but the displayed sum still reads zero. Why?

This is a calculation with the actual modulus in the proof. We choose one possible prime for the example. The choice used later to rule out a hypothetical zero can be different.

## The rules

A prime is a whole number greater than 1 with no positive divisors other than 1 and itself. A prime power is a prime multiplied by itself one or more times. For instance 8 is a prime power because it is $`2^3`$, but 12 has two different prime divisors.

1. Keep only numbers that leave remainder 1 on division by 18,480.
2. Keep only prime powers. For $`n=p^j`$ the base score is $`\log p`$, the natural logarithm of the prime. All we need for this example is that this number is positive for $`p>1`$.
3. Divide $`n`$ by the auxiliary prime $`d=9239`$. If the remainder is a nonzero square modulo $`d`$, score zero. If the remainder is zero, keep the base score. Otherwise double it. A square modulo $`d`$ means the remainder of some integer squared, after dividing by $`d`$.
4. Stop at $`Y`$. Multiply the score at every $`n\le Y`$ by $`1/n-1/Y`$ and add the results.

We are working with the uncentred sum. The proof later subtracts a trend and a constant. The centred error need not be zero while the counter reads zero.

## Only fourteen candidates

The first rule gives $`n=1+18480j`$ for whole numbers $`j\ge0`$. At $`j=0`$ we get 1, which is not a prime power. As $`18480=2\cdot9239+2`$, each candidate leaves the same remainder as $`1+2j`$ modulo 9239. For the first fourteen candidates this is already below 9239.

| j | Candidate | Remainder | Why it drops out, or stays |
|---:|---:|---:|---|
|1|18,481|3|Square of 2145 modulo 9239|
|2|36,961|5|Square of 4410|
|3|55,441|7|Square of 2119|
|4|73,921|9|Square of 3|
|5|92,401|11|Square of 1445|
|6|110,881|13|Square of 3811|
|7|129,361|15|Square of 1286|
|8|147,841|17|Square of 966|
|9|166,321|19|Equals 59 times 2819. The prime 59 does not divide 2819.|
|10|184,801|21|Square of 333|
|11|203,281|23|Divisible by the distinct primes 13 and 19|
|12|221,761|25|Square of 5|
|13|240,241|27|Square of 2804|
|14|258,721|29|Prime and the remainder is not a square|

For example $`2145^2=4,601,025=498\cdot9239+3`$. Every other square entry can be checked by squaring the number in the last column and taking the remainder. A single failed rule is enough to discard a candidate.

How do we verify the two larger primes? If a number splits into two factors greater than 1, at least one is at most its square root. Otherwise the product exceeds the number. For 9239, try every divisor from 2 through 96 because $`96^2=9216`$ and $`97^2=9409`$. For 258721 try 2 through 508 because $`508^2=258064`$ and $`509^2=259081`$. No division is exact. The [short script](../calculations/reading/first_term.py) performs every division and also checks the small prime factors.

## Why 29 cannot be a square

Suppose $`x^2`$ has remainder 29 modulo 9239. Then $`x`$ has a nonzero remainder. Multiply each of the remainders 1 through 9238 by $`x`$ and take remainders again. None becomes zero. Nor can two different ones become equal. If they did, the prime 9239 would divide $`x(a-b)`$. A prime dividing a product divides at least one factor. It does not divide $`x`$, and the nonzero difference has magnitude less than 9239.

For completeness, the prime-divisor rule follows by taking the least positive integer of the form $`u p+v x`$ with integer $`u,v`$. Such numbers exist because $`p`$ is one. Dividing $`p`$ or $`x`$ by this least number gives a remainder of the same form. A positive remainder would be smaller, so both remainders are zero. The least number divides the prime $`p`$ and also $`x`$, hence is 1 if $`p`$ does not divide $`x`$. Multiply the equality $`up+vx=1`$ by $`a-b`$ to see that $`p`$ divides $`a-b`$ whenever it divides $`x(a-b)`$.

We have just rearranged the original list. Multiply all the entries in the new order. The product agrees with the original product modulo 9239, but it also equals the original product times $`x^{9238}`$ modulo 9239. The original product contains no factor 9239. Cancel it using the prime-divisor rule to get $`x^{9238}\equiv1`$. If 29 were a square this would imply $`29^{4619}\equiv1`$.

We can check this without writing out an enormous number. Square the previous remainder and divide by 9239 again at each step.

| Power of 29 | Remainder | Power of 29 | Remainder |
|---:|---:|---:|---:|
|1|29|2|841|
|4|5117|8|363|
|16|2423|32|4164|
|64|6532|128|1322|
|256|1513|512|7136|
|1024|6367|2048|7196|
|4096|7060| | |

Since $`4619=1+2+8+512+4096`$, multiply the five corresponding remainders. Reducing after each multiplication gives $`29,5911,2245,9133,9238`$ in order. The last remainder is 9238, which is $`-1`$ modulo 9239. It is not 1. This contradicts the assumption that 29 was a square.

## Why the display still says zero

Put $`p=258721`$. The score is $`2\log p`$. At $`Y=p`$ its multiplier is $`1/p-1/p=0`$. At $`Y=p+1`$ the multiplier is

```math
\frac1p-\frac1{p+1}
 =\frac{p+1-p}{p(p+1)}
 =\frac1{p(p+1)} .
```

So the first positive reading at an integer cutoff is $`2\log p/[p(p+1)]`$ at **258,722**. More generally each new term joins with value zero and increases as the cutoff rises. That explains both continuity at a new term and the direction of the rounding argument used [later](school-datum.md).

We have learned a property of one weighted sum. Even repeating this computation for trillions of terms would leave infinitely many untested. The [paper](paper.md) explains why a bound valid eventually for every tolerance has a different logical force.
