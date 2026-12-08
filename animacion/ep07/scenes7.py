# Japan, 1600 (Sekigahara): painted style like scenes6 realism pass.
import math, random, skia
from gfx import *
from scenes import overlays, anim_x
from scenes5 import soft_shadow
from scenes6 import (clouds, fog, grass, wood_planks, god_rays, particles, blur_layer, kids, fire, draw_tent6, FLOOR, SKIN)
from scenes5 import TCAM

OL = "#18140f"
JSKIN = ["#e8c09a", "#e2b48c", "#eec8a4", "#d8a882", "#e6bc96"]
KIMONO = ["#3a4a6a", "#5a4a3a", "#4a5a4a", "#6a3a3a", "#2a3a4a", "#7a6a5a", "#4a3a5a"]

def _shade(c, path, cc, x0=-50, x1=50):
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)], [col(mixc(cc, "#fff4e0", 0.16)), col(cc), col(mixc(cc, "#000000", 0.38))], [0.0, 0.4, 1.0]))
    c.drawPath(path, pp); c.drawPath(path, P(OL, 255, 2.6))

def _sky(c, warm=0.0, night=False, dawn=False, haze=0.0):
    if night:
        lin_grad(c, -4000, -2500, 12000, 3600, "#050a18", "#1c2a48")
        rnd = random.Random(9)
        for _ in range(240): circle(c, rnd.uniform(-2000, 5000), rnd.uniform(-1500, 500), rnd.uniform(0.8, 2.4), "#ffffff", int(rnd.uniform(80, 220)))
        radial(c, 2300, -150, 260, "#e8eef8", 120); circle(c, 2300, -150, 70, "#f4f6fa")
        return
    top, mid, bot = ("#5a88b8", "#a8c8dc", "#eef0e0")
    if dawn: top, mid, bot = ("#4a5a80", "#d8a890", "#f8dcb0")
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -2500), skia.Point(0, 1100)],
        [col(mixc(top, "#d0784a", warm * 0.6)), col(mixc(mid, "#f0a070", warm)), col(mixc(bot, "#f8d0a0", warm))], [0.0, 0.62, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-4000, -2500, 8000, 1200), p)
    radial(c, 2700, -100, 1500, mixc("#fff6e0", "#ffc080", warm), 120); radial(c, 2700, -100, 260, "#ffffff", 160)
    clouds(c, 5, -260, 10, a=150); clouds(c, 12, 120, 8, a=90)

def green_mountains(c, y=640, haze=0.0, seed=3):
    for layer in range(3):
        rnd = random.Random(seed + layer)
        base = ["#6a8a78", "#4a6e56", "#2e5040"][layer]
        hz = 0.55 - layer * 0.22 + haze; hzc = "#c8d8dc"
        x = -2600
        while x < 5800:
            w = rnd.uniform(420, 760); py = y - rnd.uniform(180, 430) + layer * 120; yb = y + 340
            path = skia.Path(); path.moveTo(x - w, yb); path.cubicTo(x - w * 0.5, py + 60, x - w * 0.2, py, x, py); path.cubicTo(x + w * 0.3, py, x + w * 0.6, py + 80, x + w, yb); path.close()
            pg = skia.Paint(AntiAlias=True)
            pg.setShader(skia.GradientShader.MakeLinear([skia.Point(x - w, 0), skia.Point(x + w, 0)], [col(mixc(mixc(base, "#ffffff", 0.15), hzc, hz)), col(mixc(mixc(base, "#000000", 0.25), hzc, hz * 0.8))]))
            c.drawPath(path, pg)
            for k in range(90):  # tree texture
                tx = x + rnd.uniform(-w * 0.7, w * 0.7); ty = rnd.uniform(py + 30, yb)
                if ty < py + (abs(tx - x) / w) ** 1.5 * (yb - py) * 0.8: continue
                r_ = rnd.uniform(4, 9) * (1 + layer * 0.5)
                circle(c, tx, ty, r_, mixc(mixc(base, "#000000", 0.25), hzc, hz * 0.7), 70); circle(c, tx - r_ * 0.3, ty - r_ * 0.3, r_ * 0.5, mixc(mixc(base, "#ffffff", 0.15), hzc, hz * 0.7), 50)
            x += rnd.uniform(380, 700)
        lin_grad(c, -4000, y - 100 + layer * 120, 12000, 460, "#d8e4e4", "#d8e4e4", a0=0, a1=int(140 - layer * 40))

def pine(c, x, y, h=420, colr="#2a4a3a"):
    line(c, x, y, x + 6, y - h * 0.8, "#4a3426", h * 0.05)
    rnd = random.Random(int(x * 7 + y))
    for k in range(5):
        yy = y - h * (0.35 + k * 0.14); w = h * (0.32 - k * 0.04) * rnd.uniform(0.8, 1.2); dx = rnd.uniform(-30, 30)
        oval(c, x + dx, yy + 10, w, h * 0.07, mixc(colr, "#000000", 0.4), 220)
        oval(c, x + dx, yy, w * 0.95, h * 0.065, colr)
        oval(c, x + dx - w * 0.2, yy - 8, w * 0.5, h * 0.035, mixc(colr, "#c8e0a0", 0.2), 200)

