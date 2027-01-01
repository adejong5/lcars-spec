#!/usr/bin/env python3
"""Builds the documentation website from the specification's own pages.

    python3 tools/website.py          write the site to _site/
    python3 tools/website.py --check  write nothing, and fail if a link or a marked rule is broken

Each page of spec/, themes/, tokens/, library/, badge/ and existing-specs/ becomes a page at the same
path. Nothing in _site/ is kept in the repository. The home page, the workbench, the styles and the
scripts are in website/. This needs Python 3 and nothing else.
"""
import glob, html, json, os, re, shutil, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CHECK = "--check" in sys.argv
OUT = "_site"
REPOSITORY = "https://github.com/adejong5/lcars-spec"
PAGES = ("spec/**/*.md", "themes/*.md", "tokens/*.md", "library/**/*.md", "badge/*.md", "existing-specs/*.md")
FILES = ("spec/**/*.svg", "themes/**/*.svg", "tokens/*.json", "library/stills/*.jpg", "badge/*.svg",
         "badge/*.json", "website/fonts/*", "website/*.css", "website/*.js")
CHAPTERS = ("principles geometry spacing typography looks color motion information alerts interaction "
            "accessibility sound").split()
MORE = "conformance example vocabulary conventions".split()

esc = html.escape
problems = []
find = lambda patterns: sorted({p for pattern in patterns for p in glob.glob(pattern, recursive=True)})


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def slug(heading):
    """The id GitHub gives a heading, so that a link works in both places."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    return re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")


def plain(text):
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip()


def address(path):
    """Where a Markdown file's page is, from the top of the site."""
    return re.sub(r"README\.md$", "index.md", path)[:-3] + ".html"


def relative(target, page):
    return os.path.relpath(target, os.path.dirname(address(page)) or ".")


pages, files = find(PAGES), find(FILES)


