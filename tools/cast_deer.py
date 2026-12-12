"""Deer cast + forest sets for Good News Toons (ep027 glowing white-tailed deer; reusable for any deer/forest story).
Same flat look as toon.py / toon2.py: ink outlines, flat fills, friendly faces. Design coords (1080x1920), 2x canvas.
Every function is a pure function of its arguments (time passed in), so stills and re-renders match.

draw_deer(img, x, y, s, facing, phase, walk, kind, glow, open_, expr, flick, stomp, head_turn, look, wink)
    original flat white-tailed deer in profile, (x, y) = hooves line. kind 'buck'|'doe'|'fawn'.
    glow 0..1 lights the tail, the glands between the toes and the hind-leg glands with a soft cyan-violet glow.
    head_turn 0..1 swings the head toward camera (three-quarter face) for acting beats. Returns key points.
uv_beam(img, x0, y0, x1, y1, w, a)      translucent violet UV light cone (from lamp to target)
draw_uv_lamp(d, x, y, s, ang)            hand-held UV flashlight (attach at hand_pos())
hand_pos(x, y, scale, facing, arms_up)  where draw_person's near hand is, so props sit in the hand
forest_bg(mode)                          cached set: 'day' | 'dusk' (dim, violet) | 'uv' (dark, for UV glow shots)
draw_trunk_rub(img, d, x, base, s, glow) tree trunk with an antler rub mark that glows under UV
season_strip(img, d, cx, cy, vals, hi)   four season tiles (fall/winter/spring/summer) with glow meters
"""
import math
from PIL import Image, ImageDraw, ImageFilter
from toon import *
from toon2 import E, LN, poly, INK
import craft
from craft import draw_eyes, rnd, tint, glow as _glow

DEER = dict(coat=(184, 122, 72), coat_d=(150, 96, 56), belly=(244, 230, 210), white=(252, 250, 244),
            nose=(52, 40, 40), antler=(236, 214, 170), hoof=(70, 52, 44), spot=(250, 240, 222))
UV = (150, 230, 255)        # glow colour of the tail/glands under UV (cyan-white)
UV_HALO = (170, 120, 255)   # violet halo around it


