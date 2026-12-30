# Elbow

Turns a horizontal bar into a vertical one. It makes the corner of a frame.

![The four orientations of an elbow](img/elbow.svg)

| | |
|---|---|
| **Parts** | A horizontal part, a vertical part, an outer curve and an inner curve |
| **Size** | Set by bar width and bar height, the first two to nine times the second ([G1](../geometry.md#g1-two-measures-set-the-frame), [G9](../geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high)). The outer curve is a third to two thirds of the bar width, usually half ([G2](../geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width)) and the inner curve half of that ([G3](../geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve)) |
| **Color** | Frame ([C1](../color.md#c1-a-theme-fills-these-roles)). An upper and a lower elbow may take different frame colors |
| **Text** | A name or a code may sit on the horizontal part, or low on the vertical part, at its right |
| **Motion** | Appears first when a screen builds itself up ([M8](../motion.md#m8-a-screen-builds-outward-from-its-elbows-once)) |
| **Classic** | Thick, with a wide vertical part |
| ***Picard*** | Thin. It may have a second, thinner line running inside it at an even distance, which follows [G4](../geometry.md#g4-a-thin-band-keeps-its-width-round-the-bend) |

**Avoid**

- Curves that differ within a pair. See [G5](../geometry.md#g5-matching-elbows-match-exactly).
- A vertical part narrower than the column it meets. It then looks detached.
- An elbow alone in a corner, joined to nothing.

**Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
[`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md).
Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

**From:** LCARdS, Duotronic, ESP32, Web, CSS and R. The inner line and the first and last points to avoid are from LCARdS.
