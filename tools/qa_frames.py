"""QUALITY REVIEW frame pull (owner rule, Dec 16 2026). Run on every FINAL muxed MP4 before it ships.

usage: python3 tools/qa_frames.py videos/good_news_toons_ep032_x.mp4 out/ep032 [ep module for mascot events]
writes out/<ep>/qa/
  overview_N.jpg   the whole episode at 2 fps, 6x4 tiles per sheet (each tile stamped with its time)
  events_N.jpg     every-frame strips (-4..+7 frames) around each event: scene cuts, in-scene beat cuts (found as
                   frame-difference spikes), mascot hop-ins/hop-outs and pose swaps, the loop seam (last frames + frame 0)
  report.txt       ffprobe audio/video durations, blackdetect, freezedetect, biggest non-cut frame jumps
Then OPEN AND VIEW every image, list the problems (see tools/QA.md), fix the code, re-render, run this again.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FPS = 30
TW, TH = 180, 320


def frames_at(video, idxs):
    """decode selected frame indices (sorted unique) -> {idx: PIL image at TWxTH}."""
    want = sorted(set(i for i in idxs if i >= 0))
    out = {}
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, TH, TW, 3)
    for i in want:
        if i < len(arr):
            out[i] = Image.fromarray(arr[i])
    return out, arr


def stamp(im, text):
    im = im.copy(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, TW, 18], fill=(0, 0, 0))
    d.text((3, 3), text, fill=(255, 255, 0))
    return im


def sheet(tiles, cols, path):
    rows = (len(tiles) + cols - 1) // cols
    out = Image.new("RGB", (cols * TW, rows * TH), "white")
    for k, im in enumerate(tiles):
        out.paste(im, ((k % cols) * TW, (k // cols) * TH))
    out.save(path, quality=82)
    return path


def probe(video):
    def dur(stream):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", "stream=duration", "-of", "csv=p=0", video],
                           capture_output=True, text=True).stdout.strip()
        return float(r) if r else None
    return dur("v:0"), dur("a:0")


def detect(video):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", video, "-vf", "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=0.002:d=0.6",
                        "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    return [l.split("] ", 1)[-1] for l in r.splitlines() if "black_" in l or "freeze_" in l]


def main(video, outdir, ep_mod=None):
    qa = os.path.join(outdir, "qa"); os.makedirs(qa, exist_ok=True)
    for f in os.listdir(qa):
        os.remove(os.path.join(qa, f))
    _, arr = frames_at(video, [])
    n = len(arr)
    g = arr.mean(axis=3).astype(np.int16)
    diff = np.array([0.0] + [np.abs(g[i] - g[i - 1]).mean() for i in range(1, n)])
    # events: scene starts from timing.json (+ promo card), diff spikes, mascot changes
    ev = {}
    tim = json.load(open(os.path.join(outdir, "timing.json")))
    for s in tim["starts"][1:]:
        ev[int(round((s - 0.07) * FPS))] = "cut"
    ev[int(round(tim["total"] * FPS))] = "card/end"
    med = float(np.median(diff))
    for i in np.argsort(-diff)[:60]:
        if diff[i] > max(4 * med, 2.0) and not any(abs(i - k) <= 10 for k in ev):
            ev[int(i)] = f"spike {diff[i]:.1f}"
    if ep_mod:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        mod = __import__(ep_mod)
        import mascot as M
        total = n / FPS
        tr = mod.MASCOT(tim["starts"], total) if callable(getattr(mod, "MASCOT", None)) else []
        for app in tr:
            if app.get("enter"):
                ev.setdefault(int(app["t0"] * FPS) + 8, "mascot in")
            if app.get("exit"):
                ev.setdefault(int((app["t1"] - M.ENTER) * FPS) + 8, "mascot out")
            for e in M._events(app)[1:]:
                ev.setdefault(int(e[0] * FPS), f"mascot {e[1]}/{e[2]}")
    ev[n - 6] = "loop seam"
    # overview at 2 fps
    over = [stamp(Image.fromarray(arr[i]), f"{i / FPS:.1f}s") for i in range(0, n, FPS // 2)]
    paths = []
    for k in range(0, len(over), 24):
        paths.append(sheet(over[k:k + 24], 6, f"{qa}/overview_{k // 24}.jpg"))
    # every-frame event strips, 12 frames each, 4 strips per sheet
    strips = []
    for i0 in sorted(ev):
        row = []
        for j in range(i0 - 4, i0 + 8):
            jj = j % n if ev[i0] == "loop seam" else min(max(j, 0), n - 1)
            row.append(stamp(Image.fromarray(arr[jj]), f"{jj / FPS:.2f} {ev[i0][:12]}"))
        strips.append(row)
    for k in range(0, len(strips), 4):
        tiles = [im for row in strips[k:k + 4] for im in row]
        paths.append(sheet(tiles, 12, f"{qa}/events_{k // 4}.jpg"))
    vd, ad = probe(video)
    rows = sorted(((round(float(diff[i]), 1), round(i / FPS, 2)) for i in range(n) if not any(-3 <= i - k <= 12 for k in ev)), reverse=True)
    rep = [f"video {vd:.3f}s  audio {ad:.3f}s  diff {abs(vd - ad):.3f}s  frames {n}  ({'OK' if abs(vd - ad) < 0.1 and vd > 61 else 'CHECK'})",
           f"median frame diff {med:.2f}; frames with ~no motion: {int((diff < 0.05).sum())}",
           "biggest frame jumps away from known events: " + str(rows[:10]),
           "events: " + ", ".join(f"{i / FPS:.2f}s {e}" for i, e in sorted(ev.items())),
           "black/freeze detect:"] + (detect(video) or ["  none"])
    open(f"{qa}/report.txt", "w").write("\n".join(rep) + "\n")
    print("\n".join(rep))
    print("\n".join(paths))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
