# Color

Which color does which job, how state and alerts are shown, and which colors text can be read in.
The values themselves are in [`themes/`](../themes/README.md). The words palette, role, theme,
level colors and state colors are defined in the [vocabulary](vocabulary.md#color). How to read a
rule is in [Conventions](conventions.md).

Three rules elsewhere come first. The background is black
([L1](principles.md#l1-the-background-is-black)), colors come from the theme's palette
([L7](principles.md#l7-colors-come-from-one-named-palette)), and color is given by role
([P3](principles.md#p3-color-is-assigned-by-role)).

## Roles

### C1. A theme fills these roles

A theme must give a color to each role below.

| Role | Used for |
|---|---|
| **Frame** | The elbows and the bars that leave them |
| **Second frame colors** | Sidebar blocks, bar segments and bezels. One to four colors |
| **Accent** | What is on, selected or in need of attention |
| **Data** | Readings, gauges, traces and the lines of a schematic |
| **Text** | Words and numbers on black |
| **On, off, unavailable** | The state of a control or an indicator |
| **Low, medium, high** | The levels of a graded value |
| **Alert** | The whole screen during an alert |

- **Why:** a part that asks for a role, not a color, still works when the theme changes.
- **From:** LCARdS, HA-LCARS, ESP32 and Duotronic. Each has these roles under its own names.
- **Standing:** Adopted, as a combination of the four.

### C2. The accent is rare

The accent should mark only what is on, selected or in need of attention. On a *Picard* screen it
should cover about a tenth of the area. A classic screen may carry more.

- **Why:** the accent stands out because the rest does not use it.
- **From:** LCARdS. Duotronic and HA-LCARS also give it to what is on or selected.
- **Standing:** Adopted.

### C3. Data stands apart from the frame

Readings should be in a color of a different family from the frame. With a warm frame they should
be blue. No color family has a fixed meaning beyond that, and each theme chooses its own.

- **Why:** the eye can then separate what is measured from what holds it.
- **From:** ESP32 and Web for blue data on a warm frame. LCARdS, which picks data colors to read
  against the frame.
- **Standing:** Adopted. For frames that are not warm it is this specification's own. That each
  theme chooses was a [settled conflict](#settled-conflicts).

## State and level

### C4. On, off and unavailable look different

A thing that is on should take the accent. One that is off should take a dimmer color of the frame.
One that is unavailable should be darker still, and must not look the same as off.

- **Why:** a sensor that has failed is not a sensor that reads off.
- **From:** Duotronic and LCARdS.
- **Standing:** Adopted.

### C5. Parts that show a state take its color

A part tied to a real state must take that state's color, by the same rule on every screen. Other
parts may mix the second frame colors freely.

- **Why:** most of the classic look comes from mixed colors. They are safe where they mean nothing,
  and misleading where they seem to.
- **From:** LCARdS.
- **Standing:** Adopted. LCARdS recommends it and allows other choices, so the *must* is this
  specification's own.

### C6. Levels read as low, medium and high at a glance

A graded value should have three colors, for low, medium and high. Each theme may choose its own. A
reader should see at once which one is low and which is high, without a key. Two orders do this:

- **From cool to hot,** such as blue, yellow and red.
- **From dark to light,** such as a dark, a middle and a light shade of one color. The dark one should
  still stand out from the empty part of the gauge.

Three colors with no clear order do not. The colors must change in flat steps, as separate blocks, and
not blend into each other.

**A slider or gauge may use a range of colors instead,** from the color of its low value to the color of its
high one. A pill slider may take dozens of shades, such as from green to red. These colors need not come
from the theme. The range still changes in flat steps, one color to each pill or block.

A theme that sets no level colors can use Duotronic's: `ice` (`#99CCFF`), `gold` (`#FFAA00`) and `mars`
(`#FF2200`).

- **Why:** the order carries the meaning. A reader who has never seen the screen can still tell a high
  reading from a low one.
- **From:** Duotronic for the order from cool to hot. Web for the flat steps. ESP32 marks good, warning
  and error the same way, with blue, gold and red. The order from dark to light, and
  the range of colors, are the maintainer's.
- **Standing:** Adopted. Whether every theme shares the same three colors, and whether a gauge may
  blend, were [settled conflicts](#settled-conflicts).
- **Shown in:** [`tng-encounter-at-farpoint-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/tng-encounter-at-farpoint-1.md), whose
  level bars step from a dark violet to a bright yellow, and whose map goes from dark blue through
  violet to yellow.

### C7. On a readout, color is never the only sign

A state or a level on a readout must also be shown by a word, a number, a shape or a place. A control
shows its state without text ([B2](components/README.md#showing-the-state)). Gold beside
red-orange and pale blue beside lilac are the pairs most easily confused.

- **Why:** many people cannot tell some of these colors apart, and a screen may be seen in poor
  light.
- **From:** Web. The maintainer for the exception.
- **Standing:** Adopted.

## Text and contrast

### C8. Usable controls have a contrast of at least 4.5 to 1

The text of a control that is active and can be used must have a contrast of at least 4.5:1 with what
is behind it. Other text should have it too. On a color, use black or white, whichever is higher. One
of the two always passes.

- **Why:** a label that blends into its block cannot be read across a room.
- **From:** Duotronic for the limit and for choosing between black and white. The limit is also
  [WCAG 2.2's](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). The
  maintainer for where it is a *must*.
- **Standing:** Adopted. ESP32 puts white on its red alert bars, at 3.8:1 on the brighter of its
  two reds. Black gives 5.5:1 there.

The theme files give each color's contrast with black. One number serves both ways round, for black
text on the color and for text in that color on black. These colors fall short, so a control
in one of them needs white text, and they should not be used for text on black:

| Theme | Colors that need white text |
|---|---|
| TNG 2357 | `eggplant`, `mariner`, `bahama-blue` |
| TNG 2375 | `indigo`, `cosmic`, `medium-carmine` |
| TNG 2379 | `dodger-soft`, `near-blue`, `navy-blue`, `rust`, `tamarillo` |
| Classic | `brown` (TheLCARS.com), `dirty-mauve` (TheLCARS.com), `gray` (Duotronic), `red` (Duotronic) |
| Nemesis Blue | `cardinal`, `evening`, `galaxy-gray`, `leather`, `midnight`, `red-brown` |
| Lower Decks PADD | `night-cloud`, `night-rain` |
| Picard | `dark-blue`, `dark-gray`, `medium-dark-blue`, `medium-dark-gray` |
| Voyager | `rust`, `smoke` |

## Alerts

### C9. An alert recolors the whole theme

During an alert, the frame, the second frame colors, the accent and the data colors should all move
to the alert's color, as [C10](#c10-there-are-five-alerts) describes. They should stay different
shades, so that the parts can still be told apart. Level colors shift too, so a gauge depends on
[C7](#c7-on-a-readout-color-is-never-the-only-sign) during an alert. Controls that can be used must still meet
[C8](#c8-usable-controls-have-a-contrast-of-at-least-45-to-1).

- **Why:** the alert has to be seen from anywhere in the room, whichever part of the screen is in
  view.
- **From:** LCARdS, whose method Duotronic uses. ESP32's red alert theme. HA-LCARS's alert themes.
- **Standing:** Adopted. How much changes was a [settled conflict](#settled-conflicts).
- **Differs in:** [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), a screen that keeps its colors during
  a red alert. Other screens on the same ship turn all red.

### C10. There are five alerts

A design must have all five alerts below, and a normal state to return to.

| Alert | What the colors do |
|---|---|
| **Red** | Move toward red, stronger and slightly darker |
| **Yellow** | Move toward amber, stronger |
| **Blue** | Move toward deep blue, stronger |
| **Gray** | Lose all color |
| **Black** | Lose all color and become much darker, with more contrast so that text can still be read |

- **Why:** a viewer who learns the alerts on one screen can read them on any other.
- **From:** LCARdS, which Duotronic follows. LCARdS calls the normal state green alert.
- **Standing:** Adopted. The number of alerts was a [settled conflict](#settled-conflicts).

## Roles in each theme

The names are those in each theme's file. Colors are listed from most used to least.

| Theme | Frame | Second frame colors | Accent | Data | Text | From |
|---|---|---|---|---|---|---|
| [TNG 2357](../themes/tng-2357.md) | `golden-tanoi` | `tanoi`, `neon-carrot`, `lilac` | `pale-canary` | `anakiwa` | `neon-carrot` | This specification |
| [TNG 2369](../themes/tng-2369.md) | `golden-tanoi` | `orange-peel`, `lilac`, `hopbush` | `atomic-tangerine` | `melrose` | `atomic-tangerine` | Web, except the data color |
| [TNG 2375](../themes/tng-2375.md) | `sandy-brown` | `bourbon`, `lavender-purple`, `medium-carmine` | `red-damask` | `danub` | `sandy-brown` | This specification |
| [TNG 2379](../themes/tng-2379.md) | `dodger-pale` | `dodger-soft`, `rust` | `husk` | `periwinkle` | `periwinkle` | This specification |
| [Classic](../themes/classic.md#duotronic-lcars) | `bluey`, `red` | `butterscotch`, `orange`, `african-violet` | `gold` | `ice` | `african-violet` | Duotronic |
| [Nemesis Blue](../themes/nemesis-blue.md) | `evening` | `cool`, `honey`, `galaxy-gray` | `tangerine` | `cool` | `cool` | Duotronic |
| [Lower Decks](../themes/lower-decks.md) | `october-sunset` | `orange`, `harvestgold`, `honey` | `harvestgold` | `butter` | `daybreak` | Duotronic |
| [Lower Decks PADD](../themes/lower-decks-padd.md) | `alpha-blue` | `beta-blue`, `night-rain`, `arctic-ice` | `radioactive` | `arctic-ice` | `beta-blue` | Duotronic, to the nearest name |
| [Picard](../themes/picard.md) | `light-gray` | `primary-gray`, `medium-dark-gray`, `dark-gray` | `orange-red` | `blue` | `light-gray` | HA-LCARS and LCARdS, to the nearest name |
| [Voyager](../themes/voyager.md) | `science-blue` | `sky`, `silver`, `command-gold` | `autumn-leaves` | `frost` | `sky` | This specification |

No application assigns the colors in the rows from this specification, so they follow the
rules above and each production's colors in [Looks](looks.md#color-by-production). In Classic, the
upper elbow is `bluey` and the lower one `red`. Nemesis Blue, Lower Decks and the PADD theme do not
follow [C3](#c3-data-stands-apart-from-the-frame): their data stays in the frame's family, and is
set apart by lightness.

## Where the values come from

The four TNG themes come from trekcolors, which is MIT licensed. The others come from TheLCARS.com,
apart from Duotronic's own table in Classic. No independent source was found for those: HA-LCARS,
ESP32 and Web all credit the same page. The values stay, with their credit.

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| What a color family means | ESP32 fixes it by job: warm for the frame, blue for data, purple for the accent. Web fixes it by department, such as gold for command and blue for science. LCARdS, HA-LCARS and Duotronic let each theme choose | Each theme chooses (C3) |
| What an alert recolors | LCARdS, Duotronic and ESP32 change every color. HA-LCARS keeps some parts silver. Web changes the golds and the pale blue, and leaves the rest | Every color shifts (C9) |
| Which alerts there are | LCARdS and Duotronic have red, yellow, blue, gray and black. HA-LCARS has red, yellow and blue. ESP32 and Web have only red | All five (C10) |
| Level colors | Duotronic's guide fixes one set for every theme, but three of its own themes change them | Each theme may choose, if the order is clear at a glance. A slider or gauge may use a range of colors from outside the theme (C6) |
| Graded gauges | Duotronic's pill gauge blends its fill from low to high. Web forbids gradients everywhere | Flat steps, with no blend (C6) |
