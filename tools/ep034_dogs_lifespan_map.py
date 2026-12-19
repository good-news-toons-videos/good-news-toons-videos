"""Episode 034: Dog Aging Project (Texas A&M-led; GeroScience): across US states, dog death rates track human death rates;
41,047 dogs, median follow-up ~2.1 years. STORE PROMO episode.
Sources: Texas A&M / EurekAlert (Dec 7, 2026), dvm360 (Dec 7, 2026), HealthDay via MedicineNet (Dec 11, 2026).
Refs: refs/episodes/ep034.md"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_dog import *
from cast_solar import solar_bg
from cast_cave import draw_rosette
from cast_snake import hand_pos
from cast_health import draw_hand
from epcommon import st, mascot_track, calendar, sparkles, draw_us, us_outline, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "41,000 dogs just taught scientists something about us.",
    "Researchers with the Dog Aging Project, led by a team at Texas A&M, followed more than 41,000 dogs across the U.S.",
    "Owners filled in detailed health surveys, and the team tracked them for a median of about two years.",
    "Then they compared each state's dog death rates with its human death rates, from 2019 to 2023.",
    "The pattern matched, even after adjusting for size and breed. Where people tend to live longer, dogs tend to live longer too.",
    "Small dogs had a median lifespan of 13 to 14 years. Giant breeds, about 9 to 10.",
    "And mixed breeds tended to outlive purebreds of the same size. Sorry, fancy pedigree.",
    "Why the link? As the researchers put it, we drink the same water, breathe the same air, and share the same home.",
    "Next, the team will test those home environments directly, so our dogs can help show what keeps everyone healthy.",
    "Follow for a little good news every day.",
]
YEL = C["yellow"]
GSH = (120, 176, 100)
PAPER = (255, 247, 236)


def park():
    img = solar_bg().copy()
    return img, ImageDraw.Draw(img)


def dog_crowd(d, t, lt, n_rows=4, y0=1000, grow=1.0, seed=3):
    """rows of little dogs trotting in place (the 41,000)."""
    kinds = ["mixed", "small", "giant"]
    for r in range(n_rows):
        for c in range(6):
            i = r * 6 + c
            if rnd(seed, i) > grow:
                continue
            x = 150 + c * 160 + (60 if r % 2 else 0); y = y0 + r * 130
            draw_dog(d, x, y, 0.42 + 0.06 * r, kinds[i % 3], 1 if (i % 2) else -1, phase=lt * 6 + i, walk=0.4, wag=1.0,
                     open_=blink(t, 40 + i), col=[None, (120, 84, 60), (60, 56, 60), None, (236, 200, 120), None][i % 6])


# ---------------------------------------------------------------- 0 hook
def _s0a(t, lt):
    img, d = park()
    dog_crowd(d, t, lt, 4, 1120)
    cam_move(lt, [(0, 540, 1200, 1.15), (2.6, 540, 1220, 1.25)])
    hud(lambda im, lt=lt: st(im, 340, "41,000 DOGS", 128, YEL, at=-0.3, lt=lt, rot=-3))
    return img


def _s0b(t, lt):   # dog and owner look at each other
    img, d = park()
    shadow(d, 640, 1402, 300, 30, col=GSH)
    draw_dog(d, 640, 1400, 1.5, "mixed", -1, phase=lt * 5, wag=1.0, open_=blink(t, 2), look=(0.6, -0.5), tongue=0.6)
    draw_owner(d, 330, 1420, 2.1, facing=1)
    cam_move(lt, [(0, 520, 1150, 1.3), (2.2, 520, 1140, 1.4)])
    hud(lambda im, lt=lt: st(im, 340, "...ABOUT US", 116, C["white"], at=0.1, lt=lt, rot=2))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.5, _s0b)])


# ---------------------------------------------------------------- 1 Dog Aging Project, Texas A&M, 41,000+ dogs across the US
def _s1a(t, lt):
    img = vgrad(SW, SH, (150, 206, 240), (110, 180, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    pts = draw_us(d, 540, 1000, 800)
    n = int(60 * ease_out(prog(lt, 0.2, 3.0)))
    for i in range(n):   # paws stay inside the mainland part of the outline
        u, v = 0.1 + 0.72 * rnd(60, i), 0.18 + 0.42 * rnd(61, i)
        x, y = 540 - 400 + u * 800, 1000 - 232 + v * 464
        draw_paw_1x_s(d, x, y, 16)
    cnt = int(41000 * ease_out(prog(lt, 0.2, 3.0)))
    cam_move(lt, [(0, 540, 1000, 1.05), (4.0, 540, 1000, 1.14)])
    def hudf(im, lt=lt, cnt=cnt):
        st(im, 330, "DOG AGING PROJECT", 92, C["white"], at=0.1, lt=lt, rot=-2)
        st(im, 1300, ("41,000+ DOGS" if cnt >= 41000 else f"{cnt:,} DOGS"), 88, YEL, at=0.3, lt=lt, rot=2)
    hud(hudf)
    return img


def draw_paw_1x_s(d, x, y, r, col=(255, 138, 61)):
    E(d, x, y + r * 0.35, r * 0.62, r * 0.5, col, 0)
    for dx, dy in [(-0.62, -0.25), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.25)]:
        E(d, x + dx * r, y + dy * r, r * 0.22, r * 0.27, col, 0)


def _s1b(t, lt):   # the research team with a dog and a clipboard
    img = vgrad(SW, SH, (236, 240, 248), (214, 222, 236)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1380), SW, SH], fill=(196, 206, 224))
    draw_person(d, 330, 1420, 1.9, 0, 1, body=(250, 250, 255), skin=(198, 140, 100), hair=(40, 30, 26), pants=(60, 70, 90))
    draw_person(d, 780, 1430, 1.8, 0, -1, body=(250, 250, 255), skin=(240, 190, 150), hair=(150, 90, 50), pants=(60, 70, 90))
    shadow(d, 560, 1452, 240, 24, col=(170, 182, 206))
    draw_dog(d, 560, 1450, 1.0, "giant", 1, phase=lt * 4, wag=1.0, open_=blink(t, 4), look=(0.4, -0.6))
    draw_survey(d, 760, 1080, 0.55, ticks=int(prog(lt, 0.3, 2.0) * 5))
    cam_move(lt, [(0, 540, 1180, 1.25), (4.3, 560, 1170, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "LED BY TEXAS A&M", 96, YEL, at=0.1, lt=lt, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (4.3, _s1b)])


# ---------------------------------------------------------------- 2 surveys, ~2 years
def _s2a(t, lt):
    img = vgrad(SW, SH, (255, 240, 214), (250, 226, 196)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(214, 170, 120))
    draw_doghouse_home(d, 820, 1400, 1.4)
    draw_owner(d, 330, 1440, 2.0, facing=1, body=(255, 110, 150))
    draw_survey(d, 560, 900, 0.9, ticks=int(prog(lt, 0.3, 2.4) * 5))
    shadow(d, 560, 1452, 200, 22, col=(190, 150, 104))
    draw_dog(d, 560, 1450, 0.9, "small", -1, phase=lt * 4, wag=1.0, open_=blink(t, 5), look=(0.6, -0.6))
    cam_move(lt, [(0, 540, 1150, 1.2), (3.0, 540, 1130, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "HEALTH SURVEYS", 104, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def _s2b(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 540, 960, lt, (255, 236, 214), n=14, speed=0.25)
    calendar(img, 540, 900, "TRACKED FOR", "~2 YRS", prog(lt, 0.0, 0.5), col=(61, 190, 110), w=440, h=380)
    shadow(d, 540, 1352, 220, 24, col=(236, 214, 186))
    draw_dog(d, 540, 1350, 1.0, "mixed", 1, phase=lt * 6, walk=1.0, wag=1.0, open_=blink(t, 6))
    cam_move(lt, [(0, 540, 1050, 1.12), (3.0, 540, 1050, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "MEDIAN: ABOUT 2 YEARS", 84, YEL, at=0.2, lt=lt, rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.0, _s2b)])


# ---------------------------------------------------------------- 3 state by state: dogs vs people, 2019-2023
SHADE = [(120, 200, 140), (180, 220, 140), (250, 214, 120), (250, 170, 110)]


def shaded_us(d, cx, cy, w, reveal=1.0, seed=70):
    """the US map split into a rough grid of 'states', shaded in 4 bands (illustrative, not data)."""
    pts = draw_us(d, cx, cy, w)
    h = w * 0.58
    cols, rows = 8, 4
    for i in range(cols):
        for j in range(rows):
            k = i * rows + j
            if rnd(seed + 1, k) > reveal:
                continue
            x0 = cx - w / 2 + w * (0.05 + 0.9 * i / cols); y0 = cy - h / 2 + h * (0.15 + 0.6 * j / rows)
            col = SHADE[int(rnd(seed, k) * 4)]
            d.rounded_rectangle([S(x0 + 4), S(y0 + 4), S(x0 + w * 0.9 / cols - 4), S(y0 + h * 0.6 / rows - 4)], radius=S(8), fill=col)
    return pts


def _s3(kind):
    def shot(t, lt):
        img = vgrad(SW, SH, (150, 206, 240), (110, 180, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
        shaded_us(d, 540, 920, 760, reveal=ease_out(prog(lt, 0.1, 1.6)))
        if kind == "dog":
            draw_dog(d, 560, 1420, 0.9, "mixed", 1, phase=lt * 4, wag=1.0, open_=blink(t, 7))
            label = "DOGS, STATE BY STATE"
        else:
            draw_person(d, 560, 1460, 1.4, 0, 1, body=(90, 170, 240))
            label = "PEOPLE, 2019-2023"
        cam_move(lt, [(0, 540, 1040, 1.05), (3.6, 540, 1040, 1.1)])
        hud(lambda im, lt=lt: st(im, 330, label, 88, YEL if kind == "dog" else C["white"], at=0.1, lt=lt, rot=-2))
        return img
    return shot


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3("dog")), (3.4, _s3("person"))])


# ---------------------------------------------------------------- 4 the pattern matched; live longer together
def _s4a(t, lt):
    img = vgrad(SW, SH, (150, 206, 240), (110, 180, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    off = 220 * (1 - ease_in_out(prog(lt, 0.2, 1.2)))
    shaded_us(d, 540 - off, 860 - off * 0.6, 620)
    shaded_us(d, 540 + off, 860 + off * 0.6, 620)
    if lt > 1.5:
        c = pop(prog(lt, 1.5, 0.4))
        LN(d, [(470, 1240), (520, 1290), (640, 1150)], GREEN, 26 * c + 1)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.8, 540, 1000, 1.12)])
    def hudf(im, lt=lt):
        st(im, 330, "THE PATTERN MATCHED", 88, GREEN, fg=C["white"], at=1.4, lt=lt, rot=-2)
        st(im, 480, "EVEN AFTER SIZE + BREED", 64, C["white"], at=2.4, lt=lt, rot=2)
    hud(hudf)
    return img


def _s4b(t, lt):   # older person + grey-muzzled dog on the porch, both content
    img = vgrad(SW, SH, (255, 236, 200), (255, 214, 170)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(196, 140, 96))
    for i in range(6):
        d.rectangle([S(i * 190), S(1400), S(i * 190 + 180), S(1420)], fill=(176, 120, 80))
    draw_doghouse_home(d, 780, 1400, 1.6)
    draw_person(d, 380, 1420, 2.0, 0, 1, body=(150, 120, 240), skin=(226, 170, 128), hair=(220, 220, 226), pants=(80, 80, 110))
    shadow(d, 600, 1452, 220, 24, col=(170, 120, 80))
    draw_dog(d, 600, 1450, 1.0, "mixed", -1, phase=lt * 4, wag=1.0, open_=blink(t, 8), look=(0.6, -0.7), col=(214, 206, 196))
    hp = pop(prog(lt, 0.6, 0.4))
    if hp > 0.05:
        draw_heart(d, 490, 980 - 30 * prog(lt, 0.6, 3.0), 50 * hp)
    cam_move(lt, [(0, 540, 1150, 1.2), (4.0, 520, 1140, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "LONGER LIVES, TOGETHER", 82, YEL, at=0.1, lt=lt, rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.7, _s4b)])


# ---------------------------------------------------------------- 5 small 13-14 years, giant 9-10
def _s5(breed, label, scale):
    def shot(t, lt):
        img, d = park()
        x = move(lt, 0.0, 0.8, 1180, 560, antic=0.0)
        shadow(d, x, 1402, 120 + 200 * scale, 26, col=GSH)
        draw_dog(d, x, 1400, scale, breed, -1, phase=lt * 7, walk=1.0 - prog(lt, 0.7, 0.3), wag=1.0, open_=blink(t, 9), tongue=0.5)
        cam_move(lt, [(0, 560, 1150, 1.25), (3.3, 560, 1140, 1.35)])
        hud(lambda im, lt=lt: st(im, 340, label, 104, YEL, at=0.5, lt=lt, rot=-2))
        return img
    return shot


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5("small", "SMALL: 13\u201314 YEARS", 1.6)), (3.2, _s5("giant", "GIANT: ABOUT 9\u201310", 1.25))])


# ---------------------------------------------------------------- 6 humor: mixed breeds outlive purebreds; sorry, fancy pedigree
def s6(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(220, 196, 160))
    shadow(d, 360, 1402, 240, 24, col=(200, 176, 140)); shadow(d, 760, 1402, 240, 24, col=(200, 176, 140))
    ex, op = face_at(lt, [(0, "happy"), (3.4, "wow")], t=t, seed=11)
    draw_dog(d, 760, 1400, 1.15, "giant", -1, phase=lt * 2, wag=0.2 if lt > 3.4 else 0.6, open_=op, expr=ex, col=(214, 186, 130))
    # the purebred's rosette droops at "sorry, fancy pedigree"
    droop = ease_out(prog(lt, 3.6, 0.6))
    draw_rosette(d, 700 + 60 * droop, 1060 + 240 * droop, 60, t=lt, col=(80, 110, 220))
    hopy = 30 * max(0.0, math.sin(math.pi * prog(lt, 1.2, 0.5)))   # a happy little hop
    draw_dog(d, 360, 1400 - hopy, 1.15, "mixed", 1, phase=lt * 6, wag=1.0, open_=blink(t, 12), tongue=0.8)
    cam_move(lt, [(0, 560, 1150, 1.2), (3.4, 560, 1150, 1.2), (5.6, 600, 1130, 1.32)])
    def hudf(im, lt=lt):
        st(im, 330, "MIXED BREEDS LIVED LONGER", 76, GREEN, fg=C["white"], at=0.4, lt=lt, rot=-2)
        st(im, 490, "SORRY, FANCY PEDIGREE", 76, C["pink"], fg=C["white"], at=3.9, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 7 same water, same air, same home
def _s7a(t, lt):
    img = vgrad(SW, SH, (236, 246, 255), (214, 232, 248)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1400), SW, SH], fill=(200, 214, 230))
    draw_person(d, 360, 1420, 2.0, 0, 1, body=(61, 190, 110))
    hx, hy = hand_pos(360, 1420, 2.0, 1)
    draw_glass(d, hx + 8, hy + 30, 0.7, t=lt)          # held in the near hand (computed, not guessed)
    E(d, hx, hy + 8, 17, 17, (240, 190, 150), 5)      # fingers wrapped round the glass
    d.chord([S(560), S(1350), S(760), S(1450)], 180, 360, fill=(120, 196, 246), outline=INK, width=int(S(6)))
    shadow(d, 720, 1402, 200, 20, col=(180, 196, 214))
    draw_dog(d, 760, 1400, 1.0, "mixed", -1, phase=lt * 3, wag=0.8, open_=blink(t, 13), tongue=0.6 + 0.4 * math.sin(lt * 6))
    cam_move(lt, [(0, 540, 1180, 1.25), (2.6, 560, 1180, 1.32)])
    hud(lambda im, lt=lt: st(im, 330, "SAME WATER", 116, C["white"], at=0.6, lt=lt, rot=-2))
    return img


def _s7b(t, lt):
    img, d = park()
    draw_breeze(d, 120, 760, 840, t=lt)
    draw_person(d, 380, 1420, 1.9, lt * 5, 1, body=(255, 140, 50), run=0.3)
    draw_dog(d, 680, 1400, 1.0, "small", 1, phase=lt * 8, walk=1.0, wag=1.0, open_=blink(t, 14))
    cam_move(lt, [(0, 540, 1150, 1.18), (2.2, 520, 1150, 1.26)])
    hud(lambda im, lt=lt: st(im, 330, "SAME AIR", 120, YEL, at=0.1, lt=lt, rot=2))
    return img


def _s7c(t, lt):
    img, d = park()
    draw_doghouse_home(d, 540, 1350, 2.2)
    draw_dog(d, 760, 1420, 0.9, "giant", -1, phase=lt * 3, wag=1.0, open_=blink(t, 15))
    craft.motes(d, t, seed=21, n=12, area=(0, 500, 1080, 1300), col=(255, 255, 240), drift=12)
    cam_move(lt, [(0, 540, 1100, 1.12), (2.8, 540, 1080, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "SAME HOME", 120, GREEN, fg=C["white"], at=0.1, lt=lt, rot=-2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (2.6, _s7b), (4.9, _s7c)])


# ---------------------------------------------------------------- 8 next: test the home environments; dogs help everyone stay healthy
def _s8a(t, lt):
    img, d = park()
    draw_doghouse_home(d, 760, 1380, 1.4)
    draw_person(d, 360, 1430, 1.9, 0, 1, body=(250, 250, 255), skin=(198, 140, 100), hair=(40, 30, 26), arms_up=0.0)
    hx, hy = hand_pos(360, 1430, 1.9, 1)
    draw_flask(d, hx + 60, hy + 30, 0.8, liquid=(120, 200, 240))   # held in the near hand
    E(d, hx + 60, hy - 50, 16, 16, (198, 140, 100), 5)   # fingers on the flask neck
    sparkles(d, t, hx + 60, hy - 30, 90, n=4)
    cam_move(lt, [(0, 560, 1150, 1.22), (3.2, 580, 1140, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "NEXT: TEST THE HOMES", 86, C["white"], at=0.1, lt=lt, rot=-2))
    return img


def _s8b(t, lt):
    img, d = park()
    draw_person(d, 300, 1420, 2.0, 0, 1, body=(255, 110, 150), arms_up=0.6 + 0.3 * math.sin(lt * 4))
    draw_person(d, 520, 1440, 1.4, 0, 1, body=(90, 170, 240), arms_up=0.5)
    shadow(d, 760, 1442, 240, 24, col=GSH)
    draw_dog(d, 760, 1440 - 26 * abs(math.sin(lt * 5)), 1.1, "mixed", -1, phase=lt * 5, wag=1.0, open_=blink(t, 16), tongue=0.8)
    for i in range(3):
        u = (lt * 0.4 + i / 3) % 1.0
        a = min(1.0, 5 * min(u, 1 - u))
        if a > 0.05:
            draw_heart(d, 400 + i * 180, 1050 - 220 * u, 34 * a)
    cam_move(lt, [(0, 540, 1150, 1.15), (3.2, 540, 1140, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "HEALTHIER, TOGETHER", 92, YEL, at=0.1, lt=lt, rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.2, _s8b)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, d = park()
    dog_crowd(d, t, lt, 4, 1120)
    cam_move(lt, [(0, 540, 1220, 1.25), (2.6, 540, 1200, 1.15)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


def hero(d, lt):
    draw_dog(d, 500, 1010, 1.25, "mixed", 1, phase=lt * 5, wag=1.0, open_=blink(lt + 1.0, 3), tongue=0.7)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (4, [(0.0, "rest", "surprised"), (1.8, "cheer", "excited")], {}),
        (6, [(0.0, "point", "happy"), (3.5, "shrug", "wink")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep034/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[0] + 2.6, "pop"), (st_[1] + 0.3, "pop"), (st_[1] + 4.4, "pop"), (st_[2] + 0.3, "tick"), (st_[2] + 3.1, "pop"),
           (st_[3] + 0.3, "pop"), (st_[4] + 1.6, "sparkle"), (st_[4] + 3.8, "pop"), (st_[5] + 0.6, "pop"), (st_[5] + 3.7, "pop"),
           (st_[6] + 0.5, "pop"), (st_[6] + 4.0, "boing"), (st_[7] + 0.7, "pop"), (st_[7] + 2.7, "whoosh"), (st_[7] + 5.0, "pop"),
           (st_[8] + 0.3, "sparkle"), (st_[8] + 3.3, "pop"), (st_[9] + 0.2, "pop")]
    run2("ep034", "dogs_people_lifespan_map", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(hero), seed=34, mascot=MASCOT)
