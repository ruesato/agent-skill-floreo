---
title: Floreo Template Directions, Research and Decisions
type: report
accent: research
interactive: toc
author: Floreo design exploration
date: 2026-12-12
---

## Summary

Floreo is getting new built-in styles beyond default, Swiss and Bauhaus. This document records the trend research, the style candidates we explored with sketches, what we merged, replaced or dropped, and the decision to build **Risograph** and **Whimsy** (pen and ink) first.

The short version: six templates survived (Risograph, Whimsy, Poster one-pager, Oversized type, Minimalism, Spec sheet), plus Tinted glass as an opt-in variant rather than its own template. The user-made template research (a separate session) has to land before any build starts, because it may change where and how templates are defined.

```callout:info
All mood boards in this folder are original sketches made for this exploration. They are not third-party images, and they are directional, not finished templates.
```

## Method and limits

Research ran through web searches of 2026 trend roundups, covering graphic design, TikTok and Instagram aesthetics, web and UI design, YouTube thumbnails, and forward-looking 2027 forecasts published in late 2026.

- **No direct platform access.** Nothing was browsed on TikTok, Instagram or YouTube. Findings come from trend articles, mostly agency and tool-vendor blogs, so treat them as signals and not as measured data.
- **Image hosts were blocked.** The session's network policy refused Wikimedia, Unsplash and an aesthetics reference site (HTTP 403 from the egress proxy), so real third-party reference images could not be pulled. The boards are original sketches instead.
- **Existing styles.** Floreo already ships a default editorial style, `swiss-baseline`, `bauhaus-baseline` and `bauhaus-legacy`, plus document-type baselines (ADR, agent brief, API reference, incident report, onboarding guide) in `docs/baseline/`. New styles had to differ from Swiss and Bauhaus.

```callout:warning
Several sources disagree with each other, and some pages mix up years. Where this document states a number or a name, it comes from a cited page or from our own contrast calculation, and it says which.
```

## What the research says

### Graphic design, 2026

Type is the hero, color is saturated, and layouts are looser. Expressive oversized type, anti-AI texture (grain, risograph, hand-made marks), maximalist color, retro and analog revivals, and collage layouts recur across roundups. Minimalism is not gone but is shifting toward high contrast with one strong focal point. Pantone's 2026 color, Cloud Dancer, was framed as a calm counterweight. Sources: [ManyPixels](https://www.manypixels.co/blog/graphic-design/trends), [Sessions College](https://www.sessions.edu/notes-on-design/discover-the-hottest-graphic-design-trends/), [Digital Synopsis](https://digitalsynopsis.com/design/graphic-design-trends-2026/).

### TikTok and Instagram

