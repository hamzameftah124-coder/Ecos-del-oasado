import sys, os, json, math, random, subprocess, numpy as np, skia
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ep8b"))
os.chdir(os.path.join(os.path.dirname(__file__), "..", "ep8b"))
from gfx import *
from scenes8 import WORLDS8
from story8 import J, L, BROS
from PIL import Image
D9 = os.path.join(os.path.dirname(__file__))
W, H, FPS = 1920, 1080, 30
WORDS = json.load(open(f"{D9}/align.json"))["words"]
def wt(i): return WORDS[i]["s"]
def find(w, after=0.0):
    for x in WORDS:
        if x["s"] >= after and x["w"].lower().strip(",.?!").startswith(w.lower()): return x["s"]
    raise KeyError(w)
DUR = WORDS[-1]["e"] + 1.2
LON0, LON1, LAT0, LAT1, WPX, HPX = [float(v) for v in open(f"{D9}/mapinfo.txt").read().split()]
def ll(lon, lat): return ((lon - LON0) / (LON1 - LON0) * WPX, (LAT1 - lat) / (LAT1 - LAT0) * HPX)
def load_img(p):
    a = np.array(Image.open(p).convert("RGBA"))
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)
MAP = load_img(f"{D9}/map.png")
SHIP = load_img(f"{D9}/ship.png")
USERMAP = load_img("/home/user/Ecos-del-oasado/videos/ep09/img/map_sicilia.png")
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
FB = FONT_BLACK
RED = "#E02424"; BLK = "#111111"
# infection field (quarter res)
land = np.load(f"{D9}/land.npy")[::4, ::4]
hh, ww = land.shape
yy, xx = np.mgrid[0:hh, 0:ww]
mx, my = [v / 4 for v in ll(15.55, 38.19)]
rng = np.random.default_rng(3)
from scipy import ndimage
noise = ndimage.gaussian_filter(rng.standard_normal((hh, ww)), 18); noise /= noise.std()
dist = np.hypot(xx - mx, (yy - my) * 1.1) * (1 + 0.18 * noise)
lat_of = LAT1 - yy / hh * (LAT1 - LAT0); lon_of = LON0 + xx / ww * (LON1 - LON0)
okreg = land & (lat_of > 35.5) & (lon_of < 46)
DMAX = np.percentile(dist[okreg], 97)

def red_layer(r):
    a = np.zeros((hh, ww, 4), np.uint8)
    m = okreg & (dist < r)
    edge = okreg & (dist >= r) & (dist < r + 12)
    a[m] = (232, 48, 48, 240); a[edge] = (120, 0, 0, 255)
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)

def cam(c, cx, cy, zw):
    s = W / zw; c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy); return s

def label(c, s, x, y, size, color="#ffffff", stroke=BLK, sw=None, a=255, align="center"):
    text(c, s, x, y, size, color, align=align, stroke=sw if sw is not None else size * 0.16, stroke_color=stroke, a=a)

def pop(t, t0, d=0.35): return back_out(clamp((t - t0) / d))

def card(c, x, y, w, h, title, icon, k, t):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rect(c, -w / 2 + 8, -h / 2 + 10, w, h, "#000000", 90, r=26)
    rect(c, -w / 2, -h / 2, w, h, "#ffffff", r=26); rect(c, -w / 2, -h / 2, w, h, BLK, r=26, stroke=6)
    icon(c, 0, -28, t)
    text(c, title, 0, h / 2 - 34, 46, BLK)
    c.restore()

def ic_silk(c, x, y, t):
    rect(c, x - 70, y - 40, 140, 80, "#8e3fd1", r=40); rect(c, x - 70, y - 40, 140, 80, BLK, r=40, stroke=5)
    oval(c, x + 70, y, 22, 40, "#b77de8"); oval(c, x + 70, y, 22, 40, BLK, stroke=5)
    path = skia.Path(); path.moveTo(x - 60, y + 30); path.cubicTo(x - 40, y + 80, x + 10, y + 50, x + 30, y + 75)
    c.drawPath(path, P("#8e3fd1", 255, 16)); c.drawPath(path, P(BLK, 255, 4))
