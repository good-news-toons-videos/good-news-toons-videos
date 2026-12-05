"""Space cast for Good News Toons (ep019+): an original flat star-mapping spacecraft, a dot-spiral galaxy,
dormant black holes, a wobbling star with a planet, data drives, a nervous phone and a timeline bar.
Same look as toon.py/toon2.py: ink outlines, flat fills, friendly faces. Design coords (1080x1920), 2x canvas.
Every function is a pure function of its arguments (t = seconds), so stills and re-renders match."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
import craft
from craft import draw_eyes, rnd, tint

SILVER = (226, 230, 240)
SILVER_D = (176, 184, 204)
PANEL = (70, 110, 210)
GOLD = (240, 186, 70)


# ======================================================================= star-mapping spacecraft
def draw_starcraft(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), asleep=0.0):
    """Original flat spacecraft: a wide disc skirt (sunshield) seen at a slight angle, a squat silver
    cylinder on top whose two round telescope windows are its eyes. The skirt's panel seams turn slowly
    (t), like the real thing spinning to scan the sky. asleep 0..1 dims the windows and closes the eyes."""
    rx, ry = 330 * s, 86 * s
    # underside rim (blue solar panels) then top surface
    E(d, x, y + 16 * s, rx, ry, PANEL, 7)
    E(d, x, y, rx, ry, SILVER, 7)
    # rotating panel seams on the top surface (ellipse projection of radial lines)
    for k in range(12):
        a = k / 12 * 2 * math.pi + t * 0.35
        ex, ey = math.cos(a), math.sin(a)
        LN(d, [(x + ex * rx * 0.36, y + ey * ry * 0.36), (x + ex * rx * 0.97, y + ey * ry * 0.97)], SILVER_D, 4 * s)
    E(d, x, y, rx * 0.36, ry * 0.36, (205, 212, 228), 5)
    # body: cylinder
    bw, bh = 150 * s, 150 * s
    top = y - bh
    d.rectangle([S(x - bw), S(top), S(x + bw), S(y - 6 * s)], fill=SILVER)
    LN(d, [(x - bw, top), (x - bw, y - 4 * s)], INK, 7 * s)
    LN(d, [(x + bw, top), (x + bw, y - 4 * s)], INK, 7 * s)
    d.arc([S(x - bw), S(y - 6 * s - 40 * s), S(x + bw), S(y - 6 * s + 40 * s)], 0, 180, fill=INK, width=int(S(7 * s)))
    E(d, x, top, bw, 40 * s, (240, 243, 250), 7)
    # gold foil band
    d.rectangle([S(x - bw + 4 * s), S(top + 92 * s), S(x + bw - 4 * s), S(top + 118 * s)], fill=GOLD)
    # eyes = the two telescope windows
    ey = top + 52 * s
    for sx in (-1, 1):
        E(d, x + sx * 62 * s, ey, 44 * s, 40 * s, (60, 70, 110), 6)
    glowc = tint((150, 220, 255), 1.0 - 0.6 * asleep) if asleep < 1 else (90, 100, 130)
    op = open_ * (1 - asleep)
    if op > 0.05:
        draw_eyes(d, x, ey, 26 * s, open_=op, look=look, gap=124 * s, expr=expr)
    else:   # closed sleepy lids
        for sx in (-1, 1):
            d.arc([S(x + sx * 62 * s - 26 * s), S(ey - 14 * s), S(x + sx * 62 * s + 26 * s), S(ey + 18 * s)], 20, 160, fill=INK, width=int(S(6 * s)))
    # tiny antenna with a blinking light
    LN(d, [(x + 90 * s, top - 20 * s), (x + 110 * s, top - 80 * s)], INK, 6 * s)
    on = 0.5 + 0.5 * math.sin(t * 4)
    E(d, x + 110 * s, top - 86 * s, 12 * s, 12 * s, tint((255, 110, 110), 0.6 + 0.4 * on) if asleep < 0.5 else (120, 120, 130), 4)
    # little smile under the eyes
    if asleep < 0.5:
        d.arc([S(x - 26 * s), S(ey + 36 * s), S(x + 26 * s), S(ey + 66 * s)], 20, 160, fill=INK, width=int(S(6 * s)))


def scan_beam(img, x, y, length, ang, t, col=(150, 220, 255), a=70):
    """soft cone of 'looking' from the craft toward the sky (alpha layer)."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    w = 0.16
    p = [(S(x), S(y)),
         (S(x + math.cos(ang - w) * length), S(y + math.sin(ang - w) * length)),
         (S(x + math.cos(ang + w) * length), S(y + math.sin(ang + w) * length))]
    ld.polygon(p, fill=col + (a,))
    img.alpha_composite(lay)


