---
name: unsetup
description: >
  Remove the Floreo auto-invoke rule from the current project's agent
  instructions file (CLAUDE.md, AGENTS.md, or GEMINI.md). Reverses setup. Use
  when the user says "remove Floreo", "undo Floreo setup", "disable Floreo
  auto-invoke", "unsetup Floreo", or "remove Floreo from CLAUDE.md / AGENTS.md".
---

# floreo:unsetup

Remove the Floreo auto-invoke rule that `setup` embedded in the current
project's instructions file (`AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`). After
unsetup, agents in this project will no longer use Floreo automatically —
explicit invocation is required to produce Floreo documents.

This is the inverse of `setup`. It targets only the `## floreo` section that
setup adds; any other Floreo references in the file (in a beads integration
block, a `floreo:brand-color` line, project notes, etc.) are left untouched.

## Steps

1. Check whether `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` exist in the project
   root (or use the specific file the user named). If none exist, tell the user
   there is nothing to remove and stop.

2. Read each existing file and locate any `## floreo` section — the heading line
   `## floreo` plus every line after it up to (but not including) the next
   `## ` heading, or to the end of the file if it is the last section.

   If no `## floreo` heading is present in any checked file, tell the user there
   is no Floreo auto-invoke rule to remove and stop.

3. Remove that section from each matching file using your file-edit tool
   (replacing the `## floreo` heading line and all following lines through the
   end of the section, including any trailing blank lines that belong to it,
   with an empty string).

   Clean up spacing after removal:
   - If the section was the last content in the file, remove any trailing
     blank lines so the file ends with a single newline.
   - If removing the section leaves two or more consecutive blank lines
     where it used to sit, collapse them to one.
   - Preserve one blank line between the preceding and following sections
     if both exist.

4. Tell the user what was removed and from which file(s). The change takes
   effect immediately or on the next session, depending on the client.

## Notes

- **Scope**: only the `## floreo` section added by `/floreo:setup` is
  removed. If the heading was renamed or the rule was merged into another
  section, unsetup will not find it — restore the `## floreo` heading first,
  or remove the rule manually.
- **Other Floreo mentions**: a `floreo:brand-color` line, a reference inside
  a beads integration block, or any Floreo mention outside the `## floreo`
  section is preserved. Unsetup targets the auto-invoke rule, not Floreo
  itself.
- **Re-run setup any time**: `/floreo:setup` can be invoked again to
  re-add the auto-invoke rule. Setup and unsetup are idempotent inverses.
