"""Cast for ep034 (Dog Aging Project: dog and human lifespans follow the same map, Dec 2026). Original flat dogs.
Reference notes (refs/episodes/ep034.md): a giant breed (Great-Dane-like: very tall, deep chest, long legs, long muzzle,
floppy ears, short coat), a small long-bodied breed (dachshund-like: long low body, very short legs, long floppy ears),
and a medium mixed-breed (patchy coat, one ear up one down). Four legs and one tail each."""
import math
from PIL import Image, ImageDraw
from toon import *
from toon2 import E, LN, thick, poly, INK
from craft import draw_eyes, tint, rnd

BREEDS = {
    #          body len, body h, leg len, head r, muzzle, ear, coat,           patch,          tail
    "giant": dict(L=1.35, Hb=0.62, leg=0.95, hr=0.34, mz=0.34, ear="flop", coat=(150, 160, 176), patch=None, tail=0.7),
    "small": dict(L=1.2, Hb=0.42, leg=0.2, hr=0.3, mz=0.26, ear="long", coat=(176, 96, 56), patch=None, tail=0.45),
    "mixed": dict(L=1.0, Hb=0.56, leg=0.45, hr=0.34, mz=0.22, ear="mix", coat=(236, 214, 176), patch=(150, 100, 64), tail=0.5),
}


