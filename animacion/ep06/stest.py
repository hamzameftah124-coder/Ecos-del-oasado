import skia
from gfx import *
from screens6 import SCREENS6
from PIL import Image
W, H = 1920, 1080; R = dict(x=200, y=H * 0.22, w=W - 400, h=H * 0.54)
ims = []
for k, fn in SCREENS6.items():
    s = skia.Surface(W, H)
    with s as c: fn(c, W, H, 3.5, 0.9, {}, R)
    s.makeImageSnapshot().save("/tmp/_s.png"); ims.append(Image.open("/tmp/_s.png").convert("RGB").resize((640, 360)))
sheet = Image.new("RGB", (640 * 4, 360 * ((len(ims) + 3) // 4)))
for i, im in enumerate(ims): sheet.paste(im, ((i % 4) * 640, (i // 4) * 360))
sheet.save("ssheet.png"); print(list(SCREENS6))
