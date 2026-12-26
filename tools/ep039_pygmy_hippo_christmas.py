"""Episode 039: a male pygmy hippo calf (13 lb) born Dec 21, 2026 at the Metro Richmond Zoo, Virginia. STORE PROMO episode.
Sources: Metro Richmond Zoo newsroom (Dec 24, 2026), ABC News (Dec 24, 2026), WTVR CBS 6 (Dec 24, 2026). Refs: refs/episodes/ep039.md"""
from cast_hippo import *
from toon2 import promo_card_scene
from epcommon import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, squash, beats
from epkit import run2, REPO
from rigkit import *

LINES = open(f"{REPO}/tools/scripts/ep039.txt").read().strip().split("\n")
W_ = cues("ep039", LINES)
STRAW = (214, 176, 92); GRASS = (124, 172, 96)


def den(t):
    img = den_bg().copy(); d = ImageDraw.Draw(img); return img, d


def lamp(img, d, x=860, t=0.0):
    glow(img, x, 700, 210, (255, 226, 150), 100)
    LN(d, [(x, 0), (x, 470)], INK, 9); poly(d, [(x - 30, 460), (x + 30, 460), (x + 95, 570), (x - 95, 570)], (232, 96, 92), 7); E(d, x, 575, 42, 26, (255, 240, 180), 5)


def crate_hippo(img, d, t, lt, up, wob=0.0, expr="happy"):
    """gift crate with the calf rising out of it (up 0..1)."""
    x, base = 580, 1350
    shadow(d, x, base, 560, 60, STRAW)
    # back lip, calf, then the crate front
    d.rounded_rectangle([S(x - 220), S(base - 335), S(x + 220), S(base - 250)], radius=S(12), fill=(170, 120, 74), outline=INK, width=int(S(8)))
    if up > 0:
        draw_hippo(d, x - 60, base - 60 - 190 * up, 1.65, 1, t, baby=True, open_=blink(t, 1), expr=expr, ear=1.0, bow=None)
    draw_crate(d, x + wob, base, 460, 270)
    bw = 10 * math.sin(t * 5) * 0.4
    merged(d, [EL(x + wob - 62, base - 262 + bw, 62, 34, (236, 76, 92), 0.35), EL(x + wob + 62, base - 262 - bw, 62, 34, (236, 76, 92), -0.35), EL(x + wob, base - 256, 26, 26, (210, 56, 74))], 6)


# 0 hook: a crate wiggles, a hippo pops out
def s0(t, lt):
    img, d = den(t); lamp(img, d, 870)
    draw_xtree(d, 170, 1120, 520, t)
    tp = W_(0, "hippo") - 0.25
    up = 0.42 + 0.06 * math.sin(lt * 7) * (lt < tp) + (0.58 * back(lt, tp) if lt > tp else 0)
    crate_hippo(img, d, t, lt, up, wob=5 * math.sin(lt * 22) * max(0, 1 - lt / max(tp, .1)) , expr="happy" if lt < tp else "joy" if lt < tp + 0.9 else "happy")
    burst_confetti(d, lt, tp + 0.1, 580, 1050)
    cam_move(lt, [(0, 560, 1100, 1.32), (4.2, 570, 1060, 1.42)])
    tag(lt, 350, "SPECIAL DELIVERY!", 104, YEL, at=-0.3, rot=-3)
    return img


def back(lt, t0, dur=0.45):
    return craft.back_out(prog(lt, t0, dur))


# 1 where + when
def _s1a(t, lt):
    img = yard_bg().copy(); d = ImageDraw.Draw(img)
    draw_xtree(d, 860, 1330, 620, t)
    # zoo gate
    for x in (240, 760):
        d.rounded_rectangle([S(x - 40), S(720), S(x + 40), S(1340)], radius=S(12), fill=(206, 156, 104), outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(190), S(690), S(810), S(850)], radius=S(26), fill=(61, 150, 100), outline=INK, width=int(S(9))); text_center(d, 500, 772, "METRO RICHMOND ZOO", 48, fill=WHITE)
    calendar(img, 500, 1110, "DECEMBER", "21", prog(lt, 0.15, 0.5), col=(236, 76, 92), w=300, h=310)
    snowfall(d, t)
    cam_move(lt, [(0, 520, 960, 1.05), (3.2, 520, 1000, 1.2)])
    tag(lt, 370, "4 DAYS BEFORE CHRISTMAS", 76, WHITE, at=0.15)
    return img


