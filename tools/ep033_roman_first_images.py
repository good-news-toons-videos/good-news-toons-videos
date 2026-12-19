"""Episode 033: NASA's Nancy Grace Roman Space Telescope releases its first seven images (Dec 7, 2026, AGU meeting).
Sources: Sci.News (Dec 8, 2026), Futura (Dec 9, 2026, citing NASA), GV Wire / New York Times (Dec 8, 2026).
Refs: refs/episodes/ep033.md"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_roman import *
from epcommon import st, mascot_track, calendar, sparkles, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Hubble versus Roman. One picture is 100 times bigger.",
    "NASA's new Nancy Grace Roman Space Telescope just sent back its first images, and they're huge.",
    "Roman launched on August 30th, then spent nearly 100 days getting to its spot in space.",
    "On December 7th, NASA revealed seven new pictures.",
    "The biggest shows the crowded center of our Milky Way. More than 10 billion pixels, and over 300 million stars, captured in under a day.",
    "There's also the Orion Nebula, the Carina Nebula, and a galaxy cluster about 800 million light-years away.",
    "Roman's images are about 100 times larger than Hubble's, and taken up to 1,000 times faster.",
    "It also tested a tool that blocks a star's glare, dimming a bright star called Beta Carinae.",
    "Full science starts in January. Roman will study dark energy, map billions of galaxies, and hunt for planets beyond our solar system.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]


def bg():
    img = space_bg().copy()
    return img, ImageDraw.Draw(img)


def photo_frame(d, cx, cy, w, h, fill=(30, 36, 70), seed=1, stars=12, t=0.0):
    """a framed picture of a starfield."""
    d.rounded_rectangle([S(cx - w / 2 + 8), S(cy - h / 2 + 12), S(cx + w / 2 + 8), S(cy + h / 2 + 12)], radius=S(10), fill=INK)
    d.rounded_rectangle([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], radius=S(10), fill=fill, outline=(250, 250, 255), width=int(S(max(3, min(10, w / 30)))))
    for i in range(stars):
        x = cx - w / 2 + 12 + rnd(seed, i) * (w - 24); y = cy - h / 2 + 12 + rnd(seed + 1, i) * (h - 24)
        r = (1.5 + 3 * rnd(seed + 2, i)) * (0.8 + 0.2 * math.sin(t * 3 + i))
        E(d, x, y, r, r, (255, 246, 220), 0)


# ---------------------------------------------------------------- 0 hook: Hubble vs Roman, picture sizes
def _s0a(t, lt):
    img, d = bg()
    ex, op = face_at(lt, [(0, "happy")], t=t, seed=1)
    draw_hubble(d, 300, 880, 0.75, t=t, open_=blink(t, 2), look=(0.7, 0))
    draw_roman(d, 780, 880, 0.85, t=t, open_=op, look=(-0.7, 0), cover=1.0)
    p = ease_out(prog(lt, 0.2, 0.8))
    photo_frame(d, 300, 1240, 120, 120, seed=3, stars=6, t=t)
    photo_frame(d, 720, 1240, 120 + 280 * p, 120 + 280 * p * 0.9, seed=4, stars=int(6 + 30 * p), t=t)
    craft.motes(d, t, seed=5, n=14, area=(0, 300, 1080, 1500), col=(200, 210, 255), drift=10)
    cam_move(lt, [(0, 540, 1020, 1.15), (2.4, 560, 1040, 1.22)])
    hud(lambda im, lt=lt: st(im, 340, "100\u00d7 BIGGER PICTURES", 92, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):   # close-up: Roman beaming
    img, d = bg()
    draw_roman(d, 560, 1000, 1.45, t=t, open_=blink(t, 3), expr="joy" if lt > 0.4 else "happy", look=(-0.5, 0))
    sparkles(d, t, 560, 900, 420, n=7)
    cam_move(lt, [(0, 560, 1000, 1.3), (2.4, 560, 980, 1.42)])
    hud(lambda im, lt=lt: st(im, 340, "100\u00d7 BIGGER PICTURES", 92, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.6, _s0b)])


# ---------------------------------------------------------------- 1 Roman wakes, first images home
def _s1a(t, lt):
    img, d = bg()
    cov = ease_in_out(prog(lt, 0.3, 1.2))
    ex, op = face_at(lt, [(0, "happy"), (1.4, "wow")], t=t, seed=4)
    draw_roman(d, 560, 1000, 1.25, t=t, open_=op, expr=ex, cover=cov, look=(0.0, -0.6))
    cam_move(lt, [(0, 560, 980, 1.25), (3.4, 560, 960, 1.38)])
    hud(lambda im, lt=lt: st(im, 340, "ROMAN SPACE TELESCOPE", 84, C["white"], at=0.1, lt=lt, rot=2))
    return img


def _s1b(t, lt):   # images streaming to Earth
    img, d = bg()
    draw_earth(d, 260, 1300, 150)
    draw_roman(d, 760, 760, 0.7, t=t, open_=blink(t, 5), look=(-0.8, 0.6))
    for i in range(4):   # little picture cards flying to Earth
        u = ((lt * 0.45 + i / 4) % 1.0)
        a = min(1.0, 6 * min(u, 1 - u))
        x = 700 + (300 - 700) * u; y = 860 + (1230 - 860) * u
        if a > 0.05:
            photo_frame(d, x, y, 90 * a, 70 * a, seed=10 + i, stars=4, t=t)
    cam_move(lt, [(0, 540, 1020, 1.08), (3.2, 520, 1040, 1.16)])
    hud(lambda im, lt=lt: st(im, 340, "FIRST IMAGES!", 112, YEL, at=0.1, lt=lt, rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.4, _s1b)])


# ---------------------------------------------------------------- 2 launch Aug 30, ~100 days to its spot
def draw_rocket(d, x, y, s=1.0, t=0.0, flame=1.0):
    k = 100 * s
    if flame > 0:
        fl = (0.9 + 0.15 * math.sin(t * 30)) * flame
        poly(d, [(x - 0.35 * k, y + 2.0 * k), (x, y + (2.0 + 1.6 * fl) * k), (x + 0.35 * k, y + 2.0 * k)], (255, 170, 60), 5)
        poly(d, [(x - 0.18 * k, y + 2.0 * k), (x, y + (2.0 + 0.9 * fl) * k), (x + 0.18 * k, y + 2.0 * k)], (255, 236, 140), 0)
    d.rounded_rectangle([S(x - 0.45 * k), S(y - 1.6 * k), S(x + 0.45 * k), S(y + 2.0 * k)], radius=S(0.2 * k), fill=(244, 246, 252), outline=INK, width=int(S(6)))
    poly(d, [(x - 0.45 * k, y - 1.55 * k), (x, y - 2.6 * k), (x + 0.45 * k, y - 1.55 * k)], (240, 240, 250), 6)
    for sx in (-1, 1):
        poly(d, [(x + sx * 0.45 * k, y + 1.2 * k), (x + sx * 0.9 * k, y + 2.1 * k), (x + sx * 0.45 * k, y + 2.0 * k)], (230, 90, 80), 5)
    d.rectangle([S(x - 0.45 * k), S(y + 0.2 * k), S(x + 0.45 * k), S(y + 0.4 * k)], fill=(70, 110, 210))


def _s2a(t, lt):
    img = vgrad(SW, SH, (40, 70, 150), (150, 190, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    rise = ease_in_out(prog(lt, 0.4, 2.6))
    d.rectangle([0, S(1500), SW, SH], fill=(110, 150, 100))
    for i in range(10):   # exhaust puffs
        u = (lt * 0.8 + i / 10) % 1.0
        rr = 30 + 90 * u
        if rise > 0.02:
            E(d, 660 + (i - 5) * 30 * u, 1480 - 20 * u, rr * min(1, 5 * (1 - u)), rr * 0.6 * min(1, 5 * (1 - u)), (240, 240, 245), 0)
    draw_rocket(d, 660, 1180 - 900 * rise, 1.1, t=t, flame=min(1.0, lt * 2))
    calendar(img, 330, 800, "LAUNCH", "AUG 30", prog(lt, 0.1, 0.5), col=(255, 110, 150), w=300, h=260)
    shake(lt, 0.4, amp=5, dur=0.4)
    cam_move(lt, [(0, 540, 1100, 1.12), (2.9, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "LIFTOFF!", 120, YEL, at=0.45, lt=lt, rot=-3))
    return img


def _s2b(t, lt):   # Earth -> its spot in space, nearly 100 days
    img, d = bg()
    draw_earth(d, 240, 1300, 140)
    u = ease_in_out(prog(lt, 0.1, 2.6))
    draw_l2_path(d, 330, 1220, 800, 820, u)
    x = 330 + (800 - 330) * u; y = 1220 + (820 - 1220) * u - 160 * math.sin(math.pi * u)
    draw_roman(d, x, y - 40, 0.42, t=t, open_=blink(t, 6), look=(0.6, -0.4))
    days = int(round(99 * ease_out(prog(lt, 0.1, 2.6))))
    def hudf(im, lt=lt, days=days):
        st(im, 330, "NEARLY 100 DAYS", 104, C["white"], at=0.1, lt=lt, rot=2)
        st(im, 490, f"DAY {days}", 70, YEL, at=0.3, lt=lt, rot=-2)
    cam_move(lt, [(0, 540, 1020, 1.08), (3.2, 600, 980, 1.18)])
    hud(hudf)
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.0, _s2b)])


# ---------------------------------------------------------------- 3 Dec 7: seven pictures
def s3(t, lt):
    img, d = bg()
    calendar(img, 560, 680, "DEC", "7", prog(lt, 0.0, 0.5), col=(120, 170, 230), w=300, h=300)
    for i in range(7):
        p = pop(prog(lt, 1.2 + 0.22 * i, 0.3))
        if p > 0.02:
            a = (i - 3) * 0.28
            cx, cy = 560 + math.sin(a) * 380, 1300 - math.cos(a) * 160 + 120
            photo_frame(d, cx, cy, 140 * p, 170 * p, seed=20 + i, stars=6, t=t,
                        fill=[(60, 30, 80), (30, 50, 90), (80, 40, 50), (30, 36, 70), (60, 40, 30), (40, 60, 60), (40, 30, 80)][i])
    cam_move(lt, [(0, 560, 1000, 1.08), (3.8, 560, 1020, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "7 NEW PICTURES", 112, YEL, at=1.2, lt=lt, rot=-2))
    return img


# ---------------------------------------------------------------- 4 Milky Way centre: 10 billion pixels, 300 million stars, < a day
def _s4a(t, lt):
    img = space_bg(seed=34, top=(8, 8, 26), bot=(26, 16, 44)).copy()
    milky_core(img, 560, 1000, 1200, 700, t=t, reveal=ease_in_out(prog(lt, 0.1, 2.4)))
    cam_move(lt, [(0, 560, 1000, 1.08), (3.6, 560, 1000, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "THE MILKY WAY\u2019S CENTER", 88, C["white"], at=0.2, lt=lt))
    return img


def _s4b(t, lt):   # push into the crowd of stars + counter
    img = space_bg(seed=34, top=(8, 8, 26), bot=(26, 16, 44)).copy()
    milky_core(img, 560, 1000, 1200, 700, t=t, reveal=1.0)
    n = 300_000_000 * ease_out(prog(lt, 0.3, 2.2))
    cam_move(lt, [(0, 560, 1000, 1.3), (3.2, 600, 990, 1.9)])
    def hudf(im, lt=lt, n=n):
        st(im, 330, "10 BILLION PIXELS", 96, YEL, at=0.0, lt=lt, rot=-2)
        st(im, 490, f"{int(n):,} STARS", 78, C["white"], at=0.2, lt=lt, rot=2)
    hud(hudf)
    return img


def _s4c(t, lt):   # in under a day: a clock face sweeping less than one turn
    img = space_bg(seed=34, top=(8, 8, 26), bot=(26, 16, 44)).copy(); d = ImageDraw.Draw(img)
    milky_core(img, 560, 1250, 1200, 500, t=t, reveal=1.0)
    frac = 0.92 * ease_in_out(prog(lt, 0.0, 3.3))   # QA: minute hand stays under ~1.2 turns/s (no strobing)
    draw_clock(d, 560, 820, 190, frac)
    cam_move(lt, [(0, 560, 1000, 1.12), (3.0, 560, 980, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "IN UNDER A DAY", 104, GREEN, fg=C["white"], at=0.1, lt=lt, rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.4, _s4b), (6.9, _s4c)])


# ---------------------------------------------------------------- 5 Orion, Carina, galaxy cluster
def _neb(kind, label):
    def shot(t, lt):
        img = space_bg(seed=35).copy()
        draw_nebula(img, 560, 1000, 380, kind=kind, t=t)
        cam_move(lt, [(0, 560, 1000, 1.2), (2.6, 580, 990, 1.36)])
        hud(lambda im, lt=lt: st(im, 330, label, 100, C["white"], at=0.05, lt=lt, rot=-2))
        return img
    return shot


def _s5c(t, lt):
    img, d = bg()
    for i in range(26):
        x = 280 + rnd(40, i) * 560 + 14 * math.sin(t * 0.4 + i)
        y = 700 + rnd(41, i) * 620
        draw_mini_galaxy(d, x, y, 18 + 26 * rnd(42, i), ang=t * 0.2 + i, kind=i % 3 == 0, col=[(255, 226, 170), (200, 220, 255), (255, 200, 200)][i % 3])
    cam_move(lt, [(0, 560, 1000, 1.1), (2.9, 560, 1000, 1.28)])
    def hudf(im, lt=lt):
        st(im, 330, "A GALAXY CLUSTER", 96, YEL, at=0.05, lt=lt, rot=-2)
        st(im, 490, "~800 MILLION LIGHT-YEARS", 66, C["white"], at=0.5, lt=lt, rot=2)
    hud(hudf)
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _neb("orion", "ORION NEBULA")), (2.2, _neb("carina", "CARINA NEBULA")), (4.3, _s5c)])


# ---------------------------------------------------------------- 6 100x larger, 1,000x faster
def _s6a(t, lt):
    img, d = bg()
    photo_frame(d, 300, 1000, 110, 110, seed=50, stars=5, t=t)
    n = int(100 * ease_out(prog(lt, 0.3, 2.2)))
    for i in range(n):   # 10 x 10 tiles = 100 Hubble-size pictures
        c, r = i % 10, i // 10
        x = 480 + c * 46; y = 790 + r * 46
        d.rectangle([S(x), S(y), S(x + 42), S(y + 42)], fill=(40, 50, 96), outline=(240, 240, 255), width=int(S(2)))
        if rnd(51, i) > 0.5:
            E(d, x + 21, y + 21, 3, 3, (255, 246, 220), 0)
    text_center(d, 300, 1110, "HUBBLE", 40, fill=C["white"])
    text_center(d, 710, 1300, "ROMAN", 40, fill=C["white"])
    cam_move(lt, [(0, 560, 1040, 1.12), (3.4, 580, 1040, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "~100\u00d7 LARGER", 112, YEL, at=0.2, lt=lt, rot=-2))
    return img


def _s6b(t, lt):   # snapshot race: Roman flashes many times while Hubble takes one
    img, d = bg()
    draw_hubble(d, 330, 1180, 0.55, t=t, open_=blink(t, 7), look=(0.7, 0))
    draw_roman(d, 760, 1050, 0.6, t=t, open_=blink(t, 8), expr="joy", look=(-0.5, 0))
    hf = (lt % 2.4) < 0.12
    rf = (lt * 6) % 1.0 < 0.25
    if hf:
        E(d, 430, 1180, 40, 40, (255, 255, 220), 0)
    if rf:
        E(d, 760, 900, 50, 50, (255, 255, 220), 0)
    k = int(lt * 6)
    for i in range(min(k, 14)):
        photo_frame(d, 640 + (i % 7) * 40, 1420 + (i // 7) * 46, 36, 40, seed=60 + i, stars=2, t=t)
    photo_frame(d, 330, 1420, 36, 40, seed=70, stars=2, t=t)
    cam_move(lt, [(0, 560, 1150, 1.15), (3.3, 560, 1160, 1.24)])
    hud(lambda im, lt=lt: st(im, 330, "UP TO 1,000\u00d7 FASTER", 92, GREEN, fg=C["white"], at=0.1, lt=lt, rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.6, _s6b)])


# ---------------------------------------------------------------- 7 coronagraph: Beta Carinae dimmed
def s7(t, lt):
    img = space_bg(seed=37, top=(6, 6, 20), bot=(20, 16, 40)).copy()
    blk = ease_in_out(prog(lt, 1.4, 1.6))
    draw_coronagraph(img, 560, 960, 60, block=blk, t=t)
    cam_move(lt, [(0, 560, 980, 1.2), (6.0, 560, 970, 1.45)])
    def hudf(im, lt=lt):
        st(im, 330, "GLARE BLOCKED", 108, YEL, at=1.6, lt=lt, rot=-2)
        st(im, 490, "BETA CARINAE", 76, C["white"], at=3.4, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 8 January: dark energy, billions of galaxies, planets
def _s8a(t, lt):
    img, d = bg()
    draw_roman(d, 560, 1050, 1.1, t=t, open_=blink(t, 9), expr="happy", look=(0.4, -0.5))
    calendar(img, 690, 660, "SCIENCE", "JAN", prog(lt, 0.1, 0.5), col=(61, 190, 110), w=260, h=260)
    cam_move(lt, [(0, 560, 980, 1.15), (3.0, 560, 980, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "SCIENCE STARTS IN JANUARY", 72, C["white"], at=0.1, lt=lt))
    return img


def _s8b(t, lt):   # galaxies being mapped
    img, d = bg()
    for i in range(60):
        x = 120 + rnd(80, i) * 840; y = 560 + rnd(81, i) * 900
        on = prog(lt, 0.1 + rnd(82, i) * 2.0, 0.3)
        if on > 0:
            draw_mini_galaxy(d, x, y, 10 + 18 * rnd(83, i), ang=i + t * 0.2, kind=i % 2, col=[(255, 226, 170), (200, 220, 255)][i % 2])
            if on < 1:
                E(d, x, y, 30 * on, 30 * on, None, 3, outline=YEL)
    cam_move(lt, [(0, 560, 1000, 1.05), (3.0, 560, 1000, 1.15)])
    def hudf(im, lt=lt):
        st(im, 330, "DARK ENERGY", 100, C["white"], at=0.0, lt=lt, rot=-2)
        st(im, 490, "BILLIONS OF GALAXIES", 76, YEL, at=0.8, lt=lt, rot=2)
    hud(hudf)
    return img


def _s8c(t, lt):   # a planet passing its star
    img, d = bg()
    glow(img, 560, 980, 260, col=(255, 220, 140), a=110)
    E(d, 560, 980, 150, 150, (255, 210, 110), 6)
    u = (lt * 0.25) % 1.0
    a = 2 * math.pi * u
    px, py = 560 + math.cos(a) * 330, 980 + math.sin(a) * 90
    if math.sin(a) < 0:
        E(d, px, py, 40, 40, (90, 160, 230), 5)
        E(d, 560, 980, 150, 150, (255, 210, 110), 6)
    else:
        E(d, px, py, 40, 40, (90, 160, 230), 5)
    d.arc([S(560 - 330), S(980 - 90), S(560 + 330), S(980 + 90)], 0, 360, fill=(150, 160, 210), width=int(S(3)))
    cam_move(lt, [(0, 560, 1000, 1.15), (3.0, 560, 990, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "PLANETS BEYOND OURS", 88, GREEN, fg=C["white"], at=0.0, lt=lt, rot=-2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (2.6, _s8b), (6.0, _s8c)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, d = bg()
    draw_hubble(d, 300, 880, 0.75, t=t, open_=blink(t, 2), look=(0.7, 0))
    draw_roman(d, 780, 880, 0.85, t=t, open_=blink(t, 3), look=(-0.7, 0), expr="joy")
    photo_frame(d, 300, 1240, 120, 120, seed=3, stars=6, t=t)
    photo_frame(d, 720, 1240, 400, 360, seed=4, stars=36, t=t)
    craft.motes(d, t, seed=5, n=14, area=(0, 300, 1080, 1500), col=(200, 210, 255), drift=10)
    cam_move(lt, [(0, 560, 1040, 1.22), (2.6, 540, 1020, 1.15)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (4, [(0.0, "rest", "surprised"), (3.6, "point", "excited")], {}),
        (7, [(0.0, "rest", "thinking"), (2.6, "cheer", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep033/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 1.5, "sparkle"), (st_[1] + 3.4 + 0.3, "pop"), (st_[2] + 0.5, "whoosh"), (st_[2] + 3.0 + 0.3, "pop"),
           (st_[3] + 1.3, "pop"), (st_[4] + 0.4, "sparkle"), (st_[4] + 3.4 + 0.3, "pop"), (st_[4] + 6.9 + 0.3, "tick"),
           (st_[5] + 0.2, "pop"), (st_[5] + 4.4, "pop"), (st_[6] + 0.4, "pop"), (st_[6] + 3.7, "tick"), (st_[7] + 1.7, "sparkle"),
           (st_[8] + 0.3, "pop"), (st_[8] + 2.8, "pop"), (st_[8] + 6.1, "pop"), (st_[9] + 0.2, "pop")]
    run2("ep033", "roman_telescope_first_images", LINES, SCENES, sfx=SFX, seed=33, mascot=MASCOT)
