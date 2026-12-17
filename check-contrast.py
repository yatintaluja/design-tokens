#!/usr/bin/env python3
"""Measure every text-on-background pair in tokens.css against WCAG 2.2.

Reads the light block (:root) and the dark block (html[data-theme="dark"]) from
tokens.css, computes the contrast ratio for each pair the components actually
use, and prints a markdown table plus a pass/fail summary. Exits non-zero if a
pair falls below its threshold, so it can be wired into CI later.
"""
import re
import sys

CSS = "tokens.css"

def parse_block(text, selector):
    m = re.search(re.escape(selector) + r"\s*\{(.*?)\n\}", text, re.S)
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

# (label, foreground token, background token, threshold)
BODY = 4.5   # body text
LARGE = 3.0  # large text, and non-text UI such as borders and focus rings

PAIRS = [
    ("Body text on page ground", "text", "bg", BODY),
    ("Body text on surface", "text", "surface", BODY),
    ("Body text on raised surface", "text", "surface-raised", BODY),
    ("Muted text on page ground", "text-muted", "bg", BODY),
    ("Muted text on surface", "text-muted", "surface", BODY),
    ("Muted text on raised surface", "text-muted", "surface-raised", BODY),
    ("Heading on page ground", "heading", "bg", LARGE),
    ("Heading on surface", "heading", "surface", LARGE),
    ("Link (accent) on page ground", "accent", "bg", BODY),
    ("Link (accent) on surface", "accent", "surface", BODY),
    ("Link hover on page ground", "accent-hover", "bg", BODY),
    ("Button label on accent", "accent-ink", "accent", BODY),
    ("Button label on accent hover", "accent-ink", "accent-hover", BODY),
    ("Pressed theme label on accent ink", "accent", "accent-ink", BODY),
    ("Header text on header panel", "panel-ink", "panel", BODY),
    ("Pressed theme label on header panel", "panel", "panel-ink", BODY),
    ("Positive on page ground", "positive", "bg", BODY),
    ("Positive on surface", "positive", "surface", BODY),
    ("Warning on page ground", "warning", "bg", BODY),
    ("Warning on surface", "warning", "surface", BODY),
    ("Critical on page ground", "critical", "bg", BODY),
    ("Critical on surface", "critical", "surface", BODY),
    # The hairline is decorative: it separates without carrying state, so WCAG
    # 1.4.11 does not set a threshold for it. It is measured and reported anyway,
    # and --border-strong is the token to use wherever an edge carries meaning.
    ("Hairline on page ground (decorative, no threshold)", "border", "bg", None),
    ("Strong border on page ground (non-text)", "border-strong", "bg", LARGE),
    ("Focus ring on page ground (non-text)", "focus-ring", "bg", LARGE),
    ("Focus ring on surface (non-text)", "focus-ring", "surface", LARGE),
]

def main():
    text = open(CSS, encoding="utf-8").read()
    themes = {
        "light": parse_block(text, ":root"),
        "dark": parse_block(text, 'html[data-theme="dark"]'),
    }
    failures = []
    for name, tokens in themes.items():
        print(f"\n### {name}\n")
        print("| Pair | Ratio | Minimum | Result |")
        print("|---|---|---|---|")
        for label, fg, bg, need in PAIRS:
            if fg not in tokens or bg not in tokens:
                failures.append((name, label, "missing token"))
                print(f"| {label} | n/a | n/a | MISSING |")
                continue
            r = ratio(tokens[fg], tokens[bg])
            if need is None:
                print(f"| {label} | {r:.2f}:1 | none | decorative |")
                continue
            ok = r >= need
            if not ok:
                failures.append((name, label, f"{r:.2f} < {need}"))
            print(f"| {label} | {r:.2f}:1 | {need}:1 | {'pass' if ok else 'FAIL'} |")
    print()
    if failures:
        print("FAILURES:")
        for f in failures:
            print("  ", f)
        return 1
    print(f"All {len(PAIRS)} pairs pass in both themes.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
