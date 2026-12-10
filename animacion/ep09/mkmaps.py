import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw
CASP = [(46.8,44.7),(47.6,43.0),(48.5,41.8),(49.5,40.3),(49.0,38.4),(49.1,37.6),(50.5,37.0),(52.0,36.7),(53.9,37.0),(54.0,38.5),(53.0,39.5),(53.2,40.8),(52.8,41.8),(54.0,42.2),(52.5,42.9),(51.2,43.6),(51.0,44.6),(53.0,45.2),(53.2,46.6),(51.5,47.0),(49.2,46.6),(47.5,45.6)]
ARAL = [(58.3,46.0),(59.5,46.6),(61.2,46.3),(61.8,45.2),(61.0,43.8),(59.8,43.4),(58.6,44.0),(58.1,45.0)]
d = np.load("ep9/geo/glm/global_land_mask/globe_combined_mask_compressed.npz")
mask, lat, lon = d["mask"], d["lat"], d["lon"]
def build(name, LON0, LON1, LAT0, LAT1, WPX, kc, er, minsz):
    k = np.cos(np.radians(kc))
    HPX = int(WPX * (LAT1 - LAT0) / ((LON1 - LON0) * k))
    xs = np.linspace(LON0, LON1, WPX); ys = np.linspace(LAT1, LAT0, HPX)
    li = np.clip(np.searchsorted(lon, ((xs + 180) % 360) - 180), 0, len(lon) - 1)
    lj = np.clip(np.searchsorted(-lat, -ys), 0, len(lat) - 1)
    m = (~mask[np.ix_(lj, li)]).astype(np.float32)
    m = ndimage.gaussian_filter(m, 1.4)
    land = m > 0.5
    lake = Image.new('L', (WPX, HPX), 0); dr = ImageDraw.Draw(lake)
    for pg in (CASP, ARAL): dr.polygon([((x - LON0) / (LON1 - LON0) * WPX, (LAT1 - y) / (LAT1 - LAT0) * HPX) for x, y in pg], fill=255)
    lake = ndimage.gaussian_filter(np.array(lake).astype(float), 4) > 128
    land &= ~lake
    lab, n = ndimage.label(land); sz = ndimage.sum(land, lab, range(1, n + 1))
    land = np.isin(lab, 1 + np.where(sz > minsz)[0])
    edge = land & ~ndimage.binary_erosion(land, iterations=er)
    img = np.zeros((HPX, WPX, 3), np.uint8); img[:] = (0x38, 0xB6, 0xFF)
    img[land] = (0x00, 0xBF, 0x63); img[edge] = (0x10, 0x10, 0x10)
    Image.fromarray(img).save(f"ep9f/map_{name}.png")
    np.save(f"ep9f/land_{name}.npy", land[::4, ::4])
    open(f"ep9f/map_{name}.txt", "w").write(f"{LON0} {LON1} {LAT0} {LAT1} {WPX} {HPX}")
    Image.fromarray(img).resize((WPX // 6, HPX // 6)).save(f"ep9f/prev_{name}.png")
    print(name, WPX, HPX)
build("world", -170, 190, -58, 80, 5600, 0, 3, 60)
build("asia", 10, 130, 8, 62, 5600, 38, 4, 50)
build("eu", -13.0, 50.0, 27.0, 64.0, 4200, 45, 5, 40)
