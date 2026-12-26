"""Cast for ep042 (rare bees on a Manitoba bison range, Dec 2026). Refs: refs/episodes/ep042.md.
American bison: huge shoulder hump, big low-carried head, dark shaggy mane/beard/front legs, lighter brown rear, short curved
black horns, thin tufted tail. Bees: Lasioglossum (small, slim, dark sweat bee, fine pale hair) and Hylaeus (tiny, black,
nearly hairless, wasp-like, pale face marks). Both dark bees: NOT striped honeybees."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd
from rigkit import *

BI = dict(rear=(166, 112, 70), mane=(92, 60, 42), dark=(70, 46, 34), horn=(60, 54, 56), muzzle=(56, 42, 40))


def draw_bison(d, x, y, s=1.0, facing=1, t=0.0, walk=0.0, phase=0.0, open_=1.0, expr="happy", graze=0.0, look=(0.4, 0.2), chew=0.0):
    """(x, y) = ground under the body. graze 0..1 lowers the head to the grass. Returns the muzzle point."""
    k = 100 * s; f = facing; ow = max(3, 6 * s ** 0.5); br = 0.012 * math.sin(t * 2)
    bnc = 0.025 * abs(math.sin(phase)) * walk
    def P(px, py): return (x + f * px * k, y - (py + bnc) * k)
    def lg(lx, ph, col, w, top):
        sw = math.sin(phase + ph) * 0.17 * walk; up = max(0, math.cos(phase + ph)) * 0.09 * walk
        return [CAP([P(lx, top), P(lx + sw * 0.5, 0.4), P(lx + sw, 0.1 + up)], [w * 1.5 * k, w * k, w * 0.85 * k], col)], P(lx + sw + 0.02, 0.05 + up)
    def hoof(p): E(d, p[0], p[1], 0.11 * k, 0.065 * k, (48, 40, 42), ow * 0.7)
    tw = 0.08 * math.sin(t * 2.6)
    merged(d, [CAP([P(-1.0, 1.1), P(-1.2, 0.85), P(-1.18 + tw, 0.55)], 0.05 * k, BI["rear"]), EL(*P(-1.18 + tw, 0.5), 0.07 * k, 0.12 * k, BI["dark"])], ow)
    for lx, ph, c, w, tp in ((-0.62, math.pi, tint(BI["rear"], 0.78), 0.19, 0.8), (0.62, 0.0, tint(BI["dark"], 0.85), 0.22, 0.8)):
        sh, h = lg(lx, ph, c, w, tp); merged(d, sh, ow); hoof(h)
    shr, h1 = lg(-0.76, 0.0, BI["rear"], 0.2, 0.85); shf, h2 = lg(0.42, math.pi, BI["mane"], 0.24, 0.85)
    hx, hy = 1.02 + 0.02 * graze, 0.98 - 0.42 * graze + 0.02 * math.sin(t * 6) * chew
    # one silhouette: rear, back, hump, mane
    merged(d, shr + [EL(*P(-0.5, 0.98 + br), 0.56 * k, 0.42 * k, BI["rear"]), CAP([P(-0.6, 1.08), P(0.1, 1.26 + br)], [0.68 * k, 0.86 * k], BI["rear"]),
                     EL(*P(0.3, 1.3 + br), 0.58 * k, 0.6 * k, BI["mane"]), EL(*P(0.42, 0.95), 0.5 * k, 0.45 * k, BI["mane"]), CAP([P(0.5, 1.2), P(hx - 0.1, hy + 0.08)], [0.8 * k, 0.6 * k], BI["mane"])] + shf, ow)
    hoof(h1); hoof(h2)
    for i in range(7):   # shaggy edge on the chest
        a = P(0.12 + i * 0.12, 0.62 - 0.05 * math.sin(i * 1.7)); poly(d, [(a[0] - 0.07 * k, a[1] - 0.1 * k), (a[0] + 0.07 * k, a[1] - 0.1 * k), (a[0] + 0.02 * k, a[1] + 0.1 * k)], BI["mane"], 0)
    for i in range(5): LN(d, curve(P(-0.02 + i * 0.17, 1.62 - 0.05 * i), P(0.03 + i * 0.17, 1.46 - 0.05 * i), P(-0.02 + i * 0.17, 1.32 - 0.05 * i)), tint(BI["mane"], 1.25), 5 * s ** 0.5)
    # head: far horn, beard, skull, muzzle, near horn
    merged(d, [CAP(curve(P(hx + 0.16, hy + 0.27), P(hx + 0.34, hy + 0.32), P(hx + 0.32, hy + 0.5)), [0.12 * k * (1 - i / 13) for i in range(11)], tint(BI["horn"], 0.8))], ow * 0.8)
    merged(d, [PG([P(hx - 0.2, hy - 0.2), P(hx + 0.22, hy - 0.25), P(hx + 0.06, hy - 0.62)], BI["dark"])], ow)
    merged(d, [EL(*P(hx, hy), 0.35 * k, 0.36 * k, BI["dark"]), EL(*P(hx + 0.22, hy - 0.2), 0.24 * k, 0.21 * k, BI["dark"])], ow)
    E(d, *P(hx + 0.31, hy - 0.22), 0.16 * k, 0.14 * k, (128, 98, 88), 0)
    for n in (0.28, 0.4): E(d, *P(hx + n, hy - 0.17), 0.028 * k, 0.035 * k, INK, 0)
    smile(d, *P(hx + 0.28, hy - 0.27), 0.08 * k, "happy" if expr != "wow" else "wow", 4 * s ** 0.5)
    for i in range(5): E(d, *P(hx - 0.2 + i * 0.09, hy + 0.27 + 0.03 * math.sin(i * 2)), 0.09 * k, 0.1 * k, tint(BI["dark"], 0.82), 0)
    merged(d, [CAP(curve(P(hx - 0.16, hy + 0.2), P(hx - 0.36, hy + 0.24), P(hx - 0.3, hy + 0.5)), [0.14 * k * (1 - i / 13) for i in range(11)], BI["horn"])], ow * 0.8)
    eye(d, *P(hx + 0.08, hy + 0.07), 0.075 * k, open_, (f * look[0], look[1]), expr)
    return P(hx + 0.35, hy - 0.35)


def draw_wildbee(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, expr="happy", kind="ascheri", look=(0.4, 0.0), fly=True, ang=0.0):
    """small dark wild bee, side view. kind: ascheri (slim, dark with fine pale bands) | sparsus (tinier, black, pale face marks)."""
    k = 100 * s; f = facing; ow = max(2.5, 5 * s ** 0.5)
    body = (66, 60, 78) if kind == "ascheri" else (44, 42, 52)
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + f * (px * ca - py * sa) * k, y - (px * sa + py * ca) * k)
    fl = math.sin(t * 40) * 0.5 + 0.5 if fly else 0.35
    for i, (bx, c) in enumerate(((0.02, (206, 226, 244)), (-0.08, (224, 240, 252)))):   # wings
        a = 1.95 + 0.4 * fl + i * 0.25; tip = (bx + 0.72 * math.cos(a), 0.22 + 0.72 * math.sin(a))
        merged(d, [EL(*P((bx + tip[0]) / 2, (0.22 + tip[1]) / 2), 0.4 * k, 0.15 * k, c, -f * a - ang * f)], ow * 0.7)
    for lx in (-0.12, 0.06, 0.24):
        LN(d, [P(lx, -0.16), P(lx - 0.06, -0.36), P(lx + 0.03, -0.46 + 0.02 * math.sin(t * 9 + lx * 9))], INK, 6 * s ** 0.5)
    ab = [P(-0.2, 0.02), P(-0.5, -0.04), P(-0.84, -0.16)]
    merged(d, [CAP(ab, [0.36 * k, 0.4 * k, 0.12 * k], body), EL(*P(0.06, 0.04), 0.27 * k, 0.25 * k, tint(body, 0.88))], ow)
    if kind == "ascheri":
        for i, bx in enumerate((-0.36, -0.52, -0.66)):
            h = (0.17, 0.145, 0.09)[i]; LN(d, [P(bx, -0.03 - 0.05 * i + h), P(bx - 0.02, -0.03 - 0.05 * i - h)], (214, 204, 190), 6 * s ** 0.5)
        for i in range(7): LN(d, [P(-0.12 + i * 0.06, 0.24 + 0.03 * math.sin(i)), P(-0.13 + i * 0.06, 0.34)], (214, 204, 190), 3.5 * s ** 0.5)
    hx, hy = 0.43, 0.08
    for a0 in (0.1, 0.22):
        LN(d, curve(P(hx + a0 * 0.5, hy + 0.18), P(hx + 0.12 + a0, hy + 0.45), P(hx + 0.3 + a0, hy + 0.36)), INK, 6 * s ** 0.5)
    merged(d, [EL(*P(hx, hy), 0.235 * k, 0.24 * k, body)], ow)
    if kind == "sparsus":
        poly(d, [P(hx + 0.1, hy - 0.02), P(hx + 0.21, hy - 0.04), P(hx + 0.15, hy - 0.18)], (250, 240, 190), 0)
    eye(d, *P(hx + 0.07, hy + 0.06), 0.095 * k, open_, (f * look[0], look[1]), expr)
    E(d, *P(hx - 0.03, hy - 0.08), 0.045 * k, 0.03 * k, (255, 140, 150), 0)
    d.arc([S(P(hx + 0.12, 0)[0] - 0.06 * k), S(P(0, hy - 0.03)[1] - 0.05 * k), S(P(hx + 0.12, 0)[0] + 0.06 * k), S(P(0, hy - 0.03)[1] + 0.07 * k)], 20, 160, fill=C["white"], width=max(2, int(S(3.4 * s ** 0.5))))


_BG = {}


def prairie_bg(kind="day"):
    if kind in _BG: return _BG[kind]
    top, bot = ((126, 200, 246), (226, 244, 250)) if kind == "day" else ((250, 178, 128), (255, 232, 190))
    img = vgrad(SW, SH, top, bot).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(16): E(d, i * 74 - 10, 930, 60 + 22 * rnd(1, i), 44 + 20 * rnd(2, i), (120, 164, 130), 0)
    d.rectangle([0, S(940), SW, SH], fill=(222, 200, 116))
    wavy_band(d, 1060, 12, 420, 0.3, (212, 190, 100)); wavy_band(d, 1240, 14, 360, 1.3, (200, 180, 90)); wavy_band(d, 1460, 12, 300, 2.0, (184, 168, 82))
    for i in range(300):
        y = 960 + rnd(12, i) ** 0.9 * 900; x = rnd(11, i) * 1100 - 10; h = 16 + (y - 940) * 0.06
        LN(d, [(x, y), (x + (rnd(13, i) - 0.4) * h * 0.7, y - h)], [(178, 162, 78), (232, 214, 140), (160, 160, 84)][i % 3], 4 + (y - 940) * 0.004)
    for i in range(34):
        y = 1010 + rnd(15, i) * 640; x = rnd(14, i) * 1080; r = 6 + (y - 1000) * 0.012
        for a in range(5): E(d, x + r * math.cos(a * 1.256), y + r * 0.8 * math.sin(a * 1.256), r * 0.62, r * 0.55, [(236, 130, 190), (250, 250, 255), (160, 130, 230)][i % 3], 0)
        E(d, x, y, r * 0.5, r * 0.45, (255, 206, 70), 0)
    _BG[kind] = img; return img


def draw_flower(d, x, base, h, r, t=0.0, col=(236, 130, 190), seed=0):
    sw = 10 * math.sin(t * 1.3 + seed); tx, ty = x + sw, base - h
    LN(d, curve((x, base), (x, base - h * 0.6), (tx, ty)), INK, 20); LN(d, curve((x, base), (x, base - h * 0.6), (tx, ty)), (90, 160, 84), 12)
    merged(d, [EL(x + 34, base - h * 0.4, 38, 14, (90, 160, 84), -0.5)], 4)
    merged(d, [EL(tx + r * 0.62 * math.cos(a), ty + r * 0.62 * math.sin(a), r * 0.42, r * 0.3, col, a) for a in [i * math.pi / 5 + 0.1 for i in range(10)]], 6)
    E(d, tx, ty, r * 0.36, r * 0.36, (255, 206, 70), 6)
    return tx, ty


def grass_front(d, t, y=1500, n=60, seed=0, col=((196, 176, 88), (168, 156, 76))):
    for i in range(n):
        x = rnd(41 + seed, i) * 1120 - 20; h = 90 + 110 * rnd(42 + seed, i); sw = 12 * math.sin(t * 1.4 + x * 0.01)
        poly(d, [(x - 9, y + 60), (x + sw + (rnd(43 + seed, i) - 0.5) * 40, y - h), (x + 9, y + 60)], col[i % 2], 0)


MB = [(0.0, 0.0), (0.62, 0.0), (0.64, 0.2), (1.0, 0.33), (0.66, 0.7), (0.62, 1.0), (0.0, 1.0)]


def draw_manitoba(d, cx, cy, w, fill=(250, 214, 150)):
    """very simplified Manitoba: straight west/south/north borders, Hudson Bay cut into the north-east, a slanted east side."""
    h = w * 1.35; pts = [(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in MB]
    d.polygon([(S(a + 10), S(b + 14)) for a, b in pts], fill=INK); poly(d, pts, fill, 8)
    E(d, cx + 0.02 * w, cy + 0.2 * h, 0.05 * w, 0.11 * h, (120, 190, 236), 4); E(d, cx - 0.12 * w, cy + 0.24 * h, 0.03 * w, 0.07 * h, (120, 190, 236), 3)
    return cx - 0.36 * w, cy + 0.28 * h   # Pine River area (west-central, south of the lakes' north end)


def draw_pinbee(d, x, y, s=1.0):
    """a museum bee on a pin (tiny icon used for the 11 collected specimens)."""
    k = 100 * s
    LN(d, [(x, y - 0.55 * k), (x, y + 0.6 * k)], (150, 156, 170), 5); E(d, x, y - 0.55 * k, 0.07 * k, 0.07 * k, (236, 90, 100), 4)
    for a in (-0.5, 0.5): merged(d, [EL(x + math.sin(a) * 0.36 * k * 1.3, y - 0.12 * k, 0.3 * k, 0.11 * k, (224, 240, 252), a * 0.9)], 3)
    merged(d, [EL(x, y + 0.2 * k, 0.13 * k, 0.26 * k, (66, 60, 78)), EL(x, y - 0.1 * k, 0.15 * k, 0.14 * k, (56, 50, 66)), EL(x, y - 0.3 * k, 0.12 * k, 0.1 * k, (66, 60, 78))], 4)
    for i in (0.12, 0.24, 0.34): LN(d, [(x - 0.1 * k, y + i * k), (x + 0.1 * k, y + i * k)], (214, 204, 190), 4)
