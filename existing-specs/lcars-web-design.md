# LCARS Web Design

- **Where:** https://github.com/Nishargo/lcars-web-design
- **Author:** Nishargo
- **Files:** `SKILL.md`, `references/design-system.md`, `references/color-palettes.md`, `references/animations.md`, `templates/`
- **License of the text:** MIT

## What it is

An agent skill for building TNG-style LCARS pages in plain HTML and CSS. The reference
files are short and dense, and written as rules to follow exactly.

## What it has

- **Five rules.** Everything implies function, the frame is the interface, colour is
  semantic, type is condensed capitals and sparse, and light is flat.
- **Geometry.** The frame derived from a bar height and a column width, with gap, outer and
  inner radii, and thickness floors by display size. The elbow radii are elliptical.
- **Three layout patterns.** A main console, a handheld and a wall panel.
- **A type scale.** Weight and size for title, button labels, readout numbers, readout
  labels and status text, with letter spacing.
- **Component anatomy.** Button, title bar, readout block, panel and status dot.
- **Palettes by era,** with values, and a table of which colour family belongs to which
  department.
- **Motion.** Five named moves, hard blinks, no easing, staggered start-up and a timing card.
- **Alert mode.** A palette swap for red alert.
- **Sound.** Procedural panel beeps.
- **Accessibility.** Contrast figures, a minimum touch size, risky colour pairs for colour
  vision, a reading-distance test and a reduced-motion rule.
- **Historical notes** on how the look changed by season and film.
- **A verification checklist** and a list of pitfalls.

## What it is missing

- **Information design.**
- **Density.**
- **Grid and spacing** beyond one gap and the thickness floors.
- **Sizing by distance** beyond one test at two metres.
- **Sources.** The history and the canon claims carry no citations.
- **Rule ids.**
- **Independence.** The geometry is stated as CSS properties and pseudo-elements.

## Worth carrying over

- Deriving the whole frame from two measurements.
- Thickness floors by display size.
- Colour families by department.
- The accessibility section, which is the fullest found.
- A list of pitfalls beside the rules.

## How it was read

The repository was cloned. The design-system reference was read in full. The skill file and
the other references were read by their headings.
