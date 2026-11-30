# Checks the pinned README opening, expected path mentions and files, fingerprints, index phrases,
# chapter counts, and calculated outputs. It does not check rendered links or prove the mathematics.

import argparse
from functools import cache
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


TEST_DATA = Path(__file__).resolve().parent
PATH_CHARACTER = r"[\w./%-]"
INDEX = re.compile(r"\]\((chapters/[^)]+)\)\.\s+Look for “([^”]+)”")
GAP_SECTION = re.compile(r"^## Chapter (\d+)\s*$", re.M)
GAP_COUNT = re.compile(r'The phrase “the source” appears (\d+) times? in the chapter\.')
PHRASE = re.compile(r"\bthe source\b", re.I)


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
    return len(expected)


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


def calculation_outputs(root):
    examples = {
        "count_subgroups.py": "field-counts.txt",
        "check_matrix.py": "matrix.txt",
        "check_local_examples.py": "local-examples.txt",
    }
    for script, output in examples.items():
        result = subprocess.run([sys.executable, "-B", f"calculations/{script}"], cwd=root,
                                capture_output=True, timeout=60)
        expected = (root / "calculations" / output).read_bytes()
        if result.returncode:
            raise ValueError(f"{script} exited {result.returncode}: {result.stderr.decode(errors='replace')}")
        if result.stdout.replace(b"\r\n", b"\n") != expected.replace(b"\r\n", b"\n"):
            raise ValueError(f"{script}: output differs from {output}")
    return len(examples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().root.resolve()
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