# ======================================================================= deer
def draw_deer(img, x, y, s=1.0, facing=1, phase=0.0, walk=0.0, kind="doe", glow=0.0, open_=1.0, expr="happy",
              flick=0.0, stomp=0.0, head_turn=0.0, look=(0.0, 0.0), wink=0.0, dim=1.0, bob=True):
    d = ImageDraw.Draw(img)
    k = 100 * s * (0.68 if kind == "fawn" else 1.0)
    f = facing
    coat = tint(DEER["coat"], dim); coat_d = tint(DEER["coat_d"], dim); belly = tint(DEER["belly"], dim)
    by = y - 1.15 * k - (abs(math.sin(phase)) * 0.05 * k * walk if bob else 0)
    hipx, shx = x - f * 0.55 * k, x + f * 0.5 * k
    pts = {}

    def leg(hx, ph, back, far):
        col = coat_d if far else coat
        sw = math.sin(ph) * 0.22 * walk
        lift = max(0.0, math.cos(ph)) * 0.16 * walk
        if not back and not far:
            lift += 0.18 * stomp       # front near leg lifts for a stomp
        kx = hx + f * (sw * 0.5 * k + (-0.06 if back else 0.04) * k)
        ky = by + 0.55 * k - lift * 0.5 * k
        fx = hx + f * sw * k
        fy = y - lift * k
        LN(d, [(hx, by + 0.1 * k), (kx, ky), (fx, fy)], INK, 0.16 * k)
        LN(d, [(hx, by + 0.1 * k), (kx, ky), (fx, fy)], col, 0.1 * k)
        E(d, fx, fy - 0.02 * k, 0.07 * k, 0.05 * k, tint(DEER["hoof"], dim), 0)
        return (kx, ky), (fx, fy)

    # far legs first
    leg(hipx + f * 0.06 * k, phase + math.pi, True, True)
    leg(shx - f * 0.04 * k, phase, False, True)
    # tail (behind body edge): white flag, flick raises it
    ta = 0.35 + 1.1 * flick + 0.15 * math.sin(phase * 0.5) * walk
    tx0, ty0 = hipx - f * 0.42 * k, by - 0.12 * k
    tx1, ty1 = tx0 - f * math.cos(ta) * 0.42 * k, ty0 - math.sin(ta) * 0.42 * k
    pts["tail"] = ((tx0 + tx1) / 2, (ty0 + ty1) / 2)
    # body
    E(d, x - f * 0.02 * k, by, 0.78 * k, 0.4 * k, coat, 6 * s)
    E(d, x - f * 0.05 * k, by + 0.2 * k, 0.55 * k, 0.16 * k, belly, 0)
    if kind == "fawn":
        for i in range(7):
            E(d, x + (rnd(17, i) - 0.5) * 1.0 * k, by - 0.18 * k + rnd(18, i) * 0.16 * k, 0.05 * k, 0.04 * k, tint(DEER["spot"], dim), 0)
    # near legs
    kh, fh = leg(hipx, phase, True, False)
    kf, ff = leg(shx, phase + math.pi, False, False)
    pts["toe_back"], pts["toe_front"] = fh, ff
    pts["hock"] = kh
    # tail drawn over the body edge so it reads
    tw = 0.17 * k
    poly(d, [(tx0, ty0 - tw * 0.6), (tx1 - f * tw * 0.3, ty1 - tw), (tx1 + f * tw * 0.6, ty1 + tw * 0.4), (tx0 + f * tw * 0.4, ty0 + tw * 0.6)],
         tint(DEER["white"], max(dim, 0.85 if glow > 0.3 else dim)), 5 * s)
    LN(d, [(tx0, ty0 - tw * 0.6), (tx1 - f * tw * 0.3, ty1 - tw)], coat, 0.06 * k)
    # neck + head
    nx, ny = shx + f * 0.1 * k, by - 0.2 * k
    hx = shx + f * (0.34 - 0.08 * head_turn) * k
    hy = by - 0.85 * k + 0.04 * k * stomp
    poly(d, [(nx - f * 0.3 * k, ny + 0.2 * k), (nx + f * 0.24 * k, ny + 0.1 * k), (hx + f * 0.16 * k, hy + 0.12 * k), (hx - f * 0.2 * k, hy + 0.02 * k)], coat, 5 * s)
    E(d, nx + f * 0.06 * k, ny + 0.0 * k, 0.13 * k, 0.13 * k, belly, 0)
    pts["head"] = (hx, hy)
    # ears: two big leaf ears swept back from the top of the head
    for i, (ex, back) in enumerate(((-0.1, 0.5), (0.02, 0.38))):
        ax, ay = hx + f * ex * k, hy - 0.16 * k
        tipx, tipy = ax - f * back * k, ay - 0.26 * k
        midx, midy = (ax + tipx) / 2, (ay + tipy) / 2
        poly(d, [(ax - f * 0.03 * k, ay + 0.07 * k), (midx + f * 0.03 * k, midy - 0.13 * k), (tipx, tipy), (midx - f * 0.05 * k, midy + 0.08 * k)], coat_d if i == 0 else coat, 4 * s)
        E(d, midx, midy - 0.01 * k, 0.05 * k, 0.035 * k, (240, 190, 180), 0)
    # head shape: rounded wedge, snout toward facing (shorter when turned to camera)
    sl = (0.36 - 0.2 * head_turn) * k
    poly(d, [(hx + f * 0.05 * k, hy - 0.14 * k), (hx + f * (0.05 * k + sl), hy + 0.02 * k), (hx + f * (0.03 * k + sl), hy + 0.14 * k), (hx, hy + 0.18 * k)], coat, 5 * s)
    E(d, hx, hy, 0.25 * k, 0.21 * k, coat, 5 * s)
    E(d, hx + f * 0.06 * k, hy + 0.0 * k, 0.2 * k, 0.15 * k, coat, 0)
    # antlers (buck): two small forks rising from the top of the head
    if kind == "buck":
        for sx_ in (-1, 1):
            bx, byy = hx + f * (0.02 + 0.06 * sx_) * k, hy - 0.17 * k
            mid = (bx - f * 0.06 * k, byy - 0.22 * k)
            tip = (bx + f * 0.06 * k + sx_ * 0.04 * k, byy - 0.44 * k)
            br = (bx - f * 0.18 * k, byy - 0.36 * k)
            for a_, b_ in (([bx, byy], mid), (mid, tip), (mid, br)):
                LN(d, [tuple(a_), b_], INK, 0.085 * k)
            for a_, b_ in (([bx, byy], mid), (mid, tip), (mid, br)):
                LN(d, [tuple(a_), b_], tint(DEER["antler"], dim), 0.045 * k)
    nosex = hx + f * (0.02 * k + sl)
    E(d, nosex, hy + 0.06 * k, 0.06 * k, 0.05 * k, tint(DEER["nose"], dim), 0)    # dark nose, never red
    E(d, hx + f * (sl * 0.75), hy + 0.14 * k, 0.07 * k, 0.03 * k, belly, 0)      # white chin band
    # eye(s): one in profile, two when turned toward camera
    er = 0.05 * k
    if head_turn > 0.5:
        draw_eyes(d, hx + f * 0.04 * k, hy - 0.04 * k, er * 0.9, open_=open_, look=look, gap=0.2 * k, expr=expr)
        if wink > 0.05:    # cover the far eye with a closed arc
            ex = hx + f * 0.04 * k + 0.1 * k
            E(d, ex, hy - 0.04 * k, er * 1.3, er * 1.3, coat, 0)
            d.arc([S(ex - er), S(hy - 0.04 * k - er * 0.5), S(ex + er), S(hy - 0.04 * k + er)], 200, 340, fill=INK, width=max(2, int(S(0.02 * k))))
        d.arc([S(hx + f * 0.06 * k - 0.06 * k), S(hy + 0.04 * k), S(hx + f * 0.06 * k + 0.06 * k), S(hy + 0.12 * k)], 20, 160, fill=INK, width=max(2, int(S(0.018 * k))))
    else:
        ex, ey = hx + f * 0.08 * k, hy - 0.05 * k
        if expr == "joy":
            d.arc([S(ex - er), S(ey - er * 0.7), S(ex + er), S(ey + er)], 200, 340, fill=INK, width=max(2, int(S(0.022 * k))))
        else:
            rr = er * (1.3 if expr == "wow" else 1.0); h = rr * max(0.1, open_)
            d.ellipse([S(ex - rr), S(ey - h), S(ex + rr), S(ey + h)], fill=INK)
            if open_ > 0.4:
                d.ellipse([S(ex + f * rr * 0.1 - rr * 0.35), S(ey - rr * 0.55), S(ex + f * rr * 0.1 + rr * 0.1), S(ey - rr * 0.1)], fill=C["white"])
            # pale eye ring (white fur that does NOT glow much)
            d.arc([S(ex - rr * 1.7), S(ey - rr * 1.5), S(ex + rr * 1.7), S(ey + rr * 1.7)], 200, 340, fill=tint(DEER["white"], dim), width=max(2, int(S(0.025 * k))))
    pts["eye"] = (hx + f * 0.08 * k, hy - 0.05 * k)
    # the glow: tail, toe glands, hind-leg (hock) glands
    if glow > 0.02:
        g = glow
        for (gx, gy), r, a in ((pts["tail"], 0.5, 160), (pts["hock"], 0.28, 130), (pts["toe_back"], 0.22, 130), (pts["toe_front"], 0.22, 120)):
            _glow(img, gx, gy, r * k * (0.6 + 0.5 * g), col=UV_HALO, a=int(a * g))
            _glow(img, gx, gy, r * k * 0.5 * (0.6 + 0.5 * g), col=UV, a=int(200 * g))
        d = ImageDraw.Draw(img)
        E(d, pts["tail"][0], pts["tail"][1], 0.08 * k, 0.08 * k, tint(UV, 1.3), 0)
    return pts


