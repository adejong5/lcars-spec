# Alerts and states

How a screen says that something is wrong, and how it says that it does not know. The colors of an
alert are in [Color](color.md#alerts), and its motion in
[Motion](motion.md#alerts-and-reduced-motion).

## Three sizes of trouble

### A1. The size of the sign matches the size of the trouble

| Trouble | Sign |
|---|---|
| **A value is past its limit** | The value takes the alert color, where it stands |
| **A part has failed or needs a person** | Its status light, callout or tile takes the accent or the alert color, and may blink. Its name says what is wrong |
| **Everyone must act or know** | An alert, on the whole screen |

A screen must not go to an alert for something that concerns only one part.

- **Why:** a screen that turns red for a low battery is ignored when it turns red for a fire.
- **From:** LCARdS and Duotronic for the parts. The three sizes set side by side are this
  specification's own.
- **Standing:** Adopted.

## Alerts

### A2. Red means act now, and yellow means be ready

| Alert | Means | Everyday example |
|---|---|---|
| **Red** | Act now | Smoke, a break-in, water on the floor |
| **Yellow** | Be ready | A storm warning, a door left open at night |
| **Blue, gray, black** | Set by the designer, and written down | The house is empty, the power is out, a film is on |

- **Why:** the two that matter most should mean the same everywhere.
- **From:** This specification. The sources give the colors and leave the meanings to the user.
- **Standing:** Adopted.

### A3. An alert says what it is in words

An alert must show its name, such as RED ALERT, and should show its cause in a few words. The name
may be a large symbol over the screen, or a band across it.

- **Why:** a red screen says that something is wrong, but not what. It also says nothing to someone
  who cannot see red.
- **From:** LCARdS and Duotronic for the symbol, the band and the message.
- **Standing:** Adopted.

### A4. An alert does not hide the way to act on it

The symbol must be easy to put away, and must not cover the controls that answer the alert for
longer than it takes to read it. Putting the symbol away hides it on that screen only. The colors
stay until the alert is over.

- **Why:** the screen is needed most during an alert. One person's tap should not end it for the
  rest of the house.
- **From:** LCARdS, where this is one of several settings, and Duotronic. The rest is this
  specification's own.
- **Standing:** Adopted.

### A5. An alert shows on every screen

An alert should show on all the screens of a set together, and end on all of them together. A screen
that is opened during an alert must show it.

- **Why:** two screens that disagree are worse than none.
- **From:** LCARdS and Duotronic for all the screens at once. In both, a screen opened during an
  alert shows its colors only if a setting is on. That it must is this specification's own.
- **Standing:** Adopted.
- **Differs in:** [`ds9-starship-down-1`](https://github.com/adejong5/lcars-spec/blob/main/library/stills/ds9-starship-down-1.md), which shows no sign of the red alert
  that other screens on the same ship show.

## Not knowing

### A6. A missing value shows dashes

A value that is missing or unavailable must show dashes in place of the number, and keep its name
and its unit. It must not show zero, or the last value with nothing to mark it.

- **Why:** zero is a reading. A blank looks like a fault in the screen.
- **From:** Duotronic for the dashes.
- **Standing:** Adopted.

### A7. A screen that has lost its source says so

When a screen no longer receives values, it should say so over the whole screen within a few seconds,
and clear the notice by itself when the values return. LCARdS waits 2.5 seconds, so that a short
break passes unseen. Controls should not appear to work in the meantime.

- **Why:** a screen that looks alive and is not is the most dangerous state of all.
- **From:** LCARdS. The last sentence is this specification's own.
- **Standing:** Adopted.
- **Note:** this rule is helpful, but the shows do not support it. There are many cases where a control
  is visible as usual, and only when it is pressed does the crew find that the item is "not responding".

### A8. An old value is marked

A value that should have changed by now, and has not, should be dimmed and show its age, such as
`4 H AGO`.

- **Why:** a sensor with a flat battery often keeps its last reading for good.
- **From:** This specification. No source covers it.
- **Standing:** Adopted.

## All the states together

| State | Color | Word or mark on a readout |
|---|---|---|
| **On** | The accent | ON, or the state's own word |
| **Off** | A dim color of the frame | OFF |
| **Unavailable** | Darker than off | Dashes, or UNAVAILABLE |
| **Old** | The value's own color, dimmed | Its age |
| **Past its limit** | The alert color | The number, and a word such as HIGH |
| **Whole screen cut off** | A notice over the screen | What was lost |

A pill or other button has no word for its state ([B2](components/README.md#showing-the-state)).
