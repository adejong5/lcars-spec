# Looks

How screens from different productions differ in shape and density, beyond their colors.
[Conventions](conventions.md) explains the ids and the short names of the sources. The colors
themselves are in [`themes/`](../themes/README.md).

## Rules

### K1. A theme changes color, a look changes more

A theme assigns colors to roles and changes nothing else. A look also sets how thick the frame
is, how many colors show at once, how large the title is and what the main display holds.

- **Why:** changing colors alone does not turn one production's screen into another's.
- **From:** Duotronic for themes that change only color. LCARdS for the differences between
  looks.
- **Standing:** Adopted, as a combination of the two. LCARdS finds that most of a look comes
  from its colors, and that one layout can pass for either look.

### K2. A screen keeps to one look

A screen should use one look throughout.

- **Why:** a thin, dark frame beside a thick, bright one reads as two screens.
- **From:** Web, which warns against mixing the designs of two productions on one page.
- **Standing:** Adopted.

### K3. A screen is dense, in either look

A full screen should hold about 50 to 90 small blocks, pills and bars, and a tall handheld one
about 25 to 45. No empty area should be larger than about a tenth of the screen.

- **Why:** below about 30 parts, a full screen reads as a web page in LCARS colors.
- **From:** LCARdS, measured from its reference screens.
- **Standing:** Adopted. These are targets to aim near, not limits. [T5](typography.md) and
  [P5](principles.md) come first: text is not made too small, or a screen given a second job,
  to reach a count.

### K4. There are two looks

This specification has two looks, classic and *Picard*. *The Next Generation*, *Deep Space
Nine*, *Voyager*, the films and *Lower Decks* are themes of the classic look.

- **Why:** their screens share their shapes and differ mostly in color.
- **From:** LCARdS for the two looks.
- **Standing:** Adopted. The number of looks was a [settled conflict](#settled-conflicts).
- **Shown in:** [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), which share the
  header of [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), down to the thin segment in the lower bar.
  [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md) has the same split header and segmented bars, in *Voyager*.

### K5. The look sets how many colors a frame has

A classic frame may mix several color families side by side. A *Picard* frame should keep to a
few dark, muted tones.

- **Why:** the mix of pastels is much of what makes a classic screen, and restraint is what
  makes a *Picard* one.
- **From:** LCARdS. Duotronic's classic theme also mixes colors.
- **Standing:** Adopted. The number of colors was a [settled conflict](#settled-conflicts).
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md).

## The two profiles

The words are from LCARdS's design guide, which measured the first three classic productions.
The sizes come from the example screens in its documentation, which are 1600 pixels wide and most
of them 960 tall.

| | Classic | *Picard* |
|---|---|---|
| Productions | *The Next Generation*, *Deep Space Nine*, *Voyager*, the films, *Lower Decks* | *Picard*, season 3 |
| Structure | Thick blocks of color | Thin frames |
| Colors | Several pastel colors side by side | Mostly black and a few dark, muted tones |
| Accent color | More, and mixed freely | About a tenth of the screen |
| Height of the main bars | 18 to 64 pixels, or about 2 to 7% of the screen's height | 12 to 30 pixels, or about 1 to 3% |
| Edge columns | A sidebar of 8 to 12% of the width | Columns of 4 to 9% each |
| Title, as cap height | 6 to 7% of the screen's height | 3 to 4% |
| Controls | Grids of rounded pills, led by large numbers | Small square blocks with codes, and a few pills at the edge |
| Main display | Content inside a bracket or sweep | A line drawing inside an open sweep |

Any layout can be drawn in either look.

## Color by production

How the sources describe each production's colors. Values are in the theme files.

| Production | Colors | From |
|---|---|---|
| *The Next Generation*, early | Sparser and more golden | Web |
| *The Next Generation*, later | Golds, ambers and peach, with more blue and violet | ESP32, Web |
| *Deep Space Nine*, Federation displays | Close to *The Next Generation*, slightly more muted | ESP32 |
| *Voyager* | More blue, with some green or gray | ESP32, Web |
| The films, to *Nemesis* | Cooler and denser, with blues for the frame | ESP32, Web |
| *Lower Decks* | Brighter and more saturated | ESP32, Web |
| *Picard* | Darker and flatter | LCARdS, Web |

ESP32 and Web disagree on *Lower Decks*: ESP32 gives it purple, magenta and cyan, and Web gives
it orange. The [theme file](../themes/lower-decks.md) has the orange set.

## Settled conflicts

| Topic | Positions | Choice |
|---|---|---|
| How many looks | LCARdS has two, classic and *Picard*. ESP32 and Web describe one for each production, though mostly by color | Two, classic and *Picard* (K4) |
| Colors on the frame | Web keeps one color family for the frame of a screen. LCARdS mixes several on classic screens | Several on classic, few on *Picard* (K5) |
