# Minor and unread sources

Sources that are short, are about LCARS without being guides, or could not be read. They
are not in the master tables.

## Read, and short

| Source | What it is | What it has | What it is missing |
|---|---|---|---|
| [*Make It So*, chapter 3](https://gizmodo.com/5945379/consider-these-crucial-star-trek-lessons-before-creating-your-next-user-interface) | An excerpt of the 2012 book by Nathan Shedroff and Christopher Noessel on interface lessons from science fiction | Origin of the backlit panels; frames along a perpendicular grid; the typeface named as Swiss 911 Ultra Compressed; flat pastel colour; how the Enterprise and TCARS variants differ | Measurements, colour values, component rules. It is commentary, not guidance |
| [Telerik LKARS case study](https://www.telerik.com/blogs/case-study-building-design-system-kendoreact) | A blog post on building an LCARS-like theme for a component library | Four traits: palette, capitals, very rounded shapes with sharp corners only inside a rounded shape, and layouts bounded by a container with a left sidebar. Notes that the container rule cannot be a token | Any numbers. Spacing is not discussed |
| [Project RITOS](https://www.mewho.com/ritos/) | An interactive showcase of the Lower Decks look by meWho | A reference to look at. Uses the Oswald typeface. Carries a non-affiliation notice | Written rules, colour values, a license for the code |
| [thelcars.com](https://www.thelcars.com) | A site with a downloadable LCARS-inspired page template | The template. HA-LCARS and LCARS-ESP32 both credit its colour page for their palettes | Written rules on the home page. The colour page could not be read |

## Not read

| Source | What is known | Why it was not read |
|---|---|---|
| [thelcars.com colour guide](https://www.thelcars.com/colors.php) | Cited by two projects as the source of their palettes and of a font choice | The page failed to load |
| Bracercom LCARS guideline | A fan analysis from about 2010, described by a blog at the time as very detailed. One rule survives in that blog: the frame always turns from thick to thin, and is never the same thickness after a turn. The number of frame segments follows the number of options shown | The site appears to be gone. Only a [blog post about it](https://jerz.setonhill.edu/blog/2010/06/19/lcars_guideline/) was found |
| [LCARS Study](https://www.scribd.com/document/907412350/STAR-TREK-LCARS-STUDY) | A study written for a game studio. Its summary covers how the look evolved, curves with angular accents, flat colour and an icon style | Behind a document host. Only the search summary was seen |
| [LCARS SDK elbow geometry discussion](https://github.com/Aricwithana/LCARS-SDK/issues/4) | Cited by LCARS-ESP32 for elbow curves and element proportions | Not opened |
| *Star Trek: The Next Generation Technical Manual* (Sternbach and Okuda, 1991) | The in-universe description of LCARS, by its designer | A printed book |

## Implementations without design guidance

Looked at and left out, because their documentation is about installing and using them:
[louh/lcars](https://github.com/louh/lcars), [TEParsons/LCARS](https://github.com/TEParsons/LCARS),
[lcarsde](https://github.com/lcarsde) and [ha-lcars-panel](https://github.com/douglampe/ha-lcars-panel).

## A format, not an LCARS source

The [Design Tokens Format Module](https://www.designtokens.org/tr/2025.10/) of the Design
Tokens Community Group reached its first stable version in October 2025. It is a
vendor-neutral file format for colours, sizes and type. No LCARS source uses it.
