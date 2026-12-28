# Library

The stills and clips this specification is checked against: what each one is, where it comes
from and what it shows. Colors, components, layouts and motion all cite entries here by id.

The images belong to the owners of the shows, so this repository describes and cites them and
does not hold them. The files are kept privately, in the project's own files, under
`library/stills/` and `library/clips/`. Each is named by its id.

## Stills

None yet.

| Id | Grade | Series or film | Episode | Time | What it shows | Evidence for | Captured from | Size |
|---|---|---|---|---|---|---|---|---|

## Clips

None yet.

| Id | Grade | Series or film | Episode | Start | Length | Frame rate | What moves | Kind of motion | Captured from |
|---|---|---|---|---|---|---|---|---|---|

What is measured from a clip goes in the motion chapter, under
[the motion milestone](https://github.com/adejong5/lcars-spec/milestone/4).

## Filling in an entry

- **Id:** series, episode title and a number, such as `voy-the-swarm-1`. A clip's number starts
  with c: `voy-the-swarm-c1`. The file has the id as its name.
- **Grade:** A, B, C or D, from [Grades](#grades).
- **Time:** the position in the episode, as hours, minutes and seconds.
- **What it shows:** in the words of the [vocabulary](../spec/vocabulary.md), so that a reader
  without the file can follow it.
- **Captured from:** the disc or stream, and how: a direct frame grab, a screen capture or a
  photograph of a TV.

## Grades

Fan work must never pass for the show, so every entry says what kind of evidence it is.

| Grade | Evidence | Good for |
|---|---|---|
| A | A frame or clip from an episode or film | What was seen: color as shown, layout, motion |
| B | A surviving production panel, or production art | Shapes, proportions, text. Color only if the lighting is known |
| C | Licensed print, such as the *Technical Manual* | Layout and naming |
| D | A fan recreation or fan palette | Leads to check, never proof |

## Capturing stills

- **Choose** a moment when the display fills much of the frame, is square on and in focus, with
  little glare. Include the whole display where the shot allows it.
- **Save** the full frame as PNG at the source's own size. Do not crop, sharpen or correct color.
- **Take a second one** from another scene or episode where you can. It shows what the lighting
  changes and what stays the same.

## Capturing clips

- **Keep the source's frame rate.** A changed frame rate ruins the timing.
- **Run long enough** for about ten repeats of a blink or pulse, or the whole shot if it is shorter.
- **Prefer a still camera.** A pan or a cut makes brightness hard to follow.
- **Cut without re-encoding** if the tool can. Heavy compression smears fast changes.

## How far to trust the color

A captured color will not equal the color the artist chose. The scene's lighting, the camera,
the disc and the TV or player each change it. So:

- A match is a **likely** match, judged by hue and by how the colors in one frame relate to each
  other, not by equal hex values.
- Black and white areas in the same frame show how far the picture is tinted. Note any tint.
- A photograph of a TV adds the TV's own settings and the room's light. It is good evidence for
  layout, and weak evidence for color.

Timing does not depend on color, so a clip with poor color is still good evidence for motion.

## Wanted first

One of each is enough to begin.

| Wanted | Used for |
|---|---|
| A clear, square-on TNG wall panel or console, whole display in frame | The trial run: colors, one component, one layout |
| The same panel in another episode | How much lighting moves the color |
| A clip of a part that blinks slowly | Blink: rate, depth, hard cut or fade |
| A clip of a part that flashes fast | Strobe |
| A clip of a part that brightens and fades | Pulse |
| A clip of columns of changing numbers | Data cascade |
| A red alert display, as a clip | Alert colors and motion |
| A master systems display | Schematic, leader lines, layout |
