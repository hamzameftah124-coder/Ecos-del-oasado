# Synthesized music + SFX, mixed under the voice. Outputs per-part and full mixes.
import json, re, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt

SR = 44100
TL = json.load(open("work/timeline.json"))
OFFS = TL["offs"]; DURS = TL["durs"]; TOTAL = TL["total"]
TAIL = 1.5
N = int((TOTAL + TAIL) * SR)
rng = np.random.default_rng(7)

def bp(x, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos"); return sosfilt(sos, x)
def lp(x, f, order=2):
    sos = butter(order, f, btype="low", fs=SR, output="sos"); return sosfilt(sos, x)
def hp(x, f, order=2):
    sos = butter(order, f, btype="high", fs=SR, output="sos"); return sosfilt(sos, x)
def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def noise(sec): return rng.standard_normal(int(sec * SR))
def tone(f, sec, kind="sine"):
    t = np.arange(int(sec * SR)) / SR
    if kind == "sine": return np.sin(2 * np.pi * f * t)
    if kind == "tri": return 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
    if kind == "saw": return 2 * (t * f % 1) - 1

# ---------------------------------------------------------------- voice
voice = np.zeros(N)
y, _ = librosa.load("work/voice_en.wav", sr=SR)
voice[:len(y)] += y[:N]
voice /= np.max(np.abs(voice)) + 1e-9; voice *= 0.89

# ---------------------------------------------------------------- music
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(f, sec=0.9, bright=0.5):
    n = int(sec * SR); per = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, per); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % per]
        buf[i % per] = 0.5 * (buf[i % per] + buf[(i + 1) % per]) * (0.993 + 0.004 * bright)
    return out * env(n, 0.002, sec * 0.5)

pl_cache = {}
def pl(m):
    if m not in pl_cache: pl_cache[m] = pluck(midi(m))
    return pl_cache[m]

def pad(freqs, sec, cutoff=900):
    t = np.arange(int(sec * SR)) / SR
    x = np.zeros_like(t)
    for f in freqs:
        for det in (-0.25, 0.25):
            x += np.sin(2 * np.pi * (f + det) * t) * 0.5 + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * t)
    x = lp(x, cutoff)
    a = np.minimum(1, t / 0.6) * np.minimum(1, (sec - t) / 0.6)
    return x * a / max(1, len(freqs))

# sections: (start, end, mood)
_EN = TL["sent_t"]
_SP = __import__("story")._paras
def _pt(pi):
    k = _SP.index(pi); return max(0.0, _EN[k][0] - 0.1)
_marks = [(0, "tense"), (2, "somber"), (3, "tense"), (5, "calm"), (7, "tense"), (15, "calm"), (21, "tense"), (26, "somber"), (27, "calm"),
          (32, "somber"), (33, "calm"), (38, "tense"), (39, "somber"), (40, "tense"), (44, "tense"), (47, "action"), (50, "epic"), (51, "action"),
          (52, "somber"), (54, "calm"), (58, "tense"), (61, "somber"), (63, "epic"), (65, "calm")]
sections = []
for j, (pi, m) in enumerate(_marks):
    s0 = 0.0 if j == 0 else _pt(pi); s1 = _pt(_marks[j + 1][0]) if j + 1 < len(_marks) else TOTAL + TAIL
    sections.append((s0, s1, m))
music = np.zeros(N)
# ---- Japanese score: koto plucks (in-scale), shakuhachi-like flute, low string drone, taiko
ROOT = 52  # E3
INS = [0, 1, 5, 7, 8]  # miyako-bushi (in scale)
def scale_m(deg): return ROOT + INS[deg % 5] + 12 * (deg // 5)
def koto(f, sec=1.6):
    n = int(sec * SR); t = np.arange(n) / SR
    fb = f * (1 + 0.012 * np.exp(-t * 30))
    ph = 2 * np.pi * np.cumsum(fb) / SR
    x = np.zeros(n)
    for h in range(1, 10): x += np.sin(h * ph) * (0.8 ** h) * np.exp(-t * (1.6 + h * 0.9))
    x += bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t * 120) * 0.3
    return x * np.minimum(1, t / 0.002) * 0.5
