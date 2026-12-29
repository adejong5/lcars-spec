#!/usr/bin/env python3
"""Puts the typeface Antonio inside SVG drawings, so that they look right where it is not installed.

    python3 embed_font.py screen.svg ...          add the font, or bring it up to date
    python3 embed_font.py --check screen.svg ...  change nothing, and fail if one needs it

It needs Python 3 and nothing else. Text stays text, so it can still be read aloud, searched and
measured. The drawing has to ask for font-family="Antonio, ...". Each file grows by about 12 KB.

The font is a cut-down copy of Antonio at normal weight, with the letters, digits and signs of Western
European languages. It is under the SIL Open Font License, in ../assets/antonio-OFL.txt.
"""
import base64, os, re, sys
import xml.etree.ElementTree as ET

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "antonio.woff2")
STYLE = re.compile(r'\n?<style id="antonio">.*?</style>', re.S)
ROOT = re.compile(r"""<svg(?:\s+[\w:.-]+\s*=\s*(?:"[^"]*"|'[^']*'))*\s*>""")
KNOWN = set(map(chr, range(32, 127))) | set(map(chr, range(0xA1, 0x100))) | set("–—…•−")


def main(args):
    check = "--check" in args
    files = [a for a in args if a != "--check"]
    if not files or any(a.startswith("-") for a in files):
        sys.exit(__doc__)
    with open(FONT, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    style = ('\n<style id="antonio">/* Antonio, SIL Open Font License 1.1, github.com/googlefonts/antonioFont */'
             f'@font-face{{font-family:Antonio;src:url(data:font/woff2;base64,{data}) format("woff2")}}</style>')
    failed = False
    for file in files:
        try:
            with open(file, encoding="utf-8", newline="") as f:
                old = f.read()
            root = ET.fromstring(old.encode())
        except (OSError, ValueError, ET.ParseError) as error:
            print(f"{file}: {error}")
            failed = True
            continue
        words = "".join("".join(t.itertext()) for t in root.iter("{http://www.w3.org/2000/svg}text"))
        if not words.strip():
            continue
        if "Antonio" not in STYLE.sub("", old):
            print(f"{file}: its text does not ask for Antonio, so the font would not be used")
            failed = True
            continue
        missing = sorted(set(words) - KNOWN - set("\n\r\t"))
        if missing:
            print(f"{file}: not in the font, and drawn in another: {' '.join(missing)}")
        new = STYLE.sub("", old)
        place = ROOT.search(new)
        if not place:
            print(f"{file}: no <svg> tag found")
            failed = True
            continue
        new = new[:place.end()] + style + new[place.end():]
        if new == old:
            continue
        if check:
            print(f"{file}: Antonio is missing or out of date")
            failed = True
        else:
            with open(file, "w", encoding="utf-8", newline="") as f:
                f.write(new)
            print("wrote", file)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
