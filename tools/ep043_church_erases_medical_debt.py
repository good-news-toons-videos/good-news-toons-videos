"""Episode 043: Ashland United Methodist Church (Columbia, SC) and Undue Medical Debt: $25,000 goal -> $2.5M of medical debt forgiven.
Sources: Cola Daily (Dec 18, 2026), WLTX News 19 via Yahoo News (Nov 19, 2026). Refs: refs/episodes/ep043.md"""
from cast_debt import *
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, glow, motes, rnd, beats, shadow
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep043.txt").read().strip().split("\n")
Q = cues("ep043", LINES)
GR_ = (132, 184, 104)
P1 = dict(body=(255, 138, 61), style="short", hair=(70, 48, 38), skin=(160, 108, 78)); P2 = dict(body=(90, 170, 240), style="long", hair=(96, 60, 40)); P3 = dict(body=(61, 180, 110), style="curly", hair=(44, 34, 34), skin=(132, 88, 64), pants=(90, 70, 110)); P4 = dict(body=(236, 110, 150), style="bun", hair=(206, 206, 214)); P5 = dict(body=(250, 210, 90), style="bald", skin=(232, 184, 146), pants=(110, 90, 80))


def eraser_scene(t, lt, gone, expr, burst=None):
    img, d = plain((224, 244, 236), (186, 226, 208), (208, 236, 224), t); d.rectangle([0, S(1370), SW, SH], fill=(150, 204, 176)); LN(d, [(0, 1370), (1080, 1370)], INK, 7)
    draw_bill(img, 700, 1010, 440, "$100", gone, rot=-3 + 1.2 * math.sin(t * 2)); d = ImageDraw.Draw(img); rub = math.sin(t * 13) if 0.02 < gone < 0.98 else 0
    ex = 560 + 360 * gone; ey = 1010 + 120 * rub
    if gone < 0.98:
        for i in range(8):
            q = (t * 1.5 + rnd(7, i)) % 1; r = 9 * math.sin(math.pi * q)
            if r > 1 and gone > 0.02: E(d, ex - 20 + 60 * (rnd(8, i) - .5), ey + 60 + 170 * q, r, r * 0.7, (255, 170, 190), 3)
        bx = 410 + 230 * gone; draw_dollar(d, bx, 1200 - 5 * abs(math.sin(t * 6.5)), 1.35, t, blink(t, 1), expr, (0.7, -0.3), hands=((-1.3, -0.2 + 0.1 * rub), ((ex - bx) / 135, (1200 - ey) / 135))); draw_eraser(d, ex, ey, 1.25, 0.25 * rub)
    return img, d


def s0(t, lt):
    g = 0.12 + 0.88 * ease_in_out(prog(lt, 0.0, 3.6)); img, d = eraser_scene(t, lt, min(0.97, g), "happy")
    cam_move(lt, [(0, 550, 1050, 1.12), (4, 560, 1050, 1.22)]); tag(lt, 350, "$1 ERASES $100?", 118, YEL, at=-0.3, rot=-3); return img


def _s1a(t, lt):
    img = town_bg().copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); draw_tree_(d, 170, 1290, 250, t); draw_tree_(d, 940, 1290, 290, t); E(d, 560, 1300, 440, 34, GR_, 0); draw_church(d, 560, 1300, 1.42, t)
    for i, (x, p, f) in enumerate(((330, P1, 1), (450, P2, 1), (700, P3, -1), (820, P4, -1))): folk(d, x, 1400, 0.92, f, t + i, walk=0, open_=blink(t, 3 + i), hands=((-0.5, 2.2 + 0.12 * math.sin(lt * 9 + i)), REST[1]) if i in (1, 2) else REST, **p)
    cam_move(lt, [(0, 555, 1000, 1.02), (3, 555, 1040, 1.16)]); tag(lt, 340, "COLUMBIA, SOUTH CAROLINA", 78, WHITE, at=Q(1, "Columbia") - 0.1); return img


def draw_tree_(d, x, b, h, t): LN(d, [(x, b), (x, b - h * 0.5)], INK, 34); LN(d, [(x, b), (x, b - h * 0.5)], (150, 108, 76), 22); sw = 5 * math.sin(t * 1.2 + x); merged(d, [EL(x + sw, b - h * 0.78, h * 0.34, h * 0.3, (104, 176, 106)), EL(x - h * 0.2 + sw, b - h * 0.6, h * 0.24, h * 0.2, (104, 176, 106)), EL(x + h * 0.2 + sw, b - h * 0.6, h * 0.24, h * 0.2, (104, 176, 106))], 6)


