"""Episode 013: Northern paper wasps have face-selective brain cells, like primates (Cell, Nov 23, 2026).
Sources: Cornell Chronicle, EurekAlert (Cornell), Neuroscience News (Wake Forest), Nature World News."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "This tiny wasp brain reads faces.",
    "Meet the northern paper wasp. Its brain has about a million neurons. Our brains have billions of neurons, and we're still bad with names.",
    "These wasps tell each other apart by the unique markings on their faces, almost like name tags.",
    "In spring, sisters start nests together, and faces help them keep track of who's in charge.",
    "Scientists at Cornell placed fine electrodes in female wasps' brains, then showed them pictures and recorded what their neurons did.",
    "In one small region, cells got super excited by front-facing wasp faces, even when a face was placed on a different body.",
    "Side views did nothing. A fly or a bee, face-on? Totally ignored.",
    "That's strikingly similar to the face cells in primate brains, yet it evolved completely separately.",
    "The study is in the journal Cell. Next, the team will compare these wasps with related species that can't recognize faces.",
    "Follow for a little good news every day.",
]

MEADOW = vgrad(SW, SH, (150, 214, 255), (236, 248, 230)).convert("RGBA")
_d = ImageDraw.Draw(MEADOW)
wavy_band(_d, 1200, 26, 420, 0.2, (130, 200, 110))
_d.rectangle([0, S(1260), SW, SH], fill=(120, 190, 100))
for _x in range(40, W, 90):
    E(_d, _x, 1230 + (_x % 3) * 10, 16, 16, (255, 240, 120) if _x % 180 else (255, 160, 190), 4)
LAB = make_lab_bg()
DARK = vgrad(SW, SH, (36, 40, 72), (66, 64, 112)).convert("RGBA")
_d = ImageDraw.Draw(DARK)
for _x in range(0, W, 90):
    _d.line([(S(_x), 0), (S(_x), SH)], fill=(54, 58, 96), width=int(S(2)))
for _y in range(0, H, 90):
    _d.line([(0, S(_y)), (SW, S(_y))], fill=(54, 58, 96), width=int(S(2)))


def hover(t, lt, x, y, amp=14):
    return x + 10 * math.sin(lt * 1.3), y + amp * math.sin(lt * 2.4)


def brain(d, x, y, r, col=(255, 170, 190), spot=None, spot_a=0.0):
    E(d, x, y, r, r * 0.78, col, 6)
    for i in range(5):
        a = i * 1.2
        d.arc([S(x - r * 0.7 + i * r * 0.2), S(y - r * 0.5), S(x - r * 0.3 + i * r * 0.2), S(y)], 200 + i * 10, 330, fill=tint(col, 0.75), width=int(S(5)))
    if spot is not None and spot_a > 0:
        sx, sy = spot
        E(d, x + sx * r, y + sy * r, r * 0.18 * (0.8 + 0.4 * spot_a), r * 0.15 * (0.8 + 0.4 * spot_a), (255, 236, 90), 4)


def screen(d, x, y, w, h):
    d.rounded_rectangle([S(x - w / 2), S(y - h / 2), S(x + w / 2), S(y + h / 2)], radius=S(24), fill=(30, 34, 52), outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(x - w / 2 + 18), S(y - h / 2 + 18), S(x + w / 2 - 18), S(y + h / 2 - 18)], radius=S(14), fill=(236, 244, 250))
    d.rectangle([S(x - 16), S(y + h / 2), S(x + 16), S(y + h / 2 + 70)], fill=(90, 96, 120), outline=INK, width=int(S(5)))


def trace(d, x0, x1, y, lt, excite, seed=0):
    pts = []
    for i in range(90):
        u = i / 89
        x = x0 + (x1 - x0) * u
        base = 6 * math.sin(u * 30 + lt * 9 + seed)
        spike = 0
        k = int(u * 40 + lt * 14)
        if excite > 0 and rnd(seed, k) < 0.5 * excite:
            spike = -90 * excite * (1 if (u * 40 + lt * 14) % 1 < 0.5 else -0.4)
        pts.append((x, y + base + spike))
    LN(d, pts, (90, 255, 150), 6)


def fly_face(d, x, y, r):
    E(d, x, y, r, r * 0.9, (70, 70, 80), 6)
    for sgn in (-1, 1):
        E(d, x + sgn * r * 0.55, y - r * 0.1, r * 0.45, r * 0.55, (200, 50, 50), 5)
    E(d, x, y + r * 0.5, r * 0.15, r * 0.25, (90, 90, 100), 4)


def bee_face(d, x, y, r):
    E(d, x, y, r, r * 0.95, (230, 170, 60), 6)
    for sgn in (-1, 1):
        E(d, x + sgn * r * 0.55, y - r * 0.05, r * 0.3, r * 0.5, (50, 40, 34), 5)
    for sgn in (-1, 1):
        LN(d, [(x + sgn * r * 0.2, y - r * 0.8), (x + sgn * r * 0.5, y - r * 1.4)], INK, 6)


def nest(d, x, y, r):
    d.line([(S(x), S(y - r * 1.1)), (S(x), S(y - r * 1.9))], fill=(110, 90, 70), width=int(S(10)))
    for i in range(-2, 3):
        for j in range(-1, 2):
            hx, hy = x + i * r * 0.36 + (j % 2) * r * 0.18, y + j * r * 0.32
            pts = [(hx + r * 0.19 * math.cos(a), hy + r * 0.19 * math.sin(a)) for a in [k * math.pi / 3 for k in range(6)]]
            poly(d, pts, (210, 200, 180), 4)


def crown(d, x, y, s):
    poly(d, [(x - 40 * s, y), (x - 40 * s, y - 40 * s), (x - 20 * s, y - 15 * s), (x, y - 50 * s), (x + 20 * s, y - 15 * s), (x + 40 * s, y - 40 * s), (x + 40 * s, y)], C["yellow"], 5)


# ------------------------------------------------------------------ scenes
def s0(t, lt):
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    x, y = hover(t, lt, 540, 900)
    glow(img, x, y, 360, col=(255, 240, 170), a=90)
    ex, op = face_at(lt, [(0, "happy"), (1.9, "wow")], t)
    draw_wasp(d, x, y + 120, 4.2, front=True, t=t, open_=op, expr=ex, pattern=0)
    if lt > 1.9:   # recognition sparkle
        p = prog(lt, 1.9, 0.6)
        for i in range(6):
            a = i * math.pi / 3
            E(d, x + math.cos(a) * (360 + 60 * p), y + math.sin(a) * (360 + 60 * p), 14 * (1 - p) + 2, 14 * (1 - p) + 2, C["yellow"], 3)
    cam_move(lt, [(0, 540, 960, 1.15), (3.8, 540, 930, 1.45)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "TINY BRAIN", 120, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "READS FACES", 96, C["white"], scale=pop(prog(lt, 1.5, 0.3)), rot=2)))
    return img


def _s1a(t, lt):
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    x = move(lt, 0.0, 1.4, 1250, 560)
    y = 950 + 30 * math.sin(lt * 2.4)
    draw_wasp(d, x, y, 2.3, facing=-1, t=t, open_=blink(t, 1), pattern=1)
    motes(d, t, seed=3, n=12)
    fg_blur(img, "grass", 0, 1350, 1080, 260, col=(80, 150, 70), seed=4)
    cam_move(lt, [(0, 600, 1000, 1.1), (2.9, 560, 980, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "NORTHERN", 100, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2),
                           sticker(im, 470, 490, "PAPER WASP", 100, C["yellow"], scale=pop(prog(lt, 0.5, 0.3)), rot=2)))
    return img


def _s1b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    s1 = pop(prog(lt, 0.2, 0.4)); s2 = pop(prog(lt, 2.4, 0.4))
    if s1 > 0.05: brain(d, 300, 960, 40 * s1, col=(255, 210, 120))
    if s2 > 0.05: brain(d, 720, 960, 230 * s2)
    text_center(d, 300, 1100, "WASP", 46, fill=C["white"]); text_center(d, 720, 1260, "US", 46, fill=C["white"])
    cam_move(lt, [(0, 520, 980, 1.05), (3.3, 520, 980, 1.15)])
    hud(lambda im, lt=lt: (sticker(im, 300, 330, "~1 MILLION", 70, C["yellow"], scale=pop(prog(lt, 0.4, 0.3)), rot=-3),
                           sticker(im, 600, 520, "BILLIONS", 90, C["pink"], fg=C["white"], scale=pop(prog(lt, 2.5, 0.3)), rot=3)))
    return img


def _s1c(t, lt):   # gag: billions of neurons, still bad with names
    img = vgrad(SW, SH, (255, 236, 210), (250, 214, 180)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_person(d, 520, 1350, 1.9, 0, 1, body=(80, 140, 230), hair=(90, 60, 40))
    d.rounded_rectangle([S(440), S(1000), S(640), S(1100)], radius=S(12), fill=C["white"], outline=(220, 60, 60), width=int(S(6)))
    text_center(d, 540, 1025, "HELLO, I'M", 24, fill=(220, 60, 60))
    text_center(d, 540, 1070, "...?", 40)
    for i in range(3):
        p = (lt * 0.8 + i / 3) % 1
        text_center(d, 650 + 40 * i, 760 - 120 * p, "?", int(70 - 20 * i), fill=INK)
    cam_move(lt, [(0, 540, 980, 1.5), (3.0, 540, 960, 1.65)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "BAD WITH NAMES", 92, C["white"], scale=pop(prog(lt, 0.6, 0.3)), rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.2, _s1b), (6.6, _s1c)])


def s2(t, lt):   # a line-up of individual faces
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    for i in range(4):
        x, y = 170 + i * 240, 960 + 30 * math.sin(lt * 2 + i)
        sc = pop(prog(lt, 0.3 + i * 0.35, 0.35))
        if sc > 0.05:
            draw_wasp(d, x, y, 1.25 * sc, front=True, t=t + i, open_=blink(t, i + 2), pattern=i + 1)
            d.rounded_rectangle([S(x - 70), S(y + 150), S(x + 70), S(y + 210)], radius=S(10), fill=C["white"], outline=INK, width=int(S(4)))
            text_center(d, x, y + 180, "ABCD"[i], 40)
    cam_move(lt, [(0, 600, 1000, 1.25), (6.0, 520, 990, 1.1)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "UNIQUE FACES", 100, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2),
                           sticker(im, 470, 520, "LIKE NAME TAGS", 80, C["white"], scale=pop(prog(lt, 3.6, 0.3)), rot=2)))
    return img


def _s3a(t, lt):
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    d.rectangle([S(0), S(500), S(1080), S(540)], fill=(130, 96, 66), outline=INK, width=int(S(6)))   # branch
    nest(d, 540, 760, 260)
    for i, (x, y) in enumerate([(300, 1000), (520, 1060), (760, 1000)]):
        xx, yy = hover(t, lt + i, x, y, 10)
        draw_wasp(d, xx, yy, 1.0, facing=1 if i < 2 else -1, t=t + i * 0.3, open_=blink(t, i), pattern=i, fly=False)
    cam_move(lt, [(0, 540, 880, 1.1), (3.0, 540, 900, 1.25)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SISTERS' NEST", 100, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def _s3b(t, lt):
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    nest(d, 540, 560, 300)
    x, y = hover(t, lt, 540, 1080, 10)
    draw_wasp(d, x, y, 2.4, front=True, t=t, open_=blink(t, 5), pattern=2)
    cs = move(lt, 0.4, 0.6, 0, 1)
    if cs > 0.02:
        crown(d, x, y - 150 - 60 * (1 - min(1, cs)), 1.8 * max(0.2, cs))
    cam_move(lt, [(0, 540, 930, 1.55), (3.3, 540, 920, 1.75)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "WHO'S IN CHARGE", 92, C["yellow"], scale=pop(prog(lt, 0.6, 0.3)), rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.1, _s3b)])


def _s4a(t, lt):
    img = LAB.copy(); d = ImageDraw.Draw(img)
    screen(d, 720, 860, 420, 320)
    draw_wasp(d, 720, 860, 0.95, front=True, t=t, pattern=3, fly=False)
    x, y = 300, 1000 + 8 * math.sin(lt * 2)
    draw_wasp(d, x, y, 1.4, facing=1, t=t, open_=blink(t, 7), pattern=0, fly=False)
    for i in range(2):   # fine electrode wires (thin, painless-looking)
        LN(d, [(x + 290 * 0.8 * 0.36 + 10, y - 60 - i * 10), (x + 90, y - 260 - i * 30), (x + 160, y - 320 - i * 20)], (200, 200, 210), 3)
    cam_move(lt, [(0, 520, 930, 1.15), (4.3, 500, 940, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "CORNELL LAB", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2),
                           sticker(im, 470, 520, "FINE ELECTRODES", 74, C["teal"], fg=C["white"], scale=pop(prog(lt, 1.8, 0.3)), rot=2)))
    return img


def _s4b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(120), S(760), S(960), S(1160)], radius=S(24), fill=(20, 24, 36), outline=INK, width=int(S(8)))
    trace(d, 160, 920, 960, lt, 0.15, seed=1)
    cam_move(lt, [(0, 540, 960, 1.4), (4.6, 540, 960, 1.55)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "LISTENING IN", 100, C["yellow"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (4.4, _s4b)])


def _s5a(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    screen(d, 540, 620, 420, 330)
    draw_wasp(d, 540, 620, 1.0, front=True, t=t, pattern=1, fly=False)
    ex = ease_out(prog(lt, 0.8, 0.5))
    brain(d, 540, 1080, 170, col=(255, 210, 120), spot=(0.35, -0.2), spot_a=ex * (0.7 + 0.3 * math.sin(lt * 10)))
    d.rounded_rectangle([S(160), S(1230), S(920), S(1400)], radius=S(20), fill=(20, 24, 36), outline=INK, width=int(S(6)))
    trace(d, 190, 890, 1315, lt, ex, seed=2)
    shake(lt, 0.8, amp=5)
    cam_move(lt, [(0, 540, 980, 1.05), (4.3, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SUPER EXCITED!", 100, C["pink"], fg=C["white"], scale=pop(prog(lt, 0.85, 0.3)), rot=-3))
    return img


def _s5b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    screen(d, 540, 620, 420, 330)
    E(d, 540, 700, 120, 50, (90, 160, 90), 5)       # an odd "different body" (a leaf-shaped body)
    draw_wasp(d, 540, 600, 0.6, front=True, t=t, pattern=1, fly=False)
    d.rounded_rectangle([S(160), S(1230), S(920), S(1400)], radius=S(20), fill=(20, 24, 36), outline=INK, width=int(S(6)))
    trace(d, 190, 890, 1315, lt, 0.85, seed=3)
    brain(d, 540, 1080, 170, col=(255, 210, 120), spot=(0.35, -0.2), spot_a=0.7 + 0.3 * math.sin(lt * 10))
    cam_move(lt, [(0, 540, 780, 1.5), (4.3, 540, 820, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "EVEN ON A NEW BODY", 76, C["yellow"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (4.3, _s5b)])


def _s6(kind):
    def f(t, lt):
        img = DARK.copy(); d = ImageDraw.Draw(img)
        screen(d, 540, 760, 520, 420)
        if kind == "side":
            draw_wasp(d, 520, 790, 1.15, facing=1, t=t, pattern=1, fly=False)
        elif kind == "fly":
            fly_face(d, 540, 760, 110)
        else:
            bee_face(d, 540, 780, 110)
        d.rounded_rectangle([S(160), S(1110), S(920), S(1280)], radius=S(20), fill=(20, 24, 36), outline=INK, width=int(S(6)))
        trace(d, 190, 890, 1195, lt, 0.0, seed=4)
        cam_move(lt, [(0, 540, 900, 1.2 if kind != "fly" else 1.45), (2.0, 540, 900, 1.3 if kind != "fly" else 1.55)])
        lab = {"side": "SIDE VIEW: NOTHING", "fly": "FLY: IGNORED", "bee": "BEE: IGNORED"}[kind]
        hud(lambda im, lt=lt: sticker(im, 470, 330, lab, 84, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
        return img
    return f


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6("side")), (2.2, _s6("fly")), (3.9, _s6("bee"))])


def _s7a(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    g = 0.7 + 0.3 * math.sin(lt * 6)
    brain(d, 300, 900, 120, col=(255, 210, 120), spot=(0.3, -0.2), spot_a=g)
    brain(d, 760, 900, 190, spot=(0.4, 0.1), spot_a=g)
    text_center(d, 300, 1080, "WASP", 46, fill=C["white"]); text_center(d, 760, 1140, "PRIMATE", 46, fill=C["white"])
    cam_move(lt, [(0, 540, 940, 1.1), (3.2, 540, 940, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "FACE CELLS", 110, C["yellow"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def _s7b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    p = ease_in_out(prog(lt, 0.1, 1.6))
    LN(d, [(540, 1350), (540, 1150)], (200, 210, 255), 12)
    LN(d, [(540, 1150), (540 - 300 * p, 1150 - 420 * p)], (200, 210, 255), 12)
    LN(d, [(540, 1150), (540 + 300 * p, 1150 - 420 * p)], (200, 210, 255), 12)
    if p > 0.95:
        draw_wasp(d, 240, 640, 1.4, front=True, t=t, pattern=0, fly=False)
        draw_monkey(d, 840, 760, 1.2, t, -1, fur=(150, 110, 80), beard=False)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.8, 540, 980, 1.12)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "EVOLVED SEPARATELY", 76, C["teal"], fg=C["white"], scale=pop(prog(lt, 1.6, 0.3)), rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.2, _s7b)])


def _s8a(t, lt):
    img = LAB.copy(); d = ImageDraw.Draw(img)
    cp = ease_out(prog(lt, 0.2, 0.6))
    if cp > 0.02:
        lay = Image.new("RGBA", (S(560), S(720)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(16), S(22), S(556), S(716)], radius=S(24), fill=INK)
        ld.rounded_rectangle([0, 0, S(540), S(694)], radius=S(24), fill=C["white"], outline=INK, width=S(8))
        text_center(ld, 270, 100, "CELL", 90)
        for y in range(220, 660, 50):
            ld.line([(S(60), S(y)), (S(480 if y % 100 else 360), S(y))], fill=(200, 200, 210), width=S(8))
        paste_scaled(img, lay, 540, 960 + 90 * (1 - cp) + 10 * math.sin(lt * 1.8), 0.9 + 0.1 * cp, rot=-3 + math.sin(lt), alpha=cp)
    cam_move(lt, [(0, 540, 960, 1.1), (3.9, 540, 960, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "THE STUDY", 110, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-2))
    return img


def _s8b(t, lt):
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    x1, y1 = hover(t, lt, 330, 960); x2, y2 = hover(t, lt + 1.5, 760, 980)
    draw_wasp(d, x1, y1, 1.7, front=True, t=t, open_=blink(t, 1), pattern=0)
    draw_wasp(d, x2, y2, 1.7, front=True, t=t + 0.5, open_=blink(t, 2), pattern=2, expr="sleepy")
    text_center(d, 540, 920, "VS", 80, fill=C["white"], stroke=6, stroke_fill=INK)
    text_center(d, x2 + 150, y2 - 300, "?", 110, fill=INK)
    cam_move(lt, [(0, 540, 980, 1.25), (4.8, 540, 980, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "NEXT: COMPARE", 100, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b)])


def s9(t, lt):   # mirrors the hook
    img = MEADOW.copy(); d = ImageDraw.Draw(img)
    x, y = hover(t, lt, 540, 900)
    glow(img, x, y, 360, col=(255, 240, 170), a=90)
    draw_wasp(d, x, y + 120, 4.2, front=True, t=t, open_=blink(t, 4), expr="joy" if lt > 0.8 else "happy", pattern=0)
    cam_move(lt, [(0, 540, 960, 1.15), (3.0, 540, 940, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep013/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (1.95, "sparkle"), (st[1] + 9.1, "boing"), (st[3] + 3.1 + 0.5, "pop"), (st[5] + 0.85, "sparkle"),
           (st[7] + 3.2 + 1.7, "pop"), (st[8] + 0.2, "pop")]
    run2("ep013", "paper_wasps_face_cells", LINES, SCENES, sfx=SFX, seed=13)
