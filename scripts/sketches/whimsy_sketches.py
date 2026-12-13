"""Hand-placed shapes, jittered by rough.py into pen sketches for the whimsy style.

Run scripts/sketches/build_whimsy.py to write them into .floreo/styles/whimsy.md."""
import math

from rough import Pen

W, H = 300, 240


def report():
    p = Pen(seed=11)
    # books stack
    p.rect(62, 196, 176, 30, tilt=-1)
    p.line((78, 196), (78, 226)); p.line((222, 196), (222, 226))
    p.line((96, 205), (204, 205), double=False); p.line((96, 217), (190, 217), double=False)
    p.rect(78, 166, 146, 30, tilt=2)
    p.hatch([(78, 166), (224, 168), (224, 198), (78, 196)], angle=60, gap=7)
    p.rect(70, 138, 160, 28, tilt=-2)
    p.line((92, 138), (92, 166)); p.line((208, 136), (208, 164))
    # bird (long legs, glasses)
    p.line((138, 112), (136, 138)); p.line((160, 112), (162, 136))
    p.line((136, 138), (124, 142)); p.line((136, 138), (130, 146)); p.line((162, 136), (174, 140)); p.line((162, 136), (168, 145))
    p.ellipse(150, 84, 28, 32)
    p.curve([(132, 80), (148, 96), (164, 84)], double=False)           # wing
    p.line((124, 70), (98, 56)); p.line((122, 82), (94, 78)); p.line((124, 94), (100, 100))  # tail
    p.ellipse(172, 42, 14, 15)
    p.poly([(184, 38), (212, 46), (184, 50)], closed=True, double=False)
    p.ellipse(176, 40, 7, 7, n=8, double=False)
    p.dot(177, 41, 2.2)
    p.line((163, 40), (152, 36), double=False)
    p.line((176, 28), (172, 18)); p.line((170, 29), (164, 20))             # feathers
    return p.svg(W, H)

def incident():
    p = Pen(seed=23)
    p.ellipse(150, 142, 66, 50)
    p.hatch(p.ell_poly(150, 142, 66, 50, frac=(0.25, 0.6)), angle=50, gap=7)
    p.ellipse(150, 94, 30, 9)
    p.ellipse(150, 80, 6, 6, n=8, double=False)
    # spout
    p.curve([(206, 124), (230, 112), (250, 92)])
    p.curve([(212, 148), (240, 128), (260, 100)])
    p.line((250, 92), (260, 100))
    # handle
    p.curve([(92, 116), (50, 112), (46, 146), (90, 168)])
    p.curve([(96, 126), (66, 126), (64, 144), (94, 158)], double=False)
    # face
    p.dot(130, 132, 3); p.dot(166, 132, 3)
    p.curve([(130, 158), (140, 150), (150, 158), (160, 150), (170, 158)], double=False)
    p.line((124, 120), (136, 124), double=False); p.line((172, 124), (160, 120), double=False)
    # steam
    for x, y in [(126, 70), (150, 60), (174, 70)]:
        p.wave(x, y - 34, 40, amp=5, waves=2, vertical=True)
    # drips
    for x, y in [(262, 112), (268, 140), (258, 166)]:
        p.ellipse(x, y, 4, 7, n=6, double=False)
    p.dot(262, 112, 2); p.dot(268, 140, 2)
    # puddle
    p.curve([(70, 206), (110, 214), (150, 208), (200, 216), (250, 208)], double=False)
    p.curve([(96, 222), (140, 226), (190, 222)], double=False)
    return p.svg(W, H)

