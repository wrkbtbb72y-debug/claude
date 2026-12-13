"""Kłos: right part drawn from the user's Google Maps view (2026-12-13; the photo was pasted next to the drawing in a composite,
registered to the canvas: canvas = (1007, 249.8) + 1.34 * composite px; photo is clean right of composite x ~900 = canvas ~2213).
Procedural pen-and-hatch stylisation in the Kłos style: shrub/tree clumps = outlined groups of small round crowns with a
vertical-hatched shadow side (5.5 px), meadows = paper with faint vertical lines (4.75 px) and sparse dots, far fields =
horizontal lines (11 px). -> klos/photo_draw.npy (canvas coords, WMAX wide) + klos/photo_hz.npy."""
import os, numpy as np, cv2
from PIL import Image
from scipy.ndimage import gaussian_filter, median_filter, label, binary_dilation, uniform_filter
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__))
S, OX, OY = 1.34, 1007.0, 249.8
WMAX, H = 3300, 1944
shot = np.array(Image.open(f"{HERE}/../klosphoto/shot.webp").convert("RGB"))
ui = np.zeros(shot.shape[:2], np.uint8)
for x0, y0, x1, y1 in ((1275, 1078, 1435, 1120), (1785, 1092, 2000, 1135), (0, 1116, 2000, 1135)):
    ui[y0:y1, x0:x1] = 255
shot = cv2.inpaint(shot, ui, 6, cv2.INPAINT_TELEA)
pc = np.array(Image.fromarray(shot).transform((WMAX, H), Image.AFFINE, (1 / S, 0, -OX / S, 0, 1 / S, -OY / S), Image.BICUBIC, fillcolor=(0, 0, 0)))
X0, Y1 = 1900, int(OY + 1116 * S) - 4
reg = np.ascontiguousarray(pc[:, X0:])
r, g, b = [reg[..., i].astype(np.float32) for i in range(3)]
sky = (b > r + 25) & (b > 170)
hz = np.argmin(sky[250:650], 0) + 250
hz = gaussian_filter(median_filter(hz, 31).astype(np.float32), 4)
ms = cv2.pyrMeanShiftFiltering(reg, sp=7, sr=20, maxLevel=1)
ms = cv2.bilateralFilter(ms, 7, 30, 5)
lum = (0.3 * ms[..., 0] + 0.59 * ms[..., 1] + 0.11 * ms[..., 2]).astype(np.float32)
hh, ww = lum.shape
yy = np.arange(hh, dtype=np.float32)[:, None] + np.zeros((1, ww), np.float32)
xx = np.arange(ww, dtype=np.float32)[None, :] + X0 + np.zeros((hh, 1), np.float32)
below = (yy > hz[None, :] + 1) & (yy < Y1)
def band_pct(q):
    out = np.zeros(hh, np.float32)
    for y in range(hh):
        y0, y1 = max(0, y - 50), min(hh, y + 50)
        v = lum[y0:y1][below[y0:y1]]
        out[y] = np.percentile(v, q) if v.size > 500 else np.nan
    m = np.isnan(out); out[m] = np.interp(np.nonzero(m)[0], np.nonzero(~m)[0], out[~m]); return out[:, None]
QC = float(os.environ.get("QC", "24"))
dark = (lum < band_pct(QC)) & below
dark = gaussian_filter(dark.astype(np.float32), 1.8) > 0.5
lab, n = label(dark); sz = np.bincount(lab.ravel()); depth = np.clip((yy - hz[None, :]) / 700, 0, 1)
mina = 25 + 220 * depth
keep = sz[lab] >= mina; keep[lab == 0] = False; clump = keep
far = np.clip((hz[None, :] + 170 - yy) / 90, 0, 1) * below
def lines(p, horizontal=False):
    t = (yy if horizontal else xx) / p
    d = np.abs((t % 1.0) - 0.5) * p
    return np.clip(1.1 - d, 0, 1)
paper = 246.0
out = np.full((hh, ww), paper, np.float32)
# meadows: darker (pinkish / dense) parts get faint vertical lines, the rest stays paper; far fields horizontal lines
mt = np.clip((band_pct(62) - lum) / (band_pct(62) - band_pct(QC) + 1e-3), 0, 1) * below * ~clump
def diag(p):                                      # '\\' hatch like the drawn fields (period ~3.4 px, measured)
    t = (xx - yy) / (p * np.sqrt(2)); d = np.abs((t % 1.0) - 0.5) * p
    return np.clip(1.1 - d, 0, 1)
