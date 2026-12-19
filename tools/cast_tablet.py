"""Cast for ep037 (Erra Epic: ~120 lost lines recovered with the Electronic Babylonian Library, Dec 2026).
Reference notes (refs/episodes/ep037.md): Neo-Babylonian clay tablets are rectangular, slightly pillow-shaped, tan to
reddish-brown fired/unfired clay, covered in rows of small wedge-shaped (cuneiform) impressions separated by ruled lines;
broken tablets have jagged edges and missing chunks; fragments can be thumb-sized. Original flat designs."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

CLAY = (206, 160, 112)
CLAY_D = (170, 124, 84)
CLAY_L = (226, 186, 140)


def wedge(d, x, y, s=1.0, ang=0.0, col=None):
    """one cuneiform wedge: a small triangle head with a tail."""
    col = col or CLAY_D
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    d.polygon([(S(p[0]), S(p[1])) for p in (R(0, -6 * s), R(0, 6 * s), R(10 * s, 0))], fill=tint(col, 0.75))
    LN(d, [R(8 * s, 0), R(24 * s, 0)], tint(col, 0.75), 3 * s)


def tablet_rows(d, x0, y0, w, rows, row_h=46, seed=1, s=1.0, lit=None, missing=(), glow_rows=()):
    """rows of cuneiform on a tablet face; rows in `missing` are left blank; rows in glow_rows draw in gold."""
    for r in range(rows):
        y = y0 + r * row_h
        LN(d, [(x0, y + row_h * 0.5), (x0 + w, y + row_h * 0.5)], tint(CLAY, 0.9), 2)
        if r in missing:
            continue
        x = x0 + 8
        i = 0
        while x < x0 + w - 30:
            a = [0.0, math.pi / 2, -0.6, 0.0, 0.0][int(rnd(seed + r, i) * 5)]
            col = (250, 210, 90) if r in glow_rows else None
            wedge(d, x, y + row_h * 0.25, s, a, col=col)
            x += (26 + 18 * rnd(seed + 50 + r, i)) * s
            i += 1


def draw_tablet(d, cx, cy, w, h, rows=12, seed=3, missing=(), glow_rows=(), holes=(), tilt=0.0):
    """a whole clay tablet (front view). holes = [(u, v, r)] jagged missing chunks (0..1 coords)."""
    d.rounded_rectangle([S(cx - w / 2 + 12), S(cy - h / 2 + 16), S(cx + w / 2 + 12), S(cy + h / 2 + 16)], radius=S(40), fill=INK)
    d.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], radius=S(40), fill=CLAY, outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(cx - w / 2 + 14), S(cy - h / 2 + 14), S(cx + w / 2 - 14), S(cy - h / 2 + 40)], radius=S(20), fill=CLAY_L)
    tablet_rows(d, cx - w / 2 + 40, cy - h / 2 + 50, w - 80, rows, (h - 100) / rows, seed=seed, missing=missing, glow_rows=glow_rows)
    for i, (u, v, r) in enumerate(holes):
        hx, hy = cx - w / 2 + u * w, cy - h / 2 + v * h
        pts = [(hx + math.cos(a) * r * (0.75 + 0.35 * rnd(seed + 7, i * 10 + j)), hy + math.sin(a) * r * (0.75 + 0.35 * rnd(seed + 8, i * 10 + j)))
               for j, a in enumerate([k * 2 * math.pi / 9 for k in range(9)])]
        poly(d, pts, (60, 46, 40), 6)


def draw_shard(d, x, y, r, seed=0, ang=0.0, glow=0.0, rows=3):
    """a small broken fragment with a few wedges on it."""
    pts = []
    for j in range(7):
        a = ang + j * 2 * math.pi / 7
        rr = r * (0.7 + 0.4 * rnd(seed, j))
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr * 0.85))
    if glow > 0:
        E(d, x, y, r * (1.3 + 0.2 * glow), r * (1.2 + 0.2 * glow), (255, 230, 140), 0)
    poly(d, pts, CLAY, 6)
    for k in range(rows):
        for m in range(2):
            wedge(d, x - r * 0.45 + m * r * 0.45, y - r * 0.4 + k * r * 0.35, 0.7 * r / 60, 0.0 if (k + m) % 2 else math.pi / 2)


def draw_stylus_hand(d, x, y, s=1.0, press=0.0, skin=(226, 170, 128), sleeve=(240, 220, 170)):
    """a hand coming in from the right holding a reed stylus whose tip is at (x, y); press 0..1 pushes it in."""
    k = 100 * s
    tip = (x, y + 8 * press)
    end = (tip[0] + 1.4 * k, tip[1] - 1.1 * k)
    thick(d, [tip, end], (214, 190, 120), 0.09 * k, 4 * s)
    hx, hy = tip[0] + 0.75 * k, tip[1] - 0.6 * k          # the hand grips the stylus a little above the tip
    thick(d, [(hx + 1.6 * k, hy + 0.6 * k), (hx + 0.35 * k, hy + 0.12 * k)], sleeve, 0.55 * k, 6 * s)
    E(d, hx, hy, 0.3 * k, 0.24 * k, skin, 6 * s)
    E(d, hx - 0.18 * k, hy + 0.12 * k, 0.12 * k, 0.09 * k, skin, 4 * s)


def draw_museum_shelf(d, x0, x1, base, rows=3, seed=5, dust=0.0):
    """storeroom shelves with cardboard boxes and tablet fragments."""
    h = 280
    for r in range(rows + 1):
        y = base - r * h
        d.rectangle([S(x0), S(y - 18), S(x1), S(y)], fill=(150, 110, 80), outline=INK, width=int(S(4)))
    for x in (x0, x1):
        d.rectangle([S(x - 12), S(base - rows * h - 30), S(x + 12), S(base)], fill=(120, 86, 62), outline=INK, width=int(S(4)))
    for r in range(rows):
        y = base - r * h - 18
        x = x0 + 30; i = 0
        while x < x1 - 140:
            if rnd(seed + r, i) < 0.55:
                w = 150 + 40 * rnd(seed + 20 + r, i)
                d.rectangle([S(x), S(y - 140), S(x + w), S(y)], fill=(214, 176, 126), outline=INK, width=int(S(5)))
                d.rectangle([S(x + w * 0.3), S(y - 100), S(x + w * 0.7), S(y - 70)], fill=(250, 244, 226), outline=INK, width=int(S(3)))
                x += w + 20
            else:
                draw_shard(d, x + 50, y - 40, 40, seed=seed + i + r, rows=2)
                x += 110
            i += 1


def draw_laptop(d, x, y, s=1.0):
    k = 100 * s
    d.rounded_rectangle([S(x - 2.2 * k), S(y - 2.8 * k), S(x + 2.2 * k), S(y)], radius=S(0.15 * k), fill=(60, 66, 90), outline=INK, width=int(S(7)))
    d.rounded_rectangle([S(x - 2.0 * k), S(y - 2.6 * k), S(x + 2.0 * k), S(y - 0.2 * k)], radius=S(0.08 * k), fill=(30, 36, 60))
    poly(d, [(x - 2.6 * k, y), (x + 2.6 * k, y), (x + 2.9 * k, y + 0.35 * k), (x - 2.9 * k, y + 0.35 * k)], (176, 184, 204), 7)
    return (x - 2.0 * k, y - 2.6 * k, x + 2.0 * k, y - 0.2 * k)


def draw_puzzle_box(d, x, y, s=1.0, t=0.0):
    """a jigsaw box whose lid picture is blank except for a big question mark."""
    k = 100 * s
    poly(d, [(x - 2.0 * k, y - 1.2 * k), (x + 2.0 * k, y - 1.2 * k), (x + 2.4 * k, y - 0.6 * k), (x - 1.6 * k, y - 0.6 * k)], (240, 236, 226), 6)
    d.rectangle([S(x - 1.6 * k), S(y - 0.6 * k), S(x + 2.4 * k), S(y + 1.0 * k)], fill=(255, 196, 70), outline=INK, width=int(S(7)))
    d.rectangle([S(x - 1.3 * k), S(y - 0.35 * k), S(x + 2.1 * k), S(y + 0.75 * k)], fill=(250, 250, 252), outline=INK, width=int(S(5)))
    text_center(d, x + 0.4 * k, y + 0.2 * k, "?", 1.0 * k, fill=(190, 196, 214))


def draw_progress(d, x, y, w, h, frac, col=(61, 190, 110), label=None):
    d.rounded_rectangle([S(x), S(y), S(x + w), S(y + h)], radius=S(h / 2), fill=(226, 220, 210), outline=INK, width=int(S(7)))
    if frac > 0.02:
        d.rounded_rectangle([S(x), S(y), S(x + max(h, w * frac)), S(y + h)], radius=S(h / 2), fill=col, outline=INK, width=int(S(7)))
    if label:
        text_center(d, x + w / 2, y + h / 2, label, h * 0.55)
