"""Elephant cast + Thai forest sets for Good News Toons (ep030+). Same flat look as toon.py/toon2.py:
bold ink outlines, flat fills, friendly round shapes. Design coords (1080x1920), drawn on the 2x canvas.
Every function is a pure function of its arguments (t = seconds), so stills and re-renders match.

draw_elephant(d, x, y, s, facing, phase, walk, open_, expr, trunk_up, ear, calf, sway, mouth)  (x, y) = ground under the body
draw_herd(d, members, t)             members = [(x, y, s, facing, seed, dict(extra kwargs)), ...]
forest_bg(kind)                      cached set: 'night' | 'dawn' | 'day' (tree line, ground from y~1180)
draw_tree_line(d, y, cols, seed)     round canopy blobs + trunks (used by forest_bg, reusable in front layers)
draw_cassava(d, x, base, s, t, seed) one cassava plant (thin stems, star-shaped leaves) that sways
draw_ranger(d, x, y, s, phase, facing, run, arms_up, torch)  green-uniform ranger (toon.draw_person), optional torch beam
draw_ranger_pull(img, x, y, s, facing, lean)  ranger leaning back on a rope (rendered on a layer and rotated about the feet)
draw_drone(d, x, y, s, t)            small quadcopter, blinking lights, camera pod
camera_cone(img, x, y, x2, y2, w)    translucent camera-view cone from (x, y) down to a footprint at (x2, y2)
draw_crevice_section(d, cx, rim, depth, wt, wb, col)  cut-away rock with a narrow slot (call before the calf)
draw_crevice_lips(d, cx, rim, depth, wt, wb, col)     the slot's rock lips drawn over the calf so she reads 'wedged'
draw_ground_front(d, rim, cx, gap, col)  ground drawn over a calf in the crevice so only head/back peek out (rim view)
draw_depth_ruler(d, x, y0, y1, label)  yellow measuring stick with ticks and a label
draw_dotted_path(d, pts, u, col)     dotted route drawn up to progress u (0..1)
thailand_pts(cx, cy, scale)          stylised Thailand outline (design coords) + 'bueng_kan' pin point
draw_thailand(d, cx, cy, scale, fill)
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK
import craft
from craft import rnd, tint

ELE = dict(body=(158, 156, 176), dark=(124, 122, 144), far=(134, 132, 152), ear=(146, 142, 166), inner=(214, 166, 176),
           nail=(246, 236, 212), calf=(176, 170, 190), calf_dark=(140, 134, 156), hair=(96, 90, 110))
RANGER = dict(shirt=(84, 128, 84), pants=(64, 92, 66), hat=(120, 132, 76))
ROCK = dict(rock=(150, 128, 112), rock_d=(112, 92, 80), rock_l=(184, 162, 142), slot=(58, 48, 50))


# ======================================================================= elephant
def _trunk_pts(bx, by, k, f, up, sway, curl):
    """polyline for the trunk from its base, hanging (up=0) or raised high in a call (up=1)."""
    pts = []
    n = 12
    for i in range(n + 1):
        u = i / n
        # hanging: down and slightly forward; raised: forward and up in an arc
        hx = 0.25 * u + 0.08 * math.sin(u * 2.2 + sway) * (1 - up)
        hy = 1.45 * u
        rx = 0.8 * u - 0.12 * u * u
        ry = 0.4 * u - 1.6 * u * u
        x_ = (hx * (1 - up) + rx * up)
        y_ = (hy * (1 - up) + ry * up)
        if u > 0.75:   # tip curl
            c = (u - 0.75) / 0.25
            x_ += f * 0 + 0.18 * c * c * (curl if up < 0.5 else -curl)
        pts.append((bx + f * x_ * k, by + y_ * k))
    return pts


def draw_elephant(d, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, open_=1.0, expr="happy", trunk_up=0.0, ear=0.0,
                  calf=False, sway=0.0, mouth=0.0, far=False):
    """friendly flat Asian elephant in profile. phase drives legs (walk 0..1 stride), trunk_up 0..1 raises the trunk
    into a call (pair with mouth 0..1 and toon.draw_sound_rings at trunk_tip()), ear 0..1 flaps the ear, sway swings
    the trunk. expr: happy | joy | wow | worried. calf=True: bigger head, shorter legs, a hair tuft. Returns trunk tip."""
    k = 100 * s
    f = facing
    body = ELE["calf"] if calf else ELE["body"]
    dark = ELE["calf_dark"] if calf else ELE["dark"]
    if far:
        body, dark = tint(body, 0.86), tint(dark, 0.86)
    leg_h = (1.05 if calf else 1.3) * k
    bob = abs(math.sin(phase)) * 0.04 * k * walk
    by = y - leg_h - 0.25 * k - bob
    # ---- legs (far pair first, darker)
    def leg(off, ph, col):
        sw = math.sin(phase + ph) * 0.2 * walk
        lift = max(0.0, math.cos(phase + ph)) * 0.1 * walk
        lx = x + f * off * k
        fx = lx + f * sw * k
        w = 0.21 * k
        pts = [(lx, by + 0.3 * k), (fx, y - lift * k - 0.06 * k)]
        LN(d, pts, INK, 2 * w + 12)
        LN(d, pts, col, 2 * w)
        E(d, fx, y - lift * k - 0.06 * k, w, 0.09 * k, col, 0)
        for dx in (-0.1, 0.02, 0.14):
            E(d, fx + f * dx * k, y - lift * k - 0.06 * k, 0.05 * k, 0.04 * k, ELE["nail"], 2)
    leg(-0.75, math.pi * 0.5, dark)
    leg(0.6, math.pi * 1.5, dark)
    # tail
    tb = (x - f * 1.3 * k, by - 0.25 * k)
    tt = (x - f * (1.45 + 0.06 * math.sin(phase * 0.7 + sway)) * k, by + 0.45 * k)
    LN(d, [tb, tt], INK, 0.07 * k + 6)
    LN(d, [tb, tt], body, 0.07 * k)
    E(d, tt[0], tt[1] + 0.06 * k, 0.06 * k, 0.1 * k, ELE["hair"], 3)
    # body
    E(d, x - f * 0.1 * k, by, 1.38 * k, (0.78 if calf else 0.88) * k, body, 6 * s + 1)
    # near legs, then a body-coloured patch hides their tops so they grow out of the belly edge
    leg(-0.95, 0.0, body)
    leg(0.85, math.pi, body)
    E(d, x - f * 0.1 * k, by - 0.04 * k, 1.3 * k, (0.7 if calf else 0.8) * k, body, 0)
    # belly shading line
    d.arc([S(x - 1.1 * k), S(by - 0.2 * k), S(x + 0.9 * k), S(by + 0.72 * k)], 40, 140, fill=dark, width=max(2, int(S(0.05 * k))))
    # head
    hr = (0.78 if calf else 0.66) * k
    hx = x + f * (1.12 if calf else 1.18) * k
    hy = by - (0.42 if calf else 0.5) * k
    E(d, hx, hy, hr, hr * 0.95, body, 6 * s + 1)
    # twin forehead domes (Asian elephant)
    E(d, hx - f * 0.18 * k, hy - hr * 0.82, 0.26 * k, 0.16 * k, body, 0)
    d.arc([S(hx - f * 0.18 * k - 0.26 * k), S(hy - hr * 0.82 - 0.16 * k), S(hx - f * 0.18 * k + 0.26 * k), S(hy - hr * 0.82 + 0.16 * k)],
          180 if f > 0 else 180, 360, fill=INK, width=max(2, int(S(6 * s + 1))))
    if calf:   # fuzzy hair tuft
        for i in range(5):
            a = -math.pi / 2 + (i - 2) * 0.28
            px, py = hx - f * 0.1 * k + math.cos(a) * hr * 0.95, hy + math.sin(a) * hr * 0.95
            LN(d, [(px, py), (px + math.cos(a) * 0.12 * k, py + math.sin(a) * 0.14 * k)], ELE["hair"], max(2, 0.03 * k))
    # trunk
    bx, by_t = hx + f * hr * 0.62, hy + hr * 0.25
    pts = _trunk_pts(bx, by_t, k * (0.85 if calf else 1.0), f, trunk_up, sway, 1.0)
    n = len(pts)
    for i in range(n - 1):     # tapering: thick at the base
        wdt = (0.36 - 0.22 * i / n) * k
        LN(d, [pts[i], pts[i + 1]], INK, wdt + 12)
    for i in range(n - 1):
        wdt = (0.36 - 0.22 * i / n) * k
        LN(d, [pts[i], pts[i + 1]], body, wdt)
    for i in range(2, n - 1, 2):   # trunk wrinkles
        px, py = pts[i]
        qx, qy = pts[i + 1]
        ang = math.atan2(qy - py, qx - px) + math.pi / 2
        ww = (0.36 - 0.22 * i / n) * k * 0.35
        LN(d, [(px - math.cos(ang) * ww, py - math.sin(ang) * ww), (px + math.cos(ang) * ww, py + math.sin(ang) * ww)], dark, max(2, 0.02 * k))
    tip = pts[-1]
    # mouth (open when calling)
    if mouth > 0.05:
        mx, my = hx + f * hr * 0.35, hy + hr * 0.7
        E(d, mx, my, 0.12 * k, 0.1 * k * mouth + 0.02 * k, (150, 70, 90), 4)
    # ear (flaps)
    ew = (0.42 if calf else 0.46) * k * (1 + 0.14 * ear)
    eh = (0.52 if calf else 0.56) * k
    ex_ = hx - f * hr * 0.68
    ey_ = hy + 0.02 * k
    E(d, ex_ - f * 0.04 * k * ear, ey_, ew, eh, ELE["ear"], 6 * s + 1)
    E(d, ex_ - f * 0.04 * k * ear - f * 0.04 * k, ey_ + 0.04 * k, ew * 0.6, eh * 0.62, ELE["inner"], 0)
    # eye
    exx, eyy = hx + f * hr * 0.3, hy - hr * 0.18
    er = (0.085 if calf else 0.07) * k
    if expr == "joy":
        d.arc([S(exx - er * 1.3), S(eyy - er), S(exx + er * 1.3), S(eyy + er * 1.4)], 200, 340, fill=INK, width=max(2, int(S(0.03 * k))))
    else:
        rr = er * (1.3 if expr == "wow" else 1.0)
        h = rr * max(0.1, open_)
        d.ellipse([S(exx - rr), S(eyy - h), S(exx + rr), S(eyy + h)], fill=INK)
        if open_ > 0.4:
            d.ellipse([S(exx + f * rr * 0.1 - rr * 0.4), S(eyy - rr * 0.6), S(exx + f * rr * 0.1 + rr * 0.1), S(eyy - rr * 0.1)], fill=C["white"])
        if expr == "worried":   # soft raised brow arc + small down-turned mouth line under the trunk base
            d.arc([S(exx - er * 1.8), S(eyy - er * 3.2), S(exx + er * 1.8), S(eyy - er * 1.2)], 200, 330, fill=INK, width=max(2, int(S(0.028 * k))))
        else:
            d.arc([S(exx - er * 1.6), S(eyy - er * 2.6), S(exx + er * 1.6), S(eyy - er * 0.6)], 200 if f > 0 else 200, 340, fill=INK, width=max(2, int(S(0.022 * k))))
    # cheek blush
    E(d, exx - f * 0.02 * k, eyy + 0.2 * k, 0.09 * k, 0.05 * k, (226, 150, 160), 0)
    return tip


def trunk_tip(x, y, s=1.0, facing=1, trunk_up=0.0, calf=False, sway=0.0):
    """the trunk tip position for draw_elephant with the same arguments (to place sound rings)."""
    k = 100 * s
    leg_h = (1.05 if calf else 1.3) * k
    by = y - leg_h - 0.25 * k
    hr = (0.78 if calf else 0.66) * k
    hx = x + facing * (1.12 if calf else 1.18) * k
    hy = by - (0.42 if calf else 0.5) * k
    bx, by_t = hx + facing * hr * 0.62, hy + hr * 0.25
    return _trunk_pts(bx, by_t, k * (0.85 if calf else 1.0), facing, trunk_up, sway, 1.0)[-1]


def draw_herd(d, members, t):
    """members: [(x, y, s, facing, seed, extra_kwargs), ...] drawn back to front by y. Each blinks on its own seed."""
    for x, y, s, f, seed, kw in sorted(members, key=lambda m: m[1]):
        kw = dict(kw)
        kw.setdefault("open_", craft.blink(t, seed))
        kw.setdefault("sway", math.sin(t * 1.3 + seed))
        kw.setdefault("ear", 0.5 + 0.5 * math.sin(t * 2.1 + seed * 1.7))
        draw_elephant(d, x, y, s, f, **kw)


# ======================================================================= sets
_BG = {}
TREE_COLS = dict(night=[(30, 60, 70), (24, 50, 60), (36, 74, 80)], dawn=[(70, 110, 90), (56, 96, 80), (84, 130, 100)],
                 day=[(60, 140, 90), (44, 120, 76), (80, 164, 100)])


def draw_tree_line(d, y, cols, seed=1, n=14, rmin=90, rmax=170, trunk=(80, 60, 50)):
    for i in range(n):
        x = -60 + i * (1200 / n) + 40 * rnd(seed, i)
        r = rmin + (rmax - rmin) * rnd(seed, i + 20)
        d.rectangle([S(x - 14), S(y - r * 0.3), S(x + 14), S(y + 60)], fill=trunk)
        d.ellipse([S(x - r), S(y - r * 1.9), S(x + r), S(y - r * 0.1)], fill=cols[i % len(cols)])


def forest_bg(kind="night"):
    """cached forest-edge backdrop. Ground starts ~y 1180. kind: night | dawn | day | nightvision"""
    if kind in _BG:
        return _BG[kind]
    if kind == "night":
        img = vgrad(SW, SH, (22, 30, 70), (60, 66, 120)).convert("RGBA")
    elif kind == "dawn":
        img = vgrad(SW, SH, (120, 150, 210), (255, 190, 160)).convert("RGBA")
    elif kind == "nightvision":
        img = vgrad(SW, SH, (20, 60, 40), (40, 100, 60)).convert("RGBA")
    else:
        img = vgrad(SW, SH, (140, 210, 250), (220, 244, 255)).convert("RGBA")
    d = ImageDraw.Draw(img)
    if kind == "night":
        for i in range(40):
            x, y = rnd(5, i) * 1080, rnd(6, i) * 760 + 120
            r = 2 + 3 * rnd(7, i)
            d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=(240, 240, 255))
        E(d, 820, 360, 80, 80, (250, 244, 210), 0)
        E(d, 850, 340, 70, 70, (40, 48, 92), 0)   # crescent
    if kind == "dawn":
        E(d, 300, 1080, 150, 150, (255, 226, 150), 0)
    cols = TREE_COLS["day" if kind in ("day",) else ("night" if kind in ("night", "nightvision") else "dawn")]
    if kind == "nightvision":
        cols = [(30, 90, 50), (24, 76, 44), (40, 110, 60)]
    far = [tint(c, 1.25) if kind != "night" else tint(c, 1.15) for c in cols]
    draw_tree_line(d, 1000, far, seed=3, n=12, rmin=80, rmax=130, trunk=tint(cols[0], 0.8))
    draw_tree_line(d, 1110, cols, seed=4, n=10, rmin=110, rmax=180, trunk=tint(cols[1], 0.7))
    ground = {"night": (52, 64, 70), "dawn": (156, 150, 110), "day": (150, 190, 110), "nightvision": (40, 96, 56)}[kind]
    d.rectangle([0, S(1170), SW, SH], fill=ground)
    wavy_band(d, 1170, 12, 300, 0.4, ground)
    for i in range(40):
        x = rnd(41, i) * 1080; yy = 1200 + rnd(42, i) ** 1.3 * 700
        LN(d, [(x, yy), (x - 8, yy - 20)], tint(ground, 1.2 if kind != "night" else 1.3), 5)
        LN(d, [(x + 8, yy), (x + 10, yy - 22)], tint(ground, 1.2 if kind != "night" else 1.3), 5)
    _BG[kind] = img
    return img


def draw_cassava(d, x, base, s=1.0, t=0.0, seed=0, col=(70, 140, 80), stem=(150, 80, 70)):
    """one cassava plant: 3 thin reddish stems topped with star-shaped leaves; sways gently."""
    k = 100 * s
    sw = 0.06 * math.sin(t * 1.4 + seed)
    for j, (dx, h) in enumerate(((-0.2, 1.4), (0.0, 1.8), (0.25, 1.5))):
        tx = x + (dx + sw * h) * k
        ty = base - h * k
        LN(d, [(x + dx * 0.3 * k, base), (tx, ty)], stem, max(2, 0.05 * k))
        for a in range(7):
            ang = -math.pi / 2 + (a - 3) * 0.5 + sw
            lx, ly = tx + math.cos(ang) * 0.42 * k, ty + math.sin(ang) * 0.42 * k
            d.polygon([(S(tx), S(ty)), (S((tx + lx) / 2 + math.cos(ang + 1.57) * 0.07 * k), S((ty + ly) / 2 + math.sin(ang + 1.57) * 0.07 * k)),
                       (S(lx), S(ly)), (S((tx + lx) / 2 - math.cos(ang + 1.57) * 0.07 * k), S((ty + ly) / 2 - math.sin(ang + 1.57) * 0.07 * k))],
                      fill=col if (a + j) % 2 else tint(col, 0.85))


# ======================================================================= rangers + kit
def draw_ranger(d, x, y, s=1.0, phase=0.0, facing=1, run=0.0, arms_up=0.0, torch=False, img=None, beam_len=340):
    """park ranger in a green uniform. torch=True adds a flashlight beam from the near hand (needs img for the glow)."""
    draw_person(d, x, y, s, phase, facing, body=RANGER["shirt"], hat=RANGER["hat"], run=run, arms_up=arms_up, pants=RANGER["pants"],
                skin=(214, 160, 120), hair=(40, 30, 26))
    if torch and img is not None:
        k = 100 * s
        hx, hy = x + facing * 0.2 * k, y - 1.07 * k
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        ld.polygon([(S(hx), S(hy)), (S(hx + facing * beam_len), S(hy - 90)), (S(hx + facing * beam_len), S(hy + 110))], fill=(255, 250, 200, 70))
        img.alpha_composite(lay)
        d.rounded_rectangle([S(hx - 18), S(hy - 9), S(hx + 18), S(hy + 9)], radius=S(6), fill=(60, 60, 70), outline=INK, width=int(S(3)))


_PULL = {}


def draw_ranger_pull(img, x, y, s=1.0, facing=1, lean=0.0, phase=0.0):
    """ranger leaning back (lean 0..1 => 0..24 degrees) as if hauling on a rope held at the hands.
    Rendered on a small layer then rotated about the feet. Returns the hands' design position."""
    k = 100 * s
    key = (round(s, 3), facing)
    if key not in _PULL:
        w, h = int(S(2.4 * k)), int(S(2.8 * k))
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        # draw the person with its feet at the layer's bottom centre (layer coords in design units)
        cx, cy = 1.2 * k, 2.7 * k
        draw_person(ld, cx, cy, s, phase, facing, body=RANGER["shirt"], hat=RANGER["hat"], pants=RANGER["pants"],
                    skin=(214, 160, 120), hair=(40, 30, 26))
        # arms reaching forward to the rope
        LN(ld, [(cx + facing * 0.05 * k, cy - 1.6 * k), (cx + facing * 0.55 * k, cy - 1.25 * k)], INK, 0.2 * k)
        LN(ld, [(cx + facing * 0.05 * k, cy - 1.6 * k), (cx + facing * 0.55 * k, cy - 1.25 * k)], tint(RANGER["shirt"], 0.85), 0.14 * k)
        E(ld, cx + facing * 0.58 * k, cy - 1.24 * k, 0.09 * k, 0.09 * k, (214, 160, 120), 3)
        _PULL[key] = (lay, cx, cy)
    lay, cx, cy = _PULL[key]
    ang = facing * 24 * lean           # lean back away from the pull direction (PIL rotates counter-clockwise)
    rot = lay.rotate(ang, resample=Image.BICUBIC, center=(S(cx), S(cy)))
    img.alpha_composite(rot, (int(S(x - cx)), int(S(y - cy))))
    # hand position after rotation (PIL rotates counter-clockwise for +angle, y down)
    hx, hy = facing * 0.58 * k, -1.24 * k
    a = math.radians(ang)
    rx = hx * math.cos(a) + hy * math.sin(a)
    ry = -hx * math.sin(a) + hy * math.cos(a)
    return (x + rx, y + ry)


