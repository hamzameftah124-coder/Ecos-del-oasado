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
        sh_ = skia.Paint(AntiAlias=True)
        sh_.setShader(skia.GradientShader.MakeLinear([skia.Point(-330, 0), skia.Point(330, 0)], [col("#000000", 0), col("#000000", 70), col("#ffffff", 30), col("#000000", 50), col("#000000", 0), col("#000000", 80)], [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]))
        c.drawPath(path, sh_)
        sh2 = skia.Paint(AntiAlias=True); sh2.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -715), skia.Point(0, -170)], [col("#ffffff", 40), col("#000000", 70)]))
        c.drawPath(path, sh2)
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
    for _ in range(520):
        x = rnd.uniform(-1500, 4500); y = rnd.uniform(860, 1500)
        rx_ = rnd.uniform(14, 34) * (0.6 + (y - 860) / 1200); ry_ = rx_ * rnd.uniform(0.45, 0.6); cc = mixc("#3c3c42", "#000000", rnd.uniform(0, 0.4))
        oval(c, x + 3, y + 4, rx_, ry_, "#000000", 90); oval(c, x, y, rx_, ry_, cc); oval(c, x - rx_ * 0.3, y - ry_ * 0.35, rx_ * 0.45, ry_ * 0.3, "#8a8a94", 90)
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
    particles(c, "snow", t, 70, 11)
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
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True); grass(c, -3000, 2200, 780, 2000, "#5a7040", 2, 1800); c.restore()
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
    wood_planks(c, -1400, 120, 4200, 1020, "#4a3220", True, 70, 6)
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
    particles(c, "dust", t, 60, 4, (600, 150, 2400, 1000))
    darkness(c, 0, 0, p.get("dark", 0.35), [("glow", 1500, 880, 1100, 0.85), ("glow", 1500, 100, 300, 0.4)])
    god_rays(c, 1500, 90, 92, 1100, 4, 34, t)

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
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True); grass(c, -3000, 6000, 620, 2400, "#6a8a4a", 3, 2600); c.restore()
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
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True); grass(c, -3000, 2600, 700, 2400, "#6a7a40", 4, 2200); c.restore()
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

# ======================================================================================
# REALISM PASS: these redefinitions override the flat versions above (looked up at call time).
# ======================================================================================
_BLUR = {}
def blur_layer(c, sigma):
    if sigma not in _BLUR: _BLUR[sigma] = skia.ImageFilters.Blur(sigma, sigma)
    p = skia.Paint(); p.setImageFilter(_BLUR[sigma]); c.saveLayer(None, p)

def clouds(c, seed=1, y=-150, n=9, colr="#ffffff", dark="#9aa6b2", a=200, storm=False):
    rnd = random.Random(seed)
    for k in range(n):
        x = -1500 + k * 700 + rnd.uniform(-200, 200); yy = y + rnd.uniform(-200, 150); w = rnd.uniform(500, 900)
        for j in range(6):
            ox = rnd.uniform(-w * 0.45, w * 0.45); oy = rnd.uniform(-60, 30); r = rnd.uniform(90, 180)
            c.drawCircle(x + ox, yy + oy + 30, r, P(dark if not storm else "#4a525c", int(a * 0.6), blur=30))
            c.drawCircle(x + ox, yy + oy, r * 0.9, P(colr if not storm else "#7a8490", a, blur=26))

def nordic_sky(c, fog=0.0, night=False, storm=False, warm=0.0):
    if night:
        lin_grad(c, -4000, -2500, 12000, 3600, "#03060e", "#17223a")
        rnd = random.Random(9)
        for _ in range(260): circle(c, rnd.uniform(-2000, 5000), rnd.uniform(-1500, 500), rnd.uniform(0.8, 2.6), "#ffffff", int(rnd.uniform(90, 230)))
        for k in range(4):
            path = skia.Path(); path.moveTo(-1000, -260 + k * 50)
            for j in range(9): path.quadTo(-700 + j * 600, -560 + k * 50 + 180 * math.sin(j * 0.9 + k), -400 + j * 600, -280 + k * 50)
            c.drawPath(path, P(["#3aff9a", "#2ad8a0", "#7a6aff", "#3aff9a"][k], 55, 120, blur=45))
        return
    top, mid, bot = ("#2e3742", "#5a6470", "#8a949e") if storm else ("#4a6f92", "#93aec4", "#e4e6e2")
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -2500), skia.Point(0, 1100)],
        [col(mixc(top, "#d0784a", warm * 0.6)), col(mixc(mid, "#f0a070", warm)), col(mixc(bot, "#f8d0a0", warm))], [0.0, 0.62, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-4000, -2500, 8000, 1200), p)
    if not storm:
        radial(c, 2700, -100, 1500, mixc("#fff6e0", "#ffc080", warm), 120)
        radial(c, 2700, -100, 260, "#ffffff", 160)
    clouds(c, 3, -250, 10, storm=storm, a=170)
    clouds(c, 8, 150, 8, a=110, storm=storm)

