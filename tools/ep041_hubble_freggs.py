"""Episode 041: Hubble images a pair of frEGGs (free-floating evaporating gaseous globules) in the Northern Coalsack, Cygnus.
Sources: NASA Science / ESA Hubble (Dec 15, 2026), Universe Today (Dec 17, 2026), SpaceAndSky (Dec 15, 2026). Refs: refs/episodes/ep041.md"""
from cast_freggs import *
from cast_roman import draw_hubble
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, glow, motes, rnd, beats
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep041.txt").read().strip().split("\n")
Q = cues("ep041", LINES)
UP, RT = -1.25, -0.25   # tail directions of the pair


def pair(img, t, s=1.0, x=0, y=0, e1="happy", e2="happy", **kw):
    """the hero pair: one above, one to the right of the bright stars."""
    draw_fregg(img, 420 + x, 900 + y, 1.12 * s, UP, t, blink(t, 1), e1, seed=0, **kw)
    draw_fregg(img, 700 + x, 1130 + y, 0.95 * s, RT, t, blink(t, 2), e2, seed=2, **kw)


def s0(t, lt):
    img = space().copy(); d = ImageDraw.Draw(img); twinkle(d, t)
    tb = Q(0, "two eggs")
    pair(img, t, 1.1, 20, 110 + 10 * math.sin(t * 1.7), "wow" if lt > tb and lt < tb + 1.2 else "happy")
    d = ImageDraw.Draw(img); draw_hubble(d, 330 + 12 * math.sin(t), 640, 0.6, t, blink(t, 4), look=(0.5, 0.9))
    cam_move(lt, [(0, 550, 960, 1.08), (3.6, 560, 1000, 1.22)])
    tag(lt, 330, "2 SPACE EGGS?", 120, YEL, at=-0.3, rot=-3)
    return img


def _s1a(t, lt):
    img = space("warm").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 9)
    y = 1180 + 14 * math.sin(t * 1.8); draw_carton(d, 560, y, 1.35)
    for i, x in enumerate((412, 708)): draw_fregg(img, x, y - 105 - 70 * max(0, math.sin(math.pi * prog(lt, 0.35 + 0.25 * i, 0.5))), 0.92, -math.pi / 2 + 0.2 * (i * 2 - 1), t, blink(t, 5 + i), "happy", tail=0.55, seed=i)
    d = ImageDraw.Draw(img); draw_carton(d, 560, y, 1.35, False); text_center(d, 560, y + 62, "SPACE EGGS (SORT OF)", 40, fill=(70, 76, 100))
    cam_move(lt, [(0, 560, 1060, 1.3), (2.2, 560, 1080, 1.4)]); return img


def _s1b(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 12)
    draw_fregg(img, 560, 1050, 1.75, -1.0, t, blink(t, 7), "joy" if 0.5 < lt < 1.6 else "happy", seed=1)
    cam_move(lt, [(0, 560, 1010, 1.15), (2.4, 560, 1030, 1.3)])
    tag(lt, 350, "frEGGs", 150, YEL, at=0.35, rot=3); return img


def _s1c(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 15)
    draw_fregg(img, 800 + 14 * math.sin(t * 2.1), 1130 - 26 * abs(math.sin(t * 2.6)), 0.85, -0.9, t, blink(t, 8), "happy", seed=3); d = ImageDraw.Draw(img)
    base = Q(1, "free-floating")
    rows = [("FR", "EE-FLOATING", "free-floating"), ("E", "VAPORATING", "evaporating"), ("G", "ASEOUS", "gaseous"), ("G", "LOBULES", "globules")]
    for i, (a, b, w) in enumerate(rows):
        dy, u = rise(lt, Q(1, w) - base + 0.12, 0.35, 70)
        if u <= 0: continue
        y = 640 + i * 175 + dy; wa, wb = text_w(a, 104), text_w(b, 66); x0 = 210
        d.rounded_rectangle([S(x0 - 34), S(y - 72), S(x0 + wa + wb + 44), S(y + 72)], radius=S(30), fill=(60, 44, 110), outline=(150, 130, 220), width=int(S(5)))
        text_center(d, x0 + wa / 2, y, a, 104, fill=(255, 210, 63)); text_center(d, x0 + wa + 10 + wb / 2, y + 12, b, 66, fill=WHITE)
    cam_move(lt, [(0, 540, 960, 1.0), (5.2, 525, 940, 1.12)]); return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "Astronomers"), _s1b), (Q(1, "That's"), _s1c)])


