"""Episode 042: a master's student studying bison grazing finds bees never recorded in Manitoba (Lasioglossum ascheri, Hylaeus sparsus).
STORE PROMO episode. Sources: Global News (Dec 16, 2026), The Cool Down via Yahoo News (Dec 21, 2026), CTV News Winnipeg (Dec 15, 2026).
Refs: refs/episodes/ep042.md"""
from cast_bison import *
from toon2 import promo_card_scene, draw_microscope
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, glow, motes, rnd, beats, shadow
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep042.txt").read().strip().split("\n")
Q = cues("ep042", LINES)
SH = (180, 164, 82)
STUDENT = dict(body=(90, 150, 220), pants=(96, 86, 74), style="short", hair=(120, 78, 48), hat=(214, 186, 120))
PROF = dict(outfit="coat", body=(120, 180, 140), pants=(70, 74, 96), style="beard", hair=(110, 84, 66))


def prairie(t, kind="day"):
    img = prairie_bg(kind).copy(); d = ImageDraw.Draw(img); draw_clouds(d, t); return img, d


def hover(t, x, y, a=16, ph=0.0): return x + a * math.sin(t * 2.3 + ph), y + a * 0.8 * math.sin(t * 3.7 + ph)


def s0(t, lt):
    img, d = prairie(t); glow(img, 560, 900, 330, (255, 246, 200), 110); d = ImageDraw.Draw(img)
    fx, fy = draw_flower(d, 640, 1420, 330, 190, t, seed=1); draw_flower(d, 395, 1450, 170, 92, t, (160, 130, 230), 2); draw_flower(d, 900, 1440, 170, 100, t, (250, 250, 255), 3)
    bx, by = hover(t, 520 + 30 * ease_in_out(prog(lt, 0, 3)), 880 + 40 * ease_in_out(prog(lt, 0.4, 2.2)))
    draw_wildbee(d, bx, by, 2.5, 1, t, blink(t, 1), "happy", ang=0.06 * math.sin(t * 2))
    fg_grass(img, t); cam_move(lt, [(0, 550, 960, 1.18), (3.8, 550, 950, 1.34)])
    tag(lt, 350, "ONLY 11 COLLECTED", 104, YEL, at=-0.3, rot=-3); return img


def fg_grass(img, t, y=1560): grass_blades(ImageDraw.Draw(img), t, y, 50, 41, ((196, 176, 88), (168, 156, 76), (210, 194, 112)))


def _s1a(t, lt):
    img, d = prairie(t); shadow(d, 620, 1352, 720, 60, SH); land = ease_in_out(prog(lt, 0.3, 1.3)); ex, op = face_at(lt, [(0, "happy"), (1.7, "wow")], t, 4)
    draw_bison(d, 540, 1350, 2.35, 1, t, open_=op, expr=ex, look=(0.6, -0.5 + 0.2 * land))
    bx, by = 1080 - 230 * land, 640 + 330 * land; hx, hy = hover(t, bx, by, 14 * (1 - land) + 2); draw_wildbee(d, hx, hy, 0.95, -1, t, blink(t, 5), "happy", fly=lt < 1.65)
    fg_grass(img, t); cam_move(lt, [(0, 560, 1050, 1.1), (1.6, 640, 1040, 1.3)]); tag(lt, 350, "THIS SUMMER...", 108, WHITE, at=0.1); return img


def _s1b(t, lt):
    img = vgrad(SW, SH_, (120, 190, 232), (92, 164, 216)).convert("RGBA"); d = ImageDraw.Draw(img); px, py = draw_manitoba(d, 560, 960, 640); k = pop(prog(lt, 0.25, 0.4))
    text_center(d, 440, 640, "MANITOBA", 58, fill=(168, 120, 70))
    if k > 0.03: glow(img, px, py - 30, 100, (255, 246, 170), 130); d = ImageDraw.Draw(img); draw_bison(d, px + 90, py + 70, 0.62 * k, 1, t); E(d, px, py - 62 * k, 30 * k, 30 * k, PINK, 6); LN(d, [(px, py - 32 * k), (px, py)], INK, 7)
    cam_move(lt, [(0, 550, 960, 1.05), (2.2, 520, 1000, 1.25)]); tag(lt, 350, "BISON RANGE, CANADA", 92, YEL, at=0.1, rot=2); return img


