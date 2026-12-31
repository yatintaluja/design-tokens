# Design tokens

Version 1.0.0. MIT, like the projects it serves.

Colour, type, space and shape for the pages, as one small package a static site
can include with a single stylesheet. No build step, no bundler, no package
manager, because none of these pages has one.

```
design-system.css   include this one file
tokens.css          the variables (colour, type, space, shape)
base.css            element defaults: type, links, focus, skip link
components.css      header, footer, card, button, and the three states
tokens.json         the same values, machine readable
preview.html        every token and component in use, light and dark
check-contrast.py   measures every pair and fails if one drops below AA
build-preview.py    rebuilds preview.html with the measured tables
```

## How a site uses it

Add one link and, if the page has a theme switch, set the attribute:

```html
<link rel="stylesheet" href="design-system.css">

<html data-theme="dark">        <!-- or "light"; omit and the OS decides -->
```

Then use the tokens in the page's own CSS. A page should not restate colours,
sizes or radii; if it needs a value that is not a token, that is a sign the
token set is missing something.

### Pinning a version

These are static pages, so pinning is copying or linking a fixed path:

- **Copy** the folder into the site at the version you want. This is the
  simplest and the one to use by default. The version is whatever commit the
  copy came from.
- **Link** a pinned raw URL, for example
  `https://raw.githubusercontent.com/<owner>/<repo>/v1.0.0/tokens.css`, if you
  would rather update sites centrally. It costs a third party dependency on
  every page load, so only do it where that is acceptable.

Either way, a site records the version it uses in its own README, and a version
bump is a deliberate edit, not a silent drift.

## The rules this follows

1. **One accent.** Deep and confident, not a palette of five. The accent is for
   links, the primary button and the header panel; nothing else.
2. **The ground stays quiet.** Warm paper in light, near black green in dark. It
   is the data and the accent that carry weight.
3. **WCAG 2.2 AA is the floor, measured rather than asserted.** Every text on
   background pair is computed by `check-contrast.py`; the tables below are its
   output, and the script exits non-zero if a pair falls below its threshold.
4. **No fractional type.** Eight steps, whole pixels at the default size, in rem
   so a reader's own font size still scales the page.
5. **Two radii plus a pill.** Not six.
6. **44px minimum for anything you press.** WCAG asks for 24; the comfort
   standard is 44, and a phone reader is the common case.

## Where the palette comes from

Not a blank canvas. The values are derived from the palette the AQI map already
ships, which is the closest thing to an established identity in the projects:

| Token | Light | Source in the AQI page |
|---|---|---|
| `--bg` | `#f1ebdd` | `--paper` |
| `--surface` | `#fffaf0` | `--card` |
| `--text` | `#222a22` | `--ink` |
| `--text-muted` | `#4f5c4f` | `--muted` |
| `--heading`, `--accent` | `#193b2e` | `--forest` |
| `--accent-ink` | `#fff9e9` | `--cream` |
| `--border` | `#cfc5ad` | `--line` |
| `--panel` | `#193b2e` | `--panel` |
| `--positive` | `#2f6b46` | `--good` |
| `--warning` | `#7a5a12` | `--moderate`, darkened to clear 4.5:1 |
| `--critical` | `#8f3220` | `--bad` |

Two deliberate departures: the warning colour is darker than the page's
`--moderate` band so that it passes as text rather than only as a fill, and the
dark theme's header uses a quieter panel (`#1c2b21`) instead of the accent, so
the top of a dark page is not a bright band.

## Type scale

| Token | Size | Pixels | Used for |
|---|---|---|---|
| `--fs-8` | 2.5rem | 40 | display number |
| `--fs-7` | 2rem | 32 | page heading |
| `--fs-6` | 1.5rem | 24 | section heading |
| `--fs-5` | 1.25rem | 20 | small heading |
| `--fs-4` | 1.125rem | 18 | lead paragraph |
| `--fs-3` | 1rem | 16 | body |
| `--fs-2` | .875rem | 14 | metadata, captions |
| `--fs-1` | .75rem | 12 | micro labels |

Line height: 1.15 tight for headings, 1.35 snug, 1.6 body. Measure 68ch.

## Space and shape

Space is a 4px base with eight steps: 4, 8, 12, 16, 24, 32, 48, 64
(`--space-1` to `--space-8`). Radii are `--radius-sm` 3px, `--radius-md` 10px
and `--radius-pill` for buttons and chips.

## Contrast, measured

Produced by `python3 check-contrast.py` against `tokens.css`. Body text needs
4.5 to 1; large text and non-text UI that carries meaning need 3 to 1. The
hairline is decorative and has no threshold, so it is reported without one.

