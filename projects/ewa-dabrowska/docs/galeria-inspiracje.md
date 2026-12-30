# Galeria na stronie projektu - inspiracje (2026-12-20)

Prośba Piotra (19.12): przykłady galerii zdjęć ze stron projektów artystów (land art, rzeźba) jako inspiracja
do galerii na stronie pojedynczego projektu w **ED Official**. Kontekst: nad galerią sekcja z dwiema kolumnami
(opis po lewej, pionowe zdjęcie po prawej); w galerii ma zostać **duży cytat** jako przerwa między zdjęciami.
Tylko research - nic nie zmienione we Framerze.

**Zrzuty w 1200 px:** pliki projektu `ewa-dabrowska/galeria-przyklady-1200/` (numery jak niżej).
Linki sprawdzone 2026-12-20.

Ocena „natywnie” (bez kodu, zasada Piotra): ✅ natywnie · 🟡 natywnie z ograniczeniem · ❌ wymaga kodu.

## Przykłady

| # | Strona | Czym się wyróżnia | Natywnie we Framerze? |
|---|---|---|---|
| 1 | Olafur Eliasson - Riverbed https://olafureliasson.net/artwork/riverbed-2014/ (zrzuty 01a, 01b) | Najpierw siatka małych miniatur w 3 kolumnach (różne proporcje, dużo bieli), niżej te same zdjęcia jedno pod drugim w dużym rozmiarze, o różnej szerokości, z drobnym podpisem pod każdym (miejsce, rok, fot.). | ✅ zdjęcia jedno pod drugim z Repeat (pole Gallery); 🟡 różne szerokości - kilka Repeatów z offset/limit (tak jak w obecnym szablonie); podpis pod każdym zdjęciem wymaga pola na podpis, a pole Gallery go nie ma |
| 2 | Formafantasma - Oltre Terra https://formafantasma.com/work/oltre-terra (02) | Tekst w wąskiej kolumnie na środku przeplatany parami zdjęć o różnej szerokości (wąskie + szerokie), numerowane podpisy, część zdjęć dochodzi do krawędzi ekranu. | ✅ para jako siatka 1fr / 2fr; ✅ tekst między zdjęciami (pola CMS); ✅ zdjęcie od krawędzi (sekcja bez bocznych paddingów) |
| 3 | Martin Hill - Fine Line https://martinhill.squarespace.com/fine-line (03) | Duże zdjęcie u góry, pod nim przewijający się pasek z cytatem, siatka 6 × 2 miniatur powiększanych po kliknięciu, dalej tekst z wyróżnionym cytatem i wideo. | ✅ pasek z cytatem - natywny Ticker; ✅ siatka; 🟡 powiększenie po kliknięciu - overlay w elemencie Repeat (bez strzałek następne / poprzednie) |
| 4 | Martin Hill - Guardians https://martinhill.squarespace.com/guardians (04) | Krótki tekst, potem równa siatka 3 kolumn z kadrami tej samej wielkości i wąskim odstępem - spokojna, „katalogowa”. | ✅ Grid 3 kolumny + Repeat; najprostsze do zrobienia |
| 5 | Chris Drury - Cloud Chambers https://chrisdrury.co.uk/portfolio/works-outside/cloud-chambers/ (05) | Intro i gęsta siatka 3 kolumn małych zdjęć - jak archiwum; dużo zdjęć na małej przestrzeni, ale słabo widać szczegóły. | ✅ jak wyżej |
| 6 | Nils-Udo - Kunst in der Natur https://www.nils-udo.com/kunst-in-der-natur/ (06) | Siatka 4 kolumn, małe zdjęcia w różnych proporcjach wyśrodkowane w komórkach, dużo bieli; szary rok w jednej z komórek dzieli siatkę na okresy - pomysł na cytat jako „komórkę” siatki. | ✅ Grid; 🟡 cytat / napis wewnątrz siatki z CMS - dwa Repeaty (offset/limit) z elementem pomiędzy |
| 7 | Tomás Saraceno - Particular Matter(s) https://studiotomassaraceno.org/particular-matters-artwork/ (07) | Strona otwiera się pokazem slajdów: jedno duże zdjęcie na szarym tle z licznikiem „1/6”, pod spodem podpis techniczny i duży tekst. | 🟡 natywny Slideshow; do sprawdzenia, czy przyjmie zdjęcia z pola Gallery w CMS (jeśli nie - slajdy trzeba wstawiać ręcznie na każdej stronie) |
| 8 | Wolfgang Buttress - Liminal https://www.wolfgangbuttress.com/liminal-river-thames-1/ (08) | Strona jak jeden slajd: zdjęcie na środku, nad nim tytuł, miejsce i rok, pod nim autor zdjęć; reszta zdjęć po kliknięciu. | 🟡 jak wyżej (Slideshow) |

