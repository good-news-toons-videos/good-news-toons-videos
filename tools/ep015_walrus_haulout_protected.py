"""Episode 015: A land deal protects the Point Lay walrus haulout in Alaska (Nov 2026).
Sources: Alaska Public Media / KOTZ (Nov 23-25, 2026), CNN via CP24 (Nov 18, 2026)."""
import math, random
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Where do 1-ton walruses go when ice melts?",
    "Adult females really can weigh a ton or more. For about two decades, as Arctic sea ice shrinks, Pacific walruses have hauled out on land instead.",
    "Each fall, thousands crowd a narrow barrier island near Point Lay, a village in northern Alaska. One hunter says he can hear them from a mile away.",
    "But they spook easily. A low plane or a fast boat can start a stampede that crushes young walruses.",
    "For years, Point Lay's people have protected them, limiting visitors and asking pilots to steer clear.",
    "Now there's a new deal between The Conservation Fund and Cully Corporation, the village corporation.",
    "More than 47,000 acres, including the barrier islands, will stay free of roads and industry for good.",
    "Hunting and local access won't change, and the village corporation keeps the land.",
    "The walruses have left for winter, heading toward Russia. When they return next summer, their beach will be waiting.",
    "Follow for a little good news every day.",
]

SEA = vgrad(SW, SH, (150, 200, 245), (230, 242, 252)).convert("RGBA")
_d = ImageDraw.Draw(SEA)
_d.rectangle([0, S(900), SW, SH], fill=(70, 130, 190))
BEACH = make_arctic_bg()
MAPBG = vgrad(SW, SH, (90, 150, 200), (70, 130, 186)).convert("RGBA")


def waves(d, t, y0=950, col=(110, 170, 220)):
    for i in range(14):
        x = (i * 120 + t * 30) % (W + 200) - 100
        y = y0 + (i % 4) * 90
        d.rounded_rectangle([S(x), S(y), S(x + 70), S(y + 8)], radius=S(4), fill=col)


def floe(d, x, y, w):
    poly(d, [(x - w, y), (x - w * 0.8, y - 40), (x + w * 0.7, y - 46), (x + w, y), (x + w * 0.6, y + 26), (x - w * 0.7, y + 24)], (245, 250, 255), 6)


