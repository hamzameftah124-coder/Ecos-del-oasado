# EP09 flat 2D scenes and diagrams; every fn(c, T, t, u, p) draws in 1920x1080 screen space
from lib9 import *

def ground(c, y, colr, colr2=None):
    lin_grad(c, 0, y, W, H - y, colr, colr2 or mixc(colr, "#000000", 0.25))
    line(c, 0, y, W, y, BLK, 5)

def house(c, x, y, w, h, wall="#e8d8b8", roof="#9a3a2a", timber=True, win=True, lit=False):
    rect(c, x, y - h, w, h, wall); rect(c, x, y - h, w, h, BLK, stroke=5)
    if timber:
        line(c, x, y - h * 0.5, x + w, y - h * 0.5, "#5a3a1a", 8); line(c, x + w * 0.5, y - h, x + w * 0.5, y, "#5a3a1a", 8)
        line(c, x, y - h, x + w * 0.5, y - h * 0.5, "#5a3a1a", 6)
    poly(c, [(x - 20, y - h), (x + w / 2, y - h - w * 0.45), (x + w + 20, y - h)], roof); poly(c, [(x - 20, y - h), (x + w / 2, y - h - w * 0.45), (x + w + 20, y - h)], BLK, stroke=5)
    if win:
        rect(c, x + w * 0.18, y - h * 0.82, w * 0.2, h * 0.22, "#ffcf6a" if lit else "#2a2a3a"); rect(c, x + w * 0.18, y - h * 0.82, w * 0.2, h * 0.22, BLK, stroke=4)
    rect(c, x + w * 0.6, y - h * 0.4, w * 0.22, h * 0.4, "#6a4424"); rect(c, x + w * 0.6, y - h * 0.4, w * 0.22, h * 0.4, BLK, stroke=4)

def wall_city(c, x, y, w, h, colr="#cdb48a"):
    rect(c, x, y - h, w, h, colr); rect(c, x, y - h, w, h, BLK, stroke=5)
    for k in range(int(w / 50)): rect(c, x + k * 50 + 5, y - h - 26, 30, 26, colr); rect(c, x + k * 50 + 5, y - h - 26, 30, 26, BLK, stroke=4)
    for tx in (x - 30, x + w - 70):
        rect(c, tx, y - h - 120, 100, h + 120, mixc(colr, "#000000", 0.08)); rect(c, tx, y - h - 120, 100, h + 120, BLK, stroke=5)
        poly(c, [(tx - 15, y - h - 120), (tx + 50, y - h - 210), (tx + 115, y - h - 120)], "#9a3a2a"); poly(c, [(tx - 15, y - h - 120), (tx + 50, y - h - 210), (tx + 115, y - h - 120)], BLK, stroke=5)

def sea(c, y, T, colr="#1f7fc0", lines="#5fb8f0"):
    rect(c, 0, y, W, H - y, colr)
    for k in range(10):
        yy = y + 20 + k * 34; ph = T * 1.5 + k
        path = skia.Path(); path.moveTo(0, yy)
        for x in range(0, W + 80, 80): path.lineTo(x, yy + math.sin(ph + x * 0.01) * 5)
        c.drawPath(path, P(lines, 150, 3))

def sun(c, x, y, r, colr="#ffd84a"):
    radial(c, x, y, r * 3, colr, 90); circle(c, x, y, r, colr); circle(c, x, y, r, BLK, stroke=5)

def clouds(c, T, colr=WHITE, a=255, seed=1, n=5, ymax=300):
    rr = random.Random(seed)
    for i in range(n):
        x = (rr.uniform(0, W) + T * 15 * rr.uniform(0.5, 1.5)) % (W + 500) - 250; y = rr.uniform(60, ymax); s = rr.uniform(0.7, 1.3)
        for dx, dy, r in [(-70, 10, 50), (0, -10, 70), (70, 10, 50)]: circle(c, x + dx * s, y + dy * s, r * s, colr, a)

# ---------------------------------------------------------------- 2D scenes
def sc_port(c, T, t, u, p):
    end = p.get("end", False)
    sky(c, "#ffb38a" if not end else "#f08a5a", "#ffe2b8", 560)
    sun(c, 1500, 380, 70, "#fff0a0")
    clouds(c, T, "#fff4e8", 200, n=4)
    # distant city
    for k in range(9): house(c, 1050 + k * 100, 560, 90, 90 + (k % 3) * 30, roof="#b0503a", win=False, timber=False)
    sea(c, 560, T, "#2f8fd0")
    if not end:
        for i, (x0, sc0) in enumerate([(200, 0.5), (520, 0.38), (-80, 0.32)]):
            x = x0 + u * 260; ship(c, x, 640 + i * 10, sc0 * lerp(0.85, 1.05, u), rock=math.sin(T * 1.8 + i) * 2.5)
    else:
        for i in range(3): ship(c, 300 + i * 260 + u * 100, 620, 0.3, a=200)
    # dock
    poly(c, [(900, 760), (W, 730), (W, H), (820, H)], "#a87a4a"); line(c, 900, 760, W, 730, BLK, 6)
    for k in range(1, 7): line(c, 880 - k * 10, 760 + k * 50, W, 730 + k * 55, "#7a5530", 4)
    if not end:
        for i, (x, kind, sd) in enumerate([(1050, "thrall", 1), (1200, "woman", 2), (1350, "thrall", 3), (1500, "chief", 4), (1650, "woman", 5), (1800, "thrall", 6)]):
            person(c, x, 900 + (i % 2) * 40, 0.55, T + i, kind=kind, seed=sd, face=-1, expr="happy")

