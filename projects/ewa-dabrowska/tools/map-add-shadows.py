"""Cienie rzucane przez korony (2026-12-08, Herd v2, prośba Piotra): kształt cienia = sylweta korony przesunięta od światła
(światło z lewej-góry, jak cieniowanie koron), padający tylko na ziemię obok (droga, trawa, tory); pociągnięcia z maski
wskazują tylko OKOLICĘ - cień wygasa płynnie poza nią.
Użycie: python3 -I map-add-shadows.py <obraz> <maska pociągnięć> <maska koron .npy> <wynik.png> <warstwa.png>"""
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
img = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32) / 255
H, W = img.shape[:2]; S = 2; h, w = H * S, W * S
M = cv2.resize(np.asarray(Image.open(sys.argv[2]).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
cu = cv2.resize(np.load(sys.argv[3]).astype(np.uint8), (w, h), interpolation=cv2.INTER_NEAREST).astype(bool)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
# okolica wskazana przez Piotra: szeroka, miękka
zone = ndi.gaussian_filter(ndi.binary_dilation(M, iterations=45).astype(np.float32), 22)
zone = np.clip(zone * 1.6, 0, 1)
# cień rzucony: sylweta korony przesuwana w dół-w prawo; bliżej korony ciemniej (półcień ku końcowi)
cast = np.zeros((h, w), np.float32)
L = 80; ux, uy = 0.6, 0.8
lab_, n_ = ndi.label(cu); sz_ = ndi.sum(cu, lab_, range(1, n_ + 1))
big = np.isin(lab_, 1 + np.where(sz_ > 6000)[0])                   # cień rzucają tylko większe kępy (bez prążków od krzaczków)
cuf = big.astype(np.float32)
for k in range(1, L):
    sh = ndi.shift(cuf, (k * uy, k * ux), order=0, mode='constant')
    cast = np.maximum(cast, sh * (1 - (k / L) ** 2.2))
cast *= ~cu                                                          # tylko na ziemi obok koron
cast = ndi.gaussian_filter(cast, 4.0)
nz = ndi.gaussian_filter(np.random.RandomState(3).randn(h, w), 10)  # nierówny brzeg (prześwity w listowiu)
cast = np.clip(cast + nz * 0.25 * (cast > 0.05), 0, 1) * ~cu
# cień własny korony po stronie od cienia, łagodnie przy brzegu (łączy koronę z rzuconym cieniem)
din = ndi.distance_transform_edt(cu)
edge_br = cu & (ndi.shift(cuf, (-10, -7), order=0) < 0.5)          # brzeg korony od strony dół-prawo
self_s = np.where(edge_br, np.clip(1 - din / 26, 0, 1), 0) * 0.75
t = np.maximum(cast, ndi.gaussian_filter(self_s, 2)) * zone
def hatch(ang, per, hw):
    a = np.deg2rad(ang); dd = xx * np.cos(a) + yy * np.sin(a)
    q = np.abs(((dd / per) % 1) - 0.5) * per
    return np.clip(hw - q + 0.5, 0, 1)
per = 8.0
ink = hatch(-45, per, t * 3.4)                                    # ta sama kreska „\\” co cienie koron w tej okolicy; głębiej = grubsza
ink = cv2.resize(ink, (W, H), interpolation=cv2.INTER_AREA) * 0.62
inkc = np.array([27, 27, 27]) / 255
out = np.minimum(img, img * (1 - ink[..., None]) + inkc * ink[..., None])
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(sys.argv[4])
lay = np.zeros((H, W, 4), np.uint8); lay[..., :3] = 27; lay[..., 3] = (ink * 255).astype(np.uint8)
Image.fromarray(lay).save(sys.argv[5])
