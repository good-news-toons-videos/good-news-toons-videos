"""Cast for ep035 (WHO: better water, sanitation and hygiene saved ~3.8 million lives since 2000, Dec 2026).
Reference notes (refs/episodes/ep035.md): a wall tap with a lever handle and a running stream, a white toilet (bowl, seat,
cistern), a bar of soap with suds, a simplified globe and a simplified outline of India. Original flat designs."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

WATER = (90, 180, 255)
WATER_L = (170, 220, 255)
PORCELAIN = (250, 252, 255)
SOAP = (255, 190, 210)


def draw_droplet(d, x, y, s=1.0, open_=1.0, expr="happy", arms=0.0, t=0.0, look=(0.0, 0.0)):
    """a water-drop character (series sidekick prop for water stories). (x, y) = bottom of the drop. arms 0..1 cheer."""
    k = 100 * s
    cy = y - 0.62 * k
    for sx in (-1, 1):   # little arms
        a = math.radians(-30 - 80 * arms) if sx > 0 else math.radians(-150 + 80 * arms)
        hx, hy = x + sx * 0.5 * k, cy + 0.05 * k
        thick(d, [(hx, hy), (hx + math.cos(a) * 0.35 * k * (1 if sx > 0 else 1), hy + math.sin(a) * 0.35 * k)], WATER, 0.09 * k, 4 * s)
    poly(d, [(x, y - 1.55 * k), (x + 0.42 * k, y - 0.9 * k), (x - 0.42 * k, y - 0.9 * k)], WATER, 6 * s)
    E(d, x, cy, 0.6 * k, 0.62 * k, WATER, 6 * s)
    poly(d, [(x, y - 1.48 * k), (x + 0.36 * k, y - 0.92 * k), (x - 0.36 * k, y - 0.92 * k)], WATER, 0)
    E(d, x - 0.25 * k, cy - 0.25 * k, 0.1 * k, 0.16 * k, WATER_L, 0)
    draw_eyes(d, x, cy - 0.05 * k, 0.11 * k, open_, look=look, gap=0.36 * k, expr=expr)
    if expr in ("happy", "joy", "wow"):
        d.arc([S(x - 0.15 * k), S(cy + 0.08 * k), S(x + 0.15 * k), S(cy + 0.3 * k)], 20, 160, fill=INK, width=max(2, int(S(5 * s))))


def draw_tap(d, x, y, s=1.0, t=0.0, flow=1.0):
    """wall tap seen from the side: pipe from the left wall, spout pointing down at (x, y), red lever on top."""
    k = 100 * s
    d.rounded_rectangle([S(x - 1.6 * k), S(y - 0.75 * k), S(x + 0.2 * k), S(y - 0.4 * k)], radius=S(0.12 * k), fill=(196, 206, 222), outline=INK, width=int(S(6)))
    d.rounded_rectangle([S(x - 0.18 * k), S(y - 0.75 * k), S(x + 0.18 * k), S(y)], radius=S(0.1 * k), fill=(196, 206, 222), outline=INK, width=int(S(6)))
    d.rounded_rectangle([S(x - 0.75 * k), S(y - 1.15 * k), S(x - 0.45 * k), S(y - 0.72 * k)], radius=S(0.06 * k), fill=(240, 80, 90), outline=INK, width=int(S(5)))
    if flow > 0:
        w = 0.16 * k * flow
        d.rounded_rectangle([S(x - w), S(y), S(x + w), S(y + 1.6 * k)], radius=S(w), fill=WATER)
        for i in range(4):
            yy = y + ((t * 2 + i / 4) % 1.0) * 1.5 * k
            LN(d, [(x - w * 0.4, yy), (x - w * 0.4, yy + 0.12 * k)], WATER_L, 4)


def draw_toilet(d, x, base, s=1.0):
    """simple white toilet, three-quarter: cistern, seat, bowl, pedestal."""
    k = 100 * s
    d.rounded_rectangle([S(x - 0.75 * k), S(base - 2.6 * k), S(x + 0.15 * k), S(base - 1.55 * k)], radius=S(0.1 * k), fill=PORCELAIN, outline=INK, width=int(S(6)))
    d.rounded_rectangle([S(x - 0.55 * k), S(base - 2.75 * k), S(x - 0.25 * k), S(base - 2.62 * k)], radius=S(0.05 * k), fill=(200, 206, 220), outline=INK, width=int(S(4)))
    poly(d, [(x - 0.45 * k, base - 1.0 * k), (x + 0.35 * k, base - 1.0 * k), (x + 0.25 * k, base), (x - 0.35 * k, base)], PORCELAIN, 6)
    E(d, x + 0.05 * k, base - 1.3 * k, 0.95 * k, 0.32 * k, PORCELAIN, 6)
    E(d, x + 0.05 * k, base - 1.36 * k, 0.75 * k, 0.2 * k, WATER_L, 4)
    d.rectangle([S(x - 0.9 * k), S(base - 1.62 * k), S(x + 1.0 * k), S(base - 1.5 * k)], fill=(232, 236, 246), outline=INK, width=int(S(5)))


def draw_soap(d, x, y, s=1.0, t=0.0, suds=1.0):
    k = 100 * s
    d.rounded_rectangle([S(x - 0.7 * k), S(y - 0.4 * k), S(x + 0.7 * k), S(y + 0.4 * k)], radius=S(0.25 * k), fill=SOAP, outline=INK, width=int(S(6)))
    E(d, x - 0.3 * k, y - 0.15 * k, 0.25 * k, 0.08 * k, tint(SOAP, 1.1), 0)
    for i in range(6):
        u = (t * 0.5 + i / 6) % 1.0
        bx = x - 0.6 * k + rnd(90, i) * 1.2 * k + 10 * math.sin(t * 2 + i)
        by = y - 0.4 * k - u * 0.9 * k
        r = (0.07 + 0.08 * rnd(91, i)) * k * suds * min(1, 5 * (1 - u))
        if r > 1:
            E(d, bx, by, r, r, (240, 250, 255), 3)


def draw_globe(d, x, y, r, t=0.0):
    E(d, x, y, r, r, (110, 190, 240), 7)
    lands = [(-0.3, -0.3, 0.32, 0.22), (0.25, -0.1, 0.28, 0.4), (-0.25, 0.35, 0.2, 0.25), (0.45, 0.45, 0.16, 0.1)]
    for i, (u, v, a, b) in enumerate(lands):
        uu = ((u + t * 0.08 + 1) % 2) - 1
        if abs(uu) < 0.8:
            E(d, x + uu * r, y + v * r, a * r * (1 - abs(uu) * 0.5), b * r, (120, 200, 120), 0)
    d.arc([S(x - r), S(y - r), S(x + r), S(y + r)], 0, 360, fill=INK, width=int(S(7)))


INDIA = [(0.36, 0.00), (0.50, 0.04), (0.47, 0.14), (0.62, 0.22), (0.80, 0.20), (0.98, 0.18), (1.00, 0.28), (0.86, 0.34),
         (0.80, 0.42), (0.66, 0.46), (0.60, 0.60), (0.50, 0.78), (0.42, 1.00), (0.34, 0.84), (0.28, 0.62), (0.22, 0.46),
         (0.04, 0.42), (0.00, 0.34), (0.16, 0.28), (0.22, 0.16), (0.30, 0.10)]


def draw_india(d, cx, cy, w, fill=(255, 196, 110)):
    """simplified outline of India (illustrative)."""
    h = w * 1.1
    pts = [(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in INDIA]
    d.polygon([(S(x + 10), S(y + 14)) for x, y in pts], fill=INK)
    poly(d, pts, fill, 8)
    return pts


def draw_bars(d, x, base, vals, labels, w=150, gap=90, hmax=700, cols=((170, 176, 196), (61, 190, 110)), size=44):
    """vertical bars (values 0..1 of hmax) with labels under them."""
    for i, (v, lab) in enumerate(zip(vals, labels)):
        bx = x + i * (w + gap)
        h = hmax * max(0.0, v)
        if h > 4:
            d.rounded_rectangle([S(bx), S(base - h), S(bx + w), S(base)], radius=S(16), fill=cols[i % len(cols)], outline=INK, width=int(S(7)))
        text_center(d, bx + w / 2, base + 50, lab, size)


def draw_pie(d, cx, cy, r, frac, col=(61, 190, 110), rest=(214, 220, 236)):
    E(d, cx + 8, cy + 12, r, r, INK, 0)
    E(d, cx, cy, r, r, rest, 7)
    if frac > 0.001:
        d.pieslice([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], -90, -90 + 360 * frac, fill=col, outline=INK, width=int(S(7)))
