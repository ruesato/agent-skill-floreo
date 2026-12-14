#!/usr/bin/env python3
"""Checks for generated art in a Floreo document (standard library only).

  python3 -I scripts/floreo_art.py scan-doc doc.html [--style style.md]
  python3 -I scripts/floreo_art.py check-svg art.svg [--slot mask|figure] [--max-bytes N]
  python3 -I scripts/floreo_art.py check-raster art.webp [--max-bytes N]

scan-doc always looks at every inline <svg> in the page for things that must
never be in a reading document (scripts, event handlers, external fetches). When
the page carries an art region (/* floreo:art */ ... /* /floreo:art */) it also
checks the region: only :root custom properties that hold data:image/svg+xml
URIs (a sanitised one-ink shape) or base64 PNG/WebP masks (a container check: no
metadata chunks, alpha present, size limits), each within its size budget, and a
floreo:art meta that matches.

Output lines start with "  ERROR" or "  WARN" so check-floreo.sh can pass them on.
"""
import base64
import binascii
import importlib.util
import re
import struct
import sys
import zlib
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
NS = "http://www.w3.org/2000/svg"

# ---------- limits ----------

SLOT_FALLBACK_BUDGET = 8 * 1024          # per value, when the brief is not at hand
ART_REGION_BUDGET = {                    # whole region (encoded/base64 CSS), by doc type
    "session-close": 10 * 1024, "retro": 10 * 1024, "brief": 10 * 1024,
    "incident": 12 * 1024, "adr": 12 * 1024, "onboarding": 12 * 1024, "api-reference": 12 * 1024,
}
ART_REGION_DEFAULT_BUDGET = 16 * 1024

# ---------- SVG allowlist (mask profile) ----------

SHAPES = {"svg", "g", "path", "circle", "ellipse", "rect", "line", "polyline", "polygon",
          "title", "desc", "defs", "clipPath"}
GEOM = {"d", "x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "width", "height",
        "points", "transform", "viewBox", "preserveAspectRatio", "id"}
PAINT = {"fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin", "stroke-dasharray",
         "fill-rule", "clip-rule", "opacity", "fill-opacity", "stroke-opacity", "vector-effect",
         "clip-path"}
A11Y = {"aria-hidden", "focusable"}
MASK_ATTRS = GEOM | PAINT | A11Y
MASK_INKS = {"none", "black", "#000", "#000000", "currentColor", "currentcolor"}


def _local(tag):
    return tag.split("}", 1)[1] if isinstance(tag, str) and "}" in tag else tag


def _parse(text):
    if re.search(r"<!DOCTYPE|<!ENTITY", text, re.I):
        return None, "DOCTYPE or ENTITY declaration (refused, never parsed)"
    if re.search(r"<\?xml-stylesheet", text, re.I):
        return None, "xml-stylesheet processing instruction"
    try:
        return ET.fromstring(text), None
    except ET.ParseError as e:
        return None, f"not well-formed XML: {e}"


def check_mask_svg(text, max_bytes=SLOT_FALLBACK_BUDGET):
    """Strict allowlist for a one-ink decorative shape. Returns a list of errors."""
    root, err = _parse(text)
    if err:
        return [err]
    errs = []
    if _local(root.tag) != "svg":
        return ["root element is not <svg>"]
    if not root.get("viewBox"):
        errs.append("root <svg> has no viewBox")
    for el in root.iter():
        name = _local(el.tag)
        if not isinstance(el.tag, str):
            errs.append("comment or processing instruction inside the SVG")
            continue
        if name not in SHAPES or (el.tag.startswith("{") and not el.tag.startswith("{" + NS + "}")):
            errs.append(f"element <{name}> is not allowed in a mask slot")
            continue
        for k, v in el.attrib.items():
            kl = _local(k)
            if k.startswith("{"):
                errs.append(f"namespaced attribute {kl} on <{name}>")
            elif kl.lower().startswith("on"):
                errs.append(f"event handler {kl} on <{name}>")
            elif kl not in MASK_ATTRS:
                errs.append(f"attribute {kl} on <{name}> is not allowed in a mask slot")
            else:
                for m in re.finditer(r"url\(\s*['\"]?([^)'\"]*)", v):
                    if not m.group(1).startswith("#"):
                        errs.append(f"{kl}=url({m.group(1)[:30]}) is not a local #id reference")
                if re.search(r"javascript:|data:", v, re.I):
                    errs.append(f"{kl} carries a script or data URL")
                if kl in ("fill", "stroke") and v not in MASK_INKS and not v.startswith("url(#"):
                    errs.append(f"{kl}={v} on <{name}>: a mask slot is one ink (black or none)")
    if len(text.encode("utf-8")) > max_bytes:
        errs.append(f"{len(text.encode('utf-8'))} B, over the {max_bytes} B slot budget")
    return errs


