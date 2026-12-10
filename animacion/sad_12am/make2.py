# "12 AM" v2: follows the first verse (writing at midnight -> life hurts -> sisters locked up -> restless mind -> street at night)
import sys, math, random, subprocess, skia
from make import *

def desk(c, a):
    c.drawRect(skia.Rect.MakeLTRB(0, 1500, W, 1920), P("#0e0c0a", a))
    c.drawLine(0, 1500, W, 1500, P("#3a2c1c", a, 4))

def lamp(c, t, a):
    glow(c, 860, 1180, 760, "#ffb860", 70 * a / 255)
    c.drawLine(900, 1500, 900, 1150, P("#1c1a18", a, 14)); c.drawLine(900, 1150, 780, 1060, P("#1c1a18", a, 12))
    p = skia.Path(); p.moveTo(700, 1060); p.lineTo(860, 1060); p.lineTo(820, 980); p.lineTo(740, 980); p.close(); c.drawPath(p, P("#24201c", a))
    glow(c, 780, 1075, 70, "#fff0c0", 230 * a / 255)

def notebook(c, t, a, write_t):
    c.save(); c.translate(440, 1600); c.rotate(-6)
    c.drawRect(skia.Rect.MakeXYWH(-230, -90, 460, 260), P("#e8e2d4", a * 0.9))
    c.drawLine(0, -90, 0, 170, P("#b8b0a0", a, 2))
    n = clamp(write_t / 3.5) * 9
    for i in range(int(n) + 1):
        L = (n - i) if i == int(n) else 1
        if L <= 0: continue
        y = -60 + i * 26; x0 = -210 if i < 5 else 20; x1 = x0 + 180 * clamp(L)
        rnd = random.Random(i); path = skia.Path(); path.moveTo(x0, y)
        xx = x0
        while xx < x1:
            xx += 12; path.lineTo(xx, y + rnd.uniform(-5, 5))
        c.drawPath(path, P("#2a2a40", a, 2))
    c.restore()

def frame(c, x, y, a, t, bars=0.0, crack=0.0):
    c.drawRect(skia.Rect.MakeXYWH(x - 170, y - 220, 340, 400), P("#2a2018", a))
    c.drawRect(skia.Rect.MakeXYWH(x - 145, y - 195, 290, 350), P("#cfc6b4", a * 0.85))
    for k, dx in enumerate((-60, 60)):  # two sisters
        c.drawCircle(x + dx, y - 50, 42, P("#3a3530", a)); c.drawPath(skia.Path().addRect(skia.Rect.MakeXYWH(x + dx - 50, y - 50, 100, 70)), P("#3a3530", a))
        p = skia.Path(); p.moveTo(x + dx - 70, y + 155); p.quadTo(x + dx - 70, y + 10, x + dx, y + 10); p.quadTo(x + dx + 70, y + 10, x + dx + 70, y + 155); p.close(); c.drawPath(p, P("#3a3530", a))
    if bars > 0:
        for k in range(6):
            bx = x - 145 + 25 + k * 50
            c.drawRect(skia.Rect.MakeXYWH(bx, y - 195 - 350 * (1 - bars), 14, 350), P("#000000", 200 * a / 255 * bars))
        c.drawRect(skia.Rect.MakeXYWH(x - 145, y - 195, 290, 350), P("#000000", 80 * bars * a / 255))
    if crack > 0:
        rnd = random.Random(5); p = skia.Path(); px, py = x + 40, y - 120; p.moveTo(px, py)
        for k in range(int(10 * crack)):
            px += rnd.uniform(-40, 30); py += 32; p.lineTo(px, py)
        c.drawPath(p, P("#ffffff", 200 * a / 255, 2.5))

def thoughts(c, cx, cy, t, a):
    for k in range(5):
        rnd = random.Random(k); p = skia.Path(); r0 = 40 + k * 26
        for i in range(60):
            ang = i * 0.35 + t * (0.6 + k * 0.15) * (1 if k % 2 else -1)
            r = r0 + 14 * math.sin(i * 0.7 + t * 2 + k)
            x = cx + math.cos(ang) * r * 1.4; y = cy + math.sin(ang) * r * 0.6
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        c.drawPath(p, P("#d8dcff", 90 * a / 255, 2))

