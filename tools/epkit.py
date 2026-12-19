"""Tiny episode runner shared by ep004+ : scenes are functions scene(t, lt) -> RGBA canvas.

Usage from an episode file:
    run("ep004", "sea_turtles_california", LINES, STARTS, DURS, TOTAL, SCENES, audio_path)
CLI:  python3 epNNN.py stills 1.0 5.2 ...   -> out/epNNN/still_*.jpg
      python3 epNNN.py scene 0 1 2          -> out/epNNN/sceneN.mp4
      python3 epNNN.py all                  -> renders every scene (2 workers), concats, muxes into videos/
"""
import sys, os, subprocess, multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
from toon import *

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_CTX = {}


XFADE = 0.3      # seconds of crossfade into each scene
PUSH = 0.035     # slow camera push-in per scene (3.5%), anchored on the caption line


def _bounds(i):
    c = _CTX
    a = c["starts"][i]
    b = c["starts"][i + 1] if i + 1 < len(c["starts"]) else c["total"]
    return a, b


def _shot(i, t):
    """render scene i at time t (2x canvas), then apply the camera push and downsample to 1x (captions are added later)"""
    c = _CTX
    a, b = _bounds(i)
    img = c["scenes"][i](t, t - a)
    z = 1 + PUSH * ease_in_out((t - a) / max(0.01, b - a))
    ax, ay = S(CAPTION_X), S(CAPTION_Y)
    box = (ax - ax / z, ay - ay / z, ax + (SW - ax) / z, ay + (SH - ay) / z)
    return img.convert("RGB").resize((W, H), Image.LANCZOS, box=box)


def _frame(t):
    c = _CTX
    i = 0
    while i + 1 < len(c["starts"]) and t >= c["starts"][i + 1]:
        i += 1
    cur = _shot(i, t)
    lt = t - c["starts"][i]
    if i > 0 and lt < XFADE:
        prev = _shot(i - 1, t)
        cur = Image.blend(prev, cur, ease_in_out(lt / XFADE))
    draw_caption_1x(cur, c["chunks"], t)
    return cur


def _render_scene(i):
    c = _CTX
    a = c["starts"][i]
    b = c["starts"][i + 1] if i + 1 < len(c["starts"]) else c["total"]
    f0, f1 = int(round(a * FPS)), int(round(b * FPS))
    out = f"{c['out']}/scene{i}.mp4"; tmp = out + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for k in range(f0, f1):
        p.stdin.write(_frame(k / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return out


def run(ep, slug, lines, starts, durs, total, scenes, audio):
    set_safe_captions()
    assert len(lines) == len(starts) == len(durs) == len(scenes)
    out = os.path.join(REPO, "out", ep)
    os.makedirs(out, exist_ok=True)
    _CTX.update(starts=starts, total=total, scenes=scenes, chunks=caption_chunks(lines, starts, durs), out=out)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "stills":
        for t in map(float, sys.argv[2:]):
            _frame(t).save(f"{out}/still_{t:05.2f}.jpg", quality=85)
    elif cmd == "scene":
        for i in map(int, sys.argv[2:]):
            _render_scene(i)
    elif cmd in ("all", "join"):
        idx = list(range(len(scenes)))
        if cmd == "all":
            with ProcessPoolExecutor(2, mp_context=mp.get_context('fork')) as ex:
                files = list(ex.map(_render_scene, idx))
        else:
            files = [f"{out}/scene{i}.mp4" for i in idx]
        with open(f"{out}/list.txt", "w") as fh:
            for fpath in files:
                fh.write(f"file '{fpath}'\n")
        silent = f"{out}/silent.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", silent], check=True)
        final = os.path.join(REPO, "videos", f"good_news_toons_{ep}_{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-af", "apad,loudnorm=I=-14:TP=-1.5", "-shortest", "-movflags", "+faststart", final], check=True)
        print(final)