def mountains(c, y=620, snow=True, dist=0):
    haze = mixc("#b8c6d2", "#d8dee4", dist)
    for layer in range(3):
        rnd = random.Random(3 + layer)
        base = ["#55606c", "#3f4955", "#2c343e"][layer]
        peaks = []; x = -2500
        while x < 5600:
            peaks.append((x, y - rnd.uniform(220, 560) + layer * 130, rnd.uniform(380, 700))); x += rnd.uniform(420, 760)
        hz = 0.55 - layer * 0.2 + dist
        for px, py, w in peaks:
            yb = y + 320
            lit = mixc(mixc(base, "#ffffff", 0.18), haze, hz); shd = mixc(mixc(base, "#000000", 0.25), haze, hz * 0.8)
            poly(c, [(px - w, yb), (px, py), (px + w * 0.15, yb)], lit)
            poly(c, [(px + w * 0.15, yb), (px, py), (px + w, yb)], shd)
            # rock striations
            for k in range(7):
                t0 = rnd.uniform(0.15, 0.9)
                line(c, px + (rnd.uniform(-1, 1) * w * t0), py + (yb - py) * t0, px + (rnd.uniform(-1, 1) * w * t0) * 0.9, py + (yb - py) * (t0 + 0.12), mixc(shd, "#000000", 0.15), 3, 90)
            if snow:
                sh = (yb - py) * rnd.uniform(0.22, 0.34)
                pts = [(px - w * sh / (yb - py), py + sh)]
                for k in range(5):
                    fx = -1 + (k + 1) / 3
                    pts.append((px + w * fx * sh / (yb - py), py + sh * rnd.uniform(0.6, 1.25)))
                pts.append((px + w * sh / (yb - py), py + sh))
                poly(c, [(px, py)] + pts[:3], mixc("#f4f7fa", haze, hz * 0.5), 240)
                poly(c, [(px, py)] + pts[2:], mixc("#b8c8d8", haze, hz * 0.5), 240)
        # haze band at base
        lin_grad(c, -4000, y - 120 + layer * 130, 12000, 460, haze, haze, a0=0, a1=int(150 - layer * 30))

def sea(c, y, w0=-3000, w1=6000, colr="#4a6070", t=0.0, rough=0.0):
    p = skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + 900)],
        [col(mixc(colr, "#c8d6e0", 0.55)), col(mixc(colr, "#000000", 0.05)), col(mixc(colr, "#000000", 0.5))], [0.0, 0.25, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(w0, y, w1, y + 1600), p)
    rnd = random.Random(5)
    for k in range(26):
        yy = y + 12 + (k ** 1.6) * 6
        sp = 1 + k * 0.08
        off = (t * (25 + rough * 60) * sp + k * 131) % 400
        for x in range(int(w0) - 400, int(w1), 400):
            xx = x + off + rnd.uniform(-60, 60)
            ww = (40 + k * 9) * rnd.uniform(0.6, 1.3)
            wob = math.sin(t * 1.5 + x * 0.01 + k) * rough * 10
            line(c, xx, yy + wob, xx + ww, yy + wob, "#dfe8ee", 1.5 + k * 0.18, int(40 + 60 * (1 - k / 26)))
            line(c, xx + 6, yy + wob + 3 + k * 0.3, xx + ww * 0.8, yy + wob + 3 + k * 0.3, mixc(colr, "#000000", 0.4), 1 + k * 0.15, 60)
    # sun glitter
    for k in range(40):
        gx = 2700 + rnd.uniform(-300, 300) + math.sin(t * 3 + k) * 20; gy = y + rnd.uniform(10, 160)
        line(c, gx, gy, gx + rnd.uniform(10, 40), gy, "#fffbe8", 2, int(120 + 100 * math.sin(t * 6 + k)))

def fog(c, amt, t=0.0):
    if amt <= 0: return
    rect(c, -6000, -6000, 16000, 16000, "#d4dbe2", int(120 * amt))
    for k in range(9):
        x = -2500 + ((t * 25 + k * 800) % 7200)
        c.drawOval(skia.Rect.MakeLTRB(x - 1000, 420 + k * 70, x + 1000, 640 + k * 70), P("#eef2f4", int(130 * amt), blur=60))

def grass(c, x0, x1, y0, y1, base="#5a7040", seed=2, n=900):
    lin_grad(c, x0, y0, x1 - x0, y1 - y0, mixc(base, "#c8d0a0", 0.15), mixc(base, "#000000", 0.35))
    rnd = random.Random(seed)
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); h = 6 + (y - y0) / (y1 - y0 + 1) * 22
        line(c, x, y, x + rnd.uniform(-5, 5), y - h, mixc(base, rnd.choice(["#000000", "#d8e0a0"]), rnd.uniform(0.05, 0.35)), 2, 200)

