"""Słoneczny Stwór: right extension as a natural continuation (no mirror).
Work scale 2000x1296, canvas 2600x1944, original at (0, 324).
Two layers copied along their own slopes, from source cols 1705-1990 (right of the skyline):
- far layer (sky, horizon, far bank trees, upper water): shifted down 0.12 px per px to the right
- near layer (lower water, near-bank forest, meadow): shifted down 0.36 px per px (the forest diagonal)
The layers meet in the middle of the river (crossfade); tiles are joined by min-error seams."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preview import alpha

HERE = os.path.dirname(os.path.abspath(__file__))
OW, OH, U, R, D = 2000, 1296, 324, 600, 324
W, H = OW + R, OH + U + D
XS = 1996                                    # original kept up to here (last column is dark)
orig = np.array(Image.open(f"{HERE}/slon/orig2000.png")).astype(np.float32)
prev = np.array(Image.open(f"{HERE}/out/location-slon-v3-map-extended-mirror.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)
cv[U:U + OH, :OW] = orig
Y = lambda yo: yo + U

S_FAR, S_NEAR = 0.12, 0.36
far_edge = lambda x: Y(389) + S_FAR * (x - 2000)      # far bank / water (canvas rows)
near_edge = lambda x: Y(726) + S_NEAR * (x - 2000)    # water / near-bank forest
y_mid = lambda x: 0.5 * (far_edge(x) + near_edge(x))

def seam_cut(A, B):
    """vertical min-error seam through the overlap; True = take B"""
    e = gaussian_filter((A - B) ** 2, 1.0)
    h, w = e.shape
    M = e.copy(); back = np.zeros((h, w), int)
    for y in range(1, h):
        prv = np.stack([np.r_[1e18, M[y - 1, :-1]], M[y - 1], np.r_[M[y - 1, 1:], 1e18]])
        j = np.argmin(prv, 0); back[y] = j - 1; M[y] += prv[j, np.arange(w)]
    p = np.zeros(h, int); p[-1] = np.argmin(M[-1])
    for y in range(h - 1, 0, -1):
        p[y - 1] = np.clip(p[y] + back[y, p[y]], 0, w - 1)
    return np.arange(w)[None, :] >= p[:, None]


# ---------- bottom: perspective continuation (scaled about the road's vanishing point) ----------
from scipy.ndimage import map_coordinates
VX, VY = 373, 292                      # road / embankment lines meet here (orig coords)
YO0 = 1258                             # overlap rows with the original: 1258..1296
def scaled(sc, x1=XS):
    yy, xx = np.mgrid[Y(YO0):H, 0:x1].astype(np.float32)
    sy = VY + (yy - U - VY) / sc; sx = VX + (xx - VX) / sc
    return map_coordinates(orig, [sy, sx], order=3, mode="nearest")
ov = slice(0, U + OH - Y(YO0))         # overlap rows inside the tile
best = None
for sc in np.arange(1.34, 1.62, 0.02):
    B = scaled(sc)
    e = ((B[ov] - orig[YO0:, :XS]) ** 2).mean()
    if best is None or e < best[0]: best = (e, sc, B)
print("bottom scale", round(best[1], 2), "err", round(best[0], 1))
B = np.clip(best[2], 0, 255)
A = orig[YO0:, :XS]
cut = seam_cut(A.T, B[ov].T).T                         # horizontal min-error seam (True = take B)
# tone: the original's last rows are lighter than the scaled source rows -> fade the difference out below the seam
nov = U + OH - Y(YO0)
dlt = gaussian_filter(A[-24:].mean(0) - B[nov - 24:nov].mean(0), 25)
B += dlt[None, :] * np.exp(-np.arange(len(B))[:, None].clip(nov - 24) / 1e9) * np.clip(1 - (np.arange(len(B))[:, None] - nov) / 140, 0, 1)
sA = gaussian_filter(np.sqrt(gaussian_filter((A[-30:] - gaussian_filter(A[-30:], 4)) ** 2, 3)).mean(0), 30)
sB = gaussian_filter(np.sqrt(gaussian_filter((B[nov - 30:nov] - gaussian_filter(B[nov - 30:nov], 4)) ** 2, 3)).mean(0), 30)
kc = np.clip(sA / (sB + 1e-3), 0.45, 1.0)[None, :]                   # the original fades toward its bottom edge
mB = gaussian_filter(B, 6)
B = mB + (B - mB) * kc
wt = gaussian_filter(cut.astype(np.float32), (7, 2))                  # soft seam: hatch densities blend
wt = np.clip(wt * np.linspace(0.6, 1.4, nov)[:, None], 0, 1)
B[ov] = wt * B[ov] + (1 - wt) * A
cv[Y(YO0):, :XS] = B

# forest left of the embankment: the scaled copy repeated the pylon pair with its tree clumps -> quilted forest instead
from numpy.lib.stride_tricks import sliding_window_view
up13 = lambda a: np.array(Image.fromarray(a).resize((int(a.shape[1] * 1.3), int(a.shape[0] * 1.3)), Image.BICUBIC))
EXF = up13(orig[790:1000, 270:660])           # crowns + dark blobs, no pylons
EXL = up13(orig[1060:1290, 0:330])            # faint dashed crowns (the lit left part)
PB, OB = 56, 16
cF = sliding_window_view(EXF, (PB, PB))[::3, ::3].reshape(-1, PB, PB)
cL = sliding_window_view(EXL, (PB, PB))[::3, ::3].reshape(-1, PB, PB)
xL = lambda yo: 595 + 0.545 * (yo - 700)       # embankment's left line (orig coords)
XQ = int(xL(1620)) + 10
qy0 = Y(1292) - OB
fq = cv.copy(); fq[U:U + OH, :OW] = orig
kn = np.zeros((H, XQ), bool); kn[:Y(1292), :] = True
rq = np.random.default_rng(7)
for py in range(qy0, H, PB - OB):
    for px in range(0, XQ, PB - OB):
        h_ = min(PB, H - py); w_ = min(PB, XQ - px)
        T = fq[py:py + h_, px:px + w_]; K = kn[py:py + h_, px:px + w_]
        C = (cL if px + w_ / 2 < 430 else cF)[:, :h_, :w_]
        ssd = (((C - T[None]) ** 2) * K[None]).sum((1, 2)) / max(K.sum(), 1)
        Bq = C[rq.choice(np.argsort(ssd)[:5])]
        take = np.ones((h_, w_), bool)
        if K[:, :OB].all() and w_ > OB: take[:, :OB] &= seam_cut(T[:, :OB], Bq[:, :OB])
        if K[:OB, :].all() and h_ > OB: take[:OB, :] &= seam_cut(T[:OB, :].T, Bq[:OB, :].T).T
        take |= ~K
        fq[py:py + h_, px:px + w_] = np.where(take, Bq, T)
        kn[py:py + h_, px:px + w_] = True
# soft mask: left of the embankment (12 px clear of its line), below the original
my0 = Y(YO0)                                   # left of the embankment the blended seam band is replaced too
yy_, xx_ = np.mgrid[my0:H, 0:XQ].astype(np.float32)
mq = np.clip((xL(yy_ - U) - 14 - xx_) / 10, 0, 1)
mq = gaussian_filter(mq, 1.5)
reg = cv[my0:H, :XQ]
reg[:] = reg * (1 - mq) + fq[my0:H, :XQ] * mq

# meadow right of the road: no scaled copies of the trees above (they looked duplicated) -> quilted meadow
EXM = up13(orig[900:1290, 1150:1990])
cM = sliding_window_view(EXM, (PB, PB))[::3, ::3].reshape(-1, PB, PB)
cM = cM[(cM < 175).mean((1, 2)) < 0.004]                 # hatch and dots only, no trees / shadows
xR = lambda yo: 670 + 0.729 * (yo - 700)                  # road's right line (orig coords)
XM0 = int(xR(1258)) - 20
fm = cv.copy(); fm[U:U + OH, :OW] = orig
kn = np.zeros((H, XS - XM0), bool); kn[:Y(1292), :] = True
for py in range(Y(1292) - OB, H, PB - OB):
    for px in range(XM0, XS, PB - OB):
        h_ = min(PB, H - py); w_ = min(PB, XS - px)
        T = fm[py:py + h_, px:px + w_]; K = kn[py:py + h_, px - XM0:px - XM0 + w_]
        C = cM[:, :h_, :w_]
        ssd = (((C - T[None]) ** 2) * K[None]).sum((1, 2)) / max(K.sum(), 1)
        Bq = C[rq.choice(np.argsort(ssd)[:5])]
        take = np.ones((h_, w_), bool)
        if K[:, :OB].all() and w_ > OB: take[:, :OB] &= seam_cut(T[:, :OB], Bq[:, :OB])
        if K[:OB, :].all() and h_ > OB: take[:OB, :] &= seam_cut(T[:OB, :].T, Bq[:OB, :].T).T
        take |= ~K
        fm[py:py + h_, px:px + w_] = np.where(take, Bq, T)
        kn[py:py + h_, px - XM0:px - XM0 + w_] = True
yy_, xx_ = np.mgrid[my0:H, XM0:XS].astype(np.float32)
mm = gaussian_filter(np.clip((xx_ - xR(yy_ - U) - 14) / 10, 0, 1), 1.5)
reg = cv[my0:H, XM0:XS]
reg[:] = reg * (1 - mm) + fm[my0:H, XM0:XS] * mm

rows = np.arange(H)
def tile(xt0, w, c0):
    """target cols xt0..xt0+w from source cols c0.., each layer shifted along its slope"""
    Dx = xt0 - c0
    dfar, dnear = int(round(S_FAR * Dx)), int(round(S_NEAR * Dx))
    up = cv[np.clip(rows - dfar, 0, H - 1)][:, c0:c0 + w]
    lo = cv[np.clip(rows - dnear, 0, H - 1)][:, c0:c0 + w]
    xs = np.arange(xt0, xt0 + w)
    t = np.clip((rows[:, None] - (y_mid(xs)[None, :] - 22)) / 44, 0, 1)
    return up * (1 - t) + lo * t

out = cv.copy()
out[:, XS:] = 0
T, OV = 130, 40
x = XS - OV
rng = np.random.default_rng(3); used = []
while x < W:
    w = min(T + OV, W - x)
    cands = []
    for c0 in range(1705, 1990 - w + 1, 5):
        if any(abs(c0 - u) < 45 for u in used[-2:]): continue      # no repeated shapes tile after tile
        B = tile(x, w, c0)
        cands.append((((B[:, :OV] - out[:, x:x + OV]) ** 2).mean(), c0))
    cands.sort(); cost, c0 = cands[rng.integers(min(3, len(cands)))]
    B = tile(x, w, c0); used.append(c0); best = (cost,)
    print("tile at", x, "src", c0, "cost", round(best[0], 1))
    take = np.ones((H, w), bool)
    take[:, :OV] = seam_cut(out[:, x:x + OV], B[:, :OV])
    out[:, x:x + w] = np.where(take, B, out[:, x:x + w])
    x += T
out[U:Y(YO0), :XS] = orig[:YO0, :XS]

# ---------- alpha + save ----------
a = alpha(W // 2, H // 2)
a = np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))
a[U:U + OH, :OW] = 255
g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, a]), "RGBA").save(f"{HERE}/out/location-slon-v3-map-extended.webp", quality=92, method=6)
bg = np.array([241, 239, 234], np.float32); af = a[..., None] / 255.0
comp = (np.repeat(out[..., None], 3, 2).clip(0, 255) * af + bg * (1 - af)).astype(np.uint8)
Image.fromarray(comp).resize((1300, 972), Image.LANCZOS).save(f"{HERE}/out/slon-caly.png")
Image.fromarray(comp).crop((1400, 0, 2600, 1944)).resize((600, 972), Image.LANCZOS).save(f"{HERE}/slon/prev_right.png")
Image.fromarray(comp).crop((0, 1400, 2600, 1944)).resize((1300, 272), Image.LANCZOS).save(f"{HERE}/slon/prev_bottom.png")
print("ok")
