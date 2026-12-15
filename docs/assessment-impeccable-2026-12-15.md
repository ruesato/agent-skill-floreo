# Assessment: should Floreo keep depending on impeccable?

Date: 2026-12-15. Scope: `skills/floreo/SKILL.md` Phase 3 (lines 149-164), Design System, Base CSS Block, Styles, Quality Checklist; `DESIGN.md`, `PRODUCT.md`, `.impeccable/design.json`; impeccable's own source. No skill files were changed.

## Recommendation

**Drop Phase 3 and absorb a short list of impeccable's rules into Floreo.** Keep one prose line in the Integration section saying a user may run impeccable on a finished document by hand, the same way `frontend-design` is mentioned there today. Do not keep an automatic call.

The three strongest reasons:

1. **Impeccable's current rules contradict Floreo's design on purpose-built features.** Its craft floor bans the eyebrow above a heading outright, flags numbered section labels, and treats mono labels as a "technical costume". Every Floreo document has an `.ey` eyebrow above its `h1` (Page Skeleton), `swiss-baseline` hangs section numbers in the margin, and `DESIGN.md` makes mono uppercase labels one of its three voices. A faithful polish pass would delete or flag these.
2. **The precondition points at the wrong design context.** Phase 3 runs only when the user's project has a `PRODUCT.md`. In a user's project that file describes the user's product (their app, their brand), not Floreo. Polish then applies that product's palette, type and "world" to a reading document. Floreo already has the right channel for project identity: `floreo:brand-color` with a contrast check. The only project where the precondition fits is this repository.
3. **The cost is high and lands on most users as nothing.** It needs a second skill most users won't have, a native engine binary that impeccable downloads from GitHub releases and runs, a browser for screenshots, and a full pass on the main model. Users without impeccable get nothing; users with it pay tokens and time for a pass that pulls against Floreo's rules. It also keeps a `/impeccable polish` command in the directory copy, which is the kind of "step that starts another agent or command" the policy check looks for.

## 1. What impeccable is

Verified by cloning `github.com/pbakaus/impeccable` (commit `9e3373e`, 2026-12-15, `package.json` version 4.13.16, Apache-2.0, author Paul Bakaus) and reading `plugin/skills/impeccable/`. A web search also turned up listings on third-party directories (claudemarketplaces.com, skills.sh, tessl.io); those were not used as evidence.

- **One skill with about 25 sub-commands** (`polish`, `audit`, `critique`, `typeset`, `layout`, `colorize`, `init`, `document` and others). `SKILL.md` is 7.7 KB; its `reference/` folder is about 365 KB of playbooks loaded per command.
- **`init` is the current name for what Floreo calls `teach`.** `teach` still works as an alias, so Floreo's skip message is not broken, but it names the old verb.
- **It runs a native engine.** `scripts/impeccable` is a launcher that runs a platform binary, downloading it from `github.com/pbakaus/impeccable/releases` and checking it against a bundled checksum list when no local copy exists. The skill's setup step runs `impeccable context` once per session. Polish also asks for `impeccable shot` (desktop and mobile screenshots) and `impeccable measure align`.
- **It has a rule-based detector** (Rust crates under `crates/`) with about 60 rules: `low-contrast`, `line-length`, `heading-rhythm`, `flat-type-hierarchy`, `tight-leading`, `tiny-text`, `undersized-ui-text`, `skipped-heading`, `justified-text`, `text-overflow`, `kicker-above-heading`, `numbered-section-labels`, `cream-palette`, `side-tab`, `gradient-text`, `em-dash-overuse`, `marketing-buzzword`, `aphoristic-cadence`, `theater-slop-phrase` and more.
- **What `polish` actually does** (`reference/polish.md`, 5.8 KB): read the project's `DESIGN.md` and tokens, classify drift, take screenshots at desktop and mobile, triage functional defects before cosmetic ones, then fix flow, layout and type, color and contrast, interaction states, and copy consistency. It must "preserve the incumbent visual world" and must not redesign. Before any UI edit it loads `reference/craft-floor.md` (4.0 KB) of checks and bans.

