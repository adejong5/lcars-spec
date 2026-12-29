#!/usr/bin/env python3
"""Works out how well a project matches the specification, and draws a badge that says so.

    python3 tools/badge.py --level console --look classic --theme "TNG 2369" \\
        --skip U1 U5 U6 --fail N2 X6 --out lcars-badge.svg

--skip names the checks that do not apply, and --fail the ones that do not pass or were not looked at.
Name a check by any rule id in its row of spec/conformance.md. Every check that is not named counts as
passed, so go through the whole list first.

It writes the badge and prints the lines to paste into a readme. It needs Python 3 and nothing else.
badge/README.md explains the badge.
"""
import argparse, datetime, os, re, subprocess, sys
from html import escape

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPOSITORY = "https://github.com/adejong5/lcars-spec"
FRAME, SECOND, THIRD, DATA = "#FFCC66", "#FF9966", "#CC99CC", "#9999FF"  # TNG 2369
UNLIT = "#333344"
CAP = 0.859  # Antonio's cap height, as a share of the font size
WIDTHS = {letter: width / 1000 for width, letters in {
    226: ",", 241: " ", 242: "I", 307: "T", 337: "Z", 339: "L", 340: "-", 365: "F", 369: "E", 389: "X",
    404: "SY", 417: "0123456789", 428: "J", 431: "V", 437: "P", 443: "A", 444: "K", 448: "BC", 458: "GR",
    461: "OQ", 466: "DU", 480: "H", 495: "N", 633: "M", 654: "W", 1063: "%",
}.items() for letter in letters}  # of Antonio's letters, as a share of the font size


