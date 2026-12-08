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
  - fasady zawsze białe; domy w oddali w okienkach z listy FAR_HOUSES; wiadukt drogowy nad torami z presetu;
    korony bliżej widza większe (dół ok. 3x), nieregularne i zlewające się w kępy. (Znaki domów zamiast płaszczyzn - odrzucone, 2026-12-08.)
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
# domy prawej wsi odrysowane ręcznie ze zrzutu (prośba Piotra 2026-12-08): (rodzaj, wielokąt) w px zrzutu;
# w = ściana (biała), p = połać w słońcu (rzadka kreska), g = połać w cieniu / łupek (gęsta kreska)
TRACED_HOUSES = {'herd2': [
 [('g',[(985,288),(1010,286),(1022,296),(1000,297)]), ('w',[(973,302),(985,289),(1000,297),(1000,306),(975,307)])],
 [('w',[(1028,292),(1040,285),(1050,290),(1050,300),(1030,300)]), ('g',[(1042,284),(1060,278),(1072,292),(1060,305),(1050,300),(1050,290)])],
 [('g',[(1065,268),(1085,265),(1092,275),(1078,280)]), ('w',[(1060,278),(1078,280),(1090,276),(1088,293),(1062,296)])],
 [('g',[(1100,265),(1115,262),(1125,268),(1110,272)]), ('w',[(1098,270),(1110,272),(1125,270),(1125,285),(1100,285)])],
 [('p',[(980,309),(1008,307),(1012,320),(982,323)]), ('g',[(978,323),(1012,320),(1025,330),(980,333)]), ('w',[(980,333),(1025,330),(1025,344),(982,346)])],
 [('p',[(1090,322),(1108,318),(1115,328),(1095,332)]), ('g',[(1072,333),(1095,332),(1115,328),(1112,345),(1072,345)]), ('w',[(1072,345),(1112,345),(1110,353),(1075,355)])],
 [('g',[(1112,320),(1135,318),(1140,328),(1115,330)]), ('w',[(1115,330),(1140,328),(1138,345),(1115,345)])],
 [('w',[(1155,272),(1170,268),(1172,288),(1157,288)]), ('p',[(1170,268),(1185,270),(1188,290),(1172,288)])],
 [('p',[(1205,272),(1225,270),(1235,282),(1215,288)]), ('g',[(1200,280),(1215,288),(1212,292),(1200,290)])],
 [('g',[(1150,300),(1170,292),(1195,295),(1200,312),(1160,318)]), ('p',[(1145,308),(1160,305),(1165,318),(1148,320)]), ('w',[(1165,312),(1198,312),(1198,322),(1168,322)])],
 [('p',[(1245,322),(1280,318),(1290,332),(1255,335)]), ('w',[(1230,337),(1255,335),(1275,340),(1275,352),(1232,352)]), ('g',[(1275,335),(1290,332),(1290,345),(1275,350)])],
 [('p',[(1300,292),(1322,288),(1325,298),(1305,300)]), ('g',[(1290,290),(1300,292),(1305,300),(1292,300)])],
 [('p',[(1295,308),(1312,305),(1315,318),(1300,320)]), ('w',[(1312,305),(1325,305),(1325,318),(1315,318)])],
 [('g',[(1290,342),(1305,340),(1308,352),(1292,355)])],
 [('g',[(1020,362),(1040,357),(1045,368),(1022,375)]), ('p',[(1022,375),(1045,368),(1058,372),(1055,380),(1025,382)])],
 [('p',[(1058,360),(1078,355),(1085,365),(1062,368)]), ('w',[(1062,368),(1085,365),(1095,370),(1092,380),(1065,380)])],
 [('p',[(1030,383),(1048,380),(1055,393),(1035,397)]), ('w',[(1048,380),(1062,380),(1062,395),(1055,395)])],
 [('p',[(1005,398),(1025,396),(1030,410),(1008,413)]), ('w',[(990,400),(1005,398),(1008,413),(992,415)])],
 [('g',[(975,408),(1000,405),(1005,420),(980,425)]), ('p',[(978,420),(992,418),(995,430),(982,432)]), ('w',[(995,415),(1005,415),(1005,430),(995,430)])],
 [('w',[(1100,378),(1118,376),(1120,386),(1102,388)])],
 [('g',[(1175,372),(1200,370),(1215,386),(1185,388)]), ('p',[(1200,370),(1230,368),(1240,382),(1215,386)]), ('w',[(1215,386),(1240,382),(1240,390),(1220,392)])],
 [('p',[(1165,390),(1190,388),(1200,405),(1172,408)]), ('g',[(1172,408),(1200,405),(1192,418),(1175,418)]), ('w',[(1170,418),(1190,416),(1190,427),(1172,428)])],
 [('g',[(850,265),(870,262),(880,272),(858,275)]), ('p',[(848,278),(875,275),(880,290),(852,292)])],
 [('g',[(845,305),(862,300),(870,312),(850,315)]), ('p',[(862,300),(880,295),(890,312),(870,312)]), ('w',[(850,315),(870,312),(890,312),(888,325),(852,325)])],
 [('g',[(915,338),(945,335),(960,345),(925,350)]), ('w',[(920,350),(945,345),(960,350),(958,365),(925,365)])],
 [('g',[(860,370),(890,362),(905,370),(870,378)]), ('p',[(862,378),(880,375),(888,388),(865,390)]), ('w',[(880,375),(905,372),(905,392),(888,392)])],
 [('g',[(908,415),(932,412),(940,420),(912,423)]), ('w',[(910,423),(940,420),(940,435),(912,437)])],
]}.get(sys.argv[5] if len(sys.argv) > 5 else 'herd2', [])
# domy w oddali - za małe i za szare, żeby je wykryć kolorem; miejsca odczytane ze zrzutu: (x, y, szerokość, dach p / g)
FAR_HOUSES = {'herd2': [(368, 115, 24, 'g'), (387, 120, 14, 'g'), (415, 126, 24, 'g'), (485, 125, 10, 'p'), (530, 126, 15, 'g'),
                        (565, 133, 30, 'g'), (588, 133, 14, 'p'), (608, 131, 18, 'p'), (637, 128, 21, 'g')]}.get(
    sys.argv[5] if len(sys.argv) > 5 else 'herd2', [])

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
vz_tree = clean(vz & trees & (dark > 0.68) & (tex > 0.03), 3, 2, 900)   # przy domach koronami tylko wyraźne, ciemne drzewa
trees &= ~vz | vz_tree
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
# korony nieregularne (obrys z losowych harmonicznych + drobne „kłaczki” liści) i zlewające się: wspólny obrys całej kępy,
# granice między koronami tylko przerywane i tylko po stronie cienia - jak kępy listowia na rycinie
rs = np.random.RandomState(7)
clab = np.zeros((h, w), np.int32); cshade = np.zeros((h, w), np.float32)
for i in np.argsort(cy):
    if area[i] < 12 or not np.isfinite(cy[i]): continue
    rad = np.sqrt(area[i] / np.pi) * 1.18
    px, py = cx[i], cy[i]
    R = int(rad * 1.6) + 3
    y0, y1 = max(0, int(py) - R), min(h, int(py) + R); x0, x1 = max(0, int(px) - R), min(w, int(px) + R)
    ly, lx = np.mgrid[y0:y1, x0:x1]
    th_ = np.arctan2((ly - py) / 0.9, lx - px); rr_ = np.hypot(lx - px, (ly - py) / 0.9)
    rb = np.ones_like(th_)
    for k, amp in ((2, 0.13), (3, 0.10), (5, 0.07)):                 # nieregularny zarys korony
        rb += amp * rs.uniform(0.5, 1.0) * np.cos(k * th_ + rs.uniform(0, 2 * np.pi))
    nl = int(np.clip(rad / 2.2, 7, 16))                               # kłaczki liści na brzegu
    rb += 0.05 * np.abs(np.cos(nl / 2 * th_ + rs.uniform(0, np.pi)))
    m = rr_ < rad * 0.82 * rb
    m &= trees_d[y0:y1, x0:x1] & ~built_d[y0:y1, x0:x1]
    m = ndi.binary_fill_holes(m)
    if not m.any(): continue
    lit = (lx - px) / rad * 0.45 + (ly - py) / rad * 0.9 + 0.12 * np.cos(3 * th_ + i)   # cień też nieregularny
    thr = 0.75 - 1.3 * mdark[i]
    dd = (lx - ly) * 0.7071
    pp = 3.2 + 1.8 * land_t[int(py), int(px)] + min(rad / 12, 2.5)
    hl = (np.abs(((dd / pp) % 1) - 0.5) * pp) < 0.75
    clab[y0:y1, x0:x1][m] = i + 1
    cshade[y0:y1, x0:x1][m] = ((lit > thr) & hl)[m] * 0.7
