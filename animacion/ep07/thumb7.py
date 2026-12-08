import skia, sys
from gfx import *
from scenes7 import draw_rice, RCAM, jp
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0); c.restore()
s = skia.Surface(W, H)
with s as c:
    cx, cy, bw, bh = RCAM["wide"]; k = min(W / bw, H / bh) * 1.5
    c.save(); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx - 200, -cy + 120); draw_rice(c, 1.0, 0.5, dict(proc=dict(x=2300, walk=False, n=3), warm=0.4)); c.restore()
    rect(c, 0, 0, W, H, "#000000", 70)
    radial(c, 300, 520, 480, "#ff5a2a", 90)
    c.save(); c.translate(1000, 1190); c.scale(1.95, 1.95); jp(c, 0, 0, 1.0, 0.3, -1, "lord", seed=3, expr="angry", hand_sword=1.0); c.restore()
    bigface(c, "L", 300, 560, 3.7, "scared", (1, -0.3), 1)
    text(c, "HE FORGOT", 40, 110, 104, "#ffffff", align="left", stroke=24, stroke_color="#000000")
    text(c, "TO BOW...", 40, 225, 112, "#ffd400", align="left", stroke=24, stroke_color="#000000")
s.makeImageSnapshot().save(sys.argv[1])
