# Defiant scanner station, from "Starship Down"

![A scanner station: soft gray rings around a white target on a grid, a small data screen at its right, a blue bar titled MODULATION FACTOR 09 below, and part of a console with named blocks](ds9-starship-down-1.jpg)

From *Star Trek: Deep Space Nine*, "Starship Down". © CBS Studios Inc.

| | |
|---|---|
| **Id** | `ds9-starship-down-1`. It is a frame of the clip `ds9-starship-down-c1` |
| **Grade** | A ([Grades](../README.md#grades)) |
| **Series or film** | *Deep Space Nine* |
| **Episode** | "Starship Down", season 4, episode 6 |
| **Time** | Not known |
| **Example of** | Map, text bar, sidebar, title in a bar, names on blocks, numbers that change |
| **Captured from** | Screen recording at half speed |
| **Size** | 1440 × 1080 pixels |

## What it shows

The scanner station of the *Defiant*, seen at an angle. The room is reflected in the glass over the top of
the screen, so the blue and yellow shapes there are not part of the design.

- **Scan:** a grid of thin gray lines with a small label at each crossing. A white target is in the middle,
  with a few small numbers at its right. Soft gray rings surround it.
- **Below the scan:** a blue [text bar](../../spec/components/text-bar.md). Its title, MODULATION FACTOR 09, is set in a
  break at the right, and is as tall as the bar.
- **At the right:** a small data screen, with a table of numbers, two elbows, a sidebar of coded blocks and
  two grids with a pale line in each.
- **Console below:** large blocks in tan, pale blue and mauve, with names such as SHIELD MODULATION and MODE
  SELECT at the lower right. Two small panels hold line drawings.

## What moves

The clip was recorded at half speed. It has 48 frames, about 12 a second, which stand for about 24 a second.
**All times here are in real time,** so half of what the clip shows. It covers about two seconds.

| What moves | How |
|---|---|
| Rings of the scan | A new ring leaves the target every 1.25 seconds, or 0.8 Hz. Each spreads at a constant speed, gets wider and brighter as it goes, and takes about 2 seconds to reach the edge. One or two show at a time |
| Number in the text bar | Counts down from 10 to 09 to 08, each in one step |
| Numbers beside the target | Some change in one step, four times in a row, about 0.2 seconds apart. Then they hold still |
| Table at the right | Whole rows appear and disappear in one step |
| Sidebar at the right | Two blocks change color once, in one step |
| Lines in the two grids | Are drawn from left to right |
| Orange part of a small panel | Goes dark once, in about 0.1 seconds. The clip is too short to say whether it blinks |
| Light above the station | Turns from gray to red in about 0.2 seconds. It is part of the room. The colors of the screens do not change with it. See [Red alert](#red-alert) |

### Red alert

The scene is during a red alert, as the maintainer reports. This screen and the console below it keep their
colors, while other screens on the *Defiant* turn all red. The rule asks for the change on every screen
([C9](../../spec/color.md#c9-an-alert-recolors-the-whole-theme), [A5](../../spec/alerts.md#a5-an-alert-shows-on-every-screen)).

## Measures

| Measured | Here | The rule |
|---|---|---|
| Height of the title in the text bar | About the full bar | The full bar ([T10](../../spec/typography.md#t10-text-in-a-bar-is-sized-by-its-job)) |
| Fill of the rings | Brightest at the outer edge, fading to black at the inner one | Flat, except in a picture or an animation that shows information ([L4](../../spec/principles.md#l4-color-is-flat)) |
| Area covered by the rings | About 8% of the upper screen, and a quarter of the scan | About 5% of a screen may move ([M1](../../spec/motion.md#m1-at-rest-only-small-parts-move)) |
| Changes of the numbers beside the target | About 5 a second, for less than a second | No more than 2 a second ([M6](../../spec/motion.md#m6-numbers-change-at-once)) |

Unlike the blending in [`ds9-emissary-1`](ds9-emissary-1.md), the fade in the rings looks like part of the
design. It has the same shape all the way round, in every frame, and the rest of the screen is even.
