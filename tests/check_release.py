"""Check the manuscript and its reproducible calculations without network access."""

import argparse
from functools import cache
import hashlib
import html
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


LINK = re.compile(r"\]\(\s*|^ {0,3}\[[^\]]+\]:\s*")
FENCE = re.compile(r"^(?: {0,3}> ?)* {0,3}(`{3,}|~{3,})(.*)$")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
HIDDEN_STYLE = re.compile(r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*hidden)\b", re.I)
DISCLOSURES = {
    "AI drafting": r"ai agents drafted (?:the guide|this explanation)",
    "compact proof replay": r"(?:ran one proof checker on the published compact export|"
                            r"replayed the published proof export of the rewrite’s separate compact edition with one checker)",
    "Lean build limitation": r"did not build the lean project",
    "partial source audit": r"(?:original-source audit is partial|have read only a small portion of those files)",
    "human review limitation": r"no human mathematician has reviewed (?:it|the explanation)",
}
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
    contents = visible_markdown(root / "DERIVATIONS.md")
    pointers = INDEX.findall(contents)
    if not pointers or len(pointers) != contents.count("Look for “"):
        raise ValueError("DERIVATIONS.md: missing or malformed chapter pointer")
    for path, phrase in pointers:
        if phrase not in visible_markdown(local_path(root, root, path)):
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
    in_comment = False
    for number, raw in enumerate(text(path).splitlines(), 1):
        marker = FENCE.match(raw)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
            yield number, ""
            continue
        if marker and not in_comment:
            fence = marker[1]
            yield number, ""
            continue
        parts = []
        tail = raw
        while tail:
            before, marker, tail = tail.partition("-->" if in_comment else "<!--")
            if not in_comment:
                parts.append(before)
            if marker:
                in_comment = not in_comment
        yield number, "".join(parts)


def visible_markdown(path):
    return "\n".join(line for _, line in markdown_lines(path))


class PageHTML(HTMLParser):
    """Read HTML attributes across lines and gather visible prose when requested."""

    def __init__(self, prose_only=False):
        super().__init__()
        self.prose_only = prose_only
        self.links = []
        self.identifiers = set()
        self.prose = []
        self.hidden_tag = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if self.prose_only:
            if self.hidden_tag:
                self.depth += tag == self.hidden_tag
            elif tag in {"details", "script", "style", "template"} or (
                tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
                            "param", "source", "track", "wbr"}
                and ("hidden" in attributes or HIDDEN_STYLE.search(attributes.get("style") or ""))
            ):
                self.hidden_tag, self.depth = tag, 1
            return
        if tag in {"a", "span"}:
            self.identifiers.update(attributes[name] for name in ("id", "name") if attributes.get(name))
        if tag in {"a", "img", "source"}:
            for name, value in attrs:
                if value and name in {"href", "src", "srcset"}:
                    if name == "srcset":
                        candidates = [item.split()[0] for item in value.split(",") if item.strip()]
                    else:
                        candidates = [value.strip()]
                    self.links.extend((self.getpos()[0], target) for target in candidates if target)

    def handle_endtag(self, tag):
        if tag == self.hidden_tag:
            self.depth -= 1
            if not self.depth:
                self.hidden_tag = None

    def handle_data(self, data):
        if self.prose_only and not self.hidden_tag:
            self.prose.append(data)


def disclosures(root):
    page = PageHTML(prose_only=True)
    lines = [CODE_SPAN.sub(" ", line) for _, line in markdown_lines(root / "README.md")
             if not line.startswith(("    ", "\t")) and not re.match(r"^ {0,3}\[[^\]]+\]:", line)]
    page.feed(re.sub(r"\]\([^\n)]*\)", "]", "\n".join(lines)))
    page.close()
    prose = " ".join("".join(page.prose).lower().split())
    missing = [label for label, pattern in DISCLOSURES.items() if not re.search(pattern, prose)]
    if missing:
        raise ValueError(f"README.md: missing visible {', '.join(missing)}")
    return len(DISCLOSURES)


@cache
def heading_ids(path):
    page = PageHTML()
    page.feed(visible_markdown(path))
    page.close()
    identifiers = page.identifiers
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


def relative_links(root):
    count = 0
    for page in sorted(root.rglob("*.md")):
        lines = [CODE_SPAN.sub(" ", line) for _, line in markdown_lines(page)]
        parsed = PageHTML()
        parsed.feed("\n".join(lines))
        parsed.close()
        links = [(number, dest) for number, line in enumerate(lines, 1) for dest in destinations(line)]
        for number, dest in links + parsed.links:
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
        ("disclosures", disclosures),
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
