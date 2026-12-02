# Ancient Rome worlds, richer "painted illustration" style: light, soft shadows, textures, depth.
import math, random, skia
from gfx import *
from scenes import overlays, anim_x

FLOOR = 1000
SKIN = ["#e8b996", "#d6a07a", "#c08560", "#f0c8a4", "#a8704a"]
TUNIC = ["#c9b48a", "#a88a5a", "#8a6a4a", "#b05a3a", "#7a8a5a", "#d8ccb0", "#9a7aa0"]

def soft_shadow(c, x, y, w, h=18, a=90):
    p = P("#000000", a, blur=10); c.drawOval(skia.Rect.MakeLTRB(x - w, y - h, x + w, y + h), p)

def stone_wall(c, x, y, w, h, base="#c9b08a", seed=1, block=(90, 46), mortar="#8a7458"):
    lin_grad(c, x, y, w, h, mixc(base, "#ffffff", 0.08), mixc(base, "#000000", 0.18))
    rnd = random.Random(seed); bw, bh = block
    for r, yy in enumerate(range(int(y), int(y + h), bh)):
        off = (bw // 2) if r % 2 else 0
        for xx in range(int(x) - off, int(x + w), bw):
            sh = rnd.uniform(-0.08, 0.08)
            rect(c, max(xx, x) + 2, yy + 2, min(bw - 4, x + w - max(xx, x) - 2), bh - 4, mixc(base, "#000000" if sh < 0 else "#ffffff", abs(sh)), 255, r=3)
    for yy in range(int(y), int(y + h), bh): line(c, x, yy, x + w, yy, mortar, 2, 120)

def brick_wall(c, x, y, w, h, seed=2):
    stone_wall(c, x, y, w, h, "#b0603a", seed, (60, 26), "#7a3a22")

def plaster_wall(c, x, y, w, h, base="#d9b98a", seed=3):
    lin_grad(c, x, y, w, h, mixc(base, "#ffffff", 0.1), mixc(base, "#000000", 0.15))
    rnd = random.Random(seed)
    for _ in range(int(w * h / 9000)):
        oval(c, x + rnd.uniform(0, w), y + rnd.uniform(0, h), rnd.uniform(20, 70), rnd.uniform(10, 40), mixc(base, "#000000", 0.25), 50)
    for _ in range(int(w / 200)):
        xx = x + rnd.uniform(0, w); yy = y + rnd.uniform(0, h)
        rect(c, xx, yy, rnd.uniform(30, 80), rnd.uniform(20, 40), "#b04a2a", 70)  # exposed brick

def column(c, x, y, h, w=60, colr="#ece4d4"):
    lin_grad(c, x - w / 2, y - h, w, h, mixc(colr, "#ffffff", 0.2), mixc(colr, "#000000", 0.25), vertical=False)
    for k in range(1, 5): line(c, x - w / 2 + k * w / 5, y - h + 30, x - w / 2 + k * w / 5, y - 20, mixc(colr, "#000000", 0.2), 3)
    rect(c, x - w / 2 - 14, y - h - 24, w + 28, 26, colr, r=4); rect(c, x - w / 2 - 10, y - 20, w + 20, 20, colr)
    rect(c, x - w / 2, y - h, w, h, OUTLINE, 120, stroke=3)

def temple(c, x, y, w, h, n=6, colr="#efe8da"):
    soft_shadow(c, x + w / 2, y + 10, w * 0.55, 20, 80)
    rect(c, x - 20, y - 40, w + 40, 40, mixc(colr, "#000000", 0.12))
    for k in range(n): column(c, x + 30 + k * (w - 60) / (n - 1), y - 40, h, w / (n * 2.2), colr)
    poly(c, [(x - 40, y - 40 - h - 30), (x + w / 2, y - 40 - h - 30 - h * 0.35), (x + w + 40, y - 40 - h - 30)], colr)
    poly(c, [(x - 40, y - 40 - h - 30), (x + w / 2, y - 40 - h - 30 - h * 0.35), (x + w + 40, y - 40 - h - 30)], OUTLINE, 140, stroke=4)
    rect(c, x - 40, y - 40 - h - 30, w + 80, 30, mixc(colr, "#000000", 0.08))

def colosseum(c, cx, by, w, h, detail=True):
    soft_shadow(c, cx, by, w * 0.55, 30, 90)
    rect(c, cx - w / 2, by - h, w, h, "#d8c49a")
    lin_grad(c, cx - w / 2, by - h, w, h, "#e8d6ac", "#a8946a", vertical=False, a0=120, a1=200)
    tiers = 4
    for t in range(tiers):
        ty = by - h + t * h / tiers
        line(c, cx - w / 2, ty, cx + w / 2, ty, "#8a7450", 5)
        if t < 3 and detail:
            n = 14; aw = w / n
            for k in range(n):
                ax = cx - w / 2 + k * aw + aw * 0.18
                path = skia.Path(); ah = h / tiers * 0.72
                path.moveTo(ax, ty + h / tiers - 4); path.lineTo(ax, ty + h / tiers - ah * 0.6)
                path.quadTo(ax + aw * 0.32, ty + h / tiers - ah * 1.05, ax + aw * 0.64, ty + h / tiers - ah * 0.6); path.lineTo(ax + aw * 0.64, ty + h / tiers - 4); path.close()
                c.drawPath(path, P("#3a2a1a", 200))
    rect(c, cx - w / 2, by - h, w, h, OUTLINE, 120, stroke=4)

def roman(c, x, y, colr, s=1.0, t=0.0, face=1, kind="tunic", skin=None, hair="#3a2a1a", seed=0, expr=None, sit=False):
    """kind: tunic, toga, guard, gladiator, slave, woman, old"""
    rnd = random.Random(seed)
    skin = skin or SKIN[seed % len(SKIN)]
    s *= 1.2
    c.save(); c.translate(x, y); c.scale(s * face, s)
    soft_shadow(c, 0, 0, 60, 12, 70)
    bob = math.sin(t * 2 + seed) * 2
    legs_y = -150 if not sit else -60
    if not sit:
        for dx in (-14, 14):
            line(c, dx, -150, dx * 1.1, -14, OUTLINE, 26); line(c, dx, -150, dx * 1.1, -14, skin, 18)
            rect(c, dx * 1.1 - 16, -20, 34, 18, "#5a3a22", r=6)  # sandals
    else:
        line(c, -10, -60, 50, -24, OUTLINE, 26); line(c, -10, -60, 50, -24, skin, 18)
    # body
    path = skia.Path(); top = legs_y - 125 + bob
    path.moveTo(-48, legs_y + (30 if kind in ("woman", "toga") else 8)); path.lineTo(-44, top + 20); path.quadTo(0, top - 10, 44, top + 20); path.lineTo(48, legs_y + (30 if kind in ("woman", "toga") else 8)); path.close()
    body_col = {"toga": "#f2ede0", "guard": "#a8322a", "gladiator": "#c9a06a", "slave": "#9a8a6a", "woman": colr}.get(kind, colr)
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(-48, 0), skia.Point(48, 0)], [col(mixc(body_col, "#ffffff", 0.12)), col(mixc(body_col, "#000000", 0.22))]))
    c.drawPath(path, p); c.drawPath(path, P(OUTLINE, 255, 5))
    if kind == "toga":
        path = skia.Path(); path.moveTo(-40, top + 20); path.quadTo(10, legs_y - 40, 44, legs_y + 20)
        c.drawPath(path, P("#d8cfbc", 255, 14)); c.drawPath(path, P("#8a2a2a", 255, 4))
    if kind == "guard":
        rect(c, -40, top + 30, 80, 60, "#b8b0a0", r=8); rect(c, -40, top + 30, 80, 60, OUTLINE, r=8, stroke=4)
        for k in range(3): line(c, -40, top + 45 + k * 15, 40, top + 45 + k * 15, "#7a7268", 3)
    if kind == "gladiator":
        rect(c, -50, legs_y - 30, 100, 40, "#6a4a2a", r=6)
        rect(c, 30, top + 20, 60, 110, "#a8322a", r=14); rect(c, 30, top + 20, 60, 110, OUTLINE, r=14, stroke=4)  # shield
    if kind == "slave":
        rect(c, -30, top + 40, 60, 50, "#e8e0cc"); rect(c, -30, top + 40, 60, 50, OUTLINE, stroke=3)
        for k in range(3): line(c, -20, top + 55 + k * 12, 20, top + 55 + k * 12, "#5a5048", 3)
        line(c, -30, top + 40, 0, top + 10, "#5a5048", 2); line(c, 30, top + 40, 0, top + 10, "#5a5048", 2)
    # arms
    for dx, ang in ((-46, 10), (46, -10)):
        line(c, dx, top + 30, dx + ang * 2, top + 110, OUTLINE, 22); line(c, dx, top + 30, dx + ang * 2, top + 110, skin, 15)
    # head
    hy = top - 40
    circle(c, 0, hy, 44, OUTLINE);
    hp = skia.Paint(AntiAlias=True); hp.setShader(skia.GradientShader.MakeRadial(skia.Point(-12, hy - 14), 60, [col(mixc(skin, "#ffffff", 0.15)), col(mixc(skin, "#000000", 0.15))]))
    c.drawCircle(0, hy, 40, hp)
    if kind in ("guard", "gladiator"):
        path = skia.Path(); path.moveTo(-46, hy + 6); path.quadTo(-46, hy - 60, 0, hy - 58); path.quadTo(46, hy - 60, 46, hy + 6); path.close()
        c.drawPath(path, P("#c9a84a" if kind == "guard" else "#9aa0a8")); c.drawPath(path, P(OUTLINE, 255, 5))
        if kind == "guard": rect(c, -8, hy - 80, 16, 30, "#a8322a", r=6)
        if kind == "gladiator": rect(c, -30, hy - 6, 60, 30, "#7a8088", r=6)
    else:
        hc = "#b8b4ac" if kind == "old" else hair
        path = skia.Path(); path.moveTo(-44, hy); path.quadTo(-40, hy - 50, 0, hy - 46); path.quadTo(40, hy - 50, 44, hy); path.quadTo(20, hy - 26, -44, hy); path.close()
        c.drawPath(path, P(hc)); c.drawPath(path, P(OUTLINE, 255, 4))
        if kind == "woman":
            circle(c, -30, hy - 30, 22, hc); oval(c, 0, hy - 44, 36, 16, hc)
    circle(c, 12, hy - 2, 4.5, OUTLINE); circle(c, 28, hy - 2, 4.5, OUTLINE)
    if expr == "shout": oval(c, 22, hy + 20, 8, 10, "#5a1f22")
    else: line(c, 14, hy + 20, 30, hy + 20, OUTLINE, 3)
    if kind == "old" or seed % 3 == 0: line(c, 6, hy + 30, 34, hy + 30, mixc(hair, "#000000", 0.1), 6)
    c.restore()

