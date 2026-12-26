"""Episode 040: a 150 m2 pebble mosaic uncovered at Mieza, northern Greece, where Aristotle taught Alexander the Great.
Sources: AP via PBS NewsHour (Dec 22, 2026), Archaeology News (Dec 21, 2026), Greek Reporter (Dec 21, 2026). Refs: refs/episodes/ep040.md"""
from cast_mosaic import *
from epcommon import *
import craft
from craft import cam_move, hud, blink, face_at, glow, motes, rnd, beats, shadow
from epkit import run2, REPO

LINES = open(f"{REPO}/tools/scripts/ep040.txt").read().strip().split("\n")
Q = cues("ep040", LINES)
EARTH = (188, 152, 104)


def sweep(img, u, box=(-20, 418, 1100, 1442), brush=True, t=0.0, wob=1.0):
    """earth swept off a floor, with the brush riding the edge."""
    dirt_over(img, box, u)
    if brush and u < 1:
        d = ImageDraw.Draw(img); e = -0.02 + 1.12 * u + 0.12 * max(0.0, (u - 0.85) / 0.15); y = 920 + 170 * math.sin(t * 5.2) * wob
        for i in range(9):
            q = (t * 1.3 + rnd(5, i)) % 1; r = 22 * math.sin(math.pi * q)
            if r > 1: E(d, box[0] + e * 1120 + 30 + 120 * q, y + 90 + (rnd(6, i) - .5) * 170 - 70 * q, r, r * 0.8, (206, 170, 122), 0)
        draw_brush(d, box[0] + e * 1120, y, 2.3, 0.5 + 0.25 * math.cos(t * 5.2))


def topfloor(w=1000, cy=930):
    img = Image.new("RGBA", (SW, SH), (160, 118, 78, 255)); paste_floor(img, 540, cy, w, frame=False); return img


def s0(t, lt):
    img = topfloor(1016); u = 0.30 + 0.16 * ease_in_out(prog(lt, 0, 3.0)); sweep(img, u, t=t + 0.35)
    cam_move(lt, [(0, 540, 950, 1.08), (3.2, 520, 940, 1.18)])
    tag(lt, 340, "WHAT'S UNDER HERE?", 100, YEL, at=-0.3, rot=-3); return img


def digger(d, x, y, s, t, f=1, hands=None, seed=1, **kw):
    a = dict(DIGGER); a.update(kw); return folk(d, x, y, s, f, t, hands=hands or REST, open_=blink(t, seed), **a)


def _s1a(t, lt):
    img = greece_bg().copy(); d = ImageDraw.Draw(img)
    draw_column(d, 860, 1330, 420, 84, True); draw_column(d, 730, 1290, 200, 74, True)
    poly(d, [(330, 1385), (900, 1385), (980, 1500), (250, 1500)], (120, 86, 58), 7); shadow(d, 540, 1372, 230, 30, EARTH)
    n, _ = digger(d, 540, 1370, 1.75, t, 1, ((0.55, 1.55 + 0.12 * math.sin(lt * 5)), (0.3, 0.95)), expr="joy" if lt > 0.9 else "happy"); draw_brush(d, n[0] + 10, n[1] - 8, 0.62, 0.5)
    cam_move(lt, [(0, 560, 1040, 1.1), (2.6, 560, 1080, 1.28)])
    tag(lt, 350, "MIEZA, NORTHERN GREECE", 84, WHITE, at=0.35); return img