# =====================================================================================
# run2 (ep011+): camera/HUD shots (craft.py), cuts landing ~2 frames before their line,
# keyword-highlighted 3-word captions, optional promo end card, loop blend back to frame 0,
# light music + soft SFX mix (audio.py), and check commands (sheet / grid / levels).
# =====================================================================================
import json as _json
import craft as _craft
import toon as _toon

LEAD = 0.07          # cuts land ~2 frames before the word
LOOP_BLEND = 0.35    # last 0.35 s eases toward frame 0 so the replay is seamless
CARD = 2.6           # promo end-card length (s)


def _finish(img, push_u=0.0):
    """apply this shot's camera (+ shake + slow push) in the downsample, then draw its HUD at 1x."""
    cam, huds, (sx, sy) = _craft.take()
    if getattr(img, "_final", False):
        return img
    push = 1 + 0.025 * ease_in_out(push_u)
    if cam is None:
        cx, cy, z = CAPTION_X, 960, 1.0
    else:
        cx, cy, z = cam
    z *= push
    bw, bh = SW / z, SH / z
    x0 = min(max(S(cx + sx) - bw / 2, 0), SW - bw); y0 = min(max(S(cy + sy) - bh / 2, 0), SH - bh)
    out = img.convert("RGB").resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))
    if huds:
        out = out.convert("RGBA")
        _toon.SS = 1
        try:
            for fn in huds:
                fn(out)
        finally:
            _toon.SS = 2
        out = out.convert("RGB")
    return out


def _sub(fn, t, lt):
    """render one sub-shot completely (camera + HUD) -> final 1x frame; used by craft.beats for in-scene crossfades."""
    _craft.take()
    return _finish(fn(t, lt))


_craft.SUBRENDER = _sub


def _shot2(i, t):
    c = _CTX
    a, b = c["bounds"][i]
    _craft.take()
    img = c["scenes"][i](t, t - a)
    return _finish(img, (t - a) / max(0.01, b - a))


def _frame2(t, loop=True, mascot=True):
    c = _CTX
    bnd = c["bounds"]
    i = 0
    while i + 1 < len(bnd) and t >= bnd[i + 1][0]:
        i += 1
    cur = _shot2(i, t)
    lt = t - bnd[i][0]
    if i > 0 and lt < XFADE:
        prev = _shot2(i - 1, t)
        cur = Image.blend(prev, cur, ease_in_out(lt / XFADE))
    if loop and t > c["total"] - LOOP_BLEND:
        f0 = _CTX.get("_f0")
        if f0 is None:
            f0 = _CTX["_f0"] = _frame2(0.0, loop=False, mascot=False)
        # QA Dec 19 2026: reach 100% frame 0 ON the last frame (it stopped at ~90%, leaving a ghost that popped at the seam)
        last = (round(c["total"] * FPS) - 1) / FPS
        cur = Image.blend(cur, f0, ease_in_out((t - (c["total"] - LOOP_BLEND)) / max(0.05, last - (c["total"] - LOOP_BLEND))))
    if mascot and c.get("mascot"):
        # drawn after crossfades and the loop blend (never ghosts), before captions (never covers them)
        import mascot as _mascot
        _mascot.draw(cur, c["mascot"], t, c["total"])
    if c["captions"] and mascot:
        draw_caption_1x(cur, c["chunks"], t)
    return cur


