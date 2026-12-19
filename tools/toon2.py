"""More flat-cartoon characters, props and sets for Good News Toons (ep011+). Same look as toon.py:
bold ink outlines, flat fills, round friendly shapes, eyes that blink (craft.draw_eyes / craft.blink).
All functions take design coords (1080x1920 space) and draw on the 2x canvas."""
import math, random
from PIL import Image, ImageDraw
from toon import *
import craft
from craft import draw_eyes, tint, rnd

INK = C["ink"]


def E(d, cx, cy, rx, ry, fill, ow=6, outline=INK):
    d.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], fill=fill, outline=outline, width=int(S(ow)) if ow else 0)


def LN(d, pts, col, w):
    d.line([(S(x), S(y)) for x, y in pts], fill=col, width=int(S(w)), joint="curve")


def thick(d, pts, col, w, ow=6):
    LN(d, pts, INK, w + ow * 2)
    LN(d, pts, col, w)
    for x, y in (pts[0], pts[-1]):
        E(d, x, y, w / 2, w / 2, col, 0)


def poly(d, pts, fill, ow=6):
    d.polygon([(S(x), S(y)) for x, y in pts], fill=fill, outline=INK, width=int(S(ow)))


# ======================================================================= BEAR (black bear cub)
BEAR = dict(body=(58, 46, 44), belly=(84, 68, 62), snout=(196, 160, 120), inner=(150, 110, 100))


def draw_bear(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, open_=1.0, expr="happy", bandage=0.0, head=0.0, squash=0.0, sit=0.0, sore=0.0):
    """black bear cub, side/three-quarter view. (x, y) = ground point between the feet.
    walk 0..1 stride amount, head -1..1 look down/up, bandage 0..1 white wraps on the paws, squash +/-"""
    f = facing; k = 100 * s
    sy = 1 - squash; sx = 1 + squash * 0.6
    def P(px, py): return (x + f * px * k * sx, y - py * k * sy)
    col = BEAR["body"]; dark = tint(col, 0.8)
    # legs: back pair first (darker)
    for i, (lx, ph) in enumerate([(-0.55, 0.0), (0.45, math.pi), (-0.4, math.pi), (0.6, 0.0)]):
        sw = math.sin(phase + ph) * 0.22 * walk
        lift = max(0.0, math.sin(phase + ph)) * 0.12 * walk
        top = P(lx, 0.55 - 0.25 * sit if lx < 0 else 0.55); foot = P(lx + sw, 0.06 + lift)
        thick(d, [top, foot], dark if i < 2 else col, 0.30 * k, 5 * s)
        E(d, foot[0] + f * 6 * s, foot[1], 0.17 * k, 0.09 * k, dark if i < 2 else col, 5 * s)
        if sore > 0:
            E(d, foot[0] + f * 6 * s, foot[1] + 0.02 * k, 0.15 * k, 0.05 * k, (255, 120, 70), 0)
        if bandage > 0 and i >= 2:
            E(d, foot[0] + f * 6 * s, foot[1] - 0.04 * k, 0.18 * k, 0.07 * k * bandage + 1, C["white"], 4 * s)
    # body
    bx, by = P(-0.05, 0.78 - 0.08 * sit)
    E(d, bx, by, 0.82 * k * sx, 0.5 * k * sy, col, 6 * s)
    E(d, *P(0.15, 0.62), 0.4 * k, 0.2 * k, BEAR["belly"], 0)
    # stub tail
    E(d, *P(-0.86, 0.95), 0.1 * k, 0.08 * k, col, 5 * s)
    # head
    hx, hy = P(0.78, 1.18 + 0.12 * head)
    for ex in (-0.22, 0.2):   # ears
        E(d, hx + f * ex * k, hy - 0.34 * k, 0.15 * k, 0.15 * k, col, 6 * s)
        E(d, hx + f * ex * k, hy - 0.34 * k, 0.07 * k, 0.07 * k, BEAR["inner"], 0)
    E(d, hx, hy, 0.42 * k, 0.38 * k, col, 6 * s)
    sxn, syn = hx + f * 0.3 * k, hy + 0.1 * k
    E(d, sxn, syn, 0.24 * k, 0.17 * k, BEAR["snout"], 5 * s)
    E(d, sxn + f * 0.14 * k, syn - 0.05 * k, 0.08 * k, 0.06 * k, INK, 0)
    if expr == "joy" or expr == "happy":
        d.arc([S(sxn - 0.12 * k), S(syn - 0.02 * k), S(sxn + 0.1 * k), S(syn + 0.12 * k)], 20, 160, fill=INK, width=int(S(4 * s)))
    draw_eyes(d, hx + f * 0.02 * k, hy - 0.06 * k, 0.07 * k, open_, (f * 0.6, 0), gap=0.26 * k, expr=expr)
    E(d, hx - f * 0.18 * k, hy + 0.12 * k, 0.06 * k, 0.04 * k, (210, 120, 120), 0)


# ======================================================================= SLOTH (hangs under a rope)
SLOTH = dict(fur=(170, 140, 108), face=(236, 214, 180), mask=(92, 66, 50), claw=(60, 44, 34))


