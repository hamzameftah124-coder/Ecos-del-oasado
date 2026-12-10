import re, json, numpy as np, soundfile as sf, sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
K = Kokoro("kok/kokoro-v1.0.onnx", "kok/voices-v1.0.bin")
VOICE = sys.argv[1] if len(sys.argv) > 1 else "am_michael"; SPEED = 1.05
SR = 44100; GAP_S = 0.18; GAP_P = 0.38
paras = [p.strip() for p in open("ep9f/script.txt").read().split("\n\n") if p.strip()]
def trim(a, sr):
    e = np.convolve(np.abs(a), np.ones(240) / 240, "same"); th = max(e.max() * 0.03, 1e-4)
    idx = np.where(e > th)[0]; s0 = max(0, idx[0] - int(0.02 * sr)); s1 = min(len(a), idx[-1] + int(0.06 * sr))
    return a[s0:s1]
out = []; words = []; t = 0.0
for pi, p in enumerate(paras):
    sents = re.findall(r"[^.?!]+[.?!]+", p) or [p]
    for si, s in enumerate(sents):
        s = s.strip()
        a, sr = K.create(s, voice=VOICE, speed=SPEED, lang="en-us")
        a = trim(np.asarray(a, dtype=np.float64), sr)
        a = resample_poly(a, 147, 80)
        d = len(a) / SR
        toks = s.split(); wts = [len(re.sub(r"[^\w]", "", x)) + 1.5 for x in toks]
        # extra weight for trailing punctuation pauses
        wts = [w + (2.5 if re.search(r"[,;:]$", x) else 0) for w, x in zip(wts, toks)]
        tot = sum(wts); acc = 0
        for x, w in zip(toks, wts):
            s0 = t + d * acc / tot; acc += w; words.append({"w": x, "para": pi, "s": s0, "e": t + d * acc / tot})
        out.append(a); t += d
        g = GAP_S if si < len(sents) - 1 else GAP_P
        out.append(np.zeros(int(g * SR))); t += g
    print(pi, round(t, 1), flush=True)
v = np.concatenate(out); v = v / (np.max(np.abs(v)) + 1e-9) * 0.5
sf.write("ep9f/voice.wav", v.astype(np.float32), SR)
json.dump({"words": words, "offs": [0.0], "durs": [len(v) / SR]}, open("ep9f/align.json", "w"))
print("dur", round(len(v) / SR, 1), "words", len(words))