def ic_spice(c, x, y, t):
    poly(c, [(x - 60, y + 45), (x - 45, y - 30), (x + 45, y - 30), (x + 60, y + 45)], "#c9a26b"); poly(c, [(x - 60, y + 45), (x - 45, y - 30), (x + 45, y - 30), (x + 60, y + 45)], BLK, stroke=5)
    oval(c, x, y - 32, 46, 16, "#e8731c"); oval(c, x, y - 32, 46, 16, BLK, stroke=4)
    for k in range(6): circle(c, x - 25 + k * 10, y - 46 + (k % 2) * 6, 7, "#c0392b")
def ic_news(c, x, y, t):
    rect(c, x - 55, y - 50, 110, 100, "#f6e7c1", r=6); rect(c, x - 55, y - 50, 110, 100, BLK, r=6, stroke=5)
    for k in range(4): line(c, x - 35, y - 25 + k * 18, x + 35, y - 25 + k * 18, "#6b5a3a", 5)
    circle(c, x + 35, y + 38, 18, RED); circle(c, x + 35, y + 38, 18, BLK, stroke=4)

def ship(c, x, y, s, flip=False, a=255, rock=0.0):
    c.save(); c.translate(x, y); c.rotate(rock); c.scale(-s if flip else s, s)
    pnt = skia.Paint(AntiAlias=True); pnt.setAlphaf(a / 255)
    c.drawImageRect(SHIP, skia.Rect.MakeXYWH(-230, -470, 460, 485), SAMP, pnt)
    c.restore()

ROUTE = [(35.3, 44.9), (32.5, 43.6), (29.6, 41.6), (28.9, 41.0), (27.0, 40.6), (26.3, 40.1), (25.4, 38.6), (24.6, 37.0), (22.8, 36.1), (20.5, 36.8), (17.8, 37.6), (15.75, 38.15)]
RPTS = [ll(*p) for p in ROUTE]
def route_path(u):
    segs = [math.dist(RPTS[i], RPTS[i + 1]) for i in range(len(RPTS) - 1)]; tot = sum(segs); goal = tot * u
    path = skia.Path(); path.moveTo(*RPTS[0]); acc = 0; end = RPTS[0]; ang = 0
    for i, sl in enumerate(segs):
        a, b = RPTS[i], RPTS[i + 1]
        if acc + sl >= goal:
            f = (goal - acc) / sl; end = (lerp(a[0], b[0], f), lerp(a[1], b[1], f)); path.lineTo(*end); ang = math.atan2(b[1] - a[1], b[0] - a[0]); break
        path.lineTo(*b); acc += sl; end = b; ang = math.atan2(b[1] - a[1], b[0] - a[0])
    return path, end, ang

def arrowhead(c, x, y, ang, s, color=BLK):
    pts = [(x + math.cos(ang) * s, y + math.sin(ang) * s), (x + math.cos(ang + 2.5) * s, y + math.sin(ang + 2.5) * s), (x + math.cos(ang - 2.5) * s, y + math.sin(ang - 2.5) * s)]
    poly(c, pts, color)

def dot(c, x, y, r, t):
    ph = (t * 1.2) % 1
    c.drawCircle(x, y, r * (1 + ph * 2.2), P(RED, int(200 * (1 - ph)), r * 0.35))
    circle(c, x, y, r, RED); circle(c, x, y, r, "#ffffff", stroke=r * 0.3)

# ---------------- shots
T_B = find("The", 6.0); T_C = find("But", 11.0); T_D = find("The", 22.8); T_E = find("And", 29.0); T_F = find("And", 34.0)

