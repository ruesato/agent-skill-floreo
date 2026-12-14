#!/usr/bin/env python3
"""Hand-run checker for Floreo styles and styled documents (stdlib only).

Usage:
  scripts/check-floreo-style.py <style-file.md> [--accent '#hex' ...]
  scripts/check-floreo-style.py --doc <document.html>

Style mode validates a `.floreo/styles/<name>.md` file against the style
contract: allowed frontmatter keys, safe CSS, size cap, and contrast of the
resolved token set in both themes. It overlays the style's token fence on the
Base CSS Block read from skills/floreo/SKILL.md, so the base block stays the
single source of truth.

Doc mode checks the same contrast pairs on a rendered document's own CSS.

Hard rules produce ERROR lines. Taste rules (shadows, gradients, side stripes,
more than one accent) produce WARN lines only. Exit status is 1 on any ERROR.
"""
import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description", "floreo-contract", "accent-policy"}
MAX_FENCE_BYTES = 12 * 1024
MAX_STYLE_FILE_BYTES = 64 * 1024
# document types a `css type=<name>` fence may target: the floreo:type values
# Floreo writes, plus `default` for any type without its own fence
DOC_TYPES = {"report", "plan", "adr", "retro", "session-close", "brief", "incident",
             "onboarding", "api-reference", "default"}
REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills" / "floreo" / "SKILL.md"

# (foreground token, background token, minimum ratio, why)
PAIRS = [
    ("--ct", "--cb", 4.5, "body ink on page"),
    ("--ct", "--cs", 4.5, "ink on surface"),
    ("--cm", "--cb", 4.5, "muted ink on page"),
    ("--cm", "--cs", 4.5, "muted ink on surface"),
    ("--cm", "--cs2", 4.5, "muted ink on table head"),
    ("--cq", "--cb", 4.5, "quiet ink on page"),
    ("--cat", "--cb", 4.5, "accent text on page"),
    ("--cat", "--cab", 4.5, "accent text on tint"),
    ("--ct", "--cab", 4.5, "ink on note tint"),
    ("--ct", "--cw-bg", 4.5, "ink on warn tint"),
    ("--ct", "--cg-bg", 4.5, "ink on tip tint"),
    ("--ct", "--cr-bg", 4.5, "ink on red tint"),
    ("--cct", "--cc", 4.5, "code text on code block"),
    ("--con", "--ca", 4.5, "text on accent fill"),
    ("--ca", "--cb", 3.0, "accent fill/focus ring on page"),
    ("--cbr", "--cb", 1.0, "border on page (informational)"),
]


# ---------- colour maths ----------

