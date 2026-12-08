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
  - kontury dalekich wzgórz: DoG w dużej skali, mocniejszy ku horyzontowi,
  - strefa zabudowy (domy + ogródki, od Herd v3): bez stempli koron; zdjęcie dzielone na płaszczyzny (felzenszwalb) - ściana,
    połać, ogródek - każda płaskim tonem kreskowania, bryły domów z mocnym obrysem,
  - uliczki z presetu (ROADS, odczytane ze zrzutu): czysty pas z dwiema krawędziami, zasłaniany przez korony,
  - domy: znak domu (ściana frontowa + dach dwuspadowy) w miejscu, wielkości i kierunku każdego domu ze zdjęcia;
    domy w oddali z listy FAR_HOUSES; wiadukt drogowy nad torami z presetu; korony bliżej widza większe (dół ok. 3x).
Paleta strony: papier #F4F4F3, tusz Night #1B1B1B (rozjaśniony).

Użycie: python3 -I map-engrave-v2.py <zrzut> <wynik.png|jpg> [prostokąty do wymazania "x0,y0,x1,y1;..."] [skala wyjścia=1]
Wynik ma rozmiar zrzutu x skala (liczone wewnętrznie w 2x). Linia kolejowa (RAIL) jest wpisana dla Herd v2 - przy innym
zrzucie zmień albo wyczyść listę.
Herd v2:
  python3 -I map-engrave-v2.py herd2.jpg out.png "752,448,812,490;522,628,550,655;650,643,676,670;1008,650,1130,680"
Herd v3 (bliższe ujęcie, 2000 x 883):
  python3 -I map-engrave-v2.py herd3.webp out.png "908,700,952,757;945,733,986,754" 1 herd3
