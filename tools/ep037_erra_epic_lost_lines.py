"""Episode 037: ~120 previously unknown lines of the Babylonian Erra Epic recovered (Enrique Jimenez, LMU Munich, and Anmar
A. Fadhil, University of Baghdad) with the AI-assisted Electronic Babylonian Library; ~90% of the 806-line poem now legible.
Sources: Archaeology Magazine (Dec 17, 2026), Smithsonian Magazine (Dec 17, 2026), Greek Reporter (Dec 17, 2026).
Refs: refs/episodes/ep037.md. The researchers are drawn as generic scholars (no likeness); the god is not depicted."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_tablet import *
from epcommon import st, mascot_track, calendar, sparkles, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "A 3,000-year-old poem was missing 120 lines. Not anymore.",
    "It's the Erra Epic, a Babylonian poem written in cuneiform on clay tablets. The full poem runs 806 lines.",
    "One of its new editors calls it the Babylonian counterpart to Homer's Iliad.",
    "But the tablets broke into pieces, and some sat unexamined on shelves at the Iraq National Museum.",
    "Enrique Jiménez of LMU Munich and Anmar Fadhil of the University of Baghdad spent five years rebuilding it.",
    "They used the Electronic Babylonian Library, an A.I. platform with about 50,000 digitized fragments. It matches tiny shards to broken lines.",
    "Basically, the world's hardest jigsaw puzzle, with no picture on the box.",
    "They recovered about 120 new lines, the biggest expansion of the text in around 100 years. Now about 90 percent can be read.",
    "And the new lines reveal a plot twist about Babylon's chief god, Marduk.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]
SAND = vgrad(SW, SH, (255, 236, 200), (240, 206, 160)).convert("RGBA")
NIGHT = vgrad(SW, SH, (50, 40, 70), (90, 60, 80)).convert("RGBA")
HOLES = [(0.3, 0.35, 70), (0.68, 0.55, 80), (0.4, 0.75, 60)]
MISS = (3, 4, 7, 8, 10)


def bg(kind="sand"):
    img = (SAND if kind == "sand" else NIGHT).copy()
    return img, ImageDraw.Draw(img)


# ---------------------------------------------------------------- 0 hook: tablet with holes -> pieces fly in
def _s0a(t, lt):
    img, d = bg()
    draw_tablet(d, 540, 1000, 640, 820, rows=12, seed=3, missing=MISS, holes=HOLES)
    for i, (u, v, r) in enumerate(HOLES):   # gaps pulse gently
        a = 0.5 + 0.5 * math.sin(lt * 4 + i)
        hx, hy = 540 - 320 + u * 640, 1000 - 410 + v * 820
        E(d, hx, hy, r * 0.25 * a + 2, r * 0.25 * a + 2, C["pink"], 0)
    craft.motes(d, t, seed=2, n=12, area=(0, 300, 1080, 1400), col=(255, 248, 230), drift=10)
    cam_move(lt, [(0, 540, 1000, 1.12), (3.4, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: st(im, 340, "120 LINES MISSING", 100, C["white"], at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):
    img, d = bg()
    fill = [ease_out(prog(lt, 0.2 + 0.3 * i, 0.6)) for i in range(3)]
    holes = [h for h, f in zip(HOLES, fill) if f < 1]
    draw_tablet(d, 540, 1000, 640, 820, rows=12, seed=3, missing=MISS if min(fill) < 1 else (), holes=holes,
                glow_rows=MISS if min(fill) >= 1 else ())
    for i, ((u, v, r), f) in enumerate(zip(HOLES, fill)):
        if 0 < f < 1:
            tx, ty = 540 - 320 + u * 640, 1000 - 410 + v * 820
            sx, sy = tx + 500 * (1 - f) * (1 if i % 2 else -1), ty - 400 * (1 - f)
            draw_shard(d, sx, sy, r, seed=i + 10, glow=1.0)
    if min(fill) >= 1:
        sparkles(d, t, 540, 1000, 380, n=8)
    cam_move(lt, [(0, 540, 1000, 1.2), (2.2, 540, 1000, 1.28)])
    hud(lambda im, lt=lt: st(im, 340, "NOT ANYMORE!", 112, YEL, at=1.0, lt=lt, rot=2))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (3.3, _s0b)])


# ---------------------------------------------------------------- 1 the Erra Epic; cuneiform; 806 lines
def _s1a(t, lt):
    img, d = bg()
    draw_tablet(d, 540, 1000, 600, 760, rows=11, seed=5)
    cam_move(lt, [(0, 540, 1000, 1.12), (3.8, 540, 980, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "THE ERRA EPIC", 116, YEL, at=0.1, lt=lt, rot=-2)
        st(im, 490, "A BABYLONIAN POEM", 76, C["white"], at=0.9, lt=lt, rot=2)
    hud(hudf)
    return img


def _s1b(t, lt):   # macro insert: a reed stylus pressing wedges into wet clay
    img = vgrad(SW, SH, CLAY_L, CLAY).convert("RGBA"); d = ImageDraw.Draw(img)
    for r in range(5):
        LN(d, [(80, 760 + r * 150), (1000, 760 + r * 150)], tint(CLAY, 0.9), 4)
    # QA: the hand used to snap to the next wedge every 0.25 s; now it presses, then glides to the next spot
    def wpos(i):
        return 180 + (i % 7) * 110, 830 + (i // 7) * 150
    u = lt * 3.0
    i = int(u); fr = u - i
    for k in range(min(i + (1 if fr > 0.3 else 0), 14)):
        wedge(d, *wpos(k), 3.0, [0.0, math.pi / 2, -0.6][k % 3])
    press = math.sin(math.pi * clamp(fr / 0.5)) if fr < 0.5 else 0.0
    a, b = wpos(min(i, 13)), wpos(min(i + 1, 13))
    g = ease_in_out(clamp((fr - 0.5) / 0.5))
    hx, hy = a[0] + (b[0] - a[0]) * g, a[1] + (b[1] - a[1]) * g
    draw_stylus_hand(d, hx + 4, hy - 6, 2.2, press=press)
    cam_move(lt, [(0, 560, 1000, 1.15), (2.6, 600, 980, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "CUNEIFORM ON CLAY", 96, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def _s1c(t, lt):
    img, d = bg()
    for i in range(5):
        p = ease_out(prog(lt, 0.1 + 0.15 * i, 0.5))
        draw_tablet(d, 230 + i * 155, 1080 - 30 * (i % 2) + 80 * (1 - p), 200, 280, rows=5, seed=20 + i)
    cnt = int(806 * ease_out(prog(lt, 0.2, 1.6)))
    cam_move(lt, [(0, 540, 1050, 1.05), (2.4, 540, 1050, 1.12)])
    hud(lambda im, lt=lt, cnt=cnt: st(im, 340, f"{cnt} LINES", 120, YEL, at=0.1, lt=lt, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.8, _s1b), (6.5, _s1c)])


# ---------------------------------------------------------------- 2 Babylon's counterpart to the Iliad
def s2(t, lt):
    img, d = bg()
    a = ease_out(prog(lt, 0.1, 0.5)); b = ease_out(prog(lt, 0.9, 0.5))
    draw_tablet(d, 300, 1050 + 100 * (1 - a), 300, 400, rows=6, seed=31)
    # a scroll for the Greek epic
    y = 1050 + 100 * (1 - b)
    d.rectangle([S(670), S(y - 200), S(870), S(y + 200)], fill=(250, 240, 214), outline=INK, width=int(S(7)))
    for k in (-1, 1):
        E(d, 770, y + k * 200, 120, 30, (226, 206, 160), 7)
    for i in range(7):
        LN(d, [(700, y - 140 + i * 45), (840 - 30 * (i % 2), y - 140 + i * 45)], (180, 160, 130), 8)
    if lt > 1.6:
        e = pop(prog(lt, 1.6, 0.35))
        LN(d, [(500 - 40 * e, 1020), (500 + 40 * e, 1020)], INK, 16); LN(d, [(500 - 40 * e, 1080), (500 + 40 * e, 1080)], INK, 16)
    craft.motes(d, t, seed=6, n=10, area=(0, 500, 1080, 1400), col=(255, 248, 230), drift=10)
    cam_move(lt, [(0, 540, 1060, 1.15), (4.9, 540, 1060, 1.25)])
    hud(lambda im, lt=lt: st(im, 340, "BABYLON\u2019S ILIAD", 112, YEL, at=1.8, lt=lt, rot=-2))
    return img


# ---------------------------------------------------------------- 3 broken; unexamined on museum shelves
def _s3a(t, lt):
    img, d = bg()
    br = ease_out(prog(lt, 0.4, 0.8))
    if br < 0.02:
        draw_tablet(d, 540, 1000, 600, 760, rows=11, seed=5)
    else:
        for i in range(7):
            a = i * 2 * math.pi / 7 + 0.3
            r = 360 * br * (0.5 + 0.5 * rnd(40, i))
            draw_shard(d, 540 + math.cos(a) * r, 1000 + math.sin(a) * r * 0.9, 120, seed=40 + i, ang=a + lt * 0.3 * (i % 2 - 0.5))
    shake(lt, 0.4, amp=9)
    cam_move(lt, [(0, 540, 1000, 1.12), (2.8, 540, 1000, 1.08)])
    hud(lambda im, lt=lt: st(im, 340, "BROKEN TO PIECES", 104, C["white"], at=0.5, lt=lt, rot=-2))
    return img


def _s3b(t, lt):
    img = vgrad(SW, SH, (200, 186, 166), (176, 160, 140)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(150, 120, 96))
    draw_museum_shelf(d, 100, 980, 1400, rows=3, seed=7)
    craft.motes(d, t, seed=8, n=18, area=(80, 400, 1000, 1400), col=(255, 246, 220), drift=8)
    cam_move(lt, [(0, 540, 1050, 1.15), (3.4, 520, 1060, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "IRAQ NATIONAL MUSEUM", 84, YEL, at=0.1, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (2.8, _s3b)])


# ---------------------------------------------------------------- 4 two scholars, five years
def _s4a(t, lt):
    img = vgrad(SW, SH, (236, 226, 210), (214, 200, 180)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1300), SW, SH], fill=(170, 130, 96))
    d.rectangle([S(160), S(1240), S(920), S(1300)], fill=(196, 150, 104), outline=INK, width=int(S(6)))
    draw_person(d, 250, 1420, 1.9, 0, 1, body=(90, 130, 210), skin=(226, 170, 128), hair=(50, 36, 30))
    draw_person(d, 830, 1420, 1.9, 0, -1, body=(61, 160, 110), skin=(198, 140, 100), hair=(30, 26, 24))
    for i in range(5):
        draw_shard(d, 380 + i * 80, 1210 - 10 * math.sin(lt * 2 + i), 34, seed=50 + i, rows=2)
    cam_move(lt, [(0, 540, 1150, 1.15), (4.4, 540, 1150, 1.25)])
    def hudf(im, lt=lt):
        st(im, 330, "LMU MUNICH", 100, C["white"], at=0.3, lt=lt, rot=-2)
        st(im, 480, "+ UNIVERSITY OF BAGHDAD", 72, YEL, at=2.4, lt=lt, rot=2)
    hud(hudf)
    return img


def _s4b(t, lt):
    img, d = bg()
    yr = 2021 + int(5 * ease_in_out(prog(lt, 0.2, 2.8)))
    calendar(img, 540, 980, "YEAR", str(yr), 1.0, col=(120, 170, 230), w=420, h=380)
    craft.motes(d, t, seed=14, n=14, area=(0, 400, 1080, 1500), col=(255, 250, 235), drift=16)
    cam_move(lt, [(0, 540, 1000, 1.1), (4.2, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "5 YEARS OF WORK", 108, YEL, at=0.1, lt=lt, rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (4.4, _s4b)])


# ---------------------------------------------------------------- 5 Electronic Babylonian Library: 50,000 fragments, matching
def _s5a(t, lt):
    img = vgrad(SW, SH, (40, 46, 80), (70, 60, 110)).convert("RGBA"); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = draw_laptop(d, 540, 1300, 2.0)
    n = int(30 * ease_out(prog(lt, 0.2, 3.0)))
    for i in range(n):
        c, r = i % 6, i // 6
        draw_shard(d, x0 + 60 + c * 62, y0 + 60 + r * 80, 22, seed=60 + i, rows=1)
    cnt = int(50000 * ease_out(prog(lt, 0.2, 3.0)))
    cam_move(lt, [(0, 540, 1050, 1.1), (4.6, 540, 1040, 1.2)])
    def hudf(im, lt=lt, cnt=cnt):
        st(im, 330, "ELECTRONIC BABYLONIAN LIBRARY", 64, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 480, f"~{cnt:,} FRAGMENTS", 84, YEL, at=1.2, lt=lt, rot=2)
    hud(hudf)
    return img


def _s5b(t, lt):   # a shard slides into its broken line and glows: match!
    img, d = bg()
    f = ease_in_out(prog(lt, 0.5, 2.0))
    draw_tablet(d, 540, 1050, 640, 760, rows=11, seed=9, holes=[] if f >= 1 else [(0.62, 0.45, 90)])
    tx, ty = 540 - 320 + 0.62 * 640, 1050 - 380 + 0.45 * 760
    if f < 1:
        draw_shard(d, tx + 360 * (1 - f), ty - 420 * (1 - f), 90, seed=70, glow=0.6)
    else:
        glow(img, tx, ty, 150, col=(255, 230, 140), a=120)
        draw_shard(d, tx, ty, 90, seed=70)
        sparkles(d, t, tx, ty, 170, n=6)
    craft.motes(d, t, seed=15, n=14, area=(0, 400, 1080, 1500), col=(255, 250, 235), drift=16)
    cam_move(lt, [(0, 540, 1050, 1.15), (5.0, 600, 1000, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "MATCH!", 140, GREEN, fg=C["white"], at=2.6, lt=lt, rot=-3))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (4.6, _s5b)])


# ---------------------------------------------------------------- 6 humor: the hardest jigsaw, no picture on the box
def s6(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(214, 176, 126))
    for i in range(9):
        draw_shard(d, 220 + (i % 5) * 150, 1330 - (i // 5) * 60 + 6 * math.sin(lt * 3 + i), 40, seed=80 + i, rows=2)
    land = move(lt, 0.2, 0.8, -500, 0, antic=0.0)
    draw_puzzle_box(d, 500, 940 + land, 1.8, t=lt)
    shake(lt, 1.0, amp=6)
    cam_move(lt, [(0, 560, 1080, 1.15), (4.9, 560, 1070, 1.25)])
    def hudf(im, lt=lt):
        st(im, 330, "HARDEST JIGSAW EVER", 92, YEL, at=0.3, lt=lt, rot=-2)
        st(im, 480, "NO PICTURE ON THE BOX", 76, C["pink"], fg=C["white"], at=2.4, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 7 ~120 new lines; biggest in ~100 years; ~90% legible
def _s7a(t, lt):
    img, d = bg()
    n = int(len(MISS) * ease_out(prog(lt, 0.3, 2.4)))
    draw_tablet(d, 540, 1000, 640, 820, rows=12, seed=3, missing=MISS[n:], glow_rows=MISS[:n])
    cnt = int(120 * ease_out(prog(lt, 0.3, 2.4)))
    cam_move(lt, [(0, 540, 1000, 1.12), (4.0, 540, 1000, 1.2)])
    hud(lambda im, lt=lt, cnt=cnt: st(im, 340, f"~{cnt} NEW LINES", 104, YEL, at=0.1, lt=lt, rot=-2))
    return img


def _s7b(t, lt):
    img, d = bg()
    calendar(img, 540, 980, "BIGGEST IN", "~100 YRS", prog(lt, 0.0, 0.5), col=(255, 110, 150), w=500, h=400)
    sparkles(d, t, 540, 980, 330, n=6)
    cam_move(lt, [(0, 540, 1000, 1.1), (2.6, 540, 1000, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "BIGGEST ADDITION", 100, C["white"], at=0.1, lt=lt, rot=2))
    return img


def _s7c(t, lt):
    img, d = bg()
    draw_tablet(d, 540, 880, 420, 520, rows=8, seed=3, glow_rows=(2, 5))
    f = 0.9 * ease_out(prog(lt, 0.2, 1.8))
    draw_progress(d, 200, 1260, 680, 110, f, label=f"{int(round(f * 100))}%")
    cam_move(lt, [(0, 540, 1050, 1.1), (3.2, 540, 1050, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "~90% READABLE NOW", 96, GREEN, fg=C["white"], at=0.4, lt=lt, rot=-2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (4.0, _s7b), (6.6, _s7c)])


# ---------------------------------------------------------------- 8 plot twist about Marduk
def s8(t, lt):
    img, d = bg("night")
    glow(img, 540, 1000, 420, col=(255, 210, 120), a=80 + int(30 * math.sin(lt * 3)))
    draw_tablet(d, 540, 1000, 600, 760, rows=11, seed=12, glow_rows=(4, 5, 6))
    pq = pop(prog(lt, 1.6, 0.4))
    if pq > 0.05:
        text_center(d, 720, 700 - 10 * math.sin(lt * 4), "!?", 160 * pq, fill=YEL)   # QA: was cut by the right edge
    craft.motes(d, t, seed=13, n=14, area=(0, 400, 1080, 1400), col=(255, 230, 160), drift=12)
    cam_move(lt, [(0, 540, 1000, 1.15), (4.9, 540, 980, 1.3)])
    def hudf(im, lt=lt):
        st(im, 330, "A PLOT TWIST!", 120, YEL, at=0.8, lt=lt, rot=-3)
        st(im, 490, "ABOUT THE GOD MARDUK", 72, C["white"], at=2.6, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook, tablet complete)
def s9(t, lt):
    img, d = bg()
    draw_tablet(d, 540, 1000, 640, 820, rows=12, seed=3, glow_rows=MISS)
    sparkles(d, t, 540, 1000, 380, n=8)
    craft.motes(d, t, seed=2, n=12, area=(0, 300, 1080, 1400), col=(255, 248, 230), drift=10)
    cam_move(lt, [(0, 540, 1000, 1.2), (2.6, 540, 1000, 1.12)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (6, [(0.0, "rest", "thinking"), (2.6, "shrug", "happy")], {}),
        (8, [(0.0, "rest", "surprised"), (2.4, "point", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep037/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[0] + 3.3 + 1.0, "sparkle"), (st_[1] + 0.3, "pop"), (st_[1] + 3.9, "tick"), (st_[1] + 6.6, "pop"),
           (st_[2] + 1.9, "pop"), (st_[3] + 0.5, "whoosh"), (st_[3] + 2.9, "pop"), (st_[4] + 0.4, "pop"), (st_[4] + 4.5, "tick"),
           (st_[5] + 0.3, "pop"), (st_[5] + 4.6 + 2.6, "sparkle"), (st_[6] + 1.1, "pop"), (st_[6] + 3.4, "boing"),
           (st_[7] + 0.3, "pop"), (st_[7] + 4.1, "pop"), (st_[7] + 6.7, "sparkle"), (st_[8] + 1.7, "pop"), (st_[9] + 0.2, "pop")]
    run2("ep037", "erra_epic_lost_lines", LINES, SCENES, sfx=SFX, seed=37, mascot=MASCOT)
