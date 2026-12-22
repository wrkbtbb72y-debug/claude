"""Pełzacze: right part drawn from the Google Maps photo the user put next to the drawing (pelzphoto/shot.webp).
Registration (edge template match, corr 0.92): canvas = (807, 417) + 1.54 * shot px; photo clean right of shot x ~950.
Style measured from the original: forest = small white cells with grey rims on grey (cells ~8 px at the ridge, ~16 px in
front), darkest forest = dark spots; meadows = paper with scattered white crowns (outline + grey shadow); ridge = thin
double line. -> pelz/photo_draw.npy, photo_below.npy, photo_hz.npy (canvas coords, WMAX wide)."""
import os, numpy as np, cv2
from PIL import Image
from scipy.ndimage import gaussian_filter, label, binary_opening, binary_closing, binary_dilation, binary_fill_holes, uniform_filter
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__))
S, OX, OY = 1.54, 807.0, 417.0
WMAX, H, X0 = 3760, 1944, 2150
shot = np.array(Image.open(f"{HERE}/../pelzphoto/shot.webp").convert("RGB"))
sh, sw = shot.shape[:2]
hsv0 = cv2.cvtColor(shot, cv2.COLOR_RGB2HSV)
txt = (hsv0[..., 2] > 170) & (hsv0[..., 1] < 70); txt[:sh - 30] = False; txt[:, :780] = False; txt[:, 1080:] = False
shot = cv2.inpaint(shot, binary_dilation(txt, iterations=2).astype(np.uint8), 6, cv2.INPAINT_TELEA)   # "Image © Airbus"
ww = WMAX - X0
yy, xx = np.mgrid[0:H, X0:WMAX].astype(np.float32)
mx = (xx - OX) / S; my = (yy - OY) / S
valid = (mx >= 0) & (mx < sw - 1) & (my >= 0) & (my < sh - 1)
img = cv2.remap(shot, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
ms = cv2.pyrMeanShiftFiltering(img, 9, 18)
ms = cv2.bilateralFilter(ms, 7, 30, 7)
hsv = cv2.cvtColor(ms, cv2.COLOR_RGB2HSV).astype(np.float32)
V = hsv[..., 2]; Sa = hsv[..., 1]; Hh = hsv[..., 0]
sky = (Hh > 88) & (Hh < 118) & (V > 105) & (Sa > 40)   # incl. the hazy band at the horizon
sky = binary_opening(sky, iterations=2) | ~valid & (yy < OY + 5)
sky[yy < OY] = True
nsky = ~sky
hz = np.argmax(nsky & valid, axis=0).astype(np.float32)
hz = gaussian_filter(hz, 2)
below = (yy > hz[None, :] + 0) & valid
lum = gaussian_filter(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32), 1.0)
lm = gaussian_filter(lum, 6)
lstd = np.sqrt(np.clip(gaussian_filter(lum * lum, 4) - gaussian_filter(lum, 4) ** 2, 0, None))
# classes
clear = (Sa < 120) & (V > 95) & below                       # beige clearings, road, roofs
clear = binary_opening(clear, iterations=1)
def band_pct(p, m, ys=yy):                                  # percentile per depth band (rows)
    out = np.zeros(H, np.float32)
    for y0 in range(0, H, 60):
        sel = m[y0:y0 + 60]
        out[y0:y0 + 60] = np.percentile(lm[y0:y0 + 60][sel], p) if sel.sum() > 500 else np.nan
    out = np.where(np.isnan(out), np.nanmedian(out), out)
    return gaussian_filter(out, 2)[:, None]
meadow = (lm > band_pct(72, below & ~clear)) & (lstd < 14) & below & ~clear
meadow = gaussian_filter(meadow.astype(np.float32), 3) > 0.5
lab, n = label(meadow); sz = np.bincount(lab.ravel()); kk = sz > 1500; kk[0] = False; meadow = kk[lab]
meadow = binary_fill_holes(meadow) & ~clear & below
farm = (yy < hz[None, :] + 260)                                      # upper mountain: never meadow (uniform forest)
meadow &= ~farm
forest = below & ~meadow & ~clear
paper = 246.0
# --- forest cells ---------------------------------------------------------------------------------------------------
rc = np.random.default_rng(3); pts = []; y = float(hz.min())
def spc(y): return 6.5 + 8.0 * np.clip((y - 700) / 900, 0, 1)
while y < H:
    sp = spc(y)
    for x in np.arange(0, ww, sp): pts.append((x + rc.uniform(-0.45, 0.45) * sp, y + rc.uniform(-0.4, 0.4) * sp, sp * rc.uniform(0.36, 0.56)))
    y += sp * 0.82
