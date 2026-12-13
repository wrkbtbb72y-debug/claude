"""Herd: the white road hides behind the trees (ends ~x 1430, y 1030 at 2000 scale) and shows up again further right,
starting at x ~1825 (canvas). Its start comes out from under the crown of a tree standing at the near road edge (the foot
of the trunk is visible on the road edge), then it runs right on its own line through a cut in the canopy and goes under
crowns again. The road strip (road, banks, hatched ground) is transplanted from the original road (x 1195-1470) shifted
along the road line, so the drawing style matches. Canvas coords: 2600 x 1944, original at (0, 324)."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_erosion, binary_dilation, map_coordinates, grey_closing

HERE = os.path.dirname(os.path.abspath(__file__))
U = 324
prev = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended-right.webp").convert("RGBA"))   # base: herd_right.py
src = prev[..., 0].astype(np.float32)
cv = src.copy()
yc = lambda x: U + 1022 + 0.16 * (x - 1400)          # road centre line (canvas)
DX, DY = 630, 98                                      # source = target - (DX, DY)
XS, XE = 1825, 2110                                   # 2026-12-12: +20 % length (was 2062)                                   # visible start (tree) / cap end (goes under crown)

SS = 3
x0, x1 = XS - 110, XE + 100
y0, y1 = int(yc(x0)) - 110, int(yc(x1)) + 100
yy, xx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(np.float32) / SS
d = yy - yc(xx) - 1
rng = np.random.default_rng(5)

# ---- crowns that bound the cut: broad irregular lobes above and below
T0, B0 = 54, 36
above = d < -T0
below = d > B0
cx = XS - 40
while cx < XE + 60:
    r = rng.uniform(34, 66); k = rng.uniform(0.55, 0.85)
    above |= (xx - cx) ** 2 + (yy - (yc(cx) - T0 - r * k)) ** 2 < r * r
    cx += r * rng.uniform(1.1, 1.6)
cx = XS - 20
while cx < XE + 60:
    r = rng.uniform(34, 66); k = rng.uniform(0.6, 0.9)
    below |= (xx - cx) ** 2 + (yy - (yc(cx) + B0 + r * k)) ** 2 < r * r
    cx += r * rng.uniform(1.1, 1.6)
ecx, ecy, er = XE + 34, yc(XE) + 2, 56                # crown over the far end
endc = ((xx - ecx) ** 2 + ((yy - ecy) * 1.05) ** 2 < er * er) | ((xx > ecx) & (np.abs(d) < 80))
# tree at the start: lumpy crown, low on the left (hides the road), its bottom edge rising to ~yc+4 at the trunk
tbx = XS + 40                                         # trunk x
tcx, tcy = tbx - 4, yc(tbx) - 50
tree = np.zeros_like(above)
for (ox, oy, r) in [(-4, -50, 38), (-40, -24, 34), (-58, -8, 33), (20, -60, 28), (-30, -62, 30), (14, -36, 26)]:
    tree |= (xx - tbx - ox) ** 2 + (yy - yc(tbx) - oy) ** 2 < r * r
crown = above | below | endc | tree
cut = ~crown & (xx > XS - 30) & (xx < ecx + 10)

# ---- transplant the original road strip into the cut
sv1 = map_coordinates(src, [yy - DY, xx - DX], order=1)
DX2 = DX + 48; DY2 = DY + 48 * 0.147                  # past the splice: 48 px of plain road repeated (source 1222-1270)
sv2 = map_coordinates(src, [yy - DY2, xx - DX2], order=1)
XSP = 1900
wsp = np.clip((xx - (XSP - 6)) / 12, 0, 1)
sv = sv1 * (1 - wsp) + sv2 * wsp
val = np.where(cut, sv, 0)

# crown fill near the cut (cover leftovers of old outlines) + dashed outlines along the cut edges and around the tree
cdist = binary_dilation(cut, iterations=7 * SS) & crown & ~tree
dash = lambda m: m & ((np.floor((xx * 0.8 + yy * 0.6) / 4.5) % 3) != 0)
edge_out = binary_dilation(cut, iterations=int(1.8 * SS)) & crown & ~tree
shade = 246 - 6 * np.clip(-(d + T0) / 30, 0, 1)
fill = gaussian_filter(np.where(cdist, shade, 0), 2)
tedge = tree & ~binary_erosion(tree, iterations=int(1.8 * SS), border_value=0)
tshade = 249 - 14 * np.clip(((tcx - xx) * 0.4 + (yy - tcy)) / 60 + 0.2, 0, 1)

# trunk: foot on the near road edge, just right of the crown's lowest point at the road
tby = yc(tbx) + 1 + 18.5 + 3
tw = 3.6 + 1.6 * np.clip((yy - (tby - 6)) / 6, 0, 1)
trunk = (np.abs(xx - tbx) < tw) & (yy < tby) & (yy > tcy) & ~tree
trunk_e = trunk & ~binary_erosion(trunk, iterations=int(1.3 * SS), border_value=0)
trunk_h = trunk & ((np.floor(yy * 1.0 + xx * 0.25) % 3.0) < 1.2)
shadow = (((xx - (tbx + 20)) / 22) ** 2 + ((yy - (tby + 1)) / 4.2) ** 2 < 1) & ~trunk & ~tree
shadow_h = shadow & ((np.floor(xx - 0.6 * yy) % 2.7) < 1.25)

paint = cut | tree | trunk | edge_out
val = np.where(edge_out & ~cut, cv[y0:y1, x0:x1].repeat(SS, 0).repeat(SS, 1), val)
val = np.where(dash(edge_out), 128, val)
val = np.where(shadow, np.minimum(val, np.where(shadow_h, 110, 200)), val)
val = np.where(trunk, np.where(trunk_h, 150, 216), val)
val = np.where(trunk_e, 92, val)
val = np.where(tree, tshade, val)
val = np.where(dash(tedge), 128, val)

down = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((x1 - x0, y1 - y0), Image.BOX))
o = down(paint)
v = down(val * paint) / np.maximum(o, 1e-3)
reg = cv[y0:y1, x0:x1]
reg[:] = reg * (1 - o) + v * o

np.save(f"{HERE}/herd/pre_light.npy", cv)                      # for herd_photo.py
# ---- gradual lightening to the right (2026-12-12): less drawing detail the further right - thin dark strokes fade first
# (grey closing removes strokes thinner than ~3-5 px), then the remaining dark areas are lifted towards the paper tone
FX0, FX1 = 1850, 2600
HH, WW = cv.shape
t = np.clip((np.arange(WW) - FX0) / (FX1 - FX0), 0, 1)
t = (t * t * (3 - 2 * t))[None, :]                             # smoothstep
_ly = np.load(f"{HERE}/herd/line_y.npy")[:WW]                 # crown line from herd_right.py
t = t * np.clip((_ly[None, :] + 70 - np.arange(HH)[:, None]) / 110, 0, 1)   # village and the crowns at its edge (road segment stays)
c3 = grey_closing(cv, size=(3, 3)); c5 = grey_closing(cv, size=(5, 5))
simp = np.where(t < 0.5, cv + (c3 - cv) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
simp = cv + (simp - cv) * np.clip(t * 4, 0, 1)
simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
lift = 0.55 * t                                                # how much of the remaining darkness is removed
cv = simp + (250 - simp) * lift * np.clip((250 - simp) / 250, 0, 1) ** 0.6
g8 = np.clip(cv, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended.webp", quality=92, method=6)
a = prev[..., 3:4] / 255.0; bg = np.array([241, 239, 234], np.float32)
comp = (np.repeat(cv[..., None], 3, 2) * a + bg * (1 - a)).astype(np.uint8)
Image.fromarray(comp).crop((1250, 1250, 2150, 1560)).resize((1080, 372), Image.LANCZOS).save(f"{HERE}/herd/z_new2.png")
Image.fromarray(comp).crop((1700, 1300, 2150, 1520)).resize((1125, 550), Image.LANCZOS).save(f"{HERE}/herd/z_zoom.png")
Image.fromarray(comp).resize((1300, 972), Image.LANCZOS).save(f"{HERE}/out/herd-caly.png")
Image.fromarray(comp).resize((1300, 972), Image.LANCZOS).crop((500, 430, 1250, 800)).save(f"{HERE}/herd/z_ctx.png")
Image.fromarray(comp).crop((1500, 500, 2600, 1300)).save(f"{HERE}/herd/z_fade.png")
print("ok")