def plan():
    p = Pen(seed=31)
    # road
    p.curve([(86, 228), (112, 190), (150, 168), (146, 138), (150, 112)])
    p.curve([(214, 228), (190, 196), (168, 176), (166, 142), (156, 112)])
    for pts in [((150, 214), (152, 202)), ((152, 186), (154, 178)), ((152, 160), (152, 154)), ((151, 140), (151, 134))]:
        p.line(*pts, double=False)
    # hills
    p.curve([(20, 112), (60, 92), (100, 104), (150, 112)], double=False)
    p.curve([(156, 112), (200, 90), (250, 98), (290, 112)], double=False)
    # sun
    p.ellipse(70, 70, 18, 18, n=8, sweep=1)
    for a in range(0, 360, 45):
        r = math.radians(a)
        p.line((70 + 24 * math.cos(r), 70 + 24 * math.sin(r)), (70 + 34 * math.cos(r), 70 + 34 * math.sin(r)), double=False)
    # signpost
    p.line((238, 54), (240, 200))
    p.poly([(240, 62), (280, 62), (290, 72), (280, 82), (240, 82)], closed=True)
    p.poly([(238, 92), (190, 92), (180, 102), (190, 112), (238, 112)], closed=True)
    p.line((250, 72), (272, 72), double=False); p.line((196, 102), (226, 102), double=False)
    p.line((226, 200), (254, 202))
    # flag on hill
    p.line((120, 108), (118, 82)); p.poly([(118, 82), (140, 88), (118, 94)], closed=True, double=False)
    return p.svg(W, H)

def retro():
    p = Pen(seed=47)
    # shell spiral
    pts = []
    for i in range(0, 30):
        t = i / 29
        a = t * 3.6 * 6.283
        r = 6 + t * 50
        pts.append((124 + r * math.cos(a), 118 + r * math.sin(a) * 0.95))
    p.curve(pts, double=False)
    p.ellipse(124, 118, 56, 54, n=10)
    # body
    p.curve([(40, 196), (110, 190), (190, 192), (236, 186), (262, 168), (262, 146)])
    p.curve([(60, 176), (110, 172), (170, 174), (206, 166), (236, 150)], double=False)
    p.curve([(262, 146), (250, 140), (238, 150)], double=False)
    # head + looking-back eye stalks
    p.curve([(252, 150), (250, 118), (224, 100), (198, 108)], double=False)
    p.curve([(264, 150), (270, 112), (240, 84), (204, 90)], double=False)
    p.ellipse(192, 108, 8, 8, n=8, double=False); p.dot(190, 110, 2.6)
    p.ellipse(198, 90, 7, 7, n=8, double=False); p.dot(196, 92, 2.4)
    # smile
    p.curve([(258, 168), (264, 172), (270, 166)], double=False)
    # trail and footprints
    p.wave(10, 206, 120, amp=3, waves=5)
    for x in (20, 46, 72):
        p.ellipse(x, 224, 3, 2, n=6, double=False)
    # little question dots
    p.dot(160, 66, 2.5); p.dot(172, 56, 3); p.dot(186, 44, 3.6)
    return p.svg(W, H)

def adr():
    p = Pen(seed=59)
    # forked path
    p.curve([(150, 232), (150, 190), (146, 160)])
    p.curve([(166, 232), (168, 192), (170, 160)])
    p.curve([(146, 160), (120, 130), (84, 118), (48, 122)])
    p.curve([(170, 160), (196, 130), (232, 114), (270, 118)])
    p.curve([(138, 150), (126, 122), (140, 96)], double=False)
    # signpost
    p.line((156, 160), (158, 60))
    p.poly([(158, 62), (214, 54), (226, 64), (214, 76), (158, 76)], closed=True)
    p.poly([(156, 86), (104, 84), (92, 94), (104, 104), (156, 106)], closed=True)
    p.line((172, 66), (204, 64), double=False); p.line((112, 94), (144, 95), double=False)
    # person
    p.ellipse(60, 70, 14, 15)
    p.curve([(46, 70), (40, 62)], double=False)
    p.poly([(74, 68), (88, 74), (74, 78)], closed=True, double=False)       # big nose
    p.dot(66, 66, 2.2)
    p.line((60, 85), (60, 130))
    p.line((60, 130), (46, 160)); p.line((60, 130), (76, 160))
    p.curve([(60, 98), (80, 96), (76, 78)])                                  # hand on head
    p.line((60, 100), (42, 118))
    # question mark
    p.curve([(24, 32), (32, 18), (50, 20), (48, 34), (36, 40), (36, 48)])
    p.dot(36, 58, 3)
    return p.svg(W, H)

