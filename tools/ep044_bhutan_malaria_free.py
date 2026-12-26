"""Episode 044: WHO certifies Bhutan malaria-free (Dec 16, 2026).
Sources: WHO South-East Asia (Dec 16, 2026), UN News (Dec 16, 2026). Refs: refs/episodes/ep044.md"""
from cast_bhutan import *
from cast_health import draw_token
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, motes, rnd, beats, shadow
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep044.txt").read().strip().split("\n")
Q = cues("ep044", LINES)
SG = (128, 178, 96)


def valley(t, kind="day", clouds=True):
    img = himalaya_bg(kind).copy(); d = ImageDraw.Draw(img)
    if clouds and kind != "dim": draw_clouds(d, t)
    return img, d


def mixvalley(t, u):   # dim -> day
    if u <= 0: return valley(t, "dim")
    if u >= 1: return valley(t)
    img = Image.blend(himalaya_bg("dim"), himalaya_bg("day"), u); return img, ImageDraw.Draw(img)


def swarm(d, t, n=9, away=0.0, seed=5):
    for i in range(n):
        x = 170 + 760 * rnd(seed, i); y = 560 + 420 * rnd(seed + 1, i); s = 0.42 + 0.35 * rnd(seed + 2, i); f = 1 if i % 2 else -1
        px = x + 46 * math.sin(t * 1.7 + i * 1.9) + away * (900 + 200 * i) * (1 if x > 540 else -1); py = y + 34 * math.sin(t * 2.6 + i * 2.7) - away * 260
        if -120 < px < 1200: draw_mosquito(d, px, py, s, f if away == 0 else (1 if x > 540 else -1), t + i, blink(t, 20 + i), "happy", ang=0.12 * math.sin(t * 2 + i))


def s0(t, lt):
    img, d = valley(t, "dim"); draw_dzong(d, 640, 1230, 1.1); swarm(d, t, 8)
    draw_mosquito(d, 560 + 20 * math.sin(t * 1.9), 1120 + 22 * math.sin(t * 2.7), 2.5, 1, t, blink(t, 1), "happy", look=(0.2, 0.0), ang=0.05 * math.sin(t * 2.2))
    cam_move(lt, [(0, 555, 1000, 1.08), (5.4, 565, 1020, 1.26)])
    tag(lt, 350, "~40,000 CASES", 116, PINK, at=-0.3, rot=-3); tag(lt, 500, "IN ONE YEAR: 1994", 76, WHITE, at=Q(0, "in 1994") - 0.1, rot=2); return img


def _s1a(t, lt):
    u = ease_in_out(prog(lt, 0.1, 1.1)); img, d = mixvalley(t, u); draw_dzong(d, 640, 1230, 1.1); swarm(d, t, 8, ease_in(prog(lt, 0.1, 1.2))); x = 560 - 900 * ease_in(prog(lt, 0.45, 1.3))
    draw_mosquito(d, x, 1100 - 330 * ease_in_out(prog(lt, 0.3, 0.9)) + 16 * math.sin(t * 6), 2.2, 1 if lt < 0.4 else -1, t, 1, "wow" if lt < 0.5 else "sad", bag=(250, 170, 80)); cam_move(lt, [(0, 560, 1020, 1.2), (2, 560, 1010, 1.05)]); tag(lt, 350, "NOT ANYMORE!", 124, YEL, at=0.05, rot=3); return img


def ease_in(u): return u * u


