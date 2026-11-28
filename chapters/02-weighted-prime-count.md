# 2. A weighted count of prime powers

[Chaptered explanation](../white-paper.md) · [Previous chapter](01-what-was-proved.md) · [Next chapter](03-building-the-construction.md)

### What the proof states

Fix a modulus $`q`$ and an odd auxiliary prime $`d`$ as in the construction. Let $`\Lambda(n)`$ be $`\log p`$ when $`n=p^k`$ for a prime $`p`$ and positive integer $`k`$, and zero otherwise. All logarithms here are natural. Define $`\chi_d(n)`$ to be $`0`$ when $`d`$ divides $`n`$, $`1`$ when the nonzero remainder of $`n`$ is a square modulo $`d`$, and $`-1`$ otherwise. Give $`n`$ weight $`\lambda(n)=\Lambda(n)(1-\chi_d(n))`$ if $`q`$ divides $`n-1`$. This is the class of 1 modulo $`q`$. When $`q=1`$ it includes every integer. Give it weight zero in other classes. The weight is always nonnegative. [New.lambdaKResidueClass and New.primeRemainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L31-L77)

The signed remainder at a positive cutoff $`x`$ is
```math
R_{d,q}(x)=\sum_{1\le n\le x}\lambda(n)(1/n-1/x)
 -\frac{\log x}{\varphi(q)}-C_{d,q}.
```
Here $`\varphi(q)`$ counts the residue classes coprime to $`q`$, and $`C_{d,q}`$ is the real part, at $`1`$, of an average of logarithmic derivatives. A logarithmic derivative is the derivative of a function divided by the function itself. “Coprime” means sharing no common divisor greater than 1. For an odd auxiliary prime coprime to the modulus, the prime number theorem for the weighted count proves convergence of the remainder to zero. [New.tendsto_primeRemainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L230-L239) The new result gives the sharper upper bound $`R_{d,q}(x)\le x^{-1/2+\varepsilon}`$ for each positive $`\varepsilon`$, under the construction's conditions on $`q,d`$ and for all sufficiently large $`x`$. [New.lambdaKResidueClass and New.primeRemainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L31-L77) · [New.eventually_abs_primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeNumberTheorem.lean#L212-L228) · [New.eventually_primeRemainder_le_rpow](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/OneSidedBound.lean#L197-L235)

### Why it works

Take $`d=7`$, $`q=1`$ and $`x=6`$. With modulus 1 the remainder rule keeps every integer. The nonzero squares modulo 7 are $`1,2,4`$, so the factor $`1-\chi_7(n)`$ removes the contributions of 2 and 4 and doubles those of 3 and 5. The weight of 3 is $`2\log(3)(1/3-1/6)=\log(3)/3\approx 0.3662`$. That of 5 is $`2\log(5)(1/5-1/6)=\log(5)/15\approx0.1073`$. Their sum is about $`0.4735`$. To get the remainder in this example, subtract $`\log 6`$ and the constant. A term at the cutoff contributes zero because $`1/6-1/6=0`$. [New.lambdaKResidueClass and New.primeRemainder](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L31-L77) · [New.primeRemainder_eq_sum_posPart](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/PrimeError.lean#L196-L210) · [New.Data.sum_aPlaces_primeSum and New.Data.totalRemainder_eq](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/PrimeSums.lean#L110-L182)

![The cutoff multiplier drops to zero at 6. Only 3 and 5 contribute to the weighted sum in this example.](../figures/weighted-prime-count.png)

*Figure 2. This example uses $`q=1`$, so it keeps every congruence class. The left panel shows the continuous cutoff multiplier evaluated at the integer inputs. The right panel shows contributions to the sum before the logarithmic term and constant are subtracted.*

There is a reason for using a signed upper bound. In the last part of the proof, subtracting the remainder from a positive upper envelope makes a nonnegative density. That permits an argument about where an integral can converge. The prime remainder is arranged to fit that argument exactly. [New.LFunction_ne_zero_of_primeRemainder_le](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/Zeros/Criterion.lean#L31-L91) · [New.exists_measure_laplace_eq and New.IsPolar.landau](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Lib/Analytic/Landau.lean#L82-L259)

### Not yet understood

This section lists steps for which the explanation relies on cited results.

The route from the readable formula to every corresponding original definition remains incomplete. [Chapter 8](08-ruling-out-off-line-zeros.md) develops the transform and shows how its pole records a zero.