def sc_deck(c, T, t, u, p):
    sky(c, "#0b1430", "#1d2c52", 620); stars(c, 40, 3, 450)
    circle(c, 1580, 150, 60, "#f4efd8"); radial(c, 1580, 150, 220, "#f4efd8", 50)
    rect(c, 0, 560, W, 80, "#0d1a33")
    poly(c, [(0, 640), (W, 640), (W, H), (0, H)], "#5a3d24")
    for k in range(12): line(c, 0, 640 + k * 40 + k * k * 2.2, W, 640 + k * 40 + k * k * 2.2, "#3d2814", 4)
    rect(c, 0, 600, W, 26, "#4a3018"); rect(c, 0, 600, W, 26, BLK, stroke=4)
    for k in range(13): rect(c, 40 + k * 150, 600, 16, 60, "#4a3018")
    rect(c, 930, -50, 60, 700, "#6b4a2a"); rect(c, 930, -50, 60, 700, BLK, stroke=5)
    sw = math.sin(T * 1.6) * 10
    c.save(); c.translate(960, 300); c.rotate(sw)
    line(c, 0, 0, 0, 70, BLK, 4); rect(c, -26, 70, 52, 70, "#2a2a2a", r=6); rect(c, -18, 80, 36, 50, "#ffcf6a", r=4); c.restore()
    radial(c, 960 + sw * 4, 410, 520, "#ffb347", 70)
    cough_t = p.get("cough_t", 1e9)
    for i, (x, y, sc_, fl, alive) in enumerate([(330, 760, 1.35, 1, False), (760, 860, 1.6, -1, True), (1330, 780, 1.4, 1, True), (1700, 930, 1.6, -1, False)]):
        c.save(); c.translate(x, y); c.scale(sc_ * fl, sc_)
        cough = alive and i == 1 and T > cough_t
        lift = abs(math.sin(T * 9)) * 10 if cough else 0
        breath = math.sin(T * 2 + i) * 3 if alive else 0
        oval(c, 20, 22, 190, 22, "#000000", 90)
        path = skia.Path(); path.moveTo(-150, 20); path.cubicTo(-140, -50 - breath, 120, -60 - breath, 170, 10); path.lineTo(170, 25); path.lineTo(-150, 25); path.close()
        c.drawPath(path, P(["#7a6a55", "#6a5a4a", "#837055", "#5e5246"][i])); c.drawPath(path, P(BLK, 255, 5))
        for k in range(3): line(c, -100 + k * 80, -20 - breath, -80 + k * 80, 18, "#4a3f33", 4)
        hx, hy = -175, -10 - lift
        circle(c, hx, hy, 40, "#d8c3a0" if alive else "#b9b4a0"); circle(c, hx, hy, 40, BLK, stroke=5)
        c.drawArc(skia.Rect.MakeXYWH(hx - 42, hy - 44, 84, 60), 180, 180, True, P("#9b2b2b"))
        if alive:
            line(c, hx - 18, hy + 2, hx - 6, hy + 2, BLK, 4); line(c, hx + 6, hy + 2, hx + 18, hy + 2, BLK, 4); circle(c, hx + 22, hy + 30, 9, "#2a1a1a")
        else:
            line(c, hx - 18, hy, hx - 6, hy + 4, BLK, 4); line(c, hx + 6, hy + 4, hx + 18, hy, BLK, 4)
        if cough and (T * 3) % 1 < 0.6:
            for k in range(3): c.drawCircle(hx - 60 - k * 26, hy + 10 - k * 8, 10 + k * 4, P(WHITE, 150 - k * 40))
        c.restore()
    rect(c, 0, 0, W, H, "#000020", 60)

def sc_storm(c, T, t, u, p):
    flash = 0; tl = p.get("flash_t", -9)
    if 0 < T - tl < 0.35: flash = 1 - (T - tl) / 0.35
    lin_grad(c, 0, 0, W, 560, mixc("#2d333d", "#cfd6e6", flash), "#4a5260")
    for i in range(6):
        rr = random.Random(i); x = (rr.uniform(-200, W) + T * 25 * rr.uniform(0.5, 1.5)) % (W + 600) - 300
        oval(c, x, rr.uniform(60, 300), rr.uniform(200, 380), rr.uniform(50, 90), "#232831", 230)
    if flash > 0:
        path = skia.Path(); path.moveTo(400, 0); path.lineTo(360, 140); path.lineTo(410, 150); path.lineTo(340, 360); c.drawPath(path, P(WHITE, int(255 * flash), 8))
    sea(c, 520, T, "#1f3a4a", "#2f5468")
    uu = ease(u)
    for i, (x0, sc0) in enumerate([(700, 0.62), (1150, 0.5), (420, 0.42)]):
        x = x0 + uu * 160 * (1 + i * 0.3); sc_ = sc0 * lerp(1.0, 0.45, uu); ship(c, x, 600 - uu * 40, sc_, a=int(255 * lerp(1, 0.75, uu)), rock=math.sin(T * 1.8 + i) * 2.5)
    poly(c, [(0, 800), (W, 760), (W, H), (0, H)], "#6b4e32"); line(c, 0, 800, W, 760, BLK, 6)
    for k in range(1, 7): line(c, 0, 800 + k * 45, W, 760 + k * 50, "#4d3622", 4)
    rect(c, 140, 640, 46, 180, "#4d3622"); rect(c, 140, 640, 46, 180, BLK, stroke=5)
    path = skia.Path(); path.moveTo(163, 660); path.quadTo(500, 700, 760, 560); c.drawPath(path, P("#c9b48a", 255, 7))
    ts = p.get("rats_t", 1e9)
    if T > ts:
        for i in range(5):
            tt = T - ts - i * 0.22
            if tt < 0: continue
            if tt < 0.9: f = tt / 0.9; x = lerp(700, 200, f); y = lerp(580, 670, f) + math.sin(f * 3.1) * 25
            else: f = tt - 0.9; x = 200 + f * 520 + i * 30; y = 830 + i * 22 + f * 30
            rat(c, x, y, 1.0 + 0.1 * (i % 2), T, i)
    rain(c, T)
    rect(c, 0, 0, W, H, WHITE, int(120 * flash))

def sc_mountains(c, T, t, u, p):
    sky(c, "#7cc8ff", "#d8f0ff", 700)
    clouds(c, T, WHITE, 230, seed=4)
    for x0, h, colr in [(-200, 520, "#7a8aa8"), (350, 640, "#6a7a98"), (900, 560, "#7a8aa8"), (1400, 680, "#6a7a98"), (1900, 500, "#7a8aa8")]:
        poly(c, [(x0 - 420, 720), (x0, 720 - h), (x0 + 420, 720)], colr); poly(c, [(x0 - 420, 720), (x0, 720 - h), (x0 + 420, 720)], BLK, stroke=5)
        poly(c, [(x0 - 120, 720 - h + 170), (x0, 720 - h), (x0 + 120, 720 - h + 170), (x0 + 40, 720 - h + 140), (x0 - 30, 720 - h + 175)], WHITE)
    ground(c, 700, "#7cc05a", "#4a8a3a")
    rr = random.Random(2)
    for i in range(9):
        x = 180 + i * 190 + rr.uniform(-30, 30); y = 820 + (i % 3) * 70; s = 0.8 + (i % 3) * 0.25
        path = skia.Path(); path.addRoundRect(skia.Rect.MakeXYWH(x - 45 * s, y - 120 * s, 90 * s, 125 * s), 40 * s, 40 * s)
        c.drawPath(path, P("#a8a8a0")); c.drawPath(path, P(BLK, 255, 5))
        line(c, x, y - 95 * s, x, y - 35 * s, "#5a5a55", 7 * s); line(c, x - 22 * s, y - 72 * s, x + 22 * s, y - 72 * s, "#5a5a55", 7 * s)

def sc_camp(c, T, t, u, p):
    sky(c, "#ffcf8a", "#ffeccc", 640); sun(c, 300, 260, 60)
    sea(c, 600, T, "#2f8fd0")
    wall_city(c, 1150, 700, 700, 200)
    for k in range(5): house(c, 1220 + k * 120, 500, 90, 80, win=False, timber=False)
    ground(c, 690, "#d8c088", "#b89a60")
    rr = random.Random(5)
    for i in range(7):
        x = 80 + i * 150; y = 760 + (i % 2) * 60
        path = skia.Path(); path.moveTo(x - 70, y); path.lineTo(x - 70, y - 70); path.quadTo(x, y - 150, x + 70, y - 70); path.lineTo(x + 70, y); path.close()
        c.drawPath(path, P("#f0e6d0")); c.drawPath(path, P(BLK, 255, 5)); rect(c, x - 18, y - 60, 36, 60, "#9a3a2a")
    sick = p.get("sick_t", 1e9)
    for i, (x, kind) in enumerate([(300, "warrior"), (560, "warrior"), (820, "warrior"), (1050, "chief")]):
        if T > sick and i in (0, 2):
            from gfx import draw_kid
            oval(c, x, 1010, 120, 30, "#6a4a3a")
            circle(c, x - 110, 990, 30, "#d8b088"); circle(c, x - 110, 990, 30, BLK, stroke=4)
        else:
            person(c, x, 1020, 0.62, T + i, kind=kind, seed=i + 2, face=1, helmet=True, item="stick" if i != 3 else None)
    for i in range(3): cow(c, 620 + i * 190, 880 - i * 10, 0.5, 1, T)

