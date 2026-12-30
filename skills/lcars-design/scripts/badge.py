#!/usr/bin/env python3
"""Works out how well a design matches the specification, and draws the badges that say so.

    python3 badge.py --level console --look classic --theme "TNG 2369" \
        --skip U1 U5 U6 --fail N2 C9:black --unchecked M9 --out-dir results

--skip names the checks that do not apply, --fail the ones that do not pass, and --unchecked the ones
that could not be judged. Name a check by any rule id in its row of references/spec/conformance.md. Every
check that is not named counts as passed, so go through the whole list first.

Contrast in an alert is one check for each of the five alerts: C9:black is one of them, and C9 is all
five. C8 is the normal state. --alert-motion names the motion checks whose motion changes in an alert, such
as M5. Each of those counts for normal, red, yellow, blue, gray and black, and M5:red is one of them.

The badge takes the colors of the theme from its file in references/tokens/. For any other theme, or an app
whose colors differ, give the theme's real colors, as read from the app that was tested:

    --colors frame=#F5DEB3 second=#FFCC66 third=#444A77 data=#CC99CC text=#CC99CC

frame, second and third are the most used colors of the frame. data is for readings, and text for titles.

It writes lcars-plaque.svg and lcars-meter.svg, and prints the lines to paste into a readme.

    python3 badge.py --tests tests.json --out-dir results

This puts several tests in one badge, lcars-summary.svg, with a row for each. The file holds a list:

    [{"name": "Bridge", "level": "console", "look": "classic", "theme": "TNG 2369", "fail": ["N2"]}, ...]

A test can also have skip, unchecked, alert_motion, date and colors, as {"frame": "#F5DEB3", ...}. Its name is its theme if left out.

It needs Python 3 and nothing else. https://github.com/adejong5/lcars-spec/tree/main/badge explains the badges.
"""
import argparse, datetime, json, os, re, subprocess, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
REFERENCES = os.path.join(HERE, "..", "references")
REPOSITORY = "https://github.com/adejong5/lcars-spec"
PARTS = ("frame", "second", "third", "data", "text")  # that a test's own colors are for
UNLIT = "#333344"
LEVELS, LOOKS = ("look", "console"), ("classic", "picard")
ALERTS = ("red", "yellow", "blue", "gray", "black")
CAP = 0.859  # Antonio's cap height, as a share of the font size
WIDTHS = {letter: width / 1000 for width, letters in {
    226: ",", 241: " ", 242: "I", 307: "T", 337: "Z", 339: "L", 340: "-", 365: "F", 369: "E", 389: "X",
    404: "SY", 417: "0123456789", 428: "J", 431: "V", 437: "P", 443: "A", 444: "K", 448: "BC", 458: "GR",
    461: "OQ", 466: "DU", 480: "H", 495: "N", 633: "M", 654: "W", 1063: "%",
}.items() for letter in letters}  # of Antonio's letters, as a share of the font size


def checks(level, moving):
    """The checks of a level, each as the rule ids in its row, and the mode it is for or None.

    A row that is judged in each alert is there once for each mode. moving has the motion checks that are."""
    with open(os.path.join(REFERENCES, "spec", "conformance.md"), encoding="utf-8") as f:
        sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", f.read(), re.M | re.S))
    names = ["Look", "Console"] if level == "console" else ["Look"]
    rows, motion = [], set()
    for name in names:
        heading = ""
        for line in sections[name].splitlines():
            if line.startswith("### "):
                heading = line
            if not line.startswith("| ☐ "):
                continue
            ids = set(re.findall(r"\[([A-Z]\d+)\]", line))
            if heading.startswith("### Motion"):
                motion |= ids
            modes = ALERTS if "C9" in ids else ("normal", *ALERTS) if ids & set(moving) else (None,)
            rows += [(ids, mode) for mode in modes]
    for rule in moving:
        if rule not in motion:
            sys.exit(f"{rule} is not a motion check, so it cannot change in an alert")
    return rows


