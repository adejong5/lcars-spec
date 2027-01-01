# Readout row

Shows one named value on a line. Rows stack into a panel of instruments.

![Five readout rows in two stacks. In the first stack, names, values and units each line up in their own column. In the second, the value comes first and the name follows](img/readout-row.svg)

| | |
|---|---|
| **Parts** | A cap at each end, the value on black, and a block with the name. The simplest form is only a name at the left and a value at the right |
| **Order** | Either of two. **Name first:** the name, the value, and then a unit if there is one, in the last cap. A small level block may follow the value. **Value first:** the value, then the name, with no unit |
| **Size** | The value is about as tall as the row. All rows in a stack share the same order and the same columns ([S4](../spacing.md#s4-things-read-together-line-up)) |
| **Color** | The frame parts in one color. The value and its level block take the color of the level ([C6](../color.md#c6-levels-read-as-low-medium-and-high-at-a-glance)), or the data color |
| **Text** | The name at the end of its block that is next to the value. The value right-aligned ([T6](../typography.md#t6-numbers-line-up-on-the-right)), the name shortened if there is no room ([T8](../typography.md#t8-long-labels-are-shortened-never-shrunk)), and the unit as written ([T9](../typography.md#t9-units-keep-their-written-case)) |
| **Missing value** | Shows dashes in place of the number |
| **Motion** | The value changes at once ([M6](../motion.md#m6-numbers-change-at-once)) |
| **Classic** | Thick, with large values |
| ***Picard*** | A thin row, with a name block and a [gauge](gauge.md) or value beside it |

**Avoid**

- Values that start at a different place on each row.
- A level shown only by color. The number carries it too ([X7](../accessibility.md#x7-on-a-readout-color-is-never-the-only-sign)).

**Shown in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), with the name first and a small block after the
value. [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), with
the value first.

**Differs in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), at its left. The value comes
first there too, in two lines, but the name is at the far end of its block.

**From:** Duotronic for the full row and the dashes. ESP32 for the simplest form. LCARdS for the *Picard* form. The
maintainer for the value first.