def wood_planks(c, x0, y0, x1, y1, base="#4a3220", vertical=True, w=70, seed=6):
    rnd = random.Random(seed)
    if vertical:
        x = x0
        while x < x1:
            cc = mixc(base, rnd.choice(["#000000", "#c89a6a"]), rnd.uniform(0.0, 0.2))
            lin_grad(c, x, y0, w, y1 - y0, mixc(cc, "#ffffff", 0.06), mixc(cc, "#000000", 0.2), vertical=False)
            for k in range(5):
                gx = x + rnd.uniform(8, w - 8)
                path = skia.Path(); path.moveTo(gx, y0)
                path.cubicTo(gx + rnd.uniform(-10, 10), y0 + (y1 - y0) * 0.33, gx + rnd.uniform(-10, 10), y0 + (y1 - y0) * 0.66, gx + rnd.uniform(-6, 6), y1)
                c.drawPath(path, P(mixc(cc, "#000000", 0.35), 90, 1.6))
            if rnd.random() < 0.35: oval(c, x + w / 2, rnd.uniform(y0 + 100, y1 - 100), 8, 14, mixc(cc, "#000000", 0.45), 160)
            line(c, x, y0, x, y1, "#140c06", 3, 200)
            x += w

def god_rays(c, x, y, ang=90, length=1300, n=5, a=40, t=0.0, colr="#fff2d0"):
    for k in range(n):
        da = (k - n / 2) * 4 + math.sin(t * 0.6 + k) * 1.5
        aa = math.radians(ang + da); w = 60 + k * 20
        x1 = x + math.cos(aa) * length; y1 = y + math.sin(aa) * length
        nx, ny = -math.sin(aa), math.cos(aa)
        path = skia.Path(); path.moveTo(x - nx * 20, y - ny * 20); path.lineTo(x + nx * 20, y + ny * 20); path.lineTo(x1 + nx * w * 2, y1 + ny * w * 2); path.lineTo(x1 - nx * w * 2, y1 - ny * w * 2); path.close()
        c.drawPath(path, P(colr, a, blur=25))

def particles(c, kind, t, n=80, seed=1, area=(-500, -300, 3500, 1400)):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    for k in range(n):
        sp = rnd.uniform(0.5, 1.5)
        if kind == "snow":
            x = x0 + (rnd.uniform(0, x1 - x0) + math.sin(t * sp + k) * 40) ; y = y0 + (rnd.uniform(0, y1 - y0) + t * 70 * sp) % (y1 - y0)
            circle(c, x, y, rnd.uniform(1.5, 5), "#ffffff", int(rnd.uniform(120, 230)))
        elif kind == "embers":
            x = x0 + rnd.uniform(0, x1 - x0) + math.sin(t * 2 * sp + k) * 30; y = y1 - (rnd.uniform(0, y1 - y0) + t * 90 * sp) % (y1 - y0)
            circle(c, x, y, rnd.uniform(2, 4.5), rnd.choice(["#ffb040", "#ff7a2a", "#ffe08a"]), int(rnd.uniform(140, 255)))
            circle(c, x, y, 10, "#ff9a3a", 40)
        else:  # dust
            x = x0 + rnd.uniform(0, x1 - x0) + math.sin(t * 0.5 * sp + k) * 30; y = y0 + rnd.uniform(0, y1 - y0) + math.cos(t * 0.4 * sp + k) * 30
            circle(c, x, y, rnd.uniform(1.5, 3.5), "#ffe8c0", int(rnd.uniform(40, 120)))

