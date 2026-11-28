"""Episode 012: Simple rope bridges help Costa Rica's sloths cross gaps in the forest (AP, Nov 24, 2026).
Sources: AP (Ivan Valencia, via News4JAX), The Sloth Conservation Foundation (bridge design and threats)."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Sloths can't jump. How do they cross roads?",
    "In Costa Rica, roads and buildings keep cutting forests into smaller pieces, and sloths are creatures of habit that stick to the same routes.",
    "For an animal that can't jump, even a gap of two or three meters between treetops can block a sloth's daily route.",
    "So sloths climb down to the ground, where dogs, cars and power lines can hurt them.",
    "Zoologist Rebecca Cliffe and the Sloth Conservation Foundation came up with a simple fix: a single rope, strung between two trees.",
    "They've strung about 410 rope bridges on the Caribbean coast, around Puerto Viejo, even behind beach hotels.",
    "And cameras at some bridges have recorded more than 22,000 wildlife crossings.",
    "Other animals use them too. Luckily, nobody's ever been caught speeding.",
    "Next, the team is planting more trees, including shade trees, so one day the forest can grow back together by itself.",
    "Follow for a little good news every day.",
]

LEAF = (70, 160, 80); LEAF2 = (50, 130, 70)


def canopy_set(road=True, seed=2):
    img = vgrad(SW, SH, (130, 210, 250), (220, 246, 240)).convert("RGBA")
    d = ImageDraw.Draw(img)
    wavy_band(d, 1150, 30, 520, 0.4, (110, 190, 120))
    d.rectangle([0, S(1250), SW, SH], fill=(110, 190, 110))
    if road:
        d.rectangle([0, S(1300), SW, S(1460)], fill=(96, 100, 112))
        for x in range(0, W, 170):
            d.rectangle([S(x + 40), S(1374), S(x + 120), S(1386)], fill=C["white"])
    for x0, x1 in ((-80, 360), (720, 1160)):        # two tree crowns with a gap between them
        cx = (x0 + x1) / 2
        d.rectangle([S(cx - 30), S(700), S(cx + 30), S(1310)], fill=(120, 84, 54), outline=INK, width=int(S(6)))
        r = random.Random(seed + x0)
        for i in range(7):
            E(d, cx + r.uniform(-170, 170), 560 + r.uniform(-120, 120), r.uniform(110, 160), r.uniform(80, 120), LEAF if i % 2 else LEAF2, 6)
    return img


CANOPY = canopy_set()
BRANCH_Y = 700


def branch(d, x0, x1, y):
    thick(d, [(x0, y), (x1, y + 6)], (120, 84, 54), 22, 6)


def car(d, x, y, col=(255, 92, 92), facing=1):
    draw_side_car(d, x, y, 220, col)


def s0(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y)
    for i, (sp, col) in enumerate(((260, (255, 196, 60)), (-330, (80, 160, 255)))):
        x = (200 + lt * sp + i * 500) % (W + 600) - 300
        car(d, x, 1395 + i * 40 - 20, col)
    reach = 0.25 * math.sin(lt * 1.2)
    ex, op = face_at(lt, [(0, "happy"), (2.2, "wow")], t)
    draw_sloth(d, 300, BRANCH_Y + 4, 1.05, reach=reach, open_=op, expr=ex, look=(1 if lt < 2.2 else 0, 0.5 if lt < 2.2 else 0))
    LN(d, [(430, 640), (700, 640)], C["white"], 6)
    text_center(d, 565, 600, "?", 90, fill=C["white"], stroke=4, stroke_fill=INK)
    fg_blur(img, "leaves", -80, 1450, 420, 240, col=(40, 100, 50), seed=2)
    cam_move(lt, [(0, 470, 900, 1.35), (4.0, 420, 860, 1.6)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "CAN'T JUMP", 118, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "HOW DO THEY CROSS?", 70, C["white"], scale=pop(prog(lt, 1.6, 0.35)), rot=2)))
    return img


# --- line 1: forests chopped up + habit routes
def _map(t, lt, chop):
    img = vgrad(SW, SH, (120, 190, 110), (100, 170, 96)).convert("RGBA"); d = ImageDraw.Draw(img)
    r = random.Random(4)
    for i in range(36):
        x, y = 80 + (i % 6) * 180 + r.uniform(-20, 20), 420 + (i // 6) * 190 + r.uniform(-20, 20)
        E(d, x, y, 95, 85, LEAF if i % 3 else LEAF2, 5)
    roads = [((0, 700), (1080, 760)), ((380, 300), (430, 1600)), ((0, 1180), (1080, 1120)), ((760, 300), (720, 1600))]
    for k, (a, b) in enumerate(roads):
        p = ease_in_out(prog(chop, k * 0.6, 1.0))
        if p > 0:
            LN(d, [a, (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)], (96, 100, 112), 70)
    for k, (x, y) in enumerate([(220, 900), (560, 520), (900, 960), (580, 1360)]):
        sc = pop(prog(chop, 1.0 + k * 0.4, 0.3))
        if sc > 0.05:
            d.rectangle([S(x - 60 * sc), S(y - 50 * sc), S(x + 60 * sc), S(y + 50 * sc)], fill=(236, 220, 200), outline=INK, width=int(S(5)))
            d.polygon([(S(x - 70 * sc), S(y - 50 * sc)), (S(x), S(y - 100 * sc)), (S(x + 70 * sc), S(y - 50 * sc))], fill=(200, 90, 70), outline=INK)
    return img


def _s1a(t, lt):
    img = _map(t, lt, lt)
    cam_move(lt, [(0, 540, 960, 1.0), (4.2, 540, 960, 1.12)])          # high angle, top-down
    hud(lambda im, lt=lt: sticker(im, 470, 330, "FORESTS IN PIECES", 82, C["white"], scale=pop(prog(lt, 0.3, 0.35)), rot=-2))
    return img


def _s1b(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 60, 420, BRANCH_Y)
    for i in range(9):   # the same dotted route, every day
        x = 120 + i * 34
        E(d, x, BRANCH_Y - 30, 7, 7, C["white"], 3)
    x = 140 + 160 * ease_in_out(prog(lt, 0.2, 4.0))
    draw_sloth(d, x, BRANCH_Y + 4, 0.95, reach=0.5 * math.sin(lt * 2), open_=blink(t, 4))
    cam_move(lt, [(0, 300, 860, 1.7), (5.2, 340, 870, 1.85)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SAME ROUTE, DAILY", 80, C["yellow"], scale=pop(prog(lt, 0.4, 0.35)), rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (4.4, _s1b)])


# --- line 2: the gap
def _s2a(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y); branch(d, 690, 900, BRANCH_Y)
    a = ease_out(prog(lt, 0.6, 0.8))
    if a > 0:
        LN(d, [(410, 600), (410 + 270 * a, 600)], C["yellow"], 10)
        for x in (410, 410 + 270 * a):
            LN(d, [(x, 570), (x, 630)], C["yellow"], 10)
    draw_sloth(d, 300 + 30 * ease_in_out(prog(lt, 1.0, 1.5)), BRANCH_Y + 4, 1.0, reach=-0.6 * ease_in_out(prog(lt, 1.0, 1.5)), open_=blink(t, 2))
    cam_move(lt, [(0, 540, 860, 1.2), (4.0, 540, 860, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "2-3 METERS", 120, C["yellow"], scale=pop(prog(lt, 0.9, 0.3)), rot=-2))
    return img


def _s2b(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y)
    ex, op = face_at(lt, [(0, "happy"), (0.8, "wow")], t)
    draw_sloth(d, 330, BRANCH_Y + 4, 1.0, reach=-0.6, open_=op, expr=ex, look=(1, 0))
    cam_move(lt, [(0, 420, 820, 2.0), (3.6, 430, 820, 2.2)])   # close-up on the face
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ROUTE BLOCKED", 100, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.0, _s2b)])


# --- line 3: down on the ground
def _s3a(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    y = 760 + 420 * ease_in_out(prog(lt, 0.2, 2.6))
    draw_sloth(d, 210, y, 0.85, reach=0.4 * math.sin(lt * 1.5), open_=blink(t, 6))
    cam_move(lt, [(0, 220, 900, 1.5), (3.0, 240, 1150, 1.6)])
    return img


def _s3b(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    d.line([(S(0), S(820)), (S(1080), S(860))], fill=INK, width=int(S(6)))      # power line
    for i, (x, lab, col) in enumerate([(230, "DOGS", C["orange"]), (540, "CARS", C["pink"]), (850, "POWER LINES", C["yellow"])]):
        pass
    xcar = 1200 - 400 * lt
    car(d, xcar, 1395, (80, 160, 255))
    draw_sloth(d, 160, 1210, 0.75, reach=0, open_=blink(t, 6), expr="wow")
    cam_move(lt, [(0, 540, 1000, 1.15), (3.3, 520, 1000, 1.2)])
    hud(lambda im, lt=lt: (sticker(im, 260, 330, "DOGS", 80, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-4),
                           sticker(im, 560, 360, "CARS", 80, C["pink"], fg=C["white"], scale=pop(prog(lt, 0.5, 0.3)), rot=3),
                           sticker(im, 430, 520, "POWER LINES", 80, C["yellow"], scale=pop(prog(lt, 0.9, 0.3)), rot=-2)))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.0, _s3b)])


# --- line 4: the simple fix
def _s4a(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    draw_person(d, 520, 1300, 1.6, 0, 1, body=(60, 170, 120), hat=(240, 200, 120), arms_up=0.4 * ease_out(prog(lt, 1.0, 0.6)))
    for i in range(4):   # coil of rope on the shoulder
        d.arc([S(560 - 40 - i * 4), S(1040 - 30), S(560 + 40 + i * 4), S(1040 + 50)], 0, 360, fill=(190, 150, 90), width=int(S(8)))
    cam_move(lt, [(0, 540, 1050, 1.45), (4.6, 540, 1040, 1.6)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "SLOTH CONSERVATION", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)), rot=-2),
                           sticker(im, 470, 470, "FOUNDATION", 70, C["white"], scale=pop(prog(lt, 0.6, 0.35)), rot=-2)))
    return img


def _s4b(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y); branch(d, 690, 900, BRANCH_Y)
    p = ease_out(prog(lt, 0.2, 1.0))
    x1 = 400 + 300 * p
    draw_rope(d, 400, BRANCH_Y - 10, x1, BRANCH_Y - 10 + 30 * (1 - p), sag=40 * p, vines=p > 0.95)
    shake(lt, 1.2, amp=4)
    cam_move(lt, [(0, 540, 860, 1.25), (4.3, 540, 860, 1.4)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "A SINGLE ROPE", 110, C["yellow"], scale=pop(prog(lt, 1.2, 0.3)), rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (4.7, _s4b)])


# --- line 5: 410 bridges, Caribbean coast, behind beach hotels
def _s5a(t, lt):
    img = vgrad(SW, SH, (90, 170, 230), (60, 140, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    pts = [(-50, 300), (300, 420), (420, 700), (560, 980), (760, 1200), (1130, 1350), (1130, 2000), (-50, 2000)]
    poly(d, [(-50, 300), (1130, 300), (1130, 1350), (760, 1200), (560, 980), (420, 700), (300, 420)], (120, 200, 110), 6)
    n = int(410 * ease_in_out(prog(lt, 0.4, 2.6)))
    r = random.Random(9)
    for i in range(min(60, n // 7)):
        x = 520 + r.uniform(-120, 300) + i * 4; y = 620 + i * 9 + r.uniform(-40, 40)
        LN(d, [(x - 18, y), (x + 18, y + 4)], (190, 150, 90), 6)
    E(d, 640, 960, 14, 14, C["pink"], 4)
    cam_move(lt, [(0, 600, 900, 1.15), (3.9, 640, 950, 1.3)])
    hud(lambda im, lt=lt, n=n: (sticker(im, 470, 330, f"~{n} BRIDGES", 100, C["yellow"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2),
                                sticker(im, 470, 520, "CARIBBEAN COAST", 70, C["white"], scale=pop(prog(lt, 1.8, 0.35)), rot=2)))
    return img


def _s5b(t, lt):
    img = vgrad(SW, SH, (130, 210, 250), (240, 236, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1180), SW, SH], fill=(240, 222, 170))
    d.rectangle([S(380), S(820), S(1000), S(1190)], fill=(255, 236, 210), outline=INK, width=int(S(7)))   # beach hotel
    d.polygon([(S(350), S(830)), (S(690), S(680)), (S(1030), S(830))], fill=(240, 120, 90), outline=INK)
    for x in (470, 620, 770, 900):
        d.rectangle([S(x - 30), S(900), S(x + 30), S(980)], fill=(150, 210, 240), outline=INK, width=int(S(4)))
    for cx in (140, 1010):
        draw_tree(d, cx, 1190, 620, seed=cx)
    pts = draw_rope(d, 140, 640, 1010, 640, sag=50)
    sx = 260 + 140 * ease_in_out(prog(lt, 0.2, 3.4))
    draw_sloth(d, sx, rope_y(pts, sx) + 4, 0.7, reach=0.5 * math.sin(lt * 1.6), open_=blink(t, 8))
    cam_move(lt, [(0, 540, 900, 1.1), (3.9, 480, 860, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "BEHIND HOTELS", 100, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=-2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.9, _s5b)])


# --- line 6: camera traps, 22,000+ crossings
def _s6a(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(380), S(760), S(700), S(1060)], radius=S(30), fill=(90, 110, 70), outline=INK, width=int(S(8)))   # camera trap (macro)
    E(d, 540, 900, 90, 90, (40, 40, 50), 7); E(d, 540, 900, 50, 50, (120, 170, 230), 0)
    E(d, 520, 880, 16, 16, C["white"], 0)
    on = (lt % 1.2) < 0.12 and lt > 0.6
    E(d, 640, 800, 22, 22, (255, 240, 150) if on else (120, 120, 120), 5)
    cam_move(lt, [(0, 540, 920, 1.8), (2.9, 540, 910, 2.0)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "CAMERAS WATCH", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s6b(t, lt):
    img = vgrad(SW, SH, (40, 46, 80), (70, 70, 120)).convert("RGBA"); d = ImageDraw.Draw(img)
    pts = draw_rope(d, -40, 900, 1120, 900, sag=40)
    for i in range(5):   # silhouettes crossing in a loop (enter/leave off-screen)
        x = (lt * 160 + i * 260) % 1400 - 160
        draw_sloth(d, x, rope_y(pts, x) + 4, 0.45, reach=0.5 * math.sin(lt * 2 + i), open_=1)
    n = int(22000 * ease_out(prog(lt, 0.1, 2.0)))
    cam_move(lt, [(0, 540, 960, 1.0), (3.2, 540, 960, 1.1)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 360, f"{n:,}+", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 560, "WILDLIFE CROSSINGS", 66, C["white"], scale=pop(prog(lt, 0.8, 0.3)), rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.9, _s6b)])


# --- line 7 (gag): other animals use them; nobody's been caught speeding
def _s7a(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y); branch(d, 690, 900, BRANCH_Y)
    pts = draw_rope(d, 400, BRANCH_Y - 10, 700, BRANCH_Y - 10, sag=40)
    x = 380 + 340 * ease_in_out(prog(lt, 0.1, 1.6))
    draw_monkey(d, x, rope_y(pts, min(700, x)), 1.0, lt * 8, 1, howl=0.3)
    cam_move(lt, [(0, 540, 820, 1.4), (2.4, 560, 820, 1.5)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "OTHER ANIMALS TOO", 82, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s7b(t, lt):
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y); branch(d, 690, 900, BRANCH_Y)
    pts = draw_rope(d, 400, BRANCH_Y - 10, 700, BRANCH_Y - 10, sag=40)
    d.rectangle([S(760), S(420), S(780), S(700)], fill=(150, 150, 160), outline=INK, width=int(S(4)))      # radar sign
    d.rounded_rectangle([S(650), S(330), S(890), S(460)], radius=S(16), fill=(30, 34, 50), outline=INK, width=int(S(6)))
    gl = 0.6 + 0.4 * math.sin(lt * 5)
    text_center(d, 770, 395, "SLOW", 56, fill=(int(80 + 60 * gl), 255, int(110 + 60 * gl)))
    x = 460 + 40 * ease_in_out(prog(lt, 0.0, 3.0))
    ex, op = face_at(lt, [(0, "happy"), (2.25, "joy")], t)
    draw_sloth(d, x, rope_y(pts, x) + 4, 1.25, reach=0.3 * math.sin(lt * 0.8), open_=op, expr=ex, look=(0.6, 0))
    cam_move(lt, [(0, 600, 700, 1.6), (5.0, 590, 720, 1.75)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "NO SPEEDING", 112, C["yellow"], scale=pop(prog(lt, 2.3, 0.3)), rot=3))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (2.4, _s7b)])


# --- line 8: planting trees, the forest grows back together
def _s8a(t, lt):
    img = canopy_set(road=False, seed=5).copy(); d = ImageDraw.Draw(img)
    for i, x in enumerate((420, 560, 700)):
        sc = pop(prog(lt, 0.6 + i * 0.5, 0.35))
        if sc > 0.05:
            d.rectangle([S(x - 6), S(1260 - 120 * sc), S(x + 6), S(1260)], fill=(120, 84, 54))
            E(d, x, 1260 - 130 * sc, 50 * sc, 40 * sc, LEAF, 4)
    draw_person(d, 300, 1300, 1.4, 0, 1, body=(60, 170, 120), hat=(240, 200, 120), arms_up=0.2 * abs(math.sin(lt * 3)))
    cam_move(lt, [(0, 500, 1100, 1.5), (3.9, 520, 1100, 1.6)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "PLANTING TREES", 100, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def _s8b(t, lt):
    img = vgrad(SW, SH, (130, 210, 250), (220, 246, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1250), SW, SH], fill=(110, 190, 110))
    g = ease_in_out(prog(lt, 0.2, 2.8))
    for cx in (200, 540, 880):
        d.rectangle([S(cx - 24), S(760), S(cx + 24), S(1260)], fill=(120, 84, 54), outline=INK, width=int(S(5)))
    for cx in (200, 540, 880):
        r = 110 + 80 * g
        E(d, cx, 640, r, r * 0.75, LEAF if cx != 540 else LEAF2, 6)
    x = 150 + 700 * ease_in_out(prog(lt, 1.6, 2.8))
    if g > 0.6:
        draw_sloth(d, x, 520, 0.6, reach=0.5 * math.sin(lt * 2), open_=blink(t, 9), expr="joy")
    cam_move(lt, [(0, 540, 900, 1.0), (4.4, 540, 820, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "GROWING BACK", 104, C["yellow"], scale=pop(prog(lt, 1.0, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.9, _s8b)])


def s9(t, lt):   # mirrors the hook framing, now the gap has a rope (loop)
    img = CANOPY.copy(); d = ImageDraw.Draw(img)
    branch(d, 120, 400, BRANCH_Y); branch(d, 690, 900, BRANCH_Y)
    pts = draw_rope(d, 400, BRANCH_Y - 10, 700, BRANCH_Y - 10, sag=40)
    for i, (sp, col) in enumerate(((260, (255, 196, 60)), (-330, (80, 160, 255)))):
        x = (200 + (lt + 4) * sp + i * 500) % (W + 600) - 300
        car(d, x, 1395 + i * 40 - 20, col)
    draw_sloth(d, 300 + 60 * lt, rope_y(pts, 300 + 60 * lt) + 4 if lt > 1.7 else BRANCH_Y + 4, 1.05, reach=0.25 * math.sin(lt * 1.2), open_=blink(t, 3), expr="joy")
    fg_blur(img, "leaves", -80, 1450, 420, 240, col=(40, 100, 50), seed=2)
    cam_move(lt, [(0, 470, 900, 1.35), (3.0, 450, 880, 1.45)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


def card_hero(d, lt):
    pts = draw_rope(d, 120, 700, 900, 700, sag=40)
    draw_sloth(d, 470, rope_y(pts, 470) + 4, 1.3, reach=0.3 * math.sin(lt * 3), open_=blink(lt, 9), expr="joy")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep012/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[2] + 1.0, "pop"), (st[4] + 4.7 + 1.25, "pop"), (st[5] + 0.4, "sparkle"),
           (st[6] + 2.95, "pop"), (st[7] + 4.75, "boing")]
    run2("ep012", "sloth_rope_bridges_costa_rica", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(card_hero), seed=12)
