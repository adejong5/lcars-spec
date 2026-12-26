# Duotronic LCARS design docs

- **Where:** https://lcars.duotronic.dev/design/lcars, with the Designing dashboards, Components and Themes pages beside it
- **Repository:** https://github.com/adejong5/dlcars (`docs/design/`)
- **Author:** adejong5
- **License of the text:** MIT

## What it is

The design section of the documentation for Duotronic LCARS, which draws LCARS dashboards
for Home Assistant on a server for old browsers. One page describes the design language and
says it is independent of any implementation. The others cover page design, the components
and the themes.

## What it has

- **What LCARS is.** Framing elbows, flat categorical colour, dense labelled readouts,
  pills and caps, thin black gaps, and a black background.
- **Two dashboard layouts.** Standard, for a wall console, and PADD, for a handheld.
- **A component catalogue** with a picture of each part, and a house rule: bezels for
  primary grouping, bars for secondary.
- **A vocabulary table** that maps its terms to the nearest ones in LCARdS and HA-LCARS.
- **Layout strategies.** Group by area or by function, matched to the question a screen answers.
- **An information hierarchy.** A page frame, then sections, with rules against nesting frames.
- **Read against act.** Tables from each kind of entity to a suitable component, and a
  rule that read-only values are never drawn as buttons.
- **Colour roles** shared with HA-LCARS and LCARdS, and a rule that level and alert colours
  never change with the theme.
- **A contrast rule for text on fills** in generated themes.
- **Animations reserved for attention,** at three rates, stilled under reduced motion.

## What it is missing

- **Typography.** Drafted in issue 132, not yet in the docs.
- **Published numbers.** Dimensions, gaps and radii exist as stylesheet variables. The
  palette is shown as a picture.
- **Eras as design.** Themes are named and change colour only.
- **Density.**
- **More than two layouts.**
- **Sound guidance.**
- **Rule ids and a checklist.**
- **Level thresholds.** The values behind cool, warm and alert are not stated.

## Worth carrying over

- Layout strategies tied to the question a screen answers.
- The split between reading and acting, with a table from data kind to component.
- A vocabulary table across projects.
- Colours that carry meaning held fixed across themes.

## How it was read

The repository was cloned. The four design pages, the stylesheet documentation and the
decision records behind them were read.
