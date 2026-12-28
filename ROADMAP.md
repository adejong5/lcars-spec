# Roadmap

What is needed to turn this repository from a survey and a vocabulary into a complete
specification. The work is split into nine
[milestones](https://github.com/adejong5/lcars-spec/milestones), one for each numbered part below.
This file says what each piece of work is. Each milestone has an issue whose checklist tracks what
is done. Nothing here has a date. The order is set by what depends on what.

## Where things stand

| Part | State on 27 December 2026 | Main gap |
|---|---|---|
| Survey | Eleven sources compared | None was found to publish the images it relied on |
| Vocabulary | Draft, five open questions | The questions |
| [Themes](themes/README.md) | Ten themes, 138 listed colors, 125 distinct values | No color matched to a source image |
| Source images | [Library](library/README.md) set up, empty | Every still and clip |
| Motion | Blink, strobe and pulse defined by property, depth and rate | No timing taken from a show |
| Layouts | The word is defined | No layout described |
| Typography | Drafted in [dlcars issue 132](https://github.com/adejong5/dlcars/issues/132) | Eight open questions, not moved here |
| Everything else | Not started | |

## Order of work

```text
1 Ground rules ──┬── 2 Source images ──┬── 3 Colors
                 │                     ├── 4 Motion (needs video, not stills)
                 │                     └── confirms 5, 6 and 7
                 └── 5 Measures ── 6 Components and patterns ── 7 Layouts ── 8 Use
                                                                             │
                                                    9 Tokens and conformance ┘
```

Source images hold up the colors and the motion data. They do not hold up the rest: parts
5 to 8 can be drafted from the surveyed guides, marked **proposed**, and raised to
**observed** when an image backs them.

## 1. Ground rules

Settled first, because every later chapter uses them. Produces `spec/conventions.md`.

- **1.1 Rule ids and standing.** Each rule gets an id, a reason and a mark: *proposed*
  (drafted, or taken from another guide), *observed* (seen in a cited source) or *adopted*
  (this spec requires it). Must, should and may have fixed meanings.
- **1.2 Grades of evidence.** Fan work must never pass for the show:

  | Grade | Evidence | Good for |
  |---|---|---|
  | A | A frame or clip from an episode or film | What was seen: color as shown, layout, motion |
  | B | A surviving production panel, or production art | Shapes, proportions, text. Color only if the lighting is known |
  | C | Licensed print, such as the *Technical Manual* | Layout and naming |
  | D | A fan recreation or fan palette | Leads to check, never proof |

- **1.3 Principles.** The few reasons that outrank rules, and what must be present for a
  screen to read as LCARS at all. Produces `spec/principles.md`.
- **1.4 Close the vocabulary's open questions:** sweep and elbow, name and label, level
  colors, blink transition, upper and lower.

**Done when** a new rule can be written, cited and argued with using only this chapter.

## 2. Source images

The largest gap. No surveyed source was found to publish the images behind its rules.

- **2.1 One library for all evidence.** [`library/README.md`](library/README.md) lists every
  still and clip and says how to capture them. Colors, components, motion and layouts all
  cite it. Move the contents of `themes/source-images.md` into it.
- **2.2 Find the images.** Work through the coverage table until each cell has at least
  two images from different episodes, or a note that none was found.

  | Look | Colors | Components | Patterns | Whole layouts | Alert state | Motion (clip) |
  |---|---|---|---|---|---|---|
  | TNG | 0 | 0 | 0 | 0 | 0 | 0 |
  | DS9 | 0 | 0 | 0 | 0 | 0 | 0 |
  | Voyager | 0 | 0 | 0 | 0 | 0 | 0 |
  | Films, *Generations* to *Nemesis* | 0 | 0 | 0 | 0 | 0 | 0 |
  | Lower Decks | 0 | 0 | 0 | 0 | 0 | 0 |
  | Picard | 0 | 0 | 0 | 0 | 0 | 0 |

- **2.3 Describe each image in words:** what is on screen, using the vocabulary, so that a
  reader without the image can follow the citation.

**What makes a good image:** the display fills much of the frame, is seen square on, is in
focus, and is not washed out by set light. One such image is worth more than ten wide shots.

Andrew DeJong captures the stills and clips. The leads below help to find the right episode and
moment.

**Where to look**

| Lead | Use | Limits |
|---|---|---|
| The show on disc | The best source for stills, and the only sound one for motion | Lighting, film and player all shift the color |
| [TrekCore galleries](https://blog.trekcore.com/?p=71373) | Finding the right episode and moment | Blu-ray captures for TNG and the films. DS9 and Voyager have no Blu-ray, and TrekCore says its older captures of them, from PAL DVDs, have color problems. It asks visitors not to bulk download |
| [Okudagrams, part 5](https://wrathofdhanprops.blogspot.com/2018/08/okudagrams-part-5-up-close-and-personal.html) | A panel its owner says is an original *Enterprise*-D Ops panel, compared with stills from "The Inner Light" and "Cause and Effect" | Provenance is the owner's word. No measurements |
| Auction listings, such as [Heritage's Operations and communications panels](https://entertainment.ha.com/itm/movie-tv-memorabilia/props/lcars-operations-and-communications-panels-2-from-the-star-trek-franchise-paramount-ca-1980s-90s-/a/7278-89306.s) | Flat, close photographs of production panels | Listing not opened yet. Color depends on the photograph |
| [Memory Alpha](https://memory-alpha.fandom.com/wiki/Library_Computer_Access_and_Retrieval_System) | Captioned stills, already listed as images to check | Only the captions have been read |
| [lcars.org.uk](http://www.lcars.org.uk/) | A guide to which displays exist and how they move | Grade D. No license found, so link and describe only |

**Done when** the coverage table has no zero without a note.

## 3. Colors

- **3.1 Match the 138 listed colors.** Follow the method in
  [the themes' README](themes/README.md#adding-a-sighting). Start with one well-lit frame
  per theme, since a single frame can settle several colors. Colors that share a value
  share the search, so there are 125 values to look for.
- **3.2 Allow "Not found".** The palettes come from fan projects, so some colors may never
  have been on screen. Three answers are needed: a sighting, "Not found" with where was
  searched, and "Unsourced" for not yet searched.
- **3.3 Say what counts as a match.** Matches will be likely, never exact. Set how far a
  measured color may sit from the listed one, as an OKLCH distance, and give each match a
  confidence. The same panel can read
  [blue in one episode and purple in another](https://wrathofdhanprops.blogspot.com/2018/08/okudagrams-part-5-up-close-and-personal.html),
  because lighting, film stock and smoked plexiglass all change it. Differences between
  colors in one frame are safer evidence than any one value.
- **3.4 Fill the missing palettes.** First Contact, *Nemesis*, red alert and Cardassian
  exist in trekcolors as values without names. No theme is named for DS9.
- **3.5 Assign roles.** Which color does which job in each theme: frame, text, accent,
  data, level and alert. Produces `spec/color.md`.
- **3.6 Contrast table** for text on black and black on each color.

**Done when** no color reads "Unsourced".

## 4. Motion

Produces `spec/motion.md`, from clips listed in the [library](library/README.md#clips). Stills cannot supply this data.

- **4.1 Collect clips.** For each: series, episode, start time, length, frame rate and what
  moves. At least three clips of each kind of motion, from different episodes.
- **4.2 Measure them.** One row per moving part:

  | Column | What it holds |
  |---|---|
  | Kind | Blink, strobe, pulse, or one of the others in 4.3 |
  | Rate | Hz, over as many cycles as the clip allows |
  | Lit and dim time | In frames and in ms |
  | Depth | (dim − black) ÷ (lit − black), in the encoded pixel values, as an equivalent opacity |
  | Transition | Hard cut or fade, and the fade's length |
  | Color change | Whether hue moves as well as brightness |
  | Extent | Share of the screen that moves, and how neighbors are offset |
  | Made by | Set lighting, monitor playback or post-production, where known |

- **4.3 Name the other motions.** Candidates to look for: data cascade ticking, chase along a
  bar or dot row, scan line or sweep, reveal on opening a screen, bar and graph movement,
  and the red alert display.
- **4.4 Test the definitions.** The vocabulary's blink, strobe and pulse are working
  definitions. Compare them with the measurements, and with the implementations below.
- **4.5 Motion budget.** How much of a screen may move at once. LCARdS suggests about one
  twentieth.
- **4.6 Flash safety.** See below. Also what happens when a viewer asks for reduced motion.

**What implementations do today,** as a starting point and not as evidence:

| Motion | Vocabulary | LCARdS presets, as Duotronic LCARS draws them | Duotronic LCARS's own classes |
|---|---|---|---|
| Blink | To 0–40%, 0.5–1 Hz | To 30%, fade, 0.42 Hz | To 0%, hard cut, 0.29, 0.5 or 1 Hz |
| Strobe | Usually to 0%, 5–10 Hz | To 0%, fade, 5 Hz | None |
| Pulse | Brighter, slight growth optional, 0.5–1 Hz | To 140% brightness and 115% size, 0.42 Hz | *Dims* to 55% brightness, 0.33, 0.5 or 1 Hz |

**Limits of the method.** At 24 frames a second a 10 Hz strobe has about two frames a cycle, so
its rate can be read but not its depth or its lit time. Panels were also animated in different
ways. Michael Okuda says [on-set screens ran computer animation on real monitors](https://trektoday.com/interviews/okuda_qa.shtml),
while one prop maker says [much TNG and DS9 animation was added in post-production](https://wrathofdhanprops.blogspot.com/2018/06/okudagrams-part-ii-creating-24th.html).
A monitor's own scan rate must not be mistaken for a blink.

**Flash safety.** A 5–10 Hz strobe is above the limit of three flashes in any one second in
[WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html),
unless the flashing area stays small: under a quarter of any 10° of the visual field.
Saturated red has a test of its own, which matters for red alert. Proposed rule: strobe small
parts only, never a whole screen or a large red area.

**Done when** each defined motion has a rate, depth and transition backed by three clips, or
is marked as this spec's own invention.

## 5. Measures

The numbers that components and layouts are built from. Can start now.

- **5.1 Frame geometry,** `spec/geometry.md`. Elbow anatomy with named parts, bar width to
  bar height, outer to inner curve, circular or elliptical curves, caps, and the smallest
  thickness by display size. All as ratios.
- **5.2 Grid and spacing.** The unit, the gaps, and what lines up with what. Settle one gap
  size (LCARdS) against three (Duotronic LCARS).
- **5.3 Typography,** `spec/typography.md`. Move the draft from dlcars issue 132, taking out
  what belongs to one implementation, and answer its open questions. Sizes stay by cap height
  and baseline.
- **5.4 Size by viewing distance.** A legibility limit from distance and visual angle.
- **5.5 Looks,** `spec/looks.md`. One profile per era: frame thickness, colors at once, title
  scale, share of black. A theme changes color only, and a look changes these too.

**Done when** the standard frame can be drawn at any size from the text alone.

## 6. Components and patterns

Produces `spec/components/` and `spec/patterns/`, one file each.

- **6.1 Entry template:** job, anatomy drawing, sizes as ratios, states, color roles, text
  placement, motion, variations by look, sightings, and common mistakes.
- **6.2 Frame parts:** elbow, sweep, bar, segmented bar, sidebar and block, cap, bezel, bracket.
- **6.3 Controls:** pill, button, toggle, slider, direction pad, selector strip. Each with its
  idle, pressed, on, off and unavailable states.
- **6.4 Readouts:** text bar, banner, readout row, number table, data cascade, level meter,
  gauge, bar chart, trace, dot matrix, map with reticle, schematic with leader lines.
- **6.5 Patterns:** code-block column, facing sweeps, split header, pill grid, stacked traces
  in trays, gauge bank, readings table, number cascade as filler.

**Done when** every component named in the vocabulary has an entry with a drawing and at least
one sighting, or says that it has none.

## 7. Layouts

Produces `spec/layouts/`, one file each, and an index that says which to choose.

- **7.1 Entry template.** Each layout gets:
  - the question it answers, when to use it and when not to
  - a labeled drawing of its regions, with proportions
  - which regions are required, which may be dropped, and what goes in each
  - where navigation, the banner and the main display sit
  - how it changes by look, and on a wide, square or tall screen
  - sightings of it in the shows
  - two examples: one after a screen in a show, one for an everyday use
- **7.2 Write the layouts.** The candidates come from LCARdS's screen archetypes and Duotronic
  LCARS's two layouts. Some may merge once they are drawn side by side.

  | Layout | Good for | From | Order |
  |---|---|---|---|
  | Standard, or sweep console | A control panel with a sidebar | Both | First |
  | Bracket screen | A readout or document | LCARdS | First |
  | Display with side columns | One main system with controls round it | LCARdS | First |
  | Master systems display | A whole ship or building as a schematic | LCARdS | First |
  | PADD, or portrait panel | A handheld or upright screen | Both | First |
  | Display over controls | A wide display above a control deck | LCARdS | Second |
  | Data screen | One large scan, map or chart | LCARdS | Second |
  | List | Rosters, schedules, logs | LCARdS | Second |
  | Wings | Two halves around a shared center | LCARdS | Second |
  | Tile wall | Many similar things at once | LCARdS | Second |
  | Switchable display | Several systems, one at a time | LCARdS | Second |

- **7.3 Look for layouts nobody lists.** Check the source images for arrangements that fit none
  of these.

**Done when** each layout can be rebuilt from its entry without seeing the original.

## 8. Use

How a working screen behaves, apart from how it looks.

- **8.1 Information design,** `spec/information.md`. What goes where, telling readings from
  controls, choosing a component for a kind of data, and whether decorative numbers are
  allowed. The rulebook and LCARdS disagree on the last.
- **8.2 Density.** Parts per screen, share of black and largest empty region, by look.
- **8.3 Alerts and states,** `spec/alerts.md`. Alert levels, what an alert mode changes, and how
  on, off, unavailable and stale look.
- **8.4 Interaction.** Press feedback, confirming a dangerous action, moving between screens,
  and keyboard and screen reader use.
- **8.5 Accessibility,** `spec/accessibility.md`. Contrast, color vision, touch size, reduced
  motion and flash safety in one place.
- **8.6 Sound,** `spec/sound.md`. What sounds mean and when they play. The recordings are
  copyrighted, so describe pitch, length and pattern, and cite the scene.

**Done when** each file above exists and every rule in it has an id, a reason and a mark.

## 9. Tokens and conformance

- **9.1 Tokens,** `tokens/`. Colors, sizes, gaps and timings in the
  [Design Tokens format](https://www.designtokens.org/tr/2025.10/). The tables in the text
  are generated from them, so the two cannot differ.
- **9.2 Conformance levels and a checklist.** What a screen must do to claim it follows the
  spec, apart from what is recommended.
- **9.3 Original drawings.** SVG figures drawn for this spec, for every component and layout.
  They stand in for the show images that cannot be included.
- **9.4 A worked example,** taken from a question to a finished screen, using only the spec.
- **9.5 Decision records** for each point in the survey's
  [Where the sources disagree](existing-specs/README.md#where-the-sources-disagree).
- **9.6 Permissions.** Get the rulebook's license answered, and check the terms of
  TheLCARS.com, whose colors six theme files use.
- **9.7 Contributing guide:** how an outsider submits a sighting, a measurement or a rule.

**Done when** a screen can be checked against the spec with the checklist alone.

## What to do first

1. Agree the grades of evidence and the library's columns (1.2, 2.1). They are small, and all evidence
   needs them.
2. Run one trial from end to end: a single clear TNG frame, taken through the library, a few
   color matches, one component and one layout. It tests the templates before they are filled in
   many times.
3. Then run two tracks side by side: images, colors and motion on one, measures, components and
   layouts on the other.

## Open questions

- [ ] **Where do the captured files live?** The library describes and cites them. The images are
      copyrighted, so keeping them out of this repository is proposed.
- [ ] **Which productions count?** Proposed: TNG, DS9, Voyager, the films from *Generations* to
      *Nemesis*, Lower Decks and Picard. Discovery, Strange New Worlds, Enterprise and the original
      series use other designs and would be left out.
- [ ] **Is the spec a record or a guide?** Where the shows and good practice differ, such as
      decorative numbers and strobes, does the spec follow the show? Proposed: record what was seen,
      and let the rules differ from it with a stated reason.
