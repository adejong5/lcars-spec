#!/usr/bin/env python3
"""Measures an SVG drawing of an LCARS screen against the numbers in the specification.

    python3 measure.py screen.svg --width-mm 217 --distance-m 0.7 --look classic --theme tng-2369
    python3 measure.py --contrast FF9900 000000

It needs Python 3 and nothing else. Lines start with:

    FAIL   breaks a "must"
    CHECK  outside a "should", or something only a person can settle
    PASS   measured, and within the limit
    INFO   a measurement with no limit, or a check that could not be made

It fails (exit 1) only when there is a FAIL.

Marks in the drawing make the results exact. Put data-part on an element, or on a <g> around it:

    data-part="control"   everything that can be pressed, one <g> for each control. Add
                          data-state="unavailable" to one that cannot be used
    data-part="code"      decorative text, and filler blocks with it
    data-part="title"     the screen's title
    data-part="note"      a label or outline that is not part of the screen. It is left out

Text widths are estimated from the typeface Antonio, so edges and overlaps are close, not exact.
What it cannot see: whether the layout suits the question, elbow proportions, gap sizes, alignment,
motion and behavior. Look at the drawing for those that show.
"""
import argparse, glob, json, math, os, re, sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
TOKENS = os.path.join(HERE, "..", "references", "tokens")
CAP = 0.859  # Antonio's cap height, as a share of its font size (T1)
# Antonio's letter widths at normal weight, in hundredths of the font size.
WIDTHS = {c: w for w, chars in {
    20: "'`", 23: ",", 24: "I: ", 25: "ijl", 26: "!.|", 27: "();", 29: "t", 31: "rT[]", 32: "f{}",
    33: "z+", 34: "LZ-", 35: "=", 36: 'F"/<>\\', 37: "xE_–", 38: "vy", 39: "sX$", 40: "SY", 41: "²",
    42: "0123456789#?³", 43: "ceJV*", 44: "akAKP", 45: "goBC^°", 46: "bdpqGOQR", 47: "hnuDU&",
    48: "H", 50: "N", 55: "~", 56: "…", 57: "w", 63: "M", 65: "W", 70: "m", 74: "@", 106: "%",
}.items() for c in chars}
NAMED = {"black": "#000000", "white": "#ffffff", "red": "#ff0000", "gray": "#808080", "grey": "#808080"}
INHERITED = ("fill", "stroke", "font-size", "text-anchor", "letter-spacing", "display", "visibility",
             "fill-opacity", "data-part", "data-state")
SKIP = {"defs", "title", "desc", "metadata", "style", "symbol", "clipPath", "mask", "marker"}


# Colors

def rgb(value):
    value = NAMED.get(value.strip().lower(), value.strip())
    m = re.fullmatch(r"#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value)
    if m:
        h = m[1] if len(m[1]) == 6 else "".join(c * 2 for c in m[1])
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"rgb\(\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)\s*\)", value)
    return tuple(int(x) for x in m.groups()) if m else None


def hexa(c):
    return "#%02X%02X%02X" % tuple(round(x) for x in c)


def luminance(c):
    def linear(x):
        x /= 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * linear(c[0]) + 0.7152 * linear(c[1]) + 0.0722 * linear(c[2])


def contrast(a, b):
    a, b = sorted((luminance(a), luminance(b)), reverse=True)
    return (a + 0.05) / (b + 0.05)


# Shapes

def number(value, whole=0.0):
    m = re.match(r"\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)\s*(%?)", value or "")
    return 0.0 if not m else float(m[1]) * (whole / 100 if m[2] else 1)


def times(m, n):
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f)


