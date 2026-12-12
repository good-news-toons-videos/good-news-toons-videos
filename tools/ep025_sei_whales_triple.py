"""Episode 025: Sei whales have tripled since the mid-1970s (IUCN Red List update, Dec 3, 2026): Endangered -> Vulnerable.
Sources: Reuters (via Baird Maritime / Devdiscourse, Dec 3, 2026), Down To Earth (Dec 3, 2026), NOAA Fisheries species page."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_whale import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Only 15,000 of these giants remained.",
    "Meet the sei whale: one of the fastest, most elusive giants in the ocean, up to 60 feet long and 100,000 pounds.",
    "Commercial whaling hit them hard in the 20th century. By the mid-1970s, only about 15,000 mature adults remained.",
    "Then came protection. The North Pacific protected them in 1975, and whaling was banned in most areas by the late 1970s.",
    "Since then, surveys show numbers rising, from the North Pacific to feeding grounds near the Falkland Islands.",
    "Now the IUCN says sei whales have tripled, to around 45,000 mature adults.",
    "That moves them from Endangered to Vulnerable on the global Red List.",
    "They still face ship strikes, fishing gear and plastic. A new High Seas Treaty could help protect their open-ocean home.",
    "Give these giants room to breathe, and they really do come back.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
SEPIA = (150, 130, 110)


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def under(t, seed=3, rays=True):
    img = ocean_bg("under", seed); d = ImageDraw.Draw(img)
    if rays:
        draw_rays(img, t)
        d = ImageDraw.Draw(img)
    return img, d


def hero(d, t, x, y, s=1.0, facing=1, beat=1.0, expr="happy", open_=None, seed=1, ph=0.0, calf=False):
    op = blink(t, seed) if open_ is None else open_
    return draw_whale(d, x, y, s, facing, t, beat=beat, open_=op, expr=expr, ph=ph, calf=calf)


def bubbles(d, t, x0, y0, n=6, seed=2):
    for i in range(n):
        u = (t * 0.45 + rnd(seed, i)) % 1.0
        r = 6 + 8 * rnd(seed, i + 9)
        E(d, x0 + 30 * math.sin(t * 2 + i) + 40 * rnd(seed, i + 3), y0 - u * 500, r, r, (200, 236, 250), 3)


# ---------------------------------------------------------------- 0 hook: one lone giant gliding
def s0(t, lt):
    img, d = under(t)
    motes(d, t, seed=7, n=16, area=(0, 300, 1080, 1700), col=(150, 210, 240), drift=-14)
    x = 520 + 40 * lt
    glow(img, x, 1000, 300, (170, 230, 255), 60)
    hero(d, t, x, 1000, 1.05, 1, beat=1.0)
    bubbles(d, t, x + 200, 930, 5)
    fg_blur(img, "rock", 760, 1640, 420, 180, col=(16, 52, 96), seed=2)
    cam_move(lt, [(0, 540, 1000, 1.2), (3.8, 560, 990, 1.32)])
    hud(lambda im, lt=lt: (st(im, 330, "ONLY 15,000 LEFT", 108, C["yellow"], at=-0.25, lt=lt, rot=-3),
                           st(im, 500, "OF THESE GIANTS", 74, C["white"], at=0.9, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 meet the sei whale: fast, elusive, big
def _s1a(t, lt):   # medium at the surface: she rises and blows
    img = ocean_bg("surface"); d = ImageDraw.Draw(img)
    y = move(lt, 0.0, 1.2, 1080, 960)
    bx, by = hero(d, t, 520, y, 0.95, 1, beat=0.6)
    draw_surface(d, 820, t, col=(96, 186, 230))
    draw_blow(d, bx, 830, 1.0, prog(lt, 1.0, 2.2) * 0.9)
    cam_move(lt, [(0, 540, 900, 1.45), (3.1, 540, 880, 1.58)])
    hud(lambda im, lt=lt: st(im, 330, "THE SEI WHALE", 112, C["white"], at=0.2, lt=lt))
    return img


def _s1b(t, lt):   # low angle underwater: she zooms past fast
    img, d = under(t, seed=5)
    draw_waterline_under(d, 260, t)
    x = -400 + 1700 * ease_in_out(prog(lt, 0.1, 2.6))
    for i in range(6):    # speed streaks behind her
        yy = 1060 + (i - 2.5) * 46
        LN(d, [(x - 380 - 90 * (i % 3), yy), (x - 700 - 120 * (i % 2), yy)], (170, 220, 250), 8)
    hero(d, t * 2.0, x, 1060, 1.15, 1, beat=1.6, expr="joy" if lt > 1.2 else "happy")
    fg_blur(img, "leaves", -80, 1640, 520, 200, col=(16, 52, 96), seed=4)
    cam_move(lt, [(0, 540, 1100, 1.35), (3.0, 540, 1080, 1.45)])
    hud(lambda im, lt=lt: (st(im, 380, "ONE OF THE FASTEST", 90, C["yellow"], at=0.2, lt=lt, rot=2),
                           st(im, 540, "+ HARD TO SPOT", 74, C["white"], at=1.2, lt=lt)))
    return img


def _s1c(t, lt):   # high-angle size check: whale vs a measuring tape + weight
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1050, lt, (252, 232, 206), n=14, speed=0.2)
    hero(d, t, 540, 1000, 1.25, 1, beat=0.4)
    u = ease_in_out(prog(lt, 0.3, 1.4))
    x0, x1 = 160, 160 + 760 * u
    d.rounded_rectangle([S(150), S(1220), S(max(170, x1 + 10)), S(1290)], radius=S(12), fill=(255, 214, 90), outline=INK, width=int(S(6)))
    for k in range(int(13 * u) + 1):
        xx = 160 + k * 58
        LN(d, [(xx, 1222), (xx, 1250 if k % 2 else 1265)], INK, 4)
    w = pop(prog(lt, 1.6, 0.4))
    if w > 0.05:   # weight block drops with a squash
        sq = squash(lt, 1.95, 0.16)
        d.rounded_rectangle([S(760 - 120 * w), S(1460 - 150 * w * (1 - sq)), S(760 + 120 * w), S(1460)], radius=S(18), fill=(120, 130, 150), outline=INK, width=int(S(6)))
        text_center(d, 760, 1460 - 75 * w, "LBS", 46 * w, fill=C["white"])
    shake(lt, 1.95, amp=8)
    cam_move(lt, [(0, 540, 1150, 1.05), (3.3, 540, 1130, 1.12)])
    hud(lambda im, lt=lt: (st(im, 330, "UP TO 60 FEET", 110, C["yellow"], at=0.4, lt=lt),
                           st(im, 510, "100,000 POUNDS", 86, C["white"], at=1.8, lt=lt, rot=2)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.25, _s1b), (6.4, _s1c)])


# ---------------------------------------------------------------- 2 whaling era -> only ~15,000 left
def _s2a(t, lt):   # wide, sepia: an old whaling ship on the horizon; whales dive away
    img = ocean_bg("surface"); d = ImageDraw.Draw(img)
    img.alpha_composite(Image.new("RGBA", img.size, SEPIA + (110,)))
    d = ImageDraw.Draw(img)
    draw_old_ship(d, 620 - 60 * lt / 4, 830, 0.75, t, facing=-1)
    for i, x in enumerate((260, 820)):
        y = 1150 + 140 * ease_in_out(prog(lt, 0.8 + i * 0.4, 2.0))
        draw_whale(d, x, y, 0.55, 1 if i else -1, t, beat=1.2, open_=blink(t, 3 + i), expr="wow", ph=i)
    draw_surface(d, 820, t, col=(150, 170, 180))
    fg_blur(img, "leaves", -60, 1650, 1200, 200, col=(60, 70, 80), seed=6)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.9, 540, 960, 1.14)])
    hud(lambda im, lt=lt: st(im, 330, "20TH-CENTURY WHALING", 82, C["white"], at=0.2, lt=lt))
    return img


def _s2b(t, lt):   # a grid of whale icons fades to a few: about 15,000 left
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    gone = ease_in_out(prog(lt, 0.4, 2.4))
    for i in range(36):
        cx = 170 + (i % 6) * 150; cy = 760 + (i // 6) * 130 + 4 * math.sin(t * 2 + i)
        keep = i in (14, 21, 27)
        col = (70, 88, 120) if keep or gone < rnd(9, i) else (228, 214, 196)
        draw_whale_icon(d, cx, cy, 0.95, col=col, ow=4 if col != (228, 214, 196) else 0)
    yr = int(1900 + 75 * ease_in_out(prog(lt, 0.3, 2.6)))
    cam_move(lt, [(0, 540, 1100, 1.1), (5.0, 540, 1100, 1.2)])
    hud(lambda im, lt=lt, yr=yr: (st(im, 330, "BY THE MID-1970s", 96, C["white"], at=0.1, lt=lt),
                                  st(im, 500, "~15,000 ADULTS", 96, C["yellow"], at=2.7, lt=lt, rot=2)))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.1, _s2b)])


# ---------------------------------------------------------------- 3 protection: 1975 North Pacific, bans by late 1970s
def _s3a(t, lt):   # close: a protective bubble-shield pops over her
    img, d = under(t, seed=8)
    hero(d, t, 540, 1050, 0.95, 1, beat=0.8, expr="joy" if lt > 1.2 else "happy")
    p = pop(prog(lt, 0.5, 0.5))
    if p > 0.05:
        r = 420 * p
        d.ellipse([S(540 - r), S(1050 - r * 0.62), S(540 + r), S(1050 + r * 0.62)], outline=(220, 250, 255), width=int(S(12)))
        d.arc([S(540 - r * 0.8), S(1050 - r * 0.5), S(540 + r * 0.2), S(1050)], 190, 250, fill=C["white"], width=int(S(10)))
        glow(img, 540, 1050, 260 * p, (200, 245, 255), 50)
    cam_move(lt, [(0, 560, 1050, 1.75), (3.5, 560, 1050, 1.9)])
    hud(lambda im, lt=lt: st(im, 330, "PROTECTED!", 120, GREEN_STK, fg=C["white"], at=0.6, lt=lt))
    return img


def _s3b(t, lt):   # macro: a calendar page flips to 1975 over the North Pacific
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_ocean_map(d, 540, 1100, 900, 900)
    fl = ease_in_out(prog(lt, 0.2, 0.7))
    lay = Image.new("RGBA", (S(420), S(360)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(10), S(40), S(410), S(350)], radius=S(26), fill=C["white"], outline=INK, width=int(S(8)))
    ld.rectangle([S(14), S(44), S(406), S(120)], fill=(220, 70, 70))
    for k in (120, 300):
        ld.ellipse([S(k - 16), S(20), S(k + 16), S(60)], fill=INK)
    text_center(ld, 210, 230, "1975", 110)
    paste_scaled(img, lay, 420, 960 + 60 * (1 - fl), 0.5 + 0.5 * fl, rot=-4 * (1 - fl), alpha=fl)
    cam_move(lt, [(0, 520, 1020, 1.35), (2.8, 500, 1000, 1.5)])
    hud(lambda im, lt=lt: st(im, 330, "NORTH PACIFIC", 104, C["white"], at=0.3, lt=lt, rot=2))
    return img


def _s3c(t, lt):   # wide surface: the old ship sails away over the horizon
    img = ocean_bg("surface"); d = ImageDraw.Draw(img)
    u = ease_in_out(prog(lt, 0.3, 2.6))
    draw_old_ship(d, 560 + 420 * u, 830, 0.75 * (1 - 0.5 * u), t, facing=1)
    draw_surface(d, 820, t, col=(96, 186, 230))
    bx, by = draw_whale(d, 420, 1000, 0.75, 1, t, beat=0.7, open_=blink(t, 5))
    draw_blow(d, bx, 830, 0.8, prog(lt, 1.6, 1.8) * 0.9)
    cam_move(lt, [(0, 600, 960, 1.15), (3.1, 640, 940, 1.25)])
    hud(lambda im, lt=lt: (st(im, 330, "WHALING BANNED", 104, C["yellow"], at=0.2, lt=lt),
                           st(im, 500, "MOST AREAS, LATE 1970s", 64, C["white"], at=0.9, lt=lt, rot=2)))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.55, _s3b), (6.4, _s3c)])


# ---------------------------------------------------------------- 4 surveys: numbers rising (N. Pacific, Falklands)
def _s4a(t, lt):   # survey boat spots a blow; tally marks
    img = ocean_bg("surface"); d = ImageDraw.Draw(img)
    look = ease_in_out(prog(lt, 0.3, 0.6))
    draw_research_boat(d, 330, 830, 1.0, t, facing=1, look=look)
    draw_surface(d, 820, t, col=(96, 186, 230))
    bx, by = draw_whale(d, 780, 1000, 0.7, -1, t, beat=0.6, open_=blink(t, 6))
    draw_blow(d, bx, 830, 0.8, prog(lt, 0.8, 2.0) * 0.9)
    cx, cy = 230, 1110          # clipboard tally (insert, bottom-left inside the safe area)
    d.rounded_rectangle([S(cx - 120), S(cy - 150), S(cx + 120), S(cy + 150)], radius=S(16), fill=(250, 244, 230), outline=INK, width=int(S(6)))
    n = int(clamp((lt - 1.0) / 0.4, 0, 8))
    for k in range(n):
        if k == 4:
            LN(d, [(cx - 90, cy - 60), (cx + 10, cy - 10)], (220, 70, 70), 7)
        else:
            xx = cx - 80 + (k % 5) * 22 + (110 if k > 4 else 0) - (88 if k > 4 else 0)
            LN(d, [(xx, cy - 80 + (60 if k > 4 else 0)), (xx, cy - 20 + (60 if k > 4 else 0))], INK, 6)
    cam_move(lt, [(0, 520, 1000, 1.15), (3.4, 520, 1000, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "SURVEYS", 120, C["white"], at=0.1, lt=lt))
    return img


def _s4b(t, lt):   # top-down map: arrows rise at the North Pacific and near the Falklands
    img = vgrad(SW, SH, (90, 170, 220), (40, 110, 180)).convert("RGBA"); d = ImageDraw.Draw(img)
    pts = draw_ocean_map(d, 540, 1000, 900, 900)
    for i, key in enumerate(("npac", "falk")):
        px, py = pts[key]
        a = ease_out(prog(lt, 0.4 + i * 0.8, 0.8))
        if a > 0.02:
            draw_whale_icon(d, px - 10, py + 40, 0.7, col=(70, 88, 120))
            top = py - 40 - 140 * a
            LN(d, [(px + 80, py + 20), (px + 80, top)], INK, 22); LN(d, [(px + 80, py + 20), (px + 80, top)], GREEN_STK, 12)
            poly(d, [(px + 50, top + 10), (px + 110, top + 10), (px + 80, top - 30)], GREEN_STK, 5)
    hud(lambda im: (text_center(ImageDraw.Draw(im), 300, 640, "NORTH PACIFIC", 40), text_center(ImageDraw.Draw(im), 640, 1330, "FALKLANDS", 38)))
    cam_move(lt, [(0, 540, 1000, 1.0), (3.6, 560, 1000, 1.08)])
    hud(lambda im, lt=lt: st(im, 330, "NUMBERS RISING", 104, GREEN_STK, fg=C["white"], at=0.2, lt=lt, rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.6, _s4b)])


# ---------------------------------------------------------------- 5 tripled: 15,000 -> 45,000
def _s5a(t, lt):   # macro: one whale in a spotlight, "15,000"
    img = vgrad(SW, SH, (30, 70, 120), (16, 40, 80)).convert("RGBA"); d = ImageDraw.Draw(img)
    glow(img, 540, 1050, 330, (120, 200, 250), 90)
    hero(d, t, 540, 1050, 1.1, 1, beat=0.7, seed=4)
    cam_move(lt, [(0, 540, 1040, 1.3), (2.6, 540, 1040, 1.4)])
    hud(lambda im, lt=lt: st(im, 330, "15,000", 140, C["white"], at=0.1, lt=lt))
    return img


def _s5b(t, lt):   # wide: two more whales swim in beside her, counter climbs to ~45,000
    img, d = under(t, seed=11)
    motes(d, t, seed=5, n=14, area=(0, 300, 1080, 1700), col=(150, 210, 240), drift=-14)
    for i, (y, s, ph, t0) in enumerate(((760, 0.75, 1.2, 0.5), (1310, 0.8, 2.3, 1.0))):
        x = move(lt, t0, 1.1, -500 if i == 0 else 1600, 470 if i == 0 else 600, antic=0.0)
        draw_whale(d, x, y, s, 1, t, beat=1.0, open_=blink(t, 7 + i), ph=ph, expr="joy" if lt > t0 + 1.4 else "happy")
    hero(d, t, 540, 1040, 0.85, 1, beat=0.8, seed=4, expr="joy" if lt > 2.2 else "happy")
    n = int(15000 + 30000 * ease_in_out(prog(lt, 0.5, 2.2)))
    cam_move(lt, [(0, 540, 1040, 1.2), (5.5, 540, 1040, 1.08)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"~{n:,}", 130, C["yellow"], at=0.0, lt=lt),
                                st(im, 510, "TRIPLED!", 104, GREEN_STK, fg=C["white"], at=2.6, lt=lt, rot=3)))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (2.6, _s5b)])


# ---------------------------------------------------------------- 6 Red List: Endangered -> Vulnerable
def s6(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    pos = move(lt, 0.6, 1.2, 1.0, 2.0, antic=0.15)
    glow_i = 2 if lt > 1.6 else 1
    mx = draw_status_bar(d, 540, 1150, 900, pos, glow_i=glow_i)
    hop = abs(math.sin(min(1.0, prog(lt, 0.6, 1.2)) * math.pi)) * 60
    draw_whale_icon(d, mx, 960 - hop, 1.1, col=(70, 88, 120))
    cam_move(lt, [(0, 540, 1100, 1.15), (4.6, 540, 1110, 1.28)])
    hud(lambda im, lt=lt: (st(im, 330, "ENDANGERED", 92, (240, 130, 60), fg=C["white"], at=0.05, lt=lt, rot=-2),
                           st(im, 500, "NOW: VULNERABLE", 92, (250, 200, 60), at=1.7, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 7 threats remain + High Seas Treaty
def _s7a(t, lt):   # low angle from below: a cargo hull passes overhead, a net and plastic drift; she curves away
    img, d = under(t, seed=13, rays=False)
    draw_waterline_under(d, 640, t)
    draw_cargo_hull_below(d, 900 - 260 * lt / 4, 670, 1.0, t)
    draw_net(d, 280, 1000, 320, 220, t)
    draw_plastic(d, 860, 1060, 0.8, t, "bag")
    draw_plastic(d, 640, 900, 0.7, t, "bottle")
    y = 1150 + 40 * math.sin(lt * 0.9)
    hero(d, t, 560, y, 0.9, 1, beat=0.9, expr="wow" if lt < 1.8 else "happy", seed=8)
    fg_blur(img, "leaves", 660, 1620, 520, 200, col=(16, 40, 80), seed=9)
    cam_move(lt, [(0, 560, 900, 1.08), (4.1, 560, 920, 1.16)])
    hud(lambda im, lt=lt: (st(im, 380, "SHIP STRIKES", 96, C["white"], at=0.1, lt=lt),
                           st(im, 540, "NETS + PLASTIC", 84, C["pink"], fg=C["white"], at=1.4, lt=lt, rot=2)))
    return img


def _s7b(t, lt):   # high angle: an ocean globe with a protective ring over the open sea, treaty scroll
    img = vgrad(SW, SH, (20, 40, 90), (50, 40, 110)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=9, n=26)
    E(d, 540, 1100, 340, 340, (70, 160, 225), 8)
    for (x, y, rx, ry) in ((420, 930, 120, 90), (700, 1030, 90, 150), (480, 1290, 80, 70)):
        E(d, x, y, rx, ry, (250, 236, 200), 5)
    a = ease_out(prog(lt, 0.4, 1.2))
    if a > 0.02:
        r = 250 + 30 * math.sin(lt * 2)
        d.ellipse([S(560 - r * a), S(1120 - r * 0.7 * a), S(560 + r * a), S(1120 + r * 0.7 * a)], outline=(120, 240, 170), width=int(S(10)))
        draw_whale_icon(d, 560, 1150, 0.9 * a, col=(70, 88, 120))
    sc = ease_out(prog(lt, 1.3, 0.7))
    if sc > 0.02:
        lay = Image.new("RGBA", (S(520), S(220)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(20), S(20), S(500), S(200)], radius=S(30), fill=(255, 246, 220), outline=INK, width=int(S(7)))
        text_center(ld, 260, 85, "HIGH SEAS", 56); text_center(ld, 260, 150, "TREATY", 56)
        paste_scaled(img, lay, 470, 640 - 40 * sc, sc, rot=-3, alpha=sc)
    cam_move(lt, [(0, 540, 1180, 1.05), (4.1, 540, 1160, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "OPEN-OCEAN HOME", 96, GREEN_STK, fg=C["white"], at=0.4, lt=lt, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (4.15, _s7b)])


# ---------------------------------------------------------------- 8 room to breathe: mother + calf surface and blow
def s8(t, lt):
    img = ocean_bg("surface"); d = ImageDraw.Draw(img)
    glow(img, 900, 560, 150, (255, 240, 170), 120)
    d = ImageDraw.Draw(img)
    E(d, 900, 560, 80, 80, C["sun"], 0)
    y = move(lt, 0.0, 1.1, 1100, 980)
    bx, by = hero(d, t, 520, y, 0.9, 1, beat=0.5, expr="joy" if lt > 1.6 else "happy")
    cy = move(lt, 0.4, 1.1, 1240, 1110)
    cbx, cby = draw_whale(d, 470, cy, 0.9, 1, t, beat=0.8, open_=blink(t, 12), calf=True, ph=1.3)
    draw_surface(d, 820, t, col=(96, 186, 230))
    draw_blow(d, bx, 830, 1.15, prog(lt, 1.0, 2.6) * 0.85)
    draw_blow(d, cbx, 835, 0.6, prog(lt, 1.5, 2.4) * 0.85)
    fg_blur(img, "leaves", -80, 1560, 1240, 200, col=(30, 90, 140), seed=3)
    cam_move(lt, [(0, 520, 940, 1.5), (4.8, 520, 920, 1.62)])
    hud(lambda im, lt=lt: st(im, 330, "ROOM TO BREATHE", 104, GREEN_STK, fg=C["white"], at=0.3, lt=lt))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook, now with company)
def s9(t, lt):
    img, d = under(t)
    motes(d, t, seed=7, n=16, area=(0, 300, 1080, 1700), col=(150, 210, 240), drift=-14)
    draw_whale(d, 300, 690, 0.55, 1, t, beat=1.0, open_=blink(t, 14), ph=1.1)
    draw_whale(d, 820, 1330, 0.6, 1, t, beat=1.0, open_=blink(t, 15), ph=2.0)
    x = 480 + 40 * lt / 3
    glow(img, x, 1000, 300, (170, 230, 255), 60)
    hero(d, t, x, 1000, 1.05, 1, beat=1.0)
    bubbles(d, t, x + 200, 930, 5)
    fg_blur(img, "rock", 760, 1640, 420, 180, col=(16, 52, 96), seed=2)
    cam_move(lt, [(0, 560, 1000, 1.32), (2.9, 540, 1000, 1.2)])   # eases back to the hook framing for the loop
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 500, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep025/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 0.3, "pop"), (st_[1] + 6.4 + 1.95, "tick"), (st_[2] + 4.1 + 2.8, "pop"),
           (st_[3] + 0.6, "sparkle"), (st_[3] + 6.4 + 0.3, "pop"), (st_[4] + 1.2, "tick"), (st_[4] + 3.6 + 0.3, "pop"),
           (st_[5] + 2.6 + 2.8, "sparkle"), (st_[6] + 1.8, "pop"), (st_[7] + 1.5, "pop"), (st_[7] + 4.15 + 1.4, "pop"),
           (st_[8] + 0.4, "pop")]
    run2("ep025", "sei_whales_triple", LINES, SCENES, sfx=SFX, seed=25)
