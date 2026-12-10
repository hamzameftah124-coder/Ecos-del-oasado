# "12 AM" v3: one literal shot per line, fast cuts, no invented text.
import sys, math, random, subprocess, skia
from make import W, H, FPS, P, col, mixc, clamp, lerp, ease, FONT_BLACK, FONT_BOLD, txt, glow, figure, rain, window_city
from make2 import desk, lamp, notebook, frame, thoughts

LINES_ALL = ["12 de la noche, estoy despierto escribiendo otro tema",
 "Mira cómo la vida me trata, que a veces da pena",
 "Se me parte el alma",
 "si mis hermanas pagan condena",
 "¿Qué vas a saber tú de la nada y del pum?",
 "Mi mente está inquieta",
 "quiero retirarme a los 30",
 "Hay problemas, estate quieto, no quiero que al final te sorprendas",
 "No te controlas si bebes, pasan cosas que no debes",
 "Y luego hablas como te sacan lo que tú tienes",
 "Un paquete sellado igual que se sella tu boca",
 "Solo hablan de kilo, pero en verdad bufan coca",
 "Estate tranquilo que la vida se te aloca",
 "Hablando por internet lo que pasa me provoca",
 "END",
 "por eso cuando lo haya nunca va a sobrar",
 "50G son G, no me importa la cantidad, quiero cubrir",
 "¿Qué me vas a contar? Empieza abajo, me gusta remontar"]
LINES = LINES_ALL[:LINES_ALL.index("END")]
CPS = 15.5  # rap speed (chars/second) estimate
DURS = [max(1.4, len(s) / CPS) for s in LINES]
STARTS = [sum(DURS[:i]) for i in range(len(DURS))]
DUR = sum(DURS) + 0.6

def person(c, x, y, s, t, rim, a, face=1, **k):
    figure(c, x, y, s, t, rim=rim, rim_a=a, **k)

def bottle(c, x, y, s, a, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = skia.Path(); p.moveTo(-40, 0); p.lineTo(-40, -150); p.quadTo(-40, -190, -14, -210); p.lineTo(-14, -280); p.lineTo(14, -280); p.lineTo(14, -210); p.quadTo(40, -190, 40, -150); p.lineTo(40, 0); p.close()
    c.drawPath(p, P("#2a5a3a", a * 0.8)); c.drawPath(p, P("#8ad0a0", a, 3)); c.restore()

def wallet(c, x, y, s, a, open_=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-170, -100, 340, 200), 20, 20), P("#3a2618", a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-170, -100, 340, 200), 20, 20), P("#c89060", a, 4))
    if open_ > 0:
        c.drawRect(skia.Rect.MakeXYWH(-150, -100 - 120 * open_, 300, 120 * open_), P("#0a0806", a)); c.drawRect(skia.Rect.MakeXYWH(-150, -100 - 120 * open_, 300, 120 * open_), P("#c89060", a, 3))
    c.restore()

def bill(c, x, y, ang, a):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.drawRect(skia.Rect.MakeXYWH(-90, -45, 180, 90), P("#3a7a4a", a)); c.drawRect(skia.Rect.MakeXYWH(-90, -45, 180, 90), P("#a8e0b0", a, 3)); c.drawCircle(0, 0, 24, P("#a8e0b0", a, 3))
    c.restore()

def hand(c, x, y, s, a, ang=0, rim="#ffffff"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60, -60, 120, 130), 40, 40), P("#0d0d11", a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-60, -60, 120, 130), 40, 40), P(rim, a, 3))
    for k in range(4):
        r = skia.Rect.MakeXYWH(-56 + k * 30, -150, 26, 100); c.drawRRect(skia.RRect.MakeRectXY(r, 13, 13), P("#0d0d11", a)); c.drawRRect(skia.RRect.MakeRectXY(r, 13, 13), P(rim, a, 3))
    c.restore()

BLUE = "#9ab8ff"; WARM = "#ffc890"; RED = "#ff5060"

def s0(c, t, u, a):  # 12 at night, awake, writing
    lamp(c, t, a); figure(c, 470, 1390, 1.1, t, rim=WARM, rim_a=190 * a / 255, head_down=0.55); desk(c, a); notebook(c, t, a, u * 1.6)
    c.drawLine(560, 1560, 610, 1500, P("#cfcfd8", a, 6))
    txt(c, "12:00", 540, 700, 150, "#ff3b4a", a, FONT_BLACK); glow(c, 540, 650, 300, "#ff3040", 45 * a / 255)