def transform(text):
    m = (1, 0, 0, 1, 0, 0)
    for name, args in re.findall(r"(\w+)\s*\(([^)]*)\)", text or ""):
        v = [float(x) for x in re.findall(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?", args)]
        if name == "translate":
            n = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale":
            n = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate":
            r = math.radians(v[0])
            n = (math.cos(r), math.sin(r), -math.sin(r), math.cos(r), 0, 0)
            if len(v) == 3:
                n = times(times((1, 0, 0, 1, v[1], v[2]), n), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == "matrix":
            n = tuple(v)
        else:
            continue
        m = times(m, n)
    return m


def apply(m, p):
    return m[0] * p[0] + m[2] * p[1] + m[4], m[1] * p[0] + m[3] * p[1] + m[5]


def ellipse(cx, cy, rx, ry, start=0.0, end=2 * math.pi, steps=24):
    return [(cx + rx * math.cos(start + (end - start) * i / steps),
             cy + ry * math.sin(start + (end - start) * i / steps)) for i in range(steps + 1)]


def arc(p, rx, ry, tilt, large, sweep, q, steps=12):
    """An SVG arc as points, by the conversion in the SVG specification."""
    rx, ry = abs(rx), abs(ry)
    if not rx or not ry or p == q:
        return [q]
    t = math.radians(tilt)
    c, s = math.cos(t), math.sin(t)
    dx, dy = (p[0] - q[0]) / 2, (p[1] - q[1]) / 2
    x, y = c * dx + s * dy, -s * dx + c * dy
    k = x * x / rx ** 2 + y * y / ry ** 2
    if k > 1:
        rx, ry = rx * math.sqrt(k), ry * math.sqrt(k)
    n = rx ** 2 * ry ** 2 - rx ** 2 * y * y - ry ** 2 * x * x
    f = math.sqrt(max(0, n / (rx ** 2 * y * y + ry ** 2 * x * x))) * (-1 if large == sweep else 1)
    u, v = f * rx * y / ry, -f * ry * x / rx
    cx, cy = c * u - s * v + (p[0] + q[0]) / 2, s * u + c * v + (p[1] + q[1]) / 2
    a = math.atan2((y - v) / ry, (x - u) / rx)
    d = math.atan2((-y - v) / ry, (-x - u) / rx) - a
    if sweep and d < 0:
        d += 2 * math.pi
    if not sweep and d > 0:
        d -= 2 * math.pi
    out = []
    for i in range(1, steps + 1):
        w = a + d * i / steps
        ex, ey = rx * math.cos(w), ry * math.sin(w)
        out.append((c * ex - s * ey + cx, s * ex + c * ey + cy))
    return out


def path(d):
    """A path as a list of closed outlines."""
    parts = re.findall(r"([MmLlHhVvCcSsQqTtAaZz])([^MmLlHhVvCcSsQqTtAaZz]*)", d or "")
    outlines, here, start, last = [], (0.0, 0.0), (0.0, 0.0), None
    size = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7}
    num = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
    for command, args in parts:
        kind, relative = command.upper(), command.islower()
        if kind == "Z":
            here, last = start, None
            continue
        if kind == "A":  # the two flags may be written with no space after them
            found = re.findall(rf"({num})[\s,]*({num})[\s,]*({num})[\s,]*([01])[\s,]*([01])[\s,]*({num})[\s,]*({num})", args)
            v = [float(x) for group in found for x in group]
        else:
            v = [float(x) for x in re.findall(num, args)]
        for i in range(0, len(v) - size[kind] + 1, size[kind]):
            a = v[i:i + size[kind]]
            ox, oy = here if relative else (0.0, 0.0)
            if kind == "M" and i == 0:
                here = start = (a[0] + ox, a[1] + oy)
                outlines.append([here])
                last = None
                continue
            if not outlines:
                break
            if not outlines[-1] or here == start and outlines[-1][-1] != here:
                outlines.append([here])
            if kind in "ML":
                points, control = [(a[0] + ox, a[1] + oy)], None
            elif kind == "H":
                points, control = [(a[0] + ox, here[1])], None
            elif kind == "V":
                points, control = [(here[0], a[0] + oy)], None
            elif kind == "A":
                points = arc(here, a[0], a[1], a[2], a[3], a[4], (a[5] + ox, a[6] + oy))
                control = None
            else:
                pairs = [(a[j] + ox, a[j + 1] + oy) for j in range(0, len(a), 2)]
                if kind in "ST":
                    pairs.insert(0, (2 * here[0] - last[0], 2 * here[1] - last[1]) if last else here)
                control, curve, points = pairs[-2], [here] + pairs, []
                for j in range(1, 13):
                    layer = curve
                    while len(layer) > 1:
                        layer = [(p[0] + (q[0] - p[0]) * j / 12, p[1] + (q[1] - p[1]) * j / 12)
                                 for p, q in zip(layer, layer[1:])]
                    points.append(layer[0])
            last = control
            outlines[-1].extend(points)
            here = points[-1]
    return outlines


def inside(outlines, x, y):
    if not outlines:
        return False
    winding = 0
    for points in outlines:
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if (y1 <= y) != (y2 <= y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                winding += 1 if y2 > y1 else -1
    return winding != 0


def box(outlines):
    xs, ys = zip(*(p for points in outlines for p in points))
    return min(xs), min(ys), max(xs), max(ys)


def union(boxes):
    a, b, c, d = zip(*boxes)
    return min(a), min(b), max(c), max(d)


# Reading the drawing

class Drawing:
    def __init__(self, file):
        root = ET.parse(file).getroot()
        view = [float(x) for x in re.split(r"[\s,]+", root.get("viewBox", "").strip()) if x]
        self.x, self.y, self.w, self.h = view if len(view) == 4 else (0, 0, number(root.get("width")), number(root.get("height")))
        if not self.w or not self.h:
            sys.exit(f"{file}: the drawing has no viewBox and no size")
        self.shapes, self.texts, self.controls = [], [], {}
        self.unread, self.effects, self.marked = set(), set(), False
        self.walk(root, (1, 0, 0, 1, 0, 0), {}, 1.0, None)

    def walk(self, node, matrix, style, alpha, control):
        if not isinstance(node.tag, str):
            return
        tag = node.tag.split("}")[-1]
        if tag in ("linearGradient", "radialGradient", "filter", "pattern"):
            self.effects.add(tag)
        fonts_only = tag == "style" and not re.sub(r"/\*.*?\*/|@font-face\s*\{[^}]*\}", "", node.text or "", flags=re.S).strip()
        if tag == "style" and not fonts_only or node.get("class") or tag in ("use", "image", "foreignObject", "switch"):
            self.unread.add("class" if node.get("class") else tag)
        if tag in SKIP:
            for child in node:
                if tag == "defs":
                    self.walk(child, matrix, dict(style, display="none"), alpha, control)
            return
        own = {k: v for k, v in node.attrib.items() if k in INHERITED or k == "opacity"}
        own.update((k.strip(), v.strip()) for k, _, v in
                   (item.partition(":") for item in node.get("style", "").split(";") if ":" in item))
        alpha *= number(own.get("opacity", "1"), 1)
        style = {**style, **{k: v for k, v in own.items() if k in INHERITED}}
        matrix = times(matrix, transform(node.get("transform")))
        if node.get("data-part"):
            self.marked = True
            if node.get("data-part") == "control":
                control = len(self.controls)
                self.controls[control] = {"shapes": [], "names": [], "state": style.get("data-state")}
        hidden = style.get("display") == "none" or style.get("visibility") == "hidden"
        if hidden or style.get("data-part") == "note":
            return
        if tag == "text":
            self.text(node, matrix, style, alpha, control)
            return
        outlines = self.outline(tag, node)
        if outlines:
            self.shape([[apply(matrix, p) for p in o] for o in outlines if o], style, alpha, control, tag)
        for child in node:
            self.walk(child, matrix, style, alpha, control)

    def outline(self, tag, node):
        def get(name, whole=0.0):
            return number(node.get(name), whole)
        if tag == "rect":
            x, y, w, h = get("x", self.w), get("y", self.h), get("width", self.w), get("height", self.h)
            rx, ry = node.get("rx"), node.get("ry")
            rx, ry = number(rx if rx is not None else ry), number(ry if ry is not None else rx)
            rx, ry = min(rx, w / 2), min(ry, h / 2)
            if not w or not h:
                return []
            if not rx:
                return [[(x, y), (x + w, y), (x + w, y + h), (x, y + h)]]
            q = math.pi / 2
            return [sum((ellipse(cx, cy, rx, ry, a * q, (a + 1) * q, 6) for cx, cy, a in (
                (x + w - rx, y + ry, 3), (x + w - rx, y + h - ry, 0), (x + rx, y + h - ry, 1), (x + rx, y + ry, 2))), [])]
        if tag == "circle":
            return [ellipse(get("cx"), get("cy"), get("r"), get("r"))]
        if tag == "ellipse":
            return [ellipse(get("cx"), get("cy"), get("rx"), get("ry"))]
        if tag in ("polygon", "polyline"):
            v = [float(x) for x in re.findall(r"[-+]?(?:\d+\.?\d*|\.\d+)", node.get("points", ""))]
            return [list(zip(v[::2], v[1::2]))] if v else []
        if tag == "line":
            return [[(get("x1"), get("y1")), (get("x2"), get("y2"))]]
        return path(node.get("d")) if tag == "path" else []

    def shape(self, outlines, style, alpha, control, tag):
        fill = style.get("fill", "#000")
        alpha *= number(style.get("fill-opacity", "1"), 1)
        filled = fill != "none" and alpha > 0 and tag != "line"
        if fill.startswith("url("):
            self.effects.add("url fill")
        color = rgb(fill) if filled else None
        if filled and color is None and not fill.startswith("url("):
            self.unread.add(f"color {fill}")
        stroke = style.get("stroke", "none")
        if not filled and stroke == "none":
            return
        shape = {"outlines": outlines, "box": box(outlines), "color": color, "alpha": alpha,
                 "filled": filled, "line": rgb(stroke) if stroke != "none" else None}
        self.shapes.append(shape)
        if control is not None:
            self.controls[control]["shapes"].append(shape)

    def text(self, node, matrix, style, alpha, control):
        def runs(element, x, y, style):
            pieces = [(element.text, x, y, style)]
            for child in element:
                own = {k: v for k, v in child.attrib.items() if k in INHERITED}
                own.update((k.strip(), v.strip()) for k, _, v in
                           (i.partition(":") for i in child.get("style", "").split(";") if ":" in i))
                inner = {**style, **own}
                cx = number(child.get("x"), self.w) if child.get("x") else None
                cy = number(child.get("y"), self.h) if child.get("y") else y
                cy += number(child.get("dy"))
                pieces.append((child.text, cx if cx is not None else None, cy, inner))
                y = cy
                pieces.append((child.tail, None, y, style))
            return pieces
        joined = []
        for words, x, y, st in runs(node, number(node.get("x"), self.w), number(node.get("y"), self.h), style):
            words = re.sub(r"\s+", " ", words or "")
            if not words.strip():
                continue
            if x is None and joined and joined[-1][2] == y and joined[-1][3].get("font-size") == st.get("font-size"):
                joined[-1][0] += words
            else:
                if x is None:
                    x = joined[-1][1] if joined else number(node.get("x"), self.w)
                joined.append([words, x, y, st])
        scale = math.sqrt(abs(matrix[0] * matrix[3] - matrix[1] * matrix[2]))
        for words, x, y, st in joined:
            words = words.strip()
            size = number(st.get("font-size", "16"))
            width = sum(WIDTHS.get(c, 45) for c in words) / 100 * size + number(st.get("letter-spacing")) * len(words)
            left = x - {"end": width, "middle": width / 2}.get(st.get("text-anchor"), 0)
            corners = [apply(matrix, p) for p in ((left, y - CAP * size), (left + width, y - CAP * size),
                                                  (left + width, y), (left, y))]
            text = {"words": words, "cap": CAP * size * scale, "corners": corners, "box": box([corners]),
                    "color": rgb(st.get("fill", "#000")), "part": st.get("data-part"), "control": control,
                    "alpha": alpha * number(st.get("fill-opacity", "1"), 1), "after": len(self.shapes)}
            self.texts.append(text)
            if control is not None:
                self.controls[control]["names"].append(words)

    def top(self, x, y, before=None):
        """The topmost filled shape at a point, or -1."""
        for i in range((len(self.shapes) if before is None else before) - 1, -1, -1):
            s = self.shapes[i]
            b = s["box"]
            if s["filled"] and b[0] <= x <= b[2] and b[1] <= y <= b[3] and inside(s["outlines"], x, y):
                return i
        return -1

    def color_at(self, x, y, before):
        """The color at a point, with see-through shapes mixed in, or None if it cannot be read."""
        color = (255.0, 255.0, 255.0)
        for s in self.shapes[:before]:
            b = s["box"]
            if s["filled"] and b[0] <= x <= b[2] and b[1] <= y <= b[3] and inside(s["outlines"], x, y):
                if s["color"] is None:
                    return None
                color = tuple(s["alpha"] * c + (1 - s["alpha"]) * u for c, u in zip(s["color"], color))
        return color


def along(text, shares):
    """Points along the middle of a text's capitals."""
    a, b, c, d = text["corners"]
    left = ((a[0] + d[0]) / 2, (a[1] + d[1]) / 2)
    right = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
    return [(left[0] + (right[0] - left[0]) * s, left[1] + (right[1] - left[1]) * s) for s in shares]


def overlaps(d, back):
    """Pairs of filled parts that lie partly over each other. One that lies wholly on another, as the
    fill of a gauge does on its track, is not counted, and nor are the shapes of one control."""
    owner = {id(s): n for n, c in d.controls.items() for s in c["shapes"]}
    parts = [s for i, s in enumerate(d.shapes) if i != back and s["filled"] and not is_black(s["color"])]
    for i, s in enumerate(parts):
        for o in parts[i + 1:]:
            a, b = s["box"], o["box"]
            both = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
            if both[2] - both[0] <= 1 or both[3] - both[1] <= 1 or id(s) in owner and owner[id(s)] == owner.get(id(o)):
                continue
            if any(sum(inside(p["outlines"], x, y) for x, y in grid(q["box"]) if inside(q["outlines"], x, y))
                   >= 0.98 * sum(inside(q["outlines"], x, y) for x, y in grid(q["box"])) for p, q in ((s, o), (o, s))):
                continue
            if any(inside(s["outlines"], x, y) and inside(o["outlines"], x, y) for x, y in grid(both)):
                yield both


def grid(b, n=12):
    return [(b[0] + (b[2] - b[0]) * (i + 0.5) / n, b[1] + (b[3] - b[1]) * (j + 0.5) / n) for i in range(n) for j in range(n)]


def is_code(text):
    return text["part"] == "code" or text["part"] is None and re.fullmatch(r"\d+(-\d+)+", text["words"]) is not None


def background(d):
    for i, s in enumerate(d.shapes):
        b = s["box"]
        if s["filled"] and (b[2] - b[0]) >= 0.99 * d.w and (b[3] - b[1]) >= 0.99 * d.h:
            return i
        if s["filled"]:
            break
    return None


def is_black(color):
    return color is not None and max(color) < 1


def largest_empty(d, back, columns=160):
    """The largest empty rectangle, on a grid. Returns its share of the screen and its box."""
    step = d.w / columns
    rows = max(1, round(d.h / step))
    used = [[False] * columns for _ in range(rows)]

    def cells(b):
        for r in range(max(0, int((b[1] - d.y) / step)), min(rows, int((b[3] - d.y) / step) + 1)):
            for c in range(max(0, int((b[0] - d.x) / step)), min(columns, int((b[2] - d.x) / step) + 1)):
                yield r, c
    for i, s in enumerate(d.shapes):
        if i == back or s["filled"] and is_black(s["color"]) and not s["line"]:
            continue
        for r, c in cells(s["box"]):
            x, y = d.x + (c + 0.5) * step, d.y + (r + 0.5) * step
            # The black inside a line drawing counts as part of it (I6).
            if not used[r][c] and (not s["filled"] or inside(s["outlines"], x, y)):
                used[r][c] = True
    for t in d.texts:
        for r, c in cells(t["box"]):
            used[r][c] = True
    best, heights = (0, None), [0] * columns
    for r in range(rows):
        heights = [0 if used[r][c] else heights[c] + 1 for c in range(columns)]
        stack = []
        for c in range(columns + 1):
            h = heights[c] if c < columns else 0
            left = c
            while stack and stack[-1][1] >= h:
                left, tall = stack.pop()
                area = tall * (c - left)
                if area > best[0]:
                    best = (area, (left, r - tall + 1, c, r + 1))
            stack.append((left, h))
    if not best[1]:
        return 0.0, None
    a, b, c, e = best[1]
    return best[0] / (columns * rows), (d.x + a * step, d.y + b * step, d.x + c * step, d.y + e * step)


# Checks

def token(data, *path):
    for key in path:
        data = data[key]
    return data["$value"]


def load(name):
    file = os.path.join(TOKENS, f"{name}.tokens.json")
    if not os.path.exists(file):
        known = sorted(os.path.basename(p)[:-12] for p in glob.glob(os.path.join(TOKENS, "*.tokens.json")))
        sys.exit(f"no theme {name}. Themes: {', '.join(k for k in known if k != 'base')}")
    with open(file, encoding="utf-8") as f:
        return json.load(f)


def colors_of(node):
    if isinstance(node, dict):
        value = node.get("$value")
        if isinstance(value, dict) and "hex" in value:
            yield rgb(value["hex"])
        for key, child in node.items():
            if not key.startswith("$"):
                yield from colors_of(child)


def shade_of(color, palette):
    """Whether a color is a darker shade of one in the palette."""
    for base in palette:
        k = max(color) / max(max(base), 1)
        if k <= 1 and all(abs(c - k * b) <= 6 for c, b in zip(color, base)):
            return True
    return False


def quote(texts, limit=6):
    words = list(dict.fromkeys(t if isinstance(t, str) else t["words"] for t in texts))
    return ", ".join(words[:limit]) + (f" and {len(words) - limit} more" if len(words) > limit else "")


def place(b):
    return "x %.0f to %.0f, y %.0f to %.0f" % (b[0], b[2], b[1], b[3])


def measure(d, args):
    base = load("base")
    ratio = base["ratio"]
    limit = token(ratio, "contrast-min")
    out = []

    def say(result, rule, message):
        out.append({"result": result, "rule": rule, "message": message})
    mm = args.width_mm / d.w if args.width_mm else None

    if d.unread:
        say("CHECK", "", "Not read, so the results may be wrong: " + ", ".join(sorted(d.unread)))
    back = background(d)
    if back is None:
        say("FAIL", "L1", "No background covers the whole drawing. Draw it first, in #000000")
    elif not is_black(d.shapes[back]["color"]):
        say("FAIL", "L1", f"The background is {hexa(d.shapes[back]['color']) if d.shapes[back]['color'] else 'not a flat color'}, not #000000")
    else:
        say("PASS", "L1", "The background is black")
    if d.effects:
        say("CHECK", "L4", "Not flat color: " + ", ".join(sorted(d.effects)) + ". This fails, unless it is all inside a picture of a real thing or an animation that shows information")
    else:
        say("PASS", "L4", "Every fill is flat")

    # Contrast
    low_controls, low_others, worst = [], [], None
    for t in d.texts:
        if t["color"] is None:
            say("CHECK", "C8", f"The color of {t['words']} could not be read")
            continue
        ratios = []
        for x, y in along(t, (0.2, 0.5, 0.8)):
            behind = d.color_at(x, y, t["after"])
            if behind is not None:
                front = tuple(t["alpha"] * c + (1 - t["alpha"]) * u for c, u in zip(t["color"], behind))
                ratios.append((contrast(front, behind), front, behind))
        if not ratios:
            say("CHECK", "C8", f"The color behind {t['words']} could not be read")
            continue
        found = min(ratios)
        worst = min(worst or found, found)
        if found[0] < limit:
            control = d.controls.get(t["control"])
            entry = "%s (%.1f:1, %s on %s)" % (t["words"], math.floor(found[0] * 10) / 10, hexa(found[1]), hexa(found[2]))
            if control and control["state"] != "unavailable":
                low_controls.append(entry)
            elif not control and not is_code(t):
                low_others.append(entry)
    if low_controls:
        say("FAIL", "C8", f"Text on a usable control below {limit}:1: {quote(low_controls)}")
    if low_others:
        say("CHECK", "C8", f"Other text below {limit}:1: {quote(low_others)}" + ("" if d.controls else ". On a usable control, it fails"))
    if worst and not low_controls and not low_others:
        say("PASS", "C8", f"All text that needs it is at least {limit}:1. The lowest contrast is {math.floor(worst[0] * 10) / 10:.1f}:1")

    # Text sizes
    sizes = {}
    for t in sorted(d.texts, key=lambda t: -t["cap"]):  # sizes within an eighth of each other look like one
        key = next((k for k in sizes if t["cap"] >= 0.875 * k), t["cap"])
        sizes.setdefault(key, []).append(t)
    listed = "; ".join("%.0f%s: %s" % (k, f" ({k * mm:.1f} mm)" if mm else "", quote(v, 3)) for k, v in sizes.items())
    if sizes:
        say("CHECK" if len(sizes) > 4 else "PASS", "T11", f"{len(sizes)} sizes of capitals, of at most 4. {listed}")
    informative = [t for t in d.texts if not is_code(t)]
    if informative and mm and args.distance_m:
        least = args.distance_m * 1000 / token(ratio, "text", "distance-least")
        better = args.distance_m * 1000 / token(ratio, "text", "distance-preferred")
        small = [t for t in informative if t["cap"] * mm < least * 0.99]
        smallest = min(t["cap"] for t in informative) * mm
        if small:
            say("FAIL", "T5, P2", f"Smaller than the least {least:.1f} mm ({least / mm:.0f} units) for {args.distance_m:g} m: {quote(small)}")
        else:
            say("PASS", "T5, P2", f"The smallest text that is not a code is {smallest:.1f} mm. The least for {args.distance_m:g} m is {least:.1f} mm, and {better:.1f} mm is preferred")
    elif informative:
        say("INFO", "T5, P2", "Text size against distance not checked. Give --width-mm and --distance-m")
    marked = [t for t in d.texts if t["part"] == "title"]
    titles = marked or [t for t in informative if re.search(r"[A-Za-z]{3}", t["words"])]
    if titles:
        title = max(titles, key=lambda t: t["cap"])
        share = title["cap"] / d.h
        ranges = {look: (token(ratio, "text", f"title-{look}-min"), token(ratio, "text", f"title-{look}-max")) for look in ("classic", "picard")}
        if args.look:
            lo, hi = ranges[args.look]
            ok = lo - 0.005 <= share <= hi + 0.005
            say("PASS" if ok else "CHECK", "T4", f"The title {title['words']} is {share:.1%} of the height. The {args.look} look has {lo:.0%} to {hi:.0%}")
        else:
            say("INFO", "T4", f"The title {title['words']} is {share:.1%} of the height. Classic has 6% to 7%, and Picard 3% to 4%")
    lower = [t for t in informative if re.search(r"[a-z]{4}", t["words"])]
    if lower:
        say("CHECK", "L6", f"Drawn in lower case. Only long text and units may be: {quote(lower)}")

    # Text against its surroundings
    crossing, outside, overlap = [], [], []
    for t in d.texts:
        b = t["box"]
        if b[0] < d.x - 1 or b[1] < d.y - 1 or b[2] > d.x + d.w + 1 or b[3] > d.y + d.h + 1:
            outside.append(t)
        elif len({d.top(x, y, t["after"]) for x, y in along(t, [i / 12 for i in range(13)])}) > 1:
            crossing.append(t)
    for i, t in enumerate(d.texts):
        for o in d.texts[i + 1:]:
            a, b = t["box"], o["box"]
            w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
            if w > 1 and h > 1:
                overlap.append(f"{t['words']} with {o['words']}")
    hidden = [t for t in d.texts if any(s["filled"] and inside(s["outlines"], *along(t, (0.5,))[0]) for s in d.shapes[t["after"]:])]
    if outside:
        say("CHECK", "", f"Text runs off the screen: {quote(outside)}")
    if hidden:
        say("CHECK", "", f"Text is covered by a shape drawn after it: {quote(hidden)}")
    if crossing:
        say("CHECK", "T8, S2", f"Text crosses the edge of a part. Shorten it, or move it: {quote(crossing)}")
    if overlap:
        say("CHECK", "S1", f"Texts overlap: {quote(overlap)}")
    if d.texts and not (outside or hidden or crossing or overlap):
        say("PASS", "T8", "All text fits its place, by estimated widths")

    # Touch areas
    need = token(ratio, "touch-min-mm")
    if not d.controls:
        say("INFO", "B5", 'Touch areas not checked. Mark each control with data-part="control"')
    else:
        areas = [(union([s["box"] for s in c["shapes"]]), " ".join(c["names"]) or "a control with no name")
                 for c in d.controls.values() if c["shapes"]]
        nameless = sum(not c["names"] for c in d.controls.values())
        if nameless:
            say("FAIL", "B4", f"{nameless} of {len(d.controls)} controls have no name in their group")
        if areas and mm:
            small = ["%s (%.1f by %.1f mm)" % (n, (b[2] - b[0]) * mm, (b[3] - b[1]) * mm) for b, n in areas
                     if min(b[2] - b[0], b[3] - b[1]) * mm < need * 0.99]
            if small:
                say("FAIL", "B5", f"Drawn smaller than {need} mm ({need / mm:.0f} units), and passes only if a larger area takes the press: {quote(small)}")
            else:
                say("PASS", "B5", f"All {len(areas)} controls are at least {need} mm each way")
        elif areas:
            say("INFO", "B5", "Touch areas not checked. Give --width-mm")

    # Parts and empty areas
    parts = [s for i, s in enumerate(d.shapes) if i != back and s["filled"] and not is_black(s["color"])]
    tall = d.h > d.w * 1.2
    lo, hi = (25, 45) if tall else (50, 90)
    say("PASS" if lo <= len(parts) <= hi else "CHECK", "K3", f"{len(parts)} filled parts. A {'tall handheld' if tall else 'full'} screen has about {lo} to {hi}")
    share, where = largest_empty(d, back)
    say("CHECK" if share > 0.1 else "PASS", "K3", f"The largest empty area is {share:.0%} of the screen, of at most about 10%" + (f" ({place(where)})" if where else ""))

    clashes = list(overlaps(d, back))
    if clashes:
        say("CHECK", "L3", f"{len(clashes)} places where parts overlap: {'; '.join(map(place, clashes[:4]))}")
    else:
        say("PASS", "L3", "No parts overlap. Look for parts that touch with no gap")

    # Palette
    used = {s["color"] for s in d.shapes if s["color"]} | {s["line"] for s in d.shapes if s["line"]} | {t["color"] for t in d.texts if t["color"]}
    if args.theme:
        palette = set(colors_of(load(args.theme).get("color", {}))) | set(colors_of(load(args.theme).get("role", {})))
        shared = set(colors_of(base["color"]))
        rest = sorted(c for c in used if c not in palette and c not in shared and c != (255, 255, 255))
        shades = [hexa(c) for c in rest if shade_of(c, palette | shared)]
        other = [hexa(c) for c in rest if not shade_of(c, palette | shared)]
        if other:
            say("CHECK", "L7", f"Not in {args.theme}: {', '.join(other)}. Only a picture, or the range of colors on a slider or gauge, may use these")
        else:
            say("PASS", "L7", f"Every color is in {args.theme}, or a darker shade of one")
        if shades:
            say("INFO", "C4", f"Darker shades, which should mean off, unavailable or old: {', '.join(shades)}")
    else:
        say("INFO", "L7", f"{len(used)} colors: {', '.join(sorted(map(hexa, used)))}. Give --theme to check them")
    return out


def main():
    p = argparse.ArgumentParser(description="Measures an SVG drawing of an LCARS screen.",
                                epilog="The marks a drawing can carry are explained at the top of this file.")
    p.add_argument("drawing", nargs="?", help="an SVG file")
    p.add_argument("--width-mm", type=float, help="the width of the real display, in millimeters")
    p.add_argument("--distance-m", type=float, help="how far away it is read from, in meters")
    p.add_argument("--look", choices=("classic", "picard"))
    p.add_argument("--theme", help="a theme's file name, such as tng-2369")
    p.add_argument("--json", action="store_true", help="print the results as JSON")
    p.add_argument("--contrast", nargs=2, metavar=("COLOR", "COLOR"), help="only work out the contrast of two colors")
    args = p.parse_args()
    if args.contrast:
        a, b = map(rgb, args.contrast)
        if not a or not b:
            p.error("give each color as six hex digits, such as FF9900")
        print(f"{math.floor(contrast(a, b) * 10) / 10:.1f}:1")
        return 0
    if not args.drawing:
        p.error("give a drawing, or --contrast and two colors")
    for name in ("width_mm", "distance_m"):
        if getattr(args, name) is not None and getattr(args, name) <= 0:
            p.error(f"--{name.replace('_', '-')} must be more than 0")
    try:
        drawing = Drawing(args.drawing)
    except (OSError, ET.ParseError) as error:
        sys.exit(f"{args.drawing}: {error}")
    results = measure(drawing, args)
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(f"{r['result']:<6}{r['rule'] + ': ' if r['rule'] else ''}{r['message']}")
    return int(any(r["result"] == "FAIL" for r in results))


if __name__ == "__main__":
    sys.exit(main())