def s2(t, lt):
    img = space("warm").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 16, 21)
    motes(d, t, 6, 16, (0, 400, 1080, 1450), (170, 130, 190), 26)
    draw_fregg(img, 430, 1150, 2.3, -0.95, t, blink(t, 9), "happy", seed=4, look=(0.6, -0.6) if lt > Q(2, "long") else (0, 0))
    d = ImageDraw.Draw(img); th, tt = Q(2, "round"), Q(2, "long")
    cam_move(lt, [(0, 470, 1120, 1.35), (th, 480, 1110, 1.25), (tt + 0.5, 560, 1000, 1.06), (6, 565, 1000, 1.12)])
    if lt < th - 0.1: tag(lt, 350, "CLUMPS OF GAS + DUST", 84, WHITE, at=0.4, until=th - 0.1)
    elif lt < tt - 0.1: tag(lt, 350, "ROUND HEAD", 120, YEL, at=th, rot=3, until=tt - 0.1)
    else: tag(lt, 350, "LONG, WISPY TAIL", 104, PINK, at=tt)
    return img


def _s3a(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 25)
    draw_cygnus(d, 560, 960, 720, t, ease_in_out(prog(lt, 0.15, 1.8)), ease_in_out(prog(lt, 1.7, 0.7)))
    cam_move(lt, [(0, 560, 960, 1.0), (4, 560, 970, 1.12)])
    tag(lt, 350, "CYGNUS, THE SWAN", 104, WHITE, at=Q(3, "Cygnus") - 0.1); return img


def _s3b(t, lt):
    img = space("night").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 28)
    sit = craft.move(lt, 1.15, 0.5, 0.0, 1.0, 0.15)
    x, y = 580, 1230; draw_nest(d, x, y, 1.65, False)
    ex, op = face_at(lt, [(0, "happy"), (1.35, "joy")], t, 33)
    draw_swan(d, x - 30, y - 265 + 170 * sit, 1.75, t, op, ex, wing=max(0, math.sin(lt * 14)) * (1 - prog(lt, 0.9, 0.4)))
    for i, ex_ in enumerate((-105, 105)): draw_fregg(img, x + ex_, y - 42, 0.62, -math.pi / 2 + 0.25 * (2 * i - 1), t, blink(t, 31 + i), "happy" if lt < 1.4 else "wow", tail=0.0, seed=i, glow_a=0)
    d = ImageDraw.Draw(img)
    draw_nest(d, x, y, 1.65, True)
    cam_move(lt, [(0, 570, 1030, 1.15), (3, 570, 1050, 1.28)])
    tag(lt, 350, "SWAN EGGS. OBVIOUSLY.", 90, YEL, at=0.9, rot=2); return img


def s3(t, lt): return beats(t, lt, [(0, _s3a), (Q(3, "So yes"), _s3b)])


def _s4a(t, lt):
    img = space("deep").copy(); coalsack(img, 560, 1000, 900, t)
    k = ease_out(prog(lt, 0.4, 0.8))
    for i, (x, y, a, s) in enumerate(((470, 960, UP, 0.42), (660, 1070, RT, 0.36))): draw_fregg(img, x, y, s * (0.6 + 0.4 * k), a, t, blink(t, 41 + i), "happy", seed=i, glow_a=70)
    cam_move(lt, [(0, 560, 960, 1.02), (3.4, 560, 990, 1.3)])
    tag(lt, 350, "NORTHERN COALSACK", 98, WHITE, at=Q(4, "Northern") - 0.1); return img


