# Design tokens

Version 1.2.0 (1 January 2027). MIT, like the projects it serves.

`theme.css` is the only token source. `design-system.css` loads
`theme.css` and nothing else. The earlier files are kept, unloaded,
under `archive/`; see `archive/README.md`.

```
theme.css           the only source: light/dark variables, toggle, focus
design-system.css   include this one file; it loads theme.css only
docs/theme.md       choice, persistence and contrast discipline
check-contrast.py   measures theme.css pairs and fails below threshold
archive/            earlier layers, kept not deleted, not loaded
```

## How a site uses it

```html
<link rel="stylesheet" href="design-system.css">

<html data-theme="dark">        <!-- or "light"; omit and the OS decides -->
```

Choice, persistence and the no-flash script are in `docs/theme.md`.

### Pinning a version

There is no version tag in this repo. Pin the exact commit:

- **Copy** `theme.css` (and `design-system.css` if used) into the site,
  and record in the site README: design-tokens v1.2.0, the full commit
  SHA copied from, and the date. This is the default.
- **Link** a pinned raw URL at that commit, for example
  `https://raw.githubusercontent.com/yatintaluja/design-tokens/<full-commit-sha>/theme.css`.
  It costs a third party dependency on every page load, so only do it
  where that is acceptable.

A version bump is a deliberate edit, not a silent drift. The version is
stated in the `theme.css` header and at the top of this README; both
change together.

## Contrast, measured

Produced by `python3 check-contrast.py` against `theme.css`. Body text
and small accent text (clay) need 4.5 to 1; large text, decorative
accents (marigold) and non-text UI need 3 to 1, per `docs/theme.md`.

### light

| Pair | Ratio | Minimum | Result |
|---|---|---|---|
| Body text (ink) on bg | 14.88:1 | 4.5:1 | pass |
| Body text (ink) on bg2 | 13.87:1 | 4.5:1 | pass |
| Body text (ink) on panel | 16.22:1 | 4.5:1 | pass |
| Muted text on bg | 6.53:1 | 4.5:1 | pass |
| Muted text on panel | 7.12:1 | 4.5:1 | pass |
| Faint text on bg | 5.19:1 | 4.5:1 | pass |
| Small accent text (clay) on bg | 5.19:1 | 4.5:1 | pass |
| Small accent text (clay) on panel | 5.66:1 | 4.5:1 | pass |
| Teal on bg | 10.30:1 | 4.5:1 | pass |
| Mint on bg | 6.58:1 | 4.5:1 | pass |
| Sky on bg | 5.08:1 | 4.5:1 | pass |
| Sage on panel | 4.71:1 | 4.5:1 | pass |
| Sage on bg (large/non-text) | 4.32:1 | 3.0:1 | pass |
| Marigold/amber on bg (large/decorative) | 3.23:1 | 3.0:1 | pass |
| Focus ring (clay light, amber dark) on bg | 5.19:1 | 3.0:1 | pass |
| Pressed toggle label | 11.23:1 | 4.5:1 | pass |

### dark

| Pair | Ratio | Minimum | Result |
|---|---|---|---|
| Body text (ink) on bg | 16.23:1 | 4.5:1 | pass |
| Body text (ink) on bg2 | 14.98:1 | 4.5:1 | pass |
| Body text (ink) on panel | 14.32:1 | 4.5:1 | pass |
| Muted text on bg | 9.61:1 | 4.5:1 | pass |
| Muted text on panel | 8.48:1 | 4.5:1 | pass |
| Faint text on bg | 4.93:1 | 4.5:1 | pass |
| Small accent text (clay) on bg | 5.74:1 | 4.5:1 | pass |
| Small accent text (clay) on panel | 5.06:1 | 4.5:1 | pass |
| Teal on bg | 8.88:1 | 4.5:1 | pass |
| Mint on bg | 8.88:1 | 4.5:1 | pass |
| Sky on bg | 8.55:1 | 4.5:1 | pass |
| Sage on panel | 8.09:1 | 4.5:1 | pass |
| Sage on bg (large/non-text) | 9.17:1 | 3.0:1 | pass |
| Marigold/amber on bg (large/decorative) | 9.00:1 | 3.0:1 | pass |
| Focus ring (clay light, amber dark) on bg | 9.00:1 | 3.0:1 | pass |
| Pressed toggle label | 8.59:1 | 4.5:1 | pass |

Warnings (measured, below 4.5:1 body threshold, not gated):
  light: Sage on bg as body text: 4.32:1
  dark: Faint text on panel as body text: 4.35:1

All 16 gated pairs pass in both themes.

## Regenerating

```
python3 check-contrast.py     # measure theme.css; exits non-zero on a failure
make check                    # what CI runs
```
