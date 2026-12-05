"""Episode 019: ESA's Gaia Data Release 4 (Dec 2, 2026): ~2.8 billion stars and other objects, 400+ TB,
23 new dormant black holes (3 known before), the closest dormant black hole known (~650 light-years), thousands of possible planets.
Sources: Nature World News (Dec 2), Latin Times (Dec 3), Space & Defense (Dec 3, citing ESA)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_space import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, glow, motes, rnd, shake, squash, beats, shadow
from epkit import run2, REPO

LINES = [
    "Where are 2.8 billion stars? One spacecraft knows.",
    "It's the European Space Agency's Gaia. On December 2nd, its fourth data release went public, mapping about 2.8 billion stars and other objects.",
    "That's more than 400 terabytes, about 40 times the last release. Please don't try downloading it on your phone.",
    "Gaia launched in 2013 to measure where stars are, how they move and how bright they are, until it was switched off in March 2025.",
    "This release covers 66 months of Gaia watching the sky, from 2014 to 2020.",
    "Before, Gaia had found just 3 dormant black holes. The new data adds 23 more.",
    "One of them, about 650 light-years away, is the closest dormant black hole known.",
    "Gaia also flagged thousands of possible planets around other stars.",
    "And its final data release, covering the whole mission, is due no earlier than the end of 2030.",
    "Follow for a little good news every day.",
]

SPACE = make_space_bg(seed=19)
DEEP = make_space_bg(seed=23, top=(8, 10, 30), bot=(30, 22, 70))
NAVY = vgrad(SW, SH, (36, 40, 86), (70, 60, 130)).convert("RGBA")
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")


def st(img, y, txt, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, x=470):
    """sticker that always fits inside x 70..850 at 1x (shrinks the font if needed)."""
    while text_w(txt, size) + 88 > 760 and size > 30:
        size -= 2
    hud(lambda im, lt=lt: sticker(im, x, y, txt, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot))


def craft_float(lt, x, y, amp=14, f=0.8):
    return x + 6 * math.sin(lt * f * 0.7), y + amp * math.sin(lt * f)


# ------------------------------------------------------------------ 0: hook
def _s0a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=3, n=16)
    draw_galaxy(img, d, 540, 760, 1.05, t, reveal=0.35 + 0.5 * ease_out(prog(lt, 0, 2.8)))
    d = ImageDraw.Draw(img)
    x, y = craft_float(lt, 560, 1240)
    scan_beam(img, x, y - 150, 520, -math.pi / 2 - 0.35 + 0.25 * math.sin(lt * 0.9), t)
    d = ImageDraw.Draw(img)
    draw_starcraft(d, x, y, 0.7, t, open_=blink(t, 2), look=(0.3 * math.sin(lt * 0.9), -0.6))
    cam_move(lt, [(0, 540, 1000, 1.08), (2.8, 540, 980, 1.18)])
    st(img, 330, "2.8 BILLION STARS?", 92, C["yellow"], at=-0.2, lt=lt, rot=-3)
    return img


def _s0b(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=5, n=20)
    x, y = craft_float(lt + 2.7, 540, 1150)
    draw_starcraft(d, x, y, 1.15, t, open_=blink(t, 2), expr="happy", look=(0.2, -0.5))
    cam_move(lt, [(0, 540, 1050, 1.35), (2.2, 540, 1020, 1.5)])
    st(img, 330, "ONE SPACECRAFT", 100, C["white"], at=0.05, lt=lt, rot=2)
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.7, _s0b)])


# ------------------------------------------------------------------ 1: Gaia, Dec 2, 2.8 billion
def _s1a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=8, n=18)
    x = move(lt, 0.0, 1.0, 700, 540); y = 1180 + 12 * math.sin(lt * 0.9)
    expr, op = face_at(lt, [(0, "happy"), (1.4, "joy"), (2.4, "happy")], t=t, seed=4)
    draw_starcraft(d, x, y, 0.95, t, open_=op, expr=expr)
    cam_move(lt, [(0, 540, 1080, 1.2), (3.4, 540, 1060, 1.3)])
    st(img, 330, "MEET GAIA", 116, C["yellow"], at=0.1, lt=lt, rot=-2)
    st(img, 500, "EUROPEAN SPACE AGENCY", 58, C["white"], at=0.6, lt=lt, rot=2)
    return img


def _s1b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=4, n=10, col=(240, 220, 190))
    calendar_card(img, 540, 900, "DECEMBER", "2", ease_out(prog(lt, 0.0, 0.6)), col=(120, 170, 230), size=200)
    d = ImageDraw.Draw(img)
    p = ease_out(prog(lt, 0.9, 0.6))
    if p > 0.02:
        lay = Image.new("RGBA", (S(560), S(150)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(10), S(14), S(550), S(144)], radius=S(26), fill=INK)
        ld.rounded_rectangle([0, 0, S(540), S(130)], radius=S(26), fill=(90, 210, 160), outline=INK, width=S(7))
        text_center(ld, 270, 65, "DATA RELEASE 4", 52, fill=C["white"])
        paste_scaled(img, lay, 545, 1250 + 80 * (1 - p), 1.0, rot=2, alpha=p)
    cam_move(lt, [(0, 540, 1050, 1.25), (3.0, 540, 1060, 1.35)])
    st(img, 330, "NOW PUBLIC", 110, C["white"], at=0.4, lt=lt, rot=-2)
    return img


def _s1c(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    rv = ease_in_out(prog(lt, 0.0, 3.0))
    draw_galaxy(img, d, 540, 900, 1.15, t + 5, reveal=0.05 + 0.95 * rv)
    n = 2.8 * rv
    cam_move(lt, [(0, 540, 960, 1.4), (4.0, 540, 940, 1.05)])
    txt = f"{n:.1f} BILLION" if rv < 0.999 else "2.8 BILLION"
    st(img, 330, txt, 112, C["yellow"], at=0.0, lt=lt, rot=-2)
    st(img, 500, "STARS & MORE", 72, C["white"], at=3.1, lt=lt, rot=2)
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.3, _s1b), (6.1, _s1c)])


# ------------------------------------------------------------------ 2: 400 TB + phone gag
def _s2a(t, lt):
    img = NAVY.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=6, n=12, col=(150, 150, 220))
    # one drive (last release) vs a tower of 40
    shadow(d, 200, 1290, 160, 26, col=(40, 40, 80))
    draw_drive(d, 200, 1250, 0.9, col=(150, 150, 170), t=t)
    text_center(d, 200, 1340, "LAST", 40, fill=C["white"])
    k = int(40 * ease_out(prog(lt, 0.6, 2.4)))
    for i in range(k):
        col_i = i % 8; row = i // 8
        x = 360 + col_i * 76; y = 1250 - row * 56
        drop = 1 - ease_out(prog(lt, 0.6 + i * 0.05, 0.25))
        draw_drive(d, x, y - 200 * drop, 0.58, col=(90, 120, 210), t=t)
    text_center(d, 626, 1340, "NEW", 40, fill=C["white"])
    cam_move(lt, [(0, 540, 1120, 1.2), (3.8, 540, 1100, 1.1)])
    st(img, 330, "400+ TERABYTES", 100, C["yellow"], at=0.2, lt=lt, rot=-2)
    st(img, 500, "ABOUT 40x BIGGER", 74, C["white"], at=2.3, lt=lt, rot=2)
    return img


def _s2b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=9, n=10, col=(240, 220, 190))
    full_t = 3.05
    prog_v = 0.02 + 0.06 * ease_in_out(prog(lt, 0.2, 2.8))
    full = lt > full_t
    if full: prog_v = 1.0
    expr, op = face_at(lt, [(0, "happy"), (1.2, "wow")], t=t, seed=7)
    sq = squash(lt, full_t, amt=0.16)
    sx = shake(lt, full_t, amp=8)
    draw_phone(d, 540, 1360, 0.92, t, prog=prog_v, sweat=ease_out(prog(lt, 1.0, 0.8)), expr=expr, open_=op, full=full, squash=sq)
    cam_move(lt, [(0, 540, 1080, 1.2), (full_t, 540, 1070, 1.3), (4.5, 540, 1060, 1.34)])
    pct = f"DOWNLOADING... {prog_v * 100:.0f}%" if not full else "STORAGE FULL"
    st(img, 330, "PLEASE DON'T", 104, C["white"], at=0.05, lt=lt, rot=-2)
    if not full:
        st(img, 500, pct, 62, (140, 200, 255), at=0.5, lt=lt, rot=2)
    else:
        hud(lambda im, lt=lt: sticker(im, 470, 500, "STORAGE FULL", 88, (255, 90, 90), fg=C["white"], scale=pop(prog(lt, full_t, 0.3)), rot=3))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.3, _s2b)])


# ------------------------------------------------------------------ 3: launched 2013, what it measured, retired 2025
def _s3a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=12, n=18)
    draw_earth(d, 220, 1650, 360)
    y = move(lt, 0.0, 1.6, 1650, 1050, antic=0.05)
    x = 560 + 40 * ease_in_out(prog(lt, 0, 2.6))
    for i in range(6):   # little puff trail
        u = (lt * 1.5 + i / 6) % 1.0
        if lt > 0.3:
            r = 18 + 30 * u
            E(d, x - 10 * i, y + 140 + 260 * u, r, r, tint((230, 230, 250), 1.0), 0)
    draw_starcraft(d, x, y, 0.7, t, open_=blink(t, 3), expr="joy" if lt > 1.6 else "happy")
    cam_move(lt, [(0, 540, 1250, 1.1), (2.8, 560, 1100, 1.25)])
    st(img, 330, "LAUNCHED 2013", 104, C["yellow"], at=0.2, lt=lt, rot=-2)
    return img


def _s3b(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=14, n=12)
    items = [(760, "WHERE", 0.3), (990, "HOW THEY MOVE", 1.4), (1220, "HOW BRIGHT", 2.5)]
    for y, lab, at in items:
        sc = pop(prog(lt, at, 0.35))
        if sc < 0.05: continue
        x = 300
        if lab == "WHERE":
            draw_star(d, x, y, 56 * sc, face=True, t=t, open_=blink(t, 5))
            r = 96 * sc
            d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], outline=(120, 230, 200), width=S(6))
            LN(d, [(x - r - 30, y), (x - r + 20, y)], (120, 230, 200), 6); LN(d, [(x + r - 20, y), (x + r + 30, y)], (120, 230, 200), 6)
        elif lab == "HOW THEY MOVE":
            u = ease_in_out(prog(lt, at, 2.0))
            sx_, sy_ = x - 40 + 80 * u, y + 20 - 40 * u
            draw_star(d, sx_, sy_, 56 * sc, face=True, t=t, open_=blink(t, 6))
            motion_arrow(d, sx_ + 70, sy_ - 40, -0.5, 70 * sc)
        else:
            k = 0.5 + 0.5 * math.sin(lt * 3)
            craft.glow(img, x, y, 64 + 22 * k, col=(255, 230, 140), a=110)
            d = ImageDraw.Draw(img)
            draw_star(d, x, y, 56 * sc, col=(255, 236, 150), face=True, t=t, open_=blink(t, 7))
        tw = text_w(lab, 50)
        text_center(d, 440 + tw / 2, y, lab, 50, fill=C["white"])
    cam_move(lt, [(0, 540, 990, 1.12), (4.0, 540, 990, 1.05)])
    st(img, 330, "MEASURING STARS", 96, C["white"], at=0.0, lt=lt, rot=2)
    return img


def _s3c(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=15, n=14)
    asleep = ease_in_out(prog(lt, 0.4, 1.2))
    x, y = craft_float(lt * (1 - 0.6 * asleep), 540, 1150, amp=10)
    draw_starcraft(d, x, y, 1.0, t * (1 - 0.8 * asleep), open_=blink(t, 2), asleep=asleep)
    for i in range(3):   # little sleepy z's
        u = (lt * 0.5 + i / 3) % 1.0
        if asleep > 0.6:
            text_center(d, x + 140 + 60 * u, y - 260 - 200 * u, "z", int(40 + 30 * u), fill=(200, 210, 255))
    cam_move(lt, [(0, 540, 1050, 1.45), (2.6, 540, 1040, 1.6)])
    st(img, 330, "RETIRED MARCH 2025", 84, (200, 205, 230), at=0.6, lt=lt, rot=-2)
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (2.7, _s3b), (6.9, _s3c)])


# ------------------------------------------------------------------ 4: 66 months, 2014-2020
def _s4a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=17, n=20)
    x, y = 540, 1350
    ang = -math.pi / 2 + 0.6 * math.sin(lt * 0.8)
    scan_beam(img, x, y - 170, 900, ang, t, a=60)
    d = ImageDraw.Draw(img)
    draw_starcraft(d, x, y, 0.8, t, open_=blink(t, 8), look=(math.cos(ang) * 0.8, -0.7))
    cam_move(lt, [(0, 540, 1100, 1.05), (2.7, 540, 1150, 1.15)])
    st(img, 330, "WATCHING THE SKY", 96, C["white"], at=0.1, lt=lt, rot=-2)
    return img


def _s4b(t, lt):
    img = NAVY.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=21, n=12, col=(150, 150, 220))
    f = ease_in_out(prog(lt, 0.2, 2.6))
    for i in range(66):   # one little sky tile per month, lighting up
        x = 215 + (i % 11) * 65; y = 640 + (i // 11) * 62
        lit = i < 66 * f
        d.rounded_rectangle([S(x - 24), S(y - 24), S(x + 24), S(y + 24)], radius=S(8),
                            fill=(255, 226, 140) if lit else (70, 74, 130), outline=INK, width=S(4))
        if lit:
            E(d, x + 6 * math.sin(i), y + 4 * math.cos(i * 1.7), 5, 5, C["white"], 0)
    draw_timeline(d, 190, 890, 1110, f)
    draw_starcraft(d, 190 + 620 * f, 1010, 0.3, t, open_=blink(t, 9))
    months = int(round(66 * f))
    cam_move(lt, [(0, 540, 960, 1.2), (3.4, 540, 960, 1.12)])
    st(img, 330, f"{months} MONTHS", 116, C["yellow"], at=0.0, lt=lt, rot=-2)
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (2.6, _s4b)])


# ------------------------------------------------------------------ 5: 3 before, +23 new
def _bh_grid(img, lt, t, n, new_from):
    d = ImageDraw.Draw(img)
    pos = []
    for i in range(n):
        if i < 3:
            x, y = 330 + i * 210, 830
        else:
            j = i - 3
            x, y = 190 + (j % 6) * 140, 990 + (j // 6) * 120
        pos.append((x, y))
    for i, (x, y) in enumerate(pos):
        at = 0.0 if i < 3 else new_from + (i - 3) * 0.07
        sc = pop(prog(lt, at, 0.3))
        if sc < 0.05: continue
        r = (48 if i < 3 else 32) * sc
        d = draw_black_hole(img, d, x, y, r, t + i, star=True, star_r=r * 0.4, orbit=1.9, speed=0.8 + 0.1 * (i % 3), glow_a=60)
    return d


def _s5a(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=27, n=12)
    _bh_grid(img, lt, t, 3, 99)
    cam_move(lt, [(0, 540, 900, 1.35), (3.3, 540, 900, 1.45)])
    st(img, 330, "3 FOUND BEFORE", 100, C["white"], at=0.6, lt=lt, rot=-2)
    st(img, 500, "DORMANT BLACK HOLES", 66, (255, 196, 110), at=1.5, lt=lt, rot=2)
    return img


def _s5b(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=28, n=12)
    _bh_grid(img, lt + 3.3, t, 26, 3.6)
    cam_move(lt, [(0, 540, 1000, 1.15), (3.4, 540, 1020, 1.05)])
    st(img, 330, "+23 NEW", 130, (255, 196, 110), at=0.5, lt=lt, rot=-3)
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.2, _s5b)])


# ------------------------------------------------------------------ 6: closest dormant black hole, ~650 light-years
def _s6a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=31, n=16)
    draw_earth(d, 230, 1150, 100)
    text_center(d, 230, 1310, "EARTH", 38, fill=C["white"])
    p = ease_in_out(prog(lt, 0.3, 1.8))
    x1 = 360 + (700 - 360) * p
    for i in range(int((x1 - 360) / 36)):
        E(d, 360 + i * 36 + 10, 1150, 7, 7, C["white"], 0)
    d = draw_black_hole(img, d, 780, 1150, 66, t, star=True, orbit=1.7)
    cam_move(lt, [(0, 520, 1120, 1.2), (3.0, 520, 1120, 1.12)])
    st(img, 330, "~650 LIGHT-YEARS", 100, C["white"], at=0.4, lt=lt, rot=-2)
    return img


def _s6b(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=33, n=16)
    d = draw_black_hole(img, d, 540, 1080, 170, t + 2, star=True, orbit=2.1, speed=0.7, glow_a=110)
    cam_move(lt, [(0, 540, 1060, 1.35), (3.6, 540, 1070, 1.55)])
    st(img, 330, "CLOSEST KNOWN", 108, (255, 196, 110), at=0.4, lt=lt, rot=2)
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.0, _s6b)])


# ------------------------------------------------------------------ 7: thousands of possible planets
def _s7a(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=41, n=12)
    draw_wobble(d, 500, 1060, t, r=110, orbit=250)
    cam_move(lt, [(0, 500, 1050, 1.3), (2.4, 500, 1050, 1.42)])
    st(img, 330, "A WOBBLE = A PLANET?", 84, C["white"], at=0.2, lt=lt, rot=-2)
    return img


def _s7b(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    for i in range(42):
        at = 0.05 + i * 0.03
        sc = pop(prog(lt, at, 0.3))
        if sc < 0.05: continue
        x = 140 + (i % 7) * 120 + 30 * ((i // 7) % 2); y = 730 + (i // 7) * 110
        a = t * 1.5 + i
        draw_star(d, x, y, 24 * sc, col=(255, 226, 140))
        E(d, x + math.cos(a) * 44 * sc, y + math.sin(a) * 16 * sc, 9 * sc, 9 * sc, (110, 200, 160), 3)
    cam_move(lt, [(0, 540, 1000, 1.1), (2.4, 540, 1000, 1.03)])
    st(img, 330, "THOUSANDS", 120, (110, 200, 160), fg=C["white"], at=0.1, lt=lt, rot=2)
    st(img, 500, "OF POSSIBLE PLANETS", 66, C["white"], at=0.5, lt=lt, rot=-2)
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (2.3, _s7b)])


# ------------------------------------------------------------------ 8: final release, not before end of 2030
def _s8a(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=45, n=16)
    draw_galaxy(img, d, 540, 820, 0.85, t + 9, reveal=1.0)
    d = ImageDraw.Draw(img)
    x, y = craft_float(lt, 540, 1330, amp=10)
    draw_starcraft(d, x, y, 0.75, t * 0.2, asleep=1.0)
    cam_move(lt, [(0, 540, 1080, 1.05), (3.0, 540, 1100, 1.15)])
    st(img, 330, "THE FINAL RELEASE", 96, C["white"], at=0.2, lt=lt, rot=-2)
    st(img, 500, "THE WHOLE MISSION", 70, (90, 210, 160), fg=C["white"], at=1.2, lt=lt, rot=2)
    return img


def _s8b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=46, n=10, col=(240, 220, 190))
    calendar_card(img, 540, 1000, "NOT BEFORE", "2030", ease_out(prog(lt, 0.0, 0.6)), col=(140, 100, 240), size=170, w=520)
    cam_move(lt, [(0, 540, 1050, 1.25), (3.4, 540, 1040, 1.4)])
    st(img, 330, "END OF 2030", 116, C["yellow"], at=0.3, lt=lt, rot=-2)
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.2, _s8b)])


# ------------------------------------------------------------------ 9: mirror the hook, map complete
def s9(t, lt):
    img = SPACE.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=3, n=16)
    draw_galaxy(img, d, 540, 760, 1.05, t, reveal=0.85 + 0.15 * prog(lt, 0, 1.5))
    d = ImageDraw.Draw(img)
    x, y = craft_float(lt, 560, 1240)
    scan_beam(img, x, y - 150, 520, -math.pi / 2 - 0.35 + 0.25 * math.sin(lt * 0.9), t)
    d = ImageDraw.Draw(img)
    draw_starcraft(d, x, y, 0.7, t, open_=blink(t, 2), expr="joy" if lt < 1.6 else "happy", look=(0.3 * math.sin(lt * 0.9), -0.6))
    cam_move(lt, [(0, 540, 1000, 1.18), (2.6, 540, 1000, 1.08)])
    st(img, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3)
    st(img, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    stt = json.load(open(f"{REPO}/out/ep019/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (stt[0] + 2.85, "pop"),
           (stt[1] + 3.45, "pop"), (stt[1] + 6.1 + 3.1, "sparkle"),
           (stt[2] + 0.35, "pop"), (stt[2] + 4.3 + 3.1, "boing"),
           (stt[3] + 0.35, "pop"), (stt[3] + 2.7 + 1.45, "pop"), (stt[3] + 6.9 + 0.65, "pop"),
           (stt[4] + 2.65, "tick"),
           (stt[5] + 0.65, "pop"), (stt[5] + 3.2 + 0.6, "sparkle"),
           (stt[6] + 0.45, "pop"), (stt[6] + 3.45, "pop"),
           (stt[7] + 2.4, "pop"),
           (stt[8] + 0.25, "pop"), (stt[8] + 3.5, "pop")]
    run2("ep019", "gaia_dr4_star_map", LINES, SCENES, sfx=SFX, seed=19)
