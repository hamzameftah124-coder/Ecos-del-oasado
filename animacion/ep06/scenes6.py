# Viking Age worlds (793 AD), painted style: cold light, fog, wood, turf, fire.
import math, random, skia
from gfx import *
from scenes import overlays, anim_x
from scenes5 import soft_shadow, stone_wall, draw_tent, TCAM

FLOOR = 1000
SKIN = ["#f0c8a4", "#e8b996", "#f4d2b4", "#d6a07a", "#eac0a0"]
HAIR = ["#c8902a", "#8a5a2a", "#e0c070", "#5a3a22", "#b0441e", "#3a2a1a"]
CLOTH = ["#6a7a8a", "#7a5a3a", "#5a6a4a", "#8a3a2a", "#4a5a7a", "#9a8a6a"]

def kids(c, p, t, u, y0=FLOOR + 60, sc=1.0):
    for ch in p.get("chars", []):
        x = anim_x(ch, u); y = ch.get("y", y0)
        if "y1" in ch: y = lerp(y, ch["y1"], ease(u))
        soft_shadow(c, x, y, 60, 12, 70)
        draw_kid(c, ch["who"], x, y, t + ch.get("toff", 0), ch.get("pose", "stand"), ch.get("face", 1), ch.get("expr", "neutral"),
                 ch.get("look", (1, 0)), ch.get("scale", sc), carry=ch.get("carry"))
        if ch.get("rope"):
            line(c, x - 40, y - 200 * sc, x + 40, y - 170 * sc, "#a8875a", 8); line(c, x - 40, y - 170 * sc, x + 40, y - 200 * sc, "#a8875a", 8)
        if ch.get("book"):
            rect(c, x - 10, y - 230 * sc, 90, 110, "#7a2a1a", r=6); rect(c, x - 10, y - 230 * sc, 90, 110, "#e0b040", r=6, stroke=6)
        if ch.get("hammer"):
            line(c, x - 30, y - 300 * sc, x + 30, y - 300 * sc, "#3a2a1a", 3)

