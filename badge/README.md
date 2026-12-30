# Badge

A badge for a project's readme. It says that the project was tested against this specification, and how
well it matches. There are three styles, in the colors of the [theme](../themes/README.md) that was
tested. The whole badge is a link to this repository. These examples have made-up results.

**Plaque,** with every detail:

[![Example plaque: 95% match with lcars-spec, 47 of 49 checks passed, Console level, 1 January 2027](lcars-plaque.svg)](https://github.com/adejong5/lcars-spec)

**Meter,** on one line, with one step lit for each full 10%, then the percentage, level, theme and date:

[![Example meter: 95% match with lcars-spec, Console level, TNG 2369 theme, 1 January 2027](lcars-meter.svg)](https://github.com/adejong5/lcars-spec)

**Summary,** for a project with several looks, themes or examples. Each test has a row, in the colors of its
own theme, and the large number is the range from the lowest result to the highest:

[![Example summary of three tests against lcars-spec: Bridge, Console level, 95% match; Engineering, Console level, 87% match; Poster, Look level, 100% match](lcars-summary.svg)](https://github.com/adejong5/lcars-spec)

## Make one

**With an AI agent:** ask it to review your screens with the [design skill](../skills/lcars-design/README.md).
Every review of a whole screen ends with the badges and the text for your readme.

**By hand,** with Python 3 and a copy of this repository:

1. Choose a level, and go through its checks in [Conformance](../spec/conformance.md). Note the rule id of
   each check that fails, of each that could not be judged, and of each that
   [does not apply](../spec/conformance.md#match-percentage). Contrast, and some motion, has
   [a result for each alert](../spec/conformance.md#alerts-in-the-count).
2. Run the script from the top folder of this repository, with your own results:

   ```sh
   python3 skills/lcars-design/scripts/badge.py --level console --look classic --theme "TNG 2369" \
       --skip U1 U5 U6 --fail N2 C9:black --unchecked M9 --out-dir results
   ```

   It counts the checks, works out the [percentage](../spec/conformance.md#match-percentage) and draws a
   plaque and a meter. `C9:black` is the contrast in black alert alone, and `C9` is all five alerts. If a
   motion check has a result for each alert, name it after `--alert-motion`. Add `--date 2027-01-31` if you did not check today.
3. For a summary, put the tests in a file like [`tests.json`](tests.json), which made the example above:

   ```sh
   python3 skills/lcars-design/scripts/badge.py --tests badge/tests.json --out-dir results
   ```

Then, either way:

1. Put the badge you want, such as `lcars-plaque.svg`, in your project, next to its readme.
2. Paste the line for that badge into the readme. It holds the link to this repository.
3. Paste the [statement](../spec/conformance.md#saying-so) below it. It names the rules that failed and
   the checks that could not be judged.

The badge takes its colors from the theme's file in [`tokens/`](../tokens/README.md). If your theme is not
one of those, give its own colors with `--colors`, or as `colors` in the file. `--help` shows how.

Make a new badge when your screens change, or when you check against a newer version of the
specification.

## What it means

The result is the project's own. Nobody here checks or approves it, so do not describe a project with
the badge as certified or approved.
