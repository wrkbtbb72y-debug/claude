# Herd: extra simplification + lightening of the top-right corner (2026-12-12, user: "w prawym górnym rogu za dużo detali i za ciemno")
# post-step on out/location-herd-v3-map-extended.webp (herd_road.py) -> out/location-herd-v3-map-extended-c2.webp
import numpy as np
from PIL import Image
from scipy.ndimage import grey_closing, gaussian_filter
HERE = "/tmp/claude-0/s/012032597836/scratchpad/ext"
im = np.array(Image.open(f"{HERE}/out/location-herd-v3-map-extended.webp").convert("RGBA"))
g = im[..., 0].astype(np.float32)
H, W = g.shape
X0, X1 = 1700, 2300            # horizontal ramp: original edge region -> fully simplified
YA, YB = 820, 1010             # vertical: full effect above YA, none below YB (village above the crown line)
u = np.clip((np.arange(W) - X0) / (X1 - X0), 0, 1); u = u * u * (3 - 2 * u)
v = np.clip((YB - np.arange(H)) / (YB - YA), 0, 1); v = v * v * (3 - 2 * v)
w = u[None, :] * v[:, None]
disk = lambda r: (lambda y, x: x * x + y * y <= r * r)(*np.mgrid[-r:r + 1, -r:r + 1])
c5 = grey_closing(g, footprint=disk(2)); c9 = grey_closing(g, footprint=disk(4))   # round footprints: no square blocks
s = np.where(w < 0.5, g + (c5 - g) * (w / 0.5), c5 + (c9 - c5) * ((w - 0.5) / 0.5))
s = s + (gaussian_filter(s, 2.2) - s) * w
s = s + (250 - s) * (0.72 * w) * np.clip((250 - s) / 250, 0, 1) ** 0.5   # lift remaining dark areas
out = im.copy(); s8 = np.clip(s, 0, 255).astype(np.uint8)
for c in range(3): out[..., c] = s8
Image.fromarray(out, "RGBA").save(f"{HERE}/out/location-herd-v3-map-extended-c2.webp", quality=92, method=6)
bg = Image.new("RGBA", (W, H), (243, 242, 239, 255))
for name, a in (("z_tr_before", im), ("z_tr_after", out)):
    b = bg.copy(); b.alpha_composite(Image.fromarray(a, "RGBA")); b.crop((1300, 300, 2600, 1300)).save(f"{HERE}/herd/{name}.png")
