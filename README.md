# Floreo

*Floreo* — Latin: I flower. I bloom. I flourish.

A cross-client agent skill plugin (Claude Code, Google Antigravity, Gemini CLI, and OpenAI Codex) that turns agent-created content into polished, self-contained HTML documents. Agents write the markup; you see the rendered page.

![Side by side. Left: a Floreo Markdown draft of the Harbor Mobile Receipts launch retrospective, with YAML frontmatter, a stat-block, a chart:line intent block, and orange hint tags. Right: the same retrospective rendered as an HTML page with a large title, a numbered Summary section, three headline stats, a line chart of weekly mobile share, and a contents sidebar.](https://raw.githubusercontent.com/ruesato/agent-skill-floreo/main/assets/readme/draft-to-render.webp)

*Left: the Floreo Markdown draft. Right: the HTML page Floreo rendered from it. Both are the sample on [plugins.ryanuesato.com/floreo](https://plugins.ryanuesato.com/floreo).*

---

## Why

Agents default to Markdown. Markdown is fine for source control, but it's a poor reading surface: no visual hierarchy, no tables that scan easily, no charts, no sidebar navigation, no print layout. For anything a human actually reads — a report, a plan, a post-incident review — it undersells the content.

Floreo gives every agent output a consistent visual layer: a design system with typography, color tokens, dark mode, responsive layout, and a component library (tables, cards, timelines, code blocks, callouts, stat blocks, flow diagrams). The result is a single `.html` file with no external dependencies that opens instantly in any browser and looks like it was made by a designer.

Secondary benefit: the HTML is also structured for agents. Stable `data-floreo-id` section attributes enable section-level diffs. Embedded `<meta floreo:*>` tags make documents grep-able and catalog-able. A `<script type="application/floreo">` block preserves the original Content Plan so future agents can update the document without reverse-engineering markup.

---

## What it produces

Any document type an agent generates:

| Template | Use case |
|---|---|
| Report / Summary | Analysis, research brief, findings |
| Architecture Decision Record | Technical decisions with context |
| Incident Report | Post-mortems with timeline and action items |
| Sprint Retrospective | Team health, velocity, action items |
| Onboarding Guide | Step-by-step setup for new team members |
| API Reference | Endpoint docs with request/response examples |
| Project Proposal | Problem, solution, metrics, timeline, risks |
| Agent Brief | Multi-agent context handoff |
| Session-Close Summary | End-of-session context for the next agent |

![Three rendered Floreo documents in a row. A user experience review of the Harbor expense submission flow with a large title and a contents sidebar. A session-close summary for cross-client plugin packaging with headline stats and a table of changes. A report explaining how Floreo works, with stats and a numbered contents list.](https://raw.githubusercontent.com/ruesato/agent-skill-floreo/main/assets/readme/templates.webp)

*Left to right: a review report, a session-close summary, and an explainer report, each a single HTML file.*

---

## Install

### Claude Code

Claude Code plugins require a two-step install: register the marketplace, then install the plugin.

```text
/plugin marketplace add ruesato/plugins
/plugin install floreo@ruesato-plugins
```

If GitHub SSH keys are not configured on your machine, add the marketplace over HTTPS instead:

```text
/plugin marketplace add https://github.com/ruesato/plugins.git
/plugin install floreo@ruesato-plugins
```

This installs Floreo at user scope (available in every project). To limit to a single project, add `--scope project` to the install command. Both `/floreo` and `/floreo:draft` are available immediately in any Claude Code session.

To test from a local clone without publishing:

```bash
claude --plugin-dir /path/to/agent-skill-floreo
```

Use `/reload-plugins` after editing skill files to pick up changes without restarting.

### Google Antigravity

Install as a native Antigravity plugin with the Antigravity CLI:

```bash
agy plugin install https://github.com/ruesato/agent-skill-floreo.git
```

Or clone it directly into your global Antigravity plugins folder (works in the Antigravity app and IDE without the CLI):

```bash
git clone https://github.com/ruesato/agent-skill-floreo.git ~/.gemini/config/plugins/floreo
```

### Gemini CLI

Install Floreo as a Gemini CLI extension, then restart Gemini CLI:

```bash
gemini extensions install https://github.com/ruesato/agent-skill-floreo
```

Floreo needs a Gemini CLI release that supports Agent Skills. After the restart, `/skills list` shows Floreo's five skills, and Gemini uses them when a request matches, such as "draft a Floreo report on this week's incidents". The `/floreo`, `/floreo:draft`, `/floreo:style`, `/floreo:setup`, and `/floreo:unsetup` commands work as they do in Claude Code. Run `gemini extensions update floreo` to pick up new versions.

### OpenAI Codex

Add the repository as a Codex plugin marketplace, then install the plugin:

```bash
codex plugin marketplace add ruesato/agent-skill-floreo
codex plugin add floreo@agent-skill-floreo
```

Or install the skill bundle with `skills.sh` (add `-g` to install globally):

```bash
npx skills add ruesato/agent-skill-floreo --agent codex
```

### Other Agent Skills clients

```bash
npx skills add ruesato/agent-skill-floreo
```

---

## Usage

### One-shot — invoke and render directly

Call the skill before writing a document:

```
/floreo
```

Then describe what you want. The agent produces a structured Content Plan and composes a complete `.html` file written to `docs/`.

### Two-phase — draft first, render when ready

For documents that need iteration — multiple revision rounds, human edits between passes, or content that isn't fully decided yet — use the draft workflow:

**Step 1: Draft**

```
/floreo:draft
```

The agent produces a Floreo Markdown file (`docs/[slug].md`) — clean prose, intent blocks for rich elements, no HTML boilerplate. Edit it freely by hand or ask the agent to revise sections. Token-efficient: no template overhead during iteration.

**Step 2: Render**

```
/floreo docs/[slug].md
```

When the content is close to final, pass the draft file to `/floreo`. The render agent converts every intent block to a polished HTML component, applies any hints, and writes `docs/[slug].html`.

### Automatic — set-and-forget per project

Run once in any project to embed an auto-invoke rule in the project's instructions file (`AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`):

```
/floreo:setup
```

After that, the agent uses Floreo automatically for any human-readable output in that project — no explicit invocation needed.

To reverse it, run `/floreo:unsetup` (or invoke `unsetup` in Codex/Antigravity) — removes the auto-invoke rule. Explicit invocation works as usual afterward.

---

## Floreo Markdown Format

Floreo Markdown is the source format for the draft workflow. It is plain markdown with three additions:

### Frontmatter

```yaml
---
title: Q1 Performance Review
type: report            # report | analysis | plan | proposal | incident | retrospective | brief | tutorial
accent: technical       # technical | warning | success | planning | research
interactive: toc        # toc | search | collapsible | tabs | none
date: 2026-05-27        # optional
author: Name            # optional
---
```

### Intent blocks

Rich elements are declared as fenced intent blocks. The render agent implements them:

````markdown
```chart:bar
title: Revenue by Quarter
labels: [Q1, Q2, Q3, Q4]
data: [42000, 58000, 71000, 63000]
unit: $
```

```diagram:flow
User submits form → Validate input → Save to DB → Send confirmation
```

```callout:warning
Churn increased 12% in the SMB segment.
```

```stat-block
Revenue: $2.4M
Growth: +18% YoY
NPS: 72
```
````

**Supported block types:** `chart:bar`, `chart:bar-h`, `chart:line`, `chart:donut`, `chart:milestone`, `diagram:flow`, `diagram:timeline`, `callout:info`, `callout:warning`, `callout:success`, `stat-block`, `decision-table`, `steps`

### Hints

Annotate any element with `<hint>` to give the render agent implementation instructions. Hints are stripped from the final HTML.

```markdown
```chart:bar
labels: [Q1, Q2, Q3, Q4]
data: [42, 58, 71, 63]
<hint>horizontal layout, muted palette, highlight Q3 as the peak</hint>
```
```

```markdown
## Executive Summary

<hint>Lead with the win. Two sentences max. Cut any hedging.</hint>

Content here...
```

**Tracking hint state during revision cycles** — add a `status` attribute to mark whether a hint has been acted on:

| Status | Render behavior |
|---|---|
| *(none)* / `pending` / `approved` | Apply normally, strip from HTML |
| `resolved` | Strip without applying (author already fixed it) |
| `rejected` | Preserve as `<!-- floreo:hint (rejected): … -->` comment |

```markdown
<hint status="resolved">Restructure as a numbered list.</hint>
<hint status="rejected" reason="audience is non-technical">Add a glossary table.</hint>
```

Legacy `applied="false"` is still supported as an alias for `status="rejected"` (without a reason).

---

## How it works

### One-shot path

**Phase 1 — Content** (current model): Understand audience and purpose. Determine information hierarchy. Choose visual treatment for each data-heavy section. Write a structured Content Plan.

**Phase 2 — Markup** (efficient subagent, e.g. Haiku / Flash): Compose the HTML from the Content Plan. Mechanical work delegated to the cheapest capable model.

### Two-phase path

**Draft phase** (`/floreo:draft`): Produce a Floreo Markdown file. Pure content — no template overhead. Edit in any text editor or iterate with the agent. `<hint>` tags capture implementation intent inline.

**Render phase** (`/floreo [file.md]`): Read the draft, process intent blocks into HTML components, apply hints, compose the full Floreo template. Hints marked `rejected` (or legacy `applied="false"`) are preserved as HTML comments; `resolved` hints are stripped without applying.

Output (both paths): a single `.html` file with all CSS and JS inline. No CDN. No external fonts. Opens offline.

---

## Design system highlights

- **System fonts** — no external load, instant render
- **CSS custom properties** — `--ca` (accent), `--cb` (background), `--cs` (surface), `--ct` (text), and more; swap accent color by document type
- **Dark mode** — automatic via `@media (prefers-color-scheme: dark)`
- **Component library** — tables, cards, callouts, code blocks, stat blocks, timelines, numbered steps, before/after splits, collapsible sections, diff tables, table of contents
- **SVG charts** — inline bar charts, line charts, donut charts, flow diagrams, milestone charts; no raster images
- **Optional reading interface** — sticky ToC, in-doc search with match navigation, copy-as-Markdown export
- **Optional styles (experimental)** — a style is one Markdown file at `.floreo/styles/<name>.md` that re-skins the colors, type and shape of a document without changing its content or structure. Floreo applies one only when you name it, a draft sets `style: <name>`, or `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` sets `floreo:style: <name>`. Styles are CSS only, and the repository's `.floreo/styles/` holds examples: `riso` (risograph print), `whimsy` (pen and ink), `spec-sheet` (drafting paper, numbered sections, ruled fact lists, no art), `poster` (black, white and yellow with a hard header block), `oversized-type` (an orange field with a huge cropped title), `vignelli` (a black title band, a serif for reading, heavy section bars and one red used as a fill) and `minimal-oat` and `minimal-cool` (minimalism, tokens only). A style can also carry per-document-type fences, so the header art follows the document type, and an optional art brief that lets an agent with a way to draw make its own header art for the document. Styles are read from the project only, so to reuse one across projects copy or symlink the file into each project's `.floreo/styles/`. The format may still change

---

## Document anatomy

Every Floreo document includes:

- `<meta name="floreo:type|created|model|version">` — machine-readable metadata for cataloging and discovery
- `data-floreo-id` on every `<section>` — stable IDs for diffs and deep-links across versions
- `<script type="application/floreo" id="content-plan">` — the original Content Plan, embedded for future agent updates

---

## What Floreo runs, writes, and sends

Floreo is five skills, which are written instructions the agent follows. The plugin has no hooks, no MCP servers, and no programs that run when it loads. The `commands/` folder holds five Gemini CLI command files, and each one is a short prompt that tells Gemini to use one of the skills. The copy in Anthropic's plugin directory holds only the `floreo`, `draft` and `style` skills, a shorter README (`scripts/directory/README.md`), the license, and the icon. It leaves out `setup` and `unsetup`, because the directory refuses text that names agent instruction files, and it has no `commands/` or `scripts/` folder. `reference/scripts.md` says how to run the scripts the skills mention.

- **Writes.** Drafts (`.md`) and rendered pages (`.html`) go in the project's `docs/` folder, or the folder the project already uses for documents. Floreo adds a `-v2` suffix instead of overwriting an existing file. `/floreo:style` writes one file, `.floreo/styles/<name>.md`, and asks before changing a style that already exists. `/floreo:setup` appends a `## floreo` section to the project's `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`, and creates `CLAUDE.md` or `AGENTS.md` if none exists. `/floreo:unsetup` removes that section and nothing else.
- **Runs.** The render step can hand the HTML markup to a subagent on a smaller model, such as Haiku in Claude Code. If the separate `impeccable` skill is installed and the project has a `PRODUCT.md`, Floreo runs `/impeccable polish` on the finished page. Floreo does not run shell commands on its own. The skill mentions three scripts in this repository that you or your agent can run by hand: `scripts/check-floreo.sh` and `scripts/check-floreo-style.py` only read `.html` and style files and report problems, and `scripts/migrate-floreo.sh` updates `.html` files in a folder you name, keeping a `.bak` copy of each, or writes `.md` files beside them.
- **Sends and fetches.** Nothing. Floreo makes no network requests, and the pages it writes load no fonts, stylesheets, scripts, or images from the web. A page stores one value in the browser, the reader's light or dark choice (`localStorage` key `floreo-theme`), and its copy buttons write to the clipboard only when clicked.

The maintainer scripts `scripts/scan-skills.sh` (the security scan below), `scripts/readme-images.mjs` (rebuilds the README images from the live site), `scripts/test-styles.sh`, `scripts/render-style-sample.py` and `scripts/style-screenshots.mjs` (test and preview the example styles), `scripts/sketches/` (the pen that draws the whimsy sketches), `scripts/floreo_art.py`, `scripts/test-art.py` and `scripts/art/raster_to_mask.py` (checks for generated art, and an optional Pillow helper that turns a model's image into a mask) and `scripts/build-directory.sh` (builds the `directory` branch that Anthropic's plugin directory follows) are for working on this repository and are not used by the plugin.

---

## Security scanning

Every skill under `skills/` is scanned by [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) in CI on push and pull request. **The build fails on any non-suppressed finding.**

This repo ships scripts that run from agent sessions under implicit trust — `scripts/migrate-floreo.sh` patches `.html` files and writes `.md`/`.bak` files inside the project, and the `setup`/`unsetup` skills rewrite the project's `CLAUDE.md`. That is exactly the taint, sink, and persistence surface SkillSpector's static pass examines.

Run it locally:

```bash
uv tool install git+https://github.com/NVIDIA/skillspector.git
scripts/scan-skills.sh            # every skill
scripts/scan-skills.sh floreo     # one skill
```

Reviewed false positives are suppressed in `.skillspector-baseline.yaml`, each with a written reason. **Never suppress a finding you have not understood.** Suppressions are fingerprints bound to the decoded source text and to the scanner version, so they fail closed: editing the excused text, or bumping the pinned SkillSpector version in `.github/workflows/skillspector.yml`, brings the finding back for re-review rather than keeping it silently suppressed.

The LLM semantic stage runs only when `ANTHROPIC_API_KEY` is present and falls back to static-only otherwise, so the same green check can mean two depths of scan. `scripts/scan-skills.sh` prints the mode it ran in and stamps it into every uploaded report.

This complements `scripts/check-floreo.sh`; it does not replace it. `check-floreo.sh` validates generated documents against the quality checklist, SkillSpector is the CI security gate.

---

## License

MIT