def certificate(img, x, y, w, k, t, line="BHUTAN", stamp=1.0):
    if k <= 0.02: return
    h = w * 0.72; lay = Image.new("RGBA", (int(S(w + 60)), int(S(h + 130))), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); d.rounded_rectangle([S(22), S(28), S(w + 32), S(h + 36)], radius=S(18), fill=INK); d.rounded_rectangle([S(14), S(14), S(w + 14), S(h + 14)], radius=S(18), fill=(255, 252, 240), outline=INK, width=int(S(8))); d.rounded_rectangle([S(34), S(34), S(w - 6), S(h - 6)], radius=S(10), outline=(250, 200, 80), width=int(S(7)))
    c = 14 + w / 2; text_center(d, c, 14 + h * 0.24, line, w * 0.12); text_center(d, c, 14 + h * 0.47, "MALARIA-FREE", w * 0.105, fill=(38, 160, 86)); LN(d, [(c - w * 0.3, 14 + h * 0.63), (c + w * 0.3, 14 + h * 0.63)], (206, 206, 214), 8)
    if stamp > 0.02:
        sx, sy, r = c + w * 0.3, 14 + h * 0.86, w * 0.1 * stamp
        for a in (-0.4, 0.4): poly(d, [(sx - 10 + a * 20, sy), (sx + a * 60 - 18, sy + r * 2.1), (sx + a * 60, sy + r * 1.75), (sx + a * 60 + 18, sy + r * 2.1), (sx + 10 + a * 20, sy)], (232, 80, 92), 4)
        poly(d, [(sx + r * (1.08 if j % 2 else 0.9) * math.cos(j * math.pi / 12), sy + r * (1.08 if j % 2 else 0.9) * math.sin(j * math.pi / 12)) for j in range(24)], (250, 200, 80), 5); LN(d, [(sx - r * 0.4, sy), (sx - r * 0.1, sy + r * 0.32), (sx + r * 0.45, sy - r * 0.35)], (38, 160, 86), 12)
    paste_scaled(img, lay, x, y, k, rot=1.4 * math.sin(t * 1.7))


def _s1b(t, lt):
    img, d = valley(t); draw_flags(d, -30, 560, 1110, 620, t); th = Q(1, "certified") - Q(1, "This"); shadow(d, 300, 1392, 200, 24, SG); shadow(d, 830, 1392, 200, 24, SG)
    certificate(img, 565, 850, 560, pop(prog(lt, 0.2, 0.45)), t, stamp=pop(prog(lt, th, 0.35))); d = ImageDraw.Draw(img); up = lt > th
    for x, f, p, sd in ((330, 1, GHO, 11), (800, -1, KIRA, 12)): j = 30 * max(0, math.sin(lt * 7 + sd)) * up; folk(d, x, 1390 - j, 1.7, f, t + sd, hands=CHEER if up else ((0.45, 1.9), (0.3, 0.95)), open_=blink(t, sd), expr="joy" if up else "happy", look=(0.4, -0.5), **p)
    burst_confetti(d, lt, th + 0.05, 565, 900, 54); cam_move(lt, [(0, 560, 1000, 1.04), (4.6, 560, 1020, 1.13)]); tag(lt, 340, "OFFICIAL: DEC 2026", 104, WHITE, at=0.35); return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "This"), _s1b)])


def _s2a(t, lt):   # a long uphill road, six milestones
    img, d = valley(t); road = curve((60, 1420), (980, 1330), (470, 1130), 20) + curve((470, 1130), (180, 1040), (720, 960), 16)[1:]; n = len(road)
    for w, c in ((66, INK), (52, (232, 210, 170))): merged(d, [CAP(road, [w * (1 - 0.6 * i / n) for i in range(n)], c)], 0)
    for i in range(7):
        k = pop(prog(lt, 0.15 + 0.2 * i, 0.3)); p = road[int(i * (n - 1) / 6)]; q = 1 - 0.5 * i / 6
        if k > 0.03: LN(d, [p, (p[0], p[1] - 92 * q * k)], INK, 9 * q + 2); poly(d, [(p[0], p[1] - 92 * q * k), (p[0] + 96 * q * k, p[1] - 70 * q * k), (p[0], p[1] - 46 * q * k)], (232, 80, 92) if i < 6 else (61, 190, 110), 5)
    u = ease_in_out(prog(lt, 0.3, 2.2)); j = u * (n - 1); a, b = road[int(j)], road[min(n - 1, int(j) + 1)]; fr = j - int(j); x, y = a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr; folk(d, x, y, 0.95 - 0.5 * u, 1 if b[0] >= a[0] else -1, t, walk=0.9 * (u < 0.99), phase=lt * 9, open_=blink(t, 31), **HW)
    cam_move(lt, [(0, 540, 1100, 1.15), (3, 560, 1060, 1.08)]); tag(lt, 350, "60 YEARS OF WORK", 108, YEL, at=0.15); return img