def shot_map_route(c, T):
    t = T; u = clamp(t / T_B)
    msx, msy = ll(15.55, 38.19)
    zw = lerp(3000, 1150, ease(clamp((t - 2.2) / (T_B - 2.2))))
    cx = lerp(2650, msx + 120, ease(clamp((t - 1.5) / (T_B - 1.0)))); cy = lerp(2650, msy - 40, ease(clamp((t - 1.5) / (T_B - 1.0))))
    c.save(); s = cam(c, cx, cy, zw)
    c.drawImage(MAP, 0, 0, SAMP)
    ru = ease(clamp((t - 2.6) / (find("Messina") + 0.3 - 2.6)))
    if ru > 0:
        path, end, ang = route_path(ru)
        dp = P(BLK, 255, 9 / s * 1.6); dp.setPathEffect(skia.DashPathEffect.Make([30 / s * 1.6, 20 / s * 1.6], -t * 60))
        c.drawPath(path, dp)
        arrowhead(c, end[0], end[1], ang, 26 / s * 1.6)
        ship(c, end[0], end[1] - 6 / s, 0.16 / s * 1.6, flip=math.cos(ang) < 0, rock=math.sin(t * 3) * 3)
    sx, sy = ll(35.3, 44.9)
    if t > 2.4:
        k = pop(t, 2.4)
        c.save(); c.translate(sx, sy); c.scale(k, k); label(c, "THE EAST", 0, -60 / s, 44 / s, "#ffffff"); c.restore()
    if t > find("Messina") - 0.1:
        dot(c, msx, msy, 14 / s, t)
        k = pop(t, find("Messina") - 0.1)
        c.save(); c.translate(msx, msy); c.scale(k, k); label(c, "Messina", 0, -40 / s, 58 / s, BLK, stroke="#ffffff", sw=0); c.restore()
    if t > find("Sicily"):
        k = pop(t, find("Sicily")); sx2, sy2 = ll(13.6, 37.0)
        c.save(); c.translate(sx2, sy2 + 40 / s); c.scale(k, k); label(c, "SICILY", 0, 0, 40 / s, "#ffffff"); c.restore()
    c.restore()
    k = pop(t, 0.15, 0.45)
    if k > 0:
        c.save(); c.translate(150, 190); c.scale(k, k)
        label(c, "OCTOBER", 0, -10, 64, "#ffffff", align="left"); label(c, "1347", 0, 120, 150, RED, align="left", sw=22)
        c.restore()

def shot_usermap(c, T):
    t = T - T_B; d = T_C - T_B; u = t / d
    z = lerp(1.0, 1.18, ease(u))
    c.save(); c.translate(1680, 920); c.scale(z, z); c.translate(-1680, -920)
    c.drawImageRect(USERMAP, skia.Rect.MakeWH(W, H), SAMP); c.restore()
    for i, (w, ttl, ic) in enumerate([("silk", "SILK", ic_silk), ("spices", "SPICES", ic_spice), ("news", "NEWS", ic_news)]):
        card(c, 640 + i * 330, 230, 280, 250, ttl, ic, pop(T, find(w, T_B) - 0.05), t)