def close():
    p = Pen(seed=71)
    # crescent: outer arc and inner arc
    p.curve([(176, 44), (124, 62), (100, 118), (124, 174), (182, 196), (230, 178)])
    p.curve([(176, 44), (150, 80), (148, 128), (170, 164), (200, 178), (230, 178)])
    # hatch inside the crescent body (left strip)
    p.hatch([(112, 96), (146, 88), (150, 164), (122, 164)], angle=65, gap=8)
    # face on the crescent
    p.curve([(112, 118), (122, 124), (132, 118)], double=False)
    p.poly([(106, 132), (96, 150), (112, 150)], double=False)
    p.curve([(110, 166), (122, 172), (134, 166)], double=False)
    # nightcap
    p.curve([(138, 58), (170, 34), (214, 24), (236, 58)])
    p.curve([(150, 62), (190, 44), (232, 62)], double=False)
    p.line((136, 60), (240, 66), double=False)
    p.ellipse(238, 74, 9, 9, n=8)
    # stars and zzz
    for x, y, s_ in [(54, 50, 9), (84, 20, 6), (250, 120, 8), (62, 196, 7)]:
        p.line((x - s_, y), (x + s_, y), double=False); p.line((x, y - s_), (x, y + s_), double=False)
    for x, y, s_ in [(262, 150, 12), (276, 118, 18)]:
        p.poly([(x - s_ / 2, y - s_ / 2), (x + s_ / 2, y - s_ / 2), (x - s_ / 2, y + s_ / 2), (x + s_ / 2, y + s_ / 2)], double=False)
    return p.svg(W, H)

# ---- small section doodles (60x48)
def d_bird():
    p = Pen(seed=5, wob=0.8)
    p.curve([(6, 26), (18, 12), (30, 24)], double=False)
    p.curve([(30, 24), (42, 10), (56, 22)], double=False)
    p.dot(30, 25, 2)
    return p.svg(60, 40, sw=3)

def d_burst():
    p = Pen(seed=6, wob=0.8)
    for a in range(0, 360, 40):
        r = math.radians(a)
        p.line((30 + 6 * math.cos(r), 24 + 6 * math.sin(r)), (30 + 20 * math.cos(r), 24 + 20 * math.sin(r)), double=False)
    return p.svg(60, 48, sw=3)

def d_curl():
    p = Pen(seed=7, wob=0.8)
    pts = []
    for i in range(0, 24):
        t = i / 23
        a = t * 2.4 * 6.283
        r = 2 + t * 18
        pts.append((30 + r * math.cos(a), 24 + r * math.sin(a)))
    p.curve(pts, double=False)
    p.dot(52, 40, 2.4); p.dot(8, 8, 2.4)
    return p.svg(60, 48, sw=3)


def brief():
    p = Pen(seed=83)
    p.rect(108, 40, 84, 58, tilt=-1)
    p.line((150, 40), (150, 22)); p.ellipse(150, 16, 6, 6, n=7, double=False)
    p.ellipse(130, 68, 9, 9, n=8); p.ellipse(170, 68, 9, 9, n=8)
    p.dot(132, 70, 3); p.dot(172, 70, 3)
    p.poly([(130, 86), (138, 80), (146, 88), (154, 80), (162, 88), (170, 82)], double=False)
    p.rect(98, 108, 104, 72, tilt=1)
    p.hatch([(98, 108), (130, 108), (130, 180), (98, 181)], angle=55, gap=7)
    p.rect(116, 126, 30, 20, double=False)
    p.dot(160, 130, 3); p.dot(176, 130, 3)
    p.line((98, 122), (66, 154)); p.ellipse(62, 160, 8, 8, n=7, double=False)
    p.line((202, 124), (232, 142))
    p.rect(224, 120, 52, 72, tilt=2)
    p.ellipse(250, 120, 10, 5, n=6, double=False)
    for y in (140, 154, 168, 182):
        p.line((234, y), (268, y + 1), double=False)
    p.line((124, 180), (124, 214)); p.line((176, 180), (176, 214))
    p.line((124, 214), (106, 214)); p.line((176, 214), (194, 214))
    return p.svg(W, H)

