PY ?= python3

.PHONY: contrast preview check

# Every text-on-background pair in tokens.css, both themes. Fails below AA.
contrast:
	$(PY) check-contrast.py

# Rebuild preview.html from tokens.css. The output is committed.
preview:
	$(PY) build-preview.py

# What CI runs: the contrast gate, then a rebuild that must leave preview.html unchanged.
check: contrast
	$(PY) build-preview.py
	@if ! git diff --quiet -- preview.html; then \
		echo "preview.html is stale. Run 'make preview' and commit the result." >&2; \
		git --no-pager diff --stat -- preview.html >&2; \
		exit 1; \
	fi
	@echo "preview.html is current."
