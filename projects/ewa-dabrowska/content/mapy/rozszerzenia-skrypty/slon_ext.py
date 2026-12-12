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
out[U:U + OH, :XS] = orig[:, :XS]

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
print("ok")