pts = np.array(pts); tree = cKDTree(pts[:, :2])
nx = gaussian_filter(rc.standard_normal((H, ww)), 1.6) * 3.0; ny = gaussian_filter(rc.standard_normal((H, ww)), 1.6) * 3.0
q = np.stack([(xx - X0 + nx).ravel(), (yy + ny).ravel()], 1)
dd2, ii2 = tree.query(q, k=2); dd = dd2[:, 0].reshape(H, ww); d2 = dd2[:, 1].reshape(H, ww); ii = ii2[:, 0]; rr = pts[ii, 2].reshape(H, ww)
inside = np.clip((rr - dd) / 0.9 + 0.5, 0, 1)
vor = np.clip(1 - (d2 - dd) / 1.1, 0, 1) * inside                      # rim between touching cells
rim = np.maximum(np.clip(1 - np.abs(dd - rr) / 0.8, 0, 1), vor)
tone = np.clip((lm - band_pct(10, forest)) / (band_pct(75, forest) - band_pct(10, forest) + 1e-3), 0, 1)   # 0 dark .. 1 light forest
bg = 160 + 42 * tone + 14 * np.clip((yy - hz[None, :] - 260) / 200, 0, 1)   # lower forest a bit lighter
dark = (lm < band_pct(6, forest)) & forest
dark = gaussian_filter(dark.astype(np.float32), 1.2) > 0.5
lab, n = label(dark); sz = np.bincount(lab.ravel()); kk = sz >= 30; kk[0] = False; dark = kk[lab]
bg = np.where(dark, 125, bg)
cellv = 236 + 6 * tone
fo = bg * (1 - inside) + cellv * inside
fo = np.where(dark, np.minimum(fo, 150 + 60 * inside * 0.4), fo)
fo = fo * (1 - 0.7 * rim) + 135 * 0.7 * rim
fo = gaussian_filter(fo, 0.7)                                          # softer, like the original's grain
out = np.full((H, ww), paper, np.float32)
out = np.where(forest, fo, out)
# --- meadow trees: isolated dark blobs inside meadows -> white crowns with outline and grey shadow ---------------------------
mt = (lum < lm - 22) & meadow
mt = gaussian_filter(mt.astype(np.float32), 1.5) > 0.4
lab, n = label(mt); sz = np.bincount(lab.ravel()); kk = (sz >= 25) & (sz < 6000); kk[0] = False; mt = kk[lab]
cr = gaussian_filter(binary_dilation(mt, iterations=2).astype(np.float32), 2.0) > 0.45
shd = np.roll(np.roll(cr, 6, 0), 5, 1) & ~cr & meadow
out = np.where(shd, 205, out)
out = np.where(cr, 243, out)
# --- outlines: forest/meadow/clearing borders, crowns, long photo edges, double ridge line -----------------------------------
edge = np.zeros((H, ww), bool)
for m in (meadow, clear, cr):
    edge |= m ^ binary_dilation(m, iterations=1)
edge &= below
can = cv2.Canny(cv2.GaussianBlur(ms[..., 1], (0, 0), 1.2), 50, 120) > 0
lab, n = label(binary_dilation(can, iterations=1)); sz = np.bincount(lab.ravel()); kk = sz >= 300; kk[0] = False; can &= kk[lab] & ~forest & ~meadow
ol = np.clip(gaussian_filter((edge | can).astype(np.float32), 0.6) * 2.0, 0, 1)
out = out * (1 - ol) + 150 * ol
for off, v in ((0, 125), (5, 150)):
    d = np.abs(yy - (hz[None, :] + off))
    lw = np.clip(1.1 - d, 0, 1)
    out = out * (1 - lw) + v * lw
out = np.where(below | (np.abs(yy - hz[None, :] - 2.5) < 4), out, paper)
full = np.full((H, WMAX), paper, np.float32); full[:, X0:] = out
bf = np.zeros((H, WMAX), bool); bf[:, X0:] = below | (yy >= hz[None, :] - 1.5)
Yend = int(OY + sh * S) - 3; full[Yend:] = paper; bf[Yend:] = False; full[:, 3716:] = paper; bf[:, 3716:] = False
np.save(f"{HERE}/pelz/photo_draw.npy", full); np.save(f"{HERE}/pelz/photo_below.npy", bf)
np.save(f"{HERE}/pelz/photo_hz.npy", np.r_[np.full(X0, np.nan), hz])
g8 = np.clip(full, 0, 255).astype(np.uint8)
Image.fromarray(g8).crop((2150, 400, 3300, 1944)).resize((575, 772), Image.LANCZOS).save(f"{HERE}/pelz/q_full.png")
Image.fromarray(g8).crop((2400, 600, 3000, 1100)).save(f"{HERE}/pelz/q_zoom.png")
print("hz range", hz[200:1100].min(), hz[200:1100].max())
