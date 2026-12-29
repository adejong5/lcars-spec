# Sound

What sounds mean, and when they play. No recording from a show is included or needed. Each sound is
described by its pitch, length and pattern, so that it can be made from a plain tone.

### U1. Sounds are short, clean and few

A sound for a press should last 40 to 150 milliseconds, and be a plain tone between 800 and 2400 Hz.
Each sound must have one meaning, and the set should be small.

- **Why:** a short, high tone is heard without being listened to. A long one wears people out.
- **From:** ESP32 for the range and the single meaning. Web and ESP32 for the length.
- **Standing:** Proposed.

### U2. A sound is never the only sign

Everything a sound says must also be shown on the screen.

- **Why:** the sound may be off, the room may be loud, and some people do not hear it.
- **From:** This specification, to match [C7](color.md#c7-color-is-never-the-only-sign).
- **Standing:** Proposed.

### U3. Sound can be turned off, by kind

A viewer must be able to turn off all sound, and should be able to turn off sounds for presses
without turning off those for alerts. The volume should be adjustable. Each device should keep its
own setting. At first, sounds for presses must be off, and sounds for alerts must be on.

- **Why:** a kitchen and a bedroom need different answers. An alert should be heard, while a beep at
  every press is a matter of taste.
- **From:** LCARdS.
- **Standing:** Proposed. Which sounds start on is adopted, and was a
  [settled conflict](#settled-conflicts).

### U4. These events have sounds

| Event | Sound | From |
|---|---|---|
| **Press** | One tone at about 1600 to 1760 Hz, 50 to 60 ms | Web, ESP32 |
| **Done** | Two tones that rise, from 1200 to 1800 Hz, 60 and 80 ms | ESP32. Web uses one higher tone, at 2200 Hz |
| **Refused, or moving between screens** | One low tone at about 900 Hz, 80 to 90 ms. Its meaning is [open](#where-the-sources-disagree) | Web, ESP32 |
| **Warning** | Three equal tones at 1400 Hz, 50 ms each, 30 ms apart | ESP32 |
| **Red alert** | A tone that climbs from 600 to 900 Hz and falls back, over 0.8 seconds | Web |
| **Started up** | Four tones that rise, 880, 1320, 1760 and 2200 Hz, in about a third of a second | ESP32 |

A tone may stay at one pitch, or fall quickly to about 60% of it. ESP32 does the first, with a square
wave. Web does the second, with a softer sine wave.

- **Why:** the pattern carries the meaning. Rising says yes, low says no, and repeated says look.
- **Standing:** Proposed, as a combination of the two.

### U5. Dragging, hovering and changing values are silent

A slider may sound when it is taken and when it is let go, but not at each step. Readings that change
must be silent.

- **Why:** a screen with fifty readings would never stop.
- **From:** LCARdS for the slider, whose own sounds leave the steps silent. The rest is this
  specification's own. LCARdS can also sound on hover.
- **Standing:** Proposed.

### U6. An alert sounds when it starts, and then lets people think

An alert should sound when it starts and when it ends. If it repeats, it should stop after a short
while or as soon as someone answers it. A screen is not a smoke alarm, and must not take the place of
one.

- **Why:** people have to talk to each other during an alert.
- **From:** LCARdS for a sound at the start and the end. The rest is this specification's own.
- **Standing:** Proposed.

## Where the sources disagree

This is open until the maintainer chooses.

| Topic | Positions |
|---|---|
| What the low tone means | ESP32 uses it for moving to another screen. Web uses it for a press that was refused |

## Settled conflicts

The maintainer's choices, with the positions that were considered.

| Topic | Positions | Choice |
|---|---|---|
| Sound at first | LCARdS is silent until someone turns sound on. ESP32 and Web sound on every press, unless the maker leaves it out | Off, except for alerts (U3) |