def s1(c, t, u, a):  # life treats me, it's a pity
    window_city(c, t, 540, 820, 820, 860, a)
    figure(c, 540, 1500, 1.4, t, rim="#7a96d8", rim_a=170 * a / 255, head_down=0.2 + 0.8 * ease(clamp(u / 1.5)))
def s2(c, t, u, a):  # my soul breaks
    glow(c, 540, 1000, 600, "#ff3040", 50 * a / 255)
    k = ease(clamp((u - 0.3) / 0.6)) * 60
    for side in (-1, 1):
        c.save(); c.translate(540 + side * k, 1000); c.rotate(side * k * 0.15)
        p = skia.Path(); p.moveTo(0, 230)
        if side < 0: p.cubicTo(-300, 20, -200, -230, 0, -90); p.lineTo(-30, 0); p.lineTo(20, 80); p.lineTo(-10, 160); p.close()
        else: p.cubicTo(300, 20, 200, -230, 0, -90); p.lineTo(-30, 0); p.lineTo(20, 80); p.lineTo(-10, 160); p.close()
        c.drawPath(p, P("#1a0608", a)); c.drawPath(p, P(RED, a, 4)); c.restore()
def s3(c, t, u, a):  # sisters in prison
    c.save(); c.translate(540, 1000); z = 1.6 + u * 0.05; c.scale(z, z); c.translate(-540, -1000)
    glow(c, 540, 1000, 700, "#ffb860", 55 * a / 255); frame(c, 540, 1020, a, t, bars=ease(clamp((u - 0.2) / 0.5)), crack=0); c.restore()
def s4(c, t, u, a):  # "la nada": empty void, alone; "pum": a flash
    figure(c, 540, 1300, 0.55 + u * 0.05, t, rim="#c0c0c8", rim_a=150 * a / 255)
    if u > DURS[4] - 0.7: c.drawRect(skia.Rect.MakeWH(W, H), P("#ffffff", 200 * a / 255 * clamp(1 - (u - DURS[4] + 0.7) / 0.35)))
def s5(c, t, u, a):  # restless mind
    glow(c, 540, 1100, 700, "#4a5aa0", 60 * a / 255)
    figure(c, 540, 1420, 1.3, t, rim=BLUE, rim_a=210 * a / 255); thoughts(c, 540, 1420 - 1.3 * 1.3 * 110 - 60, t * 2, a)
def s6(c, t, u, a):  # retire at 30
    glow(c, 540, 900, 600, "#ffd890", 40 * a / 255)
    txt(c, "30", 540, 900, 380, "#ffffff", a * clamp(u / 0.3), FONT_BLACK)
    figure(c, 540, 1560, 1.0, t, rim=WARM, rim_a=180 * a / 255)
def s7(c, t, u, a):  # problems, stay still, don't be surprised
    glow(c, 540, 1200, 700, "#ff3040", 30 * a / 255)
    figure(c, 330, 1450, 1.0, t, rim=BLUE, rim_a=200 * a / 255); figure(c, 800, 1480, 0.95, t + 1, rim="#c0c0c8", rim_a=160 * a / 255)
    c.drawLine(400, 1330, 510, 1180, P(BLUE, a, 30)); c.drawLine(400, 1330, 510, 1180, P("#0d0d11", a, 24))
    hand(c, 520, 1150, 0.9, a, ang=12, rim=BLUE)
def s8(c, t, u, a):  # you don't control yourself when you drink
    ang = math.sin(u * 3) * 0.3 * 25
    bottle(c, 540, 1350, 1.4, a, ang)
    figure(c, 540 + math.sin(u * 2.5) * 30, 1700, 0.9, t, rim="#8ad0a0", rim_a=150 * a / 255)
def s9(c, t, u, a):  # they take what you have
    wallet(c, 540, 1150, 1.4, a)
    hx = 540 + 300 * (1 - ease(clamp(u / 0.8)))
    c.drawLine(hx + 60, 1020, 1200, 1020, P(RED, a, 30)); c.drawLine(hx + 60, 1020, 1200, 1020, P("#0d0d11", a, 24))
    hand(c, hx, 1020, 1.0, a, ang=-90, rim=RED)
def s10(c, t, u, a):  # sealed like your mouth
    figure(c, 540, 1500, 1.6, t, rim=BLUE, rim_a=200 * a / 255, eyes=True)
    k = ease(clamp(u / 0.5)); y = 1500 - 110 * 1.6 * 1.3 + 70
    c.save(); c.translate(540, y); c.rotate(-8)
    c.drawRect(skia.Rect.MakeXYWH(-140 * k, -26, 280 * k, 52), P("#d8d0b8", a)); c.restore()