def draw_herd(img, t, y, s, n=4, facing=1, x0=0, speed=120, glow=0.0, dim=1.0, seed=3, span=1400):
    """a little herd walking in file (enters/leaves off-screen; positions are a pure function of t)."""
    out = []
    for i in range(n):
        x = (x0 + t * speed * facing - i * 260 * s * facing)
        kind = "buck" if i == 0 else ("fawn" if i == n - 1 else "doe")
        out.append(draw_deer(img, x, y + 8 * (i % 2), s * (0.95 + 0.08 * rnd(seed, i)), facing, t * 4.2 + i, 1.0, kind, glow=glow,
                             open_=craft.blink(t, seed + i), dim=dim))
    return out


# ======================================================================= UV light + lamp + scientist
def uv_beam(img, x0, y0, x1, y1, w=180, a=70):
    """translucent violet cone from the lamp (x0,y0) to a pool at (x1,y1)."""
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ang = math.atan2(y1 - y0, x1 - x0)
    px, py = -math.sin(ang), math.cos(ang)
    ld.polygon([(S(x0 + px * 14), S(y0 + py * 14)), (S(x0 - px * 14), S(y0 - py * 14)),
                (S(x1 - px * w), S(y1 - py * w)), (S(x1 + px * w), S(y1 + py * w))], fill=(170, 120, 255, a))
    ld.ellipse([S(x1 - w), S(y1 - w * 0.55), S(x1 + w), S(y1 + w * 0.55)], fill=(190, 150, 255, int(a * 0.8)))
    img.alpha_composite(lay)


