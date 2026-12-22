import sys, os, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from outpaint import SRC, OUT, UP, DOWN, RIGHT, W0, H0
from preview import alpha
GAP = 48; S = 2
CHOICE = {"herd": "copy", "slon": "mirror", "klos": "copy", "pelz": "mirror"}
for name, mode in CHOICE.items():
    small = np.array(Image.open(f"{OUT}/{name}-{mode}-small.png").convert("RGB"))
    Hs, Ws = small.shape[:2]
    up, down, right = round(H0*UP), round(H0*DOWN), round(W0*RIGHT)
    big = np.array(Image.fromarray(small).resize((Ws*S, Hs*S), Image.LANCZOS))
    orig = np.array(Image.open(f"{SRC}/{name}.jpg").convert("RGB").resize((W0*S, H0*S), Image.LANCZOS))
    U, OW, OH, R, D, G = up*S, W0*S, H0*S, right*S, down*S, GAP*S
    big[U:U+OH, :OW] = orig
    # right band at full res
    if mode == "mirror":
        skip = {"slon": 1, "pelz": 7}[name]   # measured: dark last column / soft 6-7 px edge
        print(name, "flat/odd edge cols:", skip)
        axis = OW - skip
        big[U:U+OH, axis:OW+R] = orig[:, axis-(OW+R-axis):axis][:, ::-1]
    else:
        n = R - G
        big[U:U+OH, OW+G:OW+R] = orig[:, OW-n:OW]      # heal band [OW, OW+G] stays from LaMa (upscaled)
    # bottom band at full res (copy of rows above), heal band stays from LaMa
    yb = U + OH; n = D - G
    big[yb+G:yb+D, :] = big[yb-n:yb, :]
    a_small = alpha(Ws, Hs)
    a = np.array(Image.fromarray((a_small*255).astype(np.uint8)).resize((Ws*S, Hs*S), Image.BILINEAR))
    a[U:U+OH, :OW] = 255
    out = Image.fromarray(np.dstack([big, a]), "RGBA")
    p = f"{OUT}/location-{name}-v3-map-extended.webp"; out.save(p, quality=92, method=6)
    print(name, out.size, os.path.getsize(p)//1024, "KB")