def _s1b(t, lt):
    img = hall_bg().copy(); d = ImageDraw.Draw(img); tb = Q(1, "the boy") - Q(1, "This is")
    for x, w in ((390, 260), (770, 230)): E(d, x, 1352, w / 2, 20, (176, 140, 106), 0)
    ex, op = face_at(lt, [(0, "happy"), (tb, "joy"), (tb + 1.4, "happy")], t, 12)
    n, _ = folk(d, 390, 1350, 2.0, 1, t, hands=((0.72, 1.72 + 0.08 * math.sin(lt * 4)), (0.36, 1.2)), open_=blink(t, 11), **ARISTOTLE)
    folk(d, 770, 1350, 1.35, -1, t, hands=(CHEER if False else ((0.34, 1.25), (0.42, 1.2))), expr=ex, open_=op, look=(0.5, -0.4), **ALEX)
    d.rounded_rectangle([S(690), S(1180), S(738), S(1206)], radius=S(5), fill=(250, 236, 200), outline=INK, width=int(S(4)))
    tk = Q(1, "became") - Q(1, "This is") - 0.1; k = pop(prog(lt, tk, 0.4))
    if k > 0.02:   # a crown floats down over the boy
        cy = 978 - 40 * (1 - ease_out(prog(lt, tk, 0.6))) + 5 * math.sin(t * 3); glow(img, 768, cy, 90, (255, 236, 150), 110); d = ImageDraw.Draw(img)
        poly(d, [(768 - 62 * k, cy + 30 * k), (768 - 72 * k, cy - 34 * k), (768 - 32 * k, cy - 4 * k), (768, cy - 50 * k), (768 + 32 * k, cy - 4 * k), (768 + 72 * k, cy - 34 * k), (768 + 62 * k, cy + 30 * k)], (255, 206, 60), 6)
    cam_move(lt, [(0, 540, 1080, 1.18), (tb, 560, 1090, 1.24), (tk + .6, 610, 1100, 1.42), (7, 610, 1100, 1.46)])
    if lt < tb - 0.05: tag(lt, 350, "ARISTOTLE'S SCHOOL", 104, YEL, at=0.3, rot=2, until=tb - 0.05)
    else: tag(lt, 350, "FUTURE ALEXANDER THE GREAT", 74, PINK, at=tb + 0.1)
    return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (Q(1, "This is"), _s1b)])


def _s2a(t, lt):   # cutaway: layers of earth over the floor
    img = greece_bg().copy(); d = ImageDraw.Draw(img); g = 900
    d.rectangle([0, S(g), SW, SH], fill=(196, 152, 100)); wavy_band(d, 1040, 14, 330, 0.2, (172, 126, 82)); wavy_band(d, 1180, 12, 280, 1.4, (146, 104, 70))
    for i in range(70):
        x, y, r = rnd(31, i) * 1080, 940 + rnd(32, i) * 360, 8 + 24 * rnd(33, i) ** 2; poly(d, [(x + r * math.cos(a + i) * (0.8 + 0.3 * rnd(34, i + k_)), y + r * 0.8 * math.sin(a + i)) for k_, a in enumerate([j * 1.05 for j in range(6)])], [(206, 188, 160), (150, 112, 80), (222, 178, 124)][i % 3], 3 if r > 16 else 0)
    LN(d, [(0, g), (1080, g)], INK, 7)
    dep = 385 * ease_in_out(prog(lt, 0.2, 2.6)); poly(d, [(330, g - 4), (800, g - 4), (760, g + dep), (370, g + dep)], (112, 80, 56), 0) if dep > 4 else None
    for i in range(54):   # the mosaic edge at the bottom of the pit
        E(d, 10 + i * 20.4, 1330, 11, 15, [OW, RD, YL, GR][i % 4], 3)
    d.rectangle([0, S(1348), SW, SH], fill=(120, 88, 62))
    fy = g + dep; dg = math.sin(lt * 9); n, _ = digger(d, 520, fy + 2, 1.35, t, 1, ((0.5, 1.15 + 0.22 * dg), (0.55, 0.95 + 0.2 * dg)), expr="happy" if lt < 2.6 else "wow", look=(0.5, 0.8))
    LN(d, [(n[0] - 30, n[1] - 96), (n[0] + 38, n[1] + 92)], INK, 19); LN(d, [(n[0] - 30, n[1] - 96), (n[0] + 38, n[1] + 92)], (190, 140, 90), 11); poly(d, [(n[0] + 18, n[1] + 82), (n[0] + 62, n[1] + 78), (n[0] + 56, n[1] + 146), (n[0] + 34, n[1] + 150)], (186, 196, 210), 5); E(d, n[0], n[1], 14, 14, DIGGER.get("skin", (240, 190, 150)), 5)
    for i in range(8):
        q = (lt * 1.1 + rnd(36, i)) % 1; r = 13 * math.sin(math.pi * q)
        if r > 1 and lt < 2.9: E(d, 640 + 170 * q + 30 * rnd(37, i), fy - 60 - 330 * q * (1 - q) * 2 - 40 * rnd(38, i), r, r, (150, 106, 72), 3)
    cam_move(lt, [(0, 550, 860, 1.12), (2.8, 550, 1050, 1.25)])
    tag(lt, 340, "DEEP EARTH + RUBBLE", 92, WHITE, at=0.3); return img