def draw_sloth(d, x, rope_y, s=1.0, reach=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), sway=0.0):
    """three-toed sloth hanging under a horizontal rope at rope_y; reach -1..1 swaps which arm is forward
    (hand-over-hand climbing driven by a phase). x = body centre."""
    k = 100 * s
    col = SLOTH["fur"]; dark = tint(col, 0.82)
    by = rope_y + 0.9 * k
    bx = x + sway * 10
    hands = [(x - 0.55 * k + reach * 0.25 * k, rope_y), (x + 0.55 * k - reach * 0.25 * k, rope_y)]
    feet = [(x - 0.35 * k - reach * 0.2 * k, rope_y), (x + 0.75 * k + reach * 0.2 * k, rope_y)]
    for (hx, hy) in feet:
        thick(d, [(bx + 0.25 * k * (1 if hx > x else -1), by + 0.1 * k), (hx, hy + 0.1 * k)], dark, 0.24 * k, 5 * s)
    E(d, bx, by, 0.62 * k, 0.48 * k, col, 6 * s)                  # body
    for (hx, hy) in hands:
        thick(d, [(bx + 0.2 * k * (1 if hx > x else -1), by - 0.15 * k), (hx, hy + 0.12 * k)], col, 0.24 * k, 5 * s)
    for (hx, hy) in hands + feet:                                   # claws hooked over the rope
        for c in (-1, 0, 1):
            d.arc([S(hx + c * 0.06 * k - 0.07 * k), S(hy - 0.08 * k), S(hx + c * 0.06 * k + 0.07 * k), S(hy + 0.08 * k)], 180, 360, fill=SLOTH["claw"], width=int(S(5 * s)))
    # head (hangs at the front, looking out at us)
    hx, hy = bx + 0.55 * k, by + 0.12 * k
    E(d, hx, hy, 0.36 * k, 0.33 * k, col, 6 * s)
    E(d, hx, hy + 0.03 * k, 0.29 * k, 0.24 * k, SLOTH["face"], 0)
    for sgn in (-1, 1):   # dark eye stripes
        poly(d, [(hx + sgn * 0.04 * k, hy - 0.04 * k), (hx + sgn * 0.27 * k, hy - 0.02 * k), (hx + sgn * 0.25 * k, hy + 0.1 * k), (hx + sgn * 0.05 * k, hy + 0.05 * k)], SLOTH["mask"], 0)
    draw_eyes(d, hx, hy + 0.02 * k, 0.055 * k, open_, look, gap=0.3 * k, expr=expr)
    E(d, hx, hy + 0.13 * k, 0.06 * k, 0.04 * k, INK, 0)
    d.arc([S(hx - 0.1 * k), S(hy + 0.1 * k), S(hx + 0.1 * k), S(hy + 0.22 * k)], 20, 160, fill=INK, width=int(S(4 * s)))


def draw_rope(d, x0, y0, x1, y1, sag=30, col=(190, 150, 90), w=12, t=0.0, vines=True):
    pts = []
    for i in range(25):
        u = i / 24
        pts.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + sag * math.sin(u * math.pi)))
    LN(d, pts, INK, w + 8); LN(d, pts, col, w)
    for i in range(1, 24, 2):   # twist marks
        px, py = pts[i]
        d.line([(S(px - 4), S(py - w / 2 + 2)), (S(px + 4), S(py + w / 2 - 2))], fill=tint(col, 0.7), width=int(S(3)))
    if vines:
        for i in range(3, 22, 4):
            px, py = pts[i]
            E(d, px, py + 10, 14, 8, (90, 170, 80), 3)
    return pts


def rope_y(pts, x):
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        if min(ax, bx) <= x <= max(ax, bx):
            u = (x - ax) / max(1e-6, bx - ax)
            return ay + (by - ay) * u
    return pts[-1][1]


def draw_tree(d, x, base, h, crown=(70, 160, 80), trunk=(120, 84, 54), r=None, seed=0):
    r = r or h * 0.32
    d.rectangle([S(x - 18), S(base - h * 0.75), S(x + 18), S(base)], fill=trunk, outline=INK, width=int(S(5)))
    rr = random.Random(seed)
    for i in range(5):
        cx = x + rr.uniform(-r * 0.6, r * 0.6); cy = base - h * 0.75 + rr.uniform(-r * 0.5, r * 0.2)
        E(d, cx, cy, r * rr.uniform(0.55, 0.8), r * rr.uniform(0.45, 0.65), tint(crown, 0.85 + 0.15 * i / 4), 5)


# ======================================================================= PAPER WASP
WASP = dict(body=(52, 40, 34), stripe=(255, 196, 40), wing=(214, 236, 255), face=(255, 196, 40))