Raw and imperfect visuals are gaining on glossy perfection. Grain, flash photography and retro filters are back, minimal and maximal looks coexist, and kinetic type is common on both apps. TikTok favors motion and personality, Instagram rewards high-aesthetic stills and carousels. Whimsigoth is a notable TikTok fashion aesthetic. Sources: [Aesthetics of Photography](https://aestheticsofphotography.com/the-viral-visual-grammar-of-us-instagram-in-2026-aesthetics-algorithms-and-attention/), [Emin Media](https://eminmedia.com/2026-social-media-design-trends/), [COVL](https://madebycovl.com/fashion-tiktok-trends-2026/).

### Web and UI

Bento grids are the most recommended layout pattern, dashboards are the usual fit, and neo-brutalism is divisive because of contrast and navigation risks. Editorial design suits content-led brands. Sources: [Bubble](https://bubble.io/blog/web-design-trends/), [Netguru](https://www.netguru.com/blog/modern-web-design-trends), [SetProduct](https://www.setproduct.com/blog/retro-brutalist-ui-design-2026).

### YouTube

Thumbnail guidance converges on high contrast, two or three colors, one focal point, and designs that survive a phone screen. The shock-face default is fading. Sources: [vidIQ](https://vidiq.com/blog/post/youtube-thumbnail-tips/), [1of10](https://1of10.com/blog/youtube-thumbnail-trends-2026/). This fed the Poster one-pager idea.

### Late 2026 and 2027 signals

- **Glass is retuned, not dropped.** Apple reportedly added a clear-to-tinted readability slider. An anti-glass camp argues that any effect competing with content should go. Sources: [Design Growth](https://designgrowth.co/blog/ui-design-trends-2026-liquid-glass-and-material-3-expressive), [Studio Ubique](https://www.studioubique.com/ui-ux-design-trends/).
- **Structure is shown.** Schematic layouts, intentional incompleteness and monospace type are rising. One source cites a 22 percent rise in typewriter and monospace font searches ([Brandlic](https://brandlic.studio/graphic-design-trends-2027/)).
- **Human-made beats the AI look.** Visible process, hand lettering and real photography are forecast to rise, while glossy generated imagery and purple-blue gradients read as dated ([Envato](https://elements.envato.com/learn/graphic-design-trends), [Jakaria](https://www.jakaria.design/journal/graphic-design-trends-2027), [We and the Color](https://weandthecolor.com/the-top-10-graphic-design-trends-for-2027-are-about-process-not-ai/212398)).
- **Calm base plus one spike.** Earthy greens, olive, clay and cream with one saturated accent ([Lovart](https://www.lovart.ai/blog/color-typography-branding-trends-2027)).
- **Disclosure is a trust topic.** One forecast treats labeling AI-made content as part of trust ([Lollypop](https://lollypop.design/blog/2026/december/design-trends-2027/)).
- **Pantone 2027 is Aqua Splash (14-4812),** announced Dec 1, 2026, replacing Cloud Dancer ([Gulf News](https://gulfnews.com/lifestyle/pantones-2027-color-of-the-year-is-aqua-splash-a-bold-swim-away-from-cloud-dancer-1.500767582), [Hospitality Design](https://hospitalitydesign.com/news/pantone-2027-color-of-the-year-aqua-splash/645362)).

## Candidates and decisions

| Style | What it is | Decision |
|---|---|---|
| Risograph | Two spot inks that overprint, halftone dots, grain, a misregistered headline | **Build first** |
| Whimsy (pen and ink) | Shel Silverstein-style black ink on cream, wobbly line drawings, deadpan serif, one pencil-yellow highlight | **Build first** |
| Poster one-pager | Black, yellow, white, one giant focal element, one info rail, readable on a phone | Build later |
| Oversized type | Cropped display type as the hero with a small body column | Build later, must differ from Swiss and Bauhaus by scale and cropping |
| Minimalism | Dieter Rams, Muji and Japandi: oat paper, charcoal ink, hairlines, a dial motif, one terracotta fill. Two variants, warm oat and cool white | Build later |
| Spec sheet | Exposed structure for late 2026: ticks, dotted-leader facts, numbered callouts, margin notes, a proof-of-process strip | Build later, our pick for the late-2026 look |
| Tinted glass | Frosted panels over a quiet blurred backdrop, body text on near-opaque panels | Variant of Spec sheet or Minimalism, not its own template |

### Replaced, merged or dropped

- **Whimsigoth was replaced by Whimsy.** The dark mystical look was too far from a readable document. The brief became "Shel Silverstein, not Llama Llama: professional and classic, but whimsical".
- **Cloud Dancer was merged into Minimalism** as its cool white variant. The two were nearly the same quiet-neutral idea. Because Pantone moved on to Aqua Splash, the variant is named **cool white**, not Cloud Dancer. The rename was approved and applied to the board on 2026-12-12.
- **Technical Mono was replaced by Spec sheet,** which covers the same ground (monospace, structure, authority) with a stronger late-2026 angle.
- **Bento** was dropped because it collides with the anti-references (identical card grids, SaaS dashboards).
- **Y2K and retro OS** was dropped because the glossy gradients clash with the no-gradient principle.
- **Kinetic type** was dropped because it fights `prefers-reduced-motion` and print.
- **Collage** was dropped because it needs photography, and Floreo files are self-contained.
- **Neon retro-futurism** was dropped for contrast problems.

## Design notes per style

### Risograph (build first)

- **Look.** Paper `#f3eee3`, fluorescent pink `#ff4fa3` and blue `#1f6fc6` as two inks combined with `mix-blend-mode: multiply` inside an isolated stacking context, so overlaps read as a third color.
- **Headline.** Heavy grotesque, with a second copy offset by a few pixels in the other ink to fake misregistration.
- **Texture.** Halftone dots from a `radial-gradient` pattern faded with a mask, plus grain from one tiny inline SVG `feTurbulence` filter. No images.
- **Legibility rule.** Body text sits in one dark ink and never over dots or overprint zones. The sketch puts caption text on a paper-colored strip for this reason.
- **Fits.** Proposals, research briefs, retrospectives.
- **Open.** Dark mode (invert to a dark stock with the same inks, or keep paper?), and how `multiply` prints (not tested).

### Whimsy, pen and ink (build first)

- **Look.** Paper `#fbf8f0`, ink `#1b1b1b`, one highlight `#ffe27a`, a deadpan italic serif title, a mono label line, and a two-line verse deck. Ink on paper is above 15:1.
- **Wobble.** One inline SVG filter (`feTurbulence` at about 0.035 base frequency, two octaves, feeding `feDisplacementMap` at scale about 2.6) applied to the title and the artwork only, never to body text.
- **Illustrations.** The risk is that an agent cannot draw well on the fly. Ship a small fixed library of inline SVG doodles (stacked papers, a figure with a tall hat, a bird, a sun, ground hatching) of roughly 1 to 2 KB each, and let the template place them on the cover, at section breaks and in margins.
- **Body stays plain.** Silverstein, not storybook: no rounded blobs or primary colors, and the drawings never sit behind text. Content stays serious; flavor lives in the cover, deck and doodles.
- **Fits.** Retros, internal updates, onboarding, anything where warmth helps.

### Poster one-pager

Black `#0c0c0c`, yellow `#ffe500`, white. One focal element, a three-column info rail, mobile-first. Yellow on black is about 16:1. Meant for a single-screen summary or a decision request.

### Oversized type

Orange `#ff4b1f` field with near-black ink `#1c0a05` (about 5.7:1, computed), display type cropped off the edges, and a small body column on top. Cream display type on the orange is about 3:1, so it is for very large decorative type only, never body text. Risk: overlap with Swiss and Bauhaus.

### Minimalism, warm oat and cool white

| Token | Warm oat | Cool white |
|---|---|---|
| Paper | `#ece7de` | `#f0eee9` |
| Ink | `#2b2a27` | `#33363a` |
| Hairline | `#b9b2a5` | `#d6d8da` |
| Left edge | Kraft band `#cbb99c` | 1px rule |
| Accent | `#c8552b`, fill only | `#c8552b`, fill only |

Terracotta on oat is about 3.6:1 (computed), so it never carries text. Sources disagree on the Pantone Cloud Dancer hex (`#F0EEE9` versus `#F0ECE5`), and either works. A light sans, a strict left edge, a Braun-style dial and a definition list with hairlines complete it.

### Spec sheet

- **Tokens.** Paper `#f3efe4`, ink `#25281d` (about 13:1, computed), quiet `#5b5e4c`, hairline `#c9c3b0`, clay `#b86a4b` for decoration only, note text clay `#8f4a2f` (about 5.7:1), spike aqua `#22b8b0` as a fill, spike text `#0b6a67` (about 5.6:1). The aqua is inspired by Aqua Splash with an approximated hex, not Pantone's official value.
- **Components.** Ruler and crop marks (cover only), dotted-leader fact list, numbered callouts tied to figures, dimension line, margin notes, requirement IDs, and the provenance strip.
- **Provenance strip.** Sources cited, who drafted, who reviewed, checks passed. It is the most reusable idea from the whole exploration and could ship in every template, because it speaks to the disclosure trend and to Floreo's agent-written documents.
- **Risk.** Rulers and crop marks are decoration, which PRODUCT.md discourages. Keep them on covers. Leaders, callouts and margin notes do real work.
- **Fits.** ADRs, API references, incident reports, onboarding guides.

### Tinted glass (variant only)

- **Rule that keeps it honest.** Body text always sits on a panel at least 85 percent opaque. Only titles and chips ride on lighter glass.
- **Contrast.** Ink `#12222a` on the body panel is about 15:1 over the darkest part of the sketch backdrop (aqua `#62cdc4`), computed.
- **Control.** One `--glass` token sets panel opacity, so a clear-to-tinted slider is cheap.
- **Needs.** A solid fallback without `backdrop-filter`, a print override that flattens panels, and a reduced-transparency rule. Browser support for `prefers-reduced-transparency` looked limited, but that was not verified, so pair it with a manual toggle.
- **Risk.** It fights the anti-gradient and anti-SaaS principles, it dates quickly, and blur on long pages can be heavy.

## Tensions with PRODUCT.md

| Principle | Tension | Resolution |
|---|---|---|
| Documents that persist, no trends that date | Year-named styles age out | Name styles by mood, not year (Cloud Dancer becomes cool white) |
| Considered, not decorated | Crop marks, rulers, doodles, grain | Keep ornament on covers and margins; every body element must earn its place |
| Anti-reference: SaaS dashboard, identical card grids | Bento and glass chips look like dashboards | Bento dropped, glass limited to a variant |
| Anti-reference: marketing landing page | Oversized type can read as a hero | Small body column, restrained use |
| WCAG AA, dark mode, reduced motion, print | Blend modes, filters and blur behave differently in dark mode and print | Each template needs a dark-mode decision, a print override and a contrast check before it ships |

## Build plan

1. **Read the custom-template assessment first.** A separate session assessed the effort and blast radius of letting users add their own templates. It has since been squash-merged to `main` (PR 14) as `docs/assessment-custom-templates-2026-12-11.md`, so this branch needs `origin/main` merged in to see it. Its main findings: the repo has no style-selection mechanism yet (the baselines are applied by a hint in a draft, not by `SKILL.md`), and it recommends a staged Markdown style file, with five questions that block its first step.
2. **Build Risograph and Whimsy.** An earlier version of this plan assumed they would be registered in skill selection the way Swiss and Bauhaus are. The assessment found no such mechanism, so the build path is an open decision: one-off baselines like Swiss (likely `docs/baseline/riso-baseline.html` and `docs/baseline/whimsy-baseline.html`), or styles in the assessment's proposed Step 0 format. Both of these styles are ornamental, so they would need its experimental CSS block.
3. **Then, in order of value:** Minimalism, Spec sheet (and extract the provenance strip as a shared component), Poster, Oversized type, then the glass variant.

Acceptance checklist for each template:

- Every themed token carries both light and dark values, and the dark-mode look has been decided on purpose.
- Contrast at least 4.5:1 for body text and 3:1 for large text and UI, checked in both themes and against the worst-case background.
- Print override (flat colors, no blend-mode or filter surprises) and `prefers-reduced-motion` respected.
- Single self-contained file inside its size budget, with no external fonts or images.
- Lead capitalization rule, header alignment rule and the overview-then-detail rule still hold.
- Output passes `scripts/check-floreo.sh` and the SkillSpector scan.

## Decisions made

These come from the product owner after reading the custom-template assessment, on 2026-12-12.

- **Rename.** Cloud Dancer is now "cool white". Done on the board and in this document.
- **Naming (assessment Q1).** The visual layer is called a style, and "template" stays for document types.
- **Design rules (Q2).** Accessibility, self-containment, dark mode, print and reduced motion are hard rules. The default style's taste rules (no shadows, no gradients, one accent) only warn for user styles.
- **Accent (Q3).** The brand color wins, confirmed twice. The assessment's default also lets a style opt out with `accent-policy: fixed`; that exception is assumed to stay unless the product owner says otherwise.
- **Hand-run validator (Q5).** Yes. A hand-run style checker script is acceptable, like `check-floreo.sh`, and the README should name it.
- **Location (Q4).** Not answered. It does not block Step 0, and the default stands: project-only, in `.floreo/styles/`. An earlier version of this log misread a "yes" as an answer to it.
- **First styles.** Risograph and Whimsy are the Step 0 test styles, in place of Minimalism. Minimalism moves to later. Both chosen styles are ornamental, so the test corpus has no token-only case.
- **Polish pass (Q8).** Skip Phase 3 (`/impeccable polish`) for styled documents. Documents without a style are polished as before. A per-style `polish: true` opt-in can be added later without breaking anything.
- **Q4 (location), settled on 2026-12-12.** Project only. Styles live in `.floreo/styles/`, and there is no user-level folder in contract 1. Cloud sessions have no home-folder files, plugin installs may be overwritten on update, and adding a user-level folder later is additive while removing one is not. To reuse a style across projects, copy or symlink the file into each project.
- **Accent fallback, settled on 2026-12-12.** A brand color that fails the contrast limits for a style is replaced by the style's own accent, and the user is told.
- **Swiss and Bauhaus, settled on 2026-12-12.** They stay standalone baseline pages outside the style system, because they are layouts with their own markup. A layout tier is not planned.
- **Freeze timing, settled on 2026-12-12.** Contract 1 is frozen after the four styles have been used on a real document, not before.
- **Freeze, done on 2026-12-13.** Contract 1 is frozen (`docs/style-contract-1.md`) after four styles were rendered by fresh agents from `SKILL.md` alone. Gaps they reported were settled in `SKILL.md`.
- **Visual refinement, done 2026-12-13.** Whimsy and Riso were reworked: header art now follows the document type through per-type fences (`css type=<floreo:type>`), which is an additive fence kind inside contract 1. Whimsy got a narrow ~65 character column that widens for tables, code and long documents, ten hand-drawn header sketches, section doodles and a wobble filter. Riso got per-type header shapes and cycling section marks.
- **Still open.** Nothing blocks the next style.

## Build status (Step 0)

Built on 2026-12-12 on branch `claude/nice-bardeen-yw6zl2`, in four stages, none released (no version bump).

- **Mechanism.** Base CSS tokens `--r`, `--w-pg`, `--t-h1`, `--t-h2`, `--w-h` (defaults equal the old values), a `## Styles (Optional)` section in `skills/floreo/SKILL.md`, a `floreo:style` meta and `STYLE:` Content Plan line, a marked style region in the document CSS, and Phase 3 skipped for styled documents. `refresh-css` in `scripts/migrate-floreo.sh` now preserves the region.
- **Tooling.** `scripts/check-floreo-style.py` (style files and `--doc`), styled-document checks in `scripts/check-floreo.sh`, `scripts/test-styles.sh`, `scripts/render-style-sample.py` with a kitchen-sink template, and `scripts/style-screenshots.mjs`.
- **Styles.** `.floreo/styles/riso.md` and `.floreo/styles/whimsy.md`, both passing the checker with no warnings, and reviewed in light, dark, print and phone widths.
- **Answers to the open design questions.** Riso in dark mode uses a dark stock with lightened inks, and the grain is dropped in print. Whimsy's drawings are CSS masks so they follow the ink color. The first version dropped the wobble filter; the redesign brought it back as `filter:url("data:image/svg+xml,...#id")` on inline figures, which works in Chromium and is untested in Safari and Firefox (it degrades to straight lines).
- **Findings.** A brand accent must clear 4.5:1 for text on the accent fill and 3:1 against the page in both themes, which is a narrow band (for example `#7c2d12` fails on a dark page at 1.90:1, `#0d8a7e` fails text-on-fill at 4.06:1, `#0f766e` passes). The checker reproduces the known 2.41:1 footer defect in the doc-type baselines.
- **Step 1 so far.** Brand-accent fallback added to the loader. Minimalism built as two token-only styles (`minimal-oat`, `minimal-cool`) as the exit test: it works with no extra CSS. The board's terracotta `#c8552b` fails the accent rules (3.88:1 for dark text on it, 4.20:1 for white), so the styles use `#b84a22` with light text. A CI job runs the style tests. ShellCheck is clean on `scripts/*.sh`. Swiss and Bauhaus are not ported: they are layout templates with their own markup (see the assessment), not palettes.
- **Not done.** Poster and Oversized type are built (2026-12-14, CSS only). Spec sheet is built as a CSS-only style (2026-12-14) without the provenance strip, margin notes or numbered figure callouts, which need markup. Minimalism is built (see above). Step 1 (freeze the format, port the built-ins) and Step 2 (authoring skill) are not started. Safari and Firefox are untested. A style-level `polish: true` opt-in and a user-level styles folder (Q4) are deferred.

## Open questions

- Should the provenance strip become a component in every template?
- Whimsy ships two doodles for now. Does it need a larger library, and should document types get their own?
- Risograph dark mode uses a dark stock (decided in the build). Is that the right call, or paper-only?
- The name: "Whimsy" is the working name. The boards call it "Pen and ink whimsy".

## Technical notes from the sketches

- **Container query units.** `cqw` on the container element itself resolves against an ancestor, or the viewport. Put `container-type` on a wrapper, and size the card's children, not the card.
- **Blend modes.** `mix-blend-mode: multiply` needs `isolation: isolate` on the card so overprint does not blend with the page behind it.
- **SVG filters.** The wobble and grain filters rendered correctly in Chromium. Safari and Firefox were not tested.
- **Small screens.** The boards were checked at desktop width only.

## Reference searches that work

- **Whimsy:** Shel Silverstein's pen-and-ink books (*Where the Sidewalk Ends*, *A Light in the Attic*) and Quentin Blake's loose line work.
- **Risograph:** Felix Pfäffli's Südpol poster at Cooper Hewitt, and the risograph guides from SAIC and MCAD.
- **Poster:** Josef Müller-Brockmann's Beethoven poster.
- **Minimalism:** Dieter Rams' ten principles of good design with Braun and Vitsoe product shots, Muji art direction by Kenya Hara, and his book *Designing Design*. Pantone's 2026 Cloud Dancer palettes page for the cool variant.
- **Dropped whimsigoth, kept for reference:** Margo Chase (Buffy branding, Cher's Sanctuary catalog) and Vaughan Oliver's 4AD covers.

## Files

Everything below is in `docs/research/template-directions-2026-12-12/`.

| File | What it shows |
|---|---|
| `board.html`, `board.png` | The six first-round panels: Risograph, Poster one-pager, Oversized type, Pen and ink whimsy, and Minimalism in warm oat and cool white |
| `ink.png` | Close-up of the pen and ink panel |
| `late2026.html`, `late2026.png` | Spec sheet and Tinted glass, each as a cover and an inner page |
