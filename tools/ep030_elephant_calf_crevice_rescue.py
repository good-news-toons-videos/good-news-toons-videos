"""Episode 030: Thai rangers rescue a one-year-old wild elephant calf from a rock crevice at Phu Wua Wildlife Sanctuary
(Bueng Kan, northeastern Thailand), Dec 6-7, 2026, and reunite her with her mother. STORE PROMO episode.
Sources: Pattaya Mail / TNA (Dec 8-9, 2026), Good News Network (Dec 10, 2026, citing Thailand's DNP)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_elephant import *
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "These elephants wouldn't stop calling.",
    "Rangers found out why. It was late on December 6th, at Phu Wua Wildlife Sanctuary in northeastern Thailand.",
    "Rangers were guiding a herd of 15 to 18 wild elephants out of a cassava plantation, back toward the forest.",
    "But several elephants kept lingering in one spot, making unusual distress calls.",
    "Rangers kept watch through the night, with help from a drone. At dawn, the herd finally moved off, and rangers went in to look.",
    "Stuck in a narrow rock crevice about 1.2 meters deep was a one-year-old female calf. She couldn't move in any direction.",
    "It took the rescue team 30 minutes to pull her out safely.",
    "Then the little calf called out, and her mother answered from somewhere nearby.",
    "Rangers guided her about 500 meters into the forest, right back to mom and the elephant herd. Officials praised their all-night watch.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
NIGHT_GROUND = (52, 64, 70)


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


def calling_herd(d, t, lt, happy=False, calf=False):
    """the hook set: three adults (and later the calf) calling with trunks raised and sound rings."""
    cfg = [(250, 1320, 0.82, 1, 1, 0.0), (600, 1280, 0.95, -1, 2, 0.55), (880, 1350, 0.75, -1, 3, 1.1)]
    for x, y, s_, f, seed, ph in cfg:
        call = 0.5 + 0.5 * math.sin(lt * 2.4 + ph)
        up = 0.55 + 0.45 * call
        expr = ("joy" if happy and seed == 2 else "happy") if happy else ("worried" if seed != 2 else "wow")
        draw_elephant(d, x, y, s_, f, open_=blink(t, seed), expr=expr, trunk_up=up, mouth=call, ear=call, sway=math.sin(t + seed))
        tx, ty = trunk_tip(x, y, s_, f, up, sway=math.sin(t + seed))
        draw_sound_rings(d, tx, ty, lt + ph, col=C["yellow"] if not happy else (255, 236, 150), n=3, facing=f)
    if calf:
        draw_elephant(d, 430, 1400, 0.55, 1, calf=True, open_=blink(t, 9), expr="joy", trunk_up=0.6 + 0.3 * math.sin(lt * 3),
                      mouth=0.6, ear=0.5 + 0.5 * math.sin(lt * 3))


# ---------------------------------------------------------------- 0 hook (night, herd calling)
def s0(t, lt):
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    calling_herd(d, t, lt)
    fg_blur(img, "leaves", -80, 1450, 420, 260, col=(14, 30, 30), seed=2)
    cam_move(lt, [(0, 540, 1100, 1.2), (3.3, 540, 1110, 1.32)])
    hud(lambda im, lt=lt: st(im, 360, "WHY ALL THE CALLING?", 96, C["yellow"], at=-0.3, lt=lt, rot=-3))
    return img


# ---------------------------------------------------------------- 1 rangers / where / when
def _s1a(t, lt):   # medium: ranger with torch turns toward the sound
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    draw_tree_line(d, 1210, [(26, 54, 60), (34, 66, 70)], seed=8, n=6, rmin=120, rmax=180, trunk=(40, 40, 46))
    shadow(d, 420, 1452, 170, 20, col=(40, 50, 56))
    f = -1 if lt < 1.0 else 1
    draw_ranger(d, 420, 1450, 2.1, facing=f, torch=True, img=img, beam_len=520)
    draw_ranger(d, 820, 1460, 1.5, facing=1, torch=True, img=img, beam_len=300)
    cam_move(lt, [(0, 520, 1150, 1.5), (3.0, 560, 1140, 1.62)])
    hud(lambda im, lt=lt: st(im, 360, "RANGERS ON IT", 100, GREEN_STK, fg=C["white"], at=0.1, lt=lt))
    return img


def _s1b(t, lt):   # map: Thailand, pin in the northeast
    img = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA"); d = ImageDraw.Draw(img)
    marks = draw_thailand(d, 560, 1080, 1.0)
    bx, by = marks["bueng_kan"]
    p = pop(prog(lt, 0.5, 0.4))
    if p > 0.05:
        glow(img, bx, by - 40, 90 * p, col=(255, 236, 150), a=120)
        E(d, bx, by - 50 * p, 26 * p, 26 * p, C["pink"], 6)
        LN(d, [(bx, by - 30 * p), (bx, by)], INK, 6)
    cam_move(lt, [(0, 560, 1000, 1.05), (2.6, 640, 900, 1.35)])
    hud(lambda im, lt=lt: (st(im, 330, "PHU WUA SANCTUARY", 86, C["white"], at=0.6, lt=lt),
                           st(im, 490, "NORTHEAST THAILAND", 64, C["yellow"], at=1.2, lt=lt, rot=2)))
    return img


def _s1c(t, lt):   # calendar card: Dec 6, late
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    y = 980 + 100 * (1 - ease_out(prog(lt, 0.0, 0.5)))
    d.rounded_rectangle([S(330), S(y - 220), S(750), S(y + 220)], radius=S(30), fill=(252, 248, 236), outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(330), S(y - 220), S(750), S(y - 110)], radius=S(30), fill=C["pink"], outline=INK, width=int(S(8)))
    text_center(d, 540, y - 165, "DEC", 64, fill=C["white"])
    text_center(d, 540, y + 40, "6", 200)
    craft.motes(d, t, seed=5, n=10, area=(0, 200, 1080, 1100), col=(240, 240, 255), drift=8)
    cam_move(lt, [(0, 540, 1000, 1.25), (2.4, 540, 990, 1.38)])
    hud(lambda im, lt=lt: st(im, 360, "LATE AT NIGHT", 100, C["yellow"], at=0.2, lt=lt, rot=2))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (2.95, _s1b), (5.6, _s1c)])


# ---------------------------------------------------------------- 2 herd in the cassava field -> back to forest
def _field(d, t, rows=(1250, 1340, 1440)):
    for j, y in enumerate(rows):
        for i in range(9):
            draw_cassava(d, 40 + i * 130 + 50 * (j % 2), y, 0.7 + 0.12 * j, t, seed=i + 10 * j, col=(56, 110, 70), stem=(120, 70, 64))


def _s2a(t, lt):   # wide: herd munching in the cassava rows, rangers' torches
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    _field(d, t, rows=(1220,))
    mem = [(150 + i * 190 + 30 * (i % 2), 1290 + 30 * (i % 3), 0.62 + 0.06 * (i % 2), 1 if i % 2 else -1, 20 + i,
            dict(sway=math.sin(t * 1.6 + i), walk=0.0)) for i in range(5)]
    draw_herd(d, mem, t)
    _field(d, t, rows=(1360, 1470))
    draw_ranger(d, 120, 1640, 1.6, facing=1, torch=True, img=img, beam_len=420)
    fg_blur(img, "leaves", 760, 1520, 420, 260, col=(16, 34, 34), seed=4)
    cam_move(lt, [(0, 560, 1250, 1.2), (3.9, 540, 1260, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "15 TO 18 ELEPHANTS", 90, C["yellow"], at=0.2, lt=lt),
                           st(im, 490, "IN A CASSAVA FIELD", 66, C["white"], at=1.0, lt=lt, rot=2)))
    return img


def _s2b(t, lt):   # medium-wide: herd walks left into the trees, rangers guide from behind
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    off = -260 * ease_in_out(prog(lt, 0.0, 3.8))
    mem = [(320 + i * 200 + off, 1320 + 25 * (i % 2), 0.75, -1, 30 + i, dict(walk=1.0, phase=lt * 4 + i)) for i in range(4)]
    draw_herd(d, mem, t)
    draw_ranger(d, 1000 + off * 0.8, 1400, 1.4, phase=lt * 5, facing=-1, run=0.35, torch=True, img=img, beam_len=260)
    fg_blur(img, "leaves", -120, 1380, 300, 420, col=(16, 34, 34), seed=12)
    cam_move(lt, [(0, 560, 1200, 1.3), (3.8, 480, 1200, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "BACK TO THE FOREST", 92, GREEN_STK, fg=C["white"], at=0.2, lt=lt, rot=2))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.9, _s2b)])


# ---------------------------------------------------------------- 3 lingering + distress calls
def _s3a(t, lt):   # medium: two adults circling one spot
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    ang = lt * 0.5
    for i in range(2):
        a = ang + i * math.pi
        x = 540 + 280 * math.cos(a); y = 1330 + 50 * math.sin(a)
        f = -1 if math.sin(a) > 0 else 1
        call = 0.5 + 0.5 * math.sin(lt * 2.6 + i * 1.3)
        draw_elephant(d, x, y, 0.85 - 0.08 * math.sin(a) * -1, f, phase=lt * 3, walk=0.6, open_=blink(t, 40 + i), expr="worried",
                      trunk_up=0.4 + 0.6 * call, mouth=call, ear=call)
        tx, ty = trunk_tip(x, y, 0.85 - 0.08 * math.sin(a) * -1, f, 0.4 + 0.6 * call)
        draw_sound_rings(d, tx, ty, lt + i * 0.4, col=(255, 170, 120), n=3, facing=f)
    E(d, 540, 1345, 60, 14, (40, 46, 52), 0)   # the spot
    cam_move(lt, [(0, 540, 1150, 1.35), (3.2, 540, 1150, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "SAME SPOT, OVER AND OVER", 76, C["white"], at=0.2, lt=lt))
    return img


def _s3b(t, lt):   # close-up: one adult calling, worried eye
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    call = 0.5 + 0.5 * math.sin(lt * 2.6)
    up = 0.5 + 0.5 * call
    expr, op = face_at(lt, [(0, "worried"), (1.6, "wow")], t=t, seed=44)
    draw_elephant(d, 330, 1520, 1.5, 1, open_=op, expr=expr, trunk_up=up, mouth=call, ear=call)
    tx, ty = trunk_tip(330, 1520, 1.5, 1, up)
    draw_sound_rings(d, tx, ty, lt, col=(255, 170, 120), n=3, facing=1)
    fg_blur(img, "leaves", 760, 1250, 380, 420, col=(14, 30, 30), seed=7)
    cam_move(lt, [(0, 560, 1120, 1.75), (2.9, 580, 1100, 1.88)])
    hud(lambda im, lt=lt: st(im, 330, "DISTRESS CALLS", 104, (255, 170, 120), at=0.15, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.4, _s3b)])


# ---------------------------------------------------------------- 4 night watch with a drone -> dawn
def _s4a(t, lt):   # low angle: drone lifts off past a ranger
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    draw_ranger(d, 300, 1560, 2.0, facing=1, arms_up=0.4)
    y = move(lt, 0.3, 1.6, 1300, 900) + 10 * math.sin(lt * 3)
    draw_drone(d, 620, y, 1.4, t)
    fg_blur(img, "grass", -40, 1620, 1160, 200, col=(20, 30, 34), seed=5)
    cam_move(lt, [(0, 520, 1150, 1.45), (2.8, 560, 1050, 1.5)])
    hud(lambda im, lt=lt: st(im, 330, "ALL-NIGHT WATCH", 104, C["yellow"], at=0.2, lt=lt))
    return img


def _s4b(t, lt):   # high angle drone POV, night-vision green: the herd circling the spot
    img = forest_bg("nightvision").copy(); d = ImageDraw.Draw(img)
    for i in range(4):
        a = lt * 0.4 + i * math.pi / 2
        x = 540 + 230 * math.cos(a); y = 1330 + 70 * math.sin(a)
        draw_elephant(d, x, y, 0.55, -1 if math.sin(a) > 0 else 1, phase=lt * 3 + i, walk=0.5, open_=blink(t, 50 + i),
                      expr="worried", far=True)
    camera_cone(img, 540, 600, 540, 1330, 620, col=(200, 255, 200), a=40)
    draw_drone(d, 540, 560 + 8 * math.sin(lt * 2), 0.9, t)
    lay = ImageDraw.Draw(img)
    for (x0, y0, sx, sy) in ((150, 640, 1, 1), (930, 640, -1, 1), (150, 1560, 1, -1), (930, 1560, -1, -1)):   # viewfinder corners
        LN(lay, [(x0, y0 + sy * 70), (x0, y0), (x0 + sx * 70, y0)], (210, 255, 210), 8)
    rec = (t * 1.5) % 1 < 0.6
    if rec:
        E(d, 190, 700, 14, 14, (255, 90, 90), 0)
    cam_move(lt, [(0, 540, 1000, 1.0), (3.3, 540, 1060, 1.12)])
    hud(lambda im, lt=lt: st(im, 330, "DRONE ON WATCH", 100, C["white"], at=0.2, lt=lt, rot=2))
    return img


def _s4c(t, lt):   # dawn wide: herd walks off right, rangers walk in from the left
    img = forest_bg("dawn").copy(); d = ImageDraw.Draw(img)
    off = 380 * ease_in_out(prog(lt, 0.0, 2.6))
    mem = [(560 + i * 170 + off, 1250 + 20 * (i % 2), 0.55, 1, 60 + i, dict(walk=1.0, phase=lt * 4 + i)) for i in range(3)]
    draw_herd(d, mem, t)
    for i in range(2):
        draw_ranger(d, 60 + 160 * ease_out(prog(lt, 0.4, 2.0)) + i * 130, 1420 + 20 * i, 1.3, phase=lt * 6 + i, facing=1, run=0.4)
    craft.motes(d, t, seed=8, n=12, area=(0, 700, 1080, 1300), col=(255, 240, 210), drift=10)
    cam_move(lt, [(0, 520, 1180, 1.15), (2.6, 560, 1180, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "AT DAWN", 120, (255, 190, 150), at=0.15, lt=lt))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (2.9, _s4b), (5.9, _s4c)])


# ---------------------------------------------------------------- 5 the calf in the crevice
RIM = 1180


def _s5a(t, lt):   # rim view: rangers peer down, the calf's head peeks out of the crack
    img = forest_bg("dawn").copy(); d = ImageDraw.Draw(img)
    rise = ease_out(prog(lt, 0.4, 0.8))
    expr, op = face_at(lt, [(0, "worried")], t=t, seed=70)
    draw_elephant(d, 520, RIM + 200 - 80 * rise, 0.9, 1, calf=True, open_=op, expr=expr, ear=0.3 + 0.2 * math.sin(lt * 2))
    draw_ground_front(d, RIM, 560, gap=420, col=(156, 150, 110))
    draw_ranger(d, 260, RIM + 10, 1.3, facing=1)
    draw_ranger(d, 840, RIM + 10, 1.3, facing=-1)
    fg_blur(img, "rock", 700, 1560, 520, 220, col=(90, 80, 64), seed=3)
    cam_move(lt, [(0, 540, 1050, 1.35), (2.9, 540, 1040, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "A CALF, STUCK!", 108, C["pink"], fg=C["white"], at=0.6, lt=lt))
    return img


def _s5b(t, lt):   # cut-away: the slot, the calf wedged in it, 1.2 m ruler
    img = forest_bg("dawn").copy(); d = ImageDraw.Draw(img)
    rim, depth = 1000, 380
    draw_crevice_section(d, 540, rim, depth, wt=300, wb=240)
    draw_elephant(d, 515, rim + depth - 4, 0.8, 1, calf=True, open_=blink(t, 71), expr="worried", sway=0.2 * math.sin(lt * 2))
    draw_crevice_lips(d, 540, rim, depth, wt=300, wb=240)
    gy = rim + depth * ease_out(prog(lt, 0.3, 0.9))
    draw_depth_ruler(d, 820, rim, max(rim + 4, gy))
    cam_move(lt, [(0, 600, 1100, 1.3), (3.0, 620, 1120, 1.4)])
    hud(lambda im, lt=lt: (st(im, 330, "ABOUT 1.2 M DEEP", 100, C["yellow"], at=0.9, lt=lt),
                           st(im, 490, "A NARROW ROCK CREVICE", 64, C["white"], at=1.4, lt=lt, rot=2)))
    return img


def _s5c(t, lt):   # macro insert: the calf's face between the rocks
    img = Image.new("RGBA", (SW, SH), ROCK["slot"] + (255,)); d = ImageDraw.Draw(img)
    expr, op = face_at(lt, [(0, "worried")], t=t, seed=72)
    draw_elephant(d, 300, 1900, 3.0, 1, calf=True, open_=op, expr=expr, ear=0.2 * math.sin(lt * 2), sway=0.15 * math.sin(lt * 1.5))
    poly(d, [(-40, 300), (250, 300), (200, 900), (260, 1500), (-40, 1700)], ROCK["rock_l"], 8)
    poly(d, [(1120, 300), (900, 300), (980, 1000), (890, 1600), (1120, 1700)], ROCK["rock"], 8)
    fg_blur(img, "rock", -80, 1400, 500, 400, col=(70, 60, 54), seed=9)
    cam_move(lt, [(0, 600, 1000, 1.1), (3.0, 620, 980, 1.2)])
    hud(lambda im, lt=lt: (st(im, 330, "1 YEAR OLD", 120, C["white"], at=0.15, lt=lt, rot=2),
                           st(im, 500, "COULDN'T MOVE", 76, C["pink"], fg=C["white"], at=1.8, lt=lt)))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.0, _s5b), (6.3, _s5c)])


# ---------------------------------------------------------------- 6 the pull: 30 minutes, out safely
def s6(t, lt):
    img = forest_bg("dawn").copy(); d = ImageDraw.Draw(img)
    rim = 1260
    lift = move(lt, 1.0, 1.3, 0.0, 1.0, antic=0.08)
    cy = rim + 170 - 160 * lift
    expr, op = face_at(lt, [(0, "worried"), (2.2, "joy")], t=t, seed=80)
    calf_x = 620
    draw_elephant(d, calf_x, cy, 0.95, 1, calf=True, open_=op, expr=expr, ear=0.5 + 0.5 * math.sin(lt * 4) * (lift > 0.9))
    draw_ground_front(d, rim, 640, gap=460, col=(156, 150, 110))
    lean = 0.35 + 0.65 * ease_in_out(prog(lt, 0.2, 0.8)) - 0.6 * ease_out(prog(lt, 2.0, 0.6))
    hands = []
    for i, x in enumerate((250, 390)):
        hands.append(draw_ranger_pull(img, x, rim + 20 + 10 * i, 1.5 - 0.1 * i, 1, lean))
    harness = (calf_x - 30, cy - 120)
    for hx, hy in hands:
        LN(d, [(hx, hy), harness], (220, 190, 120), 10)
    if lt > 2.3:
        for i in range(8):   # dust puffs
            a = i / 8 * math.pi
            r = 60 + 160 * ease_out(prog(lt, 2.3, 0.8))
            E(d, 640 + math.cos(a) * r * 1.6, rim - math.sin(a) * r * 0.4, 26 * (1 - prog(lt, 2.3, 1.0)), 18 * (1 - prog(lt, 2.3, 1.0)), (230, 220, 190), 0)
    shake(lt, 2.3, amp=10)
    cam_move(lt, [(0, 560, 1180, 1.4), (2.2, 560, 1120, 1.32), (4.3, 560, 1110, 1.4)])

    def hudf(im, lt=lt):
        st(im, 330, "30 MINUTES", 120, C["yellow"], at=0.2, lt=lt, rot=-2)
        if lt > 2.35:
            st(im, 500, "OUT SAFELY!", 96, GREEN_STK, fg=C["white"], at=2.35, lt=lt, rot=2)
    hud(hudf)
    return img


# ---------------------------------------------------------------- 7 calf calls, mother answers
def _s7a(t, lt):   # close-up of the calf calling
    img = forest_bg("day").copy(); d = ImageDraw.Draw(img)
    call = ease_out(prog(lt, 0.2, 0.5))
    draw_elephant(d, 420, 1500, 1.4, 1, calf=True, open_=blink(t, 90), expr="wow", trunk_up=0.8 * call, mouth=call, ear=call)
    tx, ty = trunk_tip(420, 1500, 1.4, 1, 0.8 * call, calf=True)
    if call > 0.5:
        draw_sound_rings(d, tx, ty, lt, col=(255, 236, 150), n=3, facing=1)
    fg_blur(img, "leaves", 760, 1300, 380, 380, col=(30, 80, 50), seed=11)
    cam_move(lt, [(0, 560, 1080, 1.8), (2.3, 580, 1060, 1.92)])
    hud(lambda im, lt=lt: st(im, 330, "SHE CALLED OUT", 100, C["white"], at=0.2, lt=lt))
    return img


def _s7b(t, lt):   # two-shot: mom answers from the trees
    img = forest_bg("day").copy(); d = ImageDraw.Draw(img)
    c1 = 0.5 + 0.5 * math.sin(lt * 3)
    draw_elephant(d, 240, 1420, 0.75, 1, calf=True, open_=blink(t, 91), expr="wow" if lt < 0.6 else "joy", trunk_up=0.7, mouth=c1, ear=c1)
    tx, ty = trunk_tip(240, 1420, 0.75, 1, 0.7, calf=True)
    draw_sound_rings(d, tx, ty, lt, col=(255, 236, 150), n=2, facing=1)
    ans = ease_out(prog(lt, 0.4, 0.5))
    draw_elephant(d, 800, 1350, 1.05, -1, open_=blink(t, 92), expr="joy" if lt > 1.0 else "wow", trunk_up=ans, mouth=ans, ear=ans)
    if ans > 0.5:
        mx, my = trunk_tip(800, 1350, 1.05, -1, ans)
        draw_sound_rings(d, mx, my, lt + 0.3, col=C["pink"], n=3, facing=-1)
    fg_blur(img, "leaves", 880, 1380, 300, 400, col=(30, 80, 50), seed=14)
    cam_move(lt, [(0, 540, 1150, 1.2), (2.4, 540, 1150, 1.28)])
    hud(lambda im, lt=lt: st(im, 330, "MOM ANSWERED!", 104, C["pink"], fg=C["white"], at=0.5, lt=lt, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (2.2, _s7b)])


# ---------------------------------------------------------------- 8 500 m back to mom + praise
def _s8a(t, lt):   # high angle: dotted 500 m route from the crack into the trees, calf trotting along it
    img = vgrad(SW, SH, (150, 196, 120), (120, 176, 100)).convert("RGBA"); d = ImageDraw.Draw(img)
    for i in range(16):   # tree canopies seen from above
        x = 80 + (i % 4) * 280 + 60 * rnd(3, i); y = 520 + (i // 4) * 120 + 30 * rnd(4, i)
        E(d, x, y, 120, 70, (60, 130, 80) if i % 2 else (50, 116, 72), 5)
    poly(d, [(560, 1500), (620, 1470), (680, 1500), (640, 1520)], ROCK["slot"], 5)
    pts = [(620, 1490), (560, 1300), (680, 1100), (600, 930), (640, 760)]
    u = ease_in_out(prog(lt, 0.3, 3.0))
    draw_dotted_path(d, pts, u)
    # calf position along the path
    seg = len(pts) - 1
    pos = u * seg
    k_ = min(seg - 1, int(pos)); v = pos - k_
    cx = pts[k_][0] + (pts[k_ + 1][0] - pts[k_][0]) * v; cy = pts[k_][1] + (pts[k_ + 1][1] - pts[k_][1]) * v
    draw_elephant(d, cx, cy + 30, 0.35, 1, calf=True, phase=lt * 8, walk=1.0, open_=blink(t, 93), expr="joy")
    draw_ranger(d, cx - 110, cy + 60, 0.7, phase=lt * 8, facing=1, run=0.4)
    cam_move(lt, [(0, 620, 1350, 1.35), (3.6, 640, 950, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "ABOUT 500 METERS", 100, C["yellow"], at=0.3, lt=lt))
    return img


def _s8b(t, lt):   # reunion: calf trots in, trunks touch, heart
    img = forest_bg("day").copy(); d = ImageDraw.Draw(img)
    x = move(lt, 0.0, 1.4, 120, 430, antic=0.05)
    draw_elephant(d, 760, 1380, 1.15, -1, open_=blink(t, 95), expr="joy", trunk_up=0.15 + 0.1 * math.sin(lt * 2), ear=0.5 + 0.5 * math.sin(lt * 3))
    draw_elephant(d, x, 1420, 0.7, 1, calf=True, phase=lt * 8, walk=1.0 - prog(lt, 1.2, 0.3), open_=blink(t, 96), expr="joy",
                  trunk_up=0.3 * prog(lt, 1.4, 0.4))
    hp = pop(prog(lt, 1.6, 0.4))
    if hp > 0.05:
        draw_heart(d, 600, 900 - 30 * prog(lt, 1.6, 2.0), 1.2 * hp)
    draw_herd(d, [(1000, 1300, 0.6, -1, 97, {}), (60, 1290, 0.55, 1, 98, {})], t)
    fg_blur(img, "leaves", -60, 1520, 360, 260, col=(30, 80, 50), seed=13)
    cam_move(lt, [(0, 560, 1150, 1.35), (2.9, 560, 1130, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "BACK WITH MOM", 104, GREEN_STK, fg=C["white"], at=1.3, lt=lt, rot=2))
    return img


def _s8c(t, lt):   # rangers wave, praise sticker
    img = forest_bg("day").copy(); d = ImageDraw.Draw(img)
    draw_herd(d, [(820, 1230, 0.55, 1, 99, dict(walk=1.0, phase=lt * 4)), (980, 1250, 0.4, 1, 100, dict(calf=True, walk=1.0, phase=lt * 5))], t)
    for i, x in enumerate((260, 470)):
        draw_ranger(d, x, 1480 + 20 * i, 1.6, facing=1, arms_up=0.5 + 0.5 * math.sin(lt * 4 + i))
    craft.motes(d, t, seed=9, n=10, area=(0, 500, 1080, 1300), col=(255, 250, 210), drift=10)
    cam_move(lt, [(0, 520, 1200, 1.3), (2.6, 540, 1200, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "ALL-NIGHT WATCH PRAISED", 80, C["yellow"], at=0.2, lt=lt))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.6, _s8b), (6.6, _s8c)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook: same night set, now happy, calf home)
def s9(t, lt):
    img = forest_bg("night").copy(); d = ImageDraw.Draw(img)
    calling_herd(d, t, lt, happy=True, calf=True)
    fg_blur(img, "leaves", -80, 1450, 420, 260, col=(14, 30, 30), seed=2)
    cam_move(lt, [(0, 540, 1120, 1.3), (3.0, 540, 1110, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


def hero(d, lt):
    """the happy calf on the store end card."""
    draw_elephant(d, 470, 960, 1.0, 1, calf=True, open_=blink(lt + 1.0, 3), expr="joy", trunk_up=0.5 + 0.2 * math.sin(lt * 3),
                  ear=0.5 + 0.5 * math.sin(lt * 3), mouth=0.3)


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep030/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 2.95 + 0.6, "pop"), (st_[2] + 0.3, "pop"), (st_[3] + 3.6, "pop"),
           (st_[4] + 0.3, "tick"), (st_[5] + 0.7, "pop"), (st_[5] + 3.0 + 1.0, "pop"), (st_[6] + 2.35, "sparkle"),
           (st_[7] + 2.2 + 0.6, "sparkle"), (st_[8] + 0.4, "pop"), (st_[8] + 3.6 + 1.7, "sparkle"), (st_[9] + 0.2, "pop")]
    run2("ep030", "elephant_calf_crevice_rescue", LINES, SCENES, sfx=SFX, promo_card=promo_card_scene(hero), seed=30)
