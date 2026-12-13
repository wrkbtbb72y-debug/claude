"""Herd: right part drawn from the user's Google Maps photo (2026-12-13), procedural pen-and-hatch stylisation
matched to the original drawing (measured: outlines ~115, hatch period 5.6 px '\\' in the foreground, 3.75 px '/' in the
middle distance, vertical 5.3 px near the horizon, paper ~248). Photo registered to canvas: (636.6, 257) + 1.3133 * px.
-> herd/photo_draw.npy (canvas coords, WMAX wide) + herd/photo_hz.npy (horizon row per column)."""
import os, numpy as np, cv2
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter, label, binary_dilation, uniform_filter, maximum_filter1d
HERE = os.path.dirname(os.path.abspath(__file__))
S, OX, OY = 1.3133, 636.6, 257.0
WMAX, H = 3300, 1944
photo = Image.open(f"{HERE}/../herdphoto/photo_raw.webp").convert("RGB")
pc = np.array(photo.transform((WMAX, H), Image.AFFINE, (1 / S, 0, -OX / S, 0, 1 / S, -OY / S), Image.BICUBIC, fillcolor=(0, 0, 0)))
X0, Y1 = 1700, 1706
reg = np.ascontiguousarray(pc[:, X0:])
r, g, b = [reg[..., i].astype(np.float32) for i in range(3)]
# horizon: first non-sky row per column
sky = (b > r + 25) & (b > 170)
hz = np.argmin(sky[300:700], 0) + 300
hz = median_filter(hz, 31).astype(np.float32); hz = gaussian_filter(hz, 4)
# flatten into blobs (like the drawing's tree/house shapes)
ms = cv2.pyrMeanShiftFiltering(reg, sp=9, sr=26, maxLevel=1)
ms = cv2.bilateralFilter(ms, 7, 30, 5)
lum = (0.3 * ms[..., 0] + 0.59 * ms[..., 1] + 0.11 * ms[..., 2]).astype(np.float32)
hh, ww = lum.shape
yy = np.arange(hh, dtype=np.float32)[:, None] + np.zeros((1, ww), np.float32)
xx = np.arange(ww, dtype=np.float32)[None, :] + X0 + np.zeros((hh, 1), np.float32)
below = yy > hz[None, :] + 1
# tone classes by local percentiles (row bands), so the far forest and the near village get the same mix of tones
def band_pct(q):
    out = np.zeros(hh, np.float32)
    for y in range(hh):
        y0, y1 = max(0, y - 60), min(hh, y + 60)
        v = lum[y0:y1][below[y0:y1]]
        out[y] = np.percentile(v, q) if v.size > 500 else np.nan
    m = np.isnan(out); out[m] = np.interp(np.nonzero(m)[0], np.nonzero(~m)[0], out[~m]); return out
# vegetation is drawn white (lit crowns) with only its shadows hatched; roofs/roads keep the plain tone mapping
hsv = cv2.cvtColor(ms, cv2.COLOR_RGB2HSV).astype(np.float32)
veg = gaussian_filter(((hsv[..., 0] > 18) & (hsv[..., 0] < 95) & (hsv[..., 1] > 45)).astype(np.float32), 2) > 0.5
QV1, QV2 = float(os.environ.get("QV1", "38")), float(os.environ.get("QV2", "9"))
Q1, Q2 = float(os.environ.get("Q1", "46")), float(os.environ.get("Q2", "14"))
T1 = np.where(veg, band_pct(QV1)[:, None], band_pct(Q1)[:, None])
T2 = np.where(veg, band_pct(QV2)[:, None], band_pct(Q2)[:, None])
cls = np.where(lum < T2, 2, np.where(lum < T1, 1, 0)).astype(np.uint8)
# rounder, bigger blobs: smooth the one-hot class maps and take the strongest
oh = np.stack([gaussian_filter((cls == c).astype(np.float32), 2.2) for c in range(3)]); cls = oh.argmax(0).astype(np.uint8)
for c, mina in ((1, 160), (2, 120)):
    lab, n = label(cls == c); sz = np.bincount(lab.ravel()); small = (sz < mina); small[0] = False
    cls[small[lab]] = 0 if c == 1 else 1