def parse_hex(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) == 8:
        s = s[:6]
    if len(s) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", s):
        raise ValueError(f"not a hex colour: #{s}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def split_args(s):
    """Split a function argument list on top-level commas."""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    out.append(cur.strip())
    return out


NAMED = {"transparent": None, "white": (255, 255, 255), "black": (0, 0, 0)}


def resolve(value, props, theme, depth=0):
    """Resolve a CSS colour expression to an rgb tuple for one theme.

    Returns None for values it cannot or should not resolve (transparent,
    unsupported syntax). Raises ValueError for malformed hex.
    """
    if depth > 12:
        raise ValueError("token reference loop")
    v = value.strip().rstrip(";").strip()
    v = re.sub(r"\s*!important\s*$", "", v)
    if v.startswith("#"):
        return parse_hex(v)
    if v in NAMED:
        return NAMED[v]
    m = re.fullmatch(r"var\(\s*(--[\w-]+)\s*(?:,(.*))?\)", v, re.S)
    if m:
        name, fallback = m.group(1), m.group(2)
        if name in props:
            return resolve(props[name], props, theme, depth + 1)
        if fallback:
            return resolve(fallback, props, theme, depth + 1)
        return None
    m = re.fullmatch(r"light-dark\((.*)\)", v, re.S)
    if m:
        parts = split_args(m.group(1))
        if len(parts) != 2:
            raise ValueError("light-dark() needs exactly two values")
        return resolve(parts[0 if theme == "light" else 1], props, theme, depth + 1)
    m = re.fullmatch(r"color-mix\(\s*in srgb\s*,(.*)\)", v, re.S)
    if m:
        parts = split_args(m.group(1))
        if len(parts) != 2:
            return None

        def part(p):
            mm = re.fullmatch(r"(.*?)(?:\s+([\d.]+)%)?", p.strip(), re.S)
            return mm.group(1).strip(), (float(mm.group(2)) if mm.group(2) else None)

        (c1, p1), (c2, p2) = part(parts[0]), part(parts[1])
        if p1 is None and p2 is None:
            p1 = p2 = 50.0
        elif p1 is None:
            p1 = 100 - p2
        elif p2 is None:
            p2 = 100 - p1
        # CSS normalises percentages that do not sum to 100
        tot = p1 + p2
        w1 = p1 / tot
        a = resolve(c1, props, theme, depth + 1)
        b = resolve(c2, props, theme, depth + 1)
        if a is None or b is None:
            return None
        return tuple(round(a[i] * w1 + b[i] * (1 - w1)) for i in range(3))
    return None


def resolve_percent(value, props, theme):
    """Resolve a percentage token (--cat-mix) to a literal like '65%'."""
    v = value.strip()
    m = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", v)
    if m and m.group(1) in props:
        return resolve_percent(props[m.group(1)], props, theme)
    return v


# ---------- CSS scanning ----------

def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def root_props(css, theme):
    """Collect custom properties from top-level `:root{}` rules.

    Also honours the per-theme `--cat-mix` / `--body-lh` overrides that the
    base block applies through prefers-color-scheme and data-theme, by
    reading dark-only :root overrides when theme == 'dark'.
    """
    css = strip_comments(css)
    props = {}
    i, n = 0, len(css)

    def block_end(start):
        depth = 0
        for j in range(start, n):
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
                if depth == 0:
                    return j
        return n - 1

    def read_decls(body, dest):
        for d in re.finditer(r"(--[\w-]+)\s*:\s*((?:[^;{}()]|\((?:[^()]|\([^()]*\))*\))*)", body):
            dest[d.group(1)] = d.group(2).strip()

    while i < n:
        m = re.compile(r"\s*([^{};]+)\{").match(css, i)
        if not m:
            i += 1
            continue
        sel = m.group(1).strip()
        end = block_end(m.end() - 1)
        body = css[m.end():end]
        if sel == ":root":
            read_decls(body, props)
        elif theme == "dark" and sel.startswith("@media") and "prefers-color-scheme" in sel and "dark" in sel:
            # nested :root:not([data-theme="light"]){...}
            for mm in re.finditer(r":root[^{]*\{([^{}]*)\}", body):
                read_decls(mm.group(1), props)
        elif theme == "dark" and re.fullmatch(r":root:where\(\[data-theme=\"dark\"\]\)", sel):
            read_decls(body, props)
        i = end + 1
    return props


def base_css():
    text = SKILL.read_text(encoding="utf-8")
    m = re.search(r"## Base CSS Block.*?```css\n(.*?)\n```", text, re.S)
    if not m:
        raise SystemExit("cannot find the Base CSS Block in " + str(SKILL))
    return m.group(1)


def contrast_report(css, accents=None):
    """Return (errors, warns, info) for a CSS string in both themes."""
    errors, warns = [], []
    for theme in ("light", "dark"):
        props = root_props(css, theme)
        for want in ("--cb", "--ct", "--cm", "--cq", "--ca"):
            if want not in props:
                errors.append(f"[{theme}] token {want} is not defined")
        mix_raw = props.get("--cat-mix", "65%")
        for ca in (accents or [None]):
            p = dict(props)
            if ca:
                p["--ca"] = ca
            label = f" with accent {ca}" if ca else ""
            for fg_name, bg_name, minimum, why in PAIRS:
                if minimum <= 1.0:
                    continue
                try:
                    fg = resolve(p.get(fg_name, ""), p, theme) if fg_name in p else None
                    bg = resolve(p.get(bg_name, ""), p, theme) if bg_name in p else None
                except ValueError as e:
                    errors.append(f"[{theme}] {fg_name}/{bg_name}: {e}")
                    continue
                if fg is None or bg is None:
                    continue
                r = ratio(fg, bg)
                if r + 1e-9 < minimum:
                    errors.append(
                        f"[{theme}] {why}: {fg_name} on {bg_name} is {r:.2f}:1, needs {minimum}:1{label}"
                    )
    return errors, warns


# ---------- style file mode ----------

def parse_style(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return None, None, "no frontmatter block"
    fm = {}
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        mm = re.match(r"([\w-]+):\s*(.*)", line)
        if not mm:
            return None, None, f"cannot read frontmatter line: {line!r}"
        fm[mm.group(1)] = mm.group(2).strip()
    return fm, m.group(2), None


def fences(body):
    out = []
    for m in re.finditer(r"```css([^\n]*)\n(.*?)\n```", body, re.S):
        out.append((m.group(1).strip(), m.group(2)))
    return out


def unsafe_css(css):
    probs = []
    stripped = strip_comments(css)
    if "<" in css:
        probs.append("contains '<'")
    if re.search(r"@import", stripped, re.I):
        probs.append("contains @import")
    for m in re.finditer(r"url\(\s*(['\"]?)(.*?)\1\s*\)", stripped, re.I | re.S):
        if not m.group(2).strip().lower().startswith("data:"):
            probs.append(f"url() that is not a data: URI ({m.group(2)[:40]})")
    if re.search(r"expression\s*\(|javascript:", stripped, re.I):
        probs.append("contains script-like CSS")
    return probs


# ---------- art brief (```yaml floreo-art) ----------

BRIEF_KEYS = {"art-contract", "medium", "layers", "blend", "background", "text-in-image", "line", "fill",
              "slots", "subjects", "mood", "composition", "avoid", "prompt", "negative", "raster",
              "exemplars", "alt", "effects-by-css", "registration", "focal-scale", "crop"}
MAX_BRIEF_TEXT = 200
MAX_SLOT_BUDGET = 8 * 1024


def _scalar(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    if re.fullmatch(r"-?\d+(\.\d+)?", s):
        return float(s) if "." in s else int(s)
    return s


def _split_top(s):
    parts, depth, cur, quote = [], 0, "", ""
    for ch in s:
        if quote:
            cur += ch
            if ch == quote:
                quote = ""
        elif ch in "\"'":
            quote = ch
            cur += ch
        elif ch in "[{":
            depth += 1
            cur += ch
        elif ch in "]}":
            depth -= 1
            cur += ch
        elif ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


def _value(s):
    s = s.strip()
    if s.startswith("[") and s.endswith("]"):
        return [_value(x) for x in _split_top(s[1:-1])]
    if s.startswith("{") and s.endswith("}"):
        out = {}
        for part in _split_top(s[1:-1]):
            k, sep, v = part.partition(":")
            if not sep:
                raise ValueError(f"cannot read {part.strip()!r}")
            out[k.strip()] = _value(v)
        return out
    return _scalar(s)


def parse_brief(text):
    """Parse the small YAML subset the art brief uses: a map of scalars, inline
    lists and inline maps, with one more level of block map under a key."""
    root, stack = {}, [(-1, None)]
    stack = [(-1, root)]
    for n, raw in enumerate(text.splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if "\t" in raw[:indent + 1]:
            raise ValueError(f"line {n}: tabs are not allowed")
        m = re.match(r"([\w.-]+):(?:\s+(.*))?$", raw.strip())
        if not m:
            raise ValueError(f"line {n}: cannot read {raw.strip()!r}")
        while stack[-1][0] >= indent:
            stack.pop()
        parent = stack[-1][1]
        if len(stack) > 2:
            raise ValueError(f"line {n}: nesting deeper than two levels")
        key, val = m.group(1), m.group(2)
        if val is None or val == "":
            parent[key] = {}
            stack.append((indent, parent[key]))
        else:
            try:
                parent[key] = _value(val)
            except ValueError as e:
                raise ValueError(f"line {n}: {e}")
    return root


def _brief_text(v, path, errors):
    if isinstance(v, str):
        if len(v) > MAX_BRIEF_TEXT:
            errors.append(f"art brief: {path} is {len(v)} characters, over {MAX_BRIEF_TEXT}")
        if re.search(r"://|www\.|\bhttps?\b", v, re.I):
            errors.append(f"art brief: {path} contains a URL")
    elif isinstance(v, list):
        for i, x in enumerate(v):
            _brief_text(x, f"{path}[{i}]", errors)
    elif isinstance(v, dict):
        for k, x in v.items():
            _brief_text(x, f"{path}.{k}", errors)


def check_brief(text, css_all, errors, warns):
    try:
        b = parse_brief(text)
    except ValueError as e:
        errors.append(f"art brief: {e}")
        return
    if b.get("art-contract") != 1:
        errors.append("art brief: art-contract must be 1")
    for k in b:
        if k not in BRIEF_KEYS:
            errors.append(f"art brief: unknown key '{k}'")
    _brief_text(b, "brief", errors)
    if b.get("background", "transparent") != "transparent":
        errors.append("art brief: background must be transparent")
    if b.get("text-in-image", "never") != "never":
        errors.append("art brief: text-in-image must be never")
    defined = set(re.findall(r"(--[\w-]+)\s*:", css_all + "\n" + base_css()))
    layers = b.get("layers", [])
    if not isinstance(layers, list) or not layers:
        errors.append("art brief: layers must be a list of custom property names")
        layers = []
    for l in layers:
        if not (isinstance(l, str) and re.fullmatch(r"--[\w-]+", l)):
            errors.append(f"art brief: layer {l!r} is not a custom property name (colours are never hex here)")
        elif l not in defined:
            errors.append(f"art brief: layer {l} is not defined by any fence")
    used = set(re.findall(r"var\(\s*(--[\w-]+)", css_all))
    for name, slot in (b.get("slots") or {}).items():
        if not isinstance(slot, dict):
            errors.append(f"art brief: slot {name} must be a map")
            continue
        if slot.get("budget", 0) > MAX_SLOT_BUDGET:
            errors.append(f"art brief: slot {name} budget {slot['budget']} is over {MAX_SLOT_BUDGET}")
        if slot.get("regenerate") not in ("allowed", "fixed"):
            errors.append(f"art brief: slot {name} needs regenerate: allowed or fixed")
        v = slot.get("var", [])
        for var in (v if isinstance(v, list) else [v]):
            if var and var not in used:
                errors.append(f"art brief: slot {name} var {var} is never used with var() in a fence")
    subj = b.get("subjects") or {}
    for t in subj:
        if t not in DOC_TYPES:
            warns.append(f"art brief: subjects.{t} is not a Floreo document type")


def check_style(path, accents):
    errors, warns = [], []
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    fm, body, err = parse_style(text)
    if err:
        return [err], []
    for k in fm:
        if k not in ALLOWED_KEYS:
            warns.append(f"frontmatter key '{k}' is not part of contract 1 and is ignored")
    for k in ("name", "description", "floreo-contract"):
        if k not in fm:
            errors.append(f"frontmatter is missing '{k}'")
    if fm.get("name") and fm["name"] != p.stem:
        errors.append(f"name '{fm['name']}' does not match file name '{p.stem}'")
    if fm.get("floreo-contract") and fm["floreo-contract"] != "1":
        errors.append(f"floreo-contract '{fm['floreo-contract']}' is not supported (only 1)")
    if fm.get("accent-policy", "brand") not in ("brand", "fixed"):
        errors.append("accent-policy must be 'brand' or 'fixed'")

    if len(text.encode("utf-8")) > MAX_STYLE_FILE_BYTES:
        errors.append(f"style file is {len(text.encode('utf-8'))} B, over the {MAX_STYLE_FILE_BYTES} B cap")
    fs = fences(body)
    token = [c for info, c in fs if info == ""]
    extra = [c for info, c in fs if info == "extra"]
    typed = {}
    for info, c in fs:
        m = re.fullmatch(r"type=([\w-]+)", info)
        if m:
            if m.group(1) in typed:
                errors.append(f"more than one css fence for type={m.group(1)}")
            typed[m.group(1)] = c
        elif info not in ("", "extra"):
            warns.append(f"css fence '{info}' is not part of contract 1 and is ignored")
    for t in typed:
        if t not in DOC_TYPES:
            warns.append(f"type={t} is not a Floreo document type and will never be used")
    if typed and "default" not in typed:
        warns.append("type fences without a type=default fence: documents of other types get no per-type rules")
    if not token:
        errors.append("no token fence (a ```css block)")
        return errors, warns
    if len(token) > 1:
        warns.append("more than one plain css fence; only the first is used")
    tok = token[0]
    ext = extra[0] if extra else ""
    # the fences that go into one document are token + extra + one type fence
    worst = len((tok + ext).encode("utf-8")) + max([len(c.encode("utf-8")) for c in typed.values()] + [0])
    if worst > MAX_FENCE_BYTES:
        errors.append(f"fences in one document total up to {worst} B, over the {MAX_FENCE_BYTES} B cap")
    briefs = re.findall(r"```yaml floreo-art\n(.*?)\n```", body, re.S)
    if len(briefs) > 1:
        errors.append("more than one floreo-art fence")
    css_all = strip_comments(tok + "\n" + ext + "\n" + "\n".join(typed.values()))
    if briefs:
        check_brief(briefs[0], css_all, errors, warns)
    if re.search(r"mask\s*:", css_all) and "print-color-adjust" not in css_all:
        warns.append("masked art needs print-color-adjust:exact or it will not print")
    named = [("token fence", tok), ("extra fence", ext)] + [(f"type={t} fence", c) for t, c in typed.items()]
    for name, css in named:
        for prob in unsafe_css(css):
            errors.append(f"{name}: {prob}")

    # every colour token set in the token fence must be a light-dark() pair
    # (or a derived expression); a bare hex is only allowed for the accent
    # family that the base block itself leaves unpaired.
    UNPAIRED_OK = {"--ca", "--con", "--cw", "--cg", "--cct"}
    stripped = strip_comments(tok)
    for d in re.finditer(r"(--(?:c[\w-]*|code-edge))\s*:\s*([^;}]+)", stripped):
        name, val = d.group(1), d.group(2).strip()
        if name in ("--cat-mix", "--w-h"):
            continue
        if name in UNPAIRED_OK:
            continue
        if re.match(r"#[0-9a-fA-F]{3,8}\b", val) and "light-dark" not in val:
            errors.append(f"{name}: bare colour {val}; use light-dark(light,dark)")

    css = base_css() + "\n" + tok
    for o in contrast_report(css, accents or None)[0]:
        errors.append(o)

    # taste rules: warn only
    both = strip_comments(tok + "\n" + ext + "\n" + "\n".join(typed.values()))
    if re.search(r"box-shadow\s*:\s*(?!none)", both):
        warns.append("taste: box-shadow (the default style uses none)")
    if re.search(r"gradient\(", both):
        warns.append("taste: gradient (the default style uses none)")
    if re.search(r"border-(left|right)\s*:\s*[^;]*\d+px", both):
        warns.append("taste: side stripe border-left/right")
    if re.search(r"@media[^{]*print", both) is None and re.search(r"mix-blend-mode|filter\s*:", both):
        warns.append("taste: blend modes/filters present; check print by hand (the base print block forces light colours)")
    if re.search(r"animation\s*:|transition\s*:", both) and "prefers-reduced-motion" not in both:
        errors.append("extra fence animates but has no prefers-reduced-motion rule")
    return errors, warns


# ---------- document mode ----------

def check_doc(path):
    errors, warns = [], []
    html = Path(path).read_text(encoding="utf-8")
    css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    if not css:
        return ["no <style> block"], []
    m = re.search(r"/\* floreo:style \*/(.*?)/\* /floreo:style \*/", css, re.S)
    if m:
        size = len(m.group(1).encode("utf-8"))
        if size > MAX_FENCE_BYTES + 256:
            errors.append(f"style region is {size} B, over the {MAX_FENCE_BYTES} B cap")
        for prob in unsafe_css(m.group(1)):
            errors.append(f"style region: {prob}")
    for o in contrast_report(css)[0]:
        errors.append(o)
    return errors, warns


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    accents = []
    args = argv[1:]
    doc_mode = False
    files = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--doc":
            doc_mode = True
        elif a == "--accent":
            i += 1
            accents.append(args[i])
        else:
            files.append(a)
        i += 1
    rc = 0
    for f in files:
        errors, warns = (check_doc(f) if doc_mode else check_style(f, accents))
        print(f"── {f}")
        for w in warns:
            print(f"  WARN   {w}")
        for e in errors:
            print(f"  ERROR  {e}")
        if errors:
            print("  ✗ failed")
            rc = 1
        elif warns:
            print(f"  ~ passed with {len(warns)} warning(s)")
        else:
            print("  ✓ all checks passed")
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
