"""Snake + natural-history-collection cast for Good News Toons (ep029 garter snake; reusable for any reptile /
museum-specimen / cloud-forest story). Flat look of toon.py/toon2.py: ink outlines, flat fills, friendly faces.
Design coords (1080x1920) on the 2x canvas. Every function is a pure function of its arguments (t = seconds).

draw_snake(d, path, s, ...)          friendly garter snake along a path of points (head first); bold pale back stripe
slither_path(x, y, L, facing, t)     travelling-sine path for a snake gliding along the ground
coil_path(x, y, s, rise, lean, t)    coiled body with a raised neck (sitting in a jar / posing)
draw_jar(d, x, y, s, part, tag)      specimen jar: part="back" (fluid) before the snake, "front" (glass, lid, tag) after
draw_shelves(d, t, y0, rows)         museum collection shelves full of jars (muted, background)
draw_student(d, x, y, s, facing, t, arms_up, lens_rot)  person holding a magnifier in the near hand (computed)
draw_calipers(d, x, y, w, open_)     sliding calipers
draw_lineup(d, t, x0, y0, hi)        5 related garter-snake "cousins" in rows + the new one (hi 0..1 highlights it)
draw_dna_bar(d, x, y, w, frac)       a "5% different" bar
cloudforest_bg(mist)                 cached misty cloud-forest backdrop (layered hills, mist bands)
draw_tree_fern(d, x, base, h, t, seed)
draw_volcano(d, cx, base, w, h)      snowy-peaked volcano silhouette (Pico de Orizaba)
draw_name_tag(img, cx, cy, w, name, rot)   "HELLO my name is" badge (drawn at design coords on the 2x canvas)
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
import craft
from craft import draw_eyes, rnd, tint

SNK = dict(body=(74, 112, 84), dark=(48, 76, 58), stripe=(250, 228, 140), side=(206, 196, 120), belly=(232, 224, 170),
           tongue=(230, 70, 90), fluid=(214, 236, 214), fluid_d=(188, 218, 196), glass=(236, 248, 250), lid=(196, 150, 96),
           tag=(250, 240, 214), wood=(150, 104, 70), wood_d=(118, 80, 54), forest1=(170, 210, 190), forest2=(110, 170, 130),
           forest3=(66, 132, 96), fern=(70, 150, 90), fern_d=(50, 110, 70), mist=(236, 244, 240))
COUSINS = [((150, 120, 80), (240, 210, 120)), ((70, 90, 110), (230, 200, 90)), ((110, 70, 60), (240, 170, 110)),
           ((60, 100, 70), (200, 230, 150)), ((120, 110, 70), (250, 236, 180))]


# ======================================================================= snake
def slither_path(x, y, L=520, facing=1, t=0.0, amp=26, waves=1.6, speed=5.0, n=48):
    """head at (x, y), body trailing behind (opposite to facing) with a travelling sine wave."""
    pts = []
    for i in range(n):
        u = i / (n - 1)
        a = amp * min(1.0, u * 4) * (1 - 0.35 * u)
        pts.append((x - facing * u * L, y + a * math.sin(2 * math.pi * waves * u - t * speed)))
    return pts


def coil_path(x, y, s=1.0, rise=1.0, lean=0.0, t=0.0, n=60, sway=1.0):
    """coiled body sitting on (x, y) with the neck raised `rise` (0 = flat coil) and leaning `lean` (-1..1).
    Returns points head first."""
    k = 100 * s
    pts = []
    # neck: from coil top up to the head (gentle S curve, swaying)
    for i in range(16):
        u = i / 15                      # 0 = head, 1 = neck base
        hx = x + lean * 0.55 * k * (1 - u) + 0.12 * k * math.sin(u * 3.0 + t * 1.6) * sway * (1 - u)
        hy = y - 0.55 * k - (1.45 * k * rise) * (1 - u) * (0.6 + 0.4 * (1 - u))
        pts.append((hx, hy))
    # coil: an ellipse spiral around the base, two turns, shrinking outward-in
    for i in range(1, n - 15):
        u = i / (n - 16)
        ang = -math.pi / 2 + u * 2 * math.pi * 1.6
        rx = (0.55 + 0.35 * u) * k; ry = (0.22 + 0.12 * u) * k
        pts.append((x + rx * math.cos(ang), y - 0.3 * k + ry * math.sin(ang) + 0.1 * k * u))
    return pts


def draw_snake(d, pts, s=1.0, open_=1.0, expr="happy", tongue=0.0, body=None, stripe=None, look=(0.6, 0.0), facing=None,
               hat=False):
    """draw a snake along pts (head first). Thick ink outline -> body -> pale stripe, tapering to the tail.
    tongue 0..1 flicks the forked tongue out; expr happy|joy|wow; facing auto from the first segment."""
    body = body or SNK["body"]; stripe = stripe or SNK["stripe"]
    k = 100 * s
    n = len(pts)
    def rad(i):
        u = i / (n - 1)
        return 0.2 * k * (1 - 0.8 * u ** 1.6) + 0.014 * k
    # densify for smooth circles
    dense = []
    for i in range(n - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        seg = max(1, int(math.hypot(x1 - x0, y1 - y0) / (3 * s + 1)))
        for j in range(seg):
            v = j / seg
            dense.append((x0 + (x1 - x0) * v, y0 + (y1 - y0) * v, rad(i + v)))
    dense.append((pts[-1][0], pts[-1][1], rad(n - 1)))
    ow = 6 * s
    for x, y, r in reversed(dense):
        d.ellipse([S(x - r - ow), S(y - r - ow), S(x + r + ow), S(y + r + ow)], fill=INK)
    for idx, (x, y, r) in enumerate(reversed(dense)):
        d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=body)
    # side spots (checker) every so often, then the bold stripe
    for idx in range(6, len(dense) - 6, 9):
        x, y, r = dense[idx]
        d.ellipse([S(x - r * 0.28), S(y + r * 0.3), S(x + r * 0.28), S(y + r * 0.75)], fill=tint(body, 0.7))
    for x, y, r in reversed(dense[4:]):
        rr = r * 0.34
        d.ellipse([S(x - rr), S(y - r * 0.42 - rr), S(x + rr), S(y - r * 0.42 + rr)], fill=stripe)
    # head
    hx, hy = pts[0]
    nx, ny = pts[min(3, n - 1)]
    f = facing if facing is not None else (1 if hx >= nx else -1)
    hr = 0.3 * k
    E(d, hx, hy, hr * 1.15, hr * 0.85, body, 6 * s)
    E(d, hx - f * 0.02 * k, hy - 0.11 * k, hr * 0.42, hr * 0.16, stripe, 0)
    # tongue
    if tongue > 0.05:
        tl = 0.32 * k * tongue
        tx = hx + f * (hr * 1.1 + tl)
        LN(d, [(hx + f * hr * 1.05, hy + 0.06 * k), (tx, hy + 0.06 * k)], SNK["tongue"], 5 * s)
        LN(d, [(tx, hy + 0.06 * k), (tx + f * 0.06 * k, hy + 0.01 * k)], SNK["tongue"], 4 * s)
        LN(d, [(tx, hy + 0.06 * k), (tx + f * 0.06 * k, hy + 0.11 * k)], SNK["tongue"], 4 * s)
    # face: one big friendly eye pair seen 3/4 (both on the facing side)
    draw_eyes(d, hx + f * 0.08 * k, hy - 0.04 * k, 0.07 * k, open_=open_, look=(f * abs(look[0]), look[1]), gap=0.2 * k, expr=expr)
    d.arc([S(hx + f * 0.1 * k - 0.1 * k), S(hy + 0.02 * k), S(hx + f * 0.1 * k + 0.1 * k), S(hy + 0.14 * k)], 20, 160, fill=INK,
          width=max(2, int(S(4 * s))))
    E(d, hx + f * 0.2 * k, hy + 0.06 * k, 0.04 * k, 0.025 * k, (236, 150, 140), 0)


# ======================================================================= collection: jars and shelves
def draw_jar(d, x, y, s=1.0, part="back", tag="1965", tag_size=None, slosh=0.0):
    """specimen jar standing on (x, y). Draw part='back' before the snake and part='front' after it."""
    k = 100 * s
    w, h = 1.25 * k, 2.6 * k
    if part == "back":
        d.rounded_rectangle([S(x - w / 2), S(y - h), S(x + w / 2), S(y)], radius=S(0.22 * k), fill=SNK["fluid"])
        top = y - h + 0.35 * k + slosh * 0.05 * k
        # fluid surface line
        LN(d, [(x - w / 2 + 6, top + slosh * 6), (x + w / 2 - 6, top - slosh * 6)], SNK["fluid_d"], 6 * s)
        for i in range(5):    # tiny bubbles (fixed)
            bx = x - w * 0.35 + w * 0.7 * rnd(91, i); by = y - 0.3 * k - 1.6 * k * rnd(92, i)
            E(d, bx, by, 0.04 * k, 0.04 * k, (236, 248, 240), 2 * s)
        return
    # front: glass outline, highlights, lid, tag
    d.rounded_rectangle([S(x - w / 2), S(y - h), S(x + w / 2), S(y)], radius=S(0.22 * k), outline=INK, width=int(S(7 * s)))
    LN(d, [(x - w * 0.36, y - h + 0.5 * k), (x - w * 0.36, y - 0.5 * k)], (255, 255, 255), 10 * s)
    LN(d, [(x - w * 0.27, y - h + 0.6 * k), (x - w * 0.27, y - h + 1.0 * k)], (255, 255, 255), 6 * s)
    d.rounded_rectangle([S(x - w / 2 - 0.08 * k), S(y - h - 0.32 * k), S(x + w / 2 + 0.08 * k), S(y - h + 0.04 * k)],
                        radius=S(0.08 * k), fill=SNK["lid"], outline=INK, width=int(S(6 * s)))
    for i in range(1, 5):
        xx = x - w / 2 + i * w / 5
        LN(d, [(xx, y - h - 0.26 * k), (xx, y - h - 0.02 * k)], tint(SNK["lid"], 0.75), 4 * s)
    if tag:
        tw, th = 0.8 * k, 0.42 * k
        ty = y - 0.55 * k
        d.rounded_rectangle([S(x - tw / 2), S(ty - th / 2), S(x + tw / 2), S(ty + th / 2)], radius=S(0.05 * k), fill=SNK["tag"],
                            outline=INK, width=int(S(4 * s)))
        text_center(d, x, ty, tag, tag_size or int(0.24 * k), fill=INK, path=FONT_XB)


def _mini_coil(d, x, y, s, col):
    k = 100 * s
    for r, c in ((0.36, INK), (0.3, col), (0.18, INK), (0.13, tint(col, 1.2))):
        E(d, x, y, r * k, r * 0.7 * k, c, 0)


def draw_shelves(d, t=0.0, y0=520, rows=4, gap=330, jar_s=0.62, seed=5, x_skip=None):
    """wall of collection shelves (back wall + planks + jars with curled specimens), muted background."""
    d.rectangle([0, 0, SW, SH], fill=(214, 204, 186))
    for r in range(rows):
        y = y0 + r * gap
        k = 100 * jar_s
        for i in range(7):
            x = 90 + i * 150 + (40 if r % 2 else 0)
            if x_skip and x_skip[0] < x < x_skip[1] and r == x_skip[2]:
                continue
            sc = jar_s * (0.75 + 0.35 * rnd(seed, r * 10 + i))
            draw_jar(d, x, y, sc, "back")
            _mini_coil(d, x, y - 0.8 * 100 * sc, sc * 1.1, COUSINS[(r + i) % len(COUSINS)][0])
            draw_jar(d, x, y, sc, "front", tag="")
        d.rectangle([S(-10), S(y), S(1090), S(y + 34)], fill=SNK["wood"], outline=INK, width=int(S(6)))
        d.rectangle([S(-10), S(y + 34), S(1090), S(y + 50)], fill=SNK["wood_d"])


# ======================================================================= people + tools
def hand_pos(x, y, s=1.0, facing=1, arms_up=0.0):
    """near-hand position of toon.draw_person (kept in sync with its arm maths)."""
    k = 100 * s
    if arms_up > 0:
        return x + facing * (0.05 + 0.42) * k, y - (1.62 + 0.75 * arms_up) * k
    return x + facing * 0.05 * k, y - 1.07 * k


def draw_student(d, x, y, s=1.0, facing=1, t=0.0, arms_up=0.0, lens_rot=0.0, lens_r=None, body=(90, 130, 210), hair=(80, 50, 30)):
    """a young researcher holding a magnifier in the near hand; the lens sits where the computed hand is."""
    draw_person(d, x, y, s, 0, facing, body=body, hair=hair, arms_up=arms_up, pants=(60, 70, 90))
    hx, hy = hand_pos(x, y, s, facing, arms_up)
    r = lens_r or 46 * s
    # draw_magnifier's handle points at angle 0.8+rot from the lens; aim the handle end at the hand
    # lens sits up and in front of the hand: handle direction (lens -> hand) points down and backwards
    rot = (math.pi - 1.6 - lens_rot) if facing > 0 else lens_rot
    cx, cy = hx - math.cos(0.8 + rot) * r * 1.9, hy - math.sin(0.8 + rot) * r * 1.9
    draw_magnifier(d, cx, cy, r, rot)
    return cx, cy


def draw_calipers(d, x, y, w=420, open_=0.5, s=1.0):
    """steel sliding calipers lying flat: beam from x to x+w, fixed jaw at x, sliding jaw at open_."""
    k = 100 * s
    d.rounded_rectangle([S(x), S(y - 0.18 * k), S(x + w), S(y + 0.18 * k)], radius=S(8), fill=(214, 220, 232), outline=INK, width=int(S(5)))
    for i in range(1, 20):
        xx = x + i * w / 20
        LN(d, [(xx, y - 0.18 * k), (xx, y - (0.04 if i % 5 else -0.02) * k)], INK, 3)
    poly(d, [(x, y + 0.18 * k), (x + 0.3 * k, y + 0.18 * k), (x + 0.3 * k, y + 1.1 * k), (x + 0.1 * k, y + 1.1 * k), (x, y + 0.6 * k)], (196, 204, 220), 5)
    jx = x + 0.3 * k + (w - 0.8 * k) * clamp(open_)
    poly(d, [(jx, y - 0.3 * k), (jx + 0.5 * k, y - 0.3 * k), (jx + 0.5 * k, y + 0.3 * k), (jx + 0.2 * k, y + 1.1 * k), (jx, y + 1.1 * k)], (226, 232, 244), 5)
    return jx


def draw_lineup(d, t, x0=140, y0=700, hi=0.0, n=5, gap=190, L=560, s=0.75, new_at=None, open_=1.0):
    """related garter-snake cousins in rows (high-angle 'specimen tray'); the new species is the last row, highlighted."""
    rows = []
    for i in range(n + 1):
        y = y0 + i * gap
        new = i == n
        body, stripe = (SNK["body"], SNK["stripe"]) if new else COUSINS[i % len(COUSINS)]
        wig = 0.4 + 0.6 * new
        pts = slither_path(x0 + L, y, L, 1, t * wig + i * 0.7, amp=18, waves=1.4, speed=2.5)
        if new and hi > 0.02:
            pill(d, x0 + L / 2 + 20, y, L + 140, 140, tint((255, 236, 150), 1.0), outline=INK, ow=5)
        draw_snake(d, pts, s, open_=open_, body=body, stripe=stripe, expr="happy" if not new else ("joy" if hi > 0.6 else "happy"))
        rows.append((x0 + L, y))
    return rows


def draw_dna_bar(d, x, y, w, frac, diff=0.0, same_col=(120, 200, 140)):
    """comparison bar: fills `frac` in green ('same'), then a pink `diff` slice at the end ('different')."""
    d.rounded_rectangle([S(x), S(y - 30), S(x + w), S(y + 30)], radius=S(30), fill=(236, 236, 244), outline=INK, width=int(S(6)))
    fx = x + w * clamp(frac) * (1 - max(0.0, diff))
    if fx - x > 30:
        d.rounded_rectangle([S(x), S(y - 30), S(fx), S(y + 30)], radius=S(30), fill=same_col, outline=INK, width=int(S(6)))
    if diff > 0.002:
        d.rectangle([S(fx), S(y - 27), S(x + w - 2), S(y + 27)], fill=C["pink"])
        d.rounded_rectangle([S(x), S(y - 30), S(x + w), S(y + 30)], radius=S(30), outline=INK, width=int(S(6)))


# ======================================================================= cloud forest + mountain
_BG = {}


def cloudforest_bg(mist=1.0):
    key = round(mist, 2)
    if key in _BG:
        return _BG[key].copy()
    img = vgrad(SW, SH, (200, 226, 226), (236, 244, 236)).convert("RGBA")
    d = ImageDraw.Draw(img)
    layers = [(980, SNK["forest1"], 40), (1120, SNK["forest2"], 60), (1290, SNK["forest3"], 80)]
    for li, (yb, col, amp) in enumerate(layers):
        pts = [(S(-20), S(1920))]
        for i in range(0, 1121, 40):
            yy = yb - amp * (0.5 + 0.5 * math.sin(i * 0.006 + li * 1.7)) - 30 * rnd(70 + li, i)
            pts.append((S(i), S(yy)))
        pts.append((S(1120), S(1920)))
        d.polygon(pts, fill=col)
        # bumpy tree-crown tops
        for i in range(0, 1121, 70):
            yy = yb - amp * (0.5 + 0.5 * math.sin(i * 0.006 + li * 1.7))
            E(d, i + 20 * rnd(80 + li, i), yy - 10, 52, 36, col, 0)
        # mist band in front of each layer
        if mist > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.rounded_rectangle([S(-100), S(yb - 40), S(1180), S(yb + 40)], radius=S(40), fill=SNK["mist"] + (int(120 * mist),))
            img.alpha_composite(lay); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1450), SW, SH], fill=(96, 150, 92))
    wavy_band(d, 1450, 14, 300, 0.4, (96, 150, 92))
    for i in range(40):
        x = rnd(61, i) * 1080; y = 1480 + rnd(62, i) ** 1.3 * 420
        for kx in range(3):
            LN(d, [(x + kx * 9 - 9, y), (x + kx * 12 - 14, y - 20 - 7 * kx)], (70, 128, 74), 5)
    _BG[key] = img
    return img.copy()


def draw_tree_fern(d, x, base, h=420, t=0.0, seed=0, col=None):
    col = col or SNK["fern"]
    LN(d, [(x, base), (x + 10, base - h)], INK, 34)
    LN(d, [(x, base), (x + 10, base - h)], (120, 86, 60), 24)
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * 0.42
        sw = 0.06 * math.sin(t * 1.3 + i + seed)
        L = h * (0.55 + 0.1 * rnd(seed, i))
        tx, ty = x + 10, base - h
        pts = [(tx + math.cos(a + sw + 0.35 * u * (1 if a > -math.pi / 2 else -1)) * L * u,
                ty + math.sin(a + sw) * L * u + 120 * u * u) for u in (0, 0.25, 0.5, 0.75, 1.0)]
        LN(d, pts, INK, 22)
        LN(d, pts, col, 14)
        for u in (0.3, 0.5, 0.7, 0.9):
            px = tx + math.cos(a + sw) * L * u; py = ty + math.sin(a + sw) * L * u + 120 * u * u
            for sgn in (-1, 1):
                LN(d, [(px, py), (px + sgn * 30 * math.sin(a), py + 26)], tint(col, 0.85), 8)


def draw_volcano(d, cx, base, w=900, h=620, snow=(250, 252, 255), rock=(150, 150, 176)):
    poly(d, [(cx - w / 2, base), (cx - 60, base - h), (cx + 60, base - h), (cx + w / 2, base)], rock, 6)
    sw = 0.32
    poly(d, [(cx - 60 - w * sw * 0.42, base - h + h * sw), (cx - 60, base - h), (cx + 60, base - h),
             (cx + 60 + w * sw * 0.42, base - h + h * sw), (cx + 70, base - h + h * sw * 0.7), (cx, base - h + h * sw),
             (cx - 80, base - h + h * sw * 0.75)], snow, 6)


def draw_name_tag(img, cx, cy, w=520, name="", rot=-6, sub=None):
    """'HELLO my name is' badge pasted at design coords on the 2x canvas (rotated)."""
    h = w * 0.62
    lay = Image.new("RGBA", (int(S(w + 30)), int(S(h + 30))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(12), S(16), S(w + 12), S(h + 16)], radius=S(26), fill=INK)
    ld.rounded_rectangle([0, 0, S(w), S(h)], radius=S(26), fill=(230, 60, 70), outline=INK, width=int(S(7)))
    ld.rounded_rectangle([S(16), S(h * 0.42), S(w - 16), S(h - 18)], radius=S(12), fill=C["white"])
    text_center(ld, w / 2, h * 0.15, "HELLO", int(w * 0.11), fill=C["white"])
    text_center(ld, w / 2, h * 0.31, "my name is", int(w * 0.055), fill=C["white"], path=FONT_XB)
    size = int(w * 0.1)
    while text_w(name, size, FONT_XB) > w - 70 and size > 12:
        size -= 1
    text_center(ld, w / 2, h * 0.64 if sub else h * 0.71, name, size, fill=INK, path=FONT_XB)
    if sub:
        text_center(ld, w / 2, h * 0.82, sub, int(size * 0.85), fill=INK, path=FONT_XB)
    paste_scaled(img, lay, cx, cy, 1.0, rot=rot)
