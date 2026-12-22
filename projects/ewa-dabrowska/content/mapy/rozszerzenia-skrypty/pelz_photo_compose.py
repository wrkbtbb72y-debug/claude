"""Pełzacze: join the photo-based drawing (pelz_photo.py) with the current canvas (out/location-pelz-v3-map-extended.webp,
2600 wide). The ridge follows the photo; the old canvas right of x 2050 is bent down to it (Piotr's composite, 2026-12-13). Seam = min-error path in x 2290-2450 (photo clean from ~2270), wobbling, with a noisy
~90 px dissolve (cell texture into cell texture). Below the photo (y > 1732) its last rows are mirrored and faded.
Width 3720 (to the right edge of the photo, Piotr 2026-12-13), right fade 3060-3700. -> out/location-pelz-v3-map-extended-wide.{webp,png}"""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, grey_closing, map_coordinates
HERE = os.path.dirname(os.path.abspath(__file__))
WMAX, H, WW, PAPER = 3760, 1944, 3720, 246.0
b0 = np.array(Image.open(f"{HERE}/out/location-pelz-v3-map-extended.webp").convert("L")).astype(np.float32)
base = np.full((H, WMAX), PAPER, np.float32); base[:, :2600] = b0
new = np.load(f"{HERE}/pelz/photo_draw.npy"); below = np.load(f"{HERE}/pelz/photo_below.npy").astype(np.float32)
hz = np.load(f"{HERE}/pelz/photo_hz.npy")
# ridge of the current canvas (first row darker than 215 under the sky), median over the seam zone
g = gaussian_filter(b0, 2); xs_r = np.arange(2200, 2560, 4)
bridge = np.median([700 + np.argmax(g[700 - 200:1100, x][200:] < 215) if False else 500 + np.argmax(g[500:1100, x] < 215) for x in xs_r])
xv = np.arange(WMAX, dtype=np.float32); yv = np.arange(H, dtype=np.float32)
hzf = np.where(np.isnan(hz), np.nanmin(hz), hz)
# ridge (Piotr 2026-12-13, his composite): the drawn ridge descends into the photo ridge - the photo stays as it is and the
# old canvas right of x ~2050 is bent DOWN to it (Hermite curve from the drawn ridge at 2050 to the photo ridge at 2333);
# the bend fades out 350 px below the ridge so meadows and trees stay where they are
YY, XX = np.meshgrid(yv, xv, indexing="ij")
x0r, x1r = 2050.0, 2333.0
y0r = float(np.median([500 + np.argmax(g[500:1100, x] < 215) for x in range(2030, 2071, 4)]))
s0 = 0.11; y1r = float(hzf[int(x1r)]); s1 = float((hzf[int(x1r) + 40] - hzf[int(x1r) - 40]) / 80)
tt_ = np.clip((xv - x0r) / (x1r - x0r), 0, 1); Lr = x1r - x0r
h00 = 2 * tt_**3 - 3 * tt_**2 + 1; h10 = tt_**3 - 2 * tt_**2 + tt_; h01 = -2 * tt_**3 + 3 * tt_**2; h11 = tt_**3 - tt_**2
target = h00 * y0r + h10 * Lr * s0 + h01 * y1r + h11 * Lr * s1
target = np.where(xv >= x1r, hzf, target)
rb = np.array([500 + np.argmax(g[500:1100, min(int(x), 2599)] < 215) for x in xv], np.float32)
rb = gaussian_filter(np.where(xv > 2560, np.median(rb[2400:2560]), rb), 6)
dyb = np.where(xv >= x0r, target - rb, 0.0); dyb = gaussian_filter(dyb, 3) * np.clip((xv - x0r + 20) / 40, 0, 1)
fall = np.clip(1 - (YY - rb[None, :]) / 350.0, 0, 1)
base = map_coordinates(base, [YY - dyb[None, :] * fall, XX], order=1, mode="nearest")
b0 = base[:, :2600].copy(); g = gaussian_filter(b0, 2)
dy = np.zeros(WMAX, np.float32)
hzs = hzf
# below the photo: mirror its last rows, fading to paper
YE = 1732; k = np.arange(YE, H) - YE
new[YE:] = PAPER - (PAPER - new[np.clip(YE - k - 1, 0, H - 1)]) * np.clip(1 - k / 110.0, 0, 1)[:, None]
below[YE:] = True
# sky past the old canvas: mirrored columns of the old sky band
src = 2600 - 1 - (np.abs(((np.arange(2600, WMAX) - 2600) % 1000) - 0))
src = np.clip(2599 - ((np.arange(2600, WMAX) - 2600) % 600), 0, 2599)
base[:, 2600:] = np.where(yv[:, None] < hzs[None, 2600:WMAX] - 6, b0[:, src], PAPER)
skyrow = np.array([np.median(b0[min(y, 680), 1900:2500]) for y in range(H)], np.float32)
skyfill = np.where(yv[:, None] < 680, base, skyrow[:, None])
skyfill[:680, 2600:] = b0[:680, src]
new = np.where(below, new, skyfill)
def dp_cut(cost):
    acc = cost.copy(); bt = np.zeros(acc.shape, int); w = acc.shape[1]
    for i in range(1, acc.shape[0]):
        st = np.stack([np.r_[np.inf, np.inf, acc[i - 1, :-2]], np.r_[np.inf, acc[i - 1, :-1]], acc[i - 1], np.r_[acc[i - 1, 1:], np.inf], np.r_[acc[i - 1, 2:], np.inf, np.inf]])
        kk = st.argmin(0); acc[i] += st[kk, np.arange(w)]; bt[i] = kk - 2
    cut = np.zeros(acc.shape[0], int); j = int(acc[-1].argmin())
    for i in range(acc.shape[0] - 1, -1, -1):
        cut[i] = j; j = int(np.clip(j + bt[i, j], 0, w - 1))
    return cut
