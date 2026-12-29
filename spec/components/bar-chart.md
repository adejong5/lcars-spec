# Bar chart

Compares a few values of the same kind.

![A bar chart with three bars. Names on the left, values on the right](img/bar-chart.svg)

| | |
|---|---|
| **Parts** | A row for each value: a name, a track with a filled part, and the number |
| **Size** | The rows are equal. All tracks start and end at the same place |
| **Color** | One color for each bar, or one for all. The empty track is nearly black |
| **Text** | Names at the left, numbers right-aligned at the right ([T6](../typography.md#t6-numbers-line-up-on-the-right)) |
| **Scale** | One scale for all the bars. If a bar needs its own, its number carries a unit |
| **Motion** | The fill may glide for up to a second |
| **Classic** | Thick bars with round ends |
| ***Picard*** | Thin bars with ticks |

**Avoid**

- More than about eight bars. Use a [number table](number-table.md).

**From:** Duotronic and ESP32. The limit of eight is this specification's own.
