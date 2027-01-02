# A worked example

One screen, from a question to a finished drawing, using only the rules of this specification. Each
step names the rules it uses.

![A finished screen named SKY TONIGHT. A round chart of the stars overhead is the largest part, with a
reticle on the space station. Readings are at the right. The cloud reading is four hours old, and the
visibility has no reading](img/example.svg)

## 1. The question

*What can I see in the sky tonight, and when do I go out?*

One screen does one job ([P5](principles.md#p5-one-screen-does-one-job)), so the week's weather and the
cameras stay on other screens. The house has four screens: night, lights, heating and sky. They are
sorted by system ([I1](information.md#i1-a-set-of-screens-is-sorted-by-place-or-by-system)).

## 2. The console

A 10-inch tablet on the wall by the back door, 1280 by 800 pixels. It is about 217 mm wide, which makes
5.9 pixels to the millimeter. It is read and pressed from about 0.7 m.

| Limit | Worked out | Result |
|---|---|---|
| Smallest text ([T5](typography.md#t5-text-is-never-smaller-than-its-reader-can-see)) | 700 mm ÷ 229 = 3.1 mm | Capitals 18 pixels tall |
| Preferred text | 700 mm ÷ 172 = 4.1 mm | Capitals 24 pixels tall |
| Smallest touch area ([B5](components/README.md#size-to-press)) | 8 mm | 47 pixels |

## 3. The layout and the look

The answer is a chart with exact numbers to go with it, so the layout is a
[data screen](layouts/data-screen.md). The chart of the sky is the main display, and it is clearly the
largest part ([Y1](layouts/README.md#regions)). It is 500 pixels across, the full height of the content
area, and nothing else on the screen is half as tall. The eye starts there.

The chart is round, so its height sets its size. The width that is left goes to the side readings, which
take 22% of the screen, a little more than the layout suggests. The look is classic, and the theme is
[TNG 2369](../themes/tng-2369.md).

| Role | Color | Used for |
|---|---|---|
| Frame | `golden-tanoi` | The outer elbows and the caps |
| Second frame colors | `orange-peel`, `lilac`, `hopbush` | Blocks, segments and bars |
| Accent | `atomic-tangerine` | The current screen, a control that is on, and the space station with its path |
| Data | `melrose`, and a darker shade of it | Readings, and the lines of the chart |
| Text | `atomic-tangerine` | Names on black |
| Points on the chart | `ice`, from the [shared values](../tokens/README.md), and white | Stars, with the brightest in white |

## 4. The frame

| Part | Size | Rule |
|---|---|---|
| Bar width | 128 pixels, a tenth of the width | [Data screen](layouts/data-screen.md) |
| Bar height | 24 pixels, 3% of the height | [G8](geometry.md#g8-the-look-decides-how-thick-the-frame-is) |
| Bar width to bar height | 5.3 to 1 | [G9](geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high) |
| Outer and inner curve | 64 and 32 pixels | [G2](geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width), [G3](geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve) |
| Gaps | 8 pixels between pieces, and 16 between bars, columns and frames | [S1](spacing.md#s1-two-gap-sizes-narrow-and-wide) |
| Content starts at | 40 pixels right of the sidebar, past the curve | [S2](spacing.md#s2-content-clears-the-inner-curve) |

The upper band takes a quarter of the height, as the layout asks.

## 5. The text

Four sizes, with nothing between large and small
([T11](typography.md#t11-a-screen-uses-four-text-sizes-at-most)):

| Size | Capitals | Used for |
|---|---|---|
| Title | 52 pixels, 6.5% of the height | SKY TONIGHT |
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
| The sky | No | [Map](components/map.md), with rings at a third and two thirds of the way up | The main display |
| The space station | No | The map's reticle where its next pass is highest, its path, and a line to its readings | On the map |
| Cloud, wind and temperature | No | [Number table](components/number-table.md) | Beside the title |
| Air, station and moon | No | [Readout rows](components/readout-row.md), with the unit in the last cap and room for three digits, and each group under a [text bar](components/text-bar.md) | At the right |
| Red light, names on the chart | Yes | [Toggles](components/toggle.md) | Under the title, as quick controls |
| The other screens | Yes | Named blocks | In the [sidebar](components/sidebar.md) |

The controls are all in the sidebar or under the banner. Nothing on the chart or beside it can be pressed
([B4](components/README.md#control-or-readout)).

Red light turns on the red lamps outside, which let eyes stay used to the dark. It is off, so it takes a dim
color. The names on the chart are on, so that toggle takes the accent
([B2](components/README.md#showing-the-state)).

## 7. When something is wrong

- **The cloud reading is old.** It is dimmed and shows its age
  ([A8](alerts.md#a8-an-old-value-is-marked)).
- **The visibility has no reading.** It shows dashes ([A6](alerts.md#a6-a-missing-value-shows-dashes)).
- **The station does not pass tonight.** The reticle and the path leave the chart, and its readings show
  dashes.
- **Cloud covers the sky.** That spoils the evening but concerns nobody's safety, so the screen does not go
  to an alert ([A1](alerts.md#a1-the-size-of-the-sign-matches-the-size-of-the-trouble)).
- **Smoke.** Red alert, on every screen in the house.

## 8. The check

The screen has 46 blocks, pills and bars, a little under the 50 to 90 of
[K3](looks.md#k3-a-screen-is-dense-in-either-look), and the chart adds 61 stars. Its largest empty area,
between the sidebar and the chart, is about 7% of the screen.

A drawing can only show that it passes the *Look* level of [Conformance](conformance.md). A working
version would also have to pass the *Console* checks, such as showing a press at once and
storing its names in normal case.

The stars are where they stand on a January evening at 42 degrees north, with east on the left, as it is
when you look up. The readings and the station's path are made up.
