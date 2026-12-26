"""rigkit (Dec 26 2026): seam-free cartoon rigs. `merged()` draws a group of shapes with ONE outline around the union
(ink pass first, then the fills), so limbs, necks and heads join without inner lines or joint circles.
`folk()` is the series' person (same proportions as toon.draw_person) with two eyes, real hand targets (IK) and outfits.
`cues()` gives the approximate time a word is spoken inside its line, so beats and stickers can land on their word."""
import math, json, os
from toon import *
from toon2 import E, LN, poly, INK
from craft import tint


def EL(cx, cy, rx, ry, col, ang=0.0):
    return ("e", cx, cy, rx, ry, col, ang)


def CAP(pts, w, col):
    """round-ended thick line through pts; w may be a number or a list (tapered, one width per point)."""
    return ("c", list(pts), w, col)


def PG(pts, col):
    return ("p", list(pts), col)


def _paint(d, sh, grow, col=None):
    if sh[0] == "e":
        _, cx, cy, rx, ry, c, ang = sh
        rx, ry = rx + grow, ry + grow
        if not ang:
            d.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], fill=col or c); return
        ca, sa = math.cos(ang), math.sin(ang)
        d.polygon([(S(cx + rx * math.cos(a) * ca - ry * math.sin(a) * sa), S(cy + rx * math.cos(a) * sa + ry * math.sin(a) * ca))
                   for a in [2 * math.pi * i / 48 for i in range(48)]], fill=col or c)
    elif sh[0] == "c":
        _, pts, w, c = sh
        ws = w if isinstance(w, (list, tuple)) else [w] * len(pts)
        c = col or c
        for (a, wa), (b, wb) in zip(zip(pts, ws), zip(pts[1:], ws[1:])):
            ra, rb = wa / 2 + grow, wb / 2 + grow
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1e-6
            nx, ny = -dy / L, dx / L
            d.polygon([(S(a[0] + nx * ra), S(a[1] + ny * ra)), (S(b[0] + nx * rb), S(b[1] + ny * rb)),
                       (S(b[0] - nx * rb), S(b[1] - ny * rb)), (S(a[0] - nx * ra), S(a[1] - ny * ra))], fill=c)
        for (px, py), ww in zip(pts, ws):
            r = ww / 2 + grow
            d.ellipse([S(px - r), S(py - r), S(px + r), S(py + r)], fill=c)
    else:
        _, pts, c = sh
        P = [(S(a), S(b)) for a, b in pts]
        d.polygon(P, fill=col or c)
        if grow:
            d.line(P + [P[0], P[1]], fill=col or c, width=max(1, int(S(grow * 2))), joint="curve")


def merged(d, shapes, ow=5):
    for sh in shapes: _paint(d, sh, ow, INK)
    for sh in shapes: _paint(d, sh, 0)


def curve(P0, P1, P2, n=10):
    """quadratic bezier points."""
    return [((1 - u) ** 2 * P0[0] + 2 * u * (1 - u) * P1[0] + u * u * P2[0],
             (1 - u) ** 2 * P0[1] + 2 * u * (1 - u) * P1[1] + u * u * P2[1]) for u in [i / n for i in range(n + 1)]]


def spline(pts, n=6, closed=False):
    """Catmull-Rom through pts, for soft silhouettes."""
    out = []; m = len(pts)
    rng = range(m if closed else m - 1)
    g = (lambda i: pts[i % m]) if closed else (lambda i: pts[max(0, min(m - 1, i))])
    for i in rng:
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    if not closed: out.append(tuple(pts[-1]))
    return out