def _s2b(t, lt):
    img = topfloor(); u = ease_in_out(prog(lt, -0.1, 2.0)); sweep(img, u, t=t, wob=1 - u)
    if u > 0.8: motes(ImageDraw.Draw(img), t, 7, 16, (0, 420, 1080, 1500), (255, 246, 214), 22)
    cam_move(lt, [(0, 540, 940, 1.35), (2.4, 540, 960, 1.02)]); tag(lt, 330, "A GIANT MOSAIC!", 116, YEL, at=1.0, rot=3); return img


def macroshot(cx, cy, w, size=1240, y=960):
    """pebble close-up filling the whole frame; w design units span `size` px."""
    m = macro(cx, cy, w * 1920 / size, SH); img = Image.new("RGBA", (SW, SH), (44, 44, 54, 255)); x = (m.width - SW) // 2
    img.alpha_composite(m.crop((x, 0, x + SW, SH)), (0, 0)); return img


def _s2c(t, lt):
    img = macroshot(560, 400, 300, 1920); cam_move(lt, [(0, 470, 900, 1.55), (3, 600, 1010, 1.4)]); tag(lt, 350, "THOUSANDS OF PEBBLES", 88, WHITE, at=0.2); return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (Q(2, "they uncovered"), _s2b), (Q(2, "made of") + 0.1, _s2c)])


def _s3a(t, lt):
    img = greece_bg().copy(); d = ImageDraw.Draw(img); d.rectangle([0, S(1040), SW, SH], fill=(200, 160, 110)); persp_floor(img, 1000, 1400, 330, 760, 110, 980); d = ImageDraw.Draw(img)
    digger(d, 340, 1080, 0.62, t, 1, ((0.5, 1.5), (0.3, 0.95))); digger(d, 760, 1090, 0.62, t, -1, CHEER, 4, body=(120, 170, 220), style="short", hat=None); digger(d, 560, 1050, 0.55, t, 1, REST, 6, body=(230, 130, 90), style="bun", hat=None)
    a = ease_out(prog(lt, 0.4, 0.9))
    if a > 0:   # measuring tape along the near edge
        LN(d, [(110, 1432), (110 + 870 * a, 1432)], INK, 24); LN(d, [(110, 1432), (110 + 870 * a, 1432)], YEL, 14)
        for i in range(int(20 * a)): LN(d, [(124 + i * 44, 1426), (124 + i * 44, 1438)], INK, 4)
    cam_move(lt, [(0, 540, 1080, 1.05), (4, 545, 1130, 1.18)]); tag(lt, 350, "150 SQUARE METERS", 104, YEL, at=Q(3, "150") - 0.1); return img


