"""Episode 028: CRYSTAL-SIX phase III trial (Brazil) tests freezing small breast tumors (cryoablation) instead of surgery;
early results presented at RSNA 2026 in Chicago. Serious health story: no humor, no promo, nothing graphic.
Sources: RSNA press release via EurekAlert (Dec 1, 2026), AuntMinnie (Dec 1, 2026), ASCO Post (Dec 3, 2026)."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import *
from cast_clinic import *
from cast_health import draw_token, draw_badge
from cast_outback import draw_pin
import craft
from craft import camera, cam_move, hud, move, blink, face_at, fg_blur, glow, motes, shadow, rnd, shake, squash, beats
from epkit import run2, REPO

LINES = [
    "Freezing breast tumors versus surgery.",
    "Early results are in from a phase three trial at 15 centers in Brazil, led by Dr. Vanessa Sanvido in São Paulo.",
    "It's called cryoablation. Guided by ultrasound, a thin probe freezes and destroys the cancer.",
    "It's done under local anesthesia, as an outpatient procedure, and patients go home the same day.",
    "The trial is for women with a single invasive tumor, two centimeters or smaller. 163 were randomly assigned to freezing or surgery.",
    "Early results were shared at a radiology meeting in Chicago: every freezing procedure was a technical success, with no serious complications.",
    "So far, no tumors have come back, though follow-up has averaged only about seven months.",
    "Patients were back to normal activities the next day. The real test is the five-year mark.",
    "For now, it's a hopeful sign that some women may one day skip surgery altogether.",
    "Follow for a little good news every day.",
]

GREEN_STK = (90, 200, 120)
ICE_STK = (150, 214, 250)
PAPER = vgrad(SW, SH, (255, 247, 236), (246, 232, 210)).convert("RGBA")
COOL = vgrad(SW, SH, (214, 238, 255), (176, 214, 246)).convert("RGBA")
WARM = vgrad(SW, SH, (255, 236, 220), (250, 214, 196)).convert("RGBA")


def st(im, y, text, size, bg, fg=C["ink"], at=0.0, lt=0.0, rot=-2, cx=470, maxw=660):
    """sticker that always fits inside the safe area (shrinks long text)."""
    while text_w(text, size) > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg, scale=pop(prog(lt, at, 0.3)), rot=rot)


# ---------------------------------------------------------------- shared: the FREEZE vs SURGERY split (hook + loop)
def split(t, lt, ice):
    img = COOL.copy(); d = ImageDraw.Draw(img)
    d.rectangle([S(540), 0, SW, SH], fill=WARM.getpixel((10, 1500))[:3])
    LN(d, [(540, 560), (540, 1420)], INK, 8)
    glow(img, 290, 990, 190, col=(230, 246, 255), a=120)
    draw_tissue(d, 290, 990, 200, t, ice=ice)
    for i in range(10):                           # frosty specks drifting up on the cold side
        y = 1300 - ((t * 60 + rnd(5, i) * 700) % 700)
        x = 80 + rnd(6, i) * 400
        draw_snowflake(d, x, y, 10 + 8 * rnd(7, i), (255, 255, 255), rot=t)
    sw = 0.08 * math.sin(t * 2.2)
    E(d, 800, 990, 190, 190, (255, 226, 206), 0)
    draw_scalpel_icon(d, 800, 990, 2.3, ang=-0.7 + sw)
    text_center(d, 290, 1290, "FREEZE", 64, fill=(40, 110, 170))
    text_center(d, 800, 1290, "SURGERY", 64, fill=(190, 100, 70))
    return img


# ---------------------------------------------------------------- 0 hook
def s0(t, lt):
    img = split(t, lt, ice=0.35 + 0.65 * ease_out(prog(lt, 0.0, 2.6)))
    cam_move(lt, [(0, 540, 1000, 1.08), (3.2, 470, 1000, 1.22)])
    hud(lambda im, lt=lt: (st(im, 330, "FREEZE vs SURGERY", 104, C["yellow"], at=-0.4, lt=lt, rot=-3),
                           st(im, 500, "SMALL BREAST TUMORS", 66, C["white"], at=0.9, lt=lt, rot=2)))
    return img


# ---------------------------------------------------------------- 1 early results / 15 centres / Sao Paulo
def _s1a(t, lt):   # macro insert: results clipboard, ticks drawing in
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    y = move(lt, 0.0, 0.8, 1180, 1000)
    d.rounded_rectangle([S(250), S(y - 380), S(830), S(y + 380)], radius=S(26), fill=(190, 140, 90), outline=INK, width=int(S(9)))
    d.rectangle([S(300), S(y - 320), S(780), S(y + 340)], fill=(255, 255, 255), outline=INK, width=int(S(5)))
    d.rounded_rectangle([S(440), S(y - 410), S(640), S(y - 340)], radius=S(16), fill=(200, 205, 215), outline=INK, width=int(S(6)))
    for k in range(4):
        yy = y - 220 + k * 140
        u = prog(lt, 0.9 + k * 0.45, 0.35)
        E(d, 370, yy, 30, 30, (236, 240, 246), 5)
        if u > 0:
            LN(d, [(352, yy), (366, yy + 16), (366 + 30 * u, yy - 16 * u)], (60, 170, 110), 9)
        LN(d, [(430, yy), (430 + 290 * prog(lt, 0.7 + k * 0.45, 0.4), yy)], (180, 186, 200), 12)
    cam_move(lt, [(0, 540, 1000, 1.25), (3.0, 540, 980, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "EARLY RESULTS", 108, C["yellow"], at=0.15, lt=lt))
    return img


def _s1b(t, lt):   # high-angle map: 15 pins drop in
    img = vgrad(SW, SH, (120, 190, 230), (90, 160, 214)).convert("RGBA"); d = ImageDraw.Draw(img)
    cx, cy, w, h = 560, 1000, 760, 800
    draw_brazil(d, cx, cy, w, h)
    n = 0
    for i, (u, v) in enumerate(CENTRES):
        p = prog(lt, 0.2 + i * 0.12, 0.3)
        if p <= 0: continue
        n += 1
        x, y = brazil_xy(u, v, cx, cy, w, h)
        draw_pin(d, x, y - 60 * (1 - ease_out(p)), 0.62 * pop(p), C["pink"])
    cam_move(lt, [(0, 560, 1000, 1.05), (2.7, 600, 1080, 1.2)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"{n} CENTERS", 110, C["white"], at=0.1, lt=lt),
                                st(im, 500, "BRAZIL · PHASE III", 70, GREEN_STK, fg=C["white"], at=0.6, lt=lt, rot=2)))
    return img


def _s1c(t, lt):   # medium: the lead doctor, Sao Paulo pin glowing behind
    img = clinic_bg(); d = ImageDraw.Draw(img)
    expr, op = face_at(lt, [(0, "happy")], t=t, seed=3)
    by = 1230 + 3 * math.sin(t * 1.4)
    shadow(d, 560, 1232, 220, 30, col=CL["floor_d"])
    draw_doctor(d, 560, by, 2.0, facing=-1, t=t, open_=op, point=ease_out(prog(lt, 0.4, 0.5)) * (0.85 + 0.15 * math.sin(lt * 2.4)))
    fg_blur(img, "leaves", -60, 1260, 360, 260, col=(50, 110, 70), seed=5)
    cam_move(lt, [(0, 560, 1000, 1.5), (2.4, 560, 980, 1.6)])
    hud(lambda im, lt=lt: (st(im, 330, "DR. VANESSA SANVIDO", 82, C["white"], at=0.1, lt=lt),
                           st(im, 500, "SÃO PAULO", 84, C["yellow"], at=0.5, lt=lt, rot=2)))
    return img


def s1(t, lt):
    return beats(t, lt, [(0.0, _s1a), (3.0, _s1b), (5.6, _s1c)])


# ---------------------------------------------------------------- 2 what cryoablation is
def _s2a(t, lt):   # medium: doctor at the ultrasound screen
    img = clinic_bg(); d = ImageDraw.Draw(img)
    expr, op = face_at(lt, [(0, "happy")], t=t, seed=11)
    shadow(d, 640, 1232, 300, 34, col=CL["floor_d"])
    draw_ultrasound(d, 640, 1232, 1.6, t, ice=ease_in_out(prog(lt, 1.0, 2.0)))
    draw_doctor(d, 300, 1232, 1.7, facing=1, t=t, open_=op, point=ease_out(prog(lt, 0.6, 0.5)))
    cam_move(lt, [(0, 560, 900, 1.45), (3.2, 620, 860, 1.6)])
    hud(lambda im, lt=lt: st(im, 330, "CRYOABLATION", 112, ICE_STK, at=0.1, lt=lt))
    return img


def _s2b(t, lt):   # macro insert: probe slides in (anticipation), ice ball grows around the dot
    img = COOL.copy(); d = ImageDraw.Draw(img)
    ice = ease_out(prog(lt, 1.2, 2.4))
    if ice > 0.05:
        glow(img, 540, 1000, 260 * ice, col=(230, 246, 255), a=120)
    draw_tissue(d, 540, 1000, 330, t, ice=ice)
    tipx = move(lt, 0.0, 1.1, 1020, 560, antic=0.08)
    draw_probe(d, tipx + 360, 760, tipx, 990, 1.3)
    cam_move(lt, [(0, 560, 980, 1.15), (4.0, 540, 1000, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "FREEZES THE TUMOR", 96, ICE_STK, at=0.1, lt=lt),
                           st(im, 500, "THIN PROBE + ULTRASOUND", 64, C["white"], at=1.4, lt=lt, rot=2)))
    return img


def s2(t, lt):
    return beats(t, lt, [(0.0, _s2a), (3.3, _s2b)])


# ---------------------------------------------------------------- 3 local anesthesia, home same day
def _s3a(t, lt):   # wide clinic: patient relaxed in the chair, doctor beside
    img = clinic_bg(); d = ImageDraw.Draw(img)
    expr, op = face_at(lt, [(0, "happy")], t=t, seed=21)
    shadow(d, 470, 1232, 260, 30, col=CL["floor_d"])
    draw_seated(d, 470, 1232, 1.7, facing=1, t=t, open_=blink(t, 4))
    draw_doctor(d, 830, 1232, 1.55, facing=-1, t=t, open_=op)
    motes(d, t, seed=6, n=10, area=(100, 520, 480, 900), col=(255, 250, 220))
    cam_move(lt, [(0, 560, 1000, 1.08), (3.0, 560, 1020, 1.16)])
    hud(lambda im, lt=lt: (st(im, 330, "LOCAL ANESTHESIA", 100, C["white"], at=0.1, lt=lt),
                           st(im, 500, "OUTPATIENT", 84, GREEN_STK, fg=C["white"], at=0.9, lt=lt, rot=2)))
    return img


def _s3b(t, lt):   # door swings open to a sunny path, patient walks out
    img = clinic_bg(); d = ImageDraw.Draw(img)
    op = ease_in_out(prog(lt, 0.1, 1.0))
    draw_home_door(d, 560, 1232, 1.5, open_=op)
    px = 300 + 230 * ease_in_out(prog(lt, 0.6, 2.2))
    sc = 1.55 - 0.35 * ease_in_out(prog(lt, 1.6, 1.4))
    draw_woman(d, px, 1232 - 30 * (1.55 - sc), sc, lt * 7, 1, body=(255, 150, 120), skin=CL["skin1"], hair=CL["hair1"], run=0.35)
    cam_move(lt, [(0, 540, 1000, 1.35), (3.0, 560, 960, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "HOME SAME DAY", 108, C["yellow"], at=0.2, lt=lt, rot=2))
    return img


def s3(t, lt):
    return beats(t, lt, [(0.0, _s3a), (3.1, _s3b)])


# ---------------------------------------------------------------- 4 who qualifies, 163 randomised
def _s4a(t, lt):   # macro: ruler insert, dot sits inside the 2 cm mark
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_tissue(d, 540, 900, 300, t, ice=0.0)
    ry = move(lt, 0.0, 0.8, 1500, 1260)
    draw_ruler(d, 340, ry, cm=3, px_per_cm=200)
    br = pop(prog(lt, 1.0, 0.4))
    if br > 0.05:   # bracket showing 2 cm over the dot
        LN(d, [(340, 1150), (340, 1110), (740, 1110), (740, 1150)], C["pink"], 10 * br)
        d.ellipse([S(540 - 200 * br), S(900 - 200 * br), S(540 + 200 * br), S(900 + 200 * br)], outline=C["pink"], width=int(S(7)))
    cam_move(lt, [(0, 540, 1050, 1.2), (3.6, 540, 1060, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "2 CM OR SMALLER", 104, C["white"], at=0.1, lt=lt),
                           st(im, 500, "ONE INVASIVE TUMOR", 70, C["pink"], fg=C["white"], at=1.0, lt=lt, rot=2)))
    return img


def _s4b(t, lt):   # wide: tokens line up, counter climbs to 163
    img = vgrad(SW, SH, (236, 232, 250), (214, 208, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    n = int(163 * ease_in_out(prog(lt, 0.2, 2.6)))
    lit = int(60 * ease_in_out(prog(lt, 0.2, 2.6)))
    for i in range(60):
        x = 150 + (i % 10) * 88; y = 760 + (i // 10) * 110
        if i < lit:
            draw_token(d, x, y + 4 * math.sin(t * 3 + i), 0.95, skin=[CL["skin1"], CL["skin2"], CL["skin3"]][i % 3],
                       shirt=[(150, 196, 240), (240, 160, 190), (170, 220, 170)][i % 3])
        else:
            draw_token(d, x, y, 0.95, grey=1.0, happy=False)
    cam_move(lt, [(0, 540, 1000, 1.05), (3.4, 540, 1020, 1.14)])
    hud(lambda im, lt=lt, n=n: (st(im, 330, f"{n} WOMEN", 116, C["yellow"], at=0.05, lt=lt),
                                st(im, 500, "RANDOMLY ASSIGNED", 72, C["white"], at=1.4, lt=lt, rot=2)))
    return img


def _s4c(t, lt):   # medium, low angle: the two doors open
    img = vgrad(SW, SH, (236, 232, 250), (214, 208, 240)).convert("RGBA"); d = ImageDraw.Draw(img)
    d.rectangle([0, S(1300), SW, SH], fill=(196, 190, 226))
    draw_doors(d, 540, 1300, t, open_l=prog(lt, 0.3, 0.8), open_r=prog(lt, 0.6, 0.8), w=300, h=600, gap=420)
    for i in range(3):   # tokens stepping toward each door
        u = ease_in_out(prog(lt, 0.4 + i * 0.3, 1.2))
        draw_token(d, 540 - 40 - 170 * u, 1360 - 40 * u, 0.9, skin=CL["skin2"], shirt=(150, 196, 240))
        draw_token(d, 540 + 40 + 170 * u, 1360 - 40 * u, 0.9, skin=CL["skin1"], shirt=(240, 160, 190))
    fg_blur(img, "bar", -40, 1580, 1160, 120, col=(120, 110, 160), seed=9)
    cam_move(lt, [(0, 540, 1000, 1.18), (3.0, 540, 980, 1.28)])
    hud(lambda im, lt=lt: (st(im, 330, "FREEZING", 96, ICE_STK, at=0.1, lt=lt, cx=330, rot=-3),
                           st(im, 500, "OR SURGERY", 90, (250, 200, 160), at=0.5, lt=lt, cx=560, rot=2)))
    return img


def s4(t, lt):
    return beats(t, lt, [(0.0, _s4a), (3.6, _s4b), (6.9, _s4c)])


# ---------------------------------------------------------------- 5 Chicago meeting, technical success, no serious complications
def _s5a(t, lt):   # wide: radiology meeting hall, slide reveals a check
    img = Image.new("RGBA", (SW, SH)); d = ImageDraw.Draw(img)
    draw_stage(d, t, slide=prog(lt, 1.2, 0.5))
    draw_doctor(d, 770, 1180, 1.0, facing=-1, t=t)
    cam_move(lt, [(0, 540, 1000, 1.06), (3.4, 540, 900, 1.2)])
    hud(lambda im, lt=lt: st(im, 330, "SHARED IN CHICAGO", 100, C["white"], at=0.1, lt=lt))
    return img


def _s5b(t, lt):   # macro: big badge pops with overshoot + sparkle
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 1000, lt, (252, 232, 206), n=14, speed=0.2)
    sc = pop(prog(lt, 0.15, 0.45))
    if sc > 0.05:
        glow(img, 540, 1000, 240 * sc, col=(255, 240, 170), a=110)
        draw_badge(d, 540, 1000, 230 * sc, col=(70, 190, 120), t=t)
    for i in range(8):
        tw = 0.5 + 0.5 * math.sin(t * 5 + i * 1.3)
        a = i / 8 * 2 * math.pi + lt * 0.3
        draw_snowflake(d, 540 + math.cos(a) * 340, 1000 + math.sin(a) * 340, 16 + 12 * tw, (150, 214, 250), rot=t)
    cam_move(lt, [(0, 540, 1000, 1.2), (3.2, 540, 1000, 1.3)])
    hud(lambda im, lt=lt: (st(im, 330, "100% TECHNICAL SUCCESS", 86, GREEN_STK, fg=C["white"], at=0.2, lt=lt),
                           st(im, 500, "EVERY FREEZING PROCEDURE", 62, C["white"], at=0.8, lt=lt, rot=2)))
    return img


def _s5c(t, lt):   # medium: shield, calm patient beside it
    img = COOL.copy(); d = ImageDraw.Draw(img)
    s = pop(prog(lt, 0.1, 0.45))
    if s > 0.05:
        draw_shield(d, 650, 950, 210 * s)
    shadow(d, 300, 1302, 200, 30, col=(150, 186, 220))
    draw_seated(d, 300, 1300, 1.5, facing=1, t=t, open_=blink(t, 9), chair=True)
    cam_move(lt, [(0, 520, 1000, 1.3), (2.9, 540, 1000, 1.4)])
    hud(lambda im, lt=lt: st(im, 330, "NO SERIOUS COMPLICATIONS", 80, C["white"], at=0.15, lt=lt))
    return img


def s5(t, lt):
    return beats(t, lt, [(0.0, _s5a), (3.4, _s5b), (6.6, _s5c)])


# ---------------------------------------------------------------- 6 no recurrence so far, ~7 months follow-up
def _s6a(t, lt):   # macro: the ice fades and the disc is clear
    img = COOL.copy(); d = ImageDraw.Draw(img)
    clear = ease_in_out(prog(lt, 0.3, 1.8))
    draw_tissue(d, 540, 1000, 330, t, ice=1.0, clear=clear)
    if clear > 0.6:
        glow(img, 540, 1000, 260, col=(255, 236, 236), a=int(90 * (clear - 0.6) / 0.4))
    fg_blur(img, "rock", 760, 1340, 420, 220, col=(120, 160, 200), seed=4)
    cam_move(lt, [(0, 540, 1000, 1.3), (3.0, 540, 1000, 1.45)])
    hud(lambda im, lt=lt: st(im, 330, "NO RECURRENCE SO FAR", 88, GREEN_STK, fg=C["white"], at=0.2, lt=lt))
    return img


def _s6b(t, lt):   # close-up: timeline marker grows to ~7 months
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_timeline(d, 160, 920, 1020, t, months=7, show5=0.0, marker=ease_out(prog(lt, 0.2, 1.4)))
    mx = 160 + 760 * 7 / 60
    if lt > 1.5:
        text_center(d, mx + 20, 900, "~7 MO", 48, fill=C["pink"])
    cam_move(lt, [(0, 420, 1000, 1.6), (3.2, 380, 1000, 1.8)])
    hud(lambda im, lt=lt: st(im, 330, "~7 MONTHS FOLLOW-UP", 90, C["white"], at=0.2, lt=lt))
    return img


def s6(t, lt):
    return beats(t, lt, [(0.0, _s6a), (3.1, _s6b)])


# ---------------------------------------------------------------- 7 back to normal next day, five-year test
def _s7a(t, lt):   # wide park: the patient strolls in morning sun
    img = vgrad(SW, SH, (170, 220, 255), (255, 236, 210)).convert("RGBA"); d = ImageDraw.Draw(img)
    sunburst(d, 820, 620, lt, (255, 230, 180), n=14, speed=0.15)
    E(d, 820, 620, 90, 90, C["sun"], 0)
    wavy_band(d, 1150, 24, 520, 0.4, (150, 210, 120))
    d.rectangle([0, S(1200), SW, SH], fill=(126, 196, 106))
    for i, x in enumerate((120, 940)):
        draw_pine(d, x, 1200, 360, col=(70, 150, 90))
    x = 260 + 420 * prog(lt, 0.0, 3.2)
    draw_woman(d, x, 1300, 1.6, lt * 6, 1, body=(255, 150, 120), skin=CL["skin1"], hair=CL["hair1"], run=0.3)
    fg_blur(img, "grass", -40, 1560, 520, 220, col=(70, 120, 60), seed=2)
    cam_move(lt, [(0, 540, 1100, 1.05), (3.1, 580, 1100, 1.12)])
    hud(lambda im, lt=lt: st(im, 330, "BACK TO NORMAL NEXT DAY", 82, C["yellow"], at=0.1, lt=lt))
    return img


def _s7b(t, lt):   # pull back: timeline to the 5-year flag
    img = PAPER.copy(); d = ImageDraw.Draw(img)
    draw_timeline(d, 160, 920, 1020, t, months=7, show5=prog(lt, 0.5, 0.5), marker=1.0)
    cam_move(lt, [(0, 380, 1000, 1.8), (1.2, 540, 980, 1.1), (3.2, 600, 960, 1.15)])
    hud(lambda im, lt=lt: st(im, 330, "5-YEAR TEST NEXT", 104, GREEN_STK, fg=C["white"], at=0.6, lt=lt, rot=2))
    return img


def s7(t, lt):
    return beats(t, lt, [(0.0, _s7a), (3.2, _s7b)])


# ---------------------------------------------------------------- 8 a hopeful sign
def _s8a(t, lt):   # medium: doctor and patient, sunlit window, low angle
    img = clinic_bg(); d = ImageDraw.Draw(img)
    glow(img, 280, 710, 220, col=(255, 240, 180), a=90)
    expr, op = face_at(lt, [(0, "happy")], t=t, seed=31)
    draw_seated(d, 360, 1232, 1.8, facing=1, t=t, open_=blink(t, 12))
    draw_doctor(d, 800, 1232, 1.7, facing=-1, t=t, open_=op)
    if lt > 0.8:
        hp = pop(prog(lt, 0.8, 0.4))
        draw_heart(d, 600, 760 - 20 * math.sin(t * 2), 0.9 * hp, C["pink"])
    cam_move(lt, [(0, 580, 1000, 1.28), (2.9, 580, 1040, 1.38)])
    hud(lambda im, lt=lt: st(im, 330, "A HOPEFUL SIGN", 108, C["yellow"], at=0.15, lt=lt))
    return img


def _s8b(t, lt):   # close: body icon with a small calm circle, snowflake glint, sunburst
    img = COOL.copy(); d = ImageDraw.Draw(img)
    sunburst(d, 540, 960, lt, (230, 244, 255), n=16, speed=0.15)
    draw_body_icon(d, 540, 1100, 2.2, hl=1.0, t=t)
    draw_snowflake(d, 540 + 0.35 * 220, 1100 - 0.05 * 220, 26 + 4 * math.sin(t * 3), (255, 255, 255), rot=t)
    cam_move(lt, [(0, 540, 1000, 1.2), (2.8, 540, 980, 1.3)])
    hud(lambda im, lt=lt: st(im, 330, "MAYBE NO SURGERY ONE DAY", 82, C["white"], at=0.1, lt=lt, rot=2))
    return img


def s8(t, lt):
    return beats(t, lt, [(0.0, _s8a), (3.0, _s8b)])


# ---------------------------------------------------------------- 9 follow (mirrors the hook)
def s9(t, lt):
    img = split(t, lt, ice=1.0)
    cam_move(lt, [(0, 470, 1000, 1.22), (2.8, 540, 1000, 1.08)])   # eases back to the hook framing for the loop
    hud(lambda im, lt=lt: (st(im, 330, "FOLLOW", 130, C["yellow"], at=0.0, lt=lt, rot=-3),
                           st(im, 520, "FOR DAILY GOOD NEWS", 70, C["white"], at=0.4, lt=lt, rot=0)))
    return img


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]

if __name__ == "__main__":
    import json
    st_ = json.load(open(f"{REPO}/out/ep028/timing.json"))["starts"]
    SFX = [(0.12, "pop"), (st_[1] + 0.2, "pop"), (st_[1] + 3.0 + 1.0, "tick"), (st_[1] + 5.7, "pop"),
           (st_[2] + 3.3 + 1.6, "sparkle"), (st_[3] + 0.2, "pop"), (st_[3] + 3.4, "pop"), (st_[4] + 1.1, "pop"),
           (st_[4] + 3.7, "tick"), (st_[4] + 7.0, "pop"), (st_[5] + 1.3, "pop"), (st_[5] + 3.6, "sparkle"),
           (st_[5] + 6.8, "pop"), (st_[6] + 0.3, "pop"), (st_[6] + 3.4, "tick"), (st_[7] + 3.8, "pop"),
           (st_[8] + 1.0, "pop")]
    run2("ep028", "breast_tumor_cryoablation", LINES, SCENES, sfx=SFX, seed=28)
