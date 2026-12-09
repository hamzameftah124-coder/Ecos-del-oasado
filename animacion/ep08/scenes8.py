# Ancient Egypt, Giza ~2560 BC (+ plague street teaser). Painted style like scenes7.
import math, random, skia
from gfx import *
from scenes import overlays, anim_x
from scenes5 import soft_shadow
from scenes6 import clouds, fog, grass, god_rays, particles, kids, fire, FLOOR
from scenes7 import _shade, OL, draw_woods, WCAM, _flash, pine

ESKIN = ["#b8784a", "#a86a40", "#c4865a", "#9a5e38", "#b27448"]

def eg(c, x, y, s=1.0, t=0.0, face=1, kind="worker", seed=0, expr=None, pose="stand", item=None, colr=None):
    """kinds: worker, overseer, priest, woman, doctor, scribe, embalmer, plague"""
    skin = ESKIN[seed % len(ESKIN)]
    s *= 1.3
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if pose != "sit": c.drawOval(skia.Rect.MakeLTRB(-60, -10, 60, 10), P("#000000", 90, blur=8))
    bob = math.sin(t * 2 + seed) * 1.5
    hip = -150 if pose != "sit" else -62
    pull = pose == "pull"
    if pull:
        c.save(); c.translate(0, hip); c.rotate(-24); c.translate(0, -hip)
    linen = "#f2ead6"
    if kind == "plague":
        path = skia.Path(); path.moveTo(-44, 0); path.lineTo(-36, hip - 110); path.lineTo(36, hip - 110); path.lineTo(46, 0); path.close(); _shade(c, path, "#1a1a1e")
        for k in range(4): line(c, -24 + k * 16, hip - 90, -30 + k * 20, -4, "#000000", 2, 160)
        rect(c, -38, hip - 40, 76, 10, "#3a2a1a")
    elif kind in ("woman", "priest", "embalmer"):
        path = skia.Path(); path.moveTo(-34, 0); path.lineTo(-28, hip - 60); path.lineTo(28, hip - 60); path.lineTo(36, 0); path.close(); _shade(c, path, linen)
        for k in range(4): line(c, -20 + k * 14, hip - 40, -26 + k * 18, -4, "#c8bea6", 2, 160)
        for dx in (-12, 12): oval(c, dx + 6, -4, 14, 6, skin)
    elif pose == "sit":
        path = skia.Path(); path.moveTo(-30, hip - 6); path.quadTo(40, hip - 30, 58, -36); path.lineTo(58, -6); path.lineTo(-30, -6); path.close(); _shade(c, path, skin)
    else:
        for k, dx in enumerate((-13, 13)):
            sw = math.sin(t * 5 + k * 3) * 10 if pull else 0
            path = skia.Path(); path.moveTo(dx - 11, hip); path.lineTo(dx - 9 + sw, -12); path.lineTo(dx + 9 + sw, -12); path.lineTo(dx + 11, hip); path.close(); _shade(c, path, skin, dx - 12, dx + 12)
            oval(c, dx + 6 + sw, -5, 15, 6, mixc(skin, "#000000", 0.2))
    top = hip - 118 + bob
    # torso
    if kind == "plague":
        path = skia.Path(); path.moveTo(-40, hip - 30); path.lineTo(-42, top + 16); path.quadTo(0, top - 8, 42, top + 16); path.lineTo(40, hip - 30); path.close(); _shade(c, path, "#1a1a1e")
    elif kind in ("woman", "priest", "embalmer"):
        path = skia.Path(); path.moveTo(-34, hip - 50); path.lineTo(-36, top + 16); path.quadTo(0, top - 6, 36, top + 16); path.lineTo(34, hip - 50); path.close(); _shade(c, path, linen if kind != "woman" else mixc(skin, linen, 0.5))
        if kind == "priest":
            path = skia.Path(); path.moveTo(-36, top + 20); path.lineTo(30, top + 10); path.lineTo(26, hip - 20); path.lineTo(-30, hip - 10); path.close(); _shade(c, path, "#d0a050")
            rnd = random.Random(2)
            for _ in range(10): circle(c, rnd.uniform(-26, 22), rnd.uniform(top + 24, hip - 20), 4, "#4a2a10")
    else:
        path = skia.Path(); path.moveTo(-34, hip + 4); path.lineTo(-36, top + 16); path.quadTo(0, top - 6, 36, top + 16); path.lineTo(34, hip + 4); path.close(); _shade(c, path, skin)
        line(c, -10, top + 30, 12, top + 34, mixc(skin, "#000000", 0.3), 2, 120)
        # kilt (shendyt)
        path = skia.Path(); path.moveTo(-36, hip - 6); path.lineTo(-40, hip + 62); path.lineTo(40, hip + 62); path.lineTo(36, hip - 6); path.close(); _shade(c, path, linen)
        poly(c, [(-4, hip), (24, hip + 60), (4, hip + 60)], "#e0d6bc")
        rect(c, -37, hip - 10, 74, 9, "#c89a40" if kind in ("overseer", "scribe", "doctor") else "#b8a888")
        if kind in ("overseer", "scribe", "doctor"):
            for k in range(7): circle(c, -24 + k * 8, top + 14 + abs(k - 3) * 2, 4, ["#2a6ab0", "#d0a040", "#2a9a8a"][k % 3])
    # arms
    armc = skin if kind != "plague" else "#1a1a1e"
    def arm(sx, ex, ey, w=10):
        path = skia.Path(); path.moveTo(sx - w, top + 22); path.lineTo(ex - w + 2, ey); path.lineTo(ex + w - 2, ey); path.lineTo(sx + w, top + 22); path.close()
        _shade(c, path, armc, sx - 12, sx + 12)
        c.drawCircle(ex, ey + 8, 9, P(mixc(skin, "#000000", 0.1) if kind != "plague" else "#2a2420")); c.drawCircle(ex, ey + 8, 9, P(OL, 255, 2))
    if pull:
        arm(-30, -70, top + 30); arm(30, -60, top + 40)
    elif item == "stick":
        arm(-38, -44, hip + 8); arm(38, 50, top + 70)
        line(c, 54, hip + 70, 70, top - 40, "#6a4a2a", 6)
    elif item == "jar":
        arm(-38, 30, top + 50); arm(38, 56, top + 60)
        path = skia.Path(); path.moveTo(50, top + 50); path.quadTo(110, top + 60, 96, top + 110); path.lineTo(66, top + 110); path.quadTo(40, top + 70, 50, top + 50); path.close(); _shade(c, path, "#b8704a", 40, 110)
        if t % 1 < 2: line(c, 98, top + 70, 120, hip + 140, "#9ad0f0", 5, 200)
    elif item == "papyrus":
        arm(-38, 20, top + 60); arm(38, 50, top + 60)
        rect(c, 10, top + 40, 60, 40, "#e8d8a0"); for_ = [line(c, 16, top + 48 + k * 8, 62, top + 48 + k * 8, "#2a2018", 1.5) for k in range(4)]
    elif item == "hook":
        arm(-38, -44, hip + 8); arm(38, 56, top + 40)
        line(c, 60, top + 48, 110, top - 20, "#b0b8c0", 4); line(c, 110, top - 20, 104, top - 30, "#b0b8c0", 4)
    else:
        arm(-38, -44, hip + 8); arm(38, 44, hip + 8)
    # head
    hy = top - 30; hr = 26
    rect(c, -9, top - 12, 18, 16, mixc(skin, "#000000", 0.15))
    if kind == "embalmer":  # jackal (Anubis) mask
        path = skia.Path(); path.moveTo(-hr, hy + 10); path.quadTo(-hr - 4, hy - hr - 10, 0, hy - hr - 6); path.lineTo(hr + 34, hy + 4); path.lineTo(hr + 30, hy + 14); path.quadTo(0, hy + 26, -hr, hy + 10); path.close(); _shade(c, path, "#1a1a1a")
        poly(c, [(-10, hy - hr - 2), (-4, hy - hr - 46), (8, hy - hr - 4)], "#1a1a1a"); poly(c, [(4, hy - hr - 2), (14, hy - hr - 44), (20, hy - hr)], "#1a1a1a")
        oval(c, 14, hy - 6, 6, 3, "#e0b040"); line(c, -hr, hy + 4, hr + 30, hy + 8, "#d0a040", 2)
        c.restore() if pull else None
        c.restore(); return
    if kind == "plague":
        hp_ = P("#e8d8b8")
        circle(c, 0, hy, hr + 2, "#d8c8a0"); circle(c, 0, hy, hr + 2, OL, stroke=2.4)
        path = skia.Path(); path.moveTo(10, hy - 6); path.quadTo(70, hy + 10, 96, hy + 50); path.quadTo(50, hy + 30, 6, hy + 18); path.close(); _shade(c, path, "#d0b890", 10, 96)
        circle(c, 12, hy - 6, 9, "#1a2a3a"); circle(c, 12, hy - 6, 9, "#c8a040", stroke=2.4); circle(c, 14, hy - 8, 2.5, "#e8f0ff")
        oval(c, 0, hy - hr - 4, hr + 36, 8, "#141416"); rect(c, -hr - 4, hy - hr - 46, 2 * hr + 8, 44, "#141416", r=6)
        c.restore() if pull else None
        c.restore(); return
    hp_ = skia.Paint(AntiAlias=True)
    hp_.setShader(skia.GradientShader.MakeRadial(skia.Point(-8, hy - 10), hr * 1.6, [col(mixc(skin, "#ffffff", 0.12)), col(skin), col(mixc(skin, "#3a1a0a", 0.35))], [0.0, 0.55, 1.0]))
    path = skia.Path(); path.moveTo(-hr, hy - 4); path.quadTo(-hr, hy - hr - 6, 0, hy - hr - 4); path.quadTo(hr + 2, hy - hr - 6, hr, hy - 2)
    path.quadTo(hr + 4, hy + 16, 10, hy + hr + 2); path.quadTo(-6, hy + hr + 4, -hr + 4, hy + 12); path.close()
    c.drawPath(path, hp_); c.drawPath(path, P(OL, 255, 2.6))
    oval(c, -hr + 6, hy + 2, 6, 9, mixc(skin, "#6a3a1a", 0.25)); oval(c, -hr + 6, hy + 2, 6, 9, OL, stroke=1.6)
    hair = "#141210"
    if kind in ("woman", "overseer", "scribe", "doctor"):  # black wig
        path = skia.Path(); path.moveTo(-hr - 6, hy + (44 if kind == "woman" else 22)); path.quadTo(-hr - 8, hy - hr - 12, 2, hy - hr - 10); path.quadTo(hr + 6, hy - hr - 12, hr + 2, hy - 10)
        path.lineTo(hr - 6, hy - 12); path.quadTo(-6, hy - 22, -hr + 8, hy + 2); path.lineTo(-hr + 6, hy + (44 if kind == "woman" else 22)); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OL, 255, 2))
        for k in range(7): line(c, -hr - 2 + k * 5, hy - hr + 4, -hr - 2 + k * 5, hy + (40 if kind == "woman" else 20), "#2a2622", 1.4, 200)
        if kind == "woman": rect(c, -hr - 4, hy - hr + 2, 2 * hr + 6, 6, "#d0a040")
    elif kind == "worker":
        oval(c, -2, hy - hr + 4, hr - 2, 10, hair, 200)
        if seed % 2: rect(c, -hr - 2, hy - hr + 2, 2 * hr + 2, 8, "#f2ead6")
    # kohl eyes
    ex = 9; ey = hy - 3
    brow = "#141210"
    if expr in ("angry", "shout"):
        line(c, ex - 8, ey - 12, ex + 4, ey - 7, brow, 3.4); line(c, ex + 9, ey - 7, ex + 20, ey - 12, brow, 3.4)
    elif expr in ("sad", "scared"):
        line(c, ex - 8, ey - 8, ex + 4, ey - 12, brow, 3); line(c, ex + 9, ey - 12, ex + 20, ey - 8, brow, 3)
    else:
        line(c, ex - 8, ey - 10, ex + 4, ey - 11, brow, 3); line(c, ex + 9, ey - 11, ex + 20, ey - 10, brow, 3)
    for e in (ex - 2, ex + 14):
        oval(c, e, ey, 4.6, 2.6, "#f4f0e8"); circle(c, e + 1, ey, 2.2, "#2a1a10"); circle(c, e + 1.6, ey - 0.6, 0.8, "#ffffff")
        line(c, e - 5, ey - 2.6, e + 7, ey - 1.6, "#0a0806", 2.2); line(c, e + 4, ey + 1.5, e + 9, ey + 0.5, "#0a0806", 1.6)
    path = skia.Path(); path.moveTo(ex + 6, ey); path.quadTo(ex + 15, ey + 11, ex + 9, ey + 13); path.quadTo(ex + 6, ey + 14, ex + 4, ey + 12)
    c.drawPath(path, P(mixc(skin, "#3a1a0a", 0.45), 255, 2))
    my = ey + 21
    if expr in ("shout", "smile", "laugh"):
        path = skia.Path(); path.moveTo(ex - 1, my - 5); path.quadTo(ex + 8, my + (6 if expr != "shout" else 9), ex + 17, my - 5); path.close()
        c.drawPath(path, P("#4a1a1c")); rect(c, ex + 1, my - 5, 14, 4, "#f4f0e0")
    elif expr in ("sad", "scared"):
        path = skia.Path(); path.moveTo(ex + 1, my); path.quadTo(ex + 8, my - 5, ex + 15, my); c.drawPath(path, P(OL, 255, 1.8))
    elif expr == "shock":
        oval(c, ex + 8, my - 1, 5, 7, "#3a1416")
    else:
        line(c, ex + 2, my - 2, ex + 14, my - 2, mixc(skin, "#2a0a00", 0.6), 2)
    if pull: c.restore()
    c.restore()

