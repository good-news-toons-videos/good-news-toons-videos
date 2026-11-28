"""List stretches where the picture barely changes (motion check: nothing static for more than ~1-3 s).
usage: python3 tools/still_runs.py videos/<file>.mp4 [min_seconds]"""
import subprocess, sys, numpy as np
W, H = 135, 240
v = sys.argv[1]; mn = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", v, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
m = np.ones((H, W), bool); m[170:198, :] = False          # ignore the caption band
d = np.array([np.abs(a[i] - a[i - 1])[m].mean() for i in range(1, len(a))])
runs, s = [], None
for i, x in enumerate(list(d) + [1.0]):
    if x < 0.05:
        s = i if s is None else s
    else:
        if s is not None and (i - s) / 30 >= mn: runs.append((round(s / 30, 2), round(i / 30, 2)))
        s = None
print(runs)