def crowd_row(c, x0, x1, y, t, s=0.8, seed=1, kinds=("tunic", "tunic", "toga", "woman"), step=260):
    rnd = random.Random(seed)
    x = x0
    k = 0
    while x < x1:
        roman(c, x + rnd.uniform(-20, 20), y + rnd.uniform(-6, 6), rnd.choice(TUNIC), s * rnd.uniform(0.85, 1.05), t + k, rnd.choice((-1, 1)),
              rnd.choice(kinds), seed=seed * 100 + k)
        x += step * rnd.uniform(0.8, 1.2); k += 1

def sky(c, warm=0.0, night=False):
    if night:
        lin_grad(c, -4000, -2000, 12000, 3200, "#0a1020", "#2a2a40")
        rnd = random.Random(9)
        for _ in range(120): circle(c, rnd.uniform(-1500, 5000), rnd.uniform(-1200, 400), rnd.uniform(1, 3), "#ffffff", 200)
        circle(c, 3200, -200, 80, "#f4efd8"); radial(c, 3200, -200, 400, "#f4efd8", 60)
    else:
        lin_grad(c, -4000, -2000, 12000, 3200, mixc("#6aa8dc", "#e8905a", warm), mixc("#f4e2c0", "#f8c890", warm))
        radial(c, 2600, -300, 1400, "#fff4d0", 140)

