"""Check label spacing and stroke clearance in the generated SVG figures."""

from argparse import ArgumentParser
from itertools import pairwise
from pathlib import Path
import re
from xml.etree import ElementTree as ET


SVG = "{http://www.w3.org/2000/svg}"
NUMBER = r"-?[0-9]+(?:\.[0-9]+)?"
PATH = re.compile(rf"M {NUMBER} {NUMBER}(?: L {NUMBER} {NUMBER})+(?: Z)?")
NUMBERED_LABEL = re.compile(r"^([0-9]+) +(?=[A-Za-z])")


def label_text(raw):
    # A numbered label and a visible middle dot remain separators after SVG collapses spaces.
    return re.sub(r" *· *", " · ", NUMBERED_LABEL.sub(r"\1 ", raw))


def label_box(element, value):
    x, y, size = (float(element.attrib[name]) for name in ("x", "y", "font-size"))
    # SVG uses system-ui. Approximate advances in em, not browser-specific glyph outlines.
    widths = {" ": .33, "i": .28, "l": .28, "I": .35, ".": .28, ",": .28,
              ":": .30, "m": .90, "w": .80, "M": .92, "W": .99}
    weight = int(element.attrib["font-weight"])
    width = sum(widths.get(char, .64 if char.isupper() else .58) for char in value)
    width *= size * (1.04 if weight >= 600 else 1)
    shift = {"start": 0, "middle": .5, "end": 1}[element.attrib["text-anchor"]]
    left = x - width * shift
    return left, y - .80 * size, left + width, y + .22 * size


def segments(element, tag):
    if tag == "line":
        return [tuple(float(element.attrib[name]) for name in ("x1", "y1", "x2", "y2"))]
    if tag == "rect":
        x, y, width, height = (float(element.get(name, "0")) for name in ("x", "y", "width", "height"))
        points = [(x, y), (x + width, y), (x + width, y + height), (x, y + height), (x, y)]
    elif tag == "polyline":
        points = [tuple(map(float, pair.split(","))) for pair in element.attrib["points"].split()]
    else:
        data = element.attrib["d"]
        if not PATH.fullmatch(data):
            raise ValueError("expected absolute M, L and optional Z in a generated path")
        coords = re.findall(NUMBER, data)
        points = [(float(x), float(y)) for x, y in zip(coords[::2], coords[1::2], strict=True)]
        if data.endswith(" Z"):
            points.append(points[0])
    return [first + second for first, second in pairwise(points)]


def crosses(box, segment, radius):
    # Clip the segment to the text box expanded by half the stroke width.
    x1, y1, x2, y2 = segment
    first, last = 0., 1.
    for start, end, low, high in ((x1, x2, box[0], box[2]), (y1, y2, box[1], box[3])):
        low, high = low - radius, high + radius
        if end == start:
            if not low <= start <= high:
                return False
            continue
        enter, leave = sorted(((low - start) / (end - start), (high - start) / (end - start)))
        first, last = max(first, enter), min(last, leave)
        if first > last:
            return False
    return True


def layout_findings(path):
    root = ET.parse(path).getroot()
    labels = []
    strokes = []
    if root.tag != SVG + "svg" or root.get("font-family") != "system-ui, sans-serif":
        raise ValueError("expected the generated SVG format")
    for element in root:
        tag = element.tag.removeprefix(SVG)
        if len(element) or {"transform", "style", "class", "dx", "dy", "textLength"} & element.attrib.keys():
            raise ValueError(f"unsupported layout in {tag}")
        if tag == "text":
            raw = element.text or ""
            if re.search(r" {2,}", label_text(raw)):
                yield f"label relies on repeated spaces: {raw}"
            labels.append((raw, label_box(element, " ".join(raw.split()))))
        elif tag in {"line", "path", "polyline", "rect"}:
            if element.get("stroke", "none") != "none":
                width = float(element.get("stroke-width", "1"))
                strokes.append((tag, segments(element, tag), width / 2))
        elif tag not in {"title", "desc", "circle"} or element.get("stroke", "none") != "none":
            raise ValueError(f"unsupported SVG element: {tag}")
    for value, box in labels:
        for tag, pieces, radius in strokes:
            if any(crosses(box, piece, radius) for piece in pieces):
                yield f"{tag} crosses label: {value}"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="*", help="SVG files (default: all figures/*.svg)")
    args = parser.parse_args()
    paths = args.paths or sorted((Path(__file__).resolve().parents[1] / "figures").glob("*.svg"))
    if not paths:
        parser.error("no SVG files to check")

    failed = False
    for path in paths:
        try:
            findings = list(layout_findings(path))
        except (ET.ParseError, KeyError, OSError, ValueError) as error:
            findings = [str(error)]
        for finding in findings:
            print(f"{path.name}: {finding}")
        failed |= bool(findings)
    print(f"{'FAIL' if failed else 'PASS'} figure layout: {len(paths)} SVG files")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
