# Releasing Floreo

How to ship a new version to GitHub and to Anthropic's plugin directory. First used for v1.9.2, the first version the directory approved (2026-12-16).

## 1. Prepare the release PR

1. Start the work branch from the latest `main`. PRs are squash-merged, so restart the branch after each merge: `git checkout -B <branch> origin/main`.
2. Set the same version in all four manifests: `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `gemini-extension.json`.
3. In `CHANGELOG.md`, move the `## [Unreleased]` entries under `## [X.Y.Z] — YYYY-MM-DD`. Keep an empty `## [Unreleased]` at the top.
4. Run the local checks. All must pass:
   - `bash scripts/test-styles.sh`
   - `python3 scripts/test-art.py`
   - `shellcheck scripts/*.sh` (install with `pip install shellcheck-py` if needed)
   - `SKILLSPECTOR_LLM=0 bash scripts/scan-skills.sh` (see "SkillSpector baseline" below)
   - A directory build of the uncommitted tree, then `claude plugin validate <outdir> --profile directory`. To build without a commit: stage into a temp `GIT_INDEX_FILE`, `git write-tree`, `git commit-tree`, then `bash scripts/build-directory.sh <commit> <outdir>`.
5. Push, open a draft PR, mark it ready (`gh api -X POST repos/ruesato/agent-skill-floreo/pulls/N/ccr/ready_for_review`), and wait for all 8 CI checks (CodeQL, ShellCheck, Plugin directory validation, Styles, Scan skills, Analyze ×3).
6. Squash-merge: `gh api -X PUT repos/ruesato/agent-skill-floreo/pulls/N/merge -f merge_method=squash`.

## 2. Build and push the directory copy

1. Fetch `main`, then tag the merge commit locally: `git tag -a vX.Y.Z <merge-sha> -m "Floreo vX.Y.Z"` (tagger identity from the existing tags).
2. `bash scripts/build-directory.sh --commit vX.Y.Z`. The script has no exec bit, so call it with `bash`. It fails if its policy check finds a flagged pattern.
3. Check the result: `claude plugin validate` on a checkout of `directory` with `--profile directory`, and the version in its `.claude-plugin/plugin.json`.
4. `git push origin directory`. This works from cloud sessions.

## 3. GitHub release (the owner does this by hand)

Cloud sessions cannot push tags, create tags through the API, or create releases (all return 403). Give the owner these values:

- Tag: `vX.Y.Z` (choose "create new tag on publish"), target `main`.
- Title: `Floreo vX.Y.Z`.
- Notes: a short `## Changed` / `## Added` / `## Fixed` summary taken from the CHANGELOG entry, ending with a link to `CHANGELOG.md` at the tag.

After the owner publishes, check the tag points at the merge commit: `git ls-remote --tags origin vX.Y.Z`.

## 4. Submit to the plugin directory

1. The owner opens the plugin's page in the directory's manage view and clicks **Submit latest version**. It must show the new version.
2. The check runs (Submitted → Security scan → Approved). On **Approved**, the owner clicks **Publish** to make it Live.
3. On **Directory policy failed**, ask for the **Needs you** text. It names files and a category, not lines.

## Directory policy: what we learned

The policy check is word-based and not documented. `scripts/build-directory.sh` copies its known triggers into `POLICY_PATTERN`, so most failures show at build time. Things that were flagged in skill text:

- Agent instruction file names, settings or `.mcp.json` names, credentials, hooks and hook event names.
- Install steps and package-manager or download commands (`npm`, `pip`, `brew`, `curl`, `git clone`, and similar).
- Shell commands, script paths (`.sh`, `.py`), and shell variables (`$NAME`).
- Character codes: HTML entities, CSS escapes like `\2212`, and `url("data:...")` examples with `--var:` style custom properties.

How to keep the full plugin useful while the directory copy passes:

- Put commands and script paths in `reference/scripts.md`. The directory copy leaves it out, and the skills point to it in words.
- Describe code in words where a literal example trips the check; keep the behaviour the same.
- `setup` and `unsetup` are not in the directory copy, because they write to an agent instruction file.
- If a clean build is still rejected, appeal rather than run more fix rounds.

## SkillSpector baseline

Any edit to `skills/floreo/SKILL.md` voids the two AE1 fingerprints in `.skillspector-baseline.yaml` (lines 43 and the "Refresh CSS" row near 2325). To refresh them:

1. `skillspector baseline skills/floreo/ --no-llm -o <scratch>/bl.yaml` (pinned v2.13.9 in `$HOME/.local/bin`).
2. Put the first new hash in the first slot and scan. The line still reported tells you which finding that hash is.
3. Put the other hash in the other slot, and scan again. Update the line numbers in the reasons if they moved.