def warm_light(c, a=40):
    rect(c, -6000, -6000, 16000, 16000, "#ffb060", a)

# ------------------------------------------------------------------ tent (rescue camp) + flash
TCAM = {"wide": (800, 700, 1400, 900), "close": (800, 800, 700, 500)}
def draw_tent(c, t, u, p):
    lin_grad(c, -3000, -2000, 8000, 3200, "#2a3a2a", "#4a5a3a")
    poly(c, [(200, 1000), (800, 300), (1400, 1000)], "#5a6a3a"); poly(c, [(200, 1000), (800, 300), (1400, 1000)], OUTLINE, stroke=8)
    rect(c, -3000, 1000, 8000, 1000, "#3a3428")
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", 1000), t, ch.get("pose", "sit"), ch.get("face", 1), ch.get("expr", "neutral"), ch.get("look", (1, 0)), 1.0, rot=ch.get("rot", 0))
    if p.get("coin"):
        circle(c, 900, 760, 34, "#b0803a"); circle(c, 900, 760, 34, OUTLINE, stroke=5); circle(c, 900, 760, 18, "#8a5a2a")
        radial(c, 900, 760, 120, "#ffd77a", 120)
    shake = p.get("quake", 0)
    fl = p.get("flash", 0)
    if isinstance(fl, (list, tuple)): fl = lerp(fl[0], fl[1], ease(u))
    if fl: rect(c, -6000, -6000, 16000, 16000, "#ffffff", int(255 * fl))
    darkness(c, 0, 0, p.get("dark", 0.55), [("glow", 800, 700, 700, 0.6)])

# ------------------------------------------------------------------ Roman street
RSCAM = {"wide": (1600, 560, 2800, 1300), "street": (1400, 760, 1400, 900), "shops": (2300, 760, 1200, 800), "window": (1000, 300, 900, 700),
         "garum": (2600, 820, 700, 500), "bread": (2100, 820, 700, 500), "kids": (1300, 780, 800, 700), "follow": (1700, 760, 1100, 800)}

def insula(c, x, w, floors, seed, t):
    rnd = random.Random(seed)
    fh = 150; top = FLOOR - floors * fh
    plaster_wall(c, x, top, w, floors * fh, rnd.choice(["#d9b98a", "#c99a6a", "#e0c8a0", "#b98a5a"]), seed)
    rect(c, x - 20, top - 30, w + 40, 34, "#9a4a2a"); poly(c, [(x - 30, top - 26), (x + w / 2, top - 90), (x + w + 30, top - 26)], "#b0583a")
    for f in range(1, floors):
        fy = top + (f - 1) * fh
        for k in range(int(w // 140)):
            wx = x + 40 + k * 140
            rect(c, wx, fy + 40, 70, 80, "#3a2a1a"); rect(c, wx - 6, fy + 36, 82, 10, "#8a6a4a")
            if rnd.random() < 0.4: rect(c, wx - 10, fy + 110, 90, 14, "#6a4a2a")  # balcony
        if rnd.random() < 0.6:
            yl = fy + 30
            line(c, x + 20, yl, x + w - 20, yl + 20, "#5a4a3a", 3)
            for k in range(4):
                lx = x + 60 + k * (w - 120) / 4; sw = math.sin(t * 2 + k + seed) * 4
                rect(c, lx + sw, yl + 8 + k * 5, 40, 50, rnd.choice(["#e8e0cc", "#b05a3a", "#7a8aa0"]), 230)
    # ground-floor shop (taberna)
    rect(c, x + 30, FLOOR - 140, w - 60, 140, "#2a1e14")
    rect(c, x + 20, FLOOR - 150, w - 40, 14, "#7a5a3a")
    rect(c, x + 40, FLOOR - 60, w - 80, 60, "#8a6a4a"); rect(c, x + 40, FLOOR - 60, w - 80, 60, OUTLINE, stroke=4)

def amphora(c, x, y, s=1.0, colr="#b0603a"):
    c.save(); c.translate(x, y); c.scale(s, s)
    path = skia.Path(); path.moveTo(-10, -120); path.lineTo(10, -120); path.quadTo(40, -90, 34, -40); path.quadTo(20, 0, 0, 10); path.quadTo(-20, 0, -34, -40); path.quadTo(-40, -90, -10, -120); path.close()
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(-34, 0), skia.Point(34, 0)], [col(mixc(colr, "#ffffff", 0.2)), col(mixc(colr, "#000000", 0.3))]))
    c.drawPath(path, p); c.drawPath(path, P(OUTLINE, 255, 4))
    line(c, -10, -110, -26, -80, colr, 6); line(c, 10, -110, 26, -80, colr, 6)
    c.restore()