# ------------------------------------------------------------------ people
def jp(c, x, y, s=1.0, t=0.0, face=1, kind="farmer", seed=0, expr=None, pose="stand", swords=None, helmet=None, colr=None, hand_sword=0.0, item=None):
    """kinds: samurai (armor), sam (kimono+hakama), lord, ashigaru, farmer, goro, woman, oan, ninja, adams"""
    rnd = random.Random(seed)
    skin = "#eac8a8" if kind == "adams" else JSKIN[seed % len(JSKIN)]
    armor = kind in ("samurai", "lord", "ashigaru")
    colr = colr or {"lord": "#8a2020", "goro": "#5a5a4a", "ninja": "#5a5040", "adams": "#3a3028", "oan": "#a04a5a", "woman": "#4a4a6a",
                    "ashigaru": "#3a3a3a", "farmer": ["#5a6a7a", "#6a5a44", "#4a5a5a", "#7a6a50"][seed % 4]}.get(kind, KIMONO[seed % len(KIMONO)])
    s *= {"oan": 0.92, "adams": 1.42}.get(kind, 1.3)
    if swords is None: swords = kind in ("samurai", "sam", "lord")
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if pose == "dogeza":  # kneeling, forehead to the ground
        c.drawOval(skia.Rect.MakeLTRB(-70, -10, 70, 10), P("#000000", 90, blur=8))
        path = skia.Path(); path.moveTo(-60, 0); path.cubicTo(-64, -90, 20, -96, 40, -40); path.lineTo(50, 0); path.close(); _shade(c, path, colr, -60, 50)
        line(c, -40, -60, 20, -70, mixc(colr, "#000000", 0.3), 3, 140)
        oval(c, 56, -16, 22, 18, skin); oval(c, 56, -16, 22, 18, OL, stroke=2)
        if kind in ("farmer", "goro"):
            poly(c, [(20, -20), (66, -64), (112, -20)], "#c8a860"); poly(c, [(20, -20), (66, -64), (112, -20)], OL, stroke=2)
        else:
            oval(c, 50, -30, 22, 14, "#1a1410")
        rect(c, 60, -8, 36, 10, skin, r=4)
        c.restore(); return
    if pose != "sit": c.drawOval(skia.Rect.MakeLTRB(-60, -10, 60, 10), P("#000000", 90, blur=8))
    bob = math.sin(t * 2 + seed) * 1.5
    bend = {"plant": 0.7, "bow": 0.45}.get(pose, 0.0)
    hip = -150 if pose != "sit" else -62
    # ---- legs
    if kind in ("woman", "oan"):
        path = skia.Path(); path.moveTo(-34, 0); path.lineTo(-28, hip - 40); path.lineTo(28, hip - 40); path.lineTo(36, 0); path.close(); _shade(c, path, colr)
        path = skia.Path(); path.moveTo(10, hip - 40); path.lineTo(36, 0); path.lineTo(22, 0); path.close(); c.drawPath(path, P(mixc(colr, "#ffffff", 0.3)))
        for dx in (-12, 12): oval(c, dx + 6, -4, 14, 6, "#f0ece0"); rect(c, dx - 4, -2, 22, 5, "#6a4a2a")
    elif pose == "sit":
        path = skia.Path(); path.moveTo(-30, hip - 6); path.quadTo(40, hip - 30, 58, -36); path.lineTo(58, -6); path.lineTo(-30, -6); path.close(); _shade(c, path, colr if kind in ("sam", "lord") else mixc(colr, "#000000", 0.2))
    elif kind in ("sam", "lord", "samurai"):  # hakama (wide pleated trousers)
        hk = "#3a3a46" if kind == "sam" else "#2e2a26"
        path = skia.Path(); path.moveTo(-34, hip); path.lineTo(-46, -8); path.lineTo(48, -8); path.lineTo(34, hip); path.close(); _shade(c, path, hk, -46, 48)
        for k in range(5): line(c, -26 + k * 13, hip + 6, -34 + k * 17, -10, mixc(hk, "#000000", 0.45), 2, 160)
        for dx in (-16, 16): oval(c, dx + 8, -6, 16, 7, "#e8e4da"); oval(c, dx + 8, -6, 16, 7, OL, stroke=1.6)
    else:  # bare legs / leggings, straw sandals
        legc = "#2a2a30" if kind in ("ashigaru", "ninja") else ("#4a3a2e" if kind == "adams" else skin)
        for dx in (-13, 13):
            path = skia.Path(); path.moveTo(dx - 11, hip); path.lineTo(dx - 9, -12); path.lineTo(dx + 9, -12); path.lineTo(dx + 11, hip); path.close(); _shade(c, path, legc, dx - 12, dx + 12)
            if kind == "adams": rect(c, dx - 12, -40, 26, 38, "#2a1e16", r=4)
            else: oval(c, dx + 6, -5, 15, 6, "#b89a60"); line(c, dx - 6, -14, dx + 10, -6, "#8a6a40", 2)
    if bend:
        c.save(); c.translate(0, hip); c.rotate(48 * bend); c.translate(0, -hip)
    top = hip - 118 + bob
    # ---- torso
    if armor:
        path = skia.Path(); path.moveTo(-38, hip + 40); path.lineTo(-40, top + 16); path.quadTo(0, top - 6, 40, top + 16); path.lineTo(40, hip + 40); path.close()
        base = {"lord": "#7a1a1a", "ashigaru": "#2a2a2c"}.get(kind, colr if colr not in KIMONO else "#1e1e24")
        _shade(c, path, base)
        lace = {"lord": "#e0b040", "ashigaru": "#6a5030"}.get(kind, ["#c03a2a", "#2a5aa0", "#e0b040", "#2a7a4a"][seed % 4])
        for k in range(9):  # lamellar rows
            yy = top + 22 + k * 15
            line(c, -38, yy, 38, yy, mixc(base, "#000000", 0.5), 2.4, 220)
            for j in range(8): line(c, -34 + j * 10, yy - 13, -34 + j * 10, yy, lace, 2.2, 210)
        if kind != "ashigaru":
            for d in (-1, 1):  # sode shoulder guards
                path = skia.Path(); path.moveTo(d * 30, top + 10); path.lineTo(d * 58, top + 18); path.lineTo(d * 60, top + 86); path.lineTo(d * 34, top + 80); path.close(); _shade(c, path, base)
                for k in range(5): line(c, d * 32, top + 22 + k * 13, d * 59, top + 28 + k * 13, lace, 2.4, 220)
        else:
            text(c, "◯", 0, top + 70, 34, "#e0d8c0")
    elif kind == "adams":
        path = skia.Path(); path.moveTo(-36, hip + 20); path.lineTo(-38, top + 16); path.quadTo(0, top - 6, 38, top + 16); path.lineTo(38, hip + 20); path.close(); _shade(c, path, "#4a3a2a")
        for k in range(6): circle(c, 4, top + 30 + k * 18, 3, "#c8a050")
        path = skia.Path(); path.moveTo(-26, top + 6); path.lineTo(0, top + 26); path.lineTo(26, top + 6); path.lineTo(0, top - 2); path.close(); c.drawPath(path, P("#e8e2d0")); c.drawPath(path, P(OL, 255, 1.6))
        rect(c, -38, hip - 20, 76, 10, "#2a1a10")
    else:  # kimono with crossed collar and obi
        path = skia.Path(); path.moveTo(-34, hip + (60 if kind in ("woman", "oan") else 36)); path.lineTo(-38, top + 16); path.quadTo(0, top - 6, 38, top + 16); path.lineTo(36, hip + (60 if kind in ("woman", "oan") else 36)); path.close()
        _shade(c, path, colr)
        if kind in ("woman", "oan"):
            rnd2 = random.Random(seed + 5)
            for k in range(9): circle(c, rnd2.uniform(-30, 30), rnd2.uniform(top + 30, hip + 40), rnd2.uniform(4, 8), mixc(colr, "#ffffff", 0.45), 170)
        line(c, -20, top + 6, 10, top + 64, "#f0ece0", 5); line(c, 20, top + 6, -6, top + 50, mixc(colr, "#000000", 0.3), 4)
        obi = {"woman": "#d0a040", "oan": "#e0c060"}.get(kind, "#2a2420")
        rect(c, -38, hip - 34, 76, 22 if kind in ("woman", "oan") else 12, obi); rect(c, -38, hip - 34, 76, 22 if kind in ("woman", "oan") else 12, OL, stroke=1.6)
        if kind in ("farmer", "goro"): line(c, -38, top + 34, 38, top + 34, mixc(colr, "#000000", 0.2), 2, 100)
    # ---- swords at the left hip (daisho)
    if swords:
        for k, (L, a) in enumerate(((150, 0.22), (96, 0.30))):
            sx0 = -30 + k * 8; sy0 = hip - 30 + k * 6
            ang = a
            ex = sx0 - math.cos(ang) * L * 0.75; ey = sy0 + math.sin(ang) * L * 0.75
            hx = sx0 + math.cos(ang) * L * 0.3; hy = sy0 - math.sin(ang) * L * 0.3
            if hand_sword and k == 0: hx += 6 * hand_sword
            line(c, sx0, sy0, ex, ey, "#141210", 9); line(c, sx0, sy0, ex, ey, "#3a3030", 3, 160)
            line(c, sx0, sy0, hx, hy, "#e8e0d0", 8)
            for j in range(4): line(c, lerp(sx0, hx, j / 4), lerp(sy0, hy, j / 4) - 4, lerp(sx0, hx, (j + 0.5) / 4), lerp(sy0, hy, (j + 0.5) / 4) + 4, "#1a1a20", 2)
            oval(c, sx0, sy0, 4, 9, "#c8a040")
            if hand_sword and k == 0:
                bl = 26 * hand_sword
                line(c, sx0 - 2, sy0 + 1, sx0 - 2 - math.cos(ang) * -bl * 0.01 + bl * 0.9, sy0 - bl * 0.3, "#dfe6ec", 4)
    # ---- arms
    sleeve = colr if not armor else mixc(colr if kind != "lord" else "#7a1a1a", "#000000", 0.2)
    def arm(sx, ex, ey, w=10):
        path = skia.Path(); path.moveTo(sx - w, top + 22); path.lineTo(ex - w + 2, ey); path.lineTo(ex + w - 2, ey); path.lineTo(sx + w, top + 22); path.close()
        _shade(c, path, sleeve, sx - 12, sx + 12)
        c.drawCircle(ex, ey + 8, 9, P(mixc(skin, "#000000", 0.1))); c.drawCircle(ex, ey + 8, 9, P(OL, 255, 2))
    if pose == "plant":
        arm(-30, 40, hip + 40); arm(30, 56, hip + 44)
    elif hand_sword:
        arm(-38, -26, hip - 46); arm(38, 30, hip - 40)
    elif pose == "train":
        a = math.sin(t * 3 + seed) * 30
        arm(-30, 46, top + 20 + a); arm(30, 56, top + 24 + a)
        line(c, 50, top + 30 + a, 130, top - 80 + a * 1.5, "#c8a070", 8)
    elif item == "gun":
        arm(-30, 40, top + 70); arm(30, 70, top + 64)
        line(c, -40, top + 80, 150, top + 40, "#5a3a22", 9); line(c, 60, top + 56, 150, top + 40, "#3a3a40", 6)
    elif item == "spear":
        arm(-38, -10, top + 70); arm(38, 46, top + 60)
        line(c, 44, 0, 52, top - 200, "#5a3e22", 6); poly(c, [(46, top - 200), (58, top - 200), (52, top - 250)], "#c8d0d8")
    elif item == "bucket":
        arm(-38, -46, hip + 8); arm(38, 50, hip + 4)
        rect(c, 30, hip + 10, 44, 40, "#8a6a40", r=4); rect(c, 30, hip + 10, 44, 40, OL, r=4, stroke=2)
    else:
        arm(-38, -44, hip + 8, 11 if kind in ("woman", "oan", "sam") else 10); arm(38, 44, hip + 8, 11 if kind in ("woman", "oan", "sam") else 10)
    # ---- head
    hy = top - 30; hr = 26
    rect(c, -9, top - 12, 18, 16, mixc(skin, "#000000", 0.15))
    hp_ = skia.Paint(AntiAlias=True)
    hp_.setShader(skia.GradientShader.MakeRadial(skia.Point(-8, hy - 10), hr * 1.6, [col(mixc(skin, "#ffffff", 0.12)), col(skin), col(mixc(skin, "#5a2a1a", 0.35))], [0.0, 0.55, 1.0]))
    path = skia.Path(); path.moveTo(-hr, hy - 4); path.quadTo(-hr, hy - hr - 6, 0, hy - hr - 4); path.quadTo(hr + 2, hy - hr - 6, hr, hy - 2)
    path.quadTo(hr + 4, hy + 16, 10, hy + hr + 2); path.quadTo(-6, hy + hr + 4, -hr + 4, hy + 12); path.close()
    c.drawPath(path, hp_); c.drawPath(path, P(OL, 255, 2.6))
    oval(c, -hr + 6, hy + 2, 6, 9, mixc(skin, "#a05a3a", 0.25)); oval(c, -hr + 6, hy + 2, 6, 9, OL, stroke=1.6)
    hair = "#c8c4bc" if kind == "goro" else ("#6a4a2a" if kind == "adams" else "#16120e")
    # hair / headwear
    if helmet or (helmet is None and kind in ("samurai", "lord")):
        path = skia.Path(); path.moveTo(-hr - 6, hy - 4); path.quadTo(-hr - 6, hy - hr - 22, 2, hy - hr - 20); path.quadTo(hr + 8, hy - hr - 22, hr + 6, hy - 4); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeRadial(skia.Point(-6, hy - hr - 8), 54, [col("#5a5a64"), col("#24242a"), col("#101014")], [0.0, 0.5, 1.0]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, 2.6))
        for k in range(5): line(c, -hr + 2 + k * 12, hy - hr - 16, -hr + k * 12, hy - 6, "#4a4a54", 1.6, 200)
        for k in range(3):  # shikoro neck guard
            path = skia.Path(); path.moveTo(-hr - 6 - k * 6, hy - 4 + k * 12); path.lineTo(-hr - 20 - k * 8, hy + 8 + k * 14); path.lineTo(-hr + 6, hy + 4 + k * 12); path.close()
            c.drawPath(path, P(mixc("#2a2a30", "#000000", k * 0.1))); c.drawPath(path, P(OL, 255, 1.6))
            line(c, -hr - 16 - k * 8, hy + 6 + k * 14, -hr + 4, hy + 2 + k * 12, {"lord": "#e0b040"}.get(kind, "#c03a2a"), 2)
        # golden maedate
        mc = "#e8c048"
        path = skia.Path(); path.moveTo(6, hy - hr - 14); path.quadTo(-34, hy - hr - 40, -22, hy - hr - 74); path.quadTo(-12, hy - hr - 40, 8, hy - hr - 22)
        path.quadTo(28, hy - hr - 40, 38, hy - hr - 74); path.quadTo(50, hy - hr - 40, 10, hy - hr - 14); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(-20, hy - hr - 74), skia.Point(30, hy - hr - 14)], [col("#fff0b0"), col(mc), col("#8a6a20")], [0, 0.5, 1]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, 1.8))
    elif kind == "ashigaru":
        poly(c, [(-hr - 24, hy - 12), (0, hy - hr - 24), (hr + 24, hy - 12)], "#1e1e22"); poly(c, [(-hr - 24, hy - 12), (0, hy - hr - 24), (hr + 24, hy - 12)], OL, stroke=2)
        circle(c, 0, hy - 18, 6, "#c8a040")
    elif kind in ("farmer",) or (kind == "goro" and item == "hat"):
        path = skia.Path(); path.moveTo(-hr - 40, hy - 6); path.quadTo(0, hy - hr - 46, hr + 40, hy - 6); path.quadTo(0, hy - 14, -hr - 40, hy - 6); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, hy - hr - 40), skia.Point(0, hy)], [col("#e8d090"), col("#a88a48")]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, 2))
        for k in range(9): line(c, 0, hy - hr - 36, -hr - 36 + k * 13, hy - 8, "#8a6a30", 1.2, 150)
    elif kind in ("woman", "oan"):
        oval(c, -4, hy - hr - 2, hr + 6, 16, hair); circle(c, -10, hy - hr - 20, 20 if kind == "woman" else 15, hair)
        path = skia.Path(); path.moveTo(-hr - 4, hy + 10); path.quadTo(-hr - 6, hy - hr - 8, 0, hy - hr - 8); path.quadTo(hr + 4, hy - hr - 8, hr, hy - 10); path.quadTo(4, hy - 22, -hr + 6, hy - 2); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OL, 255, 2))
        line(c, -30, hy - hr - 22, 14, hy - hr - 30, "#d8b050", 3)
    elif kind == "ninja":
        path = skia.Path(); path.moveTo(-hr - 4, hy + 14); path.quadTo(-hr - 6, hy - hr - 12, 0, hy - hr - 10); path.quadTo(hr + 6, hy - hr - 12, hr + 2, hy - 8); path.lineTo(hr - 4, hy - 8); path.quadTo(0, hy - 18, -hr + 6, hy + 2); path.close()
        c.drawPath(path, P("#4a4234")); c.drawPath(path, P(OL, 255, 2))
        rect(c, -6, hy + 8, hr + 10, 20, "#4a4234")
    elif kind == "adams":
        path = skia.Path(); path.moveTo(-hr - 3, hy + 20); path.quadTo(-hr - 6, hy - hr - 12, 2, hy - hr - 8); path.quadTo(hr + 6, hy - hr - 10, hr + 2, hy - 10)
        path.quadTo(hr - 8, hy - 22, 6, hy - 18); path.quadTo(-14, hy - 14, -hr + 6, hy - 2); path.lineTo(-hr + 4, hy + 20); path.close(); c.drawPath(path, P(hair)); c.drawPath(path, P(OL, 255, 2))
    else:  # chonmage: shaved pate + topknot
        path = skia.Path(); path.moveTo(-hr - 2, hy + 8); path.quadTo(-hr - 4, hy - 18, -hr + 6, hy - hr + 2); path.lineTo(-6, hy - hr + 6); path.quadTo(-16, hy - 10, -hr + 8, hy + 6); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OL, 255, 2))
        oval(c, 4, hy - hr - 1, hr - 6, 7, mixc(skin, "#7a9aaa", 0.3), 200)
        path = skia.Path(); path.moveTo(-14, hy - hr + 2); path.quadTo(-6, hy - hr - 14, 22, hy - hr - 8); path.lineTo(22, hy - hr - 2); path.quadTo(0, hy - hr - 4, -8, hy - hr + 6); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OL, 255, 2)); line(c, -6, hy - hr - 4, -2, hy - hr + 2, "#e8e0d0", 3)
    # ---- face
    ex = 9; ey = hy - 3
    brow = mixc(hair, "#000000", 0.2) if kind != "goro" else "#a8a49c"
    if expr in ("angry", "shout"):
        line(c, ex - 8, ey - 12, ex + 4, ey - 7, brow, 3.4); line(c, ex + 9, ey - 7, ex + 20, ey - 12, brow, 3.4)
    elif expr in ("sad", "scared"):
        line(c, ex - 8, ey - 8, ex + 4, ey - 12, brow, 3); line(c, ex + 9, ey - 12, ex + 20, ey - 8, brow, 3)
    else:
        line(c, ex - 8, ey - 10, ex + 4, ey - 11, brow, 3); line(c, ex + 9, ey - 11, ex + 20, ey - 10, brow, 3)
    if kind != "ninja" or True:
        for e in (ex - 2, ex + 14):
            oval(c, e, ey, 4.2, 2.4 if kind != "adams" else 2.8, "#f4f0e8"); circle(c, e + 1, ey, 2.1, "#2a6a9a" if kind == "adams" else "#2a1e16"); circle(c, e + 1.6, ey - 0.6, 0.8, "#ffffff")
            line(c, e - 4, ey - 2.4, e + 4, ey - 2.4, OL, 1.5)
    path = skia.Path(); path.moveTo(ex + 6, ey); path.quadTo(ex + 15, ey + 11, ex + 9, ey + 13); path.quadTo(ex + 6, ey + 14, ex + 4, ey + 12)
    c.drawPath(path, P(mixc(skin, "#5a2a1a", 0.45), 255, 2)); oval(c, ex + 8, ey + 12, 2, 1.3, mixc(skin, "#3a1a10", 0.6))
    my = ey + 21
    if kind in ("adams", "goro") or (kind in ("samurai", "lord") and seed % 3 == 0):
        bl = 36 if kind == "adams" else 14
        bc = hair if kind != "goro" else "#d8d4cc"
        path = skia.Path(); path.moveTo(-hr + 8, hy + 4); path.quadTo(-8, hy + 22 + bl * 0.5, 6, hy + 20 + bl); path.quadTo(18, hy + 14 + bl, hr + 2, hy + 6)
        path.quadTo(hr - 4, my + 2, ex + 10, my - 4); path.quadTo(ex + 2, my - 7, ex - 6, my - 4); path.quadTo(-8, my, -hr + 10, hy + 2); path.close()
        c.drawPath(path, P(bc)); c.drawPath(path, P(OL, 255, 1.8))
    teeth_black = kind in ("oan", "woman")
    if expr in ("shout", "smile", "laugh", "teeth"):
        path = skia.Path(); path.moveTo(ex - 1, my - 5); path.quadTo(ex + 8, my + (6 if expr != "shout" else 9), ex + 17, my - 5); path.close()
        c.drawPath(path, P("#5a1a1c")); rect(c, ex + 1, my - 5, 14, 4, "#121010" if teeth_black else "#f4f0e0"); c.drawPath(path, P("#b04a4a", 255, 1.8))
    elif expr in ("sad", "scared"):
        path = skia.Path(); path.moveTo(ex + 1, my); path.quadTo(ex + 8, my - 5, ex + 15, my); c.drawPath(path, P(OL, 255, 1.8))
    elif expr == "shock":
        oval(c, ex + 8, my - 1, 5, 7, "#3a1416")
    else:
        line(c, ex + 2, my - 2, ex + 14, my - 2, mixc(skin, "#3a1a10", 0.6), 2)
    if kind == "goro":
        for k in range(3): line(c, ex - 6, ey + 8 + k * 4, ex + 0, ey + 10 + k * 4, mixc(skin, "#000000", 0.25), 1.2)
    if bend: c.restore()
    c.restore()

