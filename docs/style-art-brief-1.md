# Floreo style art brief 1

Status: draft. The SVG path (2026-12-13) and the raster path (2026-12-14) are implemented. The loader in `skills/floreo/SKILL.md` has an optional Generated art step that reads this fence.

A style may carry one optional fence, ` ```yaml floreo-art `, that describes the pictures the style wants. A future step will let an agent with image tools draw art that matches it. A style without the fence behaves exactly as before, and the art a style ships (Whimsy's sketches, Riso's shapes) stays the default.

The fence is additive under contract 1 and is versioned on its own with `art-contract: 1`.

## Principles

- **Shapes only.** Generated images are flat one-ink alpha shapes. Colour comes from a token, so light, dark, the theme toggle and brand accents keep working. Halftone, grain, misregistration and wobble stay in CSS.
- **No words in pictures.** `text-in-image` is always `never`. Words go in HTML.
- **Slots are named.** An image only ever fills a CSS custom property the style already consumes with `var()`. It is never placed in the DOM.
- **Document art is per document.** Generated art goes in a per-document art region, never into the style fences, unless the user asks to promote it. Shipped art stays in the style region as fallback (preserving the verbatim-copy rule).
- **Describe craft, never artists.** Shipped briefs describe medium, mood, line, and fill rules; they never name artists.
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
| `slots.<name>` | `var` (custom property or list of them, each used with `var()` in a fence), `box` (viewBox WxH), `ratio`, `budget` (bytes of the SVG text before percent-encoding, at most 8192), `per-type` (subject follows `floreo:type`), `regenerate` (`allowed` or `fixed`) |
| `line` and `fill` | Pen rules in display pixels: the stroke width as it appears on the page, so scale it to the slot's `box` (a 300-wide box shown at about 490 px needs a stroke near 2.2 user units for 3.5 display px). `jitter` is in display pixels, `bow` is a fraction of line length |
| `slots.<name>.subject` | Optional subject for a slot whose picture is not per document type (such as the doodles) |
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

## Art region in a document

Generated art is written after the style region and before the resolved accent:

```css
/* floreo:art */
:root{--sketch:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 240'%3E...%3C/svg%3E")}
/* /floreo:art */
```

- It holds only `:root` custom properties named as slot `var`s in the brief, each a `data:image/svg+xml` URI. The style's own CSS already masks them (`mask: var(--sketch)`), so the colour comes from a token.
- The document also carries `<meta name="floreo:art" content="header doodle">` (the filled slot names) and an `ART:` line in the Content Plan.
- Order of the document CSS: base block, style region, art region, resolved accent, document rules. `refresh-css` keeps both regions.
- Slots marked `regenerate: fixed` (the divider, Riso's section marks) are never overridden.
- Shipped art still sits in the style region, so generated art is extra bytes. Budget for the whole region (after percent-encoding or base64) by document type: 10 KB for session-close, retro and brief, 12 KB for incident, adr, onboarding and api-reference, 16 KB for the rest. Each value is also held to its slot `budget`.

## What the checkers enforce

- `scripts/floreo_art.py scan-doc` (run by `scripts/check-floreo.sh` on every document): every inline `<svg>` is scanned for scripts, event handlers, `foreignObject`, animation elements and external references. The art region must be one pair of markers, after the style region and before the accent, with only `:root` declarations of SVG data URIs, a matching meta, and each SVG passing a strict allowlist as a one-ink shape (no text, no style attributes, black or none only, a `viewBox`, no external references, no DOCTYPE or entities). With the style file at `.floreo/styles/<name>.md` above the document (or `--style`), values are also checked against the brief's slot variables, fixed slots and budgets.
- `scripts/test-art.py` (run by `scripts/test-styles.sh`) builds good Whimsy and Riso art documents (SVG and raster) and about forty hostile or broken variants, plus the conversion helper's tests when Pillow is installed.

## Raster masks

A style whose brief has a `raster: {width, levels, format}` setting also accepts raster art for a slot. The agent asks an image model for one black ink layer on pure white (the brief's `prompt` and `negative` are written for this), then converts it, because a model's own file is never embedded:

- composite onto white, grayscale, resize to at most `width` px (never over 600), take paper as about the 90th percentile tone and ink as about the 2nd, coverage `(paper - gray) / (paper - ink)` with anything under about 0.12 treated as none, round to the nearest of `levels` evenly spaced alpha values that include 0 and 255, and write a fresh image of black pixels whose only varying channel is alpha, in `format` (`webp` lossless or `png`), with no metadata
- `scripts/art/raster_to_mask.py in.png out.webp [--width 450] [--levels 4] [--invert]` does this with Pillow. It exits 2 when the image has too little contrast or is mostly ink (try `--invert` for light ink on a dark ground). Pillow is needed for the helper only, never for the checkers
- a Riso layer is a separate image per layer, never one multicolour image split afterwards
- the value is `url("data:image/webp;base64,...")`. The CSS mask reads only alpha, so colour in the file never shows, and the token colour paints it in light, dark and print
- in tested conversions, a synthetic 450 px lossless 4-level WebP was about 3.9 KB (5.2 KB as base64) and a 400 px 2-level WebP about 2.0 KB; a real image-model Whimsy report sketch (450x338, 6% ink) converted to 3,964 B at 4-level lossless WebP (2,048 B at 2-level, 7,181 B as PNG) and passed `check-floreo.sh` with 0 errors and 0 warnings

`scripts/floreo_art.py` checks a raster value with the standard library: PNG or WebP only, a valid container (PNG chunk checksums, WebP size field), only image chunks (any PNG chunk except IHDR, PLTE, tRNS, IDAT and IEND, and any WebP chunk except VP8X, VP8L, VP8 and ALPH, is refused, so EXIF, XMP, text, colour profiles and animation cannot ride along), an alpha channel, at most 600 px on a side, at most the brief's `raster.width` and format, and the slot `budget` in bytes of the file before base64. It cannot decode WebP, so it does not verify that the image is a clean mask; the helper guarantees that by construction.

## Decisions

Settled by the owner on 2026-12-14.

- **Shipped art stays as the fallback.** The shipped `type=` sketch stays in the style region (`/* floreo:style */`) when a generated `/* floreo:art */` value overrides `--sketch`. The generated art wins by coming later, and the style still copies verbatim.
- **The wobble filter stays.** Whimsy keeps its `feTurbulence` wobble filter on all `.fig svg`s, data charts included.
- **No artist names.** Shipped `floreo-art` briefs describe medium, mood, line and fill rules and never name artists.
- **Pen rules are described, not bundled.** The brief and the loader skill describe the jitter, double-stroke and hatch rules (the `line`, `fill` and `registration` keys), so an agent drawing SVG writes a short one-off script of its own. `scripts/sketches/rough.py` is a maintainer tool and is never shipped in the plugin directory copy (which leaves out `scripts/` and `.py` files).

## Not done yet

Real image-model tests of multi-layer styles like Riso. A second fresh-agent run of the authoring skill is done (2026-12-14, two runs).