def sc_trebuchet(c, T, t, u, p):
    sky(c, "#ff8a4a", "#ffd08a", 700); sun(c, 1600, 520, 90, "#ffe07a")
    smoke(c, 1500, 640, T, 0.9, "#5a3a3a", 150)
    wall_city(c, 1250, 820, 700, 300, "#c0a070")
    ground(c, 810, "#b08a50", "#7a5a30")
    x, y = 520, 820
    poly(c, [(x - 180, y), (x, y - 330), (x + 180, y)], "#7a5030", stroke=0); poly(c, [(x - 180, y), (x, y - 330), (x + 180, y)], BLK, stroke=6)
    poly(c, [(x - 120, y), (x, y - 250), (x + 120, y)], "#c8a878")
    cyc = (t % 3.0) / 3.0
    ang = -50 if cyc < 0.5 else lerp(-50, 70, ease(clamp((cyc - 0.5) * 6)))
    c.save(); c.translate(x, y - 330); c.rotate(ang)
    rect(c, -300, -12, 420, 24, "#6a4424"); rect(c, -300, -12, 420, 24, BLK, stroke=5)
    rect(c, 90, -10, 80, 90, "#555555"); rect(c, 90, -10, 80, 90, BLK, stroke=5)
    if cyc < 0.58: circle(c, -300, 30, 26, "#5a4a3a"); circle(c, -300, 30, 26, BLK, stroke=4)
    c.restore()
    if cyc >= 0.58:
        f = (cyc - 0.58) / 0.42
        bx = lerp(x - 80, 1350, f); by = lerp(y - 600, 600, f) - math.sin(f * math.pi) * 250
        circle(c, bx, by, 24, "#5a4a3a"); circle(c, bx, by, 24, BLK, stroke=4)
        for k in range(4): circle(c, bx - k * 30, by + k * 6, 14 - k * 3, "#555555", 120)
    for i in range(3): person(c, 180 + i * 130, 960, 0.55, T + i, kind="warrior", seed=i, helmet=True)

def sc_dirty(c, T, t, u, p):
    sky(c, "#9ab0c0", "#d0dce0", 500)
    for k, x in enumerate([-40, 380, 1300, 1700]):
        house(c, x, 720, 360, 420 + (k % 2) * 80, wall="#d8c8a0", roof="#7a3a2a")
    poly(c, [(740, 720), (1180, 720), (1500, H), (420, H)], "#6a5030")
    ground(c, 720, "#7a6040", "#4a3820")
    poly(c, [(760, 720), (1160, 720), (1420, H), (500, H)], "#5a4428")
    rr = random.Random(4)
    for i in range(14):
        x = rr.uniform(150, 1800); y = rr.uniform(780, 1040)
        oval(c, x, y, rr.uniform(20, 50), rr.uniform(10, 20), rr.choice(["#3a2a18", "#5a4a2a", "#4a5a2a"]))
    for i in range(10):  # flies
        a = T * 3 + i; circle(c, 600 + math.cos(a * 1.3) * 60 + (i % 3) * 300, 860 + math.sin(a * 1.7) * 30, 4, BLK)
    person(c, 1450, 900, 0.6, T, kind="thrall", seed=3, face=-1)
    cow(c, 1650, 980, 0.6, -1, T)
    rat(c, lerp(300, 820, ease(u)), 1000, 2.6, T, 0)

