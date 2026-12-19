"""Episode 032: CU Boulder describes the Miipʉvʉchi shrew (Sorex miipuvuchi), the first new US land mammal from newly
collected specimens since the pocket mouse Perognathus collis (Texas, 1938). STORE PROMO episode.
Sources: CU Boulder Today / EurekAlert (Dec 15, 2026), Deseret News (Dec 17, 2026); Journal of Mammalogy (Dec 14, 2026).
Refs: refs/episodes/ep032.md"""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_shrew import *
from cast_cave import draw_balance
from cast_snake import draw_name_tag, draw_student
from epcommon import st, mascot_track, calendar, sparkles, GREEN
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "No one had found a new US land mammal since 1938.",
    "Until now. Meet a brand-new species: a tiny shrew from the San Juan Mountains of southwestern Colorado.",
    "It's about three inches long, and it weighs less than a nickel. That makes it one of the smallest mammals known.",
    "Put it on a scale against a nickel, and the nickel wins.",
    "It's called the Miipʉvʉchi shrew, after the Ute word for tiny.",
    "The story began with a skull collected in 2012. Christy McCain of CU Boulder noticed its long, pointy nose and unusual teeth.",
    "In 2024, her team went back into the mountains to search. They caught just two more.",
    "They scanned the half-inch skull and sequenced its genome. It was a species no one had ever described.",
    "Only nine have been found, all between 7,600 and 8,500 feet. It likely has the smallest range of any mammal in Colorado. McCain says it could be a rare species.",
    "Follow for a little good news every day.",
]

YEL = C["yellow"]
MEADOW_SH = (110, 156, 80)


def meadow(t, kind="day"):
    img = mountains_bg(kind).copy(); d = ImageDraw.Draw(img)
    return img, d


def scurry(lt, x0, x1, t0, dur):
    """x along a scurry with little stops (pure function of lt)."""
    u = ease_in_out(prog(lt, t0, dur))
    return x0 + (x1 - x0) * u, (1 - abs(2 * u - 1) ** 3) if 0 < u < 1 else 0.0


# ---------------------------------------------------------------- 0 hook
def s0(t, lt):
    img, d = meadow(t)
    draw_moss_log(d, 830, 1290, 300)
    x, w = scurry(lt, 420, 600, 0.0, 2.2)
    shadow(d, x, 1342, 230, 26, col=MEADOW_SH)
    draw_shrew(d, x, 1340, 1.35, 1, phase=lt * 14, walk=max(w, 0.15), open_=blink(t, 1), sniff=1.0, expr="happy")
    craft.motes(d, t, seed=4, n=12, area=(0, 700, 1080, 1300), col=(255, 250, 220), drift=14)
    fg_blur(img, "grass", -60, 1500, 1200, 220, col=(70, 110, 60), seed=3)
    cam_move(lt, [(0, 560, 1180, 1.55), (4.5, 600, 1200, 1.7)])
    hud(lambda im, lt=lt: st(im, 360, "FIRST SINCE 1938", 104, YEL, at=-0.3, lt=lt, rot=-3))
    return img


# ---------------------------------------------------------------- 1 until now / where
def _s1a(t, lt):   # pops out of the mossy log: new species
    img, d = meadow(t)
    rise = ease_out(prog(lt, 0.1, 0.5))
    shadow(d, 560, 1352, 260, 30, col=MEADOW_SH)
    draw_shrew(d, 560, 1350 + 60 * (1 - rise), 1.6, 1, phase=lt * 6, rear=0.6 * rise, sniff=1.0, open_=blink(t, 2),
               expr="wow" if lt < 0.9 else "happy", squash=squash(lt, 0.6, 0.15))
    draw_moss_log(d, 560, 1420, 520, 1.1)
    if lt > 0.7:
        sparkles(d, t, 560, 1180, 220, n=6)
    cam_move(lt, [(0, 560, 1200, 1.6), (2.9, 560, 1180, 1.75)])
    hud(lambda im, lt=lt: st(im, 360, "UNTIL NOW!", 116, GREEN, fg=C["white"], at=0.05, lt=lt, rot=2))
    return img


