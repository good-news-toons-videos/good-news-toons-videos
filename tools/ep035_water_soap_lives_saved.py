"""Episode 035: WHO report (183 countries): better water, sanitation and hygiene saved an estimated 3.8 million lives
since 2000 (285,000 in 2023); WASH-linked deaths nearly halved 2000-2023; India 894,054 -> 372,327 and 65% of lives saved.
Sources: Daily Tribune (Dec 13, 2026), Down To Earth (Dec 9, 2026). Refs: refs/episodes/ep035.md"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_water import *
from cast_health import draw_crowd, draw_token, draw_germ, draw_poof, draw_hand
from epcommon import st, mascot_track, calendar, sparkles, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Clean water and soap have saved 3.8 million lives.",
    "That's the finding of a new World Health Organization report, covering 183 countries.",
    "Since the year 2000, better water, toilets and hygiene saved an estimated 3.8 million lives, including 285,000 in 2023 alone.",
    "Deaths linked to unsafe water and sanitation nearly halved between 2000 and 2023.",
    "The main dangers are diarrhoeal diseases and respiratory infections, which hit children under five hardest, about one in three of these deaths.",
    "India saw one of the biggest changes. Its yearly toll fell by more than half, from about 894,000 to about 372,000.",
    "India alone accounts for 65 percent of all the lives saved.",
    "As the W.H.O. chief put it, safe water, toilets and soap have saved millions of lives.",
    "There's more to do. About 1.2 million deaths in 2023 were still linked to unsafe water. But the trend is heading the right way.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]
TILE = (226, 240, 248)


def bathroom():
    img = vgrad(SW, SH, (232, 246, 252), (206, 232, 244)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(7):
        for j in range(6):
            d.rectangle([S(i * 160), S(200 + j * 160), S(i * 160 + 156), S(200 + j * 160 + 156)], fill=TILE)
    d.rectangle([0, S(1380), SW, SH], fill=(170, 200, 214))
    return img, d


def hands_wash(d, x, y, t, s=1.0):
    """two hands rubbing under the tap with suds (pure function of t)."""
    rub = math.sin(t * 9) * 18 * s
    draw_hand(d, x - 70 * s + rub, y, 1.3 * s, 1, skin=(198, 140, 100), sleeve=(90, 170, 240))
    draw_hand(d, x + 70 * s - rub, y + 10 * s, 1.3 * s, -1, skin=(198, 140, 100), sleeve=(90, 170, 240))
    for i in range(7):
        u = (t * 0.7 + i / 7) % 1.0
        r = (10 + 12 * rnd(95, i)) * s * min(1, 5 * (1 - u))
        if r > 1:
            E(d, x - 90 * s + rnd(96, i) * 180 * s, y - 20 * s - u * 120 * s, r, r, (245, 252, 255), 3)


# ---------------------------------------------------------------- 0 hook
def _s0a(t, lt):
    img, d = bathroom()
    d.chord([S(250), S(1150), S(830), S(1420)], 0, 180, fill=(250, 252, 255), outline=INK, width=int(S(7)))
    draw_tap(d, 540, 840, 1.5, t=t)
    hands_wash(d, 540, 1120, t)
    cam_move(lt, [(0, 540, 1050, 1.25), (2.3, 540, 1060, 1.36)])
    hud(lambda im, lt=lt: st(im, 340, "3.8 MILLION LIVES", 108, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):
    img, d = bathroom()
    shadow(d, 420, 1382, 220, 22, col=(150, 180, 196))
    draw_droplet(d, 420, 1380, 2.0, open_=blink(t, 2), arms=0.5 + 0.5 * math.sin(lt * 5), t=t, expr="joy" if lt > 0.5 else "happy")
    draw_soap(d, 760, 1300, 1.3, t=t)
    cam_move(lt, [(0, 560, 1150, 1.3), (2.0, 560, 1140, 1.4)])
    hud(lambda im, lt=lt: st(im, 340, "3.8 MILLION LIVES", 108, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.3, _s0b)])


# ---------------------------------------------------------------- 1 WHO report, 183 countries
def _s1a(t, lt):
    img = vgrad(SW, SH, (220, 236, 250), (190, 214, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    y = 1000 + 100 * (1 - ease_out(prog(lt, 0.0, 0.6)))
    d.rounded_rectangle([S(280 + 12), S(y - 420 + 16), S(800 + 12), S(y + 420 + 16)], radius=S(24), fill=INK)
    d.rounded_rectangle([S(280), S(y - 420), S(800), S(y + 420)], radius=S(24), fill=(252, 252, 255), outline=INK, width=int(S(8)))
    draw_globe(d, 540, y - 200, 120, t=t)
    for i in range(6):
        LN(d, [(340, y + 20 + i * 60), (740 - 80 * (i % 2), y + 20 + i * 60)], (190, 200, 220), 14)
    cam_move(lt, [(0, 540, 1000, 1.15), (3.0, 540, 990, 1.26)])
    hud(lambda im, lt=lt: st(im, 340, "NEW WHO REPORT", 104, C["white"], at=0.2, lt=lt, rot=-2))
    return img


def _s1b(t, lt):
    img = vgrad(SW, SH, (40, 70, 140), (80, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_globe(d, 540, 1000, 360, t=t)
    n = int(18 * ease_out(prog(lt, 0.2, 2.0)))
    for i in range(n):
        a = rnd(30, i) * 2 * math.pi; r = 300 * math.sqrt(rnd(31, i))
        E(d, 540 + math.cos(a) * r, 1000 + math.sin(a) * r * 0.9, 12, 12, C["pink"], 4)
    cam_move(lt, [(0, 540, 1000, 1.1), (2.9, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: st(im, 340, "183 COUNTRIES", 112, YEL, at=0.1, lt=lt, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.9, _s1b)])


# ---------------------------------------------------------------- 2 water, toilets, hygiene -> 3.8M since 2000; 285,000 in 2023
def _s2a(t, lt):
    img, d = bathroom()
    p1, p2, p3 = (pop(prog(lt, a, 0.35)) for a in (0.9, 1.7, 2.6))
    if p1 > 0.02:
        draw_tap(d, 300, 900, 1.1 * p1, t=t)
    if p2 > 0.02:
        draw_toilet(d, 560, 1380, 1.2 * p2)
    if p3 > 0.02:
        draw_soap(d, 820, 1250, 0.95 * p3, t=t)
    cam_move(lt, [(0, 560, 1050, 1.08), (4.3, 560, 1060, 1.16)])
    def hudf(im, lt=lt):
        st(im, 330, "SINCE 2000", 110, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 490, "WATER + TOILETS + SOAP", 70, YEL, at=1.0, lt=lt, rot=2)
    hud(hudf)
    return img


def _s2b(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    lit = int(40 * ease_out(prog(lt, 0.2, 2.4)))
    draw_crowd(d, 540, 1050, 8, 5, 110, 1.0, t=t, lit=lit, grey=0.0, seed=3)
    n = int(3_800_000 * ease_out(prog(lt, 0.2, 2.4)))
    cam_move(lt, [(0, 540, 1040, 1.08), (3.3, 540, 1040, 1.16)])
    hud(lambda im, lt=lt, n=n: st(im, 340, f"~{n:,} LIVES", 100, GREEN, fg=C["white"], at=0.1, lt=lt, rot=-2))
    return img


def _s2c(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 540, 960, lt, (255, 236, 214), n=14, speed=0.25)
    calendar(img, 540, 900, "IN", "2023", prog(lt, 0.0, 0.5), col=(120, 170, 230), w=400, h=360)
    shadow(d, 830, 1352, 160, 18, col=(236, 214, 186))
    draw_droplet(d, 830, 1350, 1.2, open_=blink(t, 3), arms=0.6 + 0.4 * math.sin(lt * 5), t=t, expr="joy")
    cam_move(lt, [(0, 560, 1000, 1.1), (3.3, 560, 1000, 1.18)])
    hud(lambda im, lt=lt: st(im, 340, "285,000 IN ONE YEAR", 92, YEL, at=0.3, lt=lt, rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.2, _s2b), (7.6, _s2c)])


# ---------------------------------------------------------------- 3 nearly halved 2000 -> 2023
def s3(t, lt):
    img = vgrad(SW, SH, (236, 246, 255), (214, 232, 248)).convert("RGBA"); d = ImageDraw.Draw(img)
    g = ease_out(prog(lt, 0.2, 0.8))
    h2 = 1 - 0.48 * ease_in_out(prog(lt, 1.6, 1.6))
    draw_bars(d, 300, 1350, [g, g * h2], ["2000", "2023"], w=200, gap=130, hmax=640, cols=((190, 196, 214), (61, 190, 110)), size=52)
    if lt > 3.0:
        c = ease_out(prog(lt, 3.0, 0.5))
        ax, ay = 430 + 200 * c, 650 + 240 * c                 # a proper down-arrow (QA: the bare slash read as a mark)
        LN(d, [(430, 650), (ax, ay)], C["pink"], 16)
        poly(d, [(ax + 26, ay + 30), (ax - 40, ay + 8), (ax + 8, ay - 40)], C["pink"], 5)
    cam_move(lt, [(0, 560, 1050, 1.12), (6.0, 560, 1040, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "NEARLY HALVED", 116, GREEN, fg=C["white"], at=2.6, lt=lt, rot=-2))
    return img


# ---------------------------------------------------------------- 4 the dangers; children under five
def _s4a(t, lt):
    img = vgrad(SW, SH, (236, 246, 255), (214, 232, 248)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i, (x, y) in enumerate([(330, 900), (760, 980), (520, 1180)]):
        fade = ease_in_out(prog(lt, 2.6 + 0.3 * i, 0.8))
        draw_germ(d, x, y + 10 * math.sin(lt * 2 + i), 2.0, t=t, fade=fade, open_=blink(t, 20 + i), ang=0.3 * i)
        draw_poof(d, x, y, prog(lt, 2.6 + 0.3 * i, 0.8))
    if lt > 2.2:
        draw_soap(d, 540 + 300 * math.sin(lt * 1.2), 1350, 1.1, t=t)
    cam_move(lt, [(0, 540, 1050, 1.1), (4.4, 540, 1050, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "DIARRHOEAL DISEASES", 84, C["white"], at=0.6, lt=lt, rot=-2)
        st(im, 480, "RESPIRATORY INFECTIONS", 70, YEL, at=1.9, lt=lt, rot=2)
    hud(hudf)
    return img


def _s4b(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    hl = pop(prog(lt, 1.6, 0.4))
    craft.motes(d, t, seed=43, n=12, area=(0, 500, 1080, 1350), col=(255, 236, 200), drift=14)
    for i, x in enumerate((330, 540, 750)):
        s_ = 1.8 if i == 1 else 1.6
        if i == 1 and hl > 0.05:
            glow(img, x, 1000, 170 * hl, col=(255, 220, 120), a=120)
        draw_token(d, x, 980 + 8 * math.sin(lt * 2.4 + i), s_, skin=[(198, 140, 100), (240, 190, 150), (150, 100, 70)][i], shirt=[(90, 170, 240), (255, 140, 50), (61, 190, 110)][i],
                   grey=0.0 if i == 1 else 0.35)
    cam_move(lt, [(0, 540, 1050, 1.15), (4.2, 540, 1040, 1.25)])
    def hudf(im, lt=lt):
        st(im, 330, "CHILDREN UNDER 5", 104, YEL, at=0.2, lt=lt, rot=-2)
        st(im, 1260, "ABOUT 1 IN 3", 92, C["white"], at=1.6, lt=lt, rot=2, cx=560)
    hud(hudf)
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (4.4, _s4b)])


# ---------------------------------------------------------------- 5 India: 894,000 -> 372,000
def _s5a(t, lt):
    img = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA"); d = ImageDraw.Draw(img)
    pts = draw_india(d, 540, 1020, 640)
    sparkles(d, t, 540, 1000, 300, n=6) if lt > 1.0 else None
    cam_move(lt, [(0, 540, 1020, 1.05), (3.6, 540, 1000, 1.16)])
    hud(lambda im, lt=lt: st(im, 330, "INDIA", 140, YEL, at=0.1, lt=lt, rot=-3))
    return img


def _s5b(t, lt):
    img = vgrad(SW, SH, (236, 246, 255), (214, 232, 248)).convert("RGBA"); d = ImageDraw.Draw(img)
    g = ease_out(prog(lt, 0.1, 0.6))
    h2 = 1 - 0.584 * ease_in_out(prog(lt, 1.0, 1.6))
    draw_bars(d, 300, 1350, [g, g * h2], ["2000", "2023"], w=200, gap=130, hmax=520, cols=((190, 196, 214), (61, 190, 110)), size=52)
    v2 = int(894_000 - (894_000 - 372_000) * ease_in_out(prog(lt, 1.0, 1.6)))
    cam_move(lt, [(0, 560, 1050, 1.1), (3.8, 560, 1040, 1.18)])
    def hudf(im, lt=lt, v2=v2):
        st(im, 330, "~894,000", 104, C["white"], at=0.2, lt=lt, rot=-2)
        st(im, 480, f"\u2192 ~{v2:,}", 92, GREEN, fg=C["white"], at=1.0, lt=lt, rot=2)
    hud(hudf)
    return img


def _s5c(t, lt):   # a village tap, kids washing hands
    img = vgrad(SW, SH, (255, 226, 180), (255, 206, 150)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1380), SW, SH], fill=(214, 160, 110))
    d.rounded_rectangle([S(500), S(860), S(580), S(1380)], radius=S(10), fill=(150, 160, 176), outline=INK, width=int(S(6)))
    draw_tap(d, 640, 940, 1.0, t=t)
    craft.motes(d, t, seed=41, n=14, area=(0, 500, 1080, 1350), col=(255, 250, 230), drift=16)
    for i, (x, f) in enumerate([(380, 1), (800, -1)]):
        draw_person(d, x, 1420, 1.25, 0, f, body=[(255, 110, 150), (90, 170, 240)][i], skin=[(150, 100, 70), (198, 140, 100)][i], arms_up=0.15 * (1 + math.sin(lt * 6 + i)))
    cam_move(lt, [(0, 600, 1150, 1.2), (2.8, 600, 1140, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "MORE THAN HALF", 104, YEL, at=0.1, lt=lt, rot=-2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (2.7, _s5b), (6.9, _s5c)])


# ---------------------------------------------------------------- 6 India = 65% of lives saved
def s6(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 560, 1000, lt, (255, 236, 214), n=14, speed=0.25)
    draw_pie(d, 560, 1000, 300, 0.65 * ease_out(prog(lt, 0.4, 2.2)))
    cam_move(lt, [(0, 560, 1000, 1.1), (4.6, 560, 1000, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "65% OF LIVES SAVED", 96, GREEN, fg=C["white"], at=1.2, lt=lt, rot=-2)
        st(im, 480, "INDIA ALONE", 80, YEL, at=0.3, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 7 the WHO chief's line
def s7(t, lt):
    img = vgrad(SW, SH, (220, 236, 250), (190, 214, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    y = 1040 + 100 * (1 - ease_out(prog(lt, 0.0, 0.6)))
    d.rounded_rectangle([S(170 + 12), S(y - 330 + 16), S(910 + 12), S(y + 330 + 16)], radius=S(40), fill=INK)
    d.rounded_rectangle([S(170), S(y - 330), S(910), S(y + 330)], radius=S(40), fill=(252, 252, 255), outline=INK, width=int(S(8)))
    text_center(d, 250, y - 250, "\u201c", 220, fill=(61, 190, 110))
    for i, (fn, x) in enumerate([("tap", 330), ("toilet", 540), ("soap", 750)]):
        p = pop(prog(lt, 0.6 + 0.6 * i, 0.35))
        if p < 0.02:
            continue
        if fn == "tap":
            draw_tap(d, x + 40, y - 20, 0.7 * p, t=t)
        elif fn == "toilet":
            draw_toilet(d, x, y + 230, 0.65 * p)
        else:
            draw_soap(d, x, y + 120, 0.7 * p, t=t)
    cam_move(lt, [(0, 540, 1040, 1.12), (6.0, 540, 1040, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "SAVED MILLIONS OF LIVES", 82, YEL, at=2.6, lt=lt, rot=-2))
    return img


# ---------------------------------------------------------------- 8 more to do; trend heading the right way
def _s8a(t, lt):
    img = vgrad(SW, SH, (255, 226, 180), (255, 206, 150)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1380), SW, SH], fill=(214, 160, 110))
    ext = ease_in_out(prog(lt, 0.3, 3.0))
    d.rounded_rectangle([S(120), S(1300), S(120 + 560 * ext), S(1350)], radius=S(20), fill=(150, 160, 176), outline=INK, width=int(S(6)))
    draw_person(d, 160 + 560 * ext, 1420, 1.5, lt * 4, -1, body=(255, 140, 50), arms_up=0.2, hat=None)
    cam_move(lt, [(0, 540, 1150, 1.15), (4.4, 560, 1140, 1.24)])
    def hudf(im, lt=lt):
        st(im, 330, "MORE TO DO", 116, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 480, "~1.2 MILLION IN 2023", 76, YEL, at=1.6, lt=lt, rot=2)
    hud(hudf)
    return img


def _s8b(t, lt):
    img = vgrad(SW, SH, (236, 246, 255), (214, 232, 248)).convert("RGBA"); d = ImageDraw.Draw(img)
    x0, y0, w, h = 200, 700, 680, 600
    LN(d, [(x0, y0), (x0, y0 + h), (x0 + w, y0 + h)], INK, 8)
    u = ease_in_out(prog(lt, 0.2, 2.6))
    pts = [(x0 + w * i / 20, y0 + 80 + (h - 200) * (i / 20) ** 0.9) for i in range(int(20 * u) + 1)]
    if len(pts) > 1:
        LN(d, pts, GREEN, 16)
        ex, ey = pts[-1]
        E(d, ex, ey, 16, 16, GREEN, 5)
    craft.motes(d, t, seed=42, n=14, area=(0, 500, 1080, 1350), col=(255, 255, 255), drift=16)
    text_center(d, x0, y0 + h + 50, "2000", 44); text_center(d, x0 + w, y0 + h + 50, "2023", 44)
    draw_droplet(d, 740, 900, 1.0, open_=blink(t, 5), arms=0.5 + 0.5 * math.sin(lt * 5), t=t, expr="joy")
    cam_move(lt, [(0, 540, 1050, 1.1), (5.0, 540, 1040, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "HEADING THE RIGHT WAY", 82, GREEN, fg=C["white"], at=1.0, lt=lt, rot=-2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (4.6, _s8b)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, d = bathroom()
    d.chord([S(250), S(1150), S(830), S(1420)], 0, 180, fill=(250, 252, 255), outline=INK, width=int(S(7)))
    draw_tap(d, 540, 840, 1.5, t=t)
    hands_wash(d, 540, 1120, t)
    cam_move(lt, [(0, 540, 1060, 1.36), (2.4, 540, 1050, 1.25)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (3, [(0.0, "rest", "thinking"), (2.7, "cheer", "excited")], {}),
        (6, [(0.0, "point", "happy"), (2.0, "cheer", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep035/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 0.3, "pop"), (st_[1] + 3.1, "pop"), (st_[2] + 1.0, "pop"), (st_[2] + 1.8, "pop"), (st_[2] + 2.7, "pop"),
           (st_[2] + 4.4, "tick"), (st_[2] + 7.9, "pop"), (st_[3] + 2.7, "sparkle"), (st_[4] + 2.8, "pop"), (st_[4] + 6.0, "pop"),
           (st_[5] + 0.3, "pop"), (st_[5] + 3.8, "tick"), (st_[6] + 1.3, "sparkle"), (st_[7] + 0.7, "pop"), (st_[7] + 1.3, "pop"),
           (st_[7] + 1.9, "pop"), (st_[8] + 1.8, "pop"), (st_[8] + 5.6, "sparkle"), (st_[9] + 0.2, "pop")]
    run2("ep035", "water_toilets_soap_lives_saved", LINES, SCENES, sfx=SFX, seed=35, mascot=MASCOT)