def draw_drone(d, x, y, s=1.0, t=0.0):
    """small original quadcopter: grey body, four arms with flat rotor discs (no fast spin), blinking lights, camera pod."""
    k = 100 * s
    for sx in (-1, 1):
        LN(d, [(x, y), (x + sx * 0.9 * k, y - 0.18 * k)], INK, 0.12 * k + 6)
        LN(d, [(x, y), (x + sx * 0.9 * k, y - 0.18 * k)], (110, 116, 130), 0.12 * k)
        rx = x + sx * 0.9 * k
        E(d, rx, y - 0.28 * k, 0.5 * k, 0.09 * k, (200, 220, 240), 4)
        LN(d, [(rx - 0.4 * k * math.cos(t * 9 + sx), y - 0.28 * k), (rx + 0.4 * k * math.cos(t * 9 + sx), y - 0.28 * k)], (150, 170, 190), max(2, 0.03 * k))
        LN(d, [(rx, y - 0.22 * k), (rx, y - 0.12 * k)], INK, 0.05 * k)
    d.rounded_rectangle([S(x - 0.42 * k), S(y - 0.2 * k), S(x + 0.42 * k), S(y + 0.2 * k)], radius=S(0.15 * k), fill=(150, 156, 170), outline=INK, width=int(S(5)))
    E(d, x, y + 0.3 * k, 0.16 * k, 0.14 * k, (60, 64, 80), 4)    # camera pod
    E(d, x + 0.04 * k, y + 0.32 * k, 0.06 * k, 0.06 * k, (120, 200, 255), 0)
    on = (t * 2) % 1 < 0.5
    E(d, x - 0.32 * k, y, 0.06 * k, 0.06 * k, (255, 90, 90) if on else (110, 60, 60), 0)
    E(d, x + 0.32 * k, y, 0.06 * k, 0.06 * k, (90, 255, 140) if not on else (60, 110, 70), 0)


