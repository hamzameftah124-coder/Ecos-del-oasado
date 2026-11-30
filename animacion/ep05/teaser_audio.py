import json, numpy as np, soundfile as sf
src = open("audio.py").read()
pre = src[:src.index("# sections:")]
loop = src[src.index("music = np.zeros(N)"):src.index("music = lp(music, 5000)")]
fx = src[src.index("def s_click"):src.index("# ---------------------------------------------------------------- mix with ducking")]
fx = "\n".join(l for l in fx.split("\n") if "safe(" not in l and "put(" not in l)
g = {}
exec(pre, g)
d = json.load(open("work/teaser.json")); TOT = d["total"]
words = d["words"]
def wt(w): return [x["s"] for x in words if x["w"].lower().strip(".,:") == w][0]
g["N"] = N = int((TOT + 0.5) * g["SR"])
exec(src[src.index("PROG = {"):src.index("music = np.zeros(N)")], g)
g["sections"] = [(0.0, wt("crowd") - 0.1, "anc_tense"), (wt("crowd") - 0.1, TOT + 0.5, "anc_epic")]
exec(loop, g)
music = g["lp"](g["music"], 5000)
exec(fx, g)
SR = g["SR"]
sfx = np.zeros(N)
def put(x, t, gg=1.0):
    i = int(t * SR); sfx[i:i + len(x)] += x[: N - i] * gg
put(g["s_rumble"](1.4), 0.0, 0.7)
put(g["s_crowd"](2.5), wt("crowd"), 0.8)
put(g["s_creak"](1.0, 90), wt("gate"), 0.7)
put(g["s_roar"](), wt("enormous"), 1.0)
put(g["s_whoosh"](0.5), [x["s"] for x in words if x["w"].lower().startswith("full")][-1] - 0.2, 0.8)
voice = np.zeros(N)
v = []
for i in range(12):
    a, _ = sf.read(f"../ep5/teaser/tts/p{i:03d}.wav"); v.append(a); v.append(np.zeros(int((0.25 if i < 11 else 1.6) * SR)))
v = np.concatenate(v); voice[:len(v)] = v[:N]; voice /= np.abs(voice).max(); voice *= 0.89
venv = np.convolve(np.abs(voice), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same"); venv /= venv.max()
duck = 1 - 0.55 * np.clip(venv * 4, 0, 1)
mus = music / np.abs(music).max()
sfx_n = np.tanh(sfx * 1.5) / np.tanh(1.5); sfx_n = sfx_n / (np.abs(sfx_n).max() + 1e-9) * 0.5
mix = voice + mus * 0.14 * duck + sfx_n * (1 - 0.4 * np.clip(venv * 4, 0, 1))
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
sf.write("work/teaser_mix.wav", mix, SR, subtype="PCM_16"); print("ok", TOT)
