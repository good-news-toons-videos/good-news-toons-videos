"""Episode 016: London Museum opens in Smithfield's restored Victorian General Market (Nov 28, 2026).
Sources: Euronews (Nov 27-28, 2026), London Museum (press release + opening blog), IanVisits."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "This market sat empty for over 30 years.",
    "London's Victorian Smithfield General Market opened in 1883, designed by the architect of Tower Bridge. It closed in the 1990s and fell apart.",
    "Now that empty market is the new home of the London Museum, which opened its doors on November 28th, its 50th birthday.",
    "It calls itself the world's largest city museum, with around seven million objects.",
    "The permanent galleries are free, covering 450,000 years of history, from Roman London to today.",
    "You can see a Roman floor mosaic, Charles Dickens' chair and Queen Victoria's mourning dress.",
    "There's even a chunk of the Whitechapel Fatberg, a lump of fat that clogged a sewer. Please, don't flush wipes.",
    "Downstairs, a six-meter window lets you watch real Thameslink trains rumble right through the museum.",
    "More than 100,000 people helped create it, and a second phase, next door in the old Poultry Market, opens in 2028.",
    "Follow for a little good news every day.",
]


def street(dusk=False, sepia=False):
    top, bot = ((170, 190, 220), (236, 230, 220)) if not dusk else ((90, 90, 160), (250, 190, 150))
    if sepia: top, bot = (220, 196, 150), (246, 228, 190)
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    for i in range(9):   # distant city roofs
        x = i * 130 - 20; h = 140 + 60 * (i % 3)
        d.rectangle([S(x), S(900 - h), S(x + 110), S(900)], fill=tint(top, 0.85), outline=tint(top, 0.7), width=int(S(3)))
    d.rectangle([0, S(1300), SW, SH], fill=(170, 160, 150) if not sepia else (200, 176, 136))
    d.rectangle([0, S(1300), SW, S(1320)], fill=(140, 130, 120))
    return img


STREET, SEPIA, DUSK = street(), street(sepia=True), street(dusk=True)
HALL = vgrad(SW, SH, (250, 236, 210), (236, 214, 180)).convert("RGBA")
_d = ImageDraw.Draw(HALL)
for _x in range(0, W, 180):
    _d.line([(S(_x), S(200)), (S(_x), S(1250))], fill=(214, 196, 166), width=int(S(10)))
_d.rectangle([0, S(1250), SW, SH], fill=(180, 150, 120))
UNDER = vgrad(SW, SH, (70, 60, 70), (110, 90, 90)).convert("RGBA")
_d = ImageDraw.Draw(UNDER)
for _i in range(0, W, 60):
    for _j in range(0, 1300, 40):
        _d.rectangle([S(_i + (_j // 40 % 2) * 30), S(_j), S(_i + 56 + (_j // 40 % 2) * 30), S(_j + 36)], outline=(90, 74, 78), width=int(S(3)))
_d.rectangle([0, S(1300), SW, SH], fill=(60, 52, 56))


def pedestal(d, x, base, w=260):
    d.rectangle([S(x - w / 2), S(base), S(x + w / 2), S(base + 160)], fill=(240, 236, 228), outline=INK, width=int(S(6)))


def people(d, t, n, y, seed=0, s=0.8, walk=True):
    for i in range(n):
        x = (rnd(seed, i) * W + (t * 40 * (1 if i % 2 else -1) if walk else 0)) % (W + 200) - 100
        cols = [(230, 110, 80), (80, 140, 230), (90, 190, 120), (240, 190, 70), (180, 120, 220)]
        draw_person(d, x, y + 20 * (i % 3), s, t * 6 + i, 1 if i % 2 else -1, body=cols[i % 5], run=0.25 if walk else 0)


def s0(t, lt):
    img = STREET.copy(); d = ImageDraw.Draw(img)
    draw_market_hall(d, 540, 1300, 2.2, t, shabby=1.0, lit=0.0)
    motes(d, t, seed=6, n=20, area=(0, 500, 1080, 1300), col=(220, 210, 190), drift=14)
    tx = move(lt, 0.4, 3.0, -100, 700, antic=0.0)      # a tumbleweed-ish ball of dust rolls by
    E(d, tx, 1280 - 20 * abs(math.sin(lt * 5)), 30, 30, (190, 170, 130), 4)
    cam_move(lt, [(0, 540, 1000, 1.05), (4.0, 540, 1020, 1.25)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "EMPTY", 130, C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "30+ YEARS", 110, C["yellow"], scale=pop(prog(lt, 1.6, 0.3)), rot=2)))
    return img


def _s1a(t, lt):
    img = SEPIA.copy(); d = ImageDraw.Draw(img)
    draw_market_hall(d, 540, 1300, 2.2, t, shabby=0.0, lit=0.6)
    people(d, t, 6, 1300, seed=2, s=0.9)
    cam_move(lt, [(0, 540, 1050, 1.15), (3.9, 540, 1050, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "OPENED 1883", 110, C["yellow"], scale=pop(prog(lt, 1.6, 0.3)), rot=-2))
    return img


def tower_bridge(d, x, y, s):
    k = 100 * s
    for tx in (-1.1, 1.1):
        d.rectangle([S(x + tx * k - 0.25 * k), S(y - 2.2 * k), S(x + tx * k + 0.25 * k), S(y)], fill=(200, 196, 180), outline=INK, width=int(S(5)))
        poly(d, [(x + tx * k - 0.3 * k, y - 2.2 * k), (x + tx * k, y - 2.7 * k), (x + tx * k + 0.3 * k, y - 2.2 * k)], (90, 110, 140), 5)
    d.rectangle([S(x - 1.1 * k), S(y - 1.9 * k), S(x + 1.1 * k), S(y - 1.75 * k)], fill=(120, 170, 220), outline=INK, width=int(S(4)))
    d.rectangle([S(x - 2.2 * k), S(y - 0.6 * k), S(x + 2.2 * k), S(y - 0.45 * k)], fill=(120, 170, 220), outline=INK, width=int(S(4)))


def _s1b(t, lt):
    img = vgrad(SW, SH, (170, 200, 236), (236, 240, 246)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1150), SW, SH], fill=(90, 130, 170))
    tower_bridge(d, 540, 1160, 1.6)
    cam_move(lt, [(0, 540, 940, 1.1), (3.4, 540, 940, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SAME ARCHITECT", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=2))
    return img


def _s1c(t, lt):
    img = STREET.copy(); d = ImageDraw.Draw(img)
    sh = ease_in_out(prog(lt, 0.3, 1.6))
    draw_market_hall(d, 540, 1300, 2.2, t, shabby=sh, lit=0.6 * (1 - sh))
    cam_move(lt, [(0, 540, 1000, 1.25), (3.7, 540, 1000, 1.1)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "CLOSED 1990s", 104, C["orange"], fg=C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (4.0, _s1b), (7.4, _s1c)])


def _s2a(t, lt):
    img = DUSK.copy(); d = ImageDraw.Draw(img)
    li = ease_in_out(prog(lt, 0.5, 2.0))
    if li > 0.3:
        glow(img, 540, 1050, 420, col=(255, 220, 140), a=int(80 * li) // 10 * 10 + 10)
    draw_market_hall(d, 540, 1300, 2.2, t, shabby=0.0, lit=li)
    if li > 0.6:
        d.rounded_rectangle([S(300), S(800), S(780), S(880)], radius=S(14), fill=(200, 50, 70), outline=INK, width=int(S(6)))
        text_center(d, 540, 840, "LONDON MUSEUM", 50, fill=C["white"])
    people(d, t, 7, 1310, seed=3, s=0.85)
    cam_move(lt, [(0, 540, 1050, 1.1), (4.3, 540, 1020, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "OPEN NOV 28", 110, C["yellow"], scale=pop(prog(lt, 2.3, 0.3)), rot=-2))
    return img


def _s2b(t, lt):
    img = HALL.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(300), S(1050), S(780), S(1250)], radius=S(30), fill=(255, 190, 200), outline=INK, width=int(S(7)))   # cake
    d.rounded_rectangle([S(360), S(900), S(720), S(1060)], radius=S(26), fill=(255, 236, 210), outline=INK, width=int(S(7)))
    text_center(d, 540, 1150, "50", 110, fill=C["white"], stroke=5, stroke_fill=INK)
    for i in range(5):
        x = 400 + i * 70
        d.rectangle([S(x - 8), S(820), S(x + 8), S(900)], fill=(120, 190, 255), outline=INK, width=int(S(3)))
        fl = 1 + 0.15 * math.sin(lt * 12 + i)
        E(d, x, 800, 12, 20 * fl, (255, 196, 60), 3)
    draw_confetti(d, lt, 0.4, n=40, seed=8)
    cam_move(lt, [(0, 540, 1000, 1.35), (4.0, 540, 1000, 1.5)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "50TH BIRTHDAY", 104, C["pink"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.4, _s2b)])


ICONS = ["vase", "coin", "hat", "clock", "book", "shoe", "lamp"]


def icon(d, kind, x, y, s=1.0):
    k = 40 * s
    if kind == "vase": poly(d, [(x - k * 0.5, y - k), (x + k * 0.5, y - k), (x + k * 0.8, y), (x + k * 0.4, y + k), (x - k * 0.4, y + k), (x - k * 0.8, y)], (220, 140, 90), 4)
    elif kind == "coin": E(d, x, y, k, k, (250, 206, 70), 4)
    elif kind == "hat": d.rectangle([S(x - k * 0.6), S(y - k), S(x + k * 0.6), S(y + k * 0.4)], fill=(60, 60, 70), outline=INK, width=int(S(4))); d.rectangle([S(x - k), S(y + k * 0.4), S(x + k), S(y + k * 0.6)], fill=(60, 60, 70))
    elif kind == "clock": E(d, x, y, k, k, C["white"], 4); LN(d, [(x, y), (x, y - k * 0.7)], INK, 5); LN(d, [(x, y), (x + k * 0.5, y)], INK, 5)
    elif kind == "book": d.rectangle([S(x - k * 0.7), S(y - k), S(x + k * 0.7), S(y + k)], fill=(90, 140, 220), outline=INK, width=int(S(4)))
    elif kind == "shoe": E(d, x, y, k, k * 0.45, (170, 90, 60), 4)
    else: poly(d, [(x - k * 0.6, y), (x + k * 0.6, y), (x + k * 0.3, y - k), (x - k * 0.3, y - k)], (255, 220, 120), 4)


def s3(t, lt):
    img = HALL.copy(); d = ImageDraw.Draw(img)
    for i in range(40):   # objects keep arriving (enter from top, fall into the shelves)
        st = i * 0.12
        p = ease_out(prog(lt, st, 0.8))
        if p <= 0: continue
        x = 150 + (i % 8) * 110; yy = 760 + (i // 8) * 120
        icon(d, ICONS[i % 7], x, 300 + (yy - 300) * p, 1.1)
    for j in range(5):
        d.rectangle([S(80), S(800 + j * 120), S(1000), S(812 + j * 120)], fill=(150, 110, 80))
    n = int(7_000_000 * ease_out(prog(lt, 0.4, 3.4)))
    cam_move(lt, [(0, 540, 1000, 1.05), (6.5, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "\"WORLD'S LARGEST\"", 86, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 520, f"~{n:,} OBJECTS", 70, C["yellow"], scale=pop(prog(lt, 2.0, 0.3)), rot=2) if lt > 2.0 else None)
    return img


def _s4a(t, lt):
    img = HALL.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(220), S(820), S(860), S(1160)], radius=S(26), fill=(255, 236, 190), outline=INK, width=int(S(8)))
    for y in range(840, 1160, 40):
        E(d, 220, y + 20, 12, 12, HALL.getpixel((10, 10))[:3], 0)
    text_center(d, 540, 930, "ADMIT ONE", 56)
    sc = move(lt, 0.8, 0.5, 2.0, 1.0, antic=0.0)
    if lt > 0.8:
        lay = Image.new("RGBA", (S(420), S(200)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(10), S(10), S(410), S(190)], radius=S(20), outline=(60, 190, 110), width=S(14))
        text_center(ld, 210, 100, "FREE", 110, fill=(60, 190, 110))
        paste_scaled(img, lay, 560, 1060, sc, rot=-12, alpha=min(1, (lt - 0.8) * 5))
    shake(lt, 1.3, amp=8)
    cam_move(lt, [(0, 540, 1000, 1.3), (3.8, 540, 1000, 1.4)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "FREE GALLERIES", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s4b(t, lt):
    img = UNDER.copy(); d = ImageDraw.Draw(img)
    p = ease_in_out(prog(lt, 0.2, 2.8))
    LN(d, [(120, 1000), (120 + 840 * p, 1000)], C["yellow"], 14)
    for i, (u, lab) in enumerate([(0.0, "450,000 YRS AGO"), (0.55, "ROMAN LONDON"), (1.0, "TODAY")]):
        if p >= u - 0.01:
            x = 120 + 840 * u
            E(d, x, 1000, 22, 22, C["white"], 5)
            text_center(d, min(max(x, 290), 800), 1080 + (i % 2) * 70, lab, 40, fill=C["white"])
    cam_move(lt, [(0, 540, 1000, 1.05), (4.0, 540, 1000, 1.12)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "450,000 YEARS", 104, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.8, _s4b)])


def _s5(kind):
    def f(t, lt):
        img = HALL.copy(); d = ImageDraw.Draw(img)
        if kind == "mosaic":
            draw_mosaic(d, 540, 1000, 520, t, reveal=ease_out(prog(lt, 0.0, 1.4)) * 1.05)
            lab = "ROMAN MOSAIC"
            cam_move(lt, [(0, 540, 1000, 1.2), (2.3, 540, 1000, 1.35)])     # top-down macro
        elif kind == "chair":
            pedestal(d, 540, 1170)
            draw_chair(d, 540, 1170, 2.0)
            lab = "DICKENS' CHAIR"
            cam_move(lt, [(0, 520, 1000, 1.5), (2.3, 540, 1000, 1.65)])
        else:
            pedestal(d, 540, 1170)
            draw_dress(d, 540, 1170, 1.7)
            lab = "VICTORIA'S DRESS"
            cam_move(lt, [(0, 540, 920, 1.3), (2.3, 540, 900, 1.45)])
        people(d, t, 2, 1420, seed=5, s=1.1)
        hud(lambda im, lt=lt: sticker(im, 470, 330, lab, 96, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2))
        return img
    return f


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5("mosaic")), (2.4, _s5("chair")), (4.4, _s5("dress"))])


def _s6a(t, lt):
    img = UNDER.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 980, 300, col=(255, 236, 200), a=60)
    draw_case(d, 540, 1200, 560, 460)
    draw_blob(d, 540, 1040, 170, t)
    cam_move(lt, [(0, 540, 1050, 1.35), (4.6, 540, 1050, 1.5)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "THE FATBERG", 110, (226, 214, 170), scale=pop(prog(lt, 0.6, 0.3)), rot=-2))
    return img


def _s6b(t, lt):   # gag: a wet wipe tries to sneak into the toilet, a big NO
    img = vgrad(SW, SH, (220, 240, 250), (200, 226, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    for x in range(0, W, 90):
        d.line([(S(x), 0), (S(x), S(1250))], fill=(206, 228, 240), width=int(S(4)))
    d.rectangle([0, S(1250), SW, SH], fill=(170, 200, 214))
    E(d, 540, 1150, 230, 110, C["white"], 8)                          # toilet bowl (cute, clean)
    E(d, 540, 1130, 180, 70, (180, 220, 240), 0)
    d.rounded_rectangle([S(380), S(820), S(700), S(1060)], radius=S(30), fill=C["white"], outline=INK, width=int(S(8)))
    wy = move(lt, 0.4, 1.4, 560, 1060)
    stop = lt > 2.0
    wx = 540 + (0 if not stop else 260 * ease_out(prog(lt, 2.0, 0.4)))
    d.rounded_rectangle([S(wx - 70), S(wy - 50), S(wx + 70), S(wy + 50)], radius=S(16), fill=(240, 250, 255), outline=INK, width=int(S(6)))
    E(d, wx - 25, wy - 5, 8, 8, INK, 0); E(d, wx + 25, wy - 5, 8, 8, INK, 0)
    if stop:
        sc = pop(prog(lt, 2.0, 0.3))
        E(d, 540, 1000, 150 * sc, 150 * sc, None, 0) if False else None
        d.ellipse([S(540 - 160 * sc), S(1000 - 160 * sc), S(540 + 160 * sc), S(1000 + 160 * sc)], outline=(230, 70, 70), width=int(S(22 * sc + 1)))
        LN(d, [(540 - 110 * sc, 1000 - 110 * sc), (540 + 110 * sc, 1000 + 110 * sc)], (230, 70, 70), 22 * sc + 1)
    shake(lt, 2.0, amp=8)
    cam_move(lt, [(0, 540, 1000, 1.3), (3.8, 540, 1000, 1.4)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "DON'T FLUSH WIPES!", 70, C["yellow"], scale=pop(prog(lt, 2.05, 0.3)), rot=3))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (5.4, _s6b)])


def s7(t, lt):
    img = UNDER.copy(); d = ImageDraw.Draw(img)
    d.rounded_rectangle([S(60), S(700), S(1020), S(1200)], radius=S(20), fill=(40, 44, 60), outline=INK, width=int(S(10)))   # 6 m window
    x = 350 + lt * 520
    for xx in (x, x - 2600):
        if -50 < xx < 1950: draw_train(d, xx, 1150, 1.3)
    d.rounded_rectangle([S(60), S(700), S(1020), S(1200)], radius=S(20), outline=INK, width=int(S(16)))
    for i in range(4):   # bench visitors watching (backs to us)
        draw_person(d, 200 + i * 230, 1480, 1.0, 0, 1 if i % 2 else -1, body=[(230, 110, 80), (80, 140, 230), (90, 190, 120), (240, 190, 70)][i])
    shake(lt, (lt // 0.5) * 0.5, amp=2, dur=0.5)
    fg_blur(img, "bar", -40, 1500, 1160, 80, col=(40, 34, 40), seed=3)
    cam_move(lt, [(0, 540, 1050, 1.1), (6.9, 540, 1000, 1.25)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "6-METER WINDOW", 100, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "REAL TRAINS", 90, C["teal"], fg=C["white"], scale=pop(prog(lt, 2.6, 0.3)), rot=2))
    return img


def _s8a(t, lt):
    img = HALL.copy(); d = ImageDraw.Draw(img)
    n = int(100_000 * ease_out(prog(lt, 0.3, 3.0)))
    k = int(36 * ease_out(prog(lt, 0.3, 3.0)))
    for i in range(k):
        x = 120 + (i % 9) * 105; y = 820 + (i // 9) * 150
        E(d, x, y, 26, 26, [(230, 110, 80), (80, 140, 230), (90, 190, 120), (240, 190, 70)][i % 4], 4)
        E(d, x, y + 60, 38, 30, [(230, 110, 80), (80, 140, 230), (90, 190, 120), (240, 190, 70)][(i + 1) % 4], 4)
    cam_move(lt, [(0, 540, 1050, 1.05), (4.5, 540, 1050, 1.12)])
    hud(lambda im, lt=lt, n=n: sticker(im, 470, 330, f"{n:,}+ HELPERS", 90, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s8b(t, lt):
    img = STREET.copy(); d = ImageDraw.Draw(img)
    draw_market_hall(d, 300, 1300, 1.3, t, lit=1.0)
    d.rectangle([S(640), S(980), S(1060), S(1300)], fill=(210, 190, 170), outline=INK, width=int(S(7)))     # Poultry Market next door
    for i in range(3):
        d.rectangle([S(680 + i * 130), S(1040), S(760 + i * 130), S(1140)], fill=(170, 200, 220), outline=INK, width=int(S(5)))
    LN(d, [(950, 1300), (950, 640)], (240, 180, 60), 14)                       # crane
    LN(d, [(820, 660), (1060, 660)], (240, 180, 60), 12)
    sw = 0.15 * math.sin(lt * 1.5)
    LN(d, [(1020, 660), (1020 + 40 * sw, 860)], INK, 4)
    cam_move(lt, [(0, 640, 1080, 1.15), (4.2, 760, 1080, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "PHASE 2: 2028", 104, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.5, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (4.4, _s8b)])


def s9(t, lt):   # mirrors the hook framing, now open and full of visitors
    img = STREET.copy(); d = ImageDraw.Draw(img)
    glow(img, 540, 1050, 420, col=(255, 220, 140), a=70)
    draw_market_hall(d, 540, 1300, 2.2, t, shabby=0.0, lit=1.0)
    people(d, t, 6, 1310, seed=9, s=0.85)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.1, 540, 1010, 1.15)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep016/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (1.7, "pop"), (st[1] + 1.65, "pop"), (st[2] + 2.35, "sparkle"), (st[3] + 2.05, "pop"), (st[4] + 1.3, "pop"),
           (st[5] + 2.45, "pop"), (st[6] + 5.4 + 2.05, "boing"), (st[7] + 2.65, "pop"), (st[8] + 4.4 + 0.55, "pop")]
    run2("ep016", "london_museum_smithfield_opens", LINES, SCENES, sfx=SFX, seed=16)
