"""Episode 021: Wild kiwi are back in the hills around Wellington after ~150 years (Capital Kiwi Project).
Sources: Mongabay (Nov 24, 2026), Bored Panda via Yahoo (Nov 23, 2026), Fix The News (Nov 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_kiwi import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Wellington lost its wild kiwi 150 years ago.",
    "Now they're back, roaming free in the hills around New Zealand's capital city.",
    "The big threat is stoats, brought in back in the late 1800s to control rabbits. Without control, almost no kiwi chicks survive.",
    "So the Capital Kiwi Project, with local Maori and landowners, set about 5,300 traps across 24,000 hectares.",
    "In 2022, the first 11 kiwi were released, welcomed at a local school.",
    "More than 250 kiwi have been released since.",
    "Now over 90 percent of chicks survive, and the first wild-hatched chicks were found in 2023.",
    "Today there are more than 300 kiwi. As project founder Paul Ward puts it, they are not behind zoo glass or a sanctuary fence.",
    "Next job: keeping them safe from dogs and traffic. Drive slowly. These speed bumps have beaks.",
    "Follow for a little good news every day.",
]

GREEN = (90, 210, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
SEPIA = vgrad(SW, SH, (246, 226, 190), (222, 196, 150)).convert("RGBA")


def stk(im, cy, s, size, bg, fg=C["ink"], sc=1.0, rot=0, cx=465, maxw=720):
    """sticker that always fits inside the safe box (shrinks the type if the text is wide)."""
    while text_w(s, size) + 88 > maxw and size > 30:
        size -= 2
    sticker(im, cx, cy, s, size, bg, fg=fg, scale=sc, rot=rot)


def faded(img, fn, alpha):
    """draw fn(d) on its own layer and composite it at `alpha` (a see-through 'ghost' of what used to be here)."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    fn(ImageDraw.Draw(lay))
    a = lay.getchannel("A").point(lambda v: int(v * alpha))
    lay.putalpha(a)
    img.alpha_composite(lay)


def ghost_kiwi(d, x, y, s, a):
    """a faded dashed outline of a kiwi: the ones that used to be here."""
    k = 100 * s
    col = tuple(int(c * (1 - a) + 236 * a) for c in (110, 150, 110))
    for i in range(18):
        u0, u1 = i / 18 * 2 * math.pi, (i + 0.55) / 18 * 2 * math.pi
        d.arc([S(x - 0.5 * k), S(y - 0.95 * k), S(x + 0.5 * k), S(y - 0.15 * k)], math.degrees(u0), math.degrees(u1), fill=col, width=int(S(7)))
    LN(d, [(x + 0.5 * k, y - 0.7 * k), (x + 0.95 * k, y - 0.45 * k)], col, 7)


