"""Mapa Europy w stylu ryciny (jak `location-herd-map-mono`): papier #F4F4F3, tusz Night #1B1B1B,
morze w poziomym kreskowaniu z liniami wodnymi przy brzegu, przerywane granice, rzeki, znaczniki-tarcze prac.
Użyte 2026-12-04 do sekcji Locations na /prace (stan „Europa” po lewej stronie).

Dane: Natural Earth 1:10m (domena publiczna) - pliki geojson z github.com/nvkelso/natural-earth-vector
(ne_10m_land, ne_10m_admin_0_boundary_lines_land, ne_10m_lakes, ne_10m_rivers_lake_centerlines,
ne_50m_admin_0_countries). Fonty: Instrument Serif + Inter (Google Fonts, OFL).

Użycie: python3 -I map-europe.py <folder z geojson i ttf> <wynik.jpg>
Wymaga: numpy, scipy, opencv-python-headless, pillow, shapely.
Znaczniki prac: lista MARKERS niżej (współrzędne z linków Google Maps w works.csv / od Piotra).
"""
import sys, json, math
import numpy as np, cv2
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFont

D, OUT = sys.argv[1], sys.argv[2]
W, H = 2400, 1500
u = W / 640  # 1 jednostka = 1 px przy szerokości wyświetlania ok. 640 (kolumna sekcji)
PAPER = np.array([244, 244, 243], float)
NIGHT = np.array([27, 27, 27], float)

MARKERS = [  # tytuł, szer., dł., strona podpisu
    ("Herd", 49.5318, 1.0381, "l"),
    ("Słoneczny Stwór", 52.2297, 21.0122, "l"),
    ("Kłos", 52.2531, 23.1965, "r"),
    ("Pełzacze", 49.6145, 19.5137, "r"),
]
CITIES = [("London", 51.507, -0.128), ("Paris", 48.857, 2.352), ("Berlin", 52.52, 13.405),
          ("Prague", 50.075, 14.438), ("Vienna", 48.208, 16.373), ("Budapest", 47.498, 19.04),
          ("Copenhagen", 55.676, 12.568), ("Amsterdam", 52.37, 4.895), ("Vilnius", 54.687, 25.28),
          ("Milan", 45.464, 9.19), ("Stockholm", 59.329, 18.069)]
COUNTRY_LABELS = [("FRANCE", 46.6, 2.4), ("GERMANY", 51.0, 10.2), ("POLAND", 51.5, 17.6),
                  ("UNITED KINGDOM", 53.0, -1.9), ("CZECHIA", 49.45, 15.4), ("SLOVAKIA", 48.75, 19.6),
                  ("HUNGARY", 46.35, 19.5), ("AUSTRIA", 47.5, 14.2), ("BELARUS", 53.6, 27.9),
                  ("UKRAINE", 48.9, 27.2), ("LITHUANIA", 55.4, 23.9),
                  ("SWEDEN", 58.3, 14.6), ("SWITZERLAND", 46.85, 8.1), ("ITALY", 44.6, 11.2),
                  ("IRELAND", 53.0, -7.6), ("BELGIUM", 50.55, 4.7),
                  ("ROMANIA", 46.0, 25.3), ("LATVIA", 56.85, 25.3)]
SEAS = [("North Sea", 56.0, 3.3), ("Baltic Sea", 55.6, 17.6)]

def merc(lat, lon):
    return math.radians(lon), math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
LON0, LON1, LATC = -6.2, 29.8, 51.4
x0, _ = merc(0, LON0); x1, _ = merc(0, LON1); _, yc = merc(LATC, 0)
s = W / (x1 - x0); y0 = yc + (H / 2) / s
def P(lat, lon):
    x, y = merc(lat, lon)
    return ((x - x0) * s, (y0 - y) * s)

def load(name):
    return json.load(open(f"{D}/{name}.geojson"))["features"]