## Wnioski dla strony projektu Ewy

- **Najczęstsze układy:** (a) duże zdjęcia jedno pod drugim w zmiennym rytmie (Eliasson, Formafantasma),
  (b) równa siatka 3-4 kolumn (Hill Guardians, Drury, Nils-Udo), (c) pokaz slajdów (Saraceno, Buttress).
- **Duży cytat między zdjęciami** wprost występuje tylko u Martina Hilla (cytat w tekście i pasek Ticker);
  Formafantasma przerywa zdjęcia blokami tekstu i nagłówkami. Pasuje to do obecnego pomysłu w szablonie
  `/prace/:slug` w ED robocze (duży tekst Short text pod pierwszym zdjęciem, preset Intro Quote).
- **Moja propozycja (do decyzji Piotra):** rytm jak u Eliassona / Formafantasmy, wszystko natywnie:
  1 szerokie zdjęcie → para o różnej szerokości (np. 1fr / 2fr) → **duży cytat** na pełną szerokość albo
  w prawej kolumnie → pozostałe zdjęcia w równej siatce 2-3 kolumn (jak Guardians). Kilka Repeatów z
  offset/limit, jak w obecnym szablonie; bez lightboxa i slajdów (prościej, mniej ryzyka przed 31.12).
- **Nie robić:** podpisów pod każdym zdjęciem z pola Gallery (pole nie ma podpisu) ani powiększania ze
  strzałkami (wymaga kodu). Samo powiększenie jednego zdjęcia jest natywne: Lightbox (kurs M2 7.16).

Odrzucone / niedostępne: Thomas Dambo (strona pracy to głównie tekst, zdjęcia ładują się dopiero przy
przewijaniu), Sabine Marcelis (zdjęcia nie ładują się w środowisku), Faye Toogood (brak stron pojedynczych
prac w linkach), Antony Gormley (zabezpieczenie przed botami), Studio Drift (adres przekierowuje na host
niedostępny w środowisku).

## Skalowanie zdjęć w galerii: Studio Roosegaarde, Van Gogh Path (2026-12-27)

Pytanie Piotra. https://www.studioroosegaarde.net/project/van-gogh-path, sekcja Gallery (Webflow, slider Swiper).
Odczytane z CSS i zmierzone w przeglądarce w 10 rozmiarach okna.

- **Okno od 992 px szerokości:** ramka zdjęcia ma wysokość **90vh** i szerokość 90 % slidera (slider max 2000 px, boczne paddingi 4rem = 64 px).
  Bez min i max wysokości.
- **Okno do 991 px (tablet, telefon):** bez vh. Szerokość 100 %, **proporcje 3:2**, wysokość wynika z szerokości.
- **Zdjęcie:** 100 % × 100 % ramki, object-fit **cover**, object-position **50 % 50 %**. Tak samo dla wszystkich 12 zdjęć.
- Wszystkie zdjęcia są poziome: 11 ma 3:2, jedno (11.) ok. 1,72:1. Pionowych brak, więc strona nie pokazuje, jak traktować pion.

Ile zdjęcia 3:2 jest ucięte (razem z obu stron):

| Okno | Ramka | Góra + dół | Boki |
|---|---|---|---|
| 1440 × 500 | 1181 × 450 | 43 % | 0 |
| 1440 × 867 | 1181 × 780 | 1 % | 0 |
| 1440 × 1200 | 1181 × 1080 | 0 | 27 % |
| 1920 × 1080 | 1613 × 972 | 10 % | 0 |
| 2560 × 900 | 1685 × 810 | 28 % | 0 |
| 992 × 900 | 786 × 810 | 0 | 35 % |
| 991, 810, 390 | 873 × 582, 696 × 464, 366 × 244 | 0 | 0 |

**Odpowiednik we Framerze (bez kodu, nic nie wdrożone):** Desktop: ramka Height 90vh, obraz Fill, pozycja Center. Tablet i Phone: Width Fill,
proporcje 3:2 zamiast vh. Dla zdjęć, których nie wolno ciąć: proporcje oryginału zamiast vh na każdym breakpoincie.
