"""Episode 024: The Australian Wildlife Conservancy buys Wooleen Station (Murchison, Western Australia) for a wildlife sanctuary.
Sources: ABC News (Dec 3, 2026), Fix The News (Dec 2, 2026), Wisevoter (Dec 2, 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_outback import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "228 wildlife species just got a new sanctuary.",
    "The Australian Wildlife Conservancy has bought Wooleen Station in Western Australia, about 700 kilometers north of Perth.",
    "It covers around 129,000 hectares. The price was a little over 4 million dollars, made possible by a gift from British donor Nick Luckock.",
    "For decades, the family who ran Wooleen worked to heal land that had been overgrazed. They even welcomed dingoes to help it recover.",
    "Those 228 species include five that are nationally threatened.",
    "Its chief executive says Wooleen sits in a region that is not well conserved at a national level, so this land really matters.",
    "After surveys, it hopes to bring back lost animals, like it did at Mount Gibson with bilbies and numbats.",
    "And visitors should be welcome back on the station in 2028.",
    "It's a fresh start for a very old landscape.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
SEA = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA")


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def world(d, t, green=0.0, sign_flip=0.0, birds=0, arrive=1.0, animals=0.0, sign=True):
    """the wide station set: homestead, lake + ducks, mulga, sign. (shared by hook, end and several shots)"""
    draw_lake(d, 780, 1210, 230, 50, t)
    for i, x in enumerate((690, 800, 880)):
        draw_duck(d, x, 1205, 0.9, t, -1 if i % 2 else 1, seed=i)
    draw_homestead(d, 230, 1150, 0.7, t)
    for i, (x, b, sc) in enumerate(((80, 1300, 0.9), (420, 1240, 0.7), (980, 1330, 1.0), (620, 1420, 1.2))):
        draw_mulga(d, x, b, sc, t, seed=i, col=tint(OUT["mulga"], 0.85 + 0.25 * green))
    if sign:
        draw_sign(d, 540, 1560, 1.15, flip=sign_flip)
    if birds:
        flock(d, t, birds, 540, 650, 1.0, arrive=arrive)
    if animals > 0.02:
        a = ease_out(animals)
        draw_bilby(d, 230 - 200 * (1 - a), 1520, 0.9, 1, t, open_=blink(t, 4))
        draw_numbat(d, 860 + 200 * (1 - a), 1520, 0.9, -1, t, open_=blink(t, 5))


# ---------------------------------------------------------------- 0 hook
def s0(t, lt):
    img = outback_bg(0.6); d = ImageDraw.Draw(img)
    world(d, t, green=0.6, sign_flip=ease_in_out(prog(lt, 2.4, 0.6)), birds=26, arrive=0.45 + 0.55 * prog(lt, 0.0, 1.6))
    fg_blur(img, "grass", -40, 1600, 420, 200, col=(120, 70, 40), seed=2)
    cam_move(lt, [(0, 540, 1150, 1.25), (5.0, 540, 1180, 1.4)])
    hud(lambda im, lt=lt: (st(im, 330, "228 SPECIES", 120, C["yellow"], lt=lt, rot=-3),
                                st(im, 510, "NEW SANCTUARY", 84, GREEN_STK, fg=C["white"], at=2.7, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 bought / where
def _s1a(t, lt):   # medium on the sign being turned over
    img = outback_bg(0.6); d = ImageDraw.Draw(img)
    world(d, t, green=0.6, sign_flip=1.0)
    cam_move(lt, [(0, 540, 1380, 1.7), (3.6, 540, 1360, 1.85)])
    hud(lambda im, lt=lt: st(im, 330, "BOUGHT FOR WILDLIFE", 90, C["white"], at=0.15, lt=lt))
    return img


def _s1b(t, lt):   # map insert: Perth -> Wooleen, ~700 km
    img = SEA.copy(); d = ImageDraw.Draw(img)
    pts = draw_wa_map(d, 620, 1000, 1.0)
    (px, py), (wx, wy) = pts["perth"], pts["wooleen"]
    E(d, px, py, 16, 16, INK, 0); text_center(d, px + 90, py + 4, "PERTH", 40)
    draw_dashed(d, (px, py), (wx, wy + 4), ease_in_out(prog(lt, 0.5, 1.6)), INK, 8)
    pin = pop(prog(lt, 1.9, 0.35))
    if pin > 0.05:
        draw_pin(d, wx, wy + 4, 1.2 * pin, C["pink"])
        text_center(d, wx + 170, wy - 50, "WOOLEEN", 44)
    text_center(d, 700, 820, "WESTERN", 46, fill=(150, 90, 60)); text_center(d, 700, 870, "AUSTRALIA", 46, fill=(150, 90, 60))
    cam_move(lt, [(0, 560, 1000, 1.05), (4.7, 520, 1180, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "~700 KM NORTH OF PERTH", 80, C["yellow"], at=1.9, lt=lt, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.6, _s1b)])


# ---------------------------------------------------------------- 2 size / price / gift
def _s2a(t, lt):   # top-down hectare grid filling
    img = outback_bg(0.4); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, SW, SH], fill=(214, 140, 90))
    k = int(64 * ease_in_out(prog(lt, 0.2, 2.6)))
    for i in range(64):
        x = 150 + (i % 8) * 100; y = 640 + (i // 8) * 100
        col = (150, 196, 110) if i < k else (226, 160, 110)
        d.rectangle([S(x), S(y), S(x + 92), S(y + 92)], fill=col, outline=INK, width=int(S(3)))
        if i < k:
            draw_mulga(d, x + 46, y + 78, 0.28, t, seed=i)
    n = int(129000 * ease_in_out(prog(lt, 0.2, 2.6)))
    cam_move(lt, [(0, 540, 1040, 1.15), (3.8, 540, 1040, 1.05)])
    hud(lambda im, lt=lt, n=n: st(im, 330, f"{n:,} HECTARES", 96, C["yellow"], at=0.1, lt=lt))
    return img


def _s2b(t, lt):   # price tag swings in
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sw = move(lt, 0.0, 0.9, -40, 0) + 3 * math.sin(lt * 2.0)
    lay = Image.new("RGBA", (S(620), S(380)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.polygon([(S(10), S(190)), (S(140), S(20)), (S(600), S(20)), (S(600), S(360)), (S(140), S(360))], fill=(255, 236, 190), outline=INK, width=int(S(8)))
    ld.ellipse([S(90), S(170), S(130), S(210)], fill=(246, 232, 210), outline=INK, width=int(S(6)))
    text_center(ld, 370, 150, "A LITTLE OVER", 40)
    text_center(ld, 370, 250, "$4 MILLION", 68)
    paste_scaled(img, lay, 500, 1000, 0.85, rot=sw)
    LN(d, [(150, 760), (264, 1000)], INK, 6)
    cam_move(lt, [(0, 560, 1000, 1.3), (2.9, 560, 1000, 1.4)])
    hud(lambda im, lt=lt: st(im, 330, "THE PRICE", 110, C["white"], at=0.1, lt=lt, rot=2))
    return img


def _s2c(t, lt):   # gift box opens, heart floats up
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (252, 232, 206), n=14, speed=0.2)
    sq = squash(lt, 0.9, 0.12)
    draw_gift(d, 540, 1250 + 20 * sq, 1.4, open_=prog(lt, 0.9, 1.0))
    cam_move(lt, [(0, 540, 1100, 1.2), (4.4, 540, 1060, 1.35)])
    hud(lambda im, lt=lt: (st(im, 330, "A DONOR'S GIFT", 100, C["pink"], fg=C["white"], at=0.1, lt=lt),
                           st(im, 500, "NICK LUCKOCK, UK", 70, C["white"], at=1.8, lt=lt, rot=2)))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.7, _s2b), (6.6, _s2c)])


# ---------------------------------------------------------------- 3 healing + dingoes
def _s3a(t, lt):   # then -> now: bare ground greens up
    g = ease_in_out(prog(lt, 0.6, 3.2))
    img = outback_bg(g); d = ImageDraw.Draw(img)
    for i, x in enumerate((140, 360, 600, 840)):
        sc = 0.3 + 0.9 * ease_out(prog(lt, 0.8 + i * 0.4, 1.4))
        draw_mulga(d, x, 1300 + 40 * (i % 2), sc, t, seed=i)
    yr = int(1990 + 30 * g)
    cam_move(lt, [(0, 540, 1180, 1.15), (4.6, 540, 1200, 1.3)])
    hud(lambda im, lt=lt, yr=yr: (st(im, 330, "HEALING THE LAND", 96, GREEN_STK, fg=C["white"], at=0.1, lt=lt),
                                  st(im, 500, "OVERGRAZED, THEN GREEN", 64, C["white"], at=0.9, lt=lt, rot=2)))
    return img


def _s3b(t, lt):   # low angle: a dingo trots past
    img = outback_bg(1.0); d = ImageDraw.Draw(img)
    for i, x in enumerate((120, 900)):
        draw_mulga(d, x, 1250, 1.1, t, seed=i + 5)
    x = 120 + 1000 * prog(lt, 0.0, 4.6)
    expr, op = face_at(lt, [(0, "happy"), (2.0, "joy")], t=t, seed=7)
    shadow(d, x, 1462, 120, 18, col=(170, 110, 70))
    draw_dingo(d, x, 1460, 1.3, 1, lt * 4.5, open_=op, expr=expr)
    fg_blur(img, "grass", 700, 1560, 460, 220, col=(110, 80, 50), seed=4)
    cam_move(lt, [(0, 540, 1260, 1.35), (4.2, 600, 1260, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "DINGOES WELCOME", 100, C["orange"], fg=C["white"], at=0.2, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (4.7, _s3b)])


# ---------------------------------------------------------------- 4 five threatened
def s4(t, lt):
    img = vgrad(SW, SH, (64, 70, 110), (110, 90, 120)).convert("RGBA"); d = ImageDraw.Draw(img)
    cols = [(255, 200, 80), (255, 120, 150), (120, 200, 255), (150, 220, 120), (250, 250, 250)]
    hi = ease_out(prog(lt, 1.6, 0.6))
    for i in range(40):
        x = 160 + (i % 8) * 102; y = 760 + (i // 8) * 120 + 6 * math.sin(lt * 3 + i)
        sp = i in (3, 12, 21, 26, 37)
        if sp and hi > 0.02:
            glow(img, x, y, 70 * hi, col=(255, 236, 140), a=int(140 * hi))
        dim = 1.0 if (sp or hi < 0.02) else 1 - 0.55 * hi
        draw_bird_small(d, x, y, 1.15 * (1 + 0.25 * hi * sp), tint(cols[i % 5], dim), flap=lt * 6 + i)
    cam_move(lt, [(0, 540, 940, 1.1), (5.2, 540, 960, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "228 SPECIES", 110, C["yellow"], at=0.05, lt=lt),
                           st(im, 500, "5 NATIONALLY THREATENED", 66, C["pink"], fg=C["white"], at=1.7, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 5 not well conserved / this land matters
def _s5a(t, lt):
    img = SEA.copy(); d = ImageDraw.Draw(img)
    pts = draw_wa_map(d, 620, 1000, 1.0, fill=(240, 200, 150))
    wx, wy = pts["wooleen"]
    r = 120 + 12 * math.sin(lt * 3)
    d.ellipse([S(wx - r), S(wy - r * 0.7), S(wx + r), S(wy + r * 0.7)], outline=C["pink"], width=int(S(8)))
    text_center(d, wx + 20, wy + r * 0.7 + 50, "MURCHISON", 40, fill=(150, 90, 60))
    cam_move(lt, [(0, 560, 1000, 1.05), (3.9, 480, 1020, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "NOT WELL CONSERVED", 90, C["white"], at=0.15, lt=lt))
    return img


def _s5b(t, lt):   # close on the homestead, glowing pin over it
    img = outback_bg(1.0); d = ImageDraw.Draw(img)
    world(d, t, green=1.0, sign_flip=1.0, sign=False)
    p = pop(prog(lt, 0.2, 0.4))
    if p > 0.05:
        glow(img, 300, 760, 120 * p, col=(255, 236, 150), a=120)
        draw_pin(d, 300, 840, 1.6 * p, C["pink"])
    cam_move(lt, [(0, 320, 1020, 1.8), (4.5, 340, 1040, 1.95)])
    hud(lambda im, lt=lt: st(im, 330, "THIS LAND MATTERS", 96, GREEN_STK, fg=C["white"], at=0.3, lt=lt, rot=2))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (4.0, _s5b)])


# ---------------------------------------------------------------- 6 surveys -> hoped-for bilbies & numbats
def _s6a(t, lt):
    img = outback_bg(1.0); d = ImageDraw.Draw(img)
    draw_mulga(d, 860, 1300, 1.2, t, seed=9)
    draw_person(d, 330, 1420, 2.2, 0, 1, body=(90, 150, 110), hat=(200, 160, 90), arms_up=0.1)
    cx, cy = 470, 1110 + 4 * math.sin(lt * 2)      # clipboard in the near hand
    d.rounded_rectangle([S(cx - 60), S(cy - 80), S(cx + 60), S(cy + 80)], radius=S(10), fill=(250, 244, 230), outline=INK, width=int(S(6)))
    for k in range(4):
        LN(d, [(cx - 40, cy - 40 + k * 28), (cx - 40 + 80 * prog(lt, 0.4 + k * 0.5, 0.4), cy - 40 + k * 28)], (120, 120, 140), 5)
    cam_move(lt, [(0, 480, 1150, 1.5), (2.9, 500, 1150, 1.6)])
    hud(lambda im, lt=lt: st(im, 330, "SURVEYS FIRST", 106, C["white"], at=0.1, lt=lt))
    return img


def _s6b(t, lt):
    img = outback_bg(1.0); d = ImageDraw.Draw(img)
    for i, x in enumerate((120, 940)):
        draw_mulga(d, x, 1260, 1.0, t, seed=i + 3)
    sil = 1 - ease_in_out(prog(lt, 1.2, 1.2))
    hop = max(0.0, math.sin(clamp((lt - 2.6) / 0.5) * math.pi)) if lt > 2.6 else 0.0
    draw_bilby(d, 330, 1440, 1.5, 1, t, open_=blink(t, 2), sil=sil, hop=hop)
    draw_numbat(d, 760, 1440, 1.4, -1, t, open_=blink(t, 3), sil=sil, walk=0.0)
    if sil < 0.5:
        hud(lambda im: (text_center(ImageDraw.Draw(im), 300, 650, "BILBY", 50), text_center(ImageDraw.Draw(im), 790, 930, "NUMBAT", 50)))
    cam_move(lt, [(0, 540, 1250, 1.3), (4.3, 540, 1270, 1.4)])
    hud(lambda im, lt=lt: (st(im, 330, "HOPED FOR", 120, C["yellow"], at=0.1, lt=lt, rot=2),
                           st(im, 500, "LIKE AT MOUNT GIBSON", 70, C["white"], at=0.8, lt=lt)))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (2.95, _s6b)])


# ---------------------------------------------------------------- 7 visitors 2028
def s7(t, lt):
    img = outback_bg(1.0); d = ImageDraw.Draw(img)
    for i, x in enumerate((90, 990)):
        draw_mulga(d, x, 1230, 1.0, t, seed=i + 11)
    LN(d, [(540, 1500), (540, 1150)], (226, 170, 120), 120)   # track through the gate
    draw_gate(d, 540, 1360, open_=prog(lt, 0.6, 1.6), s=1.6)
    cam_move(lt, [(0, 540, 1180, 1.15), (4.3, 540, 1160, 1.02)])
    hud(lambda im, lt=lt: (st(im, 330, "VISITORS BACK", 104, C["white"], at=0.1, lt=lt),
                           st(im, 520, "2028", 150, C["yellow"], at=1.2, lt=lt, rot=3)))
    return img


# ---------------------------------------------------------------- 8 fresh start (low angle, sunrise)
def s8(t, lt):
    img = vgrad(SW, SH, (255, 196, 150), (255, 236, 200)).convert("RGBA"); d = ImageDraw.Draw(img)
    sy = 1050 - 120 * ease_out(prog(lt, 0.0, 3.5))
    sunburst(d, 540, sy, lt, (255, 222, 170), n=16, speed=0.15)
    E(d, 540, sy, 130, 130, C["sun"], 0)
    poly(d, [(-60, 1120), (40, 1000), (420, 1000), (520, 1120)], OUT["mesa"], 5)
    poly(d, [(560, 1120), (660, 1030), (1000, 1030), (1140, 1120)], OUT["mesa"], 5)
    d.rectangle([0, S(1110), SW, SH], fill=(206, 150, 96))
    draw_lake(d, 540, 1260, 420, 80, t)
    for i, x in enumerate((380, 520, 700)):
        draw_duck(d, x, 1255, 1.3, t, 1 if i % 2 else -1, seed=i)
    fg_blur(img, "grass", -60, 1500, 520, 260, col=(90, 80, 50), seed=6)
    fg_blur(img, "grass", 680, 1520, 480, 240, col=(90, 80, 50), seed=8)
    cam_move(lt, [(0, 540, 1100, 1.3), (4.0, 540, 1080, 1.4)])
    hud(lambda im, lt=lt: st(im, 330, "A FRESH START", 110, GREEN_STK, fg=C["white"], at=0.1, lt=lt))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img = outback_bg(0.6); d = ImageDraw.Draw(img)
    world(d, t, green=0.6, sign_flip=1.0, birds=26, arrive=1.0, animals=prog(lt, 0.2, 1.2))
    fg_blur(img, "grass", -40, 1600, 420, 200, col=(120, 70, 40), seed=2)
    cam_move(lt, [(0, 540, 1180, 1.4), (3.1, 540, 1150, 1.25)])   # eases back toward the hook framing for the loop
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep024/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (2.9, "sparkle"), (st_[1] + 3.6 + 2.0, "pop"), (st_[2] + 0.15, "pop"), (st_[2] + 3.85, "tick"),
           (st_[2] + 6.6 + 1.0, "sparkle"), (st_[3] + 4.9, "pop"), (st_[4] + 1.75, "pop"), (st_[5] + 4.3, "pop"),
           (st_[6] + 2.95 + 1.3, "sparkle"), (st_[7] + 1.3, "pop"), (st_[8] + 0.2, "pop")]
    run2("ep024", "wooleen_station_sanctuary", LINES, SCENES, sfx=SFX, seed=24)