SH_ = SH2 = toon_SH = __import__("toon").SH


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "in Manitoba") - 0.35, _s1b)])


def _s2a(t, lt):
    img, d = prairie(t)
    for i, (x, y, s, f) in enumerate(((180, 1010, .42, 1), (420, 1030, .46, 1), (680, 1005, .42, -1), (900, 1035, .48, 1), (260, 1120, .68, 1), (720, 1140, .72, -1))):
        w = i % 3 != 2; dx = lt * (22 + 6 * i) * f * w; shadow(d, x + dx, y, 220 * s, 24 * s, SH); draw_bison(d, x + dx, y, s, f, t + i, walk=0.6 * w, phase=lt * 5 + i, open_=blink(t, 10 + i), graze=0.0 if w else 0.9)
    shadow(d, 520 + lt * 30, 1372, 480, 50, SH); draw_bison(d, 500 + lt * 30, 1370, 1.6, 1, t, walk=0.7, phase=lt * 5, open_=blink(t, 18))
    fg_grass(img, t); cam_move(lt, [(0, 520, 1040, 1.22), (3.2, 550, 1020, 1.06)]); tag(lt, 350, "6,000 BISON", 130, YEL, at=0.15); return img


def _s2b(t, lt):
    img, d = prairie(t); shadow(d, 430, 1372, 260, 34, SH); k = 0.5 - 0.5 * math.cos(lt * 6)
    draw_bison(d, 860, 1200, 0.85, -1, t, graze=0.8, chew=1, open_=blink(t, 21))
    n, f = folk(d, 430, 1370, 2.0, 1, t, hands=((0.5, 1.42 + 0.03 * k), (0.62, 1.3)), look=(0.6, 0.5), open_=blink(t, 20), **STUDENT)
    poly(d, [(f[0] - 62, f[1] - 96), (f[0] + 66, f[1] - 96), (f[0] + 66, f[1] + 66), (f[0] - 62, f[1] + 66)], (196, 150, 104), 6); poly(d, [(f[0] - 48, f[1] - 78), (f[0] + 52, f[1] - 78), (f[0] + 52, f[1] + 54), (f[0] - 48, f[1] + 54)], (252, 250, 244), 3)
    for i in range(4): LN(d, [(f[0] - 32, f[1] - 52 + i * 28), (f[0] - 32 + 64 * clamp(lt * 1.1 - i * 0.55), f[1] - 52 + i * 28)], (120, 130, 150), 7)
    E(d, n[0], n[1], 21, 21, (240, 190, 150), 6); LN(d, [(n[0] - 10, n[1] - 26), (n[0] + 22, n[1] + 18)], (255, 138, 61), 9)
    fg_grass(img, t); cam_move(lt, [(0, 540, 1080, 1.25), (3, 530, 1070, 1.38)]); tag(lt, 350, "JAMES WATSON, STUDENT", 82, WHITE, at=0.2); return img