def viking(c, x, y, s=1.0, t=0.0, face=1, kind="warrior", seed=0, expr=None, sit=False, helmet=None, axe=False, shield=None, colr=None, hair=None, row=None):
    """kind: warrior, chief, woman, thrall, berserker, monk, boy, speaker"""
    rnd = random.Random(seed)
    skin = SKIN[seed % len(SKIN)]
    hair = hair or ("#b0441e" if kind == "chief" else "#d8d4cc" if kind == "speaker" else HAIR[seed % len(HAIR)])
    colr = colr or {"thrall": "#8a8478", "monk": "#6a4a2a", "berserker": "#5a3a22", "speaker": "#4a4a6a", "chief": "#7a2a2a"}.get(kind, CLOTH[seed % len(CLOTH)])
    s *= 1.25 if kind != "boy" else 0.85
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if not sit: soft_shadow(c, 0, 0, 64, 12, 70)
    bob = math.sin(t * 2 + seed) * 2
    legs_y = -150 if not sit else -60
    if kind == "monk" or kind == "woman":
        path = skia.Path(); path.moveTo(-52, 0); path.lineTo(-40, -200); path.lineTo(40, -200); path.lineTo(52, 0); path.close()
        c.drawPath(path, P(mixc(colr, "#000000", 0.12))); c.drawPath(path, P(OUTLINE, 255, 5))
    elif not sit:
        for dx in (-16, 16):
            line(c, dx, -150, dx * 1.1, -14, OUTLINE, 30); line(c, dx, -150, dx * 1.1, -14, "#4a4038", 22)
            for k in range(3): line(c, dx * 1.1 - 12, -110 + k * 30, dx * 1.1 + 12, -96 + k * 30, "#c8b89a", 4)  # leg wraps
            rect(c, dx * 1.1 - 18, -20, 38, 20, "#3a2a1a", r=7)
    else:
        line(c, -10, -60, 50, -24, OUTLINE, 30); line(c, -10, -60, 50, -24, "#4a4038", 22)
    top = legs_y - 130 + bob
    path = skia.Path(); path.moveTo(-50, legs_y + 20); path.lineTo(-48, top + 20); path.quadTo(0, top - 12, 48, top + 20); path.lineTo(50, legs_y + 20); path.close()
    pp = skia.Paint(AntiAlias=True)
    pp.setShader(skia.GradientShader.MakeLinear([skia.Point(-50, 0), skia.Point(50, 0)], [col(mixc(colr, "#ffffff", 0.12)), col(mixc(colr, "#000000", 0.25))]))
    c.drawPath(path, pp); c.drawPath(path, P(OUTLINE, 255, 5))
    if kind not in ("monk", "woman"): rect(c, -50, legs_y - 20, 100, 14, "#3a2a1a")  # belt
    if kind == "woman":
        rect(c, -34, top + 30, 68, legs_y - top - 10, mixc(colr, "#ffffff", 0.35)); rect(c, -34, top + 30, 68, legs_y - top - 10, OUTLINE, stroke=3)
        for bx in (-26, 26): oval(c, bx, top + 34, 14, 18, "#d0a040"); oval(c, bx, top + 34, 14, 18, OUTLINE, stroke=3)
        for k in range(5): circle(c, -20 + k * 10, top + 52 + abs(k - 2) * 4, 5, ["#3a8ab0", "#d0a040", "#a03a2a"][k % 3])
    if kind == "chief":
        path = skia.Path(); path.moveTo(-56, top + 16); path.lineTo(-62, legs_y + 10); path.lineTo(-30, legs_y + 10); path.lineTo(-20, top + 10); path.close()
        c.drawPath(path, P("#2a4a7a")); c.drawPath(path, P(OUTLINE, 255, 4)); circle(c, -30, top + 18, 10, "#d0a040")
    if kind == "berserker":
        path = skia.Path(); path.moveTo(-62, legs_y + 10); path.quadTo(-70, top, 0, top - 30); path.quadTo(70, top, 62, legs_y + 10); path.lineTo(40, top + 40); path.lineTo(-40, top + 40); path.close()
        c.drawPath(path, P("#4a3222")); c.drawPath(path, P(OUTLINE, 255, 5))
    if kind == "thrall":
        rect(c, -26, top - 2, 52, 14, "#5a5a5a", r=6); rect(c, -26, top - 2, 52, 14, OUTLINE, r=6, stroke=3)
    if kind == "monk":
        line(c, -10, top + 40, -10, top + 100, "#d0a040", 6); line(c, -30, top + 60, 10, top + 60, "#d0a040", 6)
    # arms
    if row is not None:
        a = math.sin(t * 2.4 + row) * 30
        for dx in (-40, 40):
            line(c, dx, top + 30, 90, top + 70 + a, OUTLINE, 24); line(c, dx, top + 30, 90, top + 70 + a, colr if kind != "thrall" else skin, 16)
    else:
        for dx, ang in ((-48, 10), (48, -10)):
            line(c, dx, top + 30, dx + ang * 2, top + 115, OUTLINE, 24); line(c, dx, top + 30, dx + ang * 2, top + 115, colr, 16)
            circle(c, dx + ang * 2, top + 118, 11, skin)
    if axe:
        line(c, 34, top + 130, 60, top - 40, "#6a4a2a", 10)
        path = skia.Path(); path.moveTo(56, top - 40); path.quadTo(110, top - 60, 104, top + 10); path.quadTo(80, top - 10, 60, top - 10); path.close()
        c.drawPath(path, P("#a8b0b8")); c.drawPath(path, P(OUTLINE, 255, 4))
    if kind == "boy" and not axe:
        line(c, 34, top + 130, 60, top - 40, "#6a4a2a", 10)
    # head
    hy = top - 42
    circle(c, 0, hy, 46, OUTLINE)
    hp = skia.Paint(AntiAlias=True); hp.setShader(skia.GradientShader.MakeRadial(skia.Point(-12, hy - 14), 60, [col(mixc(skin, "#ffffff", 0.15)), col(mixc(skin, "#000000", 0.12))]))
    c.drawCircle(0, hy, 42, hp)
    if kind == "monk":
        oval(c, -4, hy - 30, 40, 16, hair); circle(c, 0, hy - 40, 20, skin)
    elif helmet or (helmet is None and kind == "warrior" and seed % 3 == 0):
        path = skia.Path(); path.moveTo(-48, hy); path.quadTo(-48, hy - 64, 0, hy - 62); path.quadTo(48, hy - 64, 48, hy); path.close()
        c.drawPath(path, P("#8a929a")); c.drawPath(path, P(OUTLINE, 255, 5)); rect(c, 14, hy - 10, 10, 34, "#8a929a")
        line(c, -48, hy - 4, 48, hy - 4, "#5a6068", 6)
    elif kind == "berserker":
        circle(c, -4, hy - 26, 44, "#4a3222"); circle(c, -36, hy - 58, 14, "#4a3222"); circle(c, 26, hy - 60, 14, "#4a3222")
    else:
        path = skia.Path(); path.moveTo(-46, hy + (40 if kind == "woman" else 10)); path.quadTo(-44, hy - 54, 0, hy - 50); path.quadTo(44, hy - 54, 46, hy - 12); path.quadTo(20, hy - 44, -36, hy - 14); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OUTLINE, 255, 4))
        if kind == "woman":
            path = skia.Path(); path.moveTo(-44, hy - 10); path.quadTo(-70, hy + 60, -40, hy + 110); path.lineTo(-24, hy + 30); path.close(); c.drawPath(path, P(hair))
    # face
    ex = (12, 30)
    if expr == "angry":
        line(c, 6, hy - 18, 22, hy - 12, OUTLINE, 5); line(c, 24, hy - 12, 40, hy - 18, OUTLINE, 5)
    for e in ex: circle(c, e, hy - 2, 8, "#ffffff"); circle(c, e + 1, hy - 2, 5, OUTLINE)
    if kind in ("warrior", "chief", "berserker", "speaker", "thrall") and seed % 4 != 3 or kind in ("chief", "speaker"):
        path = skia.Path(); path.moveTo(-6, hy + 8); path.quadTo(20, hy + (78 if kind in ("chief", "speaker") else 54), 46, hy + 6); path.quadTo(30, hy + 18, 20, hy + 14); path.quadTo(8, hy + 18, -6, hy + 8); path.close()
        c.drawPath(path, P(hair)); c.drawPath(path, P(OUTLINE, 255, 3))
        if kind == "chief":
            for k in range(2): line(c, 16 + k * 12, hy + 40, 16 + k * 12, hy + 74, mixc(hair, "#000000", 0.25), 4)
    if expr in ("shout", "laugh"):
        oval(c, 24, hy + 24, 10, 10, "#5a1f22")
        if expr == "laugh": rect(c, 16, hy + 16, 16, 5, "#ffffff")
    elif expr == "teeth":
        rect(c, 8, hy + 16, 34, 16, "#ffffff", r=3); rect(c, 8, hy + 16, 34, 16, OUTLINE, r=3, stroke=3)
        for k in range(4): line(c, 10 + k * 9, hy + 20, 14 + k * 9, hy + 28, OUTLINE, 2)
    elif expr == "sad":
        path = skia.Path(); path.moveTo(14, hy + 24); path.quadTo(24, hy + 16, 34, hy + 24); c.drawPath(path, P(OUTLINE, 255, 3))
    else:
        line(c, 14, hy + 22, 32, hy + 22, OUTLINE, 3)
    c.restore()
    if shield:
        sx = x + 40 * s * face; sy = y - 180 * s
        circle(c, sx, sy, 62 * s, shield); circle(c, sx, sy, 62 * s, OUTLINE, stroke=5 * s)
        for k in range(4):
            a = k * math.pi / 2 + 0.4
            line(c, sx, sy, sx + math.cos(a) * 58 * s, sy + math.sin(a) * 58 * s, mixc(shield, "#000000", 0.3), 6 * s)
        circle(c, sx, sy, 16 * s, "#a8b0b8"); circle(c, sx, sy, 16 * s, OUTLINE, stroke=3 * s)

