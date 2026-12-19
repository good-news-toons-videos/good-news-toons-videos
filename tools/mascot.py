"""Mascot overlay for run2 episodes (owner rule, Dec 14/16 2026).

The mascot is drawn ONLY with tools/pip.py (verbatim copy of the pip-mascot skill; never edit it, never redraw it).
Each frame's pip_svg(...) is rasterised with rsvg-convert (cached) and pasted on the finished 1x frame, after the
scene crossfades and the loop blend and before the captions, so it never ghosts in a crossfade and never restarts at a cut.

An episode passes a TRACK: a list of appearances
    dict(t0=..., t1=..., x=135, y=1390, s=0.72,          # (x, y) = point between the feet, on the 1080x1920 frame
         enter="left" | None,  exit="left" | None,      # None only at t=0 (loop start) and at the very end (loop end)
         acts=[(t, pose, expr), ...])                   # absolute times; pose in rest/wave/point/cheer/shrug
Entrances/exits hop in/out from the left edge (0.7 s, 2 hops, squash on landings). Pose/expression swaps cross-
dissolve over 4 frames through a blink (no snap). Idle: light bob + blinks. Periodic motion (bob, wave) is phase-locked
to the episode length so the last frame matches frame 0 for the loop.
Safe area: keep x+90*s < 850 and y <= 1400 (above the captions at y~1420-1520 and the bottom 20%).
"""
import io, math, subprocess
from functools import lru_cache
from PIL import Image
from pip import pip_svg, blink_at

ENTER = 0.7
XF = 4 / 30          # pose cross-dissolve
OFF_X = -170         # off-screen x for entrances/exits