def _s2c(t, lt):   # grazing opens space -> flowers -> bees
    img, d = prairie(t); u = ease_in_out(prog(lt, 0.1, 2.6)); x = 250 + 560 * u; g = 1370
    for i in range(34):   # tall grass gets shorter behind the bison
        gx = 60 + i * 30; cut = clamp((x + 190 - gx) / 90); h = (150 + 60 * rnd(24, i)) * (1 - 0.68 * cut); sw = 10 * math.sin(t * 1.6 + i); poly(d, [(gx - 11, g), (gx + sw, g - h), (gx + 11, g)], [(150, 170, 80), (176, 180, 92)][i % 2], 0)
    for i in range(4):
        fx = 130 + i * 150; k = pop(prog(lt, 0.75 + 0.42 * i, 0.5))
        if k > 0.03: draw_flower(d, fx, g + 20, 190 * k, 78 * k, t, [(236, 130, 190), (160, 130, 230), (250, 250, 255), (255, 170, 90)][i], i)
    draw_bison(d, x, g - 10, 1.3, 1, t, walk=1 - prog(lt, 2.5, 0.3), phase=lt * 6, graze=1, chew=1, open_=blink(t, 25))
    tb = Q(2, "the bees") - Q(2, "how their")
    for i in range(3):
        q = ease_out(prog(lt, tb - 0.35 + 0.18 * i, 0.7))
        if q > 0: hx, hy = hover(t, -80 + (210 + 150 * i) * q, 1010 + 40 * i - 60 * q, 12, i); draw_wildbee(d, hx, hy, 0.62, 1, t, blink(t, 26 + i))
    fg_grass(img, t, 1600); cam_move(lt, [(0, 540, 1080, 1.1), (4, 520, 1090, 1.2)]); tag(lt, 350, "GRAZING CHANGES PLANTS", 82, YEL, at=0.3, rot=2); return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (Q(2, "James"), _s2b), (Q(2, "was studying"), _s2c)])


def s3(t, lt):
    tb = Q(3, "and the bees")
    def a(t, lt):
        img = vgrad(SW, SH_, (126, 200, 246), (226, 244, 250)).convert("RGBA"); d = ImageDraw.Draw(img); draw_clouds(d, t); x = 330 + 330 * ease_in_out(prog(lt, 0, 1.9)); d.rectangle([0, S(1040), SW, SH_], fill=(126, 184, 92))
        for i in range(7): d.rectangle([0, S(1040 + i * 130), SW, S(1040 + i * 130 + 65)], fill=(142, 200, 104))
        for i in range(44):
            gx = i * 26 - 10; 
            if gx > x + 180: poly(d, [(gx - 11, 1390), (gx + 10 * math.sin(t * 2 + i), 1390 - 130 - 50 * rnd(28, i)), (gx + 11, 1390)], (92, 150, 72), 0)
        draw_bison(d, x, 1385, 1.75, 1, t, walk=1 - prog(lt, 1.7, 0.25), phase=lt * 8, graze=1, chew=1, open_=blink(t, 30))
        for i in range(10):
            q = (lt * 1.7 + rnd(29, i)) % 1; r = 15 * math.sin(math.pi * q)
            if r > 1.5: poly(d, [(x + 260 + 70 * q - 6 + 40 * rnd(31, i), 1340 - 200 * q * (1.4 - q)), (x + 260 + 70 * q + r + 40 * rnd(31, i), 1332 - 200 * q * (1.4 - q)), (x + 262 + 70 * q + 40 * rnd(31, i), 1332 + r - 200 * q * (1.4 - q))], (92, 160, 76), 0)
        cam_move(lt, [(0, 550, 1090, 1.12), (2, 570, 1090, 1.22)]); tag(lt, 350, "LAWN CREW", 124, WHITE, at=0.2); return img
    def b(t, lt):
        img = vgrad(SW, SH_, (74, 34, 74), (44, 24, 60)).convert("RGBA"); d = ImageDraw.Draw(img)
        for i in range(10): d.rectangle([S(i * 110), 0, S(i * 110 + 54), S(1240)], fill=(150, 44, 66))
        lay = Image.new("RGBA", img.size, (255, 244, 190, 0)); ImageDraw.Draw(lay).polygon([(S(470), 0), (S(650), 0), (S(860), S(1330)), (S(260), S(1330))], fill=(255, 244, 190, 96)); img.alpha_composite(lay); d = ImageDraw.Draw(img)
        d.rectangle([0, S(1240), SW, SH_], fill=(176, 120, 78)); LN(d, [(0, 1240), (1080, 1240)], INK, 8); E(d, 560, 1330, 300, 48, (250, 226, 160), 0)
        up = craft.move(lt, 0.05, 0.6, 0, 1, 0.1); hx, hy = hover(t, 560, 1330 - 330 * up, 12); draw_wildbee(d, hx, hy, 2.0, 1, t, 1.0, "joy" if lt > 0.6 else "happy")
        for i in range(6):
            q = (lt * 0.8 + rnd(33, i)) % 1; r = 13 * math.sin(math.pi * q)
            if r > 1: draw_heart(d, 250 + 620 * rnd(34, i), 1230 - 620 * q, r * 1.6)
        draw_bison(d, 950, 1450, 1.35, -1, t, expr="wow", look=(0.6, -0.8), open_=1)
        cam_move(lt, [(0, 560, 1060, 1.12), (2, 570, 1070, 1.24)]); tag(lt, 350, "SHOW STOLEN!", 124, YEL, at=0.35, rot=3); return img
    return beats(t, lt, [(0, a), (tb, b)])


