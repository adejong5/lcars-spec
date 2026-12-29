# Spacing

The gaps between parts, and what lines up with what. That gaps are black, and that parts never
touch, is [L3](principles.md). [Conventions](conventions.md) explains the ids and the short
names of the sources.

## Rules

### S1. One gap size everywhere

Every gap between blocks, segments, bars and frames on a screen should be the same size. The
space around text and between lines of content is not a gap in this sense.

- **Why:** an even gap reads as a seam running through the whole screen. An uneven one reads as
  a mistake.
- **From:** LCARdS.
- **Standing:** Adopted. The number of sizes was a [settled conflict](#settled-conflicts).
- **Differs in:** [`tng-encounter-at-farpoint-1`](../library/README.md#tng-encounter-at-farpoint-1), where the gap between the two bars is about four
  times the others,
  [`tng-descent-p1`](../library/README.md#tng-descent-p1), where the gap between the two bars is about twice the others, and
  [`tng-the-big-goodbye-1`](../library/README.md#tng-the-big-goodbye-1), where the gaps between columns are wider than those between blocks.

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
| One gap or several | LCARdS uses one size everywhere on a screen. Duotronic and CSS use a narrow gap and one twice as wide | One size everywhere (S1) |
| A unit grid | CSS makes every size a multiple of one unit. The others set sizes one by one | None. Sizes come from the ratios and the one gap |
