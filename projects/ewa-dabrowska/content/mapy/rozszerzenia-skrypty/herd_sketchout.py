"""Herd: right part (photo-based, x > ~2000) drawn 'unfinished' - fewer strokes, lighter, more so further right and higher up
(farther away). Post-step on herd_photo_compose.py output: irregular patches where the strokes stop (paper shows), thin
strokes removed (grey closing), overall lift. Reads herd/pre_sketch.png (copy of the compose output, made on the first run).
-> out/location-herd-v3-map-extended-wide.{webp,png}"""
import os, shutil, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.ndimage import grey_closing
HERE = os.path.dirname(os.path.abspath(__file__))
src = f"{HERE}/herd/pre_sketch.png"
if not os.path.exists(src): shutil.copy(f"{HERE}/out/location-herd-v3-map-extended-wide.png", src)
im = np.array(Image.open(src)); g = im[..., 0].astype(np.float32); a8 = im[..., 3]
H, W = g.shape; PAPER = 246.0
x = np.arange(W, dtype=np.float32)[None, :]; y = np.arange(H, dtype=np.float32)[:, None]
tx = np.clip((x - 2000) / 700, 0, 1); tx = tx * tx * (3 - 2 * tx)
far = np.clip((1500 - y) / 800, 0, 1)
t = tx * (0.55 + 0.45 * far)
# 2nd, gentle zone further left in the far (upper) part, x 1250-2000, y < ~1250 (Piotr 2026-12-13: a bit fewer lines there)
tl = np.clip((x - 1250) / 750, 0, 1); tl = tl * tl * (3 - 2 * tl)
tL = 0.4 * tl * np.clip((1250 - y) / 250, 0, 1)
t = np.maximum(t, tL)
from scipy.ndimage import label, binary_dilation
# whole strokes drop out (random, more likely further right / higher): connected dark line pieces
dark = g < 205
lab, n = label(dark, structure=np.ones((3, 3), bool))
rng = np.random.default_rng(21); r = rng.random(n + 1); r[0] = 2
# probability from t at each component's mean position
cnt = np.bincount(lab.ravel()); tm = np.bincount(lab.ravel(), weights=t.ravel()) / np.maximum(cnt, 1)
drop = (r < tm * 0.8) & (cnt < 4000); drop[0] = False
dm = binary_dilation(drop[lab], iterations=1)
c5 = grey_closing(g, size=(5, 5))
light = np.maximum(c5, gaussian_filter(np.where(dark, np.nan_to_num(PAPER), g), 3))
gs = np.where(dm, np.maximum(g, np.minimum(light, PAPER)), g)
gs = gaussian_filter(gs, 0.5) * dm + gs * (1 - dm)
c3 = grey_closing(gs, size=(3, 3))
gs = gs + (c3 - gs) * np.clip(tL * 1.5, 0, 0.6)                    # thin hatching / fine lines thinned out (left zone)
gs = gs + (PAPER - gs) * 0.3 * t                                    # lighter overall, mid-grey fills fade most
gs = gs + (PAPER - gs) * 0.25 * t * ((gs > 195) & (gs < 238))
g8 = np.clip(gs, 0, 255).astype(np.uint8)
out = np.dstack([g8, g8, g8, a8])
Image.fromarray(out, "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-wide.webp", quality=92, method=6)
Image.fromarray(out, "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-wide.png")
comp = (g8[..., None] * (a8[..., None] / 255.0) + np.array([243, 242, 239]) * (1 - a8[..., None] / 255.0)).astype(np.uint8)
Image.fromarray(comp).crop((1800, 250, 3258, 1700)).resize((729, 725), Image.LANCZOS).save(f"{HERE}/herd/chk_sketch.png")
Image.fromarray(comp).resize((1629, 972), Image.LANCZOS).save(f"{HERE}/herd/w_full.png")
