# Geometry

The shape and size of the frame: elbows, bars and caps. Sizes are ratios, so that they hold on
any display. [Conventions](conventions.md) explains the ids and the short names of the sources.

![An upper left elbow. The bar width is the thickness of the vertical part and the bar height
that of the horizontal part. The outer and inner curves are the radii of its two corners. A gap
separates it from the next bar, which ends in a cap.](img/elbow.svg)

The drawing uses a bar width four times the bar height, an outer curve of half the bar width,
and an inner curve of half the outer curve.

## Rules

### G1. Two measures set the frame

A frame should be sized from its bar width and its bar height. The curves and caps should be
worked out from those two.

- **Why:** the parts stay in proportion when the frame is made larger or smaller.
- **From:** Web, LCARdS and CSS.
- **Standing:** Adopted. Duotronic sets each curve by hand for each screen size, and lands on
  similar ratios.

### G2. The outer curve is a third to two thirds of the bar width

An elbow's outer curve should have a radius of a third to two thirds of its bar width. Half is usual.
Both of an elbow's curves must be circular, not elliptical.

- **Why:** the corner then sweeps through the vertical part and does not read as a rounded box.
- **From:** LCARdS and CSS for half. Web for just under half, across the width of its elliptical curve. Duotronic for up to two thirds. The
  maintainer for a third, to take in the panels below.
- **Standing:** Adopted. The range and the shape of the curve were
  [settled conflicts](#settled-conflicts).
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md), and [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  with outer curves of about a third. [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), with about two thirds.
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md) and [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), with about 0.6.
  Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

### G3. The inner curve is about half the outer curve

An elbow's inner curve should have a radius of about half its outer curve.

- **Why:** a tighter inner corner lets the wide part narrow smoothly into the thin one.
- **From:** LCARdS, Web and CSS for half. Duotronic for 0.38 to 0.46 at most screen sizes.
- **Standing:** Adopted.
- **Differs in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md), whose inner curve is about 0.7 of the outer one.
- **Shown in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md), [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md).
  Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md).

### G4. A thin band keeps its width round the bend

Where an elbow's two parts are equally thin, and its outer curve is larger than they are thick,
the inner curve should be the outer curve less that thickness.

- **Why:** the two curves then share a center, and the band does not swell or pinch.
- **From:** LCARdS.
- **Standing:** Adopted. It replaces G3 for such a band.

### G5. Matching elbows match exactly

Elbows that form a pair, such as an upper and a lower or a left and a right, should have the
same curves, even when their lengths differ.

- **Why:** the eye compares them directly.
- **From:** LCARdS.
- **Standing:** Adopted.
- **Differs in:** [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md), whose lower bar is thinner than its upper one.

### G6. A cap is half a circle

A cap on a bar must be a half circle, with a radius of half the bar's height.

- **Why:** the free end reads as a finished shape. See [L5](principles.md) for which ends
  have one.
- **From:** ESP32, Web, CSS, Duotronic.
- **Standing:** Adopted.
- **Shown in:** [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md).

### G7. The frame keeps its size

Frame parts should have a fixed size for a given display. Extra room should go to the content
area, not to thicker bars or wider blocks.

- **Why:** parts that stretch with the screen turn into slabs and lose their proportions.
- **From:** LCARdS and R.
- **Standing:** Adopted. Duotronic does the same, with a set of sizes for each range of screens.

### G8. The look decides how thick the frame is

There is no smallest thickness in pixels. A bar's height should follow the share of the screen
given for its look in [Looks](looks.md#the-two-profiles), and may be thinner.

- **Why:** a pixel count means a different size on every display, and thin frames are part of
  the *Picard* look.
- **From:** LCARdS for the sizes of each look.
- **Standing:** Adopted. A smallest thickness was a [settled conflict](#settled-conflicts).

### G9. An elbow is two to nine times as wide as its bar is high

An elbow's bar width should be from two to nine times its bar height. The designer chooses within
that range. A band that is equally thin all round, as in [G4](#g4-a-thin-band-keeps-its-width-round-the-bend),
is an exception.

- **Why:** the change from a wide side to a narrow bar is what makes the shape an LCARS elbow.
- **From:** LCARdS for the whole range. Web and ESP32 are at the low end, and Duotronic, R and CSS
  at the middle and the high end.
- **Standing:** Adopted. The range was a [settled conflict](#settled-conflicts).
- **Shown in:** [`tng-descent-p1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p1.md),
  [`tng-the-big-goodbye-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-the-big-goodbye-1.md),
  [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md),
  [`ds9-emissary-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-1.md), [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md).
  Also [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md), at about 7 times.

## What the sources use

For comparison. Sizes are in each source's own pixels or units.

| Source | Bar width | Bar height | Width to height | Outer curve to bar width | Inner curve to outer curve |
|---|---|---|---|---|---|
| Duotronic, 1920 wide | 240 | 28 | 8.6 | 0.67 | 0.38 |
| Duotronic, 1300 wide | 180 | 20 | 9.0 | 0.56 | 0.40 |
| Duotronic, 750 wide | 120 | 16 | 7.5 | 0.67 | 0.43 |
| LCARdS, examples | 90 to 130 | 15 to 30 | 3.8 to 8.7 | 0.5 by default | 0.5 on its `auto` setting |
| R | 150 | 30 | 5.0 | – | – |
| CSS | 30 units | 6 units | 5.0 | 0.5 | 0.5 |
| Web | 150 | 90 | 1.7 | 0.47 wide, 0.33 tall | 0.5 |
| ESP32 | 34 | 18 | 1.9 | None. Its outer corner is square | Inner curve is 0.47 of the bar width |

ESP32's square outer corner differs from [L2](principles.md), which asks for a curve.

## Settled conflicts

| Topic | Positions | Choice |
|---|---|---|
| Size of the outer curve | LCARdS and CSS use half the bar width, Web just under half, and Duotronic up to two thirds. Two panels from *The Next Generation* show about a third | A third to two thirds, with half as usual (G2) |
| Circular or elliptical curves | Web uses curves wider than they are tall, and says circular ones look like a web page. LCARdS, Duotronic, ESP32 and CSS use circular ones | Circular only (G2) |
| Smallest thickness | Web wants a bar height of at least 48 pixels and a bar width of at least 96 on any display. LCARdS's example screens go down to 18 for classic bars and 12 for *Picard* ones. Duotronic's bars are 28 on a large screen and go down to 10 | None. The look decides (G8) |
| Bar width to bar height | Web and ESP32 make the vertical part about twice as thick as the horizontal one. Duotronic, R and CSS make it about five to nine times as thick. LCARdS's example screens range from two to nine | Anywhere from two to nine times (G9) |
