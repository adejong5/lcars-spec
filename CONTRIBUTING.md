# Contributing

Corrections, rules, sources and example images are welcome. Open an
[issue](https://github.com/adejong5/lcars-spec/issues) to talk about an idea, or a pull request if
you have the text ready.

By contributing, you agree that your work is published under this repository's
[MIT license](LICENSE). Example images from the shows are the exception. They
[belong to their owners](README.md#images-from-the-shows).

## A rule

A rule can come from a working application or from the shows.
[Conventions](spec/conventions.md) explains how one is written. A new rule needs:

- **The rule** in one or two sentences, with *must*, *should* or *may*.
- **Why:** the reason.
- **From:** the application that states it or does it, with a link to the file, or the episode or film
  that shows it, with the time.
- **Standing:** always *Proposed*. The maintainer adopts it.

Give it the next free number in its chapter. If it says *must*, add a check to
[Conformance](spec/conformance.md). If it holds a value, add a [token](tokens/README.md).

If you change a rule, recheck the library images linked to it, as
[Conventions](spec/conventions.md#when-a-rule-changes) explains.

If a source disagrees with an existing rule, say so in the chapter, with the position of each source.
Do not pick a winner. The maintainer decides.

## A source

The shows and films in [Conventions](spec/conventions.md#which-productions-count) are already sources.
Cite the episode or film and the time.

An application can be a source if:

- its license allows its ideas and text to be used here, such as MIT or Apache 2.0, and is stated in
  the project itself
- it shows or explains LCARS, and does not redesign it on purpose

Give its link, its author, its license and the commit you read. Add it to the table in
[Conventions](spec/conventions.md#where-rules-come-from) and to the attributions in the
[README](README.md#attributions).

## An example image

A still from an episode or film, or a photograph of a production panel, can go in the library as an
example. Add the file and a page for it to `library/stills/`, both named by its id, and a row to the
[library](library/README.md) that says where the picture is from and what it demonstrates. The page
shows the picture at the top, with a caption that names the owner of the copyright. Its source must be
confirmed: name the episode or film, or link to where the owner published it. The image is not covered
by the MIT license.

When its page is ready and the rules it shows are linked, run `python3 tools/reviews.py --done` with
its id. That records which wording of each rule it was checked against.

## A theme or a color

Change the [token](tokens/README.md#changing-a-value), and let the script write the tables. Say where
the value comes from. That can be an episode or film: give the time, and say that the value is
approximate. A color without a source cannot be added.

## What cannot be accepted

- Anything from [TheLCARS.com](https://www.thelcars.com)'s template: HTML, CSS, scripts, images or
  sounds, changed or not. [Its license](https://www.thelcars.com/license/) does not fit with MIT.
- Clips, sounds or logos from the shows, and images from them outside the library or without a
  confirmed source. Cite the episode or film instead.
- Text copied from a project that states no license.

## Before you open a pull request

- If you changed anything in `spec/`, `themes/` or `tokens/`, run `python3 tools/skill.py`. It updates the
  copy that the [design skill](skills/lcars-design/README.md) uses.
- Run `python3 tools/tables.py --check`, `python3 tools/skill.py --check` and `python3 tools/reviews.py`.
  All must print nothing.
- Run `python3 tools/website.py --check`. It fails if a link on the [website](website/README.md) is broken,
  or if a new page is in no section of it.
- Use the words in the [vocabulary](spec/vocabulary.md), and American spelling.
- Draw your own diagrams, as SVG, in the colors of a theme. If one has text, put the typeface in it with
  `python3 skills/lcars-design/scripts/embed_font.py` and the file's name.
- Write rules for any device, not for one toolkit.
