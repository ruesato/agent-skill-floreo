---
title: User-made templates and style packs, effort and blast radius
type: analysis
accent: planning
interactive: toc
date: 2026-12-11
---

## Summary

Letting users add their own look to Floreo is feasible, but the repo has no style-selection mechanism to extend yet, so the cheapest safe path is staged. Sizes: S is up to 6 focused days, M is 7 to 13, L is 14 to 25. Ranges are for one engineer who knows the repo.

| Option | LOE | Blast radius | Reversibility |
|---|---|---|---|
| A. Convention only (documented folder, no tooling) | S, 3 to 5 days | Medium: one SKILL.md edit, SkillSpector re-baseline, nothing stops a style from breaking contrast or print | High. Prose only, easy to retract |
| B. Declarative style pack with manifest and component slots | L, 14 to 21 days | High: base CSS must be tokenized, 6 SKILL.md sections change, a public format is born | Low once users commit packs to their repos |
| C. Authoring skill (`/floreo:style`) | M, 6 to 10 days, and only on top of a validated format | Medium: new skill, new write surface, new SkillSpector scan, "four skills" copy in the README | Medium. The skill is replaceable, the files it writes are not |
| D. Recommended: staged Markdown style file (frontmatter plus fenced CSS), A then tokens-only B then C | Step 0 S, 4 to 6 days. Step 1 M, 9 to 12. Step 2 M, 6 to 10. Total 19 to 28 | Low to medium per step, because each step is gated | Step 0 high. Step 1 is the commitment point |

## Recommendation

Build Step 0 of option D first: an experimental, documented style file with a hand-run validator, and stop there until real user styles show up. It is the smallest change that lets someone make a Floreo look of their own, and it does not freeze a public manifest format before the base CSS is ready for one.

```diagram:flow
Step 0: experimental style file + validator → Step 1: tokenize base CSS, freeze format, port built-ins → Step 2: authoring skill
```

### Step 0, the smallest useful step (S, 4 to 6 days)

- A style is one Markdown file at `.floreo/styles/<name>.md` in the project. Frontmatter holds `name`, `description`, `floreo-contract: 1` and `accent-policy`. One fenced `css` block holds `:root` token overrides. An optional second block holds extra rules, flagged as experimental.
- The skill gets about 25 lines: where to look, that a style applies only when the user names it or an instruction file sets `floreo:style`, the precedence rule, and the trust rule that only the allowlisted frontmatter keys and the fenced CSS are read.
- The orchestrator merges base CSS and style CSS, then passes the merged block to the Phase 2 subagent in the slot that already holds the base CSS (`skills/floreo/SKILL.md:2084`). The subagent prompt itself does not change.
- Rendered documents carry `<meta name="floreo:style" content="name">` so tooling can tell they are styled.
- Ship `scripts/check-floreo-style.py` (stdlib Python, hand-run like `check-floreo.sh`) for token completeness in both themes, contrast, no `url()`, `@import` or `</style`, and a size cap. Add print-block and reduced-motion checks to `scripts/check-floreo.sh`.
- Fix `refresh-css` so it skips styled documents. This is needed whatever you decide (see the blast radius section).

### Sequencing after Step 0

- Step 1 (M, 9 to 12 days): do the base-CSS tokenization pass, freeze the format as contract 1, port Swiss, Bauhaus and the first one or two of your planned styles into it, add a CI job that validates built-in styles. Do this only after Step 0 produced real styles or real requests.
- Step 2 (M, 6 to 10 days): the authoring skill, once there is a validator it can call and a kitchen-sink sample document to render against.

### Do not build yet

- A style registry, sharing or "install someone's style" flow. It is the largest trust-boundary decision and nobody has asked for it.
- URL import ("make it look like this site"). It would break the "sends and fetches nothing" statement at `README.md:294`.
- HTML or JavaScript inside styles. CSS only.
- Style inheritance, per-component override slots, user-defined document types with their own budgets, embedded font files.
- Layout-level styles (poster one-pager, zine). They need a different page structure, not a different palette.
- A browser-based visual regression suite.

