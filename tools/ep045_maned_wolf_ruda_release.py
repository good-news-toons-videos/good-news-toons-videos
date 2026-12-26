"""Episode 045: Ruda, a three-legged maned wolf, returns to the wild in Goias, Brazil (Dec 9, 2026), with a female, Cecilia.
Sources: Portal 6 (Dec 19, 2026), Correio Braziliense (Dec 20, 2026), both citing the Federal University of Uberlandia. Refs: refs/episodes/ep045.md"""
from cast_wolf import *
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, glow, motes, rnd, beats, shadow
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep045.txt").read().strip().split("\n")
Q = cues("ep045", LINES)
SG = (180, 160, 74); COL = (90, 170, 240)
VET = dict(outfit="coat", body=(70, 170, 160), pants=(70, 130, 130), style="bun", hair=(70, 44, 34), skin=(206, 150, 112)); VET2 = dict(outfit="coat", body=(70, 170, 160), pants=(70, 130, 130), style="short", hair=(40, 32, 32), skin=(150, 102, 76)); RANGER = dict(body=(120, 150, 90), pants=(96, 90, 66), hat=(196, 170, 110), style="short", skin=(214, 160, 120))


def field(t, kind="day"):
    img = cerrado_bg(kind).copy(); d = ImageDraw.Draw(img)
    if kind != "dusk": draw_clouds(d, t)
    return img, d


def tall(d, t, y=1560, n=54, sd=0):
    grass_blades(d, t, y, n, 141 + sd, ((198, 176, 82), (166, 148, 66), (214, 194, 104)))


def cecilia(d, x, y, s, f, t, **kw): return draw_wolf(d, x, y, s, f, t, three=False, coat=(212, 112, 58), collar=(236, 110, 150), **kw)


def s0(t, lt):
    img, d = field(t, "dawn"); x = 420 + 170 * ease_in_out(prog(lt, 0.0, 2.8)); w = 1 - prog(lt, 2.5, 0.35); shadow(d, x, 1372, 330, 30, SG); draw_wolf(d, x, 1370, 2.35, 1, t, walk=0.75 * w, phase=0.8 + lt * 7, open_=blink(t, 1), collar=COL)
    tall(d, t); motes(d, t, 4, 14, (0, 600, 1080, 1300), (255, 250, 214)); cam_move(lt, [(0, 540, 1060, 1.14), (3.4, 590, 1040, 1.26)]); tag(lt, 350, "3 LEGS. 1 COMEBACK.", 104, YEL, at=-0.3, rot=-3); return img


def _s1a(t, lt):
    img, d = field(t); shadow(d, 600, 1372, 290, 28, SG); ex, op = face_at(lt, [(0, "happy"), (0.6, "joy"), (1.5, "happy")], t, 5); draw_wolf(d, 585, 1370, 2.15, 1, t, open_=op, expr=ex, collar=COL, head=(0, 0.03 * math.sin(lt * 3))); tall(d, t)
    cam_move(lt, [(0, 600, 990, 1.12), (2.4, 625, 960, 1.28)]); tag(lt, 350, "MEET RUDÁ", 128, WHITE, at=0.1, rot=2); return img


def _s1b(t, lt):
    img, d = plain((226, 240, 250), (190, 218, 238), (212, 230, 246), t); d.rectangle([0, S(1390), SW, SH], fill=(150, 190, 214)); LN(d, [(0, 1390), (1080, 1390)], INK, 7)
    P = draw_brazil(d, 560, 960, 700); u = pop(prog(lt, 0.45, 0.4)); px, py = P(0.62, 0.55)
    if u > 0.03: draw_wolf(d, px - 10, py + 60, 0.95 * u, 1, t, open_=blink(t, 7), collar=COL)
    cam_move(lt, [(0, 560, 960, 1.05), (3, 570, 960, 1.18)]); tag(lt, 350, "MANED WOLF, BRAZIL", 104, YEL, at=0.2); return img