def _s2b(t, lt):
    img, d = valley(t, "dawn"); shadow(d, 330, 1392, 240, 26, SG); folk(d, 330, 1390, 1.95, 1, t, hands=((0.6, 1.75), REST[1]), open_=blink(t, 33), **GHO2); x0 = 330 + 100; d.rounded_rectangle([S(262), S(1170), S(352), S(1252)], radius=S(10), fill=(150, 104, 70), outline=INK, width=int(S(6))); LN(d, [(290, 1080), (306, 1170)], INK, 10)
    calendar(img, 740, 1060, "PROGRAM BEGINS", "1964", prog(lt, 0.1, 0.5), col=(166, 62, 58), w=430, h=420); d = ImageDraw.Draw(img); motes(d, t, 5, 14, (0, 500, 1080, 1300), (255, 246, 220)); cam_move(lt, [(0, 560, 1060, 1.12), (4, 575, 1070, 1.25)]); tag(lt, 350, "BACK IN 1964", 116, WHITE, at=0.2, rot=2); return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (Q(2, "The country"), _s2b)])


def _s3a(t, lt):
    img, d = plain((250, 224, 226), (240, 190, 196), (246, 210, 214), t); d.rectangle([0, S(1390), SW, SH], fill=(206, 130, 140)); LN(d, [(0, 1390), (1080, 1390)], INK, 7); pts = [(230, 1300), (380, 1250), (520, 1130), (660, 930), (800, 660)]; u = ease_in_out(prog(lt, 0.2, 1.7)); sp = spline(pts, 8); m = 1 + int(u * (len(sp) - 1)); cur = sp[:m + 1]
    LN(d, [(210, 620), (210, 1350), (900, 1350)], INK, 12); poly(d, cur + [(cur[-1][0], 1344), (230, 1344)], (244, 150, 160), 0) if len(cur) > 1 else None; LN(d, cur, (220, 60, 80), 22); e = cur[-1]; draw_mosquito(d, e[0] + 4, e[1] - 78 + 8 * math.sin(t * 5), 1.35, 1, t, blink(t, 41), "joy" if lt > 1.2 else "happy")
    cam_move(lt, [(0, 555, 1030, 1.1), (3, 570, 1000, 1.16)]); tag(lt, 350, "1990s: CASES SOAR", 104, PINK, at=0.25); return img


def _s3b(t, lt):
    img, d = valley(t); x = 480 + 140 * ease_in_out(prog(lt, 0.2, 1.8)); jt = 5 * math.sin(lt * 16) * (1 - prog(lt, 1.6, 0.3)); shadow(d, x - 120, 1392, 380, 30, SG)
    for i, (dx, p) in enumerate(((-215, HW), (-70, GHO))): folk(d, x + dx, 1390, 1.7, 1, t + i, walk=0.7 * (1 - prog(lt, 1.8, 0.3)), phase=lt * 7 + i, hands=((0.75, 1.5), (0.72, 1.3)), open_=blink(t, 43 + i), look=(0.7, 0), **p)
    sx = x + 70; poly(d, [(sx, 990), (sx + 120, 950), (sx + 150, 1010), (sx + 150, 1200), (sx + 60, 1330), (sx, 1290)], (61, 190, 110), 9); LN(d, [(sx + 40, 1130), (sx + 74, 1180), (sx + 124, 1060)], WHITE, 22)
    draw_mosquito(d, sx + 300 + jt, 1110 + 10 * math.sin(t * 5), 1.7, -1, t, 1, "sad"); cam_move(lt, [(0, 560, 1060, 1.12), (3, 590, 1070, 1.2)]); tag(lt, 350, "BHUTAN PUSHED HARDER", 86, WHITE, at=0.2, rot=2); return img


