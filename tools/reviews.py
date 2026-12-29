#!/usr/bin/env python3
"""Finds library images that must be looked at again because a rule changed.

    python3 tools/reviews.py              list what needs a recheck, and fail if anything does
    python3 tools/reviews.py --done ID... record that these images were rechecked

An image is linked to a rule when the rule names the image under "Shown in" or "Differs in", or when
the image's page links to the rule. library/reviews.json holds a fingerprint of each linked rule as
it was when the image was last checked. A page without numbered rules, such as a component's, counts
as one rule.

Only the wording of a rule counts. Its Why, From, Standing, Shown in and Differs in lines do not,
and neither do link targets or line breaks.

This script cannot look at a picture. Record an image only after doing so, as "When a rule changes"
in spec/conventions.md explains.
"""
import glob, hashlib, json, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RECORD = "library/reviews.json"
NOTES = r"(?:Why|From|Standing|Shown in|Differs in)"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def slug(heading):
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip()).lower()
    return re.sub(r"[^\w\- ]", "", text.replace("*", "")).replace(" ", "-")


def sections(text):
    """Each heading's anchor, with its text up to the next heading of the same level or higher."""
    heads = list(re.finditer(r"^(#+) (.+)$", text, re.M))
    for i, head in enumerate(heads):
        end = next((h.start() for h in heads[i + 1:] if len(h[1]) <= len(head[1])), len(text))
        yield head, slug(head[2]), text[head.start():end]


def rule_text(target):
    """The wording of a rule, or None if it is not there."""
    path, _, anchor = target.partition("#")
    if not os.path.exists(path):
        return None
    text = read(path)
    if anchor:
        text = next((body for _, name, body in sections(text) if name == anchor), None)
        if text is None:
            return None
    # A note runs to the next list item, or to the end of its paragraph.
    text = re.sub(rf"^(?:- )?\*\*{NOTES}[:,]\*\*.*(?:\n(?!- |\n).+)*", "", text, flags=re.M)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return " ".join(text.split())


def fingerprint(target):
    text = rule_text(target)
    return text and hashlib.sha256(text.encode()).hexdigest()[:12]


def links(path):
    """Each relative link in a file, as its position and its target from the top of the repository."""
    for match in re.finditer(r"\]\(([^)\s]+)\)", read(path)):
        if "://" not in match[1]:
            file, mark, anchor = match[1].partition("#")
            file = os.path.normpath(os.path.join(os.path.dirname(path), file)) if file else path
            yield match.start(), file + mark + anchor


def linked_rules():
    """Each image's id, with the rules linked to it."""
    images = {os.path.splitext(os.path.basename(p))[0]: set()
              for p in glob.glob("library/stills/*.md")}
    for image, rules in images.items():
        rules.update(t for _, t in links(f"library/stills/{image}.md") if t.startswith("spec/"))
    for path in glob.glob("spec/**/*.md", recursive=True):
        numbered = [(head.start(), head.start() + len(body), name)
                    for head, name, body in sections(read(path))
                    if re.match(r"[A-Z]\d+\. ", head[2])]
        for position, target in links(path):
            match = re.fullmatch(r"library/stills/([^/#]+)\.md(?:#.*)?", target)
            if match and match[1] in images:
                rule = next((name for start, end, name in numbered if start <= position < end), None)
                images[match[1]].add(f"{path}#{rule}" if rule else path)
    return images


def main(args):
    now = {image: {rule: fingerprint(rule) for rule in sorted(rules)}
           for image, rules in sorted(linked_rules().items())}
    recorded = json.loads(read(RECORD)) if os.path.exists(RECORD) else {}

    if args:
        images = args[1:]
        if args[0] != "--done" or not images:
            sys.exit(__doc__)
        for image in images:
            if image not in now:
                sys.exit(f"{image}: no such page in library/stills/")
            missing = [rule for rule, value in now[image].items() if value is None]
            if missing:
                sys.exit(f"{image}: linked to a rule that is not there: {', '.join(missing)}")
            recorded[image] = now[image]
        recorded = {image: rules for image, rules in sorted(recorded.items()) if image in now}
        with open(RECORD, "w", encoding="utf-8") as f:
            f.write(json.dumps(recorded, indent=2) + "\n")
        print("recorded", ", ".join(images))
        return 0

    stale = []
    for image, rules in now.items():
        before = recorded.get(image, {})
        reasons = []
        for rule in sorted(rules.keys() | before.keys()):
            if rule not in rules:
                reasons.append(f"no longer linked: {rule}")
            elif rules[rule] is None:
                reasons.append(f"not there: {rule}")
            elif rule not in before:
                reasons.append(f"newly linked: {rule}")
            elif rules[rule] != before[rule]:
                reasons.append(f"changed: {rule}")
        if reasons:
            stale.append(image)
            print(f"library/stills/{image}.md needs a recheck")
            for reason in reasons:
                print(f"  {reason}")
    if stale:
        print("\nLook at each picture again, correct its page and the rules' Shown in and Differs in lines,"
              "\nthen run: python3 tools/reviews.py --done " + " ".join(stale) +
              '\nSee "When a rule changes" in spec/conventions.md.')
    return 1 if stale else 0


sys.exit(main(sys.argv[1:]))
