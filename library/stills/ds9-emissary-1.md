# Runabout navigation scan, from "Emissary"

![A runabout panel: a monitor titled FWD NAVIGATIONAL SCAN 302 with three nested brackets over a grid, a column of blue and gray readouts with large numbers, and part of a second monitor](ds9-emissary-1.jpg)

From *Star Trek: Deep Space Nine*, "Emissary". © CBS Studios Inc.

| | |
|---|---|
| **Id** | `ds9-emissary-1` |
| **Grade** | A ([Grades](../README.md#grades)) |
| **Series or film** | *Deep Space Nine* |
| **Episode** | "Emissary", season 1, episode 1 |
| **Time** | Not known |
| **Example of** | Data screen, split header, segmented bar, sidebar, number table, map, bracket, readout row |
| **Captured from** | Screen capture, with the player's black bars at the sides cut off |
| **Size** | 1404 × 1080 pixels |

## What it shows

A panel in a runabout, inside a thin pale line. Two monitors stand on either side of a column of readouts.
The second monitor is cut off by the edge of the picture, and the console below reflects the panel.

- **Header of the monitor:** the title, FWD NAVIGATIONAL SCAN 302, at the top right above a table of small
  numbers. Below them, a violet elbow stands above a tan one, and each runs on as a segmented bar. One
  segment of the lower bar is thinner than the rest.
- **Sidebar:** blocks of different heights, each with a small code at its right.
- **Main display:** a grid with small marks scattered over it, and three pairs of brackets, one inside the
  other. They stand at the left and right, open at the top and the bottom. The area inside each pair is a
  semi-transparent part of the scan, so it shows as dark gray, a little lighter toward the middle.
- **Readouts:** ten [readout rows](../../spec/components/readout-row.md), in a group of three and a group of seven.
  Each has a round cap, a large number as tall as the row, on black, and a block with a round end. The
  numbers line up on the right. A small code sits low on the left of the block. The maintainer reads it as
  text that belongs to the number and lines up with it. Some rows have no cap or no block. Blue and gray
  are mixed without groups.

## Measures

The monitor is small in the frame and blurred, so its measures are rough.

| Measured | Here | The rule |
|---|---|---|
| Bar width to bar height | About 5.9 | 2 to 9 ([G9](../../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)) |
| Outer curve to bar width | About 0.6 | 0.33 to 0.67, usually 0.5, circular ([G2](../../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) |
| Inner curve to outer curve | About 0.4 | About 0.5 ([G3](../../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| Height of the title's capitals | About 7% of the display | 6 to 7% ([T4](../../spec/typography.md#t4-a-screen-has-one-large-title)) |
| Sidebar width | About 13% of the display | 8 to 12% ([Looks](../../spec/looks.md#the-two-profiles)) |
| Order of a readout's parts | Cap, number, block with a code | Cap, block with the name, number, level block, cap with the unit ([readout row](../../spec/components/readout-row.md)) |

## Colors

**The blending on the monitors is no evidence about flat color
([L4](../../spec/principles.md#l4-color-is-flat)).** It looks like a fault of the filmed screens. The same sidebar
drifts from tan through green to yellow on the left monitor, and is an even orange on the right one. The
readouts, which are not on a monitor, are flat.

No theme is named for *Deep Space Nine*. By hue, the nearest colors are in
[TNG 2375](../../themes/tng-2375.md). All of these are darker here:

| Color | About | Nearest |
|---|---|---|
| Blue of the readouts | `#4063B5` | `danub` |
| Gray of the readouts | `#707186` | None |
| Blue of the right monitor's elbow | `#3D4ED1` | `indigo` |
| Orange of the right monitor's sidebar | `#72492B` | `bourbon` |
