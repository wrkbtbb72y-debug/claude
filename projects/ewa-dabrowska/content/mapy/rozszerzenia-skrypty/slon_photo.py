"""Słoneczny Stwór: right and bottom parts drawn from the user's Google Maps view (2026-12-13; photo pasted next to and under the
drawing in a composite, registered: canvas = (812, 267.2) + 1.464 * composite px; photo clean right of canvas x ~2200 and below
y ~1660 for x >= ~1250). Style measured from the original: water = wavy horizontal lines (~13 px), meadows = fine '\\' hatch
(3.5 px), trees = white crowns with thin outlines + grey stippled shadow blobs, far city = outlines only.
-> slon/photo_draw.npy, slon/photo_hz.npy, slon/photo_water.npy (canvas coords, WMAX wide)."""
import os, numpy as np, cv2
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter, label, binary_dilation, binary_opening, uniform_filter
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__))
S, OX, OY = 1.464, 812.0, 267.2
WMAX, H = 3300, 1944
shot = np.array(Image.open(f"{HERE}/../slonphoto/shot.webp").convert("RGB"))
pc = np.array(Image.fromarray(shot).transform((WMAX, H), Image.AFFINE, (1 / S, 0, -OX / S, 0, 1 / S, -OY / S), Image.BICUBIC, fillcolor=(0, 0, 0)))
X0 = 1150
reg = np.ascontiguousarray(pc[:, X0:])
r, g, b = [reg[..., i].astype(np.float32) for i in range(3)]
sky = (b > r + 25) & (b > 170)
hz = np.argmin(sky[200:700], 0) + 200
hz = gaussian_filter(median_filter(hz, 41).astype(np.float32), 4)
ms = cv2.pyrMeanShiftFiltering(reg, sp=8, sr=22, maxLevel=1)
ms = cv2.bilateralFilter(ms, 7, 30, 5)
lum = (0.3 * ms[..., 0] + 0.59 * ms[..., 1] + 0.11 * ms[..., 2]).astype(np.float32)
hsv = cv2.cvtColor(ms, cv2.COLOR_RGB2HSV).astype(np.float32)
hh, ww = lum.shape
yy = np.arange(hh, dtype=np.float32)[:, None] + np.zeros((1, ww), np.float32)
xx = np.arange(ww, dtype=np.float32)[None, :] + X0 + np.zeros((hh, 1), np.float32)
rawl = 0.3 * r + 0.59 * g + 0.11 * b
lstd = np.sqrt(np.maximum(uniform_filter(rawl ** 2, 11) - uniform_filter(rawl, 11) ** 2, 0))
skyp = (b > r + 15) & (b > 150) & (lstd < 7) & (yy < 620)
skyp = binary_opening(gaussian_filter(skyp.astype(np.float32), 1.5) > 0.5, iterations=2)
below = ~skyp & (yy > 380)                                        # buildings rise above the horizon
# water: brown, smooth, large
water = ((hsv[..., 0] < 25) | (hsv[..., 0] > 160)) & (hsv[..., 1] > 20) & (hsv[..., 1] < 140) & (lstd < 9) & below   # hue wraps (red-brown)
water = binary_opening(gaussian_filter(water.astype(np.float32), 3) > 0.5, iterations=3)
lab, n = label(water); sz = np.bincount(lab.ravel()); kk = sz > 20000; kk[0] = False; water = kk[lab]
from scipy.ndimage import binary_closing, binary_fill_holes
dk = (lambda r_: (lambda y_, x_: x_ * x_ + y_ * y_ <= r_ * r_)(*np.mgrid[-r_:r_ + 1, -r_:r_ + 1]))(12)
water = binary_fill_holes(binary_closing(water, structure=dk)); water = gaussian_filter(water.astype(np.float32), 5) > 0.5   # reflections inside the river stay water
green = (hsv[..., 0] > 25) & (hsv[..., 0] < 95) & (hsv[..., 1] > 40)
grass = (hsv[..., 0] > 28) & (hsv[..., 0] < 75) & (hsv[..., 1] > 45) & (hsv[..., 2] > 80) & ~water & below   # yellow-green meadow (trees are blue-grey here)
grass = gaussian_filter(grass.astype(np.float32), 2.5) > 0.5
def band_pct(q, m):
    out = np.zeros(hh, np.float32)
    for y in range(hh):
        y0, y1 = max(0, y - 60), min(hh, y + 60)
        v = lum[y0:y1][m[y0:y1]]
        out[y] = np.percentile(v, q) if v.size > 400 else np.nan
    mm = np.isnan(out)
    if (~mm).sum() == 0: return np.full((hh, 1), 128, np.float32)
    out[mm] = np.interp(np.nonzero(mm)[0], np.nonzero(~mm)[0], out[~mm]); return out[:, None]
