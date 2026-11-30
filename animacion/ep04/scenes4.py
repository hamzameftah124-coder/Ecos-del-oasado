# Part 3 worlds: flooding metro add-ons, service shaft, flooded city, hospital, ice jam river.
import math, random, skia
from gfx import *
from scenes import overlays, anim_x
from scenes2 import kid, snowfall, city_skyline, draw_car
from scenes3 import person, draw_metro, MCAM3, draw_river, RCAM2, fire_barrel

FLOOR = 1000

def water_band(c, t, y, x0=-3000, x1=7000, colr="#5a7a8a", a=210, waves=True):
    rect(c, x0, y, x1 - x0, 3000, colr, a)
    if waves:
        for k in range(int((x1 - x0) / 120)):
            xx = x0 + k * 120 + (t * 80) % 120
            path = skia.Path(); path.moveTo(xx, y); path.quadTo(xx + 30, y - 14, xx + 60, y); path.quadTo(xx + 90, y + 14, xx + 120, y)
            c.drawPath(path, P("#cfe2ee", 160, 5))

def draw_metro4(c, t, u, p):
    q = dict(p)
    q.pop("chars", None)
    draw_metro(c, t, u, q)
    if p.get("falls"):
        for k in range(10):
            ph = (t * 2 + k * 0.1) % 1
            line(c, 150 + k * 40, 380, 150 + k * 40 + 20, 380 + ph * 620, "#8fb8cc", 14, 200)
        oval(c, 330, 1000, 300, 40, "#cfe2ee", 200)
    if p.get("arturo"):
        person(c, p["arturo"], FLOOR, "#e07a2a", 1.0, t, p.get("arturo_face", 1), "#f2c232")
    if p.get("oldman"):
        person(c, p["oldman"][0], p["oldman"][1], "#7a7a80", 0.95, t, -1, "#4a4a4a", sit=p.get("oldman_sit", True))
    for ch in p.get("chars", []):
        kid(c, t, u, ch, FLOOR)
    lvl = p.get("flood", 0)
    if isinstance(lvl, (list, tuple)): lvl = lerp(lvl[0], lvl[1], ease(u))
    if lvl:
        water_band(c, t, FLOOR - lvl * 0.6, colr="#3a6a82", a=150)
    if p.get("chain"):
        rnd = random.Random(2)
        for k in range(10):
            x = 1300 + k * 110
            person(c, x, FLOOR, rnd.choice(["#7a4a8a", "#3a7a6a", "#a0603a", "#4a5a9a"]), 0.8, t + k, 1, "#2b2f3a")
        water_band(c, t, FLOOR - (lvl or 120) * 0.6, colr="#3a6a82", a=150)

M4CAM = dict(MCAM3); M4CAM.update({"track": (1700, 900, 1600, 700), "door": (2900, 700, 1000, 900), "plat": (1300, 780, 1200, 800), "ceiling": (1700, 300, 1400, 700)})

SHCAM = {"wide": (800, 600, 1400, 1100), "ladder": (800, 500, 800, 900), "top": (800, 200, 900, 700), "door": (500, 800, 800, 700)}

def draw_shaft(c, t, u, p):
    rect(c, -3000, -3000, 9000, 9000, "#0c0f14")
    rect(c, 300, -800, 1000, 3000, "#2a3038")
    for y in range(-800, 2000, 120): line(c, 300, y, 1300, y, "#343c46", 4)
    # ladder
    for y in range(-600, 1100, 70): line(c, 700, y, 900, y, "#8a939e", 10)
    line(c, 700, -700, 700, 1200, "#8a939e", 12); line(c, 900, -700, 900, 1200, "#8a939e", 12)
    if p.get("grate"):
        rect(c, 600, -130, 400, 40, "#5a636b")
        radial(c, 800, -200, 600, "#fff3c8", int(255 * p["grate"]))
    for ch in p.get("chars", []):
        kid(c, t, u, ch, 1000)
    lvl = p.get("flood", 0)
    if isinstance(lvl, (list, tuple)): lvl = lerp(lvl[0], lvl[1], ease(u))
    if lvl: water_band(c, t, 1100 - lvl * 0.6, colr="#3a6a82", a=170)
    lights = [("glow", 800, -200, 700, 0.9 * p.get("grate", 0))]
    for ch in p.get("chars", []):
        if ch.get("flashlight"):
            x = anim_x(ch, u); y = ch.get("y", 1000); y1 = ch.get("y1", y); yy = lerp(y, y1, ease(u))
            ox, oy = flashlight_origin(ch["who"], x, yy, ch.get("face", 1), ch.get("scale", 1.0))
            lights.append(("cone", ox, oy, ch.get("beam", -60), 1200, 40, 0.95))
    darkness(c, 0, 0, p.get("dark", 0.6), lights, color="#04060a")

def hospital(c, x, t):
    rect(c, x, 200, 900, 640, "#e8e2d6"); rect(c, x, 200, 900, 640, OUTLINE, stroke=8)
    rect(c, x + 380, 240, 140, 140, "#ffffff", r=10)
    rect(c, x + 430, 250, 40, 120, "#d8211c"); rect(c, x + 390, 290, 120, 40, "#d8211c")
    for k in range(3):
        for j in range(2):
            rect(c, x + 80 + k * 280, 440 + j * 180, 160, 110, "#ffe9a8" if (k + j) % 2 else "#9fc0dc"); rect(c, x + 80 + k * 280, 440 + j * 180, 160, 110, OUTLINE, stroke=5)