def sc_scholar(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#3a2c22")
    for k in range(9): line(c, 0, k * 130, W, k * 130, "#33261c", 6)
    rect(c, 1350, 120, 380, 460, "#1a2440"); rect(c, 1350, 120, 380, 460, BLK, stroke=8); stars(c, 8, 7, 0)
    for k in range(6): circle(c, 1400 + k * 55, 200 + (k % 2) * 160, 3, WHITE)
    line(c, 1540, 120, 1540, 580, "#5a4030", 10); line(c, 1350, 350, 1730, 350, "#5a4030", 10)
    radial(c, 980, 640, 700, "#ffb050", 110)
    person(c, 560, 1060, 1.35, T, kind="speaker", seed=1, face=1, colr=p.get("robe", "#7a2a2a"))
    rect(c, 750, 700, 700, 50, "#6a4424"); rect(c, 750, 700, 700, 50, BLK, stroke=5)
    rect(c, 800, 750, 40, 300, "#5a3a1a"); rect(c, 1360, 750, 40, 300, "#5a3a1a")
    poly(c, [(860, 700), (1000, 640), (1140, 700)], "#f4e8c8"); poly(c, [(860, 700), (1000, 640), (1140, 700)], BLK, stroke=4)
    for k in range(4): line(c, 890 + k * 8, 690 - k * 10, 980, 660 - k * 6, "#8a7a5a", 3)
    rect(c, 1240, 600, 34, 100, "#f4efd8"); rect(c, 1240, 600, 34, 100, BLK, stroke=4)
    fl = 30 + 6 * math.sin(T * 9); poly(c, [(1245, 600), (1257, 600 - fl), (1269, 600)], "#ffc23a")

def sc_planets(c, T, t, u, p):
    sky(c, "#050a1e", "#1a2448", H); stars(c, 120, 5, 800)
    pts = [(560, 330, 42, "#e8c88a", "SATURN"), (960, 290, 56, "#e0b080", "JUPITER"), (1360, 250, 34, "#d0502a", "MARS")]
    tl = p.get("line_t", 1e9)
    if T > tl:
        f = ease(clamp((T - tl) / 1.2)); line(c, 420, 350, lerp(420, 1500, f), lerp(350, 230, f), "#ffe28a", 4, 200)
    for i, (x, y, r, colr, name) in enumerate(pts):
        k = pop(T, p.get("p_t", [0, 0, 0])[i])
        if k <= 0: continue
        radial(c, x, y, r * 3, colr, 80); circle(c, x, y, r * k, colr); circle(c, x, y, r * k, BLK, stroke=5)
        if name == "SATURN": oval(c, x, y, r * 1.8 * k, r * 0.5 * k, "#f4e0a8", stroke=6)
        label(c, name, x, y + r + 70, 44, WHITE, a=int(255 * min(1, k)))
    for k in range(14):
        x = k * 140; h = 160 + (k * 37) % 120
        rect(c, x, H - h, 140, h, "#0a0a14")
        if k % 3 == 0: poly(c, [(x + 30, H - h), (x + 70, H - h - 120), (x + 110, H - h)], "#0a0a14")
        rect(c, x + 50, H - h + 40, 20, 26, "#ffcf6a", 180 if k % 2 else 0)
    if T > p.get("poison_t", 1e9):
        a = fade(T, p["poison_t"], 1.5)
        for k in range(8):
            ph = (T * 0.3 + k / 8) % 1
            circle(c, 200 + k * 220 + math.sin(T + k) * 30, 900 - ph * 500, 90 + ph * 60, "#7ac04a", int(90 * a * (1 - ph)))

def sc_apothecary(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#4a3626")
    for k in range(3): rect(c, 100, 140 + k * 190, 1720, 22, "#6a4a2a"); rect(c, 100, 140 + k * 190, 1720, 22, BLK, stroke=4)
    rr = random.Random(3)
    for k in range(3):
        for j in range(12):
            x = 150 + j * 140; y = 140 + k * 190; h = rr.uniform(70, 120); colr = rr.choice(["#3a7a5a", "#8a3a2a", "#c8a84a", "#4a5a8a", "#e0d8c0"])
            rect(c, x, y - h, 70, h, colr, r=12); rect(c, x, y - h, 70, h, BLK, r=12, stroke=4); rect(c, x + 10, y - h - 16, 50, 16, "#6a4424")
    rect(c, 0, 760, W, 320, "#7a5232"); line(c, 0, 760, W, 760, BLK, 6)
    radial(c, 960, 700, 800, "#ffb050", 60)
    # onions
    for i in range(3):
        x = 420 + i * 80; circle(c, x, 800, 40, "#d8a060"); circle(c, x, 800, 40, BLK, stroke=4); line(c, x, 762, x + 6, 740, "#6a8a3a", 6)
    # herbs
    for i in range(6): line(c, 760 + i * 22, 820, 700 + i * 30, 740, "#4a8a3a", 8)
    # vinegar bottle
    rect(c, 1000, 640, 90, 170, "#8a6a2a", r=20); rect(c, 1000, 640, 90, 170, BLK, r=20, stroke=5); rect(c, 1025, 600, 40, 50, "#5a3a1a")
    tag(c, "VINEGAR", 1045, 880, 30)
    # bowl + blade
    oval(c, 1350, 810, 130, 40, "#d8d8d8"); oval(c, 1350, 810, 130, 40, BLK, stroke=5)
    poly(c, [(1520, 790), (1700, 760), (1700, 778), (1520, 804)], "#c8ccd4"); rect(c, 1700, 754, 80, 30, "#5a3a1a")

def sc_pope(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#5a4a5a")
    for k in range(5):
        x = 140 + k * 420
        rect(c, x, 80, 60, 700, "#7a6a7a"); rect(c, x, 80, 60, 700, BLK, stroke=5)
        if k < 4: c.drawArc(skia.Rect.MakeXYWH(x + 30, 20, 420, 240), 180, 180, False, P(BLK, 255, 8))
    rect(c, 820, 120, 280, 400, "#7a1a2a"); rect(c, 820, 120, 280, 400, BLK, stroke=6)
    ground(c, 780, "#8a7a6a", "#5a4a40")
    for k in range(10): line(c, k * 220 - 300, H, k * 220 + 200, 780, "#6a5a4a", 4)
    rect(c, 880, 700, 160, 190, "#9a2a2a", r=10); rect(c, 880, 700, 160, 190, BLK, r=10, stroke=5)
    person(c, 960, 900, 0.75, T, kind="monk", seed=1, colr="#f2f0e8", item="mitre", sit=True)
    a = fade(T, p.get("fire_t", -9), 0.6)
    if a > 0:
        for x in (520, 1400):
            c.save(); c.translate(x, 900); c.scale(a, a); fire(c, 0, 0, T, 1.8); c.restore()

def sc_pit(c, T, t, u, p):
    sky(c, "#8a929c", "#c8ccd0", 560); clouds(c, T, "#a8b0b8", 255, seed=7)
    rect(c, 1350, 250, 300, 320, "#b8b0a0"); rect(c, 1350, 250, 300, 320, BLK, stroke=5)
    poly(c, [(1330, 250), (1500, 120), (1670, 250)], "#6a5a5a"); poly(c, [(1330, 250), (1500, 120), (1670, 250)], BLK, stroke=5)
    rect(c, 1460, 30, 80, 230, "#b8b0a0"); rect(c, 1460, 30, 80, 230, BLK, stroke=5); poly(c, [(1450, 30), (1500, -60), (1550, 30)], "#6a5a5a")
    ground(c, 560, "#6a8a4a", "#4a6a3a")
    for i in range(8):
        x = 100 + i * 150; y = 640 + (i % 2) * 30
        rect(c, x, y - 60, 40, 60, "#9a9a92"); rect(c, x, y - 60, 40, 60, BLK, stroke=4); line(c, x + 20, y - 52, x + 20, y - 18, "#5a5a55", 5); line(c, x + 8, y - 40, x + 32, y - 40, "#5a5a55", 5)
    poly(c, [(500, 800), (1500, 800), (1400, 980), (600, 980)], "#3a2a1a"); poly(c, [(500, 800), (1500, 800), (1400, 980), (600, 980)], BLK, stroke=6)
    poly(c, [(600, 980), (1400, 980), (1350, 1010), (650, 1010)], "#2a1a10")
    poly(c, [(1520, 800), (1700, 650), (1880, 800)], "#6a4a2a"); poly(c, [(1520, 800), (1700, 650), (1880, 800)], BLK, stroke=5)
    for k, x in enumerate((1620, 1760)): line(c, x, 700, x - 40, 860, "#6a4a2a", 9); poly(c, [(x - 50, 850), (x - 30, 850), (x - 26, 900), (x - 56, 896)], "#8a8a92")
    person(c, 420, 840, 0.5, T, kind="monk", seed=2, face=1)
    person(c, 1580, 880, 0.5, T, kind="monk", seed=3, face=-1)

def sc_village(c, T, t, u, p):
    sky(c, "#9aa4b0", "#d4d8dc", 560); clouds(c, T, "#b8c0c8", 255, seed=3)
    for k in range(4): house(c, 100 + k * 260, 560, 200, 160, roof="#6a5a4a", win=True)
    ground(c, 560, "#c8a84a", "#a8882a")
    rr = random.Random(6)
    for i in range(240):
        x = rr.uniform(0, W); y = rr.uniform(600, H); s = 0.5 + (y - 560) / 600
        sw = math.sin(T * 2 + x * 0.01) * 6
        line(c, x, y, x + sw, y - 60 * s, "#a8882a", 4); oval(c, x + sw, y - 66 * s, 6 * s, 14 * s, "#e0c060")
    cow(c, lerp(1300, 1100, u), 820, 0.9, -1, T)
    for i in range(5):
        ph = (T * 0.2 + i / 5) % 1; circle(c, 300 + i * 340 + ph * 80, 380 - ph * 40, 6, BLK, int(255 * (1 - ph)))

def sc_procession(c, T, t, u, p):
    sky(c, "#a8b4c0", "#e0e4e8", 600); clouds(c, T, WHITE, 200, seed=2)
    for x0, h in [(300, 220), (900, 180), (1500, 240)]:
        oval(c, x0, 620, 500, h, "#7aa05a")
    ground(c, 600, "#8ab05a", "#5a8a3a")
    poly(c, [(0, 900), (W, 760), (W, 880), (0, 1060)], "#c8a878")
    off = (t * 60) % 220
    for i in range(7):
        x = -100 + i * 260 + t * 60; y = lerp(1010, 860, x / W)
        if -150 < x < W + 150:
            person(c, x, y, 0.55, T + i * 0.7, kind="monk", seed=i, colr="#eeeae0", walk=1.0, item="cross" if i % 3 == 0 else None)

def sc_city_smoke(c, T, t, u, p):
    sky(c, "#4a3a3a", "#a07a5a", 700)
    for k in range(3): smoke(c, 500 + k * 500, 640, T + k * 2, 1.2, "#2a2228", 190)
    rr = random.Random(8)
    for k in range(18):
        x = k * 110; h = rr.uniform(160, 330)
        rect(c, x, 720 - h, 110, h, "#2a2230"); rect(c, x, 720 - h, 110, h, BLK, stroke=3)
        if k % 4 == 0: poly(c, [(x + 20, 720 - h), (x + 55, 720 - h - 140), (x + 90, 720 - h)], "#2a2230")
        rect(c, x + 40, 720 - h + 50, 22, 28, "#ff9a4a", 200 if k % 3 == 0 else 0)
    ground(c, 720, "#4a4038", "#2a2420")
    for i in range(2): person(c, 760 + i * 300, 1000, 0.6, T, kind="woman" if i else "thrall", seed=i + 4, face=1, expr="sad")

def sc_harvest(c, T, t, u, p):
    sky(c, "#5ab8ff", "#c8ecff", 560); sun(c, 1650, 180, 80); clouds(c, T, WHITE, 255, seed=5, n=3)
    ground(c, 560, "#e0c050", "#c0a030")
    rr = random.Random(1)
    for i in range(160):
        x = rr.uniform(0, W); y = rr.uniform(600, H); s = 0.5 + (y - 560) / 600
        line(c, x, y, x, y - 60 * s, "#b89a2a", 4); oval(c, x, y - 66 * s, 6 * s, 14 * s, "#f0d060")
    for i, (x, kind) in enumerate([(400, "thrall"), (800, "woman"), (1250, "thrall"), (1600, "thrall")]):
        person(c, x, 940 + (i % 2) * 40, 0.7, T + i, kind=kind, seed=i + 1, face=1 if i % 2 else -1, item="sickle" if kind == "thrall" else None, expr="happy")
    for i in range(4):  # sheaves
        x = 200 + i * 450; poly(c, [(x - 40, 900), (x, 780), (x + 40, 900)], "#d8b040"); poly(c, [(x - 40, 900), (x, 780), (x + 40, 900)], BLK, stroke=4)

def sc_revolt(c, T, t, u, p):
    sky(c, "#14102a", "#3a2a4a", 700); stars(c, 40, 4, 400)
    rect(c, 1300, 260, 500, 420, "#5a5a6a"); rect(c, 1300, 260, 500, 420, BLK, stroke=6)
    for k in range(10): rect(c, 1300 + k * 50 + 5, 230, 30, 30, "#5a5a6a")
    for tx in (1260, 1720): rect(c, tx, 140, 120, 540, "#4a4a5a"); rect(c, tx, 140, 120, 540, BLK, stroke=6)
    ground(c, 680, "#3a3a30", "#1a1a18")
    rr = random.Random(2)
    for i in range(11):
        x = 80 + i * 120 + rr.uniform(-20, 20); y = 900 + (i % 3) * 50
        person(c, x, y, 0.55, T + i, kind=rr.choice(["thrall", "thrall", "woman", "warrior"]), seed=i, face=1, expr="angry", item="torch" if i % 3 == 0 else "fork")
    radial(c, 700, 800, 900, "#ff9a3a", 40)

def sc_renaissance(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#8a6a4a")
    rect(c, 120, 100, 500, 560, "#f4e8c8"); rect(c, 120, 100, 500, 560, BLK, stroke=6)
    # anatomy sketch: skeleton-ish figure
    sx, sy = 370, 160
    circle(c, sx, sy + 50, 40, "#f4e8c8"); circle(c, sx, sy + 50, 40, "#5a4a3a", stroke=5)
    line(c, sx, sy + 90, sx, sy + 300, "#5a4a3a", 6)
    for k in range(5): line(c, sx - 70 + k * 3, sy + 130 + k * 25, sx + 70 - k * 3, sy + 130 + k * 25, "#5a4a3a", 4)
    line(c, sx, sy + 120, sx - 120, sy + 240, "#5a4a3a", 5); line(c, sx, sy + 120, sx + 120, sy + 240, "#5a4a3a", 5)
    line(c, sx, sy + 300, sx - 60, sy + 470, "#5a4a3a", 5); line(c, sx, sy + 300, sx + 60, sy + 470, "#5a4a3a", 5)
    radial(c, 1300, 300, 600, "#ffd890", 90)
    rect(c, 1500, 120, 260, 340, "#ffe8a8"); rect(c, 1500, 120, 260, 340, BLK, stroke=6); line(c, 1630, 120, 1630, 460, BLK, 6)
    rect(c, 700, 760, 1100, 40, "#5a3a1a"); rect(c, 700, 760, 1100, 40, BLK, stroke=5)
    rect(c, 900, 700, 260, 60, "#f4e8c8"); rect(c, 900, 700, 260, 60, BLK, stroke=4)
    person(c, 1300, 1060, 0.8, T, kind="chief", seed=2, face=-1, colr="#2a4a7a")
    k = (T * 0.6) % 1
    line(c, 1120, 690, 1120 - 40 + k * 60, 720, BLK, 4)

def sc_venice(c, T, t, u, p):
    sky(c, "#8ad0ff", "#e8f6ff", 520); clouds(c, T, WHITE, 255, seed=9, n=4)
    for k in range(10):
        x = k * 200; h = 200 + (k % 3) * 60; colr = ["#e8b890", "#d89a70", "#f0d0a0"][k % 3]
        rect(c, x, 520 - h, 190, h, colr); rect(c, x, 520 - h, 190, h, BLK, stroke=4)
        for j in range(3): c.drawArc(skia.Rect.MakeXYWH(x + 20 + j * 55, 520 - h + 50, 40, 60), 180, 180, True, P("#5a3a2a"))
    rect(c, 1500, 40, 70, 480, "#c8704a"); rect(c, 1500, 40, 70, 480, BLK, stroke=5); poly(c, [(1490, 40), (1535, -40), (1580, 40)], "#4a8a6a")
    sea(c, 520, T, "#3aa0c8", "#8ad8f0")
    for i in range(4): ship(c, 300 + i * 380, 760 + (i % 2) * 60, 0.45, rock=math.sin(T * 1.5 + i) * 2)
    poly(c, [(0, 640), (W, 640), (W, 660), (0, 660)], "#c8a878")

def sc_lab(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#e8f2f8")
    for k in range(6): rect(c, 100 + k * 300, 90, 220, 260, "#d0e4f0"); rect(c, 100 + k * 300, 90, 220, 260, "#9ab8cc", stroke=5)
    rect(c, 0, 700, W, 380, "#f4f8fa"); rect(c, 0, 690, W, 26, "#c0ccd4"); line(c, 0, 690, W, 690, BLK, 5)
    mx = 560
    rect(c, mx - 140, 660, 280, 40, "#3a3a44", r=8); rect(c, mx - 30, 360, 60, 300, "#e0e0e8"); rect(c, mx - 30, 360, 60, 300, BLK, stroke=5)
    c.save(); c.translate(mx, 420); c.rotate(-25); rect(c, -40, -200, 80, 220, "#f4f4f8", r=10); rect(c, -40, -200, 80, 220, BLK, r=10, stroke=5); rect(c, -24, -240, 48, 50, "#3a3a44"); c.restore()
    rect(c, mx - 110, 560, 220, 24, "#3a3a44")
    for i in range(4):
        x = 1000 + i * 180; oval(c, x, 680, 70, 20, "#d8f0e8"); oval(c, x, 680, 70, 20, BLK, stroke=4)
        for k in range(4): circle(c, x - 30 + k * 18, 678 + (k % 2) * 6, 5, "#c04a4a")
    rect(c, 1700, 520, 110, 170, "#ffffff", r=14); rect(c, 1700, 520, 110, 170, BLK, r=14, stroke=5); rect(c, 1700, 560, 110, 60, "#2a8ad0")
    rect(c, 1712, 490, 86, 36, "#f0f0f0"); rect(c, 1712, 490, 86, 36, BLK, stroke=4)

def sc_rome(c, T, t, u, p):
    """painted plague street from EP08 with brothers / doctor"""
    fn, cams = WORLDS8["plague"]
    b0 = p.get("b0", (1300, 760, 1700, 960)); b1 = p.get("b1", (1150, 880, 900, 620))
    cx, cy, bw, bh = [lerp(a, b, ease(u)) for a, b in zip(b0, b1)]
    q = dict(chars=p.get("chars", []), ppl=p.get("ppl", []), fx=p.get("fx", []))
    c.save(); s = min(W / bw, H / bh); c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy)
    fn(c, t, u, q)
    if p.get("glow"):
        g = 0.5 + 0.5 * math.sin(T * 10); x = p["glow"]; radial(c, x, 900, 220, "#7fe0ff", int(150 * g))
    c.restore()

def sc_room(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#4a3a2e")
    for k in range(8): line(c, 0, 80 + k * 110, W, 80 + k * 110, "#433428", 5)
    rect(c, 1350, 180, 340, 640, "#6a4424"); rect(c, 1350, 180, 340, 640, BLK, stroke=7)
    for k in range(4): line(c, 1350 + k * 85, 180, 1350 + k * 85, 820, "#5a3a1c", 5)
    if p.get("cross", True):
        line(c, 1520, 330, 1520, 620, RED, 40); line(c, 1400, 440, 1640, 440, RED, 40)
    ground(c, 820, "#5a4636", "#3a2c22")
    rect(c, 150, 700, 700, 150, "#8a6a4a"); rect(c, 150, 700, 700, 150, BLK, stroke=6)
    rect(c, 150, 650, 700, 70, "#d8d0b8"); rect(c, 150, 650, 700, 70, BLK, stroke=5)
    rect(c, 1000, 640, 60, 120, "#f4efd8"); rect(c, 1000, 640, 60, 120, BLK, stroke=4); rect(c, 960, 760, 140, 30, "#6a4424")
    fl = 36 + 8 * math.sin(T * 9); poly(c, [(1012, 640), (1030, 640 - fl), (1048, 640)], "#ffc23a")
    radial(c, 1030, 600, 700, "#ffb050", 90)
    mode = p.get("mode", "stand")
    from gfx import draw_kid
    if mode == "stand":
        bros(c, 560, 980, 0.95, T, p.get("e1", "sad"), p.get("e2", "scared"), gap=200)
    else:
        # Leo lying in bed, Javier kneeling beside
        c.save(); c.translate(560, 680); c.rotate(-84); c.scale(0.85, 0.85)
        draw_kid(c, "L", 0, 0, T, "lie", 1, "sad", (1, 0), 1.0); c.restore()
        path = skia.Path(); path.moveTo(420, 700); path.cubicTo(450, 600, 800, 600, 840, 660); path.lineTo(840, 720); path.lineTo(420, 720); path.close()
        c.drawPath(path, P("#8a7a5a")); c.drawPath(path, P(BLK, 255, 5))
        if p.get("cough_t", 1e9) < T and (T * 2.5) % 1 < 0.5:
            for k in range(3): circle(c, 200 - k * 26, 600 - k * 10, 10 + k * 4, WHITE, 160 - k * 40)
        bros_j = p.get("hammer", False) and T > p.get("hammer_t", 1e9)
        c.save(); c.translate(920, 1010); c.scale(0.95, 0.95); draw_kid(c, "J", 0, 0, T, "sit", -1, "scared", (-1, 0), 1.0)
        if bros_j:
            g = 0.5 + 0.5 * math.sin(T * 10); radial(c, 0, -200, 260, "#7fe0ff", int(190 * g))
        c.restore()
    rect(c, 0, 0, W, H, "#000018", 50)

def sc_black(c, T, t, u, p):
    rect(c, 0, 0, W, H, "#0a0a0e")
    for i, (s, k) in enumerate(p.get("lines", [])):
        kk = pop(T, wt(p["_pi"], k) if isinstance(k, str) else p["_t0"] + k)
        if kk > 0:
            sz = min(96, 1700 / measure(s, 1)); c.save(); c.translate(W / 2, 430 + i * 170); c.scale(kk, kk); label(c, s, 0, 0, sz, RED if i == 0 else WHITE, sw=18); c.restore()

def sc_usermap(c, T, t, u, p):
    z = lerp(1.0, 1.18, ease(u))
    c.save(); c.translate(1680, 920); c.scale(z, z); c.translate(-1680, -920)
    c.drawImageRect(USERMAP, skia.Rect.MakeWH(W, H), SAMP); c.restore()

# ---------------------------------------------------------------- diagrams (blue Canva background)
def bg(c): rect(c, 0, 0, W, H, SEA)

def human_icon(c, x, y, s):
    circle(c, x, y - 150 * s, 50 * s, "#f2c59c"); circle(c, x, y - 150 * s, 50 * s, BLK, stroke=6)
    circle(c, x - 18 * s, y - 158 * s, 6 * s, BLK); circle(c, x + 18 * s, y - 158 * s, 6 * s, BLK)
    path = skia.Path(); path.moveTo(x - 80 * s, y + 40 * s); path.cubicTo(x - 80 * s, y - 100 * s, x + 80 * s, y - 100 * s, x + 80 * s, y + 40 * s); path.close()
    c.drawPath(path, P("#3f8a5f")); c.drawPath(path, P(BLK, 255, 6))

def d_cycle(c, T, t, u, p):
    bg(c)
    label(c, p.get("title", "HOW THE PLAGUE SPREAD"), W / 2, 130, 76, WHITE)
    keys = p.get("keys", [0, 0, 0, 0])
    nodes = [(480, 470, "MARMOT" if p.get("marmot") else "RAT"), (960, 700, "FLEA"), (1440, 470, "HUMAN")]
    for i, (x, y, name) in enumerate(nodes):
        k = pop(T, keys[i])
        if k <= 0: continue
        c.save(); c.translate(x, y); c.scale(k, k)
        circle(c, 0, -40, 170, WHITE); circle(c, 0, -40, 170, BLK, stroke=7)
        if name == "RAT": rat(c, 20, 30, 2.4, T, 0, run=False)
        elif name == "MARMOT": marmot(c, 0, 80, 1.0, T)
        elif name == "FLEA": flea(c, -20, -50, 2.0, T)
        else: human_icon(c, 0, 50, 1.0)
        tag(c, name, 0, 175, 46)
        c.restore()
    ka = fade(T, keys[3], 1.0)
    if ka > 0:
        draw_arrow(c, curve_pts((640, 560), (800, 700), 0.25), ka, BLK, 12, 34)
        draw_arrow(c, curve_pts((1120, 700), (1280, 560), 0.25), ka, BLK, 12, 34)
        if p.get("loop"): draw_arrow(c, curve_pts((1290, 300), (630, 300), 0.15), ka, RED, 10, 30, dash=26, T=T)

def d_forms(c, T, t, u, p):
    bg(c); label(c, "3 FORMS OF PLAGUE", W / 2, 130, 76, WHITE)
    cols = [("BUBONIC", "flea bite", "~50% die", "#e8a33a"), ("SEPTICAEMIC", "in the blood", "almost all die", "#c0392b"), ("PNEUMONIC", "coughing", "almost all die", "#6a2a8a")]
    for i, (n, how, d, colr) in enumerate(cols):
        k = pop(T, p["keys"][i])
        if k <= 0: continue
        x = 380 + i * 580
        c.save(); c.translate(x, 600); c.scale(k, k)
        rect(c, -250 + 8, -330 + 10, 500, 680, "#000000", 90, r=30); rect(c, -250, -330, 500, 680, WHITE, r=30); rect(c, -250, -330, 500, 680, BLK, r=30, stroke=7)
        rect(c, -250, -330, 500, 110, colr, r=30); rect(c, -250, -260, 500, 40, colr); text(c, n, 0, -255, 50, WHITE)
        if i == 0: flea(c, -20, -70, 1.6, T)
        elif i == 1:
            for k2 in range(5): circle(c, -80 + k2 * 40, -80 + (k2 % 2) * 30, 26, "#c0392b"); circle(c, -80 + k2 * 40, -80 + (k2 % 2) * 30, 26, BLK, stroke=4)
        else:
            human_icon(c, -40, 20, 0.7)
            for k2 in range(3): circle(c, 50 + k2 * 36, -110 + k2 * 6, 14 + k2 * 5, "#c8c8d0", 220)
        text(c, how, 0, 130, 46, BLK, font=FONT_BOLD)
        text(c, d, 0, 250, 52, RED)
        c.restore()

def body(c, x, y, s, colr="#f2c59c"):
    circle(c, x, y - 380 * s, 70 * s, colr); circle(c, x, y - 380 * s, 70 * s, BLK, stroke=6)
    rect(c, x - 30 * s, y - 320 * s, 60 * s, 40 * s, colr)
    path = skia.Path(); path.addRoundRect(skia.Rect.MakeXYWH(x - 120 * s, y - 290 * s, 240 * s, 330 * s), 60 * s, 60 * s); c.drawPath(path, P(colr)); c.drawPath(path, P(BLK, 255, 6))
    for sx_ in (-1, 1):
        line(c, x + sx_ * 115 * s, y - 250 * s, x + sx_ * 200 * s, y - 20 * s, BLK, 64 * s); line(c, x + sx_ * 115 * s, y - 250 * s, x + sx_ * 200 * s, y - 20 * s, colr, 52 * s)
        line(c, x + sx_ * 60 * s, y + 20 * s, x + sx_ * 80 * s, y + 330 * s, BLK, 76 * s); line(c, x + sx_ * 60 * s, y + 20 * s, x + sx_ * 80 * s, y + 330 * s, colr, 64 * s)

def d_body(c, T, t, u, p):
    bg(c)
    x0 = 620
    body(c, x0, 620, 1.1)
    steps = p.get("steps", [])
    for i, (k, s) in enumerate(steps):
        kk = pop(T, k)
        if kk > 0: tag(c, s, 1380, 260 + i * 150, 50, RED if i == len(steps) - 1 else BLK, kk)
    if p.get("fever_t") and T > p["fever_t"]:
        a = fade(T, p["fever_t"]); radial(c, x0, 200, 220, "#ff3a2a", int(120 * a))
        for k in range(3): circle(c, x0 - 70 + k * 70, 150 + ((T * 50 + k * 20) % 40), 9, "#8fd3ff", int(255 * a))
    pts = p.get("nodes", [])
    for (k, name) in pts:
        if T < k: continue
        f = ease(clamp((T - k) / 0.8)); pl = 1 + 0.08 * math.sin(T * 6)
        pos = {"neck": [(x0 - 55, 650 - 380 * 1.1 + 70), (x0 + 55, 650 - 380 * 1.1 + 70)], "armpit": [(x0 - 125, 620 - 260 * 1.1), (x0 + 125, 620 - 260 * 1.1)],
               "groin": [(x0 - 70, 620 + 20 * 1.1), (x0 + 70, 620 + 20 * 1.1)]}[name]
        for (px, py) in pos:
            circle(c, px, py, 34 * f * pl, "#3a1a2a"); circle(c, px, py, 34 * f * pl, RED, stroke=6)
    if p.get("dark_t") and T > p["dark_t"]:
        a = fade(T, p["dark_t"], 1.5)
        for (px, py) in [(x0 - 220, 600), (x0 + 220, 600), (x0 - 90, 970), (x0 + 90, 970), (x0 + 18, 650 - 380 * 1.1 + 10)]:
            circle(c, px, py, 34, "#1a1a22", int(240 * a))

def d_causes(c, T, t, u, p):
    bg(c); label(c, "WHAT THEY BELIEVED", W / 2, 130, 76, WHITE)
    def ic_planets(c, x, y, t):
        for k, (dx, r, colr) in enumerate([(-60, 22, "#e8c88a"), (0, 30, "#e0b080"), (60, 18, "#d0502a")]): circle(c, x + dx, y - k * 6, r, colr); circle(c, x + dx, y - k * 6, r, BLK, stroke=4)
    def ic_air(c, x, y, t):
        for k in range(3):
            path = skia.Path(); path.moveTo(x - 80, y - 30 + k * 30)
            path.cubicTo(x - 30, y - 60 + k * 30, x + 10, y + k * 30, x + 80, y - 30 + k * 30); c.drawPath(path, P("#6aa03a", 255, 12))
    def ic_god(c, x, y, t):
        cross_staff(c, x, y + 20, 0.6)
        for k in range(8):
            a = k / 8 * math.tau; line(c, x + math.cos(a) * 70, y - 40 + math.sin(a) * 70, x + math.cos(a) * 100, y - 40 + math.sin(a) * 100, "#ffc93a", 7)
    items = [("PLANETS", ic_planets), ("BAD AIR", ic_air), ("GOD'S PUNISHMENT", ic_god)]
    for i, (n, ic) in enumerate(items):
        x = 380 + i * 580
        card(c, x, 600, 480, 440, n, ic, pop(T, p["keys"][i]), T)
        big_x(c, x, 560, 130, pop(T, p["x_t"] + i * 0.25) if p.get("x_t") else 0)
    if p.get("x_t") and T > p["x_t"] + 0.8:
        tag(c, "REAL CAUSE: A BACTERIUM", W / 2, 900, 54, RED, pop(T, p["x_t"] + 0.8))

def d_mask(c, T, t, u, p):
    bg(c)
    eg(c, 700, 1060, 1.6, T, kind="plague", face=-1, item="stick")
    parts = [("HERBS + PERFUME", (560, 500), (1300, 250)), ("GLASS EYES", (680, 440), (1300, 400)), ("LONG WAXED COAT", (740, 860), (1300, 560)),
             ("LEATHER GLOVES", (800, 780), (1300, 720)), ("STICK", (560, 900), (1300, 860))]
    for i, (n, a, b) in enumerate(parts):
        k = p["keys"][i] if i < len(p["keys"]) else 1e9
        kk = pop(T, k)
        if kk > 0:
            draw_arrow(c, [ (b[0] - 30, b[1]), a], fade(T, k, 0.4), RED, 8, 26)
            tag(c, n, b[0] + 220, b[1] + 6, 42, BLK, kk)

def d_pop(c, T, t, u, p):
    bg(c); label(c, p.get("title", "EUROPE"), W / 2, 130, 76, WHITE)
    off_t = p.get("off_t", 1e9)
    for r in range(4):
        for k in range(12):
            i = r * 12 + k; x = 340 + k * 112; y = 330 + r * 150
            dead = (i % 3 == 1) and T > off_t + (i / 48) * 1.5
            person_icon(c, x, y, 0.9, "#9a9a9a" if dead else LAND, 255 if not dead else 150)
    kk = pop(T, p.get("num_t", 1e9))
    if kk > 0: tag(c, p.get("num", "25-50 MILLION DEAD"), W / 2, 900, 64, RED, kk)

def d_wages(c, T, t, u, p):
    bg(c); label(c, "PEASANT WAGES", W / 2, 130, 76, WHITE)
    rect(c, 360, 900, 1200, 8, BLK)
    bars = [("BEFORE 1348", 0.35, p["keys"][0], "#9a9a9a"), ("AFTER 1350", 0.85, p["keys"][1], LAND)]
    for i, (n, h, k, colr) in enumerate(bars):
        f = ease(clamp((T - k) / 1.2)) if T > k else 0
        x = 560 + i * 560; hh = 600 * h * f
        if f > 0:
            rect(c, x - 130, 900 - hh, 260, hh, colr); rect(c, x - 130, 900 - hh, 260, hh, BLK, stroke=6)
            for j in range(int(hh / 70)): coin(c, x, 870 - j * 70, 26)
            text(c, n, x, 970, 48, WHITE, stroke=10, stroke_color=BLK)
    if T > p.get("law_t", 1e9):
        tag(c, "1351: KING'S LAW TO STOP IT", 1300, 300, 44, BLK, pop(T, p["law_t"]))
        big_x(c, 1300, 300, 70, pop(T, p.get("fail_t", 1e9)))

def d_timeline(c, T, t, u, p):
    bg(c); label(c, "THE PLAGUE KEPT COMING BACK", W / 2, 130, 70, WHITE)
    x0, x1, y = 160, 1760, 620
    f = ease(clamp((T - p["_t0"]) / 1.5)); line(c, x0, y, lerp(x0, x1, f), y, BLK, 12)
    evs = [(1347, "BLACK DEATH"), (1361, ""), (1374, ""), (1400, ""), (1438, ""), (1478, ""), (1522, ""), (1576, ""), (1630, ""), (1656, "ROME 1656"), (1665, ""), (1679, "")]
    for i, (yr, n) in enumerate(evs):
        x = lerp(x0, x1, (yr - 1340) / (1700 - 1340))
        k = p["_t0"] + 0.6 + (i / len(evs)) * p.get("span", 5)
        if i == 0: k = p["_t0"] + 0.3
        kk = pop(T, k)
        if kk <= 0: continue
        big = yr in (1347, 1656)
        circle(c, x, y, (30 if big else 20) * kk, RED); circle(c, x, y, (30 if big else 20) * kk, WHITE, stroke=6)
        if yr in (1347, 1400, 1500, 1600, 1656) or i in (3, 6): text(c, str(yr), x, y + 80, 40, WHITE, stroke=8, stroke_color=BLK)
        if n: tag(c, n, x, y - 110, 44, RED, kk)
    if T > p.get("y300_t", 1e9): tag(c, "300+ YEARS", W / 2, 880, 64, RED, pop(T, p["y300_t"]))

def d_big(c, T, t, u, p):
    bg(c)
    for i, (s, k, size, colr) in enumerate(p["lines"]):
        kk = pop(T, wt(p["_pi"], k) if isinstance(k, str) else p["_t0"] + k)
        if kk > 0:
            size = min(size, 1760 / measure(s, 1)); c.save(); c.translate(W / 2, p.get("y0", 420) + i * p.get("dy", 210)); c.scale(kk, kk); label(c, s, 0, 0, size, colr, sw=size * 0.15); c.restore()
    if p.get("icons") == "people":
        k = p.get("ic_t", 1e9)
        if T > k:
            for i in range(3):
                dead = i == 1 and T > k + 0.8
                person_icon(c, 760 + i * 200, 920, 1.2, "#9a9a9a" if dead else LAND)
                if dead: line(c, 700 + i * 200 - 0, 800, 820 + i * 200 - 0, 960, RED, 16); line(c, 820 + i * 200, 800, 700 + i * 200, 960, RED, 16)
    if p.get("icons") == "dna":
        kk = pop(T, p.get("ic_t", 1e9))
        if kk > 0:
            c.save(); c.translate(W / 2, 880); c.scale(kk, kk)
            for k in range(14):
                x = -330 + k * 50; a = math.sin(k * 0.7 + T * 2)
                line(c, x, -60 * a, x, 60 * a, "#ffffff", 5); circle(c, x, -60 * a, 12, RED); circle(c, x, 60 * a, 12, "#ffc93a")
            c.restore()

SCENES = dict(port=sc_port, deck=sc_deck, storm=sc_storm, mountains=sc_mountains, camp=sc_camp, trebuchet=sc_trebuchet, dirty=sc_dirty, scholar=sc_scholar,
              planets=sc_planets, apothecary=sc_apothecary, pope=sc_pope, pit=sc_pit, village=sc_village, procession=sc_procession, smoke=sc_city_smoke,
              harvest=sc_harvest, revolt=sc_revolt, renaissance=sc_renaissance, venice=sc_venice, lab=sc_lab, rome=sc_rome, room=sc_room, black=sc_black,
              usermap=sc_usermap, cycle=d_cycle, forms=d_forms, body=d_body, causes=d_causes, mask=d_mask, pop=d_pop, wages=d_wages, timeline=d_timeline,
              big=d_big, map=map_shot)
