import sys, os, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from outpaint import lama, SRC, OUT, UP, DOWN, RIGHT, W0, H0

GAP = 40      # healed seam width (working px)
CTX = 160     # context on each side of the seam for LaMa

def heal_cols(canvas, y0, y1, x0, x1):
    c0, c1 = max(0, x0 - CTX), min(canvas.shape[1], x1 + CTX)
    crop = canvas[y0:y1, c0:c1].copy(); m = np.zeros(crop.shape[:2], bool); m[:, x0 - c0:x1 - c0] = True
    canvas[y0:y1, c0:c1] = lama(crop, m)

def heal_rows(canvas, x0, x1, y0, y1):
    r0, r1 = max(0, y0 - CTX), min(canvas.shape[0], y1 + CTX)
    crop = canvas[r0:r1, x0:x1].copy(); m = np.zeros(crop.shape[:2], bool); m[y0 - r0:y1 - r0, :] = True
    canvas[r0:r1, x0:x1] = lama(crop, m)

def run(name, src_right_from=None):
    src = Image.open(f"{SRC}/{name}.jpg").convert("RGB")
    small = np.array(src.resize((W0, H0), Image.LANCZOS))
    up, down, right = round(H0 * UP), round(H0 * DOWN), round(W0 * RIGHT)
    W, H = W0 + right, H0 + up + down
    cv = np.zeros((H, W, 3), np.uint8)
    cv[up:up + H0, :W0] = small
    # RIGHT: copy a band of the original (right part) to the right, heal the seam
    n = right - GAP
    sx = W0 - n if src_right_from is None else src_right_from
    cv[up:up + H0, W0 + GAP:W] = small[:, sx:sx + n]
    heal_cols(cv, up, up + H0, W0, W0 + GAP)
    # DOWN: copy bottom band below, heal seam
    n = down - GAP; yb = up + H0
    cv[yb + GAP:H, :] = cv[yb - n:yb, :]
    heal_rows(cv, 0, W, yb, yb + GAP)
    # UP: sky = top rows of the image, replicated and softened
    top = cv[up:up + 6].mean(axis=0).astype(np.uint8)[None]          # 1 x W x 3
    top = np.array(Image.fromarray(top).filter(ImageFilter.GaussianBlur(radius=(12, 0))))
    cv[:up] = top
    Image.fromarray(cv).save(f"{OUT}/{name}-ext-small.png"); print(name, "done", flush=True)

if __name__ == "__main__":
    for n in sys.argv[1:]: run(n)