# depth zones by row: far (vertical hatch) -> middle ('/') -> foreground ('\\')
far = np.clip((700 - yy) / 140, 0, 1)
fg = np.clip((yy - 1080) / 160, 0, 1)
mid = np.clip(1 - far - fg, 0, 1)
def hatch(p, dirn, w=0.18):
    t = (xx + dirn * yy) / p if dirn is not None else xx / p
    s = np.abs((t % 1.0) - 0.5) * 2            # 0 on the line centre
    return np.clip((w * 2 - (1 - s)) / (w * 2), 0, 1) * 0 + np.clip(1 - (1 - s) / (w * 2), 0, 1) * 0 + np.clip((s - (1 - 2 * w)) / (2 * w), 0, 1)
def lines(p, dirn):
    t = (xx + dirn * yy) / p if dirn != 0 else xx / p
    d = np.abs((t % 1.0) - 0.5) * p            # distance (px) to the nearest line along the normal (approx)
    d = d * (1.0 / np.sqrt(2) if dirn != 0 else 1.0)
    return np.clip(1.1 - d, 0, 1)              # ~1 px wide anti-aliased line
hz_far, hz_mid, hz_fg = lines(5.3, 0), lines(3.75, 1), lines(5.6, -1)
H1 = far * hz_far + mid * hz_mid + fg * hz_fg
H2 = far * np.maximum(hz_far, lines(5.3, 0.15)) + mid * np.maximum(hz_mid, lines(3.75, -1) * 0.6) + fg * np.maximum(hz_fg, lines(5.6, 1) * 0.6)
paper = 248.0
out = np.full((hh, ww), paper, np.float32) - 85 * far * hz_far   # far band: light vertical hatch everywhere (as in the original)
out = np.where(cls == 1, paper - 105 * H1, out)
out = np.where(cls == 2, (paper - 52) - 90 * H2, out)
soft = gaussian_filter(out, 1.6); out = out * (1 - 0.7 * far) + soft * (0.7 * far)       # far band: soft washes like the original
# outlines: class boundaries + strong photo edges (houses, roads)
edge = np.zeros((hh, ww), bool)
for dy, dx in ((0, 1), (1, 0)):
    d = cls != np.roll(np.roll(cls, dy, 0), dx, 1); edge |= d
edge = binary_dilation(edge, iterations=1) & ~binary_dilation(edge, iterations=0) if False else edge
gx = cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=3)
gm = np.hypot(gx, gy)
can = cv2.Canny(ms[..., 1], 70, 150) > 0
lab, n = label(binary_dilation(can, iterations=1)); sz = np.bincount(lab.ravel()); keep = sz >= 60; keep[0] = False
can &= keep[lab]                                             # only longer strong edges (houses, roads)
cv2_l = np.clip(lum, 0, 255).astype(np.uint8)
crown = (cv2.Canny(cv2_l, 18, 45) > 0) & binary_dilation(veg, iterations=2)    # tree crown outlines inside vegetation
lab, n = label(binary_dilation(crown, iterations=1)); sz = np.bincount(lab.ravel()); keep = sz >= 70; keep[0] = False
crown &= keep[lab] & ~edge & ~can
oc = np.clip(gaussian_filter(crown.astype(np.float32), 0.6) * 2.0, 0, 1)
out = out * (1 - oc) + 138 * oc
ol = gaussian_filter((edge | can).astype(np.float32), 0.6)
ol = np.clip(ol * 2.0, 0, 1) * (1 - 0.45 * far)
out = out * (1 - ol) + 120 * ol
# smooth (blurred / featureless) vegetation in the photo: draw crowns as wobbly cells with a hatched shadow side
from scipy.spatial import cKDTree
rawl = (0.3 * r + 0.59 * g + 0.11 * b)
lstd = np.sqrt(np.maximum(uniform_filter(rawl ** 2, 9) - uniform_filter(rawl, 9) ** 2, 0))
greenish = (hsv[..., 0] > 18) & (hsv[..., 0] < 100) & (hsv[..., 1] > 25)
smooth = greenish & (lstd > 5) & below & (yy > hz[None, :] + 40)     # foliage (textured), not flat meadows
smooth = gaussian_filter(smooth.astype(np.float32), 4) > 0.55
rc = np.random.default_rng(9); pts = []
y = 0.0
while y < hh:
    sp = 14 + 26 * np.clip((y - 450) / 900, 0, 1)            # crown size grows towards the viewer
    for x in np.arange(0, ww, sp): pts.append((x + rc.uniform(-0.4, 0.4) * sp, y + rc.uniform(-0.35, 0.35) * sp, sp * rc.uniform(0.75, 1.35)))
    y += sp * 0.8