def hand_pos(x, y, scale=1.0, facing=1, arms_up=0.0):
    """near (front) hand of toon.draw_person at rest/raised, in design coords."""
    k = 100 * scale
    if arms_up > 0:
        hx, hy = 0.05 + 0.42, 1.62 + 0.75 * arms_up
    else:
        hx, hy = 0.05, 1.62 - 0.55
    return x + facing * hx * k, y - hy * k


def draw_uv_lamp(d, x, y, s=1.0, ang=0.0, on=1.0):
    """hand-held UV flashlight centred on the grip at (x,y), pointing along ang (radians, 0 = right)."""
    k = 100 * s
    ca, sa = math.cos(ang), math.sin(ang)
    def R(u, v): return (x + u * ca * k - v * sa * k, y + u * sa * k + v * ca * k)
    poly(d, [R(-0.25, -0.1), R(0.35, -0.1), R(0.35, 0.1), R(-0.25, 0.1)], (70, 72, 96), 5 * s)
    poly(d, [R(0.35, -0.16), R(0.55, -0.2), R(0.55, 0.2), R(0.35, 0.16)], (110, 112, 140), 5 * s)
    lx, ly = R(0.57, 0)
    E(d, lx, ly, 0.06 * k, 0.17 * k, tint((200, 160, 255), 0.6 + 0.4 * on), 4 * s)
    return lx, ly


def draw_scientist(img, x, y, s=1.0, facing=1, t=0.0, aim=(0, 0), on=1.0, beam=True, arms_up=0.25, beam_w=150):
    """field scientist (draw_person) holding a UV lamp in the near hand, aimed at `aim`; draws the beam."""
    d = ImageDraw.Draw(img)
    draw_person(d, x, y, s, 0, facing, body=(80, 140, 120), hat=(120, 150, 90), arms_up=arms_up, pants=(70, 80, 100))
    hx, hy = hand_pos(x, y, s, facing, arms_up)
    ang = math.atan2(aim[1] - hy, aim[0] - hx)
    lx, ly = draw_uv_lamp(d, hx, hy, 0.9 * s, ang, on)
    if beam and on > 0.05:
        uv_beam(img, lx, ly, aim[0], aim[1], w=beam_w, a=int(70 * on))
    return lx, ly


# ======================================================================= sets
_BG = {}


