# Themes

One file per theme. Each lists the theme's colors by name, their values, and the source
images each color is seen in.

The [vocabulary](../spec/vocabulary.md#color) calls such a list a palette, and a theme the
assignment of its colors to roles. These files hold the colors only. The roles are in
[Color](../spec/color.md#roles-in-each-theme).

**Six colors have been matched to an image,** three each in [TNG 2357](tng-2357.md) and
[TNG 2369](tng-2369.md). All are approximate.
Every value was copied from another project's palette, and none of those projects says which image a
color came from. A color with no known image reads "Unsourced" under "Seen in". That is not a fault:
an image demonstrates a color, and a color does not need one.

| Theme | Colors | Values from | Matched to an image |
|---|---|---|---|
| [TNG 2357](tng-2357.md) | 9 | trekcolors | 3 |
| [TNG 2369](tng-2369.md) | 8 | trekcolors | 3 |
| [TNG 2375](tng-2375.md) | 8 | trekcolors | 0 |
| [TNG 2379](tng-2379.md) | 8 | trekcolors | 0 |
| [Classic](classic.md) | 15 + 24 | TheLCARS.com, Duotronic LCARS | 0 |
| [Nemesis Blue](nemesis-blue.md) | 20 | TheLCARS.com | 0 |
| [Lower Decks](lower-decks.md) | 7 | TheLCARS.com | 0 |
| [Lower Decks PADD](lower-decks-padd.md) | 9 | TheLCARS.com | 0 |
| [Picard](picard.md) | 13 | TheLCARS.com | 0 |
| [Voyager](voyager.md) | 17 | TheLCARS.com | 0 |

## The columns

| Column | What it holds |
|---|---|
| **Name** | The name the source gives the color. The same name can have another value in another theme |
| **Hex, RGB** | The value in sRGB. The hex value is the one copied, and is kept in the theme's [token file](../tokens/README.md). Every other column is worked out from it |
| **HSL** | Hue in degrees, saturation, lightness |
| **OKLCH** | Lightness, chroma, hue in degrees. Close numbers here mean colors that look alike |
| **RGB565** | The 16-bit value for embedded displays |
| **Contrast** | The contrast ratio with black, rounded down. It is the same for black text on the color and for text in that color on black. The text of a usable control needs 4.5 ([C8](../spec/color.md#c8-usable-controls-have-a-contrast-of-at-least-45-to-1)) |
| **Seen in** | The ids of the [library images](https://github.com/adejong5/lcars-spec/blob/main/library/README.md) that show the color, each with where in the picture and the approximate value measured there. "Unsourced" means none is known |

## Adding a sighting

1. Give the image a row in the [library](https://github.com/adejong5/lcars-spec/blob/main/library/README.md).
2. Measure a flat, evenly lit part of the block, away from its edges, and take the median of
   the pixels.
3. Find the theme color it stands for, as described under
   [What counts as a match](#what-counts-as-a-match).
4. Write it in "Seen in" as the image's id, the part and the measured value, marked as
   approximate: `voy-the-swarm-1`, upper elbow, about `#RRGGBB`.
5. Leave the theme's own value alone. A measured value never replaces it.

### What counts as a match

A match is approximate. The lighting of the scene, the camera, the grade, the compression and
the TV or monitor it was captured from all shift a color, so a measured value is not expected
to equal the theme's.

- **Compare hue first.** Lightness and chroma shift most with lighting and display. The OKLCH
  column makes the comparison easier.
- **Compare the colors of one image with each other.** Lighting tends to shift a whole screen
  the same way. If every block is a little warm or dim, allow for that before matching.
- **Pick the nearest color in the theme.** If two are about as near, list the sighting under
  both and add "or" and the other's name.
- **If nothing in the theme is near,** record no match. Note the color under the image's entry in
  the [library](https://github.com/adejong5/lcars-spec/blob/main/library/README.md), since it may be one the theme is missing.

There is no numeric limit for "near" yet. One can be set once there are images to test it on.

A color is matched only by looking at the image. A project saying that a palette belongs to
a show is not a sighting.

## Left out

- **Palettes without color names.** trekcolors also has First Contact, Nemesis, NX-01, 23rd
  and 29th century, red alert and Cardassian palettes, as values only.
- **HA-LCARS's themes.** They assign one shared palette to roles and cite no source images.
