import math, random, skia
from gfx import *
from screens import paper_bg, header, fit, label, check, cross
from scenes7 import jp, nobori, pine

def _fade(t, t0): return int(255 * clamp((t - t0) * 2))
def _pop(t, t0): return back_out(clamp((t - t0) * 3))
RED = "#e0523a"; INK = "#2b2f3a"

def _fig(c, x, y, s, t, t0, **k):
    kk = _pop(t, t0)
    if kk <= 0: return
    c.save(); c.translate(x, y); c.scale(kk, kk); jp(c, 0, 0, s, t, k.pop("face", 1), **k); c.restore()

def _rows(c, t, items, x=420, y0=200, dy=130, t0=0.6, good=False, size=44):
    for i, s in enumerate(items):
        a = _fade(t, t0 + i * 0.5)
        if a:
            (check if good else cross)(c, x, y0 + i * dy, clamp((t - t0 - i * 0.5) * 3), 32)
            text(c, s, x + 60, y0 + 18 + i * dy, size, INK, font=FONT_BOLD, align="left", a=a)

def _katana(c, x, y, L, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    path = skia.Path(); path.moveTo(0, -6); path.quadTo(L * 0.5, -16, L, -4); path.lineTo(L, 6); path.quadTo(L * 0.5, -4, 0, 6); path.close()
    pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -10), skia.Point(0, 8)], [col("#ffffff"), col("#9aa4ae")])); c.drawPath(path, pg); c.drawPath(path, P(OUTLINE, 255, 3))
    oval(c, 0, 0, 8, 22, "#c8a040"); oval(c, 0, 0, 8, 22, OUTLINE, stroke=3)
    rect(c, -L * 0.32, -8, L * 0.32, 16, "#1a1a20", r=4)
    for j in range(5): line(c, -L * 0.3 + j * L * 0.06, -7, -L * 0.27 + j * L * 0.06, 7, "#e8e0d0", 2)
    c.restore()

def f_kirisute(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "KIRISUTE GOMEN", t)
    c.save(); fit(c, R)
    _fig(c, 230, 640, 1.0, t, 0.2, kind="samurai", seed=2, expr="angry", hand_sword=1.0)
    _rows(c, t, ["NO BOW = INSULT", "HE COULD KILL YOU", "NOT A CRIME"], x=440, t0=0.7)
    c.restore()

