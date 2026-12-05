"""Health / public-health props for Good News Toons (ep022+). Same flat look as toon.py / toon2.py:
bold ink outlines, flat fills, friendly round shapes. Design coords (1080x1920), drawn on the 2x canvas.
Nothing graphic: diseases are shown as soft cartoon germs and icons, never as sick bodies."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK, draw_bacterium
from craft import draw_eyes, tint, rnd

SKINS = [(240, 190, 150), (198, 140, 100), (150, 100, 70), (226, 170, 128), (110, 74, 52), (245, 206, 170)]
SHIRTS = [(255, 140, 50), (90, 170, 240), (60, 190, 120), (255, 110, 150), (255, 206, 60), (150, 120, 240)]
GERM = (150, 120, 190)          # muted purple: never the hero colour


def safe_sticker(im, cy, text, size, bg, fg=None, scale=1.0, rot=0, cx=460, maxw=700):
    """sticker() that shrinks its font until the whole card fits inside x 110..810 (no clipping)."""
    while text_w(text, size) + 88 > maxw and size > 30:
        size -= 2
    sticker(im, cx, cy, text, size, bg, fg=fg or C["ink"], scale=scale, rot=rot)


def draw_token(d, x, y, s=1.0, skin=(240, 190, 150), shirt=(255, 140, 50), grey=0.0, happy=True):
    """one little person icon (head + shoulders) for crowd visual metaphors. grey 0..1 fades it out."""
    def g(c): return tuple(int(v + (225 - v) * grey) for v in c)
    E(d, x, y + 34 * s, 34 * s, 26 * s, g(shirt), 4 * s)
    d.rectangle([S(x - 36 * s), S(y + 36 * s), S(x + 36 * s), S(y + 62 * s)], fill=g(shirt))
    LN(d, [(x - 34 * s, y + 60 * s), (x + 34 * s, y + 60 * s)], g(shirt), 1)
    E(d, x, y, 22 * s, 22 * s, g(skin), 4 * s)
    if s > 0.55 and grey < 0.6:
        E(d, x - 7 * s, y - 2 * s, 2.6 * s, 3.2 * s, INK, 0); E(d, x + 7 * s, y - 2 * s, 2.6 * s, 3.2 * s, INK, 0)
        if happy:
            d.arc([S(x - 8 * s), S(y + 1 * s), S(x + 8 * s), S(y + 12 * s)], 20, 160, fill=INK, width=max(2, int(S(2.4 * s))))


def draw_crowd(d, cx, cy, cols, rows, step, s, t=0.0, lit=None, grey=0.0, seed=0, order=None):
    """grid crowd centred on (cx, cy). lit = how many tokens stay coloured (rest fade grey). Tokens bob gently."""
    n = cols * rows
    lit = n if lit is None else lit
    x0 = cx - (cols - 1) * step / 2; y0 = cy - (rows - 1) * step / 2
    for k in range(n):
        i, j = k % cols, k // cols
        rank = order[k] if order else k
        gr = grey if rank < lit else 1.0
        x = x0 + i * step + (step * 0.25 if j % 2 else 0)
        y = y0 + j * step + 3 * math.sin(t * 2.4 + k * 0.9)
        draw_token(d, x, y, s, SKINS[int(rnd(seed, k) * len(SKINS))], SHIRTS[int(rnd(seed + 7, k) * len(SHIRTS))], gr)


def draw_eye_icon(d, cx, cy, r, open_=1.0, bright=1.0, look=(0.0, 0.0), sparkle_t=None):
    """a big friendly cartoon eye (almond shape, iris, glint). bright 0..1 dims the iris to grey-blue haze."""
    h = r * 0.62 * max(0.06, open_)
    pts = []
    for i in range(24):
        a = math.pi * i / 23
        pts.append((cx - r * math.cos(a), cy - h * math.sin(a)))
    for i in range(24):
        a = math.pi * i / 23
        pts.append((cx + r * math.cos(a), cy + h * math.sin(a)))
    poly(d, pts, (255, 255, 255), 8)
    if open_ > 0.25:
        iris = tuple(int(c * bright + 170 * (1 - bright)) for c in (70, 150, 230))
        ir = min(r * 0.42, h * 0.95)
        ix, iy = cx + look[0] * r * 0.25, cy + look[1] * h * 0.2
        E(d, ix, iy, ir, ir, iris, 6)
        E(d, ix, iy, ir * 0.5, ir * 0.5, INK, 0)
        E(d, ix + ir * 0.32, iy - ir * 0.34, ir * 0.2, ir * 0.2, (255, 255, 255), 0)
        if bright < 1:   # soft haze, not an injury
            for k in range(3):
                E(d, ix - ir * 0.3 + k * ir * 0.3, iy + ir * 0.1, ir * 0.25, ir * 0.25, (210, 215, 225), 0)
    # lashes (upper lid line)
    for k in range(5):
        a = math.pi * (0.2 + 0.15 * k)
        bx, by = cx - r * math.cos(a), cy - h * math.sin(a)
        LN(d, [(bx, by), (bx - 18 * math.cos(a), by - 26 * math.sin(a))], INK, 6)


# stylized (not to scale) outline of Namibia, with the Zambezi strip reaching east at the top. unit coords.
NAMIBIA = [(0.00, 0.00), (0.52, 0.02), (0.60, 0.04), (1.00, 0.00), (1.00, 0.06), (0.66, 0.10), (0.66, 0.30),
           (0.74, 0.30), (0.74, 1.00), (0.56, 1.00), (0.50, 0.96), (0.40, 0.98), (0.30, 0.90), (0.18, 0.62),
           (0.10, 0.36), (0.02, 0.14)]
REGIONS = {"KUNENE": (0.13, 0.12), "ZAMBEZI": (0.90, 0.04)}


def namibia_pts(cx, cy, w, h):
    return [(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in NAMIBIA]


def draw_namibia(d, cx, cy, w, h, fill=(255, 196, 110)):
    poly(d, namibia_pts(cx, cy, w, h), fill, 8)


def region_xy(name, cx, cy, w, h):
    u, v = REGIONS[name]
    return cx - w / 2 + u * w, cy - h / 2 + v * h


def draw_tile(d, cx, cy, size, letter, col, lift=0.0):
    y = cy - lift
    d.rounded_rectangle([S(cx - size / 2 + 8), S(y - size / 2 + 12), S(cx + size / 2 + 8), S(y + size / 2 + 12)], radius=S(size * 0.18), fill=INK)
    d.rounded_rectangle([S(cx - size / 2), S(y - size / 2), S(cx + size / 2), S(y + size / 2)], radius=S(size * 0.18), fill=col, outline=INK, width=int(S(7)))
    text_center(d, cx, y, letter, int(size * 0.62), fill=C["white"], stroke=4, stroke_fill=INK)


def icon_cross(d, cx, cy, r, col=(240, 80, 90)):
    E(d, cx, cy, r, r, (255, 255, 255), 6)
    a, b = r * 0.22, r * 0.62
    poly(d, [(cx - a, cy - b), (cx + a, cy - b), (cx + a, cy - a), (cx + b, cy - a), (cx + b, cy + a), (cx + a, cy + a),
             (cx + a, cy + b), (cx - a, cy + b), (cx - a, cy + a), (cx - b, cy + a), (cx - b, cy - a), (cx - a, cy - a)], col, 4)


def icon_pill(d, cx, cy, r, ang=-0.6):
    """two-tone capsule."""
    ca, sa = math.cos(ang), math.sin(ang)
    L, w = r * 0.55, r * 0.5
    p0, p1, p2 = (cx - ca * L, cy - sa * L), (cx, cy), (cx + ca * L, cy + sa * L)
    thick(d, [p0, p1], (255, 255, 255), w, 5)
    thick(d, [p1, p2], (255, 140, 50), w, 5)
    LN(d, [(cx - sa * w * 0.5, cy + ca * w * 0.5), (cx + sa * w * 0.5, cy - ca * w * 0.5)], INK, 4)


def icon_wash(d, cx, cy, r, t=0.0):
    """a smiling face with water drops = facial cleanliness."""
    E(d, cx, cy + r * 0.1, r * 0.62, r * 0.66, (198, 140, 100), 5)
    E(d, cx - r * 0.22, cy, r * 0.07, r * 0.09, INK, 0); E(d, cx + r * 0.22, cy, r * 0.07, r * 0.09, INK, 0)
    d.arc([S(cx - r * 0.22), S(cy + r * 0.1), S(cx + r * 0.22), S(cy + r * 0.38)], 20, 160, fill=INK, width=int(S(4)))
    for k in range(3):
        u = (t * 0.9 + k / 3) % 1
        x = cx - r * 0.55 + k * r * 0.55; y = cy - r * 0.95 + u * r * 0.5
        a = 1 - u
        if a > 0.1:
            draw_drop(d, x, y, r * 0.13 * (0.6 + 0.4 * a), (90, 180, 255))


def icon_tap(d, cx, cy, r, t=0.0):
    """a clean-water tap over a basin = environmental improvement."""
    d.rounded_rectangle([S(cx - r * 0.75), S(cy - r * 0.55), S(cx + r * 0.05), S(cy - r * 0.3)], radius=S(8), fill=(190, 200, 215), outline=INK, width=int(S(5)))
    d.rounded_rectangle([S(cx - r * 0.12), S(cy - r * 0.55), S(cx + r * 0.12), S(cy - r * 0.1)], radius=S(6), fill=(190, 200, 215), outline=INK, width=int(S(5)))
    d.rounded_rectangle([S(cx - r * 0.45), S(cy - r * 0.78), S(cx - r * 0.25), S(cy - r * 0.55)], radius=S(4), fill=(240, 80, 90), outline=INK, width=int(S(4)))
    for k in range(2):
        u = (t * 1.2 + k / 2) % 1
        draw_drop(d, cx, cy - r * 0.02 + u * r * 0.45, r * 0.1, (90, 180, 255))
    d.chord([S(cx - r * 0.7), S(cy + r * 0.05), S(cx + r * 0.7), S(cy + r * 0.85)], 0, 180, fill=(120, 200, 240), outline=INK, width=int(S(5)))


def draw_bottle(d, x, y, s=1.0, label_col=(255, 255, 255)):
    """medicine bottle (feet at y). generic, no brand."""
    k = 100 * s
    d.rounded_rectangle([S(x - 0.42 * k), S(y - 1.2 * k), S(x + 0.42 * k), S(y)], radius=S(0.16 * k), fill=(255, 170, 70), outline=INK, width=int(S(6 * s)))
    d.rounded_rectangle([S(x - 0.48 * k), S(y - 1.5 * k), S(x + 0.48 * k), S(y - 1.18 * k)], radius=S(0.08 * k), fill=(255, 255, 255), outline=INK, width=int(S(6 * s)))
    d.rounded_rectangle([S(x - 0.34 * k), S(y - 0.95 * k), S(x + 0.34 * k), S(y - 0.3 * k)], radius=S(0.06 * k), fill=label_col, outline=INK, width=int(S(4 * s)))
    icon_cross(d, x, y - 0.62 * k, 0.22 * k)


def draw_hand(d, x, y, s=1.0, facing=1, skin=(198, 140, 100), sleeve=(90, 170, 240)):
    """a cartoon hand+forearm entering from the side; (x, y) = palm centre."""
    k = 100 * s; f = facing
    thick(d, [(x - f * 2.4 * k, y + 0.5 * k), (x - f * 0.5 * k, y + 0.1 * k)], sleeve, 0.7 * k, 6 * s)
    E(d, x, y, 0.42 * k, 0.32 * k, skin, 6 * s)
    E(d, x + f * 0.25 * k, y - 0.28 * k, 0.12 * k, 0.2 * k, skin, 5 * s)


def draw_clipboard(d, x, y, s=1.0, ticks=3):
    k = 100 * s
    d.rounded_rectangle([S(x - 0.45 * k), S(y - 0.6 * k), S(x + 0.45 * k), S(y + 0.6 * k)], radius=S(0.06 * k), fill=(190, 140, 90), outline=INK, width=int(S(5 * s)))
    d.rectangle([S(x - 0.36 * k), S(y - 0.48 * k), S(x + 0.36 * k), S(y + 0.5 * k)], fill=(255, 255, 255))
    for i in range(3):
        yy = y - 0.28 * k + i * 0.28 * k
        LN(d, [(x - 0.05 * k, yy), (x + 0.28 * k, yy)], (170, 170, 190), 4 * s)
        if i < ticks:
            LN(d, [(x - 0.3 * k, yy), (x - 0.22 * k, yy + 0.07 * k), (x - 0.1 * k, yy - 0.08 * k)], (60, 190, 120), 6 * s)


def draw_badge(d, cx, cy, r, col=(60, 190, 120), t=0.0):
    """round rosette with a big check mark."""
    for i in range(16):
        a = i / 16 * 2 * math.pi + t * 0.3
        E(d, cx + math.cos(a) * r * 0.92, cy + math.sin(a) * r * 0.92, r * 0.2, r * 0.2, tint(col, 0.8), 0)
    E(d, cx, cy, r, r, col, 8)
    LN(d, [(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.35), (cx + r * 0.5, cy - r * 0.35)], (255, 255, 255), r * 0.18)


def draw_germ(d, x, y, s=1.0, t=0.0, fade=0.0, open_=1.0, ang=0.0):
    """the series' friendly trachoma germ: muted purple rod (toon2.draw_bacterium). fade 0..1 shrinks + pales it away."""
    if fade >= 0.98: return
    col = tuple(int(c + (245 - c) * fade) for c in GERM)
    draw_bacterium(d, x, y, s * (1 - 0.7 * fade), ang=ang, col=col, t=t, open_=open_)


def draw_poof(d, x, y, u, r=120, col=(255, 255, 255)):
    """little puff ring for something disappearing; u 0..1."""
    if not 0 < u < 1: return
    for i in range(8):
        a = i / 8 * 2 * math.pi
        rr = r * (0.4 + 0.8 * ease_out(u))
        q = r * 0.22 * (1 - u)
        if q > 1:
            E(d, x + math.cos(a) * rr, y + math.sin(a) * rr, q, q, col, 3)
