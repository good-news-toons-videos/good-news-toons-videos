"""Reef manta rays + lagoon set pieces for Good News Toons (ep018 Maldives manta nursery).

Flat-cartoon look (toon.py / toon2.py): bold ink outlines, flat fills, round friendly shapes, blinking eyes.
All functions take design coords (1080x1920 space) and draw on the 2x canvas; every one is a pure
function of its arguments (seeded randomness only), so stills and re-renders match.

    draw_manta(d, x, y, s, ang, flap, open_, baby, tilt, belly, spot_seed)  top / 3-4 / belly view
    make_lagoon_bg(seed)            cached shallow turquoise lagoon with sand + coral heads
    draw_caustics(d, t)             wavy sunlight lines on the sand (animated)
    draw_coral(d, x, base, s, kind, col)
    draw_cam_rig(d, x, base, s, t)  underwater video-survey camera on a tripod, blinking REC light
    draw_speedboat(d, x, y, s, t)   seen from underwater at the surface, with a little wake
    draw_buoy(d, x, y, s, t, text)  floating marker buoy with a sign ("SLOW")
    draw_snorkeler(d, x, y, s, t, facing)
    draw_atoll(d, cx, cy, r, t, seed)  stylized ring atoll (islands + reef ring + calm lagoon)
"""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
import craft
from craft import draw_eyes, tint, rnd

MANTA = dict(top=(52, 70, 112), patch=(214, 226, 240), belly=(246, 248, 252), edge=(40, 52, 86),
             baby_top=(78, 108, 164), baby_patch=(226, 236, 248), mouth=(70, 60, 80), cheek=(255, 160, 170))
SAND = (240, 222, 170)
WATER_TOP, WATER_BOT = (120, 222, 228), (60, 178, 206)


def _xf(x, y, s, ang, tilt):
    ca, sa = math.cos(ang), math.sin(ang)
    def f(u, v):
        px, py = u * ca - v * sa, u * sa + v * ca
        return (x + px * s, y + py * s * tilt)
    return f


def _outline(flap):
    """half outline (v >= 0) of the manta in local units: nose at +u, tail toward -u, wing tip at v≈1.
    Convex leading edge, gently concave trailing edge; flap (-1..1) pulls the tips back and in."""
    tipu = -0.10 - 0.10 * flap
    tipv = 1.0 - 0.14 * abs(flap)
    return [(0.44, 0.0), (0.47, 0.14), (0.42, 0.30), (0.33, 0.50), (0.19, 0.72), (0.03, 0.90 - 0.04 * abs(flap)),
            (tipu, tipv), (tipu - 0.07, tipv - 0.08), (-0.15, 0.70), (-0.22, 0.48), (-0.32, 0.28), (-0.40, 0.12), (-0.42, 0.0)]


