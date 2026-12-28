"""Validate local reading-edition links, integrity and notebook hygiene. Never launches Colab."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
reading = root / "reading"
directories = [reading, root / "calculations/reading", root / "replay/original"]


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_target(page, link):
    if link.startswith(("https://", "http://")):
        return 0
    path, _, anchor = unquote(link).partition("#")
    dest = (page.parent / path).resolve() if path else page.resolve()
    require(dest.is_relative_to(root) and dest.is_file(), f"{page.name}: {link}")
    current = root
    for part in dest.relative_to(root).parts:
        require(part in {p.name for p in current.iterdir()}, f"case differs: {link}")
        current /= part
    if anchor and dest.suffix == ".md":
        headings = [re.sub(r"[^\w\s-]", "", l.lstrip("# ").strip().lower()).replace(" ", "-")
                    for l in dest.read_text(encoding="utf8").splitlines() if l.startswith("#")]
        require(anchor in headings, f"anchor missing: {page.name} -> {link}")
    return 1


def check_nb(data):
    require(set(data["metadata"]) == {"kernelspec"}, "unexpected metadata")
    require(len(data["cells"]) == 3, "expected intro and two code cells")
    for cell in data["cells"]:
        require(not cell.get("outputs") and not cell["metadata"] and
                cell.get("execution_count") is None, "unexpected state in notebook")
    for cell in data["cells"][1:]:
        require(cell["cell_type"] == "code", "missing code")
        ast.parse("".join(cell["source"]))


def must_fail(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise RuntimeError("negative control was accepted")


def check_step20(text):
    require("Historical review receipts are unavailable in this edition." in text,
            "Step 20 must disclose the missing historical review receipts")
    require(not re.search(r"\[ledger\]|review ledger|\b[0-9a-f]{8}\b|passed twice|scoped pass",
                          text, re.IGNORECASE), "Step 20 implies unsupported historical review")
    rows = re.findall(r"^\| (\d+)\. .*? \| (.*?) \| .+ \|$", text, re.MULTILINE)
    require([n for n, _ in rows] == [str(n) for n in range(1, 10)] and
            all("](" in cell for _, cell in rows), "Step 20 needs nine linked derivations")


def main():
    sums = {name: expected for expected, name in
            (s.split("  ", 1) for s in (root / "SHA256SUMS").read_text("utf8").splitlines())}
    pages = sorted(reading.glob("*.md"))
    step20 = (reading / "milestone-20-map.md").read_text("utf8")
    check_step20(step20)
    must_fail(check_step20, step20 + "\nSHA-256 prefixes resolve in the [review ledger][ledger].")
    must_fail(check_step20, step20 + "\nscoped pass 8772dba7.")
    must_fail(check_step20, step20.replace("| 9. ", "| 10. "))
    catalogue = (reading / "catalogue.md").read_text("utf8")
    require(len(pages) == 161, "unexpected reading list")
    for page in pages:
        if page.name not in {"README.md", "route.md", "evidence.md", "catalogue.md"}:
            require("](" + page.name + ")" in catalogue, f"uncatalogued {page.name}")
    local = 0
    files = [p for d in directories for p in d.iterdir() if p.is_file()]
    for file in files:
        name = file.relative_to(root).as_posix()
        require(sums.get(name) == digest(file), "fingerprint mismatch " + name)
        text = file.read_text(encoding="utf8")
        if file.suffix == ".md":
            require(text.count(chr(96)*3) % 2 == 0, "unpaired code fence " + name)
            links = re.findall(r"\]\(([^)]*)\)", text)
            links.extend(re.findall(r"(?m)^\[[^]\n]+\]:\s*(\S+)", text))
            local += sum(check_target(file, link) for link in links)
        if file.suffix == ".py":
            ast.parse(text)
    intro = reading / "README.md"
    check_target(intro, "paper.md")
    must_fail(check_target, intro, "nowhere-example.md")
    must_fail(check_target, intro, "paper.md#absent-heading")
    nb = json.loads((root / "replay/original/original-kernel.ipynb").read_bytes())
    check_nb(nb)
    nb["cells"][1]["outputs"] = [{"text": "example"}]
    must_fail(check_nb, nb)
    print(len(pages), "reading files,", len(files), "fingerprints,", local,
          "local link occurrences. Missing file, wrong anchor and saved output rejected.")


if __name__ == "__main__":
    main()