diff = gaussian_filter(np.abs(base - new), 4)
RX0, RX1 = 2290, 2450
cut = dp_cut(diff[:, RX0:RX1] + 0.08 * np.abs(np.arange(RX0, RX1) - 2330)[None, :]) + RX0
rq = np.random.default_rng(8)
cut = cut + (14 * np.sin(yv / 23 + 0.5) + 8 * np.sin(yv / 9.0) + gaussian_filter(rq.standard_normal(H), 3) * 8)
nz = gaussian_filter(rq.standard_normal((H, WMAX)), 10); nz /= nz.std()
d = xv[None, :] - cut[:, None]
wnew = np.clip((d / 90.0 + 0.25 * nz) / 0.5 + 0.5, 0, 1); wnew = wnew * wnew * (3 - 2 * wnew)
wnew = np.where(d < -60, 0, np.where(d > 160, 1, wnew))
wnew = np.maximum(wnew, np.clip((xv[None, :] - 2520) / 60, 0, 1))      # old canvas ends at 2600
# near the ridge lines a narrow blend (lines must not double)
nearR = np.abs(yv[:, None] - hzs[None, :]) < 12
wnew = np.where(nearR, np.clip(d / 30 + 0.5, 0, 1), wnew)
from scipy.ndimage import binary_dilation, binary_opening
# tone match at the seam (mountain band): new forest darkened to the old tone next to the cut, easing back over 600 px
ci = np.round(cut).astype(int)
mb = np.array([base[y, ci[y] - 110:ci[y] - 20].mean() for y in range(H)]); mn = np.array([new[y, ci[y] + 20:ci[y] + 110].mean() for y in range(H)])
gain = np.clip((PAPER - gaussian_filter(mb, 25)) / np.maximum(PAPER - gaussian_filter(mn, 25), 1), 0.8, 1.7)
band = (yv > np.interp(2330, xv, hzs) + 4) & (yv < 1000)
gain = np.where(band, gain, 1.0); gain = gaussian_filter(gain, 10)
rr = np.clip(1 - (xv[None, :] - cut[:, None]) / 600.0, 0, 1); rr = rr * rr * (3 - 2 * rr)
geff = 1 + (gain[:, None] - 1) * rr
new = np.where(below, PAPER - (PAPER - new) * geff, new)
# the inner ridge line of the drawing (ends ~x 2380, y ~882) continues a little further, fading out
xl = np.arange(2330, 2660, dtype=np.float32); yl = 882 + (xl - 2380) * 0.07 + np.clip(xl - 2450, 0, None) ** 2 * 0.00025
yl = yl + np.interp(xl, xv, dyb) * np.clip(1 - (yl - np.interp(xl, xv, rb)) / 350.0, 0, 1)
al = np.clip(1 - (xl - 2380) / 260, 0, 1) * np.clip((xl - 2330) / 30, 0, 1)
lnw = np.zeros((H, WMAX), np.float32)
for x_, y_, a_ in zip(xl.astype(int), yl, al):
    d_ = np.abs(yv - y_); lnw[:, x_] = np.maximum(lnw[:, x_], np.clip(1.6 - d_, 0, 1) * a_)
