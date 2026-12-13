# Floreo style contract 1

Frozen on 2026-12-13. A style file declares `floreo-contract: 1` to say it targets this contract.

## What is frozen

Within contract 1 the following are only ever added to. They are never renamed, removed or given a different meaning. A change that would break an existing style needs contract 2.

- **File location.** `.floreo/styles/<name>.md` in the project. There is no user-level folder. To reuse a style, copy or symlink it into each project.
- **Frontmatter keys.** `name` (matches the file name), `description`, `floreo-contract`, `accent-policy` (`brand` or `fixed`). Other keys are ignored.
- **Fences.** The first plain `css` fence overrides tokens. An optional `css extra` fence adds rules. The extra fence is experimental in contract 1: its rules may need rework when the markup changes, but the fence itself stays.
- **Tokens.** Every custom property defined in the Base CSS Block of `skills/floreo/SKILL.md` (45 at freeze). The names are listed in `scripts/fixtures/contract-1.txt`.
- **Class names.** The classes in the Base CSS Block (21 at freeze, same file).
- **Document markers.** `<meta name="floreo:style" content="<name>">`, the `STYLE: <name>` Content Plan line, and the `/* floreo:style */` and `/* /floreo:style */` region markers.
- **Accent rule.** A brand color replaces the style's `--ca` under `accent-policy: brand` unless it fails the contrast limits, in which case the style's own accent is used and the user is told.

## What a style may not do

- Hard rules, enforced by `scripts/check-floreo-style.py` and `scripts/check-floreo.sh`: contrast (4.5:1 for body text, 3:1 for large text and UI, in both themes), self-containment (no `<`, `@import` or non-`data:` `url(`, 12 KB cap on the two fences together), a `light-dark()` pair for every colour, the print block and `prefers-reduced-motion`.
- Taste rules, warnings only: shadows, gradients, side stripes, more than one accent.

## How the freeze is enforced

`scripts/test-styles.sh` fails if any name in `scripts/fixtures/contract-1.txt` is missing from the Base CSS Block. CI runs it on every push and pull request. New names are added to the fixture by hand when the base block gains them.

## Not covered

Layout-level templates such as `swiss-baseline` and `bauhaus-baseline` have their own markup. They are standalone pages, not styles, and are outside this contract.
