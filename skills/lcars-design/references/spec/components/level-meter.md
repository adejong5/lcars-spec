# Level meter

Shows how full or how high one value is, in steps.

![Three level meters. The lit segments run from blue through gold to red with height](img/level-meter.svg)

| | |
|---|---|
| **Parts** | A column of 10 to 20 short pills, lit from the bottom up, with a name below |
| **Size** | Narrow and tall. Meters side by side have the same size and the same scale |
| **Color** | Each lit segment takes the color of its own height on the scale, from low to high ([C6](../color.md#c6-levels-read-as-low-medium-and-high-at-a-glance)). Unlit ones are nearly black |
| **Text** | A name, and the value as a number ([X7](../accessibility.md#x7-on-a-readout-color-is-never-the-only-sign)) |
| **Motion** | Segments light or go out one by one, within a second |
| **Classic** | Short pills |
| ***Picard*** | Use the upright [gauge](gauge.md) |

**Avoid**

- A blended fill.
- Meters with different scales side by side, with nothing to say so.

**Shown in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), lying on its side and made of cells.

**From:** Duotronic. The number of segments is this specification's own.
