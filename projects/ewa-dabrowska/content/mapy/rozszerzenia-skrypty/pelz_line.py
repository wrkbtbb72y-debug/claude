"""Pełzacze - wersja liniowa (styl prostych stworów ze strony /projects).
Wejście: out/location-pelz-v3-map-extended-wide.png (3720x1944 RGBA).
Wyjście: out/pelz-line.png (RGBA: czarna kreska, przezroczyste tło) + podgląd.
"""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from scipy.signal import savgol_filter
from skimage import measure, morphology

rng = np.random.default_rng(7)
SRC = 'out/location-pelz-v3-map-extended-wide.png'
im = np.array(Image.open(SRC)).astype(np.float32)
H, W = im.shape[:2]
A = im[..., 3] / 255
G = im[..., :3].mean(2) * A + 255 * (1 - A)

# analiza w połowie rozdzielczości
h, w = H // 2, W // 2
g = np.array(Image.fromarray(G.astype(np.uint8)).resize((w, h), Image.LANCZOS)).astype(np.float32)
a = np.array(Image.fromarray((A * 255).astype(np.uint8)).resize((w, h))).astype(np.float32) / 255

# --- grzbiet ---
gs = ndi.gaussian_filter(g, 3)
ridge = np.full(w, np.nan)
for x in range(w):
    col = np.where(gs[150:, x] < 228)[0]
    if len(col):
        ridge[x] = col[0] + 150
ridge = ndi.median_filter(np.nan_to_num(ridge, nan=np.nanmedian(ridge)), 15)
ridge = savgol_filter(ridge, 41, 2)
XE = 1590
sl = np.polyfit(np.arange(XE - 150, XE), ridge[XE - 150:XE], 1)[0]
ridge[XE:] = ridge[XE - 1] + sl * np.arange(1, w - XE + 1)
ridge = savgol_filter(ridge, 61, 2)
# grzbiet wewnętrznego wzgórza (ręcznie z mapy, półrozdz.)
crest_pts = np.array([[540, 440], [600, 400], [650, 380], [700, 369], [760, 368], [820, 378],
                      [880, 394], [950, 409], [1050, 429], [1150, 445], [1230, 456]], float)
cx_ = np.arange(540, 1231)
crest = np.full(w, np.nan)
crest[cx_] = np.interp(cx_, crest_pts[:, 0], crest_pts[:, 1])
crest[cx_] = ndi.gaussian_filter1d(crest[cx_], 6)

# --- las / kępy ---
m = ndi.uniform_filter(g, 7)
sd = np.sqrt(np.maximum(ndi.uniform_filter(g * g, 7) - m * m, 0))
forest = (sd > 9) & (m < 232)
forest = morphology.binary_closing(forest, morphology.disk(4))
forest = morphology.binary_opening(forest, morphology.disk(2))
forest = morphology.remove_small_objects(forest, 120)
forest = ndi.binary_fill_holes(forest)
forest = morphology.remove_small_holes(forest, 600)
YY, XX = np.mgrid[0:h, 0:w]
below = YY >= ridge[None, :] - 2
forest &= below
# wszystko pod grzbietem do linii łąki w górach traktujemy jako las
fsm = ndi.gaussian_filter(forest.astype(np.float32), 2.0)

# --- rysowanie (2x nadpróbkowanie względem pełnej rozdzielczości) ---
SS = 2
K = SS * 2            # z półrozdzielczości do płótna
canvas = Image.new('L', (W * SS, H * SS), 0)
dr = ImageDraw.Draw(canvas)
LW = 4 * SS           # podstawowa grubość kreski (px pełnej rozdz.)


def line(pts, width=LW):
    pts = [(float(x) * K, float(y) * K) for x, y in pts]
    if len(pts) > 1:
        dr.line(pts, fill=255, width=int(width), joint='curve')
        r = width / 2
        for p in (pts[0], pts[-1]):
            dr.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=255)


def taper_line(xs_, ys_, width, tl=40):
    n = len(xs_)
    for i in range(0, n - 2, 2):
        f = min(1.0, (i + 1) / tl, (n - i) / tl)
        line([(xs_[i], ys_[i]), (xs_[i + 2], ys_[i + 2])], max(SS, width * (0.35 + 0.65 * f)))


