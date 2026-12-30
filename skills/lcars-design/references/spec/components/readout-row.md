# Readout row

Shows one named value on a line. Rows stack into a panel of instruments.

![Three readout rows. Names, values and units each line up in their own column](img/readout-row.svg)

| | |
|---|---|
| **Parts** | A cap, a block with the name, the value on black, a small level block, and a cap with the unit. The simplest form is only a name at the left and a value at the right |
| **Size** | The value is about as tall as the row. All rows in a stack share the same columns ([S4](../spacing.md#s4-things-read-together-line-up)) |
| **Color** | The frame parts in one color. The value and its level block take the color of the level ([C6](../color.md#c6-levels-read-as-low-medium-and-high-at-a-glance)), or the data color |
| **Text** | The value right-aligned ([T6](../typography.md#t6-numbers-line-up-on-the-right)), the name shortened if there is no room ([T8](../typography.md#t8-long-labels-are-shortened-never-shrunk)), and the unit as written ([T9](../typography.md#t9-units-keep-their-written-case)) |
| **Missing value** | Shows dashes in place of the number |
| **Motion** | The value changes at once ([M6](../motion.md#m6-numbers-change-at-once)) |
| **Classic** | Thick, with large values |
| ***Picard*** | A thin row, with a name block and a [gauge](gauge.md) or value beside it |

**Avoid**

- Values that start at a different place on each row.
- A level shown only by color. The number carries it too ([C7](../color.md#c7-on-a-readout-color-is-never-the-only-sign)).

**Shown in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), with a cap, a name, a number and a small block on each
row. [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), for the
large numbers that line up on the right.

**Differs in:** [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), where the number
comes before the block with the text, and there is no level block and no unit.

**From:** Duotronic for the full row and the dashes. ESP32 for the simplest form. LCARdS for the *Picard* form.
