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
XL = 1900                                   # below the old tip the bank is redrawn from here
YJ = 1022                                   # original kept above this row near the edge
x0, y0 = XL + 18 - OVQ, Y(TOPB - 20)
LAND_BOTTOM = H
land = cv.copy(); known = np.zeros((H, W), bool)
known[:, :XS] = True; known[:Y(TOPB), :] = True; known[Y(YJ):, XL + 18:XS] = False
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

# ---------- 4. shore: the right bank keeps its line toward the camera (no widening) ----------
rng2 = np.random.default_rng(11)
def irregular(y0, amp, n=4000, fine=True):
    """slow bays and bulges along a shore (orig rows), growing toward the camera"""
    t = np.arange(n, dtype=np.float32)
    f = sum(a * np.sin(2 * np.pi * t / L + rng2.uniform(0, 6.3)) for a, L in [(1.0, 230), (0.75, 120), (0.55, 64), (0.3, 34), (0.18, 19)][:5 if fine else 4])
    f += gaussian_filter(rng2.standard_normal(n), 6 if fine else 12) * (9 if fine else 14)
    f = f / np.abs(f[:800]).max() * amp
    return lambda y: np.interp(np.asarray(y, np.float32) - y0, t, f) * np.clip((np.asarray(y, np.float32) - y0) / 50, 0, 1) * (1 + np.clip(np.asarray(y, np.float32) - y0, 0, None) / 700)
irrR = irregular(1045, 17)
irrL = irregular(1290, 14, fine=False)   # the bank strip is warped along it: no fast wiggles
pts = np.array([(1953, 1010), (1958, 1040), (1966, 1080), (1977, 1130), (1991, 1190), (2008, 1260),
                (2028, 1340), (2052, 1430), (2080, 1530), (2112, 1640), (2125, 1680)], float)
SS = 2
hh, ww = (H - Y(900)) * SS, (W - XL) * SS
yy_, xx_ = np.mgrid[0:hh, 0:ww].astype(np.float32)
py_, px_ = yy_ / SS + Y(900), xx_ / SS + XL
ycan = py_[:, 0]
wob = gaussian_filter(rng.standard_normal(len(ycan)), 18 * SS); wob = wob / (np.abs(wob).max() + 1e-6) * 6
sx = np.interp(ycan, Y(pts[:, 1]), pts[:, 0]) + irrR(ycan - U) + wob * np.clip((ycan - Y(1045)) / 40, 0, 1)
inside = (px_ > sx[:, None]) | (py_ < Y(YJ))
for yb in np.linspace(Y(1035), H + 10, 90):              # crowns bulging over the shore toward the water
    xb = np.interp(yb, Y(pts[:, 1]), pts[:, 0]) + irrR(yb - U) - rng.uniform(-3, 7); br = rng.uniform(7, 19) * (1 + (yb - Y(1040)) / 900)
    inside |= (px_ - xb) ** 2 + (py_ - yb) ** 2 < br * br
