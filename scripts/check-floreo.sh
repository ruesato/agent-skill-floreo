#!/usr/bin/env bash
# check-floreo.sh — validate a generated Floreo .html against the Quality Checklist.
#
# Usage:
#   scripts/check-floreo.sh <file.html>            # check one file
#   scripts/check-floreo.sh docs/                  # check every .html in a dir (recursive)
#   scripts/check-floreo.sh --strict docs/         # treat warnings as failures too
#
# Exit codes:
#   0 — all checks passed (warnings allowed unless --strict)
#   1 — one or more ERROR-level checks failed
#   2 — usage error / no Floreo files found
#
# Advisory checks (WARN, never ERROR): lead paragraphs that do not open with a
# capitalized word, two-column <table>s (stack them as a .kv list), tables of
# more than 8 rows with no <svg> overview figure in the same section, skipped
# heading levels, text under 11px (SVG and CSS), justified text, heavy em-dash
# use and buzzwords, and contrast in unstyled documents.
#
# CI integration: gate on exit 0.
#   run: scripts/check-floreo.sh docs/ && echo "Floreo docs OK"
set -u

STRICT=0
TARGETS=()

for arg in "$@"; do
  case "$arg" in
    --strict) STRICT=1 ;;
    -h|--help)
      sed -n '2,17p' "$0"
      exit 0
      ;;
    *) TARGETS+=("$arg") ;;
  esac
done

if [ ${#TARGETS[@]} -eq 0 ]; then
  echo "usage: $0 [--strict] <file.html|dir>" >&2
  exit 2
fi

# Collect .html files (recursive for dirs, single for files).
FILES=()
for t in "${TARGETS[@]}"; do
  if [ -d "$t" ]; then
    while IFS= read -r -d '' f; do FILES+=("$f"); done < <(find "$t" -type f -name '*.html' -print0)
  elif [ -f "$t" ]; then
    FILES+=("$t")
  else
    echo "skip: $t (not found)" >&2
  fi
done

if [ ${#FILES[@]} -eq 0 ]; then
  echo "no .html files found" >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# count_matches PATTERN STRING — number of regex matches, 0 if none.
# No pipefail so `grep | wc` returns wc's status (0) even when grep finds nothing.
count_matches() { grep -oE "$1" <<<"$2" 2>/dev/null | wc -l | tr -d ' '; }

# first_match PATTERN STRING — first capture of content="...", or empty.
first_match() { grep -oE "$1" <<<"$2" 2>/dev/null | sed -E 's/.*content="([^"]*)".*/\1/' | head -n1; }

# Per-template hard size limits (bytes). Sourced from the Self-containment table.
budget_for_type() {
  local t="$1"
  case "$t" in
    session-close|retro|brief) echo 30720 ;;
    incident|adr|onboarding|api-reference|api) echo 51200 ;;
    research-brief|research) echo 76800 ;;
    project-proposal|proposal|plan) echo 76800 ;;
    *) echo 102400 ;;
  esac
}

ABSOLUTE_MAX=102400

# Advisory content checks. Reads a document on stdin, prints one line per finding:
#   lead|<count>|<first offending snippet>   lead paragraph opens lowercase or with a digit
#   table2|<count>                           <table>s with exactly 2 columns
#   bigtable|<count>                         tables of >8 data rows with no <svg> in their section
# Compressed markup omits closing tags, so tags are matched by their opening form.
read -r -d '' CONTENT_CHECKS <<'PERL'
use utf8;
use open qw(:std :utf8);
local $/;
my $h = <STDIN>;
$h =~ s{<(script|style)\b.*?</\1>}{}gis;
$h =~ s{<!--.*?-->}{}gs;