def eye(d, cx, cy, r, open_=1.0, look=(0.0, 0.0), expr="happy", lash=False):
    """one cartoon eye (white, big pupil, glint); shut = a smiling arc."""
    w = max(2, int(S(r * 0.26)))
    if expr == "joy" or open_ < 0.25:
        if expr == "joy": d.arc([S(cx - r), S(cy - r * 0.7), S(cx + r), S(cy + r)], 200, 340, fill=INK, width=max(3, int(S(r * 0.38))))
        else: LN(d, [(cx - r, cy), (cx + r, cy)], INK, r * 0.38)
        return
    rr = r * (1.2 if expr == "wow" else 1.0); h = rr * open_ * (0.55 if expr == "sleepy" else 1.0)
    d.ellipse([S(cx - rr), S(cy - h), S(cx + rr), S(cy + h)], fill=C["white"], outline=INK, width=w)
    pr = rr * 0.62; ph = min(pr, h * 0.9); px, py = cx + look[0] * rr * 0.28, cy + look[1] * h * 0.25
    d.ellipse([S(px - pr), S(py - ph), S(px + pr), S(py + ph)], fill=INK)
    d.ellipse([S(px + pr * 0.02), S(py - ph * 0.7), S(px + pr * 0.55), S(py - ph * 0.1)], fill=C["white"])


def smile(d, cx, cy, r, expr="happy", w=4):
    if expr == "wow": E(d, cx, cy + r * 0.3, r * 0.42, r * 0.55, INK, 0)
    elif expr == "sad": d.arc([S(cx - r), S(cy), S(cx + r), S(cy + r * 1.5)], 205, 335, fill=INK, width=int(S(w)))
    elif expr == "joy":
        d.chord([S(cx - r), S(cy - r * 0.9), S(cx + r), S(cy + r * 0.9)], 0, 180, fill=INK)
        d.chord([S(cx - r * 0.55), S(cy + r * 0.25), S(cx + r * 0.55), S(cy + r * 0.8)], 0, 180, fill=(240, 110, 130))
    else: d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r * 0.8)], 25, 155, fill=INK, width=int(S(w)))


def _ik(a, b, l1, l2, bend):
    dx, dy = b[0] - a[0], b[1] - a[1]; D = math.hypot(dx, dy) or 1e-6
    D2 = min(D, (l1 + l2) * 0.999); ux, uy = dx / D, dy / D
    c = clamp((l1 * l1 + D2 * D2 - l2 * l2) / (2 * l1 * D2), -1, 1); h = l1 * math.sqrt(max(0, 1 - c * c))
    e = (a[0] + ux * l1 * c - uy * h * bend, a[1] + uy * l1 * c + ux * h * bend)
    return e, (a[0] + ux * D2, a[1] + uy * D2)


REST = ((-0.05, 0.93), (0.3, 0.95))
CHEER = ((-0.5, 2.15), (0.6, 2.15))


