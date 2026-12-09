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
    korony bliżej widza większe (dół ok. 4x, z przodu bez prześwitów), nieregularne i zlewające się w kępy. (Znaki domów zamiast płaszczyzn - odrzucone, 2026-12-08.)
Paleta strony: papier #F4F4F3, tusz Night #1B1B1B (rozjaśniony).

Użycie: python3 -I map-engrave-v2.py <zrzut> <wynik.png|jpg> [prostokąty do wymazania "x0,y0,x1,y1;..."] [skala wyjścia=1]
Wynik ma rozmiar zrzutu x skala (liczone wewnętrznie w 2x). Linia kolejowa (RAIL) jest wpisana dla Herd v2 - przy innym
zrzucie zmień albo wyczyść listę.
Herd v2:
  python3 -I map-engrave-v2.py herd2.jpg out.png "752,448,812,490;522,628,550,655;650,643,676,670;1008,650,1130,680"
Herd v3 (bliższe ujęcie, 2000 x 883):
  python3 -I map-engrave-v2.py herd3.webp out.png "908,700,952,757;945,733,986,754" 1 herd3
Słoneczny Stwór v2 (Łąki Golędzinowskie, zrzut 2000 x 1296, 2026-12-09) - woda z maski, sucha łąka, cienie samotnych drzew,
słupy energetyczne kreską, wygląd jak po retuszu Piotra (preset + EXTRA['sloneczny2']); zrzut w content/mapy/masks/sloneczny2-src.jpg:
  python3 -I map-engrave-v2.py ../content/mapy/masks/sloneczny2-src.jpg out.png "" 1 sloneczny2
Kłos (pogranicze, Bug, 2026-12-09) - najpierw baza 3D z płaskiej mapy (map-pseudo3d.py), potem rycina:
  python3 -I map-pseudo3d.py ../content/mapy/masks/klos-src.jpg base.png ../content/mapy/masks/klos-water.png
  python3 -I map-engrave-v2.py base.png out.png "" 1 klos
Pełzacze (?) (góry, 2026-12-09) - baza z map-pseudo3d.py (profil gory), Piotr dopracował ją u siebie (pelzacze-base-3d.jpg):
  python3 -I map-engrave-v2.py ../content/mapy/masks/pelzacze-base-3d.jpg out.png "" 1 pelzacze [nofocus]
