"""Pełzacze: natural right + bottom extension (no mirror, no band copy).
Work scale = original resized to 2000x1296; canvas 2600x1944, original at (0, 324).
Right: hills warp-copied in overlapping tiles (source cols 1750-1989), ridge lines bent
       (continue down, then rise a little), tiles joined with min-error seams (quilting).
Bottom: tree clumps cut by the edge closed with drawn crowns (power-diagram cells)."""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_erosion, binary_dilation, median_filter, binary_fill_holes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outpaint import lama
from preview import alpha

HERE = os.path.dirname(os.path.abspath(__file__))
OW, OH, U, R, D = 2000, 1296, 324, 600, 324
SEAM = 1290                              # last ~6 rows of the original are a soft smear
W, H = OW + R, OH + U + D
rng = np.random.default_rng(11)
orig = np.array(Image.open(f"{HERE}/pelz/orig2000.png").convert("L")).astype(np.float32)
MEADOW, SKY = 248.0, 252.0
Y = lambda yo: yo + U

cv = np.full((H, W), MEADOW, np.float32)
cv[:U, :] = SKY
cv[U:U + OH, :OW] = orig
# meadow next to the original edges: start from the edge tone, settle to 248
fade = lambda n: np.clip(np.arange(n) / 60.0, 0, 1)[:, None]
edge_b = gaussian_filter(np.clip(orig[SEAM - 12:SEAM, :], 236, 255).mean(0), 12)
nb = H - U - SEAM
cv[U + SEAM:, :OW] = edge_b[None, :] * (1 - fade(nb)) + MEADOW * fade(nb)
edge_r = median_filter(np.median(orig[:, -12:], 1), 31)
cv[U:U + OH, OW:] = (edge_r[:, None] * (1 - fade(R).T) + MEADOW * fade(R).T)
base = cv.copy()

# ---------------- right: hills ----------------
sm = gaussian_filter(orig, (0, 3))
cols = np.arange(1700, 2000)
def track(guess, half=22, pen=6.0, img=None):
    """dark line followed column by column (DP, max 2 px step per column)."""
    img = gaussian_filter(orig, 1.2) if img is None else img
    off = np.arange(-half, half + 1)
    rows = np.array([int(guess(c)) + off for c in cols])          # (C, K)
    cost = np.array([img[rows[i], c] for i, c in enumerate(cols)])
    K = len(off); M = cost.copy(); back = np.zeros_like(M, int)
    for i in range(1, len(cols)):
        best = np.full(K, np.inf); arg = np.zeros(K, int)
        for d in (-2, -1, 0, 1, 2):
            j = np.arange(K) - d - (rows[i, 0] - rows[i - 1, 0])   # same absolute row
            ok = (j >= 0) & (j < K)
            v = np.full(K, np.inf); v[ok] = M[i - 1, j[ok]] + pen * abs(d)
            m = v < best; best[m] = v[m]; arg[m] = j[m]
        M[i] += best; back[i] = arg
    k = int(np.argmin(M[-1])); path = np.zeros(len(cols))
    for i in range(len(cols) - 1, -1, -1):
        path[i] = rows[i, k]; k = back[i, k]
    return gaussian_filter(path, 4, mode="nearest")
sk = gaussian_filter(orig, (0.8, 2.5))
ys_det = gaussian_filter(np.array([np.argmax(sk[300:, c] < 215) + 300 for c in cols], float), 3, mode="nearest")
fr = gaussian_filter(orig, (1.5, 6))
gf = lambda c: 494 + (c - 1880) * 0.236
yf_det = []
for c in cols:
    g0 = int(gf(c)); w = fr[g0 - 10:g0 + 11, c]; yf_det.append(g0 - 10 + np.argmin(w))
