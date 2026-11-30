# Calculation ledger

[Home](../README.md) · [Worked derivations](../DERIVATIONS.md) · [Run the scripts](README.md)

AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation.

A row identifies a calculation by its inputs, operation and output. Repeated appearances in the reading guides point to the same calculation. A finite calculation checks one example. The corresponding general result and its premises are linked in the chapter or the derivations index.

## Calculations with runnable checks

Run the script in the fourth column with Python 3.11 or later from the repository root, for example `python -B calculations/check_matrix.py`. The chapter-figure script also needs a folder for the figures it draws: `python -B calculations/rebuild_chapter_figures.py --output reproduced-figures`. The expected text files contain the recorded output.

| ID | Where to read it | Calculation and expected result | Script and output | Figure |
| --- | --- | --- | --- | --- |
| Z01 | [Chapter 1](../chapters/01-what-was-proved.md#why-it-works), [one-page explanation](../one-page.md#what-the-proof-states) | First three terms with input 2 give the exact partial sum 49/36. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | No |
| Z02 | [Chapter 1](../chapters/01-what-was-proved.md#why-it-works), [study guide](../STUDY-GUIDE.md#1-locate-a-hypothetical-zeros-partner) | The map sends (2/5, 2) to (3/5, −2), across the line at ½. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | [Reflection diagram](../figures/critical-line-reflection.png) |
| Z03 | [Why the hypothesis matters](../WHY-IT-MATTERS.md#where-the-line-comes-in) | Plot ten tabulated heights at real coordinate ½, from 14.134725142 to 49.773832478. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | [Zeros](../figures/first-ten-zeta-zeros-light.svg) |
| P01 | [Chapter 2](../chapters/02-weighted-prime-count.md#why-it-works), [study guide](../STUDY-GUIDE.md#2-recompute-the-count-below-6) | The square remainders modulo 7 are 1, 4, 2, 2, 4, 1. The two surviving logarithms have multipliers 1/3 and 1/15, giving 0.47349996. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | [Weighted count](../figures/chapter-02-weighted-count-light.svg) |
| P02 | [Why the hypothesis matters](../WHY-IT-MATTERS.md#how-close-is-the-estimate) | Sieve through 3,200 and evaluate the smooth estimate and Schoenfeld radius. At 3,000 the count is 430, the estimate 442.759203, and the radius 17.448427. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | [Staircase and error](../figures/prime-count-bound-light.svg) |
| A01 | [Why the hypothesis matters](../WHY-IT-MATTERS.md#two-surprises-about-ordinary-numbers) | Robin at 5,041. The divisor sum is 5,113, below 19,241.087347. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | No |
| A02 | [Why the hypothesis matters](../WHY-IT-MATTERS.md#two-surprises-about-ordinary-numbers) | Lagarias at 6. The harmonic sum is 49/20 and the divisor sum 12, below 12.834179. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | No |
| V01 | [Study guide](../STUDY-GUIDE.md#3-put-two-volume-bounds-side-by-side) | Two sides of length 2 give area at most 4. A lower bound of 5 is incompatible with them. | [Script](rebuild_public_figures.py) · [Output](public-figures.txt) | No |
| F01 | [Chapter 4, part 2](../chapters/04-short-forms-part-02.md) | Count invertible and subgroup matrices. Size 5 gives indices 6 and 30. Size 25 gives 26 and 650. The rank-three control gives 31 and 186 for different stabilizers. | [Script](count_subgroups.py) · [Output](field-counts.txt) | [Subgroup comparison](../figures/chapter-04-subgroups-light.svg) |
| D01 | [Ten-part guide, part 6](../ten-part-guide.md#6-fill-the-last-gap-and-use-a-determinant), [Chapter 6, part 11](../chapters/06-determinant-lower-bound-part-11.md) | Eliminate one variable, take the constant determinant term, and multiply by the second determinant and scale. The coefficient of XY is 30. | [Script](check_matrix.py) · [Output](matrix.txt) | [Coefficient diagram](../figures/matrix-coefficient-steps-light.svg) |
| C01 | [Chapter 3](../chapters/03-building-the-construction.md#why-it-works) | At input 20 the near-cutoff weight is 0 and the far-cutoff weight 4/5. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Cutoffs](../figures/chapter-03-cutoffs-light.svg) |
| C02 | [Chapter 5, part 3](../chapters/05-independent-directions-part-03.md) | Discard the last two diagonal entries. The restricted trace is 3 + 5 = 8. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Projection](../figures/chapter-05-projection-light.svg) |
| C05 | [Chapter 6, part 8](../chapters/06-determinant-lower-bound-part-08.md) | Change basis and subtract a product from 625 times the identity. Check the residues 609, −28, 0, 609 modulo 7. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Period matrices](../figures/chapter-06-period-matrices-light.svg) |
| C06 | [Chapter 6, part 10](../chapters/06-determinant-lower-bound-part-10.md) | Read one coefficient from two polynomial products. The subtraction gives 315, with remainder 0. The addition gives 447, with remainder 6. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Sign check](../figures/chapter-06-two-place-sign-light.svg) |
| C03 | [Chapter 7](../chapters/07-combining-the-estimates.md#why-it-works) | Equate 37 − 6R to 28. They meet at R = 3/2. At R = 2, the upper bound 25 is below 28. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Bounds](../figures/chapter-07-bound-comparison-light.svg) |
| C04 | [Chapter 8](../chapters/08-ruling-out-off-line-zeros.md#why-it-works) | The model integral equals 1 at 8/5 and 10 at 7/10. | [Script](rebuild_chapter_figures.py) · [Output](chapter-figures.txt) | [Pole](../figures/chapter-08-pole-light.svg) |
| L01 | [Chapter-level locations and local examples](README.md) | Six checks give derivative 27, long-gap orders 0, −9, −1, tie residual 25 and kernel size 5, matrix residue entries 609, −28, 0, 609, paired Euler value −4, and the Gaussian-overlap factor 1/25. | [Script](check_local_examples.py) · [Output](local-examples.txt) | No |

The plot of zeta zeros reconstructs the figure from tabulated values. It does not locate or certify the zeros. The prime chart checks finitely many points and uses a cited theorem for the general error bound. [Data and sources](../WHY-IT-MATTERS.md)

## Calculations still to be matched to scripts

| Where to read it | Candidate calculation | Status |
| --- | --- | --- |
| [Chapter 3](../chapters/03-building-the-construction.md) | The weighted distance identity, the base-12 example, and the block determinant and transpose pairing. | Worked in the chapter. Script match open. |
| [Chapter 4, part 4](../chapters/04-short-forms-part-04.md) | Tight-frame reconstruction, discriminants and the isogeny example, and interpolation modulo 5. | Worked in the chapter. Script match open. |
| [Chapter 5](../chapters/05-independent-directions.md) | The empty-box estimate, the skew-Hermitian correction and the projection example. | Worked in the chapter. Script match open. |
| [Chapter 6, part 10](../chapters/06-determinant-lower-bound-part-10.md) | Hecke sum versus average, the conjugated cofactor, and triangular conjugations. | Worked in the chapter. Script match open. |
| [Chapter 6, part 12](../chapters/06-determinant-lower-bound-part-12.md) | Three determinants and the factor that changes their ratio. | Worked in the chapter. Script match open. |

## Coverage

The [source block inventory](source-block-inventory.csv) maps every nonblank line in the chapters and entry pages, including this ledger, to a file and line range. Regenerate it with `python -B calculations/build_block_inventory.py --output calculations/source-block-inventory.csv`. It includes prose without mathematical notation because calculations are sometimes written in words. Its flags are for finding passages to read. They do not decide whether a block is a calculation, a definition, a repeated example or a cited result. Every block begins as unclassified.

To add a completed ledger row, read the source passage, state the inputs and output, attach the run command, reproduce the expected result and link the figure if there is one. The ledger is complete only after the full inventory has been read and classified and every calculation has a checked reproduction. The [general results used by citation](../GAPS.md) remain listed separately.
