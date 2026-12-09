"""Płaskie zdjęcie satelitarne nałożone na perspektywę -> wrażenie modelu 3D (jak widok 3D Google Maps).

Drzewa dostają wysokość (kopuły koron z grudkami), są "wyciągane" w górę zgodnie z perspektywą
(im bliżej dołu kadru, tym wyższe), oświetlone z lewej-góry, z cieniem rzuconym w prawo-dół.
Brzegi rzeki dostają widoczną skarpę (ląd wyżej niż woda). Napisy i ikony Google wymazane.

Użycie: python3 -I map-pseudo3d.py src.jpg out.png [maska_wody.png] [horyzont_y=78] [maska_ścieżek.png] [profil=klos|gory]
Profil gory (Pełzacze, zrzut z Google Earth już oczyszczony): bez wody i napisów, niebo po kolorze (spójne z górną krawędzią),
perspektywa od horyzont_y (np. podnóże gór), drzewa wyżej - na zboczach drobna faktura koron.
Maska wody (biała = rzeka) od Piotra ma pierwszeństwo przed automatyczną; rzeka jest wtedy jasna i nic jej nie zasłania.
Wynik jest bazą dla map-engrave-v2.py (rycina).
"""
import sys
import numpy as np
import cv2
import scipy.ndimage as ndi
from PIL import Image

src = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
WMASK = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else None
HZ = float(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] else 78.0
PMASK = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] else None   # ścieżki, których korony nie mogą zasłonić (Kłos)
PROF = sys.argv[6] if len(sys.argv) > 6 else 'klos'
h, w, _ = src.shape
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

# --- napisy Google (BELARUS / POLSKA) i ikona przy prawej krawędzi -> inpaint
R, G, B = src[..., 0], src[..., 1], src[..., 2]
txt = np.zeros((h, w), bool)
box = (slice(160, 235), slice(1010, 1160))
txt[box] = ((B > 170) & (B - R > 40))[box]
txt = ndi.binary_dilation(txt, iterations=4)
txt[1020:1095, 1960:] = True
img = cv2.inpaint(src.clip(0, 255).astype(np.uint8), txt.astype(np.uint8), 7, cv2.INPAINT_TELEA).astype(np.float32)
if PROF == 'gory':
    img = src.copy()
R, G, B = img[..., 0], img[..., 1], img[..., 2]
L = img.mean(2)

# --- maski: niebo, woda, drzewa
loc_std = np.sqrt(np.maximum(ndi.uniform_filter(L ** 2, 9) - ndi.uniform_filter(L, 9) ** 2, 0))
sky = (B > 200) & (R > 150) & (yy < HZ + 40)
dw = np.sqrt(((img - np.array([48, 98, 113])) ** 2).sum(2))
seed = ndi.binary_opening((dw < 28) & (loc_std < 6), iterations=2)
ls, ns = ndi.label(seed)
ss = ndi.sum(seed, ls, range(1, ns + 1))
seed = ndi.binary_dilation(np.isin(ls, 1 + np.where(ss > 3000)[0]), iterations=30)
cand = (loc_std < 7) & (G - R > 22) & (B - R > 32) & (L > 55) & (L < 135) & ~sky
wat = ndi.binary_opening(cand, iterations=2)
l0, _ = ndi.label(wat)
keep = np.unique(l0[seed & wat])
wat = np.isin(l0, keep[keep > 0])
lab, n = ndi.label(wat)
sz = ndi.sum(wat, lab, range(1, n + 1))
wat = np.isin(lab, 1 + np.where(sz > 800)[0])
band = np.zeros((h, w), np.uint8)   # boczne ramię rzeki przy wyspie (kolorem odstaje od głównego nurtu)
cv2.polylines(band, [np.array([(1100, 365), (1180, 420), (1270, 470), (1370, 510), (1470, 528), (1560, 560)], np.int32)], False, 1, 70)
loose = (loc_std < 10) & (G - R > 15) & (B - R > 25) & (L > 55) & (L < 140)
wat |= ndi.binary_opening(loose & (band > 0), iterations=1)
wat = ndi.binary_fill_holes(ndi.binary_closing(wat, iterations=6))
if WMASK:                                       # pełne koryto zaznaczone przez Piotra
    wat = np.asarray(Image.open(WMASK).convert('L')) > 127
    tb = np.zeros((h, w), bool)
    tb[box] = True                              # przerwy w cienkiej nitce rzeki pod napisami Google -> domknąć
    wat |= ndi.binary_closing(wat, iterations=8) & tb
    e = 14                                      # maska nie dochodzi do krawędzi kadru -> przedłużyć ostatnie pewne rzędy/kolumny
    wat[h - e:] |= wat[h - e - 1][None, :]
    wat[:, w - e:] |= wat[:, w - e - 1][:, None]
    grow = loose & ndi.binary_dilation(wat, iterations=25) & ~sky   # skrawki wody tuż przy masce (np. pod ikoną Google)
    lg, _ = ndi.label(grow | wat)
    wat = np.isin(lg, np.unique(lg[wat]))
