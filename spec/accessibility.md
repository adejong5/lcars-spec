# Accessibility

What a screen needs so that everyone can use it. Most of these rules live in other chapters, and
are gathered here so that they can be checked in one pass. This chapter adds the rules for screen
readers.

## The rules in one place

| Need | Rule | Limit |
|---|---|---|
| **Contrast** | [C8](color.md#c8-text-has-a-contrast-of-at-least-45-to-1) | Text at least 4.5:1 |
| **Color vision** | [C7](color.md#c7-color-is-never-the-only-sign) | Color is never the only sign |
| **Text size** | [T5](typography.md#t5-text-is-never-smaller-than-its-reader-can-see) | Set by the distance: at 2 m, a cap height of at least 8.7 mm |
| **Touch size** | [B5](components/README.md#size-to-press) | At least 8 mm each way |
| **Flash safety** | [M5](motion.md#m5-fast-flashing-has-a-size-limit) | Above three flashes a second, small parts only |
| **Less motion** | [M11](motion.md#m11-motion-can-be-turned-down) | Follow the viewer's or the device's setting |
| **Blinking text** | [M2](motion.md#m2-a-blink-stays-readable-while-dim) | Never dims below 15% |
| **Telling controls apart** | [B4](components/README.md#control-or-readout) | By group and by name |
| **Sound** | [U2](sound.md#u2-a-sound-is-never-the-only-sign) | Never the only sign |

An alert changes every color, so contrast must be checked in each alert as well as at rest.

## Screen readers

Whether a screen has a screen reader is a detail of the implementation. These rules apply only where
there is one. The ids X1 and X2 belonged to rules about keyboards, which were removed.

### X3. A screen reader gets names and states, and no decoration

Every control and reading must give a screen reader its name, its value and its state. Filler blocks,
codes and cascades must be hidden from it. A drawing needs a sentence that says what it shows.

- **Why:** a screen has 50 to 90 parts, and most of the filler would be read aloud as numbers.
- **From:** Duotronic.
- **Standing:** Adopted.

### X4. Alerts are announced

The start and the end of an alert should be announced by a screen reader, with the cause. Ordinary
changes of a value should not be.

- **Why:** the change of color says nothing to someone who cannot see it, and a voice that reads
  every tick is useless.
- **From:** This specification.
- **Standing:** Adopted.

### X5. Capitals are for the eye only

Where a screen reader is in use, text should be stored in ordinary case and drawn in capitals.

- **Why:** some readers spell out words in capitals letter by letter.
- **From:** This specification.
- **Standing:** Adopted.
