"""Check approximate label clearance and explicit zero-to-label associations in the generated SVGs."""

from argparse import ArgumentParser
from io import BytesIO
from itertools import combinations, pairwise
from math import hypot
from pathlib import Path
import re
import sys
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


def distance_to_box(point, box):
    x, y = point
    return hypot(max(box[0] - x, 0, x - box[2]), max(box[1] - y, 0, y - box[3]))


def point_segment_distance(point, segment):
    x1, y1, x2, y2 = segment
    dx, dy = x2 - x1, y2 - y1
    length_sq = dx * dx + dy * dy
    position = max(0, min(1, ((point[0] - x1) * dx + (point[1] - y1) * dy) / length_sq)) if length_sq else 0
    return hypot(point[0] - x1 - position * dx, point[1] - y1 - position * dy)


def segment_distance(first, second):
    x1, y1, x2, y2 = first
    x3, y3, x4, y4 = second
    dx, dy, ex, ey = x2 - x1, y2 - y1, x4 - x3, y4 - y3
    denominator = dx * ey - dy * ex
    if denominator:
        along_first = ((x3 - x1) * ey - (y3 - y1) * ex) / denominator
        along_second = ((x3 - x1) * dy - (y3 - y1) * dx) / denominator
        if 0 <= along_first <= 1 and 0 <= along_second <= 1:
            return 0
    return min(point_segment_distance(first[:2], second), point_segment_distance(first[2:], second),
               point_segment_distance(second[:2], first), point_segment_distance(second[2:], first))


def zero_label_findings(labels, circles, leaders, nonleader_strokes):
    # Derive ordinals from the plotted dots, independently of the annotation metadata.
    if len(circles) != 10 or len({point[1] for point in circles}) != 10 or len({point[0] for point in circles}) != 1:
        yield "expected ten distinct zero dots on one vertical line"
        return
    ordered = sorted(circles, key=lambda point: point[1], reverse=True)
    for ordinal, name in ((1, "1st"), (10, "10th")):
        matching = [(raw, box) for raw, box in labels if label_text(raw).startswith(name + " · ")]
        if len(matching) != 1:
            yield f"expected one {name} zero label"
            continue
        _, box = matching[0]
        target = ordered[ordinal - 1]
        other = [point for index, point in enumerate(ordered) if index != ordinal - 1]
        anchor = box[0], (box[1] + box[3]) / 2
        distance = lambda point, dot: hypot(point[0] - dot[0], point[1] - dot[1])
        if distance(anchor, target) >= min(distance(anchor, dot) for dot in other):
            yield f"{name} label is closer to another dot than its named zero"
        cues = leaders.get(name, [])
        if len(cues) != 1:
            yield f"expected one explicit {name} zero leader"
            continue
        pieces, leader_radius = cues[0]
        dot_end, label_end = pieces[0][:2], pieces[-1][2:]
        if abs(distance(dot_end, target) - target[2]) > .5:
            yield f"{name} leader does not start at its zero marker edge"
        if distance(dot_end, target) >= min(distance(dot_end, dot) for dot in other):
            yield f"{name} leader is closer to another dot than its named zero"
        if distance_to_box(label_end, box) > 8:
            yield f"{name} leader does not end beside its label"
        other_boxes = [candidate for raw, candidate in labels if not label_text(raw).startswith(name + " · ")]
        if distance_to_box(label_end, box) >= min(distance_to_box(label_end, candidate) for candidate in other_boxes):
            yield f"{name} leader ends closer to another label"
        for tag, other_pieces, radius in nonleader_strokes:
            if any(segment_distance(piece, other_piece) <= leader_radius + radius
                   for piece in pieces for other_piece in other_pieces):
                yield f"{name} leader crosses {tag} stroke"
        for x, y, radius in other:
            if any(point_segment_distance((x, y), piece) <= radius + leader_radius for piece in pieces):
                yield f"{name} leader crosses another zero marker"