def draw_rstreet(c, t, u, p):
    night = p.get("night", False)
    sky(c, 0.3 if not night else 0, night)
    # distant hill with temples + colosseum (atmospheric perspective)
    c.save(); c.translate(0, -60)
    poly(c, [(-2000, 520), (800, 300), (2200, 380), (5000, 520)], "#a8a090")
    temple(c, 600, 330, 380, 110, 6, "#f2ece0"); temple(c, 1100, 360, 280, 90, 5, "#ebe4d6")
    if p.get("colosseum", True): colosseum(c, 2700, 520, 700, 300)
    rect(c, -4000, -4000, 12000, 12000, "#c8d8e8", 60)
    c.restore()
    for i, (x, w, f) in enumerate(((-600, 520, 5), (-40, 480, 6), (480, 520, 5), (1040, 460, 6), (1540, 520, 5), (2100, 500, 6), (2640, 520, 5), (3200, 480, 6))):
        insula(c, x, w, f, i + 3, t)
    # street
    lin_grad(c, -3000, FLOOR, 9000, 900, "#8a8070", "#5a5244")
    rnd = random.Random(1)
    for y in range(FLOOR + 10, FLOOR + 600, 42):
        for x in range(-1500, 4500, 70):
            oval(c, x + rnd.uniform(-10, 10) + (35 if (y // 42) % 2 else 0), y, 30, 16, mixc("#8a8070", "#000000", rnd.uniform(0, 0.25)), 255)
    line(c, -3000, FLOOR + 120, 6000, FLOOR + 120, "#4a4234", 10); line(c, -3000, FLOOR + 220, 6000, FLOOR + 220, "#4a4234", 10)
    if p.get("goods", True):
        for k in range(6): amphora(c, 2450 + k * 45, FLOOR - 60, 0.6, ["#b0603a", "#a05028", "#8a4a2a"][k % 3])
        for k in range(8): oval(c, 1960 + k * 40, FLOOR - 70, 20, 12, "#c89a5a")
    if p.get("crowd", True):
        crowd_row(c, -400, 3600, FLOOR + 5, t, 0.8, 3)
    if p.get("goat"):
        gx = lerp(1200, 1700, u)
        oval(c, gx, FLOOR - 70, 70, 40, "#e8e0cc"); circle(c, gx + 70, FLOOR - 100, 28, "#e8e0cc"); line(c, gx - 40, FLOOR - 40, gx - 40, FLOOR, OUTLINE, 6); line(c, gx + 40, FLOOR - 40, gx + 40, FLOOR, OUTLINE, 6)
    if p.get("bucket"):
        k = clamp(u * 1.5)
        roman(c, 1150, 400, "#9a7aa0", 0.6, t, 1, "woman", seed=7)
        for j in range(8): circle(c, 1180 + j * 6, lerp(380, 980, k) + j * 14, 10, "#8a7a4a", 200)
    if p.get("follower"):
        roman(c, anim_x(p["follower"], u), FLOOR + 30, "#6a5a40", 0.9, t, -1, "tunic", seed=13)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        soft_shadow(c, x, ch.get("y", FLOOR + 90), 60, 12, 70)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR + 90), t + ch.get("toff", 0), ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "neutral"),
                 ch.get("look", (1, 0)), ch.get("scale", 1.0), carry=ch.get("carry"))
    overlays(c, t, u, p)
    if night:
        darkness(c, 0, 0, 0.6, [("glow", 2300, 700, 500, 0.8)])
    else:
        warm_light(c, 26)

# ------------------------------------------------------------------ panorama view
VCAM = {"wide": (1800, 500, 2800, 1200), "colosseum": (2700, 520, 1300, 800), "temples": (900, 380, 1200, 700)}
def draw_rview(c, t, u, p):
    sky(c, 0.25)
    poly(c, [(-2000, 700), (600, 340), (1500, 380), (2300, 520), (5000, 700), (5000, 2000), (-2000, 2000)], "#9a9a7a")
    temple(c, 500, 380, 500, 140, 7); temple(c, 1150, 410, 360, 110, 6)
    colosseum(c, 2700, 700, 1000, 420)
    rnd = random.Random(4)
    for k in range(140):
        x = rnd.uniform(-1500, 4800); y = rnd.uniform(720, 1300)
        rect(c, x, y, rnd.uniform(60, 140), rnd.uniform(40, 80), rnd.choice(["#c99a6a", "#b0603a", "#d9b98a", "#a85a3a"]))
        poly(c, [(x - 6, y), (x + 50, y - 30), (x + 140, y)], "#a0482a")
    for k in range(6):
        ph = (t * 0.05 + k / 6) % 1; circle(c, rnd.uniform(0, 3000), 700 - ph * 400, 40 + ph * 80, "#d8d0c4", int(80 * (1 - ph)))
    rect(c, -6000, 600, 16000, 1400, "#d8e4f0", 40)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", 1250), t, ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "shock"), ch.get("look", (1, -1)), ch.get("scale", 1.2))
    overlays(c, t, u, p)
    warm_light(c, 24)

