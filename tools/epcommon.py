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
    text_center(d, cx, y - h / 2 + 54, top, 58, fill=C["white"])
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
