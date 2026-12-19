"""Episode 036: MacKenzie Scott gives Feeding America $1 billion in unrestricted funds for its 250+ food banks plus $75 million
for the national organization (announced Dec 15, 2026) - the largest gift in Feeding America's history.
Sources: AP via WSB-TV (Dec 15, 2026), ABC7 (Dec 16, 2026), Philadelphia Inquirer / NYT (Dec 16, 2026).
Refs: refs/episodes/ep036.md. No real person is drawn (the donor appears only as a gift box)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_food import *
from cast_outback import draw_gift
from cast_cave import draw_podium
from cast_solar import draw_crown
from epcommon import st, mascot_track, calendar, sparkles, draw_us, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "One billion dollars just landed at America's food banks.",
    "Philanthropist MacKenzie Scott gave Feeding America a billion dollars for its food banks, plus 75 million for the national group.",
    "It's the biggest gift in Feeding America's history, and Scott's largest publicly disclosed gift ever.",
    "The billion is unrestricted. More than 250 food banks can spend it on whatever their communities need most.",
    "Those food banks work with about 60,000 local partners, like food pantries and meal programs.",
    "In Los Angeles, the regional food bank gets 8.5 million dollars. It says that's about 24 million more meals.",
    "New York's City Harvest gets 8.5 million too. It counted more than 45 million visits to pantries and soup kitchens in 2025.",
    "Feeding America's CEO said the size of this gift recognizes the size of the challenge.",
    "Scott has now given away more than 26 billion dollars since 2019.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]
LOT = (196, 200, 210)


def street():
    img = vgrad(SW, SH, (150, 210, 250), (222, 242, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1380), SW, SH], fill=LOT)
    for i in range(8):
        d.rectangle([S(i * 150 + 20), S(1470), S(i * 150 + 100), S(1482)], fill=(250, 250, 250))
    return img, d


# ---------------------------------------------------------------- 0 hook: the truck with the giant gift arrives
def _s0a(t, lt):
    img, d = street()
    draw_warehouse(d, 330, 1380, 1.2, sign="FOOD BANK")
    x = move(lt, 0.0, 1.6, 980, 760, antic=0.0)   # QA: truck + gift already in frame on frame 0
    draw_truck(d, x, 1420, 1.15, t=t, facing=-1, roll=-lt * 6 * (1 - prog(lt, 1.4, 0.3)))
    draw_gift(d, x - 40, 1180 - 4 * math.sin(lt * 6), 1.2)
    craft.motes(d, t, seed=3, n=10, area=(0, 300, 1080, 1300), col=(255, 255, 255), drift=10)
    cam_move(lt, [(0, 560, 1150, 1.2), (2.4, 560, 1160, 1.3)])
    hud(lambda im, lt=lt: st(im, 340, "$1 BILLION!", 128, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):   # the gift pops open: confetti over the food bank
    img, d = street()
    draw_warehouse(d, 540, 1380, 1.6, sign="FOOD BANK")
    op = ease_out(prog(lt, 0.2, 0.5))
    draw_gift(d, 560, 1300 - 20 * op, 1.6, open_=op)
    if lt > 0.3:
        draw_confetti(d, lt, 0.3, n=50, seed=6)
    cam_move(lt, [(0, 560, 1120, 1.3), (1.9, 560, 1100, 1.4)])
    hud(lambda im, lt=lt: st(im, 340, "$1 BILLION!", 128, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.3, _s0b)])


# ---------------------------------------------------------------- 1 $1B for food banks + $75M national group
def _s1a(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (255, 236, 214), n=14, speed=0.25)
    a = ease_out(prog(lt, 0.2, 0.6)); b = ease_out(prog(lt, 2.6, 0.6))
    if a > 0:
        draw_gift(d, 370, 1200 + 120 * (1 - a), 1.75 * a + 0.01)
    if b > 0:
        draw_gift(d, 800, 1260 + 120 * (1 - b), 1.2 * b + 0.01, col=(90, 170, 240), ribbon=(255, 236, 150))
    cam_move(lt, [(0, 560, 1080, 1.1), (4.2, 560, 1080, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "$1B FOR FOOD BANKS", 96, YEL, at=0.3, lt=lt, rot=-2)
        st(im, 490, "+ $75M NATIONAL GROUP", 72, C["white"], at=2.6, lt=lt, rot=2)
    hud(hudf)
    return img


def _s1b(t, lt):   # food banks across the US
    img = vgrad(SW, SH, (150, 206, 240), (110, 180, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_us(d, 540, 1000, 780)
    n = int(40 * ease_out(prog(lt, 0.2, 2.8)))
    for i in range(n):
        u, v = 0.1 + 0.72 * rnd(70, i), 0.18 + 0.42 * rnd(71, i)
        draw_heart(d, 540 - 390 + u * 780, 1000 - 226 + v * 452 + 6 * math.sin(lt * 3 + i), 20)   # QA: draw_heart takes a px radius; 0.25 was invisible
    cam_move(lt, [(0, 540, 1000, 1.05), (4.3, 540, 1000, 1.12)])
    hud(lambda im, lt=lt: st(im, 330, "FEEDING AMERICA", 104, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (4.3, _s1b)])


# ---------------------------------------------------------------- 2 the biggest gift ever
def s2(t, lt):
    img = vgrad(SW, SH, (60, 60, 120), (110, 90, 170)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 560, 950, lt, (130, 110, 190), n=16, speed=0.3)
    draw_podium(d, 560, 1400, 1.8)
    land = move(lt, 0.2, 0.8, -400, 0, antic=0.0)
    draw_gift(d, 560, 1060 + land, 1.8)
    if lt > 1.2:
        draw_crown(d, 560, 830 + land, 1.1, rot=0.1 * math.sin(lt * 2))
    if lt > 1.0:
        sparkles(d, t, 560, 950, 330, n=8)
    shake(lt, 1.0, amp=6)
    cam_move(lt, [(0, 560, 1080, 1.12), (6.0, 560, 1060, 1.25)])
    def hudf(im, lt=lt):
        st(im, 330, "BIGGEST GIFT EVER", 100, YEL, at=0.9, lt=lt, rot=-2)
        st(im, 490, "IN FEEDING AMERICA\u2019S HISTORY", 66, C["white"], at=1.7, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 3 unrestricted; 250+ food banks
def _s3a(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    op = ease_in_out(prog(lt, 0.6, 1.2))
    draw_gift(d, 560, 1250, 2.4, open_=op)
    if op > 0.5:
        sparkles(d, t, 560, 950, 300, n=6)
    cam_move(lt, [(0, 560, 1080, 1.15), (3.4, 560, 1080, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "NO STRINGS ATTACHED", 92, GREEN, fg=C["white"], at=0.3, lt=lt, rot=-2))
    return img


def _s3b(t, lt):
    img = vgrad(SW, SH, (150, 210, 250), (222, 242, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    n = int(30 * ease_out(prog(lt, 0.1, 2.6)))
    for i in range(n):
        c, r = i % 5, i // 5
        sc = 0.28 * pop(prog(lt, 0.1 + 2.6 * i / 30, 0.25))
        if sc > 0.03:   # QA: a 0-scale draw left a dot before each pop
            draw_warehouse(d, 170 + c * 185, 760 + r * 120 + 4 * math.sin(lt * 3 + i * 0.7), sc)
    cnt = int(250 * ease_out(prog(lt, 0.1, 2.6)))
    cam_move(lt, [(0, 540, 1050, 1.05), (3.6, 540, 1050, 1.12)])
    hud(lambda im, lt=lt, cnt=cnt: st(im, 330, ("250+ FOOD BANKS" if cnt >= 250 else f"{cnt} FOOD BANKS"), 104, YEL, at=0.1, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.4, _s3b)])


# ---------------------------------------------------------------- 4 60,000 local partners
def s4(t, lt):
    img = vgrad(SW, SH, (150, 210, 250), (222, 242, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    cx, cy = 560, 1000
    n = int(16 * ease_out(prog(lt, 0.3, 2.4)))
    for i in range(16):
        a = 2 * math.pi * i / 16
        px, py = cx + math.cos(a) * 360, cy + math.sin(a) * 420
        u = clamp(n - i)
        if u <= 0:
            continue
        LN(d, [(cx, cy), (cx + (px - cx) * u, cy + (py - cy) * u)], (255, 255, 255), 8)
        if u >= 1:
            if i % 2:
                draw_bowl(d, px, py + 20, 0.5, t=t)
            else:
                draw_crate(d, px, py + 30, 0.45, seed=i)
    for i in range(16):   # deliveries travelling out along the spokes (keeps the hold alive)
        if clamp(n - i) >= 1:
            a = 2 * math.pi * i / 16
            u = (lt * 0.5 + i * 0.37) % 1.0
            E(d, cx + math.cos(a) * 360 * u, cy + math.sin(a) * 420 * u, 12, 12, (255, 196, 70), 3)
    draw_warehouse(d, cx, cy + 130, 0.6, sign="FOOD BANK")
    cnt = int(60000 * ease_out(prog(lt, 0.3, 2.4)))
    cam_move(lt, [(0, 560, 1000, 1.05), (5.8, 560, 1000, 1.14)])
    def hudf(im, lt=lt, cnt=cnt):
        st(im, 330, f"~{cnt:,} LOCAL PARTNERS", 80, YEL, at=0.1, lt=lt, rot=-2)
        st(im, 480, "PANTRIES + MEAL PROGRAMS", 64, C["white"], at=2.6, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 5 Los Angeles: $8.5M -> ~24M more meals
def _s5a(t, lt):
    img = vgrad(SW, SH, (255, 200, 150), (255, 236, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_skyline(d, 1200, "la", col=(240, 170, 130))
    draw_palm(d, 150, 1420, 520, t=t); draw_palm(d, 900, 1420, 460, t=t + 1)
    d.rectangle([0, S(1380), SW, SH], fill=LOT)
    draw_warehouse(d, 540, 1400, 1.1, sign="FOOD BANK")
    cam_move(lt, [(0, 540, 1100, 1.1), (3.8, 540, 1100, 1.18)])
    def hudf(im, lt=lt):
        st(im, 330, "LOS ANGELES", 112, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 490, "$8.5 MILLION", 96, YEL, at=1.5, lt=lt, rot=2)
    hud(hudf)
    return img


def _s5b(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    n = int(14 * ease_out(prog(lt, 0.2, 2.6)))
    for i in range(n):
        draw_plate(d, 560 + (i % 2) * 40 - 20, 1380 - i * 46, 1.4, seed=i)
    cnt = int(24_000_000 * ease_out(prog(lt, 0.2, 2.6)))
    cam_move(lt, [(0, 560, 1100, 1.1), (4.6, 560, 1060, 1.18)])
    hud(lambda im, lt=lt, cnt=cnt: st(im, 330, f"~{cnt:,} MEALS", 92, GREEN, fg=C["white"], at=0.1, lt=lt, rot=-2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.8, _s5b)])


# ---------------------------------------------------------------- 6 New York City Harvest: $8.5M; 45M+ visits in 2025
def _s6a(t, lt):
    img = vgrad(SW, SH, (130, 170, 230), (200, 220, 250)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_skyline(d, 1380, "ny")
    d.rectangle([0, S(1380), SW, SH], fill=LOT)
    x = move(lt, 0.2, 2.0, -300, 520, antic=0.0)
    draw_truck(d, x, 1450, 1.0, t=t, facing=1, roll=lt * 6)
    cam_move(lt, [(0, 540, 1150, 1.1), (4.6, 540, 1150, 1.18)])
    def hudf(im, lt=lt):
        st(im, 330, "NEW YORK: CITY HARVEST", 80, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 480, "$8.5 MILLION TOO", 88, YEL, at=1.6, lt=lt, rot=2)
    hud(hudf)
    return img


def _s6b(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(12):
        p = pop(prog(lt, 0.1 + 0.18 * i, 0.3))
        if p > 0.02:
            c, r = i % 4, i // 4
            draw_bowl(d, 260 + c * 190, 800 + r * 220, 0.9 * p, t=t)
    cnt = int(45_000_000 * ease_out(prog(lt, 0.1, 2.6)))
    cam_move(lt, [(0, 560, 1000, 1.08), (4.6, 560, 1000, 1.16)])
    def hudf(im, lt=lt, cnt=cnt):
        st(im, 330, (f"{cnt:,}+ VISITS" if cnt >= 45_000_000 else f"{cnt:,} VISITS"), 84, GREEN, fg=C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 1300, "IN 2025", 88, YEL, at=1.0, lt=lt, rot=2, cx=560)
    hud(hudf)
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (4.5, _s6b)])


# ---------------------------------------------------------------- 7 the CEO: size of gift recognizes size of challenge
def s7(t, lt):
    img = vgrad(SW, SH, (220, 236, 250), (190, 214, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    y = 1040 + 100 * (1 - ease_out(prog(lt, 0.0, 0.6)))
    d.rounded_rectangle([S(170 + 12), S(y - 330 + 16), S(910 + 12), S(y + 330 + 16)], radius=S(40), fill=INK)
    d.rounded_rectangle([S(170), S(y - 330), S(910), S(y + 330)], radius=S(40), fill=(252, 252, 255), outline=INK, width=int(S(8)))
    text_center(d, 250, y - 250, "\u201c", 220, fill=(61, 190, 110))
    g = 1.2 + 0.4 * ease_out(prog(lt, 0.8, 1.0))
    draw_gift(d, 400, y + 200, g)
    draw_shelves(d, 560, 860, y + 250, rows=2, seed=9)
    craft.motes(d, t, seed=17, n=12, area=(0, 400, 1080, 1500), col=(255, 255, 255), drift=14)
    cam_move(lt, [(0, 540, 1040, 1.12), (5.8, 540, 1040, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "SIZE OF THE GIFT...", 92, YEL, at=0.6, lt=lt, rot=-2)
        st(im, 480, "...SIZE OF THE CHALLENGE", 72, C["white"], at=2.6, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 8 $26B+ since 2019
def s8(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 560, 1000, lt, (255, 236, 214), n=14, speed=0.25)
    n = int(10 * ease_out(prog(lt, 0.3, 2.4)))
    cols = [(255, 110, 150), (90, 170, 240), (61, 190, 110), (255, 196, 60), (170, 110, 200)]
    for i in range(n):
        row = [0, 0, 0, 0, 1, 1, 1, 2, 2, 3][i]; pos = [0, 1, 2, 3, 0, 1, 2, 0, 1, 0][i]
        width = [4, 3, 2, 1][row]
        x = 560 + (pos - (width - 1) / 2) * 170
        gs = 0.8 * pop(prog(lt, 0.3 + 2.4 * i / 10, 0.3))
        if gs > 0.04:
            draw_gift(d, x, 1400 - row * 160, gs, col=cols[i % 5])
    calendar(img, 820, 720, "SINCE", "2019", prog(lt, 0.0, 0.5), col=(120, 170, 230), w=260, h=260)
    cnt = 1 + 25 * ease_out(prog(lt, 0.3, 2.4))
    cam_move(lt, [(0, 560, 1050, 1.1), (5.0, 560, 1040, 1.18)])
    hud(lambda im, lt=lt, cnt=cnt: st(im, 330, ("$26 BILLION+" if cnt >= 25.99 else f"${cnt:.0f} BILLION"), 104, YEL, at=0.1, lt=lt, rot=-2))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, d = street()
    draw_warehouse(d, 330, 1380, 1.2, sign="FOOD BANK")
    draw_truck(d, 980, 1420, 1.15, t=t, facing=-1)
    draw_gift(d, 940, 1180 - 4 * math.sin(lt * 6), 1.2)
    craft.motes(d, t, seed=3, n=10, area=(0, 300, 1080, 1300), col=(255, 255, 255), drift=10)
    cam_move(lt, [(0, 560, 1160, 1.3), (2.6, 560, 1150, 1.2)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (2, [(0.0, "rest", "surprised"), (1.6, "cheer", "excited")], {}),
        (5, [(0.0, "point", "happy"), (4.2, "rest", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep036/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[0] + 2.5, "sparkle"), (st_[1] + 0.4, "pop"), (st_[1] + 2.8, "pop"), (st_[2] + 1.0, "sparkle"),
           (st_[3] + 0.9, "pop"), (st_[3] + 3.6, "tick"), (st_[4] + 0.5, "pop"), (st_[5] + 0.3, "pop"), (st_[5] + 4.0, "tick"),
           (st_[6] + 0.3, "whoosh"), (st_[6] + 4.7, "pop"), (st_[7] + 0.7, "pop"), (st_[8] + 0.4, "pop"), (st_[8] + 2.8, "sparkle"),
           (st_[9] + 0.2, "pop")]
    run2("ep036", "food_banks_billion_gift", LINES, SCENES, sfx=SFX, seed=36, mascot=MASCOT)
