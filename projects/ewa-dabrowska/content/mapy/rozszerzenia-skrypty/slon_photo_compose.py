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
# --- holes in the old canvas (Piotr 2026-12-13) ------------------------------------------------------------------------
from scipy.ndimage import label as _label, binary_fill_holes as _fill, binary_closing as _close, binary_dilation as _dil
yy0, xx0 = np.mgrid[0:H, 0:WMAX].astype(np.float32)
def ss(v): v = np.clip(v, 0, 1); return v * v * (3 - 2 * v)
# 1) far forest right of the city (x 1690-2400, y 448-640) was almost empty: texture of the band next to the city
src1 = b0[448:600, 1310:1690]; h1, w1 = src1.shape
ty = np.clip(yy0 - 448, 0, None).astype(int) % (2 * h1); ty = np.where(ty >= h1, 2 * h1 - 1 - ty, ty)
# two wrapped copies shifted by half a tile; each column takes the copy farther from its wrap seam (no mirror axis)
pa = (xx0[0] - 1690 + 53) % w1; pb = (xx0[0] - 1690 + 53 + w1 // 2) % w1
da = np.minimum(pa, w1 - pa); db = np.minimum(pb, w1 - pb)
wa = gaussian_filter(np.clip((da - db) / 60 + 0.5, 0, 1), 8)[None, :]
tile = src1[ty, pa.astype(int)[None, :]] * wa + src1[ty, pb.astype(int)[None, :]] * (1 - wa)
tile = tile + (245 - tile) * 0.15
w1m = ss((xx0 - 1690) / 70) * ss((2400 - xx0) / 90) * ss((yy0 - 448) / 18) * ss((640 - yy0) / 60) * 0.85
base = base * (1 - w1m) + np.minimum(base, tile) * w1m
# 2) meadow hole (x ~1500-2260, y ~1180-1650): meadow hatch like the left (\\ ~4.4 px, ~236) + trees copied from the left meadow
hm = ss((xx0 - 1480) / 120) * ss((2330 - xx0) / 120) * ss((yy0 - 1160) / 80) * ss((1700 - yy0) / 80)
tt = (xx0 - yy0) / (4.4 * np.sqrt(2)); dh = np.abs((tt % 1.0) - 0.5) * 4.4
hat = np.clip(1.1 - dh, 0, 1)
amp = 26 + 10 * gaussian_filter(np.random.default_rng(31).standard_normal((H, WMAX)), 30) / 0.02
amp = np.clip(26 + 12 * (gaussian_filter(np.random.default_rng(31).standard_normal((H, WMAX)), 30) * 30), 14, 40)
base = np.minimum(base, base * (1 - hm) + (246 - amp * hat) * hm)
reg = b0[1050:1650, 1100:1700]
dk = _fill(_close(reg < 195, iterations=2)); lab_, n_ = _label(_dil(dk, iterations=3))
sprites = []
for i in range(1, n_ + 1):
    ys_, xs_ = np.where(lab_ == i)
    hh_, ww_ = ys_.max() - ys_.min() + 1, xs_.max() - xs_.min() + 1
    if 22 <= hh_ <= 110 and 22 <= ww_ <= 130 and len(ys_) > 250:
        y0_, x0_ = ys_.min(), xs_.min()
        sprites.append((reg[y0_:y0_ + hh_, x0_:x0_ + ww_].copy(), (lab_[y0_:y0_ + hh_, x0_:x0_ + ww_] == i)))
rt = np.random.default_rng(32); placed = []
for k_ in range(60):
    if len(placed) >= 13 or not sprites: break
    cx, cy = rt.uniform(1560, 2200), rt.uniform(1220, 1600)
    if any((cx - px) ** 2 + (cy - py) ** 2 < 150 ** 2 for px, py in placed): continue
    sp_, m_ = sprites[rt.integers(len(sprites))]
    sc = 0.85 + (cy - 1220) / 380 * 0.35
    im_ = Image.fromarray(sp_.astype(np.float32)).resize((max(2, int(sp_.shape[1] * sc)), max(2, int(sp_.shape[0] * sc))), Image.BILINEAR)
    mm_ = Image.fromarray(m_.astype(np.float32)).resize(im_.size, Image.BILINEAR)
    sp2 = np.array(im_); m2 = gaussian_filter(np.array(mm_), 1.2)
    if rt.random() < 0.5: sp2, m2 = sp2[:, ::-1], m2[:, ::-1]
    y0_, x0_ = int(cy - sp2.shape[0] / 2), int(cx - sp2.shape[1] / 2)
    sub = base[y0_:y0_ + sp2.shape[0], x0_:x0_ + sp2.shape[1]]
    sub[:] = sub * (1 - m2) + sp2 * m2
    placed.append((cx, cy))
print("sprites", len(sprites), "placed", len(placed))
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
# --- horizon right of the city (Piotr 2026-12-13: "dopracuj linię horyzontu, możesz wymyślać"): thin horizon line from
# the drawn one (y ~442) on to the photo buildings, and invented low buildings in the style of the drawn city (rounded tops,
# dark right/top edge, light left edge, faint vertical hatch on the shaded side), lower and sparser to the right
from scipy.ndimage import binary_erosion as _ero
HY0, HX0, HX1 = 442.0, 1690, 2290
xs_h = np.arange(HX0, HX1 + 300)
hy = HY0 + 2.0 * np.clip((xs_h - HX0) / 600, 0, 1) + 0.6 * np.sin(xs_h / 37.0)
lh = np.zeros((H, WW), np.float32)
for x_, y_ in zip(xs_h, hy):
    if x_ >= WW: break
    a_ = np.clip((x_ - HX0) / 25, 0, 1) * np.clip((HX1 + 300 - x_) / 300, 0, 1)
    for yy_ in range(int(y_) - 2, int(y_) + 3):
        lh[yy_, x_] = max(lh[yy_, x_], np.clip(1.15 - abs(yy_ - y_), 0, 1) * a_)
cv = np.minimum(cv, cv * (1 - lh) + 178 * lh)
rb_ = np.random.default_rng(41); x_ = HX0 + 8
TOP = 360
reg = cv[TOP:460, :].copy()
_wn = np.random.default_rng(43)
xxr = np.arange(WW)[None, :].astype(np.float32) + gaussian_filter(_wn.standard_normal((460 - TOP, WW)), 2.5) * 2.2   # hand-drawn wobble
yyr = np.arange(TOP, 460)[:, None].astype(np.float32) + gaussian_filter(_wn.standard_normal((460 - TOP, WW)), 2.5) * 2.2
ingrp = 0
while x_ < HX1 - 30:
    d_ = (x_ - HX0) / (HX1 - HX0)
    tower = rb_.random() < 0.28 * (1 - 0.6 * d_)
    w_ = rb_.uniform(12, 22) if tower else rb_.uniform(16, 46)
    h_ = (rb_.uniform(38, 62) if tower else rb_.uniform(12, 34)) * (1 - 0.4 * d_)
    if ingrp <= 0:                                                            # groups of 2-6 buildings, flat horizon between
        x_ += rb_.uniform(12, 50) * (1 + 0.5 * d_); ingrp = rb_.integers(2, 7); continue
    ingrp -= 1
    yb = float(np.interp(x_ + w_ / 2, xs_h, hy)); yt = yb - h_; rr_ = min(4.0, w_ / 3)
    inside = (xxr >= x_) & (xxr <= x_ + w_) & (yyr >= yt) & (yyr <= yb)
    for cx_ in (x_ + rr_, x_ + w_ - rr_):                                    # rounded top corners
        corner = (yyr < yt + rr_) & (np.abs(xxr - cx_) <= rr_) & ((xxr < x_ + rr_) if cx_ < x_ + w_ / 2 else (xxr > x_ + w_ - rr_))
        inside &= ~(corner & ((xxr - cx_) ** 2 + (yyr - (yt + rr_)) ** 2 > rr_ ** 2))
    if not inside.any(): x_ += w_; continue
    edge = inside & ~_ero(inside)
    rgt = (edge | (inside & (xxr > x_ + w_ - 2.2))) & (xxr > x_ + w_ * 0.5); topm = edge & (yyr < yt + rr_ + 1.5)
    shade = inside & (xxr > x_ + w_ * 0.62)
    hat = np.clip(1.1 - np.abs(((xxr / 3.0) % 1.0) - 0.5) * 3.0, 0, 1)
    val = np.where(shade, 238 - 30 * hat, 243.0 - 8 * hat * (rb_.random() < 0.5))
    val = np.where(edge, 168, val); val = np.where(rgt | topm, 118, val)
    reg = np.where(inside, val, reg)
    x_ += w_ * rb_.uniform(0.75, 1.05)
cv[TOP:460, :] = reg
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
