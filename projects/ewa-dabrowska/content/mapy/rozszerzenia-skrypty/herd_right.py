"""Herd, right side (canvas x >= 1990): the old extension was a copy of the neighbouring band (it repeated the road crossing
and pushed white crowns high up). Here: the village between y 670 and a crown edge that drops to the right is re-made by
image quilting from the original's village (roads, crowns and the river bank excluded; deeper rows use the nearest village
rows scaled up 1.25x), so there is no copy of the road crossing and more village / fewer crowns. Below the edge the old
crowns stay; the edge gets a lumpy dashed crown outline like the drawing's crowns. Writes the base used by herd_road.py.
Canvas 2600 x 1944, original at (0, 324)."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_opening, binary_dilation, binary_erosion, zoom

HERE = os.path.dirname(os.path.abspath(__file__))
U = 324
rng = np.random.default_rng(7)
orig = np.array(Image.open(f"{HERE}/herd/orig2000.png").convert("L")).astype(np.float32)
prev = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended-copy.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)
H, W = cv.shape
crown_of = lambda a: binary_opening((gaussian_filter(a, 3) > 228) & (gaussian_filter(np.abs(a - gaussian_filter(a, 1.5)), 4) < 6), iterations=3)
cr = crown_of(orig)

def seam_cut(A, B, axis=1):
    """min-error seam through overlap; True = take B. axis=1: vertical seam (left overlap)."""
    if axis == 0:
        return seam_cut(A.T, B.T).T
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

# ---- village candidate bank (orig coords)
P, OV, ST = 80, 26, 6
roads = [((1070, 510), (1725, 570)), ((1380, 720), (1820, 370)), ((1215, 380), (1285, 520)), ((1080, 950), (1460, 1060))]
def segdist(px, py, a, b):
    ax, ay = a; bx, by = b; dx, dy = bx - ax, by - ay
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(px - ax - t * dx, py - ay - t * dy)
def bank(img, crm, sc, x0, x1, y0, y1, off=(0, 0)):
    ys, xs = np.mgrid[y0:y1 - P:ST, x0:x1 - P:ST]
    ys, xs = ys.ravel(), xs.ravel()
    cx, cy = (xs + P / 2) / sc + off[0], (ys + P / 2) / sc + off[1]   # centre in orig coords
    ok = np.ones(len(xs), bool)
    for a, b in roads: ok &= segdist(cx, cy, a, b) > P / sc * 0.72 + 18
    ok &= (cx > 1110 + P / sc / 2) & (cy > 250 + P / sc / 2) & ~((cx < 1340) & (cy > 545))   # pale riverside meadow
    ys, xs, cy = ys[ok], xs[ok], cy[ok]
    pt = np.stack([img[y:y + P, x:x + P] for y, x in zip(ys, xs)])
    cf = np.stack([crm[y:y + P, x:x + P].mean() for y, x in zip(ys, xs)])
    keep = cf < 0.08
    depth = cy[keep] if sc == 1 else cy[keep] + 0.25 * 600      # scaled-up rows stand in for nearer ones
    return pt[keep], depth, np.stack([xs[keep] / sc + off[0], ys[keep] / sc + off[1]], 1)
B1, D1, S1 = bank(orig, cr, 1.0, 1000, 1990, 150, 760)
o2 = zoom(orig[380:700, 1000:1990], 1.25, order=1); c2 = zoom(cr[380:700, 1000:1990].astype(np.uint8), 1.25, order=0) > 0
B2, D2, S2 = bank(o2, c2, 1.25, 0, o2.shape[1], 0, o2.shape[0], off=(1000, 380))
patches = np.concatenate([B1, B2]); depth = np.concatenate([D1, D2]); srcpos = np.concatenate([S1, S2])
small = patches.reshape(-1, P // 2, 2, P // 2, 2).mean((2, 4))
print("bank", len(B1), len(B2))

# ---- the crown line (Piotr's red line, 2026-12-12): village above, crowns below
LX = [1500, 1581, 1678, 1734, 1761, 1812, 1859, 1909, 1937, 1960, 2016, 2058, 2132, 2206, 2261, 2317, 2391, 2446, 2591, 2640]
LY = [940, 938, 944, 932, 914, 916, 960, 987, 1001, 1030, 1045, 1059, 1135, 1179, 1202, 1228, 1326, 1344, 1353, 1353]
_lx = np.arange(W + 100, dtype=np.float32)
_ly = gaussian_filter(np.interp(_lx, LX, LY), 12)
line = lambda x: np.interp(x, _lx, _ly)
LX0 = 1840                                                     # left of this the original stays as it is

# ---- quilt the village: everything right of the original, and the original's crowns that stick up above the line
X0, X1, Y0, Y1 = 1975, W, 670, 1420
yyc, xxc = np.mgrid[0:H, 0:W]
crd = binary_dilation(crown_of(cv), iterations=5)
known = np.ones((H, W), bool)
known[Y0:Y1, X0:X1] = False
known[Y0:Y1, X0:X0 + OV] = True
above_l = yyc < line(xxc) + 25
repl0 = crd & above_l & (xxc >= LX0) & (xxc < X0 + OV) & (yyc > 800)   # original crowns above the line
known &= ~repl0
out = cv.copy()
used = []; LOG = []
STEP = P - OV
for py in range(Y0 - OV - 160, Y1 - OV, STEP):
    for px in list(range(LX0 - 30, X0, STEP)) + list(range(X0, X1 - OV, STEP)):
        if px < X0 and not (~known[py:py + P, px:px + P]).any():
            continue
        if px >= X0 and py < Y0 - OV:
            continue
        h_ = min(P, H - py); w_ = min(P, W - px)
        T = out[py:py + h_, px:px + w_]; K = known[py:py + h_, px:px + w_]
        hh, ww = h_ // 2, w_ // 2
        Ts = T[:hh * 2, :ww * 2].reshape(hh, 2, ww, 2).mean((1, 3))
        Ks = K[:hh * 2, :ww * 2].reshape(hh, 2, ww, 2).min((1, 3))
        C = small[:, :hh, :ww]
        cost = (((C - Ts[None]) ** 2) * Ks[None]).sum((1, 2)) / max(Ks.sum(), 1) / 900.0
        yo = py + P / 2 - U
        cost += 1.5 * (np.clip(np.abs(depth - yo) - 50, 0, None) / 100) ** 2
        for (ux, uy) in used[-60:]:                          # no reuse of the same source nearby
            cost += 3.0 * (np.hypot(srcpos[:, 0] - ux, srcpos[:, 1] - uy) < 60)
        k = rng.choice(np.argsort(cost)[:3])
        used.append(tuple(srcpos[k])); LOG.append((px, py, k, float(depth[k]), float(cost[k])))
        B = patches[k][:h_, :w_]
        if px < X0:                                             # irregular hole in the original: fill the hole only
            take = ~K & (np.arange(w_)[None, :] < X0 - px)
        elif K[OV:, OV:].any():
            take = ~K
        else:
            take = np.ones((h_, w_), bool)
            if K[:, :OV].all(): take[:, :OV] &= seam_cut(T[:, :OV], B[:, :OV])
            if K[:OV, :].all(): take[:OV, :] &= seam_cut(T[:OV, :], B[:OV, :], axis=0)
            take |= ~K
        out[py:py + h_, px:px + w_] = np.where(take, B, T)
        known[py:py + h_, px:px + w_] |= take
holefill = gaussian_filter(repl0.astype(np.float32), 1.5)      # soften the hole edges in the original
out = np.where(xxc < X0 + OV, cv * (1 - holefill) + out * holefill, out)

# ---- junction with the original (x 1950-2240, below the line): the copy left a blurred seam, smeared hatch, a dark blot and
# broken outlines here -> real crowns transplanted from the original (x 1460-1750, y 1000-1295; no road, no islet), feathered
TDX, TDY = 490, 50
tx0, tx1, ty0, ty1 = 1905, 2240, 1035, 1345
tyy, txx = np.mgrid[ty0:ty1, tx0:tx1].astype(np.float32)
tw = np.clip((txx - tx0) / 30, 0, 1) * np.clip((tx1 - txx) / 30, 0, 1) * np.clip((ty1 - tyy) / 22, 0, 1)
tw = tw * (1 - np.clip((1960 - txx) / 12, 0, 1) * np.clip((1150 - tyy) / 20, 0, 1))   # keep the source's road end out
tw = tw * np.clip((tyy - (line(txx) - 30)) / 10, 0, 1)
cv = cv.copy()
cv[ty0:ty1, tx0:tx1] = cv[ty0:ty1, tx0:tx1] * (1 - tw) + cv[ty0 - TDY:ty1 - TDY, tx0 - TDX:tx1 - TDX] * tw
# lower-left corner (dark blot + smear where the two blend): plain crowns from x 1595-1715 / y 1130-1305 of the original
ux0, ux1, uy0, uy1, UDX, UDY = 1890, 2015, 1170, 1345, 300, 40
uyy, uxx = np.mgrid[uy0:uy1, ux0:ux1].astype(np.float32)
uw = np.clip((uxx - ux0) / 22, 0, 1) * np.clip((ux1 - uxx) / 25, 0, 1) * np.clip((uyy - uy0) / 22, 0, 1) * np.clip((uy1 - uyy) / 18, 0, 1)
cv[uy0:uy1, ux0:ux1] = cv[uy0:uy1, ux0:ux1] * (1 - uw) + cv[uy0 - UDY:uy1 - UDY, ux0 - UDX:ux1 - UDX] * uw

# ---- crown edge along the line: lumpy crowns rising a bit above it, dashed outline, clean crown fill just under the edge
SS = 2
ry0, ry1, rx0 = 820, 1440, LX0 - 20
yy, xx = np.mgrid[ry0 * SS:ry1 * SS, rx0 * SS:W * SS].astype(np.float32) / SS
crowns = yy > line(xx) + 30
cx = float(rx0)
while cx < W + 40:
    r = rng.uniform(28, 56); k = rng.uniform(0.35, 0.75)
    crowns |= (xx - cx) ** 2 + (yy - (line(cx) + r * k)) ** 2 < r * r
    cx += r * rng.uniform(0.9, 1.35)
lw = np.clip((xx - LX0) / 20, 0, 1)                            # fade the new edge in from the original at the left
edge = crowns & ~binary_erosion(crowns, iterations=int(1.8 * SS), border_value=1)
dash = edge & ((np.floor((xx * 0.8 + yy * 0.6) / 4.5) % 3) != 0)
down = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((W - rx0, ry1 - ry0), Image.BOX))
m_v = (1 - down(crowns)) * down(lw)                            # village weight
reg = out.copy()
base = cv[ry0:ry1, rx0:]
reg[ry0:ry1, rx0:] = out[ry0:ry1, rx0:] * m_v + base * (1 - m_v)
# under the new edge the old content may be village, ground hatch or the blurred seam: crown fill there (darker toward the bottom-left)
under = crowns & ~binary_erosion(crowns, iterations=int(22 * SS), border_value=1) & ~edge
dist_in = np.clip((yy - line(xx)) / 60, 0, 1)
cfill = 249 - 10 * dist_in
oldd = np.array(Image.fromarray(base).resize(((W - rx0) * SS, (ry1 - ry0) * SS), Image.BILINEAR))
need = under & (gaussian_filter(oldd, 3 * SS) < 232)
need = binary_dilation(need, iterations=3 * SS) & under
fw = gaussian_filter(need.astype(np.float32), 2 * SS) * under * lw
fwd = down(fw); ffd = down(fw * cfill) / np.maximum(fwd, 1e-3)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - fwd) + ffd * fwd
m_d = down(dash * lw)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - m_d) + 128 * m_d
out = reg
np.save(f"{HERE}/herd/line_y.npy", _ly)

g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-right.webp", quality=92, method=6)
Image.fromarray(g8).crop((1800, 500, 2600, 1400)).save(f"{HERE}/herd/z_right_noalpha.png")
Image.fromarray(g8).crop((1460, 580, 2590, 1530)).save(f"{HERE}/herd/z_rline.png")
Image.fromarray(g8).crop((1700, 900, 2450, 1450)).resize((1125, 825), Image.LANCZOS).save(f"{HERE}/herd/z_junc.png")
import json; json.dump([(a,b,int(c),d,e) for a,b,c,d,e in LOG], open(f"{HERE}/herd/qlog.json","w")); np.save(f"{HERE}/herd/qsrc.npy", srcpos); print("ok", len(B1))
