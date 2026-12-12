"""Clinic / medical-trial cast for Good News Toons (ep028 breast-tumor cryoablation; reusable for any health story).
Same flat look as toon.py/toon2.py: ink outlines, flat fills, friendly faces. Design coords (1080x1920), 2x canvas.
Tasteful and non-graphic: tumors are an abstract pink tissue disc with a small dark dot; bodies are icons at most.
Every function is a pure function of its arguments (t = seconds), so stills and re-renders match.

clinic_bg()                                   cached friendly clinic room (window + sun, cabinet, plant, clock)
person_blink(d, x, y, scale, facing, open_)   blink overlay for toon.draw_person (eyes shut through a blink)
draw_doctor(d, x, y, s, facing, t, open_, point)  white-coat doctor (draw_person + coat details + stethoscope)
draw_seated(d, x, y, s, facing, t, open_, gown)   patient in a gown sitting in profile on an exam chair
draw_ultrasound(d, x, y, s, t, ice)           cart + monitor with an abstract grey scan (dark dot; ice ring when ice>0)
draw_probe(d, x0, y0, x1, y1, s)              thin silver cryo probe with a handle (tip at x1, y1)
draw_tissue(d, cx, cy, r, t, ice, clear)      abstract pink tissue disc, dark tumor dot, growing ice ball, clears afterwards
draw_snowflake(d, cx, cy, r, col, rot)        six-armed flat snowflake
draw_scalpel_icon(d, cx, cy, s, ang)          simple flat scalpel icon (handle + blade, no blood, nothing graphic)
draw_ruler(d, x, y, cm, px_per_cm, s)         ruler with cm ticks
draw_doors(d, cx, cy, t, open_l, open_r)      two doors: snowflake door vs scalpel door
draw_brazil(d, cx, cy, w, h, fill) / brazil_xy(u, v, ...)   simplified Brazil outline
CENTRES                                        15 approximate centre positions (mostly south-east), normalised
draw_timeline(d, x0, x1, y, t, months, show5)  0..5-year bar with a "7 months" marker and a 5-year flag
draw_home_door(d, x, y, s, open_)              front door with a sunny doorway
draw_body_icon(d, cx, cy, s, hl, t)            plain person icon (head + shoulders) with a small highlighted circle
draw_stage(d, t)                               presentation stage: screen, lectern, audience heads, city windows
draw_shield(d, cx, cy, r, col)                 round-topped shield with a check
"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK
import craft
from craft import rnd, tint, draw_eyes

CL = dict(wall=(206, 236, 228), wall2=(232, 246, 240), floor=(176, 206, 214), floor_d=(150, 182, 192),
          coat=(250, 252, 255), scrub=(70, 170, 170), gown=(150, 196, 240), gown_d=(116, 164, 214),
          skin1=(240, 190, 150), skin2=(198, 140, 100), skin3=(150, 100, 70), hair1=(70, 46, 30), hair2=(30, 24, 22),
          tissue=(255, 196, 196), tissue_d=(240, 160, 170), tumor=(120, 70, 96), ice=(196, 234, 255), ice_d=(140, 200, 240),
          metal=(206, 214, 228), metal_d=(150, 160, 180), screen=(40, 48, 70), scan=(150, 156, 170), door=(240, 170, 110))

_BG = {}


def clinic_bg():
    """cached RGBA clinic room: soft mint wall, window with sun and clouds, cabinet, plant, clock, floor."""
    if "room" in _BG:
        return _BG["room"].copy()
    img = vgrad(SW, SH, CL["wall2"], CL["wall"]).convert("RGBA")
    d = ImageDraw.Draw(img)
    # window with a sunny sky
    d.rounded_rectangle([S(90), S(520), S(470), S(900)], radius=S(18), fill=(150, 210, 250), outline=INK, width=int(S(8)))
    E(d, 380, 610, 54, 54, C["sun"], 0)
    for cx, cy in ((180, 640), (300, 760)):
        E(d, cx, cy, 60, 24, (255, 255, 255), 0); E(d, cx + 40, cy - 14, 40, 22, (255, 255, 255), 0)
    LN(d, [(280, 520), (280, 900)], INK, 7); LN(d, [(90, 710), (470, 710)], INK, 7)
    # wall clock
    E(d, 820, 560, 70, 70, (255, 255, 255), 7)
    LN(d, [(820, 560), (820, 515)], INK, 7); LN(d, [(820, 560), (852, 572)], INK, 7)
    # cabinet + jars
    d.rounded_rectangle([S(640), S(1000), S(1040), S(1230)], radius=S(12), fill=(236, 240, 246), outline=INK, width=int(S(7)))
    LN(d, [(840, 1000), (840, 1230)], INK, 6)
    for x in (780, 900):
        E(d, x, 1115, 10, 10, INK, 0)
    for i, x in enumerate((690, 760, 960)):
        d.rounded_rectangle([S(x - 22), S(930), S(x + 22), S(1000)], radius=S(8), fill=[(255, 206, 60), (120, 200, 255), (255, 150, 170)][i], outline=INK, width=int(S(5)))
    # plant
    d.rounded_rectangle([S(560), S(1130), S(630), S(1230)], radius=S(10), fill=(240, 150, 90), outline=INK, width=int(S(6)))
    for a in (-0.9, -0.4, 0.1, 0.6):
        LN(d, [(595, 1130), (595 + 90 * math.sin(a), 1130 - 110 * math.cos(a))], (70, 160, 90), 18)
    # floor
    d.rectangle([0, S(1230), SW, SH], fill=CL["floor"])
    LN(d, [(0, 1230), (1080, 1230)], INK, 6)
    for i in range(7):
        LN(d, [(i * 180 - 60, 1240), (i * 180 - 260, 1920)], CL["floor_d"], 4)
    _BG["room"] = img
    return img.copy()


def _eye_pos(x, y, scale, facing):
    k = 100 * scale
    hcx, hcy = x + facing * 0.06 * k, y - 2.12 * k
    r = 0.32 * k
    return hcx + facing * r * 0.42, hcy + r * 0.05, r * 0.13


def person_blink(d, x, y, scale=1.0, facing=1, open_=1.0, skin=CL["skin1"]):
    """draw_person has dot eyes; when open_ < 0.5 paint the dot over with skin and a closed-lid line."""
    if open_ >= 0.5:
        return
    ex, ey, er = _eye_pos(x, y, scale, facing)
    E(d, ex, ey, er * 1.3, er * 1.3, skin, 0)
    LN(d, [(ex - er * 1.2, ey), (ex + er * 1.2, ey)], INK, max(2, er * 0.7))


def draw_doctor(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, point=0.0, skin=CL["skin2"], hair=CL["hair2"], long_hair=True):
    """white-coat doctor: draw_person in a white coat over teal scrubs, stethoscope, optional pointing arm (0..1).
    long_hair draws shoulder-length hair behind the head (the ep028 doctor is a woman; keep her look in every shot)."""
    k = 100 * s; f = facing
    if long_hair:   # hair falls behind the head to the shoulders, a little toward the back of the head
        hx, hy, r = x + f * 0.06 * k, y - 2.12 * k, 0.32 * k
        sway = 0.01 * k * math.sin(t * 1.7)
        d.rounded_rectangle([S(hx - r * 1.12 - f * 0.06 * k + sway), S(hy - r * 0.9), S(hx + r * 1.12 - f * 0.06 * k + sway), S(hy + r * 1.55)],
                            radius=S(r * 0.7), fill=hair, outline=INK, width=int(S(5 * s)))
    draw_person(d, x, y, s, 0, f, body=CL["coat"], skin=skin, hair=hair, pants=CL["scrub"])
    person_blink(d, x, y, s, f, open_, skin)
    # coat lapels + stethoscope
    LN(d, [(x - f * 0.05 * k, y - 1.78 * k), (x + f * 0.1 * k, y - 1.45 * k)], CL["scrub"], 0.09 * k)
    d.arc([S(x - 0.18 * k), S(y - 1.8 * k), S(x + 0.22 * k), S(y - 1.35 * k)], 20, 160, fill=INK, width=int(S(0.04 * k)))
    E(d, x + 0.02 * k, y - 1.36 * k, 0.05 * k, 0.05 * k, CL["metal"], 3 * s)
    # name badge
    d.rectangle([S(x + f * 0.1 * k - 0.07 * k), S(y - 1.55 * k), S(x + f * 0.1 * k + 0.07 * k), S(y - 1.47 * k)], fill=(255, 206, 60), outline=INK, width=int(S(2.5 * s)))
    if point > 0.01:   # forearm raised toward the screen side
        sx, sy = x + f * 0.1 * k, y - 1.6 * k
        ex, ey = sx + f * 0.35 * k, sy + 0.05 * k - 0.25 * k * point
        hx, hy = ex + f * 0.3 * k, ey - 0.35 * k * point
        thick(d, [(sx, sy), (ex, ey), (hx, hy)], CL["coat"], 0.15 * k, 5 * s)
        E(d, hx, hy, 0.08 * k, 0.08 * k, skin, 4 * s)


def draw_woman(d, x, y, s=1.0, phase=0.0, facing=1, t=0.0, **kw):
    """draw_person with shoulder-length hair behind the head (the ep028 patient walking; same look as draw_seated)."""
    k = 100 * s; f = facing
    hair = kw.get("hair", CL["hair1"])
    run = kw.get("run", 0.0)
    hx, hy, r = x + f * (0.06 + 0.08 * run) * k, y - 2.12 * k, 0.32 * k
    d.rounded_rectangle([S(hx - r * 1.1 - f * 0.08 * k), S(hy - r * 0.9), S(hx + r * 1.1 - f * 0.08 * k), S(hy + r * 1.5)],
                        radius=S(r * 0.7), fill=hair, outline=INK, width=int(S(5 * s)))
    draw_person(d, x, y, s, phase, f, **kw)


def draw_seated(d, x, y, s=1.0, facing=1, t=0.0, open_=1.0, gown=CL["gown"], skin=CL["skin1"], hair=CL["hair1"], smile=1.0, chair=True):
    """patient in a hospital gown sitting in profile on a padded exam chair; (x, y) = floor under the seat."""
    k = 100 * s; f = facing
    breath = 0.012 * k * math.sin(t * 1.6)
    if chair:
        d.rounded_rectangle([S(x - 0.6 * k), S(y - 0.95 * k), S(x + 0.55 * k), S(y - 0.72 * k)], radius=S(0.1 * k), fill=(120, 140, 200), outline=INK, width=int(S(5 * s)))
        d.rounded_rectangle([S(x - f * 0.6 * k - 0.12 * k), S(y - 1.9 * k), S(x - f * 0.6 * k + 0.12 * k), S(y - 0.8 * k)], radius=S(0.1 * k), fill=(120, 140, 200), outline=INK, width=int(S(5 * s)))
        LN(d, [(x - 0.1 * k, y - 0.72 * k), (x - 0.1 * k, y)], CL["metal_d"], 0.08 * k)
        LN(d, [(x - 0.45 * k, y), (x + 0.3 * k, y)], CL["metal_d"], 0.08 * k)
    hip = (x - f * 0.25 * k, y - 0.98 * k)
    knee = (x + f * 0.45 * k, y - 0.98 * k)
    foot = (x + f * 0.5 * k, y - 0.06 * k)
    thick(d, [hip, knee], gown, 0.2 * k, 5 * s)                       # thigh under the gown
    thick(d, [knee, foot], skin, 0.13 * k, 5 * s)                     # shin
    E(d, foot[0] + f * 0.08 * k, foot[1], 0.14 * k, 0.06 * k, (90, 100, 140), 4 * s)
    # torso (gown) leaning slightly back
    top = (x - f * 0.33 * k, y - 1.75 * k + breath)
    poly(d, [(hip[0] - 0.2 * k, hip[1] + 0.05 * k), (hip[0] + f * 0.28 * k, hip[1] + 0.05 * k),
             (top[0] + f * 0.25 * k, top[1]), (top[0] - f * 0.18 * k, top[1] - 0.02 * k)], gown, 5 * s)
    for i in range(3):   # gown dots
        E(d, x - f * (0.22 - 0.05 * i) * k, y - (1.2 + 0.18 * i) * k, 0.03 * k, 0.03 * k, CL["gown_d"], 0)
    # arm resting on the thigh
    thick(d, [(top[0] + f * 0.08 * k, top[1] + 0.12 * k), (x + f * 0.05 * k, y - 1.2 * k), (x + f * 0.3 * k, y - 1.08 * k)], gown, 0.11 * k, 4 * s)
    E(d, x + f * 0.34 * k, y - 1.08 * k, 0.07 * k, 0.07 * k, skin, 4 * s)
    # head
    hx, hy = top[0] + f * 0.06 * k, top[1] - 0.32 * k
    E(d, hx, hy, 0.3 * k, 0.3 * k, skin, 5 * s)
    d.chord([S(hx - 0.32 * k), S(hy - 0.34 * k), S(hx + 0.32 * k), S(hy + 0.06 * k)], 180, 360, fill=hair)
    d.rounded_rectangle([S(hx - f * 0.3 * k - 0.12 * k), S(hy - 0.12 * k), S(hx - f * 0.3 * k + 0.12 * k), S(hy + 0.42 * k)],
                        radius=S(0.1 * k), fill=hair)                                   # longer hair at the back
    ex, ey = hx + f * 0.14 * k, hy + 0.0 * k
    if open_ >= 0.5:
        E(d, ex, ey, 0.04 * k, 0.045 * k, INK, 0)
    else:
        LN(d, [(ex - 0.05 * k, ey), (ex + 0.05 * k, ey)], INK, 0.025 * k)
    if smile > 0.5:
        d.arc([S(ex - 0.12 * k), S(hy + 0.06 * k), S(ex + 0.04 * k), S(hy + 0.18 * k)], 20, 160, fill=INK, width=int(S(0.025 * k)))
    E(d, hx + f * 0.05 * k, hy + 0.12 * k, 0.05 * k, 0.03 * k, (255, 150, 160), 0)


def draw_scan(d, cx, cy, w, h, t=0.0, ice=0.0, clear=0.0):
    """abstract grey ultrasound fan: soft speckle, a dark dot, an optional bright ice ring growing around it."""
    top = cy - h / 2
    pts = [(cx, top)]
    for i in range(13):
        a = math.pi / 2 + (i / 12 - 0.5) * 1.1
        pts.append((cx + math.cos(a) * h * 1.0, top + math.sin(a) * h * 1.0))
    d.polygon([(S(px), S(py)) for px, py in pts], fill=(60, 66, 86))
    for i in range(70):   # speckle, slowly shimmering
        a = math.pi / 2 + (rnd(81, i) - 0.5) * 1.0
        rr = h * (0.15 + 0.8 * rnd(82, i))
        px, py = cx + math.cos(a) * rr, top + math.sin(a) * rr
        g = int(110 + 60 * rnd(83, i) + 20 * math.sin(t * 3 + i))
        E(d, px, py, 4 + 4 * rnd(84, i), 2 + 2 * rnd(85, i), (g, g, g + 8), 0)
    dx, dy = cx, top + h * 0.6
    if ice > 0.02:
        r = h * 0.28 * ice
        d.ellipse([S(dx - r), S(dy - r), S(dx + r), S(dy + r)], outline=(235, 248, 255), width=int(S(5)))
    if clear < 0.98:
        g = int(40 + 150 * clear)
        E(d, dx, dy, h * 0.07, h * 0.06, (g, g, g + 10), 0)


def draw_ultrasound(d, x, y, s=1.0, t=0.0, ice=0.0, clear=0.0):
    """ultrasound cart; (x, y) = floor centre. Monitor shows the abstract scan."""
    k = 100 * s
    d.rounded_rectangle([S(x - 0.9 * k), S(y - 2.1 * k), S(x + 0.9 * k), S(y - 1.6 * k)], radius=S(0.1 * k), fill=(236, 240, 246), outline=INK, width=int(S(6 * s)))
    for i in range(5):   # keyboard keys
        d.rounded_rectangle([S(x - 0.7 * k + i * 0.3 * k), S(y - 1.95 * k), S(x - 0.5 * k + i * 0.3 * k), S(y - 1.8 * k)], radius=S(4), fill=(190, 200, 215))
    LN(d, [(x, y - 1.6 * k), (x, y - 0.25 * k)], CL["metal_d"], 0.22 * k)
    d.rounded_rectangle([S(x - 0.6 * k), S(y - 0.3 * k), S(x + 0.6 * k), S(y - 0.12 * k)], radius=S(0.08 * k), fill=CL["metal_d"], outline=INK, width=int(S(5 * s)))
    for wx in (-0.5, 0.5):
        E(d, x + wx * k, y - 0.06 * k, 0.08 * k, 0.08 * k, INK, 0)
    # monitor on an arm
    LN(d, [(x, y - 2.1 * k), (x, y - 2.4 * k)], CL["metal_d"], 0.12 * k)
    mx0, my0, mx1, my1 = x - 1.0 * k, y - 3.65 * k, x + 1.0 * k, y - 2.35 * k
    d.rounded_rectangle([S(mx0), S(my0), S(mx1), S(my1)], radius=S(0.12 * k), fill=(90, 100, 130), outline=INK, width=int(S(7 * s)))
    d.rounded_rectangle([S(mx0 + 0.1 * k), S(my0 + 0.1 * k), S(mx1 - 0.1 * k), S(my1 - 0.1 * k)], radius=S(0.06 * k), fill=CL["screen"])
    draw_scan(d, x, (my0 + my1) / 2 - 0.05 * k, 1.5 * k, 1.0 * k, t, ice, clear)
    # cable + hand probe hanging on the side
    LN(d, [(x + 0.9 * k, y - 1.8 * k), (x + 1.1 * k, y - 1.2 * k), (x + 1.0 * k, y - 0.7 * k)], INK, 0.04 * k)
    d.rounded_rectangle([S(x + 0.92 * k), S(y - 0.75 * k), S(x + 1.1 * k), S(y - 0.45 * k)], radius=S(0.06 * k), fill=(236, 240, 246), outline=INK, width=int(S(4 * s)))


def draw_probe(d, x0, y0, x1, y1, s=1.0):
    """thin silver probe from handle (x0, y0) to tip (x1, y1)."""
    ang = math.atan2(y1 - y0, x1 - x0)
    ca, sa = math.cos(ang), math.sin(ang)
    hl = 150 * s
    hx, hy = x0 - ca * hl, y0 - sa * hl
    thick(d, [(hx, hy), (x0, y0)], (90, 160, 230), 34 * s, 6 * s)          # handle
    thick(d, [(x0, y0), (x1, y1)], CL["metal"], 9 * s, 4 * s)               # shaft
    LN(d, [(x0 - ca * 20 * s, y0 - sa * 20 * s + 0), (hx + ca * 20 * s, hy + sa * 20 * s)], (150, 200, 250), 6 * s)


def draw_snowflake(d, cx, cy, r, col=(255, 255, 255), rot=0.0, w=None):
    w = w or max(3, r * 0.14)
    for i in range(6):
        a = rot + i * math.pi / 3
        ex, ey = cx + math.cos(a) * r, cy + math.sin(a) * r
        LN(d, [(cx, cy), (ex, ey)], col, w)
        for f in (0.55,):
            bx, by = cx + math.cos(a) * r * f, cy + math.sin(a) * r * f
            for da in (-0.6, 0.6):
                LN(d, [(bx, by), (bx + math.cos(a + da) * r * 0.32, by + math.sin(a + da) * r * 0.32)], col, w * 0.8)
    E(d, cx, cy, w * 0.8, w * 0.8, col, 0)


def draw_tissue(d, cx, cy, r, t=0.0, ice=0.0, clear=0.0, sparkle=True):
    """abstract pink tissue disc with soft texture, a small dark tumor dot at the centre;
    ice 0..1 grows a pale-blue frosty ball around the dot; clear 0..1 fades the ball and dot away (healthy pink)."""
    E(d, cx, cy, r, r, CL["tissue"], 8)
    for i in range(16):   # soft cell-like texture
        a = rnd(91, i) * 2 * math.pi; rr = r * (0.2 + 0.72 * rnd(92, i))
        px, py = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        q = r * (0.06 + 0.05 * rnd(93, i))
        E(d, px, py + 2 * math.sin(t * 1.5 + i), q, q * 0.8, CL["tissue_d"], 0)
    fade = 1 - clear
    ir = r * 0.5 * ease_out(ice) * (0.85 + 0.15 * fade)
    if ir > 2 and fade > 0.02:
        col = tuple(int(CL["ice"][j] + (CL["tissue"][j] - CL["ice"][j]) * clear) for j in range(3))
        E(d, cx, cy, ir, ir, col, 6 * fade)
        E(d, cx - ir * 0.25, cy - ir * 0.3, ir * 0.45, ir * 0.3, tint(col, 1.25), 0)
        if sparkle and fade > 0.3:
            for i in range(6):
                a = i / 6 * 2 * math.pi + t * 0.6
                tw = 0.5 + 0.5 * math.sin(t * 5 + i * 1.7)
                draw_snowflake(d, cx + math.cos(a) * ir * 0.72, cy + math.sin(a) * ir * 0.72, ir * 0.12 * (0.6 + 0.6 * tw), (255, 255, 255), rot=t * 0.8)
    tr = r * 0.13 * (1 - 0.9 * clear)
    if tr > 1:
        col = tuple(int(CL["tumor"][j] + (CL["tissue"][j] - CL["tumor"][j]) * clear) for j in range(3))
        E(d, cx, cy, tr, tr * 0.9, col, 5 * fade)


def draw_scalpel_icon(d, cx, cy, s=1.0, ang=-0.6):
    """flat icon: rounded handle + small curved blade, ink outline."""
    k = 100 * s
    ca, sa = math.cos(ang), math.sin(ang)
    def R(u, v): return (cx + ca * u * k - sa * v * k, cy + sa * u * k + ca * v * k)
    thick(d, [R(-0.9, 0), R(0.15, 0)], (120, 140, 200), 0.22 * k, 6 * s)
    poly(d, [R(0.15, -0.1), R(0.75, -0.08), R(0.95, 0.05), R(0.55, 0.12), R(0.15, 0.1)], CL["metal"], 6 * s)


def draw_ruler(d, x, y, cm=3, px_per_cm=150, s=1.0):
    """horizontal ruler starting at (x, y) top-left; numbers every cm."""
    L = cm * px_per_cm + 60
    d.rounded_rectangle([S(x - 30), S(y), S(x + L - 30), S(y + 110 * s)], radius=S(12), fill=(255, 220, 120), outline=INK, width=int(S(7)))
    for i in range(cm * 10 + 1):
        tx = x + i * px_per_cm / 10
        h = 50 if i % 10 == 0 else (32 if i % 5 == 0 else 20)
        LN(d, [(tx, y), (tx, y + h * s)], INK, 5 if i % 10 == 0 else 3)
        if i % 10 == 0:
            text_center(d, tx, y + 80 * s, str(i // 10), 32, fill=INK)


def draw_door(d, cx, y, w, h, col, open_=0.0, icon=None, t=0.0):
    """a door whose leaf swings open (drawn narrowing); y = floor. icon(d, x, y) drawn on the leaf."""
    d.rounded_rectangle([S(cx - w / 2 - 14), S(y - h - 14), S(cx + w / 2 + 14), S(y)], radius=S(16), fill=(120, 100, 90), outline=INK, width=int(S(7)))
    d.rectangle([S(cx - w / 2), S(y - h), S(cx + w / 2), S(y)], fill=(255, 244, 210))      # bright doorway
    if icon:   # big icon inside the doorway, revealed as the leaf swings open
        E(d, cx + w * 0.1, y - h * 0.55, 92, 92, (255, 255, 255), 7)
        icon(d, cx + w * 0.1, y - h * 0.55)
    lw = w * (1 - 0.78 * ease_in_out(open_))
    d.rectangle([S(cx - w / 2), S(y - h), S(cx - w / 2 + lw), S(y)], fill=col, outline=INK, width=int(S(6)))
    E(d, cx - w / 2 + lw - 22, y - h * 0.48, 9, 9, INK, 0)



def draw_doors(d, cx, y, t=0.0, open_l=0.0, open_r=0.0, w=260, h=520, gap=340):
    draw_door(d, cx - gap / 2, y, w, h, (150, 210, 250), open_l, icon=lambda dd, x, yy: draw_snowflake(dd, x, yy, 52, (90, 170, 230), rot=t * 0.5, w=10), t=t)
    draw_door(d, cx + gap / 2, y, w, h, (250, 200, 160), open_r, icon=lambda dd, x, yy: draw_scalpel_icon(dd, x + 10, yy - 5, 0.7), t=t)


# simplified Brazil outline (normalised 0..1 in a w x h box)
BRAZIL = [(0.30, 0.05), (0.42, 0.02), (0.52, 0.08), (0.62, 0.06), (0.72, 0.14), (0.86, 0.20), (0.98, 0.30), (0.96, 0.40),
          (0.88, 0.52), (0.84, 0.66), (0.74, 0.74), (0.66, 0.82), (0.58, 0.90), (0.52, 0.98), (0.46, 0.92), (0.44, 0.82),
          (0.36, 0.72), (0.34, 0.60), (0.22, 0.56), (0.12, 0.46), (0.02, 0.40), (0.04, 0.28), (0.14, 0.24), (0.20, 0.14)]
CENTRES = [(0.66, 0.70), (0.70, 0.66), (0.62, 0.74), (0.74, 0.62), (0.58, 0.80), (0.78, 0.56), (0.68, 0.76), (0.54, 0.86),
           (0.80, 0.48), (0.86, 0.38), (0.60, 0.64), (0.50, 0.70), (0.72, 0.70), (0.90, 0.30), (0.64, 0.58)]
SAO_PAULO = (0.64, 0.74)


def brazil_xy(u, v, cx, cy, w, h):
    return cx - w / 2 + u * w, cy - h / 2 + v * h


def draw_brazil(d, cx, cy, w, h, fill=(120, 200, 120)):
    poly(d, [brazil_xy(u, v, cx, cy, w, h) for u, v in BRAZIL], fill, 9)


def draw_timeline(d, x0, x1, y, t=0.0, months=7, show5=1.0, marker=1.0):
    """0..5-year bar; a pink marker grows to `months` (scaled by marker 0..1); a green flag at 5 years (show5 0..1)."""
    d.rounded_rectangle([S(x0), S(y - 22), S(x1), S(y + 22)], radius=S(22), fill=(236, 240, 246), outline=INK, width=int(S(7)))
    for yr in range(6):
        tx = x0 + (x1 - x0) * yr / 5
        LN(d, [(tx, y + 26), (tx, y + 50)], INK, 5)
        text_center(d, tx, y + 84, f"{yr}y" if yr else "0", 34, fill=INK)
    fx = x0 + (x1 - x0) * (months / 60) * marker
    if fx > x0 + 4:
        d.rounded_rectangle([S(x0 + 4), S(y - 16), S(fx), S(y + 16)], radius=S(16), fill=C["pink"])
        E(d, fx, y, 24, 24, C["pink"], 6)
    if show5 > 0.02:
        gx = x1; sc = pop(show5)
        LN(d, [(gx, y - 20), (gx, y - 20 - 150 * sc)], INK, 8)
        wav = 6 * math.sin(t * 4)
        poly(d, [(gx, y - 20 - 150 * sc), (gx + 90 * sc, y - 5 - 125 * sc + wav), (gx, y - 20 - 100 * sc)], (90, 200, 120), 5)


def draw_home_door(d, x, y, s=1.0, open_=0.0, t=0.0):
    """clinic exit door; doorway shows a sunny path; (x, y) = floor centre."""
    k = 100 * s
    w, h = 2.6 * k, 4.4 * k
    d.rectangle([S(x - w / 2 - 20 * s), S(y - h - 20 * s), S(x + w / 2 + 20 * s), S(y)], fill=(120, 100, 90), outline=INK, width=int(S(7 * s)))
    lay_top = y - h
    d.rectangle([S(x - w / 2), S(lay_top), S(x + w / 2), S(y)], fill=(150, 214, 255))
    E(d, x + w * 0.18, lay_top + h * 0.25, 0.4 * k, 0.4 * k, C["sun"], 0)
    d.rectangle([S(x - w / 2), S(y - h * 0.3), S(x + w / 2), S(y)], fill=(120, 200, 110))
    poly(d, [(x - w * 0.15, y), (x + w * 0.15, y), (x + w * 0.04, y - h * 0.3), (x - w * 0.04, y - h * 0.3)], (236, 214, 170), 0)
    lw = w * (1 - 0.82 * ease_in_out(open_))
    d.rectangle([S(x - w / 2), S(lay_top), S(x - w / 2 + lw), S(y)], fill=CL["door"], outline=INK, width=int(S(6 * s)))
    E(d, x - w / 2 + lw - 0.25 * k, y - h * 0.45, 0.09 * k, 0.09 * k, INK, 0)


def draw_body_icon(d, cx, cy, s=1.0, hl=1.0, t=0.0, col=(170, 190, 230)):
    """plain person icon (head + shoulders); a small glowing circle on the chest area when hl > 0."""
    k = 100 * s
    E(d, cx, cy - 1.1 * k, 0.5 * k, 0.5 * k, col, 7 * s)
    d.rounded_rectangle([S(cx - 0.95 * k), S(cy - 0.5 * k), S(cx + 0.95 * k), S(cy + 1.1 * k)], radius=S(0.6 * k), fill=col, outline=INK, width=int(S(7 * s)))
    if hl > 0.02:
        r = 0.2 * k * (1 + 0.08 * math.sin(t * 4))
        d.ellipse([S(cx + 0.35 * k - r), S(cy - 0.05 * k - r), S(cx + 0.35 * k + r), S(cy - 0.05 * k + r)], outline=C["pink"], width=int(S(6 * s * hl)))


def draw_stage(d, t=0.0, slide=0.0):
    """presentation hall: tall windows with a generic city, big screen (slide 0..1 reveals a check), lectern, audience heads."""
    d.rectangle([0, 0, SW, SH], fill=(70, 76, 120))
    for i, x in enumerate((60, 820)):    # windows with a generic skyline
        d.rounded_rectangle([S(x), S(520), S(x + 200), S(1000)], radius=S(12), fill=(120, 160, 230), outline=INK, width=int(S(6)))
        for j in range(4):
            bx = x + 10 + j * 48; bh = 120 + 140 * rnd(51 + i, j)
            d.rectangle([S(bx), S(1000 - bh), S(bx + 40), S(1000)], fill=(80, 96, 150))
            for wy in range(int(1000 - bh + 16), 990, 34):
                d.rectangle([S(bx + 10), S(wy), S(bx + 18), S(wy + 12)], fill=(255, 226, 140))
    d.rounded_rectangle([S(290), S(560), S(790), S(900)], radius=S(16), fill=(250, 250, 255), outline=INK, width=int(S(8)))
    if slide > 0.02:
        sc = pop(slide)
        E(d, 540, 730, 110 * sc, 110 * sc, (90, 200, 120), 6)
        LN(d, [(490, 730), (528, 770), (600, 690)], (255, 255, 255), 22 * sc)
    d.rectangle([0, S(1100), SW, SH], fill=(110, 86, 120))
    poly(d, [(700, 1120), (840, 1120), (820, 1300), (720, 1300)], (190, 130, 90), 6)   # lectern
    for row in range(2):
        for i in range(7):
            x = 70 + i * 160 + row * 80; y = 1380 + row * 140
            bobv = 4 * math.sin(t * 2 + i + row)
            E(d, x, y + 70 + bobv, 64, 44, [(90, 150, 230), (240, 150, 90), (120, 200, 140), (230, 120, 160)][(i + row) % 4], 5)
            E(d, x, y + bobv, 40, 40, [CL["skin1"], CL["skin2"], CL["skin3"]][(i * 2 + row) % 3], 5)


def draw_shield(d, cx, cy, r, col=(90, 200, 140)):
    pts = [(cx - r, cy - r * 0.8), (cx, cy - r * 1.05), (cx + r, cy - r * 0.8), (cx + r * 0.85, cy + r * 0.35), (cx, cy + r * 1.1), (cx - r * 0.85, cy + r * 0.35)]
    poly(d, pts, col, 8)
    LN(d, [(cx - r * 0.42, cy), (cx - r * 0.08, cy + r * 0.36), (cx + r * 0.48, cy - r * 0.34)], (255, 255, 255), r * 0.17)
