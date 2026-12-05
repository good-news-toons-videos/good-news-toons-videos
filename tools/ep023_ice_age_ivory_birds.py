"""Episode 023: Two ~40,000-year-old mammoth-ivory bird figurines from Hohle Fels Cave named "find of the year".
Sources: ScienceDaily (University of Tubingen release, Dec 2026), SciTechDaily, Smithsonian Magazine, Archaeology Magazine."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats, veil
from cast_cave import *
from epkit import run2, REPO

LINES = [
    "These birds are 40,000 years old, and tiny.",
    "Two little birds carved from mammoth ivory were found in Hohle Fels Cave, in southwestern Germany.",
    "Each is only about 2 centimeters long. One weighs 1.3 grams, the other just 0.7. Most figurines from that time are 3 to 9 centimeters.",
    "Archaeologists from the University of Tubingen found them in 2025, by sifting cave sediment through fine mesh.",
    "One bird is resting, maybe sitting on eggs. It could be a ptarmigan, a kind of grouse.",
    "The other has its wings spread, as if flying, landing or showing off.",
    "They lay about a meter and a half apart, and may be the work of a single artist.",
    "This week, the tiny pair was named the find of the year. Smaller than a thumbnail, and still the big winner.",
    "You can see them at the Museum of Prehistory and Ice Age Art in Blaubeuren until April 2027.",
    "Follow for a little good news every day.",
]

GREEN = (90, 210, 120)
VELVET = vgrad(SW, SH, (90, 40, 60), (140, 60, 80)).convert("RGBA")
TUNDRA = vgrad(SW, SH, (170, 210, 240), (225, 240, 250)).convert("RGBA")
_d = ImageDraw.Draw(TUNDRA)
_d.rectangle([0, S(1250), SW, SH], fill=(244, 248, 252))
wavy_band(_d, 1250, 16, 330, 0.2, (244, 248, 252))
for _i in range(8):
    E(_d, rnd(41, _i) * 1080, 1300 + rnd(42, _i) * 500, 40 + 30 * rnd(43, _i), 14, (200, 214, 230), 0)
poly(_d, [(-40, 1250), (200, 1000), (420, 1250)], (196, 212, 232), 5)
poly(_d, [(600, 1250), (880, 950), (1140, 1250)], (186, 204, 228), 5)


def stk(text, y, size, bg, lt, t0, fg=C["ink"], rot=-2, cx=470, dur=0.3):
    """sticker that always fits the safe box (shrinks until it does) and pops at t0."""
    while text_w(text, size) + 88 > 740 and size > 30:
        size -= 2
    hud(lambda im: sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, t0, dur)), rot=rot))


# ---------------------------------------------------------------- shared sets
def ledge_set(t, lt, rosette=0.0):
    img = make_cave_bg(1)
    d = ImageDraw.Draw(img)
    lamp_pool(img, 450, 930, 380, a=130)
    E(d, 540, 1090, 470, 90, ROCK_L, 6)                 # rock ledge
    E(d, 540, 1070, 450, 60, tint(ROCK_L, 1.15), 0)
    draw_lantern(d, 190, 1020, 1.4, t)
    glow(img, 190, 1020, 90, col=(255, 200, 120), a=150)
    d = ImageDraw.Draw(img)
    gl = 0.5 + 0.5 * math.sin(lt * 2.4)
    draw_figurine(d, 450, 1015, 1.25, "rest", rot=0.03 * math.sin(lt * 1.3), glint=gl if (lt % 2.6) < 1.3 else 0)
    draw_figurine(d, 690, 1000, 1.25, "wings", rot=-0.05 + 0.03 * math.sin(lt * 1.1 + 1), glint=(1 - gl) if (lt % 2.6) >= 1.3 else 0)
    if rosette > 0.02:
        draw_rosette(d, 870, 980 - 20 * (1 - rosette), 70 * rosette, t)
    motes(d, t, seed=23, n=16, area=(200, 650, 900, 1200), col=(255, 236, 190), drift=10)
    fg_blur(img, "rock", -80, 1300, 420, 260, col=(50, 34, 30), seed=3)
    return img


# ---------------------------------------------------------------- line 0: hook
def s0(t, lt):
    img = ledge_set(t, lt)
    d = ImageDraw.Draw(img)
    tx = move(lt, 3.0, 0.7, 1350, 880, antic=0.0)
    if tx < 1300:
        draw_hand_thumb(d, tx, 1330, 2.6, ang=-0.12)
    cam_move(lt, [(0, 570, 1010, 1.7), (3.0, 570, 1000, 1.85), (3.7, 600, 960, 1.1)])
    stk("40,000 YEARS OLD", 330, 104, C["yellow"], lt, -0.25)
    stk("AND TINY!", 520, 104, C["orange"], lt, 3.4, fg=C["white"], rot=3)
    return img


# ---------------------------------------------------------------- line 1: mammoth ivory, Hohle Fels
def _s1a(t, lt):
    img = TUNDRA.copy(); d = ImageDraw.Draw(img)
    draw_snow(d, t, seed=7, n=30, wind=30)
    x = 120 + 90 * lt
    draw_mammoth(d, x, 1330, 1.8, 1, lt * 3.2, walk=1.0)
    glow(img, x + 1.6 * 180, 1330 - 0.95 * 180, 70, col=(255, 250, 220), a=120)
    cam_move(lt, [(0, 520, 1080, 1.15), (3.2, 600, 1060, 1.3)])
    stk("MAMMOTH IVORY", 330, 104, C["white"], lt, 1.0)
    return img


def _s1b(t, lt):
    img = vgrad(SW, SH, (150, 205, 240), (220, 240, 250)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_clouds(d, t)
    poly(d, [(-60, 1500), (-60, 900), (180, 700), (520, 640), (860, 720), (1140, 860), (1140, 1500)], (150, 190, 110), 6)
    poly(d, [(250, 1260), (300, 930), (520, 850), (780, 930), (840, 1260)], (214, 206, 186), 7)    # limestone cliff
    for i in range(4):
        LN(d, [(330 + i * 120, 960 + 20 * (i % 2)), (360 + i * 120, 1200)], (190, 180, 160), 5)
    d.chord([S(430), S(1030), S(650), S(1330)], 180, 360, fill=(40, 30, 32), outline=INK, width=int(S(7)))   # cave mouth
    d.rectangle([0, S(1260), SW, SH], fill=(120, 180, 90))
    for i, x in enumerate((90, 960, 1010)):
        draw_tree(d, x, 1280, 420 + 60 * i, crown=(60, 140, 80), trunk=(110, 80, 56), seed=i + 4)
    draw_signpost(d, 790, 1300, "HOHLE FELS", 40)
    cam_move(lt, [(0, 540, 1060, 1.0), (3.3, 540, 1120, 1.25)])
    stk("HOHLE FELS CAVE", 330, 100, C["yellow"], lt, 0.3)
    stk("SOUTHWESTERN GERMANY", 510, 70, C["white"], lt, 1.7, rot=2)
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.2, _s1b)])


# ---------------------------------------------------------------- line 2: size + weight
def _s2a(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    glow(img, 470, 950, 300, col=(255, 220, 170), a=90)
    d = ImageDraw.Draw(img)
    draw_ruler(d, 250, 1110, 150, n=5)
    draw_figurine(d, 400, 1035, 1.75, "rest", glint=0.6 + 0.4 * math.sin(lt * 3))
    p = ease_out(prog(lt, 1.2, 0.6))
    if p > 0.02:   # bracket showing the 2 cm span
        LN(d, [(250, 1240), (250 + 300 * p, 1240)], C["orange"], 10)
        LN(d, [(250, 1215), (250, 1265)], C["orange"], 10)
        if p > 0.98: LN(d, [(550, 1215), (550, 1265)], C["orange"], 10)
    cam_move(lt, [(0, 480, 1080, 1.55), (3.4, 470, 1080, 1.7)])
    stk("ABOUT 2 CM LONG", 330, 104, C["yellow"], lt, 1.3)
    return img


def _s2b(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 900, 380, col=(255, 220, 170), a=70)
    d = ImageDraw.Draw(img)
    tilt = move(lt, 0.3, 0.9, 0.0, 0.7, antic=0.1)
    (lx, ly), (rx, ry) = draw_balance(d, 540, 1320, 2.2, tilt)
    draw_figurine(d, lx, ly - 30, 0.9, "rest")
    draw_figurine(d, rx, ry - 34, 0.9, "wings")
    camera(540, 960, 1.0)
    # labels follow the pans (z=1, so design coords = screen coords)
    hud(lambda im, lx=lx, ly=ly, lt=lt: sticker(im, lx, ly + 150, "1.3 g", 80, C["white"], scale=pop(prog(lt, 1.0, 0.3)), rot=-3))
    hud(lambda im, rx=rx, ry=ry, lt=lt: sticker(im, min(rx, 800), ry + 150, "0.7 g", 80, C["yellow"], scale=pop(prog(lt, 2.5, 0.3)), rot=3))
    stk("FEATHER-LIGHT", 330, 104, C["orange"], lt, 0.2, fg=C["white"])
    return img


def _s2c(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    glow(img, 500, 1000, 420, col=(255, 220, 170), a=60)
    d = ImageDraw.Draw(img)
    cm = 70; x0 = 120
    draw_ruler(d, x0, 1210, cm, n=10)
    shades = [((150, 110, 130), (120, 86, 104)), ((178, 140, 156), (150, 112, 130)), ((205, 172, 184), (176, 140, 154))]
    for i, size in enumerate([9, 6, 3]):            # size chart: nested silhouettes, all measured from 0 cm
        sc = pop(prog(lt, 0.5 + i * 0.45, 0.4))
        if sc > 0.05:
            s_ = size * cm / 175 * sc
            draw_figurine(d, x0 + 92 * s_, 1195 - 40 * s_, s_, "rest", col=shades[i][0], line=shades[i][1])
            hud(lambda im, i=i, size=size, sc=sc: sticker(im, x0 + size * cm - 10, 1290 + 0 * i, f"{size} cm", 40, C["white"], scale=sc))
    s2_ = 2 * cm / 175
    draw_figurine(d, x0 + 92 * s2_, 1195 - 40 * s2_, s2_, "rest", glint=0.7)
    cam_move(lt, [(0, 520, 1000, 1.0), (4.8, 520, 1000, 1.06)])
    stk("MOST WERE 3 TO 9 CM", 330, 96, C["white"], lt, 0.5)
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.3, _s2b), (6.9, _s2c)])


# ---------------------------------------------------------------- line 3: Tubingen, 2025, sieve
def _s3a(t, lt):
    img = make_cave_bg(2)
    d = ImageDraw.Draw(img)
    lamp_pool(img, 520, 1020, 360, a=120)
    draw_lantern(d, 860, 1100, 1.3, t)
    glow(img, 860, 1100, 80, col=(255, 200, 120), a=150)
    d = ImageDraw.Draw(img)
    # trestle + sieve, sediment falling into a bucket
    LN(d, [(380, 1300), (440, 1110)], INK, 10); LN(d, [(700, 1300), (640, 1110)], INK, 10)
    sx = draw_sieve(d, 540, 1110, 1.3, t, shake=1.0)
    falling_dirt(d, sx, 1150, t, w=260, h=180, n=24, seed=8)
    d.polygon([(S(450), S(1330)), (S(630), S(1330)), (S(610), S(1460)), (S(470), S(1460))], fill=(110, 130, 160), outline=INK)
    shadow(d, 300, 1330, 200, col=tint(SOIL, 0.8))
    draw_archaeologist(d, 300, 1330, 1.35, t, facing=1)
    hx = 300 + 0.31 * 135; hy = 1330 - 2.35 * 135
    beam = [(hx, hy), (560, 1040), (720, 1180)]
    d.polygon([(S(x), S(y)) for x, y in beam], fill=(255, 240, 190))
    draw_sieve(d, 540, 1110, 1.3, t, shake=1.0)
    motes(d, t, seed=31, n=12, area=(250, 800, 850, 1250), col=(255, 236, 190), drift=8)
    cam_move(lt, [(0, 540, 1100, 1.2), (3.8, 520, 1120, 1.35)])
    stk("UNIVERSITY OF TÜBINGEN", 330, 80, C["white"], lt, 0.6)
    stk("FOUND IN 2025", 510, 90, C["yellow"], lt, 3.1, rot=2)
    return img


def _s3b(t, lt):
    img = Image.new("RGBA", (SW, SH), SOIL + (255,)); d = ImageDraw.Draw(img)
    for i in range(40):
        E(d, rnd(51, i) * 1080, rnd(52, i) * 1920, 12 + 10 * rnd(53, i), 8, tint(SOIL, 1.15), 0)
    sh_ = 1.0 - ease_in_out(prog(lt, 2.2, 0.8))
    cx = draw_sieve(d, 540, 1000, 1.9, t, shake=0.6 * sh_, top=True)
    # sediment clumps on the mesh, shrinking as they are sifted away
    left = 1 - ease_in_out(prog(lt, 0.2, 2.3))
    for i in range(26):
        a = rnd(61, i) * 6.283; r = 60 + 280 * rnd(62, i)
        px = cx + math.cos(a) * r + 8 * math.sin(t * 20 + i) * sh_; py = 1000 + math.sin(a) * r
        rr = (14 + 18 * rnd(63, i)) * left
        if rr > 1: E(d, px, py, rr, rr * 0.8, (120, 90, 64), 3)
    rev = ease_out(prog(lt, 1.8, 0.8))
    draw_figurine(d, cx + 40, 990, 0.9, "wings", glint=rev * (0.6 + 0.4 * math.sin(lt * 5)))
    if left > 0.3:
        for i in range(6):
            E(d, cx + 10 + 30 * (i % 3), 975 + 22 * (i // 3), 20 * left, 16 * left, (120, 90, 64), 3)
    cam_move(lt, [(0, 540, 1000, 1.25), (4.0, 560, 990, 1.6)])
    stk("SIFTED THROUGH FINE MESH", 330, 80, C["yellow"], lt, 2.8)
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.7, _s3b)])


# ---------------------------------------------------------------- line 4: resting bird, eggs?, ptarmigan
def _s4a(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 980, 330, col=(255, 220, 170), a=90)
    d = ImageDraw.Draw(img)
    for i in range(3):
        sc = pop(prog(lt, 1.0 + i * 0.18, 0.35))
        if sc > 0.05:
            E(d, 430 + i * 105, 1110, 44 * sc, 56 * sc, (250, 244, 230), 5)
    draw_figurine(d, 540, 1010, 2.4, "rest", rot=0.02 * math.sin(lt * 1.5), glint=0.5)
    cam_move(lt, [(0, 540, 1030, 1.5), (3.0, 540, 1040, 1.7)])
    stk("SITTING ON EGGS?", 330, 104, C["white"], lt, 1.1)
    return img


def _s4b(t, lt):
    img = TUNDRA.copy(); d = ImageDraw.Draw(img)
    draw_snow(d, t, seed=12, n=26, wind=25)
    expr, op = face_at(lt, [(0, "happy"), (1.6, "wow")], t=t, seed=4)
    x = 420 + 60 * ease_in_out(prog(lt, 0.0, 3.4))
    shadow(d, x, 1305, 200, col=(214, 224, 236))
    draw_ptarmigan(d, x, 1300, 2.6, 1, t, open_=op, expr=expr, flap=0.08 * math.sin(lt * 3))
    cam_move(lt, [(0, 520, 1080, 1.3), (3.6, 540, 1060, 1.45)])
    stk("A PTARMIGAN?", 330, 110, C["yellow"], lt, 0.6)
    stk("A KIND OF GROUSE", 510, 76, C["white"], lt, 2.0, rot=2)
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.0, _s4b)])


# ---------------------------------------------------------------- line 5: wings spread -> flying, landing, showing off
def _s5a(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 960, 330, col=(255, 220, 170), a=90)
    d = ImageDraw.Draw(img)
    draw_figurine(d, 560, 1020, 2.5, "wings", rot=-0.08 + 0.05 * math.sin(lt * 2), glint=0.6)
    cam_move(lt, [(0, 540, 960, 1.4), (2.1, 540, 960, 1.6)])
    stk("WINGS SPREAD", 330, 110, C["white"], lt, 0.2)
    return img


def _s5b(t, lt):
    img = TUNDRA.copy(); d = ImageDraw.Draw(img)
    draw_clouds(d, t)
    x = -150 + 620 * lt; y = 820 - 60 * math.sin(lt * 2)
    draw_ptarmigan(d, x, y, 2.0, 1, t, flap=math.sin(lt * 9), fly=True, legs=False, expr="joy")
    camera(540, 900, 1.2)
    stk("FLYING?", 330, 120, C["yellow"], lt, 0.1)
    return img


def _s5c(t, lt):
    img = TUNDRA.copy(); d = ImageDraw.Draw(img)
    y = move(lt, 0.0, 0.55, 980, 1300, antic=0.0)
    sq = squash(lt, 0.55, amt=0.22)
    shadow(d, 540, 1305, 200 * (0.5 + 0.5 * prog(lt, 0, 0.55)), col=(214, 224, 236))
    flap = math.sin(lt * 12) * (1 - prog(lt, 0.4, 0.3))
    draw_ptarmigan(d, 540, y + 40 * sq, 2.2 * (1 + 0.0 * sq), 1, t, flap=flap, open_=blink(t, 3))
    camera(540, 1100, 1.35)
    stk("LANDING?", 330, 120, C["white"], lt, 0.1, rot=2)
    return img


def _s5d(t, lt):
    img = TUNDRA.copy(); d = ImageDraw.Draw(img)
    puff = move(lt, 0.1, 0.6, 0.0, 1.0, antic=0.15)
    shadow(d, 540, 1305, 220, col=(214, 224, 236))
    draw_ptarmigan(d, 540, 1300, 2.4, 1, t, puff=puff, flap=-0.2 * puff, expr="joy", open_=blink(t, 5))
    cam_move(lt, [(0, 520, 1060, 1.55), (1.5, 520, 1060, 1.7)])
    stk("SHOWING OFF?", 330, 110, C["orange"], lt, 0.1, fg=C["white"])
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (2.1, _s5b), (3.2, _s5c), (4.2, _s5d)], dur=0.22)


# ---------------------------------------------------------------- line 6: 1.5 m apart, one artist?
def _s6a(t, lt):
    img = Image.new("RGBA", (SW, SH), SOIL + (255,)); d = ImageDraw.Draw(img)
    for i in range(30):
        E(d, rnd(71, i) * 1080, rnd(72, i) * 1920, 14 + 12 * rnd(73, i), 9, tint(SOIL, 1.15), 0)
    for gx in range(0, 1081, 270):    # excavation grid strings (seen from above)
        LN(d, [(gx, 500), (gx, 1500)], (240, 230, 210), 4)
    for gy in range(500, 1501, 250):
        LN(d, [(0, gy), (1080, gy)], (240, 230, 210), 4)
    x1 = move(lt, 0.3, 1.2, 260, 830, antic=0.0)
    draw_tape(d, 260, x1, 1120, t)
    draw_figurine(d, 230, 1010, 0.8, "rest")
    draw_figurine(d, 850, 1010, 0.8, "wings")
    draw_flag_pin(d, 300, 1050, C["pink"]); draw_flag_pin(d, 890, 1050, C["teal"])
    cam_move(lt, [(0, 560, 1060, 1.12), (2.9, 560, 1060, 1.2)])
    stk("ABOUT 1.5 M APART", 330, 100, C["yellow"], lt, 1.5)
    return img


def _s6b(t, lt):
    img = vgrad(SW, SH, (44, 30, 34), (80, 56, 48)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.chord([S(120), S(560), S(960), S(1500)], 180, 360, fill=(170, 200, 230))      # bright cave mouth, snowy day
    d.rectangle([S(120), S(1030), S(960), S(1200)], fill=(240, 246, 252))
    draw_mammoth(d, 1000 - 110 * lt, 1180, 1.1, -1, lt * 3, walk=1.0, col=(70, 52, 50), sil=True)
    d.rectangle([0, S(1200), SW, SH], fill=(70, 50, 42))
    glow(img, 640, 1220, 260, col=(255, 170, 90), a=120)
    d = ImageDraw.Draw(img)
    draw_fire(d, 640, 1290, 1.3, t)
    draw_carver(d, 360, 1300, 1.5, t)
    fg_blur(img, "rock", 820, 1250, 380, 300, col=(30, 20, 20), seed=5)
    cam_move(lt, [(0, 520, 1080, 1.15), (2.6, 500, 1120, 1.35)])
    stk("40,000 YEARS AGO", 330, 92, C["white"], lt, 0.1)
    stk("ONE ARTIST?", 510, 110, C["yellow"], lt, 1.2, rot=3)
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.9, _s6b)])


# ---------------------------------------------------------------- line 7: find of the year + podium gag
def _s7a(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (160, 76, 96), n=16, speed=0.25)
    glow(img, 540, 1000, 330, col=(255, 220, 170), a=100)
    d = ImageDraw.Draw(img)
    E(d, 540, 1110, 330, 70, (200, 60, 80), 6)       # cushion
    draw_figurine(d, 430, 1040, 1.4, "rest", glint=0.6 + 0.4 * math.sin(lt * 4))
    draw_figurine(d, 660, 1030, 1.4, "wings", glint=0.6 + 0.4 * math.sin(lt * 4 + 2))
    draw_confetti(d, lt, 2.3, n=60, seed=23)
    cam_move(lt, [(0, 540, 1040, 1.45), (3.4, 540, 1020, 1.25)])
    stk("FIND OF THE YEAR!", 330, 104, C["yellow"], lt, 2.4)
    return img


def _s7b(t, lt):
    img = VELVET.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 900, lt, (160, 76, 96), n=16, speed=0.2)
    tx, ty = draw_podium(d, 540, 1330, 2.0)
    draw_figurine(d, tx - 20, ty - 18, 0.28, "rest", glint=0.8)
    th = move(lt, 0.9, 0.5, 0.0, 1.0, antic=0.0)
    if th > 0.02:
        draw_hand_thumb(d, tx + 110 + 200 * (1 - th), ty + 125, 1.0, ang=-0.1)
    ry = move(lt, 2.95, 0.5, -400, 1160, antic=0.0)
    if ry > -350:
        sq = squash(lt, 3.45, amt=0.15)
        draw_rosette(d, 540, ry, 165 * (1 + 0.1 * sq), t)
    cam_move(lt, [(0, 540, 1000, 1.05), (0.9, 560, 860, 1.85), (2.6, 560, 860, 1.95), (3.2, 540, 1020, 1.05)])
    shake(lt, 3.45, amp=6)
    if lt < 2.9:
        stk("SMALLER THAN A THUMBNAIL", 330, 80, C["white"], lt, 1.55)
    else:
        stk("THE BIG WINNER!", 330, 104, C["yellow"], lt, 3.45, rot=3)
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.4, _s7b)])


# ---------------------------------------------------------------- line 8: museum in Blaubeuren
def _s8a(t, lt):
    img = Image.new("RGBA", (SW, SH), (232, 222, 206, 255)); d = ImageDraw.Draw(img)
    draw_museum_wall(d, t)
    glow(img, 540, 860, 260, col=(255, 236, 190), a=110)
    d = ImageDraw.Draw(img)
    LN(d, [(540, 0), (540, 420)], INK, 6); d.chord([S(470), S(400), S(610), S(480)], 180, 360, fill=(60, 60, 80))   # pendant spot
    draw_case(d, 540, 1150, 420, 330)
    draw_figurine(d, 470, 1095, 0.6, "rest", glint=0.6); draw_figurine(d, 610, 1090, 0.6, "wings")
    vx = 1020 - 180 * ease_out(prog(lt, 0.0, 2.2))
    draw_person(d, vx, 1420, 1.5, lt * 6 * (1 - prog(lt, 1.8, 0.4)), -1, body=(120, 170, 230), run=0.35 * (1 - prog(lt, 1.8, 0.4)), hair=(90, 60, 40))
    cam_move(lt, [(0, 560, 1080, 1.0), (3.6, 580, 1060, 1.12)])
    stk("ICE AGE ART MUSEUM", 330, 92, C["white"], lt, 0.6)
    stk("BLAUBEUREN", 510, 100, C["yellow"], lt, 2.4, rot=2)
    return img


def _s8b(t, lt):
    img = Image.new("RGBA", (SW, SH), (232, 222, 206, 255)); d = ImageDraw.Draw(img)
    draw_museum_wall(d, t)
    glow(img, 540, 940, 330, col=(255, 236, 190), a=120)
    d = ImageDraw.Draw(img)
    draw_case(d, 540, 1200, 760, 520)
    E(d, 540, 1170, 300, 30, (200, 60, 80), 0)
    draw_figurine(d, 420, 1120, 1.2, "rest", glint=0.5 + 0.5 * math.sin(lt * 3))
    draw_figurine(d, 680, 1105, 1.2, "wings", glint=0.5 + 0.5 * math.sin(lt * 3 + 2))
    motes(d, t, seed=81, n=10, area=(200, 700, 880, 1180), col=(255, 250, 230), drift=8)
    cam_move(lt, [(0, 550, 1050, 1.3), (3.4, 550, 1050, 1.45)])
    stk("ON SHOW UNTIL APRIL 2027", 330, 80, C["yellow"], lt, 1.9)
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b)])


# ---------------------------------------------------------------- line 9: follow (mirrors the hook framing)
def s9(t, lt):
    img = ledge_set(t, lt + 4.0, rosette=pop(prog(lt, 0.2, 0.4)))
    cam_move(lt, [(0, 600, 980, 1.25), (2.6, 570, 1010, 1.7)])
    stk("FOLLOW", 330, 130, C["yellow"], lt, 0.0, rot=-3)
    stk("FOR DAILY GOOD NEWS", 520, 70, C["white"], lt, 0.4, rot=0)
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep023/timing.json"))["starts"]
    SFX = [(st[0] + 3.5, "pop"), (st[1] + 3.6, "pop"), (st[2] + 1.4, "pop"), (st[2] + 4.4, "pop"), (st[2] + 7.5, "pop"),
           (st[3] + 3.2, "pop"), (st[3] + 3.7 + 2.0, "sparkle"), (st[4] + 1.2, "pop"), (st[4] + 3.6, "pop"),
           (st[5] + 2.2, "pop"), (st[5] + 4.3, "pop"), (st[6] + 1.6, "pop"), (st[6] + 4.1, "pop"),
           (st[7] + 2.5, "sparkle"), (st[7] + 3.4 + 3.5, "boing"), (st[8] + 0.7, "pop"), (st[8] + 3.6 + 2.0, "pop")]
    run2("ep023", "ice_age_ivory_birds", LINES, SCENES, sfx=SFX, seed=23)
