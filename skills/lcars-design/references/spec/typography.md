# Typography

The typeface, case, size and placement of text. [Conventions](conventions.md) explains the ids
and the short names of the sources. "Duotronic's draft" is the typography section drafted in
[dlcars issue 132](https://github.com/adejong5/dlcars/issues/132), which its own docs do not
hold yet.

That names, labels and titles are condensed capitals, and that long text may use mixed case, is
[L6](principles.md).

## How text is measured

### T1. A text height is its cap height

Every text size in this specification is a cap height: the distance from the baseline to the
top of a flat capital such as H. Text is centered by the middle of its capitals, and a gap
above or below it is measured from the cap line or the baseline.

- **Why:** a font size means a different visible height in each typeface. A cap height is the
  same in all of them, and in capitals it is all that is seen.
- **From:** Duotronic's draft. LCARdS sizes text by the height of its capitals when it is given
  as a percentage.
- **Standing:** Adopted.

To get a font size, divide the cap height by the typeface's cap-height ratio. Antonio's is
0.859, so capitals 20 pixels tall need a font size of 23.3.

## Typeface

### T2. The typeface is a condensed sans

Text must be set in a condensed sans serif typeface, and so must any fallback for it.
[Antonio](https://fonts.google.com/specimen/Antonio) is the usual choice, and its license lets
any project ship it. Tungsten may be used by those who have it.

- **Why:** a fallback of normal width runs far wider, breaks the layout and loses the look.
- **From:** ESP32, Web and Duotronic for Antonio. LCARdS for condensed capitals. Web for the
  fallback. HA-LCARS and Duotronic's draft for Tungsten.
- **Standing:** Adopted. Duotronic's draft ends its list of faces with system faces that are
  not condensed.

## Size

### T3. Text is sized to its block or button

| Part | Cap height of each line |
|---|---|
| A small block, one line, such as a code in a column of blocks | About half the block's height |
| A full-size button, one line or two | About a quarter of the button's height |

- **Why:** a small block needs most of its height for one line to be readable. A button has room
  for a name and a label, and at this size longer names fit.
- **From:** LCARdS for both. Its guide measures blocks of about 64 by 24 pixels, and its standard
  button is 56 pixels tall with 16-pixel text. Duotronic for the button, at 24%.
- **Standing:** Adopted. Button text was a [settled conflict](#settled-conflicts).

### T4. A screen has one large title

A screen should have one title, clearly larger than any other label on it. Its cap height is
about 3 to 4% of the screen's height in the *Picard* look, and 6 to 7% in the classic one.

- **Why:** the title says where the viewer is, and can be found first only if nothing competes.
- **From:** LCARdS, with its measured sizes.
- **Standing:** Adopted. A single large reading may be bigger than the title.
- **Shown in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md).
  [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md). Its title is a little smaller, at about 5%.
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md) has a larger one, at about 9%.
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), at about 7%.
  Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md), at about 7.5%.

### T5. Text is never smaller than its reader can see

Each console should have a smallest cap height, set from the distance it is read at. No text
that carries information may be drawn smaller.

- **Why:** [P2](principles.md) needs a number that can be checked.
- **From:** Duotronic's draft for the limit. The figures come from the display chapter of the
  FAA's [Human Factors Design Standard](https://hf.tc.faa.gov/hfds/download-hfds/hfds_pdfs/Ch5_Displays_and_printers.pdf),
  since no application gives any. It prefers characters of 20 to 22 minutes of arc, and sets
  15 as the least for one kind of display.
- **Standing:** Adopted.

| Read from | Least, at 15 minutes of arc | Preferred, at 20 |
|---|---|---|
| 0.4 m, a handheld | 1.7 mm | 2.3 mm |
| 0.7 m, a desk | 3.1 mm | 4.1 mm |
| 1 m, standing at a wall panel | 4.4 mm | 5.8 mm |
| 2 m, across a small room | 8.7 mm | 11.6 mm |
| 4 m, across a large room | 17.5 mm | 23.3 mm |

For any other distance, the preferred cap height is the distance divided by 172, and the least
is the distance divided by 229. These are for normal eyesight.

Decorative numbers and codes may be smaller.

## Placement and numbers

### T6. Numbers line up on the right

Numbers in a column must be right-aligned, with the same number of decimal places. Digits
should all have the same width.

- **Why:** digits of the same value then sit under each other, and a changing number does not
  shift.
- **From:** LCARdS and Web for the alignment. Web for the even digits.
- **Standing:** Adopted. The equal decimal places are this specification's own.
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md), in the tables at its left and right.
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), in the numbers at the left.
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md), in the numbers of its readout rows.
- **Differs in:** `tng-descent-p1`, whose upper table lines up on the left.

