# Floreo style contract 1

Frozen on 2026-12-13. A style file declares `floreo-contract: 1` to say it targets this contract.

## What is frozen

Within contract 1 the following are only ever added to. They are never renamed, removed or given a different meaning. A change that would break an existing style needs contract 2.

- **File location.** `.floreo/styles/<name>.md` in the project. There is no user-level folder. To reuse a style, copy or symlink it into each project.
- **Frontmatter keys.** `name` (matches the file name), `description`, `floreo-contract`, `accent-policy` (`brand` or `fixed`). Other keys are ignored.
- **Fences.** The first plain `css` fence overrides tokens. An optional `css extra` fence adds rules. The extra fence is experimental in contract 1: its rules may need rework when the markup changes, but the fence itself stays.
- **Type fences.** Optional fences written ```` ```css type=<name> ````, where `<name>` is a document type (`report`, `plan`, `adr`, `retro`, `session-close`, `brief`, `incident`, `onboarding`, `api-reference`) or `default`. A style may have one fence per type. A document gets only the fence whose name equals its `floreo:type` meta, or the `type=default` fence when none matches, and never another type's fence. This lets a style change its header shape or illustration by document type. Type fences were added after the freeze and are additive: a style without them is unchanged.
- **Art brief (draft).** An optional ```` ```yaml floreo-art ```` fence describing the pictures a style wants, versioned separately (`art-contract: 1`, see `docs/style-art-brief-1.md`). The loader reads it only for the optional Generated art step. A style without it is unchanged.
- **Tokens.** Every custom property defined in the Base CSS Block of `skills/floreo/SKILL.md` (45 at freeze). The names are listed in `scripts/fixtures/contract-1.txt`.
- **Class names.** The classes in the Base CSS Block (21 at freeze, same file).
- **Document markers.** `<meta name="floreo:style" content="<name>">`, the `STYLE: <name>` Content Plan line, and the `/* floreo:style */` and `/* /floreo:style */` region markers. Generated art adds `<meta name="floreo:art">`, an `ART:` line and `/* floreo:art */` markers (see `docs/style-art-brief-1.md`).
- **Accent rule.** A brand color replaces the style's `--ca` under `accent-policy: brand` unless it fails the contrast limits, in which case the style's own accent is used and the user is told.

## What a style may not do

- Hard rules, enforced by `scripts/check-floreo-style.py` and `scripts/check-floreo.sh`: contrast (4.5:1 for body text, 3:1 for large text and UI, in both themes), self-containment (no `<`, `@import` or non-`data:` `url(`, 12 KB cap on the fences that go into one document together: the token fence, the extra fence and the one type fence, and a style file may not exceed 64 KB), a `light-dark()` pair for every colour, the print block and `prefers-reduced-motion`.
- Taste rules, warnings only: shadows, gradients, side stripes, more than one accent.

## Writing a style

`/floreo:style` (`skills/style/SKILL.md`) is the authoring workflow: interview, token fence, optional ornament and type fences, optional art brief, check, screenshot review, and promotion of art only when asked. It writes only `.floreo/styles/<name>.md`.

## How the freeze is enforced

`scripts/test-styles.sh` fails if any name in `scripts/fixtures/contract-1.txt` is missing from the Base CSS Block. CI runs it on every push and pull request. New names are added to the fixture by hand when the base block gains them.

## Not covered

Layout-level templates such as `swiss-baseline` and `bauhaus-baseline` have their own markup. They are standalone pages, not styles, and are outside this contract.