def lab(t):
    img = vgrad(SW, SH_, (222, 236, 246), (198, 216, 234)).convert("RGBA"); d = ImageDraw.Draw(img)
    for r in range(3):
        y = 560 + r * 190; d.rounded_rectangle([S(90), S(y + 96), S(990), S(y + 118)], radius=S(6), fill=(170, 130, 96), outline=INK, width=int(S(5)))
        for i in range(8):
            x = 135 + i * 108; d.rounded_rectangle([S(x - 40), S(y), S(x + 40), S(y + 96)], radius=S(6), fill=(250, 244, 228), outline=INK, width=int(S(4))); draw_pinbee(d, x, y + 50, 0.52)
    d.rectangle([0, S(1230), SW, SH_], fill=(206, 170, 130)); LN(d, [(0, 1230), (1080, 1230)], INK, 8); return img, d


def _s4a(t, lt):
    img, d = lab(t); n = 0.03 * math.sin(lt * 3)
    folk(d, 360, 1540, 2.45, 1, t, hands=((0.78, 1.32), (0.74, 1.05)), look=(0.6, 0.3), open_=blink(t, 40), **PROF)
    draw_microscope(d, 720, 1400, 1.55); d.rectangle([0, S(1395), SW, SH_], fill=(150, 108, 80)); LN(d, [(0, 1395), (1080, 1395)], INK, 8)
    cam_move(lt, [(0, 550, 1040, 1.1), (3.4, 580, 1080, 1.28)]); tag(lt, 350, "BEE EXPERT JASON GIBBS", 82, WHITE, at=Q(4, "bee expert") - 0.1); return img


def scope(img, t, x=560, y=1000, r=400):
    lay = Image.new("RGBA", img.size, (24, 26, 40, 255)); m = Image.new("L", img.size, 255); ImageDraw.Draw(m).ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=0); img.paste(lay, (0, 0), m)
    d = ImageDraw.Draw(img); d.ellipse([S(x - r - 12), S(y - r - 12), S(x + r + 12), S(y + r + 12)], outline=(90, 98, 120), width=int(S(24))); return d


def _s4b(t, lt):
    img = Image.new("RGBA", (SW, SH_), (236, 246, 226, 255)); d = ImageDraw.Draw(img)
    for i in range(12): LN(d, [(160 + i * 70, 560), (160 + i * 70, 1440)], (222, 236, 210), 4); LN(d, [(130, 620 + i * 70), (990, 620 + i * 70)], (222, 236, 210), 4)
    foc = ease_out(prog(lt, 0.0, 0.7)); draw_wildbee(d, 590, 1010, 3.4 + 0.3 * (1 - foc), 1, 0.4, blink(t, 42), "happy" if lt < 1.4 else "wow", fly=False)
    d = scope(img, t); cam_move(lt, [(0, 560, 1000, 1.0), (3, 560, 1000, 1.1)]); tag(lt, 350, "A CLOSER LOOK...", 104, YEL, at=0.15, rot=2); return img