def horse(c, x, y, s=1.0, face=1, t=0.0, colr="#5a3a26", rider=None, walk=True):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    c.drawOval(skia.Rect.MakeLTRB(-150, -12, 150, 12), P("#000000", 90, blur=10))
    ph = t * 4 if walk else 0
    for k, (lx, o) in enumerate(((-90, 0), (-70, 1.6), (80, 3.1), (100, 4.7))):
        sw = math.sin(ph + o) * 14
        path = skia.Path(); path.moveTo(lx - 10, -150); path.lineTo(lx - 6 + sw, -6); path.lineTo(lx + 8 + sw, -6); path.lineTo(lx + 12, -150); path.close()
        _shade(c, path, mixc(colr, "#000000", 0.15 if k % 2 else 0.0), lx - 12, lx + 12)
        rect(c, lx - 8 + sw, -14, 18, 12, "#1a1410")
    path = skia.Path(); path.moveTo(-130, -170); path.cubicTo(-140, -260, 110, -270, 130, -200); path.cubicTo(140, -160, 110, -130, 80, -130); path.lineTo(-100, -130); path.cubicTo(-130, -130, -134, -150, -130, -170); path.close()
    _shade(c, path, colr, -130, 130)
    path = skia.Path(); path.moveTo(90, -220); path.lineTo(150, -330); path.lineTo(200, -300); path.lineTo(130, -190); path.close(); _shade(c, path, colr, 90, 200)
    path = skia.Path(); path.moveTo(150, -330); path.quadTo(230, -320, 240, -280); path.quadTo(236, -264, 200, -268); path.lineTo(180, -290); path.close(); _shade(c, path, colr, 150, 240)
    for k in range(7): line(c, 96 + k * 9, -230 - k * 14, 84 + k * 9, -212 - k * 14, "#1a1410", 6)
    poly(c, [(152, -330), (160, -356), (170, -326)], colr); circle(c, 196, -306, 4, "#1a1410")
    path = skia.Path(); path.moveTo(-130, -190); path.quadTo(-180, -160, -170, -60); path.quadTo(-150, -120, -126, -170); path.close(); c.drawPath(path, P("#1a1410"))
    rect(c, -40, -262, 90, 30, "#8a2020", r=6); rect(c, -40, -262, 90, 30, OL, r=6, stroke=2)
    c.restore()
    if rider:
        jp(c, x - 6 * face * s, y - 205 * s, s * 0.95, t, face, pose="sit", **rider)