def _s3c(t, lt):
    img, d = plain((222, 246, 230), (180, 226, 196), (204, 238, 214), t); d.rectangle([0, S(1390), SW, SH], fill=(140, 196, 156)); LN(d, [(0, 1390), (1080, 1390)], INK, 7); td = Q(3, "cases fell") - Q(3, "And between"); u = ease_in_out(prog(lt, td - 0.1, 1.3)); base = 1300
    for x, lab, h, c in ((370, "2006", 520, (236, 110, 120)), (740, "2012", 520 - 492 * u, (61, 190, 110))):
        g = ease_out(prog(lt, 0.1 if x < 500 else 0.35, 0.5)); d.rounded_rectangle([S(x - 110), S(base - max(14, h * g)), S(x + 110), S(base)], radius=S(12), fill=c, outline=INK, width=int(S(8))); text_center(d, x, base + 45, lab, 60)
    draw_mosquito(d, 740 + 6 * math.sin(t * 3), base - max(14, 520 - 492 * u) - 90 + 6 * math.sin(t * 5), 1.05, -1, t, blink(t, 47), "wow" if 0.1 < u < 0.9 else ("sad" if u >= 0.9 else "happy")); 
    if u > 0.05: a = u; LN(d, [(515, 760), (515 + 90 * a, 760 + 380 * a)], INK, 26); LN(d, [(515, 760), (515 + 90 * a, 760 + 380 * a)], (61, 190, 110), 15); poly(d, [(515 + 90 * a - 42, 760 + 380 * a - 6), (515 + 90 * a + 34, 760 + 380 * a - 26), (515 + 90 * a + 12, 760 + 380 * a + 46)], (61, 190, 110), 5)
    cam_move(lt, [(0, 555, 1030, 1.06), (6, 555, 1040, 1.14)]); tag(lt, 350, "2006 TO 2012", 104, WHITE, at=0.15, until=td) if lt < td else tag(lt, 350, "DOWN MORE THAN 95%", 92, YEL, at=td + 0.35, rot=-2, after=td); return img


def s3(t, lt): return beats(t, lt, [(0, _s3a), (Q(3, "So Bhutan"), _s3b), (Q(3, "And between"), _s3c)])


def _s4a(t, lt):
    img, d = valley(t)
    for i in range(12):
        q = (t * 1.6 + rnd(51, i)) % 1; y = 900 + 460 * rnd(52, i); ln = 170 * math.sin(math.pi * q)
        if ln > 6: LN(d, [(1080 - 1100 * q, y), (1080 - 1100 * q + ln, y)], (255, 255, 255), 8)
    b = 12 * abs(math.sin(lt * 9)); shadow(d, 520, 1392, 260, 26, SG); n, f = folk(d, 520, 1390 - b, 2.0, 1, t, walk=1.25, phase=lt * 10, hands=((0.62 * math.sin(lt * 10) + 0.1, 1.3), (0.3 - 0.5 * math.sin(lt * 10), 1.3)), open_=blink(t, 53), **HW); d.rounded_rectangle([S(430), S(1130 - b), S(560), S(1230 - b)], radius=S(12), fill=(240, 96, 104), outline=INK, width=int(S(6))); LN(d, [(495, 1150 - b), (495, 1210 - b)], WHITE, 16); LN(d, [(465, 1180 - b), (525, 1180 - b)], WHITE, 16)
    draw_stopwatch(d, 830, 840, 110, (lt * 0.4) % 1); cam_move(lt, [(0, 560, 1050, 1.12), (2.4, 560, 1060, 1.24)]); tag(lt, 350, "THE TRICK: SPEED", 108, YEL, at=0.35, rot=-3); return img


