"""Tiny rough.js-style sketch generator: jittered, double-stroked, hatched pen lines.
Everything returns SVG path data strings (compact, integer-ish coordinates)."""
import math
import random

class Pen:
    def __init__(self, seed=1, wob=1.3):
        self.r = random.Random(seed)
        self.wob = wob
        self.paths = []   # stroked
        self.fills = []   # filled (solid ink)

    # ---- helpers
    def j(self, v, k=1.0):
        return v + self.r.uniform(-1, 1) * self.wob * k

    def f(self, n):
        s = f"{n:.0f}" if abs(n - round(n)) < 0.25 else f"{n:.1f}"
        return s

    def pt(self, p, k=1.0):
        return (self.j(p[0], k), self.j(p[1], k))

    # ---- primitives
    def line(self, a, b, double=True):
        for d in range(2 if double else 1):
            L = math.dist(a, b)
            ext = 0 if d == 0 else self.r.uniform(1, 3)
            ux, uy = ((b[0] - a[0]) / L, (b[1] - a[1]) / L) if L else (0, 0)
            p0 = self.pt((a[0] - ux * ext, a[1] - uy * ext))
            p1 = self.pt((b[0] + ux * ext, b[1] + uy * ext))
            bow = self.r.uniform(-1, 1) * min(L * 0.04, 3.2)
            cx = (p0[0] + p1[0]) / 2 - uy * bow
            cy = (p0[1] + p1[1]) / 2 + ux * bow
            self.paths.append(f"M{self.f(p0[0])} {self.f(p0[1])}Q{self.f(cx)} {self.f(cy)} {self.f(p1[0])} {self.f(p1[1])}")

    def poly(self, pts, closed=False, double=True, k=1.0):
        pts = list(pts) + ([pts[0]] if closed else [])
        for a, b in zip(pts, pts[1:]):
            self.line(a, b, double=double)

    def curve(self, pts, closed=False, double=True):
        """Smooth stroke through points (Catmull-Rom -> cubic)."""
        for d in range(2 if double else 1):
            P = [self.pt(p, 0.8) for p in pts]
            if closed:
                P = P + P[:3]
                start = 0
            n = len(P)
            segs = [f"M{self.f(P[0][0])} {self.f(P[0][1])}"]
            for i in range(n - 1):
                p0 = P[i - 1] if i > 0 else P[0]
                p1, p2 = P[i], P[i + 1]
                p3 = P[i + 2] if i + 2 < n else P[-1]
                c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
                c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
                segs.append(f"C{self.f(c1[0])} {self.f(c1[1])} {self.f(c2[0])} {self.f(c2[1])} {self.f(p2[0])} {self.f(p2[1])}")
            self.paths.append("".join(segs))

    def ellipse(self, cx, cy, rx, ry, n=10, double=True, a0=None, sweep=1.0):
        for d in range(2 if double else 1):
            a = (a0 if a0 is not None else self.r.uniform(0, 6.28)) + d * 0.9
            pts = []
            steps = n + (2 if sweep >= 1 else 0)
            for i in range(steps + 1):
                t = a + i * (6.283 * sweep) / n
                k = 1 + self.r.uniform(-0.05, 0.05)
                pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
            save = self.paths
            self.paths = []
            self.curve(pts, double=False)
            save.extend(self.paths)
            self.paths = save

    def rect(self, x, y, w, h, tilt=0, double=True):
        c = [(x, y), (x + w, y + tilt), (x + w, y + h + tilt), (x, y + h)]
        self.poly(c, closed=True, double=double)

    def hatch(self, poly, angle=45, gap=7, k=0.7):
        """Hatch lines clipped to a convex polygon."""
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        R = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 2
        d = -R
        while d <= R:
            # line direction (ca,sa), offset d along normal
            ox, oy = cx - sa * d, cy + ca * d
            seg = self._clip((ox - ca * R, oy - sa * R), (ox + ca * R, oy + sa * R), poly)
            if seg:
                self.line(seg[0], seg[1], double=False)
            d += gap * self.r.uniform(0.85, 1.15)

    def _clip(self, a, b, poly):
        t0, t1 = 0.0, 1.0
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = len(poly)
        # ensure CCW
        area = sum(poly[i][0] * poly[(i + 1) % n][1] - poly[(i + 1) % n][0] * poly[i][1] for i in range(n))
        sgn = 1 if area > 0 else -1
        for i in range(n):
            p, q = poly[i], poly[(i + 1) % n]
            ex, ey = q[0] - p[0], q[1] - p[1]
            nx, ny = -ey * sgn, ex * sgn   # inward normal for CCW
            denom = nx * dx + ny * dy
            num = nx * (a[0] - p[0]) + ny * (a[1] - p[1])
            if abs(denom) < 1e-9:
                if num < 0:
                    return None
                continue
            t = -num / denom
            if denom > 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return None
        return ((a[0] + dx * t0, a[1] + dy * t0), (a[0] + dx * t1, a[1] + dy * t1))

    def ell_poly(self, cx, cy, rx, ry, n=16, frac=(0, 1)):
        return [(cx + rx * math.cos(6.283 * (frac[0] + (frac[1] - frac[0]) * i / n)),
                 cy + ry * math.sin(6.283 * (frac[0] + (frac[1] - frac[0]) * i / n))) for i in range(n + 1)]

    def dot(self, x, y, r=2.6):
        pts = [(x + r * math.cos(t) * (1 + self.r.uniform(-.1, .1)), y + r * math.sin(t) * (1 + self.r.uniform(-.1, .1))) for t in [i * 6.283 / 6 for i in range(6)]]
        self.fills.append("M" + "L".join(f"{self.f(a)} {self.f(b)}" for a, b in pts) + "Z")

    def wave(self, x, y, length, amp=4, waves=3, vertical=False):
        pts = []
        steps = waves * 4
        for i in range(steps + 1):
            t = i / steps
            off = math.sin(t * waves * 6.283) * amp
            pts.append((x + off, y + t * length) if vertical else (x + t * length, y + off))
        self.curve(pts, double=False)

    # ---- output
    def svg(self, w, h, sw=2.6):
        body = f"<path d='{''.join(self.paths)}'/>" if self.paths else ""
        fill = f"<path fill='black' stroke='none' d='{''.join(self.fills)}'/>" if self.fills else ""
        return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}'>"
                f"<g fill='none' stroke='black' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'>{body}</g>{fill}</svg>")


def data_uri(svg):
    s = svg.replace("<", "%3C").replace(">", "%3E").replace("#", "%23").replace('"', "'")
    return 'url("data:image/svg+xml,' + s + '")'