def nobori(c, x, y, colr="#f0ece0", mark="#1a1a1a", h=300, t=0.0, sym=0):
    line(c, x, y, x, y - h, "#2a2018", 5)
    sw = math.sin(t * 2 + x) * 6
    path = skia.Path(); path.moveTo(x, y - h); path.lineTo(x + 70 + sw, y - h + 4); path.lineTo(x + 70 + sw * 1.4, y - h * 0.35); path.lineTo(x, y - h * 0.35); path.close()
    c.drawPath(path, P(colr)); c.drawPath(path, P(OL, 255, 2)); line(c, x, y - h, x + 72, y - h, "#2a2018", 4)
    cx = x + 36 + sw; cy = y - h * 0.62
    if sym == 0: c.drawCircle(cx, cy, 20, P(mark, 255, 6))
    elif sym == 1: rect(c, cx - 16, cy - 16, 32, 32, mark)
    else: poly(c, [(cx, cy - 22), (cx + 20, cy + 14), (cx - 20, cy + 14)], mark)

# ------------------------------------------------------------------ worlds
def _flash(c, p, u):
    fl = p.get("flash", 0)
    if isinstance(fl, (list, tuple)): fl = lerp(fl[0], fl[1], ease(u))
    if fl: rect(c, -6000, -6000, 16000, 16000, "#ffffff", int(255 * fl))

