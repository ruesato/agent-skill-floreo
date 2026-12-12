#!/usr/bin/env bash
# Regression checks for the style tooling. Run from a clone: scripts/test-styles.sh
# Expects good fixtures to pass and bad fixtures to fail, so a checker that
# silently stops catching things shows up here.
set -u
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 1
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
# Render the kitchen-sink sample in every real style and in the plain default,
# then break copies of one styled document in known ways.
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
render() { python3 -I scripts/render-style-sample.py "$@" >/dev/null; }
render --plain "$tmp/plain.html"
expect pass "plain sample passes" bash scripts/check-floreo.sh "$tmp/plain.html"
for f in .floreo/styles/*.md; do
  [ -f "$f" ] || continue
  n=$(basename "$f" .md)
  render "$f" "$tmp/$n.html"
  expect pass "styled sample passes: $n" bash scripts/check-floreo.sh "$tmp/$n.html"
  expect pass "styled sample passes with a brand accent: $n" bash -c "python3 -I scripts/render-style-sample.py $f $tmp/$n-brand.html --accent '#0f766e' >/dev/null && bash scripts/check-floreo.sh $tmp/$n-brand.html"
  expect pass "failing brand accent falls back to the style's accent: $n" bash -c "python3 -I scripts/render-style-sample.py $f $tmp/$n-fallback.html --accent '#7c2d12' | grep -q 'using the style' && bash scripts/check-floreo.sh $tmp/$n-fallback.html"
  last="$n"
done
if [ -n "${last:-}" ]; then
  src="$tmp/$last.html"
  sed 's#/\* floreo:style \*/##' "$src" >"$tmp/bad-no-open-marker.html"
  sed 's#/\* floreo:style \*/#/* floreo:style */@import url(https://example.com/x.css);#' "$src" >"$tmp/bad-import.html"
  sed 's#--ct:light-dark([^)]*)#--ct:light-dark(\#bbbbbb,\#555555)#' "$src" >"$tmp/bad-contrast.html"
  sed 's#<meta name="floreo:style"[^>]*>##' "$src" >"$tmp/bad-no-meta-still-marked.html"
  for b in no-open-marker import contrast; do
    expect fail "styled document fails: $b" bash scripts/check-floreo.sh "$tmp/bad-$b.html"
  done
fi
exit $fail
