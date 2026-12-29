# Library

Stills and clips that demonstrate the rules of this specification: what each one is, where it
comes from and what it shows. Colors, components, layouts and motion can cite entries here by id.

The rules themselves come from existing MIT-licensed LCARS applications, not from these images.
A rule stands without an image, and an image does not have to be measured to be useful. If one
plainly contradicts a rule, note that beside the rule. The rule stays until it is decided otherwise.

The images belong to the owners of the shows, so this repository describes and cites them and
does not hold them. The files are kept privately, in the project's own files, under
`library/stills/` and `library/clips/`. Each is named by its id.

## Stills

| Id | Grade | Series or film | Episode | Time | What it shows | Example of | Captured from | Size |
|---|---|---|---|---|---|---|---|---|
| [`tng-descent-p1`](#tng-descent-p1) | B | *The Next Generation* | "Descent" and "Interface" | – | A sensor display: a planet in a ring, two tables and a banner | Elbow, sidebar, segmented bar, number table, map | Photograph in a [sale listing](https://www.worthpoint.com/worthopedia/screen-used-lcars-okudagram-star-trek-1938265332) | 1385 × 1080 |
| [`tng-descent-p2`](#tng-descent-p2) | B | *The Next Generation* | "Descent" and "Interface" | – | A grid of pills on both sides of a tall block, with large numbers | Pill, pill grid | The same listing | 1466 × 592 |
| [`tng-the-big-goodbye-1`](#tng-the-big-goodbye-1) | A | *The Next Generation* | "The Big Goodbye" | Not known | The holodeck control panel | Bezel, text bar, bar, sidebar, title in a bar | Screen grab, marked yourprops.com | 694 × 530 |
| [`tng-encounter-at-farpoint-1`](#tng-encounter-at-farpoint-1) | A | *The Next Generation* | "Encounter at Farpoint" | Not known | An analysis display among others on a wall | Data screen, split header, segmented bar, sidebar, levels, map | Screen grab | 1436 × 1080 |
| [`tng-engineering-a1`](#tng-engineering-a1) | Not set | *The Next Generation* | None | – | Artwork of three engineering displays: a warp drive display and two master systems displays | Schematic, master systems display, sweep, title in a bar | Reported as a CBS release. The release has not been found | 1400 × 1637 |

The sale listing could not be opened for this specification, so the episodes, and that the colors have
faded slightly, are as the maintainer reported them.

### `tng-the-big-goodbye-1`

A wall panel seen nearly square on behind a character's head. It is small in the frame, about 290
pixels wide, so its measures are rough and most of its small text cannot be read.

- **Frame:** a thick upper elbow and a lower one at the left, with a stack of named blocks between
  them. The upper bar breaks for the title, HOLODECK PROGRAMMING, in orange on black and as tall as
  the bar, and ends in a round cap. The lower bar is a segmented bar that also ends in a cap.
- **Bezel:** a thinner elbow sits inside each corner of the frame, with small blocks and large
  numbers between the two. Its bars end in caps too.
- **Inside:** two groups of small readings above pills in three columns. A tall block stands at the
  right, with more pills beyond it. Pills that start a column or follow the tall block are flat on
  the left and round on the right.
- **Color:** mostly cream, orange and tan, with a few violet blocks.
- **Beside the panel:** a small dark red pill on the wall with a large number and lines of tiny text.

| Measured | Here | The rule |
|---|---|---|
| Bar width to bar height | 3.2 for the upper elbow | 2 to 9 ([G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Outer curve to bar width | About 0.3, circular | 0.33 to 0.67, usually 0.5, circular ([G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Upper bar to lower bar | 18 pixels and 12 | The same ([G5](../spec/geometry.md#g5-matching-elbows-match-exactly)) |
| Gaps | 1 to 3 pixels between blocks, 8 to 9 between columns and between the frame and the bezel | Two sizes, the wide one 2 to 4 times the narrow ([S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide)) |
| Height of the title's capitals | The full bar, about 9% of the display | The full bar ([T10](../spec/typography.md#t10-text-in-a-bar-is-sized-by-its-job)), 6 to 7% ([T4](../spec/typography.md#t4-a-screen-has-one-large-title)) |

The picture is redder than [TNG 2357](../themes/tng-2357.md) by 5 to 20 degrees of hue in OKLCH.
Allowing for that, three of its colors are likely matches: `tanoi`, `neon-carrot` and `lilac`. The
pinker cream of the upper elbow, about `#FDAA90`, has no clear match.

### `tng-encounter-at-farpoint-1`

A wall of displays, seen from slightly to one side. The middle one is whole, and parts of five others
show around it. The picture is dark, and sharp enough to measure.

- **Header:** the banner, MAGNETIC FLUX DENSITY ANALYSIS 4077, in lilac at the top right. Under it are
  two level bars over one scale, from 225 to 725. Each is a row of outlined cells that fill from the
  left in flat colors: violet, then yellow in an orange outline, then empty cells in a rose outline.
- **Divider:** a violet elbow above a rose one, each running on as a segmented bar of four or five
  segments. One segment of the lower bar is thinner than the rest.
- **Sidebar:** the elbows' sides run on as blocks of different heights in rose, orange and salmon, each
  with a small code at its right.
- **Main display:** a map of flat blocks on a grid, dark blue at the edge, then violet, then yellow in
  the middle, with two crossing scales, nested frames and a caption at the lower right.
- **Around it:** at the left, square blocks with large numbers in two rows beside them, lined up on the
  right. At the right, three frames of small named blocks, their names at the right.

| Measured | Here | The rule |
|---|---|---|
| Bar width to bar height | 5.8 | 2 to 9 ([G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Outer curve to bar width | About 0.67 on the upper elbow, circular | 0.33 to 0.67, usually 0.5, circular ([G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Inner curve to outer curve | About 0.4 | About 0.5 ([G3](../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| Gaps | 2 to 3 pixels between blocks and segments, about 10 between the two bars | Two sizes, the wide one 2 to 4 times the narrow ([S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide)) |
| Height of the banner's capitals | About 7.5% of the display | 6 to 7% ([T4](../spec/typography.md#t4-a-screen-has-one-large-title)) |

Two colors of [TNG 2357](../themes/tng-2357.md) are likely matches by hue, though much darker here:
`lilac` and `neon-carrot`. These have no near match in that theme:

| Color | About |
|---|---|
| Violet of the upper elbow | `#704498` |
| Rose of the lower elbow | `#7D4451` |
| Salmon of the last sidebar block | `#9F625C` |
| Yellow of the levels and the map | `#D8C31A`. The nearest is `golden-tanoi`, which is more orange |

### `tng-engineering-a1`

Clean artwork, seen flat, with three displays one above the other. The maintainer reports it as a CBS
release. No page for the release was found, so it has no grade yet: it may be original artwork (B) or a
later redrawing (D). One block seems to read CTRL-ALT-DEL, and some parts are shaded, which the film
panels were not. No rule rests on this image alone.

- **Warp drive display:** two blue engines at the upper left feed an orange pipe that runs to a blue
  column. Straight lines lead from the parts to large numbers, each with a short bar at its side and a
  small table beside it. A pair of sweeps stands back to back in the middle. One bar breaks for the
  heading WARPCORE STATUS. At the right, a frame with a nested bezel holds rows of named blocks with
  large numbers between them, and the title D 40272 is as tall as its bar.
- **Master systems displays:** each has a side view of the *Enterprise*-D in yellow lines, over wide taupe
  sweeps that pass behind it. Where a sweep crosses the ship, the ship is filled in yellow. Number tables
  sit at the edges, under and over the bars.

| Measured | Here | The rule |
|---|---|---|
| Bar width to bar height | 3.3 to 3.8 | 2 to 9 ([G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Outer curve to bar width | About 0.5, circular. The frame around the title has a square corner | 0.33 to 0.67, usually 0.5, circular ([G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Inner curve to outer curve | About 0.3 | About 0.5 ([G3](../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| Gaps | 2 to 3 pixels between blocks, 5 to 9 between sweeps | Two sizes, the wide one 2 to 4 times the narrow ([S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide)) |
| Shading | On the engines, the column and some bars | None ([L4](../spec/principles.md#l4-color-is-flat)) |

The main colors, read straight from the file, are taupe `#8E8662`, gold `#BB970A`, yellow `#E6CB52`, sky
blue `#94DFFE`, mid blue `#7399BD` and orange `#D4912A`. They have not been matched to a theme.

### Colors in the prop photographs

Both photographs of the prop look yellower than [TNG 2369](../themes/tng-2369.md) by about the same amount, 10 to 15
degrees of hue in OKLCH. Allowing for that, three of its colors are likely matches: `golden-tanoi`,
`atomic-tangerine` and `melrose`. These have no near match in that theme:

| Color | Image | About |
|---|---|---|
| Cream of the frame | `tng-descent-p1` | `#E2CB9F`. The nearest is `tanoi` in [TNG 2357](../themes/tng-2357.md) |
| Pale blue of the upper segment | `tng-descent-p1` | `#BAC4FA` |
| Pale gray of many pills | `tng-descent-p2` | `#B4B3BE` |
| Violet of other pills | `tng-descent-p2` | `#9070B5` |

### `tng-descent-p1`

A production panel, lit from behind and seen square on.

- **Frame:** an upper and a lower elbow at the left, facing each other across a gap. Each one's side
  runs on as a sidebar of blocks of different heights, with a code at the right of most of them. Each
  one's bar runs on as a segmented bar: a long violet or pale blue segment, a short yellow one, then
  a cream one to the right edge. A black slot with a small white block in it cuts into both bars.
- **Top:** the banner, SENSOR 247-059, at the top right. Below it is a table of six rows, each with a
  name, an oval and several long numbers, in mixed colors.
- **Middle:** a yellow wireframe planet inside a broken pale blue ring, over a violet grid whose cells
  have tiny codes. A small ring marks one place, with CLASSIFICATION - BORG beside it.
- **Sides:** a table of numbers at the left and another at the right, each under an underlined heading.

| Measured | Here | The rule |
|---|---|---|
| Bar width to bar height | 7.3 | 2 to 9 ([G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Outer curve to bar width | About 0.34, circular | 0.33 to 0.67, usually 0.5, circular ([G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Inner curve to outer curve | About 0.7, circular | About 0.5 ([G3](../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| Gaps | 5 to 7 pixels between blocks and segments, 14 between the two bars | Two sizes, the wide one 2 to 4 times the narrow ([S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide)) |
| Height of the banner's capitals | About 5% of the display | 6 to 7% ([T4](../spec/typography.md#t4-a-screen-has-one-large-title)) |

### `tng-descent-p2`

Part of a production panel, lit from behind and close up. It may be cropped.

- **Middle:** a tall yellow block with four black windows, and an orange block below it.
- **Either side:** six rows of pills in yellow, orange, tan, violet and pale gray, with no color kept
  to a row or a column. Each has a short name in small black letters, low on the left.
- **Beside the tall block:** at the left, square blocks with their names at the right, each followed
  by a large number as tall as the row. The pills next to a vertical gap are flat on that side.

| Measured | Here | The rule |
|---|---|---|
| Pill width to height | 2.3 | 2 to 4 ([pill](../spec/components/pill.md)) |
| Gaps | About 17 pixels between rows and 22 between columns | Two sizes, the wide one 2 to 4 times the narrow ([S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide)) |

## Clips

None yet.

| Id | Grade | Series or film | Episode | Start | Length | Frame rate | What moves | Kind of motion | Captured from |
|---|---|---|---|---|---|---|---|---|---|

## Filling in an entry

- **Id:** series, episode title and a number, such as `voy-the-swarm-1`. A clip's number starts
  with c: `voy-the-swarm-c1`. A photograph of a surviving panel
  starts with p: `tng-descent-p1`. Artwork that is not a photograph starts with a:
  `tng-engineering-a1`. The file has the id as its name.
- **Grade:** A, B, C or D, from [Grades](#grades).
- **Time:** the position in the episode, as hours, minutes and seconds.
- **What it shows:** in the words of the [vocabulary](../spec/vocabulary.md), so that a reader
  without the file can follow it.
- **Example of:** the rule, color, component or layout it demonstrates.
- **Captured from:** the disc or stream, and how: a direct frame grab, a screen capture or a
  photograph of a TV.

## Grades

A grade says what kind of picture it is, so that fan work never passes for the show. It does not
rank rules.

| Grade | What it is | Good for showing |
|---|---|---|
| A | A frame or clip from an episode or film | What was seen: color as shown, layout, motion |
| B | A surviving production panel, or production art | Shapes, proportions, text. Color only if the lighting is known |
| C | Licensed print, such as the *Technical Manual* | Layout and naming |
| D | A fan recreation or fan palette | The idea of a rule, labeled as fan work. Never what a show did |

## Capturing stills

- **Choose** a moment when the display fills much of the frame, is square on and in focus, with
  little glare. Include the whole display where the shot allows it.
- **Save** the full frame as PNG at the source's own size. Do not crop, sharpen or correct color.
- **One good still is enough** for a rule. A second is welcome, not needed.

## Capturing clips

- **Keep the source's frame rate,** so that the motion looks as it did.
- **Run long enough** to see the motion repeat a few times.
- **Prefer a still camera.** A pan or a cut makes the motion hard to follow.

The timings in the specification come from the applications, so a clip need not be exact enough
to measure.

## How far to trust the color

A captured color will not equal the color the artist chose. The scene's lighting, the camera,
the disc and the TV or player each change it. So:

- A match is a **likely** match, judged by hue and by how the colors in one frame relate to each
  other, not by equal hex values.
- A match never changes a listed value.
- A photograph of a TV adds the TV's own settings and the room's light. It is good evidence for
  layout, and weak evidence for color.

Poor color does not spoil a clip as an example of motion.

## Wanted first

One of each is enough to begin.

| Wanted | Shows |
|---|---|
| A TNG wall panel or console as seen in an episode, whole display in frame | Colors as shown, and one layout |
| A clip of a part that blinks slowly | Blink |
| A clip of a part that flashes fast | Strobe |
| A clip of a part that brightens and fades | Pulse |
| A clip of columns of changing numbers | Data cascade |
| A red alert display, as a clip | Alert colors and motion |
| A master systems display | Schematic, leader lines, layout |

## Images to check

Other sources mention these. Nobody has opened them for this specification, so no color is
credited to them.

| What it shows | Mentioned by | Theme it may bear on |
|---|---|---|
| Chakotay at an LCARS interface, *Voyager*, "The Swarm" | [TheLCARS.com](https://www.thelcars.com/) | [Voyager](../themes/voyager.md) |
| The hologram of Lewis Zimmerman at an LCARS display, *Voyager*, "The Swarm" | [TheLCARS.com](https://www.thelcars.com/) | [Voyager](../themes/voyager.md) |
| "A standard LCARS display circa 2379" | [Memory Alpha](https://memory-alpha.fandom.com/wiki/Library_Computer_Access_and_Retrieval_System) | [TNG 2379](../themes/tng-2379.md), [Nemesis Blue](../themes/nemesis-blue.md) |
| "LCARS interface, 2399" | [Memory Alpha](https://memory-alpha.fandom.com/wiki/Library_Computer_Access_and_Retrieval_System) | [Picard](../themes/picard.md) |
| "A holographic LCARS display circa 2399" | [Memory Alpha](https://memory-alpha.fandom.com/wiki/Library_Computer_Access_and_Retrieval_System) | [Picard](../themes/picard.md) |
| A monitor in the red alert colors, *Sovereign* class | [Memory Alpha](https://memory-alpha.fandom.com/wiki/Library_Computer_Access_and_Retrieval_System) | None yet |
| *Deep Space Nine* medical panel, runabout navigation panel and dot matrix display | [LCARS rulebook](https://github.com/TeMPOraL/lcars-app-guide/blob/main/LCARS-RULEBOOK.md) | None yet |
| *The Next Generation* transporter panel | [LCARS rulebook](https://github.com/TeMPOraL/lcars-app-guide/blob/main/LCARS-RULEBOOK.md) | [TNG 2357](../themes/tng-2357.md), [TNG 2369](../themes/tng-2369.md) |