def _s1c(t, lt):   # legs tape-measure gag: the camera pans up very long legs
    img, d = field(t); draw_wolf(d, 510, 1400, 2.6, 1, t, open_=blink(t, 8), collar=COL, look=(0.4, 0.3)); u = ease_in_out(prog(lt, 0.25, 0.9)); top = 1400 - 1.3 * 260 * u
    LN(d, [(268, 1400), (268, top)], INK, 30); LN(d, [(268, 1400), (268, top)], (255, 214, 80), 20)
    for i in range(int(16 * u)): LN(d, [(260, 1390 - i * 21), (276, 1390 - i * 21)], INK, 4)
    cam_move(lt, [(0, 480, 1230, 1.7), (1.6, 540, 1040, 1.12), (3, 540, 1020, 1.06)]); tag(lt, 350, "SO. MUCH. LEG.", 124, PINK, at=1.1, rot=-3); return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "He's a"), _s1b), (Q(1, "with very") - 0.1, _s1c)])


def _s2a(t, lt):
    img, d = field(t, "dusk"); d.rectangle([0, S(1230), SW, S(1420)], fill=(84, 88, 110)); LN(d, [(0, 1230), (1080, 1230)], INK, 7); LN(d, [(0, 1420), (1080, 1420)], INK, 7)
    for i in range(7): d.rectangle([S(40 + i * 170), S(1318), S(130 + i * 170), S(1332)], fill=(250, 230, 150))
    draw_wolf(d, 470, 1215, 1.7, 1, t, lie=1.0, open_=0.75 if blink(t, 9) > 0.5 else 0.3, expr="sad", three=False, look=(0.3, 0.6)); u = ease_out(prog(lt, 0.0, 1.8)); draw_side_car(d, 1000 + 420 * u, 1400, 330, (110, 130, 170))
    cam_move(lt, [(0, 550, 1060, 1.12), (3.6, 500, 1080, 1.34)]); tag(lt, 350, "2024: HIT BY A VEHICLE", 86, WHITE, at=0.3); return img


def _s2b(t, lt):   # following the smell
    img, d = field(t, "dusk"); u = ease_in_out(prog(lt, 0.1, 3.0)); x = 210 + 250 * u; tp = Q(2, "pee") - Q(2, "The rescue") - 0.75
    for i in range(3):
        pts = [(980 - 760 * j / 26, 1010 + i * 44 + 24 * math.sin(j * 0.55 + t * 3 + i)) for j in range(27)]; a = clamp(lt / 1.2) * 26; q = pts[:max(2, int(a))]; LN(d, q, (222, 226, 110), 11)
    for k_, (dx, p) in enumerate(((0, RANGER), (-140, VET))): shadow(d, x + dx, 1392, 170, 20, (110, 100, 84)); folk(d, x + dx, 1390, 1.55, 1, t + k_, walk=0.7 * (1 - prog(lt, 2.8, 0.3)), phase=lt * 7 + k_, hands=((0.42, 1.98), REST[1]) if False else ((0.6, 1.45), REST[1]), open_=blink(t, 12 + k_), expr="wow" if lt > tp + 0.2 else "happy", look=(0.7, 0), **p)
    for i in range(8): xx = 760 + i * 36; h = 130 + 60 * rnd(151, i); poly(d, [(xx - 14, 1392), (xx + 9 * math.sin(t * 1.5 + i), 1392 - h), (xx + 14, 1392)], (120, 128, 80), 4)
    for e in (0, 1): poly(d, [(850 + e * 58, 1250), (862 + e * 58, 1160), (890 + e * 58, 1250)], WO["coat"], 5)
    for i in range(6): xx = 790 + i * 40; poly(d, [(xx - 14, 1394), (xx + 9 * math.sin(t * 1.5 + i * 2), 1394 - 110 - 30 * rnd(152, i)), (xx + 14, 1394)], (140, 148, 92), 4)
    cam_move(lt, [(0, 555, 1050, 1.1), (4.6, 580, 1070, 1.22)]); tag(lt, 350, "FOLLOW THAT SMELL!", 106, YEL, at=0.3, rot=3, until=tp + 0.5) if lt < tp + 0.5 else tag(lt, 350, "YES, IT WAS PEE", 116, PINK, at=tp + 0.55, rot=-3, after=tp + 0.5); return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (Q(2, "The rescue"), _s2b)])


