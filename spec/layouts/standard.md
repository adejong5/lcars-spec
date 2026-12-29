# Standard

**Answers:** What is this system doing, and what can I do about it?

![The standard layout: a sidebar at the left, two bars across the top, the banner above them and the content below](img/standard.svg)

**Use it for**

- One system with both readings and controls. It is the usual choice.
- A set of screens that share one frame.

**Choose another for**

- One large drawing or chart. Use [side columns](side-columns.md) or a [data screen](data-screen.md).
- Text to read. Use a [bracket screen](bracket-screen.md) or a [list](list.md).

## Regions

| Region | Size | Holds | Needed |
|---|---|---|---|
| **Header** | The top fifth | A [split header](../patterns/split-header.md) with the [banner](../components/banner.md). [Facing sweeps](../patterns/facing-sweeps.md) may take its place | Yes |
| **Quick controls** | One row under the banner | The one to four controls of this system that are reached for first | May be dropped |
| **Sidebar** | About 10% of the width | [Blocks](../components/sidebar.md) that open the other screens, switches in a group of their own, and filler | Yes |
| **Content** | The rest, in two or three columns | Readouts under [text bars](../components/text-bar.md), and controls in [bezels](../components/bezel.md) | Yes |
| **Closing elbow** | One bar at the foot | The end of the sidebar, and a bar in segments | May be dropped |

## How it works

| | |
|---|---|
| **Navigation** | In the sidebar. The block of the current screen takes the accent |
| **With facing sweeps** | The arms may run down the middle of the screen as stacked blocks, with the controls on one side and the readouts on the other |
| **More room** | Columns that every screen shares may stand outside the sidebar, such as alerts or the controls used most |
| **Classic** | Thick header and sidebar, with a [pill grid](../patterns/pill-grid.md) for the controls |
| ***Picard*** | Thin bars, with a [code-block column](../patterns/code-block-column.md) as the sidebar |
| **Wide screen** | Add a column of content. Do not stretch the columns |
| **Square screen** | Two columns |
| **Tall screen** | Use a [PADD](padd.md) |
| **Everyday example** | The lighting and heating of a house |

**From:** Duotronic's Standard layout, with its extended form. LCARdS's sweep console. Web and ESP32 use the same frame with a single header bar.
