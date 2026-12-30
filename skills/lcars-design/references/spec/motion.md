# Motion

What may move on a screen, how fast and how far. The words blink, strobe and pulse are defined in
the [vocabulary](vocabulary.md). How to read a rule is in [Conventions](conventions.md).

A rate in hertz (Hz) counts whole cycles in a second. At 1 Hz a light goes from bright to dim and
back once each second.

## How much moves

### M1. At rest, only small parts move

On a screen with no alert, about one twentieth of the area should be moving at any moment, and no
more. The moving parts should be small ones, such as changing numbers, a row of dots or a scanning
line.

- **Why:** this puts a number on [P4](principles.md#p4-motion-is-kept-for-what-needs-attention). A
  still screen leaves blinking free to mean something.
- **From:** LCARdS.
- **Standing:** Adopted.
- **Shown in:** [`voy-think-tank-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/voy-think-tank-1.md), whose growing spheres cover about 3.5% of
  the screen at their largest.
- **Differs in:** [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), whose spreading rings cover about 8% of
  the screen.

## Drawing attention

### M2. A blink stays readable while dim

A blink should run at 0.4 to 1 Hz, and dim to between 15% and 40%, not to nothing. A blinking light
may instead switch between two colors, or between a filled shape and its outline. It may fade or
switch hard, but one screen must use only one of the two.

- **Why:** a part that vanishes cannot be read for half the time, and looks missing.
- **From:** Web for 15% and for two colors. LCARdS for 30%. CSS for 40%. ESP32 for the outline.
- **Standing:** Adopted. The rate, and the choice between a fade and a hard switch, were [settled
  conflicts](#settled-conflicts). Duotronic's own class goes to nothing, and differs from this
  specification there.

### M3. A strobe is fast, and small

A strobe should go to nothing and back at 5 Hz, and must not be faster than 10 Hz. It must be used
only on small parts, within the limit in [M5](#m5-fast-flashing-has-a-size-limit).

- **Why:** a strobe is the strongest call on a screen, and fast flashing over a large area can
  cause seizures.
- **From:** LCARdS and Duotronic for 5 Hz. The vocabulary for the range and the small parts.
- **Standing:** Adopted.

### M4. A pulse gets brighter

A pulse should run at 0.4 to 1 Hz, rising to about 135 to 140% of normal brightness and returning.
It may also grow, by no more than 15%.

- **Why:** getting brighter sets it apart from a blink, which gets dimmer.
- **From:** LCARdS for 140% and the growth, which Duotronic follows for its items. Web for 135%.
- **Standing:** Adopted. The vocabulary settled the direction, and the rate was a [settled
  conflict](#settled-conflicts). Duotronic's own class dims to 55%, and differs from this
  specification there.

### M5. Fast flashing has a size limit

Anything that flashes more than three times a second must stay small. All the parts flashing at
once, added together, must cover less than 0.006 steradians within any 10° of the viewer's sight.
It must not be used on a large saturated red area. In lengths:

| Viewing distance | Largest flashing area | As a square |
|---|---|---|
| 0.5 m | 15 cm² | 3.9 cm |
| 1 m | 60 cm² | 7.7 cm |
| 2 m | 240 cm² | 15.5 cm |
| 3 m | 540 cm² | 23.2 cm |

- **Why:** flashing above three times a second can cause seizures in people with photosensitive
  epilepsy. A blink or a pulse at 1 Hz is below that rate, so the limit does not apply to it.
- **From:** [WCAG 2.2, success criterion
  2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html). No
  application gives a size. The table was calculated from its angle: the area is 0.006 times the
  distance squared.
- **Standing:** Adopted.

A designer who does not know the viewing distance should use the 0.5 m row.

## Showing values

### M6. Numbers change at once

A number or word must be replaced in one step. It must not count up to its new value or fade. It
should change no more than twice a second. The fill or marker of a gauge may glide to its new
place, in half a second to a second.

- **Why:** the numbers between the old value and the new one are not readings. A gauge that glides
  shows which way the value went.
- **From:** Web for the numbers and the rate. LCARdS for both parts: its sliders glide while their
  text changes at once. Duotronic for gauges that glide.
- **Standing:** Adopted.
- **Shown in:** [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), whose numbers all change in one step.
- **Differs in:** the same clip. The numbers beside its target change about five times a second, for less
  than a second.

### M7. Decorative data moves slowly or in small pieces

A scrolling column should move at a steady speed, and take 15 to 30 seconds to pass once. The
characters of a data cascade may change up to 20 times a second. A cascade that fast counts as fast
flashing, so [M5](#m5-fast-flashing-has-a-size-limit) limits its size.

- **Why:** it should look like a computer at work without pulling the eye from real readings.
- **From:** Web for the scroll. ESP32 for the cascade.
- **Standing:** Adopted. Counting a cascade as flashing is this specification's own.

## Opening a screen and pressing a control

### M8. A screen builds outward from its elbows, once

A screen may build itself up as it opens. The elbows come first, then the bars, then the sidebar
from top to bottom, then the content. Each part should take 150 to 300 milliseconds and start 40 to
80 after the one before. The whole should be over within a second. It must play only once. The
parts may move at a constant speed, or slow down as they arrive.

- **Why:** the elbows hold the frame together, so building from them shows its structure. A longer
  sequence makes the reader wait.
- **From:** ESP32 for the order of the frame. Web for the order of the rest and the times. LCARdS
  for playing it once. ESP32's guide for the limit of a second, which its own code goes past.
- **Standing:** Adopted, as a combination of these. The choice of speed curve was a
  [settled conflict](#settled-conflicts).

### M9. A press shows at once

A control must change the moment it is pressed, with no fade in. It may turn brighter or darker. It
should return to normal in 120 to 150 milliseconds.

- **Why:** the reader has to know that the press was taken, before anything else happens.
- **From:** Web for the times. Duotronic also changes a pressed control at once.
- **Standing:** Adopted. Whether it turns brighter or darker was a [settled
  conflict](#settled-conflicts).

## Alerts and reduced motion

### M10. An alert changes the whole screen in one step

When an alert starts, the colors of the whole screen should change together, in place. The parts
should not each flash. The frame may pulse, if all of it pulses together and as
[M4](#m4-a-pulse-gets-brighter) says.

- **Why:** the change itself is the signal. Many parts flashing apart make the screen unreadable
  when it matters most.
- **From:** LCARdS for the change of color. Web for the pulse.
- **Standing:** Adopted. Whether the frame may pulse was a [settled conflict](#settled-conflicts).

### M11. A calmer screen keeps every reading

A screen may have a calmer form, with less motion. In it, parts that build up appear finished, gauges
jump to their value, and scrolling, cascades and decoration stop. Blinks, strobes and pulses stop too,
unless the designer has marked one as essential, such as an alarm or the state of a control. No reading
may be shown by motion alone, so that the calmer form loses nothing.

- **Why:** motion makes some people ill.
- **From:** LCARdS, Duotronic and Web.
- **Standing:** Adopted. The last sentence is this specification's own. What a blink does was a
  [settled conflict](#settled-conflicts).

## What the sources use

| Motion | LCARdS | Duotronic | Web | ESP32 | CSS |
|---|---|---|---|---|---|
| Blink, dims to | 30% | 30% for items, 0% for its own class | 15% | Outline of the shape | 40% |
| Blink, rate | 0.42 Hz | 0.42 Hz for items. 0.29, 0.5 or 1 Hz | 0.5, 1 or 2 Hz | 1 Hz | 1 Hz |
| Blink, change | Fade | Fade for items, hard for its own class | Hard | Hard | Fade |
| Strobe | To 0%, 5 Hz | To 0%, 5 Hz | None | None | None |
| Pulse | To 140%, 0.42 Hz | To 140%, 0.42 Hz for items. Its own class dims | To 135%, 1 Hz, on the frame in an alert | None | None |
| Two colors in turn | None noted | None noted | 0.83 Hz | None noted | None noted |
| Alert symbol | A sweep of light, every 2 s | A sweep of light, every 2 s | None | None | None |
| Change of screen | Entrances are optional | None noted | 0.28 s for each part, 0.06 s apart | 0.3 to 0.8 s in its guide, 2.4 s in its code | None noted |

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| How a blink changes | LCARdS and CSS fade between bright and dim, and Duotronic's items follow LCARdS. Web and ESP32 switch hard, as does Duotronic's own class. Web forbids fades | Either, but only one on a screen (M2) |
| How fast a blink or pulse is | The vocabulary first said around 0.5 to 1 Hz. LCARdS's default is a little slower, at 0.42 Hz. Duotronic's slow class is 0.29 Hz. Web's fast one is 2 Hz | 0.4 to 1 Hz (M2, M4) |
| Easing | Web moves everything at a constant speed and forbids easing. ESP32 slows its bars as they arrive. LCARdS and Duotronic ease their pulse | Either. The order and the times are what matter (M8) |
| The frame in an alert | Web pulses the whole frame at 1 Hz. LCARdS changes the colors and lets the alert symbol move. Duotronic also moves only the symbol | The frame may pulse as one (M10) |
| Blinking with reduced motion | Web keeps its blinks, because they carry a state. LCARdS and Duotronic stop them, unless the designer has marked one as essential | They stop, unless marked essential (M11) |
| A pressed control | Web turns it bright. Duotronic darkens it to 80 to 85% | Either, as long as it is immediate (M9) |
