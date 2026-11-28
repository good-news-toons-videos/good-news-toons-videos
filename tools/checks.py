"""Motion check (code-animation-craft §10): pull a flipbook grid of every 2nd frame from action shots of a draft.

usage: python3 tools/checks.py grid videos/good_news_toons_ep011_x.mp4 out/ep011 12.0 16.5 30.2 ...
  -> out/ep011/grid_<t>.png : 24 frames (every 2nd frame from t) tiled 6x4 at 240 px wide, to read like a flipbook
       python3 tools/checks.py jank videos/good_news_toons_ep011_x.mp4 out/ep011
  -> prints the biggest frame-to-frame jumps that are not at a scene boundary (reads out/<ep>/timing.json)
"""
import json, subprocess, sys, os
import numpy as np


def grid(video, outdir, times):
    for t in map(float, times):
        n0 = int(round(t * 30))
        out = f"{outdir}/grid_{t:05.1f}.png"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf",
                        f"select='between(n,{n0},{n0 + 47})*not(mod(n-{n0},2))',scale=240:-1,tile=6x4",
                        "-frames:v", "1", "-fps_mode", "vfr", out], check=True)
        print(out)


def jank(video, outdir):
    W, H = 135, 240
    tim = json.load(open(f"{outdir}/timing.json"))
    starts = [s - 0.07 for s in tim["starts"][1:]] + [tim["total"]]
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", video, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
    m = np.ones((H, W), bool); m[170:198, :] = False
    d = np.array([np.abs(a[i] - a[i - 1])[m].mean() for i in range(1, len(a))])
    rows = []
    for i, v in enumerate(d):
        t = (i + 1) / 30
        if any(-0.05 <= t - s < 0.4 for s in starts): continue
        rows.append((round(float(v), 1), round(t, 2)))
    rows.sort(reverse=True)
    still = sum(1 for v in d if v < 0.05)
    print("median", round(float(np.median(d)), 2), "| frames with ~no motion:", still, "| biggest non-cut jumps:", rows[:8])


if __name__ == "__main__":
    if sys.argv[1] == "grid":
        grid(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        jank(sys.argv[2], sys.argv[3])
