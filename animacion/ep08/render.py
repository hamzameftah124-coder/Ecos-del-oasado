import os
import json, math, sys, subprocess, bisect, numpy as np, skia
from gfx import *
from scenes import WORLDS
from screens import SCREENS
from scenes2 import WORLDS2
from scenes3 import WORLDS3
from scenes4 import WORLDS4
from scenes5 import WORLDS5
from scenes6 import WORLDS6
from screens6 import SCREENS6
from scenes7 import WORLDS7
from scenes8 import WORLDS8
from screens7 import SCREENS7
from screens8 import SCREENS8
from screens2 import SCREENS2
from screens3 import SCREENS3
from screens4 import SCREENS4
from screens5 import SCREENS5
WORLDS.update(WORLDS2); WORLDS.update(WORLDS3); WORLDS.update(WORLDS4); WORLDS.update(WORLDS5); WORLDS.update(WORLDS6); SCREENS.update(SCREENS6); SCREENS.update(SCREENS2); SCREENS.update(SCREENS3); SCREENS.update(SCREENS4); SCREENS.update(SCREENS5); WORLDS.update(WORLDS7); SCREENS.update(SCREENS7); WORLDS.update(WORLDS8); SCREENS.update(SCREENS8)

def hud(c, W, H, fmt, h):
    day, temp = h
    x, y = (60, 150) if fmt == "v" else (70, 62)
    s = 1.0 if fmt == "v" else 0.9
    c.save(); c.translate(x, y); c.scale(s, s)
    w1 = measure(f"DAY {day}", 58) + 50
    rect(c, 0, 0, w1, 84, "#0d1018", 215, r=20); rect(c, 0, 0, w1, 84, "#ffd400", 255, r=20, stroke=4)
    text(c, f"DAY {day}", 25, 62, 58, "#ffffff", align="left")
    w2 = measure(temp, 58) + 50
    rect(c, w1 + 16, 0, w2, 84, "#0d1018", 215, r=20); rect(c, w1 + 16, 0, w2, 84, "#7fd0ff", 255, r=20, stroke=4)
    text(c, temp, w1 + 41, 62, 58, "#7fd0ff", align="left")
    c.restore()

_rng = np.random.default_rng(1)
_g = (_rng.normal(128, 40, (512, 512))).clip(0, 255).astype(np.uint8)
_ga = np.dstack([_g, _g, _g, np.full_like(_g, 255)])
GRAIN = skia.Image.fromarray(_ga, colorType=skia.kRGBA_8888_ColorType)
def _cm(contrast=1.1, sat=0.88):
    lum = (0.2126, 0.7152, 0.0722); m = []
    for i in range(3):
        row = [(1 - sat) * lum[j] + (sat if i == j else 0) for j in range(3)]
        row = [v * contrast for v in row]
        off = (1 - contrast) * 0.5 + (0.012, 0.0, -0.01)[i]
        m += row + [0, off]
    m += [0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)
GRADE = _cm()
REAL = set(WORLDS8.keys()) | {"woods"}
def post_fx(c, W, H, T):
    p = skia.Paint(); p.setAlphaf(0.07); p.setBlendMode(skia.BlendMode.kOverlay)
    ox = int(T * 997) % 512; oy = int(T * 613) % 512
    p.setShader(GRAIN.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(), skia.Matrix.Translate(ox, oy)))
    c.drawRect(skia.Rect.MakeWH(W, H), p)

TL = json.load(open("work/timeline.json"))
SHOTS = TL["shots"]; SUBS = TL["subs"]
STARTS = [s["t0"] for s in SHOTS]; SUBST = [g["t0"] for g in SUBS]
FPS = 30

def fmt_dims(fmt):
    return (1080, 1920) if fmt == "v" else (1920, 1080)

def shot_at(T):
    i = max(0, bisect.bisect_right(STARTS, T) - 1)
    return SHOTS[i]

def resolve_box(cams, c):
    if isinstance(c, str): return cams[c]
    return tuple(c)

