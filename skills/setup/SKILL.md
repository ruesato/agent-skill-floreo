---
name: setup
description: >
  Add a Floreo auto-invoke rule to the current project's agent instructions file
  (CLAUDE.md, AGENTS.md, or GEMINI.md) so Floreo runs automatically without
  explicit invocation. Use when the user says "set up Floreo", "make Floreo
  automatic", "add Floreo to my project", or "I want Floreo to run without me
  asking".
---

# floreo:setup

Embed a Floreo auto-invoke rule in the current project's agent instructions file (`AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`). After setup, agents in this project will use Floreo automatically for any human-readable output — no explicit invocation needed.

## Steps

1. Pick the target instructions file in the project root:
   - If the user named a specific file, use it.
   - Otherwise, check which of `AGENTS.md`, `CLAUDE.md`, and `GEMINI.md` exist in the project root.
     - If one exists, target it.
     - If multiple exist (e.g. both `AGENTS.md` and `CLAUDE.md`), target the file(s) used by the active client — or update `AGENTS.md` and `CLAUDE.md` if neither imports the other.
     - If none exist, create `CLAUDE.md` in Claude Code or `AGENTS.md` in Antigravity/Codex (note that you'll create it).

2. Search the target file for any existing Floreo rule (grep for `floreo`). If one is already present, show it to the user and stop — no duplicate needed.

3. Append the following block to the target file (add a blank line before it if the file doesn't end with one):

```
## floreo

Use the Floreo skill whenever writing: a report, summary, analysis, research
brief, plan, proposal, retrospective, incident report, session-close summary,
or agent brief (when the receiver is human). Floreo turns these into polished
.html reading artifacts — do not write them as Markdown instead.

**Do NOT use Floreo for**: any .md file the project or a tool expects
(README.md, CLAUDE.md, AGENTS.md, ONBOARDING.md, ADRs saved as Markdown,
etc.), skill or command definition files (SKILL.md, files in skills/ or
commands/), steering and config files for agents or tools, or content a
downstream agent or tool will parse as plain text.

Invoke the Floreo skill before writing the final output file. The Floreo skill
file contains the full design system, component library, and Content Plan
templates.
```

4. Tell the user what you added and where. No further action needed — the
   rule takes effect in the next session (or immediately, if the client
   re-reads project instruction files each turn).
