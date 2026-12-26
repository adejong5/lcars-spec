# HA-LCARS

- **Where:** https://github.com/th3jesta/ha-lcars
- **Author:** th3jesta
- **License of the text:** MIT

## What it is

An LCARS theme for Home Assistant's own screens. Its README is installation and
configuration, not a design guide. It is included because two other projects take their
colour roles and theme names from it, which makes its theme file a shared reference.

## What it has

- **About twenty themes** by era and setting, each in light and dark.
- **Colour roles.** A small set of named roles that every theme assigns from a shared
  palette, each with a text colour.
- **A font order.** Tungsten, then Antonio, then system faces.
- **Named classes for the parts of a page.** Header, middle and footer bars, and four
  button shapes: lozenge, bullet, capped and barrel.
- **A note on contrast.** Light modes exist because panels from the productions do not
  always meet current contrast standards.
- **Optional sound** for buttons and taps.
- **A credit** to thelcars.com for its colour codes and font choice.

## What it is missing

- **Principles and written design rules.**
- **Frame geometry, grid and spacing.**
- **Screen layouts.**
- **Information design, density and motion.**
- **Alert levels,** beyond red-alert variants of some themes.
- **Rule ids and a checklist.**
- **Independence.** Everything is expressed as Home Assistant theme variables.

## Worth carrying over

- A small fixed set of roles that every theme must assign.
- A text colour paired with every fill.
- Names for the button shapes.

## How it was read

The repository was cloned. The first half of the README was read on the website, and the
font and role settings were read in the theme source.
