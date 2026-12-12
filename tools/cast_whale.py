"""Whale cast + ocean sets for Good News Toons (ep025 sei whales; reusable for any whale/ocean story).

Flat-cartoon look (toon.py / toon2.py): bold ink outlines, flat fills, round friendly faces, blinking eyes.
Design coords (1080x1920), drawn on the 2x canvas; every function is a pure function of its arguments
(t = seconds, seeded randomness only), so stills and re-renders match.

    draw_whale(d, x, y, s, facing, t, beat, open_, expr, calf, col)  sleek rorqual in profile, (x, y) = body centre
    draw_blow(d, x, y, s, k)          V-shaped spout of mist puffs, k 0..1 = life of the blow
    draw_whale_icon(d, x, y, s, col)  small flat whale silhouette for counters / grids
    ocean_bg(kind)                    cached sets: 'under' (open blue water), 'surface' (sky + sea split), 'deep'
    draw_surface(d, y, t, col)        animated wavy sea-surface band (seen from above water)
    draw_rays(d, t, n)                slow-swaying light shafts underwater
    draw_old_ship(d, x, y, s, t, sepia)  grey steam-era whaling ship silhouette (no harpoons shown)
    draw_research_boat(d, x, y, s, t)    little survey boat with a spotter holding binoculars
    draw_cargo_ship(d, x, y, s, t)    container ship hull seen from below-ish / side
    draw_net(d, x, y, w, h, t)        drifting ghost net
    draw_plastic(d, x, y, s, t, kind) floating bag / bottle
    draw_ocean_map(d, cx, cy, w, h)   flat stylized Pacific + Americas map, returns named points
    draw_status_bar(d, cx, cy, w, pos) Red List category bar (CR EN VU NT LC) with a marker at pos 0..4
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
import craft
from craft import draw_eyes, tint, rnd

WHALE = dict(back=(70, 88, 120), back_d=(52, 66, 94), belly=(214, 226, 238), groove=(176, 192, 212),
             calf=(104, 126, 162), cheek=(255, 160, 170))
SEA_TOP, SEA_BOT = (70, 170, 220), (18, 70, 130)
SKY_TOP, SKY_BOT = (150, 214, 250), (226, 244, 255)


# ======================================================================= the whale
def _spine(x, y, L, f, t, beat, ph):
    """centre line point + slope for u in 0..1 (nose -> tail stock). tail beats up/down (whales swim with vertical flukes)."""
    w = 2 * math.pi * 0.55
    def c(u):
        bend = beat * 0.07 * L * (u ** 2.2) * math.sin(w * t + ph - 2.6 * u)
        return (x + f * (0.5 - u) * L, y + bend)
    return c


def _halfw(u, L):
    if u < 0.14:
        return L * 0.098 * math.sqrt(max(0.0, u) / 0.14) * 0.92 + L * 0.008
    v = (u - 0.14) / 0.82
    return L * (0.106 - 0.092 * min(1.0, v) ** 1.5)


def draw_whale(d, x, y, s=1.0, facing=1, t=0.0, beat=1.0, open_=1.0, expr="happy", calf=False, col=None, ph=0.0, ow=6):
    """sleek sei whale in profile (dark back, pale belly, small hooked dorsal fin far back). s=1 -> 600 px long.
    beat 0..1 = tail-beat amount; ph offsets the beat so a pod doesn't move in lockstep."""
    L = 600 * s * (0.62 if calf else 1.0)
    f = facing
    back = col or (WHALE["calf"] if calf else WHALE["back"])
    c = _spine(x, y, L, f, t, beat, ph)
    N = 26
    us = [i / N * 0.96 for i in range(N + 1)]
    top = [(c(u)[0], c(u)[1] - _halfw(u, L)) for u in us]
    bot = [(c(u)[0], c(u)[1] + _halfw(u, L) * 0.86) for u in us]
    # flukes at the tail stock (horizontal flukes seen edge-on as a tapered fork from the side)
    tx, ty = c(0.96)
    px, py = c(0.9)
    ang = math.atan2(ty - py, tx - px)
    k = L * 0.13
    def R(a, r):
        return (tx + math.cos(ang + a) * r, ty + math.sin(ang + a) * r)
    fl = [R(-0.9, k * 0.2), R(-0.55, k * 1.05), R(-0.2, k * 0.9), R(0.0, k * 0.55), R(0.2, k * 0.9), R(0.55, k * 1.05), R(0.9, k * 0.2)]
    poly(d, fl, tint(back, 0.92), ow * s if s < 1 else ow)
    # dorsal fin (hooked, ~2/3 back)
    du = 0.64
    dx, dy = c(du)
    dy -= _halfw(du, L) - 2
    fin = [(dx + f * 0.05 * L, dy + 4), (dx - f * 0.02 * L, dy - 0.075 * L), (dx - f * 0.055 * L, dy - 0.07 * L), (dx - f * 0.06 * L, dy + 4)]
    poly(d, fin, back, max(3, ow * min(1, s * 1.2)))
    # body
    poly(d, top + bot[::-1], back, max(3, ow * min(1, s * 1.2)))
    # pale belly + throat grooves
    bel = [(c(u)[0], c(u)[1] + _halfw(u, L) * 0.18) for u in us[1:18]]
    bel += [(c(u)[0], c(u)[1] + _halfw(u, L) * 0.82) for u in us[1:18]][::-1]
    d.polygon([(S(a), S(b)) for a, b in bel], fill=WHALE["belly"])
    for g in range(3):
        gy = 0.42 + g * 0.14
        LN(d, [(c(u)[0], c(u)[1] + _halfw(u, L) * gy) for u in (0.05, 0.12, 0.2, 0.28)], WHALE["groove"], max(2, 3 * s))
    # back highlight (rim light on the sunny top edge)
    LN(d, [(c(u)[0], c(u)[1] - _halfw(u, L) * 0.78) for u in (0.12, 0.25, 0.4, 0.55)], tint(back, 1.25), max(2, 5 * s))
    # flipper (small, lower side) swinging gently
    fu = 0.3
    fx, fy = c(fu)
    fy += _halfw(fu, L) * 0.6
    sw = 0.25 * math.sin(2 * math.pi * 0.55 * t + ph + 1.0) * beat
    a0 = math.pi / 2 + f * (0.6 + sw)
    fp = [(fx - f * 0.02 * L, fy), (fx + math.cos(a0) * 0.13 * L, fy + math.sin(a0) * 0.13 * L),
          (fx + f * 0.04 * L + math.cos(a0) * 0.1 * L, fy + math.sin(a0) * 0.1 * L), (fx + f * 0.05 * L, fy)]
    poly(d, fp, tint(back, 0.85), max(3, 5 * min(1, s)))
    # mouth line + smile
    mx0, my0 = c(0.01)
    LN(d, [(mx0, my0 + _halfw(0.01, L) * 0.2), (c(0.08)[0], c(0.08)[1] + _halfw(0.08, L) * 0.3), (c(0.17)[0], c(0.17)[1] + _halfw(0.17, L) * 0.22)], INK, max(2, 5 * s))
    # eye
    ex, ey = c(0.155)
    ey += _halfw(0.155, L) * 0.02
    er = max(5, 0.02 * L)
    if expr == "joy":
        d.arc([S(ex - er), S(ey - er * 0.6), S(ex + er), S(ey + er)], 200, 340, fill=INK, width=max(2, int(S(er * 0.4))))
    else:
        rr = er * (1.3 if expr == "wow" else 1.0)
        h = rr * max(0.1, open_)
        d.ellipse([S(ex - rr), S(ey - h), S(ex + rr), S(ey + h)], fill=INK)
        if open_ > 0.4:
            d.ellipse([S(ex + f * rr * 0.15 - rr * 0.4), S(ey - rr * 0.6), S(ex + f * rr * 0.15 + rr * 0.05), S(ey - rr * 0.15)], fill=C["white"])
    E(d, ex - f * er * 0.3, ey + er * 2.0, er * 1.1, er * 0.6, WHALE["cheek"], 0)
    # blowhole position (returned so a spout can sit on it)
    bx, by = c(0.24)
    return (bx, by - _halfw(0.24, L))


