# Information

What goes on a screen, where it goes, and how much of it there is.

## Deciding what a screen is for

### I1. A set of screens is sorted by place or by system

A set of screens should be sorted either by place, with a screen for each room or deck, or by
system, with a screen for lighting, heating or security. One order should lead, and the other may
sort the groups inside a screen.

| Sorted by | Suits | Weakness |
|---|---|---|
| **Place** | A screen people walk past, or carry around | Turning off every light means visiting every screen |
| **System** | A console for running things | What is happening in one room is spread over several screens |

- **Why:** a reader who knows the order knows which screen to open.
- **From:** Duotronic, which suggests system first and place inside it.
- **Standing:** Adopted.

### I2. Readings and controls of one system share a screen

The readings of a system and the controls that change them should be on the same screen, side by
side. They must stay in separate groups
([B4](components/README.md#control-or-readout)).

- **Why:** the reader sees the effect of a press without going anywhere.
- **From:** Duotronic.
- **Standing:** Adopted.

### I3. The most used comes first

The one to four controls used most should sit at the top, under the banner, or lowest on a
handheld. The rest go in the content area. The most important reading should be the main display or
beside the title.

- **Why:** the first look and the first reach should find what they came for.
- **From:** Duotronic for the controls under the banner. LCARdS for readings beside the title. The
  position on a handheld is this specification's own.
- **Standing:** Adopted.

### I4. A color keeps its meaning across screens

If a color marks a system on one screen, such as red-orange for security, it should mark the same
system on every screen of the set. It must not be the only sign
([X7](accessibility.md#x7-on-a-readout-color-is-never-the-only-sign)). The colors of alerts and levels are not free for
this ([P3](principles.md#p3-color-is-assigned-by-role)).

- **Why:** a reader who has learned the color finds the system faster than any arrangement would
  let them.
- **From:** Duotronic. Web also gives colors to departments.
- **Standing:** Adopted. That each theme picks its own colors is
  [C3](color.md#c3-data-stands-apart-from-the-frame), so a set of screens should keep to one theme.
  Duotronic's own example gives security the color `mars`, which here is kept for alerts.

## Choosing a part

### I5. What can be changed is a control, and what cannot is a readout

A value that can be changed, and that this screen's reader should be able to change, must be a
control. Anything else must be a readout.

- **Why:** a button that does nothing misleads, and a switch drawn as plain text is never found.
- **From:** Duotronic.
- **Standing:** Adopted. It applies [P1](principles.md#p1-a-control-never-looks-like-a-readout) to
  the choice of a part.

| To show | Use | Everyday example |
|---|---|---|
| One value that matters | [Readout row](components/readout-row.md), or a [gauge](components/gauge.md) if it has a range | Room temperature |
| How full something is | [Level meter](components/level-meter.md) | Battery charge |
| Many values | [Number table](components/number-table.md) | Every sensor in the house |
| A few values side by side | [Bar chart](components/bar-chart.md) or a [gauge bank](patterns/gauge-bank.md) | Power used by each room |
| A value over time | [Trace](components/trace.md), or [stacked traces](patterns/stacked-traces.md) for several | Temperature over a day |
| One state | [Status light](components/status-light.md) | A door, open or shut |
| Where something is | [Map](components/map.md), or a [schematic](components/schematic.md) for the inside of a thing | A car, or a leaking pipe |

| To change | Use | Everyday example |
|---|---|---|
| On or off | [Toggle](components/toggle.md) | A lamp |
| A value in a range | [Slider](components/slider.md) | Brightness |
| One of several | [Selector strip](components/selector-strip.md) | The source for a speaker |
| Do something once | [Button](components/pill.md) | Start the robot vacuum |
| A direction | [Direction pad](components/direction-pad.md) | Turn a camera |

## How much

### I6. A screen is mostly parts, with a little black between

Plain black should cover about a sixth of a full screen, spread out as gaps. It should not gather in
one place. [K3](looks.md#k3-a-screen-is-dense-in-either-look) gives the number of parts and the
largest empty area.

- **Why:** black in small amounts parts the pieces. In one large patch it looks unfinished.
- **From:** LCARdS, measured from its reference screens.
- **Standing:** Adopted. The black inside a drawing or behind a list counts as part of that
  drawing or list.

### I7. An empty area is filled in this order

An area with nothing in it should be filled with the first of these that applies: more readings,
more detail for the main display, blocks and bars of the frame, and last a
[cascade](patterns/cascade-filler.md). Making parts larger is not a way to fill it.

- **Why:** filler is allowed, but a reading is worth more.
- **From:** LCARdS for filling with structure, and for one cascade in a place that readings could
  take. The order is this specification's own.
- **Standing:** Adopted.