### Questions the product owner must answer first

1. Naming. `SKILL.md` already uses "template" for three things (14 Content Plan templates at `skills/floreo/SKILL.md:275-852`, per-template size budgets at `:903-915`, the "standard Floreo template" at `:2114`). Do you call the visual layer "style" and keep "template" for document types? I assume yes.
2. Which design rules are hard and which are taste? Accessibility, self-containment, dark mode, print and reduced motion are non-negotiable (`DESIGN.md:206`, `PRODUCT.md:42`). No shadows, no gradients and one accent (`DESIGN.md:164-165`, `:132`, `:210`) are the default style's taste. Your planned risograph, whimsigoth and zine styles will break the second group. May user styles?
3. Accent policy. If a style has its own identity color (Swiss is "one red") and a project sets `floreo:brand-color`, who wins? Today brand color overrides every document's accent (`skills/floreo/SKILL.md:1044`).
4. Scope of location. Project only, or also a user-level folder? Cloud sessions like this one have no user-level files.
5. Is a hand-run validator script acceptable under the "Floreo does not run shell commands on its own" posture (`README.md:293`), given that the plugin directory copy omits `scripts/` (`scripts/build-directory.sh:17`)?
6. Do you want your built-in styles to move to the same format (and Swiss and Bauhaus to be re-validated), or stay as one-off baselines?
7. Support promise. Are user styles "unsupported but validated", or do bug reports about them count?
8. May Phase 3 (`/impeccable polish`, `skills/floreo/SKILL.md:149-162`) run on styled documents? It enforces the default design language and may undo a style.

## Findings that change the framing

```callout:warning
Four premises in the brief do not match the repo. Version, template selection, the baselines' status and brand-color parsing all differ from what the proposal assumes.
```

- The repo is at 1.7.2, not 1.6.1. All four manifests agree (`plugin.json:4`, `.claude-plugin/plugin.json:5`, `.codex-plugin/plugin.json:3`, `gemini-extension.json:3`, `CHANGELOG.md:11`) and CI enforces that (`.github/workflows/checks.yml:31`).
- `SKILL.md` never selects among `docs/baseline/*.html`. A grep for `docs/baseline`, `swiss` and `bauhaus` across `skills/` finds only two layout rules that name `swiss-baseline` (`skills/floreo/SKILL.md:991`, `:1055`). The default style is the base CSS block inside the skill (`:1067-1142`), not a file.
- A style is applied today by a `<hint>` in a draft that describes it in prose (`docs/swiss-design-reference.md:13`) and a nonstandard `accent: swiss` value (`:4`) that is not in the documented enum (`skills/draft/SKILL.md:44`). The Swiss session record says the template deliberately made no edit to `SKILL.md` because registering it "would require re-baselining the SkillSpector fingerprints" (`docs/session-close-swiss-baseline-template-2026-10-27.html`).
- `floreo:brand-color` is a prose convention. Only `SKILL.md:1044` and `skills/unsetup/SKILL.md:19,56` mention it, and no script parses it.
- The repo has no tests. CI is plugin validation, manifest agreement, ShellCheck on `scripts/*.sh` and SkillSpector (`checks.yml`, `skillspector.yml`).

## Current architecture, as it relates to this feature

### What is prose, what is data

