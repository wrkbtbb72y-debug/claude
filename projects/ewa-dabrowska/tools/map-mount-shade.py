# Miejscowe cienie na ciemnym paśmie gór (Pełzacze). Użycie: python3 -I map-mount-shade.py masks/pelzacze-final-piotr.jpg out.jpg 0.40
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
M = __import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'content', 'mapy', 'masks') + '/'
AMT = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
img = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
base = np.asarray(Image.open(M + 'pelzacze-base-3d-piotr.jpg').convert('RGB')).astype(np.float32).mean(2)
mount = np.asarray(Image.open(M + 'pelzacze-mount.png')) > 127
bare = np.asarray(Image.open(M + 'pelzacze-bare.png')) > 127
h, w = mount.shape
# cień ze zdjęcia: miejsca ciemniejsze od otoczenia (doliny, cieniste stoki, gęstwiny)
dl = ndi.gaussian_filter(base, 7) - ndi.gaussian_filter(base, 40)
rng = np.random.default_rng(21)
nz = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 14); nz /= nz.std()
nz2 = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 6); nz2 /= nz2.std()
v = -dl / 6 + 0.55 * nz + 0.30 * nz2                                  # plamy: zdjęcie + nieregularność
patch = np.clip((v - 0.55) / 0.6, 0, 1)
zone = ndi.binary_erosion(mount & ~ndi.binary_dilation(bare, iterations=6), iterations=4)
zone = ndi.gaussian_filter(zone.astype(np.float32), 3)
patch = ndi.gaussian_filter(patch, 1.2) * zone
# w plamie ciemnieje głównie to, co już jest kreską/cieniem (faktura koron zostaje)
L = img.mean(2)
tex = np.clip((235 - L) / 120, 0.35, 1)
k = 1 - AMT * patch * tex
out = img * k[..., None]
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(sys.argv[2], quality=95)
