"""Herd: join the photo-based drawing (herd_photo2.py) with the current canvas (herd_road.py before lightening),
then the same lightening as before (herd_road.py end + herd_corner.py). Seam = min-error path per row in x 1960-2230;
the road segment that comes out from under the crown (x 1825-2200, y 1340-1480) is kept from the current canvas.
-> out/location-herd-v3-map-extended-photo.webp (2600 wide, for Framer) and out/herd-photo-wide.png (preview, to 3258)."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, grey_closing, binary_opening, binary_dilation, binary_fill_holes, label
HERE = os.path.dirname(os.path.abspath(__file__))
WMAX, H = 3300, 1944
base = np.full((H, WMAX), 248, np.float32); base[:, :2600] = np.load(f"{HERE}/herd/pre_light.npy")
new = np.load(f"{HERE}/herd/photo_draw.npy")
# bottom: photo ends at row 1706 -> mirror the rows above (this band fades out)
YB = 1704
fadeb = np.clip(1 - (np.arange(YB, H) - YB) / 110.0, 0, 1)[:, None]
new[YB:] = 248 - (248 - new[YB - (np.arange(YB, H) - YB) - 1]) * fadeb
# sky band: past x 2600 continue the current one (mirrored columns), and above the photo horizon take it as is
xs_ = np.arange(1990, WMAX); src = 1990 - np.abs(((xs_ - 1990) % 1200) - 600) + 600 - 600   # mirrored tiling of the original sky
src = 1990 - (600 - np.abs(((xs_ - 1990) % 1200) - 600))
base[:445, 1990:] = base[:445, src]
hz = np.load(f"{HERE}/herd/photo_hz.npy"); hz = np.nan_to_num(hz, nan=0.0)
hz = np.r_[hz, np.full(max(0, WMAX - len(hz)), hz[-1] if len(hz) else 0)][:WMAX]
skym = np.arange(H)[:, None] < (hz[None, :] - 2)
new = np.where(skym, base, new)
# tone match in the overlap (original drawing, x 1720-1960, rows 450-1600)
sl = (slice(450, 1600), slice(1720, 1960))
k = (248 - base[sl]).mean() / max((248 - new[sl]).mean(), 1e-3)
k = float(os.environ.get("TK", "0.85")); print("tone k (fixed)", k)
new = 248 - (248 - new) * k
# seam: dynamic programming over rows, cut column c -> x < c from base
CX0, CX1 = 1960, 2230
diff = gaussian_filter(np.abs(base - new), 3)[:, CX0:CX1]
cost = diff + 0.08 * np.abs(np.arange(CX0, CX1) - 2000)[None, :]
cost[1340:1480, :2205 - CX0] = 1e6                      # keep the road segment + its crown
acc = cost.copy(); bt = np.zeros(acc.shape, int); w = acc.shape[1]
for i in range(1, H):
    st = np.stack([np.r_[np.inf, np.inf, acc[i - 1, :-2]], np.r_[np.inf, acc[i - 1, :-1]], acc[i - 1], np.r_[acc[i - 1, 1:], np.inf], np.r_[acc[i - 1, 2:], np.inf, np.inf]])
    kk = st.argmin(0); acc[i] += st[kk, np.arange(w)]; bt[i] = kk - 2
cut = np.zeros(H, int); j = int(acc[-1].argmin())
for i in range(H - 1, -1, -1):
    cut[i] = j + CX0; j = int(np.clip(j + bt[i, j], 0, w - 1))
xs = np.arange(WMAX)[None, :]
rngn = np.random.default_rng(4)
noise = gaussian_filter(rngn.standard_normal((H, WMAX)), 9); noise /= noise.std()
fw = np.where(np.arange(H) < 950, 46.0, 6.0)[:, None]          # wider, blobby transition in the village / far band
wnew = np.clip((xs - cut[:, None] + fw / 2) / fw + 0.35 * noise * (fw > 10), 0, 1)
# foreground forest: keep whole white crowns of the current canvas that start left of the cut, so the boundary runs
# along drawn crown outlines instead of a straight line
crown_of = lambda a: binary_opening((gaussian_filter(a, 3) > 228) & (gaussian_filter(np.abs(a - gaussian_filter(a, 1.5)), 4) < 6), iterations=3)
cr = np.zeros((H, WMAX), bool); cr[:, 1700:2420] = crown_of(base[:, 1700:2420]); cr[:900] = False
cr = binary_fill_holes(cr)
lab, n = label(cr)
touch = np.unique(lab[:, 1700:1995]); touch = touch[touch > 0]
keep = np.isin(lab, touch); keep[:, :1700] = False
keep = binary_dilation(keep, iterations=4)                 # include the outline
wk = gaussian_filter(keep.astype(np.float32), 1.5)
wnew = wnew * (1 - wk)
np.save(f"{HERE}/herd/photo_keep.npy", keep)
cv = base * (1 - wnew) + new * wnew

def lighten(cv, Wd, FX1=2600, CX1=2300, FX0=1850, CX0=1700):
    HH, WW = cv.shape
    t = np.clip((np.arange(WW) - FX0) / (FX1 - FX0), 0, 1); t = (t * t * (3 - 2 * t))[None, :]
    ly = np.load(f"{HERE}/herd/line_y.npy"); ly = np.r_[ly, np.full(max(0, WW - len(ly)), ly[-1])][:WW]
    vert = np.clip((ly[None, :] + 70 - np.arange(HH)[:, None]) / 110, 0, 1)
    vert = np.maximum(vert, np.clip((np.arange(WW) - 2200) / 120, 0, 1)[None, :])   # new part: whole height
    t = t * vert
    c3 = grey_closing(cv, size=(3, 3)); c5 = grey_closing(cv, size=(5, 5))
    simp = np.where(t < 0.5, cv + (c3 - cv) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
    simp = cv + (simp - cv) * np.clip(t * 4, 0, 1)
    simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
    cv = simp + (250 - simp) * (0.55 * t) * np.clip((250 - simp) / 250, 0, 1) ** 0.6
    # herd_corner.py
    X0, X1, YA, YB = CX0, CX1, 820, 1010
    u = np.clip((np.arange(WW) - X0) / (X1 - X0), 0, 1); u = u * u * (3 - 2 * u)
    v = np.clip((YB - np.arange(HH)) / (YB - YA), 0, 1); v = v * v * (3 - 2 * v)
    w = u[None, :] * v[:, None]
    disk = lambda r: (lambda y, x: x * x + y * y <= r * r)(*np.mgrid[-r:r + 1, -r:r + 1])
    c5 = grey_closing(cv, footprint=disk(2)); c9 = grey_closing(cv, footprint=disk(4))
    s = np.where(w < 0.5, cv + (c5 - cv) * (w / 0.5), c5 + (c9 - c5) * ((w - 0.5) / 0.5))
    s = s + (gaussian_filter(s, 2.2) - s) * w
    return s + (250 - s) * (0.72 * w) * np.clip((250 - s) / 250, 0, 1) ** 0.5

np.save(f"{HERE}/herd/photo_cut.npy", cut)
out26 = lighten(cv[:, :2600].copy(), 2600)
prev = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended.webp").convert("RGBA"))
g8 = np.clip(out26, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-photo.webp", quality=92, method=6)
np.save(f"{HERE}/herd/photo_cv_wide.npy", cv[:, :3258])
gw = np.clip(cv[:, :3258], 0, 255).astype(np.uint8)
Image.fromarray(gw).save(f"{HERE}/out/herd-photo-wide.png")
Image.fromarray(gw).crop((1700, 300, 3258, 1800)).resize((1168, 1125), Image.LANCZOS).save(f"{HERE}/herd/r_wide.png")
Image.fromarray(np.clip(cv, 0, 255).astype(np.uint8)).crop((1850, 900, 2450, 1500)).save(f"{HERE}/herd/r_seam.png")

# ---- wide version (photo to x 3258): lightening ramps stretched over the new width, own right fade
WW = 3258
outw = lighten(cv[:, :WW].copy(), WW, FX1=WW, CX1=3150, FX0=2100, CX0=2250)
f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * np.clip(t, 0, 1)))))
XS, XE = int(os.environ.get("XS", "2500")), int(os.environ.get("XEF", "3220"))
x, y = np.arange(WW), np.arange(H)
ax = f((x - XS) / (XE - XS)); ay = f((324 - y) / (324 * 0.6)) * f((y - 1620) / (324 * 0.6))
a8 = np.round(255 * ay[:, None] * ax[None, :]).astype(np.uint8)
gw = np.clip(outw, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([gw, gw, gw, a8]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-wide.webp", quality=92, method=6)
Image.fromarray(np.dstack([gw, gw, gw, a8]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-wide.png")
comp = (gw[..., None] * (a8[..., None] / 255.0) + np.array([243, 242, 239]) * (1 - a8[..., None] / 255.0)).astype(np.uint8)
Image.fromarray(comp).resize((1629, 972), Image.LANCZOS).save(f"{HERE}/herd/w_full.png")
Image.fromarray(comp).crop((1700, 350, 2900, 1450)).save(f"{HERE}/herd/w_seam.png")
