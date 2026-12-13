#!/usr/bin/env python3
"""Tests for generated art: good documents pass, hostile or broken ones fail.

Run from a clone: python3 -I scripts/test-art.py
Prints ok/FAIL lines like scripts/test-styles.sh and exits 1 on any failure.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "sketches"))
import whimsy_sketches as ws  # noqa: E402

fails = 0


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)


def expect(want, desc, rc):
    global fails
    if (want == "pass") == (rc == 0):
        print(f"ok    {desc}")
    else:
        print(f"FAIL  {desc} (exit {rc}, wanted {want})")
        fails = 1


def check(path):
    return run("bash", str(HERE / "check-floreo.sh"), str(path)).returncode


RISO_A1 = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><path d='M55 5L20 55H46L38 95L80 40H54Z' fill='black'/></svg>"
RISO_A2 = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='55' r='40' fill='black'/></svg>"

with tempfile.TemporaryDirectory() as t:
    tmp = Path(t)
    # a project layout so the checker can find the style (and its brief)
    (tmp / ".floreo").mkdir()
    (tmp / ".floreo" / "styles").mkdir()
    for n in ("whimsy", "riso"):
        (tmp / ".floreo" / "styles" / f"{n}.md").write_text((ROOT / ".floreo" / "styles" / f"{n}.md").read_text())

    wdir, rdir = tmp / "w-art", tmp / "r-art"
    wdir.mkdir(); rdir.mkdir()
    (wdir / "sketch.svg").write_text(ws.HEADERS["incident"]())
    for i, f in enumerate((ws.d_bird, ws.d_burst, ws.d_curl), 1):
        (wdir / f"d{i}.svg").write_text(f())
    (rdir / "riso-a1.svg").write_text(RISO_A1)
    (rdir / "riso-a2.svg").write_text(RISO_A2)

    def render(style, out, art, typ="incident"):
        r = run("python3", "-I", str(HERE / "render-style-sample.py"), str(tmp / ".floreo" / "styles" / f"{style}.md"),
                str(out), "--type", typ, "--art", str(art))
        assert r.returncode == 0, r.stdout + r.stderr

    good_w, good_r = tmp / "good-w.html", tmp / "good-r.html"
    render("whimsy", good_w, wdir)
    render("riso", good_r, rdir)
    expect("pass", "whimsy document with a generated art region passes", check(good_w))
    expect("pass", "riso document with two ink layers passes", check(good_r))
    base = good_w.read_text()
    base_text = base

    def bad(name, fn, doc=base):
        out = tmp / f"bad-{name}.html"
        new = fn(doc)
        assert new != doc, f"mutation {name} changed nothing"
        out.write_text(new)
        expect("fail", f"art document fails: {name}", check(out))

    def swap_sketch(new_svg):
        """Replace the --sketch value in the art region with a different SVG."""
        sys.path.insert(0, str(HERE))
        import importlib.util
        spec = importlib.util.spec_from_file_location("fa", HERE / "floreo_art.py")
        fa = importlib.util.module_from_spec(spec); spec.loader.exec_module(fa)
        uri = fa.svg_data_uri(new_svg)

        def f(doc):
            head, rest = doc.split("/* floreo:art */", 1)
            rest = re.sub(r"--sketch:url\(\".*?\"\)", lambda m: "--sketch:" + uri, rest, count=1, flags=re.S)
            return head + "/* floreo:art */" + rest
        return f

    VB = "viewBox='0 0 10 10'"
    NSX = "xmlns='http://www.w3.org/2000/svg'"
    bad("onload handler", swap_sketch(f"<svg {NSX} {VB} onload='alert(1)'><path d='M0 0L9 9' stroke='black'/></svg>"))
    bad("script element", swap_sketch(f"<svg {NSX} {VB}><script>alert(1)</script></svg>"))
    bad("foreignObject", swap_sketch(f"<svg {NSX} {VB}><foreignObject><div>x</div></foreignObject></svg>"))
    bad("external image", swap_sketch(f"<svg {NSX} {VB}><image href='https://example.com/x.png'/></svg>"))
    bad("external use", swap_sketch(f"<svg {NSX} {VB}><use href='https://example.com/x.svg#a'/></svg>"))
    bad("entity declaration", swap_sketch(f"<!DOCTYPE svg [<!ENTITY a 'aaaa'>]><svg {NSX} {VB}><path d='M0 0'/></svg>"))
    bad("no viewBox", swap_sketch(f"<svg {NSX}><path d='M0 0L9 9' stroke='black'/></svg>"))
    bad("coloured ink", swap_sketch(f"<svg {NSX} {VB}><path d='M0 0L9 9' stroke='#ff0088'/></svg>"))
    bad("words in a mask", swap_sketch(f"<svg {NSX} {VB}><text x='1' y='5'>hello</text></svg>"))
    bad("style attribute", swap_sketch(f"<svg {NSX} {VB}><path d='M0 0L9 9' style='stroke:red'/></svg>"))
    bad("over budget", swap_sketch(f"<svg {NSX} {VB}><path d='" + "M0 0L9 9" * 1500 + "' stroke='black'/></svg>"))
    def break_quote(doc):
        head, rest = doc.split("/* floreo:art */", 1)
        rest = re.sub(r"(--sketch:url\(\".*?viewBox=)'([^']*)'", lambda m: m.group(1) + '"' + m.group(2) + '"', rest, count=1, flags=re.S)
        return head + "/* floreo:art */" + rest
    bad("double quote inside the url string", break_quote)
    bad("rule outside :root", lambda d: d.replace("/* /floreo:art */", ".hd{display:none}\n/* /floreo:art */", 1))
    bad("raster value", lambda d: d.replace("/* /floreo:art */", ":root{--d9:url(\"data:image/png;base64,AAAA\")}\n/* /floreo:art */", 1))
    bad("meta missing", lambda d: re.sub(r'<meta name="floreo:art"[^>]*>', "", d))
    bad("meta mismatch", lambda d: re.sub(r'(name="floreo:art" content=")[^"]*"', r'\1header"', d, count=1))
    bad("fixed slot overridden", lambda d: d.replace("/* /floreo:art */", ":root{--squig:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 4 4'%3E%3Cpath d='M0 0L3 3' stroke='black'/%3E%3C/svg%3E\")}\n/* /floreo:art */", 1))
    bad("unknown slot variable", lambda d: d.replace("/* /floreo:art */", ":root{--evil:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 4 4'%3E%3Cpath d='M0 0L3 3' stroke='black'/%3E%3C/svg%3E\")}\n/* /floreo:art */", 1))
    bad("art before style region", lambda d: re.sub(r"(/\* floreo:style \*/)", "/* floreo:art */:root{--sketch:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 4 4'%3E%3Cpath d='M0 0L3 3' stroke='black'/%3E%3C/svg%3E\")}/* /floreo:art */\n\\1", d, count=1))
    bad("duplicate markers", lambda d: d.replace("/* floreo:art */", "/* floreo:art */\n/* floreo:art */", 1))

    # inline figures are scanned in every document, styled or not
    plain = tmp / "plain.html"
    run("python3", "-I", str(HERE / "render-style-sample.py"), "--plain", str(plain))
    ptext = plain.read_text()
    expect("pass", "plain sample passes the figure scan", check(plain))
    fig_bad = {
        "figure onload": "<svg viewBox='0 0 4 4' role='img' aria-labelledby='a b' onload='x()'><title id='a'>t</title><desc id='b'>d</desc></svg>",
        "figure script": "<svg viewBox='0 0 4 4' role='img' aria-labelledby='a b'><title id='a'>t</title><desc id='b'>d</desc><script>x()</script></svg>",
        "figure external href": "<svg viewBox='0 0 4 4' role='img' aria-labelledby='a b'><title id='a'>t</title><desc id='b'>d</desc><image href='https://example.com/p.png' width='4' height='4'/></svg>",
        "figure javascript link": "<svg viewBox='0 0 4 4' role='img' aria-labelledby='a b'><title id='a'>t</title><desc id='b'>d</desc><a href='javascript:x()'><path d='M0 0'/></a></svg>",
    }
    for name, svg in fig_bad.items():
        out = tmp / f"{name.replace(' ', '-')}.html"
        out.write_text(ptext.replace("</main>", "<figure class=\"fig\">" + svg + "</figure></main>", 1))
        expect("fail", f"document fails: inline {name}", check(out))

# refresh-css must keep the art region (and the style region) as they were
with tempfile.TemporaryDirectory() as t:
    d = Path(t)
    (d / "a.html").write_text(re.sub(r"\.pg\{max-width:100%\}main\{display:block\}", ".pg{max-width:99%}main{display:block}", base_text))
    r = run("bash", str(HERE / "migrate-floreo.sh"), "refresh-css", str(d))
    after = (d / "a.html").read_text()
    pick = lambda txt, n: re.search(rf"/\* floreo:{n} \*/.*?/\* /floreo:{n} \*/", txt, re.S).group(0)
    same = pick(after, "art") == pick(base_text, "art") and pick(after, "style") == pick(base_text, "style")
    expect("pass", "refresh-css keeps the art and style regions", 0 if r.returncode == 0 and same and ".pg{max-width:99%}" not in after else 1)

sys.exit(fails)