@lru_cache(maxsize=4096)
def sprite(s, expr, pose, look, blink, wave_q, squash_q, flip):
    """rasterise one mascot pose -> (RGBA image, anchor_x, anchor_y) with the feet point at the anchor."""
    w, h = int(330 * s) + 8, int(360 * s) + 8
    ax, ay = w / 2, h - 26 * s
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           + pip_svg(ax, ay, s, expression=expr, pose=pose, look=look, blink=blink,
                     wave=wave_q / 48.0, squash=squash_q / 100.0, flip=flip) + '</svg>')
    png = subprocess.run(["rsvg-convert", "-f", "png"], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA"), ax, ay


def _ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def _events(app):
    """the appearance's pose timeline, with the hop-in/hop-out poses added so every swap is a cross-dissolve."""
    acts = sorted(app.get("acts", [(app["t0"], "rest", "happy")]))
    ev = []
    t_in = app["t0"] + (ENTER if app.get("enter") else 0.0)
    if app.get("enter"):
        ev.append((app["t0"], "rest", "excited"))
    first = [a for a in acts if a[0] <= t_in]
    rest = [a for a in acts if a[0] > t_in]
    ev.append((t_in, *(first[-1][1:] if first else acts[0][1:])))
    ev += rest
    if app.get("exit"):
        ev = [e for e in ev if e[0] < app["t1"] - ENTER]
        ev.append((app["t1"] - ENTER, "rest", "happy"))
    return ev


def _state_at(app, t):
    """(pose, expr, t_change, previous event) active at t inside one appearance."""
    ev = _events(app)
    idx = 0
    for i, e in enumerate(ev):
        if e[0] <= t:
            idx = i
    prev = ev[idx - 1] if idx > 0 else None
    if prev is not None and ev[idx][1:] == prev[1:]:
        prev = None
    return ev[idx][1], ev[idx][2], ev[idx][0], prev


def state(track, t, total):
    """everything needed to draw the mascot at time t, or None when it is off screen."""
    for app in track:
        if not (app["t0"] <= t < app["t1"] or (app.get("exit") is None and app["t1"] >= total - 1e-6 and t >= app["t0"])):
            continue
        x, y, s = app["x"], app["y"], app.get("s", 0.72)
        sq, flip, dy = 1.0, app.get("flip", False), 0.0
        lt_in, lt_out = t - app["t0"], app["t1"] - t
        mode = None
        if app.get("enter") == "left" and lt_in < ENTER:
            u = lt_in / ENTER
            x = OFF_X + (x - OFF_X) * _ease(u)
            ph = (u * 2) % 1.0
            dy = -55 * s * math.sin(math.pi * ph)
            sq = 0.86 if (ph < 0.1 or ph > 0.92) else 1.08
            if u > 0.9:      # settle on the landing
                sq = 0.9 + 0.1 * (u - 0.9) / 0.1
            mode = "move"
        elif app.get("exit") == "left" and lt_out < ENTER:
            u = 1 - lt_out / ENTER
            x = x + (OFF_X - x) * _ease(u)
            ph = (u * 2) % 1.0
            dy = -55 * s * math.sin(math.pi * ph)
            sq = 0.86 if (ph < 0.1 or ph > 0.92) else 1.08
            flip = not flip
            mode = "move"
        pose, expr, tc, prev = _state_at(app, t)
        # periodic idle, phase-locked to the episode length so t=total matches t=0
        nb = max(1, round(total / 2.2))
        bob = math.sin(2 * math.pi * nb * t / total)
        if mode is None:
            dy += -6 * s * bob
            sq *= 1.0 + 0.025 * bob
        nw = max(1, round(total * 1.6))
        wave = (nw * t / total) % 1.0
        blink = blink_at(t + app.get("seed", 0.4), every=3.3) and mode is None
        look = app.get("look", (0.6, 0.0)) if pose in ("point",) else (0.0, 0.0)
        if expr == "thinking":
            look = (0, 0)
        return dict(x=x, y=y + dy, s=s, pose=pose, expr=expr, tc=tc, prev=prev, sq=sq, flip=flip, wave=wave,
                    blink=blink, look=look, t=t)
    return None


def _paste(frame, st, pose, expr, blink):
    look = tuple(round(v, 2) for v in st["look"])
    img, ax, ay = sprite(round(st["s"], 3), expr, pose, look, bool(blink), int(st["wave"] * 48) % 48,
                         int(round(st["sq"] * 100)), bool(st["flip"]))
    return img, int(round(st["x"] - ax)), int(round(st["y"] - ay))


def draw(frame, track, t, total):
    """paste the mascot onto a finished 1x RGB frame (in place)."""
    st = state(track, t, total)
    if st is None:
        return frame
    k = t - st["tc"]
    if st["prev"] is not None and 0 <= k < XF:
        # swap through a blink: old pose fades out, new pose fades in, both with eyes shut
        a_img, ax, ay = _paste(frame, st, st["prev"][1], st["prev"][2], True)
        b_img, bx, by = _paste(frame, st, st["pose"], st["expr"], True)
        u = _ease(k / XF)
        layer = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        layer.alpha_composite(a_img, (max(0, ax), max(0, ay)), (max(0, -ax), max(0, -ay)))
        lb = Image.new("RGBA", frame.size, (0, 0, 0, 0))
        lb.alpha_composite(b_img, (max(0, bx), max(0, by)), (max(0, -bx), max(0, -by)))
        layer = Image.blend(layer, lb, u)
        frame.paste(layer, (0, 0), layer)
        return frame
    img, x0, y0 = _paste(frame, st, st["pose"], st["expr"], st["blink"])
    frame.paste(img, (x0, y0), img)
    return frame


def model_sheet(path):
    """refs/characters/mascot.png: every expression and pose, plus a flipped view, on #FFF7EC."""
    from PIL import ImageDraw, ImageFont
    exprs = ["happy", "excited", "surprised", "thinking", "wink", "sad", "talk"]
    poses = ["rest", "wave", "point", "cheer", "shrug"]
    cw, ch = 300, 360
    cols = 7
    sheet = Image.new("RGB", (cols * cw, 2 * ch + 110), "#FFF7EC")
    d = ImageDraw.Draw(sheet)
    try:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
        fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    except Exception:
        f = fb = None
    d.text((20, 20), "Mascot model sheet (drawn by tools/pip.py, pip_svg) - never name it on screen", fill="#2B1D14", font=fb)
    items = [(e, "rest", False) for e in exprs] + [("happy", p, False) for p in poses] + [("happy", "point", True), ("excited", "cheer", True)]
    for i, (e, p, fl) in enumerate(items):
        r, c = divmod(i, cols)
        x0, y0 = c * cw, 80 + r * ch
        img, ax, ay = sprite(1.0, e, p, (0.0, 0.0), False, 12, 100, fl)
        sheet.paste(img, (int(x0 + cw / 2 - ax), int(y0 + ch - 50 - ay)), img)
        d.text((x0 + 14, y0 + ch - 44), f"{e} / {p}" + (" / flip" if fl else ""), fill="#2B1D14", font=f)
    sheet.save(path)
    return path