def _render_scene2(i):
    c = _CTX
    a, b = c["bounds"][i]
    f0, f1 = int(round(a * FPS)), int(round(b * FPS))
    out = f"{c['out']}/scene{i}.mp4"; tmp = out + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for k in range(f0, f1):
        p.stdin.write(_frame2(k / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    return out


def sfx_events(starts, extra=(), card_at=None):
    """whoosh on each scene change (just before its line) + the episode's own pops/boings/sparkles."""
    ev = [(max(0.0, s - LEAD - 0.12), "whoosh") for s in starts[1:]]
    ev += list(extra)
    if card_at is not None:
        ev.append((card_at + 0.25, "chime"))
    return ev


def run2(ep, slug, lines, scenes, sfx=(), promo_card=None, seed=0, mascot=None):
    """scenes: one function per line (+ one extra for the promo card when promo_card is given).
    Timing comes from out/<ep>/timing.json written by tools/vo.py."""
    _toon.CAPTION_HL = True
    set_safe_captions()
    out = os.path.join(REPO, "out", ep)
    os.makedirs(out, exist_ok=True)
    tim = _json.load(open(f"{out}/timing.json"))
    starts, durs, total = tim["starts"], tim["durs"], tim["total"]
    assert len(lines) == len(starts) == len(durs)
    sc = list(scenes)
    marks = [0.0] + [max(0.0, s - LEAD) for s in starts[1:]]
    if promo_card:
        marks.append(total)
        total = round(total + CARD, 3)
        sc.append(promo_card)
    assert len(sc) == len(marks), (len(sc), len(marks))
    bounds = [(marks[k], marks[k + 1] if k + 1 < len(marks) else total) for k in range(len(marks))]
    if callable(mascot):        # mascot(starts, total) -> track, so tracks can be written against the line timings
        mascot = mascot(starts, total)
    _CTX.update(starts=starts, total=total, scenes=sc, bounds=bounds, captions=True, mascot=mascot,
                chunks=caption_chunks(lines, starts, durs, max_words=3), out=out)
    _CTX.pop("_f0", None)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    events = sfx_events(starts, sfx, card_at=bounds[-1][0] if promo_card else None)
    if cmd == "stills":
        for t in map(float, sys.argv[2:]):
            _frame2(t).save(f"{out}/still_{t:05.2f}.jpg", quality=85)
    elif cmd == "sheet":      # one key-frame still per shot (beat) -> storyboard contact sheet
        times = [float(x) for x in sys.argv[2:]] or [round((a + b) / 2, 2) for a, b in bounds]
        _sheet(out, times)
    elif cmd == "scene":
        for i in map(int, sys.argv[2:]):
            _render_scene2(i)
    elif cmd in ("all", "join", "mix"):
        idx = list(range(len(sc)))
        if cmd == "all":
            with ProcessPoolExecutor(2, mp_context=mp.get_context('fork')) as ex:
                files = list(ex.map(_render_scene2, idx))
        else:
            files = [f"{out}/scene{i}.mp4" for i in idx]
        silent = f"{out}/silent.mp4"
        if cmd != "mix":
            with open(f"{out}/list.txt", "w") as fh:
                for fpath in files:
                    fh.write(f"file '{fpath}'\n")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", silent], check=True)
        import audio as _audio
        rep = _audio.mix(f"{out}/vo.wav", total, events, f"{out}/mix.wav", seed=seed, stems_dir=f"{out}/stems")
        _json.dump(dict(rep, events_list=_audio.thin(events)), open(f"{out}/levels.json", "w"), indent=1)
        print("levels", _json.dumps(rep))
        final = os.path.join(REPO, "videos", f"good_news_toons_{ep}_{slug}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", f"{out}/mix.wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final], check=True)
        print(final)
    elif cmd == "info":
        print(_json.dumps(dict(total=total, bounds=bounds, events=events)))


def _sheet(out, times):
    from PIL import ImageDraw as _D
    tw, th = 270, 480
    cols = 6
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 30)), "white")
    d = _D.Draw(sheet)
    for k, t in enumerate(times):
        im = _frame2(t)
        sheet.paste(im.resize((tw, th)), ((k % cols) * tw, (k // cols) * (th + 30)))
        d.text(((k % cols) * tw + 6, (k // cols) * (th + 30) + th + 6), f"#{k} t={t:.2f}", fill=(0, 0, 0))
    sheet.save(f"{out}/sheet.jpg", quality=85)
    print(f"{out}/sheet.jpg")