def _s4b(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 12, 44)
    glow(img, 300, 1240, 150, (120, 190, 255), 90); d = ImageDraw.Draw(img); draw_earth(d, 300, 1240, 120)
    u = ease_in_out(prog(lt, 0.1, 1.6)); A, B, Cc = (400, 1140), (520, 760), (760, 800)
    for i, (px, py) in enumerate(curve(A, B, Cc, 16)[:int(17 * u) + 1 if u > 0 else 0]):
        if i % 2 == 0: E(d, px, py, 11, 11, (255, 236, 150), 0)
    for i in range(6): E(d, 790 + 60 * math.cos(i), 780 + 44 * math.sin(i * 1.3), 74, 60, (15, 12, 34), 0)
    draw_fregg(img, 760, 770, 0.34, UP, t, 1, face=False, glow_a=60); draw_fregg(img, 830, 815, 0.28, RT, t, 1, face=False, glow_a=0)
    cam_move(lt, [(0, 540, 1000, 1.08), (3, 550, 1000, 1.16)])
    tag(lt, 350, "~500 LIGHT-YEARS AWAY", 88, YEL, at=0.25, rot=2); return img


def _s4c(t, lt):
    img = space("night").copy(); coalsack(img, 620, 820, 700, t); d = ImageDraw.Draw(img)
    poly(d, spline([(-40, 1330), (250, 1270), (560, 1310), (860, 1260), (1120, 1310), (1120, 1960), (-40, 1960)], 8, True), (26, 34, 66), 0)
    folk(d, 520, 1395, 1.25, 1, t, body=(255, 138, 61), hands=((-0.05, 0.93), (0.82, 2.25)), look=(0.4, -0.9), expr="wow", style="bun")
    cam_move(lt, [(0, 560, 1000, 1.05), (4, 580, 980, 1.2)])
    tag(lt, 350, "A HOLE IN THE STARS?", 90, WHITE, at=0.5); return img


def s4(t, lt): return beats(t, lt, [(0, _s4a), (Q(4, "about 500") - 0.2, _s4b), (Q(4, "Clouds"), _s4c)])


def stars2(img, t, blow=0.0):
    draw_bigstar(img, 330, 1270, 118, t, (170, 214, 255), blink(t, 51), blow=blow, look=(0.5, -0.6))
    draw_bigstar(img, 560, 1345, 74, t + 2, (140, 180, 255), blink(t, 52), blow=blow, look=(0.6, -0.5))


def _s5a(t, lt):
    img = space("warm").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 12, 54)
    k = pop(prog(lt, Q(5, "Two big") - 0.1, 0.45))
    draw_fregg(img, 480, 860, 0.95, UP, t, blink(t, 55), "wow" if k > 0.3 else "happy", look=(0, 0.8), seed=0); draw_fregg(img, 790, 1080, 0.8, RT, t, blink(t, 56), look=(-0.7, 0.5), seed=2)
    if k > 0.02:
        draw_bigstar(img, 370, 1275, 125 * k, t, (170, 214, 255), blink(t, 51), look=(0.4, -0.7)); draw_bigstar(img, 610, 1330, 78 * k, t + 2, (140, 180, 255), blink(t, 52), look=(0.5, -0.7))
    cam_move(lt, [(0, 560, 1000, 1.12), (4.4, 560, 1060, 1.24)])
    tag(lt, 350, "WHO CARVED THEM?", 100, WHITE, at=0.2, until=Q(5, "Two big")) if lt < Q(5, "Two big") else tag(lt, 350, "2 BRIGHT STARS", 112, (120, 190, 255), at=Q(5, "Two big"), rot=2, after=Q(5, "Two big"))
    return img


