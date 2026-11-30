import math, random, skia
from gfx import *
from screens import paper_bg, header, fit, label, check, cross
from screens2 import bar

def f_snowwater(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "1 METER OF SNOW =", t)
    c.save(); fit(c, R)
    rect(c, 180, 100, 200, 500, "#eef4fa"); rect(c, 180, 100, 200, 500, OUTLINE, stroke=6); text(c, "1 m", 280, 360, 60, "#2a4fb0")
    k = ease(clamp((t - 0.6) / 1.2))
    rect(c, 620, 600 - 150 * k, 200, 150 * k, "#4aa8e8"); rect(c, 620, 100, 200, 500, OUTLINE, stroke=6)
    text(c, "→", 500, 380, 90, "#2b2f3a")
    text(c, "10-30 cm", 720, 420, 56, "#2a6fb0", a=int(255 * k))
    text(c, "OF WATER", 720, 480, 40, "#2a6fb0", font=FONT_BOLD, a=int(255 * k))
    c.restore()

def f_floodforce(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "MOVING WATER", t)
    c.save(); fit(c, R)
    for i, (h, lab, what) in enumerate(((15, "15 cm", "KNOCKS YOU DOWN"), (60, "60 cm", "CARRIES A CAR"))):
        x = 250 + i * 500; k = clamp((t - 0.3 - i * 0.8) * 2)
        rect(c, x - 200, 560 - h * 4.5, 400, h * 4.5, "#4aa8e8", int(220 * k)); rect(c, x - 200, 140, 400, 420, OUTLINE, stroke=5)
        if i == 0:
            c.save(); c.translate(x - 40, 560); c.rotate(-30 * k); c.scale(0.9, 0.9); draw_kid(c, "L", 0, 0, t, "stand", 1, "scared", (1, 0), 1.0, winter=1); c.restore()
        else:
            c.save(); c.translate(x, 470 - 40 * k); c.rotate(-15 * k); draw_car(c, 0, 0, 0.7, "#c4544a", False); c.restore()
        text(c, lab, x, 120, 56, "#e0523a"); label(c, what, x, 650, 38)
    c.restore()

def draw_car(c, x, y, s, colr, door_open):
    from scenes import draw_car as dc
    dc(c, x, y, s, colr, door_open)

def f_current(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "IF THE CURRENT TAKES YOU", t)
    c.save(); fit(c, R)
    rect(c, 60, 120, 880, 460, "#7fb6e0", 160); rect(c, 60, 120, 880, 460, OUTLINE, stroke=5)
    for k in range(6):
        xx = 100 + ((t * 120 + k * 160) % 840); line(c, xx, 200 + k * 60, xx + 80, 200 + k * 60, "#ffffff", 6, 180)
    text(c, "→ CURRENT →", 500, 170, 40, "#2a4fb0", font=FONT_BOLD)
    c.save(); c.translate(lerp(300, 620, clamp(t / 3)), lerp(450, 300, clamp(t / 3))); c.rotate(-90 - 20); c.scale(0.55, 0.55)
    draw_kid(c, "L", 0, 0, t, "stand", 1, "determined", (0, -1), 1.0, winter=1); c.restore()
    line(c, 300, 450, 700, 250, "#e0523a", 6)
    label(c, "FEET FIRST", 250, 640, 36); label(c, "SWIM DIAGONALLY", 720, 640, 36)
    cross(c, 860, 520, clamp((t - 1.5) * 3), 34); text(c, "←", 800, 540, 60, "#e0523a", a=int(255 * clamp((t - 1.5) * 3)))
    c.restore()

def f_manhole(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "INVISIBLE HOLES", t)
    c.save(); fit(c, R)
    rect(c, 60, 300, 880, 300, "#7a6a4a", 220); rect(c, 60, 300, 880, 300, OUTLINE, stroke=5)
    oval(c, 500, 600, 110, 30, "#0a0c10")
    rect(c, 470, 300, 60, 300, "#0a0c10", 120)
    k = clamp(t / 2)
    line(c, lerp(200, 430, k), 120, lerp(260, 500, k), 590, "#8a939e", 12)
    text(c, "TEST EVERY STEP", 500, 690, 44, "#e0523a", a=int(255 * clamp((t - 1) * 2)))
    c.restore()

def f_dirty(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "FLOODWATER IS NEVER CLEAN", t)
    c.save(); fit(c, R)
    items = [("BACTERIA", "#6ac46a"), ("FUEL", "#3a3a3a"), ("CHEMICALS", "#9b6be0")]
    for i, (s, colr) in enumerate(items):
        k = back_out(clamp((t - 0.3 - i * 0.5) * 3))
        if k <= 0: continue
        x = 200 + i * 300
        c.save(); c.translate(x, 260); c.scale(k, k); circle(c, 0, 0, 90, "#ffffff"); circle(c, 0, 0, 90, OUTLINE, stroke=6)
        for j in range(6): circle(c, math.cos(j + t) * 40, math.sin(j * 2 + t) * 40, 14, colr)
        c.restore(); label(c, s, x, 400, 36)
    k2 = clamp((t - 1.8) * 3)
    if k2 > 0:
        rect(c, 120, 470, 760, 120, "#e0523a", int(230 * k2), r=20)
        text(c, "BOIL EVERY DROP", 500, 548, 54, "#ffffff", a=int(255 * k2))
    c.restore()

def f_icejam(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ICE JAM", t)
    c.save(); fit(c, R)
    rect(c, 60, 260, 880, 220, "#4aa8e8", 180)
    rnd = random.Random(2)
    k = clamp(t / 1.5)
    for j in range(12):
        x = lerp(80, 560, k) + (j % 4) * 50; y = 280 + (j // 4) * 60
        rect(c, x, y, 70, 40, "#eef4fa"); rect(c, x, y, 70, 40, OUTLINE, stroke=3)
    rect(c, 600, 200, 40, 320, "#5a5f6e")
    if t > 1.5:
        h = 120 * clamp((t - 1.5) / 1.5)
        rect(c, 60, 260 - h, 540, h, "#4aa8e8", 140)
        text(c, "WATER BACKS UP", 330, 200 - h * 0.3, 40, "#e0523a")
    text(c, "BRIDGE", 620, 560, 32, "#2b2f3a", font=FONT_BOLD)
    c.restore()

def forecast(c, W, H, t, u, p, R):
    lin_grad(c, 0, 0, W, H, "#3a1a0a", "#c0501a")
    radial(c, W / 2, H * 0.42, max(W, H) * 0.5, "#ffb43c", 120)
    s = min(W, H) / 1080
    k = back_out(clamp(t * 2))
    c.save(); c.translate(W / 2, H * 0.45); c.scale(k * s, k * s)
    circle(c, 0, -160, 110, "#ffd65a")
    for a in range(12):
        ang = a / 12 * math.tau + t
        line(c, math.cos(ang) * 140, -160 + math.sin(ang) * 140, math.cos(ang) * 190, -160 + math.sin(ang) * 190, "#ffd65a", 12)
    text(c, "50°C", 0, 140, 220, "#ffffff", stroke=26, stroke_color="#5a1a0a")
    c.restore()

SCREENS4 = {"f_snowwater": f_snowwater, "f_floodforce": f_floodforce, "f_current": f_current, "f_manhole": f_manhole, "f_dirty": f_dirty,
            "f_icejam": f_icejam, "forecast": forecast}