# ---- realistic Viking figure: 7-head proportions, shading, nose/brows, hands, clothing folds, beard strands
def viking(c, x, y, s=1.0, t=0.0, face=1, kind="warrior", seed=0, expr=None, sit=False, helmet=None, axe=False, shield=None, colr=None, hair=None, row=None):
    rnd = random.Random(seed)
    skin = SKIN[seed % len(SKIN)]
    hair = hair or ("#a8441e" if kind == "chief" else "#d0ccc4" if kind == "speaker" else HAIR[seed % len(HAIR)])
    colr = colr or {"thrall": "#7e786c", "monk": "#5e4226", "berserker": "#4a3222", "speaker": "#44445e", "chief": "#6e2424"}.get(kind, CLOTH[seed % len(CLOTH)])
    s *= 1.3 if kind != "boy" else 0.95
    OL = "#18140f"; ow = 2.6
    def shade_fill(path, cc, x0=-50, x1=50):
        pp = skia.Paint(AntiAlias=True)
        pp.setShader(skia.GradientShader.MakeLinear([skia.Point(x0, 0), skia.Point(x1, 0)], [col(mixc(cc, "#fff4e0", 0.16)), col(cc), col(mixc(cc, "#000000", 0.38))], [0.0, 0.4, 1.0]))
        c.drawPath(path, pp); c.drawPath(path, P(OL, 255, ow))
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if not sit: c.drawOval(skia.Rect.MakeLTRB(-60, -10, 60, 10), P("#000000", 90, blur=8))
    bob = math.sin(t * 2 + seed) * 1.5
    hip = -150 if not sit else -62
    legc = "#433a32"
    # legs
    if kind in ("monk", "woman"):
        path = skia.Path(); path.moveTo(-40, 0); path.lineTo(-30, hip - 40); path.lineTo(30, hip - 40); path.lineTo(42, 0); path.close()
        shade_fill(path, mixc(colr, "#000000", 0.08))
        for k in range(4): line(c, -20 + k * 14, hip, -26 + k * 18, -4, mixc(colr, "#000000", 0.35), 2, 150)
    elif not sit:
        for dx in (-13, 13):
            path = skia.Path(); path.moveTo(dx - 12, hip); path.lineTo(dx - 10, -14); path.lineTo(dx + 10, -14); path.lineTo(dx + 12, hip); path.close()
            shade_fill(path, legc, dx - 12, dx + 12)
            for k in range(5): line(c, dx - 10, hip + 30 + k * 22, dx + 10, hip + 40 + k * 22, "#b8a888", 3, 200)
            path = skia.Path(); path.moveTo(dx - 13, -16); path.quadTo(dx + 26, -22, dx + 26, -2); path.lineTo(dx - 13, 0); path.close()
            c.drawPath(path, P("#2e2016")); c.drawPath(path, P(OL, 255, ow))
    else:
        path = skia.Path(); path.moveTo(-14, hip - 10); path.lineTo(56, -40); path.lineTo(56, -14); path.lineTo(-14, hip + 18); path.close(); shade_fill(path, legc)
    # torso (tunic down to mid-thigh)
    top = hip - 118 + bob
    path = skia.Path(); path.moveTo(-36, hip + 34); path.lineTo(-38, top + 16); path.quadTo(0, top - 8, 38, top + 16); path.lineTo(38, hip + 34); path.quadTo(0, hip + 44, -36, hip + 34); path.close()
    shade_fill(path, colr)
    for k in range(3):  # folds
        fx = -18 + k * 16
        path = skia.Path(); path.moveTo(fx, hip - 30); path.quadTo(fx + 4, hip, fx - 2, hip + 32); c.drawPath(path, P(mixc(colr, "#000000", 0.4), 150, 2))
    if kind not in ("monk", "woman"):
        rect(c, -38, hip - 24, 76, 11, "#2a1c10"); rect(c, -6, hip - 26, 12, 15, "#b0903a")
        line(c, -38, top + 30, 38, top + 30, mixc(colr, "#000000", 0.25), 3, 120)
    if kind == "woman":
        path = skia.Path(); path.moveTo(-24, top + 26); path.lineTo(24, top + 26); path.lineTo(28, hip + 30); path.lineTo(-28, hip + 30); path.close(); shade_fill(path, mixc(colr, "#f0e8d8", 0.55))
        for bx in (-20, 20): oval(c, bx, top + 28, 10, 13, "#c89a38"); oval(c, bx - 2, top + 24, 4, 4, "#fff0b0", 200); oval(c, bx, top + 28, 10, 13, OL, stroke=2)
        for k in range(7): circle(c, -18 + k * 6, top + 44 + abs(k - 3) * 3, 3.2, ["#3a8ab0", "#d0a040", "#a03a2a"][k % 3])
    if kind == "chief":
        path = skia.Path(); path.moveTo(-44, top + 10); path.quadTo(-52, hip, -50, hip + 50); path.lineTo(-24, hip + 50); path.lineTo(-14, top + 4); path.close()
        shade_fill(path, "#284878"); circle(c, -22, top + 14, 8, "#d0a040"); circle(c, -24, top + 12, 3, "#fff0b0")
        for k in range(10): line(c, -40 + k * 8, top + 2, -42 + k * 8, top + 16, "#8a6a4a", 4)  # fur collar
    if kind == "berserker":
        path = skia.Path(); path.moveTo(-52, hip + 20); path.quadTo(-58, top, 0, top - 24); path.quadTo(58, top, 52, hip + 20); path.lineTo(32, top + 34); path.lineTo(-32, top + 34); path.close()
        shade_fill(path, "#3e2a1c")
        for k in range(40): line(c, rnd.uniform(-50, 50), rnd.uniform(top - 10, hip + 10), rnd.uniform(-50, 50) * 0.9, rnd.uniform(top, hip + 20), "#5a4030", 2, 120)
    if kind == "thrall":
        rect(c, -18, top - 6, 36, 10, "#58585a", r=5); rect(c, -18, top - 6, 36, 10, OL, r=5, stroke=2)
    if kind == "monk":
        path = skia.Path(); path.moveTo(-36, top + 6); path.quadTo(0, top + 40, 36, top + 6); c.drawPath(path, P(mixc(colr, "#000000", 0.3), 255, 6))
        line(c, -2, top + 44, -2, top + 84, "#c8a040", 4); line(c, -16, top + 56, 12, top + 56, "#c8a040", 4)
    # arms
    def arm(sx, ex, ey):
        path = skia.Path(); path.moveTo(sx - 9, top + 22); path.lineTo(ex - 8, ey); path.lineTo(ex + 8, ey); path.lineTo(sx + 9, top + 22); path.close()
        shade_fill(path, colr if kind not in ("thrall", "boy") else mixc(colr, "#000000", 0.1), sx - 10, sx + 10)
        c.drawCircle(ex, ey + 8, 9, P(mixc(skin, "#000000", 0.1))); c.drawCircle(ex, ey + 8, 9, P(OL, 255, 2))
    if row is not None:
        a = math.sin(t * 2.4 + row) * 26
        arm(-30, 70, top + 62 + a); arm(30, 80, top + 66 + a)
    else:
        arm(-38, -46, hip + 8); arm(38, 46, hip + 8)
    if axe or kind == "boy":
        line(c, 46, hip + 20, 60, top - 50, "#5a3e22", 7)
        if axe:
            path = skia.Path(); path.moveTo(56, top - 46); path.quadTo(102, top - 66, 98, top - 4); path.quadTo(78, top - 18, 60, top - 18); path.close()
            pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(56, top - 60), skia.Point(100, top)], [col("#e4e8ec"), col("#6a7078")]))
            c.drawPath(path, pg); c.drawPath(path, P(OL, 255, ow))
    # neck + head (smaller, 7-head proportions)
    hy = top - 30; hr = 27
    rect(c, -9, top - 12, 18, 16, mixc(skin, "#000000", 0.15))
    hp_ = skia.Paint(AntiAlias=True)
    hp_.setShader(skia.GradientShader.MakeRadial(skia.Point(-8, hy - 10), hr * 1.6, [col(mixc(skin, "#ffffff", 0.12)), col(skin), col(mixc(skin, "#5a2a1a", 0.35))], [0.0, 0.55, 1.0]))
    path = skia.Path(); path.moveTo(-hr, hy - 4); path.quadTo(-hr, hy - hr - 6, 0, hy - hr - 4); path.quadTo(hr + 2, hy - hr - 6, hr, hy - 2)
    path.quadTo(hr + 4, hy + 16, 10, hy + hr + 4); path.quadTo(-6, hy + hr + 6, -hr + 4, hy + 12); path.close()
    c.drawPath(path, hp_); c.drawPath(path, P(OL, 255, ow))
    # ear
    oval(c, -hr + 6, hy + 2, 6, 9, mixc(skin, "#a05a3a", 0.25)); oval(c, -hr + 6, hy + 2, 6, 9, OL, stroke=1.6)
    # hair / helmet / hood
    if kind == "monk":
        path = skia.Path(); path.moveTo(-hr - 2, hy + 2); path.quadTo(-hr, hy - 18, -6, hy - 20); path.lineTo(-10, hy - 12); path.quadTo(-hr + 6, hy - 8, -hr + 4, hy + 8); path.close(); c.drawPath(path, P(hair))
        path = skia.Path(); path.moveTo(hr, hy - 4); path.quadTo(hr, hy - 18, 10, hy - 22); path.lineTo(14, hy - 12); path.close(); c.drawPath(path, P(hair))
    elif helmet or (helmet is None and kind == "warrior" and seed % 3 == 0):
        path = skia.Path(); path.moveTo(-hr - 4, hy - 2); path.quadTo(-hr - 4, hy - hr - 18, 2, hy - hr - 18); path.quadTo(hr + 6, hy - hr - 18, hr + 4, hy - 2); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeRadial(skia.Point(-6, hy - hr - 6), 50, [col("#d8dee4"), col("#6a7280"), col("#3a4048")], [0.0, 0.5, 1.0]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, ow))
        rect(c, -hr - 4, hy - 6, 2 * hr + 8, 7, "#4a5058"); rect(c, 12, hy - 6, 8, 28, "#6a7280"); rect(c, 12, hy - 6, 8, 28, OL, stroke=1.6)
        for k in range(6): circle(c, -hr + k * 10, hy - 3, 1.6, "#c8ccd0")
    elif kind == "berserker":
        path = skia.Path(); path.moveTo(-hr - 10, hy + 20); path.quadTo(-hr - 12, hy - hr - 30, 4, hy - hr - 24); path.quadTo(hr + 16, hy - hr - 26, hr + 8, hy - 6); path.lineTo(hr - 2, hy - 12); path.quadTo(0, hy - 24, -hr + 4, hy + 4); path.close()
        shade_fill(path, "#4a3222"); circle(c, -14, hy - hr - 20, 9, "#3a2818"); circle(c, 16, hy - hr - 22, 9, "#3a2818")
    else:
        long_h = kind in ("woman", "chief", "speaker") or seed % 2 == 0
        path = skia.Path(); path.moveTo(-hr - 3, hy + (40 if long_h else 6)); path.quadTo(-hr - 6, hy - hr - 12, 2, hy - hr - 8); path.quadTo(hr + 6, hy - hr - 10, hr + 2, hy - 10)
        path.quadTo(hr - 8, hy - 24, 6, hy - 20); path.quadTo(-14, hy - 16, -hr + 6, hy - 2); path.lineTo(-hr + 4, hy + (40 if long_h else 6)); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, hy - hr - 10), skia.Point(0, hy + 40)], [col(mixc(hair, "#fff0c0", 0.25)), col(mixc(hair, "#000000", 0.3))]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, ow))
        for k in range(8): line(c, -hr + 4 + k * 6, hy - hr - 4, -hr + 2 + k * 5, hy - 8 + (30 if long_h and k < 3 else 0), mixc(hair, "#000000", 0.35), 1.4, 150)
        if kind == "woman":
            path = skia.Path(); path.moveTo(-hr - 2, hy); path.quadTo(-hr - 18, hy + 60, -hr + 2, hy + 96); path.lineTo(-hr + 12, hy + 30); path.close(); c.drawPath(path, P(mixc(hair, "#000000", 0.1)))
            for k in range(5): line(c, -hr - 6, hy + 30 + k * 13, -hr + 6, hy + 36 + k * 13, mixc(hair, "#000000", 0.35), 2)
    # face features (profile 3/4 facing +x)
    ex = 9; ey = hy - 3
    brow = mixc(hair, "#000000", 0.3) if kind not in ("monk",) else "#6a5040"
    if expr in ("angry", "shout"):
        line(c, ex - 8, ey - 12, ex + 4, ey - 7, brow, 3.4); line(c, ex + 9, ey - 7, ex + 20, ey - 12, brow, 3.4)
    elif expr in ("sad",):
        line(c, ex - 8, ey - 8, ex + 4, ey - 12, brow, 3); line(c, ex + 9, ey - 12, ex + 20, ey - 8, brow, 3)
    else:
        line(c, ex - 8, ey - 10, ex + 4, ey - 11, brow, 3); line(c, ex + 9, ey - 11, ex + 20, ey - 10, brow, 3)
    for e in (ex - 2, ex + 14):
        oval(c, e, ey, 4.2, 2.8, "#f4f0e8"); circle(c, e + 1, ey, 2.2, "#3a4a5a" if seed % 2 else "#4a3a2a"); circle(c, e + 1.6, ey - 0.6, 0.8, "#ffffff")
        line(c, e - 4, ey - 2.6, e + 4, ey - 2.6, OL, 1.4)
    # nose
    path = skia.Path(); path.moveTo(ex + 6, ey); path.quadTo(ex + 18, ey + 12, ex + 10, ey + 15); path.quadTo(ex + 6, ey + 16, ex + 4, ey + 13)
    c.drawPath(path, P(mixc(skin, "#5a2a1a", 0.45), 255, 2))
    oval(c, ex + 8, ey + 13, 2, 1.4, mixc(skin, "#3a1a10", 0.6))
    my = ey + 22
    beard = kind in ("warrior", "chief", "berserker", "speaker", "thrall") and seed % 4 != 3 or kind in ("chief", "speaker")
    if beard:
        bl = 48 if kind in ("chief", "speaker") else 28
        path = skia.Path(); path.moveTo(-hr + 6, hy + 4); path.quadTo(-10, hy + 26 + bl * 0.5, 6, hy + 22 + bl); path.quadTo(18, hy + 16 + bl, hr + 2, hy + 6)
        path.quadTo(hr - 4, my + 2, ex + 10, my - 4); path.quadTo(ex + 2, my - 7, ex - 6, my - 4); path.quadTo(-8, my, -hr + 10, hy + 2); path.close()
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, hy), skia.Point(0, hy + 30 + bl)], [col(mixc(hair, "#fff0c0", 0.15)), col(mixc(hair, "#000000", 0.3))]))
        c.drawPath(path, pg); c.drawPath(path, P(OL, 255, 2))
        for k in range(10):
            bx = -hr + 10 + k * 5.5
            line(c, bx, hy + 10 + k % 3 * 3, bx + 2, hy + 14 + bl * (0.5 + 0.5 * math.sin(k)), mixc(hair, "#000000", 0.4), 1.3, 160)
        if kind == "chief":
            for k in (0, 1): line(c, 0 + k * 10, hy + bl, 2 + k * 10, hy + bl + 22, mixc(hair, "#000000", 0.2), 5); circle(c, 2 + k * 10, hy + bl + 22, 3, "#c8a040")
    if expr in ("shout", "laugh"):
        oval(c, ex + 8, my - 2, 7, 6 if expr == "shout" else 4, "#4a1a1c")
        if expr == "laugh": rect(c, ex + 2, my - 6, 12, 3, "#f4f0e0")
    elif expr == "teeth":
        rect(c, ex - 2, my - 8, 22, 10, "#f4eedc", r=2); rect(c, ex - 2, my - 8, 22, 10, OL, r=2, stroke=1.4)
        for k in range(4): line(c, ex + k * 6, my - 6, ex + 4 + k * 6, my - 1, "#6a5a4a", 1.4)
    elif expr == "sad":
        path = skia.Path(); path.moveTo(ex + 1, my); path.quadTo(ex + 8, my - 5, ex + 15, my); c.drawPath(path, P(OL, 255, 1.8))
    else:
        line(c, ex + 2, my - 2, ex + 14, my - 2, mixc(skin, "#3a1a10", 0.6), 2)
    if kind in ("old", "speaker"): line(c, ex - 4, ey + 10, ex + 2, ey + 12, mixc(skin, "#000000", 0.3), 1.4)
    # rim light
    c.drawPath(path, P("#ffffff", 0)) 
    c.restore()
    if shield:
        sx = x + 38 * s * face; sy = y - 160 * s; r = 50 * s
        pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeRadial(skia.Point(sx - r * 0.3, sy - r * 0.3), r * 1.5, [col(mixc(shield, "#ffffff", 0.2)), col(shield), col(mixc(shield, "#000000", 0.45))], [0.0, 0.5, 1.0]))
        c.drawCircle(sx, sy, r, pg); c.drawCircle(sx, sy, r, P("#5a3a1a", 255, 5 * s)); c.drawCircle(sx, sy, r, P(OL, 255, 2 * s))
        for k in range(7): line(c, sx - r + k * r / 3.5 + r * 0.15, sy - r * 0.9 * math.sqrt(max(0, 1 - ((k / 3.5 - 1) ** 2) * 0.9)), sx - r + k * r / 3.5 + r * 0.15, sy + r * 0.9 * math.sqrt(max(0, 1 - ((k / 3.5 - 1) ** 2) * 0.9)), mixc(shield, "#000000", 0.25), 1.5 * s, 140)
        pg2 = skia.Paint(AntiAlias=True); pg2.setShader(skia.GradientShader.MakeRadial(skia.Point(sx - 4 * s, sy - 4 * s), 16 * s, [col("#e8ecf0"), col("#5a6068")]))
        c.drawCircle(sx, sy, 13 * s, pg2); c.drawCircle(sx, sy, 13 * s, P(OL, 255, 1.6 * s))

