import json, sys, numpy as np, soundfile as sf
from scipy.signal import lfilter, butter
sys.path.insert(0, "ep9f")
SR = 44100
v, _ = sf.read("ep9f/voice.wav")
WORDS = json.load(open("ep9f/align.json"))["words"]
PW = {}
for w in WORDS: PW.setdefault(w["para"], []).append(w)
def wt(pi, key):
    off = 0.0
    if "+" in key: key, o = key.split("+"); off = float(o)
    for w in PW[pi]:
        if w["w"].lower().strip(",.?!\"'():;").startswith(key.lower()): return w["s"] + off
    raise KeyError((pi, key))
def ps(pi): return PW[pi][0]["s"]
N = len(v) + int(2.5 * SR); t = np.arange(N) / SR
rng = np.random.default_rng(1)
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), "high"); return lfilter(b, a, x)
def note(m): return 440 * 2 ** ((m - 69) / 12)
DARK = [[38, 50, 53, 57], [37, 49, 53, 56], [34, 46, 50, 53], [36, 48, 52, 55]]
BRIGHT = [[41, 53, 57, 60], [36, 48, 52, 55], [38, 50, 53, 57], [43, 55, 59, 62]]
bright0, bright1 = ps(38), ps(44)
mus = np.zeros(N)
for i in range(int(N / SR / 4) + 1):
    s0 = int(i * 4 * SR); L = int(4.6 * SR); tt = np.arange(L) / SR
    env = np.minimum(1, tt / 1.2) * np.minimum(1, (4.6 - tt) / 1.0)
    ch = (BRIGHT if bright0 <= i * 4 < bright1 else DARK)[i % 4]
    seg = sum(np.sin(2 * np.pi * note(m) * tt + np.sin(2 * np.pi * 0.3 * tt) * 0.5) * (0.6 if m < 45 else 0.3) for m in ch)
    e = min(N, s0 + L); mus[s0:e] += (seg * env)[: e - s0]
mus = lp(mus, 900) * 0.055
# soft pulse (heartbeat-ish) except in bright section
for k in np.arange(0, N / SR, 60 / 70 * 2):
    if bright0 <= k < bright1: continue
    s0 = int(k * SR); L = int(0.5 * SR); tt = np.arange(L) / SR
    d = np.sin(2 * np.pi * (55 * np.exp(-tt * 4)) * tt) * np.exp(-tt * 7) * 0.2
    e = min(N, s0 + L); mus[s0:e] += d[: e - s0]
sfx = np.zeros(N)
def add(at, x, g=1.0):
    s0 = int(at * SR); e = min(N, s0 + len(x)); sfx[s0:e] += x[: e - s0] * g
def boom(g=0.6):
    L = int(2 * SR); tt = np.arange(L) / SR
    return np.sin(2 * np.pi * (60 * np.exp(-tt * 2)) * tt) * np.exp(-tt * 2.5) * g
def thunder():
    L = int(3 * SR); tt = np.arange(L) / SR
    return lp(rng.standard_normal(L), 180) * np.exp(-tt * 1.3) * np.minimum(1, tt / 0.05) * 1.4
def bell(f0=220, g=0.18):
    L = int(4 * SR); tt = np.arange(L) / SR
    return sum(np.sin(2 * np.pi * f * tt) * a for f, a in [(f0, 1), (f0 * 2.38, 0.5), (f0 * 3, 0.35), (f0 * 2.4, 0.3)]) * np.exp(-tt * 1.2) * g
def whoosh():
    L = int(0.8 * SR); tt = np.arange(L) / SR
    return hp(rng.standard_normal(L), 800) * np.sin(np.pi * tt / 0.8) ** 2 * 0.12
def thud():
    L = int(1 * SR); tt = np.arange(L) / SR
    return lp(rng.standard_normal(L), 300) * np.exp(-tt * 8) * 1.2
def region(a, b, x, g):
    m = (t > a) & (t < b); sfx[m] += x[m] * g
waves = lp(rng.standard_normal(N), 500) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.2 * t))
rainx = hp(rng.standard_normal(N), 2500)
crackle = hp(rng.standard_normal(N), 1500) * (rng.random(N) < 0.004) * 6 + lp(rng.standard_normal(N), 300) * 0.3
# cues
add(wt(0, "1347"), boom()); region(0, ps(1), waves, 0.06)
region(ps(2), wt(2, "And"), waves, 0.08); region(ps(2), wt(2, "And"), rainx, 0.025); add(wt(2, "late") - 0.05, thunder())
add(wt(2, "And"), boom()); add(wt(2, "one"), boom(0.4))
add(wt(3, "Black"), boom(0.7))
add(wt(5, "Yersinia"), boom(0.5))
add(wt(11, "catapults"), thud()); add(wt(11, "catapults+1.0"), thud(), 0.7)
add(wt(12, "escaped"), whoosh())
add(wt(15, "1348"), boom(0.4))
add(wt(20, "glowed"), whoosh()); add(wt(20, "bells") - 0.2, bell()); add(wt(20, "bells") + 1.0, bell(196))
add(wt(21, "man"), bell(165, 0.12))
add(wt(22, "Rome"), boom(0.5))
region(ps(31), ps(32), crackle, 0.05)
add(ps(33), bell(147, 0.14))
add(wt(37, "killed"), boom(0.5))
add(wt(42, "thirty"), whoosh()); add(wt(43, "forty"), boom(0.4))
add(wt(47, "stops"), thud(), 0.6)
add(wt(49, "glow"), whoosh()); add(wt(49, "glow") + 0.3, boom(0.6))
add(ps(50), boom(0.7)); add(wt(52, "Antibiotics"), boom(0.4))
for pi in range(55):
    if pi: add(ps(pi) - 0.3, whoosh(), 0.4)
vv = np.zeros(N); vv[: len(v)] = v
env = np.convolve(np.abs(vv), np.ones(4410) / 4410, "same"); duck = 1 - 0.45 * np.clip(env / (env.max() * 0.3), 0, 1)
out = vv + mus * duck + sfx
fo = int(2.0 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = out / np.abs(out).max() * 0.9
sf.write("ep9f/mix.wav", out.astype(np.float32), SR)
print(N / SR)