I did not run the engine. An attempt to run the launcher in this session was blocked, so every statement about detector behavior below comes from reading rule descriptions and source, not from output on a Floreo file. **Unverified:** what polish would actually change on a real Floreo document.

### What SKILL.md claims versus what impeccable says today

| SKILL.md line 164 claims | Impeccable source today |
|---|---|
| Typography scale and weight contrast | True in kind: `flat-type-hierarchy` wants at least a 1.25x step between heading and body roles; craft floor asks for clear scale and weight steps. |
| Spacing rhythm, "deliberate variation vs. uniform padding" | True: `monotonous-spacing` and `heading-rhythm` (more space above a heading than below). |
| "OKLCH tinted neutrals, chroma-aware palette" | Out of date. Polish says "use semantic tokens across themes". OKLCH appears only in `colorize.md` and `document.md`, and `colorize.md` says to use the project's existing color space. |
| Corrects "design drift from Floreo's component patterns" | Not what it does. Polish measures drift against the project's `DESIGN.md`, which in a user's project is the user's product, not Floreo. |

## 2. What impeccable adds over Floreo today

Measured against Floreo's own rules, the overlap is large. Floreo already enforces most of what polish checks:

| Area | Floreo already has | Impeccable adds |
|---|---|---|
| Measure | `p,ul,ol,.sub,dl{max-width:68ch}` | Nothing (`line-length` wants about 65-75ch). |
| Leading | body 1.7, dark 1.75; headings 1.2-1.3 | Nothing (`tight-leading` floor is 1.3 for body). |
| Contrast | 4.5:1 and 3:1 rules; `--cat` derivation; contrast pass in `check-floreo-style.py`, **styled documents only** | A contrast check on every document, not only styled ones. |
| Type scale | h1 clamp 2-2.75rem, h2 1.625rem, h3 1.25rem, body 1rem: steps of 1.3x and 1.25x | A written floor (1.25x) that protects document-specific CSS. |
| Heading balance | `text-wrap:balance` on h1-h4 | Nothing. |
| Heading spacing | Sections carry 3-4.5rem bottom margin; `:not(h2)+h3{margin-top:2rem}` | A written rule ("more space above a heading than below") that protects document-specific CSS. |
| Side stripes, gradients, shadows | Banned or warned already | Nothing. |
| Small text | Labels at .75rem; badges `.bdg`, `.slbl` and the reading-interface ToC heading at .7rem (11.2px) | `undersized-ui-text` (under 11px) and `tiny-text`. Relevant to SVG charts, below. |
| Heading order | Not checked | `skipped-heading`. |
| Justified text | Not addressed | `justified-text`. |
| Generated-copy tells | `PRODUCT.md` says "no filler"; the Lead Capitalization Rule | `em-dash-overuse` (8 or more at about one per 500 characters), `marketing-buzzword`, `aphoristic-cadence`, `theater-slop-phrase`. |
| Rendered checks | None; Floreo reads source | `text-overflow`, `body-text-viewport-edge` and screenshot review at desktop and mobile. |

One concrete gap found while comparing: Floreo's SVG chart patterns set `<text>` at `font-size="9"` and `"10"` (milestone and heatmap patterns, `SKILL.md` around lines 1658-1692 and 1836). Charts scale with `max-width:100%`, so the 560-unit milestone chart in a 328px column (a 360px phone less the 16px gutters) renders its 9 and 10 unit labels at roughly 5-6px, and the 360-unit heatmap's 10-unit legend at about 9px. The 200-unit donut does not shrink, so its 9-unit label stays at 9px, still under 11. Impeccable's text-size rules would flag this if run on a phone-width render. That is worth fixing in Floreo directly, with or without impeccable.

### Where impeccable would fight Floreo

From `reference/craft-floor.md` and the detector rules:

- **`kicker-above-heading`**: "A tiny tracked uppercase or small-caps label sitting as its own block directly above a heading is banned outright." The craft floor marks it "ban: no brief earns it back; delete the label". This is Floreo's `.ey` eyebrow, in every document's header.
- **`numbered-section-labels`**: flags numbers next to section headings repeated section after section. `swiss-baseline` hangs section numbers in the margin by design.
- **"Monospace as a technical costume"**: Floreo uses mono for eyebrows, table headers, timestamps, footers and stat labels.
- **"Hero-metric template: big number, small label, supporting stats, accent"**: close to Floreo's `.stats` stat block (serif number in accent, mono label).
- **"System display faces ... Source and self-host a matching face"** via `impeccable font-fetch`. Floreo deliberately uses only installed fonts. An embedded font would break the size budgets (session-close hard limit 30 KB) even when inlined as a `data:` URI.
- **Read mode says the product's "world owns the frame"**: masthead, palette, type and a signature move from the product. On a Floreo document that means the user's product branding, not Floreo's.

Polish's "the brief wins" and "refinement preserves" principles may soften some of this when the project's `DESIGN.md` documents eyebrows. In this repository it does (`DESIGN.md` line 151, 206). In a user's project it will not. **Unverified:** how an agent weighs the craft-floor ban against a `DESIGN.md` that endorses eyebrows.

Not a conflict: `cream-palette` triggers on warm off-whites where red minus blue is 6-48. Floreo's `--cb` `#fafaf9` has a difference of 1, so it passes.

## 3. What the dependency costs