| Thing | Where it lives | Coupling |
|---|---|---|
| Base CSS and all tokens | Prose block in `skills/floreo/SKILL.md:1067-1142`, palette repeated at `:997-1018` and again in `skills/floreo/resources/QUICK_REFERENCE.md:10-18`, `DESIGN.md` front matter and `.impeccable/design.json` | Four or five copies, all hand-synced |
| Accent by document type | Table at `skills/floreo/SKILL.md:1031-1040`, frontmatter map at `:2182-2186`, again in `skills/draft/SKILL.md:53-59` | Duplicated prose |
| Size budgets | Table at `skills/floreo/SKILL.md:905-915` and a hard-coded `case` in `scripts/check-floreo.sh:66` | Two copies. A new document type falls through to the 100 KB default |
| Markup subagent prompt | `skills/floreo/SKILL.md:2022-2091`, with the base CSS pasted in at `:2084-2085` | Style must reach the subagent through this slot |
| Document contracts | `floreo:type/created/model/version` metas, `data-floreo-id`, `application/floreo` Content Plan, `floreo:assets` | Machine-read by `check-floreo.sh` and `migrate-floreo.sh` |
| Existing "templates" | `docs/baseline/*.html`, three whole-page styles (Bauhaus 38,008 B, Bauhaus legacy 41,734 B, Swiss 48,725 B) and five doc-type samples of about 6 KB | Static examples nothing loads |

### Token system facts a style has to respect

- Every color token is a `light-dark()` pair, so a style must supply both themes for each color (`skills/floreo/SKILL.md:1077-1096`).
- `--cat-mix` (65% light, 45% dark) and `--body-lh` are not colors, so they are set by a `prefers-color-scheme` rule and a `data-theme` rule (`:1097-1099`). A style that changes them must replicate both rules. Swiss avoids this by redefining `--cat` as a `light-dark()` of two `color-mix()` calls (`docs/baseline/swiss-baseline.html:26`).
- The base CSS is only partly tokenized. The `h1` size (`:1106`), `h2` size (`:1107`), `.pg` width (`:1103`), the 8px radius (`:1117`, `:1121`, `:1128`, `:1129`) and heading weight are literals. A token-only style cannot do oversized type or a different shape language until those become tokens.
- Fonts are installed-fonts-only stacks (`:987`). A style cannot ship a typeface without base64, which eats the size budgets.
- The print block forces `color-scheme:light` and resets the mix and line height (`:1141`). Only `transition` is guarded for reduced motion (`:1140`).
- The Reading Interface (`:1806-1940`) and theme toggle (`:1942-2020`) assume the default `.pg`, `.toc` and `.ri-*` structure. Swiss uses a different twelve-column page grid, so layout-changing styles can collide with these.

### How many places must know about a new built-in style today

Nine to twelve: `SKILL.md` selection and palette prose, `QUICK_REFERENCE.md`, `skills/draft/SKILL.md`, the README template table (`README.md:27-37`), `CHANGELOG.md`, a `docs/baseline` file and reference draft, the SkillSpector baseline, `check-floreo.sh` budgets and selectors, and `migrate-floreo.sh`. The manifests and `commands/` need nothing unless a skill is added, because skills are discovered from `./skills/`.

## Design options

### Option A. Convention only

- Experience: the user drops a CSS or HTML file in `.floreo/styles/` and tells the agent "use my X style". Nothing else ships.
- Ships: one new `SKILL.md` section, a README paragraph, a CHANGELOG line. No script.
- Discovery: the agent checks the project folder, then a user-level folder, when a style is named.
- Brand color: undefined unless the section says so. I would say brand color sets `--ca` unless the style declares a fixed accent.
- Document types: orthogonal. Content Plan decides structure, the style decides CSS. The five `docs/baseline` doc-type files are full HTML pages, so they cannot be composed with a style and do not take part.
- Weakness: if "style" means a whole template, each render reads 40 to 50 KB (Swiss is 48,725 B), and nothing keeps the file in step with the tokens. The repo already shows that drift (see Maintenance).

### Option B. Style pack with manifest

