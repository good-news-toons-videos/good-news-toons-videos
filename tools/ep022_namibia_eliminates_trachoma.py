"""Episode 022: Namibia eliminates trachoma as a public health problem (WHO, Dec 2 2026).
Sources: WHO news release (2 Dec 2026), Namibia Economist (4 Dec 2026), Channel Africa (2 Dec 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from cast_health import *
from epkit import run2, REPO

LINES = [
    "This germ once put 1.5 billion people at risk.",
    "It causes trachoma, the world's leading infectious cause of blindness.",
    "Now Namibia has beaten it. On December 2nd, the World Health Organization confirmed trachoma is no longer a public health problem there.",
    "Namibia is the 35th country to get there, and the 12th in WHO's African region.",
    "Starting in 2019, health teams ran surveys in the Kunene and Zambezi regions to make sure it was gone.",
    "Worldwide, the fight uses a plan called SAFE: surgery, antibiotics, face washing and a cleaner environment.",
    "Drug maker Pfizer donates the antibiotic azithromycin, and the numbers are falling fast.",
    "In 2002, about 1.5 billion people were at risk of blindness from trachoma. By March 2026, it was 92 million.",
    "It's also the first neglected tropical disease Namibia has eliminated.",
    "Follow for a little good news every day.",
]

LAV = vgrad(SW, SH, (246, 240, 252), (232, 224, 246)).convert("RGBA")
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
DARK = vgrad(SW, SH, (36, 40, 72), (66, 64, 112)).convert("RGBA")
SAV = vgrad(SW, SH, (140, 205, 245), (240, 232, 205)).convert("RGBA")
_d = ImageDraw.Draw(SAV)
_d.rectangle([0, S(1180), SW, SH], fill=(226, 190, 130))
wavy_band(_d, 1180, 12, 340, 0.3, (226, 190, 130))
for _i, (_x, _h) in enumerate(((140, 380), (930, 330))):      # flat-topped dry-country trees
    _d.rectangle([S(_x - 12), S(1180 - _h), S(_x + 12), S(1190)], fill=(120, 84, 54), outline=INK, width=int(S(5)))
    E(_d, _x, 1180 - _h, 170, 46, (110, 160, 80), 6)
for _i in range(26):
    E(_d, rnd(31, _i) * 1080, 1220 + rnd(32, _i) * 650, 20 + 14 * rnd(33, _i), 7, (206, 166, 108), 0)
E(_d, 860, 330, 70, 70, C["sun"], 0)

# crowd layout shared by the hook, the numbers scene and the follow scene (callback)
CROWD = dict(cx=540, cy=900, cols=9, rows=7, step=100, s=0.8)
RISK_KEEP = {13, 31, 49, 22, 58, 40}          # the few (about 6 in 100) still at risk in 2026


def crowd(d, t, safe_u=0.0, keep=RISK_KEEP, cols=9, rows=7, step=100, s=0.8, cx=540, cy=900, seed=2):
    """at-risk tokens are pale lilac with a tiny germ over the head; safe tokens are bright and smiling.
    safe_u 0..1 sweeps across the crowd turning at-risk -> safe (except the `keep` set)."""
    n = cols * rows
    x0 = cx - (cols - 1) * step / 2; y0 = cy - (rows - 1) * step / 2
    for k in range(n):
        i, j = k % cols, k // cols
        x = x0 + i * step + (step * 0.25 if j % 2 else 0) - step * 0.12
        y = y0 + j * step + 3 * math.sin(t * 2.4 + k * 0.9)
        order = (i + j * 0.6) / (cols + rows * 0.6)
        u = clamp((safe_u * 1.25 - order) / 0.25) if k not in keep else 0.0
        hop = 14 * math.sin(math.pi * u) if 0 < u < 1 else 0
        skin = SKINS[int(rnd(seed, k) * len(SKINS))]; shirt = SHIRTS[int(rnd(seed + 7, k) * len(SHIRTS))]
        if u >= 0.5:
            draw_token(d, x, y - hop, s, skin, shirt, 0.0)
        else:
            draw_token(d, x, y - hop, s, tint(skin, 1.35), (196, 180, 222), 0.25, happy=False)
            draw_bacterium(d, x + 20 * s, y - 34 * s + 3 * math.sin(t * 3 + k), 0.16 * s, ang=0.4, col=GERM, t=t, face=False)


# ------------------------------------------------------------------ 0 hook
def _s0a(t, lt):
    img = LAV.copy(); d = ImageDraw.Draw(img)
    crowd(d, t)
    gx, gy = 540 + 40 * math.sin(lt * 1.3), 1290 + 22 * math.sin(lt * 2.6)
    glow(img, gx, gy, 170, (220, 200, 245), 120)
    draw_germ(d, gx, gy, 3.1, t, open_=blink(t, 4), ang=0.12 * math.sin(lt * 1.7))
    cam_move(lt, [(0, 540, 1040, 1.12), (2.6, 540, 1060, 1.24)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "1.5 BILLION AT RISK", 96, C["orange"], fg=C["white"], scale=pop(prog(lt, -0.2, 0.3)), rot=-3))
    return img


def _s0b(t, lt):
    img = LAV.copy(); d = ImageDraw.Draw(img)
    crowd(d, t)
    gx, gy = 540 + 40 * math.sin((lt + 2.5) * 1.3), 1290 + 22 * math.sin((lt + 2.5) * 2.6)
    glow(img, gx, gy, 170, (220, 200, 245), 120)
    ex, op = face_at(lt, [(0, "happy"), (0.9, "wow")], t=t, seed=4)
    draw_germ(d, gx, gy, 2.6, t, open_=op, ang=0.12 * math.sin((lt + 2.5) * 1.7))
    cam_move(lt, [(0, 540, 1220, 1.75), (2.0, 540, 1240, 1.9)])
    hud(lambda im: safe_sticker(im, 330, "1.5 BILLION AT RISK", 96, C["orange"], fg=C["white"], rot=-3))
    return img


def s0(t, lt):
    return beats(t, lt, [(0.0, _s0a), (2.45, _s0b)])


# ------------------------------------------------------------------ 1 trachoma, leading infectious cause of blindness
def _s1a(t, lt):
    img = LAV.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=5, n=16, col=(225, 214, 240))
    glow(img, 520, 1000, 260, (225, 205, 245), 110)
    draw_germ(d, 520, 1000 + 14 * math.sin(lt * 2.2), 4.2, t, open_=blink(t, 4), ang=-0.18 + 0.06 * math.sin(lt * 1.4))
    cam_move(lt, [(0, 520, 1000, 1.5), (2.4, 520, 990, 1.62)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "TRACHOMA", 120, C["white"], scale=pop(prog(lt, 0.55, 0.3)), rot=-2))
    return img


def _s1b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    glow(img, 500, 950, 300, (255, 236, 200), 120)
    hz = ease_in_out(prog(lt, 0.3, 1.2))
    draw_eye_icon(d, 500, 950, 300, open_=1 - 0.35 * hz if blink(t, 9) > 0.5 else 0.1, bright=1 - 0.65 * hz, look=(0.2 * math.sin(lt), 0))
    draw_germ(d, 820 - 30 * ease_out(prog(lt, 0.0, 0.8)), 1260 + 10 * math.sin(lt * 3), 1.2, t, open_=blink(t, 4), ang=-0.5)
    cam_move(lt, [(0, 520, 1020, 1.2), (2.6, 520, 1000, 1.32)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "#1 INFECTIOUS CAUSE", 90, C["yellow"], scale=pop(prog(lt, 0.25, 0.3)), rot=2),
                           safe_sticker(im, 500, "OF BLINDNESS", 90, C["white"], scale=pop(prog(lt, 0.6, 0.3)), rot=-2)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.15, _s1b)])


# ------------------------------------------------------------------ 2 Namibia beat it; Dec 2; WHO confirmed
MAP = (500, 1000, 520, 680)


def _s2a(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    cx, cy, w, h = MAP
    shadow(d, cx + 20, cy + h / 2 + 10, w * 0.8, 40, (226, 206, 176))
    draw_namibia(d, cx, cy, w, h)
    text_center(d, cx - 10, cy + 120, "NAMIBIA", 48, fill=(150, 90, 40))
    # germ gets a gentle push off the map, then poofs away
    gx = move(lt, 0.7, 0.9, cx + 20, cx + 330)
    u = prog(lt, 1.35, 0.7)
    draw_germ(d, gx, cy - 80 + 10 * math.sin(lt * 3), 1.9, t, fade=ease_in_out(prog(lt, 1.2, 0.5)), open_=blink(t, 4), ang=0.3 * prog(lt, 0.7, 0.9))
    draw_poof(d, cx + 330, cy - 80, u, 150, (240, 232, 250))
    cam_move(lt, [(0, 520, 1000, 1.05), (2.9, 540, 980, 1.15)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "NAMIBIA BEAT IT", 110, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.4, 0.3)), rot=-3))
    return img


def _s2b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    p = ease_out(prog(lt, 0.0, 0.6))
    y = 980 + 110 * (1 - p)
    d.rounded_rectangle([S(296), S(y - 250 + 16), S(776), S(y + 250 + 16)], radius=S(30), fill=INK)
    d.rounded_rectangle([S(280), S(y - 250), S(760), S(y + 250)], radius=S(30), fill=C["white"], outline=INK, width=int(S(8)))
    d.rectangle([S(280), S(y - 250), S(760), S(y - 120)], fill=(240, 90, 100), outline=INK, width=int(S(8)))
    for x in (380, 660):
        E(d, x, y - 255, 18, 30, (200, 200, 210), 5)
    text_center(d, 520, y - 185, "DECEMBER", 58, fill=C["white"])
    text_center(d, 520, y + 40, "2", 260)
    text_center(d, 520, y + 190, "2026", 48, fill=(140, 140, 160))
    cam_move(lt, [(0, 520, 1000, 1.3), (1.8, 520, 990, 1.42)])
    return img


def _s2c(t, lt):
    img = vgrad(SW, SH, (220, 240, 228), (250, 246, 232)).convert("RGBA"); d = ImageDraw.Draw(img)
    p = ease_out(prog(lt, 0.0, 0.6))
    y = 1000 + 100 * (1 - p)
    d.rounded_rectangle([S(206), S(y - 330 + 18), S(846), S(y + 330 + 18)], radius=S(24), fill=INK)
    d.rounded_rectangle([S(190), S(y - 330), S(830), S(y + 330)], radius=S(24), fill=(255, 252, 240), outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(220), S(y - 300), S(800), S(y + 300)], radius=S(16), outline=(210, 180, 110), width=int(S(5)))
    text_center(d, 510, y - 220, "TRACHOMA", 58, fill=(150, 90, 40))
    text_center(d, 510, y - 150, "ELIMINATED AS A PUBLIC", 34, fill=INK, path=FONT_XB)
    text_center(d, 510, y - 108, "HEALTH PROBLEM", 34, fill=INK, path=FONT_XB)
    for k in range(4):
        LN(d, [(290, y - 30 + k * 44), (730 - 60 * (k % 2), y - 30 + k * 44)], (210, 210, 222), 8)
    # rosette stamps down on "confirmed": anticipation lift, then landing squash + small shake
    st = 1.25
    sc = move(lt, st - 0.35, 0.55, 1.6, 1.0, antic=0.08)
    a = clamp((lt - (st - 0.35)) / 0.2)
    if a > 0:
        sq = squash(lt, st, 0.14)
        r = 120 * sc
        draw_badge(d, 600, y + 190 + 10 * sq, r * (1 + sq * 0.4), (60, 190, 120), t)
    shake(lt, st, amp=6)
    cam_move(lt, [(0, 510, 1010, 1.15), (5.0, 520, 1040, 1.28)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "WHO CONFIRMED", 104, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=2),
                           safe_sticker(im, 510, "NOT A PUBLIC HEALTH PROBLEM", 64, C["white"], scale=pop(prog(lt, 2.4, 0.3)), rot=-2)))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (2.85, _s2b), (4.55, _s2c)])


# ------------------------------------------------------------------ 3 35th country, 12th in the African region
def _s3a(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=11, n=30)
    draw_earth(d, 520, 1000, 230)
    n = int(1 + 34 * ease_in_out(prog(lt, 0.1, 1.0)))
    for i in range(35):
        a = -math.pi / 2 + i / 35 * 2 * math.pi + lt * 0.12
        x, y = 520 + math.cos(a) * 360, 1000 + math.sin(a) * 360
        if i < n:
            big = i == 34
            sc = pop(clamp((lt - 0.1 - i * 0.028) / 0.25)) if not big else pop(prog(lt, 1.05, 0.35))
            r = (34 if big else 16) * sc
            if r > 1:
                if big: glow(img, x, y, 60, (255, 190, 90), 130)
                E(d, x, y, r, r, C["orange"] if big else C["yellow"], 4)
    cam_move(lt, [(0, 520, 1000, 1.0), (3.2, 520, 1000, 1.1)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "35TH COUNTRY", 116, C["orange"], fg=C["white"], scale=pop(prog(lt, 1.0, 0.3)), rot=-3))
    return img


def _s3b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for i in range(12):
        x = 230 + (i % 4) * 190; y = 760 + (i // 4) * 210
        big = i == 11
        sc = pop(clamp((lt - 0.05 - i * 0.06) / 0.25)) if not big else pop(prog(lt, 0.8, 0.35))
        if sc > 0.05:
            if big: glow(img, x, y, 90, (255, 210, 120), 140)
            draw_badge(d, x, y, (78 if big else 60) * sc, C["orange"] if big else (60, 190, 120), t)
    cam_move(lt, [(0, 520, 980, 1.15), (2.8, 540, 1000, 1.25)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "12TH IN WHO'S", 104, C["yellow"], scale=pop(prog(lt, 0.15, 0.3)), rot=2),
                           safe_sticker(im, 500, "AFRICAN REGION", 84, C["white"], scale=pop(prog(lt, 0.45, 0.3)), rot=-2)))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.35, _s3b)])


# ------------------------------------------------------------------ 4 surveys since 2019 in Kunene + Zambezi
def worker(d, x, y, s, t, facing, body, phase_off=0.0, ticks=3):
    ph = t * 5 + phase_off
    draw_person(d, x, y, s, ph, facing, body=body, skin=(150, 100, 70), hair=(40, 28, 20), run=0.25, pants=(70, 80, 120))
    hx = x + facing * (0.05 + 0.3) * 100 * s; hy = y - (1.62 - 0.55) * 100 * s     # near hand (from draw_person's rig)
    draw_clipboard(d, hx + facing * 22 * s, hy - 26 * s + 4 * math.sin(ph), 0.55 * s, ticks)


def _s4a(t, lt):
    img = SAV.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=8, n=10, area=(0, 500, 1080, 1180), col=(255, 248, 225))
    for k, (x0, col) in enumerate(((140, (90, 170, 240)), (-60, (255, 140, 50)))):
        x = x0 + 70 * lt
        shadow(d, x, 1352, 120, 22, (206, 166, 108))
        worker(d, x, 1350, 1.9, t, 1, col, phase_off=k * 1.7, ticks=int(clamp(lt / 1.1, 0, 3)))
    fg_blur(img, "grass", 700, 1420, 420, 200, col=(170, 130, 70), seed=3)
    cam_move(lt, [(0, 420, 1150, 1.35), (3.6, 520, 1150, 1.45)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "SINCE 2019", 116, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s4b(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    cx, cy, w, h = MAP
    draw_namibia(d, cx, cy, w, h)
    for k, (name, t0) in enumerate((("KUNENE", 0.25), ("ZAMBEZI", 0.9))):
        x, y = region_xy(name, cx, cy, w, h)
        sc = pop(prog(lt, t0, 0.35))
        if sc > 0.05:
            rr = (46 + 8 * math.sin(lt * 4 + k)) * sc; E(d, x, y, rr, rr, (90, 210, 120), 0)
            E(d, x, y, 24 * sc, 24 * sc, (40, 160, 90), 5)
    camera(540, 960, 1.0)

    def labels(im, lt=lt):
        for k, (name, t0, lx, ly) in enumerate((("KUNENE", 0.25, 270, 560), ("ZAMBEZI", 0.9, 640, 520))):
            safe_sticker(im, ly, name, 60, C["white"], scale=pop(prog(lt, t0 + 0.1, 0.3)), rot=(-2, 2)[k], cx=lx, maxw=420)
    hud(labels)
    return img


def _s4c(t, lt):
    img = vgrad(SW, SH, (226, 244, 232), (250, 246, 232)).convert("RGBA"); d = ImageDraw.Draw(img)
    glow(img, 520, 980, 260, (200, 240, 210), 120)
    draw_clipboard(d, 520, 1000 + 8 * math.sin(lt * 2), 4.6, ticks=min(3, int(lt / 0.32)))
    cam_move(lt, [(0, 520, 990, 1.2), (1.6, 520, 990, 1.3)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "ALL CLEAR", 120, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.7, 0.3)), rot=-2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.7, _s4b), (5.7, _s4c)])


# ------------------------------------------------------------------ 5 SAFE
ROWS = [("S", "SURGERY", (240, 90, 100)), ("A", "ANTIBIOTICS", (255, 140, 50)),
        ("F", "FACE WASHING", (90, 170, 240)), ("E", "ENVIRONMENT", (60, 190, 120))]
ROW_T = [3.2, 3.95, 4.9, 5.85]          # each word, from the line's pacing


def _s5a(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    draw_twinkles(d, t, seed=12, n=24)
    draw_earth(d, 520, 1020, 280)
    for i in range(10):
        a = -math.pi / 2 + i / 10 * 2 * math.pi + lt * 0.25
        sc = pop(clamp((lt - 0.2 - i * 0.07) / 0.25))
        if sc > 0.05:
            draw_token(d, 520 + math.cos(a) * 400, 1000 + math.sin(a) * 400, 0.9 * sc, SKINS[i % 6], SHIRTS[i % 6])
    cam_move(lt, [(0, 520, 1010, 1.15), (3.0, 520, 1010, 1.05)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "WORLDWIDE PLAN", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=2))
    return img


def _s5b(t, lt):
    lt0 = lt + 2.75       # line time
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    for k, (letter, word, col) in enumerate(ROWS):
        y = 600 + k * 200
        land = 0.15 + k * 0.12
        yy = move(lt, land - 0.3, 0.45, y - 140, y, antic=0.05, over=True)
        if lt > land - 0.3:
            on = lt0 >= ROW_T[k]
            lift = 14 * math.sin(math.pi * prog(lt0, ROW_T[k], 0.5))
            draw_tile(d, 210, yy, 150, letter, col if on or lt0 < ROW_T[0] else tint(col, 1.35), lift)
            isc = pop(prog(lt0, ROW_T[k], 0.35))
            if isc > 0.05:
                ix = 390
                if k == 0: icon_cross(d, ix, y, 62 * isc)
                elif k == 1: icon_pill(d, ix, y, 105 * isc)
                elif k == 2: icon_wash(d, ix, y, 70 * isc, t)
                else: icon_tap(d, ix, y, 78 * isc, t)
                size = 52
                while text_w(word, size) > 360: size -= 2
                d2 = d
                tx = 480
                f = font(size)
                bb = d2.textbbox((0, 0), word, font=f)
                d2.text((S(tx) - bb[0], S(y) - (bb[3] - bb[1]) / 2 - bb[1]), word, font=f, fill=INK)
    pan = ease_in_out(prog(lt0, ROW_T[0] - 0.2, ROW_T[3] - ROW_T[0] + 0.6))
    camera(520, 820 + 360 * pan, 1.12 + 0.04 * math.sin(math.pi * pan))
    hud(lambda im, lt=lt: safe_sticker(im, 330, "THE SAFE PLAN", 104, C["yellow"], scale=pop(prog(lt, 0.25, 0.3)) * (1 - ease_in_out(prog(lt + 2.75, ROW_T[0] + 0.3, 0.4))), rot=-2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (2.75, _s5b)])


# ------------------------------------------------------------------ 6 donated antibiotic; numbers falling
def _s6a(t, lt):
    img = vgrad(SW, SH, (255, 240, 222), (250, 226, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    glow(img, 540, 1000, 240, (255, 236, 200), 120)
    bx = move(lt, 0.5, 1.2, 330, 700, antic=0.1)
    by = 1060 - 40 * math.sin(math.pi * prog(lt, 0.5, 1.2))
    draw_hand(d, 300 - 40 * ease_in_out(prog(lt, 1.2, 0.8)), 1090, 1.6, 1, skin=(240, 190, 150), sleeve=(255, 255, 255))
    reach = ease_out(prog(lt, 0.2, 0.9))
    draw_hand(d, 1180 - 400 * reach, 1090, 1.6, -1, skin=(150, 100, 70), sleeve=(90, 170, 240))
    draw_bottle(d, bx, by, 2.0)
    cam_move(lt, [(0, 520, 1000, 1.4), (3.8, 560, 990, 1.55)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "DONATED ANTIBIOTIC", 92, C["white"], scale=pop(prog(lt, 0.8, 0.3)), rot=-2))
    return img


def _s6b(t, lt):
    img = DARK.copy(); d = ImageDraw.Draw(img)
    LN(d, [(170, 700), (170, 1300), (900, 1300)], (150, 150, 190), 8)
    p = ease_in_out(prog(lt, 0.1, 1.6))
    pts = []
    for i in range(41):
        u = i / 40 * p
        pts.append((190 + 690 * u, 760 + 480 * (1 - (1 - u) ** 2.2) + 14 * math.sin(u * 9)))
    if len(pts) > 1:
        LN(d, pts, (90, 210, 120), 14)
        E(d, pts[-1][0], pts[-1][1], 18, 18, (90, 210, 120), 5)
    cam_move(lt, [(0, 540, 1000, 1.1), (2.3, 560, 1040, 1.2)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "FALLING FAST", 116, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.9, _s6b)])


# ------------------------------------------------------------------ 7 2002: 1.5 billion -> March 2026: 92 million
def _s7a(t, lt):
    img = LAV.copy(); d = ImageDraw.Draw(img)
    crowd(d, t, 0.0, cols=10, rows=10, step=78, s=0.62, cx=540, cy=980)
    cam_move(lt, [(0, 540, 1000, 1.05), (6.0, 540, 1000, 1.12)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "2002", 120, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2),
                           safe_sticker(im, 500, "1.5 BILLION AT RISK", 80, C["orange"], fg=C["white"], scale=pop(prog(lt, 1.5, 0.3)), rot=2)))
    return img


KEEP100 = {12, 37, 44, 58, 71, 86}


def _s7b(t, lt):
    img = vgrad(SW, SH, (246, 244, 236), (226, 244, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    crowd(d, t, ease_in_out(prog(lt, 0.2, 2.0)), keep=KEEP100, cols=10, rows=10, step=78, s=0.62, cx=540, cy=980)
    cam_move(lt, [(0, 540, 1000, 1.12), (3.9, 540, 1000, 1.05)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "MARCH 2026", 110, C["white"], scale=pop(prog(lt, 0.1, 0.3)), rot=-2),
                           safe_sticker(im, 500, "92 MILLION", 110, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 2.05, 0.3)), rot=2)))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (6.25, _s7b)])


# ------------------------------------------------------------------ 8 Namibia's first NTD eliminated
def _s8a(t, lt):
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 500, 1000, lt, (255, 236, 200), n=16, speed=0.2)
    cx, cy, w, h = MAP
    draw_namibia(d, cx, cy, w, h)
    st = 0.75
    sc = move(lt, st - 0.35, 0.55, 1.7, 1.0, antic=0.08)
    if lt > st - 0.35:
        sq = squash(lt, st, 0.14)
        draw_badge(d, cx + 30, cy + 40 + 10 * sq, 150 * sc * (1 + 0.4 * sq), C["orange"], t)
    shake(lt, st, amp=6)
    cam_move(lt, [(0, 520, 1000, 1.08), (2.4, 520, 1010, 1.18)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "A FIRST FOR NAMIBIA", 92, C["yellow"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2),))
    return img


def _s8b(t, lt):
    img = SAV.copy(); d = ImageDraw.Draw(img)
    for k, (x, col, sk) in enumerate(((300, (255, 140, 50), (150, 100, 70)), (540, (90, 170, 240), (110, 74, 52)), (780, (60, 190, 120), (198, 140, 100)))):
        jump = max(0.0, math.sin(lt * 5 + k * 1.3)) * 30
        shadow(d, x, 1352, 110, 20, (206, 166, 108))
        draw_person(d, x, 1350 - jump, 1.6, 0, 1 if k < 2 else -1, body=col, skin=sk, hair=(40, 28, 20), arms_up=0.6 + 0.4 * math.sin(lt * 5 + k))
    draw_confetti(d, lt, 0.0, n=50, seed=8)
    cam_move(lt, [(0, 540, 1150, 1.3), (2.2, 540, 1180, 1.22)])
    hud(lambda im, lt=lt: safe_sticker(im, 330, "FIRST NTD ELIMINATED", 88, (90, 210, 120), fg=C["white"], scale=pop(prog(lt, 0.15, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (2.35, _s8b)])


# ------------------------------------------------------------------ 9 follow: mirrors the hook, crowd now safe, germ gone
def s9(t, lt):
    img = vgrad(SW, SH, (246, 244, 236), (226, 244, 230)).convert("RGBA"); d = ImageDraw.Draw(img)
    crowd(d, t, 1.0)
    gx, gy = 540, 1290
    glow(img, gx, gy, 190, (255, 236, 190), 130)
    draw_eye_icon(d, gx, gy + 10 * math.sin(lt * 2.6), 210, open_=blink(t, 3), bright=1.0, look=(0.3 * math.sin(lt * 1.2), 0))
    cam_move(lt, [(0, 540, 1040, 1.12), (3.0, 540, 1050, 1.18)])
    hud(lambda im, lt=lt: (safe_sticker(im, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, -0.2, 0.3)), rot=-3),
                           safe_sticker(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep022/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[1] + 0.7, "pop"), (st[2] + 1.45, "sparkle"), (st[2] + 4.55 + 1.3, "pop"),
           (st[3] + 1.1, "pop"), (st[3] + 3.35 + 0.85, "pop"), (st[4] + 3.7 + 0.35, "pop"), (st[5] + 3.2, "pop"),
           (st[6] + 0.85, "pop"), (st[6] + 4.25, "pop"), (st[7] + 0.4, "pop"), (st[7] + 6.25 + 2.1, "sparkle"),
           (st[8] + 0.8, "pop")]
    run2("ep022", "namibia_eliminates_trachoma", LINES, SCENES, sfx=SFX, seed=22)
