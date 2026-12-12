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

# ---- quilt the village over the whole rectangle (composited below the crown edge later)
X0, X1, Y0, Y1 = 1975, W, 670, 1300
out = cv.copy()
known = np.ones((H, W), bool); known[Y0:Y1, X0:X1] = False
known[Y0:Y1, X0:X0 + OV] = True
used = []; LOG = []
STEP = P - OV
for py in range(Y0 - OV, Y1 - OV, STEP):
    for px in range(X0, X1 - OV, STEP):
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
        take = np.ones((h_, w_), bool)
        if K[:, :OV].all(): take[:, :OV] &= seam_cut(T[:, :OV], B[:, :OV])
        if K[:OV, :].all(): take[:OV, :] &= seam_cut(T[:OV, :], B[:OV, :], axis=0)
        take |= ~K
        out[py:py + h_, px:px + w_] = np.where(take, B, T)
        known[py:py + h_, px:px + w_] = True

# ---- crown edge: crowns (old content) below a lumpy line that drops to the right, village above
SS = 2
ry0, ry1, rx0 = 840, 1320, 1930
yy, xx = np.mgrid[ry0 * SS:ry1 * SS, rx0 * SS:W * SS].astype(np.float32) / SS
ybf = lambda x: np.interp(x, [1990, 2060, 2180, 2330, 2600], [905, 990, 1110, 1170, 1200])
crowns = yy > ybf(xx) + 40
cx = 1985.0
while cx < W + 40:
    r = rng.uniform(30, 58); k = rng.uniform(0.15, 0.55)
    crowns |= (xx - cx) ** 2 + (yy - (ybf(cx) + r * k)) ** 2 < r * r
    cx += r * rng.uniform(0.9, 1.4)
crowns |= xx < 1995
edge = crowns & ~binary_erosion(crowns, iterations=int(1.8 * SS), border_value=1)
dash = edge & ((np.floor((xx * 0.8 + yy * 0.6) / 4.5) % 3) != 0)
down = lambda a: np.array(Image.fromarray(a.astype(np.float32)).resize((W - rx0, ry1 - ry0), Image.BOX))
m_v = 1 - down(crowns)                                         # village weight
m_d = down(dash & (xx > 1997))
reg = cv.copy()
reg[:ry0, rx0:] = out[:ry0, rx0:]
reg[ry0:ry1, rx0:] = out[ry0:ry1, rx0:] * m_v + cv[ry0:ry1, rx0:] * (1 - m_v)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - m_d) + 126 * m_d
# crowns just under the new edge: clean light fill where the old content was village / road (the copy had village higher up)
under = crowns & ~binary_erosion(crowns, iterations=int(14 * SS), border_value=1) & ~edge & (xx > 1997)
old = cv[ry0:ry1, rx0:]
oldd = np.array(Image.fromarray(old).resize(((W - rx0) * SS, (ry1 - ry0) * SS), Image.BILINEAR))
fix = down(under & (oldd < 215))
fill = gaussian_filter(reg[ry0:ry1, rx0:], 0)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - fix) + 245 * fix
# left transition (x ~1965-2150): the old copy had a blurred seam and a piece of the copied road under the crowns ->
# one crown in front, drawn over the seam (lumpy outline in the drawing's dashed style, soft shading)
blob = np.zeros_like(crowns)
for (bx, by, br) in [(2034, 992, 74), (2094, 1056, 56), (1998, 1062, 50)]:
    blob |= (xx - bx) ** 2 + (yy - by) ** 2 < br * br
bedge = blob & ~binary_erosion(blob, iterations=int(1.8 * SS), border_value=1)
bdash = bedge & ((np.floor((xx * 0.8 + yy * 0.6) / 4.5) % 3) != 0)
bw = blob.astype(np.float32)
bfill = 249 - 18 * np.clip(((2050 - xx) * 0.6 + (yy - 940)) / 200, 0, 1) ** 1.5
ray = np.clip(1 - np.abs((yy - 1000) + 0.6 * (xx - 2000) - 40) / 48, 0, 1) ** 0.5     # light-ray band with vertical hatch, like the crowns nearby
bfill = bfill - 16 * ray * ((np.floor(xx * 1.0) % 4.2) < 1.4)
bwd = down(bw); bfd = down(bw * bfill) / np.maximum(bwd, 1e-3)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - bwd) + bfd * bwd
m_d2 = down(bdash)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - m_d2) + 134 * m_d2
m_d3 = down(dash & (xx > 1997) & ~blob)
reg[ry0:ry1, rx0:] = reg[ry0:ry1, rx0:] * (1 - m_d3) + 126 * m_d3
out = reg

g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-right.webp", quality=92, method=6)
Image.fromarray(g8).crop((1800, 500, 2600, 1400)).save(f"{HERE}/herd/z_right_noalpha.png")
Image.fromarray(g8).crop((1880, 800, 2200, 1120)).resize((800, 800), Image.LANCZOS).save(f"{HERE}/herd/z_rleft.png")
import json; json.dump([(a,b,int(c),d,e) for a,b,c,d,e in LOG], open(f"{HERE}/herd/qlog.json","w")); np.save(f"{HERE}/herd/qsrc.npy", srcpos); print("ok", len(B1))
