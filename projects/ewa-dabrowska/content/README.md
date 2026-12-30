# Treści i dane

## Skąd są dane

- **Google Drive projektu** (portfolio, zdjęcia Ewy, zdjęcia prac):
  https://drive.google.com/drive/folders/1ODdjKarffSbNv4YrUwelKkm0PLBD317T
  - `zdjęcia/portfolio_Ewa_Dąbrowska.pdf` — portfolio z 09.2026 → przepisane do `sources/portfolio-2026-09.md`
  - `zdjęcia/WhatsApp Image 2026-10-03 …` (2 pliki) - zdjęcia Ewy (portret). Kopie w folderze plików projektu `ewa-dabrowska/zdjecia-ewy/` (2026-12-18): `ewa-portret-pionowy-stado-las.jpg` (1067 × 1600, Ewa w lesie między rzeźbami „Herd”, cała postać) - **Piotr prawdopodobnie chce go na About**; `ewa-portret-poziomy-stado-las.jpg` (1600 × 1067, kadr do pasa - to zdjęcie jest dziś w sekcji About na Home i w makietach About A-D). Autor zdjęć: TODO
  - `zdjęcia/images/<praca>/` — 13 folderów ze zdjęciami prac (72 pliki, stan 2026-11-14)
- `sources/` — przepisane materiały źródłowe (słowa artystki). Nie edytujemy ich; redakcje idą do `works.csv` / `bio.md`.

## `works.csv` — baza prac

Jeden wiersz = jedna praca (28 wierszy; 2026-11-28 usunięte Tancerz, Żywiciało, Homo empathicus - zgodnie z CMS). Schemat odpowiada planowanej kolekcji
CMS „Works” we Framerze. Wypełnione wyłącznie faktami z portfolio i z nazw plików na Dysku.

| Kolumna | Typ w CMS | Opis |
|---|---|---|
| `order` | number | ręczna kolejność na Work (1 = pierwsza). Ustalone: 1 „Słoneczny Stwór”, 2 „Taniec deszczu” (= „Tancerz” z listy artystki, założenie - do potwierdzenia), 3 „Herd” (Dziki); reszta od najnowszych wg roku (2026-11-29), „Kłos” (2026) na 4 miejscu od 2026-12-30; steruje tylko widokiem List, kafelki idą wg kolejności wierszy w CMS |
| `slug` | slug | z tytułu oryginalnego, bez polskich znaków, kebab-case |
| `title_pl` / `title_en` | string | tytuł oryginalny (nadrzędny) / angielski |
| `year` | string | rok lub zakres `2020–2023` |
| `category` | enum | `Land Art & Happenings` · `Sculpture` · `Drawing & stop-motion` · `Sound` — **przypisane przez Claude jako propozycja, do weryfikacji** |
| `materials` | string | materiały / technika |
| `dimensions` | string | wymiary lub opis skali |
| `location` / `country` | string | miejsce realizacji / wystawy; kraj (do mapy i filtrów) |
| `context` | string | festiwal, rezydencja, wystawa, zamówienie, stypendium |
| `collaborators` | string | współautorzy (np. Jan Sajdak) |
| `can_visit` | enum | `yes` · `gone` (efemeryczna, nie istnieje) · `private` — **czeka na artystkę** |
| `maps_url` | link | link z Map Google — do mapy prac (Exhibitions) |
| `video_url` | link | film (YouTube) — także do podstrony Film / Performance |
| `photos_drive` | link | folder ze zdjęciami na Dysku |
| `photo_credit` | string | autor zdjęć — **obowiązkowo podawać na stronie** |
| `description_pl` | richtext | `portfolio` = tekst artystki jest w `sources/portfolio-2026-09.md`; `—` = portfolio nie ma opisu; `TODO` = brak |
| `description_en` | richtext | tłumaczenie/redakcja (strona powstaje najpierw po angielsku) |
| `featured` | boolean | na stronie głównej |
| _(tylko w CMS)_ Show on Works | boolean | czy praca jest na liście `/works` (domyślnie tak; pole CMS `c4VVHNZrN`, 2026-11-29) |
| `on_site` | — | gdzie praca jest teraz użyta na stronie (pomocnicze, nie do CMS) |
| `status` | — | `draft` / `ready` (komplet, zaakceptowane) / `live` (w CMS) |
| `notes` | — | pytania i rozbieżności do wyjaśnienia (nie do CMS) |

Wymagane do `ready`: `slug`, `title_pl`, `title_en`, `year`, `category`, zdjęcia, `photo_credit`,
`description_en`, alt-tekst okładki.

## Zdjęcia — przygotowanie do Framera

Część plików z aparatu ma 10–31 MB (folder „słoneczny stwór”, „taniec deszczu”, „kłos”). Przed
wgraniem do Framera: eksport do JPG ok. 2400 px dłuższego boku, < 1 MB. Nazwa pliku: `<slug>-01.jpg`.

## Pozostałe pliki

- `bio.md` — biogram i CV.
- `awards-press.md` — nagrody, stypendia, wystawy, realizacje, filmy, prasa.
