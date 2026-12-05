"""Cars cast for Good News Toons (ep020+): original flat cars with friendly faces, a charger post,
a petrol-pump character, oil barrels, a tumbleweed, a race road, a checkered finish line and a
stylized 27-tile 'EU' board. All draw functions take design coords (1080x1920) and are pure
functions of their arguments (seeded, no state)."""
import math
from PIL import Image, ImageDraw
from toon import S, C, clamp, ease_out, ease_in_out, prog, SW, SH, vgrad, text_center
from toon2 import E, LN, thick, poly, INK
import craft

EV_COL = (70, 200, 140)        # electric car: friendly green
PETROL_COL = (240, 120, 90)    # petrol car: warm coral
PUMP_COL = (236, 92, 80)


def _wheel(d, x, y, r, ang):
    E(d, x, y, r, r, INK, 0)
    E(d, x, y, r * 0.55, r * 0.55, (205, 208, 220), 0)
    for k in range(2):
        a = ang + k * math.pi / 2
        LN(d, [(x - math.cos(a) * r * 0.5, y - math.sin(a) * r * 0.5), (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5)], (150, 152, 170), r * 0.14)
    E(d, x, y, r * 0.14, r * 0.14, INK, 0)


def draw_car(d, x, y, s=1.0, col=EV_COL, facing=1, roll=0.0, open_=1.0, expr="happy", kind="ev", bounce=0.0, squash=0.0):
    """side-view cartoon car, (x, y) = ground point under the car's middle. roll = distance travelled
    (turns the wheels). kind 'ev' (bolt badge, no exhaust) or 'petrol' (exhaust pipe, cap)."""
    f = facing
    w = 340 * s
    sy = 1 - squash; sx = 1 + squash * 0.6
    by = y - bounce
    r = 46 * s
    hx = lambda u: x + f * u * w * sx      # u in -0.5..0.5 along the car
    vy = lambda v: by - v * s * sy         # v = height above ground
    # shadow
    d.ellipse([S(x - w * 0.52), S(y - 10 * s), S(x + w * 0.52), S(y + 10 * s)], fill=(0, 0, 0, 40) if False else tuple(max(0, c - 40) for c in (120, 124, 138)))
    # body
    body = [(hx(-0.5), vy(r * 0.9 / s)), (hx(-0.5), vy(120)), (hx(-0.36), vy(130)), (hx(-0.22), vy(205)), (hx(0.16), vy(210)),
            (hx(0.32), vy(140)), (hx(0.5), vy(118)), (hx(0.52), vy(r * 0.9 / s))]
    poly(d, body, col, 7 * s)
    # window (the face lives in the windscreen)
    win = [(hx(-0.17), vy(190)), (hx(0.13), vy(193)), (hx(0.26), vy(142)), (hx(-0.27), vy(140))]
    poly(d, win, (200, 236, 255), 5 * s)
    # eyes in the windscreen
    craft.draw_eyes(d, hx(0.02), vy(166), 13 * s, open_=open_, look=(0.6 * f, 0), gap=46 * s, expr=expr)
    # smile on the grille
    gx = hx(0.47)
    if expr in ("happy", "joy", "wow"):
        d.arc([S(gx - 26 * s), S(vy(118) - 4 * s), S(gx + 26 * s), S(vy(118) + 40 * s)], 20 if f > 0 else 120, 160 if f > 0 else 260, fill=INK, width=int(S(5 * s)))
    # headlight
    E(d, hx(0.49), vy(104), 12 * s, 10 * s, (255, 240, 150), 4 * s)
    # badge
    if kind == "ev":
        bx, bey = hx(0.0), vy(95)
        pts = [(0, -24), (-12, 3), (0, 3), (-6, 24), (12, -4), (0, -4)]
        poly(d, [(bx + px * s * f, bey + py * s) for px, py in pts], C["yellow"], 3 * s)
    else:
        LN(d, [(hx(-0.5) - f * 8 * s, vy(58)), (hx(-0.5) - f * 34 * s, vy(58))], (120, 120, 130), 12 * s)
        E(d, hx(-0.33), vy(102), 12 * s, 12 * s, (210, 210, 220), 4 * s)
    ang = roll / max(1, r) * f
    _wheel(d, hx(-0.3), y - r * 0.15 - bounce * 0.3, r, ang)
    _wheel(d, hx(0.3), y - r * 0.15 - bounce * 0.3, r, ang)


