# The Riemann Hypothesis proof, chapter by chapter

[Home](README.md) · [One-page explanation](one-page.md) · [Study guide](STUDY-GUIDE.md) · [Chapter figures](FIGURES.md)

For the shape of the argument, read Chapters 1–3 and 7–8 in order, then return to Chapters 4–6 for the three estimates. To check a single result, use the [worked-derivations index](DERIVATIONS.md) or the [pinned source editions](SOURCES.md#formal-statements-and-editions).

## About this explanation

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. Independent AI reviewers checked earlier drafts. No human mathematician has reviewed it. We ran one proof checker on the published compact export and its matching challenge in a CPU Colab notebook. We did not build the Lean project, regenerate its export or replay the original long edition. [Compact replay and evidence](replay/README.md)

On 20 November 2026, Levent Alpöge released an argument in Lean, a language in which computers can check proofs. In his announcement he wrote, “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” He also describes formalizing the argument with Claude. The Lean Focused Research Organization and the Mathlib Initiative, which maintains a library of mathematics written in Lean, confirmed that the release proves the Riemann Hypothesis as defined in that library. Andrew Sutherland reports checks run with Claude Code. Separate proof checkers accepted saved copies of the formal derivations for all five main theorems, including those about Dirichlet L-functions. The checks depend on the programs applying the rules of logic correctly and on the library definitions expressing the intended mathematics. Sutherland traces the difference between two compiled files to “the name of one bound variable in BBtop.eq_1,” an automatically generated intermediate result. None of the five proofs uses that result. He reports that “the export from the sandboxed build is byte-identical to ours,” meaning that the saved proof files match exactly. [Alpöge’s announcement, p. 1](https://alpo.ge/remark.pdf#page=1) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s original checks and limitations](https://math.mit.edu/~drew/grh/) · [Sutherland’s rewrite checks](https://math.mit.edu/~drew/shortgrh/) · [Formal results `riemannHypothesis` and `LFunction_eq_zero_re`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5-L22)

We follow the shorter, readable Lean edition. We compared the five final statements across editions and recomputed selected examples. The published checks above cover more than our replay of the compact export. The 66 groups of cited inputs include the deep results used for the three central estimates. The original source inventory lists every Lean path. We have read only a small portion of those files. [Cited inputs and coverage](GAPS.md)

The chapters use **Not yet understood** to identify results this explanation uses by citation or places where a full prose derivation is still missing. The argument follows the readable Lean edition by Luke Sernau, colleagues at Anthropic and Claude. The [source record](SOURCES.md) includes the exact edition and compares the five final statements with the original release. [Rubinstein’s account of the rewrite](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)

## Chapters

1. [What was proved](chapters/01-what-was-proved.md)
2. [How to count prime powers](chapters/02-weighted-prime-count.md)
3. [How that count enters the proof](chapters/03-building-the-construction.md)
4. [Why the proof produces short vectors](chapters/04-short-forms.md)
5. [Why it produces enough independent vectors](chapters/05-independent-directions.md)
6. [Why the same vectors need a minimum volume](chapters/06-determinant-lower-bound.md)
7. [What the two bounds imply about primes](chapters/07-combining-the-estimates.md)
8. [Why an off-line zero is impossible](chapters/08-ruling-out-off-line-zeros.md)
9. [What was checked and what remains open](chapters/09-verification-and-open-work.md)
