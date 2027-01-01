# Principles

The rules every other chapter rests on. The first group gives the reasons that outrank other
rules. The second says what a screen needs to read as LCARS at all.

[Conventions](conventions.md) explains the ids, the standing marks and the short names of the
sources. A rule with an example image has a "Shown in" line.

## Principles that outrank rules

Where a rule in another chapter works against one of these, the principle wins. Where two of
these conflict, the earlier one wins.

### P1. A control never looks like a readout

A part that acts when pressed must look different from a part that only shows something. A
readout or a decorative part must never be drawn as a control. Parts that are only decoration,
such as filler blocks and code numbers, may be used within that limit.

- **Why:** a viewer has to know what can be touched before touching it. A button that does
  nothing misleads.
- **From:** Duotronic. LCARdS and Duotronic both use decorative parts.
- **Standing:** Adopted. Decoration was a [settled conflict](#settled-conflicts). Duotronic also
  shows sensor states in pills, so shape alone does not tell the two apart. What does is
  the group they sit in, and their names ([B4](components/README.md#control-or-readout)).

### P2. A screen can be read from where it is used

Text and values must be legible at the distance the screen is read from, against the color
behind them. When the look and legibility conflict, legibility wins.

- **Why:** the style began as panels that had to read on camera. A screen that cannot be read
  has lost its purpose.
- **From:** Web, which tests a screen from 2 meters. ESP32, on why the style looks as it does.
  Duotronic, which holds text on a generated theme's fills to a contrast of 4.5:1.
- **Standing:** Adopted, as a combination of the three.

### P3. Color is assigned by role

Each color on a screen should come from a role, such as frame, data, accent or alert. The colors
that mean an alert must keep that meaning in every theme. Alert and level colors must not be used as
decoration.

- **Why:** a viewer learns a color once. If it also appears as decoration, it stops telling
  them anything.
- **From:** LCARdS, Duotronic, ESP32, Web, HA-LCARS. The fixed alert
  colors are Duotronic's.
- **Standing:** Adopted. Duotronic lets a designer pick a palette color as decoration, so the
  first sentence is a *should*, and the bar on decorating with alert colors is this
  specification's own.

### P4. Motion is kept for what needs attention

A screen at rest should be mostly still, with only small parts moving. Blink, strobe and pulse
should mark a condition that needs attention.

- **Why:** the eye goes to whatever moves. If everything moves, nothing stands out.
- **From:** LCARdS, which finds about a twentieth of a screen moving at a time. Duotronic.
- **Standing:** Adopted.

### P5. One screen does one job

A screen should answer one question or run one system, and fit its console without scrolling.

- **Why:** a console is read at a glance. Content below the edge is content nobody sees.
- **From:** Duotronic. LCARdS, which composes each screen for its own job.
- **Standing:** Adopted.

## What makes a screen LCARS

A screen that meets every *must* here reads as LCARS, whatever its theme or layout. The
*should* rules are what most often separate a convincing screen from an imitation.

### L1. The background is black

The background must be pure black, and content must sit on black, not on colored panels.

- **Why:** every shape is defined by the black around it.
- **From:** LCARdS, Duotronic, ESP32, Web.
- **Standing:** Adopted.
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md).

### L2. Elbows make the frame

A screen must be framed by at least one elbow, where a horizontal bar turns 90° into a
vertical one with a curved outer and inner corner. This includes handheld screens, where the
frame may be narrower. A frame may be weighted to one side, or have matching left and right
halves.

- **Why:** the elbow is the signature shape of the style.
- **From:** LCARdS, Duotronic, ESP32, Web.
- **Standing:** Adopted. Handheld screens and matching halves were
  [settled conflicts](#settled-conflicts).
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md).

### L3. Black gaps part the pieces

Neighboring blocks, segments and bars must be separated by a black gap, and must never touch.
Long bars and sidebars should be split into pieces of different lengths.

- **Why:** the gaps make one band read as many parts.
- **From:** LCARdS, Duotronic, ESP32 for the gap. LCARdS for the varied lengths.
- **Standing:** Adopted. The size of the gap is left to the measures chapters.
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md).

### L4. Color is flat

Every part must be filled with flat color, with no gradient, shadow, bevel or glow. A gauge that
shows levels uses separate flat blocks.

Two things are exempt:

- **A picture of a real thing,** such as a person's face in a personnel file or an image of a planet.
- **An animation that shows information,** such as the rings that spread from the target of a scan.

Only the picture or the animation is exempt. Its frame, and anything else drawn over or around it, is
still flat. So is a map, chart or schematic that does not move.

- **Why:** the original panels were evenly lit film.
- **From:** Duotronic, ESP32, Web.
- **Standing:** Adopted. The exemptions are the maintainer's. Whether a gauge may blend its
  colors was a [settled conflict](color.md#settled-conflicts). ESP32's guide asks for flat color, but
  its own engine shades each elbow slightly from corner to corner.
- **Shown in:** [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), for an animation. The rings of its scan
  fade from their outer edge to black, and the rest of the screen is flat.
  So are the spheres on the map in [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

### L5. Free ends are round, joined ends are square

The free end of a bar should have a round cap. An end that meets another part, or runs off the
edge of the screen, should be square.

- **Why:** a round end says the band stops here. A square one says it carries on.
- **From:** ESP32 and Duotronic for the cap. ESP32 for the joined end. LCARdS for the edge of
  the screen.
- **Standing:** Adopted, as a combination of the three.
- **Shown in:** [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  and [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md), in its readout rows.

### L6. Text is condensed capitals

Names, labels and titles must be in capitals, in a condensed typeface. Long running text may
use mixed case.

- **Why:** condensed capitals fit a readable height into a narrow block, and they carry much
  of the look.
- **From:** LCARdS, ESP32, Web and Duotronic for the face and the capitals. R for the exception.
- **Standing:** Adopted. Long text was a [settled conflict](#settled-conflicts). Units such as mW
  and kWh keep their written case, by [T9](typography.md).

### L7. Colors come from one named palette

Every color on a screen should come from its theme's palette. A theme changes which color
plays a role, never what the role means. A [picture of a real thing](#l4-color-is-flat) keeps its own
colors. The range of colors on a slider or gauge may come from outside the palette
([C6](color.md#c6-levels-read-as-low-medium-and-high-at-a-glance)).

- **Why:** a few related colors, repeated, hold a dense screen together.
- **From:** LCARdS, Duotronic, HA-LCARS, Web.
- **Standing:** Adopted. The exemptions are the maintainer's.

### L8. Many small parts surround one large one

A screen should be built from many small parts of fixed size around one main display that takes
the remaining space. The main display may be a group of sliders, charts or pictures
([Y1](layouts/README.md#regions)).

- **Why:** LCARdS finds that this matters more than color, and that parts too big and too few
  are what most often make a screen look fan-made.
- **From:** LCARdS. Duotronic also asks for dense, labeled readouts.
- **Standing:** Adopted. LCARdS's counts are in [K3](looks.md) and its sizes in the measures
  chapters.

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| Decoration | Web removes anything without a function. LCARdS fills spare areas with structure and code numbers, with at most one decorative cascade. Duotronic allows filler blocks and filler numbers | Allowed, as long as it never looks like a control (P1) |
| Handheld screens | Web's handheld layout has no elbow. Duotronic's keeps the frame and narrows it | The elbow stays (L2) |
| Long text | ESP32 and Web put all text in capitals. R allows mixed case where it reads better | Mixed case is allowed for long text. Names, labels and titles stay in capitals (L6) |
| Symmetry | ESP32 says a screen is never symmetrical. LCARdS has screens with matching halves and facing sweeps | Matching halves are allowed (L2) |
