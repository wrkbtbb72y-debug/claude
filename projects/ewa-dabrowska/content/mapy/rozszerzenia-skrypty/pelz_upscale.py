"""Powiększenie rysunku Pełzaczy (Real-ESRGAN, kafelki na CPU).
python pelz_upscale.py <wejście.jpg> <model.pth> <wyjście.png>
"""
import sys
import numpy as np
import torch
from PIL import Image
from spandrel import ModelLoader

src, mpath, dst = sys.argv[1:4]
torch.set_num_threads(4)
model = ModelLoader().load_from_file(mpath).eval()
S = model.scale
img = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
H, W = img.shape[:2]
T, P = 192, 16
out = np.zeros((H * S, W * S, 3), np.float32)
x_t = torch.from_numpy(img).permute(2, 0, 1)[None]
with torch.inference_mode():
    for y0 in range(0, H, T):
        for x0 in range(0, W, T):
            y1, x1 = min(y0 + T, H), min(x0 + T, W)
            ya, xa = max(y0 - P, 0), max(x0 - P, 0)
            yb, xb = min(y1 + P, H), min(x1 + P, W)
            r = model(x_t[:, :, ya:yb, xa:xb])[0].permute(1, 2, 0).clamp(0, 1).numpy()
            out[y0 * S:y1 * S, x0 * S:x1 * S] = r[(y0 - ya) * S:(y1 - ya) * S, (x0 - xa) * S:(x1 - xa) * S]
        print(y0, flush=True)
Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(dst)
print('ok', out.shape)