def score(rows, skipped, failed):
    """How many checks passed, and how many applied. The failed ones include those not judged."""
    def named(check):
        rule, _, mode = check.partition(":")
        found = [rule in ids and mode in ("", own) for ids, own in rows]
        if not any(found):
            sys.exit(f"{check} is not in the checks for this level" + (
                ". Only C9, and the checks in --alert-motion, have a result for each alert" if mode else ""))
        return found
    skip = [any(hits) for hits in zip([False] * len(rows), *map(named, skipped))]
    fail = [any(hits) for hits in zip([False] * len(rows), *map(named, failed))]
    for (ids, mode), s, f in zip(rows, skip, fail):
        if s and f:
            sys.exit(f"{', '.join(sorted(ids))}{f' in {mode}' if mode else ''}: a check that is skipped cannot also be failed or unchecked")
    applied = len(rows) - sum(skip)
    if not applied:
        sys.exit("No check applies, so there is no percentage")
    return applied - sum(fail), applied


def colors(theme):
    """The colors of a theme's roles, from its file in tokens/. None if the theme has no file."""
    name = re.sub(r"[^a-z0-9]+", "-", theme.lower()).strip("-")
    path = os.path.join(REFERENCES, "tokens", f"{name}.tokens.json")
    if name == "base" or not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        tokens = json.load(f)

    def role(*names):
        value = next(tokens["role"][n]["$value"] for n in names if n in tokens["role"])
        found = tokens
        for part in value.strip("{}").split("."):
            found = found[part]
        return found["$value"]["hex"]
    return argparse.Namespace(upper=role("frame", "frame-1"), lower=role("frame", "frame-2"),
                              second=role("second-frame-1"), third=role("second-frame-2", "second-frame-1"),
                              data=role("data"), text=role("text"))


def own_colors(name, given):
    """The colors that a test gives for its theme, instead of those in tokens/."""
    if set(given) != set(PARTS) or not all(re.fullmatch(r"#[0-9A-Fa-f]{6}", str(c)) for c in given.values()):
        sys.exit(f"{name}: colors needs a value such as #FF9900 for each of {', '.join(PARTS)}")
    return argparse.Namespace(upper=given["frame"], lower=given["frame"], second=given["second"],
                              third=given["third"], data=given["data"], text=given["text"])


def ink(color):
    """Black or white, whichever has the higher contrast with the color (rule C8)."""
    red, green, blue = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
                        for c in (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)))
    light = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    return "#000" if (light + 0.05) / 0.05 >= 1.05 / (light + 0.05) else "#FFF"


def measure(words, cap):
    """The width of some capitals. A letter that is not in the table counts as a wide one."""
    return sum(WIDTHS.get(c, max(WIDTHS.values())) for c in words.upper()) * cap / CAP


def rect(x, y, w, h, color):
    return f'<rect x="{x:g}" y="{y}" width="{w:g}" height="{h}" fill="{color}"/>'


def text(words, x, middle, cap, color, anchor="end"):
    return (f'<text x="{x:g}" y="{middle + cap / 2:g}" font-size="{cap / CAP:.2f}" fill="{color}" '
            f'text-anchor="{anchor}">{escape(words.upper())}</text>')


def cap_right(x, y, end, h, color):
    """A bar from x to end, with a half circle at its right."""
    r = h / 2
    return f'<path d="M{x:g} {y}H{end - r:g}A{r:g} {r:g} 0 0 1 {end - r:g} {y + h}H{x:g}Z" fill="{color}"/>'