line = inside & ~binary_erosion(inside, iterations=int(2.6 * SS), border_value=1)
line[: (Y(YJ) - Y(900) + 2) * SS] = False                # no outline along the join with the original
def down(m): return np.array(Image.fromarray(m.astype(np.float32)).resize((ww // SS, hh // SS), Image.BOX))
land_a, line_a = down(inside), down(line)

# water for the redrawn part: river lines continued from the original edge
nxl = W - XL
gl = np.ones((H - r0, nxl), np.float32)
for i in range(H - r0):
    x = rng.integers(0, 60)
    while x < nxl:
        x += rng.integers(90, 320); g = rng.integers(8, 40)
        gl[i, x:x + g] = 0; x += g
WL = np.full((H - Y(900), nxl), base_t, np.float32)
WL[r0 - Y(900):] = gaussian_filter(base_t + dev[:, None] * gl, (0.4, 1.5))

out = cv.copy()
out[Y(TOPB - 20):Y(900), XS - OVQ:] = land[Y(TOPB - 20):Y(900), XS - OVQ:]
L = land[Y(900):, XL:]
mix = land_a * L + (1 - land_a) * WL
mix = mix * (1 - line_a) + 95 * line_a
cols = np.arange(XL, W); rows = np.arange(Y(900), H)
use = (cols[None, :] >= XS - OVQ) | ((rows[:, None] >= Y(YJ)) & (cols[None, :] >= XL + 18))
o = out[Y(900):, XL:]
o[use] = mix[use]
# keep the original everywhere else on its side of the edge
keep = np.ones((OH, XS - 40), bool)
keep[YJ:, XL + 18 - 0:] = False
o2 = out[U:U + OH, :XS - 40]; o2[keep] = orig[:, :XS - 40][keep]
# bottom band below the redrawn bank: river lines (the old copy repeated the bank tip as an islet)
cw0 = 1860
blk = gaussian_filter(base_t + dev[:, None] * gl[:, :XL + 18 - cw0], (0.4, 1.5))[Y(1300) - r0:]
out[Y(1300):, cw0:XL + 18] = blk

# ---------- 5. bottom: natural continuation (meadow, wood, left bank, river) ----------
YB0 = 1290                                   # original kept above this row
EXM = orig[1060:1172, 300:600]               # meadow: hatch, dots, tufts
EXW = orig[1095:1290, 700:1185]              # wood: big crowns
PB, OB = 48, 14
cM = sliding_window_view(EXM, (PB, PB))[::2, ::2].reshape(-1, PB, PB)
cM = cM[(cM < 170).mean((1, 2)) < 0.03]          # no big hatched shadow blocks
cW = sliding_window_view(EXW, (PB, PB))[::2, ::2].reshape(-1, PB, PB)
spts = np.array([(1394, 1100), (1359, 1200), (1339, 1250), (1328, 1290), (1300, 1380), (1270, 1480), (1240, 1580), (1226, 1640)], float)
shoreL = lambda yo: np.interp(yo, spts[:, 1], spts[:, 0]) + irrL(yo)
woodL = lambda yo: 640 - 0.25 * (yo - YB0)
XB1 = 1400                                   # land quilting width
bq = out.copy(); kn = np.zeros((H, W), bool); kn[:Y(YB0), :] = True
for py in range(Y(YB0) - OB, H, PB - OB):
    for px in range(0, XB1, PB - OB):
        h_ = min(PB, H - py); w_ = min(PB, XB1 - px)
        T = bq[py:py + h_, px:px + w_]; K = kn[py:py + h_, px:px + w_]
        yo = py + h_ / 2 - U; xc = px + w_ / 2
        C = (cM if xc < woodL(yo) else cW)[:, :h_, :w_]
        if K.any():
            ssd = (((C - T[None]) ** 2) * K[None]).sum((1, 2)) / K.sum()
            B = C[rng.choice(np.argsort(ssd)[:5])]
        else:
            B = C[rng.integers(len(C))]
        take = np.ones((h_, w_), bool)
        if K[:, :OB].all() and w_ > OB: take[:, :OB] &= seam_cut(T[:, :OB], B[:, :OB])
        if K[:OB, :].all() and h_ > OB: take[:OB, :] &= seam_cut(T[:OB, :], B[:OB, :], axis=0)
        take |= ~K
        bq[py:py + h_, px:px + w_] = np.where(take, B, T)
        kn[py:py + h_, px:px + w_] = True
# masks at 2x: land left of the continued shore (crowns bulge into the water)
y0b = Y(YB0) - OB - 2
hb, wb = (H - y0b) * SS, (XL + 18) * SS
yyb, xxb = np.mgrid[0:hb, 0:wb].astype(np.float32)
pyb, pxb = yyb / SS + y0b, xxb / SS
wobb = gaussian_filter(rng.standard_normal(hb), 16 * SS); wobb = wobb * 0                    # shore detail now comes from the bank strip (5b)
sxb = shoreL(pyb[:, 0] - U) + wobb
landb = pxb < sxb[:, None]
for yb in []:
    xb = shoreL(yb - U) + rng.uniform(-6, 3); br = rng.uniform(8, 20)
    landb |= (pxb - xb) ** 2 + (pyb - yb) ** 2 < br * br
landb[: (OB + 2) * SS] = pxb[: (OB + 2) * SS] < shoreL(YB0)   # rows above the seam: original decides
lineb = landb & ~binary_erosion(landb, iterations=int(2.6 * SS), border_value=1)
lineb[:] = False
# dark hatched bank slope along the shore (as in the original strip next to the water)
dist_sh = sxb[:, None] - pxb
hatch = ((np.floor(pxb + 0.25 * pyb) % 4) < 1.2)
slope_w = 55 + 25 * gaussian_filter(rng.standard_normal(hb), 20 * SS)[:, None] / 0.05
slope = landb & (dist_sh < np.clip(slope_w, 30, 95)) & hatch
la, li, sl = down(landb), down(lineb), down(slope)
la = np.array(Image.fromarray(landb.astype(np.float32)).resize((wb // SS, hb // SS), Image.BOX))
li = np.array(Image.fromarray(lineb.astype(np.float32)).resize((wb // SS, hb // SS), Image.BOX))
sl = np.array(Image.fromarray(slope.astype(np.float32)).resize((wb // SS, hb // SS), Image.BOX))
# water lines continuing the river rows
gb = np.ones((H - r0, XL + 18), np.float32)
for i in range(H - r0):
    x = rng.integers(0, 60)
    while x < XL + 18:
        x += rng.integers(90, 320); g = rng.integers(8, 40); gb[i, x:x + g] = 0; x += g
wat_b = gaussian_filter(base_t + dev[:, None] * gb, (0.4, 1.5))[y0b - r0:]
landpix = bq[y0b:, :XL + 18]
mixb = la * landpix + (1 - la) * wat_b
mixb = mixb * (1 - 0.45 * sl) + 0.45 * sl * 120
mixb = mixb * (1 - li) + 95 * li
rowsb = np.arange(y0b, H)[:, None]
colsb = np.arange(XL + 18)[None, :]
useb = (rowsb >= Y(YB0)) | ((rowsb >= Y(YB0) - OB) & (la > 0.99))
ob = out[y0b:, :XL + 18]
useb = np.broadcast_to(useb, ob.shape)
ob[useb] = mixb[useb]

# ---------- 5b. the left bank strip (slope, tree shadows, shore outline) continued along the shore ----------
from scipy.ndimage import map_coordinates
SC = 1.15                                     # toward the camera things get a bit bigger
D0, D1 = -14, 175                             # strip: d = shoreL(y) - x (d > 0 is land)
dt = np.arange(D0, D1, dtype=np.float32)
def strip_from_orig(rows, scale=1.0):
    ry = np.repeat(rows[:, None].astype(np.float32), len(dt), 1)
    rx = shoreL(ry) - dt[None] / scale
    return map_coordinates(orig, [ry, rx], order=1, mode="nearest")
# exemplar (source rows 1095..1290, in target scale)
src_rows = np.arange(1095, 1290, 1 / SC)
E = strip_from_orig(src_rows, SC)
TH, TO = 64, 18
Ttop = 1290 - 40
Ts = np.zeros((H - U + 40 - Ttop, len(dt)), np.float32)
Ts[:40] = strip_from_orig(np.arange(Ttop, 1290).astype(np.float32))
yk = 40
while yk < len(Ts):
    h_ = min(TH, len(Ts) - yk + TO)
    top = Ts[yk - TO:yk]
    cands = np.arange(0, len(E) - h_)
    ssd = np.array([((E[c:c + TO] - top) ** 2).mean() for c in cands])
    c = rng.choice(cands[np.argsort(ssd)[:4]])
    B = E[c:c + h_].copy()
    cut = seam_cut(top, B[:TO], axis=0)      # True = take B
    B[:TO] = np.where(cut, B[:TO], top)
    Ts[yk - TO:yk - TO + h_] = B
    yk += h_ - TO
# write back in image coords: rows from the seam overlap down
y_w0 = 1290 - 14
for yo in range(y_w0, H - U):
    sx = shoreL(yo)
    xs = np.arange(int(sx - D1 + 1), int(sx - D0))
    xs = xs[(xs >= 0) & (xs < XL + 18)]
    d = sx - xs
    v = np.interp(d, dt, Ts[yo - Ttop])
    w = np.clip((d + 10) / 6, 0, 1) * np.clip((D1 - 4 - d) / 34, 0, 1)
    out[Y(yo), xs] = out[Y(yo), xs] * (1 - w) + v * w

# ---------- 5c. small spits like the original one on the right bank (y ~780): a narrow tongue, a dark bush at the tip ----------
sxR = lambda yo: np.interp(yo, pts[:, 1], pts[:, 0]) + irrR(yo)
def spit(yo, side, length, width, ang, seed):
    r_ = np.random.default_rng(seed)
    base_x = (sxR(yo) + 10) if side == "R" else (shoreL(yo) - 10)
    dirx = -1 if side == "R" else 1
    tx, ty = base_x + dirx * length * np.cos(ang), Y(yo) - length * np.sin(ang)
    bx, by = base_x, Y(yo)
    x0, x1 = int(min(bx, tx) - 30), int(max(bx, tx) + 30); y0, y1 = int(min(by, ty) - 40), int(max(by, ty) + 40)
    yy, xx = np.mgrid[y0 * SS:y1 * SS, x0 * SS:x1 * SS].astype(np.float32) / SS
    m = np.zeros(yy.shape, bool)
    n = 60; wig = gaussian_filter(r_.standard_normal(n), 4) * 5
    for i in range(n):
        t = i / (n - 1)
        cx, cy = bx + (tx - bx) * t, by + (ty - by) * t + wig[i] * t * (1 - t) * 4
        rr = width * (1 - 0.5 * t ** 0.8) * (1 + 0.12 * np.sin(9 * t + seed))
        m |= (xx - cx) ** 2 + (yy - cy) ** 2 < rr * rr
    tipr = width * 0.5
    bush = np.zeros_like(m)
    for k in range(6):
        a_ = r_.uniform(0, 6.3); rd = r_.uniform(0.1, 0.45) * tipr
        bush |= (xx - tx - rd * np.cos(a_)) ** 2 + (yy - ty - rd * np.sin(a_)) ** 2 < (tipr * r_.uniform(0.45, 0.7)) ** 2
    for k in range(7):                          # small bumps along the sides
        t = r_.uniform(0.25, 0.9); sd = r_.choice([-1, 1])
        cx, cy = bx + (tx - bx) * t, by + (ty - by) * t + sd * width * (1 - 0.5 * t) * 0.85
        rb = width * r_.uniform(0.18, 0.3)
        m |= (xx - cx) ** 2 + (yy - cy) ** 2 < rb * rb
    m |= bush
    reg = out[y0:y1, x0:x1]
    # water = bright, flat (only the faint river lines); land = hatching / outlines
    hp = np.abs(reg - gaussian_filter(reg, 1.2))
    wet1 = (gaussian_filter(reg, 2.5) > 228) & (gaussian_filter(hp, 2.5) < 5.5)
    wet1 = binary_erosion(binary_dilation(wet1, iterations=2), iterations=2)
    up = lambda a: np.repeat(np.repeat(a, SS, 0), SS, 1)
    wet = up(wet1)
    near = binary_dilation(wet, iterations=int(9 * SS))          # water + the shore outline next to it
    paint = m & near
    hat = (np.floor(xx - 0.9 * yy) % 3.6) < 1.4
    dense = (np.floor(xx - 0.9 * yy) % 2.6) < 1.1
    val = np.where(hat, 158, 238).astype(np.float32)
    val = np.where(bush, np.where(dense, 118, 222), val)
    pin = binary_erosion(paint, iterations=int(2.2 * SS), border_value=0)
    edge = paint & ~pin & binary_dilation(wet & ~m, iterations=int(2.5 * SS))
    bedge = bush & ~binary_erosion(bush, iterations=int(2.0 * SS))
    dn_ = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((x1 - x0, y1 - y0), Image.BOX))
    pa, ed, be = dn_(paint), dn_(edge), dn_(bedge & paint)
    vv = dn_(val * paint) / np.maximum(pa, 1e-3)
    reg[:] = reg * (1 - pa) + vv * pa
    e2 = np.maximum(ed, be)
    reg[:] = reg * (1 - e2) + 95 * e2
# (spits removed on request: only a more irregular shore line)

# ---------- 6. the meadow road: continue it past the old frame edge (it bent toward the camera) ----------
RX0 = 470                                     # redraw from here leftward (the bottom rows were re-quilted)
_rx = np.array([360, 380, 400, 420, 440, 460, 480]); _ry = np.array([1282, 1280, 1279, 1277, 1274.5, 1270.5, 1267])
rc = lambda x: np.where(x >= 360, np.interp(x, _rx, _ry), 1282 + 0.07 * (360 - x) + 0.14 * np.maximum(360 - x, 0) ** 2 / 360)
ry0, ry1 = Y(1255), Y(1380)
yy, xx = np.mgrid[ry0 * SS:ry1 * SS, 0:RX0 * SS].astype(np.float32) / SS
xs_ = np.linspace(-10, RX0 + 10, 900); ys_ = Y(rc(xs_))
d = np.full(yy.shape, 1e9, np.float32)
for i in range(len(xs_) - 1):
    d = np.minimum(d, np.hypot(xx - xs_[i], yy - ys_[i]))
interior = d < 3.3
edge = (d >= 3.3) & (d < 4.5)
dn = lambda m: np.array(Image.fromarray(m.astype(np.float32)).resize((RX0, ry1 - ry0), Image.BOX))
ri, re = dn(interior), dn(edge)
seg = out[ry0:ry1, :RX0]
seg[:] = seg * (1 - ri) + 247 * ri
seg[:] = seg * (1 - re) + 132 * re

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