def f_daisho(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "ONLY SAMURAI: 2 SWORDS", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0: _katana(c, 200, 220, 600 * k, 1.0)
    k = _pop(t, 0.6)
    if k > 0: _katana(c, 200, 360, 380 * k, 1.0)
    label(c, "KATANA", 520, 290, 40, a=_fade(t, 0.5)); label(c, "WAKIZASHI", 420, 430, 40, a=_fade(t, 0.9))
    text(c, "1588: THE SWORD HUNT", 500, 560, 52, RED, font=FONT_BOLD, a=_fade(t, 1.4))
    text(c, "FARMERS LOST ALL THEIR WEAPONS", 500, 630, 36, INK, a=_fade(t, 1.8))
    c.restore()

def f_house(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "A JAPANESE HOME", t)
    c.save(); fit(c, R)
    for i, s in enumerate(["CHAIRS", "BEDS", "TABLES", "SHOES INSIDE"]):
        cross(c, 200 + (i % 2) * 400, 220 + (i // 2) * 150, clamp((t - 0.3 - i * 0.4) * 3), 32)
        text(c, s, 250 + (i % 2) * 400, 238 + (i // 2) * 150, 44, INK, font=FONT_BOLD, align="left", a=_fade(t, 0.3 + i * 0.4))
    k = _pop(t, 2.0)
    if k > 0:
        c.save(); c.translate(500, 560); c.scale(k, k)
        for j in range(4): rect(c, -300 + j * 150, -50, 140, 100, "#c8b878"); rect(c, -300 + j * 150, -50, 140, 100, OUTLINE, stroke=4)
        c.restore(); label(c, "TATAMI: WOVEN STRAW MATS", 500, 670, 36)
    c.restore()

def f_food(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "WHAT THEY ATE", t)
    c.save(); fit(c, R)
    items = [("RICE", "#f4f0e8"), ("MISO SOUP", "#c89a60"), ("PICKLES", "#9ab04a")]
    for i, (s, cc) in enumerate(items):
        k = _pop(t, 0.2 + i * 0.4)
        if k <= 0: continue
        x = 200 + i * 300
        c.save(); c.translate(x, 330); c.scale(k, k)
        oval(c, 0, 30, 110, 40, "#6a2a1a"); oval(c, 0, 0, 100, 50, cc); oval(c, 0, 0, 100, 50, OUTLINE, stroke=5)
        c.restore(); label(c, s, x, 470, 40)
    cross(c, 330, 600, clamp((t - 1.6) * 3), 32); text(c, "MEAT (ALMOST NEVER)", 380, 618, 44, RED, font=FONT_BOLD, align="left", a=_fade(t, 1.6))
    c.restore()

def f_rice(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "RICE WAS MONEY", t)
    c.save(); fit(c, R)
    for k in range(6):
        kk = _pop(t, 0.2 + k * 0.15)
        if kk <= 0: continue
        c.save(); c.translate(260 + (k % 3) * 110, 420 - (k // 3) * 80); c.scale(kk, kk)
        oval(c, 0, 0, 60, 40, "#d8c080"); oval(c, 0, 0, 60, 40, OUTLINE, stroke=4); line(c, -50, 0, 50, 0, "#8a6a30", 3)
        c.restore()
    text(c, "1 SOLDIER =", 720, 300, 48, INK, font=FONT_BOLD, a=_fade(t, 1.0))
    text(c, "~1 KG OF RICE / DAY", 720, 380, 48, RED, font=FONT_BOLD, a=_fade(t, 1.4))
    text(c, "A LORD'S WEALTH = HIS RICE", 500, 620, 42, INK, font=FONT_BOLD, a=_fade(t, 2.0))
    c.restore()

def f_guns(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SAMURAI HAD GUNS", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.translate(500, 260); c.scale(k, k)
        line(c, -300, 20, 260, -10, "#5a3a22", 26); line(c, -60, 6, 300, -14, "#3a3a40", 14); rect(c, -40, 10, 30, 40, "#2a2a2a")
        c.restore()
    text(c, "1543", 260, 460, 80, INK, font=FONT_BOLD, a=_fade(t, 0.6)); label(c, "PORTUGUESE ARRIVE", 260, 520, 30, a=_fade(t, 0.6))
    line(c, 400, 440, 580, 440, RED, 8)
    text(c, "1600", 740, 460, 80, RED, font=FONT_BOLD, a=_fade(t, 1.2)); label(c, "TENS OF THOUSANDS", 740, 520, 30, a=_fade(t, 1.2))
    c.restore()

def f_ohaguro(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "OHAGURO: BLACK TEETH", t)
    c.save(); fit(c, R)
    _fig(c, 220, 620, 1.5, t, 0.2, kind="oan", seed=3, expr="smile")
    text(c, "IRON + VINEGAR", 640, 260, 54, INK, font=FONT_BOLD, a=_fade(t, 0.7))
    text(c, "= BEAUTIFUL", 640, 340, 54, "#4caf6e", font=FONT_BOLD, a=_fade(t, 1.1))
    text(c, "WHITE TEETH = UGLY", 640, 470, 48, RED, font=FONT_BOLD, a=_fade(t, 1.6))
    c.restore()

def f_chonmage(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE CHONMAGE", t)
    c.save(); fit(c, R)
    k = _pop(t, 0.2)
    if k > 0:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(40, 90, 560, 690)); c.translate(300, 380); c.scale(1.7 * k, 1.7 * k); jp(c, 0, 400, 1.0, t, 1, "sam", seed=4, swords=False); c.restore()
    text(c, "SHAVED TOP", 700, 260, 50, INK, font=FONT_BOLD, a=_fade(t, 0.7))
    text(c, "+ TOPKNOT", 700, 340, 50, INK, font=FONT_BOLD, a=_fade(t, 1.0))
    text(c, "COOLER UNDER", 700, 470, 44, RED, font=FONT_BOLD, a=_fade(t, 1.5)); text(c, "THE HELMET", 700, 530, 44, RED, font=FONT_BOLD, a=_fade(t, 1.5))
    c.restore()

def f_armor(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SAMURAI ARMOR", t)
    c.save(); fit(c, R)
    _fig(c, 260, 650, 1.0, t, 0.2, kind="samurai", seed=1)
    text(c, "~20 KG", 680, 330, 110, RED, font=FONT_BOLD, a=_fade(t, 0.7))
    text(c, "HUNDREDS OF PLATES", 680, 440, 38, INK, font=FONT_BOLD, a=_fade(t, 1.2)); text(c, "LACED WITH SILK", 680, 500, 38, INK, font=FONT_BOLD, a=_fade(t, 1.4))
    c.restore()

def f_bushido(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE BUSHIDO MYTH", t)
    c.save(); fit(c, R)
    text(c, "BUSHIDO", 500, 230, 110, INK, font=FONT_BOLD, a=_fade(t, 0.2))
    _rows(c, t, ["RARELY USED IN 1600", "BETRAYALS WERE COMMON", "POPULAR ~1900"], x=260, y0=340, dy=105, t0=0.8, size=42)
    c.restore()

def f_ninja(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "REAL NINJA", t)
    c.save(); fit(c, R)
    _fig(c, 260, 620, 1.05, t, 0.2, kind="farmer", seed=1)
    k = _pop(t, 0.7)
    if k > 0:
        c.save(); c.translate(740, 600); c.scale(k, k)
        jp(c, 0, 20, 1.05, t, -1, "ninja", seed=1, colr="#141418")
        c.restore()
    check(c, 360, 200, clamp((t - 1.1) * 3), 40); cross(c, 840, 200, clamp((t - 1.4) * 3), 40)
    label(c, "REAL: LOOKED NORMAL", 260, 660, 32, a=_fade(t, 1.1)); label(c, "MYTH: FROM THEATER", 740, 660, 32, a=_fade(t, 1.4))
    c.restore()

def f_sekigahara(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "SEKIGAHARA, 1600", t)
    c.save(); fit(c, R)
    for side, (x, colr, mk) in enumerate(((260, "#f0ece0", "#1a1a1a"), (740, "#2a3a6a", "#f0e0c0"))):
        for k in range(6):
            kk = _pop(t, 0.2 + k * 0.1 + side * 0.3)
            if kk <= 0: continue
            c.save(); c.translate(x - 150 + k * 60, 420); c.scale(kk, kk); nobori(c, 0, 0, colr, mk, 200, t, side); c.restore()
    text(c, "EAST", 260, 480, 42, INK, font=FONT_BOLD, a=_fade(t, 0.6)); text(c, "WEST", 740, 480, 42, INK, font=FONT_BOLD, a=_fade(t, 0.9))
    text(c, "150,000+ SOLDIERS", 500, 600, 60, RED, font=FONT_BOLD, a=_fade(t, 1.4))
    c.restore()

def f_betrayal(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE BETRAYAL", t)
    c.save(); fit(c, R)
    for k in range(5):
        kk = _pop(t, 0.2 + k * 0.1)
        if kk <= 0: continue
        c.save(); c.translate(380 + k * 60, 380); c.scale(kk, kk); nobori(c, 0, 0, "#b82a24", "#f0e0c0", 200, t, 2); c.restore()
    text(c, "KOBAYAKAWA", 500, 460, 52, INK, font=FONT_BOLD, a=_fade(t, 0.6)); text(c, "15,000 MEN", 500, 520, 40, INK, font=FONT_BOLD, a=_fade(t, 0.8))
    k = clamp((t - 1.2) / 0.8)
    if k > 0:
        path = skia.Path(); path.moveTo(700, 330); path.quadTo(900, 200, 900, 380)
        m = skia.PathMeasure(path, False); seg = skia.Path(); m.getSegment(0, m.getLength() * k, seg, True); c.drawPath(seg, P(RED, 255, 12))
    text(c, "SWITCHED SIDES AT NOON", 500, 640, 46, RED, font=FONT_BOLD, a=_fade(t, 1.8))
    c.restore()

def f_tokugawa(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "THE WINNER", t)
    c.save(); fit(c, R)
    text(c, "TOKUGAWA IEYASU", 500, 240, 64, INK, font=FONT_BOLD, a=_fade(t, 0.2))
    k = clamp((t - 0.8) / 1.2)
    rect(c, 150, 360, 700 * k, 60, RED, r=10); rect(c, 150, 360, 700, 60, OUTLINE, r=10, stroke=4)
    text(c, "1603", 150, 470, 40, INK, font=FONT_BOLD, a=_fade(t, 0.8)); text(c, "1868", 850, 470, 40, INK, font=FONT_BOLD, a=_fade(t, 1.8))
    text(c, "250+ YEARS OF RULE", 500, 600, 56, RED, font=FONT_BOLD, a=_fade(t, 2.0))
    c.restore()

def f_heads(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "OAN'S STORY", t)
    c.save(); fit(c, R)
    _rows(c, t, ["WASH", "COMB THE HAIR", "PAINT TEETH BLACK"], x=200, y0=200, dy=110, t0=0.3, good=True, size=44)
    text(c, "BLACK TEETH = IMPORTANT MAN", 500, 560, 44, INK, font=FONT_BOLD, a=_fade(t, 1.9))
    text(c, "= BIGGER REWARD", 500, 630, 52, RED, font=FONT_BOLD, a=_fade(t, 2.3))
    c.restore()

def f_adams(c, W, H, t, u, p, R):
    paper_bg(c, W, H, t); header(c, W, R, "WILLIAM ADAMS", t)
    c.save(); fit(c, R)
    _fig(c, 240, 640, 1.15, t, 0.2, kind="adams", seed=1)
    text(c, "ENGLISH SAILOR", 660, 230, 46, INK, font=FONT_BOLD, a=_fade(t, 0.6))
    line(c, 660, 280, 660, 350, RED, 6, _fade(t, 0.9))
    text(c, "FIRST ENGLISH", 660, 420, 50, RED, font=FONT_BOLD, a=_fade(t, 1.1)); text(c, "SAMURAI", 660, 490, 70, RED, font=FONT_BOLD, a=_fade(t, 1.3))
    k = _pop(t, 1.7)
    if k > 0: _katana(c, 520, 600, 300 * k, 0.8)
    c.restore()

SCREENS7 = {k: v for k, v in globals().items() if k.startswith("f_")}