lnw = gaussian_filter(lnw, 0.5)
new = new * (1 - lnw) + 115 * lnw
nzL = gaussian_filter(np.random.default_rng(13).standard_normal((H, WMAX)), (10, 40)); nzL /= nzL.std()
dl = xv[None, :] - cut[:, None]
lowz = np.clip((yv - 960) / 60, 0, 1)[:, None]
mtongue = ((dl / 300.0 - 0.5 * nzL) < 0.55) & (dl > -40) & (lowz > 0.5)
mtongue = binary_opening(mtongue, iterations=2)
mfill = np.where(xv[None, :] < 2560, base, PAPER)
olm = (mtongue ^ binary_dilation(mtongue, iterations=1)) & (dl > 0)
olm = np.clip(gaussian_filter(olm.astype(np.float32), 0.6) * 2.0, 0, 1)
new = np.where(mtongue, mfill, new)
wnew = np.where(mtongue, np.maximum(wnew, (dl > 0).astype(np.float32)), wnew)
new = new * (1 - olm) + 150 * olm
k = float(os.environ.get("TK", "1.0")); new = PAPER - (PAPER - new) * k
cv = (base * (1 - wnew) + new * wnew)[:, :WW]
FX0, FX1 = 2100, WW
t = np.clip((np.arange(WW) - FX0) / (FX1 - FX0), 0, 1); t = (t * t * (3 - 2 * t))[None, :] + np.zeros((H, 1))
c3 = grey_closing(cv, size=(3, 3)); c5 = grey_closing(cv, size=(5, 5))
simp = np.where(t < 0.5, cv + (c3 - cv) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
cv = simp + (250 - simp) * (0.55 * t) * np.clip((250 - simp) / 250, 0, 1) ** 0.6
f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * np.clip(t, 0, 1)))))
x, y = np.arange(WW), np.arange(H)
a8 = np.round(255 * (f((324 - y) / (324 * 0.6)) * f((y - 1620) / (324 * 0.6)))[:, None] * f((x - 3060) / 640)[None, :]).astype(np.uint8)
g8 = np.clip(cv, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-pelz-v3-map-extended-wide.webp", quality=92, method=6)
Image.fromarray(np.dstack([g8, g8, g8, a8]), "RGBA").save(f"{HERE}/out/location-pelz-v3-map-extended-wide.png")
comp = (g8[..., None] * (a8[..., None] / 255.0) + np.array([243, 242, 239]) * (1 - a8[..., None] / 255.0)).astype(np.uint8)
Image.fromarray(comp).resize((1629, 972), Image.LANCZOS).save(f"{HERE}/pelz/w_full.png")
Image.fromarray(comp).crop((1800, 500, 3000, 1400)).save(f"{HERE}/pelz/w_seam.png")
print("bridge", bridge)
