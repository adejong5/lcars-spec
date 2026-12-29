# Conventions

How this specification states its rules, where the rules come from, and what happens when
the sources disagree. The words for the parts of a screen are in the [vocabulary](vocabulary.md).

## What kind of document this is

A guide, not a record of what was on screen. Its rules come from working LCARS applications,
whose authors have already interpreted the look. The rules are not derived again from the
shows. Images illustrate a rule, and a rule stands without one.

## Where rules come from

A rule is taken as fact when one of these applications states it or follows it. All of them
are MIT licensed. The version read is given so that a rule can be checked.

| Source | Short name | Version read | Used for |
|---|---|---|---|
| [LCARdS](https://github.com/snootched/LCARdS) | LCARdS | `7c84d8a` | Any rule |
| [Duotronic LCARS](https://github.com/adejong5/dlcars) | Duotronic | `401c9c8` | Any rule |
| [LCARS-ESP32](https://github.com/dorofino/LCARS-ESP32) | ESP32 | `8162850` | Any rule |
| [LCARS Web Design](https://github.com/Nishargo/lcars-web-design) | Web | `4c555b5` | Any rule |
| [HA-LCARS](https://github.com/th3jesta/ha-lcars) | HA-LCARS | `99fcf0b` | Color roles and theme names |
| [lcars for R](https://github.com/leonawicz/lcars) | R | `b8d76cf` | Any rule |
| [LCARS CSS framework](https://github.com/joernweissenborn/lcars) | CSS | `2885f10` | Any rule |
| [Modern LCARS](https://github.com/DarrellBest/modern-lcars) | Modern | `1f70553` | Support only. It redesigns the look on purpose, and it states MIT in its package file without a license file |

These are not sources of rules:

- **The LCARS rulebook and app guide,** until its author states a license.
- **LCARS SDK and Supergraphic Panel,** which are not MIT licensed.
- **TheLCARS.com's template,** which this repository must not use. Some of the applications
  credit that site. A part they took from it is not used here either, apart from the color
  names and values already credited in [`themes/`](../themes/README.md).

Agreement between applications is not independent proof. Several of them credit each other or
the same sites.

## When sources disagree

Work down this list and stop at the first line that settles it.

1. If LCARdS and Duotronic agree, that is the rule.
2. If they differ on **how a screen looks**, LCARdS wins. Its guide reports an analysis of
   hundreds of LCARS screens.
3. If they differ on **how a screen is used**, Duotronic wins. It has the clearest rules for
   telling a control from a readout.
4. If only one of them covers the topic, it wins.
5. If neither does, the position most of the other sources take is the rule.

Every disagreement is listed in the chapter it affects, with the position chosen. An
application that takes another position is not wrong. It differs from this specification there.

This order is **proposed**, and so is each choice made with it.

## How a rule is written

Each rule has:

- **An id,** a letter for its chapter and a number, such as `P1`. An id is never reused, even
  after its rule is removed.
- **The rule,** in one or two sentences.
- **Why,** the reason. It lets a reader judge a case the rule did not foresee.
- **From,** the sources that state it, by short name.
- **Standing,** from the table below.
- **Shown in,** the ids of images in the [library](../library/README.md) that demonstrate it,
  once there are any. A rule with none is still a rule.

| Standing | Meaning |
|---|---|
| **Adopted** | A source states it, and no source used for that topic contradicts it |
| **Proposed** | It settles a disagreement, combines sources or was written for this specification, and the maintainer has not confirmed it |
| **Open** | A question, with no rule yet |

A proposed rule becomes adopted when the maintainer confirms it.

| Letter | Chapter |
|---|---|
| P | [Principles](principles.md): the reasons that outrank other rules |
| L | [Principles](principles.md): what makes a screen read as LCARS |

A new chapter adds its letter here.

## Must, should and may

| Word | Meaning |
|---|---|
| **Must** | Required. A screen that breaks it does not follow this specification |
| **Should** | Expected. A screen can break it on purpose, for a reason its designer can state |
| **May** | Allowed, and not expected |

## Which productions count

**Proposed.** The look described here is the one used in *The Next Generation*, *Deep Space
Nine* (Federation displays), *Voyager*, the films from *Generations* to *Nemesis*, *Lower
Decks* and *Picard*. The sources cover these.

The original series, *Enterprise*, *Discovery* and *Strange New Worlds* use other designs and
are left out.