# ======================================================================= dot-spiral galaxy
def galaxy_points(n=900, seed=5):
    pts = []
    for i in range(n):
        arm = i % 2
        u = rnd(seed, i)
        r = 30 + 400 * u ** 0.8
        th = arm * math.pi + 2.6 * math.log(r / 30 + 1) * 1.15 + (rnd(seed, i + 999) - 0.5) * 0.55
        jr = (rnd(seed, i + 77) - 0.5) * 40
        cols = [(255, 250, 220), (255, 226, 160), (180, 210, 255), (255, 200, 230)]
        pts.append((r + jr, th, cols[int(rnd(seed, i + 5) * 4)], 2.5 + 3.5 * rnd(seed, i + 3), rnd(seed, i + 11)))
    return pts


_GAL = galaxy_points()


def draw_galaxy(img, d, cx, cy, scale=1.0, t=0.0, reveal=1.0, tilt=0.55, spin=0.06):
    """Milky-Way-like spiral of dots; reveal 0..1 adds dots in a fixed order (the map filling in)."""
    craft.glow(img, cx, cy, 120 * scale, col=(255, 236, 190), a=120)
    rot = t * spin
    for (r, th, col, sz, order) in _GAL:
        if order > reveal: continue
        a = th + rot
        px = cx + math.cos(a) * r * scale
        py = cy + math.sin(a) * r * scale * tilt
        tw = 0.75 + 0.25 * math.sin(t * 3 + order * 40)
        rr = sz * scale * tw
        d.ellipse([S(px - rr), S(py - rr), S(px + rr), S(py + rr)], fill=col)
    E(d, cx, cy, 34 * scale, 22 * scale, (255, 246, 214), 0)


def motion_arrow(d, x, y, ang, ln, col=(120, 230, 200), w=8):
    x1, y1 = x + math.cos(ang) * ln, y + math.sin(ang) * ln
    LN(d, [(x, y), (x1, y1)], col, w)
    hx, hy = math.cos(ang), math.sin(ang)
    px, py = -hy, hx
    d.polygon([(S(x1 + hx * 16), S(y1 + hy * 16)), (S(x1 + px * 12), S(y1 + py * 12)), (S(x1 - px * 12), S(y1 - py * 12))], fill=col)


def draw_star(d, x, y, r, col=(255, 230, 130), face=False, t=0.0, open_=1.0):
    E(d, x, y, r, r, col, 6)
    if face:
        draw_eyes(d, x, y - r * 0.1, r * 0.16, open_=open_, gap=r * 0.6)
        d.arc([S(x - r * 0.25), S(y + r * 0.1), S(x + r * 0.25), S(y + r * 0.4)], 20, 160, fill=INK, width=int(S(max(3, r * 0.08))))


