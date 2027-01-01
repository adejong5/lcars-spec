# Vocabulary

The words this specification uses for the parts of an LCARS screen, and what other
projects call the same things. Every other chapter uses these terms and no others.

This specification uses American English spellings.

## How terms were chosen

1. A term that Duotronic LCARS and LCARdS both use is the term.
2. Where those two differ, one of them is chosen, and the choice is listed under
   [Where Duotronic LCARS and LCARdS differ](#where-duotronic-lcars-and-lcards-differ).
3. Where neither has a term, the most common one among the other sources is used.

A term names a thing on the screen, not a class, a card or a function. Names that belong
to one implementation, such as a project's own navigation blocks, stay in that project.

In the tables, a dash means no term for that thing was found in the source. The other
sources are LCARS-ESP32 (ESP32), LCARS Web Design (Web), the LCARS rulebook and app guide
(Rulebook), LCARS SDK (SDK), lcars for R (R), the LCARS CSS framework (CSS) and Modern
LCARS (Modern). Each is described in [`existing-specs/`](https://github.com/adejong5/lcars-spec/blob/main/existing-specs/README.md).

## The frame

| Term | How this spec uses it | Duotronic LCARS | LCARdS | HA-LCARS | Other sources |
|---|---|---|---|---|---|
| **Frame** | The fixed colored structure around a screen's content: elbows, bars and a sidebar | frame | frame | header, middle and footer cards | ESP32: standard frame. Web: frame. Rulebook: frame, chrome. R: box |
| **Elbow** | One 90° turn, where a horizontal bar meets a vertical one with a curved outer and inner corner | elbow | elbow | – | ESP32, Web, Rulebook, SDK, CSS, Modern: elbow |
| **Sweep** | One continuous band made of bars joined by one or more elbows | – | sweep | – | R: sweep |
| **Bar** | A straight band of the frame, horizontal unless said otherwise | bar | bar | header bar, footer bar | ESP32: top bar, bottom bar. Rulebook: header bar, footer bar, rail. SDK, CSS: bar. Modern: header bar |
| **Bar width** | The thickness of an elbow's vertical part, which is the sidebar's width | bar width | `bar_width` | `lcars_vertical` | ESP32: sidebar width. Web: column width. Rulebook: sidebar |
| **Bar height** | The thickness of an elbow's horizontal part | bar height | `bar_height` | `lcars_horizontal` | ESP32: top bar height, bottom bar height. Web: bar height. Rulebook: header, footer |
| **Outer curve** | The radius of an elbow's outside corner | outer curve | `outer_curve` | – | Web, Rulebook: outer radius. ESP32: elbow radius |
| **Inner curve** | The radius of an elbow's inside corner | inner curve | `inner_curve` | – | Web: inner radius |
| **Sidebar** | The vertical part of the frame, a column of blocks down one edge | sidebar | sidebar | side bar (`middle-left`) | ESP32, Rulebook, Modern: sidebar. Web: column. R: side panel |
| **Block** | One colored rectangle in a sidebar or a column | block | block | `button-small` | SDK, Rulebook: block. ESP32: segment. Web: column block. Modern: sidebar block |
| **Code** | The short number or letters set on a block or pill to identify it | the block's number | code (code block) | – | Rulebook: block number |
| **Segmented bar** | A bar split along its length into pieces of different color | bar row | segmented bar | – | – |
| **Segment** | One piece of a segmented bar | segment | segment | – | ESP32, Rulebook: segment |
| **Cap** | The rounded end of a bar or pill | end cap | cap | capped (`button-capped`) | ESP32: cap, pill cap. SDK: cap. Rulebook: end-cap |
| **Gap** | The black space between two neighboring parts | gap | gap | – | ESP32: gap. Web: gap. Rulebook: frame gap. Modern: seam |
| **Divider** | A thin black line that splits one colored part in two | divider | – | – | CSS: divider |
| **Content area** | The space inside the frame, where everything that is not frame goes | content | canvas | – | ESP32: content area |
| **Main display** | The largest part of the content area: a single display, or an even group of sliders, charts or pictures | – | main display | – | – |
| **Bezel** | A smaller frame of elbows around a group inside the content area | bezel | frame | a stack of `header-*`, `middle-*` and `footer-*` cards | Rulebook: thin-line frame |
| **Contained** | Said of a bezel that has a column on both its left and its right. A bezel can also have a column on the left only, on the right only, or on neither side | – | – | contained (`*-contained`), beside `*-left`, `*-right` and `*-open` | – |
| **Bracket** | A pair of facing elbows that hold content between them, open on the other two sides | bracket frame | bracket frame | – | Rulebook: bracket. R: bracket. CSS: bracket |

## The parts

| Term | How this spec uses it | Duotronic LCARS | LCARdS | HA-LCARS | Other sources |
|---|---|---|---|---|---|
| **Component** | A reusable part with a defined look and job | component | card | card | ESP32, R: widget. SDK: element. Web, Modern: component |
| **Pill** | A shape with both ends fully rounded | pill | pill, lozenge | lozenge (`button-lozenge`) | ESP32: pill button. Web, Rulebook, Modern: pill. R: pill. SDK: oval, round button |
| **Control** | A component that acts when pressed or moved | control | control | button | Rulebook: control, operable. Web: button |
| **Readout** | A component that shows a state and does nothing when pressed | read-only display, readout | readout, reading | – | Rulebook, Web: readout. ESP32: value and label, status row |
| **State** | What a thing is at the moment: on, off or unavailable, another word such as open or charging, or a number such as a temperature | state | state | – | – |
| **Text bar** | A bar that carries a section's title | text bar | header bar with a title | header card with a heading | Web: title bar. SDK: title. R: header |
| **Banner** | The title of the whole screen | banner | header text | header text | Web: title |
| **Name** | The text that says what a component is | name | name | – | Rulebook: label |
| **Label** | The secondary text on a component: its state, value or code | label | label | – | – |
| **Data cascade** | Columns of changing numbers used as texture or as readings | data cascade | number cascade | – | ESP32: data cascade |

## Color

| Term | How this spec uses it | Duotronic LCARS | LCARdS | HA-LCARS | Other sources |
|---|---|---|---|---|---|
| **Palette** | The full set of named colors, each with a fixed value | palette | palette | – | ESP32, Web, Rulebook, R: palette |
| **Role** | A job a color does on a screen, such as the frame, text, the accent or an alert | role | role | `lcars-ui-*` and `lcars-card-*` variables | ESP32: color role. Rulebook: meaning |
| **Theme** | An assignment of palette colors to roles | theme | theme | theme | ESP32, SDK, R: theme |
| **Look** | The style of one production era, covering proportions and density as well as color | – | look | – | ESP32: series. Web: era |
| **Level colors** | The colors that grade a value as low, medium or high. They belong to the theme, except in a range of colors on a slider or gauge | level colors | – | – | Rulebook: alert colors |
| **State colors** | The colors that show whether a thing is on, off or unavailable. They belong to the theme. Other states need no color of their own | toggle colors | state colors | – | – |

## Screens

| Term | How this spec uses it | Duotronic LCARS | LCARdS | HA-LCARS | Other sources |
|---|---|---|---|---|---|
| **Console** | One physical display and where it is | console | – | – | Rulebook: display, panel |
| **Screen** | One full view shown on a console at a time | page | screen | view | ESP32, Rulebook: screen |
| **Section** | A titled group of components inside the content area | section | section | – | Rulebook: section |
| **Layout** | A whole-screen arrangement of frame and content area | layout | screen archetype | – | Web, Modern: layout pattern |
| **Pattern** | A reusable arrangement of components that fills part of a screen | pattern | pattern | – | Rulebook: pattern |

## Behavior

| Term | How this spec uses it | Duotronic LCARS | LCARdS | HA-LCARS | Other sources |
|---|---|---|---|---|---|
| **Alert mode** | A state of the whole screen, such as red alert, that recolors it | alert mode | alert mode | red alert theme | Web: alert mode, red alert |
| **Blink** | Repeated dimming to a reduced opacity, usually 0–40%, by a fade or a hard switch, at around 0.4–1 Hz | blink | blink | – | Web: blink, as a hard on and off. ESP32: blinking indicator |
| **Strobe** | Repeated dimming to a reduced opacity, usually 0%, at around 5–10 Hz. Used on small parts only, never on a whole screen or a large red area | strobe | strobe | – | – |
| **Pulse** | Repeated increase in brightness, optionally with a very small increase in size, at around 0.4–1 Hz | pulse | pulse | – | – |

## Where Duotronic LCARS and LCARdS differ

| Thing | Term chosen | From | The other term | Why |
|---|---|---|---|---|
| A bar split into colored pieces | Segmented bar | LCARdS | bar row | Both projects already call the pieces segments |
| The rounded end of a bar | Cap | LCARdS | end cap | Shorter, and "endcap" names a different, slanted part in LCARS SDK |
| One full view | Screen | LCARdS | page | A page is a web idea, and this spec is not tied to the web |
| A frame around a group | Bezel | Duotronic LCARS | frame | Keeps "frame" for the screen's own frame |
| Columns of changing numbers | Data cascade | Duotronic LCARS | number cascade | LCARS-ESP32 uses the same term |
| A bar with a section's title | Text bar | Duotronic LCARS | header bar with a title | One term in place of a description |
| The screen's title | Banner | Duotronic LCARS | header text | One term in place of a description |
| A whole-screen arrangement | Layout | Duotronic LCARS | screen archetype | The plainer word, also used by two other sources |
| A reusable part | Component | Duotronic LCARS | card | A card is a Home Assistant idea |
| The space inside the frame | Content area | Duotronic LCARS | canvas | LCARS-ESP32 uses the same term |

## Words this spec does not use

| Word | Use instead | Why |
|---|---|---|
| lozenge, bullet, barrel, oval | pill, or a pill with one flat end | They name shapes of one project's buttons |
| card, widget, element | component | Each belongs to one toolkit |
| page, view, dashboard | screen | Each belongs to one platform |
| column | sidebar, or a column of blocks | "Column" alone does not say whether it is frame or content |
| chrome | frame | |
| panel | console for the device, section for a group | Sources use it for both |
| radius | outer curve, inner curve | Says which corner |
| header, footer | upper bar, lower bar | Says where it is without implying a web page |

## Settled questions

| Question | Answer | Why |
|---|---|---|
| Are a sweep and an elbow the same thing? | No. A sweep is the whole band, and an elbow is one turn in it | LCARdS's display sweep runs along the top, down the side and back along the bottom, so one sweep can hold two elbows |
| Do name and label match LCARdS's fields? | Name does. LCARdS splits the secondary text into two fields, `state` and `label`, and both are labels here | LCARdS's `label` holds a code by default, and a code is already one of the things a label can carry |
| Does one term cover level colors and state colors? | No. Each has its own term | Level colors grade a value as low, medium or high. State colors show on, off or unavailable |
| Upper and lower, or top and bottom? | Upper and lower, for a frame's bars and elbows | Duotronic LCARS uses them. Its two elbows can sit one above the other near the top of a screen, where "bottom" would mislead |
