"""Cast for ep044 (Bhutan certified malaria-free, Dec 2026). Refs: refs/episodes/ep044.md.
Himalayan valley with a white-walled, red-banded, gold-roofed dzong/farmhouse architecture (invented building), people in gho (knee-length
wrapped robe) and kira (ankle-length), a cartoon Anopheles mosquito (spotted wings, rests tail-up), bed net, test kit."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd, glow
from rigkit import *

_BG = {}
WALL, BAND, GOLD, WOOD = (252, 248, 240), (178, 62, 54), (250, 200, 80), (150, 90, 60)


def himalaya_bg(kind="day"):
    if kind in _BG: return _BG[kind]
    top, bot = {"day": ((112, 188, 244), (226, 242, 252)), "dim": ((104, 112, 156), (176, 176, 198)), "dawn": ((255, 176, 130), (255, 232, 196))}[kind]
    img = vgrad(SW, SH, top, bot).convert("RGBA"); d = ImageDraw.Draw(img); m = lambda c: c if kind != "dim" else tuple(int(v * 0.72) for v in c)
    pk = [(-60, 980), (90, 640), (200, 760), (360, 480), (500, 690), (640, 560), (790, 740), (930, 520), (1140, 820), (1140, 1150), (-60, 1150)]; poly(d, pk, m((150, 172, 214)), 0)
    for x, y in ((90, 640), (360, 480), (640, 560), (930, 520)): poly(d, [(x, y), (x - 66, y + 120), (x - 30, y + 98), (x - 4, y + 134), (x + 26, y + 96), (x + 62, y + 122)], m((250, 252, 255)), 0)
    poly(d, spline([(-60, 1010), (160, 880), (420, 960), (700, 860), (960, 940), (1140, 880), (1140, 1300), (-60, 1300)], 6, True), m((96, 154, 122)), 0)
    for i in range(26): x, b, h = -10 + i * 43, 1040 + 30 * rnd(1, i), 90 + 50 * rnd(2, i); poly(d, [(x, b - h), (x - h * .27, b), (x + h * .27, b)], m([(58, 116, 92), (70, 130, 102)][i % 2]), 0)
    d.rectangle([0, S(1040), SW, SH], fill=m((152, 200, 112)))
    for i in range(7): wavy_band(d, 1090 + i * 95, 9, 420 - 20 * i, i * 1.3, m([(140, 190, 100), (164, 208, 122)][i % 2]))
    for i in range(70): x, y = rnd(3, i) * 1080, 1070 + rnd(4, i) * 830; LN(d, [(x, y), (x + 5, y - 17)], m((116, 170, 88)), 5)
    _BG[kind] = img; return img


def draw_dzong(d, x, base, s=1.0, t=0.0):
    """white tapering walls, a dark-red band under a wide golden tiered roof, carved timber windows."""
    k = 100 * s; P = lambda a, b: (x + a * k, base - b * k)
    def roof(cx, y, w, h, c=GOLD):
        poly(d, [P(cx - w, y), P(cx - w * 0.62, y + h), P(cx + w * 0.62, y + h), P(cx + w, y)], c, 7); LN(d, [P(cx - w * 0.9, y + 0.07), P(cx + w * 0.9, y + 0.07)], tint(c, 0.78), 9 * s)
    for sx in (-1, 1):   # side wings
        poly(d, [P(sx * 1.2, 0), P(sx * 2.5, 0), P(sx * 2.38, 1.35), P(sx * 1.2, 1.35)], WALL, 7); poly(d, [P(sx * 1.2, 1.1), P(sx * 2.4, 1.1), P(sx * 2.38, 1.35), P(sx * 1.2, 1.35)], BAND, 5); roof(sx * 1.85, 1.35, 0.95, 0.34)
        for wx in (1.55, 2.0): poly(d, [P(sx * wx - 0.15, 0.4), P(sx * wx + 0.15, 0.4), P(sx * wx + 0.15, 0.85), P(sx * wx - 0.15, 0.85)], WOOD, 5)
    poly(d, [P(-1.3, 0), P(1.3, 0), P(1.12, 2.4), P(-1.12, 2.4)], WALL, 8); poly(d, [P(-1.15, 2.0), P(1.15, 2.0), P(1.12, 2.4), P(-1.12, 2.4)], BAND, 6)
    for wx in (-0.6, 0, 0.6): E(d, *P(wx, 2.2), 0.09 * k, 0.09 * k, GOLD, 4)
    roof(0, 2.4, 1.55, 0.42); poly(d, [P(-0.62, 2.82), P(0.62, 2.82), P(0.58, 3.2), P(-0.58, 3.2)], WALL, 6); roof(0, 3.2, 0.9, 0.4); LN(d, [P(0, 3.6), P(0, 3.92)], INK, 14 * s + 4); LN(d, [P(0, 3.6), P(0, 3.92)], GOLD, 9 * s)
    for wy in (0.95, 1.5):
        for wx in (-0.7, 0, 0.7): poly(d, [P(wx - 0.19, wy), P(wx + 0.19, wy), P(wx + 0.19, wy + 0.36), P(wx - 0.19, wy + 0.36)], WOOD, 5); LN(d, [P(wx, wy + 0.03), P(wx, wy + 0.33)], GOLD, 4)
    d.pieslice([S(P(-0.34, 0)[0]), S(P(0, 0.86)[1]), S(P(0.34, 0)[0]), S(P(0, 0.18)[1])], 180, 360, fill=BAND, outline=INK, width=int(S(6))); d.rectangle([S(P(-0.34, 0)[0]), S(P(0, 0.53)[1]), S(P(0.34, 0)[0]), S(P(0, 0)[1])], fill=BAND, outline=INK, width=int(S(6)))


def draw_house_b(d, x, base, s=1.0, col=WALL, door=0.0):
    """a small Bhutanese farmhouse: white ground floor, timber upper floor, shallow wide roof."""
    k = 100 * s; P = lambda a, b: (x + a * k, base - b * k)
    poly(d, [P(-0.95, 0), P(0.95, 0), P(0.88, 1.0), P(-0.88, 1.0)], col, 7); poly(d, [P(-0.98, 1.0), P(0.98, 1.0), P(0.98, 1.55), P(-0.98, 1.55)], (214, 150, 92), 7)
    for i in range(4): poly(d, [P(-0.8 + i * 0.42, 1.12), P(-0.5 + i * 0.42, 1.12), P(-0.5 + i * 0.42, 1.44), P(-0.8 + i * 0.42, 1.44)], (255, 236, 170), 4)
    poly(d, [P(-1.35, 1.6), P(0, 2.1), P(1.35, 1.6), P(1.2, 1.5), P(-1.2, 1.5)], (170, 96, 78), 7)
    d.rectangle([S(P(-0.24, 0)[0]), S(P(0, 0.72)[1]), S(P(0.24, 0)[0]), S(P(0, 0)[1])], fill=(255, 226, 140) if door > 0.02 else WOOD, outline=INK, width=int(S(5)))
    if door > 0.02: w = 0.48 * (1 - 0.75 * door); poly(d, [P(-0.24, 0), P(-0.24 + w, -0.04 * door), P(-0.24 + w, 0.72 - 0.06 * door), P(-0.24, 0.72)], WOOD, 5)
    for wx in (-0.6, 0.6): poly(d, [P(wx - 0.15, 0.35), P(wx + 0.15, 0.35), P(wx + 0.15, 0.7), P(wx - 0.15, 0.7)], (170, 210, 236), 4)


def draw_mosquito(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, expr="happy", fly=True, look=(0.4, 0.2), ang=0.0, bag=None):
    """cartoon Anopheles: slim dark body, spotted long wings, long thin bent legs, straight proboscis. Mischievous, not scary."""
    k = 100 * s; f = facing; ow = max(2.5, 4.5 * s ** 0.5); ca, sa = math.cos(ang), math.sin(ang); P = lambda a, b: (x + f * (a * ca - b * sa) * k, y - (a * sa + b * ca) * k); bd = (112, 96, 132)
    fl = 0.5 + 0.5 * math.sin(t * 43) if fly else 0.3
    for i, (lx, dx) in enumerate(((-0.1, -0.5), (0.05, -0.2), (0.18, 0.3))):
        sw = 0.05 * math.sin(t * 6 + i); LN(d, [P(lx, -0.12), P(lx + dx * 0.6, 0.02 - 0.3), P(lx + dx + sw, -0.95)], INK, 5.5 * s ** 0.5)
    for i, c in enumerate(((198, 214, 236), (222, 232, 248))):
        a = 2.3 + 0.35 * fl + 0.2 * i; cx, cy = P(-0.02 + 0.5 * math.cos(a), 0.2 + 0.5 * math.sin(a)); merged(d, [EL(cx, cy, 0.55 * k, 0.14 * k, c, -f * a - f * ang)], ow * 0.7)
        for j in (0.32, 0.62, 0.86): E(d, *P(-0.02 + j * math.cos(a), 0.2 + j * math.sin(a)), 0.045 * k, 0.035 * k, (120, 120, 150), 0)
    merged(d, [CAP([P(-0.12, 0.0), P(-0.5, -0.12), P(-0.95, -0.32)], [0.26 * k, 0.22 * k, 0.09 * k], bd), EL(*P(0.05, 0.08), 0.25 * k, 0.23 * k, tint(bd, 0.86))], ow)
    for i in range(4): u = 0.3 + i * 0.16; LN(d, [P(-u, 0.06 - u * 0.3), P(-u - 0.03, -0.1 - u * 0.3)], tint(bd, 1.35), 6 * s ** 0.5)
    pr0, pr1 = P(0.5, 0.0), P(0.98, -0.32); LN(d, [pr0, pr1], INK, 9 * s ** 0.5); LN(d, curve(P(0.45, 0.2), P(0.62, 0.42), P(0.8, 0.38)), INK, 5 * s ** 0.5)
    merged(d, [EL(*P(0.36, 0.1), 0.21 * k, 0.2 * k, bd)], ow)
    for ex in (0.3, 0.47): eye(d, *P(ex, 0.15), 0.085 * k, open_, (f * look[0], look[1]), expr if expr != "sad" else "happy")
    if expr == "sad": LN(d, [P(0.2, 0.33), P(0.34, 0.28)], INK, 5 * s ** 0.5); LN(d, [P(0.56, 0.33), P(0.43, 0.28)], INK, 5 * s ** 0.5)
    if bag:   # a little travel suitcase
        bx, by = P(0.3, -1.05); LN(d, [P(0.48, -0.86), (bx, by)], INK, 5); d.rounded_rectangle([S(bx - 0.26 * k), S(by), S(bx + 0.26 * k), S(by + 0.36 * k)], radius=S(0.05 * k), fill=bag, outline=INK, width=int(S(5))); d.arc([S(bx - 0.09 * k), S(by - 0.1 * k), S(bx + 0.09 * k), S(by + 0.08 * k)], 180, 360, fill=INK, width=int(S(5))); LN(d, [(bx, by + 0.03 * k), (bx, by + 0.33 * k)], tint(bag, 0.75), 6)


BT = [(0.0, 0.56), (0.06, 0.40), (0.16, 0.28), (0.25, 0.10), (0.37, 0.16), (0.47, 0.04), (0.60, 0.16), (0.72, 0.22), (0.80, 0.16), (0.90, 0.30), (0.88, 0.46), (1.0, 0.58), (0.96, 0.84), (0.82, 0.90), (0.66, 0.84), (0.52, 0.92), (0.38, 0.88), (0.24, 0.94), (0.12, 0.86), (0.04, 0.80)]


def draw_bhutan(d, cx, cy, w, fill=(250, 214, 130), shadow_=True):
    """simplified outline: wider than tall, jagged Himalayan north, long southern border with India."""
    h = w * 0.56; pts = spline([(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in BT], 4, True)
    if shadow_: d.polygon([(S(a + 9), S(b + 13)) for a, b in pts], fill=INK)
    poly(d, pts, fill, 8); return lambda u, v: (cx - w / 2 + u * w, cy - h / 2 + v * h)


def draw_bednet(d, x, base, s=1.0, t=0.0):
    k = 100 * s; sw = 0.04 * math.sin(t * 1.6) * k
    d.rounded_rectangle([S(x - 1.5 * k), S(base - 0.62 * k), S(x + 1.5 * k), S(base - 0.25 * k)], radius=S(0.12 * k), fill=(240, 130, 110), outline=INK, width=int(S(6)))
    for lx in (-1.35, 1.35): LN(d, [(x + lx * k, base - 0.3 * k), (x + lx * k, base)], INK, 22 * s)
    top = (x, base - 3.0 * k); L = [(x - 1.75 * k + sw, base - 0.05 * k), (x - 1.0 * k, base - 1.7 * k), top, (x + 1.0 * k, base - 1.7 * k), (x + 1.75 * k + sw, base - 0.05 * k)]
    for i in range(9): u = i / 8; LN(d, curve(top, (x + (u - .5) * 2.2 * k, base - 1.9 * k), (x + (u - .5) * 3.5 * k + sw, base - 0.05 * k)), (226, 240, 252), 5)
    for i in range(1, 7): v = i / 7; wv = 1.75 * v ** 0.75; LN(d, curve((x - wv * k, base - 3.0 * k + 2.95 * k * v), (x, base - 3.0 * k + 2.95 * k * v + 0.16 * k), (x + wv * k, base - 3.0 * k + 2.95 * k * v)), (226, 240, 252), 4)
    LN(d, spline(L, 6), (250, 252, 255), 8); E(d, *top, 14, 14, GOLD, 5)


def draw_pillpack(d, x, y, s=1.0):
    k = 100 * s; d.rounded_rectangle([S(x - 0.9 * k), S(y - 0.6 * k), S(x + 0.9 * k), S(y + 0.6 * k)], radius=S(0.12 * k), fill=(230, 236, 246), outline=INK, width=int(S(7)))
    for i in range(6): E(d, x + (-0.55 + 0.55 * (i % 3)) * k, y + (-0.26 + 0.52 * (i // 3)) * k, 0.2 * k, 0.18 * k, (255, 150, 110), 5); E(d, x + (-0.6 + 0.55 * (i % 3)) * k, y + (-0.31 + 0.52 * (i // 3)) * k, 0.06 * k, 0.05 * k, (255, 214, 190), 0)


def draw_flags(d, x0, y0, x1, y1, t=0.0, n=12):
    """a string of plain coloured festive flags (no script or symbols)."""
    pts = curve((x0, y0), ((x0 + x1) / 2, max(y0, y1) + 90), (x1, y1), n * 2); LN(d, pts, INK, 5); cs = [(90, 150, 230), (250, 250, 250), (230, 90, 80), (90, 190, 120), (250, 210, 80)]
    for i in range(n): a, b = pts[i * 2], pts[i * 2 + 1]; w = 9 * math.sin(t * 3 + i); poly(d, [a, b, (b[0] + w, b[1] + 62), (a[0] + w, a[1] + 62)], cs[i % 5], 4)


GHO = dict(outfit="gho", body=(166, 62, 58), trim=(250, 200, 80), hair=(36, 30, 34), skin=(222, 170, 124)); KIRA = dict(outfit="robe", body=(76, 140, 150), trim=(250, 170, 90), style="bun", hair=(34, 28, 32), skin=(226, 176, 132))
GHO2 = dict(outfit="gho", body=(90, 110, 70), trim=(230, 180, 100), hair=(40, 34, 36), skin=(214, 160, 116)); HW = dict(outfit="coat", body=(80, 170, 210), pants=(70, 90, 130), style="long", hair=(36, 30, 34), skin=(224, 172, 128))
