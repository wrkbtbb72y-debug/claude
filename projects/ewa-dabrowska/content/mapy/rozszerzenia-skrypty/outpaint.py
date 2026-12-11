import sys, numpy as np, torch
from PIL import Image

MODEL = "/tmp/claude-0/s/012032597836/scratchpad/lama-model/big-lama.pt"
SRC = "/tmp/claude-0/s/012032597836/scratchpad/ext/src"
OUT = "/tmp/claude-0/s/012032597836/scratchpad/ext/out"
torch.set_num_threads(4)
model = torch.jit.load(MODEL, map_location="cpu").eval()

UP, DOWN, RIGHT = 0.25, 0.25, 0.30   # of original H / W
W0, H0 = 1000, 648                    # working size of original

def lama(img, mask):
    """img HxWx3 uint8, mask HxW bool (True = fill). returns uint8."""
    h, w = mask.shape
    ph, pw = (8 - h % 8) % 8, (8 - w % 8) % 8
    im = np.pad(img, ((0, ph), (0, pw), (0, 0)), mode="edge")
    mk = np.pad(mask.astype(np.float32), ((0, ph), (0, pw)), mode="edge")
    t = torch.from_numpy(im).permute(2, 0, 1)[None].float() / 255
    m = torch.from_numpy(mk)[None, None]
    with torch.no_grad():
        o = model(t, m)
    o = (o[0].permute(1, 2, 0).numpy() * 255).clip(0, 255).astype(np.uint8)[:h, :w]
    res = img.copy(); res[mask] = o[mask]
    return res

def outpaint(name):
    src = Image.open(f"{SRC}/{name}.jpg").convert("RGB")
    small = np.array(src.resize((W0, H0), Image.LANCZOS))
    up, down, right = round(H0 * UP), round(H0 * DOWN), round(W0 * RIGHT)
    W, H = W0 + right, H0 + up + down
    canvas = np.zeros((H, W, 3), np.uint8)
    known = np.zeros((H, W), bool)
    canvas[up:up + H0, :W0] = small; known[up:up + H0, :W0] = True
    # grow in small steps so LaMa always has nearby context
    steps = 4
    for s in range(1, steps + 1):
        x1 = W0 + round(right * s / steps)
        y0 = up - round(up * s / steps)
        y1 = up + H0 + round(down * s / steps)
        region = np.zeros((H, W), bool); region[y0:y1, :x1] = True
        fill = region & ~known
        # context crop = current region
        crop = canvas[y0:y1, :x1]; cm = fill[y0:y1, :x1]
        # edge-replicate init for nicer input
        out = lama(crop, cm)
        canvas[y0:y1, :x1] = out; known[y0:y1, :x1] = True
        print(name, "step", s, flush=True)
    Image.fromarray(canvas).save(f"{OUT}/{name}-ext-small.png")

if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:]:
        outpaint(n)
