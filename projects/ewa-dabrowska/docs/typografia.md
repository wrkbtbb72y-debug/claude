# Typografia: audyt i system 8 stylów (2026-12-21)

Status: ✅ Piotr wybrał A (nigdzie wielkich liter); 21.12 wdrożone w ED Official, bez publikacji. ID stylów: `design-system.md`.
Strona dla Piotra (porównanie wersji, style, inspiracje): https://claude.ai/artifact/2BAiJN5K8YMpJvAhDxxKEf
Pliki strony: `/mnt/project-files/ewa-dabrowska/typografia/`.

> ⚠ **28.12 Piotr przemianował style:** dawny Serif XL (132 px, hero) to dziś Serif XXL, dawny Serif L (48 px) to dziś Serif XL, dawny Serif M (36 px) to Serif L, a Serif M to nowy styl 28 / 26 / 22; Serif Statement usunięty (teksty przeszły na Serif M). Niżej są nazwy sprzed zmiany; aktualne: `design-system.md`.

> Stan z Framera 28.12 (po porządkach): stylów jest 10. Serif M na telefonie ma 30 px (nie 24), Serif Statement interlinię 140% i jest też na About i w Location. Co połączono: `decisions.md` 28.12.

## Wdrożenie (21.12)

| Było | Jest |
|---|---|
| Heading 1 | Serif XL |
| Body 3, Intro Statement, Work Title | Serif L |
| Body 1, tytuły Media / Themes / Materials (ręczne 44 px) | Serif M |
| Body 2 | Serif S |
| Button, Footer Serif Link, opisy na About, miejsce / rok na liście, Go Back, PL i „/” | Sans |
| Caption big (nazwy, podpisy), Caption big L, Button Medium, menu (Footer CAPI) | Sans Medium |
| Links, Caption big Underline, Footer CAPI Active | Sans Link |
| Heading 2, Heading 3, Caption small, Caption XS | Sans S |

- 14 starych presetów usuniętych. Każdy tekst ma styl, żaden nie jest pisany wersalikami (sprawdzone na wszystkich stronach, komponentach i breakpointach).
- Teksty zmienione przy okazji: „get in touch” na „Get in touch”; materiały na kafelkach miejsc wielką literą (Alder branches, Reed, Willow, Sticks from sawmill).
- Tagi: `/work` ma teraz H1 `kmO2Y0n7v` (etykieta `pgBCekDg0` to p); opisy na About to p zamiast h4. Dwa H1 na Home zostały na porządki struktury.
- Sprawdzone na zrzutach canvasu D / T / P (Home, Work Grid i List, About, strona pracy, stopka). W podglądzie (Preview) jeszcze nie.

## Audyt ED Official sprzed zmiany

Dwa kroje: Instrument Serif 400, Instrument Sans 400/500. To zostaje. Presetów: 22 (rozmiary Desktop / Tablet / Phone).

| Preset | Krój | Rozmiar | Uwagi |
|---|---|---|---|
| Heading 1 | serif | 132/100/57 | interlinia 80% |
| Body 3 | serif | 48/40/31 | |
| Intro Statement | serif | 48/40/32 | nieużywany |
| Work Title | serif | 56/46/32 | użyty raz, strona pracy |
| Body 1 | serif | 36/32/24 | |
| Works List Title | serif | 28/28/24 | nieużywany |
| Body 2 | serif | 24/22 | |
| Heading 4 | serif | 18/16 | nieużywany |
| Footer Serif Link | serif | 20/16/16 | WERSALIKI, +.02em |
| Heading 2 | sans | 13/12/11 | WERSALIKI, -.02em |
| Heading 3 | sans | 12 | WERSALIKI, 0 |
| Caption small | sans | 14/13/13 | WERSALIKI, -.02em |
| Caption XS | sans | 12/12/11 | WERSALIKI, +.08em, 60% |
| Work Label | sans 500 | 12 | WERSALIKI, +.08em, nieużywany |
| Caption big | sans 500 | 15/15/14 | |
| Caption big L (lista) | sans 500 | 16/16/15 | |
| Caption big Underline `fl31KKH4U` | sans | 15/15/14 | podkreślony |
| Links `DqNWHRW9F` | sans | 15/14/14 | podkreślony |
| Button | sans | 15 | |
| Button Medium | sans 500 | 15 | |
| Footer CAPI | sans 500 | 14 | +.06em |
| Footer CAPI Active | sans | 14 | +.06em |