# ------------------------------------------------------------------ slave market
SMCAM = {"wide": (1500, 650, 2200, 1100), "platform": (1500, 620, 1200, 800), "signs": (1500, 560, 700, 520), "feet": (1500, 860, 700, 400), "kids": (600, 760, 900, 760)}
def draw_slavemkt(c, t, u, p):
    sky(c, 0.35)
    plaster_wall(c, -1000, 200, 5000, 820, "#d9b98a", 9)
    for x in (300, 900, 2100, 2700): column(c, x, FLOOR, 700, 70)
    lin_grad(c, -3000, FLOOR, 9000, 900, "#8a8070", "#5a5244")
    rect(c, 950, 820, 1100, 60, "#7a5a3a"); rect(c, 950, 820, 1100, 60, OUTLINE, stroke=5)
    for x in (980, 2000): rect(c, x, 880, 30, 120, "#5a3a22")
    for k in range(5):
        x = 1060 + k * 200
        roman(c, x, 820, "#9a8a6a", 0.85, t, 1, "slave", seed=40 + k)
        oval(c, x - 15, 812, 22, 10, "#ffffff", 230); oval(c, x + 18, 812, 22, 10, "#ffffff", 230)
    roman(c, 2150, 880, "#f2ede0", 1.0, t, -1, "toga", seed=51, expr="shout")
    crowd_row(c, 200, 2900, FLOOR + 110, t, 0.8, 7, kinds=("tunic", "toga", "tunic"), step=230)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR + 60), t, ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "shock"), ch.get("look", (1, -1)), 0.9)
    overlays(c, t, u, p)
    warm_light(c, 30)

# ------------------------------------------------------------------ bridge at night
BCAM = {"wide": (1500, 650, 2200, 1100), "sleep": (1300, 880, 1000, 560)}
def draw_bridge(c, t, u, p):
    sky(c, 0, True)
    rect(c, -3000, 900, 9000, 1200, "#1a2a3a")
    for k in range(8): line(c, -500 + k * 500 + (t * 30) % 100, 960 + k % 3 * 40, -350 + k * 500, 960 + k % 3 * 40, "#3a5a7a", 5)
    stone_wall(c, 200, 300, 2600, 140, "#a89a7a", 11, (100, 46))
    for k in range(3):
        ax = 300 + k * 860
        path = skia.Path(); path.moveTo(ax, 900); path.lineTo(ax, 560); path.quadTo(ax + 330, 300, ax + 660, 560); path.lineTo(ax + 660, 900); path.close()
        c.drawPath(path, P("#0c1018"))
    for k in range(4): stone_wall(c, 140 + k * 860, 440, 160, 460, "#a89a7a", 20 + k, (80, 46))
    rect(c, 300, 900, 2400, 100, "#4a4234")
    for k in range(9): roman(c, 420 + k * 260, 960, "#6a5a40", 0.7, t, 1, "tunic", seed=60 + k, sit=True)
    for x in (900, 2000):
        for j in range(4):
            fl = 30 + 12 * math.sin(t * 9 + j); poly(c, [(x - 30 + j * 20, 960), (x - 20 + j * 20, 960 - fl), (x - 10 + j * 20, 960)], "#ffb33a")
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", 990), t, ch.get("pose", "sit"), ch.get("face", 1), ch.get("expr", "sad"), ch.get("look", (1, 0)), 0.85)
    overlays(c, t, u, p)
    darkness(c, 0, 0, 0.5, [("glow", 900, 920, 500, 0.9), ("glow", 2000, 920, 500, 0.9)])

# ------------------------------------------------------------------ public latrine
LCAM = {"wide": (1400, 720, 1900, 900), "bench": (1400, 800, 1200, 600), "sponge": (1900, 900, 500, 400), "leo": (500, 760, 800, 700)}
def draw_latrine(c, t, u, p):
    plaster_wall(c, -1000, 200, 4000, 820, "#e0c8a0", 12)
    rect(c, -1000, 380, 4000, 60, "#b06a4a")
    for k in range(8): rect(c, 200 + k * 360, 450, 200, 150, "#6a8aa0", 160, r=8)
    lin_grad(c, -3000, FLOOR, 9000, 900, "#a89a80", "#7a6e5a")
    rect(c, 300, 780, 2300, 70, "#d8ccb0"); rect(c, 300, 780, 2300, 70, OUTLINE, stroke=5)
    rect(c, 300, 850, 2300, 150, "#b8ac90")
    for k in range(10): oval(c, 400 + k * 220, 790, 50, 14, "#2a2018")
    rect(c, 300, 960, 2300, 30, "#4a8ab0")
    for k in range(int(10 * p.get("people", 1.0))):
        roman(c, 420 + k * 220, 780, TUNIC[k % len(TUNIC)], 0.8, t, -1 if k % 2 else 1, "toga" if k % 3 == 0 else "tunic", seed=70 + k, sit=True, expr="shout" if k % 4 == 1 else None)
    sx = 1950; line(c, sx, 960, sx + 90, 740, "#8a6a4a", 12); oval(c, sx + 100, 720, 40, 32, "#d8b86a"); oval(c, sx + 100, 720, 40, 32, OUTLINE, stroke=4)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR), t, ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "shock"), ch.get("look", (1, 0)), 0.95)
    overlays(c, t, u, p)
    warm_light(c, 24)

