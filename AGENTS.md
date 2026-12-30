# Floreo

An agent skill that turns agent-made content into self-contained HTML reading pages. The skill lives in `skills/`, its reference files in `reference/`. `PRODUCT.md` and `DESIGN.md` hold the product and design decisions.

## Checks (what CI runs)

```bash
claude plugin validate . --profile directory
shellcheck scripts/*.sh
bash scripts/test-styles.sh       # the raster art tests need pillow
bash scripts/build-directory.sh HEAD <new-empty-dir>   # then validate that directory too
```

`reference/scripts.md` explains the other scripts.

## Rules

- These four files carry the same version, and CI fails if they differ: `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `gemini-extension.json`.
- Record user-visible changes in `CHANGELOG.md` (Keep a Changelog, semver).
- The plugin directory's copy is built by `scripts/build-directory.sh` and leaves out `scripts/` and agent instruction files. Never edit that branch by hand.
- Track tasks in Beads (`bd`), not TodoWrite or markdown checklists. Run `bd prime` if its context isn't already loaded.
