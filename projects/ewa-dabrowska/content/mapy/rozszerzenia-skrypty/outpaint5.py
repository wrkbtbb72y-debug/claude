import sys, os, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import outpaint3 as o3
from outpaint import SRC, OUT, UP, DOWN, RIGHT, W0, H0

def run(name, mode):
    small = np.array(Image.open(f"{SRC}/{name}.jpg").convert("RGB").resize((W0, H0), Image.LANCZOS))
    up, down, right = round(H0 * UP), round(H0 * DOWN), round(W0 * RIGHT)
    W, H = W0 + right, H0 + up + down
    cv = np.zeros((H, W, 3), np.uint8); cv[up:up + H0, :W0] = small
    if mode == "mirror":
        cv[up:up + H0, W0:W] = small[:, W0 - right:W0][:, ::-1]
    else:  # copy adjacent band + heal
        g = o3.GAP; n = right - g
        cv[up:up + H0, W0 + g:W] = small[:, W0 - n:W0]
        o3.heal_cols(cv, up, up + H0, W0, W0 + g)
    g = o3.GAP; n = down - g; yb = up + H0
    cv[yb + g:H, :] = cv[yb - n:yb, :]
    o3.heal_rows(cv, 0, W, yb, yb + g)
    top = cv[up:up + 6].mean(axis=0).astype(np.uint8)[None]
    cv[:up] = np.array(Image.fromarray(top).filter(ImageFilter.GaussianBlur(radius=(12, 0))))
    Image.fromarray(cv).save(f"{OUT}/{name}-{mode}-small.png")

if __name__ == "__main__":
    o3.GAP = 48
    for n in ["herd", "slon", "klos", "pelz"]:
        for m in ["mirror", "copy"]:
            run(n, m); print(n, m, flush=True)
