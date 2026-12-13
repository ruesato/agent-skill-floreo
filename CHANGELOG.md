# Changelog

All notable changes to Floreo are documented here. Follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format and [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

### Added

- **Styles (experimental)** — a style is a Markdown file at `.floreo/styles/<name>.md` with four frontmatter keys and one or two CSS fences. It overrides the base tokens and can add ornament, and Floreo applies it only when asked (a named style, `style:` in a draft, or `floreo:style:` in an instruction file). A styled document carries a `floreo:style` meta, a `STYLE:` line in its Content Plan and a marked style region in its CSS. Styled documents skip Phase 3 polish. Accent follows the project's brand color unless the style sets `accent-policy: fixed`. Four examples ship in the repository: `riso`, `whimsy`, and the token-only `minimal-oat` and `minimal-cool`. A brand color that fails the contrast limits for a style (4.5:1 for text on the accent fill, 3:1 against the page, in both themes) is replaced by the style's own accent, and the user is told.
- **Style tokens** — the base CSS gains `--r`, `--w-pg`, `--t-h1`, `--t-h2` and `--w-h`. Their defaults equal the old values, so unstyled documents render the same.
- **`scripts/check-floreo-style.py`** — a hand-run checker for a style file (allowed keys, safe CSS, 12 KB cap, contrast of the resolved tokens in both themes) and, with `--doc`, for a styled document. Hard rules (contrast, self-containment, light-dark pairs, print, reduced motion) are errors. Taste rules (shadows, gradients, side stripes) only warn.
- **Styled-document checks in `scripts/check-floreo.sh`** — marker and meta consistency, no `@import` or non-`data:` `url()` in the region, a print block, reduced motion and the contrast pass. Documents without a `floreo:style` meta are checked as before.
- **CI job for styles** — `.github/workflows/checks.yml` runs `scripts/test-styles.sh`.
- **Style test tooling** — `scripts/test-styles.sh` (good and bad fixtures plus broken copies of a rendered sample), `scripts/render-style-sample.py` and `scripts/style-screenshots.mjs`.

### Changed

- **Style contract 1 is frozen** (`docs/style-contract-1.md`). Tokens, class names, frontmatter keys, fence kinds and document markers are only added to within contract 1. `scripts/test-styles.sh` fails if a frozen name disappears from the base block.
- **Render rules for gaps in a draft** — a draft with no description gets no subtitle, unlabelled callouts get their component label, charts and stat blocks are never derived from numbers in prose, the base block and style region are copied verbatim, section ids turn each run of other characters into one hyphen, and `author` and `date` go in the eyebrow. A styled document always writes its resolved `--ca` and puts the same hex in the Content Plan's `ACCENT:` line. A document rendered from a draft embeds a condensed plan with a `SOURCE:` line. The base block size note now says ~8 KB, and a type with no budget row uses the Research brief budget.

### Fixed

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