def draw_manta(d, x, y, s=1.0, ang=0.0, flap=0.0, open_=1.0, baby=False, tilt=1.0, belly=False,
               spot_seed=0, expr="happy", mouth=0.0, ow=6):
    """cute flat reef manta. (x, y) body centre, s = half wingspan in px (design units), ang = heading
    (0 = swimming right, radians, screen y down), flap -1..1 wing beat, tilt 1 = seen from above,
    ~0.5 = three-quarter view from a low angle. belly=True shows the white underside with an ID spot pattern."""
    P = _xf(x, y, s, ang, tilt)
    half = _outline(flap)
    pts = [P(u, v) for u, v in half] + [P(u, -v) for u, v in reversed(half[1:-1])]
    top = MANTA["baby_top"] if baby else MANTA["top"]
    col = MANTA["belly"] if belly else top
    # tail
    tw = 5.5 * s / 100 + 1
    LN(d, [P(-0.40, 0), P(-0.8, 0.04 * flap), P(-1.1, 0.1 * flap)], INK, tw + 5)
    LN(d, [P(-0.40, 0), P(-0.8, 0.04 * flap), P(-1.1, 0.1 * flap)], tint(top, 0.8), tw)
    d.polygon([(S(a), S(b)) for a, b in pts], fill=col, outline=INK, width=int(S(ow)))
    if belly:
        # dark wing margins + the unique belly-spot pattern used for photo ID
        for sg in (1, -1):
            edge = [P(half[i][0], half[i][1] * sg) for i in (4, 5, 6, 7, 8)] + [P(0.0, 0.62 * sg)]
            d.polygon([(S(a), S(b)) for a, b in edge], fill=tint(top, 1.0))
        r = random.Random(spot_seed)
        for i in range(7):
            u, v = r.uniform(-0.28, 0.18), r.uniform(-0.32, 0.32)
            rr = r.uniform(0.035, 0.07) * s
            cx, cy = P(u, v)
            d.ellipse([S(cx - rr), S(cy - rr * tilt), S(cx + rr), S(cy + rr * tilt)], fill=(40, 44, 60))
        d.polygon([(S(a), S(b)) for a, b in pts], outline=INK, width=int(S(ow)))
    else:
        # pale shoulder patches (reef-manta marking, simplified)
        for sg in (1, -1):
            patch = [P(0.16, 0.20 * sg), P(0.12, 0.50 * sg), P(-0.08, 0.42 * sg), P(-0.02, 0.18 * sg)]
            d.polygon([(S(a), S(b)) for a, b in patch], fill=MANTA["baby_patch"] if baby else MANTA["patch"])
    # cephalic fins (the two little "horns" by the mouth)
    for sg in (1, -1):
        fx, fy = P(0.42, 0.16 * sg)
        tx, ty = P(0.60, 0.15 * sg - 0.03 * sg * math.sin(flap * 2))
        LN(d, [(fx, fy), (tx, ty)], INK, 0.11 * s + 4)
        LN(d, [(fx, fy), (tx, ty)], col if not belly else tint(top, 1.0), 0.11 * s)
    # face
    ex, ey = P(0.26, 0.0)
    r = (0.085 if baby else 0.07) * s
    gap = 0.30 * s
    if not belly:
        draw_eyes(d, ex, ey, r, open_=open_, gap=gap, expr=expr, look=(math.cos(ang) * 0.6, math.sin(ang) * 0.6))
        mx, my = P(0.40, 0.0)
        mw = 0.10 * s
        if mouth > 0.05:
            E(d, mx, my, mw * 0.8, mw * 0.55 * mouth * tilt + 2, MANTA["mouth"], 4)
        else:
            d.arc([S(mx - mw), S(my - mw * 0.6), S(mx + mw), S(my + mw * 0.6)], 20, 160, fill=INK, width=int(S(4)))
        for sg in (1, -1):
            cx, cy = P(0.27, 0.27 * sg)
            E(d, cx, cy, 0.05 * s, 0.035 * s * tilt + 1, MANTA["cheek"], 0)


# ------------------------------------------------------------------ lagoon set
_bg_cache = {}


def draw_coral(d, x, base, s=1.0, kind=0, col=(255, 140, 150)):
    k = 60 * s
    if kind == 0:     # brain/boulder coral
        E(d, x, base - 0.5 * k, 1.1 * k, 0.6 * k, col, 6)
        for i in range(3):
            d.arc([S(x - 0.8 * k + i * 0.3 * k), S(base - 0.9 * k), S(x - 0.2 * k + i * 0.3 * k), S(base - 0.3 * k)], 200, 340, fill=tint(col, 0.75), width=int(S(5)))
    elif kind == 1:   # branching coral
        for i, a in enumerate((-0.6, -0.2, 0.25, 0.65)):
            tx, ty = x + math.sin(a) * 1.1 * k, base - (1.1 + 0.25 * (i % 2)) * k
            LN(d, [(x, base), (tx, ty)], INK, 0.32 * k + 10)
            LN(d, [(x, base), (tx, ty)], col, 0.32 * k)
            E(d, tx, ty, 0.2 * k, 0.2 * k, tint(col, 1.15), 5)
    else:             # fan coral
        pts = [(x - 0.9 * k, base - 0.8 * k), (x, base - 1.5 * k), (x + 0.9 * k, base - 0.8 * k), (x + 0.15 * k, base), (x - 0.15 * k, base)]
        poly(d, pts, col, 6)
        for i in range(4):
            LN(d, [(x, base), (x - 0.7 * k + i * 0.47 * k, base - 1.1 * k)], tint(col, 0.75), 4)