class Markdown:
    """The part of Markdown that this repository uses."""

    def __init__(self, page):
        self.page = page

    def link(self, target):
        if re.match(r"[a-z]+:", target):
            return target
        path, hash_, anchor = target.partition("#")
        if not path:
            return target
        full = os.path.normpath(os.path.join(os.path.dirname(self.page), path))
        if os.path.isdir(full) and full + "/README.md" in pages:
            full += "/README.md"
        if full in pages:
            return relative(address(full), self.page) + hash_ + anchor
        if full in files:
            return relative(full, self.page)
        kind = "tree" if os.path.isdir(full) else "blob"
        return f"{REPOSITORY}/{kind}/main/{full}{hash_}{anchor}"

    def inline(self, text):
        kept = []

        def keep(value):
            kept.append(value)
            return f"\0{len(kept) - 1}\0"

        def code(match):
            value = match[1]
            chip = f'<i class="chip" style="background:{value}"></i>' if re.fullmatch(r"#[0-9A-Fa-f]{6}", value) else ""
            return keep(f"<code{' class=hex' if chip else ''}>{chip}{esc(value)}</code>")

        def image(match):
            return keep(f'<img src="{esc(self.link(match[2]))}" alt="{esc(plain(match[1]))}" loading="lazy">')

        text = re.sub(r"`([^`]+)`", code, text)
        text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", image, text)
        text = esc(text, quote=False)
        text = re.sub(r"\[([^\]]*)\]\(([^)\s]+)\)",
                      lambda m: f'{keep(chr(60) + "a href=" + chr(34) + esc(self.link(html.unescape(m[2]))) + chr(34) + ">")}{m[1]}</a>', text)
        text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text, flags=re.S)
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text, flags=re.S)
        text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text, flags=re.S)
        while "\0" in text:
            text = re.sub("\0(\\d+)\0", lambda m: kept[int(m[1])], text)
        return text

    def blocks(self, text):
        """Splits text into (kind, value) pairs."""
        lines, i, found = text.split("\n"), 0, []
        start = re.compile(r"#{1,6} |```|\||> ?|- |\d+\. ")
        while i < len(lines):
            line = lines[i]
            if not line.strip() or line.startswith("<!--"):
                i += 1
            elif m := re.match(r"(#{1,6}) (.*)", line):
                found.append((f"h{len(m[1])}", m[2]))
                i += 1
            elif line.startswith("```"):
                end = next(j for j in range(i + 1, len(lines)) if lines[j].startswith("```"))
                found.append(("code", "\n".join(lines[i + 1:end])))
                i = end + 1
            elif line.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    rows.append([c.strip() for c in re.split(r"(?<!\\)\|", lines[i].strip()[1:-1])])
                    i += 1
                found.append(("table", [rows[0]] + rows[2:]))
            elif line.startswith(">"):
                quote = []
                while i < len(lines) and lines[i].startswith(">"):
                    quote.append(lines[i][1:].removeprefix(" "))
                    i += 1
                found.append(("quote", "\n".join(quote)))
            elif m := re.match(r"(- |\d+\. )", line):
                ordered, items = m[1] != "- ", []
                while i < len(lines):
                    if m := re.match(r"(- |\d+\. )", lines[i]):
                        if (m[1] != "- ") != ordered:
                            break
                        items.append([lines[i][len(m[1]):]])
                    elif lines[i].startswith("  "):
                        items[-1].append(re.sub(r"^ {2,3}", "", lines[i]))
                    elif lines[i].strip():
                        if not lines[i - 1].strip() or start.match(lines[i]):
                            break
                        items[-1].append(lines[i])
                    else:
                        items[-1].append("")
                    i += 1
                found.append(("ol" if ordered else "ul", ["\n".join(x).strip() for x in items]))
            else:
                paragraph = []
                while i < len(lines) and lines[i].strip() and not (paragraph and start.match(lines[i])):
                    paragraph.append(lines[i])
                    i += 1
                found.append(("p", "\n".join(paragraph)))
        return found

    def cards(self, rows):
        """A table whose rows each open a page with a drawing becomes a set of cards."""
        cards = []
        for row in rows[1:]:
            links = [(k, m) for k, cell in enumerate(row) if (m := re.fullmatch(r"\[([^\]]+)\]\(([\w-]+)\.md\)", cell))]
            drawing = os.path.join(os.path.dirname(self.page), "img", f"{links[0][1][2]}.svg") if len(links) == 1 else ""
            if drawing not in files:
                return ""
            at, link = links[0]
            words = "".join(f"<span>{self.inline(c)}</span>" for k, c in enumerate(row) if k != at)
            cards.append(f'<li><a class="card" href="{link[2]}.html"><span class="art"><img src="{relative(drawing, self.page)}" alt="" '
                         f'loading="lazy"></span><strong>{esc(link[1])}</strong>{words}</a></li>')
        return f'<ul class="cards">{"".join(cards)}</ul>' if cards else ""

    def table(self, rows):
        if cards := self.cards(rows):
            return cards
        head = "" if not any(rows[0]) else "<thead><tr>" + "".join(f"<th>{self.inline(c)}</th>" for c in rows[0]) + "</tr></thead>"
        body = "".join("<tr>" + "".join(f"<td>{self.inline(c)}</td>" for c in row) + "</tr>" for row in rows[1:])
        kind = ' class="facts"' if not head else ""
        return f'<div class="wide" tabindex="0"><table{kind}>{head}<tbody>{body}</tbody></table></div>'

    def render(self, blocks):
        return "\n".join(self.block(*b) for b in blocks)

    def block(self, kind, value):
        if kind[0] == "h" and kind[1:].isdigit():
            return f'<{kind} id="{slug(value)}">{self.inline(value)}</{kind}>'
        if kind == "p":
            inner = self.inline(value)
            return f"<figure>{inner}</figure>" if re.fullmatch(r"<img [^>]*>", inner) else f"<p>{inner}</p>"
        if kind == "code":
            return f'<pre tabindex="0"><code>{esc(value)}</code></pre>'
        if kind == "table":
            return self.table(value)
        if kind == "quote":
            return f"<blockquote>{self.render(self.blocks(value))}</blockquote>"
        items = []
        for item in value:
            inner = self.blocks(item)
            items.append("<li>" + (self.inline(inner[0][1]) if inner and inner[0][0] == "p" else "")
                         + self.render(inner[1:] if inner and inner[0][0] == "p" else inner) + "</li>")
        return f"<{kind}>{''.join(items)}</{kind}>"


