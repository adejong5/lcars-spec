# Tokens

The values of this specification as files that a program can read, in the
[Design Tokens format](https://www.designtokens.org/tr/2025.10/format/), version 2025.10.

| File | Holds |
|---|---|
| `base.tokens.json` | The values that do not depend on the theme: proportions, limits and times, and level colors for a theme that sets none of its own |
| `<theme>.tokens.json` | One [theme](../themes/README.md): its colors by name, under `color`, and its [roles](../spec/color.md#c1-a-theme-fills-these-roles), under `role`, which point to them |

A design uses `base` and one theme. It should take its colors from `role` and not from `color`, so
that it still works when the theme changes.

- **Second frame colors** are numbered from most used to least, as `second-frame-1` and so on. Some
  themes have only one color for a role that others have two for, such as the frame.
- **On** is the accent. **Off** and **unavailable** are darker shades of the frame. No exact shade is
  set, so they have no token.
- **Classic** has two palettes, `thelcars-com` and `duotronic`. Its roles use the second.
- **Ranges** are two tokens that end in `-min` and `-max`. Any value between them follows the rule.
- **Sizes** are ratios, as the right size in pixels depends on the display. The format has no
  millimeters, so `touch-min-mm` is a plain number with its unit in its name.

## Changing a value

The tokens are the original, and the tables are made from them. Change the token, then run:

```sh
python3 tools/tables.py
```

It needs Python 3 and nothing else. It writes the color tables in `themes/`, the roles in
[Color](../spec/color.md#roles-in-each-theme) and the table below. With `--check` it writes nothing,
and fails if a table is out of date, a link is broken, or a rule with a *must* is missing from the
[checklist](../spec/conformance.md). The words of the rules hold some of the same values, so check
the rule too.

## Shared values

| Token | Value | What it is | Rule |
|---|---|---|---|
| `color.background` | `#000000` | The background of every screen | [L1](../spec/principles.md#l1-the-background-is-black) |
| `color.level.low` | `#99CCFF` | A low or normal value, unless the theme sets its own color | [C6](../spec/color.md#c6-levels-read-as-low-medium-and-high-at-a-glance) |
| `color.level.medium` | `#FFAA00` | A medium value, one that is getting high, unless the theme sets its own color | [C6](../spec/color.md#c6-levels-read-as-low-medium-and-high-at-a-glance) |
| `color.level.high` | `#FF2200` | A high value, one past its limit, unless the theme sets its own color | [C6](../spec/color.md#c6-levels-read-as-low-medium-and-high-at-a-glance) |
| `ratio.elbow.bar-width-min` | 2 | Least bar width, as a multiple of the bar height | [G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high) |
| `ratio.elbow.bar-width-max` | 9 | Greatest bar width, as a multiple of the bar height | [G9](../spec/geometry.md#g9-an-elbow-is-two-to-nine-times-as-wide-as-its-bar-is-high) |
| `ratio.elbow.outer-curve` | 0.5 | Usual outer curve, as a share of the bar width | [G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width) |
| `ratio.elbow.outer-curve-min` | 0.333 | Smallest outer curve, as a share of the bar width | [G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width) |
| `ratio.elbow.outer-curve-max` | 0.667 | Largest outer curve, as a share of the bar width | [G2](../spec/geometry.md#g2-the-outer-curve-is-a-third-to-two-thirds-of-the-bar-width) |
| `ratio.elbow.inner-curve` | 0.5 | Inner curve, as a share of the outer curve | [G3](../spec/geometry.md#g3-the-inner-curve-is-about-half-the-outer-curve) |
| `ratio.gap-wide-min` | 2 | Least wide gap, as a multiple of the narrow gap | [S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide) |
| `ratio.gap-wide-max` | 4 | Greatest wide gap, as a multiple of the narrow gap | [S1](../spec/spacing.md#s1-two-gap-sizes-narrow-and-wide) |
| `ratio.cap-radius` | 0.5 | Radius of a cap, as a share of the bar height | [G6](../spec/geometry.md#g6-a-cap-is-half-a-circle) |
| `ratio.text.block` | 0.5 | Cap height in a small block, as a share of its height | [T3](../spec/typography.md#t3-text-is-sized-to-its-block-or-button) |
| `ratio.text.button` | 0.25 | Cap height of each line on a button, as a share of its height | [T3](../spec/typography.md#t3-text-is-sized-to-its-block-or-button) |
| `ratio.text.bar-heading` | 1 | Cap height of a heading in a break in a bar, as a share of the bar height | [T10](../spec/typography.md#t10-text-in-a-bar-is-sized-by-its-job) |
| `ratio.text.bar-large` | 0.8 | Cap height of large text on a bar | [T10](../spec/typography.md#t10-text-in-a-bar-is-sized-by-its-job) |
| `ratio.text.bar-small` | 0.6 | Cap height of a small label on a bar | [T10](../spec/typography.md#t10-text-in-a-bar-is-sized-by-its-job) |
| `ratio.text.title-classic-min` | 0.06 | Least cap height of a classic title, as a share of the screen's height | [T4](../spec/typography.md#t4-a-screen-has-one-large-title) |
| `ratio.text.title-classic-max` | 0.07 | Greatest cap height of a classic title | [T4](../spec/typography.md#t4-a-screen-has-one-large-title) |
| `ratio.text.title-picard-min` | 0.03 | Least cap height of a Picard title, as a share of the screen's height | [T4](../spec/typography.md#t4-a-screen-has-one-large-title) |
| `ratio.text.title-picard-max` | 0.04 | Greatest cap height of a Picard title | [T4](../spec/typography.md#t4-a-screen-has-one-large-title) |
| `ratio.text.distance-least` | 229 | Viewing distance divided by this gives the least cap height | [T5](../spec/typography.md#t5-text-is-never-smaller-than-its-reader-can-see) |
| `ratio.text.distance-preferred` | 172 | Viewing distance divided by this gives the preferred cap height | [T5](../spec/typography.md#t5-text-is-never-smaller-than-its-reader-can-see) |
| `ratio.text.antonio-cap-height` | 0.859 | Cap height of Antonio, as a share of its font size | [T1](../spec/typography.md#t1-a-text-height-is-its-cap-height) |
| `ratio.contrast-min` | 4.5 | Least contrast of a usable control's text with what is behind it, to 1 | [C8](../spec/color.md#c8-usable-controls-have-a-contrast-of-at-least-45-to-1) |
| `ratio.touch-min-mm` | 8 | Least width and height of a touch area, in millimeters on the real screen | [B5](../spec/components/README.md#size-to-press) |
| `ratio.blink-dim-min` | 0.15 | Least brightness of a blink while dim, as a share of normal | [M2](../spec/motion.md#m2-a-blink-stays-readable-while-dim) |
| `ratio.blink-dim-max` | 0.4 | Greatest brightness of a blink while dim | [M2](../spec/motion.md#m2-a-blink-stays-readable-while-dim) |
| `ratio.pulse-min` | 1.35 | Least peak brightness of a pulse, as a multiple of normal | [M4](../spec/motion.md#m4-a-pulse-gets-brighter) |
| `ratio.pulse-max` | 1.4 | Greatest peak brightness of a pulse | [M4](../spec/motion.md#m4-a-pulse-gets-brighter) |
| `duration.blink-min` | 1000 ms | Shortest cycle of a blink or a pulse, 1 Hz | [M2](../spec/motion.md#m2-a-blink-stays-readable-while-dim), [M4](../spec/motion.md#m4-a-pulse-gets-brighter) |
| `duration.blink-max` | 2500 ms | Longest cycle of a blink or a pulse, 0.4 Hz | [M2](../spec/motion.md#m2-a-blink-stays-readable-while-dim), [M4](../spec/motion.md#m4-a-pulse-gets-brighter) |
| `duration.strobe` | 200 ms | One cycle of a strobe, 5 Hz | [M3](../spec/motion.md#m3-a-strobe-is-fast-and-small) |
| `duration.strobe-min` | 100 ms | Shortest cycle of a strobe, 10 Hz | [M3](../spec/motion.md#m3-a-strobe-is-fast-and-small) |
| `duration.press-min` | 120 ms | Shortest time before a pressed control returns to normal | [M9](../spec/motion.md#m9-a-press-shows-at-once) |
| `duration.press-max` | 150 ms | Longest time before a pressed control returns to normal | [M9](../spec/motion.md#m9-a-press-shows-at-once) |
| `duration.number-interval` | 500 ms | Least time between changes of a number | [M6](../spec/motion.md#m6-numbers-change-at-once) |
| `duration.gauge-min` | 500 ms | Shortest glide of a gauge to its new value | [M6](../spec/motion.md#m6-numbers-change-at-once) |
| `duration.gauge-max` | 1000 ms | Longest glide of a gauge to its new value | [M6](../spec/motion.md#m6-numbers-change-at-once) |
| `duration.open-part-min` | 150 ms | Shortest time for one part to appear as a screen opens | [M8](../spec/motion.md#m8-a-screen-builds-outward-from-its-elbows-once) |
| `duration.open-part-max` | 300 ms | Longest time for one part to appear | [M8](../spec/motion.md#m8-a-screen-builds-outward-from-its-elbows-once) |
| `duration.open-stagger-min` | 40 ms | Least time between the start of one part and the next | [M8](../spec/motion.md#m8-a-screen-builds-outward-from-its-elbows-once) |
| `duration.open-stagger-max` | 80 ms | Greatest time between the start of one part and the next | [M8](../spec/motion.md#m8-a-screen-builds-outward-from-its-elbows-once) |
| `duration.open-total` | 1000 ms | Longest time for a whole screen to open | [M8](../spec/motion.md#m8-a-screen-builds-outward-from-its-elbows-once) |
| `duration.scroll-min` | 15000 ms | Shortest time for a scrolling column to pass once | [M7](../spec/motion.md#m7-decorative-data-moves-slowly-or-in-small-pieces) |
| `duration.scroll-max` | 30000 ms | Longest time for a scrolling column to pass once | [M7](../spec/motion.md#m7-decorative-data-moves-slowly-or-in-small-pieces) |
| `duration.press-tone-min` | 40 ms | Shortest sound for a press | [U1](../spec/sound.md#u1-sounds-are-short-clean-and-few) |
| `duration.press-tone-max` | 150 ms | Longest sound for a press | [U1](../spec/sound.md#u1-sounds-are-short-clean-and-few) |

## Credits

The theme colors come from the works named in each [theme's file](../themes/README.md), and keep
those credits. TheLCARS.com, the source of several, has terms of its own. See
[TheLCARS.com's template](https://github.com/adejong5/lcars-spec/blob/main/README.md#thelcarscoms-template).
