# Replay the compact formal proof

[Home](../README.md) · [Published verification records](../SOURCES.md#who-checked-the-proof) · [Receipt and logs](#evidence-from-this-run)

AI agents drafted the guide for The Million Dollar AI Studio Ltd. We did not build the Lean project. The original-source audit is partial, and no human mathematician has reviewed the explanation.

Start with the [public receipt](receipt.json) and [checker output](logs/proof-comparison.stdout.txt) if you want to inspect the recorded result. To repeat the run, follow the [historical reproduction procedure](#run-the-same-check), which includes the original fixture error and its repair.

We ran one independent checker in a standard two-thread CPU Google Colab notebook on 28 November 2026 Toronto time (29 November UTC). We downloaded Andrew Sutherland’s published compressed compact proof export and matching challenge, checked their compressed and decoded hashes, and supplied the decoded data to `con-ron` at commit `3f22699b8fd370f97fa9a784f7df7c5decf8e100`. The checker ran in verified comparison mode and exited **0**, accepting all five challenge statements. The source of the compact release is `72fead102f663d5c7a407964a13dc0cf9d977207`. [Published files and checks](https://math.mit.edu/~drew/shortgrh/) · [Pinned checker](https://github.com/leanprover/con-ron/tree/3f22699b8fd370f97fa9a784f7df7c5decf8e100)

```lean
theorem riemannHypothesis : RiemannHypothesis := New.zeta_zeros_on_line New.grh
```

Mathlib’s proposition says every nontrivial zero of the Riemann zeta function has real part one half. The definition excludes the negative even integers and the pole at 1. The dependency audit followed the theorem’s statement and proof term and found exactly `Classical.choice`, `Quot.sound` and `propext`. A small matching challenge passed. Changing its statement to a different well-formed type made the same checker reject it with exit **1**. [Theorem](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/src/Main.lean#L4) · [Mathlib definition](https://github.com/leanprover-community/mathlib4/blob/56a005855ea17e0b0958f73ec801ae140b0a1679/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L182-L186) · [Clean control](logs/control-valid.stdout.txt) · [Changed-statement control](logs/control-invalid.stderr.txt)

This replay checks the published export of the compact rewrite of Alpöge’s formal proof. It does not check the readable rewrite, a separate edition at the same source commit. It relies on the checker applying Lean’s rules correctly and on Mathlib’s definitions expressing the intended mathematics. We did not build or run the upstream Lean project, regenerate the export or replay the original long edition. The prose explanation follows the readable rewrite. No human mathematician has reviewed this explanation.

## Run the same check

1. Use a fresh private Linux CPU Colab notebook with at least **8 GiB of available RAM** and **8.81 GiB of free scratch**. Git, a C compiler, GNU time at `/usr/bin/time` and either `zstd` or Python’s `zstandard` module must be available. The setup downloads roughly **711 MB** of proof data and the decoded files total **5.53 GB**. The runner builds the pinned Rust checker. Keep the runtime and outputs private during the run.
2. From the `replay` directory, verify the five UTF-8 source files with `sha256sum --check COLAB-CELL-SHA256SUMS.txt COLAB-FIXTURE-REPAIR-SHA256SUMS.txt`. Paste each file into its own cell in this order: `CELL-01-REPLAY-SETUP.py`, `CELL-02-AXIOM-AUDIT.py`, `CELL-03-RUN-AND-SAVE.py`. Run each once. When prompted, enter `PRIVATE CPU` and leave the optional metadata blank. This historical first attempt should stop at the old fixture’s `unknown key (byte 14)` parser error (checker exit **3**), before downloading the proof. Save its `REPLAY_RESULT_SHA256`. Stop if the first result differs.
3. In the same runtime paste and run `CELL-02B-AXIOM-AUDIT-REPAIR.py` and then `CELL-04-FIXTURE-REPAIR.py`. Supply the failed receipt’s hash when asked. If the runner cannot recover the notebook source hashes, compare the saved source with the manifests before entering `VERIFIED SOURCES`. Enter `PRIVATE CPU` and leave the optional metadata blank. Expect the corrected controls, five justified statements, three axioms and `REPLAY_STATUS PASS`. Save the receipt, its hash and the logs, then disconnect your runtime.

## Evidence from this run

[Public receipt](receipt.json) · [Checker stdout](logs/proof-comparison.stdout.txt) · [Checker stderr](logs/proof-comparison.stderr.txt) · [Timing](logs/proof-comparison.time.txt) · [Original cell fingerprints](COLAB-CELL-SHA256SUMS.txt) · [Repair cell fingerprints](COLAB-FIXTURE-REPAIR-SHA256SUMS.txt)

The public receipt removes one optional metadata field, `provider_start_observation`. The private receipt’s SHA-256 is `269ea71d1b9899c0309cac03e0b730b07b158a83cb7a0250f787abac79070176`. The saved notebook supplied the seven log bodies, all of which match the receipt’s recorded lengths and hashes. The original ZIP was unavailable. The receipt’s two null IPython source fingerprints reflect how the launcher executed the uploaded bytes. Its saved output separately recorded the two continuation payload hash matches. [Repository fingerprints](../SHA256SUMS) · [Licence](../LICENSE.md)
