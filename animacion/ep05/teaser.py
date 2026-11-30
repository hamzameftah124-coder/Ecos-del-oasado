import json, re, sys, numpy as np, soundfile as sf, subprocess, skia, math
import render
from gfx import *
SR = 44100; FPS = 30
A = json.load(open("work/align.json"))["words"]
TOK = [re.sub(r"[^\w]", "", w["w"].lower()) for w in A]
def src(pattern, shift=0.0):
    pat = [re.sub(r"[^\w]", "", x) for x in pattern.lower().split()]
    for i in range(len(TOK) - len(pat) + 1):
        if TOK[i:i + len(pat)] == pat: return A[i]["s"] - 0.1 + shift
    raise KeyError(pattern)
# per teaser sentence: list of source phrases (time split evenly)
SRC = [["in ancient rome you could sell yourself"],
       ["and one of these two brothers is about to do it"],
       ["the brothers are lying in a narrow street", "the brothers stand out immediately"],
       ["that sauce is called garum", "romans made it by leaving fish guts"],
       ["in the middle of the market there is a wooden platform", "at the market each person had a sign"],
       ["it is a long stone bench with holes", "and then leo sees the sponge"],
       ["at the baths a man in a clean white toga", "he offers them a job"],
       ["all they have to do is sign", "leo is so hungry that he signs"],
       ["it is not a job it is a ludus", "inside there are dozens of strong young men"],
       ["the brothers have never seen anything like it", "the colosseum can hold around fifty thousand people"],
       ["the crowd roars", "a gate opens", "a lion"],
       ["leo raises his shield"]]
paras = [p.strip() for p in open("../ep5/teaser/script.txt").read().split("\n\n") if p.strip()]
voice = []; words = []; segs = []; t = 0.0
for i in range(len(paras)):
    a, sr = sf.read(f"../ep5/teaser/tts/p{i:03d}.wav"); ws = json.load(open(f"../ep5/teaser/tts/p{i:03d}.json"))
    d = len(a) / SR
    words += [dict(w=w, s=t + s, e=t + e) for w, s, e in ws]
    n = len(SRC[i]); gap = 0.25 if i < len(paras) - 1 else 1.6
    for k, ph in enumerate(SRC[i]):
        a0 = t + d * k / n; a1 = t + d * (k + 1) / n + (gap if k == n - 1 else 0)
        segs.append((a0, a1, src(ph)))
    voice.append(a); voice.append(np.zeros(int(gap * SR))); t += d + gap
TOTAL = t
voice = np.concatenate(voice)
# subtitle groups of 3 words, never across sentences
subs = []; wi = 0
for i in range(len(paras)):
    n = len(json.load(open(f"../ep5/teaser/tts/p{i:03d}.json")))
    sw = words[wi:wi + n]; wi += n
    for j in range(0, n, 3):
        g = sw[j:j + 3]
        subs.append(dict(t0=g[0]["s"] - 0.05, t1=(sw[j + 3]["s"] - 0.05) if j + 3 < n else g[-1]["e"] + 0.2, words=g))
json.dump(dict(total=TOTAL, segs=segs, words=words), open("work/teaser.json", "w"))
render.SUBS = subs; render.SUBST = [g["t0"] for g in subs]
CUR = [0.0]
_orig_sub = render.subtitle
render.subtitle = lambda c, W, H, T, fmt: _orig_sub(c, W, H, CUR[0], fmt)
FINAL0 = words[-6]["s"] - 0.05 if False else [w for w in words if w["w"].lower().startswith("full")][-1]["s"] - 0.1

def frame(c, tau):
    CUR[0] = tau
    for a0, a1, s0 in segs:
        if a0 <= tau < a1 or (tau >= a1 and (a0, a1, s0) == segs[-1]): T = s0 + (tau - a0); break
    render.draw_frame(c, T, "v")
    if tau >= FINAL0:
        k = clamp((tau - FINAL0) / 0.3)
        c.drawRect(skia.Rect.MakeWH(1080, 1920), P("#000000", int(150 * k)))
        s = back_out(clamp((tau - FINAL0) / 0.4))
        c.save(); c.translate(540, 700); c.scale(s, s)
        text(c, "FULL STORY", 0, 0, 130, "#ffffff", stroke=22, stroke_color="#000000")
        text(c, "TAP THE VIDEO BELOW", 0, 130, 74, "#ffd400", stroke=16, stroke_color="#000000")
        c.restore()
        bob = math.sin(tau * 8) * 25
        for j in range(2):
            y = 1000 + j * 110 + bob
            path = skia.Path(); path.moveTo(460, y); path.lineTo(620, y); path.lineTo(540, y + 90); path.close()
            c.drawPath(path, P("#ffd400", int(255 * k))); c.drawPath(path, P("#000000", int(255 * k), 10))
    # hook title on first sentence
    if tau < words[6]["s"]:
        k = clamp(tau / 0.2)
        c.save(); c.translate(540, 330)
        text(c, "2 BROTHERS", 0, 0, 96, "#ffffff", stroke=18, stroke_color="#000000", a=int(255 * k))
        text(c, "VS ANCIENT ROME", 0, 105, 96, "#ffd400", stroke=18, stroke_color="#000000", a=int(255 * k))
        c.restore()

if __name__ == "__main__":
    if sys.argv[1] == "info":
        print("total", TOTAL, "segs", len(segs)); sys.exit()
    if sys.argv[1] == "still":
        surf = skia.Surface(1080, 1920)
        with surf as c: frame(c, float(sys.argv[2]))
        surf.makeImageSnapshot().save(sys.argv[3]); sys.exit()
    f0, f1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    surf = skia.Surface(1080, 1920)
    for f in range(f0, f1):
        with surf as c: frame(c, f / FPS)
        ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait()
