"""Original, code-synthesized sound for Good News Toons (owner-approved light music + soft SFX, Nov 24 2026).

Nothing here is sampled: every note and effect is generated with numpy, so it is ours to use.
Series sound palette (keep it consistent across episodes):
  music  : warm marimba-style plucks playing a I-V-vi-IV arpeggio at ~104 BPM, a soft sine pad, a round
           low bass, a very quiet shaker; fades in 0.5 s and out at the end so the loop stays smooth.
  sfx    : pop (sticker reveal), whoosh (scene change), boing (humor gag), sparkle (big reveal),
           tick (counter), chime (end card).
Levels (checked by measurement, see `levels()`): music ~20 dB under the voice before ducking and ~5 dB
more under speech; each effect ~15 dB under the voice; at most one effect every ~3 s.

usage (from epkit): mix(vo_wav, total, events, out_wav, seed) -> dict of measured levels
"""
import json, math, os, subprocess, wave
import numpy as np

SR = 48000
MUSIC_DB = -15.0     # music bed RMS vs voice speaking RMS (measures ~-20 LU vs the voice after K-weighting), before ducking
DUCK_DB = -5.0       # extra reduction while the voice is speaking
SFX_DB = -15.0       # each effect's RMS vs the voice's speaking RMS
MIN_GAP = 2.6        # seconds between effects (sparse)


def _t(n): return np.arange(n) / SR


def env_adsr(n, a=0.005, d=0.3, s=0.0, r=0.05):
    t = _t(n)
    e = np.minimum(1, t / max(a, 1e-4)) * (s + (1 - s) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4)))
    rl = int(r * SR)
    if rl and n > rl: e[-rl:] *= np.linspace(1, 0, rl)
    return e


def midi_hz(m): return 440.0 * 2 ** ((m - 69) / 12)


def marimba(freq, dur=0.6, vel=1.0):
    n = int(dur * SR); t = _t(n)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.32)
    x += 0.35 * np.sin(2 * np.pi * freq * 4.0 * t) * np.exp(-t / 0.05)      # woody strike partial
    x += 0.12 * np.sin(2 * np.pi * freq * 10.0 * t) * np.exp(-t / 0.012)
    x *= np.minimum(1, t / 0.002)
    return vel * x


def pad(freqs, dur):
    n = int(dur * SR); t = _t(n)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.6, 0.6):
            x += np.sin(2 * np.pi * (f + det) * t + det)
    a = int(0.35 * SR); r = int(0.4 * SR)
    e = np.ones(n); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r)
    return x * e / (2 * len(freqs))


def bass(freq, dur):
    n = int(dur * SR); t = _t(n)
    return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(4 * np.pi * freq * t)) * np.exp(-t / 0.45) * np.minimum(1, t / 0.01)


def lowpass(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x); acc = 0.0
    # one-pole filter, vectorised by chunks via scipy if present
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except Exception:
        for i, v in enumerate(x):
            acc = (1 - a) * v + a * acc; y[i] = acc
        return y


def music_bed(dur, seed=0, bpm=104):
    """gentle, upbeat original loop. Key/voicing vary a little by seed but the palette stays the same."""
    rng = np.random.default_rng(seed)
    root = [60, 62, 65, 67, 57][seed % 5]              # C, D, F, G, A
    prog = [(0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12)]   # I V vi IV
    beat = 60 / bpm; bar = 4 * beat
    n = int((dur + 1) * SR)
    out = np.zeros(n)
    patt = [0, 1, 2, 1, 0, 2, 1, 2] if seed % 2 else [0, 2, 1, 2, 0, 1, 2, 1]
    nb = int(dur / bar) + 2
    for b in range(nb):
        ch = prog[b % 4]
        t0 = b * bar
        i0 = int(t0 * SR)
        if i0 >= n: break
        p = pad([midi_hz(root - 12 + c) for c in ch], bar + 0.4) * 0.22
        out[i0:i0 + len(p)] += p[:max(0, n - i0)]
        for k in (0, 2):
            bs = bass(midi_hz(root - 24 + ch[0]), beat * 1.8) * 0.35
            j = int((t0 + k * beat) * SR); out[j:j + len(bs)] += bs[:max(0, n - j)]
        for e8 in range(8):
            note = root + ch[patt[e8]] + (12 if (e8 == 7 and b % 2) else 0)
            vel = (0.55 if e8 % 2 else 0.8) * (0.9 + 0.2 * rng.random())
            m = marimba(midi_hz(note), 0.7, vel) * 0.32
            j = int((t0 + e8 * beat / 2) * SR); out[j:j + len(m)] += m[:max(0, n - j)]
        for e8 in range(1, 8, 2):   # quiet shaker on the off-beats
            sh = rng.standard_normal(int(0.05 * SR)) * np.exp(-_t(int(0.05 * SR)) / 0.012) * 0.025
            j = int((t0 + e8 * beat / 2) * SR); out[j:j + len(sh)] += sh[:max(0, n - j)]
    out = out[:int(dur * SR)]
    out = lowpass(out, 6000)
    fi = int(0.5 * SR); fo = int(0.9 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out


# ---------------- effects ----------------
def sfx_pop():
    n = int(0.12 * SR); t = _t(n)
    f = 900 * np.exp(-t / 0.03) + 380
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.035) * np.minimum(1, t / 0.001)


def sfx_whoosh(dur=0.42, seed=1):
    rng = np.random.default_rng(seed)
    n = int(dur * SR); t = _t(n)
    x = rng.standard_normal(n)
    x = lowpass(x, 2500) - lowpass(x, 300)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return x * e