def cam_boxes(sh, cams):
    cam = sh["cam"]
    if isinstance(cam, list) and len(cam) == 2 and not isinstance(cam[0], (int, float)):
        return resolve_box(cams, cam[0]), resolve_box(cams, cam[1])
    b = resolve_box(cams, cam)
    return b, (b[0], b[1], b[2] * 0.93, b[3] * 0.93)

def subtitle(c, W, H, T, fmt):
    i = bisect.bisect_right(SUBST, T) - 1
    if i < 0: return
    g = SUBS[i]
    if not (g["t0"] <= T < g["t1"]): return
    size = 86 if fmt == "v" else 74
    words = [w["w"].upper() for w in g["words"]]
    sp = measure(" ", size)
    widths = [measure(w, size) for w in words]
    tot = sum(widths) + sp * (len(words) - 1)
    maxw = W - 100
    if tot > maxw:
        k = maxw / tot; size *= k; widths = [w * k for w in widths]; sp *= k; tot = maxw
    y = H * (0.75 if fmt == "v" else 0.885)
    pop = back_out(clamp((T - g["t0"]) / 0.14))
    c.save(); c.translate(W / 2, y); c.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop)
    x = -tot / 2
    cur = 0
    for j, w in enumerate(g["words"]):
        if T >= w["s"] - 0.03: cur = j
    for j, w in enumerate(words):
        colr = "#ffd400" if j == cur else "#ffffff"
        f = skia.Font(FONT_BLACK, size)
        sh = P("#000000", 120, size * 0.22, blur=6)
        c.drawString(w, x + 4, 6, f, sh)
        c.drawString(w, x, 0, f, P(OUTLINE, 255, size * 0.2))
        c.drawString(w, x, 0, f, P(colr))
        x += widths[j] + sp
    c.restore()

def content_rect(W, H, fmt):
    if fmt == "v": return dict(x=70, y=H * 0.22, w=W - 140, h=H * 0.42)
    return dict(x=200, y=H * 0.22, w=W - 400, h=H * 0.54)

def draw_content(c, W, H, T, fmt):
    sh = shot_at(T)
    t = T - sh["t0"]; d = max(sh["t1"] - sh["t0"], 1e-3); u = clamp(t / d)
    p = dict(sh["p"])
    sc = sh["sc"]
    shake = p.get("shake", 0)
    c.save()
    if sc in WORLDS:
        fn, cams = WORLDS[sc]
        b0, b1 = cam_boxes(sh, cams)
        uu = u
        if "piece" in sh:
            j, n = sh["piece"]; uu = (j + u) / n
        e = ease(uu)
        cx, cy, bw, bh = [lerp(a, b, e) for a, b in zip(b0, b1)]
        if sh.get("var"):
            zf = 0.78 if min(bw, bh) > 750 else 0.93
            bw *= zf; bh *= zf
        if fmt == "v":
            bw = max(min(bw, bh * 0.78), bw * 0.58)
            xs = []
            for ch in p.get("chars", []):
                x0 = ch.get("x", 0); x1 = ch.get("x1", x0); xs.append(lerp(x0, x1, ease(u)) + 20 * ch.get("face", 1))
            r = p.get("roach")
            if r and not r.get("hidden") and not r.get("behind"):
                x0 = r.get("x", 0); x1 = r.get("x1", x0); xs.append(lerp(x0, x1, ease(u)) + 120 * r.get("face", 1))
            xs = [x for x in xs if abs(x - cx) < bw * 1.2]
            if xs:
                lo, hi = min(xs), max(xs)
                if hi - lo < bw * 0.8:
                    cx = lerp(cx, (lo + hi) / 2, 0.75)
        s = min(W / bw, H / bh)
        sx = math.sin(T * 47) * shake * 14 + math.sin(T * 13) * shake * 8
        sy = math.cos(T * 41) * shake * 12
        real = sc in REAL
        if real:
            gp = skia.Paint(); gp.setColorFilter(GRADE); c.saveLayer(None, gp)
        c.translate(W / 2 + sx, H / 2 + sy); c.scale(s, s); c.translate(-cx, -cy)
        fn(c, t, u, p)
        if real:
            c.restore()
    else:
        fn = SCREENS[sc]
        R = content_rect(W, H, fmt)
        tt = t
        if "t0" in p: tt = T - p["t0"]
        p["_T"] = T
        if sh.get("var"):
            c.translate(W / 2, H * 0.45); c.scale(1.07, 1.07); c.translate(-W / 2, -H * 0.45)
        fn(c, W, H, tt, u, p, R)
    c.restore()
    # vignette
    p2 = skia.Paint(AntiAlias=True)
    p2.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), max(W, H) * 0.75, [col("#000000", 0), col("#000000", 0), col("#000000", 120)], [0.0, 0.6, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), p2)
    if sc in REAL: post_fx(c, W, H, T)
    if sh["p"].get("hud") and not os.environ.get("NOHUD"):
        hud(c, W, H, fmt, sh["p"]["hud"])
    if not sh.get("nosub"):
        subtitle(c, W, H, T, fmt)