class Page:
    """One Markdown file, read into its title, its lead and its parts."""

    def __init__(self, path):
        self.path, self.md = path, Markdown(path)
        blocks = self.md.blocks(read(path))
        self.title = blocks[0][1]
        self.lead = blocks[1][1] if blocks[1][0] == "p" and not blocks[1][1].startswith(("!", "**")) else ""
        self.parts, self.rules = [], []
        rest = blocks[2 if self.lead else 1:]
        i = 0
        while i < len(rest):
            kind, value = rest[i]
            named = re.match(r"([A-Z]\d+)\. (.*)", value) if kind == "h3" else None
            opened = re.match(r"\*\*([A-Z]\d+)\.\*\* (.*)", rest[i + 1][1], re.S) \
                if kind == "h3" and i + 1 < len(rest) and rest[i + 1][0] == "p" else None
            if not named and not opened:
                self.parts.append(rest[i])
                i += 1
                continue
            end = next((j for j in range(i + 1, len(rest)) if rest[j][0] in ("h1", "h2", "h3")), len(rest))
            body = rest[i + 1:end]
            if opened:
                body[0] = ("p", opened[2])
            rule = {"id": (named or opened)[1], "title": named[2] if named else value, "anchor": slug(value),
                    "body": [], "facts": [], "page": self}
            words = ""
            for block in body:
                if block[0] == "ul" and block[1][0].startswith("**Why:**"):
                    rule["facts"] = [re.match(r"\*\*(.+?)[:,]?\*\*:? ?(.*)", x, re.S).groups() for x in block[1]]
                else:
                    rule["body"].append(block)
                    if not rule["facts"]:
                        words += json.dumps(block[1]) + " "
            rule["words"] = [w for w in ("must", "should", "may") if re.search(rf"\b{w}\b", words)]
            rule["text"] = plain(" ".join(b[1] if b[0] == "p" else " ".join(b[1]) for b in rule["body"] if b[0] in ("p", "ul", "ol")))
            self.rules.append(rule)
            self.parts.append(("rule", rule))
            i = end


site = {p: Page(p) for p in pages}
rules = {r["id"]: r for p in site.values() for r in p.rules}
home = json.loads(read("website/home.json"))


def sentence(text):
    return re.match(r".*?[.?!](?= |$)|.*", plain(text))[0]


def rule_html(rule, md):
    chips = "".join(f'<span class="word {w}">{w}</span>' for w in rule["words"])
    facts = "".join(f"<div><dt>{esc(name)}</dt><dd>{md.inline(text[:1].upper() + text[1:])}</dd></div>" for name, text in rule["facts"])
    return (f'<article class="rule" id="{rule["anchor"]}" data-words="{" ".join(rule["words"])}">'
            f'<div class="mark"><a href="#{rule["anchor"]}" aria-label="Link to rule {rule["id"]}">{rule["id"]}</a>{chips}</div>'
            f'<div class="text"><h3>{md.inline(rule["title"])}</h3>{md.render(rule["body"])}</div>'
            f'<dl class="facts">{facts}</dl></article>')


# The pages of each part of the site, in the order of its side menu.
def listed(folder):
    """The pages of a folder, in the order its own README links to them."""
    order = re.findall(r"\]\(((?:stills/)?[\w-]+\.md)(?:#[\w-]+)?\)", read(folder + "/README.md"))
    found = [folder + "/README.md"] + [f"{folder}/{name}" for name in dict.fromkeys(order)]
    return [p for p in found if p in site]


SECTIONS = [
    ("Rules", "rules.html", [f"spec/{c}.md" for c in CHAPTERS] + [f"spec/{c}.md" for c in MORE]),
    ("Parts", "spec/components/index.html", listed("spec/components") + listed("spec/patterns")),
    ("Layouts", "spec/layouts/index.html", listed("spec/layouts")),
    ("Themes", "themes/index.html", listed("themes") + ["tokens/README.md"]),
    ("Library", "library/index.html", listed("library")),
    ("About", "existing-specs/index.html", listed("existing-specs") + ["badge/README.md"]),
]
where = {p: s for s in SECTIONS for p in s[2]}
for p in pages:
    if p not in where:
        problems.append(f"{p}: is in no section of the website")
MENU = [(name, target) for name, target, _ in SECTIONS if name != "About"] + [("Workbench", "workbench.html")]


def shell(path, title, body, description="", current="", kind=""):
    """Puts the header and the footer round a page. The path is its place in the site."""
    up = "../" * path.count("/")
    menu = "".join(f'<li><a href="{up}{target}"{" aria-current=" + chr(34) + "true" + chr(34) if name == current else ""}>{name}</a></li>' for name, target in MENU)
    disclaimer = re.search(r"## Disclaimer\n\n(.*?)\n\n## ", read("README.md"), re.S)[1]
    disclaimer = "".join(f"<p>{esc(' '.join(p.split()))}</p>" for p in disclaimer.split("\n\n"))
    full = title if path == "index.html" else f"{title} · LCARS spec"
    script = f'<script src="{up}website/workbench.js" defer></script>' if path == "workbench.html" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="{up}website/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}website/fonts/public-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}website/site.css">
