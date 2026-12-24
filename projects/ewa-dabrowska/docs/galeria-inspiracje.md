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