def draw_wasp(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, expr="happy", pattern=0, front=False, fly=True):
    """friendly cartoon paper wasp. pattern = which yellow face marking (0..4) so individuals look different.
    front=True draws the face straight-on (for the 'face cells' shots)."""
    k = 100 * s; f = facing
    flap = math.sin(t * 2 * math.pi * 7) if fly else 0.3
    if not front:
        # wings (behind)
        for i, off in enumerate((-0.05, 0.12)):
            a = -0.9 + 0.5 * flap + i * 0.2
            wx, wy = x - f * 0.05 * k, y - 0.25 * k
            pts = [(wx, wy), (wx - f * math.cos(a) * 0.6 * k, wy - abs(math.sin(a)) * 0.6 * k - 0.12 * k), (wx - f * (0.3 + 0.3 * math.cos(a)) * k, wy - 0.1 * k), (wx - f * 0.45 * k, wy + 0.02 * k)]
            poly(d, pts, WASP["wing"], 4 * s)
        # abdomen
        ax, ay = x - f * 0.55 * k, y + 0.05 * k
        E(d, ax, ay, 0.5 * k, 0.3 * k, WASP["stripe"], 6 * s)
        for sx_ in (-0.25, 0.0, 0.25):
            d.line([(S(ax + f * sx_ * k), S(ay - 0.27 * k)), (S(ax + f * sx_ * k), S(ay + 0.27 * k))], fill=WASP["body"], width=int(S(0.09 * k)))
        poly(d, [(ax - f * 0.48 * k, ay - 0.04 * k), (ax - f * 0.66 * k, ay + 0.02 * k), (ax - f * 0.48 * k, ay + 0.08 * k)], WASP["body"], 3 * s)
        E(d, x, y - 0.02 * k, 0.24 * k, 0.2 * k, WASP["body"], 6 * s)                  # thorax
        for i in range(3):                                                               # legs
            lx = x + f * (-0.12 + i * 0.12) * k
            LN(d, [(lx, y + 0.12 * k), (lx + f * 0.06 * k, y + 0.38 * k), (lx + f * 0.12 * k, y + 0.46 * k)], INK, 5 * s)
        hx, hy = x + f * 0.36 * k, y - 0.08 * k
    else:
        hx, hy = x, y
    hr = 0.3 * k if not front else 0.62 * k
    # antennae
    for sgn in (-1, 1):
        bx = hx + sgn * hr * 0.35
        LN(d, [(bx, hy - hr * 0.8), (bx + sgn * hr * 0.4, hy - hr * 1.5 + 0.03 * k * math.sin(t * 5 + sgn)), (bx + sgn * hr * 0.75, hy - hr * 1.6)], INK, max(3, 0.05 * k))
    E(d, hx, hy, hr, hr * 0.95, WASP["body"], 6 * s)
    # face markings: individual patterns (the thing the wasps recognise)
    pat = pattern % 5
    fy = hy + hr * 0.1
    E(d, hx, fy + hr * 0.35, hr * 0.55, hr * 0.32, WASP["face"], 0)               # clypeus
    if pat == 0:
        E(d, hx, fy + hr * 0.32, hr * 0.12, hr * 0.12, WASP["body"], 0)
    elif pat == 1:
        d.rectangle([S(hx - hr * 0.06), S(fy + hr * 0.1), S(hx + hr * 0.06), S(fy + hr * 0.55)], fill=WASP["body"])
    elif pat == 2:
        for sgn in (-1, 1): E(d, hx + sgn * hr * 0.22, fy + hr * 0.35, hr * 0.08, hr * 0.08, WASP["body"], 0)
    elif pat == 3:
        poly(d, [(hx - hr * 0.2, fy + hr * 0.2), (hx + hr * 0.2, fy + hr * 0.2), (hx, fy + hr * 0.55)], WASP["body"], 0)
    # brow stripe
    d.rounded_rectangle([S(hx - hr * 0.5), S(fy - hr * 0.62), S(hx + hr * 0.5), S(fy - hr * 0.5)], radius=S(hr * 0.06), fill=WASP["face"])
    if pat in (1, 4):
        E(d, hx, fy - hr * 0.75, hr * 0.1, hr * 0.08, WASP["face"], 0)
    draw_eyes(d, hx + (f * hr * 0.15 if not front else 0), fy - hr * 0.2, hr * (0.2 if not front else 0.22), open_, (f * 0.4 if not front else 0, 0), gap=hr * 0.95, expr=expr)


# ======================================================================= WALRUS
WALRUS = dict(body=(176, 120, 96), dark=(140, 92, 74), muzzle=(222, 176, 150), tusk=(250, 246, 232))