def _s1b(t, lt):   # neighbours' homes: the bill over each roof is wiped away
    img = town_bg().copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); tw = Q(1, "wiping") - Q(1, "People")
    H = [(270, 1130, 1.25, (255, 214, 150), (110, 150, 210)), (560, 1090, 1.15, (214, 232, 250), (220, 110, 100)), (850, 1130, 1.25, (226, 214, 246), (90, 170, 130))]
    for i, (x, y, s, c, r) in enumerate(H): draw_home(d, x, y, s, c, r)
    for i, (x, y, s, c, r) in enumerate(H):
        g = prog(lt, tw - 0.1 + 0.45 * i, 0.6); yb = y - 330 * (s / 1.25) - 8 * math.sin(t * 2.4 + i); sc = 1 - ease_in_out(prog(lt, tw + 0.55 + 0.45 * i, 0.3))
        draw_bill(img, x, yb, 170, "$$$", g, rot=4 * math.sin(t * 1.8 + i), scale=sc); d = ImageDraw.Draw(img)
        k = pop(prog(lt, tw + 0.75 + 0.45 * i, 0.35))
        if k > 0.03: draw_heart(d, x, yb, 58 * k)
    for i, (x, p, f) in enumerate(((330, P1, 1), (560, P5, 1), (790, P4, -1))): folk(d, x, 1390, 1.15, f, t + i, open_=blink(t, 9 + i), expr="joy" if lt > tw + 0.9 + 0.3 * i else "happy", hands=CHEER if lt > tw + 0.9 + 0.3 * i else REST, look=(0.2, -0.6), **p)
    cam_move(lt, [(0, 555, 1050, 1.05), (4.4, 555, 1050, 1.13)]); tag(lt, 340, "NEIGHBORS HELPING", 104, YEL, at=0.3, rot=2); return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "People"), _s1b)])


def _s2a(t, lt):
    img, d = plain((250, 230, 232), (242, 204, 210), (247, 219, 223), t); d.rectangle([0, S(1390), SW, SH], fill=(214, 160, 170)); LN(d, [(0, 1390), (1080, 1390)], INK, 7)
    for i in range(9):
        t0 = 0.05 + 0.24 * i - (0.6 if i < 2 else 0); q = prog(lt, t0, 0.4); y = 1230 - i * 26
        if q > 0: draw_bill(img, 560 + 60 * (rnd(11, i) - .5), y - 900 * (1 - q * q), 280, ["$840", "$1,200", "$375", "$2,900", "$610", "$150", "$4,100", "$990", "$520"][i], rot=(rnd(12, i) - .5) * 22)
    cam_move(lt, [(0, 560, 1080, 1.2), (3, 560, 1060, 1.32)]); tag(lt, 350, "UNPAID MEDICAL BILLS", 92, WHITE, at=Q(2, "Unpaid") + 0.05); return img


def _s2b(t, lt):
    img, d = plain((255, 240, 214), (248, 220, 180), (252, 230, 198), t); d.rectangle([0, S(1370), SW, SH], fill=(214, 172, 124)); LN(d, [(0, 1370), (1080, 1370)], INK, 7); b = 5 * math.sin(lt * 3)
    for i in range(3):   # bundles on a pallet
        for j in range(6): yy = 1300 - j * 34; d.rounded_rectangle([S(330 + i * 160 - 74), S(yy - 32), S(330 + i * 160 + 74), S(yy)], radius=S(5), fill=tint(PAPER, 1 - 0.05 * (j % 2)), outline=INK, width=int(S(4)))
        LN(d, [(330 + i * 160, 1098), (330 + i * 160, 1300)], RED, 18); E(d, 330 + i * 160, 1096, 22, 14, RED, 5)
    d.rounded_rectangle([S(230), S(1302), S(750), S(1366)], radius=S(8), fill=(190, 136, 86), outline=INK, width=int(S(7)))
    k = pop(prog(lt, 0.35, 0.4))
    if k > 0.03:   # price tag: 1 cent on the dollar
        lay = Image.new("RGBA", (int(S(420)), int(S(300))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); poly(ld, [(20, 150), (110, 30), (400, 30), (400, 270), (110, 270)], (255, 214, 90), 9); E(ld, 92, 150, 20, 20, (255, 240, 214), 7); text_center(ld, 255, 112, "1¢", 124); text_center(ld, 255, 214, "PER $1 OR LESS", 33); paste_scaled(img, lay, 720, 900, k, rot=5 * math.sin(t * 2.2))
    d = ImageDraw.Draw(img); cam_move(lt, [(0, 560, 1080, 1.12), (4, 570, 1080, 1.25)]); tag(lt, 350, "SOLD IN BULK", 118, PINK, at=0.05, rot=2); return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (Q(2, "get sold"), _s2b)])


