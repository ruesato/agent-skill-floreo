#!/usr/bin/env bash
# Build the copy of Floreo that Anthropic's plugin directory accepts from an
# organization that isn't Verified: Markdown, JSON, YAML, plain text and
# images, no file starting with #!, no agent instruction files, and at most
# 500 KiB of files other than images.
#
# The directory's policy check also refuses text that names install steps,
# shell or package manager commands, variables, settings or credentials files,
# hooks, or agent instruction files. So the copy leaves out the setup and
# unsetup skills, whose job is editing those files, and ships
# scripts/directory/README.md in place of the repository README.
#
# Usage:
#   scripts/build-directory.sh <ref> <out-dir>   # build from <ref> and check it
#   scripts/build-directory.sh --commit <tag>    # build, check, and commit to the
#                                                # local `directory` branch
#
# The directory tracks the `directory` branch. Push it after a release with
# `git push origin directory`.

set -euo pipefail

INCLUDE=(.claude-plugin/plugin.json .claude-plugin/icon.png skills/draft skills/floreo skills/style LICENSE)
DIRECTORY_README=scripts/directory/README.md
MAX_TEXT_BYTES=$((500 * 1024))
BRANCH=directory

usage() {
  sed -n '2,13p' "$0" >&2
  exit 2
}

build() {
  local ref="$1" out="$2"
  git rev-parse -q --verify "$ref^{commit}" >/dev/null || { echo "Unknown ref: $ref" >&2; exit 2; }
  if [ -e "$out" ] && [ -n "$(ls -A "$out")" ]; then
    echo "$out is not empty" >&2
    exit 2
  fi
  mkdir -p "$out"
  git archive --format=tar "$ref" -- "${INCLUDE[@]}" | tar -x -C "$out"
  git show "$ref:$DIRECTORY_README" >"$out/README.md"
}

# Words the directory's policy check flags in any file, the README and
# plugin.json included. Matching is by word, like the directory's own check,
# so it can flag harmless text: reword it rather than widen this list.
POLICY_PATTERN='claude(\.local)?\.md|agents\.md|gemini\.md|settings(\.local)?\.json|\.mcp\.json|\.env\b|\bcredentials?\b|\bhooks?\b|SessionStart|UserPromptSubmit|PreToolUse|PostToolUse|SubagentStop|\binstall(s|ed|ing|ation)?\b|\b(npm|npx|pnpm|yarn|pip|pipx|uv|brew|apt-get|curl|wget)\b|git clone|python3? [a-z]|\bbash [a-z]|\.sh\b|\$[A-Za-z_{]|--allowedTools|--plugin-dir|--scope|--dangerously|user_config|&#?[A-Za-z0-9]+;|window\.(top|parent|location|open)|\]\([^)]* [^)]*\)|\\[0-9A-Fa-f]{4,6}|\.(py|mjs|rb|pl)\b|--var:|url\("data:|^[[:space:]]*/[a-z]+(:[a-z]+)? [a-z[<]'

policy_check() {
  local out="$1" hits
  hits=$(grep -rnoiE --include='*.md' --include='*.json' --include='*.yaml' --include='*.yml' --include='*.txt' \
    "$POLICY_PATTERN" "$out" | sed "s|^$out/||" || true)
  if [ -n "$hits" ]; then
    echo "text the directory's policy check flags:" >&2
    echo "$hits" >&2
    return 1
  fi
}

check() {
  local out="$1" problems=0 text_bytes=0 rel size lower
  while IFS= read -r -d '' file; do
    rel="${file#"$out"/}"
    size=$(wc -c <"$file" | tr -d ' ')
    lower=$(basename "$rel" | tr '[:upper:]' '[:lower:]')

    case "$lower" in
      claude.md | claude.local.md | agents.md)
        echo "refused name: $rel" >&2; problems=$((problems + 1)); continue ;;
    esac

    case "$lower" in
      *.png | *.jpg | *.jpeg | *.gif | *.webp) continue ;;
      *.md | *.json | *.yaml | *.yml | *.txt | license) ;;
      *) echo "refused type: $rel" >&2; problems=$((problems + 1)); continue ;;
    esac

    text_bytes=$((text_bytes + size))
    if [ "$(head -c 2 "$file")" = "#!" ]; then
      echo "starts with #!: $rel" >&2; problems=$((problems + 1))
    fi
    if ! python3 -c 'import sys; b = open(sys.argv[1], "rb").read(); b.decode("utf-8"); sys.exit(b"\0" in b)' "$file" 2>/dev/null; then
      echo "not UTF-8, or holds a NUL byte: $rel" >&2; problems=$((problems + 1))
    fi
  done < <(find "$out" -type f -print0)

  if ! policy_check "$out"; then problems=$((problems + 1)); fi

  echo "files other than images: $((text_bytes / 1024)) KiB of $((MAX_TEXT_BYTES / 1024)) KiB"
  if [ "$text_bytes" -gt "$MAX_TEXT_BYTES" ]; then
    echo "over the 500 KiB limit for files other than images" >&2; problems=$((problems + 1))
  fi
  if [ "$problems" -gt 0 ]; then
    echo "$problems problem(s) the directory would refuse" >&2
    exit 1
  fi
}

commit_branch() {
  local tag="$1" git_dir tree parent commit
  BUILD_DIR=$(mktemp -d)
  BUILD_INDEX=$(mktemp)
  trap 'rm -rf "$BUILD_DIR" "$BUILD_INDEX"' EXIT
  rm -f "$BUILD_INDEX"

  build "$tag" "$BUILD_DIR"
  check "$BUILD_DIR"

  git_dir=$(git rev-parse --absolute-git-dir)
  GIT_INDEX_FILE="$BUILD_INDEX" git --git-dir="$git_dir" --work-tree="$BUILD_DIR" -C "$BUILD_DIR" add -A -f .
  tree=$(GIT_INDEX_FILE="$BUILD_INDEX" git --git-dir="$git_dir" write-tree)
  parent=$(git rev-parse -q --verify "refs/heads/$BRANCH" || true)

  if [ -n "$parent" ] && [ "$(git rev-parse "$parent^{tree}")" = "$tree" ]; then
    echo "$BRANCH already matches $tag"
    return
  fi

  commit=$(git commit-tree "$tree" ${parent:+-p "$parent"} \
    -m "Floreo $tag for Anthropic's plugin directory" \
    -m "Built from $tag ($(git rev-parse --short "$tag^{commit}")) by scripts/build-directory.sh.")
  git update-ref "refs/heads/$BRANCH" "$commit" ${parent:+"$parent"}
  echo "$BRANCH is now $(git rev-parse --short "$commit"). Push it with: git push origin $BRANCH"
}

case "${1:-}" in
  --commit)
    [ $# -eq 2 ] || usage
    commit_branch "$2"
    ;;
  "" | -h | --help) usage ;;
  *)
    [ $# -eq 2 ] || usage
    build "$1" "$2"
    check "$2"
    ;;
esac