def clinic(t):
    img = vgrad(SW, SH, (224, 242, 240), (196, 226, 224)).convert("RGBA"); d = ImageDraw.Draw(img); d.rectangle([0, S(1180), SW, SH], fill=(170, 204, 206)); LN(d, [(0, 1180), (1080, 1180)], INK, 7)
    d.rounded_rectangle([S(110), S(600), S(360), S(830)], radius=S(12), fill=(250, 252, 255), outline=INK, width=int(S(7))); LN(d, [(235, 640), (235, 790)], (236, 90, 104), 40); LN(d, [(160, 715), (310, 715)], (236, 90, 104), 40)
    for y in (640, 770): d.rounded_rectangle([S(700), S(y), S(980), S(y + 22)], radius=S(6), fill=(180, 140, 104), outline=INK, width=int(S(5)))
    for i, c in enumerate(((120, 190, 240), (250, 190, 90), (240, 130, 150), (130, 200, 140))): d.rounded_rectangle([S(720 + i * 64), S(576), S(762 + i * 64), S(640)], radius=S(8), fill=c, outline=INK, width=int(S(5))); d.rounded_rectangle([S(724 + i * 64), S(712), S(766 + i * 64), S(770)], radius=S(8), fill=tint(c, 1.25), outline=INK, width=int(S(5)))
    return img, d


def _s3a(t, lt):   # on the exam table with two vets
    img, d = clinic(t); 
    folk(d, 300, 1330, 1.75, 1, t, hands=((0.75, 1.45), (0.7, 1.2)), open_=blink(t, 21), look=(0.6, 0.5), **VET); folk(d, 880, 1330, 1.75, -1, t + 1, hands=((0.6, 1.5), (0.55, 1.25)), open_=blink(t, 22), look=(0.6, 0.5), **VET2)
    d.rounded_rectangle([S(330), S(1160), S(860), S(1200)], radius=S(12), fill=(230, 238, 248), outline=INK, width=int(S(7))); LN(d, [(595, 1200), (595, 1385)], INK, 48); LN(d, [(595, 1200), (595, 1385)], (150, 166, 190), 34); d.rounded_rectangle([S(470), S(1370), S(720), S(1400)], radius=S(10), fill=(120, 136, 164), outline=INK, width=int(S(6)))
    draw_wolf(d, 560, 1158, 1.35, 1, t, lie=1.0, three=False, open_=blink(t, 23), expr="happy", look=(0.2, -0.4)); cam_move(lt, [(0, 565, 1040, 1.1), (4, 575, 1070, 1.28)]); tag(lt, 350, "ANIMAL HOSPITAL TEAM", 92, WHITE, at=0.3); return img


def _s3b(t, lt):   # after surgery: bandage on, two check marks
    img, d = clinic(t); E(d, 500, 1390, 330, 34, (150, 186, 190), 0); E(d, 500, 1372, 330, 56, (240, 150, 120), 8); E(d, 500, 1362, 270, 38, (255, 206, 180), 0); tk = Q(3, "and later") - Q(3, "vets had"); draw_wolf(d, 480, 1360, 1.75, 1, t, lie=1.0, three=True, bandage=True, open_=blink(t, 24), expr="sleepy" if lt < 0.9 else "happy")
    tag(lt, 340, "LEG SURGERY: DONE", 84, WHITE, at=0.6); tag(lt, 480, "KIDNEY SURGERY: DONE", 84, YEL, at=tk, rot=2)
    for i in range(2):
        q = ((lt + i) % 2.4) / 2.4
        if lt > i: draw_heart(d, 780 + 24 * math.sin(q * 6), 1040 - 170 * q, 30 * math.sin(math.pi * q))
    cam_move(lt, [(0, 540, 1110, 1.2), (4, 540, 1120, 1.36)]); return img


def s3(t, lt): return beats(t, lt, [(0, _s3a), (Q(3, "vets had"), _s3b)])


def pen(t):
    img, d = field(t); d.rectangle([0, S(1000), SW, S(1006)], fill=INK)
    for i in range(10): LN(d, [(i * 125 - 20, 740), (i * 125 - 20, 1080)], INK, 20); LN(d, [(i * 125 - 20, 740), (i * 125 - 20, 1080)], (150, 160, 176), 11)
    for i in range(22): LN(d, [(i * 56 - 60, 1070), (i * 56 + 160, 760)], (176, 186, 200), 4); LN(d, [(i * 56 - 60, 760), (i * 56 + 160, 1070)], (176, 186, 200), 4)
    LN(d, [(0, 750), (1080, 750)], INK, 16); LN(d, [(0, 750), (1080, 750)], (150, 160, 176), 9); return img, d