def _s3a(t, lt):
    img, d = plain((222, 238, 255), (188, 216, 246), (208, 228, 250), t); d.rectangle([0, S(1380), SW, SH], fill=(150, 184, 222)); LN(d, [(0, 1380), (1080, 1380)], INK, 7); x = -120 + 560 * ease_out(prog(lt, -0.35, 1.7)); w = 1 - prog(lt, 1.0, 0.3)
    n, f = folk(d, x - 90, 1380, 1.95, 1, t, walk=w, phase=lt * 8, hands=((0.95, 1.12), (0.98, 1.12)), open_=blink(t, 21), body=(61, 180, 130), style="bun", hair=(84, 54, 42), skin=(214, 160, 122)); cx = x + 300   # cart
    for i in range(6): draw_bill(img, cx - 84 + (i % 3) * 84, 1130 - (i // 3) * 52 - 5 * abs(math.sin(lt * 8 + i)) * w, 124, "$$$", rot=(rnd(23, i) - .5) * 26)
    d = ImageDraw.Draw(img); LN(d, [(f[0], f[1]), (cx - 170, 1170), (cx - 140, 1300)], INK, 17); LN(d, [(f[0], f[1]), (cx - 170, 1170), (cx - 140, 1300)], (120, 130, 150), 9); poly(d, [(cx - 176, 1160), (cx + 180, 1160), (cx + 146, 1316), (cx - 140, 1316)], (250, 206, 90), 7); text_center(d, cx + 2, 1238, "DEBT", 70)
    for wx in (-100, 104): E(d, cx + wx, 1346, 34, 34, (70, 76, 100), 6); a = x * 0.03; LN(d, [(cx + wx - 22 * math.cos(a), 1346 - 22 * math.sin(a)), (cx + wx + 22 * math.cos(a), 1346 + 22 * math.sin(a))], (190, 196, 214), 6)
    E(d, n[0], n[1], 21, 21, (214, 160, 122), 6); cam_move(lt, [(0, 550, 1080, 1.12), (3.2, 555, 1090, 1.22)]); tag(lt, 350, "UNDUE MEDICAL DEBT", 96, WHITE, at=Q(3, "Undue") - 0.1); tag(lt, 500, "NONPROFIT", 66, YEL, at=Q(3, "buys"), rot=2); return img


def _s3b(t, lt):
    img, d = plain((222, 238, 255), (188, 216, 246), (208, 228, 250), t + 3); u = ease_in_out(prog(lt, 0.7, 0.5)); sh = 26 * math.sin(lt * 15) * (1 - prog(lt, 0.0, 0.8)) * 0
    x = 560; merged(d, [PG(spline([(x - 60, 850), (x - 200, 1110), (x - 170, 1270), (x, 1310), (x + 170, 1270), (x + 200, 1110), (x + 60, 850)], 6, True), (120, 190, 130)), PG([(x - 90, 770), (x - 30, 850), (x + 30, 850), (x + 90, 770), (x + 30, 800), (x, 770), (x - 30, 800)], (120, 190, 130))], 9); LN(d, [(x - 66, 856), (x + 66, 856)], (230, 190, 100), 24); text_center(d, x, 1080, "$", 210, fill=PAPER)
    r = 300
    if lt > 0.35:
        a = prog(lt, 0.35, 0.4); d.arc([S(x - r), S(1040 - r), S(x + r), S(1040 + r)], -90, -90 + 360 * a, fill=RED, width=int(S(36)))
        if a >= 1: b = prog(lt, 0.75, 0.2); LN(d, [(x - 205, 835), (x - 205 + 410 * b, 835 + 410 * b)], RED, 36)
    cam_move(lt, [(0, 560, 1020, 1.05), (2, 560, 1030, 1.14)]); tag(lt, 350, "NO COLLECTING!", 116, PINK, at=0.4); return img


def _s3c(t, lt):
    img, d = plain((222, 246, 230), (180, 226, 196), (204, 238, 214), t); hit = 0.45; z = 1.9 - 0.9 * ease_in(prog(lt, hit - 0.25, 0.25)); draw_bill(img, 560, 1010, 480, "$2,900", rot=-2, stamp=z if lt > hit - 0.25 else 0); craft.shake(lt, hit, 9); d = ImageDraw.Draw(img); burst_confetti(d, lt, hit, 560, 1000); cam_move(lt, [(0, 560, 1000, 1.05), (2, 560, 1010, 1.18)]); tag(lt, 340, "DEBT CANCELED", 116, GREEN, at=hit + 0.1, rot=2); return img


def ease_in(u): return u * u


def s3(t, lt): return beats(t, lt, [(0, _s3a), (Q(3, "But it"), _s3b), (Q(3, "It cancels"), _s3c)])


def s4(t, lt):
    img, d = plain((255, 246, 220), (250, 228, 180), (254, 238, 202), t); ta = Q(4, "erase") - 0.15; n = 0
    for i in range(100):
        c, r = i % 10, i // 10; g = prog(lt, ta + 0.013 * (c + r * 5 + 4 * rnd(41, i)), 0.3); s = 1 - ease_in_out(g); n += g >= 0.5; x, y = 268 + c * 65, 640 + r * 71 
        if s > 0.03: w, h = 25 * s, 30 * s; d.rounded_rectangle([S(x - w), S(y - h), S(x + w), S(y + h)], radius=S(6 * s), fill=PAPER, outline=INK, width=int(S(3.4))); d.rectangle([S(x - w * 0.7), S(y - h * 0.72), S(x + w * 0.7), S(y - h * 0.36)], fill=RED); 
        if s > 0.6: text_center(d, x, y + h * 0.28, "$1", 27 * s)
    u = craft.move(lt, 0.1, 0.55, 0, 1, 0.1); k = ease_in_out(prog(lt, ta + 0.3, 1.0)); draw_dollar(d, 560, 1560 - 500 * u - 60 * k, 1.0 + 0.75 * k, t, blink(t, 42), "joy" if lt > ta + 0.8 else "happy", hands=((-1.25, 0.75), (1.25, 0.75)) if lt > ta else None)
    if k > 0.8: sparkles(d, t, 560, 1000, 300, 8)
    cam_move(lt, [(0, 555, 990, 1.02), (5, 558, 990, 1.12)])
    tag(lt, 350, "$1 GIVEN", 124, WHITE, at=0.2, until=ta) if lt < ta else tag(lt, 350, f"${max(1, n)} ERASED" if lt < ta + 1.35 else "~$100 ERASED", 118, GREEN, at=ta - 0.2, rot=2, after=ta); return img


def _s5a(t, lt):
    img = vgrad(SW, SH, (250, 226, 190), (240, 202, 158)).convert("RGBA"); d = ImageDraw.Draw(img); d.rectangle([0, S(1190), SW, SH], fill=(206, 156, 112)); LN(d, [(0, 1190), (1080, 1190)], INK, 7)
    for x in (250, 860): d.pieslice([S(x - 90), S(560), S(x + 90), S(740)], 180, 360, fill=(170, 216, 240), outline=INK, width=int(S(7))); d.rectangle([S(x - 90), S(648), S(x + 90), S(900)], fill=(170, 216, 240), outline=INK, width=int(S(7))); LN(d, [(x, 562), (x, 898)], INK, 5)
    for i, (x, p, f) in enumerate(((250, P5, 1), (420, P2, 1), (690, P3, -1), (860, P4, -1))): up = max(0, math.sin(lt * 3 - i * 0.9)); folk(d, x, 1330, 1.4, f, t + i, open_=blink(t, 51 + i), expr="joy" if up > 0.6 else "happy", hands=((0.4, 1.35 + 0.8 * ease_in_out(clamp(up * 1.6))), REST[1]), **p)
    d.rounded_rectangle([S(190), S(1210), S(920), S(1262)], radius=S(14), fill=(170, 116, 78), outline=INK, width=int(S(7))); d.rectangle([S(230), S(1262), S(880), S(1400)], fill=(150, 100, 68), outline=INK, width=int(S(7)))
    cam_move(lt, [(0, 555, 1010, 1.05), (4, 555, 1050, 1.2)]); tag(lt, 350, "ONE SUNDAY SCHOOL CLASS", 80, WHITE, at=Q(5, "one Sunday") - 0.1); return img


def jar(d, x, base, s, fill, t):
    k = 100 * s; lv = base - 0.12 * k - 2.2 * k * fill
    if fill > 0.01: d.rounded_rectangle([S(x - 1.02 * k), S(lv), S(x + 1.02 * k), S(base - 0.08 * k)], radius=S(0.2 * k), fill=(255, 206, 72))
    for i in range(int(46 * fill)): yy = base - 0.25 * k - (i // 7) * 0.34 * k; xx = x - 0.84 * k + (i % 7) * 0.28 * k + (i // 7 % 2) * 0.07 * k; E(d, xx, yy, 0.17 * k, 0.12 * k, tint(GOLD, 0.92 + 0.12 * rnd(55, i)), 3)
    d.rounded_rectangle([S(x - 1.1 * k), S(base - 2.6 * k), S(x + 1.1 * k), S(base)], radius=S(0.3 * k), outline=INK, width=int(S(9))); d.rounded_rectangle([S(x - 0.9 * k), S(base - 2.86 * k), S(x + 0.9 * k), S(base - 2.56 * k)], radius=S(0.1 * k), fill=(220, 232, 242), outline=INK, width=int(S(8))); LN(d, [(x - 0.85 * k, base - 2.2 * k), (x - 0.85 * k, base - 0.8 * k)], WHITE, 11)


def _s5b(t, lt):
    img, d = plain((224, 244, 236), (186, 226, 208), (208, 236, 224), t); d.rectangle([0, S(1380), SW, SH], fill=(150, 204, 176)); LN(d, [(0, 1380), (1080, 1380)], INK, 7); f = 0.08 + 0.86 * ease_in_out(prog(lt, 0.1, 1.5)); tm = Q(5, "enough") - Q(5, "They pledged"); m = ease_in_out(prog(lt, tm - 0.1, 0.5)); jx = 560 - 220 * m
    for i in range(10):
        q = prog(lt, 0.05 + 0.14 * i, 0.5)
        if 0 < q < 1: E(d, jx + 60 * (rnd(56, i) - .5) * 2, 560 + 640 * q * q, 26, 26, GOLD, 5)
    jar(d, jx, 1378, 1.85 - 0.45 * m, f, t)
    if m > 0:
        for i in range(12): draw_bill(img, 760 + (i % 2) * 12 + 500 * (1 - m), 1290 - i * 32, 210, "$$$", rot=(rnd(57, i) - .5) * 12) if i < 11 else None
        d = ImageDraw.Draw(img); g = pop(prog(lt, tm + 0.35, 0.35)); 
        if g > 0.03: LN(d, [(515, 1150), (515 + 70 * g, 1150)], INK, 26); poly(d, [(515 + 70 * g, 1108), (515 + 70 * g + 52, 1150), (515 + 70 * g, 1192)], INK, 0)
    cam_move(lt, [(0, 560, 1080, 1.14), (tm, 560, 1080, 1.12), (6, 560, 1070, 1.2)])
    tag(lt, 350, "$10,000 PLEDGED", 106, YEL, at=0.3, until=tm) if lt < tm else tag(lt, 350, "= ~$1 MILLION FORGIVEN", 80, GREEN, at=tm + 0.2, rot=2, after=tm); return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (Q(5, "They pledged"), _s5b)])


def s6(t, lt):
    img = town_bg().copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); draw_church(d, 760, 1240, 0.92, t); tc = Q(6, "clear") - 0.1
    yy = draw_goal(d, 390, 1330, 500, 0.1 + 0.42 * ease_in_out(prog(lt, 0.2, 2.6)), t=t); g = ease_out(prog(lt, Q(6, "25,000") - 0.2, 0.4))
    if g > 0: LN(d, [(320, yy(25 / 30)), (320 + 180 * g, yy(25 / 30))], (38, 160, 86), 14); poly(d, [(320 + 180 * g, yy(25 / 30) - 60), (320 + 180 * g + 100, yy(25 / 30) - 32), (320 + 180 * g, yy(25 / 30) - 4)], (61, 190, 110), 6)
    folk(d, 640, 1395, 1.25, -1, t, hands=(REST[0], (0.85, 1.95)), open_=blink(t, 60), look=(0.6, -0.6), **P2); folk(d, 830, 1395, 1.25, -1, t + 1, open_=blink(t, 61), look=(0.6, -0.6), **P1)
    cam_move(lt, [(0, 555, 1040, 1.08), (5.5, 550, 1050, 1.18)])
    tag(lt, 340, "GOAL: $25,000", 116, WHITE, at=Q(6, "25,000") - 0.1); tag(lt, 490, "= $2.5 MILLION CLEARED", 74, GREEN, at=tc + 0.3, rot=2); return img


