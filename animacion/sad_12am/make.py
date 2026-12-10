# Lonely "12 AM" short: black, half-body monigote, rain, phone, streetlamp. Silent (song added in the Shorts app).
import sys, math, random, subprocess, skia
sys.path.insert(0, "../ep8b")
from gfx import P, col, mixc, clamp, lerp, ease, FONT_BLACK, FONT_BOLD
W, H, FPS, DUR = 1080, 1920, 30, 25.0
LIGHT = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/montserrat/Montserrat-Light.otf") or FONT_BOLD

def txt(c, s, x, y, size, color="#ffffff", a=255, font=None, spacing=0):
    f = skia.Font(font or FONT_BOLD, size); w = f.measureText(s)
    c.drawString(s, x - w / 2, y, f, P(color, int(a)))

def glow(c, x, y, r, color, a):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(color, int(a)), col(color, 0)]))
    c.drawCircle(x, y, r, p)

def figure(c, x, y, s, t, rim="#9ab8ff", rim_a=200, head_down=0.0, back=False, eyes=True):
    """half-body monigote: shoulders + head, dark fill, thin rim light"""
    breath = math.sin(t * 1.3) * 4
    c.save(); c.translate(x, y + breath * 0.3); c.scale(s, s)
    body = skia.Path(); body.moveTo(-210, 420); body.cubicTo(-215, 120, -150, 40, 0, 40 - breath); body.cubicTo(150, 40, 215, 120, 210, 420); body.close()
    c.drawPath(body, P("#0b0b0e")); c.drawPath(body, P(rim, rim_a, 3))
    c.drawRect(skia.Rect.MakeLTRB(-38, -10, 38, 60), P("#0b0b0e"))
    hy = -110 + head_down * 40; ang = head_down * 14
    c.save(); c.translate(0, hy); c.rotate(ang)
    c.drawCircle(0, 0, 120, P("#0d0d11")); c.drawCircle(0, 0, 120, P(rim, rim_a, 3))
    if eyes and not back:
        bl = 1.0
        ph = t % 4.3
        if ph < 0.12: bl = 0.1
        for ex in (-40, 40):
            c.drawOval(skia.Rect.MakeXYWH(ex - 9, 4 + head_down * 18 - 12 * bl, 18, 24 * bl), P("#e8ecf4", 230))
    c.restore(); c.restore()

def rain(c, t, x0, x1, y0, y1, n, a, seed=1, light=None):
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(x0, x1); sp = rnd.uniform(1400, 2000); ph = rnd.uniform(0, 1)
        y = y0 + ((ph + t * sp / (y1 - y0)) % 1) * (y1 - y0); L = rnd.uniform(30, 60)
        aa = a
        if light:
            lx, ly, lr = light; d = math.hypot(x - lx, y - ly); aa = a * clamp(1 - d / lr)
        if aa > 3: c.drawLine(x, y, x - 6, y + L, P("#c8d4ff", int(aa), 2))

def window_city(c, t, cx, cy, w, h, a=255):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h))
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), P("#05070f", a))
    rnd = random.Random(4)
    for k in range(14):
        bx = cx - w / 2 + k * w / 13 + rnd.uniform(-20, 20); bh = rnd.uniform(h * 0.2, h * 0.6); bw = rnd.uniform(60, 120)
        c.drawRect(skia.Rect.MakeXYWH(bx, cy + h / 2 - bh, bw, bh), P("#0c0f18", a))
        for _ in range(int(bh / 40)):
            if rnd.random() < 0.35:
                wx = bx + rnd.uniform(8, bw - 16); wy = cy + h / 2 - rnd.uniform(10, bh - 10)
                on = 0.6 + 0.4 * math.sin(t * 0.7 + wx)
                c.drawRect(skia.Rect.MakeXYWH(wx, wy, 8, 10), P("#ffcf7a", int(140 * on * a / 255)))
    rain(c, t, cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2, 70, 60 * a / 255, 3)
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h), P("#1a1c24", a, 14))
    c.drawLine(cx, cy - h / 2, cx, cy + h / 2, P("#1a1c24", a, 10)); c.drawLine(cx - w / 2, cy, cx + w / 2, cy, P("#1a1c24", a, 10))

def clock(c, x, y, t, a=255):
    s = "11:59" if t < 2.6 else "12:00"
    flick = 1.0 if t < 2.6 or t > 2.9 else (0.2 if int(t * 30) % 2 else 1)
    glow(c, x, y - 40, 260, "#ff3040", 40 * flick * a / 255)
    txt(c, s, x, y, 150, "#ff3b4a", 255 * flick * a / 255, FONT_BLACK)
    if t > 2.6: txt(c, "AM", x + 230, y - 70, 44, "#ff3b4a", 200 * a / 255, FONT_BLACK)

