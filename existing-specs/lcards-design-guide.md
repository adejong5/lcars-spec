# LCARdS design guide

- **Where:** https://lcards.unimatrix01.ca/getting-started/lcars-design.html and https://lcards.unimatrix01.ca/getting-started/lcars-patterns.html
- **Repository:** https://github.com/snootched/LCARdS (`doc/getting-started/lcars-design.md`, `lcars-patterns.md`)
- **Author:** snootched
- **License of the text:** MIT

## What it is

Two documentation pages for LCARdS, a card system for Home Assistant dashboards. The first
is a guide to making a screen look like LCARS. The second is a catalogue of about thirty
layout patterns with configuration to copy. The pages describe themselves as guidelines to
pick from.

## What it has

- **Two looks.** Thin, dark Picard screens and thick, colourful classic screens, with how
  they differ in structure, colour, buttons and main display.
- **Colour roles.** Main structure, secondary, dark structure, accent, data, alert and text,
  and when to set colour by entity state or by hand.
- **Structure rules.** Black canvas, sweeps and elbows forming frames, segmented bars, one
  gap size, label and title placement, and filling empty space with structure.
- **Scale and density, with numbers.** Small parts per screen, the share of a screen that
  is black, typical block sizes, title and label sizes relative to the screen, and edge
  column widths, measured at one screen width.
- **Motion and alerts.** Keep a screen mostly still, animate entrances once, and let an
  alert recolour the whole screen.
- **Screen archetypes.** Eleven whole-screen shapes, each with a grid sketch and an example.
- **A pattern catalogue.** Frames and headers, controls, readings and space fillers, with
  sizing and rules for how sweeps, gutters and curves meet.
- **A checklist** of targets to review a screen against.
- **Its sources.** An analysis of hundreds of reference screens, production panels from
  three series, and two fan projects.

## What it is missing

- **Colour values.** Roles are named. The palette is left to the theme.
- **Typography.** Condensed capitals, right-aligned labels and letter height relative to a
  block. No typeface, scale or fitting rules.
- **Frame geometry.** Sweeps and elbows are described, without radii or ratios.
- **Information design.** Real readings and decorative numbers are meant to look alike.
  Nothing on telling data from controls or on what each screen is for.
- **Accessibility.** No contrast figures or touch sizes.
- **Sound** in the design pages. Sound is configured elsewhere in the docs.
- **Rule ids.**
- **Independence.** Token names, card types and every example are LCARdS's own.
- **The method** behind the measured numbers.

## Worth carrying over

- Era as a design axis, with a profile for each look.
- Density targets stated as numbers.
- Screen archetypes separate from the patterns that fill them.
- A review checklist with targets.
- A motion budget: how much of a screen may move at once.

## How it was read

Both pages were read on the website. The repository was cloned to confirm the files and
the license.
