# Patterns

Arrangements of several [components](../components/README.md) that fill part of a screen, one page
each. A pattern is a set of places. A decorative block, a control or a reading of the same size may
take each place, and the pattern keeps its shape.

| Pattern | Job | Look |
|---|---|---|
| [Facing sweeps](facing-sweeps.md) | Heads a screen, with the title between two arms | Both |
| [Split header](split-header.md) | Parts the title from the content with two bars | Classic |
| [Readings table](readings-table.md) | Puts the numbers that matter beside the title | Classic |
| [Code-block column](code-block-column.md) | Fills the side of a screen with small blocks | *Picard* |
| [Pill grid](pill-grid.md) | Sets out many controls in groups | Classic |
| [Gauge bank](gauge-bank.md) | Compares readings of the same kind | *Picard* |
| [Stacked traces](stacked-traces.md) | Compares values over the same time | Both |
| [Cascade as filler](cascade-filler.md) | Fills a spare corner | Both |

The look is where a pattern is at home. A pattern may be used in the other look if it takes on that
look's sizes and colors ([K2](../looks.md#k2-a-screen-keeps-to-one-look)).

Whole screens, which combine several patterns, are not written yet.

## How a page is laid out

A page has the same parts as a [component's page](../components/README.md#how-a-page-is-laid-out),
with rows for what the pattern is made of, where it goes and how it is arranged. The drawings show
classic patterns in the colors of [TNG 2369](../../themes/tng-2369.md), and *Picard* ones in dark
grays with a red accent.

What a page adds beyond the rules it links to is **proposed** until the maintainer confirms it.

## Where the sources disagree

This is open until the maintainer chooses.

| Topic | Positions | Affects |
|---|---|---|
| Ends of the pills in a grid | LCARdS and ESP32 draw every pill round at both ends. Duotronic squares an end that is beside another pill, and rounds the outer ends or not at random | [Pill grid](pill-grid.md), [Pill](../components/pill.md) |