def forest_bg(mode="day"):
    """cached forest set. 'day' bright, 'dusk' dim violet-orange sky, 'uv' dark blue-violet (for glow shots)."""
    if mode in _BG:
        return _BG[mode].copy()
    sky = {"day": ((150, 210, 245), (226, 244, 236)), "dusk": ((90, 80, 150), (250, 170, 130)), "uv": ((26, 24, 60), (64, 50, 110))}[mode]
    dim = {"day": 1.0, "dusk": 0.62, "uv": 0.36}[mode]
    img = vgrad(SW, SH, *sky).convert("RGBA")
    d = ImageDraw.Draw(img)
    if mode == "dusk":
        E(d, 760, 1060, 120, 120, (255, 200, 140), 0)
    if mode == "uv":
        for i in range(40):
            E(d, rnd(5, i) * 1080, rnd(6, i) * 700 + 80, 2 + 2 * rnd(7, i), 2 + 2 * rnd(7, i), (220, 220, 255), 0)
    # far tree line
    for i in range(14):
        x = i * 85 - 20
        h = 260 + 120 * rnd(11, i)
        draw_pine(d, x, 1150, h, col=tint((70, 140, 100), dim * 0.8), trunk=tint((100, 70, 50), dim))
    d.rectangle([0, S(1140), SW, SH], fill=tint((120, 170, 90), dim))
    wavy_band(d, 1140, 12, 300, 0.4, tint((120, 170, 90), dim))
    # leaf litter
    for i in range(60):
        x = rnd(21, i) * 1080; y = 1170 + rnd(22, i) ** 1.3 * 740
        E(d, x, y, 10 + 8 * rnd(23, i), 5 + 3 * rnd(24, i), tint([(200, 120, 60), (220, 160, 70), (170, 100, 50)][i % 3], dim), 0)
    # near trunks
    for x, w in ((60, 70), (1010, 80)):
        d.rectangle([S(x - w / 2), 0, S(x + w / 2), S(1500)], fill=tint((120, 84, 54), dim), outline=INK, width=int(S(5)))
    _BG[mode] = img
    return img.copy()


def draw_trunk_rub(img, x, base, s=1.0, glow=0.0, dim=1.0):
    """a close tree trunk with a pale antler-rub scar; glow lights the scar under UV."""
    d = ImageDraw.Draw(img)
    k = 100 * s
    d.rectangle([S(x - 1.1 * k), S(base - 9 * k), S(x + 1.1 * k), S(base)], fill=tint((120, 84, 54), dim), outline=INK, width=int(S(6)))
    for i in range(9):
        yy = base - 8.5 * k + i * k
        LN(d, [(x - 0.9 * k, yy), (x - 0.5 * k, yy + 0.2 * k)], tint((96, 66, 44), dim), 6)
        LN(d, [(x + 0.4 * k, yy + 0.5 * k), (x + 0.9 * k, yy + 0.3 * k)], tint((96, 66, 44), dim), 6)
    ry = base - 3.6 * k
    poly(d, [(x - 0.6 * k, ry - 1.2 * k), (x + 0.55 * k, ry - 1.1 * k), (x + 0.6 * k, ry + 1.1 * k), (x - 0.5 * k, ry + 1.2 * k)], tint((236, 214, 170), dim), 4 * s)
    for i in range(5):
        LN(d, [(x - 0.45 * k, ry - 0.9 * k + i * 0.45 * k), (x + 0.45 * k, ry - 0.8 * k + i * 0.45 * k)], tint((200, 170, 120), dim), 4)
    if glow > 0.02:
        _glow(img, x, ry, 1.6 * k * (0.7 + 0.3 * glow), col=UV_HALO, a=int(120 * glow))
        _glow(img, x, ry, 0.9 * k, col=UV, a=int(170 * glow))
    return (x, ry)