def _s1b(t, lt):
    img, d = den(t); lamp(img, d, 880)
    shadow(d, 640, 1352, 640, 60, STRAW); draw_hippo(d, 660, 1350, 2.5, -1, t, open_=blink(t, 2), look=(0.4, 0.8), lie=0.6, head=(0.0, -0.07 * (0.5 - 0.5 * math.cos(lt * 2.4))), ear=1)
    shadow(d, 470, 1425, 260, 36, STRAW)
    hp = max(0, math.sin(math.pi * prog(lt, 1.7, 0.4))) + max(0, math.sin(math.pi * prog(lt, 2.2, 0.4)))
    draw_hippo(d, 480, 1424 - 34 * hp, 1.05, 1, t, baby=True, squash=craft.squash(lt, 2.6, 0.14), open_=blink(t, 3), look=(0.3, -0.7), ear=1, walk=0.0, head=(0, 0.03 * math.sin(lt * 3)))
    motes(d, t, 5, 12, (0, 600, 1080, 1250), (255, 244, 210))
    cam_move(lt, [(0, 540, 1200, 1.45), (3.4, 520, 1240, 1.6)])
    tag(lt, 350, "BABY PYGMY HIPPO", 100, YEL, at=0.1, rot=2)
    tag(lt, 500, "METRO RICHMOND ZOO, VIRGINIA", 56, WHITE, at=W_(1, "Metro") - W_(1, "a baby"))
    return img


def s1(t, lt): return beats(t, lt, [(0, _s1a), (W_(1, "a baby"), _s1b)])


# 2 it's a boy
def _s2a(t, lt):
    img, d = plain((206, 236, 255), (170, 214, 246), (190, 226, 250), t)
    hop = 90 * math.sin(math.pi * prog(lt, 0.1, 0.55)); E(d, 560, 1352, 210 - hop * 0.6, 26, (140, 190, 226), 0)
    draw_hippo(d, 570, 1350 - hop, 1.9, 1, t, baby=True, expr="joy" if lt < 1.0 else "happy", open_=blink(t, 4), squash=craft.squash(lt, 0.65, 0.16), ear=1)
    burst_confetti(d, lt, 0.05, 560, 1150)
    cam_move(lt, [(0, 560, 1140, 1.35), (1.8, 560, 1150, 1.45)])
    tag(lt, 350, "IT'S A BOY!", 130, (90, 170, 255), at=0.0, rot=-3, fg=WHITE)
    return img


def _s2b(t, lt):
    img, d = den(t); lamp(img, d, 200)
    shadow(d, 600, 1355, 700, 60, STRAW)
    draw_hippo(d, 610, 1350, 2.55, 1, t, lie=0.95, expr="sleepy" if lt > 1.2 else "happy", open_=blink(t, 6), look=(-0.6, 0.7))
    shadow(d, 480, 1412, 250, 34, STRAW)
    nz = 0.03 * math.sin(lt * 7)
    draw_hippo(d, 455, 1410, 0.95, 1, t, baby=True, open_=0.0 if lt > 0.8 else 1.0, expr="joy" if lt > 0.8 else "happy", head=(0.02 + nz, 0.02), ear=1)
    for i in range(2):
        u = ((lt + i * 1.3) % 2.6) / 2.6
        if lt > i * 1.3: draw_heart(d, 520 + 40 * math.sin(u * 5 + i), 1050 - 190 * u, 30 * math.sin(math.pi * u))
    cam_move(lt, [(0, 590, 1150, 1.15), (4.0, 600, 1190, 1.3)])
    tag(lt, 350, "MOM'S INDOOR DEN", 96, WHITE, at=0.2, rot=2)
    tag(lt, 500, "NURSING ALREADY", 70, YEL, at=W_(2, "nursing") - W_(2, "He arrived"))
    return img


def s2(t, lt): return beats(t, lt, [(0, _s2a), (W_(2, "He arrived"), _s2b)])


# 3 13 lb vs 600 lb
def _s3a(t, lt):
    img, d = plain((255, 240, 214), (250, 222, 184), (255, 232, 200), t)
    d.rectangle([0, S(1380), SW, SH], fill=(230, 190, 140))
    drop = -160 * (1 - ease_in(prog(lt, 0.0, 0.32)))
    draw_scale(d, 560, 1382, 1.35)
    draw_hippo(d, 560, 1305 + drop, 1.35, 1, t, baby=True, open_=blink(t, 7), squash=craft.squash(lt, 0.32, 0.2), look=(0.2, 0.8), expr="happy")
    cam_move(lt, [(0, 560, 1140, 1.4), (2.0, 560, 1150, 1.5)])
    tag(lt, 370, "13 POUNDS", 128, WHITE, at=0.3)
    return img


