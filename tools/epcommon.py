"""Shared helpers for ep032+ (Dec 19 2026): safe stickers, the standard mascot track, small reusable props."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
import craft

GREEN = (61, 190, 110)
ORANGE = (255, 138, 61)
CREAM = (255, 247, 236)

# mascot home spot: lower-left, above the captions (y~1420-1520), clear of the bottom 20% and the right edge
HOME = dict(x=135, y=1392, s=0.72)


def st(im, y, text, size, bg, fg=None, at=0.0, lt=0.0, rot=-2, cx=500, maxw=640):
    """sticker that always fits between x~180 and ~820 (shrinks long text); pops in at `at` (use at<0 to be up on frame 0)."""
    while text_w(text, size) + 88 > maxw and size > 30:
        size -= 2
    sticker(im, cx, y, text, size, bg, fg=fg or C["ink"], scale=pop(prog(lt, at, 0.3)), rot=rot)


def mascot_track(starts, total, mids=(), home=None, intro_out=None, final_acts=None):
    """the standard mascot part for an episode.
    intro: on screen at frame 0 (wave), points at the hook, hops out during line 1 (or at intro_out).
    mids:  [(line_index, [(dt, pose, expr), ...], dict(overrides)), ...] hops in shortly after that line starts,
           hops out just before the next line (or the override t1).
    final: hops in on the follow line, cheers, then waves until the end (same spot and pose as frame 0, for the loop)."""
    h = dict(HOME, **(home or {}))
    tr = []
    t_out = intro_out if intro_out is not None else starts[1] + 1.6
    tr.append(dict(t0=0.0, t1=t_out, enter=None, exit="left", **h,
                   acts=[(0.0, "wave", "happy"), (1.5, "point", "excited")], seed=0.4))
    for li, acts, ov in mids:
        a = starts[li] + ov.pop("delay", 0.35) if "t0" not in ov else ov.pop("t0")
        b = ov.pop("t1", starts[li + 1] - 0.05 if li + 1 < len(starts) else total - 3)
        spot = dict(h, **ov)
        tr.append(dict(t0=a, t1=b, enter="left", exit="left", **spot,
                       acts=[(a + dt, p, e) for dt, p, e in acts], seed=1.3 + li))
    f0 = starts[-1] - 0.25
    acts = final_acts or [(0.0, "cheer", "excited"), (1.3, "wave", "happy")]
    tr.append(dict(t0=f0, t1=total, enter="left", exit=None, **h, acts=[(f0 + dt, p, e) for dt, p, e in acts], seed=0.4))
    return tr


def calendar(img, cx, cy, top, big, p, col=(255, 110, 150), w=380, h=380):
    """a tear-off calendar card that eases up into place (p 0..1)."""
    d = ImageDraw.Draw(img)
    y = cy + 100 * (1 - ease_out(p))
    d.rounded_rectangle([S(cx - w / 2 + 10), S(y - h / 2 + 14), S(cx + w / 2 + 10), S(y + h / 2 + 14)], radius=S(30), fill=INK)
    d.rounded_rectangle([S(cx - w / 2), S(y - h / 2), S(cx + w / 2), S(y + h / 2)], radius=S(30), fill=(252, 248, 236), outline=INK, width=int(S(8)))
    d.rounded_rectangle([S(cx - w / 2), S(y - h / 2), S(cx + w / 2), S(y - h / 2 + 105)], radius=S(30), fill=col, outline=INK, width=int(S(8)))
    ts = 58
    while text_w(top, ts) > w - 40: ts -= 2      # Dec 26 2026: long month names always fit the header
    text_center(d, cx, y - h / 2 + 54, top, ts, fill=C["white"])
    size = 150
    while text_w(big, size) > w - 50: size -= 4
    text_center(d, cx, y + 50, big, size)


def counter_text(v, fmt="{:,.0f}"):
    return fmt.format(v)


def ease_count(lt, t0, dur, a, b):
    return a + (b - a) * ease_out(prog(lt, t0, dur))


def sparkles(d, t, cx, cy, r, n=6, col=(255, 236, 140), seed=2):
    """little twinkling 4-point stars around a point (seeded, periodic)."""
    for i in range(n):
        a = 2 * math.pi * i / n + craft.rnd(seed, i)
        k = 0.5 + 0.5 * math.sin(t * 3 + i * 1.7)
        x, y = cx + math.cos(a) * r * (0.8 + 0.3 * craft.rnd(seed + 1, i)), cy + math.sin(a) * r * (0.8 + 0.3 * craft.rnd(seed + 2, i))
        s = 10 + 12 * k
        poly(d, [(x, y - s), (x + s * 0.3, y - s * 0.3), (x + s, y), (x + s * 0.3, y + s * 0.3), (x, y + s), (x - s * 0.3, y + s * 0.3),
                 (x - s, y), (x - s * 0.3, y - s * 0.3)], col, 3)


def us_outline(cx, cy, w):
    """very simplified contiguous-US silhouette (design coords), width w."""
    P = [(0.00, 0.18), (0.06, 0.02), (0.30, 0.06), (0.55, 0.08), (0.62, 0.02), (0.70, 0.10), (0.80, 0.12), (0.90, 0.02), (1.00, 0.06),
         (0.96, 0.22), (0.88, 0.32), (0.86, 0.48), (0.80, 0.60), (0.84, 0.86), (0.78, 0.88), (0.72, 0.70), (0.60, 0.70), (0.48, 0.80),
         (0.44, 0.98), (0.36, 0.82), (0.30, 0.74), (0.20, 0.72), (0.10, 0.62), (0.02, 0.44)]
    h = w * 0.58
    return [(cx - w / 2 + u * w, cy - h / 2 + v * h) for u, v in P]


def draw_us(d, cx, cy, w, fill=(250, 214, 150)):
    pts = us_outline(cx, cy, w)
    d.polygon([(S(x + 10), S(y + 14)) for x, y in pts], fill=INK)
    poly(d, pts, fill, 8)
    return pts


# ---------------------------------------------------------------- Dec 26 2026: short helpers used by ep039+
WHITE = (255, 255, 255)
YEL = C["yellow"]
PINK = C["pink"]


def tag(lt, y, text, size=96, bg=None, at=0.1, rot=-2, fg=None, cx=500, until=None, after=None):
    """register a pop-in sticker on this shot's HUD (white text on green/pink/orange/dark, ink text otherwise).
    until: shrink away over the 0.15 s before this time (a sticker must never vanish in one frame); after: don't pop in before this."""
    if after is not None: at = max(at, after)
    out = 1.0 if until is None else 1 - ease_in_out(prog(lt, until - 0.15, 0.15))
    if out <= 0.02: return
    bg = bg or YEL
    if fg is None:
        fg = WHITE if bg in (GREEN, PINK, ORANGE) or sum(bg[:3]) < 330 else C["ink"]
    if out >= 0.999: craft.hud(lambda im: st(im, y, text, size, bg, fg=fg, at=at, lt=lt, rot=rot, cx=cx)); return
    while text_w(text, size) + 88 > 640 and size > 30: size -= 2
    craft.hud(lambda im: sticker(im, cx, y, text, size, bg, fg=fg, scale=out, rot=rot))