def layout_findings(path):
    root = ET.parse(path).getroot()
    labels = []
    strokes = []
    circles = []
    leaders = {}
    nonleader_strokes = []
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
                pieces = segments(element, tag)
                strokes.append((tag, pieces, width / 2))
                if element.get("data-label-for"):
                    leaders.setdefault(element.get("data-label-for"), []).append((pieces, width / 2))
                else:
                    nonleader_strokes.append((tag, pieces, width / 2))
        elif tag == "circle":
            x, y, radius = (float(element.attrib[name]) for name in ("cx", "cy", "r"))
            if radius <= 0:
                raise ValueError("expected a positive marker radius")
            radius += float(element.get("stroke-width", "1")) / 2 if element.get("stroke", "none") != "none" else 0
            circles.append((x, y, radius))
        elif tag not in {"title", "desc"} or element.get("stroke", "none") != "none":
            raise ValueError(f"unsupported SVG element: {tag}")
    for (first, first_box), (second, second_box) in combinations(labels, 2):
        if max(first_box[0], second_box[0]) < min(first_box[2], second_box[2]) and max(first_box[1], second_box[1]) < min(first_box[3], second_box[3]):
            yield f"labels overlap: {first} / {second}"
    for value, box in labels:
        for tag, pieces, radius in strokes:
            if any(crosses(box, piece, radius) for piece in pieces):
                yield f"{tag} crosses label: {value}"
        for x, y, radius in circles:
            if distance_to_box((x, y), box) <= radius:
                yield f"circle crosses label: {value}"
    title = root.find(SVG + "title")
    if title is not None and title.text == "First ten nontrivial zeta zeros above the real axis":
        yield from zero_label_findings(labels, circles, leaders, nonleader_strokes)


def self_test():
    assert segment_distance((0, 0, 2, 2), (0, 2, 2, 0)) == 0
    assert segment_distance((0, 0, 2, 0), (0, 3, 2, 3)) == 3
    assert point_segment_distance((3, 4), (0, 0, 0, 0)) == 5
    figures = Path(__file__).resolve().parents[1] / "figures"
    matrix = (figures / "matrix-coefficient-steps-light.svg").read_bytes()
    assert not list(layout_findings(BytesIO(matrix))), "clean matrix chart failed"
    assert matrix.count(b'y="228"') == 1
    collision = matrix.replace(b'y="228"', b'y="201"', 1)
    assert any("labels overlap" in item for item in layout_findings(BytesIO(collision))), \
        "M6 text-on-text collision was accepted"
    for theme in ("light", "dark"):
        clean = (figures / f"first-ten-zeta-zeros-{theme}.svg").read_bytes()
        assert not list(layout_findings(BytesIO(clean))), f"clean {theme} zero chart failed"

        baseline = ET.fromstring(clean)
        for element in list(baseline):
            if element.get("data-label-for"):
                baseline.remove(element)
            elif element.tag == SVG + "text" and (element.text or "").startswith("10th"):
                element.set("y", "153")
        findings = list(layout_findings(BytesIO(ET.tostring(baseline))))
        assert "10th label is closer to another dot than its named zero" in findings, \
            f"the baseline {theme} ninth/tenth mislabel was accepted"

        first_collision = ET.fromstring(clean)
        first = next(element for element in first_collision.findall(SVG + "text")
                     if (element.text or "").startswith("1st"))
        first.set("x", "416")
        assert any("circle crosses label" in item for item in layout_findings(BytesIO(ET.tostring(first_collision)))), \
            f"the {theme} circle/text collision was accepted"

        first_wrong = ET.fromstring(clean)
        first = next(element for element in first_wrong.findall(SVG + "text")
                     if (element.text or "").startswith("1st"))
        first.set("y", "341.641")
        assert "1st label is closer to another dot than its named zero" in list(layout_findings(BytesIO(ET.tostring(first_wrong)))), \
            f"the {theme} first label was allowed to identify the second dot"

        wrong_leader = ET.fromstring(clean)
        leader = next(element for element in wrong_leader if element.get("data-label-for") == "10th")
        points = leader.get("points").split()
        points[0] = "421.4,142.363"
        leader.set("points", " ".join(points))
        assert "10th leader is closer to another dot than its named zero" in list(layout_findings(BytesIO(ET.tostring(wrong_leader)))), \
            f"the {theme} leader was allowed to identify the ninth dot"

        touches_guide = ET.fromstring(clean)
        leader = next(element for element in touches_guide if element.get("data-label-for") == "10th")
        points = leader.get("points").split()
        points[0] = "416,124.228"
        leader.set("points", " ".join(points))
        assert "10th leader crosses line stroke" in list(layout_findings(BytesIO(ET.tostring(touches_guide)))), \
            f"the {theme} leader was allowed to touch the critical-line stroke"

        crosses_marker = ET.fromstring(clean)
        leader = next(element for element in crosses_marker if element.get("data-label-for") == "10th")
        points = leader.get("points").split()
        points.insert(1, "416,142.363")
        leader.set("points", " ".join(points))
        assert "10th leader crosses another zero marker" in list(layout_findings(BytesIO(ET.tostring(crosses_marker)))), \
            f"the {theme} leader was allowed to cross the ninth dot"
    print("Self-test passed: clean charts pass; M6, baseline mislabels, circle/text collisions, shifted labels, wrong-dot leaders, guide contacts and marker crossings fail.")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="*", help="SVG files (default: all figures/*.svg)")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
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