SHIELDS = ["#a8322a", "#e0c04a", "#2a5a8a", "#e8e0cc", "#3a6a3a"]

def nordic_sky(c, fog=0.0, night=False, storm=False, warm=0.0):
    if night:
        lin_grad(c, -4000, -2500, 12000, 3600, "#060a16", "#1a2438")
        rnd = random.Random(9)
        for _ in range(140): circle(c, rnd.uniform(-2000, 5000), rnd.uniform(-1500, 400), rnd.uniform(1, 3), "#ffffff", 200)
        # aurora
        for k in range(3):
            path = skia.Path(); path.moveTo(-1000, -200 + k * 60)
            for j in range(9): path.quadTo(-700 + j * 600, -500 + k * 60 + 160 * math.sin(j + k), -400 + j * 600, -250 + k * 60)
            c.drawPath(path, P("#5aff9a", 60, 90, blur=30))
    else:
        top, bot = ("#3a4450", "#7a8490") if storm else ("#7a9ab4", "#dce4ea")
        lin_grad(c, -4000, -2500, 12000, 3600, mixc(top, "#e8a070", warm), mixc(bot, "#f0c8a0", warm))
        if not storm: radial(c, 2600, -200, 1400, "#fff8e8", 90)

def mountains(c, y=620, snow=True, dist=0):
    cols = ["#5a6a7a", "#4a5868", "#3a4654"]
    for layer in range(3):
        rnd = random.Random(3 + layer)
        pts = [(-2500, y + 300)]
        x = -2500
        while x < 5500:
            pts.append((x, y - rnd.uniform(200, 520) + layer * 120)); x += rnd.uniform(300, 600)
            pts.append((x, y - rnd.uniform(40, 160) + layer * 120)); x += rnd.uniform(200, 400)
        pts.append((5500, y + 300))
        poly(c, pts, mixc(cols[layer], "#c8d4dc", 0.45 - layer * 0.15 + dist))
        if snow:
            for i in range(1, len(pts) - 1, 2):
                px, py = pts[i]
                poly(c, [(px, py), (px - 90, py + 110), (px - 30, py + 80), (px + 10, py + 120), (px + 90, py + 100)], "#eef2f6", 230 - layer * 40)

def sea(c, y, w0=-3000, w1=6000, colr="#4a6070", t=0.0, rough=0.0):
    lin_grad(c, w0, y, w1 - w0, 1400, mixc(colr, "#ffffff", 0.15), mixc(colr, "#000000", 0.4))
    for k in range(18):
        yy = y + 30 + k * 40 + k * k * 3
        off = (t * (40 + rough * 80) + k * 97) % 260
        for x in range(int(w0), int(w1), 260):
            line(c, x + off, yy + math.sin(t * 2 + x) * rough * 14, x + off + 90 + k * 6, yy + math.sin(t * 2 + x) * rough * 14, "#c8d8e0", 3 + k // 5, 90)

def fog(c, amt, t=0.0):
    if amt <= 0: return
    rect(c, -6000, -6000, 16000, 16000, "#d8dee4", int(150 * amt))
    for k in range(6):
        x = -2000 + ((t * 30 + k * 900) % 6000)
        oval(c, x, 500 + k * 90, 900, 120, "#eef2f4", int(110 * amt))

def longship(c, x, y, s=1.0, t=0.0, face=1, sail=True, rowers=10, shields=True, oars=True, crew_kinds=None, bros=None, dragon=True, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s * face, s)
    L = 1400
    if sail:
        line(c, 0, -60, 0, -760, "#5a3a22", 22)
        line(c, -330, -720, 330, -720, "#5a3a22", 14)
        path = skia.Path(); path.moveTo(-320, -715); path.lineTo(320, -715); path.quadTo(350, -420, 330, -170); path.lineTo(-330, -170); path.quadTo(-350, -420, -320, -715); path.close()
        c.drawPath(path, P("#b8322a"))
        for k in range(1, 5): line(c, -330 + k * 132, -712, -330 + k * 132 + 6, -172, "#e8dcc8", 26)
        c.drawPath(path, P(OUTLINE, 255, 6))
        for k in (-280, 280): line(c, k, -172, k * 0.5, -40, "#3a2a1a", 3)
    # crew
    if crew_kinds is not False:
        for i in range(rowers):
            rx = -L / 2 + 180 + i * (L - 360) / max(1, rowers - 1)
            viking(c, rx, -40, 0.55, t, 1, "warrior" if (crew_kinds is None or i % 4) else "berserker", seed=200 + i, row=i if oars else None)
    if bros:
        for b in bros:
            draw_kid(c, b["who"], b["x"], -30, t, "stand", b.get("face", 1), b.get("expr", "scared"), (1, 0), 0.6)
    # hull
    path = skia.Path()
    path.moveTo(-L / 2 - 120, -260); path.quadTo(-L / 2 - 60, 40, -L / 2 + 160, 70); path.lineTo(L / 2 - 160, 70); path.quadTo(L / 2 + 60, 40, L / 2 + 120, -260)
    path.quadTo(L / 2 + 40, -40, L / 2 - 120, -40); path.lineTo(-L / 2 + 120, -40); path.quadTo(-L / 2 - 40, -40, -L / 2 - 120, -260); path.close()
    hp_ = skia.Paint(AntiAlias=True); hp_.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -60), skia.Point(0, 70)], [col("#8a5a32"), col("#4a2e18")]))
    c.drawPath(path, hp_)
    for k in range(4):
        pk = skia.Path(); yy = -30 + k * 24
        pk.moveTo(-L / 2 - 60 + k * 20, yy - 120 + k * 30); pk.quadTo(-L / 2 + 40, yy + 4, -L / 2 + 200, yy); pk.lineTo(L / 2 - 200, yy); pk.quadTo(L / 2 - 40, yy + 4, L / 2 + 60 - k * 20, yy - 120 + k * 30)
        c.drawPath(pk, P("#3a2414", 200, 4))
    c.drawPath(path, P(OUTLINE, 255, 6))
    if shields:
        for i in range(11):
            sx = -L / 2 + 170 + i * (L - 340) / 10
            circle(c, sx, -30, 34, SHIELDS[i % 5]); circle(c, sx, -30, 34, OUTLINE, stroke=4); circle(c, sx, -30, 9, "#a8b0b8")
    if oars:
        for i in range(rowers):
            ox = -L / 2 + 200 + i * (L - 400) / max(1, rowers - 1)
            a = math.sin(t * 2.4 + i) * 0.35
            line(c, ox, -10, ox - 160 + math.sin(a) * 120, 150 + math.cos(a) * 30, "#c8a06a", 9)
    if dragon:
        hx, hy = L / 2 + 120, -260
        path = skia.Path(); path.moveTo(hx - 10, hy); path.quadTo(hx + 30, hy - 80, hx + 90, hy - 110); path.quadTo(hx + 130, hy - 100, hx + 120, hy - 70); path.quadTo(hx + 70, hy - 70, hx + 30, hy + 10); path.close()
        c.drawPath(path, P("#6a3a1a")); c.drawPath(path, P(OUTLINE, 255, 5)); circle(c, hx + 96, hy - 92, 7, "#ffd23a")
        poly(c, [(hx + 70, hy - 108), (hx + 60, hy - 150), (hx + 86, hy - 112)], "#6a3a1a")
        line(c, -hx + 10, hy, -hx - 40, hy - 90, "#6a3a1a", 22)
    c.restore()

