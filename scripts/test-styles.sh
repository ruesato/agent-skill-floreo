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
# Contract 1 is frozen: every token and class name listed in the fixture must
# still exist in the Base CSS Block. Additions are fine, removals are not.
expect pass "contract 1 names are all still in the base block" python3 -I - <<'PY'
import importlib.util, re, sys
spec = importlib.util.spec_from_file_location("c", "scripts/check-floreo-style.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
css = m.strip_comments(m.base_css())
sel = re.sub(r"\{[^{}]*\}", "{}", re.sub(r"\{[^{}]*\}", "{}", css))
missing = []
for line in open("scripts/fixtures/contract-1.txt"):
    if line.startswith("#") or not line.strip():
        continue
    kind, name = line.split()
    if kind == "token" and not re.search(re.escape(name) + r"\s*:", css):
        missing.append(name)
    if kind == "class" and not re.search(re.escape(name) + r"(?![\w-])", sel):
        missing.append(name)
print("missing:", missing)
sys.exit(1 if missing else 0)
PY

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
  if grep -q '^accent-policy: fixed' "$f"; then
    fixed_ca=$(sed -n 's/^  --ca:\(#[0-9a-fA-F]*\);.*/\1/p' "$f" | head -1)
    expect pass "fixed style keeps its own accent under a brand colour: $n" bash -c "python3 -I scripts/render-style-sample.py $f $tmp/$n-fixed.html --accent '#0f766e' >/dev/null && grep -q ':root{--ca:$fixed_ca}' $tmp/$n-fixed.html && ! grep -q ':root{--ca:#0f766e}' $tmp/$n-fixed.html"
  else
    expect pass "failing brand accent falls back to the style's accent: $n" bash -c "python3 -I scripts/render-style-sample.py $f $tmp/$n-fallback.html --accent '#7c2d12' | grep -q 'using the style' && bash scripts/check-floreo.sh $tmp/$n-fallback.html"
  fi
  last="$n"
done
# Type fences: render each document type a style has a fence for (and one it
# has none for, to hit the default), check the result, and check that only the
# matching fence made it into the document.
for f in .floreo/styles/*.md; do
  [ -f "$f" ] || continue
  n=$(basename "$f" .md)
  types=$(sed -n 's/^```css type=\([a-z-]*\)$/\1/p' "$f")
  for t in $types; do
    render "$f" "$tmp/$n-$t.html" --type "$t"
    expect pass "typed sample passes: $n / $t" bash scripts/check-floreo.sh "$tmp/$n-$t.html"
    expect pass "only the $t fence is in the document: $n" python3 -I - "$tmp/$n-$t.html" "$f" "$t" <<'PY'
import re, sys
doc, style, typ = sys.argv[1:4]
html = open(doc).read()
region = html[html.index("/* floreo:style */"):html.index("/* /floreo:style */")]
fences = dict(re.findall(r"```css type=([a-z-]+)\n(.*?)\n```", open(style).read(), re.S))
want = fences[typ]
others = [t for t, c in fences.items() if t != typ and c not in want and c in region]
sys.exit(0 if want in region and not others else 1)
PY
  done
  if [ -n "$types" ]; then
    render "$f" "$tmp/$n-unlisted.html" --type nosuchtype
    expect pass "unlisted type uses the default fence: $n" bash scripts/check-floreo.sh "$tmp/$n-unlisted.html"
  fi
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
# The brief example in skills/style/SKILL.md must stay valid.
python3 -I - "$tmp" <<'PYEOF' || fail=1
import re, sys
s = open("skills/style/SKILL.md").read()
brief = re.search(r"```yaml\n(.*?)```", s, re.S).group(1)
doc = ("---\nname: probe\ndescription: probe\nfloreo-contract: 1\naccent-policy: brand\n---\n\n"
       "```css\n:root{--ca:#b84a22;--sketch:none}\n```\n\n"
       "```css extra\n.x{mask:var(--sketch);-webkit-mask:var(--sketch);print-color-adjust:exact}\n```\n\n"
       "```yaml floreo-art\n" + brief + "```\n")
open(sys.argv[1] + "/probe.md", "w").write(doc)
PYEOF
expect pass "style skill example brief passes the checker" python3 scripts/check-floreo-style.py "$tmp/probe.md"
# Layout pages with their own tokens pass the document checker.
for f in docs/baseline/bauhaus-baseline.html docs/baseline/bauhaus-legacy.html docs/baseline/swiss-baseline.html; do
  expect pass "layout page passes the document checker: $(basename "$f")" bash scripts/check-floreo.sh "$f"
done
python3 -I scripts/test-art.py || fail=1
exit $fail
