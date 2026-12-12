#!/usr/bin/env bash
# Regression checks for the style tooling. Run from a clone: scripts/test-styles.sh
# Expects good fixtures to pass and bad fixtures to fail, so a checker that
# silently stops catching things shows up here.
set -u
cd "$(dirname "${BASH_SOURCE[0]}")/.."
fail=0
expect() { # expect <pass|fail> <description> <command...>
  local want="$1" desc="$2"; shift 2
  "$@" >/dev/null 2>&1; local rc=$?
  if { [ "$want" = pass ] && [ $rc -eq 0 ]; } || { [ "$want" = fail ] && [ $rc -ne 0 ]; }; then
    echo "ok    $desc"
  else
    echo "FAIL  $desc (exit $rc, wanted $want)"; fail=1
  fi
}
for f in scripts/fixtures/styles/good*.md .floreo/styles/*.md; do
  [ -f "$f" ] && expect pass "style passes: $f" python3 -I scripts/check-floreo-style.py "$f"
done
for f in scripts/fixtures/styles/bad*.md; do
  [ -f "$f" ] && expect fail "style fails: $f" python3 -I scripts/check-floreo-style.py "$f"
done
for f in scripts/fixtures/docs/good*.html; do
  [ -f "$f" ] && expect pass "document passes: $f" bash scripts/check-floreo.sh "$f"
done
for f in scripts/fixtures/docs/bad*.html; do
  [ -f "$f" ] && expect fail "document fails: $f" bash scripts/check-floreo.sh "$f"
done
exit $fail
