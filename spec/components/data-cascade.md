# Data cascade

Fills a small area with changing numbers. They may be readings or decoration.

![A data cascade: ten columns of short numbers, colored by row](img/data-cascade.svg)

| | |
|---|---|
| **Parts** | Columns of short numbers, with no names |
| **Size** | Small text in tight groups. The rows and columns have a fixed size |
| **Color** | By row, in two or three colors. One row may be lighter |
| **Text** | Right-aligned in each column ([T6](../typography.md#t6-numbers-line-up-on-the-right)) |
| **Motion** | Parts change at different times. Its speed limits its size ([M7](../motion.md#m7-decorative-data-moves-slowly-or-in-small-pieces)) |
| **How many** | At most one decorative cascade on a screen, in a place that readings could take later. Short groups of numbers inside a column of blocks do not count |
| **Looks** | The same in both |

**Avoid**

- A decorative cascade that fills more than a corner.
- A real reading that matters, hidden among decoration. Put it in a [number table](number-table.md).

**From:** LCARdS for the limit and the sizes. Duotronic for real readings in a cascade. ESP32 for changing digits.
