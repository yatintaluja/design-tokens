# Theme: light, dark, auto

Date: 31 December 2026. Constant across every surface. One design, two modes.

## Rule

- Light is the original Operator Notebook design, kept intact: warm ivory paper,
  deep teal ink, clay labels, marigold and sage, serif display, notebook feel.
- Dark is the operator console alternate: same type roles, same accent jobs,
  dark teal ground. It never replaces the original design, it sits beside it.
- No surface invents its own palette. Semantic tokens live in
  `tokens.operator.json` under `theme`, CSS in `theme.css`.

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

## Canonical values (v1.1.0)

`theme.css` is the copy-paste source. Semantic variables, same names everywhere:
`--bg --bg2 --panel --panel2 --ink --teal --muted --faint --line --line2
--amber/--marigold --gold --clay --sage --sage-wash --mint --sky`.
Light: bg #F6F1E7, panel #FFFBF2, ink #211D18, teal #173F3B, muted #5C554B,
clay #A44A2A, marigold #B7791F (decorative/large only, 3.23:1), sage #436E31.
Dark: bg #060F0E, bg2 #0A1A17, panel #0C1F1B, panel2 #10261F, ink #F3EAD8,
mint/teal #35C4A8, muted #A9BBAE, faint #71857A, marigold #E8A33D,
clay #E0683C, sage #8FBF7F, sky #7FB4C7.
Measured AA: light ink 14.88, muted 6.53, clay 5.19, sage 5.31 on bg;
dark ink 16.23, muted 9.61, faint 4.93, mint 8.88, marigold 9.00, clay 5.74 on bg.

Type: serif Georgia (claim/display), sans system (body/UI), mono ui-monospace
(labels/toggle). Scale 12/14/16/18/20/24/32/40px (--fs-1..8), lh 1.15/1.35/1.6.
Space 4px base: 4/8/12/16/24/32/48/64. Radius 3/10/16/999. Measure 720px,
section gap 96px, target min 44px (toggle buttons 38px inside pill, group >=44px).
Motion: reveal 600ms ease-out rise 12px, count 900ms, hover 200ms,
theme crossfade 350ms; prefers-reduced-motion kills all of it.

## No-flash script (inline, first in head, before CSS)

```html
<script>(function(){var c=null;try{c=(document.cookie.match(/(?:^|; )theme=(light|dark|auto)/)||[])[1]||localStorage.getItem('theme')}catch(e){}
var d=c==='dark'||((!c||c==='auto')&&matchMedia('(prefers-color-scheme: dark)').matches);
document.documentElement.dataset.theme=d?'dark':'light';
document.documentElement.dataset.themeChoice=(c==='light'||c==='dark')?c:'auto';})()</script>
```

Toggle click: set data-theme + data-theme-choice, aria-pressed on the three
buttons, cookie `theme=<choice>; domain=.yatintaluja.com; path=/; max-age=31536000; SameSite=Lax`
(host-only cookie on localhost/preview), localStorage theme=<choice>,
meta theme-color light #F6F1E7 / dark #060F0E. Auto listens to
prefers-color-scheme changes live. Keyboard: native buttons, visible focus ring.

## Relationship to tokens.css

`tokens.css`/`tokens.json` (v1.0.0, AQI-derived data-tool layer) stay for data
surfaces; `theme.css` + `tokens.operator.json` v1.1.0 are the constant
Operator Notebook layer every yatintaluja.com surface wears. A surface maps its
local variable names onto these values; it does not invent new ones.
Main site light keeps its original paper #FBF7EE/ink #15201D (intact by
instruction); its dark mode uses the canonical dark values above.
