"""Rycina „wierna” ze zrzutu widoku 3D Google Maps - cały kadr, bez przycinania (2026-12-08, drugie ujęcie Herd).

W odróżnieniu od map-engrave.py kształty bierze wprost ze zdjęcia:
  - teren dzielony na klasy po kolorze i fakturze: niebo, jasne utwardzone (drogi, ściany), dachy szare i czerwone,
    trawa / pola (gładkie), las (faktura),
  - korony drzew: watershed po jasności (wierzchołki koron = lokalne maksima), w miejscu i wielkości każdej prawdziwej
    korony stemplowany obrys z cieniem od dołu-prawej; im ciemniejsza korona, tym więcej kreskowania (rzeźba zboczy),
  - zabudowa: obrys każdego domu i dachu z maski, dachy kreskowane,
  - pola: równoległe pasy + obrys miedz; niebo: rzadkie poziome kreski + linia horyzontu,
  - linia kolejowa: rysowana z linii prowadzącej (punkty odczytane ze zrzutu) - dwa tory z podkładami, PRZED koronami,
    więc drzewa ją częściowo zasłaniają tak jak na zdjęciu,
  - kontury dalekich wzgórz: DoG w dużej skali, mocniejszy ku horyzontowi.
Paleta strony: papier #F4F4F3, tusz Night #1B1B1B (rozjaśniony).

Użycie: python3 -I map-engrave-v2.py <zrzut> <wynik.png|jpg> [prostokąty do wymazania "x0,y0,x1,y1;..."] [skala wyjścia=1]
Wynik ma rozmiar zrzutu x skala (liczone wewnętrznie w 2x). Linia kolejowa (RAIL) jest wpisana dla Herd v2 - przy innym
zrzucie zmień albo wyczyść listę.
Herd v2:
  python3 -I map-engrave-v2.py herd2.jpg out.png "752,448,812,490;522,628,550,655;650,643,676,670;1008,650,1130,680"
Wymaga: numpy, scipy, opencv-python-headless, scikit-image, pillow.
"""
import sys
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from skimage import color, segmentation, feature

# linie kolejowe (środek korytarza, piksele zrzutu); odcinki pod lasem też - zasłonią je korony
RAIL = [
    [(815, 980), (871, 900), (940, 800), (975, 750), (1015, 690), (1056, 630), (1110, 590), (1200, 530),
     (1290, 470), (1350, 430), (1375, 410), (1398, 382), (1415, 355), (1428, 330), (1435, 300), (1432, 275),
     (1420, 250), (1402, 225), (1380, 205), (1340, 188)],
]

src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
H0, W0, _ = src.shape
OUT_SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
# balans bieli: zrzut 3D Google ma niebieski odcień (szare drogi wychodzą niebieskie)
src = np.clip(src * np.array([1.08, 1.0, 0.86], np.float32), 0, 255).astype(np.uint8)
mask = np.zeros((H0, W0), np.uint8)
if len(sys.argv) > 3 and sys.argv[3]:
    for r_ in sys.argv[3].split(';'):
        x0, y0, x1, y1 = (int(v) for v in r_.split(','))
        mask[y0:y1, x0:x1] = 255
src = cv2.inpaint(src, mask, 7, cv2.INPAINT_TELEA)

S = 2
img = cv2.resize(src, (W0 * S, H0 * S), interpolation=cv2.INTER_CUBIC)
h, w, _ = img.shape
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
f = img.astype(np.float32) / 255
L = color.rgb2lab(f)[..., 0] / 100
sm = cv2.bilateralFilter(img, 9, 30, 5).astype(np.float32) / 255
Ls = color.rgb2lab(sm)[..., 0] / 100
hsv = color.rgb2hsv(sm); hue, sat = hsv[..., 0], hsv[..., 1]
r, g, b = sm[..., 0], sm[..., 1], sm[..., 2]
tex = ndi.gaussian_filter(np.abs(L - ndi.gaussian_filter(L, 2)), 3)