def _s4a(t, lt):
    img, d = pen(t); n = min(24, 1 + int(ease_in_out(prog(lt, 0.0, 2.3)) * 24)); shadow(d, 420, 1372, 280, 28, SG); draw_wolf(d, 400, 1370, 1.75, 1, t, bandage=lt < 1.1, open_=blink(t, 31), expr="happy", walk=0.0)
    calendar(img, 800, 900, "MONTH", str(n), 1.0, col=(61, 190, 110), w=290, h=290); d = ImageDraw.Draw(img); tall(d, t, 1580, 40); cam_move(lt, [(0, 550, 1060, 1.12), (3, 560, 1060, 1.22)]); tag(lt, 350, "ABOUT 2 YEARS OF HEALING", 80, YEL, at=0.1); return img


def _s4b(t, lt):
    img, d = pen(t); d.rounded_rectangle([S(660), S(1290), S(960), S(1390)], radius=S(40), fill=(110, 170, 230), outline=INK, width=int(S(8)))
    for i, (dx, c) in enumerate(((-90, (240, 110, 90)), (-40, (250, 200, 80)), (14, (240, 110, 90)), (66, (140, 200, 100)), (100, (250, 200, 80)))): E(d, 800 + dx, 1286 - 8 * (i % 2), 36, 32, c, 6)
    text_center(d, 810, 1346, "RUDÁ", 48, fill=WHITE); m = 0.5 + 0.5 * math.sin(lt * 7); draw_wolf(d, 380, 1390, 1.95, 1, t, open_=blink(t, 33), expr="joy" if lt > 1.0 else "happy", head=(0.12, -0.55 - 0.1 * m), look=(0.6, 0.7)); cam_move(lt, [(0, 560, 1080, 1.15), (3, 570, 1100, 1.28)]); tag(lt, 350, "HIS OWN MENU", 118, WHITE, at=0.15, rot=2); return img


def _s4c(t, lt):   # peeking through tall grass, stronger now
    img, d = pen(t); u = ease_in_out(prog(lt, 0.0, 1.9)); x = 180 + 420 * u; draw_wolf(d, x, 1400, 2.0, 1, t, walk=0.8 * (1 - prog(lt, 1.7, 0.3)), phase=lt * 8, open_=blink(t, 35), expr="happy")
    for r in range(3): tall(d, t, 1440 + r * 70, 46, r); 
    cam_move(lt, [(0, 540, 1060, 1.15), (2.5, 580, 1060, 1.25)]); tag(lt, 350, "GETTING STRONGER", 106, PINK, at=0.2); return img


def s4(t, lt): return beats(t, lt, [(0, _s4a), (Q(4, "with his"), _s4b), (Q(4, "and a big"), _s4c)])


def _s5a(t, lt):
    img, d = plain((255, 242, 212), (250, 224, 170), (255, 234, 192), t); d.rectangle([0, S(1385), SW, SH], fill=(224, 184, 120)); LN(d, [(0, 1385), (1080, 1385)], INK, 7); draw_wolf(d, 420, 1385, 2.0, 1, t, open_=blink(t, 41), look=(0.5, -0.7), head=(0, 0.05), collar=None); k = pop(prog(lt, 0.4, 0.4))
    if k > 0.03:
        for i, r in enumerate((15, 24, 34)): E(d, 690 + i * 34, 860 - i * 44, r * k, r * k, WHITE, 5)
        merged(d, [EL(800 + a * k, 660 + b * k, c * k, c * 0.82 * k, WHITE) for a, b, c in ((-90, 10, 80), (0, -40, 96), (90, 0, 84), (30, 50, 90), (-50, 50, 80))], 6); text_center(d, 802, 668, "?", 150 * k, fill=(255, 138, 61))
    cam_move(lt, [(0, 560, 1020, 1.08), (3.6, 565, 1020, 1.18)]); tag(lt, 330, "WHERE TO LIVE?", 112, WHITE, at=0.2); return img


