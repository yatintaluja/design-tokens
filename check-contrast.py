#!/usr/bin/env python3
"""Measure text-on-background pairs in theme.css against WCAG 2.2.

theme.css is the only token source. Reads the light block (:root) and the
dark block ([data-theme="dark"]), computes the contrast ratio for each
gated pair, and prints a markdown table plus a pass/fail summary. Exits
non-zero if a gated pair falls below its threshold.

Thresholds follow docs/theme.md: body and small accent text (clay) need
4.5:1; large text, decorative accents (marigold) and non-text UI such as
the focus ring need 3:1. Two measured pairs sit below 4.5:1 and are
reported as warnings, not gated as body text: light sage on bg, and dark
faint on panel. The palette is unchanged by this check; see README.md.
"""
import re
import sys

CSS = "theme.css"

def parse_block(text, selector):
    m = re.search(re.escape(selector) + r"\s*\{(.*?)\}", text, re.S)
    if not m:
        raise SystemExit(f"block not found: {selector}")
    body = m.group(1)
    return {k: v.strip() for k, v in re.findall(r"--([a-z0-9-]+):\s*([^;]+);", body)}

def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def luminance(rgb):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def ratio(fg, bg):
    l1, l2 = luminance(hex_to_rgb(fg)), luminance(hex_to_rgb(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)

BODY = 4.5   # body text and small accent text
LARGE = 3.0  # large text, decorative accents, non-text UI

# (label, foreground token, background token, threshold)
PAIRS = [
    ("Body text (ink) on bg", "ink", "bg", BODY),
    ("Body text (ink) on bg2", "ink", "bg2", BODY),
    ("Body text (ink) on panel", "ink", "panel", BODY),
    ("Muted text on bg", "muted", "bg", BODY),
    ("Muted text on panel", "muted", "panel", BODY),
    ("Faint text on bg", "faint", "bg", BODY),
    ("Small accent text (clay) on bg", "clay", "bg", BODY),
    ("Small accent text (clay) on panel", "clay", "panel", BODY),
    ("Teal on bg", "teal", "bg", BODY),
    ("Mint on bg", "mint", "bg", BODY),
    ("Sky on bg", "sky", "bg", BODY),
    ("Sage on panel", "sage", "panel", BODY),
    ("Sage on bg (large/non-text)", "sage", "bg", LARGE),
    ("Marigold/amber on bg (large/decorative)", "amber", "bg", LARGE),
    ("Focus ring (clay light, amber dark) on bg", None, "bg", LARGE),
]

# Measured and reported, below the 4.5:1 body threshold. Not gated as body
# text; do not use these pairs for small text until the palette changes.
WARNINGS = [
    ("light", "Sage on bg as body text", "sage", "bg"),
    ("dark", "Faint text on panel as body text", "faint", "panel"),
]

# Pressed toggle label colours are literals in theme.css, not tokens.
TOGGLE = {"light": ("#FFFBF2", "teal"), "dark": ("#1A1206", "amber")}

def main():
    text = open(CSS, encoding="utf-8").read()
    themes = {
        "light": parse_block(text, ":root"),
        "dark": parse_block(text, '[data-theme="dark"]'),
    }
    failures = []
    for name, tokens in themes.items():
        print(f"\n### {name}\n")
        print("| Pair | Ratio | Minimum | Result |")
        print("|---|---|---|---|")
        for label, fg, bg, need in PAIRS:
            if fg is None:
                fg = "clay" if name == "light" else "amber"
            if fg not in tokens or bg not in tokens:
                failures.append((name, label, "missing token"))
                print(f"| {label} | n/a | n/a | MISSING |")
                continue
            r = ratio(tokens[fg], tokens[bg])
            ok = r >= need
            if not ok:
                failures.append((name, label, f"{r:.2f} < {need}"))
            print(f"| {label} | {r:.2f}:1 | {need}:1 | {'pass' if ok else 'FAIL'} |")
        fg_hex, bg_token = TOGGLE[name]
        r = ratio(fg_hex, tokens[bg_token])
        ok = r >= BODY
        if not ok:
            failures.append((name, "Pressed toggle label", f"{r:.2f} < {BODY}"))
        print(f"| Pressed toggle label | {r:.2f}:1 | {BODY}:1 | {'pass' if ok else 'FAIL'} |")
    print("\nWarnings (measured, below 4.5:1 body threshold, not gated):")
    for name, label, fg, bg in WARNINGS:
        r = ratio(themes[name][fg], themes[name][bg])
        print(f"  {name}: {label}: {r:.2f}:1")
    print()
    if failures:
        print("FAILURES:")
        for f in failures:
            print("  ", f)
        return 1
    print(f"All {len(PAIRS) + 1} gated pairs pass in both themes.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