# ---- realism pass 2
def clouds(c, seed=1, y=-150, n=9, colr="#ffffff", dark="#9aa6b2", a=200, storm=False):
    rnd = random.Random(seed)
    for k in range(n):
        x = -1800 + k * 760 + rnd.uniform(-250, 250); yy = y + rnd.uniform(-160, 120); w = rnd.uniform(600, 1200)
        # flat base shadow then puffy top, stretched horizontally
        c.drawOval(skia.Rect.MakeLTRB(x - w * 0.6, yy + 10, x + w * 0.6, yy + 70), P(dark if not storm else "#3e464f", int(a * 0.55), blur=40))
        for j in range(7):
            ox = rnd.uniform(-w * 0.45, w * 0.45); oy = rnd.uniform(-50, 10); rx = rnd.uniform(140, 260); ry = rx * rnd.uniform(0.35, 0.55)
            c.drawOval(skia.Rect.MakeLTRB(x + ox - rx, yy + oy - ry, x + ox + rx, yy + oy + ry), P(colr if not storm else "#6e7884", int(a * 0.8), blur=34))
        c.drawOval(skia.Rect.MakeLTRB(x - w * 0.35, yy - 60, x + w * 0.2, yy - 20), P("#fffaf0", int(a * 0.35), blur=30))