def s7(t, lt):
    tm = Q(7, "By mid"); tp = Q(7, "flew")
    def a(t, lt):
        img = town_bg().copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); f = 0.55 + 0.32 * craft.back_out(prog(lt, tp - 0.5, 0.8), 1.2) + 0.09 * ease_in_out(prog(lt, tm - 0.3, 1.6)); yy = draw_goal(d, 450, 1330, 620, f, t=t); LN(d, [(380, yy(25 / 30)), (560, yy(25 / 30))], (38, 160, 86), 14); poly(d, [(560, yy(25 / 30) - 60), (660, yy(25 / 30) - 32), (560, yy(25 / 30) - 4)], (61, 190, 110), 6)
        for i, (x, p, f_) in enumerate(((690, P1, -1), (820, P3, -1), (292, P4, 1))): j = max(0, math.sin(lt * 7 + i)) * 40 * (lt > tp); E(d, x, 1396, 70, 12, GR_, 0); folk(d, x, 1395 - j, 1.15, f_, t + i, open_=blink(t, 70 + i), hands=CHEER if lt > tp else REST, expr="joy" if lt > tp else "happy", **p)
        burst_confetti(d, lt, tp + 0.1, 450, 800, 56); cam_move(lt, [(0, 550, 1040, 1.1), (tp, 545, 1030, 1.2), (4, 550, 1030, 1.12)]); tag(lt, 340, "GOAL SMASHED!", 124, YEL, at=tp + 0.1, rot=-3) if lt > tp - 0.05 else tag(lt, 340, "JUST OVER A MONTH...", 90, WHITE, at=0.15, until=tp - 0.05); return img
    def b(t, lt):
        img, d = plain((255, 236, 200), (252, 208, 140), (255, 224, 172), t); v = 25000 + 4800 * ease_out(prog(lt, 0.2, 1.8)); d.rectangle([0, S(1390), SW, SH], fill=(224, 164, 96)); LN(d, [(0, 1390), (1080, 1390)], INK, 7)
        d.rounded_rectangle([S(200), S(700), S(920), S(960)], radius=S(40), fill=PAPER, outline=INK, width=int(S(10))); text_center(d, 560, 830, "~$30,000" if v > 29700 else f"${int(v // 100 * 100):,}", 118, fill=(38, 160, 86))
        for i in range(5): j = 34 * max(0, math.sin(t * 6 + i * 1.3)); draw_dollar(d, 345 + i * 132, 1290 - j, 0.56, t + i, blink(t, 75 + i), "joy", hands=((-1.2, 0.8), (1.2, 0.8)))
        cam_move(lt, [(0, 560, 1040, 1.05), (4, 560, 1030, 1.15)]); tag(lt, 350, "BY MID-DECEMBER", 104, WHITE, at=0.15, rot=2); return img
    return beats(t, lt, [(0, a), (tm, b)])