def _s1b(t, lt):   # map: Colorado, pin in the south-west
    img = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA"); d = ImageDraw.Draw(img)
    px, py = draw_colorado(d, 540, 1000, 820)
    p = pop(prog(lt, 0.4, 0.4))
    if p > 0.05:
        glow(img, px, py - 40, 110 * p, col=(255, 236, 150), a=120)
        E(d, px, py - 60 * p, 28 * p, 28 * p, C["pink"], 6)
        LN(d, [(px, py - 32 * p), (px, py)], INK, 6)
    text_center(d, 540, 820, "COLORADO", 70, fill=(150, 110, 70))
    cam_move(lt, [(0, 540, 1000, 1.05), (2.7, 470, 1040, 1.25)])
    hud(lambda im, lt=lt: (st(im, 330, "SAN JUAN MOUNTAINS", 84, C["white"], at=0.5, lt=lt),
                           st(im, 480, "SOUTHWESTERN COLORADO", 60, YEL, at=1.1, lt=lt, rot=2)))
    return img


def _s1c(t, lt):   # wide: the San Juans, a tiny shrew in the meadow (high angle feel)
    img, d = meadow(t)
    x, w = scurry(lt, 360, 600, 0.1, 2.9)
    shadow(d, x, 1272, 90, 12, col=MEADOW_SH)
    draw_shrew(d, x, 1270, 0.5, 1, phase=lt * 14, walk=max(w, 0.1), open_=blink(t, 3))
    craft.motes(d, t, seed=6, n=10, area=(0, 600, 1080, 1250), col=(255, 255, 240), drift=10)
    cam_move(lt, [(0, 540, 1000, 1.0), (2.2, 520, 1080, 1.18)])
    hud(lambda im, lt=lt: st(im, 360, "A BRAND-NEW SPECIES", 90, YEL, at=0.1, lt=lt, rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.75, _s1b), (5.5, _s1c)])


# ---------------------------------------------------------------- 2 size: 3 inches, lighter than a nickel
def _ruler_inch(d, x0, y, px, n=4):
    w = px * n + 40
    d.rounded_rectangle([S(x0 - 20), S(y), S(x0 + w - 20), S(y + 90)], radius=S(10), fill=(250, 214, 120), outline=INK, width=int(S(5)))
    for i in range(n * 4 + 1):
        x = x0 + i * px / 4
        LN(d, [(x, y), (x, y + (40 if i % 4 == 0 else 20))], INK, 4 if i % 4 == 0 else 3)
        if i % 4 == 0 and i > 0:
            text_center(d, x, y + 64, f'{i // 4}"', 28)


def _s2a(t, lt):   # close: shrew along a ruler, 3 inches (body+head ~ 3 in)
    img = vgrad(SW, SH, (236, 246, 226), (214, 232, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1330), SW, SH], fill=(196, 222, 170))
    # the shrew's full length (tail tip to snout tip = 3.19 body units) spans exactly 3 inches on the ruler
    sx_, ss_ = 560, 1.15
    x0 = sx_ - 1.77 * 100 * ss_; inch = 3.19 * 100 * ss_ / 3
    _ruler_inch(d, x0, 1350, inch, 3)
    shadow(d, sx_, 1332, 300, 26, col=(170, 200, 150))
    draw_shrew(d, sx_, 1330, ss_, 1, phase=lt * 4, sniff=1.0, open_=blink(t, 4), look=(0.0, 0.6))
    a = ease_out(prog(lt, 0.4, 0.9))
    if a > 0:
        LN(d, [(x0, 1230), (x0 + 3 * inch * a, 1230)], C["pink"], 8)
        E(d, x0, 1230, 10, 10, C["pink"], 0); E(d, x0 + 3 * inch * a, 1230, 10, 10, C["pink"], 0)
    cam_move(lt, [(0, 540, 1250, 1.35), (3.3, 540, 1250, 1.45)])
    hud(lambda im, lt=lt: st(im, 360, "ABOUT 3 INCHES", 110, YEL, at=0.3, lt=lt, rot=-2))
    return img