def folk(d, x, y, s=1.0, facing=1, t=0.0, outfit="plain", body=(255, 120, 80), pants=(60, 70, 110), skin=(240, 190, 150),
         hair=(60, 40, 30), style="short", hands=REST, expr="happy", open_=1.0, look=(0.5, 0.0), walk=0.0, phase=0.0, trim=(255, 214, 90),
         hat=None):
    """(x, y) = feet. hands = ((near px, py), (far px, py)) targets in body units (px forward, py up; head centre 2.12).
    outfit: plain | coat (lab coat) | robe (ankle length) | gho (knee-length wrapped robe). Returns ((nx, ny), (fx, fy)) hand points."""
    k = 100 * s; f = facing; ow = max(3, 5 * s)
    br = 0.012 * math.sin(t * 2.2)
    def P(px, py): return (x + f * px * k, y - py * k)
    sk2 = tint(skin, 0.86)
    hip = 0.92
    def leg(sg):
        ph = phase + (0 if sg > 0 else math.pi); sw = math.sin(ph) * 0.34 * walk; lift = max(0, math.cos(ph)) * 0.16 * walk
        base = 0.1 * sg
        return [P(base, hip), P(base + sw * 0.55 + 0.05 * walk, 0.5 + lift * 0.7), P(base + sw, 0.08 + lift)], P(base + sw + 0.07, 0.055 + lift)
    def arm(sg, target, col):
        a = (0.03 - 0.12 * sg, 1.6 + br); up = target[1] > 1.95
        e, h = _ik(a, target, 0.36, 0.36, (1 if target[0] < a[0] else -1) * (1 if up else 1))
        return [CAP([P(*a), P(*e)], 0.21 * k, col), CAP([P(*e), P(*h)], 0.18 * k, col)], P(*h)
    far = tint(body, 0.84); coat = (250, 250, 252)
    shell = coat if outfit == "coat" else body
    # far arm, far leg
    sh, fh = arm(-1, hands[1], tint(shell, 0.86))
    merged(d, sh, ow); merged(d, [EL(*fh, 0.105 * k, 0.105 * k, sk2)], ow)
    if outfit != "robe":
        for sg in (-1, 1):
            pts, shoe = leg(sg); pc = pants if sg > 0 else tint(pants, 0.82)
            if outfit == "gho":   # bare-knee socks
                merged(d, [CAP(pts, 0.2 * k, (70, 70, 84) if sg > 0 else (56, 56, 70))], ow)
            else: merged(d, [CAP(pts, 0.23 * k, pc)], ow)
            merged(d, [EL(*shoe, 0.16 * k, 0.085 * k, (70, 52, 46))], ow)
    else:
        for sg in (-1, 1): merged(d, [EL(*P(0.12 * sg + 0.06 + 0.1 * walk * math.sin(phase + (0 if sg > 0 else math.pi)), 0.05), 0.15 * k, 0.07 * k, skin)], ow)
    # torso
    if outfit == "robe":
        sw = 0.05 * math.sin(phase) * walk
        merged(d, [PG([P(-0.24, 1.72 + br), P(0.26, 1.72 + br), P(0.36 + sw, 0.12), P(-0.34 + sw, 0.12)], body), EL(*P(0.01, 1.68 + br), 0.27 * k, 0.14 * k, body)], ow)
        for i in range(3): LN(d, [P(-0.12 + i * 0.14, 1.1), P(-0.18 + i * 0.19 + sw, 0.2)], tint(body, 0.86), 4 * s)
        LN(d, [P(-0.22, 1.7), P(0.22, 1.1), P(0.3, 0.95)], trim, 9 * s)
    elif outfit == "gho":
        merged(d, [PG([P(-0.27, 1.7 + br), P(0.29, 1.7 + br), P(0.34, 0.62), P(-0.32, 0.62)], body), EL(*P(0.01, 1.66 + br), 0.28 * k, 0.15 * k, body)], ow)
        for i in range(4): LN(d, [P(-0.2 + i * 0.14, 1.58), P(-0.22 + i * 0.16, 0.66)], trim, 5 * s)
        LN(d, [P(-0.29, 1.06), P(0.31, 1.06)], INK, 11 * s)
        poly(d, [P(0.02, 1.8), P(0.2, 1.78), P(0.05, 1.45)], (250, 250, 250), 0)
    else:
        low = 0.62 if outfit == "coat" else 0.9
        d.rounded_rectangle([S(min(P(-0.29, 0)[0], P(0.31, 0)[0])), S(P(0, 1.8 + br)[1]), S(max(P(-0.29, 0)[0], P(0.31, 0)[0])), S(P(0, low)[1])],
                            radius=S(0.2 * k), fill=shell, outline=INK, width=max(2, int(S(ow))))
        if outfit == "coat":
            poly(d, [P(-0.02, 1.78), P(0.24, 1.76), P(0.12, 1.4)], body, 3 * s)
            LN(d, [P(0.12, 1.4), P(0.12, 0.68)], (190, 196, 210), 4 * s)
    # head
    hc = P(0.05, 2.12 + br); r = 0.33 * k
    if style == "long":
        merged(d, [EL(hc[0] - f * 0.06 * k, hc[1] + 0.12 * k, 0.37 * k, 0.45 * k, hair)], ow)
    if style == "bun":
        merged(d, [EL(hc[0] - f * 0.3 * k, hc[1] - 0.12 * k, 0.15 * k, 0.15 * k, hair)], ow)
    merged(d, [EL(hc[0], hc[1], r, r, skin)], ow)
    if style == "beard":
        d.chord([S(hc[0] - r), S(hc[1] - r * 0.9), S(hc[0] + r), S(hc[1] + r * 1.32)], 5, 175, fill=hair)
        d.arc([S(hc[0] - r - ow), S(hc[1] - r * 0.9 - ow), S(hc[0] + r + ow), S(hc[1] + r * 1.32 + ow)], 0, 180, fill=INK, width=max(2, int(S(ow))))
    if style != "bald":
        if style == "curly":
            merged(d, [EL(hc[0] + r * math.cos(a) * 0.86, hc[1] - r * 0.1 + r * math.sin(a) * 0.95, 0.12 * k, 0.12 * k, hair) for a in [math.pi + i * math.pi / 6 for i in range(7)]], ow * 0.8)
            d.chord([S(hc[0] - r * 0.98), S(hc[1] - r), S(hc[0] + r * 0.98), S(hc[1] + r * 0.25)], 180, 360, fill=hair)
        else:
            bx = [S(hc[0] - r * 1.05), S(hc[1] - r * 1.1), S(hc[0] + r * 1.05), S(hc[1] + r * 0.3)]
            d.chord(bx, 180, 360, fill=hair)
            d.arc([bx[0] - S(ow), bx[1] - S(ow), bx[2] + S(ow), bx[3] + S(ow)], 178, 362, fill=INK, width=max(2, int(S(ow))))
    if hat:
        d.chord([S(hc[0] - r * 1.1), S(hc[1] - r * 1.3), S(hc[0] + r * 1.1), S(hc[1] + r * 0.5)], 180, 360, fill=hat, outline=INK, width=max(2, int(S(ow))))
        merged(d, [CAP([(hc[0] - r * 1.05, hc[1] - r * 0.4), (hc[0] + r * 1.05 + f * r * 0.25, hc[1] - r * 0.4)], 0.07 * k, tint(hat, 0.85))], ow * 0.8)
    for ex in (0.0, 0.2):
        eye(d, hc[0] + f * (0.03 + ex) * k, hc[1] + 0.03 * k, 0.062 * k, open_, look=(f * look[0], look[1]), expr=expr)
    d.ellipse([S(hc[0] - f * 0.1 * k - 0.05 * k), S(hc[1] + 0.12 * k), S(hc[0] - f * 0.1 * k + 0.05 * k), S(hc[1] + 0.19 * k)], fill=(255, 150, 160))
    smile(d, hc[0] + f * 0.13 * k, hc[1] + 0.15 * k, 0.075 * k, expr, 3.5 * s)
    # near arm last
    sh, nh = arm(1, hands[0], tint(shell, 0.95) if outfit == "coat" else body)
    merged(d, sh, ow); merged(d, [EL(*nh, 0.105 * k, 0.105 * k, skin)], ow)
    return nh, fh


def cues(ep, lines, repo=None):
    """cue(i, "word", n=0) -> approx. seconds into scene i at which the n-th match of `word` is spoken."""
    repo = repo or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    try: tim = json.load(open(f"{repo}/out/{ep}/timing.json"))
    except FileNotFoundError: tim = dict(durs=[6.0] * len(lines), starts=[i * 6.5 for i in range(len(lines))])
    def cue(i, word, n=0):
        L = lines[i]; p = -1
        for _ in range(n + 1):
            p = L.find(word, p + 1)
        assert p >= 0, (i, word)
        w = lambda s: len(s) + 4 * sum(s.count(c) for c in ".?!:") + 2 * s.count(",") + 6 * sum(ch.isdigit() for ch in s) * 0.5
        return 0.07 + 0.05 + (tim["durs"][i] - 0.2) * w(L[:p]) / w(L) if i else 0.05 + (tim["durs"][i] - 0.2) * w(L[:p]) / w(L)
    cue.starts = tim["starts"]; cue.durs = tim["durs"]
    return cue