def draw_dog(d, x, y, s=1.0, breed="mixed", facing=1, phase=0.0, walk=0.0, open_=1.0, expr="happy", wag=0.0,
             look=(0.6, 0.0), sit=0.0, tongue=0.0, col=None):
    """side/three-quarter dog. (x, y) = ground point under the middle of the body. Returns the nose point."""
    b = BREEDS[breed]; f = facing; k = 100 * s
    coat = col or b["coat"]; dark = tint(coat, 0.82)
    L, Hb, leg = b["L"], b["Hb"], b["leg"]
    by = y - (leg + Hb * 0.35) * k + sit * 0.25 * leg * k
    bounce = 0.03 * abs(math.sin(phase)) * walk * k
    by -= bounce
    def P(px, py): return (x + f * px * k, by - py * k)
    # tail (wags)
    tw = math.sin(phase * 2 + 1) * 0.5 * (wag + 0.15)
    tb = P(-L / 2, Hb * 0.25)
    tail = [tb, P(-L / 2 - 0.2 * b["tail"], Hb * 0.25 + 0.3 * b["tail"] + 0.1 * tw), P(-L / 2 - 0.3 * b["tail"] + 0.15 * tw, Hb * 0.25 + 0.6 * b["tail"])]
    thick(d, tail, coat, 0.09 * k, 5 * s)
    # far legs
    for lx, ph in [(-L / 2 + 0.18, math.pi), (L / 2 - 0.15, 0.0)]:
        sw = math.sin(phase + ph) * 0.18 * walk * leg
        top = P(lx, 0.0); foot = (x + f * (lx + sw) * k, y - max(0, math.sin(phase + ph)) * 0.08 * walk * k)
        if sit > 0.5 and lx < 0:
            foot = P(lx + 0.15, -Hb * 0.5 - 0.1)
        thick(d, [top, foot], dark, 0.16 * k, 5 * s)
        E(d, foot[0] + f * 0.04 * k, foot[1], 0.09 * k, 0.05 * k, dark, 4 * s)
    # body
    E(d, *P(0, 0), L / 2 * k, Hb / 2 * k, coat, 6 * s)
    if b["patch"]:
        E(d, *P(-0.12, 0.05), 0.2 * k, 0.13 * k, b["patch"], 0)
    E(d, *P(0.05, -Hb * 0.3), L * 0.35 * k, Hb * 0.18 * k, tint(coat, 1.12), 0)
    # neck + head
    hx, hy = P(L / 2 + 0.05, Hb * 0.55 + (0.25 if breed == "giant" else 0.12))
    thick(d, [P(L / 2 - 0.1, Hb * 0.1), (hx, hy)], coat, 0.2 * k, 5 * s)
    E(d, hx, hy, b["hr"] * k, b["hr"] * 0.92 * k, coat, 6 * s)
    nx, ny = hx + f * (b["hr"] + b["mz"] * 0.7) * k, hy + 0.06 * k
    d.rounded_rectangle([S(min(hx, nx + f * 0.05 * k) - 0.0), S(hy - 0.04 * k), S(max(hx, nx + f * 0.05 * k)), S(hy + 0.17 * k)],
                        radius=S(0.09 * k), fill=coat, outline=INK, width=int(S(5 * s)))
    E(d, hx + f * 0.05 * k, hy + 0.02 * k, b["hr"] * 0.8 * k, b["hr"] * 0.7 * k, coat, 0)
    E(d, nx + f * 0.04 * k, ny - 0.03 * k, 0.07 * k, 0.055 * k, INK, 0)
    if tongue > 0:
        E(d, nx - f * 0.08 * k, hy + 0.2 * k + 0.05 * k * tongue, 0.05 * k, 0.07 * k * tongue, (240, 110, 130), 3)
    if expr in ("happy", "joy"):
        d.arc([S(nx - f * 0.18 * k - 0.07 * k), S(hy + 0.04 * k), S(nx - f * 0.18 * k + 0.07 * k), S(hy + 0.15 * k)], 20, 160, fill=INK, width=max(2, int(S(3.5 * s))))
    draw_eyes(d, hx + f * 0.1 * k, hy - 0.07 * k, 0.065 * k * (1 + b["hr"]), open_, look=(f * abs(look[0]), look[1]), gap=0.001, expr=expr)
    # ears
    ex0, ey0 = hx - f * 0.08 * k, hy - b["hr"] * 0.75 * k
    if b["ear"] == "long":
        poly(d, [(ex0, ey0), (ex0 - f * 0.12 * k, ey0 + 0.05 * k), (ex0 - f * 0.1 * k, ey0 + 0.42 * k), (ex0 + f * 0.04 * k, ey0 + 0.38 * k)], dark, 5 * s)
    elif b["ear"] == "flop":
        poly(d, [(ex0, ey0), (ex0 - f * 0.14 * k, ey0 + 0.04 * k), (ex0 - f * 0.12 * k, ey0 + 0.26 * k), (ex0 + f * 0.02 * k, ey0 + 0.2 * k)], dark, 5 * s)
    else:   # mixed: one up, one flopped
        poly(d, [(ex0, ey0 + 0.02 * k), (ex0 - f * 0.06 * k, ey0 - 0.22 * k), (ex0 + f * 0.1 * k, ey0 - 0.02 * k)], b["patch"], 5 * s)
        poly(d, [(ex0 - f * 0.1 * k, ey0 + 0.04 * k), (ex0 - f * 0.24 * k, ey0 + 0.06 * k), (ex0 - f * 0.2 * k, ey0 + 0.24 * k)], b["patch"], 5 * s)
    # near legs
    for lx, ph in [(-L / 2 + 0.25, 0.0), (L / 2 - 0.08, math.pi)]:
        sw = math.sin(phase + ph) * 0.18 * walk * leg
        top = P(lx, 0.0); foot = (x + f * (lx + sw) * k, y - max(0, math.sin(phase + ph)) * 0.08 * walk * k)
        if sit > 0.5 and lx < 0:
            foot = P(lx + 0.2, -Hb * 0.5 - 0.1)
        thick(d, [top, foot], coat, 0.17 * k, 5 * s)
        E(d, foot[0] + f * 0.04 * k, foot[1], 0.1 * k, 0.055 * k, coat, 4 * s)
    return (nx, ny)