def rings(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon": return [c]
    if t == "MultiPolygon": return c
    return []
def lines(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "LineString": return [c]
    if t == "MultiLineString": return c
    return []
def pts(coords):
    return np.array([P(max(min(la, 85), -85), lo) for lo, la in coords], np.float64)
def inview(a, pad=400):
    return a[:, 0].max() > -pad and a[:, 0].min() < W + pad and a[:, 1].max() > -pad and a[:, 1].min() < H + pad

SS = 4  # podpróbkowanie przy masce lądu
def poly_mask(feats, ss=SS):
    m = np.zeros((H * ss, W * ss), np.uint8)
    for f in feats:
        for poly in rings(f["geometry"]):
            ext = pts(poly[0])
            if not inview(ext): continue
            cv2.fillPoly(m, [np.round(ext * ss).astype(np.int32)], 255)
            for hole in poly[1:]:
                cv2.fillPoly(m, [np.round(pts(hole) * ss).astype(np.int32)], 0)
    return cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)

land = poly_mask(load("ne_10m_land"))
lakes = poly_mask([f for f in load("ne_10m_lakes") if (f["properties"].get("scalerank") or 9) <= 6])
water = np.clip(1 - land + lakes, 0, 1)

# --- warstwa tuszu (0..1)
ink = np.zeros((H, W))
yy, xx = np.mgrid[0:H, 0:W]
# kreskowanie morza: poziome linie, lekko falujące
period = 3.4 * u
wob = ndi.gaussian_filter(np.random.RandomState(7).randn(H, W), 60) * 18 * u
d = (yy + wob * 0.12) / period
hatch = np.clip(1 - (np.abs((d % 1) - 0.5) * period - 0.45 * u), 0, 1)
ink = np.maximum(ink, hatch * water * 0.26)
# linie wodne przy brzegu (klasyczna rycina)
wb = (water > 0.5)
dist = ndi.distance_transform_edt(wb)
for k, (r, a) in enumerate([(2.6, 0.42), (5.6, 0.28), (9.6, 0.16)]):
    rr = r * u
    ring = np.clip(1 - np.abs(dist - rr) / (0.55 * u), 0, 1)
    ink = np.maximum(ink, ring * a)
# wyczyść kreskowanie tuż przy brzegu, żeby linie wodne były czytelne
near = (dist > 0) & (dist < 12 * u)
ink = np.where(near & (ink < 0.31) & (hatch * water * 0.26 >= ink - 1e-6), ink * 0.35, ink)

def stroke(feats, width, alpha, dash=None, min_rank=None):
    m = np.zeros((H * 2, W * 2), np.uint8)
    for f in feats:
        if min_rank is not None and (f["properties"].get("scalerank") or 0) > min_rank: continue
        for ln in lines(f["geometry"]):
            a = pts(ln)
            if len(a) < 2 or not inview(a): continue
            a2 = a * 2
            if dash is None:
                cv2.polylines(m, [np.round(a2 * 16).astype(np.int32)], False, 255, max(1, int(width * 2)), cv2.LINE_AA, 4)
            else:
                on, off = dash[0] * u * 2, dash[1] * u * 2
                seg = np.diff(a2, axis=0); L = np.hypot(seg[:, 0], seg[:, 1]); cum = np.concatenate([[0], np.cumsum(L)])
                t = 0.0
                while t < cum[-1]:
                    t1 = min(t + on, cum[-1])
                    ts = np.linspace(t, t1, max(2, int((t1 - t) / 2) + 2))
                    xs = np.interp(ts, cum, a2[:, 0]); ys = np.interp(ts, cum, a2[:, 1])
                    cv2.polylines(m, [np.round(np.stack([xs, ys], 1) * 16).astype(np.int32)], False, 255, max(1, int(width * 2)), cv2.LINE_AA, 4)
                    t = t1 + off
    return cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA) * alpha

# brzeg
coast = np.zeros((H * 2, W * 2), np.uint8)
for f in load("ne_10m_land") + [f for f in load("ne_10m_lakes") if (f["properties"].get("scalerank") or 9) <= 6]:
    for poly in rings(f["geometry"]):
        for ring_ in poly:
            a = pts(ring_)
            if inview(a): cv2.polylines(coast, [np.round(a * 2 * 16).astype(np.int32)], True, 255, int(1.1 * u * 2), cv2.LINE_AA, 4)
