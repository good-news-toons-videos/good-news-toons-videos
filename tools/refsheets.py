"""Render the model sheets in refs/characters/ straight from the drawing code (owner rule, Dec 16 2026).

usage: python3 tools/refsheets.py            # every sheet
       python3 tools/refsheets.py dog shrew  # only these
Each sheet: one cell per view/expression on #FFF7EC, drawn by the same function the episodes call, so a sheet is
re-rendered whenever its drawing code changes. refs/README.md indexes them (function + palette)."""
import math, os, sys, traceback
from PIL import Image, ImageDraw, ImageFont
import toon
from toon import *

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "refs", "characters")
CELL_W, CELL_H = 540, 640          # design px per cell (rendered on the 2x canvas, saved at 1x/2)
BG = (255, 247, 236)


def sheet(name, title, cells, cols=4):
    """cells = [(label, fn(img, d, cx, base)), ...]; base = ground line of the cell."""
    rows = (len(cells) + cols - 1) // cols
    img = Image.new("RGBA", (int(S(CELL_W * cols)), int(S(CELL_H * rows + 90))), BG + (255,))
    d = ImageDraw.Draw(img)
    ok = 0
    for i, (label, fn) in enumerate(cells):
        c, r = i % cols, i // cols
        cx, base = c * CELL_W + CELL_W / 2, 90 + r * CELL_H + CELL_H - 90
        cell = Image.new("RGBA", (int(S(CELL_W)), int(S(CELL_H))), BG + (255,))
        cd = ImageDraw.Draw(cell)
        try:
            fn(cell, cd, CELL_W / 2, CELL_H - 90)
            ok += 1
        except Exception as e:
            text_center(cd, CELL_W / 2, CELL_H / 2, "n/a", 40, fill=(200, 80, 80))
            print(f"  {name}/{label}: {type(e).__name__}: {e}")
        img.alpha_composite(cell, (int(S(c * CELL_W)), int(S(90 + r * CELL_H))))
        d.rectangle([S(c * CELL_W), S(90 + r * CELL_H), S(c * CELL_W + CELL_W), S(90 + r * CELL_H + CELL_H)], outline=(230, 214, 190), width=2)
        text_center(d, cx, 90 + r * CELL_H + CELL_H - 40, label, 30, path=FONT_XB)
    text_center(d, CELL_W * cols / 2, 46, title, 44)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{name}.png")
    img.convert("RGB").resize((img.width // 2, img.height // 2), Image.LANCZOS).save(path)
    print(path, f"({ok}/{len(cells)} cells)")
    return path


def views(fn, scale, extra=None, faces=("happy", "wow")):
    """standard views for a side-view rig with facing=+-1 and an expr kwarg."""
    out = [("facing right", lambda im, d, x, b: fn(im, d, x, b, scale, 1, {})),
           ("facing left", lambda im, d, x, b: fn(im, d, x, b, scale, -1, {}))]
    for e in faces[1:]:
        out.append((f"expr: {e}", lambda im, d, x, b, e=e: fn(im, d, x, b, scale, 1, {"expr": e})))
    for lab, kw in (extra or []):
        out.append((lab, lambda im, d, x, b, kw=kw: fn(im, d, x, b, scale, 1, kw)))
    return out


def SHEETS():
    S_ = {}
    # ---------------- Dec 26 2026 (ep039-ep045)
    import rigkit as rk, cast_hippo as hp, cast_bison as bs, cast_wolf as wf, cast_freggs as fg, cast_mosaic as mo, cast_debt as debt_, cast_bhutan as bh
    S_["folk"] = ("People (rigkit.folk)", [(lab, lambda im, d, x, b, kw=kw: rk.folk(d, x, b, 1.7, **kw)) for lab, kw in (
        ("plain", {}), ("facing left, long hair", dict(facing=-1, style="long", body=(90, 170, 240))), ("cheer, joy", dict(hands=rk.CHEER, expr="joy", style="curly")), ("walking, wow", dict(walk=1, phase=1, expr="wow", style="bun")),
        ("lab coat", dict(outfit="coat", body=(90, 170, 210), hands=((0.6, 1.6), (0.3, 0.95)))), ("robe, beard", dict(outfit="robe", body=(244, 238, 222), style="beard", hair=(206, 206, 212))), ("gho", dict(outfit="gho", body=(166, 62, 58))), ("hat", dict(hat=(224, 192, 130), body=(240, 226, 190))))])
    S_["hippo"] = ("Pygmy hippo (cast_hippo.draw_hippo)", [("adult right", lambda im, d, x, b: hp.draw_hippo(d, x - 20, b, 1.6)), ("adult left, walking", lambda im, d, x, b: hp.draw_hippo(d, x + 20, b, 1.6, -1, walk=1, phase=1)), ("lying, sleepy", lambda im, d, x, b: hp.draw_hippo(d, x - 20, b, 1.6, lie=1, expr="sleepy")), ("sister, bow", lambda im, d, x, b: hp.draw_hippo(d, x - 20, b, 1.6, bow=(255, 110, 150))),
        ("calf right", lambda im, d, x, b: hp.draw_hippo(d, x - 20, b, 1.4, baby=True)), ("calf left, joy", lambda im, d, x, b: hp.draw_hippo(d, x + 20, b, 1.4, -1, baby=True, expr="joy")), ("calf wow", lambda im, d, x, b: hp.draw_hippo(d, x - 20, b, 1.4, baby=True, expr="wow")), ("gift crate", lambda im, d, x, b: hp.draw_crate(d, x, b, 380, 240))])
    S_["bison"] = ("Bison + wild bees (cast_bison)", [("bison right", lambda im, d, x, b: bs.draw_bison(d, x - 10, b, 1.6)), ("bison left, grazing", lambda im, d, x, b: bs.draw_bison(d, x + 10, b, 1.6, -1, graze=1, walk=1, phase=1)), ("L. ascheri", lambda im, d, x, b: bs.draw_wildbee(d, x, b - 200, 2.0)), ("L. ascheri left, joy", lambda im, d, x, b: bs.draw_wildbee(d, x, b - 200, 2.0, -1, expr="joy")),
        ("H. sparsus", lambda im, d, x, b: bs.draw_wildbee(d, x, b - 200, 2.0, kind="sparsus")), ("pinned specimen", lambda im, d, x, b: bs.draw_pinbee(d, x, b - 220, 2.6)), ("flower", lambda im, d, x, b: bs.draw_flower(d, x, b, 280, 130)), ("Manitoba", lambda im, d, x, b: bs.draw_manitoba(d, x, b - 220, 300))])
    S_["wolf"] = ("Maned wolf (cast_wolf.draw_wolf)", [("Ruda, 3 legs, collar", lambda im, d, x, b: wf.draw_wolf(d, x - 20, b, 1.5, collar=(90, 170, 240))), ("Ruda left, hop", lambda im, d, x, b: wf.draw_wolf(d, x + 20, b, 1.5, -1, collar=(90, 170, 240), walk=1, phase=1)), ("Cecilia, 4 legs", lambda im, d, x, b: wf.draw_wolf(d, x - 20, b, 1.5, three=False, coat=(212, 112, 58), collar=(236, 110, 150))), ("lying, bandage", lambda im, d, x, b: wf.draw_wolf(d, x - 30, b, 1.5, lie=1, bandage=True)),
        ("Brazil", lambda im, d, x, b: wf.draw_brazil(d, x, b - 220, 400)), ("camera trap", lambda im, d, x, b: wf.draw_camera_trap(d, x, b, 1.6))])
    nite_ = lambda im: im.paste((26, 22, 62), [0, 0, im.width, im.height])
    S_["freggs"] = ("frEGGs, stars, swan (cast_freggs)", [("frEGG", lambda im, d, x, b: (nite_(im), fg.draw_fregg(im, x - 60, b - 150, 1.2))), ("frEGG, baby star inside", lambda im, d, x, b: (nite_(im), fg.draw_fregg(im, x - 60, b - 150, 1.2, inner=1))), ("big star, blowing", lambda im, d, x, b: (nite_(im), fg.draw_bigstar(im, x, b - 220, 120, blow=1))), ("baby star", lambda im, d, x, b: (nite_(im), fg.draw_babystar(d, x, b - 220, 1.4))), ("swan", lambda im, d, x, b: fg.draw_swan(d, x - 20, b, 1.6)), ("nest", lambda im, d, x, b: (fg.draw_nest(d, x, b - 120, 1.4, False), fg.draw_nest(d, x, b - 120, 1.4)))])
    S_["mosaic"] = ("Mieza mosaic (cast_mosaic)", [("whole floor (pebbles)", lambda im, d, x, b: mo.paste_floor(im, x, b - 220, 440)), ("flower close-up", lambda im, d, x, b: im.alpha_composite(mo.macro(750, 750, 420, int(S(440))), (int(S(x - 220)), int(S(b - 440))))), ("corner figure", lambda im, d, x, b: im.alpha_composite(mo.macro(1316, 182, 330, int(S(440))), (int(S(x - 220)), int(S(b - 440))))), ("brush", lambda im, d, x, b: mo.draw_brush(d, x, b - 160, 2.2)), ("column", lambda im, d, x, b: mo.draw_column(d, x, b, 380)), ("couch", lambda im, d, x, b: mo.draw_couch(d, x, b, 1.6))])
    S_["debt"] = ("Medical debt story props (cast_debt)", [("$1 coin", lambda im, d, x, b: debt_.draw_dollar(d, x, b - 190, 1.4)), ("$1 cheering", lambda im, d, x, b: debt_.draw_dollar(d, x, b - 190, 1.4, expr="joy", hands=((-1.2, 0.85), (1.2, 0.85)))), ("bill", lambda im, d, x, b: debt_.draw_bill(im, x, b - 220, 300)), ("bill, canceled", lambda im, d, x, b: debt_.draw_bill(im, x, b - 220, 300, stamp=1)), ("church", lambda im, d, x, b: debt_.draw_church(d, x, b, 0.85)), ("mailbox", lambda im, d, x, b: debt_.draw_mailbox(d, x, b, 1.4)), ("letter", lambda im, d, x, b: debt_.letter(im, x, b - 220, 380)), ("goal thermometer", lambda im, d, x, b: debt_.draw_goal(d, x, b - 90, 340, 0.6))])
    S_["bhutan"] = ("Bhutan malaria story (cast_bhutan)", [("dzong-style building", lambda im, d, x, b: bh.draw_dzong(d, x, b, 1.0)), ("farmhouse", lambda im, d, x, b: bh.draw_house_b(d, x, b, 1.6)), ("mosquito", lambda im, d, x, b: bh.draw_mosquito(d, x, b - 200, 2.0)), ("mosquito leaving", lambda im, d, x, b: bh.draw_mosquito(d, x, b - 240, 1.8, -1, expr="sad", bag=(250, 170, 80))), ("gho", lambda im, d, x, b: rk.folk(d, x, b, 1.7, **bh.GHO)), ("kira", lambda im, d, x, b: rk.folk(d, x, b, 1.7, **bh.KIRA)), ("health worker", lambda im, d, x, b: rk.folk(d, x, b, 1.7, **bh.HW)), ("Bhutan outline", lambda im, d, x, b: bh.draw_bhutan(d, x, b - 220, 440))])
    # ---------------- new this week (ep032-ep038)
    import cast_shrew as sh
    S_["shrew"] = ("Shrew (cast_shrew.draw_shrew) + nickel, skull, CT, trap", views(
        lambda im, d, x, b, s, f, kw: sh.draw_shrew(d, x, b, s, f, **kw), 1.3,
        [("walking", {"walk": 1.0, "phase": 1.0}), ("rearing, sniffing", {"rear": 1.0, "sniff": 1.0})]) + [
        ("nickel (draw_nickel)", lambda im, d, x, b: sh.draw_nickel(d, x, b - 200, 110)),
        ("skull (draw_skull)", lambda im, d, x, b: sh.draw_skull(d, x, b - 200, 1.8)),
        ("micro-CT (draw_ct)", lambda im, d, x, b: sh.draw_ct(d, x, b - 260, 1.1, scan=0.5)),
        ("live trap (draw_trap)", lambda im, d, x, b: sh.draw_trap(d, x, b - 100, 1.6))])
    import cast_dog as dg
    cells = []
    for br in ("giant", "small", "mixed"):
        cells += [(f"{br} right", lambda im, d, x, b, br=br: dg.draw_dog(d, x, b, 1.1 if br != "small" else 1.4, br, 1)),
                  (f"{br} left, wag+tongue", lambda im, d, x, b, br=br: dg.draw_dog(d, x, b, 1.1 if br != "small" else 1.4, br, -1, wag=1, tongue=1))]
    cells += [("survey (draw_survey)", lambda im, d, x, b: dg.draw_survey(d, x, b - 220, 1.2, ticks=3)),
              ("home (draw_doghouse_home)", lambda im, d, x, b: dg.draw_doghouse_home(d, x, b - 20, 1.3))]
    S_["dog"] = ("Dogs (cast_dog.draw_dog: giant / small / mixed)", cells)
    import cast_roman as ro
    S_["roman"] = ("Roman + Hubble (cast_roman)", [
        ("Roman, cover open", lambda im, d, x, b: ro.draw_roman(d, x, b - 260, 1.1)),
        ("Roman, cover shut, wow", lambda im, d, x, b: ro.draw_roman(d, x, b - 260, 1.1, cover=0.0, expr="wow")),
        ("Hubble", lambda im, d, x, b: ro.draw_hubble(d, x, b - 220, 0.9)),
        ("Orion nebula", lambda im, d, x, b: (im.paste((20, 20, 50), [0, 0, im.width, im.height]), ro.draw_nebula(im, x, b - 260, 200, "orion"))),
        ("Carina nebula", lambda im, d, x, b: (im.paste((20, 20, 50), [0, 0, im.width, im.height]), ro.draw_nebula(im, x, b - 260, 200, "carina"))),
        ("coronagraph", lambda im, d, x, b: (im.paste((20, 20, 50), [0, 0, im.width, im.height]), ro.draw_coronagraph(im, x, b - 260, 40, block=0.5)))])
    import cast_water as wa
    S_["water"] = ("Water story props (cast_water)", [
        ("droplet happy", lambda im, d, x, b: wa.draw_droplet(d, x, b, 1.5)),
        ("droplet cheering", lambda im, d, x, b: wa.draw_droplet(d, x, b, 1.5, arms=1.0, expr="joy")),
        ("tap (draw_tap)", lambda im, d, x, b: wa.draw_tap(d, x + 40, b - 300, 1.2)),
        ("toilet (draw_toilet)", lambda im, d, x, b: wa.draw_toilet(d, x, b, 1.3)),
        ("soap (draw_soap)", lambda im, d, x, b: wa.draw_soap(d, x, b - 100, 1.4, t=1.0)),
        ("globe (draw_globe)", lambda im, d, x, b: wa.draw_globe(d, x, b - 230, 180)),
        ("India outline", lambda im, d, x, b: wa.draw_india(d, x, b - 250, 320)),
        ("pie (draw_pie)", lambda im, d, x, b: wa.draw_pie(d, x, b - 230, 180, 0.65))])
    import cast_food as fo
    S_["food"] = ("Food bank props (cast_food)", [
        ("warehouse", lambda im, d, x, b: fo.draw_warehouse(d, x, b, 0.9, sign="FOOD BANK")),
        ("truck right", lambda im, d, x, b: fo.draw_truck(d, x - 40, b, 0.85, facing=1)),
        ("truck left", lambda im, d, x, b: fo.draw_truck(d, x + 40, b, 0.85, facing=-1)),
        ("crate", lambda im, d, x, b: fo.draw_crate(d, x, b, 1.6)),
        ("cans", lambda im, d, x, b: [fo.draw_can(d, x - 90 + i * 90, b, 1.2, fo.VEG[i]) for i in range(3)]),
        ("soup bowl", lambda im, d, x, b: fo.draw_bowl(d, x, b - 150, 1.6, t=1.0)),
        ("plate", lambda im, d, x, b: fo.draw_plate(d, x, b - 150, 2.0)),
        ("palm", lambda im, d, x, b: fo.draw_palm(d, x, b, 420))])
    import cast_tablet as ta
    S_["tablet"] = ("Clay tablet props (cast_tablet)", [
        ("tablet", lambda im, d, x, b: ta.draw_tablet(d, x, b - 250, 340, 440, rows=8)),
        ("tablet, broken", lambda im, d, x, b: ta.draw_tablet(d, x, b - 250, 340, 440, rows=8, holes=[(0.3, 0.4, 50)], missing=(3,))),
        ("shard", lambda im, d, x, b: ta.draw_shard(d, x, b - 200, 110, seed=3)),
        ("stylus hand", lambda im, d, x, b: ta.draw_stylus_hand(d, x - 120, b - 120, 1.6)),
        ("shelves", lambda im, d, x, b: ta.draw_museum_shelf(d, 30, CELL_W - 30, b, rows=1)),
        ("puzzle box", lambda im, d, x, b: ta.draw_puzzle_box(d, x - 40, b - 200, 1.0)),
        ("laptop", lambda im, d, x, b: ta.draw_laptop(d, x, b - 120, 0.9)),
        ("progress bar", lambda im, d, x, b: ta.draw_progress(d, 60, b - 200, CELL_W - 120, 80, 0.9, label="90%"))])
    import cast_wind as wi
    S_["wind"] = ("Wind + power props (cast_wind)", [
        ("onshore turbine", lambda im, d, x, b: wi.draw_turbine(d, x, b, 480)),
        ("offshore turbine", lambda im, d, x, b: wi.draw_turbine(d, x, b, 480, offshore=True, phase=0.2)),
        ("power plant", lambda im, d, x, b: wi.draw_plant(d, x, b, 1.0, t=1.0)),
        ("Germany outline", lambda im, d, x, b: wi.draw_germany(d, im, x, b - 260, 300, fill_frac=0.586))])
    # ---------------- earlier casts (ep004-ep031)
    import toon2 as t2
    S_["toon2"] = ("toon2 cast (ep011-ep017)", [
        ("bear cub", lambda im, d, x, b: t2.draw_bear(d, x, b, 1.3, 1)),
        ("bear cub left, bandaged", lambda im, d, x, b: t2.draw_bear(d, x, b, 1.3, -1, bandage=1.0)),
        ("sloth", lambda im, d, x, b: (t2.draw_rope(d, 40, b - 380, CELL_W - 40, b - 380, sag=10), t2.draw_sloth(d, x, b - 380, 1.2))),
        ("paper wasp", lambda im, d, x, b: t2.draw_wasp(d, x, b - 200, 1.3, 1)),
        ("walrus", lambda im, d, x, b: t2.draw_walrus(d, x, b, 1.1, 1)),
        ("woodhen", lambda im, d, x, b: t2.draw_woodhen(d, x, b, 1.4, 1)),
        ("bacterium", lambda im, d, x, b: t2.draw_bacterium(d, x, b - 200, 2.0)),
        ("market hall", lambda im, d, x, b: t2.draw_market_hall(d, x, b, 0.45))])
    import cast_cars as ca
    S_["cars"] = ("cast_cars (ep020)", [
        ("EV car", lambda im, d, x, b: ca.draw_car(d, x, b, 1.0)),
        ("petrol car", lambda im, d, x, b: ca.draw_car(d, x, b, 1.0, col=ca.PETROL_COL, facing=-1, kind="petrol")),
        ("charger", lambda im, d, x, b: ca.draw_charger(d, x, b, 1.2)),
        ("petrol pump", lambda im, d, x, b: ca.draw_pump(d, x, b, 1.2))])
    import cast_cave as cv
    S_["cave"] = ("cast_cave (ep023)", [
        ("ivory figurine", lambda im, d, x, b: cv.draw_figurine(d, x, b - 200, 2.0)),
        ("ptarmigan", lambda im, d, x, b: cv.draw_ptarmigan(d, x, b, 1.3, 1)),
        ("mammoth", lambda im, d, x, b: cv.draw_mammoth(d, x, b, 0.9, 1)),
        ("archaeologist", lambda im, d, x, b: cv.draw_archaeologist(d, x, b, 1.6)),
        ("balance", lambda im, d, x, b: cv.draw_balance(d, x, b, 1.2))])
    import cast_clinic as cl
    S_["clinic"] = ("cast_clinic (ep028)", [
        ("doctor", lambda im, d, x, b: cl.draw_doctor(d, x, b, 1.6, 1)),
        ("doctor left", lambda im, d, x, b: cl.draw_doctor(d, x, b, 1.6, -1)),
        ("seated patient", lambda im, d, x, b: cl.draw_seated(d, x, b, 1.5, 1)),
        ("ultrasound", lambda im, d, x, b: cl.draw_ultrasound(d, x, b, 1.0))])
    import cast_deer as de
    S_["deer"] = ("cast_deer (ep027)", [
        ("doe right", lambda im, d, x, b: de.draw_deer(im, x, b, 1.0, 1)),
        ("doe left, UV glow", lambda im, d, x, b: de.draw_deer(im, x, b, 1.0, -1, glow=1.0)),
        ("scientist + UV lamp", lambda im, d, x, b: de.draw_scientist(im, x, b, 1.5, 1, beam=False))])
    import cast_elephant as el
    S_["elephant"] = ("cast_elephant (ep030)", [
        ("adult right", lambda im, d, x, b: el.draw_elephant(d, x, b, 0.9, 1)),
        ("adult left, trunk up", lambda im, d, x, b: el.draw_elephant(d, x, b, 0.9, -1, trunk_up=1.0)),
        ("calf", lambda im, d, x, b: el.draw_elephant(d, x, b, 0.8, 1, calf=True)),
        ("ranger", lambda im, d, x, b: el.draw_ranger(d, x, b, 1.6)),
        ("drone", lambda im, d, x, b: el.draw_drone(d, x, b - 250, 1.2))])
    import cast_health as he
    S_["health"] = ("cast_health (ep022)", [
        ("token person", lambda im, d, x, b: he.draw_token(d, x, b - 200, 2.5)),
        ("germ", lambda im, d, x, b: he.draw_germ(d, x, b - 200, 2.0)),
        ("eye icon", lambda im, d, x, b: he.draw_eye_icon(d, x, b - 220, 140)),
        ("hand", lambda im, d, x, b: he.draw_hand(d, x + 100, b - 220, 1.2))])
    import cast_kiwi as ki
    S_["kiwi"] = ("cast_kiwi (ep021)", [
        ("kiwi right", lambda im, d, x, b: ki.draw_kiwi(d, x, b, 1.4, 1)),
        ("kiwi left", lambda im, d, x, b: ki.draw_kiwi(d, x, b, 1.4, -1)),
        ("chick", lambda im, d, x, b: ki.draw_kiwi(d, x, b, 1.4, 1, chick=True)),
        ("stoat", lambda im, d, x, b: ki.draw_stoat(d, x, b, 1.2, 1)),
        ("trap box", lambda im, d, x, b: ki.draw_trap_box(d, x, b, 1.4))])
    import cast_manta as ma
    S_["manta"] = ("cast_manta (ep018)", [
        ("manta", lambda im, d, x, b: ma.draw_manta(d, x, b - 220, 0.9)),
        ("baby manta", lambda im, d, x, b: ma.draw_manta(d, x, b - 220, 0.9, baby=True)),
        ("snorkeler", lambda im, d, x, b: ma.draw_snorkeler(d, x, b - 220, 1.2)),
        ("speedboat", lambda im, d, x, b: ma.draw_speedboat(d, x, b - 150, 1.0))])
    import cast_mercury as me
    S_["mercury"] = ("cast_mercury (ep026)", [
        ("MPO", lambda im, d, x, b: me.draw_mpo(d, x, b - 230, 1.0)),
        ("Mio", lambda im, d, x, b: me.draw_mio(d, x, b - 230, 1.0)),
        ("Sun", lambda im, d, x, b: me.draw_sun(d, x, b - 230, 150))])
    import cast_outback as ou
    S_["outback"] = ("cast_outback (ep024)", [
        ("dingo", lambda im, d, x, b: ou.draw_dingo(d, x, b, 1.2, 1)),
        ("bilby", lambda im, d, x, b: ou.draw_bilby(d, x, b, 1.4, 1)),
        ("numbat", lambda im, d, x, b: ou.draw_numbat(d, x, b, 1.4, 1)),
        ("windmill", lambda im, d, x, b: ou.draw_windmill(d, x, b, 1.0)),
        ("gift", lambda im, d, x, b: ou.draw_gift(d, x, b - 60, 1.4))])
    import cast_snake as sn
    S_["snake"] = ("cast_snake (ep029)", [
        ("garter snake", lambda im, d, x, b: sn.draw_snake(d, sn.slither_path(x - 220, b - 120, L=440), 1.0)),
        ("student + lens", lambda im, d, x, b: sn.draw_student(d, x, b, 1.6)),
        ("specimen jar", lambda im, d, x, b: sn.draw_jar(d, x, b - 100, 1.0))])
    import cast_solar as so
    S_["solar"] = ("cast_solar (ep031, ep038)", [
        ("panel character", lambda im, d, x, b: so.draw_panel(d, x, b, 1.2)),
        ("panel in hard hat", lambda im, d, x, b: so.draw_panel(d, x, b, 1.2, hat=1.0)),
        ("sun", lambda im, d, x, b: so.draw_sun(d, x, b - 230, 140)),
        ("house with panels", lambda im, d, x, b: so.draw_house(d, x, b, 1.3))])
    import cast_space as sp
    S_["space"] = ("cast_space (ep019)", [
        ("starcraft", lambda im, d, x, b: sp.draw_starcraft(d, x, b - 150, 0.7)),
        ("phone", lambda im, d, x, b: sp.draw_phone(d, x, b - 220, 1.2))])
    import cast_whale as wh
    S_["whale"] = ("cast_whale (ep025)", [
        ("sei whale", lambda im, d, x, b: wh.draw_whale(d, x, b - 200, 0.55, 1)),
        ("calf", lambda im, d, x, b: wh.draw_whale(d, x, b - 200, 0.55, -1, calf=True)),
        ("research boat", lambda im, d, x, b: wh.draw_research_boat(d, x, b - 100, 0.9)),
        ("cargo ship", lambda im, d, x, b: wh.draw_cargo_ship(d, x, b - 100, 0.6))])
    S_["toon"] = ("toon.py classics (ep001-ep010)", [
        ("coyote", lambda im, d, x, b: draw_animal(d, x, b, "coyote", scale=1.3)),
        ("fox", lambda im, d, x, b: draw_animal(d, x, b, "fox", scale=1.3)),
        ("rhino calf", lambda im, d, x, b: draw_rhino(d, x, b, 0.9, baby=True)),
        ("turtle", lambda im, d, x, b: draw_turtle(d, x, b - 100, 1.5)),
        ("howler monkey", lambda im, d, x, b: draw_monkey(d, x, b, 1.2)),
        ("person", lambda im, d, x, b: draw_person(d, x, b, 1.8)),
        ("oyster", lambda im, d, x, b: draw_oyster(d, x, b - 150, 1.5, open_=0.5))])
    return S_


def mascot():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import mascot as M
    p = os.path.join(OUT, "mascot.png")
    os.makedirs(OUT, exist_ok=True)
    M.model_sheet(p)
    print(p)


if __name__ == "__main__":
    want = sys.argv[1:]
    if not want or "mascot" in want:
        mascot()
    for k, (title, cells) in SHEETS().items():
        if want and k not in want:
            continue
        sheet(k, title, cells)
