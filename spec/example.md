# A worked example

One screen, from a question to a finished drawing, using only the rules of this specification. Each
step names the rules it uses.

![A finished screen named NIGHT CHECK. The garage door is open, a reading from the nursery is four
hours old, and the cellar has no reading. Lights and heating are in frames on the
right](img/example.svg)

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

The question *what is this doing, and what can I do about it* belongs to the
[standard layout](layouts/standard.md). The look is classic, and the theme is
[TNG 2369](../themes/tng-2369.md).

| Role | Color | Used for |
|---|---|---|
| Frame | `golden-tanoi` | The outer elbows and the caps |
| Second frame colors | `orange-peel`, `lilac`, `hopbush` | Blocks, segments, bars and bezels |
| Accent | `atomic-tangerine` | The current screen, lights that are on, the heating |
| Data | `melrose` | Readings |
| Text | `atomic-tangerine` | Names on black |
| Levels | `ice` and `mars`, from the [shared values](../tokens/README.md) | A door that is locked, and one that is open |

## 4. The frame

| Part | Size | Rule |
|---|---|---|
| Bar width | 128 pixels, a tenth of the width | [Standard layout](layouts/standard.md) |
| Bar height | 24 pixels, 3% of the height | [G8](geometry.md#g8-the-look-decides-how-thick-the-frame-is) |
| Bar width to bar height | 5.3 to 1 | [G9](geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high) |
| Outer and inner curve | 64 and 32 pixels | [G2](geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width), [G3](geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve) |
| Gaps | 8 pixels between pieces, and 16 between bars, columns and frames | [S1](spacing.md#s1-two-gap-sizes-narrow-and-wide) |
| Content starts at | 40 pixels right of the sidebar, past the curve | [S2](spacing.md#s2-content-clears-the-inner-curve) |

The header takes a quarter of the height, a little more than the layout suggests, because the quick
controls need the room.

## 5. The text

Four sizes, with nothing between large and small
([T11](typography.md#t11-a-screen-uses-four-text-sizes-at-most)):

| Size | Capitals | Used for |
|---|---|---|
| Title | 52 pixels, 6.5% of the height | NIGHT CHECK |
| Large | 36 pixels | Section names and the main readings |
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
| Doors and windows | No | [Status lights](components/status-light.md) | Under a [text bar](components/text-bar.md) |
| Temperatures | No | [Readout rows](components/readout-row.md) | Under a text bar |
| Lights | Yes | [Toggles](components/toggle.md) | In a [bezel](components/bezel.md) |
| Heating | Yes | [Slider](components/slider.md) | In a bezel |
| Good night, all lights off | Yes | [Buttons](components/pill.md) | Under the title, as quick controls |
| The other screens | Yes | Named blocks | In the [sidebar](components/sidebar.md) |

The controls are all inside bezels, in the sidebar or under the banner. Nothing on the left can be
pressed, and nothing there is in a bezel ([B4](components/README.md#control-or-readout)).

## 7. When something is wrong

- **The garage is open.** Its light turns to the alert color, and the word says OPEN. It concerns one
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

The screen has 68 blocks, pills, bars and lights, within the 50 to 90 of
[K3](looks.md#k3-a-screen-is-dense-in-either-look). Its largest empty area, in the header, is about 4%
of the screen.

A drawing can only show that it passes the *Look* level of [Conformance](conformance.md). A working
version would also have to pass the *Console* checks, such as showing a press at once and naming every
part for a screen reader.

The names, states and numbers are made up.
