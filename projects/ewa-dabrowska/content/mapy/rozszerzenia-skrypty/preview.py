import numpy as np, sys
from PIL import Image
from outpaint import UP, DOWN, RIGHT, W0, H0
def alpha(W, H):
    up, down, right = round(H0*UP), round(H0*DOWN), round(W0*RIGHT)
    x = np.arange(W); y = np.arange(H)
    f = lambda t: np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, 0.5*(1+np.cos(np.pi*np.clip(t,0,1)))))
    ax = f((x - W0) / right)
    ay = f((up - y) / up) * f((y - (up + H0)) / down)
    return ay[:, None] * ax[None, :]
if __name__ == "__main__":
    bg = np.array([241, 239, 234], float)
    tiles = []
    for n in ["herd", "slon", "klos", "pelz"]:
        row = []
        for m in ["mirror", "copy"]:
            im = np.array(Image.open(f"out/{n}-{m}-small.png")).astype(float)
            a = alpha(im.shape[1], im.shape[0])[..., None]
            comp = im * a + bg * (1 - a)
            pad = np.tile(bg, (im.shape[0] + 40, im.shape[1] + 40, 1)); pad[20:-20, 20:-20] = comp
            row.append(pad)
        tiles.append(np.concatenate(row, 1))
    sheet = np.concatenate(tiles, 0).astype(np.uint8)
    Image.fromarray(sheet).resize((sheet.shape[1] // 2, sheet.shape[0] // 2), Image.LANCZOS).save("out/sheet2.png")