def police(c, t, a):
    ph = (t * 2.2) % 1
    glow(c, 150, 1700, 900, "#2a50ff", (150 if ph < 0.5 else 30) * a / 255)
    glow(c, 930, 1700, 900, "#ff2a3a", (30 if ph < 0.5 else 150) * a / 255)

def scene2(c, t):
    c.clear(col("#000000"))
    if t < 4.6:  # 12 at night, awake, writing
        a = 255 * clamp(t / 0.6) * clamp((4.6 - t) / 0.3)
        lamp(c, t, a); figure(c, 470, 1390, 1.1, t, rim="#ffc890", rim_a=190 * a / 255, head_down=0.55)
        desk(c, a); notebook(c, t, a, t)
        c.drawLine(560, 1560, 610, 1500, P("#cfcfd8", a, 6))
        clock(c, 830, 1820, 3.0, a * 0.8) if False else None
        txt(c, "12:00", 840, 1800, 70, "#ff3b4a", a, FONT_BLACK); glow(c, 840, 1780, 160, "#ff3040", 40 * a / 255)
    elif t < 8.6:  # life hurts: head down, rain window
        u = t - 4.6; a = 255 * clamp(u / 0.4) * clamp((8.6 - t) / 0.3)
        window_city(c, t, 540, 820, 820, 860, a)
        figure(c, 540, 1500, 1.4, t, rim="#7a96d8", rim_a=170 * a / 255, head_down=0.2 + 0.8 * ease(clamp(u / 2.5)))
    elif t < 13.2:  # sisters locked up: photo, bars fall, glass cracks
        u = t - 8.6; a = 255 * clamp(u / 0.4) * clamp((13.2 - t) / 0.3)
        z = 1.6 + u * 0.05
        c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000)
        glow(c, 540, 1000, 700, "#ffb860", 55 * a / 255)
        frame(c, 540, 1020, a, t, bars=ease(clamp((u - 1.0) / 0.6)), crack=clamp((u - 2.6) / 0.5))
        c.restore()
    elif t < 19.2:  # restless mind, wants out by 30
        u = t - 13.2; a = 255 * clamp(u / 0.4) * clamp((19.2 - t) / 0.3)
        glow(c, 540, 1100, 700, "#4a5aa0", 60 * a / 255)
        figure(c, 540, 1420, 1.3, t, rim="#9ab8ff", rim_a=210 * a / 255, head_down=0.1)
        thoughts(c, 540, 1420 - 1.3 * 1.3 * 110 - 60, t, a)
        txt(c, "30", 540, 860, 150, "#ffffff", a * 0.25 * clamp((u - 2.0) / 1.0), FONT_BLACK)
    else:  # street at night, police lights from the corner, fade
        u = t - 19.2; a = 255 * clamp(u / 0.5) * clamp((25.0 - t) / 1.4)
        police(c, t, a)
        c.drawRect(skia.Rect.MakeXYWH(300, 700, 480, 1220), P("#07070a", a)); c.drawRect(skia.Rect.MakeXYWH(300, 700, 480, 1220), P("#2a2a34", a, 6))
        figure(c, 540, 1560, 1.15, t, rim="#c0c8ff", rim_a=170 * a / 255, head_down=0.4)
        txt(c, "12 AM", 540, 600, 72, "#ff3b4a", a * clamp((u - 1.5) / 1.0), FONT_BLACK)
    ha = 255 * clamp((t - 0.4) / 0.8) * clamp((24.2 - t) / 0.8)
    txt(c, "cuando todos duermen", 540, 230, 64, "#ffffff", ha, FONT_BOLD)
    txt(c, "tu cabeza no para", 540, 310, 56, "#ffffff", ha * 0.85, LIGHT)
    rnd = random.Random(int(t * FPS))
    for _ in range(500): c.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), P("#ffffff", 18))
    vg = skia.Paint(AntiAlias=True); vg.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150, [col("#000000", 0), col("#000000", 220)], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), vg)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for tt in sys.argv[2:]:
            s = skia.Surface(W, H)
            with s as c: scene2(c, float(tt))
            s.makeImageSnapshot().save(f"st2_{tt}.png")
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    s = skia.Surface(W, H)
    for i in range(int(DUR * FPS)):
        with s as c: scene2(c, i / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait(); print("ok")