# ------------------------------------------------------------------ aqueduct
ACAM = {"wide": (1600, 500, 2800, 1200), "arches": (1300, 520, 1400, 900)}
def draw_aqueduct(c, t, u, p):
    sky(c, 0.15)
    poly(c, [(-2000, 900), (1000, 700), (2600, 760), (6000, 900), (6000, 2000), (-2000, 2000)], "#8a9a6a")
    for row, (y0, h, n, w) in enumerate(((900, 360, 9, 300), (540, 180, 18, 150))):
        for k in range(n):
            ax = -200 + k * w
            stone_wall(c, ax, y0 - h, w, h, "#c8b08a", 30 + k + row * 20, (60, 30))
            path = skia.Path(); path.moveTo(ax + w * 0.15, y0); path.lineTo(ax + w * 0.15, y0 - h * 0.55); path.quadTo(ax + w / 2, y0 - h * 0.95, ax + w * 0.85, y0 - h * 0.55); path.lineTo(ax + w * 0.85, y0); path.close()
            c.drawPath(path, P("#9ab8d8" if row else "#8aa8c8"))
    rect(c, -200, 300, 2900, 60, "#b8a07a"); rect(c, -200, 300, 2900, 20, "#4a8ab0")
    k = (t * 0.6) % 1
    for j in range(10): oval(c, -200 + ((k + j / 10) % 1) * 2900, 306, 40, 6, "#bfe8ff", 200)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", 1100), t, ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "shock"), ch.get("look", (0, -1)), 0.9)
    overlays(c, t, u, p)
    warm_light(c, 20)

# ------------------------------------------------------------------ baths
THCAM = {"wide": (1500, 620, 2200, 1100), "pool": (1500, 820, 1200, 600), "toga": (2100, 760, 900, 760), "strigil": (900, 760, 800, 700)}
def draw_baths(c, t, u, p):
    rect(c, -3000, -3000, 9000, 9000, "#3a3a44")
    stone_wall(c, -500, 100, 4000, 900, "#d8ccb0", 40, (140, 70))
    for x in (100, 700, 1300, 1900, 2500, 3100): column(c, x, FLOOR, 820, 90, "#f0e8d8")
    path = skia.Path(); path.moveTo(-500, 100); path.quadTo(1500, -300, 3500, 100); path.close(); c.drawPath(path, P("#c8bca0"))
    lin_grad(c, -3000, FLOOR, 9000, 900, "#c8b896", "#9a8a6a")
    rnd = random.Random(2)
    for x in range(-200, 3200, 80):
        for y in range(FLOOR + 10, FLOOR + 400, 80):
            rect(c, x + 4, y + 4, 72, 72, rnd.choice(["#c8b896", "#b8a07a", "#8a6a4a", "#d8c8a8"]))
    rect(c, 700, 860, 1600, 160, "#4aa8c8", 230); rect(c, 700, 860, 1600, 20, "#8ad8f0")
    for k in range(14):
        ph = (t * 0.25 + k / 14) % 1; circle(c, 800 + k * 110 + math.sin(t + k) * 30, 860 - ph * 500, 50 + ph * 90, "#ffffff", int(70 * (1 - ph)))
    for k in range(6): roman(c, 820 + k * 250, 960, "#e8d8c0", 0.8, t, 1 if k % 2 else -1, "tunic", seed=80 + k)
    if p.get("toga"): roman(c, p["toga"], FLOOR, "#f2ede0", 1.0, t, -1, "toga", seed=99, expr="shout" if p.get("talk") else None)
    if p.get("strigil"):
        roman(c, 800, FLOOR, "#d8ccb0", 1.0, t, 1, "tunic", seed=88)
        c.save(); c.translate(850, 760 + math.sin(t * 4) * 30); c.rotate(-30)
        path = skia.Path(); path.moveTo(0, 0); path.quadTo(60, -10, 90, 30); c.drawPath(path, P("#c9a84a", 255, 10)); c.restore()
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR), t, ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "happy"), ch.get("look", (1, 0)), 0.95)
    overlays(c, t, u, p)
    warm_light(c, 34)

# ------------------------------------------------------------------ ludus (gladiator school)
GCAM = {"wide": (1500, 620, 2400, 1100), "gate": (300, 640, 1000, 900), "train": (1500, 760, 1200, 760), "palus": (1100, 760, 800, 700),
        "cell": (2700, 760, 900, 700), "kitchen": (2700, 760, 900, 700), "marcus": (1800, 820, 800, 600), "night": (1500, 700, 2000, 1000)}