def tree(c, x, y, h=420, colr="#2a4a3a", snow=True):
    line(c, x, y, x, y - h * 0.3, "#3a2a1a", 18)
    for k in range(4):
        w = h * (0.42 - k * 0.08); yy = y - h * 0.18 - k * h * 0.2
        poly(c, [(x - w, yy), (x, yy - h * 0.38), (x + w, yy)], mixc(colr, "#000000", k * 0.05))
        if snow: poly(c, [(x - w * 0.5, yy - h * 0.18), (x, yy - h * 0.38), (x + w * 0.5, yy - h * 0.18)], "#eef2f6", 200)

def longhouse_ext(c, x, y, w=900, h=300, smoke=True, t=0.0):
    soft_shadow(c, x + w / 2, y + 6, w * 0.55, 24, 70)
    rect(c, x, y - h * 0.45, w, h * 0.45, "#6a4a2a")
    for k in range(int(w / 40)): line(c, x + k * 40, y - h * 0.45, x + k * 40, y, "#4a3018", 4)
    path = skia.Path(); path.moveTo(x - 40, y - h * 0.35); path.quadTo(x + w / 2, y - h * 1.35, x + w + 40, y - h * 0.35); path.close()
    pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - h * 1.2), skia.Point(0, y - h * 0.35)], [col("#7a9a5a"), col("#4a6a3a")]))
    c.drawPath(path, pg); c.drawPath(path, P(OUTLINE, 255, 5))
    rnd = random.Random(int(x))
    for _ in range(30): line(c, x + rnd.uniform(0, w), y - h * rnd.uniform(0.45, 0.9), x + rnd.uniform(0, w), y - h * rnd.uniform(0.45, 0.9), "#3a5a2a", 3, 120)
    rect(c, x + w / 2 - 40, y - 150, 80, 150, "#2a1a10", r=6)
    if smoke:
        for k in range(5):
            ph = (t * 0.25 + k / 5) % 1
            circle(c, x + w / 2 + math.sin(ph * 6 + k) * 30, y - h * 1.0 - ph * 400, 30 + ph * 60, "#c8c8c8", int(120 * (1 - ph)))

def fire(c, x, y, t, s=1.0):
    radial(c, x, y - 60 * s, 420 * s, "#ffb040", 120)
    for j in range(7):
        fl = (90 + 40 * math.sin(t * 9 + j * 1.7)) * s
        poly(c, [(x - 70 * s + j * 22 * s, y), (x - 55 * s + j * 22 * s, y - fl), (x - 40 * s + j * 22 * s, y)], ["#ff8a2a", "#ffc23a", "#ff6a2a"][j % 3])
    for k in range(4): line(c, x - 80 * s + k * 50 * s, y + 6, x - 40 * s + k * 50 * s, y - 10, "#3a2010", 14 * s)