def shot_deck(c, T):
    t = T - T_C; d = T_D - T_C; u = t / d
    z = lerp(1.0, 1.12, ease(u))
    c.save(); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    lin_grad(c, 0, 0, W, 620, "#0b1430", "#1d2c52")
    for i in range(40):
        rr = random.Random(i); circle(c, rr.uniform(0, W), rr.uniform(0, 450), rr.uniform(1, 3), "#ffffff", int(rr.uniform(80, 200)))
    circle(c, 1580, 150, 60, "#f4efd8"); radial(c, 1580, 150, 220, "#f4efd8", 50)
    # sea line + railing
    rect(c, 0, 560, W, 80, "#0d1a33")
    poly(c, [(0, 640), (W, 640), (W, H), (0, H)], "#5a3d24")
    for k in range(12):
        y0 = 640 + k * 40 + k * k * 2.2
        line(c, 0, y0, W, y0, "#3d2814", 4)
    rect(c, 0, 600, W, 26, "#4a3018"); rect(c, 0, 600, W, 26, BLK, stroke=4)
    for k in range(13): rect(c, 40 + k * 150, 600, 16, 60, "#4a3018"); 
    rect(c, 930, -50, 60, 700, "#6b4a2a"); rect(c, 930, -50, 60, 700, BLK, stroke=5)
    # lantern
    sw = math.sin(t * 1.6) * 10
    c.save(); c.translate(960, 300); c.rotate(sw)
    line(c, 0, 0, 0, 70, BLK, 4); rect(c, -26, 70, 52, 70, "#2a2a2a", r=6); rect(c, -18, 80, 36, 50, "#ffcf6a", r=4)
    c.restore()
    radial(c, 960 + sw * 4, 410, 520, "#ffb347", 70)
    # sailors lying under blankets
    rng = random.Random(7)
    for i, (x, y, sc_, fl, alive) in enumerate([(330, 760, 1.35, 1, False), (760, 860, 1.6, -1, True), (1330, 780, 1.4, 1, True), (1700, 930, 1.6, -1, False)]):
        c.save(); c.translate(x, y); c.scale(sc_ * fl, sc_)
        cough = alive and i == 1 and t > find("coughing", T_C) - T_C - 0.2
        lift = (abs(math.sin(t * 9)) * 10 if cough else 0)
        breath = math.sin(t * 2 + i) * 3 if alive else 0
        oval(c, 20, 22, 190, 22, "#000000", 90)
        path = skia.Path(); path.moveTo(-150, 20); path.cubicTo(-140, -50 - breath, 120, -60 - breath, 170, 10); path.lineTo(170, 25); path.lineTo(-150, 25); path.close()
        c.drawPath(path, P(["#7a6a55", "#6a5a4a", "#837055", "#5e5246"][i])); c.drawPath(path, P(BLK, 255, 5))
        for k in range(3): line(c, -100 + k * 80, -20 - breath, -80 + k * 80, 18, "#4a3f33", 4)
        # head
        hx, hy = -175, -10 - lift
        circle(c, hx, hy, 40, "#d8c3a0" if alive else "#b9b4a0"); circle(c, hx, hy, 40, BLK, stroke=5)
        c.drawArc(skia.Rect.MakeXYWH(hx - 42, hy - 44, 84, 60), 180, 180, True, P("#9b2b2b")); 
        if alive:
            line(c, hx - 18, hy + 2, hx - 6, hy + 2, BLK, 4); line(c, hx + 6, hy + 2, hx + 18, hy + 2, BLK, 4)
            circle(c, hx + 22, hy + 30, 9, "#2a1a1a")  # swelling
            if t > find("fever", T_C) - T_C:
                for k in range(2): circle(c, hx - 30 + k * 50, hy - 20 + ((t * 40 + k * 20) % 30), 5, "#8fd3ff")
        else:
            line(c, hx - 18, hy, hx - 6, hy + 4, BLK, 4); line(c, hx + 6, hy + 4, hx + 18, hy, BLK, 4)
        if cough and (t * 3) % 1 < 0.6:
            for k in range(3): c.drawCircle(hx - 60 - k * 26, hy + 10 - k * 8, 10 + k * 4, P("#ffffff", 150 - k * 40))
        c.restore()
    c.restore()
    rect(c, 0, 0, W, H, "#000020", 60)
    tags = [("black", "BLACK SWELLINGS"), ("fever", "FEVER"), ("coughing", "COUGHING")]
    for i, (w, s) in enumerate(tags):
        k = pop(T, find(w, T_C) - 0.05)
        if k > 0:
            c.save(); c.translate(1480, 300 + i * 130); c.scale(k, k)
            tw = measure(s, 54) + 70
            rect(c, -tw / 2 + 6, -48, tw, 92, "#000000", 120, r=18); rect(c, -tw / 2, -54, tw, 92, "#ffffff", r=18); rect(c, -tw / 2, -54, tw, 92, BLK, r=18, stroke=6)
            text(c, s, 0, 12, 54, RED if i == 0 else BLK); c.restore()
    if T > find("dead", T_C) - 0.05 and T < find("The", find("dead", T_C)) + 0.1:
        k = pop(T, find("dead", T_C) - 0.05)
        c.save(); c.translate(W / 2, 170); c.scale(k, k); label(c, "MOST OF THEM: DEAD", 0, 0, 80, "#ffffff"); c.restore()

def rat(c, x, y, s, t, ph):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = math.sin(t * 22 + ph) * 3
    oval(c, 0, -14 + b, 34, 16, "#141414"); circle(c, 30, -18 + b, 12, "#141414"); poly(c, [(36, -24 + b), (58, -16 + b), (38, -10 + b)], "#141414")
    circle(c, 26, -30 + b, 6, "#141414"); circle(c, 40, -20 + b, 2.5, "#ff4040")
    path = skia.Path(); path.moveTo(-32, -12 + b); path.quadTo(-70, -30 - b * 2, -95, -8); c.drawPath(path, P("#141414", 255, 4))
    for k in (-14, 14): line(c, k, -2 + b, k + math.sin(t * 22 + ph + k) * 6, 2, "#141414", 4)
    c.restore()