- **Reach.** Phase 3 runs only with impeccable installed and a `PRODUCT.md` present. Most Floreo users have neither, so most users get nothing from it, while every reader of the skill pays for the section's text.
- **Tokens and time per render (estimate, not measured).** Instructions alone: impeccable `SKILL.md` 7.7 KB, `polish.md` 5.8 KB, `craft-floor.md` 4.0 KB, plus `impeccable context` output and possibly `mode-read.md` 4.4 KB, so roughly 5-6k tokens. Then reading the whole document (baselines here run 7-60 KB, so roughly 2-15k tokens), two or more screenshots, and the edits. This runs on the main model, which undoes the token saving Phase 2 gets by handing markup to a small model. Wall-clock time includes an engine download on first use and a headless browser for screenshots.
- **A second tool chain.** Impeccable downloads and runs a native binary and drives a browser. Floreo's README says Floreo does not run commands on its own; Phase 3 is the one place it asks another skill that does.
- **Breaking Floreo's rules.** `SKILL.md` already needs step 4 to undo external dependencies polish adds, and the Styles section skips Phase 3 because it "would undo the style". The earlier assessment (`docs/assessment-custom-templates-2026-12-11.md`) recorded that polish writes colors the checker cannot parse. The craft-floor bans above add more risk: deleted eyebrows, renumbered or unnumbered sections, fetched fonts.
- **Wrong context.** As above: the `PRODUCT.md` precondition binds polish to the host project's product, not to Floreo.
- **Directory policy.** The directory copy (built with `scripts/build-directory.sh HEAD`, 152 KiB of 500 KiB) still contains the `/impeccable polish` code block and the `/impeccable teach` hint. Rewording to a sentence (the parallel session's work) may satisfy the check; dropping the phase removes the question.
- **Maintenance.** `SKILL.md`'s description of impeccable is already stale (OKLCH claim, `teach` verb). `.impeccable/design.json` in this repository is stale too: it still lists Georgia, Courier New and an 860px container, which the Base CSS Block has since changed. Every Floreo release would need to track an upstream that moves fast (version 4.13.16 today).

## 4. Alternatives

- **`frontend-design` (Anthropic).** Verified as a real plugin by a web search that returned Anthropic's own marketplace page (`claude.com/marketplace/plugins/frontend-design`), and impeccable's own README says it grew out of it. Its stated aim is "bold aesthetic choices, distinctive typography and color palettes, high-impact animations". That is the wrong register for Floreo's reading documents (`PRODUCT.md` rejects marketing pages and animation). Floreo already mentions it in Integration as an opt-in for presentation documents; leave that as is.
- **Impeccable's `audit` or `critique` instead of `polish`.** Same skill, same engine, same costs and same craft-floor conflicts. Not better.
- **Running impeccable's detector in CI on this repository only.** Possible as a maintainer tool, since the detector is a standalone CLI. It would need an ignore list for `kicker-above-heading`, `numbered-section-labels` and the mono-label rules. Optional, and outside the skill.
- **Other design skills or plugins.** I found none I could verify as a better fit for HTML reading documents, so none are named here.
- **Absorb into Floreo.** Recommended. Details below.

## 5. What to absorb, and where

Each item is a written rule plus, where it can be checked from source, a warning in `scripts/check-floreo.sh`. Sizes are bytes of `SKILL.md` text, estimated.

| # | Rule | Where in `SKILL.md` | Size | Checker |
|---|---|---|---|---|
| 1 | **Heading rhythm.** More space above a heading than below it; document-specific CSS must not reverse this. | Design System > Spacing (after the `--s` scale) | ~180 B | No (needs computed styles). |
| 2 | **Type steps.** Adjacent heading roles and body differ by at least 1.25x; document CSS that resizes headings keeps this. | Design System > Typography (after the type scale) | ~160 B | WARN: parse `h1`-`h3` font-size overrides in the document's own CSS. |
| 3 | **Text floor.** No text renders below 11px. SVG `<text>` in a chart wider than 360 units uses at least 12 user units; change the milestone and heatmap patterns' 9 and 10 to 11 or 12. | SVG Charts and Diagrams (the shared rules list) | ~220 B, plus editing about 10 pattern lines | WARN: SVG `font-size` under 11, CSS `font-size` under .69rem. |
| 4 | **No skipped heading levels.** `h1` then `h2` then `h3`; a card title inside a section is `h3`, never `h4` under an `h2`. | Quality Checklist | ~110 B | WARN, easy in the existing perl pass. |
| 5 | **No justified text.** Body copy is left-aligned. | Base CSS Block note or Quality Checklist | ~60 B | WARN on `text-align:justify`. |
| 6 | **Contrast on every document.** Run the existing contrast pass for unstyled documents too (also recommended in the 2026-12-11 assessment). | Quality Checklist line rewording; Automated validation paragraph | ~120 B | Extend the `floreo:style` branch of `check-floreo.sh` to call `check-floreo-style.py --doc` for all documents. |
| 7 | **Generated-copy tells.** In Phase 1 prose: no em-dash saturation, no SaaS buzzwords (streamline, empower, supercharge, world-class, cutting-edge), no "Not X. Y." aphorism pattern repeated across sections, no calling things "theater". Say what the thing does. | Phase 1, step 4 ("Write all prose ...") | ~400 B | WARN: em-dash count and density in body text; a short buzzword list. |

Total added to `SKILL.md`: about 1.3 KB. Removing Phase 3 (lines 149-164 plus the styled-document skip in Styles step 6 and the checklist's "Phase 3 skipped" clause) frees about 1.9 KB (1.6 KB for the phase, 0.2 KB for the Styles step, a little for the checklist clause). **Net: about 0.6 KB smaller.** The directory copy would stay near 152 KiB of its 500 KiB limit. `check-floreo.sh` is not in the directory copy, so its growth (an estimated 40-70 lines of perl and bash) has no directory cost.

Also on removal:

- Delete step 6 of "How to apply" in Styles and the "Phase 3 skipped" clause in the last checklist item, or the skill refers to a phase that no longer exists.
- Update README "Runs." and `scripts/directory/README.md` line 91, which describe the impeccable step.
- Decide what to do with `.impeccable/design.json` (stale, see section 3). `PRODUCT.md` and `DESIGN.md` are still useful as Floreo's own design record and can stay.
- Add one prose line to Integration, without a command: users who have impeccable can run its polish on a finished document themselves, knowing it may remove eyebrows and section numbers.

Rules not worth absorbing: `cream-palette`, `overused-font` and the hero, glass and glow bans (Floreo already avoids them or they don't apply); the font-fetch advice (breaks self-containment); the rendered checks (`text-overflow`, screenshot review), which need a browser Floreo does not assume.

## Open questions for the maintainer

1. Has Phase 3 ever produced a change you kept on a real Floreo document? If yes, which kind; that would move items up or down the absorb list.
2. Keep a one-line Integration mention of impeccable, or remove the name entirely so the directory copy never names it?
3. For rule 3, raise SVG label sizes in the patterns now (changes how existing charts look), or only add the checker warning?
4. Should impeccable's detector run in this repository's CI with an ignore list, as a maintainer-only check?
5. Delete or regenerate `.impeccable/design.json`?
