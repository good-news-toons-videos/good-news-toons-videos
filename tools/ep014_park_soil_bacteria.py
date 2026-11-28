"""Episode 014: Bacteria from Manhattan park soil killed lung cancer cells in lab tests (BioDesign Research; news Nov 21-27, 2026).
Sources: EurekAlert (BioDesign Research highlight), ScienceAlert, Wisevoter."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Park dirt versus lung cancer cells. Not close.",
    "Researchers at Columbia University collected soil from 25 public parks across Manhattan, in New York City.",
    "From it, they grew 17 fast-growing bacteria. Most belonged to a group called Bacillus.",
    "Then they tested what those bacteria release on five kinds of human lung cancer cells growing in the lab.",
    "So, park dirt versus cancer cells: the result? Substances from all 17 killed the cancer cells, though some were far stronger than others.",
    "For the strongest strains, protein toxins seem to do the work. Others use much smaller molecules.",
    "The team also got a harmless Bacillus, glowing green, to grow right inside tiny lab-grown tumor balls.",
    "One day, a microbe like that could carry cancer-fighting toxins into a tumor, like a Trojan horse.",
    "It's early lab work, not a treatment, and safety still needs testing in animals and people. But it's a hopeful lead.",
    "Follow for a little good news every day.",
]

PARK = make_park_bg()
LAB = make_lab_bg()
MICRO = vgrad(SW, SH, (226, 246, 236), (196, 228, 214)).convert("RGBA")
_d = ImageDraw.Draw(MICRO)
for _i in range(40):
    E(_d, rnd(3, _i) * W, rnd(4, _i) * H, 20 + 40 * rnd(5, _i), 20 + 40 * rnd(5, _i), (214, 240, 226), 0)
DARK = vgrad(SW, SH, (36, 40, 72), (66, 64, 112)).convert("RGBA")
SOIL = (120, 86, 60)
CELLC = [(170, 120, 220), (150, 110, 200), (190, 130, 210), (160, 130, 230), (140, 100, 190)]


def soil_pile(d, x, y, w, t=0.0):
    E(d, x, y, w, w * 0.45, SOIL, 6)
    for i in range(8):
        E(d, x - w * 0.7 + i * w * 0.2, y - w * 0.12 + 10 * math.sin(i), 10, 7, tint(SOIL, 0.75), 0)
    for i in range(3):   # sprouts
        sx = x - w * 0.4 + i * w * 0.4
        LN(d, [(sx, y - w * 0.38), (sx, y - w * 0.62)], (80, 170, 80), 7)
        E(d, sx + 16, y - w * 0.62, 18, 10, (110, 200, 100), 3)


def cell_cluster(d, x, y, r, t, fade=0.0, n=7, seed=0):
    for i in range(n):
        a = i / n * 2 * math.pi + seed
        rr = r * 0.55 if i else 0
        draw_cell(d, x + math.cos(a) * rr * (i > 0), y + math.sin(a) * rr * (i > 0), r * 0.42, t, CELLC[i % 5], fade=clamp(fade - 0.05 * i), seed=i)


def bact_swarm(d, x, y, n, s, t, seed=0, glowing=False, spread=140):
    for i in range(n):
        bx = x + (rnd(seed, i) - 0.5) * spread * 2 + 12 * math.sin(t * 2 + i)
        by = y + (rnd(seed, i + 30) - 0.5) * spread + 10 * math.cos(t * 2.3 + i)
        draw_bacterium(d, bx, by, s, ang=rnd(seed, i + 60) * 3, t=t + i, open_=blink(t, i), glow=glowing)


def s0(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    soil_pile(d, 280, 1100, 200, t)
    if lt > 1.2:
        k = ease_out(prog(lt, 1.2, 1.0))
        bact_swarm(d, 280 + 200 * k, 900 - 60 * k, 4, 0.9, t, seed=1, spread=90)
    cell_cluster(d, 790, 960, 220, t, fade=0.5 * ease_in_out(prog(lt, 2.4, 1.6)))
    cam_move(lt, [(0, 540, 980, 1.1), (4.5, 600, 960, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "PARK DIRT VS", 110, C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "CANCER CELLS", 100, (170, 120, 220), fg=C["white"], scale=pop(prog(lt, 0.9, 0.3)), rot=2)))
    return img


def _s1a(t, lt):
    img = PARK.copy(); d = ImageDraw.Draw(img)
    draw_person(d, 420, 1330, 1.7, 0, 1, body=(255, 255, 255), hat=None, hair=(40, 30, 30), arms_up=0)
    tub = 1240 - 40 * abs(math.sin(lt * 2.5))
    d.rounded_rectangle([S(560), S(tub - 90), S(620), S(tub + 40)], radius=S(16), fill=(230, 240, 250), outline=INK, width=int(S(5)))
    d.rectangle([S(566), S(tub - 20), S(614), S(tub + 34)], fill=SOIL)
    soil_pile(d, 700, 1380, 120, t)
    fg_blur(img, "grass", -40, 1420, 1160, 220, col=(70, 140, 70), seed=2)
    cam_move(lt, [(0, 520, 1150, 1.4), (3.6, 540, 1160, 1.55)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "COLUMBIA UNIVERSITY", 70, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s1b(t, lt):
    img = vgrad(SW, SH, (120, 190, 240), (90, 160, 220)).convert("RGBA"); d = ImageDraw.Draw(img)
    poly(d, [(480, 260), (600, 300), (700, 600), (720, 1000), (660, 1500), (560, 1700), (470, 1560), (420, 1100), (400, 600)], (200, 214, 190), 7)
    n = int(25 * ease_in_out(prog(lt, 0.3, 2.6)))
    for i in range(n):
        px = 470 + 180 * rnd(7, i) + (i % 3) * 10; py = 380 + i * 50
        sc = pop(clamp((lt - 0.3 - i * 2.6 / 25) / 0.25))
        E(d, px, py, 18 * sc + 1, 18 * sc + 1, (90, 190, 90), 4)
    cam_move(lt, [(0, 560, 1000, 1.0), (3.8, 560, 950, 1.1)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 330, f"{n} PARKS", 120, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 300, 520, "MANHATTAN", 64, C["white"], scale=pop(prog(lt, 1.0, 0.3)), rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.6, _s1b)])


def _s2a(t, lt):
    img = LAB.copy(); d = ImageDraw.Draw(img)
    n = int(17 * ease_in_out(prog(lt, 0.2, 2.4)))
    for i in range(n):
        x = 170 + (i % 5) * 180; y = 760 + (i // 5) * 150
        sc = pop(clamp((lt - 0.2 - i * 2.4 / 17) / 0.25))
        draw_petri(d, x, y, 70 * sc + 1)
        for j in range(3):
            E(d, x - 20 * sc + j * 20 * sc, y - 5, 10 * sc + 1, 6 * sc + 1, (230, 220, 160), 0)
    cam_move(lt, [(0, 540, 930, 1.05), (3.3, 540, 930, 1.15)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 330, f"{n} BACTERIA", 110, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s2b(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    bact_swarm(d, 540, 960, 7, 2.0, t, seed=3, spread=320)
    cam_move(lt, [(0, 540, 960, 1.2), (3.5, 540, 960, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "MOSTLY BACILLUS", 92, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.3, _s2b)])


def _s3a(t, lt):
    img = LAB.copy(); d = ImageDraw.Draw(img)
    draw_petri(d, 540, 1120, 260, fill=(240, 230, 250))
    for i in range(5):
        draw_cell(d, 400 + i * 70, 1110 + 20 * math.sin(i), 40, t, CELLC[i], seed=i)
    dy = 760 + 20 * math.sin(lt * 2)
    draw_dropper(d, 540, dy, 1.6, drip=(lt * 1.2) % 1)
    cam_move(lt, [(0, 540, 980, 1.35), (3.6, 540, 1000, 1.5)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "TESTED IN THE LAB", 84, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s3b(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    for i in range(5):
        sc = pop(prog(lt, 0.2 + i * 0.25, 0.3))
        if sc > 0.05:
            draw_cell(d, 180 + i * 180, 960 + 50 * math.sin(i * 2), 80 * sc, t, CELLC[i], seed=i)
    cam_move(lt, [(0, 540, 960, 1.1), (3.4, 540, 960, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "5 KINDS", 120, (170, 120, 220), fg=C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "OF LUNG CANCER CELLS", 62, C["white"], scale=pop(prog(lt, 0.9, 0.3)), rot=-1))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.6, _s3b)])


def _s4a(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    f = ease_in_out(prog(lt, 1.6, 3.2))
    cell_cluster(d, 540, 1000, 300, t, fade=f)
    for i in range(6):
        p = (lt * 0.9 + i / 6) % 1
        if lt > 0.8:
            E(d, 300 + i * 90, 560 + 520 * p, 14, 18, (120, 220, 130), 3)
    cam_move(lt, [(0, 540, 980, 1.3), (5.4, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ALL 17 WORKED", 104, C["yellow"], scale=pop(prog(lt, 2.4, 0.3)), rot=-2))
    return img


def _s4b(t, lt):   # potency varied: a gauge whose needle sweeps from weaker to far stronger (no made-up numbers)
    img = DARK.copy(); d = ImageDraw.Draw(img)
    cx, cy, r = 540, 1150, 360
    for i in range(12):
        a0 = 180 + i * 15
        c = tuple(int(v) for v in [(150, 220, 160)[k] + ((255, 206, 60)[k] - (150, 220, 160)[k]) * i / 11 for k in range(3)])
        d.pieslice([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0, a0 + 15, fill=c, outline=INK, width=int(S(4)))
    E(d, cx, cy, r * 0.55, r * 0.55, (46, 50, 86), 0)
    ang = math.radians(180 + 170 * (0.5 + 0.5 * math.sin(lt * 1.4 - 1.2)))
    LN(d, [(cx, cy), (cx + math.cos(ang) * r * 0.9, cy + math.sin(ang) * r * 0.9)], C["white"], 14)
    E(d, cx, cy, 30, 30, C["white"], 5)
    text_center(d, cx - r + 60, cy + 70, "WEAKER", 40, fill=C["white"]); text_center(d, cx + r - 70, cy + 70, "STRONGER", 40, fill=C["white"])
    cam_move(lt, [(0, 540, 1000, 1.05), (5.2, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SOME FAR STRONGER", 84, C["white"], scale=pop(prog(lt, 0.8, 0.3)), rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (5.5, _s4b)])


def _s5a(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    pts = [(300 + 60 * i + 18 * math.sin(lt * 2 + i), 960 + 80 * math.sin(i * 1.3 + lt)) for i in range(9)]
    LN(d, pts, (240, 120, 120), 26)
    for i, (x, y) in enumerate(pts):
        E(d, x, y, 30, 30, (255, 140, 130) if i % 2 else (240, 110, 120), 5)
    cam_move(lt, [(0, 540, 960, 1.4), (3.2, 540, 960, 1.55)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "PROTEIN TOXINS", 100, (240, 110, 120), fg=C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=-2))
    return img


def _s5b(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    for i in range(26):
        x = 160 + (i % 6) * 150 + 20 * math.sin(lt * 3 + i); y = 720 + (i // 6) * 130 + 20 * math.cos(lt * 2.5 + i)
        E(d, x, y, 12, 12, (90, 170, 240), 4)
    cam_move(lt, [(0, 540, 960, 1.0), (3.5, 540, 960, 1.1)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SMALL MOLECULES", 96, (90, 170, 240), fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.3, _s5b)])


def s6(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    gl = ease_out(prog(lt, 1.6, 1.4))
    glow(img, 540, 1000, 300, col=(120, 255, 150), a=int(20 + 80 * gl) // 10 * 10)
    for ring in range(3):
        n = 6 + ring * 6
        for i in range(n):
            a = i / n * 2 * math.pi + ring * 0.3
            r = ring * 110
            draw_cell(d, 540 + math.cos(a) * r, 1000 + math.sin(a) * r, 70, t, CELLC[(i + ring) % 5], seed=i + ring)
    if gl > 0.05:
        bact_swarm(d, 540, 1000, 4, 0.7 * gl, t, seed=5, glowing=True, spread=80)
    cam_move(lt, [(0, 540, 1000, 1.0), (3.5, 540, 1000, 1.25), (7.9, 540, 1000, 1.6)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "TINY TUMOR BALLS", 96, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "HARMLESS + GLOWING", 74, (120, 230, 140), scale=pop(prog(lt, 1.8, 0.3)), rot=2))
    return img


def horse(d, x, y, s):
    k = 100 * s
    d.rectangle([S(x - 1.0 * k), S(y - 0.2 * k), S(x + 1.0 * k), S(y)], fill=(170, 120, 70), outline=INK, width=int(S(6)))
    for wx in (-0.7, 0.7):
        E(d, x + wx * k, y + 0.1 * k, 0.16 * k, 0.16 * k, (120, 84, 54), 5)
    d.rounded_rectangle([S(x - 0.8 * k), S(y - 0.9 * k), S(x + 0.6 * k), S(y - 0.2 * k)], radius=S(0.2 * k), fill=(200, 150, 90), outline=INK, width=int(S(6)))
    poly(d, [(x + 0.3 * k, y - 0.8 * k), (x + 0.6 * k, y - 1.7 * k), (x + 1.0 * k, y - 1.6 * k), (x + 0.75 * k, y - 0.7 * k)], (200, 150, 90), 6)
    E(d, x + 0.85 * k, y - 1.55 * k, 0.25 * k, 0.17 * k, (200, 150, 90), 6)
    E(d, x + 0.8 * k, y - 1.6 * k, 0.04 * k, 0.04 * k, INK, 0)
    for lx in (-0.6, -0.3, 0.2, 0.45):
        d.rectangle([S(x + lx * k - 8), S(y - 0.25 * k), S(x + lx * k + 8), S(y - 0.02 * k)], fill=(170, 120, 70))


def s7(t, lt):
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    cell_cluster(d, 820, 1000, 260, t, fade=0.0)
    x = move(lt, 0.3, 3.2, 120, 470, antic=0.06)
    horse(d, x, 1150, 1.2)
    draw_bacterium(d, x - 20, 1000 - 20 * abs(math.sin(lt * 3)), 0.8, ang=0, t=t, open_=blink(t, 2), glow=True)
    cam_move(lt, [(0, 520, 1000, 1.2), (6.8, 600, 1000, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ONE DAY...", 110, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "A TROJAN HORSE?", 90, C["yellow"], scale=pop(prog(lt, 4.6, 0.3)), rot=2))
    return img


def _s8a(t, lt):
    img = LAB.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(200), S(700), S(880), S(1260)], radius=S(26), fill=C["white"], outline=INK, width=int(S(8)))
    for i, (lab, done) in enumerate([("LAB TESTS", True), ("ANIMALS", False), ("PEOPLE", False)]):
        y = 820 + i * 160
        sc = pop(prog(lt, 0.3 + i * 0.5, 0.3))
        d.rounded_rectangle([S(260), S(y - 45), S(350), S(y + 45)], radius=S(12), fill=C["white"], outline=INK, width=int(S(6)))
        if done and sc > 0.1:
            LN(d, [(275, y), (300, y + 30 * sc), (345, y - 40 * sc)], (60, 190, 110), 14)
        text_center(d, 560, y, lab, 56, fill=INK if done else (130, 130, 150))
    cam_move(lt, [(0, 540, 980, 1.2), (4.4, 540, 980, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "EARLY LAB WORK", 100, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "NOT A TREATMENT YET", 70, C["orange"], fg=C["white"], scale=pop(prog(lt, 1.0, 0.3)), rot=2))
    return img


def _s8b(t, lt):
    img = PARK.copy(); d = ImageDraw.Draw(img)
    g = ease_out(prog(lt, 0.2, 1.2))
    soil_pile(d, 540, 1250, 220, t)
    LN(d, [(540, 1160), (540, 1160 - 220 * g)], (80, 170, 80), 12)
    E(d, 540 - 50 * g, 1160 - 200 * g, 50 * g + 1, 26 * g + 1, (110, 200, 100), 5)
    E(d, 540 + 50 * g, 1160 - 230 * g, 50 * g + 1, 26 * g + 1, (110, 200, 100), 5)
    cam_move(lt, [(0, 540, 1150, 1.5), (3.9, 540, 1100, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "A HOPEFUL LEAD", 104, C["yellow"], scale=pop(prog(lt, 0.8, 0.3)), rot=-2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (4.4, _s8b)])


def s9(t, lt):   # mirrors the hook
    img = MICRO.copy(); d = ImageDraw.Draw(img)
    soil_pile(d, 280, 1100, 200, t)
    bact_swarm(d, 480, 840, 4, 0.9, t, seed=1, spread=90)
    cell_cluster(d, 790, 960, 220, t, fade=0.5)
    cam_move(lt, [(0, 540, 980, 1.1), (3.0, 560, 970, 1.2)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep014/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (1.0, "pop"), (st[1] + 3.6 + 0.3, "tick"), (st[3] + 3.6 + 0.4, "pop"), (st[4] + 2.45, "sparkle"),
           (st[6] + 1.85, "sparkle"), (st[7] + 4.65, "pop"), (st[8] + 4.4 + 0.85, "sparkle")]
    run2("ep014", "park_soil_bacteria_lung_cancer_cells", LINES, SCENES, sfx=SFX, seed=14)
