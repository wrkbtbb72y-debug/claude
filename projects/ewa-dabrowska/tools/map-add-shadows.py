"""Dodaje miękkie, kreskowane cienie wzdłuż pociągnięć z maski (2026-12-08, Herd v2, prośba Piotra).
Użycie: python3 -I map-add-shadows.py <obraz> <maska pociągnięć (biel = cień)> <wynik.png> <warstwa-przezroczysta.png>
"""
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
img = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32) / 255
M = np.asarray(Image.open(sys.argv[2]).convert('L')).astype(np.float32) / 255
H, W = M.shape; S = 2
m = cv2.resize(M, (W * S, H * S), interpolation=cv2.INTER_LINEAR) > 0.5
h, w = m.shape
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
# cień: miękki pas wokół pociągnięć, najciemniejszy w środku, wygasa na końcach i brzegach
d = ndi.distance_transform_edt(~m)
core = ndi.gaussian_filter(m.astype(np.float32), 6)
t = np.clip(1 - d / 22, 0, 1) ** 1.3 * np.clip(core * 3.5 + 0.25, 0, 1)
t = ndi.gaussian_filter(t, 3)
nz = ndi.gaussian_filter(np.random.RandomState(3).randn(h, w), 8)        # nierówny brzeg, jak listowie
t = np.clip(t + nz * 0.35 * (t > 0.05), 0, 1)
def hatch(ang, per, hw):
    a = np.deg2rad(ang); dd = xx * np.cos(a) + yy * np.sin(a)
    q = np.abs(((dd / per) % 1) - 0.5) * per
    return np.clip(hw - q + 0.5, 0, 1)
per = 8.0
ink = np.maximum(hatch(45, per, t * 2.2),                             # kreska w kierunku cieniowania koron
                 hatch(-45, per * 1.15, np.clip((t - 0.65) * 4, 0, 1.6)) * 0.7)   # krzyżówka tylko w najgłębszym
ink = cv2.resize(ink, (W, H), interpolation=cv2.INTER_AREA) * 0.5
paper, inkc = np.array([244, 244, 243]) / 255, np.array([27, 27, 27]) / 255
out = np.minimum(img, img * (1 - ink[..., None]) + inkc * ink[..., None])
Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(sys.argv[3])
lay = np.zeros((H, W, 4), np.uint8); lay[..., :3] = 27; lay[..., 3] = (ink * 255).astype(np.uint8)
Image.fromarray(lay).save(sys.argv[4])