def _s4b(t, lt):
    img = vgrad(SW, SH, (250, 232, 206), (240, 208, 170)).convert("RGBA"); d = ImageDraw.Draw(img); d.rectangle([0, S(1200), SW, SH], fill=(196, 146, 104)); LN(d, [(0, 1200), (1080, 1200)], INK, 7); d.rounded_rectangle([S(170), S(760), S(420), S(970)], radius=S(12), fill=(150, 210, 246), outline=INK, width=int(S(8))); a = lt * 0.35; E(d, 230 + 110 * clamp(a), 850 - 40 * math.sin(math.pi * clamp(a)), 34, 34, (255, 214, 80), 5); LN(d, [(295, 764), (295, 966)], INK, 6)
    ts = Q(4, "that very") - Q(4, "free") ; d.rounded_rectangle([S(150), S(1180), S(620), S(1330)], radius=S(20), fill=(240, 130, 110), outline=INK, width=int(S(8))); 
    folk(d, 300, 1330, 1.55, 1, t, hands=((0.45, 1.4), (0.42, 1.2)), open_=blink(t, 55), expr="joy" if lt > ts else "happy", **GHO2); d.rounded_rectangle([S(140), S(1170), S(640), S(1360)], radius=S(24), fill=(120, 170, 220), outline=INK, width=int(S(8))); LN(d, [(160, 1236), (620, 1236)], (160, 200, 240), 14)
    n, _ = folk(d, 820, 1390, 1.9, -1, t, hands=((0.95, 1.5), (0.3, 0.95)), open_=blink(t, 56), **HW); draw_pillpack(d, n[0] - 26, n[1] - 30, 0.8); E(d, n[0], n[1], 20, 20, (224, 172, 128), 6)
    if lt > ts: sparkles(d, t, n[0] - 26, n[1] - 30, 110, 6)
    cam_move(lt, [(0, 555, 1060, 1.1), (4, 545, 1080, 1.22)]); tag(lt, 350, "FREE TREATMENT", 114, GREEN, at=0.1); tag(lt, 500, "SAME DAY", 92, WHITE, at=ts, rot=3); return img


def s4(t, lt): return beats(t, lt, [(0, _s4a), (Q(4, "free") - 0.3, _s4b)])


def s5(t, lt):
    img, d = valley(t); tc = Q(5, "house to") - 0.1; hs = [(250, 1130, 1.05), (560, 1100, 1.0), (870, 1130, 1.05)]; u = prog(lt, tc - 0.5, 3.2) * 2
    for i, (x, y, s) in enumerate(hs):
        op = ease_in_out(prog(u, i - 0.25, 0.25)); draw_house_b(d, x, y, s, door=op)
    for i, (x, y, s) in enumerate(hs):
        k = pop(prog(u, i + 0.02, 0.2))
        if k > 0.03: E(d, x, y - 275 * s, 50 * k, 50 * k, (61, 190, 110), 7); LN(d, [(x - 22 * k, y - 275 * s), (x - 5 * k, y - 275 * s + 18 * k), (x + 25 * k, y - 275 * s - 20 * k)], WHITE, 13 * k)
    st_ = lambda v: math.floor(v) + ease_in_out(clamp((v - math.floor(v)) * 1.35)); px = 210 + 320 * min(2.0, st_(u)) ; mv = (u % 1) < 0.72 and 0 < u < 2; shadow(d, px, 1392, 190, 22, SG)
    n, f = folk(d, px, 1390, 1.55, 1, t, walk=0.9 if mv else 0, phase=lt * 9, hands=((0.5, 1.5), (0.45, 1.25)), open_=blink(t, 61), look=(0.3, -0.5), **HW); poly(d, [(f[0] - 34, f[1] - 60), (f[0] + 44, f[1] - 60), (f[0] + 44, f[1] + 44), (f[0] - 34, f[1] + 44)], (252, 250, 240), 6)
    for i in range(3): LN(d, [(f[0] - 18, f[1] - 36 + 26 * i), (f[0] + 28, f[1] - 36 + 26 * i)], (150, 160, 180), 5)
    cam_move(lt, [(0, 545, 1060, 1.12), (5, 560, 1060, 1.06)]); tag(lt, 350, "WITHIN A DAY OR TWO", 92, WHITE, at=0.35, until=tc) if lt < tc else tag(lt, 350, "HOUSE TO HOUSE", 116, YEL, at=tc, rot=2, after=tc); return img