def camera_cone(img, x, y, x2, y2, w, col=(200, 255, 220), a=60):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.polygon([(S(x - 10), S(y)), (S(x + 10), S(y)), (S(x2 + w / 2), S(y2)), (S(x2 - w / 2), S(y2))], fill=col + (a,))
    ld.ellipse([S(x2 - w / 2), S(y2 - w * 0.12), S(x2 + w / 2), S(y2 + w * 0.12)], outline=col + (160,), width=int(S(4)))
    img.alpha_composite(lay)


# ======================================================================= crevice
def draw_crevice_section(d, cx, rim, depth, wt=360, wb=300, col=None):
    """cut-away rock mass from y=rim down, with a narrow dark slot centred on cx (top width wt, bottom width wb)."""
    col = col or ROCK["rock"]
    d.rectangle([0, S(rim), SW, SH], fill=col)
    for i in range(30):   # rock strata + pebbles
        x = rnd(61, i) * 1080; yy = rim + 40 + rnd(62, i) * 700
        E(d, x, yy, 30 + 40 * rnd(63, i), 10 + 8 * rnd(64, i), ROCK["rock_d"] if i % 2 else ROCK["rock_l"], 0)
    LN(d, [(0, rim), (1080, rim)], INK, 6)
    slot = [(cx - wt / 2, rim), (cx + wt / 2, rim), (cx + wb / 2 + 10, rim + depth * 0.6), (cx + wb / 2, rim + depth),
            (cx - wb / 2, rim + depth), (cx - wb / 2 - 14, rim + depth * 0.5)]
    poly(d, slot, ROCK["slot"], 6)