def _s3b(t, lt):
    img = topfloor(); d = ImageDraw.Draw(img)
    for i, (x, y) in enumerate(((200, 690), (520, 610), (860, 720), (250, 1150), (600, 1230), (860, 1110))):
        k = pop(prog(lt, 0.15 + 0.1 * i, 0.3))
        if k > 0.02:   # little visitors for scale
            shadow(d, x, y + 70, 74 * k, 16, (40, 42, 56)); folk(d, x, y + 70, 0.62 * k, 1 if x < 540 else -1, t + i, body=[(255, 138, 61), (90, 170, 255), (61, 190, 110), (255, 110, 150), (250, 214, 90), (170, 130, 230)][i], style=["short", "long", "bun", "curly", "short", "long"][i], skin=[(240, 190, 150), (160, 108, 78)][i % 2], hands=CHEER if (i + int(lt * 0.5)) % 7 == 0 and False else REST, look=(0.3, 0.9), open_=blink(t, 31 + i))
    cam_move(lt, [(0, 540, 950, 1.02), (3, 540, 940, 1.12)]); tag(lt, 350, "ABOUT 1,600 SQ FT OF ART", 80, WHITE, at=0.2, rot=2); return img


def s3(t, lt): return beats(t, lt, [(0, _s3a), (Q(3, "That's"), _s3b)])


def _s4a(t, lt):
    img = macroshot(750, 750, 420, 1500); cam_move(lt, [(0, 540, 960, 1.35), (2.6, 540, 960, 1.12)]); tag(lt, 340, "ONE BIG WHITE FLOWER", 92, WHITE, at=0.5); return img


FL = [("LILIES", "Lilies", 1), ("ROSES", "roses", 2), ("IRISES", "irises", 3), ("DAFFODILS", "daffodils", 4)]
ANG = {"LILIES": math.pi / 8, "ROSES": 3 * math.pi / 8, "IRISES": 5 * math.pi / 8, "DAFFODILS": 7 * math.pi / 8}


def _s4b(t, lt):
    img = Image.new("RGBA", (SW, SH), (54, 56, 70, 255)); d = ImageDraw.Draw(img); base = Q(4, "Lilies")
    for i in range(60): E(d, rnd(51, i) * 1080, rnd(52, i) * 1920, 9, 7, (66, 70, 86), 0)
    for i, (nm, w, _) in enumerate(FL):
        k = pop(prog(lt, Q(4, w) - base + 0.02, 0.35))
        if k < 0.02: continue
        a = ANG[nm]; m = macro(int(750 + 375 * math.cos(a)), int(750 + 375 * math.sin(a)), 180, int(S(370))); x, y = 330 + (i % 2) * 420, 760 + (i // 2) * 440
        lay = Image.new("RGBA", (m.width + 60, m.height + 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); ld.rounded_rectangle([14, 20, m.width + 54, m.height + 58], radius=30, fill=INK); ld.rounded_rectangle([8, 8, m.width + 46, m.height + 46], radius=30, fill=(244, 232, 206), outline=INK, width=12); lay.alpha_composite(m, (27, 27))
        paste_scaled(img, lay, x, y, k, rot=(-3, 2, 3, -2)[i])
        if k > 0.6: hud(lambda im, x=x, y=y, nm=nm, k=k: sticker(im, 540 + (x - 540) * 1.0, y + 188, nm, 44, YEL, scale=min(1, k)))
    cam_move(lt, [(0, 540, 960, 1.0), (4.5, 540, 960, 1.01)]); return img


def _s4c(t, lt):
    img = topfloor(); u = prog(lt, 0.25, 1.1); d = ImageDraw.Draw(img); k = 1000 / 1500
    if u > 0:   # the double border lights up around the circle
        R = 566 * k; d.arc([S(540 - R), S(930 - R), S(540 + R), S(930 + R)], -90, -90 + 360 * ease_in_out(u), fill=(255, 226, 90), width=int(S(16 + 4 * math.sin(t * 6)) * (1 if u < 1 else max(0.25, 1 - (lt - 1.35) * 1.4))))
    cam_move(lt, [(0, 540, 940, 1.18), (3, 540, 950, 1.03)]); tag(lt, 330, "DOUBLE GREEK KEY", 104, YEL, at=0.4, rot=2); return img


def s4(t, lt): return beats(t, lt, [(0, _s4a), (Q(4, "Lilies") - 0.05, _s4b), (Q(4, "inside"), _s4c)])


def _s5a(t, lt):
    img = topfloor(); d = ImageDraw.Draw(img); k = 1000 / 1500
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        u = ease_out(prog(lt, 0.2 + 0.28 * i, 0.35)); r = 118 + 60 * (1 - u) + 4 * math.sin(t * 5 + i)
        if u > 0: x, y = 540 + sx * 566 * k, 930 + (sy * 556 - 12) * k; d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], outline=(255, 226, 90), width=int(S(11 * u)))
    cam_move(lt, [(0, 540, 960, 1.0), (2.2, 540, 950, 1.03)]); tag(lt, 330, "4 CORNERS, 4 FIGURES", 90, WHITE, at=0.2); return img


