"""Cast for ep045 (Ruda the maned wolf, Brazil, Dec 2026). Refs: refs/episodes/ep045.md.
Maned wolf: red-gold fox-like coat, VERY long black-stockinged legs, black mane on the nape, big erect ears (white inside),
narrow muzzle with a dark tip, white throat bib, white-tipped bushy tail. Ruda has THREE legs (one hind leg amputated) and a collar."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd
from rigkit import *

WO = dict(coat=(226, 128, 62), far=(184, 100, 50), sock=(52, 42, 46), mane=(48, 38, 42), white=(252, 246, 236), ear=(250, 224, 206))


def draw_wolf(d, x, y, s=1.0, facing=1, t=0.0, walk=0.0, phase=0.0, open_=1.0, expr="happy", three=True, collar=None, look=(0.5, 0.0),
              head=(0.0, 0.0), lie=0.0, bandage=False, coat=None, squash=0.0):
    """(x, y) = ground under the body. three=True: the near hind leg is a healed, furry stump. lie 0..1 = resting on the ground.
    Returns the nose point."""
    k = 100 * s; f = facing; ow = max(3, 5.5 * s ** 0.5); co = coat or WO["coat"]; far = tint(co, 0.82)
    br = 0.012 * math.sin(t * 2.4)
    H = 1.32 * (1 - 0.82 * lie) * (1 - squash)
    # three-legged hop: the body dips when the single hind leg lands
    bob = walk * (0.07 * abs(math.sin(phase)) if three else 0.035 * abs(math.sin(phase)))
    def P(px, py): return (x + f * px * k, y - (py + bob) * k)
    def G(px, py): return (x + f * px * k, y - py * k)
    def lg(lx, ph, c, hind=False):
        sw = math.sin(phase + ph) * 0.3 * walk; up = max(0, math.cos(phase + ph)) * 0.16 * walk
        if lie > 0.5: return [CAP([P(lx, H + 0.02), P(lx + 0.45, 0.12)], 0.15 * k, c)], [CAP([P(lx + 0.2, 0.09), P(lx + 0.62, 0.08)], 0.12 * k, WO["sock"])]
        kn = P(lx + sw * 0.5 + (-0.07 if hind else 0.02), H * 0.55 + up * 0.6); ft = G(lx + sw, 0.06 + up)
        th = [CAP([P(lx, H + 0.02), kn], [0.26 * k, 0.15 * k], c)]
        so = [CAP([kn, ft], [0.145 * k, 0.11 * k], WO["sock"]), EL(ft[0] + f * 0.05 * k, ft[1], 0.1 * k, 0.055 * k, WO["sock"])]
        return th, so
    # tail (bushy, white tip)
    tw = 0.12 * math.sin(t * 3.2)
    b0, b1, b2 = P(-0.62, H + 0.12), P(-0.95, H - 0.05 + tw * 0.4), P(-1.08 + tw * 0.3, H - 0.42 + tw)
    tp = curve(b0, b1, b2, 8)
    merged(d, [CAP(tp, [0.12 * k + 0.12 * k * math.sin(i / 8 * 2.6) for i in range(9)], co), EL(*tp[-1], 0.1 * k, 0.12 * k, WO["white"])], ow)
    # far legs
    for lx, ph, hind in ((-0.4, 0.0, True), (0.42, math.pi if not three else 2.2, False)):
        a, b = lg(lx, ph, far, hind); merged(d, b, ow); merged(d, a, ow)
    # body + neck
    hx, hy = 0.92 + head[0], H + 0.78 + head[1] - 0.3 * lie
    a2, b2_ = lg(0.52, 0.0 if not three else math.pi + 2.2 - 0.6, co)
    merged(d, b2_, ow)
    hindn = []
    if not three:
        a1, b1_ = lg(-0.5, math.pi, co, True); merged(d, b1_, ow); hindn = a1
    else:
        sway = 0.05 * math.sin(phase) * walk
        hindn = [CAP([P(-0.5, H + 0.02), P(-0.5 + sway, H - 0.26)], [0.32 * k, 0.2 * k], co)]
    merged(d, [CAP([P(-0.46, H + 0.12 + br), P(0.0, H + 0.13 + br), P(0.42, H + 0.16 + br)], [0.46 * k, 0.44 * k, 0.52 * k], co),
               CAP([P(0.45, H + 0.25), P(hx - 0.08, hy - 0.05)], [0.42 * k, 0.32 * k], co)] + a2 + hindn, ow)
    if bandage:
        c = P(-0.5, H - 0.24); merged(d, [EL(c[0], c[1], 0.12 * k, 0.12 * k, (250, 250, 252))], ow * 0.7)
        LN(d, [(c[0] - 0.08 * k, c[1]), (c[0] + 0.08 * k, c[1])], (236, 90, 100), 6 * s); LN(d, [(c[0], c[1] - 0.08 * k), (c[0], c[1] + 0.08 * k)], (236, 90, 100), 6 * s)
    # bib + mane
    merged(d, [CAP([P(0.66, H + 0.28), P(hx - 0.0, hy - 0.2)], [0.12 * k, 0.17 * k], WO["white"])], 0)
    mane = [P(0.12, H + 0.36), P(0.3, H + 0.56), P(hx - 0.42, hy + 0.0), P(hx - 0.3, hy + 0.24), P(hx - 0.16, hy + 0.18), P(hx - 0.3, hy - 0.1), P(0.42, H + 0.4)]
    poly(d, spline(mane, 4, True), WO["mane"], 0)
    if collar:
        cx0, cy0 = (P(0.45, H + 0.25)[0] + P(hx - 0.08, hy - 0.05)[0]) / 2, (P(0.45, H + 0.25)[1] + P(hx - 0.08, hy - 0.05)[1]) / 2
        a = math.atan2(P(hx - 0.08, hy - 0.05)[1] - P(0.45, H + 0.25)[1], P(hx - 0.08, hy - 0.05)[0] - P(0.45, H + 0.25)[0]) + math.pi / 2
        q = [(cx0 - 0.19 * k * math.cos(a), cy0 - 0.19 * k * math.sin(a)), (cx0 + 0.19 * k * math.cos(a), cy0 + 0.19 * k * math.sin(a))]
        merged(d, [CAP(q, 0.09 * k, collar)], ow * 0.7)
        lo = q[0] if q[0][1] > q[1][1] else q[1]
        d.rounded_rectangle([S(lo[0] - 0.07 * k), S(lo[1] - 0.04 * k), S(lo[0] + 0.07 * k), S(lo[1] + 0.1 * k)], radius=S(0.02 * k), fill=(70, 80, 100), outline=INK, width=max(2, int(S(ow * 0.6))))
        if math.sin(t * 4) > 0: E(d, lo[0], lo[1] + 0.03 * k, 0.022 * k, 0.022 * k, (120, 255, 150), 0)
    # ears (big), head, muzzle
    ea = 0.05 * math.sin(t * 1.7)
    def ear(ex, lean, c):
        q = [P(ex - 0.11, hy + 0.2), P(ex - 0.13 + lean, hy + 0.5), P(ex + lean * 1.4, hy + 0.72), P(ex + 0.12 + lean, hy + 0.46), P(ex + 0.12, hy + 0.18)]
        merged(d, [PG(spline(q, 5), c)], ow)
        q2 = [P(ex - 0.045, hy + 0.24), P(ex - 0.05 + lean, hy + 0.46), P(ex + lean * 1.3, hy + 0.6), P(ex + 0.06 + lean, hy + 0.44), P(ex + 0.06, hy + 0.22)]
        d.polygon([(S(a), S(b)) for a, b in spline(q2, 5)], fill=WO["ear"])
    ear(hx + 0.13, 0.07 + ea, far)
    nose = P(hx + 0.62, hy - 0.1)
    merged(d, [EL(*P(hx, hy), 0.29 * k, 0.27 * k, co), CAP([P(hx + 0.12, hy - 0.04), nose], [0.34 * k, 0.13 * k], co)], ow)
    merged(d, [CAP([P(hx + 0.44, hy - 0.08), nose], [0.17 * k, 0.12 * k], WO["mane"])], 0)
    merged(d, [CAP([P(hx + 0.02, hy - 0.17), P(hx + 0.36, hy - 0.15)], [0.13 * k, 0.07 * k], WO["white"])], 0)
    E(d, nose[0] + f * 0.03 * k, nose[1] - 0.02 * k, 0.06 * k, 0.05 * k, INK, 0)
    ear(hx - 0.1, -0.03 - ea, co)
    eye(d, *P(hx + 0.12, hy + 0.05), 0.075 * k, open_, (f * look[0], look[1]), expr)
    E(d, *P(hx + 0.0, hy - 0.07), 0.05 * k, 0.032 * k, (255, 150, 140), 0)
    if expr == "wow": E(d, *P(hx + 0.34, hy - 0.17), 0.035 * k, 0.045 * k, INK, 0)
    else: smile(d, *P(hx + 0.3, hy - 0.1), 0.09 * k, "sad" if expr in ("sad", "sleepy") and expr == "sad" else "happy", 4 * s ** 0.5)
    return nose


_BG = {}


def cerrado_bg(kind="day"):
    if kind in _BG: return _BG[kind]
    top, bot = ((120, 200, 244), (232, 246, 246)) if kind == "day" else ((92, 88, 160), (250, 170, 130)) if kind == "dusk" else ((255, 190, 120), (255, 236, 190))
    img = vgrad(SW, SH, top, bot).convert("RGBA"); d = ImageDraw.Draw(img)
    poly(d, [(-20, 900), (160, 790), (420, 780), (560, 860), (760, 800), (1000, 780), (1120, 860), (1120, 1100), (-20, 1100)], (128, 166, 150) if kind != "dusk" else (96, 96, 140), 0)
    d.rectangle([0, S(960), SW, SH], fill=(214, 190, 96))
    wavy_band(d, 1090, 12, 420, 0.3, (200, 180, 86)); wavy_band(d, 1300, 12, 380, 1.1, (186, 166, 76)); wavy_band(d, 1500, 12, 330, 2.1, (168, 152, 70))
    for x, b, h in ((120, 1010, 260), (930, 1000, 320), (700, 975, 170), (330, 975, 150)):   # twisted cerrado trees
        LN(d, curve((x, b), (x + 0.12 * h, b - h * 0.35), (x - 0.06 * h, b - h * 0.7)), (112, 78, 58), h * 0.07); LN(d, curve((x + 0.04 * h, b - h * 0.4), (x + 0.22 * h, b - h * 0.5), (x + 0.24 * h, b - h * 0.72)), (112, 78, 58), h * 0.05)
        for dx, dy, r in ((-0.12, 0.78, 0.22), (0.24, 0.8, 0.18), (0.06, 0.92, 0.2)): E(d, x + dx * h, b - dy * h, r * h, r * h * 0.55, (104, 150, 84), 0)
    for i in range(260):
        y = 980 + rnd(12, i) ** 0.9 * 860; x = rnd(11, i) * 1100 - 10; h = 24 + (y - 960) * 0.08
        LN(d, [(x, y), (x + (rnd(13, i) - 0.4) * h * 0.6, y - h)], [(178, 156, 70), (230, 208, 124), (150, 150, 76)][i % 3], 4 + (y - 960) * 0.004)
    _BG[kind] = img; return img


def draw_camera_trap(d, x, base, s=1.0, t=0.0):
    k = 100 * s
    LN(d, [(x, base), (x, base - 2.4 * k)], INK, 26 * s + 10); LN(d, [(x, base), (x, base - 2.4 * k)], (140, 100, 70), 26 * s)
    d.rounded_rectangle([S(x - 0.42 * k), S(base - 2.5 * k), S(x + 0.42 * k), S(base - 1.6 * k)], radius=S(0.1 * k), fill=(96, 120, 84), outline=INK, width=int(S(6)))
    E(d, x, base - 2.1 * k, 0.2 * k, 0.2 * k, (40, 50, 66), 5); E(d, x - 0.05 * k, base - 2.15 * k, 0.06 * k, 0.06 * k, (170, 210, 240), 0)
    if math.sin(t * 5) > -0.2: E(d, x + 0.26 * k, base - 2.36 * k, 0.05 * k, 0.05 * k, (255, 80, 80), 0)


BR = [(0.30, 0.02), (0.42, 0.10), (0.55, 0.08), (0.60, 0.17), (0.78, 0.22), (0.95, 0.30), (0.97, 0.40), (0.86, 0.54), (0.84, 0.68), (0.70, 0.76), (0.62, 0.88),
      (0.52, 0.98), (0.42, 0.88), (0.50, 0.78), (0.42, 0.66), (0.36, 0.54), (0.24, 0.50), (0.10, 0.42), (0.02, 0.34), (0.12, 0.26), (0.14, 0.12)]


def draw_brazil(d, cx, cy, w, fill=(130, 206, 130)):
    pts = [(cx - w / 2 + u * w, cy - w / 2 + v * w) for u, v in BR]
    sp = spline(pts, 4, True)
    d.polygon([(S(a + 10), S(b + 14)) for a, b in sp], fill=INK); poly(d, sp, fill, 8)
    return lambda u, v: (cx - w / 2 + u * w, cy - w / 2 + v * w)
