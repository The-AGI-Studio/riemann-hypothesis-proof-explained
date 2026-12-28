"""Run the reading companion checks without installing anything or accessing a network."""
import argparse
import concurrent.futures
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
needs_archive = "check_milestone_02_long_forms.py"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", type=Path)
    parser.add_argument("--archive", type=Path)
    opts = parser.parse_args()
    if bool(opts.checkout) != bool(opts.archive):
        parser.error("Specify both source paths or neither")
    files = sorted(f for f in here.glob("*.py") if f.name != Path(__file__).name)
    if len(files) != 46 or needs_archive not in {f.name for f in files}:
        raise SystemExit("Unexpected file list. Verify against SHA256SUMS.")
    if not opts.checkout:
        files.remove(here / needs_archive)
        print("NOT RUN:", needs_archive, "requires both source paths")

    def run(f):
        args = ["--self-test"] if "required=True" in f.read_text("utf8") else []
        if f.name == needs_archive:
            args = [str(opts.checkout.resolve()), str(opts.archive.resolve())]
        proc = subprocess.run([sys.executable, "-X", "utf8", "-B", str(f), *args],
                              cwd=here, capture_output=True, encoding="utf8", timeout=120)
        return f.name, proc.returncode, proc.stdout, proc.stderr

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(run, files))
    failures = [name for name, rc, _, _ in results if rc]
    for name, rc, out, err in results:
        print(name, "FAIL" if rc else "PASS")
        if rc:
            print(out, err)
    print(len(files)-len(failures), "passed,", len(failures), "failed,", 46-len(files), "not run")
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
