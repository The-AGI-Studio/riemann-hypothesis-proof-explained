# Original Lean export replay

[Open the clean notebook source](original-kernel.ipynb) · [External verification record](https://math.mit.edu/~drew/grh/index.html) · [What this checks](../../reading/evidence.md)

This is a reproducibility aid for the original **Main** export. It is separate from [the earlier compact replay](../README.md). The notebook contains code and public input locations only. It has no run output or private session link. The Studio’s attempt reached process creation. This edition contains no successful final receipt for that attempt.

## Before running

Inspect the code first. Running it downloads and executes the stock [Lean 4.36.0 Linux release](https://github.com/leanprover/lean4/releases/tag/v4.36.0). It may install the pinned zstandard package if no decoder exists. Use an isolated Linux x86-64 Colab runtime without private files, credentials or a mounted Drive. A high-memory runtime may consume subscription credits. The host RAM check matters even on a GPU machine. The files are large and the checker can run for hours. A failed or interrupted execution is inconclusive.

1. In a fresh runtime run the first code cell. Stop on failure. It checks the architecture and requires at least 92 GiB effective available system RAM.
2. Run the second code cell once. It downloads the pinned toolchain, checks a valid fixture and a matched invalid fixture, and downloads the public export. Each file must match its expected byte count and SHA-256. A mismatch stops the procedure.
3. The valid witness has type P and passes. The same witness is rejected when the target changes to Q. Both controls must succeed before checking the export.
4. The full checker is launched as `leanchecker --silent --from-export solution.ndjson`. The allocator setting follows the faster stock-kernel test reported by Sutherland. The kernel timeout is 21 hours. The output `RH_START` establishes process creation only.
5. Require `RH_FINAL` with `PASS_ORIGINAL_EXPORT_ONLY`, exit 0, empty checker log, unchanged checker and matching post-run export. Inspect the receipt before discarding the runtime. Do not publish runtime identifiers. A missing final receipt cannot establish success.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Lean release archive | 607649028 | `2b7ab1ed8b92d2e6abfaf41344823b510064dbc9c0260cac73eb496ab2dea6eb` |
| Main export, compressed | 7699933588 | `61a8938ad5f5e57397c1c0e3b954916af546d9004ade01c3555744a681b05381` |
| Main export, decoded | 61570595788 | `5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e` |

An export replay does not rebuild the original sources, check the canonical challenge statement or audit axioms separately. It cannot validate this exposition or the additional inequalities. The external report documents its own checks of those formal questions.

Notebook code copyright 2026 The Million Dollar AI Studio Ltd., [MIT License](../../LICENSES/MIT.txt). Downloaded materials retain their own licences.