def crowd(d, t, n=14, y0=1150, seed=0, spook=0.0, s=0.75):
    for i in range(n):
        x = 80 + (i % 7) * 150 + 40 * ((i // 7) % 2) + 20 * math.sin(i)
        y = y0 + (i // 7) * 110
        dx = -400 * spook * (0.6 + 0.4 * rnd(seed, i))
        draw_walrus(d, x + dx, y, s, facing=1 if i % 2 else -1, t=t + i, open_=blink(t, i + seed), expr="wow" if spook > 0.05 else "happy", lift=0.4 * spook)


def s0(t, lt):
    img = SEA.copy(); d = ImageDraw.Draw(img)
    waves(d, t)
    w = 430 - 200 * ease_in_out(prog(lt, 0.3, 3.2))
    floe(d, 540, 1150 + 8 * math.sin(lt * 1.6), w)
    ex, op = face_at(lt, [(0, "happy"), (2.0, "wow")], t)
    draw_walrus(d, 560, 1140 + 8 * math.sin(lt * 1.6), 1.5, facing=1, t=t, open_=op, expr=ex, lift=0.3 * ease_out(prog(lt, 1.8, 0.6)))
    for i in range(6):
        p = (lt * 0.7 + i / 6) % 1
        E(d, 540 - w + 2 * w * rnd(2, i), 1180 + 40 * p, 10 * (1 - p) + 1, 6 * (1 - p) + 1, (220, 236, 250), 0)
    cam_move(lt, [(0, 540, 1080, 1.3), (3.8, 540, 1100, 1.55)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "ICE MELTING", 112, C["white"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "WHERE TO?", 100, C["yellow"], scale=pop(prog(lt, 1.9, 0.3)), rot=2)))
    return img


def _s1a(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    d.rectangle([S(220), S(1240), S(860), S(1300)], fill=(160, 170, 190), outline=INK, width=int(S(6)))
    draw_walrus(d, 520, 1240, 1.25, facing=1, t=t, open_=blink(t, 3), squash=0) if False else draw_walrus(d, 520, 1240, 1.25, facing=1, t=t, open_=blink(t, 3))
    d.rounded_rectangle([S(420), S(1310), S(660), S(1400)], radius=S(16), fill=(40, 46, 70), outline=INK, width=int(S(5)))
    text_center(d, 540, 1355, "1 TON+", 54, fill=(120, 255, 160))
    cam_move(lt, [(0, 540, 1200, 1.4), (3.8, 540, 1200, 1.55)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "A TON OR MORE", 100, C["yellow"], scale=pop(prog(lt, 1.0, 0.3)), rot=-2))
    return img


def _s1b(t, lt):
    img = MAPBG.copy(); d = ImageDraw.Draw(img)
    r = 380 - 200 * ease_in_out(prog(lt, 0.3, 3.0))
    pts = [(540 + math.cos(a) * r * (1 + 0.12 * math.sin(a * 5)), 900 + math.sin(a) * r * 0.8 * (1 + 0.1 * math.cos(a * 4))) for a in [i / 24 * 2 * math.pi for i in range(24)]]
    poly(d, pts, (245, 250, 255), 6)
    yr = int(2006 + 20 * ease_in_out(prog(lt, 0.3, 3.0)))
    text_center(d, 540, 1250, "ARCTIC SEA ICE (ILLUSTRATION)", 40, fill=(220, 236, 250))
    cam_move(lt, [(0, 540, 960, 1.0), (3.5, 540, 950, 1.1)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "~2 DECADES", 110, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "SHRINKING ICE", 84, (120, 200, 255), fg=C["white"], scale=pop(prog(lt, 1.4, 0.3)), rot=2))
    return img


def _s1c(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    x = move(lt, 0.2, 2.2, 1250, 640, antic=0.05)
    draw_walrus(d, x, 1150, 0.9, facing=-1, t=t, open_=blink(t, 5))
    draw_walrus(d, 380, 1200, 0.8, facing=1, t=t + 1, open_=blink(t, 6))
    cam_move(lt, [(0, 600, 1100, 1.2), (3.4, 560, 1100, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ONTO LAND", 110, C["yellow"], scale=pop(prog(lt, 0.8, 0.3)), rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.0, _s1b), (7.2, _s1c)])


def _s2a(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    crowd(d, t, n=21, y0=1120, seed=1, s=0.7)
    cam_move(lt, [(0, 540, 1250, 1.0), (4.2, 540, 1250, 1.12)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "THOUSANDS", 120, C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    return img


def _s2b(t, lt):
    img = MAPBG.copy(); d = ImageDraw.Draw(img)
    poly(d, [(-40, 600), (700, 560), (760, 820), (1120, 900), (1120, 2000), (-40, 2000)], (200, 214, 190), 7)
    poly(d, [(180, 980), (620, 940), (640, 960), (200, 1004)], (220, 200, 160), 5)     # barrier island strip
    pin = pop(prog(lt, 0.3, 0.4))
    if pin > 0.05:
        E(d, 520, 1060 - 40 * pin, 30 * pin, 30 * pin, C["pink"], 5)
        poly(d, [(500, 1070 - 40 * pin), (540, 1070 - 40 * pin), (520, 1110)], C["pink"], 4)
    cam_move(lt, [(0, 520, 1000, 1.1), (3.2, 520, 1010, 1.3)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "POINT LAY, ALASKA", 80, C["yellow"], scale=pop(prog(lt, 0.5, 0.3)), rot=-2))
    return img


def _s2c(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    for i, x in enumerate((150, 300)):   # village houses on the far left
        d.rectangle([S(x - 60), S(1000), S(x + 60), S(1090)], fill=(240, 200, 120) if i else (120, 180, 230), outline=INK, width=int(S(5)))
        d.polygon([(S(x - 72), S(1000)), (S(x), S(950)), (S(x + 72), S(1000))], fill=(160, 80, 70), outline=INK)
    crowd(d, t, n=7, y0=1200, seed=2, s=0.65)
    draw_sound_rings(d, 760, 1100, lt, col=C["yellow"], n=4, facing=-1)
    cam_move(lt, [(0, 520, 1100, 1.15), (3.3, 480, 1100, 1.25)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "HEARD A MILE AWAY", 82, C["white"], scale=pop(prog(lt, 0.8, 0.3)), rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (4.0, _s2b), (7.0, _s2c)])


def s3(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    px = 1300 - 330 * lt
    sp = ease_out(prog(lt, 2.0, 1.2))
    crowd(d, t, n=14, y0=1160, seed=3, spook=0.25 * sp)
    draw_plane(d, px, 820 + 20 * math.sin(lt * 2), 1.2)
    shake(lt, 2.0, amp=8, dur=0.4)
    cam_move(lt, [(0, 600, 1100, 1.1), (7.5, 560, 1100, 1.25)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "THEY SPOOK EASILY", 84, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2),
                           sticker(im, 470, 520, "STAMPEDE RISK", 96, C["orange"], fg=C["white"], scale=pop(prog(lt, 3.4, 0.3)), rot=2)))
    return img


def s4(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    ang = ease_in_out(prog(lt, 1.6, 2.4))
    px = 900 - 300 * ang; py = 700 - 260 * ang
    draw_plane(d, px, py, 0.9 - 0.3 * ang)
    LN(d, [(1080, 760), (900, 700)], C["white"], 4)
    crowd(d, t, n=7, y0=1200, seed=4, s=0.65)
    draw_person(d, 200, 1250, 1.3, 0, 1, body=(230, 110, 80), hat=(80, 120, 200), arms_up=0.3 + 0.1 * math.sin(lt * 4))
    d.rounded_rectangle([S(110), S(900), S(430), S(990)], radius=S(14), fill=C["white"], outline=INK, width=int(S(5)))
    text_center(d, 270, 945, "PLEASE KEEP AWAY", 30)
    cam_move(lt, [(0, 400, 1050, 1.3), (6.9, 500, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "LOCALS PROTECT", 100, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "PILOTS STEER CLEAR", 74, C["white"], scale=pop(prog(lt, 2.0, 0.3)), rot=2))
    return img


def s5(t, lt):
    img = vgrad(SW, SH, (255, 247, 236), (250, 230, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i, (lab, x, col) in enumerate([("THE CONSERVATION FUND", 540, (120, 200, 140)), ("CULLY CORPORATION", 540, (120, 180, 240))]):
        y = 760 + i * 260
        p = ease_out(prog(lt, 0.2 + i * 0.6, 0.6))
        if p > 0.02:
            off = 900 * (1 - p) * (-1 if i == 0 else 1)
            d.rounded_rectangle([S(x - 400 + off), S(y - 90), S(x + 400 + off), S(y + 90)], radius=S(24), fill=col, outline=INK, width=int(S(7)))
            text_center(d, x + off, y, lab, 46, fill=INK)
    hs = pop(prog(lt, 2.2, 0.35))
    if hs > 0.05:   # a big check-mark stamp = agreed
        E(d, 540, 1300, 120 * hs, 120 * hs, (60, 190, 110), 7)
        LN(d, [(480, 1300), (525, 1350), (610, 1240)], C["white"], 22 * hs)
    cam_move(lt, [(0, 540, 1000, 1.05), (6.0, 540, 1000, 1.15)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "A NEW DEAL", 120, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-2))
    return img


def s6(t, lt):
    img = MAPBG.copy(); d = ImageDraw.Draw(img)
    poly(d, [(-40, 600), (700, 560), (760, 820), (1120, 900), (1120, 2000), (-40, 2000)], (200, 214, 190), 7)
    poly(d, [(180, 980), (620, 940), (640, 960), (200, 1004)], (220, 200, 160), 5)
    p = ease_in_out(prog(lt, 0.3, 2.2))
    box = [(150, 900), (780, 860), (860, 1300), (220, 1360)]
    pts = []
    for k in range(4):
        a, b = box[k], box[(k + 1) % 4]
        q = clamp(p * 4 - k)
        if q > 0: pts.append((a, (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)))
    for a, b in pts:
        LN(d, [a, b], (60, 190, 110), 14)
    if lt > 3.0:   # road and factory icons, crossed out
        for i, x in enumerate((360, 640)):
            sc = pop(prog(lt, 3.0 + i * 0.5, 0.3))
            d.rounded_rectangle([S(x - 70 * sc), S(1120 - 70 * sc), S(x + 70 * sc), S(1120 + 70 * sc)], radius=S(16), fill=C["white"], outline=INK, width=int(S(5)))
            if i == 0:
                LN(d, [(x - 40 * sc, 1170), (x + 40 * sc, 1070)], (96, 100, 112), 18)
            else:
                d.rectangle([S(x - 40 * sc), S(1110), S(x + 40 * sc), S(1160)], fill=(150, 150, 160))
                d.rectangle([S(x + 10 * sc), S(1060), S(x + 30 * sc), S(1110)], fill=(150, 150, 160))
            LN(d, [(x - 60 * sc, 1060 * 1 + 0), (x + 60 * sc, 1180)], (230, 70, 70), 12)
    cam_move(lt, [(0, 520, 1100, 1.05), (7.9, 520, 1120, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "47,000+ ACRES", 110, C["yellow"], scale=pop(prog(lt, 0.5, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "NO ROADS OR INDUSTRY", 66, C["white"], scale=pop(prog(lt, 3.0, 0.3)), rot=2))
    return img


def s7(t, lt):
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    for i, x in enumerate((180, 360, 540)):
        d.rectangle([S(x - 70), S(980), S(x + 70), S(1080)], fill=[(120, 180, 230), (240, 200, 120), (200, 120, 140)][i], outline=INK, width=int(S(5)))
        d.polygon([(S(x - 82), S(980)), (S(x), S(920)), (S(x + 82), S(980))], fill=(160, 80, 70), outline=INK)
    draw_boat(d, 820 + 20 * math.sin(lt * 1.5), 960, 1.0)
    draw_person(d, 640, 1250, 1.3, lt * 4, 1, body=(230, 110, 80), hat=(80, 120, 200), run=0.3)
    cam_move(lt, [(0, 480, 1050, 1.25), (5.4, 560, 1050, 1.35)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "ACCESS STAYS", 104, C["teal"], fg=C["white"], scale=pop(prog(lt, 0.3, 0.3)), rot=-2))
    hud(lambda im, lt=lt: sticker(im, 470, 520, "LAND STAYS LOCAL", 80, C["white"], scale=pop(prog(lt, 2.4, 0.3)), rot=2))
    return img


def _s8a(t, lt):
    img = SEA.copy(); d = ImageDraw.Draw(img)
    waves(d, t)
    for i in range(4):
        x = 700 - 260 * lt - i * 140; y = 1050 + i * 60
        E(d, x, y, 70, 26, (176, 120, 96), 5)
        E(d, x - 60, y - 10, 30, 26, (176, 120, 96), 5)
    cam_move(lt, [(0, 540, 1000, 1.1), (3.6, 480, 1000, 1.2)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "OFF FOR WINTER", 100, C["white"], scale=pop(prog(lt, 0.2, 0.3)), rot=-2))
    return img


def _s8b(t, lt):
    img = make_arctic_bg(t, dusk=True) if False else BEACH.copy(); d = ImageDraw.Draw(img)
    draw_signpost(d, 760, 1300, "RESERVED", 46, col=(255, 236, 190))
    cam_move(lt, [(0, 600, 1100, 1.25), (3.6, 620, 1120, 1.4)])
    hud(lambda im, lt=lt: sticker(im, 470, 330, "SEE YOU NEXT SUMMER", 72, C["yellow"], scale=pop(prog(lt, 0.6, 0.3)), rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b)])


def s9(t, lt):   # mirrors the hook framing: same walrus, now resting safely on its beach
    img = BEACH.copy(); d = ImageDraw.Draw(img)
    draw_walrus(d, 560, 1150, 1.5, facing=1, t=t, open_=blink(t, 2), expr="joy" if lt > 0.8 else "happy", lift=0.2)
    cam_move(lt, [(0, 540, 1080, 1.3), (3.1, 540, 1100, 1.45)])
    hud(lambda im, lt=lt: (sticker(im, 470, 330, "FOLLOW", 130, C["yellow"], scale=pop(prog(lt, 0.0, 0.3)), rot=-3),
                           sticker(im, 470, 520, "FOR DAILY GOOD NEWS", 70, C["white"], scale=pop(prog(lt, 0.4, 0.35)))))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st = json.load(open(f"{REPO}/out/ep015/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st[1] + 1.05, "pop"), (st[2] + 0.35, "pop"), (st[2] + 7.5, "pop"), (st[5] + 2.3, "sparkle"),
           (st[6] + 0.55, "pop"), (st[8] + 3.6 + 0.65, "pop")]
    run2("ep015", "walrus_haulout_protected_alaska", LINES, SCENES, sfx=SFX, seed=15)
