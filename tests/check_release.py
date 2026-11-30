# Check listed path mentions and file targets only. Use a browser to check rendered links.
"""Check pinned disclosures, listed targets, fingerprints and six local generators.

The six generators use the Python standard library for the repository's local outputs.
The historical replay has a separate procedure for downloading proof exports,
building the Rust checker and running it on the exported data. See replay/README.md.
"""

import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


TEST_DATA = Path(__file__).resolve().parent
PATH_CHARACTER = r"[\w./%-]"
INDEX = re.compile(r"\]\((chapters/[^)]+)\)\.\s+Look for “([^”]+)”")
GAP_SECTION = re.compile(r"^## Chapter (\d+)\s*$", re.M)
GAP_COUNT = re.compile(r'The phrase “the source” appears (\d+) times? in the chapter\.')
PHRASE = re.compile(r"\bthe source\b", re.I)
DISCLOSURE_PAGES = frozenset((
    "README.md", "one-page.md", "ten-part-guide.md", "white-paper.md", "GAPS.md",
    "SOURCES.md", "calculations/README.md", "replay/README.md", "DERIVATIONS.md",
    "WHY-IT-MATTERS.md", "STUDY-GUIDE.md", "FIGURES.md", "OTHER-EXPLANATIONS.md",
    "calculations/LEDGER.md",
))


def text(path):
    return path.read_text(encoding="utf-8")


@cache
def directory_names(path):
    return {entry.name for entry in path.iterdir()}


def local_path(root, parent, relative):
    target = Path(os.path.normpath(parent / relative))
    current = root
    for part in target.relative_to(root).parts:
        if part not in directory_names(current):
            raise ValueError(f"missing path or incorrect case: {relative}")
        current /= part
    target.resolve().relative_to(root)
    return target


def fingerprints(root):
    paths = set()
    for number, line in enumerate(text(root / "SHA256SUMS").splitlines(), 1):
        row = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)
        if not row or row[2] in paths:
            raise ValueError(f"SHA256SUMS:{number}: malformed or repeated row")
        expected, name = row.groups()
        target = local_path(root, root, name)
        if hashlib.sha256(target.read_bytes()).hexdigest() != expected:
            raise ValueError(f"SHA256SUMS:{number}: fingerprint differs for {name}")
        paths.add(name)
    if not paths:
        raise ValueError("SHA256SUMS has no rows")
    return len(paths)


def index_phrases(root):
    contents = text(root / "DERIVATIONS.md")
    pointers = INDEX.findall(contents)
    if not pointers or len(pointers) != contents.count("Look for “"):
        raise ValueError("DERIVATIONS.md: missing or malformed chapter pointer")
    for path, phrase in pointers:
        if phrase not in text(local_path(root, root, path)):
            raise ValueError(f"{path}: missing index phrase {phrase!r}")
    return len(pointers)


def gap_phrase_counts(root):
    chapters = {}
    for chapter in (root / "chapters").glob("*.md"):
        label = int(chapter.name.split("-", 1)[0])
        chapters[label] = chapters.get(label, 0) + len(PHRASE.findall(text(chapter)))
    sections = GAP_SECTION.split(text(root / "GAPS.md"))[1:]
    numbers = [int(number) for number in sections[::2]]
    if not numbers or sorted(numbers) != sorted(chapters):
        raise ValueError("GAPS.md: expected one phrase count per chapter")
    for number, body in zip(numbers, sections[1::2], strict=True):
        declared = GAP_COUNT.findall(body)
        if len(declared) != 1 or int(declared[0]) != chapters[number]:
            raise ValueError(f"GAPS.md: chapter {number} states {declared}, counted {chapters[number]}")
    return len(numbers)


