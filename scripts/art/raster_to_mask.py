#!/usr/bin/env python3
"""Turn a model's ink-on-paper image into a one-colour alpha mask for a Floreo style slot.

  python3 scripts/art/raster_to_mask.py in.png out.webp [--width 450] [--levels 4]
                                         [--invert] [--format webp|png] [--floor 0.12]

Needs Pillow (the checkers do not; only this helper does). The result is black
RGB with only the alpha channel varying, so the style's CSS mask paints it in a
token colour in light, dark and print. Steps: composite onto white, grayscale,
drop the paper tone, quantise the ink to a few alpha levels, resize, write a
fresh file with no metadata (prompts and EXIF in a model's file never reach it).

Exit codes: 0 ok, 2 the image cannot be used (too little contrast, or mostly ink,
which usually means light ink on a dark ground: try --invert), 1 usage error.
"""
import argparse
import sys
from pathlib import Path

MAX_SIDE = 600


def to_mask(im, width=450, levels=4, invert=False, floor=0.12):
    from PIL import Image

    im = im.convert("RGBA")
    white = Image.new("RGBA", im.size, (255, 255, 255, 255))
    gray = Image.alpha_composite(white, im).convert("L")
    # size first, so quantising happens on the pixels that ship
    w, h = gray.size
    scale = min(1.0, width / w, MAX_SIDE / h)
    if scale < 1.0:
        gray = gray.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.LANCZOS)
    hist = gray.histogram()
    n = gray.width * gray.height

    def pct(q):  # tone below which a fraction q of the pixels fall
        run = 0
        for tone, count in enumerate(hist):
            run += count
            if run > q * n:
                return tone
        return 255

    lo, hi = pct(0.02), pct(0.90)
    if invert:  # light ink on a dark ground: the ground is the low tone
        lo, hi = pct(0.10), pct(0.98)
    if hi - lo < 40:
        raise ValueError(f"too little contrast between ink and paper ({lo} to {hi} of 255)")
    span = hi - lo

    def cov(v):
        c = (v - lo) / span if invert else (hi - v) / span
        c = min(1.0, max(0.0, c))
        if c < floor:
            return 0.0
        c = (c - floor) / (1.0 - floor)
        return round(c * (levels - 1)) / (levels - 1)

    table = [round(cov(v) * 255) for v in range(256)]
    alpha = gray.point(table)
    inked = 1 - alpha.histogram()[0] / n
    if inked > 0.6:
        raise ValueError(f"{inked:.0%} of the image is ink; light ink on a dark ground? try --invert")
    out = Image.new("RGBA", alpha.size, (0, 0, 0, 0))
    out.putalpha(alpha)
    return out, inked


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--width", type=int, default=450)
    ap.add_argument("--levels", type=int, default=4)
    ap.add_argument("--invert", action="store_true")
    ap.add_argument("--format", choices=("webp", "png"), default=None)
    ap.add_argument("--floor", type=float, default=0.12)
    a = ap.parse_args(argv[1:])
    if not 2 <= a.levels <= 16 or not 16 <= a.width <= MAX_SIDE:
        print("levels must be 2 to 16 and width 16 to %d" % MAX_SIDE, file=sys.stderr)
        return 1
    try:
        from PIL import Image
    except ImportError:
        print("Pillow is required for this helper (pip install pillow)", file=sys.stderr)
        return 1
    fmt = a.format or ("png" if a.dst.lower().endswith(".png") else "webp")
    try:
        mask, inked = to_mask(Image.open(a.src), a.width, a.levels, a.invert, a.floor)
    except ValueError as e:
        print(f"cannot use {a.src}: {e}", file=sys.stderr)
        return 2
    if fmt == "webp":
        mask.save(a.dst, "WEBP", lossless=True, quality=100, method=6, exact=True)
    else:
        from PIL import Image as _I
        _I.merge("LA", (_I.new("L", mask.size, 0), mask.getchannel("A"))).save(a.dst, "PNG", optimize=True)
    size = Path(a.dst).stat().st_size
    print(f"{a.dst}: {mask.width}x{mask.height} {fmt} {size} B ({inked:.0%} ink, {a.levels} levels)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
