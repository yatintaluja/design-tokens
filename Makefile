PY ?= python3

.PHONY: contrast check

# Every gated text-on-background pair in theme.css, both themes.
contrast:
	$(PY) check-contrast.py

# What CI runs: the contrast gate against theme.css, the only source.
check: contrast
