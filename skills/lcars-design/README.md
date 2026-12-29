# LCARS screen design skill

A skill for AI agents that designs and reviews LCARS screens, following this specification. It works
for any toolkit: it gives a design sheet and a drawing, and leaves the code to whoever builds the screen.

It is in the [Agent Skills](https://agentskills.io) format. To use it, copy this whole folder to where
your agent looks for skills. For Claude Code that is `~/.claude/skills/`, or `.claude/skills/` in a project.

## What to ask it

- "Plan LCARS panels for the house."
- "Design an LCARS screen for the garage. It is a 10-inch tablet, read from a meter away."
- "Turn this dashboard into an LCARS screen."
- "Does this look right?", with a drawing or a screenshot.
- "Test my app against the LCARS specification." Every review of a whole screen gives a match percentage and
  a badge for the project's readme.
- "How should I show a battery level?"

## What is in it

| | |
|---|---|
| `SKILL.md` | The steps for each job |
| `scripts/measure.py` | Measures contrast, sizes and part counts in an SVG drawing |
| `scripts/badge.py` | Works out the match percentage, and draws the [badges](https://github.com/adejong5/lcars-spec/tree/main/badge) for a readme |
| `scripts/embed_font.py` | Puts the typeface Antonio inside an SVG drawing, so that it looks the same everywhere |
| `assets/` | A cut-down copy of [Antonio](https://github.com/googlefonts/antonioFont), and its [license](assets/antonio-OFL.txt) |
| `references/` | A copy of the specification, themes and tokens. Do not edit it: change the original, and run `python3 tools/skill.py` |

The credits in each reference file go with the copy. See the [attributions](https://github.com/adejong5/lcars-spec#attributions).