def cow(c, x, y, s=1.0, face=1, t=0.0):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    for lx in (-80, -40, 50, 90): line(c, lx, -90, lx, 0, OUTLINE, 22); line(c, lx, -90, lx, 0, "#7a5a3a", 14)
    oval(c, 0, -130, 140, 70, "#8a6a4a"); oval(c, 0, -130, 140, 70, OUTLINE, stroke=5)
    oval(c, -40, -140, 40, 30, "#e8e0cc"); oval(c, 60, -120, 30, 24, "#e8e0cc")
    hy = -150 + math.sin(t * 1.5) * 4
    oval(c, 160, hy, 46, 38, "#8a6a4a"); oval(c, 160, hy, 46, 38, OUTLINE, stroke=4); oval(c, 196, hy + 16, 20, 14, "#d8a8a0")
    circle(c, 170, hy - 8, 5, OUTLINE); line(c, 140, hy - 30, 120, hy - 54, "#e8e0cc", 8)
    c.restore()

# ------------------------------------------------------------------ black-stone beach + fjord
BCAM6 = {"wide": (1500, 560, 2800, 1300), "bros": (1100, 820, 1000, 700), "ship": (2300, 620, 1600, 1000), "helmet": (1900, 620, 700, 500),
         "ragnar": (1700, 700, 900, 700), "stones": (700, 900, 900, 560), "shore": (1300, 760, 1700, 1000)}
