"""Wektoryzacja ryciny mapy do SVG + ostry raster @2x (2026-12-10, Pełzacze).

Użycie:
  pip install vtracer opencv-python-headless pillow numpy
  python3 tools/map-vectorize.py content/mapy/location-pelzacze-v2-map-mono-no-fade.jpg \
      content/mapy/location-pelzacze-v3-map-vector.svg [poziomy=10]
Raster @2x: otwórz SVG w Chromium (Playwright) w 4000 × 2592 i zapisz JPG q88
(tak powstał location-pelzacze-v3-map-vector@2x.jpg).

Kroki: powiększenie 2× (Lanczos) + wyostrzenie -> k-means na N poziomów szarości
-> mediana 3 px (usuwa pojedyncze piksele) -> vtracer (stacked, spline, speckle 5,
precyzja 0) -> viewBox 4000 × 2592, rozmiar wyświetlania 2000 × 1296.
"""
import re, sys
import cv2, numpy as np, vtracer
from PIL import Image, ImageFilter

src, dst = sys.argv[1], sys.argv[2]
k = int(sys.argv[3]) if len(sys.argv) > 3 else 10
im = Image.open(src).convert("L")
W, H = im.size
up = im.resize((W * 2, H * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3, percent=120, threshold=1))
a = np.asarray(up).astype(float)
s = a[::7, ::7].ravel()
c = np.percentile(s, np.linspace(1, 99, k))
for _ in range(25):
    lab = np.abs(s[:, None] - c[None]).argmin(1)
    c = np.array([s[lab == i].mean() if (lab == i).any() else c[i] for i in range(k)])
c = np.sort(c)
q = cv2.medianBlur(c[np.abs(a[..., None] - c[None, None]).argmin(2)].astype(np.uint8), 3)
ok, buf = cv2.imencode(".png", cv2.cvtColor(q, cv2.COLOR_GRAY2BGR))
cfg = vtracer.Config(hierarchical="stacked", mode="spline", filter_speckle=5, color_precision=8,
                     layer_difference=4, corner_threshold=60, length_threshold=4.0, path_precision=0)
svg = cfg.convert_bytes(buf.tobytes())
svg = re.sub(r"<svg [^>]*>", f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W*2} {H*2}">', svg, count=1)
svg = re.sub(r"<!--.*?-->\n?", "", svg).replace('"/>\n', '"/>')
open(dst, "w").write(svg)
print("poziomy:", c.round().tolist(), "->", dst)
