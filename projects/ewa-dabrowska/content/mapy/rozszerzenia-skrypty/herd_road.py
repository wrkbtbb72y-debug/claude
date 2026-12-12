"""Herd: the white road that hides behind the trees (ends ~x 1430, y 1030 at 2000 scale) shows up again further right,
running the same way (right, slightly down). Drawn into the original part of the picture; crowns lower in the frame
(closer to the camera) stay in front of it, crowns higher up are behind it."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_opening, binary_dilation, binary_erosion, label

HERE = os.path.dirname(os.path.abspath(__file__))
OW, OH, U = 2000, 1296, 324
orig = np.array(Image.open(f"{HERE}/herd/orig2000.png")).astype(np.float32)
prev = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended-copy.webp").convert("RGBA"))

X0, X1 = float(sys.argv[1]) if len(sys.argv) > 1 else 1690, float(sys.argv[2]) if len(sys.argv) > 2 else 1900
yc = lambda x: 1032 + 0.1 * (x - 1430)                     # centre line: right, a bit down (longest clear stretch)
HW = 18.5                                                              # half width (~37 px, as the visible part)

# crowns: bright, smooth areas
hp = np.abs(orig - gaussian_filter(orig, 1.5)); tex = gaussian_filter(hp, 4)
crown = binary_opening((gaussian_filter(orig, 3) > 228) & (tex < 6), iterations=3)
lab, n = label(crown)

SS = 2
x0, x1, y0, y1 = int(X0) - 80, int(X1) + 80, 960, 1200
yy, xx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(np.float32) / SS
wv = np.random.default_rng(2).standard_normal(4000)
wav = lambda x, k: np.interp(x, np.arange(4000) * 1.0, gaussian_filter(np.roll(wv, k * 97), 9) * 6)
dy = yy - yc(xx)
dy = np.where(dy < 0, dy - wav(xx, 1), dy - wav(xx, 2))          # hand-drawn edges: both sides wobble a little
inband = np.abs(dy) < HW
edge = (np.abs(np.abs(dy) - HW) < 1.1)
shade = (dy > HW) & (dy < HW + 16) & ((np.floor(xx - 0.5 * yy) % 3.0) < 1.2)   # hatched side under the road
along = np.clip((xx - X0) / 6, 0, 1) * np.clip((X1 - xx) / 6, 0, 1)            # visible stretch

# front crowns: those whose lowest point is clearly below the road
front = np.zeros_like(crown)
for i in range(1, n + 1):
    ys, xs_ = np.nonzero(lab == i)
    if xs_.max() < x0 or xs_.min() > x1: continue
    cx = np.clip(xs_, x0, x1)
    if ys.max() > yc(np.median(cx)) + HW + 30: front |= lab == i
front = binary_dilation(front, iterations=3)                                     # keep their outlines
fr = np.repeat(np.repeat(front[y0:y1, x0:x1], SS, 0), SS, 1)
vis = along * (~fr)

down = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((x1 - x0, y1 - y0), Image.BOX))
road, ed, sh = down(inband * vis), down(edge * vis), down(shade * vis)
# end caps where the road dips under a front crown: outline along the crown edge
cap = down((binary_dilation(fr, iterations=2 * SS) & ~fr) * inband * along)

reg = orig[y0:y1, x0:x1].copy()
reg = reg * (1 - road) + 254 * road
reg = reg * (1 - sh) + 150 * sh
e2 = np.maximum(ed, cap)
reg = reg * (1 - e2) + 92 * e2
out = prev[..., 0].astype(np.float32)
out[U + y0:U + y1, x0:x1] = reg
g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended.webp", quality=92, method=6)
a = prev[..., 3:4] / 255.0; bg = np.array([241, 239, 234], np.float32)
comp = (np.repeat(out[..., None], 3, 2) * a + bg * (1 - a)).astype(np.uint8)
Image.fromarray(comp).crop((1100, U + 850, 2100, U + 1250)).save(f"{HERE}/herd/z_new.png")
Image.fromarray(comp).resize((1300, 972), Image.LANCZOS).save(f"{HERE}/out/herd-caly.png")
print("ok", n)
