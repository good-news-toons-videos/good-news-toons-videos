"""Episode 018: The Maldives' first confirmed reef manta ray nursery (Maamunagau Lagoon, Raa Atoll).
Sources: University of Exeter news (Dec 3, 2026), DIVE Magazine (Dec 1, 2026), Journal of Fish Biology (doi 10.1111/jfb.70747).
Store-promo episode (HappyTails Emporium end card)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, rnd, shake, squash, beats
from cast_manta import *
from epkit import run2, REPO

LINES = [
    "Where do baby manta rays grow up?",
    "For years, almost nobody knew. Now scientists have confirmed the Maldives' first manta ray nursery, in Maamunagau Lagoon in Raa Atoll.",
    "It's only the sixth manta nursery known anywhere in the world.",
    "From 2019 to 2022, the Manta Trust and the University of Exeter filmed the lagoon in 366 underwater video surveys.",
    "Using photo ID, they told apart 354 different reef mantas.",
    "42 were babies in their first year, and 146 more were juveniles. The smallest had a wingspan of just 1.6 meters.",
    "And here's the sweet part: 88 percent of those babies were spotted again. They stuck around.",
    "The sheltered lagoon gives young mantas a safe place to learn to swim, feed and survive.",
    "But boats have already hit some young mantas. So researchers hope for more protection, like boat speed limits and smaller snorkel groups.",
    "Follow for a little good news every day.",
]

UP = -math.pi / 2
HERO_SEED = 7                     # the one baby manta we follow through the film (path of action)
DEEP = vgrad(SW, SH, (40, 120, 170), (20, 54, 100)).convert("RGBA")
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
NIGHT = vgrad(SW, SH, (28, 60, 110), (40, 96, 150)).convert("RGBA")
GREEN = (90, 210, 120)


def stk(im, y, text, size, bg, lt, t0=0.0, fg=C["ink"], rot=-2, cx=465, maxw=720):
    """sticker that always fits inside the safe box (x 70..850)."""
    while text_w(text, size) + 88 > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, t0, 0.3)), rot=rot)


def swim(lt, x0, y0, ax=60, ay=40, f=0.35, ph=0.0):
    """gentle figure-eight drift for a gliding manta: position + heading (always smooth, no loops reset)."""
    x = x0 + ax * math.sin(lt * f * 2 * math.pi + ph)
    y = y0 + ay * math.sin(lt * f * 4 * math.pi + ph)
    dx = ax * f * 2 * math.pi * math.cos(lt * f * 2 * math.pi + ph)
    dy = ay * f * 4 * math.pi * math.cos(lt * f * 4 * math.pi + ph) - 60
    return x, y, math.atan2(dy, dx * 0.4)


def flap(t, rate=1.1, ph=0.0):
    return math.sin(t * rate * 2 * math.pi + ph)


def hero(d, t, x, y, s, ang=UP, tilt=1.0, expr="happy", open_=None, mouth=0.0):
    draw_manta(d, x, y, s, ang, flap(t, 1.0), blink(t, 3) if open_ is None else open_, baby=True, tilt=tilt, expr=expr, mouth=mouth)


# ------------------------------------------------------------------ 0 hook
def s0(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    draw_mini_manta(d, 860 + 30 * math.sin(lt), 560, 60, UP + 0.3, flap(t, 0.8), col=MANTA["top"])   # grown-up far off
    x, y, a = swim(lt, 520, 1030, 70, 30, 0.18)
    craft.glow(img, x, y, 260, (200, 250, 250), 70)
    hero(d, t, x, y - 40 * lt, 250, a, tilt=0.75)
    draw_bubbles(d, t, seed=5, n=10)
    fg_blur(img, "rock", 760, 1360, 420, 220, col=(30, 96, 110), seed=2)
    cam_move(lt, [(0, 540, 1000, 1.25), (2.8, 540, 960, 1.38)])
    hud(lambda im, lt=lt: (stk(im, 330, "BABY MANTAS", 116, C["yellow"], lt, 0.0, rot=-3),
                           stk(im, 500, "GROW UP WHERE?", 90, C["white"], lt, 0.35, rot=2)))
    return img


# ------------------------------------------------------------------ 1 nobody knew -> Maldives -> the lagoon
def _s1a(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    for i in range(5):     # question marks drifting in the big blue
        x = 160 + i * 190; y = 1250 - ((lt * 70 + i * 230) % 900)
        a = min(1.0, (1250 - y) / 120, (y - 350) / 120)
        if a > 0.08:
            text_center(d, x, y, "?", 120 * a, fill=(150, 200, 230))
    x = move(lt, 0.3, 2.0, -200, 520)
    hero(d, t, x, 900, 150, 0.0, tilt=0.8, expr="wow")
    cam_move(lt, [(0, 540, 960, 1.0), (2.7, 540, 940, 1.1)])
    hud(lambda im, lt=lt: stk(im, 330, "FOR YEARS: ???", 110, C["white"], lt, 0.1))
    return img


def _s1b(t, lt):
    img = vgrad(SW, SH, (70, 170, 220), (40, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    # stylized Maldives: a north-south chain of ring atolls (illustrative)
    for i, (x, y, r) in enumerate([(560, 700, 60), (500, 850, 80), (590, 1010, 70), (520, 1170, 90), (600, 1330, 70), (540, 1460, 55)]):
        draw_atoll(d, x, y, r, t, seed=i)
    p = pop(prog(lt, 1.0, 0.4))
    if p > 0.05:
        E(d, 500, 1080 - 40 * p, 26 * p, 26 * p, C["pink"], 5)
        poly(d, [(484, 1090 - 40 * p), (516, 1090 - 40 * p), (500, 1130 - 30 * p)], C["pink"], 4)
    cam_move(lt, [(0, 540, 960, 1.0), (3.8, 530, 900, 1.25)])
    hud(lambda im, lt=lt: stk(im, 330, "THE MALDIVES", 116, C["yellow"], lt, 0.15, rot=2))
    hud(lambda im, lt=lt: stk(im, 500, "FIRST NURSERY", 92, GREEN, lt, 1.2, fg=C["white"]))
    return img


def _s1c(t, lt):
    img = vgrad(SW, SH, (70, 170, 220), (40, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_atoll(d, 540, 1060, 400, t, seed=11)
    for i in range(3):    # mantas gliding inside the calm lagoon (seen from above)
        a = lt * 0.35 + i * 2.1
        mx, my = 540 + math.cos(a) * 210, 1060 + math.sin(a) * 190
        draw_mini_manta(d, mx, my, 46 if i else 70, a + math.pi, flap(t, 0.9, i), col=MANTA["baby_top"] if i == 0 else MANTA["top"])
    cam_move(lt, [(0, 540, 1000, 1.15), (3.6, 540, 1000, 1.3)])
    hud(lambda im, lt=lt: stk(im, 330, "MAAMUNAGAU LAGOON", 86, C["white"], lt, 0.1, rot=-2))
    hud(lambda im, lt=lt: stk(im, 490, "RAA ATOLL", 80, C["yellow"], lt, 1.6, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.75, _s1b), (6.6, _s1c)])


# ------------------------------------------------------------------ 2 sixth known
def s2(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for i in range(6):
        x = 250 + (i % 3) * 290; y = 820 + (i // 3) * 300
        sc = pop(prog(lt, 0.25 + i * 0.32, 0.3)) if i < 5 else pop(prog(lt, 2.2, 0.4))
        E(d, x, y, 120, 120, (220, 238, 246) if i < 5 else (255, 236, 150), 7)
        if sc > 0.05:
            draw_mini_manta(d, x, y + 8 * math.sin(t * 2 + i), 80 * sc, UP, flap(t, 0.8, i), col=MANTA["top"] if i < 5 else MANTA["baby_top"])
        text_center(d, x, y + 160, str(i + 1), 46, fill=(150, 140, 130) if i < 5 else C["ink"])
    if lt > 2.2:
        craft.glow(img, 830, 1120, 170, (255, 230, 120), int(90 * pop(prog(lt, 2.2, 0.4))))
    shake(lt, 2.25, amp=5)
    cam_move(lt, [(0, 540, 980, 1.05), (4.5, 620, 1040, 1.2)])
    hud(lambda im, lt=lt: stk(im, 330, "ONLY 6 KNOWN", 120, C["yellow"], lt, 0.1))
    hud(lambda im, lt=lt: stk(im, 500, "WORLDWIDE", 84, C["white"], lt, 2.3, rot=2))
    return img


# ------------------------------------------------------------------ 3 the study
def _s3a(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for i, yr in enumerate(("2019", "2020", "2021", "2022")):
        x = 210 + i * 220
        p = ease_out(prog(lt, 0.2 + i * 0.45, 0.4))
        if p > 0.02:
            d.rounded_rectangle([S(x - 90), S(1000 - 110 + 60 * (1 - p)), S(x + 90), S(1000 + 110 + 60 * (1 - p))], radius=S(20), fill=C["white"], outline=INK, width=int(S(7)))
            d.rectangle([S(x - 90), S(1000 - 110 + 60 * (1 - p)), S(x + 90), S(1000 - 50 + 60 * (1 - p))], fill=(120, 190, 230), outline=INK, width=int(S(7)))
            text_center(d, x, 1030 + 60 * (1 - p), yr, 52)
    cam_move(lt, [(0, 540, 1000, 1.15), (3.4, 540, 1000, 1.25)])
    hud(lambda im, lt=lt: stk(im, 330, "2019 TO 2022", 116, C["yellow"], lt, 0.1))
    return img


def _s3b(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    x = move(lt, 0.0, 3.2, 820, 470, antic=0.06)
    draw_manta(d, x, 900, 190, math.pi + 0.15 * math.sin(lt), flap(t), blink(t, 4), tilt=0.8)
    draw_cam_rig(d, 300, 1430, 1.6, t)
    fg_blur(img, "rock", -80, 1420, 380, 220, col=(30, 96, 110), seed=4)
    cam_move(lt, [(0, 520, 1150, 1.5), (3.3, 470, 1110, 1.42)])     # low, medium, by the camera
    hud(lambda im, lt=lt: stk(im, 330, "MANTA TRUST", 108, C["white"], lt, 0.1, rot=-2))
    hud(lambda im, lt=lt: stk(im, 490, "+ UNIVERSITY OF EXETER", 64, (120, 190, 230), lt, 0.9, rot=1))
    return img


def _s3c(t, lt):
    img = NIGHT.copy(); d = ImageDraw.Draw(img)
    n = int(366 * ease_in_out(prog(lt, 0.2, 2.6)))
    for i in range(n):     # 366 survey clips as little video tiles (18 x 21 grid)
        x = 130 + (i % 18) * 46; y = 640 + (i // 18) * 40
        d.rounded_rectangle([S(x - 18), S(y - 13), S(x + 18), S(y + 13)], radius=S(5), fill=(120, 210, 230) if i % 7 else (250, 200, 80))
        if i % 9 == 0:
            d.polygon([(S(x - 5), S(y - 7)), (S(x - 5), S(y + 7)), (S(x + 7), S(y))], fill=C["white"])
    cam_move(lt, [(0, 540, 1050, 1.05), (3.6, 540, 1050, 1.12)])
    hud(lambda im, lt=lt, n=n: stk(im, 330, f"{n} VIDEO SURVEYS", 96, C["yellow"], lt, 0.0))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.2, _s3b), (6.7, _s3c)])


# ------------------------------------------------------------------ 4 photo ID
def _s4a(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    for i, (sd, x) in enumerate(((2, 290), (HERO_SEED, 790))):
        draw_manta(d, x, 980 + 20 * math.sin(t * 1.5 + i), 230, UP, flap(t, 0.9, i), belly=True, spot_seed=sd)
    # a magnifier sliding over the belly spots
    mx = move(lt, 0.5, 1.4, 290, 790)
    d.ellipse([S(mx - 130), S(980 - 130), S(mx + 130), S(980 + 130)], outline=INK, width=int(S(16)))
    d.ellipse([S(mx - 130), S(980 - 130), S(mx + 130), S(980 + 130)], outline=C["white"], width=int(S(7)))
    LN(d, [(mx + 92, 1072), (mx + 190, 1170)], INK, 34); LN(d, [(mx + 92, 1072), (mx + 190, 1170)], (250, 200, 80), 22)
    cam_move(lt, [(0, 540, 1000, 1.25), (3.0, 560, 1000, 1.35)])
    hud(lambda im, lt=lt: stk(im, 330, "PHOTO ID", 120, C["white"], lt, 0.1))
    hud(lambda im, lt=lt: stk(im, 500, "EVERY BELLY IS UNIQUE", 70, C["yellow"], lt, 1.0, rot=2))
    return img


def _s4b(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    n = int(354 * ease_in_out(prog(lt, 0.1, 2.0)))
    for i in range(n):       # 354 individual mantas (18 x 20 grid)
        x = 128 + (i % 18) * 48; y = 600 + (i // 18) * 44
        draw_mini_manta(d, x, y + 3 * math.sin(t * 2 + i * 0.4), 19, UP, 0.0, col=MANTA["baby_top"] if (i * 7) % 11 == 0 else MANTA["patch"], ow=2)
    cam_move(lt, [(0, 540, 1060, 1.12), (3.0, 540, 1060, 1.04)])
    hud(lambda im, lt=lt, n=n: stk(im, 330, f"{n} REEF MANTAS", 104, C["yellow"], lt, 0.0, rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (2.85, _s4b)])


# ------------------------------------------------------------------ 5 babies, juveniles, 1.6 m
def _s5a(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    n = int(42 * ease_out(prog(lt, 0.15, 1.6)))
    for i in range(n):        # 42 first-year babies (6 x 7)
        x = 220 + (i % 7) * 105; y = 640 + (i // 7) * 105
        sc = pop(clamp((lt - 0.15 - i * 0.035) / 0.25))
        draw_mini_manta(d, x + 6 * math.sin(t * 1.6 + i), y, 40 * sc, UP, flap(t, 1.0, i * 0.5), col=MANTA["baby_top"])
    cam_move(lt, [(0, 540, 960, 1.15), (3.0, 540, 940, 1.25)])
    hud(lambda im, lt=lt, n=n: stk(im, 330, f"{n} BABIES", 120, C["yellow"], lt, 0.0))
    hud(lambda im, lt=lt: stk(im, 500, "IN THEIR FIRST YEAR", 72, C["white"], lt, 0.9, rot=2))
    return img


def _s5b(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    n = int(146 * ease_in_out(prog(lt, 0.15, 1.8)))
    for i in range(n):        # 146 juveniles (12 x 13), a bit bigger
        x = 140 + (i % 12) * 72; y = 560 + (i // 12) * 66
        draw_mini_manta(d, x + 4 * math.sin(t * 1.4 + i), y, 26, UP, flap(t, 0.9, i * 0.3), col=(96, 120, 170), ow=2)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.0, 540, 1000, 1.1)])
    hud(lambda im, lt=lt, n=n: stk(im, 330, f"+ {n} JUVENILES", 104, C["white"], lt, 0.0, rot=2))
    return img


def _s5c(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    y = 900 + 12 * math.sin(lt * 1.5)
    hero(d, t, 540, y, 330, UP, expr="happy")
    # measuring tape across the wingspan (tip to tip)
    p = ease_in_out(prog(lt, 0.4, 1.2))
    if p > 0.01:
        x0 = 540 - 340 * p; x1 = 540 + 340 * p
        d.rounded_rectangle([S(x0), S(y + 150), S(x1), S(y + 205)], radius=S(10), fill=(255, 214, 80), outline=INK, width=int(S(6)))
        for k in range(int((x1 - x0) / 34)):
            LN(d, [(x0 + 17 + k * 34, y + 150), (x0 + 17 + k * 34, y + 172 + 10 * (k % 2))], INK, 3)
    cam_move(lt, [(0, 540, 980, 1.35), (3.6, 540, 1000, 1.5)])
    hud(lambda im, lt=lt: stk(im, 330, "SMALLEST: 1.6 M", 110, C["yellow"], lt, 1.4))
    hud(lambda im, lt=lt: stk(im, 500, "WINGSPAN", 84, C["white"], lt, 1.8, rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.15, _s5b), (5.9, _s5c)])


# ------------------------------------------------------------------ 6 88% seen again: they stuck around
def _s6a(t, lt):
    img = vgrad(SW, SH, (70, 170, 220), (40, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_atoll(d, 540, 1000, 420, t, seed=11)
    # the hero baby swims out toward the reef... and circles back home (path drawn as a dotted trail)
    pts = []
    for k in range(60):
        u = k / 59 * 2 * math.pi
        pts.append((540 + 260 * math.sin(u), 1000 - 230 * math.sin(u) * math.cos(u) * 1.6))
    u = ease_in_out(prog(lt, 0.2, 2.6)) * 2 * math.pi
    for k in range(0, 60, 3):
        if k / 59 * 2 * math.pi <= u:
            E(d, pts[k][0], pts[k][1], 7, 7, C["white"], 0)
    hx, hy = 540 + 260 * math.sin(u), 1000 - 230 * math.sin(u) * math.cos(u) * 1.6
    dx = 260 * math.cos(u); dy = -230 * 1.6 * math.cos(2 * u)
    draw_mini_manta(d, hx, hy, 60, math.atan2(dy, dx) if abs(dx) + abs(dy) > 1 else UP, flap(t), col=MANTA["baby_top"])
    cam_move(lt, [(0, 540, 1000, 1.1), (2.6, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: stk(im, 330, "THE SWEET PART", 104, C["pink"], lt, 0.1, fg=C["white"]))
    return img


def _s6b(t, lt):
    img = DEEP.copy(); d = ImageDraw.Draw(img)
    for i in range(100):
        x = 243 + (i % 10) * 66; y = 720 + (i // 10) * 66
        seen = i < 88 and lt > 0.3 + i * 0.012
        if seen:
            E(d, x, y, 28, 28, GREEN, 0)
        draw_mini_manta(d, x, y + 3 * math.sin(t * 2 + i), 22, UP, 0.0, col=MANTA["baby_top"] if seen else (110, 130, 160), ow=2)
    cam_move(lt, [(0, 540, 1040, 1.08), (2.6, 540, 1040, 1.14)])
    hud(lambda im, lt=lt: stk(im, 330, "88% SEEN AGAIN", 108, GREEN, lt, 0.4, fg=C["white"]))
    return img


def _s6c(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    expr, op = face_at(lt, [(0, "happy"), (0.5, "joy")], t=t, seed=3)
    y = 980 + squash(lt, 0.5, amt=1, dur=0.6) * 30
    hero(d, t, 540, y, 380, UP + 0.08 * math.sin(lt * 2), tilt=0.85, expr=expr, open_=op)
    for i in range(4):    # little hearts drift up
        u = (lt * 0.5 + i * 0.25) % 1
        draw_heart(d, 300 + i * 160, 720 - u * 300, 26 * min(1, u * 6, (1 - u) * 6), C["pink"])
    cam_move(lt, [(0, 540, 960, 1.55), (1.8, 540, 940, 1.7)])
    hud(lambda im, lt=lt: stk(im, 330, "THEY STUCK AROUND", 92, C["yellow"], lt, 0.1))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.55, _s6b), (5.0, _s6c)])


# ------------------------------------------------------------------ 7 sheltered lagoon: swim, feed, survive
def _s7a(t, lt):
    img = vgrad(SW, SH, (60, 150, 210), (40, 120, 190)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(7):    # rough open sea outside the reef: rolling white wave crests
        y = 560 + i * 150
        pts = [(x, y + 18 * math.sin(x / 60 + t * 3 + i)) for x in range(-20, 1120, 40)]
        LN(d, pts, (225, 245, 255), 9)
    draw_atoll(d, 540, 1000, 360, t, seed=11)
    draw_mini_manta(d, 540 + 90 * math.sin(lt * 0.8), 1000 + 40 * math.sin(lt * 1.6), 56, UP + 0.4 * math.cos(lt * 0.8), flap(t), col=MANTA["baby_top"])
    cam_move(lt, [(0, 540, 1000, 1.0), (2.6, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: stk(im, 330, "SHELTERED LAGOON", 100, C["white"], lt, 0.1))
    return img


def _s7b(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    for i in range(26):    # drifting plankton specks for the baby to scoop up
        x = (rnd(18, i) * 1300 - lt * 90 * (0.6 + rnd(19, i))) % 1200 - 60
        y = 700 + rnd(20, i) * 500 + 14 * math.sin(lt * 2 + i)
        E(d, x, y, 6, 6, (255, 250, 200), 0)
    mouth = 0.5 + 0.5 * math.sin(lt * 3.0)
    x = move(lt, 0.0, 3.5, 820, 360, antic=0.05)
    hero(d, t, x, 950 + 30 * math.sin(lt * 2), 230, math.pi, tilt=0.8, mouth=mouth)
    cam_move(lt, [(0, 640, 1000, 1.5), (3.8, 440, 980, 1.6)])
    hud(lambda im, lt=lt: stk(im, 330, "LEARN TO SWIM", 104, C["yellow"], lt, 0.1, rot=-2))
    hud(lambda im, lt=lt: stk(im, 490, "& FEED", 90, C["white"], lt, 0.9, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (2.6, _s7b)])


# ------------------------------------------------------------------ 8 boats -> protection
def _s8a(t, lt):        # low angle from the sand: a boat passes overhead, the baby ducks lower
    img = vgrad(SW, SH, (150, 230, 240), (60, 170, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW, S(330)], fill=(200, 240, 250))
    wavy_band(d, 330, 10, 200, t * 2, (120, 210, 230), bottom=360)
    bx = 1000 - 1350 * ease_in_out(prog(lt, 0.0, 3.0))
    draw_speedboat(d, bx, 330, 1.6, t)
    dip = ease_out(prog(lt, 0.6, 0.6)) * 160
    hero(d, t, 540, 820 + dip, 230, UP + 0.1, tilt=0.7, expr="wow" if lt > 0.6 else "happy")
    shake(lt, 0.7, amp=4)
    cam_move(lt, [(0, 540, 760, 1.2), (2.9, 540, 800, 1.3)])
    hud(lambda im, lt=lt: stk(im, 560, "BOATS HIT", 104, C["orange"], lt, 0.3, fg=C["white"], rot=-2))
    hud(lambda im, lt=lt: stk(im, 720, "SOME YOUNG MANTAS", 76, C["white"], lt, 0.8, rot=2))
    return img


def _s8b(t, lt):
    img = vgrad(SW, SH, (150, 230, 240), (60, 170, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW, S(760)], fill=(200, 240, 250))
    wavy_band(d, 760, 10, 200, t * 2, (120, 210, 230), bottom=800)
    draw_buoy(d, 300, 770, 1.6, t)
    bx = 1300 - 560 * ease_out(prog(lt, 0.0, 2.6))     # boat eases in and slows down by the SLOW buoy
    draw_speedboat(d, bx, 760, 1.4, t * (1 - 0.8 * prog(lt, 0.0, 2.6)))
    hero(d, t, 520, 1250, 200, UP, tilt=0.8)
    cam_move(lt, [(0, 600, 900, 1.3), (3.2, 560, 920, 1.4)])
    hud(lambda im, lt=lt: stk(im, 330, "BOAT SPEED LIMITS", 96, C["yellow"], lt, 0.2))
    return img


def _s8c(t, lt):
    img = vgrad(SW, SH, (150, 230, 240), (60, 170, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW, S(620)], fill=(200, 240, 250))
    wavy_band(d, 620, 10, 200, t * 2, (120, 210, 230), bottom=660)
    for i, (x, col) in enumerate(((260, (255, 120, 80)), (520, (90, 170, 240)), (780, (250, 200, 70)))):
        sc = pop(prog(lt, 0.2 + i * 0.25, 0.35))
        if sc > 0.05:
            draw_snorkeler(d, x, 640 + 6 * math.sin(t * 2 + i), 1.0 * sc, t + i, facing=1, suit=col)
    hero(d, t, 540 + 40 * math.sin(lt * 0.9), 1180, 260, UP + 0.1 * math.sin(lt), tilt=0.8)
    cam_move(lt, [(0, 540, 960, 1.15), (2.9, 540, 980, 1.25)])
    hud(lambda im, lt=lt: stk(im, 330, "SMALLER SNORKEL GROUPS", 76, C["white"], lt, 0.3, rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (2.9, _s8b), (6.15, _s8c)])


# ------------------------------------------------------------------ 9 follow (mirrors the hook)
def s9(t, lt):
    img = make_lagoon_bg(); d = ImageDraw.Draw(img)
    draw_caustics(d, t)
    draw_manta(d, 820 + 30 * math.sin(lt), 640, 190, UP + 0.25, flap(t, 0.8), blink(t, 9), tilt=0.75)   # mum-sized friend nearby
    x, y, a = swim(lt + 0.5, 520, 1030, 70, 30, 0.18)
    craft.glow(img, x, y, 260, (200, 250, 250), 70)
    hero(d, t, x, y, 250, a, tilt=0.75)
    draw_bubbles(d, t, seed=5, n=10)
    fg_blur(img, "rock", 760, 1360, 420, 220, col=(30, 96, 110), seed=2)
    cam_move(lt, [(0, 540, 1000, 1.38), (3.2, 540, 1000, 1.25)])
    hud(lambda im, lt=lt: (stk(im, 330, "FOLLOW", 130, C["yellow"], lt, 0.0, rot=-3),
                           stk(im, 500, "FOR DAILY GOOD NEWS", 70, C["white"], lt, 0.4, rot=0)))
    return img


def card_hero(d, lt):
    x = 470 + 40 * math.sin(lt * 1.6)
    draw_manta(d, x, 720 + 20 * math.sin(lt * 2.4), 230, UP + 0.1 * math.sin(lt * 1.6), math.sin(lt * 6.3), 1.0 if lt < 1.2 or lt > 1.32 else 0.1, baby=True, tilt=0.8)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep018/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[1] + 2.75 + 1.25, "pop"), (st[2] + 2.3, "sparkle"), (st[3] + 6.7 + 0.1, "pop"),
           (st[4] + 0.2, "pop"), (st[4] + 2.85 + 0.1, "pop"), (st[5] + 0.1, "pop"), (st[5] + 5.9 + 1.45, "pop"),
           (st[6] + 2.55 + 0.45, "sparkle"), (st[6] + 5.05, "pop"), (st[7] + 2.7, "pop"), (st[8] + 0.4, "tick"),
           (st[8] + 3.1, "pop"), (st[8] + 6.5, "pop")]
    run2("ep018", "maldives_manta_nursery", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(card_hero), seed=18)