def draw_crevice_lips(d, cx, rim, depth, wt=360, wb=300):
    """jagged rock lips over the slot edges, drawn after the calf so she looks snugly wedged."""
    for sx in (-1, 1):
        p = [(cx + sx * wt / 2 + sx * 30, rim - 6), (cx + sx * (wt / 2 - 34), rim + depth * 0.25), (cx + sx * (wb / 2 - 30), rim + depth * 0.55),
             (cx + sx * (wb / 2 - 10), rim + depth * 0.95), (cx + sx * (wb / 2 + 40), rim + depth), (cx + sx * (wt / 2 + 60), rim + 4)]
        poly(d, p, ROCK["rock_l"], 6)


def draw_ground_front(d, rim, cx, gap=300, col=(150, 140, 110)):
    """ground strip drawn over a calf sitting in the crevice: only what is above `rim` stays visible."""
    d.rectangle([0, S(rim), SW, SH], fill=col)
    LN(d, [(0, rim), (cx - gap / 2, rim)], INK, 6)
    LN(d, [(cx + gap / 2, rim), (1080, rim)], INK, 6)
    poly(d, [(cx - gap / 2, rim), (cx + gap / 2, rim), (cx + gap / 2 - 30, rim + 40), (cx - gap / 2 + 30, rim + 40)], ROCK["slot"], 5)
    for sx in (-1, 1):   # rocks on the lip
        E(d, cx + sx * (gap / 2 + 50), rim - 8, 70, 34, ROCK["rock_l"], 5)
        E(d, cx + sx * (gap / 2 + 150), rim + 4, 50, 24, ROCK["rock"], 5)


