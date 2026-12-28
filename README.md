# lcars-spec

An unofficial, implementation-agnostic specification of the LCARS design language

## Disclaimer

This project is a non-commercial fan production. Star Trek and all related
marks, logos, and characters are solely owned by CBS Studios Inc. This fan
production is not endorsed by, sponsored by, nor affiliated with CBS,
Paramount Pictures, or any other Star Trek franchise.

No commercial exhibition or distribution is permitted. No alleged independent
rights will be asserted against CBS or Paramount Pictures. This work is
intended for personal and recreational use only.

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

Early. The repository holds the survey of existing work and the first chapter, the vocabulary.
The [roadmap](ROADMAP.md) lists what is still needed.

| Part | State |
|---|---|
| [Survey of existing specifications](existing-specs/README.md) | First pass, 26 December 2026 |
| [Vocabulary](spec/vocabulary.md) | Draft, with open questions |
| [Themes](themes/README.md) | Ten themes with color values. No color matched to a source image yet |
| Typography | Drafted in [dlcars issue 132](https://github.com/adejong5/dlcars/issues/132), not yet moved here |
| Everything else | Not started |

## Layout

```text
README.md            this file
ROADMAP.md           what is still needed, and in what order
spec/                the specification, one chapter per file
library/             the stills and clips the specification is checked against
themes/              one file per theme: color names, values and source images
existing-specs/      one file per existing guide or spec, and the master table
```

## Relation to Duotronic LCARS

[Duotronic LCARS](https://github.com/adejong5/dlcars) is one implementation. Its design
docs are surveyed here like any other source. Rules that are about LCARS belong in this
repository; rules that are about Duotronic LCARS's components and site file stay there.

## Attributions

This specification builds on the work of other projects. Their terms and ideas are
credited where they are used, and each is described in [`existing-specs/`](existing-specs/README.md).

| Work | Author | License | Used for |
|---|---|---|---|
| [LCARS rulebook and app guide](https://github.com/TeMPOraL/lcars-app-guide) | TeMPOraL | None stated as of 26 December 2026. A license has been requested from the author, and the work is used here on the expectation of MIT or Apache 2.0 | Vocabulary |
| [LCARdS](https://github.com/snootched/LCARdS) | snootched | MIT | Vocabulary |
| [Duotronic LCARS](https://github.com/adejong5/dlcars) | Andrew DeJong | MIT | Vocabulary, theme colors |
| [HA-LCARS](https://github.com/th3jesta/ha-lcars) | th3jesta | MIT | Vocabulary |
| [LCARS-ESP32](https://github.com/dorofino/LCARS-ESP32) | dorofino | MIT | Vocabulary |
| [LCARS Web Design](https://github.com/Nishargo/lcars-web-design) | Nishargo | MIT | Vocabulary |
| [trekcolors](https://github.com/leonawicz/trekcolors) | leonawicz | MIT | Theme colors |
| [TheLCARS.com](https://www.thelcars.com/colors.php) | TheLCARS.com | Not checked | Theme colors |

If the rulebook's author chooses different terms, or declines, the material drawn from it
will be changed to match or removed.

## License

lcars-spec is [MIT licensed](LICENSE).

## Spelling

This specification uses American English spellings.
