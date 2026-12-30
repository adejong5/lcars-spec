# Desktop display, from "Think Tank"

![A desktop display titled LONG RANGE SCAN 321: a table of small readings and four pills in the upper band, and below it a star map with a dashed course, a small ship and five pale spheres named as hazards](voy-think-tank-1.jpg)

From *Star Trek: Voyager*, "Think Tank". © CBS Studios Inc.

| | |
|---|---|
| **Id** | `voy-think-tank-1`. It is a frame of the clip `voy-think-tank-c1` |
| **Grade** | A ([Grades](../README.md#grades)) |
| **Series or film** | *Voyager* |
| **Episode** | "Think Tank", season 5, episode 19 or 20. Lists differ on the number |
| **Time** | Not known |
| **Example of** | Data screen, split header, segmented bar, sidebar, readings table, pill, map |
| **Captured from** | Screen recording at normal speed |
| **Size** | 1444 × 1080 pixels |

## What it shows

A small display in a dark green case, on a desk. It is tilted, and the room is dim. The whole screen is one
[data screen](../../spec/layouts/data-screen.md).

- **Upper band:** the title, LONG RANGE SCAN 321, at the top right. Below it are a
  [readings table](../../spec/patterns/readings-table.md) of about seven rows and four
  [pills](../../spec/components/pill.md), two by two. Each pill has a code at its lower right, and is round at
  both ends.
- **Split header:** a violet elbow over a rose one, each with a bar of short and long segments.
- **Sidebar:** blocks in mauve, violet, rose and orange, each with a small code at the right.
- **Main display:** a [map](../../spec/components/map.md) of stars on a thin grid. A dashed line named PROJECTED
  COURSE passes a small green ship, named USS VOYAGER, NCC-74656. Five pale spheres are each named as a hazard.

## What moves

The clip was recorded at normal speed, so its times are real. It has 36 frames, about 12 a second, and covers
three seconds. The first frame belongs to the shot before. A change faster than a tenth of a second would not
show.

| What moves | How |
|---|---|
| The five spheres | Grow to twice their width in about 0.3 seconds, and shrink back in about 0.9. They repeat every 1.25 seconds, or 0.8 Hz, all together. They do not get brighter |
| Readings table | Goes blank in one step, then fills again from the top, one row at a time, in about half a second |
| Pale band in the table | Marks about two rows at a time. It steps down from the top to the middle to the bottom, about every 0.65 seconds |
| Lower right pill | Changes from rose to violet once, in one step, as the pale band reaches the middle |
| Lowest block of the sidebar | Changes from orange to tan once, in one step, as the pale band reaches the bottom |
| Ship | Creeps along its course |

The ship and the frame do not flash, and the title and the bars stay still.

## Measures

The picture was straightened before measuring, so the sizes are approximate.

| Measured | Here | The rule |
|---|---|---|
| Outer curve of the upper elbow | About 0.6 of the block's width | A third to two thirds ([G2](../../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Inner curve | About half the outer one | About half ([G3](../../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| Width of the block against the height of its bar | About 7 times | 2 to 9 times ([G9](../../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Height of the title | About 7.5% of the screen | 6 to 7% ([T4](../../spec/typography.md#t4-a-screen-has-one-large-title)) |
| Width of a pill against its height | About 3 times | 2 to 4 times ([Pill](../../spec/components/pill.md)) |
| Area of the spheres at their largest | About 3.5% of the screen | About 5% may move ([M1](../../spec/motion.md#m1-at-rest-only-small-parts-move)) |
| Fill of the spheres | Brightest near the middle, fading at the edge | Flat, except in a picture or an animation that shows information ([L4](../../spec/principles.md#l4-color-is-flat)) |

The growing spheres are not a [pulse](../../spec/vocabulary.md), because their brightness stays the same.

## Colors

The dim room darkens every color. By hue, and by how they relate to each other, they fit
[TNG 2369](../../themes/tng-2369.md) and not [Voyager](../../themes/voyager.md), which has no violet and no mauve.

| Part | Measured | Nearest in TNG 2369 |
|---|---|---|
| Upper elbow and a pill | About `#686892` | `blue-bell` |
| Top block, and the upper bar | About `#7E6A7E` | `lilac` |
| Long segment of the lower bar | About `#8A6587` | `lilac`. It is pinker than the upper bar |
| Lower elbow and a pill | About `#734B4E` | `chestnut-rose` |
| Upper right pill | About `#906655` | `orange-peel` |
| Title, a pill and the lowest blocks | About `#90672E` | Between `atomic-tangerine` and `golden-tanoi` |
