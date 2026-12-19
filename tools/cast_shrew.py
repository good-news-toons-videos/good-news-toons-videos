"""Cast for ep032 (new Colorado shrew, Dec 2026): the shrew, a nickel, the San Juan Mountains set, the skull, a micro-CT
scanner, a live trap and a Colorado map. Reference notes: refs/episodes/ep032.md (long pointed snout, tiny eye, small
rounded ear mostly hidden in fur, short legs, long thin tail, brown back / paler belly; the new species is smaller than a
common shrew and weighs less than a nickel)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

SHREW = dict(back=(122, 92, 72), back_d=(96, 70, 54), belly=(214, 196, 176), nose=(240, 150, 150), foot=(236, 170, 160),
             ear=(176, 130, 110))
NICKEL = (206, 210, 216)
NICKEL_D = (168, 172, 182)


def draw_shrew(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, open_=1.0, expr="happy", sniff=0.0, look=(0.6, 0.0),
               squash=0.0, rear=0.0):
    """side-view shrew. (x, y) = ground point under the hind feet... body centre is ~0.5*s*100 above it.
    walk 0..1 scurry amount, sniff 0..1 snout twitch, rear 0..1 sits up on the hind legs (nose up).
    Returns the snout tip (design coords)."""
    f = facing; k = 100 * s
    sy, sx = 1 - squash, 1 + squash * 0.5
    ang = -0.55 * rear                       # body tilt (nose up when rearing), pivot at the hind feet
    hx0, hy0 = x - f * 0.55 * k, y
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py):                           # px forward, py up, in body units; rotated about the hind feet
        ux, uy = (px + 0.55) * sx, py * sy
        rx, ry = ux * ca + uy * sa, -ux * sa + uy * ca
        return (hx0 + f * rx * k, hy0 - ry * k)
    bounce = 0.04 * abs(math.sin(phase)) * walk + 0.012 * math.sin(phase * 0.9) * (1 - walk)   # scurry hop / breathing
    # tail: long and thin, about as long as the body
    tw = 0.06 * math.sin(phase * 0.7)
    tail = [P(-0.82 - 0.95 * i / 8, 0.36 + bounce + (0.07 + tw) * math.sin(i / 8 * math.pi) - 0.04 * i / 8) for i in range(9)]
    thick(d, tail, SHREW["back_d"], 0.075 * k, 4 * s)
    # far feet
    for lx, ph in [(-0.5, math.pi), (0.42, 0.0)]:
        sw = math.sin(phase + ph) * 0.14 * walk
        E(d, *P(lx + sw, 0.06 + max(0, math.sin(phase + ph)) * 0.07 * walk), 0.13 * k, 0.07 * k, tint(SHREW["foot"], 0.85), 4 * s)
    # body
    bc = P(0.0, 0.45 + bounce)
    pts = [P(0.0 + 0.82 * math.cos(2 * math.pi * i / 40), 0.45 + bounce + 0.42 * math.sin(2 * math.pi * i / 40)) for i in range(40)]
    poly(d, pts, SHREW["back"], 6 * s)
    bel = [P(0.05 + 0.6 * math.cos(math.pi * i / 20), 0.22 + bounce + 0.13 * -math.sin(math.pi * i / 20)) for i in range(21)]
    bel += [P(0.05 + 0.6 * math.cos(math.pi * i / 20), 0.22 + bounce + 0.06 * math.sin(math.pi * i / 20)) for i in range(20, -1, -1)]
    d.polygon([(S(px), S(py)) for px, py in bel], fill=SHREW["belly"])
    # hind haunch
    E(d, *P(-0.42, 0.33 + bounce), 0.26 * k, 0.22 * k, SHREW["back_d"], 0)
    # head: small rounded ear first, then the head, then the long pointed snout
    hc = P(0.78, 0.55 + bounce)
    ec = P(0.66, 0.84 + bounce)
    E(d, ec[0], ec[1], 0.1 * k, 0.085 * k, SHREW["ear"], 4 * s)
    E(d, hc[0], hc[1], 0.34 * k, 0.31 * k, SHREW["back"], 6 * s)
    tw2 = 0.06 * math.sin(phase * 3.0 + 1) * sniff
    tip = P(1.42 + tw2, 0.5 + bounce + 0.03 * math.sin(phase * 5) * sniff)
    up, dn = P(0.95, 0.72 + bounce), P(0.95, 0.38 + bounce)
    poly(d, [up, (tip[0], tip[1] - 0.05 * k), (tip[0], tip[1] + 0.05 * k), dn], SHREW["back"], 6 * s)
    E(d, hc[0] + f * 0.12 * k, hc[1] + 0.02 * k, 0.24 * k, 0.2 * k, SHREW["back"], 0)   # hide the seam
    E(d, tip[0], tip[1], 0.08 * k, 0.07 * k, SHREW["nose"], 4 * s)
    for wv in (-1, 0, 1):   # whiskers
        LN(d, [(tip[0] - f * 0.14 * k, tip[1] + 0.02 * k), (tip[0] + f * 0.14 * k, tip[1] - 0.1 * k * wv - 0.03 * k)], INK, 2.5 * s)
    eye = P(0.86, 0.64 + bounce)
    draw_eyes(d, eye[0], eye[1], 0.075 * k, open_, look=(f * abs(look[0]), look[1]), gap=0.001, expr=expr)
    if expr in ("happy", "joy"):
        m = P(1.05, 0.44 + bounce)
        d.arc([S(m[0] - 0.08 * k), S(m[1] - 0.06 * k), S(m[0] + 0.08 * k), S(m[1] + 0.06 * k)], 20, 160, fill=INK, width=max(2, int(S(3 * s))))
    elif expr == "wow":
        m = P(1.06, 0.42 + bounce)
        E(d, m[0], m[1], 0.045 * k, 0.055 * k, INK, 0)
    # near feet + little front paws
    for lx, ph in [(-0.42, 0.0), (0.5, math.pi)]:
        sw = math.sin(phase + ph) * 0.14 * walk
        fp = P(lx + sw, 0.05 + max(0, math.sin(phase + ph)) * 0.07 * walk)
        if rear > 0.5 and lx > 0:
            fp = P(0.62, 0.3)
        E(d, fp[0], fp[1], 0.13 * k, 0.07 * k, SHREW["foot"], 4 * s)
    return tip


def draw_nickel(d, cx, cy, r, edge=0.0, label="5¢"):
    """a US-nickel-sized coin (plain, no portrait/design). edge 0..1 tips it toward an edge-on view."""
    ry = r * (1 - 0.75 * edge)
    E(d, cx + 8, cy + 12, r, ry, INK, 0)
    if edge > 0.05:
        d.rectangle([S(cx - r), S(cy), S(cx + r), S(cy + 14 * edge)], fill=NICKEL_D)
        E(d, cx, cy + 14 * edge, r, ry, NICKEL_D, 6)
    E(d, cx, cy, r, ry, NICKEL, 6)
    E(d, cx, cy, r * 0.82, ry * 0.82, tint(NICKEL, 1.04), 3)
    if edge < 0.5:
        text_center(d, cx, cy, label, r * 0.62, fill=(120, 124, 136))


_BG = {}


def mountains_bg(kind="day"):
    """San Juan Mountains: jagged peaks with snow, dark conifer slopes, an alpine meadow floor."""
    if kind in _BG:
        return _BG[kind]
    top, bot = ((128, 196, 246), (220, 240, 255)) if kind == "day" else ((250, 170, 140), (255, 226, 196))
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    peaks = [(-60, 980), (110, 620), (240, 760), (380, 520), (520, 700), (660, 560), (820, 740), (960, 600), (1140, 860)]
    far = [(x, y) for x, y in peaks] + [(1140, 1100), (-60, 1100)]
    poly(d, far, (150, 150, 186), 0)
    for (x0, y0), (x1, y1) in zip(peaks, peaks[1:]):   # snow caps on the higher peaks
        if y1 < 640:
            poly(d, [(x1, y1), (x1 - 55, y1 + 90), (x1 - 15, y1 + 70), (x1 + 10, y1 + 100), (x1 + 50, y1 + 80)], (250, 252, 255), 0)
    mid = [(-60, 980), (200, 860), (420, 930), (640, 840), (900, 920), (1140, 860), (1140, 1200), (-60, 1200)]
    poly(d, mid, (88, 120, 110), 0)
    for i in range(34):   # conifers on the mid slope
        x = -40 + i * 34 + 14 * rnd(5, i); base = 1000 + 70 * rnd(6, i)
        h = 90 + 60 * rnd(7, i)
        poly(d, [(x, base - h), (x - h * 0.28, base), (x + h * 0.28, base)], (52, 92, 78) if i % 2 else (60, 104, 86), 0)
    d.rectangle([0, S(1150), SW, SH], fill=(132, 178, 96))
    wavy_band(d, 1150, 14, 300, 0.6, (132, 178, 96))
    for i in range(46):
        x = rnd(11, i) * 1080; y = 1180 + rnd(12, i) ** 1.2 * 740
        col = [(255, 236, 120), (250, 250, 255), (200, 150, 230)][i % 3]
        if i % 2:
            E(d, x, y, 7, 7, col, 0)
        else:
            for k_ in range(3):
                LN(d, [(x + k_ * 8 - 8, y), (x + k_ * 10 - 12, y - 18 - 6 * k_)], (104, 150, 76), 5)
    _BG[kind] = img
    return img


def draw_rock(d, x, y, w, h, col=(150, 140, 136)):
    poly(d, [(x - w / 2, y), (x - w * 0.42, y - h * 0.7), (x - w * 0.1, y - h), (x + w * 0.3, y - h * 0.85), (x + w / 2, y)], col, 6)
    LN(d, [(x - w * 0.1, y - h * 0.8), (x + w * 0.1, y - h * 0.45)], tint(col, 0.8), 4)


def draw_moss_log(d, x, y, w, s=1.0):
    d.rounded_rectangle([S(x - w / 2), S(y - 70 * s), S(x + w / 2), S(y)], radius=S(35 * s), fill=(140, 100, 70), outline=INK, width=int(S(6)))
    E(d, x + w / 2 - 10, y - 35 * s, 30 * s, 35 * s, (200, 160, 110), 6)
    for i in range(5):
        E(d, x - w / 2 + 40 + i * (w - 80) / 4, y - 70 * s, 34 * s, 16 * s, (110, 170, 80), 0)


def draw_skull(d, cx, cy, s=1.0, glow=0.0, ang=0.0):
    """tiny shrew skull (side view): long pointed snout, rounded braincase, a row of small teeth tipped reddish."""
    k = 100 * s
    ca, sa = math.cos(ang), math.sin(ang)
    def P(px, py): return (cx + (px * ca - py * sa) * k, cy + (px * sa + py * ca) * k)
    bone = (246, 238, 220)
    outline = [P(-0.9, -0.05), P(-0.8, -0.38), P(-0.45, -0.5), P(-0.05, -0.4), P(0.45, -0.2), P(1.05, -0.06), P(1.1, 0.05),
               P(0.7, 0.12), P(0.2, 0.18), P(-0.4, 0.2), P(-0.85, 0.12)]
    poly(d, outline, bone, 6)
    E(d, *P(-0.42, -0.12), 0.16 * k, 0.12 * k, (210, 196, 176), 4)   # eye socket
    for i in range(7):   # teeth, red-tipped like a shrew's
        tx, ty = P(0.95 - i * 0.16, 0.08 + 0.02 * i)
        poly(d, [(tx - 0.05 * k, ty), (tx + 0.05 * k, ty), (tx, ty + (0.16 if i == 0 else 0.1) * k)], (250, 244, 230), 3)
        E(d, tx, ty + (0.12 if i == 0 else 0.07) * k, 0.025 * k, 0.025 * k, (196, 96, 70), 0)


def draw_ct(d, cx, cy, s=1.0, t=0.0, scan=0.0):
    """benchtop micro-CT scanner: a ring with a glowing scan line and a little sample stage."""
    k = 100 * s
    d.rounded_rectangle([S(cx - 2.6 * k), S(cy + 1.5 * k), S(cx + 2.6 * k), S(cy + 2.2 * k)], radius=S(20), fill=(206, 214, 228), outline=INK, width=int(S(7)))
    E(d, cx, cy, 1.9 * k, 1.9 * k, (230, 236, 246), 8)
    E(d, cx, cy, 1.25 * k, 1.25 * k, (40, 52, 80), 7)
    for i in range(8):
        a = t * 1.2 + i * math.pi / 4
        E(d, cx + math.cos(a) * 1.58 * k, cy + math.sin(a) * 1.58 * k, 0.1 * k, 0.1 * k, (120, 220, 255), 3)
    if scan > 0:
        yy = cy - 1.0 * k + 2.0 * k * scan
        LN(d, [(cx - 1.1 * k, yy), (cx + 1.1 * k, yy)], (120, 230, 255), 7)


def draw_trap(d, x, y, s=1.0, open_=1.0):
    """small aluminium live-trap box (side view) with its door."""
    k = 100 * s
    d.rounded_rectangle([S(x - 0.9 * k), S(y - 0.6 * k), S(x + 0.9 * k), S(y)], radius=S(10), fill=(206, 210, 220), outline=INK, width=int(S(6)))
    LN(d, [(x - 0.9 * k, y - 0.3 * k), (x + 0.9 * k, y - 0.3 * k)], (170, 176, 190), 4)
    a = -1.2 * (1 - open_)
    hx, hy = x + 0.9 * k, y - 0.6 * k
    thick(d, [(hx, hy), (hx + math.sin(-a) * 0.6 * k * 0 + 0.6 * k * math.cos(1.57 + a) * -1, hy + 0.6 * k * math.sin(1.57 + a))], (186, 192, 206), 0.06 * k, 4)


CO = [(0, 0), (1, 0), (1, 0.74), (0, 0.74)]   # Colorado is (almost) a rectangle


def draw_colorado(d, cx, cy, w, fill=(250, 214, 150)):
    pts = [(cx - w / 2 + u * w, cy - 0.37 * w + v * w) for u, v in CO]
    d.polygon([(S(x + 10), S(y + 14)) for x, y in pts], fill=INK)
    poly(d, pts, fill, 8)
    # the San Juan Mountains: a few little peaks in the south-west
    for i, (u, v) in enumerate([(0.18, 0.56), (0.26, 0.6), (0.22, 0.5)]):
        px, py = cx - w / 2 + u * w, cy - 0.37 * w + v * w
        poly(d, [(px - 26, py + 20), (px, py - 22), (px + 26, py + 20)], (150, 150, 186), 4)
    return (cx - w / 2 + 0.22 * w, cy - 0.37 * w + 0.6 * w)


def draw_drawer(d, cx, cy, w=700, h=300, open_=1.0, tag="2012"):
    """museum specimen drawer with a cotton tray and a tiny label."""
    d.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], radius=S(16), fill=(196, 150, 104), outline=INK, width=int(S(7)))
    d.rounded_rectangle([S(cx - w / 2 + 30), S(cy - h / 2 + 30), S(cx + w / 2 - 30), S(cy + h / 2 - 30)], radius=S(10), fill=(250, 246, 236), outline=INK, width=int(S(4)))
    d.rounded_rectangle([S(cx + w / 2 - 210), S(cy + h / 2 - 90), S(cx + w / 2 - 50), S(cy + h / 2 - 40)], radius=S(6), fill=(255, 250, 220), outline=INK, width=int(S(3)))
    text_center(d, cx + w / 2 - 130, cy + h / 2 - 65, tag, 30)
