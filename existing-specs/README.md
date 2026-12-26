# Existing LCARS specifications and guides

A survey of the written guidance on LCARS design that could be found on 26 December 2026.
No source is a standalone, implementation-agnostic specification. Each is tied to a
platform, a toolkit or one author's apps, and each leaves out whole topics.

Every source has its own file with what it holds, what it lacks and what is worth
carrying over. The tables below compare them.

## How to read the tables

| Mark | Meaning |
|---|---|
| ● | Covered: rules or values a reader can apply |
| ◐ | Partly covered: mentioned, or covered only for that project's own parts |
| ○ | Missing |
| ? | Not known: the source could not be read |

A mark says whether a topic is covered, not whether the source is right about it.

## The sources

| Source | Author | Form | Tied to | License of the text | How it was read |
|---|---|---|---|---|---|
| [LCARS rulebook and app guide](lcars-rulebook-and-app-guide.md) | TeMPOraL | Rulebook with rule ids, a condensed guide, a pattern catalog | The author's own apps and panels | None stated | Repository |
| [LCARdS design guide](lcards-design-guide.md) | snootched | Two documentation pages | LCARdS cards for Home Assistant | MIT | Repository and website |
| [LCARS-ESP32 design guide](lcars-esp32-design-guide.md) | dorofino | One long guide | An ESP32 display engine | MIT | Repository |
| [LCARS Web Design](lcars-web-design.md) | Nishargo | An agent skill with reference files | HTML and CSS | MIT | Repository |
| [Modern LCARS](modern-lcars.md) | DarrellBest | A design-system document | A CSS package | MIT in the package file | Repository |
| [Supergraphic Panel](supergraphic-panel.md) | Bryce Watson | A written spec | One viewer app | None stated | Website |
| [Duotronic LCARS design docs](duotronic-lcars.md) | adejong5 | Four documentation pages | Duotronic LCARS dashboards | MIT | Repository |
| [HA-LCARS](ha-lcars.md) | th3jesta | A README and a theme file | Home Assistant's own screens | MIT | Repository |
| [LCARS SDK](lcars-sdk.md) | Aricwithana | A wiki | A JavaScript and CSS kit | Its own terms | Repository and wiki |
| [LCARS CSS framework](lcars-css-framework.md) | joernweissenborn | A demo and documentation page | A CSS framework | MIT | Repository |
| [lcars for R](lcars-for-r.md) | leonawicz | Package documentation | R Shiny | MIT | Repository |

Sources that are short, unread or lost are in [Minor and unread sources](minor-and-unread-sources.md).

## Master table: the look

| Source | Principles | Eras | Frame geometry | Grid and spacing | Colour values | Colour roles | Typography | Components | Screen layouts |
|---|---|---|---|---|---|---|---|---|---|
| LCARS rulebook and app guide | ● | ○ | ● | ◐ | ● | ● | ● | ◐ | ● |
| LCARdS design guide | ◐ | ● | ◐ | ● | ○ | ● | ◐ | ◐ | ● |
| LCARS-ESP32 design guide | ● | ● | ● | ● | ● | ● | ● | ● | ◐ |
| LCARS Web Design | ● | ● | ● | ◐ | ● | ● | ● | ● | ● |
| Modern LCARS | ● | ◐ | ◐ | ◐ | ● | ● | ● | ● | ● |
| Supergraphic Panel | ● | ○ | ◐ | ○ | ● | ● | ● | ● | ○ |
| Duotronic LCARS design docs | ◐ | ◐ | ◐ | ◐ | ◐ | ● | ○ | ● | ◐ |
| HA-LCARS | ○ | ● | ○ | ○ | ● | ● | ◐ | ◐ | ○ |
| LCARS SDK | ○ | ○ | ◐ | ○ | ◐ | ○ | ◐ | ● | ◐ |
| LCARS CSS framework | ○ | ○ | ◐ | ● | ◐ | ○ | ○ | ● | ○ |
| lcars for R | ○ | ● | ◐ | ○ | ● | ○ | ◐ | ◐ | ○ |

- **Principles:** stated reasons that the rules follow from.
- **Eras:** how the look differs between productions (TNG, Nemesis, Lower Decks, Picard).
- **Frame geometry:** elbows, bars and curves, with sizes or ratios.
- **Grid and spacing:** units, gaps, and how parts line up.
- **Colour values:** a palette with stated values.
- **Colour roles:** what each colour is for.
- **Typography:** typeface, case, sizes and placement.
- **Components:** a catalogue of parts and what each looks like.
- **Screen layouts:** whole-screen arrangements to start from.

## Master table: behaviour and use

