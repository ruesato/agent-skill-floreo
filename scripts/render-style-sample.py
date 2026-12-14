#!/usr/bin/env python3
"""Render the kitchen-sink sample in a style, the way the skill's loader does.

  scripts/render-style-sample.py .floreo/styles/riso.md out.html [--accent '#hex']
  scripts/render-style-sample.py --plain out.html
  scripts/render-style-sample.py style.md out.html --type incident
  scripts/render-style-sample.py style.md out.html --art dir

--art takes a folder of one-ink SVG files (or WebP or PNG masks) named after the style's slot variables
without the leading dashes (sketch.svg or sketch.webp for --sketch, d1.svg for --d1). They go in
an art region after the style region, with a floreo:art meta and an ART: line.

Applies the same steps as the Styles section of skills/floreo/SKILL.md:
base block, style region, resolved accent, floreo:style meta and STYLE line.
It exists to test styles and the checker, not to replace the loader.
"""
import base64
import importlib.util
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("cfs", HERE / "check-floreo-style.py")
cfs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cfs)
aspec = importlib.util.spec_from_file_location("fa", HERE / "floreo_art.py")
fa = importlib.util.module_from_spec(aspec)
aspec.loader.exec_module(fa)


def main(argv):
    args = argv[1:]
    accent = None
    if "--accent" in args:
        i = args.index("--accent")
        accent = args[i + 1]
        del args[i:i + 2]
    doc_type = "report"
    if "--type" in args:
        i = args.index("--type")
        doc_type = args[i + 1]
        del args[i:i + 2]
    art_dir = None
    if "--art" in args:
        i = args.index("--art")
        art_dir = Path(args[i + 1])
        del args[i:i + 2]
    plain = "--plain" in args
    if plain:
        args.remove("--plain")
    if (plain and len(args) != 1) or (not plain and len(args) != 2):
        print(__doc__)
        return 2
    tpl = (HERE / "fixtures" / "kitchen-sink.template.html").read_text(encoding="utf-8")
    base = cfs.base_css()
    region = meta = plan = acc = ""
    if not plain:
        style_path = Path(args[0])
        fm, body, err = cfs.parse_style(style_path.read_text(encoding="utf-8"))
        if err:
            print(err)
            return 1
        fs = cfs.fences(body)
        tok = next(c for info, c in fs if info == "")
        ext = next((c for info, c in fs if info == "extra"), "")
        typed = {info[5:]: c for info, c in fs if info.startswith("type=")}
        tfence = typed.get(doc_type, typed.get("default", ""))
        region = ("/* floreo:style */\n" + tok + ("\n" + ext if ext else "") + ("\n" + tfence if tfence else "")
                  + "\n/* /floreo:style */")
        name = fm["name"]
        meta = f'<meta name="floreo:style" content="{name}">'
        plan = f"STYLE: {name}"
        policy = fm.get("accent-policy", "brand")
        style_ca = re.search(r"--ca:\s*(#[0-9a-fA-F]{3,8})", tok)
        own = style_ca.group(1) if style_ca else None
        final = accent if (accent and policy == "brand") else (own or accent)
        if final == accent and accent and own:
            # same fallback rule as the loader: a brand accent that breaks
            # contrast is replaced by the style's own accent
            css = cfs.base_css() + "\n" + tok
            bad = set(cfs.contrast_report(css, [accent])[0]) - set(cfs.contrast_report(css)[0])
            if bad:
                print(f"brand accent {accent} fails contrast, using the style's {own}:")
                for b in sorted(bad):
                    print("  " + b)
                final = own
        if final:
            acc = f":root{{--ca:{final}}}"
    if art_dir and not plain:
        m = re.search(r"```yaml floreo-art\n(.*?)\n```", body, re.S)
        brief = cfs.parse_brief(m.group(1)) if m else {}
        slot_of = {}
        for sname, slot in (brief.get("slots") or {}).items():
            v = slot.get("var", [])
            for var in (v if isinstance(v, list) else [v]):
                slot_of[var] = sname
        decls, filled, slot_kind = [], [], {}
        for f in sorted(p for p in art_dir.iterdir() if p.suffix in (".svg", ".webp", ".png")):
            var = "--" + f.stem
            if f.suffix == ".svg":
                decls.append(f"{var}:{fa.svg_data_uri(f.read_text(encoding='utf-8'))}")
                kind = "svg"
            else:
                b64 = base64.b64encode(f.read_bytes()).decode("ascii")
                decls.append(f'{var}:url("data:image/{f.suffix[1:]};base64,{b64}")')
                kind = "raster"
            if var in slot_of:
                sname = slot_of[var]
                if sname not in filled:
                    filled.append(sname)
                slot_kind[sname] = kind
        region += "\n/* floreo:art */\n:root{" + ";".join(decls) + "}\n/* /floreo:art */"
        meta += f'\n<meta name="floreo:art" content="{" ".join(filled)}">'
        plan += "\nART: " + "; ".join(f"{x}={slot_kind.get(x, 'svg')}" for x in filled)
    tpl = tpl.replace('<meta name="floreo:type" content="report">', f'<meta name="floreo:type" content="{doc_type}">', 1)
    out = (tpl.replace("<!--STYLE_META-->", meta).replace("/*BASE_CSS*/", base)
              .replace("/*STYLE_REGION*/", region).replace("/*ACCENT*/", acc)
              .replace("<!--STYLE_PLAN-->", plan))
    Path(args[-1]).write_text(out, encoding="utf-8")
    print(f"wrote {args[-1]} ({len(out.encode())} B)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