def draw_depth_ruler(d, x, y0, y1, label="1.2 M"):
    d.rectangle([S(x - 24), S(y0), S(x + 24), S(y1)], fill=(255, 214, 70), outline=INK, width=int(S(5)))
    n = 12
    for i in range(n + 1):
        yy = y0 + (y1 - y0) * i / n
        LN(d, [(x - 24, yy), (x - 24 + (26 if i % 5 == 0 else 14), yy)], INK, 4)
    for yy, dy in ((y0, 1), (y1, -1)):
        LN(d, [(x + 40, yy), (x + 70, yy)], C["white"], 5)
    LN(d, [(x + 55, y0 + 6), (x + 55, y1 - 6)], C["white"], 5)
    for yy, dy in ((y0, 1), (y1, -1)):
        d.polygon([(S(x + 55), S(yy + 2 * dy)), (S(x + 45), S(yy + 22 * dy)), (S(x + 65), S(yy + 22 * dy))], fill=C["white"])


def draw_dotted_path(d, pts, u, col=(255, 236, 150), r=9, gap=34):
    """dots along a polyline, drawn up to progress u (0..1)."""
    segs = []
    tot = 0.0
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); segs.append((a, b, L)); tot += L
    lim = tot * clamp(u)
    s_ = 0.0
    dist = 0.0
    for a, b, L in segs:
        while dist <= s_ + L and dist <= lim:
            v = (dist - s_) / L if L else 0
            px, py = a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v
            d.ellipse([S(px - r), S(py - r), S(px + r), S(py + r)], fill=col, outline=INK, width=int(S(3)))
            dist += gap
        s_ += L


