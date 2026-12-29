# Spacing

The gaps between parts, and what lines up with what. That gaps are black, and that parts never
touch, is [L3](principles.md). [Conventions](conventions.md) explains the ids and the short
names of the sources.

## Rules

### S1. Two gap sizes, narrow and wide

A screen should use two sizes of gap and no others. The narrow one parts the pieces of one bar, stack
or grid. The wide one parts separate bars, columns and frames, and should be two to four times the
narrow one. The space around text and between lines of content is not a gap in this sense.

- **Why:** the narrow gap reads as a seam within one part, and the wide one shows where the next part
  begins. Any other size reads as a mistake.
- **From:** Duotronic and CSS for the two sizes, with the wide one twice the narrow. The maintainer for
  up to four times, to take in the displays below.
- **Standing:** Adopted. The number of sizes was a [settled conflict](#settled-conflicts). Most
  drawings in this specification are simplified and use one size. The [example](example.md) uses both.
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md), with a wide gap of about twice the narrow one.
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md), with three times or more.
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), with about four times.
- **Differs in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), whose gaps are about 22 pixels between
  columns and 17 between rows. That is about 1.3 to 1, short of the two to one asked for here.

### S2. Content clears the inner curve

Content must not run under or touch an elbow's inner curve. It should start beyond the point
where the curve ends.

- **Why:** the curve is part of the frame, and a corner cut into it spoils the shape.
- **From:** ESP32, whose content area starts past the sidebar, the curve and the gap. LCARdS,
  which adds a margin that clears the curve.
- **Standing:** Adopted.

### S3. One part takes what is left

In a row or column of fixed parts that has to reach an edge, one part should take the leftover
space, such as the last block of a sidebar or one long segment.

- **Why:** the other parts keep their size, and the column still ends where it should.
- **From:** LCARdS, ESP32.
- **Standing:** Adopted.

### S4. Things read together line up

Values in a stack of readouts should share one column. Blocks that label rows beside them
should have the same height and spacing as those rows.

- **Why:** a straight column can be scanned, and a label is matched to its row by position.
- **From:** Duotronic for the values. LCARdS for the rows.
- **Standing:** Adopted.

## What the sources use

| Source | Gaps |
|---|---|
| LCARdS | One size on a screen. Its examples use 4 to 12 pixels, most often 6 |
| Duotronic | Narrow, a quarter of the base text size, between pieces of one thing. Wide, twice that, between rows of controls. A third size parts a dashboard's sections. On a 1920-wide screen the three are 5.5, 11 and 10 pixels |
| Web | 8 pixels between parts of the frame |
| CSS | One unit, a quarter of the base text size, or two |
| ESP32 | 2 pixels between sidebar blocks and 3 between an elbow and its bar, on a screen 320 wide. Content has its own table of spacings |

## Settled conflicts

| Topic | Positions | Choice |
|---|---|---|
| One gap or several | LCARdS uses one size everywhere on a screen. Duotronic and CSS use a narrow gap and one twice as wide. Three displays from *The Next Generation* have a wide gap two to four times the narrow one | Two, narrow and wide (S1) |
| A unit grid | CSS makes every size a multiple of one unit. The others set sizes one by one | None. Sizes come from the ratios and the two gaps |