def _s5b(t, lt):
    img = macroshot(750 + 566, 750 - 568, 300, 1300, 980); cam_move(lt, [(0, 540, 960, 1.1), (3, 540, 990, 1.3)]); tag(lt, 340, "HALF WOMAN, HALF FLOWER", 78, PINK, at=0.25, rot=2); return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (Q(5, "half woman") - 0.15, _s5b)])


def _s6a(t, lt):
    img, d = plain((250, 232, 204), (236, 204, 164), (246, 222, 190), t); d.rectangle([0, S(1380), SW, SH], fill=(206, 160, 114)); LN(d, [(0, 1380), (1080, 1380)], INK, 7)
    for i, (nm, col, x, y) in enumerate((("gray", GR, 350, 1000), ("white", OW, 750, 1000), ("red", RD, 350, 1370), ("yellow", YL, 750, 1370))):
        t0 = Q(6, nm) - Q(6, "gray") + 0.12
        for j in range(26):
            row = 0 if j < 9 else 1 if j < 16 else 2 if j < 22 else 3; n = (9, 7, 6, 4)[row]; q = j - (0, 9, 16, 22)[row]; px = x + (q - (n - 1) / 2) * 33 + 6 * (rnd(61, j) - .5); py = y - 16 - row * 25
            u = prog(lt, t0 + 0.012 * j, 0.32); 
            if u > 0: E(d, px, py - 420 * (1 - u * u), 20 * min(1, u * 4), 16 * min(1, u * 4), tint(col, 0.86 + 0.26 * rnd(62, j + i * 30)), 4)
        if i < 2: d.rounded_rectangle([S(x - 175), S(y - 2), S(x + 175), S(y + 26)], radius=S(8), fill=(176, 126, 84), outline=INK, width=int(S(6)))
        if lt > t0 + 0.2: hud(lambda im, x=x, y=y, nm=nm, a=t0 + 0.2, lt=lt: sticker(im, x, y - 160, nm.upper(), 52, WHITE, scale=pop(prog(lt, a, 0.3))))
    cam_move(lt, [(0, 550, 1000, 1.0), (4.5, 550, 1000, 1.01)]); return img