def _people(c, p, t, u, y0=FLOOR + 40):
    for v in sorted(p.get("ppl", []), key=lambda v: v.get("y", y0)):
        vx = anim_x(v, u)
        kw = {k: v[k] for k in ("kind", "seed", "expr", "pose", "item", "colr") if k in v}
        eg(c, vx, v.get("y", y0), v.get("s", 1.0), t, v.get("face", -1), **kw)

def _desert_sky(c, night=False, warm=0.0):
    if night:
        lin_grad(c, -4000, -2500, 12000, 3600, "#050a18", "#1c2440"); rnd = random.Random(9)
        for _ in range(300): circle(c, rnd.uniform(-2000, 5000), rnd.uniform(-1500, 600), rnd.uniform(0.8, 2.4), "#ffffff", int(rnd.uniform(80, 230)))
        return
    p_ = skia.Paint(AntiAlias=True)
    p_.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -2500), skia.Point(0, 900)], [col(mixc("#3a7ac8", "#c86a3a", warm)), col(mixc("#9ac8e8", "#f0a060", warm)), col(mixc("#fff0d0", "#ffd090", warm))], [0, 0.6, 1]))
    c.drawRect(skia.Rect.MakeLTRB(-4000, -2500, 8000, 1200), p_)
    radial(c, 2600, -200, 900, "#fff8d0", 200); circle(c, 2600, -200, 110, "#ffffff")

