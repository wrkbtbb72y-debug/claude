"""Pełzacze, right extension: the top ridge of the upper slope band flattened out too fast (slope ~0.06 -> 0.02 past the
original edge) while the slope edge below kept falling. Post-step on out/location-pelz-v3-map-extended.webp (pelz_ext.py):
for x >= 1994 the band is pulled down so the ridge keeps the original's slope (0.125 px/px); the shift is full at the ridge
and above it (sky) and goes to 0 at the slope edge below, which stays where it is.
-> out/location-pelz-v3-map-extended-r2.webp. Canvas 2600 x 1944, original at (0, 324)."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__))
prev = np.array(Image.open(f"{HERE}/out/location-pelz-v3-map-extended.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)
H, W = cv.shape
X0 = 1994
xs = np.arange(W, dtype=np.float32)
ridge = np.interp(xs, [1500, 1600, 1700, 1800, 1900, 2000, 2100, 2200, 2300, 2350, 2600],
                      [618, 632, 650, 668, 682, 692, 700, 706, 711, 712, 713])      # current top ridge (measured)
lower = np.interp(xs, [1800, 1900, 2000, 2100, 2200, 2300, 2350, 2600],
                      [790, 815, 833, 850, 865, 878, 882, 895])                     # slope edge below (stays)
target = 692 + 0.125 * (xs - 2000)
d = np.clip(target - ridge, 0, None) * (xs >= X0)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
w = np.clip((lower[None, :] - 12 - yy) / (lower[None, :] - 12 - ridge[None, :]), 0, 1)
src_y = yy - d[None, :] * w
reg = (yy < 1000) & (xx >= X0)
out = cv.copy()
out[reg] = map_coordinates(cv, [src_y[reg], xx[reg]], order=1, mode="nearest")
g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-pelz-v3-map-extended-r2.webp", quality=92, method=6)
print("d at 2100/2200/2350:", d[2100].round(1), d[2200].round(1), d[2350].round(1))