def season_strip(img, cx, cy, vals, hi=-1, reveal=1.0, w=860):
    """four season tiles left->right (FALL, WINTER, SPRING, SUMMER) each with a glow meter filled to vals[i]*reveal."""
    d = ImageDraw.Draw(img)
    names = ["FALL", "WINTER", "SPRING", "SUMMER"]
    cols = [(240, 150, 70), (170, 200, 240), (150, 210, 120), (255, 214, 90)]
    tw = w / 4
    for i in range(4):
        x0 = cx - w / 2 + i * tw
        lift = -18 if i == hi else 0
        d.rounded_rectangle([S(x0 + 8), S(cy - 170 + lift), S(x0 + tw - 8), S(cy + 170 + lift)], radius=S(22), fill=cols[i], outline=INK, width=int(S(6)))
        text_center(d, x0 + tw / 2, cy - 130 + lift, names[i], 30)
        # icon
        ix, iy = x0 + tw / 2, cy - 60 + lift
        if i == 0:
            poly(d, [(ix, iy - 30), (ix + 26, iy), (ix, iy + 30), (ix - 26, iy)], (200, 90, 40), 4)
        elif i == 1:
            for a in range(3):
                an = a * math.pi / 3
                LN(d, [(ix - 30 * math.cos(an), iy - 30 * math.sin(an)), (ix + 30 * math.cos(an), iy + 30 * math.sin(an))], C["white"], 7)
        elif i == 2:
            for a in range(5):
                an = a * 2 * math.pi / 5
                E(d, ix + 14 * math.cos(an), iy + 14 * math.sin(an), 11, 11, (255, 170, 200), 3)
            E(d, ix, iy, 9, 9, (255, 220, 90), 3)
        else:
            E(d, ix, iy, 24, 24, (255, 240, 150), 4)
        # meter
        mx0, mx1 = x0 + 30, x0 + tw - 30
        my0, my1 = cy + 10 + lift, cy + 140 + lift
        d.rounded_rectangle([S(mx0), S(my0), S(mx1), S(my1)], radius=S(12), fill=(40, 36, 70), outline=INK, width=int(S(5)))
        hfill = (my1 - my0 - 12) * clamp(vals[i] * reveal)
        if hfill > 2:
            d.rounded_rectangle([S(mx0 + 6), S(my1 - 6 - hfill), S(mx1 - 6), S(my1 - 6)], radius=S(8), fill=UV)
            if i == hi:
                _glow(img, (mx0 + mx1) / 2, my1 - hfill / 2, 70, col=UV_HALO, a=90)
                d = ImageDraw.Draw(img)


def draw_red_dot_cross(d, x, y, r, cross=1.0):
    """plain red dot icon with a cross-out line (the 'no red nose here' gag; no character drawn)."""
    E(d, x, y, r, r, (230, 60, 60), 5)
    if cross > 0.02:
        L = r * 1.6 * cross
        LN(d, [(x - r * 1.2, y - r * 1.2), (x - r * 1.2 + L * 1.5, y - r * 1.2 + L * 1.5)], INK, 12)


def draw_hoof_macro(img, x, y, s=1.0, glow=0.0, dim=1.0, splay=0.0):
    """macro insert: a deer's lower leg and split hoof, big in frame; glow lights the gland between the toes."""
    d = ImageDraw.Draw(img)
    k = 100 * s
    poly(d, [(x - 0.42 * k, y - 6.5 * k), (x + 0.42 * k, y - 6.5 * k), (x + 0.5 * k, y - 1.7 * k), (x - 0.5 * k, y - 1.7 * k)], tint(DEER["coat"], dim), 6)
    E(d, x, y - 1.75 * k, 0.62 * k, 0.32 * k, tint(DEER["coat_d"], dim), 6)
    hoof = tint((96, 74, 62), dim)
    for sx in (-1, 1):
        cx = x + sx * (0.34 + 0.08 * splay) * k
        # one toe: rounded top, pointed front-down tip (two toes = the split hoof)
        poly(d, [(cx - 0.3 * k, y - 1.55 * k), (cx + 0.3 * k, y - 1.55 * k), (cx + 0.34 * k, y - 0.5 * k), (cx + sx * 0.12 * k, y), (cx - 0.34 * k, y - 0.5 * k)], hoof, 6)
        LN(d, [(cx - 0.16 * k, y - 1.3 * k), (cx - 0.12 * k, y - 0.5 * k)], tint(hoof, 1.25), 10)
    gx, gy = x, y - 1.15 * k
    if glow > 0.02:
        _glow(img, gx, gy, 1.1 * k, col=UV_HALO, a=int(150 * glow))
        _glow(img, gx, gy, 0.5 * k, col=UV, a=int(220 * glow))
    return gx, gy