| Source | Information design | Density | Motion | Alerts and states | Sound | Accessibility | Sizing by distance or device |
|---|---|---|---|---|---|---|---|
| LCARS rulebook and app guide | ● | ◐ | ◐ | ● | ○ | ◐ | ● |
| LCARdS design guide | ◐ | ● | ● | ● | ◐ | ◐ | ◐ |
| LCARS-ESP32 design guide | ○ | ○ | ● | ◐ | ● | ○ | ○ |
| LCARS Web Design | ○ | ○ | ● | ● | ● | ● | ◐ |
| Modern LCARS | ◐ | ◐ | ● | ◐ | ◐ | ◐ | ◐ |
| Supergraphic Panel | ○ | ○ | ● | ◐ | ○ | ● | ○ |
| Duotronic LCARS design docs | ● | ○ | ◐ | ● | ○ | ◐ | ◐ |
| HA-LCARS | ○ | ○ | ○ | ◐ | ◐ | ◐ | ○ |
| LCARS SDK | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| LCARS CSS framework | ○ | ○ | ○ | ○ | ◐ | ○ | ○ |
| lcars for R | ○ | ○ | ○ | ○ | ○ | ○ | ◐ |

- **Information design:** what goes where, how data is told from controls, how screens relate.
- **Density:** how much a screen should hold, with targets.
- **Motion:** what may move, how, and how much.
- **Alerts and states:** alert levels, alert modes, and the on, off and unavailable states.
- **Sound:** what sounds mean and when they play.
- **Accessibility:** contrast, colour vision, reduced motion, touch sizes.
- **Sizing by distance or device:** how sizes follow the screen and where it is read from.

## Master table: the document itself

| Source | Implementation-agnostic | Machine-readable tokens | Rule ids and standing | Conformance checklist | Sources cited | License for the text |
|---|---|---|---|---|---|---|
| LCARS rulebook and app guide | ◐ | ◐ | ● | ◐ | ● | ○ |
| LCARdS design guide | ○ | ◐ | ○ | ● | ● | ● |
| LCARS-ESP32 design guide | ◐ | ◐ | ○ | ○ | ● | ● |
| LCARS Web Design | ○ | ◐ | ○ | ● | ◐ | ● |
| Modern LCARS | ○ | ◐ | ○ | ○ | ○ | ◐ |
| Supergraphic Panel | ◐ | ◐ | ◐ | ◐ | ● | ○ |
| Duotronic LCARS design docs | ◐ | ◐ | ○ | ○ | ◐ | ● |
| HA-LCARS | ○ | ◐ | ○ | ○ | ◐ | ● |
| LCARS SDK | ○ | ○ | ○ | ○ | ◐ | ◐ |
| LCARS CSS framework | ○ | ○ | ○ | ○ | ○ | ● |
| lcars for R | ○ | ◐ | ○ | ○ | ◐ | ● |

- **Implementation-agnostic:** the rules can be followed without that project's code.
- **Machine-readable tokens:** values published as data. ◐ means in one toolkit's format, such as CSS variables.
- **Rule ids and standing:** each rule can be cited, and says whether it is settled.
- **Conformance checklist:** a list to check a screen against.
- **Sources cited:** the document says where its rules and numbers come from.

## What nobody covers

- **A neutral token format.** Every source that publishes values does so in its own toolkit's
  form. None uses the Design Tokens Community Group format.
- **Typography by measurement.** Sizes are given in pixels or rem for one typeface. No source
  defines text size by cap height, or says what to do when the face changes.
- **Abbreviation and fitting.** No source says how a label is shortened when it does not fit.
- **Conformance levels.** Two sources have a checklist. None says what a screen must do to
  claim it follows the spec, or separates required rules from recommended ones.
- **The whole picture in one place.** Era differences, information design and accessibility
  are each covered well somewhere, but never together. The rulebook has the strongest
  information design and no eras. LCARdS has eras and density and no palette. LCARS Web
  Design has accessibility and no information design.
- **Provenance of the numbers.** Only LCARdS says its figures were measured from reference
  screens, and it does not publish the method.
- **A license for the text.** Three of the most complete sources state none.

## Where the sources disagree

| Topic | Positions |
|---|---|
| Gaps | LCARdS: one gap size across a screen. Duotronic LCARS: three tokens. LCARS-ESP32: a table of spacings by context. |
| Decoration | The rulebook removes anything that carries no data. LCARdS treats numbers as texture and fills empty space with structure. |
| Easing | LCARS Web Design: motion snaps, with no easing. Modern LCARS: spring easing throughout. |
| Flatness | Most sources: flat colour, no gradients. Modern LCARS: glass, glow and gradients on purpose. |
| Elbow curves | LCARS Web Design: elliptical radii. LCARS-ESP32 and the rulebook: circular radii. |
| Typeface | Most use Antonio. HA-LCARS prefers Tungsten. Project RITOS uses Oswald. Modern LCARS uses three other faces. |
| Case | Most: capitals everywhere. Modern LCARS and the app guide allow mixed case for long text. |

## Adding a source

Add a file here with the same headings as the others, add a row to each table, and say in
the file how the source was read.
