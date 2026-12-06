import skia, sys
from gfx import *
from scenes6 import draw_beach, BCAM6, viking
from screens6 import helmet
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0); c.restore()
def bg(c):
    cx, cy, bw, bh = BCAM6["wide"]; k = min(W / bw, H / bh) * 1.3
    c.save(); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx - 300, -cy + 100); draw_beach(c, 1.0, 0.5, dict(ship=2500, fog=0.1)); c.restore()
    rect(c, 0, 0, W, H, "#000000", 70)
mode = sys.argv[1]
s = skia.Surface(W, H)
with s as c:
    bg(c)
    if mode == "B":
        radial(c, 330, 430, 520, "#ff5a2a", 90)
        c.save(); c.translate(1000, 1110); c.scale(1.55, 1.55); viking(c, 0, 0, 1.0, 0.3, -1, "chief", seed=1, expr="shout", axe=True); c.restore()
        bigface(c, "L", 320, 450, 4.6, "shock", (1, -0.2), 1)
        text(c, "WE BECAME", 1250, 120, 112, "#ffffff", align="right", stroke=24, stroke_color="#000000")
        text(c, "VIKING SLAVES", 1250, 245, 112, "#ffd400", align="right", stroke=24, stroke_color="#000000")
    else:
        radial(c, 900, 400, 480, "#ffd400", 70)
        helmet(c, 900, 470, 1.9, True)
        p = skia.Paint(AntiAlias=True, Color=skia.Color(230, 40, 40), StrokeWidth=34, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(680, 230, 1120, 640, p); c.drawLine(1120, 230, 680, 640, p)
        bigface(c, "J", 300, 450, 4.6, "shock", (1, -0.2), 1)
        text(c, "MOVIES LIED", 1250, 120, 112, "#ffd400", align="right", stroke=24, stroke_color="#000000")
s.makeImageSnapshot().save(sys.argv[2])