def flute(f, sec):
    n = int(sec * SR); t = np.arange(n) / SR
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5 * t) * np.clip((t - 0.6) / 0.6, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib * (1 - 0.02 * np.exp(-t * 8))) / SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
    br = bp(rng.standard_normal(n), f * 0.9, min(f * 3, 8000)) * 0.35
    e = np.minimum(1, t / 0.18) * np.minimum(1, (sec - t) / 0.5)
    return (x + br) * np.clip(e, 0, 1) * 0.3
def drone(f, sec, bright=700):
    n = int(sec * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * f * t
    x = np.zeros(n)
    for h in range(1, 7): x += np.sin(h * ph * (1 + 0.0007 * h)) / h
    x = lp(x, bright); e = np.minimum(1, t / 1.5) * np.minimum(1, (sec - t) / 1.5)
    return x * np.clip(e, 0, 1) * 0.3
def taiko(g=1.0, big=1.0):
    n = int(1.0 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (48 * big + 60 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5)
    slap = bp(rng.standard_normal(n), 120, 1500) * np.exp(-t * 30) * 0.5
    return (body + slap) * g
def add(x, t0, g=1.0):
    i = int(t0 * SR)
    if i >= N: return
    music[i:i + len(x)] += x[: N - i] * g
INT = {"calm": 0, "somber": 0, "tense": 1, "epic": 2, "action": 2}
BPM = {"calm": 72, "somber": 60, "tense": 70, "epic": 90, "action": 110}
mrng = np.random.default_rng(5)
for s0, s1, mood in sections:
    lvl = INT[mood]; beat = 60 / BPM[mood]; L = s1 - s0
    add(drone(midi(ROOT - 12), L + 1.0), s0, 0.8)
    if lvl >= 1: add(drone(midi(ROOT - 24), L + 1.0, 400), s0, 0.8)
    # koto: arpeggio pattern
    t = s0 + 0.3; deg = 5; k = 0
    while t < s1 - 0.5:
        if lvl == 0:
            deg = int(np.clip(deg + mrng.choice([-2, -1, 1, 2]), 2, 11))
            add(koto(midi(scale_m(deg))), t, 0.55)
            if k % 4 == 0: add(koto(midi(scale_m(deg - 5)), 2.2), t, 0.35)
            t += beat * mrng.choice([1, 1, 2, 2, 3])
        elif lvl == 1:
            m = scale_m([5, 6, 5, 4][k % 4]) if k % 8 < 4 else scale_m([5, 6, 7, 6][k % 4])
            add(koto(midi(m), 1.2), t, 0.45); t += beat
        else:
            for j, d in enumerate([5, 7, 8, 7, 5, 6, 5, 3]):
                if t + j * beat * 0.5 < s1: add(koto(midi(scale_m(d)), 0.9), t + j * beat * 0.5, 0.42)
            t += beat * 4
        k += 1
    # flute phrases
    if lvl <= 1:
        t = s0 + 2.0
        while t < s1 - 4:
            ph = [7, 8, 7, 5] if lvl == 0 else [6, 5, 6]
            for j, d in enumerate(ph):
                dur = beat * (3 if j == len(ph) - 1 else 1.5)
                add(flute(midi(scale_m(d) + 12), dur + 0.3), t, 0.5); t += dur
            t += beat * (8 if lvl == 0 else 10)
    # taiko
    t = s0; k = 0
    while t < s1 - 0.1:
        if lvl == 1 and k % 4 == 0: add(taiko(0.6), t)
        elif lvl == 2:
            pat = [1.0, 0, 0.45, 0.45, 0.8, 0, 0.5, 0.3]
            if pat[k % 8]: add(taiko(pat[k % 8] * 0.9, 1.0 if k % 8 == 0 else 1.3), t)
        t += beat if lvl == 1 else beat * 0.5; k += 1
wind = lp(rng.standard_normal(N), 500) * (0.5 + 0.5 * np.sin(2 * np.pi * np.arange(N) / SR / 7.0))
music += wind * 0.03
music = lp(music, 6000)
# fades at part edges so each part starts/ends cleanly
def fade_env():
    e = np.ones(N)
    for o in []:
        i = int(o * SR); w = int(0.25 * SR)
        e[i - w:i] *= np.linspace(1, 0.2, w); e[i:i + w] *= np.linspace(0.2, 1, w)
    w = int(TAIL * SR); e[-w:] *= np.linspace(1, 0, w)
    return e
music *= fade_env()

# ---------------------------------------------------------------- SFX
W = [(s, " ".join(ws)) for s, ws in zip(TL["sent_t"], TL["sents"])]
A = json.load(open("work/align.json"))["words"]
def word_time(pattern, nth=0, after=0.0):
    """time of the first word of the nth match of a phrase (case-insensitive) after `after`."""
    toks = [re.sub(r"[^\w]", "", w["w"].lower()) for w in A]
    pat = pattern.lower().split(); hits = []
    for i in range(len(toks) - len(pat) + 1):
        if toks[i:i + len(pat)] == pat and A[i]["s"] >= after: hits.append(i)
    i = hits[nth]; return A[i]["s"], A[i + len(pat) - 1]["e"]

sfx = np.zeros(N)
def put(x, t, g=1.0):
    i = int(t * SR)
    if i >= N: return
    sfx[i:i + len(x)] += x[: N - i] * g

def s_click(): return hp(noise(0.03), 2000) * env(int(0.03 * SR), 0.0005, 0.006)
def s_tick(): return bp(noise(0.04), 2500, 7000) * env(int(0.04 * SR), 0.0005, 0.008) * 1.5
def s_ding():
    n = 1.2; return (tone(1320, n) + 0.5 * tone(1980, n) + 0.3 * tone(2640, n)) * env(int(n * SR), 0.002, 0.35) * 0.4
def s_buzz(sec=1.3):
    t = np.arange(int(sec * SR)) / SR; f = 520 + 40 * np.sin(2 * np.pi * 5 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3
    return lp(x, 3000) * np.minimum(1, t / 0.15) * np.minimum(1, (sec - t) / 0.3)
def s_static(sec=1.0):
    t = np.arange(int(sec * SR)) / SR
    return bp(noise(sec), 800, 6000) * 0.25 * np.minimum(1, (sec - t) / 0.3) * (0.6 + 0.4 * (np.sin(2 * np.pi * 9 * t) > 0))
def s_glass():
    out = np.zeros(int(0.9 * SR))
    for k in range(9):
        x = bp(noise(0.12), 3000, 9000) * env(int(0.12 * SR), 0.001, 0.03)
        i = int(rng.uniform(0, 0.6) * SR); out[i:i + len(x)] += x * rng.uniform(0.4, 1)
    return out * 0.6
def s_creak(sec=0.9, f0=180):
    t = np.arange(int(sec * SR)) / SR; f = f0 + 60 * np.sin(2 * np.pi * 0.8 * t)
    ph = np.cumsum(f) / SR
    x = ((ph * 1) % 1 < 0.08).astype(float) * 1.0
    x = bp(x, 300, 2500)
    return x * 0.5 * np.minimum(1, t / 0.05) * np.minimum(1, (sec - t) / 0.2)
def s_clink():
    n = 0.5; return (tone(2200, n) + 0.6 * tone(3300, n)) * env(int(n * SR), 0.001, 0.08) * 0.3
def s_can_open():
    x = bp(noise(0.25), 1500, 8000) * env(int(0.25 * SR), 0.001, 0.05)
    return np.concatenate([s_click() * 2, x]) * 0.7
def s_whoosh(sec=0.5):
    t = np.arange(int(sec * SR)) / SR
    return bp(noise(sec), 400, 3000) * np.sin(np.pi * t / sec) ** 2 * 0.6
def s_squeak():
    sec = 0.3; t = np.arange(int(sec * SR)) / SR
    return tone(1, sec) * 0 + np.sin(2 * np.pi * np.cumsum(1800 - 2400 * t) / SR) * env(int(sec * SR), 0.005, 0.12) * 0.25
def s_clang():
    n = 1.0
    return (tone(620, n) + 0.7 * tone(1490, n) + 0.5 * tone(2380, n) + bp(noise(n), 2000, 6000) * env(int(n * SR), 0.0005, 0.02) * 3) * env(int(n * SR), 0.001, 0.25) * 0.35
def s_crack():
    x = hp(noise(0.12), 1000) * env(int(0.12 * SR), 0.0005, 0.02); return x * 0.9
def s_wind(sec=1.6):
    t = np.arange(int(sec * SR)) / SR
    return bp(noise(sec), 300, 1500) * np.sin(np.pi * t / sec) * 0.5
def s_slam():
    n = 0.8; x = lp(noise(n), 300) * env(int(n * SR), 0.001, 0.12) * 2.5 + tone(70, n) * env(int(n * SR), 0.001, 0.2) * 0.8
    return x * 0.8
def s_rumble(sec=1.4):
    t = np.arange(int(sec * SR)) / SR
    return lp(noise(sec), 120) * 3 * np.minimum(1, t / 0.05) * np.exp(-t / 0.6)
def s_knock():
    n = 0.12; return lp(noise(n), 900) * env(int(n * SR), 0.0005, 0.02) * 1.6
def s_drip():
    n = 0.2; t = np.arange(int(n * SR)) / SR
    return np.sin(2 * np.pi * np.cumsum(900 + 1400 * t / n) / SR) * env(int(n * SR), 0.001, 0.04) * 0.35
def s_cart(sec=1.2):
    t = np.arange(int(sec * SR)) / SR
    x = bp(noise(sec), 150, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * t)) * np.minimum(1, t / 0.1) * np.minimum(1, (sec - t) / 0.2)
    return x * 0.6
def s_step():
    n = 0.12; return lp(noise(n), 500) * env(int(n * SR), 0.002, 0.03) * 0.9
def s_latch():
    return np.concatenate([s_click() * 2, np.zeros(int(0.06 * SR)), s_click() * 3])
def s_crash():
    out = np.zeros(int(1.6 * SR))
    for k in range(5):
        x = s_clang(); i = int(rng.uniform(0, 0.6) * SR); out[i:i + len(x)] += x[: len(out) - i] * rng.uniform(0.5, 1)
    return out * 0.8
def s_birds(sec=2.0):
    out = np.zeros(int(sec * SR))
    for k in range(5):
        n = 0.15; t = np.arange(int(n * SR)) / SR
        x = np.sin(2 * np.pi * np.cumsum(3000 + 1500 * np.sin(2 * np.pi * 30 * t)) / SR) * env(int(n * SR), 0.005, 0.05) * 0.15
        i = int(rng.uniform(0.1, sec - 0.3) * SR); out[i:i + len(x)] += x
    return out + s_wind(sec) * 0.3
def s_spin(sec=4.3):
    out = np.zeros(int((sec + 0.2) * SR)); t = 0.0; gap = 0.05
    while t < sec:
        x = s_tick(); i = int(t * SR); out[i:i + len(x)] += x[: len(out) - i]
        t += gap; gap *= 1.06
    return out

def safe(fn):
    try: fn()
    except IndexError: pass
def s_crowd(sec=2.5):
    n = int(sec * SR); tt = np.arange(n) / SR
    return bp(noise(sec), 300, 2500) * 0.7 * np.minimum(1, tt / 0.4) * np.minimum(1, (sec - tt) / 0.6)
def s_roar(sec=1.8):
    tt = np.arange(int(sec * SR)) / SR; f = 90 + 40 * np.sin(2 * np.pi * 3 * tt)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * lp(noise(sec), 60) * 3)
    return lp(x + bp(noise(sec), 100, 600) * 0.6, 900) * np.minimum(1, tt / 0.1) * np.exp(-tt / 0.9) * 0.9
def s_whip():
    return np.concatenate([hp(noise(0.05), 3000) * 2, np.zeros(int(0.02 * SR))]) * env(int(0.07 * SR), 0.0005, 0.015)
def s_crowd(sec=2.5):
    n = int(sec * SR); tt = np.arange(n) / SR
    return bp(noise(sec), 300, 2500) * 0.7 * np.minimum(1, tt / 0.4) * np.minimum(1, (sec - tt) / 0.6)
def s_whip():
    return np.concatenate([hp(noise(0.05), 3000) * 2, np.zeros(int(0.02 * SR))]) * env(int(0.07 * SR), 0.0005, 0.015)
def s_drum():
    tt = np.arange(int(0.4 * SR)) / SR
    return np.sin(2 * np.pi * (60 + 40 * np.exp(-tt * 20)) * tt) * np.exp(-tt * 8) * 1.2
safe(lambda: put(s_ding(), word_time("the runes on the back started to glow")[0], 0.6))
safe(lambda: put(s_rumble(1.6), word_time("the ground shook")[0], 0.8))
safe(lambda: put(s_crash(), word_time("a blinding white light")[0], 0.4))
for k in range(8): safe(lambda k=k: put(s_step(), word_time("a line of men on horses")[0] + k * 0.35, 0.6))
safe(lambda: put(s_whoosh(0.4), word_time("pulls his sword")[0], 0.7))
safe(lambda: put(s_clink(), word_time("pulls his sword")[0] + 0.4, 0.6))
safe(lambda: put(s_clink(), word_time("puts the sword back")[0] + 0.5, 0.6))
for k in range(3): safe(lambda k=k: put(s_crack(), word_time("guns hundreds of them")[0] + 0.3 + k * 0.4, 0.6))
safe(lambda: put(s_creak(1.0, 140), word_time("the army stops at a castle")[0], 0.5))
safe(lambda: put(s_wind(2.0), word_time("a ninja")[0], 0.5))
safe(lambda: put(s_wind(3.5), word_time("covered in thick fog")[0], 0.6))
for k in range(5): safe(lambda k=k: put(s_crack(), word_time("the battle begins")[0] + 0.5 + k * 0.33, 0.6))
safe(lambda: put(s_crowd(3.0), word_time("the battle begins")[0] + 0.4, 0.8))
safe(lambda: put(s_crowd(2.5), word_time("attacks his own side")[0], 0.8))
safe(lambda: put(s_whoosh(0.5), word_time("run")[0], 0.6))
safe(lambda: put(s_ding(), word_time("and it is warm")[0], 0.6))
safe(lambda: put(s_rumble(1.6), word_time("the ground starts to shake")[0], 0.8))
safe(lambda: put(s_crash(), word_time("a blinding white light", 1)[0], 0.4))
safe(lambda: put(s_wind(3.0), word_time("the sun is burning")[0], 0.5))

# ---------------------------------------------------------------- mix with ducking
venv = np.abs(voice)
win = int(0.25 * SR)
venv = np.convolve(venv, np.ones(win) / win, mode="same")
venv = venv / (np.max(venv) + 1e-9)
duck = 1 - 0.55 * np.clip(venv * 4, 0, 1)
music_n = music / (np.max(np.abs(music)) + 1e-9)
sfx_n = np.tanh(sfx * 1.5) / np.tanh(1.5)
sfx_n = sfx_n / (np.max(np.abs(sfx_n)) + 1e-9) * 0.45
mix = voice + music_n * 0.12 * duck + sfx_n * (1 - 0.4 * np.clip(venv * 4, 0, 1))
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
peak = np.max(np.abs(mix))
mix = mix / peak * 0.95 if peak > 0.95 else mix
print("peak", peak, "music rms dB", 20 * np.log10(np.sqrt(np.mean((music_n * 0.2 * duck) ** 2))), "voice rms dB", 20 * np.log10(np.sqrt(np.mean(voice ** 2))))
sf.write("work/mix_full.wav", mix, SR, subtype="PCM_16")
for i in range(0):
    a = int(OFFS[i] * SR); b = int((OFFS[i] + DURS[i] + (TAIL if i == 2 else 0)) * SR)
    seg = mix[a:b].copy()
    # small fade-in/out at cut points of the music/sfx only (voice is untouched inside)
    sf.write(f"work/mix_p{i+1}.wav", seg, SR, subtype="PCM_16")
print("ok")
