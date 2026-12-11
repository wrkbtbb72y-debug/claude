"""Kłos: right extension without copying the river/spit.
Work scale 2000x1296, canvas 2600x1944, original at (0, 324). Left/top/bottom of the
previous extension are kept; columns from XS to the right are rebuilt:
- background bands + forest belt (rows 0..530): tiles from source cols 1690-1989, min-error seams
- right bank land (rows 510..shore): image quilting from the wooded left bank (x 1235-1430, y 620-960)
- shore: from the bank tip at the edge (~y 1056) gently down to the right, outlined
- water below: tiles of river water (cols 1560-1800)."""
import sys, os, numpy as np
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import gaussian_filter, binary_erosion, binary_dilation
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preview import alpha
from outpaint import lama
SEAMS = []

HERE = os.path.dirname(os.path.abspath(__file__))
OW, OH, U, R, D = 2000, 1296, 324, 600, 324
W, H = OW + R, OH + U + D
XS = 1994                                   # original kept up to here (last cols are a soft edge)
rng = np.random.default_rng(5)
orig = np.array(Image.open(f"{HERE}/klos/orig2000.png")).astype(np.float32)
prev = np.array(Image.open(f"{HERE}/out/location-klos-v3-map-extended-copy.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)
Y = lambda yo: yo + U

def seam_cut(A, B, hi=None, axis=1):
    """min-error seam through overlap; True = take B. axis=1: vertical seam (left overlap)."""
    if axis == 0:
        return seam_cut(A.T, B.T, hi).T
    e = gaussian_filter((A - B) ** 2, 1.0)
    h, w = e.shape
    if hi: e[:, hi:] = 1e9
    M = e.copy(); back = np.zeros((h, w), int)
    for y in range(1, h):
        prv = np.stack([np.r_[1e18, M[y - 1, :-1]], M[y - 1], np.r_[M[y - 1, 1:], 1e18]])
        j = np.argmin(prv, 0); back[y] = j - 1; M[y] += prv[j, np.arange(w)]
    p = np.zeros(h, int); p[-1] = np.argmin(M[-1])
    for y in range(h - 1, 0, -1):
        p[y - 1] = np.clip(p[y] + back[y, p[y]], 0, w - 1)
    return np.arange(w)[None, :] >= p[:, None]

def tiles_cols(src0, src1, rows_src, rows_dst, ov=40):
    """fill canvas rows rows_dst, columns XS-ov..W with column tiles of orig[rows_src, src0:src1]."""
    T = orig[rows_src][:, src0:src1]
    tw = T.shape[1] - ov
    strip = np.zeros((T.shape[0], W - XS + ov), np.float32)
    strip[:, :ov] = cv[rows_dst][:, XS - ov:XS]
    pos = 0
    while pos + ov < strip.shape[1]:
        n = min(T.shape[1], strip.shape[1] - pos)
        A = strip[:, pos:pos + ov]
        best = (1e18, 0)
        for sft in range(-18, 19):                       # vertical alignment of the bands
            Bs = np.roll(T[:, :ov], sft, 0)
            c = ((A[25:-25] - Bs[25:-25]) ** 2).mean()
            best = min(best, (c, sft))
        Ts = np.roll(T, best[1], 0)
        if best[1] > 0: Ts[:best[1]] = T[:1]
        if best[1] < 0: Ts[best[1]:] = T[-1:]
        B = Ts[:, :ov]
        take = seam_cut(A, B)
        strip[:, pos:pos + ov] = np.where(take, B, A)
        strip[:, pos + ov:pos + n] = Ts[:, ov:n]
        pos += tw
    return strip

def shifted(T, sft, keep=110, ramp=30):
    """shift rows below `keep` by sft (ramped), horizon/sky untouched."""
    h = T.shape[0]; yy = np.arange(h, dtype=np.float32)
    off = sft * np.clip((yy - keep) / ramp, 0, 1)
    src = np.clip(yy - off, 0, h - 1)
    i0 = np.floor(src).astype(int); f = (src - i0)[:, None]; i1 = np.minimum(i0 + 1, h - 1)
    return T[i0] * (1 - f) + T[i1] * f

def bands(rows_src, rows_dst, lo=1690, hi=1990, ov=40, minlen=160):
    src = orig[rows_src]
    strip = np.zeros((src.shape[0], W - XS + ov), np.float32)
    strip[:, :ov] = cv[rows_dst][:, XS - ov:XS]
    pos = 0
    while pos + ov < strip.shape[1]:
        A = strip[:, pos:pos + ov]
        best = (1e18, lo, 0)
        for c0 in range(lo, hi - minlen, 6):
            for sft in range(-14, 15, 2):
                Bs = shifted(src[:, c0:c0 + ov], sft)
                c = ((A[20:] - Bs[20:]) ** 2).mean()
                if c < best[0]: best = (c, c0, sft)
        _, c0, sft = best
        T = shifted(src[:, c0:hi], sft)
        n = min(T.shape[1], strip.shape[1] - pos)
        take = seam_cut(A, T[:, :ov])
        strip[:, pos:pos + ov] = np.where(take, T[:, :ov], A)
        strip[:, pos + ov:pos + n] = T[:, ov:n]
        SEAMS.append(XS - ov + pos + int(np.argmax(take.mean(0) > 0.5)))
        print("band tile at", XS - ov + pos, "src", c0, "shift", sft, "cost", round(best[0], 1))
        pos += n - ov
    return strip

# ---------- 1. background bands + forest belt ----------
TOPB = 530
cv[Y(0):Y(TOPB), XS - 40:] = bands(slice(0, TOPB), slice(Y(0), Y(TOPB)))

# heal band seams with narrow LaMa strips (connects the horizontal lines)
rgb = np.repeat(np.clip(cv, 0, 255).astype(np.uint8)[..., None], 3, 2)
bx0, by0, bx1, by1 = 1800, Y(30), W, Y(TOPB)
crop = rgb[by0:by1, bx0:bx1].copy(); mk = np.zeros(crop.shape[:2], bool)
for sx in SEAMS:
    mk[:, max(sx - 18 - bx0, 0):sx + 18 - bx0] = True
cv[by0:by1, bx0:bx1] = lama(crop, mk)[..., 0]
print("seams", SEAMS)

# ---------- 3. water (whole lower right, cut later by the shore) ----------
wat_rows_src = np.r_[np.arange(500, OH), np.arange(OH - D, OH)]     # bottom ext reuses last 324 rows
water = tiles_cols(1560, 1800, wat_rows_src, slice(Y(500), H))
WAT = np.zeros((H, W - XS + 40), np.float32); WAT[Y(500):] = water
# lower water: continue each line of the river from the original edge, with small breaks
r0 = Y(1000)
prof = np.median(cv[r0:, XS - 120:XS], axis=1)
base_t = np.median(prof)
dev = np.clip(prof - base_t, -30, 0)
nx = W - XS + 40
gaps = np.ones((H - r0, nx), np.float32)
for i in range(H - r0):
    x = rng.integers(0, 60)
    while x < nx:
        x += rng.integers(90, 320); g = rng.integers(8, 40)
        gaps[i, x:x + g] = 0; x += g
gaps[:, :40] = 1
gaps = gaps * 0.0 + gaps
lines = base_t + dev[:, None] * gaps
lines = gaussian_filter(lines, (0.4, 1.5))
WAT[r0:] = lines

# ---------- 2. land by image quilting ----------
EX = orig[620:960, 1235:1430]
P, OVQ = 44, 12
cand = sliding_window_view(EX, (P, P))[::2, ::2].reshape(-1, P, P)
x0, y0 = XS - OVQ, Y(TOPB - 20)
LAND_BOTTOM = H
land = cv.copy(); known = np.zeros((H, W), bool)
known[:, :XS] = True; known[:Y(TOPB), :] = True
for py in range(y0, LAND_BOTTOM, P - OVQ):
    for px in range(x0, W, P - OVQ):
        h_ = min(P, H - py); w_ = min(P, W - px)
        T = land[py:py + h_, px:px + w_]; K = known[py:py + h_, px:px + w_]
        C = cand[:, :h_, :w_]
        if K.any():
            ssd = (((C - T[None]) ** 2) * K[None]).sum((1, 2)) / K.sum()
            idx = rng.choice(np.argsort(ssd)[:6])
        else:
            idx = rng.integers(len(cand))
        B = C[idx]
        take = np.ones((h_, w_), bool)
        if K[:, :OVQ].all() and w_ > OVQ:
            take[:, :OVQ] &= seam_cut(T[:, :OVQ], B[:, :OVQ])
        if K[:OVQ, :].all() and h_ > OVQ:
            take[:OVQ, :] &= seam_cut(T[:OVQ, :], B[:OVQ, :], axis=0)
        take |= ~K
        land[py:py + h_, px:px + w_] = np.where(take, B, T)
        known[py:py + h_, px:px + w_] = True

# ---------- 4. shore: the right bank keeps running toward the camera ----------
SH0 = 1056
pts = np.array([(1994, 1056), (2016, 1061), (2040, 1074), (2064, 1100), (2084, 1145), (2101, 1200),
                (2118, 1262), (2137, 1330), (2160, 1410), (2188, 1495), (2220, 1580), (2250, 1660)], float)
SS = 2
hh, ww = (H - Y(900)) * SS, (W - (XS - 40)) * SS
yy_, xx_ = np.mgrid[0:hh, 0:ww].astype(np.float32)
py_, px_ = yy_ / SS + Y(900), xx_ / SS + XS - 40
ycan = py_[:, 0]
wob = gaussian_filter(rng.standard_normal(len(ycan)), 18 * SS); wob = wob / (np.abs(wob).max() + 1e-6) * 7
sx = np.interp(ycan, Y(pts[:, 1]), pts[:, 0]) + wob * np.clip((ycan - Y(1075)) / 40, 0, 1)
inside = (px_ > sx[:, None]) | (py_ < Y(SH0))
# crowns bulging over the shore toward the water
yb_s = np.linspace(Y(1062), H + 10, 90)
for yb in yb_s:
    xb = np.interp(yb, Y(pts[:, 1]), pts[:, 0]) - rng.uniform(-3, 7); br = rng.uniform(7, 19) * (1 + (yb - Y(1056)) / 900)
    inside |= (px_ - xb) ** 2 + (py_ - yb) ** 2 < br * br
inside[:, : 6 * SS] = (py_[:, : 6 * SS] < Y(SH0))       # meet the original tip
line = inside & ~binary_erosion(inside, iterations=int(2.6 * SS), border_value=1)
sh = np.zeros_like(inside)
def down(m): return np.array(Image.fromarray(m.astype(np.float32)).resize((ww // SS, hh // SS), Image.BOX))
land_a, line_a, sh_a = down(inside), down(line), down(sh)

reg = (slice(Y(TOPB - 20), H), slice(XS - 40, W))
out = cv.copy()
# above y 900: land everywhere right of XS (shore is lower)
out[Y(TOPB - 20):Y(900), XS - OVQ:] = land[Y(TOPB - 20):Y(900), XS - OVQ:]
L = land[Y(900):, XS - 40:]; Wt = WAT[Y(900):]
mix = land_a * L + (1 - land_a) * Wt
mix = mix * (1 - 0.18 * sh_a) + 0 * sh_a
mix = mix * (1 - line_a) + 95 * line_a
cols = np.arange(XS - 40, W)
o = out[Y(900):, XS - 40:]
o[:, cols >= XS - OVQ] = mix[:, cols >= XS - OVQ]
# water also where the old copy extended below/right; keep original strictly left of XS
out[U:U + OH, :XS - 40] = orig[:, :XS - 40]
# the old bottom copy repeated the bank tip as an islet near the edge: replace with river lines
cw0 = 1880
lines_l = base_t + dev[:, None] * gaps[:, :XS - cw0]
blk = gaussian_filter(lines_l, (0.4, 1.5))[Y(1300) - r0:]
wl = land_a[Y(1300) - Y(900):, :XS - (XS - 40)]                  # keep land where the shore reaches
reg_ = out[Y(1300):, cw0:XS]
reg_[:, :XS - 40 - cw0] = blk[:, :XS - 40 - cw0]
reg_[:, XS - 40 - cw0:] = wl * reg_[:, XS - 40 - cw0:] + (1 - wl) * blk[:, XS - 40 - cw0:]

# ---------- alpha + save ----------
a = alpha(W // 2, H // 2)
a = np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))
a[U:U + OH, :OW] = 255
g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, a]), "RGBA").save(f"{HERE}/out/location-klos-v3-map-extended.webp", quality=92, method=6)
bg = np.array([241, 239, 234], np.float32); af = a[..., None] / 255.0
comp = (np.repeat(out[..., None], 3, 2).clip(0, 255) * af + bg * (1 - af)).astype(np.uint8)
Image.fromarray(comp).resize((W // 2, H // 2), Image.LANCZOS).save(f"{HERE}/klos/prev_half.png")
Image.fromarray(comp).crop((1500, 324, 2600, 1944)).resize((550, 810), Image.LANCZOS).save(f"{HERE}/klos/prev_right.png")
print("ok")