land = below & ~water
shadow = (lum < band_pct(5, land)) & land
shadow = gaussian_filter(shadow.astype(np.float32), 1.5) > 0.5
lab, n = label(shadow); sz = np.bincount(lab.ravel()); kk = sz >= 50; kk[0] = False; shadow = kk[lab]
# dark patches touching the river but not the trees = reflections -> water
lab, n = label(shadow); wd = binary_dilation(water, iterations=4)
fd0 = binary_dilation((hsv[..., 0] > 70) & (hsv[..., 0] < 135) & (lstd > 4) & ~shadow, iterations=3)
tw = np.bincount(lab.ravel(), weights=wd.ravel(), minlength=n + 1); tf = np.bincount(lab.ravel(), weights=fd0.ravel(), minlength=n + 1)
refl = (tw > 0.3 * tf) & (tw > 0); refl[0] = False
water = water | refl[lab]; shadow = shadow & ~refl[lab]; land = below & ~water
foliage = land & ~grass & ~shadow & (hsv[..., 0] > 70) & (hsv[..., 0] < 135) & (lstd > 4)
foliage = gaussian_filter(foliage.astype(np.float32), 2) > 0.5
lab, n = label(foliage); sz = np.bincount(lab.ravel()); kk = sz >= 400; kk[0] = False; foliage = kk[lab]
grass = grass & ~foliage
paper = 245.0
def lines(p, dirn):            # dirn: 0 vertical, 'h' horizontal, +1 '/' , -1 '\\'
    if dirn == "h": t = yy / p; f = 1.0
    elif dirn == 0: t = xx / p; f = 1.0
    else: t = (xx + dirn * yy) / p; f = 1 / np.sqrt(2)
    return np.clip(1.1 - np.abs((t % 1.0) - 0.5) * p * f, 0, 1)
out = np.full((hh, ww), paper, np.float32)
# water: wavy horizontal lines
wy = yy + 2.2 * np.sin(xx / 37.0) + 1.3 * np.sin(xx / 13.0 + yy / 50.0)
wl = np.clip(1.0 - np.abs(((wy / 10.0) % 1.0) - 0.5) * 10.0, 0, 1)
out = np.where(water, paper - 16 * wl, out)   # like the original river: faint lines ~10 px
# meadow: fine '\\' hatch, darker grass -> stronger
gt = np.clip((band_pct(85, grass) - lum) / 40.0, 0.25, 1)
out = np.where(grass, paper - 70 * gt * lines(3.5, -1), out)
# foliage: white crowns (front = lower) with thin outlines
rc = np.random.default_rng(9); pts = []; y = float(hz.min())
while y < hh:
    dep = np.clip((y - 420) / 1100, 0, 1); sp = 10 + 34 * dep
    for x in np.arange(0, ww, sp): pts.append((x + rc.uniform(-0.4, 0.4) * sp, y + rc.uniform(-0.35, 0.35) * sp, sp * rc.uniform(0.75, 1.35)))
    y += sp * 0.75
pts = np.array(pts); tree = cKDTree(pts[:, :2])
nx = gaussian_filter(rc.standard_normal((hh, ww)), 3) * 6; ny = gaussian_filter(rc.standard_normal((hh, ww)), 3) * 6
q = np.stack([(xx - X0 + nx).ravel(), (yy + ny).ravel()], 1)
dd, ii = tree.query(q, k=7)
inside = dd < pts[ii, 2] * 0.68
pick = np.where(inside, pts[ii, 1], -1e9).argmax(1)
lab_ = np.where(inside.any(1), ii[np.arange(len(ii)), pick], -1).reshape(hh, ww)
cellb = np.zeros((hh, ww), np.float32)
for dy, dx in ((0, 1), (1, 0), (1, 1)):
    cellb = np.maximum(cellb, (lab_ != np.roll(np.roll(lab_, dy, 0), dx, 1)).astype(np.float32))
li = np.maximum(lab_, 0); cyp = pts[li, 1]; cxp = pts[li, 0]; spl = pts[li, 2]
side = ((xx - X0 + nx - cxp) * 0.5 + (yy + ny - cyp) * 0.85) / (spl * 0.68)
fol = paper - 40 * np.clip((side - 0.35) / 0.35, 0, 1) * lines(3.5, -1)
cw = (0.5 + 0.35 * np.clip((yy - 420) / 1100, 0, 1)) * cellb   # far crowns: softer outlines
fol = fol * (1 - cw) + 150 * cw
out = np.where(foliage, fol, out)
# shadows: grey stippled blobs with outline
st = (np.random.default_rng(5).random((hh, ww)) < 0.35)
sh = paper - 6 * st - 58 * lines(3.0, 1)   # hatch, not grey fill (as the original's dark patches)
out = np.where(shadow, sh, out)
edge = np.zeros((hh, ww), bool)
for m in (shadow, water, foliage & ~binary_dilation(grass, iterations=0) if False else foliage):
    edge |= m ^ binary_dilation(m, iterations=1)
edge &= below
edge &= ~(binary_dilation(water, iterations=3) & (xx < 2270))   # no outline where the river meets the drawing
can = cv2.Canny(ms[..., 1], 70, 150) > 0
lab, n = label(binary_dilation(can, iterations=1)); sz = np.bincount(lab.ravel()); kk = sz >= 80; kk[0] = False; can &= kk[lab] & ~water & ~grass
ol = np.clip(gaussian_filter((edge | can).astype(np.float32), 0.6) * 2.0, 0, 1)
out = out * (1 - ol) + 140 * ol
out = np.where(below, out, paper)
full = np.full((H, WMAX), paper, np.float32); full[:, X0:] = out
Yend = int(OY + 1227 * S) - 3
full[Yend:, :] = paper; full[:, 3735:] = paper
bf = np.zeros((H, WMAX), bool); bf[:, X0:] = below; bf[Yend:] = False; np.save(f"{HERE}/slon/photo_below.npy", bf)
np.save(f"{HERE}/slon/photo_draw.npy", full); np.save(f"{HERE}/slon/photo_hz.npy", np.r_[np.full(X0, np.nan), hz])
g8 = np.clip(full, 0, 255).astype(np.uint8)
Image.fromarray(g8).crop((1150, 300, 3300, 1944)).resize((1075, 822), Image.LANCZOS).save(f"{HERE}/slon/q_full.png")
Image.fromarray(g8).crop((2300, 650, 3000, 1150)).save(f"{HERE}/slon/q_zoom.png")
