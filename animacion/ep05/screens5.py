import math, random, skia
from gfx import *
from screens import paper_bg, header, fit, label, check, cross
from screens2 import bar
from scenes5 import amphora, roman, colosseum

def f_garum(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "GARUM: ROME'S KETCHUP", t)
    c.save(); fit(c, R)
    steps = [("FISH GUTS", "#b06a5a"), ("+ SALT", "#e8e8e8"), ("+ SUN", "#ffc93c"), ("= MONTHS", "#7a5a2a")]
    for i, (s, colr) in enumerate(steps):
        k = back_out(clamp((t - 0.2 - i * 0.5) * 3))
        if k <= 0: continue
        x = 140 + i * 240
        c.save(); c.translate(x, 300); c.scale(k, k)
        circle(c, 0, 0, 80, "#ffffff"); circle(c, 0, 0, 80, OUTLINE, stroke=5)
        if i == 0:
            oval(c, 0, 0, 50, 22, colr); poly(c, [(46, 0), (70, -20), (70, 20)], colr)
        elif i == 1:
            for j in range(9): rect(c, -30 + (j % 3) * 22, -30 + (j // 3) * 22, 14, 14, colr); 
        elif i == 2:
            circle(c, 0, 0, 36, colr)
        else:
            amphora(c, 0, 50, 0.7)
        c.restore(); label(c, s, x, 440, 34)
    text(c, "THEY PUT IT ON EVERYTHING", 500, 600, 44, "#e0523a", a=int(255 * clamp((t - 2.3) * 2)))
    c.restore()

def f_bread(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "STONE IN THE BREAD", t)
    c.save(); fit(c, R)
    circle(c, 250, 320, 160, "#9a8a6a"); circle(c, 250, 320, 160, OUTLINE, stroke=6)
    for k in range(4): circle(c, 250, 320, 40 + k * 30, OUTLINE, stroke=3)
    rnd = random.Random(1)
    oval(c, 700, 330, 180, 110, "#c8a46a"); oval(c, 700, 330, 180, 110, OUTLINE, stroke=6)
    for _ in range(30): circle(c, 700 + rnd.uniform(-140, 140), 330 + rnd.uniform(-80, 80), 6, "#5a5048")
    text(c, "→", 470, 350, 80, "#2b2f3a")
    text(c, "IT WORE DOWN THEIR TEETH", 500, 600, 42, "#e0523a", a=int(255 * clamp((t - 1.2) * 2)))
    c.restore()

def f_slaves(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ENSLAVED IN ROME", t)
    c.save(); fit(c, R)
    for k in range(5):
        kk = back_out(clamp((t - 0.2 - k * 0.25) * 3))
        if kk <= 0: continue
        x = 180 + k * 160
        c.save(); c.translate(x, 470); c.scale(kk * 0.6, kk * 0.6)
        roman(c, 0, 0, "#9a8a6a" if k == 4 else "#c9b48a", 1.0, t, 1, "slave" if k == 4 else "tunic", seed=k)
        c.restore()
    text(c, "UP TO 1 IN 4 OR 5 PEOPLE", 500, 620, 44, "#e0523a", a=int(255 * clamp((t - 1.5) * 2)))
    c.restore()

def f_sponge(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE SHARED SPONGE", t)
    c.save(); fit(c, R)
    rect(c, 100, 420, 800, 60, "#d8ccb0"); rect(c, 100, 420, 800, 60, OUTLINE, stroke=5)
    rect(c, 100, 520, 800, 30, "#4a8ab0")
    for k in range(5): oval(c, 180 + k * 160, 430, 40, 12, "#2a2018")
    k = clamp(t / 2)
    x = lerp(160, 760, k)
    line(c, x, 540, x + 70, 280, "#8a6a4a", 12); oval(c, x + 80, 262, 46, 36, "#d8b86a"); oval(c, x + 80, 262, 46, 36, OUTLINE, stroke=4)
    text(c, "xylospongium", 500, 640, 42, "#6b5a3a", font=FONT_BOLD)
    c.restore()

def f_aqueduct(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "WATER BY GRAVITY ALONE", t)
    c.save(); fit(c, R)
    line(c, 80, 160, 920, 360, "#4a8ab0", 18)
    for k in range(8):
        x = 120 + k * 105; y = 170 + k * 25
        rect(c, x, y + 10, 60, 420 - y, "#c8b08a"); rect(c, x, y + 10, 60, 420 - y, OUTLINE, stroke=3)
    k = (t * 0.6) % 1
    for j in range(6): circle(c, 80 + ((k + j / 6) % 1) * 840, 160 + ((k + j / 6) % 1) * 200, 10, "#bfe8ff")
    text(c, "UP TO 90+ KM", 500, 540, 50, "#2a6fb0")
    text(c, "PLUMBUM (lead) → PLUMBER", 500, 620, 40, "#e0523a", font=FONT_BOLD, a=int(255 * clamp((t - 1.2) * 2)))
    c.restore()

def f_strigil(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "NO SOAP. OIL + SCRAPER", t)
    c.save(); fit(c, R)
    c.save(); c.translate(300, 560); roman(c, 0, 0, "#d8ccb0", 1.0, t, 1, "tunic", seed=3); c.restore()
    c.save(); c.translate(560, 300 + math.sin(t * 4) * 60); c.rotate(-30)
    path = skia.Path(); path.moveTo(0, 0); path.quadTo(90, -20, 140, 50); c.drawPath(path, P("#c9a84a", 255, 16)); c.restore()
    label(c, "STRIGIL", 720, 300, 44)
    text(c, "fans bought gladiator sweat", 600, 620, 34, "#6b5a3a", font=FONT_BOLD, a=int(255 * clamp((t - 1.2) * 2)))
    c.restore()

def f_auctoratus(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SELLING YOURSELF", t)
    c.save(); fit(c, R)
    rect(c, 300, 120, 400, 460, "#efe2c0", r=10); rect(c, 300, 120, 400, 460, OUTLINE, r=10, stroke=6)
    for k in range(8): line(c, 340, 180 + k * 40, 660, 180 + k * 40, "#9a8a6a", 4)
    text(c, "AUCTORATUS", 500, 160, 38, "#a8322a")
    k = clamp((t - 0.5) / 1.0)
    path = skia.Path(); path.moveTo(380, 520)
    for j in range(int(12 * k)): path.lineTo(380 + j * 20, 520 + (-12 if j % 2 else 12))
    c.drawPath(path, P("#1d1a22", 255, 5))
    text(c, "FREEDOM → BED + FOOD + FEE", 500, 660, 40, "#e0523a", a=int(255 * clamp((t - 1.5) * 2)))
    c.restore()

def f_survive(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "MOST GLADIATORS SURVIVED", t)
    c.save(); fit(c, R)
    c.save(); c.translate(500, 420); c.scale(1.4, 1.4)
    rect(c, -40, -40, 80, 120, "#f2c59c", r=30); rect(c, -40, -40, 80, 120, OUTLINE, r=30, stroke=5)
    k = clamp(t / 0.8); rect(c, -14, -40 - 110 * k, 28, 110 * k + 20, "#f2c59c", r=14); rect(c, -14, -40 - 110 * k, 28, 110 * k + 20, OUTLINE, r=14, stroke=4)
    c.restore()
    text(c, "ONE FINGER UP = I SURRENDER", 500, 640, 44, "#2a6fb0", a=int(255 * clamp((t - 1.0) * 2)))
    c.restore()

def f_diet(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE BARLEY MEN", t)
    c.save(); fit(c, R)
    path = skia.Path(); path.moveTo(220, 260); path.lineTo(480, 260); path.quadTo(470, 460, 350, 470); path.quadTo(230, 460, 220, 260); path.close()
    c.drawPath(path, P("#8a6a4a")); c.drawPath(path, P(OUTLINE, 255, 6))
    oval(c, 350, 262, 130, 22, "#d8c08a")
    for j in range(12): circle(c, 260 + (j % 6) * 32, 258 + (j // 6) * 10, 8, "#a8884a")
    label(c, "BARLEY + BEANS", 350, 560, 38)
    rect(c, 620, 220, 160, 260, "#cfd8dc", r=20); rect(c, 620, 220, 160, 260, OUTLINE, r=20, stroke=6)
    rect(c, 620, 340, 160, 140, "#9a9a9a", 200, r=20)
    label(c, "ASH DRINK", 700, 560, 38)
    text(c, "studied from real gladiator bones", 500, 650, 32, "#6b5a3a", font=FONT_BOLD, a=int(255 * clamp((t - 1) * 2)))
    c.restore()

def f_colosseum(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE COLOSSEUM", t)
    c.save(); fit(c, R)
    colosseum(c, 500, 420, 640, 260)
    rows = [("~50,000 SEATS", "#2a6fb0"), ("SAILS FOR SHADE", "#6b5a3a"), ("TUNNELS + ELEVATORS BELOW", "#e0523a")]
    for i, (s, colr) in enumerate(rows):
        text(c, s, 500, 520 + i * 60, 40, colr, a=int(255 * clamp((t - 0.4 - i * 0.6) * 2)))
    c.restore()

def tbc_rome(c, W, H, t, u, p, R):
    pass

SCREENS5 = {"f_garum": f_garum, "f_bread": f_bread, "f_slaves": f_slaves, "f_sponge": f_sponge, "f_aqueduct": f_aqueduct, "f_strigil": f_strigil,
            "f_auctoratus": f_auctoratus, "f_survive": f_survive, "f_diet": f_diet, "f_colosseum": f_colosseum}
