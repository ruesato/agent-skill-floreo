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

    # ---- raster masks ----
    import base64, struct, zlib
    FIX = HERE / "fixtures" / "art"
    webp = (FIX / "mask-450.webp").read_bytes()
    png = (FIX / "mask-450.png").read_bytes()

    def b64uri(data, kind):
        return 'url("data:image/%s;base64,%s")' % (kind, base64.b64encode(data).decode("ascii"))

    def set_art(var, uri):
        """Replace (or add) one value inside the art region of the good whimsy document."""
        def f(doc):
            head, rest = doc.split("/* floreo:art */", 1)
            body, tail = rest.split("/* /floreo:art */", 1)
            if re.search(re.escape(var) + r":url\(\".*?\"\)", body, re.S):
                body = re.sub(re.escape(var) + r":url\(\".*?\"\)", lambda m: var + ":" + uri, body, count=1, flags=re.S)
            else:
                body = body.replace("}", ";" + var + ":" + uri + "}", 1)
            return head + "/* floreo:art */" + body + "/* /floreo:art */" + tail
        return f

    def riff(chunks):
        body = b"WEBP" + b"".join(c + struct.pack("<I", len(d)) + d + (b"\0" if len(d) & 1 else b"") for c, d in chunks)
        return b"RIFF" + struct.pack("<I", len(body)) + body

    def webp_chunks(data):
        out, pos = [], 12
        while pos + 8 <= len(data):
            n = struct.unpack("<I", data[pos + 4:pos + 8])[0]
            out.append((data[pos:pos + 4], data[pos + 8:pos + 8 + n]))
            pos += 8 + n + (n & 1)
        return out

    def png_chunks(data):
        out, pos = [], 8
        while pos + 12 <= len(data):
            n = struct.unpack(">I", data[pos:pos + 4])[0]
            out.append((data[pos + 4:pos + 8], data[pos + 8:pos + 8 + n]))
            pos += 12 + n
        return out

    def png_build(chunks):
        return b"\x89PNG\r\n\x1a\n" + b"".join(struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)) for t, d in chunks)

    # good: a WebP header over the svg doodles, a compact session-close raster header, and a two-layer WebP Riso header
    wgood = tmp / "good-w-raster.html"
    wgood.write_text(set_art("--sketch", b64uri(webp, "webp"))(base))
    expect("pass", "whimsy document with a WebP header mask passes", check(wgood))
    wsc_dir = tmp / "w-art-sc"; wsc_dir.mkdir()
    (wsc_dir / "sketch.webp").write_bytes(webp)
    wsc = tmp / "good-w-session-close-raster.html"
    r = run("python3", "-I", str(HERE / "render-style-sample.py"), str(tmp / ".floreo" / "styles" / "whimsy.md"),
            str(wsc), "--type", "session-close", "--art", str(wsc_dir))
    assert r.returncode == 0, r.stderr + r.stdout
    expect("pass", "whimsy session-close with a WebP header mask passes compact region budget", check(wsc))
    expect("pass", "render-style-sample records ART: header=raster for raster slots", 0 if "ART: header=raster" in wsc.read_text() else 1)
    rdir2 = tmp / "r-art-raster"; rdir2.mkdir()
    webp400 = (FIX / "mask-400-2.webp").read_bytes()
    (rdir2 / "riso-a1.webp").write_bytes(webp400); (rdir2 / "riso-a2.webp").write_bytes(webp400)
    render("riso", tmp / "good-r-raster.html", rdir2)
    expect("pass", "riso document with two WebP ink layers passes", check(tmp / "good-r-raster.html"))

    vp8l = [(c, d) for c, d in webp_chunks(webp) if c == b"VP8L"][0][1]
    noalpha = bytearray(vp8l); noalpha[4] &= ~0x10
    widebits = bytearray(vp8l); w = int.from_bytes(widebits[1:5], "little"); w = (w & ~0x3FFF) | 999; widebits[1:5] = w.to_bytes(4, "little")
    bad_webps = {
        "WebP with an EXIF chunk": riff(webp_chunks(webp) + [(b"EXIF", b"prompt: a secret")]),
        "WebP with an XMP chunk": riff(webp_chunks(webp) + [(b"XMP ", b"<x/>")]),
        "animated WebP": riff([(b"VP8X", bytes([0x02, 0, 0, 0]) + (449).to_bytes(3, "little") + (359).to_bytes(3, "little")), (b"ANIM", b"\0" * 6), (b"VP8L", vp8l)]),
        "WebP without alpha": riff([(b"VP8L", bytes(noalpha))]),
        "WebP wider than 600 px": riff([(b"VP8L", bytes(widebits))]),
        "truncated WebP": webp[:-40],
        "not an image": b"GIF89a" + b"\0" * 50,
    }
    for name, data in bad_webps.items():
        out = tmp / f"bad-{name.replace(' ', '-')}.html"
        out.write_text(set_art("--sketch", b64uri(data, "webp"))(base))
        expect("fail", f"art document fails: {name}", check(out))
    out = tmp / "bad-png-in-webp-style.html"
    out.write_text(set_art("--sketch", b64uri(png, "png"))(base))
    expect("fail", "art document fails: PNG where the brief asks for WebP", check(out))
    out = tmp / "bad-raster-over-slot-budget.html"
    out.write_text(set_art("--d1", b64uri(webp, "webp"))(base))
    expect("fail", "art document fails: raster over the doodle slot budget", check(out))
    out = tmp / "bad-bad-base64.html"
    out.write_text(set_art("--sketch", 'url("data:image/webp;base64,@@@@")')(base))
    expect("fail", "art document fails: invalid base64", check(out))
    out = tmp / "bad-riso-png.html"
    (rdir2 / "riso-a1.png").write_bytes(png); (rdir2 / "riso-a1.webp").unlink()
    render("riso", out, rdir2)
    expect("fail", "riso document fails: PNG layer where the brief asks for WebP", check(out))

    # check_raster directly, for PNG (the shipped styles ask for WebP)
    import importlib.util
    spec = importlib.util.spec_from_file_location("fa2", HERE / "floreo_art.py")
    fa2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(fa2)
    unit = lambda data: len(fa2.check_raster(data, 8192)[0])
    pc = png_chunks(png)
    expect("pass", "check_raster accepts the PNG mask", 0 if unit(png) == 0 else 1)
    expect("pass", "check_raster accepts the WebP mask", 0 if unit(webp) == 0 else 1)
    expect("fail", "check_raster refuses a PNG with a tEXt chunk", unit(png_build(pc[:1] + [(b"tEXt", b"prompt\0a secret")] + pc[1:])))
    expect("fail", "check_raster refuses a PNG with an eXIf chunk", unit(png_build(pc[:1] + [(b"eXIf", b"MM")] + pc[1:])))
    ihdr = bytearray(pc[0][1]); ihdr[9] = 2
    expect("fail", "check_raster refuses a PNG without alpha", unit(png_build([(b"IHDR", bytes(ihdr))] + pc[1:])))
    expect("fail", "check_raster refuses data after IEND", unit(png + b"extra"))
    corrupt = bytearray(png); corrupt[40] ^= 0xFF
    expect("fail", "check_raster refuses a PNG that fails its checksum", unit(bytes(corrupt)))
    expect("fail", "check_raster refuses a file over the byte cap", len(fa2.check_raster(webp, 1000)[0]))

    # ---- the conversion helper (needs Pillow; skipped, not failed, without it) ----
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("skip  conversion helper tests (Pillow is not installed)")
    else:
        import random
        random.seed(3)

        def model_image(path, ink=(20, 20, 30), paper=(244, 238, 226), invert=False, fill=False, contrast=1.0):
            im = Image.new("RGB", (800, 640), ink if invert else paper)
            noise = Image.effect_noise((800, 640), 12).convert("RGB")
            im = Image.blend(im, noise, 0.06)
            d = ImageDraw.Draw(im)
            col = paper if invert else tuple(int(paper[i] - (paper[i] - ink[i]) * contrast) for i in range(3))
            if fill:
                d.rectangle((0, 0, 800, 640), fill=col)
            else:
                d.ellipse((200, 160, 600, 480), outline=col, width=14)
                d.line((260, 300, 540, 300), fill=col, width=12)
            im.save(path)

        helper = HERE / "art" / "raster_to_mask.py"

        def convert(src, dst, *extra):
            return subprocess.run(["python3", "-I", str(helper), str(src), str(dst), *extra], capture_output=True, text=True)

        src = tmp / "model.png"; model_image(src)
        out = tmp / "mask.webp"
        r = convert(src, out)
        expect("pass", "helper converts an ink-on-paper image to a WebP mask", r.returncode)
        data = out.read_bytes()
        expect("pass", "helper output passes check_raster", 0 if unit(data) == 0 else 1)
        im = Image.open(out)
        alphas = {i for i, c in enumerate(im.getchannel("A").histogram()) if c}
        expect("pass", "helper output uses only four alpha levels", 0 if alphas <= {0, 85, 170, 255} and len(alphas) > 1 else 1)
        raw = im.tobytes()
        expect("pass", "helper output is one ink (black wherever there is alpha)", 0 if all(raw[i:i + 3] == b"\0\0\0" for i in range(0, len(raw), 4) if raw[i + 3]) else 1)
        expect("pass", "helper drops the paper (most pixels transparent)", 0 if im.getchannel("A").histogram()[0] > 0.8 * im.width * im.height else 1)
        expect("pass", "helper output is at most 450 px wide and under 6 KB", 0 if im.width <= 450 and len(data) < 6144 else 1)
        tagged = tmp / "tagged.png"
        pnginfo = __import__("PIL.PngImagePlugin", fromlist=["PngInfo"]).PngInfo(); pnginfo.add_text("prompt", "a secret prompt")
        Image.open(src).save(tagged, pnginfo=pnginfo)
        convert(tagged, tmp / "tagged-mask.png")
        expect("pass", "helper strips text metadata from the input", 0 if b"secret" not in (tmp / "tagged-mask.png").read_bytes() and unit((tmp / "tagged-mask.png").read_bytes()) == 0 else 1)
        inv = tmp / "inv.png"; model_image(inv, invert=True)
        expect("fail", "helper refuses light ink on a dark ground without --invert", convert(inv, tmp / "inv.webp").returncode)
        expect("pass", "helper accepts light ink on a dark ground with --invert", convert(inv, tmp / "inv2.webp", "--invert").returncode)
        low = tmp / "low.png"; model_image(low, contrast=0.08)
        expect("fail", "helper refuses an image with too little contrast", convert(low, tmp / "low.webp").returncode)
        e2e = tmp / "e2e"; e2e.mkdir(); (e2e / "sketch.webp").write_bytes(data)
        render("whimsy", tmp / "e2e.html", e2e)
        expect("pass", "a helper-made mask in a whimsy document passes the checks", check(tmp / "e2e.html"))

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