def s11(c, t, u, a):  # neutral: figure turning away in the dark
    figure(c, 540, 1500, 1.3, t, rim="#606070", rim_a=140 * a / 255, back=True)
def s12(c, t, u, a):  # life goes crazy: spinning
    c.save(); c.translate(540, 1250); c.rotate(math.sin(u * 4) * 25); c.translate(-540, -1250)
    figure(c, 540, 1450, 1.1, t, rim=BLUE, rim_a=200 * a / 255); c.restore()
    thoughts(c, 540, 1050, t * 3, a)
def s13(c, t, u, a):  # talking on the internet provokes me
    px, py = 540, 1050
    glow(c, px, py, 600, "#5a8cff", 60 * a / 255)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 230, py - 420, 460, 840), 50, 50), P("#16181e", a))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 205, py - 390, 410, 780), 34, 34), P("#d8e4ff", a * 0.9))
    n = int(clamp(u / 1.6) * 7) + 1
    for k in range(n):
        yy = py - 340 + k * 105
        c.drawCircle(px - 160, yy + 30, 28, P("#8a96b0", a)); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 115, yy, 280 - (k % 3) * 50, 60), 20, 20), P("#b0bcd8", a))
def s14(c, t, u, a):  # money has always been missing
    wallet(c, 540, 1150, 1.4, a, open_=ease(clamp(u / 0.5)))
    for k in range(3): c.drawCircle(470 + k * 70, 1170 + 60 * ease(clamp((u - 0.5) / 0.5)) * (k % 2), 0.1, P("#000000", 0))
def s15(c, t, u, a):  # when there is, it'll never be enough: bills falling
    rnd = random.Random(2)
    for k in range(14):
        x = rnd.uniform(150, 930); y = -100 + ((u * 500 + rnd.uniform(0, 1900)) % 2000); bill(c, x, y, rnd.uniform(-40, 40) + u * 30, a)
def s16(c, t, u, a):  # 50G
    for k in range(int(clamp(u / 1.2) * 10) + 1): bill(c, 540, 1450 - k * 26, (k % 2) * 4 - 2, a)
    txt(c, "50G", 540, 800, 220, "#a8e0b0", a * clamp(u / 0.3), FONT_BLACK)
def s17(c, t, u, a):  # starts from the bottom, climbs back up
    for k in range(7): c.drawRect(skia.Rect.MakeXYWH(100 + k * 130, 1700 - k * 150, 140, 220 + k * 150), P("#15161b", a)); c.drawLine(100 + k * 130, 1700 - k * 150, 240 + k * 130, 1700 - k * 150, P(WARM, a, 4))
    k = clamp(u / (DURS[17] - 0.3)) * 6; i = int(k); f = k - i
    x = 170 + (i + f) * 130; y = 1700 - (i + ease(f)) * 150
    figure(c, x, y - 10, 0.45, t, rim=WARM, rim_a=230 * a / 255)
    glow(c, 960, 700, 400, "#ffd890", 60 * a / 255 * clamp(u / 2))

SC = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]

def scene3(c, t):
    c.clear(col("#000000"))
    i = max(j for j in range(len(STARTS)) if STARTS[j] <= t) if t < STARTS[-1] + DURS[-1] else len(SC) - 1
    u = t - STARTS[i]; d = DURS[i]
    a = 255 * clamp((d + 0.6 - u) / 0.6) if i == len(SC) - 1 else 255
    punch = 1 + 0.06 * math.exp(-u * 8)  # quick zoom punch on each cut
    c.save(); c.translate(W / 2, H / 2); c.scale(punch, punch); c.translate(-W / 2, -H / 2)
    SC[i](c, t, u, a); c.restore()
    rnd = random.Random(int(t * FPS))
    for _ in range(500): c.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), P("#ffffff", 18))
    vg = skia.Paint(AntiAlias=True); vg.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150, [col("#000000", 0), col("#000000", 220)], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), vg)

if __name__ == "__main__":
    out = sys.argv[1]
    if out == "sheet":
        from PIL import Image
        ims = []
        for i in range(len(SC)):
            s = skia.Surface(W, H)
            with s as c: scene3(c, STARTS[i] + DURS[i] * 0.7)
            ims.append(Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[:, :, :3]).resize((216, 384)))
        sh = Image.new("RGB", (216 * 7, 384 * 2))
        for i, im in enumerate(ims): sh.paste(im, ((i % 7) * 216, (i // 7) * 384))
        sh.save("sheet3.png"); print([round(x, 1) for x in STARTS], round(DUR, 1)); sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    s = skia.Surface(W, H)
    for i in range(int(DUR * FPS)):
        with s as c: scene3(c, i / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait(); print("ok")