def draw_blow(d, x, y, s=1.0, k=0.5):
    """V-shaped spout of soft mist puffs rising from (x, y). k: 0 = just starting, 0.5 = full, 1 = faded."""
    if k <= 0 or k >= 1:
        return
    grow = ease_out(min(1.0, k / 0.35))
    fade = 1 - ease_in_out(max(0.0, (k - 0.55) / 0.45))
    if fade <= 0.02:
        return
    hgt = 260 * s * grow
    col = tint((236, 246, 255), 1.0)
    for i in range(14):
        u = (i + 1) / 14
        for side in (-1, 1):
            px = x + side * (18 + 70 * u) * s * grow + 8 * math.sin(i * 1.7) * s
            py = y - hgt * u - 6 * s
            r = (14 + 26 * u) * s * fade * (0.6 + 0.4 * grow)
            d.ellipse([S(px - r), S(py - r), S(px + r), S(py + r)], fill=col)


def draw_whale_icon(d, x, y, s=1.0, col=(70, 88, 120), ow=4):
    """small flat whale silhouette facing right (counters, grids). s=1 -> ~120 px long."""
    k = 60 * s
    pts = [(x + k, y), (x + 0.75 * k, y - 0.28 * k), (x + 0.1 * k, y - 0.34 * k), (x - 0.55 * k, y - 0.16 * k),
           (x - 0.85 * k, y - 0.04 * k), (x - 1.15 * k, y - 0.32 * k), (x - 1.05 * k, y + 0.02 * k), (x - 1.15 * k, y + 0.3 * k),
           (x - 0.85 * k, y + 0.06 * k), (x - 0.5 * k, y + 0.16 * k), (x + 0.2 * k, y + 0.3 * k), (x + 0.8 * k, y + 0.2 * k)]
    poly(d, pts, col, ow)
    poly(d, [(x - 0.35 * k, y - 0.2 * k), (x - 0.48 * k, y - 0.44 * k), (x - 0.55 * k, y - 0.18 * k)], col, max(2, ow - 1))
    E(d, x + 0.62 * k, y - 0.06 * k, 0.05 * k, 0.05 * k, INK, 0)