def _s4c(t, lt):
    img, d = plain((255, 246, 226), (248, 226, 186), (255, 236, 204), t); d.rectangle([0, S(1385), SW, SH_], fill=(222, 178, 130)); LN(d, [(0, 1385), (1080, 1385)], INK, 7); tj = 0.9
    ex, op = face_at(lt, [(0, "wow"), (tj, "joy")], t, 44)
    folk(d, 370, 1385, 2.1, 1, t, hands=((0.72, 1.75), (0.3, 0.95)) if lt < 9 else REST, expr=ex, open_=op, look=(0.6, 0.1), **PROF)
    hx, hy = hover(t, 770, 930, 12); draw_wildbee(d, hx, hy, 1.6, -1, t, blink(t, 45), "joy" if lt > tj else "happy")
    calendar(img, 760, 1220, "NAMED IN", "2011", prog(lt, 0.35, 0.5), col=(61, 190, 110), w=290, h=270)
    cam_move(lt, [(0, 560, 1080, 1.12), (4.4, 565, 1080, 1.22)]); tag(lt, 350, "HEY, I NAMED YOU!", 108, PINK, at=tj, rot=3); return img


def s4(t, lt): return beats(t, lt, [(0, _s4a), (Q(4, "checked"), _s4b), (Q(4, "It was"), _s4c)])


def _s5a(t, lt):
    img = vgrad(SW, SH_, (120, 190, 232), (92, 164, 216)).convert("RGBA"); d = ImageDraw.Draw(img)
    land = spline([(-60, 700), (200, 640), (520, 700), (760, 640), (1140, 720), (1140, 1460), (840, 1420), (600, 1480), (260, 1430), (-60, 1480)], 8, True); poly(d, land, (236, 214, 150), 8)
    for x, y, r in ((520, 1130, 60), (620, 1090, 46), (690, 1170, 52)): E(d, x, y, r, r * 0.5, (120, 190, 232), 5)
    A, B = (270, 900), (830, 1290); u = ease_in_out(prog(lt, 0.4, 2.0)); pts = curve(A, (640, 780), B, 34)
    for i, p in enumerate(pts[:int(34 * u) + 1]):
        if i % 2 == 0: E(d, p[0], p[1], 11, 11, (255, 255, 255), 4)
    for (x, y), c, on in ((A, PINK, 1), (B, (90, 130, 240), ease_out(prog(lt, 2.2, 0.35)))):
        if on > 0: LN(d, [(x, y), (x, y - 56 * on)], INK, 9); E(d, x, y - 78 * on, 36 * on, 36 * on, c, 7); E(d, x, y - 78 * on, 13 * on, 13 * on, WHITE, 0)
    p = pts[min(34, int(34 * u))]; q = 34 * u - int(34 * u); p2 = pts[min(34, int(34 * u) + 1)]; hx, hy = p[0] + (p2[0] - p[0]) * q, p[1] + (p2[1] - p[1]) * q; draw_wildbee(d, hx, hy - 60 + 10 * math.sin(t * 5), 0.85, 1, t, blink(t, 50), "happy")
    cam_move(lt, [(0, 540, 1040, 1.12), (4.4, 555, 1050, 1.04)]); tag(lt, 350, "1,300 KM FROM THE NEAREST", 76, WHITE, at=Q(5, "about 1") - 0.1); return img


def _s5b(t, lt):
    img = Image.new("RGBA", (SW, SH_), (46, 44, 74, 255)); d = ImageDraw.Draw(img); z = ease_in_out(prog(lt, 0.8, 1.5))
    for i in range(27):
        for j in range(31):
            if (i, j) != (14, 15): E(d, 14 + i * 40.5, 420 + j * 36, 9, 7, (112, 110, 150) if (i * 7 + j * 3) % 5 else (134, 130, 172), 0)
    x, y = 14 + 14 * 40.5, 420 + 15 * 36; glow(img, x, y, 90 + 60 * z, (255, 220, 110), 170); d = ImageDraw.Draw(img); draw_wildbee(d, x, y + 6, 0.32 + 0.85 * z, 1, t, blink(t, 52), "joy" if z > 0.8 else "happy")
    if z > 0.6: sparkles(d, t, x, y, 170, 7)
    cam_move(lt, [(0, 560, 960, 1.0), (0.8, 560, 960, 1.05), (2.4, 575, 965, 1.5), (5, 575, 965, 1.6)]); tag(lt, 350, "1 IN 100,000", 136, YEL, at=Q(5, "one in") - Q(5, "Gibbs") + 0.1, rot=-3); return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (Q(5, "Gibbs"), _s5b)])