def ease_in(u): return u * u


def _s3b(t, lt):
    img = yard_bg().copy(); d = ImageDraw.Draw(img)
    x = 1500 - 800 * ease_out(prog(lt, 0.0, 1.0))
    shadow(d, x, 1372, 760, 70, GRASS)
    draw_hippo(d, x, 1370, 3.1, -1, t, walk=1 - prog(lt, 0.7, 0.4), phase=lt * 9, open_=blink(t, 8), look=(0.5, 0.8))
    shadow(d, 330, 1420, 200, 30, GRASS)
    ex, op = face_at(lt, [(0, "happy"), (0.6, "wow"), (2.4, "happy")], t, 9)
    draw_hippo(d, 330, 1418, 0.82, 1, t, baby=True, expr=ex, open_=op, look=(0.4, -0.9), head=(0, 0.06 * prog(lt, 0.5, 0.3)))
    cam_move(lt, [(0, 520, 1130, 1.12), (4.0, 540, 1130, 1.2)])
    tag(lt, 350, "GROWN-UP: UP TO 600 LB", 84, YEL, at=W_(3, "600") - W_(3, "But") - 0.1, rot=2)
    return img


def s3(t, lt): return beats(t, lt, [(0, _s3a), (W_(3, "But"), _s3b)])


# 4 the family wall
def s4(t, lt):
    img = vgrad(SW, SH, (250, 226, 206), (240, 206, 184)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(12): LN(d, [(i * 100, 0), (i * 100, 1920)], (244, 216, 196), 14)
    fr = [(360, 680, "IRIS", 0.05, dict()), (720, 680, "CORWIN", 0.6, dict())]
    tg = W_(4, "three") - 0.15
    for i in range(3): fr.append((290 + i * 250, 955, "", tg + 0.18 * i, dict(baby=True, bow=[(255, 110, 150), (255, 200, 70), (120, 200, 255)][i])))
    for j, (x, y, nm, at, kw) in enumerate(fr):
        u = ease_out(prog(lt, at, 0.4))
        if u <= 0: continue
        big = j < 2; w, h = (320, 270) if big else (226, 210); y += 60 * (1 - u)
        lay = Image.new("RGBA", (int(S(w + 60)), int(S(h + 60))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        draw_frame(lay, w / 2 + 20, h / 2 + 20, w, h, (214, 166, 90) if big else (236, 200, 130)); ld = ImageDraw.Draw(lay)
        draw_hippo(ld, w / 2 + 6, h - (28 if big else 22), 0.98 if big else 0.72, 1 if j != 1 else -1, t, open_=blink(t, 20 + j), **kw)
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * u))); img.alpha_composite(lay, (int(S(x - w / 2 - 20)), int(S(y - h / 2 - 20))))
        if nm and u > 0.9: text_center(d, x, y - 162, nm, 40)
    ts = W_(4, "This is") + 0.25
    u = back(lt, ts, 0.5) if lt > ts else 0
    if u > 0.02:
        glow(img, 560, 1210, 170, (255, 240, 170), 120)
        lay = Image.new("RGBA", (int(S(430)), int(S(330))), (0, 0, 0, 0)); draw_frame(lay, 215, 160, 340, 270, (255, 206, 60)); ld = ImageDraw.Draw(lay)
        draw_hippo(ld, 200, 280, 1.02, 1, t, baby=True, open_=blink(t, 33), expr="joy" if lt > ts + 0.6 else "happy", ear=1)
        paste_scaled(img, lay, 560, 1215, u)
    cam_move(lt, [(0, 540, 860, 1.14), (tg, 540, 900, 1.1), (ts + 0.6, 545, 935, 1.07), (6.4, 545, 945, 1.1)])
    if lt < ts: tag(lt, 350, "3 DAUGHTERS", 104, WHITE, at=tg, until=ts)
    else: tag(lt, 350, "FIRST SON!", 128, YEL, at=ts + 0.15, rot=3)
    return img