def _s8a(t, lt):
    img = town_bg().copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); draw_home(d, 800, 1180, 2.1); shadow(d, 420, 1392, 200, 24, GR_); u = ease_in_out(prog(lt, 0.1, 1.15)); mx, my = 420 - 0.75 * 185, 1390 - 1.95 * 185
    # the letter flies out of the blue and into the box
    lx, ly = 110 + (mx + 20 - 110) * u, 560 + (my - 560) * u * u; 
    dq = lambda a: (lx + a * 0, ly)
    draw_mailbox(d, 420, 1390, 1.85, flag=ease_out(prog(lt, 1.3, 0.35)))
    draw_envelope(d, lx + (mx + 6 - mx - 20) * u, ly + (14 * math.sin(lt * 9)) * (1 - u) + 14 * u, 170 - 74 * u)   # lands in the open box
    cam_move(lt, [(0, 540, 1050, 1.08), (3, 500, 1080, 1.25)]); tag(lt, 350, "MAIL DAY!", 108, WHITE, at=1.3); return img


def _s8b(t, lt):
    img, d = plain((255, 240, 224), (250, 216, 190), (253, 230, 208), t); d.rectangle([0, S(1390), SW, SH], fill=(222, 170, 136)); LN(d, [(0, 1390), (1080, 1390)], INK, 7); tg = Q(8, "their debt") - Q(8, "People")
    ex, op = face_at(lt, [(0, "happy"), (0.8, "wow"), (tg + 0.2, "joy")], t, 80); up = lt > tg + 0.2; h = ease_in_out(prog(lt, tg + 0.1, 0.35))
    folk(d, 330, 1390, 2.05, 1, t, hands=((0.7 - 1.2 * h, 1.45 + 0.7 * h), (0.75 - 0.15 * h, 1.3 + 0.85 * h)), expr=ex, open_=op, look=(0.7, 0.1), **P3)
    letter(img, 730, 1010, 420, ease_out(prog(lt, 0.5, 0.8)), pop(prog(lt, 0.0, 0.4)), rot=3 * math.sin(t * 1.8)); d = ImageDraw.Draw(img); burst_confetti(d, lt, tg + 0.25, 560, 1050)
    for i in range(4):
        q = prog(lt, tg + 0.3 + 0.25 * i, 1.6)
        if 0 < q < 1: draw_heart(d, 400 + 90 * i, 900 - 260 * q, 34 * math.sin(math.pi * q))
    cam_move(lt, [(0, 555, 1060, 1.08), (tg, 570, 1060, 1.2), (6, 570, 1060, 1.26)]); tag(lt, 350, "OUT OF THE BLUE!", 108, (90, 170, 255), at=Q(8, "out of") - Q(8, "People"), fg=WHITE, rot=2, until=tg) if lt < tg else tag(lt, 350, "DEBT: GONE", 128, GREEN, at=tg + 0.1, rot=-2, after=tg); return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "People"), _s8b)])