- **Wersaliki widoczne na stronie mają 5 odmian:** Heading 2 (etykiety Selected Works, About, lokalizacja na stronie pracy), Heading 3 (Practice, Get in touch), Caption small (numery na Home, Site credits, ©, Copied to clipboard), Caption XS (licznik i materiał na kafelkach), Footer Serif Link (Instagram, Facebook).
- **12 tekstów ustawionych ręcznie:** About 6 (tytuły Media/Themes/Materials serif 44px `IeTaBB_Xd`, `CWWr3QrcC`, `jHh76mFF9`; opisy sans 16/24px z tagiem h4 `vYhMsi07b`, `zX7EQ23qt`, `RgMOeCL_0`), Locations tile 4 (stary wariant „No border”: `A6GMMmz_T`, `tUDNh07Vt`, `Soi0HDBho`, `TPVF5GOPB`), etykieta Tile button `SrdltNp3Y`, Footer Bar `sFTQG3eDi`.
- Przy okazji: `/work` nie ma H1 (napis `kmO2Y0n7v` to p, etykieta `pgBCekDg0` to h2); Home ma dwa H1. Poprawić przy porządkach struktury.

## Propozycja: 8 stylów

| Styl | D / T / P | Gdzie |
|---|---|---|
| Serif XL | 132/100/56 | hasło na Home |
| Serif L | 48/40/36 | główny napis strony, tytuł pracy |
| Serif M | 36/32/24 | leady, cytat, e-mail, Media / Themes / Materials |
| Serif S | 24/24/22 | lista Practice |
| Sans | 16/16/14 | opisy, przyciski, lokalizacja, rok, linki w stopce |
| Sans Medium | 16/16/15 | nazwy prac, menu |
| Sans Buttons Medium | 16/15/14 | aktywne Grid / List |
| Serif S Link | 24/22/20 | podkreślenie na hover: tytuły w Press, „See on map” (od 29.12) |
| Sans Link | 16/16/15 | linki w tekście, podkreślone |
| Sans S | 14/14/13 | etykieta nad nagłówkiem, numery, materiał, prawa autorskie |

- **A (rekomendacja): nigdzie wersalików.** Wyjątek: skróty EN / PL. Powód: odręczne logo i szeryf są miękkie, a wersaliki konkurują z pracami; mniej wyjątków do pilnowania.
- **B: wersaliki tylko w etykiecie nad nagłówkiem**, zawsze 12px i +.08em.
- Źródła: practicaltypography.com/all-caps.html (wersaliki tylko w tekstach krótszych niż wiersz, zawsze rozstrzelone).

## Inspiracje (obejrzane 21.12)

- Bez wersalików w etykietach: jupiterartland.org, kemperart.org, calder.org, openhouse-magazine.com
- Wersaliki w małej etykiecie: anuchome.com (te same dwa fonty co u nas), ignant.com, themodernhouse.com, heathceramics.com, theinvisiblecollection.com
- Wersaliki w szeryfie (nie polecam): caiyawen.art, kinfolk.com

## Szeryf czy bezszeryf: analiza 11 stron (21.12)

Strona dla Piotra: https://claude.ai/artifact/KiKmdDT69LveDgaS4Q6jAM (pliki: `/mnt/project-files/ewa-dabrowska/szeryf-czy-sans/`).
Podstawa: strona główna i jedna podstrona każdego serwisu; w tabeli krój, który przeważa.

**Zasada:** o kroju decyduje rola, potem rozmiar. Szeryf opowiada (tytuł, hasło, cytat, nazwa pracy), bezszeryf informuje (menu, przycisk, data, miejsce, materiał, numer, etykieta).

| Strona | Duży nagłówek | Nazwa pod zdjęciem | Dłuższy tekst | Daty, etykiety | Menu, przyciski |
|---|---|---|---|---|---|
| Kemper | szeryf | szeryf (kursywa) | sans | sans | **szeryf** |
| Jupiter Artland | szeryf | sans | sans | sans | sans |
| Calder | **sans** | sans | szeryf | sans | sans |
| Openhouse | szeryf | sans | szeryf | sans | sans |
| Anuc Home | szeryf | szeryf | nie widać | sans | sans |
| IGNANT | szeryf | szeryf | szeryf | sans | sans |
| The Modern House | szeryf | szeryf | szeryf | sans | sans |
| Heath Ceramics | szeryf | sans | sans | sans | sans |
| Invisible Collection | szeryf | szeryf | sans | sans | sans |
| CaiYawen | szeryf | szeryf | sans | sans | sans |
| Kinfolk | szeryf | sans | szeryf | sans | sans |

- Strona Ewy zgadza się z większością. Instrument Serif to font nagłówkowy, u nas od ok. 22 px w górę.
- ✅ Decyzja Piotra (21.12): nazwy prac na `/work` szeryfem (Serif S), tak samo w List i Grid oraz pod zdjęciami na Home.
- Menu zostaje w Sans Medium (Piotr, 21.12: „Zostawiamy”). Wyjątek od 23.12: linki Work / About / Contact w górnym pasku są w stylu Sans (400, cieńsze), prośba Piotra.