def _s5b(t, lt):   # four checks on a site map
    img, d = plain((214, 236, 214), (180, 214, 180), (200, 226, 200), t); base = Q(5, "Experts"); its = [("SOIL", "soil", (170, 120, 80)), ("PLANTS", "plants", (90, 170, 96)), ("WEATHER", "weather", (90, 170, 240)), ("WILDLIFE", "wildlife", (240, 150, 80))]
    d.rounded_rectangle([S(170), S(560), S(950), S(1400)], radius=S(26), fill=(196, 150, 104), outline=INK, width=int(S(9))); d.rounded_rectangle([S(204), S(610), S(916), S(1366)], radius=S(12), fill=(255, 252, 242), outline=INK, width=int(S(6))); d.rounded_rectangle([S(450), S(520), S(670), S(596)], radius=S(16), fill=(170, 178, 196), outline=INK, width=int(S(7)))
    for i, (lab, w, c) in enumerate(its):
        y = 715 + i * 178; at = Q(5, w) - base; k = pop(prog(lt, at, 0.35)); d.rounded_rectangle([S(236), S(y - 66), S(884), S(y + 66)], radius=S(16), fill=(246, 242, 228), outline=(214, 204, 184), width=int(S(4))); x = 312
        if i == 0: E(d, x, y + 14, 48, 28, c, 5); [E(d, x + a, y + b, 7, 6, (110, 76, 52), 0) for a, b in ((-20, 10), (6, 20), (22, 8))]
        elif i == 1: LN(d, [(x, y + 42), (x, y - 20)], INK, 11); merged(d, [EL(x - 22, y - 8, 28, 14, c, 0.6), EL(x + 22, y - 18, 28, 14, c, -0.6)], 5)
        elif i == 2: E(d, x - 10, y - 10, 28, 28, (255, 210, 70), 5); merged(d, [EL(x + 4, y + 18, 30, 18, (226, 238, 250)), EL(x + 28, y + 12, 22, 17, (226, 238, 250))], 5)
        else: E(d, x, y + 14, 24, 20, c, 5); [E(d, x + a, y + b, 11, 14, c, 4) for a, b in ((-30, -8), (-11, -26), (11, -26), (30, -8))]
        text_center(d, 560, y, lab, 60)
        if k > 0.03: E(d, 820, y, 42 * k, 42 * k, (61, 190, 110), 6); LN(d, [(820 - 19 * k, y), (820 - 5 * k, y + 16 * k), (820 + 21 * k, y - 17 * k)], WHITE, 12 * k)
    cam_move(lt, [(0, 560, 980, 1.02), (5.5, 560, 985, 1.1)]); tag(lt, 340, "PICKING THE PERFECT SPOT", 78, YEL, at=0.2, rot=2); return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (Q(5, "Experts"), _s5b)])


def s6(t, lt):   # release: crate door slides up, out he goes
    tg = Q(6, "Rud") - 0.2; op = ease_in_out(prog(lt, 0.8, 1.0)); img, d = field(t); go = ease_in_out(prog(lt, tg - 0.6, 3.0)); x = 285 + 455 * go; w = 1 if 0.02 < go < 0.98 else 0; X0, X1 = 50, 560
    d.rounded_rectangle([S(X0), S(900), S(X1), S(1392)], radius=S(16), fill=(120, 84, 58), outline=INK, width=int(S(9))); d.rectangle([S(X0 + 30), S(940), S(X1 - 28), S(1384)], fill=(70, 50, 42))
    s = 1.36 + 0.24 * go; shadow(d, x, 1388, 230, 24, SG) if go > 0.75 else None; draw_wolf(d, x, 1385, s, 1, t, walk=0.85 * w, phase=lt * 8.5, open_=blink(t, 51), collar=COL, expr="happy")
    d.rounded_rectangle([S(X0 - 8), S(880), S(X1 + 10), S(930)], radius=S(10), fill=(176, 126, 84), outline=INK, width=int(S(8))); d.rectangle([S(X0 - 8), S(900), S(X0 + 30), S(1392)], fill=(176, 126, 84), outline=INK, width=int(S(8)))
    if op < 1:   # the sliding door lifts all the way out of the frame
        y0, y1 = 930 - 1450 * op, 1388 - 1450 * op; d.rectangle([S(X1 - 36), S(y0), S(X1 + 2), S(y1)], fill=(206, 156, 104), outline=INK, width=int(S(7)))
    draw_bird(d, t, lt, tg); tall(d, t, 1590, 44); cam_move(lt, [(0, 470, 1090, 1.16), (tg, 500, 1080, 1.13), (tg + 2.4, 560, 1060, 1.06), (7, 570, 1055, 1.08)])
    tag(lt, 350, "DECEMBER 9, 2026", 104, WHITE, at=0.2, until=tg + 0.3) if lt < tg + 0.3 else tag(lt, 350, "BACK IN THE WILD!", 112, YEL, at=tg + 0.4, rot=-3, after=tg + 0.3); return img


