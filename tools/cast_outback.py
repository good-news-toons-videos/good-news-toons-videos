"""Outback cast and sets for Good News Toons (ep024 Wooleen Station; reusable for any Australian story).
Flat-cartoon look of toon.py/toon2.py: ink outlines, flat fills, round friendly shapes. Design coords (1080x1920), 2x canvas.
Everything is a pure function of its arguments (time passed in), so stills and re-renders match."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK
import craft
from craft import draw_eyes, tint, rnd

OUT = dict(earth=(214, 112, 70), earth_d=(176, 84, 54), earth_l=(236, 150, 96), mesa=(196, 116, 92), mesa_far=(222, 160, 140),
           mulga=(112, 150, 96), mulga_d=(84, 120, 74), green=(122, 186, 98), sky1=(150, 206, 240), sky2=(255, 226, 190),
           dingo=(222, 150, 72), dingo_l=(250, 226, 190), bilby=(170, 168, 190), bilby_ear=(240, 170, 190),
           numbat=(196, 104, 62), numbat_d=(70, 50, 44), lake=(110, 186, 214))

_BG = {}


def _bg_base(kind):
    """cached outback backdrops: 'bare' (overgrazed red earth) or 'green' (recovered)."""
    if kind in _BG:
        return _BG[kind]
    img = vgrad(SW, SH, OUT["sky1"], OUT["sky2"]).convert("RGBA")
    d = ImageDraw.Draw(img)
    # far mesas (flat-topped hills)
    for x0, w, h, col in ((-80, 420, 120, OUT["mesa_far"]), (300, 300, 90, OUT["mesa_far"]), (640, 520, 140, OUT["mesa_far"])):
        poly(d, [(x0, 1120), (x0 + 60, 1120 - h), (x0 + w - 60, 1120 - h), (x0 + w, 1120)], col, 4)
    green = kind == "green"
    ground = OUT["earth_l"] if not green else (196, 150, 90)
    d.rectangle([0, S(1110), SW, SH], fill=ground)
    wavy_band(d, 1110, 10, 340, 0.3, ground)
    # ground texture: stones (bare) or grass tufts (green)
    for i in range(46):
        x = rnd(31, i) * 1080; y = 1150 + rnd(32, i) ** 1.4 * 760
        if green:
            for k in range(3):
                LN(d, [(x + k * 8 - 8, y), (x + k * 10 - 12, y - 18 - 6 * k)], OUT["green"], 5)
        else:
            E(d, x, y, 16 + 10 * rnd(33, i), 6 + 3 * rnd(34, i), OUT["earth"], 0)
    if green:
        for i in range(14):
            x = rnd(41, i) * 1080; y = 1180 + rnd(42, i) * 700
            E(d, x, y, 70 + 40 * rnd(43, i), 18, (150, 196, 110), 0)
    _BG[kind] = img
    return img


def outback_bg(green=0.0):
    """backdrop blended from bare (0) to recovered (1)."""
    if green <= 0.001:
        return _bg_base("bare").copy()
    if green >= 0.999:
        return _bg_base("green").copy()
    return Image.blend(_bg_base("bare"), _bg_base("green"), green)


def draw_mulga(d, x, base, s=1.0, t=0.0, seed=0, col=None):
    """a rounded mulga shrub that sways a little."""
    col = col or OUT["mulga"]
    sw = 6 * math.sin(t * 1.3 + seed)
    LN(d, [(x, base), (x + sw * 0.3, base - 60 * s)], (120, 84, 54), 10 * s)
    for i in range(4):
        a = i / 4 * math.pi - math.pi
        E(d, x + sw + math.cos(a) * 46 * s, base - 80 * s + math.sin(a) * 26 * s, 50 * s, 34 * s, tint(col, 0.9 + 0.1 * (i % 2)), 5)
    E(d, x + sw, base - 100 * s, 54 * s, 38 * s, col, 5)


def draw_windmill(d, x, base, s=1.0, t=0.0):
    """farm windmill; blades turn slowly (well under 1 turn/s, no strobing)."""
    top = base - 330 * s
    LN(d, [(x - 50 * s, base), (x, top)], INK, 10 * s); LN(d, [(x + 50 * s, base), (x, top)], INK, 10 * s)
    LN(d, [(x - 34 * s, base - 110 * s), (x + 34 * s, base - 110 * s)], INK, 6 * s)
    a0 = t * 1.6
    for i in range(8):
        a = a0 + i * math.pi / 4
        poly(d, [(x, top), (x + math.cos(a) * 90 * s, top + math.sin(a) * 90 * s),
                 (x + math.cos(a + 0.28) * 90 * s, top + math.sin(a + 0.28) * 90 * s)], (236, 236, 244), 3)
    E(d, x, top, 12 * s, 12 * s, (200, 60, 60), 4)
    poly(d, [(x + 10 * s, top - 8 * s), (x + 110 * s, top - 22 * s), (x + 110 * s, top + 8 * s), (x + 10 * s, top + 8 * s)], (236, 236, 244), 4)


def draw_homestead(d, x, base, s=1.0, t=0.0):
    """corrugated-roof homestead with a veranda and a windmill beside it."""
    d.rectangle([S(x - 170 * s), S(base - 150 * s), S(x + 170 * s), S(base)], fill=(246, 232, 206), outline=INK, width=int(S(6)))
    poly(d, [(x - 210 * s, base - 140 * s), (x, base - 250 * s), (x + 210 * s, base - 140 * s)], (150, 170, 180), 6)
    for k in range(-4, 5):
        LN(d, [(x + k * 40 * s, base - 140 * s - (4 - abs(k)) * 24 * s), (x + k * 46 * s, base - 145 * s)], (120, 140, 150), 3)
    d.rectangle([S(x - 30 * s), S(base - 90 * s), S(x + 30 * s), S(base)], fill=(150, 96, 60), outline=INK, width=int(S(5)))
    for wx in (-110, 90):
        d.rectangle([S(x + wx * s), S(base - 110 * s), S(x + (wx + 50) * s), S(base - 60 * s)], fill=(140, 200, 240), outline=INK, width=int(S(5)))
    draw_windmill(d, x + 290 * s, base, 0.8 * s, t)


def draw_lake(d, cx, cy, w, h, t=0.0):
    E(d, cx, cy, w, h, OUT["lake"], 6)
    for i in range(4):
        y = cy - h * 0.4 + i * h * 0.25
        x = cx - w * 0.5 + (i * 97 + t * 30) % (w * 0.8)
        LN(d, [(x, y), (x + 50, y)], (200, 236, 250), 5)


def draw_duck(d, x, y, s=1.0, t=0.0, facing=1, seed=0):
    bob = 4 * math.sin(t * 2.4 + seed)
    f = facing
    E(d, x, y + bob, 30 * s, 16 * s, (140, 110, 80), 4)
    E(d, x + f * 24 * s, y - 18 * s + bob, 13 * s, 13 * s, (60, 110, 80), 4)
    poly(d, [(x + f * 34 * s, y - 20 * s + bob), (x + f * 50 * s, y - 16 * s + bob), (x + f * 34 * s, y - 12 * s + bob)], (240, 180, 60), 2)


def draw_sign(d, x, base, s=1.0, text1="WOOLEEN STATION", text2="WILDLIFE SANCTUARY", flip=0.0, col2=None):
    """boundary sign on two posts. flip 0..1 turns the board over (squashes to a line at 0.5, then shows text2)."""
    w, h = 400 * s, 150 * s
    for px in (-w * 0.38, w * 0.38):
        d.rectangle([S(x + px - 12 * s), S(base - 260 * s), S(x + px + 12 * s), S(base)], fill=(130, 90, 60), outline=INK, width=int(S(5)))
    sq = abs(math.cos(clamp(flip) * math.pi))
    cy = base - 250 * s
    hh = max(6, h * sq) / 2
    second = flip >= 0.5
    fill = (col2 or (90, 190, 120)) if second else (238, 214, 170)
    d.rounded_rectangle([S(x - w / 2), S(cy - hh), S(x + w / 2), S(cy + hh)], radius=S(16), fill=fill, outline=INK, width=int(S(7)))
    if sq > 0.35:
        txt = text2 if second else text1
        words = txt.split()
        size = 44 * s
        while text_w(max(words, key=len), size) > w * 0.86 and size > 10: size -= 1
        for k, wd in enumerate(words):
            yy = cy + (k - (len(words) - 1) / 2) * size * 1.05 * sq
            if abs(yy - cy) < hh - size * 0.3 or len(words) == 1:
                text_center(d, x, yy, wd, size, fill=C["white"] if second else INK)


def wa_outline(cx, cy, s=1.0):
    """stylized (illustrative) Western Australia outline: points in design coords."""
    pts = [(-260, -430), (-120, -470), (40, -520), (150, -470), (250, -500), (250, 470), (120, 430), (-40, 470),
           (-180, 480), (-250, 420), (-235, 250), (-290, 80), (-330, -100), (-360, -250), (-310, -380)]
    return [(cx + px * s, cy + py * s) for px, py in pts]


def draw_wa_map(d, cx, cy, s=1.0, fill=(240, 200, 150), sea=None):
    poly(d, wa_outline(cx, cy, s), fill, 7)
    return {"perth": (cx - 238 * s, cy + 300 * s), "wooleen": (cx - 250 * s, cy + 40 * s)}


def draw_pin(d, x, y, s=1.0, col=C["pink"]):
    poly(d, [(x - 26 * s, y - 50 * s), (x, y), (x + 26 * s, y - 50 * s)], col, 5)
    E(d, x, y - 58 * s, 32 * s, 32 * s, col, 5)
    E(d, x, y - 58 * s, 12 * s, 12 * s, C["white"], 0)


def draw_dashed(d, a, b, prog_=1.0, col=INK, w=8, dash=26):
    (x0, y0), (x1, y1) = a, b
    L = math.hypot(x1 - x0, y1 - y0) * clamp(prog_)
    n = int(L // dash)
    ux, uy = (x1 - x0) / max(1e-6, math.hypot(x1 - x0, y1 - y0)), (y1 - y0) / max(1e-6, math.hypot(x1 - x0, y1 - y0))
    for i in range(0, n, 2):
        LN(d, [(x0 + ux * i * dash, y0 + uy * i * dash), (x0 + ux * min(L, (i + 1) * dash), y0 + uy * min(L, (i + 1) * dash))], col, w)


def draw_gift(d, x, y, s=1.0, open_=0.0, col=(255, 110, 150), ribbon=(255, 206, 60)):
    """gift box; open_ lifts the lid and lets a heart float out."""
    d.rectangle([S(x - 110 * s), S(y - 150 * s), S(x + 110 * s), S(y)], fill=col, outline=INK, width=int(S(7)))
    d.rectangle([S(x - 18 * s), S(y - 150 * s), S(x + 18 * s), S(y)], fill=ribbon, outline=INK, width=int(S(4)))
    ly = y - 150 * s - 70 * s * ease_out(open_)
    rot = 0.25 * ease_out(open_)
    lid = [(-130, -40), (130, -40), (130, 0), (-130, 0)]
    lp = [(x + px * s * math.cos(rot) - py * s * math.sin(rot), ly + px * s * math.sin(rot) + py * s * math.cos(rot)) for px, py in lid]
    poly(d, lp, tint(col, 1.1), 7)
    if open_ > 0.2:
        hs = 60 * s * ease_out((open_ - 0.2) / 0.8)
        draw_heart(d, x, y - 200 * s - 40 * s * ease_out((open_ - 0.2) / 0.8), hs, C["pink"])
    else:
        E(d, lp[0][0] * 0.5 + lp[1][0] * 0.5 - 30 * s, ly - 50 * s, 34 * s, 22 * s, ribbon, 4)
        E(d, lp[0][0] * 0.5 + lp[1][0] * 0.5 + 30 * s, ly - 50 * s, 34 * s, 22 * s, ribbon, 4)


def draw_dingo(d, x, y, s=1.0, facing=1, phase=0.0, walk=1.0, open_=1.0, expr="happy"):
    """friendly ginger dingo trotting (x, y = between the feet)."""
    f = facing
    def P(px, py): return (x + f * px * s, y + py * s)
    body_y = -110 - 6 * abs(math.sin(phase * 2)) * walk
    # legs (trot: diagonal pairs)
    for k, (lx, ph) in enumerate(((-55, 0), (-35, math.pi), (45, math.pi), (65, 0))):
        sw = 24 * math.sin(phase * 2 + ph) * walk
        thick(d, [P(lx, body_y + 20), P(lx + sw, -8)], OUT["dingo"] if k % 2 else tint(OUT["dingo"], 0.9), 18 * s, 5)
        E(d, *P(lx + sw + 6, -6), 13 * s, 8 * s, OUT["dingo_l"], 4)
    # tail (curled up, wagging)
    wag = 10 * math.sin(phase * 3)
    thick(d, [P(-85, body_y - 5), P(-120, body_y - 40 + wag), P(-108, body_y - 75 + wag)], OUT["dingo"], 22 * s, 5)
    E(d, *P(-108, body_y - 78 + wag), 12 * s, 12 * s, OUT["dingo_l"], 4)
    E(d, *P(0, body_y), 100 * s, 46 * s, OUT["dingo"], 6)
    E(d, *P(10, body_y + 16), 60 * s, 22 * s, OUT["dingo_l"], 0)
    hx, hy = 92, body_y - 50 + 4 * math.sin(phase * 2) * walk
    # ears
    for ex in (-18, 14):
        poly(d, [P(hx + ex - 16, hy - 30), P(hx + ex, hy - 78), P(hx + ex + 16, hy - 30)], OUT["dingo"], 5)
    E(d, *P(hx, hy), 50 * s, 44 * s, OUT["dingo"], 6)
    E(d, *P(hx + 44, hy + 14), 34 * s, 22 * s, OUT["dingo_l"], 5)
    E(d, *P(hx + 72, hy + 6), 9 * s, 7 * s, INK, 0)
    ex_, ey_ = P(hx + 10, hy - 10)
    draw_eyes(d, ex_, ey_, 9 * s, open_=open_, look=(0.6 * f, 0), expr=expr)


def draw_bilby(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, sil=0.0, hop=0.0):
    """cute bilby: long pink-lined ears, pointy snout, black-and-white tail. sil 1 = dark silhouette, 0 = full colour."""
    f = facing
    def P(px, py): return (x + f * px * s, y + py * s - hop * 40 * s)
    fur = tint(OUT["bilby"], 1.0)
    if sil > 0:
        fur = tuple(int(c * (1 - sil) + 70 * sil) for c in fur)
    ear_in = OUT["bilby_ear"] if sil < 0.5 else fur
    tw = 6 * math.sin(t * 3)
    thick(d, [P(-60, -40), P(-110, -30), P(-140, -10)], fur, 16 * s, 5)
    E(d, *P(-146, -8), 14 * s, 10 * s, (250, 250, 250) if sil < 0.5 else fur, 4)
    E(d, *P(0, -60), 70 * s, 54 * s, fur, 6)
    for ex, a in ((-12, -0.25), (14, 0.05)):
        bx, by = P(30 + ex, -120)
        tip = P(30 + ex + 30 * math.sin(a) + tw * 0.3, -230)
        poly(d, [(bx - 20 * s, by), tip, (bx + 20 * s, by)], fur, 5)
        poly(d, [(bx - 10 * s, by - 10 * s), (tip[0], tip[1] + 30 * s), (bx + 10 * s, by - 10 * s)], ear_in, 0)
    E(d, *P(38, -96), 44 * s, 38 * s, fur, 6)
    poly(d, [P(66, -110), P(120, -86), P(66, -76)], fur, 5)
    E(d, *P(120, -86), 7 * s, 6 * s, (230, 120, 150), 0)
    for lx in (-30, 30):
        E(d, *P(lx, -6), 22 * s, 10 * s, tint(fur, 0.9), 4)
    if sil < 0.6:
        ex_, ey_ = P(46, -104)
        draw_eyes(d, ex_, ey_, 7 * s, open_=open_, look=(0.6 * f, 0))


def draw_numbat(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, sil=0.0, walk=0.0):
    """cute numbat: rusty body with white stripes on the back, bushy tail, eye stripe."""
    f = facing
    def P(px, py): return (x + f * px * s, y + py * s)
    fur = OUT["numbat"]
    if sil > 0:
        fur = tuple(int(c * (1 - sil) + 70 * sil) for c in fur)
    tail_up = 0.5 + 0.5 * math.sin(t * 2)
    for i in range(5):   # bushy tail
        E(d, *P(-110 - i * 14, -60 - i * 22 - tail_up * 10), 26 * s, 20 * s, tint(fur, 1.15) if sil < 0.5 else fur, 4)
    for k, lx in enumerate((-50, -20, 40, 66)):
        sw = 10 * math.sin(t * 8 + k * math.pi) * walk
        E(d, *P(lx + sw, -8), 14 * s, 10 * s, tint(fur, 0.8), 4)
    E(d, *P(0, -48), 90 * s, 40 * s, fur, 6)
    if sil < 0.5:
        for i in range(5):
            sx = -70 + i * 22
            LN(d, [P(sx, -80), P(sx + 6, -54)], (250, 244, 230), 8 * s)
    E(d, *P(92, -62), 40 * s, 30 * s, fur, 6)
    poly(d, [P(118, -74), P(160, -56), P(118, -46)], fur, 5)
    E(d, *P(160, -56), 6 * s, 5 * s, INK, 0)
    poly(d, [P(70, -88), P(84, -112), P(98, -88)], fur, 4)
    if sil < 0.5:
        LN(d, [P(82, -68), P(140, -64)], INK, 6 * s)
        ex_, ey_ = P(106, -68)
        draw_eyes(d, ex_, ey_, 7 * s, open_=open_, look=(0.6 * f, 0))


def draw_bird_small(d, x, y, s=1.0, col=(255, 200, 80), flap=0.0, facing=1):
    """little flying bird for flocks; flap is a phase."""
    f = facing
    wy = 22 * math.sin(flap) * s
    poly(d, [(x - 6 * s * f, y), (x - 34 * s * f, y - 10 * s - wy), (x + 4 * s * f, y - 6 * s)], tint(col, 0.85), 3)
    E(d, x, y, 22 * s, 13 * s, col, 4)
    E(d, x + 20 * s * f, y - 8 * s, 10 * s, 10 * s, col, 4)
    poly(d, [(x + 28 * s * f, y - 10 * s), (x + 40 * s * f, y - 7 * s), (x + 28 * s * f, y - 4 * s)], (250, 170, 60), 2)
    poly(d, [(x + 6 * s * f, y), (x - 24 * s * f, y - 14 * s + wy), (x + 12 * s * f, y - 4 * s)], col, 3)


def draw_gate(d, cx, base, open_=0.0, s=1.0):
    """farm gate between two posts; open_ swings both halves open (drawn as foreshortening)."""
    for px in (-230, 230):
        d.rectangle([S(cx + px * s - 18 * s), S(base - 260 * s), S(cx + px * s + 18 * s), S(base)], fill=(130, 90, 60), outline=INK, width=int(S(6)))
    for side in (-1, 1):
        hinge = cx + side * 212 * s
        wv = 205 * s * math.cos(ease_in_out(open_) * math.pi * 0.45)
        tip = hinge - side * wv
        for k in range(4):
            yy = base - 60 * s - k * 45 * s
            LN(d, [(hinge, yy), (tip, yy)], (236, 236, 240), 10 * s)
        LN(d, [(hinge, base - 60 * s), (tip, base - 195 * s)], (236, 236, 240), 8 * s)
        LN(d, [(tip, base - 50 * s), (tip, base - 205 * s)], (200, 200, 210), 10 * s)


def flock(d, t, n, cx, cy, spread=1.0, seed=5, cols=None, s=1.0, arrive=1.0):
    """n small birds circling around (cx, cy); arrive 0..1 flies them in from the right edge."""
    cols = cols or [(255, 200, 80), (255, 120, 150), (120, 200, 255), (150, 220, 120), (250, 250, 250), (200, 150, 255)]
    for i in range(n):
        a = rnd(seed, i) * 6.283 + t * (0.25 + 0.2 * rnd(seed + 1, i))
        r = (120 + 300 * rnd(seed + 2, i)) * spread
        tx, ty = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.45
        u = ease_out(clamp(arrive * 1.4 - rnd(seed + 3, i) * 0.4))
        x = 1250 + (tx - 1250) * u; y = ty - 200 * (1 - u)
        draw_bird_small(d, x, y, s * (0.7 + 0.4 * rnd(seed + 4, i)), cols[i % len(cols)], flap=t * 9 + i, facing=-1 if math.sin(a) > 0 else 1)
