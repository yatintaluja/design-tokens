# Deploy gate

GitHub is source of truth. Merge to main auto-deploys.
No manual deploy as the normal path.

Before merge:
- CI green. Preview deploy live.
- Desktop and phone screenshots inspected.
- Primary action clicked on preview.
- Zero console errors, zero failed requests.
- Asset manifest: every file status, type, bytes, sha256.

After merge:
- Canonical URL read back.
- Every dist asset fetched live and hash-matched.
- Primary action smoke test on canonical.
- Rollback named before deploy, kept ready.

Broken production is an incident. Restore known-good first.
Redesign waits until live is restored.
