# LCARS-ESP32 design guide

- **Where:** https://github.com/dorofino/LCARS-ESP32/blob/main/LCARS_DESIGN_GUIDE.md
- **Author:** dorofino
- **License of the text:** MIT

## What it is

One long guide for an LCARS display engine on ESP32 boards with small screens. It says it
serves two purposes: a reference for extending the engine, and a standalone guide to LCARS
on embedded hardware. It is the most complete single document on the look itself.

## What it has

- **Origin and canon.** Why LCARS looks as it does, as a result of how the sets were built.
- **Core visual principles.** Black background, warm structure and cool data, asymmetry,
  rounded ends, capitals, elbows and segmented sidebars.
- **Eras.** A table of how the look changed from TNG through Lower Decks.
- **Geometry.** Elbows in four orientations with their anatomy, bars, sidebars and the
  standard frame, with drawings.
- **Colour.** Three palettes with values, and a role for each colour.
- **A theme structure** and how to write a theme.
- **Typography.** The typeface and why, a seven-step size scale with a use for each step,
  automatic capitals, and alignment.
- **Layout.** Frame dimensions, the content area for two displays, and a table of vertical
  spacings by context.
- **Animation.** A boot sequence, screen transitions, easing and continuous animations.
- **Sound.** Principles and a catalogue of beeps.
- **Widgets.** Label, value with label, progress bar, status row, separator, donut gauge,
  pill button, data cascade, blinking indicator and number formatting.
- **Quick-reference tables** of layout constants, timings, spacings and font sizes.
- **External references,** including where its palette comes from.

## What it is missing

- **Information design.** Nothing on what to show, where, or how screens relate.
- **Density.**
- **Accessibility.** No contrast, colour vision or touch guidance.
- **Sizing by distance.** All sizes are pixels for screens 320 pixels wide.
- **More than one layout.** The standard frame only.
- **Alert levels.** A blinking indicator, without a system of states.
- **Rule ids and a checklist.**
- **Independence.** The geometry is explained through one drawing library, and colour
  values are in that hardware's 16-bit format.

## Worth carrying over

- The link from production constraints to visual rules, as a way to state principles.
- Elbow anatomy with named parts.
- A size scale where each step has a named use.
- A sound catalogue.
- Quick-reference tables at the end.

## How it was read

The repository was cloned. The canon, geometry, typography, layout and reference sections
were read. The rest was read by its headings.
