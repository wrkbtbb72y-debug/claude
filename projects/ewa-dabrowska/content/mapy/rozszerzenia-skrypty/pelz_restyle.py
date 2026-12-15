"""Pełzacze - nowy rysunek Piotra przerobiony na kreskowanie jak Herd / Słoneczny / Kłos.
python pelz_restyle.py <powiększony.png> <alfa_v3.png> <wyjście.png> <podgląd.png>
- szare linie zamiast czarnych,
- cienie i gęste partie jako drobny ukośny szraf w jednym kierunku,
- korony krzewów rozjaśnione w środku (obrys zostaje),
- blady szraf terenu, lekko szare niebo, zanik brzegów jak w poprzedniej mapie.
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

src, alpha_src, dst, prev = sys.argv[1:5]
W, H = 3720, 1944
g = np.asarray(Image.open(src).convert('L').resize((W, H), Image.LANCZOS)).astype(np.float32)
g[1680:1735, 0:28] = 255                      # znak na lewej krawędzi
d = np.clip((250 - g) / 250, 0, 1)            # tusz 0..1

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def lines(spacing, angle_deg, width=0.38):
    """ukośne linie 0..1 (1 = środek kreski)"""
    a = np.deg2rad(angle_deg)
    t = (XX * np.cos(a) + YY * np.sin(a)) / spacing
    f = np.abs(t - np.round(t))               # 0 na linii, 0.5 między
    return np.clip(1 - f / width, 0, 1)


# ton lokalny (gęstość kresek) i „struktura” (dłuższe, mocniejsze kreski)
tone = ndi.gaussian_filter(d, 6)
tone_far = ndi.gaussian_filter(d, 16)
strong = ndi.grey_opening(d, size=(3, 3))     # grubsze kreski = obrysy
thin = np.clip(d - strong, 0, 1)              # cienkie = faktura

# horyzont / niebo: pierwsze wiersze z tuszem w kolumnie
ink = ndi.gaussian_filter(d, 3) > 0.08
first = np.argmax(ink, axis=0).astype(np.float32)
first[~ink.any(0)] = H
first = ndi.median_filter(first, 61)
first = ndi.gaussian_filter1d(first, 25)
ground = YY > first[None, :] + 10

# 1) gęstość -> ile oryginalnej faktury zostaje (w gęstych miejscach mało, zastępuje ją szraf)
#    szraf tylko wewnątrz zakreskowanych kształtów (bez aureoli wokół krzewów)
shape = ndi.binary_closing(d > 0.22, structure=np.ones((7, 7)))
shape = ndi.binary_opening(shape, structure=np.ones((3, 3)))
shape = ndi.binary_fill_holes(shape) & (ndi.gaussian_filter(d, 2.5) > 0.10)
shp = ndi.gaussian_filter(shape.astype(np.float32), 1.2)
t3 = ndi.gaussian_filter(d, 3.5)
k = np.clip((t3 - 0.12) / 0.30, 0, 1) * shp
out = 247 - 118 * strong * (1 - 0.35 * k) - 80 * thin * (1 - 0.8 * k)

# 2) szraf tonalny '\' (ok. 6,5 px), osobne kreski jak w Herd/Kłos
h1 = lines(6.5, -45, 0.32)
out -= 60 * k * h1
# najciemniejsze cienie: płaska jasna szarość (jak plamy cienia w Słonecznym)
k2 = np.clip((ndi.gaussian_filter(d, 5) - 0.38) / 0.2, 0, 1) * shp
out -= 28 * k2

# 3) blady szraf terenu wszędzie poniżej horyzontu (jak pola w Kłosie)
out -= 10 * ground * lines(6.5, -45, 0.3)
# niebo: lekko szare jak papier pozostałych map
out = np.where(ground, out, np.minimum(out, 246))

out = ndi.gaussian_filter(np.clip(out, 60, 250), 0.6)

A0 = np.asarray(Image.open(alpha_src).convert('RGBA'))[..., 3].astype(np.float32)
prof = A0[:, 800:1600].mean(1)
fx = np.clip((W - 1 - np.arange(W)) / 380, 0, 1)
fx = fx * fx * (3 - 2 * fx)
A = (prof[:, None] * fx[None, :]).astype(np.uint8)
res = np.dstack([out, out, out]).astype(np.uint8)
Image.fromarray(np.dstack([res, A])).save(dst)
pv = Image.new('RGBA', (W, H), (243, 242, 239, 255))
pv.alpha_composite(Image.open(dst))
pv.convert('RGB').save(prev)
print('ok')