def fire(c, x, y, t, s=1.0):
    radial(c, x, y - 80 * s, 520 * s, "#ff9a3a", 110)
    for layer, (colr, hs, ws, al) in enumerate((("#c8301a", 1.0, 1.0, 200), ("#ff6a1a", 0.8, 0.8, 220), ("#ffb030", 0.6, 0.6, 230), ("#fff0a0", 0.35, 0.35, 240))):
        for j in range(5):
            ph = t * (7 + j) + j * 1.9 + layer
            h = (150 + 50 * math.sin(ph)) * hs * s; w = (34 + 8 * math.sin(ph * 1.3)) * ws * s
            fx = x + (j - 2) * 26 * s * ws + math.sin(ph * 0.7) * 8 * s
            path = skia.Path(); path.moveTo(fx - w, y)
            path.cubicTo(fx - w * 1.1, y - h * 0.4, fx - w * 0.2 + math.sin(ph) * 12 * s, y - h * 0.7, fx + math.sin(ph * 1.7) * 16 * s, y - h)
            path.cubicTo(fx + w * 0.3, y - h * 0.6, fx + w * 1.1, y - h * 0.4, fx + w, y); path.close()
            c.drawPath(path, P(colr, al, blur=3 * s))
    for k in range(4):
        lx = x - 80 * s + k * 52 * s
        line(c, lx, y + 8, lx + 46 * s, y - 8, "#2a1408", 16 * s); line(c, lx + 6, y + 4, lx + 36 * s, y - 6, "#ff6a1a", 3 * s, 180)
    particles(c, "embers", t, 14, int(x) % 97, (x - 120 * s, y - 420 * s, x + 120 * s, y))