def _s2b(t, lt):   # medium: shrew next to a nickel, weight labels
    img = vgrad(SW, SH, (236, 246, 226), (214, 232, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1330), SW, SH], fill=(196, 222, 170))
    shadow(d, 420, 1332, 320, 26, col=(170, 200, 150))
    draw_shrew(d, 420, 1330, 1.0, 1, phase=lt * 4, sniff=0.8, open_=blink(t, 5), look=(0.8, 0.2), expr="happy")
    craft.motes(d, t, seed=14, n=12, area=(0, 500, 1080, 1300), col=(255, 255, 255), drift=16)
    r = 80 * pop(prog(lt, 0.2, 0.45))
    if r > 2:
        draw_nickel(d, 690, 1290, r, edge=0.0)
    cam_move(lt, [(0, 560, 1220, 1.5), (3.3, 560, 1220, 1.6)])
    def hudf(im, lt=lt):
        st(im, 330, "LIGHTER THAN A NICKEL", 84, C["white"], at=0.4, lt=lt, rot=2)
        st(im, 480, "ONE OF THE SMALLEST MAMMALS", 56, YEL, at=1.9, lt=lt, rot=-2)
    hud(hudf)
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.25, _s2b)])


# ---------------------------------------------------------------- 3 humor: the scale, the nickel wins
def s3(t, lt):
    img = vgrad(SW, SH, (255, 240, 214), (250, 224, 190)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1380), SW, SH], fill=(214, 170, 120))
    tilt = -1.6 * (move(lt, 0.9, 0.7, 0.0, 1.0, antic=0.2))      # negative = right pan (nickel) goes down
    pans = draw_balance(d, 560, 1380, 1.6, tilt=tilt)
    (lx, ly), (rx, ry) = pans
    hop = max(0.0, math.sin(math.pi * prog(lt, 1.35, 0.55))) * 60
    ex, op = face_at(lt, [(0, "happy"), (1.2, "wow")], t=t, seed=7)
    draw_shrew(d, lx + 10, ly - 4 - hop, 0.55, 1, open_=op, expr=ex, phase=lt * 3, squash=squash(lt, 1.9, 0.2))
    draw_nickel(d, rx, ry - 34, 46, edge=0.55)
    shake(lt, 1.45, amp=7)
    cam_move(lt, [(0, 560, 1080, 1.35), (1.2, 560, 1080, 1.35), (3.6, 560, 1100, 1.48)])
    hud(lambda im, lt=lt: st(im, 360, "THE NICKEL WINS", 108, C["pink"], fg=C["white"], at=2.55, lt=lt, rot=-3))
    return img


# ---------------------------------------------------------------- 4 the name
def s4(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 560, 900, lt, (255, 236, 214), n=14, speed=0.25)
    p = ease_out(prog(lt, 0.1, 0.5))
    shadow(d, 700, 1352, 260, 26, col=(236, 214, 186))
    draw_shrew(d, 700, 1350, 1.1, -1, phase=lt * 5, sniff=1.0, rear=0.7, open_=blink(t, 8), look=(0.6, -0.6))
    if p > 0:
        draw_name_tag(img, 520, 880 + 120 * (1 - p), w=640, name="Miipʉvʉchi shrew", rot=-5, sub="(Me-poo-vooch)")
    cam_move(lt, [(0, 560, 1040, 1.25), (4.2, 560, 1040, 1.36)])
    hud(lambda im, lt=lt: st(im, 330, "UTE WORD FOR \u201cTINY\u201d", 92, YEL, at=1.6, lt=lt, rot=2))
    return img


