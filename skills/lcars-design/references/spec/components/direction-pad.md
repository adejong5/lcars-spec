# Direction pad

Moves something, such as a camera or a cursor.

![A round direction pad with four directions, four corners and a center](img/direction-pad.svg)

| | |
|---|---|
| **Parts** | A center, four directions, and four corners between them. A gap parts each from the next |
| **Size** | Round, and as large as its place allows. The center is about a third of the whole width |
| **Color** | One color for the four directions, a second for the corners, and the accent for the center |
| **Actions** | Each part has its own. A corner that does nothing is dimmed |
| **Text** | Short words or arrows on the directions. The corners need none |
| **States** | Each part has its own pressed and unavailable states. See [States](README.md#states) |
| **Looks** | The same in both. *Voyager* has a more detailed one |

**Avoid**

- A pad for a choice that has no direction. Use a [selector strip](selector-strip.md).

**From:** LCARdS. The point about dimming follows [P1](../principles.md#p1-a-control-never-looks-like-a-readout).
