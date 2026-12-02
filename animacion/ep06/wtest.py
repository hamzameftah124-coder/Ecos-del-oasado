import sys, skia, json
from gfx import *
from scenes6 import WORLDS6
from PIL import Image
B = [dict(who="J", x=1000, expr="scared"), dict(who="L", x=1150, expr="shock")]
tests = [("beach", "wide", dict(ship=2300, vik=[dict(x=1700, axe=True, shield="#a8322a"), dict(x=1950, kind="chief", s=1.1)], chars=B)),
         ("beach", "helmet", dict(vik=[dict(x=1900, helmet=True, shield="#e0c04a")])),
         ("sea", "wide", dict(fog=0.5, astrid=True, sunstone=True)), ("sea", "oars", dict()),
         ("village", "wide", dict(chars=B)), ("inside", "wide", dict(bowl=True, chars=[dict(who="J", x=2200), dict(who="L", x=2350, face=-1)])),
         ("inside", "teeth", dict(vik=[dict(x=1050, expr="teeth", seed=7, s=1.2)])), ("forest", "wide", dict(chars=[dict(who="L", x=1300)])),
         ("thing", "wide", dict(holm=True, chars=B)), ("lindis", "wide", dict(ships=True, vik=[dict(x=2100, axe=True, face=-1)])),
         ("lindis", "church", dict(burn=1, vik=[dict(x=900, axe=True)])), ("library", "wide", dict(chars=[dict(who="L", x=1500, face=-1, expr="shock")]))]
W, H = 960, 540
ims = []
for sc, cam, p in tests:
    fn, cams = WORLDS6[sc]; cx, cy, bw, bh = cams[cam]
    s = skia.Surface(W, H)
    with s as c:
        k = min(W / bw, H / bh); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-cx, -cy); fn(c, 1.3, 0.5, p)
    s.makeImageSnapshot().save("/tmp/_w.png"); ims.append(Image.open("/tmp/_w.png").convert("RGB"))
sheet = Image.new("RGB", (W * 3, H * 4))
for i, im in enumerate(ims): sheet.paste(im, ((i % 3) * W, (i // 3) * H))
sheet.save("wsheet.png")
