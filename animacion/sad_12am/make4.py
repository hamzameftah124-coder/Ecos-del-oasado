# "12 AM" v4: synced to the beat grid (156 BPM, 2 bars per line), cuts every ~1.5s, viral subtitles.
import sys, math, random, subprocess, skia
import make3
from make import W, H, FPS, P, col, clamp, ease, FONT_BLACK
from make3 import s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15

BEAT = 60 / 156.25; LINE = 8 * BEAT; T0 = 0.31   # video t=0 == song 0:12
LYR = ["12 de la noche, estoy despierto escribiendo otro tema",
 "Mira cómo la vida me trata, que a veces da pena",
 "Se me parte el alma si mis hermanas pagan condena",
 "¿Qué vas a saber tú de la nada y del pum?",
 "Mi mente está inquieta, quiero retirarme a los 30",
 "Hay problemas, estate quieto, no quiero que al final te sorprendas",
 "No te controlas si bebes, pasan cosas que no debes",
 "Y luego hablas un bebé como te sacan lo que tú tienes",
 "Un paquete sellado igual que se sella tu boca",
 "Solo hablan de kilo, pero en verdad bufan c*ca",
 "Estate tranquilo que la vida se te aloca",
 "Hablando por internet lo que pasa me provoca",
 "Dinero siempre ha faltado, por eso cuando lo haya nunca va a sobrar"]
# per line: (scene first half, scene second half or None = same scene, closer framing)
PLAN = [(s0, None), (s1, None), (s2, s3), (s4, None), (s5, s6), (s7, None), (s8, None), (s9, None), (s10, None), (s11, None), (s12, None), (s13, None), (s14, s15)]
DUR = T0 + LINE * len(LYR) + 0.5
make3.DURS[4] = LINE  # flash timing in s4 ("pum") at the end of its line
YEL = {"12", "30", "pum?", "Dinero"}

def chunks(line):
    ws = line.split(); out = []; cur = []
    for w in ws:
        if cur and len(" ".join(cur + [w])) > 17: out.append(cur); cur = []
        cur.append(w)
        if w.endswith(",") or w.endswith("?"): out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def subs(c, t):
    k = int((t - T0) // LINE)
    if t < T0 or k >= len(LYR): return
    u = t - T0 - k * LINE; span = LINE - 0.15
    ch = chunks(LYR[k]); tot = sum(len(" ".join(x)) for x in ch); acc = 0
    for x in ch:
        L = len(" ".join(x)); a0 = acc / tot * span; a1 = (acc + L) / tot * span; acc += L
        if a0 <= u < a1 or (x is ch[-1] and u >= a0):
            pop = 1 + 0.18 * math.exp(-(u - a0) * 14)
            f = skia.Font(FONT_BLACK, 84)
            words = [w.upper() for w in x]
            widths = [f.measureText(w + " ") for w in words]; tw = sum(widths) - f.measureText(" ")
            if tw > 980:
                f = skia.Font(FONT_BLACK, 84 * 980 / tw); widths = [f.measureText(w + " ") for w in words]; tw = sum(widths) - f.measureText(" ")
            c.save(); c.translate(540, 380); c.scale(pop, pop)
            xx = -tw / 2
            for w, wd, raw in zip(words, widths, x):
                colr = "#ffd400" if raw in YEL else "#ffffff"
                c.drawString(w, xx, 0, f, P("#000000", 255, 16)); c.drawString(w, xx, 0, f, P(colr))
                xx += wd
            c.restore()
            break

def frame(c, t):
    c.clear(col("#000000"))
    k = min(len(LYR) - 1, max(0, int((t - T0) // LINE)))
    lt = t - T0 - k * LINE; first, second = PLAN[k]
    half = lt >= LINE / 2
    fn = second if (half and second) else first
    st = T0 + k * LINE + (LINE / 2 if half and second else 0)
    if k == 0: st = 0.0
    u = t - st
    z = 1.28 if (half and second is None) else 1.0
    punch = 1 + 0.07 * math.exp(-(lt - (LINE / 2 if half else 0)) * 9)
    a = 255 * clamp((DUR - t) / 0.6)
    c.save(); c.translate(540, 1150); c.scale(z * punch, z * punch); c.translate(-540, -1150)
    fn(c, t, u, a); c.restore()
    rnd = random.Random(int(t * FPS))
    for _ in range(500): c.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), P("#ffffff", 18))
    vg = skia.Paint(AntiAlias=True); vg.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150, [col("#000000", 0), col("#000000", 220)], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), vg)
    subs(c, t)

if __name__ == "__main__":
    out = sys.argv[1]
    if out == "sheet":
        from PIL import Image
        ts = [T0 + k * LINE + d for k in range(len(LYR)) for d in (0.6, LINE / 2 + 0.6)]
        ims = []
        for tt in ts:
            s = skia.Surface(W, H)
            with s as c: frame(c, tt)
            ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((180, 320)))
        sh = Image.new("RGB", (180 * 13, 320 * 2))
        for i, im in enumerate(ims): sh.paste(im, ((i // 2) * 180, (i % 2) * 320))
        sh.save("sheet4.png"); print(round(DUR, 2)); sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    s = skia.Surface(W, H)
    for i in range(int(DUR * FPS)):
        with s as c: frame(c, i / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait(); print("ok")