- Experience: a small JSON or YAML manifest with tokens per theme, font stacks, accent policy, density, a document-type to accent map, and a fixed list of component override slots.
- Ships: the format spec, a loader and merge step in the render pipeline, `style:` frontmatter, validator, built-ins ported, and the tokenization pass above.
- Merge: Floreo has no build step, so "merge" means the agent appends the style CSS after the base block. A script cannot do it unless the user runs one.
- Constraint: the plugin directory copy accepts only Markdown, JSON, YAML, text and images (`scripts/build-directory.sh:49-52`). Built-in styles that ship in the plugin therefore cannot be `.css`, and must live under `skills/` to ship at all (`:17`).
- Strength: the strongest guarantees and the cleanest story for the three clients.
- Weakness: it decides the slot vocabulary before anyone has built a real style. That is the hard part and the least reversible.

### Option C. Authoring skill

- Experience: `/floreo:style` interviews the user, writes the style, validates it, renders a sample.
- Ships: `skills/style/SKILL.md`, `commands/floreo/style.toml`, a kitchen-sink sample Content Plan (none exists today), and copy changes where the README says "four skills" (`README.md:95`, `:290`).
- Dependency: without a format and validator from A or B it just generates unchecked CSS. The skill would run the validator only from a clone, because `scripts/` is absent from the directory copy (`skills/floreo/SKILL.md:2226`), so it also needs a read-only fallback.
- Risk: a "make it look like this site" request means a network fetch, which contradicts `README.md:294`. Exclude it.

### Option D (better): staged Markdown style file

- One format that serves A now and B later: Markdown with frontmatter and a fenced CSS block. The repo already extracts the base CSS from a fenced block with awk (`scripts/migrate-floreo.sh:81-90`), Markdown is allowed in the directory copy, and agents and humans can both read it.
- Starting with tokens only keeps the validator tractable and the trust surface small. The extra-rules block is the pressure valve and stays experimental until Step 1.
- Reach, my judgement from reading the specs, not measured: tokens alone cover Cloud Dancer and probably technical mono. Oversized type needs the tokenization pass. Whimsigoth and risograph need extra CSS (ornament, grain, blend modes) and will trip the shadow and gradient taste rules. Poster one-pager and zine are layouts, not styles.

### Where files live, per client

| Client | Project scope | User scope | Status |
|---|---|---|---|
| Claude Code | `.floreo/styles/` in the repo, selected via `CLAUDE.md` | A client-neutral `~/.floreo/styles/` | Reasoned only. I ran no client |
| Antigravity | Same, via `AGENTS.md` or `GEMINI.md` (`skills/setup/SKILL.md:17-22`) | The plugin itself is a git clone at `~/.gemini/config/plugins/floreo` (`README.md:84`), so user files must not live inside it | Update behavior and sandbox reads unverified |
| Gemini CLI | Same, via `GEMINI.md` | Installed as an extension and updated by command (`README.md:92-95`), so same warning | Unverified |
| Codex | `AGENTS.md`. Marketplace source is the repo root (`.agents/plugins/marketplace.json:9-12`) | Unknown whether the sandbox can read outside the workspace | Unverified |

Project scope is the only one that works everywhere including cloud sessions, so it is the primary tier. Each client's own user-level instruction files (for example a global `CLAUDE.md`) are what I would check first, from general knowledge that I did not verify here. I also did not verify how any client resolves the plugin root path, which matters for finding built-in styles.

## Validation and safety

### What can be checked mechanically

| Check | Feasible | Notes |
|---|---|---|
| Contrast, both themes | Yes, for hex, `light-dark()`, srgb `color-mix()` and `var()` | See the prototype below. Modern color syntax (`oklch()`, relative colors) would need a real color engine, so restrict the syntax |
| `light-dark()` pair completeness | Yes | `check-floreo.sh:219-233` checks only `--cab`, `--cw-bg`, `--cg-bg` today |
| No external URLs or fonts | Yes | Today's check covers `<link>`, `<script src>`, `@import`, `<img>` but not `url()` in CSS |
| Size budget | Yes | Budgets are keyed to hard-coded document types (`check-floreo.sh:66`) |
| Print block present | Yes, static | Not checked today |
| Reduced motion | Partly | Any `animation` or `@keyframes` needs a guard. Selector-specific guards, like `docs/baseline/bauhaus-legacy.html:28-34`, are hard to prove statically |
| Required meta contracts | Yes | Exists, add `floreo:style` |
| Shadows, gradients, side stripes | Heuristic | Warn only (taste, see the question above) |
| Layout against Reading Interface, reflow, text spacing | No | Needs a browser. Playwright is in the repo for README images (`scripts/readme-images.mjs`), so possible later, but heavy |

