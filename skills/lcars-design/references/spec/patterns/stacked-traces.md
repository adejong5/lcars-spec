# Stacked traces

Shows several values over the same stretch of time, so that they can be compared by eye.

![Three traces, one above the other, on one time scale. Each has a name block on the left and its value on the right](img/stacked-traces.svg)

| | |
|---|---|
| **Made of** | Two to six [traces](../components/trace.md), a [block](../components/sidebar.md) with a name for each, and its value now |
| **Where it goes** | In the main display, or as a band across the content area |
| **Arrangement** | Each trace has a tray, which is a strip of dim grid of its own. The trays sit one above the other |
| **Size** | The trays have the same width and height, and their edges line up. Each name block is as tall as its tray ([S4](../spacing.md#s4-things-read-together-line-up)) |
| **Time** | All the trays show the same span, with one time scale below the last. A moment is at the same place in each |
| **Color** | One line to a tray, each in a data color. A value past its limit turns to the alert color |
| **Text** | The name on the block, and the value with its unit at the right ([T6](../typography.md#t6-numbers-line-up-on-the-right)) |
| **Looks** | Both. A *Picard* one has gray lines and one in the accent |

**Avoid**

- Trays with different time spans.
- Lines from two trays that cross into each other.
- Values with different units in one tray.

**From:** LCARdS for charts that share a time scale and line up. The trays, the name blocks and the number of traces are this specification's own.
