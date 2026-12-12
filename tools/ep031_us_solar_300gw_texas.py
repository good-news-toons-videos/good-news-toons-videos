"""Episode 031: US solar passes 300 GW, and Texas passes California for the most installed solar
(SEIA / Wood Mackenzie US Solar Market Insight Q4 2026).
Sources: Electrek (Dec 7, 2026), PV Tech (Dec 8, 2026), POWER Magazine (Dec 8, 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_solar import *
from cast_outback import draw_dashed
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Texas just beat California at solar.",
    "It now has more solar power installed than any other state, says a new report from the solar industry and Wood Mackenzie.",
    "And the whole country just passed a big milestone: 300 gigawatts of solar.",
    "In the third quarter of 2026 alone, America added another 10.4 gigawatts.",
    "Solar and batteries made up 76 percent of all new power capacity added in America this year, through September.",
    "Texas added 6.6 gigawatts this year, the most of any state, and Arizona had its biggest quarter ever.",
    "Eight states, from Oregon to Alabama, had already beaten their solar totals for all of 2025 by September.",
    "Rooftop installs on homes slowed this year, but the report expects total U.S. solar capacity to double over the next five years.",
    "That's a whole lot of sunshine, finally put to work by solar.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
NAVY = vgrad(SW, SH, (40, 52, 96), (78, 70, 130)).convert("RGBA")


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


# ---------------------------------------------------------------- podium set (hook + loop)
HOP_T0, HOP_DUR = -0.35, 1.25      # crown hop: starts before frame 0 so frame 0 shows it mid-air


def podium_world(img, d, t, lt, hop_u=None, sun=True):
    """low-angle podium: Texas on step 1, California on step 2, crown hopping CA -> TX."""
    if sun:
        draw_sun(d, 860, 560, 110, t, open_=blink(t, 31))
    draw_podium(d, 540, 1500, 1.6)
    u = clamp((lt - HOP_T0) / HOP_DUR) if hop_u is None else hop_u
    land = HOP_T0 + HOP_DUR
    sq_tx = squash(lt, land, 0.14, 0.4) if hop_u is None else 0.0
    eTX, oTX = face_at(lt, [(0, "happy"), (land + 0.05, "joy")], t=t, seed=3)
    eCA, oCA = face_at(lt, [(0, "happy"), (land + 0.05, "wow")], t=t, seed=4)
    shadow(d, 324, 1278, 300, 26, col=(200, 160, 70))
    draw_state(d, "TEXAS", 324, 1080, 190, fill=SOL["tx"], face=True, open_=oTX, expr=eTX if hop_u is None else "joy", squash=sq_tx, lsize=46)
    draw_state(d, "CALIFORNIA", 724, 1210, 150, fill=SOL["ca"], face=True, open_=oCA, expr=eCA if hop_u is None else "happy", lsize=30)
    # crown path: from above CA's head arcing to TX's head, anticipation dip before take-off
    ax, ay = 724, 1050 - 18 * math.sin(math.pi * clamp((lt - HOP_T0 + 0.25) / 0.25)) * (lt < HOP_T0)
    bx, by = 330, 880 + 190 * sq_tx * 0.9
    e = ease_in_out(u)
    cx = ax + (bx - ax) * e
    cy = ay + (by - ay) * e - 260 * math.sin(math.pi * u)
    rot = -0.5 * math.sin(math.pi * u)
    if u >= 1 and hop_u is None:
        cy += 0 if lt > land + 0.4 else 0
    draw_crown(d, cx, cy, 1.1, rot)
    if hop_u is None:
        shake(lt, land, amp=9, dur=0.25, seed=31)
        if 0 < lt - land < 0.5:
            for k in range(6):
                a = k / 6 * math.pi * 2
                rr = 60 + 160 * (lt - land)
                E(d, bx + math.cos(a) * rr, by - 30 + math.sin(a) * rr * 0.6, 10, 10, SOL["gold"], 3)


def s0(t, lt):
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    podium_world(img, d, t, lt)
    fg_blur(img, "grass", -60, 1580, 460, 220, col=(70, 120, 60), seed=3)
    cam_move(lt, [(0, 540, 1080, 1.22), (3.3, 520, 1070, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "TEXAS VS CALIFORNIA", 92, C["yellow"], at=-0.3, lt=lt, rot=-3),
                           st(im, 500, "NEW SOLAR CHAMP", 80, GREEN_STK, fg=C["white"], at=1.1, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 most solar of any state / the report
def _s1a(t, lt):   # high-angle map: TX and CA, panel icons stacking on each, TX's stack wins
    img = vgrad(SW, SH, (214, 236, 250), (236, 246, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(18):   # soft grid (map table seen from above)
        LN(d, [(i * 70, 0), (i * 70, 1920)], (226, 236, 246), 3)
    draw_state(d, "CALIFORNIA", 300, 980, 230, fill=SOL["ca"], label=False)
    draw_state(d, "TEXAS", 760, 1060, 250, fill=SOL["tx"], label=False)
    nCA = int(4 * ease_out(prog(lt, 0.3, 1.6)))
    nTX = int(6 * ease_out(prog(lt, 0.5, 2.4)))
    for i in range(nCA):
        draw_panel(d, 280 + (i % 2) * 90, 1180 - (i // 2) * 120, 0.38, 0.3, t, face=False, shine=i * 0.3)
    for i in range(nTX):
        draw_panel(d, 690 + (i % 3) * 80, 1260 - (i // 3) * 120, 0.38, 0.3, t, face=False, shine=i * 0.2)
    text_center(d, 300, 880, "CALIFORNIA", 40, fill=C["white"], stroke=4, stroke_fill=INK)
    text_center(d, 760, 960, "TEXAS", 48, fill=C["white"], stroke=4, stroke_fill=INK)
    cam_move(lt, [(0, 540, 1050, 1.08), (3.9, 600, 1050, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "MOST SOLAR OF ANY STATE", 76, C["yellow"], at=1.6, lt=lt))
    return img


def _s1b(t, lt):   # the report: a document slides up on a desk, a panel buddy peeks
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (252, 232, 206), n=14, speed=0.2)
    yy = 1050 + 120 * (1 - ease_out(prog(lt, 0.0, 0.7)))
    lay = Image.new("RGBA", (S(560), S(720)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(10), S(10), S(550), S(710)], radius=S(24), fill=C["white"], outline=INK, width=int(S(8)))
    ld.rectangle([S(10), S(10), S(550), S(150)], fill=SOL["sun"], outline=INK, width=int(S(8)))
    text_center(ld, 280, 80, "SOLAR REPORT", 52)
    for k in range(5):
        LN(ld, [(60, 220 + k * 70), (60 + 420 * clamp((lt - 0.6 - 0.25 * k) / 0.4), 220 + k * 70)], (170, 176, 196), 14)
    draw_bar(ld, 160, 640, 70, 110 * ease_out(prog(lt, 1.6, 0.6)), SOL["ca"])
    draw_bar(ld, 270, 640, 70, 170 * ease_out(prog(lt, 1.8, 0.6)), SOL["tx"])
    paste_scaled(img, lay, 470, yy, 1.0, rot=-3 + 2 * math.sin(lt * 1.2))
    for k in range(3):   # little sparkles around the report
        a = lt * 1.5 + k * 2.1
        E(d, 470 + math.cos(a) * 330, 1000 + math.sin(a) * 420, 12, 12, C["yellow"], 3)
    cam_move(lt, [(0, 560, 1080, 1.2), (3.9, 540, 1060, 1.32)])
    hud(lambda im, lt=lt: (st(im, 330, "NEW INDUSTRY REPORT", 84, C["white"], at=0.1, lt=lt),
                           st(im, 500, "+ WOOD MACKENZIE", 64, C["yellow"], at=0.8, lt=lt, rot=2)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.9, _s1b)])


# ---------------------------------------------------------------- 2 300 GW milestone
def _s2a(t, lt):   # wide solar farm at sunrise, panels tilt up as the sun climbs
    img = solar_bg("dawn").copy(); d = ImageDraw.Draw(img)
    sy = 860 - 160 * ease_out(prog(lt, 0.0, 2.6))
    draw_sun(d, 540, sy, 120, t, open_=blink(t, 7))
    til = -0.3 + 0.3 * ease_in_out(prog(lt, 0.3, 1.8))
    solar_rows(d, t, rows=3, y0=1260, s=0.6, tilt=til, seed=5, look=(0, -0.8))
    fg_blur(img, "grass", 640, 1640, 500, 220, col=(80, 120, 60), seed=6)
    cam_move(lt, [(0, 540, 1120, 1.05), (2.8, 540, 1100, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "THE WHOLE COUNTRY", 92, C["white"], at=0.2, lt=lt))
    return img


def _s2b(t, lt):   # macro insert: odometer rolls up to 300
    img = NAVY.copy(); d = ImageDraw.Draw(img)
    craft.motes(d, t, seed=8, n=18, area=(0, 300, 1080, 1700), col=(120, 120, 190))
    v = 300 * ease_out(prog(lt, 0.0, 2.0)) if lt < 2.0 else 300.0
    if lt < 2.0: v = 240 + 60 * ease_out(prog(lt, 0.0, 2.0))
    hit = 2.0
    if lt > hit:
        glow(img, 470, 1000, 300 * pop(prog(lt, hit, 0.4)), col=(255, 220, 120), a=90)
    draw_odometer(d, 400, 1000, v, 3, s=1.1)
    shake(lt, hit, amp=8, dur=0.22, seed=2)
    cam_move(lt, [(0, 540, 1000, 1.15), (3.6, 540, 1000, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "300 GIGAWATTS", 112, C["yellow"], at=2.0, lt=lt, rot=3))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (2.8, _s2b)])


# ---------------------------------------------------------------- 3 Q3 added 10.4 GW
def _s3a(t, lt):   # medium: calendar card flips to Q3
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 520, 1020, lt, (252, 232, 206), n=12, speed=0.2)
    lay = Image.new("RGBA", (S(520), S(560)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([S(10), S(30), S(510), S(550)], radius=S(30), fill=C["white"], outline=INK, width=int(S(8)))
    ld.rectangle([S(10), S(30), S(510), S(170)], fill=(240, 100, 90), outline=INK, width=int(S(8)))
    for x in (130, 390):
        ld.rounded_rectangle([S(x - 16), S(0), S(x + 16), S(80)], radius=S(12), fill=INK)
    text_center(ld, 260, 100, "2026", 60, fill=C["white"])
    q = 3 if lt > 0.9 else 2
    text_center(ld, 260, 360, f"Q{q}", 190)
    sc = 1.0 + 0.08 * squash(lt, 0.9, 1.0, 0.4)
    paste_scaled(img, lay, 520, 1040 + 110 * (1 - ease_out(prog(lt, 0.0, 0.6))), sc, rot=-2)
    cam_move(lt, [(0, 520, 1040, 1.35), (3.2, 520, 1040, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "THIRD QUARTER", 100, C["white"], at=0.15, lt=lt))
    return img


def _s3b(t, lt):   # a row of new panels pops up one by one, counter to 10.4 GW
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    draw_sun(d, 880, 520, 90, t, open_=blink(t, 9))
    for i in range(5):
        u = prog(lt, 0.2 + i * 0.4, 0.5)
        if u <= 0: continue
        sc = 0.75 * (0.4 + 0.6 * back_out_s(u))
        draw_panel(d, 150 + i * 190, 1420, sc, 0.35, t, open_=blink(t, 20 + i), shine=i * 0.3)
    n = 10.4 * ease_out(prog(lt, 0.2, 2.4))
    cam_move(lt, [(0, 540, 1240, 1.2), (3.6, 560, 1240, 1.3)])
    hud(lambda im, lt=lt, n=n: st(im, 330, f"+{n:.1f} GW", 130, C["yellow"], at=0.1, lt=lt, rot=2))
    return img


def back_out_s(u):
    return craft.back_out(u, 1.4)


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.2, _s3b)])


# ---------------------------------------------------------------- 4 solar + batteries = 76%
def _s4a(t, lt):   # close two-shot: panel and battery buddy high-five
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    p = move(lt, 0.6, 0.9, 0, 1)
    ex, op = face_at(lt, [(0, "happy"), (1.4, "joy")], t=t, seed=14)
    draw_panel(d, 330 + 40 * p, 1500, 1.2, 0.3, t, open_=op, expr=ex, look=(0.6, 0))
    by = 1260 - 30 * abs(math.sin(lt * 3)) * (lt > 1.4)
    shadow(d, 660 - 40 * p, 1500, 220, 30, col=SOL["ground_d"])
    draw_battery(d, 660 - 40 * p, by, 200, 0.3 + 0.7 * ease_in_out(prog(lt, 0.4, 2.0)))
    if lt > 1.4:
        draw_eyes(d, 660 - 40 * p - 40, by - 4, 12, open_=1.0, expr="joy", gap=70)
    if 1.35 < lt < 1.8:
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.5
            LN(d, [(500 + math.cos(a) * 50, 1100 + math.sin(a) * 50), (500 + math.cos(a) * 95, 1100 + math.sin(a) * 95)], C["yellow"], 10)
    fg_blur(img, "grass", -80, 1600, 420, 220, col=(70, 120, 60), seed=11)
    cam_move(lt, [(0, 520, 1250, 1.4), (3.6, 520, 1260, 1.5)])
    hud(lambda im, lt=lt: st(im, 330, "SOLAR + BATTERIES", 96, C["white"], at=0.15, lt=lt))
    return img


def _s4b(t, lt):   # stacked share bar fills to 76%
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    f = 0.76 * ease_out(prog(lt, 0.2, 2.0))
    draw_share_bar(d, 120, 980, 760, 160, f, label=f"{int(round(f * 100))}%")
    text_center(d, 500, 1220, "OF ALL NEW POWER CAPACITY", 40)
    text_center(d, 500, 1280, "JAN-SEP 2026", 40, fill=(150, 120, 100))
    for i in range(3):
        draw_panel(d, 200 + i * 150, 880, 0.45, 0.2, t, face=False, shine=i * 0.4)
    draw_battery(d, 700, 780, 150, 0.8)
    cam_move(lt, [(0, 500, 1080, 1.15), (4.0, 500, 1080, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "76% OF NEW POWER", 104, C["yellow"], at=1.9, lt=lt, rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.7, _s4b)])


# ---------------------------------------------------------------- 5 Texas 6.6 GW, Arizona biggest quarter
def _s5a(t, lt):   # high angle on Texas: panels rain in and land, counter to 6.6
    img = vgrad(SW, SH, (214, 236, 250), (236, 246, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    eTX, oTX = face_at(lt, [(0, "happy"), (2.4, "joy")], t=t, seed=15)
    draw_state(d, "TEXAS", 520, 1060, 330, fill=SOL["tx"], face=True, open_=oTX, expr=eTX, lsize=56)
    for i in range(7):
        t0 = 0.2 + i * 0.32
        u = prog(lt, t0, 0.5)
        if u <= 0: continue
        x = 300 + (i * 137) % 440
        y = 900 + (i * 91) % 300 - 700 * (1 - ease_in_out(u))
        draw_panel(d, x, y, 0.32, 0.2, t, face=False, shine=i * 0.2)
    n = 6.6 * ease_out(prog(lt, 0.2, 2.4))
    cam_move(lt, [(0, 520, 1050, 1.12), (4.3, 520, 1040, 1.24)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"TEXAS +{n:.1f} GW", 100, SOL["tx"], fg=C["white"], at=0.1, lt=lt),
                                st(im, 500, "MOST OF ANY STATE", 70, C["white"], at=1.8, lt=lt, rot=2)))
    return img


def _s5b(t, lt):   # Arizona with a winner's ribbon, the sun beaming
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    draw_sun(d, 820, 600, 110, t, open_=blink(t, 16), expr="joy" if lt > 1.0 else "happy")
    sq = squash(lt, 0.8, 0.12)
    eA, oA = face_at(lt, [(0, "happy"), (0.8, "joy")], t=t, seed=17)
    shadow(d, 470, 1530, 380, 34, col=SOL["ground_d"])
    draw_state(d, "ARIZONA", 470, 1260, 270, fill=SOL["az"], face=True, open_=oA, expr=eA, squash=sq, lsize=48)
    rp = pop(prog(lt, 0.9, 0.4))
    if rp > 0.05:
        E(d, 650, 1080, 70 * rp, 70 * rp, C["yellow"], 6)
        text_center(d, 650, 1080, "#1", int(50 * rp))
        poly(d, [(620, 1140), (600, 1240), (640, 1210), (660, 1240), (680, 1140)], (240, 90, 90), 5)
    cam_move(lt, [(0, 520, 1180, 1.45), (4.5, 520, 1160, 1.6)])
    hud(lambda im, lt=lt: st(im, 330, "ARIZONA'S BIGGEST QUARTER", 74, C["yellow"], at=0.4, lt=lt, rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (4.4, _s5b)])


# ---------------------------------------------------------------- 6 eight states beat 2025
EIGHT = ["ARIZONA", "ILLINOIS", "MICHIGAN", "OKLAHOMA", "OREGON", "ALABAMA", "WASHINGTON", "TENNESSEE"]


def _s6a(t, lt):   # Oregon and Alabama wave from opposite sides
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    wv = math.sin(lt * 5) * 0.03
    eO, oO = face_at(lt, [(0, "happy"), (1.2, "joy")], t=t, seed=18)
    eL, oL = face_at(lt, [(0, "happy"), (1.6, "joy")], t=t, seed=19)
    shadow(d, 290, 1430, 280, 30, col=SOL["ground_d"]); shadow(d, 720, 1430, 260, 30, col=SOL["ground_d"])
    draw_state(d, "OREGON", 290, 1240 - 20 * abs(math.sin(lt * 3)), 180, fill=SOL["ore"], face=True, open_=oO, expr=eO, lsize=36)
    draw_state(d, "ALABAMA", 720, 1240 - 20 * abs(math.sin(lt * 3 + 1.5)), 180, fill=SOL["al"], face=True, open_=oL, expr=eL, lsize=36)
    draw_dashed(d, (420, 1080), (620, 1080), ease_in_out(prog(lt, 0.4, 1.4)), INK, 8)
    cam_move(lt, [(0, 510, 1200, 1.08), (3.4, 510, 1200, 1.16)])
    hud(lambda im, lt=lt: st(im, 330, "OREGON TO ALABAMA", 92, C["white"], at=0.15, lt=lt))
    return img


def _s6b(t, lt):   # top-down scoreboard: 8 state tiles pop with check marks
    img = NAVY.copy(); d = ImageDraw.Draw(img)
    for i, name in enumerate(EIGHT):
        u = pop(prog(lt, 0.2 + i * 0.3, 0.35))
        if u < 0.02: continue
        x = 290 + (i % 2) * 400; y = 760 + (i // 2) * 200
        w, h = 180 * u, 72 * u
        d.rounded_rectangle([S(x - w), S(y - h), S(x + w), S(y + h)], radius=S(24), fill=C["white"], outline=INK, width=int(S(6)))
        if u > 0.6:
            text_center(d, x - 20, y, name, 34)
            E(d, x + 150, y, 26, 26, GREEN_STK, 4)
            LN(d, [(x + 137, y), (x + 148, y + 12), (x + 165, y - 12)], C["white"], 7)
    cam_move(lt, [(0, 490, 1060, 1.1), (4.5, 490, 1060, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "8 STATES BEAT 2025", 100, C["yellow"], at=0.1, lt=lt, rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.5, _s6b)])


# ---------------------------------------------------------------- 7 rooftops slowed, capacity to double
def _s7a(t, lt):   # house with rooftop panels, a slow snail-paced arrow
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    draw_sun(d, 860, 520, 90, t, open_=blink(t, 21))
    draw_house(d, 470, 1460, 1.25, panels=0.5 + 0.5 * ease_out(prog(lt, 0.4, 2.6)), t=t)
    ax = 250 + 90 * ease_in_out(prog(lt, 0.3, 3.5))
    LN(d, [(140, 860), (ax, 860)], (240, 110, 90), 18)
    poly(d, [(ax, 820), (ax + 60, 860), (ax, 900)], (240, 110, 90), 5)
    text_center(d, 250, 930, "SLOWER", 36, fill=(200, 80, 70))
    fg_blur(img, "leaves", 760, 1500, 420, 320, col=(60, 110, 60), seed=21)
    cam_move(lt, [(0, 480, 1260, 1.5), (4.0, 470, 1240, 1.62)])
    hud(lambda im, lt=lt: st(im, 330, "HOME ROOFTOPS SLOWED", 84, C["white"], at=0.2, lt=lt))
    return img


def _s7b(t, lt):   # line chart doubling over five years
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_line_chart(d, 200, 820, 640, 560, ease_in_out(prog(lt, 0.3, 3.0)))
    for i, yr in enumerate(("NOW", "+5 YRS")):
        text_center(d, 200 + 640 * i, 1440, yr, 38, fill=(150, 120, 100))
    if lt > 3.3:
        draw_sun(d, 820, 700, 60 * pop(prog(lt, 3.3, 0.4)), t, expr="joy")
    cam_move(lt, [(0, 520, 1100, 1.15), (4.6, 520, 1080, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "2X IN 5 YEARS", 116, C["yellow"], at=0.6, lt=lt, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (4.0, _s7b)])


# ---------------------------------------------------------------- 8 humor: panels clock in, sun wears a staff badge
def s8(t, lt):
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    draw_sun(d, 540, 640, 130, t, open_=blink(t, 25), expr="joy" if lt > 2.2 else "happy", badge=ease_out(prog(lt, 1.6, 0.6)))
    hat = ease_out(prog(lt, 0.3, 0.9))
    solar_rows(d, t, rows=2, y0=1320, s=0.85, tilt=0.0, seed=26, n=4, x0=170, dx=240, hat=hat, look=(0, -0.8))
    fg_blur(img, "grass", -40, 1640, 460, 200, col=(80, 120, 60), seed=27)
    cam_move(lt, [(0, 540, 1080, 1.12), (4.9, 540, 1120, 1.26)])
    hud(lambda im, lt=lt: st(im, 330, "SUNSHINE AT WORK", 100, GREEN_STK, fg=C["white"], at=0.1, lt=lt))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img = solar_bg().copy(); d = ImageDraw.Draw(img)
    # crown settled on Texas, then lifts back toward the hook position in the last moments (loop)
    u = 1 - ease_in_out(prog(lt, 2.4, 0.8)) * 0.55
    podium_world(img, d, t, 10.0, hop_u=u)
    fg_blur(img, "grass", -60, 1580, 460, 220, col=(70, 120, 60), seed=3)
    cam_move(lt, [(0, 520, 1060, 1.36), (2.9, 540, 1080, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep031/timing.json"))["starts"]
    SFX = [(0.95, "pop"), (st_[1] + 1.7, "pop"), (st_[2] + 2.8 + 2.05, "sparkle"), (st_[3] + 0.95, "tick"),
           (st_[3] + 3.2 + 0.5, "pop"), (st_[4] + 1.45, "pop"), (st_[4] + 3.7 + 2.0, "sparkle"), (st_[5] + 4.4 + 1.0, "pop"),
           (st_[6] + 3.5 + 0.3, "pop"), (st_[7] + 4.0 + 3.35, "sparkle"), (st_[8] + 1.7, "boing")]
    run2("ep031", "us_solar_300gw_texas", LINES, SCENES, sfx=SFX, seed=31)