def draw_frame(c, T, fmt):
    if fmt == "v":
        c.clear(col("#000000"))
        draw_content(c, 1080, 1920, T, "v")
        offs = TL["offs"]
        for i, o in enumerate(offs):
            if False:
                k = clamp((T - o) / 0.25) * clamp((o + 2.8 - T) / 0.3)
                c.save(); c.translate(540, 250); s = 0.8 + 0.2 * back_out(clamp((T - o) / 0.3)); c.scale(s, s)
                w = measure(f"PARTE {i+1}/3", 70) + 70
                rect(c, -w / 2, -78, w, 104, "#14161c", int(220 * k), r=52)
                rect(c, -w / 2, -78, w, 104, "#ffd400", int(255 * k), r=52, stroke=5)
                text(c, f"PARTE {i+1}/3", 0, 0, 70, "#ffffff", a=int(255 * k))
                c.restore()
    else:
        # YouTube: picture slightly reduced with a margin so the whole frame stays visible
        c.clear(col("#0c0e13"))
        m = 0.88
        W, H = 1920, 1080
        c.save()
        c.translate(W * (1 - m) / 2, H * (1 - m) / 2); c.scale(m, m)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeWH(W, H), 28, 28)
        c.drawRRect(rr.makeOffset(0, 10) if hasattr(rr, "makeOffset") else rr, P("#000000", 160, blur=20))
        c.clipRRect(rr, True)
        draw_content(c, W, H, T, "h")
        c.restore()
        c.save(); c.translate(W * (1 - m) / 2, H * (1 - m) / 2); c.scale(m, m)
        c.drawRRect(rr, P("#2b3040", 255, 6))
        c.restore()

def render_range(fmt, t_start, t_end, out):
    W, H = fmt_dims(fmt)
    surf = skia.Surface(W, H)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS), out], stdin=subprocess.PIPE)
    f0 = round(t_start * FPS); f1 = round(t_end * FPS)
    for f in range(f0, f1):
        T = f / FPS
        with surf as c:
            draw_frame(c, T, fmt)
        img = surf.makeImageSnapshot()
        arr = img.toarray(colorType=skia.kRGBA_8888_ColorType)
        ff.stdin.write(arr.tobytes())
    ff.stdin.close(); ff.wait()

def still(fmt, T, path, scale=1.0):
    W, H = fmt_dims(fmt)
    surf = skia.Surface(int(W * scale), int(H * scale))
    with surf as c:
        c.scale(scale, scale)
        draw_frame(c, T, fmt)
    surf.makeImageSnapshot().save(path)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "range":
        render_range(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
    elif mode == "still":
        still(sys.argv[2], float(sys.argv[3]), sys.argv[4], float(sys.argv[5]) if len(sys.argv) > 5 else 1.0)