def disclosures(root):
    expected = (TEST_DATA / "expected_readme_opening.txt").read_bytes()
    if not expected or not (root / "README.md").read_bytes().startswith(expected):
        raise ValueError("README.md: opening differs from the approved bytes")
    pages = json.loads(text(TEST_DATA / "expected_disclosures.json"))
    if not isinstance(pages, dict) or set(pages) != DISCLOSURE_PAGES:
        raise ValueError("expected_disclosures.json: expected all 14 named reader entry pages")
    for page, lines in pages.items():
        if (not isinstance(lines, list) or not lines
                or any(not isinstance(line, str) or not line.strip()
                       or line.splitlines() != [line] for line in lines)
                or len(lines) != len(set(lines))):
            raise ValueError(f"{page}: expected distinct nonempty disclosure lines")
        actual = text(local_path(root, root, page)).splitlines()
        for line in lines:
            if actual.count(line) != 1:
                raise ValueError(f"{page}: approved disclosure line missing, changed or repeated")
    return len(pages)


def expected_paths(root):
    pages = json.loads(text(TEST_DATA / "expected_paths.json"))
    if not pages:
        raise ValueError("no expected paths are listed")
    count = 0
    for page, paths in pages.items():
        source = local_path(root, root, page)
        body = text(source)
        if not paths or len(paths) != len(set(paths)):
            raise ValueError(f"{page}: empty or repeated expected paths")
        for path in paths:
            mention = rf"(?<!{PATH_CHARACTER}){re.escape(path)}(?!{PATH_CHARACTER})"
            if not re.search(mention, body):
                raise ValueError(f"{page}: expected path no longer mentioned: {path}")
            try:
                if not local_path(root, source.parent, path).is_file():
                    raise ValueError("target is not a file")
            except (OSError, ValueError) as error:
                raise ValueError(f"{page}: {path}: {error}") from error
            count += 1
    return count


def generated_output(root, work, script, *arguments):
    result = subprocess.run(
        [sys.executable, "-B", str(root / "calculations" / script), *map(str, arguments)],
        cwd=work, env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        capture_output=True, timeout=60,
    )
    if result.returncode:
        raise ValueError(f"{script} exited {result.returncode}: {result.stderr.decode(errors='replace')}")
    return result.stdout


def matching_output(actual, target, label):
    if actual.replace(b"\r\n", b"\n") != target.read_bytes().replace(b"\r\n", b"\n"):
        raise ValueError(f"{label}: output differs from {target.name}")


def figure_outputs(root, generated, patterns):
    expected = {path.name for pattern in patterns for path in (root / "figures").glob(pattern)}
    actual = {path.relative_to(generated).as_posix() for path in generated.rglob("*") if path.is_file()}
    if not expected or actual != expected:
        raise ValueError(f"{generated.name}: figure inventory differs; "
                         f"missing={sorted(expected - actual)}, extra={sorted(actual - expected)}")
    for name in sorted(expected):
        if (generated / name).read_bytes() != (root / "figures" / name).read_bytes():
            raise ValueError(f"{generated.name}: generated figure differs from figures/{name}")


def calculation_outputs(root):
    examples = {
        "count_subgroups.py": "field-counts.txt",
        "check_matrix.py": "matrix.txt",
        "check_local_examples.py": "local-examples.txt",
    }
    with tempfile.TemporaryDirectory(prefix="riemann-release-check-") as temporary:
        work = Path(temporary)
        for script, output in examples.items():
            matching_output(generated_output(root, work, script),
                            root / "calculations" / output, script)
        inventory = work / "source-block-inventory.csv"
        generated_output(root, work, "build_block_inventory.py", "--output", inventory)
        if inventory.read_bytes() != (root / "calculations" / inventory.name).read_bytes():
            raise ValueError(f"build_block_inventory.py: output differs from {inventory.name}")
        bundles = (
            ("rebuild_public_figures.py", "public-figures.txt", "public-figures",
             ("prime-count-bound-*.svg", "first-ten-zeta-zeros-*.svg", "matrix-coefficient-steps-*.svg")),
            ("rebuild_chapter_figures.py", "chapter-figures.txt", "chapter-figures", ("chapter-*.svg",)),
        )
        for script, output, directory, patterns in bundles:
            destination = work / directory
            matching_output(generated_output(root, work, script, "--output", destination),
                            root / "calculations" / output, script)
            figure_outputs(root, destination, patterns)
    return len(examples) + 1 + len(bundles)


