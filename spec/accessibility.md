# Accessibility

What a screen needs so that everyone can use it. Most of these rules live in other chapters, and
are gathered here so that they can be checked in one pass. The four requirements come after the table.

## The rules in one place

| Need | Rule | Limit |
|---|---|---|
| **Contrast** | [C8](color.md#c8-usable-controls-have-a-contrast-of-at-least-45-to-1) | The text of usable controls at least 4.5:1 |
| **Color vision** | [X7](#x7-on-a-readout-color-is-never-the-only-sign) | On a readout, color is never the only sign |
| **Text size** | [T5](typography.md#t5-text-is-never-smaller-than-its-reader-can-see) | Set by the distance: at 2 m, a cap height of at least 8.7 mm |
| **Touch size** | [B5](components/README.md#size-to-press) | At least 8 mm each way |
| **Flash safety** | [M5](motion.md#m5-fast-flashing-has-a-size-limit) | Above three flashes a second, small parts only |
| **Less motion** | [M11](motion.md#m11-a-calmer-screen-keeps-every-reading) | In a calmer form of a screen, no reading is lost |
| **Blinking text** | [M2](motion.md#m2-a-blink-stays-readable-while-dim) | Never dims below 15% |
| **Telling controls apart** | [B4](components/README.md#control-or-readout) | By group and by name |
| **Sound** | [U2](sound.md#u2-a-sound-is-never-the-only-sign) | Never the only sign |

An alert changes every color, so contrast must be checked in each alert as well as at rest.

## Requirements

A working screen must meet four requirements. The first is
[C8](color.md#c8-usable-controls-have-a-contrast-of-at-least-45-to-1):
the text of every control that is active and can be used has a contrast of at least 4.5:1. The other
three are here.

### X5. Text is stored in normal case and drawn in capitals

Where the rules call for capitals, the text must be stored in its normal case, so that a screen reader
finds it that way, and only drawn in capitals.

- **Why:** some readers spell out words in capitals letter by letter.
- **From:** the maintainer.
- **Standing:** Adopted. [L6](principles.md#l6-text-is-condensed-capitals) says which text is in capitals.

### X6. The current control and page stand out

The current control and the current page must look visibly different from the others.

- **Why:** the reader has to see where they are, and what a press will act on.
- **From:** the maintainer.
- **Standing:** Adopted. In a sidebar, the block of the current screen takes the accent
  ([N3](interaction.md#n3-every-screen-can-be-reached-from-every-other)).

### X7. On a readout, color is never the only sign

A state or a level on a [readout](vocabulary.md#the-parts) must also be shown by a word, a number, a shape or a place. A control
shows its state without text ([B2](components/README.md#showing-the-state)). Gold beside
red-orange and pale blue beside lilac are the pairs most easily confused.

- **Why:** many people cannot tell some of these colors apart, and a screen may be seen in poor
  light.
- **From:** Web. The maintainer for the exception.
- **Standing:** Adopted. It was C7, in the chapter on color.

The ids X1 to X4 belonged to rules about keyboards and screen readers, which were removed.