def draw_bird(d, t, lt, t0):
    for i in range(5):
        u = prog(lt, t0 + 0.12 * i, 2.6)
        if 0 < u < 1: x, y = 380 + 150 * i + 420 * u, 900 - 60 * i - 560 * u; w = 32 * math.sin(t * 16 + i); merged(d, [EL(x, y, 26, 15, [(250, 200, 80), (90, 170, 240), (240, 120, 100)][i % 3])], 5); LN(d, [(x - 26, y - w), (x, y), (x + 26, y - w)], INK, 8)


def _s7a(t, lt):
    img, d = field(t); u = ease_out(prog(lt, 0.1, 1.5)); w = 1 - prog(lt, 1.2, 0.3); xc = 1270 - 430 * u; shadow(d, 300, 1392, 230, 24, SG); shadow(d, xc, 1392, 230, 24, SG); draw_wolf(d, 290, 1390, 1.5, 1, t, open_=blink(t, 61), collar=COL, expr="wow" if lt < 1.1 else "joy" if lt < 2.2 else "happy"); cecilia(d, xc, 1390, 1.45, -1, t, walk=0.8 * w, phase=lt * 8, open_=blink(t, 62)); tall(d, t, 1590, 44)
    cam_move(lt, [(0, 550, 1060, 1.15), (3, 550, 1060, 1.24)]); tag(lt, 350, "AND CECÍLIA!", 124, PINK, at=Q(7, "Cec") - 0.1, rot=2); return img


def _s7b(t, lt):   # homes + the dog gag
    img = vgrad(SW, SH, (134, 204, 246), (232, 244, 250)).convert("RGBA"); d = ImageDraw.Draw(img); draw_clouds(d, t); d.rectangle([0, S(1080), SW, SH], fill=(154, 204, 122))
    for x, c, r in ((180, (255, 220, 160), (220, 110, 90)), (900, (214, 232, 250), (110, 150, 210))): d.rectangle([S(x - 150), S(860), S(x + 150), S(1130)], fill=c, outline=INK, width=int(S(7))); poly(d, [(x - 190, 866), (x, 720), (x + 190, 866)], r, 7); d.rounded_rectangle([S(x - 36), S(990), S(x + 36), S(1130)], radius=S(6), fill=(150, 100, 74), outline=INK, width=int(S(5)))
    td = Q(7, "thought") - Q(7, "People"); ex, op = face_at(lt, [(0, "happy"), (td + 0.5, "wow")], t, 64); draw_wolf(d, 670, 1390, 1.7, -1, t, three=False, coat=(212, 112, 58), open_=op, expr=ex, look=(0.4, -0.2), head=(0, 0.02)); j = 0.5 + 0.5 * math.sin(lt * 5)
    folk(d, 270, 1390, 1.6, 1, t, hands=((0.62, 1.15 + 0.06 * j), REST[1]), open_=blink(t, 65), expr="joy" if lt > td else "happy", look=(0.6, 0.3), body=(255, 170, 80), style="curly", skin=(150, 102, 76)); k = pop(prog(lt, td + 0.1, 0.35))
    if k > 0.03:
        lay = Image.new("RGBA", (int(S(400)), int(S(240))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); merged(ld, [PG([(90, 150), (150, 150), (80, 226)], WHITE)], 7); ld.rounded_rectangle([S(14), S(14), S(384), S(166)], radius=S(56), fill=WHITE, outline=INK, width=int(S(7))); ld.polygon([(S(96), S(140)), (S(146), S(140)), (S(92), S(200))], fill=WHITE); text_center(ld, 199, 90, "GOOD DOG?", 58); paste_scaled(img, lay, 440, 860, k)
    cam_move(lt, [(0, 555, 1040, 1.1), (4.6, 540, 1050, 1.2)]); tag(lt, 350, "NOT A DOG", 128, YEL, at=td + 0.75, rot=-3); return img


def s7(t, lt): return beats(t, lt, [(0, _s7a), (Q(7, "People"), _s7b)])


def _s8a(t, lt):
    img, d = field(t); shadow(d, 470, 1392, 260, 26, SG); draw_wolf(d, 450, 1390, 2.15, 1, t, open_=blink(t, 71), collar=COL, look=(0.6, 0)); hx, hy = 535, 960; q = (t * 0.7) % 1
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1; r = 40 + 150 * u; w = int(S(9 * math.sin(math.pi * u)))
        if w > 1: d.arc([S(hx - r), S(hy - r), S(hx + r), S(hy + r)], 200, 340, fill=(90, 170, 240), width=w)
    tall(d, t, 1590, 40); cam_move(lt, [(0, 540, 1040, 1.1), (2.6, 530, 1050, 1.22)]); tag(lt, 350, "TRACKING COLLAR", 108, WHITE, at=0.25); return img


def _s8b(t, lt):
    img, d = field(t, "dawn"); u = ease_in_out(prog(lt, 0.1, 2.0)); draw_wolf(d, 260 + 240 * u, 1240, 1.0, 1, t, walk=0.8 * (1 - prog(lt, 1.8, 0.3)), phase=lt * 8, collar=COL, open_=blink(t, 73)); draw_camera_trap(d, 780, 1400, 1.7, t); tall(d, t, 1590, 40); cam_move(lt, [(0, 550, 1080, 1.12), (3, 565, 1090, 1.22)]); tag(lt, 350, "CAMERAS ON WATCH", 104, YEL, at=0.1, rot=2); return img


def _s8c(t, lt):
    img, d = field(t, "dusk"); E(d, 560, 1120, 0, 0, SG, 0); glow(img, 560, 860, 230, (255, 226, 170), 120); d = ImageDraw.Draw(img); shadow(d, 330, 1392, 230, 24, (120, 110, 80)); shadow(d, 790, 1392, 230, 24, (120, 110, 80)); draw_wolf(d, 300, 1390, 1.55, 1, t, open_=blink(t, 74), collar=COL, expr="joy" if lt > 1.4 else "happy"); cecilia(d, 825, 1390, 1.5, -1, t, open_=blink(t, 75), expr="joy" if lt > 1.4 else "happy"); k = pop(prog(lt, 0.5, 0.45)); draw_heart(d, 560, 850 - 10 * math.sin(t * 3), 82 * k) if k > 0.03 else None; tall(d, t, 1590, 40)
    cam_move(lt, [(0, 560, 1060, 1.08), (4, 560, 1050, 1.17)]); tag(lt, 350, "A FAMILY, MAYBE?", 112, PINK, at=0.3, rot=-2); return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "and cameras"), _s8b), (Q(8, "One day"), _s8c)])


