"""Pełzacze v8: ciemne plamy -> równoległe ukośne kreski (gęstość wg ciemności). Cienkie kreski rysunku zostają.
python pelz_hatchfill.py <wejście.png> <wyjście.png> <podgląd.png> [kąt=-45] [otwarcie=9]
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, dst, prev = sys.argv[1:4]
ang = float(sys.argv[4]) if len(sys.argv) > 4 else -45
op = int(sys.argv[5]) if len(sys.argv) > 5 else 9
im = np.asarray(Image.open(src).convert('RGBA')).astype(np.float32)
g = im[..., 0]; A = im[..., 3]; H, W = g.shape
d = np.clip((246 - g) / 206, 0, 1)
# plamy = szerokie ciemne obszary (otwarcie usuwa cienkie kreski); kreski = reszta
fill = ndi.grey_opening(d, size=(op, op))
fill = ndi.gaussian_filter(fill, 2.0)
line = np.clip(d - ndi.grey_opening(d, size=(op, op)), 0, 1)

rng = np.random.default_rng(5)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
# lekko falujące linie (ręka), przesunięcie w poprzek linii
wob = ndi.gaussian_filter(rng.standard_normal((H // 8 + 1, W // 8 + 1)).astype(np.float32), 6)
wob = np.asarray(Image.fromarray(wob).resize((W, H), Image.BILINEAR)) / (wob.std() + 1e-6) * 1.2
a = np.deg2rad(ang)
u = XX * np.cos(a) + YY * np.sin(a) + wob


def lines(sp, width):
    f = np.abs(((u / sp) % 1.0) - 0.5) * sp      # odległość od środka przerwy
    dist = sp / 2 - f                            # odległość od osi kreski
    return np.clip(width / 2 + 0.6 - dist, 0, 1)


def ss(x, lo, hi):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


# zagnieżdżone gęstości: co 16, co 8, co 4 px (kolejne dokładają linie pomiędzy)
L16 = lines(16, 2.2); L8 = lines(8, 2.2); L4 = lines(4, 2.0)
ink = np.maximum.reduce([L16 * ss(fill, 0.08, 0.20),
                         L8 * ss(fill, 0.25, 0.42),
                         L4 * ss(fill, 0.50, 0.70)])
ink *= 0.92
dk = np.maximum(line, ink)
g2 = 246 - 206 * dk
g2 = ndi.gaussian_filter(g2, 0.4)
res = np.dstack([g2, g2, g2, A]).clip(0, 255).astype(np.uint8)
Image.fromarray(res).save(dst)
pv = Image.new('RGBA', (W, H), (243, 242, 239, 255)); pv.alpha_composite(Image.fromarray(res))
pv.convert('RGB').save(prev)
print('srednia %.0f -> %.0f' % (g[A > 0].mean(), g2[A > 0].mean()))