def draw_ludus(c, t, u, p):
    night = p.get("night", False)
    sky(c, 0.4 if not night else 0, night)
    stone_wall(c, -1000, 150, 5000, 850, "#b8a07a", 50, (110, 55))
    for k in range(10): rect(c, -600 + k * 400, 380, 120, 160, "#2a1e14"); rect(c, -600 + k * 400, 380, 120, 160, OUTLINE, stroke=5)
    for k in range(5): line(c, -600 + k * 24, 380, -600 + k * 24, 540, "#4a4a4a", 6)
    # gate
    rect(c, 80, 420, 400, 580, "#2a2420")
    for k in range(9): line(c, 100 + k * 45, 420, 100 + k * 45, 1000, "#6a6a6a", 10)
    lin_grad(c, -3000, FLOOR, 9000, 900, "#e0c890", "#b8a06a")
    rnd = random.Random(3)
    for _ in range(80): oval(c, rnd.uniform(-500, 3500), rnd.uniform(FLOOR + 10, FLOOR + 400), rnd.uniform(10, 30), 4, "#c8b07a")
    rect(c, 1050, 700, 40, 300, "#6a4a2a")  # palus
    if p.get("train", True) and not night:
        for k in range(6):
            x = 1300 + k * 220 + math.sin(t * 3 + k) * 20
            roman(c, x, FLOOR + 20, "#c9a06a", 0.85, t * 2, 1 if k % 2 else -1, "gladiator", seed=110 + k)
        roman(c, 2600, FLOOR + 10, "#5a3a22", 1.0, t, -1, "tunic", seed=120, expr="shout")
        whip = math.sin(t * 6)
        path = skia.Path(); path.moveTo(2560, 830); path.quadTo(2400, 800 + whip * 60, 2300, 900 + whip * 40); c.drawPath(path, P("#3a2a1a", 255, 6))
    if p.get("kitchen"):
        rect(c, 2500, 760, 400, 240, "#5a4a3a");
        for k in range(3): circle(c, 2560 + k * 130, 740, 50, "#3a3a3a")
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1; circle(c, 2560 + k * 130, 680 - ph * 200, 30 + ph * 40, "#d8d0c4", int(150 * (1 - ph)))
    if p.get("marcus"):
        roman(c, p["marcus"], FLOOR + 20, "#8a6a4a", 1.05, t, -1, "tunic", seed=130, skin="#b07a50", sit=p.get("sit", True))
        for k in range(4): line(c, p["marcus"] - 30 + k * 12, FLOOR - 120 + k * 10, p["marcus"] + 10 + k * 12, FLOOR - 100 + k * 10, "#8a3a2a", 3)
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        soft_shadow(c, x, ch.get("y", FLOOR + 30), 60, 12, 70)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR + 30), t + ch.get("toff", 0), ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "neutral"),
                 ch.get("look", (1, 0)), ch.get("scale", 0.95), carry=ch.get("carry"))
        if ch.get("sword"):
            x2 = x + 70 * ch.get("face", 1); line(c, x2, FLOOR - 140, x2 + 60 * ch.get("face", 1), FLOOR - 300, "#8a6a4a", 16)
    overlays(c, t, u, p)
    if night: darkness(c, 0, 0, 0.62, [("glow", 1800, 820, 600, 0.85)] + p.get("lights", []))
    else: warm_light(c, 32)

# ------------------------------------------------------------------ Colosseum interior
CCAM5 = {"wide": (1500, 520, 3000, 1300), "arena": (1500, 860, 1600, 800), "stands": (1500, 300, 2400, 900), "top": (2600, 120, 900, 700),
         "trap": (1350, 900, 700, 460), "lion": (2100, 860, 1000, 640), "leo": (1250, 820, 700, 600), "sails": (1500, 0, 2600, 900)}
def draw_arena(c, t, u, p):
    sky(c, 0.2)
    # stands (tiers) with crowd dots
    for tier in range(5):
        y0 = -300 + tier * 200
        stone_wall(c, -1500, y0, 6000, 200, mixc("#d8c49a", "#000000", tier * 0.05), 60 + tier, (160, 50))
        rnd = random.Random(tier)
        for k in range(160):
            x = -1400 + k * 38 + rnd.uniform(-8, 8)
            circle(c, x, y0 + 60 + rnd.uniform(-6, 6) + (math.sin(t * 8 + k) * 4 if p.get("roar") else 0), 14, rnd.choice(SKIN))
            rect(c, x - 14, y0 + 74, 28, 40, rnd.choice(TUNIC + ["#f2ede0"] * 3))
    # velarium sails
    for k in range(12):
        x = -1400 + k * 520
        poly(c, [(x, -700), (x + 500, -700), (x + 420, -380), (x + 80, -380)], "#e8d8b0", 210); line(c, x + 250, -700, x + 250, -380, "#8a6a4a", 3)
    # emperor box
    rect(c, 1350, 520, 300, 120, "#a8322a"); rect(c, 1350, 520, 300, 120, OUTLINE, stroke=5)
    # arena wall + sand
    rect(c, -3000, 700, 9000, 100, "#c8b896"); line(c, -3000, 700, 6000, 700, OUTLINE, 6)
    lin_grad(c, -3000, 800, 9000, 1000, "#e8d090", "#c8a860")
    rnd = random.Random(7)
    for _ in range(120): oval(c, rnd.uniform(-500, 3500), rnd.uniform(810, 1300), rnd.uniform(10, 30), 4, "#d8b870")
    # trapdoors
    for tx in (900, 1350, 2400):
        open_ = p.get("trap_open") == tx
        rect(c, tx - 70, 880, 140, 60, "#0a0806" if open_ else "#8a6a4a"); rect(c, tx - 70, 880, 140, 60, OUTLINE, stroke=4)
        if open_ and p.get("glow_trap"): c.drawCircle(tx, 910, 90 + 8 * math.sin(t * 8), P("#ffd400", 230, 8))
    # gate
    rect(c, 2900, 620, 260, 280, "#1a1410" if p.get("gate_open") else "#5a4a3a"); rect(c, 2900, 620, 260, 280, OUTLINE, stroke=6)
    if p.get("recruits"):
        for k in range(4): roman(c, 1000 + k * 170, 960, "#c9a06a", 0.8, t, 1, "gladiator", seed=140 + k)
    if p.get("lion"):
        L_ = p["lion"]; lx = anim_x(L_, u); ly = L_.get("y", 1000); jump = L_.get("jump", 0)
        if jump: ly -= math.sin(clamp(u) * math.pi) * 260
        draw_lion(c, lx, ly, t, L_.get("face", -1), L_.get("scale", 1.0))
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        y = ch.get("y", 990); y1 = ch.get("y1", y); yy = lerp(y, y1, ease(u))
        soft_shadow(c, x, yy, 60, 12, 70)
        draw_kid(c, ch["who"], x, yy, t + ch.get("toff", 0), ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "neutral"),
                 ch.get("look", (1, 0)), ch.get("scale", 0.95))
        if ch.get("shield"):
            fx = x + 50 * ch.get("face", 1)
            rect(c, fx - 30, yy - 260, 70, 150, "#a8322a", r=14); rect(c, fx - 30, yy - 260, 70, 150, OUTLINE, r=14, stroke=5)
    overlays(c, t, u, p)
    warm_light(c, 30)

