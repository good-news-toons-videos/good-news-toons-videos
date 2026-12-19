"""Cast for ep038 (Germany: renewables cover a record 58.6% of 2026 electricity use). Original flat designs.
Reference notes (refs/episodes/ep038.md): modern onshore wind turbine = tall white tubular tower, a nacelle on top, a hub
and exactly THREE long slender blades (rotor diameter ~60% of hub height, e.g. Enercon E70: 71 m rotor on a 114 m tower);
offshore turbines stand on a yellow transition piece above the sea; a simplified outline of Germany."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

TOWER = (244, 246, 250)
TOWER_D = (206, 212, 226)


def draw_turbine(d, x, base, h=600, t=0.0, speed=0.25, phase=0.0, offshore=False, face=False, open_=1.0, expr="happy"):
    """three-bladed wind turbine; rotor turns `speed` turns per second (kept < 1.5 so it never strobes)."""
    hub = (x, base - h)
    w0, w1 = h * 0.045, h * 0.02
    poly(d, [(x - w0, base), (x + w0, base), (x + w1, base - h), (x - w1, base - h)], TOWER, 5)
    LN(d, [(x + w0 * 0.4, base - 6), (x + w1 * 0.4, base - h + 6)], TOWER_D, 3)
    if offshore:
        d.rectangle([S(x - w0 * 1.3), S(base - h * 0.08), S(x + w0 * 1.3), S(base)], fill=(255, 206, 60), outline=INK, width=int(S(4)))
    d.rounded_rectangle([S(x - h * 0.06), S(hub[1] - h * 0.035), S(x + h * 0.08), S(hub[1] + h * 0.035)], radius=S(h * 0.02), fill=TOWER, outline=INK, width=int(S(5)))
    L = h * 0.6
    a0 = 2 * math.pi * (t * speed + phase)
    for i in range(3):
        a = a0 + i * 2 * math.pi / 3
        ca, sa = math.cos(a), math.sin(a)
        nx, ny = -sa, ca
        tip = (hub[0] + ca * L, hub[1] + sa * L)
        root1 = (hub[0] + nx * h * 0.022, hub[1] + ny * h * 0.022)
        root2 = (hub[0] - nx * h * 0.012, hub[1] - ny * h * 0.012)
        mid = (hub[0] + ca * L * 0.3 + nx * h * 0.03, hub[1] + sa * L * 0.3 + ny * h * 0.03)
        poly(d, [root1, mid, tip, root2], TOWER, 4)
    E(d, hub[0], hub[1], h * 0.035, h * 0.035, TOWER_D, 4)
    if face:
        draw_eyes(d, x, base - h * 0.55, h * 0.03, open_, gap=h * 0.07, expr=expr)


def wind_farm(d, t, base=1250, n=6, x0=120, dx=170, h=420, seed=3, offshore=False):
    for i in range(n):
        hh = h * (0.75 + 0.35 * rnd(seed, i))
        draw_turbine(d, x0 + i * dx, base + 30 * rnd(seed + 1, i), hh, t=t, speed=0.18 + 0.1 * rnd(seed + 2, i), phase=rnd(seed + 3, i),
                     offshore=offshore)


def draw_sea(d, y, t, col=(70, 150, 220)):
    d.rectangle([0, S(y), SW, SH], fill=col)
    for i in range(10):
        xx = (i * 137 + t * 30) % 1200 - 60
        yy = y + 40 + (i % 4) * 90
        d.arc([S(xx), S(yy), S(xx + 80), S(yy + 30)], 200, 340, fill=(170, 214, 250), width=int(S(5)))


GER = [(0.30, 0.04), (0.40, 0.00), (0.47, 0.02), (0.50, 0.08), (0.62, 0.06), (0.72, 0.03), (0.86, 0.08), (0.92, 0.18),
       (0.95, 0.32), (0.98, 0.48), (0.92, 0.56), (0.86, 0.60), (0.78, 0.66), (0.86, 0.78), (0.90, 0.86), (0.78, 0.94),
       (0.62, 1.00), (0.44, 0.98), (0.32, 1.00), (0.18, 0.94), (0.14, 0.86), (0.12, 0.72), (0.04, 0.64), (0.06, 0.52),
       (0.02, 0.42), (0.08, 0.30), (0.16, 0.22), (0.20, 0.12), (0.28, 0.10)]


def germany_pts(cx, cy, w):
    h = w * 1.3
    return [(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in GER]


def draw_germany(d, img, cx, cy, w, fill_frac=0.0, base=(236, 226, 206), fill=(61, 190, 110)):
    """simplified Germany outline; the bottom `fill_frac` of it is filled green (a 'share' gauge)."""
    pts = germany_pts(cx, cy, w)
    d.polygon([(S(x + 10), S(y + 14)) for x, y in pts], fill=INK)
    poly(d, pts, base, 0)
    if fill_frac > 0:
        h = w * 1.3
        top = cy + h / 2 - h * fill_frac
        mask = Image.new("L", img.size, 0)
        ImageDraw.Draw(mask).polygon([(S(x), S(y)) for x, y in pts], fill=255)
        band = Image.new("L", img.size, 0)
        ImageDraw.Draw(band).rectangle([0, S(top), img.size[0], img.size[1]], fill=255)
        from PIL import ImageChops
        m = ImageChops.multiply(mask, band)
        layer = Image.new("RGBA", img.size, fill + (255,))
        img.paste(layer, (0, 0), m)
        d = ImageDraw.Draw(img)
    poly(d, pts, None, 8)
    return pts


def draw_plant(d, x, base, s=1.0, t=0.0, smoke=1.0, open_=1.0):
    """generic grey power plant (coal/gas): block + two stacks with soft puffs. Friendly, not a villain."""
    k = 100 * s
    d.rectangle([S(x - 1.6 * k), S(base - 1.4 * k), S(x + 1.6 * k), S(base)], fill=(170, 170, 184), outline=INK, width=int(S(6)))
    for sx in (-0.9, 0.5):
        d.rectangle([S(x + sx * k), S(base - 3.0 * k), S(x + sx * k + 0.5 * k), S(base - 1.4 * k)], fill=(190, 190, 204), outline=INK, width=int(S(6)))
        for i in range(3):
            u = (t * 0.3 + i / 3) % 1.0
            r = (0.25 + 0.35 * u) * k * smoke * min(1, 4 * (1 - u))
            if r > 2:
                E(d, x + sx * k + 0.25 * k + 0.4 * k * u, base - 3.1 * k - 1.2 * k * u, r, r * 0.8, (214, 214, 224), 0)
    for i in range(3):
        d.rectangle([S(x - 1.3 * k + i * 0.9 * k), S(base - 1.0 * k), S(x - 0.9 * k + i * 0.9 * k), S(base - 0.6 * k)], fill=(255, 236, 160), outline=INK, width=int(S(4)))