# ======================================================================= Thailand map
_TH = [(99.9, 20.4), (100.5, 20.2), (101.2, 19.6), (101.1, 18.6), (102.1, 18.2), (103.0, 18.0), (103.9, 18.3), (104.7, 17.4),
       (104.8, 16.4), (105.6, 15.7), (105.5, 14.4), (104.8, 14.4), (103.0, 14.3), (102.3, 13.6), (102.6, 12.2), (102.0, 12.0),
       (101.3, 12.7), (100.9, 12.6), (100.95, 13.4), (100.1, 13.4), (100.0, 12.6), (99.2, 10.4), (99.3, 9.2), (100.3, 8.3),
       (100.6, 7.2), (101.0, 6.9), (101.1, 6.2), (100.3, 6.5), (100.1, 6.4), (99.7, 6.9), (99.2, 7.4), (98.5, 8.2), (98.3, 9.0),
       (98.6, 10.0), (98.8, 10.7), (99.2, 11.3), (99.5, 12.0), (99.1, 13.0), (99.1, 13.8), (98.5, 14.8), (98.2, 15.2),
       (98.9, 16.3), (98.5, 16.9), (97.8, 17.7), (97.4, 18.5), (98.0, 19.7), (98.9, 19.8), (99.5, 20.2)]


def thailand_pts(cx=540, cy=1000, scale=1.0):
    k = 56 * scale     # px per degree
    lon0, lat0 = 101.5, 13.3
    f = lambda lo, la: (cx + (lo - lon0) * k, cy - (la - lat0) * k)
    return [f(*p) for p in _TH], dict(bueng_kan=f(103.75, 18.1), bangkok=f(100.5, 13.75))


def draw_thailand(d, cx=540, cy=1000, scale=1.0, fill=(250, 214, 150)):
    pts, marks = thailand_pts(cx, cy, scale)
    poly(d, pts, fill, 7)
    return marks