Wymaga: numpy, scipy, opencv-python-headless, scikit-image, pillow.
"""
import sys
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from skimage import color, segmentation, feature
import os

# linie kolejowe (środek korytarza, piksele zrzutu); odcinki pod lasem też - zasłonią je korony
# preset = 5. argument: (linie, mnożnik szerokości torów, wiadukt drogowy nad torami (oś, szerokość, ściana czołowa) albo None,
#                       uliczki)
# Pełzacze (?): polna droga przez halę (odczytana z grafiki Piotra i dociągnięta do jasnej linii), szersza bliżej widza
ROADS_PELZACZE = [([(0, 1243), (41, 1225), (58, 1219), (76, 1212), (92, 1205), (109, 1196), (125, 1187), (142, 1180), (160, 1175), (178, 1171), (196, 1166), (213, 1159), (230, 1151), (246, 1143), (264, 1137), (281, 1130), (298, 1124), (315, 1117), (333, 1111), (350, 1104), (367, 1098), (385, 1092), (403, 1086), (420, 1078), (436, 1071), (453, 1063), (470, 1055), (487, 1048), (503, 1040), (520, 1032), (537, 1023), (553, 1016), (571, 1009), (588, 1003), (605, 995), (620, 985), (636, 976), (653, 967), (670, 960), (687, 954), (704, 947), (720, 937), (736, 928), (753, 920), (769, 911), (786, 903), (802, 895)], 6.0),
                  ([(802, 895), (819, 887), (835, 878), (852, 870), (868, 862), (884, 853), (901, 845), (918, 838), (935, 831), (952, 825), (970, 819), (987, 813), (1005, 807), (1023, 801), (1040, 795), (1057, 788), (1074, 781), (1090, 773), (1107, 766), (1125, 760), (1143, 756), (1161, 752), (1179, 747), (1197, 742), (1214, 738), (1232, 732), (1250, 726), (1266, 716), (1282, 705), (1299, 698), (1317, 694), (1335, 690), (1353, 687), (1371, 684), (1389, 680), (1406, 675), (1423, 669), (1441, 665), (1459, 660), (1477, 655), (1496, 648), (1514, 639), (1530, 629), (1541, 623)], 4.0)]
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
    # Słoneczny Stwór v2 - Łąki Golędzinowskie, Warszawa (2026-12-09): bez torów, uliczek i wiaduktu w presecie
    'sloneczny2': ([], 1.0, None, []),
    # Kłos - pogranicze polsko-białoruskie, Bug (2026-12-09): baza z map-pseudo3d.py, bez torów i uliczek
    # wydeptane ścieżki i polne drogi na łące (lewy dół kadru), odczytane ze zrzutu i dociągnięte do jasnej linii (2026-12-09):
    # A prosta droga przez łąkę, B droga wzdłuż lasu nad rzeką, C podwójny ślad, D łuk przy kępie, E ślad dochodzący do B
    # Pełzacze (?) - góry, hala z drogą (2026-12-09): baza z map-pseudo3d.py (profil gory) w wersji Piotra, bez torów i uliczek
    'pelzacze': ([], 1.0, None, ROADS_PELZACZE),
    'klos': ([], 1.0, None, [([(0, 801), (18, 796), (35, 790), (53, 786), (72, 784), (90, 780), (107, 773), (125, 769), (143, 765), (162, 761), (180, 758), (199, 754), (217, 751), (236, 747), (254, 743), (272, 740), (290, 737), (309, 734), (327, 730), (345, 727), (364, 725), (382, 722), (400, 718), (418, 716), (436, 715), (454, 714), (472, 711), (490, 708), (508, 706), (526, 705), (545, 703), (563, 698), (582, 693), (600, 688), (617, 682), (635, 678), (653, 676), (671, 673), (688, 669), (707, 665), (725, 662), (744, 659), (763, 656), (782, 653), (801, 648), (819, 645), (838, 641), (857, 638), (876, 635), (895, 631), (914, 627), (932, 624), (951, 620), (970, 616), (988, 612), (1007, 608), (1026, 604), (1045, 599), (1064, 594), (1070, 592)], 5.0),
([(349, 1284), (367, 1281), (386, 1280), (404, 1279), (423, 1277), (441, 1274), (459, 1271), (477, 1268), (495, 1264), (513, 1260), (531, 1256), (549, 1251), (567, 1246), (585, 1241), (602, 1235), (620, 1228), (638, 1223), (656, 1219), (674, 1212), (691, 1206), (709, 1198), (726, 1191), (744, 1184), (761, 1175), (777, 1165), (793, 1155), (809, 1145), (825, 1134), (840, 1121), (855, 1109), (868, 1097), (881, 1084), (894, 1071), (906, 1061), (919, 1048), (931, 1034), (943, 1019), (954, 1004), (965, 989), (979, 976), (992, 962), (1002, 946), (1011, 930), (1021, 913), (1030, 897), (1040, 882), (1053, 868), (1064, 854), (1076, 840), (1086, 824), (1094, 808), (1101, 791), (1108, 774), (1113, 756), (1122, 740), (1133, 726), (1144, 711), (1154, 696), (1162, 679), (1171, 663), (1180, 646), (1188, 630), (1196, 613), (1205, 596), (1211, 585)], 7.0),
([(977, 890), (974, 871), (972, 852), (972, 834), (972, 816), (970, 798), (969, 780), (974, 762), (981, 744), (984, 726), (985, 708), (985, 689), (986, 670), (979, 651), (972, 632), (963, 613), (950, 600), (937, 588), (937, 588)], 4.0),
([(633, 655), (646, 641), (657, 627), (672, 613), (688, 599), (708, 592), (727, 586), (746, 580), (764, 578), (783, 578), (801, 575), (801, 575)], 3.5),
([(575, 1041), (593, 1040), (611, 1044), (629, 1048), (648, 1050), (666, 1049), (685, 1049), (703, 1052), (722, 1055), (740, 1057), (758, 1062), (775, 1066), (794, 1069), (811, 1074), (829, 1079), (848, 1081), (860, 1084)], 4.0),
# słabe wydeptane ścieżki na łące (lewy dół), dosunięte do grzbietów jasności
([(0, 913), (19, 912), (38, 913), (56, 914), (75, 914), (94, 914), (112, 913), (131, 914), (150, 914), (169, 910), (188, 910), (206, 913), (225, 911), (244, 911), (263, 915), (281, 920), (300, 923), (318, 924), (336, 927), (354, 929), (372, 931), (390, 933), (408, 934), (420, 935)], 2.5),
([(180, 924), (198, 928), (216, 929), (234, 928), (252, 930), (270, 933), (288, 932), (306, 932), (324, 933), (342, 933), (360, 934), (378, 937), (396, 939), (414, 937), (432, 936), (451, 937), (470, 938), (488, 939), (507, 940), (525, 941), (544, 942), (562, 947), (580, 949), (598, 946), (616, 944), (634, 948), (652, 953), (670, 955), (688, 954), (706, 955), (725, 954), (744, 953), (762, 956), (780, 963), (798, 968), (816, 969), (835, 971), (853, 974), (860, 974)], 2.5),
([(1, 963), (17, 953), (34, 945), (51, 938), (68, 933), (86, 929), (104, 923), (121, 917), (137, 909), (154, 902), (172, 897), (189, 890), (206, 881), (224, 875), (242, 871), (262, 868), (281, 862), (281, 862)], 2.5),
([(200, 1048), (219, 1049), (238, 1051), (256, 1053), (275, 1053), (294, 1050), (312, 1049), (330, 1053), (348, 1054), (366, 1053), (384, 1054), (402, 1054), (420, 1053), (439, 1052), (458, 1054), (476, 1054), (495, 1051), (513, 1048), (532, 1046), (550, 1047), (569, 1047), (576, 1047)], 2.5),
([(200, 930), (197, 950), (194, 970), (193, 990), (194, 1010), (196, 1030), (196, 1050), (196, 1050)], 2.5)]),
}
RAIL, RAIL_W, BRIDGE_Y, ROADS = PRESETS[sys.argv[5] if len(sys.argv) > 5 else 'herd2']
# ręcznie odrysowane domy (wielokąty ścian i połaci) - mechanizm zostaje, lista pusta: Piotr odrzucił (2026-12-08)
TRACED_HOUSES = []
# domy w oddali - za małe i za szare, żeby je wykryć kolorem; miejsca odczytane ze zrzutu: (x, y, szerokość, dach p / g)
FAR_HOUSES = {'herd2': [(368, 115, 24, 'g'), (387, 120, 14, 'g'), (415, 126, 24, 'g'), (485, 125, 10, 'p'), (530, 126, 15, 'g'),
                        (565, 133, 30, 'g'), (588, 133, 14, 'p'), (608, 131, 18, 'p'), (637, 128, 21, 'g')]}.get(
    sys.argv[5] if len(sys.argv) > 5 else 'herd2', [])

# dodatki per preset (Słoneczny Stwór v2, 2026-12-09): maska wody, sucha łąka, słupy energetyczne, wygląd po retuszu Piotra
# słup: (x, y podstawy, y wierzchołka, pół szerokości u podstawy, [(y poprzeczki, pół długości), ...]) w px zrzutu
EXTRA = {'sloneczny2': dict(water='sloneczny2-water.png', meadow=True, look=True, sky_raw=True, skyline=True, focus=True, field_angle=-40, meadow_line=((370, 290), (920, 1296)), pylons=[
    (495, 1225, 1022, 20, [(1030, 58), (1060, 62), (1090, 56)]),
    (715, 1220, 1012, 20, [(1020, 56), (1046, 60), (1072, 55)]),
    (385, 680, 557, 9, [(565, 24), (585, 26)]),
    (498, 665, 547, 9, [(555, 24), (575, 26)]),
    (345, 482, 398, 6, [(405, 14), (419, 15)]),
]),
    # pasmo gór w tle jako las z koron (jak daleki las Kłosa, ale ciemniejszy i z rzeźbą zboczy); wzgórze pod linią Piotra jaśniejsze
    'pelzacze': dict(sky_mask='pelzacze-sky.png', trees_mask='pelzacze-trees.png', shadow_mask='pelzacze-shadow.png', farforest='pelzacze-mount.png',
                     ff_gap=0, ff_rad=(9.0, 9.0), ff_tmin=0.30, ff_ink=0.85, ff_relief=2.5, ff_basefade=90, bare='pelzacze-bare.png', rock='pelzacze-rock.png',
                     depthforest=dict(mask='pelzacze-mount.png', span=650, gamma=1.15, k=1.25, field=0.45, tone0=0.18, close=6), look=True, sky_raw=True, focus=True),
    'klos': dict(water='klos-water-full.png', trees_mask='klos-trees.png', shadow_mask='klos-shadow.png', river_full=True, farforest='klos-farforest.png', midforest=(150, 470, 620), look=True, sky_raw=True, focus=True),
}.get(sys.argv[5] if len(sys.argv) > 5 else 'herd2', {})
if 'nofocus' in sys.argv[6:]:                                       # wariant bez znikania ku brzegom (6. argument: nofocus)
    EXTRA = dict(EXTRA, focus=False)
PYL = EXTRA.get('pylons', [])

src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
H0, W0, _ = src.shape
OUT_SCALE = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
# balans bieli: zrzut 3D Google ma niebieski odcień (szare drogi wychodzą niebieskie)
src_raw = np.clip(src, 0, 255).astype(np.uint8)
src = np.clip(src * np.array([1.08, 1.0, 0.86], np.float32), 0, 255).astype(np.uint8)
mask = np.zeros((H0, W0), np.uint8)
if len(sys.argv) > 3 and sys.argv[3]:
    for r_ in sys.argv[3].split(';'):
        x0, y0, x1, y1 = (int(v) for v in r_.split(','))
        mask[y0:y1, x0:x1] = 255
for px_, by_, ty_, bw_, arms_ in PYL:                                 # słupy: wymazane ze zdjęcia, rysowane kreską na końcu
    cv2.fillPoly(mask, [np.array([(px_ - bw_ - 5, by_), (px_ + bw_ + 5, by_), (px_ + 5, ty_ - 4), (px_ - 5, ty_ - 4)], np.int32)], 255)
    for ay_, al_ in arms_:
        cv2.rectangle(mask, (px_ - al_ - 4, ay_ - 4), (px_ + al_ + 4, ay_ + 6), 255, -1)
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
if EXTRA.get('sky_raw'):                                             # niebo na surowych kolorach (balans bieli zabiera błękit przy horyzoncie)
    _rw = cv2.resize(src_raw, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    skyc = (_rw[..., 2] > _rw[..., 0] + 4) & (Ls > 0.72) & (tex < 0.02)
else:
    skyc = (b > r) & (Ls > 0.72) & (tex < 0.02)
lab_, _ = ndi.label(skyc)
sky = np.isin(lab_, np.unique(lab_[0][lab_[0] > 0]))
sky = ndi.binary_closing(sky, iterations=3)
if EXTRA.get('sky_mask'):                                            # niebo z maski (ciemny błękit gór - progi jasności go nie łapią)
    sky = cv2.resize(np.asarray(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'mapy', 'masks', EXTRA['sky_mask'])).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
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
if EXTRA.get('trees_mask'):                                          # baza z map-pseudo3d.py: bez zabudowy (różowe pola to nie dachy)
    slate[:] = False; redroof[:] = False
slate = clean(slate, 1, 1, 40)
lab_, n_ = ndi.label(slate)                                         # całe połacie łupku, które stykają się ze ścianą / drogą
touch = ndi.maximum(ndi.binary_dilation(paved | redroof, iterations=3), lab_, range(1, n_ + 1))
szs = ndi.sum(slate, lab_, range(1, n_ + 1))
slate = np.isin(lab_, 1 + np.where((touch > 0) & (szs < 20000))[0])
paved &= ~slate; redroof &= ~paved
import os
_mdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'mapy', 'masks')
wat = np.zeros((h, w), bool)
if EXTRA.get('water'):                                               # woda z maski (floodFill po pyrMeanShift od punktów na rzece)
    wat = cv2.resize(np.asarray(Image.open(os.path.join(_mdir, EXTRA['water'])).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
    wat = smooth_w = ndi.gaussian_filter(wat.astype(np.float32), 2) > 0.5
    wat &= land
    paved &= ~wat; slate &= ~wat; redroof &= ~wat
if EXTRA.get('meadow'):                                              # jasna betonowa ścieżka na wale (beżowa, nasycenie > 0,2)
    paved |= clean(land & ~wat & (sat < 0.30) & (Ls > 0.86) & (tex < 0.05), 1, 2, 400)
built = paved | slate | redroof
veg = land & ~built & ~wat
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
if EXTRA.get('meadow'):                                             # sucha, skoszona łąka (słomkowa) i zielony wał: pola
    dry = (hue > 0.06) & (hue < 0.17) & (sat > 0.20) & (Ls > 0.48)
    levee = (hue > 0.15) & (hue < 0.33) & (sat > 0.22) & (Ls > 0.50) & (tex < 0.05)
    mz = np.ones((h, w), bool)
    if EXTRA.get('meadow_line'):                                     # łąka i wał tylko na prawo od tej linii (mur wału)
        (ax_, ay_), (bx_, by_) = EXTRA['meadow_line']
        mz = (xx / S) > ax_ + (bx_ - ax_) * ((yy / S) - ay_) / (by_ - ay_) - 6
    field |= clean(veg & (dry | levee) & mz, 2, 3, 400)
trees = clean(veg & ~field, 2, 2, 60)
mshadow = np.zeros((h, w), bool)
if EXTRA.get('meadow'):                                             # samotne drzewa na łące: dolna część ciemnej plamy = cień rzucony
    lab_, n_ = ndi.label(trees)
    ring = ndi.binary_dilation(trees, iterations=6) & ~trees
    fr = ndi.mean(field, lab_ * 0 + ndi.grey_dilation(lab_, size=13) * ring, range(1, n_ + 1)) if n_ else []
    sz = ndi.sum(trees, lab_, range(1, n_ + 1))
    lone = np.isin(lab_, 1 + np.where((np.asarray(fr) > 0.6) & (sz < 60000))[0])
    sl_ = ndi.find_objects(lab_)
    for i_, slc in enumerate(sl_):
        if slc is None or not lone[slc].any(): continue
        one = (lab_[slc] == i_ + 1)
        ys_, xs_ = np.where(one); y0_, y1_ = ys_.min(), ys_.max() + 1
        ly_ = np.arange(slc[0].start, slc[0].stop)[:, None] - slc[0].start
        lx_ = np.arange(slc[1].start, slc[1].stop)[None, :] - slc[1].start
        sh_ = one & ((ly_ - y0_) - 0.35 * (lx_ - xs_.mean()) > 0.55 * (y1_ - y0_)) & (Ls[slc] < 0.32)
        mshadow[slc] |= sh_
    mshadow = clean(mshadow & mz, 1, 1, 20)
    trees &= ~mshadow
if EXTRA.get('trees_mask'):                                          # klasy wprost z bazy 3D: drzewa i cienie z map-pseudo3d.py
    _ld = lambda fn: cv2.resize(np.asarray(Image.open(os.path.join(_mdir, fn)).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
    trees = _ld(EXTRA['trees_mask']) & land & ~wat
    field = veg & ~trees
    mshadow = _ld(EXTRA['shadow_mask']) & field
    mshadow = clean(mshadow, 1, 1, 20)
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
ink = np.maximum(ink, hatch(EXTRA.get('field_angle', 8), per * 1.3, 0.25 + dark * 0.8) * field * 0.5)
if mshadow.any():                                                    # cienie rzucone drzew na łące: gęsta kreska, bez obrysu
    ink = np.maximum(ink, hatch(-40, 3.0, 1.0) * ndi.gaussian_filter(mshadow.astype(np.float32), 1.2) * 0.8)
ink = np.maximum(ink, segmentation.find_boundaries(field, mode='inner') * 0.55)
if wat.any():                                                        # woda: poziome kreski przerywane, gęstsze ku horyzontowi
    pw = 10.0 + 12.0 * land_t                                        # rzadziej i jaśniej (prośby Piotra: jaśniejsze tło rzeki)
    wl = np.clip(0.75 - np.abs(((yy / pw) % 1) - 0.5) * pw, 0, 1)
    wn = ndi.gaussian_filter(np.random.RandomState(11).randn(h, w), (1.0, 14))
    wl *= np.clip((wn + 0.15 + 0.5 * dark) * 4, 0, 1)
    ink[wat] = (wl * (0.22 + 0.12 * dark))[wat]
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
# obszar lasu „jak pierwszy plan” (zaznaczony przez Piotra): korony prawie tak duże jak z przodu, tylko odrobinę mniejsze
# i odrobinę cieńszą kreską ku tyłowi; ct = „odległość” używana tylko do koron
FOREST = {'herd2': 'herd2-forest.png'}.get(sys.argv[5] if len(sys.argv) > 5 else 'herd2')
import os
fpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'mapy', 'masks', FOREST) if FOREST else ''
zone = (cv2.resize(np.asarray(Image.open(fpath).convert('L')), (w, h), interpolation=cv2.INTER_NEAREST) > 127) & land if fpath and os.path.exists(fpath) else np.zeros((h, w), bool)
ct = np.where(zone, 0.75 + 0.15 * land_t, land_t)
cfar = far & ~zone
trees |= zone & land & ~built & ~vz & ~corridor & ~ndi.binary_dilation(paved, iterations=2)   # w masce lasu: las wszędzie (też jasne polany na zboczach)
grow = 1.0 + 3.2 * ct ** 1.4                    # korony bliżej widza większe: przy dolnej krawędzi ok. 4x
sig = (2.0 + 6.0 * ct) * grow
Lw = np.zeros_like(Ls)
qs = np.round(sig / 1.5) * 1.5
for q in np.unique(qs):
    band = qs == q
    Lw[band] = ndi.gaussian_filter(Ls, max(q, 1.5))[band]
md = (np.round(np.clip(sig * 1.7, 4, 64) / 3) * 3).astype(int)
peaks = np.zeros((h, w), bool)
for m in np.unique(md):
    band = md == m
    pk = feature.peak_local_max(np.where(band & trees, Lw, 0), min_distance=int(m), exclude_border=False)
    peaks[pk[:, 0], pk[:, 1]] = True
markers, _ = ndi.label(peaks & trees & ~cfar)
crowns = segmentation.watershed(-Lw, markers, mask=trees & ~cfar)
ids = np.arange(1, crowns.max() + 1)
ones = np.ones_like(Ls)
area = ndi.sum(ones, crowns, ids)
cy, cx = np.array(ndi.center_of_mass(ones, crowns, ids)).T
mdark = ndi.mean(dark, crowns, ids)
trees_d = ndi.binary_dilation(trees, iterations=3) & ~wat
front = (land_t > 0.40) | zone                                # pierwszy plan: korony domykają prześwity
trees_d |= front & ndi.binary_dilation(trees, iterations=12) & ~ndi.binary_dilation(railvis, iterations=2) & ~wat
built_d = ndi.binary_dilation((built & ~corridor & ~vz) | (vz & hcol & (rm < 0.3)), iterations=2)
# korony nieregularne (obrys z losowych harmonicznych + drobne „kłaczki” liści) i zlewające się: wspólny obrys całej kępy,
# granice między koronami tylko przerywane i tylko po stronie cienia - jak kępy listowia na rycinie
rs = np.random.RandomState(7)
clab = np.zeros((h, w), np.int32); cshade = np.zeros((h, w), np.float32)
for i in np.argsort(cy):
    if area[i] < 12 or not np.isfinite(cy[i]): continue
    rad = np.sqrt(area[i] / np.pi) * (1.18 + 0.45 * ct[int(cy[i]), int(cx[i])])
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
    pp = 3.2 + 1.8 * ct[int(py), int(px)] + min(rad / 12, 2.5)
    hl = (np.abs(((dd / pp) % 1) - 0.5) * pp) < 0.75
    clab[y0:y1, x0:x1][m] = i + 1
    cshade[y0:y1, x0:x1][m] = ((lit > thr) & hl)[m] * 0.7
cu = (ndi.gaussian_filter((clab > 0).astype(np.float32), 1.0) > 0.5) & (trees_d & ~built_d)
holes = ndi.binary_fill_holes(cu) & ~cu
lab_, n_ = ndi.label(holes); hs_ = ndi.sum(holes, lab_, range(1, n_ + 1))
cu |= np.isin(lab_, 1 + np.where(hs_ < 300)[0])                     # bez drobnych dziurek w koronach
cu |= ndi.binary_closing(cu, iterations=5) & front & trees_d & ~built_d   # z przodu prawie bez prześwitów
clab = np.where(cu & (clab == 0), ndi.grey_dilation(clab, size=11), clab)
clab = np.where(cu, ndi.grey_dilation(clab, size=3) * (clab == 0) + clab, 0)
# obrys koron o płynnie zmiennej grubości (z odległości od brzegu, z antyaliasingiem): przód ok. 4 px, ku tyłowi płynnie cieńszy
lt = np.where(zone, land_t, ct)
wid = 2.2 + 1.9 * lt                                                # grubość obrysu zewnętrznego (px przy 2x)
dist_in = ndi.distance_transform_edt(cu)
outer = np.clip(wid - dist_in + 0.5, 0, 1) * cu
bl = segmentation.find_boundaries(clab, mode='inner') & cu & (dist_in > wid)   # granice między koronami
dB = ndi.distance_transform_edt(~bl)
inner = np.clip(wid * 0.42 - dB + 0.5, 0, 1) * cu * (dist_in > wid * 0.6)
nz = ndi.gaussian_filter(np.random.RandomState(5).randn(h, w), 2.5)
inner *= np.clip((nz - (0.25 - 0.45 * ct)) * 5, 0, 1)                # przerwy z miękkimi końcami: kępy się zlewają
# ton koron łączy się z krajobrazem: im dalej, tym więcej tonalnego kreskowania ze zdjęcia w koronie (jak las w dali)
far_tone = hatch(52, per, np.clip((dark - 0.32) * 0.55 * per, 0, None)) * 0.38 * np.clip((0.65 - lt) / 0.65, 0, 1) ** 1.3
ink[cu] = np.maximum(cshade, far_tone)[cu]
ow = np.where(zone, 0.82 + 0.13 * lt, 0.95)                          # obrys płynnie jaśniejszy ku tyłowi
ink = np.maximum(ink, outer * ow)
ink = np.maximum(ink, inner * 0.85 * ow / 0.95)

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
ink = np.maximum(ink, edge * 0.6 * ~(cu & zone))          # w lesie z maski bez kropek na koronach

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
ink = np.maximum(ink, np.clip((-D2 - 0.008) / 0.02, 0, 1) * land * (1 - land_t) ** 3 * 0.7 * ~(cu & zone))
# niebo: poziome kreski, mocniejsze przy horyzoncie; linia horyzontu
skyl = np.clip(0.9 - np.abs(((yy / 9) % 1) - 0.5) * 9, 0, 1)
ink = np.maximum(ink, skyl * sky * np.clip(1 - (hz[None, :] - yy) / (hmin * 0.9 + 1), 0, 1) * 0.35)
if EXTRA.get('skyline'):                                             # wieżowce: linia horyzontu za nimi, nie po ich szczytach
    hzb = ndi.gaussian_filter1d(ndi.maximum_filter1d(hz, 1001), 60)   # prawdziwy horyzont (niska zabudowa)
    tow = land & (yy < hzb[None, :] - 1.5)                           # to, co wystaje ponad horyzont
    ink = np.where(tow, np.maximum(hatch(0, 3.6, 0.55) * 0.35 * dark + 0.04, edge * 0.5), ink)   # elewacje: pionowa kreska
    tc = ndi.binary_dilation(tow.any(0), iterations=4)[None, :]       # kolumny z wieżowcami: tam bez linii horyzontu
    tol = outline(smooth_mask(tow, 1.0), 1.0, 0.8) * ~(tc & (yy > hzb[None, :] - 4))   # obrys bez dolnej krawędzi
    ink = np.maximum(ink, tol)
    ink = np.maximum(ink, (np.abs(yy - hzb[None, :]) < 1.6) * 0.9 * ~tow * ~tc)
    ink = np.where(tow.any(0)[None, :] & (yy > hzb[None, :] - 3) & (yy < hzb[None, :] + 7), 0, ink)   # podstawa wieżowca: biała przerwa zamiast kreski
else:
    ink = np.maximum(ink, (np.abs(yy - hz[None, :]) < 1.6) * 0.9)
ink = np.where(house_d, glyph_ink, ink)
if wat.any():                                                        # brzeg wody: czysta linia
    _wo = outline(smooth_mask(wat, 2.0) & ~cu, 1.5, 0.75)
    _wo[:, :8] = 0; _wo[:, -8:] = 0; _wo[-8:] = 0
    ink = np.maximum(ink, _wo)
if PYL:                                                              # słupy energetyczne: kratownica nad koronami
    big = np.zeros((h * 4, w * 4), np.uint8); clr = np.zeros((h * 4, w * 4), np.uint8)
    Q = S * 4
    def ln(a, b_, t):
        cv2.line(big, (int(a[0] * Q), int(a[1] * Q)), (int(b_[0] * Q), int(b_[1] * Q)), 255, t, cv2.LINE_AA)
    for px_, by_, ty_, bw_, arms_ in PYL:
        hgt = by_ - ty_; tw_ = max(bw_ * 0.22, 1.6); t = int(round(4 * (1.4 + bw_ / 14)))   # grubość w px canvasu 8x
        cv2.fillPoly(clr, [np.round(np.array([(px_ - bw_ - 2, by_), (px_ + bw_ + 2, by_), (px_ + tw_ + 2, ty_ - 2), (px_ - tw_ - 2, ty_ - 2)]) * Q).astype(np.int32)], 255)
        X = lambda y_, sg: px_ + sg * (tw_ + (bw_ - tw_) * (y_ - ty_) / hgt)
        ln((X(by_, -1), by_), (X(ty_, -1), ty_), t + 1); ln((X(by_, 1), by_), (X(ty_, 1), ty_), t + 1)
        ln((X(ty_, -1), ty_), (X(ty_, 1), ty_), t)
        ys = [ty_]; y_ = ty_
        while y_ < by_ - 1:
            y_ = min(by_, y_ + 2.2 * (tw_ + (bw_ - tw_) * (y_ - ty_) / hgt) + 2); ys.append(y_)
        for ya, yb in zip(ys[:-1], ys[1:]):                          # kratownica: poprzeczki i krzyżulce
            ln((X(yb, -1), yb), (X(yb, 1), yb), max(1, t - 2))
            ln((X(ya, -1), ya), (X(yb, 1), yb), max(1, t - 2)); ln((X(ya, 1), ya), (X(yb, -1), yb), max(1, t - 2))
        for ay_, al_ in arms_:                                       # poprzeczniki z izolatorami
            xa, xb = X(ay_, -1), X(ay_, 1)
            ln((px_ - al_, ay_), (px_ + al_, ay_), t)
            ln((px_ - al_, ay_), (xa, ay_ + al_ * 0.22), max(1, t - 2)); ln((px_ + al_, ay_), (xb, ay_ + al_ * 0.22), max(1, t - 2))
            for sg in (-1, 1):
                ln((px_ + sg * al_ * 0.92, ay_), (px_ + sg * al_ * 0.92, ay_ + max(3, al_ * 0.12)), t)
    dn = lambda a: cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    ink = ink * (1 - dn(clr) * 0.85)
    ink = np.maximum(ink, dn(big) * 1.0)
if os.environ.get('LAYER') == 'tree-shadows':                      # osobna warstwa: same kreski cienia na koronach drzew
    ink = np.where(cu, cshade, 0).astype(np.float32)
if os.environ.get('DUMP'):                                          # maska koron do dalszych narzędzi (map-add-shadows)
    np.save(os.environ['DUMP'], cu)
if EXTRA.get('focus'):                                               # szczegółowość maleje od środka ku brzegom (jak szkic):
    # środek bez zmian; dalej najpierw znika kreskowanie (płatami), potem linie słabną i się rwą, w narożnikach prawie pusto
    rr = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))   # 0 środek, 1 środek krawędzi, ~1,41 narożnik
    ft = np.clip((rr - 0.55) / (1.38 - 0.55), 0, 1) ** 1.25
    # dolne narożniki (lewy i prawy) znikają mocniej
    dc = np.minimum(np.hypot(xx / w, (h - yy) / h), np.hypot((w - xx) / w, (h - yy) / h))
    ft = np.clip(ft + 0.55 * np.clip(1 - dc / 0.62, 0, 1) ** 1.6, 0, 1)
    blot = ndi.gaussian_filter(np.random.RandomState(21).randn(h, w), 7); blot /= blot.std()
    blot2 = ndi.gaussian_filter(np.random.RandomState(22).randn(h, w), 2.5); blot2 /= blot2.std()
    # stopniowo: im dalej, tym większa część kresek się urywa (drobne przerwy, nie plamy) i tym jaśniejszy tusz
    keep_t = np.clip((blot * 0.45 + 1.0 - 2.1 * ft) * 6, 0, 1) * (1 - 0.35 * ft)
    keep_l = np.clip((blot2 * 0.35 + 1.1 - 1.55 * ft) * 6, 0, 1) * (1 - 0.30 * ft)
    isline = np.clip((ink - 0.72) / 0.12, 0, 1)
    ink = ink * (isline * keep_l + (1 - isline) * keep_t)
if EXTRA.get('river_full'):                                          # rzeka w pełni widoczna (Kłos): ciągły brzeg na całej długości,
    wcl = ndi.binary_closing(wat, iterations=3)                      # także cienka nitka przy horyzoncie - poza zanikaniem ku brzegom
    wol = outline(smooth_mask(wcl, 1.0), 1.0, 0.85, thick=1) * (0.75 + 0.25 * land_t)
    wol[:, :8] = 0; wol[:, -8:] = 0; wol[-8:] = 0                    # bez obrysu wzdłuż krawędzi kadru
    ink = np.maximum(ink, wol)
    ink[ndi.binary_erosion(wcl, iterations=2)] = np.minimum(ink, 0.30)[ndi.binary_erosion(wcl, iterations=2)]
# lekka perspektywa powietrzna
ink *= (0.72 + 0.28 * land_t) * land + sky
if EXTRA.get('farforest'):                                           # ciemny las tuż pod horyzontem (Kłos): ciemniejszy pas zbudowany
    ffm = cv2.resize(np.asarray(Image.open(os.path.join(_mdir, EXTRA['farforest'])).convert('L')), (w, h),   # z koron, nie z plamy:
                     interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255                                # gęsto upakowane korony
    ffm = ndi.gaussian_filter(ffm, 1.5) * land                       # (mniejsze ku horyzontowi), obrysy, cieniowane strony, szczeliny
    band = ffm > 0.2
    bys = np.nonzero(band.any(1))[0]; y0b, y1b = bys.min(), bys.max()
    r0_, r1_ = EXTRA.get('ff_rad', (6.0, 10.0))                       # promień koron u góry pasa i przyrost ku dołowi (px renderu)
    rad = lambda y: r0_ + r1_ * np.clip((y - y0b) / max(y1b - y0b, 1), 0, 1)
    rng = np.random.default_rng(11)
    crowns_ff = []
    GAP = EXTRA.get('ff_gap', 16)                                    # jasny prześwit między horyzontem a lasem (px renderu; 0 = bez)
    y = float(y0b + GAP + 3)
    while y < y1b + 6:
        r = rad(y); x = rng.uniform(0, 1.2 * r)
        while x < w:
            cy = y + rng.normal(0, 0.25 * r)
            if band[int(np.clip(cy, 0, h - 1)), int(min(x, w - 1))]:
                crowns_ff.append((x + rng.normal(0, 0.2 * r), cy, r * rng.uniform(0.75, 1.3)))
            x += r * rng.uniform(1.0, 1.5)
        y += 0.5 * r
    crowns_ff.sort(key=lambda c: c[1])                                  # od dalszych do bliższych (bliższe zasłaniają)
    lab = np.zeros((h, w), np.int32); lam = np.zeros((h, w), np.float32)
    lv = np.array([-0.55, -0.60, 0.58]); lv /= np.linalg.norm(lv)
    for k, (cx, cy, r) in enumerate(crowns_ff, 1):
        rx, ry = r, r * 0.78
        xa, xb = int(max(cx - rx * 1.3, 0)), int(min(cx + rx * 1.3 + 1, w)); ya, yb = int(max(cy - ry * 1.3, 0)), int(min(cy + ry * 1.3 + 1, h))
        if xa >= xb or ya >= yb: continue
        dx = (xx[ya:yb, xa:xb] - cx) / rx; dy = (yy[ya:yb, xa:xb] - cy) / ry
        rho = np.hypot(dx, dy); th = np.arctan2(dy, dx)
        p1, p2 = rng.uniform(0, 6.3, 2)
        ins = rho < 1 + 0.13 * np.sin(3 * th + p1) + 0.09 * np.sin(5 * th + p2)
        nz = np.sqrt(np.clip(1 - rho ** 2, 0, 1))
        sh = np.clip((dx * lv[0] + dy * lv[1] + nz * lv[2]) / np.sqrt(dx ** 2 + dy ** 2 + nz ** 2 + 1e-6), 0, 1)
        lab[ya:yb, xa:xb][ins] = k; lam[ya:yb, xa:xb][ins] = sh[ins]
    cov = lab > 0
    crev = np.zeros((h, w), bool)                                    # szczelina: tylna korona tuż nad bliższą
    for k in range(1, 5):
        dn = np.roll(lab, -k, 0); crev |= cov & (dn > lab)
    for k in range(1, 3):
        rt = np.roll(lab, -k, 1); crev |= cov & (rt > lab)
    tone = np.where(cov, np.clip((0.62 - lam) / 0.50, 0, 1), 1.0)
    tone = EXTRA.get('ff_tmin', 0) + (1 - EXTRA.get('ff_tmin', 0)) * tone    # wierzchy koron nie całkiem białe (góry: bez „kropek”)
    tone = np.where(crev, np.maximum(tone, 0.95), tone)
    tone = ndi.gaussian_filter(tone, 0.6)
    edge = cov & ((lab != np.roll(lab, 1, 0)) | (lab != np.roll(lab, 1, 1)) | (lab != np.roll(lab, -1, 1)))
    edge = ndi.gaussian_filter(edge.astype(np.float32), 0.5)
    fft = np.maximum(hatch(52, 4.0, np.clip(tone * 1.9 - 0.3, 0, 2.0)), hatch(-38, 4.6, np.clip(tone - 0.6, 0, 1) * 3.0) * 0.9)
    fft = np.maximum(fft, np.clip(edge * 1.8, 0, 1) * 0.95)
    depth = np.clip((yy - y0b) / max(y1b - y0b, 1), 0, 1)
    fft *= 0.80 + 0.20 * depth
    if EXTRA.get('ff_relief'):                                       # rzeźba zboczy (góry): ciemniejsze doliny, jaśniejsze grzbiety
        dl = ndi.gaussian_filter(dark, 6) - ndi.gaussian_filter(dark, 60)
        fft *= np.clip(1 + EXTRA['ff_relief'] * dl, 0.55, 1.45)
    top = (yy < y0b + GAP + 2.5 * rad(y0b)) & (GAP > 0)              # u góry pasa: tylko sylwetka koron, nad nią prześwit
    ffk = ffm * np.where(top, ndi.gaussian_filter(cov.astype(np.float32), 0.7), 1) * ~ndi.binary_dilation(trees, iterations=2)  # korony z bazy 3D na wierzchu
    if EXTRA.get('ff_basefade'):                                     # dolny skraj pasma jaśnieje stopniowo (przejście do jaśniejszego przodu)
        bf = EXTRA['ff_basefade'] * S
        below = np.cumsum((ffm > 0.5)[::-1], axis=0)[::-1]               # ile px pasma jeszcze poniżej w tej kolumnie
        ffk = ffk * (0.55 + 0.45 * np.clip(ndi.gaussian_filter(below.astype(np.float32), 3) / bf, 0, 1))
    gap = ffm * top * (1 - ndi.gaussian_filter(cov.astype(np.float32), 1.5))
    ink = ink * (1 - 0.8 * gap)
    if EXTRA.get('ff_behind'):                                       # ciemniej tuż za wysokim wzgórzem z przodu (Pełzacze): im wyżej grzbiet
        sp_, amt_, yref_ = EXTRA['ff_behind']                          # wzgórza, tym mocniej; przyciemnienie gaśnie w górę od jego krawędzi
        mm_ = ffm > 0.5
        yb_ = np.where(mm_.any(0), h - 1 - np.argmax(mm_[::-1], axis=0), 0).astype(np.float32)
        yb_ = ndi.gaussian_filter1d(ndi.median_filter(yb_, 31), 15)
        hw_ = np.clip((yref_ * S - yb_) / (150 * S), 0, 1)
        dup = np.clip((yb_[None, :] - yy) / (sp_ * S), 0, 1)              # 0 przy krawędzi wzgórza, 1 daleko w górę
        behind = (1 - dup) ** 1.6 * hw_[None, :] * mm_
        fft = np.clip(fft * (1 + amt_ * behind) + amt_ * 0.5 * behind * hatch(-38, 3.4, 1.0), 0, 1)
        ffk = np.maximum(ffk, ffm * behind * ~ndi.binary_dilation(trees, iterations=2))
    if EXTRA.get('bare'):                                            # odsłonięte zbocze pod szczytem (Pełzacze): bez koron, jasne,
        _ld2 = lambda f: cv2.resize(np.asarray(Image.open(os.path.join(_mdir, f)).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
        bare = _ld2(EXTRA['bare']); rock = _ld2(EXTRA['rock']) & bare  # skała kreskowana z obrysem, reszta rzadkie kreski murawy
        bs = ndi.gaussian_filter(bare.astype(np.float32), 2.0)
        ffk = ffk * (1 - bs)
        rk = smooth_mask(rock, 1.0)
        rtone = np.clip((dark - 0.25) / 0.6, 0.15, 1)
        bink = np.maximum(hatch(-55, 5.0, 0.30) * 0.30, hatch(-60, 3.0, rtone * 1.3) * rk * 0.75)
        bink = np.maximum(bink, outline(rk, 1.0, 0.85, thick=1))
        bink = np.maximum(bink, outline(smooth_mask(bare, 2.0), 1.5, 0.55, thick=1) * ~ndi.binary_dilation(sky, iterations=4))
        ink = ink * (1 - bs) + bink * bs
    ink = ink * (1 - ffk) + fft * ffk * EXTRA.get('ff_ink', 0.62)

if EXTRA.get('depthforest'):                                         # las przed pasmem (Pełzacze): ciemniejszy tuż pod pasmem, jaśnieje ku widzowi -
    _df = EXTRA['depthforest']                                         # cieniowane strony koron i szczeliny kreskowane, siła maleje z odległością od pasma
    mm = cv2.resize(np.asarray(Image.open(os.path.join(_mdir, _df['mask'])).convert('L')), (w, h), interpolation=cv2.INTER_LINEAR) > 127
    yb = np.where(mm.any(0), h - 1 - np.argmax(mm[::-1], axis=0), 0).astype(np.float32)
    yb = ndi.gaussian_filter1d(ndi.maximum_filter1d(yb, 41), 25)        # dolna krawędź pasma w kolumnie (wygładzona)
    dd = np.clip((yy - yb[None, :]) / (_df['span'] * S), 0, 1)
    wdep = (1 - dd) ** _df.get('gamma', 1.3) * ~mm
    fz = ndi.binary_closing(trees, iterations=_df.get('close', 3)) & land & ~mm   # więcej szczelin = więcej miejscowych przyciemnień
    tone_m = np.where(trees, np.clip((dark - _df.get('tone0', 0.30)) / 0.55, 0, 1), 0.95) * fz
    tone_m = ndi.gaussian_filter(tone_m, 0.8)
    mft = np.maximum(hatch(52, 3.6, np.clip(tone_m * 1.7 - 0.25, 0, 1.8)), hatch(-38, 4.4, np.clip(tone_m - 0.6, 0, 1) * 2.4) * 0.85)
    ink = np.maximum(ink, mft * wdep * ndi.gaussian_filter(fz.astype(np.float32), 1.0) * _df.get('k', 0.8))
    if _df.get('field'):                                               # łąki tuż pod pasmem: delikatny ton kreskowania, też gasnący
        fl = land & ~mm & ~ndi.binary_dilation(trees, iterations=2) & ~(rm > 0.1)
        ink = np.maximum(ink, hatch(70, 4.2, 0.35 + 0.5 * wdep) * fl * wdep * _df['field'])
if EXTRA.get('midforest'):                                           # las nad rzeką w środkowej części kadru (Kłos): ciemniejszy jak las
    y0m, y1m, y2m = [v * S for v in EXTRA['midforest']]              # pod horyzontem - cieniowane strony koron i szczeliny między nimi
    wy = np.clip((yy - y0m) / (25 * S), 0, 1) * np.clip((y2m - yy) / max(y2m - y1m, 1), 0, 1)
    dw = ndi.distance_transform_edt(~wat)
    near = np.clip((750 * S - dw) / (200 * S), 0, 1)                 # po obu stronach rzeki
    fz = ndi.binary_closing(trees, iterations=3) & land & ~wat
    tone_m = np.where(trees, np.clip((dark - 0.30) / 0.55, 0, 1), 0.95) * fz
    tone_m = ndi.gaussian_filter(tone_m, 0.8)
    mft = np.maximum(hatch(52, 3.6, np.clip(tone_m * 1.7 - 0.25, 0, 1.8)), hatch(-38, 4.4, np.clip(tone_m - 0.6, 0, 1) * 2.4) * 0.85)
    km = wy * near * ndi.gaussian_filter(fz.astype(np.float32), 1.0)
    ink = np.maximum(ink, mft * km * 0.75)
paper = np.array([244, 244, 243]) / 255; inkc = np.array([27, 27, 27]) / 255
ink = ink * 0.72
if EXTRA.get('look'):                                                # jak po retuszu Piotra (Herd v4): miękkie rozjaśnienia
    # koron od strony światła (lewa-góra), miękki szary cień tam, gdzie zdjęcie najciemniejsze, drogi czysto białe
    cdist = ndi.distance_transform_edt(cu)
    lift = ndi.gaussian_filter(((cdist > 6) & cu).astype(np.float32), 9)
    litside = ndi.gaussian_filter(np.roll(np.roll(cu.astype(np.float32), 10, 0), 8, 1) * cu, 6)
    glow = np.clip(lift * litside * 1.2 - 0.35, 0, 0.38)
    ink = ink * (1 - glow * (1 - outer))
    wash = ndi.gaussian_filter(np.clip((dark - 0.80) * 3, 0, 1) * land * ~wat, 8) * 0.10
    if EXTRA.get('focus'):
        wash *= np.clip(1 - 1.4 * ft, 0, 1)                         # szary cień też znika ku brzegom
    ink = np.maximum(ink, wash)
    ink = np.where(ndi.binary_erosion(pv | mr, iterations=3), ink * 0.15, ink)
noise = ndi.gaussian_filter(np.random.RandomState(2).randn(h, w), 1.0) * 0.006
out = (paper + noise[..., None]) * (1 - ink[..., None]) + inkc * ink[..., None]
o = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
o = o.resize((round(W0 * OUT_SCALE), round(H0 * OUT_SCALE)), Image.LANCZOS)
o.save(sys.argv[2], **({'quality': 95} if sys.argv[2].lower().endswith('jpg') else {}))