# ---------------------------------------------------------------- 0 hook: gone 150 years
def _s0a(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    x = 420 + 40 * lt
    faded(img, lambda dd, x=x, lt=lt: draw_kiwi(dd, x, hill_y(x) + 10, 2.0, 1, lt * 6, walk=0.6, open_=1.0), 0.42 - 0.12 * prog(lt, 1.2, 1.3))
    motes(d, t, seed=5, n=10, area=(0, 400, 1080, 1300))
    fg_blur(img, "grass", -40, 1470, 420, 200, col=(50, 110, 60), seed=2)
    cam_move(lt, [(0, 540, 1080, 1.25), (2.6, 540, 1100, 1.4)])
    hud(lambda im, lt=lt: stk(im, 330, "GONE 150 YEARS", 108, C["orange"], fg=C["white"], sc=1.0 + 0.03 * math.sin(lt * 4), rot=-3))
    return img


def _s0b(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    draw_signpost(d, 400, hill_y(400) + 20, "WELLINGTON", 40)
    for i in range(3):   # empty burrow holes in the hillside
        bx = 560 + i * 170
        E(d, bx, hill_y(bx) + 60, 46, 26, (50, 90, 56), 4)
    faded(img, lambda dd, lt=lt: draw_kiwi(dd, 720, hill_y(720) + 30, 1.3, 1, 0, walk=0, peck=0.4), 0.3 * (1 - ease_in_out(prog(lt, 0.2, 1.6))))
    motes(d, t, seed=6, n=10, area=(0, 400, 1080, 1300))
    cam_move(lt, [(0, 520, 1260, 1.55), (2.2, 560, 1250, 1.7)])
    hud(lambda im: stk(im, 330, "GONE 150 YEARS", 108, C["orange"], fg=C["white"], rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.5, _s0b)])


# ---------------------------------------------------------------- 1 they're back
def _s1a(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    x = move(lt, 0.15, 1.6, -120, 470, antic=0.0)
    ph = lt * 7
    walk = 1.0 if lt < 1.75 else 0.3
    glow(img, 520, 1120, 260, col=(255, 236, 170), a=60)
    draw_kiwi(d, x, hill_y(x), 2.0, 1, ph, walk=walk, open_=blink(t, 3), peck=0.35 * max(0, math.sin(lt * 2.5)) if lt > 1.8 else 0)
    motes(d, t, seed=7, n=12, area=(0, 300, 1080, 1200), col=(255, 240, 180))
    fg_blur(img, "grass", 700, 1460, 420, 220, col=(20, 50, 36), seed=3)
    cam_move(lt, [(0, 540, 1050, 1.1), (2.6, 520, 1080, 1.2)])
    hud(lambda im, lt=lt: stk(im, 330, "THEY'RE BACK!", 116, GREEN, fg=C["white"], sc=pop(prog(lt, 1.6, 0.3)), rot=-3))
    return img


def _s1b(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    expr, op = face_at(lt, [(0, "happy"), (1.0, "joy")], t=t, seed=4)
    draw_kiwi(d, 500, hill_y(500), 2.4, 1, lt * 3, walk=0.2, open_=op, expr=expr)
    for i in range(3):   # little pops of 'home' sparkle around it
        a = lt * 1.2 + i * 2.1
        E(d, 500 + math.cos(a) * 260, 1080 + math.sin(a) * 90, 8, 8, (255, 236, 160), 0)
    cam_move(lt, [(0, 520, 1180, 1.75), (2.4, 540, 1170, 1.9)])
    hud(lambda im: stk(im, 330, "THEY'RE BACK!", 116, GREEN, fg=C["white"], rot=-3))
    hud(lambda im, lt=lt: stk(im, 510, "NEW ZEALAND'S CAPITAL", 64, C["white"], sc=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.6, _s1b)])


# ---------------------------------------------------------------- 2 the threat: stoats
def _s2a(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    x = 260 + 80 * lt
    draw_stoat(d, x, hill_y(x) + 60, 2.2, 1, lt * 6, sneak=1.0)
    fg_blur(img, "grass", -60, 1400, 1200, 220, col=(50, 110, 60), seed=4)
    motes(d, t, seed=8, n=8, area=(0, 300, 1080, 1100))
    cam_move(lt, [(0, 420, 1200, 1.5), (3.9, 560, 1200, 1.6)])
    hud(lambda im, lt=lt: stk(im, 330, "STOATS", 130, (150, 150, 165), fg=C["white"], sc=pop(prog(lt, 0.3, 0.3)), rot=-3))
    return img


def _rabbit(d, x, y, s):
    k = 100 * s
    E(d, x, y - 0.3 * k, 0.32 * k, 0.24 * k, (200, 180, 160), 5)
    E(d, x + 0.28 * k, y - 0.5 * k, 0.16 * k, 0.14 * k, (200, 180, 160), 5)
    for dx in (0.2, 0.32):
        E(d, x + dx * k, y - 0.82 * k, 0.05 * k, 0.2 * k, (200, 180, 160), 4)
    E(d, x + 0.34 * k, y - 0.52 * k, 0.025 * k, 0.025 * k, INK, 0)


def _s2b(t, lt):
    img = SEPIA.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(150), S(760), S(930), S(1230)], radius=S(30), fill=(252, 240, 214), outline=INK, width=int(S(8)))
    rx = 300 + 120 * math.sin(lt * 1.4)
    _rabbit(d, rx, 1080 + 30 * abs(math.sin(lt * 5)), 1.4)
    p = ease_out(prog(lt, 0.4, 0.9))
    draw_stoat(d, 580 + 140 * p, 1130, 1.3, 1, lt * 5, sneak=0.6)
    LN(d, [(450, 900), (640, 900)], (200, 120, 80), 8)
    poly(d, [(640, 880), (680, 900), (640, 920)], (200, 120, 80), 3)
    text_center(d, 540, 840, "TO CONTROL RABBITS", 44, fill=(120, 80, 50))
    cam_move(lt, [(0, 540, 1000, 1.15), (2.8, 540, 1000, 1.25)])
    hud(lambda im, lt=lt: stk(im, 330, "LATE 1800s", 120, C["yellow"], sc=pop(prog(lt, 0.1, 0.3)), rot=2))
    return img


def _s2c(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    E(d, 540, 1300, 300, 90, (50, 36, 30), 6)    # burrow mouth
    wob = 0.4 * math.sin(lt * 6) * (1 if lt > 0.6 else 0)
    draw_egg_kiwi(d, 540, 1330, 2.2, crack=0.0, wob=wob)
    expr, op = face_at(lt, [(0, "happy"), (0.9, "wow")], t=t, seed=5)
    draw_kiwi(d, 330, 1350, 1.5, 1, 0, walk=0, open_=op, expr=expr, chick=True)
    cam_move(lt, [(0, 520, 1160, 1.6), (3.0, 520, 1160, 1.8)])
    hud(lambda im, lt=lt: stk(im, 330, "CHICKS AT RISK", 104, C["pink"], fg=C["white"], sc=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.9, _s2b), (6.5, _s2c)])


# ---------------------------------------------------------------- 3 the fix: Capital Kiwi Project + traps
def _s3a(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    looks = [((255, 140, 80), (50, 36, 30)), ((90, 170, 220), (120, 80, 40)), ((120, 200, 120), (30, 30, 30))]
    for i, (body, hair) in enumerate(looks):
        x = 330 + i * 210
        up = 0.6 * max(0, math.sin(lt * 3 + i)) if lt > 0.8 + i * 0.3 else 0
        draw_person(d, x, hill_y(x) + 30, 1.7, 0, 1 if i < 1 else -1, body=body, hair=hair, arms_up=up)
    cam_move(lt, [(0, 540, 1120, 1.25), (3.4, 540, 1100, 1.15)])
    hud(lambda im, lt=lt: stk(im, 330, "CAPITAL KIWI PROJECT", 84, GREEN, fg=C["white"], sc=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "+ MAORI & LANDOWNERS", 60, C["white"], sc=pop(prog(lt, 1.2, 0.3)), rot=2))
    return img


def _s3b(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    y = 1280 + 50 * (1 - ease_out(prog(lt, 0.0, 0.6)))
    draw_trap_box(d, 560, y, 2.6)
    motes(d, t, seed=9, n=10, area=(0, 600, 1080, 1300))
    fg_blur(img, "grass", -40, 1330, 1160, 220, col=(60, 120, 70), seed=5)
    n = int(5300 * ease_in_out(prog(lt, 0.4, 2.2)))
    cam_move(lt, [(0, 560, 1140, 1.8), (3.3, 560, 1140, 1.95)])
    hud(lambda im, n=n, lt=lt: stk(im, 330, f"{n:,} TRAPS" if n < 5300 else "~5,300 TRAPS", 116, C["yellow"], sc=pop(prog(lt, 0.15, 0.3)), rot=-2))
    return img


def _s3c(t, lt):
    img = Image.new("RGBA", (SW, SH), (110, 186, 110, 255)); d = ImageDraw.Draw(img)
    # top-down map of hills: contour blobs, a harbour edge, and trap dots spreading out
    poly(d, [(0, 1500), (260, 1420), (420, 1560), (640, 1480), (1080, 1560), (1080, 1920), (0, 1920)], (110, 180, 230), 0)
    for i in range(7):
        E(d, 160 + (i * 173) % 900, 640 + (i * 251) % 700, 150, 110, (96, 170, 100), 0)
        E(d, 160 + (i * 173) % 900, 640 + (i * 251) % 700, 90, 60, (84, 156, 92), 0)
    for i in range(200):
        dx, dy = 120 + rnd(61, i) * 840, 520 + rnd(62, i) * 860
        sc = pop(clamp((lt - 0.1 - i * 0.008) / 0.25))
        if sc > 0.05:
            d.rectangle([S(dx - 7 * sc), S(dy - 4 * sc), S(dx + 7 * sc), S(dy + 4 * sc)], fill=(196, 150, 98), outline=INK, width=int(S(2)))
    d.rectangle([S(110), S(500), S(970), S(1400)], outline=C["white"], width=int(S(6)))
    cam_move(lt, [(0, 540, 960, 1.05), (3.0, 540, 960, 1.12)])
    hud(lambda im, lt=lt: stk(im, 330, "24,000 HECTARES", 104, C["white"], sc=pop(prog(lt, 0.2, 0.3)), rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.6, _s3b), (6.9, _s3c)])


# ---------------------------------------------------------------- 4 2022: first 11 released, welcomed at a school
def _s4a(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    bx = 420
    lid = ease_out(prog(lt, 0.4, 0.5))
    d.rounded_rectangle([S(bx - 150), S(1150), S(bx + 150), S(1320)], radius=S(18), fill=(214, 178, 128), outline=INK, width=int(S(7)))
    poly(d, [(bx + 150, 1150), (bx + 150 + 120 * lid, 1150 - 60 * lid), (bx + 150 + 120 * lid, 1320 - 60 * lid), (bx + 150, 1320)], (190, 150, 100), 6)
    if lt > 0.7:
        x = move(lt, 0.8, 1.4, bx, 700, antic=0.1)
        draw_kiwi(d, x, 1318, 1.5, 1, lt * 7, walk=1.0 if lt < 2.3 else 0.2, open_=blink(t, 6))
    cam_move(lt, [(0, 520, 1150, 1.5), (2.8, 560, 1140, 1.6)])
    hud(lambda im, lt=lt: stk(im, 330, "2022: FIRST 11 KIWI", 92, C["yellow"], sc=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def _school(d, x, base):
    d.rectangle([S(x - 260), S(base - 260), S(x + 260), S(base)], fill=(240, 200, 150), outline=INK, width=int(S(7)))
    poly(d, [(x - 290, base - 260), (x, base - 400), (x + 290, base - 260)], (220, 90, 80), 7)
    for i in range(4):
        d.rectangle([S(x - 220 + i * 120), S(base - 210), S(x - 150 + i * 120), S(base - 140)], fill=(190, 230, 255), outline=INK, width=int(S(5)))
    d.rectangle([S(x - 40), S(base - 110), S(x + 40), S(base)], fill=(140, 90, 60), outline=INK, width=int(S(5)))
    LN(d, [(x + 200, base - 260), (x + 200, base - 360)], INK, 6)
    poly(d, [(x + 200, base - 360), (x + 260, base - 345), (x + 200, base - 330)], (255, 206, 60), 4)


def _s4b(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    _school(d, 540, 1150)
    kids = [((255, 120, 80), (60, 40, 30)), ((80, 160, 255), (30, 30, 30)), ((255, 200, 60), (120, 70, 40)), ((150, 110, 240), (40, 30, 20))]
    for i, (body, hair) in enumerate(kids):
        x = 210 + i * 220
        up = 0.4 + 0.6 * max(0, math.sin(lt * 4 + i * 1.3))
        draw_person(d, x, 1330 + (i % 2) * 20, 1.25, 0, 1 if x < 540 else -1, body=body, hair=hair, arms_up=up)
    draw_kiwi(d, 560, 1420, 1.1, 1, lt * 6, walk=0.5, open_=blink(t, 7), expr="joy" if lt > 1.2 else "happy")
    cam_move(lt, [(0, 540, 1100, 1.1), (3.0, 540, 1120, 1.2)])
    hud(lambda im, lt=lt: stk(im, 330, "WELCOMED AT SCHOOL", 92, C["white"], sc=pop(prog(lt, 0.1, 0.3)), rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.2, _s4b)])


# ---------------------------------------------------------------- 5 250+ released since
def s5(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    n = int(11 + (250 - 11) * ease_in_out(prog(lt, 0.2, 2.6)))
    k = int(3 + 25 * ease_in_out(prog(lt, 0.2, 2.6)))
    spots = []
    for i in range(k):
        x = 80 + rnd(71, i) * 920; y = 1140 + rnd(72, i) * 380
        spots.append((y, x, i))
    for y, x, i in sorted(spots):
        sc = pop(clamp((lt - 0.2 - i * 0.09) / 0.3))
        if sc > 0.05:
            draw_kiwi(d, x, y, (0.45 + 0.3 * (y - 1140) / 380) * sc, 1 if i % 2 else -1, lt * 5 + i, walk=0.4, open_=blink(t, i))
    cam_move(lt, [(0, 540, 1250, 1.25), (4.0, 540, 1220, 1.05)])
    hud(lambda im, n=n, lt=lt: stk(im, 330, f"{n}+ RELEASED" if n >= 250 else f"{n} RELEASED", 112, GREEN, fg=C["white"], sc=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


# ---------------------------------------------------------------- 6 90% chick survival, first wild chicks 2023
def _s6a(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    E(d, 540, 1360, 320, 90, (50, 36, 30), 6)
    crack = ease_in_out(prog(lt, 0.3, 1.0))
    hatched = lt > 1.6
    if not hatched:
        draw_egg_kiwi(d, 540, 1390, 2.3, crack=crack, wob=0.5 * math.sin(lt * 9) * prog(lt, 0.3, 0.6))
    else:
        u = lt - 1.6
        # shell halves fall away, chick pops up with squash
        draw_egg_kiwi(d, 380 - 30 * ease_out(u * 2), 1400, 1.0, crack=0, wob=-1)
        sq = squash(u, 0.0, amt=0.2)
        y = 1390 - 60 * math.sin(math.pi * clamp(u / 0.4)) if u < 0.4 else 1390
        expr, op = face_at(u, [(0, "wow"), (0.8, "joy")], t=t, seed=8)
        draw_kiwi(d, 560, y, 1.5 * (1 + sq * 0.3), 1, lt * 3, walk=0.2, open_=op, expr=expr, chick=True)
    cam_move(lt, [(0, 540, 1250, 1.7), (3.3, 540, 1240, 1.85)])
    hud(lambda im, lt=lt: stk(im, 330, "OVER 90% OF CHICKS", 92, GREEN, fg=C["white"], sc=pop(prog(lt, 0.4, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "SURVIVE", 100, C["white"], sc=pop(prog(lt, 1.7, 0.3)), rot=2))
    return img


def _s6b(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    E(d, 760, hill_y(760) + 50, 110, 60, (50, 90, 56), 5)
    draw_kiwi(d, 420, hill_y(420) + 10, 1.8, 1, lt * 5, walk=0.4, open_=blink(t, 9), peck=0.4 * max(0, math.sin(lt * 2)))
    for i in range(2):
        cx = move(lt, 0.4 + i * 0.4, 1.2, 760, 600 - i * 120, antic=0.0)
        draw_kiwi(d, cx, hill_y(cx) + 40, 0.9, -1, lt * 8 + i, walk=0.8 if lt < 1.8 + i * 0.4 else 0.2, open_=blink(t, 10 + i), chick=True)
    motes(d, t, seed=11, n=10, area=(0, 500, 1080, 1300))
    cam_move(lt, [(0, 600, 1180, 1.35), (3.3, 580, 1180, 1.45)])
    hud(lambda im, lt=lt: stk(im, 330, "FIRST WILD CHICKS", 96, C["yellow"], sc=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "2023", 100, C["white"], sc=pop(prog(lt, 0.7, 0.3)), rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.4, _s6b)])


# ---------------------------------------------------------------- 7 300+ today, living free
def _s7a(t, lt):
    img = make_nz_hills(base=1260); d = ImageDraw.Draw(img)
    n = int(250 + 50 * ease_out(prog(lt, 0.2, 1.4)))
    spots = [(1160 + rnd(82, i) * 380, 60 + rnd(81, i) * 960, i) for i in range(30)]
    for y, x, i in sorted(spots):
        draw_kiwi(d, x + 10 * math.sin(lt + i), y, 0.4 + 0.35 * (y - 1160) / 380, 1 if i % 2 else -1, lt * 5 + i, walk=0.4, open_=blink(t, i + 20),
                  peck=0.4 * max(0, math.sin(lt * 1.5 + i)))
    cam_move(lt, [(0, 540, 1100, 1.0), (3.6, 540, 1120, 1.1)])
    hud(lambda im, n=n, lt=lt: stk(im, 330, f"{n}+ KIWI TODAY" if n >= 300 else f"{n} KIWI", 112, GREEN, fg=C["white"], sc=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def _s7b(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    # an open gate on the hill: no fence, no glass, just open country
    gx = 700
    gb = hill_y(gx) + 20
    for px in (gx - 170, gx + 170):
        d.rectangle([S(px - 14), S(gb - 230), S(px + 14), S(gb + 10)], fill=(150, 110, 70), outline=INK, width=int(S(5)))
    sw = ease_out(prog(lt, 0.2, 1.0))            # gate swings open toward the viewer (width foreshortens)
    gw = 320 * (1 - 0.75 * sw)
    x0 = gx - 156
    top, bot = gb - 200, gb - 30
    drop = 30 * sw
    pts = [(x0, top), (x0 + gw, top + drop), (x0 + gw, bot + drop), (x0, bot)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        LN(d, [(ax, ay), (bx, by)], (196, 150, 98), 16)
    LN(d, [(x0, (top + bot) / 2), (x0 + gw, (top + bot) / 2 + drop)], (196, 150, 98), 12)
    LN(d, [(x0, bot), (x0 + gw, top + drop)], (196, 150, 98), 12)
    x = move(lt, 0.8, 3.0, 1000, 380, antic=0.0, over=False)
    draw_kiwi(d, x, hill_y(x) + 30, 1.7, -1, lt * 7, walk=0.9, open_=blink(t, 12))
    cp = ease_out(prog(lt, 0.9, 0.6))
    if cp > 0.02:
        lay = Image.new("RGBA", (S(860), S(380)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(14), S(18), S(856), S(376)], radius=S(26), fill=INK)
        ld.rounded_rectangle([0, 0, S(840), S(356)], radius=S(26), fill=C["white"], outline=INK, width=S(7))
        for kq, line in enumerate(["“Not behind zoo glass", "or a sanctuary fence.”"]):
            text_center(ld, 420, 90 + kq * 84, line, 54, path=FONT_XB)
        text_center(ld, 420, 290, "- Paul Ward, Capital Kiwi Project", 30, fill=(110, 110, 130), path=FONT_XB)
        paste_scaled(img, lay, 480, 720 + 60 * (1 - cp), 0.92 + 0.08 * cp, rot=-1.5, alpha=cp)
    cam_move(lt, [(0, 560, 1050, 1.08), (6.0, 560, 1040, 1.15)])
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.7, _s7b)])


# ---------------------------------------------------------------- 8 humor: speed bumps with beaks
ROAD_Y = 1330


def _night_road(d):
    d.rectangle([0, S(ROAD_Y - 90), SW, S(ROAD_Y + 140)], fill=(70, 72, 88))
    for i in range(6):
        x = 40 + i * 200
        d.rectangle([S(x), S(ROAD_Y + 20), S(x + 110), S(ROAD_Y + 34)], fill=(240, 220, 120))


def _s8a(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    _night_road(d)
    draw_kiwi(d, 640, ROAD_Y - 110, 1.4, 1, lt * 3, walk=0.2, open_=blink(t, 13), expr="wow" if lt > 1.0 else "happy")
    # a dog on a lead (held by a walker) on the left, a car's lights on the right
    draw_person(d, 260, ROAD_Y - 100, 1.5, lt * 4, 1, body=(90, 160, 230), arms_up=0.0)
    dx = 390 + 10 * math.sin(lt * 5)
    E(d, dx, ROAD_Y - 140, 60, 34, (200, 150, 90), 5); E(d, dx + 55, ROAD_Y - 170, 26, 24, (200, 150, 90), 5)
    LN(d, [(dx - 50, ROAD_Y - 140), (dx - 80, ROAD_Y - 170)], (200, 150, 90), 10)
    LN(d, [(295, ROAD_Y - 225), (dx + 40, ROAD_Y - 160)], (255, 110, 150), 4)
    glow(img, 990, ROAD_Y - 60, 120, col=(255, 240, 180), a=120)
    draw_side_car(d, 1050, ROAD_Y + 10, 300, col=(80, 160, 255))
    cam_move(lt, [(0, 540, 1180, 1.25), (3.0, 540, 1180, 1.35)])
    hud(lambda im, lt=lt: stk(im, 330, "DOGS & TRAFFIC", 112, C["orange"], fg=C["white"], sc=pop(prog(lt, 0.4, 0.3)), rot=-2))
    return img


def _s8b(t, lt):
    img = make_nz_hills(night=True); d = ImageDraw.Draw(img)
    _night_road(d)
    draw_kiwi_sign(d, 330, ROAD_Y - 90, 1.0, t)
    # car eases in from the right and stops well back (ease-out = slowing down), kiwi waddles across the lane
    cx = 1320 - 360 * ease_out(prog(lt, 0.0, 2.4))
    glow(img, cx - 160, ROAD_Y - 10, 110, col=(255, 240, 180), a=110)
    draw_side_car(d, cx, ROAD_Y + 60, 320, col=(80, 160, 255))
    kp = ease_in_out(prog(lt, 0.6, 2.8))
    ky = ROAD_Y - 40 + 150 * kp          # crossing toward the camera, across the lane
    kx = 520
    if lt < 3.4:
        expr, op = "happy", blink(t, 14)
        ph, walk = lt * 7, 1.0
    else:
        expr, op = face_at(lt, [(0, "happy"), (3.6, "joy")], t=t, seed=14)
        ph, walk = 0, 0.0
    sq = squash(lt, 3.5, amt=0.12)
    draw_kiwi(d, kx, ky, (1.25 + 0.3 * kp) * (1 - sq * 0.5), 1, ph, walk=walk, open_=op, expr=expr)
    cam_move(lt, [(0, 560, 1280, 1.5), (3.2, 560, 1300, 1.6), (4.6, 500, 1300, 1.65)])
    hud(lambda im, lt=lt: stk(im, 330, "KIWI CROSSING", 112, C["yellow"], sc=pop(prog(lt, 0.15, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 540, "SPEED BUMPS WITH BEAKS", 66, C["white"], sc=pop(prog(lt, 3.75, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.3, _s8b)])


# ---------------------------------------------------------------- 9 follow: mirrors the hook, now full of kiwi
def s9(t, lt):
    img = make_nz_hills(); d = ImageDraw.Draw(img)
    x = 420 + 40 * lt
    draw_kiwi(d, x, hill_y(x) + 10, 2.0, 1, lt * 6, walk=0.6, open_=blink(t, 1))
    draw_kiwi(d, x - 230, hill_y(x - 230) + 30, 0.9, 1, lt * 8, walk=0.8, open_=blink(t, 2), chick=True)
    motes(d, t, seed=5, n=10, area=(0, 400, 1080, 1300))
    fg_blur(img, "grass", -40, 1470, 420, 200, col=(50, 110, 60), seed=2)
    cam_move(lt, [(0, 540, 1080, 1.25), (3.1, 540, 1090, 1.3)])
    hud(lambda im, lt=lt: (stk(im, 330, "FOLLOW", 130, C["yellow"], sc=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           stk(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], sc=pop(prog(lt, 0.4, 0.35)))))
    return img


def card_hero(d, lt):
    x = 300 + 120 * lt
    draw_kiwi(d, x, 880, 1.6, 1, lt * 7, walk=0.8, open_=1.0, expr="joy" if lt > 1.2 else "happy")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep021/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[1] + 1.75, "sparkle"), (st[2] + 0.45, "pop"), (st[2] + 4.0, "pop"), (st[3] + 0.2, "pop"),
           (st[3] + 3.75, "pop"), (st[3] + 7.1, "pop"), (st[4] + 0.2, "pop"), (st[4] + 3.3, "pop"), (st[5] + 0.2, "pop"),
           (st[6] + 1.7, "sparkle"), (st[6] + 3.6, "pop"), (st[7] + 0.2, "pop"), (st[7] + 4.6, "pop"), (st[8] + 0.5, "pop"),
           (st[8] + 7.55, "boing")]
    run2("ep021", "kiwi_return_wellington", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(card_hero), seed=21)