def sfx_boing():
    n = int(0.45 * SR); t = _t(n)
    f = 220 + 160 * np.exp(-t / 0.08) + 25 * np.sin(2 * np.pi * 14 * t) * np.exp(-t / 0.2)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16) * np.minimum(1, t / 0.003)


def sfx_sparkle(seed=2):
    rng = np.random.default_rng(seed)
    n = int(0.7 * SR); x = np.zeros(n)
    for k, m in enumerate([84, 88, 91, 96]):
        j = int(k * 0.07 * SR)
        nn = n - j; t = _t(nn)
        x[j:] += np.sin(2 * np.pi * midi_hz(m) * t) * np.exp(-t / 0.18) * (0.8 + 0.2 * rng.random())
    return x


def sfx_tick():
    n = int(0.03 * SR); t = _t(n)
    return np.sin(2 * np.pi * 2200 * t) * np.exp(-t / 0.006)


def sfx_chime():
    n = int(1.2 * SR); t = _t(n)
    x = sum(np.sin(2 * np.pi * midi_hz(m) * t) * np.exp(-t / 0.5) for m in (72, 76, 79))
    return x * np.minimum(1, t / 0.004)


SFX = dict(pop=sfx_pop, whoosh=sfx_whoosh, boing=sfx_boing, sparkle=sfx_sparkle, tick=sfx_tick, chime=sfx_chime)


# ---------------- io / measuring ----------------
def read_wav(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def write_wav(p, x):
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def lufs(p):
    """integrated loudness (EBU R128) of a file, via ffmpeg ebur128."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = r[r.rfind("Summary:"):]
    I = float(tail.split("I:")[1].split("LUFS")[0])
    try:
        tp = float(tail.split("Peak:")[1].split("dBFS")[0])
    except Exception:
        tp = None
    return I, tp


def rms_db(x):
    return 20 * math.log10(max(1e-9, float(np.sqrt(np.mean(x ** 2)))))


def voice_env(v, att=0.03, rel=0.3):
    a = np.abs(v)
    win = int(0.02 * SR)
    e = np.convolve(a, np.ones(win) / win, mode="same")
    e = (e > 10 ** (-40 / 20)).astype(np.float64)
    # smooth attack/release
    try:
        from scipy.ndimage import maximum_filter1d, uniform_filter1d
        e = maximum_filter1d(e, int(rel * SR))
        e = uniform_filter1d(e, int(att * 2 * SR))
    except Exception:
        pass
    return np.clip(e, 0, 1)


def thin(events, gap=MIN_GAP):
    """keep effects sparse: drop any effect closer than `gap` s to the previous kept one (whooshes yield to pops)."""
    out = []
    for t, k in sorted(events):
        if out and t - out[-1][0] < gap:
            if k != "whoosh" and out[-1][1] == "whoosh":
                out[-1] = (t, k)
            continue
        out.append((t, k))
    return out


def mix(vo_wav, total, events, out_wav, seed=0, stems_dir=None):
    v = read_wav(vo_wav)
    n = int(total * SR)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    env = voice_env(v)
    speak = v[env > 0.5]
    v_rms = rms_db(speak) if len(speak) else -20
    m = music_bed(total, seed)
    m = np.pad(m, (0, max(0, n - len(m))))[:n]
    m *= 10 ** ((v_rms + MUSIC_DB - rms_db(m)) / 20)
    m *= 10 ** (DUCK_DB * env / 20)
    fx = np.zeros(n)
    kept = thin(events)
    for t, k in kept:
        s = SFX[k]() if k not in ("whoosh", "sparkle") else SFX[k](seed=int(t * 10) % 7 + 1)
        s = s * 10 ** ((v_rms + SFX_DB - rms_db(s[np.abs(s) > 1e-4] if np.any(np.abs(s) > 1e-4) else s)) / 20)
        j = int(t * SR)
        if j >= n: continue
        fx[j:j + len(s)] += s[:n - j]
    mixd = v + m + fx
    peak = np.max(np.abs(mixd))
    if peak > 0.98: mixd *= 0.98 / peak
    raw = out_wav.replace(".wav", ".raw.wav")
    write_wav(raw, mixd)
    # two-pass loudnorm to the channel target (-14 LUFS, true peak -1.5 dB)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    js = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
    flt = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
           f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", flt, "-ar", str(SR), out_wav], check=True)
    rep = dict(events=len(kept))
    if stems_dir:
        os.makedirs(stems_dir, exist_ok=True)
        for name, x in (("voice", v), ("music", m), ("sfx", fx)):
            write_wav(f"{stems_dir}/{name}.wav", x)
        Iv, _ = lufs(f"{stems_dir}/voice.wav"); Im, _ = lufs(f"{stems_dir}/music.wav"); Is, _ = lufs(f"{stems_dir}/sfx.wav")
        m_speech = rms_db(m[env > 0.5]) - v_rms if np.any(env > 0.5) else None
        rep.update(voice_lufs=round(Iv, 1), music_lufs=round(Im, 1), sfx_lufs=round(Is, 1),
                   music_vs_voice=round(Im - Iv, 1), sfx_vs_voice=round(Is - Iv, 1),
                   music_under_speech_db=round(m_speech, 1) if m_speech is not None else None)
    I, tp = lufs(out_wav)
    rep.update(final_lufs=round(I, 1), final_true_peak=tp)
    return rep