def draw_walrus(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, expr="happy", lift=0.0, calf=False):
    """resting Pacific walrus lying on the beach; (x, y) = ground contact centre. lift 0..1 raises the head."""
    k = 100 * s; f = facing
    br = 1 + 0.02 * math.sin(t * 2.2)
    col = WALRUS["body"] if not calf else (150, 110, 92)
    E(d, x - f * 0.2 * k, y - 0.42 * k * br, 0.95 * k, 0.45 * k * br, col, 6 * s)             # body
    poly(d, [(x - f * 1.05 * k, y - 0.25 * k), (x - f * 1.45 * k, y - 0.05 * k), (x - f * 1.25 * k, y + 0.02 * k), (x - f * 0.95 * k, y - 0.08 * k)], WALRUS["dark"], 5 * s)  # tail flippers
    poly(d, [(x + f * 0.2 * k, y - 0.2 * k), (x + f * 0.55 * k, y + 0.02 * k), (x + f * 0.1 * k, y + 0.02 * k)], WALRUS["dark"], 5 * s)                                    # front flipper
    for i in range(4):                                                                             # skin folds
        cx = x - f * (0.6 - i * 0.28) * k
        d.arc([S(cx - 0.12 * k), S(y - 0.8 * k), S(cx + 0.12 * k), S(y - 0.2 * k)], 250, 290, fill=WALRUS["dark"], width=int(S(4 * s)))
    hx, hy = x + f * 0.62 * k, y - (0.68 + 0.25 * lift) * k
    E(d, hx, hy, 0.38 * k, 0.34 * k, col, 6 * s)
    mx, my = hx + f * 0.18 * k, hy + 0.14 * k
    if not calf:
        for sgn in (-0.08, 0.08):                                                                  # tusks
            poly(d, [(mx + f * sgn * k - 0.035 * k, my + 0.05 * k), (mx + f * sgn * k + 0.035 * k, my + 0.05 * k), (mx + f * sgn * k + 0.01 * k, my + 0.5 * k)], WALRUS["tusk"], 4 * s)
    for sgn in (-1, 1):
        E(d, mx + sgn * 0.12 * k, my, 0.15 * k, 0.12 * k, WALRUS["muzzle"], 5 * s)
    for i in range(3):
        for sgn in (-1, 1):
            d.ellipse([S(mx + sgn * (0.08 + 0.06 * i) * k - 3), S(my - 0.03 * k + 0.04 * k * (i % 2) - 3), S(mx + sgn * (0.08 + 0.06 * i) * k + 3), S(my - 0.03 * k + 0.04 * k * (i % 2) + 3)], fill=INK)
    E(d, mx, my - 0.1 * k, 0.07 * k, 0.05 * k, INK, 0)
    draw_eyes(d, hx - f * 0.02 * k, hy - 0.14 * k, 0.05 * k, open_, (f * 0.5, 0), gap=0.26 * k, expr=expr)


# ======================================================================= WOODHEN (flightless island rail)
HEN = dict(body=(128, 96, 64), dark=(96, 70, 46), wing=(150, 114, 78), bill=(220, 190, 150), leg=(210, 140, 110), eye=(200, 50, 40))


def draw_woodhen(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, open_=1.0, peck=0.0, expr="happy", hop=0.0):
    """plump brown flightless rail. (x, y) = feet. peck 0..1 dips the head; walk 0..1 stride."""
    k = 100 * s; f = facing
    y = y - hop * 40 * s
    for i, ph in enumerate((0, math.pi)):
        sw = math.sin(phase + ph) * 0.18 * walk
        lift = max(0, math.sin(phase + ph)) * 0.1 * walk
        kx = x + f * (0.02 + 0.06 * i) * k
        LN(d, [(kx, y - 0.45 * k), (kx + f * sw * k, y - 0.2 * k - lift * k), (kx + f * (sw + 0.05) * k, y - lift * k)], HEN["leg"], 0.06 * k)
        LN(d, [(kx + f * (sw - 0.06) * k, y - lift * k), (kx + f * (sw + 0.16) * k, y - lift * k)], HEN["leg"], 0.05 * k)
    poly(d, [(x - f * 0.4 * k, y - 0.7 * k), (x - f * 0.75 * k, y - 0.95 * k), (x - f * 0.62 * k, y - 0.6 * k)], HEN["dark"], 5 * s)   # tail
    E(d, x, y - 0.68 * k, 0.48 * k, 0.36 * k, HEN["body"], 6 * s)
    E(d, x - f * 0.05 * k, y - 0.7 * k, 0.28 * k, 0.18 * k, HEN["wing"], 5 * s)
    for i in range(3):
        d.arc([S(x - f * (0.15 - i * 0.08) * k - 0.08 * k), S(y - 0.78 * k), S(x - f * (0.15 - i * 0.08) * k + 0.08 * k), S(y - 0.6 * k)], 30, 150, fill=HEN["dark"], width=int(S(3 * s)))
    hx = x + f * (0.42 + 0.12 * peck) * k; hy = y - (1.0 - 0.45 * peck) * k
    thick(d, [(x + f * 0.3 * k, y - 0.8 * k), (hx, hy)], HEN["body"], 0.22 * k, 5 * s)
    E(d, hx, hy, 0.2 * k, 0.18 * k, HEN["body"], 5 * s)
    poly(d, [(hx + f * 0.14 * k, hy - 0.04 * k), (hx + f * 0.46 * k, hy + 0.06 * k), (hx + f * 0.14 * k, hy + 0.08 * k)], HEN["bill"], 4 * s)
    E(d, hx + f * 0.04 * k, hy - 0.04 * k, 0.065 * k, 0.065 * k * max(0.1, open_), HEN["eye"], 3 * s)
    if open_ > 0.3:
        E(d, hx + f * 0.05 * k, hy - 0.04 * k, 0.03 * k, 0.03 * k, INK, 0)


