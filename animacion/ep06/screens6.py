import math, random, skia
from gfx import *
from screens import paper_bg, header, fit, label, check, cross
from scenes6 import viking, longship, cow, fire

def _fade(t, t0): return int(255 * clamp((t - t0) * 2))
def _pop(t, t0): return back_out(clamp((t - t0) * 3))

def helmet(c, x, y, s, horns):
    c.save(); c.translate(x, y); c.scale(s, s)
    if horns:
        for d in (-1, 1):
            path = skia.Path(); path.moveTo(d * 70, -40); path.quadTo(d * 170, -60, d * 150, -190); path.quadTo(d * 130, -90, d * 60, -80); path.close()
            c.drawPath(path, P("#efe6d2")); c.drawPath(path, P(OUTLINE, 255, 5))
    path = skia.Path(); path.moveTo(-100, 20); path.quadTo(-100, -130, 0, -128); path.quadTo(100, -130, 100, 20); path.close()
    c.drawPath(path, P("#8a929a")); c.drawPath(path, P(OUTLINE, 255, 6))
    rect(c, -100, 0, 200, 22, "#6a7078"); rect(c, -12, 0, 24, 80, "#8a929a"); rect(c, -12, 0, 24, 80, OUTLINE, stroke=4)
    c.restore()

def f_horns(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "NO HORNS!", t)
    c.save(); fit(c, R)
    helmet(c, 270, 380, _pop(t, 0.2) * 1.3, True); helmet(c, 730, 380, _pop(t, 0.6) * 1.3, False)
    cross(c, 380, 200, clamp((t - 0.9) * 3), 46); check(c, 840, 200, clamp((t - 1.2) * 3), 46)
    label(c, "MYTH (OPERA, 1876)", 270, 580, 34); label(c, "REAL", 730, 580, 34)
    text(c, "0 HORNED HELMETS FOUND", 500, 670, 42, "#e0523a", a=_fade(t, 1.6))
    c.restore()

