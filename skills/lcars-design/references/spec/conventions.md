# Conventions

How this specification states its rules, where the rules come from, and what happens when
the sources disagree. The words for the parts of a screen are in the [vocabulary](vocabulary.md).

## What kind of document this is

A guide, not a record of what was on screen. Most of its rules come from working LCARS
applications, whose authors have already interpreted the look, and those are not derived again
from the shows. A rule can also come from the shows themselves. An image can illustrate any rule,
and a rule stands without one.

## Where rules come from

A rule is taken as fact when one of these applications states it or follows it. All of them
are MIT licensed. The version read is given so that a rule can be checked.

| Source | Short name | Version read | Used for |
|---|---|---|---|
| [LCARdS](https://github.com/snootched/LCARdS) | LCARdS | `7c84d8a` | Any rule |
| [Duotronic LCARS](https://github.com/adejong5/dlcars) | Duotronic | `401c9c8` | Any rule |
| [LCARS-ESP32](https://github.com/dorofino/LCARS-ESP32) | ESP32 | `8162850` | Any rule |
| [LCARS Web Design](https://github.com/Nishargo/lcars-web-design) | Web | `4c555b5` | Any rule |
| [HA-LCARS](https://github.com/th3jesta/ha-lcars) | HA-LCARS | `99fcf0b` | Color roles, theme names and typefaces |
| [lcars for R](https://github.com/leonawicz/lcars) | R | `b8d76cf` | Any rule |
| [LCARS CSS framework](https://github.com/joernweissenborn/lcars) | CSS | `2885f10` | Any rule |

The [shows and films](#which-productions-count) are a source too. A rule taken from one names the
episode or film and the time. Example images go in the [library](https://github.com/adejong5/lcars-spec/blob/main/library/README.md). Clips are
cited, and their files stay out of this repository.

These are not sources of rules:

- **The LCARS rulebook and app guide,** until its author states a license.
- **Modern LCARS,** which redesigns the look on purpose, with glass, glow and constant motion.
- **LCARS SDK and Supergraphic Panel,** which are not MIT licensed.
- **TheLCARS.com's template,** which this repository must not use. Some of the applications
  credit that site. A part they took from it is not used here either, apart from the color
  names and values already credited in [`themes/`](../themes/README.md).

Agreement between applications is not independent proof. Several of them credit each other or
the same sites.

## When sources disagree

No source outranks another. The maintainer decides each conflict.

- Until then the point is **open**, and the chapter lists each source's position.
- Where only part of a rule is in conflict, that part is open and the rest stands.
- The choice is recorded in the chapter, beside the positions that were not taken.

An application that takes another position is not wrong. It differs from this specification there.

## How a rule is written

Each rule has:

- **An id,** a letter for its chapter and a number, such as `P1`. An id is never reused, even
  after its rule is removed.
- **The rule,** in one or two sentences.
- **Why,** the reason. It lets a reader judge a case the rule did not foresee.
- **From,** the sources that state or show it: an application by short name, or an episode or film
  with the time.
- **Standing,** from the table below.
- **Shown in,** the ids of images in the [library](https://github.com/adejong5/lcars-spec/blob/main/library/README.md) that demonstrate it,
  once there are any. A rule with none is still a rule.
- **Differs in,** the ids of images that plainly show something else. The rule stands until the
  maintainer changes it.

| Standing | Meaning |
|---|---|
| **Adopted** | A source states or shows it and no other source contradicts it, or the maintainer has chosen it |
| **Proposed** | It combines sources or was written for this specification, and the maintainer has not confirmed it |
| **Open** | The sources disagree and the maintainer has not chosen. Any wording given is a draft of one position |

A proposed rule becomes adopted when the maintainer confirms it.

| Letter | Chapter |
|---|---|
| P | [Principles](principles.md): the reasons that outrank other rules |
| L | [Principles](principles.md): what makes a screen read as LCARS |
| G | [Geometry](geometry.md): the shape and size of the frame |
| S | [Spacing](spacing.md): gaps and alignment |
| K | [Looks](looks.md): how productions differ beyond color |
| T | [Typography](typography.md): typeface, size and placement of text |
| C | [Color](color.md): roles, states, contrast and alerts |
| M | [Motion](motion.md): what may move, how fast and how far |
| B | [Components](components/README.md): rules shared by every control |
| Y | [Layouts](layouts/README.md): rules shared by every layout |
| I | [Information](information.md): what goes on a screen and how much |
| A | [Alerts and states](alerts.md): trouble, and not knowing |
| N | [Interaction](interaction.md): what happens on a press |
| X | [Accessibility](accessibility.md): what everyone needs to use a screen |
| U | [Sound](sound.md): what sounds mean |

A new chapter adds its letter here.

## When a rule changes

A pull request that changes a rule must also recheck every [library](https://github.com/adejong5/lcars-spec/blob/main/library/README.md) image
linked to it. An image is linked when the rule names it, or when the image's page links to the rule.

1. **Find them.** `python3 tools/reviews.py` lists the images whose rules changed.
2. **Look at each picture again,** beside the new wording.
3. **Correct what is out of date:** the image's page, which quotes the rule under Measures, and the
   rule's *Shown in* and *Differs in* lines.
4. **Look through the other images too.** One that was not linked may now show the rule, or differ
   from it. The script cannot find these.
5. **Record it** with `python3 tools/reviews.py --done` and the images' ids, also when nothing had to
   be corrected.

An image that no longer fits does not block the change. It moves to *Differs in*. Its
[grade](https://github.com/adejong5/lcars-spec/blob/main/library/README.md#grades) stays, because a grade says what kind of picture it is.

A check runs the script on every pull request, and fails until the images are recorded. It knows that
a rule changed, not whether anyone looked.

## Must, should and may

| Word | Meaning |
|---|---|
| **Must** | Required. A screen that breaks it does not follow this specification |
| **Should** | Expected. A screen can break it on purpose, for a reason its designer can state |
| **May** | Allowed, and not expected |

## Which productions count

The look described here is the one used in *The Next Generation*, *Deep Space
Nine* (Federation displays), *Voyager*, the films from *Generations* to *Nemesis*, *Lower
Decks* and *Picard*. The sources cover these.

The original series, *Enterprise*, *Discovery* and *Strange New Worlds* use other designs and
are left out.
