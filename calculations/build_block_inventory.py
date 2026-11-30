"""List source blocks to be read for the calculation ledger."""

# SPDX-FileCopyrightText: 2026 The Million Dollar AI Studio Ltd.
# SPDX-License-Identifier: MIT

from argparse import ArgumentParser
import csv
from hashlib import sha256
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ENTRY_PAGES = (
    "README.md", "one-page.md", "STUDY-GUIDE.md", "ten-part-guide.md", "white-paper.md",
    "WHY-IT-MATTERS.md", "DERIVATIONS.md", "GAPS.md", "SOURCES.md", "OTHER-EXPLANATIONS.md",
    "FIGURES.md", "calculations/README.md", "calculations/LEDGER.md", "replay/README.md",
)
FENCE = re.compile(r"^ {0,3}(" + chr(96) + r"{3,}|~{3,})([^\n]*)$")
PARAGRAPH_FLAGS = re.compile(r"\b(?:comput\w*|multipl\w*|cancel\w*|count\w*|simplif\w*|example|gives|equal\w*)\b", re.I)
LINK_TARGET = re.compile(r"\]\([^\n)]*\)")


def blocks(lines):
    """Yield contiguous nonblank blocks, preserving blank lines inside fenced blocks."""
    first = None
    marker = None
    for index, line in enumerate(lines, 1):
        fence = FENCE.match(line)
        if marker is not None:
            if fence and fence[1][0] == marker[0] and len(fence[1]) >= len(marker) and not fence[2].strip():
                marker = None
            continue
        if not line.strip():
            if first is not None:
                yield first, index - 1
                first = None
            continue
        if first is None:
            first = index
        if fence:
            marker = fence[1]
    if marker is not None:
        raise ValueError(f"unclosed fence near line {first}")
    if first is not None:
        yield first, len(lines)


def hints(text):
    prose = LINK_TARGET.sub("]", text)
    flags = []
    if "$" in prose or chr(96)*3 + "math" in prose:
        flags.append("notation")
    if re.search(r"[0-9]", prose):
        flags.append("digits")
    if PARAGRAPH_FLAGS.search(prose):
        flags.append("calculation language")
    return "; ".join(flags)


def self_test():
    marker = chr(96)*3
    control = ["", "Paragraph", "", marker+"math", "1+2", "", "=3", marker, "", "End"]
    assert list(blocks(control)) == [(2, 2), (4, 8), (10, 10)]
    try:
        list(blocks([marker+"math", "1+2"]))
    except ValueError:
        pass
    else:
        raise AssertionError("broken fence control passed")
    assert not hints("[source](https://example.org/2#L25)")
    assert set(hints("For example $2+1$ gives 3").split("; ")) == {"notation", "digits", "calculation language"}


def inventory(directory):
    files = [p.relative_to(directory).as_posix() for p in sorted((directory/"chapters").glob("*.md"))]
    for name in [*ENTRY_PAGES, *files]:
        source = (directory / name).read_bytes()
        digest = sha256(source).hexdigest()
        lines = source.decode("utf-8").splitlines()
        ranges = list(blocks(lines))
        covered = {number for start, end in ranges for number in range(start, end+1)}
        assert all(number in covered for number, line in enumerate(lines, 1) if line.strip()), name
        for start, end in ranges:
            text = "\n".join(lines[start-1:end])
            yield (name, start, end, digest, hints(text), "UNCLASSIFIED")


def main():
    options = ArgumentParser(description=__doc__)
    options.add_argument("--output", type=Path, help="write CSV to this file")
    args = options.parse_args()
    self_test()
    rows = list(inventory(ROOT))
    columns = ("path", "start_line", "end_line", "file_sha256", "screening_hints", "manual_disposition")
    if args.output is None:
        csv.writer(sys.stdout, lineterminator="\n").writerows([columns, *rows])
    else:
        with args.output.open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream, lineterminator="\n").writerows([columns, *rows])
        print(f"{len(rows)} unclassified source blocks in {len({row[0] for row in rows})} Markdown files")


if __name__ == "__main__":
    main()
