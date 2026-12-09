# Cienie na ciemnym paśmie gór (Pełzacze) wg rzeźby terenu ze zdjęcia: ciemniej w żlebach i pod grzbietami,
# grzbiety lekko jaśniejsze. Użycie: python3 -I map-mount-shade.py masks/pelzacze-final-piotr.jpg out.jpg [AMT] [LIFT]
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'mapy', 'masks') + '/'
AMT = float(sys.argv[3]) if len(sys.argv) > 3 else 0.42
LIFT = float(sys.argv[4]) if len(sys.argv) > 4 else 0.12
img = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
base = np.asarray(Image.open(M + 'pelzacze-base-3d-piotr.jpg').convert('RGB')).astype(np.float32).mean(2)
mount = np.asarray(Image.open(M + 'pelzacze-mount.png')) > 127
bare = np.asarray(Image.open(M + 'pelzacze-bare.png')) > 127
m = ndi.binary_dilation(mount, iterations=3).astype(np.float32)
def ng(x, s):  # rozmycie tylko w obrębie pasma (niebo nie wpływa)
    return ndi.gaussian_filter(x * m, s) / np.maximum(ndi.gaussian_filter(m, s), 1e-3)
# duże formy terenu: jasność ze zdjęcia w skali stoków (20 px) minus tło (110 px)
dl = 0.7 * (ng(base, 20) - ng(base, 110)) + 0.3 * (ng(base, (8, 24)) - ng(base, 90))
dl /= dl[mount].std()
rng = np.random.default_rng(5)
edge = ndi.gaussian_filter(rng.normal(0, 1, dl.shape), 3); edge /= edge.std()
v = -dl + 0.12 * edge                           # lekko postrzępiony brzeg cienia
t = np.clip((v - 0.25) / 1.0, 0, 1); shade = t * t * (3 - 2 * t)
t = np.clip((-v - 0.6) / 1.0, 0, 1); light = t * t * (3 - 2 * t)
zone = ndi.binary_erosion(mount & ~ndi.binary_dilation(bare, iterations=6), iterations=4)
zone = ndi.gaussian_filter(zone.astype(np.float32), 4)
shade *= zone; light *= zone
L = img.mean(2)
tex = np.clip((235 - L) / 120, 0.35, 1)          # ciemnieje głównie kreska, faktura koron zostaje
out = img * (1 - AMT * shade * tex)[..., None]
out = out + (255 - out) * (LIFT * light * tex)[..., None]
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(sys.argv[2], quality=95)
