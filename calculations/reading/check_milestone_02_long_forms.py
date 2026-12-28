"""Check the Step 21 finite examples and exact pinned source ranges."""
import argparse
import hashlib
import json
import re
import tarfile
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parents[2] / "reading"
COMMIT = "72fead102f663d5c7a407964a13dc0cf9d977207"
ARCHIVE_DIGEST = "55b10ac94709eb3e00a3841b6c4e46c0ba6eefca9bda1f8f815f3b9630cfc3cd"
LINK = re.compile(
    rf"github\.com/lsernau/grh-lean/blob/{COMMIT}/grh/src/([^#\s]+)#L(\d+)-L(\d+)"
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_receipt(checkout, archive_path):
    chapter = (HERE / "milestone-02-long-forms.md").read_bytes()
    source_map = (HERE / "milestone-02-long-forms-map.md").read_bytes()
    chapter_pin = re.search(rb"Chapter SHA-256 .([0-9a-f]{64}).", source_map)
    assert chapter_pin and chapter_pin[1].decode() == sha(chapter)
    archive_hash = sha(archive_path.read_bytes())
    assert archive_hash == ARCHIVE_DIGEST
    rows = LINK.findall(source_map.decode("utf-8"))
    assert rows and len(set(rows)) == len(rows)
    for path, start, end in LINK.findall(chapter.decode("utf-8")):
        assert any(
            path == mapped and int(first) <= int(start) <= int(end) <= int(last)
            for mapped, first, last in rows
        ), (path, start, end)
    files = {}
    with tarfile.open(archive_path, "r:gz") as archive:
        for path in dict.fromkeys(path for path, _, _ in rows):
            member = f"grh-lean-{COMMIT}/grh/src/{path}"
            stream = archive.extractfile(member)
            assert stream is not None
            data = stream.read()
            assert (checkout / "grh/src" / path).read_bytes() == data, path
            lines = data.splitlines(keepends=True)
            files[path] = {"sha256": sha(data), "lines": len(lines), "ranges": []}
            for _, start, end in (row for row in rows if row[0] == path):
                first, last = int(start), int(end)
                assert 1 <= first <= last <= len(lines), (path, first, last)
                digest = sha(b"".join(lines[first - 1:last]))
                files[path]["ranges"].append({"start": first, "end": last, "sha256": digest})
    return {
        "commit": COMMIT,
        "archive_sha256": archive_hash,
        "chapter_sha256": sha(chapter),
        "map_sha256": sha(source_map),
        "files": files,
    }


def controls(detector_disabled):
    def gram(a, b):
        return a * a * b * b

    y, z = Fraction(1, 2), Fraction(3)
    g1 = gram(y, z)
    g_twist = 36 * g1
    gamma = Fraction(1, 3)
    scaled = gamma**2 * g_twist
    volume_ratio = Fraction(1, 36)

    d, b, x1, m, t = 2500, 100, 2, 2, 3
    n_added = 1
    short = 2 * x1**2 * b**2
    cap = Fraction(4 * d, b**2)
    scalar = m**2 * t * x1

    # Saturate the two db allowances after bounding the completion cost.
    error = 100
    full_error = d * (error + 2 * b)

    # Two places above 2 may select different twists, both with odd moduli.
    place_twists = {("2", "a"): 3, ("2", "b"): 5, ("3", "a"): 4}
    cases = (
        ("basis rank", 1 + 1 == 2, 1 + 0 == 2),
        ("squared metric", g1 == Fraction(9, 4), y * z == Fraction(9, 4)),
        ("two index factors", g1 * 2**2 == 9, g1 * 2 == 9),
        ("inverse volume", scaled * gamma**-2 * volume_ratio == g1,
         scaled * gamma**-2 / volume_ratio == g1),
        ("reverse gamma scale", scaled * gamma**-2 * volume_ratio == g1,
         scaled * gamma**-1 * volume_ratio == g1),
        ("one twist per prime place", len(place_twists) == 3,
         len({prime: twist for (prime, _), twist in place_twists.items()}) == 3),
        ("scalar square", 2 * scalar == 48, scalar == 48),
        ("completion rank", n_added <= cap, n_added + 1 <= cap),
        ("completion size", n_added * (short + b) <= d * b,
         4 * n_added * (short + b) <= d * b),
        ("two db charges", full_error == 3 * d * error,
         d * (error + b) == full_error),
    )
    for name, clean, weakened in cases:
        assert clean, f"clean control failed: {name}"
        if name == "inverse volume" and detector_disabled:
            weakened = True
        assert not weakened, f"weakened control accepted: {name}"
    return len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--manifest", action="store_true")
    parser.add_argument("--disable-detector", action="store_true")
    args = parser.parse_args()
    tested = controls(args.disable_detector)
    receipt = source_receipt(args.checkout, args.archive)
    if args.manifest:
        print(json.dumps(receipt, indent=2, ensure_ascii=False))
    else:
        files = receipt["files"]
        ranges = sum(len(file["ranges"]) for file in files.values())
        print(f"{tested} clean and {tested} weakened controls, {ranges} ranges in {len(files)} files.")


if __name__ == "__main__":
    main()