# 5 Poppy
def _s5a(t, lt):
    img = yard_bg().copy(); d = ImageDraw.Draw(img)
    x = 390 + 180 * ease_in_out(prog(lt, 0, 1.6)); w = 1 - prog(lt, 1.3, 0.3)
    shadow(d, x, 1352, 440, 50, GRASS); draw_hippo(d, x, 1350, 1.95, 1, t, walk=w, phase=lt * 9, open_=blink(t, 11), bow=(255, 110, 150))
    cam_move(lt, [(0, 540, 1130, 1.3), (2.6, 580, 1130, 1.42)])
    tag(lt, 350, "BIG SISTER POPPY", 100, PINK, at=0.25)
    return img


def _s5b(t, lt):
    img, d = plain((255, 232, 240), (252, 208, 222), (255, 222, 234), t)
    d.rectangle([0, S(1370), SW, SH], fill=(238, 180, 200))
    draw_hippo(d, 350, 1370, 1.75, 1, t, expr="joy" if lt > 0.7 else "wow", open_=1, bow=(255, 110, 150), look=(0.6, 0))
    cx = 780   # cake
    d.rounded_rectangle([S(cx - 130), S(1210), S(cx + 130), S(1370)], radius=S(18), fill=(255, 250, 240), outline=INK, width=int(S(7)))
    d.rounded_rectangle([S(cx - 130), S(1210), S(cx + 130), S(1262)], radius=S(18), fill=(255, 130, 160), outline=INK, width=int(S(7)))
    text_center(d, cx, 1318, "2", 70, fill=(255, 110, 150))
    for dx in (-50, 50):
        d.rectangle([S(cx + dx - 9), S(1140), S(cx + dx + 9), S(1212)], fill=(120, 200, 255), outline=INK, width=int(S(4)))
        fl = 1 + 0.15 * math.sin(t * 13 + dx); E(d, cx + dx, 1118, 13, 23 * fl, (255, 190, 60), 4)
    cam_move(lt, [(0, 560, 1160, 1.35), (2.0, 570, 1160, 1.42)])
    tag(lt, 350, "SHE'S 2!", 130, YEL, at=0.05, rot=3)
    return img


