# Components

The parts a screen is built from, one page each. A page brings together the rules that apply to its
part and adds the few that belong only to it. [Conventions](../conventions.md) explains the ids and
the short names of the sources.

The drawings are diagrams in the colors of [TNG 2369](../../themes/tng-2369.md), and the dim colors
are darker shades. They show shape and placement, not a finished screen.

## Frame parts

| Part | Job |
|---|---|
| [Elbow](elbow.md) | Turns a horizontal bar into a vertical one |
| [Sweep](sweep.md) | Frames a large area with one band |
| [Bar and cap](bar.md) | Carries the frame along an edge |
| [Segmented bar](segmented-bar.md) | Breaks a long bar into colored pieces |
| [Sidebar and block](sidebar.md) | Runs down one edge, with navigation |
| [Bezel](bezel.md) | Boxes a group |
| [Bracket](bracket.md) | Holds one piece of content between two facing pieces |

## Controls

| Control | Job |
|---|---|
| [Pill and button](pill.md) | Does one thing |
| [Toggle](toggle.md) | Switches one thing on or off |
| [Slider](slider.md) | Sets a value along a range |
| [Direction pad](direction-pad.md) | Moves something |
| [Selector strip](selector-strip.md) | Chooses one of several |

## Readouts

| Readout | Job |
|---|---|
| [Text bar](text-bar.md) | Names a section |
| [Banner](banner.md) | Names the screen |
| [Readout row](readout-row.md) | Shows one named value on a line |
| [Number table](number-table.md) | Shows many readings in a small space |
| [Data cascade](data-cascade.md) | Fills a small area with changing numbers |
| [Level meter](level-meter.md) | Shows one value in steps |
| [Gauge](gauge.md) | Shows one value against its range |
| [Bar chart](bar-chart.md) | Compares a few values |
| [Trace](trace.md) | Shows a value over time |
| [Dot rows](dot-rows.md) | Finishes the edge of a frame |
| [Map with reticle](map.md) | Shows where things are |
| [Schematic](schematic.md) | Shows the parts of a thing |
| [Status light](status-light.md) | Shows one state |

[Patterns](../patterns/README.md) combine several of these.

## Rules for every control

### States

**B1.** Every control must show each of these that can happen to it.

| State | Looks like |
|---|---|
| **Idle** | Its own color. For a control with no state to show |
| **Pressed** | Brighter or darker, at once ([M9](../motion.md#m9-a-press-shows-at-once)) |
| **On** | The accent |
| **Off** | A dim color of the frame |
| **Unavailable** | Darker than off, and it does nothing when pressed |

- **Why:** a control that looks the same whatever happens leaves the reader guessing.
- **From:** LCARdS and Duotronic. The colors are those of
  [C4](../color.md#c4-on-off-and-unavailable-look-different).
- **Standing:** Adopted.

### Showing the state

**B2.** A pill or other button must show its current state with its color, its visibility or
animation, and not with text. Its text is only its name. A readout shows a state with text as well.

- **Why:** the control itself is the sign, and its name stays where it was in every state.
- **From:** the maintainer. LCARdS and Duotronic for the color.
- **Standing:** Adopted. The number beside a slider is a readout, and may stay.
- **Shown in:** [`tng-descent-p2`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-descent-p2.md), whose pills carry only names.
  In [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md), a pill changes color and keeps its name.

### Groups of controls

**B3.** Controls that belong together, other than those in the sidebar, should share a
[bezel](bezel.md) with the name of the group.

- **Why:** the frame says that everything inside it can be pressed.
- **From:** Duotronic.
- **Standing:** Adopted.

### Control or readout

**B4.** Controls must sit in a framed group of their own or in the [sidebar](sidebar.md), and each
must carry a name. A readout must not be put in such a group, but may use the same shapes
elsewhere. Filler has only a code, or no text.

- **Why:** [P1](../principles.md#p1-a-control-never-looks-like-a-readout) says that a control must
  not look like a readout. One glance at the group shows what can be pressed.
- **From:** Duotronic.
- **Standing:** Adopted. How the two are told apart was a [settled conflict](#settled-conflicts).

### Size to press

**B5.** Anything pressed by finger must have a touch area at least 8 mm wide and 8 mm tall on the
real screen. The drawn part may be smaller, if the area around it also takes the press.

- **Why:** a finger is the same size on every display, and pixels are not.
- **From:** Web, whose 32 pixels are 8.5 mm at 96 to the inch.
- **Standing:** Adopted. The size was a [settled conflict](#settled-conflicts).

## How a page is laid out

Each page has the part's job, a drawing, a table, a short list of what to avoid, and its sources.
The table has only the rows that apply: parts, sizes, color, text, states, motion, and how the part
looks on classic and *Picard* screens. What a page adds beyond the rules it links to is
**adopted** too, unless the page says otherwise.

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| Telling a control from a readout | Duotronic draws both as pills, and marks controls by putting them in a bezel of their own. Its filler blocks have no name. Web makes every colored block a button. LCARdS uses the same blocks for controls and for decoration | By its group and its name (B4) |
| Smallest size to press | Web asks for at least 32 pixels. LCARdS's example screens have blocks and pills of 24 to 30 pixels. The others give no limit | About 8 mm (B5) |
