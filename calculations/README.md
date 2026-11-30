# Reproduce the finite calculations

[Home](../README.md) · [Calculation ledger](LEDGER.md) · [Study guide](../STUDY-GUIDE.md) · [Worked derivations](../DERIVATIONS.md)

These examples let you check a calculation on a small input. Use the [compact proof replay](../replay/README.md) for the separate procedure that checks the formal proof export.

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. Independent AI reviewers checked earlier drafts. No human mathematician has reviewed it. We ran one proof checker on the published compact export and its matching challenge in a CPU Colab notebook. We did not build the Lean project, regenerate its export or replay the original long edition. [Compact replay and evidence](../replay/README.md) The deep inputs to the three central estimates are used by citation.

On 20 November 2026, Levent Alpöge released an argument in Lean, a language in which computers can check proofs. In his announcement he wrote, “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” He also describes formalizing the argument with Claude. The Lean Focused Research Organization and the Mathlib Initiative, which maintains a library of mathematics written in Lean, confirmed that the release proves the Riemann Hypothesis as defined in that library. Andrew Sutherland reports checks run with Claude Code. Separate proof checkers accepted saved copies of the formal derivations for all five main theorems, including those about Dirichlet L-functions. The checks depend on the programs applying the rules of logic correctly and on the library definitions expressing the intended mathematics. Sutherland traces the difference between two compiled files to “the name of one bound variable in BBtop.eq_1,” an automatically generated intermediate result. None of the five proofs uses that result. He reports that “the export from the sandboxed build is byte-identical to ours,” meaning that the saved proof files match exactly. [Alpöge’s announcement, p. 1](https://alpo.ge/remark.pdf#page=1) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s original checks and limitations](https://math.mit.edu/~drew/grh/) · [Sutherland’s rewrite checks](https://math.mit.edu/~drew/shortgrh/)

We follow the shorter, readable edition of the Lean proof. We compared the five final theorem statements across editions and reproduced selected examples. The checking teams named above ran the formal proof. The [list of cited inputs and coverage](../GAPS.md) records the dependencies and the extent of the original-edition reading.

Run these commands from the repository root with Python 3.11 or newer. The scripts use only the standard library.

```console
python -B calculations/count_subgroups.py
python -B calculations/check_matrix.py
python -B calculations/check_local_examples.py
python -B calculations/rebuild_public_figures.py
```

- [Chapter 4 output](field-counts.txt) counts invertible rank-two matrices over the fields of 5 and 25 elements and distinguishes the lower-triangular and diagonal subgroups. At rank three over the field of 5 elements, it distinguishes the line index 31 from the full flag index 186. [Chapter 4](../chapters/04-short-forms.md)
- [Chapter 6 output](matrix.txt) expands the eliminant and multiplies the determinant blocks, using integer polynomial coefficients. [Chapter 6](../chapters/06-determinant-lower-bound.md) · [Matrix illustration](../figures/matrix-multiplier.png)

- [Local examples output](local-examples.txt) checks the derivative scale, the three long-gap levels, the kernel for a local tie, the period-ring matrix example, the paired Euler factors and the Gaussian-overlap example.

The scripts are finite checks of the worked examples. Additional calculations are worked by hand in the manuscripts. [Outstanding items](../GAPS.md)


## Rebuild the figures

Both figure scripts use only Python 3.11 or later and its standard library. The output directory receives only the named SVG figures. Use a separate directory if you want to compare the files before replacing them.

```console
python -B calculations/rebuild_public_figures.py --output reproduced-figures
python -B calculations/rebuild_chapter_figures.py --output reproduced-figures
python -B calculations/check_figure_layout.py
```

The first command reproduces the published prime count, divisor examples and matrix calculations. Its [expected output](public-figures.txt) includes planted controls for an invalid cutoff and an overly narrow band. The second command checks the finite input calculations used for Chapters 2–8, then draws the [chapter figures](../FIGURES.md). The [expected status](chapter-figures.txt) reports whether those checks passed.

The third command checks the saved SVGs for overlapping labels, strokes or dots through labels, spacing that collapses, and whether each zero label is closer to its own dot than to the next nearest dot. To check a fresh rebuild, pass the generated SVG paths to the script.

The digitised zero heights are from Odlyzko’s table. The scripts plot those values and compute the finite examples. The [calculation ledger](LEDGER.md) identifies what remains to be scripted.