def shot_harbour(c, T):
    t = T - T_D; d = T_E - T_D
    flash = 0
    tl = find("late", T_D) - T_D
    if 0 < t - tl < 0.35: flash = 1 - (t - tl) / 0.35
    lin_grad(c, 0, 0, W, 560, mixc("#2d333d", "#cfd6e6", flash), "#4a5260")
    for i in range(6):
        rr = random.Random(i); x = (rr.uniform(-200, W) + t * 25 * rr.uniform(0.5, 1.5)) % (W + 600) - 300
        oval(c, x, rr.uniform(60, 300), rr.uniform(200, 380), rr.uniform(50, 90), "#232831", 230)
    if flash > 0:
        path = skia.Path(); path.moveTo(400, 0); path.lineTo(360, 140); path.lineTo(410, 150); path.lineTo(340, 360)
        c.drawPath(path, P("#ffffff", int(255 * flash), 8))
    rect(c, 0, 520, W, 560, "#1f3a4a")
    for k in range(14):
        yy = 540 + k * 26; ph = t * 1.5 + k
        path = skia.Path(); path.moveTo(0, yy)
        for x in range(0, W + 80, 80): path.lineTo(x, yy + math.sin(ph + x * 0.01) * 5)
        c.drawPath(path, P("#2f5468", 160, 3))
    u = ease(clamp(t / (d * 0.95)))
    for i, (x0, sc0) in enumerate([(700, 0.62), (1150, 0.5), (420, 0.42)]):
        x = x0 + u * 160 * (1 + i * 0.3); sc_ = sc0 * lerp(1.0, 0.45, u); y = 600 - u * 40
        ship(c, x, y, sc_, flip=False, a=int(255 * lerp(1, 0.75, u)), rock=math.sin(t * 1.8 + i) * 2.5)
    rect(c, 0, 520, W, 560, "#1f3a4a", int(60 * u))
    # dock
    poly(c, [(0, 800), (W, 760), (W, H), (0, H)], "#6b4e32"); line(c, 0, 800, W, 760, BLK, 6)
    for k in range(1, 7): line(c, 0, 800 + k * 45, W, 760 + k * 50, "#4d3622", 4)
    rect(c, 140, 640, 46, 180, "#4d3622"); rect(c, 140, 640, 46, 180, BLK, stroke=5)
    path = skia.Path(); path.moveTo(163, 660); path.quadTo(500, 700, 760, 560); c.drawPath(path, P("#c9b48a", 255, 7))
    ts = find("Something", T_D) - T_D
    if t > ts:
        for i in range(5):
            tt = t - ts - i * 0.22
            if tt < 0: continue
            if tt < 0.9:  # on rope
                f = tt / 0.9; x = lerp(700, 200, f); y = lerp(580, 670, f) + math.sin(f * 3.1) * 25
            else:
                f = tt - 0.9; x = 200 + f * 520 + i * 30; y = 830 + i * 22 + f * 30
            rat(c, x, y, 1.0 + 0.1 * (i % 2), T, i)
    # rain
    rr = random.Random(9)
    for k in range(160):
        x = (rr.uniform(0, W) + T * 300) % W; y = (rr.uniform(0, H) + T * 1500) % H
        line(c, x, y, x - 8, y + 30, "#c8d4e0", 1.5, 120)
    rect(c, 0, 0, W, H, "#ffffff", int(120 * flash))
    k = pop(T, find("leave", T_D) - 0.1)
    if k > 0 and t < tl - 0.1:
        c.save(); c.translate(W / 2, 170); c.scale(k, k); label(c, "\"LEAVE!\"", 0, 0, 96, "#ffffff"); c.restore()
    k = pop(T, find("late", T_D) - 0.1)
    if k > 0 and t < ts:
        c.save(); c.translate(W / 2, 170); c.scale(k, k); label(c, "TOO LATE", 0, 0, 110, RED, sw=20); c.restore()

def person_icon(c, x, y, s, colr):
    circle(c, x, y - 70 * s, 26 * s, colr); circle(c, x, y - 70 * s, 26 * s, BLK, stroke=5)
    path = skia.Path(); path.moveTo(x - 45 * s, y + 30 * s); path.cubicTo(x - 45 * s, y - 40 * s, x + 45 * s, y - 40 * s, x + 45 * s, y + 30 * s); path.close()
    c.drawPath(path, P(colr)); c.drawPath(path, P(BLK, 255, 5))