# ---------- raster masks (PNG or WebP) ----------

MAX_RASTER_SIDE = 600
PNG_SIG = b"\x89PNG\r\n\x1a\n"
PNG_ALLOWED = {b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND"}
WEBP_ALLOWED = {b"VP8X", b"VP8L", b"VP8 ", b"ALPH"}


def check_raster(data, max_bytes=SLOT_FALLBACK_BUDGET):
    """Container-level check of a PNG or WebP mask with the standard library.
    Returns (errors, info) where info has kind, width and height when readable.
    Colour is not checked: a CSS mask only reads the alpha channel."""
    errs, info = [], {}
    if len(data) > max_bytes:
        errs.append(f"{len(data)} B, over the {max_bytes} B slot budget")
    if data[:8] == PNG_SIG:
        info["kind"] = "png"
        pos, seen, alpha, trns = 8, [], False, False
        while pos + 12 <= len(data):
            n = struct.unpack(">I", data[pos:pos + 4])[0]
            typ = data[pos + 4:pos + 8]
            body = data[pos + 8:pos + 8 + n]
            crc = data[pos + 8 + n:pos + 12 + n]
            if len(body) != n or len(crc) != 4 or zlib.crc32(typ + body) != struct.unpack(">I", crc)[0]:
                errs.append(f"PNG chunk {typ!r} is truncated or fails its checksum")
                return errs, info
            seen.append(typ)
            if typ not in PNG_ALLOWED:
                errs.append(f"PNG chunk {typ.decode('latin-1')} is not allowed (metadata and extras are refused)")
            if typ == b"IHDR" and n == 13:
                info["width"], info["height"] = struct.unpack(">II", body[:8])
                alpha = body[9] in (4, 6)
                palette = body[9] == 3
            if typ == b"tRNS":
                trns = True
            pos += 12 + n
            if typ == b"IEND":
                break
        if not seen or seen[0] != b"IHDR":
            errs.append("PNG does not start with IHDR")
        if b"IEND" not in seen:
            errs.append("PNG has no IEND chunk")
        elif pos != len(data):
            errs.append("data after the PNG IEND chunk")
        if "width" in info and not (alpha or (palette and trns)):
            errs.append("PNG has no alpha channel (a mask needs transparency)")
    elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        info["kind"] = "webp"
        if struct.unpack("<I", data[4:8])[0] + 8 != len(data):
            errs.append("WebP size field does not match the file length")
        pos, has_alpha = 12, False
        while pos + 8 <= len(data):
            typ = data[pos:pos + 4]
            n = struct.unpack("<I", data[pos + 4:pos + 8])[0]
            body = data[pos + 8:pos + 8 + n]
            if len(body) != n:
                errs.append(f"WebP chunk {typ!r} is truncated")
                break
            if typ not in WEBP_ALLOWED:
                errs.append(f"WebP chunk {typ.decode('latin-1').strip()} is not allowed (metadata, colour profiles and animation are refused)")
            if typ == b"VP8X" and n >= 10:
                flags = body[0]
                if flags & 0x2F:
                    errs.append("WebP VP8X flags set for animation, a colour profile, EXIF or XMP")
                has_alpha = has_alpha or bool(flags & 0x10)
                info["width"] = int.from_bytes(body[4:7], "little") + 1
                info["height"] = int.from_bytes(body[7:10], "little") + 1
            elif typ == b"VP8L" and n >= 5 and body[0] == 0x2F:
                bits = int.from_bytes(body[1:5], "little")
                info.setdefault("width", (bits & 0x3FFF) + 1)
                info.setdefault("height", ((bits >> 14) & 0x3FFF) + 1)
                has_alpha = has_alpha or bool((bits >> 28) & 1)
            elif typ == b"VP8 " and n >= 10 and body[3:6] == b"\x9d\x01\x2a":
                info.setdefault("width", struct.unpack("<H", body[6:8])[0] & 0x3FFF)
                info.setdefault("height", struct.unpack("<H", body[8:10])[0] & 0x3FFF)
            elif typ == b"ALPH":
                has_alpha = True
            pos += 8 + n + (n & 1)
        if "width" not in info:
            errs.append("WebP has no readable image chunk")
        if not has_alpha:
            errs.append("WebP has no alpha channel (a mask needs transparency)")
    else:
        errs.append("not a PNG or WebP file")
    for side in ("width", "height"):
        if info.get(side, 0) > MAX_RASTER_SIDE:
            errs.append(f"{side} {info[side]} px is over the {MAX_RASTER_SIDE} px limit")
    return errs, info


# ---------- inline figure safety (any document) ----------

DENY_ELEMENTS = {"script", "foreignObject", "iframe", "object", "embed", "set", "animate",
                 "animateTransform", "animateMotion", "handler", "listener"}


def scan_figure_safety(svg_text):
    """Security-only scan of an inline <svg> in the body. Not an allowlist: older
    documents use gradients and styles. Returns a list of errors."""
    root, err = _parse(svg_text)
    if err:
        return [err]
    errs = []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        name = _local(el.tag)
        if name in DENY_ELEMENTS:
            errs.append(f"<{name}> in an inline SVG")
        if name == "style" and re.search(r"@import|url\(\s*['\"]?(?!#|data:)", el.text or "", re.I):
            errs.append("<style> in an inline SVG loads an external resource")
        for k, v in el.attrib.items():
            kl = _local(k)
            if kl.lower().startswith("on"):
                errs.append(f"event handler {kl} on <{name}>")
            if kl == "href":
                if re.match(r"\s*javascript:", v, re.I):
                    errs.append(f"javascript: link on <{name}>")
                elif not v.strip().startswith("#") and not (name == "image" and v.strip().startswith("data:image/")):
                    errs.append(f"external href on <{name}> ({v[:40]})")
            for m in re.finditer(r"url\(\s*['\"]?([^)'\"]*)", v):
                if not m.group(1).startswith(("#", "data:")):
                    errs.append(f"{kl}=url({m.group(1)[:30]}) is not a local reference")
    return errs


# ---------- art region ----------

REGION = re.compile(r"/\* floreo:art \*/(.*?)/\* /floreo:art \*/", re.S)
# a CSS string cannot contain its own quote, so a stray quote inside the SVG
# leaves text behind that parse_region reports
DECL = re.compile(r"(--[\w-]+)\s*:\s*url\(\s*(?:\"([^\"]*)\"|'([^']*)')\s*\)", re.S)


def parse_region(body):
    """Return ({var: (kind, payload)}, problems), kind svg|png|webp. Only
    :root{--x:url("data:...")} declarations are allowed."""
    css = re.sub(r"/\*.*?\*/", "", body, flags=re.S)
    probs, vars_ = [], {}
    for m in DECL.finditer(css):
        var, uri = m.group(1), m.group(2) if m.group(2) is not None else m.group(3)
        if var in vars_:
            probs.append(f"{var} is set twice")
        if uri.startswith("data:image/svg+xml,"):
            vars_[var] = ("svg", unquote(uri[len("data:image/svg+xml,"):]))
            continue
        rm = re.fullmatch(r"data:image/(png|webp);base64,([A-Za-z0-9+/]+={0,2})", uri)
        if not rm:
            probs.append(f"{var}: art values must be data:image/svg+xml URIs or base64 data:image/png or data:image/webp URIs")
            continue
        try:
            vars_[var] = (rm.group(1), base64.b64decode(rm.group(2), validate=True))
        except (binascii.Error, ValueError):
            probs.append(f"{var}: the base64 data is not valid")
    rest = DECL.sub("", css)
    rest = re.sub(r":root\s*\{", "", rest)
    rest = re.sub(r"[}\s;]", "", rest)
    if rest:
        probs.append(f"the art region may only hold :root custom properties; found {rest[:40]!r}")
    return vars_, probs


def svg_data_uri(svg):
    """CSS url() value for an SVG, safe to put in a custom property."""
    svg = re.sub(r"\s+", " ", svg.replace('"', "'")).replace("> <", "><").strip()
    for a, b in (("%", "%25"), ("<", "%3C"), (">", "%3E"), ("#", "%23")):
        svg = svg.replace(a, b)
    return 'url("data:image/svg+xml,' + svg + '")'


def _load_style_tools():
    spec = importlib.util.spec_from_file_location("cfs", HERE / "check-floreo-style.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _find_style(doc_path, name):
    for d in [doc_path.parent, *doc_path.parent.parents]:
        cand = d / ".floreo" / "styles" / f"{name}.md"
        if cand.is_file():
            return cand
    return None


def scan_doc(path, style_path=None):
    errors, warns = [], []
    html = Path(path).read_text(encoding="utf-8", errors="replace")

    # 1. every inline <svg> in the page, outside <style> and <script>
    stripped = re.sub(r"<style\b.*?</style>|<script\b.*?</script>", "", html, flags=re.S | re.I)
    for i, m in enumerate(re.finditer(r"<svg\b.*?</svg>", stripped, re.S | re.I), 1):
        for e in scan_figure_safety(m.group(0)):
            errors.append(f"inline svg {i}: {e}")

    # 2. the art region and its meta
    meta = re.search(r'<meta\s+name="floreo:art"\s+content="([^"]*)"', html)
    opens, closes = html.count("/* floreo:art */"), html.count("/* /floreo:art */")
    if opens == 0 and closes == 0 and not meta:
        return errors, warns
    if opens != 1 or closes != 1:
        errors.append(f"art region markers are missing or duplicated ({opens} open, {closes} close)")
        return errors, warns
    if not meta or not meta.group(1).strip():
        errors.append("art region present but no floreo:art meta listing the filled slots")
    if "/* floreo:style */" not in html:
        errors.append("an art region needs a styled document (floreo:style)")
    elif html.index("/* floreo:art */") < html.index("/* /floreo:style */"):
        errors.append("the art region must come after the style region")
    acc = re.search(r":root\{--ca:", html)
    if acc and acc.start() < html.index("/* floreo:art */"):
        errors.append("the art region must come before the resolved accent")
    region = REGION.search(html).group(1)
    values, probs = parse_region(region)
    errors.extend(probs)
    if not values and not probs:
        errors.append("art region is empty")

    doc_type = (re.search(r'name="floreo:type"\s+content="([^"]*)"', html) or [None, ""])[1]
    total = len(region.encode("utf-8"))
    cap = ART_REGION_BUDGET.get(doc_type, ART_REGION_DEFAULT_BUDGET)
    if total > cap:
        errors.append(f"art region is {total} B, over the {cap} B budget for a {doc_type or 'this'} document")

    brief = None
    if style_path is None:
        sm = re.search(r'name="floreo:style"\s+content="([^"]*)"', html)
        if sm:
            style_path = _find_style(Path(path).resolve(), sm.group(1))
    if style_path:
        cfs = _load_style_tools()
        fm, body, err = cfs.parse_style(Path(style_path).read_text(encoding="utf-8"))
        bm = re.search(r"```yaml floreo-art\n(.*?)\n```", body or "", re.S)
        if bm:
            try:
                brief = cfs.parse_brief(bm.group(1))
            except ValueError:
                brief = None
        if brief is None:
            warns.append("art region present but the style has no readable floreo-art brief")
    slot_of_var, budget_of_var, fixed = {}, {}, set()
    for sname, slot in ((brief or {}).get("slots") or {}).items():
        v = slot.get("var", [])
        for var in (v if isinstance(v, list) else [v]):
            slot_of_var[var] = sname
            budget_of_var[var] = slot.get("budget", SLOT_FALLBACK_BUDGET)
            if slot.get("regenerate") != "allowed":
                fixed.add(var)
    raster_rule = (brief or {}).get("raster") if brief is not None else None
    for var, (kind, payload) in values.items():
        if brief is not None:
            if var not in slot_of_var:
                errors.append(f"{var} is not a slot variable of the style's brief")
                continue
            if var in fixed:
                errors.append(f"{var} belongs to a slot the style keeps fixed (regenerate: fixed)")
                continue
        cap = budget_of_var.get(var, SLOT_FALLBACK_BUDGET)
        if kind == "svg":
            for e in check_mask_svg(payload, cap):
                errors.append(f"{var}: {e}")
            continue
        rerrs, rinfo = check_raster(payload, cap)
        errors.extend(f"{var}: {e}" for e in rerrs)
        if brief is not None:
            if not isinstance(raster_rule, dict):
                errors.append(f"{var}: the style's brief has no raster setting, so it does not take raster art")
            else:
                if raster_rule.get("format") and raster_rule["format"] != kind:
                    errors.append(f"{var}: the style's brief asks for {raster_rule['format']}, not {kind}")
                if rinfo.get("width", 0) > raster_rule.get("width", MAX_RASTER_SIDE):
                    errors.append(f"{var}: width {rinfo['width']} px is over the brief's {raster_rule['width']} px")
    if brief is not None and meta:
        filled = sorted({slot_of_var[v] for v in values if v in slot_of_var})
        listed = sorted(meta.group(1).split())
        if filled != listed:
            errors.append(f"floreo:art meta lists {listed} but the region fills {filled}")
    plan = re.search(r"^ART:\s*(.*)$", html, re.M)
    if not plan:
        warns.append("no ART: line in the Content Plan (a re-render cannot reproduce the art)")
    return errors, warns


def main(argv):
    if len(argv) >= 3 and argv[1] == "scan-doc":
        style = argv[argv.index("--style") + 1] if "--style" in argv else None
        errs, warns = scan_doc(argv[2], style)
        for e in errs:
            print(f"  ERROR  {e}")
        for w in warns:
            print(f"  WARN   {w}")
        return 1 if errs else 0
    if len(argv) >= 3 and argv[1] == "check-svg":
        slot = argv[argv.index("--slot") + 1] if "--slot" in argv else "mask"
        cap = int(argv[argv.index("--max-bytes") + 1]) if "--max-bytes" in argv else SLOT_FALLBACK_BUDGET
        text = Path(argv[2]).read_text(encoding="utf-8")
        errs = check_mask_svg(text, cap) if slot == "mask" else scan_figure_safety(text)
        for e in errs:
            print(f"  ERROR  {e}")
        print(f"{argv[2]}: {'FAIL' if errs else 'ok'}")
        return 1 if errs else 0
    if len(argv) >= 3 and argv[1] == "check-raster":
        cap = int(argv[argv.index("--max-bytes") + 1]) if "--max-bytes" in argv else SLOT_FALLBACK_BUDGET
        errs, info = check_raster(Path(argv[2]).read_bytes(), cap)
        for e in errs:
            print(f"  ERROR  {e}")
        print(f"{argv[2]}: {'FAIL' if errs else 'ok'} {info.get('kind', '')} {info.get('width', '?')}x{info.get('height', '?')}")
        return 1 if errs else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
