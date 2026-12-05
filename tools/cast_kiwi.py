"""Kiwi cast + New Zealand hill sets for Good News Toons (ep021+). Same flat look as toon.py / toon2.py:
bold ink outlines, flat fills, pure functions of time. Design coords (1080x1920), drawn on the 2x canvas.

draw_kiwi(d, x, y, s, facing, phase, walk, open_, expr, peck, chick)   (x, y) = feet
draw_egg_kiwi(d, x, y, s, crack, wob)       big cream egg (crack 0..1 shows a zigzag)
draw_stoat(d, x, y, s, facing, phase, sneak) dark cartoon silhouette (never shown catching anything)
draw_trap_box(d, x, y, s)                   wooden predator-trap tunnel box
draw_kiwi_sign(d, x, base, s, t)            yellow 'kiwi crossing' road sign (original drawing)
make_nz_hills(night)                        cached RGBA set: rolling green hills, harbour strip, town lights at night
hill_y(x)                                   ground line of the front hill (so animals stand on it)
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK, draw_tree
from craft import rnd, tint

KIWI = dict(body=(150, 108, 70), dark=(110, 76, 50), fuzz=(122, 86, 56), beak=(236, 206, 150), leg=(214, 168, 112),
            chick=(176, 132, 92))


def draw_kiwi(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, open_=1.0, expr="happy", peck=0.0, chick=False, bob=True):
    """round flightless kiwi in profile. phase drives the waddle; walk 0..1 = stride amount;
    peck 0..1 tips the long beak down to the ground; expr happy|joy|wow."""
    k = 100 * s * (0.8 if chick else 1.0); f = facing
    body = KIWI["chick"] if chick else KIWI["body"]
    by = y - (abs(math.sin(phase)) * 0.06 * k * walk if bob else 0)        # waddle bob
    tilt = math.sin(phase) * 0.05 * walk
    # legs (short, chunky, toes)
    for i, ph in enumerate((0, math.pi)):
        sw = math.sin(phase + ph) * 0.16 * walk
        lift = max(0.0, math.sin(phase + ph)) * 0.08 * walk
        hx = x + f * (-0.08 + 0.16 * i) * k
        fx = hx + f * sw * k
        LN(d, [(hx, by - 0.32 * k), (fx, y - lift * k)], KIWI["leg"], 0.075 * k)
        for dx in (-0.08, 0.04, 0.14):
            LN(d, [(fx, y - lift * k), (fx + f * dx * k, y - lift * k + 0.02 * k)], KIWI["leg"], 0.035 * k)
    # body: big round pear
    cx, cy = x - f * 0.02 * k, by - 0.55 * k
    E(d, cx, cy, 0.5 * k, 0.4 * k, body, 6 * s)
    # fuzz strokes (fixed per kiwi, drawn as short arcs)
    for i in range(7):
        a = -2.4 + i * 0.55
        px, py = cx + math.cos(a) * 0.34 * k, cy + math.sin(a) * 0.26 * k
        LN(d, [(px, py), (px + f * 0.05 * k, py + 0.05 * k)], KIWI["dark"], max(2, 0.02 * k))
    # head sits at the front-top of the body
    hx = cx + f * (0.36 + 0.06 * peck) * k + f * tilt * k
    hy = cy - (0.2 - 0.2 * peck) * k
    E(d, hx, hy, 0.2 * k, 0.18 * k, body, 5 * s)
    # long beak, gently curved, tipping down with peck
    ang = 0.35 + 0.9 * peck
    bl = (0.62 if not chick else 0.45) * k
    bx0, by0 = hx + f * 0.16 * k, hy + 0.03 * k
    mid = (bx0 + f * math.cos(ang * 0.7) * bl * 0.5, by0 + math.sin(ang * 0.7) * bl * 0.5)
    tip = (bx0 + f * math.cos(ang) * bl, by0 + math.sin(ang) * bl)
    LN(d, [(bx0, by0), mid, tip], INK, 0.085 * k)
    LN(d, [(bx0, by0), mid, tip], KIWI["beak"], 0.05 * k)
    # whiskers at beak base
    for dy in (-0.03, 0.03):
        LN(d, [(bx0 - f * 0.02 * k, by0 + dy * k), (bx0 + f * 0.1 * k, by0 + dy * k - 0.06 * k)], KIWI["dark"], max(2, 0.012 * k))
    # eye
    ex, ey = hx + f * 0.06 * k, hy - 0.05 * k
    er = 0.05 * k
    if expr == "joy":
        d.arc([S(ex - er), S(ey - er * 0.7), S(ex + er), S(ey + er)], 200, 340, fill=INK, width=max(2, int(S(0.022 * k))))
    else:
        rr = er * (1.35 if expr == "wow" else 1.0)
        h = rr * max(0.1, open_)
        d.ellipse([S(ex - rr), S(ey - h), S(ex + rr), S(ey + h)], fill=INK)
        if open_ > 0.4:
            d.ellipse([S(ex + f * rr * 0.1 - rr * 0.35), S(ey - rr * 0.55), S(ex + f * rr * 0.1 + rr * 0.1), S(ey - rr * 0.1)], fill=C["white"])
    # tiny cheek
    E(d, ex - f * 0.02 * k, ey + 0.09 * k, 0.05 * k, 0.03 * k, (230, 140, 120), 0)


def draw_egg_kiwi(d, x, y, s=1.0, crack=0.0, wob=0.0):
    """big cream kiwi egg standing on (x, y); crack 0..1 draws a zigzag across it; wob tilts it."""
    k = 100 * s
    ox = wob * 0.12 * k
    E(d, x + ox, y - 0.6 * k, 0.42 * k, 0.6 * k, (252, 246, 226), 6 * s)
    E(d, x + ox - 0.14 * k, y - 0.85 * k, 0.08 * k, 0.12 * k, (255, 255, 250), 0)
    if crack > 0.02:
        n = 6
        pts = []
        for i in range(n + 1):
            u = i / n
            if u > crack: break
            pts.append((x + ox - 0.4 * k + 0.8 * k * u, y - 0.62 * k + (0.07 if i % 2 else -0.07) * k))
        if len(pts) > 1:
            LN(d, pts, INK, 0.035 * k)


def draw_stoat(d, x, y, s=1.0, facing=1, phase=0.0, sneak=1.0):
    """long, low cartoon stoat silhouette (dark brown, black tail tip). (x, y) = ground under its middle."""
    k = 100 * s; f = facing
    hump = 0.12 * k * (0.5 + 0.5 * math.sin(phase)) * sneak
    col = (92, 64, 50); belly = (214, 190, 150)
    for i, ph in enumerate((0, math.pi, math.pi / 2, 3 * math.pi / 2)):
        lx = x + f * (-0.45 + 0.3 * i) * k
        sw = math.sin(phase + ph) * 0.08 * k * sneak
        LN(d, [(lx, y - 0.2 * k), (lx + f * sw, y)], col, 0.07 * k)
    # tail
    LN(d, [(x - f * 0.6 * k, y - 0.32 * k), (x - f * 0.95 * k, y - 0.42 * k - 0.05 * k * math.sin(phase * 0.5))], INK, 0.1 * k)
    LN(d, [(x - f * 0.6 * k, y - 0.32 * k), (x - f * 0.82 * k, y - 0.4 * k)], col, 0.08 * k)
    # body: two overlapping ovals = long sinuous back
    E(d, x - f * 0.25 * k, y - 0.3 * k - hump * 0.5, 0.42 * k, 0.16 * k, col, 5 * s)
    E(d, x + f * 0.2 * k, y - 0.32 * k - hump, 0.36 * k, 0.15 * k, col, 5 * s)
    E(d, x + f * 0.1 * k, y - 0.22 * k - hump * 0.6, 0.3 * k, 0.06 * k, belly, 0)
    # head
    hx, hy = x + f * 0.6 * k, y - 0.4 * k - hump * 0.6
    E(d, hx, hy, 0.17 * k, 0.13 * k, col, 5 * s)
    E(d, hx - f * 0.06 * k, hy - 0.14 * k, 0.06 * k, 0.06 * k, col, 4 * s)
    E(d, hx + f * 0.16 * k, hy + 0.02 * k, 0.03 * k, 0.03 * k, INK, 0)
    E(d, hx + f * 0.05 * k, hy - 0.03 * k, 0.03 * k, 0.025 * k, (255, 236, 180), 0)    # glinting eye


def draw_trap_box(d, x, y, s=1.0):
    """wooden tunnel box with a mesh end, (x, y) = bottom centre."""
    k = 100 * s
    wood = (196, 150, 98); dark = (150, 108, 66)
    d.rounded_rectangle([S(x - 0.9 * k), S(y - 0.5 * k), S(x + 0.9 * k), S(y)], radius=S(0.06 * k), fill=wood, outline=INK, width=int(S(6 * s)))
    poly(d, [(x - 0.95 * k, y - 0.5 * k), (x + 0.95 * k, y - 0.5 * k), (x + 0.85 * k, y - 0.62 * k), (x - 0.85 * k, y - 0.62 * k)], tint(wood, 1.15), 6 * s)
    for i in range(1, 6):
        LN(d, [(x - 0.9 * k + i * 0.3 * k, y - 0.48 * k), (x - 0.9 * k + i * 0.3 * k, y - 0.02 * k)], dark, 0.015 * k)
    # mesh end (dark opening with a grid)
    d.rectangle([S(x - 0.84 * k), S(y - 0.4 * k), S(x - 0.56 * k), S(y - 0.06 * k)], fill=(60, 50, 44), outline=INK, width=int(S(4 * s)))
    for i in range(1, 4):
        LN(d, [(x - 0.84 * k + i * 0.07 * k, y - 0.4 * k), (x - 0.84 * k + i * 0.07 * k, y - 0.06 * k)], (150, 150, 160), 0.012 * k)
        LN(d, [(x - 0.84 * k, y - 0.4 * k + i * 0.085 * k), (x - 0.56 * k, y - 0.4 * k + i * 0.085 * k)], (150, 150, 160), 0.012 * k)


def draw_kiwi_sign(d, x, base, s=1.0, t=0.0):
    """yellow diamond road sign with a kiwi silhouette on a post."""
    k = 100 * s
    sway = 0.02 * math.sin(t * 1.3)
    LN(d, [(x, base), (x, base - 2.2 * k)], (160, 160, 170), 0.1 * k)
    cy = base - 2.6 * k
    r = 0.75 * k
    pts = [(x + sway * k, cy - r), (x + r, cy), (x + sway * k, cy + r), (x - r, cy)]
    poly(d, pts, (255, 206, 60), 7 * s)
    poly(d, [(x + sway * k, cy - r * 0.84), (x + r * 0.84, cy), (x + sway * k, cy + r * 0.84), (x - r * 0.84, cy)], (255, 206, 60), 3 * s)
    # kiwi silhouette
    E(d, x - 0.05 * k, cy + 0.05 * k, 0.28 * k, 0.2 * k, INK, 0)
    E(d, x + 0.18 * k, cy - 0.06 * k, 0.1 * k, 0.09 * k, INK, 0)
    LN(d, [(x + 0.26 * k, cy - 0.04 * k), (x + 0.5 * k, cy + 0.16 * k)], INK, 0.04 * k)
    LN(d, [(x - 0.1 * k, cy + 0.2 * k), (x - 0.12 * k, cy + 0.36 * k)], INK, 0.04 * k)
    LN(d, [(x + 0.04 * k, cy + 0.2 * k), (x + 0.06 * k, cy + 0.36 * k)], INK, 0.04 * k)


def hill_y(x, base=1300):
    """ground line of the front hill."""
    return base + 40 * math.sin(x / 260 + 0.6) + 20 * math.sin(x / 120 + 2.0)


_HILLS = {}


def make_nz_hills(night=False, base=1300):
    """rolling green hills with a far harbour strip; night adds stars and warm town lights. Cached."""
    key = (night, base)
    if key in _HILLS:
        return _HILLS[key].copy()
    if night:
        img = vgrad(SW, SH, (26, 32, 82), (78, 74, 150)).convert("RGBA")
    else:
        img = vgrad(SW, SH, (150, 214, 245), (226, 244, 236)).convert("RGBA")
    d = ImageDraw.Draw(img)
    if night:
        for i in range(60):
            sx, sy = rnd(31, i) * 1080, 120 + rnd(32, i) * 600
            r = 2 + 3 * rnd(33, i)
            d.ellipse([S(sx - r), S(sy - r), S(sx + r), S(sy + r)], fill=(255, 250, 220))
        E(d, 820, 360, 70, 70, (250, 244, 210), 0)
    # far hills + harbour
    far = (96, 120, 150) if night else (150, 196, 170)
    d.polygon([(0, S(900))] + [(S(x), S(880 - 60 * math.sin(x / 170) - 30 * math.sin(x / 70))) for x in range(0, 1081, 30)] + [(SW, S(1000)), (0, S(1000))], fill=far)
    water = (60, 80, 140) if night else (120, 190, 230)
    d.rectangle([0, S(960), SW, S(1040)], fill=water)
    for i in range(10):   # small town along the harbour (generic, no landmarks)
        bx = 520 + i * 52 + 14 * rnd(40, i); bh = 30 + 50 * rnd(41, i)
        col = (70, 80, 120) if night else (236, 232, 222)
        d.rectangle([S(bx), S(960 - bh), S(bx + 38), S(962)], fill=col)
        if night:
            for j in range(2):
                wy = 960 - bh + 10 + j * 18
                if wy < 950:
                    d.rectangle([S(bx + 8), S(wy), S(bx + 16), S(wy + 8)], fill=(255, 220, 120))
                    d.rectangle([S(bx + 22), S(wy), S(bx + 30), S(wy + 8)], fill=(255, 220, 120))
    # mid hill
    mid = (52, 104, 84) if night else (110, 190, 110)
    d.polygon([(0, S(1100))] + [(S(x), S(1080 - 70 * math.sin(x / 200 + 1.2))) for x in range(0, 1081, 20)] + [(SW, SH), (0, SH)], fill=mid)
    for i in range(6):
        draw_tree(d, 60 + i * 190 + 40 * rnd(44, i), 1080 - 70 * math.sin((60 + i * 190) / 200 + 1.2) + 10, 140 + 40 * rnd(45, i),
                  crown=(40, 90, 70) if night else (70, 150, 90), trunk=(90, 66, 50), seed=i + 3)
    # front hill
    front = (40, 86, 64) if night else (96, 176, 96)
    d.polygon([(S(x), S(hill_y(x, base))) for x in range(0, 1081, 10)] + [(SW, SH), (0, SH)], fill=front)
    tuft = (30, 70, 52) if night else (70, 150, 80)
    for i in range(40):
        gx = rnd(46, i) * 1080; gy = hill_y(gx, base) + 30 + rnd(47, i) * 500
        LN(d, [(gx, gy), (gx - 6, gy - 18)], tuft, 4); LN(d, [(gx + 8, gy), (gx + 10, gy - 20)], tuft, 4)
    _HILLS[key] = img
    return img.copy()