yf_det = gaussian_filter(np.array(yf_det, float), 4, mode="nearest")
EDGE = 1990                                   # last clean column of the original
# skyline: the original bends up in its last ~35 px - continue the steady slope instead
SKE = 1958
_m = (cols >= 1900) & (cols <= SKE); _p = np.polyfit(cols[_m], ys_det[_m], 1)
ys_det[cols > SKE] = np.polyval(_p, cols[cols > SKE])
yf_det[cols > EDGE] = yf_det[cols == EDGE][0] + (cols[cols > EDGE] - EDGE) * 0.15
print('ys', ys_det[[0, 100, 200, 260, 288, 299]].round(1), 'yf', yf_det[[0, 100, 200, 260, 288, 299]].round(1))
ys_src = lambda c: np.interp(c, cols, ys_det)
yf_src = lambda c: np.interp(c, cols, yf_det)
# slopes at the edge, from the real lines
sl = lambda v: np.polyfit(cols[(cols > 1930) & (cols <= EDGE)], v[(cols > 1930) & (cols <= EDGE)], 1)[0]
SS0, SF0 = float(np.clip(np.polyfit(cols[_m], ys_det[_m], 1)[0], 0.06, 0.14)), float(np.clip(sl(yf_det), 0.12, 0.24))
YS0, YF0 = ys_src(OW - 1), yf_src(OW - 1)
print('slopes', round(SS0, 3), round(SF0, 3), 'start', round(YS0, 1), round(YF0, 1))
def bend(x, s0, xm):
    x = np.asarray(x, float)
    return s0 * x - s0 / (2 * xm) * x * x
def mk(src, Y0, s0, xm):
    def f(x):
        x = np.asarray(x, float)
        return np.where(x < 0, src(OW - 1 + np.minimum(x, 0)), Y0 + bend(np.maximum(x, 0), s0, xm))
    return f
ys_t = mk(ys_src, YS0, SS0, 330)
yf_t = mk(yf_src, YF0, SF0, 350)
BAND = 135
yy = np.arange(OH, dtype=np.float32)
def warped(x, c):
    """target column x' (rel. to OW) built from source column c."""
    kt = [0, ys_t(x), yf_t(x), yf_t(x) + BAND + 80, OH]
    ks = [0, ys_src(c), yf_src(c), yf_src(c) + BAND + 80, OH]
    return np.interp(np.interp(yy, kt, ks), np.arange(OH), orig[:, c])

OV, TW, SRC0 = 40, 120, 1830           # overlap, stride, source start (tile = 160 cols)
def tile(k):
    sx = -OV + TW * k
    xs = np.arange(sx, sx + TW + OV)
    return sx, np.stack([warped(x, SRC0 + (x - sx)) for x in xs], 1)

def seam_cut(A, B, lo=0, hi=None, rows_hi=None):
    """min-error vertical seam; returns mask True = take B. rows_hi=(y0, y1, hi2): tighter limit there."""
    e = gaussian_filter((A - B) ** 2, 1.0)
    h, w = e.shape; hi = hi or w
    e[:, :lo] = 1e9; e[:, hi:] = 1e9
    if rows_hi: e[rows_hi[0]:rows_hi[1], rows_hi[2]:] = 1e9
    M = e.copy(); back = np.zeros((h, w), int)
    for y in range(1, h):
        prev = np.stack([np.r_[1e18, M[y - 1, :-1]], M[y - 1], np.r_[M[y - 1, 1:], 1e18]])
        j = np.argmin(prev, 0); back[y] = j - 1
        M[y] += prev[j, np.arange(w)]
    p = np.zeros(h, int); p[-1] = np.argmin(M[-1])
    for y in range(h - 1, 0, -1):
        p[y - 1] = np.clip(p[y] + back[y, p[y]], 0, w - 1)
    return np.arange(w)[None, :] >= p[:, None]

LIMIT = int(yf_t(np.arange(R)).max() + BAND + 80)
strip = np.full((LIMIT, OV + R), MEADOW, np.float32)    # columns x' = -OV .. R-1
strip[:, :OV] = orig[:LIMIT, OW - OV:OW]
for k in range(6):
    sx, T = tile(k)
    T = T[:LIMIT]
    a0 = sx + OV                                         # strip index of tile start
    n = min(T.shape[1], strip.shape[1] - a0)
    A = strip[:, a0:a0 + OV]; B = T[:, :OV]
    take = (seam_cut(A, B, 0, OV - 8, (int(ys_src(1960)) - 30, int(ys_src(1960)) + 30, 4)) if k == 0
            else seam_cut(A, B, 0, OV))                 # k=0: left of soft edge; at the skyline before its bend
    strip[:, a0:a0 + OV] = np.where(take, B, A)
    strip[:, a0 + OV:a0 + n] = T[:, OV:n]
