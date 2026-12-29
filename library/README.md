# Library

Stills and clips that demonstrate the rules of this specification: what each one is, where it
comes from and what it shows. Colors, components, layouts and motion can cite entries here by id.

The rules themselves come from existing MIT-licensed LCARS applications, not from these images.
A rule stands without an image, and an image does not have to be measured to be useful. If one
plainly contradicts a rule, note that beside the rule. The rule stays until it is decided otherwise.

The images belong to the owners of the shows, so this repository describes and cites them and
does not hold them. The files are kept privately, in the project's own files, under
`library/stills/` and `library/clips/`. Each is named by its id.

## Stills

None yet.

| Id | Grade | Series or film | Episode | Time | What it shows | Example of | Captured from | Size |
|---|---|---|---|---|---|---|---|---|

## Clips

None yet.

| Id | Grade | Series or film | Episode | Start | Length | Frame rate | What moves | Kind of motion | Captured from |
|---|---|---|---|---|---|---|---|---|---|

## Filling in an entry

- **Id:** series, episode title and a number, such as `voy-the-swarm-1`. A clip's number starts
  with c: `voy-the-swarm-c1`. The file has the id as its name.
- **Grade:** A, B, C or D, from [Grades](#grades).
- **Time:** the position in the episode, as hours, minutes and seconds.
- **What it shows:** in the words of the [vocabulary](../spec/vocabulary.md), so that a reader
  without the file can follow it.
- **Example of:** the rule, color, component or layout it demonstrates.
- **Captured from:** the disc or stream, and how: a direct frame grab, a screen capture or a
  photograph of a TV.

## Grades

A grade says what kind of picture it is, so that fan work never passes for the show. It does not
rank rules.

| Grade | What it is | Good for showing |
|---|---|---|
| A | A frame or clip from an episode or film | What was seen: color as shown, layout, motion |
| B | A surviving production panel, or production art | Shapes, proportions, text. Color only if the lighting is known |
| C | Licensed print, such as the *Technical Manual* | Layout and naming |
| D | A fan recreation or fan palette | The idea of a rule, labeled as fan work. Never what a show did |

## Capturing stills

- **Choose** a moment when the display fills much of the frame, is square on and in focus, with
  little glare. Include the whole display where the shot allows it.
- **Save** the full frame as PNG at the source's own size. Do not crop, sharpen or correct color.
- **One good still is enough** for a rule. A second is welcome, not needed.

## Capturing clips

- **Keep the source's frame rate,** so that the motion looks as it did.
- **Run long enough** to see the motion repeat a few times.
- **Prefer a still camera.** A pan or a cut makes the motion hard to follow.

The timings in the specification come from the applications, so a clip need not be exact enough
to measure.

## How far to trust the color

A captured color will not equal the color the artist chose. The scene's lighting, the camera,
the disc and the TV or player each change it. So:

- A match is a **likely** match, judged by hue and by how the colors in one frame relate to each
  other, not by equal hex values.
- A match never changes a listed value.
- A photograph of a TV adds the TV's own settings and the room's light. It is good evidence for
  layout, and weak evidence for color.

Poor color does not spoil a clip as an example of motion.

## Wanted first

One of each is enough to begin.

| Wanted | Shows |
|---|---|
| A clear, square-on TNG wall panel or console, whole display in frame | Colors, one component and one layout |
| A clip of a part that blinks slowly | Blink |
| A clip of a part that flashes fast | Strobe |
| A clip of a part that brightens and fades | Pulse |
| A clip of columns of changing numbers | Data cascade |
| A red alert display, as a clip | Alert colors and motion |
| A master systems display | Schematic, leader lines, layout |