pts = np.array(pts); tree = cKDTree(pts[:, :2])
nx = gaussian_filter(rc.standard_normal((hh, ww)), 3) * 9; ny = gaussian_filter(rc.standard_normal((hh, ww)), 3) * 9
q = np.stack([(xx - X0 + nx).ravel(), (yy + ny).ravel()], 1)
dd, ii = tree.query(q, k=7)
rad = pts[ii, 2] * 0.66
inside = dd < rad
cyk = np.where(inside, pts[ii, 1], -1e9)                      # crowns lower in the picture are in front
pick = cyk.argmax(1); anyin = inside.any(1)
lab_ = np.where(anyin, ii[np.arange(len(ii)), pick], -1).reshape(hh, ww)
cellb = np.zeros((hh, ww), np.float32)
for dy, dx in ((0, 1), (1, 0), (1, 1)):
    cellb = np.maximum(cellb, (lab_ != np.roll(np.roll(lab_, dy, 0), dx, 1)).astype(np.float32))
cellb = np.clip(gaussian_filter(cellb, 0.5) * 1.8, 0, 1)
li = np.maximum(lab_, 0); spl = pts[li, 2]; cxp = pts[li, 0]; cyp = pts[li, 1]
side = ((xx - X0 + nx - cxp) * 0.6 + (yy + ny - cyp) * 0.8) / (spl * 0.66)   # shadow towards bottom-right
shade = np.clip((side - 0.3) / 0.35, 0, 1) * lines(3.75, 1) * (lab_ >= 0)
sm = smooth & (cls == 0)
Image.fromarray((np.dstack([veg, smooth, cls == 0]) * 255).astype(np.uint8)).resize((ww // 3, hh // 3)).save(f"{HERE}/herd/dbg_masks.png")
out = np.where(sm, out - 75 * shade * 0.8, out)
out = np.where(sm, out * (1 - cellb) + 142 * cellb, out)
# horizon line and sky
hzl = np.clip(1.6 - np.abs(yy - hz[None, :]), 0, 1)
out = np.where(below, out, paper)
out = out * (1 - hzl) + 105 * hzl
full = np.full((H, WMAX), paper, np.float32); full[:, X0:] = out
full[Y1:, :] = paper; full[:, 3258:] = paper
np.save(f"{HERE}/herd/photo_draw.npy", full); np.save(f"{HERE}/herd/photo_hz.npy", np.r_[np.full(X0, np.nan), hz])
g8 = np.clip(full, 0, 255).astype(np.uint8)
Image.fromarray(g8).crop((1700, 300, 3300, 1720)).resize((1200, 1065), Image.LANCZOS).save(f"{HERE}/herd/q_full.png")
Image.fromarray(g8).crop((2000, 650, 2700, 1150)).save(f"{HERE}/herd/q_zoom.png")