# --- niebo i horyzont ---
skyc = (b > r) & (Ls > 0.72) & (tex < 0.02)
lab_, _ = ndi.label(skyc)
sky = np.isin(lab_, np.unique(lab_[0][lab_[0] > 0]))
sky = ndi.binary_closing(sky, iterations=3)
hz = np.where(sky.any(0), h - 1 - np.argmax(sky[::-1], axis=0), 0).astype(np.float32)
hz = ndi.median_filter(hz, 15)
sky = yy <= hz[None, :]
land = ~sky
hmin = hz.min(); land_t = np.clip((yy - hz[None, :]) / (h - hmin), 0, 1)  # 0 = horyzont, 1 = dół kadru

lo, hi = np.percentile(Ls[land], 2), np.percentile(Ls[land], 98)
dark = ndi.gaussian_filter(np.clip((hi - Ls) / (hi - lo), 0, 1), 1.0)

def clean(m, o=1, c=1, minsz=0):
    if o: m = ndi.binary_opening(m, iterations=o)
    if c: m = ndi.binary_closing(m, iterations=c)
    if minsz:
        lab_, n_ = ndi.label(m); sz = ndi.sum(m, lab_, range(1, n_ + 1))
        m = np.isin(lab_, 1 + np.where(sz >= minsz)[0])
    return m

# --- klasy terenu ---
grey = sat < 0.16
paved = land & grey & (Ls > 0.56)                                    # drogi, ściany, jasne dachy
slate = land & grey & (Ls > 0.30) & (Ls <= 0.56)                     # szare dachy, cienie przy domach
redroof = land & ((hue > 0.85) | (hue < 0.07)) & (sat > 0.15) & (Ls > 0.35)
paved, redroof = clean(paved, 1, 1, 30), clean(redroof, 1, 1, 30)
slate = clean(slate & ndi.binary_dilation(paved | redroof, iterations=6), 1, 1, 30)   # tylko przy domach / drogach
built = paved | slate | redroof
veg = land & ~built
smooth = tex < 0.024
far = land_t < 0.10                                                  # dal przy horyzoncie: pola vs las po samej jasności
field = clean(veg & ((smooth & (Ls > 0.40)) | ((tex < 0.04) & (Ls > 0.52)) | (far & (Ls > 0.47))), 2, 3, 300)   # trawa, ogródki, łąki, pola
trees = clean(veg & ~field, 2, 2, 60)

def hatch(angle, period, halfw):
    t = np.deg2rad(angle)
    d = xx * np.cos(t) + yy * np.sin(t)
    m = np.abs(((d / period) % 1) - 0.5) * period
    return np.clip(halfw - m + 0.5, 0, 1)

per = 4.0 + 4.5 * land_t                     # kreskowanie gęstsze ku horyzontowi
ink = np.zeros((h, w), np.float32)

# las - podkład (przerwy między koronami, daleki las): kreskowanie tonalne
t1 = hatch(52, per, np.clip((dark - 0.32) * 0.55 * per, 0, None))
t2 = hatch(-38, per * 1.2, np.clip((dark - 0.70) * 0.8 * per, 0, None))
ink = np.maximum(ink, np.maximum(t1 * 0.7, t2 * 0.6) * trees)
# pola i trawa: pasy (ton z jasności) + obrys miedz
ink = np.maximum(ink, hatch(8, per * 1.3, 0.25 + dark * 0.8) * field * 0.5)
ink = np.maximum(ink, segmentation.find_boundaries(field, mode='inner') * 0.55)
# linia kolejowa: korytarz (tłuczeń), dwa tory, podkłady - pod koronami drzew
def catmull(pts, n=12):
    P = np.array(pts, np.float32) * S
    P = np.vstack([P[0], P, P[-1]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2]); return np.array(out)