# ======================================================================= MICROBES & LAB
def draw_bacterium(d, x, y, s=1.0, ang=0.0, col=(110, 210, 120), t=0.0, open_=1.0, face=True, glow=False):
    """friendly rod-shaped Bacillus with a little face."""
    k = 100 * s
    L, R = 0.55 * k, 0.2 * k
    ca, sa = math.cos(ang), math.sin(ang)
    def rot(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    pts = []
    for i in range(18):
        a = -math.pi / 2 + math.pi * i / 17
        pts.append(rot(L / 2 + math.cos(a) * R, math.sin(a) * R))
    for i in range(18):
        a = math.pi / 2 + math.pi * i / 17
        pts.append(rot(-L / 2 + math.cos(a) * R, math.sin(a) * R))
    if glow:
        E(d, x, y, L * 0.9 + R, R * 1.7, tint(col, 1.55), 0)
    poly(d, pts, col, 5 * s)
    for i in range(4):   # flagella
        a0 = (i / 4) * 2 * math.pi
        bx, by = rot(-L / 2 - R * 0.7, (i - 1.5) * R * 0.4)
        LN(d, [(bx, by), (bx - 24 * s * ca + 10 * s * math.sin(t * 6 + i), by - 24 * s * sa + 10 * s * math.cos(t * 6 + i))], tint(col, 0.6), 3 * s)
    if face:
        fx, fy = rot(L * 0.1, -R * 0.1)
        draw_eyes(d, fx, fy, 0.05 * k, open_, (0, 0), gap=0.16 * k)
        d.arc([S(fx - 0.06 * k), S(fy + 0.01 * k), S(fx + 0.06 * k), S(fy + 0.09 * k)], 20, 160, fill=INK, width=int(S(3 * s)))


def draw_cell(d, x, y, r, t=0.0, col=(170, 120, 220), fade=0.0, seed=0):
    """a lab-grown (cancer) cell drawn as a soft purple blob, no faces; fade 0..1 shrinks/pales it away."""
    rr = r * (1 - 0.6 * fade)
    if rr < 2: return
    pts = []
    for i in range(20):
        a = i / 20 * 2 * math.pi
        w = 1 + 0.08 * math.sin(a * 3 + t * 2 + seed) + 0.05 * math.sin(a * 5 - t + seed)
        pts.append((x + math.cos(a) * rr * w, y + math.sin(a) * rr * w))
    c = tuple(int(v + (240 - v) * fade) for v in col)
    poly(d, pts, c, 5)
    E(d, x + rr * 0.15, y - rr * 0.1, rr * 0.32, rr * 0.28, tint(c, 0.8), 0)


def draw_petri(d, x, y, r, fill=(250, 240, 210)):
    E(d, x, y + 10, r + 8, r * 0.42 + 8, tint(fill, 0.7), 0)
    E(d, x, y, r, r * 0.42, (230, 240, 250), 6)
    E(d, x, y + 4, r * 0.9, r * 0.36, fill, 0)


def draw_dropper(d, x, y, s=1.0, drip=0.0):
    k = 100 * s
    d.rounded_rectangle([S(x - 0.12 * k), S(y - 1.2 * k), S(x + 0.12 * k), S(y - 0.75 * k)], radius=S(0.1 * k), fill=(255, 110, 150), outline=INK, width=int(S(5)))
    poly(d, [(x - 0.09 * k, y - 0.78 * k), (x + 0.09 * k, y - 0.78 * k), (x + 0.03 * k, y), (x - 0.03 * k, y)], (220, 240, 255), 5)
    if drip > 0:
        dy = y + 10 + 120 * drip
        poly(d, [(x, dy - 18), (x + 10, dy + 4), (x, dy + 12), (x - 10, dy + 4)], (120, 220, 130), 3)


def draw_flask(d, x, y, s=1.0, liquid=(120, 220, 140)):
    k = 100 * s
    poly(d, [(x - 0.12 * k, y - 1.0 * k), (x + 0.12 * k, y - 1.0 * k), (x + 0.12 * k, y - 0.6 * k), (x + 0.45 * k, y), (x - 0.45 * k, y), (x - 0.12 * k, y - 0.6 * k)], (230, 244, 255), 6)
    poly(d, [(x - 0.3 * k, y - 0.25 * k), (x + 0.3 * k, y - 0.25 * k), (x + 0.42 * k, y - 0.03 * k), (x - 0.42 * k, y - 0.03 * k)], liquid, 0)


def make_lab_bg():
    img = vgrad(SW, SH, (226, 240, 250), (196, 220, 238)).convert("RGBA")
    d = ImageDraw.Draw(img)
    for x in range(0, W, 120):
        d.line([(S(x), 0), (S(x), S(1150))], fill=(214, 230, 244), width=int(S(3)))
    d.rectangle([0, S(1150), SW, S(1200)], fill=(150, 160, 180), outline=INK, width=int(S(6)))
    d.rectangle([0, S(1200), SW, SH], fill=(120, 130, 150))
    # shelf with bottles
    d.rectangle([S(80), S(520), S(1000), S(545)], fill=(170, 130, 90), outline=INK, width=int(S(5)))
    for i, cx in enumerate(range(130, 990, 120)):
        col = [(120, 200, 255), (255, 170, 90), (140, 230, 150), (240, 130, 190)][i % 4]
        h = 70 + 30 * (i % 3)
        d.rounded_rectangle([S(cx - 26), S(520 - h), S(cx + 26), S(520)], radius=S(10), fill=col, outline=INK, width=int(S(5)))
    return img


def draw_microscope(d, x, y, s=1.0):
    k = 100 * s
    d.rounded_rectangle([S(x - 0.7 * k), S(y - 0.15 * k), S(x + 0.7 * k), S(y)], radius=S(10), fill=(90, 100, 130), outline=INK, width=int(S(6)))
    thick(d, [(x - 0.3 * k, y - 0.15 * k), (x - 0.3 * k, y - 1.3 * k)], (110, 120, 160), 0.22 * k, 6)
    thick(d, [(x - 0.25 * k, y - 1.25 * k), (x + 0.3 * k, y - 1.75 * k)], (235, 235, 245), 0.26 * k, 6)
    d.rectangle([S(x - 0.1 * k), S(y - 0.62 * k), S(x + 0.55 * k), S(y - 0.52 * k)], fill=(110, 120, 160), outline=INK, width=int(S(5)))
    thick(d, [(x + 0.25 * k, y - 0.9 * k), (x + 0.25 * k, y - 0.66 * k)], (200, 200, 215), 0.1 * k, 5)


# ======================================================================= PARK / CITY
def make_park_bg(t=0.0):
    img = vgrad(SW, SH, (140, 205, 255), (222, 242, 255)).convert("RGBA")
    d = ImageDraw.Draw(img)
    rr = random.Random(7)
    for i in range(14):   # city skyline
        bx = -20 + i * 82 + rr.uniform(-10, 10); bh = rr.uniform(240, 560); bw = rr.uniform(60, 90)
        col = rr.choice([(176, 190, 214), (160, 176, 204), (190, 200, 222)])
        d.rectangle([S(bx), S(900 - bh), S(bx + bw), S(900)], fill=col, outline=tint(col, 0.75), width=int(S(4)))
        for wy in range(int(900 - bh + 30), 880, 46):
            for wx in range(int(bx + 12), int(bx + bw - 14), 26):
                d.rectangle([S(wx), S(wy), S(wx + 12), S(wy + 18)], fill=(232, 238, 250))
    wavy_band(d, 900, 24, 500, 0.3, (120, 200, 110))
    d.rectangle([0, S(960), SW, SH], fill=(110, 190, 100))
    return img


# ======================================================================= ARCTIC BEACH
def make_arctic_bg(t=0.0, dusk=False):
    top, bot = ((150, 190, 240), (236, 240, 250)) if not dusk else ((120, 120, 200), (250, 200, 170))
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle([0, S(860), SW, S(1080)], fill=(70, 130, 180))           # sea
    for i in range(10):
        x = (i * 140 + t * 20) % (W + 200) - 100
        d.rounded_rectangle([S(x), S(900 + (i % 3) * 50), S(x + 70), S(908 + (i % 3) * 50)], radius=S(4), fill=(120, 180, 220))
    wavy_band(d, 1040, 14, 400, 0.2, (196, 180, 150))                    # gravel barrier island
    d.rectangle([0, S(1080), SW, SH], fill=(184, 166, 136))
    rr = random.Random(3)
    for i in range(60):
        x, y = rr.uniform(0, W), rr.uniform(1100, 1900)
        E(d, x, y, 5, 3, (160, 142, 114), 0)
    return img


def draw_plane(d, x, y, s=1.0, col=(240, 244, 250)):
    k = 100 * s
    E(d, x, y, 0.9 * k, 0.16 * k, col, 5)
    poly(d, [(x - 0.1 * k, y), (x + 0.25 * k, y - 0.05 * k), (x - 0.2 * k, y + 0.55 * k), (x - 0.42 * k, y + 0.55 * k)], tint(col, 0.9), 5)
    poly(d, [(x - 0.75 * k, y - 0.05 * k), (x - 0.95 * k, y - 0.45 * k), (x - 0.8 * k, y - 0.45 * k), (x - 0.6 * k, y - 0.05 * k)], (255, 140, 60), 5)
    for i in range(4):
        E(d, x + (0.2 + i * 0.14) * k, y - 0.03 * k, 0.04 * k, 0.04 * k, (120, 190, 240), 3)


def draw_boat(d, x, y, s=1.0, col=(255, 120, 80)):
    k = 100 * s
    poly(d, [(x - 0.7 * k, y - 0.2 * k), (x + 0.8 * k, y - 0.2 * k), (x + 0.55 * k, y + 0.1 * k), (x - 0.6 * k, y + 0.1 * k)], col, 5)
    d.rectangle([S(x - 0.2 * k), S(y - 0.5 * k), S(x + 0.25 * k), S(y - 0.2 * k)], fill=(240, 240, 250), outline=INK, width=int(S(5)))


def draw_signpost(d, x, base, text, size=40, col=(255, 236, 190)):
    d.rectangle([S(x - 10), S(base - 260), S(x + 10), S(base)], fill=(130, 90, 60), outline=INK, width=int(S(5)))
    tw = text_w(text, size) + 50
    d.rounded_rectangle([S(x - tw / 2), S(base - 330), S(x + tw / 2), S(base - 230)], radius=S(16), fill=col, outline=INK, width=int(S(6)))
    text_center(d, x, base - 280, text, size)


# ======================================================================= MUSEUM / LONDON
BRICK = (196, 96, 70); STONE = (240, 226, 196); IRON = (56, 110, 104); GLASS = (170, 214, 236)


def draw_market_hall(d, cx, base, s=1.0, t=0.0, shabby=0.0, lit=0.0):
    """Victorian market hall facade (original drawing, generic): brick, stone bands, arched windows, a dome.
    shabby 0..1 adds boarded windows and cracks; lit 0..1 warms the windows."""
    k = 100 * s
    w, h = 4.6 * k, 2.4 * k
    x0, x1, top = cx - w / 2, cx + w / 2, base - h
    d.rectangle([S(x0), S(top), S(x1), S(base)], fill=BRICK, outline=INK, width=int(S(7)))
    for yy in (top + 0.15 * k, top + 1.3 * k):
        d.rectangle([S(x0), S(yy), S(x1), S(yy + 0.14 * k)], fill=STONE, outline=INK, width=int(S(4)))
    # dome
    d.chord([S(cx - 0.9 * k), S(top - 1.0 * k), S(cx + 0.9 * k), S(top + 0.8 * k)], 180, 360, fill=IRON, outline=INK, width=int(S(7)))
    for i in range(-2, 3):
        LN(d, [(cx + i * 0.32 * k, top - 0.05 * k), (cx + i * 0.12 * k, top - 0.98 * k)], tint(IRON, 0.7), 5)
    E(d, cx, top - 1.08 * k, 0.12 * k, 0.12 * k, (255, 206, 60), 5)
    warm = tuple(int(GLASS[i] + ((255, 220, 140)[i] - GLASS[i]) * lit) for i in range(3))
    for i in range(5):  # arched windows
        wx = x0 + (0.55 + i * 0.875) * k
        ww, wh = 0.5 * k, 0.75 * k
        wy = top + 0.4 * k
        d.rectangle([S(wx - ww / 2), S(wy + ww / 2), S(wx + ww / 2), S(wy + wh)], fill=warm, outline=INK, width=int(S(5)))
        d.pieslice([S(wx - ww / 2), S(wy), S(wx + ww / 2), S(wy + ww)], 180, 360, fill=warm, outline=INK, width=int(S(5)))
        if shabby > 0.5 and i % 2 == 0:
            for j in range(3):
                d.rectangle([S(wx - ww / 2 - 6), S(wy + 0.3 * k + j * 0.15 * k), S(wx + ww / 2 + 6), S(wy + 0.36 * k + j * 0.15 * k)], fill=(150, 110, 70), outline=INK, width=int(S(3)))
    # big arched entrance
    d.rectangle([S(cx - 0.45 * k), S(base - 0.8 * k), S(cx + 0.45 * k), S(base)], fill=(70, 60, 60) if lit < 0.5 else (255, 214, 120), outline=INK, width=int(S(6)))
    d.pieslice([S(cx - 0.45 * k), S(base - 1.25 * k), S(cx + 0.45 * k), S(base - 0.35 * k)], 180, 360, fill=(70, 60, 60) if lit < 0.5 else (255, 214, 120), outline=INK, width=int(S(6)))
    if shabby > 0:
        a = int(255 * shabby)
        for i in range(3):
            px = x0 + (0.8 + i * 1.5) * k
            LN(d, [(px, top + 0.3 * k), (px + 20, top + 0.55 * k), (px - 10, top + 0.8 * k)], tint(BRICK, 0.55), 4)


def draw_train(d, x, y, s=1.0, col=(240, 244, 250), stripe=(60, 160, 190)):
    """generic commuter train side view (no livery/logos). (x, y) = front bottom."""
    k = 100 * s
    for c in range(2):
        cx0 = x - (c + 1) * 3.2 * k
        d.rounded_rectangle([S(cx0), S(y - 1.1 * k), S(cx0 + 3.1 * k), S(y)], radius=S(0.25 * k), fill=col, outline=INK, width=int(S(6)))
        d.rectangle([S(cx0), S(y - 0.42 * k), S(cx0 + 3.1 * k), S(y - 0.3 * k)], fill=stripe)
        for i in range(5):
            d.rounded_rectangle([S(cx0 + (0.2 + i * 0.58) * k), S(y - 0.95 * k), S(cx0 + (0.62 + i * 0.58) * k), S(y - 0.55 * k)], radius=S(8), fill=(150, 200, 230), outline=INK, width=int(S(4)))
    poly(d, [(x, y - 1.1 * k), (x + 0.4 * k, y - 0.5 * k), (x + 0.4 * k, y), (x, y)], col, 6)


def draw_mosaic(d, cx, cy, size, t=0.0, reveal=1.0):
    """Roman-style floor mosaic (original pattern): border, knot, little tiles."""
    n = 12; cell = size / n
    cols = [(196, 92, 60), (238, 220, 180), (60, 70, 100), (220, 180, 90)]
    for i in range(n):
        for j in range(n):
            if (i + j) / (2 * n) > reveal: continue
            x0, y0 = cx - size / 2 + i * cell, cy - size / 2 + j * cell
            ring = min(i, j, n - 1 - i, n - 1 - j)
            c = cols[ring % 4] if ring < 3 else cols[(i * 3 + j * 5) % 4 if (i - n / 2) ** 2 + (j - n / 2) ** 2 < 6 else 1]
            d.rectangle([S(x0 + 1.5), S(y0 + 1.5), S(x0 + cell - 1.5), S(y0 + cell - 1.5)], fill=c)
    d.rectangle([S(cx - size / 2), S(cy - size / 2), S(cx + size / 2), S(cy + size / 2)], outline=INK, width=int(S(6)))


def draw_chair(d, x, y, s=1.0, col=(150, 96, 60)):
    k = 100 * s
    d.rectangle([S(x - 0.5 * k), S(y - 0.55 * k), S(x + 0.5 * k), S(y - 0.42 * k)], fill=col, outline=INK, width=int(S(5)))
    for lx in (-0.42, 0.42):
        d.rectangle([S(x + lx * k - 6), S(y - 0.42 * k), S(x + lx * k + 6), S(y)], fill=tint(col, 0.8), outline=INK, width=int(S(3)))
    d.rounded_rectangle([S(x - 0.45 * k), S(y - 1.35 * k), S(x + 0.45 * k), S(y - 0.55 * k)], radius=S(0.3 * k), fill=(170, 40, 60), outline=INK, width=int(S(5)))


def draw_dress(d, x, y, s=1.0):
    k = 100 * s
    poly(d, [(x - 0.25 * k, y - 1.6 * k), (x + 0.25 * k, y - 1.6 * k), (x + 0.3 * k, y - 1.0 * k), (x + 0.7 * k, y), (x - 0.7 * k, y), (x - 0.3 * k, y - 1.0 * k)], (40, 36, 48), 6)
    E(d, x, y - 1.7 * k, 0.12 * k, 0.12 * k, (200, 200, 210), 4)
    d.rectangle([S(x - 0.05 * k), S(y), S(x + 0.05 * k), S(y + 0.3 * k)], fill=(150, 130, 90), outline=INK, width=int(S(3)))


def draw_blob(d, x, y, r, t=0.0, col=(226, 214, 170)):
    """the fatberg chunk: a lumpy, harmless-looking beige blob (in a glass case) - kept cute, not gross."""
    pts = []
    for i in range(22):
        a = i / 22 * 2 * math.pi
        w = 1 + 0.12 * math.sin(a * 4 + 1.3) + 0.06 * math.sin(a * 7 + t)
        pts.append((x + math.cos(a) * r * w, y + math.sin(a) * r * w * 0.8))
    poly(d, pts, col, 6)
    for i in range(5):
        E(d, x + math.cos(i * 1.7) * r * 0.5, y + math.sin(i * 2.3) * r * 0.35, r * 0.08, r * 0.06, tint(col, 0.85), 0)


def draw_case(d, x, base, w, h):
    d.rectangle([S(x - w / 2 - 20), S(base), S(x + w / 2 + 20), S(base + 90)], fill=(120, 90, 70), outline=INK, width=int(S(6)))
    d.rectangle([S(x - w / 2), S(base - h), S(x + w / 2), S(base)], outline=INK, width=int(S(6)))
    LN(d, [(x - w / 2 + 30, base - h + 30), (x - w / 2 + 80, base - h + 110)], C["white"], 8)


# ======================================================================= PROMO END CARD (HappyTails Emporium)
STORE = dict(cream=(255, 247, 236), orange=(255, 138, 61), green=(61, 190, 110), ink=(43, 29, 20))


def draw_paw(d, x, y, r, col):
    E(d, x, y + r * 0.35, r * 0.62, r * 0.5, col, 0)
    for i, (dx, dy) in enumerate([(-0.62, -0.25), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.25)]):
        E(d, x + dx * r, y + dy * r, r * 0.22, r * 0.27, col, 0)


