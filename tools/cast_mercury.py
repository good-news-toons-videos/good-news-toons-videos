"""Mercury / two-orbiter cast for Good News Toons (ep026 BepiColombo; reusable for any inner-planet or
spacecraft-pair story). Flat toon.py look: ink outlines, flat fills, friendly faces, design coords
(1080x1920) drawn on the 2x canvas. Every function is a pure function of its arguments (t = seconds).

space_bg()                                   cached starry backdrop (darker than make_space_bg default)
draw_mpo(d, x, y, s, t, open_, expr, look, shades, wing)     boxy orbiter: gold-foil box, white radiator, blue solar wing
draw_mio(d, x, y, s, t, open_, expr, look, shades, spin)     round drum orbiter that spins (solar-cell stripes slide)
draw_spring(d, x, y0, y1, w, coils, col)     coil spring between two points (vertical)
draw_stack(d, x, y, s, t, sep, ...)          Mio stacked on MPO; sep = gap in px (spring shown while sep < 140*s)
draw_mercury(img, x, y, r, heat, sun, ice)   cratered planet with a lit day side and a dark night side (cached layer)
draw_sun(d, x, y, r, t, open_, face)         big friendly Sun with slowly turning rays
spiral_path(cx, cy, r0, r1, turns, n)        points of a dotted flyby trajectory spiralling inward
draw_dots(d, pts, frac, col, r)              reveal a dotted path up to frac
draw_dish(d, x, y, s, tilt)                  ground dish antenna on a stand
signal_waves(d, x0, y0, x1, y1, t, col)      arcs travelling from (x0,y0) to (x1,y1)
field_lines(d, x, y, r, t, col)              dipole magnetic loops around a planet
solar_wind(d, x0, x1, y0, y1, t, col)        moving dashes left -> right
draw_shades(d, x, y, w)                      tiny sunglasses (centre of the eyes)
draw_sunscreen(d, x, y, s, rot)              cartoon sunscreen bottle (no brand)
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import draw_eyes, rnd, tint

FOIL = (238, 190, 80)
FOIL_D = (206, 150, 56)
RAD = (240, 244, 250)
CELL = (64, 104, 210)
CELL_L = (110, 150, 240)
MIO_TOP = (210, 216, 232)
MIO_SIDE = (60, 92, 190)
HOT = (255, 150, 70)

_BG = {}


def space_bg(seed=26):
    if seed not in _BG:
        _BG[seed] = make_space_bg(seed=seed, top=(8, 10, 34), bot=(40, 24, 80))
    return _BG[seed].copy()


def _face(d, x, y, r, open_, expr, look, shades):
    if shades > 0.02:
        draw_eyes(d, x, y, r, open_=1.0, look=look, gap=r * 2.8, expr="joy")
        draw_shades(d, x, y - (1 - shades) * 120 * r / 20, r * 5.6)
    else:
        draw_eyes(d, x, y, r, open_=open_, look=look, gap=r * 2.8, expr=expr)
    if expr == "wow":
        E(d, x, y + r * 2.0, r * 0.5, r * 0.6, INK, 0)
    else:
        d.arc([S(x - r * 1.1), S(y + r * 0.9), S(x + r * 1.1), S(y + r * 2.4)], 20, 160, fill=INK, width=int(S(max(3, r * 0.3))))


def draw_mpo(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), shades=0.0, wing=1.0):
    """(x, y) = centre of the box. Solar wing sticks out to the right, radiator panel on the left side."""
    k = s
    # solar wing (boom + long panel), gently flexing
    fl = 4 * math.sin(t * 1.3) * k
    wl = 330 * k * wing
    if wing > 0.05:
        LN(d, [(x + 110 * k, y), (x + 150 * k, y)], INK, 10 * k)
        poly(d, [(x + 150 * k, y - 44 * k), (x + 150 * k + wl, y - 44 * k + fl), (x + 150 * k + wl, y + 44 * k + fl), (x + 150 * k, y + 44 * k)], CELL, 6 * k)
        n = max(1, int(6 * wing))
        for i in range(1, n):
            xx = x + 150 * k + wl * i / n
            LN(d, [(xx, y - 44 * k + fl * i / n), (xx, y + 44 * k + fl * i / n)], CELL_L, 4 * k)
    # radiator panel (white slatted) on the left
    poly(d, [(x - 110 * k, y - 120 * k), (x - 190 * k, y - 150 * k), (x - 190 * k, y + 70 * k), (x - 110 * k, y + 100 * k)], RAD, 6 * k)
    for i in range(1, 6):
        yy = -120 + i * 36
        LN(d, [(x - 115 * k, y + yy * k), (x - 185 * k, y + (yy - 27 + i * 3) * k)], (196, 204, 222), 4 * k)
    # box body (gold foil) with a darker side face
    poly(d, [(x - 110 * k, y - 110 * k), (x + 110 * k, y - 110 * k), (x + 110 * k, y + 110 * k), (x - 110 * k, y + 110 * k)], FOIL, 7 * k)
    for i in range(5):   # foil crinkles
        cx_, cy_ = x + (rnd(7, i) - 0.5) * 170 * k, y + (rnd(8, i) - 0.5) * 170 * k
        LN(d, [(cx_ - 14 * k, cy_), (cx_, cy_ + 9 * k), (cx_ + 14 * k, cy_ - 4 * k)], FOIL_D, 4 * k)
    # high-gain antenna dish on the bottom-left corner
    E(d, x - 70 * k, y + 130 * k, 46 * k, 16 * k, RAD, 5 * k)
    _face(d, x, y - 12 * k, 20 * k, open_, expr, look, shades)


def draw_mio(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), shades=0.0, spin=1.0):
    """(x, y) = centre of the drum. Round, short, octagon-ish drum; stripes slide sideways while it spins."""
    k = s
    rx, ry, h = 150 * k, 44 * k, 150 * k
    top, bot = y - h / 2, y + h / 2
    # two thin booms (wire antennas) spinning slowly
    a = t * 1.2 * spin
    for sgn in (-1, 1):
        ex = x + sgn * math.cos(a) * 250 * k
        LN(d, [(x, bot - 10 * k), (ex, bot - 10 * k + sgn * math.sin(a) * 30 * k)], (200, 200, 214), 4 * k)
    # side
    d.rectangle([S(x - rx), S(top), S(x + rx), S(bot)], fill=MIO_SIDE)
    for i in range(8):     # solar-cell stripes sliding with the spin (projected around the drum)
        ph = (i / 8 + t * 0.12 * spin) % 1.0
        u = math.cos(ph * 2 * math.pi)
        if math.sin(ph * 2 * math.pi) > 0:
            xx = x + u * rx
            LN(d, [(xx, top + 6 * k), (xx, bot - 6 * k)], CELL_L, 6 * k)
    LN(d, [(x - rx, top), (x - rx, bot)], INK, 7 * k)
    LN(d, [(x + rx, top), (x + rx, bot)], INK, 7 * k)
    d.arc([S(x - rx), S(bot - ry), S(x + rx), S(bot + ry)], 0, 180, fill=INK, width=int(S(7 * k)))
    E(d, x, top, rx, ry, MIO_TOP, 7 * k)
    E(d, x, top, rx * 0.35, ry * 0.35, (176, 184, 204), 4 * k)
    LN(d, [(x, top), (x, top - 60 * k)], INK, 6 * k)       # mast
    E(d, x, top - 66 * k, 12 * k, 12 * k, (255, 120, 120), 4 * k)
    # face panel on the front of the drum
    d.rounded_rectangle([S(x - 80 * k), S(y - 40 * k), S(x + 80 * k), S(y + 52 * k)], radius=S(20 * k), fill=(236, 240, 250), outline=INK, width=int(S(5 * k)))
    _face(d, x, y - 4 * k, 16 * k, open_, expr, look, shades)


def draw_spring(d, x, y0, y1, w=60, coils=6, col=(200, 206, 220), lw=8):
    pts = [(x, y0)]
    n = coils * 2
    for i in range(1, n):
        pts.append((x + (w / 2 if i % 2 else -w / 2), y0 + (y1 - y0) * i / n))
    pts.append((x, y1))
    LN(d, pts, INK, lw + 6)
    LN(d, pts, col, lw)


def draw_stack(d, x, y, s=1.0, t=0.0, sep=0.0, op_mpo=1.0, op_mio=1.0, ex_mpo="happy", ex_mio="happy",
               look_mpo=(0.0, 0.0), look_mio=(0.0, 0.0), tilt_mio=0.0, wing=1.0):
    """(x, y) = MPO centre. Mio sits on top, `sep` px higher; tilt_mio nudges Mio sideways as it drifts."""
    k = s
    my = y - 110 * k - 75 * k - 30 * k - sep
    mx = x + tilt_mio
    if sep < 150 * k:
        draw_spring(d, x, y - 110 * k, my + 75 * k, w=50 * k, coils=5, lw=7 * k)
    draw_mpo(d, x, y, k, t, op_mpo, ex_mpo, look_mpo, wing=wing)
    draw_mio(d, mx, my, k * 0.9, t, op_mio, ex_mio, look_mio)
    return (mx, my)


_MERC = {}


def draw_mercury(img, x, y, r, heat=0.0, sun=-1, ice=0.0, t=0.0):
    """sun = -1: the Sun is to the left (day side left). heat 0..1 turns the day side hot orange."""
    hq = round(heat * 8) / 8
    key = (int(r), hq, sun, round(ice, 1))
    if key not in _MERC:
        pad = 20
        R = S(r); P = S(pad)
        size = int(2 * R + 2 * P)
        lay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        day = tuple(int(a + (b - a) * hq) for a, b in zip((206, 196, 186), (255, 176, 110)))
        ld.ellipse([P, P, P + 2 * R, P + 2 * R], fill=day)
        # craters (fixed)
        for i in range(16):
            ang = rnd(26, i) * 2 * math.pi; rr = math.sqrt(rnd(27, i)) * 0.82
            cx_, cy_ = P + R + math.cos(ang) * rr * R, P + R + math.sin(ang) * rr * R
            cr = R * (0.05 + 0.1 * rnd(28, i))
            ld.ellipse([cx_ - cr, cy_ - cr * 0.85, cx_ + cr, cy_ + cr * 0.85], fill=tint(day, 0.84), outline=tint(day, 0.7), width=max(2, int(cr * 0.18)))
        # night side: dark disc offset toward the night
        night = Image.new("RGBA", lay.size, (0, 0, 0, 0)); nd = ImageDraw.Draw(night)
        off = -sun * R * 0.95
        nd.ellipse([P + off - R * 0.1, P - R * 0.3, P + off + 2.2 * R, P + 2.3 * R], fill=(40, 40, 70, 225))
        mask = Image.new("L", lay.size, 0); ImageDraw.Draw(mask).ellipse([P, P, P + 2 * R, P + 2 * R], fill=255)
        night.putalpha(Image.composite(night.getchannel("A"), Image.new("L", lay.size, 0), mask))
        lay.alpha_composite(night)
        if ice > 0.05:   # bright ice patches in craters at both poles (night side)
            for py, sgn in ((P + R * 0.16, 1), (P + R * 1.84, -1)):
                cx_ = P + R - sun * R * 0.22
                ld = ImageDraw.Draw(lay)
                ld.ellipse([cx_ - R * 0.16, py - R * 0.05, cx_ + R * 0.16, py + R * 0.07], fill=(180, 230, 255), outline=(255, 255, 255), width=max(2, int(R * 0.015)))
        ImageDraw.Draw(lay).ellipse([P, P, P + 2 * R, P + 2 * R], outline=INK, width=int(S(6)))
        _MERC[key] = lay
    lay = _MERC[key]
    img.alpha_composite(lay, (int(S(x) - lay.width / 2), int(S(y) - lay.height / 2)))


def draw_sun(d, x, y, r, t=0.0, open_=1.0, face=True, col=(255, 210, 80)):
    n = 14
    for i in range(n):
        a = i / n * 2 * math.pi + t * 0.15
        a2 = a + math.pi / n
        p1 = (x + math.cos(a - 0.09) * r * 1.02, y + math.sin(a - 0.09) * r * 1.02)
        p2 = (x + math.cos(a2) * r * (1.32 + 0.05 * math.sin(t * 2 + i)), y + math.sin(a2) * r * (1.32 + 0.05 * math.sin(t * 2 + i)))
        p3 = (x + math.cos(a + 2 * math.pi / n + 0.09) * r * 1.02, y + math.sin(a + 2 * math.pi / n + 0.09) * r * 1.02)
        d.polygon([(S(p1[0]), S(p1[1])), (S(p2[0]), S(p2[1])), (S(p3[0]), S(p3[1]))], fill=(255, 176, 60))
    E(d, x, y, r, r, col, 7)
    E(d, x - r * 0.3, y - r * 0.35, r * 0.25, r * 0.15, (255, 236, 150), 0)
    if face:
        draw_eyes(d, x, y - r * 0.08, r * 0.12, open_=open_, gap=r * 0.55)
        d.arc([S(x - r * 0.22), S(y + r * 0.1), S(x + r * 0.22), S(y + r * 0.4)], 20, 160, fill=INK, width=int(S(max(3, r * 0.05))))
        for sx in (-1, 1):
            E(d, x + sx * r * 0.45, y + r * 0.18, r * 0.1, r * 0.06, (255, 150, 110), 0)


def spiral_path(cx, cy, r0=330, r1=120, turns=3.5, n=240, a0=math.pi * 0.5, squash_y=0.62):
    pts = []
    for i in range(n + 1):
        u = i / n
        a = a0 + u * turns * 2 * math.pi
        r = r0 + (r1 - r0) * u + 26 * math.sin(u * turns * 2 * math.pi * 1.0)   # gentle loop-de-loops
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r * squash_y))
    return pts


def draw_dots(d, pts, frac=1.0, col=(255, 236, 160), r=5, every=3):
    m = int(len(pts) * clamp(frac))
    for i in range(0, m, every):
        x, y = pts[i]
        d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=col)
    return pts[max(0, m - 1)]


def draw_dish(d, x, y, s=1.0, tilt=-0.5):
    """(x, y) = ground point. Dish faces up-left (tilt radians)."""
    k = s
    poly(d, [(x - 60 * k, y), (x - 20 * k, y - 140 * k), (x + 20 * k, y - 140 * k), (x + 60 * k, y)], (210, 214, 226), 6 * k)
    cx, cy = x, y - 180 * k
    lay_pts = []
    for i in range(21):
        a = math.pi * i / 20
        px, py = math.cos(a) * 130 * k, math.sin(a) * 46 * k
        ca, sa = math.cos(tilt), math.sin(tilt)
        lay_pts.append((cx + px * ca - py * sa, cy + px * sa + py * ca))
    poly(d, lay_pts, (246, 248, 252), 6 * k)
    fx, fy = cx + math.sin(tilt) * -90 * k, cy - math.cos(tilt) * 90 * k
    LN(d, [(cx, cy), (fx, fy)], INK, 6 * k)
    E(d, fx, fy, 12 * k, 12 * k, (255, 200, 90), 4 * k)
    return (fx, fy)


def signal_waves(d, x0, y0, x1, y1, t, col=(140, 230, 255), n=4, w=7, speed=0.6):
    ang = math.atan2(y1 - y0, x1 - x0)
    dist = math.hypot(x1 - x0, y1 - y0)
    deg = math.degrees(ang)
    for i in range(n):
        u = (t * speed + i / n) % 1.0
        cx, cy = x0 + math.cos(ang) * dist * u, y0 + math.sin(ang) * dist * u
        rr = 30 + 40 * u
        a = 1 - abs(u - 0.5) * 1.4
        if a <= 0.05: continue
        c = tint(col, 0.6 + 0.4 * a)
        d.arc([S(cx - rr), S(cy - rr), S(cx + rr), S(cy + rr)], deg - 50, deg + 50, fill=c, width=int(S(w)))


def field_lines(d, x, y, r, t, col=(150, 140, 255), n=4):
    for i in range(1, n + 1):
        L = r * (1.4 + i * 0.55)
        wob = 6 * math.sin(t * 1.5 + i)
        for sgn in (-1, 1):
            cx = x + sgn * (L / 2 - r * 0.35 + wob)
            d.ellipse([S(cx - L / 2), S(y - L * 0.45), S(cx + L / 2), S(y + L * 0.45)], outline=col, width=int(S(5)))


def solar_wind(d, x0, x1, y0, y1, t, col=(255, 220, 120), n=22, seed=4, speed=420):
    for i in range(n):
        yy = y0 + rnd(seed, i) * (y1 - y0)
        L = 50 + 50 * rnd(seed, i + 30)
        xx = x0 + ((rnd(seed, i + 60) * (x1 - x0)) + t * speed * (0.7 + 0.6 * rnd(seed, i + 90))) % (x1 - x0 + L) - L
        LN(d, [(xx, yy), (xx + L, yy)], col, 6)


def draw_shades(d, x, y, w):
    """sunglasses centred on (x, y), total width w."""
    lw = w * 0.4
    for sx in (-1, 1):
        cx = x + sx * w * 0.26
        d.rounded_rectangle([S(cx - lw / 2), S(y - lw * 0.32), S(cx + lw / 2), S(y + lw * 0.34)], radius=S(lw * 0.25), fill=(30, 30, 46), outline=INK, width=int(S(3)))
        LN(d, [(cx - lw * 0.3, y - lw * 0.12), (cx - lw * 0.05, y - lw * 0.22)], (140, 160, 220), max(2, lw * 0.07))
    LN(d, [(x - w * 0.08, y - lw * 0.1), (x + w * 0.08, y - lw * 0.1)], (30, 30, 46), max(3, lw * 0.1))


def draw_sunscreen(d, x, y, s=1.0, rot=0.0):
    """cartoon sunscreen tube standing on (x, y) bottom-centre; rot tilts it (radians)."""
    k = s
    def R(px, py):
        ca, sa = math.cos(rot), math.sin(rot)
        return (x + px * ca - py * sa, y + px * sa + py * ca)
    body = [R(-60 * k, 0), R(60 * k, 0), R(70 * k, -230 * k), R(-70 * k, -230 * k)]
    poly(d, body, (255, 236, 120), 6 * k)
    poly(d, [R(-70 * k, -230 * k), R(70 * k, -230 * k), R(50 * k, -290 * k), R(-50 * k, -290 * k)], (255, 120, 90), 6 * k)
    sx, sy = R(0, -120 * k)
    E(d, sx, sy, 34 * k, 34 * k, (255, 170, 60), 4 * k)   # little sun logo (generic)
    for i in range(8):
        a = i / 8 * 2 * math.pi
        LN(d, [(sx + math.cos(a) * 42 * k, sy + math.sin(a) * 42 * k), (sx + math.cos(a) * 56 * k, sy + math.sin(a) * 56 * k)], (255, 170, 60), 6 * k)