def _s6a(t, lt):
    img, d = plain((226, 240, 255), (196, 222, 246), (212, 230, 250), t); d.rectangle([0, S(1340), SW, SH_], fill=(170, 200, 226)); LN(d, [(0, 1340), (1080, 1340)], INK, 7); tr = Q(6, "just five") - 0.2
    drop = craft.move(lt, 0.15, 0.6, -500, 0, 0.0); s = 2.15; bx, by = 600, 1060 + drop + 8 * math.sin(t * 3); draw_wildbee(d, bx, by, s, 1, t, blink(t, 60), "joy" if 0.8 < lt < 1.9 else "happy", kind="sparsus")
    a = ease_out(prog(lt, tr, 0.7))   # ruler: the bee's body length spans 5.5 mm of it
    if a > 0:
        x0 = bx - 0.9 * 100 * s; L = 1.57 * 100 * s; mm = L / 5.5; y = 1210 + 90 * (1 - a); d.rounded_rectangle([S(x0 - 60), S(y), S(x0 + mm * 7 + 40), S(y + 110)], radius=S(14), fill=(250, 214, 120), outline=INK, width=int(S(6)))
        for i in range(8): LN(d, [(x0 + i * mm, y + 4), (x0 + i * mm, y + 46)], INK, 5); text_center(d, x0 + i * mm, y + 76, str(i), 36)
    cam_move(lt, [(0, 560, 1040, 1.12), (tr, 570, 1080, 1.2), (6, 570, 1080, 1.32)]); tag(lt, 350, "SURPRISE #2!", 124, YEL, at=0.35, rot=3, until=tr) if lt < tr else tag(lt, 350, "5-6 MILLIMETERS LONG", 88, WHITE, at=tr + 0.1, after=tr); return img


def _s6b(t, lt):
    img, d = plain((255, 240, 206), (250, 218, 160), (255, 230, 182), t); s = 3.6; bx, by = 620, 1030 + 8 * math.sin(t * 3); draw_wildbee(d, bx, by, s, 1, t, blink(t, 62), "happy", kind="sparsus")
    k = ease_out(prog(lt, 0.25, 0.5)); cx, cy = bx - 0.42 * 100 * s, by + 0.03 * 100 * s
    if k > 0:   # x-ray window on the tummy
        E(d, cx, cy, 78 * k, 66 * k, (255, 246, 224), 8)
        for i in range(12):
            q = pop(prog(lt, 0.6 + 0.09 * i, 0.3))
            if q > 0.03: a = i * 2.4; r = 9 + 38 * math.sqrt(i / 12); E(d, cx + r * math.cos(a) * 1.1, cy + r * 0.85 * math.sin(a) + 3 * math.sin(t * 3 + i), 14 * q, 13 * q, (255, 200, 50), 4)
    cam_move(lt, [(0, 580, 1020, 1.0), (3.6, 560, 1030, 1.18)]); tag(lt, 350, "POLLEN GOES INSIDE", 100, PINK, at=0.5, rot=2); return img


def s6(t, lt): return beats(t, lt, [(0, _s6a), (Q(6, "It carries"), _s6b)])


def draw_net(d, x, y, ang, s=1.0, t=0.0):
    k = 100 * s; ca, sa = math.cos(ang), math.sin(ang); ex, ey = x + 1.7 * k * ca, y + 1.7 * k * sa; LN(d, [(x - 0.3 * k * ca, y - 0.3 * k * sa), (ex, ey)], INK, 17); LN(d, [(x - 0.3 * k * ca, y - 0.3 * k * sa), (ex, ey)], (190, 140, 90), 9)
    cx, cy = ex + 0.42 * k * ca, ey + 0.42 * k * sa; sw = 0.2 * math.sin(t * 3); poly(d, spline([(cx - 0.42 * k, cy), (cx - 0.3 * k + sw * k, cy + 0.65 * k), (cx + sw * k, cy + 0.95 * k), (cx + 0.3 * k + sw * k, cy + 0.6 * k), (cx + 0.42 * k, cy)], 5, True), (236, 244, 250), 5)
    E(d, cx, cy, 0.44 * k, 0.15 * k, (210, 226, 238), 7)


