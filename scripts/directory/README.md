# Floreo

*Floreo* — Latin: I flower. I bloom. I flourish.

Floreo turns agent-created content into polished, self-contained HTML documents. Agents write the markup; you see the rendered page.

![Side by side. Left: a Floreo Markdown draft of the Harbor Mobile Receipts launch retrospective, with YAML frontmatter, a stat-block, a chart:line intent block, and orange hint tags. Right: the same retrospective rendered as an HTML page with a large title, a numbered Summary section, three headline stats, a line chart of weekly mobile share, and a contents sidebar.](https://raw.githubusercontent.com/ruesato/agent-skill-floreo/main/assets/readme/draft-to-render.webp)

*Left: the Floreo Markdown draft. Right: the HTML page Floreo rendered from it. Both are the sample on [plugins.ryanuesato.com/floreo](https://plugins.ryanuesato.com/floreo).*

---

## Why

Agents default to Markdown. Markdown is fine for source control, but it's a poor reading surface: no visual hierarchy, no tables that scan easily, no charts, no sidebar navigation, no print layout. For anything a human actually reads — a report, a plan, a post-incident review — it undersells the content.

Floreo gives every agent output a consistent visual layer: a design system with typography, color tokens, dark mode, responsive layout, and a component library (tables, cards, timelines, code blocks, callouts, stat blocks, flow diagrams). The result is a single `.html` file with no external dependencies that opens instantly in any browser.

The HTML is also structured for agents. Stable `data-floreo-id` section attributes enable section-level diffs, `<meta floreo:*>` tags make documents easy to catalog, and an embedded Content Plan lets a later agent update the document without reverse-engineering markup.

---

## What it produces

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

---

## Usage

**One-shot.** Run `/floreo`, then describe what you want. The agent produces a Content Plan and writes a complete `.html` file to `docs/`.

**Draft first, render when ready.** For documents that need a few rounds of revision, run `/floreo:draft`. The agent writes a Floreo Markdown file (`docs/<slug>.md`): clean prose, intent blocks for rich elements, no HTML. Edit it by hand or ask for revisions. When it's close to final, run `/floreo docs/<slug>.md` to render it.

**Styles (experimental).** Run `/floreo:style` to write a style: one Markdown file at `.floreo/styles/<name>.md` that re-skins the colors, type and shape of a document without changing its content. Floreo applies a style only when you name it or a draft sets `style: <name>`.

---

## Floreo Markdown

Plain Markdown with three additions.

**Frontmatter** sets the document type, accent, and reading interface:

```yaml
---
title: Q1 Performance Review
type: report            # report | analysis | plan | proposal | incident | retrospective | brief | tutorial
accent: technical       # technical | warning | success | planning | research
interactive: toc        # toc | search | collapsible | tabs | none
---
```

**Intent blocks** declare rich elements, and the render step builds them:

````markdown
```chart:bar
title: Signups by Quarter
labels: [Q1, Q2, Q3, Q4]
data: [420, 580, 710, 630]
```

```callout:warning
Churn increased 12% in the SMB segment.
```
````

Supported blocks: `chart:bar`, `chart:bar-h`, `chart:line`, `chart:donut`, `chart:milestone`, `diagram:flow`, `diagram:timeline`, `callout:info`, `callout:warning`, `callout:success`, `stat-block`, `decision-table`, `steps`.

**Hints** (`<hint>…</hint>`) give the render step instructions for one element, and are stripped from the final page.

---

## What Floreo runs, writes, and sends

This copy of Floreo is three skills: `floreo`, `draft` and `style`. They are written instructions the agent follows. There are no programs, and nothing runs when the plugin loads.

- **Writes.** Drafts (`.md`) and rendered pages (`.html`) go in the project's `docs/` folder, or the folder the project already uses for documents. Floreo adds a `-v2` suffix instead of overwriting an existing file. `/floreo:style` writes one file, `.floreo/styles/<name>.md`, and asks before changing a style that already exists.
- **Runs.** The render step can hand the HTML markup to a smaller, cheaper model. If the separate `impeccable` skill is available and the project has a `PRODUCT.md`, Floreo asks it to polish the finished page. Floreo does not run commands on its own.
- **Sends and fetches.** Nothing. Floreo makes no network requests, and the pages it writes load no fonts, stylesheets, scripts, or images from the web. A page stores one value in the browser, the reader's light or dark choice, and its copy buttons write to the clipboard only when clicked.

The full Floreo project, with checking tools, example styles, and versions for other agents, is at [github.com/ruesato/agent-skill-floreo](https://github.com/ruesato/agent-skill-floreo).

---

## License

MIT