cv[U:U + LIMIT, OW - OV:] = strip

# ---------------- crowns renderer (power diagram) ----------------
SS = 2
CROWN = np.zeros((H, W), bool)
def render(discs, box, ymin, shadow=(20, 12), bumps=10, seam_y=None, overlay=False, xfade=0):
    x0, y0, x1, y1 = box
    w, h = (x1 - x0) * SS, (y1 - y0) * SS
    yy_, xx_ = np.mgrid[0:h, 0:w].astype(np.float32)
    px, py = xx_ / SS + x0, yy_ / SS + y0
    noise = gaussian_filter(rng.standard_normal((h, w)).astype(np.float32), 6 * SS)
    noise /= noise.std() + 1e-6
    allD = list(discs)
    for cx, cy, r in discs:                            # scallop bumps on the outer boundary
        for _ in range(bumps):
            t = rng.uniform(0.05 * np.pi, 0.95 * np.pi) if seam_y else rng.uniform(0, 2 * np.pi)
            br = r * rng.uniform(0.18, 0.3)
            allD.append((cx + (r - br * 0.4) * np.cos(t), cy + (r - br * 0.4) * np.sin(t), br, -1))
    lab = np.zeros((h, w), int)
    inside = np.zeros((h, w), bool)
    for i, d in enumerate(allD):
        cx, cy, r = d[:3]
        dd = (px - cx) ** 2 + (py - cy) ** 2
        inside |= dd < r * r
    order = sorted(range(len(discs)), key=lambda i: discs[i][1])   # nearer (lower) crowns on top
    for i in order:
        cx, cy, r = discs[i]
        dd = np.sqrt((px - cx) ** 2 + (py - cy) ** 2)
        lab[dd < r * (1 + 0.05 * noise)] = i + 1
    lab[inside & (lab == 0)] = -1
    Um = binary_fill_holes(inside)
    inner = np.zeros_like(Um)
    inner[:, 1:] |= lab[:, 1:] != lab[:, :-1]; inner[1:, :] |= lab[1:, :] != lab[:-1, :]
    inner = binary_dilation(inner, iterations=1) & Um
    dash = gaussian_filter(rng.random((h, w)).astype(np.float32), 2.5 * SS)
    inner &= dash > np.percentile(dash, 25)
    sh = np.zeros_like(Um)
    dy, dx = shadow[1] * SS, shadow[0] * SS
    sh[dy:, dx:] = Um[:-dy, :-dx]
    sh = binary_erosion(sh, iterations=SS) & ~Um
    img = np.full((h, w), MEADOW, np.float32)
    img[sh] = 197
    img = gaussian_filter(img, 1.0 * SS)
    fill = np.full((h, w), 250.0, np.float32)
    hatch = ((xx_ + yy_ * 0.55) // (3 * SS) % 2 == 0)
    for i in range(1, len(discs) + 1):
        cx, cy, r = discs[i - 1][:3]
        t = ((px - cx) * 0.6 + (py - cy) * 0.8) / r
        sel = (lab == i) & Um & (t > 0.3) & hatch
        fill[sel] -= 8 * np.clip((t[sel] - 0.3) * 2, 0, 1)
    img[Um] = fill[Um]
    img[inner] = 205
    line = Um & ~binary_erosion(Um, iterations=int(3 * SS))
    img[line] = 140
    img = gaussian_filter(img, 0.35 * SS)
    small = np.array(Image.fromarray(img).resize((x1 - x0, y1 - y0), Image.BOX))
    touched = np.array(Image.fromarray(((Um | sh) * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.BOX)) > 0
    touched = binary_dilation(touched, iterations=3)
    rows = (np.arange(y0, y1)[:, None] >= ymin)
    reg = cv[y0:y1, x0:x1]
    m = rows & touched
    if overlay:
        m = rows & (np.array(Image.fromarray((Um * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.BOX)) > 0)
    if xfade:                                          # cross-fade into the original above ymin
        yr = np.arange(y0, y1)[:, None]
        wv = np.clip((yr - (ymin - xfade)) / xfade, 0, 1) * np.ones((1, x1 - x0))
        mm = touched & (yr >= ymin - xfade) & (yr < ymin)
        reg[mm] = (wv * small + (1 - wv) * reg)[mm]
    reg[m] = small[m]
    um_s = np.array(Image.fromarray((Um * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.BOX)) > 0
    CROWN[y0:y1, x0:x1] |= rows & binary_dilation(um_s, iterations=2)

def seam_discs(P, depths):
    """discs passing through consecutive crossing points on the bottom edge."""
    out = []
    for (a, b), d in zip(zip(P[:-1], P[1:]), depths):
        hw = (b - a) / 2; k = (d * d - hw * hw) / (2 * d)
        out.append(((a + b) / 2, Y(SEAM) + k, d - k))
    return out

YB = Y(SEAM)
A_d = seam_discs([443, 503, 575, 613], [52, 58, 34]) + [(520, YB + 52, 34), (575, YB + 44, 24)]
render(A_d, (380, YB - 40, 720, YB + 160), YB, bumps=6, seam_y=YB, xfade=22)
B_d = seam_discs([823, 926, 1072, 1157, 1237, 1322, 1393, 1469, 1534],
                 [72, 96, 48, 38, 84, 50, 32, 58]) + [
    # irregular clump: long lobe down-left, shallow notch mid, short right side
    (872, YB + 92, 50), (928, YB + 148, 46), (868, YB + 168, 30), (990, YB + 196, 36), (1012, YB + 120, 28),
    (1050, YB + 70, 34), (1118, YB + 52, 24), (1188, YB + 62, 30),
    (1262, YB + 98, 56), (1318, YB + 158, 38), (1236, YB + 166, 26),
    (1402, YB + 50, 26), (1462, YB + 76, 40), (1520, YB + 58, 24)]
render(B_d, (760, YB - 40, 1640, YB + 280), YB, bumps=6, seam_y=YB, xfade=22)
# small bushes cut by the bottom edge inside the clumps: close them
for cx, r in [(595, 6), (1157, 8), (1238, 5), (1469, 12)]:
    d_ = [(cx, YB - 1, r)]
    render(d_, (cx - r - 6, YB - 4, cx + r + 6, YB + r + 6), YB, bumps=0, overlay=True)

def bush(cx, cy, parts, ymin=0):
    discs = [(cx + dx, cy + dy, r) for dx, dy, r in parts]
    x0 = int(min(d[0] - d[2] for d in discs)) - 12; x1 = int(max(d[0] + d[2] for d in discs)) + 30
    y0 = int(min(d[1] - d[2] for d in discs)) - 12; y1 = int(max(d[1] + d[2] for d in discs)) + 24
    render(discs, (x0, y0, x1, y1), ymin, shadow=(9, 6), bumps=4)
# a few loose trees around the clump
for cx, dy, parts in [(1088, 178, [(0, 0, 17), (14, 6, 11)]), (1372, 214, [(0, 0, 21)]),
                      (1590, 104, [(0, 0, 15), (12, 8, 10)]), (1160, 236, [(0, 0, 12)])]:
    bush(cx, YB + dy, parts, YB)
# close bushes cut by the right edge (original side restored below)
bush(2003, Y(1001), [(-6, -3, 13), (9, 5, 11), (18, 12, 8)], 0)
bush(2000, Y(1032), [(0, 0, 9), (11, 3, 7)], 0)
for cx, cy, parts in [
    (2150, Y(860), [(0, 0, 14), (16, 4, 10)]),
    (2330, Y(1110), [(0, 0, 18), (22, 6, 14), (-16, 8, 10)]),
    (2480, Y(940), [(0, 0, 11)]),
    (2240, Y(1250), [(0, 0, 12), (14, 2, 9)]),
    (230, Y(1420), [(0, 0, 16), (18, 6, 11)]),
    (700, Y(1500), [(0, 0, 12)]),
    (1700, Y(1390), [(0, 0, 17), (20, 4, 12), (36, 10, 9)]),
    (1880, Y(1520), [(0, 0, 12), (14, 4, 9)]),
    (2120, Y(1400), [(0, 0, 13)]),
]:
    bush(cx, cy, parts, 0)
# the original stays untouched (except the soft last columns replaced by the seam)
cv[U:U + SEAM - 24, :OW - OV] = orig[:SEAM - 24, :OW - OV]
cv[U + LIMIT:U + SEAM, OW - OV:OW] = orig[LIMIT:SEAM, OW - OV:OW]

# ---------------- LaMa: forest band -> meadow ----------------
rgb = np.repeat(np.clip(cv, 0, 255).astype(np.uint8)[..., None], 3, 2)
cx0, cy0, cx1, cy1 = 1700, Y(450), W, Y(900)
crop = rgb[cy0:cy1, cx0:cx1].copy()
mask = np.zeros(crop.shape[:2], bool)
for i in range(0, R, 2):
    yb_ = int(yf_t(i) + BAND - 5)
    mask[Y(yb_) - cy0:Y(yb_ + 75) - cy0, OW + i - cx0:OW + i + 2 - cx0] = True
for i in range(0, R):                                  # below the transition: plain meadow
    yb_ = int(yf_t(i) + BAND + 70)
    crop[Y(yb_) - cy0:, OW + i - cx0] = base[Y(yb_):cy1, OW + i].astype(np.uint8)[..., None]
rgb[cy0:cy1, cx0:cx1] = lama(crop, mask)
g = rgb[..., 0].astype(np.float32)

# ---------------- faint vertical pen streaks of the meadow (as in the original) ----------------
from scipy.ndimage import affine_transform
tex = gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (12, 0.6))
tex = affine_transform(tex, [[1, 0], [-0.12, 1]], mode="wrap")      # slight slant
tex = np.minimum(tex, 0); tex = (tex - tex.mean()) / tex.std() * 1.3
tex[:, OW:] *= 0.55
ext = np.ones((H, W), bool); ext[U:U + SEAM, :OW] = False
dist = np.zeros((H, W), np.float32)
dist[U + SEAM:, :] = np.arange(H - U - SEAM)[:, None]
dist[:U + SEAM, OW:] = np.arange(R)[None, :]
amp = np.clip(1 - dist / 260, 0.35, 1)
sel = ext & (g > 225) & (np.arange(H)[:, None] > U + 400)
sel &= ~CROWN
g[sel] += (tex * amp)[sel]
# soften the bottom seam: faint texture of the last original rows fades out below it
det = np.clip(orig[SEAM - 18:SEAM][::-1] - edge_b[None, :], -9, 5)
for k in range(18):
    wk = 0.5 * (1 + np.cos(np.pi * k / 18)) * 0.9
    row = U + SEAM + k
    g[row, :OW] += wk * det[k] * (orig[SEAM - 1 - k] > 236)
g = np.clip(g, 0, 255)

# ---------------- alpha + save ----------------
a = alpha(W // 2, H // 2)
a = np.array(Image.fromarray((a * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR))
a[U:U + OH, :OW] = 255
g8 = np.clip(g, 0, 255).astype(np.uint8)
im = Image.fromarray(np.dstack([g8, g8, g8, a]), "RGBA")
p = f"{HERE}/out/location-pelz-v3-map-extended.webp"
im.save(p, quality=92, method=6)
bg = np.array([241, 239, 234], np.float32)
af = a[..., None] / 255.0
comp = (np.repeat(g[..., None], 3, 2) * af + bg * (1 - af)).astype(np.uint8)
Image.fromarray(comp).save(f"{HERE}/pelz/prev_full.png")
Image.fromarray(comp).resize((W // 2, H // 2), Image.LANCZOS).save(f"{HERE}/pelz/prev_half.png")
Image.fromarray(comp).crop((1700, 600, 2600, 1150)).save(f"{HERE}/pelz/z_right.png")
Image.fromarray(comp).crop((380, 1500, 1680, 1944)).save(f"{HERE}/pelz/z_bot.png")
print("saved", p, os.path.getsize(p) // 1024, "KB")
