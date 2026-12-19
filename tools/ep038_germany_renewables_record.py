"""Episode 038: renewables cover a record 58.6% of Germany's gross electricity use in 2026 (preliminary BDEW/ZSW figures);
solar +12.6%, offshore wind +15.4%, onshore wind +5.7% (111.6 bn kWh); 307 bn kWh renewable (+6.2%); new capacity 18.7 GW
solar, 6 GW onshore, 2.4 GW offshore; IWR: grid-fed green power passed all of 2025 by Dec 9.
Sources: Clean Energy Wire (Dec 9, 2026), IWR press release via renewable-energy-industry.com (Dec 10, 2026).
Refs: refs/episodes/ep038.md"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_wind import *
from cast_solar import solar_bg, draw_panel, draw_house, draw_share_bar, draw_odometer, draw_sun, draw_crown
from cast_whale import draw_cargo_ship
from epcommon import st, mascot_track, calendar, sparkles, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Wind and sun versus coal and gas. Guess who won in Germany.",
    "Renewables covered a record 58.6 percent of Germany's electricity use in 2026, according to early figures from BDEW and ZSW.",
    "That's up about three percentage points from last year, the highest share yet.",
    "Solar power grew 12.6 percent and offshore wind 15.4 percent, while onshore wind grew 5.7 percent.",
    "Onshore wind is still the biggest single source, at 111.6 billion kilowatt-hours.",
    "This year Germany added 18.7 gigawatts of new solar, 6 gigawatts of onshore wind, and 2.4 of offshore wind.",
    "By December 9th, green power fed into the grid had already beaten all of 2025's total, according to the IWR institute.",
    "In all, renewables made 307 billion kilowatt-hours, 6.2 percent more than in 2025.",
    "As one renewable energy institute put it, more home-grown clean power means less dependence on world energy markets.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]


def big_number(d, x, y, txt, unit):
    """a big counting number on a rounded panel (pure text, so decimals read correctly)."""
    d.rounded_rectangle([S(x - 330 + 12), S(y - 170 + 16), S(x + 330 + 12), S(y + 170 + 16)], radius=S(40), fill=INK)
    d.rounded_rectangle([S(x - 330), S(y - 170), S(x + 330), S(y + 170)], radius=S(40), fill=(60, 64, 90), outline=INK, width=int(S(8)))
    text_center(d, x, y - 30, txt, 170, fill=C["white"])
    text_center(d, x, y + 110, unit, 50, fill=C["yellow"])


def field():
    img = solar_bg().copy()
    return img, ImageDraw.Draw(img)


# ---------------------------------------------------------------- 0 hook: wind + sun vs coal + gas
def _s0a(t, lt):
    img, d = field()
    draw_sun(d, 820, 780, 80, t=t, open_=blink(t, 1))
    draw_turbine(d, 260, 1300, 620, t=t, speed=0.3)
    draw_panel(d, 420, 1330, 0.7, tilt=0.4, t=t, open_=blink(t, 2), expr="happy")
    draw_plant(d, 790, 1320, 1.0, t=t, open_=blink(t, 3))
    text_center(d, 560, 980, "VS", 110, fill=C["pink"])
    cam_move(lt, [(0, 540, 1050, 1.1), (2.6, 540, 1060, 1.18)])
    hud(lambda im, lt=lt: st(im, 340, "WHO WON?", 130, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):   # close on the spinning rotor
    img, d = field()
    draw_turbine(d, 560, 1700, 1100, t=t, speed=0.3)
    cam_move(lt, [(0, 560, 760, 1.6), (1.9, 560, 740, 1.75)])
    hud(lambda im, lt=lt: st(im, 340, "WHO WON?", 130, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.6, _s0b)])


# ---------------------------------------------------------------- 1 record 58.6%
def _s1a(t, lt):
    img = vgrad(SW, SH, (150, 206, 240), (110, 180, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    f = 0.586 * ease_in_out(prog(lt, 0.4, 2.6))
    draw_germany(d, img, 540, 1000, 560, fill_frac=f)
    cam_move(lt, [(0, 540, 1000, 1.05), (4.4, 540, 1000, 1.14)])
    hud(lambda im, lt=lt, f=f: st(im, 330, f"{f * 100:.1f}% RENEWABLE", 96, GREEN, fg=C["white"], at=0.2, lt=lt, rot=-2))
    return img


def _s1b(t, lt):
    img, d = field()
    wind_farm(d, t, base=1150, n=5, x0=160, dx=190, h=300)
    draw_share_bar(d, 140, 1300, 800, 120, 0.586 * ease_out(prog(lt, 0.1, 1.2)), col=(61, 190, 110), label="58.6%")
    cam_move(lt, [(0, 540, 1150, 1.1), (3.2, 540, 1150, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "A NEW RECORD", 110, YEL, at=0.2, lt=lt, rot=2))
    return img


def _s1c(t, lt):
    img = vgrad(SW, SH, (236, 240, 248), (214, 222, 236)).convert("RGBA"); d = ImageDraw.Draw(img)
    y = 1000 + 100 * (1 - ease_out(prog(lt, 0.0, 0.5)))
    d.rounded_rectangle([S(250 + 12), S(y - 380 + 16), S(830 + 12), S(y + 380 + 16)], radius=S(24), fill=INK)
    d.rounded_rectangle([S(250), S(y - 380), S(830), S(y + 380)], radius=S(24), fill=(252, 252, 255), outline=INK, width=int(S(8)))
    for i in range(5):
        LN(d, [(310, y - 200 + i * 90), (770 - 90 * (i % 2), y - 200 + i * 90)], (190, 200, 220), 16)
    draw_share_bar(d, 310, y + 230, 460, 70, 0.586, col=(61, 190, 110), label="58.6%")
    cam_move(lt, [(0, 540, 1000, 1.12), (3.0, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "EARLY FIGURES: BDEW + ZSW", 74, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (4.4, _s1b), (7.6, _s1c)])


# ---------------------------------------------------------------- 2 up ~3 points, highest share yet
def s2(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 560, 1000, lt, (255, 236, 214), n=14, speed=0.25)
    g = ease_out(prog(lt, 0.2, 0.8))
    for i, (v, lab, col) in enumerate([(0.556, "2025", (190, 196, 214)), (0.586, "2026", (61, 190, 110))]):
        x = 300 + i * 300
        hh = 800 * v * g
        d.rounded_rectangle([S(x), S(1350 - hh), S(x + 200), S(1350)], radius=S(16), fill=col, outline=INK, width=int(S(7)))
        text_center(d, x + 100, 1400, lab, 52)
    if lt > 1.2:
        draw_crown(d, 700, 1350 - 800 * 0.586 - 50, 0.9, rot=0.1 * math.sin(lt * 2))
    cam_move(lt, [(0, 560, 1080, 1.1), (4.6, 560, 1070, 1.18)])
    def hudf(im, lt=lt):
        st(im, 330, "UP ABOUT 3 POINTS", 100, C["white"], at=0.4, lt=lt, rot=-2)
        st(im, 490, "HIGHEST SHARE YET", 84, YEL, at=1.4, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 3 growth: solar, offshore, onshore
def s3(t, lt):
    img, d = field()
    cols = [(220, "SOLAR", "+12.6%", 0.4), (540, "OFFSHORE", "+15.4%", 3.0), (860, "ONSHORE", "+5.7%", 5.4)]
    for x, lab, pct, at in cols:
        p = pop(prog(lt, at, 0.4))
        if p < 0.02:
            continue
        if lab == "SOLAR":
            draw_panel(d, x, 1220, 0.8 * p, tilt=0.4, t=t, open_=blink(t, 4), expr="happy")
        elif lab == "OFFSHORE":
            d.rounded_rectangle([S(x - 140), S(1150), S(x + 140), S(1230)], radius=S(30), fill=(70, 150, 220))
            draw_turbine(d, x, 1190, 520 * p, t=t, speed=0.3, offshore=True)
        else:
            draw_turbine(d, x, 1220, 480 * p, t=t, speed=0.25)
        text_center(d, x, 1300, lab, 44)
        a = ease_out(prog(lt, at + 0.3, 0.5))
        if a > 0:
            poly(d, [(x - 40, 1460 - 40 * a), (x, 1400 - 80 * a), (x + 40, 1460 - 40 * a)], GREEN, 5)
    cam_move(lt, [(0, 540, 1150, 1.05), (8.0, 540, 1150, 1.12)])
    def hudf(im, lt=lt):
        if lt < 2.9:
            st(im, 330, "SOLAR +12.6%", 110, YEL, at=0.4, lt=lt, rot=-2)
        elif lt < 5.3:
            st(im, 330, "OFFSHORE WIND +15.4%", 88, C["white"], at=3.0, lt=lt, rot=2)
        else:
            st(im, 330, "ONSHORE WIND +5.7%", 92, GREEN, fg=C["white"], at=5.4, lt=lt, rot=-2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 4 onshore wind: biggest source, 111.6 bn kWh
def _s4a(t, lt):
    img, d = field()
    wind_farm(d, t, base=1200, n=6, x0=110, dx=170, h=460, seed=7)
    draw_crown(d, 450, 1200 - 460 * 1.0 - 60, 0.8, rot=0.1 * math.sin(lt * 2))
    cam_move(lt, [(0, 540, 1000, 1.05), (3.4, 520, 980, 1.14)])
    hud(lambda im, lt=lt: st(im, 330, "BIGGEST SOURCE", 108, YEL, at=0.2, lt=lt, rot=-2))
    return img


def _s4b(t, lt):
    img = vgrad(SW, SH, (40, 70, 140), (80, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    v = 111.6 * ease_out(prog(lt, 0.1, 1.8))
    big_number(d, 420, 980, f"{v:.1f}", "BILLION kWh")      # QA: an odometer can't show 111.6 (half-rolled wheel)
    draw_turbine(d, 880, 1560, 520, t=t, speed=0.3)
    cam_move(lt, [(0, 540, 1050, 1.08), (3.2, 540, 1050, 1.16)])
    hud(lambda im, lt=lt: st(im, 330, "111.6 BILLION kWh", 100, C["white"], at=0.6, lt=lt, rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.3, _s4b)])


# ---------------------------------------------------------------- 5 added 18.7 GW solar, 6 GW onshore, 2.4 GW offshore
def _s5a(t, lt):
    img, d = field()
    for i in range(3):
        draw_house(d, 220 + i * 320, 1350, 1.0, panels=ease_out(prog(lt, 0.4 + 0.5 * i, 0.6)), t=t)
    cam_move(lt, [(0, 540, 1150, 1.12), (3.6, 540, 1150, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "+18.7 GW SOLAR", 108, YEL, at=0.3, lt=lt, rot=-2))
    return img


def _s5b(t, lt):
    img, d = field()
    for i in range(4):
        r = ease_out(prog(lt, 0.2 + 0.3 * i, 0.8))
        if r > 0.02:
            draw_turbine(d, 200 + i * 220, 1300, 520 * r, t=t, speed=0.25, phase=i * 0.2)
    cam_move(lt, [(0, 540, 1100, 1.08), (2.4, 540, 1100, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "+6 GW ONSHORE", 110, GREEN, fg=C["white"], at=0.2, lt=lt, rot=2))
    return img


def _s5c(t, lt):
    img = vgrad(SW, SH, (160, 210, 245), (220, 240, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_sea(d, 1150, t)
    for i in range(4):
        r = ease_out(prog(lt, 0.1 + 0.25 * i, 0.7))
        if r > 0.02:
            draw_turbine(d, 180 + i * 230, 1250 + 20 * (i % 2), 500 * r, t=t, speed=0.3, phase=i * 0.3, offshore=True)
    cam_move(lt, [(0, 540, 1050, 1.08), (2.6, 540, 1050, 1.14)])
    hud(lambda im, lt=lt: st(im, 330, "+2.4 GW OFFSHORE", 100, C["white"], at=0.2, lt=lt, rot=-2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.6, _s5b), (6.0, _s5c)])


# ---------------------------------------------------------------- 6 by Dec 9 grid-fed green power beat all of 2025
def _s6a(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 540, 960, lt, (255, 236, 214), n=14, speed=0.25)
    calendar(img, 540, 940, "DEC", "9", prog(lt, 0.0, 0.5), col=(120, 170, 230), w=360, h=360)
    cam_move(lt, [(0, 540, 1000, 1.1), (3.0, 540, 1000, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "BY DECEMBER 9", 110, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def _s6b(t, lt):   # this year's bar overtakes last year's full-year flag
    img, d = field()
    u = ease_in_out(prog(lt, 0.2, 3.0))
    draw_progress = 140 + 760 * (0.96 + 0.06 * u) * u
    d.rounded_rectangle([S(140), S(1000), S(900), S(1100)], radius=S(50), fill=(226, 220, 210), outline=INK, width=int(S(7)))
    if draw_progress > 200:
        d.rounded_rectangle([S(140), S(1000), S(min(900, draw_progress)), S(1100)], radius=S(50), fill=GREEN, outline=INK, width=int(S(7)))
    fx = 140 + 760 * 0.96
    LN(d, [(fx, 1110), (fx, 860)], INK, 8)
    poly(d, [(fx, 860), (fx + 110, 890), (fx, 920)], C["pink"], 5)
    text_center(d, fx - 10, 1160, "ALL OF 2025", 40)
    if u > 0.97:
        sparkles(d, t, fx, 1050, 160, n=6)
    cam_move(lt, [(0, 540, 1050, 1.1), (5.2, 600, 1040, 1.2)])
    def hudf(im, lt=lt):
        st(im, 330, "ALREADY BEAT 2025", 100, YEL, at=2.8, lt=lt, rot=-2)
        st(im, 480, "(GRID-FED, SAYS IWR)", 64, C["white"], at=3.6, lt=lt, rot=2)
    hud(hudf)
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.9, _s6b)])


# ---------------------------------------------------------------- 7 307 bn kWh, +6.2%
def _s7a(t, lt):
    img = vgrad(SW, SH, (40, 70, 140), (80, 130, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    v = 307 * ease_out(prog(lt, 0.1, 2.2))
    big_number(d, 420, 980, f"{v:.0f}", "BILLION kWh")
    draw_sun(d, 860, 650, 80, t=t, open_=blink(t, 6))
    cam_move(lt, [(0, 540, 1000, 1.08), (3.6, 540, 1000, 1.16)])
    hud(lambda im, lt=lt: st(im, 330, "307 BILLION kWh", 104, YEL, at=0.8, lt=lt, rot=-2))
    return img


def _s7b(t, lt):
    img, d = field()
    wind_farm(d, t, base=1200, n=5, x0=160, dx=190, h=380, seed=11)
    a = ease_out(prog(lt, 0.2, 0.6))
    poly(d, [(480, 900 - 160 * a), (600, 760 - 160 * a), (720, 900 - 160 * a)], GREEN, 7)
    d.rectangle([S(560), S(900 - 160 * a), S(640), S(1000)], fill=GREEN, outline=INK, width=int(S(7)))
    cam_move(lt, [(0, 540, 1050, 1.1), (3.6, 540, 1050, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "+6.2% ON 2025", 110, GREEN, fg=C["white"], at=0.3, lt=lt, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.6, _s7b)])


# ---------------------------------------------------------------- 8 home-grown power, less dependence on world markets
def _s8a(t, lt):
    img, d = field()
    draw_house(d, 420, 1380, 1.5, panels=1.0, t=t)
    draw_turbine(d, 820, 1380, 560, t=t, speed=0.3)
    for i in range(4):   # little energy sparks flowing into the house
        u = (lt * 0.6 + i / 4) % 1.0
        a = min(1.0, 5 * min(u, 1 - u))
        if a > 0.1:
            x = 820 + (520 - 820) * u; y = 1100 + 120 * math.sin(math.pi * u)
            poly(d, [(x, y - 22 * a), (x + 12 * a, y), (x, y + 22 * a), (x - 12 * a, y)], YEL, 3)
    cam_move(lt, [(0, 560, 1150, 1.12), (3.6, 560, 1140, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "HOME-GROWN POWER", 100, YEL, at=0.3, lt=lt, rot=-2))
    return img


def _s8b(t, lt):
    img = vgrad(SW, SH, (160, 210, 245), (220, 240, 255)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_sea(d, 1000, t)
    x = move(lt, 0.2, 3.4, 520, 820, antic=0.0)   # QA: ship stays in frame (empty shot otherwise)
    draw_cargo_ship(d, x, 1080, 1.0, t=t, facing=1)
    draw_germany(d, img, 260, 760, 220, fill_frac=0.586)
    cam_move(lt, [(0, 540, 1000, 1.08), (3.8, 540, 1000, 1.14)])
    hud(lambda im, lt=lt: st(im, 330, "LESS DEPENDENCE", 104, C["white"], at=0.3, lt=lt, rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook, plant quieter)
def s9(t, lt):
    img, d = field()
    draw_sun(d, 820, 780, 80, t=t, open_=blink(t, 1))
    draw_turbine(d, 260, 1300, 620, t=t, speed=0.3)
    draw_panel(d, 420, 1330, 0.7, tilt=0.4, t=t, open_=blink(t, 2), expr="happy")
    draw_plant(d, 790, 1320, 1.0, t=t, smoke=0.5)
    cam_move(lt, [(0, 540, 1060, 1.18), (2.4, 540, 1050, 1.1)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (2, [(0.0, "point", "excited"), (2.0, "cheer", "excited")], {}),
        (6, [(0.0, "rest", "thinking"), (5.6, "cheer", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep038/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 0.3, "pop"), (st_[1] + 4.5, "pop"), (st_[1] + 7.7, "pop"), (st_[2] + 1.5, "sparkle"),
           (st_[3] + 0.5, "pop"), (st_[3] + 3.1, "pop"), (st_[3] + 5.5, "pop"), (st_[4] + 0.3, "pop"), (st_[4] + 3.9, "tick"),
           (st_[5] + 0.4, "pop"), (st_[5] + 3.8, "pop"), (st_[5] + 6.3, "pop"), (st_[6] + 0.2, "pop"), (st_[6] + 2.9 + 3.0, "sparkle"),
           (st_[7] + 0.9, "tick"), (st_[7] + 3.9, "pop"), (st_[8] + 0.4, "pop"), (st_[8] + 3.9, "pop"), (st_[9] + 0.2, "pop")]
    run2("ep038", "germany_renewables_record", LINES, SCENES, sfx=SFX, seed=38, mascot=MASCOT)
