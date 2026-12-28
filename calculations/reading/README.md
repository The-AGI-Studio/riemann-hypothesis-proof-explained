# Calculations for the reading edition

Use Python 3.11 or later with assertions enabled. The examples use the standard library. From the repository root run

```sh
python -B calculations/reading/first_term.py
python -B calculations/reading/class_average.py
python -B calculations/reading/run_all.py
```

The first command checks the [first term](../../reading/first-term.md) by testing every relevant divisor and square residue. The second checks the [class average](../../reading/school-class-average.md) examples and exponent calculations. The third runs 45 files with at most four workers. One additional check requires a separate copy of the public shorter source.

For all 46 files, obtain the [pinned GitHub archive](https://github.com/lsernau/grh-lean/archive/72fead102f663d5c7a407964a13dc0cf9d977207.tar.gz). Its required SHA-256 is `55b10ac94709eb3e00a3841b6c4e46c0ba6eefca9bda1f8f815f3b9630cfc3cd`. Keep the original archive and a matching extracted source tree. Supply the folder **containing** `grh/src` and the original tarball.

```sh
python -B calculations/reading/run_all.py --checkout /path/to/extracted-root --archive /path/to/source.tar.gz
```

The source-dependent check compares the Step 21 chapter fingerprint, 24 listed source ranges across 12 files, and the files in the pinned archive. It reads the archive without extracting it. The check rejects an archive with a different fingerprint even if GitHub has only changed the packaging.

For two negative controls run the following separately. Each should exit unsuccessfully when the faulty detector or missing source is encountered.

```sh
python -B calculations/reading/check_milestone_18_mixed_model.py --bypass-detector
python -B calculations/reading/run_all.py --archive missing.tar.gz
```

The examples include deliberate failures of weaker assumptions. Finite tests check individual calculations, not general theorems. These scripts never launch Lean. [Return to the reading edition](../../reading/README.md).
