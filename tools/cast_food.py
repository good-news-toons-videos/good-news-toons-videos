"""Cast for ep036 (a record $1 billion gift to Feeding America's food banks, Dec 2026). Original flat designs; no real
logos or people's likenesses. Reference notes (refs/episodes/ep036.md): a food-bank warehouse (tall metal shelving,
pallets, stacked boxes), a box truck, a produce crate, cans and a soup bowl."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

CRATE = (214, 160, 100)
VEG = [(240, 90, 80), (255, 170, 60), (90, 190, 90), (250, 210, 70), (170, 110, 200)]


def draw_crate(d, x, base, s=1.0, seed=0):
    """wooden produce crate filled with round veg/fruit."""
    k = 100 * s
    for i in range(6):
        c = VEG[int(rnd(seed, i) * len(VEG))]
        E(d, x - 0.6 * k + i * 0.24 * k, base - 0.75 * k - 0.08 * k * (i % 2), 0.17 * k, 0.17 * k, c, 4)
    d.rectangle([S(x - 0.8 * k), S(base - 0.7 * k), S(x + 0.8 * k), S(base)], fill=CRATE, outline=INK, width=int(S(6)))
    for j in range(1, 3):
        LN(d, [(x - 0.8 * k, base - 0.7 * k * j / 3), (x + 0.8 * k, base - 0.7 * k * j / 3)], tint(CRATE, 0.8), 4)


def draw_can(d, x, base, s=1.0, col=(240, 90, 80)):
    k = 100 * s
    d.rounded_rectangle([S(x - 0.3 * k), S(base - 0.8 * k), S(x + 0.3 * k), S(base)], radius=S(0.06 * k), fill=(210, 216, 226), outline=INK, width=int(S(5)))
    d.rectangle([S(x - 0.3 * k), S(base - 0.6 * k), S(x + 0.3 * k), S(base - 0.2 * k)], fill=col, outline=INK, width=int(S(4)))


def draw_box(d, x, base, w, h, col=(214, 170, 120)):
    d.rectangle([S(x - w / 2), S(base - h), S(x + w / 2), S(base)], fill=col, outline=INK, width=int(S(5)))
    LN(d, [(x - w / 2, base - h * 0.6), (x + w / 2, base - h * 0.6)], tint(col, 0.85), 4)
    d.rectangle([S(x - w * 0.12), S(base - h), S(x + w * 0.12), S(base - h * 0.6)], fill=(250, 230, 170))


def draw_shelves(d, x0, x1, base, rows=3, seed=4, t=0.0):
    """tall metal warehouse shelving full of boxes, crates and cans."""
    h = 260
    for r in range(rows + 1):
        y = base - r * h
        d.rectangle([S(x0), S(y - 16), S(x1), S(y)], fill=(80, 120, 200), outline=INK, width=int(S(4)))
    for x in (x0, x1):
        d.rectangle([S(x - 10), S(base - rows * h - 30), S(x + 10), S(base)], fill=(240, 150, 60), outline=INK, width=int(S(4)))
    for r in range(rows):
        y = base - r * h - 16
        x = x0 + 30
        i = 0
        while x < x1 - 120:
            kind = int(rnd(seed + r, i) * 3)
            if kind == 0:
                draw_box(d, x + 60, y, 120, 150 + 40 * rnd(seed + 9, i)); x += 130
            elif kind == 1:
                draw_crate(d, x + 70, y, 0.8, seed=seed + i); x += 150
            else:
                for c in range(3):
                    draw_can(d, x + 25 + c * 42, y, 0.6, VEG[(i + c) % 5])
                x += 140
            i += 1


def draw_warehouse(d, x, base, s=1.0, sign=None):
    """food-bank building: wide warehouse with a roll-up door and a heart sign."""
    k = 100 * s
    d.rectangle([S(x - 2.6 * k), S(base - 2.2 * k), S(x + 2.6 * k), S(base)], fill=(236, 226, 206), outline=INK, width=int(S(7)))
    poly(d, [(x - 2.8 * k, base - 2.2 * k), (x, base - 2.9 * k), (x + 2.8 * k, base - 2.2 * k)], (90, 130, 200), 7)
    d.rectangle([S(x - 1.0 * k), S(base - 1.5 * k), S(x + 1.0 * k), S(base)], fill=(200, 206, 220), outline=INK, width=int(S(6)))
    for i in range(1, 6):
        LN(d, [(x - 1.0 * k, base - 1.5 * k + i * 0.25 * k), (x + 1.0 * k, base - 1.5 * k + i * 0.25 * k)], (170, 176, 196), 4)
    draw_heart(d, x - 1.8 * k, base - 1.4 * k, 40 * s)   # radius in px (QA)
    if sign:
        d.rounded_rectangle([S(x - 1.6 * k), S(base - 2.65 * k), S(x + 1.6 * k), S(base - 2.2 * k)], radius=S(10), fill=(255, 247, 236), outline=INK, width=int(S(5)))
        size = 0.32 * k
        while text_w(sign, size) > 3.0 * k and size > 12:
            size -= 2
        text_center(d, x, base - 2.42 * k, sign, size)


def draw_truck(d, x, base, s=1.0, t=0.0, facing=1, col=(255, 255, 255), stripe=(61, 190, 110), roll=0.0):
    """box truck (side view). (x, base) = ground under the middle of the cargo box."""
    k = 100 * s; f = facing
    d.rounded_rectangle([S(x - 1.8 * k), S(base - 2.0 * k), S(x + 0.9 * k), S(base - 0.35 * k)], radius=S(0.1 * k), fill=col, outline=INK, width=int(S(7)))
    d.rectangle([S(x - 1.8 * k), S(base - 1.0 * k), S(x + 0.9 * k), S(base - 0.82 * k)], fill=stripe)
    draw_heart(d, x - 0.45 * k, base - 1.45 * k, 34 * s)
    cx0 = x + f * 0.9 * k
    pts = [(cx0, base - 1.5 * k), (cx0 + f * 0.75 * k, base - 1.5 * k), (cx0 + f * 1.1 * k, base - 0.95 * k), (cx0 + f * 1.1 * k, base - 0.35 * k), (cx0, base - 0.35 * k)]
    poly(d, pts, (255, 196, 70), 7)
    poly(d, [(cx0 + f * 0.1 * k, base - 1.38 * k), (cx0 + f * 0.7 * k, base - 1.38 * k), (cx0 + f * 0.95 * k, base - 1.0 * k), (cx0 + f * 0.1 * k, base - 1.0 * k)], (170, 214, 240), 5)
    for wx in (x - 1.2 * k, x + 0.3 * k, cx0 + f * 0.6 * k):
        E(d, wx, base - 0.3 * k, 0.32 * k, 0.32 * k, (60, 60, 70), 6)
        E(d, wx, base - 0.3 * k, 0.13 * k, 0.13 * k, (200, 200, 210), 0)
        a = roll
        LN(d, [(wx, base - 0.3 * k), (wx + math.cos(a) * 0.12 * k, base - 0.3 * k + math.sin(a) * 0.12 * k)], INK, 4)


def draw_bowl(d, x, y, s=1.0, t=0.0):
    k = 100 * s
    for i in range(3):   # steam
        ph = t * 1.5 + i
        pts = [(x - 0.3 * k + i * 0.3 * k + 0.06 * k * math.sin(ph + u), y - 0.4 * k - u * 0.12 * k) for u in range(6)]
        LN(d, pts, (236, 236, 246), 5)
    d.chord([S(x - 0.7 * k), S(y - 0.4 * k), S(x + 0.7 * k), S(y + 0.6 * k)], 0, 180, fill=(240, 90, 80), outline=INK, width=int(S(6)))
    E(d, x, y + 0.08 * k, 0.68 * k, 0.12 * k, (250, 200, 110), 5)


def draw_plate(d, x, y, s=1.0, seed=0):
    k = 100 * s
    E(d, x, y, 0.7 * k, 0.24 * k, (250, 250, 255), 5)
    for i in range(3):
        E(d, x - 0.25 * k + i * 0.25 * k, y - 0.06 * k, 0.15 * k, 0.09 * k, VEG[(seed + i) % 5], 3)


def draw_skyline(d, base, kind="ny", col=(110, 130, 180)):
    """simple generic city skyline silhouettes (no real landmarks)."""
    xs = [(0, 300), (90, 520), (180, 380), (260, 640), (360, 420), (460, 560), (560, 340), (650, 700), (760, 460), (860, 600), (960, 380)]
    if kind == "la":
        xs = [(0, 200), (120, 260), (240, 380), (360, 300), (480, 420), (600, 240), (720, 320), (840, 220), (960, 280)]
    for i, (x, h) in enumerate(xs):
        d.rectangle([S(x), S(base - h), S(x + 110), S(base)], fill=tint(col, 0.9 + 0.1 * (i % 2)), outline=INK, width=int(S(4)))
        for r in range(int(h / 70)):
            for c in range(2):
                d.rectangle([S(x + 20 + c * 45), S(base - h + 25 + r * 70), S(x + 45 + c * 45), S(base - h + 55 + r * 70)], fill=(255, 236, 160))


def draw_palm(d, x, base, h=420, t=0.0):
    sway = 10 * math.sin(t * 1.3)
    top = (x + 30 + sway, base - h)
    thick(d, [(x, base), (x + 15, base - h * 0.5), top], (170, 120, 80), 26, 5)
    for i in range(6):
        a = -math.pi / 2 + (i - 2.5) * 0.55 + 0.05 * math.sin(t * 1.3 + i)
        pts = [top, (top[0] + math.cos(a) * 90, top[1] + math.sin(a) * 60 - 10), (top[0] + math.cos(a) * 170, top[1] + math.sin(a) * 80 + 40)]
        thick(d, pts, (70, 160, 90), 22, 4)