<script src="{up}website/site.js" defer></script>{script}
</head>
<body class="{kind}">
<a class="skip" href="#main">Skip to the content</a>
<header class="top"><a class="name" href="{up}index.html">LCARS spec</a>
<nav aria-label="Site"><ul>{menu}</ul></nav>
<form action="{up}rules.html" role="search"><label for="find">Find</label><input id="find" name="q" type="search" placeholder="Rule, part or id"></form></header>
{body}
<footer class="foot"><div><p>An unofficial specification, and a draft. It changes as rules are tested.</p>
<p><a href="{up}existing-specs/index.html">Sources</a> <a href="{up}badge/index.html">Badge</a> <a href="{REPOSITORY}">Repository</a> <a href="{REPOSITORY}/issues/new">Send a correction</a> <a href="{REPOSITORY}#attributions">Attributions</a> <a href="{REPOSITORY}#license">License</a></p></div>
<div class="small">{disclaimer}</div></footer>
</body>
</html>
"""


def side(page):
    """The side menu. On a phone it folds away."""
    name, _, members = where[page]
    groups = {"Rules": [("Chapters", members[:len(CHAPTERS)]), ("Using them", members[len(CHAPTERS):])],
              "Parts": [("Components", [m for m in members if "components" in m]), ("Patterns", [m for m in members if "patterns" in m])]
              }.get(name, [(name, members)])
    items = ""
    for group, paths in groups:
        items += f"<h2>{group}</h2><ul>"
        for p in paths:
            count = f"<span>{len(site[p].rules)}</span>" if site[p].rules else ""
            label = "Overview" if p.endswith("README.md") and p != "tokens/README.md" and p != "badge/README.md" else site[p].title
            current = ' aria-current="page"' if p == page else ""
            items += f'<li><a href="{relative(address(p), page)}"{current}>{esc(plain(label))}{count}</a></li>'
        items += "</ul>"
    return f'<details class="side" open><summary>{name} menu</summary><nav aria-label="{name}">{items}</nav></details>'


def document(page):
    p = site[page]
    md = p.md
    main = ""
    if p.rules:
        count = lambda w: sum(w in r["words"] for r in p.rules)
        main += '<div class="tools" hidden><div role="group" aria-label="Show rules that say">'
        main += f'<button type="button" data-show="" aria-pressed="true">All {len(p.rules)}</button>'
        main += "".join(f'<button type="button" data-show="{w}" aria-pressed="false">{w.capitalize()} {count(w)}</button>' for w in ("must", "should", "may") if count(w)) + "</div></div>"
        main += '<p class="jump">' + " ".join(f'<a href="#{r["anchor"]}" title="{esc(plain(r["title"]))}">{r["id"]}</a>' for r in p.rules) + "</p>"
    main += "\n".join(rule_html(v, md) if k == "rule" else md.block(k, v) for k, v in p.parts)
    if page in ("spec/geometry.md", "spec/spacing.md", "spec/typography.md", "spec/color.md", "spec/components/elbow.md"):
        tool, words = {"geometry": ("elbow", "Try an elbow"), "elbow": ("elbow", "Try an elbow"), "spacing": ("gaps", "Try the gaps"),
                       "typography": ("text", "Work out a text size"), "color": ("contrast", "Check a color")}[os.path.basename(page)[:-3]]
        main = f'<p class="try"><a class="button" href="{relative("workbench.html", page)}#{tool}">{words} in the workbench</a></p>' + main
    turn = lambda q, word: f'<a href="{relative(address(q), page)}"><span>{word}</span>{esc(plain(site[q].title))}</a>'
    members = where[page][2]
    i = members.index(page)
    main += '<nav class="turn" aria-label="Next and previous">' + (turn(members[i - 1], "Previous") if i else "<span></span>") \
        + (turn(members[i + 1], "Next") if i + 1 < len(members) else "") + "</nav>"
    main += f'<p class="source"><a href="{REPOSITORY}/blob/main/{page}">See this page in the repository</a></p>'
    lead = f"<p>{md.inline(p.lead)}</p>" if p.lead else ""
    body = (f'<div class="title"><h1>{md.inline(p.title)}</h1>{lead}</div>'
            f'<div class="columns">{side(page)}<main id="main">{main}</main></div>')
    return shell(address(page), plain(p.title), body, plain(p.lead) or f"{plain(p.title)}, in the LCARS specification.", where[page][0], "doc")


def home_page():
    spots = ""
    marks = ""
    for n, spot in enumerate(home["spots"]):
        rule = rules.get(spot["rule"])
        if not rule:
            problems.append(f"website/home.json: no rule {spot['rule']}")
            continue
        md = Markdown("index.md")
        target = f"{address(rule['page'].path)}#{rule['anchor']}"
        why = dict(rule["facts"]).get("Why", "")
        marks += f'<a class="spot" href="#spot-{n}" style="left:{spot["x"]}%;top:{spot["y"]}%" aria-label="{esc(spot["part"])}, rule {spot["rule"]}"><span>{spot["rule"]}</span></a>'
        body = Markdown(rule["page"].path)
        body.link = lambda t, p=rule["page"].path: inner_link(t, p)
        text = body.render([b for b in rule["body"] if b[0] == "p"][:1])
        spots += (f'<section class="note" id="spot-{n}"><p class="part">{esc(spot["part"])}</p><h2>{spot["rule"]}. {md.inline(rule["title"])}</h2>'
                  f'<p class="here">{esc(spot["note"])}</p>{text}<p>Why: {body.inline(why)}</p><p><a href="{target}">Read rule {spot["rule"]}</a></p></section>')
    anchors = {slug(v) for k, v in site["spec/example.md"].parts if k == "h2"}
    steps = ""
    for step in home["steps"]:
        if step["at"] not in anchors:
            problems.append(f"website/home.json: no heading {step['at']} in spec/example.md")
        steps += f'<li><a href="spec/example.html#{step["at"]}"><strong>{esc(step["name"])}</strong>{esc(step["text"])}</a></li>'
    row = lambda p: (f'<li><a href="{address(p)}"><strong>{esc(plain(site[p].title))}</strong><span>{esc(sentence(site[p].lead))}</span>'
                     f'<em>{len(site[p].rules)} rules</em></a></li>')
    chapters = "".join(row(f"spec/{c}.md") for c in CHAPTERS)
    drawn = lambda folder: len(glob.glob(f"{folder}/*.md")) - 1
    values = {"marks": marks, "spots": spots, "steps": steps, "chapters": chapters, "rules": len(rules),
              "components": drawn("spec/components"), "patterns": drawn("spec/patterns"), "layouts": drawn("spec/layouts"),
              "themes": drawn("themes"), "repository": REPOSITORY}
    body = re.sub(r"\{\{(\w+)\}\}", lambda m: str(values[m[1]]), read("website/home.html"))
    return shell("index.html", "LCARS spec: how LCARS screens are designed", body,
                 "An unofficial specification of the LCARS design language: what each part of a screen is and how it is measured, for any toolkit.", "", "home")


def inner_link(target, page):
    """A link on a page, as it reads from the top of the site."""
    found = Markdown.link(Markdown(page), target)
    if re.match(r"[a-z]+:", found):
        return found
    here = address(page)
    return here + found if found.startswith("#") else os.path.normpath(os.path.join(os.path.dirname(here), found))


def rules_page():
    """Every rule, then every other page and term, as one list that the script can filter."""
    listing = ""
    chapters = [p for p in SECTIONS[0][2] + ["spec/components/README.md", "spec/layouts/README.md"] if site[p].rules]
    for p in chapters:
        listing += f'<section><h2><a href="{address(p)}">{esc(plain(site[p].title))}</a></h2><ul class="index">'
        for r in site[p].rules:
            chips = "".join(f'<span class="word {w}">{w}</span>' for w in r["words"])
            listing += (f'<li data-words="{" ".join(r["words"])}"><a href="{address(p)}#{r["anchor"]}"><b>{r["id"]}</b>'
                        f'<span><strong>{esc(plain(r["title"]))}</strong>{esc(r["text"])}</span><i>{chips}</i></a></li>')
        listing += "</ul></section>"
    others = ""
    for name, _, members in SECTIONS:
        for p in members:
            if p not in chapters or name != "Rules":
                label = {"Parts": "Part" if "components" in p else "Pattern", "Layouts": "Layout", "Themes": "Theme", "Library": "Image"}.get(name, "Page")
                label = "Page" if p.endswith("README.md") else label
                others += f'<li><a href="{address(p)}"><b class="kind">{label}</b><span><strong>{esc(plain(site[p].title))}</strong>{esc(sentence(site[p].lead))}</span></a></li>'
    at = ""
    for kind, value in site["spec/vocabulary.md"].parts:
        if kind == "h2":
            at = slug(value)
        elif kind == "table":
            for cells in value[1:]:
                if re.fullmatch(r"\*\*[^*]+\*\*", cells[0]) and len(cells) > 2:
                    others += f'<li><a href="spec/vocabulary.html#{at}"><b class="kind">Word</b><span><strong>{esc(plain(cells[0]))}</strong>{esc(plain(cells[1]))}</span></a></li>'
    listing += f'<section class="others"><h2>Parts, layouts, themes and words</h2><ul class="index">{others}</ul></section>'
    count = lambda w: sum(w in r["words"] for r in rules.values())
    buttons = "".join(f'<button type="button" data-show="{w}" aria-pressed="false">{w.capitalize()} {count(w)}</button>' for w in ("must", "should", "may"))
    body = (f'<div class="title"><h1>All rules</h1><p>{len(rules)} rules. A must is needed to '
            '<a href="spec/conformance.html">conform</a>. A should needs a reason to break.</p></div>'
            f'<main id="main" class="all"><div class="tools" hidden><label for="q">Find a rule, a part or a word</label><input id="q" type="search" autocomplete="off">'
            f'<div role="group" aria-label="Show rules that say"><button type="button" data-show="" aria-pressed="true">All {len(rules)}</button>{buttons}</div>'
            f'<p id="found" role="status"></p></div>{listing}</main>')
    return shell("rules.html", "All rules", body, f"All {len(rules)} rules of the LCARS specification, and every part, layout, theme and word.", "Rules", "list")


def workbench():
    base = json.loads(read("tokens/base.tokens.json"))
    themes = {}
    for path in sorted(glob.glob("tokens/*.tokens.json")):
        name = os.path.basename(path)[:-len(".tokens.json")]
        if name != "base":
            colors = json.loads(read(path))["color"]
            groups = [colors] if any("$value" in v for v in colors.values() if isinstance(v, dict)) else [v for k, v in colors.items() if k[0] != "$"]
            themes[plain(site[f"themes/{name}.md"].title)] = {k: v["$value"]["hex"] for g in groups for k, v in g.items() if isinstance(v, dict) and "$value" in v}
    data = json.dumps({"ratio": base["ratio"], "themes": themes}).replace("</", "<\\/")
    link = lambda m: f'<a href="{address(rules[m[1]]["page"].path)}#{rules[m[1]]["anchor"]}">{m[1]}</a>'
    body = re.sub(r"\{\{([A-Z]\d+)\}\}", link, read("website/workbench.html")) + f'<script type="application/json" id="data">{data}</script>'
    return shell("workbench.html", "Workbench", body, "Try the sizes of an LCARS screen: an elbow, the gaps, the text and the colors, each checked against its rule.", "Workbench", "bench")


made = {address(p): document(p) for p in pages}
made.update({"index.html": home_page(), "rules.html": rules_page(), "workbench.html": workbench()})

# Every link and picture on the site leads somewhere.
files += ["website/icon.svg"]
ids = {path: set(re.findall(r'\bid="([^"]+)"', text)) for path, text in made.items()}
for path, text in made.items():
    for target in re.findall(r'(?:href|src|action)="([^"]*)"', text):
        target = html.unescape(target)
        if re.match(r"[a-z]+:", target):
            continue
        file, _, anchor = target.partition("#")
        full = os.path.normpath(os.path.join(os.path.dirname(path), file)) if file else path
        if full not in made and full not in files:
            problems.append(f"{path}: no file {target}")
        elif anchor and anchor not in ids.get(full, ()):
            problems.append(f"{path}: no heading {target}")

for problem in dict.fromkeys(problems):
    print(problem)
if problems:
    sys.exit(1)
if not CHECK:
    shutil.rmtree(OUT, ignore_errors=True)
    for path, text in made.items():
        os.makedirs(os.path.dirname(f"{OUT}/{path}") or OUT, exist_ok=True)
        with open(f"{OUT}/{path}", "w", encoding="utf-8") as f:
            f.write(text)
    for path in files:
        os.makedirs(os.path.dirname(f"{OUT}/{path}"), exist_ok=True)
        shutil.copyfile(path, f"{OUT}/{path}")
    print(f"wrote {len(made)} pages to {OUT}/")
