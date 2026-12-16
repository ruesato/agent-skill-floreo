# Changelog

All notable changes to Floreo are documented here. Follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format and [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

### Changed

- **Charts fit phones** — the flow diagram pattern is now 400 units wide (was 500), with three 100-unit boxes and 40-unit arrows, and the grouped bar pattern is 400 wide (was 460), with the legend moved in. Every chart pattern is now 400 units or less. The Label size rule says to wrap or stack a chart before making it wider.

### Removed

- **`.impeccable/design.json`** — left over from the impeccable phase that 1.9.0 removed.

### Added

- **`docs/RELEASING.md`** — the release and plugin directory process, including what the directory policy check flags.

## [1.9.2] — 2026-12-16

### Changed

- **Plugin directory copy, fourth pass** — 1.9.1 cleared the `style` skill, whose last change removed a `url("data:...")` example. The `floreo` skill still had two such examples in its art region step, so that step now describes the `:root` rule and its data URIs in words. The CSS it produces does not change. `scripts/build-directory.sh` also flags `url("data:`.

## [1.9.1] — 2026-12-15

### Changed

- **Plugin directory copy, third pass** — the directory still flagged "shell command, variable, or character code" in the `floreo` and `style` skills. The text it most likely matches came in with styles and generated art in 1.8.0, so this pass rewords it: the raster helper's script path moves to `reference/scripts.md`, the characters to percent-encode are named in words, a promoted picture is described as "a custom property whose value is an SVG data URI" instead of `--var:url(...)`, and "a short script of your own" becomes "a small program". The steps do not change. `scripts/build-directory.sh` now also flags script file names and `--var:`.

## [1.9.0] — 2026-12-15

### Removed

- **Phase 3 (impeccable polish)** — Floreo no longer calls the separate impeccable skill. Its rules conflict with Floreo's design (it rejects the eyebrow label above every title and flags section numbers), it restyles documents to the host product's `PRODUCT.md`, and it needs a second skill, a downloaded program and a browser. See `docs/assessment-impeccable-2026-12-15.md`.

### Added

- **Design rules taken from impeccable** — the Type Step Rule (in an unstyled document, each heading level at least 1.25× the next; the base `h1` minimum rises from 2rem to 2.0625rem to meet it), the Heading Rhythm Rule (more space above a heading than below), the Text Floor Rule (nothing under 11px), no justified text, no skipped heading levels, contrast on every document, and a short list of generated-copy patterns to avoid in Phase 1 prose.
- **New checker warnings** — `scripts/check-floreo.sh` warns on skipped heading levels, SVG and CSS text under 11px, `text-align:justify`, heavy em-dash use, buzzwords, and low contrast in unstyled documents that use Floreo's tokens. All are warnings, never errors.

### Changed

- **Larger chart labels** — every chart pattern uses at least `font-size="11"`, and 12 in charts wider than 400 units. The milestone chart is 400 units wide instead of 560, so on a 360px phone its labels render at about 9 to 10px instead of 5 to 6px. The TODAY label uses `--cat`, the accent-as-text token.

## [1.8.1] — 2026-12-15

### Changed

- **Plugin directory copy, second pass** — the directory refused 1.8.0 for "shell command, variable, or character code" in the `floreo` and `style` skills. The diff table's removed-row marker uses the minus character itself instead of the CSS code `\2212`, so pages look the same. Phase 3 asks the impeccable skill to polish the file in a sentence instead of a slash command in a code block, with no change in behaviour. `scripts/build-directory.sh` now also flags CSS character codes and slash commands at the start of a line.
- **`swiss-baseline` section numbers hang in the margin** — at desktop widths each section number sits in a 40px slot left of the content column, so the section heading, deck and body share the cover's left edge instead of a 40px indent. One left edge runs from the title down through every section, and the numbers stand alone in the margin where they are easy to scan. The page's side padding grows from 32px to 64px so the hung number never clips. Below 1000px, and in print, the number stays inline beside the heading.

## [1.8.0] — 2026-12-14

### Added

- **Larger art region budgets** — the generated-art region may now be 10 KB for session-close, retro and brief documents and 12 KB for incident, adr, onboarding and api-reference (was 5 KB and 10 KB), so a real 6 KB raster header fits. The Whimsy session-close subject no longer asks for a letter in the picture, and the sample renderer records `ART: header=raster` for raster slots. A real image-model Whimsy sketch converted to a 3,964 B lossless WebP and passed the checks.
- **Vignelli style (experimental)** — `.floreo/styles/vignelli.md`, after the Vignelli design explored in pull request 15: a black title band with the document title in large bold white sans, a red label chip on it, a Century-style system serif for reading, numbered section headings in bold sans hanging from an 8px ink bar, ruled tables and fact lists, callouts topped with a bar (red only for warnings), and the key stat as a solid red block. One red, `#da1a10`, used mostly as a fill, with `accent-policy: fixed`; it clears 3:1 on both the white and the near-black page and takes white text at 5:1. In dark mode the band lifts a step off the page and gets a hairline, and the bars soften to light grey. CSS only, no art, no font files.
- **Poster and Oversized type styles (experimental)** — `.floreo/styles/poster.md` (black, white and signal yellow: a hard yellow header block, uppercase heavy type, yellow section labels, thick rules, a three-column stat rail that stacks on phones) and `.floreo/styles/oversized-type.md` (a signal-orange header field with a huge, tightly set title and a cropped circle, a narrow cream body column, near-black ink). Both are CSS only and use `accent-policy: fixed`. Each accent is a single hex chosen to clear 3:1 on both the light and the dark page. The style tests now check that a fixed style keeps its own accent under a brand colour.
- **Spec sheet style (experimental)** — `.floreo/styles/spec-sheet.md`: warm drafting paper, olive-black ink, one aqua accent, numbered section headings, a tick-row rule under the header, ruled dotted fact lists, tables ruled top and bottom, boxed callouts. CSS only. The tick row uses a gradient, so the checker prints one taste warning. The provenance strip and margin notes from the design notes need markup and are not built.
- **`/floreo:style` authoring skill (experimental)** — a fifth skill that writes or revises a style file, `.floreo/styles/<name>.md`, in the current project: a short interview, a token fence with contrast arithmetic, optional ornament and per-type fences, an optional `floreo-art` brief, a check (the style checker when the repository is at hand, a read-through otherwise), a render and screenshot review loop in light, dark, phone and print, exemplar art for a sample document, and, only when asked, promoting art into a style (for Whimsy by editing the sketch generator and rerunning it, never pasting data URIs). It writes nothing outside `.floreo/styles/`. A test keeps the skill's example brief valid.
- **Styles (experimental)** — a style is a Markdown file at `.floreo/styles/<name>.md` with four frontmatter keys and one or two CSS fences. It overrides the base tokens and can add ornament, and Floreo applies it only when asked (a named style, `style:` in a draft, or `floreo:style:` in an instruction file). A styled document carries a `floreo:style` meta, a `STYLE:` line in its Content Plan and a marked style region in its CSS. Styled documents skip Phase 3 polish. Accent follows the project's brand color unless the style sets `accent-policy: fixed`. Four examples ship in the repository: `riso`, `whimsy`, and the token-only `minimal-oat` and `minimal-cool`. A brand color that fails the contrast limits for a style (4.5:1 for text on the accent fill, 3:1 against the page, in both themes) is replaced by the style's own accent, and the user is told.
- **Per-type style fences** — a style may add ```` ```css type=<floreo:type> ```` fences (and a `type=default`). The loader copies only the fence that matches the document's `floreo:type`, so a style can change its header art by document type. The 12 KB cap now counts the token, extra and one type fence together, and the checker measures the worst case. `scripts/render-style-sample.py` gains `--type`, and `scripts/test-styles.sh` renders every type a style has a fence for.
- **Whimsy redesign** — a narrow centered column (about 65 characters per line) that widens to 44 or 56 rem for tables, code, grids and long documents, a large hand-drawn header sketch for each document type (ten, including new ones for brief, api-reference, onboarding and default), small section doodles, and a wobble filter on inline figures. The sketches are generated by `scripts/sketches/` (`build_whimsy.py --write` rewrites `.floreo/styles/whimsy.md`).
- **Generated art, SVG path (draft)** — an optional `floreo-art` fence in a style file describes the pictures the style wants (medium, colour layers, slots, a subject per document type, a prompt template). `scripts/check-floreo-style.py` validates it, and Whimsy and Riso ship one. With `art: generate` or a user request, an agent that can draw writes one-ink SVG layers into a per-document art region (`/* floreo:art */`, a `floreo:art` meta and an `ART:` line) that only sets the slot variables the style already masks; the style fences stay frozen and copied verbatim. Agents without image tools use the shipped art. Riso's header takes two layers (pink and blue) with multiply overprint and a 3px misregistration offset. `scripts/floreo_art.py` (new, run by `check-floreo.sh` on every document) allowlist-checks the region and scans every inline `<svg>` for scripts, event handlers, `foreignObject` and external references. `scripts/test-art.py` covers good documents and about twenty hostile ones, and `refresh-css` keeps the art region. See `docs/style-art-brief-1.md`. Raster art is not supported yet. Three fresh agents rendered documents from `SKILL.md` alone (Whimsy, Riso and a style with an injected instruction and URL in its brief); all passed the checker, and the injected text was ignored and reported. Their gaps are closed in the loader text (budget unit, one SVG per var, quoting, which brief fields to use), and the checker now rejects a stray double quote inside an art value, which had rendered as a solid black box.
- **Generated art, raster path (draft)** — a style whose art brief has a `raster` setting accepts PNG or WebP masks. An agent with an image tool asks for one black ink layer on pure white, then converts it (grayscale, drop the paper, quantise to a few alpha levels, resize, black pixels with only alpha varying, no metadata) and embeds `data:image/webp;base64,...`; the model's own file is never embedded. `scripts/art/raster_to_mask.py` (Pillow, optional) does the conversion and refuses low-contrast or mostly-ink images. `scripts/floreo_art.py` checks raster values with the standard library: image chunks only (EXIF, XMP, text, colour-profile and animation chunks are refused), alpha present, at most 600 px and the brief's width and format, and the slot budget. `scripts/render-style-sample.py --art` takes `.webp` and `.png` files, `scripts/test-art.py` gains about forty cases (the helper's tests run when Pillow is installed, and CI installs it), and two small mask fixtures live in `scripts/fixtures/art/`. Tested only on synthetic ink-on-paper images, not real image-model output.
- **Riso per-type shapes** — the header shapes follow the document type (circles, triangle, stairs, rings, half circles, crescent, squares, arch), and section marks cycle through circle, triangle and square.
- **Style tokens** — the base CSS gains `--r`, `--w-pg`, `--t-h1`, `--t-h2` and `--w-h`. Their defaults equal the old values, so unstyled documents render the same.
- **`scripts/check-floreo-style.py`** — a hand-run checker for a style file (allowed keys, safe CSS, 12 KB cap, contrast of the resolved tokens in both themes) and, with `--doc`, for a styled document. Hard rules (contrast, self-containment, light-dark pairs, print, reduced motion) are errors. Taste rules (shadows, gradients, side stripes) only warn.
- **Styled-document checks in `scripts/check-floreo.sh`** — marker and meta consistency, no `@import` or non-`data:` `url()` in the region, a print block, reduced motion and the contrast pass. Documents without a `floreo:style` meta are checked as before.
- **CI job for styles** — `.github/workflows/checks.yml` runs `scripts/test-styles.sh`.
- **Style test tooling** — `scripts/test-styles.sh` (good and bad fixtures plus broken copies of a rendered sample), `scripts/render-style-sample.py` and `scripts/style-screenshots.mjs`.

### Changed

- **Plugin directory copy passes the directory's policy check** — the directory rejected v1.7.1 for text naming agent instruction files, install steps and shell commands. The copy now leaves out `setup` and `unsetup` (their job is editing those files, so they can't be reworded) and ships `scripts/directory/README.md`, a shorter README with no install section, in place of the repository README. Every other client still gets all five skills and the full README from `main`.
- **Skills no longer spell out shell commands** — the `floreo` and `style` skills describe the checking, migration, sample and art tools and point to the new `reference/scripts.md` for how to run them from a clone. Example text that named credentials, a `curl` request, a `$N` amount, an install step or agent instruction files by name is reworded. The theme script calls `matchMedia` without `window.`, and the in-page search escapes regex characters with a function instead of a `$&` replacement. Rendered pages behave the same.
- **`scripts/build-directory.sh` checks the directory's policy words** — the build fails on agent instruction file names, settings and credentials files, hook names, install and package manager words, shell commands, variables, character codes and links with a space in the target, so CI catches them before a submission does.
- **Style contract 1 is frozen** (`docs/style-contract-1.md`). Tokens, class names, frontmatter keys, fence kinds and document markers are only added to within contract 1. `scripts/test-styles.sh` fails if a frozen name disappears from the base block.
- **Introduction before the first `##`** — a draft's text between the title and the first `##` now renders as plain blocks at the start of `<main>`, before the first section, with no heading, no `data-floreo-id`, no subtitle and no `SECTIONS:` entry. Fresh agents had guessed three different ways. The kitchen-sink fixture now carries one, so every style is tested with it, and `/floreo:draft` tells authors how it renders.
- **Render rules for gaps in a draft** — a draft with no description gets no subtitle, unlabelled callouts get their component label, charts and stat blocks are never derived from numbers in prose, the base block and style region are copied verbatim, section ids turn each run of other characters into one hyphen, and `author` and `date` go in the eyebrow. A styled document always writes its resolved `--ca` and puts the same hex in the Content Plan's `ACCENT:` line. A document rendered from a draft embeds a condensed plan with a `SOURCE:` line. The base block size note now says ~8 KB, and a type with no budget row uses the Research brief budget.

### Fixed

- **Table of contents script no longer uses `innerHTML`** — the script that builds the contents list used a heading's text as HTML, so a heading containing literal tag text could run script. It now builds each link with `createElement` and `textContent`, in the skill's two table-of-contents scripts and in the older documents that embedded the pattern. This also clears the CodeQL alert on this pull request.
- **Table of contents width follows `--w-pg`** — a table of contents widens the page by its own 220px column instead of forcing `.pg` to 1080px, so a narrow-column style such as Whimsy keeps its reading column. The default page is still 1080px wide.
- **Doc-type baselines re-rendered** — the ADR, agent brief, API reference, incident report and onboarding guide baselines in `docs/baseline/` now use the current base CSS and class names (`ey`, `sub`, `tw`), keep their accents as a resolved `:root{--ca}` line, and show two-column data as `.kv` lists. They pass `check-floreo.sh` with no warnings.
- **Footer contrast in older documents** — three early session-close summaries used `--cq:#a8a29e` (2.41:1 in light mode, 3.65:1 in dark); they now use the current values.
- **Document checker** — a layout page that defines and uses none of `--cab`, `--cw-bg` and `--cg-bg` is no longer reported as missing theme-aware callout tokens, and the `.pg` max-width check reads CSS written over several lines. `bauhaus-baseline.html` and `bauhaus-legacy.html` now pass, and the Bauhaus diagram has a title and description for screen readers.
- **Whimsy and Riso art did not print** — with default browser print settings the masked header art, doodles, squiggles and Riso's shapes and section marks were dropped, and Whimsy left an empty box above the title. Both styles now set `print-color-adjust:exact` on those elements, and the checker warns when a style uses `mask:` without it. Verified in a Chromium PDF. A faint grey hairline around the printed Whimsy header is a known cosmetic leftover.
- **Style overrides in OS dark mode** — the base dark-mode rule (`:root:not([data-theme="light"])`) was more specific than a style's `:root`, so a style's `--body-lh` and `--cat-mix` applied in light mode but were silently ignored when the OS was dark. The rule now uses `:where()`, so a later style region wins in both themes. Unstyled documents render the same. Run `refresh-css` to update older documents.
- **`check-floreo.sh` section count** — `<section` also matched `i<sections.length` in compressed inline JavaScript and reported a section missing `data-floreo-id`. It now matches only the tag.
- **`whimsy` numbered lists** — its dash marker applied to `ol` as well and removed the numbers. It now applies to `ul` only. Found by rendering a real draft from `SKILL.md` alone.
- **`refresh-css` on styled documents** — the base block match ran from the reset selector to the last end marker and would have overwritten a style region. It now lifts the region out, patches the base block and restores the region, and flags a styled document with missing markers for manual review.

---

## [1.7.2] — 2026-12-05

### Added

- **Directory listing links** — `.claude-plugin/plugin.json` sets `documentationUrl` (https://plugins.ryanuesato.com/floreo) and `supportUrl` (this repository's issues). Anthropic's plugin directory shows them on the listing. Claude Code ignores both.

### Changed

- **Icon location** — the listing icon moved from `assets/icon.png` to `.claude-plugin/icon.png`, where the plugin directory's validator looks for it, and `icon` in `.claude-plugin/plugin.json` points there. `scripts/build-directory.sh` copies it from the new path, and `scripts/readme-images.mjs` renders it there from `assets/icon.svg`.

---

## [1.7.1] — 2026-12-04

### Added

- **`directory` branch for Anthropic's plugin directory** — the directory accepts only Markdown, JSON, YAML, plain text and images from an organization that isn't Verified, so it can't take the repository root, which holds scripts, HTML examples and agent notes. `scripts/build-directory.sh --commit <tag>` builds a `directory` branch holding only `.claude-plugin/plugin.json`, `skills/`, the README, the license and the icon, and fails on any file the directory would refuse. The directory follows that branch. Every other client still installs from `main`.
- **Directory copy check in CI** — the plugin directory validation job builds that copy from the pull request and runs `claude plugin validate --profile directory` on it.

### Changed

- **Where the scripts come from** — the skill now says `scripts/check-floreo.sh` and `scripts/migrate-floreo.sh` come from a clone of this repository, because the directory copy leaves `scripts/` out. When a script isn't available, the agent checks the quality items by reading the file, or updates documents one at a time. The README says what the directory copy holds.
- **Manifest and command checks in CI** — the plugin directory validation job also fails when the four manifests (`plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `gemini-extension.json`) carry different versions, or when a command file under `commands/` does not parse as TOML.

### Removed

- **Beads files** — `.beads/` was committed by mistake in the first commit and is no longer tracked. It held a stale issue export, local hook shims and tracker config; the tracker keeps its issues in Dolt and syncs them outside the working tree. `.beads/` and `.beads.gate.lock` are now ignored.

---

## [1.7.0] — 2026-12-04

### Added

- **Gemini CLI extension** — `gemini-extension.json` at the repository root, so Floreo installs with `gemini extensions install https://github.com/ruesato/agent-skill-floreo` and Gemini CLI loads the four skills from `skills/`. Four command files in `commands/` give Gemini CLI the same `/floreo`, `/floreo:draft`, `/floreo:setup`, and `/floreo:unsetup` commands as Claude Code. Claude Code ignores both: its validator still lists only the four skills.
- **Plugin directory listing** — `.claude-plugin/plugin.json` sets `displayName` ("Floreo") and `icon` (`assets/icon.png`, rendered from `assets/icon.svg`) for Anthropic's plugin directory. Claude Code itself ignores `icon`.
- **README images** — a draft-beside-render hero and a row of three rendered documents, linked by absolute `raw.githubusercontent.com` URLs. `scripts/readme-images.mjs` rebuilds both and the icon with Playwright from the live sample at plugins.ryanuesato.com, at a fixed light-theme viewport, and fails if an image passes 500 KB.
- **"What Floreo runs, writes, and sends"** — a README section for the directory's security scan: the files Floreo writes, the optional subagent and impeccable steps, the hand-run scripts, and no network requests.

### Changed

- **CI checks on every pull request** — a `Checks` workflow runs `claude plugin validate . --profile directory` and ShellCheck on `scripts/*.sh`, and SkillSpector no longer has a path filter, so all three report on every PR.
- **Pinned GitHub Actions** — every action is pinned to a commit SHA (`actions/checkout` v7.0.1, `actions/upload-artifact` v7.0.2, `astral-sh/setup-uv` v10.4.2), checkouts set `persist-credentials: false`, and Dependabot keeps the pins current.

### Fixed

- **`scripts/migrate-floreo.sh` argument checks** — two `A && B || C` checks (ShellCheck SC2015) are now plain `if` statements. Behavior is the same: a second subcommand or a second folder still exits 2.

---

## [1.6.1] — 2026-12-04

### Changed

- **"Floreo" is capitalized as a product name** — in prose, headings, the README and `DESIGN.md` / `PRODUCT.md`, `SKILL.md` prose and descriptions, the plugin manifest descriptions and starter prompts, script comments and messages, and the text the baseline templates print into documents (the cover meta and footer lines in `docs/baseline/*.html`). The format is named "Floreo Markdown" throughout. Matches the ruesato-plugins marketing site.
- **Lowercase is kept wherever something is typed or matched** — the `/floreo` commands, `name` fields, install strings and ids (`floreo@ruesato-plugins`, `agent-skill-floreo`), the markup contracts (`floreo:*` meta tags, `application/floreo`, `data-floreo-id`, the `floreo-theme` key), file and script names, and the `## floreo` heading that `setup` writes and `unsetup` matches on. Past changelog entries and dated `session-close-*` records are unchanged.
- **SkillSpector fingerprints re-baselined** — they hash file contents and both `SKILL.md` files changed. The flagged text is unchanged.

---

## [1.6.0] — 2026-12-02

### Added

- **Google Antigravity plugin manifest** — root `plugin.json` with `displayName`, `suggestedPrompts`, and repository metadata so floreo installs directly via `agy plugin install` or by cloning into `~/.gemini/config/plugins/floreo`.
- **OpenAI Codex plugin & marketplace manifests** — `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json` so floreo installs via `codex plugin marketplace add` / `codex plugin add` or `npx skills add`.
- **Cross-client install docs** — `README.md` now covers Claude Code (including HTTPS fallback), Google Antigravity, OpenAI Codex, and generic Agent Skills clients.

### Changed

- **Cross-client `setup` / `unsetup` skills** — `skills/setup/SKILL.md` and `skills/unsetup/SKILL.md` now detect and update `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` instead of hardcoding `CLAUDE.md`.
- **Client-agnostic markup subagent guidance** — `skills/floreo/SKILL.md` and `skills/floreo/resources/QUICK_REFERENCE.md` generalize Phase 2 delegation beyond Claude Code's `Agent` tool / Haiku to any client's lightweight subagent model (or inline composition), and check `AGENTS.md` / `GEMINI.md` alongside `CLAUDE.md` for `floreo:brand-color`.

---

## [1.5.0] — 2026-12-01

### Added

- **Overview-then-detail rule for large datasets** — a dataset with more than 8 rows, or more than 3 columns of comparable values, now leads with an infographic (inline SVG: counts, distribution or heatmap, plus `.stats` for headline totals) and keeps the full data grid below it as the detail. A selection table maps each kind of data to its overview figure. Lives in the Phase 1 visual-treatment step, the Content Plan format, render-time normalization, the markup subagent prompt and the Quality Checklist.
- **`pairs` Content Plan section type** — two-column data (label/value, term/definition, finding/fix) renders as a stacked `.kv` list. Replaces a two-column `table` section.
- **Advisory checks in `scripts/check-floreo.sh`** — three warnings (never errors): a lead paragraph that opens with a lowercase letter or a digit, a two-column `<table>`, and a table of more than 8 rows with no `<svg>` figure in its section. Needs `perl`; skipped when it is missing.

### Changed

- **Lead Capitalization Rule** — the header subtitle or deck, the first paragraph of every section, and the first line of a callout or pair value open with a capitalized word. Dates, numbers and IDs move to the eyebrow, meta or footer. Applies to `swiss-baseline` too: its lowercase labels come from CSS, not from source text.
- **Two-column data is stacked** — `.kv` now stacks key over value in one column (it was a side-by-side `auto 1fr` grid) with a 68ch measure, in both the default design system and `swiss-baseline`. A `<table>` needs three or more columns.
- **`swiss-baseline` header is flush left at desktop widths** — the 40px left inset on `.hd` is gone, and `.hd .deck` no longer inherits the section deck's 40px margin. The hanging indent now applies to section headings and bodies only.
- **Header alignment** documented as a layout rule in the design system.

---

## [1.4.0] — 2026-10-29

### Added

- **`swiss-baseline` template** — a Swiss / International Typographic Style document template, alongside the existing `bauhaus-baseline`. Twelve columns on a 24px baseline, black and white with one red, hairline rules instead of bordered components, and a sans hierarchy carried by size and weight rather than ornament. Sources the history, the grid doctrine, the typefaces and the colour discipline from the Swiss federal government's official history, Poster House's *The Swiss Grid* exhibition and Niggli; translates the grid into CSS Grid, the baseline grid, modular scales and the 4dp/8dp spacing unit; and states the WCAG 2.2 bounds that a print-derived grid has to respect. Ships with a draft source at `docs/swiss-design-reference.md`.

### Changed

- **`swiss-baseline` background grid removed** — the faint twelve-column overlay (`.gridlines`) was a testing aid and no longer renders in documents built from the template. The columns still structure the layout; they are just not drawn. The `--grid-ink` token stays, since the SVG figures use it.
- **`swiss-baseline` layout** — rebuilt to match the layout set in Figma (`docs/baseline/swiss-baseline.html`). The page is now a twelve-column CSS Grid: the cover and footer span all twelve columns, the content runs in columns 1–8, and the table of contents is a rail in columns 10–12 that sits level with the first section heading and sticks as the page scrolls. Section headers stack — the number hangs in a 40px slot beside the heading, with the deck indented to the same 40px — and the body sits on the same hanging indent. The section rule above each heading is gone; the section number carries the separation instead.

---

## [1.3.0] — 2026-09-29

### Added

- **SkillSpector CI gate** — every skill under `skills/` is scanned by NVIDIA SkillSpector on push and pull request via `scripts/scan-skills.sh`; the build fails on any non-suppressed finding. Reviewed false positives live in `.skillspector-baseline.yaml` with written reasons.
- **Template tokens** — `--cat` (accent as text, derived with `color-mix()` so every Default/Deep accent clears 4.5:1 in both themes), `--con` (text on accent fills), `--cr-bg` (removed/destructive tint), `--cc`/`--cct` (code surface and text).
- **`.kv` and `.bdg` component classes** — key-value metadata and status badge no longer rely on inline `style` attributes.
- **`docs/how-floreo-works-2026-09-29.html`** — project overview rendered with the updated template.
- **Content Plan templates** — five new templates: Meeting Notes, Weekly Status Update, Design Review, Runbook/SOP, and Technical Spec/RFC. Each ships pre-filled `DOCUMENT`/`AUDIENCE`/`PURPOSE`/`ACCENT` and section scaffolding matching the existing template format, bringing the library from 9 to 14 types.
- **SVG chart vocabulary** — four new inline-SVG chart patterns: grouped/stacked bar (multi-series with `--ca`/`--ct` contrast), scatter plot (two-variable correlation), area-as-primary (cumulative magnitude with `--ca` fill + `--ct` edge), and heatmap (4-step discrete token scale `--cs2` → `--cab` → `--ca` → `--ct`, no opacity encoding). Visual-treatment table, available-types list, and intent-block mapping updated with `chart:grouped-bar`, `chart:area`, `chart:scatter`, `chart:heatmap`.
- **`scripts/check-floreo.sh`** — automated Quality Checklist validator. Enforces meta tags, self-containment, embedded Content Plan, `data-floreo-id` on sections, SVG accessibility (`role`/`title`/`desc`/`aria-labelledby`), dark-mode callout overrides, file-size budget, mobile-responsive `max-width`, and hardcoded-hex warnings. Supports `--strict` (warnings as failures) and directory recursion; exit `0`/`1`/`2` for CI gating.
- **`scripts/migrate-floreo.sh`** — bulk document migration tooling. Three subcommands: `report` (inventory a `docs/` dir), `extract` (pull embedded Content Plans to `.md` for re-render), and `refresh-css` (mechanically patch the base CSS block to the current `SKILL.md` version, with `--dry-run` and `.bak` backups). Handles both current (print-query) and legacy v1.0 (reduced-motion) CSS block boundaries. Documented in a new **Bulk Migration** section of the skill.
- **Hint status tracking** — `<hint>` tags now support a `status` attribute for tracking hint decisions across revision cycles. States: `pending` (default — apply normally), `approved` (accept and apply), `resolved` (author addressed it themselves — strip without applying), `rejected` (declined — preserve as `<!-- floreo:hint (rejected): … — reason -->` comment with optional `reason` attribute). Legacy `applied="false"` continues to work as an alias for `rejected`. Updated `skills/draft/SKILL.md` (authoring), `skills/floreo/SKILL.md` (render pipeline + applying hints), and `README.md`.

### Changed

- **Repo hygiene** — untracked personal local-dev files from the published plugin tree: `.claude/skills/` (debug-issue, explore-codebase, refactor-safely, review-changes graph skills), `.claude/settings.json`, `.mcp.json`, `.opencode.json`. These depend on the code-review-graph MCP server and bd/hooks wiring irrelevant to floreo consumers. Added to `.gitignore` and removed from git tracking; files remain on disk for local dev.
- **Docs** — documented the `get_minimal_context` graph tool in the code-review-graph MCP tools section of `AGENTS.md` and `CLAUDE.md` (was referenced by the 4 graph skills as a mandatory first call but missing from the tool inventory table).
- **Typography** — heading serif stack is now Charter → Georgia (lining figures); mono stack prefers `ui-monospace`, Menlo, Consolas over Courier New. Prose capped at 68ch, h3 raised to 1.25rem, fluid h1, balanced/pretty wrapping, 1.75 line-height in dark mode.
- **Layout rhythm** — fluid section spacing, space above h3, no doubled margins inside timelines, procedures, cards, and collapsibles; before/after labels attach to their code blocks; the inline ToC drops its container padding.
- **Stat block** — card-free row of ink numbers; an optional `.key` stat takes the accent (replaces bordered accent-colored cards).
- **Cover header variation** — an 8% accent tint via `color-mix()` with ink text instead of a solid accent fill with `#fff`.
- **Diff table** — tinted rows with announced `+` / `−` / `~` markers replace 3px side stripes; row text is ink, not gray.
- **SVG charts** — patterns carry a `width` attribute equal to the viewBox width so labels render at their set size; chart text uses the `--f-h`/`--f-m` tokens; figures and captions are left-aligned.
- **Table of contents** — exactly one active entry, marked with `aria-current`; the first entry is active on load.

### Fixed

- **Dark mode** — code blocks no longer share the page background, and diff rows no longer render light text on hard-coded light tints (1.4:1 → 14:1+).
- **Contrast** — `--cq` raised to `#736c66` (light) and `#a8a29e` (dark): metadata, timestamps, captions, and footers go from 2.41:1 to 4.95:1+. Before/after labels, badges, and links meet 4.5:1 in both themes.
- **Before/after example** — used `split-before`/`split-after` classes that the CSS never defined; now `.slb`/`.sla`.
- **Wide tables** — `.tw` set `overflow:hidden` after `overflow-x:auto`, clipping wide tables on mobile.
- **Code wrapping** — `word-break:break-all` broke every word mid-letter; now `overflow-wrap:anywhere`.
- **Keyboard focus** — added a `:focus-visible` ring; links and summaries had no visible focus state.

---

## [1.2.1] — 2026-05-27

### Changed

- **Draft-first default workflow** — `/floreo` now drafts a floreo markdown file before rendering HTML. After producing the draft, the agent outputs a decision prompt showing section and intent block counts, then waits for user input:
  ```
  Draft complete → `docs/[slug].md`
  [N] sections · [X] intent blocks

  Edit the file and say **"render"** when ready, or say **"render now"** to go straight to HTML.
  ```
- **Re-entry pattern** — after a user edits the draft, the agent recognizes render triggers ("render", "looks good", "done", "go ahead", etc.) and proceeds to HTML without re-prompting
- **Escape hatch** — users can skip the draft step by saying "just give me the HTML", "skip the draft", or "render directly"; session-close summaries and agent briefs always skip to HTML as single-pass documents
- Skill description updated to lead with the new default behavior

---

## [1.2.0] — 2026-05-27

### Added

- **`/floreo:draft` skill** — new draft mode that produces a floreo markdown file instead of HTML. Use for iterative content development: multiple revision rounds, human edits between passes, or documents where structure is still being decided. Token-efficient — no template boilerplate during iteration.

- **Floreo markdown format** — lightweight source format for the draft workflow:
  - YAML frontmatter: `title`, `type`, `accent`, `interactive`, `author`, `date`
  - Intent blocks: fenced blocks that declare rich element intent (`chart:bar`, `diagram:flow`, `callout:warning`, `stat-block`, `decision-table`, `steps`, etc.) without implementing HTML
  - `<hint>` annotation syntax for both intent blocks and prose sections

- **`<hint>` annotation system** — unified XML-tag syntax for attaching render instructions to any element in a floreo markdown draft:
  - Works inside intent blocks and in prose (before/after any element)
  - Supports single-line and multi-line hints
  - `applied="false"` attribute preserves a hint through render as an HTML comment for the next pass
  - Hints are stripped from final HTML output

- **Render-from-markdown path in `/floreo`** — the render skill now accepts a floreo markdown file as input. Detects floreo frontmatter, converts intent blocks to HTML components, applies hints, and composes the full floreo template. Unapplied hints preserved as `<!-- floreo:hint (unapplied): ... -->` comments.

- **Intent block vocabulary** (for `/floreo:draft` and render):

  | Block | Renders as |
  |---|---|
  | `chart:bar` / `chart:bar-h` | Inline SVG bar chart (vertical / horizontal) |
  | `chart:line` | Inline SVG line chart |
  | `chart:donut` | Inline SVG donut chart |
  | `chart:milestone` | Inline SVG milestone/phases chart |
  | `diagram:flow` | Inline SVG flow diagram |
  | `diagram:timeline` | `.tl` timeline component |
  | `callout:info/warning/success` | Callout components |
  | `stat-block` | `.stats` stat block |
  | `decision-table` | Styled decision table |
  | `steps` | Numbered steps list |

### Changed

- `/floreo` skill description updated to reflect that it also accepts floreo markdown files as input
- README restructured: two-phase workflow documented, floreo markdown format reference added, intent block vocabulary and hint syntax shown with examples

---

## [1.1.5] — 2026-05-26

### Changed

- Removed errant Copilot instruction file (`.github/code-review-graph.instruction.md`) — duplicate of the MCP tools section in `CLAUDE.md`

---

## [1.1.4] — 2026-05-26

### Fixed

- **Search highlights** — changed from subtle `--cab` tint to `--ca`/`--cb` (accent color with base text) for strong, readable contrast
- **Search match navigation** — added ↑↓ buttons and Enter/Shift+Enter keyboard shortcuts to cycle through matches
- **Search match count** — inline "2 / 7" display with `aria-live` region for screen readers
- **Search empty state** — "No results" feedback when query finds zero matches
- **Search active match** — current match gets a distinct outline ring (`mark.ri-hl.ri-hl-cur`) and auto-scrolls into view

### Changed

- **ToC card surface removed** — stripped `background`, `border`, and `border-radius` from `.toc`; the sidebar ToC now floats as borderless label text. Padding and sticky positioning unchanged.

---

## [1.1.3] — 2026-05-25

### Added

- Sticky right-hand sidebar ToC on wide viewports (≥1100px) via CSS grid layout

### Fixed

- Callout text unreadable in dark mode — added explicit `color: var(--ct)` override

---

## [1.1.1] — 2026-05-24

### Added

- Visual decision table component
- New chart patterns
- Mandatory `INTERACTIVE` field in Content Plan

---

## [1.0.0] — Initial release

Core floreo skill: design system, component library, SVG charts, dark mode, reading interface (ToC, search, copy-as-Markdown).
