# Sidebar and block

Runs down one edge as a stack of blocks. It holds navigation and may hold switches, and finishes the frame.

![A sidebar between two elbows. Named blocks are controls, and coded blocks are filler. The last block takes the space left over](img/sidebar.svg)

| | |
|---|---|
| **Parts** | Blocks of one width and different heights, with a gap between each, usually between an upper and a lower elbow |
| **Size** | As wide as the elbow's bar width. Blocks have fixed heights, and the last takes the space left over ([S3](../spacing.md#s3-one-part-takes-what-is-left)) |
| **Color** | Second frame colors. The block for the current screen takes the accent |
| **Text** | A name or a code at the lower right, about half the height of a short block ([T3](../typography.md#t3-text-is-sized-to-its-block-or-button), [T7](../typography.md#t7-text-sits-on-the-right)) |
| **Named block** | A control. It opens a screen or switches something, and the two kinds sit in separate groups ([Y4](../layouts/README.md#the-sidebar)). A switch shows its state |
| **Coded block** | Filler. It does nothing, and has only a code or no text |
| **Classic** | 8 to 12% of the screen's width |
| ***Picard*** | One or two columns of small blocks, each 4 to 9% of the width, on either side or both. Most are in dark tones |

**Avoid**

- A filler block with a name. It looks as if it can be pressed.
- Blocks that all have the same height.
- Blocks that stretch into slabs on a large screen. Add blocks instead.

**Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
[`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
[`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
[`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md),
[`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md).
Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

**From:** Duotronic for named and inert blocks. ESP32, Web and R for the column. LCARdS for the sizes and the *Picard* columns.
