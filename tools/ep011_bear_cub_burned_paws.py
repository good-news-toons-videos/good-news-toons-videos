"""Episode 011: A yearling black bear burned in Colorado's Aspen Acres fire heals at Frisco Creek and is released (Nov 24, 2026).
Sources: Colorado Outdoors (CPW), KRDO, Nature World News, CPW media advisory (The Colorado Gazette)."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash
from epkit import run2, REPO

LINES = [
    "A wildfire burned this 31-pound bear cub's paws.",
    "He was a yearling, orphaned by Colorado's Aspen Acres fire. He arrived for help on July 20th, burned on the bottoms of all four paws.",
    "His new home was Frisco Creek, a rehab center run by Colorado Parks and Wildlife.",
    "Vets used special dressings and light therapy. Within nine days, his bandages came off.",
    "And he wasn't alone. Frisco Creek took in a record 47 orphaned cubs this year. It usually gets about 20.",
    "The cubs ate bear feed, berries and fish, and they never saw the people who fed them, so they stay wild.",
    "By fall, his paws were completely healed, and he'd grown to more than 120 pounds.",
    "On November 24th, he and four other cubs were set free in southern Colorado, to dig their own winter dens.",
    "A wildlife manager said he poked his head out of the box, then left as quick as he could.",
    "Follow for a little good news every day.",
]

GROUND = (150, 120, 96)


def sky_set(top, bot, ground, hill=None, seed=1):
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    if hill:
        wavy_band(d, 980, 40, 700, 0.3, hill)
    d.rectangle([0, S(1180), SW, SH], fill=ground)
    wavy_band(d, 1180, 16, 300, 0.7, ground)
    return img


def make_burnt():
    img = sky_set((120, 110, 120), (240, 180, 130), (120, 104, 96), hill=(150, 120, 110))
    d = ImageDraw.Draw(img)
    for i, x in enumerate([60, 200, 330, 700, 860, 1010]):
        h = 300 + 80 * (i % 3)
        d.polygon([(S(x - 16), S(1190)), (S(x - 6), S(1190 - h)), (S(x + 8), S(1190 - h + 20)), (S(x + 16), S(1190))], fill=(60, 50, 50), outline=INK)
        d.line([(S(x), S(1190 - h * 0.6)), (S(x + 50), S(1190 - h * 0.75))], fill=(60, 50, 50), width=int(S(8)))
    return img


def make_forest(autumn=False):
    img = sky_set((120, 196, 255), (220, 242, 255), (110, 170, 90), hill=(120, 190, 110))
    d = ImageDraw.Draw(img)
    for i, x in enumerate([40, 180, 860, 1000, 320]):
        if autumn and i % 2 == 0:
            draw_tree(d, x, 1200, 520 + 40 * (i % 2), crown=(250, 196, 60), trunk=(236, 230, 214), seed=i)
        else:
            draw_pine(d, x, 1200, 480 + 60 * (i % 3), col=(50, 130, 80))
    return img


def make_center():
    img = sky_set((130, 200, 255), (225, 244, 255), (120, 176, 96), hill=(160, 196, 140))
    d = ImageDraw.Draw(img)
    # buildings (generic rehab barn + pens)
    d.rectangle([S(560), S(880), S(980), S(1180)], fill=(186, 110, 80), outline=INK, width=int(S(7)))
    d.polygon([(S(530), S(890)), (S(770), S(740)), (S(1010), S(890))], fill=(110, 80, 70), outline=INK)
    d.rectangle([S(720), S(1040), S(820), S(1180)], fill=(110, 70, 50), outline=INK, width=int(S(5)))
    for x in range(60, 520, 46):
        d.rectangle([S(x), S(1060), S(x + 10), S(1190)], fill=(200, 170, 120), outline=INK, width=int(S(3)))
    d.line([(S(50), S(1080)), (S(520), S(1080))], fill=(200, 170, 120), width=int(S(10)))
    for x in (140, 420):
        draw_tree(d, x, 1080, 380, crown=(110, 190, 90), trunk=(236, 230, 214), seed=x)
    return img


def make_clinic():
    img = vgrad(SW, SH, (232, 244, 248), (206, 228, 236)).convert("RGBA")
    d = ImageDraw.Draw(img)
    d.rectangle([0, S(1150), SW, SH], fill=(170, 200, 210))
    d.rectangle([S(80), S(1020), S(1000), S(1150)], fill=(190, 200, 214), outline=INK, width=int(S(6)))
    return img


def make_release():
    img = sky_set((150, 205, 255), (236, 244, 255), (176, 150, 110), hill=(150, 170, 130))
    d = ImageDraw.Draw(img)
    d.polygon([(S(-50), S(990)), (S(260), S(620)), (S(560), S(990))], fill=(130, 150, 160), outline=INK)
    d.polygon([(S(420), S(990)), (S(780), S(560)), (S(1140), S(990))], fill=(120, 140, 156), outline=INK)
    d.polygon([(S(700), S(660)), (S(780), S(560)), (S(860), S(660))], fill=C["white"])
    for i in range(18):
        x = (i * 67) % W; y = 1230 + (i * 53) % 500
        E(d, x, y, 34, 20, (120, 140, 90), 4)
    return img


BURNT, FOREST, AUTUMN, CENTER, CLINIC, RELEASE = make_burnt(), make_forest(), make_forest(True), make_center(), make_clinic(), make_release()


def smoke(d, t, x, y, n=5, col=(170, 160, 165)):
    for i in range(n):
        p = (t * 0.25 + i / n) % 1
        r = 40 + 120 * p
        E(d, x + 60 * math.sin(i + t * 0.5) + 80 * p, y - 500 * p, r, r * 0.8, col, 0)


def cub_walk(d, x, y, s, lt, facing=1, **kw):
    ph = lt * 6.0
    draw_bear(d, x, y, s, facing, ph, walk=kw.pop("walk", 0.8), open_=blink(lt, 2), **kw)


def crate(d, x, base, w=300, h=220, door=0.0):
    d.rectangle([S(x - w / 2), S(base - h), S(x + w / 2), S(base)], fill=(190, 150, 100), outline=INK, width=int(S(7)))
    for i in range(1, 4):
        d.line([(S(x - w / 2), S(base - h * i / 4)), (S(x + w / 2), S(base - h * i / 4))], fill=(150, 112, 74), width=int(S(5)))
    # front door (swings open = shrinks horizontally)
    dw = (w * 0.5) * (1 - door)
    d.rectangle([S(x + w / 2 - 4), S(base - h + 20), S(x + w / 2 - 4 + max(6, dw * 0.35)), S(base - 10)], fill=(120, 90, 60), outline=INK, width=int(S(5)))


# ------------------------------------------------------------------ scenes
def s0(t, lt):
    img = BURNT.copy(); d = ImageDraw.Draw(img)
    smoke(d, t, 820, 900); smoke(d, t + 1.7, 150, 950, 4)
    x = 300 + 70 * lt
    shadow(d, x + 20, 1262, 300, col=(100, 86, 80))
    cub_walk(d, x, 1260, 1.35, lt, walk=0.5, expr="sleepy", sore=1.0)
    motes(d, t, seed=4, n=18, area=(0, 300, 1080, 1250), col=(250, 170, 120), drift=30)
    fg_blur(img, "rock", -60, 1330, 380, 220, col=(50, 42, 40), seed=1)
    cam_move(lt, [(0, 520, 1060, 1.25), (1.6, 540, 1120, 1.45), (3.4, x + 110, 1220, 2.0), (4.6, x + 130, 1230, 2.1)])   # push in to the paws
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "BURNED PAWS", 112, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "31 POUNDS", 90, C["white"], scale=pop(prog(lt, 1.4, 0.35)), rot=2)))
    return img


def _s1a(t, lt):
    img = BURNT.copy(); d = ImageDraw.Draw(img)
    for i in range(6):
        fx = 120 + i * 170
        h = 60 + 30 * math.sin(t * 5 + i)
        d.polygon([(S(fx - 40), S(985)), (S(fx), S(985 - h)), (S(fx + 40), S(985))], fill=(255, 150, 60))
    smoke(d, t, 300, 950, 6); smoke(d, t + 2, 800, 950, 6)
    cam_move(lt, [(0, 540, 960, 1.05), (3.6, 540, 920, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ASPEN ACRES FIRE", 84, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.2, 0.35)), rot=-2))
    return img


def _s1b(t, l2):
    img = CENTER.copy(); d = ImageDraw.Draw(img)
    x = move(l2, 0.0, 1.4, -200, 430)
    shadow(d, x, 1192, 320, col=(96, 146, 80))
    crate(d, x, 1190)
    cam_move(l2, [(0, 500, 1080, 1.5), (3.4, 520, 1060, 1.35)])
    hud(lambda im, l2=l2: sticker(im, 470, 330, "JULY 20", 120, C["yellow"], scale=pop(prog(l2, 0.9, 0.35)), rot=-2))
    return img


def _s1c(t, l3):
    img = CLINIC.copy(); d = ImageDraw.Draw(img)
    for i in range(4):
        px, py = 220 + i * 210, 960 + 30 * math.sin(i)
        sc = pop(prog(l3, 0.1 + i * 0.18, 0.3))
        if sc > 0.02:
            E(d, px, py, 80 * sc, 70 * sc, (200, 120, 110), 6)
            for j in range(4):
                E(d, px - 54 * sc + j * 36 * sc, py - 85 * sc, 18 * sc, 20 * sc, (200, 120, 110), 5)
    cam_move(l3, [(0, 540, 960, 1.15), (3, 540, 960, 1.25)])
    hud(lambda im, l3=l3: sticker(im, 470, 330, "ALL 4 PAWS", 112, C["white"], scale=pop(prog(l3, 0.0, 0.3)), rot=2))
    return img


def s1(t, lt):
    return craft.beats(t, lt, [(0.0, _s1a), (3.6, _s1b), (7.0, _s1c)])


def s2(t, lt):
    img = CENTER.copy(); d = ImageDraw.Draw(img)
    draw_signpost(d, 300, 1260, "FRISCO CREEK", 48)
    draw_clouds(d, t)
    motes(d, t, seed=8, n=10, area=(0, 300, 1080, 1100))
    cam_move(lt, [(0, 600, 1000, 1.1), (3.0, 420, 1050, 1.45), (6.2, 400, 1060, 1.55)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "BEAR REHAB", 110, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.35)), rot=-2),
                           sticker(im, 470, 520, "RUN BY COLORADO WILDLIFE", 52, C["white"], scale=pop(prog(lt, 2.4, 0.35)), rot=1)))
    return img


def _s3a(t, lt):
    img = CLINIC.copy(); d = ImageDraw.Draw(img)
    glow(img, 560, 760, 300, col=(255, 150, 200), a=90 + 10 * int(4 * math.sin(lt * 4)))
    d.rectangle([S(500), S(520), S(620), S(560)], fill=(140, 140, 160), outline=INK, width=int(S(5)))
    d.polygon([(S(470), S(640)), (S(650), S(640)), (S(600), S(560)), (S(520), S(560))], fill=(230, 230, 240), outline=INK)
    draw_bear(d, 470, 1150, 1.5, 1, 0, 0, open_=blink(lt, 3), expr="sleepy", bandage=ease_out(prog(lt, 0.6, 1.2)), squash=0.025 * math.sin(lt * 2.5), head=0.15 * math.sin(lt * 1.3))
    cam_move(lt, [(0, 520, 900, 1.3), (3.3, 560, 1020, 1.6)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "LIGHT THERAPY", 100, C["pink"], fg=C["white"], scale=pop(prog(lt, 0.9, 0.35)), rot=-2))
    return img


def _s3b(t, l2):
    img = CLINIC.copy(); d = ImageDraw.Draw(img)
    day = 1 + int(8 * ease_in_out(prog(l2, 0.0, 1.6)))
    d.rounded_rectangle([S(330), S(560), S(750), S(980)], radius=S(26), fill=C["white"], outline=INK, width=int(S(8)))
    d.rectangle([S(330), S(560), S(750), S(660)], fill=(255, 92, 92), outline=INK, width=int(S(8)))
    text_center(d, 540, 820, str(day), 220)
    off = prog(l2, 1.8, 0.4)
    draw_bear(d, 540, 1300, 0.8, -1, 0, 0, open_=blink(t, 3), expr="joy" if off > 0.5 else "happy", bandage=1 - off, squash=squash(l2, 1.8))
    if 0 < off < 1:
        for i in range(4):
            E(d, 480 + i * 40 + 200 * off * (i - 1.5), 1290 - 300 * off + 400 * off * off, 20, 10, C["white"], 3)
    cam_move(l2, [(0, 540, 900, 1.25), (3.2, 540, 960, 1.1)])
    hud(lambda im, l2=l2: sticker(im, 470, 330, "9 DAYS", 130, C["yellow"], scale=pop(prog(l2, 1.6, 0.3)), rot=2))
    return img


def s3(t, lt):
    return craft.beats(t, lt, [(0.0, _s3a), (3.3, _s3b)])


def _s4a(t, lt):
    img = vgrad(SW, SH, (190, 226, 160), (150, 200, 120)).convert("RGBA"); d = ImageDraw.Draw(img)
    n = int(47 * ease_in_out(prog(lt, 1.2, 3.0)))
    for i in range(n):
        cx = 110 + (i % 7) * 140 + (40 if (i // 7) % 2 else 0); cy = 640 + (i // 7) * 120
        sc = pop(clamp((lt - 1.2 - i * 3.0 / 47) / 0.25))
        if sc > 0.05:
            E(d, cx, cy, 44 * sc, 40 * sc, BEAR["body"], 4)
            for ex in (-28, 28): E(d, cx + ex * sc, cy - 34 * sc, 14 * sc, 14 * sc, BEAR["body"], 4)
            E(d, cx, cy + 12 * sc, 18 * sc, 12 * sc, BEAR["snout"], 3)
            craft.draw_eyes(d, cx, cy - 8 * sc, 6 * sc, blink(t, i), gap=28 * sc)
    cam_move(lt, [(0, 540, 980, 1.15), (4.8, 540, 1000, 1.0)])
    hud(lambda im, lt=lt, n=n: (sticker(im, 470, 330, "NOT ALONE", 100, C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-2),
                                sticker(im, 470, 500, f"{n} CUBS", 120, C["yellow"], scale=pop(prog(lt, 1.2, 0.3)), rot=2) if lt > 1.2 else None))
    return img


def _s4b(t, l2):
    img = vgrad(SW, SH, (40, 46, 80), (70, 70, 120)).convert("RGBA"); d = ImageDraw.Draw(img)
    for x in range(0, W, 90):
        d.line([(S(x), 0), (S(x), SH)], fill=(60, 66, 104), width=int(S(2)))
    h1 = 300 * ease_out(prog(l2, 0.2, 0.8)); h2 = 700 * move(l2, 0.9, 1.0, 0, 1)
    draw_bar(d, 250, 1250, 220, max(1, h1), (150, 160, 200))
    draw_bar(d, 600, 1250, 220, max(1, h2), C["yellow"])
    if h1 > 20: text_center(d, 250, 1250 - h1 - 60, "~20", 70, fill=C["white"])
    if h2 > 20: text_center(d, 600, 1250 - h2 - 60, "47", 90, fill=C["yellow"])
    text_center(d, 250, 1310, "USUAL", 48, fill=C["white"]); text_center(d, 600, 1310, "2026", 48, fill=C["white"])
    cam_move(l2, [(0, 500, 1000, 1.1), (3.4, 520, 980, 1.2)])
    hud(lambda im, l2=l2: sticker(im, 470, 330, "A RECORD", 110, C["pink"], fg=C["white"], scale=pop(prog(l2, 1.6, 0.3)), rot=-2))
    return img


def s4(t, lt):
    return craft.beats(t, lt, [(0.0, _s4a), (4.8, _s4b)])


def _s5a(t, lt):
    img = vgrad(SW, SH, (130, 190, 110), (110, 170, 96)).convert("RGBA"); d = ImageDraw.Draw(img)
    E(d, 540, 960, 330, 330, (150, 150, 170), 8); E(d, 540, 960, 280, 280, (200, 200, 215), 0)
    items = [(430, 860, "feed"), (640, 880, "berry"), (520, 1060, "fish"), (690, 1060, "berry"), (400, 1030, "feed")]
    for i, (x, y, kind) in enumerate(items):
        sc = pop(prog(lt, 0.2 + i * 0.25, 0.3))
        if sc < 0.05: continue
        if kind == "feed":
            for j in range(5): E(d, x + (j % 3) * 30 * sc, y + (j // 3) * 26 * sc, 16 * sc, 13 * sc, (180, 130, 80), 3)
        elif kind == "berry":
            for j in range(4): E(d, x + (j % 2) * 34 * sc, y + (j // 2) * 30 * sc, 18 * sc, 18 * sc, (90, 60, 160), 3)
        else:
            draw_fish(d, x, y, 1.6 * sc, (120, 170, 220), 1, t)
    cam_move(lt, [(0, 540, 960, 1.2), (3.8, 540, 960, 1.45)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "FEED, BERRIES, FISH", 76, C["white"], scale=pop(prog(lt, 0.2, 0.35)), rot=-2))
    return img


def _s5b(t, l2):
    img = CENTER.copy(); d = ImageDraw.Draw(img)
    d.rectangle([S(620), S(700), S(1080), S(1200)], fill=(170, 140, 110), outline=INK, width=int(S(8)))
    for y in range(740, 1200, 60): d.line([(S(620), S(y)), (S(1080), S(y))], fill=(150, 120, 92), width=int(S(4)))
    d.rectangle([S(640), S(1040), S(720), S(1110)], fill=(60, 50, 50), outline=INK, width=int(S(5)))
    fx = move(l2, 0.4, 0.9, 680, 520)
    draw_fish(d, fx, 1150, 1.2, (120, 170, 220), -1, t)
    cub_walk(d, 300, 1240, 1.0, l2, facing=1, walk=0.3)
    cam_move(l2, [(0, 560, 1040, 1.4), (3.6, 520, 1060, 1.5)])
    hud(lambda im, l2=l2: sticker(im, 470, 330, "STAYING WILD", 100, C["teal"], fg=C["white"], scale=pop(prog(l2, 1.6, 0.35)), rot=2))
    return img


def s5(t, lt):
    return craft.beats(t, lt, [(0.0, _s5a), (3.8, _s5b)])


def s6(t, lt):
    img = AUTUMN.copy(); d = ImageDraw.Draw(img)
    for i in range(8):   # falling leaves
        p = (lt * 0.3 + i / 8) % 1
        E(d, 80 + i * 130 + 40 * math.sin(lt * 2 + i), 300 + 900 * p, 14, 9, (250, 170, 40), 3)
    # scale with the cub on it
    d.rectangle([S(330), S(1180), S(750), S(1230)], fill=(160, 170, 190), outline=INK, width=int(S(6)))
    lb = int(31 + (122 - 31) * ease_in_out(prog(lt, 0.6, 3.2)))
    grow = 1.0 + 0.45 * ease_in_out(prog(lt, 0.6, 3.2))
    draw_bear(d, 540, 1185, 0.75 * grow, 1, 0, 0, open_=blink(lt, 5), expr="joy" if lt > 3.9 else "happy", squash=squash(lt, 3.9))
    d.rounded_rectangle([S(420), S(1240), S(660), S(1320)], radius=S(16), fill=(40, 46, 70), outline=INK, width=int(S(5)))
    text_center(d, 540, 1280, f"{lb} LB", 50, fill=(120, 255, 160))
    cam_move(lt, [(0, 540, 1150, 1.6), (4.0, 540, 1050, 1.25), (6.9, 540, 1040, 1.3)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FULLY HEALED", 100, C["white"], scale=pop(prog(lt, 0.2, 0.35)), rot=-2),
                           sticker(im, 470, 520, "120+ POUNDS", 100, C["yellow"], scale=pop(prog(lt, 3.9, 0.3)), rot=2)))
    return img


def _s7a(t, lt):
    img = RELEASE.copy(); d = ImageDraw.Draw(img)
    for i in range(5):
        x0 = 120 + i * 40
        x = move(lt, 0.3 + i * 0.25, 2.4, x0, x0 + 520 + i * 30)
        y = 1180 + i * 40
        shadow(d, x, y + 2, 180, col=(150, 126, 90))
        draw_bear(d, x, y, 0.6 + 0.05 * i, 1, lt * 7 + i, walk=1.0, open_=blink(t, i))
    draw_clouds(d, t)
    cam_move(lt, [(0, 540, 1080, 1.05), (3.9, 620, 1100, 1.2)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "NOV 24", 120, C["yellow"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2),
                           sticker(im, 470, 520, "5 CUBS SET FREE", 84, C["white"], scale=pop(prog(lt, 1.2, 0.35)), rot=2)))
    return img


def _s7b(t, l2):
    img = RELEASE.copy(); d = ImageDraw.Draw(img)
    d.ellipse([S(380), S(1150), S(760), S(1330)], fill=(110, 80, 60), outline=INK, width=int(S(6)))
    dig = math.sin(l2 * 10)
    draw_bear(d, 560, 1250, 1.1, -1, dig * 0.8, walk=0.4, open_=blink(l2, 6), head=-0.6)
    for i in range(6):
        p = (l2 * 1.6 + i / 6) % 1
        E(d, 700 + 200 * p, 1180 - 260 * p + 380 * p * p, 12, 10, (120, 90, 64), 3)
    fg_blur(img, "grass", 700, 1280, 420, 300, col=(70, 90, 50), seed=3)
    cam_move(l2, [(0, 600, 1200, 1.8), (3.7, 580, 1200, 2.0)])
    hud(lambda im, l2=l2: sticker(im, 470, 330, "DIGGING DENS", 100, C["teal"], fg=C["white"], scale=pop(prog(l2, 0.4, 0.35)), rot=-2))
    return img


def s7(t, lt):
    return craft.beats(t, lt, [(0.0, _s7a), (3.9, _s7b)])


def _s8a(t, lt):
    img = RELEASE.copy(); d = ImageDraw.Draw(img)
    door = ease_out(prog(lt, 0.2, 0.4))
    peek = move(lt, 1.0, 0.8, 0, 1)                 # head pokes out (anticipation + overshoot)
    look = math.sin(lt * 3) * 0.4 if lt > 1.9 else 0
    shadow(d, 330, 1312, 330, col=(150, 126, 90))
    draw_bear(d, 350 + 120 * peek, 1300 - 8 * abs(math.sin(lt * 4)) * peek, 1.0, 1, 0, 0, open_=1.0 if 1.4 < lt < 2.2 else blink(lt, 7),
              expr="wow" if lt > 1.8 else "happy", head=0.3 + look)
    crate(d, 330, 1310, door=door)
    d.rectangle([S(0), S(1080), S(178), S(1320)], fill=(176, 150, 110))
    cam_move(lt, [(0, 420, 1180, 1.9), (2.8, 470, 1180, 2.1)])   # low close on the box
    hud(lambda im, lt=lt: sticker(im, 470, 330, "PEEK...", 110, C["white"], scale=pop(prog(lt, 1.2, 0.3)), rot=-3))
    return img


def _s8b(t, l2):
    img = RELEASE.copy(); d = ImageDraw.Draw(img)
    crate(d, 330, 1310, door=1)
    shadow(d, 330, 1312, 330, col=(150, 126, 90))
    dash = ease_in_out(prog(l2, 0.0, 2.2))
    x = move(l2, 0.0, 3.0, 470, 1120, antic=0.05)
    for i in range(4):  # speed lines + dust
        LN(d, [(x - 200 - i * 40, 1180 + i * 30), (x - 80 - i * 40, 1180 + i * 30)], C["white"], 8)
        E(d, x - 160 - i * 70, 1300, 30 + 15 * i, 20 + 8 * i, (210, 196, 170), 0)
    draw_bear(d, x, 1300, 1.0, 1, l2 * 14, walk=1.0, open_=1.0, expr="joy")
    shake(l2, 0.1, amp=6)
    cam_move(l2, [(0, 600, 1100, 1.25), (2.9, 760, 1100, 1.1)])
    hud(lambda im, l2=l2: (sticker(im, 470, 330, "PEEK...", 110, C["white"], rot=-3),
                           sticker(im, 470, 520, "...AND GONE!", 100, C["yellow"], scale=pop(prog(l2, 0.2, 0.3)), rot=2)))
    return img


def s8(t, lt):
    return craft.beats(t, lt, [(0.0, _s8a), (2.7, _s8b)])

def s9(t, lt):   # mirrors the hook framing, now green and healed (loop)
    img = FOREST.copy(); d = ImageDraw.Draw(img)
    x = 300 + 70 * lt
    shadow(d, x + 20, 1262, 300, col=(80, 140, 70))
    cub_walk(d, x, 1260, 1.35, lt, walk=0.5, expr="joy" if lt > 1 else "happy")
    motes(d, t, seed=4, n=14, area=(0, 300, 1080, 1250))
    fg_blur(img, "leaves", -80, 1330, 300, 200, col=(60, 120, 70), seed=1)
    cam_move(lt, [(0, 520, 1060, 1.25), (3.0, 520, 1100, 1.4)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


def card_hero(d, lt):
    draw_bear(d, 450, 960, 1.6, 1, 0, 0, open_=blink(lt, 9), expr="joy", squash=squash(lt, 0.2, 0.12))


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    tim = json.load(open(f"{REPO}/out/ep011/timing.json"))
    st = tim["starts"]
    SFX = [(0.12, "pop"), (st[1] + 3.6 + 1.0, "pop"), (st[3] + 3.3 + 1.65, "sparkle"), (st[4] + 1.3, "pop"),
           (st[6] + 3.95, "sparkle"), (st[7] + 0.15, "pop"), (st[8] + 1.25, "pop"), (st[8] + 2.75, "whoosh")]
    run2("ep011", "bear_cub_burned_paws_healed", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(card_hero), seed=11)
