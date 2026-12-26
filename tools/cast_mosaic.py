"""Cast for ep040 (the pebble mosaic at Mieza, where Aristotle taught Alexander, Dec 2026). Refs: refs/episodes/ep040.md.
The floor: ~150 m2 pebble mosaic, mid-4th c. BC. Centre: one large white flower in a golden-yellow calyx; lilies, roses, irises,
crocuses, daffodils branching from it; a circular DOUBLE Greek-key (meander) border; four half-woman half-flower figures in the
corners outside the circle; pebbles of grey, off-white, red/brick and yellow on a dark ground. Our drawing is an original
simplified design from the written description (not a trace)."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd, glow
from rigkit import *

GD, GR, OW, RD, YL, PK = (58, 62, 78), (120, 126, 142), (244, 238, 222), (190, 76, 58), (232, 184, 84), (226, 150, 128)
N = 1500                      # design raster size
_C = {}


def _design():
    """flat vector drawing of the floor, N x N."""
    im = Image.new("RGB", (N, N), GD); d = ImageDraw.Draw(im); c = N / 2
    def el(x, y, rx, ry, col, a=0.0):
        ca, sa = math.cos(a), math.sin(a)
        d.polygon([(x + rx * math.cos(q) * ca - ry * math.sin(q) * sa, y + rx * math.cos(q) * sa + ry * math.sin(q) * ca) for q in [i * math.pi / 20 for i in range(40)]], fill=col)
    d.rectangle([22, 22, N - 22, N - 22], outline=OW, width=16); d.rectangle([56, 56, N - 56, N - 56], outline=RD, width=12)
    # double circular meander
    R1, R2 = 612, 520
    for R in (636, 498): d.ellipse([c - R, c - R, c + R, c + R], outline=OW, width=12)
    for R, n, col, sg in ((595, 36, OW, 1), (537, 32, YL, -1)):
        h = 22; da = 2 * math.pi / n
        for i in range(n):
            a0 = i * da
            P = lambda u, v: (c + (R + sg * v * h) * math.cos(a0 + u * da), c + (R + sg * v * h) * math.sin(a0 + u * da))
            d.line([P(0, -1), P(0, 1), P(0.78, 1), P(0.78, -0.2), P(0.4, -0.2), P(0.4, 0.25)], fill=col, width=10); d.line([P(0, -1), P(1, -1)], fill=col, width=10)
    # curling stems + flowers
    kinds = ["lily", "rose", "iris", "daff"] * 2
    for i, kd in enumerate(kinds):
        a = i * math.pi / 4 + math.pi / 8; q = []
        for j in range(24):
            u = j / 23; r = 120 + 225 * u; b = a + 0.42 * math.sin(u * math.pi) * (1 if i % 2 else -1); q.append((c + r * math.cos(b), c + r * math.sin(b)))
        d.line(q, fill=GR, width=13)
        for j in (7, 13, 18):
            b = a + (0.5 if j % 2 else -0.5); el(q[j][0] + 26 * math.cos(b + 1.2), q[j][1] + 26 * math.sin(b + 1.2), 30, 12, (146, 152, 160), b + 1.2)
        x, y = c + 375 * math.cos(a), c + 375 * math.sin(a)
        if kd == "lily":
            for w in (-0.8, -0.4, 0, 0.4, 0.8): el(x + 34 * math.cos(a + w), y + 34 * math.sin(a + w), 50, 16, OW, a + w)
            el(x, y, 17, 17, YL)
        elif kd == "rose":
            el(x, y, 62, 62, RD); el(x, y, 46, 46, PK); el(x, y, 31, 31, RD); el(x, y, 15, 15, YL)
        elif kd == "iris":
            for w in (-1.0, 0, 1.0): el(x + 34 * math.cos(a + w), y + 34 * math.sin(a + w), 44, 25, (158, 162, 176), a + w)
            for w in (2.4, 3.9): el(x + 26 * math.cos(a + w), y + 26 * math.sin(a + w), 32, 18, (196, 198, 208), a + w)
            el(x, y, 14, 14, YL)
        else:
            for w in range(6): el(x + 36 * math.cos(a + w * math.pi / 3), y + 36 * math.sin(a + w * math.pi / 3), 34, 20, YL, a + w * math.pi / 3)
            el(x, y, 24, 24, (214, 120, 60)); el(x, y, 13, 13, (250, 214, 110))
    for i in range(12):   # crocus buds between
        a = i * math.pi / 6; r = 452; x, y = c + r * math.cos(a), c + r * math.sin(a); el(x, y, 24, 12, PK, a); el(x + 8 * math.cos(a), y + 8 * math.sin(a), 12, 7, YL, a)
    # centre: golden calyx + big white flower
    for i in range(10): el(c + 92 * math.cos(i * math.pi / 5 + .31), c + 92 * math.sin(i * math.pi / 5 + .31), 60, 25, YL, i * math.pi / 5 + .31)
    for i in range(10): a = i * math.pi / 5; el(c + 72 * math.cos(a), c + 72 * math.sin(a), 74, 31, OW, a); el(c + 66 * math.cos(a), c + 66 * math.sin(a), 48, 7, (206, 204, 200), a)
    el(c, c, 40, 40, YL); el(c, c, 22, 22, RD)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): _nymph(d, el, c + sx * 566, c + sy * 556 - 12, sx)
    return im


def _nymph(d, el, x, y, sx):
    """half woman, half flower: head with a blossom crown, arms holding curling stems, body growing out of a flower skirt."""
    for s in (-1, 1):   # tendrils
        q = [(x + s * (16 + 95 * u), y + 34 - 74 * math.sin(u * 2.6)) for u in [i / 14 for i in range(15)]]; d.line(q, fill=GR, width=10); el(q[-1][0], q[-1][1], 19, 19, RD if s > 0 else YL); el(q[-1][0], q[-1][1], 8, 8, OW)
    for i in range(7): a = math.pi * (0.08 + 0.14 * i); el(x + 40 * math.cos(a), y + 62 + 34 * math.sin(a), 46, 17, OW if i % 2 else PK, a)
    el(x, y + 60, 34, 20, YL); d.polygon([(x - 25, y + 58), (x + 25, y + 58), (x + 19, y - 4), (x - 19, y - 4)], fill=RD); el(x, y - 2, 30, 14, RD)
    d.line([(x - 26, y), (x - 50, y + 26), (x - 62, y - 8)], fill=PK, width=13); d.line([(x + 26, y), (x + 50, y + 26), (x + 62, y - 8)], fill=PK, width=13)
    d.rectangle([x - 8, y - 26, x + 8, y - 2], fill=PK); el(x, y - 50, 31, 35, (120, 66, 50)); el(x, y - 45, 24, 27, (240, 190, 160))
    for w in (-9, 9): el(x + w, y - 46, 3.4, 4.6, GD)
    d.arc([x - 9, y - 42, x + 9, y - 28], 20, 160, fill=RD, width=4)
    for i in range(5): a = math.pi * (1.1 + 0.2 * i); el(x + 32 * math.cos(a), y - 54 + 32 * math.sin(a), 12, 12, (YL, OW)[i % 2])


def pebbles(size=1500, step=11.0, seed=4):
    """the design rebuilt from thousands of little pebbles (one ellipse per stone, colour sampled from the design). Cached RGBA."""
    key = ("peb", size, step)
    if key in _C: return _C[key]
    src = np.asarray(_design()); k = size / N; out = Image.new("RGBA", (size, size), (44, 44, 54, 255)); d = ImageDraw.Draw(out)
    rng = np.random.default_rng(seed); rows = int(N / (step * 0.86)); n = 0
    for r in range(rows + 1):
        for c in range(int(N / step) + 1):
            x = (c + (r % 2) * 0.5) * step + rng.uniform(-1.6, 1.6); y = r * step * 0.86 + rng.uniform(-1.6, 1.6); j = rng.uniform(0.86, 1.12)
            xi, yi = min(N - 1, max(0, int(x))), min(N - 1, max(0, int(y))); col = tuple(int(min(255, v * j)) for v in src[yi, xi])
            a, b = step * rng.uniform(0.5, 0.6) * k, step * rng.uniform(0.42, 0.52) * k
            if rng.random() < 0.4: a, b = b, a
            d.ellipse([x * k - a, y * k - b, x * k + a, y * k + b], fill=col)
            if step * k > 9: d.ellipse([x * k - a * 0.5, y * k - b * 0.6, x * k - a * 0.05, y * k - b * 0.15], fill=tuple(min(255, v + 34) for v in col))
            n += 1
    _C[key] = out; _C["count"] = n; return out


def macro(cx, cy, w, size, step=11.0):
    """zoomed-in crop of the design (centre cx, cy and width w in design units) re-laid with big pebbles -> RGBA size x size."""
    key = ("mac", cx, cy, w, size)
    if key in _C: return _C[key]
    src = np.asarray(_design()); out = Image.new("RGBA", (size, size), (44, 44, 54, 255)); d = ImageDraw.Draw(out); rng = np.random.default_rng(9); k = size / w
    for r in range(int(w / (step * 0.86)) + 3):
        for c in range(int(w / step) + 3):
            x = (c + (r % 2) * 0.5 - 0.5) * step + rng.uniform(-1.2, 1.2); y = (r - 0.5) * step * 0.86 + rng.uniform(-1.2, 1.2); j = rng.uniform(0.86, 1.12)
            xi, yi = int(np.clip(cx - w / 2 + x, 0, N - 1)), int(np.clip(cy - w / 2 + y, 0, N - 1)); col = tuple(int(min(255, v * j)) for v in src[yi, xi])
            a, b, th = step * rng.uniform(0.47, 0.56) * k, step * rng.uniform(0.38, 0.48) * k, rng.uniform(0, 3.1); ca, sa = math.cos(th), math.sin(th)
            pt = lambda s, ox=0, oy=0: [(x * k + ox + s * (a * math.cos(q) * ca - b * math.sin(q) * sa), y * k + oy + s * (a * math.cos(q) * sa + b * math.sin(q) * ca)) for q in [i * math.pi / 9 for i in range(18)]]
            d.polygon(pt(1), fill=tuple(int(v * 0.72) for v in col)); d.polygon(pt(0.86, -a * 0.05, -b * 0.08), fill=col); d.polygon(pt(0.3, -a * 0.3, -b * 0.35), fill=tuple(min(255, v + 44) for v in col))
    _C[key] = out; return out


def paste_floor(img, cx, cy, w, frame=True):
    """top-down view of the whole floor, design width w."""
    key = ("floor", int(w))
    if key not in _C: _C[key] = pebbles().resize((int(S(w)), int(S(w))), Image.LANCZOS)
    lay = _C[key]
    if frame:
        d = ImageDraw.Draw(img); g = w / 2 + 16; d.rectangle([S(cx - g + 10), S(cy - g + 16), S(cx + g + 10), S(cy + g + 16)], fill=INK); d.rectangle([S(cx - g), S(cy - g), S(cx + g), S(cy + g)], fill=(214, 196, 160), outline=INK, width=int(S(6)))
    img.alpha_composite(lay, (int(S(cx - w / 2)), int(S(cy - w / 2))))


def persp_floor(img, y0, y1, x0a, x1a, x0b, x1b):
    """the floor laid in perspective: top edge (x0a..x1a at y0), bottom edge (x0b..x1b at y1)."""
    key = ("persp", y0, y1, x0a, x1a, x0b, x1b)
    if key not in _C:
        src = pebbles(); W2, H2 = src.size; dst = [(S(x0a), 0), (S(x1a), 0), (S(x1b), S(y1 - y0)), (S(x0b), S(y1 - y0))]; sq = [(0, 0), (W2, 0), (W2, H2), (0, H2)]
        A, B = [], []
        for (X, Y), (u, v) in zip(dst, sq): A += [[X, Y, 1, 0, 0, 0, -u * X, -u * Y], [0, 0, 0, X, Y, 1, -v * X, -v * Y]]; B += [u, v]
        co = np.linalg.solve(np.array(A, float), np.array(B, float))
        lay = src.transform((SW, int(S(y1 - y0))), Image.PERSPECTIVE, tuple(co), Image.BICUBIC); m = Image.new("L", lay.size, 0); ImageDraw.Draw(m).polygon(dst, fill=255); lay.putalpha(m); _C[key] = lay
    img.alpha_composite(_C[key], (0, int(S(y0))))
    LN(ImageDraw.Draw(img), [(x0a, y0), (x1a, y0), (x1b, y1), (x0b, y1), (x0a, y0)], INK, 7)


def dirt_mask(u, seed=3, w=540, h=960):
    """0..255 mask of REMAINING dirt when a brush has swept a fraction u (sweeps left to right with a ragged edge)."""
    key = ("noise", seed, w, h)
    if key not in _C:
        rng = np.random.default_rng(seed); n = Image.fromarray((rng.random((h // 60 + 2, w // 60 + 2)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC); _C[key] = np.asarray(n, float) / 255
    xs = np.linspace(0, 1, w)[None, :] + (_C[key] - 0.5) * 0.28; e = -0.25 + 1.5 * u
    return Image.fromarray((np.clip((xs - e) * 14, 0, 1) * 255).astype(np.uint8))


def dirt_over(img, box, u, col=(176, 132, 88), seed=3):
    """cover box (x0, y0, x1, y1) with earth, swept away by u."""
    if u >= 1: return
    x0, y0, x1, y1 = box; sz = (int(S(x1 - x0)), int(S(y1 - y0))); key = ("dirt", sz, col)
    if key not in _C:
        lay = Image.new("RGB", sz, col); d = ImageDraw.Draw(lay)
        for i in range(260):
            x, y, r = rnd(81, i) * sz[0], rnd(82, i) * sz[1], S(5 + 16 * rnd(83, i) ** 2); d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=[tint(col, 0.84), tint(col, 1.18), tint(col, 0.92), (150, 142, 132)][i % 4])
        _C[key] = lay
    img.paste(_C[key], (int(S(x0)), int(S(y0))), dirt_mask(u, seed).resize(sz, Image.BICUBIC))


def greece_bg(kind="dig"):
    if kind in _C: return _C[kind]
    img = vgrad(SW, SH, (120, 196, 244), (230, 244, 250)).convert("RGBA"); d = ImageDraw.Draw(img)
    poly(d, spline([(-40, 900), (140, 720), (330, 800), (520, 640), (720, 780), (900, 690), (1130, 860), (1130, 1200), (-40, 1200)], 6, True), (150, 176, 196), 0)
    poly(d, spline([(-40, 980), (200, 880), (480, 950), (760, 870), (1130, 960), (1130, 1300), (-40, 1300)], 6, True), (150, 184, 128), 0)
    for i in range(17):   # olive trees + cypresses
        x = 20 + i * 66; b = 1000 + 22 * rnd(91, i)
        if i % 4 == 1: E(d, x, b - 78, 19, 84, (70, 118, 86), 0)
        else: LN(d, [(x, b), (x, b - 34)], (130, 100, 76), 9); E(d, x, b - 56, 42, 30, (140, 164, 112), 0); E(d, x + 18, b - 68, 28, 20, (156, 180, 126), 0)
    d.rectangle([0, S(1010), SW, SH], fill=(216, 180, 128)); wavy_band(d, 1030, 8, 300, 0.4, (208, 170, 116))
    for i in range(80): E(d, rnd(92, i) * 1080, 1050 + rnd(93, i) * 860, 5 + 8 * rnd(94, i), 4 + 5 * rnd(94, i), [(188, 150, 100), (232, 200, 150)][i % 2], 0)
    _C[kind] = img; return img


def draw_column(d, x, base, h, w=90, broken=False):
    c = (246, 238, 222); top = base - h
    d.rectangle([S(x - w / 2), S(top), S(x + w / 2), S(base)], fill=c, outline=INK, width=int(S(7)))
    for i in range(1, 4): LN(d, [(x - w / 2 + i * w / 4, top + 12), (x - w / 2 + i * w / 4, base - 8)], (214, 202, 180), 7)
    d.rounded_rectangle([S(x - w * 0.72), S(base - 34), S(x + w * 0.72), S(base)], radius=S(8), fill=c, outline=INK, width=int(S(7)))
    if broken: poly(d, [(x - w / 2 - 4, top + 26), (x - w * 0.2, top - 22), (x + w * 0.05, top + 12), (x + w * 0.3, top - 16), (x + w / 2 + 4, top + 22)], c, 6); d.rectangle([S(x - w / 2 + 5), S(top + 14), S(x + w / 2 - 5), S(top + 34)], fill=c)
    else: d.rounded_rectangle([S(x - w * 0.8), S(top - 30), S(x + w * 0.8), S(top + 14)], radius=S(8), fill=c, outline=INK, width=int(S(7)))


def hall_bg():
    if "hall" in _C: return _C["hall"]
    img = vgrad(SW, SH, (232, 190, 150), (214, 160, 124)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(560), SW, S(610)], fill=(176, 72, 60)); 
    for i in range(14):
        x = i * 84; LN(d, [(x, 600), (x, 566), (x + 56, 566), (x + 56, 592), (x + 28, 592), (x + 28, 580)], (250, 230, 190), 6)
    for x in (120, 960): draw_column(d, x, 1000, 380, 88)
    d.rectangle([0, S(1000), SW, SH], fill=(200, 164, 128)); LN(d, [(0, 1000), (1080, 1000)], INK, 7)
    _C["hall"] = img; return img


def draw_couch(d, x, y, s=1.0, facing=1, col=(200, 70, 70)):
    """Greek banquet couch, side view."""
    k = 100 * s; f = facing
    for lx in (-1.0, 1.0): d.rectangle([S(x + lx * k - 0.09 * k), S(y - 0.5 * k), S(x + lx * k + 0.09 * k), S(y)], fill=(150, 104, 70), outline=INK, width=int(S(5)))
    d.rounded_rectangle([S(x - 1.2 * k), S(y - 0.72 * k), S(x + 1.2 * k), S(y - 0.42 * k)], radius=S(0.1 * k), fill=col, outline=INK, width=int(S(5)))
    merged(d, [EL(x + f * 0.92 * k, y - 0.86 * k, 0.3 * k, 0.2 * k, (255, 236, 200))], 4)


def draw_brush(d, x, y, s=1.0, ang=0.0):
    k = 100 * s; ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + (u * ca - v * sa) * k, y + (u * sa + v * ca) * k)
    merged(d, [CAP([P(0, -0.9), P(0, -0.3)], 0.16 * k, (206, 150, 96))], 5); merged(d, [PG([P(-0.24, -0.34), P(0.24, -0.34), P(0.24, -0.14), P(-0.24, -0.14)], (176, 186, 200))], 5)
    merged(d, [PG([P(-0.22, -0.14), P(0.22, -0.14), P(0.3, 0.2), P(-0.3, 0.2)], (250, 226, 170))], 5)
    for i in range(4): LN(d, [P(-0.15 + 0.1 * i, -0.08), P(-0.2 + 0.13 * i, 0.16)], (214, 180, 120), 4)


ARISTOTLE = dict(outfit="robe", body=(244, 238, 222), trim=(90, 130, 190), style="beard", hair=(206, 206, 212))
ALEX = dict(outfit="robe", body=(250, 214, 120), trim=(190, 70, 60), style="curly", hair=(206, 140, 70))
DIGGER = dict(body=(240, 226, 190), pants=(120, 104, 80), hat=(224, 192, 130), style="long", hair=(92, 60, 44))
PHILIP = dict(outfit="robe", body=(170, 70, 90), trim=(255, 214, 90), style="beard", hair=(70, 48, 40))
