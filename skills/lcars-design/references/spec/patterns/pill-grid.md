# Pill grid

Sets out many controls of one system so that each can be found again.

![Two groups of six pills. A large number leads each group, and each group has its own colors](img/pill-grid.svg)

| | |
|---|---|
| **Made of** | [Pills](../components/pill.md), and a large number for each group |
| **Where it goes** | In the content area, or in the deck below a main display |
| **Arrangement** | Rows and columns, in groups. The number is at the left of its group |
| **Size** | Every pill in the grid is the same size ([B5](../components/README.md#size-to-press)), with the narrow gap between them ([S1](../spacing.md#s1-two-gap-sizes-narrow-and-wide)). The number uses the large text size |
| **Color** | Each group has one or two frame colors, and neighboring groups differ. A pill that shows a state takes the color of its state ([C5](../color.md#c5-parts-that-show-a-state-take-its-color)) |
| **Text** | A name on every pill that can be pressed ([B4](../components/README.md#control-or-readout)) |
| **Pill ends** | Round at both ends, also where two pills are side by side. This was a [settled conflict](README.md#settled-conflicts) |
| **Number** | A code for the group, or a live reading from its system |
| **Looks** | Classic. A *Picard* screen uses rows of square blocks |

**Avoid**

- Pills of different widths in one column.
- A different color for every pill. The groups can no longer be seen.
- A grid that mixes pills that act and pills that only show something.

**Shown in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), for the rows, the columns and the large numbers.

**Differs in:** the same image. The pills next to a vertical gap are flat on that side, and the colors
are mixed without groups. In [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md), the pills that start a column are flat on the left. In
[`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md),
every pill has a number of its own, set in a break in the pill, and the colors are mixed without groups.

**From:** LCARdS for the numbers and the groups. Duotronic for grids of one to three columns.
