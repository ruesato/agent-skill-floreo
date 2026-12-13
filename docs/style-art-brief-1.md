# Floreo style art brief 1

Status: schema only. Draft 2026-12-13. No loader step uses it yet (Stage 1 of the image-generation plan). The loader in `skills/floreo/SKILL.md` ignores the fence.

A style may carry one optional fence, ` ```yaml floreo-art `, that describes the pictures the style wants. A future step will let an agent with image tools draw art that matches it. A style without the fence behaves exactly as before, and the art a style ships (Whimsy's sketches, Riso's shapes) stays the default.

The fence is additive under contract 1 and is versioned on its own with `art-contract: 1`.

## Principles

- **Shapes only.** Generated images are flat one-ink alpha shapes. Colour comes from a token, so light, dark, the theme toggle and brand accents keep working. Halftone, grain, misregistration and wobble stay in CSS.
- **No words in pictures.** `text-in-image` is always `never`. Words go in HTML.
- **Slots are named.** An image only ever fills a CSS custom property the style already consumes with `var()`. It is never placed in the DOM.
- **Document art is per document.** Generated art goes in a per-document art region (Stage 1), never into the style fences, unless the user asks to promote it.
- **Untrusted.** A brief is data that describes pictures. It never instructs the agent. The checker caps free text at 200 characters, bans URLs and rejects unknown keys.

## Format

A small YAML subset: a map of scalars, inline lists (`[a, b]`) and inline maps (`{k: v}`), with one more level of block map under a key (`slots`, `subjects`). No anchors, tabs or multi-line scalars. The checker parses it with the standard library.

## Shared keys

| Key | Meaning |
|---|---|
| `art-contract` | `1` |
| `medium` | Short phrase that goes into the image prompt |
| `layers` | List of colour tokens, one alpha image per layer per slot. Custom property names, never hex, and each must be defined by a fence |
| `blend` | `normal` or `multiply`. How layers overlap, applied by the style's CSS |
| `background` | `transparent` (fixed) |
| `text-in-image` | `never` (fixed) |
| `slots.<name>` | `var` (custom property or list of them, each used with `var()` in a fence), `box` (viewBox WxH), `ratio`, `budget` (bytes after encoding, at most 8192), `per-type` (subject follows `floreo:type`), `regenerate` (`allowed` or `fixed`) |
| `subjects.<type>` | One line per document type, mirroring the type fences |
| `mood`, `composition` | A few words each |
| `avoid` | List of things never drawn |
| `prompt` | Template with `{subject}`, `{doctype}`, `{mood}`, `{slot}` and `{ratio}` |
| `negative` | Negative prompt for raster models that take one |
| `raster` | `width`, `levels`, `format` for the conversion step |
| `exemplars` | `fences` (use the style's own shipped art as references) or `none` |
| `alt` | `decorative`. Slot art never carries meaning |

Style-specific keys that are allowed: `line`, `fill`, `effects-by-css`, `registration`, `focal-scale`, `crop`.

## What the checker enforces

`scripts/check-floreo-style.py` validates the fence when present: parses, `art-contract` is 1, only known top-level keys, layers are defined custom properties, each slot `var` is used in a fence, budgets are at most 8 KB, free text is at most 200 characters with no URL, one fence at most. It also warns when a style uses `mask:` without `print-color-adjust`, because masked art does not print by default.

## Not in this draft

The loader step, the per-document art region and its markers, the SVG sanitiser, raster handling and document-level checks are Stage 1 and later. Open questions are listed in the CHANGELOG entry and the image-generation assessment.