# ======================================================================= sets
_BG = {}


def ocean_bg(kind="under", seed=3):
    """cached RGBA backdrops. 'under' = open blue water (no floor), 'surface' = sky above y~820 and sea below,
    'deep' = darker water for night/serious beats."""
    key = (kind, seed)
    if key in _BG:
        return _BG[key].copy()
    if kind == "surface":
        img = vgrad(SW, SH, SKY_TOP, SKY_BOT).convert("RGBA")
        sea = vgrad(SW, SH - S(820), (90, 180, 226), (30, 96, 160)).convert("RGBA")
        img.paste(sea, (0, S(820)))
        d = ImageDraw.Draw(img)
        for i, (cx, cy, r) in enumerate(((180, 300, 70), (760, 220, 90), (560, 420, 55))):
            for dx, rr in ((-r, r * 0.7), (0, r), (r, r * 0.75)):
                E(d, cx + dx, cy, rr, rr * 0.7, (255, 255, 255), 0)
        E(d, 900, 560, 70, 70, C["sun"], 0)
    else:
        top, bot = (SEA_TOP, SEA_BOT) if kind == "under" else ((40, 100, 160), (10, 34, 80))
        img = vgrad(SW, SH, top, bot).convert("RGBA")
        d = ImageDraw.Draw(img)
        for i in range(40):   # faint plankton specks
            x, y = rnd(seed, i) * 1080, rnd(seed, i + 40) * 1920
            r = 2 + 3 * rnd(seed, i + 80)
            E(d, x, y, r, r, tint(top, 1.15), 0)
    _BG[key] = img
    return img.copy()


def draw_surface(d, y, t, col=(120, 200, 236), amp=10, foam=True):
    """animated sea-surface band seen from above water: the sea body starts at y."""
    pts = [(x, y + amp * math.sin(x * 0.012 + t * 1.6) + 0.5 * amp * math.sin(x * 0.031 - t * 2.1)) for x in range(-20, 1110, 30)]
    d.polygon([(S(a), S(b)) for a, b in pts] + [(S(1100), S(y + 60)), (S(-20), S(y + 60))], fill=col)
    if foam:
        LN(d, pts, (236, 248, 255), 6)


