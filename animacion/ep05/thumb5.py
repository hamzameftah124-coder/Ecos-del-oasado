import skia, sys
from gfx import *
from scenes5 import draw_arena, CCAM5, draw_lion
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0); c.restore()
s = skia.Surface(W, H)
with s as c:
    cx, cy, bw, bh = CCAM5["wide"]; k = min(W / bw, H / bh) * 1.25
    c.save(); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy + 150); draw_arena(c, 1.0, 0.5, dict(roar=True)); c.restore()
    rect(c, 0, 0, W, H, "#000000", 70)
    radial(c, 330, 430, 520, "#ff5a2a", 90)
    c.save(); c.translate(0, 0); draw_lion(c, 1000, 690, 0.4, -1, 1.05); c.restore()
    bigface(c, "L", 320, 450, 4.6, "scared", (1, -0.2), 1)
    text(c, "7 DAYS IN", 1250, 130, 120, "#ffffff", align="right", stroke=24, stroke_color="#000000")
    text(c, "ANCIENT ROME", 1250, 260, 120, "#ffd400", align="right", stroke=24, stroke_color="#000000")
s.makeImageSnapshot().save(sys.argv[1])
