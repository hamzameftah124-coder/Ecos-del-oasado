import skia, sys
from gfx import *
from scenes4 import draw_metro4
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0, winter=1); c.restore()
s = skia.Surface(W, H)
with s as c:
    c.save(); c.translate(W / 2, H / 2); c.scale(0.7, 0.7); c.translate(-500, -650)
    draw_metro4(c, 1.0, 0.5, dict(dark=0.3, falls=True, flood=300, crowd=0.6))
    c.restore()
    bigface(c, "L", 360, 330, 4.2, "scared", (1, -0.3), 1)
    for k in range(12):
        x = (k * 110) % W
        path = skia.Path(); path.moveTo(x, 560); path.quadTo(x + 30, 540, x + 60, 560); path.quadTo(x + 90, 580, x + 120, 560)
        c.drawPath(path, P("#cfe2ee", 220, 8))
    rect(c, 0, 560, W, 160, "#3a6a82", 170)
    radial(c, 1000, 260, 420, "#3aa0ff", 80)
    text(c, "THE", 1250, 190, 110, "#ffffff", align="right", stroke=22, stroke_color="#000000")
    text(c, "FLOOD", 1250, 330, 150, "#7fd0ff", align="right", stroke=26, stroke_color="#000000")
    rect(c, 1010, 380, 240, 90, "#d8211c", r=20); text(c, "PART 3", 1130, 446, 56, "#ffffff")
s.makeImageSnapshot().save(sys.argv[1])
