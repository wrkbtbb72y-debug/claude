"""Alpha of the extended map images (2600 x 1944, original 2000 x 1296 at (0, 324)): the original stays 100 %, the added bands
fade out with a cosine. K = part of each band (top 324, bottom 324, right 600 px) over which the fade runs; the rest is 0.
K = 1.0 was the first version (fade to the outer edge); 2026-12-12: K = 0.6 (Piotr: too much of the added parts visible on the site).
Rewrites the alpha of the given webp files in place (idempotent: alpha comes from the geometry only)."""
import sys, numpy as np
from PIL import Image
W0, H0, UP, DOWN, RIGHT = 2000, 1296, 324, 324, 600
K = float(sys.argv[1]); files = sys.argv[2:]
f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5 * (1 + np.cos(np.pi * np.clip(t, 0, 1)))))
for p in files:
    im = np.array(Image.open(p).convert("RGBA"))
    H, W = im.shape[:2]
    x, y = np.arange(W), np.arange(H)
    ax = f((x - W0) / (RIGHT * K))
    ay = f((UP - y) / (UP * K)) * f((y - (UP + H0)) / (DOWN * K))
    im[..., 3] = np.round(255 * ay[:, None] * ax[None, :]).astype(np.uint8)
    Image.fromarray(im, "RGBA").save(p, quality=92, method=6)
    print(p)
