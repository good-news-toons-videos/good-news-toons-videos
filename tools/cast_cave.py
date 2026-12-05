"""Cave / Ice Age cast for Good News Toons (ep023): flat-cartoon look of toon.py + toon2.py.
Cave interior set with lamp pools, ivory figurines, archaeologist with headlamp, sieve, ruler, thumb, balance,
tape measure, ptarmigan, mammoth silhouette, campfire + carver, podium + rosette + trophy, museum wall.
All functions take design coords (1080x1920) and draw on the 2x canvas; pure functions of their inputs."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK, draw_tree
import craft
from craft import rnd, tint, glow, draw_eyes

IVORY = (244, 232, 204)
IVORY_D = (214, 196, 160)
ROCK = (128, 96, 78)
ROCK_D = (98, 72, 60)
ROCK_L = (164, 126, 98)
SOIL = (120, 88, 64)
SKIN = (240, 190, 150)

_bg_cache = {}


def make_cave_bg(seed=1, warm=1.0):
    """cave interior: warm dark rock walls, a floor band, stalactites. Cached RGBA 2x canvas (copy before drawing)."""
    key = ("cave", seed, warm)
    if key not in _bg_cache:
        img = vgrad(SW, SH, (70, 50, 46), (112, 82, 64)).convert("RGBA")
        d = ImageDraw.Draw(img)
        r = lambda i: rnd(seed, i)
        for i in range(16):  # big rock bulges on the walls
            x = r(i) * 1080; y = 200 + r(i + 40) * 1000
            E(d, x, y, 120 + 120 * r(i + 80), 90 + 90 * r(i + 90), tint(ROCK, 0.75 + 0.3 * r(i + 7)), 0)
        for i in range(9):   # stalactites from the ceiling
            x = 40 + i * 125 + 40 * r(i + 200); L = 90 + 160 * r(i + 210)
            poly(d, [(x - 34, 120), (x + 34, 120), (x + 4, 120 + L)], tint(ROCK, 0.9), 5)
        d.rectangle([0, 0, SW, S(130)], fill=tint(ROCK_D, 0.8))
        wavy_band(d, 130, 18, 220, 0.3, tint(ROCK_D, 0.8))
        d.rectangle([0, S(1280), SW, SH], fill=SOIL)       # floor
        wavy_band(d, 1280, 12, 260, 0.7, SOIL)
        for i in range(36):  # pebbles
            E(d, r(i + 300) * 1080, 1300 + r(i + 340) * 560, 10 + 14 * r(i + 380), 6 + 6 * r(i + 390), tint(SOIL, 1.2), 3)
        _bg_cache[key] = img
    return _bg_cache[key].copy()


def lamp_pool(img, x, y, r=320, a=120):
    """warm pool of lamp light on the rock (practical light source -> soft glow)."""
    glow(img, x, y, r, col=(255, 214, 150), a=a)


def draw_lantern(d, x, y, s=1.0, t=0.0):
    k = s
    LN(d, [(x, y - 70 * k), (x, y - 40 * k)], INK, 6 * k)
    d.rounded_rectangle([S(x - 30 * k), S(y - 44 * k), S(x + 30 * k), S(y + 36 * k)], radius=S(10 * k), fill=(255, 226, 140), outline=INK, width=int(S(6 * k)))
    fl = 0.85 + 0.15 * math.sin(t * 11) * math.sin(t * 7.3)
    E(d, x, y, 12 * k * fl, 20 * k * fl, (255, 160, 60), 0)
    d.rectangle([S(x - 36 * k), S(y + 30 * k), S(x + 36 * k), S(y + 44 * k)], fill=INK)


def draw_figurine(d, x, y, s=1.0, kind="rest", rot=0.0, glint=0.0, col=IVORY, line=IVORY_D):
    """a cream mammoth-ivory bird carving with incised lines. kind 'rest' (plump, settled) or 'wings' (wings spread).
    (x, y) = centre of the body, s = size factor (1.0 ~ 160 px long)."""
    k = 80 * s
    c, sn = math.cos(rot), math.sin(rot)
    def P(px, py): return (x + (px * c - py * sn) * k, y + (px * sn + py * c) * k)
    if kind == "rest":
        body = [P(-1.0, 0.25), P(-0.85, -0.25), P(-0.3, -0.55), P(0.35, -0.62), P(0.7, -0.85), P(1.05, -0.7),
                P(1.1, -0.4), P(0.95, -0.15), P(0.85, 0.25), P(0.3, 0.45), P(-0.5, 0.45)]
        poly(d, body, col, 5 * s)
        for i in range(4):  # incised feather lines
            a = P(-0.6 + i * 0.25, -0.2); b = P(-0.3 + i * 0.25, 0.25)
            LN(d, [a, b], line, 4 * s)
        LN(d, [P(-0.9, 0.0), P(-0.4, -0.1)], line, 4 * s)
        E(d, *P(0.82, -0.58), 4.5 * s, 4.5 * s, INK, 0)
        poly(d, [P(1.08, -0.6), P(1.28, -0.5), P(1.06, -0.43)], line, 3 * s)
    else:
        poly(d, [P(-0.2, -0.1), P(-1.3, -0.95), P(-1.05, -0.3), P(-0.6, 0.05)], col, 5 * s)   # back wing
        poly(d, [P(-0.9, 0.2), P(-0.35, -0.2), P(0.45, -0.25), P(0.8, -0.45), P(1.05, -0.35), P(0.85, 0.0),
                 P(0.4, 0.3), P(-0.4, 0.35)], col, 5 * s)
        poly(d, [P(0.1, -0.15), P(-0.5, -1.15), P(-0.1, -1.0), P(0.45, -0.3)], col, 5 * s)    # front wing up
        for i in range(3):
            LN(d, [P(-0.32 + i * 0.16, -0.95 + i * 0.04), P(0.05 + i * 0.13, -0.35)], line, 4 * s)
        E(d, *P(0.83, -0.3), 4.5 * s, 4.5 * s, INK, 0)
        poly(d, [P(1.03, -0.36), P(1.22, -0.27), P(1.0, -0.2)], line, 3 * s)
    if glint > 0.02:   # little four-point sparkle on the ivory
        gx, gy = P(0.3, -0.5); r = 22 * s * glint
        poly(d, [(gx, gy - r), (gx + r * 0.22, gy - r * 0.22), (gx + r, gy), (gx + r * 0.22, gy + r * 0.22),
                 (gx, gy + r), (gx - r * 0.22, gy + r * 0.22), (gx - r, gy), (gx - r * 0.22, gy - r * 0.22)], (255, 255, 240), 0)


def draw_ptarmigan(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, flap=0.0, puff=0.0, expr="happy", fly=False, legs=True):
    """plump cartoon ptarmigan (a grouse): mottled brown back, white belly and wings. (x, y) = feet on ground.
    flap -1..1 wing angle, puff 0..1 chest/tail display."""
    f = facing; k = 100 * s
    def P(px, py): return (x + f * px * k, y - py * k)
    brown = (150, 112, 76); white = (250, 248, 240)
    if legs and not fly:
        for lx in (-0.12, 0.12):
            LN(d, [P(lx, 0.32), P(lx, 0.02)], (240, 200, 170), 7 * s)
            E(d, *P(lx + 0.05, 0.02), 0.1 * k, 0.04 * k, white, 3 * s)
    if puff > 0:   # fanned tail in display
        for i in range(5):
            a = math.radians(110 + i * 18)
            tip = P(-0.55 + math.cos(a) * 0.55 * puff, 0.6 + math.sin(a) * 0.55 * puff)
            poly(d, [P(-0.5, 0.55), tip, P(-0.5 + math.cos(a + 0.2) * 0.5 * puff, 0.6 + math.sin(a + 0.2) * 0.5 * puff)], (70, 52, 40), 3 * s)
    # back wing
    wa = flap * 1.0
    poly(d, [P(-0.1, 0.65), P(-0.75, 0.65 + 0.75 * wa + 0.1), P(-0.55, 0.5)], tint(white, 0.9), 4 * s)
    E(d, *P(0, 0.58), 0.6 * k * (1 + 0.08 * puff), 0.36 * k * (1 + 0.15 * puff), white, 6 * s)        # body
    d.chord([S(P(0, 0.58)[0] - 0.6 * k), S(P(0, 0.58)[1] - 0.36 * k), S(P(0, 0.58)[0] + 0.6 * k), S(P(0, 0.58)[1] + 0.2 * k)],
            180, 360, fill=brown, outline=INK, width=int(S(6 * s)))
    for i in range(5):  # mottling
        E(d, *P(-0.35 + i * 0.17, 0.78 + 0.05 * (i % 2)), 0.05 * k, 0.03 * k, (110, 80, 56), 0)
    poly(d, [P(-0.5, 0.62), P(-0.85, 0.75), P(-0.55, 0.48)], (70, 52, 40), 4 * s)             # tail
    E(d, *P(0.5, 0.95), 0.24 * k, 0.22 * k, brown, 5 * s)                                        # head
    E(d, *P(0.57, 1.09), 0.08 * k, 0.03 * k, (230, 70, 60), 0)                                  # red comb
    poly(d, [P(0.7, 0.96), P(0.86, 0.92), P(0.7, 0.88)], (60, 50, 40), 3 * s)                   # beak
    draw_eyes(d, P(0.56, 0.98)[0], P(0.56, 0.98)[1], 0.055 * k, open_=open_, expr=expr, gap=0.0001)
    poly(d, [P(0.1, 0.62), P(-0.45, 0.62 + 0.7 * wa), P(-0.4, 0.45)], white, 5 * s)            # front wing


def draw_hand_thumb(d, x, y, s=1.0, ang=0.0):
    """a big cartoon thumb pointing up (for scale). (x, y) = base of the thumb."""
    k = 100 * s
    c, sn = math.cos(ang), math.sin(ang)
    def P(px, py): return (x + (px * c - py * sn) * k, y + (px * sn + py * c) * k)
    poly(d, [P(-0.6, 0.6), P(-0.55, -0.6), P(-0.45, -1.3), P(0.0, -1.55), P(0.45, -1.3), P(0.5, -0.6), P(0.7, 0.6)], SKIN, 6 * s)
    d.rounded_rectangle([S(P(-0.3, -1.42)[0]), S(P(-0.3, -1.42)[1]), S(P(0.3, -1.05)[0]), S(P(0.3, -1.05)[1])], radius=S(10 * s),
                        fill=(250, 214, 196), outline=INK, width=int(S(4 * s)))   # thumbnail
    LN(d, [P(-0.35, -0.45), P(0.3, -0.45)], tint(SKIN, 0.8), 5 * s)


def draw_ruler(d, x0, y, cm_px, n=10, label_every=1):
    """wooden ruler from x0, cm_px px per centimetre, n centimetres."""
    w = cm_px * n + 40
    d.rounded_rectangle([S(x0 - 20), S(y), S(x0 + w - 20), S(y + 90)], radius=S(10), fill=(250, 214, 120), outline=INK, width=int(S(5)))
    for i in range(n + 1):
        x = x0 + i * cm_px
        LN(d, [(x, y), (x, y + 40)], INK, 4)
        if i % label_every == 0:
            text_center(d, x, y + 64, str(i), 26)
        if i < n:
            LN(d, [(x + cm_px / 2, y), (x + cm_px / 2, y + 22)], INK, 3)


def draw_balance(d, x, y, s=1.0, tilt=0.0):
    """balance scale; returns the two pan centres (left, right) so things can sit on them. tilt>0 = left pan lower."""
    k = 100 * s
    poly(d, [(x - 0.6 * k, y), (x + 0.6 * k, y), (x + 0.2 * k, y - 0.25 * k), (x - 0.2 * k, y - 0.25 * k)], (190, 150, 90), 5)
    LN(d, [(x, y - 0.25 * k), (x, y - 2.0 * k)], INK, 14 * s); LN(d, [(x, y - 0.25 * k), (x, y - 2.0 * k)], (200, 160, 100), 8 * s)
    a = tilt * 0.18
    L = (x - 1.5 * k * math.cos(a), y - 2.0 * k + 1.5 * k * math.sin(a))
    R = (x + 1.5 * k * math.cos(a), y - 2.0 * k - 1.5 * k * math.sin(a))
    thick(d, [L, R], (200, 160, 100), 12 * s, 4)
    E(d, x, y - 2.0 * k, 0.12 * k, 0.12 * k, C["yellow"], 4)
    pans = []
    for p in (L, R):
        LN(d, [p, (p[0] - 0.45 * k, p[1] + 0.9 * k)], INK, 4); LN(d, [p, (p[0] + 0.45 * k, p[1] + 0.9 * k)], INK, 4)
        d.chord([S(p[0] - 0.6 * k), S(p[1] + 0.7 * k), S(p[0] + 0.6 * k), S(p[1] + 1.15 * k)], 0, 180, fill=(220, 190, 120), outline=INK, width=int(S(5)))
        pans.append((p[0], p[1] + 0.9 * k))
    return pans


def draw_tape(d, x0, x1, y, t=0.0):
    """yellow tape measure stretched from x0 to x1 (case at x0)."""
    if x1 > x0 + 4:
        d.rectangle([S(x0), S(y - 14), S(x1), S(y + 14)], fill=(255, 214, 60), outline=INK, width=int(S(4)))
        k = x0 + 30
        while k < x1:
            LN(d, [(k, y - 14), (k, y - 2)], INK, 3); k += 30
    d.rounded_rectangle([S(x0 - 60), S(y - 56), S(x0 + 30), S(y + 40)], radius=S(22), fill=(240, 90, 70), outline=INK, width=int(S(6)))
    E(d, x0 - 15, y - 8, 20, 20, (255, 214, 60), 4)


def draw_flag_pin(d, x, y, col=C["pink"], s=1.0):
    LN(d, [(x, y), (x, y - 110 * s)], INK, 6 * s)
    poly(d, [(x, y - 110 * s), (x + 60 * s, y - 92 * s), (x, y - 74 * s)], col, 4 * s)


def draw_sieve(d, x, y, s=1.0, t=0.0, shake=0.0, top=False):
    """archaeology sieve (wooden frame + mesh). top=True draws it seen from above (round mesh)."""
    k = 100 * s
    x += 14 * shake * math.sin(t * 30)
    if top:
        E(d, x, y, 2.4 * k, 2.4 * k, (176, 124, 74), 8)
        E(d, x, y, 2.1 * k, 2.1 * k, (205, 200, 190), 4)
        for i in range(-10, 11):
            h = math.sqrt(max(0.0, 1 - (i / 10.5) ** 2)) * 2.1 * k
            LN(d, [(x + i * 0.2 * k, y - h), (x + i * 0.2 * k, y + h)], (150, 146, 140), 2)
            LN(d, [(x - h, y + i * 0.2 * k), (x + h, y + i * 0.2 * k)], (150, 146, 140), 2)
    else:
        d.rounded_rectangle([S(x - 1.3 * k), S(y - 0.2 * k), S(x + 1.3 * k), S(y + 0.25 * k)], radius=S(8), fill=(176, 124, 74), outline=INK, width=int(S(5)))
        for i in range(12):
            xx = x - 1.2 * k + i * 0.22 * k
            LN(d, [(xx, y + 0.25 * k), (xx + 0.05 * k, y + 0.32 * k)], (150, 146, 140), 2)
    return x


def falling_dirt(d, x, y, t, w=200, h=320, n=26, seed=5, amt=1.0):
    """specks of sediment falling through the mesh (looping, each speck enters at the mesh and fades out below)."""
    for i in range(int(n * amt)):
        u = (t * (0.9 + 0.5 * rnd(seed, i)) + rnd(seed, i + 30)) % 1.0
        px = x - w / 2 + rnd(seed, i + 60) * w
        py = y + u * h
        r = (3 + 4 * rnd(seed, i + 90)) * (1 - u * 0.6)
        E(d, px, py, r, r, (110, 82, 60), 0)


def draw_archaeologist(d, x, y, s=1.0, t=0.0, facing=1, lamp=True, arms_up=0.0):
    """person in a khaki shirt with a hard hat; a headlamp dot + beam when lamp."""
    draw_person(d, x, y, s, 0.0, facing, body=(206, 170, 110), hat=(240, 200, 70), arms_up=arms_up, pants=(90, 80, 70))
    if lamp:
        k = 100 * s
        hx = x + facing * (0.06 * k + 0.25 * k); hy = y - 2.35 * k
        E(d, hx, hy, 0.09 * k, 0.09 * k, (255, 250, 200), 3)


def draw_mammoth(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, col=(120, 84, 64), sil=False, tusk=IVORY):
    """friendly woolly mammoth, side view; sil=True draws a flat dark silhouette (outline only in same colour)."""
    f = facing; k = 100 * s
    def P(px, py): return (x + f * px * k, y - py * k)
    ow = 0 if sil else 6 * s
    oc = col if sil else INK
    dark = col if sil else tint(col, 0.8)
    for i, (lx, ph) in enumerate([(-0.75, 0.0), (0.55, math.pi), (-0.55, math.pi), (0.75, 0.0)]):
        sw = math.sin(phase + ph) * 0.18 * walk
        c_ = dark if i < 2 else col
        d.rounded_rectangle([S(P(lx + sw, 0.9)[0] - 0.17 * k), S(P(lx, 0.9)[1]), S(P(lx + sw, 0)[0] + 0.17 * k), S(y)],
                            radius=S(0.1 * k), fill=c_, outline=oc, width=int(S(ow)) if ow else 0)
    E(d, *P(0, 1.2), 1.15 * k, 0.75 * k, col, ow, oc)                     # body
    E(d, *P(-0.3, 1.75), 0.55 * k, 0.35 * k, col, 0)                       # back hump
    E(d, *P(1.0, 1.5), 0.55 * k, 0.6 * k, col, ow, oc)                     # head
    trunk = [P(1.35, 1.35), P(1.55, 0.9), P(1.5, 0.4), P(1.62, 0.2)]
    LN(d, trunk, oc, 0.3 * k + (12 * s if not sil else 0)); LN(d, trunk, col, 0.3 * k)
    tk = [P(1.25, 1.15), P(1.6, 0.85), P(1.85, 1.1)]
    LN(d, tk, INK if not sil else tint(tusk, 0.8), 0.13 * k + 8); LN(d, tk, tusk, 0.13 * k)
    if not sil:
        E(d, *P(1.12, 1.68), 0.05 * k, 0.05 * k, INK, 0)
        for i in range(6):
            LN(d, [P(-0.9 + i * 0.3, 1.9), P(-0.95 + i * 0.3, 1.6)], tint(col, 0.75), 5 * s)


def draw_fire(d, x, y, s=1.0, t=0.0):
    k = 100 * s
    for i in range(3):
        LN(d, [(x - 0.7 * k + i * 0.2 * k, y + 0.05 * k), (x + 0.5 * k - i * 0.1 * k, y - 0.1 * k)], (110, 70, 44), 12 * s)
    for j, (col, sc) in enumerate([((255, 120, 50), 1.0), ((255, 200, 70), 0.62), ((255, 246, 190), 0.3)]):
        fl = 1 + 0.12 * math.sin(t * 9 + j) + 0.08 * math.sin(t * 13.7 + 2 * j)
        h = 0.95 * k * sc * fl; w = 0.42 * k * sc
        sway = 0.06 * k * math.sin(t * 5 + j)
        poly(d, [(x - w, y - 0.05 * k), (x - w * 0.6 + sway, y - h * 0.55), (x + sway * 1.5, y - h), (x + w * 0.6 + sway, y - h * 0.5), (x + w, y - 0.05 * k)],
             col, 0 if j else 5 * s)


def draw_carver(d, x, y, s=1.0, t=0.0, col=(60, 40, 36)):
    """seated Ice Age carver silhouette (profile, facing right), hands moving a little at the knee."""
    k = 100 * s
    E(d, x, y - 0.9 * k, 0.45 * k, 0.65 * k, col, 0)                     # torso
    E(d, x + 0.12 * k, y - 1.75 * k, 0.3 * k, 0.32 * k, col, 0)          # head
    E(d, x - 0.05 * k, y - 1.95 * k, 0.32 * k, 0.18 * k, col, 0)         # hair
    d.rounded_rectangle([S(x - 0.2 * k), S(y - 0.5 * k), S(x + 0.95 * k), S(y - 0.15 * k)], radius=S(0.15 * k), fill=col)   # thigh
    d.rounded_rectangle([S(x + 0.7 * k), S(y - 0.5 * k), S(x + 0.95 * k), S(y)], radius=S(0.1 * k), fill=col)               # shin
    hx = x + 0.75 * k + 0.05 * k * math.sin(t * 6); hy = y - 0.75 * k + 0.04 * k * math.sin(t * 6 + 1)
    LN(d, [(x + 0.1 * k, y - 1.2 * k), (hx, hy)], col, 0.2 * k)
    E(d, hx + 0.05 * k, hy - 0.02 * k, 0.07 * k, 0.05 * k, IVORY, 0)     # the tiny carving in hand


def draw_podium(d, x, y, s=1.0):
    """winners' podium: 1st block in the middle (top surface returned)."""
    k = 100 * s
    for dx, h, col, lab in [(-1.6, 1.4, (190, 196, 210), "2"), (1.6, 1.0, (220, 150, 90), "3"), (0, 2.1, (255, 206, 60), "1")]:
        d.rectangle([S(x + dx * k - 0.8 * k), S(y - h * k), S(x + dx * k + 0.8 * k), S(y)], fill=col, outline=INK, width=int(S(6)))
        text_center(d, x + dx * k, y - h * k / 2, lab, int(80 * s))
    return (x, y - 2.1 * k)