def _s6z(t, lt):   # an ancient artisan sets a pebble into a flower on the bench
    img = hall_bg().copy(); d = ImageDraw.Draw(img); E(d, 360, 1380, 170, 22, (170, 134, 102), 0); p = 0.5 - 0.5 * math.cos(lt * 5.0)
    n, _ = folk(d, 370, 1378, 1.95, 1, t, hands=((0.98, 1.36 - 0.16 * p), (0.8, 1.05)), outfit="robe", body=(206, 120, 80), trim=(250, 226, 170), style="curly", hair=(50, 38, 36), open_=blink(t, 61), look=(0.5, 0.7))
    a = ANG["ROSES"]; m = macro(int(750 + 375 * math.cos(a)), int(750 + 375 * math.sin(a)), 180, int(S(360))); x0, y0 = 505, 1130
    d.rounded_rectangle([S(x0 - 30), S(y0 + 60), S(x0 + 420), S(1385)], radius=S(12), fill=(150, 104, 70), outline=INK, width=int(S(7))); d.rounded_rectangle([S(x0 - 14), S(y0 - 14), S(x0 + 404), S(y0 + 210)], radius=S(12), fill=(214, 196, 160), outline=INK, width=int(S(7)))
    img.alpha_composite(m.resize((int(S(390)), int(S(196)))), (int(S(x0)), int(S(y0)))); d = ImageDraw.Draw(img); E(d, n[0] + 8, n[1] + 24, 20, 15, YL, 5); E(d, n[0], n[1], 21, 21, (240, 190, 150), 6)
    cam_move(lt, [(0, 560, 1090, 1.3), (2.6, 570, 1110, 1.42)]); tag(lt, 350, "ANCIENT ARTISTS AT WORK", 80, WHITE, at=0.2); return img


def _s6b(t, lt):   # light and shadow on a rose
    a = ANG["ROSES"]; img = macroshot(int(750 + 375 * math.cos(a)), int(750 + 375 * math.sin(a)), 190, 1250); u = ease_in_out(prog(lt, 0.1, 1.5))
    lay = Image.new("RGBA", img.size, (20, 20, 50, 0)); ld = ImageDraw.Draw(lay); x = -700 + 1300 * u; ld.polygon([(S(x), 0), (S(x + 620), 0), (S(x + 120), SH), (S(x - 500), SH)], fill=(20, 20, 50, 80)); img.alpha_composite(lay)
    cam_move(lt, [(0, 540, 960, 1.1), (2.6, 540, 960, 1.25)]); tag(lt, 340, "LIGHT + SHADOW", 112, YEL, at=0.2, rot=2); return img


def _s6c(t, lt):
    img = greece_bg().copy(); d = ImageDraw.Draw(img); shadow(d, 420, 1372, 250, 30, EARTH)
    n, f = digger(d, 420, 1370, 1.9, t, 1, ((0.62, 1.55), (0.3, 0.95)), 21, expr="joy" if lt > 0.8 else "happy")
    # a paint bucket gets a gentle red cross; a pebble is held up instead
    bx, by = 790, 1370; d.rounded_rectangle([S(bx - 90), S(by - 170), S(bx + 90), S(by)], radius=S(12), fill=(206, 214, 228), outline=INK, width=int(S(7))); E(d, bx, by - 170, 90, 24, (90, 170, 255), 7)
    u = prog(lt, 0.3, 0.3)
    if u > 0: LN(d, [(bx - 100, by - 200), (bx - 100 + 200 * min(1, 2 * u), by - 200 + 210 * min(1, 2 * u))], (232, 70, 80), 24); 
    if u > 0.5: LN(d, [(bx + 100, by - 200), (bx + 100 - 400 * (u - 0.5), by - 200 + 420 * (u - 0.5))], (232, 70, 80), 24)
    E(d, n[0] + 14, n[1] - 34, 36, 28, RD, 6); E(d, n[0] + 4, n[1] - 44, 10, 7, (230, 140, 124), 0)
    if lt > 0.9: sparkles(d, t, n[0] + 14, n[1] - 34, 80, 5)
    cam_move(lt, [(0, 570, 1090, 1.25), (2.5, 560, 1090, 1.36)]); tag(lt, 350, "NO PAINT. JUST STONES.", 84, WHITE, at=0.1); return img


def s6(t, lt): return beats(t, lt, [(0, _s6z), (Q(6, "gray") - 0.2, _s6a), (Q(6, "to create"), _s6b), (Q(6, "No paint") - 0.05, _s6c)])