def draw_beach(c, t, u, p):
    nordic_sky(c, night=p.get("night", False), storm=p.get("storm", False), warm=p.get("warm", 0.0))
    mountains(c, 640)
    sea(c, 700, t=t, rough=0.3)
    # beach
    path = skia.Path(); path.moveTo(-3000, 900); path.quadTo(1500, 800, 6000, 880); path.lineTo(6000, 3000); path.lineTo(-3000, 3000); path.close()
    c.drawPath(path, P("#2a2a2e"))
    rnd = random.Random(4)
    for _ in range(260):
        x = rnd.uniform(-1500, 4500); y = rnd.uniform(860, 1500)
        oval(c, x, y, rnd.uniform(14, 34), rnd.uniform(8, 18), mixc("#3a3a40", "#000000", rnd.uniform(0, 0.4)))
    for k in range(3): line(c, -3000, 880 + k * 14 + math.sin(t * 1.5 + k) * 6, 6000, 860 + k * 14 + math.sin(t * 1.5 + k) * 6, "#e8eef2", 5, 120 - k * 30)
    sh = p.get("ship")
    if sh is not None:
        sx = anim_x(sh, u) if isinstance(sh, dict) else sh
        longship(c, sx, 860, 1.0, t, -1, sail=True, rowers=8)
    if p.get("stonepile"):
        for k in range(12): oval(c, 600 + (k % 4) * 70, 980 - (k // 4) * 44, 62, 36, mixc("#4a4a50", "#000000", (k % 3) * 0.1));
        if p.get("stonepile") == "glow": radial(c, 720, 920, 200, "#ffd77a", 90)
    for v in p.get("vik", []):
        vx = anim_x(v, u)
        viking(c, vx, v.get("y", FLOOR + 40), v.get("s", 1.0), t, v.get("face", -1), v.get("kind", "warrior"), v.get("seed", 1), v.get("expr"),
               helmet=v.get("helmet"), axe=v.get("axe", False), shield=v.get("shield"))
    kids(c, p, t, u, FLOOR + 80)
    if p.get("axe_up"):
        line(c, 1900, 520, 1960, 340, "#6a4a2a", 14); poly(c, [(1950, 330), (2040, 300), (2030, 400), (1960, 380)], "#a8b0b8")
    overlays(c, t, u, p)
    fog(c, p.get("fog", 0.25), t)
    fl = p.get("flash", 0)
    if isinstance(fl, (list, tuple)): fl = lerp(fl[0], fl[1], ease(u))
    if fl: rect(c, -6000, -6000, 16000, 16000, "#ffffff", int(255 * fl))

# ------------------------------------------------------------------ longship at sea
SCAM6 = {"wide": (1500, 520, 2600, 1300), "oars": (1300, 860, 1300, 760), "bros": (1500, 820, 900, 640), "bow": (2300, 560, 1000, 760),
         "sky": (1500, 200, 2600, 1100), "astrid": (1900, 760, 800, 600)}
def draw_sea(c, t, u, p):
    night = p.get("night", False); storm = p.get("storm", False)
    nordic_sky(c, night=night, storm=storm)
    if p.get("land"):
        k = clamp(u * 1.5)
        mountains(c, 700, snow=False, dist=0.3 * (1 - k))
    sea(c, 760, t=t, rough=0.6 if storm else 0.3, colr="#2a3a4a" if night else "#4a6070")
    tilt = math.sin(t * 1.2) * (0.04 if storm else 0.015)
    bros = p.get("bros", [{"who": "J", "x": -120}, {"who": "L", "x": 40}])
    longship(c, 1500, 900, 1.0, t, 1, sail=p.get("sail", True), rowers=10, bros=bros, tilt=tilt)
    for o in p.get("others", []):
        longship(c, o[0], o[1], o[2], t + o[0], 1, rowers=8)
    if p.get("astrid"):
        viking(c, 2000, 880, 0.6, t, -1, "woman", seed=5, colr="#3a6a8a")
        if p.get("sunstone"):
            k = 0.5 + 0.5 * math.sin(t * 4)
            radial(c, 2010, 700, 160, "#ffffff", int(120 + 80 * k)); circle(c, 2010, 700, 22, "#e8f4ff"); circle(c, 2010, 700, 22, OUTLINE, stroke=3)
    if p.get("sunspot"):
        radial(c, 2600, 200, 300, "#fff4c0", int(200 * clamp(u * 2)))
    overlays(c, t, u, p)
    fog(c, p.get("fog", 0.0), t)
    if night: darkness(c, 0, 0, 0.45, [("glow", 1500, 800, 900, 0.5)])

# ------------------------------------------------------------------ village on the fjord
VCAM6 = {"wide": (1500, 560, 2800, 1300), "house": (1300, 720, 1200, 800), "boathouse": (2600, 780, 1000, 700), "dock": (2400, 820, 1400, 900)}
def draw_village(c, t, u, p):
    night = p.get("night", False)
    nordic_sky(c, night=night, warm=0.25 if not night else 0)
    mountains(c, 640)
    sea(c, 820, w0=1800, t=t, colr="#3a5060")
    path = skia.Path(); path.moveTo(-3000, 860); path.quadTo(800, 780, 2200, 880); path.lineTo(2200, 3000); path.lineTo(-3000, 3000); path.close()
    c.drawPath(path, P("#5a7040"))
    rect(c, -3000, 1100, 9000, 2000, "#4a5a34")
    for k, x in enumerate((-700, -100, 1700)): tree(c, x, 880, 360 + k * 40)
    longhouse_ext(c, 200, 960, 1100, 320, t=t)
    longhouse_ext(c, -900, 900, 700, 240, t=t + 2)
    # boat house + dock
    rect(c, 2300, 800, 700, 220, "#5a3a22"); poly(c, [(2260, 800), (2650, 620), (3040, 800)], "#4a3018"); poly(c, [(2260, 800), (2650, 620), (3040, 800)], OUTLINE, stroke=5)
    rect(c, 2550, 860, 200, 160, "#1a1008")
    if p.get("ships", True):
        longship(c, 3400, 980, 0.55, t, -1, sail=False, rowers=0, oars=False, crew_kinds=False)
    if p.get("bjorn_walk"):
        viking(c, lerp(1800, 2600, u), 1060, 0.9, t, 1, "warrior", seed=7, axe=True)
    for v in p.get("vik", []):
        viking(c, anim_x(v, u), v.get("y", 1080), v.get("s", 0.9), t, v.get("face", 1), v.get("kind", "warrior"), v.get("seed", 1), v.get("expr"), axe=v.get("axe", False), shield=v.get("shield"))
    kids(c, p, t, u, 1100, 0.9)
    overlays(c, t, u, p)
    if night: darkness(c, 0, 0, 0.6, [("glow", 750, 900, 400, 0.6)])
    else: rect(c, -6000, -6000, 16000, 16000, "#ffb060", 18)

# ------------------------------------------------------------------ longhouse interior
ICAM6 = {"wide": (1500, 640, 2600, 1200), "fire": (1500, 760, 1200, 760), "cows": (2700, 760, 1100, 760), "bowl": (900, 760, 1000, 700),
         "teeth": (1050, 640, 520, 380), "bros": (2200, 820, 900, 640), "chest": (500, 800, 900, 640)}
def draw_inside(c, t, u, p):
    rect(c, -4000, -4000, 12000, 12000, "#1a120c")
    # back wall planks
    for k in range(-20, 60):
        x = k * 70; rect(c, x, 120, 68, 900, mixc("#4a3220", "#000000", (k % 3) * 0.08))
    # roof posts and beams
    for x in (300, 1100, 1900, 2700):
        rect(c, x - 30, 100, 60, 920, "#3a2414"); rect(c, x - 30, 100, 60, 920, OUTLINE, stroke=4)
    line(c, -1000, 140, 4000, 140, "#2a180c", 40)
    rect(c, 1420, 60, 160, 60, "#5a6a7a")  # smoke hole
    # benches
    rect(c, -600, 880, 1700, 50, "#5a3a22"); rect(c, 1900, 880, 400, 50, "#5a3a22")
    lin_grad(c, -3000, FLOOR, 9000, 900, "#3a2a1a", "#1a120a")
    # hanging stuff
    for k, x in enumerate((500, 700, 2100)):
        line(c, x, 140, x, 340, "#6a5a3a", 4); oval(c, x, 380, 30, 50, "#8a6a3a")
    for k, x in enumerate((-200, 120)): circle(c, x, 500, 70, SHIELDS[k]); circle(c, x, 500, 70, OUTLINE, stroke=5)
    # animal end
    rect(c, 2400, 700, 30, 320, "#3a2414"); rect(c, 2400, 820, 1400, 20, "#3a2414")
    cow(c, 2750, 1010, 1.0, -1, t); cow(c, 3250, 1020, 0.95, -1, t + 1)
    if p.get("fire", True): fire(c, 1500, 1000, t)
    # smoke
    for k in range(5):
        ph = (t * 0.2 + k / 5) % 1
        circle(c, 1500 + math.sin(ph * 5 + k) * 60, 900 - ph * 800, 40 + ph * 80, "#6a6a6a", int(70 * (1 - ph)))
    if p.get("chest"):
        rect(c, 360, 900, 240, 120, "#6a4220", r=10); rect(c, 360, 900, 240, 120, OUTLINE, r=10, stroke=5)
        if p.get("chest") == "open": rect(c, 360, 860, 240, 40, "#4a2a10", r=6)
    if p.get("bowl"):
        bx = lerp(500, 1200, u)
        viking(c, bx - 110, 1060, 0.85, t, 1, "thrall", seed=11, colr="#9a8a78")
        draw_bowl(c, bx, 900, 1.2, 1.0, bread=False)
        for k in range(3): viking(c, 700 + k * 260, 1050, 0.9, t, -1, "warrior", seed=20 + k, expr=["neutral", "laugh", "neutral"][k])
    for v in p.get("vik", []):
        viking(c, anim_x(v, u), v.get("y", 1060), v.get("s", 0.95), t, v.get("face", 1), v.get("kind", "warrior"), v.get("seed", 1), v.get("expr"),
               sit=v.get("sit", False), axe=v.get("axe", False))
    kids(c, p, t, u, FLOOR + 70, 0.95)
    overlays(c, t, u, p)
    darkness(c, 0, 0, p.get("dark", 0.35), [("glow", 1500, 880, 1100, 0.85), ("glow", 1500, 100, 300, 0.4)])

# ------------------------------------------------------------------ forest
FCAM6 = {"wide": (1400, 620, 2400, 1100), "kids": (1300, 800, 1000, 700)}
def draw_forest(c, t, u, p):
    nordic_sky(c)
    mountains(c, 600)
    lin_grad(c, -3000, 860, 9000, 1500, "#eef2f6", "#c8d4dc")
    for k in range(14): tree(c, -600 + k * 300 + (k % 2) * 80, 880 + (k % 3) * 30, 520 + (k % 4) * 60, "#2a4a3a")
    for k in range(6): line(c, 500 + k * 60, 1040, 560 + k * 60, 1000, "#6a4a2a", 18)
    viking(c, 1650, 1060, 0.9, t, -1, "boy", seed=4, axe=True, colr="#7a5a3a")
    kids(c, p, t, u, 1070)
    overlays(c, t, u, p)
    for k in range(40):
        rnd = random.Random(k)
        x = rnd.uniform(-500, 3000); y = (rnd.uniform(-200, 1200) + t * 60) % 1400 - 200
        circle(c, x, y, rnd.uniform(3, 6), "#ffffff", 200)

# ------------------------------------------------------------------ the Thing on a hill
TCAM6 = {"wide": (1500, 600, 2800, 1300), "speaker": (900, 640, 900, 700), "holm": (1900, 820, 1100, 760), "leo": (1400, 800, 900, 700),
         "crowd": (1500, 760, 2000, 1000)}
def draw_thing(c, t, u, p):
    nordic_sky(c, warm=0.1)
    mountains(c, 700, dist=0.15)
    sea(c, 760, t=t, colr="#4a6070")
    path = skia.Path(); path.moveTo(-3000, 1100); path.quadTo(1500, 620, 6000, 1100); path.lineTo(6000, 3000); path.lineTo(-3000, 3000); path.close()
    c.drawPath(path, P("#6a8a4a"))
    # stones ring
    for k in range(10):
        a = k / 10 * math.tau; x = 1500 + math.cos(a) * 900; y = 930 + math.sin(a) * 110
        if math.sin(a) < 0: rect(c, x - 20, y - 90, 40, 90, "#8a8a84", r=10)
    # speaker rock
    oval(c, 900, 860, 140, 60, "#7a7a74"); oval(c, 900, 860, 140, 60, OUTLINE, stroke=4)
    viking(c, 900, 840, 0.95, t, 1, "speaker", seed=3, expr=p.get("sp_expr", "shout"))
    line(c, 980, 840, 1000, 560, "#6a4a2a", 10)
    # crowd behind
    rnd = random.Random(8)
    for k in range(18):
        viking(c, -300 + k * 220 + rnd.uniform(-30, 30), 860 + (k % 2) * 30, 0.65, t + k, rnd.choice((-1, 1)), rnd.choice(("warrior", "woman", "warrior", "chief")), seed=300 + k)
    if p.get("holm"):
        poly(c, [(1500, 1010), (2300, 1010), (2400, 1110), (1400, 1110)], "#8a3a2a")
        poly(c, [(1500, 1010), (2300, 1010), (2400, 1110), (1400, 1110)], OUTLINE, stroke=4)
        sw = math.sin(t * 6) * 40
        viking(c, 1700 + sw, 1080, 0.9, t, 1, "warrior", seed=61, helmet=True, axe=True, shield="#e0c04a")
        viking(c, 2150 - sw, 1080, 0.9, t, -1, "warrior", seed=62, helmet=True, axe=True, shield="#2a5a8a")
    for v in p.get("vik", []):
        viking(c, anim_x(v, u), v.get("y", 1120), v.get("s", 0.95), t, v.get("face", 1), v.get("kind", "warrior"), v.get("seed", 1), v.get("expr"), axe=v.get("axe", False))
    kids(c, p, t, u, 1140, 0.95)
    if p.get("ring"):
        k = clamp(u * 2)
        circle(c, 1500, 700, 60, "#c8ccd4"); circle(c, 1500, 700, 60, OUTLINE, stroke=6); circle(c, 1500, 700, 40, "#6a8a4a")
        radial(c, 1500, 700, 200, "#ffffff", int(120 * k))
    overlays(c, t, u, p)
    rect(c, -6000, -6000, 16000, 16000, "#ffb060", 16)

# ------------------------------------------------------------------ Lindisfarne monastery
LCAM6 = {"wide": (1500, 560, 2800, 1300), "church": (1300, 640, 1100, 800), "monks": (1700, 820, 1000, 700), "ships": (2700, 820, 1300, 800)}
def draw_lindis(c, t, u, p):
    burn = p.get("burn", 0)
    nordic_sky(c, warm=0.5 if burn else 0.2)
    sea(c, 760, t=t, colr="#4a6878")
    path = skia.Path(); path.moveTo(-3000, 1000); path.quadTo(800, 700, 2600, 900); path.lineTo(2600, 3000); path.lineTo(-3000, 3000); path.close()
    c.drawPath(path, P("#7a8a4a"))
    rect(c, -3000, 1080, 6000, 2000, "#6a7a40")
    # stone church
    stone_wall(c, 900, 600, 700, 420, "#a8a090", 31, (70, 40))
    poly(c, [(860, 600), (1250, 380), (1640, 600)], "#5a4a3a"); poly(c, [(860, 600), (1250, 380), (1640, 600)], OUTLINE, stroke=5)
    stone_wall(c, 1180, 300, 140, 300, "#a8a090", 32, (70, 40)); poly(c, [(1160, 300), (1250, 220), (1340, 300)], "#5a4a3a")
    line(c, 1250, 180, 1250, 230, "#3a2a1a", 8); line(c, 1230, 196, 1270, 196, "#3a2a1a", 8)
    path = skia.Path(); path.moveTo(1190, 1020); path.lineTo(1190, 860); path.quadTo(1250, 800, 1310, 860); path.lineTo(1310, 1020); path.close(); c.drawPath(path, P("#2a1a10"))
    for x in (200, 1800):
        rect(c, x, 820, 420, 200, "#6a4a2a"); poly(c, [(x - 30, 820), (x + 210, 680), (x + 450, 820)], "#8a7a4a"); poly(c, [(x - 30, 820), (x + 210, 680), (x + 450, 820)], OUTLINE, stroke=4)
    if burn:
        for x in (400, 2000, 1000):
            fire(c, x, 830 if x != 1000 else 640, t + x, 1.6)
    if p.get("ships"):
        for k in range(3): longship(c, 2900 + k * 500, 900 + k * 20, 0.5, t + k, -1, sail=True, rowers=6)
    for k in range(p.get("monks", 3)):
        mx = 1500 + k * 180 + (lerp(0, 600, u) if p.get("flee") else 0)
        viking(c, mx, 1080, 0.85, t + k, -1 if p.get("flee") else 1, "monk", seed=70 + k, colr="#6a4a2a", hair="#6a5040", expr="sad" if burn else None)
    for v in p.get("vik", []):
        viking(c, anim_x(v, u), v.get("y", 1100), v.get("s", 0.95), t, v.get("face", 1), v.get("kind", "warrior"), v.get("seed", 1), v.get("expr"),
               helmet=v.get("helmet"), axe=v.get("axe", False), shield=v.get("shield"))
    kids(c, p, t, u, 1120, 0.95)
    if burn:
        for k in range(8):
            ph = (t * 0.2 + k / 8) % 1
            circle(c, 400 + k * 260 + math.sin(ph * 4) * 80, 600 - ph * 900, 80 + ph * 160, "#3a3a3a", int(140 * (1 - ph)))
    overlays(c, t, u, p)
    if burn: rect(c, -6000, -6000, 16000, 16000, "#ff7a30", 30)

# ------------------------------------------------------------------ scriptorium (library)
RCAM6 = {"wide": (1300, 640, 2000, 1000), "book": (1100, 800, 800, 560)}
def draw_library(c, t, u, p):
    rect(c, -4000, -4000, 12000, 12000, "#2a2018")
    stone_wall(c, -400, 100, 3600, 920, "#8a8070", 41, (90, 46))
    for x in (100, 1900):
        rect(c, x, 300, 500, 700, "#4a3018");
        for k in range(5):
            rect(c, x, 330 + k * 130, 500, 12, "#2a1a0a")
            for j in range(9): rect(c, x + 20 + j * 52, 350 + k * 130, 40, 100, ["#7a2a1a", "#3a4a6a", "#5a4a2a"][(j + k) % 3])
    path = skia.Path(); path.moveTo(1100, 600); path.lineTo(1100, 360); path.quadTo(1250, 240, 1400, 360); path.lineTo(1400, 600); path.close()
    c.drawPath(path, P("#ffb060", 160))
    lin_grad(c, -3000, FLOOR, 9000, 900, "#4a3a2a", "#2a1a10")
    rect(c, 800, 880, 500, 30, "#5a3a22")
    viking(c, 900, 1060, 0.95, t, 1, "monk", seed=88, colr="#6a4a2a", hair="#d8d4cc", expr="sad")
    if p.get("book", True) and not p.get("taken"):
        rect(c, 960, 760, 150, 110, "#7a2a1a", r=6); rect(c, 960, 760, 150, 110, "#e0b040", r=6, stroke=7)
        circle(c, 1035, 815, 22, "#e0b040"); radial(c, 1035, 815, 200, "#ffd77a", 70)
    kids(c, p, t, u, FLOOR + 70, 0.95)
    overlays(c, t, u, p)
    darkness(c, 0, 0, 0.35, [("glow", 1250, 450, 700, 0.8)])
    rect(c, -6000, -6000, 16000, 16000, "#ff7a30", 25)

# ------------------------------------------------------------------ rescue tent with Thor's hammer
def draw_tent6(c, t, u, p):
    draw_tent(c, t, u, p)
    if p.get("hammer"):
        c.save(); c.translate(905, 840); c.scale(0.5, 0.5); x, y = 0, 0
        line(c, x - 30, y - 80, x, y - 30, "#5a3a22", 4); line(c, x + 30, y - 80, x, y - 30, "#5a3a22", 4)
        poly(c, [(x - 14, y - 34), (x + 14, y - 34), (x + 10, y + 10), (x + 40, y + 30), (x + 30, y + 54), (x - 30, y + 54), (x - 40, y + 30), (x - 10, y + 10)], "#d8dce4")
        poly(c, [(x - 14, y - 34), (x + 14, y - 34), (x + 10, y + 10), (x + 40, y + 30), (x + 30, y + 54), (x - 30, y + 54), (x - 40, y + 30), (x - 10, y + 10)], OUTLINE, stroke=4)
        radial(c, x, y + 10, 140, "#ffffff", 110)
        c.restore()
    if p.get("coin"):
        pass

WORLDS6 = {"tent6": (draw_tent6, TCAM), "beach": (draw_beach, BCAM6), "sea": (draw_sea, SCAM6), "village": (draw_village, VCAM6),
           "inside": (draw_inside, ICAM6), "forest": (draw_forest, FCAM6), "thing": (draw_thing, TCAM6), "lindis": (draw_lindis, LCAM6),
           "library": (draw_library, RCAM6)}
