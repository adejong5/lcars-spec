# lcars-spec

An unofficial, implementation-agnostic specification of the LCARS design language

## Disclaimer

This project is a non-commercial fan production. Star Trek and all related
marks, logos, and characters are solely owned by CBS Studios Inc. This fan
production is not endorsed by, sponsored by, nor affiliated with CBS,
Paramount Pictures, or any other Star Trek franchise.

No commercial exhibition or distribution is permitted. No alleged independent
rights will be asserted against CBS or Paramount Pictures. This work is
intended for personal and recreational use only.

## What this is

A written specification of the LCARS look and of how to design working screens in it,
stated so that any implementation can follow it: a web stylesheet, a native app, an
embedded display or a printed panel. It says what a thing is and how it is measured,
not how one toolkit draws it.

It exists because the guidance available today is spread across projects, and each
piece is tied to one platform or one author's app. The survey in
[`existing-specs/`](existing-specs/README.md) records what each of them covers and
what none of them does.

## Status

Early. The repository holds the survey of existing work and nothing normative yet.

| Part | State |
|---|---|
| [Survey of existing specifications](existing-specs/README.md) | First pass, 26 December 2026 |
| Typography | Drafted in [dlcars issue 132](https://github.com/adejong5/dlcars/issues/132), not yet moved here |
| Everything else | Not started |

## Layout

```text
README.md            this file
existing-specs/      one file per existing guide or spec, and the master table
```

Specification chapters will sit beside `existing-specs/` as they are written.

## Relation to Duotronic LCARS

[Duotronic LCARS](https://github.com/adejong5/dlcars) is one implementation. Its design
docs are surveyed here like any other source. Rules that are about LCARS belong in this
repository; rules that are about Duotronic LCARS's components and site file stay there.

## License

No license has been chosen yet. Until one is added, the text is all rights reserved.
