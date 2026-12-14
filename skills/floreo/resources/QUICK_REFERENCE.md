# Floreo Quick Reference

## Class names
`.pg` page wrapper · `.hd` header · `.fn` footer · `.sc` section  
`.card` card · `.grid` card grid · `.tbl` table · `.tw` table wrapper  
`.note` info callout · `.warn` warning callout · `.tip` tip callout  
`.fig` figure/chart · `.code` code block · `.kv` key-value list · `.bdg` status badge  
`.stats`/`.stat`/`.stat.key` number row · `.da`/`.dr`/`.dc` diff rows

## CSS variable tokens
`--cb` bg · `--cs` surface · `--cs2` subtle surface (table headers, row dividers) · `--cbr` border  
`--ct` text · `--cm` muted · `--cq` quiet  
`--ca` accent fill · `--cat` accent as text (derived; use for links, eyebrows, badges) · `--cab` accent-bg tint · `--con` text on accent fill  
`--cw-bg`/`--cw` warn amber · `--cg-bg`/`--cg` success green · `--cr-bg` removed/destructive tint · `--cc`/`--cct` code surface/text  
`--f-h` heading font · `--f-b` body font · `--f-m` mono font  
`--s1`–`--s8` spacing (4px→64px) · `--t-xs`–`--t-4xl` type scale (.75rem→3rem)  
`--r` radius · `--w-pg` page width · `--t-h1`/`--t-h2` heading sizes · `--w-h` heading weight (a style overrides these)

Dark mode follows the OS: `:root` sets `color-scheme:light dark` and each colour token is a `light-dark(light,dark)` pair. `--cat-mix` and `--body-lh` are not colours, so a `prefers-color-scheme` block sets them. `data-theme="light|dark"` on `<html>` pins a scheme (`interactive: theme` adds the toggle). Never hard-code hex where a token exists

## Styles
Optional. A style is `.floreo/styles/<name>.md` (frontmatter + a `css` fence of token overrides, optional `css extra` fence). Apply only when named by the user, a draft's `style:` key, or `floreo:style:` in an instruction file. Style CSS goes after the base block between `/* floreo:style */` and `/* /floreo:style */`. Brand color beats the style's accent unless `accent-policy: fixed`. Skip Phase 3. Optional generated art (`art: generate`, a style with a `floreo-art` brief): one-ink SVG layers in a `/* floreo:art */` region after the style region, a `floreo:art` meta and an `ART:` line. Full rules: SKILL.md, Styles

## Content rules
- **Lead paragraphs** (subtitle, first paragraph of each section, first line of a callout) open with a capitalized word. Dates, numbers and IDs go in the eyebrow, meta or footer, not at the start of a lead
- **Two-column data is stacked, not tabled.** Label above value in `<dl class="kv"><dt>Key<dd>Value</dl>`. A `<table>` needs 3+ columns
- **Large datasets (more than 8 rows, or more than 3 comparable columns): overview, then detail.** An SVG infographic first (counts, distribution, heatmap), the full `.tbl` data grid after it
- **Header is flush left** at desktop widths. No indent on `.hd`, its subtitle or its deck

## Accent color by doc type
`#2563eb` technical (default) · `#dc2626` warning/incident · `#16a34a` success  
`#7c3aed` planning · `#0891b2` research · `#d97706` caution

## Skeleton (minimal)
```html
<!DOCTYPE html><html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="floreo:type" content="report"><meta name="floreo:created" content="YYYY-MM-DD">
<meta name="floreo:model" content="claude-sonnet-4-6"><meta name="floreo:version" content="1">
<title>Title</title><style>/* base css */</style></head><body>
<div class="pg"><header class="hd"><h1>Title</h1></header>
<main><section class="sc"><h2>Section</h2><p>Content.</p></section></main>
<footer class="fn">source · date</footer></div></body></html>
```

## Markup subagent invocation
```
Subagent tool, cheapest capable model (e.g. Haiku in Claude Code, flash/flash_lite in Antigravity, or lightweight subagent in Codex)
Provide: Content Plan + Floreo base CSS + requirements from SKILL.md
Receive: complete HTML file
```

## Two-phase rule
Phase 1 (capable model): content, structure, prose  
Phase 2 (most efficient model): markup composition from Content Plan
