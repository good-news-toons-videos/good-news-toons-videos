"""Solar cast for Good News Toons (ep031+): friendly solar panels that tilt toward a smiling Sun, solar-farm rows,
a battery buddy, a house with rooftop panels, hand-drawn US state shapes with faces, a two-step podium and a
generic crown, a rolling odometer, a stacked share bar and a doubling line chart.
Flat look of toon.py/toon2.py: ink outlines, flat fills. Design coords (1080x1920) on the 2x canvas.
Every function is a pure function of its arguments (t = seconds), so stills and re-renders match."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, thick, INK
from craft import draw_eyes, rnd, tint

SOL = dict(cell=(58, 96, 196), cell_l=(96, 140, 230), frame=(214, 222, 236), post=(150, 158, 176),
           sky1=(128, 200, 250), sky2=(226, 244, 255), ground=(150, 206, 110), ground_d=(118, 178, 92),
           sun=(255, 210, 70), sun_d=(250, 170, 50), tx=(255, 150, 70), ca=(120, 180, 255), az=(240, 120, 110),
           ore=(120, 200, 140), al=(200, 150, 230), gold=(255, 200, 60), hat=(255, 196, 40))

_BG = {}


def solar_bg(kind="day"):
    """cached sky + rolling green ground (kind 'day' or 'dawn')."""
    if kind in _BG:
        return _BG[kind]
    top, bot = (SOL["sky1"], SOL["sky2"]) if kind == "day" else ((255, 176, 140), (255, 232, 196))
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    for x0, w, h, col in ((-100, 620, 150, (176, 220, 150)), (420, 760, 120, (166, 214, 140))):
        d.ellipse([S(x0), S(1150 - h), S(x0 + w), S(1150 + h)], fill=col)
    d.rectangle([0, S(1150), SW, SH], fill=SOL["ground"])
    wavy_band(d, 1150, 12, 320, 0.4, SOL["ground"])
    for i in range(40):
        x = rnd(41, i) * 1080; y = 1190 + rnd(42, i) ** 1.3 * 720
        for k in range(3):
            LN(d, [(x + k * 8 - 8, y), (x + k * 10 - 12, y - 16 - 6 * k)], SOL["ground_d"], 5)
    _BG[kind] = img
    return img


# ======================================================================= the Sun
def draw_sun(d, x, y, r, t=0.0, open_=1.0, expr="happy", badge=0.0):
    """smiling sun; rays turn slowly. badge 0..1 pops a little work-ID badge on a lanyard."""
    for k in range(12):
        a = k / 12 * 2 * math.pi + t * 0.25
        L = r * (1.35 + 0.08 * math.sin(t * 3 + k))
        p1 = (x + math.cos(a) * r * 1.08, y + math.sin(a) * r * 1.08)
        p2 = (x + math.cos(a) * L, y + math.sin(a) * L)
        thick(d, [p1, p2], SOL["sun_d"], r * 0.13, 4)
    E(d, x, y, r, r, SOL["sun"], 7)
    draw_eyes(d, x, y - r * 0.12, r * 0.13, open_=open_, expr=expr, gap=r * 0.62)
    d.arc([S(x - r * 0.3), S(y + r * 0.05), S(x + r * 0.3), S(y + r * 0.45)], 20, 160, fill=INK, width=int(S(max(4, r * 0.06))))
    for sx in (-1, 1):
        E(d, x + sx * r * 0.5, y + r * 0.2, r * 0.12, r * 0.07, (255, 150, 110), 0)
    if badge > 0.02:
        b = badge
        LN(d, [(x - r * 0.35, y + r * 0.6), (x, y + r * (0.95 + 0.25 * b)), (x + r * 0.35, y + r * 0.6)], (220, 60, 80), 5)
        bw, bh = r * 0.42 * b, r * 0.3 * b
        cy = y + r * (1.05 + 0.25 * b)
        d.rounded_rectangle([S(x - bw), S(cy - bh), S(x + bw), S(cy + bh)], radius=S(8), fill=C["white"], outline=INK, width=int(S(5)))
        if b > 0.6:
            text_center(d, x, cy - bh * 0.25, "STAFF", max(10, int(r * 0.13)))
            LN(d, [(x - bw * 0.6, cy + bh * 0.45), (x + bw * 0.6, cy + bh * 0.45)], (150, 150, 170), 4)


# ======================================================================= panels
def draw_hardhat(d, x, y, w):
    d.pieslice([S(x - w / 2), S(y - w * 0.55), S(x + w / 2), S(y + w * 0.45)], 180, 360, fill=SOL["hat"], outline=INK, width=int(S(5)))
    LN(d, [(x - w * 0.62, y - w * 0.05), (x + w * 0.62, y - w * 0.05)], INK, 9)
    LN(d, [(x - w * 0.6, y - w * 0.05), (x + w * 0.6, y - w * 0.05)], SOL["hat"], 5)


def draw_panel(d, x, base, s=1.0, tilt=0.0, t=0.0, open_=1.0, expr="happy", face=True, hat=0.0, look=(0.0, 0.0), shine=None):
    """a solar panel on a post standing on (x, base). tilt -1..1 leans its face toward the sun (left/right).
    hat 0..1 drops a tiny hard hat onto its top edge."""
    k = 100 * s
    LN(d, [(x, base), (x, base - 1.1 * k)], INK, 0.2 * k)
    LN(d, [(x, base), (x, base - 1.1 * k)], SOL["post"], 0.12 * k)
    E(d, x, base, 0.3 * k, 0.07 * k, SOL["ground_d"], 0)
    cy = base - 1.55 * k
    w, h = 1.25 * k, 0.8 * k
    sk = tilt * 0.35 * k              # shear: top edge leans toward the sun
    pts = [(x - w / 2 + sk, cy - h / 2), (x + w / 2 + sk, cy - h / 2), (x + w / 2 - sk, cy + h / 2), (x - w / 2 - sk, cy + h / 2)]
    poly(d, pts, SOL["frame"], max(3, 6 * s))
    inner = [(px + (x - px) * 0.08, py + (cy - py) * 0.1) for px, py in pts]
    poly(d, inner, SOL["cell"], 0)
    # cell grid
    for i in range(1, 4):
        u = i / 4
        a = (inner[0][0] + (inner[1][0] - inner[0][0]) * u, inner[0][1]); b = (inner[3][0] + (inner[2][0] - inner[3][0]) * u, inner[3][1])
        LN(d, [a, b], SOL["cell_l"], max(2, 3 * s))
    for j in range(1, 3):
        v = j / 3
        a = (inner[0][0] + (inner[3][0] - inner[0][0]) * v, inner[0][1] + (inner[3][1] - inner[0][1]) * v)
        b = (inner[1][0] + (inner[2][0] - inner[1][0]) * v, inner[1][1] + (inner[2][1] - inner[1][1]) * v)
        LN(d, [a, b], SOL["cell_l"], max(2, 3 * s))
    # moving glint
    g = (t * 0.35 + (shine if shine is not None else rnd(int(x), 1))) % 1.6
    if g < 1.0:
        gx = inner[0][0] + (inner[1][0] - inner[0][0]) * g
        LN(d, [(gx - 0.08 * k, cy - h * 0.4), (gx - 0.3 * k, cy + h * 0.4)], (170, 200, 255), max(3, 10 * s))
    if face:
        draw_eyes(d, x + tilt * 0.06 * k, cy - 0.06 * k, 0.1 * k, open_=open_, expr=expr, gap=0.42 * k, look=look)
        d.arc([S(x - 0.12 * k), S(cy + 0.02 * k), S(x + 0.12 * k), S(cy + 0.2 * k)], 20, 160, fill=C["white"], width=int(S(max(3, 5 * s))))
    if hat > 0.02:
        draw_hardhat(d, x + sk * 0.6, cy - h / 2 - 0.04 * k - 60 * s * (1 - hat), 0.5 * k)


def solar_rows(d, t, rows=3, y0=1300, s=0.55, tilt=0.4, faces=True, seed=0, n=6, x0=90, dx=180, hat=0.0, look=(0.0, 0.0)):
    """farm rows, far rows smaller and higher; each panel blinks on its own seed."""
    from craft import blink
    for r in range(rows):
        sc = s * (0.7 + 0.3 * r / max(1, rows - 1))
        yy = y0 + r * 150
        for i in range(n):
            xx = x0 + i * dx + (r % 2) * dx * 0.5
            draw_panel(d, xx, yy, sc, tilt, t, open_=blink(t, seed + r * 10 + i), face=faces, shine=rnd(seed + r, i), hat=hat, look=look)


def draw_house(d, x, base, s=1.0, panels=1.0, t=0.0):
    """small house with rooftop panels (panels 0..1 = how many of the 4 are on)."""
    k = 100 * s
    d.rectangle([S(x - 1.6 * k), S(base - 1.8 * k), S(x + 1.6 * k), S(base)], fill=(250, 236, 214), outline=INK, width=int(S(6)))
    poly(d, [(x - 2.0 * k, base - 1.7 * k), (x - 0.2 * k, base - 3.2 * k), (x + 0.2 * k, base - 3.2 * k), (x + 2.0 * k, base - 1.7 * k)], (200, 96, 80), 6)
    d.rectangle([S(x - 0.4 * k), S(base - 1.1 * k), S(x + 0.4 * k), S(base)], fill=(150, 100, 70), outline=INK, width=int(S(5)))
    for sx in (-1, 1):
        d.rectangle([S(x + sx * 1.0 * k - 0.32 * k), S(base - 1.35 * k), S(x + sx * 1.0 * k + 0.32 * k), S(base - 0.75 * k)], fill=(180, 220, 250), outline=INK, width=int(S(5)))
    nP = 4
    for i in range(nP):
        u = clamp(panels * nP - i)
        if u <= 0: continue
        px = x - 1.45 * k + i * 0.42 * k + 0.2 * k
        py = base - 1.85 * k - i * 0.34 * k - 0.18 * k - 40 * (1 - ease_out(u))
        poly(d, [(px - 0.2 * k, py + 0.15 * k), (px + 0.2 * k, py - 0.18 * k), (px + 0.36 * k, py - 0.05 * k), (px - 0.04 * k, py + 0.28 * k)], SOL["cell"], 4)


# ======================================================================= states (hand-drawn approximations)
STATES = {
    "TEXAS": [(-0.35, -1), (-0.1, -1), (-0.1, -0.45), (0.5, -0.38), (0.78, -0.28), (0.82, 0.18), (0.62, 0.42), (0.3, 0.62), (0.16, 1.0),
              (-0.06, 0.84), (-0.26, 0.45), (-0.46, 0.28), (-0.66, 0.34), (-0.86, 0.08), (-1.0, -0.12), (-0.35, -0.16)],
    "CALIFORNIA": [(-0.6, -1), (-0.05, -1), (-0.05, -0.36), (0.6, 0.34), (0.66, 0.56), (0.46, 1.0), (0.04, 0.95), (-0.06, 0.7), (-0.4, 0.36), (-0.58, -0.02)],
    "ARIZONA": [(-0.8, -1), (0.8, -1), (0.8, 1), (0.12, 1), (-0.88, 0.48), (-0.8, -0.2)],
    "OREGON": [(-1, -0.6), (-0.62, -0.9), (0.78, -0.8), (1.0, -0.5), (0.9, 0.9), (-0.95, 0.9)],
    "ALABAMA": [(-0.6, -1), (0.5, -1), (0.8, 0.6), (-0.2, 0.65), (-0.1, 1), (-0.42, 1)],
}


def draw_state(d, name, cx, cy, s=200, fill=None, label=True, face=False, open_=1.0, expr="happy", squash=0.0, lsize=None):
    """state outline as a flat character; (cx, cy) centre, s = half-size in px. squash > 0 flattens about the bottom."""
    pts = STATES[name]
    sy = 1 - squash; sx = 1 + squash * 0.6
    bottom = cy + s
    P = [(cx + px * s * sx, bottom - (1 - py) * s * sy) for px, py in pts]
    poly(d, P, fill or (220, 220, 220), 7)
    my = bottom - s * sy
    if face:
        draw_eyes(d, cx, my - s * 0.1, s * 0.11, open_=open_, expr=expr, gap=s * 0.4)
        d.arc([S(cx - s * 0.16), S(my + s * 0.02), S(cx + s * 0.16), S(my + s * 0.22)], 20, 160, fill=INK, width=int(S(max(4, s * 0.035))))
    if label:
        text_center(d, cx, my + s * (0.45 if face else 0.0), name, lsize or max(22, int(s * 0.17)), fill=C["white"], stroke=4, stroke_fill=INK)


# ======================================================================= podium + crown
def draw_podium(d, cx, base, s=1.0):
    k = 100 * s
    # step 1 (centre-left, tall) and step 2 (right, lower)
    d.rectangle([S(cx - 2.6 * k), S(base - 1.4 * k), S(cx - 0.1 * k), S(base)], fill=(250, 214, 110), outline=INK, width=int(S(7)))
    d.rectangle([S(cx - 0.1 * k), S(base - 0.85 * k), S(cx + 2.4 * k), S(base)], fill=(220, 226, 240), outline=INK, width=int(S(7)))
    text_center(d, cx - 1.35 * k, base - 0.65 * k, "1", int(0.8 * k))
    text_center(d, cx + 1.15 * k, base - 0.4 * k, "2", int(0.6 * k))


def draw_crown(d, x, y, s=1.0, rot=0.0):
    """generic gold crown centred at (x, y) (base line at y)."""
    k = 100 * s
    pts = [(-0.6, 0), (-0.6, -0.55), (-0.3, -0.25), (0, -0.7), (0.3, -0.25), (0.6, -0.55), (0.6, 0)]
    ca, sa = math.cos(rot), math.sin(rot)
    P = [(x + (px * ca - py * sa) * k, y + (px * sa + py * ca) * k) for px, py in pts]
    poly(d, P, SOL["gold"], 6)
    for px, py in ((-0.6, -0.55), (0, -0.7), (0.6, -0.55)):
        qx, qy = x + (px * ca - py * sa) * k, y + (px * sa + py * ca) * k
        E(d, qx, qy, 0.09 * k, 0.09 * k, (255, 110, 150), 4)


# ======================================================================= data props
def draw_odometer(d, cx, cy, value, digits=3, s=1.0, unit="GW"):
    """rolling odometer: value (float) rolls each wheel; the last wheel turns smoothly, others tick near carries."""
    k = 100 * s
    w = digits * 1.1 * k + 0.4 * k
    d.rounded_rectangle([S(cx - w / 2 - 0.2 * k), S(cy - 0.95 * k), S(cx + w / 2 + 1.5 * k), S(cy + 0.95 * k)], radius=S(0.3 * k), fill=(60, 64, 90), outline=INK, width=int(S(8)))
    for i in range(digits):
        place = 10 ** (digits - 1 - i)
        v = value / place
        frac = v - math.floor(v)
        cur = int(math.floor(v)) % 10
        roll = clamp((frac - 0.8) / 0.2) if place > 1 else frac
        if place == 1: roll = frac
        x = cx - w / 2 + 0.2 * k + i * 1.1 * k + 0.5 * k
        d.rounded_rectangle([S(x - 0.45 * k), S(cy - 0.75 * k), S(x + 0.45 * k), S(cy + 0.75 * k)], radius=S(0.12 * k), fill=C["white"], outline=INK, width=int(S(5)))
        for j, dg in enumerate((cur, (cur + 1) % 10)):
            yy = cy + (j - roll) * 1.3 * k
            if abs(yy - cy) < 0.95 * k:
                text_center(d, x, yy, str(dg), int(1.0 * k))
        d.rectangle([S(x - 0.45 * k), S(cy - 1.0 * k), S(x + 0.45 * k), S(cy - 0.76 * k)], fill=(60, 64, 90))
        d.rectangle([S(x - 0.45 * k), S(cy + 0.76 * k), S(x + 0.45 * k), S(cy + 1.0 * k)], fill=(60, 64, 90))
    text_center(d, cx + w / 2 + 0.7 * k, cy, unit, int(0.55 * k), fill=SOL["sun"])


def draw_share_bar(d, x, y, w, h, frac, col=(255, 196, 60), rest=(200, 206, 220), label="76%"):
    """horizontal 100% bar filled to frac with a label on the filled part."""
    d.rounded_rectangle([S(x), S(y), S(x + w), S(y + h)], radius=S(h / 2), fill=rest, outline=INK, width=int(S(7)))
    fw = w * clamp(frac)
    if fw > h:
        d.rounded_rectangle([S(x), S(y), S(x + fw), S(y + h)], radius=S(h / 2), fill=col, outline=INK, width=int(S(7)))
    if frac > 0.3 and label:
        text_center(d, x + fw / 2, y + h / 2, label, int(h * 0.55))


def draw_line_chart(d, x, y, w, h, u, ymax=2.2):
    """axes + a rising line from 1x to 2x over five years, drawn up to u (0..1)."""
    LN(d, [(x, y), (x, y + h), (x + w, y + h)], INK, 7)
    for i in range(6):
        gx = x + w * i / 5
        LN(d, [(gx, y + h), (gx, y + h + 16)], INK, 5)
    for lv in (1, 2):
        gy = y + h - h * lv / ymax
        for k in range(12):
            LN(d, [(x + k * w / 12, gy), (x + k * w / 12 + w / 26, gy)], (180, 186, 204), 4)
        text_center(d, x - 46, gy, f"{lv}x", 34)
    pts = []
    n = 24
    for i in range(int(n * clamp(u)) + 1):
        f = i / n
        pts.append((x + w * f, y + h - h * (1 + f ** 1.1) / ymax))
    if len(pts) > 1:
        thick(d, pts, SOL["sun_d"], 14, 5)
        E(d, pts[-1][0], pts[-1][1], 16, 16, SOL["sun"], 5)
