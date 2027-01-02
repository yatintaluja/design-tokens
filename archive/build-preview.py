#!/usr/bin/env python3
"""Build preview.html with the contrast tables measured, not typed.

Run: python3 build-preview.py
Writes preview.html next to this file. The page is static: one stylesheet plus a
few lines of script for the theme switch.
"""
import html
import re

import importlib.util
spec = importlib.util.spec_from_file_location("cc", "check-contrast.py")
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

text = open("tokens.css", encoding="utf-8").read()
themes = {
    "light": cc.parse_block(text, ":root"),
    "dark": cc.parse_block(text, 'html[data-theme="dark"]'),
}

def table(tokens):
    rows = []
    for label, fg, bg, need in cc.PAIRS:
        r = cc.ratio(tokens[fg], tokens[bg])
        if need is None:
            verdict, cls = "decorative", "muted"
        else:
            ok = r >= need
            verdict, cls = ("pass" if ok else "FAIL"), ("ok" if ok else "bad")
        rows.append(
            f"<tr><td>{html.escape(label)}</td><td class=\"num\">{r:.2f}:1</td>"
            f"<td class=\"num\">{'none' if need is None else f'{need}:1'}</td>"
            f"<td class=\"{cls}\">{verdict}</td></tr>"
        )
    return "\n".join(rows)

PAGE = f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Design tokens preview</title>
<link rel="stylesheet" href="design-system.css">
<style>
  .wrap {{ max-width: var(--wrap); margin: 0 auto; padding: var(--space-6) var(--space-5) var(--space-7); }}
  .stack > * + * {{ margin-top: var(--space-5); }}
  .row {{ display: flex; flex-wrap: wrap; gap: var(--space-3); align-items: center; }}
  .grid {{ display: grid; gap: var(--space-4); grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }}
  table {{ border-collapse: collapse; width: 100%; max-width: 46rem; font-size: var(--fs-2); }}
  th, td {{ text-align: left; padding: var(--space-2) var(--space-3); border-bottom: 1px solid var(--border); }}
  th {{ color: var(--text-muted); font-weight: var(--fw-semibold); font-size: var(--fs-1); text-transform: uppercase; letter-spacing: .06em; }}
  td.num {{ font-variant-numeric: tabular-nums; }}
  .ok {{ color: var(--positive); font-weight: var(--fw-semibold); }}
  .bad {{ color: var(--critical); font-weight: var(--fw-semibold); }}
  .muted {{ color: var(--text-muted); }}
  .swatch {{ display: inline-block; width: 1.1em; height: 1.1em; border-radius: var(--radius-sm); border: 1px solid var(--border); vertical-align: -0.15em; margin-right: .4em; }}
  .scale td {{ border-bottom: 1px solid var(--border); }}
  .section-title {{ margin-top: var(--space-7); }}
</style>
</head>
<body>
<header class="ds-header">
  <div class="ds-header__inner">
    <h1 class="ds-header__title">Design tokens</h1>
    <nav class="ds-header__nav" aria-label="Preview sections">
      <a href="#type">Type</a>
      <a href="#components">Components</a>
      <a href="#contrast">Contrast</a>
    </nav>
    <div class="ds-theme" role="group" aria-label="Colour theme">
      <button type="button" data-set="light">Light</button>
      <button type="button" data-set="dark">Dark</button>
      <button type="button" data-set="auto">Auto</button>
    </div>
  </div>
</header>

