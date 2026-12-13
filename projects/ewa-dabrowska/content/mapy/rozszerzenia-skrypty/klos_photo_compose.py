"""Kłos: join the photo-based drawing (klos_photo.py) with the current canvas (klos_bands2.py with NOSIMP=1 -> klos/pre_light.npy),
then the gradual simplification to the right stretched over the new width. Seam = min-error path per row in x 2150-2330 (the
photo is clean from x ~2213), blobby 40 px transition. Width 3258 (same as Herd). -> out/location-klos-v3-map-extended-wide.{webp,png}"""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, grey_closing
HERE = os.path.dirname(os.path.abspath(__file__))
WMAX, H, WW = 3300, 1944, 3258
base = np.full((H, WMAX), 246, np.float32); base[:, :2600] = np.load(f"{HERE}/klos/pre_light.npy")
new = np.load(f"{HERE}/klos/photo_draw.npy")
YB = int(np.load(f"{HERE}/klos/photo_y1.npy")[0])
fadeb = np.clip(1 - (np.arange(YB, H) - YB) / 110.0, 0, 1)[:, None]
new[YB:] = 246 - (246 - new[YB - (np.arange(YB, H) - YB) - 1]) * fadeb
# sky band: mirrored tiling of the original sky past x 1990; above the photo horizon take the current canvas
xs_ = np.arange(1990, WMAX); src = 1990 - (600 - np.abs(((xs_ - 1990) % 1200) - 600))
hz = np.nan_to_num(np.load(f"{HERE}/klos/photo_hz.npy"), nan=0.0); hz = np.r_[hz, np.full(max(0, WMAX - len(hz)), hz[-1])][:WMAX]
base[:430, 1990:] = base[:430, src]
new = np.where(np.arange(H)[:, None] < hz[None, :] - 2, base, new)
k = float(os.environ.get("TK", "1.0")); new = 246 - (246 - new) * k
CX0, CX1 = 2265, 2420
diff = gaussian_filter(np.abs(base - new), 3)[:, CX0:CX1]
cost = diff + 0.08 * np.abs(np.arange(CX0, CX1) - 2300)[None, :]
acc = cost.copy(); bt = np.zeros(acc.shape, int); w = acc.shape[1]
for i in range(1, H):
    st = np.stack([np.r_[np.inf, np.inf, acc[i - 1, :-2]], np.r_[np.inf, acc[i - 1, :-1]], acc[i - 1], np.r_[acc[i - 1, 1:], np.inf], np.r_[acc[i - 1, 2:], np.inf, np.inf]])
    kk = st.argmin(0); acc[i] += st[kk, np.arange(w)]; bt[i] = kk - 2
cut = np.zeros(H, int); j = int(acc[-1].argmin())
for i in range(H - 1, -1, -1):
    cut[i] = j + CX0; j = int(np.clip(j + bt[i, j], 0, w - 1))
# ragged boundary: the cut wobbles (forest-edge like), base clumps that reach it get a drawn outline as their end,
# new clumps starting at it too
yv = np.arange(H, dtype=np.float32); rq = np.random.default_rng(6)
lump = 16 * np.sin(yv / 21 + 1.3) + 9 * np.sin(yv / 8.5 + 0.4) + gaussian_filter(rq.standard_normal(H), 3) * 10
cutw = cut + lump.astype(int)
xs = np.arange(WMAX)[None, :]
left = xs < cutw[:, None]
wnew = gaussian_filter((~left).astype(np.float32), 1.0)
cb = (gaussian_filter(base, 4) < 226) & (gaussian_filter(new, 4) > 234)   # base clump ending into light new ground                                   # base clump (tree rows, forest belt)
cn = np.load(f"{HERE}/klos/photo_clump.npy")
from scipy.ndimage import binary_dilation
bnd = left ^ binary_dilation(left, structure=np.ones((3, 3), bool))       # pixels just right of the cut
bnd_l = (~left) ^ binary_dilation(~left, structure=np.ones((3, 3), bool))  # just left of it
olb = (bnd_l & cb) | (bnd & cn)
olw = np.clip(gaussian_filter(olb.astype(np.float32), 0.7) * 2.0, 0, 1)
# lower area (forest slope, y > ~840): no hard line - the old texture dissolves into the new ground over ~200 px (done by x 2580: the old canvas ends at 2600) in
# irregular patches (the old extension behind the cut continues the texture)
nz = gaussian_filter(np.random.default_rng(11).standard_normal((H, WMAX)), 14); nz /= nz.std()
d = (xs - cutw[:, None]).astype(np.float32)
lf = gaussian_filter(np.random.default_rng(12).standard_normal(H), 40); lf = 40 + 40 * np.clip(lf / lf.std(), -1, 1)
pw = (d - lf[:, None]) / 230.0 + 0.3 * nz
ww = np.clip(pw / 0.55, 0, 1)
ww = np.maximum(ww, np.clip((xs - 2470) / 110.0, 0, 1))   # the old canvas ends at x 2600; ww = ww * ww * (3 - 2 * ww); ww = np.where(d < 0, 0.0, ww)
ww = gaussian_filter(ww, 1.5)
lowr = np.clip((yv - 800) / 80, 0, 1)[:, None]
wnew = wnew * (1 - lowr) + ww * lowr
olw = olw * (1 - lowr)
cv = base * (1 - wnew) + new * wnew
cv = (cv * (1 - olw) + 118 * olw)[:, :WW]
# gradual simplification to the right (as klos_bands2.py, ramp stretched to the new width; new part: whole height)
FX0, FX1 = 2050, WW
t = np.clip((np.arange(WW) - FX0) / (FX1 - FX0), 0, 1); t = (t * t * (3 - 2 * t))[None, :]
vert = np.maximum(np.clip((1060 - np.arange(H)) / 110, 0, 1)[:, None], np.clip((np.arange(WW) - 2300) / 150, 0, 1)[None, :])
t = t * vert
c3 = grey_closing(cv, size=(3, 3)); c5 = grey_closing(cv, size=(5, 5))
simp = np.where(t < 0.5, cv + (c3 - cv) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
# fine field hatch keeps its tone further right (closing would erase it): blend toward a blur of the drawing instead
blur = gaussian_filter(cv, 1.3)
simp = simp * 0.45 + (cv + (blur - cv) * np.clip(t * 2, 0, 1)) * 0.55
cv = simp + (250 - simp) * (0.6 * t) * np.clip((250 - simp) / 250, 0, 1) ** 0.6
f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * np.clip(t, 0, 1)))))
x, y = np.arange(WW), np.arange(H)
a8 = np.round(255 * (f((324 - y) / (324 * 0.6)) * f((y - 1620) / (324 * 0.6)))[:, None] * f((x - 2500) / 720)[None, :]).astype(np.uint8)
g8 = np.clip(cv, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-klos-v3-map-extended-wide.webp", quality=92, method=6)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-klos-v3-map-extended-wide.png")
comp = (g8[..., None] * (a8[..., None] / 255.0) + np.array([243, 242, 239]) * (1 - a8[..., None] / 255.0)).astype(np.uint8)
Image.fromarray(comp).resize((1629, 972), Image.LANCZOS).save(f"{HERE}/klos/w_full.png")
Image.fromarray(comp).crop((1700, 330, 2900, 1430)).save(f"{HERE}/klos/w_seam.png")
