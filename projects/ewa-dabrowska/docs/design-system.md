# Design system

> Snapshot z Framera: 2026-11-14. Źródło prawdy to Framer — ten plik jest mapą.
> Jeśli dodasz/zmienisz preset, token albo komponent, zaktualizuj ten plik.

## Kierunek wizualny

- **Ciemna galeria:** tło `#000`, tekst biały; sekcja Projects ma jasne tło, na którym
  „pływają” zdjęcia prac w różnych skalach (asymetryczna kompozycja, głębia przez scroll).
- **Akcent = fotografia**, nie kolor. Nie wprowadzamy kolorów akcentowych bez decyzji.
- **Typografia katalogowa:** ogromny szeryf (Instrument Serif 132px, interlinia 80–110%)
  vs. drobny, techniczny grotesk (Instrument Sans 14–15px).
- **Ruch:** płynny scroll (Lenis), efekty scroll-transform i appear (po 14 węzłów na Home),
  stopka typu „reveal”, sticky pasek „Explore projects”. Ruch jest częścią tożsamości —
  zmiany w sekcjach z triggerami robić ostrożnie (zob. framer-map.md).

## Breakpointy

| Nazwa | Szerokość | Zakres |
|---|---|---|
| Desktop Large (primary) | 1200px | ≥ 1200px |
| Tablet | 810px | 810–1199.98px |
| Phone | 390px | ≤ 809.98px |

**Wyjątek - Work w ED Official (od 2026-12-28):** zamiast Phone są dwa: **Mobile large** (500-809.98 px) i **Mobile small** (≤ 499.98 px). Różnią się tylko sekcją Locations; zmiany telefonowe rób w obu.

Kontener nawigacji: 1168px (16px marginesu na 1200). Hero: padding `60px 40px 0 40px`.
Pasek „Explore projects”: wysokość 59px, padding poziomy 100px.
**Pasek nawigacji (navi-top, ED Official): 60 px na wszystkich breakpointach** (od 2026-12-21, Piotr: niższe tło po zmniejszeniu logo; wcześniej 68 px) (Phone od 2026-12-16, Desktop / Tablet od 2026-12-17; prośby Piotra; wysokość ustawiona na instancji `top-bar` w szablonie Navi-Footer, wszystkie breakpointy). Logo w pasku: 151 × 27 px przy skali 1; od 2026-12-21 zmienna Logo scale na `top-bar` = 0,9 (Desktop, oba Tablety) i 0,86 (Phone), czyli ok. 136 / 130 px (Piotr: mniejsze o ok. 10 %).
**Boczny margines sekcji:** Desktop 40 px, Tablet 24 px, **Phone 16 px** (od 2026-12-10 wszędzie, było 60 / 32 / 20; 15-16.12 próba z 12 px na Phone, cofnięta).
**Paddingi są zawsze wielokrotnością 4** (zasada Piotra, 2026-12-30): 4, 8, 12, 16, 20, 24… Nie 13, 17, 21. Wyjątek tylko tam, gdzie
zaokrąglenie psuje układ (równanie rysunku, wyliczenie efektu przy scrollu); lista wyjątków: `decisions.md` → 2026-12-30 „Paddingi”.

**Kontener `main` nigdy nie ma paddingów** (zasada Piotra, 2026-12-13) - boczne paddingi dostają sekcje w `main`, nie `main`.

**Stała zasada (Piotr, 2026-12-12), oba projekty Framer:** treść każdej podstrony, pasek nawigacji i stopka zaczynają się
**40 px** od krawędzi na Desktop, **24 px** na Tablet, **16 px** na Phone. Liczy się suma paddingów zagnieżdżonych ramek
(np. sekcja 24 + ramka w środku 0 = 24, a nie 24 + 60). W ED Official:
- navi-top: kontrolka *Navi-main-padding* na instancji w szablonie = 36 / 20 / 12, bo `navi-row` w komponencie ma własne 4 px;
- szablon Navi-Footer ma 5 breakpointów: Desktop → 40, Tablet i Tablet landscape → 24, Phone S → 16 (footer-top, footer-bottom, kontrolka paddingNavi na top-bar = 16);
- kreski też są równo z treścią (od 2026-12-12): pod paskiem nawigacji kontrolka *Line inset* = 39 / 23 / 15 (gap wokół kreski
  + rozpórki 1 px po bokach, bo Framer nie podpina zmiennej pod padding ani piny); kreski w paskach sekcji Home i w Footer Bar
  mają piny L/R 40 / 24 / 16 (Footer Bar: warianty Phone - text&icon padding 16, bar-line piny 16).

**Maksymalna szerokość treści: 1600 px (zasada tymczasowa, Piotr, 2026-12-12).** Na razie ustawiona **tylko w pasku nawigacji** (ED Official, komponent
navi-top `kXt1_NbzS`, oba warianty): `navi-row` `n3k_QFjY7` maxWidth **1608 px** (1600 + własne 4 px paddingu z każdej strony), kreska
`Navi-line` `nfJXqgJk7` maxWidth **1600 px**, a `navi-line-wrap` `ErEdWOD9N` ma rozkład „center”. Logo, hamburger i kreska trzymają tę samą
lewą i prawą krawędź przy każdej szerokości. Powyżej 1680 px okna całość jest wyśrodkowana, np. przy 2000 px zaczyna się na 200 px.
Poniżej 1680 px obowiązują zwykłe paddingi 40 / 24 / 16. Reszta strony (sekcja listy prac 1520, intro, stopka) jeszcze bez zmian.

**ED Official - 8 stylów tekstu (od 2026-12-21, decyzja Piotra: nigdzie wielkich liter).** Jedyne presety w projekcie:

