# EP09 Black Death - shared helpers, maps, schemas and flat 2D scenes (Canva-like style)
import sys, os, json, math, random, numpy as np, skia
HERE = os.path.dirname(os.path.abspath(__file__))
EP8 = os.path.join(HERE, "..", "ep8b")
sys.path.insert(0, EP8)
_cwd = os.getcwd(); os.chdir(EP8)
from gfx import *
from scenes6 import viking, fire, cow
from scenes8 import WORLDS8, eg
from story8 import J, L
os.chdir(_cwd)
from PIL import Image
from scipy import ndimage

W, H, FPS = 1920, 1080, 30
RED = "#E02424"; BLK = "#111111"; SEA = "#38B6FF"; LAND = "#00BF63"; WHITE = "#ffffff"
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

def load_img(p):
    a = np.array(Image.open(p).convert("RGBA"))
    return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)
SHIP = load_img(os.path.join(HERE, "..", "ep9t", "ship.png"))
USERMAP = load_img("/home/user/Ecos-del-oasado/videos/ep09/img/map_sicilia.png")

# ---------------------------------------------------------------- word timing
WORDS = json.load(open(os.path.join(HERE, "align.json")))["words"]
NPARA = max(w["para"] for w in WORDS) + 1
PW = [[w for w in WORDS if w["para"] == i] for i in range(NPARA)]
def wt(pi, key, default=None):
    """time of first word in paragraph pi starting with key; 'key#2' = 2nd occurrence"""
    if isinstance(key, (int, float)): return PW[pi][0]["s"] + key
    off = 0.0
    if "+" in key: key, o = key.split("+"); off = float(o)
    n = 1
    if "#" in key: key, n = key.split("#"); n = int(n)
    k = 0
    for w in PW[pi]:
        if w["w"].lower().strip(",.?!\"'():;").startswith(key.lower()):
            k += 1
            if k == n: return w["s"] + off
    if default is not None: return default
    raise KeyError((pi, key))

# ---------------------------------------------------------------- small helpers
def pop(T, t0, d=0.35): return back_out(clamp((T - t0) / d)) if T >= t0 else 0.0
def fade(T, t0, d=0.4): return clamp((T - t0) / d)
def label(c, s, x, y, size, color=WHITE, stroke=BLK, sw=None, a=255, align="center"):
    text(c, s, x, y, size, color, align=align, stroke=sw if sw is not None else size * 0.16, stroke_color=stroke, a=a)

def tag(c, s, x, y, size=54, color=BLK, k=1.0, bg=WHITE):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    tw = measure(s, size) + size * 1.2; hh = size * 1.7
    rect(c, -tw / 2 + 7, -hh / 2 + 9, tw, hh, "#000000", 110, r=hh * 0.3)
    rect(c, -tw / 2, -hh / 2, tw, hh, bg, r=hh * 0.3); rect(c, -tw / 2, -hh / 2, tw, hh, BLK, r=hh * 0.3, stroke=6)
    text(c, s, 0, size * 0.36, size, color); c.restore()

def card(c, x, y, w, h, title, icon, k, t, tcol=BLK, sub=None):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    rect(c, -w / 2 + 8, -h / 2 + 10, w, h, "#000000", 90, r=26)
    rect(c, -w / 2, -h / 2, w, h, WHITE, r=26); rect(c, -w / 2, -h / 2, w, h, BLK, r=26, stroke=6)
    if icon: icon(c, 0, -h * 0.12, t)
    text(c, title, 0, h / 2 - 34 - (40 if sub else 0), 44, tcol)
    if sub: text(c, sub, 0, h / 2 - 30, 34, "#555555", font=FONT_BOLD)
    c.restore()

def big_x(c, x, y, s, k):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(k, k)
    line(c, -s, -s, s, s, BLK, 34); line(c, s, -s, -s, s, BLK, 34)
    line(c, -s, -s, s, s, RED, 22); line(c, s, -s, -s, s, RED, 22); c.restore()

def arrowhead(c, x, y, ang, s, color=BLK):
    pts = [(x + math.cos(ang) * s, y + math.sin(ang) * s), (x + math.cos(ang + 2.5) * s, y + math.sin(ang + 2.5) * s), (x + math.cos(ang - 2.5) * s, y + math.sin(ang - 2.5) * s)]
    poly(c, pts, color)