Wymaga: numpy, scipy, opencv-python-headless, scikit-image, pillow.
"""
import sys
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from skimage import color, segmentation, feature

# linie kolejowe (środek korytarza, piksele zrzutu); odcinki pod lasem też - zasłonią je korony
# preset = 5. argument: (linie, mnożnik szerokości torów, wiadukt drogowy nad torami (oś, szerokość, ściana czołowa) albo None,
#                       uliczki)
PRESETS = {'herd2': ([
    [(815, 980), (871, 900), (940, 800), (975, 750), (1015, 690), (1056, 630), (1110, 590), (1200, 530),
     (1290, 470), (1350, 430), (1375, 410), (1398, 382), (1415, 355), (1428, 330), (1435, 300), (1432, 275),
     (1420, 250), (1402, 225), (1380, 205), (1340, 188)],
], 1.0, ([(875, 640), (910, 647), (960, 653), (1010, 661), (1036, 666)], 24,
                    [(950, 667), (1011, 676), (1009, 692), (952, 685)]),
              # uliczki przy domach (te same co w herd3, przeliczone: herd3 = wycinek herd2 od (171, 1) w skali 1 / 0,642)
              [
               ([(815, 332), (852, 330), (884, 334), (916, 341), (961, 350), (1006, 353), (1057, 357), (1102, 364), (1137, 370)], 7.1),
               ([(909, 248), (918, 271), (927, 293), (936, 316), (948, 335), (964, 348)], 9.6),
               ([(1137, 370), (1173, 351), (1205, 330), (1230, 308), (1256, 283), (1282, 259), (1298, 242)], 7.7),
               ([(1137, 370), (1121, 386), (1095, 407), (1070, 429), (1040, 450), (1018, 468)], 9.0),
               ([(1137, 370), (1173, 370), (1211, 368), (1237, 370)], 6.4),
               ([(595, 201), (602, 222), (609, 244), (616, 267), (617, 283), (595, 309), (556, 335), (518, 357), (479, 380), (437, 400)], 9.6),
              ]),
    # Herd v3 - bliższe ujęcie 2000 x 883 (2026-12-08): tory przy prawej krawędzi, łuk między lasem a parkingiem
    'herd3': ([[(1870, 290), (1905, 325), (1931, 350), (1961, 400), (1970, 450), (1961, 500), (1937, 550), (1920, 600),
                (1900, 650), (1885, 700)]], 1.55, None,
              # uliczki prawej wsi (odczytane ze zrzutu, szerokość w px zrzutu) - kolorem nie da się ich odróżnić od szarych dachów
              [([(1003, 515), (1060, 513), (1110, 518), (1160, 530), (1230, 543), (1300, 548), (1380, 555), (1450, 565), (1505, 574)], 11),
               ([(1150, 385), (1163, 420), (1178, 455), (1192, 490), (1210, 520), (1235, 540)], 15),
               ([(1505, 574), (1560, 545), (1610, 512), (1650, 478), (1690, 440), (1730, 402), (1755, 375)], 12),
               ([(1505, 574), (1480, 600), (1440, 633), (1400, 667), (1353, 700), (1320, 727)], 14),
               ([(1505, 574), (1560, 575), (1620, 572), (1660, 575)], 10),
               # lewa wieś: uliczka z zakrętem
               ([(660, 312), (672, 345), (683, 378), (693, 415), (695, 440), (660, 480), (600, 520), (540, 555), (480, 590), (415, 622)], 15)]),
}
RAIL, RAIL_W, BRIDGE_Y, ROADS = PRESETS[sys.argv[5] if len(sys.argv) > 5 else 'herd2']
# domy w oddali - za małe i za szare, żeby je wykryć kolorem; odczytane ze zrzutu: (x, y, szerokość, dach p / g)
FAR_HOUSES = {'herd2': [(368, 115, 24, 'g'), (387, 120, 14, 'g'), (415, 126, 24, 'g'), (485, 125, 10, 'p'), (530, 126, 15, 'g'),
                        (565, 133, 30, 'g'), (588, 133, 14, 'p'), (608, 131, 18, 'p'), (637, 128, 21, 'g')]}.get(
    sys.argv[5] if len(sys.argv) > 5 else 'herd2', [])
HOUSE_MAX_Y = {'herd2': 480}.get(sys.argv[5] if len(sys.argv) > 5 else 'herd2', 10 ** 6)   # niżej w kadrze nie ma domów (rondo z instalacją, nasyp torów)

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

def catmull(pts, n=12):
    P = np.array(pts, np.float32) * S
    P = np.vstack([P[0], P, P[-1]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2]); return np.array(out)
rm = np.zeros((h, w), np.float32); re = np.zeros((h, w), np.float32)
if ROADS:
    rmask = np.zeros((h * 2, w * 2), np.uint8); redge = np.zeros((h * 2, w * 2), np.uint8)
    for line, wd in ROADS:
        C = catmull(line) * 2
        cv2.polylines(redge, [np.round(C).astype(np.int32)], False, 255, thickness=int(wd * S * 2 + 5), lineType=cv2.LINE_AA)
        cv2.polylines(rmask, [np.round(C).astype(np.int32)], False, 255, thickness=int(wd * S * 2 - 3), lineType=cv2.LINE_AA)
    rm = cv2.resize(rmask, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    re = cv2.resize(redge, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255

# --- klasy terenu ---
paved = land & (sat < 0.20) & (Ls > 0.74)                           # ściany domów, jasne drogi
paved |= land & (sat < 0.12) & (Ls > 0.55)                          # szare drogi, chodniki
slate = land & (hue > 0.5) & (hue < 0.8) & (sat > 0.06) & (sat < 0.34) & (Ls > 0.40) & (Ls < 0.74) & (tex < 0.035)  # łupek
redroof = land & ((hue > 0.85) | (hue < 0.07)) & (sat > 0.15) & (Ls > 0.35)
paved, redroof = clean(paved, 1, 1, 30), clean(redroof, 1, 1, 30)
slate = clean(slate, 1, 1, 40)
lab_, n_ = ndi.label(slate)                                         # całe połacie łupku, które stykają się ze ścianą / drogą
touch = ndi.maximum(ndi.binary_dilation(paved | redroof, iterations=3), lab_, range(1, n_ + 1))
szs = ndi.sum(slate, lab_, range(1, n_ + 1))
slate = np.isin(lab_, 1 + np.where((touch > 0) & (szs < 20000))[0])
paved &= ~slate; redroof &= ~paved
built = paved | slate | redroof
veg = land & ~built
smooth = tex < 0.024
far = land_t < 0.10                                                  # dal przy horyzoncie: pola vs las po samej jasności
lawn = (hue > 0.12) & (hue < 0.50) & (sat > 0.38) & (Ls > 0.45)    # trawa: żywa, nasycona zieleń
field = clean(veg & ((smooth & (Ls > 0.40) & lawn) | ((tex < 0.04) & (Ls > 0.52) & lawn) | (far & (Ls > 0.47))), 2, 3, 300)   # trawa, ogródki, łąki, pola
village = ndi.binary_dilation(slate | redroof, iterations=30)       # ogródki: jasna, żywa zieleń przy domach to trawa, nie las
field |= clean(veg & village & smooth & (Ls > 0.50) & (hue > 0.12) & (hue < 0.50) & (sat > 0.25), 2, 2, 200)
# trawniki wokół domów: żółtozielone i jasne (korony w zrzucie 3D są niebieskozielone i ciemniejsze) - tylko blisko zabudowy,
# bo w lesie oświetlone korony mają podobny kolor
yard = ndi.binary_dilation(clean(slate | redroof, 0, 0, 250), iterations=80)
field |= clean(veg & yard & (hue > 0.12) & (hue < 0.37) & (Ls > 0.44), 2, 3, 300)
trees = clean(veg & ~field, 2, 2, 60)
# strefa zabudowy: domy + ogródki + uliczki między nimi. Tu rycina idzie wprost za tonem zdjęcia (kształty domów i dróg),
# korony tylko dla wyraźnych, ciemnych drzew - reszta zieleni to ogródki
bld = clean(built & ~far, 1, 0, 60)
vz = ndi.binary_closing(ndi.binary_dilation(bld, iterations=14), iterations=16)
vz = clean(ndi.binary_fill_holes(vz) & land & ~far, 0, 0, 6000)
green = (hue > 0.12) & (hue < 0.5) & (sat > 0.15)
hcol = (((hue > 0.88) | (hue < 0.08)) & (sat > 0.12) & (Ls > 0.45)) | ((Ls > 0.62) & (sat < 0.25)) \
     | ((hue > 0.62) & (hue < 0.88) & (sat > 0.06) & (sat < 0.38) & (Ls > 0.40) & (Ls < 0.72))   # dachówka, biel ścian, łupek
vz_tree = clean(vz & veg & (Ls < 0.42) & ~((Ls > 0.62) & (sat < 0.25)), 2, 2, 150)          # ciemna zieleń przy domach = drzewa (korony)
trees = (trees & ~vz) | vz_tree
garden = vz & ~vz_tree & ~hcol & ~clean(paved & ~far, 0, 0, 4000)                                      # jasna zieleń przy domach = trawniki, ogródki

def hatch(angle, period, halfw):
    t = np.deg2rad(angle)
    d = xx * np.cos(t) + yy * np.sin(t)
    m = np.abs(((d / period) % 1) - 0.5) * period
    return np.clip(halfw - m + 0.5, 0, 1)

def smooth_mask(m, sg=1.2):
    return ndi.gaussian_filter(m.astype(np.float32), sg) > 0.5
def outline(m, eps, k, thick=2):
    cnts, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    tmp = np.zeros((h * 2, w * 2), np.uint8)
    for c in cnts:
        if cv2.contourArea(c) < 25: continue
        a = cv2.approxPolyDP(c, eps, True)
        cv2.polylines(tmp, [a * 2], True, 255, thickness=thick * 2, lineType=cv2.LINE_AA)
    return cv2.resize(tmp, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * k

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
railink = np.zeros((h, w), np.float32); corridor = np.zeros((h, w), np.uint8)
for line in RAIL:
    C = catmull(line)
    tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True) + 1e-6
    nr = np.stack([-tg[:, 1], tg[:, 0]], 1)
    fy = 0.45 + 0.55 * (C[:, 1] / h)                     # perspektywa: szerzej na pierwszym planie
    gauge = 9.0 * fy * S / 2 * RAIL_W; spacing = 19.0 * fy * S / 2 * RAIL_W
    cw = spacing + gauge + 9 * fy * S / 2 * RAIL_W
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
ink[corridor] = hatch(52, 4.0, 0.6)[corridor] * 0.35   # tłuczeń: jasne kreskowanie
ink = np.maximum(ink, railink * 1.0)

# --- korony drzew (watershed) ---
grow = 1.0 + 2.2 * land_t ** 1.6                    # korony bliżej widza większe: przy dolnej krawędzi ok. 3x
sig = (2.0 + 6.0 * land_t) * grow
Lw = np.zeros_like(Ls)
qs = np.round(sig / 1.5) * 1.5
for q in np.unique(qs):
    band = qs == q
    Lw[band] = ndi.gaussian_filter(Ls, max(q, 1.5))[band]
md = (np.round(np.clip(sig * 1.7, 4, 48) / 3) * 3).astype(int)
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
built_d = ndi.binary_dilation((built & ~corridor & ~vz) | (vz & hcol & (rm < 0.3)), iterations=2)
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
    m = ndi.binary_fill_holes(m)                       # bez dziur po żółtych koronach (kolorem jak trawa)
    if not m.any(): continue
    edge_ = m & ~ndi.binary_erosion(m, iterations=3 if rad > 28 else 2 if rad > 10 else 1)
    lit = (lx - px) / rad * 0.45 + (ly - py) / rad * 0.9
    thr = 0.75 - 1.3 * mdark[i]                       # ciemniejsza korona -> większa część w cieniu
    dd = (lx - ly) * 0.7071
    pp = 3.2 + 1.8 * land_t[int(py), int(px)] + min(rad / 12, 2.5)
    hl = (np.abs(((dd / pp) % 1) - 0.5) * pp) < 0.75
    local = np.zeros(ly.shape, np.float32)
    local[m & (lit > thr) & hl] = 0.7
    local[edge_] = 0.95
    sub = ink[y0:y1, x0:x1]; sub[m] = local[m]

# strefa zabudowy: domy = wszystko niezielone poza drogami; ściany białe, dachy kreskowane, gruby obrys bryły.
# Trawniki prawie puste (rzadka pozioma kreska tylko w cieniu), drzewa = korony (wyżej).
mainroad = clean(paved & ~far, 0, 0, 4000)                          # duże ciągłe jasne płaty = główna droga, rondo
okv = vz & land & ~corridor & ~vz_tree & (rm < 0.3) & ~mainroad
pinkp = clean(okv & ((hue > 0.88) | (hue < 0.08)) & (sat > 0.12) & (Ls > 0.45), 1, 1, 40)        # połać w słońcu (dachówka)
greyp = clean(okv & (hue > 0.60) & (hue < 0.88) & (sat > 0.06) & (sat < 0.38) & (Ls > 0.40) & (Ls < 0.72) & ~pinkp, 1, 1, 40)  # połać w cieniu / łupek
wallp = clean(okv & (Ls > 0.62) & (sat < 0.25) & ~pinkp & ~greyp, 1, 1, 30)                        # ściany
# Każdy dom: płat dachówki / łupku / ściany -> rozdzielenie zlepionych domów (watershed po odległości) -> prostokąt
# (miejsce, wielkość, kierunek ze zdjęcia) -> znak domu: biała ściana frontowa z oknami + dach dwuspadowy, gruby obrys.
hb = clean(pinkp | greyp | wallp, 0, 2, 0)
hb = ndi.binary_fill_holes(hb)
dist = ndi.distance_transform_edt(hb)
pk = feature.peak_local_max(dist, min_distance=9, threshold_abs=3.5, labels=ndi.label(hb)[0], exclude_border=False)
mk = np.zeros((h, w), np.int32); mk[pk[:, 0], pk[:, 1]] = np.arange(1, len(pk) + 1)
hseg = segmentation.watershed(-dist, mk, mask=hb)
wallH = np.zeros((h, w), np.uint8); roofP = np.zeros((h, w), np.uint8); roofG = np.zeros((h, w), np.uint8)
edges4 = np.zeros((h * 2, w * 2), np.uint8); win4 = np.zeros((h * 2, w * 2), np.uint8)
def house_glyph(cx_, cy_, rw, rh, ang, pink, avoid=True, win=True):
    """znak domu: ściana frontowa (dolne 42%) + dach dwuspadowy, w miejscu, wielkości i kierunku domu ze zdjęcia"""
    t = np.deg2rad(ang); ux = np.array([np.cos(t), np.sin(t)]); uy = np.array([-np.sin(t), np.cos(t)])
    c0 = np.array([cx_, cy_]); hw, hh = rw / 2, rh / 2
    yw = hh - rh * 0.42
    P = lambda x, y: c0 + ux * x + uy * y
    wall = np.array([P(-hw, yw), P(hw, yw), P(hw, hh), P(-hw, hh)])
    inset = rw * 0.12
    roof = np.array([P(-hw - rw * 0.03, yw), P(-hw + inset, -hh), P(hw - inset, -hh), P(hw + rw * 0.03, yw)])
    fp = np.zeros((h, w), np.uint8)
    fp = cv2.fillPoly(fp, [np.round(np.array([wall[0], roof[1], roof[2], wall[1], wall[2], wall[3]])).astype(np.int32)], 1).astype(bool)
    if avoid and (taken[fp] > 0).mean() > 0.35: return
    taken[fp] = 1
    cv2.fillPoly(wallH, [np.round(wall).astype(np.int32)], 1)
    cv2.fillPoly(roofP if pink else roofG, [np.round(roof).astype(np.int32)], 1)
    for poly in (wall, roof):
        cv2.polylines(edges4, [np.round(poly * 2).astype(np.int32)], True, 255, thickness=5 if rw > 30 else 3, lineType=cv2.LINE_AA)
    if not win: return
    nwin = 2 if rw < 40 else 3
    for i_ in range(nwin):
        wx = -hw + rw * (i_ + 0.5) / nwin; wy = (yw + hh) / 2
        q = np.array([P(wx - rw * 0.05, wy - rh * 0.07), P(wx + rw * 0.05, wy - rh * 0.07), P(wx + rw * 0.05, wy + rh * 0.07), P(wx - rw * 0.05, wy + rh * 0.07)])
        cv2.fillPoly(win4, [np.round(q * 2).astype(np.int32)], 255, lineType=cv2.LINE_AA)
near_main = ndi.binary_dilation(mainroad, iterations=24) | ndi.binary_dilation(corridor, iterations=40)
if BRIDGE_Y:
    bb = np.zeros((h, w), np.uint8)
    cv2.polylines(bb, [np.round(np.array(BRIDGE_Y[0]) * S).astype(np.int32)], False, 1, thickness=int(BRIDGE_Y[1] * S * 6))
    near_main |= bb.astype(bool)
objs = ndi.find_objects(hseg)
areas = ndi.sum(np.ones((h, w)), hseg, np.arange(1, len(objs) + 1))
taken = np.zeros((h, w), np.uint8)
for k_ in np.argsort(-areas) + 1:                      # od największych; znak nie wchodzi na już narysowany dom
    sl_ = objs[k_ - 1]
    if sl_ is None: continue
    sub = hseg[sl_] == k_
    ar = sub.sum()
    if ar < 300 or ar > 9000: continue
    ys2, xs2 = np.nonzero(sub); ys2 = ys2 + sl_[0].start; xs2 = xs2 + sl_[1].start
    if near_main[ys2, xs2].mean() > 0.4 or ys2.mean() > HOUSE_MAX_Y * S: continue        # barierki, krawężniki przy głównej drodze i wiadukcie - to nie domy
    (cx_, cy_), (rw, rh), ang = cv2.minAreaRect(np.stack([xs2, ys2], 1).astype(np.float32))
    if rw < rh: rw, rh, ang = rh, rw, ang + 90
    ang = ((ang + 90) % 180) - 90
    ang = float(np.clip(ang, -35, 35))
    rw = max(rw, 14); rh = float(np.clip(rh, rw * 0.55, rw * 1.1))
    pinkness = pinkp[ys2, xs2].mean(); greyness = greyp[ys2, xs2].mean()
    house_glyph(cx_, cy_, rw, rh, ang, pinkness >= greyness, avoid=True)
for fx, fy, fw_, fr_ in FAR_HOUSES:                      # domy w oddali
    house_glyph(fx * S, fy * S, fw_ * S, fw_ * S * 0.8, 0.0, fr_ == 'p', avoid=False, win=False)
wallH, roofP, roofG = wallH.astype(bool), roofP.astype(bool), roofG.astype(bool)
roofP &= ~wallH; roofG &= ~wallH
house = wallH | roofP | roofG
hedge = cv2.resize(edges4, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
hwin = cv2.resize(win4, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
gdark = np.clip((0.50 - Ls) / 0.2, 0, 1)
ink[garden] = (hatch(8, 6.0, gdark * 1.0) * 0.4)[garden]
ink[ndi.binary_dilation(house, iterations=1)] = 0
ink = np.maximum(ink, hatch(60, 3.0, 0.7) * roofP * 0.65)              # dachówka w słońcu
ink = np.maximum(ink, hatch(-60, 2.8, 1.1) * roofG * 0.8)              # połać w cieniu / łupek
ink = np.maximum(ink, np.maximum(hedge, hwin * 0.7))
mr = smooth_mask(mainroad & ~corridor, 2.0)               # główna droga i rondo: czysty pas z krawędzią
ink[mr] = np.minimum(ink[mr], 0.0)
ink = np.maximum(ink, hatch(-20, 8.0, 0.5) * mr * 0.2)
ink = np.maximum(ink, outline(mr, 1.5, 0.9))
house_d = ndi.binary_dilation(house, iterations=1)
glyph_ink = ink.copy()                                   # znaki domów odświeżone na końcu (bez kresek tła na ścianach)
hmask = np.zeros((h, w), bool)
built &= ~vz

# uliczki z presetu: pas bez kreskowania + dwie krawędzie; drzewa (korony) zasłaniają je jak na zdjęciu
if ROADS:
    rim = np.clip(re - rm, 0, 1)
    keep = ~ndi.binary_dilation((trees & ~vz) | vz_tree, iterations=1)
    ink = np.where(keep, ink * (1 - np.maximum(rm, rim)) + rim * 0.85, ink)

# zabudowa: maski wygładzone i obrysowane czystymi wielokątami (domy, dachy, drogi), dachy kreskowane
pv = smooth_mask(clean(paved & ~corridor & ~vz & ~trees, 0, 0, 600))   # poza wsią: tylko drogi (domy są w strefie zabudowy)
sl = rr = np.zeros((h, w), bool)
roofs = sl | rr
ink[(pv | roofs)] = 0
ink = np.maximum(ink, hatch(60, 3.6, 1.1) * rr * 0.6)
ink = np.maximum(ink, hatch(-60, 3.4, 1.3) * sl * 0.7)
ink = np.maximum(ink, outline(pv, 1.2, 0.8))                 # drogi i ściany: gładkie krawędzie
ink = np.maximum(ink, outline(roofs, 2.0, 0.95))            # dachy: proste wielokąty
# drobne kontury tylko przy zabudowie i w dali (kalenice, okna, krawężniki) - bez szumu w ogródkach
Lb = cv2.bilateralFilter((L * 255).astype(np.uint8), 7, 25, 5).astype(np.float32) / 255
D = ndi.gaussian_filter(Lb, 1.1) - ndi.gaussian_filter(Lb, 1.9)
near_built = ndi.binary_dilation(built & ~corridor, iterations=3)
edge = np.clip((-D - 0.010) / 0.02, 0, 1) * land * np.maximum((near_built & ~trees) | far, house * 0.35)
ink = np.maximum(ink, edge * 0.6)

# wiadukt: droga NAD torami - pomost (jasna jezdnia z krawędziami) i ściana czołowa, tory pod spodem
if BRIDGE_Y:
    bl, bw, bface = BRIDGE_Y
    C = catmull(bl) * 2
    dm = np.zeros((h * 2, w * 2), np.uint8); de = np.zeros((h * 2, w * 2), np.uint8); fm = np.zeros((h * 2, w * 2), np.uint8)
    cv2.polylines(de, [np.round(C).astype(np.int32)], False, 255, thickness=int(bw * S * 2 + 6), lineType=cv2.LINE_AA)
    cv2.polylines(dm, [np.round(C).astype(np.int32)], False, 255, thickness=int(bw * S * 2 - 2), lineType=cv2.LINE_AA)
    cv2.fillPoly(fm, [np.round(np.array(bface) * S * 2).astype(np.int32)], 255, lineType=cv2.LINE_AA)
    dm, de, fm = (cv2.resize(m_, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 for m_ in (dm, de, fm))
    fm = np.clip(fm - de, 0, 1)
    x0b = (bl[1][0] - 5) * S                                                   # lewy koniec przechodzi w drogę: bez krawędzi poprzecznej
    de = np.where(xx < x0b, 0, de); dm = np.where(xx < x0b, 0, dm)
    ink = ink * (1 - np.maximum(de, fm))
    ink = np.maximum(ink, np.clip(de - dm, 0, 1) * 1.0)                          # krawędzie / balustrady
    ink = np.maximum(ink, hatch(90, 3.0, 0.8) * fm * 0.55)                        # ściana czołowa w cieniu
    ink = np.maximum(ink, outline(fm > 0.5, 1.0, 0.9))
    ink = np.maximum(ink, hatch(-20, 7.0, 0.5) * dm * 0.25)                       # jezdnia: delikatny pas

# kontury wzgórz w oddali (duża skala), mocniejsze ku horyzontowi
D2 = ndi.gaussian_filter(Lb, 2.5) - ndi.gaussian_filter(Lb, 4.5)
ink = np.maximum(ink, np.clip((-D2 - 0.008) / 0.02, 0, 1) * land * (1 - land_t) ** 3 * 0.7)
# niebo: poziome kreski, mocniejsze przy horyzoncie; linia horyzontu
skyl = np.clip(0.9 - np.abs(((yy / 9) % 1) - 0.5) * 9, 0, 1)
ink = np.maximum(ink, skyl * sky * np.clip(1 - (hz[None, :] - yy) / (hmin * 0.9 + 1), 0, 1) * 0.35)
ink = np.maximum(ink, (np.abs(yy - hz[None, :]) < 1.6) * 0.9)
ink = np.where(house_d, glyph_ink, ink)
# lekka perspektywa powietrzna
ink *= (0.72 + 0.28 * land_t) * land + sky

paper = np.array([244, 244, 243]) / 255; inkc = np.array([27, 27, 27]) / 255
ink = ink * 0.72
noise = ndi.gaussian_filter(np.random.RandomState(2).randn(h, w), 1.0) * 0.006
out = (paper + noise[..., None]) * (1 - ink[..., None]) + inkc * ink[..., None]
o = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
o = o.resize((round(W0 * OUT_SCALE), round(H0 * OUT_SCALE)), Image.LANCZOS)
o.save(sys.argv[2], **({'quality': 95} if sys.argv[2].lower().endswith('jpg') else {}))