if PROF == 'gory':                              # niebo: gładki błękit połączony z górną krawędzią; bez wody
    sk = (B - R > 45) & (B > 100) & (loc_std < 5)
    ls_, _ = ndi.label(sk)
    sky = np.isin(ls_, np.unique(ls_[0][ls_[0] > 0]))
    sky = ndi.binary_fill_holes(ndi.binary_closing(sky, iterations=2))
    wat = np.zeros((h, w), bool)
land = ~wat & ~sky

ref = ndi.percentile_filter(ndi.zoom(L, 0.25, order=1), 70, size=15)
ref = ndi.zoom(ref, 4, order=1)[:h, :w]
tree = ((L < ref - 22) | (L < 45)) & (L < 100) & land
tree = ndi.binary_opening(tree, iterations=1)
tree = ndi.binary_closing(tree, iterations=1) & land

# --- perspektywa: wysokość obiektu w px rośnie liniowo od horyzontu do dołu kadru
s = np.clip((yy - HZ) / (h - HZ), 0, 1)
if PROF == 'gory':                               # bez pojedynczych ciemnych plamek trawy na bliskiej łące
    lt, nt = ndi.label(tree)
    szt = ndi.sum(tree, lt, range(1, nt + 1))
    tree &= ~(np.isin(lt, 1 + np.where(szt < 40)[0]) & (s > 0.2))
rs = np.random.RandomState(5)


def blob(sig):
    n_ = ndi.gaussian_filter(rs.randn(h, w), sig)
    return n_ / n_.std()


# grudki koron w trzech skalach, mieszane wg odległości (daleko drobne, blisko duże)
b1, b2, b3 = blob(1.5), blob(3.5), blob(7.5)
t = s * 2
bump = np.where(t < 1, b1 * (1 - t) + b2 * t, b2 * (2 - t) + b3 * (t - 1))
crownR = 1.5 + 9 * s                                   # promień korony w px
dist = ndi.distance_transform_edt(tree)
edge = np.clip(dist / 1.6, 0, 1) ** 0.7                # zaokrąglony brzeg, płaski środek (nie stożek)
wid = ndi.maximum_filter(dist, size=7)                 # lokalna "grubość" kępy: wąskie krzaki są niskie
Hmax = 2.5 + 40 * s
var = np.clip(0.80 + 0.22 * bump, 0.45, 1.25)         # grudki na wierzchu koron (skala korony)
H = tree * edge * np.minimum(Hmax * var, 1.0 + 2.6 * wid * (0.5 + s))
H = ndi.gaussian_filter(H, 0.6) * tree
if PROF == 'gory':                               # korony przecięte dolną krawędzią kadru nie maleją ku niej (bez pasów)
    H[h - 8:] = np.maximum(H[h - 8:], H[h - 9][None, :] * tree[h - 8:])