def draw_rays(img, t, n=5, col=(170, 225, 255), a=46):
    """slow-swaying soft light shafts from the surface, composited at low alpha on the RGBA canvas img."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for i in range(n):
        x = 60 + i * 230 + 40 * math.sin(t * 0.4 + i)
        ld.polygon([(S(x), 0), (S(x + 90), 0), (S(x + 260), S(1500)), (S(x + 140), S(1500))], fill=col + (a,))
    img.alpha_composite(lay)


def draw_waterline_under(d, y, t, col=(150, 220, 250)):
    """the silvery underside of the surface seen from below."""
    pts = [(x, y + 8 * math.sin(x * 0.02 + t * 1.8)) for x in range(-20, 1110, 30)]
    d.polygon([(S(-20), 0), (S(1100), 0)] + [(S(a), S(b)) for a, b in pts[::-1]], fill=col)
    LN(d, pts, (230, 248, 255), 5)


# ======================================================================= boats and threats
def draw_old_ship(d, x, y, s=1.0, t=0.0, facing=1, col=(96, 92, 100)):
    """steam-era ship silhouette on the waterline y (flat grey, smoke from the funnel). Nothing violent is shown."""
    k = 100 * s
    f = facing
    bob = 4 * s * math.sin(t * 1.3)
    yy = y + bob
    hull = [(x - f * 2.4 * k, yy - 0.5 * k), (x + f * 2.6 * k, yy - 0.6 * k), (x + f * 2.1 * k, yy + 0.25 * k), (x - f * 2.0 * k, yy + 0.25 * k)]
    poly(d, hull, col, 5)
    poly(d, [(x - f * 1.2 * k, yy - 0.5 * k), (x + f * 0.9 * k, yy - 0.5 * k), (x + f * 0.9 * k, yy - 1.0 * k), (x - f * 1.2 * k, yy - 1.0 * k)], tint(col, 1.15), 5)
    poly(d, [(x - f * 0.1 * k, yy - 1.0 * k), (x + f * 0.35 * k, yy - 1.0 * k), (x + f * 0.3 * k, yy - 1.8 * k), (x - f * 0.05 * k, yy - 1.8 * k)], tint(col, 0.8), 5)
    LN(d, [(x + f * 1.7 * k, yy - 0.6 * k), (x + f * 1.7 * k, yy - 2.3 * k)], INK, 5 * s)
    LN(d, [(x - f * 1.8 * k, yy - 0.5 * k), (x - f * 1.8 * k, yy - 2.0 * k)], INK, 5 * s)
    for i in range(5):     # smoke puffs drifting back
        u = ((t * 0.35 + i / 5) % 1.0)
        px = x + f * 0.12 * k - f * u * 2.2 * k
        py = yy - 1.9 * k - u * 0.9 * k
        r = (0.18 + 0.3 * u) * k * (1 - u * 0.4)
        E(d, px, py, r, r * 0.8, (170, 166, 170), 0)
    for i in range(5):     # portholes
        E(d, x - f * 1.4 * k + f * i * 0.7 * k, yy - 0.2 * k, 0.08 * k, 0.08 * k, (60, 58, 66), 0)


def draw_research_boat(d, x, y, s=1.0, t=0.0, facing=1, look=0.0):
    """small white survey boat on the waterline y; a spotter in an orange jacket raises binoculars."""
    k = 100 * s
    f = facing
    yy = y + 5 * s * math.sin(t * 1.5)
    hull = [(x - f * 1.7 * k, yy - 0.45 * k), (x + f * 1.9 * k, yy - 0.55 * k), (x + f * 1.4 * k, yy + 0.2 * k), (x - f * 1.5 * k, yy + 0.2 * k)]
    poly(d, hull, (250, 250, 255), 5)
    LN(d, [(x - f * 1.6 * k, yy - 0.2 * k), (x + f * 1.7 * k, yy - 0.28 * k)], (255, 120, 80), 8 * s)
    poly(d, [(x - f * 1.2 * k, yy - 0.45 * k), (x - f * 0.1 * k, yy - 0.45 * k), (x - f * 0.25 * k, yy - 1.2 * k), (x - f * 1.1 * k, yy - 1.2 * k)], (226, 234, 246), 5)
    E(d, x - f * 0.65 * k, yy - 0.9 * k, 0.22 * k, 0.16 * k, (150, 210, 240), 4)
    # spotter standing on the bow
    px, py = x + f * 0.8 * k, yy - 0.5 * k
    d.rounded_rectangle([S(px - 0.2 * k), S(py - 0.85 * k), S(px + 0.2 * k), S(py)], radius=S(0.1 * k), fill=(255, 140, 50), outline=INK, width=int(S(4)))
    E(d, px, py - 1.05 * k, 0.2 * k, 0.2 * k, (240, 190, 150), 4)
    E(d, px - f * 0.02 * k, py - 1.2 * k, 0.21 * k, 0.1 * k, (60, 40, 30), 0)
    lift = 0.5 + 0.5 * look
    bx, by = px + f * 0.22 * k, py - (0.6 + 0.45 * lift) * k
    LN(d, [(px + f * 0.1 * k, py - 0.65 * k), (bx, by)], INK, 0.11 * k + 6)
    LN(d, [(px + f * 0.1 * k, py - 0.65 * k), (bx, by)], (255, 140, 50), 0.11 * k)
    d.rounded_rectangle([S(bx - 0.06 * k), S(by - 0.12 * k), S(bx + 0.16 * k), S(by + 0.05 * k)], radius=S(0.04 * k), fill=INK)


def draw_cargo_ship(d, x, y, s=1.0, t=0.0, facing=1):
    """container ship on the waterline y with stacked coloured boxes."""
    k = 100 * s
    f = facing
    yy = y + 3 * s * math.sin(t * 1.1)
    poly(d, [(x - f * 3.2 * k, yy - 0.7 * k), (x + f * 3.4 * k, yy - 0.8 * k), (x + f * 2.8 * k, yy + 0.4 * k), (x - f * 3.0 * k, yy + 0.4 * k)], (200, 70, 70), 5)
    LN(d, [(x - f * 3.0 * k, yy + 0.1 * k), (x + f * 3.0 * k, yy + 0.1 * k)], (120, 40, 40), 10 * s)
    cols = [(80, 160, 255), (255, 196, 60), (120, 220, 130), (255, 140, 200), (255, 150, 70)]
    for i in range(8):
        for j in range(2):
            bx = x - f * 2.6 * k + f * i * 0.6 * k
            by = yy - 0.75 * k - j * 0.42 * k
            d.rectangle([S(min(bx, bx + f * 0.56 * k)), S(by - 0.4 * k), S(max(bx, bx + f * 0.56 * k)), S(by)], fill=cols[(i + j * 2) % 5], outline=INK, width=int(S(3)))
    poly(d, [(x + f * 2.3 * k, yy - 0.75 * k), (x + f * 2.95 * k, yy - 0.75 * k), (x + f * 2.95 * k, yy - 1.7 * k), (x + f * 2.3 * k, yy - 1.7 * k)], (250, 250, 255), 5)


def draw_cargo_hull_below(d, x, y, s=1.0, t=0.0):
    """dark hull bottom seen from underwater (low angle), with a turning propeller and churn."""
    k = 100 * s
    yy = y + 3 * math.sin(t * 1.1)
    poly(d, [(x - 3.4 * k, yy - 0.2 * k), (x + 3.4 * k, yy - 0.2 * k), (x + 2.8 * k, yy + 0.55 * k), (x - 3.0 * k, yy + 0.6 * k)], (90, 60, 70), 6)
    LN(d, [(x - 3.1 * k, yy + 0.2 * k), (x + 3.1 * k, yy + 0.2 * k)], (150, 70, 70), 10)
    px, py = x - 3.25 * k, yy + 0.35 * k
    a = t * 6.0   # < 1.5 turns/s, no strobing
    for i in range(3):
        b = a + i * 2 * math.pi / 3
        E(d, px + math.cos(b) * 0.18 * k, py + math.sin(b) * 0.3 * k, 0.1 * k, 0.16 * k, (200, 170, 80), 4)
    for i in range(8):
        u = (t * 0.8 + i / 8) % 1
        E(d, px - 60 - u * 300, py + 20 * math.sin(i * 2.1), 12 * (1 - u) + 4, 12 * (1 - u) + 4, (200, 236, 250), 0)


def draw_net(d, x, y, w=300, h=200, t=0.0, col=(110, 220, 170)):
    """drifting ghost-net mesh centred at (x, y), sagging and waving."""
    nx, ny = 7, 5
    def P(i, j):
        u, v = i / nx, j / ny
        px = x - w / 2 + u * w + 10 * math.sin(t * 1.2 + v * 3 + u)
        py = y - h / 2 + v * h + 18 * math.sin(math.pi * u) + 8 * math.sin(t * 1.5 + u * 4)
        return (px, py)
    for j in range(ny + 1):
        LN(d, [P(i, j) for i in range(nx + 1)], col, 4)
    for i in range(nx + 1):
        LN(d, [P(i, j) for j in range(ny + 1)], col, 4)
    for i in range(0, nx + 1, 2):
        px, py = P(i, 0)
        E(d, px, py - 6, 10, 10, (255, 200, 80), 3)


def draw_plastic(d, x, y, s=1.0, t=0.0, kind="bag"):
    """drifting plastic litter: a translucent-looking bag or a bottle."""
    k = 100 * s
    yy = y + 10 * s * math.sin(t * 1.3 + x)
    if kind == "bag":
        w = 0.5 + 0.08 * math.sin(t * 2.2)
        poly(d, [(x - w * k, yy - 0.5 * k), (x + w * k, yy - 0.5 * k), (x + 0.6 * k, yy + 0.55 * k), (x - 0.55 * k, yy + 0.6 * k)], (230, 240, 250), 4)
        LN(d, [(x - 0.3 * k, yy - 0.5 * k), (x - 0.25 * k, yy - 0.75 * k), (x - 0.1 * k, yy - 0.5 * k)], INK, 4)
        LN(d, [(x + 0.1 * k, yy - 0.5 * k), (x + 0.25 * k, yy - 0.75 * k), (x + 0.3 * k, yy - 0.5 * k)], INK, 4)
    else:
        a = 0.4 * math.sin(t * 0.9 + x)
        ca, sa = math.cos(a), math.sin(a)
        def R(u, v): return (x + u * k * ca - v * k * sa, yy + u * k * sa + v * k * ca)
        poly(d, [R(-0.5, -0.17), R(0.25, -0.17), R(0.38, -0.08), R(0.38, 0.08), R(0.25, 0.17), R(-0.5, 0.17)], (170, 220, 250), 4)
        poly(d, [R(0.38, -0.06), R(0.5, -0.06), R(0.5, 0.06), R(0.38, 0.06)], (80, 160, 255), 3)


# ======================================================================= maps and charts
def _blob(d, pts, col):
    poly(d, pts, col, 5)


def draw_ocean_map(d, cx, cy, w=900, h=1100, land=(250, 236, 200), sea=(120, 196, 236)):
    """flat stylized map card: Asia/Australia on the left, the Americas on the right, the Pacific in the middle,
    with the Falkland Islands off South America. Returns {'npac': (x, y), 'falk': (x, y)} in design coords."""
    x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([S(x0), S(y0), S(x0 + w), S(y0 + h)], radius=S(40), fill=sea, outline=INK, width=int(S(7)))
    def P(u, v): return (x0 + u * w, y0 + v * h)
    _blob(d, [P(0.0, 0.08), P(0.22, 0.06), P(0.3, 0.16), P(0.24, 0.3), P(0.12, 0.36), P(0.0, 0.42)], land)      # Asia
    _blob(d, [P(0.04, 0.6), P(0.2, 0.58), P(0.24, 0.68), P(0.16, 0.74), P(0.04, 0.72)], land)                     # Australia
    _blob(d, [P(0.62, 0.06), P(0.95, 0.04), P(0.92, 0.2), P(0.8, 0.32), P(0.74, 0.42), P(0.7, 0.36), P(0.64, 0.22)], land)   # North America
    _blob(d, [P(0.74, 0.46), P(0.9, 0.48), P(0.88, 0.62), P(0.8, 0.78), P(0.76, 0.9), P(0.72, 0.8), P(0.73, 0.6)], land)     # South America
    E(d, *P(0.86, 0.86), 0.02 * w, 0.012 * h, land, 4)                                                               # Falklands
    return {"npac": P(0.42, 0.2), "falk": P(0.86, 0.86)}


RL = [("CR", (220, 60, 60)), ("EN", (240, 130, 60)), ("VU", (250, 200, 60)), ("NT", (170, 210, 90)), ("LC", (80, 190, 120))]


def draw_status_bar(d, cx, cy, w=860, pos=1.0, glow_i=None):
    """IUCN Red List category bar CR EN VU NT LC; a marker pin slides to pos (0..4, fractional allowed)."""
    seg = w / 5
    x0 = cx - w / 2
    for i, (lab, col) in enumerate(RL):
        sx = x0 + i * seg
        f = 1.0 if glow_i is None or glow_i == i else 0.75
        d.rounded_rectangle([S(sx + 4), S(cy - 55), S(sx + seg - 4), S(cy + 55)], radius=S(22), fill=tint(col, f), outline=INK, width=int(S(6)))
        text_center(d, sx + seg / 2, cy, lab, 52, fill=C["white"] if i < 2 else INK)
    mx = x0 + seg * (pos + 0.5)
    poly(d, [(mx - 34, cy - 130), (mx + 34, cy - 130), (mx, cy - 70)], C["white"], 6)
    return mx