def depth(y):
    """0 = blisko (dół), 1 = daleko (grzbiet)"""
    return float(np.clip((900 - y) / 520, 0, 1))


def rightfade(x):
    """kreski rzadsze ku prawej (niedorysowane)"""
    return float(np.clip((x - 1350) / 450, 0, 1))


# 1) grzbiet - jedna pewna linia
xs = np.arange(0, w)
line(list(zip(xs[::2], ridge[::2])), LW * 1.25)

# 2) kontury lasu i kęp jako ząbki (jak grzywa stwora)
cont = measure.find_contours(fsm, 0.5)


def scallop(c, step, bulge):
    # c: (N,2) y,x ; przepróbkowanie po długości
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    if d[-1] < step * 2:
        return
    n = int(d[-1] / step)
    t = np.linspace(0, d[-1], n + 1)
    py = np.interp(t, d, c[:, 0]); px = np.interp(t, d, c[:, 1])
    for i in range(n):
        x0, y0, x1, y1 = px[i], py[i], px[i + 1], py[i + 1]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        L = np.hypot(dx, dy) + 1e-6
        nx, ny = -dy / L, dx / L
        sx, sy = int(np.clip(mx + nx * 3, 0, w - 1)), int(np.clip(my + ny * 3, 0, h - 1))
        if fsm[sy, sx] > 0.5:  # normalna ma wskazywać na zewnątrz
            nx, ny = -nx, -ny
        if rng.random() < rightfade(mx) * 0.85:
            continue
        if my - ridge[int(np.clip(mx, 0, w - 1))] < 25:
            continue
        cx, cy = mx + nx * bulge * L, my + ny * bulge * L
        tt = np.linspace(0, 1, 7)
        bx = (1 - tt) ** 2 * x0 + 2 * (1 - tt) * tt * cx + tt ** 2 * x1
        by = (1 - tt) ** 2 * y0 + 2 * (1 - tt) * tt * cy + tt ** 2 * y1
        line(list(zip(bx, by)), LW * 0.9)


for c in cont:
    yc = np.median(c[:, 0])
    if np.median(c[:, 0] - ridge[np.clip(c[:, 1].astype(int), 0, w - 1)]) < 8:
        # fragment konturu leżący na grzbiecie - grzbiet już jest
        keep = (c[:, 0] - ridge[np.clip(c[:, 1].astype(int), 0, w - 1)]) > 16
        if keep.sum() < 20:
            continue
        # rozbij na ciągłe kawałki
        lab, nl = ndi.label(keep)
        for k in range(1, nl + 1):
            seg = c[lab == k]
            if len(seg) > 20:
                scallop(seg, 7 + 5 * (1 - depth(np.median(seg[:, 0]))), 0.55)
        continue
    scallop(c, 7 + 5 * (1 - depth(yc)), 0.55)

# 3) wnętrze lasu - faliste pasy jak na ciele stwora, prowadzone wzdłuż grzbietu
inner = ndi.binary_erosion(fsm > 0.5, iterations=4)


def wavy_row(base, dpt_fn, clip_fn, seed_off):
    x = rng.uniform(0, 60) + seed_off
    while x < w - 10:
        yb = base[int(min(x, w - 1))]
        dpt = dpt_fn(yb)
        seg = rng.uniform(70, 190) * (0.6 + 0.6 * (1 - dpt))
        gap = rng.uniform(35, 120) * (0.7 + 0.5 * (1 - dpt))
        if rng.random() < 0.3 + 0.65 * rightfade(x):
            x += seg + gap; continue
        amp = 1.6 + 1.9 * (1 - dpt)
        wl = 13 + 10 * (1 - dpt)
        xx = np.arange(x, min(x + seg, w - 1), 1.0)
        yy = base[xx.astype(int)] + amp * np.sin(2 * np.pi * (xx - x) / wl)
        yi = np.clip(yy.astype(int), 0, h - 1)
        ok = inner[yi, xx.astype(int)] & clip_fn(xx.astype(int), yy)
        lab, nl = ndi.label(ok)
        for k in range(1, nl + 1):
            sel = lab == k
            if sel.sum() > 14:
                line(list(zip(xx[sel], yy[sel])), LW * 0.75)
        x += seg + gap


