# Study the Riemann Hypothesis proof

[Home](README.md) · [One-page explanation](one-page.md) · [All chapters](white-paper.md) · [Why it matters](WHY-IT-MATTERS.md)

Start with the grid and the prime-power example. A calculator is enough for the first pass. You can follow the main argument before you learn the advanced tools it uses.

AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation.

## Choose a reading path

### Follow the idea

Read the [one-page explanation](one-page.md), then try the three short exercises below. [Chapter 1](chapters/01-what-was-proved.md) explains the grid and zeta. [Chapter 2](chapters/02-weighted-prime-count.md) defines the weighted count and works out a small case.

### Work through the proof

1. **Start with the number to be bounded.** Work through [the weighted count](ten-part-guide.md#2-count-powers-of-primes-with-weights). Write down the difference between the count and the expected terms. That difference is the *prime remainder*.
2. **Find three pieces of a volume argument.** [Theorem A](chapters/04-short-forms.md) supplies short vectors and bounds their denominators. [Theorem B](chapters/05-independent-directions.md) gives enough independent directions. [Theorem C](chapters/06-determinant-lower-bound.md) gives a minimum volume. For a concrete calculation, try [expanding the chapter’s two small determinants](ten-part-guide.md#6-fill-the-last-gap-and-use-a-determinant).
3. **Compare the bounds.** [Chapter 7](chapters/07-combining-the-estimates.md) combines those three results to bound the prime remainder. The key question to ask is how a remainder that is too large would make the upper and lower volume bounds incompatible.
4. **Return to the zeros.** [Chapter 8](chapters/08-ruling-out-off-line-zeros.md) turns the bound into an exclusion of zeros to the right of ½. The functional equation then handles the left side.

The middle chapters use linear algebra, including bases, determinants and volume. The final step uses complex analysis, including poles and convergence of integrals. The [ten-part guide](ten-part-guide.md) introduces those ideas in the order they are needed. The [chaptered explanation](white-paper.md) gives the technical statements and their hypotheses.

### Trace a result for research

1. Pick a conclusion in the [worked-derivations index](DERIVATIONS.md). Its row gives the chapter, the starting inputs and the named Lean declaration.
2. Read the passage with the stated inputs in view. For claims supplied by another theorem, use the [dependency list](GAPS.md) and the pinned link at the point of use. The source of record for the proof is the released Lean text.
3. Use the [edition and statement comparison](SOURCES.md#formal-statements-and-editions) to match ordinary RH and the Dirichlet results across editions. For a finite example, run its [local calculation](calculations/README.md). For formal evidence, inspect the [verification records](SOURCES.md#who-checked-the-proof) and the separate [compact replay receipt](replay/README.md#evidence-from-this-run).

A worked example illustrates a method on one input. A derivation gives an argument from stated premises. The checkers test the formal derivation of the general theorem. The explanation uses cited results for some major steps, and no human mathematician has reviewed it. [What was checked and what remains open](chapters/09-verification-and-open-work.md)

## Try three calculations

### 1. Locate a hypothetical zero’s partner

Start at (0.4, 2). Subtract the first coordinate from 1 and reverse the sign of the second coordinate. Where is the partner relative to ½?

**Answer.** The partner is (0.6, −2), to the right of ½. The figure illustrates what the functional equation would do to a hypothetical zero. [The functional-equation step](chapters/01-what-was-proved.md#why-it-works)

![Two hypothetical points lie on opposite sides of the vertical line at one half. The left point is at (0.4, 2) and its partner is at (0.6, −2).](figures/critical-line-reflection.png)

### 2. Recompute the count below 6

Square the remainders 1 through 6 and take their remainders on division by 7. Which of the prime powers 2, 3, 4 and 5 have nonzero contributions under the chapter’s rule?

**Answer.** The square remainders are 1, 4, 2, 2, 4 and 1. The rule gives zero weight to 2 and 4. The 3 term is twice ln 3 times (1/3 − 1/6), or (ln 3)/3. The 5 term is twice ln 5 times (1/5 − 1/6), or (ln 5)/15. The sum is about 0.4735 before subtracting the expected terms. [The rule and the worked count](chapters/02-weighted-prime-count.md#why-it-works)

### 3. Put two volume bounds side by side

A parallelogram has sides 2 and 2. Can its area reach 5 if you change only the angle between the sides?

**Answer.** Its base is 2 and its perpendicular height is at most 2, so its area is at most 4. The proof uses the same logic with upper and lower bounds on a higher-dimensional volume. [The comparison in the proof](chapters/07-combining-the-estimates.md)

## Cite a specific version

Use [CITATION.cff](CITATION.cff) for the explanation and copy the permalink for the passage you used. On a GitHub file page, press **y** to change a branch URL to a URL pinned to the current commit. When you refer to the mathematical proof, cite [Alpöge’s announcement](https://alpo.ge/remark.pdf#page=1) and the [relevant formal edition](SOURCES.md#formal-statements-and-editions) separately. [GitHub’s permalink instructions](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)

## Report a correction

In [GitHub Issues](https://github.com/The-AGI-Studio/riemann-hypothesis-proof-explained/issues), include a commit permalink, the claim or calculation at issue, and the relevant source or a worked counterexample. For a display problem, name the page and quote the formula as it appears.
