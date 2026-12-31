# Gauge

Shows one value against its range, without steps.

![A pill gauge, a ring gauge and an upright Picard gauge](img/gauge.svg)

| | |
|---|---|
| **Pill gauge** | A pill that fills from left to right. If it shows levels, the fill is split into flat blocks |
| **Ring gauge** | A thick arc around a large value. It may be three quarters of a circle, open at the bottom, or a whole ring that starts at the top. It fills clockwise |
| ***Picard* gauge** | An upright bar with ticks, and a block with a number at each end |
| **Color** | The accent or a data color, or flat steps, in level colors or a range from low to high ([C6](../color.md#c6-levels-read-as-low-medium-and-high-at-a-glance)). The empty part is nearly black |
| **Text** | The value as a number, in or beside the gauge, with its unit |
| **Motion** | The fill may glide for up to a second ([M6](../motion.md#m6-numbers-change-at-once)) |
| **Banks** | Gauges of one kind may stand side by side in a row, each about 4 to 5% of the screen's width |

**Avoid**

- A needle on a round dial.
- A gauge with no number.

**From:** Duotronic for the pill. LCARdS and ESP32 for the ring. LCARdS for the *Picard* gauge and the bank. The point about a needle is this specification's own.