def pyramid(c, cx, base_y, half=1000, h=960, built=0.85, scaff=True):
    top_y = base_y - h; cut = base_y - h * built; wcut = half * (1 - built)
    poly(c, [(cx - half, base_y), (cx - wcut, cut), (cx, cut), (cx, base_y)], "#d8b878")
    poly(c, [(cx, cut), (cx + wcut, cut), (cx + half, base_y), (cx, base_y)], "#b8945a")
    for k in range(int(h * built / 34)):
        yy = base_y - k * 34; w = half * (yy - top_y) / h
        line(c, cx - w, yy, cx + w, yy, "#9a7a48", 2, 170)
        for j in range(-int(w // 70), int(w // 70)): line(c, cx + j * 70 + (k % 2) * 35, yy, cx + j * 70 + (k % 2) * 35, yy - 34, "#9a7a48", 1.2, 90)
    # white casing on the lower part
    poly(c, [(cx - half, base_y), (cx - half * 0.86, base_y - h * 0.14), (cx + half * 0.86, base_y - h * 0.14), (cx + half, base_y)], "#f4ecd8", 200)
    if scaff:
        rnd = random.Random(3)
        for _ in range(60):
            px = rnd.uniform(cx - half * built * 0.9, cx + half * built * 0.9); py = rnd.uniform(cut + 30, base_y - 40)
            if abs(px - cx) > half * (py - top_y) / h * 0.95: continue
            circle(c, px, py - 6, 4, "#5a3a22"); rect(c, px - 3, py - 2, 6, 10, "#f0e8d0")

DCAM = {"wide": (1500, 560, 3000, 1400), "pyramid": (1900, 420, 1700, 1100), "block": (1300, 860, 1300, 800), "bros": (900, 920, 900, 640),
        "sledge": (1250, 900, 1100, 700), "water": (1650, 920, 900, 640), "overseer": (1200, 900, 900, 640), "ramp": (1100, 600, 1500, 1000)}
def draw_giza(c, t, u, p):
    _desert_sky(c, warm=p.get("warm", 0.0))
    pyramid(c, 1900, 880, 1000, 960, p.get("built", 0.85))
    # ramp
    poly(c, [(300, 1000), (1500, 380), (1650, 400), (700, 1000)], "#c8a870"); poly(c, [(300, 1000), (1500, 380), (1650, 400), (700, 1000)], OL, 120, stroke=2)
    rnd = random.Random(5)
    for k in range(40):  # workers on ramp
        f = (k / 40 + t * 0.01) % 1; px = lerp(500, 1560, f); py = lerp(1000, 390, f)
        circle(c, px, py - 14, 5, "#5a3a22"); rect(c, px - 4, py - 10, 8, 12, "#f0e8d0")
    lin_grad(c, -3000, 880, 9000, 700, "#e8c890", "#c8a060")
    for _ in range(220): line(c, rnd.uniform(-1000, 4500), rnd.uniform(900, 1500), rnd.uniform(-1000, 4500), rnd.uniform(900, 1500), "#d8b070", 2, 40)
    if p.get("sledge", True):
        mv = p.get("move", 0.0)
        bx = 900 + u * 80 * mv + (p.get("bx", 0))
        rect(c, bx - 190, 840, 380, 240, "#d8c088"); rect(c, bx - 190, 840, 380, 240, OL, stroke=3)
        for j in range(5): line(c, bx - 190, 880 + j * 40, bx + 190, 884 + j * 40, "#b8a068", 2, 150)
        path = skia.Path(); path.moveTo(bx - 180, 1080); path.lineTo(bx + 200, 1080); path.quadTo(bx + 240, 1080, bx + 250, 1050); path.lineTo(bx + 250, 1100); path.lineTo(bx - 180, 1100); path.close(); c.drawPath(path, P("#7a5a30")); c.drawPath(path, P(OL, 255, 2))
        if p.get("wet"): oval(c, bx + 320, 1110, 220, 26, "#a88a58", 200)
        n = p.get("pullers", 10)
        for k in range(n):
            px = bx + 300 + k * 90
            line(c, bx + 190, 1000, px - 20, 1010, "#a8875a", 4)
            eg(c, px, 1110 + (k % 2) * 14, 0.62, t + k * 0.3, 1, "worker", seed=k, pose="pull")
    _people(c, p, t, u, 1130)
    kids(c, p, t, u, 1140)
    particles(c, "dust", t, 60, 7)
    rect(c, -6000, -6000, 16000, 16000, "#ffd890", 25)
    overlays(c, t, u, p)
    _flash(c, p, u)

def mudhouse(c, x, y, w=420, h=230, seed=0):
    rect(c, x - w / 2, y - h, w, h, "#b08858"); rnd = random.Random(seed)
    for k in range(int(h / 26)):
        for j in range(int(w / 52)): rect(c, x - w / 2 + j * 52 + (k % 2) * 26, y - h + k * 26, 50, 24, mixc("#b08858", "#5a3a1a", rnd.uniform(0, 0.15)), 200)
    rect(c, x - w / 2 - 10, y - h - 16, w + 20, 18, "#8a6a40"); rect(c, x - 50, y - 150, 100, 150, "#3a2214")
    rect(c, x + w / 2 - 110, y - h + 50, 50, 40, "#2a1a10")

VCAM8 = {"wide": (1500, 620, 2800, 1300), "street": (1300, 800, 1400, 900), "bros": (1200, 880, 900, 640), "kohl": (1600, 800, 700, 520)}
def draw_village8(c, t, u, p):
    _desert_sky(c, warm=p.get("warm", 0.45))
    pyramid(c, 2700, 700, 600, 560, 0.85, scaff=False)
    lin_grad(c, -3000, 700, 9000, 800, "#d8b880", "#b89060")
    for k, x in enumerate((-100, 450, 1000, 2100, 2650, 3200)): mudhouse(c, x, 960, 460, 240, k)
    # bakery: domed ovens + beer jars
    for k in range(3):
        bx = 1450 + k * 160; path = skia.Path(); path.moveTo(bx - 60, 1000); path.quadTo(bx, 860, bx + 60, 1000); path.close(); c.drawPath(path, P("#9a6a40")); c.drawPath(path, P(OL, 255, 2))
        oval(c, bx, 990, 18, 12, "#2a1208")
        c.drawCircle(bx, 840 - (t * 30 + k * 40) % 120, 40, P("#e8e8e8", 50, blur=20))
    for k in range(5):
        jx = 1400 + k * 70; path = skia.Path(); path.moveTo(jx - 22, 1080); path.quadTo(jx - 34, 1030, jx - 12, 1010); path.lineTo(jx + 12, 1010); path.quadTo(jx + 34, 1030, jx + 22, 1080); path.close(); _shade(c, path, "#b8704a", jx - 30, jx + 30)
    _people(c, p, t, u, 1100)
    kids(c, p, t, u, 1110)
    if p.get("warm", 0.45) > 0.3: rect(c, -6000, -6000, 16000, 16000, "#ff9a40", 30)
    overlays(c, t, u, p)
    particles(c, "dust", t, 40, 9)
    _flash(c, p, u)

TCAM8 = {"wide": (1500, 760, 2200, 1000), "table": (1450, 860, 1000, 640), "bros": (1100, 880, 900, 640), "jars": (2000, 900, 800, 560)}
def draw_tent8(c, t, u, p):
    rect(c, -2000, -1500, 7000, 4000, "#3a2a1a")
    path = skia.Path(); path.moveTo(300, 1000); path.lineTo(1500, 200); path.lineTo(2700, 1000); path.close()
    pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeRadial(skia.Point(1500, 700), 1300, [col("#f0dcb0"), col("#a88a58")])); c.drawPath(path, pg)
    for k in range(9): line(c, 1500, 200, 300 + k * 300, 1000, "#8a6a40", 3, 140)
    lin_grad(c, -400, 1000, 4000, 600, "#c8a870", "#8a6a40")
    if p.get("mummy"):
        rect(c, 1150, 900, 600, 60, "#9a8a70"); rect(c, 1150, 900, 600, 60, OL, stroke=3)
        rect(c, 1200, 960, 40, 120, "#7a6a50"); rect(c, 1660, 960, 40, 120, "#7a6a50")
        path = skia.Path(); path.moveTo(1180, 880); path.quadTo(1200, 840, 1260, 850); path.lineTo(1700, 860); path.quadTo(1740, 880, 1700, 900); path.lineTo(1200, 900); path.close(); _shade(c, path, "#e8dcc0", 1180, 1740)
        for k in range(14): line(c, 1220 + k * 34, 850, 1236 + k * 34, 900, "#b8a888", 2)
        for k, cc in enumerate(("#b8704a", "#c89a60", "#a86a40", "#d8b880")):
            jx = 1900 + k * 90; rect(c, jx - 28, 960, 56, 90, cc, r=14); rect(c, jx - 28, 960, 56, 90, OL, r=14, stroke=2); circle(c, jx, 950, 22, cc); circle(c, jx, 950, 22, OL, stroke=2)
        for k in range(2): c.drawCircle(1100 - k * 600 + 1300, 700 - (t * 25 % 200), 60, P("#d8d0c0", 50, blur=30))
    else:  # doctor's tent: mat, splints, pots
        rect(c, 1100, 1040, 700, 60, "#c8b070", r=10)
        for k in range(5): line(c, 2000 + k * 40, 1000, 2010 + k * 40, 1100, "#8a6a40", 6)
        for k in range(3): circle(c, 900 - k * 90, 1060, 34, ["#b8704a", "#9a5a30", "#c89a60"][k])
    radial(c, 1500, 700, 500, "#ffd080", 70)
    _people(c, p, t, u, 1110)
    kids(c, p, t, u, 1120)
    overlays(c, t, u, p)
    _flash(c, p, u)

NCAM = {"wide": (1500, 620, 2800, 1300), "boat": (1500, 800, 1300, 800), "hippo": (2400, 900, 1000, 640), "bros": (1350, 840, 900, 640)}
def palm(c, x, y, h=480):
    path = skia.Path(); path.moveTo(x - 10, y); path.quadTo(x - 30, y - h * 0.5, x + 10, y - h); path.lineTo(x + 26, y - h); path.quadTo(x - 6, y - h * 0.5, x + 14, y); path.close(); _shade(c, path, "#8a6a40", x - 20, x + 20)
    for k in range(8):
        a = math.radians(-160 + k * 22); path = skia.Path(); path.moveTo(x + 18, y - h)
        path.quadTo(x + 18 + math.cos(a) * 130, y - h + math.sin(a) * 90 - 40, x + 18 + math.cos(a) * 240, y - h + math.sin(a) * 60 + 60)
        c.drawPath(path, P("#3a6a2a", 255, 14)); c.drawPath(path, P("#5a8a3a", 200, 6))
def draw_nile(c, t, u, p):
    _desert_sky(c, warm=p.get("warm", 0.15))
    poly(c, [(-3000, 700), (6000, 700), (6000, 760), (-3000, 760)], "#c8a870")
    pyramid(c, 3000, 700, 380, 360, 0.85, scaff=False)
    for x in (-200, 200, 2600, 3500): palm(c, x, 760, 420)
    lin_grad(c, -3000, 760, 9000, 900, "#4a8aa0", "#1e4a5a")
    for k in range(24):
        yy = 780 + k ** 1.5 * 6; off = (t * 30 + k * 97) % 300
        for x in range(-1000, 5000, 300): line(c, x + off, yy, x + off + 60 + k * 4, yy, "#c8e8f0", 2, 70)
    for k in range(60): line(c, -600 + k * 22, 900, -610 + k * 22, 760 + (k % 5) * 12, "#6a8a3a", 4)  # papyrus reeds
    boats = p.get("boats", [dict(x=1300)])
    for b in boats:
        bx = anim_x(b, u); by = 880 + math.sin(t * 1.4) * 6
        path = skia.Path(); path.moveTo(bx - 400, by - 60); path.quadTo(bx, by + 60, bx + 400, by - 60); path.lineTo(bx + 340, by - 20); path.lineTo(bx - 340, by - 20); path.close(); _shade(c, path, "#8a5a30", bx - 400, bx + 400)
        for j in range(3): rect(c, bx - 200 + j * 140, by - 120, 120, 90, "#f0ead8"); rect(c, bx - 200 + j * 140, by - 120, 120, 90, OL, stroke=2)
        line(c, bx + 260, by - 30, bx + 260, by - 420, "#5a3a22", 6)
        path = skia.Path(); path.moveTo(bx + 120, by - 400); path.lineTo(bx + 380, by - 400); path.lineTo(bx + 360, by - 140); path.lineTo(bx + 150, by - 140); path.close(); c.drawPath(path, P("#f4ecd8", 230)); c.drawPath(path, P(OL, 255, 2))
    if p.get("hippo"):
        hx = 2400; hy = 930 + math.sin(t * 1.2) * 8
        c.save(); c.clipRect(skia.Rect.MakeLTRB(hx - 400, hy - 300, hx + 400, hy + 14))
        oval(c, hx, hy, 170, 60, "#6a5a5e"); oval(c, hx + 150, hy - 20, 80, 50, "#7a6a6e"); circle(c, hx + 120, hy - 70, 12, "#5a4a4e"); circle(c, hx + 170, hy - 70, 12, "#5a4a4e")
        circle(c, hx + 140, hy - 40, 6, "#ffffff"); circle(c, hx + 142, hy - 40, 3, "#000000"); c.restore()
        oval(c, hx + 210, hy - 6, 30, 10, "#4a3a3e")
        for k in range(3): oval(c, hx + 40 + k * 30, hy + 14, 220 - k * 30, 10 + k * 4, "#c8e8f0", 90 - k * 25, stroke=2)
    _people(c, p, t, u, 880)
    kids(c, p, t, u, 900)
    overlays(c, t, u, p)
    _flash(c, p, u)

UCAM = {"wide": (1400, 760, 1800, 1000), "leo": (1450, 860, 900, 640), "block": (1250, 800, 1100, 760)}
def draw_tunnel(c, t, u, p):
    rect(c, -3000, -2000, 9000, 5000, "#0a0806")
    # converging stone corridor
    lin_grad(c, 300, 300, 2400, 900, "#6a5a48", "#3a3028")
    for k in range(14):
        y = 320 + k * 60; line(c, 300, y, 2700, y + (k - 7) * 6, "#2a2018", 3, 200)
        for j in range(12): line(c, 300 + j * 200 + (k % 2) * 100, y, 300 + j * 200 + (k % 2) * 100, y + 60, "#2a2018", 2, 160)
    rect(c, 300, 1150, 2400, 300, "#4a3e32")
    bl = p.get("block")
    if bl is not None:
        k = clamp(bl if not isinstance(bl, (list, tuple)) else lerp(bl[0], bl[1], ease(u)))
        rect(c, 880, 300, 440, 850 * k, "#9a4a4a"); rect(c, 880, 300, 440, 850 * k, OL, stroke=4); line(c, 880, 300 + 850 * k, 1320, 300 + 850 * k, "#ffb080", 4, 200)
        rnd = random.Random(1)
        for _ in range(50): circle(c, rnd.uniform(890, 1310), rnd.uniform(310, 300 + 850 * k), 4, "#e8c8b0", 120)
    _people(c, p, t, u, 1180)
    kids(c, p, t, u, 1180)
    lamp = p.get("lamp", (1540, 1060))
    dark = p.get("dark", 0.0)
    if lamp:
        lx, ly = lamp
        mask = skia.Paint(AntiAlias=True)
        mask.setShader(skia.GradientShader.MakeRadial(skia.Point(lx, ly), 1000, [col("#000000", 0), col("#000000", int(60 + 150 * dark)), col("#000000", 235)], [0.0, 0.5, 1.0]))
        c.drawRect(skia.Rect.MakeLTRB(-3000, -2000, 6000, 3000), mask)
        radial(c, lx, ly, 260, "#ffb040", int(140 * (1 - dark)))
        if dark < 0.8:
            oval(c, lx, ly, 26, 10, "#8a5030"); oval(c, lx, ly, 26, 10, OL, stroke=2)
            fl = 1 + math.sin(t * 23) * 0.12
            path = skia.Path(); path.moveTo(lx + 16, ly - 6); path.quadTo(lx + 30, ly - 22, lx + 20, ly - 44 * fl); path.quadTo(lx + 6, ly - 22, lx + 16, ly - 6); path.close()
            c.drawPath(path, P("#ffd060")); c.drawCircle(lx + 18, ly - 18, 6, P("#ffffff", 200))
    else:
        rect(c, -3000, -2000, 9000, 5000, "#000000", 235)
    overlays(c, t, u, p)
    _flash(c, p, u)

PCAM = {"wide": (1500, 620, 2400, 1100), "doctor": (1800, 760, 800, 600), "bros": (1200, 860, 900, 640)}
def draw_plague(c, t, u, p):
    lin_grad(c, -4000, -2500, 12000, 3600, "#03060e", "#151c2e")
    rnd = random.Random(4)
    for k in range(8):  # timber houses
        x = -400 + k * 480; h = rnd.uniform(560, 760)
        rect(c, x, 1000 - h, 440, h, "#3a3430"); rect(c, x, 1000 - h, 440, h, OL, stroke=3)
        for j in range(4): line(c, x, 1000 - h + j * h / 4, x + 440, 1000 - h + j * h / 4, "#1e1812", 10)
        line(c, x, 1000 - h, x + 440, 1000, "#1e1812", 8)
        poly(c, [(x - 30, 1000 - h), (x + 220, 1000 - h - 200), (x + 470, 1000 - h)], "#2a2220")
        if rnd.random() < 0.5: rect(c, x + 180, 1000 - h + 100, 70, 80, "#ffc060", 200)
    lin_grad(c, -3000, 1000, 9000, 500, "#2a2a30", "#101014")
    # cart with sheets
    cx = 700
    rect(c, cx - 220, 960, 440, 60, "#4a3220"); circle(c, cx - 150, 1050, 50, "#3a2818", stroke=10); circle(c, cx + 150, 1050, 50, "#3a2818", stroke=10)
    for k in range(3): oval(c, cx - 140 + k * 140, 940, 90, 34, "#d8d4cc")
    _people(c, p, t, u, 1100)
    kids(c, p, t, u, 1110)
    rect(c, -6000, -6000, 16000, 16000, "#000018", 90)
    radial(c, 2200, 700, 300, "#ffb050", 60)
    fog(c, 0.25, t)
    overlays(c, t, u, p)
    _flash(c, p, u)

WORLDS8 = {"giza": (draw_giza, DCAM), "village8": (draw_village8, VCAM8), "tent8": (draw_tent8, TCAM8), "nile": (draw_nile, NCAM),
           "tunnel": (draw_tunnel, UCAM), "plague": (draw_plague, PCAM)}
