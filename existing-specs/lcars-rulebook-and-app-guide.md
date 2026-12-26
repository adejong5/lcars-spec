# LCARS rulebook and app guide

- **Where:** https://github.com/TeMPOraL/lcars-app-guide
- **Author:** TeMPOraL
- **Files:** `LCARS-RULEBOOK.md` (draft v0.4, November 2026), `GUIDE.md`, `PLATFORMS.md`, `OPEN.md`, `tokens/`, `docs/catalog/`
- **License of the text:** none stated

## What it is

The closest thing found to a specification. The rulebook is a design language for working
displays that look like LCARS and can be operated under pressure. It was worked out on one
control panel and is meant to carry over to others. The guide is a condensed version for
phone and web apps. Both are one person's rules for their own projects, written to be
pointed to from those projects.

## What it has

- **Principles that outrank rules.** Five of them, led by function over form. A rule that
  works against a principle loses.
- **Rule ids and standing.** Every rule has an id (L1, C2, T7) and is marked adopted,
  proposed or open. Each carries a reason and where it was seen. The guide adds its own
  standing marks for what the owner said, what was only used, and what is proposed.
- **A display hierarchy.** Four levels from overview to diagnostics, each with a job, a
  reading distance and whether it is operable.
- **Frame rules.** One C-shaped frame per screen, no closed boxes, two frame weights, fixed
  places, and rules for insets. Frame sizes are given per display in a table: sidebar,
  header, footer, both radii, gap and margins.
- **Colour with meaning.** A palette with values and a role for each colour, including how
  often each is used.
- **Typography and numbers.** Antonio in capitals with fixed-width digits, units in labels,
  update rates for changing digits, precision, countdown format, one time axis for plots.
- **Text size from viewing distance.** Character height as a visual angle, with a table
  from phone distance to across a room, and contrast floors.
- **Alert levels.** Warning, caution, advisory and status, defined by what the operator
  must do and by when.
- **Choosing a representation.** When to use a number, a bar, a trend, a plot or a diagram,
  and how graphs, fields and diagrams are drawn.
- **A pattern catalog.** Eighteen example screens with a named pattern index.
- **Sources.** Human-factors standards from aviation, shipping, process control and
  spaceflight, with a note of which were read directly.
- **An open-questions file,** including where the guide and the rulebook differ.

## What it is missing

- **Eras.** One look only. Nothing on how TNG, Nemesis, Lower Decks or Picard screens differ.
- **A component catalogue of the classic parts.** Pills, bars, caps and sweeps are used but
  not listed with their shapes and sizes.
- **Grid and spacing as a system.** There is a frame gap and per-display sizes, not a unit grid.
- **Density targets.** A graphic must earn its area, but there are no counts or shares.
- **Motion.** Update rates and rest-and-wake are covered. Animation is not.
- **Sound.**
- **A neutral token format.** Tokens are a CSS file and two Kotlin files.
- **A conformance checklist.** The guide says to check a screen against every rule, without a list.
- **A license.**
- **Independence from its apps.** Many rules cite the author's own panels as evidence, and
  the palette appendix is one app's colour table.

## Worth carrying over

- Rule ids with a standing mark, a reason and an example.
- Principles that outrank rules.
- Text size from viewing distance and visual angle. This is the principled form of a
  legibility limit.
- Alert levels defined by the response they need.
- The display hierarchy.
- A file of open questions kept beside the rules.

## How it was read

The repository was cloned. The rulebook's opening, principles, hierarchy, frame, typography,
sources and palette sections were read in full, and the rest by its headings. The guide and
the platform file were read in part. The catalog was not opened.