def tree(c, x, y, h=420, colr="#2a4a3a", snow=True):
    line(c, x, y, x, y - h * 0.95, "#2e2016", 12 + h * 0.02)
    rnd = random.Random(int(x * 7 + h))
    tiers = 9
    for k in range(tiers):
        f = k / tiers; yy = y - h * 0.12 - f * h * 0.82; w = h * 0.36 * (1 - f) + 18
        for side in (-1, 1):
            pts = [(x, yy - h * 0.05)]
            for j in range(4):
                pts.append((x + side * w * (j + 1) / 4, yy + h * 0.06 * (j + 1) / 4 + rnd.uniform(-6, 6)))
                pts.append((x + side * w * (j + 0.6) / 4, yy + h * 0.02 + rnd.uniform(-4, 4)))
            pts.append((x, yy + h * 0.04))
            poly(c, pts, mixc(colr, "#000000" if side > 0 else "#8ab0a0", 0.25 if side > 0 else 0.08))
            if snow: poly(c, [(x, yy - h * 0.05), (x + side * w * 0.9, yy + h * 0.035), (x + side * w * 0.4, yy + h * 0.0)], "#f0f4f8", 210)

def longhouse_ext(c, x, y, w=900, h=300, smoke=True, t=0.0):
    c.drawOval(skia.Rect.MakeLTRB(x - 40, y - 14, x + w + 40, y + 20), P("#000000", 80, blur=14))
    wood_planks(c, x, y - h * 0.45, x + w, y, "#5a3e24", True, 34, int(x))
    path = skia.Path(); path.moveTo(x - 40, y - h * 0.35); path.quadTo(x + w / 2, y - h * 1.35, x + w + 40, y - h * 0.35); path.close()
    pg = skia.Paint(AntiAlias=True); pg.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y - h * 1.2), skia.Point(0, y - h * 0.35)], [col("#8aa860"), col("#3e5a2e")]))
    c.drawPath(path, pg)
    rnd = random.Random(int(x))
    c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True)
    for _ in range(int(w * 1.2)):
        gx = x + rnd.uniform(-40, w + 40); gy = y - h * rnd.uniform(0.35, 1.0)
        line(c, gx, gy, gx + rnd.uniform(-4, 4), gy - rnd.uniform(6, 16), rnd.choice(["#4a6a34", "#9ab868", "#3a5228", "#a89a60"]), 2, 200)
    c.restore()
    c.drawPath(path, P("#1a1408", 255, 3))
    rect(c, x + w / 2 - 40, y - 150, 80, 150, "#1a0e06", r=6); rect(c, x + w / 2 - 40, y - 150, 80, 150, "#3a2414", r=6, stroke=6)
    if smoke:
        for k in range(6):
            ph = (t * 0.22 + k / 6) % 1
            cx_ = x + w / 2 + math.sin(ph * 6 + k) * 40 + ph * 120
            c.drawCircle(cx_, y - h * 1.0 - ph * 460, 34 + ph * 90, P("#c8c8c8", int(110 * (1 - ph)), blur=18))