def shot_spread(c, T):
    t = T - T_E; d = T_F - T_E
    msx, msy = ll(15.55, 38.19)
    zw = lerp(1600, 3600, ease(clamp(t / 1.6)))
    cx = lerp(msx, 1850, ease(clamp(t / 1.6))); cy = lerp(msy, 1700, ease(clamp(t / 1.6)))
    c.save(); s = cam(c, cx, cy, zw)
    c.drawImage(MAP, 0, 0, SAMP)
    r = DMAX * ease(clamp((t - 0.4) / (d - 1.6)))
    if r > 0:
        c.drawImageRect(red_layer(r), skia.Rect.MakeWH(WPX, HPX), SAMP)
    dot(c, msx, msy, 14 / s, T)
    c.restore()
    yr = 1347 + int(5 * clamp((t - 0.4) / (d - 1.6)))
    label(c, str(yr), 160, 200, 140, "#ffffff", align="left", sw=22)
    k = pop(T, find("one", T_E) - 0.05)
    if k > 0:
        c.save(); c.translate(W - 380, H - 250); c.scale(k, k)
        rect(c, -300, -170, 600, 330, "#ffffff", r=30); rect(c, -300, -170, 600, 330, BLK, r=30, stroke=7)
        for i in range(3):
            dead = i == 1 and T > find("three", T_E)
            person_icon(c, -170 + i * 170, 40, 1.0, "#9a9a9a" if dead else "#00BF63")
            if dead:
                line(c, -50 + 0, -90, 50, 60, RED, 14); line(c, 50, -90, -50, 60, RED, 14)
        text(c, "1 IN 3 DIED", 0, 140, 56, RED)
        c.restore()

PCAM = WORLDS8["plague"][1]
def shot_street(c, T):
    t = T - T_F; d = DUR - T_F; u = clamp(t / d)
    fn, cams = WORLDS8["plague"]
    b0 = (1300, 760, 1700, 960); b1 = (1130, 900, 820, 560)
    cx, cy, bw, bh = [lerp(a, b, ease(u)) for a, b in zip(b0, b1)]
    glow = T > find("glowed", T_F) - 0.1
    e1 = "shock" if T < find("Javier", find("glowed", T_F)) else "scared"
    p = dict(chars=[J(1050, expr=e1, hammer=True), L(1200, expr="scared", face=-1)], fx=[("rings", 1500, 300, "#ffe28a")] if T > find("bells", T_F) - 0.3 else [])
    c.save(); s = min(W / bw, H / bh); c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy)
    fn(c, t, u, p)
    if glow:
        g = 0.5 + 0.5 * math.sin(T * 10)
        radial(c, 1110, 900, 220, "#7fe0ff", int(140 * g))
    c.restore()
    if T < find("After", T_F):
        k = pop(T, T_F + 0.1)
        c.save(); c.translate(W / 2, 180); c.scale(k, k); label(c, "MEANWHILE...", 0, 0, 90, "#ffffff"); c.restore()

SHOTS = [(0, shot_map_route), (T_B, shot_usermap), (T_C, shot_deck), (T_D, shot_harbour), (T_E, shot_spread), (T_F, shot_street)]

# subtitles: chunks of up to 5 words split on punctuation
CH = []; cur = []
for w in WORDS:
    cur.append(w)
    if len(cur) >= 5 or w["w"][-1] in ",.?!": CH.append(cur); cur = []
if cur: CH.append(cur)
def subs(c, T):
    for ch in CH:
        if ch[0]["s"] - 0.05 <= T < ch[-1]["e"] + 0.15:
            s = " ".join(w["w"] for w in ch)
            text(c, s, W / 2, H - 70, 50, "#ffffff", stroke=12, stroke_color=BLK)
            break

def frame(c, T):
    idx = max(i for i, (t0, _) in enumerate(SHOTS) if T >= t0)
    c.clear(col("#000000"))
    SHOTS[idx][1](c, T)
    t0 = SHOTS[idx][0]
    if idx > 0 and T - t0 < 0.25: rect(c, 0, 0, W, H, "#000000", int(255 * (1 - (T - t0) / 0.25)))
    subs(c, T)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        for T in [float(x) for x in sys.argv[2].split(",")]:
            srf = skia.Surface(W, H)
            with srf as c: frame(c, T)
            srf.makeImageSnapshot().save(f"{D9}/st_{T:05.1f}.png", skia.kPNG)
    else:
        a, b, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        srf = skia.Surface(W, H)
        for i in range(int(round(a * FPS)), int(round(b * FPS))):
            with srf as c: frame(c, i / FPS)
            ff.stdin.write(srf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        ff.stdin.close(); ff.wait()