<main class="wrap">
  <section class="stack">
    <p class="small muted">Colour, type, space and shape in use. This page is built from design-system.css alone, so what you see is what a site gets by including one stylesheet.</p>
    <h2>One accent, quiet ground</h2>
    <p class="lead">The ground is warm paper, the ink is a deep green, and there is exactly one accent. A reader arriving once, on a phone, should find the number and then the reasoning without the page competing with either.</p>
    <p>Body text sits at 16px with 1.6 leading and a measure of 68 characters, so a line is long enough to carry an argument and short enough to come back from. Secondary text steps down one size and loses weight, not legibility: it measures 5.94 to 1 on the ground in light, 8.12 to 1 in dark. A <a href="#contrast">link</a> is the accent, and the focus ring is its own token so it is never inherited by accident.</p>
    <div class="row">
      <button class="ds-btn" type="button">Primary action</button>
      <button class="ds-btn ds-btn--secondary" type="button">Secondary</button>
      <span class="small muted">Both are 44px tall, the comfort standard, not the 24px minimum.</span>
    </div>
  </section>

  <h2 class="section-title" id="type">Type scale</h2>
  <table class="scale">
    <thead><tr><th>Step</th><th>Token</th><th>Size</th><th>Used for</th></tr></thead>
    <tbody>
      <tr><td style="font-size:var(--fs-8);line-height:var(--lh-tight);font-weight:var(--fw-bold)">40</td><td>--fs-8</td><td class="num">2.5rem</td><td class="muted">display number</td></tr>
      <tr><td style="font-size:var(--fs-7);line-height:var(--lh-tight);font-weight:var(--fw-semibold)">32</td><td>--fs-7</td><td class="num">2rem</td><td class="muted">page heading</td></tr>
      <tr><td style="font-size:var(--fs-6);line-height:var(--lh-tight);font-weight:var(--fw-semibold)">24</td><td>--fs-6</td><td class="num">1.5rem</td><td class="muted">section heading</td></tr>
      <tr><td style="font-size:var(--fs-5);font-weight:var(--fw-semibold)">20</td><td>--fs-5</td><td class="num">1.25rem</td><td class="muted">small heading</td></tr>
      <tr><td style="font-size:var(--fs-4)">18</td><td>--fs-4</td><td class="num">1.125rem</td><td class="muted">lead paragraph</td></tr>
      <tr><td style="font-size:var(--fs-3)">16</td><td>--fs-3</td><td class="num">1rem</td><td class="muted">body</td></tr>
      <tr><td style="font-size:var(--fs-2)">14</td><td>--fs-2</td><td class="num">.875rem</td><td class="muted">metadata, captions</td></tr>
      <tr><td style="font-size:var(--fs-1)">12</td><td>--fs-1</td><td class="num">.75rem</td><td class="muted">micro labels</td></tr>
    </tbody>
  </table>

  <h2 class="section-title" id="components">Components</h2>
  <div class="grid">
    <div class="ds-card">
      <p class="ds-card__title">Current conditions</p>
      <p class="ds-card__value">225</p>
      <p class="small muted" style="margin:var(--space-2) 0 0">Very unhealthy, CAMS model, 27 min ago</p>
    </div>
    <div class="ds-card ds-card--raised">
      <p class="ds-card__title">Raised surface</p>
      <p style="margin:0">A card on a card: dialogs, popovers, sticky bars. One radius, one border, no shadow games.</p>
    </div>
    <div class="ds-card">
      <p class="ds-card__title">States</p>
      <p style="margin:0"><span class="ds-state ds-state--positive">positive</span>, <span class="ds-state ds-state--warning">warning</span>, <span class="ds-state ds-state--critical">critical</span></p>
      <p class="small muted" style="margin:var(--space-2) 0 0">Every one of them measured against both grounds.</p>
    </div>
  </div>

  <h2 class="section-title" id="contrast">Contrast, measured</h2>
  <p class="small muted">Computed from tokens.css by check-contrast.py, not asserted. Thresholds are WCAG 2.2 AA: 4.5 to 1 for body text, 3 to 1 for large text and for non-text UI that carries meaning.</p>

  <h3>Light</h3>
  <table>
    <thead><tr><th>Pair</th><th>Ratio</th><th>Minimum</th><th>Result</th></tr></thead>
    <tbody>
{table(themes["light"])}
    </tbody>
  </table>

  <h3>Dark</h3>
  <table>
    <thead><tr><th>Pair</th><th>Ratio</th><th>Minimum</th><th>Result</th></tr></thead>
    <tbody>
{table(themes["dark"])}
    </tbody>
  </table>
</main>

<footer class="ds-footer">
  <div class="ds-footer__inner">
    <span>Design tokens, version 1.0.0</span>
    <a href="README.md">How to use it</a>
    <span>MIT, like the projects it serves</span>
  </div>
</footer>

<script>
(function () {{
  var KEY = 'ds-theme';
  var buttons = document.querySelectorAll('.ds-theme button');
  function apply(pref) {{
    var root = document.documentElement;
    if (pref === 'auto') root.removeAttribute('data-theme');
    else root.setAttribute('data-theme', pref);
    buttons.forEach(function (b) {{ b.setAttribute('aria-pressed', String(b.dataset.set === pref)); }});
  }}
  var stored = 'light';
  try {{ stored = localStorage.getItem(KEY) || 'light'; }} catch (e) {{}}
  apply(stored);
  buttons.forEach(function (b) {{
    b.addEventListener('click', function () {{
      try {{ localStorage.setItem(KEY, b.dataset.set); }} catch (e) {{}}
      apply(b.dataset.set);
    }});
  }});
}})();
</script>
</body>
</html>
"""

open("preview.html", "w", encoding="utf-8").write(PAGE)
print("wrote preview.html", len(PAGE), "bytes")
