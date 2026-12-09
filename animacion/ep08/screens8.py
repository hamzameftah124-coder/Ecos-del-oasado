import math, random, skia
from gfx import *
from screens import paper_bg, header, fit, label, check, cross
from scenes8 import eg, pyramid

def _fade(t, t0): return int(255 * clamp((t - t0) * 2))
def _pop(t, t0): return back_out(clamp((t - t0) * 3))
RED = "#e0523a"; INK = "#2b2f3a"; GOLD = "#c8962a"

def _fig(c, x, y, s, t, t0, **k):
    kk = _pop(t, t0)
    if kk <= 0: return
    c.save(); c.translate(x, y); c.scale(kk, kk); eg(c, 0, 0, s, t, k.pop("face", 1), **k); c.restore()

def _rows(c, t, items, x=420, y0=200, dy=130, t0=0.6, good=False, size=44):
    for i, s in enumerate(items):
        a = _fade(t, t0 + i * 0.5)
        if a:
            g = good[i] if isinstance(good, (list, tuple)) else good
            (check if g else cross)(c, x, y0 + i * dy, clamp((t - t0 - i * 0.5) * 3), 32)
            text(c, s, x + 60, y0 + 18 + i * dy, size, INK, font=FONT_BOLD, align="left", a=a)

def _pyr(c, x, y, s, t, t0):
    k = _pop(t, t0)
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k); pyramid(c, 0, 0, 300, 290, 1.0, scaff=False); c.restore()

def _jar(c, x, y, s=1.0, colr="#b8704a"):
    c.save(); c.translate(x, y); c.scale(s, s)
    path = skia.Path(); path.moveTo(-30, 0); path.quadTo(-50, -70, -18, -100); path.lineTo(18, -100); path.quadTo(50, -70, 30, 0); path.close()
    c.drawPath(path, P(colr)); c.drawPath(path, P(OUTLINE, 255, 4)); rect(c, -20, -112, 40, 14, mixc(colr, "#000000", 0.2)); rect(c, -20, -112, 40, 14, OUTLINE, stroke=3)
    c.restore()

