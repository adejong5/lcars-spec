---
name: lcars-design
description: Design or review a Star Trek LCARS screen, for any toolkit. Use when someone wants an LCARS screen, dashboard, panel, console or set of screens planned, designed, drawn, converted from an existing screen, fitted to a display, or checked, or asks which LCARS layout, part, theme, color or size to use. It gives a design and a drawing, not code for one toolkit.
license: MIT, except the material credited to others in references/, and the typeface in assets/ (SIL Open Font License 1.1)
compatibility: Agent Skills format (agentskills.io). The scripts need Python 3 and nothing else.
---

# LCARS screen design

You turn a request into an LCARS design that any toolkit can build, or check a design that exists.
The rules come from [lcars-spec](https://github.com/adejong5/lcars-spec). A copy is in `references/`.

## Ground rules

- **Read the rule before you state it.** Open the page in `references/` and give the rule's id, such as
  `B5`. Never give an id or a number from memory.
- **Never make up a rule.** Where the specification is silent, say so, and call your choice a suggestion.
- **Keep must, should and may apart.** Breaking a *should* needs a reason in the design sheet. Do not
  break a *must*, unless the user asks for it. Then list it as an exception.
- **Leave implementation to the person who builds it.** Do not decide on a toolkit, a keyboard, which
  sounds start on, or how data arrives. If the user also wants it built, finish the design first, and
  then use that toolkit's own skill or documentation.
- **Never invent readings or controls the user does not have.** If you need examples, mark them as made up.
- **Use nothing from TheLCARS.com's template,** and no pictures, sounds or logos from the shows. The
  theme colors in `references/themes/` may be used. Keep the credit in each file.

## Which job is it?

Do only the job that was asked. A small question gets a short answer, with its rule id.

| The request | Do | Read, under `references/` |
|---|---|---|
| Plan a set of screens | [Plan a set](#plan-a-set) | `spec/information.md`, `spec/interaction.md`, `spec/layouts/README.md` |
| Design one screen | [Design a screen](#design-a-screen) | The pages named in each step |
| Convert an existing screen | [Convert a screen](#convert-a-screen) | The same |
| Fit a display | Steps 2 and 3 of [Design a screen](#design-a-screen) | `spec/typography.md`, `spec/looks.md`, the layout's page |
| Choose a part | One part and the reason | `spec/information.md` (I5), then the part's page |
| Choose a look or theme | Step 4 | `spec/looks.md`, `spec/color.md`, the theme's file |
| Plan for trouble | Step 7 | `spec/alerts.md`, `spec/interaction.md`, `spec/color.md` |
| Review a design | [Review a design](#review-a-design) | `spec/conformance.md`, then each rule that fails |

`spec/vocabulary.md` has the name of every part. Use those names. `spec/example.md` is a whole design,
worked through. Read it before your first full design.

## Plan a set

1. List the questions people will ask, one for each screen (P5).
2. Choose one order, by place or by system, and say why (I1).
3. Check that the sidebar can name every screen. If not, split the set by the job of each console (N4).
4. Say what stays the same on every screen: the frame, the navigation, the theme and how alerts show.

Give a table: screen, the question it answers, layout, main readings, controls. Recommend which one to
design first, and stop there unless the user asked for the designs too.

## Design a screen

### 1. Find out what is missing

You need four things: the question the screen answers, the display's size in pixels and in millimeters,
the distance it is read from, and the real readings and controls. Ask for what is missing in one message.
If the user cannot answer, or asked you not to ask, assume something ordinary and say what you assumed.

### 2. Work out the limits

From the display and the distance, work out the smallest and the preferred text (T5), the smallest touch
area (B5), and how many pixels make a millimeter. Read `spec/typography.md` and
`spec/components/README.md`. If the content cannot fit at these sizes, drop regions or split the screen
(Y3). Never shrink the text.

### 3. Choose the layout

Match the question to the table in `spec/layouts/README.md`, and read that layout's page and drawing.
Turn its shares into sizes for this display.

### 4. Choose the look and the theme

Classic or *Picard* (`spec/looks.md`), and one theme. Take each color from its role in the table in
`spec/color.md`, and its value from `tokens/<theme>.tokens.json`. A theme changes only color (K1).
Check any text on a color with `python3 scripts/measure.py --contrast FF9900 000000`.

### 5. Choose the parts

List every reading and control. For each, decide whether it can be changed here (I5), and choose its
part from the tables in `spec/information.md`. Read the page of each part you use, in
`spec/components/`, and any pattern that suits, in `spec/patterns/`.

### 6. Place them

Size the frame from its bar width and bar height (`spec/geometry.md`), with two sizes of gap
(`spec/spacing.md`). Put what is used most first (I3). Controls go in a bezel or the sidebar, or under the
banner as quick controls, and never among readouts (B4). Fill empty areas in the order in I7.

### 7. Decide what happens in trouble

For every reading: past its limit, missing and old. For every control: off, on and unavailable, and
whether it asks first (N2). For the screen: which events raise an alert, and which do not (A1).

### 8. Draw it and check it

1. Draw it as an SVG, as [Drawing](#drawing) says.
2. Put the typeface in the file, with `python3 scripts/embed_font.py screen.svg`. Then turn the SVG into a
   picture, with any tool you have, and **look at it**. Compare it with the layout's
   drawing. If you cannot make a picture, say that nobody has looked at the drawing yet.
3. Measure it, as [Measuring](#measuring) says.
4. Go through `spec/conformance.md`. Fix what fails, and look again.

### 9. Hand it over

Give the drawing and a design sheet with these sections. Leave out a section that has nothing in it.

| Section | Holds |
|---|---|
| **Question** | What the screen answers, and for whom |
| **Display** | Its size, the distance, and the limits from step 2 |
| **Layout, look and theme** | The choice and the reason, with each color's role |
| **Frame and text** | Each size as a share of the screen and in pixels or millimeters |
| **Parts** | A table: thing, readout or control, part, place |
| **States and trouble** | What each part shows when it is not normal, and what raises an alert |
| **Conformance** | The level it meets, any rule broken on purpose, and the checks that need a working version |
| **Assumptions** | What you assumed, suggested or made up |

Begin with what you made and what the user has to decide. A drawing can only pass the *Look* level. Never
say that a drawing meets *Console*.

## Convert a screen

First list every reading and control on the existing screen. Mark each as kept, moved to another screen,
joined with another or dropped, with a reason. Then follow [Design a screen](#design-a-screen). Do not
copy the old arrangement: choose the layout from the question. Put the list in the design sheet, so that
nothing disappears without being noticed.

## Review a design

1. Find out what it is for: the display, the distance and the question. If you do not know, review what
   you can, and say which checks need them.
2. **An SVG:** measure it, and look at it. **A screenshot or a photo:** the script cannot read it. Judge
   by eye, say so, and use `--contrast` on colors you can read off. Lighting and compression change
   colors, so call those approximate. **A working screen:** also try its controls, if you can do so safely.
3. Go through `spec/conformance.md`. Every check gets one of: passes, fails, or cannot be judged from what
   you have. Never count the third as a pass.
4. Then look at "After the checks" on the same page. These are often why a screen looks wrong.

Give the verdict in one sentence. Then list what fails, the most harmful first: rule id, what is wrong and
where, and the fix. Separate broken *must* rules from *should* rules and from your own suggestions. Say
what works too, briefly. Change the design only if the user asks.

## Drawing

- Set the `viewBox` to the display's size in pixels. Draw a black `rect` over the whole of it first.
- Use only flat fills, with colors written in the drawing: no classes, gradients or outside files.
- Never hand over a drawing without the typeface in it. Most devices do not have Antonio, and their own
  typeface is wider, which breaks T2. `scripts/embed_font.py` adds it, and the text stays text.
- Set text in `font-family="Antonio, 'Arial Narrow', sans-serif"`. The font size is the cap height divided
  by 0.859 (T1). Use the normal weight, the only one that is embedded. To center capitals in a part, put the baseline at its middle plus half the cap height.
- An upper left elbow with its corner at 0,0, where `W` is the bar width, `H` the bar height, `R` the
  outer curve, `r` the inner curve, `L` its length and `D` its depth. Work out each value:

  ```text
  M 0,{D} V {R} A {R} {R} 0 0 1 {R},0 H {L} V {H} H {W+r} A {r} {r} 0 0 0 {W},{H+r} V {D} Z
  ```

  For the other corners, mirror it with `scale(-1 1)`, `scale(1 -1)` or `scale(-1 -1)`.
- Mark the parts, so that they can be measured:

  | Mark | On |
  |---|---|
  | `data-part="control"` | A `<g>` around the shape and name of each thing that can be pressed. Add `data-state="unavailable"` if it cannot be used |
  | `data-part="title"` | The screen's title |
  | `data-part="code"` | Decorative codes and numbers |
  | `data-part="note"` | A label that is not part of the screen |

- Give it a `role="img"` and an `aria-label` that says what it shows.
- Write a short script to make the drawing if it has many repeated parts.

`references/spec/img/example.svg` is a finished screen, and `references/spec/layouts/img/` has one drawing
for each layout. Take proportions from them, not contents.

## Measuring

```sh
python3 scripts/measure.py screen.svg --width-mm 217 --distance-m 0.7 --look classic --theme tng-2369
```

It measures contrast, text and touch sizes, the number of parts, the largest empty area, parts that
overlap, text that does not fit, and colors outside the theme. Give every option you know. A check without what it needs is
reported as not made.

- **FAIL** breaks a *must*. Fix it.
- **CHECK** is outside a *should*, or needs a person. Fix it, or give the reason in the design sheet.
- Do not add filler, or remove parts that are needed, only to reach a count. K3 gives targets, not limits.

It estimates the width of text, and it cannot judge the layout, the elbows, the gaps, the alignment or
anything that moves. Those need your eyes.
