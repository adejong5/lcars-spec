# Layouts

Arrangements of a whole screen, one page each. Choose a layout by the question the screen answers
([P5](../principles.md#p5-one-screen-does-one-job)), and then fill its regions with
[patterns](../patterns/README.md) and [components](../components/README.md).

## Which to choose

| The screen answers | Layout |
|---|---|
| What is this system doing, and what can I do about it? | [Standard](standard.md) |
| What does this document or readout say? | [Bracket screen](bracket-screen.md) |
| How is this one thing, seen as a whole? | [Display with side columns](side-columns.md) |
| Is anything wrong, anywhere? | [Master systems display](master-systems-display.md) |
| What do I need from this while I walk around? | [PADD](padd.md) |
| What happens when I change this? | [Display over controls](display-over-controls.md) |
| What do the measurements show? | [Data screen](data-screen.md) |
| Who, what or when? | [List](list.md) |
| How do the two sides compare? | [Wings](wings.md) |
| Which of these needs me? | [Tile wall](tile-wall.md) |
| How is the system I choose? | [Switchable display](switchable-display.md) |

If none fits, start from the standard layout. Any layout can be drawn in either look.

## Rules for every layout

### Regions

**Y1.** A screen must have a frame with at least one elbow, a banner, and one part that is clearly
the largest. The tile wall is the exception: its tiles are equal.

The largest part may be a single display, or a group of sliders, charts or pictures. A group counts as
one part when its members are of one kind, the same size, and set in even rows or columns.

- **Why:** the eye needs one place to start. An even group is seen as one shape before its members are.
- **From:** [L2](../principles.md#l2-elbows-make-the-frame),
  [L8](../principles.md#l8-many-small-parts-surround-one-large-one) and
  [T4](../typography.md#t4-a-screen-has-one-large-title), taken together. The maintainer for the group.
- **Standing:** Adopted. What makes a group count as one part is this specification's own.
- **Shown in:** [`ds9-emissary-2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-emissary-2.md), whose five equal bars read as one part.

### The frame stays

**Y2.** Screens that belong together should keep the frame, the banner and the navigation in the
same places. Only the content changes.

- **Why:** the reader learns once where to look, and a change of screen is not a search.
- **From:** Duotronic, whose frame and outer columns are the same on every screen. LCARdS, whose
  switchable display keeps its frame.
- **Standing:** Adopted.

### Larger and smaller screens

**Y3.** On a larger screen, small parts should keep their size and the layout should gain parts.
On a smaller one, regions that may be dropped go first, and text is not made smaller.

- **Why:** a stretched layout turns its blocks into slabs, and a shrunken one cannot be read.
- **From:** LCARdS for the fixed sizes.
  [T5](../typography.md#t5-text-is-never-smaller-than-its-reader-can-see) for the text.
- **Standing:** Adopted.

### The sidebar

**Y4.** Named blocks in a sidebar may open screens or switch things. The two kinds must sit in
separate groups, with a filler block between them.

- **Why:** a reader moving between screens should not switch something by accident.
- **From:** Duotronic for opening screens. LCARdS for switches.
- **Standing:** Adopted. This was a [settled conflict](#settled-conflicts). What parts the groups is
  this specification's own.

### Frames inside the frame

**Y5.** Only a [tile wall](tile-wall.md) may put a frame around every part. Other layouts should
frame only their groups of controls, and head the rest with [text bars](../components/text-bar.md).

- **Why:** when everything has a frame, everything looks equally important. On a tile wall it is.
- **From:** Duotronic for the few frames. LCARdS for the tile wall.
- **Standing:** Adopted. This was a [settled conflict](#settled-conflicts).

## How a page is laid out

Each page has the question, a drawing, when to use the layout and when not to, a table of its
regions, and a table of how it works in each look and on other shapes of screen.

- Sizes are rounded from LCARdS's example screens, which are 1600 pixels wide and 960 tall, or 600
  by 1000 for the PADD. They are a place to start, not limits.
- The rows for wide, square and tall screens, the questions and the everyday examples are this
  specification's own.
- The drawings use the colors of [TNG 2369](../../themes/tng-2369.md). A dashed outline marks a
  region, and is not part of the screen. Codes are left out.

What a page adds beyond the rules it links to is **adopted** too, unless the page says otherwise.

## How the sources' layouts map to these

| Source | Layouts | Here |
|---|---|---|
| Duotronic | Standard, its extended form, PADD | Standard, PADD |
| LCARdS | Sweep console, portrait panel | Standard, PADD |
| LCARdS | Its other nine screen archetypes | The page of the same name |
| LCARdS | Split screen, an example with no archetype of its own | Not a layout here. It is a [split header](../patterns/split-header.md) set halfway down |
| Web | Bridge console, PADD, wall panel | Standard, PADD, tile wall |
| ESP32 | Standard frame | Standard |

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| What the sidebar holds | Duotronic keeps it for moving between screens. LCARdS also puts switches and other controls in it | Both, in separate groups (Y4) |
| Frames inside the frame | Duotronic frames only a few groups on a screen, and heads the rest with bars. LCARdS's tile wall frames every tile | Every part only on a tile wall (Y5) |
