# Why the Riemann Hypothesis matters

[Home](README.md) · [One-page explanation](one-page.md) · [Study guide](STUDY-GUIDE.md)

The Riemann Hypothesis gives a limit on how far a smooth estimate can miss the actual number of primes. The statement that produces that limit looks quite different. It says that every nontrivial zero of the zeta function has horizontal coordinate **½**. [Clay’s problem description](https://www.claymath.org/millennium/riemann-hypothesis/) · [Exact Lean statement](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5-L8)

AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation.

## How close is the estimate?

Count the primes up to a cutoff. The count stays flat between primes and goes up by one at each prime. The smooth estimate, called the **logarithmic integral**, has no jumps. At 3,000 the exact count is **430**, while the estimate is about **442.76**. The miss is about **12.76**. [Definition of the logarithmic integral](https://dlmf.nist.gov/6.2.E8) · [Calculation output](calculations/public-figures.txt)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/prime-count-bound-dark.svg">
  <img src="figures/prime-count-bound-light.svg" alt="The prime-count staircase and smooth estimate from 2,657 to 3,200. A lower panel enlarges the difference and shows the shaded Riemann Hypothesis error band.">
</picture>

Open full-size figure ([light](figures/prime-count-bound-light.svg) · [dark](figures/prime-count-bound-dark.svg)).

The band radius is the square root of the cutoff times its natural logarithm, divided by eight times the circle constant π. At 3,000 those first two numbers are about 54.7723 and 8.00637. Multiply and divide by 8π to get 17.4484. The signed error is 430 − 442.7592, or about −12.7592. [Calculation output](calculations/public-figures.txt)

*Look at the lower panel. At 3,000 the band allows a miss of about 17.45 in either direction. Lowell Schoenfeld proved that if the Riemann Hypothesis holds, the count stays within this band for every cutoff of at least 2,657. The figure illustrates the bound over a short interval. Independent finite calculations already establish the same inequality throughout the interval shown.* [Schoenfeld’s Corollary 1, equation (6.18)](https://doi.org/10.1090/S0025-5718-1976-0457374-X) · [Johnston’s finite-range theorem](https://link.springer.com/article/10.1007/s11139-022-00616-x)

## Where the line comes in

A zero is an input at which the zeta function gives zero. The zeros have locations on a grid. In the formulas that relate zeros to primes, the horizontal coordinates help determine how quickly the contribution from a zero can grow as the cutoff gets larger. That is why a statement about a vertical line can constrain a count of primes. [Bombieri’s official problem description](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf) · [How this proof goes from the prime bound back to zeros](chapters/08-ruling-out-off-line-zeros.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/first-ten-zeta-zeros-dark.svg">
  <img src="figures/first-ten-zeta-zeros-light.svg" alt="The first ten nontrivial zeros above the real axis all have horizontal coordinate one half. Their heights range from approximately 14.13 to 49.77.">
</picture>

Open full-size figure ([light](figures/first-ten-zeta-zeros-light.svg) · [dark](figures/first-ten-zeta-zeros-dark.svg)).

*Look at the horizontal position of the dots. It is the same for all ten. The heights are tabulated numerical values. The theorem concerns every nontrivial zero.* [Odlyzko’s tables](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/) · [Rigorous finite verification by Platt and Trudgian](https://arxiv.org/abs/2004.09765)

## Two surprises about ordinary numbers

The same hypothesis can be stated using sums of divisors. The positive divisors of 6 are 1, 2, 3 and 6, so their sum is 12.

- **Robin’s inequality** puts a ceiling on that divisor sum for every integer greater than 5,040. Since 5,041 is 71 squared, its positive divisors are 1, 71 and 5,041. They sum to 5,113. Robin’s ceiling is the number times the natural logarithm of its natural logarithm times the fixed multiplier exp(γ) ≈ 1.7811. Here exp(γ) means the number e ≈ 2.71828 raised to the power γ, and γ ≈ 0.5772 is the Euler–Mascheroni constant. At 5,041 the ceiling is about 19,241.09. [Robin’s criterion, equation (1.2) in Lagarias](https://arxiv.org/pdf/math/0008177v2#page=2)
- **Lagarias’s criterion** puts a different ceiling on the divisor sum for every positive integer. It starts by adding the reciprocals from 1 through that integer. At 6, the sum 1 + 1/2 + 1/3 + 1/4 + 1/5 + 1/6 equals 49/20. To get the ceiling, add exp(49/20) times ln(49/20) to 49/20, where ln is the natural logarithm. The result is about 12.83. [Lagarias’s theorem and formula](https://arxiv.org/pdf/math/0008177v2#page=1)

Each full set of inequalities is equivalent to the Riemann Hypothesis. The two hand-sized cases show how the tests are computed. Andrew Sutherland reports separate formal checks of the universal inequalities. These results concern prime counts and divisor sums. They give no algorithm for recovering an encryption key and establish no immediate change to an everyday service. [Formal arithmetic consequences](https://math.mit.edu/~drew/grh/) · [Reproduce the two examples](calculations/README.md)

## What was different about this proof

Levent Alpöge wrote, “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” His account describes how he guided the search toward an appropriate mathematical setting and how Claude contributed an idea about the length of a chain used in the proof. The released proof was written in Lean, a language in which programs can check mathematical deductions. [Alpöge’s announcement, p. 1](https://alpo.ge/remark.pdf#page=1)

The Lean Focused Research Organization and the Mathlib Initiative reported that “both the statement and the proof of the Riemann Hypothesis are correct.” Their record describes checking that the proved statement matches Mathlib’s vetted statement, then checking the deductions with multiple programs. Sutherland’s record details the assumptions behind those checks and the additional results for Dirichlet L-functions. Those records are separate from Clay’s prize process. As checked on **30 November 2026**, Clay’s problem page still labels the problem **Active**. [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s report](https://math.mit.edu/~drew/grh/) · [Clay’s listing](https://www.claymath.org/millennium/riemann-hypothesis/)

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. No human mathematician has reviewed it. The team reran one checker on the published compact export. The source audit for this edition records 156 of 175,187 original Lean files read in full. [Compact replay evidence](replay/README.md) · [Coverage and cited inputs](GAPS.md)