def tree(c, x, y, h=420, colr="#2a4a3a", snow=True):
    c.drawOval(skia.Rect.MakeLTRB(x - h * 0.3, y - 10, x + h * 0.3, y + 14), P("#5a7090", 70, blur=10))
    line(c, x, y, x, y - h * 0.9, "#2e2016", 8 + h * 0.02)
    rnd = random.Random(int(x * 7 + h))
    tiers = 7
    for k in range(tiers):
        f = k / tiers; top = y - h * (0.22 + f * 0.75) - h * 0.14; base = y - h * (0.08 + f * 0.75); w = h * 0.32 * (1 - f * 0.85)
        for side in (-1, 1):
            pts = [(x, top)]
            n = 6
            for j in range(1, n + 1):
                fx = j / n
                pts.append((x + side * w * fx, top + (base - top) * fx + rnd.uniform(-4, 4)))
                if j < n: pts.append((x + side * w * (fx - 0.06), top + (base - top) * fx + (base - top) * 0.14))
            pts.append((x, base + (base - top) * 0.1))
            poly(c, pts, mixc(colr, "#000000", 0.28) if side > 0 else mixc(colr, "#9ac0b0", 0.06))
            if snow:
                sp = [(x, top)] + [(x + side * w * j / n, top + (base - top) * j / n - 3) for j in range(1, n + 1)] + [(x + side * w * 0.5, top + (base - top) * 0.62)]
                poly(c, sp, "#eef3f8" if side < 0 else "#c8d6e4", 220)

def draw_forest(c, t, u, p):
    nordic_sky(c)
    mountains(c, 600)
    p0 = skia.Paint(AntiAlias=True)
    p0.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, 1500)], [col("#dfe7ee"), col("#f6f8fa"), col("#c8d4e0")], [0.0, 0.4, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(-3000, 860, 6000, 2400), p0)
    for k in range(10): tree(c, -500 + k * 420, 860, 380, "#2e4a40")   # far row
    rect(c, -3000, -2000, 9000, 3000, "#d8e0e8", 50)
    for k in range(7): tree(c, -400 + k * 560 + (k % 2) * 120, 920 + (k % 3) * 20, 600 + (k % 4) * 60, "#24423a")
    for k in range(6): line(c, 500 + k * 60, 1040, 560 + k * 60, 1000, "#5a3e22", 16); circle(c, 560 + k * 60, 1000, 8, "#c8a070")
    viking(c, 1650, 1060, 0.9, t, -1, "boy", seed=4, axe=True, colr="#7a5a3a")
    kids(c, p, t, u, 1070)
    overlays(c, t, u, p)
    particles(c, "snow", t, 110, 7)

WORLDS6["forest"] = (draw_forest, FCAM6)
