"""Episode 029: A garter snake collected in Mexico in 1965 turns out to be a new species, Thamnophis citlaltepetl.
Sources: ScienceDaily (Dec 9, 2026, Illinois Natural History Survey release), EurekAlert (Dec 7, 2026), Dexerto (Dec 10, 2026).
Journal: ZooKeys 1299: 67 (2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from cast_snake import *
from cast_space import calendar_card
from cast_outback import draw_pin
from epkit import run2, REPO

LINES = [
    "This snake waited 57 years.",
    "It was collected in Mexico in 1965, and decades later ended up in a natural history collection in Illinois, still unnamed.",
    "In 2022, a student named Nathan Kutok noticed it looked different, with a bold stripe running down its back.",
    "So the team measured about 50 features on each snake, from tail length to eye size and scales.",
    "They compared it with five or six related species, using 15 to 20 specimens of each.",
    "Then they read its DNA. It differed from its closest garter snake relatives by about five percent.",
    "With Mexican colleagues, they found six more, in the cloud forests of Hidalgo and Veracruz.",
    "Its name honors Citlaltepetl, the Indigenous name for Pico de Orizaba. Only about 5 percent of Mexico's suitable cloud forest is protected.",
    "Fifty-seven years for a name tag? Worth the wait.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
LAB = vgrad(SW, SH, (226, 232, 240), (200, 210, 224)).convert("RGBA")
NAME = "Thamnophis citlaltepetl"
_SHELF = {}


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def shelf_bg(kind="hook"):
    """cached collection wall. 'hook' leaves a gap on the 3rd shelf where the hero jar stands."""
    if kind not in _SHELF:
        img = Image.new("RGBA", (SW, SH), (0, 0, 0, 255)); d = ImageDraw.Draw(img)
        if kind == "hook":
            draw_shelves(d, 0, y0=590, rows=4, gap=330, x_skip=(330, 700, 2))
        else:
            draw_shelves(d, 0, y0=520, rows=5, gap=300, seed=9)
        _SHELF[kind] = img
    return _SHELF[kind].copy()


def hero_coil(d, t, lt, x=500, y=1215, s=0.9, lean=0.0, rise=1.0, expr="happy", op=1.0, tongue=0.0, body=None):
    draw_snake(d, coil_path(x, y, s, rise, lean, t), s, open_=op, expr=expr, tongue=tongue, body=body)


# ---------------------------------------------------------------- 0 hook: snake in a jar, tapping the glass
def s0(t, lt):
    img = shelf_bg("hook"); d = ImageDraw.Draw(img)
    # two taps on the glass: lean out, bump, settle (anticipation + overshoot via move)
    lean = move(lt, 0.5, 0.45, 0.0, 1.55) if lt < 1.15 else move(lt, 1.15, 0.5, 1.55, 0.3)
    if lt > 1.65:
        lean = move(lt, 1.65, 0.4, 0.3, 1.55) if lt < 2.2 else move(lt, 2.2, 0.6, 1.55, 0.6)
    for th in (0.95, 2.05):
        shake(lt, th, amp=6, dur=0.2, seed=int(th * 10))
    expr, op = face_at(lt, [(0, "happy"), (0.9, "wow"), (2.6, "happy")], t=t, seed=3)
    draw_jar(d, 500, 1250, 1.85, "back", slosh=0.4 * math.sin(lt * 5) * max(0, 1 - abs(lt - 1.2)))
    hero_coil(d, t, lt, s=1.05, lean=-lean, expr=expr, op=op, tongue=max(0, math.sin((lt - 2.7) * 7)) if lt > 2.7 else 0)
    draw_jar(d, 500, 1250, 1.85, "front", tag="1965", tag_size=46)
    fg_blur(img, "bar", -80, 1580, 1240, 70, col=(90, 60, 40), seed=1)
    cam_move(lt, [(0, 500, 1080, 1.55), (3.9, 500, 1060, 1.68)])
    hud(lambda im, lt=lt: (st(im, 330, "57 YEARS", 130, C["yellow"], at=-0.3, lt=lt, rot=-3),
                           st(im, 510, "STILL WAITING...", 74, C["white"], at=1.9, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 collected 1965 -> Illinois collection -> unnamed
def _s1a(t, lt):   # wide cloud forest, 1965: snake gliding through the grass
    img = cloudforest_bg(1.0); d = ImageDraw.Draw(img)
    draw_volcano(d, 760, 1000, 640, 430)
    draw_tree_fern(d, 150, 1480, 430, t, seed=1)
    draw_tree_fern(d, 940, 1470, 380, t, seed=2)
    x = 480 + 300 * ease_in_out(prog(lt, 0.0, 3.4))
    draw_snake(d, slither_path(x, 1395, 460, 1, lt * 1.2), 1.0, open_=blink(t, 5), tongue=max(0, math.sin(lt * 6)) * 0.8)
    cam_move(lt, [(0, 560, 1300, 1.15), (3.4, 580, 1320, 1.25)])
    hud(lambda im, lt=lt: (st(im, 330, "MEXICO", 120, GREEN_STK, fg=C["white"], at=0.1, lt=lt),
                           calendar_card(im, 640, 640, "COLLECTED", "1965", ease_out(prog(lt, 0.6, 0.5)), size=110, w=380, h=330)))
    return img


def _s1b(t, lt):   # high-angle: the jar slides onto a crowded Illinois shelf
    img = shelf_bg("wall"); d = ImageDraw.Draw(img)
    jx = move(lt, 0.2, 0.9, 1300, 520)
    glow(img, jx, 980, 190, col=(255, 240, 170), a=90); d = ImageDraw.Draw(img)
    draw_jar(d, jx, 1120, 1.45, "back")
    hero_coil(d, t, lt, x=jx, y=1090, s=0.8, rise=0.35, expr="sleepy", op=1.0)
    draw_jar(d, jx, 1120, 1.45, "front", tag="1965", tag_size=34)
    d.rectangle([S(-10), S(1120), S(1090), S(1154)], fill=SNK["wood"], outline=INK, width=int(S(6)))
    cam_move(lt, [(0, 540, 1080, 1.05), (3.0, 540, 1040, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "ILLINOIS", 120, C["white"], at=0.2, lt=lt),
                           st(im, 500, "NATURAL HISTORY COLLECTION", 60, C["yellow"], at=0.7, lt=lt, rot=2)))
    return img


def _s1c(t, lt):   # macro insert: the jar's tag, years flipping, the name line blank
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW, SH], fill=SNK["fluid"])
    for i in range(9):
        E(d, 120 + rnd(5, i) * 840, (1700 - ((lt * 60 + rnd(6, i) * 1400) % 1400)), 14, 14, (236, 248, 240), 3)
    # giant tag
    d.rounded_rectangle([S(170), S(760), S(910), S(1250)], radius=S(24), fill=SNK["tag"], outline=INK, width=int(S(8)))
    text_center(d, 540, 850, "SPECIMEN", 54, path=FONT_XB)
    text_center(d, 540, 960, "MEXICO · 1965", 64)
    text_center(d, 330, 1110, "NAME:", 56, path=FONT_XB)
    k = int(3 * (lt * 2.2)) % 4
    text_center(d, 640, 1110, "?" * (1 + k % 3), 74, fill=C["pink"])
    LN(d, [(450, 1150), (840, 1150)], INK, 5)
    yr = int(1965 + (2022 - 1965) * ease_in_out(prog(lt, 0.3, 2.4)))
    cam_move(lt, [(0, 540, 1000, 1.25), (3.0, 540, 1020, 1.35)])
    hud(lambda im, lt=lt, yr=yr: (st(im, 330, "STILL UNNAMED", 104, C["pink"], fg=C["white"], at=0.1, lt=lt),
                                  st(im, 520, str(yr), 120, C["white"], at=0.2, lt=lt, rot=3)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.4, _s1b), (6.5, _s1c)])


# ---------------------------------------------------------------- 2 2022: a student notices the stripe
def _s2a(t, lt):   # over-the-shoulder: big blurred shoulder in front, student + jar on a lab bench
    img = LAB.copy(); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1330), SW, SH], fill=(176, 140, 104))
    d.rectangle([0, S(1310), SW, S(1340)], fill=(140, 104, 76))
    draw_jar(d, 330, 1320, 1.25, "back")
    hero_coil(d, t, lt, x=330, y=1292, s=0.72, rise=0.9, lean=0.4, op=blink(t, 8))
    draw_jar(d, 330, 1320, 1.25, "front", tag="1965", tag_size=30)
    lr = move(lt, 0.4, 0.8, 0.5, 0.0)
    draw_student(d, 680, 1560, 2.1, -1, t, lens_rot=lr, lens_r=80)
    fg_blur(img, "rock", -330, 820, 640, 1200, col=(50, 60, 90), seed=3)   # big dark blurred shoulder (OTS)
    cam_move(lt, [(0, 520, 1180, 1.2), (4.2, 500, 1180, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "2022", 130, C["yellow"], at=0.1, lt=lt),
                           st(im, 510, "NATHAN KUTOK, STUDENT", 66, C["white"], at=0.9, lt=lt, rot=2)))
    return img


def _s2b(t, lt):   # macro through the lens: the back stripe lights up
    img = Image.new("RGBA", (SW, SH), (40, 52, 70, 255)); d = ImageDraw.Draw(img)
    E(d, 540, 1000, 470, 470, SNK["fluid"], 16)
    hi = ease_out(prog(lt, 0.6, 0.6))
    pts = slither_path(1150, 1040, 1500, 1, lt * 0.8, amp=60, waves=0.9, speed=1.5)
    if hi > 0.02:
        glow(img, 540, 1000, 260 * hi, col=(255, 240, 160), a=int(100 * hi))
    d = ImageDraw.Draw(img)
    draw_snake(d, pts, 2.6, stripe=tint(SNK["stripe"], 1.0 + 0.15 * hi))
    # mask outside the lens
    lay = Image.new("L", (SW, SH), 255); ImageDraw.Draw(lay).ellipse([S(80), S(540), S(1000), S(1460)], fill=0)
    img.paste((40, 52, 70, 255), (0, 0), lay)
    d = ImageDraw.Draw(img)
    d.ellipse([S(70), S(530), S(1010), S(1470)], outline=INK, width=int(S(26)))
    d.ellipse([S(82), S(542), S(998), S(1458)], outline=(150, 90, 50), width=int(S(10)))
    cam_move(lt, [(0, 540, 1000, 1.0), (3.9, 540, 1000, 1.08)])
    hud(lambda im, lt=lt: st(im, 330, "BOLD BACK STRIPE", 100, C["yellow"], at=0.7, lt=lt, rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.2, _s2b)])


# ---------------------------------------------------------------- 3 measuring ~50 features
def _s3a(t, lt):   # top-down tray: straight snake, calipers sliding along, counter
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(80), S(700), S(1000), S(1360)], radius=S(30), fill=(246, 246, 250), outline=INK, width=int(S(8)))
    pts = slither_path(900, 1000, 760, 1, 0.0, amp=10, waves=1.0, speed=0)
    draw_snake(d, pts, 1.15, open_=blink(t, 9), expr="happy")
    cx = 140 + 520 * ease_in_out(prog(lt, 0.3, 3.0))
    draw_calipers(d, cx, 1170, 300, open_=0.4 + 0.3 * math.sin(lt * 2), s=0.8)
    n = int(50 * ease_in_out(prog(lt, 0.2, 3.0)))
    cam_move(lt, [(0, 540, 1040, 1.1), (3.6, 540, 1040, 1.2)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"{n} FEATURES", 120, C["yellow"], at=0.05, lt=lt),
                                st(im, 510, "ON EACH SNAKE", 70, C["white"], at=0.5, lt=lt, rot=2)))
    return img


def _s3b(t, lt):   # close-up: calipers on the eye, scale dots ticking
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (252, 236, 214), n=14, speed=0.15)
    pts = slither_path(560, 1080, 900, 1, lt * 0.6, amp=24, waves=0.8, speed=1.2)
    expr, op = face_at(lt, [(0, "happy"), (1.4, "wow"), (2.4, "happy")], t=t, seed=4)
    draw_snake(d, pts, 2.2, open_=op, expr=expr)
    jaw = 0.25 + 0.2 * ease_out(prog(lt, 0.3, 0.6))
    draw_calipers(d, 330, 800, 420, open_=jaw, s=1.0)
    for i in range(6):
        if lt > 1.2 + i * 0.25:
            E(d, 190 + i * 60, 1240 + 8 * math.sin(i), 16, 16, C["pink"], 4)
    cam_move(lt, [(0, 520, 1000, 1.35), (3.4, 540, 1010, 1.48)])
    hud(lambda im, lt=lt: (st(im, 330, "TAIL · EYES · SCALES", 84, C["white"], at=0.1, lt=lt),))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.6, _s3b)])


# ---------------------------------------------------------------- 4 compared with 5-6 related species, 15-20 each
def _s4a(t, lt):   # high angle: lineup of cousins, the newcomer highlighted
    img = vgrad(SW, SH, (210, 222, 236), (236, 240, 246)).convert("RGBA"); d = ImageDraw.Draw(img)
    hi = ease_out(prog(lt, 1.5, 0.5))
    draw_lineup(d, t, 150, 560, hi=hi, n=5, gap=150, L=600, s=0.72, open_=blink(t, 11))
    cam_move(lt, [(0, 540, 1000, 1.05), (3.2, 540, 1020, 1.12)])
    hud(lambda im, lt=lt: st(im, 330, "5 OR 6 RELATED SPECIES", 84, C["yellow"], at=0.1, lt=lt))
    return img


def _s4b(t, lt):   # medium: shelves of jars, rows lighting up one by one, counter 15 -> 20
    img = shelf_bg("wall"); d = ImageDraw.Draw(img)
    k = int(5 * ease_in_out(prog(lt, 0.2, 2.2)))
    for r in range(k):
        y = 520 + r * 300
        glow(img, 540, y - 90, 200, col=(255, 236, 150), a=70)
    d = ImageDraw.Draw(img)
    n = int(15 + 5 * ease_in_out(prog(lt, 0.4, 2.2)))
    cam_move(lt, [(0, 540, 900, 1.35), (3.1, 540, 1000, 1.25)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"{n} OF EACH", 120, C["white"], at=0.05, lt=lt, rot=2),
                                st(im, 510, "15 TO 20 SPECIMENS", 68, C["yellow"], at=0.6, lt=lt)))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.2, _s4b)])


# ---------------------------------------------------------------- 5 DNA: about 5% different
def _s5a(t, lt):
    img = vgrad(SW, SH, (60, 64, 120), (110, 90, 160)).convert("RGBA"); d = ImageDraw.Draw(img)
    glow(img, 540, 1000, 300, col=(150, 200, 255), a=60); d = ImageDraw.Draw(img)
    draw_dna(d, 540, 1000, 820 * ease_out(prog(lt, 0.0, 0.8)) + 1, t)
    motes(d, t, seed=5, n=16, area=(0, 600, 1080, 1400), col=(200, 220, 255))
    cam_move(lt, [(0, 540, 1000, 1.25), (3.6, 540, 1000, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "READING ITS DNA", 104, C["white"], at=0.1, lt=lt))
    return img


def _s5b(t, lt):   # two snakes side by side + the difference bar
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    b, s_ = COUSINS[3]
    draw_snake(d, slither_path(900, 820, 640, 1, lt * 1.1, amp=20), 1.0, body=b, stripe=s_, open_=blink(t, 2))
    draw_snake(d, slither_path(900, 1080, 640, 1, lt * 1.1 + 1, amp=20), 1.0, open_=blink(t, 6), expr="joy" if lt > 2.2 else "happy")
    text_center(d, 330, 730, "COUSIN", 44, path=FONT_XB); text_center(d, 330, 990, "NEW SPECIES", 44, path=FONT_XB, fill=(40, 120, 70))
    draw_dna_bar(d, 160, 1300, 760, ease_out(prog(lt, 0.4, 1.0)), diff=0.05 * pop(prog(lt, 1.4, 0.35)))
    cam_move(lt, [(0, 540, 1050, 1.2), (3.6, 540, 1080, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "~5% DIFFERENT", 116, C["pink"], fg=C["white"], at=1.4, lt=lt, rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.4, _s5b)])


# ---------------------------------------------------------------- 6 six more found in cloud forests
def _s6a(t, lt):   # wide forest: two researchers, snakes popping up one by one (1..6)
    img = cloudforest_bg(1.0); d = ImageDraw.Draw(img)
    draw_tree_fern(d, 120, 1470, 470, t, seed=3)
    draw_tree_fern(d, 990, 1460, 420, t, seed=4)
    draw_person(d, 250 + 40 * lt, 1500, 1.5, lt * 4, 1, body=(230, 120, 70), hat=(200, 160, 90), run=0.25)
    draw_person(d, 380 + 40 * lt, 1510, 1.4, lt * 4 + 1, 1, body=(90, 170, 120), hat=(170, 120, 80), run=0.25)
    k = int(6 * ease_in_out(prog(lt, 0.4, 2.4)) + 0.001)
    spots = [(620, 1490), (770, 1520), (830, 1470), (570, 1590), (700, 1620), (800, 1570)]
    for i, (x, y) in enumerate(spots[:k]):
        p = pop(prog(lt, 0.4 + i * 0.4, 0.3))
        hero_coil(d, t + i, lt, x=x, y=y - 40, s=0.6 * max(0.05, p), rise=0.8, op=blink(t, 20 + i))
    cam_move(lt, [(0, 560, 1260, 1.1), (3.2, 600, 1300, 1.2)])
    hud(lambda im, lt=lt, k=k: st(im, 330, f"{max(k, 1)} MORE FOUND" if k < 6 else "6 MORE FOUND", 110, GREEN_STK, fg=C["white"], at=0.4, lt=lt))
    return img


def _s6b(t, lt):   # medium on misty ridges with two place pins
    img = cloudforest_bg(1.0); d = ImageDraw.Draw(img)
    for i, (x, y, lab, at) in enumerate(((320, 1060, "HIDALGO", 0.3), (720, 1180, "VERACRUZ", 1.1))):
        p = pop(prog(lt, at, 0.35))
        if p > 0.05:
            draw_pin(d, x, y, 1.3 * p, C["pink"])
            text_center(d, x, y + 70, lab, 44, fill=INK)
    draw_tree_fern(d, 950, 1520, 520, t, seed=5)
    cam_move(lt, [(0, 540, 1150, 1.2), (3.2, 520, 1130, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "CLOUD FORESTS", 108, C["white"], at=0.1, lt=lt, rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.2, _s6b)])


# ---------------------------------------------------------------- 7 name honors Citlaltepetl; only ~5% protected
def _s7a(t, lt):   # low angle: the snake on a rock looking up at the snowy peak
    img = vgrad(SW, SH, (150, 196, 236), (230, 236, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    draw_volcano(d, 560, 1250, 1100, 760)
    for i in range(5):
        E(d, (lt * 30 + i * 260) % 1300 - 100, 640 + 40 * i, 120, 34, (250, 252, 255), 0)
    poly(d, [(-40, 1700), (180, 1380), (560, 1330), (760, 1500), (900, 1920), (-40, 1920)], (120, 110, 104), 6)
    up = ease_out(prog(lt, 0.3, 0.8))
    hero_coil(d, t, lt, x=360, y=1420, s=1.0, rise=0.6 + 0.5 * up, lean=0.3, op=blink(t, 12), expr="wow" if lt > 0.8 else "happy")
    fg_blur(img, "grass", 640, 1640, 520, 280, col=(50, 80, 60), seed=8)
    cam_move(lt, [(0, 540, 1180, 1.15), (5.0, 520, 1120, 1.05)])
    hud(lambda im, lt=lt: (st(im, 330, "CITLALTEPETL", 118, C["yellow"], at=0.1, lt=lt),
                           st(im, 510, "= PICO DE ORIZABA", 70, C["white"], at=1.9, lt=lt, rot=2)))
    return img


def _s7b(t, lt):   # forest grid: 20 tiles, only one protected (shield)
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sh = ease_out(prog(lt, 1.1, 0.6))
    for i in range(20):
        x = 200 + (i % 4) * 190; y = 680 + (i // 4) * 170
        prot = i == 9
        col = SNK["forest3"] if prot else tint(SNK["forest2"], 1.0 - 0.18 * sh)
        d.rounded_rectangle([S(x - 80), S(y - 70), S(x + 80), S(y + 70)], radius=S(18), fill=col, outline=INK, width=int(S(5)))
        for j in range(3):
            E(d, x - 40 + j * 40, y - 8 + 10 * (j % 2), 26, 24, tint(col, 0.8), 0)
        if prot and sh > 0.05:
            glow(img, x, y, 110 * sh, col=(255, 236, 140), a=120); d = ImageDraw.Draw(img)
            poly(d, [(x - 44 * sh, y - 50 * sh), (x + 44 * sh, y - 50 * sh), (x + 40 * sh, y + 10 * sh), (x, y + 56 * sh), (x - 40 * sh, y + 10 * sh)], C["yellow"], 6)
    cam_move(lt, [(0, 490, 1020, 1.05), (4.8, 480, 1020, 1.15)])
    hud(lambda im, lt=lt: (st(im, 330, "ONLY ~5% PROTECTED", 96, C["pink"], fg=C["white"], at=0.6, lt=lt),
                           st(im, 500, "OF SUITABLE CLOUD FOREST", 58, C["white"], at=1.2, lt=lt, rot=2)))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (5.4, _s7b)])


# ---------------------------------------------------------------- 8 humor: the (very long) name tag
def s8(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 520, 1040, lt, (252, 232, 206), n=14, speed=0.25)
    bounce = squash(lt, 4.1, 0.25, 0.45)
    wig = 0.4 + (1.2 if lt > 4.05 else 0.0)
    expr, op = face_at(lt, [(0, "happy"), (2.3, "joy")], t=t, seed=8)
    hero_coil(d, t * (1 + wig), lt, x=520, y=1290 + 30 * bounce, s=1.4, rise=1.35 - 0.4 * bounce, lean=0.15 * math.sin(lt * 4 * wig), expr=expr, op=op)
    tag_in = ease_out(prog(lt, 0.3, 0.6))
    if tag_in > 0.02:
        # the tag swings onto the snake's neck from above
        draw_name_tag(img, 560 + 8 * math.sin(lt * 3), 1240 - 500 * (1 - tag_in) + 30 * bounce, 300, NAME, rot=-8 + 4 * math.sin(lt * 2.5))
    cam_move(lt, [(0, 530, 1100, 1.25), (4.0, 530, 1120, 1.36), (4.6, 530, 1120, 1.32)])
    hud(lambda im, lt=lt: (st(im, 330, "WORTH THE WAIT", 106, C["yellow"], at=2.4, lt=lt, rot=-3),))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook, now free in the forest)
def s9(t, lt):
    img = cloudforest_bg(1.0); d = ImageDraw.Draw(img)
    draw_tree_fern(d, 160, 1480, 520, t, seed=6)
    draw_tree_fern(d, 900, 1470, 470, t, seed=7)
    E(d, 500, 1260, 170, 40, (86, 138, 84), 0)
    expr, op = face_at(lt, [(0, "joy"), (1.2, "happy")], t=t, seed=9)
    hero_coil(d, t, lt, s=1.05, lean=-0.3 * math.sin(lt * 2), expr=expr, op=op)
    fg_blur(img, "bar", -80, 1580, 1240, 70, col=(60, 90, 50), seed=1)
    cam_move(lt, [(0, 500, 1060, 1.68), (3.0, 500, 1080, 1.55)])   # eases back toward the hook framing for the loop
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep029/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (0.98, "tick"), (2.08, "tick"), (st_[1] + 0.2, "pop"), (st_[1] + 3.6, "pop"), (st_[1] + 6.7, "pop"),
           (st_[2] + 0.2, "pop"), (st_[2] + 4.9, "sparkle"), (st_[3] + 0.2, "tick"), (st_[4] + 1.6, "sparkle"),
           (st_[5] + 4.9, "pop"), (st_[6] + 0.5, "pop"), (st_[6] + 3.5, "pop"), (st_[7] + 0.2, "pop"), (st_[7] + 6.1, "pop"),
           (st_[8] + 0.4, "pop"), (st_[8] + 4.15, "boing"), (st_[9] + 0.2, "pop")]
    run2("ep029", "garter_snake_57_years", LINES, SCENES, sfx=SFX, seed=29)