def draw_charger(d, x, base, s=1.0, lit=1.0, cable_to=None, t=0.0):
    """charging post; cable_to=(x, y) draws the cable sagging to the car's plug."""
    poly(d, [(x - 44 * s, base), (x - 44 * s, base - 260 * s), (x + 44 * s, base - 260 * s), (x + 44 * s, base)], (240, 244, 250), 7 * s)
    d.rounded_rectangle([S(x - 30 * s), S(base - 236 * s), S(x + 30 * s), S(base - 170 * s)], radius=S(10 * s), fill=(40, 60, 80))
    g = int(120 + 135 * lit * (0.75 + 0.25 * math.sin(t * 4)))
    E(d, x, base - 203 * s, 14 * s, 14 * s, (60, g, 120), 0)
    pts = [(-8, -10), (-2, 2), (-6, 2), (2, 14), (8, -2), (2, -2)]
    poly(d, [(x + px * 2 * s, base - 120 * s + py * 2 * s) for px, py in pts], C["yellow"], 3 * s)
    if cable_to:
        cx, cy = cable_to
        x0, y0 = x + 40 * s, base - 150 * s
        pts = []
        for i in range(13):
            u = i / 12
            pts.append((x0 + (cx - x0) * u, y0 + (cy - y0) * u + 70 * s * math.sin(math.pi * u)))
        LN(d, pts, INK, 16 * s); LN(d, pts, (60, 64, 80), 9 * s)
        E(d, cx, cy, 13 * s, 13 * s, (60, 64, 80), 4 * s)


def draw_pump(d, x, base, s=1.0, t=0.0, expr="happy", open_=1.0, droop=0.0, wipe=0.0, tear=0.0, shrug=0.0):
    """petrol-pump character. droop 0..1 sags the top; wipe 0..1 lifts the hose-nozzle to the eye;
    tear 0..1 shows a teardrop; shrug lifts both 'shoulders' (the side panels)."""
    sw = 1 + 0.02 * math.sin(t * 2.2)
    top = base - 330 * s * (1 - 0.06 * droop)
    poly(d, [(x - 90 * s, base), (x - 90 * s, top + 30 * s), (x - 80 * s, top), (x + 80 * s, top), (x + 90 * s, top + 30 * s), (x + 90 * s, base)], PUMP_COL, 7 * s)
    # little shoulders
    for sx in (-1, 1):
        ey = top + 40 * s - shrug * 30 * s
        E(d, x + sx * 98 * s, ey, 18 * s, 14 * s, tint_(PUMP_COL, 0.85), 5 * s)
    # screen = face
    d.rounded_rectangle([S(x - 62 * s), S(top + 26 * s), S(x + 62 * s), S(top + 130 * s)], radius=S(16 * s), fill=(250, 248, 236), outline=INK, width=int(S(5 * s)))
    craft.draw_eyes(d, x, top + 66 * s, 12 * s, open_=open_, expr=expr, gap=46 * s, look=(-0.3, 0.3 * droop))
    my = top + 104 * s
    if expr in ("sad", "sleepy"):
        d.arc([S(x - 20 * s), S(my), S(x + 20 * s), S(my + 22 * s)], 200, 340, fill=INK, width=int(S(4 * s)))
    else:
        d.arc([S(x - 20 * s), S(my - 14 * s), S(x + 20 * s), S(my + 10 * s)], 20, 160, fill=INK, width=int(S(4 * s)))
    if tear > 0.02:
        ty = top + 80 * s + 50 * s * tear
        E(d, x - 26 * s, ty, 7 * s * min(1, tear * 3), 10 * s * min(1, tear * 3), (120, 190, 255), 2 * s)
    # label stripe
    d.rectangle([S(x - 90 * s), S(top + 160 * s), S(x + 90 * s), S(top + 196 * s)], fill=(255, 236, 200))
    # hose + nozzle (nozzle position from the wipe amount)
    hx0, hy0 = x + 90 * s, top + 220 * s
    nx = x + 150 * s + (-110 * s) * wipe
    ny = base - 120 * s + (top + 78 * s - (base - 120 * s)) * wipe
    pts = []
    for i in range(11):
        u = i / 10
        pts.append((hx0 + (nx - hx0) * u + 40 * s * math.sin(math.pi * u), hy0 + (ny - hy0) * u + 60 * s * math.sin(math.pi * u) * (1 - wipe)))
    LN(d, pts, INK, 14 * s); LN(d, pts, (60, 60, 72), 8 * s)
    poly(d, [(nx - 14 * s, ny - 20 * s), (nx + 16 * s, ny - 20 * s), (nx + 16 * s, ny + 14 * s), (nx - 14 * s, ny + 14 * s)], (70, 70, 84), 4 * s)
    LN(d, [(nx + 14 * s, ny - 10 * s), (nx + 40 * s, ny - 24 * s)], (70, 70, 84), 8 * s)


def tint_(col, f):
    return tuple(int(c * f) for c in col)


