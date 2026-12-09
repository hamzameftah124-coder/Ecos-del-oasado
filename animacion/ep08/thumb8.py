import skia, sys
from gfx import *
from scenes8 import draw_giza, DCAM, pyramid
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0); c.restore()
s = skia.Surface(W, H)
with s as c:
    lin_grad(c, 0, 0, W, H, "#3a2e22", "#120c08")
    for k in range(12):
        y = k * 64; line(c, 0, y, W, y, "#0e0a06", 3)
        for j in range(12): line(c, j * 120 + (k % 2) * 60, y, j * 120 + (k % 2) * 60, y + 64, "#0e0a06", 2)
    # bright exit far away with the desert
    c.save(); c.clipRect(skia.Rect.MakeXYWH(930, 420, 260, 300))
    lin_grad(c, 930, 420, 260, 300, "#bfe0f4", "#ffe6b0"); rect(c, 930, 640, 260, 80, "#e8c890")
    pyramid(c, 1060, 650, 120, 115, 1.0, scaff=False); c.restore()
    rect(c, 930, 420, 260, 300, "#000000", stroke=8)
    radial(c, 1060, 600, 380, "#fff0c0", 70)
    # granite block sliding down
    g = skia.Paint(AntiAlias=True); g.setShader(skia.GradientShader.MakeLinear([skia.Point(340, 0), skia.Point(620, 0)], [col("#c05a50"), col("#7a2a26")]))
    c.drawRect(skia.Rect.MakeLTRB(340, -40, 620, 420), g)
    import random; rnd = random.Random(3)
    for _ in range(260): circle(c, rnd.uniform(345, 615), rnd.uniform(-30, 415), rnd.uniform(1.5, 4), rnd.choice(["#f0d0c0", "#2a1010", "#e8b0a0"]), 170)
    rect(c, 340, -40, 280, 460, "#000000", stroke=7)
    for k in range(6): line(c, 360 + k * 50, -40, 360 + k * 50, -10, "#ffffff", 4, 120)
    for _ in range(40): circle(c, rnd.uniform(320, 640), rnd.uniform(420, 520), rnd.uniform(2, 7), "#d8b890", 160)
    radial(c, 260, 520, 460, "#ffa030", 140)
    bigface(c, "L", 250, 560, 3.6, "scared", (1, -0.4), 1)
    oval(c, 520, 700, 60, 18, "#8a5030"); radial(c, 540, 660, 130, "#ffd060", 200)
    text(c, "TRAPPED", 1255, 115, 120, "#ffffff", align="right", stroke=24, stroke_color="#000000")
    text(c, "INSIDE THE", 1255, 205, 80, "#ffffff", align="right", stroke=20, stroke_color="#000000")
    text(c, "PYRAMID", 1255, 310, 120, "#ffd400", align="right", stroke=24, stroke_color="#000000")
    path = skia.Path(); path.moveTo(760, 420); path.quadTo(720, 340, 680, 340); c.drawPath(path, P("#000000", 255, 22)); c.drawPath(path, P("#ff3a2a", 255, 12))
    poly(c, [(668, 310), (668, 370), (632, 340)], "#ff3a2a"); poly(c, [(668, 310), (668, 370), (632, 340)], "#000000", stroke=4)
s.makeImageSnapshot().save(sys.argv[1])