def _people(c, p, t, u, y0=FLOOR + 40):
    for v in sorted(p.get("ppl", []), key=lambda v: v.get("y", y0)):
        vx = anim_x(v, u)
        kw = {k: v[k] for k in ("kind", "seed", "expr", "pose", "swords", "helmet", "colr", "hand_sword", "item") if k in v}
        if "hs" in v: kw["hand_sword"] = lerp(v["hs"][0], v["hs"][1], ease(u))
        jp(c, vx, v.get("y", y0), v.get("s", 1.0), t, v.get("face", -1), **kw)

RCAM = {"wide": (1500, 600, 2800, 1300), "road": (1500, 760, 1700, 1000), "leader": (1650, 760, 1000, 720), "bros": (1250, 820, 900, 640),
        "goro": (1200, 760, 900, 640), "field": (900, 860, 1300, 800), "kneel": (1400, 860, 1300, 800)}
def draw_rice(c, t, u, p):
    _sky(c, warm=p.get("warm", 0.0))
    green_mountains(c, 640)
    # paddies
    for k, (y0, y1) in enumerate(((760, 830), (850, 1000), (1020, 1400))):
        lin_grad(c, -3000, y0, 9000, y1 - y0, "#9ab8c8", "#5a7a80")
        for j in range(30):
            yy = y0 + (y1 - y0) * (j / 30) ** 0.8; sp = 22 + (yy - 700) * 0.08
            x = -3000 + (j * 37) % 60
            while x < 6000:
                line(c, x, yy, x - 3, yy - (4 + (yy - 700) * 0.03), "#5a9a3a", 1.4 + (yy - 700) * 0.006, 220); x += sp
        rect(c, -3000, y1, 9000, 20 if k < 2 else 0, "#6a5a3a")
        for j in range(4): line(c, -3000, y0 + 10 + j * 18 + math.sin(t + j) * 3, 6000, y0 + 10 + j * 18 + math.sin(t + j) * 3, "#e8f0f4", 1.5, 60)
    # raised road
    path = skia.Path(); path.moveTo(-3000, 1000); path.lineTo(6000, 1000); path.lineTo(6000, 1080); path.lineTo(-3000, 1080); path.close()
    lin_grad(c, -3000, 990, 9000, 100, "#b09a6a", "#7a6440")
    grass(c, -3000, 6000, 1060, 1110, "#6a8a40", seed=3, n=500)
    if p.get("pines", True):
        for px in (-400, 2900, 3300): pine(c, px, 1000, 560)
    pr = p.get("proc")
    if pr:
        px = anim_x(pr, u)
        for k in range(pr.get("n", 4)):
            hx = px + k * 330
            if hx < -800 or hx > 4200: continue
            nobori(c, hx + 150, 1000, "#f0ece0", "#1a1a1a", 560, t, 0)
            horse(c, hx, 1030, 1.2, -1, t + k, ["#5a3a26", "#2a2420", "#7a5a3a", "#4a3a30"][k % 4], rider=dict(kind="samurai" if k else "lord", seed=k + 2, expr="angry" if k == 0 else None), walk=pr.get("walk", True))
    _people(c, p, t, u, 1030)
    kids(c, p, t, u, 1040)
    overlays(c, t, u, p)
    particles(c, "dust", t, 50, 3)
    fog(c, p.get("fog", 0.0), t)
    _flash(c, p, u)

