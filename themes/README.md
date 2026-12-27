# Themes

One file per theme. Each lists the theme's colours by name, their values, and the source
images each colour is seen in.

The [vocabulary](../spec/vocabulary.md#colour) calls such a list a palette, and a theme the
assignment of its colours to roles. These files hold the colours only. No roles are assigned yet.

**No colour here has been matched to a source image yet.** Every value was copied from another
project's palette, and none of those projects says which image a colour came from. "Seen in"
therefore reads "Unsourced" throughout.

| Theme | Colours | Values from | Matched to an image |
|---|---|---|---|
| [TNG 2357](tng-2357.md) | 9 | trekcolors | 0 |
| [TNG 2369](tng-2369.md) | 8 | trekcolors | 0 |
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
| **Name** | The name the source gives the colour. The same name can have another value in another theme |
| **Hex, RGB** | The value in sRGB. The hex value is the one copied; every other column is worked out from it |
| **HSL** | Hue in degrees, saturation, lightness |
| **OKLCH** | Lightness, chroma, hue in degrees. Close numbers here mean colours that look alike |
| **RGB565** | The 16-bit value for embedded displays |
| **Seen in** | The ids of the [source images](source-images.md) that show the colour, each with where in the picture and the value measured there. "Unsourced" means none is known |

## Adding a sighting

1. Give the image a row in [`source-images.md`](source-images.md).
2. Measure a flat, evenly lit part of the block, away from its edges, and take the median of
   the pixels.
3. Write it in "Seen in" as the image's id, the part and the measured value:
   `voy-the-swarm-1`, upper elbow, `#RRGGBB`.
4. Leave the listed value alone. A screengrab is changed by the set's lighting, the film or
   tape, the grade and the compression, so a measured value differs from the one the artist
   chose. Record both.

A colour is matched only by looking at the image. A project saying that a palette belongs to
a show is not a sighting.

## Left out

- **Palettes without colour names.** trekcolors also has First Contact, Nemesis, NX-01, 23rd
  and 29th century, red alert and Cardassian palettes, as values only.
- **HA-LCARS's themes.** They assign one shared palette to roles and cite no source images.
