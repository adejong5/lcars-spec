# A worked example

One screen, from a question to a finished drawing, using only the rules of this specification. Each
step names the rules it uses.

![A finished screen named NIGHT CHECK. A drawing of a house, seen from the side, fills most of it. The
garage door is open, the reading from the nursery is four hours old, and the cellar has no reading.
Switches for the lights are in a frame on the right](img/example.svg)

## 1. The question

*Is the house ready for the night, and if not, what do I do about it?*

One screen does one job ([P5](principles.md#p5-one-screen-does-one-job)), so the weather forecast, the
cameras and the music stay on other screens. The house has four screens: night, lights, heating and
doors. They are sorted by system ([I1](information.md#i1-a-set-of-screens-is-sorted-by-place-or-by-system)).

## 2. The console

A 10-inch tablet on the wall by the stairs, 1280 by 800 pixels. It is about 217 mm wide, which makes
5.9 pixels to the millimeter. It is read and pressed from about 0.7 m.

| Limit | Worked out | Result |
|---|---|---|
| Smallest text ([T5](typography.md#t5-text-is-never-smaller-than-its-reader-can-see)) | 700 mm ÷ 229 = 3.1 mm | Capitals 18 pixels tall |
| Preferred text | 700 mm ÷ 172 = 4.1 mm | Capitals 24 pixels tall |
| Smallest touch area ([B5](components/README.md#size-to-press)) | 8 mm | 47 pixels |

## 3. The layout and the look

The house is one thing, and the question is about all of it, so the layout is a
[display with side columns](layouts/side-columns.md). A drawing of the house is the main display, and it
is clearly the largest part ([Y1](layouts/README.md#regions)). It is 848 pixels wide, 66% of the screen,
and covers about three times the area of the next largest part, the frame around the lights. The eye
starts there, and the answer is there too: every door, window and room is on the drawing.

The sidebar is the left column and the lights are the right one. A
[split header](patterns/split-header.md) goes across the top. The look is classic, and the theme is
[TNG 2369](../themes/tng-2369.md).

| Role | Color | Used for |
|---|---|---|
| Frame | `golden-tanoi` | The outer elbows and the caps |
| Second frame colors | `orange-peel`, `lilac`, `hopbush` | Blocks, segments, bars and bezels |
| Accent | `atomic-tangerine` | The current screen, and lights that are on |
| Data | `melrose`, and a darker shade of it | Readings, and the lines of the house |
| Text | `atomic-tangerine` | Names on black |
| Levels | `ice` and `mars`, from the [shared values](../tokens/README.md) | A door that is locked, and the garage that is open |

## 4. The frame

| Part | Size | Rule |
|---|---|---|
| Bar width | 128 pixels, a tenth of the width | [Side columns](layouts/side-columns.md) |
| Bar height | 24 pixels, 3% of the height | [G8](geometry.md#g8-the-look-decides-how-thick-the-frame-is) |
| Bar width to bar height | 5.3 to 1 | [G9](geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high) |
| Outer and inner curve | 64 and 32 pixels | [G2](geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width), [G3](geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve) |
| Gaps | 8 pixels between pieces, and 16 between bars, columns and frames | [S1](spacing.md#s1-two-gap-sizes-narrow-and-wide) |
| Content starts at | 40 pixels right of the sidebar, past the curve | [S2](spacing.md#s2-content-clears-the-inner-curve) |

The header takes a quarter of the height, because the quick controls need the room.

## 5. The text

Four sizes, with nothing between large and small
([T11](typography.md#t11-a-screen-uses-four-text-sizes-at-most)):

| Size | Capitals | Used for |
|---|---|---|
| Title | 52 pixels, 6.5% of the height | NIGHT CHECK |
| Large | 36 pixels | Section names and readings |
| Small | 18 to 20 pixels | Names, states and units |
| Tiny | 14 pixels | Codes on filler blocks, which carry no information |

Text on a pill is a quarter of the pill's height
([T3](typography.md#t3-text-is-sized-to-its-block-or-button)). It cannot go below 18 pixels, so the
pills are 72 pixels tall. The reading distance has set the size of the buttons.

## 6. The parts

Each thing is a readout or a control
([I5](information.md#i5-what-can-be-changed-is-a-control-and-what-cannot-is-a-readout)):

| Thing | Can it be changed here? | Part | Place |
|---|---|---|---|
| Weather outside | No | [Number table](components/number-table.md) | Beside the title |
| Doors and windows | No | [Status lights](components/status-light.md) | Joined by lines to a [schematic](components/schematic.md) of the house, under a [text bar](components/text-bar.md) |
| Temperatures | No | Values in the schematic | In the room each one belongs to |
| Humidity, CO2 and power | No | [Readout rows](components/readout-row.md) | In a strip under the house |
| Lights | Yes | [Toggles](components/toggle.md) | In a [bezel](components/bezel.md) |
| Good night, all lights off | Yes | [Buttons](components/pill.md) | Under the title, as quick controls |
| The other screens | Yes | Named blocks | In the [sidebar](components/sidebar.md) |

The controls are all in the bezel, in the sidebar or under the banner. Nothing on the drawing of the
house can be pressed, and it is not in a bezel ([B4](components/README.md#control-or-readout)).

The heating can be changed, but not here. A slider for it would be a second job, and would take room from
the house. It is one press away, in the sidebar.

## 7. When something is wrong

- **The garage is open.** Its light, its line and its part of the drawing turn to the alert color, and the
  word says OPEN. It concerns one
  door, so the screen does not go to an alert
  ([A1](alerts.md#a1-the-size-of-the-sign-matches-the-size-of-the-trouble)).
- **The nursery's reading is old.** It is dimmed and shows its age
  ([A8](alerts.md#a8-an-old-value-is-marked)).
- **The cellar has no reading.** It shows dashes ([A6](alerts.md#a6-a-missing-value-shows-dashes)).
- **Smoke.** Red alert, on every screen in the house.
- **Good night** locks the doors and turns off the lights. All of it can be undone, so it does not ask
  first. A button that opened the garage would
  ([N2](interaction.md#n2-a-dangerous-action-asks-first)).

## 8. The check

The screen has 51 blocks, pills, bars and lights, within the 50 to 90 of
[K3](looks.md#k3-a-screen-is-dense-in-either-look). Its largest empty area, in the header, is about 5%
of the screen.

A drawing can only show that it passes the *Look* level of [Conformance](conformance.md). A working
version would also have to pass the *Console* checks, such as showing a press at once and
storing its names in normal case.

The names, states and numbers are made up.
