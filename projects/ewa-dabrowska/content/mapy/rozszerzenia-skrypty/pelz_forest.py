"""Pełzacze: zalesione wzgórze rozrysowane jako pojedyncze korony drzew zamiast plam.
python pelz_forest.py <v6.png> <wyjście.png> <podgląd.png>
Jasne/ciemne partie biorą się z oryginału (ton lokalny), więc układ światła zostaje.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

src, dst, prev = sys.argv[1:4]
rng = np.random.default_rng(11)
im = np.asarray(Image.open(src).convert('RGBA')).astype(np.float32)
g = im[..., 0].copy()
A = im[..., 3]
H, W = g.shape
d = np.clip((246 - g) / 206, 0, 1)

top = np.array([(1060, 606), (1200, 562), (1330, 516), (1450, 479), (1540, 463), (1620, 467),
                (1720, 483), (1820, 506), (1920, 531), (2050, 561), (2200, 592), (2350, 640),
                (2500, 700), (2650, 740), (2780, 760)], float)
bot = np.array([(2780, 815), (2600, 808), (2400, 810), (2200, 808), (2000, 803), (1850, 790),
                (1700, 768), (1600, 745), (1520, 718), (1400, 702), (1250, 698), (1060, 695)], float)
poly = np.vstack([top, bot])
X0, Y0, X1, Y1 = 1000, 420, 2840, 860
SS = 2
w, h = (X1 - X0) * SS, (Y1 - Y0) * SS

# maska wzgórza (pełna rozdzielczość)
mimg = Image.new('L', (W, H), 0)
ImageDraw.Draw(mimg).polygon([tuple(p) for p in poly], fill=255)
mask = np.asarray(mimg) > 0

# ton z oryginału: 0 jasno .. 1 ciemno (percentyle wewnątrz wzgórza)
T = ndi.gaussian_filter(d, 10)
lo, hi = np.percentile(T[mask], [8, 92])
T = np.clip((T - lo) / (hi - lo), 0, 1)

ytop = np.interp(np.arange(W), top[:, 0], top[:, 1])
ybot = np.interp(np.arange(W), bot[::-1, 0], bot[::-1, 1])


def depth01(x, y):
    """0 = grzbiet (daleko), 1 = dół wzgórza (bliżej)"""
    xi = int(np.clip(x, 0, W - 1))
    return float(np.clip((y - ytop[xi]) / max(ybot[xi] - ytop[xi], 1), 0, 1))


# --- rozmieszczenie koron (Poisson dysk, promień rośnie ku dołowi) ---
crowns = []
cand = rng.uniform([X0, Y0], [X1, Y1], size=(60000, 2))
grid = {}
CS = 8


def ok(x, y, r):
    gx, gy = int(x // CS), int(y // CS)
    for i in range(gx - 4, gx + 5):
        for j in range(gy - 4, gy + 5):
            for (cx, cy, cr) in grid.get((i, j), ()):
                if (x - cx) ** 2 + ((y - cy) / 0.8) ** 2 < (0.62 * (r + cr)) ** 2:
                    return False
    return True


for x, y in cand:
    xi, yi = int(x), int(y)
    # korona może wystawać ponad grzbiet tylko trochę (sylwetka)
    if y < ytop[xi] + 4 or y > ybot[xi] - 3:
        continue
    if not mask[yi, xi]:
        continue
    dp = depth01(x, y)
    r = (8 + 10 * dp) * rng.uniform(0.7, 1.45)
    if rng.random() > np.clip((T[yi, xi] - 0.12) / 0.22, 0, 1):   # polanki zostają jasne
        continue
    if ok(x, y, r):
        crowns.append((x, y, r))
        grid.setdefault((int(x // CS), int(y // CS)), []).append((x, y, r))
crowns.sort(key=lambda c: c[1])          # od tyłu (góra) do przodu (dół)
print('korony', len(crowns))

# --- mapa id koron (malarz: przednie zasłaniają tylne) ---
idimg = Image.new('I', (w, h), 0)
dr = ImageDraw.Draw(idimg)
cx_a = np.zeros(len(crowns) + 1); cy_a = np.zeros(len(crowns) + 1); r_a = np.ones(len(crowns) + 1)
for i, (x, y, r) in enumerate(crowns, start=1):
    n = 44
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    k = rng.integers(4, 7)
    up = np.clip(-np.sin(th) + 0.3, 0, 1)          # guzowata tylko górna część
    rr = r * (1 + up * (0.11 * np.sin(k * th + rng.uniform(0, 6)) + 0.05 * np.sin((k + 4) * th + rng.uniform(0, 6))))
    px = (x - X0 + rr * np.cos(th)) * SS
    py = (y - Y0 + 0.82 * rr * np.sin(th)) * SS
    dr.polygon(list(zip(px, py)), fill=i)
    cx_a[i], cy_a[i], r_a[i] = (x - X0) * SS, (y - Y0) * SS, r * SS
ids = np.asarray(idimg).astype(np.int64)

YYs, XXs = np.mgrid[0:h, 0:w].astype(np.float32)
Tl = np.asarray(Image.fromarray((T[Y0:Y1, X0:X1] * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32) / 255
mk = np.asarray(Image.fromarray(mask[Y0:Y1, X0:X1].astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0


def lines(spacing, angle_deg, width):
    a = np.deg2rad(angle_deg)
    t = (XXs * np.cos(a) + YYs * np.sin(a)) / spacing
    f = np.abs(t - np.round(t))
    return np.clip(1 - f / width, 0, 1)


inside = ids > 0
dx = (XXs - cx_a[ids]) / r_a[ids]
dy = (YYs - cy_a[ids]) / r_a[ids]
# światło z lewej-góry: jasna czapa korony biała, cień (prawy-dół) gęsto szrafowany
s = 0.45 * dx + 0.95 * dy + 2.3 * (Tl - 0.30)
h1 = lines(4.6 * SS, -45, 0.30)
h2 = lines(4.6 * SS, 45, 0.26)
h3 = lines(3.4 * SS, -60, 0.32)
out = np.full((h, w), 242.0, np.float32)
c1 = inside & (s > -0.1)
out -= 150 * c1 * h1
c2 = inside & (s > 0.55)
out -= 110 * c2 * h2
c3 = inside & (s > 1.15)
out -= 45 * c3 + 60 * c3 * h3
# przerwy między koronami = głęboki cień; na polankach jasno z bladym szrafem
gap = (~inside) & mk
dark = np.clip((Tl - 0.05) / 0.4, 0, 1)
gv = 240 - 40 * lines(6.0 * SS, -45, 0.3) - dark * (150 * np.maximum(h3, h2) + 75)
out[gap] = gv[gap]
# drobne „ząbki” liści na oświetlonej czapie
leaf = Image.new('L', (w, h), 0)
ld = ImageDraw.Draw(leaf)
for i, (x, y, r) in enumerate(crowns, start=1):
    for _ in range(int(rng.integers(1, 4))):
        a = rng.uniform(np.pi * 1.0, np.pi * 1.9)
        rr = r * rng.uniform(0.2, 0.6)
        px = (x - X0 + rr * np.cos(a)) * SS
        py = (y - Y0 + 0.82 * rr * np.sin(a) + r * 0.15) * SS
        L = r * rng.uniform(0.18, 0.3) * SS
        ld.arc([px - L, py - L * 0.7, px + L, py + L * 0.7], 200, 340, fill=255, width=2)
lf = np.asarray(leaf).astype(np.float32) / 255
lf *= (ids == ndi.grey_dilation(ids, size=(5, 5)))
out -= 150 * lf * inside

# obrys tylko górnej (oświetlonej) krawędzi korony; dolna ginie w cieniu
nb = np.zeros_like(ids, bool)
for sy, sx in [(-1, 0), (-2, 0), (-3, 0), (0, 1), (0, -1), (0, 2), (0, -2), (-1, 1), (-1, -1), (-2, 2), (-2, -2)]:
    sh = np.roll(np.roll(ids, -sy, 0), -sx, 1)
    nb |= (ids > 0) & (sh != ids) & (sh < ids)
nb &= dy < 0.35
out[nb] = 36

# z powrotem do pełnej rozdzielczości
o = np.asarray(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).resize((X1 - X0, Y1 - Y0), Image.LANCZOS)).astype(np.float32)
# miękkie łączenie na brzegach wzgórza (grzbiet ostro, boki i dół miękko)
mm = ndi.gaussian_filter(mask.astype(np.float32), 2.5)[Y0:Y1, X0:X1]
ex = np.ones(X1 - X0)
ex[:120] = np.linspace(0, 1, 120); ex[-120:] = np.linspace(1, 0, 120)
mm *= ex[None, :]
g2 = g.copy()
g2[Y0:Y1, X0:X1] = g[Y0:Y1, X0:X1] * (1 - mm) + o * mm
# linia grzbietu wzgórza - cienka, ciemna, jak w rysunku
ln = Image.new('L', (W * 2, H * 2), 0)
xs = np.arange(1150, 2120, 4)
ys = np.interp(xs, top[:, 0], top[:, 1]) + 3
ImageDraw.Draw(ln).line(list(zip(xs * 2.0, ys * 2.0)), fill=255, width=4, joint='curve')
ln = np.asarray(ln.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
fade = np.clip(np.minimum(np.arange(W) - 1150, 2120 - np.arange(W)) / 150, 0, 1)
g2 = np.minimum(g2, 246 - 190 * ln * fade[None, :])

res = np.dstack([g2, g2, g2, A]).astype(np.uint8)
Image.fromarray(res).save(dst)
pv = Image.new('RGBA', (W, H), (243, 242, 239, 255)); pv.alpha_composite(Image.fromarray(res))
pv.convert('RGB').save(prev)
mi = np.asarray(Image.open(src).convert('L')).astype(float)[mask]
print('ok; srednia wzgorza v6 %.0f -> v7 %.0f' % (mi.mean(), g2[mask].mean()))
