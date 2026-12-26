"""Cast for ep039 (pygmy hippo calf, Metro Richmond Zoo, Dec 2026). Refs: refs/episodes/ep039.md.
Pygmy hippo: barrel body, dark grey-purple back, paler pinkish belly/cheeks, short stout legs, small round ears high on the
head, eyes on the SIDES of a rounded head (not on top, unlike the common hippo), broad soft muzzle, stub tail, 4 toes."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd
from rigkit import *

HIP = dict(back=(112, 102, 122), far=(92, 84, 102), belly=(206, 170, 176), muzzle=(150, 130, 146), ear=(236, 160, 170), nail=(222, 206, 206))


def draw_hippo(d, x, y, s=1.0, facing=1, t=0.0, walk=0.0, phase=0.0, open_=1.0, expr="happy", look=(0.3, 0.0), baby=False,
               head=(0.0, 0.0), mouth=0.0, squash=0.0, lie=0.0, ear=0.0, bow=None):
    """(x, y) = ground under the body middle. head = (dx, dy) offset of the head in body units. lie 0..1 = belly down.
    Returns the muzzle point."""
    k = 100 * s; f = facing; ow = max(3, 6 * s ** 0.5)
    sx, sy = 1 + squash * 0.5, 1 - squash
    leg = (0.42 if not baby else 0.36) * (1 - 0.75 * lie)
    br = 0.012 * math.sin(t * 2.4)
    bnc = 0.03 * abs(math.sin(phase)) * walk
    L, Hh = (0.88, 0.5) if not baby else (0.66, 0.42)
    cy = leg + Hh * 0.72 + bnc
    def P(px, py): return (x + f * px * k * sx, y - py * k * sy)
    hr = 0.4 if not baby else 0.4
    hx, hy = (L * 0.98 if not baby else L * 0.92) + head[0], cy + (0.16 if not baby else 0.24) + head[1]
    def lg(lx, ph, col):
        sw = math.sin(phase + ph) * 0.15 * walk; up = max(0, math.cos(phase + ph)) * 0.08 * walk
        return [CAP([P(lx, cy - 0.1), P(lx + sw, 0.13 + up)], (0.3 if not baby else 0.26) * k, col), EL(*P(lx + sw + 0.03, 0.09 + up), (0.19 if not baby else 0.165) * k, 0.1 * k, col)], P(lx + sw + 0.03, 0.05 + up)
    # tail
    tw = 0.05 * math.sin(t * 5)
    merged(d, [CAP([P(-L * 0.95, cy + 0.12), P(-L * 1.1 - 0.02, cy - 0.02 + tw)], [0.09 * k, 0.05 * k], HIP["back"])], ow)
    for lx, ph in ((-L * 0.45, math.pi), (L * 0.62, 0.0)):
        sh, _ = lg(lx, ph, HIP["far"]); merged(d, sh, ow)
    # far ear
    merged(d, [EL(*P(hx + 0.2, hy + hr * 0.85), 0.09 * k, 0.1 * k, HIP["far"])], ow)
    near = []; toes = []
    for lx, ph in ((-L * 0.62, 0.0), (L * 0.42, math.pi)):
        sh, tp = lg(lx, ph, HIP["back"]); near += sh; toes.append(tp)
    mz = (hx + hr * 0.78, hy - 0.13)
    if mouth > 0.02:   # lower jaw first
        merged(d, [EL(*P(mz[0] - 0.03, mz[1] - 0.16 - 0.16 * mouth), 0.27 * k, 0.15 * k, tint(HIP["muzzle"], 0.9), 0.25 * f * mouth)], ow)
        E(d, *P(mz[0] + 0.0, mz[1] - 0.1 - 0.1 * mouth), 0.22 * k, 0.13 * k * mouth + 2, (232, 120, 140), 0)
    merged(d, [EL(*P(0, cy + br), L * k * sx, Hh * k * sy, HIP["back"]), EL(*P(-L * 0.45, cy + 0.02), L * 0.56 * k, Hh * 0.95 * k, HIP["back"]),
               EL(*P(hx, hy), hr * k, hr * 0.92 * k, HIP["back"]), CAP([P(L * 0.4, cy + 0.1), P(hx, hy)], hr * 1.7 * k, HIP["back"])] + near, ow)
    # belly
    E(d, *P(0.0, cy - Hh * 0.62 + br), L * 0.55 * k, Hh * 0.26 * k, HIP["belly"], 0)
    # muzzle
    merged(d, [EL(*P(*mz), 0.3 * k, 0.225 * k, HIP["muzzle"])], ow)
    E(d, *P(mz[0] - 0.12, mz[1] + 0.02), 0.24 * k, 0.17 * k, HIP["muzzle"], 0)
    for nx in (0.06, 0.2): E(d, *P(mz[0] + nx, mz[1] + 0.12), 0.028 * k, 0.035 * k, INK, 0)
    if mouth <= 0.02:
        sm = P(mz[0] - 0.02, mz[1] - 0.06); smile(d, *sm, 0.13 * k, "happy" if expr in ("happy", "joy") else expr if expr != "wow" else "wow", 4 * s ** 0.5)
    # cheeks, eye, near ear
    E(d, *P(hx + 0.02, hy - 0.16), 0.085 * k, 0.055 * k, HIP["ear"], 0)
    er = (0.085 if baby else 0.065) * k
    eye(d, *P(hx + 0.1, hy + 0.12), er, open_, (f * look[0], look[1]), expr)
    ea = 0.12 * math.sin(t * 7) * ear
    merged(d, [EL(*P(hx - 0.16, hy + hr * 0.88), 0.1 * k, 0.12 * k, HIP["back"], f * (-0.4 + ea))], ow)
    E(d, *P(hx - 0.155, hy + hr * 0.88), 0.05 * k, 0.065 * k, HIP["ear"], 0)
    for tx, ty in toes:
        for i in (-1, 0, 1): E(d, tx + f * (0.05 + i * 0.075) * k, ty + 0.0 * k, 0.026 * k, 0.03 * k, HIP["nail"], 0)
    if baby:   # wet shine
        LN(d, curve(P(-0.42, cy + 0.27), P(-0.2, cy + 0.4), P(0.08, cy + 0.36)), (158, 148, 170), 5 * s)
    if bow:
        bx, by = P(hx - 0.02, hy + hr * 1.02)
        poly(d, [(bx, by), (bx - 0.2 * k, by - 0.12 * k), (bx - 0.2 * k, by + 0.12 * k)], bow, 4); poly(d, [(bx, by), (bx + 0.2 * k, by - 0.12 * k), (bx + 0.2 * k, by + 0.12 * k)], bow, 4)
        E(d, bx, by, 0.06 * k, 0.06 * k, bow, 4)
    return P(mz[0] + 0.25, mz[1])


_BG = {}


def den_bg():
    """warm indoor den: wooden wall, straw floor, a heat lamp."""
    if "den" in _BG: return _BG["den"]
    img = vgrad(SW, SH, (246, 214, 170), (232, 188, 140)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(9): LN(d, [(i * 140 - 20, 0), (i * 140 - 20, 1160)], (222, 178, 130), 8)
    for y in (420, 860): LN(d, [(0, y), (1080, y)], (222, 178, 130), 6)
    d.rectangle([0, S(1150), SW, SH], fill=(240, 206, 120)); LN(d, [(0, 1150), (1080, 1150)], (190, 140, 86), 14)
    for i in range(420):
        x, y = rnd(3, i) * 1120 - 20, 1165 + rnd(4, i) ** 1.1 * 760; a = rnd(5, i) * 3.1; l = 26 + 40 * rnd(6, i)
        LN(d, [(x, y), (x + l * math.cos(a), y + l * math.sin(a) * 0.35)], [(250, 224, 150), (222, 182, 92), (206, 164, 80)][i % 3], 5)
    _BG["den"] = img; return img


def yard_bg():
    """zoo yard: sky, trees, pool."""
    if "yard" in _BG: return _BG["yard"]
    img = vgrad(SW, SH, (140, 208, 246), (222, 244, 252)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(12):
        x = i * 105 - 30; r = 110 + 40 * rnd(8, i); E(d, x, 960 - 30 * rnd(9, i), r, r * 0.9, [(116, 184, 116), (100, 170, 106)][i % 2], 0)
    d.rectangle([0, S(1010), SW, SH], fill=(150, 200, 116))
    for i in range(12): d.rounded_rectangle([S(i * 100 - 10), S(930), S(i * 100 + 20), S(1050)], radius=S(8), fill=(190, 140, 92), outline=INK, width=int(S(4)))
    for y in (962, 1008): LN(d, [(0, y), (1080, y)], INK, 20); LN(d, [(0, y), (1080, y)], (206, 156, 104), 12)
    E(d, 700, 1500, 620, 150, (116, 160, 92), 0); E(d, 700, 1495, 590, 132, (104, 190, 226), 0)
    for i in range(60): 
        x, y = rnd(21, i) * 1080, 1080 + rnd(22, i) * 260
        LN(d, [(x, y), (x + 5, y - 16)], (124, 176, 96), 5)
    _BG["yard"] = img; return img


def snowfall(d, t, n=46, y1=1920, col=(255, 255, 255)):
    for i in range(n):
        u = (rnd(31, i) + t * (0.06 + 0.05 * rnd(32, i))) % 1.0
        x = rnd(33, i) * 1080 + 26 * math.sin(t * 1.1 + i); r = 4 + 5 * rnd(34, i)
        E(d, x, -20 + u * (y1 + 40), r, r, col, 0)


def draw_xtree(d, x, base, h, t=0.0):
    d.rectangle([S(x - h * 0.06), S(base - h * 0.14), S(x + h * 0.06), S(base)], fill=(140, 96, 64), outline=INK, width=int(S(5)))
    for i, (w, a, b) in enumerate([(0.42, 0.1, 0.5), (0.34, 0.34, 0.74), (0.24, 0.6, 0.96)]):
        poly(d, [(x - w * h, base - a * h), (x, base - b * h), (x + w * h, base - a * h)], [(60, 150, 96), (70, 166, 104), (82, 180, 114)][i], 6)
    for i in range(10):
        a = 0.16 + 0.07 * i; w = 0.3 * (1 - a) ; xx = x + math.sin(i * 2.3) * w * h
        k = 0.6 + 0.4 * math.sin(t * 3 + i * 1.9)
        E(d, xx, base - a * h, 9 + 4 * k, 9 + 4 * k, [(255, 210, 70), (255, 110, 130), (120, 200, 255)][i % 3], 3)
    pts = [(x + (0.075 if i % 2 == 0 else 0.032) * h * math.sin(i * math.pi / 5), base - 0.97 * h - (0.075 if i % 2 == 0 else 0.032) * h * math.cos(i * math.pi / 5)) for i in range(10)]
    poly(d, pts, (255, 214, 70), 5)


def draw_crate(d, x, base, w, h, open_=0.0, label=True):
    """a delivery crate with a bow; the lid lifts with open_ 0..1."""
    d.rounded_rectangle([S(x - w / 2), S(base - h), S(x + w / 2), S(base)], radius=S(12), fill=(214, 166, 110), outline=INK, width=int(S(8)))
    for i in (1, 2): LN(d, [(x - w / 2 + 8, base - h * i / 3), (x + w / 2 - 8, base - h * i / 3)], (178, 130, 80), 7)
    d.rectangle([S(x - 26), S(base - h + 4), S(x + 26), S(base - 4)], fill=(236, 76, 92)); LN(d, [(x - 26, base - h + 4), (x - 26, base - 4)], INK, 4); LN(d, [(x + 26, base - h + 4), (x + 26, base - 4)], INK, 4)


def draw_scale(d, x, base, s=1.0, txt="13 LB", needle=0.2):
    """flat animal scale with a dial."""
    k = 100 * s
    merged(d, [PG([(x - 1.9 * k, base - 0.35 * k), (x + 1.9 * k, base - 0.35 * k), (x + 1.7 * k, base), (x - 1.7 * k, base)], (120, 160, 200))], 7)
    d.rounded_rectangle([S(x - 2.1 * k), S(base - 0.55 * k), S(x + 2.1 * k), S(base - 0.33 * k)], radius=S(0.1 * k), fill=(226, 232, 242), outline=INK, width=int(S(7)))


def draw_frame(img, cx, cy, w, h, col=(214, 166, 90)):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(cx - w / 2 + 8), S(cy - h / 2 + 12), S(cx + w / 2 + 8), S(cy + h / 2 + 12)], radius=S(16), fill=INK)
    d.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], radius=S(16), fill=col, outline=INK, width=int(S(7)))
    d.rounded_rectangle([S(cx - w / 2 + 24), S(cy - h / 2 + 24), S(cx + w / 2 - 24), S(cy + h / 2 - 24)], radius=S(8), fill=(226, 242, 250), outline=INK, width=int(S(4)))


def draw_hippo_house(d, x, base, s=1.0, t=0.0, name="POPPY"):
    k = 100 * s
    poly(d, [(x - 1.7 * k, base), (x - 1.7 * k, base - 1.7 * k), (x + 1.7 * k, base - 1.7 * k), (x + 1.7 * k, base)], (255, 206, 146), 8)
    poly(d, [(x - 2.0 * k, base - 1.65 * k), (x, base - 2.7 * k), (x + 2.0 * k, base - 1.65 * k)], (232, 96, 92), 8)
    d.pieslice([S(x - 0.85 * k), S(base - 1.4 * k), S(x + 0.85 * k), S(base + 0.3 * k)], 180, 360, fill=(120, 80, 60), outline=INK, width=int(S(7)))
    d.rectangle([S(x - 0.85 * k), S(base - 0.55 * k), S(x + 0.85 * k), S(base)], fill=(120, 80, 60)); LN(d, [(x - 0.85 * k, base - 0.56 * k), (x - 0.85 * k, base)], INK, 7); LN(d, [(x + 0.85 * k, base - 0.56 * k), (x + 0.85 * k, base)], INK, 7)
    d.rounded_rectangle([S(x - 0.8 * k), S(base - 2.02 * k), S(x + 0.8 * k), S(base - 1.56 * k)], radius=S(0.08 * k), fill=(255, 250, 236), outline=INK, width=int(S(5)))
    text_center(d, x, base - 1.79 * k, name, 0.34 * k)
