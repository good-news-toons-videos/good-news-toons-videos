"""Cast for ep033 (NASA's Nancy Grace Roman Space Telescope first images, Dec 2026). Original flat designs.
Reference notes (refs/episodes/ep033.md): Roman is a barrel-shaped observatory whose outer barrel blocks sunlight, with a
flat solar-array sun shield along one side, a hinged aperture cover at the top and the spacecraft bus at the bottom;
its primary mirror is 2.4 m, the same size as Hubble's. Hubble: a long silver cylinder with two solar-panel wings and an
aperture door."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

SILVER = (226, 230, 240)
SILVER_D = (176, 184, 204)
CELL = (58, 86, 170)
CELL_L = (96, 130, 220)
GOLD = (240, 186, 70)

_BG = {}


def space_bg(seed=33, top=(10, 12, 40), bot=(40, 26, 84)):
    """cached deep-space backdrop (stars + soft nebula haze)."""
    key = (seed, top, bot)
    if key in _BG:
        return _BG[key]
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    r = random.Random(seed)
    for _ in range(240):
        x, y, rr = r.uniform(0, 1080), r.uniform(0, 1920), r.choice([1.5, 2, 2.5, 3, 4])
        a = r.randint(150, 255)
        d.ellipse([S(x - rr), S(y - rr), S(x + rr), S(y + rr)], fill=(a, a, min(255, a + 20)))
    neb = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); nd = ImageDraw.Draw(neb)
    for (x, y, rr, col) in [(200, 500, 320, (120, 60, 200, 60)), (900, 1300, 380, (40, 120, 220, 55))]:
        nd.ellipse([S(x - rr), S(y - rr), S(x + rr), S(y + rr)], fill=col)
    img.alpha_composite(neb.filter(ImageFilter.GaussianBlur(S(90))))
    _BG[key] = img
    return img


def draw_roman(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), cover=1.0, tilt=0.0):
    """Roman, three-quarter side view, upright. (x, y) = centre of the barrel. cover 0..1 opens the aperture lid.
    A friendly face sits on the barrel (series style: spacecraft are characters)."""
    k = 100 * s
    bw, bh = 1.15 * k, 3.0 * k
    top, bot = y - bh / 2, y + bh / 2
    # solar-array sun shield: flat panels standing along the left (sun) side
    sx0 = x - bw - 0.75 * k
    poly(d, [(sx0, top + 0.25 * k), (x - bw + 0.05 * k, top + 0.05 * k), (x - bw + 0.05 * k, bot - 0.1 * k), (sx0, bot - 0.35 * k)], CELL, 6)
    for i in range(1, 6):
        yy0 = top + 0.25 * k + (bot - top - 0.6 * k) * i / 6
        LN(d, [(sx0 + 4, yy0), (x - bw + 0.02 * k, yy0 - 0.2 * k)], CELL_L, 3 * s)
    LN(d, [(sx0 + 0.37 * k, top + 0.18 * k), (sx0 + 0.37 * k, bot - 0.22 * k)], CELL_L, 3 * s)
    # barrel
    d.rectangle([S(x - bw), S(top), S(x + bw), S(bot)], fill=SILVER)
    LN(d, [(x - bw, top), (x - bw, bot)], INK, 7 * s); LN(d, [(x + bw, top), (x + bw, bot)], INK, 7 * s)
    for i in range(1, 4):   # barrel ribs
        yy = top + bh * i / 4
        d.arc([S(x - bw), S(yy - 0.25 * k), S(x + bw), S(yy + 0.25 * k)], 0, 180, fill=SILVER_D, width=int(S(4 * s)))
    # spacecraft bus at the bottom (gold foil) + antenna dish
    d.rounded_rectangle([S(x - bw - 0.05 * k), S(bot - 0.15 * k), S(x + bw + 0.05 * k), S(bot + 0.55 * k)], radius=S(0.12 * k),
                        fill=GOLD, outline=INK, width=int(S(6 * s)))
    for i in range(3):
        LN(d, [(x - bw + 0.4 * k + i * 0.7 * k, bot - 0.1 * k), (x - bw + 0.35 * k + i * 0.7 * k, bot + 0.5 * k)], tint(GOLD, 0.85), 3 * s)
    E(d, x + bw + 0.3 * k, bot + 0.45 * k, 0.28 * k, 0.12 * k, SILVER, 5 * s)
    LN(d, [(x + bw, bot + 0.3 * k), (x + bw + 0.3 * k, bot + 0.42 * k)], INK, 5 * s)
    # top rim + opening + hinged aperture cover
    E(d, x, top, bw, 0.32 * k, (40, 48, 80), 7 * s)
    E(d, x, top, bw * 0.78, 0.22 * k, (20, 26, 50), 0)
    ang = -1.35 * cover   # lid swings up from the left hinge
    hx, hy = x - bw, top
    L = 2 * bw
    ex, ey = hx + L * math.cos(ang), hy + L * math.sin(ang)
    # the cover is a wide round plate: draw it as a flattened disc rotated about the hinge
    nx, ny = -math.sin(ang), math.cos(ang)
    plate = []
    for i in range(24):
        a2 = 2 * math.pi * i / 24
        u, v = (1 + math.cos(a2)) * L / 2, math.sin(a2) * 0.16 * k
        plate.append((hx + math.cos(ang) * u + nx * v, hy + math.sin(ang) * u + ny * v))
    poly(d, plate, SILVER_D, 6 * s)
    LN(d, [(hx, hy), (hx + math.cos(ang) * L, hy + math.sin(ang) * L)], SILVER, 4 * s)
    # face
    fy = y - 0.35 * k
    if expr != "none":
        draw_eyes(d, x + 0.05 * k, fy, 0.24 * k, open_=open_, look=look, gap=0.9 * k, expr=expr)
        if expr in ("happy", "joy"):
            d.arc([S(x - 0.22 * k), S(fy + 0.25 * k), S(x + 0.32 * k), S(fy + 0.55 * k)], 20, 160, fill=INK, width=int(S(6 * s)))
        elif expr == "wow":
            E(d, x + 0.05 * k, fy + 0.45 * k, 0.12 * k, 0.15 * k, INK, 0)
    # gold label band
    d.rectangle([S(x - bw + 4), S(y + 0.55 * k), S(x + bw - 4), S(y + 0.78 * k)], fill=GOLD)


def draw_hubble(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0)):
    """Hubble-like observatory, lying horizontal: long silver cylinder, two solar wings, aperture door at the right."""
    k = 100 * s
    for sy in (-1, 1):   # solar wings
        wy = y + sy * 1.3 * k
        d.rectangle([S(x - 1.6 * k), S(wy - 0.42 * k), S(x + 0.2 * k), S(wy + 0.42 * k)], fill=CELL, outline=INK, width=int(S(5 * s)))
        for i in range(1, 5):
            LN(d, [(x - 1.6 * k + i * 0.36 * k, wy - 0.42 * k), (x - 1.6 * k + i * 0.36 * k, wy + 0.42 * k)], CELL_L, 3 * s)
        LN(d, [(x - 0.7 * k, y + sy * 0.5 * k), (x - 0.7 * k, wy - sy * 0.42 * k)], INK, 5 * s)
    d.rounded_rectangle([S(x - 2.2 * k), S(y - 0.6 * k), S(x + 1.8 * k), S(y + 0.6 * k)], radius=S(0.3 * k), fill=SILVER, outline=INK, width=int(S(6 * s)))
    for i in range(1, 5):
        LN(d, [(x - 2.2 * k + i * 0.8 * k, y - 0.6 * k), (x - 2.2 * k + i * 0.8 * k, y + 0.6 * k)], SILVER_D, 3 * s)
    poly(d, [(x + 1.8 * k, y - 0.6 * k), (x + 2.4 * k, y - 1.0 * k), (x + 2.5 * k, y - 0.85 * k), (x + 1.85 * k, y - 0.4 * k)], SILVER, 5 * s)
    if expr != "none":
        draw_eyes(d, x - 0.2 * k, y - 0.08 * k, 0.17 * k, open_=open_, look=look, gap=0.62 * k, expr=expr)
        d.arc([S(x - 0.4 * k), S(y + 0.1 * k), S(x + 0.0 * k), S(y + 0.36 * k)], 20, 160, fill=INK, width=int(S(5 * s)))


def milky_core(img, cx, cy, w, h, t=0.0, reveal=1.0, seed=7, n=900):
    """dense star field + glowing bulge (crowded centre of the Milky Way); reveal 0..1 wipes it in left to right."""
    key = ("core", cx, cy, w, h)
    if key not in _BG:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.ellipse([S(cx - w * 0.45), S(cy - h * 0.22), S(cx + w * 0.45), S(cy + h * 0.22)], fill=(255, 210, 150, 120))
        _BG[key] = lay.filter(ImageFilter.GaussianBlur(S(60)))
    img.alpha_composite(_BG[key])
    d = ImageDraw.Draw(img)
    r = random.Random(seed)
    for i in range(n):
        u = r.random()
        if u > reveal:
            continue
        gx = cx - w / 2 + u * w
        gy = cy + r.gauss(0, h * 0.16) * (1.2 - abs(u - 0.5))
        rr = r.choice([1.5, 2, 2, 2.5, 3, 4])
        tw = 0.7 + 0.3 * math.sin(t * 2.5 + i)
        col = r.choice([(255, 240, 220), (255, 214, 170), (200, 220, 255), (255, 250, 240)])
        col = tuple(int(c * tw) for c in col)
        d.ellipse([S(gx - rr), S(gy - rr), S(gx + rr), S(gy + rr)], fill=col)
    for i in range(10):   # dark dust lanes
        u = (i + 0.5) / 10
        if u > reveal:
            continue
        E(d, cx - w / 2 + u * w, cy + 18 * math.sin(i * 1.3), 54, 5, (110, 80, 80), 0)


def draw_nebula(img, cx, cy, r, kind="orion", t=0.0, a=1.0):
    """soft glowing cloud. orion: pink/violet with a bright blue-white core; carina: orange-brown with dark pillars."""
    key = ("neb", cx, cy, r, kind)
    if key not in _BG:
        _BG[key] = _nebula_layer(img.size, cx, cy, r, kind)
    lay = _BG[key]
    if a < 0.99:
        lay = lay.copy(); lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(lay)
    _nebula_front(img, cx, cy, r, kind, t)


def _nebula_layer(size, cx, cy, r, kind):
    lay = Image.new("RGBA", size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    if kind == "orion":
        blobs = [(0, 0, 1.0, (230, 90, 160)), (-0.4, -0.2, 0.7, (150, 90, 230)), (0.35, 0.25, 0.6, (255, 140, 170)), (0.05, -0.05, 0.35, (200, 230, 255))]
    else:
        blobs = [(0, 0, 1.0, (230, 140, 80)), (-0.35, 0.2, 0.7, (200, 100, 70)), (0.4, -0.25, 0.6, (250, 190, 110)), (0.1, 0.4, 0.4, (120, 170, 230))]
    for dx, dy, rr, col in blobs:
        ld.ellipse([S(cx + dx * r - rr * r), S(cy + dy * r - rr * r * 0.8), S(cx + dx * r + rr * r), S(cy + dy * r + rr * r * 0.8)],
                   fill=col + (150,))
    return lay.filter(ImageFilter.GaussianBlur(S(r * 0.18)))


def _nebula_front(img, cx, cy, r, kind, t):
    d = ImageDraw.Draw(img)
    if kind == "carina":   # dark dusty pillars
        for i, (px, h) in enumerate([(-0.3, 0.7), (0.05, 0.95), (0.35, 0.6)]):
            bx = cx + px * r
            poly(d, [(bx - 0.12 * r, cy + 0.9 * r), (bx - 0.05 * r, cy + 0.9 * r - h * r), (bx + 0.06 * r, cy + 0.9 * r - h * r * 0.9),
                     (bx + 0.13 * r, cy + 0.9 * r)], (92, 56, 46), 0)
    r_ = random.Random(int(r))
    for i in range(30):
        x = cx + r_.uniform(-r, r); y = cy + r_.uniform(-r * 0.8, r * 0.8)
        rr = r_.choice([2, 3, 4]) * (0.8 + 0.2 * math.sin(t * 3 + i))
        d.ellipse([S(x - rr), S(y - rr), S(x + rr), S(y + rr)], fill=(255, 250, 240))


def draw_mini_galaxy(d, x, y, r, ang=0.0, col=(255, 226, 170), kind=0):
    """a small galaxy: spiral (kind 0) or elliptical (kind 1) smudge."""
    if kind == 1:
        E(d, x, y, r, r * 0.65, tint(col, 0.9), 0)
        E(d, x, y, r * 0.5, r * 0.32, (255, 250, 230), 0)
        return
    for j in range(2):
        pts = []
        for i in range(14):
            a = ang + j * math.pi + i * 0.35
            rr = r * i / 14
            pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr * 0.55))
        LN(d, pts, col, max(2, r * 0.16))
    E(d, x, y, r * 0.25, r * 0.18, (255, 250, 230), 0)


def draw_coronagraph(img, cx, cy, r, block=1.0, t=0.0):
    """a bright star with diffraction spikes; block 0..1 slides a dark mask over it and the glare fades."""
    glare = 1 - 0.85 * block
    gq = round(glare * 24) / 24
    key = ("cg", cx, cy, r, gq)
    if key not in _BG:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        R = r * (3.2 * gq + 0.6)
        ld.ellipse([S(cx - R), S(cy - R), S(cx + R), S(cy + R)], fill=(255, 250, 220, int(200 * gq)))
        _BG[key] = lay.filter(ImageFilter.GaussianBlur(S(r * 0.8)))
    img.alpha_composite(_BG[key])
    d = ImageDraw.Draw(img)
    sp = r * (4.5 * glare + 0.5)
    for a in (0, math.pi / 2):
        LN(d, [(cx - math.cos(a) * sp, cy - math.sin(a) * sp), (cx + math.cos(a) * sp, cy + math.sin(a) * sp)], (255, 250, 230), 6)
    E(d, cx, cy, r * 0.6, r * 0.6, (255, 255, 240), 0)
    if block > 0:
        mx = cx + (1 - ease_out(block)) * 600
        E(d, mx, cy, r * 1.1, r * 1.1, (16, 18, 32), 6)
    # faint neighbours that show up once the glare is gone
    for i, (dx, dy) in enumerate([(2.4, -1.6), (-2.2, 2.0), (3.2, 1.6), (-1.6, -2.4)]):
        if block > 0.6:
            a = (block - 0.6) / 0.4
            rr = (13 + 3 * math.sin(t * 2 + i)) * a
            E(d, cx + dx * r, cy + dy * r, rr, rr, (190, 220, 255), 0)


def draw_l2_path(d, x0, y0, x1, y1, u, col=(255, 236, 160)):
    """dotted arc from Earth to the L2 spot, drawn up to u."""
    n = 30
    for i in range(int(n * clamp(u))):
        v = i / n
        x = x0 + (x1 - x0) * v
        y = y0 + (y1 - y0) * v - 160 * math.sin(math.pi * v)
        E(d, x, y, 7, 7, col, 0)