def checks(level):
    """The checks of a level, each as the set of rule ids in its row."""
    with open(os.path.join(ROOT, "spec", "conformance.md"), encoding="utf-8") as f:
        sections = dict(re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", f.read(), re.M | re.S))
    names = ["Look", "Console"] if level == "console" else ["Look"]
    return [set(re.findall(r"\[([A-Z]\d+)\]", row))
            for name in names for row in re.findall(r"^\| ☐ .*$", sections[name], re.M)]


def score(rows, skipped, failed):
    """How many checks passed, and how many applied."""
    known = set().union(*rows)
    for rule in skipped + failed:
        if rule not in known:
            sys.exit(f"{rule} is not in the checks for this level")
    skip = [bool(row & set(skipped)) for row in rows]
    fail = [bool(row & set(failed)) for row in rows]
    for row, s, f in zip(rows, skip, fail):
        if s and f:
            sys.exit(f"{', '.join(sorted(row))}: a check cannot be both skipped and failed")
    applied = len(rows) - sum(skip)
    if not applied:
        sys.exit("No check applies, so there is no percentage")
    return applied - sum(fail), applied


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
    """A small LCARS screen, with every detail and the address of the specification."""
    width, height, edge, side, bar = 212, 147, 6, 40, 8
    right, bottom, inner, turn = width - edge, height - edge, edge + side, edge + side + 22
    design = f"{a.look}, {a.theme}"
    if measure(design, 7.5) > right - inner - 20 - measure("Design", 7.5):
        sys.exit("The theme's name is too long for the plaque")
    title = round(right - measure("LCARS spec test", 10) - 5)
    parts = [
        f'<path d="M{turn} {edge}V{edge + bar}H{inner + 10}A10 10 0 0 0 {inner} {edge + bar + 10}V44H{edge}V{edge + 20}'
        f'A20 20 0 0 1 {edge + 20} {edge}Z" fill="{FRAME}"/>',
        rect(edge, 46, side, 14, SECOND),
        rect(edge, 62, side, 37, THIRD),
        f'<path d="M{turn} {bottom}V{bottom - bar}H{inner + 10}A10 10 0 0 1 {inner} {bottom - bar - 10}V101H{edge}V{bottom - 20}'
        f'A20 20 0 0 0 {edge + 20} {bottom}Z" fill="{FRAME}"/>',
        rect(turn + 2, edge, title - turn - 2, bar, SECOND),
        text("LCARS spec test", right, edge + 5, 10, FRAME),
        rect(turn + 2, bottom - bar, 40, bar, THIRD),
        cap_right(turn + 44, bottom - bar, right, bar, SECOND),
        text(f"{a.percent}%", round(right - measure("Match", 7.5) - 6), 38, 24, DATA),
        text("Match", right, 46.25, 7.5, SECOND),
    ]
    rows = [("Checks passed", f"{a.passed} of {a.applied}"), ("Level", a.level), ("Design", design),
            ("Tested", a.date.isoformat()), ("Spec", REPOSITORY.removeprefix("https://"))]
    for i, (name, value) in enumerate(rows):
        parts += [text(name, inner + 14, 63 + 13 * i, 7.5, SECOND, "start"), text(value, right, 63 + 13 * i, 7.5, DATA)]
    return width, height, 6, parts


def meter(a):
    """One line: ten steps, one lit for each full 10%, then the level, the count and the percentage."""
    height, cap = 28, 12
    x = round(14 + measure("LCARS spec test", cap) + 8)
    parts = [f'<path d="M{x} 0V{height}H14A14 14 0 0 1 14 0Z" fill="{FRAME}"/>',
             text("LCARS spec test", x - 8, 14, cap, "#000")]
    x += 4
    for step in range(10):
        parts.append(rect(x, 4, 5, 20, DATA if step < a.percent // 10 else UNLIT))
        x += 7
    x += 2
    for words, color in ((a.level, THIRD), (f"{a.passed} of {a.applied} checks", SECOND)):
        block = round(measure(words, cap) + 16)
        parts += [rect(x, 0, block, height, color), text(words, x + block - 8, 14, cap, "#000")]
        x += block + 2
    end = round(x + 8 + measure(f"{a.percent}% match", cap) + 13)
    parts += [cap_right(x, 0, end, height, DATA), text(f"{a.percent}% match", end - 13, 14, cap, "#000")]
    return end, height, 14, parts


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--style", default="plaque", choices=("plaque", "meter"), help="the plaque if left out")
    p.add_argument("--level", required=True, choices=("look", "console"))
    p.add_argument("--look", required=True, choices=("classic", "picard"))
    p.add_argument("--theme", required=True, help="the theme's name, such as \"TNG 2369\", or a name of your own")
    p.add_argument("--skip", nargs="*", default=[], metavar="ID", help="checks that do not apply")
    p.add_argument("--fail", nargs="*", default=[], metavar="ID", help="checks that do not pass, or were not looked at")
    p.add_argument("--date", type=datetime.date.fromisoformat, default=datetime.date.today(),
                   help="the day it was checked, as 2027-01-31. Today if left out")
    p.add_argument("--out", default="lcars-badge.svg", help="the file to write")
    a = p.parse_args()
    a.skip, a.fail = [[rule.upper() for rule in rules] for rules in (a.skip, a.fail)]

    passed, applied = score(checks(a.level), a.skip, a.fail)
    percent = passed * 100 // applied
    a.passed, a.applied, a.percent = passed, applied, percent
    look = "*Picard*" if a.look == "picard" else "Classic"
    day = f"{a.date.day} {a.date:%B %Y}"
    label = (f"Tested against lcars-spec, a specification of the LCARS design language: {percent}% match, "
             f"{passed} of {applied} checks passed, {a.level.capitalize()} level, {day}")

    width, height, corner, parts = {"plaque": plaque, "meter": meter}[a.style](a)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
                f'font-family="Antonio, \'Arial Narrow\', sans-serif" role="img" aria-label="{escape(label)}">\n'
                f'<rect width="{width}" height="{height}" rx="{corner}" fill="#000"/>\n' + "\n".join(parts) + "\n</svg>\n")
    subprocess.run([sys.executable, os.path.join(ROOT, "skills", "lcars-design", "scripts", "embed_font.py"), a.out],
                   check=True, stdout=subprocess.DEVNULL)

    failed = f" Except {', '.join(dict.fromkeys(a.fail))}." if a.fail else ""
    print(f"[![{label}]({os.path.basename(a.out)})]({REPOSITORY})\n\n"
          f"{'Follows' if percent == 100 else 'Tested against'} [lcars-spec]({REPOSITORY}), {a.level.capitalize()} level, as of {day}. "
          f"{look} look, {a.theme}. {percent}% match: {passed} of {applied} checks passed.{failed}")


if __name__ == "__main__":
    main()