### Prototype evidence

I wrote an 80-line stdlib Python checker in the scratchpad and ran it on copies. It parsed the default tokens in `SKILL.md` and `swiss-baseline.html` and found 0 failures on both. With a yellow accent (`#fbbf24`) it flagged 6 failures, including `--cat` at 3.27:1 on the page, and white-on-accent at 1.60:1. It also flagged `#1d4ed8` at 2.61:1 as a fill on the dark page, even though `SKILL.md:1031-1040` lists it as a "Deep" shade. For `#3b82f6` it found no failure, while `SKILL.md:1029` says light shades fail. I did not chase that gap, so a production checker needs cross-checking against an independent tool.

Two consequences. First, a style cannot be validated alone: the accent is chosen per document type or by brand color at render time, so the contrast check has to run again with the resolved accent, or the style has to declare `accent-policy`. Second, the existing validator cannot do this. `docs/baseline/adr-baseline.html` passes `check-floreo.sh` while its footer text (`--cq:#a8a29e` on `#fafaf9`, lines 9 and 23) is 2.41:1 in light mode and 3.65:1 in dark, both under the 4.5:1 minimum.

### Is a validator feasible in this repo's tooling

Yes. Bash, perl and python3 are already assumed (`check-floreo.sh`, `build-directory.sh`), so no new dependency. Gaps: ShellCheck runs on `scripts/*.sh` only (`checks.yml:52`), so a Python file needs its own lint, and the repo has no test harness, so the validator needs good and bad fixture styles plus a CI step. The validator ships only in the repo, not the directory copy, so it works from a clone like `check-floreo.sh` does.

### Trust boundary

Shipped content is reviewed and scanned: SkillSpector walks `skills/*/` only (`scripts/scan-skills.sh:41`). User styles live outside the repo and are never scanned. Failure paths:

- Prose injection. The agent reads the whole style file, so a description or comment can carry instructions. Control: the loader reads only the allowlisted frontmatter keys and the fenced CSS and ignores everything else, and the validator rejects unknown keys.
- Breakout. The agent inlines CSS into `<style>`, so a style containing `</style><script>` becomes script in every document. Control: reject `<` and `</style` in style content, CSS only, no HTML or JS.
- Beacons. `url(https://...)` or `@import` in CSS phones home when a reader opens the document, which breaks the self-containment promise (`DESIGN.md:217`, `README.md:294`). Control: ban `url()` except `data:` of limited size.
- Size bombs. Large `data:` URIs. Control: a cap on style bytes, counted against the document budget.
- Cloned repos. A cloned repository can carry `.floreo/styles/x.md`, the same class of risk as a repo's `AGENTS.md`. Control: apply a style only when the user names it or an instruction file sets `floreo:style`, and tell the user which file and hash was used.
- SkillSpector. Loader prose that tells the agent to read user files may trip rules about untrusted content. I could not run the pinned scanner (v2.13.9) here, so this is unverified. Run it on the Step 0 prose before merging. Every `SKILL.md` edit also invalidates the two fingerprints that bind to whole-file text (`.skillspector-baseline.yaml:12-16`), as the history shows (`00dcf1a`, `10cc4db`).

## Maintenance and compatibility