crest_f = np.where(np.isnan(crest), 1e9, crest)
# a) od grzbietu w dół - kształt łagodnieje z każdym rzędem
off = 9.0
k = 0
while off < 520:
    base = ndi.gaussian_filter1d(ridge, 2 + 6 * k) + off
    wavy_row(base, depth, lambda xi, yy: yy < crest_f[xi] - 7, rng.uniform(0, 80))
    dpt = depth(np.median(base))
    off += 8 + 15 * (1 - dpt)
    k += 1
# b) od grzbietu wewnętrznego wzgórza w dół
cb = np.where(np.isnan(crest), np.nan, crest)
cfill = pd_fill = np.interp(np.arange(w), np.where(~np.isnan(cb))[0], cb[~np.isnan(cb)])
off = 8.0; k = 0
while off < 70:
    base = ndi.gaussian_filter1d(cfill, 2 + 4 * k) + off
    wavy_row(base, depth, lambda xi, yy: (~np.isnan(crest[xi])) & (yy > crest_f[xi] + 4), rng.uniform(0, 80))
    off += 9 + 4 * k; k += 1
# grzbiet wzgórza - pewna linia
cxx = np.arange(540, 1231)
taper_line(cxx, crest[cxx], LW * 1.05, 60)

# c) zagłębienia stoku - krótkie łuki z ciemnych miejsc mapy
gm = ndi.gaussian_filter(g, 9)
zone = (YY > ridge[None, :] + 12) & (YY < np.minimum(crest_f[None, :] - 10, 470)) & (XX < 1250)
dark = zone & (gm < np.percentile(gm[zone], 10))
lab, nl = ndi.label(dark)
for k in range(1, nl + 1):
    yy_, xx_ = np.where(lab == k)
    if len(yy_) < 250:
        continue
    P = np.c_[xx_, yy_].astype(float); mu = P.mean(0)
    ev, evec = np.linalg.eigh(np.cov((P - mu).T))
    v = evec[:, -1]
    if v[1] < 0:
        v = -v
    L = 2.0 * np.sqrt(ev[-1]) * 1.1
    t = np.linspace(-L, L, 60)
    nrm = np.array([-v[1], v[0]])
    bend = 0.08 * L * (1 - (t / L) ** 2)
    px_ = mu[0] + v[0] * t + nrm[0] * bend
    py_ = mu[1] + v[1] * t + nrm[1] * bend
    taper_line(px_, py_, LW * 0.85, 14)

# 4) droga - najciemniejszy piksel w pasie wokół szkicu
road_ctrl = np.array([[20, 772], [200, 700], [400, 610], [560, 540], [745, 480]], float)
rx = np.arange(20, 745)
ry0 = np.interp(rx, road_ctrl[:, 0], road_ctrl[:, 1])
ry = []
for x0, y0 in zip(rx, ry0):
    lo, hi = int(y0 - 10), int(y0 + 10)
    ry.append(lo + np.argmin(ndi.gaussian_filter1d(g[lo:hi, x0], 1)))
ry = savgol_filter(ndi.median_filter(np.array(ry, float), 21), 51, 2)
line(list(zip(rx[::2], ry[::2])), LW * 0.9)

ink = np.array(canvas.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
# wygaszenie prawej krawędzi jak w obecnej wersji
fx = np.clip((np.arange(W) - 3060) / 640, 0, 1)
fade = 1 - fx * fx * (3 - 2 * fx)
ink *= fade[None, :]
out = np.zeros((H, W, 4), np.uint8)
out[..., :3] = 24
out[..., 3] = (ink * 255).astype(np.uint8)
Image.fromarray(out).save('out/pelz-line.png')
prev = Image.new('RGB', (W, H), (255, 255, 255))
prev.paste(Image.fromarray(out), mask=Image.fromarray(out[..., 3]))
prev.resize((W // 2, H // 2), Image.LANCZOS).save('/tmp/claude-0/s/012032597836/scratchpad/podglad/pelz-liniowy.png')
print('ok', len(cont))