def _s7a(t, lt):
    img, d = prairie(t, "dusk" if False else "day"); shadow(d, 420, 1372, 260, 34, SH); sw = math.sin(lt * 3.2)
    n, f = folk(d, 420, 1370, 2.0, 1, t, hands=((0.62, 1.55 + 0.15 * sw), (0.6, 1.25 + 0.12 * sw)), look=(0.6, 0.2), open_=blink(t, 70), expr="happy", **dict(PROF, outfit="plain")); draw_net(d, n[0], n[1], -0.55 + 0.4 * sw, 1.25, t); E(d, n[0], n[1], 21, 21, (240, 190, 150), 6)
    v = 1 + 19 * ease_in_out(prog(lt, 0.2, Q(7, "20 years") + 0.1)); fg_grass(img, t); cam_move(lt, [(0, 540, 1070, 1.15), (3.6, 540, 1070, 1.3)]); tag(lt, 350, f"{int(v)} YEAR{'S' if int(v) > 1 else ''} OF LOOKING" if int(v) > 1 else "1 YEAR OF LOOKING", 92, WHITE, at=0.05); return img


def _s7b(t, lt):
    img = vgrad(SW, SH_, (120, 190, 232), (92, 164, 216)).convert("RGBA"); d = ImageDraw.Draw(img); draw_manitoba(d, 560, 1010, 620, (255, 226, 160)); text_center(d, 440, 1340, "MANITOBA", 56, fill=(168, 120, 70))
    for i, (x, y, kd, f, s) in enumerate(((400, 900, "ascheri", 1, 1.35), (690, 1090, "sparsus", -1, 1.1))):
        q = craft.move(lt, 0.1 + 0.25 * i, 0.6, 0, 1, 0.0); hx, hy = hover(t, x + (1 - q) * (-700 if i == 0 else 700), y, 12, i * 2); draw_wildbee(d, hx, hy, s, f, t, blink(t, 72 + i), "joy" if 1.0 < lt < 2.2 else "happy", kind=kd)
    burst_confetti(d, lt, 0.9, 560, 1050); cam_move(lt, [(0, 555, 1000, 1.05), (4, 555, 1010, 1.15)]); tag(lt, 350, "2 FIRSTS FOR MANITOBA", 86, YEL, at=0.6, rot=2); return img


def s7(t, lt): return beats(t, lt, [(0, _s7a), (Q(7, "And neither"), _s7b)])


def _s8a(t, lt):
    img, d = prairie(t); x = 220 + 330 * ease_in_out(prog(lt, 0, 2.8)); w = 1 - prog(lt, 2.5, 0.3); shadow(d, x, 1372, 240, 34, SH); draw_bison(d, 850, 1190, 0.8, -1, t, graze=0.9, chew=1, open_=blink(t, 80))
    n, f = folk(d, x, 1370, 1.85, 1, t, hands=((0.5, 1.6), (0.3, 0.95)), walk=w, phase=lt * 7, open_=blink(t, 81), expr="joy" if lt > 2.6 else "happy", **STUDENT); draw_net(d, n[0], n[1], -1.0 + 0.08 * math.sin(lt * 7), 1.1, t); E(d, n[0], n[1], 20, 20, (240, 190, 150), 6)
    fg_grass(img, t); cam_move(lt, [(0, 520, 1070, 1.12), (4, 560, 1070, 1.24)]); tag(lt, 350, "MORE FIELDWORK AHEAD", 86, WHITE, at=0.4); return img


