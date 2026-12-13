"""Kłos, right extension, background bands (canvas y ~384-715 = original rows 60-391, x >= 1994): the first version tiled
one 300 px slice of the original (cols 1690-1989), so the rows of tree clumps repeated every ~130 px. Here: vertical strips
of random width (70-150 px) from random places in cols 1600-1990 (same rows, small vertical shift, no reuse of a source
column near the previous ones), joined by min-error seams; top and bottom joined to the existing image by horizontal seams.
Post-step on out/location-klos-v3-map-extended.webp (written by klos_ext.py) -> out/location-klos-v3-map-extended-b2.webp.
Canvas 2600 x 1944, original at (0, 324)."""
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

HERE = os.path.dirname(os.path.abspath(__file__))
U, XS = 324, 1994
rng = np.random.default_rng(12)
orig = np.array(Image.open(f"{HERE}/klos/orig2000.png").convert("L")).astype(np.float32)
prev = np.array(Image.open(f"{HERE}/out/location-klos-v3-map-extended.webp").convert("RGBA"))
cv = prev[..., 0].astype(np.float32)
H, W = cv.shape

def seam_cut(A, B, axis=1):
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

def shifted(T, sft, keep=48, ramp=20):
    h = T.shape[0]; yy = np.arange(h, dtype=np.float32)
    off = sft * np.clip((yy - keep) / ramp, 0, 1)
    src = np.clip(yy - off, 0, h - 1)
    i0 = np.floor(src).astype(int); f = (src - i0)[:, None]; i1 = np.minimum(i0 + 1, h - 1)
    return T[i0] * (1 - f) + T[i1] * f

R0, R1, OV, OVH = 60, 391, 36, 22                      # original rows; seam overlaps
src = orig[R0 - OVH:R1 + OVH]                           # with room for the horizontal seams
LO, HI = 1600, 1990
strip = np.zeros((src.shape[0], W - XS + OV), np.float32)
strip[:, :OV] = cv[U + R0 - OVH:U + R1 + OVH, XS - OV:XS]
pos, used, SEAMS = 0, [], []
while pos + OV < strip.shape[1]:
    tw = int(rng.integers(70, 151))
    A = strip[:, pos:pos + OV]
    cands = []
    for c0 in range(LO, HI - tw - OV, 4):
        for sft in range(-8, 9, 2):
            Bs = shifted(src[:, c0:c0 + OV], sft)
            c = ((A[OVH:-OVH] - Bs[OVH:-OVH]) ** 2).mean()
            c += sum(400.0 for u in used[-4:] if abs(u - c0) < 70)
            cands.append((c, c0, sft))
    cands.sort()
    c, c0, sft = cands[int(rng.integers(0, 6))]
    used.append(c0)
    T = shifted(src[:, c0:c0 + tw + OV], sft)
    n = min(T.shape[1], strip.shape[1] - pos)
    take = seam_cut(A, T[:, :OV])
    SEAMS.append(XS - OV + pos + int(np.argmax(take.mean(0) > 0.5)))
    strip[:, pos:pos + OV] = np.where(take, T[:, :OV], A)
    strip[:, pos + OV:pos + n] = T[:, OV:n]
    print("tile at", XS - OV + pos, "w", tw, "src", c0, "shift", sft, "cost", round(c, 1))
    pos += n - OV