def f_thrall(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THRALLS: VIKING SLAVES", t)
    c.save(); fit(c, R)
    c.save(); c.translate(260, 560); k = _pop(t, 0.2); c.scale(k, k); viking(c, 0, 0, 1.1, t, 1, "thrall", seed=11); c.restore()
    rows = ["NO RIGHTS", "COULD BE SOLD", "IRON COLLARS"]
    for i, s in enumerate(rows):
        a = _fade(t, 0.6 + i * 0.5)
        if a: cross(c, 540, 220 + i * 140, clamp((t - 0.6 - i * 0.5) * 3), 34); text(c, s, 600, 240 + i * 140, 46, "#2b2f3a", font=FONT_BOLD, align="left", a=a)
    c.restore()

def f_longhouse(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ANIMALS LIVED INSIDE", t)
    c.save(); fit(c, R)
    path = skia.Path(); path.moveTo(60, 560); path.quadTo(500, 60, 940, 560); path.close()
    c.drawPath(path, P("#7a9a5a")); c.drawPath(path, P(OUTLINE, 255, 6))
    rect(c, 60, 560, 880, 30, "#5a3a22")
    fire(c, 360, 560, t, 0.6)
    for k in range(2): viking(c, 220 + k * 120, 556, 0.5, t, 1, ["warrior", "woman"][k], seed=k + 3)
    cow(c, 700, 560, 0.7 * _pop(t, 0.4), -1, t)
    k = clamp((t - 1.0) / 1.5)
    for i in range(3):
        y = 400 - i * 50
        line(c, 650, y, lerp(650, 430, k), y, "#e0523a", 8)
        if k > 0.9: poly(c, [(430, y - 14), (400, y), (430, y + 14)], "#e0523a")
    text(c, "THEIR HEAT WARMED THE HOUSE", 500, 670, 40, "#e0523a", a=_fade(t, 1.8))
    c.restore()

def f_bowl(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ONE BOWL FOR EVERYONE", t)
    c.save(); fit(c, R)
    steps = ["WASH", "COMB", "BLOW NOSE", "SPIT", "NEXT!"]
    for i, s in enumerate(steps):
        k = _pop(t, 0.2 + i * 0.45)
        if k <= 0: continue
        x = 110 + i * 195
        c.save(); c.translate(x, 330); c.scale(k, k)
        circle(c, 0, 0, 80, "#ffffff"); circle(c, 0, 0, 80, OUTLINE, stroke=5)
        draw_bowl(c, 0, 20, 0.8, 1.0 - i * 0.0, bread=False)
        if i >= 2: oval(c, 0, 0, 40, 10, "#9ab04a", 90 + i * 30)
        c.restore(); label(c, s, x, 460, 30)
    text(c, "IBN FADLAN, 922 AD", 500, 620, 40, "#6b5a3a", a=_fade(t, 2.6))
    c.restore()

def f_saturday(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SATURDAY = WASHING DAY", t)
    c.save(); fit(c, R)
    text(c, "LAUGARDAGR", 500, 250, 100, "#2a6fb0", a=_fade(t, 0.2))
    text(c, "= \"WASHING DAY\"", 500, 340, 50, "#2b2f3a", font=FONT_BOLD, a=_fade(t, 0.7))
    items = ["COMB", "TWEEZERS", "EAR SPOON"]
    for i, s in enumerate(items):
        k = _pop(t, 1.1 + i * 0.4)
        if k <= 0: continue
        x = 220 + i * 280
        c.save(); c.translate(x, 480); c.scale(k, k)
        if i == 0:
            rect(c, -70, -30, 140, 30, "#d8c8a0", r=6)
            for j in range(12): line(c, -64 + j * 11.5, 0, -64 + j * 11.5, 40, "#d8c8a0", 6)
        elif i == 1:
            line(c, -10, -50, -24, 50, "#b0a090", 10); line(c, 10, -50, 24, 50, "#b0a090", 10)
        else:
            line(c, 0, -50, 0, 40, "#c0a060", 8); circle(c, 0, 50, 12, "#c0a060")
        c.restore(); label(c, s, x, 590, 32)
    c.restore()

def f_firestarter(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "VIKING FIRE STARTER", t)
    c.save(); fit(c, R)
    steps = ["MUSHROOM", "+ BOIL", "+ URINE", "= FIRE"]
    for i, s in enumerate(steps):
        k = _pop(t, 0.2 + i * 0.5)
        if k <= 0: continue
        x = 140 + i * 240
        c.save(); c.translate(x, 320); c.scale(k, k)
        circle(c, 0, 0, 85, "#ffffff"); circle(c, 0, 0, 85, OUTLINE, stroke=5)
        if i == 0: oval(c, 0, 0, 60, 30, "#a8785a"); oval(c, 0, 10, 50, 14, "#e8d8b8")
        elif i == 1: rect(c, -40, -20, 80, 60, "#5a5a5a", r=10); [circle(c, -20 + j * 20, -34 - (t * 30 + j * 10) % 30, 8, "#d0d8e0") for j in range(3)]
        elif i == 2: rect(c, -24, -50, 48, 90, "#e8d040", r=12); rect(c, -24, -50, 48, 90, OUTLINE, r=12, stroke=4)
        else: fire(c, 0, 40, t, 0.6)
        c.restore(); label(c, s, x, 460, 32)
    c.restore()

def f_meals(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ONLY 2 MEALS A DAY", t)
    c.save(); fit(c, R)
    for i, (lab, colr) in enumerate((("MORNING", "#ffc93c"), ("EVENING", "#5a6ab0"))):
        k = _pop(t, 0.3 + i * 0.6); x = 290 + i * 420
        c.save(); c.translate(x, 330); c.scale(k, k)
        circle(c, 0, -60, 60, colr); draw_bowl(c, 0, 110, 1.2, 1.0, bread=True)
        c.restore(); label(c, lab, x, 560, 40)
    text(c, "BEER EVEN FOR KIDS", 500, 660, 42, "#e0523a", a=_fade(t, 1.6))
    c.restore()

def f_teeth(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "FILED TEETH", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    c.save(); c.translate(500, 340); c.scale(k, k)
    oval(c, 0, 0, 330, 150, "#b0404a"); oval(c, 0, 0, 330, 150, OUTLINE, stroke=8)
    for i in range(6):
        x = -250 + i * 100
        rect(c, x, -110, 90, 150, "#fbf6e8", r=16); rect(c, x, -110, 90, 150, OUTLINE, r=16, stroke=5)
        if 1 <= i <= 4:
            for j in range(2):
                kk = clamp((t - 0.8 - i * 0.15) * 3)
                if kk: line(c, x + 10, -50 + j * 30, x + 10 + 70 * kk, -50 + j * 30, "#5a4a3a", 7)
    c.restore()
    text(c, "NOBODY KNOWS EXACTLY WHY", 500, 640, 42, "#e0523a", a=_fade(t, 1.8))
    c.restore()

def f_thing(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE THING: VIKING COURT", t)
    c.save(); fit(c, R)
    rows = [("NO PRISONS", False), ("NO POLICE", False), ("A LAW SPEAKER", True)]
    for i, (s, ok) in enumerate(rows):
        kk = clamp((t - 0.3 - i * 0.6) * 3)
        if kk <= 0: continue
        y = 150 + i * 170
        rect(c, 120, y, 760, 120, "#ffffff", r=20); rect(c, 120, y, 760, 120, OUTLINE, r=20, stroke=5)
        (check if ok else cross)(c, 190, y + 60, kk, 40); text(c, s, 260, y + 78, 46, "#2b2f3a", font=FONT_BOLD, align="left")
    text(c, "LAWS KEPT BY MEMORY", 500, 690, 40, "#e0523a", a=_fade(t, 2.2))
    c.restore()

def f_women(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "VIKING WOMEN COULD...", t)
    c.save(); fit(c, R)
    c.save(); c.translate(200, 600); k = _pop(t, 0.2); c.scale(k, k); viking(c, 0, 0, 1.2, t, 1, "woman", seed=5, colr="#3a6a8a"); c.restore()
    rows = ["OWN LAND", "RUN THE FARM", "ASK FOR DIVORCE"]
    for i, s in enumerate(rows):
        a = _fade(t, 0.6 + i * 0.5)
        if a: check(c, 430, 220 + i * 140, clamp((t - 0.6 - i * 0.5) * 3), 34); text(c, s, 490, 240 + i * 140, 46, "#2b2f3a", font=FONT_BOLD, align="left", a=a)
    c.restore()

def f_holmgang(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "HOLMGANG: THE DUEL", t)
    c.save(); fit(c, R)
    poly(c, [(250, 300), (750, 300), (830, 460), (170, 460)], "#8a3a2a"); poly(c, [(250, 300), (750, 300), (830, 460), (170, 460)], OUTLINE, stroke=5)
    text(c, "≈ 3 m", 500, 400, 50, "#ffffff", a=_fade(t, 0.4))
    rows = ["3 SHIELDS EACH", "STEP OUT = COWARD", "FIRST BLOOD = END"]
    for i, s in enumerate(rows): text(c, s, 500, 540 + i * 60, 42, "#2b2f3a" if i < 2 else "#e0523a", font=FONT_BOLD, a=_fade(t, 0.8 + i * 0.5))
    c.restore()

def f_outlaw(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "OUTLAWRY", t)
    c.save(); fit(c, R)
    c.save(); c.translate(500, 470); k = _pop(t, 0.2); c.scale(k, k); viking(c, 0, 0, 1.0, t, 1, "warrior", seed=7, expr="sad"); c.restore()
    for i, s in enumerate(("NO LAND", "NO FAMILY", "NO PROTECTION")):
        x = [180, 500, 820][i]
        cross(c, x, 560, clamp((t - 0.6 - i * 0.4) * 3), 30); label(c, s, x, 630, 30)
    text(c, "ANYONE COULD KILL HIM", 500, 710, 44, "#e0523a", a=_fade(t, 2.0))
    c.restore()

def f_longship(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE LONGSHIP", t)
    c.save(); fit(c, R)
    rect(c, 60, 400, 880, 260, "#6a9ac0", 200)
    c.save(); c.translate(500, 420); c.scale(0.55, 0.55); longship(c, 0, 0, 1.0, t, 1, sail=True, rowers=8); c.restore()
    k = clamp((t - 0.8) * 2)
    line(c, 900, 420, 900, lerp(420, 460, k), "#e0523a", 8)
    text(c, "ONLY ~1 m DEEP", 660, 600, 40, "#e0523a", a=_fade(t, 1.0))
    text(c, "SEA + RIVERS + BEACHES", 500, 720, 42, "#2b2f3a", font=FONT_BOLD, a=_fade(t, 1.6))
    c.restore()

def f_berserker(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "BERSERKERS", t)
    c.save(); fit(c, R)
    c.save(); c.translate(260, 600); k = _pop(t, 0.2); c.scale(k, k); viking(c, 0, 0, 1.2, t, 1, "berserker", seed=9, expr="shout", shield="#a8322a"); c.restore()
    for i, s in enumerate(("WILD RAGE", "BIT THEIR SHIELDS", "FELT NO PAIN?")):
        text(c, s, 520, 220 + i * 110, 46, "#2b2f3a", font=FONT_BOLD, align="left", a=_fade(t, 0.6 + i * 0.5))
    text(c, "HENBANE? NOBODY KNOWS", 520, 600, 38, "#e0523a", align="left", a=_fade(t, 2.2))
    c.restore()

def f_sunstone(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE SUNSTONE", t)
    c.save(); fit(c, R)
    rect(c, 60, 100, 880, 420, "#b8c4cc");
    for k in range(5): oval(c, 150 + k * 180, 260 + (k % 2) * 60, 160, 50, "#e8ecef", 200)
    s = _pop(t, 0.4)
    c.save(); c.translate(560, 330); c.scale(s, s)
    poly(c, [(-80, -60), (60, -80), (100, 50), (-50, 80)], "#eaf6ff", 200); poly(c, [(-80, -60), (60, -80), (100, 50), (-50, 80)], OUTLINE, stroke=5)
    c.restore()
    k = clamp((t - 1.2) * 2)
    if k: radial(c, 760, 200, 160 * k, "#fff0a0", 230); circle(c, 760, 200, 40 * k, "#ffe060")
    text(c, "FINDS THE SUN THROUGH FOG", 500, 620, 42, "#e0523a", a=_fade(t, 1.6))
    c.restore()

def f_lindisfarne(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "793 AD: LINDISFARNE", t)
    c.save(); fit(c, R)
    rect(c, 60, 90, 880, 560, "#9ac0d8")
    poly(c, [(560, 90), (940, 90), (940, 420), (820, 520), (700, 400), (620, 250)], "#8aa86a")   # Norway
    poly(c, [(140, 260), (260, 200), (320, 300), (300, 460), (360, 620), (180, 650), (200, 480), (120, 380)], "#8aa86a")   # Britain
    for poly_pts in ([(560, 90), (940, 90), (940, 420), (820, 520), (700, 400), (620, 250)], [(140, 260), (260, 200), (320, 300), (300, 460), (360, 620), (180, 650), (200, 480), (120, 380)]):
        poly(c, poly_pts, OUTLINE, stroke=4)
    label(c, "NORWAY", 800, 260, 32); label(c, "ENGLAND", 230, 560, 30)
    k = clamp((t - 0.5) / 1.6)
    path = skia.Path(); path.moveTo(700, 420); path.quadTo(520, 420, 330, 330)
    m = skia.PathMeasure(path, False); seg = skia.Path(); m.getSegment(0, m.getLength() * k, seg, True)
    c.drawPath(seg, P("#e0523a", 255, 10))
    if k >= 1: circle(c, 325, 328, 18, "#e0523a"); text(c, "THE VIKING AGE BEGINS", 500, 710, 40, "#e0523a", a=_fade(t, 2.1))
    c.restore()

def f_gospels(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE LINDISFARNE GOSPELS", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    c.save(); c.translate(500, 340); c.scale(k, k)
    rect(c, -260, -180, 250, 360, "#f4ead0"); rect(c, 10, -180, 250, 360, "#f4ead0")
    for x0 in (-260, 10):
        rect(c, x0, -180, 250, 360, OUTLINE, stroke=5)
        for j in range(6): circle(c, x0 + 125 + math.cos(j) * 70, math.sin(j) * 70, 26, ["#c0392b", "#2a6fb0", "#e0b040"][j % 3])
        c.drawCircle(x0 + 125, 0, 100, P("#e0b040", 255, 8))
    c.restore()
    text(c, "~700 AD  →  TODAY IN LONDON", 500, 640, 42, "#e0523a", a=_fade(t, 1.2))
    c.restore()

def f_freed(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "A THRALL COULD BE FREED", t)
    c.save(); fit(c, R)
    for i, s in enumerate(("AS A REWARD", "OR BUY FREEDOM", "THEN... A FEAST")):
        check(c, 220, 230 + i * 140, clamp((t - 0.3 - i * 0.5) * 3), 36); text(c, s, 290, 250 + i * 140, 48, "#2b2f3a", font=FONT_BOLD, align="left", a=_fade(t, 0.3 + i * 0.5))
    c.restore()

SCREENS6 = {k: v for k, v in globals().items() if k.startswith("f_")}
