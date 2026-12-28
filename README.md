# The Riemann Hypothesis, explained

Where are the zeros of the zeta function? The Riemann Hypothesis says that every nontrivial zero has horizontal coordinate **½**. The route to that line goes through a weighted count of prime powers. Start with a count you can do by hand, then follow how the proof turns a bound on that count into a statement about zeros. [The theorem in Lean](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/Main.lean#L5-L8)

This guide explains a formal proof of the Riemann Hypothesis that Levent Alpöge released on 20 November 2026. He describes developing it with Claude. AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not write or discover the proof. The guide follows the readable edition of a shorter Lean rewrite of that proof at three levels: a one-page explanation, a ten-part worked guide and a chaptered account. It includes worked examples you can reproduce and links to exact Lean declarations. We replayed the published proof export of the rewrite’s separate compact edition with one checker. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation. [Replay evidence](replay/README.md) · [Source coverage](GAPS.md)

## Start reading

- [Why the Riemann Hypothesis matters](WHY-IT-MATTERS.md) shows what changes in our understanding of primes, with pictures and a worked estimate.
- [One-page explanation](one-page.md) explains the problem, the role of primes and the argument in plain language.
- [Study guide](STUDY-GUIDE.md) gives a reading order, short exercises with answers, and background for the harder chapters.
- [Ten-part worked guide](ten-part-guide.md) follows the argument with calculations and figures.
- [Chaptered explanation](white-paper.md) gives the technical account and links to the exact Lean results. [Figures for all nine chapters](FIGURES.md) show the main ideas and examples.

## Check a step or use it in research

- [Worked derivations](DERIVATIONS.md) indexes 46 arguments with their conclusions, starting assumptions and corresponding Lean declarations.
- [Sources and editions](SOURCES.md) identifies the original release, the shorter readable edition used here, and the verification records.
- [Cited inputs and open work](GAPS.md) lists 66 groups of results used without a full derivation and reports how much of each source edition was read.
- [Calculation ledger](calculations/LEDGER.md) lists runnable checks and records the work still to be checked. [Reproduce finite examples](calculations/README.md) gives the commands and expected outputs. [Replay the compact proof](replay/README.md) gives a separate checker procedure, its receipt and its logs.

## What was proved and what was checked

Levent Alpöge released the formal proof on 20 November 2026 and describes developing it with Claude. Lean is a language for expressing mathematical statements and proofs in a form a computer can check. The Lean Focused Research Organization and the Mathlib Initiative, which maintains a library of mathematics written in Lean, confirmed that the release proves the Riemann Hypothesis as defined in that library. Andrew Sutherland reports formal checks of all five main statements. Two of the five statements concern zeta. Three concern Dirichlet L-functions, a particular family of functions related to primes. The five statements do not cover broader families of L-functions. [Alpöge’s announcement](https://alpo.ge/remark.pdf#page=1) · [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Sutherland’s checks](https://math.mit.edu/~drew/grh/) · [Sutherland’s rewrite checks](https://math.mit.edu/~drew/shortgrh/) · [Exact scope](SOURCES.md#formal-statements-and-editions)

The formal checks rely on the checkers applying Lean’s rules correctly and on Mathlib’s definitions expressing the intended mathematics. Sutherland reports that two builds differed in the name of a bound variable in an intermediate declaration unused by the five proofs. The exported proofs matched byte for byte. [Build and checker details](https://math.mit.edu/~drew/grh/)

## What this explanation covers

AI agents drafted this explanation for The Million Dollar AI Studio Ltd. Independent AI reviewers checked earlier drafts. The team compared the theorem statements and checked selected calculations. The compact replay used the published export. The team did not regenerate the export or replay the original long edition. The deep inputs to the three main estimates are cited. Their full proofs remain in the formal sources. [Replay evidence](replay/README.md) · [Cited inputs and original-source coverage](GAPS.md)

See [other public explanations](OTHER-EXPLANATIONS.md) for different routes through the proof and its background.

## New working edition, December 2026

[Start with the first nonzero term](reading/first-term.md) · [Read the conditional paper](reading/paper.md) · [School course](reading/school-reader.md) · [25-step index](reading/route.md) · [Research library](reading/catalogue.md)

The [new reading edition](reading/README.md) develops the signed prime estimate and analytic conclusion from named premises. Its [source and evidence record](reading/evidence.md) explains which results remain imported. There is no claim of a complete elementary proof or human referee acceptance. [Run the calculations](calculations/reading/README.md) or inspect the [original-export notebook](replay/original/README.md). The last recorded stage of that separate attempt was launch, with no final result in this edition.

## Cite, reuse or report a correction

Use [the citation file](CITATION.cff) and include the commit you read. Cite the original proof separately when discussing the theorem. The original prose, figures and calculation outputs are available under CC BY 4.0, and the Python scripts are available under the MIT License. [Citation guidance](STUDY-GUIDE.md#cite-a-specific-version) · [Licence terms](LICENSE.md) · [Report an error](STUDY-GUIDE.md#report-a-correction)