def draw_rosette(d, x, y, r, t=0.0, col=(240, 70, 80)):
    for i in range(2):   # ribbons
        sw = 6 * math.sin(t * 3 + i)
        poly(d, [(x - 0.3 * r + i * 0.6 * r - 0.25 * r, y + 0.5 * r), (x - 0.3 * r + i * 0.6 * r + 0.25 * r, y + 0.5 * r),
                 (x - 0.3 * r + i * 0.6 * r + 0.25 * r + sw, y + 1.9 * r), (x - 0.3 * r + i * 0.6 * r + sw, y + 1.7 * r),
                 (x - 0.3 * r + i * 0.6 * r - 0.25 * r + sw, y + 1.9 * r)], col, 5)
    n = 18
    pts = []
    for i in range(n * 2):
        a = i * math.pi / n + t * 0.4
        rr = r if i % 2 == 0 else r * 0.86
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    poly(d, pts, col, 5)
    E(d, x, y, r * 0.62, r * 0.62, C["yellow"], 5)


def draw_museum_wall(d, t=0.0):
    """soft museum gallery: wall, floor, a framed picture and a small plaque."""
    d.rectangle([0, 0, SW, S(1300)], fill=(232, 222, 206))
    d.rectangle([0, S(1300), SW, SH], fill=(176, 136, 100))
    for i in range(8):
        LN(d, [(i * 160 - 40, 1300), (i * 160 - 200, 1920)], (160, 122, 90), 6)
    d.rectangle([0, S(1270), SW, S(1300)], fill=(196, 180, 160))
    d.rectangle([S(80), S(380), S(300), S(620)], fill=(250, 244, 230), outline=INK, width=int(S(8)))
    poly(d, [(110, 590), (180, 470), (240, 560), (270, 520), (280, 590)], (170, 150, 120), 0)
