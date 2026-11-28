import skia, sys, random, math
from gfx import *
from scenes2 import draw_fcity, draw_market, draw_freezer, icicles
W, H = 1280, 720
OUT = sys.argv[1]

def frost_overlay(c, amt=1.0):
    rnd = random.Random(4)
    for _ in range(int(160 * amt)):
        circle(c, rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(2, 6), "#ffffff", int(rnd.uniform(90, 220)))
    for (x, y) in ((0, 0), (W, 0), (0, H), (W, H)):
        radial(c, x, y, 520, "#e8f6ff", int(170 * amt))

def bigface(c, who, hx, hy, s, expr="scared", look=(1, 0), face=1, frost=1.0):
    h = KIDS[who]["h"]
    x = hx - 20 * h * s * face; y = hy + 355 * h * s
    c.save(); c.translate(x, y); c.scale(s, s)
    draw_kid(c, who, 0, 0, 0.3, "stand", face, expr, look, 1.0, winter=1, frost=frost)
    c.restore()

# A: giant frozen face of Leo + "-60°C"
s = skia.Surface(W, H)
with s as c:
    lin_grad(c, 0, 0, W, H, "#0a3a6a", "#4fb6f0")
    radial(c, 380, 360, 700, "#bfe8ff", 120)
    bigface(c, "L", 340, 400, 5.2, "scared", (1, -0.2), 1, 1.2)
    
    frost_overlay(c, 1.0)
    text(c, "-60°C", 1240, 330, 230, "#ffffff", align="right", stroke=30, stroke_color="#06213d")
    rect(c, 760, 400, 480, 120, "#d8211c", r=24); text(c, "30 DAYS", 1000, 488, 86, "#ffffff")
s.makeImageSnapshot().save(OUT + "_A.png")

# B: freezer door glowing + thermometer, Javier pointing, "WARMEST ROOM?"
s = skia.Surface(W, H)
with s as c:
    c.save(); c.translate(W / 2, H / 2); c.scale(0.9, 0.9); c.translate(-3620, -700)
    draw_market(c, 1.0, 0.5, dict(frost=0.9, dark=0.25, freezer_open=0.85, lights=[("glow", 3720, 740, 700, 1.0)]))
    c.restore()
    radial(c, 760, 380, 420, "#bfe8ff", 140)
    bigface(c, "J", 300, 420, 4.0, "shock", (1, 0), 1, 0.8)
    frost_overlay(c, 0.7)
    text(c, "WARMEST", 1250, 140, 120, "#ffffff", align="right", stroke=24, stroke_color="#000000")
    text(c, "ROOM?", 1250, 270, 120, "#ffd400", align="right", stroke=24, stroke_color="#000000")
    # red arrow to freezer
    poly(c, [(1000, 330), (1060, 330), (1060, 470), (1110, 470), (1030, 560), (950, 470), (1000, 470)], "#ff2a1a")
    poly(c, [(1000, 330), (1060, 330), (1060, 470), (1110, 470), (1030, 560), (950, 470), (1000, 470)], "#000000", stroke=6)
s.makeImageSnapshot().save(OUT + "_B.png")

# C: two huge scared faces in blizzard, "-60°C" only
s = skia.Surface(W, H)
with s as c:
    lin_grad(c, 0, 0, W, H, "#e8f2fa", "#9fc0dc")
    bigface(c, "J", 300, 360, 3.8, "scared", (1, 0), 1, 1.0)
    bigface(c, "L", 700, 420, 3.9, "scared", (-1, 0), -1, 1.0)
    rnd = random.Random(1)
    for _ in range(260): circle(c, rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(3, 10), "#ffffff", int(rnd.uniform(120, 240)))
    text(c, "-60°C", 1260, 200, 170, "#0b4f9a", align="right", stroke=26, stroke_color="#ffffff")
s.makeImageSnapshot().save(OUT + "_C.png")