# ---------------------------------------------------------------- 5 2012 skull, McCain, nose + teeth
def _s5a(t, lt):   # museum drawer + calendar 2012
    img = vgrad(SW, SH, (226, 214, 196), (206, 190, 170)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(4):
        d.rounded_rectangle([S(120), S(300 + i * 260), S(960), S(520 + i * 260)], radius=S(14), fill=(176, 132, 92), outline=INK, width=int(S(6)))
        E(d, 540, 410 + i * 260, 30, 14, (230, 200, 140), 4)
    slide = ease_out(prog(lt, 0.1, 0.8))
    draw_drawer(d, 540, 1080 + 60 * slide, w=780, h=380, tag="2012")
    draw_skull(d, 470, 1060 + 60 * slide, 0.9)
    calendar(img, 560, 700, "YEAR", "2012", prog(lt, 0.6, 0.5), col=(120, 170, 230), w=300, h=300)
    cam_move(lt, [(0, 540, 960, 1.15), (3.6, 540, 1000, 1.3)])
    hud(lambda im, lt=lt: st(im, 360, "A SKULL FROM 2012", 96, C["white"], at=0.2, lt=lt))
    return img


def _s5b(t, lt):   # researcher with a magnifier (three-quarter, over the drawer)
    img = vgrad(SW, SH, (226, 214, 196), (206, 190, 170)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1300), SW, SH], fill=(176, 132, 92))
    draw_drawer(d, 640, 1360, w=540, h=260, tag="2012")
    draw_skull(d, 600, 1350, 0.7)
    lens = draw_student(d, 300, 1500, 2.0, facing=1, t=t, lens_rot=-0.9, body=(120, 90, 170), hair=(70, 46, 34))
    craft.motes(d, t, seed=9, n=8, area=(0, 600, 1080, 1250), col=(255, 248, 230), drift=6)
    cam_move(lt, [(0, 520, 1120, 1.4), (2.8, 560, 1150, 1.5)])
    hud(lambda im, lt=lt: st(im, 330, "CHRISTY McCAIN, CU BOULDER", 66, YEL, at=0.15, lt=lt, rot=-2))
    return img


def _s5c(t, lt):   # macro insert: the skull, nose + teeth called out
    img = vgrad(SW, SH, (40, 52, 80), (24, 32, 56)).convert("RGBA"); d = ImageDraw.Draw(img)
    glow(img, 540, 980, 420, col=(120, 160, 220), a=60)
    craft.motes(d, t, seed=17, n=16, area=(0, 500, 1080, 1500), col=(150, 180, 230), drift=20)
    draw_skull(d, 540, 1000, 3.3, ang=0.03 * math.sin(lt * 1.2))
    a1 = ease_out(prog(lt, 0.4, 0.4)); a2 = ease_out(prog(lt, 1.6, 0.4))
    if a1 > 0:
        LN(d, [(860, 820), (860 + 40 * a1, 820 + 130 * a1)], YEL, 9)
    if a2 > 0:
        LN(d, [(620, 1260), (620 + 20 * a2, 1260 - 120 * a2)], C["pink"], 9)
    cam_move(lt, [(0, 560, 1000, 1.15), (3.4, 600, 1000, 1.28)])
    def hudf(im, lt=lt):
        st(im, 330, "LONG, POINTY NOSE", 92, YEL, at=0.4, lt=lt, rot=-2)
        st(im, 1270, "UNUSUAL TEETH", 84, C["pink"], fg=C["white"], at=1.6, lt=lt, rot=2, cx=560)
    hud(hudf)
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.2, _s5b), (6.4, _s5c)])