def draw_lion(c, x, y, t, face=-1, s=1.0):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    soft_shadow(c, 0, 0, 200, 22, 90)
    for i, lx in enumerate((-120, -60, 70, 130)):
        sw = math.sin(t * 8 + i * 1.6) * 12
        line(c, lx, -120, lx + sw, -10, OUTLINE, 40); line(c, lx, -120, lx + sw, -10, "#c8904a", 30)
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -230), skia.Point(0, -80)], [col("#e0a860"), col("#a8703a")]))
    c.drawOval(skia.Rect.MakeLTRB(-180, -230, 170, -90), p); c.drawOval(skia.Rect.MakeLTRB(-180, -230, 170, -90), P(OUTLINE, 255, 6))
    path = skia.Path(); path.moveTo(-170, -170); path.quadTo(-260, -200, -250, -120); c.drawPath(path, P("#c8904a", 255, 14)); circle(c, -252, -118, 18, "#6a3a1a")
    # mane + head
    for k in range(14):
        a = k / 14 * math.tau
        circle(c, 190 + math.cos(a) * 80, -220 + math.sin(a) * 80, 46, "#7a4a22")
    circle(c, 190, -220, 82, "#7a4a22")
    oval(c, 215, -210, 62, 58, "#d8a060"); oval(c, 215, -210, 62, 58, OUTLINE, stroke=5)
    oval(c, 255, -180, 30, 22, "#e8c090")
    circle(c, 265, -195, 10, "#3a2a1a")
    for ex in (205, 240):
        oval(c, ex, -232, 10, 8, "#ffd23a"); oval(c, ex + 2, -232, 3, 7, OUTLINE)
    line(c, 195, -250, 222, -242, OUTLINE, 6)
    oval(c, 250, -160, 22, 12, "#5a1f22")
    for k in range(2): poly(c, [(240 + k * 18, -168), (246 + k * 18, -150), (252 + k * 18, -168)], "#ffffff")
    c.restore()

# ------------------------------------------------------------------ hypogeum (under the arena)
HCAM = {"wide": (1500, 620, 2200, 1100), "cart": (2400, 780, 900, 700), "tunnel": (1100, 700, 1100, 900)}
def draw_hypo(c, t, u, p):
    rect(c, -3000, -3000, 9000, 9000, "#14100c")
    stone_wall(c, -800, 100, 4500, 900, "#7a6a54", 70, (120, 60))
    for k in range(7):
        ax = -400 + k * 560
        path = skia.Path(); path.moveTo(ax, 1000); path.lineTo(ax, 420); path.quadTo(ax + 200, 220, ax + 400, 420); path.lineTo(ax + 400, 1000); path.close()
        c.drawPath(path, P("#0a0806"))
        for j in range(6): line(c, ax + 40 + j * 60, 420, ax + 40 + j * 60, 1000, "#4a4a4a", 8)
    rect(c, -3000, FLOOR, 9000, 900, "#3a3024")
    for k in range(3):
        x = 300 + k * 900
        for j in range(4):
            fl = 40 + 14 * math.sin(t * 9 + j + k); poly(c, [(x - 30 + j * 20, 300), (x - 20 + j * 20, 300 - fl), (x - 10 + j * 20, 300)], "#ffb33a")
    if p.get("cart"):
        cx = anim_x(p["cart"], u)
        rect(c, cx - 170, 760, 340, 180, "#6a4a2a"); rect(c, cx - 170, 760, 340, 180, OUTLINE, stroke=6)
        for k in range(6): line(c, cx - 150 + k * 60, 760, cx - 130 + k * 60, 700, "#e0c870", 10)
        for wx in (-110, 110): circle(c, cx + wx, 960, 44, "#3a2a1a"); circle(c, cx + wx, 960, 16, "#8a6a4a")
    if p.get("marcus"):
        roman(c, p["marcus"], FLOOR, "#8a6a4a", 1.05, t, -1, "tunic", seed=130, skin="#b07a50")
    for ch in p.get("chars", []):
        x = anim_x(ch, u)
        draw_kid(c, ch["who"], x, ch.get("y", FLOOR), t + ch.get("toff", 0), ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "scared"),
                 ch.get("look", (1, 0)), ch.get("scale", 0.95))
    overlays(c, t, u, p)
    darkness(c, 0, 0, 0.55, [("glow", 300, 300, 600, 0.9), ("glow", 1200, 300, 600, 0.9), ("glow", 2100, 300, 600, 0.9)])

WORLDS5 = {"tent": (draw_tent, TCAM), "rstreet": (draw_rstreet, RSCAM), "rview": (draw_rview, VCAM), "slavemkt": (draw_slavemkt, SMCAM),
           "bridge": (draw_bridge, BCAM), "latrine": (draw_latrine, LCAM), "aqueduct": (draw_aqueduct, ACAM), "baths": (draw_baths, THCAM),
           "ludus": (draw_ludus, GCAM), "arena": (draw_arena, CCAM5), "hypo": (draw_hypo, HCAM)}
