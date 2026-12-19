"""Build the padded narration track from a vidIQ voiceover result (ep011+).

usage: python3 tools/vo.py ep011
  reads  out/ep011/vo_result.json   (the vidiq_voiceover_generate `result`, with per-line audioUrl)
  writes out/ep011/vo.wav           48 kHz mono: lines trimmed of edge silence, PAUSE s between lines, END s at the end
         out/ep011/timing.json      {"starts": [...], "durs": [...], "total": ..., "speech": ...}
"""
import json, os, subprocess, sys
import numpy as np

PAUSE, END, SR = float(os.environ.get("VO_PAUSE", 0.55)), 0.6, 48000
TEMPO = float(os.environ.get("VO_TEMPO", 1.0))   # >1 speeds speech up slightly (pitch kept) when a read runs long; keep <= 1.05
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path] + (["-af", f"atempo={TEMPO}"] if TEMPO != 1.0 else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def trim(x, thr_db=-45, keep=0.06):
    a = np.abs(x)
    win = int(SR * 0.01)
    env = np.convolve(a, np.ones(win) / win, mode="same")
    on = np.where(env > 10 ** (thr_db / 20))[0]
    if len(on) == 0: return x
    i0 = max(0, on[0] - int(keep * SR)); i1 = min(len(x), on[-1] + int(keep * SR))
    return x[i0:i1]


def main(ep):
    out = os.path.join(REPO, "out", ep)
    res = json.load(open(f"{out}/vo_result.json"))
    lines = sorted(res["lines"], key=lambda l: l["index"])
    parts, starts, durs, t = [], [], [], 0.0
    for i, l in enumerate(lines):
        mp3 = f"{out}/line{i}.mp3"
        if not os.path.exists(mp3):
            subprocess.run(["curl", "-sS", "-o", mp3, l["audioUrl"]], check=True)
        x = trim(load(mp3))
        starts.append(round(t, 4)); durs.append(round(len(x) / SR, 4))
        parts.append(x); t += len(x) / SR
        gap = PAUSE if i < len(lines) - 1 else END
        parts.append(np.zeros(int(gap * SR), np.float32)); t += gap
    y = np.concatenate(parts)
    import wave
    with wave.open(f"{out}/vo.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    tim = dict(starts=starts, durs=durs, total=round(len(y) / SR, 4), speech=round(sum(durs), 3))
    json.dump(tim, open(f"{out}/timing.json", "w"), indent=1)
    print(json.dumps(tim))


if __name__ == "__main__":
    main(sys.argv[1])