def plain(top=(255, 247, 236), bot=(246, 230, 206), burst=None, t=0.0, cy=960):
    """flat studio background with an optional slow sunburst."""
    img = vgrad(SW, SH, top, bot).convert("RGBA")
    d = ImageDraw.Draw(img)
    if burst: sunburst(d, 560, cy, t, burst, n=14, speed=0.2)
    return img, d


def follow_tags(lt):
    tag(lt, 330, "FOLLOW", 130, YEL, at=0.0, rot=-3)
    tag(lt, 500, "FOR DAILY GOOD NEWS", 70, WHITE, at=0.3, rot=0)


def burst_confetti(d, lt, t0, x=560, y=900, n=44, seed=9, span=2.2):
    """small paper confetti thrown up from (x, y) at t0; every piece shrinks to nothing before it stops being drawn."""
    u = lt - t0
    if u <= 0 or u >= span: return
    cols = [(255, 92, 122), (255, 210, 63), (61, 190, 110), (90, 170, 255), (255, 138, 61)]
    for i in range(n):
        a = -math.pi / 2 + (craft.rnd(seed, i) - 0.5) * 2.4; v = 520 + 620 * craft.rnd(seed, i + 70)
        px = x + math.cos(a) * v * u * 0.8; py = y + math.sin(a) * v * u + 620 * u * u
        k = min(1.0, u * 8, (span - u) * 2.5); w = 13 * k; h = 13 * k * abs(math.cos(u * 5 + i))+1
        if k > 0.05: d.ellipse([S(px - w), S(py - h), S(px + w), S(py + h)], fill=cols[i % 5]) if i % 3 else d.rectangle([S(px - w), S(py - h), S(px + w), S(py + h)], fill=cols[i % 5])


def rise(lt, t0, dur=0.5, dist=120):
    """(offset_y, u) for something easing up into place."""
    u = ease_out(prog(lt, t0, dur)); return dist * (1 - u), u


def grass_blades(d, t, y, n, seed, cols, x0=-25, x1=1105, depth=330):
    """swaying foreground blades rooted at staggered depths below y (never one flat cut-off line), far ones first."""
    for i in range(n):
        v = i / max(1, n - 1); b = y + 30 + depth * v; x = x0 + (x1 - x0) * craft.rnd(seed, i); h = (90 + 120 * craft.rnd(seed + 1, i)) * (0.85 + 0.5 * v)
        sw = 13 * math.sin(t * 1.4 + x * 0.01) * (0.85 + 0.5 * v); w = 8 + 5 * v; lean = (craft.rnd(seed + 2, i) - 0.5) * 40
        d.polygon([(S(x - w), S(b)), (S(x + sw * 0.4 + lean * 0.4 - w * 0.6), S(b - h * 0.5)), (S(x + sw + lean), S(b - h)), (S(x + sw * 0.4 + lean * 0.4 + w * 0.6), S(b - h * 0.5)), (S(x + w), S(b))], fill=cols[i % len(cols)])