def draw_barrel(d, x, y, s=1.0, col=(60, 70, 90)):
    poly(d, [(x - 50 * s, y), (x - 50 * s, y - 130 * s), (x + 50 * s, y - 130 * s), (x + 50 * s, y)], col, 6 * s)
    for v in (0.3, 0.7):
        LN(d, [(x - 50 * s, y - 130 * s * v), (x + 50 * s, y - 130 * s * v)], INK, 5 * s)
    E(d, x, y - 130 * s, 50 * s, 12 * s, tint_(col, 1.3) if False else (90, 100, 124), 5 * s)


def draw_tumbleweed(d, x, y, r, ang):
    E(d, x, y, r, r, (196, 160, 104), 5)
    for k in range(6):
        a = ang + k * math.pi / 3
        LN(d, [(x + math.cos(a) * r * 0.2, y + math.sin(a) * r * 0.2), (x + math.cos(a + 1.4) * r * 0.9, y + math.sin(a + 1.4) * r * 0.9)], (150, 116, 70), 5)


def finish_line(d, x, y0, y1, sq=24):
    """vertical checkered strip at x from y0 to y1"""
    n = int((y1 - y0) / sq)
    for i in range(n):
        for j in range(2):
            col = INK if (i + j) % 2 == 0 else C["white"]
            d.rectangle([S(x + j * sq), S(y0 + i * sq), S(x + (j + 1) * sq), S(y0 + (i + 1) * sq)], fill=col)


def road_bg(sky=((150, 214, 255), (226, 244, 255)), horizon=900, lanes=2, top=1050, lane_h=240):
    """returns (img, lane_ys): sky, soft hills, grass and a two-lane track."""
    img = vgrad(SW, SH, *sky).convert("RGBA")
    d = ImageDraw.Draw(img)
    for i, (cx, r, col) in enumerate([(160, 420, (170, 222, 160)), (720, 520, (150, 210, 150)), (1100, 380, (170, 222, 160))]):
        d.ellipse([S(cx - r), S(horizon - r * 0.45), S(cx + r), S(horizon + r * 0.45)], fill=col)
    d.rectangle([0, S(horizon), SW, SH], fill=(140, 204, 130))
    d.rectangle([0, S(top - 30), SW, S(top + lanes * lane_h + 30)], fill=(96, 100, 116))
    for k in range(1, lanes):
        yy = top + k * lane_h
        for xx in range(0, 1080, 120):
            d.rectangle([S(xx), S(yy - 5), S(xx + 60), S(yy + 5)], fill=C["white"])
    d.rectangle([0, S(top - 36), SW, S(top - 24)], fill=C["white"])
    d.rectangle([0, S(top + lanes * lane_h + 24), SW, S(top + lanes * lane_h + 36)], fill=C["white"])
    return img, [top + lane_h * (k + 0.78) for k in range(lanes)]


# a loose 'Europe-ish' cluster of 27 tiles (stylized, not a map)
EU_TILES = [(-3, -3), (-1, -4), (1, -4), (3, -3),
            (-4, -1), (-2, -2), (0, -2), (2, -2), (4, -1),
            (-5, 1), (-3, 0), (-1, 0), (1, 0), (3, 0), (5, 1),
            (-4, 2), (-2, 2), (0, 2), (2, 2), (4, 3),
            (-3, 4), (-1, 4), (1, 4), (3, 5),
            (-2, 6), (0, 6), (2, 7)]


def eu_board(d, cx, cy, lit, lt=0.0, step=74, lit_col=(80, 210, 130), off_col=(226, 222, 236), order=None, pop_t=None):
    """27 rounded tiles; the first `lit` (in `order`) are green with a tiny car icon. pop_t(i)->0..1 pops each."""
    order = order or list(range(27))
    rank = {k: i for i, k in enumerate(order)}
    for k, (gx, gy) in enumerate(EU_TILES):
        x = cx + gx * step * 0.62; y = cy + gy * step * 0.62
        on = rank[k] < lit
        sc = 1.0
        if on and pop_t:
            sc = 1 + 0.25 * math.sin(math.pi * clamp(pop_t(rank[k])))
        r = step * 0.3 * sc
        y += 3 * math.sin(lt * 2 + k)
        d.rounded_rectangle([S(x - r), S(y - r), S(x + r), S(y + r)], radius=S(10), fill=lit_col if on else off_col, outline=INK, width=int(S(4)))
        if on:
            pts = [(0, -12), (-6, 2), (0, 2), (-3, 12), (6, -2), (0, -2)]
            d.polygon([(S(x + px * 1.2), S(y + py * 1.2)) for px, py in pts], fill=C["yellow"])