def promo_card_scene(hero=None):
    """returns a scene function (t, lt) for the 2.6 s store end card. hero(d, lt) draws the episode's animal."""
    def scene(t, lt):
        img = Image.new("RGBA", (SW, SH), STORE["cream"] + (255,))
        d = ImageDraw.Draw(img)
        for i in range(9):   # drifting paw prints in the background
            px = 90 + (i * 137) % 900; py = 260 + (i * 211) % 1150 - 20 * lt
            draw_paw(d, px, py, 26, (250, 224, 196))
        sunburst(d, 470, 760, lt, (255, 236, 214), n=14, speed=0.25)
        if hero:
            hero(d, lt)
        craft.camera(540, 960, 1.0 + 0.03 * lt)
        def hudf(im, lt=lt):
            sc = pop(prog(lt, 0.15, 0.4))
            name = "HappyTails Emporium"
            size = 84
            # Dec 19 2026: centred right of the mascot's corner (x 60-230, y 1200-1400) and still left of x=850
            while text_w(name, size) > 560: size -= 2
            sticker(im, 555, 1130, name, size, STORE["orange"], fg=C["white"], scale=sc, rot=-2)
            url = "happytailsemporium.store"
            us = 60
            while text_w(url, us) > 560: us -= 2
            sticker(im, 555, 1300, url, us, C["white"], fg=STORE["ink"], scale=pop(prog(lt, 0.5, 0.4)), rot=1)
            dd = ImageDraw.Draw(im)
            if lt > 0.9:
                dd2 = dd
                draw_paw_1x(dd2, 790, 1010, 30 * pop(prog(lt, 0.9, 0.35)), STORE["green"])
        craft.hud(hudf)
        return img
    return scene


def draw_paw_1x(d, x, y, r, col):
    if r < 1: return
    d.ellipse([x - r * 0.62, y + r * 0.35 - r * 0.5, x + r * 0.62, y + r * 0.35 + r * 0.5], fill=col)
    for dx, dy in [(-0.62, -0.25), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.25)]:
        d.ellipse([x + dx * r - r * 0.22, y + dy * r - r * 0.27, x + dx * r + r * 0.22, y + dy * r + r * 0.27], fill=col)
