# Split header

Parts the title from the content with two bars, one above the other.

![An upper block that turns into a bar, a thin gap, and a lower block that turns out of the next bar. The title is beside the upper block](img/split-header.svg)

| | |
|---|---|
| **Made of** | A lower-left [elbow](../components/elbow.md) above an upper-left one, [segmented bars](../components/segmented-bar.md) and a [banner](../components/banner.md) |
| **Where it goes** | Across the top, over the full width. The lower block carries on down as the [sidebar](../components/sidebar.md) |
| **Arrangement** | The upper block turns out into the first bar. A gap follows, and then the second bar, which turns down into the lower block. The content starts below it |
| **Size** | The two elbows match ([G5](../geometry.md#g5-matching-elbows-match-exactly)). The space above the bars holds the title, and may hold a row of quick controls or a [readings table](readings-table.md) |
| **Color** | The two elbows may take different frame colors. The segments differ in length and color, and their gaps need not line up |
| **Text** | The title is at the right, above the bars ([T4](../typography.md#t4-a-screen-has-one-large-title)). A code may sit on each block |
| **Looks** | Classic |

**Avoid**

- More than a wide gap between the two bars ([S1](../spacing.md#s1-two-gap-sizes-narrow-and-wide)). They then read as two frames.
- Content between the bars and the title that belongs to the main display.

**Shown in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
[`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md),
[`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md).
Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

**From:** LCARdS and Duotronic, whose main layout has this header.
