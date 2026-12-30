# Pill and button

Does one thing when pressed.

![A pill in five states: idle, pressed, on, off and unavailable](img/pill.svg)

| | |
|---|---|
| **Parts** | A shape with both ends round, and a name. A button may instead have one round end, or be a square block. In a [grid](../patterns/pill-grid.md), every pill is round at both ends |
| **Size** | Two to four times as wide as it is tall. Pills in a group are the same size |
| **Color** | A second frame color when it has no state to show. Otherwise the color of its state ([C5](../color.md#c5-parts-that-show-a-state-take-its-color)) |
| **Text** | The name at the lower right, clear of the curve, about a quarter of the pill's height ([T3](../typography.md#t3-text-is-sized-to-its-block-or-button)). A long name is shortened ([T8](../typography.md#t8-long-labels-are-shortened-never-shrunk)) |
| **States** | All of those in [States](README.md#states) |
| **Motion** | Changes at once when pressed ([M9](../motion.md#m9-a-press-shows-at-once)) |
| **Classic** | Grids of pills, with neighbors in two or three colors. A large number may lead each group |
| ***Picard*** | Square blocks, with a few dark pills in the edge column |

**Avoid**

- A pill that does nothing when pressed, among pills that do.
- Text that runs into the round end.
- A word for the state, such as ON ([B2](README.md#showing-the-state)).

**Shown in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md).

**Differs in:** [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and
[`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), where a large number splits each pill in two. With the
number, a pill is almost five times as wide as it is tall. The names are low on the left.

**From:** Duotronic, LCARdS, ESP32, Web and R.