def draw_owner(d, x, y, s=1.0, facing=1, phase=0.0, run=0.0, arms_up=0.0, body=(90, 170, 240), hair=(60, 40, 30), skin=(226, 170, 128)):
    draw_person(d, x, y, s, phase, facing, body=body, skin=skin, hair=hair, run=run, arms_up=arms_up)


def draw_survey(d, x, y, s=1.0, ticks=3, t=0.0):
    """a clipboard survey with tick boxes filling in."""
    k = 100 * s
    d.rounded_rectangle([S(x - 1.1 * k), S(y - 1.5 * k), S(x + 1.1 * k), S(y + 1.5 * k)], radius=S(0.12 * k), fill=(196, 150, 104), outline=INK, width=int(S(6)))
    d.rounded_rectangle([S(x - 0.95 * k), S(y - 1.3 * k), S(x + 0.95 * k), S(y + 1.35 * k)], radius=S(0.06 * k), fill=(252, 250, 244), outline=INK, width=int(S(4)))
    d.rounded_rectangle([S(x - 0.4 * k), S(y - 1.62 * k), S(x + 0.4 * k), S(y - 1.38 * k)], radius=S(0.06 * k), fill=(170, 176, 190), outline=INK, width=int(S(4)))
    for i in range(5):
        yy = y - 0.95 * k + i * 0.5 * k
        d.rectangle([S(x - 0.8 * k), S(yy - 0.12 * k), S(x - 0.56 * k), S(yy + 0.12 * k)], outline=INK, width=int(S(4)))
        LN(d, [(x - 0.4 * k, yy), (x + 0.75 * k, yy)], (200, 200, 210), 6 * s)
        if i < ticks:
            LN(d, [(x - 0.78 * k, yy), (x - 0.7 * k, yy + 0.1 * k), (x - 0.5 * k, yy - 0.18 * k)], (61, 190, 110), 7 * s)


def draw_glass(d, x, y, s=1.0, t=0.0):
    k = 100 * s
    poly(d, [(x - 0.4 * k, y - 1.0 * k), (x + 0.4 * k, y - 1.0 * k), (x + 0.32 * k, y), (x - 0.32 * k, y)], (220, 240, 255), 5)
    lvl = 0.35 + 0.03 * math.sin(t * 2)
    poly(d, [(x - 0.37 * k, y - (1.0 - lvl) * k), (x + 0.37 * k, y - (1.0 - lvl) * k), (x + 0.32 * k, y), (x - 0.32 * k, y)], (120, 196, 246), 0)


def draw_breeze(d, x, y, w, t=0.0, col=(220, 236, 255)):
    for i in range(3):
        yy = y + i * 50
        ph = t * 2 + i
        pts = [(x + w * u / 12, yy + 14 * math.sin(ph + u * 0.9)) for u in range(13)]
        LN(d, pts, col, 8)


def draw_doghouse_home(d, x, base, s=1.0):
    """a small family house with a dog door."""
    k = 100 * s
    d.rectangle([S(x - 1.4 * k), S(base - 1.6 * k), S(x + 1.4 * k), S(base)], fill=(255, 214, 160), outline=INK, width=int(S(6)))
    poly(d, [(x - 1.7 * k, base - 1.5 * k), (x, base - 2.7 * k), (x + 1.7 * k, base - 1.5 * k)], (230, 100, 90), 6)
    d.rounded_rectangle([S(x - 0.4 * k), S(base - 1.0 * k), S(x + 0.4 * k), S(base)], radius=S(0.1 * k), fill=(150, 100, 70), outline=INK, width=int(S(5)))
    d.rounded_rectangle([S(x + 0.6 * k), S(base - 1.2 * k), S(x + 1.2 * k), S(base - 0.6 * k)], radius=S(0.05 * k), fill=(190, 226, 255), outline=INK, width=int(S(5)))
    d.chord([S(x - 0.22 * k), S(base - 0.45 * k), S(x + 0.22 * k), S(base + 0.0 * k)], 180, 360, fill=(110, 70, 50), outline=INK, width=int(S(4)))