def _s5b(t, lt):
    img = space("warm").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 10, 57)
    wind(d, 330, 1230, 760, 600, t, 14, 240, (170, 220, 255)); wind(d, 420, 1300, 1080, 900, t + 0.3, 12, 200, (210, 170, 255), seed=8)
    for i in range(16):   # thin gas puffs blown away
        u = (t * 0.33 + rnd(58, i)) % 1; a = -0.95 + 0.9 * (rnd(59, i) - 0.4); q = 230 + 760 * u; r = (40 + 34 * rnd(60, i)) * math.sin(math.pi * u)
        if r > 2: E(d, 380 + q * math.cos(a), 1250 + q * math.sin(a), r, r * 0.75, (150, 96, 150), 0)
    draw_fregg(img, 560, 830, 1.0, UP, t * 1.6, blink(t, 55), "sleepy", look=(-0.4, 0.8), seed=0); draw_fregg(img, 820, 1080, 0.82, RT, t * 1.6, blink(t, 56), "sleepy", look=(-0.8, 0.4), seed=2)
    draw_bigstar(img, 330, 1270, 125, t, (170, 214, 255), 1, blow=1, look=(0.6, -0.6)); draw_bigstar(img, 575, 1350, 76, t + 2, (140, 180, 255), 1, blow=1, look=(0.6, -0.6))
    cam_move(lt, [(0, 560, 1040, 1.1), (5, 570, 1020, 1.2)])
    tag(lt, 350, "WIND + ULTRAVIOLET LIGHT", 78, YEL, at=0.3); return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (Q(5, "Their winds"), _s5b)])


def s6(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 12, 64); tr = Q(6, "Their round")
    wind(d, 120, 1500, 900, 620, t, 14, 330, (150, 190, 240), seed=11)
    jit = 5 * math.sin(lt * 21) * (1 - prog(lt, tr - 0.3, 0.4))
    r = 0.25 + 0.75 * ease_in_out(prog(lt, tr, 0.7)); ex, op = face_at(lt, [(0, "sad"), (tr, "joy")], t, 65)
    draw_fregg(img, 560 + jit, 1090, 2.15, -0.95, t * (1.5 if lt < tr else 1), op if ex != "sad" else 1.0, ex, rim=r, seed=5, glow_a=30 + 80 * (lt > tr) if False else 90 if lt > tr + 0.35 else 0)
    cam_move(lt, [(0, 600, 1060, 1.12), (tr, 580, 1080, 1.22), (tr + 1.2, 560, 1100, 1.38), (6, 560, 1100, 1.42)])
    tag(lt, 350, "HOLD ON TIGHT!", 112, WHITE, at=0.2, until=tr - 0.05) if lt < tr - 0.05 else tag(lt, 350, "GLOWING RED EDGES", 98, PINK, at=tr + 0.2, rot=2, after=tr - 0.05)
    return img


def s7(t, lt):
    img = space("warm").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 14, 71); ti = Q(7, "Inside")
    k = ease_in_out(prog(lt, ti + 0.1, 0.9)); ex, op = face_at(lt, [(0, "happy"), (ti + 1.6, "joy")], t, 72)
    draw_fregg(img, 560, 1080, 2.3, -1.05, t, op, ex, inner=k, seed=6, face=k < 0.02)
    if k > 0.6: sparkles(ImageDraw.Draw(img), t, 560, 1080, 260, 7, (255, 236, 150))
    cam_move(lt, [(0, 570, 1040, 1.1), (ti, 560, 1060, 1.2), (ti + 1.3, 560, 1080, 1.62), (6, 560, 1080, 1.72)])
    tag(lt, 350, "LOOK INSIDE...", 108, WHITE, at=0.3, until=ti + 0.6) if lt < ti + 0.6 else tag(lt, 350, "BABY STARS!", 128, YEL, at=ti + 0.8, rot=3, after=ti + 0.6)
    return img