- Contract version. `floreo-contract: N` in the style names the token set, token roles and class names it targets. Minor releases may add tokens only when the base default is derived from existing tokens (so a styled document still looks coherent). Renames and removals bump the contract and keep an alias for one minor.
- Duplication already drifts. The five doc-type baselines still use pre-`light-dark()` tokens (`docs/baseline/adr-baseline.html:9,12`), and `check-floreo.sh` fails two of eight baselines today (both Bauhaus files: 3 and 7 errors). A style format adds one more consumer of the token list unless built-ins are the single source.
- Tokenizing the base CSS changes its hash. `migrate-floreo.sh refresh-css` compares hashes (`scripts/migrate-floreo.sh:182-205`), so every existing document would be reported "would patch". This is a minor-release cost, planned for in Step 1.
- Rendered documents are frozen HTML, so a style change never breaks them. They do need provenance: `floreo:style` plus a `STYLE:` line in the embedded Content Plan makes a re-render reproducible.
- Context cost. `SKILL.md` is 111,116 bytes, roughly 28k tokens at 4 bytes per token (my estimate, not measured). A 25-line loader adds about 2%. A token-only style adds 2 to 6 KB per render. A whole-template style adds 40 to 50 KB, ten times more. Keep authoring guidance out of the main skill, in `resources/` or a separate skill.
- Maintainability. A style loader touches the render pipeline (`:2106-2115`), the Phase 2 prompt (`:2084`), Phase 3 (`:149-162`), the checklist (`:2198-2222`), budgets and the frontmatter map in Option B (six sections), but only two in Option A and Step 0.

## Blast radius map

L is low, M medium, H high. A dash means untouched. "A" includes Step 0.

| Item | A | B | C | Why |
|---|---|---|---|---|
| `skills/floreo/SKILL.md` (2,286 lines) | M | H | L | Single source of base CSS, prompt and pipeline. Any edit forces a SkillSpector re-baseline |
| Base CSS tokenization | - | H | - | Changes every generated document and every `refresh-css` hash |
| `skills/draft/SKILL.md` | L | M | L | `style:` frontmatter key. Existing enum is already bypassed by `accent: swiss` |
| `QUICK_REFERENCE.md` | L | M | L | Token list and a loader note |
| `scripts/migrate-floreo.sh` `refresh-css` | H | H | - | Verified clobber, see below. Needs a guard now |
| `scripts/check-floreo.sh` | M | M | L | Add print, reduced motion, `url()`. Budget `case` is hard-coded |
| New validator script | - | H | L | New code with no test harness in the repo |
| 4 plugin manifests | - | L | L | Skills auto-discovered. Only the version moves, and CI forces them equal |
| `commands/floreo/*.toml`, `gemini-extension.json` | - | - | L | Option C adds one command file, CI already parses them |
| `.codex-plugin`, `.agents/plugins` | - | - | L | `skills` points at `./skills/`, no edit |
| `scripts/build-directory.sh` | - | M | L | Built-ins must be `.md`, `.json` or `.yaml` under `skills/`, within the 500 KiB cap (`:18`) |
| CI: SkillSpector | M | M | M | New loader prose and any new skill are scanned. Outcome unverified |
| `.skillspector-baseline.yaml` | M | M | M | Fingerprints regenerate on each `SKILL.md` edit. Pinned to v2.13.9 |
| CI: checks workflow | - | M | L | Built-in style validation job, a lint for Python |
| `README.md` | L | M | M | Template table, "four skills" copy, the "runs, writes, sends" section (`:288-296`) |
| `DESIGN.md`, `PRODUCT.md` | L | M | L | Must state which rules are hard and which are taste |
| Phase 3 impeccable | M | M | M | May "polish" a styled document back to the default language. Untested |
| Reading Interface and theme toggle JS | M | M | L | Assume the default `.pg` and `.ri-*` structure |
| `docs/baseline/*`, `docs/*-reference.md` | L | M | L | Stale examples. B and D Step 1 should port or retire them |
| Existing generated documents | L | M | L | Safe if provenance meta exists. Otherwise `refresh-css` may restyle them |
| Cross-client behavior | M | M | M | User-level discovery and sandbox reads are unverified in all three clients |