out = cv.copy()
y0 = U + R0 - OVH
reg = out[y0:y0 + strip.shape[0], XS - OV:]
top = seam_cut(reg[:OVH], strip[:OVH], axis=0)          # True = take strip (below the seam)
bot = ~seam_cut(strip[-OVH:], reg[-OVH:], axis=0)       # True = keep strip (above the seam)
take = np.ones(strip.shape, bool); take[:OVH] = top; take[-OVH:] = bot
take[:, :OV] = take[:, :OV] & (np.arange(OV)[None, :] >= 0)
reg[:] = np.where(take, strip, reg)
import sys; sys.path.insert(0, HERE)
from outpaint import lama
# thin out the clump rows (field rows y 600-715): about 40 % of the clumps right of x 2080 go, more of them further right
from scipy.ndimage import label, binary_dilation as bdil, find_objects
cy0, cy1, cx0 = 596, 718, 2080
dk = gaussian_filter(out[cy0:cy1, cx0:], 1.5) < 175
lab, n = label(bdil(dk, iterations=3))
kill = np.zeros_like(dk)
for i, sl in enumerate(find_objects(lab)):
    m = lab[sl] == i + 1
    if m.sum() < 40: continue
    xc = cx0 + (sl[1].start + sl[1].stop) / 2
    if rng.random() < 0.3 + 0.55 * (xc - cx0) / (W - cx0):
        kill[sl] |= m
kill = bdil(kill, iterations=3)
# fill: the field from the same rows a little to the side (keeps the field hatch), first offset that is not a clump
blk = out[cy0:cy1, cx0:].copy(); hw = blk.shape[1]
bad = bdil(dk, iterations=4)
todo = kill.copy(); fillv = blk.copy()
for dxo in (45, -45, 90, -90, 135, -135, 180, -180):
    xs_ = np.clip(np.arange(hw) + dxo, 0, hw - 1)
    ok_ = todo & ~bad[:, xs_]
    fillv[ok_] = blk[:, xs_][ok_]; todo &= ~ok_
fillv[todo] = np.median(blk[~bad])
fk = gaussian_filter(kill.astype(np.float32), 1.0)
out[cy0:cy1, cx0:] = blk * (1 - fk) + fillv * fk
# gradual simplification to the right (2026-12-12, Piotr: further right fewer trees and less detail): thin dark strokes go first
# (grey closing 3 -> 5 px), the rest is lifted towards the paper tone; background bands and the forest belt (y < ~1000)
from scipy.ndimage import grey_closing
NOSIMP = bool(os.environ.get("NOSIMP"))         # klos_photo_compose.py: base without the simplification
FX0, FX1 = 1850, 2600
t = np.clip((np.arange(W) - FX0) / (FX1 - FX0), 0, 1)
t = (t * t * (3 - 2 * t))[None, :] * np.clip((1060 - np.arange(H)) / 110, 0, 1)[:, None]
c3 = grey_closing(out, size=(3, 3)); c5 = grey_closing(out, size=(5, 5))
simp = np.where(t < 0.5, out + (c3 - out) * (t / 0.5), c3 + (c5 - c3) * ((t - 0.5) / 0.5))
simp = simp + (gaussian_filter(simp, 0.6) - simp) * np.clip(t * 3, 0, 1)
if not NOSIMP: out = simp + (250 - simp) * (0.6 * t) * np.clip((250 - simp) / 250, 0, 1) ** 0.6
# heal the vertical seams with narrow LaMa strips (field lines and clump rows join up)
by0, by1, bx0 = U + R0 + 20, U + R1, 1900
rgb = np.repeat(np.clip(out, 0, 255).astype(np.uint8)[..., None], 3, 2)
crop = rgb[by0:by1, bx0:].copy(); mk = np.zeros(crop.shape[:2], bool)
for sx in SEAMS:
    mk[:, max(sx - 9 - bx0, 0):sx + 9 - bx0] = True
out[by0:by1, bx0:] = lama(crop, mk)[..., 0]
if NOSIMP: np.save(f"{HERE}/klos/pre_light.npy", out); raise SystemExit
g8 = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(np.dstack([g8, g8, g8, prev[..., 3]]), "RGBA").save(f"{HERE}/out/location-klos-v3-map-extended-b2.webp", quality=92, method=6)
Image.fromarray(g8).crop((1300, 300, 2600, 1000)).save(f"{HERE}/klos/z_rep2.png")
print("ok")
