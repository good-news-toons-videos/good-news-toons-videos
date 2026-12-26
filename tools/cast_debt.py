"""Cast for ep043 (a Columbia, SC church erases medical debt, Dec 2026). Refs: refs/episodes/ep043.md.
$1 coin character with an eraser, medical bills, a small brick-and-white church, a fundraising thermometer, mailbox + letter.
Generic props only: no real logos, no real currency art, no real people's likenesses."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint, rnd
from rigkit import *

GOLD, PAPER, RED = (255, 206, 72), (255, 252, 244), (232, 80, 92)


def draw_dollar(d, x, y, s=1.0, t=0.0, open_=1.0, expr="happy", look=(0.0, 0.0), hands=None, label="$1", wide=1.0):
    """round $1 coin character; (x, y) = centre. hands = ((lx, ly), (rx, ry)) in body units (radius = 1, y up)."""
    k = 100 * s; ow = 6 * s ** 0.5; P = lambda a, b: (x + a * k, y - b * k)
    hands = hands or ((-1.35, -0.35 + 0.05 * math.sin(t * 3)), (1.35, -0.35 - 0.05 * math.sin(t * 3)))
    for sg, h in ((-1, hands[0]), (1, hands[1])):
        a = P(sg * 0.82, -0.05); b = P(*h); m = ((a[0] + b[0]) / 2 + sg * 0.05 * k, (a[1] + b[1]) / 2 + 0.16 * k)
        merged(d, [CAP(curve(a, m, b, 8), 0.16 * k, tint(GOLD, 0.86)), EL(b[0], b[1], 0.14 * k, 0.14 * k, GOLD)], ow * 0.8)
    for sg in (-1, 1): merged(d, [CAP([P(sg * 0.34, -0.85), P(sg * 0.36, -1.24)], 0.17 * k, tint(GOLD, 0.86)), EL(*P(sg * 0.42, -1.28), 0.2 * k, 0.11 * k, tint(GOLD, 0.8))], ow * 0.8)
    E(d, x + 0.08 * k, y + 0.06 * k, k, k, tint(GOLD, 0.72), ow); E(d, x, y, k, k, GOLD, ow); E(d, x, y, 0.82 * k, 0.82 * k, (255, 224, 120), 4 * s)
    text_center(d, x, y - 0.4 * k, label, 0.5 * k, fill=(190, 130, 30))
    for ex in (-0.28, 0.28): eye(d, x + ex * k, y + 0.12 * k, 0.15 * k, open_, look, expr)
    smile(d, x, y + 0.42 * k, 0.15 * k, expr, 5 * s ** 0.5)
    for ex in (-0.52, 0.52): E(d, x + ex * k, y + 0.34 * k, 0.09 * k, 0.06 * k, (255, 150, 110), 0)


def draw_eraser(d, x, y, s=1.0, ang=0.0):
    k = 100 * s; ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + (u * ca - v * sa) * k, y + (u * sa + v * ca) * k)
    merged(d, [PG([P(-0.5, -0.26), P(0.5, -0.26), P(0.5, 0.26), P(-0.5, 0.26)], (255, 140, 170))], 5); d.polygon([(S(a), S(b)) for a, b in (P(-0.5, -0.26), P(0.08, -0.26), P(0.08, 0.26), P(-0.5, 0.26))], fill=(90, 160, 240)); LN(d, [P(0.08, -0.26), P(0.08, 0.26)], INK, 4)


def draw_bill(img, x, y, w, amount="$100", gone=0.0, rot=0.0, scale=1.0, title="MEDICAL BILL", stamp=0.0, face=None, t=0.0):
    """a medical bill sheet; gone 0..1 wipes its contents away (left to right). Drawn on its own layer, so it can rotate/scale."""
    if scale <= 0.02: return
    h = w * 1.28; lay = Image.new("RGBA", (int(S(w + 40)), int(S(h + 40))), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([S(16), S(20), S(w + 22), S(h + 26)], radius=S(w * 0.04), fill=INK); d.rounded_rectangle([S(8), S(8), S(w + 8), S(h + 8)], radius=S(w * 0.04), fill=PAPER, outline=INK, width=max(2, int(S(w * 0.016))))
    cx = 8 + w / 2; con = Image.new("RGBA", lay.size, (0, 0, 0, 0)); c = ImageDraw.Draw(con)
    c.rectangle([S(8 + w * 0.08), S(8 + h * 0.06), S(8 + w * 0.92), S(8 + h * 0.2)], fill=RED); text_center(c, cx, 8 + h * 0.13, title, w * 0.088, fill=(255, 255, 255))
    px, py, q = 8 + w * 0.2, 8 + h * 0.32, w * 0.07; c.rounded_rectangle([S(px - q), S(py - q * 0.34), S(px + q), S(py + q * 0.34)], radius=S(3), fill=RED); c.rounded_rectangle([S(px - q * 0.34), S(py - q), S(px + q * 0.34), S(py + q)], radius=S(3), fill=RED)
    for i in range(4): c.line([S(8 + w * (0.34 if i < 2 else 0.12)), S(8 + h * (0.29 + 0.07 * i)), S(8 + w * (0.88 - 0.12 * (i % 2))), S(8 + h * (0.29 + 0.07 * i))], fill=(196, 200, 214), width=max(2, int(S(w * 0.026))))
    text_center(c, cx, 8 + h * 0.74, amount, w * (0.3 if len(amount) < 6 else 0.155), fill=INK)
    if face:
        for ex in (-0.1, 0.1): eye(c, cx + ex * w, 8 + h * 0.52, w * 0.05, 1.0, (0, 0), face)
    if gone > 0:   # ragged eraser edge
        a = con.getchannel("A"); m = Image.new("L", con.size, 255); md = ImageDraw.Draw(m); e = S(8 + w * (-0.06 + 1.14 * gone)); H_ = con.size[1]
        md.polygon([(0, 0)] + [(e + S(w * 0.035) * math.sin(j * 1.9) , H_ * j / 16) for j in range(17)] + [(0, H_)], fill=0); con.putalpha(Image.composite(a, Image.new("L", con.size, 0), m))
    lay.alpha_composite(con)
    if stamp > 0.02:
        st_ = Image.new("RGBA", (int(S(w * 1.1)), int(S(w * 0.36))), (0, 0, 0, 0)); sd = ImageDraw.Draw(st_); sd.rounded_rectangle([S(6), S(6), st_.width - S(6), st_.height - S(6)], radius=S(w * 0.04), fill=(226, 250, 234), outline=(38, 160, 86), width=int(S(w * 0.026))); text_center(sd, w * 0.55, w * 0.18, "CANCELED", w * 0.17, fill=(38, 160, 86)); paste_scaled(lay, st_, cx, 8 + h * 0.52, stamp, rot=14)
    if rot: lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    paste_scaled(img, lay, x, y, scale)


def draw_church(d, x, base, s=1.0, t=0.0, lit=1.0):
    """small red-brick church, white steeple, round window; a plain sign, no real building copied."""
    k = 100 * s; br, wh = (206, 104, 82), (252, 248, 238)
    d.rectangle([S(x - 1.9 * k), S(base - 2.1 * k), S(x + 1.9 * k), S(base)], fill=br, outline=INK, width=int(S(7)))
    for r in range(9):
        for c in range(9):
            if rnd(77, r * 9 + c) > 0.55: d.rectangle([S(x - 1.8 * k + c * 0.4 * k + (r % 2) * 0.16 * k), S(base - 2.0 * k + r * 0.22 * k), S(x - 1.8 * k + c * 0.4 * k + (r % 2) * 0.16 * k + 0.2 * k), S(base - 2.0 * k + r * 0.22 * k + 0.08 * k)], fill=tint(br, 0.88))
    poly(d, [(x - 2.15 * k, base - 2.05 * k), (x, base - 3.3 * k), (x + 2.15 * k, base - 2.05 * k)], (112, 104, 130), 8); poly(d, [(x - 1.6 * k, base - 2.12 * k), (x, base - 3.02 * k), (x + 1.6 * k, base - 2.12 * k)], wh, 6)
    d.rectangle([S(x - 0.42 * k), S(base - 4.0 * k), S(x + 0.42 * k), S(base - 3.0 * k)], fill=wh, outline=INK, width=int(S(7))); poly(d, [(x - 0.55 * k, base - 3.95 * k), (x, base - 5.1 * k), (x + 0.55 * k, base - 3.95 * k)], (112, 104, 130), 7)
    LN(d, [(x, base - 5.1 * k), (x, base - 5.5 * k)], INK, 9); LN(d, [(x - 0.15 * k, base - 5.36 * k), (x + 0.15 * k, base - 5.36 * k)], INK, 9)
    E(d, x, base - 3.5 * k, 0.2 * k, 0.2 * k, (255, 214, 110), 5); E(d, x, base - 2.5 * k, 0.27 * k, 0.27 * k, (255, 224, 130), 6); LN(d, [(x - 0.27 * k, base - 2.5 * k), (x + 0.27 * k, base - 2.5 * k)], INK, 4); LN(d, [(x, base - 2.77 * k), (x, base - 2.23 * k)], INK, 4)
    for wx in (-1.25, 1.25): d.pieslice([S(x + (wx - 0.3) * k), S(base - 1.75 * k), S(x + (wx + 0.3) * k), S(base - 1.15 * k)], 180, 360, fill=(255, 224, 130), outline=INK, width=int(S(6))); d.rectangle([S(x + (wx - 0.3) * k), S(base - 1.46 * k), S(x + (wx + 0.3) * k), S(base - 0.7 * k)], fill=(255, 224, 130), outline=INK, width=int(S(6))); LN(d, [(x + wx * k, base - 1.7 * k), (x + wx * k, base - 0.72 * k)], INK, 4)
    d.pieslice([S(x - 0.5 * k), S(base - 1.75 * k), S(x + 0.5 * k), S(base - 0.75 * k)], 180, 360, fill=(150, 96, 70), outline=INK, width=int(S(7))); d.rectangle([S(x - 0.5 * k), S(base - 1.26 * k), S(x + 0.5 * k), S(base)], fill=(150, 96, 70), outline=INK, width=int(S(7))); LN(d, [(x, base - 1.72 * k), (x, base)], INK, 5)
    for hx in (-0.1, 0.1): E(d, x + hx * k, base - 0.7 * k, 0.045 * k, 0.045 * k, GOLD, 3)


def draw_home(d, x, base, s=1.0, col=(255, 214, 150), roof=(110, 150, 210)):
    k = 100 * s; d.rectangle([S(x - 0.8 * k), S(base - 1.0 * k), S(x + 0.8 * k), S(base)], fill=col, outline=INK, width=int(S(6))); poly(d, [(x - 1.0 * k, base - 0.97 * k), (x, base - 1.75 * k), (x + 1.0 * k, base - 0.97 * k)], roof, 6)
    d.rounded_rectangle([S(x - 0.18 * k), S(base - 0.62 * k), S(x + 0.18 * k), S(base)], radius=S(5), fill=(150, 100, 74), outline=INK, width=int(S(4)))
    for wx in (-0.5, 0.5): d.rectangle([S(x + (wx - 0.16) * k), S(base - 0.72 * k), S(x + (wx + 0.16) * k), S(base - 0.38 * k)], fill=(255, 240, 170), outline=INK, width=int(S(4)))


def draw_goal(d, x, base, h, frac, goal=25 / 30, w=120, t=0.0):
    """fundraising thermometer: frac 0..1 of its height; a goal line at `goal`."""
    d.rounded_rectangle([S(x - w / 2), S(base - h - 40), S(x + w / 2), S(base)], radius=S(w / 2), fill=PAPER, outline=INK, width=int(S(8))); E(d, x, base + 20, w * 0.82, w * 0.82, RED, 8)
    top = base - 30 - (h - 40) * frac + 3 * math.sin(t * 4); d.rounded_rectangle([S(x - w / 2 + 24), S(top), S(x + w / 2 - 24), S(base + 10)], radius=S(28), fill=RED); E(d, x - w * 0.28, base + 4, 18, 26, (255, 170, 176), 0)
    for i in range(1, 7): yy = base - 30 - (h - 40) * i / 6; LN(d, [(x + w / 2 - 4, yy), (x + w / 2 - 34, yy)], INK, 6)
    return lambda f: base - 30 - (h - 40) * f


def draw_mailbox(d, x, base, s=1.0, open_=0.0, flag=1.0):
    k = 100 * s; LN(d, [(x, base), (x, base - 1.5 * k)], INK, 34 * s + 9); LN(d, [(x, base), (x, base - 1.5 * k)], (150, 104, 74), 34 * s)
    y = base - 2.0 * k; merged(d, [CAP([(x - 0.75 * k, y - 0.1 * k), (x + 0.75 * k, y - 0.1 * k)], 0.95 * k, (90, 150, 220)), PG([(x - 1.2 * k, y - 0.1 * k), (x + 1.2 * k, y - 0.1 * k), (x + 1.2 * k, y + 0.5 * k), (x - 1.2 * k, y + 0.5 * k)], (90, 150, 220))], 7)
    d.pieslice([S(x - 1.2 * k), S(y - 0.56 * k), S(x - 0.3 * k), S(y + 0.36 * k)], 180, 360, fill=(40, 60, 96), outline=INK, width=int(S(6))); d.rectangle([S(x - 1.2 * k), S(y - 0.12 * k), S(x - 0.3 * k), S(y + 0.5 * k)], fill=(40, 60, 96), outline=INK, width=int(S(6)))
    fa = -math.pi / 2 * flag; fx, fy = x + 0.6 * k, y + 0.02 * k; tip = (fx + 0.62 * k * math.cos(fa), fy + 0.62 * k * math.sin(fa)); LN(d, [(fx, fy), tip], INK, 20); LN(d, [(fx, fy), tip], RED, 11); E(d, *tip, 0.13 * k, 0.13 * k, RED, 5)
    return (x - 0.75 * k, y + 0.05 * k)


def letter(img, x, y, w, u=1.0, scale=1.0, rot=0.0, text=("YOUR DEBT", "IS GONE")):
    """an opened letter sliding out of its envelope (u 0..1)."""
    if scale <= 0.02: return
    h = w * 0.66; lay = Image.new("RGBA", (int(S(w + 40)), int(S(h * 2.1 + 40))), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y0 = h * 1.05 + 10; ink = (38, 160, 86)
    poly(d, [(14, y0 + 6), (14 + w / 2, y0 - h * 0.5), (14 + w, y0 + 6)], (232, 214, 180), 7)
    py = y0 + 26 - h * 0.98 * u; d.rounded_rectangle([S(14 + w * 0.08), S(py), S(14 + w * 0.92), S(min(py + h * 1.05, y0 + h - 12))], radius=S(12), fill=PAPER, outline=INK, width=int(S(7)))
    text_center(d, 14 + w / 2, py + h * 0.27, text[0], w * 0.115); text_center(d, 14 + w / 2, py + h * 0.52, text[1], w * 0.15, fill=ink); LN(d, [(14 + w * 0.2, py + h * 0.74), (14 + w * 0.8, py + h * 0.74)], (206, 210, 220), 9)
    poly(d, [(14, y0), (14, y0 + h), (14 + w, y0 + h), (14 + w, y0), (14 + w / 2, y0 + h * 0.55)], (250, 236, 206), 8); LN(d, [(14, y0 + h), (14 + w * 0.42, y0 + h * 0.47)], INK, 6); LN(d, [(14 + w, y0 + h), (14 + w * 0.58, y0 + h * 0.47)], INK, 6); draw_heart(d, 14 + w / 2, y0 + h * 0.6, w * 0.07)
    if rot: lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    paste_scaled(img, lay, x, y, scale)


_BG = {}


def town_bg():
    if "town" in _BG: return _BG["town"]
    img = vgrad(SW, SH, (134, 204, 246), (232, 244, 250)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(13): E(d, i * 92 - 10, 1010 - 24 * rnd(1, i), 96, 84 + 22 * rnd(2, i), [(134, 190, 130), (120, 178, 120)][i % 2], 0)
    d.rectangle([0, S(1040), SW, SH], fill=(154, 204, 122)); wavy_band(d, 1200, 10, 380, 0.4, (142, 194, 112))
    for i in range(70): x, y = rnd(3, i) * 1080, 1070 + rnd(4, i) * 830; LN(d, [(x, y), (x + 5, y - 17)], (120, 176, 96), 5)
    _BG["town"] = img; return img