# ---------------------------------------------------------------- 6 2024 search, two more
def _s6a(t, lt):   # team hikes the slope with traps
    img, d = meadow(t, "day")
    off = -120 * ease_in_out(prog(lt, 0.0, 3.2))
    for i, (x, col) in enumerate([(520, (90, 130, 210)), (760, (120, 90, 170))]):
        draw_person(d, x + off, 1420 + 20 * i, 1.5, phase=lt * 6 + i, facing=-1, body=col, run=0.35, hat=None)
    draw_trap(d, 300, 1340, 0.9)
    calendar(img, 600, 760, "BACK IN", "2024", prog(lt, 0.2, 0.5), col=(61, 190, 110), w=300, h=300)
    cam_move(lt, [(0, 560, 1150, 1.2), (3.0, 520, 1170, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "BACK TO THE MOUNTAINS", 84, C["white"], at=0.2, lt=lt))
    return img


def _s6b(t, lt):   # two shrews peek out beside the traps
    img, d = meadow(t)
    draw_trap(d, 380, 1330, 1.1); draw_trap(d, 760, 1350, 1.1)
    for i, (x, f, t0) in enumerate([(420, 1, 0.2), (700, -1, 0.7)]):
        u = ease_out(prog(lt, t0, 0.45))
        if u > 0:
            shadow(d, x, 1352, 200 * u, 22, col=MEADOW_SH)
            draw_shrew(d, x, 1350 + 40 * (1 - u), 0.95 * (0.6 + 0.4 * u), f, phase=lt * 5 + i, sniff=1.0, open_=blink(t, 10 + i), rear=0.4)
    craft.motes(d, t, seed=15, n=12, area=(0, 700, 1080, 1300), col=(255, 255, 230), drift=16)
    cam_move(lt, [(0, 560, 1220, 1.55), (2.6, 560, 1230, 1.68)])
    hud(lambda im, lt=lt: st(im, 360, "JUST 2 MORE", 120, YEL, at=0.7, lt=lt, rot=-3))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.95, _s6b)])


# ---------------------------------------------------------------- 7 scan + genome = new species
def _s7a(t, lt):
    img = vgrad(SW, SH, (232, 238, 248), (206, 216, 234)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_ct(d, 560, 1000, 2.0, t=lt, scan=(lt * 0.5) % 1.0)
    draw_skull(d, 560, 1000, 0.9, ang=0.15 * math.sin(lt * 1.5))
    cam_move(lt, [(0, 560, 1040, 1.2), (3.3, 560, 1040, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "HALF-INCH SKULL, SCANNED", 80, C["white"], at=0.1, lt=lt))
    return img


def _s7b(t, lt):
    img = vgrad(SW, SH, (40, 52, 80), (24, 32, 56)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_dna(d, 560, 1000, 900, lt)
    if lt > 1.4:
        sparkles(d, t, 560, 1000, 360, n=8)
    cam_move(lt, [(0, 560, 1000, 1.1), (3.4, 560, 1000, 1.22)])
    def hudf(im, lt=lt):
        st(im, 330, "GENOME SEQUENCED", 96, YEL, at=0.1, lt=lt, rot=-2)
        st(im, 480, "NEW TO SCIENCE!", 96, GREEN, fg=C["white"], at=1.5, lt=lt, rot=2)
    hud(hudf)
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.2, _s7b)])


