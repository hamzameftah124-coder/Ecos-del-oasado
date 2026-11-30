import skia, sys, random
from gfx import *
from scenes3 import draw_station
W, H = 1280, 720
def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1, frost=0.6):
    h = KIDS[who]["h"]; x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s); draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0, winter=1, frost=frost); c.restore()
s = skia.Surface(W, H)
with s as c:
    c.save(); c.translate(W / 2, H / 2); c.scale(0.75, 0.75); c.translate(-1700, -300)
    draw_station(c, 1.0, 0.45, dict(bend=1.0, dust=True, collapse=True, dark=0.15))
    c.restore()
    rect(c, 0, 0, W, H, "#000000", 60)
    radial(c, 330, 430, 520, "#ff5a2a", 90)
    bigface(c, "L", 330, 450, 4.6, "scared", (1, -0.6), 1)
    text(c, "IT'S", 1250, 400, 140, "#ffffff", align="right", stroke=26, stroke_color="#000000")
    text(c, "FALLING", 1250, 560, 150, "#ffd400", align="right", stroke=26, stroke_color="#000000")
    rect(c, 1010, 600, 240, 90, "#d8211c", r=20); text(c, "PART 2", 1130, 666, 56, "#ffffff")
s.makeImageSnapshot().save(sys.argv[1])