cu = (ndi.gaussian_filter((clab > 0).astype(np.float32), 1.0) > 0.5) & (trees_d & ~built_d)
holes = ndi.binary_fill_holes(cu) & ~cu
lab_, n_ = ndi.label(holes); hs_ = ndi.sum(holes, lab_, range(1, n_ + 1))
cu |= np.isin(lab_, 1 + np.where(hs_ < 300)[0])                     # bez drobnych dziurek w koronach
clab = np.where(cu, ndi.grey_dilation(clab, size=3) * (clab == 0) + clab, 0)
ew = np.where(land_t > 0.6, 4, np.where(land_t > 0.35, 3, 2))       # grubszy obrys bliżej widza
outer = np.zeros((h, w), bool)
for it in (2, 3, 4):
    outer |= (ew == it) & cu & ~ndi.binary_erosion(cu, iterations=it)
bnd_ = segmentation.find_boundaries(clab, mode='thick') & cu & ~outer   # granice między koronami
bnd_ = ndi.binary_dilation(bnd_, iterations=1, mask=(land_t > 0.45) & cu) | bnd_
brk = ndi.gaussian_filter(np.random.RandomState(5).randn(h, w), 2.5) > (0.25 - 0.45 * land_t)   # przerwy: kępy się zlewają (w dali bardziej)
inner = bnd_ & brk
ink[cu] = cshade[cu]
ink = np.maximum(ink, outer * 0.95)
ink = np.maximum(ink, inner * 0.75)

