# How the proof puts Riemann’s zeros on one line

The Riemann Hypothesis says that all nontrivial zeros of the zeta function lie on one vertical line. This explanation follows Levent Alpöge’s proof from a weighted count of primes to that line, and shows what the proof establishes for the wider family of Dirichlet L-functions.

We index [37 results derived in full from their stated inputs](DERIVATIONS.md) and list [66 groups of cited results whose proofs we leave to the sources](GAPS.md).

- [One-page explanation](one-page.md) starts with zeta, primes and a worked calculation.
- [Ten-part worked guide](ten-part-guide.md) follows the argument from the prime count to the line.
- [Chaptered explanation](white-paper.md) walks through the technical steps with figures and links to exact Lean results.

## Who wrote and checked the proof

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. Independent AI reviewers checked earlier drafts. No human mathematician has reviewed it. We ran one proof checker on the published compact export and its matching challenge in a CPU Colab notebook. We did not build the Lean project, regenerate its export or replay the original long edition. [Compact replay and evidence](replay/README.md)

On 20 November 2026, Levent Alpöge released an argument in Lean, a language in which computers can check proofs. In his announcement he wrote, “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” He also describes formalizing the argument with Claude. The Lean Focused Research Organization and the Mathlib Initiative, which maintains a library of mathematics written in Lean, confirmed that the release proves the Riemann Hypothesis as defined in that library. Andrew Sutherland reports checks run with Claude Code. Separate proof checkers accepted saved copies of the formal derivations for all five main theorems, including those about Dirichlet L-functions. The checks depend on the programs applying the rules of logic correctly and on the library definitions expressing the intended mathematics. Sutherland traces the difference between two compiled files to “the name of one bound variable in BBtop.eq_1,” an automatically generated intermediate result. None of the five proofs uses that result. He reports that “the export from the sandboxed build is byte-identical to ours,” meaning that the saved proof files match exactly. [Alpöge’s announcement, p. 1](https://alpo.ge/remark.pdf#page=1) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s original checks and limitations](https://math.mit.edu/~drew/grh/) · [Sutherland’s rewrite checks](https://math.mit.edu/~drew/shortgrh/)

We follow the shorter, readable Lean edition. We compared the five final statements across editions and recomputed selected examples. The published verification records describe broader formal checks. The 66 groups of cited inputs include the deep results used for the three central estimates. The original source inventory lists every Lean path. We have read only a small portion of those files. [Cited inputs and coverage](GAPS.md)