### light
| Pair | Ratio | Minimum | Result |
|---|---|---|---|
| Body text on page ground | 12.42:1 | 4.5:1 | pass |
| Body text on surface | 14.19:1 | 4.5:1 | pass |
| Body text on raised surface | 14.51:1 | 4.5:1 | pass |
| Muted text on page ground | 5.94:1 | 4.5:1 | pass |
| Muted text on surface | 6.78:1 | 4.5:1 | pass |
| Muted text on raised surface | 6.93:1 | 4.5:1 | pass |
| Heading on page ground | 10.35:1 | 3.0:1 | pass |
| Heading on surface | 11.83:1 | 3.0:1 | pass |
| Link (accent) on page ground | 10.35:1 | 4.5:1 | pass |
| Link (accent) on surface | 11.83:1 | 4.5:1 | pass |
| Link hover on page ground | 7.50:1 | 4.5:1 | pass |
| Button label on accent | 11.71:1 | 4.5:1 | pass |
| Button label on accent hover | 8.48:1 | 4.5:1 | pass |
| Pressed theme label on accent ink | 11.71:1 | 4.5:1 | pass |
| Header text on header panel | 11.71:1 | 4.5:1 | pass |
| Pressed theme label on header panel | 11.71:1 | 4.5:1 | pass |
| Positive on page ground | 5.33:1 | 4.5:1 | pass |
| Positive on surface | 6.09:1 | 4.5:1 | pass |
| Warning on page ground | 5.36:1 | 4.5:1 | pass |
| Warning on surface | 6.12:1 | 4.5:1 | pass |
| Critical on page ground | 6.68:1 | 4.5:1 | pass |
| Critical on surface | 7.63:1 | 4.5:1 | pass |
| Hairline on page ground (decorative, no threshold) | 1.44:1 | none | decorative |
| Strong border on page ground (non-text) | 3.54:1 | 3.0:1 | pass |
| Focus ring on page ground (non-text) | 7.50:1 | 3.0:1 | pass |
| Focus ring on surface (non-text) | 8.56:1 | 3.0:1 | pass |
### dark
| Pair | Ratio | Minimum | Result |
|---|---|---|---|
| Body text on page ground | 14.29:1 | 4.5:1 | pass |
| Body text on surface | 12.83:1 | 4.5:1 | pass |
| Body text on raised surface | 11.40:1 | 4.5:1 | pass |
| Muted text on page ground | 8.12:1 | 4.5:1 | pass |
| Muted text on surface | 7.29:1 | 4.5:1 | pass |
| Muted text on raised surface | 6.48:1 | 4.5:1 | pass |
| Heading on page ground | 14.39:1 | 3.0:1 | pass |
| Heading on surface | 12.91:1 | 3.0:1 | pass |
| Link (accent) on page ground | 10.07:1 | 4.5:1 | pass |
| Link (accent) on surface | 9.04:1 | 4.5:1 | pass |
| Link hover on page ground | 13.47:1 | 4.5:1 | pass |
| Button label on accent | 9.30:1 | 4.5:1 | pass |
| Button label on accent hover | 12.43:1 | 4.5:1 | pass |
| Pressed theme label on accent ink | 9.30:1 | 4.5:1 | pass |
| Header text on header panel | 11.68:1 | 4.5:1 | pass |
| Pressed theme label on header panel | 11.68:1 | 4.5:1 | pass |
| Positive on page ground | 10.47:1 | 4.5:1 | pass |
| Positive on surface | 9.40:1 | 4.5:1 | pass |
| Warning on page ground | 10.21:1 | 4.5:1 | pass |
| Warning on surface | 9.16:1 | 4.5:1 | pass |
| Critical on page ground | 9.02:1 | 4.5:1 | pass |
| Critical on surface | 8.09:1 | 4.5:1 | pass |
| Hairline on page ground (decorative, no threshold) | 1.79:1 | none | decorative |
| Strong border on page ground (non-text) | 4.02:1 | 3.0:1 | pass |
| Focus ring on page ground (non-text) | 13.47:1 | 3.0:1 | pass |
| Focus ring on surface (non-text) | 12.09:1 | 3.0:1 | pass |

All 26 pairs pass in both themes.

## Components

Four, because four is what the projects actually use in slightly different forms:
header (panel, title, nav, theme switch), footer (hairline, muted small text,
links), card (surface, border, one radius, optional raised variant), button
(primary and secondary, 44px tall). Plus three state classes so a number can
carry its own meaning: `.ds-state--positive`, `.ds-state--warning`,
`.ds-state--critical`.

This is not a component library. If a fifth component is needed, it should be
built from the tokens rather than added here.

## Regenerating

```
python3 check-contrast.py     # measure; exits non-zero on a failure
python3 build-preview.py      # rewrite preview.html with fresh tables
```

Both read `tokens.css`, so the tables cannot drift from the tokens.

## Known shortfalls of the pages this will be applied to

Recorded here so the migration has a target rather than an opinion:

- The AQI map page carries 17 distinct type sizes (.68 to 1.7rem in fractional
  steps) across its three files. Snapping them to the eight steps above moves a
  few pixels; each change gets a before and after screenshot.
- Three font stacks are in use. One (`--font-sans`) replaces the page's own; the
  third is MapLibre's map label text and can only be aligned, not replaced.
- Six radii (2, 3, 4, 99, 1000px, 50%) collapse to two plus the pill.
- The theme toggle at 34px and the contents links at 24 to 25px pass WCAG but
  miss the 44px comfort standard. The header component here already fixes both.

## Operator Notebook theme (v1.1.0, 31 Dec 2026)

`theme.css` + `docs/theme.md` + `tokens.operator.json`: the constant
light/dark/auto system for every yatintaluja.com surface (main, labs, nifty,
aqi, blocky, tiny-town, redesign). Light is the original warm ivory/teal/clay
design kept intact; dark is the designed deep-teal console alternate.
Segmented Light | Dark | Auto toggle, cookie on .yatintaluja.com +
localStorage, no-flash inline head script, AA measured pairs in docs/theme.md.