# strefa zabudowy: zdjęcie dzielone na płaszczyzny (felzenszwalb) - ściana, połać dachu, uliczka, ogródek - każda
# płaszczyzna płaskim tonem kreskowania, granice o wyraźnym kontraście obrysowane. Tak domy i drogi mają kształty ze zdjęcia.
# Fasady (jasne, nie różowe i nie łupkowe płaszczyzny) zawsze białe; bryły domów z grubym obrysem.
mainroad = clean(paved & ~far, 0, 0, 4000)                          # duże ciągłe jasne płaty = główna droga, rondo
farbox = np.zeros((h, w), bool)                                     # domy w oddali: małe okna z listy FAR_HOUSES
for fx, fy, fw_, _ in FAR_HOUSES:
    farbox[int((fy - fw_ * 0.55) * S):int((fy + fw_ * 0.5) * S), int((fx - fw_ * 0.65) * S):int((fx + fw_ * 0.65) * S)] = True
vzz = (vz & ~corridor) | farbox
hmask = np.zeros((h, w), bool)
ys_, xs_ = np.where(vzz)
if len(ys_):
    by0, by1, bx0, bx1 = ys_.min(), ys_.max() + 1, xs_.min(), xs_.max() + 1
    seg = np.zeros((h, w), np.int32)
    seg[by0:by1, bx0:bx1] = segmentation.felzenszwalb(sm[by0:by1, bx0:bx1], scale=60, sigma=0.7, min_size=30) + 1
    seg[~vzz] = 0
    sid = np.arange(seg.max() + 1)
    mL = ndi.mean(Ls, seg, sid); mS = ndi.mean(sat, seg, sid); mH = ndi.median(hue, seg, sid)
    mL_, mS_, mH_ = mL[seg], mS[seg], mH[seg]
    isveg = (mH_ > 0.13) & (mH_ < 0.5) & (mS_ > 0.17) & ~built
    isveg &= ~vz_tree
    tone = np.clip((0.70 - mL_) / 0.40, 0, 1)                     # 0 = biel, 1 = cień
    pink = ((mH_ > 0.9) | (mH_ < 0.08)) & (mS_ > 0.2) & ~isveg     # połacie w słońcu (różowe dachówki)
    purple = (mH_ > 0.55) & (mH_ < 0.88) & (mS_ > 0.08) & ~isveg   # łupek / szare połacie
    tone = np.where(pink, np.clip(tone, 0.35, 0.6), tone)
    facade = ~isveg & ~pink & ~purple & (mL_ > 0.56) & (mS_ < 0.30)   # ściany: zawsze białe
    tone = np.where(facade, 0, tone)
    pv_ = 4.0 + 1.5 * land_t
    roofl = hatch(60, pv_ * 0.85, tone * 1.6) * 0.75               # połacie, drogi w cieniu: kreska 60°
    deep = hatch(-30, pv_ * 0.85, np.clip(tone - 0.55, 0, 1) * 2.6) * 0.7
    grass = hatch(8, pv_ * 1.4, np.clip(tone - 0.25, 0, 1) * 1.2) * 0.4   # ogródki: rzadkie poziome pasy, jasne trawniki puste
    vink = np.where(isveg, np.maximum(grass, deep * 0.8), np.maximum(roofl, deep))
    bnd = segmentation.find_boundaries(seg, mode='inner') & vzz
    Lmx = ndi.maximum_filter(mL_, 3); Lmn = ndi.minimum_filter(np.where(vzz, mL_, 9), 3)
    vmx = ndi.maximum_filter(isveg.astype(np.uint8), 3) != ndi.minimum_filter(isveg.astype(np.uint8), 3)
    bnd &= (((Lmx - Lmn) > 0.07) & ~isveg) | vmx
    vink = np.maximum(vink, bnd * 0.85)
    gz = (vzz & ~vz_tree & ~farbox) | (farbox & ~isveg)          # w oddali tylko same domy, tło dali zostaje
    ink[gz] = vink[gz]
    hmask = vzz & ~isveg & ~vz_tree & (mL_ > 0.3) & ~(farbox & isveg)   # bryły domów - do obrysu niżej