if PMASK:                                   # drzewa tuż pod ścieżką niższe: korona kończy się przed ścieżką (ścieżka widoczna)
    pth = ndi.binary_dilation(np.asarray(Image.open(PMASK).convert('L')) > 127, iterations=2)
    up = np.full(w, 1e6, np.float32)
    for y in range(h):                      # odległość w górę do najbliższej ścieżki w tej samej kolumnie
        up = np.where(pth[y], 0, up + 1)
        H[y] = np.minimum(H[y], np.maximum(up - 1.5, 0))
    tree &= ~pth
    H *= tree

# --- oświetlenie koron (światło z lewej-góry, lekko z przodu)
gy, gx = np.gradient(H / np.maximum(Hmax, 1) * 6)
nz = 1.0
nrm = np.sqrt(gx ** 2 + gy ** 2 + nz ** 2)
ldir = np.array([-0.55, -0.45, 0.70])
ldir /= np.linalg.norm(ldir)
lam = (-gx * ldir[0] - gy * ldir[1] + nz * ldir[2]) / nrm
shade = np.clip(0.35 + 0.95 * lam, 0.25, 1.35)

# --- teren: delikatne falowanie łąk + skarpy brzegów
ter = ndi.gaussian_filter(rs.randn(h, w), 40)
ter = ter / ter.std()
tgy, tgx = np.gradient(ter * 3)
tshade = 1 + 0.06 * np.clip((-tgx * ldir[0] - tgy * ldir[1]) * 6, -1.5, 1.5) * land
base = img * tshade[..., None]

# cień rzucony w prawo-dół: piksel w cieniu, jeśli drzewo odsunięte o k kroków jest wyższe niż k*nachylenie
shadow = np.zeros((h, w), np.float32)
dx, dy, slope = 0.85, 0.55, 0.75
for k in range(1, 60):
    ox, oy = int(round(k * dx)), int(round(k * dy))
    sh = np.zeros_like(H)
    sh[oy:, ox:] = H[:h - oy, :w - ox] if (oy or ox) else H
    shadow = np.maximum(shadow, (sh > k * slope).astype(np.float32))
shadow = ndi.gaussian_filter(shadow, 1.0)
base *= (1 - 0.42 * shadow * land)[..., None]

# skarpa: daleki brzeg (ląd nad wodą w kadrze) - pas ziemi na lądzie tuż nad wodą (woda nie jest zasłaniana)
bankH = 1 + 7 * s
bank = np.zeros((h, w), bool)
for k in range(1, 9):
    sh = np.zeros((h, w), bool)
    sh[:-k] = wat[k:]
    bank |= sh & land & (k <= bankH)
earth = np.array([118, 108, 92], np.float32)
bt = np.clip(ndi.gaussian_filter(bank.astype(np.float32), 0.8), 0, 1)
base = base * (1 - bt[..., None] * 0.85) + (earth * (0.80 + 0.25 * blob(1.0)[..., None] * 0.3)) * bt[..., None] * 0.85
rim = land & ndi.binary_dilation(bank, iterations=1) & ~bank & ~ndi.binary_dilation(wat, iterations=1)
base[rim] = base[rim] * 0.85 + 255 * 0.15

# --- wyciąganie drzew w górę (malarz: od horyzontu do dołu, bliższe zasłaniają dalsze)
out = base.copy()
tdraw = tree.copy()                              # gdzie w wyniku są drzewa (podstawa + wyciągnięta bryła)
# kolor koron: zdjęcie ma drzewa prawie granatowe -> zieleń jak w modelu 3D (tekstura z jasności zdjęcia)
tl = np.clip((L - 8) / 70, 0, 1)
tl = 0.35 + 0.65 * tl + 0.10 * blob(0.9)
dark_g, lit_g = np.array([30, 48, 30], np.float32), np.array([112, 132, 80], np.float32)
green = dark_g + (lit_g - dark_g) * np.clip(tl, 0, 1.2)[..., None]
crown = (0.75 * green + 0.25 * img) * shade[..., None]
leaf = 0.6 * blob(1.8) + 0.4 * blob(0.8)          # kępki liści, izotropowe (bez pionowych smug)
Hsm = ndi.gaussian_filter(H, 2.5)
gxs = np.gradient(Hsm, axis=1) / np.maximum(Hmax, 1) * 8
sides = np.clip(0.88 + 0.35 * gxs, 0.55, 1.25)          # bok zwrócony w lewo (do światła) jaśniejszy
if PROF == 'gory':                               # gradient przy dolnej krawędzi kadru jest jednostronny -> ciemna linia
    crown[h - 4:] = crown[h - 5]
