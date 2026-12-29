#!/usr/bin/env python3
"""Copies the specification into the design skill, so that the skill works on its own.

    python3 tools/skill.py          write the copies
    python3 tools/skill.py --check  change nothing, and fail if a copy is out of date

The copies are in skills/lcars-design/references/: the pages and drawings of spec/, the pages of
themes/, and tokens/. Never edit them by hand. A link to anything else, such as the library, whose
images the MIT license does not cover, is written as a link to the repository.
"""
import glob, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CHECK = "--check" in sys.argv
TARGET = "skills/lcars-design/references"
REPOSITORY = "https://github.com/adejong5/lcars-spec"
SOURCES = ("spec/**/*.md", "spec/**/*.svg", "themes/*.md", "tokens/*")
sources = sorted({p for pattern in SOURCES for p in glob.glob(pattern, recursive=True) if os.path.isfile(p)})


def copy(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if not path.endswith(".md"):
        return text

    def link(match):
        target, hash_, anchor = match[2].partition("#")
        if not target or re.match(r"[a-z]+:", target):
            return match[0]
        full = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if full in sources:
            return match[0]
        kind = "raw" if match[1].startswith("!") else "tree" if os.path.isdir(full) else "blob"
        return f"{match[1]}({REPOSITORY}/{kind}/main/{full}{hash_}{anchor})"
    return re.sub(r"(!?\[[^\]]*\])\(([^)\s]+)\)", link, text)


wanted = {os.path.join(TARGET, p): copy(p) for p in sources}
problems = []
for path, text in wanted.items():
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            if f.read() == text:
                continue
    if CHECK:
        problems.append(f"{path}: out of date. Run python3 tools/skill.py")
    else:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", path)
for path in glob.glob(TARGET + "/**/*", recursive=True):
    if os.path.isfile(path) and path not in wanted:
        if CHECK:
            problems.append(f"{path}: has no original. Run python3 tools/skill.py")
        else:
            os.remove(path)
            print("removed", path)
for problem in problems:
    print(problem)
sys.exit(bool(problems))