def draw_arrow(c, pts, u, color=BLK, w=12, head=34, dash=None, T=0):
    """polyline arrow drawn up to fraction u"""
    if u <= 0: return None
    segs = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(segs); goal = tot * clamp(u)
    path = skia.Path(); path.moveTo(*pts[0]); acc = 0; end = pts[0]; ang = 0
    for i, sl in enumerate(segs):
        a, b = pts[i], pts[i + 1]; ang = math.atan2(b[1] - a[1], b[0] - a[0])
        if acc + sl >= goal:
            f = (goal - acc) / max(sl, 1e-6); end = (lerp(a[0], b[0], f), lerp(a[1], b[1], f)); path.lineTo(*end); break
        path.lineTo(*b); acc += sl; end = b
    pnt = P(color, 255, w)
    if dash: pnt.setPathEffect(skia.DashPathEffect.Make([dash, dash * 0.7], -T * 60))
    c.drawPath(path, pnt)
    if head: arrowhead(c, end[0], end[1], ang, head, color)
    return end, ang

def curve_pts(a, b, bend=0.25, n=24):
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; dx, dy = b[0] - a[0], b[1] - a[1]
    cx, cy = mx - dy * bend, my + dx * bend
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]) for t in np.linspace(0, 1, n)]

def dot(c, x, y, r, T, color=RED):
    ph = (T * 1.2) % 1
    c.drawCircle(x, y, r * (1 + ph * 2.2), P(color, int(200 * (1 - ph)), r * 0.35))
    circle(c, x, y, r, color); circle(c, x, y, r, WHITE, stroke=r * 0.3)

def ship(c, x, y, s, flip=False, a=255, rock=0.0):
    c.save(); c.translate(x, y); c.rotate(rock); c.scale(-s if flip else s, s)
    pnt = skia.Paint(AntiAlias=True); pnt.setAlphaf(a / 255)
    c.drawImageRect(SHIP, skia.Rect.MakeXYWH(-230, -470, 460, 485), SAMP, pnt)
    c.restore()

def rat(c, x, y, s, t, ph=0, face=1, run=True):
    c.save(); c.translate(x, y); c.scale(s * face, s)
    b = math.sin(t * 22 + ph) * 3 if run else 0
    oval(c, 0, -14 + b, 34, 16, "#141414"); circle(c, 30, -18 + b, 12, "#141414"); poly(c, [(36, -24 + b), (58, -16 + b), (38, -10 + b)], "#141414")
    circle(c, 26, -30 + b, 6, "#3a3a3a"); circle(c, 40, -20 + b, 2.5, "#ff4040")
    path = skia.Path(); path.moveTo(-32, -12 + b); path.quadTo(-70, -30 - b * 2, -95, -8); c.drawPath(path, P("#141414", 255, 4))
    for k in (-14, 14): line(c, k, -2 + b, k + (math.sin(t * 22 + ph + k) * 6 if run else 0), 2, "#141414", 4)
    c.restore()

def flea(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, 0, 0, 40, 30, "#7a3a1a"); oval(c, 0, 0, 40, 30, BLK, stroke=5)
    circle(c, 38, -6, 14, "#7a3a1a"); circle(c, 38, -6, 14, BLK, stroke=4); circle(c, 44, -10, 3, WHITE)
    line(c, 50, 0, 70, 14, BLK, 4)
    for k, dx in enumerate((-24, -4, 16)):
        j = math.sin(t * 8 + k) * 4
        line(c, dx, 22, dx - 18, 52 + j, BLK, 5); line(c, dx - 18, 52 + j, dx - 30, 60 + j, BLK, 5)
    c.restore()