| Styl | ID | Krój | D / T / P | Interlinia | Tag | Gdzie |
|---|---|---|---|---|---|---|
| **Serif XXL** (do 28.12 Serif XL) | `M58DMX1xc` | Instrument Serif 400 | 132 / 112 / 56 | 80% | h1 | hero na Home (biały) |
| **Serif XL** (do 28.12 Serif L) | `SMF_u1Uak` | Instrument Serif 400 | 48 / 40 / 36 | 120% | h1 | tytuł strony (Work, About), nazwa pracy na jej stronie |
| **Serif L** (do 28.12 Serif M) | `XPPeAIioJ` | Instrument Serif 400 | 36 / 32 / 30 | 120% | h2 | cytaty, nagłówki sekcji, Media / Themes / Materials, e-mail, nazwa pracy w Details |
| **Serif L Italic** (nowy, 2027-01-02, tylko ED Official) | `t9TDF07k7` | Instrument Serif 400 italic | 36 / 32 / 28 | 130% | h2 | cytat Whitmana na Home (na komputerze słowa z tagiem p) |
| **Serif M** (nowy, Piotr 28.12) | `z2K7O_qxH` | Instrument Serif 400 | 28 / 26 / 22 | 130% | h3 | tytuły Practice na Home; lead na About, zdanie na stronie pracy (tag p, na stronie pracy wyśrodkowane na warstwie), nazwa miejsca w Location, nazwy na kafelkach miejsc (Work) |
| Serif S | `Q3bQosXBo` | Instrument Serif 400 | 24 / 22 / 20 | 120% | h3 | nazwy prac na `/work` (List i Grid) i Home, tytuły na kafelkach miejsc, wartości w Specifications na robocza 4 (tam tag p) |
| Sans | `hlV5_YYPM` | Instrument Sans 400 | 16 / 16 / 14 | 140% | p | opisy, okruszki, rok i miejsce (też miejsce na kafelku Locations, od 28.12), przyciski, linki w stopce, PL i „/” |
| Sans Medium | `LJseoCv22` | Instrument Sans 500 | 16 / 16 / 15 | 140% | p | numery prac |
| Sans Buttons Medium | `Nt26rFPlU` | Instrument Sans 500 | 16 / 15 / 14 | 140% | p | aktywne Grid / List (rozmiary jak Sans Buttons) |
| Serif S Link | `ekwNwRWgZ` | Instrument Serif 400 | 24 / 22 / 20 | 120% | p | podkreślenie tytułów na hover w Press i „See on map” (1 px, offset 4 px, kreska 80%) |
| Sans Link | `DqNWHRW9F` | Instrument Sans 400 | 16 / 16 / 15 | 140% | p | linki podkreślone (kreska 80%: rgba(27,27,27,0.8); rysowane kreski opacity 0.8), miejsce w dymku na mapie, aktywny język |
| Sans S | `NPt4njGbH` | Instrument Sans 400 | 14 / 14 / 13 | 140% | p | etykiety nad nagłówkami, numery, licznik i materiał, „Get in touch”, Site credits, © |
| Serif XS | `dF0AvVlI9` | Instrument Serif 400 | 22 / 20 / 18 | 150% | p | opis w Details na robocza 4; odstęp akapitów 12 / 12 / 12 |

- ⚠ **Nazwy zmienione przez Piotra 28.12.** We wpisach sprzed tej daty „Serif XL” = dziś Serif XXL (132 px, hero; nazwę wybrał Claude, Piotr może zmienić), „Serif L” = dziś Serif XL (48 px), „Serif M” = dziś Serif L (36 px). Pewne jest ID.
- ⚠ Kolory stylów Serif są tymczasowo zmienione (28.12), oryginały w `decisions.md`.
- Nowy tekst dostaje jeden z tych 10 stylów. Bez ręcznych rozmiarów, bez wersalików, bez nowych presetów „na jeden raz”.
- Kolor presetów to Text Black (Serif XXL biały). Na ciemnym tle jasny kolor ustawia się na warstwie, **także na Phone / Tablet** (repliki mają własne nadpisania; po zmianie koloru presetu sprawdzić cytat na Home).
- Podkreślenia rysowane mają stałą szerokość: „Read more” `uQzebqCsa` 79 / 79 / 74 px, „Get in touch” `gGN8_IW__` 80 / 80 / 74 px. Po zmianie rozmiaru Sans / Sans S sprawdzić, czy pokrywają tekst. (`uQzebqCsa` i `FkWyMEgp5` usunięte z Home 2026-12-30, zastąpione wspólnym linkiem ze strzałką.)
- Stare presety (Heading 2-4, Body 1-3, Caption…, Button…, Footer…, Links, Work Title, Works List Title) usunięte lub przemianowane; mapowanie w `typografia.md`.
- Tablica **Fonty** (design page `hGGeRWpBi`) usunięta przez Piotra 2026-12-31, celowo; nie odtwarzać.
- Komponenty listy prac: work-image-reveal `mgqTauKA6`, bar-line (switch) `njZpInVQw`, work-row curtain `y1tAX1jJE` (ID w `framer-map.md`).

## Kolory