def make_lagoon_bg(seed=1, floor=1380):
    """cached RGBA canvas: shallow sheltered lagoon from the side, sand floor at `floor`, coral heads."""
    key = (seed, floor)
    if key in _bg_cache:
        return _bg_cache[key].copy()
    img = vgrad(SW, SH, WATER_TOP, WATER_BOT).convert("RGBA")
    d = ImageDraw.Draw(img)
    for i in range(5):   # soft light shafts
        x = 60 + i * 230
        d.polygon([(S(x), 0), (S(x + 90), 0), (S(x + 230), S(floor)), (S(x + 140), S(floor))], fill=(150, 232, 236))
    img = Image.blend(vgrad(SW, SH, WATER_TOP, WATER_BOT).convert("RGBA"), img, 0.35)
    d = ImageDraw.Draw(img)
    d.rectangle([0, S(floor), SW, SH], fill=SAND)
    wavy_band(d, floor, 16, 340, 0.4, SAND)
    r = random.Random(seed)
    for i in range(40):
        x, y, rr = r.uniform(0, W), r.uniform(floor + 30, H), r.uniform(5, 12)
        d.ellipse([S(x - rr), S(y - rr * 0.5), S(x + rr), S(y + rr * 0.5)], fill=(222, 200, 146))
    cols = [(255, 140, 150), (255, 176, 92), (178, 140, 230), (110, 210, 170)]
    for i, x in enumerate((70, 250, 880, 1020)):
        draw_coral(d, x, floor + 40 + 20 * (i % 2), 1.0 + 0.3 * (i % 2), kind=i % 3, col=cols[i % 4])
    _bg_cache[key] = img
    return img.copy()


def draw_caustics(d, t, floor=1380, col=(255, 250, 214), n=7):
    """wavy, slowly drifting sunlight lines on the sand (animated, cheap)."""
    for i in range(n):
        y = floor + 60 + i * 70
        pts = [(x, y + 10 * math.sin(x / 70 + t * 1.3 + i * 1.7)) for x in range(-20, W + 40, 40)]
        LN(d, pts, col, 5)


def draw_cam_rig(d, x, base, s=1.0, t=0.0, rec=True):
    """underwater video-survey camera on a small tripod; REC light blinks once a second."""
    k = 100 * s
    for dx in (-0.55, 0, 0.55):
        LN(d, [(x, base - 0.9 * k), (x + dx * k, base)], INK, 9)
    d.rounded_rectangle([S(x - 0.5 * k), S(base - 1.35 * k), S(x + 0.45 * k), S(base - 0.85 * k)], radius=S(0.1 * k), fill=(250, 196, 60), outline=INK, width=int(S(6)))
    E(d, x + 0.55 * k, base - 1.1 * k, 0.2 * k, 0.2 * k, (60, 70, 90), 6)
    E(d, x + 0.55 * k, base - 1.1 * k, 0.1 * k, 0.1 * k, (140, 200, 240), 0)
    if rec and (t % 1.0) < 0.6:
        E(d, x - 0.32 * k, base - 1.22 * k, 0.07 * k, 0.07 * k, (240, 60, 60), 0)


def draw_speedboat(d, x, y, s=1.0, t=0.0, col=(250, 250, 255), stripe=(255, 120, 80)):
    """little boat at the water surface (y = waterline), seen from the side/below."""
    k = 100 * s
    poly(d, [(x - 1.1 * k, y - 0.15 * k), (x + 1.2 * k, y - 0.15 * k), (x + 0.85 * k, y + 0.28 * k), (x - 0.95 * k, y + 0.28 * k)], col, 6)
    LN(d, [(x - 1.0 * k, y + 0.02 * k), (x + 1.1 * k, y + 0.02 * k)], stripe, 0.1 * k)
    d.rounded_rectangle([S(x - 0.4 * k), S(y - 0.5 * k), S(x + 0.35 * k), S(y - 0.15 * k)], radius=S(0.08 * k), fill=(200, 230, 245), outline=INK, width=int(S(5)))
    d.rectangle([S(x - 1.15 * k), S(y - 0.05 * k), S(x - 1.05 * k), S(y + 0.4 * k)], fill=(90, 90, 100), outline=INK, width=int(S(4)))
    for i in range(6):    # wake bubbles trailing behind
        u = (t * 2.2 + i / 6) % 1
        bx = x - 1.2 * k - u * 2.2 * k; by = y + 0.3 * k + 0.25 * k * math.sin(i * 2.1)
        r = 0.09 * k * (1 - u) + 1
        d.ellipse([S(bx - r), S(by - r), S(bx + r), S(by + r)], outline=(235, 250, 255), width=int(S(3)))


