# Floreo scripts

These scripts live in `scripts/` in a clone of this repository. The skills describe what each one does and point here for how to run it, because the copy of Floreo in Anthropic's plugin directory holds only Markdown, JSON and images and leaves `scripts/` out. Without a clone, each skill says how to do the same check by reading.

Run them from the repository root.

## Check rendered documents

`scripts/check-floreo.sh` enforces the machine-checkable items in the floreo skill's Quality Checklist.

```bash
scripts/check-floreo.sh docs/              # check a directory (recursive)
scripts/check-floreo.sh docs/foo.html      # check one file
scripts/check-floreo.sh --strict docs/     # treat warnings as failures too
```

Exit `0` = pass, `1` = error(s) found, `2` = usage / no files. Gate CI on exit `0`.

## Migrate a folder of documents

`scripts/migrate-floreo.sh` runs the floreo skill's Bulk Migration operations.

```bash
scripts/migrate-floreo.sh report docs/                  # inventory every Floreo doc
scripts/migrate-floreo.sh extract docs/                 # pull Content Plans to .md for re-render
scripts/migrate-floreo.sh refresh-css docs/ --dry-run   # preview the base CSS patch
scripts/migrate-floreo.sh refresh-css docs/             # apply it, keeping .bak backups
```

After `extract`, re-render each file with `/floreo render docs/<slug>.md`.

## Check and preview a style

```bash
python3 scripts/check-floreo-style.py .floreo/styles/<name>.md
python3 scripts/render-style-sample.py .floreo/styles/<name>.md <tmp>/sample.html
python3 scripts/render-style-sample.py .floreo/styles/<name>.md <tmp>/sample.html --type incident
node scripts/style-screenshots.mjs <tmp>/sample.html <tmp>/shots
```

`style-screenshots.mjs` needs Playwright, which it resolves from the current folder, so run it from a folder where `require('playwright')` works, and use absolute paths.

## Generated art

`scripts/sketches/rough.py` is the pen Whimsy uses, and `scripts/floreo_art.py` has `svg_data_uri` to encode a finished SVG. `scripts/art/raster_to_mask.py` turns an image model's picture into a raster mask (grayscale, paper removed, alpha levels, resized, no metadata); it needs Pillow. Whimsy's generator is `scripts/sketches/whimsy_sketches.py`; rebuild the style from it with:

```bash
python3 scripts/sketches/build_whimsy.py --write
```

## Build the plugin directory copy

```bash
scripts/build-directory.sh HEAD /tmp/floreo-directory   # build and check
scripts/build-directory.sh --commit <tag>               # commit to the local directory branch
```
