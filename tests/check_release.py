"""Check the manuscript and its reproducible calculations without network access."""

import argparse
from functools import cache
import hashlib
import html
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"\]\(\s*|^ {0,3}\[[^\]]+\]:\s*")
HTML_TAG = re.compile(r"<(?:a|img|source)\b[^>]*>", re.I)
HTML_LINK = re.compile(r"""\s(href|src|srcset)\s*=\s*(["'])(.*?)\2""", re.I)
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


def markdown_lines(path):
    fence = ""
    for number, line in enumerate(text(path).splitlines(), 1):
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            yield number, line


@cache
def heading_ids(path):
    identifiers = set()
    for _, line in markdown_lines(path):
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if heading:
            title = re.sub(r"<[^>]+>|\]\([^)]*\)", "", html.unescape(heading[1]))
            base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            slug, counter = base, 0
            while slug in identifiers:
                counter += 1
                slug = f"{base}-{counter}"
            identifiers.add(slug)
        identifiers.update(re.findall(r"""<(?:a|span)\b[^>]*\b(?:id|name)=["']([^"']+)""", line))
    return identifiers


def destinations(line):
    for link in LINK.finditer(line):
        tail = line[link.end():]
        if tail.startswith("<"):
            path, close, _ = tail[1:].partition(">")
            if close:
                yield path
            continue
        depth = 0
        position = 0
        while position < len(tail):
            char = tail[position]
            if char.isspace() or (char == ")" and depth == 0):
                break
            if char == "\\" and position + 1 < len(tail):
                position += 2
                continue
            depth += (char == "(") - (char == ")")
            position += 1
        if position and depth == 0:
            yield re.sub(r"\\([()])", r"\1", tail[:position])
    for tag in HTML_TAG.findall(line):
        for attribute, _, value in HTML_LINK.findall(tag):
            if attribute.lower() == "srcset":
                for item in value.split(","):
                    if item.strip():
                        yield item.split()[0]
            else:
                yield value


def relative_links(root):
    count = 0
    for page in sorted(root.rglob("*.md")):
        for number, line in markdown_lines(page):
            for dest in destinations(line):
                uri = urlsplit(html.unescape(dest))
                if uri.scheme or uri.netloc:
                    continue
                try:
                    target = local_path(root, page.parent, unquote(uri.path)) if uri.path else page
                    if target.suffix.lower() == ".md" and uri.fragment:
                        if unquote(uri.fragment) not in heading_ids(target):
                            raise ValueError(f"missing fragment #{uri.fragment}")
                except (OSError, ValueError) as error:
                    raise ValueError(f"{page.relative_to(root)}:{number}: {dest}: {error}") from error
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
        ("index phrases", index_phrases),
        ("gap phrase counts", gap_phrase_counts),
        ("relative links and images", relative_links),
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