def _s8b(t, lt):
    img, d = prairie(t)
    for i, (x, y, r, c) in enumerate(((330, 1160, 30, (80, 70, 96)), (560, 1060, 38, (120, 84, 60)), (780, 1180, 26, (96, 140, 90)), (450, 1290, 24, (200, 120, 60)), (690, 1310, 28, (150, 150, 170)))):
        k = back_(lt, 0.15 + 0.22 * i)
        if k > 0.02: yy = y + 90 * (1 - k); E(d, x, yy + 6, r * 2.2, r * 2.0, c, 6); [eye(d, x + e * r * 0.85, yy - r * 0.2, r * 0.62, blink(lt + 0.7 * i + 1, 83 + i, 1.6), (0.7 * math.sin(lt * 1.4 + i), 0), "happy") for e in (-1, 1)]
        grass_patch(d, t, x, y + 70, i)
    grass_blades(d, t, 1440, 90, 44, ((186, 170, 84), (158, 150, 72), (204, 188, 104))); cam_move(lt, [(0, 560, 1120, 1.15), (3.4, 560, 1140, 1.36)]); tag(lt, 350, "WHO ELSE IS IN THERE?", 86, YEL, at=0.2, rot=2); return img


def back_(lt, t0): return craft.back_out(prog(lt, t0, 0.45)) if lt > t0 else 0.0


def grass_patch(d, t, x, y, sd):
    for i in range(18): gx = x - 130 + i * 15; h = 90 + 70 * rnd(86 + sd, i); poly(d, [(gx - 11, y + 60), (gx + 9 * math.sin(t * 1.5 + i), y + 60 - h), (gx + 11, y + 60)], [(188, 172, 88), (170, 158, 78), (206, 190, 104)][i % 3], 0)


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "So who"), _s8b)])


def s9(t, lt):
    img, d = prairie(t); glow(img, 560, 900, 330, (255, 246, 200), 110); d = ImageDraw.Draw(img)
    draw_flower(d, 640, 1420, 330, 190, t, seed=1); draw_flower(d, 395, 1450, 170, 92, t, (160, 130, 230), 2); draw_flower(d, 900, 1440, 170, 100, t, (250, 250, 255), 3)
    bx, by = hover(t, 550 - 30 * ease_in_out(prog(lt, 0.3, 2)), 920 - 40 * ease_in_out(prog(lt, 0.3, 2))); draw_wildbee(d, bx, by, 2.5, 1, t, blink(t, 1), "joy" if lt < 0.9 else "happy", ang=0.06 * math.sin(t * 2))
    fg_grass(img, t); cam_move(lt, [(0, 550, 950, 1.34), (2.6, 550, 960, 1.18)]); follow_tags(lt); return img


def hero(d, lt): draw_wildbee(d, 550, 850, 2.2, 1, lt, blink(lt + 1, 3), "happy")


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.4, mids=[(3, [(0.0, "rest", "surprised"), (1.6, "cheer", "excited")], {}), (5, [(0.0, "point", "excited"), (5.4, "rest", "surprised"), (7.2, "cheer", "excited")], {}),
                                                                      (8, [(0.0, "rest", "thinking"), (3.6, "shrug", "happy")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.2, "pop"), (a[1] + 1.7, "pop"), (a[1] + Q(1, "in Manitoba"), "pop"), (a[2] + .3, "pop"), (a[2] + Q(2, "James") + .3, "tick"), (a[2] + Q(2, "the bees"), "sparkle"), (a[3] + Q(3, "and the bees") + .6, "boing"),
           (a[4] + Q(4, "checked") + .3, "pop"), (a[4] + Q(4, "It was") + 1.0, "sparkle"), (a[5] + 2.4, "pop"), (a[5] + Q(5, "one in") + .3, "sparkle"), (a[6] + .7, "pop"), (a[6] + Q(6, "It carries") + .6, "tick"),
           (a[7] + Q(7, "And neither") + .9, "sparkle"), (a[8] + .6, "pop"), (a[8] + Q(8, "So who") + .4, "boing"), (a[9] + .2, "pop")]
    run2("ep042", "rare_bees_bison_range", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(hero), seed=42, mascot=MASCOT)