def scene(c, t):
    c.clear(col("#000000"))
    # 0-7: room, window + clock, figure sitting from behind-ish
    if t < 7.4:
        a = 255 * clamp(t / 1.2) * clamp((7.4 - t) / 0.4)
        z = 1 + t * 0.012
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        window_city(c, t, 540, 740, 700, 640, a)
        glow(c, 540, 740, 600, "#3a5aa0", 50 * a / 255)
        clock(c, 540, 1230, t, a)
        figure(c, 540, 1690, 1.25, t, rim="#7a96d8", rim_a=150 * a / 255, back=True)
        c.restore()
    # 7.4-13.6: phone close-up lighting face from below
    elif t < 13.6:
        u = t - 7.4; a = 255 * clamp(u / 0.5) * clamp((13.6 - t) / 0.4)
        hd = ease(clamp((u - 3.2) / 1.5)) * 0.9
        glow(c, 540, 1500, 700, "#5a8cff", 70 * a / 255)
        figure(c, 540, 1180, 1.5, t, rim="#8ab4ff", rim_a=230 * a / 255, head_down=0.35 + hd)
        # phone
        px, py = 540, 1560
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 130, py - 230, 260, 460), 34, 34), P("#16181e", a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 115, py - 210, 230, 420), 24, 24), P("#c8dcff", 0.9 * a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 95, py - 120, 170, 60), 22, 22), P("#4a7ae0", a))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 95, py - 40, 120, 60), 22, 22), P("#4a7ae0", a))
        txt(c, "Visto 23:12", px + 30, py + 60, 26, "#4a5870", a)
        if u > 2.0 and int(u * 2) % 2 == 0: c.drawRect(skia.Rect.MakeXYWH(px - 95, py + 120, 4, 40), P("#4a5870", a))
        glow(c, px, py - 240, 300, "#bcd4ff", 50 * a / 255)
    # 13.6-20: under a streetlamp in the rain
    elif t < 20.0:
        u = t - 13.6; a = 255 * clamp(u / 0.6) * clamp((20.0 - t) / 0.5)
        z = 1 + u * 0.02
        c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
        lx, ly = 700, 420
        c.drawLine(760, 420, 760, 1920, P("#15161b", a, 18)); c.drawLine(700, 420, 760, 420, P("#15161b", a, 14))
        cone = skia.Path(); cone.moveTo(670, 430); cone.lineTo(250, 1800); cone.lineTo(1050, 1800); cone.lineTo(730, 430); cone.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 430), skia.Point(0, 1800)], [col("#ffd890", int(70 * a / 255)), col("#ffd890", 0)])); c.drawPath(cone, pg)
        glow(c, lx, ly + 20, 120, "#fff0c0", 200 * a / 255)
        rain(c, u, 250, 1050, 400, 1900, 220, 160 * a / 255, 7, light=(650, 1100, 800))
        c.drawOval(skia.Rect.MakeXYWH(300, 1720, 600, 70), P("#ffd890", int(30 * a / 255)))
        figure(c, 600, 1250, 1.05, t, rim="#ffd890", rim_a=210 * a / 255, head_down=0.6)
        c.restore()
    # 20-25: back at the window, slow fade to black, "12 AM"
    else:
        u = t - 20.0; a = 255 * clamp(u / 0.6) * clamp((25.0 - t) / 1.6)
        window_city(c, t, 540, 760, 900, 820, a)
        figure(c, 540, 1720, 1.35, t, rim="#7a96d8", rim_a=150 * a / 255, back=True, head_down=0.3)
        txt(c, "12 AM", 540, 1290, 72, "#ff3b4a", a * clamp((u - 1.0) / 1.0), FONT_BLACK)
    # top hook line (original text, not song lyrics)
    ha = 255 * clamp((t - 0.6) / 0.8) * clamp((24.2 - t) / 0.8)
    txt(c, "son las 12", 540, 230, 70, "#ffffff", ha, FONT_BOLD)
    txt(c, "y nadie pregunta por ti", 540, 310, 58, "#ffffff", ha * 0.85, LIGHT)
    # film grain + vignette
    rnd = random.Random(int(t * FPS))
    for _ in range(500): c.drawPoint(rnd.uniform(0, W), rnd.uniform(0, H), P("#ffffff", 18))
    vg = skia.Paint(AntiAlias=True); vg.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150, [col("#000000", 0), col("#000000", 220)], [0.55, 1.0]))
    c.drawRect(skia.Rect.MakeWH(W, H), vg)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:  # stills
        for tt in sys.argv[2:]:
            s = skia.Surface(W, H)
            with s as c: scene(c, float(tt))
            s.makeImageSnapshot().save(f"still_{tt}.png")
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    s = skia.Surface(W, H)
    for i in range(int(DUR * FPS)):
        with s as c: scene(c, i / FPS)
        ff.stdin.write(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close(); ff.wait(); print("ok")