def plaque(a):
    """A small LCARS screen, with every detail."""
    width, height, edge, side, bar = 212, 134, 6, 40, 8
    right, bottom, inner, turn = width - edge, height - edge, edge + side, edge + side + 22
    c = a.colors
    design = a.theme if a.theme.lower() == a.look else f"{a.look}, {a.theme}"
    title = round(right - measure("LCARS spec test", 10) - 5)
    parts = [
        f'<path d="M{turn} {edge}V{edge + bar}H{inner + 10}A10 10 0 0 0 {inner} {edge + bar + 10}V44H{edge}V{edge + 20}'
        f'A20 20 0 0 1 {edge + 20} {edge}Z" fill="{c.upper}"/>',
        rect(edge, 46, side, 14, c.second),
        rect(edge, 62, side, 24, c.third),
        f'<path d="M{turn} {bottom}V{bottom - bar}H{inner + 10}A10 10 0 0 1 {inner} {bottom - bar - 10}V88H{edge}V{bottom - 20}'
        f'A20 20 0 0 0 {edge + 20} {bottom}Z" fill="{c.lower}"/>',
        rect(turn + 2, edge, title - turn - 2, bar, c.second),
        text("LCARS spec test", right, edge + 5, 10, c.text),
        rect(turn + 2, bottom - bar, 40, bar, c.third),
        cap_right(turn + 44, bottom - bar, right, bar, c.second),
        text(f"{a.percent}%", round(right - measure("Match", 7.5) - 6), 38, 24, c.data),
        text("Match", right, 46.25, 7.5, c.text),
    ]
    rows = [("Checks passed", f"{a.passed} of {a.applied}"), ("Level", a.level), ("Design", design),
            ("Tested", a.date.isoformat())]
    for i, (name, value) in enumerate(rows):
        parts += [text(name, inner + 14, 63 + 13 * i, 7.5, c.text, "start"), text(value, right, 63 + 13 * i, 7.5, c.data)]
    return width, height, 6, parts


