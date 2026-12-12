"""Episode 027: White-tailed deer glow under UV light (University of Georgia, Scientific Reports, Nov 2026). STORE PROMO.
Sources: Popular Science (Dec 10, 2026), WSB-TV (Dec 10, 2026), UGA release via BrightSurf (Dec 10, 2026); earlier rubs study: UGA Today (Jan 14, 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_deer import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Rudolph isn't the only deer that glows.",
    "Scientists at the University of Georgia shined ultraviolet light on 48 wild white-tailed deer over the course of a year.",
    "Parts of their bodies lit up: the tail, plus glands between the toes and on the hind legs.",
    "And it wasn't just white fur. Pale spots near the eyes didn't glow nearly as much, and males and females glowed alike.",
    "The glow was brightest in fall and dimmest in winter, and older deer glowed brighter.",
    "Researchers suspect the glow may signal that a deer is ready to breed in the fall.",
    "It might also help a herd follow each other along an escape route at dawn and dusk, when light is low.",
    "They say it's the first study to track how a mammal's glow changes with body part, season and age. Earlier this year, the same university found deer rub marks on trees glow too.",
    "So, no red nose. But a glowing deer tail? Close enough.",
    "Follow for a little good news every day.",
]

UVSTK = (170, 130, 255)
CYAN = (150, 230, 255)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def uv_walk(t, lt, x0=330, speed=45, glow_=1.0):
    """the hook set: dark UV forest, a buck mid-step crossing a violet light pool, tail glowing."""
    img = forest_bg("uv")
    d = ImageDraw.Draw(img)
    x = x0 + speed * lt
    uv_beam(img, -60, 760, x - 40, 1420, w=260, a=60)
    shadow(ImageDraw.Draw(img), x, 1452, 300, 30, col=(40, 60, 40))
    draw_deer(img, x, 1450, 1.6, 1, t * 4.0, 1.0, "buck", glow=glow_ * (0.85 + 0.15 * math.sin(t * 3)), open_=blink(t, 27), dim=0.6)
    motes(ImageDraw.Draw(img), t, seed=27, n=12, area=(0, 600, 1080, 1500), col=(190, 170, 255), drift=10)
    fg_blur(img, "grass", -40, 1600, 440, 200, col=(20, 30, 30), seed=2)
    return img, x


# ---------------------------------------------------------------- 0 hook
def s0(t, lt):
    img, x = uv_walk(t, lt)
    cam_move(lt, [(0, 520, 1240, 1.45), (3.2, 560, 1240, 1.6)])
    hud(lambda im, lt=lt: (st(im, 330, "DEER THAT GLOW", 112, UVSTK, fg=C["white"], at=-0.4, lt=lt, rot=-3),
                           st(im, 500, "UNDER UV LIGHT", 74, C["white"], at=1.2, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 UGA, 48 deer, a year
def _s1a(t, lt):   # wide day forest, scientist walks in with the lamp off
    img = forest_bg("day"); d = ImageDraw.Draw(img)
    draw_deer(img, 760, 1400, 1.0, -1, 0.0, 0.0, "doe", open_=blink(t, 3), head_turn=0.0)
    x = 120 + 150 * ease_in_out(prog(lt, 0.0, 2.4))
    draw_scientist(img, x, 1500, 1.5, 1, t, aim=(760, 1300), on=0.0, beam=False, arms_up=0.1)
    cam_move(lt, [(0, 540, 1150, 1.1), (2.9, 540, 1150, 1.18)])
    hud(lambda im, lt=lt: st(im, 330, "UNIVERSITY OF GEORGIA", 84, C["white"], at=0.15, lt=lt))
    return img


def _s1b(t, lt):   # medium: lamp clicks on, violet beam lands on the deer, glow fades up
    img = forest_bg("dusk")
    on = ease_out(prog(lt, 0.5, 0.4))
    sq = squash(lt, 0.5, 0.15)
    draw_deer(img, 720, 1420, 1.25, -1, 0.0, 0.0, "doe", glow=on, open_=blink(t, 3), dim=1 - 0.3 * on,
              expr="wow" if lt > 0.9 else "happy")
    draw_scientist(img, 240, 1520, 1.5 + 0.02 * sq, 1, t, aim=(700, 1300), on=on, arms_up=0.3)
    cam_move(lt, [(0, 470, 1250, 1.45), (2.8, 520, 1250, 1.55)])
    hud(lambda im, lt=lt: st(im, 330, "UV LIGHT ON", 110, UVSTK, fg=C["white"], at=0.5, lt=lt, rot=2))
    return img


def _s1c(t, lt):   # schematic: 48 deer counted over a year
    img = vgrad(SW, SH, (40, 36, 80), (70, 56, 120)).convert("RGBA")
    n = int(48 * ease_in_out(prog(lt, 0.1, 1.8)))
    for i in range(48):
        cx = 150 + (i % 6) * 140; cy = 760 + (i // 6) * 92
        lit = i < n
        draw_deer(img, cx, cy, 0.3, 1, i * 0.7, 0.0, ["doe", "buck", "fawn"][i % 3], glow=0.9 if lit else 0.0, dim=1.0 if lit else 0.45, open_=1.0)
    d = ImageDraw.Draw(img)
    # a year ring counter
    u = prog(lt, 0.4, 2.2)
    d.arc([S(840), S(1500), S(1000), S(1660)], -90, -90 + 360 * u, fill=CYAN, width=int(S(16)))
    text_center(d, 920, 1580, "1 YR", 36, fill=C["white"])
    cam_move(lt, [(0, 540, 1150, 1.02), (2.6, 540, 1150, 1.1)])
    hud(lambda im, lt=lt, n=n: st(im, 330, f"{n} WILD DEER", 110, C["yellow"], at=0.05, lt=lt))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.9, _s1b), (5.6, _s1c)])


# ---------------------------------------------------------------- 2 tail, toes, hind legs
def _s2a(t, lt):   # close on the tail, flicks up under UV
    img = forest_bg("uv")
    fl = max(0.0, math.sin(clamp((lt - 0.6) / 0.6) * math.pi)) * 0.8
    p = draw_deer(img, 640, 1500, 1.6, 1, 0.0, 0.0, "doe", glow=1.0, flick=fl, dim=0.55, open_=blink(t, 4))
    tx, ty = p["tail"]
    cam_move(lt, [(0, tx + 60, ty + 60, 2.1), (2.3, tx + 80, ty + 50, 2.3)])
    hud(lambda im, lt=lt: st(im, 330, "THE TAIL", 120, CYAN, at=0.1, lt=lt))
    return img


def _s2b(t, lt):   # macro insert: the split hoof, gland glowing between the toes
    img = forest_bg("uv"); d = ImageDraw.Draw(img)
    g = ease_out(prog(lt, 0.3, 0.8)) * (0.85 + 0.15 * math.sin(lt * 4))
    draw_hoof_macro(img, 540, 1520 + 4 * math.sin(lt * 2), 2.3, glow=g, dim=0.85, splay=0.5 + 0.5 * math.sin(lt * 1.5))
    motes(ImageDraw.Draw(img), t, seed=5, n=10, area=(200, 800, 900, 1500), col=(190, 170, 255), drift=8)
    cam_move(lt, [(0, 540, 1250, 1.15), (2.3, 540, 1290, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "BETWEEN THE TOES", 92, CYAN, at=0.2, lt=lt, rot=2))
    return img


def _s2c(t, lt):   # medium, low: hind leg gland lights up as the deer steps
    img = forest_bg("uv")
    p = draw_deer(img, 520 + 30 * lt, 1520, 1.7, 1, t * 3.0, 0.6, "doe", glow=1.0, dim=0.55, open_=blink(t, 6))
    hx, hy = p["hock"]
    fg_blur(img, "grass", 640, 1580, 480, 230, col=(20, 30, 30), seed=7)
    cam_move(lt, [(0, hx + 120, hy - 40, 1.8), (2.4, hx + 140, hy - 60, 1.9)])
    hud(lambda im, lt=lt: st(im, 330, "HIND LEGS", 116, CYAN, at=0.1, lt=lt))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (2.4, _s2b), (4.6, _s2c)])


# ---------------------------------------------------------------- 3 not just white fur; males = females
def _s3a(t, lt):   # close-up on the head: pale eye ring stays dim
    img = forest_bg("uv")
    p = draw_deer(img, 420, 1600, 2.0, 1, 0.0, 0.0, "doe", glow=1.0, dim=0.6, open_=blink(t, 8), look=(0.3, 0))
    ex, ey = p["eye"]
    r = 70 + 6 * math.sin(lt * 3)
    d = ImageDraw.Draw(img)
    if lt > 1.0:
        d.ellipse([S(ex - r), S(ey - r), S(ex + r), S(ey + r)], outline=(255, 210, 90), width=int(S(7)))
    cam_move(lt, [(0, ex + 40, ey + 120, 2.0), (3.8, ex + 50, ey + 100, 2.15)])
    hud(lambda im, lt=lt: (st(im, 330, "NOT JUST WHITE FUR", 88, C["white"], at=0.1, lt=lt),
                           st(im, 500, "EYE SPOTS: DIM", 74, C["yellow"], at=1.2, lt=lt, rot=2)))
    return img


def _s3b(t, lt):   # wide: buck and doe side by side, matching glow
    img = forest_bg("uv")
    g = 0.9 + 0.1 * math.sin(lt * 3)
    by = move(lt, 0.1, 0.6, 1600, 1460)
    draw_deer(img, 300, by, 1.15, 1, 0.0, 0.0, "buck", glow=g, dim=0.6, open_=blink(t, 9))
    draw_deer(img, 780, by + 10, 1.1, -1, 0.0, 0.0, "doe", glow=g, dim=0.6, open_=blink(t, 10))
    d = ImageDraw.Draw(img)
    text_center(d, 540, 1300, "=", 140, fill=CYAN)
    cam_move(lt, [(0, 540, 1250, 1.2), (4.3, 540, 1240, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "MALES = FEMALES", 104, UVSTK, fg=C["white"], at=0.3, lt=lt))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.8, _s3b)])


# ---------------------------------------------------------------- 4 seasons + older = brighter
def _s4a(t, lt):   # season tiles with glow meters rising (fall brightest, winter dimmest)
    img = PAPER.copy()
    sunburst(ImageDraw.Draw(img), 540, 1000, lt, (252, 232, 206), n=14, speed=0.2)
    rev = ease_out(prog(lt, 0.2, 1.6))
    season_strip(img, 540, 1050, [1.0, 0.25, 0.6, 0.55], hi=0 if lt > 1.4 else -1, reveal=rev)
    cam_move(lt, [(0, 540, 1060, 1.05), (3.4, 540, 1060, 1.15)])
    hud(lambda im, lt=lt: (st(im, 330, "BRIGHTEST IN FALL", 92, (240, 150, 70), fg=C["white"], at=0.1, lt=lt),
                           st(im, 500, "DIMMEST IN WINTER", 70, (170, 200, 240), at=1.3, lt=lt, rot=2)))
    return img


def _s4b(t, lt):   # older buck glows brighter than a young one
    img = forest_bg("uv")
    draw_deer(img, 330, 1480, 1.35, 1, 0.0, 0.0, "buck", glow=1.0, dim=0.6, open_=blink(t, 11))
    draw_deer(img, 820, 1500, 0.8, -1, 0.0, 0.0, "doe", glow=0.35, dim=0.6, open_=blink(t, 12), expr="wow")
    cam_move(lt, [(0, 560, 1250, 1.25), (2.9, 520, 1260, 1.35)])
    hud(lambda im, lt=lt: st(im, 330, "OLDER = BRIGHTER", 104, C["yellow"], at=0.15, lt=lt, rot=2))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.4, _s4b)])


# ---------------------------------------------------------------- 5 a fall breeding signal?
def _s5a(t, lt):   # dusk medium: buck's glow pulses, doe turns her head; a little heart pops
    img = forest_bg("dusk")
    pulse = 0.7 + 0.3 * math.sin(lt * 5)
    draw_deer(img, 330, 1480, 1.3, 1, 0.0, 0.0, "buck", glow=pulse, dim=0.75, open_=blink(t, 13))
    ht = move(lt, 1.0, 0.8, 0.0, 1.0)
    e, op = face_at(lt, [(0, "happy"), (1.6, "joy")], t=t, seed=14)
    draw_deer(img, 780, 1490, 1.2, -1, 0.0, 0.0, "doe", glow=0.4, dim=0.75, open_=op, expr=e, head_turn=0.3 * ht)
    hp = pop(prog(lt, 2.0, 0.4))
    if hp > 0.05:
        draw_heart(ImageDraw.Draw(img), 560, 1080 - 40 * prog(lt, 2.0, 3.0), 0.9 * hp)
    cam_move(lt, [(0, 550, 1240, 1.35), (5.5, 550, 1230, 1.5)])
    hud(lambda im, lt=lt: (st(im, 330, "A FALL SIGNAL?", 110, (240, 150, 70), fg=C["white"], at=0.1, lt=lt),
                           st(im, 500, "READY TO BREED", 72, C["white"], at=1.0, lt=lt, rot=2)))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a)])


# ---------------------------------------------------------------- 6 follow the glow at dawn & dusk
def _s6a(t, lt):   # high angle: herd in file along a path, glowing tails like trail lights
    img = vgrad(SW, SH, (40, 52, 60), (60, 70, 76)).convert("RGBA"); d = ImageDraw.Draw(img)
    # path seen from above (S curve)
    pts = [(540 + 260 * math.sin(i * 0.35), 300 + i * 80) for i in range(18)]
    LN(d, pts, (90, 86, 80), 150)
    for i in range(30):
        E(d, rnd(41, i) * 1080, rnd(42, i) * 1600 + 200, 60, 50, (40, 70, 50), 0)
    for i in range(5):     # glowing tails moving down the path (enter/leave off-screen)
        u = (lt * 0.12 + i * 0.13)
        if u > 1.2:
            continue
        j = u * 17
        a = min(int(j), 16); fr = j - a
        x = pts[a][0] + (pts[a + 1][0] - pts[a][0]) * fr; y = pts[a][1] + (pts[a + 1][1] - pts[a][1]) * fr
        E(d, x, y - 20, 34, 52, (150, 100, 60), 5)
        E(d, x, y - 60, 20, 20, (150, 100, 60), 4)
        glow(img, x, y + 26, 46, col=UV_HALO, a=150)
        glow(img, x, y + 26, 22, col=CYAN, a=230)
        d = ImageDraw.Draw(img)
    cam_move(lt, [(0, 540, 900, 1.15), (3.3, 540, 1000, 1.22)])
    hud(lambda im, lt=lt: st(im, 330, "FOLLOW THE GLOW", 104, UVSTK, fg=C["white"], at=0.1, lt=lt))
    return img


def _s6b(t, lt):   # low angle at dusk: deer trot past, blurred foreground grass
    img = forest_bg("dusk")
    draw_herd(img, lt, 1500, 1.25, n=3, facing=1, x0=420, speed=170, glow=0.9, dim=0.7, seed=6)
    fg_blur(img, "grass", -40, 1580, 520, 260, col=(40, 40, 50), seed=4)
    fg_blur(img, "grass", 640, 1600, 480, 240, col=(40, 40, 50), seed=9)
    cam_move(lt, [(0, 540, 1300, 1.3), (3.1, 580, 1300, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "DAWN & DUSK", 112, (250, 170, 130), at=0.1, lt=lt, rot=2))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.3, _s6b)])


# ---------------------------------------------------------------- 7 first study + rub marks glow too
def _s7a(t, lt):   # scientist with a checklist board: BODY PART / SEASON / AGE ticks
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    motes(d, t, seed=71, n=12, area=(0, 500, 1080, 1500), col=(240, 226, 200), drift=10)
    draw_person(d, 250, 1560 - 6 * abs(math.sin(lt * 2.2)), 1.9, 0, 1, body=(80, 140, 120), hat=(120, 150, 90), pants=(70, 80, 100),
                arms_up=0.25 * ease_out(prog(lt, 3.4, 0.5)) * (0.7 + 0.3 * math.sin(lt * 5)))
    bx, by = 640, 1110 + 5 * math.sin(lt * 1.3)
    d.rounded_rectangle([S(bx - 230), S(by - 280), S(bx + 230), S(by + 280)], radius=S(26), fill=(250, 244, 230), outline=INK, width=int(S(8)))
    for i, w in enumerate(("BODY PART", "SEASON", "AGE")):
        yy = by - 170 + i * 150
        tick = pop(prog(lt, 1.6 + i * 0.75, 0.35))
        d.rounded_rectangle([S(bx - 190), S(yy - 40), S(bx - 110), S(yy + 40)], radius=S(12), fill=C["white"], outline=INK, width=int(S(6)))
        if tick > 0.05:
            LN(d, [(bx - 175, yy), (bx - 152, yy + 25 * tick), (bx - 115, yy - 35 * tick)], (60, 170, 90), 12)
        text_center(d, bx + 60, yy, w, 44)
    cam_move(lt, [(0, 540, 1150, 1.15), (4.0, 560, 1140, 1.25)])
    hud(lambda im, lt=lt: st(im, 330, "A FIRST IN MAMMALS", 92, C["yellow"], at=0.2, lt=lt))
    return img


def _s7b(t, lt):   # day: buck rubs his antlers on a trunk (anticipation lean, then rub)
    img = forest_bg("day")
    draw_trunk_rub(img, 660, 1560, 0.85, glow=0.0)
    lean = move(lt, 0.2, 0.7, 0.0, 1.0) + (0.15 * math.sin((lt - 0.9) * 9) if lt > 0.9 else 0.0)
    draw_deer(img, 330 + 90 * lean, 1560, 1.3, 1, 0.0, 0.0, "buck", open_=blink(t, 15), stomp=0.2 * lean)
    cam_move(lt, [(0, 520, 1260, 1.35), (3.0, 560, 1250, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "EARLIER THIS YEAR", 90, C["white"], at=0.1, lt=lt, rot=2))
    return img


def _s7c(t, lt):   # same trunk under UV: the rub mark lights up
    img = forest_bg("uv")
    g = ease_out(prog(lt, 0.3, 0.8)) * (0.85 + 0.15 * math.sin(lt * 3.1))
    x, y = draw_trunk_rub(img, 560, 1560, 0.95, glow=g, dim=0.55)
    uv_beam(img, 1100, 900 + 60 * math.sin(lt * 0.9), x, y, w=160, a=int(55 * g))
    motes(ImageDraw.Draw(img), t, seed=72, n=18, area=(250, 700, 950, 1450), col=(190, 170, 255), drift=16)
    cam_move(lt, [(0, 560, 1200, 1.4), (3.7, 560, 1220, 1.6)])
    hud(lambda im, lt=lt: (st(im, 330, "RUB MARKS GLOW TOO", 88, CYAN, at=0.3, lt=lt),
                           st(im, 500, "UGA, JANUARY 2026", 64, C["white"], at=1.0, lt=lt, rot=2)))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (5.6, _s7b), (8.6, _s7c)])


# ---------------------------------------------------------------- 8 humor: no red nose, glowing tail, wink
def s8(t, lt):
    img = forest_bg("uv")
    turn = move(lt, 0.3, 0.6, 0.0, 1.0)
    brighter = 1.0 + 0.6 * ease_out(prog(lt, 3.6, 0.5))
    wk = 1.0 if 4.55 < lt < 5.1 else 0.0
    p = draw_deer(img, 470, 1560, 1.9, 1, 0.0, 0.0, "doe", glow=min(1.0, brighter * 0.75), dim=0.6, head_turn=turn,
                  open_=blink(t, 16), wink=wk, flick=0.6 * ease_out(prog(lt, 3.6, 0.4)))
    if brighter > 1.05:
        tx, ty = p["tail"]
        glow(img, tx, ty, 120 * (brighter - 0.6), col=UV_HALO, a=110)
    d = ImageDraw.Draw(img)
    cr = ease_out(prog(lt, 1.6, 0.5))
    draw_red_dot_cross(d, 760, 900, 46, cross=cr)
    cam_move(lt, [(0, 560, 1250, 1.45), (3.4, 560, 1250, 1.55), (4.6, 560, 1240, 1.6)])
    hud(lambda im, lt=lt: (st(im, 330, "RED NOSE?", 116, C["white"], at=0.1, lt=lt),
                           st(im, 500, "CLOSE ENOUGH", 92, CYAN, at=3.7, lt=lt, rot=3)))
    return img


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img, x = uv_walk(t, lt)
    cam_move(lt, [(0, 560, 1240, 1.6), (2.9, 520, 1240, 1.45)])   # eases back toward the hook framing for the loop
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


def card_hero(d, lt):
    img = d._image
    draw_deer(img, 470, 1000, 1.35, 1, lt * 4, 0.5, "doe", glow=0.8, open_=1.0, expr="joy" if lt > 1.2 else "happy", flick=0.4)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep027/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (1.3, "sparkle"), (st_[1] + 2.9 + 0.5, "tick"), (st_[1] + 5.6 + 0.1, "pop"),
           (st_[2] + 0.15, "pop"), (st_[2] + 2.6, "sparkle"), (st_[3] + 1.25, "pop"), (st_[4] + 0.15, "pop"),
           (st_[4] + 3.55, "pop"), (st_[5] + 2.0, "pop"), (st_[6] + 0.15, "sparkle"), (st_[7] + 1.7, "tick"),
           (st_[7] + 2.45, "tick"), (st_[7] + 3.2, "tick"), (st_[7] + 8.9, "sparkle"), (st_[8] + 1.7, "pop"),
           (st_[8] + 4.75, "boing")]
    run2("ep027", "glowing_deer_uv", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(card_hero), seed=27)