def _s5c(t, lt):
    img = yard_bg().copy(); d = ImageDraw.Draw(img)
    shadow(d, 700, 1352, 620, 50, GRASS); draw_hippo_house(d, 700, 1350, 1.65, t)
    # do-not-disturb sign swings on a post
    ts = W_(5, "pygmy") - W_(5, "own place") + 0.35
    draw_hippo(d, 800, 1400, 1.0, -1, t, expr="sleepy" if lt > ts - 0.2 else "happy", open_=blink(t, 13), bow=(255, 110, 150), lie=0.5)
    u = back(lt, ts, 0.45) if lt > ts else 0
    if u > 0.02:
        lay = Image.new("RGBA", (int(S(440)), int(S(330))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rectangle([S(206), S(150), S(230), S(325)], fill=(170, 120, 76), outline=INK, width=int(S(5)))
        ld.rounded_rectangle([S(20), S(20), S(416), S(180)], radius=S(20), fill=(255, 250, 236), outline=INK, width=int(S(8)))
        text_center(ld, 218, 72, "ME TIME", 56, fill=(232, 80, 96)); text_center(ld, 218, 130, "DO NOT DISTURB", 38)
        paste_scaled(img, lay, 370, 1300, u, rot=3 * math.sin(t * 2))
    cam_move(lt, [(0, 600, 1100, 1.1), (4.6, 600, 1140, 1.2)])
    tag(lt, 350, "HER OWN PLACE", 104, WHITE, at=0.1)
    return img


def s5(t, lt): return beats(t, lt, [(0, _s5a), (W_(5, "She just"), _s5b), (W_(5, "and she already"), _s5c)])


# 6 May -> seven months -> baby
def _s6a(t, lt):
    img = yard_bg().copy(); d = ImageDraw.Draw(img)
    u = ease_out(prog(lt, 0.0, 1.1)); w = 1 - prog(lt, 0.8, 0.3)
    xa, xb = 60 + 250 * u, 1130 - 300 * u
    for x, f, i in ((xa, 1, 0), (xb, -1, 1)):
        shadow(d, x, 1352, 380, 44, GRASS); draw_hippo(d, x, 1350, 1.62, f, t, walk=w, phase=lt * 9 + i, open_=blink(t, 14 + i), expr="joy" if lt > 1.3 else "happy")
    if lt > 1.2: draw_heart(d, 570, 960 - 12 * math.sin(t * 3), 62 * pop(prog(lt, 1.2, 0.4)))
    cam_move(lt, [(0, 560, 1130, 1.12), (3.4, 565, 1130, 1.3)])
    tag(lt, 350, "BACK TOGETHER IN MAY", 88, YEL, at=0.15)
    return img


def _s6b(t, lt):
    img, d = plain((230, 242, 255), (200, 224, 250), (216, 234, 252), t)
    span = W_(6, "hello") - W_(6, "Seven") - 0.15; v = clamp(lt / span) * 6.0
    ms = ["JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]; i = min(6, int(v)); fr = ease_in_out(v - i) if i < 6 else 0
    if lt < span:
        for j, off in ((i + 1, 0), (i, fr)):
            if j < 7:
                calendar(img, 560 - 900 * off, 1000, ms[j], str(j + 1), 1.0, col=[(255, 110, 150), (90, 170, 255), (61, 190, 110)][j % 3], w=460, h=470)
    else:
        calendar(img, 560, 1000, ms[6], "7", 1.0, col=(255, 110, 150), w=460, h=470)
    tb = span
    if lt > tb:
        d = ImageDraw.Draw(img); up = back(lt, tb, 0.45); draw_hippo(d, 560, 1640 - 260 * up, 1.8, 1, t, baby=True, expr="joy", ear=1); burst_confetti(d, lt, tb, 560, 1100)
    cam_move(lt, [(0, 560, 1040, 1.2), (4, 560, 1080, 1.3)])
    if lt > tb: tag(lt, 350, "HELLO, BABY!", 118, YEL, at=tb, rot=3)
    else: tag(lt, 350, "7 MONTHS LATER", 104, WHITE, at=0.0, until=tb)
    return img


def s6(t, lt): return beats(t, lt, [(0, _s6a), (W_(6, "Seven"), _s6b)])


# 7 endangered
def _s7a(t, lt):
    img = den_bg().copy(); d = ImageDraw.Draw(img); lamp(img, d, 860)
    shadow(d, 640, 1352, 400, 50, STRAW); draw_hippo(d, 640, 1350, 2.0, 1, t, baby=True, open_=blink(t, 16), look=(0.2, 0.1), ear=1, head=(0.02 * math.sin(lt * 2), 0.02))
    motes(d, t, 8, 14, (0, 600, 1080, 1250), (255, 244, 210))
    cam_move(lt, [(0, 560, 1110, 1.42), (2.2, 575, 1110, 1.55)])
    tag(lt, 350, "EVERY CALF COUNTS", 96, WHITE, at=0.15)
    return img


def _s7b(t, lt):
    img = vgrad(SW, SH, (196, 230, 196), (150, 204, 164)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(10): E(d, i * 125 - 20, 640 + 40 * rnd(51, i), 130, 90, [(120, 186, 136), (106, 172, 124)][i % 2], 0)
    for i in range(9):
        c, r = i % 3, i // 3; x, y = 330 + c * 235, 930 + r * 205; k = pop(prog(lt, 0.1 + 0.09 * i, 0.3))
        if k > 0.02:
            E(d, x, y, 96 * k, 18 * k, (120, 178, 134), 0); draw_hippo(d, x + (-12 if i % 2 else 12), y - 26 * max(0, math.sin(lt * 3.2 - i * 0.7)) * prog(lt, 1.4, 0.5), 0.72 * k, 1 if i % 2 else -1, t + i, open_=blink(t, 40 + i))
    cam_move(lt, [(0, 550, 1060, 1.1), (6, 550, 1080, 1.22)])
    tn = W_(7, "fewer") - W_(7, "Pygmy")
    tag(lt, 350, "ENDANGERED", 112, PINK, at=0.4)
    tag(lt, 510, "FEWER THAN 2,500 ADULTS", 76, WHITE, at=tn, rot=2)
    return img


def s7(t, lt): return beats(t, lt, [(0, _s7a), (W_(7, "Pygmy"), _s7b)])


# 8 nice list, name?
def _s8a(t, lt):
    img, d = plain((214, 70, 84), (180, 48, 66), (206, 62, 78), t)
    u = ease_out(prog(lt, 0.0, 0.5)); y0, h = 620, 760 * u
    d.rounded_rectangle([S(250), S(y0), S(870), S(y0 + h)], radius=S(16), fill=(255, 248, 228), outline=INK, width=int(S(8)))
    if u > 0.9:
        text_center(d, 560, 700, "NICE LIST", 84, fill=(214, 60, 76))
        for i in range(4):
            y = 820 + i * 120
            if i < 3: LN(d, [(400, y), (400 + 330 - 60 * i, y)], (206, 196, 176), 18)
            else: text_center(d, 590, y, "THE ZOO", 64)
            k = prog(lt, 0.45 + 0.25 * i, 0.22)
            if k > 0: LN(d, [(310, y), (310 + 20 * min(1, k * 2), y + 22 * min(1, k * 2))] + ([(330 + 40 * (k * 2 - 1), y + 22 - 58 * (k * 2 - 1))] if k > 0.5 else []), (61, 170, 100), 14)
    for yy in (y0, y0 + h):
        d.rounded_rectangle([S(215), S(yy - 26), S(905), S(yy + 26)], radius=S(26), fill=(240, 220, 176), outline=INK, width=int(S(8)))
    snowfall(d, t, 34)
    cam_move(lt, [(0, 560, 980, 1.12), (2.6, 560, 1020, 1.25)])
    return img


def _s8b(t, lt):
    img, d = den(t); lamp(img, d, 200)
    tq = W_(8, "What") - W_(8, "The little")
    shadow(d, 580, 1352, 400, 50, STRAW)
    draw_hippo(d, 580, 1350, 2.15, 1, t, baby=True, open_=blink(t, 18), look=(0.2, -0.5), ear=1, head=(0, 0.05 * math.sin(lt * 2.2)))
    k = pop(prog(lt, 0.3, 0.4))
    if k > 0.02:
        lay = Image.new("RGBA", (int(S(420)), int(S(230))), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.rounded_rectangle([S(10), S(10), S(400), S(215)], radius=S(24), fill=(255, 252, 244), outline=INK, width=int(S(8))); ld.rounded_rectangle([S(10), S(10), S(400), S(84)], radius=S(24), fill=(90, 170, 255), outline=INK, width=int(S(8)))
        text_center(ld, 205, 48, "HELLO, I'M", 44, fill=WHITE); text_center(ld, 205, 150, "? ? ?", 84)
        paste_scaled(img, lay, 430, 850, k, rot=-6 + 2 * math.sin(t * 2))
    cam_move(lt, [(0, 560, 1080, 1.25), (tq, 560, 1100, 1.32), (tq + 0.8, 560, 1100, 1.42), (6, 560, 1100, 1.46)])
    if lt > tq - 0.05: tag(lt, 350, "NAME HIM!", 124, YEL, at=tq, rot=-3)
    else: tag(lt, 350, "NO NAME YET", 100, WHITE, at=0.15, rot=2, until=tq - 0.05)
    return img


def s8(t, lt): return beats(t, lt, [(0, _s8a), (W_(8, "The little"), _s8b)])


def s9(t, lt):
    img, d = den(t); lamp(img, d, 870); draw_xtree(d, 170, 1120, 520, t)
    crate_hippo(img, d, t, lt, 1.0, expr="joy" if lt < 0.8 else "happy")
    cam_move(lt, [(0, 570, 1060, 1.42), (2.6, 560, 1100, 1.32)])
    follow_tags(lt)
    return img


def hero(d, lt):
    draw_hippo(d, 540, 960, 1.7, 1, lt, baby=True, open_=blink(lt + 1, 3), expr="happy", ear=1)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]


def MASCOT(starts, total):
    return mascot_track(starts, total, mids=[(3, [(0.0, "point", "excited"), (2.4, "rest", "surprised"), (4.2, "cheer", "excited")], {}),
                                             (7, [(0.0, "rest", "thinking"), (3.0, "point", "happy")], {})])


if __name__ == "__main__":
    a = W_.starts
    SFX = [(W_(0, "hippo"), "sparkle"), (a[1] + 0.4, "pop"), (a[2] + 0.2, "pop"), (a[3] + 0.4, "tick"), (a[3] + W_(3, "600"), "pop"), (a[4] + W_(4, "three"), "pop"),
           (a[4] + W_(4, "This is") + 0.5, "sparkle"), (a[5] + 0.4, "pop"), (a[5] + W_(5, "She just") + 0.2, "pop"), (a[5] + W_(5, "pygmy") + 0.5, "boing"), (a[6] + 1.4, "pop"),
           (a[6] + W_(6, "hello") + 0.3, "sparkle"), (a[7] + W_(7, "fewer"), "pop"), (a[8] + 1.4, "tick"), (a[8] + W_(8, "What") + 0.1, "pop"), (a[9] + 0.2, "pop")]
    run2("ep039", "pygmy_hippo_christmas", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(hero), seed=39, mascot=MASCOT)