def _s6a(t, lt):   # border gate gag
    img, d = valley(t); tp = Q(6, "Mosquitoes"); d.rectangle([S(150), S(960), S(390), S(1390)], fill=(250, 246, 236), outline=INK, width=int(S(8))); poly(d, [(110, 966), (270, 850), (430, 966)], BAND, 8); d.rectangle([S(190), S(1030), S(350), S(1200)], fill=(110, 150, 190), outline=INK, width=int(S(6))); d.rounded_rectangle([S(150), S(886 + 60), S(390), S(1000)], radius=S(8), fill=GOLD, outline=INK, width=int(S(6))); text_center(d, 270, 974, "BORDER", 44)
    folk(d, 268, 1330, 1.1, 1, t, open_=blink(t, 71), expr="wow" if lt > tp + 0.6 else "happy", look=(0.7, -0.2), **GHO); d.rectangle([S(154), S(1200), S(386), S(1386)], fill=(250, 246, 236)); LN(d, [(150, 1200), (390, 1200)], INK, 7)
    d.rectangle([S(404), S(1090), S(436), S(1390)], fill=(90, 100, 120), outline=INK, width=int(S(6))); 
    for i in range(6): d.rectangle([S(436 + i * 82), S(1130), S(436 + i * 82 + 82), S(1168)], fill=RED_ if i % 2 == 0 else WHITE)
    d.rectangle([S(436), S(1130), S(928), S(1168)], outline=INK, width=int(S(6)))
    u = ease_in_out(prog(lt, tp + 0.7, 1.3)); mx = 760 - 470 * u * 0 + 0; my = 930 - 330 * math.sin(math.pi * u) * 0.6; mx = 800 - 640 * u; draw_mosquito(d, mx, my + 12 * math.sin(t * 5), 1.6, -1, t, blink(t, 72), "joy" if u > 0.1 else "happy", look=(0.6, 0.2), bag=(250, 170, 80)); k = pop(prog(lt, tp + 0.25, 0.35)) * (1 - prog(lt, tp + 1.0, 0.25))
    if k > 0.03:   # speech-free thought: a passport with a question mark
        lay = Image.new("RGBA", (int(S(190)), int(S(240))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); ld.rounded_rectangle([S(12), S(12), S(172), S(222)], radius=S(14), fill=(70, 90, 160), outline=INK, width=int(S(7))); E(ld, 92, 96, 40, 40, GOLD, 5); text_center(ld, 92, 96, "?", 56); LN(ld, [(50, 172), (134, 172)], GOLD, 9); paste_scaled(img, lay, 590, 760, k, rot=-8)
    cam_move(lt, [(0, 550, 1060, 1.1), (tp + 0.4, 555, 1030, 1.18), (5, 555, 1020, 1.12)]); tag(lt, 350, "ONE MORE HURDLE", 112, WHITE, at=0.2, until=tp - 0.05) if lt < tp - 0.05 else tag(lt, 350, "NO PASSPORT NEEDED", 92, PINK, at=tp + 0.2, rot=2, after=tp - 0.05); return img


RED_ = (232, 80, 92)


def bmap(t, u=1.0, lift=0.0):
    img = vgrad(SW, SH, (206, 232, 214), (176, 212, 190)).convert("RGBA"); d = ImageDraw.Draw(img); poly(d, spline([(-60, 1140), (180, 1190), (420, 1170), (700, 1200), (900, 1160), (1140, 1190), (1140, 1980), (-60, 1980)], 6, True), (250, 190, 120), 8); text_center(d, 560, 1330, "INDIA", 96, fill=(190, 116, 60))
    for i in range(9): x = 60 + i * 125; poly(d, [(x - 60, 640), (x, 540 - 30 * (i % 2)), (x + 60, 640)], (226, 234, 246), 5)
    P = draw_bhutan(d, 560, 940 - lift, 720); text_center(d, 560, 930 - lift, "BHUTAN", 92, fill=(166, 100, 40)); return img, d, P


def _s6b(t, lt):
    img, d, P = bmap(t); so = [P(u, v) for u, v in ((0.0, 0.60), (0.04, 0.80), (0.12, 0.86), (0.24, 0.94), (0.38, 0.88), (0.52, 0.92), (0.66, 0.84), (0.82, 0.90), (0.96, 0.84), (1.0, 0.62))]; sp = spline(so, 6); u = ease_in_out(prog(lt, 0.2, 1.8)); m = max(2, int(u * len(sp)))
    LN(d, sp[:m], (232, 60, 80), 20); e = sp[m - 1]; draw_mosquito(d, e[0], e[1] - 60 + 8 * math.sin(t * 5), 0.85, 1, t, blink(t, 74), "happy"); cam_move(lt, [(0, 560, 960, 1.05), (4, 560, 1000, 1.18)]); tag(lt, 350, "~700 KM SHARED BORDER", 86, WHITE, at=Q(6, "almost 700") - Q(6, "Bhutan") - 0.1); return img


def _s6c(t, lt):
    img, d, P = bmap(t); u = craft.move(lt, 0.05, 0.6, 0, 1, 0.1); xa, xb = -150 + 520 * u, 1230 - 480 * u; c = lt > 0.65
    folk(d, xa, 1410, 1.8, 1, t, hands=((0.98, 1.95), REST[1]) if c else ((0.5, 1.5), REST[1]), open_=blink(t, 75), expr="joy" if c else "happy", **GHO); folk(d, xb, 1410, 1.8, -1, t, hands=((0.98, 1.95), REST[1]) if c else ((0.5, 1.5), REST[1]), open_=blink(t, 76), expr="joy" if c else "happy", outfit="plain", body=(250, 150, 60), pants=(80, 90, 130), hair=(36, 30, 34), skin=(176, 116, 80)); burst_confetti(d, lt, 0.75, 560, 1050, 40)
    cam_move(lt, [(0, 560, 1050, 1.12), (3, 560, 1060, 1.22)]); tag(lt, 350, "TEAM UP!", 134, YEL, at=0.6, rot=-3); return img


def s6(t, lt): return beats(t, lt, [(0, _s6a), (Q(6, "Bhutan"), _s6b), (Q(6, "so the two"), _s6c)])


def s7(t, lt):
    img, d = valley(t, "dawn"); ty = Q(7, "in November") - 0.1; draw_dzong(d, 560, 1100, 0.9); u = ease_in(prog(lt, ty + 0.3, 1.6)); draw_mosquito(d, 800 + 500 * u, 1180 - 420 * u + 12 * math.sin(t * 5), 1.3, 1, t, 1, "sad", bag=(250, 170, 80))
    calendar(img, 480, 1130, "NOVEMBER", "2021", prog(lt, 0.15, 0.5), col=(90, 150, 230), w=400, h=400); cam_move(lt, [(0, 560, 1030, 1.08), (4.6, 540, 1060, 1.24)]); tag(lt, 350, "LAST LOCAL CASE", 116, YEL, at=0.35, rot=2); return img


def _s8a(t, lt):
    img, d = plain((214, 232, 255), (176, 206, 246), (198, 220, 250), t); glow(img, 560, 1000, 380, (255, 255, 255), 110); d = ImageDraw.Draw(img); tk = Q(8, "48") - 0.2; from_ = [(430, 850, 130, 80), (640, 900, 150, 120), (560, 1120, 100, 130), (760, 1130, 90, 70), (380, 1090, 70, 90)]
    E(d, 560, 1000, 350, 350, (112, 190, 240), 10)
    for x, y, a, b in from_: poly(d, spline([(x + a * (0.8 + 0.35 * rnd(81, j + int(x))) * math.cos(j * math.pi / 4), y + b * (0.8 + 0.35 * rnd(82, j + int(y))) * math.sin(j * math.pi / 4)) for j in range(8)], 5, True), (130, 204, 130), 0)
    for i in range(48):
        k = pop(prog(lt, tk + 0.035 * i, 0.25)); r = 40 + 290 * math.sqrt((i + 0.5) / 48); a = i * 2.39996
        if k > 0.03: x, y = 560 + r * math.cos(a), 1000 + r * math.sin(a); E(d, x, y, 20 * k, 20 * k, (61, 190, 110), 4); LN(d, [(x - 9 * k, y), (x - 2 * k, y + 8 * k), (x + 11 * k, y - 8 * k)], WHITE, 6 * k)
    cam_move(lt, [(0, 560, 980, 1.05), (5, 560, 990, 1.15)]); tag(lt, 350, "48 COUNTRIES", 128, WHITE, at=tk); tag(lt, 500, "CERTIFIED MALARIA-FREE", 74, GREEN, at=Q(8, "certified") - 0.1, rot=2); return img


def _s8b(t, lt):
    img, d = plain((255, 236, 214), (250, 206, 170), (253, 224, 196), t); tk = Q(8, "15 million") - Q(8, "And since") - 0.15; cols = [(255, 138, 61), (90, 170, 240), (61, 180, 110), (236, 110, 150), (250, 200, 80)]; sk = [(240, 190, 150), (176, 116, 80), (120, 78, 58), (222, 170, 124)]
    for i in range(45):
        c, r = i % 9, i // 9; k = pop(prog(lt, 0.1 + 0.045 * ((i * 17) % 45), 0.3)); hop = 14 * max(0, math.sin(t * 5 + c * 0.7 + r))
        if k > 0.05: draw_token(d, 175 + c * 96, 800 + r * 128 - hop, 0.62 * k, sk[(i * 7) % 4], cols[(i * 3) % 5])
    if lt > tk:
        k = pop(prog(lt, tk, 0.4)); draw_heart(d, 560, 1050 - 8 * math.sin(t * 4), 230 * k * (1 + 0.03 * math.sin(t * 6)))
        hud(lambda im, k=k: text_center(ImageDraw.Draw(im), 548, 1010, "15M", 130 * max(0.05, min(1.0, k)), fill=WHITE) if k > 0.3 else None)
    cam_move(lt, [(0, 560, 1040, 1.05), (tk, 560, 1040, 1.08), (tk + .8, 560, 1040, 1.12), (8, 560, 1040, 1.16)]); tag(lt, 350, "WORLDWIDE SINCE 2000", 88, WHITE, at=0.2, until=tk) if lt < tk else tag(lt, 350, "15 MILLION LIVES SAVED", 82, YEL, at=tk + 0.1, rot=-2, after=tk); return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "And since"), _s8b)])


