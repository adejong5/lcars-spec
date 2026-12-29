# Badge

A badge for a project's readme. It says that the project was tested against this specification, and how
well it matches. There are two styles, in the colors of the [theme](../themes/README.md) that was
tested. The whole badge is a link to this repository. These examples have made-up results.

**Plaque,** with every detail:

[![Example plaque: 95% match with lcars-spec, 43 of 45 checks passed, Console level, 1 January 2027](plaque.svg)](https://github.com/adejong5/lcars-spec)

**Meter,** on one line, with one step lit for each full 10%, then the percentage, level, theme and date:

[![Example meter: 95% match with lcars-spec, Console level, TNG 2369 theme, 1 January 2027](meter.svg)](https://github.com/adejong5/lcars-spec)

## Make one

You need Python 3 and a copy of this repository.

1. Choose a level, and go through its checks in [Conformance](../spec/conformance.md). Note the rule id of
   each check that fails or that you did not look at, and of each that
   [does not apply](../spec/conformance.md#match-percentage).
2. Run the script from the top folder of this repository, with your own results:

   ```sh
   python3 tools/badge.py --style plaque --level console --look classic --theme "TNG 2369" \
       --skip U1 U5 U6 --fail N2 X6 --out lcars-badge.svg
   ```

   It counts the checks, works out the [percentage](../spec/conformance.md#match-percentage) and draws the
   badge. Use `--style meter` for the other style, and `--date 2027-01-31` if you did not check today.

   The badge takes its colors from the theme's file in [`tokens/`](../tokens/README.md). If your theme is
   not one of those, it has the colors of TNG 2369.
3. Put `lcars-badge.svg` in your project, next to its readme.
4. Paste the lines that the script prints into the readme. The first is the badge, which links to this
   repository. The second is the [statement](../spec/conformance.md#saying-so) that goes with it, and it
   names the rules that failed.

Make a new badge when your screens change, or when you check against a newer version of the
specification.

## What it means

The result is the project's own. Nobody here checks or approves it, so do not describe a project with
the badge as certified or approved.