def draw_buoy(d, x, y, s=1.0, t=0.0, text="SLOW", col=(255, 200, 60)):
    k = 100 * s
    bob = 6 * math.sin(t * 2.0)
    y = y + bob
    d.rectangle([S(x - 0.05 * k), S(y - 1.25 * k), S(x + 0.05 * k), S(y - 0.4 * k)], fill=(120, 120, 130), outline=INK, width=int(S(4)))
    tw = text_w(text, 0.32 * k) + 0.4 * k
    d.rounded_rectangle([S(x - tw / 2), S(y - 1.6 * k), S(x + tw / 2), S(y - 1.1 * k)], radius=S(0.12 * k), fill=C["white"], outline=INK, width=int(S(6)))
    text_center(d, x, y - 1.35 * k, text, 0.32 * k, fill=(220, 60, 60))
    E(d, x, y - 0.2 * k, 0.45 * k, 0.4 * k, col, 6)
    LN(d, [(x - 0.42 * k, y - 0.2 * k), (x + 0.42 * k, y - 0.2 * k)], C["white"], 0.12 * k)


def draw_snorkeler(d, x, y, s=1.0, t=0.0, facing=1, suit=(255, 120, 80), skin=(240, 190, 150)):
    """person floating face-down at the surface, seen from the side: mask, snorkel, kicking fins."""
    k = 100 * s; f = facing
    kick = math.sin(t * 6)
    def P(u, v): return (x + f * u * k, y + v * k)
    for side, ph in ((1, 0), (-1, math.pi)):
        kk = math.sin(t * 6 + ph)
        knee = P(-0.75, 0.12 + 0.05 * kk); foot = P(-1.25, 0.1 + 0.18 * kk)
        LN(d, [P(-0.35, 0.05), knee, foot], INK, 0.22 * k + 10)
        LN(d, [P(-0.35, 0.05), knee, foot], (60, 70, 110), 0.22 * k)
        fx, fy = foot
        poly(d, [(fx, fy - 0.08 * k), (fx - f * 0.45 * k, fy - 0.12 * k + 0.1 * kk * k), (fx - f * 0.45 * k, fy + 0.12 * k + 0.1 * kk * k), (fx, fy + 0.08 * k)], (60, 190, 200), 5)
    E(d, x, y, 0.5 * k, 0.2 * k, suit, 6)
    LN(d, [P(0.3, 0.05), P(0.75, 0.25 + 0.05 * kick)], INK, 0.16 * k + 10)
    LN(d, [P(0.3, 0.05), P(0.75, 0.25 + 0.05 * kick)], skin, 0.16 * k)
    E(d, x + f * 0.68 * k, y - 0.02 * k, 0.22 * k, 0.2 * k, skin, 6)
    d.rounded_rectangle([S(min(x + f * 0.72 * k, x + f * 0.92 * k)), S(y - 0.04 * k), S(max(x + f * 0.72 * k, x + f * 0.92 * k)), S(y + 0.12 * k)], radius=S(0.04 * k), fill=(140, 210, 240), outline=INK, width=int(S(4)))
    LN(d, [P(0.62, -0.1), P(0.62, -0.42)], (255, 210, 60), 0.06 * k)


def draw_atoll(d, cx, cy, r, t=0.0, seed=3, calm=True):
    """stylized ring atoll seen from above: outer reef ring, islands, calm lagoon inside."""
    E(d, cx, cy, r * 1.12, r * 1.12, (88, 190, 220), 0)
    E(d, cx, cy, r, r, (200, 240, 238), 8)
    E(d, cx, cy, r * 0.82, r * 0.82, (150, 226, 228), 5)
    rr = random.Random(seed)
    for i in range(9):
        a = i / 9 * 2 * math.pi + rr.uniform(-0.1, 0.1)
        ix, iy = cx + math.cos(a) * r * 0.91, cy + math.sin(a) * r * 0.91
        E(d, ix, iy, r * rr.uniform(0.08, 0.14), r * 0.06, (130, 200, 110), 4)
    if calm:   # gentle ripples inside the lagoon
        for i in range(3):
            u = (t * 0.25 + i / 3) % 1
            rad = r * 0.15 + u * r * 0.55
            d.ellipse([S(cx - rad), S(cy - rad), S(cx + rad), S(cy + rad)], outline=(225, 248, 248), width=int(S(3)))


def draw_mini_manta(d, x, y, s=20, ang=-math.pi / 2, flap=0.0, col=None, ow=3):
    """tiny faceless manta icon for counts and grids (cheap: one polygon + tail)."""
    P = _xf(x, y, s, ang, 1.0)
    half = _outline(flap)
    pts = [P(u, v) for u, v in half] + [P(u, -v) for u, v in reversed(half[1:-1])]
    LN(d, [P(-0.40, 0), P(-1.0, 0)], INK, max(2, s * 0.08))
    d.polygon([(S(a), S(b)) for a, b in pts], fill=col or MANTA["top"], outline=INK, width=int(S(ow)))
