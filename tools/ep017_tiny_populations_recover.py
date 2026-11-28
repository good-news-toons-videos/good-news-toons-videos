"""Episode 017: Species that fell below 50 wild animals can recover with hands-on help (Proc. R. Soc. B, Monash University + ZSL).
Sources: EurekAlert (Monash University release), Scimex, Techno-Science; Mongabay coverage (Nov 25, 2026, via urgent.news)."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Only 23 of these birds were left.",
    "That was the late 1970s. It's the Lord Howe woodhen, from an island off Australia, and today there are more than 1,600 of these birds.",
    "Scientists often feared a species that small was doomed. A new study says: not so fast.",
    "Researchers at Monash University studied birds and mammals that fell below 50 wild animals since 1950, with the Zoological Society of London.",
    "141 of those species had enough data to follow what happened next.",
    "Without direct help, only two percent climbed back to 100 animals, and 37 percent went extinct.",
    "But with hands-on help, 61 percent made it back to at least 100.",
    "What worked? Controlling invasive predators, restoring habitat, captive breeding and moving animals to safe new homes. Doing several at once worked best.",
    "Just like the woodhen. As one researcher put it: abandoning species because their numbers look too low is a mistake.",
    "Follow for a little good news every day.",
]

FOREST = vgrad(SW, SH, (150, 210, 200), (220, 240, 210)).convert("RGBA")
_d = ImageDraw.Draw(FOREST)
for _i, _x in enumerate((60, 260, 820, 1000)):
    draw_tree(_d, _x, 1250, 620 + 60 * (_i % 2), crown=(60, 140, 90), trunk=(110, 80, 56), seed=_i)
_d.rectangle([0, S(1250), SW, SH], fill=(120, 96, 70))
wavy_band(_d, 1250, 14, 300, 0.5, (120, 96, 70))
for _i in range(30):
    E(_d, rnd(9, _i) * W, 1280 + rnd(10, _i) * 600, 22, 8, (150, 120, 84), 0)
DARK = vgrad(SW, SH, (36, 40, 72), (66, 64, 112)).convert("RGBA")
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")


def mini_bird(d, x, y, s, col=(128, 96, 64), alive=True):
    E(d, x, y, 16 * s, 12 * s, col if alive else (150, 150, 160), 3)
    E(d, x + 12 * s, y - 9 * s, 7 * s, 7 * s, col if alive else (150, 150, 160), 3)
    poly(d, [(x + 18 * s, y - 10 * s), (x + 28 * s, y - 7 * s), (x + 18 * s, y - 5 * s)], (220, 190, 150), 2)


def grid100(d, lt, green, grey, x0=243, y0=830, step=66, t=0.0):
    """100 tiny animals: `green` recovered (green ring), `grey` gone (faded), rest neutral."""
    for i in range(100):
        x = x0 + (i % 10) * step; y = y0 + (i // 10) * step + 4 * math.sin(lt * 3 + i * 0.7)
        sc = pop(clamp((lt - i * 0.012) / 0.25))
        if sc < 0.05: continue
        if i < green:
            E(d, x, y, 30 * sc, 30 * sc, (90, 210, 120), 0)
        mini_bird(d, x - 4, y + 4, 1.1 * sc, alive=not (green <= i < green + grey))


def s0(t, lt):
    img = FOREST.copy(); d = ImageDraw.Draw(img)
    for i in range(23):   # the last 23, as faint little silhouettes behind the hero
        a = i / 23 * 2 * math.pi
        sc = pop(clamp((lt - 0.4 - i * 0.04) / 0.25))
        if sc > 0.05:
            mini_bird(d, 540 + math.cos(a) * 330, 880 + math.sin(a) * 200, 1.3 * sc)
    ph = lt * 5
    draw_woodhen(d, 520, 1300, 2.0, 1, ph, walk=0.6, open_=blink(t, 1), peck=0.5 * max(0, math.sin(lt * 2.2)))
    fg_blur(img, "leaves", -60, 1420, 360, 220, col=(40, 90, 60), seed=1)
    cam_move(lt, [(0, 540, 1080, 1.2), (3.4, 540, 1120, 1.4)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "ONLY 23 LEFT", 116, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3)))
    return img


def _s1a(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(300), S(700), S(780), S(1150)], radius=S(26), fill=C["white"], outline=INK, width=int(S(8)))
    d.rectangle([S(300), S(700), S(780), S(800)], fill=(120, 170, 220), outline=INK, width=int(S(8)))
    text_center(d, 540, 980, "1970s", 130)
    cam_move(lt, [(0, 540, 930, 1.3), (2.9, 540, 930, 1.4)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "LATE 1970s", 110, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s1b(t, lt):
    img = vgrad(SW, SH, (90, 160, 220), (70, 140, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    poly(d, [(-60, 300), (260, 360), (330, 800), (280, 1300), (-60, 1500)], (210, 190, 140), 7)    # mainland edge (illustrative)
    text_center(d, 150, 1000, "AUSTRALIA", 34, fill=INK)
    poly(d, [(690, 900), (740, 870), (760, 960), (720, 1040), (690, 1000)], (110, 190, 110), 6)    # small island
    pin = pop(prog(lt, 0.6, 0.35))
    if pin > 0.05:
        E(d, 725, 830 - 30 * pin, 24 * pin, 24 * pin, C["pink"], 4)
    cam_move(lt, [(0, 540, 950, 1.0), (3.6, 580, 940, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "LORD HOWE WOODHEN", 74, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def _s1c(t, lt):
    img = FOREST.copy(); d = ImageDraw.Draw(img)
    n = int(23 + (1600 - 23) * ease_in_out(prog(lt, 0.2, 2.6)))
    k = int(4 + 22 * ease_in_out(prog(lt, 0.2, 2.6)))
    for i in range(k):
        x = 110 + (i % 6) * 170 + 40 * ((i // 6) % 2); y = 1290 + (i // 6) * 110
        draw_woodhen(d, x, y, 0.65, 1 if i % 2 else -1, lt * 4 + i, walk=0.4, open_=blink(t, i), peck=0.5 * max(0, math.sin(lt * 2 + i)))
    cam_move(lt, [(0, 540, 1300, 1.15), (4.3, 540, 1280, 1.05)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 330, f"{n:,}+ TODAY" if n >= 1600 else f"{n:,}", 110, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.9, _s1b), (6.0, _s1c)])


def s2(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_person(d, 330, 1350, 1.8, 0, 1, body=(255, 255, 255), hair=(60, 40, 30), arms_up=0.15)
    d.rounded_rectangle([S(560), S(780), S(960), S(1080)], radius=S(20), fill=C["white"], outline=INK, width=int(S(7)))
    p = ease_in_out(prog(lt, 0.4, 1.6))
    LN(d, [(600, 860), (600 + 320 * p, 860 + 160 * p)], (230, 90, 90), 10)       # a line heading down...
    if lt > 3.4:
        q = ease_out(prog(lt, 3.4, 1.2))
        LN(d, [(920, 1020), (920, 1020 - 200 * q)], (60, 190, 110), 12)        # ...then a turn up
        poly(d, [(900, 1030 - 200 * q), (940, 1030 - 200 * q), (920, 990 - 200 * q)], (60, 190, 110), 3)
    cam_move(lt, [(0, 600, 1050, 1.3), (7.0, 640, 1000, 1.45)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "DOOMED?", 130, C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=-3))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "NOT SO FAST", 104, C["yellow"], scale=pop(prog(lt, 4.2, 0.3)), rot=2))
    return img


def _s3a(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for i, (lab, col) in enumerate([("MONASH UNIVERSITY", (120, 180, 240)), ("ZOOLOGICAL SOCIETY OF LONDON", (120, 200, 140))]):
        y = 820 + i * 240
        p = ease_out(prog(lt, 0.3 + i * 4.0, 0.6))
        if p > 0.02:
            off = 900 * (1 - p) * (-1 if i == 0 else 1)
            d.rounded_rectangle([S(110 + off), S(y - 80), S(970 + off), S(y + 80)], radius=S(22), fill=col, outline=INK, width=int(S(7)))
            text_center(d, 540 + off, y, lab, 44 if i == 0 else 36)
    cam_move(lt, [(0, 540, 950, 1.1), (5.3, 540, 960, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "THE STUDY", 110, C["yellow"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def _s3b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    p = ease_in_out(prog(lt, 0.2, 2.4))
    LN(d, [(140, 1100), (140 + 800 * p, 1100)], C["yellow"], 12)
    text_center(d, 160, 1170, "1950", 48, fill=C["white"])
    if p > 0.98: text_center(d, 900, 1170, "TODAY", 48, fill=C["white"])
    for i in range(8):
        sc = pop(prog(lt, 0.4 + i * 0.25, 0.3))
        if sc > 0.05:
            x = 200 + i * 95
            if i % 2: mini_bird(d, x, 960, 2.0 * sc)
            else:
                E(d, x, 960, 30 * sc, 20 * sc, (170, 130, 100), 3); E(d, x + 26 * sc, 946, 12 * sc, 12 * sc, (170, 130, 100), 3)
    cam_move(lt, [(0, 540, 1030, 1.15), (4.6, 540, 1030, 1.25)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "FEWER THAN 50", 104, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "BIRDS & MAMMALS", 80, C["white"], scale=pop(prog(lt, 1.4, 0.3)), rot=-2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (5.4, _s3b)])


def s4(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    n = int(141 * ease_in_out(prog(lt, 0.2, 3.0)))
    for i in range(n):
        x = 120 + (i % 12) * 76; y = 640 + (i // 12) * 62
        mini_bird(d, x, y, 1.0) if i % 2 else (E(d, x, y, 16, 11, (170, 130, 100), 3))
    cam_move(lt, [(0, 540, 1000, 1.05), (5.5, 540, 1000, 1.15)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 330, f"{n} SPECIES", 116, C["yellow"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def s5(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    g = 2 if lt > 2.0 else 0
    gr = 37 if lt > 5.0 else 0
    grid100(d, lt, g, gr)
    cam_move(lt, [(0, 540, 1000, 1.05), (8.2, 540, 1000, 1.12)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "NO DIRECT HELP", 100, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 510, "2% RECOVERED", 70, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 2.0, 0.3)), rot=2))
    hud(lambda im, lt=lt: sticker(im, 470, 640, "37% EXTINCT", 70, (150, 150, 160), fg=C["white"], scale=pop(prog(lt, 5.0, 0.3)), rot=-2))
    return img


def s6(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    g = int(61 * ease_out(prog(lt, 0.8, 1.6)))
    grid100(d, 10 + lt, g, 0)
    shake(lt, 2.4, amp=5)
    cam_move(lt, [(0, 540, 1000, 1.12), (5.4, 540, 1000, 1.05)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "WITH HANDS-ON HELP", 82, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "61% BOUNCED BACK", 80, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 2.4, 0.3)), rot=2))
    return img


def _act(kind):
    def f(t, lt):
        img = FOREST.copy(); d = ImageDraw.Draw(img)
        if kind == "pred":
            for x in range(120, 980, 70):
                d.rectangle([S(x - 6), S(1100), S(x + 6), S(1300)], fill=(200, 170, 120), outline=INK, width=int(S(3)))
            LN(d, [(100, 1140), (1000, 1140)], (200, 170, 120), 10); LN(d, [(100, 1240), (1000, 1240)], (200, 170, 120), 10)
            draw_woodhen(d, 540, 1400, 1.3, 1, lt * 5, walk=0.5, open_=blink(t, 2))
            lab = "PREDATOR CONTROL"
        elif kind == "habitat":
            for i, x in enumerate((300, 540, 780)):
                sc = ease_out(prog(lt, 0.2 + i * 0.3, 0.8))
                d.rectangle([S(x - 8), S(1300 - 180 * sc), S(x + 8), S(1300)], fill=(110, 80, 56))
                E(d, x, 1300 - 200 * sc, 80 * sc + 1, 60 * sc + 1, (70, 160, 90), 5)
            lab = "RESTORE HABITAT"
        elif kind == "breed":
            E(d, 540, 1250, 200, 70, (170, 130, 80), 6)
            for i in range(3):
                wob = 0.1 * math.sin(lt * 8 + i) if lt > 0.8 else 0
                E(d, 470 + i * 70, 1215 + 4 * wob * 40, 34, 44, (250, 244, 230), 5)
            lab = "CAPTIVE BREEDING"
        else:
            x = move(lt, 0.2, 1.8, 150, 900)
            d.rounded_rectangle([S(x - 120), S(1150), S(x + 120), S(1300)], radius=S(16), fill=(200, 170, 120), outline=INK, width=int(S(6)))
            for i in range(3): d.rectangle([S(x - 100 + i * 80), S(1180), S(x - 50 + i * 80), S(1230)], fill=(60, 50, 40))
            LN(d, [(150, 1080), (900, 1080)], C["white"], 6)
            poly(d, [(900, 1060), (940, 1080), (900, 1100)], C["white"], 3)
            lab = "SAFE NEW HOMES"
        cam_move(lt, [(0, 540, 1180, 1.35), (2.7, 540, 1180, 1.45)])
        hud(lambda im, lt=lt: sticker(im, 470, 330, lab, 88, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
        return img
    return f


def _s7e(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for i, col in enumerate([(240, 120, 100), (90, 190, 120), (240, 190, 70), (120, 160, 240)]):
        a = i * math.pi / 2 + lt * 0.8
        r = 230 * (1 - ease_in_out(prog(lt, 0.3, 1.2))) + 40
        E(d, 540 + math.cos(a) * r, 1000 + math.sin(a) * r, 90, 90, col, 6)
    cam_move(lt, [(0, 540, 1000, 1.1), (2.6, 540, 1000, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "COMBINED = BEST", 96, C["yellow"], scale=pop(prog(lt, 0.9, 0.3)), rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _act("pred")), (2.7, _act("habitat")), (4.4, _act("breed")), (5.8, _act("move")), (8.0, _s7e)])


def s8(t, lt):
    img = FOREST.copy(); d = ImageDraw.Draw(img)
    for i in range(5):
        draw_woodhen(d, 180 + i * 180, 1330 + 30 * (i % 2), 0.9, 1 if i % 2 else -1, lt * 4 + i, walk=0.4, open_=blink(t, i + 3), peck=0.4 * max(0, math.sin(lt * 1.8 + i)))
    cp = ease_out(prog(lt, 2.0, 0.6))
    if cp > 0.02:
        lay = Image.new("RGBA", (S(860), S(420)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(14), S(18), S(856), S(416)], radius=S(26), fill=INK)
        ld.rounded_rectangle([0, 0, S(840), S(396)], radius=S(26), fill=C["white"], outline=INK, width=S(7))
        for k, line in enumerate(["“Abandoning critically", "endangered species because", "their numbers look too low", "is a mistake.”"]):
            text_center(ld, 420, 70 + k * 72, line, 44, path=FONT_XB)
        text_center(ld, 420, 360, "- Prof. Rohan Clarke, Monash University", 26, fill=(110, 110, 130), path=FONT_XB)
        paste_scaled(img, lay, 520, 860 + 60 * (1 - cp), 0.92 + 0.08 * cp, rot=-1.5, alpha=cp)
    cam_move(lt, [(0, 540, 1150, 1.2), (2.0, 540, 1000, 1.08), (8.0, 540, 980, 1.12)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "JUST LIKE THE WOODHEN", 76, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def s9(t, lt):   # mirrors the hook: same framing, the circle of 23 is now a crowd
    img = FOREST.copy(); d = ImageDraw.Draw(img)
    for i in range(40):
        a = i / 40 * 2 * math.pi
        mini_bird(d, 540 + math.cos(a) * 330 * (0.8 + 0.2 * (i % 2)), 880 + math.sin(a) * 200 * (0.8 + 0.2 * (i % 2)), 1.3)
    draw_woodhen(d, 520, 1300, 2.0, 1, lt * 5, walk=0.6, open_=blink(t, 1), peck=0.5 * max(0, math.sin(lt * 2.2)))
    fg_blur(img, "leaves", -60, 1420, 360, 220, col=(40, 90, 60), seed=1)
    cam_move(lt, [(0, 540, 1080, 1.2), (3.1, 540, 1100, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep017/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[1] + 6.0 + 2.8, "sparkle"), (st[2] + 4.25, "pop"), (st[4] + 0.15, "pop"), (st[5] + 2.05, "pop"),
           (st[5] + 5.05, "pop"), (st[6] + 2.45, "sparkle"), (st[7] + 8.0 + 0.95, "pop"), (st[8] + 2.05, "pop")]
    run2("ep017", "tiny_populations_can_recover", LINES, SCENES, sfx=SFX, seed=17)