def _s7a(t, lt):   # plan view: couches around the walls
    img = Image.new("RGBA", (SW, SH), (226, 190, 150, 255)); d = ImageDraw.Draw(img); cx, cy, W2 = 550, 960, 410
    d.rectangle([S(cx - W2 - 30), S(cy - W2 - 30), S(cx + W2 + 30), S(cy + W2 + 30)], fill=(246, 232, 206), outline=INK, width=int(S(10))); paste_floor(img, cx, cy, 560); d = ImageDraw.Draw(img)
    pos = [(cx - 330 + 132 * i, cy - W2 + 22, 0) for i in range(6)] + [(cx + W2 - 22, cy - 330 + 132 * i, 1) for i in range(6)] + [(cx + 330 - 132 * i, cy + W2 - 22, 0) for i in range(6)] + [(cx - W2 + 22, cy + 330 - 132 * i, 1) for i in range(6)]
    t0 = Q(7, "with room") - 0.1; n = 0
    for i, (x, y, v) in enumerate(pos):
        k = pop(prog(lt, t0 + 0.05 * i, 0.25)); n += k > 0.5
        if k > 0.02: w, h = (28, 56) if v else (56, 28); d.rounded_rectangle([S(x - w * k), S(y - h * k), S(x + w * k), S(y + h * k)], radius=S(10), fill=[(214, 80, 80), (232, 150, 70), (120, 110, 190)][i % 3], outline=INK, width=int(S(5))); E(d, x - (0 if v else 34 * k), y - (34 * k if v else 0), 13 * k, 13 * k, (255, 240, 210), 3)
    cam_move(lt, [(0, cx, cy, 1.12), (3.6, cx, cy, 1.0)])
    tag(lt, 330, "THE BANQUET HALL", 104, WHITE, at=0.2, until=t0) if lt < t0 else tag(lt, 330, f"{max(2, n)} COUCHES", 120, YEL, at=t0 - 0.2, rot=2, after=t0); return img


def _s7b(t, lt):
    img = hall_bg().copy(); d = ImageDraw.Draw(img); tb = Q(7, "had it built") - Q(7, "Alexander's")
    for x, f, c in ((205, 1, (120, 110, 190)), (905, -1, (232, 150, 70))): draw_couch(d, x, 1130, 1.0, f, c)
    folk(d, 215, 1095, 0.8, 1, t, hands=CHEER if lt > tb else REST, open_=blink(t, 71), **ARISTOTLE); folk(d, 890, 1095, 0.72, -1, t, hands=CHEER if lt > tb else REST, open_=blink(t, 72), expr="joy" if lt > tb else "happy", **ALEX)
    E(d, 560, 1380, 200, 26, (170, 134, 102), 0); u = ease_in_out(prog(lt, tb, 0.35))
    n, _ = folk(d, 560, 1378, 2.15, 1, t, hands=((-0.05 - 0.45 * u, 0.93 + 1.25 * u), (0.3 + 0.35 * u, 0.95 + 1.2 * u)), open_=blink(t, 73), expr="joy" if lt > tb else "happy", **PHILIP)
    hx, hy = 571, 1378 - 2.42 * 215; poly(d, [(hx - 64, hy + 14), (hx - 70, hy - 48), (hx - 34, hy - 18), (hx, hy - 64), (hx + 34, hy - 18), (hx + 70, hy - 48), (hx + 64, hy + 14)], (255, 206, 60), 6)
    burst_confetti(d, lt, tb + 0.15, 560, 860, 50)
    cam_move(lt, [(0, 550, 1080, 1.3), (tb, 550, 1070, 1.2), (6, 550, 1060, 1.12)])
    tag(lt, 340, "KING PHILIP, HIS DAD", 92, PINK, at=0.25, until=tb) if lt < tb else tag(lt, 340, "PARTY TIME!", 122, YEL, at=tb, rot=3, after=tb); return img


def s7(t, lt): return beats(t, lt, [(0, _s7a), (Q(7, "Alexander's"), _s7b)])