# ---------------------------------------------------------------- 8 nine found, elevation band, smallest range, rare
def _s8a(t, lt):
    img = vgrad(SW, SH, (236, 246, 226), (214, 232, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(9):
        c, r = i % 3, i // 3
        u = pop(prog(lt, 0.15 + 0.22 * i, 0.3))
        if u > 0.02:
            x, y = 330 + c * 220, 760 + r * 230
            draw_shrew(d, x - 40, y + 60, 0.55 * u, 1, phase=lt * 4 + i, open_=blink(t, 20 + i), sniff=0.6)
    cam_move(lt, [(0, 560, 980, 1.12), (4.0, 560, 980, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "ONLY 9 FOUND", 120, YEL, at=0.1, lt=lt, rot=-2))
    return img


def _s8b(t, lt):   # elevation band on a mountainside
    img, d = meadow(t)
    a = ease_out(prog(lt, 0.3, 0.8))
    if a > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rectangle([0, S(860), SW * a, S(1060)], fill=(255, 220, 90, 110))
        img.alpha_composite(lay)
        LN(d, [(0, 860), (1080 * a, 860)], YEL, 6); LN(d, [(0, 1060), (1080 * a, 1060)], YEL, 6)
    text_center(d, 330, 830, "8,500 FT", 48, fill=INK) if a > 0.9 else None
    text_center(d, 330, 1095, "7,600 FT", 48, fill=INK) if a > 0.9 else None
    shadow(d, 560, 1003, 120, 14, col=(70, 100, 80))
    draw_shrew(d, 560, 1000, 0.55, 1, phase=lt * 8, walk=0.5, open_=blink(t, 30))
    cam_move(lt, [(0, 540, 960, 1.15), (4.0, 560, 960, 1.28)])
    hud(lambda im, lt=lt: st(im, 330, "7,600 TO 8,500 FEET", 90, C["white"], at=0.4, lt=lt))
    return img


def _s8c(t, lt):   # the tiny range on the Colorado map
    img = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA"); d = ImageDraw.Draw(img)
    px, py = draw_colorado(d, 540, 1000, 820)
    r = 26 * pop(prog(lt, 0.3, 0.4))
    if r > 1:
        glow(img, px, py, 80, col=(255, 236, 150), a=100)
        E(d, px, py, r, r * 0.7, C["pink"], 5)
    text_center(d, 540, 820, "COLORADO", 70, fill=(150, 110, 70))
    craft.motes(d, t, seed=12, n=10, area=(80, 500, 1000, 1500), col=(255, 255, 255), drift=8)
    cam_move(lt, [(0, 540, 1000, 1.05), (2.8, 500, 1040, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "SMALLEST RANGE IN COLORADO", 72, YEL, at=0.3, lt=lt))
    return img


def _s8d(t, lt):   # close-up: could be rare
    img, d = meadow(t)
    shadow(d, 560, 1352, 360, 30, col=MEADOW_SH)
    draw_shrew(d, 560, 1350, 1.9, -1, phase=lt * 5, sniff=1.0, open_=blink(t, 31), look=(0.5, -0.2))
    craft.motes(d, t, seed=16, n=14, area=(0, 700, 1080, 1300), col=(255, 255, 230), drift=18)
    fg_blur(img, "grass", -60, 1500, 1200, 220, col=(70, 110, 60), seed=5)
    cam_move(lt, [(0, 560, 1180, 1.5), (2.6, 560, 1170, 1.62)])
    hud(lambda im, lt=lt: st(im, 330, "IT COULD BE RARE", 104, C["white"], at=0.3, lt=lt, rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b), (7.6, _s8c), (10.6, _s8d)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, d = meadow(t)
    draw_moss_log(d, 830, 1290, 300)
    shadow(d, 600, 1342, 230, 26, col=MEADOW_SH)
    draw_shrew(d, 600, 1340, 1.35, 1, phase=lt * 5, sniff=1.0, open_=blink(t, 1), expr="happy", rear=0.3)
    craft.motes(d, t, seed=4, n=12, area=(0, 700, 1080, 1300), col=(255, 250, 220), drift=14)
    fg_blur(img, "grass", -60, 1500, 1200, 220, col=(70, 110, 60), seed=3)
    cam_move(lt, [(0, 600, 1200, 1.7), (2.6, 560, 1180, 1.55)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, YEL, at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.3, lt=lt, rot=0)))
    return img


def hero(d, lt):
    draw_shrew(d, 520, 960, 1.5, 1, phase=lt * 5, sniff=1.0, rear=0.5, open_=blink(lt + 1.0, 3), expr="happy")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[
        (3, [(0.0, "point", "excited"), (1.3, "rest", "surprised"), (2.4, "shrug", "happy")], {}),
        (7, [(0.0, "rest", "thinking"), (3.4, "cheer", "excited")], {}),
    ])


if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep032/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 0.3, "sparkle"), (st_[1] + 2.75 + 0.5, "pop"), (st_[2] + 0.4, "pop"), (st_[2] + 3.25 + 0.5, "pop"),
           (st_[3] + 1.5, "tick"), (st_[3] + 3.0, "boing"), (st_[4] + 0.3, "pop"), (st_[5] + 0.8, "pop"), (st_[5] + 6.4 + 0.5, "pop"),
           (st_[6] + 2.95 + 0.8, "pop"), (st_[7] + 3.2 + 1.6, "sparkle"), (st_[8] + 0.3, "pop"), (st_[8] + 3.6 + 0.5, "pop"),
           (st_[8] + 7.6 + 0.4, "pop"), (st_[9] + 0.2, "pop")]
    run2("ep032", "colorado_shrew_new_mammal", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(hero), seed=32, mascot=MASCOT)