# ======================================================================= black hole
def draw_black_hole(img, d, x, y, r, t=0.0, star=True, star_r=None, orbit=2.3, speed=0.6, glow_a=90):
    """dormant black hole: a black disc with a thin warm lensing ring, plus (optionally) a companion
    star orbiting it on a tilted ellipse (drawn behind when on the far side)."""
    a = t * speed
    sx, sy = x + math.cos(a) * r * orbit, y + math.sin(a) * r * orbit * 0.35
    behind = math.sin(a) < 0
    sr = star_r or r * 0.42
    if star:
        d.ellipse([S(x - r * orbit), S(y - r * orbit * 0.35), S(x + r * orbit), S(y + r * orbit * 0.35)], outline=(110, 110, 170), width=int(S(3)))
    if star and behind:
        draw_star(d, sx, sy, sr * 0.9)
    craft.glow(img, x, y, r * 1.2, col=(255, 170, 90), a=glow_a)
    d = ImageDraw.Draw(img)
    E(d, x, y, r * 1.28, r * 1.28, (255, 196, 110), 0)
    E(d, x, y, r * 1.12, r * 1.12, (255, 236, 180), 0)
    E(d, x, y, r, r, (8, 8, 16), 5)
    if star and not behind:
        draw_star(d, sx, sy, sr)
    return d


# ======================================================================= wobbling star + planet
def draw_wobble(d, x, y, t, r=110, speed=1.6, planet_r=26, orbit=300):
    a = t * speed
    wx, wy = x - math.cos(a) * 26, y - math.sin(a) * 10
    d.ellipse([S(x - orbit), S(y - orbit * 0.3), S(x + orbit), S(y + orbit * 0.3)], outline=(120, 130, 190), width=int(S(4)))
    px, py = x + math.cos(a) * orbit, y + math.sin(a) * orbit * 0.3
    if math.sin(a) < 0:
        E(d, px, py, planet_r, planet_r, (110, 200, 160), 5)
    draw_star(d, wx, wy, r, face=True, t=t)
    if math.sin(a) >= 0:
        E(d, px, py, planet_r, planet_r, (110, 200, 160), 5)
    # tiny wobble arrows
    for sgn in (-1, 1):
        motion_arrow(d, wx + sgn * (r + 30), wy, 0 if sgn > 0 else math.pi, 36, col=(255, 210, 120), w=6)


# ======================================================================= data drives
def draw_drive(d, x, y, s=1.0, col=(90, 100, 130), led=True, t=0.0):
    w, h = 120 * s, 70 * s
    d.rounded_rectangle([S(x - w / 2 + 6 * s), S(y - h / 2 + 8 * s), S(x + w / 2 + 6 * s), S(y + h / 2 + 8 * s)], radius=S(12 * s), fill=INK)
    d.rounded_rectangle([S(x - w / 2), S(y - h / 2), S(x + w / 2), S(y + h / 2)], radius=S(12 * s), fill=col, outline=INK, width=int(S(5 * s)))
    d.rounded_rectangle([S(x - w / 2 + 12 * s), S(y - h / 2 + 12 * s), S(x + w / 2 - 34 * s), S(y - 2 * s)], radius=S(6 * s), fill=tint(col, 1.5))
    if led:
        on = 0.5 + 0.5 * math.sin(t * 9 + x * 0.05 + y * 0.03)
        E(d, x + w / 2 - 18 * s, y + h / 2 - 16 * s, 7 * s, 7 * s, tint((90, 230, 140), 0.55 + 0.45 * on), 0)


