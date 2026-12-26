"""Animation-craft helpers for Good News Toons (from the code-animation-craft skill, fitted to the flat toon.py look).

Everything here is a pure function of time, so stills and re-renders match frame for frame.

Camera + HUD protocol (used by epkit.run2):
    def s3(t, lt):
        img = world(...)                       # draw the set and characters on the 2x canvas
        camera(540, 900, 1.6)                  # this shot's framing: centre point (design coords) + zoom (1 = wide)
        hud(lambda im: sticker(im, 480, 330, "47 CUBS", 120, C["yellow"], scale=pop(prog(lt, .1, .35))))
        return img
  epkit crops the canvas to the camera box in the same resize that downsamples to 1080x1920 (cheap),
  then draws the HUD (stickers, labels) at 1x on top, so text never zooms or blurs with the camera.

Shot sizes on our 1080x1920 frame: WIDE z 1.0-1.15, MEDIUM 1.35-1.6, CLOSE 1.8-2.2, MACRO = draw the prop huge.
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import toon
from toon import S, C, clamp, ease_out, ease_in_out, prog, W, H, SW, SH

# ---------------- camera / HUD registry (reset by epkit for every shot) ----------------
_STATE = {"cam": None, "hud": [], "shake": (0.0, 0.0)}


def camera(cx, cy, zoom=1.0, rot=0.0):
    """frame this shot on (cx, cy) design coords at `zoom` (>=1)."""
    _STATE["cam"] = (cx, cy, max(1.0, zoom))


def cam_move(lt, keys):
    """keys = [(time, cx, cy, zoom), ...] eased between (ease_in_out); sets the camera and returns it."""
    k = keys
    if lt <= k[0][0]:
        c = k[0][1:]
    elif lt >= k[-1][0]:       # Dec 26 2026: keep a slow drift after the last key, so held shots never freeze
        c = k[-1][1:]
        c = (c[0], c[1], c[2] * (1 + 0.011 * (lt - k[-1][0])))
    else:
        for a, b in zip(k, k[1:]):
            if a[0] <= lt <= b[0]:
                u = ease_in_out((lt - a[0]) / max(1e-6, b[0] - a[0]))
                c = tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3))
                break
    camera(*c)
    return c


def shake(lt, t_hit, amp=10, dur=0.25, seed=1):
    """small decaying camera shake after an impact frame (adds to the camera centre)."""
    u = lt - t_hit
    if 0 <= u < dur:
        a = amp * (1 - u / dur) ** 2
        r = random.Random(int(u * 30) + seed * 1000)
        _STATE["shake"] = (r.uniform(-a, a), r.uniform(-a, a))


def hud(fn):
    """register an overlay drawn at 1x after the camera (stickers, labels, counters)."""
    _STATE["hud"].append(fn)


def take():
    s = (_STATE["cam"], list(_STATE["hud"]), _STATE["shake"])
    _STATE["cam"] = None; _STATE["hud"] = []; _STATE["shake"] = (0.0, 0.0)
    return s


def flash(lt, t_hit):
    """one-frame impact flash value: 1 on the hit frame, ~0.35 the next, then 0 (use as a white overlay alpha * 0.5)."""
    f = int(math.floor((lt - t_hit) * 30 + 1e-6))
    return 1.0 if f == 0 else (0.35 if f == 1 else 0.0)


# ---------------- seeded randomness ----------------
def rnd(seed, i=0):
    """deterministic hash -> [0,1)"""
    x = math.sin(seed * 12.9898 + i * 78.233) * 43758.5453
    return x - math.floor(x)


# ---------------- keyframe motion: anticipation, overshoot and settle ----------------
def back_out(u, s=1.6):
    u = clamp(u) - 1
    return 1 + (s + 1) * u ** 3 + s * u ** 2


def move(lt, t0, dur, a, b, antic=0.12, over=True):
    """value from a to b starting at t0: a small wind-up the other way (anticipation, first 25%),
    then the move with overshoot-and-settle. Pure function of lt."""
    if lt <= t0: return a
    u = (lt - t0) / dur
    if u >= 1: return b
    d = b - a
    wu = 0.25
    if u < wu:                       # anticipation: dip back
        return a - d * antic * math.sin(math.pi * u / wu)
    v = (u - wu) / (1 - wu)
    return a + d * (back_out(v) if over else ease_out(v))


def pose_at(lt, keys):
    """keys = [(t, {field: value}), ...]; eased interpolation of every numeric field between keys,
    with a short hold (0.07 s) on each key so beats read. Returns the dict for lt."""
    if lt <= keys[0][0]: return dict(keys[0][1])
    if lt >= keys[-1][0]: return dict(keys[-1][1])
    for (ta, pa), (tb, pb) in zip(keys, keys[1:]):
        if ta <= lt <= tb:
            hold = min(0.07, (tb - ta) * 0.3)
            u = clamp((lt - ta - hold) / max(1e-6, tb - ta - hold))
            u = back_out(u, 0.9) if u < 1 else 1
            out = dict(pa)
            for k, vb in pb.items():
                va = pa.get(k, vb)
                out[k] = va + (vb - va) * u if isinstance(vb, (int, float)) else (vb if u > 0.5 else va)
            return out


def squash(lt, t_land, amt=0.18, dur=0.35):
    """squash value after a landing (>0 squash, decays with a small rebound stretch)."""
    u = (lt - t_land) / dur
    if u < 0 or u > 1: return 0.0
    return amt * math.cos(u * math.pi * 1.5) * (1 - u)


def bob(t, f=1.4, a=1.0, ph=0.0):
    return a * math.sin(2 * math.pi * f * t + ph)


# ---------------- faces: blinks and expression swaps through a blink ----------------
def blink(t, seed=0, every=3.1):
    """eye openness 0..1: a quick 4-frame blink at a seeded, irregular interval."""
    if t < 0.6:
        return 1.0          # never open a video (or the loop point) on shut eyes
    period = every + 1.3 * rnd(seed, 1)
    ph = (t + rnd(seed, 2) * period) % period
    if ph < 0.13:
        return abs(ph - 0.065) / 0.065
    return 1.0


def face_at(lt, keys, t=None, seed=0):
    """keys = [(time, 'expr'), ...]. Returns (expr, openness). The expression changes instantly
    while the eyes are shut (a forced blink around each swap) so faces never morph."""
    expr = keys[0][1]
    op = blink(lt if t is None else t, seed)
    for tk, e in keys:
        if lt >= tk:
            expr = e
        if abs(lt - tk) < 0.07 and tk > 0:
            op = min(op, abs(lt - tk) / 0.07)
    return expr, op


def draw_eyes(d, cx, cy, r, open_=1.0, look=(0.0, 0.0), gap=None, expr="happy", ink=None):
    """two simple cartoon eyes centred on (cx, cy) in design coords. expr: happy|wow|sleepy|joy"""
    ink = ink or C["ink"]
    gap = gap or r * 2.6
    for sx in (-1, 1):
        ex, ey = cx + sx * gap / 2, cy
        if expr == "joy":   # closed happy arcs
            d.arc([S(ex - r), S(ey - r * 0.6), S(ex + r), S(ey + r * 1.0)], 200, 340, fill=ink, width=max(2, int(S(r * 0.35))))
            continue
        rr = r * (1.25 if expr == "wow" else 1.0)
        h = rr * (0.45 if expr == "sleepy" else 1.0) * max(0.08, open_)
        d.ellipse([S(ex - rr), S(ey - h), S(ex + rr), S(ey + h)], fill=C["white"], outline=ink, width=max(2, int(S(r * 0.22))))
        if open_ > 0.3:
            pr = rr * 0.55
            px, py = ex + look[0] * rr * 0.35, ey + look[1] * h * 0.3
            d.ellipse([S(px - pr), S(py - min(pr, h)), S(px + pr), S(py + min(pr, h))], fill=ink)
            d.ellipse([S(px - pr * 0.15 + pr * 0.3), S(py - pr * 0.6), S(px + pr * 0.35), S(py - pr * 0.1)], fill=C["white"])


# ---------------- depth and light (flat-look versions) ----------------
_fg_cache = {}


def fg_blur(img, kind, x, y, w, h, col=(30, 60, 40), seed=0):
    """paste a soft, dark, out-of-focus foreground shape (leaves/grass/rock/rail) at design coords.
    Sprites are blurred once and cached, so this is cheap per frame."""
    key = (kind, int(w), int(h), col, seed)
    if key not in _fg_cache:
        pad = 60
        lay = Image.new("RGBA", (int(S(w + pad * 2)), int(S(h + pad * 2))), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        r = random.Random(seed)
        if kind == "leaves":
            for i in range(9):
                cx, cy = pad + r.uniform(0, w), pad + r.uniform(h * 0.2, h)
                rx, ry = r.uniform(w * 0.12, w * 0.25), r.uniform(h * 0.15, h * 0.3)
                ld.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], fill=col + (235,))
        elif kind == "grass":
            for i in range(26):
                bx = pad + r.uniform(0, w); bh = r.uniform(h * 0.5, h)
                ld.polygon([(S(bx - 14), S(pad + h)), (S(bx + r.uniform(-40, 40)), S(pad + h - bh)), (S(bx + 14), S(pad + h))], fill=col + (240,))
        elif kind == "rock":
            ld.ellipse([S(pad), S(pad + h * 0.2), S(pad + w), S(pad + h * 1.4)], fill=col + (245,))
        else:  # "bar": a railing / frame edge
            ld.rounded_rectangle([S(pad), S(pad), S(pad + w), S(pad + h)], radius=S(min(w, h) / 3), fill=col + (240,))
        _fg_cache[key] = (lay.filter(ImageFilter.GaussianBlur(S(14))), pad)
    lay, pad = _fg_cache[key]
    img.alpha_composite(lay, (int(S(x - pad)), int(S(y - pad))))


_glow_cache = {}


def glow(img, cx, cy, r, col=(255, 236, 160), a=110):
    """soft radial glow (screen-ish) behind a hero subject, cached per size/colour."""
    key = (int(r), col, a)
    if key not in _glow_cache:
        lay = Image.new("RGBA", (int(S(r * 3.2)), int(S(r * 3.2))), col + (0,))   # QA Dec 26 2026: was transparent black, which left a grey halo
        ImageDraw.Draw(lay).ellipse([S(r * 0.6), S(r * 0.6), S(r * 2.6), S(r * 2.6)], fill=col + (a,))
        _glow_cache[key] = lay.filter(ImageFilter.GaussianBlur(S(r * 0.22)))
    lay = _glow_cache[key]
    img.alpha_composite(lay, (int(S(cx) - lay.width / 2), int(S(cy) - lay.height / 2)))


def veil(img, a=40, col=(20, 20, 50)):
    """very light contrast veil over the set (keeps the flat look but lets the hero pop)."""
    img.alpha_composite(Image.new("RGBA", img.size, col + (a,)))


def motes(d, t, seed=3, n=14, area=(0, 200, 1080, 1400), col=(255, 250, 220), drift=18):
    """drifting dust/pollen specks so nothing is ever fully static."""
    x0, y0, x1, y1 = area
    for i in range(n):
        ux = ((rnd(seed, i) * (x1 - x0) + t * drift * (0.5 + rnd(seed, i + 50))) % (x1 - x0)) / (x1 - x0)
        uy = ((rnd(seed, i + 9) * (y1 - y0) + 12 * math.sin(t * 0.9 + i)) % (y1 - y0)) / (y1 - y0)
        x, y = x0 + ux * (x1 - x0), y0 + uy * (y1 - y0)
        # QA Dec 19 2026: shrink to nothing at the wrap edges so a speck never pops from one side to the other
        r = (3 + 4 * rnd(seed, i + 3)) * min(1.0, 8 * min(ux, 1 - ux), 8 * min(uy, 1 - uy))
        if r < 0.5:
            continue
        d.ellipse([S(x - r), S(y - r), S(x + r), S(y + r)], fill=col)


def shadow(d, x, y, w, h=None, col=(60, 110, 60)):
    """flat contact shadow ellipse under something standing at (x, y); col = a darker shade of the ground
    (ImageDraw replaces pixels on RGBA canvases, so shadows are solid flat colours, not alpha)."""
    h = h or w * 0.18
    d.ellipse([S(x - w / 2), S(y - h / 2), S(x + w / 2), S(y + h / 2)], fill=col)


def tint(col, f):
    """darken (f<1) or lighten (f>1, toward white) a colour."""
    if f <= 1: return tuple(int(c * f) for c in col)
    return tuple(int(c + (255 - c) * (f - 1)) for c in col)


# ---------------- in-scene shot changes (no hard cuts: PIPELINE motion rules) ----------------
SUBRENDER = None   # set by epkit: renders a sub-shot to a finished 1x frame


class _Final:
    pass


def beats(t, lt, parts, dur=0.28):
    """parts = [(start, shot_fn), ...] inside one scene; each shot_fn(t, local_lt) draws a full shot with its own
    camera + HUD. Changes shot with a short crossfade (dur) instead of a hard cut. Returns a finished 1x frame."""
    i = 0
    while i + 1 < len(parts) and lt >= parts[i + 1][0]:
        i += 1
    st, fn = parts[i]
    cur = SUBRENDER(fn, t, lt - st)
    if i > 0 and lt - st < dur:
        pst, pfn = parts[i - 1]
        prev = SUBRENDER(pfn, t, lt - pst)
        cur = Image.blend(prev, cur, ease_in_out((lt - st) / dur))
    cur._final = True
    take()
    return cur