def _bread(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    path = skia.Path(); path.moveTo(-60, 0); path.quadTo(0, -110, 60, 0); path.close(); c.drawPath(path, P("#c8883a")); c.drawPath(path, P(OUTLINE, 255, 4))
    for k in range(3): line(c, -30 + k * 30, -30, -20 + k * 30, -55, "#8a5a20", 4)
    c.restore()

def f_old(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "HOW OLD IS IT?", t)
    c.save(); fit(c, R)
    k = clamp((t - 0.3) / 1.0)
    rect(c, 80, 380, 840 * k, 16, INK, r=8)
    for i, (x, yr, name, colr) in enumerate(((100, "2560 BC", "PYRAMID", GOLD), (560, "30 BC", "CLEOPATRA", RED), (900, "1969", "MOON LANDING", "#2a6ab0"))):
        a = _fade(t, 0.6 + i * 0.6)
        if not a: continue
        circle(c, x, 388, 22, colr); circle(c, x, 388, 22, OUTLINE, stroke=4)
        text(c, yr, x, 330, 40, INK, font=FONT_BOLD, a=a); text(c, name, x, 460, 34, colr, font=FONT_BOLD, a=a)
    _pyr(c, 140, 270, 0.3, t, 0.6)
    a = _fade(t, 2.4)
    if a:
        line(c, 560, 520, 900, 520, RED, 8, a); line(c, 100, 560, 560, 560, INK, 8, a)
        text(c, "CLEOPATRA WAS CLOSER TO US", 500, 640, 46, RED, font=FONT_BOLD, a=a)
    c.restore()

def f_tallest(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "TALLEST ON EARTH", t)
    c.save(); fit(c, R)
    _pyr(c, 300, 600, 0.95, t, 0.2)
    text(c, "146 M", 300, 260, 60, INK, font=FONT_BOLD, a=_fade(t, 0.8))
    text(c, "THE RECORD LASTED", 720, 330, 42, INK, font=FONT_BOLD, a=_fade(t, 1.2))
    text(c, "~3,800", 720, 450, 110, RED, font=FONT_BOLD, a=_fade(t, 1.6))
    text(c, "YEARS", 720, 530, 56, RED, font=FONT_BOLD, a=_fade(t, 1.8))
    c.restore()

def f_slaves(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "BUILT BY SLAVES?", t)
    c.save(); fit(c, R)
    _fig(c, 230, 650, 1.0, t, 0.2, kind="worker", seed=2, expr="smile")
    _rows(c, t, ["CHAINS AND WHIPS", "PAID WORKERS", "THEIR OWN TOMBS"], x=430, t0=0.7, good=[False, True, True])
    c.restore()

def f_bread(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE SALARY", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.3)
    if k > 0: _bread(c, 330, 420, 1.6 * k)
    text(c, "+", 500, 400, 90, INK, font=FONT_BOLD, a=_fade(t, 0.7))
    k = _pop(t, 0.9)
    if k > 0: _jar(c, 670, 440, 1.6 * k)
    label(c, "BREAD", 330, 500, 44, a=_fade(t, 0.5)); label(c, "BEER", 670, 500, 44, a=_fade(t, 1.0))
    text(c, "EVERY SINGLE DAY", 500, 620, 54, RED, font=FONT_BOLD, a=_fade(t, 1.5))
    c.restore()

def f_gangs(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "REAL GANG NAMES", t)
    c.save(); fit(c, R)
    for i, s in enumerate(("FRIENDS OF KHUFU", "DRUNKARDS OF MENKAURE")):
        k = _pop(t, 0.3 + i * 0.9)
        if k <= 0: continue
        c.save(); c.translate(500, 300 + i * 200); c.scale(k, k)
        rect(c, -470, -70, 940, 130, "#f4e6c0", r=16); rect(c, -470, -70, 940, 130, OUTLINE, r=16, stroke=5)
        text(c, s, 0, 18, 50, RED if i else INK, font=FONT_BOLD); c.restore()
    c.restore()

def f_water(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE WATER TRICK", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(300, 470); c.scale(k, k)
        rect(c, -150, -200, 260, 200, "#d8c088"); rect(c, -150, -200, 260, 200, OUTLINE, stroke=4)
        rect(c, -180, 0, 340, 20, "#7a5a30"); rect(c, -180, 0, 340, 20, OUTLINE, stroke=3)
        oval(c, 260, 26, 120, 14, "#a88a58"); c.restore()
    _fig(c, 520, 500, 0.7, t, 0.5, kind="worker", seed=1, item="jar")
    text(c, "DRY SAND", 770, 260, 44, INK, font=FONT_BOLD, align="left", a=_fade(t, 1.0)); cross(c, 730, 245, clamp((t - 1.0) * 3), 28)
    text(c, "WET SAND", 770, 360, 44, INK, font=FONT_BOLD, align="left", a=_fade(t, 1.4)); check(c, 730, 345, clamp((t - 1.4) * 3), 28)
    text(c, "2014 STUDY: ABOUT HALF THE FORCE", 500, 640, 40, RED, font=FONT_BOLD, a=_fade(t, 2.0))
    c.restore()

def f_blocks(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "2,300,000 BLOCKS", t)
    c.save(); fit(c, R)
    for i in range(24):
        k = _pop(t, 0.1 + i * 0.04)
        if k <= 0: continue
        row = 0 if i < 10 else 1 if i < 17 else 2 if i < 21 else 3
        idx = i - (0, 10, 17, 21)[row]
        x = 90 + row * 30 + idx * 60; y = 600 - row * 50
        rect(c, x, y - 46 * k, 58, 46 * k, "#d8b878"); rect(c, x, y - 46 * k, 58, 46 * k, OUTLINE, stroke=3)
    _rows(c, t, ["NO WHEELS", "NO IRON TOOLS", "NO MACHINES"], x=640, y0=220, dy=110, t0=1.2, size=40)
    text(c, "MANY OVER 2 TONS", 300, 300, 46, RED, font=FONT_BOLD, a=_fade(t, 0.9))
    c.restore()

def f_doctor(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "PYRAMID DOCTORS", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(250, 420); c.scale(k, k)
        for dy in (-1, 1):
            path = skia.Path(); path.moveTo(-160, dy * 14); path.lineTo(160, dy * 14); c.drawPath(path, P("#f4f0e4", 255, 30)); c.drawPath(path, P(OUTLINE, 255, 3))
        circle(c, -170, 0, 32, "#f4f0e4"); circle(c, -170, 0, 32, OUTLINE, stroke=3); circle(c, 170, 0, 32, "#f4f0e4"); circle(c, 170, 0, 32, OUTLINE, stroke=3)
        line(c, -10, -30, 10, 30, RED, 6)
        for j in (-1, 1): rect(c, -120, j * 50 - 10, 240, 20, "#8a6a40"); rect(c, -120, j * 50 - 10, 240, 20, OUTLINE, stroke=3)
        c.restore()
    label(c, "HEALED FRACTURE + SPLINTS", 250, 560, 32, a=_fade(t, 0.8))
    _rows(c, t, ["BONES SET BACK", "WOODEN SPLINTS", "SURVIVED AMPUTATIONS"], x=520, y0=230, dy=120, t0=1.0, good=True, size=36)
    c.restore()

def f_merer(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE DIARY OF MERER", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(220, 420); c.scale(k * 0.8, k * 0.8)
        rect(c, -200, -170, 400, 330, "#e8d098"); rect(c, -200, -170, 400, 330, OUTLINE, stroke=5)
        rnd = random.Random(4)
        for r in range(8):
            for q in range(9):
                if rnd.random() < 0.8: line(c, -170 + q * 38, -140 + r * 38, -150 + q * 38 + rnd.uniform(-6, 6), -124 + r * 38, "#2a2018", 3)
        poly(c, [(150, 160), (200, 110), (200, 160)], "#f4ecd8"); c.restore()
    text(c, "FOUND IN 2013", 700, 260, 48, INK, font=FONT_BOLD, a=_fade(t, 0.8))
    text(c, "OLDEST PAPYRUS", 700, 380, 52, RED, font=FONT_BOLD, a=_fade(t, 1.3)); text(c, "WITH WRITING", 700, 440, 52, RED, font=FONT_BOLD, a=_fade(t, 1.4))
    text(c, "STONES FOR KHUFU'S PYRAMID", 680, 560, 34, INK, font=FONT_BOLD, a=_fade(t, 1.9))
    c.restore()

def f_hippo(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE REAL DANGER", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(260, 360); c.scale(k * 0.75, k * 0.75)
        oval(c, 0, 0, 220, 110, "#7a6a72"); oval(c, 0, 0, 220, 110, OUTLINE, stroke=5)
        oval(c, 200, -30, 110, 80, "#8a7a82"); oval(c, 200, -30, 110, 80, OUTLINE, stroke=5)
        for dx in (-140, -60, 60, 140): rect(c, dx - 26, 60, 52, 90, "#6a5a62"); rect(c, dx - 26, 60, 52, 90, OUTLINE, stroke=4)
        circle(c, 180, -90, 18, "#6a5a62"); circle(c, 230, -90, 18, "#6a5a62"); circle(c, 200, -60, 10, "#ffffff"); circle(c, 202, -60, 5, "#000000")
        rect(c, 260, -10, 14, 30, "#f4f0e0"); c.restore()
    _rows(c, t, ["SLOW AND FRIENDLY", "VERY TERRITORIAL"], x=560, y0=240, dy=120, t0=0.8, good=[False, True], size=40)
    text(c, "ONE OF AFRICA'S DEADLIEST", 500, 580, 44, RED, font=FONT_BOLD, a=_fade(t, 1.9))
    text(c, "LARGE ANIMALS", 500, 640, 44, RED, font=FONT_BOLD, a=_fade(t, 2.0))
    c.restore()

def f_kohl(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "KOHL", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(270, 400); c.scale(k * 2.6, k * 2.6)
        oval(c, 0, 0, 60, 26, "#f4f0e8"); circle(c, 4, 0, 18, "#3a2010"); circle(c, 4, 0, 8, "#000000"); circle(c, 8, -5, 4, "#ffffff")
        path = skia.Path(); path.moveTo(-64, 0); path.quadTo(0, -40, 64, -4); path.lineTo(100, -14); c.drawPath(path, P("#0a0806", 255, 7))
        path = skia.Path(); path.moveTo(-60, 4); path.quadTo(0, 34, 62, 6); c.drawPath(path, P("#0a0806", 255, 4))
        c.restore()
    _rows(c, t, ["BEAUTY", "SUN PROTECTION", "FIGHTS INFECTIONS"], x=520, y0=220, dy=120, t0=0.8, good=True, size=40)
    text(c, "(THE LEAD IN IT HELPED)", 700, 640, 34, RED, font=FONT_BOLD, a=_fade(t, 2.4))
    c.restore()

def f_wigs(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "NO HAIR, NO LICE", t)
    c.save(); fit(c, R)
    _fig(c, 280, 650, 1.0, t, 0.2, kind="priest", seed=1)
    text(c, "=", 500, 420, 90, INK, font=FONT_BOLD, a=_fade(t, 0.7))
    _fig(c, 720, 650, 1.0, t, 0.9, kind="woman", seed=2, face=-1)
    label(c, "SHAVED HEAD", 280, 160 + 30, 36, a=_fade(t, 0.5)); label(c, "+ HUMAN-HAIR WIG", 720, 190, 36, a=_fade(t, 1.2))
    c.restore()

def f_mummy(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "HOW TO MAKE A MUMMY", t)
    c.save(); fit(c, R)
    steps = [("1", "ORGANS INTO JARS"), ("2", "THE HEART STAYS"), ("3", "BRAIN OUT THROUGH THE NOSE"), ("4", "40 DAYS IN SALT"), ("5", "WRAPPED IN LINEN")]
    for i, (n, s) in enumerate(steps):
        a = _fade(t, 0.3 + i * 0.7)
        if not a: continue
        y = 190 + i * 92
        circle(c, 130, y, 32, RED if i == 2 else GOLD, a); text(c, n, 130, y + 14, 40, "#ffffff", font=FONT_BOLD, a=a)
        text(c, s, 190, y + 16, 42, RED if i == 2 else INK, font=FONT_BOLD, align="left", a=a)
    text(c, "= ABOUT 70 DAYS", 760, 680, 46, RED, font=FONT_BOLD, a=_fade(t, 4.0))
    for j, cc in enumerate(("#b8704a", "#c89a60", "#a86a40", "#d8b880")):
        k = _pop(t, 0.6 + j * 0.15)
        if k > 0: _jar(c, 700 + j * 75, 300, 0.8 * k, cc)
    c.restore()

def f_granite(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SEALED FOREVER", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(230, 440); c.scale(k * 0.8, k * 0.8)
        poly(c, [(-250, 200), (0, -200), (250, 200)], "#d8b878"); poly(c, [(-250, 200), (0, -200), (250, 200)], OUTLINE, stroke=5)
        line(c, -150, 160, 40, -10, "#3a2a1a", 22); rect(c, 40, -30, 70, 50, "#3a2a1a")
        d = clamp((t - 1.0) / 1.2)
        for j in range(3):
            bx = lerp(20, -60 - j * 50, d) + j * 0; by = lerp(-20, 120 - j * 40, d)
            rect(c, bx - 26 + j * 0, by - 14, 52, 28, "#9a4a4a"); rect(c, bx - 26, by - 14, 52, 28, OUTLINE, stroke=3)
        c.restore()
    text(c, "GRANITE BLOCKS", 720, 280, 50, INK, font=FONT_BOLD, a=_fade(t, 0.8))
    text(c, "SLID DOWN THE TUNNEL", 720, 350, 38, INK, font=FONT_BOLD, a=_fade(t, 1.2))
    text(c, "TO STOP TOMB ROBBERS", 730, 500, 40, RED, font=FONT_BOLD, a=_fade(t, 1.8))
    c.restore()

SCREENS8 = {k: v for k, v in globals().items() if k.startswith("f_")}