def api():
    p = Pen(seed=91)
    for cx, top in ((72, 104), (232, 84)):
        p.ellipse(cx, top, 32, 9)
        p.line((cx - 32, top), (cx - 32, top + 58)); p.line((cx + 32, top), (cx + 32, top + 58))
        p.curve([(cx - 32, top + 58), (cx, top + 70), (cx + 32, top + 58)])
        p.hatch([(cx - 32, top), (cx - 16, top + 4), (cx - 16, top + 64), (cx - 32, top + 58)], angle=70, gap=6)
        p.dot(cx, top, 2.4)
    p.curve([(104, 108), (130, 150), (170, 160), (200, 118)])
    p.curve([(106, 112), (130, 154), (172, 164), (200, 122)], double=False)
    for r in (10, 20, 30):
        p.curve([(34 - r * 0.4, 124 - r * 0.8), (24 - r * 0.8, 124), (34 - r * 0.4, 124 + r * 0.8)], double=False)
    for r in (10, 20):
        p.curve([(270 + r * 0.4, 104 - r * 0.8), (280 + r * 0.8, 104), (270 + r * 0.4, 104 + r * 0.8)], double=False)
    p.ellipse(150, 196, 5, 4, n=6, double=False); p.ellipse(168, 206, 4, 3, n=6, double=False)
    return p.svg(W, H)

def onboarding():
    p = Pen(seed=97)
    p.rect(96, 44, 108, 156, tilt=1)
    p.rect(110, 60, 80, 56, double=False)
    p.rect(110, 128, 80, 58, double=False)
    p.hatch([(110, 128), (190, 128), (190, 186), (110, 186)], angle=75, gap=9)
    p.ellipse(180, 124, 6, 6, n=7)
    p.rect(78, 204, 144, 22, tilt=2)
    p.poly([(94, 214), (106, 210), (118, 216), (130, 210), (142, 216), (154, 210), (166, 216), (178, 210), (190, 216), (204, 212)], double=False)
    for x in range(86, 220, 12):
        p.line((x, 226), (x - 1, 234), double=False)
    # plant
    p.poly([(36, 176), (74, 176), (68, 206), (42, 206)], closed=True)
    p.curve([(55, 176), (52, 140), (40, 118)], double=False)
    p.curve([(55, 176), (60, 138), (72, 122)], double=False)
    p.ellipse(38, 112, 10, 16, n=8, double=False); p.ellipse(75, 116, 10, 16, n=8, double=False)
    # key
    p.ellipse(244, 70, 12, 12, n=8); p.dot(244, 70, 2.4)
    p.line((254, 78), (276, 112))
    p.line((268, 100), (276, 96), double=False); p.line((274, 108), (282, 104), double=False)
    return p.svg(W, H)

def default():
    p = Pen(seed=103)
    p.line((140, 236), (144, 124)); p.line((166, 236), (160, 124))
    p.hatch([(140, 236), (153, 236), (152, 126), (144, 126)], angle=80, gap=6)
    p.curve([(84, 118), (60, 84), (82, 44), (126, 36), (172, 30), (226, 44), (240, 86), (216, 118), (150, 130), (84, 118)])
    p.curve([(100, 96), (116, 80), (134, 92)], double=False)
    p.curve([(170, 70), (188, 56), (206, 72)], double=False)
    p.line((104, 124), (100, 186)); p.line((130, 128), (128, 186))
    p.rect(90, 186, 48, 8, tilt=1)
    p.ellipse(206, 118, 9, 7, n=7)
    p.poly([(214, 116), (224, 118), (214, 122)], closed=True, double=False)
    p.line((204, 124), (204, 132), double=False)
    for x in (70, 100, 190, 220, 250):
        p.line((x, 236), (x - 4, 224), double=False); p.line((x, 236), (x + 4, 226), double=False); p.line((x, 236), (x, 222), double=False)
    return p.svg(W, H)

HEADERS = {"report": report, "incident": incident, "plan": plan, "retro": retro, "adr": adr,
           "session-close": close, "brief": brief, "api-reference": api, "onboarding": onboarding, "default": default}
DOODLES = {"bird": d_bird, "burst": d_burst, "curl": d_curl}
