import sys, subprocess
from scenes9 import *
from board9 import PARAS

TKEYS = {"cough_t", "flash_t", "rats_t", "sick_t", "fire_t", "line_t", "poison_t", "x_t", "off_t", "num_t", "law_t", "fail_t", "y300_t", "dark_t", "fever_t", "hammer_t", "ic_t"}
def res(pi, t0, k):
    if isinstance(k, str): return wt(pi, k)
    if k >= 1e8: return k
    return t0 + k

# build flat shot list
SHOTS = []
starts = [PW[i][0]["s"] for i in range(NPARA)]
END = WORDS[-1]["e"] + 2.0
for pi, shots in enumerate(PARAS):
    p0 = 0.0 if pi == 0 else (starts[pi] - 0.25)
    for j, sh in enumerate(shots):
        t0 = p0 if j == 0 else wt(pi, sh["at"]) - 0.1
        SHOTS.append(dict(pi=pi, t0=t0, sc=sh["sc"], p=dict(sh["p"])))
for i, sh in enumerate(SHOTS):
    sh["t1"] = SHOTS[i + 1]["t0"] if i + 1 < len(SHOTS) else END
    p = sh["p"]; pi = sh["pi"]; t0 = sh["t0"]
    for k in list(p):
        if k in TKEYS: p[k] = res(pi, t0, p[k])
    if "keys" in p: p["keys"] = [res(pi, t0, k) for k in p["keys"]]
    if "p_t" in p: p["p_t"] = [res(pi, t0, k) for k in p["p_t"]]
    if "steps" in p: p["steps"] = [(res(pi, t0, k), s) for k, s in p["steps"]]
    if "nodes" in p: p["nodes"] = [(res(pi, t0, k), s) for k, s in p["nodes"]]
    if "pops" in p: p["pops"] = [(res(pi, t0, x[0]),) + tuple(x[1:]) for x in p["pops"]]
    p["_pi"] = pi; p["_t0"] = t0; p["_d"] = sh["t1"] - t0
DUR = END

CH = []
for pi in range(NPARA):
    cur = []
    for w in PW[pi]:
        cur.append(w)
        if len(cur) >= 5 or w["w"][-1] in ",.?!:;\"": CH.append(cur); cur = []
    if cur: CH.append(cur)
def subs(c, T):
    for ch in CH:
        if ch[0]["s"] - 0.05 <= T < ch[-1]["e"] + 0.15:
            s = " ".join(w["w"] for w in ch)
            text(c, s, W / 2, H - 60, 50, WHITE, stroke=12, stroke_color=BLK)
            break

def draw_pops(c, T, p):
    tl = [x[0] for x in p.get("pops", []) if x[2] in ("title", "redtitle") and T >= x[0]]
    last_title = max(tl) if tl else None
    for (k, txt, st, x, y, size) in p.get("pops", []):
        kk = pop(T, k)
        if kk <= 0: continue
        if st in ("title", "redtitle") and k != last_title and abs(y - 170) < 60: continue
        if st == "tag": tag(c, txt, x, y, size, BLK, kk)
        elif st == "red": tag(c, txt, x, y, size, RED, kk)
        elif st in ("title", "redtitle"):
            c.save(); c.translate(x, y); c.scale(kk, kk); label(c, txt, 0, size * 0.35, size, RED if st == "redtitle" else WHITE, sw=size * 0.17); c.restore()

def frame(c, T):
    i = 0
    for j, sh in enumerate(SHOTS):
        if T >= sh["t0"]: i = j
    sh = SHOTS[i]; p = sh["p"]; t = T - sh["t0"]; u = clamp(t / max(p["_d"], 0.1))
    c.clear(col("#000000"))
    fn = SCENES[sh["sc"]]
    c.save()
    if sh["sc"] not in ("map", "rome", "black", "big", "cycle", "forms", "body", "causes", "mask", "pop", "wages", "timeline"):
        z0, z1, fx, fy = p.get("zoom", (1.0, 1.08, W / 2, H / 2))
        z = lerp(z0, z1, ease(u)); c.translate(fx, fy); c.scale(z, z); c.translate(-fx, -fy)
    fn(c, T, t, u, p)
    c.restore()
    if "title" in p and sh["sc"] == "map":
        a, b = p["title"]; k = pop(T, sh["t0"] + 0.15, 0.45)
        if k > 0:
            c.save(); c.translate(150, 190); c.scale(k, k); label(c, a, 0, -10, 64, WHITE, align="left"); label(c, b, 0, 120, 150, RED, align="left", sw=22); c.restore()
    draw_pops(c, T, p)
    # vignette
    p2 = skia.Paint(AntiAlias=True)
    p2.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), max(W, H) * 0.75, [col("#000000", 0), col("#000000", 0), col("#000000", 70)], [0.0, 0.65, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p2)
    if i > 0 and t < 0.18 and SHOTS[i - 1]["sc"] != sh["sc"]: rect(c, 0, 0, W, H, "#000000", int(255 * (1 - t / 0.18)))
    if sh["sc"] != "black" and not os.environ.get("NOSUB"): subs(c, T)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        out = sys.argv[3] if len(sys.argv) > 3 else HERE
        for T in [float(x) for x in sys.argv[2].split(",")]:
            srf = skia.Surface(W, H)
            with srf as c: frame(c, T)
            srf.makeImageSnapshot().save(f"{out}/st_{T:06.1f}.png", skia.kPNG)
    elif mode == "info":
        for sh in SHOTS: print(sh["pi"], sh["sc"], round(sh["t0"], 1), round(sh["t1"] - sh["t0"], 1))
        print("DUR", DUR)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        srf = skia.Surface(W, H)
        for i in range(int(round(a * FPS)), int(round(b * FPS))):
            with srf as c: frame(c, i / FPS)
            ff.stdin.write(srf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()