built &= ~vz
mr = smooth_mask(mainroad & ~corridor, 2.0)               # główna droga i rondo: czysty pas z krawędzią
ink[mr] = 0
ink = np.maximum(ink, hatch(-20, 8.0, 0.5) * mr * 0.2)
ink = np.maximum(ink, outline(mr, 1.5, 0.9))
ink = np.maximum(ink, outline(clean(hmask, 1, 1, 60), 1.6, 0.9))   # bryły domów
# domy odrysowane ręcznie: czyste wielokąty ścian i połaci, cienkie krawędzie między nimi, gruba sylweta całego domu
th_all = np.zeros((h, w), np.uint8)
th = {k: np.zeros((h, w), np.uint8) for k in 'wpg'}
th_e = np.zeros((h * 4, w * 4), np.uint8); th_o = np.zeros((h * 4, w * 4), np.uint8)
for hs in TRACED_HOUSES:
    one = np.zeros((h, w), np.uint8)
    for k, poly in hs:
        P = np.array(poly, np.float32) * S
        cv2.fillPoly(th[k], [np.round(P).astype(np.int32)], 1); cv2.fillPoly(one, [np.round(P).astype(np.int32)], 1)
        cv2.polylines(th_e, [np.round(P * 4).astype(np.int32)], True, 255, thickness=4, lineType=cv2.LINE_AA)
    one = ndi.binary_closing(one, iterations=2).astype(np.uint8)
    for c in cv2.findContours(one, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]:
        cv2.polylines(th_o, [c * 4], True, 255, thickness=10, lineType=cv2.LINE_AA)
    th_all |= one
if TRACED_HOUSES:
    thm = th_all.astype(bool)
    ink[ndi.binary_dilation(thm, iterations=2)] = 0
    tw, tp, tg = th['w'].astype(bool), th['p'].astype(bool) & ~th['w'].astype(bool), th['g'].astype(bool) & ~th['w'].astype(bool)
    tp &= ~tg
    ink = np.maximum(ink, hatch(60, 3.2, 0.7) * tp * 0.6)
    ink = np.maximum(ink, hatch(-60, 2.8, 1.1) * tg * 0.8)
    dn = lambda a: cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    ink = np.maximum(ink, np.maximum(dn(th_e) * 0.75, dn(th_o) * 1.0))
house_d = (farbox & ndi.binary_dilation(hmask, iterations=2)) | ndi.binary_dilation(th_all.astype(bool), iterations=3)
glyph_ink = ink.copy()                                   # domy w oddali odświeżone na końcu (bez kresek tła dali)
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
edge = np.clip((-D - 0.010) / 0.02, 0, 1) * land * np.maximum((near_built & ~trees) | far, hmask * 0.3)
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
