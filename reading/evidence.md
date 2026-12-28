# Whose result is this, and what was checked?

[Reading guide](README.md) · [Paper](paper.md) · [Step index](route.md) · [All notes](catalogue.md)

## Formal proof, expositions and checks

| Object | Evidence | What the evidence establishes |
|---|---|---|
| Original proof, announced 20 November 2026 | [Public initial import](https://github.com/leanprover-community/riemann-hypothesis/tree/40e56bab026552e089d7afcfeff08d2defb9c005) and [joint Lean and Mathlib statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) | Levent Alpöge described developing the proof with Claude. The joint statement addresses the formal statement and proof in Lean. Our [trace of the last step](ORIGINAL-RH-LAST-DEDUCTION-20261228.md) follows the original release. |
| Original verification | [Andrew V. Sutherland’s MIT-hosted record](https://math.mit.edu/~drew/grh/index.html) | Sutherland reports builds, multiple checkers, the axiom audit and comparison with the five intended targets. His report is a verification record, not authorship of this mathematical argument or a review of this guide. |
| Shorter formalization | [Pinned source](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207) and [separate verification](https://math.mit.edu/~drew/shortgrh/) | The technical chapters and school lessons use this readable route. The compact export is a separate build. A title shared with the original release does not make the files identical. |
| Independent reading material | [Michael Rubinstein’s Waterloo guides and verification pages](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) | The 61-page short outline and the 265-page original guide approach the subject differently. The outline identifies three construction theorems whose full proofs it does not supply. The longer guide treats the zeta case of the original route. |
| Detailed mathematical account | [Vincent Liu, *The Rhythm of Primes*, version 1](https://hexagonmath.org/pdf/2611.01236v1) | Liu presents a full account of the shorter argument. We point to specific parts for the underlying theorems. His claim of completeness and our independent reconstruction are separate matters. |
| Other efforts to organize the argument | [Riemann Proof Atlas](https://arxiv.org/abs/2612.08225) and [other explanations](../OTHER-EXPLANATIONS.md) | Useful for orientation and checking alternative accounts. An organized dependency list alone cannot validate each implication. |
| This repository | [Historical compact replay](../replay/README.md), [new procedure for the original](../replay/original/README.md) and [local arithmetic tests](../calculations/reading/README.md) | The historical result concerns the compact artifact. A new run of the original default Lean kernel reached process launch on 28 December after size, hash and positive/negative controls. At this edition’s cutoff there was no final receipt. No full replay success is claimed here. |

The question posed by the [Clay Mathematics Institute](https://www.claymath.org/millennium/riemann-hypothesis/) is about every nontrivial zero. This repository asserts no prize decision, institutional endorsement or mathematical authorship of the original solution.

## How to interpret these chapters

The school course starts with school arithmetic. It reaches subjects usually studied in graduate mathematics. The conditional paper exposes its inputs. A theorem statement and a source link are useful for auditing an implication, but neither teaches the theorem's proof. The [open prerequisites](school-dependencies.md) and [earlier gap list](../GAPS.md) refer to different stages of the explanation. Neither is a percentage-complete measure.

The specialist chapters were written at different times. Historical references to passes, readings or outstanding work describe bounded AI checks on earlier versions. References to internal editorial records have been removed or labelled. Those records are not human referee reports. The published files have been adapted for GitHub mathematics and navigation. For the current files use [the repository checksums](../SHA256SUMS), not historical draft fingerprints in older source comparisons.

## What remains to be reconstructed

* **Across the whole proof.** A complete mapping of every dependency in the original release to a human argument is outstanding. The original and shorter developments share a mathematical goal. Their files and deductions cannot be substituted one for one without proof.
* **Arithmetic construction.** Check simultaneous field, place, rank, height, twist and size choices, short spanning families, local integrality and the long-form comparison. Verify that the same witnesses serve each consumer. See [the data](school-datum.md) and [the three estimates](forms-bridge-20261228.md).
* **Second moments.** The new average derives a bound using the row and class identities, a sum over finite-index sublattices and a sum over rational subspaces. The source-level freeness, subspace geometry, amplitude realization and infinite-place estimates still require earlier lessons. The averaged character estimate and unrestricted overlap have separate roles. See [the two error registers](two-errors-map-20261228.md) and [the class average](class-average-map.md).
* **Analysis.** The endpoint deduction uses continuation, nonvanishing, convergence, functional equations and the auxiliary-prime estimates listed in [the analytic notes](RH-ORIGINAL-REDUCTION-20261228.md). The account is not yet self-contained at school level.
* **Validation.** Neither this manuscript nor the refinements have been formally proved in Lean here. Human mathematical review and testing with learners remain outstanding.

## Reuse

The Studio's original prose and worked examples use [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). The original scripts and notebook code use the [MIT License](../LICENSES/MIT.txt). Credit the original mathematical authors separately. Third-party papers, Lean sources, exports and tools remain with their respective owners. They are linked, not relicensed.