Hs = np.round(H).astype(int)
Kmax = int(Hs.max()) + 1
yend = h if PROF == 'klos' else h + Kmax          # gory: wirtualne rzędy pod kadrem - przy dolnej krawędzi widać wierzchy koron, nie pasy podstaw
for y in range(int(HZ) if PROF == 'klos' else 0, yend):
    y0 = y if y < h else max(2 * h - 2 - y, 0)        # pod kadrem: rzędy odbite lustrzanie (korony zmienne jak wyżej)
    row = Hs[y0]
    cols = np.nonzero(row > 0)[0]
    if cols.size == 0:
        continue
    hc = row[cols]
    cc = crown[y0, cols]
    for k in range(0, Kmax):
        m = hc >= k
        if k:
            m &= ~wat[min(max(y - k, 0), h - 1), cols]                 # korony nie zasłaniają rzeki
        if not m.any():
            break
        yk = y - k
        if yk < 0:
            break
        if yk >= h:
            continue
        c = cols[m]
        q = k / np.maximum(hc[m], 1)                                 # 0 = podstawa, 1 = czubek
        f = 0.50 + 0.50 * q ** 0.6                                   # dół korony w cieniu, czubek w świetle
        side = dark_g + (lit_g - dark_g) * np.clip(0.50 + 0.30 * leaf[yk, c], 0, 1.1)[:, None]
        side = side * sides[y0, c][:, None]
        top = cc[m]
        wt = np.clip((q - 0.80) / 0.20, 0, 1)[:, None]               # wierzch = tekstura zdjęcia, bok = faktura liści
        col = (side * (1 - wt) + top * wt) * (f * (1 + 0.20 * leaf[yk, c]))[:, None]
        out[yk, c] = col
        tdraw[yk, c] = True

if PROF == 'gory':                               # zbocza w dali: rzeźba terenu ze zdjęcia zostaje, korony tylko jako drobna faktura
    wf = (np.clip(1 - s / 0.35, 0, 1) * 0.75 * land)[..., None]
    far = img * (0.80 + 0.30 * np.clip(shade, 0.6, 1.3))[..., None] * 1.08
    out = out * (1 - wf) + far * wf
out[~sky] *= np.array([1.14, 1.0, 0.82])     # zdjęcie ma silną niebieską dominantę (niebo bez zmian)
# rzeka jasna i w pełni widoczna: blady, chłodny szary z lekką fakturą
pale = np.array([200, 210, 212], np.float32) * (1 + 0.025 * ndi.gaussian_filter(rs.randn(h, w), (1.5, 12))[..., None] / 0.05)
out[wat] = (0.80 * pale + 0.20 * out)[wat]
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(sys.argv[2])
stem = sys.argv[2].rsplit('.', 1)[0]
np.save(stem + '-water.npy', wat)
# maski dla ryciny (map-engrave-v2.py, preset klos): drzewa i cienie rzucone na ziemię
Image.fromarray((tdraw & ~wat).astype(np.uint8) * 255).save(stem + '-trees.png')
Image.fromarray(((shadow > 0.5) & land & ~tdraw).astype(np.uint8) * 255).save(stem + '-shadow.png')
print('ok', H.max(), tree.mean(), wat.mean())
