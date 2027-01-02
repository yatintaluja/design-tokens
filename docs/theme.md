# Theme: light, dark, auto

Date: 31 December 2026. Constant across every surface. One design, two modes.

## Rule

- Light is the original Operator Notebook design, kept intact: warm ivory paper,
  deep teal ink, clay labels, marigold and sage, serif display, notebook feel.
- Dark is the operator console alternate: same type roles, same accent jobs,
  dark teal ground. It never replaces the original design, it sits beside it.
- No surface invents its own palette. `theme.css` is the only source (v1.2.0, 1 January 2027).
  `design-system.css` loads `theme.css` and nothing else. The earlier
  files are kept unloaded under `archive/`; see `archive/README.md`.

## Choice and persistence

- Toggle is a segmented pill: Light | Dark | Auto, mono, `aria-pressed` per
  button, group `aria-label="Colour theme"`. Same component everywhere.
- Default is Auto: `prefers-color-scheme` decides until the reader chooses.
- Choice persists in a cookie `theme=light|dark|auto` on
  `domain=.yatintaluja.com`, so it carries across subdomains, with
  `localStorage` key `theme` as fallback.
- An inline head script reads the choice and sets `data-theme` on `<html>`
  before CSS paints. No flash of the wrong mode.
- `meta[name=theme-color]` follows the resolved mode:
  light `#F6F1E7`, dark `#060F0E`.

## Contrast discipline

- Small accent text in light mode is clay `#A44A2A`. Marigold `#B7791F` is
  decorative and large text only.
- Focus ring: clay in light, marigold in dark. Always visible.
- Reduced motion: static canvas, full text, final counter values.

## Surfaces

- labs.yatintaluja.com: reference implementation, 31 Dec 2026.
- aqi.yatintaluja.com: Light/Dark/Auto toggle already live; align tokens next touch.
- yatintaluja.com, nifty, blocky, tiny-town: adopt on next design touch,
  same tokens, same toggle, no separate palette.