railink = np.zeros((h, w), np.float32); corridor = np.zeros((h, w), np.uint8)
for line in RAIL:
    C = catmull(line)
    tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-6
    nr = np.stack([-tg[:, 1], tg[:, 0]], 1)
    fy = 0.45 + 0.55 * (C[:, 1] / h)                     # perspektywa: szerzej na pierwszym planie
    gauge = 9.0 * fy * S / 2; spacing = 19.0 * fy * S / 2
    cw = spacing + gauge + 9 * fy * S / 2
    poly = np.round(np.vstack([C + nr * cw[:, None], (C - nr * cw[:, None])[::-1]])).astype(np.int32)
    cv2.fillPoly(corridor, [poly], 1)
    tmp = np.zeros((h * 4, w * 4), np.uint8)             # antyaliasing: rysuj w 4x i zmniejsz
    for sgn in (-1, 1):
        tr = sgn * spacing / 2
        for rl in (-gauge / 2, gauge / 2):
            off = C + nr * (tr + rl)[:, None]
            cv2.polylines(tmp, [np.round(off * 4).astype(np.int32)], False, 255, thickness=6)
        Ct = C + nr * tr[:, None]                         # podkłady
        acc = 0.0
        for i in range(1, len(Ct)):
            acc += np.linalg.norm(Ct[i] - Ct[i - 1])
            if acc >= 7.0 * fy[i] * S:
                acc = 0.0
                a = Ct[i] + nr[i] * gauge[i] * 0.75; bq = Ct[i] - nr[i] * gauge[i] * 0.75
                cv2.line(tmp, tuple(int(v) for v in np.round(a * 4)), tuple(int(v) for v in np.round(bq * 4)), 150, thickness=3)
    railink = np.maximum(railink, cv2.resize(tmp, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255)
corridor = corridor.astype(bool) & land
railvis = clean(corridor & ((hue > 0.6) | (hue < 0.12) | (sat < 0.12)), 1, 2, 80)   # odsłonięty tłuczeń / cień na torach - tu bez koron
trees &= ~railvis
bridge = corridor & paved & (yy > 635 * S) & (yy < 700 * S)          # wiadukt Pont de la Mort nad torami
railink *= ~ndi.binary_dilation(bridge, iterations=2)
ink[corridor] = hatch(52, 4.0, 0.6)[corridor] * 0.35   # tłuczeń: jasne kreskowanie
ink = np.maximum(ink, railink * 1.0)

# --- korony drzew (watershed) ---
sig = 2.0 + 6.0 * land_t
Lw = np.zeros_like(Ls)
for s_lo, s_hi in [(0, 3.0), (3.0, 4.5), (4.5, 6.2), (6.2, 9)]:
    band = (sig >= s_lo) & (sig < s_hi)
    Lw[band] = ndi.gaussian_filter(Ls, (s_lo + s_hi) / 2)[band]
md = np.clip(sig * 1.7, 4, 14).astype(int)
peaks = np.zeros((h, w), bool)
for m in np.unique(md):
    band = md == m
    pk = feature.peak_local_max(np.where(band & trees, Lw, 0), min_distance=int(m), exclude_border=False)
    peaks[pk[:, 0], pk[:, 1]] = True
markers, _ = ndi.label(peaks & trees & ~far)
crowns = segmentation.watershed(-Lw, markers, mask=trees & ~far)
ids = np.arange(1, crowns.max() + 1)
ones = np.ones_like(Ls)
area = ndi.sum(ones, crowns, ids)
cy, cx = np.array(ndi.center_of_mass(ones, crowns, ids)).T
mdark = ndi.mean(dark, crowns, ids)
trees_d = ndi.binary_dilation(trees, iterations=3)
built_d = ndi.binary_dilation(built & ~corridor, iterations=1)
rs = np.random.RandomState(7)
for i in np.argsort(cy):
    if area[i] < 12 or not np.isfinite(cy[i]): continue
    rad = np.sqrt(area[i] / np.pi) * 1.08
    px, py = cx[i], cy[i]
    R = int(rad * 1.5) + 3
    y0, y1 = max(0, int(py) - R), min(h, int(py) + R); x0, x1 = max(0, int(px) - R), min(w, int(px) + R)
    ly, lx = np.mgrid[y0:y1, x0:x1]
    m = np.zeros(ly.shape, bool)
    for k in range(5):
        a_ = rs.uniform(0, 2 * np.pi); d = rad * 0.4 if k else 0
        m |= ((lx - (px + np.cos(a_) * d)) ** 2 + ((ly - (py + np.sin(a_) * d * 0.8)) / 0.9) ** 2) < (rad * (0.72 if k else 0.85)) ** 2
    m &= trees_d[y0:y1, x0:x1] & ~built_d[y0:y1, x0:x1]
    if not m.any(): continue
    edge_ = m & ~ndi.binary_erosion(m, iterations=2 if rad > 10 else 1)
    lit = (lx - px) / rad * 0.45 + (ly - py) / rad * 0.9
    thr = 0.75 - 1.3 * mdark[i]                       # ciemniejsza korona -> większa część w cieniu
    dd = (lx - ly) * 0.7071
    pp = 3.2 + 1.8 * land_t[int(py), int(px)]
    hl = (np.abs(((dd / pp) % 1) - 0.5) * pp) < 0.75
    local = np.zeros(ly.shape, np.float32)
    local[m & (lit > thr) & hl] = 0.7
    local[edge_] = 0.95
    sub = ink[y0:y1, x0:x1]; sub[m] = local[m]

# zabudowa: dachy kreskowane, obrysy
ink[built & ~corridor] = 0
ink = np.maximum(ink, hatch(60, 3.6, 1.1) * (redroof & ~corridor) * 0.6)
ink = np.maximum(ink, hatch(-60, 3.4, 1.3) * (slate & ~corridor) * 0.7)
for m_, k in ((paved & ~corridor, 0.85), (slate & ~corridor, 0.9), (redroof & ~corridor, 0.95)):
    ink = np.maximum(ink, ndi.binary_dilation(segmentation.find_boundaries(m_, mode='inner')) * k * (0.6 + 0.4 * land_t))
# drobne kontury poza lasem (okna, krawędzie dróg, miedze)
Lb = cv2.bilateralFilter((L * 255).astype(np.uint8), 7, 25, 5).astype(np.float32) / 255
D = ndi.gaussian_filter(Lb, 1.1) - ndi.gaussian_filter(Lb, 1.9)
edge = np.clip((-D - 0.008) / 0.02, 0, 1) * land * (~trees | far)
ink = np.maximum(ink, edge * 0.7)

# kontury wzgórz w oddali (duża skala), mocniejsze ku horyzontowi
D2 = ndi.gaussian_filter(Lb, 2.5) - ndi.gaussian_filter(Lb, 4.5)
ink = np.maximum(ink, np.clip((-D2 - 0.008) / 0.02, 0, 1) * land * (1 - land_t) ** 3 * 0.7)
# niebo: poziome kreski, mocniejsze przy horyzoncie; linia horyzontu
skyl = np.clip(0.9 - np.abs(((yy / 9) % 1) - 0.5) * 9, 0, 1)
ink = np.maximum(ink, skyl * sky * np.clip(1 - (hz[None, :] - yy) / (hmin * 0.9 + 1), 0, 1) * 0.35)
ink = np.maximum(ink, (np.abs(yy - hz[None, :]) < 1.6) * 0.9)
# lekka perspektywa powietrzna
ink *= (0.72 + 0.28 * land_t) * land + sky

paper = np.array([244, 244, 243]) / 255; inkc = np.array([27, 27, 27]) / 255
ink = ink * 0.72
noise = ndi.gaussian_filter(np.random.RandomState(2).randn(h, w), 1.0) * 0.006
out = (paper + noise[..., None]) * (1 - ink[..., None]) + inkc * ink[..., None]
o = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
o = o.resize((round(W0 * OUT_SCALE), round(H0 * OUT_SCALE)), Image.LANCZOS)
o.save(sys.argv[2], **({'quality': 95} if sys.argv[2].lower().endswith('jpg') else {}))