# ======================================================================= nervous phone (humor gag)
def draw_phone(d, x, y, s=1.0, t=0.0, prog=0.0, sweat=0.0, expr="happy", open_=1.0, full=False, squash=0.0):
    w, h = 300 * s * (1 + squash * 0.5), 560 * s * (1 - squash)
    top = y - h
    d.rounded_rectangle([S(x - w / 2 + 10), S(top + 14), S(x + w / 2 + 10), S(y + 14)], radius=S(46 * s), fill=INK)
    d.rounded_rectangle([S(x - w / 2), S(top), S(x + w / 2), S(y)], radius=S(46 * s), fill=(250, 120, 110), outline=INK, width=int(S(7)))
    scr = [x - w / 2 + 22 * s, top + 40 * s, x + w / 2 - 22 * s, y - 40 * s]
    d.rounded_rectangle([S(v) for v in scr], radius=S(26 * s), fill=(245, 248, 255), outline=INK, width=int(S(5)))
    cx = x
    fy = top + h * 0.33
    draw_eyes(d, cx, fy, 26 * s, open_=open_, gap=110 * s, expr=expr, look=(0, 0.4 if expr == "wow" else 0))
    if expr == "wow":
        E(d, cx, fy + 78 * s, 18 * s, 22 * s, INK, 0)
    else:
        d.arc([S(cx - 30 * s), S(fy + 46 * s), S(cx + 30 * s), S(fy + 80 * s)], 20, 160, fill=INK, width=int(S(6)))
    # progress bar
    by = top + h * 0.66
    bx0, bx1 = scr[0] + 26 * s, scr[2] - 26 * s
    d.rounded_rectangle([S(bx0), S(by - 20 * s), S(bx1), S(by + 20 * s)], radius=S(20 * s), fill=(220, 226, 240), outline=INK, width=int(S(4)))
    pw = (bx1 - bx0) * clamp(prog)
    if pw > 8:
        d.rounded_rectangle([S(bx0), S(by - 20 * s), S(bx0 + pw), S(by + 20 * s)], radius=S(20 * s), fill=(255, 90, 90) if full else (90, 190, 255))
    # sweat drops sliding down the side
    for k in range(3):
        if sweat <= 0: break
        ph = (t * 0.9 + k * 0.33) % 1.0
        sx = x + w / 2 + 26 + k * 18
        sy = top + 60 + ph * 220
        a = math.sin(ph * math.pi) * sweat
        if a > 0.15:
            r = 12 * a
            d.polygon([(S(sx), S(sy - r * 1.8)), (S(sx + r), S(sy)), (S(sx - r), S(sy))], fill=(130, 200, 255))
            d.ellipse([S(sx - r), S(sy - r), S(sx + r), S(sy + r)], fill=(130, 200, 255))


# ======================================================================= timeline bar
def draw_timeline(d, x0, x1, y, frac, labels=("2014", "2020"), col=(90, 210, 160), size=46):
    d.rounded_rectangle([S(x0), S(y - 24), S(x1), S(y + 24)], radius=S(24), fill=(60, 64, 110), outline=INK, width=int(S(6)))
    fx = x0 + (x1 - x0) * clamp(frac)
    if fx - x0 > 20:
        d.rounded_rectangle([S(x0), S(y - 24), S(fx), S(y + 24)], radius=S(24), fill=col, outline=INK, width=int(S(6)))
    text_center(d, x0 + 30, y + 80, labels[0], size, fill=C["white"])
    if frac > 0.97:
        text_center(d, x1 - 30, y + 80, labels[1], size, fill=C["white"])


def calendar_card(img, cx, cy, top_text, big_text, p, col=(120, 170, 230), size=120, w=420, h=400, rot=-2):
    """a flip-calendar card that eases in (p 0..1), slide-up 100 px."""
    if p <= 0.02: return
    lay = Image.new("RGBA", (int(S(w + 30)), int(S(h + 30))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(14), S(18), S(w + 14), S(h + 18)], radius=S(28), fill=INK)
    ld.rounded_rectangle([0, 0, S(w), S(h)], radius=S(28), fill=C["white"], outline=INK, width=int(S(8)))
    ld.rounded_rectangle([0, 0, S(w), S(h * 0.27)], radius=S(28), fill=col, outline=INK, width=int(S(8)))
    ld.rectangle([S(4), S(h * 0.17), S(w - 4), S(h * 0.27 - 4)], fill=col)
    text_center(ld, w / 2, h * 0.14, top_text, 44, fill=C["white"])
    text_center(ld, w / 2, h * 0.62, big_text, size)
    paste_scaled(img, lay, cx, cy + 100 * (1 - p), 0.9 + 0.1 * p, rot=rot, alpha=p)
