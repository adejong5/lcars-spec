#!/usr/bin/env python3
"""Works out how well a design matches the specification, and draws the badges that say so.

    python3 badge.py --level console --look classic --theme "TNG 2369" \
        --skip U1 U5 U6 --fail N2 --unchecked M9 --out-dir results

--skip names the checks that do not apply, --fail the ones that do not pass, and --unchecked the ones
that could not be judged. Name a check by any rule id in its row of references/spec/conformance.md. Every
check that is not named counts as passed, so go through the whole list first.

It writes lcars-plaque.svg and lcars-meter.svg, and prints the lines to paste into a readme. It needs
Python 3 and nothing else. https://github.com/adejong5/lcars-spec/tree/main/badge explains the badges.
"""
import argparse, datetime, json, os, re, subprocess, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
REFERENCES = os.path.join(HERE, "..", "references")
REPOSITORY = "https://github.com/adejong5/lcars-spec"
DEFAULT = "TNG 2369"  # whose colors a theme that is not in themes/ gets
UNLIT = "#333344"
CAP = 0.859  # Antonio's cap height, as a share of the font size
WIDTHS = {letter: width / 1000 for width, letters in {
    226: ",", 241: " ", 242: "I", 307: "T", 337: "Z", 339: "L", 340: "-", 365: "F", 369: "E", 389: "X",
    404: "SY", 417: "0123456789", 428: "J", 431: "V", 437: "P", 443: "A", 444: "K", 448: "BC", 458: "GR",
    461: "OQ", 466: "DU", 480: "H", 495: "N", 633: "M", 654: "W", 1063: "%",
}.items() for letter in letters}  # of Antonio's letters, as a share of the font size


def checks(level):
    """The checks of a level, each as the set of rule ids in its row."""
    with open(os.path.join(REFERENCES, "spec", "conformance.md"), encoding="utf-8") as f:
        sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", f.read(), re.M | re.S))
    names = ["Look", "Console"] if level == "console" else ["Look"]
    return [set(re.findall(r"\[([A-Z]\d+)\]", row))
            for name in names for row in re.findall(r"^\| ☐ .*$", sections[name], re.M)]


def score(rows, skipped, failed):
    """How many checks passed, and how many applied. The failed ones include those not judged."""
    known = set().union(*rows)
    for rule in skipped + failed:
        if rule not in known:
            sys.exit(f"{rule} is not in the checks for this level")
    skip = [bool(row & set(skipped)) for row in rows]
    fail = [bool(row & set(failed)) for row in rows]
    for row, s, f in zip(rows, skip, fail):
        if s and f:
            sys.exit(f"{', '.join(sorted(row))}: a check that is skipped cannot also be failed or unchecked")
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


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--style", choices=("plaque", "meter"), help="draw only this one")
    p.add_argument("--level", required=True, choices=("look", "console"))
    p.add_argument("--look", required=True, choices=("classic", "picard"))
    p.add_argument("--theme", required=True, help="the theme's name, such as \"TNG 2369\". The badge takes its colors")
    p.add_argument("--skip", nargs="*", default=[], metavar="ID", help="checks that do not apply")
    p.add_argument("--fail", nargs="*", default=[], metavar="ID", help="checks that do not pass")
    p.add_argument("--unchecked", nargs="*", default=[], metavar="ID", help="checks that could not be judged. They count as not passed")
    p.add_argument("--date", type=datetime.date.fromisoformat, default=datetime.date.today(),
                   help="the day it was checked, as 2027-01-31. Today if left out")
    p.add_argument("--out-dir", default=".", help="the folder to write to. This one if left out")
    a = p.parse_args()
    a.skip, a.fail, a.unchecked = [[rule.upper() for rule in rules] for rules in (a.skip, a.fail, a.unchecked)]

    passed, applied = score(checks(a.level), a.skip, a.fail + a.unchecked)
    percent = passed * 100 // applied
    if measure(a.theme, 7.5) > 85:
        sys.exit("The theme's name is too long for the badge")
    a.colors = colors(a.theme)
    if not a.colors:
        print(f"{a.theme} is not in themes/, so the badge has the colors of {DEFAULT}", file=sys.stderr)
        a.colors = colors(DEFAULT)
    a.passed, a.applied, a.percent = passed, applied, percent
    look = "*Picard*" if a.look == "picard" else "Classic"
    day = f"{a.date.day} {a.date:%B %Y}"
    label = (f"Tested against lcars-spec, a specification of the LCARS design language: {percent}% match, "
             f"{passed} of {applied} checks passed, {a.level.capitalize()} level, {a.theme} theme, {day}")

    os.makedirs(a.out_dir, exist_ok=True)
    for name, style in (("plaque", plaque), ("meter", meter)):
        if a.style not in (None, name):
            continue
        file = f"lcars-{name}.svg"
        path = os.path.join(a.out_dir, file)
        width, height, corner, parts = style(a)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
                    f'font-family="Antonio, \'Arial Narrow\', sans-serif" role="img" aria-label="{escape(label)}">\n'
                    f'<rect width="{width}" height="{height}" rx="{corner}" fill="#000"/>\n' + "\n".join(parts) + "\n</svg>\n")
        subprocess.run([sys.executable, os.path.join(HERE, "embed_font.py"), path], check=True, stdout=subprocess.DEVNULL)
        print(f"[![{label}]({file})]({REPOSITORY})\n")

    failed = f" Except {', '.join(dict.fromkeys(a.fail))}." if a.fail else ""
    unchecked = f" Not checked: {', '.join(dict.fromkeys(a.unchecked))}." if a.unchecked else ""
    print(f"{'Follows' if percent == 100 else 'Tested against'} [lcars-spec]({REPOSITORY}), {a.level.capitalize()} level, as of {day}. "
          f"{look} look, {a.theme}. {percent}% match: {passed} of {applied} checks passed.{failed}{unchecked}")


if __name__ == "__main__":
    main()