def draw_house(c, t, u, p):
    night = p.get("night", False)
    rect(c, -2000, -1500, 7000, 4000, "#2a1e14")
    # shoji walls
    for k in range(9):
        x0 = 100 + k * 330
        lin_grad(c, x0, 180, 320, 620, "#f4ead0" if not night else "#5a5040", "#e0d0a8" if not night else "#3a3226")
        for i in range(4): line(c, x0 + i * 80, 180, x0 + i * 80, 800, "#5a3e26", 5)
        for j in range(6): line(c, x0, 180 + j * 104, x0 + 320, 180 + j * 104, "#5a3e26", 5)
        rect(c, x0, 180, 320, 620, "#3a2818", stroke=10)
    rect(c, -400, 120, 4000, 70, "#4a3222"); rect(c, -400, 790, 4000, 40, "#4a3222")
    # tatami floor
    lin_grad(c, -400, 830, 4000, 700, "#c8b878", "#8a7a48")
    for k in range(-2, 14):
        x = k * 300; line(c, x, 830, x - 120 + (x - 1500) * 0.25, 1500, "#5a4a28", 4, 200)
    for j in range(3): line(c, -400, 900 + j * 180, 3600, 900 + j * 180, "#5a4a28", 4, 160)
    # irori hearth
    rect(c, 1350, 960, 300, 150, "#3a2e26", r=6); rect(c, 1380, 980, 240, 110, "#6a6058")
    line(c, 1500, 120, 1500, 900, "#2a2018", 6); draw_pot(c, 1500, 960, 1.0, 0, "#2a2a2a")
    fire(c, 1500, 1060, t, 0.7)
    if p.get("futon"):
        for k in range(3): rect(c, 500 + k * 420, 1080, 360, 120, ["#5a6a8a", "#8a5a4a", "#6a7a5a"][k], r=20); rect(c, 500 + k * 420, 1080, 360, 120, OL, r=20, stroke=3)
    if p.get("shoes"):
        for k in range(4): oval(c, 300 + k * 70, 1230, 26, 10, "#b89a60"); oval(c, 300 + k * 70, 1230, 26, 10, OL, stroke=2)
        rect(c, 120, 1160, 600, 30, "#4a3222")
    if p.get("dinner"):
        for k in range(3):
            bx = 1100 + k * 220; rect(c, bx - 70, 1160, 140, 30, "#5a2a1a", r=4)
            circle(c, bx - 30, 1150, 26, "#f4f0e8"); circle(c, bx + 30, 1150, 24, "#6a3a22"); oval(c, bx + 30, 1144, 18, 6, "#c89a60")
    _people(c, p, t, u, 1220)
    kids(c, p, t, u, 1230)
    if night: rect(c, -2000, -1500, 7000, 4000, "#000010", 110); radial(c, 1500, 1000, 700, "#ffa040", 70)
    overlays(c, t, u, p)
    _flash(c, p, u)

def minka(c, x, y, w=600, h=260):
    rect(c, x - w / 2, y - h, w, h, "#7a5a3a"); wood_planks(c, x - w / 2, y - h, x + w / 2, y, "#6a4a2e", True, 60, int(x))
    rect(c, x - 80, y - 180, 160, 180, "#2a1e14")
    path = skia.Path(); path.moveTo(x - w / 2 - 80, y - h + 10); path.lineTo(x, y - h - 300); path.lineTo(x + w / 2 + 80, y - h + 10); path.close()
    pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - h - 300), skia.Point(0, y - h)], [col("#b8a070"), col("#6a5430")])); c.drawPath(path, pg); c.drawPath(path, P(OL, 255, 3))
    rnd = random.Random(int(x))
    for k in range(40): line(c, x + rnd.uniform(-w / 2, w / 2), y - h - rnd.uniform(0, 260), x + rnd.uniform(-w / 2, w / 2), y - h, "#5a4420", 1.4, 90)
    rect(c, x - 60, y - h - 300, 120, 40, "#4a3820")