out -= (1 - far) * (62 + 30 * mt) * diag(3.4)                # fields toned like the left side (mean ~222)
out -= (1 - far) * 8 * lines(30.0, True)                     # faint furrows
out -= far * (16 + 30 * mt) * lines(11.0, True)
rd = np.random.default_rng(3).random((hh, ww))
dots = (rd < 0.004 * mt) & ~clump
out = np.where(binary_dilation(dots), out - 70, out)
# clumps: groups of small round crowns (front crown = lower one), shadow side hatched, outline around the whole clump
rc = np.random.default_rng(9); pts = []; y = float(hz.min())
while y < hh:
    dep = np.clip((y - 420) / 1000, 0, 1); sp = 7 + 16 * dep
    for x in np.arange(0, ww, sp): pts.append((x + rc.uniform(-0.4, 0.4) * sp, y + rc.uniform(-0.35, 0.35) * sp, sp * rc.uniform(0.8, 1.3)))
    y += sp * 0.75
pts = np.array(pts); tree = cKDTree(pts[:, :2])
nx = gaussian_filter(rc.standard_normal((hh, ww)), 2) * 3; ny = gaussian_filter(rc.standard_normal((hh, ww)), 2) * 3
q = np.stack([(xx - X0 + nx).ravel(), (yy + ny).ravel()], 1)
dd, ii = tree.query(q, k=7)
rad = pts[ii, 2] * 0.7; inside = dd < rad
pick = np.where(inside, pts[ii, 1], -1e9).argmax(1)
lab_ = np.where(inside.any(1), ii[np.arange(len(ii)), pick], -1).reshape(hh, ww)
cellb = np.zeros((hh, ww), np.float32)
for dy, dx in ((0, 1), (1, 0), (1, 1)):
    cellb = np.maximum(cellb, (lab_ != np.roll(np.roll(lab_, dy, 0), dx, 1)).astype(np.float32))
li = np.maximum(lab_, 0); cyp = pts[li, 1]; spl = pts[li, 2]
lower = np.clip(((yy + ny - cyp) / (spl * 0.7) + 0.1) / 0.5, 0, 1)
vdark = np.clip((band_pct(QC * 0.45) - lum) / 12 + 0.5, 0, 1)            # darkest parts of a clump: denser shadow
cl = 208 - 70 * lower * lines(5.5) - 40 * vdark - 22 * vdark * lines(5.5)
cl = cl * (1 - cellb * 0.9) + 128 * cellb * 0.9
# clumps take the hedgerow texture of the drawing (mirrored tiling, own offset per clump; far rows vs front belt source)
basep = np.load(f"{HERE}/klos/pre_light.npy")
s1 = basep[525:565, 1650:2290]; s2 = basep[730:820, 1800:2290]
labc, nc = label(clump); ro = np.random.default_rng(17)
oxm = ro.integers(0, 2000, nc + 1)[labc]; oym = ro.integers(0, 400, nc + 1)[labc]
def samp(src):
    h_, w_ = src.shape
    sy = (yy.astype(int) + oym) % (2 * h_); sy = np.where(sy >= h_, 2 * h_ - 1 - sy, sy)
    sx = (xx.astype(int) + oxm) % (2 * w_); sx = np.where(sx >= w_, 2 * w_ - 1 - sx, sx)
    return src[sy, sx]
wsrc = np.clip((yy - 600) / 80, 0, 1)
tex = samp(s1) * (1 - wsrc) + samp(s2) * wsrc
cl = tex * 0.85 + cl * 0.15
out = np.where(clump, cl, out)
edge = clump ^ binary_dilation(clump, iterations=1)
ol = np.clip(gaussian_filter(edge.astype(np.float32), 0.6) * 2.2, 0, 1)
out = out * (1 - ol) + 118 * ol
# roads / field edges: long strong edges only
can = cv2.Canny(ms[..., 1], 80, 170) > 0
lab, n = label(binary_dilation(can, iterations=1)); sz = np.bincount(lab.ravel()); k = sz >= 140; k[0] = False
can &= k[lab] & ~clump
oc = np.clip(gaussian_filter(can.astype(np.float32), 0.6) * 1.8, 0, 1) * 0.8
out = out * (1 - oc) + 150 * oc
hzl = np.clip(1.6 - np.abs(yy - hz[None, :]), 0, 1)
out = np.where(yy > hz[None, :] + 1, out, paper)
out = out * (1 - hzl) + 110 * hzl
full = np.full((H, WMAX), paper, np.float32); full[:, X0:] = out; full[Y1:, :] = paper
np.save(f"{HERE}/klos/photo_draw.npy", full); np.save(f"{HERE}/klos/photo_hz.npy", np.r_[np.full(X0, np.nan), hz]); np.save(f"{HERE}/klos/photo_y1.npy", np.array([Y1]))
cm = np.zeros((H, WMAX), bool); cm[:, X0:] = clump; np.save(f"{HERE}/klos/photo_clump.npy", cm)
g8 = np.clip(full, 0, 255).astype(np.uint8)
Image.fromarray(g8).crop((1900, 330, 3300, 1760)).resize((980, 1001), Image.LANCZOS).save(f"{HERE}/klos/q_full.png")
Image.fromarray(g8).crop((2300, 700, 2900, 1150)).save(f"{HERE}/klos/q_zoom.png")
