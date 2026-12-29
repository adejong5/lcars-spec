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

### G2. The outer curve is about half the bar width

An elbow's outer curve should have a radius of half its bar width. Up to two thirds is usual. The
curve may be circular, or elliptical and wider than it is tall. The ratio of an elliptical curve
is measured across its width.

- **Why:** the corner then sweeps through the vertical part and does not read as a rounded box.
- **From:** LCARdS and CSS for half. Web for just under half. Duotronic for up to two thirds.
- **Standing:** Proposed, as a range that covers the four. The shape of the curve was a
  [settled conflict](#settled-conflicts).

### G3. The inner curve is about half the outer curve

An elbow's inner curve should have a radius of about half its outer curve.

- **Why:** a tighter inner corner lets the wide part narrow smoothly into the thin one.
- **From:** LCARdS, Web and CSS for half. Duotronic for 0.38 to 0.46 at most screen sizes.
- **Standing:** Adopted.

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

### G6. A cap is half a circle

A cap on a bar must be a half circle, with a radius of half the bar's height.

- **Why:** the free end reads as a finished shape. See [L5](principles.md) for which ends
  have one.
- **From:** ESP32, Web, CSS, Duotronic.
- **Standing:** Adopted.

### G7. The frame keeps its size

Frame parts should have a fixed size for a given display. Extra room should go to the content
area, not to thicker bars or wider blocks.

- **Why:** parts that stretch with the screen turn into slabs and lose their proportions.
- **From:** LCARdS and R.
- **Standing:** Adopted. Duotronic does the same, with a set of sizes for each range of screens.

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

## Where the sources disagree

Each of these is open until the maintainer chooses.

| Topic | Positions |
|---|---|
| Bar width to bar height | Web and ESP32 make the vertical part about twice as thick as the horizontal one. LCARdS's examples, Duotronic, R and CSS make it about four to nine times as thick |
| Smallest thickness | Web wants a bar height of at least 48 pixels and a bar width of at least 96 on any display. LCARdS uses bars of 10 to 16 pixels for *Picard* screens, and Duotronic's go down to 10 |

Both may depend on the look, since LCARdS gives *Picard* screens thin frames and
classic ones thick frames. They can be settled in the looks chapter.

## Settled conflicts

| Topic | Positions | Choice |
|---|---|---|
| Circular or elliptical curves | Web uses curves wider than they are tall, and says circular ones look like a web page. LCARdS, Duotronic, ESP32 and CSS use circular ones | Both are allowed (G2) |