def _s8a(t, lt):
    img = space("deep").copy(); d = ImageDraw.Draw(img); twinkle(d, t, 10, 81)
    for i in range(24):
        c, r = i % 4, i // 4; k = pop(prog(lt, 0.15 + 0.07 * i, 0.3))
        if k > 0.03: draw_fregg(img, 270 + c * 195, 600 + r * 135, 0.37 * k, UP + 0.5 * math.sin(i), t, blink(t, 90 + i), seed=i, glow_a=0, tail=0.55)
    cam_move(lt, [(0, 560, 960, 1.02), (4, 560, 980, 1.1)])
    tag(lt, 350, "ABOUT 2 DOZEN SEEN", 96, WHITE, at=0.3); return img


def _s8b(t, lt):   # the clumps gently dissolve into the stars they were hiding, while thin gas puffs drift off
    u = ease_in_out(prog(lt, 0.7, 1.7)); spots = ((420, 960, 1.3, UP, 0), (740, 1160, 1.05, RT, 2)); A = B = None
    if u < 1:
        A = space("warm").copy(); twinkle(ImageDraw.Draw(A), t, 16, 84)
        for x, y, s, a, sd in spots: draw_fregg(A, x, y, 1.05 * s, a, t, blink(t, 85 + sd), "happy", seed=sd)
    if u > 0:
        B = space("warm").copy(); twinkle(ImageDraw.Draw(B), t, 16, 84)
        for i, (x, y, s, a, sd) in enumerate(spots):
            glow(B, x, y, 170 * s, (255, 224, 130), 150); draw_babystar(ImageDraw.Draw(B), x, y, 0.95 * s, t + i, blink(t, 88 + i), "joy" if lt > 2.4 else "happy")
        sparkles(ImageDraw.Draw(B), t, 570, 1050, 330, 9, (255, 240, 170))
    img = A if B is None else B if A is None else Image.blend(A, B, u); d = ImageDraw.Draw(img)
    for i, (x, y, s, a, sd) in enumerate(spots):
        for j in range(14):
            q = prog(lt, 0.6 + 0.05 * j, 1.7); r = 100 * s * 0.42 * math.sin(math.pi * q) * (0.6 + 0.4 * rnd(83, j)); an = j * 2 * math.pi / 14 + i; R = 100 * s * (0.9 + 2.4 * q)
            if r > 2: E(d, x + R * math.cos(an), y + R * math.sin(an) * 0.92, r, r * 0.85, DK if j % 2 else DK2, 0)
    cam_move(lt, [(0, 560, 1040, 1.3), (5, 565, 1040, 1.15)])
    tag(lt, 350, "ONE DAY: SHINE TIME", 94, YEL, at=1.7, rot=2); return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "One day"), _s8b)])


def s9(t, lt):
    img = space().copy(); d = ImageDraw.Draw(img); twinkle(d, t)
    pair(img, t, 1.1, 20, 110 + 10 * math.sin(t * 1.7), "joy" if lt < 1 else "happy")
    cam_move(lt, [(0, 560, 1000, 1.22), (2.6, 550, 960, 1.08)]); follow_tags(lt); return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.3, mids=[(3, [(0.0, "point", "excited"), (3.3, "rest", "surprised"), (4.4, "shrug", "happy")], {}),
                                                                      (7, [(0.0, "rest", "thinking"), (2.6, "cheer", "excited")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.15, "pop"), (a[1] + 0.5, "pop"), (a[1] + Q(1, "Astronomers") + 0.4, "sparkle"), (a[1] + Q(1, "evaporating") + .2, "tick"), (a[2] + Q(2, "round"), "pop"), (a[3] + Q(3, "Cygnus"), "pop"),
           (a[3] + Q(3, "So yes") + 1.5, "boing"), (a[4] + Q(4, "about 500"), "pop"), (a[5] + Q(5, "Two big"), "pop"), (a[6] + Q(6, "Their round") + .3, "sparkle"),
           (a[7] + Q(7, "Inside") + 0.9, "sparkle"), (a[8] + .4, "tick"), (a[8] + Q(8, "One day") + 1.8, "sparkle"), (a[9] + .2, "pop")]
    run2("ep041", "hubble_freggs_space_eggs", LINES, SCENES, sfx=SFX, seed=41, mascot=MASCOT)