**ED Official - kolory tekstu (stała zasada Piotra, 2026-12-12):** każdy czarny tekst ma token **Text Black** (`2f9d9b90-2398-41eb-84b8-65541b7b1da3`, rgb(27,27,27)),
każdy wyszarzony - token **Text Grey** (`ddd15e2b-5a19-4c64-b16d-584d754d4ba3`, **rgb(112,112,112) = #707070** od 2026-12-16, wcześniej rgb(142,142,142)). Dotyczy presetów, tekstów na stronach i w komponentach, wszystkich breakpointów.
Nie wpisuj koloru tekstu ręcznie (rgb/rgba) ani nie używaj do tekstu tokenów Ink / Night / Muted. Biel (tekst na ciemnym) bez zmian.
Wprowadzone 12.12: 10 presetów (Heading 2, 3, 4, Caption big, Caption small, Footer CAPI, Footer CAPI Active, Footer Serif Link, Intro Statement, Works List Title) i 84 teksty.
**Elementy przy czarnym tekście też Text Black** (zasada Piotra, 2026-12-12): podkreślenia, strzałki, ikony, linie pod paskami.
- Ramki (linie z wypełnieniem) - token Text Black: bar-line na Home `D23WtL5gY`, bar-line w Footer Bar `F52GXtHl6`, kreska przełącznika `zY2DMM6gd` (komponent bar-line (switch)).
- SVG i ikony obrazkowe - **Framer nie pozwala podpiąć tokenu** (warstwa SVG nie ma wypełnienia, a `var(--token…)` wpisany w kod SVG nie działa - sprawdzone 12.12). Dlatego mają kolor
  rgb(27,27,27) (wartość Text Black) wpisany w plik i **bez filtra Invert**. Przy zmianie wartości Text Black trzeba je podmienić ręcznie. Lista: podkreślenia Grid/List
  `KLzatwPsr` / `m7JJyr3cM` i strzałka ↗ `pdmLnSwik` (Projects, już były 27), w Navi-Footer: hand-underline „Get in touch” `gGN8_IW__`, Arrow-up „Back to top” (od 2026-12-28 w komponencie `ymgrea87s`, grot i linia osobno),
  ramka przycisku kopiowania `F94DteMKJ`, linie hand-rule `QY07Geo44` / `vqN5CMJLP`; ikona przy „Explore projects” `v7rRwP7Xs` (Home), koperta w Footer Bar `CiARBw6J_`.
  Wcześniej część z nich była białym SVG odwróconym filtrem Invert 100 %.
- Bez zmian (białe, przy białym tekście): strzałka works-arrow w Intro Subtext, podkreślenie „Read more” (od 2026-12-28 ukryte), ikona w pasku About (`hOnyJt4X0`).

### Rysowana strzałka - jeden wzór (zasada Piotra, 2026-12-28)
Wszędzie, gdzie pojawia się rysowana strzałka przy linku, ma być ta sama: 33 × 12 px, kreska 0,728, kolor taki jak tekst.
Obrót jest wpisany w kształt, nie używać `rotation`. Zmiana wzoru = zmiana we wszystkich miejscach naraz (i w Figmie `1136:5`).
- **Od 2026-12-28 (wieczór) strzałka to jeden komponent Drawn Arrow `E6xhKWwGt`** (do 31.12 „Strzałka rysowana (kreska)”) (Assets → Components → Buttony): warianty Spoczynek `fgMfWanRJ` i Hover `Vc3ybBiw8`, ruch (0,35 s) jest w środku. Zmiana kształtu lub ruchu = zmiana tylko tam.
- Miejsca na Home: „Explore Works”, „Read more” i „View selected works”, wszystkie przez komponent Arrow Button `wci2F3QUS` (od 2026-12-31). Nowy przycisk z tą strzałką: instancja `wci2F3QUS` (zmienne Label, Link, Text Color, Arrow Opacity).
- Położenie, wszędzie takie samo: ramka strzałki 33 × 12, right −19 i bottom −4 względem napisu, czyli liczone od jego prawego dolnego rogu.
```svg
<svg xmlns="http://www.w3.org/2000/svg" width="33" height="12" viewBox="0 0 33 12" fill="none"><g stroke="rgb(196,196,196)" stroke-linecap="round" stroke-linejoin="round" stroke-width="0.728"><path d="M 29.286 2.464 C 20.643 7.985 11.407 9.791 5.285 10.344 L 1.301 10.703"/><path d="M 22.833 0.587 C 26.21 2.007 29.569 2.261 31.708 0.868"/><path d="M 31.708 0.868 C 29.569 2.261 28.443 5.436 28.377 9.099"/></g></svg>
```

Tabela niżej opisuje głównie ED robocze.

| Token / wartość | Gdzie | Uwagi |
|---|---|---|
| `Black` token — `rgb(31,31,31)` (ID `0397fb76-20a8-4fdc-ba50-854349caca2b`) | tekst na jasnym tle | starszy token |
| **Ink** `dLrIqbBXT` — `#000000` | tło strony, hero, About, logo w wariantach Black | token (2026-11-15) |
| **Paper** `y2ty1fQ3X` — `#FFFFFF` | tekst/elementy na ciemnym, tło Projects | token |
| **ED Official, pełna lista stylów (31.12):** Text Black, Text Grey, Night `qx5IP1e3g`, Paper `qchUt9AVM`, Line `grRLMTkH4`, Light Grey `UQKPpH2Zd` (240,240,240), Paper 20 `RVedph5zL`, Paper 92 `h6jN6fWj3` (kafelek Locations na telefonie), Grafiki liniowe `nsNStuS4a` | innych stylów nie dodawać bez potrzeby | usunięte i stare wartości: decisions.md 2026-12-31 |
| **Footer Grey** `SIAOT2N4H` - `rgb(220,220,220)` | tło stopki (na razie tylko ED nowy roboczy; w ED Official dalej Line) | token (2027-01-02) |
| **Line** `Lgw6mIbcg` — `rgb(196,196,196)` | stopka, linie | token |
| **Muted** `NidFX33fI` — `rgb(122,121,121)` | podpisy (preset Caption) | token |
| `rgba(255,255,255,0.6)` | podtytuł hero | w presecie |
| **Night** `y6um7al0w` — `#1B1B1B` | tło otwartego menu (Nav Bar Open) | token (2026-11-20) |
| **Card Stone** `YJckj_u8L` - `#D4D4D3` | tło karty 1 IN SITU na `/prace` | token (2026-12-01); jaśniejsza szarość stopki |
| **Card Straw** `KfYmvQBEz` - `#E0DBD2` | tło karty 2 IN SITU na `/prace` | token (2026-12-01); słoma / piasek |
| **Card Lichen** `rTRAQlZzz` - `#D8DBD3` | tło karty 3 IN SITU | token (2026-12-01); porost / szałwia |
| **Card Clay** `TACQiqhiP` - `#DFD8D3` | tło karty 4 IN SITU | token (2026-12-01); glina / kamień |
| **Grafiki liniowe** `nsNStuS4a` (ED Official) - `#1B1B1B` | kreski wszystkich grafik liniowych: Ewa z brzozą (About), wektory Intro (Projects), komponenty „Grafika · …” (domyślny Kolor) i ich instancje | token (2026-12-18), osobny kolor tylko dla grafik; ta sama wartość co Night |
| **Light Grey** `UQKPpH2Zd` (ED Official) - rgb(240,240,240) | tło Locations i wiersza listy na `/work` po najechaniu | dawniej Row Hover Grey #F5F5F5 (do 31.12) |

Karty IN SITU: karta 1 = **Card Stone** (jaśniejsza szarość stopki; Line zostaje dla stopki), karty 2-4 = tokeny Card *. To przygaszone powierzchnie z materiałów prac,
nie kolory akcentowe - nie używać do tekstu ani przycisków. Kreski między faktami na kartach: Night 20% (`rgba(27,27,27,0.2)`).

Nowe elementy: używaj tokenów zamiast surowych wartości. Półprzezroczyste kolory (np. biel 60%) zostają w presetach.

**Ręcznie rysowane kreski** (`bar-line`, `Navi-line`): ramka z kolorem tokenu + maska SVG `DbLHd9RVP9FabMlwOttH2pGtT4E.svg`
(Alpha, cover). Maska jest w pełni kryjąca, jasność kreski ustawia **opacity warstwy** (standard: 36% dla `bar-line`,
45% dla `Navi-line`; od 2026-11-28, wcześniej 45% siedziało w pliku maski).

## Typografia - presety tekstu (tylko ED robocze; ED Official wyżej)

| Preset | ID | Font | Rozmiar D / T / P | Interlinia | Rola |
|---|---|---|---|---|---|
| Heading 1 Narrow | `j1PLXPFTE` | Instrument Serif 400 | 132 / 100 / 56 | 80% | Hero, linia 1 („Land-Art”) |
| Heading 1 Wide | `p91ikxZED` | Instrument Serif 400 | 132 / 92 / 56 | 110% | Hero, linia 2 („& Sculpture”) |
| Body | `nwB15h86E` | Instrument Serif 400 | 48 (≥ 1473) / 40 (< 1473) | 120% | Zdanie intro na Works (h1) |
| tytuły stron małe | `xWS0oOXIb` | Instrument Sans 400 | 18 | 140% | Etykieta „Projects” na Works |
| Body 2 Instrument | `pHLTmOCkW` | Instrument Serif 400 | 18 / 16 | 140% | Podtytuł hero (biel 60%) |
| Location Description | `wBoR1y4qZ` | Instrument Sans 400 (do 2026-12-06 Instrument Serif 22/28) | 16 | 24px | Krótki opis pracy w panelach Locations na `/prace`, oba breakpointy (Night, maks. szer. 520 px; 2026-12-05) |
| Location Description Underline | `tdp5QUrnQ` | jak Location Description + podkreślenie 1 px, odstęp 4 px | 16 | 24px | Opis miejsca w panelu Herd na `/prace` (cały wiersz place+desc to link do Google Maps; 2026-12-07) |
| Project Title | `o7_U9tmEL` | Instrument Serif 400, h1 (kopia Heading 1 Wide) | 56 / T 46 / P 32 (od 2026-12-09, wcześniej 72 / 58 / 36) | 110% | Tytuł strony projektu `/prace/:slug` (2026-12-09) |
| Project Body | `w_4rPdT3N` | Instrument Sans 400 (kopia Location Description) | 16 na wszystkich (od 2026-12-09, wcześniej 20 / 18) | 24px | Opis i wartości faktów w kolumnie info strony projektu `/prace/:slug` (2026-12-09, skala wg inspiracji - strona wystawy) |
| Project Label | `MR1vctVxN` | Instrument Sans **600** (od 2026-12-09, wcześniej 400), wersaliki, 0,08em (kopia Footer Label) | 12 (od 2026-12-09, wcześniej 14) | 16px | Etykiety faktów (Original title, Year…) na stronie projektu (2026-12-09) |
| Back link | `WPEuto5sz` | Instrument Sans 400 (kopia links) | 15 na wszystkich breakpointach | 145% | Przyciski „Back” na /prace i stronach projektów (2026-12-09) |
| Location Place Link | `WzheUA53C` | Instrument Sans 400 + podkreślenie 1 px, odstęp 4 px | 17 (do 2026-12-09 18) | 140% | Miejsce w wierszu tytułu paneli Locations na `/prace` (Night; 2026-12-08, wg makiety Figma) |
| Intro Quote | `DNPvqvyeg` | Instrument Serif 400 | 34 / 30 / 24 | 120% | Intro, cytat w About |
| Intro Quote 2 | `mVilCLhVZ` | Instrument Serif 400 | 24 (≥ 1440) / 30 (810-1439) / 24 | 120% / 140% / 120% | Tytuły prac w panelach Locations na `/prace` (preset Piotra, 2026-12) |
| Practice Title | `oiJIGsspQ` | Instrument Serif 400 | 24 / 22 | 120% | Pozycje listy Practice |
| Contact Email | `nwEhFmtSs` | Instrument Serif 400 | 56 / 36 / 30 | 1.15em | E-mail w stopce |
| Heading 2 | `OlIghTzTc` | Instrument Sans 400 | 18 / 16 / 15 | 100% | „Get in touch” |
| Heading 3 | `EIxkWzKdw` | Instrument Sans 400, wersaliki | 14 | 130% | Etykiety sekcji („Explore projects”, „My Journey”) |
| Heading 4 | `ZFoPtf4uS` | Instrument Sans 400 | 14 | 140% | Małe nagłówki („Practice”) |
| Meta | `jlhfHVuRU` | Instrument Sans 400 | 15 | 140% | Metadane |
| Caption | `q8a80OhDX` | Instrument Sans 400 | 14 | 140% | Podpisy pod zdjęciami prac |
| Works List Title | `EApgtYZg5` | Instrument Serif 400 | 28 | 110% | Tytuły prac w widoku List na `/prace` (h3, Night; 2026-12-06) |
| Works List Tag | `UBsXkQBV9` | Instrument Sans 400, wersaliki, 0,08em | 12 | 140% | Status w wierszu listy (Can visit; Night; 2026-12-06) |
| links | `sAkSZeyYk` | Instrument Sans 400 | 14 | 145% | Linki („Read more”, social) |
| footer small | `VPJZTLXqN` | Instrument Sans 400 | 14 / 13 | — | Stopka |
| Footer Serif Link | `SWavLCqEk` | Instrument Serif 400, wersaliki, odstęp 0,02em | 20 / 16 (<810) | 100% | Instagram / Facebook w dolnym pasie stopki B |
| Footer Label | `kR_5Nins1` | Instrument Sans 400, wersaliki, odstęp 0,1em | 12 | 16px | Nagłówek „Language” w stopce B; też numer i miejsce w wierszu tytułu paneli Locations na `/prace` (Muted); od 2026-12-06 miejsce w panelach Locations (pod tytułem) w kolorze Night 75% `rgba(27,27,27,0.75)` |
| Footer Get in touch | `eXP5KgFQR` | Instrument Sans 400, wersaliki, odstęp 0, kolor rgb(31,31,31) | 12 | 140% | Etykieta „Get in touch” w stopce (Home `XX1mW0A7e`, Navi-Footer `C1piT0kqO`) z podkreśleniem 80 px - jak w projekcie Heavy Professionals (2026-12-09) |
| Footer CTA | `t2HF7paQi` | Instrument Sans 400, wersaliki, odstęp 0,08em | 14 | 18px | „Back to top” w stopce B |
| Footer Lang | `FwhSbH8Q3` | Instrument Sans 400, odstęp 0,06em | 14 | 20px | PL i „/” w stopce B (kolor: czerń 55% / 35% na warstwie) |
| Footer Lang Active | `h5rnQvd1j` | Instrument Sans 400, odstęp 0,06em, podkreślenie 1px, odstęp 4px | 14 | 20px | Aktywny język (EN) w stopce B |
| Nav Primary | `g8gsJNo38` | Instrument Serif 400 | 88 / 72 / 52 | 100% | Nieużywany od 2026-11-20 (zastąpiony przez Nav Primary 2) |
| Nav Secondary | `N3PQzeLo4` | Instrument Serif 400 | 24 / 22 / 20 | 120% | Nieużywany od 2026-11-20 (wcześniej linki secondary) |
| Hero Eyebrow | `LXw2ZBp59` | Instrument Sans 400, wersaliki, odstęp 0,12em, biel 80% | 13 | 140% | Mały napis nad hasłem w hero |
| Hero Statement | `QNTM_UWmf` | Instrument Serif 400, wersaliki, odstęp 0,01em | 52 / 44 / 32 | 110% | Hasło w hero (h1), wyśrodkowane |
| Logo Script | `lBfVEdHOq` | Mansalva 400 (Google Fonts, OFL) — suchy pędzel; kontur 0,3 (Paper); pochylenie −8° na ramce logo | 29 (wszędzie — litery ułożone na sztywno; telefon: skala logo 0,8) | 1.3em |
| Logo Script Dark | `Tz0N5j_mX` | jak wyżej, kolor i kontur Ink (warianty Black) | 29 (wszędzie) | 1.3em | Logo „Ewa Dąbrowska” w pasku (Ink w wariantach Black) |
| Nav Primary 2 | `iESRe_5Uf` | Instrument Serif 400, wersaliki | 80 / 72 / 52 | 100% | Linki w otwartym menu (Work … Publications) — styl Piotra ze szkicu |

**Style strony 404 (2026-12-01):** 404 Work Title `eeYiKUZRH` (Instrument Serif 60 / tel. 40, 100%, h2) · 404 Work Original
`ndSqTSDEw` (Instrument Serif kursywa 22 / 18, biel 55%) · 404 Label `PSX0Fnr0a` (Instrument Sans 12, wersaliki, 0,12em, biel 55%) ·
404 Value `EF_mU3lzs` (Instrument Sans 14, Paper) · 404 Text `hv3Bt4R7b` (Instrument Serif 19 / 17, 135%, biel 80%) · 404 Nav `bUQ1zlL1w`
(Instrument Serif kursywa 18 / 16) · **404 Headline** `z95rZl8xc` (Instrument Serif 50 / T 42 / P 34, 100%, Paper;
duże zdanie po lewej na 404, 2026-12-02). Próg telefonu w tych stylach: 810 px.

Link style: `Contact Email Link` (`JrZOvXHMr`).

Link style `Sans Link Underline` (`HRmu0PwHt`, 2026-12-24): podkreślony, bez podkreślenia na hover; szablon robocza 3 usunięty 28.12, został tylko na tablicy Buttony.
**Logo w pasku nawigacji** (od 2026-12-31, sposób z kursu Klika, lekcja 6.09, „SVG jako frame”, sposób 2): ramka 160 × 26 px (proporcja zablokowana, 6,15), Fill = kolor logo, Styles → Mask → Image (Type Fill, Mode Alpha) z plikiem `content/logo/logo-navi-maska-2026-12-31.svg`. Kolor zmienia się przez Fill (Paper na ciemnym, Night na jasnym). **Grubości linii nie da się już zmienić w pasku:** trzeba zmienić ją w wersji z linii, wyeksportować nowy plik i podmienić maskę we wszystkich wariantach (lista w `framer-map.md`). Komponent Logo z linii usunięty z Framera 31.12 (Piotr). Oryginał z linii jest w Figmie (E.D. Web, node `1227:2`) i w repo `content/logo/` (`ewa-dabrowska-logo-linie-z-obrazka-2026-12-31.svg`), grubość 12,3 (= ok. 1,15 px przy 160 px szerokości).

Komponent `Nav link` (`NPrBuaq0c`, 2026-12-25): link w górnej nawigacji (zgodnie z Klika M3 6.02). Warianty: Zwykły `n4Ke_B5xJ`, Podkreślony `n2Rw9aHSJ` (strona, na której jesteś), hover Zwykłego (pokazuje podkreślenie). Podkreślenie: linia 1 px przy dolnej krawędzi pola tekstu (bottom 0, ok. 2-3 px pod literami; do 25.12 było -6 px), zmiana przez opacity (0 → 1, 0,25 s), nie przez Visible. Zmienne: Label, Link, Text color (kolor tekstu i linii). Tekst stylem Sans. W navi-top trzy instancje (Work `KrWWx0PoC`, About `UijgVUvAT`, Contact `kZ7U22Yud`); kolor podawany z wariantu paska; wariant Work/About wybierany przez przełączniki navi-top „Work aktywny” / „About aktywny”, a te przez zmienne szablonu „Navi: Work podkreślony” `Wb1IdLeH5` / „Navi: About podkreślony” `PX3pcWjNG` (true na /work, stronach prac i /about). Linki (od 2026-12-30): Work → /work, About → /about, logo → /, bez kotwic i bez płynnego przewijania (strona pojawia się od razu od góry); zmienna „Smooth scroll” włączona tylko w Contact.

Komponent `Zakładki pracy` (`wI8ReI3Da`, 2026-12-27): cała lista zakładek na stronie pracy, otwarta najwyżej jedna; na stronach używać tego, nie pojedynczych zakładek. Kontrolki: „Szerokość ekranu” (ustawić na każdym breakpoincie) i cała treść; puste pole chowa zakładkę. Location: komponent `Location - miejsce i mapa` (`WpO_XwqYO`), nazwa miejsca w stylu `Serif Place (roboczy)` (`Gb6x2WXFS`, 32 / 28 / 28 px).

Komponent `Zakładka (akordeon)` (`JXG_7P92N`, 2026-12-24): warianty Zamknięta / Otwarta (klik w wiersz przełącza), kontrolki Tytuł, 3 × Etykieta / Wartość (wiersz bez wartości znika), „Układ mobilny” (bez lewej połowy; włączone na Phone), „Logo 1-3” (od 2026-12-27: układ wybiera kontrolka „Układ treści”: Lista / Ramki (partnerzy) / 4 kolumny / Kolumny 2 × 2 (telefon); w Ramkach role to Etykieta 1-3, pod ramkami Etykieta 4 / Wartość 4; szczegóły w decisions.md). Odstępy (2026-12-27): nagłówek ma tyle samo miejsca do górnej i dolnej kreski (24 px paddingu wiersza), pod rozwiniętą treścią ok. 40 px. Rozwijanie płynne tylko z efektem Flow na wszystkich stackach-rodzicach (wrapper, sekcja, main), 0,5 s jak w komponencie. Plus w minus (2026-12-27): kreski 18 × 2 px, pozioma stoi, pionowa znika od góry do dołu (zjeżdża poza przyciętą ramkę ikony), a przy zwijaniu wraca od dołu, 0,5 s, ease.

**Fonty w użyciu:** Instrument Serif i Instrument Sans (Google, licencja OK), Syne, Inter.
ABC Diatype Trial zastąpiony Instrument Sans 2026-12-09 (wagi 300 → 400, bo Instrument Sans zaczyna się od 400; 500 bez zmian).
ABC Arizona Mix Condensed usunięty 2026-12-09 (zastąpiony Instrument Serif; zostaje tylko na tablicy „Fonty - propozycje zamienników”).

## Przyciski i linki - zasady (ED Official, przeczytaj przed robieniem przycisków)

Przyjęte przez Piotra 2026-12-24: wszystkie zasady z lekcji Klika 7.07 i 7.08 oraz spójne stany.

**Linki tekstowe (7.07)**
- Każdy link tekstowy ma styl linku (Assets → Styles → Link). To osobna grupa, inna niż style tekstowe: styl tekstowy daje krój i rozmiar, styl linku kolor, podkreślenie i hover.
- Trzy stany: domyślny, Hover, Current (strona, na której użytkownik właśnie jest).
- Prosty przycisk da się zrobić samym stylem linku: Fill, Padding (w lekcji 4 px góra i dół, 10 px boki), Radius. Budować natywnie na warstwie tekstowej, bez dodatkowych frame'ów.
- Płynny hover: Transition → Add.
- Podkreślenie: Underline, Thickness 1 px (nie Auto), Offset odsuwa kreskę. Między stanami nie ustawiać None, tylko opacity dekoracji 0, inaczej kreska znika skokowo.

**Napisy przycisków (7.08)**
- Osobny styl tekstowy na etykiety przycisków (w kursie „Action”, u nas roboczo „Button”).
- Jak najmniej stylów tekstowych. Prawie takie same łączyć, różnicę (np. kolor) ustawiać na warstwie.

**Stany**
- Spójne zachowanie na hover i klik; docelowo default, hover, focus, pressed. Styl linku nie ma pressed, więc element, który ma go mieć, musi być komponentem (warianty hover i pressed). Pressed w kursie: M2 4.07. Focus z klawiatury (Tab) daje sama przeglądarka (M4 1.04); własny wygląd focus kurs pokazuje tylko dla pól formularza, więc nic nie robimy, tylko sprawdzamy w podglądzie, czy jest widoczny.

**Menu:** linki w pasku nawigacji to komponenty z hoverem, nie zwykłe linki ze stylem (M3 6.02). Tabela niżej poprawiona 2026-12-24.

**Stan od 2026-12-31 (obowiązuje):** przyciski to komponenty z folderu „Buttony” `RZE414gIS`; podobne = jeden komponent z wariantami. Nowy przycisk: najpierw wariant istniejącego komponentu, dopiero potem nowy komponent. Pressed = wygląd hover + krycie 0,8. Zwykły link tekstowy = styl linku; podkreślenie zawsze włączone, w spoczynku kolor z kryciem 0, na hover pełny (nigdy None).

| Komponent | ID | Warianty |
|---|---|---|
| Arrow Button | `wci2F3QUS` | Drawn Arrow, Outline, Plain, Scroll Start, Scroll End |
| External Link | `qlfkiMeCo` | Title, Map Bubble |
| Project Link | `at6uL9wEd` | Previous, Next |
| Back to Top | `ymgrea87s` | Default |
| Social Icon | `fi0m2xv3L` | Facebook, Instagram (zmienna Icon Opacity: stopka 0,8, Home 1) |
| Socials | `dQ5kgrlkj` | Hero `B61GYMF1U` (22 px, gap 14 + padding 3), Footer `M1qJQmw6T` (22 px, gap 14 + padding 3, krycie 0,7); w środku dwa stacki wrapper z Social Icon, stały rozmiar wariantu (decisions.md, 2026-12-31) |
| Copy Email Button | `pbBiJejav` | Default, Copied (+ dotyk) |
| View Tab | `FqrLWyQt0` | Inactive, Active (+ stany przejściowe; pressed na Inactive i Hover) |
| Nav Link, pozycja menu | `NPrBuaq0c`, `nbbRP38xG` | wątek o pasku nawigacji |

**Wcześniejszy podział (24.12, zastąpiony tabelą wyżej) - propozycja Claude, czeka na Piotra (24.12: wróci do tego później; stylów na razie nie tworzyć)**

| Co | Elementy | Styl tekstowy |
|---|---|---|
| Styl linku | Go Back, okruszek All Works, All works, EN / PL, Instagram, Facebook, Site credits, Grid / List, miejsce z pinezką | Sans (jest) |
| Styl linku | mail | Serif L, 36 px (jest) |
| Komponent z etykietą | menu Work / About / Contact, See the work, View selected works, Explore Works, Read more, Back to Top, dymek na mapie, Previous / Next | Button (nowy, 16 px, telefon 15) |
| Tytuł w Previous / Next | nazwa pracy | Serif XL, 48 px (jest) |
| Komponent bez zmiany stylu | Zakładka (Serif L, 36 px), kopiowanie maila i ikony social (bez tekstu) | - |

- Reguła podziału: sam tekst = styl linku; tekst ze strzałką, ikoną, ramką albo rysowaną kreską = komponent, bo styl linku zmienia tylko tekst, nie ikonę. Wyjątek: menu to sam tekst, ale też komponent (M3 6.02).
- Razem 4 style tekstowe zamiast 7: Sans, Button, Serif L, Serif XL (nazwy po 28.12). Style linków: 2 zamiast 5 (bez podkreślenia i podkreślony).
- Do sprawdzenia przy robieniu: menu na ciemnym tle (kolor idzie ze zmiennej komponentu navi-top), Current przy EN / PL i Grid / List, oraz czy obecny hover „Sans Link Underline” używa opacity 0, a nie None.

## Komponenty

| Komponent | ID | Warianty | Użycie |
|---|---|---|---|
| Nav Bar | `ECLoOCCHr` | Desktop / Tablet / Phone × White, Black, Open | Górny pasek: logo + hamburger; po kliknięciu wariant Open = menu na cały ekran (zob. framer-map.md) |
| Nav Bar button | `RQhfdR2vS` | Variant 1, Black (+ gesty) | Przycisk w nawigacji; zmienna `Title` |
| Nav bar button outlined | `flntBxkgE` | Variant 1 (+ gesty) | Obrysowany przycisk („Contact”) |
| Footer Bar | `CZImlwXQG` | Desktop/Phone × Hidden/Visible | Stały pasek na dole (pojawia się przy scrollu) |
| Intro Subtext | `dLnxv11ux` | 1, 2 | Podmieniany tekst w intro (blend „difference”) |
| Read More Underline | `WMRFPcODi` | Hidden, Drawn | Animowane podkreślenie „Read more” |
| nav-primary-button | `pB54bUj0P` | Variant 1, Active (Mouse Enter / Leave), Hidden (napis schowany pod kreską — zamknięte menu) | Link w otwartym menu; hover: tło `wipe` wjeżdża od dołu, tekst zmienia kolor na krawędzi (zob. decisions.md 2026-11-21). Zmienne: Text color, Hover text color (2026-11-29) |
| ArtworkMorph404 (kod) | `ArtworkMorph404.tsx` | - | Strona 404: liniowy rysunek pracy (biała kreska), przejście „Splot” w rytmie stop-motion. Podpis i pasek są natywne (lista CMS na stronie 404) (2026-12-01) |
| work-image-reveal | `JdB4oBX5E` | Rest, Hover | Zdjęcie pracy w liście Works: na hover okienko rośnie o 6 px (boki i dół) i odsłania przycięte krawędzie (2026-11-29) |
| See on Map button | `M68gw_bsx` | Rest `doaRjGe1r`, Hover `hd3UgTN7H` | Przycisk w wierszu tytułu paneli Locations: od 2026-12-05 (późno) **bez ramki i bez paddingu, tło przezroczyste**, gap 8, napis preset links (`sAkSZeyYk`, jak „See more”) w Night + strzałka `pXDEcAPEF` (ikona `arrow-right` z „Icon Set” `Myjo9Q9bj`, wys. 10 px, kolor przez kontrolkę color); hover: opacity 0,6 (bez tła), 0,3 s. Uwaga: przycisk nie może być wyższy niż ok. 29 px, inaczej title row DL urośnie ponad 53 px i rozjedzie dokowanie kreska na kresce. Zmienne: Label `xrc2Id0qp` (domyślnie „See on Map”), Link `HDSdN7Gq_` (nowa karta). Link ustawia się w instancji - Framer nie przyjmuje `link` na samej instancji (2026-12-05). **Od 2026-12-05 (najpóźniej) nieużywany w panelach** - zastąpiony przez Panel button |
| bar-line (switch) | `Yn0CURDxK` | Visible `An3_Oc9g0`, Hidden `qoRKgkUG7` | Falista kreska pod przełącznikiem Gallery / List na `/prace` (2026-12-06). Warstwa stroke 3 px, Night, maska SVG (opacity 36% na instancji). Hidden: stroke scale 0 od lewej krawędzi; przejście tween 0,9 s. Przełączana efektem Scroll Variant na instancji (znaczniki w works-main). |
| Panel button | `B9bIeqbcp` | Primary `g72XsCd8_`, Secondary `jSgQVP0Op`, hover: `nb78UJQ54` / `WSB9wcTpC` | Przyciski w panelach Locations (2026-12-05). Wys. 40, padding 0 20, gap 12, ramka 1 px, bez zaokrągleń; napis preset links. Primary: tło Night, napis biały, strzałka → (hover: tło Ink, strzałka +3 px w prawo). Secondary: tło przezroczyste (od 2026-12-07, było Paper), ramka i napis Night, strzałka ↗, link w nowej karcie (hover: tło Night, napis biały, strzałka ↗ o 2 px). Strzałka = ikona `arrow-right-condensed` z „Icon Set” (to jest ↗; w Primary obrót 45° = →), wys. 18 px - tylko ta ikona ma kolor z kontrolki (`arrow-right` ma kolor wpisany na stałe). Zmienne: Label `SQ1veWOYm`, Link `XVsyHZynd`, **New tab** `OWu0AjEfO` (boolean, domyślnie On; działa tylko w Secondary - Primary zawsze ta sama karta; Off dla linków wewnętrznych, np. „See the work”, 2026-12-09); wariant w instancji przez `$control__variant` |
| Tile button (pill) | robocze `ek4jHcxpT`; w Official usunięty 2026-12-31, zastąpił go Arrow Button `wci2F3QUS` | Default `xXBcw0vsv`, Outline `H02rBKbms`, Filled `kDCMUruHr` (+ gesty hover) | Przycisk „See the work” w kafelkach Works i na /prace. Default = pigułka Night. Outline/Filled (2026-12-12, wzór od Piotra): bez zaokrągleń, ramka 1 px Night, padding 10/16, gap 6, napis preset Meta; Outline bez tła (hover: tło Night, napis biały), Filled tło Night i napis biały (hover: Ink). Strzałka `arrow-right-condensed` obrócona 45° (jedyna strzałka z kolorem z kontrolki). Zmienne: Label `CPTh2UPSM`, Link `MGL6S0tUA`; wariant w instancji przez `$control__variant` (ID wariantu) |
| Locations tile (Official) | `U5tFslXt5` | **Desktop** `DIpVA1LJK`, **Tablet** `ZjpzlqB7o`, **Phone** `fLsQZm3mo` (od 2026-12-16: wygląd per breakpoint edytuj w wariancie, nie w kafelku na stronie) (No border usunięty 2026-12-27). Tło: D/T biel 95 %, P biel 85 % - ustawione w wariantach | Kafelek pracy z lokalizacją na `/projects` (2026-12-13), tło Paper, bez ramki: numer i materiał (12 px, wersaliki), tytuł h3 (Instrument Serif 40), pinezka + miejsce z linkiem do Google Maps, przycisk Arrow Button (Outline, telefon Plain), grafika liniowa po prawej. Zmienne: Number, Material, Title, Location, Location link, See the work link, Graphic (SVG 502 × 349). Szczegóły i ID w decisions.md |
| work-row curtain | `iZKbp9bW8` | Rest `qEG2XU_CU` (Mouse Enter → Active), Active `yhSqFJbeu` (Mouse Leave → Rest) | Hover wierszy listy prac na `/prace` (widok List, 2026-12-09): tło Night wjeżdża od dołu jak w menu, na całą szerokość ekranu; teksty wiersza w blendzie Difference zmieniają kolor na krawędzi. Zob. framer-map.md |

Zewnętrzne: **Lenis** (smooth scroll), **Video** (np. „wszechkarmicielka-video”),
override **withLinksAfterSection**.

**navi-top** `TResx8GqO` - zmienna **Go Back** `J9MWOxwZw` (boolean, domyślnie nie; 2026-12-02): zamiast logo przycisk
„Go Back” (`Nav-back` `e6ebM4i7A`: cienka strzałka w lewo jak w „Back to top” - ramka z maską SVG w kolorze Bar color - + tekst
preset links, link `/`). Włączone tylko na stronie 404. - kolory przez zmienne: Bar color / Menu background / Menu color (domyślnie Paper / Paper / Night,
na jasnych stronach np. Works: Night / Night / Paper). Nową stronę z jasnym tłem ustawiaj tak samo, bez nowych wariantów.

Ikony: zestaw z ikonami `Copy`, `Arrow Down`, `Facebook`, `Instagram` (+ własne wektory „arrow big”).

## Zasady przy rozbudowie

- **Assets (2026-12-31):** każdy nowy komponent, styl i kolor od razu do folderu swojego typu (grafiki liniowe: Components / „Grafiki”; style tekstu: „Text Styles”, w kolejności od największego). Nic luzem w głównym poziomie. Układ folderów: decisions.md, „Assets: porządek w folderach”.

- **Z Index Overlayów:** Main ma na stronach Z Index 8, nawigacja 10. Overlay na stronie musi mieć **9**, inaczej otwiera się niewidoczny pod treścią (błąd z 2026-12-25).
- **Zdjęcia i grafiki na hover w liście prac (stała zasada Piotra, 2026-12-25):** wiersze 1-4 pokazują zdjęcie i grafikę **pod** wierszem, wiersze od 5 **nad** wierszem.
  Wyjątek: gdy wiersz stoi po przewinięciu tak wysoko, że zdjęcie nie zmieściłoby się w całości pod paskiem nawigacji (ucięłaby je krawędź ekranu albo pasek), pokazuje się **pod** wierszem.
  Zdjęcie na hover nigdy nie może być ucięte. Budowa: `decisions.md`, wpis z 2026-12-25 „Lista na Work”.
- Nowe sekcje: tło czarne lub białe, etykieta sekcji presetem **Heading 3** + linia
  pozioma (jak „Explore projects” / „My Journey”).
- Listy numerowane: wzór Practice (numer 01–04 drobnym groteskiem + tytuł **Practice Title**,
  separator linią). Numerki na Home są wyłączone od 2027-01-01.
- Podpisy zdjęć: zawsze **Caption**, oryginalny tytuł pracy.
- Brak zaokrągleń, brak cieni — estetyka płaska, drukowa.
- Nawigacja i stopka powinny trafić do **Layout Template** zanim powstaną kolejne strony.
- **Nav Bar musi mieć miejsce na przełącznik języków EN / PL** (desktop i menu mobilne) oraz na
  logotyp „Ewa Dąbrowska” + przyszły znak artystki. Docelowo 6 pozycji menu (zob. brief.md).
- **Menu = wariant komponentu, nie overlay** (2026-11-20). Nowe pozycje menu dodawaj w `nav-menu` wariantu
  primary (Desktop White) — trafią do wszystkich wariantów.
