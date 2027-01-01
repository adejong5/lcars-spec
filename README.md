# lcars-spec

An unofficial, implementation-agnostic specification of the LCARS design language

> [!NOTE]
> This specification is an incomplete work in progress.

## What this is

A written specification of the LCARS look and of how to design working screens in it,
stated so that any implementation can follow it: a web stylesheet, a native app, an
embedded display or a printed panel. It says what a thing is and how it is measured,
not how one toolkit draws it.

It exists because the guidance available today is spread across projects, and each
piece is tied to one platform or one author's app. The survey in
[`existing-specs/`](existing-specs/README.md) records what each of them covers and
what none of them does.

## Status

Every chapter has a first draft. [Conformance](spec/conformance.md) lists what a screen must do, and
[the worked example](spec/example.md) shows the rules in use. To help, see
[Contributing](CONTRIBUTING.md). What is still needed is tracked in the [milestones](https://github.com/adejong5/lcars-spec/milestones).

| Part | State |
|---|---|
| [Survey of existing specifications](existing-specs/README.md) | First pass, 26 December 2026 |
| [Conventions](spec/conventions.md) | Draft. How rules are written and where they come from |
| [Principles](spec/principles.md) | Draft. Thirteen ground rules |
| [Geometry](spec/geometry.md) | Draft. Elbows, bars and caps, as ratios |
| [Spacing](spec/spacing.md) | Draft. Gaps and alignment |
| [Typography](spec/typography.md) | Draft. Typeface, size and placement of text |
| [Looks](spec/looks.md) | Draft. Classic and *Picard* screens, and how dense a screen is |
| [Color](spec/color.md) | Draft. Roles, states, contrast and alerts, and the roles in each theme |
| [Motion](spec/motion.md) | Draft. Blinks, opening a screen, alerts and flash safety |
| [Components](spec/components/README.md) | Draft. Seven frame parts, five controls and thirteen readouts, with drawings |
| [Patterns](spec/patterns/README.md) | Draft. Eight arrangements of components, with drawings |
| [Layouts](spec/layouts/README.md) | Draft. Eleven whole screens, with drawings and a guide to which to choose |
| [Information](spec/information.md) | Draft. What goes on a screen, which part to choose, and how full it is |
| [Alerts and states](spec/alerts.md) | Draft. When to raise an alert, and how to show what is not known |
| [Interaction](spec/interaction.md) | Draft. Presses, dangerous actions and moving between screens |
| [Accessibility](spec/accessibility.md) | Draft. Four requirements, and every limit in one table |
| [Sound](spec/sound.md) | Draft. What sounds mean and when they play |
| [Conformance](spec/conformance.md) | Draft. Two levels, each with a checklist, and a match percentage |
| [Badge](badge/README.md) | First version. Shows in a project's readme how well it matches this specification. The design skill makes one in each review |
| [A worked example](spec/example.md) | Draft. One screen, from a question to a drawing |
| [Tokens](tokens/README.md) | Draft. The colors, proportions and times as files a program can read |
| [Vocabulary](spec/vocabulary.md) | Draft. The names of the parts of a screen |
| [Themes](themes/README.md) | Ten themes with color values, six colors matched to an image |
| [Design skill](skills/lcars-design/README.md) | First version. Lets an AI agent design and review screens with this specification |
| [Website](website/README.md) | First version. These pages with a search, and a workbench for trying sizes |
| [Library](library/README.md) | Eight images and two clips from *The Next Generation*, *Deep Space Nine* and *Voyager*, described and measured. More are wanted |

## Feedback

Comments are welcome as [issues](https://github.com/adejong5/lcars-spec/issues/new), however small. These
help most:

- **A rule that seems wrong,** or that did not work when you built a screen with it.
- **A page that is hard to follow,** or a word that is not explained.
- **An LCARS project that does it differently,** and whose license allows its ideas to be used here.
- **A screen from an episode or film** that shows a rule, or goes against one. Name the episode and the
  time, and link to the picture.

[Contributing](CONTRIBUTING.md) says how to propose a change.

## Layout

```text
README.md            this file
AGENTS.md            rules for AI agents working here
.github/             the form for a new pull request, the checks that run on each, and the website's publishing
spec/                the specification, one chapter per file
library/             stills and clips that demonstrate the rules
badge/               a badge for the readme of a project tested against the specification
tokens/              colors, proportions and times, in the Design Tokens format
tools/               the scripts that write the tables and the skill's copy and the website, check the links and find images to recheck
skills/              a skill for AI agents, with a copy of the specification
themes/              one file per theme: color names, values and source images
website/             the look and the scripts of the documentation website
existing-specs/      one file per existing guide or spec, and the master table
```

## Attributions

This specification builds on the work of other projects. Their terms and ideas are
credited where they are used, and each is described in [`existing-specs/`](existing-specs/README.md).

| Work | Author | License | Used for |
|---|---|---|---|
| [LCARS rulebook and app guide](https://github.com/TeMPOraL/lcars-app-guide) | TeMPOraL | None stated as of 26 December 2026. A license has been requested from the author, and the work is used here on the expectation of MIT or Apache 2.0 | Vocabulary |
| [LCARdS](https://github.com/snootched/LCARdS) | snootched | MIT | Vocabulary, principles, geometry, spacing, typography, looks, motion, color, components, patterns, layouts, information, alerts, interaction, accessibility, sound |
| [Duotronic LCARS](https://github.com/adejong5/dlcars) | Andrew DeJong | MIT | Vocabulary, principles, geometry, spacing, typography, looks, motion, color, components, patterns, layouts, information, alerts, interaction, accessibility, theme colors |
| [HA-LCARS](https://github.com/th3jesta/ha-lcars) | th3jesta | MIT | Vocabulary, principles, typography, color, components |
| [LCARS-ESP32](https://github.com/dorofino/LCARS-ESP32) | dorofino | MIT | Vocabulary, principles, geometry, spacing, typography, looks, motion, color, components, layouts, interaction, sound |
| [LCARS Web Design](https://github.com/Nishargo/lcars-web-design) | Nishargo | MIT | Vocabulary, principles, geometry, spacing, typography, looks, motion, color, components, layouts, information, interaction, sound |
| [lcars for R](https://github.com/leonawicz/lcars) | leonawicz | MIT | Principles, geometry, typography, components |
| [LCARS CSS framework](https://github.com/joernweissenborn/lcars) | joernweissenborn | MIT | Geometry, spacing, motion, components |
| [trekcolors](https://github.com/leonawicz/trekcolors) | leonawicz | MIT | Theme colors |
| [Antonio](https://github.com/googlefonts/antonioFont) | The Antonio Project Authors | [SIL Open Font License 1.1](skills/lcars-design/assets/antonio-OFL.txt) | The typeface in the drawings, and in the titles of the website |
| [Public Sans](https://github.com/uswds/public-sans) | The Public Sans Project Authors | [SIL Open Font License 1.1](website/fonts/public-sans-OFL.txt) | The text of the website |
| [TheLCARS.com](https://www.thelcars.com/colors.php) | Jim Robertus | [TheLCARS.com's own license](https://www.thelcars.com/license/), non-commercial. See [TheLCARS.com's template](#thelcarscoms-template) | Theme colors |

If the rulebook's author chooses different terms, or declines, the material drawn from it
will be changed to match or removed.

## Disclaimer

This project is a non-commercial fan production. Star Trek and all related
marks, logos, and characters are solely owned by CBS Studios Inc. This fan
production is not endorsed by, sponsored by, nor affiliated with CBS,
Paramount Pictures, or any other Star Trek franchise.

No commercial exhibition or distribution is permitted. No alleged independent
rights will be asserted against CBS or Paramount Pictures. This work is
intended for personal and recreational use only.

## License

lcars-spec is [MIT licensed](LICENSE), apart from the images below and two typefaces:
[Antonio](skills/lcars-design/assets/antonio-OFL.txt) and
[Public Sans](website/fonts/public-sans-OFL.txt) each have their own license.

### Images from the shows

The example images in the [library](library/README.md) belong to their owners, and the MIT license
here does not cover them. They are included as examples, for comment on the design, on the
understanding that this is fair use. That does not give anyone else permission to reuse them.

### TheLCARS.com's template

The LCARS Inspired Website Template by Jim Robertus at [TheLCARS.com](https://www.thelcars.com)
has [its own license](https://www.thelcars.com/license/), and the MIT license here does not
cover it. In short, and with the linked page as the authority:

- It may be used and changed for non-commercial websites only.
- Its creator must be credited with a link to the site, and any changes noted.
- It may not be sold, distributed or retransmitted.
- Works made from it stay under the same license.

Those terms do not fit with MIT, so this repository holds none of the template's HTML, CSS,
scripts, images or sounds. The color names and values in [`themes/`](themes/README.md) that
come from the site's [color page](https://www.thelcars.com/colors.php) are credited in each file.

## Spelling

This specification uses American English spellings.
