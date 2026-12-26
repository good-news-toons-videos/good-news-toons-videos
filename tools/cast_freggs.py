"""Cast for ep041 (Hubble's frEGGs in the Northern Coalsack, Dec 2026). Refs: refs/episodes/ep041.md.
frEGG: a dense dark clump with a bulbous head whose edge glows red (ionised hydrogen) and one long thin tail pointing away from
the bright stars that carve it. Two bright stars (a smaller blue O star, a larger blue-white B supergiant). Cygnus = the Swan."""
import math
from PIL import Image, ImageDraw, ImageFilter
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd, glow
from rigkit import *

DK, DK2, RIM, RIM2 = (98, 64, 112), (128, 86, 138), (255, 84, 74), (255, 150, 120)
_BG = {}


def space(kind="deep"):
    if kind in _BG: return _BG[kind]
    top, bot = {"deep": ((12, 14, 46), (44, 28, 92)), "warm": ((26, 16, 52), (84, 34, 84)), "night": ((14, 20, 58), (60, 70, 130))}[kind]
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    neb = Image.new("RGBA", (SW // 4, SH // 4), (0, 0, 0, 0)); nd = ImageDraw.Draw(neb)
    for x, y, r, c in ((160, 520, 330, (150, 60, 170)), (900, 1250, 380, (50, 110, 210)), (820, 420, 240, (200, 70, 110))):
        lay = Image.new("RGBA", neb.size, c + (0,)); q = S(1) / 4
        ImageDraw.Draw(lay).ellipse([(x - r) * q, (y - r) * q, (x + r) * q, (y + r) * q], fill=c + (70,)); neb.alpha_composite(lay.filter(ImageFilter.GaussianBlur(44)))
    img.alpha_composite(neb.resize((SW, SH), Image.BICUBIC)); d = ImageDraw.Draw(img)
    for i in range(230):
        r = 1.5 + 2.4 * rnd(3, i) ** 3 * 1.6; a = int(150 + 105 * rnd(4, i)); E(d, rnd(1, i) * 1080, rnd(2, i) * 1920, r, r, (a, a, 255), 0)
    _BG[kind] = img; return img


def twinkle(d, t, n=16, seed=5):
    for i in range(n):
        k = 0.5 + 0.5 * math.sin(t * 2.2 + i * 2.1); r = 4 + 7 * k; x, y = rnd(seed, i) * 1080, 200 + rnd(seed + 1, i) * 1250
        poly(d, [(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], (255, 250, 220), 0)


def draw_fregg(img, x, y, s=1.0, ang=-1.2, t=0.0, open_=1.0, expr="happy", face=True, rim=1.0, inner=0.0, look=(0.0, 0.0), seed=0, glow_a=90, tail=1.0, fade=1.0):
    """(x, y) = head centre; ang = direction the TAIL points (screen radians). rim 0..1 red edge; inner 0..1 baby-star glow inside."""
    d = ImageDraw.Draw(img); k = 100 * s
    if rim > 0 and glow_a: glow(img, x, y, 1.25 * k, (255, 80, 90), int(glow_a * 0.8))
    ca, sa = math.cos(ang), math.sin(ang); d = ImageDraw.Draw(img)
    def P(u, v): return (x + (u * ca - v * sa) * k, y + (u * sa + v * ca) * k)
    sway = lambda u: 0.14 * math.sin(t * 1.6 + u * 1.7 + seed) * u
    n = 13; pts = [P(0.45 + 2.5 * tail * i / (n - 1), sway(0.4 + 2.2 * i / (n - 1))) for i in range(n)]
    ws = [k * (1.25 * (1 - i / (n - 1)) ** 1.5 + 0.05) for i in range(n)]
    br = 1 + 0.02 * math.sin(t * 2 + seed)
    lob = [(0.0, 0.0, 1.0), (0.35, 0.3, 0.72), (0.38, -0.3, 0.7), (-0.18, 0.28, 0.72), (-0.2, -0.26, 0.74)]
    if rim > 0:   # red rim on the side facing the stars (opposite the tail)
        c = tuple(int(DK2[j] + (RIM[j] - DK2[j]) * rim) for j in range(3)); g = 0.09 + 0.02 * math.sin(t * 3)
        _r = [EL(*P(u - 0.07, v), (r * br + g) * k * 0.86, (r * br + g) * k * 0.86, c) for u, v, r in lob]
        for sh in _r: E(d, sh[1], sh[2], sh[3] + 7 * s, sh[3] + 7 * s, RIM2 if rim > 0.7 else c, 0)
        for sh in _r: E(d, sh[1], sh[2], sh[3], sh[3], c, 0)
    merged(d, [CAP(pts, ws, DK)] + [EL(*P(u, v), r * br * 0.86 * k, r * br * 0.86 * k, DK) for u, v, r in lob], 0)
    for i in range(3):   # soft swirls
        a = 0.5 + i * 0.5; q = [P(0.1 + 0.62 * math.cos(b), (0.62 - 0.12 * i) * math.sin(b)) for b in [a + j * 0.14 for j in range(8)]]; LN(d, q, DK2, 9 * s)
    for i in range(4 if tail > 0.5 else 0): E(d, *P(0.75 + 0.5 * i, 0.16 * math.sin(i * 2 + t) * (1 - i / 5)), 0.07 * k, 0.05 * k, DK2, 0)
    if inner > 0:
        glow(img, x, y, 0.62 * k, (255, 220, 120), int(210 * inner)); d = ImageDraw.Draw(img)
        draw_babystar(d, x, y, 0.34 * s * (0.7 + 0.3 * inner), t, open_, expr)
    elif face:
        for ex in (-0.24, 0.24): eye(d, x + ex * k, y - 0.06 * k, 0.15 * k, open_, look, expr)
        smile(d, x, y + 0.2 * k, 0.13 * k, expr, 5 * s ** 0.5)
        for ex in (-0.42, 0.42): E(d, x + ex * k, y + 0.14 * k, 0.08 * k, 0.05 * k, (236, 110, 140), 0)


def draw_babystar(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", col=(255, 226, 110), rot=0.0):
    k = 100 * s; pts = []
    for i in range(10):
        r = k * (1.0 if i % 2 == 0 else 0.62) * (1 + 0.03 * math.sin(t * 3 + i)); a = -math.pi / 2 + i * math.pi / 5 + rot + 0.05 * math.sin(t * 1.5); pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    merged(d, [PG(spline(pts, 5, True), col)], 5 * max(0.6, s) ** 0.5)
    for ex in (-0.23, 0.23): eye(d, x + ex * k, y - 0.02 * k, 0.12 * k, open_, (0, 0), expr)
    smile(d, x, y + 0.2 * k, 0.11 * k, expr, 4 * s ** 0.5)
    for ex in (-0.42, 0.42): E(d, x + ex * k, y + 0.14 * k, 0.08 * k, 0.05 * k, (255, 150, 120), 0)


def draw_bigstar(img, x, y, r, t=0.0, col=(170, 214, 255), open_=1.0, expr="happy", blow=0.0, look=(0.4, -0.3)):
    glow(img, x, y, r * 1.7, col, 150); d = ImageDraw.Draw(img)
    for i in range(12):
        a = i * math.pi / 6 + t * 0.12; q = r * (1.28 + 0.1 * math.sin(t * 3 + i * 1.7))
        poly(d, [(x + r * 0.96 * math.cos(a - 0.13), y + r * 0.96 * math.sin(a - 0.13)), (x + q * math.cos(a), y + q * math.sin(a)), (x + r * 0.96 * math.cos(a + 0.13), y + r * 0.96 * math.sin(a + 0.13))], tint(col, 1.35), 0)
    E(d, x, y, r, r, col, 7); E(d, x - r * 0.3, y - r * 0.36, r * 0.26, r * 0.16, tint(col, 1.6), 0)
    for ex in (-0.3, 0.3): eye(d, x + ex * r, y - 0.05 * r, 0.16 * r, open_, look, expr)
    if blow > 0:
        E(d, x + 0.08 * r, y + 0.32 * r, 0.12 * r, 0.13 * r, INK, 0)
        for ex in (-0.5, 0.55): E(d, x + ex * r, y + 0.24 * r, 0.15 * r, 0.12 * r, (255, 150, 170), 0)
    else: smile(d, x, y + 0.26 * r, 0.16 * r, expr, 6)


def wind(d, x0, y0, x1, y1, t, n=9, spread=170, col=(170, 220, 255), a0=0.0, a1=1.0, seed=2, w=7):
    """streaks travelling from (x0, y0) toward (x1, y1); each grows, travels and shrinks (no pops)."""
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    for i in range(n):
        u = (t * 0.7 + rnd(seed, i)) % 1.0; off = (rnd(seed + 1, i) - 0.5) * 2 * spread * (0.4 + 0.6 * u); ln = 80 * math.sin(math.pi * u)
        q = a0 + (a1 - a0) * u; cx, cy = x0 + dx * q - uy * off, y0 + dy * q + ux * off
        if ln > 5: LN(d, [(cx + ux * (j - 3) / 6 * ln - uy * 7 * math.sin(j * 0.9 + t * 4), cy + uy * (j - 3) / 6 * ln + ux * 7 * math.sin(j * 0.9 + t * 4)) for j in range(7)], col, w * math.sin(math.pi * u) + 1)


CYG = {"deneb": (0.80, 0.10), "sadr": (0.60, 0.34), "gien": (0.88, 0.62), "delta": (0.24, 0.26), "wing2": (0.03, 0.12), "eta": (0.38, 0.58), "albireo": (0.14, 0.92), "wing1": (1.0, 0.80)}


def cygnus_pts(cx, cy, w):
    return {k: (cx - w / 2 + u * w, cy - w / 2 + v * w) for k, (u, v) in CYG.items()}


def draw_cygnus(d, cx, cy, w, t=0.0, u=1.0, swan=0.0):
    p = cygnus_pts(cx, cy, w)
    if swan > 0:   # faint flying-swan silhouette behind the stars
        c = tuple(int(a + (b - a) * swan) for a, b in zip((40, 34, 90), (92, 96, 168)))
        body = spline([p["deneb"], (p["sadr"][0] + 0.07 * w, p["sadr"][1] + 0.0 * w), (p["eta"][0] + 0.035 * w, p["eta"][1] + 0.02 * w), p["albireo"], (p["eta"][0] - 0.035 * w, p["eta"][1] - 0.02 * w), (p["sadr"][0] - 0.08 * w, p["sadr"][1] - 0.03 * w)], 6, True)
        poly(d, body, c, 0)
        for a, b in (("delta", "wing2"), ("gien", "wing1")):
            q = [p["sadr"], (p[a][0], p[a][1] - 0.05 * w), p[b], (p[a][0] + 0.02 * w, p[a][1] + 0.11 * w)]; poly(d, spline(q, 6, True), c, 0)
    segs = [("deneb", "sadr"), ("sadr", "eta"), ("eta", "albireo"), ("sadr", "delta"), ("delta", "wing2"), ("sadr", "gien"), ("gien", "wing1")]
    for i, (a, b) in enumerate(segs):
        q = clamp(u * len(segs) - i)
        if q > 0: LN(d, [p[a], (p[a][0] + (p[b][0] - p[a][0]) * q, p[a][1] + (p[b][1] - p[a][1]) * q)], (190, 210, 255), 6)
    for i, (n, (x, y)) in enumerate(p.items()):
        r = (22 if n == "deneb" else 16) * (1 + 0.15 * math.sin(t * 3 + i)); E(d, x, y, r, r, (255, 246, 210), 4)
    return p


def draw_swan(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.2, 0.6), wing=0.0):
    """a white swan sitting (on its nest), facing right. (x, y) = belly bottom. No outline-only parts, orange bill."""
    k = 100 * s; ow = 6 * s ** 0.5; W_ = (252, 252, 255)
    def P(a, b): return (x + a * k, y - b * k)
    nk = spline([P(0.55, 0.55), P(0.98, 0.98), P(0.72, 1.5), P(0.92, 1.95 + 0.03 * math.sin(t * 2))], 6)
    merged(d, [PG(spline([P(-1.0, 0.5), P(-1.42, 1.0), P(-0.95, 0.88), P(-0.4, 0.98), P(0.3, 0.9), P(0.86, 0.62), P(0.7, 0.12), P(0, 0), P(-0.7, 0.1)], 6, True), W_),
               CAP(nk, [0.44 * k - 0.2 * k * i / (len(nk) - 1) for i in range(len(nk))], W_), EL(*P(0.98, 2.0), 0.25 * k, 0.21 * k, W_)], ow)
    merged(d, [PG([P(1.12, 2.08), P(1.62, 1.9), P(1.12, 1.84)], (255, 150, 50))], ow * 0.8); poly(d, [P(1.08, 2.12), P(1.22, 2.0), P(1.1, 1.84)], INK, 0)
    fl = 0.1 * wing
    merged(d, [PG(spline([P(0.42, 0.72), P(-0.1, 0.98 + fl), P(-0.8, 1.02 + fl * 2), P(-1.12, 0.78 + fl), P(-0.6, 0.44), P(0.1, 0.32)], 6, True), (232, 238, 250))], ow * 0.8)
    for i in range(3): LN(d, curve(P(0.05 - i * 0.28, 0.5), P(-0.15 - i * 0.28, 0.54), P(-0.32 - i * 0.28, 0.66)), (198, 208, 230), 6 * s ** 0.5)
    eye(d, *P(1.0, 2.05), 0.075 * k, open_, look, expr)
    E(d, *P(0.88, 1.93), 0.06 * k, 0.04 * k, (255, 170, 180), 0)


def draw_nest(d, x, y, s=1.0, front=True, t=0.0):
    k = 100 * s
    if not front: E(d, x, y - 0.1 * k, 1.55 * k, 0.34 * k, (126, 92, 62), 6); return
    pts = [(x - 1.6 * k, y - 0.12 * k), (x - 1.3 * k, y + 0.42 * k), (x, y + 0.62 * k), (x + 1.3 * k, y + 0.42 * k), (x + 1.6 * k, y - 0.12 * k), (x + 0.8 * k, y + 0.1 * k), (x, y + 0.16 * k), (x - 0.8 * k, y + 0.1 * k)]
    merged(d, [PG(spline(pts, 5, True), (176, 132, 86))], 7)
    for i in range(26):
        a = rnd(71, i) * 2 - 1; b = rnd(72, i); px = x + a * 1.25 * k; py = y + (0.14 + 0.36 * b) * k * (1 - 0.35 * a * a) + 0.03 * k; g = (rnd(73, i) - 0.5) * 0.7
        LN(d, [(px - 0.15 * k, py - g * 0.12 * k), (px + 0.15 * k, py + g * 0.12 * k)], [(206, 164, 110), (142, 102, 66), (226, 190, 136)][i % 3], 7)


def draw_carton(d, x, y, s=1.0, back=True):
    """grey egg carton, 2 cups. draw back=True first, then the eggs, then back=False."""
    k = 100 * s; c = (176, 184, 204)
    if back:
        merged(d, [PG([(x - 2.3 * k, y - 0.2 * k), (x - 2.1 * k, y - 1.55 * k), (x + 2.1 * k, y - 1.55 * k), (x + 2.3 * k, y - 0.2 * k)], tint(c, 0.86))], 7)
    else:
        merged(d, [PG([(x - 2.35 * k, y - 0.2 * k), (x + 2.35 * k, y - 0.2 * k), (x + 2.05 * k, y + 0.75 * k), (x - 2.05 * k, y + 0.75 * k)], c)], 7)
        for cx in (-1.1, 1.1): d.arc([S(x + (cx - 0.95) * k), S(y - 1.1 * k), S(x + (cx + 0.95) * k), S(y + 0.5 * k)], 12, 168, fill=(140, 148, 170), width=int(S(7)))


def coalsack(img, cx, cy, w, t=0.0, a=1.0):
    """dense star field with a dark, starless cloud in the middle."""
    d = ImageDraw.Draw(img)
    sh = [(0, 0, .3, .22), (-.2, .05, .2, .16), (.2, -.05, .22, .15), (.06, .16, .22, .13), (-.08, -.14, .18, .12), (.34, .06, .1, .07)]
    def inside(x, y): return any(((x - cx - u * w) / (r1 * w)) ** 2 + ((y - cy - v * w) / (r2 * w)) ** 2 < 1.05 for u, v, r1, r2 in sh)
    for i in range(520):
        x, y = rnd(61, i) * 1080, 200 + rnd(62, i) * 1300
        if inside(x, y) and a > 0.5: continue
        r = 2 + 4 * rnd(63, i) ** 2; k = 0.75 + 0.25 * math.sin(t * 2.4 + i); c = [(255, 244, 214), (206, 222, 255), (255, 216, 190)][i % 3]; E(d, x, y, r, r, tuple(int(v * k) for v in c), 0)
    for u, v, r1, r2 in sh: E(d, cx + u * w, cy + v * w, r1 * w, r2 * w, (15, 12, 34), 0)
    for u, v, r1, r2 in sh[:5]: E(d, cx + u * w * 0.9, cy + v * w * 0.9, r1 * w * 0.6, r2 * w * 0.5, (24, 18, 48), 0)