### T7. Text sits on the right

The screen's title should be at its top right. Text in a block or button should be
right-aligned. In a [readout row](components/readout-row.md), the name goes next to the value, so it is
left-aligned when the value comes first.

- **Why:** a sidebar's text then ends in one straight edge beside the content it belongs to.
- **From:** LCARdS and Duotronic for both. R for the title.
- **Standing:** Adopted. The side was a [settled conflict](#settled-conflicts).
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md), [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), for the titles, the sidebars and the readout rows.
  [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), for the names on its console and its sidebar.
  [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md), for the title, the sidebar and the pills.
- **Differs in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), whose pills have their names low on the left.

### T8. Long labels are shortened, never shrunk

A name or label too wide for its space must keep its text size. It should be shortened in this
order, stopping at the first form that fits:

| Step | Rule | Result |
|---|---|---|
| 0 | The full text | BEDROOM LIGHT |
| 1 | Drop the word that says what kind of thing it is | BEDROOM |
| 2 | Abbreviate the words that remain | BDRM |
| 3 | Cut it, and end it with an ellipsis | BD… |

A short form chosen by the screen's designer comes before steps 1 and 2.

- **Why:** labels of one size keep a row of blocks even, and stay readable from the same
  distance. The kind of thing can go first because its component and color often show it.
- **From:** Duotronic's draft.
- **Standing:** Adopted. Shortening or shrinking was a [settled conflict](#settled-conflicts).

### T9. Units keep their written case

A unit of measure, such as mW, kWh or °C, must keep its usual case, even inside a label that is
in capitals.

- **Why:** capitals can change the meaning. mW is a milliwatt, and MW is a megawatt.
- **From:** the maintainer's choice. No source states it.
- **Standing:** Adopted. The case of units was a [settled conflict](#settled-conflicts).

### T10. Text in a bar is sized by its job

| Text | Cap height | Where it sits |
|---|---|---|
| A heading: the title of a screen or section | About the full height of the bar | In a break in the bar, on black, with no bar color above or below it |
| Large text on an elbow or bar | About 80% of the bar's height | On the bar's color, centered in its height |
| A small label on an elbow or bar | About 60% of the bar's height | On the bar's color, centered in its height |

- **Why:** a heading has to stand out from the frame. A small label belongs to the frame, and the
  color around it keeps the bar whole.
- **From:** LCARdS and Duotronic for the heading. Duotronic's draft for large text. An example in
  LCARdS's documentation for the small label. Web's title, drawn on its bar, is a little under
  half the bar's height.
- **Standing:** Adopted. The size of large text was a [settled conflict](#settled-conflicts).
- **Shown in:** [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md), for the heading.
  [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), also for the heading.

### T11. A screen uses four text sizes at most

A screen should use no more than four sizes of text, with nothing between large and small.

| Size | Used for |
|---|---|
| Title | The [banner](components/banner.md) |
| Large | Large readings, the names of sections and other large text |
| Small | Names and values in blocks, pills and tables |
| Tiny | Codes, scales and ticks |

- **Why:** a sharp jump between large and small is much of what makes a screen look like LCARS.
- **From:** LCARdS.
- **Standing:** Adopted. The number of sizes was a [settled conflict](#settled-conflicts). Where
  each size is used is this specification's own summary. The heights still follow the rules above.

## Settled conflicts

| Topic | Positions | Choice |
|---|---|---|
| Which side text sits on | LCARdS and Duotronic put the title at the top right and right-align the text in blocks. R's titles are on the right by default. Web and ESP32 put the title at the left of the upper bar. ESP32 centers button text, and Web right-aligns or centers it | The right (T7) |
| Text that does not fit | LCARdS shrinks it to 60% of its size, wraps it to two lines, then cuts it with an ellipsis. Duotronic's draft never shrinks it: it drops a word, abbreviates, then cuts it | Shorten it, never shrink it (T8) |
| Units | ESP32 puts all text in capitals, which turns mW into MW. Duotronic's draft leaves the question open | They keep their written case (T9) |
| Text on a bar | Duotronic's draft uses a cap height of 80% of the bar. An example in LCARdS's documentation uses 60%, for a small label. Web's title is a little under half | About 80% (T10) |
| Button text | LCARdS and Duotronic use about a quarter of the button's height. Duotronic's draft raises it to 40% for each of two lines | About a quarter (T3) |
| How many sizes | LCARdS uses three or four on a screen, with nothing between large and small. ESP32 has a scale of seven | Four at most (T11) |
