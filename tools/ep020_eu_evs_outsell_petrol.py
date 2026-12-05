"""Episode 020: Battery-electric cars outsold petrol cars in the EU over a full year for the first time
(12 months to October 2026). Sources: Ember (Dec 2, 2026), EV Fleet World (Dec 3, 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, rnd, shake, squash, beats
from cast_cars import (draw_car, draw_charger, draw_pump, draw_barrel, draw_tumbleweed, finish_line, eu_board,
                       EV_COL, PETROL_COL, EU_TILES)
from epkit import run2, REPO

LINES = [
    "Battery cars versus petrol. Europe picked a winner.",
    "In the 12 months to October, fully electric cars were 23 percent of new cars in the European Union. Petrol: 22 percent.",
    "That's about 2.6 million electric cars versus 2.5 million petrol ones, says the energy think tank Ember.",
    "It's the first time battery cars have beaten petrol over a whole year.",
    "Electric sales jumped 49 percent, while petrol fell 20 percent. Germany and France drove most of that growth.",
    "A year earlier, electric beat petrol in just 3 EU countries. Now it's 12 of the 27.",
    "In September, electric hit a record 29.7 percent of new cars, and October was almost as high. The petrol pump is taking it well.",
    "Ember says electric cars displaced 3.1 billion dollars of crude oil from March to August.",
    "Hybrids are still Europe's top seller, but electric keeps setting records.",
    "Follow for a little good news every day.",
]

GREEN = (90, 210, 120)
CORAL = PETROL_COL
HYB = (150, 120, 230)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
DARK = vgrad(SW, SH, (36, 40, 72), (66, 64, 112)).convert("RGBA")
DESERT = vgrad(SW, SH, (255, 214, 160), (255, 238, 205)).convert("RGBA")
_dd = ImageDraw.Draw(DESERT)
_dd.rectangle([0, S(1180), SW, SH], fill=(232, 196, 140))
wavy_band(_dd, 1180, 10, 260, 0.3, (232, 196, 140))

# race track (no lane dashes: those scroll per frame)
LANE_TOP, LANE_H = 1000, 230
LANE_Y = [LANE_TOP + LANE_H * 0.8, LANE_TOP + LANE_H * 1.8]
ROAD = vgrad(SW, SH, (150, 214, 255), (226, 244, 255)).convert("RGBA")
_rd = ImageDraw.Draw(ROAD)
for _cx, _r, _col in [(160, 420, (170, 222, 160)), (720, 520, (150, 210, 150)), (1100, 380, (170, 222, 160))]:
    _rd.ellipse([S(_cx - _r), S(900 - _r * 0.45), S(_cx + _r), S(900 + _r * 0.45)], fill=_col)
_rd.rectangle([0, S(900), SW, SH], fill=(140, 204, 130))
_rd.rectangle([0, S(LANE_TOP - 30), SW, S(LANE_TOP + 2 * LANE_H + 30)], fill=(96, 100, 116))
_rd.rectangle([0, S(LANE_TOP - 36), SW, S(LANE_TOP - 24)], fill=C["white"])
_rd.rectangle([0, S(LANE_TOP + 2 * LANE_H + 24), SW, S(LANE_TOP + 2 * LANE_H + 36)], fill=C["white"])


def stk(im, cy, s, size, bg, fg=C["ink"], scale=1.0, rot=0, cx=460):
    """sticker that always fits inside x 70..850 (shrinks the type when the text is wide)."""
    while text_w(s, size) + 88 > 760 and size > 30:
        size -= 2
    sticker(im, cx, cy, s, size, bg, fg=fg, scale=scale, rot=rot)


def race_world(t, lt, ev_lead, fin_x=None, cloud_off=0.0):
    img = ROAD.copy(); d = ImageDraw.Draw(img)
    for i in range(4):   # drifting clouds
        x = (rnd(4, i) * 1400 - t * 30 - cloud_off) % 1500 - 200
        y = 300 + rnd(5, i) * 380
        for dx, r in ((-60, 50), (0, 70), (60, 50)):
            E(d, x + dx, y, r, r * 0.7, (255, 255, 255), 0)
    off = (t * 900) % 120
    yy = LANE_TOP + LANE_H
    for k in range(-1, 11):
        xx = k * 120 - off
        d.rectangle([S(xx), S(yy - 5), S(xx + 60), S(yy + 5)], fill=C["white"])
    if fin_x is not None:
        finish_line(d, fin_x, LANE_TOP - 24, LANE_TOP + 2 * LANE_H + 24)
    bx = 420
    bounce = lambda k: 6 * abs(math.sin(t * 9 + k))
    draw_car(d, bx + ev_lead, LANE_Y[0], 0.95, EV_COL, roll=t * 900, open_=blink(t, 1), expr="happy", kind="ev", bounce=bounce(0))
    draw_car(d, bx, LANE_Y[1], 0.95, CORAL, roll=t * 900, open_=blink(t, 2), expr="happy", kind="petrol", bounce=bounce(1))
    for i in range(3):   # little exhaust puffs behind the petrol car, drifting off left
        u = (t * 1.6 + i / 3) % 1
        r = 14 + 26 * u
        E(d, bx - 210 - 260 * u, LANE_Y[1] - 60 - 20 * u, r, r, (226, 226, 232), 0)
    for i in range(5):   # speed lines
        y = 1040 + i * 90
        x = (700 - (t * 1300 + i * 230) % 1100)
        LN(d, [(x, y), (x + 90, y)], (255, 255, 255), 6)
    fg_blur(img, "bar", -40, 1530, 1200, 60, col=(70, 74, 92))
    return img


def s0(t, lt):
    lead = 30 + 60 * ease_in_out(prog(lt, 1.6, 1.4))
    fin = 1300 - 260 * max(0.0, lt - 1.2)
    img = race_world(t, lt, lead, fin_x=fin)
    cam_move(lt, [(0, 520, 1140, 1.2), (3.9, 560, 1160, 1.32)])
    hud(lambda im, lt=lt: stk(im, 330, "BATTERY VS PETROL", 104, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3))
    hud(lambda im, lt=lt: stk(im, 510, "EUROPE PICKED ONE", 80, C["white"], scale=pop(prog(lt, 2.1, 0.3)), rot=2))
    return img


def _calendar(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    months = ["NOV", "DEC", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT"]
    k = int(clamp(lt / 2.5) * 11.999)
    sh = 6 * math.sin(lt * 3)
    d.rounded_rectangle([S(250), S(700), S(830), S(1220)], radius=S(30), fill=INK)
    d.rounded_rectangle([S(236), S(684 + sh), S(816), S(1204 + sh)], radius=S(30), fill=C["white"], outline=INK, width=S(7))
    d.rectangle([S(240), S(688 + sh), S(812), S(820 + sh)], fill=(120, 170, 230))
    for rx in (360, 690):
        E(d, rx, 690 + sh, 18, 30, (200, 200, 210), 5)
    text_center(d, 526, 1000 + sh, months[k], 170)
    # little dots: 12 months ticking off
    for i in range(12):
        col = GREEN if i <= k else (220, 220, 228)
        E(d, 300 + i * 41, 1150 + sh, 13, 13, col, 3)
    cam_move(lt, [(0, 530, 950, 1.35), (3.2, 530, 960, 1.5)])
    hud(lambda im, lt=lt: stk(im, 330, "12 MONTHS TO OCTOBER", 84, C["yellow"], scale=pop(prog(lt, 0.15, 0.3)), rot=-2))
    return img


def _bars(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    base = 1320
    g = ease_out(prog(lt, 0.2, 1.6)); p = ease_out(prog(lt, 2.4, 1.6))
    he, hp = 23 * 17 * g, 22 * 17 * p
    for x, h, col, kind in ((330, he, GREEN, "ev"), (690, hp, CORAL, "petrol")):
        d.rectangle([S(x - 120 + 10), S(base - h + 12), S(x + 120 + 10), S(base + 12)], fill=INK)
        d.rectangle([S(x - 120), S(base - h), S(x + 120), S(base)], fill=col, outline=INK, width=S(7))
        draw_car(d, x, base - h - 4, 0.62, EV_COL if kind == "ev" else CORAL, roll=0, open_=blink(t, 3 if kind == "ev" else 4),
                 expr="joy" if (kind == "ev" and lt > 4.3) else "happy", kind=kind, bounce=0)
    LN(d, [(150, base), (900, base)], INK, 8)
    text_center(d, 330, base + 60, "ELECTRIC", 44)
    text_center(d, 690, base + 60, "PETROL", 44)
    cam_move(lt, [(0, 520, 1080, 1.15), (5.8, 520, 1070, 1.25)])
    hud(lambda im, lt=lt: stk(im, 330, "ELECTRIC 23%", 96, GREEN, fg=C["white"], scale=pop(prog(lt, 1.5, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "PETROL 22%", 80, CORAL, fg=C["white"], scale=pop(prog(lt, 3.9, 0.3)), rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _calendar), (3.1, _bars)])


def _lot(t, lt):
    """high angle: a car park filling up, green rows vs coral rows"""
    img = vgrad(SW, SH, (120, 124, 140), (100, 104, 120)).convert("RGBA"); d = ImageDraw.Draw(img)
    for r in range(7):
        y = 700 + r * 96
        LN(d, [(80, y + 30), (1000, y + 30)], (230, 230, 236), 3)
    for side, (x0, col, total, t0) in enumerate(((95, EV_COL, 26, 0.2), (565, CORAL, 25, 0.5))):
        n = int(total * ease_in_out(prog(lt, t0, 3.0)))
        for i in range(n):
            cx = x0 + (i % 5) * 86 + 40; cy = 700 + (i // 5) * 96 + 4
            dy = 30 * (1 - ease_out(prog(lt, t0 + i * 0.11, 0.35)))
            d.rounded_rectangle([S(cx - 36), S(cy - 30 - dy), S(cx + 36), S(cy + 30 - dy)], radius=S(12), fill=col, outline=INK, width=S(5))
            d.rounded_rectangle([S(cx - 20), S(cy - 17 - dy), S(cx + 20), S(cy + 8 - dy)], radius=S(5), fill=(200, 236, 255))
    text_center(d, 300, 680 - 40, "ELECTRIC", 40, fill=C["white"])
    text_center(d, 760, 680 - 40, "PETROL", 40, fill=C["white"])
    cam_move(lt, [(0, 530, 900, 1.12), (4.9, 530, 920, 1.22)])
    hud(lambda im, lt=lt: stk(im, 330, "2.6 MILLION ELECTRIC", 84, GREEN, fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "2.5 MILLION PETROL", 74, CORAL, fg=C["white"], scale=pop(prog(lt, 2.5, 0.3)), rot=2))
    return img


def _ember(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    cp = ease_out(prog(lt, 0.1, 0.6))
    lay = Image.new("RGBA", (S(700), S(820)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(16), S(20), S(696), S(816)], radius=S(30), fill=INK)
    ld.rounded_rectangle([0, 0, S(680), S(796)], radius=S(30), fill=C["white"], outline=INK, width=S(7))
    ld.rectangle([S(240), S(-10), S(440), S(50)], fill=(190, 190, 200))
    text_center(ld, 340, 120, "NEW CAR DATA", 44, path=FONT_XB)
    for i, (h, col) in enumerate(((140, CORAL), (200, CORAL), (260, GREEN), (330, GREEN), (400, GREEN))):
        hh = h * ease_out(prog(lt, 0.6 + i * 0.15, 0.5))
        ld.rectangle([S(110 + i * 100), S(650 - hh), S(170 + i * 100), S(650)], fill=col, outline=INK, width=S(4))
    ld.line([(S(80), S(652)), (S(600), S(652))], fill=INK, width=S(6))
    paste_scaled(img, lay, 540, 1080 + 100 * (1 - cp), 0.82 + 0.05 * cp, rot=-2, alpha=cp)
    motes(d, t, seed=8, n=10, area=(60, 500, 1020, 1400), col=(250, 236, 210))
    cam_move(lt, [(0, 540, 1000, 1.08), (2.8, 540, 1000, 1.16)])
    hud(lambda im, lt=lt: stk(im, 330, "SOURCE: EMBER", 96, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "ENERGY THINK TANK", 70, C["yellow"], scale=pop(prog(lt, 0.9, 0.3)), rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _lot), (4.9, _ember)])


def s3(t, lt):   # low-angle close: the EV on the winner's podium
    img = vgrad(SW, SH, (120, 190, 255), (200, 236, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 540, 900, lt, (176, 220, 255), n=14, speed=0.25)
    land = 0.75
    yoff = -320 * (1 - ease_in_out(prog(lt, 0.25, 0.5)))   # drops onto the podium
    sq = squash(lt, land, 0.16, 0.4)
    poly(d, [(330, 1180), (750, 1180), (750, 1600), (330, 1600)], C["yellow"], 8)
    poly(d, [(40, 1330), (330, 1330), (330, 1600), (40, 1600)], (220, 220, 232), 8)
    poly(d, [(750, 1380), (1040, 1380), (1040, 1600), (750, 1380 + 220)], (226, 196, 160), 8)
    text_center(d, 540, 1380, "1", 200)
    expr, op = face_at(lt, [(0, "wow"), (1.0, "joy")], t=t, seed=5)
    draw_car(d, 540, 1180 + yoff, 1.05, EV_COL, roll=0, open_=op, expr=expr, kind="ev", squash=sq)
    draw_car(d, 185, 1330, 0.7, CORAL, roll=0, open_=blink(t, 6), expr="happy", kind="petrol")
    draw_confetti(d, lt, 0.8, n=60, seed=20)
    cam_move(lt, [(0, 540, 1220, 1.5), (4.3, 540, 1180, 1.62)])
    shake(lt, land, amp=6)
    hud(lambda im, lt=lt: stk(im, 330, "FIRST FULL YEAR", 104, C["yellow"], scale=pop(prog(lt, 0.7, 0.3)), rot=-3))
    return img


def _arrows(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    g = ease_out(prog(lt, 0.2, 1.4)); p = ease_out(prog(lt, 2.0, 1.4))
    # green arrow up with the EV riding it
    top = 1350 - 560 * g
    poly(d, [(230, 1350), (370, 1350), (370, top + 80), (420, top + 80), (300, top - 40), (180, top + 80), (230, top + 80)], GREEN, 7)
    draw_car(d, 300, top - 40, 0.6, EV_COL, roll=0, open_=blink(t, 7), expr="joy" if g > 0.95 else "happy", kind="ev")
    # coral arrow down
    bot = 800 + 260 * p
    poly(d, [(650, 760), (790, 760), (790, bot - 80), (840, bot - 80), (720, bot + 40), (600, bot - 80), (650, bot - 80)], CORAL, 7)
    motes(d, t, seed=11, n=12, area=(40, 400, 1040, 1500), col=(110, 110, 160))
    cam_move(lt, [(0, 520, 1000, 1.08), (4.6, 520, 990, 1.18)])
    hud(lambda im, lt=lt: stk(im, 330, "ELECTRIC +49%", 104, GREEN, fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "PETROL -20%", 84, CORAL, fg=C["white"], scale=pop(prog(lt, 2.1, 0.3)), rot=2))
    return img


def _de_fr(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for k, (x, lab) in enumerate(((330, "GERMANY"), (730, "FRANCE"))):
        d.rounded_rectangle([S(x - 170), S(1280), S(x + 170), S(1360)], radius=S(20), fill=(120, 170, 230), outline=INK, width=S(6))
        text_center(d, x, 1320, lab, 46, fill=C["white"])
        for i in range(4):
            u = ease_out(prog(lt, 0.25 + k * 0.2 + i * 0.35, 0.45))
            if u <= 0.01: continue
            y = 1276 - i * 96 - 300 * (1 - u)
            draw_car(d, x + (12 if i % 2 else -12), y, 0.5, EV_COL, roll=0, open_=blink(t, 10 + i + k), expr="happy", kind="ev",
                     squash=squash(lt, 0.25 + k * 0.2 + i * 0.35 + 0.45, 0.14, 0.3))
    cam_move(lt, [(0, 530, 1060, 1.18), (3.2, 530, 1050, 1.28)])
    hud(lambda im, lt=lt: stk(im, 330, "MOST OF THE GROWTH", 88, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _arrows), (4.75, _de_fr)])


ORDER = [10, 12, 6, 2, 14, 7, 17, 0, 21, 4, 19, 24, 1, 3, 5, 8, 9, 11, 13, 15, 16, 18, 20, 22, 23, 25, 26]


def s5(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 1000, 330, col=(90, 110, 190), a=90)
    t12 = 3.4
    lit = 3 if lt < t12 else 3 + int(9 * ease_out(prog(lt, t12, 1.6)) + 1e-6)
    first = lambda r: prog(lt, 0.3 + r * 0.25, 0.35) if r < 3 else prog(lt, t12 + (r - 3) * 0.16, 0.35)
    eu_board(d, 540, 920, lit, lt=lt, step=100, order=ORDER, pop_t=first)
    cam_move(lt, [(0, 540, 960, 1.02), (3.3, 540, 960, 1.07), (6.9, 540, 960, 1.12)])
    hud(lambda im, lt=lt: stk(im, 330, "A YEAR AGO: 3", 104, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "NOW: 12 OF 27", 104, GREEN, fg=C["white"], scale=pop(prog(lt, t12 + 0.2, 0.3)), rot=2))
    return img


def _record(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    # 10 cars in a row: 3 green = about 3 in 10
    for i in range(10):
        x = 180 + (i % 5) * 180; y = 1050 + (i // 5) * 190
        green = i < 3 and lt > 0.8 + i * 0.25
        draw_car(d, x, y, 0.42, EV_COL if green else (210, 210, 222), roll=0, open_=blink(t, 20 + i), expr="joy" if green else "happy",
                 kind="ev" if green else "petrol", bounce=8 * abs(math.sin(t * 3 + i)) if green else 0)
    cam_move(lt, [(0, 540, 1060, 1.1), (2.6, 540, 1050, 1.18)])
    hud(lambda im, lt=lt: stk(im, 330, "SEPTEMBER RECORD", 90, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "29.7% ELECTRIC", 96, GREEN, fg=C["white"], scale=pop(prog(lt, 1.6, 0.3)), rot=2))
    return img


def _october(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    base = 1300
    for x, lab, v, t0 in ((330, "SEP", 29.7, 0.0), (700, "OCT", 29.6, 0.5)):
        h = v * 15 * (ease_out(prog(lt, t0, 1.0)) if t0 > 0 else 1.0)
        d.rectangle([S(x - 110 + 10), S(base - h + 12), S(x + 110 + 10), S(base + 12)], fill=(20, 20, 40))
        d.rectangle([S(x - 110), S(base - h), S(x + 110), S(base)], fill=GREEN, outline=INK, width=S(6))
        text_center(d, x, base + 60, lab, 50, fill=C["white"])
        if h > 20: text_center(d, x, base - h - 50, f"{v}%", 64, fill=C["white"])
    motes(d, t, seed=12, n=12, area=(40, 400, 1040, 1500), col=(110, 110, 160))
    cam_move(lt, [(0, 520, 1060, 1.1), (2.2, 520, 1050, 1.18)])
    hud(lambda im, lt=lt: stk(im, 330, "OCTOBER: ALMOST AS HIGH", 80, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def _pump(t, lt):
    """humor beat: the lonely petrol pump, a tumbleweed rolls past, it dabs a tear, then a brave little shrug."""
    img = DESERT.copy(); d = ImageDraw.Draw(img)
    E(d, 820, 560, 90, 90, (255, 232, 150), 0)
    poly(d, [(250, 1180), (250, 760), (830, 760), (830, 790), (270, 790), (270, 1180)], (200, 200, 210), 6)   # canopy
    wipe = math.sin(math.pi * clamp((lt - 0.9) / 1.3)) if 0.9 < lt < 2.2 else 0.0
    tear = clamp((lt - 0.5) / 0.6) if lt < 2.0 else max(0.0, 1 - (lt - 2.0) / 0.2)
    shrug = math.sin(math.pi * clamp((lt - 2.35) / 0.6))
    expr, op = face_at(lt, [(0, "sad"), (2.3, "happy")], t=t, seed=9)
    draw_pump(d, 540, 1180, 1.25, t=t, expr=expr, open_=op, droop=0.6 if lt < 2.3 else 0.0, wipe=wipe, tear=tear, shrug=shrug)
    tx = 1250 - 700 * (lt / 3.0)
    ty = 1150 - 26 * abs(math.sin(lt * 5))
    draw_tumbleweed(d, tx, ty, 50, -lt * 5)
    cam_move(lt, [(0, 560, 1000, 1.55), (2.3, 540, 960, 1.75), (3.2, 540, 950, 1.78)])
    hud(lambda im, lt=lt: stk(im, 330, "TAKING IT WELL", 100, C["white"], scale=pop(prog(lt, 0.25, 0.3)), rot=-3))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _record), (4.0, _october), (6.85, _pump)])


def _barrels(t, lt):
    img = vgrad(SW, SH, (150, 214, 255), (226, 244, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1200), SW, SH], fill=(140, 204, 130))
    d.rectangle([0, S(1230), SW, S(1400)], fill=(96, 100, 116))
    # barrels that EVs no longer needed: they fade/sink away one by one
    pos = [(560 + c * 110 - r * 55, 1200 - r * 128) for r, n in enumerate((4, 3, 2, 1)) for c in range(n)]
    for i, (x, y) in enumerate(pos):
        gone = ease_in_out(prog(lt, 1.0 + (len(pos) - 1 - i) * 0.22, 0.45))
        if gone >= 0.99: continue
        draw_barrel(d, x + 0, y + 60 * gone, 1.0 - 0.6 * gone)
    ex = -200 + 360 * lt
    draw_car(d, ex, 1360, 0.75, EV_COL, roll=ex, open_=blink(t, 30), expr="happy", kind="ev", bounce=5 * abs(math.sin(t * 9)))
    fg_blur(img, "grass", -40, 1420, 400, 140, col=(70, 130, 70), seed=3)
    cam_move(lt, [(0, 560, 1080, 1.1), (3.7, 560, 1080, 1.2)])
    hud(lambda im, lt=lt: stk(im, 330, "$3.1 BILLION OF OIL", 90, C["yellow"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "NOT NEEDED", 84, C["white"], scale=pop(prog(lt, 1.6, 0.3)), rot=2))
    return img


def _months(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    ms = ["MAR", "APR", "MAY", "JUN", "JUL", "AUG"]
    for i, m in enumerate(ms):
        u = ease_out(prog(lt, 0.1 + i * 0.22, 0.4))
        x = 190 + i * 140; y = 1000 - 60 * (1 - u)
        if u <= 0.01: continue
        d.rounded_rectangle([S(x - 64), S(y - 70), S(x + 64), S(y + 70)], radius=S(16), fill=C["white"], outline=INK, width=S(6))
        d.rectangle([S(x - 60), S(y - 66), S(x + 60), S(y - 30)], fill=(120, 170, 230))
        text_center(d, x, y + 20, m, 38)
    p = ease_in_out(prog(lt, 1.4, 1.2))
    LN(d, [(140, 1150), (140 + 800 * p, 1150)], GREEN, 14)
    cam_move(lt, [(0, 540, 1040, 1.18), (3.0, 540, 1030, 1.26)])
    hud(lambda im, lt=lt: stk(im, 330, "MARCH TO AUGUST", 100, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _barrels), (4.3, _months)])


def s8(t, lt):
    img = vgrad(SW, SH, (120, 190, 255), (200, 236, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    # hybrid on the tall block; the EV climbing a staircase of record bars next to it
    poly(d, [(80, 1000), (440, 1000), (440, 1500), (80, 1500)], (226, 222, 240), 7)
    text_center(d, 260, 1180, "TOP", 60); text_center(d, 260, 1250, "SELLER", 50)
    draw_car(d, 260, 1000, 0.75, HYB, roll=0, open_=blink(t, 40), expr="happy", kind="petrol")
    steps = [(540, 1400), (650, 1300), (760, 1200), (870, 1100)]
    for k, (x, y) in enumerate(steps):
        u = ease_out(prog(lt, 0.2 + k * 0.25, 0.4))
        if u > 0.01:
            d.rectangle([S(x - 60), S(y + 80 * (1 - u)), S(x + 60), S(1500)], fill=GREEN, outline=INK, width=S(6))
    k = clamp((lt - 1.4) / 2.4) * 3
    i = int(k); f = k - i
    i = min(i, 3)
    x0, y0 = steps[i]; x1, y1 = steps[min(3, i + 1)]
    hopx = x0 + (x1 - x0) * ease_in_out(f); hopy = y0 + (y1 - y0) * ease_in_out(f) - 70 * math.sin(math.pi * f)
    draw_car(d, hopx, hopy, 0.36, EV_COL, roll=0, open_=blink(t, 41), expr="joy", kind="ev", squash=squash(f, 0.0, 0.12, 0.3))
    cam_move(lt, [(0, 520, 1150, 1.2), (4.9, 560, 1100, 1.32)])
    hud(lambda im, lt=lt: stk(im, 330, "HYBRIDS STILL #1", 96, HYB, fg=C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: stk(im, 500, "EV RECORDS KEEP COMING", 70, GREEN, fg=C["white"], scale=pop(prog(lt, 2.4, 0.3)), rot=2))
    return img


def s9(t, lt):   # mirrors the hook: same race framing, EV clearly ahead
    img = race_world(t, lt, 90)
    cam_move(lt, [(0, 540, 1150, 1.28), (3.1, 520, 1140, 1.2)])
    hud(lambda im, lt=lt: (stk(im, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           stk(im, 510, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    tim = json.load(open(f"{REPO}/out/ep020/timing.json"))
    st, du = tim["starts"], tim["durs"]
    SFX = [(0.12, "pop"), (st[0] + 2.25, "pop"), (st[1] + 3.1 + 0.25, "pop"), (st[1] + 3.1 + 2.5, "pop"),
           (st[2] + 0.35, "pop"), (st[2] + 2.55, "pop"), (st[3] - 0.07 + 0.8, "sparkle"),
           (st[4] + 0.35, "pop"), (st[4] + 2.15, "pop"), (st[5] + 0.35, "pop"), (st[5] + 3.6, "sparkle"),
           (st[6] + 1.65, "pop"), (st[6] + du[6] + 0.08, "boing"), (st[7] + 0.35, "pop"), (st[8] + 0.25, "pop"), (st[8] + 2.45, "sparkle")]
    run2("ep020", "eu_evs_outsell_petrol", LINES, SCENES, sfx=SFX, seed=20)