my ($lead_n, $lead_first, $t2, $big) = (0, '', 0, 0);
my @chunks = split /(?=<section\b)/i, $h;
for my $i (0 .. $#chunks) {
  my $c = $chunks[$i];
  my $seen_plain = 0;
  while ($c =~ m{<p\b([^>]*)>(.*?)(?=</p>|<p[\s>]|<div\b|<ul\b|<ol\b|<table\b|<h[1-6]\b|<section\b|<figure\b|<pre\b|<dl\b|<header\b|<footer\b|</div>|</section>|\z)}gis) {
    my ($attrs, $inner) = ($1, $2);
    my ($class) = $attrs =~ /class="([^"]*)"/;
    my $check = 0;
    if (defined $class) { $check = 1 if $class =~ /\b(?:deck|sub|lead)\b/; }
    elsif ($i > 0 && !$seen_plain) { $check = 1; $seen_plain = 1; }
    next unless $check;
    (my $text = $inner) =~ s/<[^>]*>//g;
    $text =~ s/^[\s"'\x{201c}\x{2018}(\[]+//;
    next if $text eq '';
    if ($text =~ /^[a-z0-9]/) {
      $lead_n++;
      $lead_first = substr($text, 0, 32) if $lead_first eq '';
    }
  }
  my $has_svg = ($c =~ /<svg\b/i) ? 1 : 0;
  while ($c =~ m{<table\b(.*?)(?=</table>|<table\b|\z)}gis) {
    my $t = $1;
    my ($row1) = $t =~ m{<tr\b(.*?)(?=<tr\b|</tr>|\z)}is;
    if (defined $row1) {
      my $cols = () = $row1 =~ /<t[hd][\s>]/gi;
      $t2++ if $cols == 2;
    }
    my $rows = () = $t =~ /<tr[\s>]/gi;
    $big++ if $i > 0 && ($rows - 1) > 8 && !$has_svg;
  }
}
# Heading levels in document order: flag a jump of more than one level down.
my ($skip, $prev) = (0, 0);
while ($h =~ /<h([1-6])\b/gi) { my $l = $1; $skip++ if $prev && $l > $prev + 1; $prev = $l; }
# SVG text below the 11px floor (attribute or inline style).
my $tiny = 0;
while ($h =~ m{<svg\b(.*?)</svg>}gis) {
  my $svg = $1;
  while ($svg =~ /font-size(?:="|\s*:\s*)(\d+(?:\.\d+)?)(?:px)?/g) { $tiny++ if $1 < 11; }
}
# Generated-copy tells in the visible text.
(my $txt = $h) =~ s/<[^>]*>/ /g;
my $dash = () = $txt =~ /\x{2014}/g;
my $len = length($txt) || 1;
my $buzz = () = $txt =~ /\b(?:streamline[sd]?|empower(?:s|ed|ing)?|supercharge[sd]?|seamless(?:ly)?|world-class|cutting-edge|game-?changing)\b/gi;
print "lead|$lead_n|$lead_first\n" if $lead_n;
print "hskip|$skip\n" if $skip;
print "svgtiny|$tiny\n" if $tiny;
print "dash|$dash\n" if $dash >= 8 && $dash * 500 >= $len;
print "buzz|$buzz\n" if $buzz;
print "table2|$t2\n" if $t2;
print "bigtable|$big\n" if $big;
PERL
ERRORS=0
WARNINGS=0

check_file() {
  local file="$1"
  local ferr=0
  local fwarn=0
  local content
  content=$(cat "$file")

  echo "── $file"

  # --- Meta tags (ERROR if missing) ---
  local mtype mcreated mmodel mversion
  mtype=$(first_match 'name="floreo:type"[^>]*content="[^"]*"' "$content")
  mcreated=$(first_match 'name="floreo:created"[^>]*content="[^"]*"' "$content")
  mmodel=$(first_match 'name="floreo:model"[^>]*content="[^"]*"' "$content")
  mversion=$(first_match 'name="floreo:version"[^>]*content="[^"]*"' "$content")

  [ -z "$mtype" ]    && { echo "  ERROR  missing meta floreo:type";    ferr=1; }
  [ -z "$mcreated" ] && { echo "  ERROR  missing meta floreo:created"; ferr=1; }
  [ -z "$mmodel" ]   && { echo "  ERROR  missing meta floreo:model";   ferr=1; }
  [ -z "$mversion" ] && { echo "  ERROR  missing meta floreo:version"; ferr=1; }

  # --- <title> (ERROR if missing/empty) ---
  local title
  title=$(grep -oE '<title>[^<]+</title>' <<<"$content" 2>/dev/null | sed -E 's/<\/?title>//g' | head -n1)
  if [ -z "$title" ]; then
    echo "  ERROR  missing or empty <title>"; ferr=1
  elif echo "$title" | grep -qiE '^(document title|untitled|title)$'; then
    echo "  WARN   generic <title>: \"$title\""; fwarn=1
  fi

  # --- Viewport (ERROR if missing) ---
  if ! grep -qE 'name="viewport"' <<<"$content" 2>/dev/null; then
    echo "  ERROR  missing <meta name=\"viewport\">"; ferr=1
  fi

  # --- Self-containment (ERROR on any external dependency) ---
  if grep -qE '<link[^>]*rel=["'\'']stylesheet["'\'']' <<<"$content" 2>/dev/null; then
    echo "  ERROR  external stylesheet link (breaks self-containment)"; ferr=1
  fi
  if grep -qE '<script[^>]*src=["'\'']https?://' <<<"$content" 2>/dev/null; then
    echo "  ERROR  external <script src> (breaks self-containment)"; ferr=1
  fi
  if grep -qE '@import[[:space:]]+(url\()?["'\'']?https?://' <<<"$content" 2>/dev/null; then
    echo "  ERROR  remote @import (breaks self-containment)"; ferr=1
  fi
  if grep -qE '<img[^>]*src=["'\'']https?://' <<<"$content" 2>/dev/null; then
    echo "  ERROR  remote <img src> (breaks self-containment)"; ferr=1
  fi

  # --- Content Plan embedded (ERROR if missing) ---
  if ! grep -qE 'id="content-plan"[^>]*type="application/floreo"|type="application/floreo"[^>]*id="content-plan"' <<<"$content" 2>/dev/null; then
    echo "  ERROR  missing embedded Content Plan (<script type=\"application/floreo\" id=\"content-plan\">)"; ferr=1
  fi

  # --- data-floreo-id on <section> elements (ERROR if any section lacks it) ---
  local sec_total sec_with_id
  sec_total=$(count_matches '<section[[:space:]>]' "$content")
  sec_with_id=$(count_matches '<section[[:space:]][^>]*data-floreo-id=' "$content")
  if [ "$sec_total" -gt 0 ] && [ "$sec_with_id" -ne "$sec_total" ]; then
    echo "  ERROR  $((sec_total - sec_with_id))/$sec_total <section> missing data-floreo-id"; ferr=1
  fi

  # --- SVG accessibility (ERROR if any svg lacks role/title/desc/aria-labelledby) ---
  local svg_count svg_role svg_aria svg_title svg_desc
  svg_count=$(count_matches '<svg' "$content")
  if [ "$svg_count" -gt 0 ]; then
    svg_role=$(count_matches '<svg[^>]*role="img"' "$content")
    svg_aria=$(count_matches '<svg[^>]*aria-labelledby=' "$content")
    svg_title=$(count_matches '<title[^>]*id=' "$content")
    svg_desc=$(count_matches '<desc[^>]*id=' "$content")
    if [ "$svg_role" -ne "$svg_count" ]; then
      echo "  ERROR  $((svg_count - svg_role))/$svg_count <svg> missing role=\"img\""; ferr=1
    fi
    if [ "$svg_aria" -ne "$svg_count" ]; then
      echo "  ERROR  $((svg_count - svg_aria))/$svg_count <svg> missing aria-labelledby"; ferr=1
    fi
    if [ "$svg_title" -lt "$svg_count" ]; then
      echo "  ERROR  $((svg_count - svg_title))/$svg_count <svg> missing <title id>"; ferr=1
    fi
    if [ "$svg_desc" -lt "$svg_count" ]; then
      echo "  ERROR  $((svg_count - svg_desc))/$svg_count <svg> missing <desc id>"; ferr=1
    fi
  fi

  # --- Theme-aware callout backgrounds (ERROR if missing) ---
  # --cab, --cw-bg, --cg-bg must resolve per theme: either paired through
  # light-dark(), or overridden in a dark-mode block.
  local dark_block
  dark_block=$(sed -n '/prefers-color-scheme:dark/,$p' <<<"$content")
  for var in --cab --cw-bg --cg-bg; do
    if ! grep -qE -- "${var}[:)]|var\(${var}" <<<"$content" 2>/dev/null; then
      : # layout pages with their own tokens neither define nor use this one
    elif grep -qE -- "${var}:light-dark\(" <<<"$content" 2>/dev/null; then
      : # paired through light-dark()
    elif grep -qE -- "${var}:" <<<"$dark_block" 2>/dev/null; then
      : # overridden in a dark-mode block
    else
      echo "  ERROR  $var is not theme-aware (needs light-dark() or a dark-mode override)"; ferr=1
    fi
  done
  # light-dark() only resolves to its dark value under a color-scheme that allows dark.
  if grep -qE 'light-dark\(' <<<"$content" 2>/dev/null && ! grep -qE 'color-scheme:[[:space:]]*light dark' <<<"$content" 2>/dev/null; then
    echo "  ERROR  light-dark() used without color-scheme:light dark (dark values never apply)"; ferr=1
  fi

  # --- File size (ERROR over absolute max; WARN over per-template budget) ---
  local size budget
  size=$(wc -c <"$file" | tr -d ' ')
  budget=$(budget_for_type "$mtype")
  if [ "$size" -gt "$ABSOLUTE_MAX" ]; then
    echo "  ERROR  file size ${size}B exceeds absolute max ${ABSOLUTE_MAX}B"; ferr=1
  elif [ "$size" -gt "$budget" ]; then
    echo "  WARN   file size ${size}B over ${mtype:-unknown} budget ${budget}B (under absolute max)"; fwarn=1
  fi

  # --- Hardcoded hex outside :root (WARN — variables should be used) ---
  # Inline style attributes with hex colors, and SVG fill/stroke with literal hex
  # (not var()). :root definitions are allowed to define hex variables.
  local hex_inline hex_svg
  hex_inline=$(count_matches 'style="[^"]*#[0-9a-fA-F]{3,6}' "$content")
  hex_svg=$(count_matches '(fill|stroke)="#[0-9a-fA-F]{3,6}"' "$content")
  if [ "$hex_inline" -gt 0 ] || [ "$hex_svg" -gt 0 ]; then
    echo "  WARN   $((hex_inline + hex_svg)) hardcoded hex color(s) outside :root (use CSS variables)"; fwarn=1
  fi

  # --- max-width on .pg (ERROR if missing — mobile responsive) ---
  if ! tr '\n' ' ' <<<"$content" | grep -qE '\.pg\{[^}]*max-width' 2>/dev/null; then
    echo "  ERROR  .pg missing max-width (mobile responsive)"; ferr=1
  fi

  # --- Styled documents (ERROR on hard-rule breaks; taste rules never reach here) ---
  # A document is styled when it carries the floreo:style meta. Plain documents
  # are not run through the contrast pass, so older baselines are unaffected.
  local mstyle
  mstyle=$(first_match 'name="floreo:style"[^>]*content="[^"]*"' "$content")
  if [ -n "$mstyle" ]; then
    local nopen nclose
    nopen=$(count_matches '/\* floreo:style \*/' "$content")
    nclose=$(count_matches '/\* /floreo:style \*/' "$content")
    if [ "$nopen" -ne 1 ] || [ "$nclose" -ne 1 ]; then
      echo "  ERROR  floreo:style meta present but style region markers are missing or duplicated ($nopen open, $nclose close)"; ferr=1
    fi
    if ! grep -qE '@media[[:space:]]*print' <<<"$content" 2>/dev/null; then
      echo "  ERROR  styled document has no @media print block"; ferr=1
    fi
    if grep -qE '(animation|transition)[[:space:]]*:' <<<"$content" 2>/dev/null && ! grep -qE 'prefers-reduced-motion' <<<"$content" 2>/dev/null; then
      echo "  ERROR  styled document animates but has no prefers-reduced-motion rule"; ferr=1
    fi
    if command -v python3 >/dev/null 2>&1; then
      local cres
      cres=$(python3 -I "$SCRIPT_DIR/check-floreo-style.py" --doc "$file" 2>&1 | grep -E '^  (ERROR|WARN)')
      if [ -n "$cres" ]; then
        echo "$cres"
        grep -q '^  ERROR' <<<"$cres" && ferr=1
        grep -q '^  WARN' <<<"$cres" && fwarn=1
      fi
    else
      echo "  WARN   python3 not found; skipped the contrast pass for this styled document"; fwarn=1
    fi
  fi

  # --- Inline SVG safety and generated art (any document) ---
  if command -v python3 >/dev/null 2>&1; then
    local ares
    ares=$(python3 -I "$SCRIPT_DIR/floreo_art.py" scan-doc "$file" 2>&1 | grep -E '^  (ERROR|WARN)')
    if [ -n "$ares" ]; then
      echo "$ares"
      grep -q '^  ERROR' <<<"$ares" && ferr=1
      grep -q '^  WARN' <<<"$ares" && fwarn=1
    fi
  fi

  # --- Type and alignment rules in the document's CSS (WARN) ---
  if grep -qiE 'text-align[[:space:]]*:[[:space:]]*justify' <<<"$content" 2>/dev/null; then
    echo "  WARN   text-align:justify found (body text is left-aligned)"; fwarn=1
  fi
  local small_css
  small_css=$(grep -oiE 'font-size[[:space:]]*:[[:space:]]*(0?\.[0-9]+rem|[0-9]+(\.[0-9]+)?px)' <<<"$content" 2>/dev/null \
    | awk -F: '{v=$2; gsub(/[[:space:]]/,"",v); n=v+0; if ((v ~ /rem$/ && n < .69) || (v ~ /px$/ && n < 11)) c++} END{print c+0}')
  if [ "${small_css:-0}" -gt 0 ]; then
    echo "  WARN   $small_css CSS font-size value(s) under 11px (Text Floor Rule)"; fwarn=1
  fi

  # --- Contrast for unstyled documents (WARN; styled documents are checked above) ---
  if [ -z "$mstyle" ] && grep -qE -- '--cb[[:space:]]*:' <<<"$content" 2>/dev/null && command -v python3 >/dev/null 2>&1; then
    local ucres
    ucres=$(python3 -I "$SCRIPT_DIR/check-floreo-style.py" --doc "$file" 2>&1 | grep -E '^  (ERROR|WARN)' | sed 's/^  ERROR /  WARN  /')
    if [ -n "$ucres" ]; then echo "$ucres"; fwarn=1; fi
  fi

  # --- Content advisories (WARN — presentation rules from the Quality Checklist) ---
  if command -v perl >/dev/null 2>&1; then
    local adv kind n extra
    adv=$(perl -e "$CONTENT_CHECKS" <<<"$content" 2>/dev/null)
    while IFS='|' read -r kind n extra; do
      case "$kind" in
        lead)     echo "  WARN   $n lead paragraph(s) open with a lowercase letter or digit (start with a capitalized word; first: \"$extra\")"; fwarn=1 ;;
        table2)   echo "  WARN   $n two-column <table>(s) — stack as a .kv list (label above value); tables need 3+ columns"; fwarn=1 ;;
        bigtable) echo "  WARN   $n table(s) of more than 8 rows with no <svg> overview figure in the section (lead with an infographic, keep the table as detail)"; fwarn=1 ;;
        hskip)    echo "  WARN   $n skipped heading level(s) (h1, then h2, then h3; a card title in a section is h3)"; fwarn=1 ;;
        svgtiny)  echo "  WARN   $n SVG text size(s) under 11 (Text Floor Rule; use 12 in charts wider than 400 units)"; fwarn=1 ;;
        dash)     echo "  WARN   $n em dashes in the body text (about one per 500 characters or more; rewrite most as sentences)"; fwarn=1 ;;
        buzz)     echo "  WARN   $n buzzword(s) such as streamline, empower or seamless (say what the thing does)"; fwarn=1 ;;
      esac
    done <<<"$adv"
  fi

  # --- Tally ---
  if [ "$ferr" -eq 0 ] && [ "$fwarn" -eq 0 ]; then
    echo "  ✓ all checks passed (${size}B)"
  elif [ "$ferr" -eq 0 ]; then
    echo "  ~ passed with $fwarn warning(s)"
  else
    echo "  ✗ failed with error(s)"
  fi

  [ "$ferr" -eq 1 ] && ERRORS=$((ERRORS + 1))
  [ "$fwarn" -eq 1 ] && WARNINGS=$((WARNINGS + 1))
}

for f in "${FILES[@]}"; do
  check_file "$f"
done

echo ""
echo "summary: ${#FILES[@]} file(s) · $ERRORS error(s) · $WARNINGS warning(s)"

if [ "$ERRORS" -gt 0 ]; then
  exit 1
fi
if [ "$STRICT" -eq 1 ] && [ "$WARNINGS" -gt 0 ]; then
  exit 1
fi
exit 0
