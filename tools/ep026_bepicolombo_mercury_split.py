"""Episode 026: BepiColombo's two orbiters separate at Mercury (Dec 9-10, 2026): Europe's MPO and Japan's Mio,
the first time two spacecraft will orbit Mercury at once.
Sources: ESA live updates (Dec 10, 2026), DLR (Dec 2 and Dec 10, 2026), University of Leicester (Dec 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_space import draw_star, calendar_card
from cast_mercury import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats, flash
from epkit import run2, REPO

LINES = [
    "Two spacecraft just split up at Mercury.",
    "They flew together as one mission called BepiColombo, launched from Earth back in October 2018.",
    "The trip took eight years and about ten billion kilometers, with nine flybys of Earth, Venus and Mercury.",
    "On November 21st, it slipped into orbit around Mercury, the small planet closest to the Sun.",
    "Then, on December 9th, a spring pushed the two orbiters apart: Europe's MPO and Japan's Mio.",
    "Japan's Mio sent its first signal less than an hour later, and Europe's MPO checked in soon after.",
    "It's the first time two spacecraft will orbit Mercury at the same time.",
    "MPO will map the surface and look for ice in polar craters. Mio will study the magnetic field and the solar wind.",
    "Science starts in April. Pack sunscreen, though: Mercury's day side reaches 480 degrees Celsius.",
    "Follow for a little good news every day.",
]

BLUE_STK = (110, 170, 255)
ORANGE = (255, 150, 70)


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=450, maxw=640):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def hook_world(img, t, sep, wave=0.0, ex="happy"):
    """shared hook/outro set: Mercury below, the two orbiters drifting apart above it."""
    d = ImageDraw.Draw(img)
    glow(img, 380, 1500, 380, col=(255, 190, 120), a=60)
    draw_mercury(img, 380, 1560, 420, heat=0.25, sun=-1)
    d = ImageDraw.Draw(img)
    e1, o1 = face_at(t, [(0, ex)], t=t, seed=1)
    e2, o2 = face_at(t, [(0, ex)], t=t, seed=2)
    bob1 = 8 * math.sin(t * 1.3)
    draw_stack(d, 420, 1220 + bob1, 0.85, t, sep=sep, op_mpo=o1, op_mio=o2, ex_mpo=e1, ex_mio=e2,
               look_mpo=(0, -1), look_mio=(0, 1), tilt_mio=0.3 * sep, wing=1.0)
    return d


# ---------------------------------------------------------------- 0 hook
def s0(t, lt):
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=5, n=18)
    sep = 50 + 70 * ease_in_out(prog(lt, 0.0, 3.4))
    hook_world(img, t, sep, ex="wow" if lt > 1.6 else "happy")
    cam_move(lt, [(0, 470, 1060, 1.25), (3.6, 470, 1040, 1.35)])
    hud(lambda im, lt=lt: (st(im, 330, "SPLIT UP!", 130, C["yellow"], lt=lt, rot=-3),
                           st(im, 500, "AT MERCURY", 84, BLUE_STK, fg=C["white"], at=1.4, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 one mission, launched 2018
def _s1a(t, lt):   # wide, low angle: the stack climbs away from a big Earth
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=8, n=14)
    draw_earth(d, 540, 2050, 620)
    y = 1250 - 260 * ease_out(prog(lt, 0.0, 3.6))
    for i in range(10):   # soft exhaust puffs trailing behind
        u = i / 10
        E(d, 420 + 10 * math.sin(i + t * 3), y + 170 + i * 46, 26 + 16 * u, 22 + 14 * u, tint((255, 236, 200), 1.0), 0)
    draw_stack(d, 420, y, 0.7, t, sep=0, op_mpo=blink(t, 3), op_mio=blink(t, 4), ex_mpo="joy", ex_mio="joy", wing=0.25)
    cam_move(lt, [(0, 470, 1200, 1.05), (3.6, 470, 1100, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "BEPICOLOMBO", 120, C["yellow"], at=0.4, lt=lt))
    return img


def _s1b(t, lt):   # close-up: the two buddies side by side, launch date card
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=9, n=14)
    ex1, o1 = face_at(lt, [(0, "happy"), (1.2, "joy")], t=t, seed=3)
    draw_stack(d, 400, 1260, 1.0, t, sep=0, op_mpo=o1, op_mio=blink(t, 6), ex_mpo=ex1, ex_mio="happy", wing=0.25,
               look_mpo=(0.5, -1), look_mio=(0.5, 1))
    cam_move(lt, [(0, 470, 1100, 1.35), (3.5, 470, 1080, 1.5)])
    hud(lambda im, lt=lt: (st(im, 330, "ONE MISSION", 110, C["white"], at=0.1, lt=lt),
                           st(im, 500, "LAUNCHED OCT 2018", 74, C["yellow"], at=0.9, lt=lt, rot=2)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.55, _s1b)])


# ---------------------------------------------------------------- 2 eight years, 10 billion km, nine flybys
SUN_C = (540, 980)
PATH = spiral_path(SUN_C[0], SUN_C[1], r0=380, r1=150, turns=3.2, n=300, a0=math.pi * 0.5, squash_y=0.62)


def _orbits(d):
    for r, col in ((380, (90, 140, 230)), (275, (220, 170, 110)), (150, (190, 180, 170))):
        d.ellipse([S(SUN_C[0] - r), S(SUN_C[1] - r * 0.62), S(SUN_C[0] + r), S(SUN_C[1] + r * 0.62)], outline=(70, 70, 120), width=int(S(4)))


def _s2a(t, lt):   # top-down (high angle) map: the dotted trip spirals in, km counter
    img = space_bg(); d = ImageDraw.Draw(img)
    _orbits(d)
    draw_sun(d, *SUN_C, 80, t, open_=blink(t, 9))
    for r, a, col, rr in ((380, 1.0 + t * 0.15, None, 40), (275, 2.4 + t * 0.25, (240, 190, 120), 30), (150, 4.0 + t * 0.4, (200, 190, 180), 22)):
        px, py = SUN_C[0] + math.cos(a) * r, SUN_C[1] + math.sin(a) * r * 0.62
        if col is None: draw_earth(d, px, py, rr)
        else: E(d, px, py, rr, rr, col, 5)
    f = ease_in_out(prog(lt, 0.2, 2.8))
    hx, hy = draw_dots(d, PATH, f, col=(255, 236, 160), r=5)
    E(d, hx, hy, 14, 14, C["white"], 4)
    km = 10 * f
    cam_move(lt, [(0, 540, 1000, 1.05), (3.0, 540, 990, 1.12)])
    hud(lambda im, lt=lt, km=km: st(im, 330, f"{km:.1f} BILLION KM" if km < 9.95 else "10 BILLION KM", 92, C["yellow"], at=0.1, lt=lt))
    return img


def _s2b(t, lt):   # medium: the stack swings past Venus, flyby counter ticks to 9
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=12, n=14)
    draw_planet(d, 700, 1350, 230, (240, 196, 130), bands=((-0.3, 0.16, (226, 176, 110)), (0.25, 0.2, (250, 214, 160))))
    a = -3.0 + 1.1 * ease_in_out(prog(lt, 0.0, 2.6))
    x, y = 700 + math.cos(a) * 420, 1350 + math.sin(a) * 300
    draw_stack(d, x, y, 0.5, t, sep=0, op_mpo=blink(t, 5), op_mio=blink(t, 6), ex_mpo="wow", ex_mio="joy", wing=0.25)
    n = 1 + int(8 * ease_in_out(prog(lt, 0.2, 2.2)))
    cam_move(lt, [(0, 520, 1200, 1.2), (2.6, 500, 1170, 1.32)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"FLYBY #{n}", 116, BLUE_STK, fg=C["white"], at=0.05, lt=lt),
                                st(im, 500, "EARTH · VENUS · MERCURY", 60, C["white"], at=0.6, lt=lt, rot=2)))
    return img


def _s2c(t, lt):   # close: a calendar flips through the years
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=13, n=14)
    yr = 2018 + int(8 * ease_in_out(prog(lt, 0.1, 1.8)))
    calendar_card(img, 450, 1080, "YEAR", str(yr), pop(prog(lt, 0.0, 0.35)), col=(120, 170, 230), size=150, w=460, h=420)
    cam_move(lt, [(0, 470, 1020, 1.25), (2.5, 470, 1020, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "8 YEARS", 130, C["yellow"], at=0.1, lt=lt, rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.1, _s2b), (5.7, _s2c)])


# ---------------------------------------------------------------- 3 into orbit, Nov 21, closest to the Sun
def _s3a(t, lt):   # extreme wide: giant Sun on the left, small Mercury, the stack curls into orbit
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_sun(d, -120, 1000, 420, t, open_=blink(t, 11))
    draw_mercury(img, 700, 1000, 120, heat=0.2, sun=-1)
    d = ImageDraw.Draw(img)
    u = ease_in_out(prog(lt, 0.0, 3.2))
    a = math.pi * (1.0 + 1.6 * u)
    r = 360 - 150 * u
    x, y = 700 + math.cos(a) * r, 1000 + math.sin(a) * r * 0.55
    pts = [(700 + math.cos(math.pi * (1 + 1.6 * v)) * (360 - 150 * v), 1000 + math.sin(math.pi * (1 + 1.6 * v)) * (360 - 150 * v) * 0.55) for v in [i / 60 * u for i in range(61)]]
    draw_dots(d, pts, 1.0, col=(255, 236, 160), r=4, every=2)
    draw_stack(d, x, y, 0.28, t, sep=0, op_mpo=1, op_mio=1, wing=0.25)
    cam_move(lt, [(0, 540, 1000, 1.0), (3.2, 600, 1000, 1.1)])
    hud(lambda im, lt=lt: (st(im, 330, "NOV 21: IN ORBIT!", 96, C["yellow"], at=1.2, lt=lt),))
    return img


def _s3b(t, lt):   # medium on Mercury, the stack circling, label
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=14, n=12)
    glow(img, 470, 1150, 330, col=(255, 190, 120), a=50)
    a = -2.6 + lt * 0.55
    x, y = 470 + math.cos(a) * 420, 1150 + math.sin(a) * 170
    behind = math.sin(a) < 0
    if behind:
        draw_stack(d, x, y, 0.32, t, sep=0, wing=0.25)
    draw_mercury(img, 470, 1150, 300, heat=0.3, sun=-1)
    d = ImageDraw.Draw(img)
    if not behind:
        draw_stack(d, x, y, 0.32, t, sep=0, wing=0.25)
    cam_move(lt, [(0, 470, 1100, 1.3), (3.3, 470, 1120, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "CLOSEST TO THE SUN", 84, ORANGE, fg=C["white"], at=0.2, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.3, _s3b)])


# ---------------------------------------------------------------- 4 Dec 9: the spring push, MPO + Mio
def _s4a(t, lt):   # MACRO insert: the squeezed spring between the two hulls, a wire cut
    img = space_bg(); d = ImageDraw.Draw(img)
    d.rectangle([S(-20), S(1250), S(1100), S(1700)], fill=FOIL, outline=INK, width=int(S(8)))     # MPO top hull
    d.rectangle([S(-20), S(380), S(1100), S(820)], fill=MIO_SIDE, outline=INK, width=int(S(8)))   # Mio underside
    for i in range(6):
        LN(d, [(100 + i * 170, 400), (100 + i * 170, 800)], CELL_L, 8)
    sq = 1 + 0.04 * math.sin(lt * 18) * (1 - prog(lt, 0, 2.2))      # trembling, ready to go
    draw_spring(d, 470, 820, 1250, w=200 * sq, coils=7, lw=22)
    cut = prog(lt, 1.4, 0.3)
    LN(d, [(620, 820), (620, 1035 - 80 * cut)], (220, 60, 60), 10)
    LN(d, [(620, 1250), (620, 1045 + 80 * cut)], (220, 60, 60), 10)
    if 1.4 <= lt < 1.6:
        E(d, 620, 1040, 40, 40, C["white"], 0)
    cam_move(lt, [(0, 520, 1030, 1.15), (2.6, 500, 1040, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "DEC 9", 140, C["yellow"], at=0.1, lt=lt, rot=-3))
    return img


def _s4b(t, lt):   # wide: anticipation squash, then SPROING with overshoot, flash + shake
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=15, n=16)
    draw_mercury(img, 900, 1750, 380, heat=0.25, sun=-1)
    d = ImageDraw.Draw(img)
    sep = move(lt, 0.3, 1.3, 0, 260, antic=0.12)
    if lt < 0.3: sep = -12 * prog(lt, 0, 0.3)
    ex, op = face_at(lt, [(0, "happy"), (0.45, "wow"), (1.6, "joy")], t=t, seed=4)
    draw_stack(d, 440, 1250, 0.8, t, sep=max(-14, sep), op_mpo=op, op_mio=op, ex_mpo=ex, ex_mio=ex, wing=1.0,
               look_mpo=(0, -1), look_mio=(0, 1))
    fl = flash(lt, 0.5)
    if fl > 0:
        glow(img, 440, 1080, 200, col=(255, 255, 230), a=int(160 * fl))
    shake(lt, 0.5, amp=12)
    cam_move(lt, [(0, 470, 1100, 1.2), (2.6, 470, 1020, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "SPROING!", 120, C["white"], at=0.5, lt=lt, rot=3))
    return img


def _s4c(t, lt):   # two-shot with name tags
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=16, n=16)
    e1, o1 = face_at(lt, [(0, "joy"), (0.9, "happy")], t=t, seed=5)
    draw_mpo(d, 330, 1380, 0.75, t, o1, e1, look=(0.6, -0.5))
    draw_mio(d, 600, 820 - 6 * math.sin(t * 1.4), 0.7, t, blink(t, 7), "happy", look=(-0.6, 0.5))
    cam_move(lt, [(0, 470, 1100, 1.15), (3.0, 470, 1090, 1.25)])
    hud(lambda im, lt=lt: (st(im, 830, "MIO · JAPAN", 84, BLUE_STK, fg=C["white"], at=0.2, lt=lt, cx=440),
                           st(im, 1040, "MPO · EUROPE", 84, C["yellow"], at=0.9, lt=lt, cx=440, rot=2)))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (2.6, _s4b), (5.2, _s4c)])


# ---------------------------------------------------------------- 5 first signals
def _ground(d):
    d.ellipse([S(-500), S(1480), S(1580), S(2600)], fill=(110, 170, 110), outline=INK, width=int(S(8)))


def _s5a(t, lt):   # low angle from the dish: Mio's waves arrive, "< 1 HOUR"
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=17, n=16)
    _ground(d)
    fx, fy = draw_dish(d, 260, 1560, 1.2, tilt=0.5)
    mx, my = 640, 1000
    signal_waves(d, mx, my + 60, fx, fy, t, col=(140, 230, 255))
    draw_mio(d, mx, my, 0.55, t, blink(t, 8), "joy" if lt > 1.5 else "happy", look=(-0.7, 0.7))
    cam_move(lt, [(0, 500, 1100, 1.1), (3.6, 480, 1150, 1.2)])
    hud(lambda im, lt=lt: (st(im, 330, "MIO: HELLO!", 110, BLUE_STK, fg=C["white"], at=0.2, lt=lt),
                           st(im, 500, "UNDER 1 HOUR", 80, C["white"], at=1.0, lt=lt, rot=2)))
    return img


def _s5b(t, lt):   # medium on MPO waking up (sleepy -> happy) and calling in
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=18, n=16)
    ex, op = face_at(lt, [(0, "sleepy"), (0.9, "happy"), (2.2, "joy")], t=t, seed=6)
    draw_mpo(d, 420, 1180, 0.9, t, op, ex, look=(0.4, 0.6))
    draw_earth(d, 150, 1720, 110)
    if lt > 1.0:
        signal_waves(d, 360, 1300, 170, 1640, lt, col=(255, 220, 130))
    cam_move(lt, [(0, 470, 1150, 1.45), (3.6, 470, 1150, 1.6)])
    hud(lambda im, lt=lt: st(im, 330, "MPO CHECKS IN", 100, C["yellow"], at=1.0, lt=lt))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.7, _s5b)])


# ---------------------------------------------------------------- 6 a first: two orbiters at once
def _two_orbits(img, d, t, lt, cx, cy, r):
    d.ellipse([S(cx - r * 2.2), S(cy - r * 0.8), S(cx + r * 2.2), S(cy + r * 0.8)], outline=(150, 150, 220), width=int(S(4)))
    d.ellipse([S(cx - r * 1.45), S(cy - r * 0.45), S(cx + r * 1.45), S(cy + r * 0.45)], outline=(230, 200, 130), width=int(S(4)))
    a1 = 0.6 + lt * 0.9; a2 = 2.5 + lt * 0.5
    p1 = (cx + math.cos(a1) * r * 1.45, cy + math.sin(a1) * r * 0.45)
    p2 = (cx + math.cos(a2) * r * 2.2, cy + math.sin(a2) * r * 0.8)
    back = [(p, f) for p, f in ((p1, "mpo"), (p2, "mio")) if p[1] < cy]
    front = [(p, f) for p, f in ((p1, "mpo"), (p2, "mio")) if p[1] >= cy]
    def dr(p, f):
        if f == "mpo": draw_mpo(d, p[0], p[1], 0.25 * r / 200, t, blink(t, 2), "joy", wing=1.0)
        else: draw_mio(d, p[0], p[1], 0.25 * r / 200, t, blink(t, 3), "joy")
    for p, f in back: dr(p, f)
    draw_mercury(img, cx, cy, r, heat=0.25, sun=-1)
    d = ImageDraw.Draw(img)
    for p, f in front: dr(p, f)
    return d


def s6(t, lt):
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=19, n=22)
    glow(img, 470, 1050, 260, col=(255, 236, 160), a=int(90 * pop(prog(lt, 0.6, 0.5))))
    d = _two_orbits(img, d, t, lt, 470, 1050, 210)
    cam_move(lt, [(0, 470, 1000, 1.05), (5.2, 470, 1030, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "A FIRST!", 140, C["yellow"], at=0.6, lt=lt, rot=-3),
                           st(im, 520, "2 ORBITERS AT ONCE", 76, C["white"], at=1.4, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 7 jobs: map + ice (MPO), field + wind (Mio)
def _s7a(t, lt):   # high angle over the surface: MPO scans, map tiles fill in
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_mercury(img, 470, 1900, 900, heat=0.2, sun=-1)
    d = ImageDraw.Draw(img)
    k = int(30 * ease_in_out(prog(lt, 0.3, 2.4)))
    for i in range(30):
        x, y = 150 + (i % 6) * 110, 1200 + (i // 6) * 70
        if i < k:
            d.rectangle([S(x), S(y), S(x + 100), S(y + 60)], outline=(140, 230, 255), width=int(S(4)))
    sx = 150 + 660 * ((lt * 0.35) % 1.0)
    d.polygon([(S(sx), S(760)), (S(sx - 90), S(1190)), (S(sx + 90), S(1190))], fill=(170, 230, 255))
    draw_mpo(d, sx, 700, 0.5, t, blink(t, 4), "happy", look=(0, 1), wing=1.0)
    cam_move(lt, [(0, 470, 1000, 1.1), (3.1, 470, 1020, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "MPO: MAP IT", 110, C["yellow"], at=0.1, lt=lt))
    return img


def _s7b(t, lt):   # macro: a dark polar crater, ice glints
    img = space_bg(); d = ImageDraw.Draw(img)
    d.rectangle([0, S(900), SW, SH], fill=(70, 70, 100))
    E(d, 470, 1180, 380, 140, (44, 44, 70), 8)
    E(d, 470, 1210, 260, 80, (30, 30, 52), 0)
    g = pop(prog(lt, 0.5, 0.4))
    for i in range(5):
        x = 330 + i * 70; y = 1210 + 18 * math.sin(i * 1.7)
        E(d, x, y, 34 * g, 16 * g, (180, 230, 255), 4 if g > 0.1 else 0)
        sp = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3)
        if g > 0.5:
            draw_star(d, x + 10, y - 20, 6 + 6 * sp, col=(255, 255, 255))
    cam_move(lt, [(0, 470, 1150, 1.5), (2.2, 470, 1180, 1.75)])
    hud(lambda im, lt=lt: st(im, 330, "ICE IN POLAR CRATERS?", 80, BLUE_STK, fg=C["white"], at=0.3, lt=lt, rot=2))
    return img


def _s7c(t, lt):   # Mio in the magnetic field loops, solar wind streaming in from the Sun side
    img = space_bg(); d = ImageDraw.Draw(img)
    solar_wind(d, -100, 1100, 650, 1500, t)
    field_lines(d, 520, 1080, 160, t, col=(170, 150, 255))
    draw_mercury(img, 520, 1080, 160, heat=0.25, sun=-1)
    d = ImageDraw.Draw(img)
    a = -0.8 + lt * 0.5
    draw_mio(d, 520 + math.cos(a) * 340, 1080 + math.sin(a) * 200, 0.42, t, blink(t, 9), "wow" if lt < 1.6 else "joy", look=(-1, 0))
    cam_move(lt, [(0, 500, 1080, 1.05), (3.8, 500, 1070, 1.15)])
    hud(lambda im, lt=lt: (st(im, 330, "MIO: MAGNETIC FIELD", 84, (170, 150, 255), fg=C["white"], at=0.1, lt=lt),
                           st(im, 490, "+ SOLAR WIND", 80, C["yellow"], at=1.6, lt=lt, rot=2)))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.0, _s7b), (5.1, _s7c)])


# ---------------------------------------------------------------- 8 April + the sunscreen gag
def _s8a(t, lt):
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=21, n=16)
    calendar_card(img, 450, 1100, "SCIENCE STARTS", "APRIL", pop(prog(lt, 0.0, 0.4)), col=(120, 200, 150), size=130, w=520, h=420, rot=-2)
    cam_move(lt, [(0, 470, 1060, 1.25), (2.3, 470, 1040, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "APRIL 2027", 120, C["yellow"], at=0.1, lt=lt))
    return img


def _s8b(t, lt):   # the day side heats up; sunscreen pops in, shades drop on, reaction hold
    img = space_bg(); d = ImageDraw.Draw(img)
    heat = ease_in_out(prog(lt, 0.2, 1.6))
    glow(img, 470, 1650, 520, col=(255, 150, 70), a=int(40 + 70 * heat))
    draw_mercury(img, 470, 1750, 560, heat=heat, sun=-1)
    d = ImageDraw.Draw(img)
    sh = ease_out(prog(lt, 0.9, 0.3))          # quick twist (< 0.5 s)
    jump = squash(lt, 1.2, 0.12)
    ex = "wow" if lt < 0.9 else "joy"
    draw_mpo(d, 300, 1030 + 30 * jump, 0.7, t, blink(t, 2), ex, look=(0, 1), shades=sh, wing=0.6)
    draw_mio(d, 660, 900 - 30 * jump, 0.62, t, blink(t, 3), ex, look=(0, 1), shades=sh)
    b = pop(prog(lt, 0.55, 0.3))
    if b > 0.02:
        draw_sunscreen(d, 470, 1240, 0.75 * b, rot=0.15 * math.sin(lt * 4))
    cam_move(lt, [(0, 470, 1080, 1.2), (4.7, 470, 1100, 1.28)])
    hud(lambda im, lt=lt: (st(im, 330, "PACK SUNSCREEN", 100, C["white"], at=0.5, lt=lt),
                           st(im, 500, "480°C DAY SIDE", 96, ORANGE, fg=C["white"], at=2.1, lt=lt, rot=3)))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (2.3, _s8b)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img = space_bg(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=5, n=18)
    sep = 120 - 70 * ease_in_out(prog(lt, 0.4, 2.6))      # drifts back to the hook framing for the loop
    hook_world(img, t, sep, ex="joy")
    cam_move(lt, [(0, 470, 1040, 1.35), (3.0, 470, 1060, 1.25)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep026/timing.json"))["starts"]
    SFX = [(0.15, "pop"), (1.5, "pop"), (st_[1] + 0.45, "pop"), (st_[1] + 3.55 + 1.0, "pop"),
           (st_[2] + 3.15, "tick"), (st_[2] + 5.8, "pop"), (st_[3] + 1.3, "sparkle"),
           (st_[4] + 1.45, "tick"), (st_[4] + 2.6 + 0.5, "pop"), (st_[4] + 5.2 + 0.95, "pop"),
           (st_[5] + 0.3, "pop"), (st_[5] + 3.7 + 1.05, "pop"), (st_[6] + 0.7, "sparkle"),
           (st_[7] + 0.15, "pop"), (st_[7] + 3.0 + 0.4, "sparkle"), (st_[7] + 5.1 + 1.65, "pop"),
           (st_[8] + 0.15, "pop"), (st_[8] + 2.3 + 0.9, "boing"), (st_[8] + 2.3 + 2.15, "pop"), (st_[9] + 0.1, "pop")]
    run2("ep026", "bepicolombo_mercury_split", LINES, SCENES, sfx=SFX, seed=26)