ink = np.maximum(ink, cv2.resize(coast.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA) * 0.8)
ink = np.maximum(ink, stroke(load("ne_10m_rivers_lake_centerlines"), 0.7 * u, 0.20, min_rank=4) * land)
ink = np.maximum(ink, stroke(load("ne_10m_admin_0_boundary_lines_land"), 0.8 * u, 0.5, dash=(4, 3)))

# lekki ziarnisty cień lądu przy brzegu (głębia jak w druku)
inner = ndi.distance_transform_edt(land > 0.5)
ink = np.maximum(ink, np.clip(1 - inner / (6 * u), 0, 1) * (land > 0.5) * 0.06)

img = PAPER[None, None, :] * (1 - ink[..., None]) + NIGHT[None, None, :] * ink[..., None]
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
dr = ImageDraw.Draw(im)
serif = lambda px: ImageFont.truetype(f"{D}/InstrumentSerif.ttf", int(px))
def sans(px, wght=400):
    f = ImageFont.truetype(f"{D}/Inter.ttf", int(px))
    try: f.set_variation_by_axes([14, wght])
    except Exception: pass
    return f
def spaced(xy, text, font, fill, track, anchor="mm"):
    widths = [dr.textlength(ch, font=font) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = xy[0] - total / 2 if anchor == "mm" else xy[0]
    for ch, w_ in zip(text, widths):
        dr.text((x, xy[1]), ch, font=font, fill=fill, anchor="lm")
        x += w_ + track
MUTED = (120, 120, 116, 255); INK = (27, 27, 27, 255)
halo = lambda xy, t, f, fill, **k: dr.text(xy, t, font=f, fill=fill, stroke_width=int(2.2 * u), stroke_fill=(244, 244, 243, 255), **k)

for name, la, lo in COUNTRY_LABELS:
    x, y = P(la, lo)
    if 0 < x < W and 0 < y < H: spaced((x, y), name, sans(7.5 * u, 450), MUTED, 2.2 * u)
for name, la, lo in SEAS:
    x, y = P(la, lo)
    dr.text((x, y), name, font=ImageFont.truetype(f"{D}/InstrumentSerif.ttf", int(13 * u)), fill=(110, 110, 106, 255), anchor="mm")
for name, la, lo in CITIES:
    x, y = P(la, lo)
    if not (0 < x < W and 0 < y < H): continue
    r = 2.2 * u
    dr.ellipse([x - r, y - r, x + r, y + r], outline=INK, width=max(1, int(1.1 * u)), fill=(244, 244, 243, 255))
    halo((x + 6 * u, y), name, sans(8 * u, 400), (70, 70, 68, 255), anchor="lm")

def dms(v, pos, neg):
    h = pos if v >= 0 else neg; v = abs(v); d_ = int(v); m = int((v - d_) * 60); s_ = (v - d_ - m / 60) * 3600
    return f"{d_}°{m:02d}′{s_:04.1f}″{h}"
for title, la, lo, side in MARKERS:
    x, y = P(la, lo)
    w2, h1, h2 = 6 * u, 8 * u, 14 * u  # tarcza: prostokąt + szpic w dół, szpic wskazuje miejsce
    shield = [(x - w2, y - h2 - h1 + 4 * u), (x + w2, y - h2 - h1 + 4 * u), (x + w2, y - h2 + 4 * u), (x, y), (x - w2, y - h2 + 4 * u)]
    dr.polygon(shield, fill=INK)
    dr.ellipse([x - 1.6 * u, y - 1.6 * u, x + 1.6 * u, y + 1.6 * u], fill=INK)
    ty = y - h2 - 2 * u
    fx = serif(19 * u); fs = sans(6.6 * u, 400)
    coord = f"{dms(la, 'N', 'S')}  {dms(lo, 'E', 'W')}"
    if side == "r":
        halo((x + w2 + 5 * u, ty - 4 * u), title, fx, INK, anchor="ls")
        halo((x + w2 + 5 * u, ty + 1 * u), coord, fs, (90, 90, 88, 255), anchor="lt")
    else:
        halo((x - w2 - 5 * u, ty - 4 * u), title, fx, INK, anchor="rs")
        halo((x - w2 - 5 * u, ty + 1 * u), coord, fs, (90, 90, 88, 255), anchor="rt")

im.convert("RGB").save(OUT, quality=88)
print("saved", OUT, im.size)