def meter(a):
    """One line: ten steps, one lit for each full 10%, then the percentage, level, theme and date."""
    c, height, cap = a.colors, 28, 12
    x = round(14 + measure("LCARS spec test", cap) + 8)
    parts = [f'<path d="M{x} 0V{height}H14A14 14 0 0 1 14 0Z" fill="{c.upper}"/>',
             text("LCARS spec test", x - 8, 14, cap, ink(c.upper))]
    x += 4
    for step in range(10):
        parts.append(rect(x, 4, 5, 20, c.data if step < a.percent // 10 else UNLIT))
        x += 7
    x += 2
    for words, color in ((f"{a.percent}%", c.data), (a.level, c.third), (a.theme, c.second)):
        block = round(measure(words, cap) + 16)
        parts += [rect(x, 0, block, height, color), text(words, x + block - 8, 14, cap, ink(color))]
        x += block + 2
    date = a.date.isoformat()
    end = round(x + 8 + measure(date, cap) + 13)
    parts += [cap_right(x, 0, end, height, c.lower), text(date, end - 13, 14, cap, ink(c.lower))]
    return end, height, 14, parts


def summary(tests):
    """Several tests in one screen: a row for each, in the colors of its own theme."""
    c, edge, side, bar, cap, row = tests[0].colors, 6, 40, 8, 8, 17
    inner, turn, left = edge + side, edge + side + 22, edge + side + 14
    names = round(max(measure(t.name, cap) for t in tests) + 16)
    percents = round(measure("100%", cap) + 10)
    levels = round(max(measure(t.level, cap) for t in tests) + 16)
    right = max(left + names + 60 + percents + 2 + levels, left + 200)
    names = right - left - 60 - percents - 2 - levels
    width, bottom = right + edge, 54 + len(tests) * (row + 2) + 16
    height = bottom + edge
    title = round(right - measure("LCARS spec test", 10) - 5)
    low, high = min(t.percent for t in tests), max(t.percent for t in tests)
    first, last = min(t.date for t in tests), max(t.date for t in tests)
    parts = [
        f'<path d="M{turn} {edge}V{edge + bar}H{inner + 10}A10 10 0 0 0 {inner} {edge + bar + 10}V38H{edge}V{edge + 20}'
        f'A20 20 0 0 1 {edge + 20} {edge}Z" fill="{c.upper}"/>',
        rect(edge, 40, side, 12, c.second),
        rect(edge, 54, side, bottom - 34 - 54, c.third),
        f'<path d="M{turn} {bottom}V{bottom - bar}H{inner + 10}A10 10 0 0 1 {inner} {bottom - bar - 10}V{bottom - 32}H{edge}'
        f'V{bottom - 20}A20 20 0 0 0 {edge + 20} {bottom}Z" fill="{c.lower}"/>',
        rect(turn + 2, edge, title - turn - 2, bar, c.second),
        text("LCARS spec test", right, edge + 5, 10, c.text),
        rect(turn + 2, bottom - bar, 40, bar, c.third),
        cap_right(turn + 44, bottom - bar, right, bar, c.second),
        text(f"{len(tests)} tests", left, 32, 7.5, c.text, "start"),
        text(f"{first}" if first == last else f"{first} to {last}", left, 44, 7.5, c.data, "start"),
        text(f"{low}%" if low == high else f"{low}–{high}%", round(right - measure("Match", 7.5) - 6), 37.5, 20, c.data),
        text("Match", right, 43.75, 7.5, c.text),
    ]
    for i, t in enumerate(tests):
        y, c, r = 54 + i * (row + 2), t.colors, row / 2
        middle, x = y + r, left + names
        parts += [f'<path d="M{x} {y}V{y + row}H{left + r:g}A{r:g} {r:g} 0 0 1 {left + r:g} {y}Z" fill="{c.upper}"/>',
                  text(t.name, x - 6, middle, cap, ink(c.upper))]
        for step in range(10):
            parts.append(rect(x + 3 + step * 5.5, y + 2, 4, row - 4, c.data if step < t.percent // 10 else UNLIT))
        x += 60
        parts += [rect(x, y, percents, row, c.data), text(f"{t.percent}%", x + percents - 5, middle, cap, ink(c.data)),
                  cap_right(x + percents + 2, y, right, row, c.third), text(t.level, right - 9, middle, cap, ink(c.third))]
    return width, height, 6, parts


def tidy(check):
    """C9:Black as C9:black."""
    rule, colon, mode = check.partition(":")
    return rule.upper() + colon + mode.lower()


def listed(names):
    """The checks for a statement, with the modes of one rule together: C9 (red, black)."""
    modes = {}
    for check in names:
        rule, _, mode = check.partition(":")
        modes.setdefault(rule, []).append(mode)
    return ", ".join(rule if "" in m else f"{rule} ({', '.join(dict.fromkeys(m))})" for rule, m in modes.items())


def finish(a):
    """Adds the result, the colors and the words to one test."""
    a.skip, a.fail, a.unchecked, a.alert_motion = [
        [tidy(check) for check in names] for names in (a.skip, a.fail, a.unchecked, a.alert_motion)]
    a.passed, a.applied = score(checks(a.level, a.alert_motion), a.skip, a.fail + a.unchecked)
    a.percent = a.passed * 100 // a.applied
    if measure(a.theme, 7.5) > 85 or measure(a.name, 7.5) > 85:
        sys.exit(f"{a.name}: the name is too long for the badge")
    a.colors = own_colors(a.name, a.colors) if a.colors else colors(a.theme)
    if not a.colors:
        sys.exit(f"{a.theme} is not in themes/, so give its own colors, as --help shows")
    a.day = f"{a.date.day} {a.date:%B %Y}"
    look = "*Picard*" if a.look == "picard" else "Classic"
    failed = f" Except {listed(a.fail)}." if a.fail else ""
    unchecked = f" Not checked: {listed(a.unchecked)}." if a.unchecked else ""
    a.statement = (f"{a.level.capitalize()} level, as of {a.day}. {look} look, {a.theme}. "
                   f"{a.percent}% match: {a.passed} of {a.applied} checks passed.{failed}{unchecked}")
    return a


def read(path):
    """The tests in a JSON file: a list of objects with the same names as the options, and a name."""
    with open(path, encoding="utf-8") as f:
        entries = json.load(f)
    if not isinstance(entries, list) or not 2 <= len(entries) <= 12:
        sys.exit("The file needs a list of 2 to 12 tests")
    tests = []
    for entry in entries:
        extra = set(entry) - {"name", "level", "look", "theme", "date", "skip", "fail", "unchecked", "alert_motion", "colors"}
        if extra or not {"level", "look", "theme"} <= set(entry):
            sys.exit(f"Each test needs level, look and theme, and may have name, date, skip, fail, unchecked, alert_motion and colors: {entry}")
        if entry["level"] not in LEVELS or entry["look"] not in LOOKS:
            sys.exit(f"The level is one of {', '.join(LEVELS)}, and the look one of {', '.join(LOOKS)}: {entry}")
        day = datetime.date.fromisoformat(entry["date"]) if "date" in entry else datetime.date.today()
        tests.append(finish(argparse.Namespace(**{"name": entry["theme"], "skip": [], "fail": [], "unchecked": [],
                                                  "alert_motion": [], "colors": None,
                                                  **entry, "date": day})))
    return tests


def save(folder, name, drawing, label):
    """Writes a badge with the typeface in it, and prints its line for a readme."""
    width, height, corner, parts = drawing
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"lcars-{name}.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
                f'font-family="Antonio, \'Arial Narrow\', sans-serif" role="img" aria-label="{escape(label)}">\n'
                f'<rect width="{width}" height="{height}" rx="{corner}" fill="#000"/>\n' + "\n".join(parts) + "\n</svg>\n")
    subprocess.run([sys.executable, os.path.join(HERE, "embed_font.py"), path], check=True, stdout=subprocess.DEVNULL)
    print(f"[![{label}](lcars-{name}.svg)]({REPOSITORY})\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tests", metavar="FILE", help="a JSON file with several tests, for one summary badge")
    p.add_argument("--style", choices=("plaque", "meter"), help="draw only this one")
    p.add_argument("--level", choices=LEVELS)
    p.add_argument("--look", choices=LOOKS)
    p.add_argument("--theme", help="the theme's name, such as \"TNG 2369\". The badge takes its colors")
    p.add_argument("--skip", nargs="*", default=[], metavar="ID", help="checks that do not apply")
    p.add_argument("--fail", nargs="*", default=[], metavar="ID", help="checks that do not pass")
    p.add_argument("--unchecked", nargs="*", default=[], metavar="ID",
                   help="checks that could not be judged. They count as not passed")
    p.add_argument("--alert-motion", nargs="*", default=[], metavar="ID",
                   help="motion checks whose motion changes in an alert, so that each counts for every mode")
    p.add_argument("--colors", nargs="*", default=[], metavar="PART=#RRGGBB",
                   help=f"the theme's real colors, for {', '.join(PARTS)}")
    p.add_argument("--date", type=datetime.date.fromisoformat, default=datetime.date.today(),
                   help="the day it was checked, as 2027-01-31. Today if left out")
    p.add_argument("--out-dir", default=".", help="the folder to write to. This one if left out")
    a = p.parse_args()
    about = "Tested against lcars-spec, a specification of the LCARS design language: "

    if a.tests:
        if a.level or a.look or a.theme or a.style or a.skip or a.fail or a.unchecked or a.alert_motion or a.colors:
            p.error("with --tests, the details of each test go in the file")
        tests = read(a.tests)
        save(a.out_dir, "summary", summary(tests), about + "; ".join(
            f"{t.name}, {t.level.capitalize()} level, {t.percent}% match" for t in tests))
        print(f"Tested against [lcars-spec]({REPOSITORY}):\n")
        for t in tests:
            print(f"- **{t.name}:** {t.statement}")
        return

    if not (a.level and a.look and a.theme):
        p.error("--level, --look and --theme are needed, or --tests")
    a.name = a.theme
    a.colors = dict(color.partition("=")[::2] for color in a.colors)
    finish(a)
    label = (f"{about}{a.percent}% match, {a.passed} of {a.applied} checks passed, "
             f"{a.level.capitalize()} level, {a.theme} theme, {a.day}")
    for name, style in (("plaque", plaque), ("meter", meter)):
        if a.style in (None, name):
            save(a.out_dir, name, style(a), label)
    print(f"{'Follows' if a.percent == 100 else 'Tested against'} [lcars-spec]({REPOSITORY}), {a.statement}")


if __name__ == "__main__":
    main()