def s9(t, lt):
    img, d = valley(t); draw_dzong(d, 640, 1230, 1.1); draw_flags(d, -20, 620, 420, 780, t, 7); draw_flags(d, 800, 760, 1110, 640, t, 6)
    for x, f, p, sd in ((420, 1, GHO, 91), (640, -1, KIRA, 92), (830, -1, HW, 93)): shadow(d, x, 1392, 150, 20, SG); folk(d, x, 1390, 1.35, f, t + sd, hands=((-0.5, 2.15 + 0.14 * math.sin(t * 8 + sd)), REST[1]), open_=blink(t, sd), expr="joy", **p)
    cam_move(lt, [(0, 565, 1020, 1.22), (2.6, 555, 1000, 1.08)]); follow_tags(lt); return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.6, mids=[(3, [(0.0, "rest", "surprised"), (3.2, "point", "excited"), (9.0, "cheer", "excited")], {}), (7, [(0.0, "point", "happy"), (2.4, "wave", "happy")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.2, "pop"), (Q(0, "in 1994"), "tick"), (a[1] + .4, "pop"), (a[1] + Q(1, "certified") + .2, "sparkle"), (a[2] + .6, "tick"), (a[2] + Q(2, "The country") + .3, "pop"), (a[3] + .4, "pop"), (a[3] + Q(3, "So Bhutan") + .4, "tick"), (a[3] + Q(3, "cases fell") + .6, "sparkle"),
           (a[4] + .4, "pop"), (a[4] + Q(4, "that very"), "pop"), (a[5] + Q(5, "house to"), "tick"), (a[6] + .3, "pop"), (a[6] + Q(6, "Mosquitoes") + .5, "boing"), (a[6] + Q(6, "so the two") + .8, "sparkle"), (a[7] + .5, "pop"),
           (a[8] + Q(8, "48"), "pop"), (a[8] + Q(8, "15 million"), "sparkle"), (a[9] + .2, "pop")]
    run2("ep044", "bhutan_malaria_free", LINES, SCENES, sfx=SFX, seed=44, mascot=MASCOT)
