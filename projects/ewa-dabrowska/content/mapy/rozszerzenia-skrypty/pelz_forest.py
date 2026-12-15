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
    r = (5 + 6 * dp) * rng.uniform(0.75, 1.35)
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
# v8: plamy z oryginału zostają (to układ rysunku), ale wygładzone i z brzegiem falującym wokół koron,
# obrysowane jak liście na zboczu po lewej
noise = ndi.gaussian_filter(rng.standard_normal((h, w)).astype(np.float32), 3 * SS)
noise /= noise.std() + 1e-6
Ds = ndi.gaussian_filter(d, 2.2)[Y0:Y1, X0:X1]
Ds = np.asarray(Image.fromarray((np.clip(Ds, 0, 1) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255
B = np.zeros((h, w), np.float32)
for (x, y, r) in crowns:
    cx, cy, R = (x - X0) * SS, (y - Y0) * SS, r * SS
    x0, x1 = int(max(cx - R, 0)), int(min(cx + R + 1, w)); y0, y1 = int(max(cy - R, 0)), int(min(cy + R + 1, h))
    if x1 <= x0 or y1 <= y0:
        continue
    yy, xx = np.mgrid[y0:y1, x0:x1]
    v = 1 - ((xx - cx) ** 2 + ((yy - cy) / 0.82) ** 2) / R ** 2
    B[y0:y1, x0:x1] = np.maximum(B[y0:y1, x0:x1], v)
F = Ds + 0.30 * (B - 0.5) + 0.03 * noise


def sstep(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


m1 = F > 0.47            # szara plama (drzewa w półcieniu)
m2 = F > 0.72            # ciemny tusz
out = np.full((h, w), 240.0, np.float32)
out[m1] = 186 - 20 * lines(6.0 * SS, -45, 0.3)[m1] - 30 * np.clip((Ds[m1] - 0.3) / 0.3, 0, 1)
out[m2] = 96 + 12 * noise[m2]
out[~m1] -= 16 * lines(6.0 * SS, -45, 0.3)[~m1]


def outline(m, wbase, col):
    e = m & ~ndi.binary_erosion(m)
    dist = ndi.distance_transform_edt(~e)
    wid = (wbase + 0.6 * noise.clip(-1.5, 1.5)) * SS
    k = sstep(wid - dist, -0.7, 0.7)
    return k, col


k1, c1 = outline(m1, 1.5, 58)
out = out * (1 - k1) + c1 * k1
k2, c2 = outline(m2, 1.0, 45)
out = out * (1 - k2) + c2 * k2
out = ndi.gaussian_filter(out, 0.6 * SS)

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
