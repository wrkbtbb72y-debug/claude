"""Herd: the white road hides behind the trees (ends ~x 1430, y 1030 at 2000 scale) and shows up again further right,
in a clearing at ground level (like the original: the road lies in a cut - dark hatched ground under the crowns above it,
a hatched bank below it, crown edges overhanging the cut), running the same way (right, slightly down).
Canvas coords: 2600 x 1944, original at (0, 324)."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_erosion, binary_dilation

HERE = os.path.dirname(os.path.abspath(__file__))
U = 324
prev = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended-copy.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)

X0, X1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (1640, 1840)
yc = lambda x: U + 1022 + 0.16 * (x - 1400)          # the visible road's own line, continued (x 1350-1430: slope 0.16)
HW = 18.5                                            # half width ~37 px, as the visible road

SS = 2
x0, x1 = int(X0) - 40, int(X1) + 40
y0, y1 = int(yc(X0)) - 90, int(yc(X1)) + 90
yy, xx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(np.float32) / SS
rng = np.random.default_rng(6)
noise = lambda s, a: np.interp(xx, np.arange(x0 - 50, x1 + 50, dtype=np.float32),
                               gaussian_filter(rng.standard_normal(x1 - x0 + 100), s) * a)
dy = yy - yc(xx)
# the road is seen only where there is no crown (gaps between crowns = ground level); crowns hide the rest
crown = np.load(f"{HERE}/herd/crown_cv.npy")[y0:y1, x0:x1]
cr2 = np.repeat(np.repeat(crown, SS, 0), SS, 1)
open_ = ~cr2 & (xx > X0) & (xx < X1) & (dy > -(HW + 40)) & (dy < HW + 18)
# left end: the road comes out from under a crown edge (arc), not a pointed wedge
XA = 1690; acx, acy, ar = XA - 30, yc(XA) + 6, 36
open_ &= ((xx - acx) ** 2 + (yy - acy) ** 2 > ar * ar) & (xx > acx)
arc = (np.abs(np.hypot(xx - acx, yy - acy) - ar) < 0.9) & (np.abs(dy) < HW + 1) & (xx > acx)
road = open_ & (np.abs(dy) < HW)
redge = open_ & (np.abs(np.abs(dy) - HW) < 1.1)
ground_hatch = ((np.floor(xx + 0.9 * yy) % 4.2) < 1.5)            # diagonal hatch, like the ground beside the road
bank = open_ & (xx > XA - 4) & (dy > HW) & (dy < HW + 15) & ((np.floor(yy) % 2.6) < 1.1)   # horizontal hatch under the road
rim = open_ & ~binary_erosion(open_, iterations=int(1.8 * SS))   # crown edges around the cut

inroad = open_ & (np.abs(dy) < HW + 1.2)
val = np.zeros(yy.shape, np.float32)
val = np.where(bank, 140, val)
val = np.where(road, 254, val)
val = np.where(redge, 92, val)
cap = inroad & ~binary_erosion(open_, iterations=int(1.6 * SS))  # crown edge across the road
val = np.where(cap, 96, val)
val = np.where(arc & ~cr2, 92, val)
# shade under the crowns above the road: the ground right below a crown edge is darker
under = binary_dilation(cr2, iterations=int(9 * SS)) & ~cr2 & (dy < -HW) & (dy > -(HW + 40)) & (xx > X0) & (xx < X1)
shadeh = under & ((np.floor(xx - 0.35 * yy) % 3.0) < 1.3)
val = np.where(shadeh, 112, val)
open_ = inroad | bank | shadeh | (arc & ~cr2)
down = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((x1 - x0, y1 - y0), Image.BOX))
o = down(open_)
v = down(val * open_) / np.maximum(o, 1e-3)
reg = cv[y0:y1, x0:x1]
reg[:] = reg * (1 - o) + v * o
g8 = np.clip(cv, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended.webp", quality=92, method=6)
a = prev[..., 3:4] / 255.0; bg = np.array([241, 239, 234], np.float32)
comp = (np.repeat(cv[..., None], 3, 2) * a + bg * (1 - a)).astype(np.uint8)
Image.fromarray(comp).crop((1100, U + 850, 2400, U + 1250)).save(f"{HERE}/herd/z_new.png")
Image.fromarray(comp).resize((1300, 972), Image.LANCZOS).save(f"{HERE}/out/herd-caly.png")
print("ok")