### Verified: `refresh-css` clobbers styled documents

I copied `swiss-baseline.html`, `bauhaus-baseline.html` and `adr-baseline.html` to the scratchpad and ran `scripts/migrate-floreo.sh refresh-css <dir> --dry-run`. It reported `would patch: swiss-baseline.html (11053B → 4634B base CSS)`, and flagged Bauhaus for manual review. The script matches from the universal reset to the last `transition:none!important}}` and replaces everything between with the default base block (`scripts/migrate-floreo.sh:109`, `:214-215`). Swiss shares both markers, so a real run would silently replace its whole design with the default one. Any styled document that follows the base conventions is at risk, so this needs a `floreo:style` guard before styles exist.

### Hard to reverse versus cheap to change

Hard to reverse:
- The style file format and its frontmatter keys, once users commit files to their repos. The `floreo-contract` field limits the damage.
- The folder name `.floreo/styles/` and the words "style" and "template".
- The `floreo:style` meta in generated documents. It is additive but cannot be recalled.
- Token names as a public contract. They are documented today but never promised.
- The accent precedence rule, because it changes output for existing brand-color projects.
- Validator error versus warning tiers, if user CI starts to depend on them.
- Shipping and recommending a script, given the current no-code-run posture.

Cheap to change:
- Loader wording, validator thresholds and the checked pair list.
- Which built-in styles ship.
- The authoring skill's interview.
- Adding a user-level folder later is additive. Removing one is not.

## Level of effort

| Option | Build | Validation tooling | Docs | Cross-client testing | Total | Size |
|---|---|---|---|---|---|---|
| A. Convention only | 1 to 1.5 | 0.5 to 1 | 0.5 to 1 | 1 to 1.5 | 3 to 5 | S |
| B. Manifest style pack | 5 to 8 | 4 to 6 | 2 to 3 | 3 to 4 | 14 to 21 | L |
| C. Authoring skill (needs a validated format) | 3 to 5 | 1 to 2 | 1 | 1 to 2 | 6 to 10 | M |
| D, Step 0 | 1 to 1.5 | 1.5 to 2 | 0.5 to 1 | 1 | 4 to 5.5 | S |
| D, Step 1 | 4 to 6 | 2 to 3 | 1 | 2 | 9 to 12 | M |
| D, Step 2 | same as C | | | | 6 to 10 | M |

Numbers are focused days for one engineer who knows the repo, and include the SkillSpector re-baseline inside build time.

Assumptions:
- Manual testing in the three clients, with accounts available.
- No browser-based automated tests.
- No review wait time.
- The checker prototype is a head start, not a finished validator.
- B includes the base-CSS tokenization pass (2 to 3 days of its build).

Unknowns:
- How Antigravity, Gemini CLI and Codex discover and read user-level files, and whether they allow reads outside the workspace.
- How plugin updates treat extra files in the plugin folder.
- Whether SkillSpector flags the loader prose.
- How reliably a lightweight subagent follows merged CSS (the orchestrator pre-merge in Step 0 avoids this).
- Whether anyone wants to author styles, which only Step 0 can tell you.

## How I worked

- Read the files named in the brief and compared claims against them. The code-review-graph tools were not available, so I used Grep, Glob and Read.
- Ran two experiments on scratchpad copies only: the `refresh-css` dry run and the contrast prototype. Neither changed a repo file.
- Ran `scripts/check-floreo.sh docs/baseline` read-only.
- Did not run Claude Code, Antigravity, Gemini CLI or Codex, did not run SkillSpector, and did not verify any client's user-level discovery.
- `bd` is not installed in this environment, so I tracked nothing there. The brief limits the commit to this one file, so I wrote no session-close HTML.
