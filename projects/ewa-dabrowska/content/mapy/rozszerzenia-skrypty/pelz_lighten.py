"""Pełzacze: rozjaśnia ciemne kępy drzew na zboczu za zalesionym wzgórzem (cienkie kreski zostają ciemne).
python pelz_lighten.py <wejście.png> <wyjście.png> <podgląd.png> [siła=0.45]
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

src, dst, prev = sys.argv[1:4]
k = float(sys.argv[4]) if len(sys.argv) > 4 else 0.45
im = np.asarray(Image.open(src).convert('RGBA')).astype(np.float32)
g = im[..., 0]; A = im[..., 3]; H, W = g.shape
top = [(1060, 606), (1200, 562), (1330, 516), (1450, 479), (1540, 463), (1620, 467), (1720, 483),
       (1820, 506), (1920, 531), (2050, 561), (2200, 592)]
# obszar: zbocze nad wzgórzem i na lewo od niego
reg = [(420, 300), (2200, 300)] + top[::-1] + [(1060, 720), (420, 720)]
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(reg, fill=255)
m = ndi.gaussian_filter(np.asarray(m).astype(np.float32) / 255, 25)
# ciemne wypełnienia kęp (gęsty tusz), nie pojedyncze linie
d = np.clip((235 - g) / 200, 0, 1)
dens = np.clip((ndi.gaussian_filter(d, 5) - 0.2) / 0.35, 0, 1)
w = k * m * dens
g2 = g + (250 - g) * w * np.clip((g - 30) / 60, 0.35, 1)   # najciemniejszy obrys mniej
res = np.dstack([g2, g2, g2, A]).clip(0, 255).astype(np.uint8)
Image.fromarray(res).save(dst)
pv = Image.new('RGBA', (W, H), (243, 242, 239, 255)); pv.alpha_composite(Image.fromarray(res))
pv.convert('RGB').save(prev)
sel = m > 0.5
print('srednia obszaru %.0f -> %.0f' % (g[sel].mean(), g2[sel].mean()))