def marmot(c, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    oval(c, 0, -60, 52, 66, "#b07a3a"); oval(c, 0, -60, 52, 66, BLK, stroke=5)
    oval(c, 0, -40, 30, 40, "#e0b878")
    circle(c, 0, -140, 38, "#b07a3a"); circle(c, 0, -140, 38, BLK, stroke=5)
    circle(c, -14, -148, 5, BLK); circle(c, 14, -148, 5, BLK); oval(c, 0, -130, 10, 7, "#3a2210")
    circle(c, -30, -170, 10, "#8a5a2a"); circle(c, 30, -170, 10, "#8a5a2a")
    c.restore()

def person_icon(c, x, y, s, colr, a=255):
    circle(c, x, y - 70 * s, 26 * s, colr, a); circle(c, x, y - 70 * s, 26 * s, BLK, a, stroke=5 * s)
    path = skia.Path(); path.moveTo(x - 45 * s, y + 30 * s); path.cubicTo(x - 45 * s, y - 40 * s, x + 45 * s, y - 40 * s, x + 45 * s, y + 30 * s); path.close()
    c.drawPath(path, P(colr, a)); c.drawPath(path, P(BLK, a, 5 * s))

def coin(c, x, y, r):
    circle(c, x, y, r, "#ffc93a"); circle(c, x, y, r, BLK, stroke=5); circle(c, x, y, r * 0.65, "#e0a820", stroke=4)

def sky(c, top, bot, h=H):
    lin_grad(c, 0, 0, W, h, top, bot)

def stars(c, n=60, seed=1, ymax=500):
    rr = random.Random(seed)
    for i in range(n): circle(c, rr.uniform(0, W), rr.uniform(0, ymax), rr.uniform(1, 3), WHITE, int(rr.uniform(80, 220)))

def rain(c, T, n=160, a=120):
    rr = random.Random(9)
    for k in range(n):
        x = (rr.uniform(0, W) + T * 300) % W; y = (rr.uniform(0, H) + T * 1500) % H
        line(c, x, y, x - 8, y + 30, "#c8d4e0", 1.5, a)

def smoke(c, x, y, T, s=1.0, colr="#3a3a40", a=170):
    for k in range(9):
        ph = (T * 0.25 + k / 9) % 1
        circle(c, x + math.sin(k * 1.7 + T * 0.5) * 40 * s + ph * 120 * s, y - ph * 600 * s, (40 + ph * 120) * s, colr, int(a * (1 - ph)))

def torch(c, x, y, T, s=1.0):
    line(c, x, y, x, y + 120 * s, "#5a3a1a", 12 * s)
    for j in range(4):
        fl = (50 + 18 * math.sin(T * 11 + j * 2)) * s
        poly(c, [(x - 20 * s + j * 12 * s, y), (x - 10 * s + j * 12 * s, y - fl), (x + j * 12 * s, y)], ["#ff8a2a", "#ffc23a", "#ff6a2a", "#ffd86a"][j])
    radial(c, x, y - 20 * s, 160 * s, "#ffb040", 70)

def pitchfork(c, x, y, s=1.0):
    line(c, x, y + 160 * s, x, y - 40 * s, "#6a4a2a", 10 * s)
    line(c, x - 26 * s, y - 40 * s, x + 26 * s, y - 40 * s, "#555555", 8 * s)
    for dx in (-26, 0, 26): line(c, x + dx * s, y - 40 * s, x + dx * s, y - 100 * s, "#555555", 7 * s)

def cross_staff(c, x, y, s=1.0):
    line(c, x, y + 160 * s, x, y - 160 * s, "#5a3a1a", 12 * s); line(c, x - 50 * s, y - 100 * s, x + 50 * s, y - 100 * s, "#5a3a1a", 12 * s)

def sickle(c, x, y, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang)
    line(c, 0, 0, 0, 60 * s, "#6a4a2a", 10 * s)
    path = skia.Path(); path.moveTo(0, 0); path.cubicTo(-10 * s, -70 * s, 70 * s, -90 * s, 90 * s, -30 * s); c.drawPath(path, P("#bfc4cc", 255, 9 * s))
    c.restore()

def person(c, x, y, s, T, kind="thrall", seed=0, face=1, expr=None, colr=None, item=None, walk=0.0, hair=None, helmet=None, sit=False):
    """medieval people built on viking() figures. item drawn in front hand"""
    bob = abs(math.sin(T * 6 + seed)) * 8 * walk
    viking(c, x, y - bob, s, T, face=face, kind=kind, seed=seed, expr=expr, colr=colr, hair=hair, helmet=helmet, sit=sit)
    hx = x + 62 * s * 1.25 * face; hy = y - bob - 175 * s * 1.25
    if item == "torch": torch(c, hx, hy - 40 * s, T, s)
    elif item == "fork": pitchfork(c, hx, hy, s)
    elif item == "cross": cross_staff(c, hx, hy - 30 * s, s)
    elif item == "sickle": sickle(c, hx, hy + 30 * s, s * 1.2, math.sin(T * 3 + seed) * 25 - 20)
    elif item == "book":
        rect(c, hx - 50 * s, hy - 10 * s, 90 * s, 70 * s, "#7a2a1a", r=6); rect(c, hx - 50 * s, hy - 10 * s, 90 * s, 70 * s, "#e0b040", r=6, stroke=5)
    elif item == "stick": line(c, hx, hy + 160 * s, hx + 30 * s * face, hy - 140 * s, "#3a2a1a", 8 * s)
    elif item == "mitre":
        hx2 = x + 8 * s * face; hy2 = y - bob - 395 * s * 1.25
        poly(c, [(hx2 - 40 * s, hy2 + 30 * s), (hx2, hy2 - 70 * s), (hx2 + 40 * s, hy2 + 30 * s)], "#f4efe0"); poly(c, [(hx2 - 40 * s, hy2 + 30 * s), (hx2, hy2 - 70 * s), (hx2 + 40 * s, hy2 + 30 * s)], BLK, stroke=5)
        line(c, hx2, hy2 - 50 * s, hx2, hy2 + 25 * s, "#d4a020", 8 * s)
    elif item == "furhat":
        hx2 = x + 8 * s * face; hy2 = y - bob - 395 * s * 1.25
        oval(c, hx2, hy2 + 20 * s, 60 * s, 26 * s, "#6a4a2a"); poly(c, [(hx2 - 45 * s, hy2 + 10 * s), (hx2, hy2 - 50 * s), (hx2 + 45 * s, hy2 + 10 * s)], "#9a2a2a")

def bros(c, x, y, sc, T, e1="scared", e2="scared", pose1="stand", pose2="stand", f1=1, f2=1, gap=170, hammer=False, look1=(1, 0), look2=(1, 0)):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    from gfx import draw_kid
    draw_kid(c, "J", 0, 0, T, pose1, f1, e1, look1, 1.0)
    draw_kid(c, "L", gap, 0, T + 0.3, pose2, f2, e2, look2, 1.0)
    if hammer:
        g = 0.5 + 0.5 * math.sin(T * 10)
        radial(c, 10, -250, 200, "#7fe0ff", int(170 * g))
    c.restore()

# ---------------------------------------------------------------- maps
class Map:
    def __init__(self, name):
        self.img = load_img(os.path.join(HERE, f"map_{name}.png"))
        self.LON0, self.LON1, self.LAT0, self.LAT1, self.WPX, self.HPX = [float(v) for v in open(os.path.join(HERE, f"map_{name}.txt")).read().split()]
        self.land = np.load(os.path.join(HERE, f"land_{name}.npy"))
        self.cache = {}
    def ll(self, lon, lat): return ((lon - self.LON0) / (self.LON1 - self.LON0) * self.WPX, (self.LAT1 - lat) / (self.LAT1 - self.LAT0) * self.HPX)
    def pxdeg(self): return self.WPX / (self.LON1 - self.LON0)
    def field(self, origins, box):
        key = (tuple(origins), box)
        if key in self.cache: return self.cache[key]
        land = self.land; hh, ww = land.shape
        yy, xx = np.mgrid[0:hh, 0:ww]
        rng = np.random.default_rng(3)
        noise = ndimage.gaussian_filter(rng.standard_normal((hh, ww)), 14); noise /= noise.std()
        dist = np.full((hh, ww), 1e9)
        for lon, lat, off in origins:
            mx, my = self.ll(lon, lat); mx /= 4; my /= 4
            dist = np.minimum(dist, np.hypot(xx - mx, (yy - my) * 1.1) + off * self.pxdeg() / 4)
        dist *= (1 + 0.16 * noise)
        lat_of = self.LAT1 - yy / hh * (self.LAT1 - self.LAT0); lon_of = self.LON0 + xx / ww * (self.LON1 - self.LON0)
        lo0, lo1, la0, la1 = box
        ok = land & (lat_of > la0) & (lat_of < la1) & (lon_of > lo0) & (lon_of < lo1)
        dmax = np.percentile(dist[ok], 99)
        self.cache[key] = (dist, ok, dmax)
        return self.cache[key]
    def red(self, origins, box, f):
        dist, ok, dmax = self.field(origins, box); r = dmax * f
        hh, ww = ok.shape
        a = np.zeros((hh, ww, 4), np.uint8)
        a[ok & (dist < r)] = (232, 48, 48, 240); a[ok & (dist >= r) & (dist < r + 10)] = (120, 0, 0, 255)
        return skia.Image.fromarray(a, colorType=skia.kRGBA_8888_ColorType)

MAPS = {}
def getmap(n):
    if n not in MAPS: MAPS[n] = Map(n)
    return MAPS[n]

MONGOL = [(28, 47), (34, 52), (45, 56), (55, 58), (70, 56), (90, 54), (105, 53), (118, 52), (126, 48), (125, 40), (122, 30), (112, 22), (100, 22), (96, 28), (88, 33), (78, 35), (70, 32), (62, 27), (52, 28), (46, 31), (42, 36), (38, 39), (33, 42), (30, 45)]
SILK = [(108.9, 34.3), (103.8, 36.0), (98.5, 39.7), (94.7, 40.1), (89.2, 42.9), (80.3, 41.2), (76.0, 39.5), (75.3, 42.8), (71.0, 41.0), (67.0, 39.6), (64.4, 39.8), (60.6, 41.5), (54.0, 44.5), (47.5, 48.5), (39.3, 47.1), (35.4, 45.0)]
CITIES = {"Caffa": (35.4, 45.0), "Constantinople": (28.98, 41.0), "Messina": (15.55, 38.19), "Genoa": (8.93, 44.4), "Venice": (12.33, 45.44), "Marseille": (5.37, 43.3),
          "Florence": (11.25, 43.77), "Paris": (2.35, 48.85), "London": (-0.12, 51.5), "Bergen": (5.32, 60.39), "Avignon": (4.8, 43.95), "Strasbourg": (7.75, 48.58),
          "Dubrovnik": (18.09, 42.65), "Alexandria": (29.9, 31.2), "Moscow": (37.6, 55.75), "Barcelona": (2.17, 41.39), "Hamburg": (9.99, 53.55), "Rome": (12.5, 41.9)}

def map_shot(c, T, t, u, p):
    m = getmap(p.get("m", "eu"))
    cams = p["cam"]
    if len(cams) == 1: cams = cams * 2
    e = ease(clamp(t / p.get("camdur", max(p["_d"] * 0.8, 0.1))))
    lon = lerp(cams[0][0], cams[1][0], e); lat = lerp(cams[0][1], cams[1][1], e)
    wdeg = math.exp(lerp(math.log(cams[0][2]), math.log(cams[1][2]), e))
    cx, cy = m.ll(lon, lat); zw = wdeg * m.pxdeg(); s = W / zw
    c.save(); c.translate(W / 2, H / 2); c.scale(s, s); c.translate(-cx, -cy)
    c.drawImage(m.img, 0, 0, SAMP)
    S = 1 / s  # screen px -> map units
    pi = p["_pi"]
    def at(k):
        if k is None: return -1
        if isinstance(k, (int, float)): return p["_t0"] + k
        return wt(pi, k)
    for el in p.get("els", []):
        kind = el[0]
        if kind == "region":
            _, pts, k, colr, txt = el
            a = fade(T, at(k), 0.8)
            if a > 0:
                path = skia.Path(); q = [m.ll(*pp) for pp in pts]; path.moveTo(*q[0])
                for pp in q[1:]: path.lineTo(*pp)
                path.close(); c.drawPath(path, P(colr, int(120 * a)));
                pe = P(colr, int(255 * a), 6 * S); pe.setPathEffect(skia.DashPathEffect.Make([24 * S, 14 * S], 0)); c.drawPath(path, pe)
                if txt:
                    xs = [pp[0] for pp in q]; ys = [pp[1] for pp in q]
                    label(c, txt, sum(xs) / len(xs), sum(ys) / len(ys) - 80 * S, 56 * S, WHITE, a=int(255 * a))
        elif kind == "spread":
            _, origins, box, k0, k1 = el[:5]
            t0, t1 = at(k0), at(k1)
            f = ease(clamp((T - t0) / max(t1 - t0, 0.1)))
            if f > 0: c.drawImageRect(m.red(origins, box, f), skia.Rect.MakeWH(m.WPX, m.HPX), SAMP)
        elif kind == "route":
            _, pts, k0, k1 = el[:4]; opt = el[4] if len(el) > 4 else {}
            t0, t1 = at(k0), at(k1)
            f = ease(clamp((T - t0) / max(t1 - t0, 0.1)))
            if f > 0:
                q = [m.ll(*pp) for pp in pts]
                if opt.get("curve"): q = curve_pts(q[0], q[-1], opt["curve"])
                r = draw_arrow(c, q, f, opt.get("color", RED), opt.get("w", 10) * S, opt.get("head", 30) * S, dash=opt.get("dash") and 28 * S, T=T)
                if r and opt.get("icon") == "ship" and f < 1:
                    ship(c, r[0][0], r[0][1], 0.2 * S, flip=math.cos(r[1]) < 0, rock=math.sin(T * 3) * 3)
                if r and opt.get("icon") == "camel":
                    camel(c, r[0][0], r[0][1], 0.5 * S, T)
        elif kind == "dot":
            _, name, k = el[:3]; opt = el[3] if len(el) > 3 else {}
            lon_, lat_ = CITIES.get(name, opt.get("pos", (0, 0)))
            if T >= at(k):
                x, y = m.ll(lon_, lat_)
                dot(c, x, y, opt.get("r", 13) * S, T, opt.get("color", RED))
                kk = pop(T, at(k))
                c.save(); c.translate(x, y); c.scale(kk, kk)
                dx, dy = opt.get("off", (0, -40))
                label(c, opt.get("text", name), dx * S, dy * S, opt.get("size", 50) * S, opt.get("tcol", WHITE)); c.restore()
        elif kind == "label":
            _, txt, (lon_, lat_), k = el[:4]; opt = el[4] if len(el) > 4 else {}
            if T >= at(k):
                x, y = m.ll(lon_, lat_); kk = pop(T, at(k))
                c.save(); c.translate(x, y); c.scale(kk, kk); label(c, txt, 0, 0, opt.get("size", 56) * S, opt.get("col", WHITE)); c.restore()
        elif kind == "ring":
            _, name, k = el[:3]
            if T >= at(k):
                x, y = m.ll(*CITIES[name]); a = fade(T, at(k), 0.6)
                for j in range(14):
                    ang = j / 14 * math.tau + T * 0.2
                    r0 = (95 + 6 * math.sin(T * 3 + j)) * S
                    circle(c, x + math.cos(ang) * r0, y + math.sin(ang) * r0 * 0.8, 9 * S, "#7a1a1a", int(255 * a))
        elif kind == "ships_out":
            _, name, k, targets = el
            if T >= at(k):
                x0, y0 = m.ll(*CITIES[name]); f = clamp((T - at(k)) / 4.0)
                for j, tg in enumerate(targets):
                    x1, y1 = m.ll(*tg); ff = ease(clamp(f * 1.2 - j * 0.15))
                    q = curve_pts((x0, y0), (x1, y1), 0.15 * (1 if j % 2 else -1))
                    r = draw_arrow(c, q, ff, BLK, 7 * S, 24 * S, dash=22 * S, T=T)
                    if r and ff < 1: ship(c, r[0][0], r[0][1], 0.16 * S, flip=math.cos(r[1]) < 0)
        elif kind == "ports":  # sequence of ports turning red with route
            _, seq = el[:2]
            for j, (name, k) in enumerate(seq):
                if T >= at(k):
                    x, y = m.ll(*CITIES[name]); kk = pop(T, at(k))
                    circle(c, x, y, 18 * S * kk, RED); circle(c, x, y, 18 * S * kk, WHITE, stroke=5 * S)
                    c.save(); c.translate(x, y); c.scale(kk, kk); label(c, name, 0, -34 * S, 42 * S, WHITE); c.restore()
        elif kind == "world_dots":
            _, items = el[:2]
            for name, pos, k in items:
                if T >= at(k):
                    x, y = m.ll(*pos); dot(c, x, y, 13 * S, T); kk = pop(T, at(k))
                    c.save(); c.translate(x, y); c.scale(kk, kk); label(c, name, 0, -36 * S, 44 * S, WHITE); c.restore()
    c.restore()
    if "year" in p:
        y0, y1, k0, k1 = p["year"]
        f = clamp((T - at(k0)) / max(at(k1) - at(k0), 0.1))
        label(c, str(int(y0 + (y1 - y0) * f + 1e-6)), 120, 190, 140, WHITE, align="left", sw=22)

def camel(c, x, y, s, T):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = math.sin(T * 8) * 4
    for lx in (-40, -20, 30, 50): line(c, lx, -60, lx + math.sin(T * 8 + lx) * 8, 0, BLK, 9)
    oval(c, 0, -80 + b, 70, 34, "#d8a860"); oval(c, -10, -112 + b, 24, 22, "#d8a860"); oval(c, 25, -110 + b, 22, 20, "#d8a860")
    line(c, 60, -90 + b, 85, -140 + b, "#d8a860", 18); oval(c, 95, -142 + b, 20, 12, "#d8a860")
    for o in [(0, -80, 70, 34), (-10, -112, 24, 22), (25, -110, 22, 20)]: oval(c, o[0], o[1] + b, o[2], o[3], BLK, stroke=4)
    rect(c, -40, -100 + b, 50, 30, "#8e3fd1", r=6)
    c.restore()