def s9(t, lt):   # mirrors the hook: the bill is blank now
    img, d = plain((224, 244, 236), (186, 226, 208), (208, 236, 224), t); d.rectangle([0, S(1370), SW, SH], fill=(150, 204, 176)); LN(d, [(0, 1370), (1080, 1370)], INK, 7)
    draw_bill(img, 700, 1010, 440, "$100", 1.0, rot=-3 + 1.2 * math.sin(t * 2)); d = ImageDraw.Draw(img); k = pop(prog(lt, 0.0, 0.4)); draw_heart(d, 700, 1010, 110 * k * (1 + 0.04 * math.sin(t * 5)))
    draw_dollar(d, 415, 1200 - 30 * abs(math.sin(t * 5)) * (1 - prog(lt, 1.8, 0.4)), 1.35, t, blink(t, 1), "joy" if lt < 1.6 else "happy", hands=((-1.2, 0.85), (1.2, 0.85)))
    cam_move(lt, [(0, 560, 1050, 1.22), (2.7, 550, 1050, 1.12)]); follow_tags(lt); return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.5, mids=[(4, [(0.0, "point", "excited"), (2.8, "cheer", "excited")], {}), (7, [(0.0, "rest", "thinking"), (1.7, "cheer", "excited"), (4.4, "point", "happy")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.2, "pop"), (a[1] + Q(1, "Columbia"), "pop"), (a[1] + Q(1, "wiping") + 0.8, "sparkle"), (a[2] + .5, "tick"), (a[2] + Q(2, "get sold") + .4, "pop"), (a[3] + Q(3, "Undue"), "pop"), (a[3] + Q(3, "But it") + .5, "tick"),
           (a[3] + Q(3, "It cancels") + .5, "sparkle"), (a[4] + .3, "pop"), (a[4] + Q(4, "erase") + .7, "sparkle"), (a[5] + Q(5, "They pledged") + .3, "tick"), (a[5] + Q(5, "enough") + .4, "pop"), (a[6] + Q(6, "25,000"), "pop"),
           (a[7] + Q(7, "flew") + .1, "sparkle"), (a[8] + 1.3, "pop"), (a[8] + Q(8, "their debt") + .2, "sparkle"), (a[9] + .2, "pop")]
    run2("ep043", "church_erases_medical_debt", LINES, SCENES, sfx=SFX, seed=43, mascot=MASCOT)