FLCAM = {"wide": (1700, 620, 3000, 1300), "street": (1300, 840, 1500, 760), "cars": (900, 880, 1100, 560), "hill": (3600, 600, 1600, 1100),
         "roof": (3600, 260, 1400, 900), "group": (3000, 760, 1100, 760), "manhole": (2800, 930, 700, 400), "sky": (2200, 200, 2400, 1000)}

def draw_flood(c, t, u, p):
    sunny = p.get("sunny", False)
    lin_grad(c, -3000, -1500, 10000, 2600, "#7fb6e0" if sunny else "#8a96a4", "#dfe8f1" if sunny else "#b9c2cc")
    if sunny:
        circle(c, 900, 50, 110, "#fff4c4"); radial(c, 900, 50, 500, "#fff4c4", 120)
    city_skyline(c, t, 820, day=True, seed=11)
    if p.get("melt", True):
        rnd = random.Random(3)
        for k in range(40):
            x = rnd.uniform(-1500, 3200); y0 = rnd.uniform(200, 600)
            ph = (t * 1.5 + k * 0.13) % 1
            line(c, x, y0, x, y0 + ph * 300, "#8fc2e0", 5, 180)
    # hill on right
    path = skia.Path(); path.moveTo(2700, 1600); path.lineTo(2900, 860); path.quadTo(3400, 760, 6000, 780); path.lineTo(6000, 1600); path.close()
    c.drawPath(path, P("#7a8a6a")); c.drawPath(path, P(OUTLINE, 255, 6))
    if p.get("hospital", True): hospital(c, 3200, t)
    lvl = p.get("level", 860)
    # floating cars
    for i, (cx, colr, ang) in enumerate(((600, "#c4544a", 12), (1300, "#4a78b8", -20), (2100, "#5d8f5a", 30))):
        c.save(); c.translate(cx + math.sin(t + i) * 20, lvl + 40 + math.sin(t * 2 + i) * 8); c.rotate(ang + math.sin(t + i) * 4)
        draw_car(c, 0, 0, 0.8, colr, door_open=False); c.restore()
    if p.get("busroof"):
        rect(c, 1700, lvl - 30, 400, 24, "#5a5f6e")
    water_band(c, t, lvl, x0=-3000, x1=2900, colr="#7a6a4a", a=220)
    if p.get("debris"):
        rnd = random.Random(int(t * 2) // 3)
        for k in range(12):
            x = ((t * 200 + k * 260) % 3200) - 300
            rect(c, x, lvl - 10, rnd.uniform(40, 120), 16, rnd.choice(["#8a6a4a", "#eef4fa", "#5a5f6e"]))
    if p.get("wave"):
        k = clamp(u * 1.3)
        x = lerp(-600, 2900, k)
        poly(c, [(x - 400, lvl), (x, lvl - 220), (x + 120, lvl - 150), (x + 200, lvl)], "#7a6a4a")
        for j in range(8): circle(c, x + rnd.uniform(-100, 150) if False else x - 50 + j * 30, lvl - 200 + (j % 3) * 30, 20, "#eef4fa", 200)
    for ch in p.get("chars", []):
        kid(c, t, u, ch, p.get("char_y", 900))
    if p.get("pole"):
        x, y = p["pole"]; line(c, x, y - 260, x + 120, y + 60, "#8a939e", 10)
    if p.get("heli"):
        for k in range(p["heli"]):
            hx = lerp(-500 + k * 400, 2600 + k * 300, (t * 0.06 + k * 0.3) % 1); hy = 120 + k * 90 + math.sin(t * 2 + k) * 10
            oval(c, hx, hy, 90, 40, "#d8473a"); oval(c, hx, hy, 90, 40, OUTLINE, stroke=5); rect(c, hx - 170, hy - 8, 100, 16, "#d8473a")
            line(c, hx - 130 + math.sin(t * 60) * 120, hy - 50, hx + 130 - math.sin(t * 60) * 120, hy - 50, OUTLINE, 6)
    overlays(c, t, u, p)

ICAM = {"wide": (1500, 650, 2600, 1200), "jam": (1500, 700, 1400, 900), "close": (1500, 820, 900, 600)}

def draw_icejam(c, t, u, p):
    lin_grad(c, -3000, -1500, 9000, 2400, "#8a96a4", "#c9d6e2")
    rect(c, 200, 380, 2600, 50, "#5a5f6e")
    for x in (500, 1100, 1700, 2300): rect(c, x, 430, 60, 500, "#4a4e5a")
    rect(c, -3000, 940, 9000, 1500, "#5a6a5a")
    lvl = p.get("level", 900)
    water_band(c, t, lvl, colr="#6a7a6a", a=230)
    rnd = random.Random(5)
    jam = p.get("jam", 1.0)
    if jam:
        for k in range(26):
            x = 900 + rnd.uniform(-300, 700); y = lvl - rnd.uniform(0, 260) * jam
            ang = rnd.uniform(-30, 30)
            c.save(); c.translate(x, y); c.rotate(ang)
            rect(c, -90, -40, rnd.uniform(140, 240), 80, "#e6f0f6"); rect(c, -90, -40, 180, 80, OUTLINE, stroke=4)
            c.restore()
    if p.get("burst"):
        k = clamp(u * 1.2)
        for j in range(20):
            x = lerp(1200, 3200, k) + j * 30; circle(c, x, lvl - 80 + (j % 4) * 20, 24, "#eef4fa", 220)
    overlays(c, t, u, p)

WORLDS4 = {"metro": (draw_metro4, M4CAM), "shaft": (draw_shaft, SHCAM), "flood": (draw_flood, FLCAM), "icejam": (draw_icejam, ICAM)}
