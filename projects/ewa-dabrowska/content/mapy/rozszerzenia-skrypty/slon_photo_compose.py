"""Słoneczny Stwór: join the photo-based drawing (slon_photo.py) with the current canvas (slon_ext.py output): seam on the right
(min-error path in x 2215-2380, the photo is clean from ~2200) and under the original (min-error path in y 1650-1760 for x >= ~1300,
the photo is clean below ~1660 there). Wobbling cut, 3 px feather. Width 3258 like Herd/Kłos.
-> out/location-slon-v3-map-extended-wide.{webp,png}"""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, grey_closing
HERE = os.path.dirname(os.path.abspath(__file__))
WMAX, H, WW = 3300, 1944, 3258
b0 = np.array(Image.open(f"{HERE}/out/location-slon-v3-map-extended.webp").convert("L")).astype(np.float32)
base = np.full((H, WMAX), 245, np.float32); base[:, :2600] = b0
new = np.load(f"{HERE}/slon/photo_draw.npy"); below = np.load(f"{HERE}/slon/photo_below.npy")
# sky: rows above the buildings continue the current sky band (mirrored tiling of x < 1990); between the buildings the sky
# tone of the original rows
xs_ = np.arange(1990, WMAX); src = 1990 - (600 - np.abs(((xs_ - 1990) % 1200) - 600))
base[:350, 1990:] = base[:350, src]
skyrow = np.array([np.median(np.where(b0[y, 1500:1990] > 236, b0[y, 1500:1990], np.nan)[~np.isnan(np.where(b0[y, 1500:1990] > 236, 1.0, np.nan))]) if (b0[y, 1500:1990] > 236).any() else 245 for y in range(H)], np.float32)
skyfill = np.where(np.arange(H)[:, None] < 350, base, skyrow[:, None])
new = np.where(below, new, skyfill)
yv = np.arange(H, dtype=np.float32); xv = np.arange(WMAX, dtype=np.float32)
def dp_cut(cost):                     # path through rows of cost (rows x cols), returns col per row
    acc = cost.copy(); bt = np.zeros(acc.shape, int); w = acc.shape[1]
    for i in range(1, acc.shape[0]):
        st = np.stack([np.r_[np.inf, np.inf, acc[i - 1, :-2]], np.r_[np.inf, acc[i - 1, :-1]], acc[i - 1], np.r_[acc[i - 1, 1:], np.inf], np.r_[acc[i - 1, 2:], np.inf, np.inf]])
        kk = st.argmin(0); acc[i] += st[kk, np.arange(w)]; bt[i] = kk - 2
    cut = np.zeros(acc.shape[0], int); j = int(acc[-1].argmin())
    for i in range(acc.shape[0] - 1, -1, -1):
        cut[i] = j; j = int(np.clip(j + bt[i, j], 0, w - 1))
    return cut
diff = gaussian_filter(np.abs(base - new), 3)
RX0, RX1 = 2215, 2380
cutR = dp_cut(diff[:, RX0:RX1] + 0.08 * np.abs(np.arange(RX0, RX1) - 2260)[None, :]) + RX0
BY0, BY1 = 1650, 1760
cutB = dp_cut((diff[BY0:BY1, :] + 0.08 * np.abs(np.arange(BY0, BY1) - 1680)[:, None]).T) + BY0
rq = np.random.default_rng(6)
cutR = cutR + (14 * np.sin(yv / 21 + 1.3) + 8 * np.sin(yv / 8.5) + gaussian_filter(rq.standard_normal(H), 3) * 8).astype(int)
cutB = cutB + (10 * np.sin(xv / 23 + 0.7) + 6 * np.sin(xv / 9.0) + gaussian_filter(rq.standard_normal(WMAX), 3) * 6).astype(int)
cutB = cutB + np.clip(1420 - xv, 0, None).astype(int) * 3            # left of ~1300 the bottom stays as it is
reg = (xv[None, :] >= cutR[:, None]) | (yv[:, None] >= cutB[None, :])
wnew = gaussian_filter(reg.astype(np.float32), 1.0)
k = float(os.environ.get("TK", "1.0")); new = 245 - (245 - new) * k
cv = (base * (1 - wnew) + new * wnew)[:, :WW]
FX0, FX1 = 2100, WW
t = np.clip((np.arange(WW) - FX0) / (FX1 - FX0), 0, 1); t = (t * t * (3 - 2 * t))[None, :] + np.zeros((H, 1))
c3 = grey_closing(cv, size=(3, 3)); c5 = grey_closing(cv, size=(5, 5))
simp = np.where(t < 0.5, cv + (c3 - cv) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
cv = simp + (250 - simp) * (0.55 * t) * np.clip((250 - simp) / 250, 0, 1) ** 0.6
f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * np.clip(t, 0, 1)))))
x, y = np.arange(WW), np.arange(H)
a8 = np.round(255 * (f((324 - y) / (324 * 0.6)) * f((y - 1620) / (324 * 0.6)))[:, None] * f((x - 2500) / 720)[None, :]).astype(np.uint8)
g8 = np.clip(cv, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-slon-v3-map-extended-wide.webp", quality=92, method=6)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-slon-v3-map-extended-wide.png")
comp = (g8[..., None] * (a8[..., None] / 255.0) + np.array([243, 242, 239]) * (1 - a8[..., None] / 255.0)).astype(np.uint8)
Image.fromarray(comp).resize((1629, 972), Image.LANCZOS).save(f"{HERE}/slon/w_full.png")
Image.fromarray(comp).crop((1700, 330, 2900, 1430)).save(f"{HERE}/slon/w_seam.png")
