# Figures for the nine chapters

[Home](README.md) · [All chapters](white-paper.md) · [Calculation ledger](calculations/LEDGER.md)

Each figure shows one object or example from its chapter. The diagrams use small cases so you can see the operation. Follow the chapter link for the hypotheses and the formal result. The [generation commands](calculations/README.md#rebuild-the-figures) produce both themes from the stated inputs.

AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation.

## 1. Zeros on the line

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/first-ten-zeta-zeros-dark.svg">
  <img src="figures/first-ten-zeta-zeros-light.svg" alt="Ten tabulated nontrivial zeros share horizontal coordinate one half.">
</picture>

Open full-size figure ([light](figures/first-ten-zeta-zeros-light.svg) · [dark](figures/first-ten-zeta-zeros-dark.svg)).

Read down from a dot to find its horizontal coordinate, then across to the left to find its height. Only the horizontal coordinate is fixed. [Chapter 1](chapters/01-what-was-proved.md) · [Origin of the ten heights](WHY-IT-MATTERS.md#where-the-line-comes-in) · [The ten tabulated values](calculations/public-figures.txt)

## 2. A weighted count of prime powers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-02-weighted-count-dark.svg">
  <img src="figures/chapter-02-weighted-count-light.svg" alt="The contributions from 2 and 4 are zero. The positive bars at 3 and 5 sum to about 0.4735.">
</picture>

Open full-size figure ([light](figures/chapter-02-weighted-count-light.svg) · [dark](figures/chapter-02-weighted-count-dark.svg)).

Count through 6 and use square remainders modulo 7. Only 3 and 5 survive the weighting. The weights shown are before subtracting the expected terms. [Chapter 2 and its source results](chapters/02-weighted-prime-count.md#why-it-works)

## 3. The same formula at two cutoffs

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-03-cutoffs-dark.svg">
  <img src="figures/chapter-03-cutoffs-light.svg" alt="Two weight curves, one cut off at 10 and the other at 100. At input 20 their values are zero and 0.8.">
</picture>

Open full-size figure ([light](figures/chapter-03-cutoffs-light.svg) · [dark](figures/chapter-03-cutoffs-dark.svg)).

Look at input 20. The near cutoff is already behind it. The far cutoff still gives a weight of 4/5. The proof uses different cutoffs at selected places. [Chapter 3 and the cutoff formulas](chapters/03-building-the-construction.md#why-it-works)

## 4. Which matrices enter the count?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-04-subgroups-dark.svg">
  <img src="figures/chapter-04-subgroups-light.svg" alt="Allowing the lower-left matrix entry yields 14,400 matrices at field size 25. Setting it to zero leaves 576.">
</picture>

Open full-size figure ([light](figures/chapter-04-subgroups-light.svg) · [dark](figures/chapter-04-subgroups-dark.svg)).

Allowing the lower-left entry changes the count by a factor of 25. The two indices are 26 and 650. The distinction matters when Theorem A counts permitted residue spaces. [Chapter 4, part 2](chapters/04-short-forms-part-02.md) · [Exact enumeration](calculations/field-counts.txt)

## 5. Keep selected directions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-05-projection-dark.svg">
  <img src="figures/chapter-05-projection-light.svg" alt="A projection keeps entries 3 and 5 and removes 7 and 11, giving a restricted trace of 8.">
</picture>

Open full-size figure ([light](figures/chapter-05-projection-light.svg) · [dark](figures/chapter-05-projection-dark.svg)).

The first two diagonal entries survive. Adding them gives the trace on the two retained axes. The chapter uses this idea to trace operators on a selected space. [Chapter 5, part 3](chapters/05-independent-directions-part-03.md)

## 6. Read a coefficient from matrix blocks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/matrix-coefficient-steps-dark.svg">
  <img src="figures/matrix-coefficient-steps-light.svg" alt="Set T to zero in the first determinant, multiply by the second determinant and scale, and read 30 as the coefficient of XY.">
</picture>

Open full-size figure ([light](figures/matrix-coefficient-steps-light.svg) · [dark](figures/matrix-coefficient-steps-dark.svg)).

Follow the determinant, the substitution and the product. The term with two powers of X goes into a different coefficient. [Chapter 6, part 11](chapters/06-determinant-lower-bound-part-11.md) · [Exact expansion](calculations/matrix.txt)

### Two more Chapter 6 calculations

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-06-period-matrices-dark.svg">
  <img src="figures/chapter-06-period-matrices-light.svg" alt="Two products give residues that agree modulo seven, including a remainder with entries 609 and minus 28.">
</picture>

Open full-size figure ([light](figures/chapter-06-period-matrices-light.svg) · [dark](figures/chapter-06-period-matrices-dark.svg)).

Compare the two products entry by entry modulo seven. The matrices are an integer model for the divisibility calculation. [Chapter 6, part 8](chapters/06-determinant-lower-bound-part-08.md) · [Expected output](calculations/chapter-figures.txt)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-06-two-place-sign-dark.svg">
  <img src="figures/chapter-06-two-place-sign-light.svg" alt="A subtraction makes the coefficient 315, which is divisible by nine. Addition gives 447, leaving remainder six.">
</picture>

Open full-size figure ([light](figures/chapter-06-two-place-sign-light.svg) · [dark](figures/chapter-06-two-place-sign-dark.svg)).

Keep the term that uses each variable once. Changing one sign changes 315 to 447, so the divisibility disappears. [Chapter 6, part 10](chapters/06-determinant-lower-bound-part-10.md) · [Expected output](calculations/chapter-figures.txt)

## 7. Compare two bounds on one quantity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-07-bound-comparison-dark.svg">
  <img src="figures/chapter-07-bound-comparison-light.svg" alt="The falling upper bound and horizontal lower bound intersect at R equal to 1.5. The shaded triangle shows the compatible region.">
</picture>

Open full-size figure ([light](figures/chapter-07-bound-comparison-light.svg) · [dark](figures/chapter-07-bound-comparison-dark.svg)).

The upper bound falls as the remainder grows. To the right of 1.5 it is below the lower bound, so no single quantity can satisfy both. [Chapter 7 and the comparison in the proof](chapters/07-combining-the-estimates.md#why-it-works)

## 8. Approach a pole

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-08-pole-dark.svg">
  <img src="figures/chapter-08-pole-light.svg" alt="A model weighted total reaches 10 at 0.7 and grows without bound as the input approaches 0.6 from the right.">
</picture>

Open full-size figure ([light](figures/chapter-08-pole-light.svg) · [dark](figures/chapter-08-pole-dark.svg)).

Read from right to left. The model integral equals 1 at 1.6. The value grows as the input nears 0.6. This is the kind of failure of convergence used in the chapter’s illustrative calculation. [Chapter 8 and the actual analytic deduction](chapters/08-ruling-out-off-line-zeros.md#why-it-works)

## 9. Match the theorem and check the deductions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/chapter-09-verification-dark.svg">
  <img src="figures/chapter-09-verification-light.svg" alt="First compare the proved theorem to the target statement. Then check the formal deductions for that theorem.">
</picture>

Open full-size figure ([light](figures/chapter-09-verification-light.svg) · [dark](figures/chapter-09-verification-dark.svg)).

A proof that 8 is even could pass a proof check for that statement. It would fail a comparison with a statement about every multiple of 4. The two checks do different jobs. [Chapter 9 and the verification record](chapters/09-verification-and-open-work.md#why-it-works)
