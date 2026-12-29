#!/usr/bin/env python3
"""Writes the tables that come from tokens/, and checks the specification.

    python3 tools/tables.py          write the tables
    python3 tools/tables.py --check  change nothing, and fail if anything is wrong

Written from the tokens: the color tables in themes/, their swatches' values (checked only), the
table of roles in spec/color.md and the table of values in tokens/README.md. The "Seen in" column is
kept as it stands in the theme's file.

Also checked: every link in the specification, that each token's rule exists, and that every rule
that says "must" is in the checklist in spec/conformance.md.
"""
import colorsys, glob, json, math, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CHECK = "--check" in sys.argv
problems = []
PALETTES = {"TheLCARS.com": "thelcars-com", "Duotronic LCARS": "duotronic"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    if read(path) == text:
        return
    if CHECK:
        problems.append(f"{path}: out of date. Run python3 tools/tables.py")
    else:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", path)


def linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def row(name, value, seen):
    h = value["hex"].upper()
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    for part, c in zip(value["components"], (r, g, b)):
        if abs(part - c / 255) > 0.0001:
            problems.append(f"{name}: components do not match {h}")
    hue, light, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    lr, lg, lb = (linear(c / 255) for c in (r, g, b))
    # OKLab, from https://bottosson.github.io/posts/oklab/
    l = (0.4122214708 * lr + 0.5363325363 * lg + 0.0514459929 * lb) ** (1 / 3)
    m = (0.2119034982 * lr + 0.6806995451 * lg + 0.1073969566 * lb) ** (1 / 3)
    s = (0.0883024619 * lr + 0.2817188376 * lg + 0.6299787005 * lb) ** (1 / 3)
    ok_l = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    ok_a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    ok_b = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    chroma, angle = math.hypot(ok_a, ok_b), math.degrees(math.atan2(ok_b, ok_a)) % 360
    contrast = (0.2126 * lr + 0.7152 * lg + 0.0722 * lb + 0.05) / 0.05
    rgb565 = (r >> 3) << 11 | (g >> 2) << 5 | b >> 3
    return (f"| `{name}` | `{h}` | {r}, {g}, {b} | {hue * 360:.0f}, {sat:.0%}, {light:.0%} "
            f"| {ok_l:.1%} {chroma:.3f} {angle:.1f} | `0x{rgb565:04X}` "
            f"| {math.floor(contrast * 10) / 10:.1f} | {seen} |")


def slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip()).lower()
    return re.sub(r"[^\w\- ]", "", text.replace("*", "")).replace(" ", "-")


def tokens(node, path=()):
    if "$value" in node:
        yield path, node
    else:
        for key, child in node.items():
            if not key.startswith("$"):
                yield from tokens(child, path + (key,))


# The color tables in each theme's file.
themes = {}
for path in sorted(glob.glob("tokens/*.tokens.json")):
    name = os.path.basename(path)[:-len(".tokens.json")]
    data = json.loads(read(path))
    if name == "base":
        base = data
        continue
    themes[name] = data
    page = f"themes/{name}.md"
    text = read(page)
    swatches = "".join(read(p) for p in glob.glob(f"themes/swatches/{name}*.svg")).upper()

    def table(match):
        section = re.findall(r"^## (.*)$", text[:match.start()], re.M)[-1]
        colors = data["color"]
        colors = colors[PALETTES[section]] if section in PALETTES else colors
        seen = {m[1]: m[2] for m in re.finditer(r"^\| `([\w-]+)` .*\| ([^|]*) \|$", match[2], re.M)}
        lines = []
        for color, token in colors.items():
            if color.startswith("$"):
                continue
            lines.append(row(color, token["$value"], seen.get(color, "Unsourced")))
            if token["$value"]["hex"].upper() not in swatches:
                problems.append(f"themes/swatches/{name}: {color} is missing or has another value")
        return match[1] + "\n".join(lines) + "\n"

    write(page, re.sub(r"(^\| Name \| Hex \|.*\n\|[-|]+\n)((?:\|.*\n?)+)", table, text, flags=re.M))

# The roles of each theme, in spec/color.md.
text = read("spec/color.md")
for name, data in themes.items():
    cells = []
    for role in ("frame", "second-frame", "accent", "data", "text"):
        found = [t["$value"].strip("{}") for k, t in data["role"].items()
                 if re.fullmatch(role + r"(-\d+)?", k)]
        for alias in found:
            node = data
            for part in alias.split("."):
                node = node.get(part, {})
            if "$value" not in node:
                problems.append(f"tokens/{name}: no color {alias}")
        cells.append(", ".join(f"`{a.split('.')[-1]}`" for a in found))
    text, count = re.subn(
        rf"^(\| \[[^\]]+\]\(\.\./themes/{name}\.md(?:#[\w-]+)?\) \| ).*( \| [^|]+ \|)$",
        lambda m: m[1] + " | ".join(cells) + m[2], text, flags=re.M)
    if count != 1:
        problems.append(f"spec/color.md: {count} rows for {name}")
write("spec/color.md", text)

# The shared values, in tokens/README.md.
pages = {p: read(p) for p in glob.glob("spec/**/*.md", recursive=True)}
rules = {}
for page, body in pages.items():
    for m in re.finditer(r"^### ([A-Z]\d+)\. (.*)$", body, re.M):
        rules[m[1]] = (page, slug(f"{m[1]}. {m[2]}"))
    for m in re.finditer(r"^### (.*)\n\n\*\*([A-Z]\d+)\.\*\*", body, re.M):
        rules[m[2]] = (page, slug(m[1]))
lines = []
for path, token in tokens(base):
    ids, words = token["$description"].split(". ", 1)
    for rule in ids.split(", "):
        if rule not in rules:
            problems.append(f"tokens/base: no rule {rule}")
    value = token["$value"]
    if isinstance(value, dict):
        value = f"`{value['hex']}`" if "hex" in value else f"{value['value']} {value['unit']}"
    links = ", ".join(f"[{r}](../{rules[r][0]}#{rules[r][1]})" for r in ids.split(", ") if r in rules)
    lines.append(f"| `{'.'.join(path)}` | {value} | {words} | {links} |")
write("tokens/README.md", re.sub(r"(^\| Token \| Value \|.*\n\|[-|]+\n)(?:\|.*\n?)*",
                                 lambda m: m[1] + "\n".join(lines) + "\n", read("tokens/README.md"), flags=re.M))

# Every rule with a "must" is in the checklist.
checklist = read("spec/conformance.md")
for rule, (page, anchor) in sorted(rules.items()):
    body = pages[page]
    start = re.search(rf"^(### {rule}\. |\*\*{rule}\.\*\*)", body, re.M).start()
    statement = body[start:].split("- **Why:**")[0]
    if re.search(r"\bmust\b", statement) and f"[{rule}](" not in checklist:
        problems.append(f"spec/conformance.md: {rule} says must, and is not in the checklist")

# Every link leads somewhere.
for page in glob.glob("**/*.md", recursive=True):
    for link in re.findall(r"\]\(([^)\s]+)\)", re.sub(r"```.*?```", "", read(page), flags=re.S)):
        if re.match(r"[a-z]+:", link):
            continue
        target, _, anchor = link.partition("#")
        target = os.path.normpath(os.path.join(os.path.dirname(page), target)) if target else page
        if not os.path.exists(target):
            problems.append(f"{page}: no file {link}")
        elif anchor and target.endswith(".md"):
            if anchor not in map(slug, re.findall(r"^#+ (.*)$", read(target), re.M)):
                problems.append(f"{page}: no heading {link}")

for problem in problems:
    print(problem)
sys.exit(bool(problems))