VCAM = {"wide": (1500, 620, 2800, 1300), "guns": (2200, 760, 1100, 760), "bros": (1200, 820, 900, 640), "soldiers": (1900, 720, 1500, 900)}
def draw_village7(c, t, u, p):
    _sky(c, warm=p.get("warm", 0.1), dawn=p.get("dawn", False))
    green_mountains(c, 600)
    grass(c, -3000, 6000, 780, 1500, "#7a8a4a", seed=5, n=1200)
    for x in (300, 1100, 2600, 3400): minka(c, x, 900, 560, 240)
    pine(c, 1850, 920, 600); pine(c, -200, 900, 520)
    lin_grad(c, -3000, 980, 9000, 400, "#b8a070", "#8a7048")
    if p.get("army"):
        for k in range(10):
            nobori(c, 1500 + k * 190, 1000, "#f0ece0", "#1a1a1a", 340, t, k % 2)
    if p.get("rice"):
        for k in range(8): oval(c, 700 + (k % 4) * 90, 1070 - (k // 4) * 50, 50, 32, "#d8c080"); oval(c, 700 + (k % 4) * 90, 1070 - (k // 4) * 50, 50, 32, OL, stroke=2)
    _people(c, p, t, u, 1060)
    kids(c, p, t, u, 1070)
    overlays(c, t, u, p)
    particles(c, "dust", t, 40, 4)
    fog(c, p.get("fog", 0.0), t)
    _flash(c, p, u)

def tenshu(c, x, y, s=1.0, night=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    path = skia.Path(); path.moveTo(-420, 0); path.lineTo(-360, -260); path.lineTo(360, -260); path.lineTo(420, 0); path.close()
    c.drawPath(path, P("#7a7468")); rnd = random.Random(3)
    for k in range(60):
        yy = -rnd.uniform(10, 250); xx = rnd.uniform(-380, 380) * (1 - (-yy) / 1400)
        oval(c, xx, yy, rnd.uniform(20, 40), rnd.uniform(12, 20), mixc("#8a8478", "#000000", rnd.uniform(0, 0.3)), 230); oval(c, xx, yy, 30, 16, OL, 120, stroke=1.4)
    c.drawPath(path, P(OL, 255, 3))
    wc = "#f4f2ea" if not night else "#8a90a0"; rc = "#2a2c34"
    for k, (w, h) in enumerate(((330, 150), (260, 130), (190, 120), (120, 110))):
        yb = -260 - sum(hh for _, hh in ((330, 150), (260, 130), (190, 120), (120, 110))[:k])
        rect(c, -w, yb - h, 2 * w, h, wc); rect(c, -w, yb - h, 2 * w, h, OL, stroke=2.4)
        for j in range(3): rect(c, -w + 30 + j * (2 * w - 60) / 3, yb - h + 40, 40, 40, "#2a2018" if not night else "#ffc060")
        path = skia.Path(); path.moveTo(-w - 70, yb - h + 30); path.quadTo(-w - 20, yb - h - 10, -w + 20, yb - h - 30); path.lineTo(w - 20, yb - h - 30); path.quadTo(w + 20, yb - h - 10, w + 70, yb - h + 30); path.lineTo(w + 40, yb - h + 30); path.lineTo(-w - 40, yb - h + 30); path.close()
        c.drawPath(path, P(rc)); c.drawPath(path, P(OL, 255, 2.4))
        line(c, -w - 60, yb - h + 28, w + 60, yb - h + 28, "#4a4c56", 3)
    yb = -260 - 510
    poly(c, [(-80, yb + 10), (0, yb - 60), (80, yb + 10)], rc); poly(c, [(-80, yb + 10), (0, yb - 60), (80, yb + 10)], OL, stroke=2)
    for d in (-1, 1): oval(c, d * 60, yb - 20, 14, 26, "#e0b040")
    c.restore()

CCAM = {"wide": (1500, 520, 2800, 1300), "gate": (1500, 800, 1100, 760), "wall": (900, 640, 1000, 720), "bros": (1250, 860, 900, 640)}
def draw_castle(c, t, u, p):
    night = p.get("night", False)
    _sky(c, night=night, warm=p.get("warm", 0.2))
    green_mountains(c, 640, haze=0.1) if not night else None
    if night: rect(c, -3000, 400, 9000, 800, "#0a1222")
    tenshu(c, 1700, 760, 1.15, night)
    # outer wall + gate
    rect(c, -2000, 760, 7000, 220, "#f0ece4" if not night else "#7a8090"); rect(c, -2000, 740, 7000, 30, "#2a2c34")
    for k in range(40): rect(c, -2000 + k * 180, 820, 30, 22, "#2a2018")
    rect(c, 1350, 800, 300, 180, "#3a2a1c"); wood_planks(c, 1360, 810, 1640, 980, "#5a3a22", True, 70, 4)
    for k in range(6): circle(c, 1400 + k * 46, 900, 7, "#1a1a1a")
    lin_grad(c, -3000, 980, 9000, 500, "#9a8a6a" if not night else "#2a2a34", "#6a5a40" if not night else "#14141c")
    if p.get("ninja") is not None:
        k = clamp(p["ninja"] if not isinstance(p["ninja"], dict) else u)
        jp(c, 820, lerp(1000, 760, k), 1.0, t, 1, "ninja", seed=3, pose="stand")
    _people(c, p, t, u, 1060)
    kids(c, p, t, u, 1070)
    if night:
        rect(c, -6000, -6000, 16000, 16000, "#000018", 90)
        for lx in (1300, 1700): radial(c, lx, 940, 200, "#ffb050", 90); circle(c, lx, 940, 16, "#ffd080")
    overlays(c, t, u, p)
    fog(c, p.get("fog", 0.0), t)
    _flash(c, p, u)

KCAM = {"wide": (1500, 700, 2400, 1100), "oan": (1700, 760, 700, 520), "bros": (1250, 820, 900, 640), "room": (1500, 760, 1500, 900)}
def draw_kitchen(c, t, u, p):
    night = p.get("night", False)
    rect(c, -2000, -1500, 7000, 4000, "#2a1e14")
    wood_planks(c, -400, 100, 3600, 900, "#5a3e26", True, 90, 7)
    for k in range(5): rect(c, -400 + k * 900, 60, 60, 900, "#3a2616")
    rect(c, -400, 60, 4000, 70, "#3a2616")
    lin_grad(c, -400, 900, 4000, 700, "#6a5038", "#3a2a1c")
    if not p.get("heads"):
        for k in range(3):  # kamado stoves
            x = 400 + k * 420; rect(c, x - 140, 760, 280, 160, "#8a7a68", r=20); rect(c, x - 140, 760, 280, 160, OL, r=20, stroke=3)
            oval(c, x, 760, 100, 26, "#2a2a2a"); oval(c, x, 900, 60, 36, "#1a0e08"); fire(c, x, 910, t + k, 0.45)
            for j in range(3): c.drawOval(skia.Rect.MakeLTRB(x - 60, 600 - j * 90 - (t * 40 % 90), x + 60, 700 - j * 90 - (t * 40 % 90)), P("#e8e8e8", 60, blur=20))
        for k in range(6): oval(c, 2300 + (k % 3) * 140, 980 - (k // 3) * 70, 60, 40, "#d8c080"); oval(c, 2300 + (k % 3) * 140, 980 - (k // 3) * 70, 60, 40, OL, stroke=2)
    else:  # Oan's room at night: rows of lidded wooden buckets, lantern (nothing graphic)
        for k in range(10):
            x = 600 + (k % 5) * 260; y = 1000 + (k // 5) * 130
            rect(c, x - 60, y - 110, 120, 110, "#8a6a40", r=10); rect(c, x - 60, y - 110, 120, 110, OL, r=10, stroke=3)
            oval(c, x, y - 112, 66, 16, "#6a4a2a"); line(c, x - 60, y - 60, x + 60, y - 60, "#4a3220", 4)
            rect(c, x - 30, y - 98, 60, 22, "#f0e8d0"); line(c, x - 20, y - 88, x + 20, y - 88, "#2a2018", 2)
    _people(c, p, t, u, 1100)
    kids(c, p, t, u, 1110)
    if night or p.get("heads"):
        rect(c, -6000, -6000, 16000, 16000, "#000010", 150)
        radial(c, 2200, 900, 600, "#ffb050", 90); rect(c, 2170, 820, 60, 90, "#f0d8a0", r=10); radial(c, 2200, 860, 120, "#ffd080", 160)
    overlays(c, t, u, p)
    _flash(c, p, u)

YCAM = {"wide": (1500, 640, 2600, 1200), "helmet": (1500, 700, 800, 600), "bros": (1100, 840, 900, 640), "armor": (1800, 700, 900, 640)}
def draw_yard(c, t, u, p):
    _sky(c, warm=0.15)
    tenshu(c, 2600, 560, 0.7)
    rect(c, -3000, 480, 9000, 220, "#f0ece4"); rect(c, -3000, 470, 9000, 24, "#2a2c34")
    lin_grad(c, -3000, 700, 9000, 800, "#e8dcc0", "#b8a888")
    rnd = random.Random(2)
    for _ in range(300): circle(c, rnd.uniform(-1000, 4000), rnd.uniform(720, 1400), rnd.uniform(1, 3), "#9a8a6a", 120)
    if p.get("rack", True):
        rect(c, 200, 640, 360, 200, "#5a3e26");
        for k in range(6): line(c, 230 + k * 55, 650, 240 + k * 55, 840, "#c8a070", 7)
    for k in range(p.get("trainers", 6)):
        jp(c, 900 + k * 260, 960 + (k % 2) * 60, 0.95, t, 1 if k % 2 else -1, "sam", seed=k + 20, pose="train", swords=False)
    _people(c, p, t, u, 1060)
    kids(c, p, t, u, 1070)
    overlays(c, t, u, p)
    particles(c, "dust", t, 60, 6)
    _flash(c, p, u)

BTCAM = {"wide": (1500, 560, 3000, 1400), "hill": (2700, 520, 1300, 900), "lines": (1300, 760, 1600, 1000), "bros": (900, 860, 1000, 700), "clash": (1500, 800, 1300, 860)}
def draw_battle(c, t, u, p):
    _sky(c, warm=0.05)
    green_mountains(c, 560, haze=0.2, seed=8)
    # hills of the valley
    path = skia.Path(); path.moveTo(2000, 900); path.cubicTo(2300, 420, 3100, 420, 3600, 900); path.close(); c.drawPath(path, P("#5a7a4a"))
    lin_grad(c, -3000, 760, 9000, 800, "#7a8a50", "#4a5a34")
    # kobayakawa on the hill (red banners)
    turn = p.get("turn", 0)
    for k in range(9):
        bx = 2450 + k * 70 + (turn * u * -300 if turn else 0); by = 640 + abs(k - 4) * 20 + (turn * u * 140 if turn else 0)
        nobori(c, bx, by, "#b82a24", "#f0e0c0", 200, t, 2)
    # two armies
    rnd = random.Random(4)
    fight = p.get("fight", 0)
    for side, (x0, x1, colr, sym) in enumerate(((-600, 1150, "#f0ece0", 0), (1550, 3200, "#2a3a6a", 1))):
        for k in range(46):
            x = rnd.uniform(x0, x1); y = rnd.uniform(800, 1000)
            if fight: x += (1 if side == 0 else -1) * math.sin(t * 2 + k) * 20
            nobori(c, x, y, colr, "#1a1a1a" if side == 0 else "#f0e0c0", 170 + (y - 800) * 0.4, t, sym)
            circle(c, x - 10, y - 40, 14, "#2a2a2c"); rect(c, x - 22, y - 30, 26, 30, "#3a3030")
    if fight:
        for k in range(14):
            sx = rnd.uniform(900, 1700); sy = rnd.uniform(700, 900)
            c.drawCircle(sx, sy - (t * 30 + k * 13) % 120, 60 + (t * 20 + k * 9) % 60, P("#e8e4dc", 110, blur=24))
        for k in range(10):
            ax = (rnd.uniform(-200, 1200) + t * 900) % 1600 - 200; line(c, 400 + ax, 600 - ax * 0.15, 440 + ax, 594 - ax * 0.15, "#2a2018", 3)
    if p.get("carts"):
        for k in range(3):
            cx = 300 + k * 320
            for j in range(5): oval(c, cx + (j % 3) * 60 - 60, 1090 - (j // 3) * 40, 40, 26, "#d8c080")
            circle(c, cx - 70, 1120, 34, "#4a3220", stroke=8); circle(c, cx + 70, 1120, 34, "#4a3220", stroke=8)
    _people(c, p, t, u, 1120)
    kids(c, p, t, u, 1130)
    overlays(c, t, u, p)
    fog(c, p.get("fog", 0.0), t)
    _flash(c, p, u)

WCAM = {"wide": (1500, 700, 2400, 1100), "fire": (1500, 820, 1200, 760), "adams": (1750, 780, 800, 600), "bros": (1250, 840, 900, 640)}
def draw_woods(c, t, u, p):
    night = p.get("night", True)
    _sky(c, night=night)
    for k in range(18): pine(c, -400 + k * 260, 820 + (k % 3) * 30, 700 + (k % 4) * 80, "#1e3a2a" if night else "#2a4a3a")
    lin_grad(c, -3000, 880, 9000, 700, "#2a3424" if night else "#5a6a3a", "#141a12" if night else "#3a4a28")
    if p.get("fire", True):
        fire(c, 1500, 1060, t, 1.1)
    _people(c, p, t, u, 1080)
    kids(c, p, t, u, 1090)
    if night:
        rect(c, -6000, -6000, 16000, 16000, "#000014", 100)
        radial(c, 1500, 1000, 800, "#ff9a40", 110)
        particles(c, "embers", t, 30, 8, (1300, 600, 1700, 1050))
    overlays(c, t, u, p)
    fog(c, p.get("fog", 0.0), t)
    _flash(c, p, u)

ECAM = {"wide": (1500, 560, 3000, 1400), "pyramid": (1900, 420, 1700, 1100), "block": (1300, 820, 1100, 760), "bros": (900, 900, 900, 640)}
def draw_desert(c, t, u, p):
    p_ = skia.Paint(AntiAlias=True)
    p_.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -2500), skia.Point(0, 900)], [col("#3a7ac8"), col("#9ac8e8"), col("#fff0d0")], [0, 0.6, 1]))
    c.drawRect(skia.Rect.MakeLTRB(-4000, -2500, 8000, 1200), p_)
    radial(c, 2600, -200, 900, "#fff8d0", 200); circle(c, 2600, -200, 110, "#ffffff")
    # pyramid (unfinished top)
    pts = [(900, 880), (1900, -80), (2900, 880)]
    poly(c, [(900, 880), (1780, 35), (2020, 35), (2900, 880)], "#d8b878"); poly(c, [(1900, 35), (2020, 35), (2900, 880), (1900, 880)], "#b8945a")
    for k in range(18):
        yy = 880 - k * 47; w = 1000 * (yy - 35) / 845
        line(c, 1900 - w, yy, 1900 + w, yy, "#9a7a48", 2, 180)
    # ramp
    poly(c, [(300, 1000), (1500, 380), (1650, 400), (700, 1000)], "#c8a870"); poly(c, [(300, 1000), (1500, 380), (1650, 400), (700, 1000)], OL, 120, stroke=2)
    lin_grad(c, -3000, 880, 9000, 700, "#e8c890", "#c8a060")
    rnd = random.Random(7)
    for _ in range(200): line(c, rnd.uniform(-1000, 4500), rnd.uniform(900, 1500), rnd.uniform(-1000, 4500), rnd.uniform(900, 1500), "#d8b070", 2, 40)
    # block on sledge + pullers
    bx = 900 + u * 60
    rect(c, bx - 140, 900, 280, 170, "#d8c088"); rect(c, bx - 140, 900, 280, 170, OL, stroke=3); rect(c, bx - 160, 1070, 320, 24, "#7a5a30")
    for k in range(14):
        px = bx + 220 + k * 70 + math.sin(t * 3 + k) * 4
        line(c, bx + 140, 1000, px, 1010, "#a8875a", 3)
        c.save(); c.translate(px, 1080); c.scale(0.55, 0.55)
        path = skia.Path(); path.moveTo(-14, 0); path.lineTo(-4, -120); path.lineTo(20, -116); path.lineTo(14, 0); path.close(); c.drawPath(path, P("#8a5a3a"))
        rect(c, -16, -70, 36, 26, "#f0e8d0"); circle(c, 12, -134, 16, "#7a4a2a")
        c.restore()
    _people(c, p, t, u, 1180)
    kids(c, p, t, u, 1190)
    rect(c, -6000, -6000, 16000, 16000, "#ffd890", 30)
    overlays(c, t, u, p)
    _flash(c, p, u)

def draw_tent7(c, t, u, p):
    draw_tent6(c, t, u, p)
    if p.get("glow"):
        k = 0.5 + 0.5 * math.sin(t * 6)
        radial(c, 905, 860, 260, "#bfe4ff", int(120 + 100 * k))

WORLDS7 = {"rice": (draw_rice, RCAM), "house": (draw_house, {"wide": (1500, 760, 2600, 1200), "shoes": (500, 1060, 900, 640), "dinner": (1400, 1020, 1100, 700), "bros": (1250, 1000, 900, 640), "sleep": (1100, 1060, 1300, 800)}),
           "village7": (draw_village7, VCAM), "castle": (draw_castle, CCAM), "kitchen": (draw_kitchen, KCAM), "yard": (draw_yard, YCAM),
           "battle": (draw_battle, BTCAM), "woods": (draw_woods, WCAM), "desert": (draw_desert, ECAM), "tent7": (draw_tent7, TCAM)}