def _s8a(t, lt):
    th = Q(8, "half"); img = topfloor(); u = 0.16 + 0.31 * ease_in_out(prog(lt, 0.0, th + 0.2)); sweep(img, u, t=t, wob=1 if lt < th else max(0.25, 1 - (lt - th)))
    cam_move(lt, [(0, 540, 940, 1.12), (5, 540, 960, 1.0)]); tag(lt, 330, "ONLY ~HALF CLEANED", 98, WHITE, at=th - 0.1); return img


def _s8b(t, lt):
    img = greece_bg().copy(); d = ImageDraw.Draw(img); persp_floor(img, 1090, 1400, 420, 860, 330, 1010); lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    pull = ease_in_out(prog(lt, 1.0, 0.9)) * 0.32   # a cloth covers the right half; its corner lifts for a peek
    poly(ld, spline([(650 + 260 * pull, 1085), (870, 1082), (1030, 1405), (690 + 330 * pull, 1410), (668 + 290 * pull, 1250)], 3, True), (120, 160, 210), 7)
    for i in range(3): LN(ld, [(740 + 60 * i + 120 * pull, 1110 + 20 * i), (770 + 70 * i + 110 * pull, 1370)], (98, 138, 190), 6)
    img.alpha_composite(lay); d = ImageDraw.Draw(img); shadow(d, 300, 1392, 220, 28, EARTH)
    digger(d, 300, 1390, 1.7, t, 1, ((0.6, 1.6 + 0.1 * math.sin(lt * 6)), (0.3, 0.95)), 81, expr="joy" if lt > 1 else "happy")
    calendar(img, 650, 830, "DIG", "2027", prog(lt, 0.3, 0.5), col=(61, 190, 110), w=290, h=290) if False else None
    if lt > 1.4: sparkles(d, t, 690, 1230, 120, 6)
    cam_move(lt, [(0, 560, 1090, 1.12), (3.5, 570, 1130, 1.24)]); tag(lt, 350, "BIG REVEAL: NEXT SEASON", 80, YEL, at=0.35, rot=2); return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (Q(8, "The rest"), _s8b)])


def s9(t, lt):
    img = topfloor(1016); sweep(img, 0.52 - 0.06 * ease_in_out(prog(lt, 0.4, 2.2)), t=t)
    cam_move(lt, [(0, 520, 940, 1.18), (2.8, 540, 950, 1.08)]); follow_tags(lt); return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, intro_out=starts[1] + 1.8, mids=[(3, [(0.0, "point", "excited"), (3.6, "rest", "surprised"), (5.0, "cheer", "excited")], {}),
                                                                      (6, [(0.0, "point", "happy"), (4.6, "rest", "thinking"), (6.0, "cheer", "excited")], {})])


if __name__ == "__main__":
    a = Q.starts
    SFX = [(0.2, "pop"), (a[1] + .5, "pop"), (a[1] + Q(1, "became"), "sparkle"), (a[2] + .5, "tick"), (a[2] + Q(2, "they uncovered") + 1.1, "sparkle"), (a[3] + Q(3, "150"), "pop"), (a[3] + Q(3, "That's") + .3, "pop"),
           (a[4] + .6, "pop"), (a[4] + Q(4, "roses"), "tick"), (a[4] + Q(4, "inside") + .5, "sparkle"), (a[5] + Q(5, "half woman") + .2, "pop"), (a[6] + Q(6, "white"), "tick"), (a[6] + Q(6, "No paint") + .3, "pop"),
           (a[7] + Q(7, "with room"), "tick"), (a[7] + Q(7, "had it built") + .1, "sparkle"), (a[8] + Q(8, "half"), "pop"), (a[8] + Q(8, "The rest") + 1.4, "sparkle"), (a[9] + .2, "pop")]
    run2("ep040", "aristotle_school_mosaic", LINES, SCENES, sfx=SFX, seed=40, mascot=MASCOT)