def self_test():
    def rejected(label, check):
        try:
            check()
        except ValueError:
            return
        raise AssertionError(f"{label}: known-bad control was accepted")

    global TEST_DATA
    original_data = TEST_DATA
    cases = 0
    try:
        with tempfile.TemporaryDirectory(prefix="riemann-release-controls-") as temporary:
            root = Path(temporary)
            TEST_DATA = root / "tests"
            TEST_DATA.mkdir()
            opening = "Approved README opening.\n"
            (TEST_DATA / "expected_readme_opening.txt").write_text(opening, encoding="utf-8")
            required = ["Approved AI assistance disclosure.", "Approved proof and review limits."]
            pages = {page: required for page in sorted(DISCLOSURE_PAGES)}
            fixture = TEST_DATA / "expected_disclosures.json"
            fixture.write_text(json.dumps(pages), encoding="utf-8")
            for page in pages:
                target = root / page
                target.parent.mkdir(exist_ok=True, parents=True)
                target.write_text((opening if page == "README.md" else "")
                                  + "\n".join(required) + "\n", encoding="utf-8")
            directory_names.cache_clear()
            assert disclosures(root) == 14
            cases += 1
            for page in pages:
                target = root / page
                clean = target.read_bytes()
                for line in required:
                    target.write_bytes(clean.replace(line.encode(), b"Changed " + line.encode(), 1))
                    rejected(page, lambda: disclosures(root))
                    cases += 1
                target.write_bytes(clean)
            incomplete = dict(pages)
            incomplete.pop("replay/README.md")
            fixture.write_text(json.dumps(incomplete), encoding="utf-8")
            rejected("omitted disclosure page", lambda: disclosures(root))
            fixture.write_text(json.dumps(pages), encoding="utf-8")
            assert disclosures(root) == 14
            cases += 2
            saved = root / "output.txt"
            saved.write_bytes(b"Expected output.\n")
            matching_output(b"Expected output.\r\n", saved, "clean output")
            rejected("changed saved output", lambda: matching_output(b"Different.\n", saved, "control"))
            cases += 2
            figures, generated = root / "figures", root / "generated"
            figures.mkdir()
            generated.mkdir()
            name = "chapter-control-light.svg"
            (figures / name).write_bytes(b"<svg>approved</svg>\n")
            (generated / name).write_bytes((figures / name).read_bytes())
            figure_outputs(root, generated, ("chapter-*.svg",))
            (generated / name).write_bytes(b"<svg>altered</svg>\n")
            rejected("changed figure", lambda: figure_outputs(root, generated, ("chapter-*.svg",)))
            (generated / name).write_bytes((figures / name).read_bytes())
            (generated / "unexpected.svg").write_bytes(b"<svg/>\n")
            rejected("extra figure", lambda: figure_outputs(root, generated, ("chapter-*.svg",)))
            cases += 3
    finally:
        TEST_DATA = original_data
        directory_names.cache_clear()
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--self-test", action="store_true", help="run isolated clean and altered controls")
    options = parser.parse_args()
    if options.self_test:
        print(f"PASS self-test: {self_test()}")
        return 0
    root = options.root.resolve()
    checks = (
        ("fingerprints", fingerprints),
        ("disclosures", disclosures),
        ("index phrases", index_phrases),
        ("gap phrase counts", gap_phrase_counts),
        ("expected paths", expected_paths),
        ("calculation outputs", calculation_outputs),
    )
    failed = 0
    for label, check in checks:
        try:
            count = check(root)
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            print(f"FAIL {label}: {error}")
            failed += 1
        else:
            print(f"PASS {label}: {count}")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
