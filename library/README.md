# Library

Stills and clips that demonstrate the rules of this specification: what each one is, where it
comes from and what it shows. Colors, components, layouts and motion can cite entries here by id.

Most rules come from existing MIT-licensed LCARS applications. A rule can also come from an episode
or film, as [Conventions](../spec/conventions.md#where-rules-come-from) explains. A rule
stands without an image, and an image does not have to be measured to be useful. If one plainly
contradicts a rule, note that beside the rule. The rule stays until it is decided otherwise.

The images belong to their owners and are [not covered by the MIT license](../README.md#images-from-the-shows).
They are here as examples, each with a confirmed source. Clips are described and cited, and their
files are not in this repository. Each file is named by its id.

## Stills

Each image has a page, with the picture at the top and what it shows and measures below.

| Id | Grade | Series or film | Episode | Time | What it shows | Example of | Captured from | Size |
|---|---|---|---|---|---|---|---|---|
| [`tng-descent-p1`](stills/tng-descent-p1.md) | B | *The Next Generation* | "Descent" and "Interface" | – | A sensor display: a planet in a ring, two tables and a banner | Elbow, sidebar, segmented bar, number table, map | Photograph in a [sale listing](https://www.worthpoint.com/worthopedia/screen-used-lcars-okudagram-star-trek-1938265332) | 1385 × 1080 |
| [`tng-descent-p2`](stills/tng-descent-p2.md) | B | *The Next Generation* | "Descent" and "Interface" | – | A grid of pills and a column of readouts beside a tall block | Pill, pill grid, readout row | The same listing | 1466 × 592 |
| [`tng-the-big-goodbye-1`](stills/tng-the-big-goodbye-1.md) | A | *The Next Generation* | "The Big Goodbye" | Not known | The holodeck control panel | Bezel, text bar, bar, sidebar, title in a bar | Screen grab, marked yourprops.com | 694 × 530 |
| [`tng-encounter-at-farpoint-1`](stills/tng-encounter-at-farpoint-1.md) | A | *The Next Generation* | "Encounter at Farpoint" | Not known | An analysis display among others on a wall | Data screen, split header, segmented bar, sidebar, levels, map | Screen grab | 1436 × 1080 |
| [`ds9-emissary-1`](stills/ds9-emissary-1.md) | A | *Deep Space Nine* | "Emissary" | Not known | A runabout's navigation scan, beside a column of readouts | Data screen, split header, segmented bar, sidebar, number table, map, bracket, readout row | Screen capture | 1404 × 1080 |
| [`ds9-emissary-2`](stills/ds9-emissary-2.md) | A | *Deep Space Nine* | "Emissary" | Not known | A runabout's systems allocation, beside the same readouts | Bar chart, data screen, split header, segmented bar, sidebar, number table, readout row | Screen capture | 1404 × 1080 |
| [`ds9-starship-down-1`](stills/ds9-starship-down-1.md) | A | *Deep Space Nine* | "Starship Down" | Not known | The *Defiant*'s scanner station, with rings around a target | Map, text bar, sidebar, title in a bar, names on blocks | A frame of a clip below | 1440 × 1080 |
| [`voy-think-tank-1`](stills/voy-think-tank-1.md) | A | *Voyager* | "Think Tank" | Not known | A desktop display with a long range scan | Data screen, split header, segmented bar, sidebar, readings table, pill, map | A frame of a clip below | 1444 × 1080 |

## Clips

A clip is described on the page of a still taken from it.

| Id | Grade | Series or film | Episode | Start | Length | Frame rate | What moves | Kind of motion | Captured from |
|---|---|---|---|---|---|---|---|---|---|
| [`ds9-starship-down-c1`](stills/ds9-starship-down-1.md#what-moves) | A | *Deep Space Nine* | "Starship Down" | Not known | 2 seconds, recorded at half speed as 4 | About 24, recorded as 12 | Rings that spread from a target, and numbers | Scan, numbers changing | Screen recording |
| [`voy-think-tank-c1`](stills/voy-think-tank-1.md#what-moves) | A | *Voyager* | "Think Tank" | Not known | 3 seconds | Recorded as 12 | Spheres that grow and shrink, a table that fills by rows, and a pill that changes color | Change of size, readings changing, change of state | Screen recording |

## Filling in an entry

- **Page:** a still has a page named by its id in `stills/`, beside its file, with the picture at the top.
  A caption under it names the show, the episode and the owner of the copyright, as the
  [official site](https://www.startrek.com/) gives it. A photograph also credits where it came from.
- **Id:** series, episode title and a number, such as `voy-the-swarm-1`. A clip's number starts
  with c: `voy-the-swarm-c1`. A photograph of a surviving
  panel starts with p: `tng-descent-p1`. The file has the id as its name.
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