def s9(t, lt):
    img, d = field(t, "dawn"); shadow(d, 590, 1372, 330, 30, SG); draw_wolf(d, 590 - 60 * ease_in_out(prog(lt, 0.4, 2)), 1370, 2.35, 1, t, open_=blink(t, 1), collar=COL, expr="joy" if lt < 1 else "happy"); tall(d, t); motes(d, t, 4, 14, (0, 600, 1080, 1300), (255, 250, 214)); cam_move(lt, [(0, 590, 1040, 1.26), (2.6, 540, 1060, 1.14)]); follow_tags(lt); return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.3, mids=[(4, [(0.0, "rest", "surprised"), (2.4, "point", "happy"), (4.6, "cheer", "excited")], {}), (6, [(0.0, "rest", "thinking"), (3.0, "cheer", "excited")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.2, "pop"), (a[1] + .4, "pop"), (a[1] + Q(1, "He's a") + .6, "tick"), (a[1] + Q(1, "with very") + .5, "boing"), (a[2] + .5, "tick"), (a[2] + Q(2, "smell") + .7, "boing"), (a[3] + .4, "pop"), (a[3] + Q(3, "and later"), "pop"), (a[4] + .3, "tick"),
           (a[4] + Q(4, "with his") + .3, "pop"), (a[5] + .6, "pop"), (a[5] + Q(5, "plants"), "tick"), (a[5] + Q(5, "wildlife"), "pop"), (a[6] + Q(6, "Rud") + .3, "sparkle"), (a[7] + Q(7, "Cec"), "pop"), (a[7] + Q(7, "thought") + .8, "boing"),
           (a[8] + .4, "pop"), (a[8] + Q(8, "One day") + .6, "sparkle"), (a[9] + .2, "pop")]
    run2("ep045", "maned_wolf_ruda_release", LINES, SCENES, sfx=SFX, seed=45, mascot=MASCOT)
