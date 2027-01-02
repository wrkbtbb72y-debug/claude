# Mapa projektu Framer

> Snapshot: 2026-11-14 (gałąź `main`). ID węzłów pozwalają Claude od razu trafić w
> właściwe miejsce bez przeszukiwania całego drzewa. Aktualizuj po zmianach struktury.

**Nowy projekt roboczy od 2027-01-01: [ED nowy roboczy](https://framer.com/projects/ED-nowy-roboczy--iZU1nJWS9HImTmXLK83g)** `iZU1nJWS9HImTmXLK83g`. ID stron są takie jak w opisach „ED Official” niżej:
Home `augiA20Il`, Work `Fpug2BJ7t`, Work detail `U0KYpEZeK`, About `udbQn9qUn`, grafiki `qrXREeJez`, szablon Navi-Footer `eXZyJj6ik`, Works `FFbJUpHDa` (28 prac).
Kolekcji Exhibitions tam nie ma. Opisy „ED robocze” niżej dotyczą poprzedniego projektu roboczego `gMKkn1ektXgFZXROgJCy`.

## Strony

| Strona | ID | Ścieżka | Status | Layout Template |
|---|---|---|---|---|
| Home | `OQp6lSols` | `/` | opublikowana w projekcie | brak |
| Works | `qW27uWrNS` | `/prace` | w projekcie | **Strona ze stopką** `S7IqzysRp` (od 2026-11-30) |
| 404 | `nmeRmMMOt` | `/404` | w projekcie (2026-12-01) | brak (bez stopki) |
| Work (detail CMS) | `yInKXqgKX` | `/prace/:slug` (Works) | w projekcie (2026-12-09) | **Strona ze stopką** `S7IqzysRp` |

Kopia Home (2026-12-06) w osobnym projekcie **Heavy Professionals** (`1pgu05VffCG4txkvvbcD`) - inne ID węzłów, szczegóły w `decisions.md`.

### ED Official: strona Projects `/projects` `Fpug2BJ7t` (2026-12-12)

**2026-12-21: nazwy warstw „Projects” → „Work”** (strona w panelu Pages: „Work”, sekcja `Ka5q2LxFK`: „work list”, strona CMS `oVFwZQrX5`: „Work detail”, presety „Work Title” / „Work Label”, folder „Work”). Mały nagłówek intro `pgBCekDg0` = „Selected Works”. Od 2026-12-21 adres **`/work`** (strona pracy `/work/:FFbJUpHDa`), kotwica intro `work-intro` (było `projects-intro`), na Home `work-bar-hide` (było `projects-bar-hide`); w starszych wpisach niżej stare nazwy (decisions.md 2026-12-21).

**OD 2026-12-28 STRONA MA 4 BREAKPOINTY:** Desktop `ZjEaaStc1` (od 1200), Tablet `eVsIWaTfQ` (810-1199), **Mobile large `iAPKsH3K5` (500-809)**, **Mobile small `oDR5W1m24` (do 499; dawny Phone, wszędzie niżej „Phone” = Mobile small)**. **Każdą zmianę telefonową na Work rób w obu: Mobile small i Mobile large** (mają wyglądać tak samo, poza sekcją Locations).
Szablon Navi-Footer `eXZyJj6ik` (nawigacja i stopka na Mobile large = Phone S, bez zmian). Zmienna strony **View** `yCNS6gv4T`
(string, `gallery` / `list`, query param `view`).
**OD 2026-12-31 STOPKA JEST KOMPONENTEM „Site Footer” `pMQ_N0CpX`** (instancja `cabHCxLth` w szablonie; warianty Desktop `ivgnwifXs`, Tablet landscape `rb4EM_uaR`, Tablet `JO_2ZYh9I`, Phone S `LAA4NYKzf`). ID warstw stopki niżej są sprzed zamiany. Work intro section ma w środku `wrapper` `qAQdiN2pn` (max 1600).

**Stopka szablonu Navi-Footer** `Ov5Codofq` (od 2026-12-28 relative, 100vh, min 670, z-index 4; treść w `tOo7MRerk` „footer-content (paralaksa)” z efektem scrolla) od 2026-12-16 **bez własnego tła** - szare tło Line daje ramka **footer-bg** `GkfSMSAFU` w środku (absolute, z-index 0). Powód: kolor pasków Safari na iPhonie (decisions.md, 2026-12-16). Nie przywracać fill na `Ov5Codofq`.
**Paski Safari:** kolor daje zmienna szablonu „tło strony”: Home = Night (od 2026-12-31), pozostałe strony = Paper; bez ramek Safari.

**Hero na Home, stwór (2026-12-31):** `photo wrapper` `pGkiHBdZx` → **photo frame** `tDG6GJvz0` (odsunięcia góra/dół na każdym breakpoincie) → `photo` `MFrVu5cTi` (zawsze centrowane X i Y, 100%). Nie zmieniać na przypięcie do krawędzi, bo wróci skok przy zmianie szerokości; szczegóły w decisions.md. Na tablecie (od 2027-01-01) `wrapper` `bcnbz8vnR` ma 79% wysokości (min. 640 px) i stoi przy górze, a stwór ma środek Y 110%.
**Układ górnej części stopki na Desktop (2026-12-16, prośba Piotra):** footer top `HUZXPjT5m` i kolumna wideo `Q0Moqf32B` mają wys. auto (= wys. zdjęcia), lewa kolumna `lXZEmJOCT` wys. 100 % bez paddingu, więc ma wysokość zdjęcia: przełącznik PL / EN `thkIGN7KD` stoi na dole kolumny, równo z dolną krawędzią zdjęcia, a stack z mailem (info-center `LHJP0gpAl`, padding górny 32 px = wys. przełącznika + gap 12) jest wyśrodkowany pionowo względem zdjęcia. Pozostałe breakpointy mają nadpisane stare wartości (Tablet landscape: kolumny na pełną wysokość, PL / EN na dole stopki; tam mail wyśrodkowany względem zdjęcia paddingiem górnym `LHJP0gpAl` 56 px = padding dolny kolumny 24 + przełącznik 20 + gap 12, prośba Piotra 2026-12-16). Zmiana wysokości przełącznika = zmienić padding górny `LHJP0gpAl`.
**Dolny pas stopki na Phone S (2026-12-16, wg makiety Figma E.D. Web, node 826:79):** w bottom-wrap `OskdUEqA5` dwa nowe wiersze widoczne tylko na Phone S (w Desktop i tabletach ukryte): **mobile-links** `jeUm22ALF` (EN / PL `x8KD5hdTw` po lewej + ikony social `XfZKHVaOd` po prawej, space-between; od 2026-12-16 kopia Back to top `luGec0hKl` ukryta) → hand-rule-2 → **mobile-meta** `u_V3Ao59G` (©2026 `hMh3E6UUh` po lewej · Site credits `x77lVkD0y` po prawej, preset Caption small; ikony przeniesione 2026-12-16 do mobile-links: Instagram `Ql98d2pri` / Facebook `vLnP2vZwM` 20×20, gap 16 - od 2026-12-16 w stylu outlined (obrys: zaokrąglony kwadrat + wzór kreską, nie pełne wypełnienie); to ramki z wypełnieniem = token Text Black i maską z kształtem ikony (mask mode alpha), więc kolor zmienia się w panelu w polu Fill; zwykłe węzły SVG nie dawały zmienić koloru); od 2026-12-28 Facebook ma nowy kształt, plik `content/ikony/facebook-stopka.svg` („f” przesunięte w lewo 2026-12-30). Na Phone S ukryte: bottom-links `GMJK6Polv`, meta `eyHgapk5I`, footer-language `thkIGN7KD`. Linki do profili Ewy od 2026-12-30. Zmiany w Back to top / EN-PL trzeba powtarzać w kopiach. Breakpoint Phone L usunięty (Phone S = ≤ 809 px).
**Animacja dużych napisów po linijkach (2026-12-28):** komponenty `zZDztY6c6` (przy ładowaniu; Work `OCc_sbdHV`, About `VT5erw5uo`, CMS `s8hbRkuPq`) i `v_7vbcR4R` (przy scrollu; Home `gZC7g15ZV` w `BecTYsL8P`). Znacznik na Home: `va0i3twlJ`. Małe napisy nad nimi mają maski Work `ehQPJfg71`, About `JLrHYFpNf`, CMS `HGad7IUx0`. Szczegóły: decisions.md 2026-12-28. W obu projektach (ED Official i ED nowy roboczy) `zZDztY6c6` ma od 1.01.2027 jeden wariant i 2 maski (najwyżej 2 linijki), About to `HZQY2OrNg`: decisions.md 2027-01-01.

**Home, cytat w sekcji About (ED Official, 2027-01-01):** `quote` `Gao9VgtXv` (Desktop: proporcje 1,5 = wysokość zdjęcia) → sticky `JQKnxVS5y` → Desktop `quote words` `imQeTSGLk` (14 × Lead Word `GaHOswr6g`, `line 1` `dCEETIsLL`, `line 2` `XIQXzNdG3`), tablet i telefon `quote text` `pcE_i_oS5` (Text Effect linijkami). Triggery (tylko Desktop): `hybEHHZvm`. Desktop sticky top 84, wys. 76. Długość postoju = gap w `quote`: 540 (ED Official, od 2027-01-02; cytat kończy przy „Drawing & Stop-Motion”). Gaśnięcie przy wyjeździe (tylko Desktop): Scroll Transform na `JQKnxVS5y`, cel `trigger quote fade` `bxntRScPJ`. W ED nowy roboczy tablet ma ten sam układ dwóch kolumn i sticky co Desktop. Cytat Whitmana z podpisem `quote author` pod nim w `JQKnxVS5y` jest w obu projektach (ED Official `ok0OHL77X`, ED nowy roboczy `czX7LCdF9`). W ED Official od 2027-01-02 podpis jest w ramce `mask` `WXYkTMcAU`, a na tablecie i telefonie startuje od `trigger quote author` `Fd17_IXRY`. Cytat kursywą: preset Serif L Italic `t9TDF07k7` (ED Official, 2027-01-02). W ED nowy roboczy próba z komponentem ScrollRevealText: `quote scroll reveal` `cXWwF_8w3`, podpis w `mask` `Q3IL6JCVn`, start od `bmSTQ8FeT` (decisions.md, 2027-01-02). Szczegóły: decisions.md, 2027-01-01.

**USUNIĘTA 2026-12-31 (decyzja Piotra), opis historyczny - strona próbna `/home-about-proba` (ED Official, 2026-12-30):** `XSTs4AZ7j`, Draft, kopia Home z dłuższym sticky cytatu (`about-quote` `V4o9i3HtP`, `quote-track` `qxUN7s5t3`). Efekt jest już na Home (`Gao9VgtXv`, `quote-track` `yhglMoB73`); strona do usunięcia po potwierdzeniu Piotra. Szczegóły: decisions.md, 2026-12-30.

**Kopiowanie maila w stopce szablonu Navi-Footer (2026-12-19, ED Official):** email-row `BAsCk4u5H` = tekst `hNXa7TrCj` + Email-button-wrapper `YmsLyo1Gg` → Email-button `F94DteMKJ` (tło SVG, ikona Copy `xvRPmKEgi`). W Email-button niewidoczna instancja gotowego komponentu Framera **Copy Clipboard** `cHDd3U0I3` (absolute 0/0, 100 % × 100 %, z 1, fill i tekst przezroczyste, label i success puste, content = adres e-mail, aria-label „Kopiuj adres e-mail”). Wygląd przycisku bez zmian na wszystkich breakpointach. **Zmiana maila = zmień też pole content w `cHDd3U0I3`.** **Komunikat „Copied to clipboard” (2026-12-19):** klik w Email-button `F94DteMKJ` (interakcja Click → Show Overlay) otwiera Relative Overlay **copied-popup (overlay)** `Wcm0kV8P4` (nad przyciskiem, odstęp 8 px, animacja wejścia/wyjścia 0,2 s w ustawieniach overlaya) → **copied-toast** `KseiRouqp` (tło Text Black, padding 6/10, aria-live polite, interakcja Appear → Close Overlay z opóźnieniem 1,5 s = czas widoczności) → tekst `UasLOAX0G` „Copied to clipboard” (preset Caption small, kolor Paper). Natywne, bez kodu. Overlaye nie wychodzą na screenshotach - sprawdzać w Preview. **Hover przycisku + odstęp (2026-12-22):** email-row `BAsCk4u5H` ma odstęp 16 px (było 24). Ikona i Copy Clipboard przeniesione do nowego komponentu **Copy email button** `pbBiJejav` (instancja `cPAjeg8TX` w Email-button, absolute 100 % × 100 %; Email-button nie ma już własnego tła, także w replikach Tablet / Tablet landscape / Phone S - zostało tam stare tło SVG i dawało podwójną ramkę, usunięte 2026-12-25). Warianty: Default `xa5cHxTLK` (tło = ta sama ramka SVG, ikona Copy kolor Text Black, Copy Clipboard `H7EsC__ow` na wierzchu - **zmiana maila = pole content w `H7EsC__ow`**), Hover `RpXqErAkx` i Pressed `sPdyNEfXb` (warstwa **hover-bg** `dQ9eslrJn` w kolorze Night - jak tło sekcji About na Home - przycięta maską do kształtu ramki, opacity 0 → 1; ikona kolor Paper). Przejście 0,2 s ustawione na wariancie Default. Ramka SVG (tło Default) i maska hover-bg mają przycięty viewBox, więc odręczna linia przylega do krawędzi warstwy (bez pustego marginesu). Żeby przycisk wizualnie się nie zmienił, Email-button `F94DteMKJ` zmniejszony do rozmiaru dawnej ramki: Desktop i Tablet landscape 40×40, Tablet 35×35, Phone S 35×34 (wrapper `YmsLyo1Gg` bez zmian); ikona w komponencie 45 % × 47,5 % (ten sam rozmiar co wcześniej). **Potwierdzenie kopiowania (2026-12-22):** dymek „Copied to clipboard” (overlay `Wcm0kV8P4`) i interakcja Click na `F94DteMKJ` **usunięte** (prośba Piotra). Zamiast nich wariant **Copied** `sbQzu4ILz`: ciemne tło, ikona Copy wysuwa się górą, ptaszek `nQhqhRBd5` (ikona Check, kolor Paper) wsuwa się od dołu; przy powrocie odwrotnie (jak na nagraniu Piotra). Budowa: **icon-window** `DcHNddee2` (100 % × 100 %, przycina) → **icon-slider** `TJNsi2ols` (200 % wysokości, stack pionowy: cell-copy `U2yl3gyeB` z ikoną Copy, cell-check `D6nyz8c_H` z ptaszkiem). Default: slider przypięty do góry (top 0), Copied: do dołu (bottom 0) - Framer animuje przesunięcie. Click na wariancie Default: Set Variant → Copied. Powrót: na wariancie Copied interakcja Appear → Set Variant → Default z opóźnieniem 1,2 s (opóźniona akcja w Click nie działała). Przejście: tween 0,18 s na wariancie Default (poprawki 2026-12-22 wg nagrania Piotra). **Od 2026-12-30:** na tablecie i telefonie przycisk używa wariantu „Default (dotyk)” `dNpC0d4fG` (bez Hover), desktop zwykłego Default `xa5cHxTLK` (decisions.md).
**„Back to top” w stopce szablonu Navi-Footer** (od 2026-12-28 instancja `O6Jgony5u` komponentu „Back to Top (hover)” `ymgrea87s`; wcześniej ramka `axbVNZODY`) od 2026-12-15 bierze link ze zmiennej szablonu **Back to top link** `FBzsbSnLS`:
Home = `/`, Projects = `/projects#projects-intro` (Intro section `S26bLNKJM` (do 2026-12-20 „Intro-section”)). **Nowa strona na tym szablonie musi dostać własną wartość tej zmiennej** (link do górnej sekcji tej strony), inaczej przycisk nie zadziała. W main `xOk9Itpre`: Intro-section `S26bLNKJM` (od 2026-12-18 wys. **85vh** na D/T/P, gap 0; w środku **Intro hero** `xgvf_nXYu` (wys. 1fr - reszta sekcji nad paskiem) z grafikami `DBzEnhWhR`, napisami `KeeLMyGQQ` i ukrytą ramką `OtSxet19v` (Phone: padding dolny 140 px), a pod nim **view-switch-bar** `p9JAqmb4w` z przełącznikiem Grid / List) → **projects list** `Ka5q2LxFK`
(przeniesiona z ED robocze, sekcja `US1iUm93C` w wersji Desktop Large; maxWidth 1520, padding boczny D 40 / T 24 / P 16; main bez paddingów od 2026-12-13)
→ **Locations** `sB2PiVwIF` (2026-12-13, `<section>`, szer. fill, wys. 100vh, tło #E0DBD2 40 %; padding boczny D 40 / T 24 / P 16)
  **Od 2026-12-25:** instancja map frame `sfWs_OIYt` siedzi w `xvrSBsd1Q` → „map position” `f221NCSB3` → „map size” `NOH91HC_L`; rozmiar mapy ustawia się w „map size” (T: 100 % × 70vh, P: 100 % × 50vh, oba overflow clip). Szczegóły: decisions.md 2026-12-25.
  **AKTUALNA BUDOWA (2026-12-27, po porządkach; opisy niżej są historią):** sekcja `sB2PiVwIF` (paddingi 40 / 24 / 16, clip) → **wrapper** `pLJXWn4ta` (max 1600, padding górny 0 / 200 / 120, wyrównanie do prawej) →
  1) **sticky** `xvrSBsd1Q` (z 1; padding D/T 100 góra, 88 dół, P 0) = nagłówek h2 `tBi7njlhK` (na P ukryty) + „map position” `f221NCSB3` → „map size” `NOH91HC_L` → map frame `sfWs_OIYt`;
  2) **tiles** `sAbBP7wMc` (z 2, szer. 50 % / 66,67 % / 100 %, pointer events none) = tile 1-4 z kafelkami (auto), w tile 4 spacer `Z9WQGTWHJ`;
  3) **title layer (phone)** `lJJI6Vcxt` (z 3, tylko P) z h2 `MqTbS0Dhd` i gradientem. Tekst nagłówka zmieniaj w obu h2.
  **Locations na Mobile large (2026-12-28):** jak Tablet (te same warianty kafelków i mapy, wrapper padding górny 200, mapa 70vh), z wyjątkami: paddingi boczne 16; `tiles` szer. 100 %; kafelki stałe 368 px, proporcja 1,5 (na Tablecie 76 % kolumny); nagłówek z **title layer** (top 200, sticky 100vh) jak na telefonie, `tBi7njlhK` ukryty; `sticky` padding górny 178 (= 100 + nagłówek 36 + 42 odstępu), rozkład od góry.
  **Gradienty przy krawędziach ekranu (2026-12-29):** poza wrapperem, w sekcji: „edge fades” `kh5kHNXRM` (z 3) = `eLr10pzEb` góra (tylko D/T) + `Kja2ZdJLe` dół (wszędzie), gradient 20vh. Od 31.12 warstwa górna ma 100vh, a gradient kończy się na 20 %. Szczegóły: decisions.md 2026-12-29 i 2026-12-31.
  Usunięte: `aYLp96gD_`, `EmsiUsbHd`, `L8AIoLqmI`, `TaKRtC7tX`, `EiNm3UDQT`. **Klikanie:** wszystko nad mapą ma pointer events none oprócz kafelków; w map frame klikalny jest tylko dymek widocznego wariantu (nowy wariant = ustaw to samo).
  **Budowa (Piotr + Claude, stan 2026-12-13 wieczór):** Wrapper `pLJXWn4ta` (pion) → **sticky (title + image)** `xvrSBsd1Q` (pion, szer. 100 %,
  wys. 100vh, sticky top 0, z 1; od 2026-12-13 sama jest stosem pionowym wyśrodkowanym, wyrównanie do lewej, gap 40 - wewnętrzna ramka „image / title + image” `pH6v4NOXN` usunięta):
  tytuł „Discover the art on site” `tBi7njlhK` (40 px / 120 % = 48 px) → **map frame** `sfWs_OIYt` (komponent `R9mXNEqJ8`; **od 2026-12-16 ramka = wymiar rycin**: warianty 1300 × 775,5 px, ryciny 100 % × 100 % (left/top 0), Pełzacze 114,18 % × 114,18 % (powiększona do zgrania pinezki, wystaje w prawo i w dół); instancja szer. **100 %** D/T, **178,5 %** Phone, maxWidth 1403, proporcje 2,25, warianty 1424,8 × 631,9 (od 2026-12-17 wieczór, szerokie ryciny 3540 × 1570; wcześniej 91,224 % / 162,9 %) (od 2026-12-17 ryciny przycięte u góry (linia 360 px): warianty 1300 × 631,9, proporcje 2,06, wszystkie ryciny 100 % (Pełzacze już bez powiększenia), piny Y 44,76 / Pełzacze 43,16 %, sticky D/T wyśrodkowane - zob. decisions.md), **maxWidth 1280 px** D/T (od 2026-12-17; wcześniej 1040, 1205,5, 740), sticky D/T padding górny 100 px (środek pod menu), proporcje **1,67**; to samo w niewidocznej kopii `Xz6xhrCud`. Wcześniej: szer. 56 %, maxWidth 740, proporcje 1,54, ryciny 162,9 % × 150 % wystające z ramki;
  warianty **Start `lUwdp6Vsq` (domyślny, Herd z ukrytą pinezką)** · Variant 1 `pojk_CzV9` Herd · 2 `de3w75rSp` Słoneczny Stwór · 3 `cl6EQHV9i` Kłos · 4 `OGy6dXwMU` Pełzacze, pinezka w każdej warstwie, przypięta procentowo (od 2026-12-19 w ramce każdej pinezki **dymek z nazwą miejsca** + ikona Lucide External Link, link do Google Maps: Herd `PxXmE8sci`, Słoneczny `p7x6Db1yG` (link: Łąki Golędzinowskie), Pełzacze `wWlU4Cs6H`, Kłos `gIzFXZDXH` - szczegóły w decisions.md); appear „in view” na instancji, w każdym inna warstwa ryciny ma **Od 2026-12-22:** warianty „Variant 3 - koniec (bez pinezki)” `Fbc9OsgnS` / `GCSA5_KtC` (Phone) - ostatnia pineska z dymkiem znika, gdy sekcja wyjeżdża (cel: spacer `Z9WQGTWHJ`); zmiany rycin/pinezek rób też w nich.
  opacity 1; spring 0,8 s) → pusta ramka **spacer (= title height)** `L8AIoLqmI` (1 × 48 px). Spacer równoważy tytuł, a padding górny ramki sticky 40 px przesuwa całość o 20 px w dół (prośba Piotra 2026-12-13: mapa 20 px poniżej środka ekranu),
  a tytuł zawsze 40 px (gap; Piotr zmienił z 60) nad jej górną krawędzią (prośba Piotra 2026-12-13). Zmiana wysokości tytułu = zmienić też wysokość spacera. Ramka „section heading” usunięta.
  → **text** `TaKRtC7tX` (poziomo, z 2: pusta kolumna `EiNm3UDQT` + **tiles** `sAbBP7wMc`, **gap 0**).
  **2026-12-16 (prośba Piotra):** nagłówek „Discover the art on site” (ramka `EmsiUsbHd`) wyrównany do lewej na D/T/P. Na próbę tego dnia mapa i ryciny były wyśrodkowane, a kafelki na przemian - wszystko cofnięte: ryciny w map frame przypięte do lewej (left 0, wystają w prawo), mapa przy lewej krawędzi, kafelki w „column 2”. **Ramka sticky `xvrSBsd1Q` (2026-12-16, prośba Piotra „zobaczmy jak wyjdzie”):** zawartość wyrównana do góry (distribution start, wcześniej center) z paddingiem górnym **120 px** na D/T/P (wcześniej 40) - nagłówek zawsze 120 px od góry ekranu, mapa 40 px pod nim, niezależnie od wysokości okna. Spacer `L8AIoLqmI`: na D/T znów działa (sticky jest wyśrodkowany, padding górny 100), na P ukryty (stan 2026-12-27). **Phone - szybsze przejście map (2026-12-16, prośba Piotra):** w map frame `R9mXNEqJ8` 5 kopii wariantów z przejściem 0,8 s (opóźnienie 0,1 s; oryginały 1,2 s / 0,2 s): Start (Phone) `aU7KIMRa7`, Variant 1 (Phone) `qoYNEe1zT`, 2 `wdLSLHbSx`, 3 `aqMSMwmKQ`, 4 `HY6a_7d30`. Instancja na Phone (`oDR5W1m24sfWs_OIYt`) ma w Scroll Variant i wariancie startowym te kopie; Desktop i Tablet bez zmian. **Zmiana rycin / pinezek = zrób ją w obu zestawach wariantów.** **Phone - pion sticky (2026-12-16, prośba Piotra):** ramka sticky padding 0, gap 0; **od wieczora 2026-12-16:** distribution center, gap 80, padding 0, ramka tytułu wys. auto, spacer `L8AIoLqmI` 34 px (= wysokość tytułu na Phone, 28 px × 120 %) - mapa na środku ekranu, nagłówek w **stałej** odległości nad nią. (Wcześniej tego dnia tytuł był na środku przestrzeni nad mapą przez wysokości 1fr, ale na telefonie wysokość ekranu zmienia się przy chowaniu paska przeglądarki, więc odstęp skakał przy scrollu - zgłoszenie Piotra.) To samo w kopii `xqzW9nrhj` (spacer `JY4sqhkAj`). Desktop / Tablet: dalej padding 120, gap 40. **[NIEAKTUALNE od 2026-12-27: warstw `yJ0fsTUQF`, `xqzW9nrhj`, `Xz6xhrCud` już nie ma; na telefonie nagłówek jest w `lJJI6Vcxt`, na D/T w `EmsiUsbHd`]** **Nagłówek nad kafelkami (2026-12-16, wybór Piotra „tylko pod nagłówkiem”):** w Wrapperze `pLJXWn4ta` absolutna ramka **title layer** `yJ0fsTUQF` (top 200 = padding Wrappera, bottom 0, z 3, bez kliknięć) z **kopią ramki sticky** `xqzW9nrhj` (ten sam układ na D/T/P: tytuł `wCAxQPhcV`, miejsce mapy = **niewidoczna kopia instancji map frame** `Xz6xhrCud` (krycie 0, bez efektów, aria-hidden - ma zawsze ten sam rozmiar co mapa; wcześniej pusta ramka `D6geuPnuJ`, która na stronie nie trzymała proporcji 1,54 i miała 450 px wysokości, przez co nagłówek stał za wysoko i rozjeżdżał się przy scrollu - usunięta 2026-12-16), spacer `JY4sqhkAj`). Widoczny nagłówek jest w kopii; oryginał `EmsiUsbHd` ma krycie 0 i aria-hidden (trzyma miejsce, więc mapa i cele scrolla bez zmian). Kafelki (z 2) jadą nad mapą (z 1), pod nagłówkiem (z 3). **Zmiana odstępów / rozmiaru mapy w sticky = zrób ją w obu ramkach (oryginał i kopia), inaczej nagłówek się rozjedzie.** Tekst nagłówka zmieniaj w kopii `wCAxQPhcV`.
  Ramki kafelków (wys. auto, elementId + scroll target): tile 1 `K9BXUnmiZ` (`tile1`), tile 2 `wPxkunkiN` (`tile2`) i tile 3 `NBaJwlsrV` (`tile3`)
  (od 2026-12-15 każda ramka tile 1–3 ma 100vh, padding 0, kafelek przy górnej krawędzi, pusta przestrzeń pod nim; wcześniej padding górny 600/1000), tile 4 `QMnQqNo52` (`tile4`, stos pionowy, wyrównanie do prawej, padding 0: kafelek u góry + spacer `Z9WQGTWHJ` 100vh, żeby mapa trzymała się, aż kafelek zniknie za górną krawędzią); w środku instancje Locations tile. Ramki stykają się bez przerw. **Od 2026-12-16 kolejność kafelków: Herd · Słoneczny Stwór · Pełzacze (tile 3, instancja `dU6cgQFwd`) · Kłos (tile 4, `WBzJCjg2z`); w Scroll variant tile2 → V4 Pełzacze, tile3/tile4 → V3 Kłos (Phone: `HY6a_7d30` / `aqMSMwmKQ`).**
  Mapa: Scroll Variant onScrollTarget, **próg 0**, replay: tile1 → Variant 1, tile2 → 2, tile3 → 3, tile4 → 4 (te same wartości na Tablet / Phone).
  Od 2026-12-15 (kafelki 100vh) lista Scroll variant jest przesunięta o jeden: tile1→V2, tile2→V3, tile3→V4 (Intro→Start, Locations→V1, tile4→V4 ×2 bez zmian). Cel aktywuje się, gdy jego góra minie górę ekranu; ramki mają 100vh, więc obrazek N zmienia się, gdy kafelek N wjeżdża od dołu ekranu.
→ **trigger group switch-line** `OiIJwYL_Y` (2026-12-13, absolutny w `main`, góra/dół 0, szer. 1 px, ukryty) - grupa znaczników scrolla dla kreski `bar-line` `WFixoUnFc` pod przełącznikiem widoku: `trigger-switch-line-show` `y8qrb77MH` (0-30 px, kreska widoczna) i `trigger-switch-line-hide` `hZT1YmLMo` (od 30 px do końca, kreska znika). Nie usuwać - to cele efektu zmiany wariantu.
→ triggery `y8qrb77MH` (`trigger-switch-line-show`, 0-30 px) i `hZT1YmLMo` (`trigger-switch-line-hide`) dla kreski pod przełącznikiem.
- **ED nowy roboczy od 2027-01-01:** intro Work i About kończy się na kresce (84 / 80 / 82vh), odstęp pod kreską jest w paddingu sekcji niżej; na telefonach działa osobny przełącznik `Q8ifX6Prw` w sekcji `Ka5q2LxFK`, a `zJWrx6eck` jest tam ukryty. Nie ma już: `xgvf_nXYu` i `IEzvABuTe` („intro hero”), `p9JAqmb4w`, `OtSxet19v`. Cała treść intro jest prosto w `wrapper` (Work `qAQdiN2pn`, About `DDmSiT2Up`), przełącznik i kreska na absolute, `eC6DtYEe1` w `WheF2hMkF`. Work section `Ka5q2LxFK` ma wrapper `rFMmt14qf`, a w nim `Q8ifX6Prw`, `c71iNjLDr`, `uUEzf1run`. Opisy niżej i wyżej z tymi ID dotyczą ED Official. Szczegóły: decisions.md.
- przełącznik `zJWrx6eck` (w view-switch-bar `p9JAqmb4w`, od 2026-12-18 w Intro-section, nie w sekcji Projects): Grid `w78pDJNZW` / List `klgXCk_om` (Set Variable View), preset Heading 2 `XuT79LtD0`; bar-line `WFixoUnFc` (od 2026-12-22 widoczna w Grid i List, znika przy scrollu na Desktop i Tablet; na Phone od 2026-12-27 bez efektu, zawsze widoczna); **bar-line (list, static)** `om5ycbTjT` ukryta, nieużywana. Od 31.12 bez `om5ycbTjT`: usunięta (decisions.md).
- **works-columns** `c71iNjLDr` (widok Grid): 4 listy CMS z paralaksą 88/92/96/100 - `F3hhrDhwL`, `Akx3aOsV0`, `QWE0OrqFt`, `M_65dwicC`
  (filtr Show on Works = On i Works column = 1/2/3/4), w każdej instancja work-image-reveal. Phone: siatka 2 kolumny, paralaksa 92 / 98 (od 2026-12-25), kolumny width 100%. **Od 2026-12-15 na Phone:** kolumny 3-4 ukryte, kolumna 1 pokazuje prace z kolumn 1+3, kolumna 2 z 2+4 (filtr + sortowanie po Works column: kol. 1 malejąco, kol. 2 rosnąco) - szczegóły w decisions.md.
  **Tablet (2026-12-12): 3 kolumny** - kolumna 4 `M_65dwicC` ukryta, repliki kolumn 1-3 (`eVsIWaTfQ<id>`) filtrują po polu **Works column (tablet)** `qpj73toNT`.
  **Film w kafelku (2026-12-28):** pola CMS `i9vBMSApT` (film) i `OTMlk9dK7` (pierwszy kadr) → komponent `mgqTauKA6`, warianty Video 1-3 `KJi40TZx_` / `zAEnZBKqX` / `IVWTj1MoR`; od 2026-12-29 film gra w pętli, bez powrotu do zdjęcia (Video 3 = zdjęcie tylko, gdy film nie ruszy); wypełnione w The All-Nourisher (od 30.12 skrócony film bez pierwszej sceny, inny plik niż w stopce), Herd i Whirling (30.12). Szczegóły: decisions.md.
- **works-list** `uUEzf1run` (widok List, `<ul>`): **OD 2026-12-25 na D/T wiersz to jedna z dwóch instancji według numeru: 1-4 `GDnz7L5mr` (komponent `cAdTYz5rJ`, zdjęcie pod), od 5 `ls3BbgQ4Z` (komponent `lR3o7bmaK`, zdjęcie nad). Stary `U4igR1g1e` i stare elementy wiersza ukryte; na Phone stary wiersz.** Poprzednio: **AKTUALNY UKŁAD (2026-12-21, noc), D/T: [numer + tytuł w ramce info `QwMIvc487`, poziomo, gap 8, numer auto] | lokalizacja (kolumna side `cq4sXRKa4` widoczna, meta `xs1PkgvUY` ukryta) | rok | strzałka; tytuł i numer presetem Caption big L `LJseoCv22` (16/16/15). Phone: info pionowo, numer ukryty, lokalizacja pod tytułem. Grid: caption gap 8, gap zdjęcie-podpis 10.** Opis dalej częściowo historyczny: Numer **Number (01, 02…)** `eXFwda7xu` (64 px, od 2026-12-21 z pola CMS **Works no.** `rfM9YyBvb` przez numberToString z min. 2 cyframi + kropka (suffix „.”), preset `LGS6bhelZ`, Text Black - wcześniej Item Index; to samo pole w Grid: komponent work-image-reveal `mgqTauKA6` ma kontrolkę **Number** `R6an8CXHh` i tekst `ttbJ9smC3` na lewo od tytułu w caption (poziomo, gap 12), 4 instancje w kolumnach podpięte do pola; tytuł listy `hpqjD0NJd` od 2026-12-21 presetem jak tytuł w Grid `LGS6bhelZ`, Text Black, preset jak rok, Text Grey, ukryty na Phone); meta pod tytułem `xs1PkgvUY` znów widoczna na D/T, lokalizacja `UhwwNQLsn` ze skrótami państw (ten sam transform co dawna kolumna - także na Phone); kolumna side `cq4sXRKa4` (z `Vrx8uPONV`) ukryta na D/T; rok **Year (column)** `Joc0JAvEg` za info, szer. 1fr (Phone 64 px, absolute po prawej); strzałka bez zmian. Starsze opisy niżej są historią. **od 2026-12-21 (wieczorem) kolumny: rok | tytuł | lokalizacja | strzałka** - rok `Joc0JAvEg` „Year (first column)” przeniesiony na początek wiersza (D/T wyrównany do lewej, Phone bez zmian: absolute po prawej); na końcu **arrow (column)** `b1nz9_4Fn` (64 px, do prawej, padding-top 6, ariaHidden) z SVG **arrow →** `Zj5HdUThB` (32 × 12 od 2026-12-21 wieczorem, wcześniej 44 × 12; kreska 1 px #1B1B1B = Text Black), ukryta na Phone. Wcześniej tego dnia: tytuł | lokalizacja | rok - w ramce side `cq4sXRKa4` nowy tekst **Location (column, in place of category)** `Vrx8uPONV` (pole Location przez transform „convertFromString”: kraj skrócony do kodu ISO - PL, FR, SK, DE, HU, AM; lista dokładnych wartości, inne pokazują się w całości), kategoria `ym056XWK6` ukryta na D/T/P; meta pod tytułem `xs1PkgvUY` ukryta na D/T, na Phone widoczna (tam side jest ukryty, więc lokalizacja zostaje pod tytułem). **Od 2026-12-21 bez zdjęć** - ramka photos `rARqY8Wli` ukryta na D/T/P, w jej miejscu tekst **Year (right, in place of photos)** `Joc0JAvEg` (pole Year, preset jak rok, Text Grey, szer. 64 px, do prawej, zawsze widoczny, żeby kategorie stały w jednej kolumnie; Phone: absolute top 20 / right 0, padding wiersza 16 72 16 0, bez minHeight); rok i separator w meta (`hUJD5oSux`, `fLwEHBEw7`) ukryte. Opis poniżej o zdjęciach jest historyczny. Wiersz `r4inptKm3` z kurtyną hover (od 2026-12-21: instancja `VQeNYxDrF` left/right 0 = szerokość kreski top-line, było −3000; wipe `FuZYSfLNQ` w komponencie `y1tAX1jJE` kolor **Row Hover** `s0h658AY7` #F0EFEB zamiast Night; teksty wiersza bez blendu Difference - tytuł `hpqjD0NJd` Text Black, reszta Text Grey), tytułem (Works List Title), miejscem · rokiem, kategorią i zdjęciami. Od 2026-12-15 na D/T/P tylko okładka `OU2Gwmczb` w proporcji 3:2 (D/T 198 × 132, P 138 × 92; padding wiersza góra/dół 16), kafelki galerii `lcKPX0T4x` / `WJRS6rDUQ` ukryte. Phone: tekst w kolumnie po lewej (padding wiersza 16 150 16 0, minHeight 124), zdjęcie `rARqY8Wli` absolutnie po prawej (top 16, right 0). Kategoria (`side` `cq4sXRKa4`), kropka `fLwEHBEw7` i rok `hUJD5oSux` ukryte (pod tytułem samo miejsce),  Od 31.12 bez ukrytych pozostałości `VQeNYxDrF`, `cq4sXRKa4`, `rARqY8Wli`, `b1nz9_4Fn`, `U4igR1g1e` (decisions.md).
- **Linki do stron prac (2026-12-19):** ramki `work` w 4 kolumnach (`bHAhv447D`, `QC3V2BGfJ`, `cb39nHQ29`, `aWIOUmtlR`) i wiersz `r4inptKm3` linkują do `/projects/:FFbJUpHDa` (collectionItem = Slug `LvhSEknoj` z danej listy). Repliki Tablet/Phone dziedziczą.

- **Kafelki Locations (2026-12-13)** - luzem na canvasie strony, poza breakpointami (jeszcze nie na stronie): 4 instancje komponentu **Locations tile** `U5tFslXt5`: Herd `HzIxPxGhj` (wariant No border), Słoneczny Stwór `ujoc3CVyY`, Kłos `aQ0xjeyzh`, Pełzacze `qh3HM8b4D`.

### ED Official: intro Work tylko na telefonie (2026-12-26)
Zmiany tylko na Phone `oDR5W1m24` (ID w replice = `oDR5W1m24<węzeł>`). Szkice prób usunięte.
- Stwór na telefon: ramka `eC6DtYEe1` w hero `xgvf_nXYu` (ukryta na komputerze i tablecie), wektor `hWcSOpDle` (linie 1,01 i 0,92 px). Dawne grafiki `DBzEnhWhR` ukryte na Phone.
- Brzozy, krzew i trawa: wektor `jDlbP1HIm` w tej samej ramce, za Stworem (krycie 55 %, 288 × 275, left −48,99, top −52). Kopia rysunków z wariantu „Variant 10” `VxbW3NPY5` komponentu About, więc zmiana na About nie przenosi się sama. Oryginał na stronie „grafiki”: `lv932oi3_` (wektor `HJQGReFMx`). Od 2026-12-27 lewa brzoza z kępką +8 px w prawo w obu miejscach.
- Hero: padding dolny 198. Pasek `p9JAqmb4w`: kreska `WFixoUnFc` przed `switch` `zJWrx6eck`, gap 20, wysokość 23. Lista prac `Ka5q2LxFK`: padding górny 47. Sekcja `S26bLNKJM`: zIndex 1.

### ED Official: Work, intro - większa świnka (2026-12-30)
Stado `tXRDEnB9y` (od 2027-01-01 skala 0,92 od stóp): ruch `PdV0Rkkmu` (SVGNode), stary nieruchomy `I3BnvmrSE` (ukryty, zapas), mała świnka `aw61uUq3Y`. „grafiki”: `OrC3a9AqG` (stara), `Tw08poh5C` (nowa).

### ED Official: strona projektu z CMS „Work detail” `/work/:FFbJUpHDa` `U0KYpEZeK` (2026-12-28, kopia roboczej 4)
Desktop `KIhFrM5WH`, Tablet `qcYuQF3lf`, Phone `DODnGYGhz`; main `TWN1HTWJ4`:
- Intro `r1aSd6nG1`: tytuł PL `j9Iqb_Eux`, H1 `JHTwsyo1K`, okruszek `XktDimSJ1`
- Photo 1 `hVlrURCLM` → `Et3tfBPC8` (wrapper `g4IWnZW93`; bez paralaksy, cały dół: `Nag6UegRV` → `rJYAtVS1K`, gdy pole `bHN3myB4c` włączone); Statement `pX0dicp1E` (dolny padding 13/13/12 = odstęp rysunku od Photo 2): tekst `uz0uHBhO4`, grafika „line drawing” `ZDUCmaNur` (wysoka `ItNE1Ahwt`, szeroka `QDOddpHn6`); Photo 2 `SUDQMp8ga` → `wbIWmbn_h`
  - wideo na zdjęciu 1 (30.12, na razie tylko Wirowanie): „wrapper wideo (na zdjęciu)” `HOjc6az9B` w `g4IWnZW93` → Video `lfcLSHeU3`; widoczne, gdy pole „Photo 1 video” `nZZrZM2uH` jest ustawione. Pierwszy kadr `oXKCqWxSH`, opis `pMaWXsIbt`. Photo 1 musi zostać wypełnione.
  - wideo zamiast zdjęcia 2 (28.12, na razie tylko Herd): „wrapper wideo (kadr)” `G5hJMhtbc` → komponent Video `VpwICvg4r`; widoczny, gdy pole „Photo 2 video” `sqsmKJ1Wm` jest ustawione, wtedy znika „wrapper (kadr zdjęcia)” `dSj3dUK7Z`. Pierwszy kadr `CPmFZ_cN7`, opis (aria-label) `HLRxnAMeC`. Pole Photo 2 musi zostać wypełnione, bo od niego zależy widoczność całej sekcji.
- Details `qxC3OLUpN`: nazwa `gtjOA8qZZ`, miejsce `FNfikV01i`, rok `RLCV1w6Xy`, opis `oj_RvS8MK`, zdjęcie pionowe `psCqPlqDm`
- Tabs `uBq4RiHcs` → instancja `ReMN2ngNj`; galeria przesuwana `fKsVgOpXJ` (Project page gallery > 3, szerokość ze zdjęcia, ruch w ramkach, od 29.12; budowa w `decisions.md`) (stare ukryte slajdery usunięte 30.12), w niej „ekran” `Ps2q9cA6s` i wersja na telefon `Gi3mdWaOd` (tylko Phone, gdy pole `zXHYPZnk_` jest wypełnione), „miejsce na zdjęcie” `zBnjrWXWe` ma Min Height 520 / 320 px (nie usuwać: bez tego zdjęcia w slajderze są nieostre), rząd 1-3 zdjęć `kobXYFhuE`
- Project nav `MJzU5rcIv`: `wOE4Ovgjz` / `cWYX39TNK` (Project Link, od 31.12); Lenis `AJr8ftj97`; anchor contact `txldDjhxz`

**Nowe pola kolekcji Works `FFbJUpHDa`:** Photo 1 `zi0ZrPu1i`, Photo 1 show whole bottom `bHN3myB4c`, Photo 2 `Tv8ln7Dgq`; Statement graphic `mrBOKZsDQ` / tablet `XmcRSkPCC` / phone `bEnwfbQAj`; graphic is wide `W5S7QWtSQ`; Project page gallery `LQu8DwI5z`; Project page gallery (phone) `zXHYPZnk_` (pionowe zdjęcia tylko na telefon; na razie tylko Rzeźby kameralne); Artists `MiU5QQD22`; Material (project page) `D2xbNH4Jq`; Status `dtFe0ItLP`; Partner 1 `WJRVbwFzW` / `D3uPaFLDx`, 2 `CI0npfeuQ` / `giCnzt3XZ`, 3 `XOeT80sxB` / `AFpEMQGaD`, dopisek `bhG8TkaVM` / `cCNQhOYUf`; Location place `LJyjw28Cp`, description `SM_3U0RsT`, map `bp6xPWjnD`; Press (tytuł, dwie linie, link, rodzaj, źródło, data): 1 `IdmqaTfjH` `fTR_TDTgC` `FS7raNaXz` `EBmGk2oRL` `fnsMS5Vcz` `w_6U7zHfo`; 2 `yxgOhuCKh` `swGTVRrja` `rKMLgh1Ir` `hE8JXFZLI` `iQHXxRwpt` `XrMTBOulz`; 3 `EolMhpiD1` `cLabhaaKb` `nkV3qCnzX` `MiudV48kF` `we3FkMuJj` `HcNmLnKPu`; 4 `AJkKDcDgX` `wov2Jhwle` `KjaeRfErA` `y2ZvsVy5N` `yWeoUwgzB` `UatO3FtuH`.

### ED Official: STARY szablon, od 28.12 archiwum `/work-archive` (draft) `/projects/:FFbJUpHDa` `oVFwZQrX5` (2026-12-19)

**⚠ USUNIĘTA 2026-12-30 (decisions.md).** Opis zostaje jako historia; obowiązuje „Work detail” `U0KYpEZeK`.

Szablon Navi-Footer (zmienne strony od 2026-12-20 jak na About: Navi variant `X9aezXAzQ` „Navi black” (jak About i Projects od 2026-12-20; wcześniej `WyPiokuKx` „logo odręczne”) - widoczny górny pasek, tło strony Paper; Back to top link jeszcze pusty); breakpointy Desktop `xlxcDBEOM`, Tablet `pMXHuYRoD`, Phone `R8PTYx1SJ`; Lenis `D7jieyo_r`. Struktura Klika: **main** `trElzeY57` (Paper, z 8, gap 0, bez paddingu) →
- **Intro section** `U9LcI5qSU` (do 2026-12-20 „hero”; od 2026-12-20 `<section>`, wcześniej `<header>`; od 2026-12-20 ustawiony jak intro About: 88vh / Phone 85vh, padding 0/40/81/40, T 24, P 16, treść wyśrodkowana) → wrapper `fszUDL4p9` (max 1600, padding-top 40, Phone padding-bottom 140) →
  „Go Back” `S4FEtybGJ` w ramce `Q96Lx9fY4` (absolute, top 108 / Phone 92, link `/projects`, preset Caption big + link preset **Back Link** `d0WMtOXWj`) i title block `aD6GMs4vo` (gap 12 / P 8):
  lokalizacja `ivBVvWS9o` „Location (eyebrow)” (od 2026-12-20 pole Location `awK3BngDg`, wcześniej Materials; **nad** tytułem, preset Heading 2 `XuT79LtD0` jak „ABOUT”, Text Black, widoczny gdy ustawiony) → tytuł `cytPwhT64` (H1, Title (EN) `GjhOOZsyf`; od 2026-12-20 preset **Body 3** `SMF_u1Uak` 48 px jak nagłówek About, Text Black, max 417, balance; wcześniej Project Title `OKDL7wDij`).
  **Kreska podłogi** `dBilkSoWz` (2026-12-20, kopia „Ziemia (od lewego marginesu)” z About `kc3MFFlN1`: absolute left/right 40 / T 24 / P 16, bottom 37,2 / P 37,7). Ramka `xmU_M6BEy` ma wys. 346, żeby Stwór stał na kresce; od 2026-12-21 to stos pionowy wyśrodkowany (grafika na środku kolumny, jak na Projects). Tablet: spacer `FZtuy3RLl` 200 px. Phone: spacer i kolumna 3 `uTB1C1X0i` ukryte, grafika na środku ekranu.
  **Grafika pracy (absolute)** `ZhRF37Mu4` (jak „Images Absolute” na About: left/right 40, bottom 28,5 (Phone 29), wys. 200, poziomo; od 2026-12-21 widoczna, gdy w CMS jest ustawione pole **Graphic (line drawing)** `GrAph1cLn`) → kolumna `1 - Słoneczny Stwór` `xmU_M6BEy` (1fr, wys. 346, stack pionowy, wyśrodkowany, do dołu) z ramką **Grafika z CMS** `sP6YgNy9d` (270 × 356, wypełnienie = pole `GrAph1cLn`) + spacer `FZtuy3RLl` (417, Tablet 200, Phone ukryty) + `uTB1C1X0i` (1fr, Phone ukryty). Dawny wektor `qL7kbHxoY` usunięty. Szczegółowy układ kolumn sekcji Details: info `pm9ps1diP` 2fr, media `Jr4tuVqWH` 1.33fr (jak About); w info content został tylko duży napis (Short text) i ukryty Description.
- **Details section** `DeadeFaKh` → wrapper `fHbIvaXmA` (poziomo, gap 24, na Phone pion i zdjęcie na górze; od 2026-12-20 podział 2fr / 1fr jak Section 2 na About): lewa kolumna `pm9ps1diP` (2fr) (sticky `aNM2B7nm5`: Description `UqSrBgo9h`, zastępczo Short text `wVjEKuoYh` (od 2026-12-20 preset Body 1 `XPPeAIioJ` 36 px, max 540, kolor `y6um7al0w` - jak lead w Section 2 na About `N6gdawDie`; Description we wszystkich pracach Official jest pusty, więc zawsze widać Short text), fakty `AdNowhqb2` z etykietami **Project Label** `UUGsMB4w5`, linki `NMxwfHWXv`, Credits `hgfvsKQHi`) i prawa `Jr4tuVqWH` (sticky `tv2Au6LvW`: Portrait image `uqE_yOOWk`, zastępczo Cover `PeUVNdUlo`).
- **Gallery section** `DCgNK3Uzp` (widoczna, gdy Gallery ma zdjęcia) → wrapper `Wg9mUrFkz`: szerokie zdjęcie `Kat5EjQBL` (pierwsze z galerii) → duży napis `KboyxFzNI` (Short text, Body 1, po prawej) → pary `VtmPBIJGI` (reszta zdjęć, 2 kolumny / Phone 1).
- Do zrobienia: zmienna szablonu Back to top link dla tej strony, metadata title.

Komponenty (Official, 2026-12-12): **work-image-reveal** `mgqTauKA6` (Rest `KiyCdCMQm`, hover `QId4wbNB4`, **Static (bez hover)** `lGKF24aRz` - od 2026-12-15 używany na Phone, od 2026-12-17 na wszystkich breakpointach), **bar-line (switch)** `njZpInVQw`
(Visible `bMvGiCha0`, Hidden `Gw1NccVAS`), **work-row curtain** `y1tAX1jJE` (Rest `LUF6s6v8j`, Active `lILmpthBx`).

CMS w Official: **Works** `FFbJUpHDa` - 27 prac (bez pustego szkicu), te same pola co w robocze, inne ID. Najważniejsze: Title `W9dTpoMPQ`,
Slug `LvhSEknoj`, Show on Works `xEuM54mgH`, Year `M2WFSGrF4`, Category `DelUlOiiY`, Cover image `ENeVKrdEC`, Cover image (tablet) `SYGompCql` i Cover image (phone) `MlbTshKKU` (opcjonalne, Grid; puste = Cover image), Gallery `FWmJ_rvoi`,
Location `awK3BngDg`, Works column `sRg13SFmy` (1 `eg_5MpcMi`, 2 `BB8DmFgJr`, 3 `EoCvA5_90`, 4 `nQRtEzFKr`), Works column (tablet) `qpj73toNT` (1 `dOYU4lHag`, 2 `Dv3lgnVb9`, 3 `hROvtEZyl` - kolumna w siatce na Tablecie), Previous / Next work `m0Ve1j61z` / `npJbQ9T1t`.

Design page (brudnopis): **Robocze** `juyxNVARq` — wersje robocze stopki, About,
„work-grid — B Index”, sticky-icon, read-more.

Na „Robocze” są też ramki z próbkami fontów do logo (2026-11-20): **Logo — próbki pisma odręcznego**
`G1f2KF0Xw` (18 cienkich) i **Logo — próbki: grubsza kreska** `hX2pKSrmR` (31 pędzelkowych / grubszych), **Logo — próbki: ekspresyjne**
`LvcJ1oVNL` (40 surowych, markerowych, graffiti) oraz **Logo — próbki: pióro / pędzel** `diU0NpTmC` (z pochyleniem i bez).

Design page: **Fonty — propozycje zamienników** `IC_Z5ffzI` — próbki darmowych fontów (2026-11-15).

Layout Templates: **Strona ze stopką** `S7IqzysRp` (2026-11-30, na razie tylko `/prace`) - breakpoint Desktop `s0jbmt45R`
(tło Paper, stack pionowy, overflow clip). Kolejność: **navi-top (szablon)** `ivAe2vpXt` (od 2026-12-06; instancja navi-top, absolute top/left/right 0, z-index 10, te same ustawienia co dawny pasek strony `Cxpmcf8o_`: Night / Night / Paper, padding 18 56; **od 2026-12-09 bez appear**, a wariant menu-closed `lmfEqZApa` komponentu też bez appear - wysuwa się tylko na Home) → Footer Bar `fHNtYtFs6` (fixed, z-index 9, pointer events none;
Scroll Target: `footer-bar-hide` → Desktop Hidden, `footer-revealed` → Desktop Visible) → znacznik **footer-bar-hide**
`ZtGPXlvOI` (1 px) → treść strony (Placeholder `jZ_XwmrH4`) → znacznik **footer-revealed** `l75qHsNQe` (1 px, Paper,
z-index 5) → **Footer** `QSxr6FIow` = kopia stopki z Home (sticky dół, 100vh, min 670 px, z-index 4).
Odsłanianie jak na Home: treść strony musi mieć własne nieprzezroczyste tło i z-index > 4 (na `/prace`: ramka
**main** `Oy88vd5im`, `<main>`, Paper, z-index 5, overflow clip). „Back to top” `d0rsFhg6Z` → `/prace#footer-bar-hide`.
⚠ Stopka w szablonie to **kopia** (zwykła ramka), nie komponent - zmiany w stopce Home (`NMyUr1YCD`) trzeba
powtórzyć tutaj. Linter pokazuje ostrzeżenie o nachodzeniu footer-top / footer-bottom (-358 px) - to pomiar canvasu
szablonu, screenshot stopki jest poprawny.
Na screenshocie strony stopki nie widać (siedzi przyklejona pod treścią) - to normalne. **Od 2026-12-06 Footer Bar szablonu `fHNtYtFs6` jest ukryty** (na `/prace` się nie
pokazywał) - pasek siedzi na stronie `/prace` jak na Home: instancja **footer-bar-fixed** `gPF9VAHTu` w breakpoincie (fixed, top 0,
z-index 9, pointer events none; Scroll Target: znacznik `vhcO8vegF` (`#works-bar-hide`, absolute na górze works-main) → Hidden,
znacznik `ZRXD_ROjH` (`#works-footer-revealed`, absolute na dole works-main) → Visible). Znaczniki szablonu zostają (kotwica Back to top). Skill Framera: **`ewa-brand`** `QIgqMpnwt` (on-demand).

## CMS (od 2026-11-15)

**Works** `jkOY2Zimh` — 28 prac (do 2026-11-28: 31) (z `content/works.csv`, fakty po angielsku). Pola (ID):
Title `WzOlAO5cq` · Slug `QoWpilZnw` · Original title `y44E_IcMd` · Order `GVnHfz3yR` ·
Featured on Home `tG4628spA` · **Show on Works** `c4VVHNZrN` (Toggle, domyślnie On; filtr list na `/works`) · Year `q0COQSAiL` · Category `GLfRDJsQD` (enum: Land Art & Happenings
`ZY2J1ZJuX`, Sculpture `OLOMNw4U6`, Drawing & stop-motion `u7n5Amtxe`, Sound `kqMwgvwz7`) ·
Cover image `DxHd9Q0PN` · Gallery `NYI0ZAt_H` · Description `NM5SrvrVs` (puste) · Materials `iGwXHAKjU` ·
Dimensions `SSPzrvI4E` · Context `c28BHMS4b` · Collaborators `ZUuWu0sXo` · Location `CkNmLthkp` ·
Country `GYOtKiSnZ` · Can visit `bP3XnnkGZ` (puste) · Google Maps `rzQH2k1i0` · Video `Dy1n8eRUL` ·
Photo credit `NoEk5UhCp` · Photos source (Drive) `ICFIO1h2q`. · **Strona projektu (2026-12-09):** Portrait image `ikLx1sS0n` (pionowe zdjęcie sticky; puste = Cover image przycięty do 4:5) · Gallery row 4 `hZlGt0IVA` (enum: Pair `RyvnqRM5M` (nazwa opcji w CMS nadal „no gap”, ale od 2026-12-09 para ma gap) - domyślnie / Wide `Xa3lCc0ug`). · **Strona 404 (2026-12-01):** Title (EN) `zjoWU01jl` · Short text `KKaauZv8E` · Previous work `qxkq52G0f` / Next work `qXdUyc1fB` (referencje, kolejność rysunków, w kółko) · 404 no. `QxpxN6Wd9` · Key `GDF5fMUOd` (string = slug; do filtrów i Set Variable). · Works column `a4BoxkOG2` (enum 1-4 - kolumna na `/works`, Desktop Large) · Works offset `LJMNedZO8` (enum Top / Nudge / Middle / Bottom - przesunięcie zdjęcia w dół na `/works`, Desktop Large) · Grid size `TGoD3Ahi_` (enum Large / Medium / Small - rozmiar zdjęcia na `/works-2`) · Column `CUp2nDYZa` (Left / Right - kolumna na `/works-2`).

**Exhibitions** `T6szg68Z3` — 18 wystaw. Pola: Title `rqF5Iwx_r` · Slug `eiaa4zvBL` · Year (number)
`VzrrcKmZt` · Venue `N7AuqP9nD` · City `p75Rs9FWW` · Country `qQ9KgIhrq` · Type `VtyAOyIX1` (Solo,
Group, International, Festival, Open-air) · Link `mM2hTlwr3`.

## Strona Works `/prace` `qW27uWrNS` (dawniej `/works`; Layout Template „Strona ze stopką” od 2026-11-30) (breakpointy Desktop `tGNBX0wX_`, Desktop Large `VtETNlscV`, Tablet `cLh1ptabp`, Phone `kp7q3ZJFG`)

Breakpointy (2026-12-04): Desktop `tGNBX0wX_` (≤ 1439 px, primary) i **Desktop Large Primary** `VtETNlscV` (≥ 1440 px, replika).
**Tablet i Phone (2026-12-09):** Tablet `cLh1ptabp` (810-1199) i Phone `kp7q3ZJFG` (≤ 809), repliki Desktopu; Desktop teraz 1200-1439.
Nadpisania: works-main `W2sobAmNN` padding boczny T 32 / P 20. **Phone:** works-columns `AxDnxynVv` = grid 2 kolumny (gap 40/16, padding 32/0/120/0),
kolumny gap 48 i **bez paralaksy** (`parallaxEffect` null). Lista (widok List): T - zdjęcia 88 px, kategoria `FQonh0puf` 150 px;
P - wiersz `K3gjPpJap` pionowo (gap 12): tytuł/miejsce/rok → kategoria → zdjęcia 76 px.
⚠ Sekcja Locations `uUDtekXyR` na Phone **jeszcze niedopasowana** (sztywne px animacji sticky - mapa i panele obok siebie, tekst ucięty).
**Szablon „Strona ze stopką” `S7IqzysRp`:** breakpointy Desktop `s0jbmt45R` (≥ 1200), Tablet `r4Oz1sLKw`, Phone `L27YAYNom`.
navi-top `ivAe2vpXt` jak na Home (T padding 18/20; P 12, Line inset 16, Arrow scale 0,7, Back gap 2, pozostałe kontrolki z Home Phone).
Stopka: footer-top `M_fSPXRNs` padding T 120/32/60/32, P 100/20/40/20; P: `iduELNPQG` pionowo (gap 40), wideo `IbZmjEP2u` 320 px wys.,
email-row z zawijaniem; footer-bottom `ekLgvhKcb` boki T 32 / P 20; meta `aZCflgMmK` T space-between, P pionowo (gap 8).
**Od 2026-12-04 Desktop ma ten sam układ co Desktop Large** (paddingi, gapy, stacki, widoczność - zob. decisions.md), więc opisy
„tylko Desktop Large” / „na Desktop ukryta” niżej są historyczne.

Pasek: od 2026-12-06 pochodzi z szablonu (`ivAe2vpXt`, zob. Layout Templates). Dawna instancja na stronie `Cxpmcf8o_` usunięta.


Od 2026-11-30 padding i tło przeszły z breakpointu do ramki **works-main** `W2sobAmNN` (Desktop 160/120 px,
Desktop Large 260/60/160 px, gap 40, Paper, z-index 5), bo przy szablonie breakpoint nie ma własnego paddingu.
**Stan od 2026-11-30:** Content = **intro** `Ygbxur3Y3` + **works-columns (parallax)** `AxDnxynVv`, widoczne na **obu**
breakpointach. Sekcje **featured-tiles** `SjTZdp40g` (kafelki „Latest project” i „Projects map”) oraz **works-grid**
`Wh3PMAP_y` zostały **usunięte** (prośba Piotra) - opis niżej jest historyczny. Pole CMS Works offset nie jest już nigdzie używane.

**Przełącznik = „Grid / List” (2026-12-07):** tekst `aquSvwxTG` „Gallery” → **„Grid”** (oba breakpointy; nazwy ramek i wartość
zmiennej View = „gallery” bez zmian). Na DL tekst „List” `BvaIEMU6H` miał stałą szerokość 58,5 px - teraz auto, więc kreski
(przypięte lewo/prawo 0 do zakładki) mają dokładnie szerokość napisów.
**Widok List (2026-12-06, działa):** zmienna strony **View** `gZoeqLUl3` (string, start „gallery”, parametr adresu `view` - więc
`/prace?view=list` otwiera od razu listę). Klik w **gallery-tab** `dF3USK9XW` / **list-tab** `ykRHnUXyJ` (nowa ramka wokół „List”
`BvaIEMU6H`, z własną kreską **active-underline** `I9C2xjhTd`) = akcja Set Variable (View = gallery / list). Kreski i widoki mają
`visible` z warunku View = list (galeria: zaprzeczenie). **works-columns (parallax)** `AxDnxynVv` (+ replika DL) widoczne w Gallery (Appear On Mount: od 2026-12-09 opacity 0 → 1, y 60 px, **1,6 s, ease [0.16, 1, 0.3, 1]** na wszystkich breakpointach - było 24 px / 0,8 s; works-list od 2026-12-09 tak samo: y 60, 1,6 s, ta sama krzywa, na wszystkich breakpointach (na DL wcześniej bez animacji). Krzywa [0.45, 0, 0.15, 1] testowana i odrzucona przez Piotra);
**works-list** `s3ZAx8Q9h` (lista CMS Works, htmlTag ul, filtr Show on Works = On, kolejność ręczna jak w CMS, padding dolny 240,
ten sam Appear co kolumny: y 60, 1,6 s) widoczna w List. Wiersz **work-row** `K3gjPpJap` (poziomy, gap 24, padding 20/0/48/0; kreska górna = warstwa **top-line** `uJiwaRaKP`: absolute, góra/lewo/prawo 0, wys. 1 px, Line,
widoczna gdy **Item Index > 1** - Framer numeruje od 1, więc pierwszy wiersz jest bez kreski, 2026-12-06)
= thumb `N37sQ8Fvw` (212 × 141, Cover image) + info `PIGuaeYhs` [Title `wy4Oxw7w9` (preset Works List Title, h3) + meta `k5Yrv0UdL`:
Location `Iadhed_SN` · `JcFWBkwJr` · Year `jycpjfhru` (Caption, ukryte gdy puste)] + side `FQonh0puf` [Category `pv_NEIquR`
(Caption, nazwa opcji) + **status** `AtjQe7jTl` (ramka 1 px Line, preset Works List Tag, tekst z pola Can visit: On view /
No longer exists / Private location) - **ukryty**, bo pole jest puste we wszystkich pracach + **arrow** `UST2pXncf` (34 × 34, ramka 1 px,
SVG ↗, na razie bez linku - ozdoba)].
**Odstęp (2026-12-06):** gap ramki `US1iUm93C` = 0 (było 60 na obu breakpointach); te 60 px to teraz górny padding
**works-columns (parallax)** `AxDnxynVv` (padding 60/0/240/0, D i DL). works-list nie ma górnego paddingu - pierwsza kreska listy
stoi tuż pod paskiem przełącznika.
**Wiersz listy wg inspiracji (2026-12-08, NAJNOWSZE dla work-row):** kolejność: info (tytuł + miejsce · rok, 1fr) → side/kategoria `FQonh0puf` (1fr, do lewej)
→ **photos** `oyWICd9pY` (poziomo, gap 8, do prawej) = thumb `N37sQ8Fvw` (Cover image, kwadrat 128 × 128, DL 144) + **gallery tile** `xr54_1UhG`
(128 / DL 144, Repeat po polu **Gallery** `NYI0ZAt_H` z limitem **2** (od 2026-12-10, było 3), fill = pole Image `MWuM94tbI`). **Zasada: maks. 3 zdjęcia w wierszu listy** (okładka + 2 pierwsze z Gallery). **Pierwszy wiersz (od 2026-12-11):** okładka + **gallery tile wide** `UEpKondT1` (Repeat Gallery z limitem 1, widoczny gdy Item Index = 1; szer. D/DL 248 = 2 × 120 + gap 8, T/P 160 × 76 = 2 × 76 + 8; od 2026-12-11 bez własnego wypełnienia, overflow clip; w środku **image (zoom 130%)** `y80W90Tuu` (absolute, 130 % × 130 %, wyśrodkowany w poziomie, bottom −8 px, T/P −5 px; fill = pole Image, pozycja obrazu bottom) - zdjęcie powiększone o 30 %, dół lekko przycięty); zwykły kafelek `xr54_1UhG` ma teraz widoczność Item Index > 1. Warunek dotyczy pozycji na liście, nie konkretnej pracy - po zmianie kolejności w CMS szeroki kafelek dostanie nowa pierwsza praca. Strzałka `UST2pXncf` ukryta. Padding wiersza 20/0/20/0 (było 20/0/48/0). **Od 2026-12-09:** photos ma stałą szerokość na 4 kafelki (D i DL 504, T 328 px; do prawej). **Od 2026-12-09 (później):** kafelki D i DL 120 × 120 (było 128 / 144) → wiersz 160 px (20 + 120 + 20); Tablet 116 px, Phone ok. 218 px, więc kolumny info i kategoria mają tę samą szerokość w każdym wierszu i kategorie stoją w jednej linii. Tablet: kafelki 76 px (było 88). Phone bez zmian (wiersz pionowy). **Hover wiersza (2026-12-09, „kurtyna” jak w menu):** pierwszym dzieckiem work-row jest instancja `X8jdinKBP` komponentu **work-row curtain** `iZKbp9bW8` (absolute, góra/dół 0, lewo/prawo **−3000 px** na D, DL i T (od 2026-12-09; było −60 / −32 = sam padding works-main, ale Content `kDTP4qNSL` ma maxWidth 1520 px, więc na szerokich ekranach kurtyna nie dochodziła do krawędzi) - przycinają ją works-main `W2sobAmNN` i main `Oy88vd5im` (overflow clip, pełna szerokość), więc zawsze kończy się na krawędziach ekranu; ukryta na Phone). Komponent: Rest `qEG2XU_CU` (Mouse Enter → Active) i Active `yhSqFJbeu` (Mouse Leave → Rest), tween [0.12, 0.23, 0.5, 1] **0,45 s** (od 2026-12-09, było 0,6 s jak `nav-primary-button`); ramka `wipe` `rbygQDim6` (Night, piny L/R/B) wysokość 1 px / bottom −1 px → 100% / 0. Teksty wiersza mają blend **Difference** i kolor odwrotny do docelowego (tytuł rgb 228,228,228 → widać Night; caption rgb 133,134,134 → widać Muted), więc na wjeżdżającym ciemnym tle jaśnieją dokładnie na krawędzi kurtyny. work-row ma tło Paper (blend potrzebuje nieprzezroczystego tła). info / side / photos mają pointer events none, żeby najechanie łapała instancja pod spodem. Ostrzeżenie lintera o kontraście tytułu (228 na bieli) jest fałszywe - nie zmieniać koloru bez zmiany blendu.
⚠ Puste pole opcji (Can visit) Framer czyta jak pierwszą opcję („Yes, on view”) - status włączyć dopiero po uzupełnieniu pola w każdej pracy.

**Przełącznik widoku (2026-11-30; od 2026-12-06 działa - opis wyżej):** Content → ramka `US1iUm93C` (gap 10 / Desktop Large 40) →
**view-switch-bar** `judKNvuP2` (stack pionowy, gap 12) = [**switch** `V28VRzDSy` (dodany przez Piotra; wyrównanie do góry):
**gallery-tab (active)** `dF3USK9XW` (padding dolny 6 px) → „Gallery” `aquSvwxTG` + **active-underline** `leMVWhn0t`
(SVG, absolute, piny lewo/prawo/dół 0, wys. 6 px - ten sam ręczny kształt co Read More Underline, kreska Night 1 px) ·
„/” `eZHrZjQwj` · „List” `BvaIEMU6H`] + [**bar-line** `CYo_7I1Th` (jak `bar-line` na Home: 3 px, Night, maska SVG, opacity 36%,
szerokość 100%)] → works-columns. ~~Kreska znikała przy scrollu przez Scroll Transform „onScrollTarget” (do 2026-12-06).~~
**Od 2026-12-06 znikanie jest czasowe, nie zależy od postępu scrolla:** bar-line to instancja `kdzHMEysa` (opacity 36%, szer. 100%) komponentu
**bar-line (switch)** `Yn0CURDxK` - warianty **Visible** `An3_Oc9g0` / **Hidden** `qoRKgkUG7` (warstwa **stroke** `bQoWJFRhU`: 3 px, Night,
maska SVG, punkt odniesienia lewa krawędź; w Hidden scale 0, czyli zwija się od prawej do lewej), przejście tween **0,9 s** (od 2026-12-06, było 0,6), ease
[0.22, 1, 0.36, 1]. Na instancji Scroll Variant (onScrollTarget, próg 0, replay) z **zakresami** (absolute w works-main, szer. 1 px): **switch-line-show**
`a0ur82k9g` (top 0, wys. **30 px**) → Visible; **switch-line-hide** `HSDbncbhk` (top 30 px, bottom 0 - do końca works-main) → Hidden.
Wariant jest aktywny, gdy górna krawędź ekranu jest w zakresie, więc kreska chowa się po 30 px scrolla i wraca w ostatnich 30 px.
(Było 4 px - kreska wracała z opóźnieniem, bo Lenis wolno dojeżdża do samej góry.) Docelowo przełącznik ma zmieniać widok Gallery ↔ List (lista prac jedna pod drugą).
⚠ Na Desktop Large po wstawieniu view-switch-bar trafił na koniec rodzica - przesunięty ręcznie (`tree.move` repliki) na górę.

**PASEK POSTĘPU W OSOBNYM STACKU (2026-12-07):** w „map + progress” `JEK042XTf` pod mapą stoi **locations progress stack (padding)**
`BMYCsATIj` (stack pionowy, padding **10 / 0 / 11 / 0**, oba breakpointy) → **progress bar slot** `YXXyXhCO9` (wys. **3 px** = grubość
paska, overflow visible) → instancja **locations progress (4 works)** `u6M9VYNG_` (absolute, left/right 0, top **−10,5 px**, wys. 24).
Komponent ShowcaseProgress to moduł **zewnętrzny** (`1SxRVjhFgB5Qf1i6uBW3`) z wpisanym w kodzie `minHeight: 24` i paskiem
wyśrodkowanym, więc nie da się go zmniejszyć do 3 px - slot udaje pasek, a odstępy robi padding stacku. Klikalne przyciski
odcinków zostają 24 px (wygodniej trafić). Zmiana grubości paska (Thickness) = wys. slotu i top instancji = −(24 − grubość)/2.
Lokalny plik `ShowcaseProgress.tsx` (3 inne użycia) bez zmian.
**STRUKTURA OD 2026-12-07 (ma pierwszeństwo przed opisami niżej):** breakpoint → **main** `Oy88vd5im` (`<main>`, stack pionowy, gap 0,
padding 0/60/0/60 na obu breakpointach, Paper, z-index 5, overflow clip, pierwszy w breakpoincie) z dziećmi: **works-main** `W2sobAmNN`
(teraz `<section>`, padding 0) → **locations (OLD v1, ukryta)** `zkj25_yK3` → **locations v2** `uUDtekXyR` (`<section>`) + znaczniki
`vhcO8vegF` · `ZRXD_ROjH` · `a0ur82k9g` · `HSDbncbhk` (absolute, przeniesione z works-main do main, więc dalej obejmują całą treść
nad stopką). Content `kDTP4qNSL` = intro + `US1iUm93C` (galeria/lista). Gdzie niżej jest „absolute w works-main” dla tych znaczników,
czytaj „w main”. ⚠ Na Desktop Large nowa ramka trafiła na koniec breakpointu - przesunięta `tree.move` repliki na górę.
works-main → Content `kDTP4qNSL` → **intro** `Ygbxur3Y3` (etykieta „Projects” `Vebjbm86F`, preset „tytuły stron małe”; zdanie
`mW2GzglC8` „My projects reflect…”, preset Body, **h1**; na obu breakpointach tak samo od 2026-11-29) →
  w Content (nad intro, bo intro ma clip) **back link** `h4LRU1kd_` (2026-12-09; absolute top 104, left −34 / T −28 / P −16 = napis równo z kolumną, strzałka wystaje w lewo; pod paskiem nawigacji, stack poziomy, padding 4/0/10/34 (T 28, P 16), preset **Back link** `WPEuto5sz` 15 px:
  ręcznie rysowana strzałka = **wektor Framera** (od 2026-12-09, kolor do zmiany w panelu: obrys ścieżek **rgba(27,27,27,0.8)** - ustawienie Piotra z DL): ramka `uJJ1mfW0w` absolute left 6 (P 4) / top 14 (P 16), 32×14 (P 20×9; Tablet = Desktop) → wektor `AtOPCa0Gu` przesunięty w ramce **left 9 / top 4** (P 0 / 2; od 2026-12-09 wg DL Piotra) → ścieżki shaft `CbfFN_cqw` + head `JsaySeQii` (na Phone własne, przeskalowane `d` - wektor nie skaluje się z ramką) - ogonek pod „Ba”, grot w lewo + tekst „Go Back” `snq03w9Kq` (na wszystkich breakpointach od 2026-12-09); link do Home `OQp6lSols`,
  hover opacity 0,6, aria-label „Back to home page”) →
**featured-tiles** `SjTZdp40g` (2 kafelki w rzędzie, gap 70 px / Desktop Large 20 px - jak kolumny siatki):
  - `T5hvTE5Mc` **tile-latest** = lista CMS Works z filtrem Show on Works = On i limitem **1** (pierwsza praca wg ręcznej kolejności = najnowsza):
    zdjęcie `JI9BzWCwY` (Cover image, proporcje 3:2) + „Latest project” (Caption) + tytuł (Practice Title, Night, h2);
  - `jGwVdGt6q` **tile-map**: `lK_rOjCYQ` **placeholder grafiki** (Line 30%, 3:2 - do podmiany) + „Projects map” (Caption)
    + „Where to see my works” (Practice Title, Night, h2). Bez linku - strona/mapa jeszcze nie istnieje.
→ **lista CMS** `Wh3PMAP_y` „works-grid” (filtr **Show on Works = On**) (zwykła ramka na
stronie, nie komponent; Works, siatka 4 kolumny, gap **60 / 70 px** - także na Desktop Large, wiersze Fit, szerokość 1fr)
→ karta `lbUC0H0xC` (stack pionowy, gap 10 px) → **media** `cWtk_X3QV` (zdjęcie `a_8Jjyzl0`: Cover image, szerokość 1fr,
wysokość **Fit Image**) + tekst `eAqBAl8LK` (gap 2 px): tytuł `ZISU_ZbLv` (Title), **lokalizacja** `biv0m17f_`
(pole Location, Caption) i **rok** `QxYbxYLkT` (pole Year, Caption) - oba ukryte, gdy pole puste (2026-11-29).
**Bez efektu hover** (2026-11-29, prośba Piotra): usunięty gest szarości i kolorowa kopia zdjęcia; komponent
`works-grid` `Z8nODCpnU` był potrzebny tylko do tego hovera, więc instancję odłączono (Detach), a komponent usunięto.
⚠ Framer nie pozwala ustawić Fit Image na ramce podpiętej do CMS - trzeba najpierw dać zwykłe zdjęcie, ustawić
Fit Image, a potem podpiąć Cover image.

**Stan z 2026-11-29 (odczyt):** `/works` ma dwa breakpointy - Desktop `tGNBX0wX_` (do 1472 px, primary) i **Desktop Large**
`VtETNlscV` (od 1473 px, replika). Lista prac jest wpięta bezpośrednio na stronie: **works-grid** `Wh3PMAP_y` (CMS Works,
filtr `c4VVHNZrN` = true, siatka 4 kolumny) → karta `lbUC0H0xC` = [**offset spacer** `RHYjAyMca` (1 px)] + [**work (image + text)**
`FS_sdnatP`: media `cWtk_X3QV` + Text `eAqBAl8LK` (Title, Location, Year), gap 10 px].
W `media` (overflow **visible**) od 2026-11-29 instancja `RgasSrruV` komponentu **work-image-reveal** `JdB4oBX5E` (Image = Cover image)
zamiast dawnej ramki ze zdjęciem. Komponent: wariant Rest `CrL47b_tc` = [sizer `Rxi8ot0Tq` (Fit Image, opacity 0 - nadaje
proporcje)] + [window `wZbDNpTba` (absolute, piny 0, clip, ramka 1 px) → image `ooxklHie1` (absolute, góra 0, boki i dół −6 px)].
Hover `IWTWSFIQt`: window góra 0, boki i dół −6 px, image piny 0 i **scale 1.01** (punkt odniesienia: środek góry, więc góra się nie przycina), przejście **0,3 s** - okienko rośnie w przerwę i odsłania przycięte
krawędzie, zdjęcie stoi w miejscu. ⚠ Rodzice instancji nie mogą mieć overflow clip (inaczej powiększenie się utnie).
**Podpisy w komponencie (2026-11-29):** stara ramka Text `eAqBAl8LK` usunięta; tytuł, miejsce i rok są teraz w
work-image-reveal: Rest = [media `OeDuFoBfQ` (sizer + window)] + [caption `Q2xrulhUm`: Title / Location / Year], gap = zmienna
**Caption gap** `hjfT9U03e`. Hover: caption **translateX −6 px** (razem z lewą krawędzią ramki). Zmienne: Title `OnUeAxlvU`,
Location `fFlV3KcZp`, Year `xxlernLLV`, Show location `HwtHYc8wU`, Location opacity `CFm_VXso2`, Show year `UKXgXnja2`.
Domyślne wartości komponentu (od 2026-12-09, jak na stronie): Location opacity **0**, Show year **off**, Caption gap **24** - na canvasie komponentu widać sam tytuł.
Instancja: Desktop - pola z CMS, Show location/year = isSet, gap 10; Desktop Large - gap 24, Location opacity 0, Show year off.
⚠ Kontrolki nowych zmiennych dają się ustawić na instancji dopiero w kolejnym programie - nie usuwaj starych podpisów,
dopóki nowe nie są podpięte.
**Nierówna siatka (wzór Oraiste, 2026-11-29) - tylko Desktop Large:** gap siatki **80 px / 80 px**; gap karty podpięty do pola
CMS **Works offset** `LJMNedZO8` (Top `xd9ZOVayk` = 0, Slight `FpjZc8cX_` = 14 px, Nudge `XboAWat9S` = 24 px, Middle `EorNs9Oak` = 64 px,
Bottom `EkOZKBftu` = 152 px) - zdjęcie zjeżdża w dół komórki. Na Desktop gap karty = 0 (bez przesunięć), siatka 60 / 70 px.
Zasada: **pierwszy rząd zawsze Top** (górne krawędzie w jednej linii - prośba Piotra), niżej piony u góry (Top / Nudge),
poziome na zmianę góra / środek / dół, sąsiedzi w rzędzie różni. Nowa praca bez
wartości = Top. Szczegóły zasady: `inspiracje/` (wpis „Nierówna siatka portfolio w 4 kolumnach”).

**Paralaksa kolumn (2026-11-29) - tylko Desktop Large:** w Content `kDTP4qNSL` nowa ramka **works-columns (parallax)**
`AxDnxynVv` (poziomy stack, gap 80 px, max 1400 px; ukryta na Desktop, widoczna na Desktop Large). Stara siatka
`Wh3PMAP_y` na Desktop Large **ukryta** (zostaje na Desktop). 4 kolumny = 4 listy CMS (filtr Show on Works = true i
**Works column** `a4BoxkOG2` = 1 / 2 / 3 / 4; gap 80 px): column 1 `tdU_27kcq` (bez paralaksy), column 2 `DrLJqv6FE`
(Parallax speed **93**), column 3 `KL9HmwrH1` (**105**), column 4 `MHA7jRRrH` (**96**) - złagodzone 2026-11-29 (było 85 / 110 / 92). Karta = instancja work-image-reveal
(gap podpisu 24, Location opacity 0, bez roku). Rozdanie startowe: kolejność z siatki, po kolei 1-2-3-4. Od 2026-12-01 przestawione: Rekonstrukcja drzewa → 1, Wirowanie → 3, Ślad → 4 (zrównanie dołów kolumn na końcu scrolla, zob. decisions.md).
Pole Works offset na Desktop Large już nie działa (nie ma rzędów) - zostaje dla starej siatki.

**Paralaksa v2 (2026-11-30, oba breakpointy):** prędkości kolumn: od 2026-11-30 **schody odwrócone** (prędkość maleje od prawej do lewej): column 1 **88** ·
column 2 **92** · column 3 **96** · column 4 **100** (krok 4 pkt; Scroll Speed ustawiony jawnie; 2026-12-01 próba 89 / 93 / 95 / 100 wycofana). Testowane też: schody 100 / 92 / 84 / 76,
schody odwrócone z krokiem 8: 76 / 84 / 92 / 100. Testowane wcześniej: łuk 100 / 86 / 78 / 94, fala 100 / 82 / 94 / 76. Lenis `z2yv6jO9T` włączony także na Desktop.
Komponent **work-image-reveal** `JdB4oBX5E` (używany tylko na `/prace`, 4 instancje):
- **od 2026-12-17 hover = przechył 3D z 9 strefami** (stary gest Hover `IWTWSFIQt` usunięty): warstwa hover-zones `M0QsAfK3t` (siatka 3×3 w `media`, zIndex 2) → Mouse Enter → warianty Tilt TL…BR (okienko perspektywa 1200 px, rotateX/rotateY ±4° (było 8°, potem 5°), sprężyna stiffness 120 / damping 24 / mass 1,2); Mouse Leave → Rest na wariancie Rest (od 2026-12-17 wieczorem, wcześniej na `media`). Podkreślenie tytułu: ramka title + underline `rbLYDWOzl` → underline `kmf_neYhW` (Rest 0 px, pozostałe warianty 33 px od 2026-12-18); podpis Mouse Enter → wariant Hover caption `VSG0e8v3k`. ID wariantów w decisions.md.
- `ooxklHie1` image (większe o 6 px) - pozycja jak przed 2026-11-30 (Rest góra 0 / boki i dół −6, Hover piny 0 + scale 1.01),
  **bez** Scroll Speed (głębia w kadrze usunięta 2026-11-30, zob. decisions.md), bez wypełnienia - zdjęcie jest w dziecku:
- w nim **photo** `KVkKJJlzH` (Cover image, piny 0), bez efektów;
- **wejście (od 2026-11-30, wspólne):** karty w listach CMS (`K87YNJqCM`, `WLuSVnfpO`, `Dlokg21XK`, `eOdmRjeZ7`) **nie mają**
  Appear. Jeden Appear jest na całej ramce **works-columns (parallax)** `AxDnxynVv`: po załadowaniu strony (On Mount)
  opacity 0 + y 24 px → 0, 0,8 s, ease [0.16, 1, 0.3, 1] - cała lista (w tym górny rząd) wjeżdża od dołu jednocześnie.
  W komponencie (window, photo, caption) nie ma żadnych Appear.
⚠ **Nie dawać Scroll Speed na zdjęcie wewnątrz okienka** - Framer liczy przesunięcie od góry strony, więc niżej położone
prace uciekają z kadru (pusty pas nad zdjęciem, zgłoszone przez Piotra 2026-11-30).

**LOCATIONS v3 - KAFELKI (ALT, 2026-12-10, tylko Desktop + Desktop Large; NAJNOWSZE):** wg makiet Figma „E.D. Web” `758:594` (widoki 01-04).
Nowa sekcja **locations v3 - tiles (ALT, desktop)** `w0o7TOk6H` (`<section>`) w main pod starą sekcją. Stara `uUDtekXyR` **ukryta na Desktop/DL**,
widoczna na Tablet/Phone; nowa ukryta na Tablet/Phone. Tło sekcji jak stara (rgba(224,219,210,0.4)), padding 100/0/120/0.
- **heading row (not sticky)** `quYyWD1cl` (od 2026-12-11, pierwsze dziecko sekcji, stack, 100 %, **maxWidth 1600**, padding 0/40, T 0/24, P 0/16) z nagłówkiem **„Discover the art on site”** `N6WCSDMZQ`
  (h2, preset **Intro Quote** `DNPvqvyeg` 34 px, kolor `--token-y6um7al0w`); przewija się normalnie, nie jest w sticky scenie.
- **scroll body** `Qg9iAS4wT` (stack pionowy) = **stage** `ndtLQtVpn` (sticky top 0, 100vh, stack poziomy, padding 0/**40** (od 2026-12-11, wcześniej 60; T 24, P 16), gap 40, z 1, rozkład center) +
  **tiles row** `B0xDV6tH5` (z 2, **maxWidth 1600** od 2026-12-11, ten sam podział: spacer 1fr + kolumna 1fr) → kafelki przejeżdżają nad sceną od dołu do góry +
  **end spacer** `QPSX8jxDb` (od 2026-12-11: 100 % × **50vh**, pusty). Scena puszcza, gdy dół body = dół ekranu; body kończy się 50vh pod dołem kolumny,
  a kolumna kończy się na środku kafelka 04 → **środek Pełzaczy staje na środku mapy przy każdej wysokości okna** i dalej jadą razem.
  (Ujemny gap stacka nie jest obsługiwany przez API - stąd slot zamiast przesunięcia.)
- stage: tło **topografia** `kmq2B3Yes` (SVG z Figmy, białe warstwice; od 2026-12-11 **zanikanie wpisane w SVG**: kreska gradientem biel 100 % → 0 % na górnych 60 % wysokości pliku,
  plik `topography-fade-v2.svg`; osobna warstwa **fade** `UWbE5SxDM` usunięta),
  **view-switch-bar** `Fx0smUF13` (kopia paska IN SITU, absolute top 0 / boki 60; od 2026-12-11 zastąpiony nagłówkiem, **usunięty z canvasu**), **stage content (max 1520)** `RWqZaJV62` (od 2026-12-11: stack poziomy, 100 %, **maxWidth 1520**, gap 40, środek; topografia zostaje na całą szerokość) → **map side spacer** `STXQrL5vU` (1fr, 517 px, pusty; trzyma podział kolumn) + instancja
  **locations-map (tiles)** `lO2Mg03qu` (od 2026-12-11 **bezpośrednio w stage content: absolute, left 0, width 56 %** (tego dnia próby 60 % i 50 %), środek w pionie, aspectRatio 1.5435 →
  na 1200 px 627 × 406, na 1440 px 762 × 493, przy 1520 851 × 551 (prawa krawędź wchodzi ok. 47 / 62 / 71 px w kolumnę kafelków); wcześniej w map cell z left 0 / right −139). Prawa komórka `CdjjbISF3` pusta.
- **tiles column** `hWdJcIKQC` (**grid, 1 kolumna, wiersze fit** od 2026-12-11, wcześniej stack pionowy): gap **517** (Desktop) / **595** (DL) = wysokość mapy przy 1200 / 1440 px (od 2026-12-10, wcześniej 240):
  gdy górna krawędź kolejnego kafelka dotyka dołu mapy, dolna krawędź poprzedniego dotyka jej góry; padding dolny **0** (od 2026-12-11, wcześniej 220; koniec wyznacza end spacer).
  Kafelek 04 siedzi w **slocie** `PQgLntpIM` (76 % × **140 px** Desktop / **174,5 px** DL = pół kafelka, overflow visible, gridItem end, stack pionowy); sam kafelek ma w nim width 100 %.
  Kafelki (`<article>`, **76 % szerokości kolumny** × wys. **280 Desktop / 349 DL** (wys. Desktop od 2026-12-11, wcześniej 349; szerokość od 2026-12-11, tego dnia wcześniej 80 % i 70 %; bez maxWidth; wcześniej 100 % + maxWidth 560; kafelek 04: 76 % ma slot `PQgLntpIM`), **naprzemiennie**: 01 i 03 `gridItemHorizontalAlignment` start (lewa krawędź kolumny), 02 i 04 end (prawa); kafelek na 1200 px 410 px (kolumna 540), na 1440 px 502 (kolumna 660), od 1600 px 562 (kolumna 740); próba z maxWidth 440 cofnięta 2026-12-11, Paper, ramka **1 px token Line** `Lgw6mIbcg` (od 2026-12-11 = kreska listy prac `uJiwaRaKP`; wcześniej rgba(27,27,27,0.1)), radius 0 (od 2026-12-11, wcześniej 16), **bez cienia** (od 2026-12-11; wcześniej 0 −6 20 rgba(0,0,0,0.06)), padding 28, space-between):
  Herd `OFWM_G5PP` · Słoneczny Stwór `Ok0CGBP_X` · Kłos `k6o6N8HPx` · Pełzacze `ULOW6nQPs` (w slocie `PQgLntpIM`). W środku: grafika pracy (absolute przy prawym dolnym rogu, SVG z Figmy; od 2026-12-11 zmniejszona o 20 %: Herd `x_uguLWt4` 231 × 168, Słoneczny Stwór `PqEA1afKe` 104 × 168, Kłos `mmJEsOodl` 78 × 194, Pełzacze `D1D9sS1IO` 222 × 146; right/bottom bez zmian),
  **top** (od 2026-12-11: **1fr wysokości kafelka, space-between**, a w środku też przycisk; wcześniej gap 66, przycisk osobno pod top) =
  overline (**wys. 41 px** od 2026-12-11; Works List Tag, 60% Night: „01 / 04” + materiał) + heading (gap 16: tytuł presetem **Location Tile Title** `rBCcyAYb7`
  (Instrument Serif 46 / 115%, h3) + place: pinezka 10.8 × 14.4 (ramka `pin` z wypełnieniem SVG; od 2026-12-12 kształt i kolor **#4F190C** jak pinezka na mapie, wcześniej czarna z Figmy; Herd `fbQDpOA7f` · Słoneczny `m5v3OMl8d` · Kłos `WTA3mzOD8` · Pełzacze `paGOAiWpF`) + Location Place Link; linki Maps jak w starej sekcji, Warsaw bez linku)
  + przycisk (w top, ostatni) **Tile button (pill)** `ek4jHcxpT` (zmienne Label / Link; link „See the work” → `/prace/:slug` jak w starej sekcji).
  Warianty (od 2026-12-12): **Default** `xXBcw0vsv` (pigułka Night, radius 99, padding 10/18, Meta biały + strzałka; hover `kX9U8eTPE` z Ink; nadal na /prace),
  **Outline** `H02rBKbms` (radius 0, ramka 1 px Night, bez tła, padding 10/16, gap 6, Meta Night, strzałka Night; hover `cOxqvN28w`: tło Night, napis i strzałka białe)
  i **Filled** `kDCMUruHr` (jak Outline, ale tło Night, napis i strzałka białe; hover `BXf1CX_gQ`: tło i ramka Ink).
  Na Works wszystkie 4 kafelki = **Outline** (decyzja 2026-12-12; instancje `wEO0d6XDX`, `Hk5rwc19W`, `bujb4QMM4`, `ugIOlGZWT`; wariant przez `$control__variant` z ID wariantu). Filled zostaje w komponencie jako zapas.
- **Zmiana mapy:** komponent **locations-map (tiles)** `nOWlx9rUb` - warianty **z pinezką** Herd `Fm7Vb_6Df` / Słoneczny Stwór `Aw0L7tnbE` / Kłos `TAjUnv7z2` /
  Pełzacze `HiDpOiqJt` + (od 2026-12-11) **bez pinezki** (ta sama rycina, wszystkie pinezki schowane): Herd - no pin `BvmGNVVHH` · Słoneczny Stwór - no pin `vsjYAYv46` ·
  Kłos - no pin `XxOyvZrx5` · Pełzacze - no pin `ZRShn_9xh` (drugi rząd na canvasie, top 557)
  (radius 0 od 2026-12-11, wcześniej 16; 4 warstwy zdjęć, przenikanie opacity, tween 0,6 s).
  **Rozszerzone ryciny (od 2026-12-11):** warianty bez clip i bez wypełnienia (wcześniej clip + Paper). W wariancie Herd ramka **map frame** `ygIO4y0ID`
  (absolute 100 % × 100 %, **overflow visible**; włączenie **clip content** na niej = wygląd jak dawniej - jedno miejsce, dziedziczą wszystkie warianty).
  W niej 4 warstwy rycin `PUsv4CvRc` / `ODIugjGRo` / `U9QVZJCkS` / `MEAXbgXa5`: **130 % × 150 %, centerAnchor X 65 % / Y 50 %** = dawny kadr w tym samym miejscu,
  ryciny wystają 25 % wys. w górę i w dół oraz 30 % szer. w prawo (lewa krawędź prosta). Pliki `content/mapy/location-{herd,slon,klos,pelz}-v3-map-extended.webp`
  (2600 × 1944, alfa: dawny kadr 100 %, dorysowane pasy zanikają kosinusowo; od 2026-12-12 zanik kończy się na 60 % szerokości pasa (góra / dół ok. 194 px, prawo 360 px),
  dalej alfa 0 - `rozszerzenia-skrypty/fade_alpha.py 0.6 <pliki>`, uruchamiany na końcu, po skryptach map; wcześniej do 0 na zewnętrznej krawędzi). Dorysowanie: model LaMa (inpainting) + kopie pasów
  ryciny: prawo = kopia sąsiedniego pasa (Herd, Kłos) albo lustro przy krawędzi (Słoneczny, Pełzacze; oś lustra 1 / 7 px przed krawędzią, bo oryginały mają tam
  ciemną kolumnę / miękki brzeg), dół = kopia dolnego pasa, styki zszyte LaMa, góra = kolor nieba. Skrypty: `content/mapy/rozszerzenia-skrypty/`.
  **Kłos od 2026-12-11 (v2, `klos_ext.py`):** prawa strona bez kopii rzeki i mierzei - pasy tła i las z kol. 1690-1989 (dobór źródła i przesunięcia,
  styki zszyte LaMa), prawy brzeg przedłużony jako ląd (quilting lasu z lewego brzegu), brzeg kontynuuje linię oryginalnego brzegu (od ok. x 1955, y 1020)
  w stronę kamery (w dół, lekko w prawo - rzeka się nie poszerza; czubek brzegu przy krawędzi oryginału zastąpiony lądem), z lewej woda z liniami przedłużonymi z oryginału; usunięta kopia czubka brzegu na wodzie w dolnym pasie.
  Pasy tła u góry (od 2026-12-12, `klos_bands2.py`, po `klos_ext.py`): y 384-715, paski 70-150 px z losowych miejsc kol. 1600-1990 (bez
  powtórek obok siebie), szwy zszyte LaMa; rzędy kęp w polach (y 600-715) przerzedzone od x 2080 (30 → 85 % kęp, puste miejsca = pole z boku), potem
  stopniowe uproszczenie od x 1850 jak w Herdzie (grey closing 3 → 5 px + rozjaśnienie do 60 %, y < ok. 1000), na końcu szwy zszyte LaMa.
  Brzegi w dorysowanej części nieregularne (bez cypelków). Dół (od 2026-12-11) bez kopii pasa: łąka, las, lewy brzeg ze skarpą, woda i droga przedłużone naturalnie. Lewa część jak wcześniej. Plik we Framerze: `uF0qJCadtRlkAapuJAO4CYuRVE.webp`.
  **Herd od 2026-12-12 (`herd_road.py`):** biała droga, która w oryginale chowa się za drzewami (ok. x 1430, y 1030 przy skali 2000), pojawia się znowu
  na przedłużeniu własnej linii (przez x 1400 / y 1022, nachylenie 0,16) od x ok. 1825 do 2090 (canvas 2600 × 1944; od 2026-12-12 o ok. 20 % dłuższa - 48 px zwykłej drogi powtórzone za x 1900): wychodzi spod korony drzewa
  stojącego przy jej bliższej krawędzi (widoczny dół pnia), biegnie w przesiece między koronami (nieregularne płaty z obrysem w kreskę) i chowa się
  pod koroną. Pas drogi (droga, skarpa, szraf) przeniesiony z oryginalnej drogi (x 1195-1440) wzdłuż jej linii. Prawa strona (od 2026-12-12, `herd_right.py`): zabudowa od y 670 do linii koron
  opadającej w prawo (ok. 905 przy x 1990 → 1200 przy x 2600) z quiltingu zabudowy oryginału (bez dróg, koron i łąki nad rzeką; głębsze rzędy
  ze źródła powiększonego 1,25×) - bez kopii skrzyżowania dróg, mniej koron; niżej korony z dawnej kopii z nowym nierównym obrysem w kreskę;
  Granica koron (od 2026-12-12, linia Piotra): x 1581/938 → 1761/914 → 1960/1030 → 2132/1135 → 2317/1228 → 2391/1326 → 2591/1353
  (wygładzona, nierówne płaty koron lekko nad nią, obrys w kreskę); nad nią zabudowa (od x 1840, w oryginale tylko korony wystające nad linię),
  pod nią korony; dorysowana okrągła korona na styku usunięta. Linia zapisywana do `herd/line_y.npy`, rozjaśnienie idzie za nią. Styk z oryginałem pod linią (x 1905-2240, y 1035-1345)
  = korony przeniesione z oryginału (przesunięcie 490 / 50 px; lewy dolny róg 300 / 40 px), bez rozmytego szwu i ciemnej plamy. Dół jak wcześniej (kopia pasa).
  Stopniowe rozjaśnienie w prawo (od 2026-12-12, koniec `herd_road.py`): od x 1850 do 2600 (smoothstep) cienkie ciemne kreski znikają
  (grey closing 3 → 5 px), reszta ciemnych miejsc podniesiona do tonu papieru (do 55 %); tylko nad granicą koron + ok. 70-180 px (droga bez zmian).
  Plik we Framerze: `nURNCaft4KvGVmaLxpPHs2WlHm0.webp`.
  **Słoneczny Stwór od 2026-12-12 (v2, `slon_ext.py`):** prawa strona bez lustra - naturalne przedłużenie z kolumn 1705-1990 (na prawo od panoramy miasta)
  w dwóch warstwach przesuwanych wzdłuż własnego nachylenia: dalszy brzeg z lasem i niebo 0,12 px w dół na px w prawo, bliski las i łąka 0,36 (skos lasu),
  warstwy łączone przenikaniem w połowie szerokości rzeki (rzeka się poszerza), kafle 130 px ze szwem min. błędu, bez powtarzania tego samego źródła obok siebie.
  Dół (od 2026-12-12) bez kopii pasa: oryginał powiększony 1,42× względem punktu zbiegu drogi (x 373, y 292), więc droga, nasyp i linia słupów
  biegną dalej; las na lewo od nasypu i łąka na prawo od drogi dorysowane z fragmentów (bez kopii słupów i drzew), kontrast dopasowany do dołu oryginału.
  Plik we Framerze: `sXa90zfbyNG7Z4L7LkgWrk0jPI.webp` (6 wariantów miało wcześniej nadpisany stary plik - teraz wszystkie mają nowy).
  **Pełzacze od 2026-12-11 (v2, `pelz_ext.py`):** bez lustra i bez kopii dołu - prawo = naturalne przedłużenie wzgórz (pasy z kolumn 1750-1989 przy skali 2000,
  pionowo dopasowane do linii grzbietów, łączone szwem min. błędu); grzbiet tła i linia wzgórza 1. planu dalej opadają, na końcu lekko się podnoszą;
  dół = przecięte kępy drzew domknięte dorysowanymi koronami (styl oryginału: obrys, przerywane granice koron, cień w prawo-dół) + kilka krzaków na łące.
  Ostatnie 6 wierszy i 7 kolumn oryginału (rozmyty brzeg) zastąpione. Linie grzbietów na styku śledzone wg rzeczywistego przebiegu (horyzont: stałe nachylenie od x 1958, bo oryginał tuż przy
  brzegu lekko się podgina). Plik we Framerze: `VWkI0f1aV2VMwkyOFHUWPly7nZM.webp` (od 2026-12-11: wygładzony styk w prawym górnym rogu,
  nieregularna dolna kępa drzew + kilka luźnych drzewek, korony przenikają się z oryginałem w 22 px nad krawędzią).
    Pliki we Framerze od 2026-12-12 (zanik 0,6): Herd `HNxfYtn4h2rmqh1TTVMPaZlVE.webp` (od 2026-12-13, wieczór: prawa część jaśniejsza i „niedorysowana”, `herd_sketchout.py`, potem też lżej w górnej części od x 1250; przedtem `MmLygDoKvNTydkuqT0ZEkmWRE.webp`; wcześniej `5HBEpOXGa4j7yGy6t9Y1WYslyLg.webp`; od 2026-12-13: **szerszy, 3258 × 1944** - prawa część narysowana na podstawie zdjęcia z Google Maps, `herd_photo2.py` + `herd_photo_compose.py` po `herd_road.py`; warstwa `PUsv4CvRc` width **162,9 %**, centerAnchorX **81,45 %** (lewa krawędź bez zmian), pinezka Herd `Sov9wX1QJ` X **30,69 %**; własny zanik w prawo od x 2500 do 3220) · Słoneczny `WNUZuXnA7ykAXEnCwCzB6gvOnI8.webp` (od 2026-12-13, wieczór: wypełnione dwie „dziury” - dalszy las za miastem i łąka na dole, potem dorysowana linia horyzontu z budynkami na prawo od miasta; przedtem `hL3BhCNiEXdKNHWzP5pndCDH660.webp`; przedtem `xSyqI3IFaNYa1dTug2JpWx6Y7g.webp`; od 2026-12-13: **szerszy, 3258 × 1944** - prawa i dolna część ze zdjęcia z Google Maps, `slon_photo.py` + `slon_photo_compose.py` na wyniku `slon_ext.py`; warstwa `ODIugjGRo` width 162,9 %, centerAnchorX 81,45 %, pinezka `hDImHvpuL` X 30,69 %; wcześniej `xE418wsb7UJoOJ8FlOnwyU0gQJA.webp`) ·
  Kłos `3qJcLw2R4i5c26I5arQ1A5UuuwA.webp` (od 2026-12-13, wieczór: łagodniejsze łączenie w dolnej części, potem prawa część z fakturą lewej - szraf pól i tekstura żywopłotów; przedtem `M5YDwXgS4oO4X4GJcVUMtKR93Y.webp`; wcześniej `VH81K5re6ITkkgcDnG3Gat1no.webp`; od 2026-12-13: **szerszy, 3258 × 1944** jak Herd - prawa część ze zdjęcia z Google Maps, `klos_photo.py` + `klos_photo_compose.py` po `klos_bands2.py` z NOSIMP=1; warstwa `U9QVZJCkS` width 162,9 %, centerAnchorX 81,45 %, pinezka `n65MaSiYR` X 30,69 %) · Pełzacze `b9IQrDsFZuOcjLcmSMdsp3DzXY.webp` (od 2026-12-15: **v7c** - rysunek z drugim szkicem Piotra, szraf jak w pozostałych mapach, las na wzgórzu w kresce reszty rysunku, jaśniejsze drzewa za wzgórzem; plik `content/mapy/testy/location-pelz-v7-map-hatch.webp`, 3720 × 1944, warstwa 186 % / 93 % i pinezka bez zmian; przedtem `DMKJhpPHdaeHE1VTV4JJ4Luo41c.webp`) (rysunek piórkiem `DMKJhpPHdaeHE1VTV4JJ4Luo41c.webp`, od 2026-12-13, noc: **rysunek piórkiem** od Piotra, powiększony AI - plik `content/mapy/location-pelz-v4-map-drawing.webp`, czarny tusz na przezroczystym tle, ten sam rozmiar 3720 × 1944, warstwa i pinezka bez zmian; poprzednia wersja do przywrócenia: `YjqAlW2O6dxUIbwQZr52w0ijhk.webp` = `location-pelz-v3-map-extended.webp`) (v3: grzbiet jak na zestawieniu Piotra, przedtem `NxTbka8DQgcWxKQ69lhXw9xctQY.webp`; od 2026-12-13: **najszerszy, 3720 × 1944** - prawa część ze zdjęcia z Google Maps aż do jego prawej krawędzi, `pelz_photo.py` + `pelz_photo_compose.py`, zanik w prawo od x 3060 do 3700; warstwa `MEAXbgXa5` width **186 %**, centerAnchorX **93 %**, pinezka `hfpEGIZpC` X **26,88 %** (= 50 % / 1,86); wcześniej `DaLIrEvWAIrP6IqqMYd2xi6grN8.webp` 3258 px, a przed nim `BZsuPF51ZLgMKyAtzpdXlROekE.webp`) (grzbiet górnego pasa zbocza opada dalej, `pelz_ridge.py` po `pelz_ext.py`) (wszystkie 8 wariantów; starsze nazwy plików niżej nieaktualne).
  **Pinezki** po rozszerzeniu: centerAnchorX **38,46 %** (= 50 % / 1,3; od 2026-12-13 Herd, Słoneczny i Kłos **30,69 %**, Pełzacze **26,88 %**, bo obrazy są szersze (1 % szerokości warstwy = 20 px obrazu)), Y przeliczone (y + 25) / 1,5: miejsce 51,5 → **51 %**, start spadania 45,5 → **47 %**,
  cel znikania 48,5 → **49 %** (wartości „51,5 / 45,5 / 48,5” niżej = względem dawnego kadru). **Pinezki** (od 2026-12-10, pozycje 1:1 ze starej
  `locations-map` `zr0N96A40`): w każdej warstwie ramka 25 × 34 (centerAnchor w %, transformOrigin 50%/100%) + SVG #4F190C - Herd `Sov9wX1QJ` ·
  Słoneczny Stwór `hDImHvpuL` · Kłos `n65MaSiYR` · Pełzacze `hfpEGIZpC`, **wszystkie w tym samym punkcie 50 / 51,5 %** (od 2026-12-11, wcześniej rozrzut ±1 %);
  schowana pinezka ma opacity 0; Y **45,5 %** (6 pkt % wyżej) w wariancie „no pin” własnej pracy (stąd spada), **48,5 %** (3 pkt % wyżej, od 2026-12-11) we wszystkich
  pozostałych wariantach (tam unosi się przy znikaniu - krótszy ruch w górę niż spadanie). **Własne przejścia pinezek** (od 2026-12-11; reszta wariantu tween 0,6 s):
  pinezka swojego wariantu spada tween 0,8 s, ease [0.22, 1, 0.36, 1], **bez opóźnienia** (od 2026-12-11, wcześniej 0,35 s); schowane znikają tween 0,3 s, ease-in [0.4, 0, 1, 1]. Bez zmiennej „Pin scale” (stała wielkość).
  (2026-12-13 animacje były na chwilę wyłączone - Instant - i tego samego dnia przywrócone; zob. `decisions.md`.)
  Na instancji Scroll Variant (onScrollTarget, próg 0, replay), **8 znaczników** w scroll body (absolute, szer. 1 px), [top, wys.] Desktop / DL:
  herd no pin `WS9TfZj4u` [−800, 1159] / [−800, 1151] → herd pin `MRlwtzAi1` [359, 321] / [351, 398] →
  slon no pin `AMGbYGRLs` [680, 476] / [749, 546] → slon pin `OTHQ6TmLF` [1156, 321] / [1295, 398] →
  klos no pin `aniQKAZ0f` [1477, 476] / [1693, 546] → klos pin `DxGge58kO` [1953, 321] / [2239, 398] →
  pelz no pin `rAsLIILm6` [2274, 476] / [2637, 546] → pelz pin `nmyIoH_t9` [2750, 1540] / [3183, 1540] (Pełzacze: pinezka zostaje do końca).
  Dwa momenty na kafelek i (0-3), przy założeniu ekranu ~800 px, T = wys. kafelka (280 / 349), P = T + gap (797 / 944), H = wys. mapy (406 / 493), procenty wysokości mapy **liczone od dołu**:
  **pinezka spada** (od 2026-12-11; tego dnia próby: środek kafelka na środku mapy → góra kafelka przy dole mapy → przy połowie → 25 %) = górna krawędź kafelka na **40 %** wysokości mapy: vh/2 − H/10 + P·i (Desktop 359 + 797·i, DL 351 + 944·i);
  **pinezka znika i jednocześnie wchodzi następna rycina (bez pinezki)** (kafelki 1-3; od 2026-12-11, tego dnia próby: dół kafelka przy górze mapy, 75 %) =
  dolna krawędź kafelka na **połowie** wysokości mapy: vh/2 + T + P·i (Desktop 680 + 797·i, DL 749 + 944·i).
  Uwaga API: patch całej tablicy `scrollVariantEffect.sections` krótszą listą zostawia stare wpisy na końcu - usuwać je przez `sections.<n>: null`.
  Przy zmianie gapu, wysokości kafelka albo mapy przeliczyć znaczniki. (Do 2026-12-11: granica przy dole mapy, H = 517 / 595.)
  Mapa rośnie z szerokością ekranu (Desktop 517 → 595 px przy 1439, DL 595 przy 1440 i więcej na szerszych), gap jest stały w px.

**Sekcja Locations - STAN v2 (od 2026-12-10 widoczna tylko na Tablet/Phone; 2026-12-04, wersja 2: panele wjeżdżające na siebie; wszystko niżej jest historyczne):**
**OPÓŹNIENIE HERDA 200 PX (2026-12-08, NAJNOWSZE dla torów i kroków, oba breakpointy):** top toru Herda `PUli_GAW7` **200** (było 100) -
panel Herd jedzie 100 px dłużej, zanim stanie (prośba Piotra: więcej drogi od góry mapy do wiersza „Rouen, France”). Travel paneli bez zmian.
**Desktop:** topy torów 200/712/1224/1736, R `WhAR4ztiK` **1896**, panels cell **2514**, tor paska `BcCcFn556` **2055**;
pasek herd [0, 712] · sł [712, 512] · kł [1224, 512] · pe [1736, 160]; mapa [0, 536] · [536, 512] · [1048, 512] · [1560, 336].
**DL:** topy 200/704/1208/1712, R **1872**, panels cell **2490**, tor paska **2031**;
pasek [0, 704] · [704, 504] · [1208, 504] · [1712, 160]; mapa [0, 532] · [532, 504] · [1036, 504] · [1540, 332].
**PANELE WG MAKIETY FIGMA (2026-12-08, NAJNOWSZE dla wyglądu paneli i paddingów boxów, oba breakpointy):** układ z Figma `698:50`.
Title row (padding **19 / 16 / 20 / 16**, boki 16 od 2026-12-08, wyrównanie center, wys. 64,2) = pinezka 18×23 + miejsce presetem **Location Place Link** `WzheUA53C`
(Instrument Sans 17 / 140 % od 2026-12-09, wcześniej 18; podkreślenie 1 px, odstęp 4), gap 16: Herd „Rouen, France” (cały wiersz `tk7EylrgV` = link Maps), Sł „Warsaw, Poland”
(`mATFgU8kC`, bez linku - TODO), Kł „Bug Meadow, Poland” (`BdwaKia0I`, link z CMS `eXRniHE…` - do sprawdzenia, CMS ma przy Kłosie Location
„Zawoja, Poland”), Pe „Zawoja, Poland” (`Afljh2j3E`, link z CMS). Kreska „line top” widoczna też u Herda (0,1). Body padding **21 / 0 / 0 / 20** (lewy 20 od 2026-12-08, było 16),
gap 32: grupa „title + description” (gap 8; tytuł Intro Quote 2 + opis Location Description; u Herda nowa grupa `MMioeFrrI`, opis `BOgkfHWLt`)
→ actions z Panel button w wariancie **Secondary** (`jSgQVP0Op`). Opisy na DL mają własne nadpisania (Sł, Kł - teksty Piotra).
Zakładka z = **63,2**; b (kreska → dół przycisku) Desktop **220** / DL **215,6**. Boxy: Desktop lewy **119,4**, panele **49,4 · 175,8 · 302,2 ·
428,6**; DL lewy **123,8**, panele **53,8 · 180,2 · 306,6 · 433**. Wzór: k = 3z + b − 59, lewy = 470 − k, panel i = 400 − k + 2·z·i.
~~**PANELE 50% WOLNIEJ (2026-12-07)**~~ - wycofane tego samego dnia (zob. decisions.md): efekty Scroll Transform z paneli
i 8 znaczników `slow-start-*` / `slow-end-*` usunięte, ruch paneli = sam sticky jak niżej.

**KRESKI TITLE ROW (2026-12-07, oba breakpointy):** „line top” w title row paneli (`Bggr33x2F`, `p6RJnVgBb`, `RGTggXRgi`, `guk1G7K_d`)
= token **Night** przy kryciu warstwy **0,1** (jak kreska paska navi-top na `/prace`; było rgba(27,27,27,0.35)). „line bottom” dalej ukryte.

**BODY 16 / GAP 24 (2026-12-07, NAJNOWSZE dla paddingów boxów, oba breakpointy):** w panelach body padding górny **16** (było 40),
„place + description” gap **24** (było 16) → treść pod kreską niższa o 16 px (b −16), więc wszystkie boxy +16 (Δ +8).
Desktop: lewy **93,6**, panele **23,6 · 147,2 · 270,8 · 394,4**. DL: lewy **136**, panele **66 · 180,8 · 295,6 · 410,4**.
**+20 PX MIĘDZY PANELAMI, CZWARTY RAZ (2026-12-07, NAJNOWSZE dla torów i kroków, oba breakpointy):** dokowania co 512 (Desktop) / 504 (DL).
**Desktop:** topy torów 100/612/1124/1636, travel 1696/1184/672/160, R `WhAR4ztiK` **1796**, panels cell **2414**, tor paska **1955**;
pasek herd [0, 612] · sł [612, 512] · kł [1124, 512] · pe [1636, 160]; mapa [0, 436] · [436, 512] · [948, 512] · [1460, 336].
**DL:** topy 100/604/1108/1612, travel 1672/1168/664/160, R **1772**, panels cell **2390**, tor paska **1931**;
pasek [0, 604] · [604, 504] · [1108, 504] · [1612, 160]; mapa [0, 432] · [432, 504] · [936, 504] · [1440, 332].
**PANELE UJEDNOLICONE (2026-12-07, NAJNOWSZE dla wyglądu paneli i paddingów boxów Desktop):** panele na Desktop jak na DL: bez ramki
i bez paddingu, „line top” widoczna (kreska u góry title row), body padding górny 40, „place + description” gap 16. **„line bottom”
ukryta na obu breakpointach** (Piotr nie chce dolnej kreski). Zakładka z = wys. title row − 1: Desktop 62,8 − 1 = **61,8**, DL **57,4**
(kolejny panel kładzie swoją górną kreskę na ostatnim pikselu title row poprzedniego). Desktop: b = 266, Δ = 38,8 → lewy box **77,6**,
panele **7,6 · 131,2 · 254,8 · 378,4**. DL bez zmian (120; 50 · 164,8 · 279,6 · 394,4).
**TITLE ROW DESKTOP 16 PX (2026-12-07, najnowsze dla paddingów boxów Desktop):** title row na Desktop też padding **16** (góra i dół).
Desktop: panel ma ramkę górną 1 px i padding górny 6, tytuł Intro Quote 2 w slocie medium (810-1439) = 22 px × 140 % = 30,8 px →
title row 62,8, zakładka z = 1 + 6 + 62,8 = **69,8** (kolejny panel kryje się równo pod dolną krawędzią title row; było 48).
Wyśrodkowanie wg szkicu (b = 221 + 32 = 253, Δ = 33,3): lewy box `odFqkuHSG` **66,6**; panele [góra, dół] Herd **[0, 3,4]** ·
Sł **[136,2, 0]** · Kł **[275,8, 0]** · Pe **[415,4, 0]**. Tory i kroki bez zmian.
**TITLE ROW DL 16 PX (2026-12-07, najnowsze dla paddingów boxów DL):** padding title row na DL 14 → **16** (góra i dół; Desktop 0).
Tytuł panelu = preset **Intro Quote 2**, na DL 22 px × 120 % = 26,4 px, kreski „line top/bottom” absolute w title row (top 0 / bottom 0),
więc title row = 32 + 26,4 = **58,4 px**, zakładka z = **57,4** (wys. title row − 1; liczby z = 56/60 w starszych notatkach były błędne).
Paddingi boxów DL: lewy `odFqkuHSG` **120**, panele Herd · Sł · Kł · Pe **50 · 164,8 · 279,6 · 394,4** (krok 2·z; Herd i lewy zostawione
po wcześniejszym przeliczeniu, b nie zostało zmierzone). Zmiana paddingu title row lub presetu tytułu = przeliczyć z i paddingi paneli.
**+40 PX MIĘDZY PANELAMI, TRZECI RAZ (2026-12-07, NAJNOWSZE - liczby tu mają pierwszeństwo przed wszystkimi niżej, oba breakpointy):**
dokowania co 492 (Desktop) / 484 (DL); padding scope 100 i opóźnienie Herda 100 na obu.
**Desktop:** topy torów 100/592/1084/1576, travel 1636/1144/652/160, R `WhAR4ztiK` **1736**, panels cell **2354**, tor paska **1895**;
pasek herd [0, 592] · sł [592, 492] · kł [1084, 492] · pe [1576, 160]; mapa [0, 416] · [416, 492] · [908, 492] · [1400, 336].
**DL:** topy 100/584/1068/1552, travel 1612/1128/644/160, R **1712**, panels cell **2330**, tor paska **1871**;
pasek [0, 584] · [584, 484] · [1068, 484] · [1552, 160]; mapa [0, 412] · [412, 484] · [896, 484] · [1380, 332].
**PORZĄDKI (2026-12-07):** stara sekcja v1 `zkj25_yK3` już nie istnieje (usunięta przez Piotra; opisy v1 niżej są historyczne).
Usunięte ukryte warstwy: instancja „Sticky Scroll” `N8Jai4frC` pod scope (komponent `p8DPn7ZwE` zostaje, ma inne instancje) oraz w każdym
panelu: numer „index (baseline pad)”, „see-on-map”, „facts”, „see-more” i ramka „index + title” (tytuł przeniesiony prosto do „title row”).
Panel = title row (tytuł + kreski absolute) + body (place + description, actions). Treść usuniętych faktów:
Herd - Rouen, France · 2024 · La Forêt Monumentale festival · Twisted branches; Słoneczny Stwór - Warsaw, Poland · 2026 · TODO · TODO;
Kłos - Polish-Belarusian border · TODO · TODO · TODO; Pełzacze - Zawoja, Poland · 2021 · Land Art Festival in Zawoja · Sawmill offcut sticks.
**DESKTOP = DL (2026-12-07, NAJNOWSZE dla Desktop - ma pierwszeństwo przed liczbami Desktop niżej):** schodki po 100 px jak na DL.
`main` `Oy88vd5im` padding **0**; boczne 60 px (od 2026-12-10: **40** na Desktop/DL, 24 na Tablet - zob. decisions.md) na works-main `W2sobAmNN` (0 60) i na sekcji `uUDtekXyR` (padding **100 60 120 60**,
fill **rgba(224, 219, 210, 0.4)**, tło na całą szerokość). Scope `yghm4yJDr` padding górny **100**. Pasek `YZFuy_tcm` bez fill, panele
fill rgb(242, 241, 237) (jak DL). Desktop: topy torów **100/552/1004/1456**, travel 1516/1064/612/160, R **1616**, panels cell **2234**,
tor paska **1775**; pasek herd [0, 552] · sł [552, 452] · kł [1004, 452] · pe [1456, 160]; mapa [0, 376] · [376, 452] · [828, 452] · [1280, 336].
Różnice Desktop/DL, które zostały: wygląd paneli (kreski górna/dolna, fakty Year/Context/Material, ramka) i paddingi boxów.
**+20 PX MIĘDZY PANELAMI (2026-12-07, NAJNOWSZE - liczby tu mają pierwszeństwo, oba breakpointy):** dokowania co 452 (Desktop) / 444 (DL).
**Desktop:** topy torów 250/702/1154/1606, travel 1516/1064/612/160, R `WhAR4ztiK` **1766**, panels cell **2384**, tor paska **2044**;
pasek herd [0, 702] · sł [702, 452] · kł [1154, 452] · pe [1606, 160]; mapa [0, 526] · [526, 452] · [978, 452] · [1430, 336].
**DL:** topy 100/544/988/1432, travel 1492/1048/604/160, R **1592**, panels cell **2210**, tor paska **1751**;
pasek [0, 544] · [544, 444] · [988, 444] · [1432, 160]; mapa [0, 372] · [372, 444] · [816, 444] · [1260, 332].
**+40 PX MIĘDZY PANELAMI, DRUGI RAZ (2026-12-07, NAJNOWSZE - liczby tu mają pierwszeństwo, oba breakpointy):** dokowania co 432 (Desktop) / 424 (DL).
**Desktop:** topy torów 250/682/1114/1546, travel 1456/1024/592/160, R `WhAR4ztiK` **1706**, panels cell **2324**, tor paska **1984**;
pasek herd [0, 682] · sł [682, 432] · kł [1114, 432] · pe [1546, 160]; mapa [0, 506] · [506, 432] · [938, 432] · [1370, 336].
**DL:** topy 100/524/948/1372, travel 1432/1008/584/160, R **1532**, panels cell **2150**, tor paska **1691**;
pasek [0, 524] · [524, 424] · [948, 424] · [1372, 160]; mapa [0, 352] · [352, 424] · [776, 424] · [1200, 332].
**DL: RÓWNE ODCINKI 100 PX (2026-12-07, NAJNOWSZE dla Desktop Large, ma pierwszeństwo przed liczbami DL niżej):** padding górny scope
`yghm4yJDr` na DL **100** (zmiana Piotra; Desktop 219) = scroll od zatrzymania paska do zatrzymania lewej kolumny. Opóźnienie Herda też
**100** (było 250) = scroll od zatrzymania lewej kolumny do zatrzymania Herda. DL: topy torów paneli **100/484/868/1252**, travel bez zmian
1312/928/544/160, R = lewy travel `WhAR4ztiK` **1412**, panels cell **2030**, tor paska `BcCcFn556` **1571** (= padding scope + 59 + R);
kroki paska herd [0, 484] · sł [484, 384] · kł [868, 384] · pe [1252, 160] (europe bez zmian); mapa [0, 312] · [312, 384] · [696, 384] · [1080, 332].
**Schodki (2026-12-07):** sekcja `uUDtekXyR` na DL ma padding górny **100** (tło sekcji = fill Card Straw 40% dojeżdża do góry ekranu 100 px
przed paskiem). Kolejność na DL, każdy odcinek X = 100 px scrolla: tło → pasek staje → lewa kolumna staje → Herd staje. Zmiana X = padding sekcji,
padding scope, opóźnienie Herda (wzory niżej). Desktop: sekcja bez fill i bez paddingu górnego.
Ogólnie: tor paska = padding scope + 59 + R (przy zmianie paddingu scope zawsze przeliczyć tor paska). Zmiana opóźnienia Herda o x: topy torów,
R, panels cell, tor paska, topy kroków (poza pierwszymi) o x; pierwszy krok paska i mapy krótszy/dłuższy o x.
**⚠ Od 2026-12-05 Desktop = Desktop Large** (układ Piotra; wartości z tego akapitu mają pierwszeństwo przed opisem niżej):
scope gap 160 · stary nagłówek `i0L3QGfV3`/`EV2r4GEit` „Explore the locations…” **usunięty** (2026-12-05) · kolumny: **panele po lewej, mapa po prawej**, gap 40 · panels cell gap 40 ·
intro wrapper `xvWgkvsMi` **wys. 220, sticky top −51** (= 209 − 40 − 220) z intro bez kreski, padding górny 40, tekst
„Discover the art on site”, body ukryte (copy „Across Europe” zostaje w ukrytym body) · kroki 0-510 · 510-950 · 950-1390 · 1390-1830 ·
1830-2180 · map cell **2180** (= 220 + 4 × 400 + 5 × 40 + 160). Różni się tylko padding pod numerem/miejscem (8 Desktop / 4 DL).
**Intro (uproszczone 2026-12-05):** `xvWgkvsMi` „intro” (wys. 220, sticky top −51, padding 0) → od razu tekst `Pr9Tc9qUF`
„Discover the art on site” (Intro Quote, **h2**, sticky top 249). Panel `gkEbC9PVm` i ukryte body („Across Europe”) usunięte.
**Stan 2026-12-05 (późno):** odstęp napis ↔ Herd stały **40 px** od chwili zetknięcia do zatrzymania. Wzory (gap = gap panels cell):
padding-bottom intro = 40 − gap, sticky top intro = 209 − gap − 220. **Desktop:** gap 40 → padding 0, top −51, kroki 0-510-950-1390-1830-2180,
map cell 2180. **DL:** gap **0** (zmiana Piotra) → padding 40, top −11, kroki 0-470-870-1270-1670-1980, map cell 1980.
Zmiana gapu na danym breakpoincie = przeliczyć: padding i top intro, kroki (Herd = 220 + gap + 250, dalej co 400 + gap), map cell
(220 + 4 × 400 + 5 × gap + 160).
**WYŚRODKOWANIE WEDŁUG SZKICU PIOTRA (2026-12-06, najnowsze - zmienia tylko paddingi boxów z akapitu niżej):** po zadokowaniu
wszystkich paneli odstęp linia pod „IN SITU” (59 px) → kreska Herda = odstęp dół przycisków Pełzaczy → dół ekranu. Dół przycisków
= 220 px (Desktop) / 225 px (DL) pod kreską panelu. Kreska Herda po przyklejeniu: 50vh − (3·z + b − 59)/2 = 50vh − 152,5 (Desktop) /
50vh − 167 (DL), czyli o 82 / 68 px niżej niż wyśrodkowanie bloku. Padding boxów (tylko góra, dół 0): lewy `odFqkuHSG` **164** / DL **136**;
panele Herd · Sł · Kł · Pe Desktop **94 · 190 · 286 · 382**, DL **66 · 178 · 290 · 402**. Kroki i tory bez zmian (momenty przyklejenia
się nie zmieniły). Zmiana wysokości treści panelu (b) lub zakładki (z) = przeliczyć paddingi: lewy = 2Δ, panel i = 2Δ − 70 + 2·z·i,
Δ = 235 − (3·z + b − 59)/2.
**+40 PX MIĘDZY PANELAMI (2026-12-06, późny wieczór - NAJNOWSZE, ma pierwszeństwo przed liczbami niżej):** odstęp między
kolejnymi panelami w panels cell `tqTgTFNJP` większy o 40 px (panel i przesunięty o 40·i). **Desktop:** topy torów 250/642/1034/1426,
travel 1336/944/552/160, lewy travel `WhAR4ztiK` **1586**, tor paska `BcCcFn556` **1864**, komórka **2204**; kroki paska [top, wys.]
europe bez zmian · herd [0, 642] · sł [642, 392] · kł [1034, 392] · pe [1426, 160]; mapa [0, 466] · [466, 392] · [858, 392] · [1250, 336].
**DL:** topy 250/634/1018/1402, travel 1312/928/544/160, lewy travel **1562**, tor paska **1840**, komórka **2180**; pasek [0, 634] ·
[634, 384] · [1018, 384] · [1402, 160]; mapa [0, 462] · [462, 384] · [846, 384] · [1230, 332]. Boxy paneli (padding) bez zmian.
R = 1586 / 1562 we wzorach niżej; ogólnie: +x odstępu = top toru i +x·i, travel i −x·i + 3x, R/tor paska/komórka +3x.
**WYŚRODKOWANIE NA EKRANIE (2026-12-06, wieczór - NAJNOWSZE, ma pierwszeństwo przed wszystkimi liczbami niżej):**
Framer przyjmuje sticky top tylko w px, więc każdy przyklejany element siedzi w **przezroczystej ramce 100vh** (sticky top 0,
stack pionowy wyśrodkowany) i ma pod sobą „travel” (ile px scrolla stoi). Lewa kolumna: map cell `vTcw8KoCv` (wys. auto) =
box `odFqkuHSG` (100vh, w nim `kkhTRTX4e` heading + map, już nie sticky) + travel `WhAR4ztiK` **1466** (DL **1442**).
Panele: tor (absolute, wys. auto) = box (100vh, pointer events none, padding góra/dół = przesunięcie) z panelem (relative,
pointer events auto) + travel. Boxy Herd `WpOPHpYuv` · Sł `eden0KVj7` · Kł `lfAPEUVlT` · Pe `judZ8MI3J`; travel `jl6kfiBmd` ·
`H55ZLP1oD` · `VR3pMm9dV` · `s_uXkKiw5`. **Desktop:** topy torów 250/602/954/1306, travel 1216/864/512/160, padding boxów
[góra, dół] [0, 70] · [26, 0] · [122, 0] · [218, 0]. **DL:** topy 250/594/938/1282, travel 1192/848/504/160, padding [0, 70] · [42, 0] ·
[154, 0] · [266, 0]. Siatka kolumn `e4irBJQft` wyrównana **do góry** (gridAlignment start - przy center prawa kolumna zjeżdżała
o wartość zależną od ekranu). Tor view-switch-bar `BcCcFn556` **1744** / DL **1720**. Kroki paska i mapy +215 względem liczb niżej:
pasek Desktop europe −600 · herd 0 · sł 602 · kł 954 · pe 1306, DL −600 · 0 · 594 · 938 · 1282 (wysokości bez zmian);
mapa Desktop 0 · 426 · 778 · 1130, DL 0 · 422 · 766 · 1110.
Wzory (blok lewy 618 px, zakładka z = 48 Desktop / 56 DL, R = 1466 / 1442 = scroll od przyklejenia do odklejenia):
po przyklejeniu blok ma górę na 50vh − 309, panel i na 50vh − 235 + z·i; top toru i = stary top (324 + 400·i) − 74 − z·i;
padding boxa: góra − dół = 2·z·i − 70; travel i = R − top toru i; tor paska = 278 + R; kroki: dokowanie panelu i = top jego toru.
Momenty przełączania nie zależą od wysokości ekranu (pasek i mapa liczą od góry ekranu, a wszystko przykleja się przy górze boxa).
Koszt: przed przyklejeniem nad nagłówkiem jest 50vh − 309 px pustego miejsca więcej, a po odklejeniu tyle samo pod mapą.
**ZATRZYMANIE 80 PX NIŻEJ (2026-12-06, najnowsze - ma pierwszeństwo przed liczbami niżej):** sticky lewej kolumny `kkhTRTX4e`
**215** (było 135), więc linia odklejenia B = **833** (było 753). Sticky paneli Desktop **289/337/385/433**, DL **289/345/401/457**.
Tor paska view-switch-bar `BcCcFn556` Desktop **1529**, DL **1505** (−80). Komórki i tory paneli bez zmian. Wszystkie kroki
(pasek postępu i mapa) przesunięte o −80: pasek Desktop europe −815 · herd −215 · sł 387 · kł 739 · pe 1091 (wys. bez zmian);
DL −815 · −215 · 379 · 723 · 1067; mapa Desktop −215 · 211 · 563 · 915, DL −215 · 207 · 551 · 895.
⚠ Dół mapy z paskiem postępu wypada teraz na 833 px od góry ekranu, dół Pełzaczy na 833 (Desktop) / 857 (DL) - na niższych ekranach
pasek postępu jest pod krawędzią. Zmiana T o x = +x do sticky wszystkich paneli i B, −x do toru view-switch-bar i topów wszystkich kroków.
**WERSJA 2 SEKCJI LOCATIONS (2026-12-05, wieczór - OBECNIE WIDOCZNA):** kopia `uUDtekXyR` („locations v2”, #locations) stoi pod
starą; **stara `zkj25_yK3` jest ukryta na obu breakpointach** (kopia zapasowa, opisy niżej dotyczą jej; jej kotwice przemianowane na
`locations-old` i `old-loc-step-*`). Przywrócenie v1: pokazać `zkj25_yK3`, ukryć `uUDtekXyR` i oddać kotwice.
- Scope `yghm4yJDr` (padding-top 219) → tor paska `BcCcFn556` (absolute, wys. 1359) + kolumny `e4irBJQft` (grid 2, gap 40):
  **po lewej map cell `vTcw8KoCv`** (wys. 1834) z ramką **„left (sticky): heading + map” `kkhTRTX4e`** (sticky **135**, gap 28):
  nagłówek „Discover the art on site” `c2hKXZCWL` (h2, zwykły, nie sticky) + „map + progress” `JEK042XTf` (544: mapa `Z68Vl6Auf`
  + pasek postępu `u6M9VYNG_`). Nagłówek ma **stałą wys. 46 px** (preset ma inną wysokość linii na Desktop i DL), więc obrazek
  mapy zaczyna się zawsze 74 px pod górą nagłówka. **Od 2026-12-05 (najpóźniej): opóźnienie Herda 250 px (było 100, potem 150)** - przesunięte TYLKO panele po prawej
  (lewa kolumna bez zmian): topy torów **324/724/1124/1524**, komórki (panels i map) **2084**, kroki 0-574 · 574-974 · 974-1374 ·
  1374-1774 · 1774-2084, tor paska **1609**; sticky paneli i wysokości torów bez zmian. Wzory niżej z D = 46 + 28 + 250 = 324.
  Liczby 174/574…/1934/1459 w tym akapicie są sprzed tej zmiany.
  **DL od 2026-12-05 (najpóźniej): zakładka 52 px zamiast 48** - kolejny panel staje tak, że jego line top leży dokładnie na line bottom
  poprzedniego (title row DL = 53 px: padding 12 + tekst + 12, kreski 1 px). Sticky paneli DL **209/261/313/365**; komórki DL **2072**;
  tory DL 1604/1256/908/560; krok pelzacze DL 1774-2072 (298); tor paska DL 1597. Linia odklejenia B = 753 bez zmian (lewa kolumna).
  Wzór: H = 753 − sticky Pełzaczy + D + 1360; tor i = H − top − (753 − sticky − 400). Desktop bez zmian (48 px, 2084).
  Zmiana wysokości title row na DL (padding, preset) = przeliczyć zakładkę (= wys. title row − 1).
  **DL od 2026-12-06 (najnowsze, mają pierwszeństwo):** Piotr zwiększył padding title row 12 → **14** → title row 57 px, zakładka **56**.
  Sticky paneli DL **209/265/321/377**; komórki (panels i map) DL **2060**; tory DL **1592/1248/904/560**; tor paska DL **1585**;
  kroki paska DL: europe [−735, 600] · herd [−135, 594] · słoneczny [459, 344] · kłos [803, 344] · pełzacze [1147, 160]
  (dokowania −459 / −803 / −1147, odklejenie −1307). Desktop bez zmian (title row bez paddingu, zakładka 48).
  **Po prawej panels cell `tqTgTFNJP`** (wys. **1934**): tory paneli absolute,
  topy **174/574/974/1374** (kreska Herda startuje 100 px pod górną krawędzią obrazka), panele Herd `jfuYlBznC` / Słoneczny
  `Qe0COnD_9` / Kłos `olpF8bsDy` / Pełzacze `bzvj3WE7p` - sticky **209/257/305/353** (nachodzą, zakładka 48 px); wys. torów
  1616/1264/912/560. Kolejność (wariant 2 Piotra, bez kodu i bez efektów): napis + mapa stają (135), panele jadą jeszcze 100 px
  scrolla i Herd staje równo z górną krawędzią obrazka (209 = 135 + 74). Map cell też 1934; kroki 0-424 · 424-824 · 824-1224 ·
  1224-1624 · 1624-1934; tor paska 1459. Kroki: `AOVndfGRj` · `r2Rjn2W_P` · `C3r41AmYO` · `ouBRa_Xx2` · `qlUifjf2U` (liczby wyżej).
- Wzory (G = wys. nagłówka ok. 46 + 28 + 544 = 618; linia odklejenia B = 753): sticky lewej kolumny T = B − G = 135;
  D = 46 + 28 + 100 = 174 (start paneli; 100 = opóźnienie Herda względem napisu); top toru i = D + 400·i, sticky panelu i = T + 74 + 48·i; H = B + (D + 1200 − sticky Pełzaczy) + 160 = 1934;
  tor panelu i = H − top − (B − (sticky + 400)); krok o = D + 250; tor paska = 219 + H − (B − 59).
  Lewa kolumna i Herd przyklejają się w tej samej chwili, na końcu wszystko odjeżdża w górę równo (po 160 px postoju Pełzaczy).
- **PASEK POSTĘPU = PANELE (2026-12-05, wariant A - mają pierwszeństwo przed liczbami kroków wyżej):** odcinek n zapełnia się, gdy
  panel n jest na wierzchu, i kończy w chwili, gdy przykrywa go następny; mapa przełącza się w tych samych momentach. Kroki (absolute
  w panels cell, [top, wys.]) **Desktop:** europe `AOVndfGRj` [−735, 600] · herd `r2Rjn2W_P` [−135, 602] · słoneczny `C3r41AmYO` [467, 352] ·
  kłos `ouBRa_Xx2` [819, 352] · pełzacze `qlUifjf2U` [1171, 160]. **DL:** europe [−735, 600] · herd [−135, 598] · słoneczny [463, 348] ·
  kłos [811, 348] · pełzacze [1159, 160]. ShowcaseProgress `u6M9VYNG_`: **Align to Viewport 0** (góra ekranu, było 50 - nie zależy
  od wysokości ekranu); mapa `Z68Vl6Auf`: Scroll Variant **threshold 0** (było 0,5). Na obu breakpointach te same wartości w replice DL.
  Wzór (cellTop = położenie góry panels cell względem góry ekranu): lewa kolumna staje przy cellTop 135, więc herd startuje od top −135;
  panel i dokuje przy cellTop = sticky panelu − top jego toru (tory 324/724/1124/1524), czyli Desktop −467 / −819 / −1171, DL −463 / −811 / −1159;
  odklejenie przy cellTop = 753 − wys. komórki (Desktop −1331, DL −1319). Top kroku = −cellTop jego początku, wys. = do następnego
  dokowania. Europe (600 px przed herdem) tylko zapewnia pusty pasek przed sekcją. Odcinek Pełzaczy jest krótki (160 px postoju) -
  wariant B (dłuższy postój o 188 px) odrzucony. Po zmianie sticky, torów lub wys. komórki przeliczyć kroki.
- **MAPA MA WŁASNE KROKI (2026-12-06, mają pierwszeństwo dla mapy):** mapa przełącza się w połowie drogi nadjeżdżającego panelu
  (= dokowanie − połowa odstępu między dokowaniami), pasek postępu dalej na krokach wyżej. Kroki mapy (absolute w panels cell,
  scroll target, elementId `map-step-*`), [top, wys.] **Desktop:** herd `jngzksnWl` [−135, 426] · słoneczny `wttwhTCYl` [291, 352] ·
  kłos `KvHTsg5c_` [643, 352] · pełzacze `LsdVMzDx8` [995, 336]. **DL:** [−135, 422] · [287, 344] · [631, 344] · [975, 332].
  Sekcje Scroll Variant mapy: `AOVndfGRj` (europe) → Herd, potem 4 kroki mapy. Po przeliczeniu kroków paska przeliczyć też te
  (top = dokowanie − 176 Desktop / − 172 DL; ostatni kończy się na odklejeniu).

**AKTUALNE LICZBY (2026-12-05, najpóźniej - mają pierwszeństwo przed akapitami niżej):** odstęp napis ↔ kreska Herda **28 px**;
gap panels cell **0 na obu breakpointach**; intro: wys. 220, padding dolny 28 (= 28 − gap), sticky top −11 (= 209 − gap − 220);
komórki (panels / map) **1980**; kroki 0-470 · 470-870 · 870-1270 · 1270-1670 · 1670-1980; tor paska wys. 1505 (= 219 + 1980 − 694);
tory paneli: top 0 / 220 / 620 / 1020 / 1420, wys. = 1980 − top − (753 − dół po zadokowaniu; intro 209, Herd 609, Sł 657, Kł 705, Pe 753).
Inny odstęp: padding dolny intro = odstęp − gap (gap 0 → padding = odstęp); nic więcej nie trzeba ruszać.
**Równe odjechanie na końcu (2026-12-05):** każdy element sticky siedzi we własnym **torze** (absolute ramka), który kończy się tak, by
wszystkie odkleiły się w tej samej chwili - gdy dół stosu (Pełzacze 353 + 400 = **linia 753 px**) dojdzie do końca toru:
- tory w panels cell (stała wys. Desktop 2180 / DL 1980, hold spacer usunięty): intro `z64AqGzOX`, Herd `kQkuqwux1`, Słoneczny `gXJd_p6IZ`,
  Kłos `QE6GONOh_`, Pełzacze `dfRb5yckk`. Top toru = naturalne miejsce panelu (0 / 220+gap / +400+gap…), wysokość = komórka − top −
  (753 − dół elementu po zadokowaniu). Doły: intro 169 (Desktop) / 209 (DL), Herd 609, Słoneczny 657, Kłos 705, Pełzacze 753.
- mapa `m7iphpxtT`: stała wys. **544** (= 753 − 209), więc jej dół też leży na linii 753 (map cell = panels cell).
- pasek `ctJt45Zkj` w torze `LOMfZ_FvZ` (absolute w scope, z-index 5, wys. = 219 + komórka − 694); scope ma padding górny **219**
  (zamiast paska 59 + gap 160 - gap scope nie działa już na pasek).
Zmiana wysokości/sticky top paneli, gapu lub komórki = przeliczyć wysokości torów.
**Pokrętła (co zmieniać, żeby nie zepsuć scrolla):**
- Odstęp napis ↔ Herd w chwili pchania i po zatrzymaniu = **padding dolny ramki intro** + 40 (gap kolumny). Zmieniaj tylko padding -
  wysokość ramki zostaje 220, więc Herd, kroki scrolla i mapa się nie przesuwają. Uwaga: padding + wys. napisu musi być < 220.
- Gdzie napis stoi przed pchaniem = **sticky top napisu** = **219** (= 59 pasek + 160 gap scope, czyli jego naturalne miejsce).
  Większa wartość niż naturalne miejsce = napis zjeżdża w dół na starcie (zgłoszone 2026-12-05). Naturalne miejsce = padding górny scope (219).
- Jak długo napis stoi, zanim przyjedzie Herd = **wysokość ramki intro** (220). Ta zmiana WYMAGA przeliczenia: sticky top ramki =
  209 − 40 − wysokość, kroki scrolla (+ różnica) i map cell (+ różnica).
Copy usuniętego intro (do ewentualnego użycia): „Ewa Dąbrowska’s land art lives outside the gallery – in forests, on mountain slopes and in
open landscape. Her works stand in different places across Europe, from Normandy to the Polish-Belarusian border.” + „Scroll to follow the map ↓”.
Komponent mapy: każdy wariant ma 4 warstwy zdjęć (`eGJ5ubBK1` Herd, `z992V9brE` Słoneczny Stwór, `Njz9HZH4f` Kłos, `rmK4CRaPb`
Pełzacze), widoczna jest jedna (przenikanie). **Nowe zdjęcie podmieniać na warstwie głównej** (bez prefiksu wariantu) - trafia do wszystkich
wariantów. Pełzacze (od 2026-12-10): `location-pelzacze-v3-map-vector@2x.jpg` (4000 × 2592, raster z SVG `...-v3-map-vector.svg`).
Słoneczny Stwór: `location-sloneczny-stwor-map-mono@2x.jpg` (3018 × 1886, Łąki Golędzinowskie nad Wisłą, 2026-12-05).
Kłos: `location-klos-map-mono@2x.jpg` (3584 × 2240, łąka nad Bugiem, maska rzeki `content/mapy/masks/klos-water.png`, 2026-12-05).
Mapa **bez widoku Europy** (2026-12-05): instancja `eHWZ5ikVw` ma wariant bazowy Herd (`$control__variant` `CRwtLsTMG`), a krok
`G5tw2uf7h` (intro) też → Herd. Wariant Europa `jB8gRQKFB` zostaje w komponencie, nieużywany.
`locations` `zkj25_yK3` → **pin scope** `ArwMxZLqo` (wys. auto, gap 0) = view-switch-bar `ctJt45Zkj` (sticky top 0; kreska
`lCdx85ZNZ` bez Scroll Transform) → **heading (sticky)** `i0L3QGfV3` (sticky top **59 px** pod paskiem, padding 64 / 0 / 48 / 0,
tło Paper, z-index 3, szer. 100%) z nagłówkiem `EV2r4GEit` „Explore the locations of the works in person” (Intro Quote, h2; od 2026-12-04
zatrzymuje się na ekranie) →
**locations columns** `XHQkFNV25` (siatka 2 × 1fr, gap 60 / DL 40, wiersz Fit):
- **map cell** `oUpno2_3l` (wys. **stała 2560 px** = wysokość kolumny paneli 5 × 400 + 5 × 80 + 160; przy 1fr komórka się nie rozciągała i mapa uciekała w górę - poprawka 2026-12-04; po zmianie paneli przeliczyć) → **map (sticky)** `m7iphpxtT` (top **209 px** = 59 pasek + 64 + 38 nagłówek + 48) = instancja
  **locations-map** `eHWZ5ikVw` + **pasek postępu** `HC5fvfZga` (od 2026-12-05 zamiast tekstu „Open all locations in Google Maps ↗”):
  komponent kodu **ShowcaseProgress** `1SxRVjhFgB5Qf1i6uBW3` (moduł z komponentu Sticky Scroll `p8DPn7ZwE`, wzór: `AWyWnwly0`),
  szer. 100%, wys. 24; Section IDs `loc-step-herd,loc-step-sloneczny,loc-step-klos,loc-step-pelzacze` (4 odcinki = 4 prace, intro = pusty
  pasek), Fill Night, Track Night 12%, grubość 3, gap 6, Align to **Viewport 50%** (= próg 0,5 przełączania mapy). Kliknięcie odcinka
  przewija do pracy. Liczy środki ramek kroków - po zmianie kroków nic nie trzeba w nim zmieniać, o ile elementId zostaną.
- **panels cell** `XRtfobDCW` (stack pionowy, gap **80**) = 5 paneli `<article>` (wys. **400**, tło Paper, kreska górna 1 px Night 35%,
  padding górny 6, clip, **sticky**): intro „Across Europe” `gkEbC9PVm` (top 209) · Herd `aPUEmQnxm` (209 - zakrywa intro w całości) ·
  Słoneczny Stwór `tCQImhyVj` (257) · Kłos `hJHZHAWFl` (305) · Pełzacze `pu0RlKxAL` (353; dół 753 - mieści się na ekranie ok. 800 px) + hold spacer `x1rp5SuoI` (160).
  Krok **48 px** = widoczna „zakładka” poprzedniego panelu: tylko kreska + tytuł (miejsce jest pod tytułem, już schowane).
  Panel pracy (od 2026-12-05): **title row** (stack poziomy, space-between, wyrównanie do dołu) = lewa grupa [numer „01-04”
  (Footer Label `kR_5Nins1`, Muted, aria-hidden) + tytuł (**Intro Quote 2** `mVilCLhVZ`, Night, h3)] · po prawej miejsce (Footer Label,
  wersaliki, Muted, np. „Rouen · France”).
  **Kreski title row na DL (2026-12-05):** zamiast borderu góra/dół - dwie ramki **line top** / **line bottom** (absolute, piny L/R,
  top 0 / bottom 0, wys. 1 px, wypełnienie rgba(27,27,27,0.35), pointer-events none), na Desktopie ukryte. ID (primary): Herd
  `Bggr33x2F`/`UE9gw_0qR`, Słoneczny `p6RJnVgBb`/`BObMEyk4T`, Kłos `RGTggXRgi`/`WlO1L9SuV`, Pełzacze `guk1G7K_d`/`Ann0z03Ba`
  (na DL z prefiksem `VtETNlscV`). Title row na DL ma padding 12/0/12/0.
  **Od 2026-12-05: zamiast „place (baseline pad)” (miejsce, np. „Rouen · France”) przycisk See on Map** - instancja komponentu
  `M68gw_bsx` w każdym title row: Herd `SNfrMhsbU`, Słoneczny `SrR4aksza` (**bez linku - TODO**), Kłos `Fo6kOsxFH`, Pełzacze `YU3EDvVLQ`;
  linki jak w „See more” (Herd Hge4oNXQEpN2Xp3t6, Kłos eXRniHEhnmW9D6Xd7, Pełzacze goo.gl/maps/b5okjDdMF94xfB3w5), aria-label
  „See <praca> on the map (opens Google Maps)”. Ramki place usunięte (miejsce zostaje w faktach „Place”). Wys. title row DL bez zmian (53).
  **Panele DL wg wzoru Herda (2026-12-05, ustawienia Piotra):** body padding górny 20, w faktach tylko Place i Material (Year i Context
  ukryte na DL), linia dolna title row Night 20%. Zdjęcia prac pod opisem były dodane i **usunięte** tego samego dnia (prośba Piotra). Na Desktopie kreska nadal jest borderem górnym panelu. Numer i miejsce w ramkach z paddingiem dolnym 8 (Desktop) / 4 (DL) - wyrównanie do linii
  bazowej tytułu (tekst nie przyjmuje paddingu). Wiersze: Herd `mxoSsqs42`, Słoneczny `TbIlSftHK`, Kłos `VyAB_6EGk`, Pełzacze `tIHxBRA0e`.
  → body (opis Body 2 Instrument, fakty 2 × 2, See more).
  **Opis = jedno krótkie zdanie, wpisane ręcznie (nie z CMS), od 2026-12-05** - teksty: Herd `wMZoH0dEM`, Słoneczny `gh1KpZgYe`,
  Kłos `g3O1f9_le`, Pełzacze `FDrwmyJ4O` (DL: prefiks `VtETNlscV`). Dawne długie opisy - w decisions.md (2026-12-05).
  Bez klikania i rozwijania (decyzja Piotra).
  **NOWY UKŁAD PANELI (2026-12-05, najpóźniej - ma pierwszeństwo przed opisem wyżej; oba breakpointy):** title row = sam tytuł
  (numery `index (baseline pad)` i See on Map ukryte) → body (padding górny 24, gap 32) = **place + description** (stack, gap 12:
  wiersz **place** = pinezka SVG 10×13 (od 2026-12-06 wypełniona, Night 75%) + Footer Label `kR_5Nins1` w Night 75% (wersaliki; do 2026-12-06 Caption Muted), potem opis presetem Location Description `wBoR1y4qZ`, maks. 520) →
  **actions** (stack poziomy, gap 12) = instancje **Panel button** `B9bIeqbcp`: „See the work” (Primary; od 2026-12-05 wieczorem **widoczny, ale bez
  linku** - nic nie robi, aria-disabled; link po powstaniu podstron prac) **[od 2026-12-09 podpięte - zob. niżej]** + „Open in Maps” (Secondary, link do Google Maps, aria-label „Open <praca> in Google Maps (opens in a new tab)”).
  Fakty i stare „See more” ukryte na obu breakpointach (zostają jako zapas). ID: Herd place+desc `tk7EylrgV` (od 2026-12-07 cały wiersz jest linkiem do Google Maps; szer. auto, maks. 560 px na ramce, tekst bez maxWidth i textWrap - inaczej Framer liczył ramce ok. 42 px Hge4oNXQEpN2Xp3t6, nowa karta, aria-label; tekst `N13Q4msyE` presetem Location Description Underline `tdp5QUrnQ`, oba breakpointy; od 2026-12-07 na DL też „Open field in Rouen, France” - wcześniejsze nadpisanie „A herd of nine wild boars…” zastąpione), place `MXbdi5xLS`,
  actions `juz6rifD1`, przyciski `okJ4OzP65` / `wQmPWxpxR`; Słoneczny `heHctcEVY` / `mATFgU8kC` / actions `u3f5cY9CU` / `lKP8do0vT` /
  `D8gjC9XXP` (Open in Maps **ukryty - brak linku mapy, TODO**); Kłos `ll_xbFwbI` / `BdwaKia0I` / `HVYpeVuA0` / `M2b3bUkma` /
  `NnTi590X8`; Pełzacze `G2mniO1k3` / `Afljh2j3E` / `GCnW7HdyR` / `F6DM6O2Id` / `pRN9rUeh6`. Treść zajmuje ok. 250 px z 400.
  Title row DL nadal 53 px (zakładka 52 bez zmian). Miejsce w wierszu place to osobny tekst (skopiowany z faktu Place).
  **2026-12-07: przyciski „Open in Maps” usunięte ze wszystkich 4 paneli (prośba Piotra)** - w actions zostaje tylko „See the work”; ID przycisków
  Open in Maps wyżej są nieaktualne. Link do mapy ma teraz tylko Herd (cały wiersz place+desc). Linki map Kłosa i Pełzaczy - w works.csv.
- Kroki scrolla (absolute w panels cell, szer. 1 px, elementId + scroll target): `G5tw2uf7h` europe 0-730 · `cVWohg5tf` herd 730-1210 ·
  `VqdUDRWHT` sloneczny 1210-1690 · `wMIkFpklt` klos 1690-2170 · `GcYjlYxfj` pelzacze 2170-2560. Granica = naturalny top panelu + 250 px.
  Instancja mapy: Scroll Variant onScrollTarget, threshold 0,5, krok → wariant.
- **Desktop Large (przebudowa Piotra 2026-12-05):** nagłówek `i0L3QGfV3` ukryty; panele po lewej, mapa po prawej; panel intro
  `gkEbC9PVm` pokazuje tylko „Discover the art on site” (`Pr9Tc9qUF`, body ukryte, wys. auto, padding górny 40). Intro siedzi w ramce
  **intro wrapper** `xvWgkvsMi` (Desktop: sticky 209, wys. auto = zachowanie jak dawniej; **DL: sticky top −231 px, wys. 400**).
  Efekt na DL: napis stoi (top 209), gdy Herd podjedzie na 40 px pod napis, rusza z nim w górę (koniec ramki go pcha) i zatrzymuje się
  razem z Herdem (−231 = 209 dok Herda − 40 gap − 400 wys. ramki). DL: gap panels cell **40**, kroki 0-690 · 690-1130 · 1130-1570 ·
  1570-2010 · 2010-2360, map cell **2360**. Desktop bez zmian (gap 80, kroki i 2560 jak wyżej).
⚠ Zmiana wysokości paneli (400), gapu (80), paddingu nagłówka lub sticky top (209) → przeliczyć topy kroków i wysokość map cell. Wszystkie panele muszą mieć tę samą wysokość,
a treść musi się w niej zmieścić (opis maks. ok. 4 linijki). Canvas nie rysuje sticky - oceniać w Preview.

**Komponent locations-map** `zr0N96A40` (szer. 600, Fit Image, fill = mapa Europy `locations-europe-map-mono@2x.jpg`, clip, role img,
aria-label zależny od wariantu; przejście tween **0,6 s ease-in-out [0.45, 0, 0.55, 1]**, do 2026-12-06 0,7 s [0.22, 1, 0.36, 1]): warianty **Europe** `jB8gRQKFB` · Herd `CRwtLsTMG` ·
Słoneczny Stwór `z5ApnhHfu` · Kłos `hgFg8xvvu` · Pełzacze `SdtxCziOL`. Warstwy absolute „map image (zoomed)”: Herd `eGJ5ubBK1`,
Słoneczny `z992V9brE` (od 2026-12-11 rycina `content/mapy/location-sloneczny-v3-map-mono.jpg` = v2 bez białej kreski na horyzoncie, 2000 × 1296; ten sam plik w nowej mapie `ODIugjGRo`; punkt 50% / 50%; pinezka **pin: Słoneczny Stwór** `kcVMlwNRw` z SVG `S_Iu67SYT` = duplikat pinezki Herda, środek 51% / 50,5%, na łące; od 2026-12-09 dziecko warstwy `z992V9brE`; miejsce umowne, do potwierdzenia przez Piotra), Kłos `Njz9HZH4f` (od 2026-12-09 rycina bez znikania `content/mapy/location-klos-v2-map-mono-no-fade.jpg` 2000 × 1296, punkt 50% / 50%; pinezka **pin: Kłos** `ihdOIUCxC` (SVG `Yo6ymOFxM`, środek 49% / 52,5%, miejsce umowne)), Pełzacze `rmK4CRaPb` (od 2026-12-09 rycina gór od Piotra `content/mapy/location-pelzacze-v2-map-mono-no-fade.jpg` 2000 × 1296, punkt 50% / 50%; do tego dnia placeholder = drugie ujęcie Herd; pinezka **pin: Pełzacze** `W2rgbbXDI` (SVG `rpmLTdJKd`, środek 51% / 52,5%, umowne); Herd od 2026-12-09 (później) = rycina **bez pinezki** `content/mapy/location-herd-v4-map-no-pin.jpg` 2000 × 1296, punkt 50% / 50%; pinezka osobno nad obrazkiem: ramka **pin: Herd** `HOYy3U6RO` (absolute, **25 × 34** (do 2026-12-09 36 × 49), środek 50% / 51,5%, aria-hidden) z SVG `noGiqncD8` (**#4F190C**, do 2026-12-09 #6A2210 - plik `content/mapy/pin-herd-6A2210.svg`). Wszystkie 4 pinezki: 25 × 34, #4F190C, każda w trochę innym miejscu środka kadru. Pinezki przy podkreślonych miejscach w prawej kolumnie (SVG `Z7iz8L3Ix`, `KjKunuqgK`, `j1flwyD0Y`, `EZ9pI4xK1` + repliki T/P/DL) w tym samym kolorze #4F190C (wcześniej rgba(27,27,27,0.75); DL miał nadpisanie, poprawione osobno). **Pinezki są dziećmi warstw rycin** (od 2026-12-09: `HOYy3U6RO` w `eGJ5ubBK1`, `kcVMlwNRw` w `z992V9brE`), **„wbicie” przy zmianie (od 2026-12-09):** w wariancie podstawowym Europe wszystkie pinezki są uniesione o 6 punktów % (centerAnchorY = docelowe − 6%) i mają opacity 0; w swoim wariancie pinezka ma nadpisanie: pozycja docelowa i opacity 1. Przy przejściu stara pinezka unosi się i gaśnie, nowa spada na miejsce (tween komponentu 0,6 s). Dodatkowo gaśnie razem z ryciną (jest jej dzieckiem). Rozrzut pozycji mały (±1%), żeby nie było skoku w bok. Nowa pinezka = dziecko swojej ryciny, nigdy osobna warstwa z własną opacity. **Wielkość pinezki:** zmienna komponentu **Pin scale** `cscS_Vik9` (number, domyślnie 1) podpięta pod scale obu ramek pinezek, punkt odniesienia 50% / 100% (grot zostaje na miejscu); na stronie /prace: Desktop i DL 1, Tablet `cLh1ptabpZ68Vl6Auf` **0,65**, Phone `kp7q3ZJFGZ68Vl6Auf` **0,45** (2026-12-09). Nowa pinezka też musi mieć scale z tej zmiennej. Warstwy rycin mają scale 1 (wbrew dawnemu „1,35”), więc pozycja pinezki w % = pozycja w kadrze komponentu. **Bez animacji pojawiania się** (2026-12-09, prośba Piotra). Ramka została, bo SVG nie przyjmuje appear effectu - gdyby animacja wróciła, efekt idzie na ramkę. Po zmianie kadru/skali obrazka przeliczyć środek pinezki); domyślnie opacity 0,
scale **1,35 zawsze** → w swoim wariancie opacity 1 (od 2026-12-06 samo przenikanie opacity; wcześniej nieaktywne miały scale 1,5 i był „zoom”). Podmiana grafiki = fill jednej warstwy. Pod rycinami (pierwsze dziecko) warstwa **underlay** `eZZ4s_1JF` (Paper, 100%) - przy przenikaniu nie prześwituje mapa Europy (2026-12-06); przez nią wariant Europe na canvasie jest biały.
Komponent **locations-explorer** (wersja 1 z rozwijanymi rzędami) usunięty.
Mapa Europy: skrypt `tools/map-europe.py`, plik w `content/mapy/`.

**Sekcja Locations (2026-11-30, widoczna tylko na Desktop Large):** ramka **locations** `zkj25_yK3` (elementId `locations`,
scroll target; na Desktop ukryta) = view-switch-bar `ctJt45Zkj` (dodany przez Piotra) z nagłówkiem `dKDr2rrDx` **„IN SITU”** (do 2026-12-01 „LOCATIONS”; preset Intro Quote, Night) → **locations-columns**
`jP7D6wUMo` (poziomy stack, max 1400 px, gap 60 / Desktop Large **40** - jak `AxDnxynVv`, więc kolumny mają tę samą
szerokość co kolumny CMS) → **locations-end** `OxncaDKdR` (znacznik 1 px, elementId `locations-end`).
Kolumny `CrzTyzEu9`, `FX7rSSeIz`, `Yx8DBBHl1`, `UQJXjLThp` - w każdej na razie **placeholder** (Line, opacity 30%, 3:4, TODO
treść lokalizacji). Efekt: Scroll Transform „onScrollTarget”, viewport **end** (dół ekranu): od startu strony kolumny są
przesunięte w dół o **220 / 180 / 145 / 0 px** (schodek jak ostatnie zdjęcia kolumn CMS, wg makiety Piotra), trzymają to aż
`locations` wejdzie od dołu ekranu, potem podjeżdżają i są w **równym rzędzie**, gdy `locations-end` pojawi się na dole ekranu
(cała sekcja odsłonięta). Wygładzenie tween 0,3 s [0.22, 1, 0.36, 1] jak w bar-line.
**Kolejność dojazdu od prawej (2026-12-01):** kolumna 4 stoi w miejscu; kolumny 3 → 2 → 1 dojeżdżają po kolei, każda
w swoim odcinku scrolla. Odcinki wyznaczają niewidoczne znaczniki 1 × 1 px (absolute, w kolumnie 4, która się nie rusza):
`SKSyqm156` (top 60), `vbmhS9G5G` (150), `gBylDIQYO` (240), `ioJP1yRMi` (330). Kolumna 3: od `locations` do `gBylDIQYO`;
kolumna 2: od `SKSyqm156` do `ioJP1yRMi`; kolumna 1: od `vbmhS9G5G` do `locations-end` (wszystko viewport end).
Od 2026-12-01 trigger kolumn 1-3 = **„onScroll”** zamiast „onScrollTarget”: z „onScrollTarget” kolumny **wskakiwały**
(Piotr: „mają wjechać podczas scrolla, a nie wskoczyć”), „onScroll” ma przesuwać je płynnie razem ze scrollem między tymi samymi
znacznikami. ⚠ Do potwierdzenia w Preview, czy ruch jest rzeczywiście płynny (API nie pozwala tego sprawdzić na screenshocie).
⚠ Linter pokazuje tu „siblings too close” z ujemnym odstępem - to artefakt pomiaru (getRect zwraca 200 × 200), na screenach nic nie zachodzi.

**Kafelki IN SITU (2026-12-01, wieczór - obecny stan):** stary rząd `jP7D6wUMo` (opis niżej, historyczny) **usunięty**.
W **locations** `zkj25_yK3` (overflow zmieniony z clip na **visible**, żeby sticky działało) pod nagłówkiem nowa ramka
**Karty na szerokość treści (2026-12-01, późno - OBECNY STAN, zastępuje wariant A i opisy niżej):**
- Struktura strony jak pierwotnie: boczne marginesy w **works-main** (Desktop 120, DL 60), **locations** w **Content**
  (max DL 1520). (Na chwilę była wersja „na całą szerokość ekranu” z przeniesionymi marginesami - cofnięta na prośbę Piotra:
  „na całą szerokość minus paddingi boczne strony”.)
- Stos `fUkEsZbKM` **pionowy** (gap 120, bez max, **padding boczny 60** - karty węższe od treści o 60 px z każdej strony,
  od 2026-12-01): karty 1-4 po kolei + pauza `CG3Tub1F0` 160 px.
- Karta: szer. 100% treści, **wys. 420 px**, padding 40, **bez ramki, tło**: Herd Card Stone, Słoneczny Stwór Card Straw, Kłos Card Lichen,
  Pełzacze Card Clay (tokeny w design-system.md); kreski faktów Night 20%; sticky top 92 / 124 / 156 / 188.
  W środku **inner** (poziomy, gap 60 / DL 40): **tekst** (tytuł, opis, fakty w siatce 2 × 2, See more) | **mapa** (wys. 100%,
  dziecko z ryciną scale 1,35). Inner: Herd `D6jm6W_Sx`, Słoneczny Stwór `AeNYvGZI1`, Kłos `gyDhNMFiz`, Pełzacze `BkGxofzvf`.
- Koniec: pauza karty 4, potem odklejają się 4 → 3 → 2 → 1 co 32 px (równe wysokości), pasek odjeżdża z kartą 1.
  Ramka sticky scope **1926 px**, tail spacer **361 px** (od 2026-12-01; było 333 - przy spychaniu karta 4 dochodziła
  do samej krawędzi sekcji / stopki, wg screena Piotra; teraz stały odstęp ok. **28 px** karta 4 → dół sekcji. Teoretyczny wzór
  dawał 120 px zamiast 0 - mierzyć na Preview, nie liczyć) (stos 2200 = 4 × 420 + 3 × 120 + 160; przewieszenie 92 + 420 − 59 = 453).

**Układ kart „wariant A” (2026-12-01, obecny - zastępuje opisy szerokości, przesunięć i wysokości niżej):**
stos `fUkEsZbKM` jest **poziomy** jak kolumny listy prac (Desktop: max 1400, gap 60; Desktop Large: bez max, gap 40 - tak samo
jak `AxDnxynVv`) i ma dwa **stosy** po 2 kolumny siatki:
- **pile left** `rpNrslAqA` (kolumny 1-2, gap 120): karta 1 Herd → karta 3 Kłos → tail `nTXi39qWl` (390 px);
- **pile right** `YNaa8I6N9` (kolumny 3-4, gap 0): offset `BoO6rh5Ji` (**350 px** - prawy stos zaczyna niżej) → karta 2
  Słoneczny Stwór → odstęp `PmOAPcTa7` (120) → karta 4 Pełzacze → pauza `CG3Tub1F0` (160). Ramka karty 4 `J1cU3rqfj` usunięta.
Karty: szer. 100% stosu, bez translateX, **wys. 580 px wszystkie**, sticky top **92 / 124 / 156 / 188**; wnętrze: tytuł i opis pod
sobą (gap 16), niżej mapa **240 × 300** (ramka clip + dziecko z ryciną, **scale 1,35**, punkt 53% / 45%) obok faktów (etykieta 80 px).
Wjazd co ok. 318 px scrolla: 1 → 2 (obok) → 3 (na 1) → 4 (na 2). Koniec: pauza karty 4, potem odklejają się 4 → 3 → 2 → 1
co 32 px (każda wjeżdża na kartę pod sobą w swoim stosie), pasek odjeżdża z kartą 1. Oba stosy muszą mieć równą wysokość
(1790 px = 350 + 580 + 120 + 580 + 160; lewy tail = 350 + 160 − 120). Ramka sticky scope **1356 px**, tail spacer **493 px**
(wzór jak niżej: przewieszenie = 92 + 580 − 59 = 613).

**Od 2026-12-01: pasek i stos są w ramce in-situ sticky scope** `ArwMxZLqo` (stała wys. **2218 px**, gap 120, overflow visible),
a pod nią w `locations` pusty **tail spacer** `GpP_Qlrwr` (**449 px**). Ramka kończy się 569 px przed końcem stosu, więc pasek
odkleja się dokładnie wtedy, gdy rusza ściśnięty stos (karta 1 odkleja się przy dole stosu = 92 + 536 = 628 px; 628 − 59 = 569),
i karty odjeżdżają razem z paskiem. Wzór: wys. ramki = 59 + gap + wys. stosu (2608) − 569; spacer = 569 − gap `locations` (120 na DL).
**Po zmianie wysokości kart, sticky top karty 1, gapów lub paska - przeliczyć obie wartości.**
nagłówek **view-switch-bar** `ctJt45Zkj` - **sticky** top 0 (Paper, z-index 3), **wys. 59 px jak pasek na Home** (od 2026-12-01;
wcześniej 106 px z paddingiem 35), Content-wrapper 59 px, kreska absolute pod paskiem (bottom −3, jak `UzlQu0ycc` na Home) -
od 2026-12-01 **wygląda jak pasek „MY JOURNEY” z Home** (`euq1Rn0pR`), w jasnej wersji: **Content-wrapper** `Tjhotn2YM`
(poziomy, space-between) = napis `dKDr2rrDx` „IN SITU” (preset **Heading 3**, Night, h2) + ikona `alMSlMBP0`
(30 × 30, ta sama ścieżka z flagą, przekolorowana na Night: `RBuj2QD4DMs5fCe0b482oTdlOJI.svg`, aria-hidden) → kreska
`lCdx85ZNZ` (na Desktop Large była ręcznie ukryta - włączona, bo jest częścią wzoru). Kreska **znika od lewej do prawej przy scrollu, od przyklejenia karty 1 do przyklejenia karty 2** (od 2026-12-01):
Scroll Transform „onScrollTarget”, viewport **start**, punkt odniesienia **100%** / 50%, **6 kroków** po 1/6 skali przy
znacznikach (absolute w ramce scope `ArwMxZLqo`, co 85 px): `DYeZytFwM` 87 px (skala 1; = 59 pasek + 120 gap − 92 sticky
top karty 1) → `nMKGwwTJa` 172 (0,83) → `OdLGVpGKS` 257 (0,67) → `Aq3ahgfQR` 342 (0,5) → `CGqHm_5Dp` 427 (0,33) →
`fXeJ4OjRR` 512 (0,17) → `OvSqe4sL1` 597 (0; ok. moment przyklejenia karty 2). Tween 0,6 s [0.25, 0.1, 0.25, 1].
⚠ W tym projekcie „onScrollTarget” przeskakuje między stanami zamiast płynąć ze scrollem - stąd wiele małych kroków
(jeden krok 1 → 0 dawał nagłe zniknięcie, zgłoszone dwa razy). Po zmianie paska, gapu lub sticky top kart przeliczyć znaczniki.
kreska `lCdx85ZNZ` bez Scroll Transform (efekt zwijania skopiowany z paska Gallery chował ją do zera - usunięty); **in-situ-stack (sticky cards)** `fUkEsZbKM` (stack pionowy, wyśrodkowany, gap 120, **bez paddingu**, max 1400);
odstęp nagłówek → stos w `locations` = **200 px** (karta 1 wyraźnie podjeżdża do kreski). Karta 4 siedzi w ramce
**card 4 wrapper** `J1cU3rqfj` (z-index 2) razem z pustym **pause spacer** `CG3Tub1F0` (160 px): karta 4 stoi ok. 160 px
scrolla, potem jedzie w górę i **spycha** karty 1-3 (koniec stosu = koniec ramki karty 4). Mechanizm: stałe wysokości kart
**636 / 604 / 628 / 620 px** przy kroku sticky 32 px. Karta odkleja się, gdy dół stosu (= dół ramki karty 4) dojdzie
do jej dolnej krawędzi (top + wysokość): karta 3 przy 828 (karta 4 jest wtedy 8 px pod nią), karty 1 i 2 razem przy 772
(karty 3-4 są wtedy 8 px pod kartą 1). Od 2026-12-01 (prośba Piotra) **karta 2 jest pomijana** - nie jest spychana,
karty 3-4 przejeżdżają nad nią i ją zasłaniają, a spychają dopiero kartę 1. Wcześniej 644 / 636 / 628 / 620 (spychanie po kolei). **Zmieniając treść karty, nie
zmieniaj tych wysokości bez przeliczenia** (różnica wysokości = krok sticky − docelowy odstęp). Mapy w kartach 360 px.
Sticky ogranicza się do treści rodzica - do przedłużania postoju używać pustych ramek, nie paddingu. Karty = `<article>`, Paper, ramka 1 px Line, padding 56, gap 56, **position sticky**:
- **Herd** `Cny0zu05V` - szer. **88%**, sticky top **92 px**; tytuł `MEv5cWrKM` (Intro Quote, h3), opis `Vto8m_v4A`
  (Body 2 Instrument); mapa `m3W_JQ2cD` (ramka z ryciną Herd, 1fr × 360 px, kadr 53% / 45%, role img + aria-label);
  info `wyWH6oJGO` = lista faktów `F9A3ax7A6` (wiersze: etykieta Caption Muted 96 px + wartość Caption Night, kreska
  dół 1 px Line: Place / Year / Context / Material) + See more `zLdZ7RqGF` (link do Google Maps, nowa karta).
- **Słoneczny Stwór** `XU9fZaiXY` - **92%**, top **124 px**; mapa `BaecrXQGJ` tymczasowo Herd; opis, Context, Material = TODO;
  See more `FNQFc9fOS` **bez linku** (TODO).
- **Kłos** `yqtxV9FOv` - **96%**, top **156 px**; mapa `oav_BLdWE` tymczasowo Herd; wszystko poza linkiem = TODO;
  See more `a9qBiNgtV` → maps.app.goo.gl/eXRniHEhnmW9D6Xd7.
- **Pełzacze** `Ol8XhqbWk` - **100%**, top **188 px**; mapa `gQd6B6T90` tymczasowo Herd; opis = tłumaczenie z portfolio;
  fakty: Zawoja, Poland / 2021 / Land Art Festival in Zawoja / Sawmill offcut sticks; See more `lqXei_Jjn` → goo.gl/maps/b5okjDdMF94xfB3w5.
**Od 2026-12-01 (prośba Piotra) karty nieregularnie:** szerokości 88 / 90 / 94 / 96%, przesunięcie translateX:
karta 1 środek, karta 2 **−56 px** (w lewo), karta 3 środek, karta 4 **+48 px** (w prawo; wchodzi ok. 22 px w boczny
padding 60 px works-main). Szerokości w opisach kart wyżej są nieaktualne.
**Od 2026-12-01 (Piotr: „karty nie muszą być tak szerokie i wysokie”):** szerokości **74 / 76 / 80 / 82%**, padding karty 44,
gapy w karcie i w rzędach 40, mapy **280 px**, wysokości kart **536 / 504 / 528 / 520 px** (zasady jak niżej: h3 = h4 + 8,
h1 = h3 + 8, h2 = h1 − 32). Starsze liczby wyżej (szerokości, 360 px, 636 / 604…) są nieaktualne.
Rytm: sticky top +32 px na kartę (Piotr wskazał odstęp ze screena). Duplikat karty ląduje zaraz za
oryginałem - po duplikowaniu sprawdzić kolejność. Canvas źle rysuje sticky (karty nachodzą na screenshocie) - oceniać w Preview.
Komponent `location-map-tile` `rV26SIrIn` nie jest już używany (ma sizer 600 px - za wysoki do karty).

**Rząd lokalizacji „Herd” (2026-12-01, stan po przebudowie):** **locations-columns** `jP7D6wUMo` to **siatka 4 kolumny**
(gap 60 / Desktop Large 40 - te same kolumny co prace powyżej; wiersze Fit). Wcześniej Piotr ręcznie usunął kolumnę 2
i dał mapie 2fr - zamienione na siatkę, bo stack z 2fr przesuwał tekst o 20 px względem kolumn prac.
- **Mapa** = kolumna `CrzTyzEu9` (span **2**, z-index 2) → instancja `FUE25KNmu` komponentu **location-map-tile** `rV26SIrIn`:
  Rest `P0jcpbq01` = sizer `luXxJFX0c` (100% × 600 px) + map window `SZFhTXsJT` (absolute, piny 0, clip) → **map image**
  `AZk7xCoL3` (piny 0, obraz ze zmiennej **Map** `cpwEsMUg1`, **scale 1.12**, punkt odniesienia 53% / 45% = znacznik).
  Hover `xImNUljqj`: map image **scale 1** (oddalenie - widać większy obszar mapy), tween 0,6 s [0.22, 1, 0.36, 1].
  Dawne rozszerzanie na 2 kolumny wycofane: mapa ma już 2 kolumny, dalsze poszerzenie zakryłoby tekst.
  Grafika: `location-herd-map-mono@2x.jpg` (3000 × 1874; papier #F4F4F3, tusz Night - paleta strony), skrypt `tools/map-engrave.py`.
- **Układ od 2026-12-01 (prośba Piotra): mapa na środku.** Kolejność w siatce: tekst `Yx8DBBHl1` (kolumna 1, wyrównany
  **do prawej**, w stronę mapy) → mapa `CrzTyzEu9` „location map” (kolumny 2-3) → tekst `UQJXjLThp` (kolumna 4, do lewej).
  Wjazd: lewy tekst 0 s, prawy 0,1 s, mapa 0,35 s (reszta parametrów jak niżej).
- **Wjazd mapy (wersja prosta, 2026-12-01):** Scroll Transform usunięty (z „onScroll” mapa w ogóle się nie pokazywała w Preview).
  Teraz tylko **Appear „In View”** (próg 0,2, bez powtórki): tekst `Yx8DBBHl1` y 24 → 0, 1,1 s, bez opóźnienia;
  `UQJXjLThp` y 24, opóźnienie 0,12 s; **mapa** `CrzTyzEu9` y **56** → 0 + opacity, **1,2 s, opóźnienie 0,35 s** - wjeżdża
  chwilę po napisach. Ease [0.22, 1, 0.36, 1]. Wszystkie znaczniki (`loc-step-*`, `map-reveal-*`, `locations-end`) usunięte.
  Wniosek: Scroll Transform „onScroll”/„onScrollTarget” w tym projekcie nie daje płynnego ruchu powiązanego ze scrollem -
  do takich efektów używać Scroll Speed albo Appear.
- **Tekst:**
  kolumna `Yx8DBBHl1` = tytuł `iK0s9q1ub` „Herd” (Practice Title, Night, h3) + podpis `WiB3BebsD` (Body 2 Instrument, Night):
  „A herd of wild boars – four adults and five young – twisted from branches for the La Forêt Monumentale festival.”
  (fakty z portfolio); kolumna `UQJXjLThp` (opóźnienie 0,15 s) = miejsce + rok `kRNgTRRBA` („Rouen, France”, „2024”, Caption)
  + **See more** `E88i7jBk7` (napis `V0vRQwIyy`, preset links, Night; kreska `tA0F9td5y` = kopia ręcznej kreski z
  gallery-tab) → link do mapy pracy https://maps.app.goo.gl/Hge4oNXQEpN2Xp3t6 (nowa karta, aria-label). Do zmiany na stronę
  pracy, gdy powstaną podstrony prac. Znaczniki `loc-step-*` zostały w kolumnie `UQJXjLThp` (absolute).

**Ruch zdjęć w kadrze przez Scroll Section - wycofany (2026-11-30).** Próba: 10 wspólnych triggerów na stronie
(40 px × 80vh) + pola Scroll Section w komponencie. ⚠ API Framera nie potrafi ustawić pól typu Scroll Section na instancjach,
więc wymagałoby to 40 ręcznych wyborów - Piotr zrezygnował. Triggery, pola i warstwa photo-motion usunięte; karta jak przed próbą.

## Strona projektu (CMS detail) `/prace/:slug` `yInKXqgKX` (2026-12-09)

Jeden szablon dla każdej pracy z CMS Works. Layout Template „Strona ze stopką”. Breakpointy: Desktop `ddxWRc9Cd` (≥ 1200),
Tablet `sZnlski7S`, Phone `wMODcGpod`. Linki do strony: kafelki `work` w 4 kolumnach `/prace` (`pIn6duqwv`, `ZWba08DsQ`,
`Mp1nhJUBF`, `ztrgj6rWq`) i wiersz listy `K3gjPpJap` (href `/prace/:jkOY2Zimh` + Slug).

Drzewo (Desktop): **main** `JnW2jOBtL` (`<main>`, Paper, z-index 5 - stopka się odsłania; padding 0/60, T 32, P 20, clip) → **Content**
`Tw5HsUPnx` (maxWidth 1520) →
- **hero** `hFsFyiCrl` (`<header>`, 70vh / T 60vh / P 55vh, padding górny 80 / P 60, wyśrodkowany, bez eyebrow jak intro `/prace`; **bez maxWidth** od 2026-12-09 - wcześniej 1400 przy 1520 w Content, przez co na dużych ekranach „Go Back” odjeżdżał w prawo od kolumny):
  - **back link** `uK7dwZtzi` (2026-12-09, kopia przycisku z /prace, te same left/padding/rozmiary strzałki per breakpoint: absolute top 104, strzałka: ramka `el3EFlsIO` → wektor `De3Kr1X74` (shaft `H_igWa75V`, head `xaXvUakSf`), tekst „Go Back” `PqucQ8s0o`;
    link do **/prace** `qW27uWrNS`, aria-label „Back to projects”)
  **Wejście napisów (2026-12-09, wersja 2):** tytuł `FIslEIve2` (preset **Project Title** `o7_U9tmEL` 88 / T 68 / P 44 px, h1; 2026-12-09 - przejściowo był Heading 1 Wide 132, wcześniej Body 48) w ramce **title mask (reveal)** `xcbMPC_Bs` (100%, maks. 1200, padding 16/0/16/0, overflow clip), materiał `ePoX3o1JS` w **materials mask (reveal)** `bZNGorhAg` (padding 4/0/4/0, clip, widoczna gdy Materials ustawione). Oba teksty: Appear On Mount, wysuwają się z dołu spod krawędzi maski (y 320 / 40 px → 0, 1 s / 0,9 s, ease [0.22,1,0.36,1], opóźnienie **1,3 / 1,5 s** od 2026-12-09, wcześniej 0,2 / 0,4 - startują, gdy ciemna kurtyna odjedzie po przejściu z listy). Padding masek chroni ogonki liter.
  **Przejście z /prace (2026-12-09, wzór tux.co):** `pageEffects` na primary breakpoincie /prace `tGNBX0wX_` dla celu `yInKXqgKX`: nowa strona wjeżdża od dołu (enter y 100% → 0), lista cofa się (exit scale 0,96, opacity 0,4); tween 1,1 s, ease [0.76,0,0.24,1]. Inne przejścia: globalne „all” na Home (fade 0,2 s). Gap hero 4 px (bo padding masek). Efekt liter usunięty.
  **Pasek stopki (2026-12-09):** instancja Footer Bar `RhyFVIi_h` „footer-bar-fixed” w breakpoincie strony (fixed, top 0, z 9, pointer-events none), Scroll Variant: marker `AeMfdQyI5` (top main) → Desktop Hidden, marker `BsrOtoBBW` (dół main) → Desktop Visible - jak na /prace (`gPF9VAHTu`). Markery 1×1 px absolute w main `JnW2jOBtL`.
  **Ciemna kurtyna (2026-12-09):** ramka `y08qmuhR7` „kurtyna (przejście z listy)” w breakpoincie strony, fixed, z-index 100, kolor Night, top −1400 / wys. 1400 px (Phone −1000 / 1000), Appear onMount y +1400 (P +1000) → 0, 0,9 s, opóźnienie 0,8 s, ease [0.76,0,0.24,1]: najpierw zakrywa ekran (wjeżdża razem ze stroną), potem odjeżdża w górę. Działa też przy wejściu prosto z linku (ok. 0,8 s ciemnego ekranu). Px zamiast % - Appear przyjmuje tylko px; ekran wyższy niż 1400 px (P 1000) przez chwilę pokaże pasek strony pod kurtyną.
  **Powrót (2026-12-09):** `pageEffects` na `ddxWRc9Cd` dla celu /prace `qW27uWrNS`: lista wjeżdża z góry (enter y −100% → 0), strona projektu cofa się i blednie (exit scale 0,96, opacity 0,4); 1,1 s, ease [0.76,0,0.24,1]. Działa dla każdego linku do /prace ze strony projektu.
  tytuł `FIslEIve2` = **Title (EN)** (preset Body, h1, Night) + materiał `ePoX3o1JS` = Materials (preset „tytuły stron małe”, Muted, ukryty gdy pusty).
- **details** `ZKMl3KJ_P` (`<section>`, poziomo, 2 × 1fr, gap 24, wyrównanie do góry; P: pionowo, gap 40):
  - **media column** `k6NEuoSOd` (wys. 100% wiersza) → **media (sticky)** `eTf5VOODb` (sticky top 100 px; P: relative) →
    `ZV6Xuofby` Portrait image (widoczny gdy ustawiony; od 2026-12-09 wysokość Fit Image - całe zdjęcie w jego proporcjach, bez przycinania, bez maxHeight) / `KrpWyhxhS` Cover image (gdy Portrait pusty; proporcje 4:5, maxHeight 80vh).
    Sticky: zdjęcie stoi, prawa kolumna jedzie; gdy dojedzie do końca, obie kolumny idą w górę razem.
  - **info** `NArklHyna` (1fr, wys. **1fr** na D/T - rozciągnięta do wysokości wiersza; 100% nie działało, bo wiersz ma wys. auto; P auto; bez paddingu - kolumny równe) → **info content** `Znra4WYkQ` (**sticky top 100 px** na D/T od 2026-12-09, P relative; 100%, gap 56 / T i P 40; padding lewy 140 / T 100 / P 0 - odsuwa tekst, nie poszerza kolumny): description `JiYY5yzR6` [Description rich text `lfKNjrYVf` (gdy ustawiony) albo Short text
    `gTdLWIFuZ` w `x8_HTIqAC` (gdy Description pusty)] → **facts** `ko5TZZG55` (gap 32, w fakcie 4; od 2026-12-09 etykieta **Project Label** `MR1vctVxN` Muted + wartość
    **Project Body** `w_4rPdT3N` Night; opis i Short text też Project Body, ukryty gdy pole puste): Year `iSGGzYiKS`, Location + Country `eFmjG5XFj`,
    Materials `bzXsEXTiN`, Dimensions `g28_wzyJN`, Context `sqjGaUiTn`, Collaborators `Ht3qmqNaz` → **links (maps)** `p9AXlNHaS` (widoczna, gdy Google Maps ustawione; Panel button
    Secondary „Open in Maps” `iWquOIvCo`) → **links (video)** `gXYNDFWQQ` (widoczna, gdy Video ustawione; „Watch the video” `vKGAaK9eR`) - od 2026-12-09 dwie ramki, bo wspólna pusta ramka zostawała widoczna i dodawała 56 px odstępu pod faktami → **credits** `bkdpHVnWs`
    („Photography” + Photo credit, Caption).
- **gallery** `wTZSs5_Jr` (`<section>`, gap 24 / P 16, padding 240/0/100 · T 180/80 · P 140/60 (2026-12-09: góra ×1,5, dół o połowę mniejszy); ukryta, gdy Gallery puste). Zdjęcia =
  - **row 1 + statement** `BNRxKx2ez` (2026-12-09, pierwszy w galerii, stack pionowy gap **24**) = „row 1 - wide” `YHuvYZSin` + **statement** `Sdb9H9ANT`: stack poziomy gap 24, padding dolny 144 (T 108, P 84; P pionowo), widoczny gdy pole CMS **Short text** `KKaauZv8E` ustawione; lewa kolumna = spacer `pawfYeLzo` (P ukryty), prawa = tekst `Gx0FSHJGu` (preset Intro Quote `DNPvqvyeg`, Night) z polem Short text.
  Repeat po polu Gallery z offset/limit (fill = pole Image `MWuM94tbI`), każdy rząd ukryty, gdy zdjęć za mało:
  rząd 1 `YHuvYZSin` (zdj. 1, 3:2, cała szerokość) → rząd 2 `U_Na1iaxG` (zdj. 2-3, siatka 2 kol., gap 24, 4:5) →
  **gdy Gallery row 4 = Wide** `f5MrGV4Qa`: rząd 4 `twznFQDRt` (zdj. 4, 3:2) + rząd 5 `FMA37XvsJ` (zdj. 5-6, gap 24) ·
  **gdy Pair (domyślnie)** `s89qIuVXu`: rząd 4 `ro4nbX5Vy` (zdj. 4-5, siatka 2 kol., **gap 24 / P 16** od 2026-12-09, wcześniej 0) + rząd 5 `Y9LdrG6Ew` (zdj. 6-7, gap 24).
  Rzędy z parą to siatki 2-kolumnowe. **Od 2026-12-09 ostatnie pojedyncze zdjęcie idzie na całą szerokość:** każdy rząd-para ma obok wiersz „single wide” (kopia rzędu wide, 3:2, 720 px) widoczny tylko przy konkretnej liczbie zdjęć w Gallery, a para pokazuje się dopiero, gdy ma oba zdjęcia: rząd 2 `jfFzstl6M` (zdj. 2, gdy 2 zdjęcia; para `U_Na1iaxG` gdy > 2), Pair: `UtS6hKURZ` (zdj. 4, gdy 4; para `ro4nbX5Vy` gdy > 4), `hVqcPWRzF` (zdj. 6, gdy 6; para `Y9LdrG6Ew` gdy > 6), Wide: `Mw3nfyl6n` (zdj. 5, gdy 5; para `FMA37XvsJ` gdy > 5). Dziecko wiersza = Repeat offset/limit 1, fill = Image z Gallery. **Kadrowanie pojedynczego zdjęcia:** w elemencie Gallery w CMS można ustawić `positionX` / `positionY` (np. `tree.patch(item, {"$control__NYI0ZAt_H.2": {...zdjęcie, positionX: "29%"}})`) - Słoneczny Stwór, zdjęcie 3 (`sloneczny-stwor-6.jpg`) ma 29% / 50%, żeby stwór stał na środku kadru 4:5 (2026-12-09). Phone: rzędy 2 i 5 w 1 kolumnie, para z rzędu 4 zostaje obok siebie.
- Lenis `nxlRdNrnq` jak na `/prace`. Brak footer-bar-fixed (pasek stopki) - na razie tylko na `/prace`.

**„See the work” w Locations (2026-12-09):** instancje Panel button `okJ4OzP65` (Herd → praca Stado `herd`), `lKP8do0vT` (Słoneczny Stwór),
`M2b3bUkma` (Kłos), `F6DM6O2Id` (Pełzacze) linkują do strony projektu `/prace/:slug` (link na stałą pracę z CMS), w tej samej karcie
(kontrolka New tab = Off), aria-disabled zdjęte. Repliki D Large / Tablet / Phone dziedziczą.

## Strona Works (2 kolumny) `/works-2` `dPD4WNbb7` (kopia `/works`, 2026-11-28; tylko Desktop `jrGG2Rt6v`)

Instancja `v_HaIKohs` komponentu **works-columns** `URXZrDPaX` (Variant 1 `yqSkMZvz9`, gest **Hover** `yeVZWKSGb`:
zdjęcia Grayscale 100%, przejście 0,4 s). W środku `columns`: dwie **niezależne** kolumny (poziomy stack, gap **8 px**,
**max 880 px**, wyśrodkowane), każda to osobna lista CMS (stack pionowy, równy odstęp **40 px**):
- obie listy mają też filtr **Show on Works = On** (2026-11-29);
- lewa: filtr **Column = Left**; karta = [rozpórka 0 px] + [zdjęcie (+ tytuł)] - zdjęcie dosunięte do środka;
- prawa: filtr **Column = Right**; karta = [zdjęcie (+ tytuł)] + [rozpórka].
Rozmiar zdjęcia: **gap** karty podpięty do pola CMS **Grid size** (Large = 0, Medium = 90 px, Small = 170 px; kolumna
ok. 436 px). Zdjęcie: Fit Image + kolorowa kopia „image-color (hover)” obok (Hover → opacity 1).
Hover tylko nad zdjęciami (2026-11-29): instancja `v_HaIKohs` pointer events **none**, `media` `LYUVJTrE_` i `Ws7Tdewc9` **auto**.
Tytuły są w kartach, ale **ukryte** (2026-11-28, prośba Piotra: „na razie ukryj podpisy”); lewa: do lewej, prawa: do prawej.
Pola CMS: **Column** `CUp2nDYZa` (Left `JE6iC0PnS`, Right `OYQoam6NM`; na start na przemian), **Grid size** `TGoD3Ahi_`.
⚠ Padding nie da się podpiąć do pola CMS osobno dla jednego boku - stąd rozpórka + gap.
Poprzednia wersja (siatka 2 kolumny z rzędami, komponent works-grid-2col) usunięta.

## Nav Bar `ECLoOCCHr` — menu pełnoekranowe (2026-11-20)

Komponent (bez overlay, bez custom code). Root wariantu = `<nav>`, pionowy stack, padding `0 16px`, overflow clip.
- **Warianty zamknięte:** Desktop White `PKP79zZJ_` (primary), Desktop Black `SdizDLgxu`, Tablet White
  `lOwMG1XiX`, Tablet Black `mCSjiTuhs`, Phone White `i2tgDvjkO`, Phone Black `Ii_PrCq2k` (dawne „Mobile”).
- **Warianty otwarte:** Desktop Open `ie2h56T5S`, Tablet Open `QU72InY3n`, Phone Open `gBUFzCXNV` —
  tło token **Night** `y6um7al0w` (#1B1B1B), `minHeight: 100vh` (Framer nie przyjmuje `height: 100vh` na
  wariancie komponentu), przejście tween 0,6 s.
- Struktura: `UlU0nzIq3` nav-row (linia dolna 0,5 px; od 2026-11-20 trzy części: `DleEx3DjC` nav-row-left 1fr
  z hamburgerem `OOgm1RAxl` · logo `iyXc2Haid` → `/` **na środku** (od 2026-11-20: **12 osobnych liter** + odstęp `pAS1B9MpM`, każda z własnym
  obrotem / przesunięciem / skalą, preset Logo Script, w Black — Logo Script Dark; ramka pochylona −8°;
  stary tekst `kAw3N4j00` usunięty 2026-11-20;
  dawny logotyp SVG był maską ramki: `uSAvd2qsAvbTUDNT5VcSshybTF4.svg`) · `VW7CEorPF` nav-row-right 1fr z przyciskiem
  Contact `eVB1wQuPY` = instancja „Nav bar button outlined” `flntBxkgE`, bez linku) →
  `tHAjPmZye` nav-menu (ukryte w zamkniętych, widoczne w Open; od 2026-11-20 wg szkicu `JfmuN1_YU` na stronie „Robocze”):
  - `TeGGXVBLU` nav-list — wyśrodkowana kolumna (gap 48 / 40 / 28 px): Work `E00Wq41qe`, Exhibitions `YRqINZHOg`,
    About `KOSrIErZS`, Contact `dq03FGQzu`, Publications `m6Fj5zoMG`; tekst presetem **Nav Primary 2** `iESRe_5Uf`
    (wersaliki), pod każdym „bar-line” na całą szerokość (ręcznie rysowana linia — maska SVG jak w Footer Bar).
  - `WQcXBeASU` nav-menu-footer: socials `BwpZKSPeb` (Instagram, Facebook) po lewej, `VZn4ZDpNd`
    „© 2026 Ewa Dąbrowska. All rights reserved.” po prawej (na telefonie pod sobą).
  - W Open ukryte: logo i przycisk Contact w pasku; widoczny EN / PL `iYrl_UOC4` w prawym górnym rogu
    (w `VW7CEorPF`); linia pod paskiem przezroczysta. **Performance usunięte z menu** (decyzja Piotra).
  - Każdy link to ramka z hover (opacity 0,5). **Linki bez `href`**; social bez URL.
- **Zasady budowy paska (2026-11-20, po nagraniu Piotra):** górny wiersz `UlU0nzIq3` ma **ten sam układ we
  wszystkich 9 wariantach** — logo, Contact i EN / PL są zawsze w warstwach, a w wariantach przełącza się tylko
  **opacity** (+ `pointerEvents: none`), nigdy `visible`. Dzięki temu wysokość paska i linia pod nim się nie
  ruszają przy otwieraniu. EN / PL `iYrl_UOC4` leży **absolutnie** na miejscu przycisku Contact (prawa kolumna
  `VW7CEorPF`, piny prawo/góra/dół) — przenika się z Contact zamiast wjeżdżać z boku. Padding wiersza: desktop
  15/20 px, tablet/telefon 11/0 px.
- **Hamburger:** obszar kliknięcia 44×44 px (linie bez zmian, przy lewej krawędzi), `ariaRole: button`, `tabIndex 0`, aria-label „Open menu” / „Close menu”. Klik (`onTap` →
  SET_VARIANT): White/Black → Open danego rozmiaru; Open → White. W Open linie (`ERKAKLz7L`, `kEFBSpbbT`)
  mają translateY ±3,5 px → jedna pozioma kreska.
- Na Home: wrapper `zbBVXvrUI` (`<header>`, absolute, left/right 0, z-index 10), instancja `xLcWXJD7r`
  przełącza przy scrollu White/Black (desktop: Desktop, **tablet: Tablet White/Black**, telefon: Phone).
- W komponencie leży też ramka `GkUviYHV8` „OLD — stara wersja paska (nieużywana)” — kopia Piotra; Framer nie
  pozwala przenieść jej poza komponent. Można ją usunąć, gdy nie będzie potrzebna.

## Strona 404 `/404` `nmeRmMMOt` (struktura od 2026-12-02, układ wg makiety Figma `570:346`)

Breakpointy: Desktop `dh24mHek9` · Tablet `AUNa1UIAj` · Phone `RO5gjRpuH`. Zmienna strony **Current work** `BtnIJJvjR`
(string, start `sloneczny-stwor`).

```
Main `ixUD3GWNC` (<main>, 100vh, maxWidth 1600, padding 0)
├─ 404 (tło) `bpD5um10a` - ABSOLUTE, środek (X 50%, Y 52% / P 45%), Instrument Serif 644 px (T 430, P 220), biel 4%,
│    aria-hidden, bez kliknięć. Zastąpił dawny nagłówek „404” obok „Page not found” (ramka 404-header usunięta)
├─ Page not found (h1) `kGpIEM7IN` - ABSOLUTE, środek paska u góry (top 31; P: top 100, pod paskiem), preset Hero Eyebrow 2, biel 60%
├─ navi - bez kreski `kOddSwree` (navi-top, absolute, góra; Go Back = tak; Line opacity 0,25; Hamburger visible = nie)
└─ 404-work-list `hQWV05psn` (lista CMS Works, limit 1, filtr Key = Current work; Empty State `wE4yuHrJU`)
   └─ 404-work `MA26rQnMR` (jedyny element, cały ekran, stack pionowy)
      ├─ 404 headlines `wajfB1Psj` - ramka ze **zwykłym tekstem (bez CMS)**: warstwy „headline - <tytuł pracy>”, każda
      │    (od 2026-12-02: 8) widoczna tylko, gdy Current work = slug tej pracy (np. `QMMozJn19` - Solar Creature). Tekst wpisujesz ręcznie na canvasie;
      │    preset 404 Headline, kursywa = fragment z fontem Instrument Serif Italic. ABSOLUTE: left 56 (T 24), środek wysokości,
      │    szer. 640 (T 400); P: w przepływie, na górze, 100%. Nowa praca w pokazie 404 = zduplikuj warstwę i zmień slug w Visible.
      ├─ 404-info `enIdhGHuA` (1fr, dół; padding dolny D 19 / T 48 / P 24; Appear 1,1 s przenikanie)
      │    └─ title-meta `ICSF43ZrW` (gap 18 = odstęp linii od meta): title-line `UmRjS2eQ8` (stack, gap 18 = odstęp tytułu od linii; P środek) [title-row `mtrvDkwKW` (poziomo, gap 10, P środek) [numer `gZ8_O7CJb` (pole CMS 404 no. `QxpxN6Wd9` + sufiks „.”, preset jak tytuł, biel 80%) → Title (EN) `BWaiaMyJv`] → line `BgHbKluTq` (1 px, biel 18%, 352 px,
      │       przesunięta −32 px do krawędzi kreski nawigacji; T 300 / 0 (na Tablet tytuł już stoi przy krawędzi 24 px); P 120, środek)] → meta `vY9f7hX52` (min. wys. 46 px = 2 linie, wyrównanie do góry - tytuł zawsze na tej samej wysokości)
      │       [year `Oz13R5jgb` · dot · place `p2H1S7BWM` (Location + „, Country”) · dot · materials `BbRFIxbED`],
      │       preset 404 Label, kropki znikają przy pustym polu. Short text `ZiwMf93Ej` ukryty (nie ma go w makiecie).
      ├─ ArtworkMorph404 (drawing) `uSspJhrOV` - ABSOLUTE: right 56, bottom 138, szer. 640 px, wys. 58,5vh
      │    (T: right 24, 440 px × 32,5vh; P: w przepływie, 320 px × 35vh, wyśrodkowany)
      (404-bar przeniesiony 2026-12-03 do osobnej listy ↓; na P 404-work ma padding dolny 109 px = miejsce na pasek)
404-bar-list `eWyMczos6` - druga lista CMS Works (limit 1, ten sam filtr Key = Current work), bezpośrednio w breakpoincie
│    (poza Main 1600 px): ABSOLUTE left/right/bottom 0, z-index 2
└─ 404-bar-item `g0Pk9r5Ub` (padding boczny D/T 24, P 16)
   └─ 404-bar `QBAmR8Tjx` - border-top 1 px biel 18% (= kreska, zawsze 24/16 px od krawędzi ekranu, równo z navi);
      │    padding pionowy D 20 / T 24 / P 16
      └─ bar-row `aZMHSyENn` (maxWidth 1552, środek, space-between; padding boczny D 32, T/P 0)
           prev `vBCaZtqyx` · counter `ygOZdpRjF` (pole 404 no.; D/T „01 / 08”, P „1 / 8” - bez zera wiodącego) · next `O2UjnirF6` (Set Variable z referencjami tej listy)
```
- Kliknięcia (prev / next) i zdarzenia rysunku Next / Previous: Set Variable Current work ← Key poprzedniej / następnej pracy.
- Plik kodu `ArtworkMorph404.tsx`: rysunki i animacja „Splot”; kontrolki Work slug (= Key), Color, Line, Hold, Morph, Frames/s,
  Wobble, Line boil, Autoplay (tymczasowo wyłączony), Hover pause, zdarzenia Next / Previous.
- Linter: kontrast „404 (tło)” - celowo (dekoracja).

> **Logo w paskach (od 2026-12-31):** ramka 160 × 26 z maską SVG (plik `s1zDAhu97G3WEkJQqUVAzJ2iQJc.svg`), bez warstw w środku. Navi Top `CyqmIFAYB` (4 warianty), Mobile Menu `pd_YS2gVy` i `qbA_QVJUr` (po 2 warianty). Komponent Logo `iJ6aoOfi7` usunięty 31.12.
> **Usunięte 31.12 (starsze wpisy o nich są nieaktualne):** Mobile Bar Test, Navi-Footer Test, Navi Top Mobile Test, Row Hover Old, Row Curtain, Hamburger, Logo / Logo Vector. Lista ID: `decisions.md`, 2026-12-31, „Logo jako maska”.

> **ED Official, navi-top `kXt1_NbzS` (2026-12-19):** warianty Navi white `UM2pca82o`, Navi black `X9aezXAzQ` i próbny **Navi black - logo odręczne** `WyPiokuKx` (odręczny napis, od 2026-12-20 nieużywany - `/projects` i `/about` wróciły na Navi black).

## navi-top `TResx8GqO` — nowy pasek z menu „roletą” (2026-11-21)

Na Home: instancja `OIeRrf3DF` (od 2026-12-09 **w ramce `TRBJ2F7uj` „navi-top load-in (tylko Home)”**: absolute, piny L/R/T = 0, 100%, z-index 10, Appear **On Load** y −60, opacity 0, 1 s, opóźnienie 1,6 s, ease [0.22,1,0.36,1] - przeniesione z wariantu menu-closed komponentu; sama instancja relative, 100%). Wysuwa się tylko na samej górze strony: appear **In View**, próg 0, replay, schowany = Y −40 px + opacity 0, 0,4 s (2026-11-28; wcześniej fixed + Scroll Direction). Warianty: **navi-open** `uSok_Ju8O`
(primary, wysokość z rozpórki) i **navi-closed** `lmfEqZApa` (**80 px** od 2026-11-30; wcześniej 74 → 80 → 100). Oba bez tła, overflow clip.
- `kNqO7Bcte` top-bar-container (absolute, góra, z-index 1) — hamburger, logo, Contact / EN-PL, Navi-line.
  **Wysokość z paddingu (od 2026-12-03):** `navi` i `navi-row` mają wysokość auto; pionowy padding pochodzi ze zmiennej
  **Navi-main-padding** `iPVVI4H7j` (44 px treści + 2 × padding): Desktop/Tablet **18 px → 80 px**, **Phone 12 px → 68 px**
  (domyślnie „18 0 18 0”). Wysokość nie da się podpiąć pod zmienną, stąd padding. Ta sama zmienna daje padding
  menu-panelu (pionowy padding symetryczny, treść wyśrodkowana - bez wpływu). Korzeń navi-closed zostaje 80 px (bez tła).
  Logo `ue2xEXXLt` **151 × 27,5 px**, proporcja 5,5 (od 2026-12-01; wcześniej 128 px szerokości przy proporcji 5,29).
  menu-panel w navi-closed: Bottom **80 px**.
  Zmienna **Hamburger visible** `lIvv6UE1r` (boolean, domyślnie tak; 2026-12-03) pokazuje/ukrywa hamburger-wrapper `xunJoZMWg` (na `/404` = nie). `navi-row` ma minHeight 44 px, więc bez hamburgera pasek zachowuje wysokość 80/68 px.
  Strzałka „Go Back” `BwLaXhweS` (w Nav-back `e6ebM4i7A`) = maska SVG `arrow-left-flat.svg` **20 × 13 px** (od 2026-12-03: ogonek prawie płaski, lekko wznosi się i opada na końcu - wg szkicu użytkownika; wcześniej 27 × 13, dłuższy i stromszy), kolor z fill.
  Zmienne **Arrow scale** `g2KIBxSx6` (skala strzałki, origin lewo-środek, domyślnie 1) i **Back gap** `noROmk2tM` (gap w Nav-back, domyślnie 8). Na Phone (instancje `dHjtNw9CSOIeRrf3DF`, `aMSgMokL0dJPtTooH5`, `UQEhNHaLXh8gHb7oaJ`, `RO5gjRpuHkOddSwree`) = 0,7 i 2 - strzałka o 30% mniejsza, a widoczny odstęp do tekstu zostaje ok. 8 px (skala nie zmienia miejsca w layoucie, więc gap kompensuje 6 px). Nowa instancja na Phone - ustaw te dwie wartości ręcznie.
  Zmienna **Line opacity** `GtlTTBMmi` (2026-12-01) steruje przezroczystością Navi-line w menu-closed (domyślnie 0,1; na `/404` = 0 - pasek bez kreski).
  **Od 2026-12-16 maska logo = `Ewa Dabrowska logo navi uproszczone.svg`** (asset `EBdQgE6F20IGx6oXJRTSRTfgY.svg`, viewBox 88 × 16, z Figmy `834:426`; zob. decisions.md). Wcześniej, od 2026-12-01, maska = **`Ewa Dabrowska (stroke) v2.2.svg`** (asset `5r9O4FjRm503l5MEon5W96m3tY.svg`, 87,24 × 15,87,
  podpis v2.2 „dopracowany” z Figmy „E.D. Web” `545:2`, plik w repo `content/logo/podpis-v2-1-dopracowany.svg`; zob. decisions.md).
  Skala jak przy poprzedniej wersji (ok. 1,73 px na jednostkę), więc „E” i „D” mają tę samą wielkość, a logo jest szersze
  przez większe małe litery. Maska ustawiona w obu wariantach (`ue2xEXXLt`, `lmfEqZApaue2xEXXLt`). Kolor nadal ze zmiennej
  wypełnienia `IBnJLnl5N`. Na canvasie komponentu leżą luzem: źródłowa ramka z aktualną maską `mN6LokBep` i stara kopia `kH4KoLxXD`.
  Wcześniejsze maski: `Ewa Dabrowska (stroke).svg` (74 × 14, do 2026-12-01), `logo2ed.svg` (79 × 16, kontury, do 2026-11-30).
- **Wyrównanie do pasków sekcji (2026-11-30):** logo i prawa krawędź kresek hamburgera leżą w tej samej linii co napis
  i ikona w paskach sekcji Home („Explore projects”, „My Journey”). Odstęp = zmienna instancji **Navi-main-padding**
  `iPVVI4H7j` + 4 px paddingu `navi-row` `SEi4l600t`: Home Desktop `OIeRrf3DF` **56** (→ 60 px), Tablet **20** (→ 24),
  Phone **12** (→ 16); `/prace` `Cxpmcf8o_` / Desktop Large **56**.
  **Szablon Navi-Footer** `S7IqzysRp` (instancja `ivAe2vpXt` „navi-top (szablon)”) od 2026-12-11 **równo z kreską** (prośba Piotra):
  Navi-main-padding Desktop **18 20** (→ 24 = Line inset 24), Tablet 18 20 (→ 24, bez zmian), Phone **12 12** (→ 16 = Line inset 16; wcześniej 16 → 20).
  Zmierzone: logo i hamburger 24/24 (D, T), 16/16 (P) = krawędzie kreski. **Home `OIeRrf3DF` tak samo od 2026-12-11** (Desktop 56 → 20,
  Phone `dHjtNw9CSOIeRrf3DF` 16 → 12, Tablet 20 bez zmian) - już nie równo z paskami sekcji (60), tylko z kreską. `navi-row` ma **maxWidth 1600 px** (zmiana Piotra 2026-11-30;
  wcześniej 1408 = dokładne zrównanie z sekcjami także powyżej 1520 px). **Navi-line** `OmrYt6QwD` (2026-12-03) siedzi w
  **navi-line-wrap** `qbSQDpnH6` (absolute, piny lewo/prawo/dół 0, poziomy stack, pointer-events none) między dwoma
  spacerami 0 px (`ooFzSpFwP`, `nkbiryqc4`); sama kreska ma szerokość 1fr. Odstęp od krawędzi ekranu = **gap** wrappera,
  podpięty pod zmienną liczbową **Line inset** `F12Y1yT9j` (domyślnie **24**; instancje na Phone **16**). Niezależne od
  paddingu paska. (Framer nie pozwala podpiąć paddingu ani pinów pod zmienną - stąd gap.)
  Zmierzone na screenshotach: 60/60, 24/24, 16/16 px - zgodne z paskami sekcji. Kreski hamburgera w wariancie
  zamkniętym leżą przy prawym brzegu pola 44 px (bez dodatkowego przesunięcia).
- `rYB7_toMi` „100vh” — pusta rozpórka (relative, 100vh); bez niej otwarte menu spada do 200 px.
- `OPG86_Pmg` menu-panel (absolute L/R/B, 100vh, Night, z-index 0; navi-closed: Bottom 100 px) →
  `CWJfR8V2e` links-100vh → linki (work `OtV__FjxS`, nav-primary-button `irKeFJFBu`, `HjwH49EAE`, `N8wcphCcb`;
  w navi-closed wariant **Hidden**) + `NHjiomG5_` footer (absolute, dół).
- Komponenty linków: `nav-primary-button` `pB54bUj0P` (Variant 1 `Qlf_qkVYD`, Active `w0UmIuFfn`, Hidden
  `TUbLR9wld`; maska napisu `ExbWSBbrb`, napis `IVn6CHTJH`) i `work` `GEthf1YJG` (Variant 1 `sQCK6LpXo`,
  Variant 2 `NnH0iwuu7`, Hidden `b6EX11KgP`; maska `vg8Yr6_5b`, napis `qJIiq6o_2`).
  Od 2026-11-28 oba mają w środku ramkę **`row`** (`mxSaj3XC9` / `DHvYHLZfD`) z napisem, kreską i `wipe`;
  zmienna „Padding navi links” (na korzeniu komponentu) trzyma tylko **boki** (w navi-top `0 80 0 80`, gdzie indziej 0),
  a górne **44 px** w `nav-primary-button` jest stałym paddingiem `row` (w `work`: gap 44 px w `line above + text`).
  Od 2026-11-29 `text-mask` ma padding dolny **4 px** (napis 4 px wyżej nad kreską, odstępy między kreskami bez zmian;
  napis w `wipe` podniesiony o tyle samo). `wipe` jest przypięty L/R = 0 do `row`.
- **Kolory na zmiennych (2026-11-29):** Bar color `IBnJLnl5N`, Menu background `hrxgmkT0G`, Menu color `ZiFaCaRP9`
  (domyślnie wygląd Home). Na `/works` instancja `Cxpmcf8o_` ma Night / Night / Paper. Szczegóły i ID zmiennych
  w zagnieżdżonych komponentach: `decisions.md` 2026-11-29.
- Szczegóły animacji: `decisions.md` (2026-11-21, „roleta”).
- ⚠ W komponencie leży luźna stara ramka „Desktop Open” (`o7uYvB9DP`); jej hamburger ma akcję Set Variant do
  nieistniejącego wariantu (błąd w diagnostyce Framera) — do usunięcia razem z ramką.

## Home — breakpointy

| Breakpoint | ID |
|---|---|
| Desktop Large Primary (1200) | `jKwXMbO36` |
| Tablet (810) | `YinCLfjHu` |
| Phone (390) | `dHjtNw9CS` |

Węzły w replikach mają ID złożone, np. Hero na Phone = `dHjtNw9CS` + `MbHe0i_sG`.

## Home — drzewo (Desktop)

```
jKwXMbO36  Desktop Large Primary (fill #000, stack vertical)
├─ nMDvE6f04  lenis (Lenis)
├─ zbBVXvrUI  nav-bar-scroll → xLcWXJD7r nav-bar-scroll-inner (Nav Bar)
├─ O63VKWwFo  footer-bar-fixed (Footer Bar)
└─ GI46d7Pmp  Main
   ├─ MbHe0i_sG  Hero            #hero      100vh, tło token Night (warstwy uporządkowane 2026-11-21)
   │    xFXsEh5DM „Stwór 6” — zdjęcie na całe hero (absolute, piny 0/0/0/0, z-index 1, alt-text)
   │    ycitzB0yn photo-dim — przyciemnienie (Ink; opacity ustawiona przez Piotra), nad zdjęciem, pod tekstem
   │    z2KrpmppH wrapper (z-index 2, max 1200) → PRqOQDz7Q typo:
   │      cpclYQakr eyebrow-group → XWLFp0Xq3 hero-eyebrow „a tender look beyond” (Hero Eyebrow) + ZVLMQ7A1h bar-line
   │      e0N8XfIys heading-01 → fSAxILuDe (h1) „Land art, sculpture, and sound” (Hero Statement, max 960 px)
   │    **Sekwencja wejścia:** hasło 0,3 s (Text Effect linia po linii: fade, 36 px w górę, blur 6 px, 1,1 s,
   │    co 0,15 s) → razem z paskiem nav (1,6 s): eyebrow (fade + 14 px w górę, 1 s) i linia (fade + skala
   │    0,2→1, 1 s). Przy zmianie opóźnienia paska (`xLcWXJD7r`) zmień też te dwa.
   │    B9kXdfngL scroll-arrow · QuXEKed3G socials (qJK7mwyTh Facebook, zztZovkXY Instagram)
   │    Usunięte 2026-11-21 (wyłączone na wszystkich breakpointach): heading-02 „& Sculpture”, stare
   │    „photo wrapper” z wyciętym zdjęciem rzeźby.
   │    ⚠ Stan 2026-11-29: Hero to `tkpbRnmVq` (sticky, 100vh, Night) → `ORa68RRJe` wrapper (**Appear „Scroll Direction”:
   │    opacity 0,6 + y 40 px, 0,8 s, replay**) → `OtWRtM33I` typo („Land-Art” `wtN8N1EmL`,
   │    „& Sculpture” `CgUxjs80d`, podtytuł usunięty 2026-12-10; CTA „See the works” `QTyYgpL81` → /prace (odręczna ramka = SVG `UgJGszPY1`, od 2026-12-11) w `pyZh13nG4` subtext-group, zIndex 3; subtext `QFf3pVhP7` ma stałą wysokość 33/33/65 px, a typo `OtWRtM33I` overflow visible, żeby nagłówek nie zmieniał położenia) + `cijhcPGBz` photo wrapper → `an78vYS_x` wycięta rzeźba;
   │    `X8NHQKNpW` scroll-arrow, `FxENfZO11` socials. Opis wyżej dotyczy starszej wersji Hero.
   │    scroll-arrow (od 2026-12-09): ramka i ikona `fYi_YuEj7` biel 50% (`rgba(255,255,255,0.5)`, nadpisane też w
   │    replikach T/P); ikona ma Loop wg karolinahess.com (od 2026-12-09): y 6 px, mirror, 0,4 s, ease [0.42,0,0.58,1],
   │    przerwa 0,6 s na obu końcach (cykl ok. 2 s), pauza poza ekranem.
   │    Ikony socials w hero (`yHGi8N2BH` Facebook, `VbGICyBgM` Instagram) też biel 50% od 2026-12-09, jak strzałka. Stan na 2026-12-30: socials `BPIYdvKE_` (od 31.12 po południu zastąpione instancją komponentu Socials `Dpsp8cUIY`, wariant Hero; w stopce `wnSVYrODk`, wariant Footer), dawniej Facebook `oqScNSEwq` (ramka z maską, kolor = Fill), Instagram `S3IIJtek2` (tak samo); hover obu: Fill na biały.
   │    (ED Official, 2026-12-28: `bottom elements` `jmG4wNrd5` → strzałka `n938il7Qq` (ikona `Z_u9WrR25`, od 2026-12-30 Loop y 3 px) + socials `BPIYdvKE_`; od 2026-12-30 środek 50 %, max width 1680, padding 0 44 0 40,
   │    żeby ikony trzymały prawą krawędź „Contact”.)
   │    Odstęp między nimi (gap `FxENfZO11`) 40 px od 2026-12-09 (wcześniej 28 px); repliki T/P dziedziczą.
   ├─ a4blNq1t9  Projects-pasek sticky (59px) — vd9XkMmi0 „Explore projects”
   ├─ vwdTZARvA  Projects        #work (Scroll runway RPSCNyuOK)
   │    EBDMHlsbW intro „A multidisciplinary art…” · pky5JYXw5 Intro Subtext
   │    podpisy: Oj16NppMH Płaskorzeźba · tZPu6cFZr Słoneczny Stwór ·
   │             i2N136b3V Państwo Gąbczakowie · cry8ujNyS Herd (= „Dziki”, slug `herd`)
   │    F9wbx7YX3 wszechkarmicielka-video (Video)
   └─ WsnqpbDjZ  footer-reveal-wrap
        ├─ vJjOZlmbG About  #about — jOjY0LRDG „My Journey”, WofT2fgDc cytat,
        │     (ED Official, inny projekt: rysunki w wierszach Practice, ID w decisions.md 2026-12-27)
        │     Practice: jmcxRpJ7U / xcfzwDUar / tGNhInyzO / Mi6naZeIe,
        │     DJOzTCWGP „Read more” + Dn5XeEUW7 Read More Underline
        └─ stopka NMyUr1YCD (wariant B od 2026-12-03, patrz niżej): XX1mW0A7e „Get in touch” (preset Footer Get in touch `eXP5KgFQR`, podkreślenie 80 px; w Navi-Footer `C1piT0kqO`), mTqFRSUk0 e-mail,
              top 1 SETKFSe4j → info-center IN6VeH1YT (info p8i5Uf8Wf) + footer-language [B] jwwXMPYLT,
              footer-bottom [B] GNJ6uSyjs (Instagram · Back to top ogFx1u2l8 href `/#page-top`, smooth scroll · Facebook; Site credits · ©),
              footer-bottom [A klasyczna] mmWFoUaUR (ukryta: kolumny Menu / Contact / Legal, xCRqk8oKn Back to top → `/#page-top`)
```

## Stopka: wariant B i powrót do klasycznej (od 2026-12-03)

Wygląd wg Figmy „E.D. Web” `608:2`. Klasyczna stopka nie została usunięta - jej dół jest tylko ukryty.
Zmiany są w **dwóch kopiach** stopki: Home i szablon „Strona ze stopką”.

| Kopia | blok LANGUAGE [B] | dół [B] | dół [A klasyczna] |
|---|---|---|---|
| Home `NMyUr1YCD` | `jwwXMPYLT` | `GNJ6uSyjs` | `mmWFoUaUR` |
| Szablon `QSxr6FIow` | `ozF2mMJ6U` | `ekLgvhKcb` (Back to top → `/prace#footer-bar-hide`) | `VVDISh2W7` |

**Powrót do klasycznej stopki** (w każdej kopii): ukryj „footer-language [B]” i „footer-bottom [B]”, pokaż
„footer-bottom [A klasyczna]” (Visible w panelu po prawej). Wrapper „info-center” może zostać - bez bloku LANGUAGE
wyśrodkowuje „Get in touch” tak jak wcześniej. **Footer Bar** (wysuwany pasek) i znaczniki `footer-bar-hide` /
`footer-revealed` nie były zmieniane - działają w obu wariantach.
Breakpointy Home: na Tablecie `top 1` jest poziomy (Get in touch po lewej, LANGUAGE po prawej na dole), bo w pionie
brakowało miejsca; padding dołu B: Tablet 0 24 24, Phone 0 16 20 (pas linków 22 px w pionie, meta 16 px).

## Warstwy (z-index) na Home — stan 2026-11-20

Dzieci breakpointu (jeden kontekst nakładania, wszystkie breakpointy bez nadpisań):
`zbBVXvrUI` nav-bar-scroll **10** (absolute, u góry strony) > `O63VKWwFo` footer-bar-fixed **9** (fixed, góra
ekranu, `pointerEvents: none`) > `GI46d7Pmp` Main **8** (relative).
⚠ Footer Bar musi mieć wyższy z-index niż Main — przy równych wartościach Main (późniejszy w kolejności)
przykrywa pasek i ten „nie wysuwa się” (zob. decisions.md 2026-11-20).
Z-indeksy wewnątrz Main (np. sticky pasek About `sHRNN4Tvd` = 11) działają tylko w obrębie Main.

## Triggery i anchory w ED Official (nazwy ujednolicone 2026-12-28)

Zasada nazw: `zasady-klika-struktura.md`. Scroll Section triggera = nazwa warstwy z łącznikami (np. „trigger gallery start” → `trigger-gallery-start`). Nie usuwać. Efekty wskazują warstwę, nie tekst nazwy, więc zmiana nazwy ich nie psuje. Starsze wpisy w `decisions.md` mają dawne nazwy; ID się nie zmieniły.

| Strona | Warstwa (ID) | Dawny Scroll Section |
|---|---|---|
| Home | trigger main-text drift start `nrVv4bzW4` | `intro-drift-start` |
| Home | trigger main-text drift `AEFttPwao` | `intro-drift-range` |
| Home | trigger subtext start `dVDQYPoId` / switch `Ll1pKa3l5` / slide `fCvZbz_QZ` | `outro-text-start` / `subtext-switch-2` / `outro-text-range` |
| Home | trigger photos entry `pjIeaPDbK` (na Phone 100vh nad sekcją, pinned od góry) / pinned `Gzw5d78js` / exit `v2ApLIm7d` | `depth-entry-range` / `depth-pin-range` / `depth-exit-range` |
| Work | trigger group switch-line `OiIJwYL_Y` → show `y8qrb77MH` (0-30 px) / hide `hZT1YmLMo` (30 px - koniec) | `switch-line-show` / `switch-line-hide` |
| About | trigger group lead words `hqKBeMT4B` (od góry zdjęcia do: dół zdjęcia minus wysokość tekstu) → trigger lead word 1…19; trigger lead end `hE8iPE1wl` (wszystkie słowa czarne) | `lead-word-1…19`, `lead-word-end` |
| About | trigger group intro-line `VIImChjV9` → show `s_y0n2sHS` (0-30 px) / hide `RVD9GwAb5` (30 px - koniec) | `about-line-show` / `about-line-hide` |
| Robocza 4 | trigger photo-2 end `ae0SNuxhl` (100vh) | `znacznik-sekcji-4` |
| Robocza 4 | trigger photo-vertical end `eFfjcQDEM` (100vh), w trigger holder (section bottom) `Z59CACf92` | `zdjecie-pionowe-koniec` |
| Robocza 4 | trigger gallery start `voN8_Vboh` / scroll `kc0g2vWhg` (sekcja - 100vh) | `galeria-start` / `galeria-koniec` |
| Robocza 4 | trigger page-top `LkB2eNS7J` (dla kreski navi) | `gora-strony` |
| wszystkie poza szablonem | anchor contact (link Contact): Home `tFoOI9hw4`, Work `PjL7zTIxE`, About `cS0CZh2Kp`, `/work/:slug` `kPkqzIkCu`, robocza 4 `y_gQ_TwQZ` | `contact` (bez zmian) |
| strona pracy | trigger gallery slide `bS76MTkLI` / end `kGPzSZPU7` / length `KvSSCYqji` | `gallery-przesuw` / `gallery-koniec` / `gallery2-dlugosc` |
| strona pracy | trigger photo-2 end `r1XXUA7xj` / photo-vertical end `LjOkdrxbz` / page-top `DNn2wBhQ_` | |
| Work | trigger locations end `Z9WQGTWHJ` | `locations-koniec` |

Animacją sterują też prawdziwe sekcje i elementy (np. `hero`, `work`, `intro`, `photo-1`, `photo-2`, `photo-vertical`, `title`, `tile1…4`). Od 31.12 wszystkie nazwy po angielsku; usunięte i zmienione: `decisions.md` 2026-12-31. W mapie poniżej mogą zostać dawne nazwy, ID są aktualne.

## Kotwice i triggery scrolla, starsza tabela (głównie ED robocze; nie usuwać / nie zmieniać `elementId` bez potrzeby!)

| elementId | Węzeł | Rola |
|---|---|---|
| `hero` | `tkpbRnmVq` (dawniej `MbHe0i_sG`) | sekcja Hero (sticky, 100vh) |
| `work` | `RPSCNyuOK` | Scroll runway sekcji Projects |
| `intro-drift-start`, `intro-drift-range` | `T6L4lW1Dn`, `V5E8g6o5q` | dryf tekstu intro |
| `outro-text-start`, `subtext-switch-2`, `outro-text-range` | `ic_jEqNBV`, `inbImJfKA`, `g0NW1oRvX` | podmiana/wysuw subtextu |
| `projects-bar-hide` | `OuREZSX6m` | chowanie sticky paska |
| `depth-entry-range`, `depth-pin-range`, `depth-exit-range` | `c5UF32hjk`, `NTao4VVko`, `hQgWpsbXb` | wejście / przypięcie / wyjście zdjęć |
| `about` | `vJjOZlmbG` | sekcja About |
| `footer-revealed` | `mHZutgMyh` | marker odsłonięcia stopki |
| `page-top` | `QSnAf26g3` | marker na samej górze Main (absolute 1 × 1 px, top 0, pointer events none; od 2026-12-09) - cel „Back to top”. Hero (`hero`) jest sticky, więc nie nadaje się na cel przewijania do góry |

Efekty na Desktop: 14 × appearEffect, 14 × styleTransformEffect.

## Inne ustawienia

- Custom code (plugin API, site-wide, head): `html, body { overscroll-behavior: none; }`
- Metadane strony: tytuł „Ewa Dąbrowska · Land Art & Sculpture” + opis (2026-11-15). Favicon 6b-12 (2026-12-25), brak OG.
- Tokeny kolorów: Ink `dLrIqbBXT`, Paper `y2ty1fQ3X`, Line `Lgw6mIbcg`, Muted `NidFX33fI` (+ starszy `Black`).
- Plan Framera **bez branchy** — zmiany od razu w głównej wersji (zob. decisions.md).
- Publikacja: status „ready”, cel: production, brak URL produkcyjnego, staging wyłączony.

## ED Official: Solar Creature robocza 4 (`l1K1vu7_z`, 2026-12-24)

**⚠ USUNIĘTA 2026-12-30 (decisions.md).** Opis zostaje jako historia; obowiązuje „Work detail” `U0KYpEZeK`.

Adres `/sun-creature-robocza-4`, od 2026-12-28 wspólny szablon `eXZyJj6ik` „Navi-Footer” (wcześniej własny `gPOasLPSY`, teraz nieużywany).

```
main x6eNt3Oet
├─ Intro section AQnHdzQc2 (#intro, Fit: 407 / 401 / 341 px z paddingu wrappera; cel paralaksy zdjęcia 1)
│  └─ wrapper qWMig0Oqw (padding góra / dół 240 / 80, 216 / 72, 192 / 64; gap 0): okruszki · stack „tytuły (PL + EN)” AyqgTYSqP (Fill, gap 8; maski bez paddingu): maska + tytuł PL · maska + tytuł EN (H1)
├─ Photo 1 section keC9I_Bji → wrapper „kadr zdjęcia” (przycina) → zdjęcie E3NTm2lhV (paralaksa)
├─ Statement section z1TtDPScI (Fit, Min Height 76 / 60 / 56 vh, End, padding górny 120 / 96 / 72, dolny 5 / 5 / 4) → wrapper AQBBTY9DQ (Max Width 502 / 427 / 320, gap 69 / 60 / 48) → zdanie sHMbGknbc (linia po linii) · grafika pracy (rysunek liniowy) XbMTjqeDm (wys. 215 / 188 / 160)
├─ Photo 2 section RryXurhKK → wrapper „kadr zdjęcia” (przycina) → zdjęcie KtEwCtgEr (paralaksa)
├─ Details section r1aEWvhdK
│  ├─ wrapper: kolumna opisu qRa0o9ZDE (musi zostać, decisions 28.12) → opis pracy adZLA93va (sticky 100) · zdjęcie pionowe (ramka) eWAghR3bO → obraz (paralaksa) ZV7cdXhVS
│  ├─ trigger photo-2 end ae0SNuxhl (100vh, koniec paralaksy zdjęcia 2)
│  └─ trigger holder (section bottom) Z59CACf92 → trigger photo-vertical end eFfjcQDEM (100vh, koniec paralaksy zdjęcia pionowego)
├─ Tabs section xUq0l0Ony → wrapper → 4 × zakładka + linia
├─ Gallery section Wm397mmk2 (ramki zdjęć → obrazy z paralaksą, decisions 27.12; 350vh; Phone auto, zdjęcia jedno pod drugim, bez sticky i przesuwu)
│  ├─ ekran vEUzTciNw (sticky 100vh) → wrapper kPsfn4kyS → zdjęcia Pw23bivpv · pasek postępu oCkq4rjOr
│  └─ trigger gallery start voN8_Vboh, trigger gallery scroll kc0g2vWhg (= wysokość sekcji - 100vh)
├─ Project navigation section RoGdgo7Lo (Fit, padding góra / dół 160 / 80, 120 / 120, 80 / 96)
│  └─ wrapper FFhiuqHjS (nav; poziomy, gap 40; w środku dwa stacki 1fr: poprzednia praca k37misFZl = linia lewa + link, następna praca OTJ9j4Spj = linia prawa + link)
├─ trigger page-top LkB2eNS7J (góra strony, dla kreski navi)
└─ anchor contact y_gQ_TwQZ (link Contact)
```

- Szerokie zdjęcia (od 2026-12-27): wrappery `IxbJJnMId` / `VwVocFS5J` Desktop 16:9, Tablet 3:2, Phone 5:4; obrazy `E3NTm2lhV` / `KtEwCtgEr` Desktop 1,5, Tablet 1,4, Phone 1,18, ostrość 50 %. Paralaksa Y: Tablet ±17, Phone ±6.
- Galeria: przesuw zdjęć D = 2792 / 1710 px (Desktop / Tablet; na Phone bez przesuwu od 2026-12-24). Zmiana D = zmienić razem: przesuw `Pw23bivpv`, `right` wrappera (D - padding boczny ze znakiem minus), prawy padding paska postępu (D).
- Czarny odcinek `DpDqV0MEy`: `right` = D + jego przesuw (840 / 572), czyli 3632 / 2282.

## ED Official: strona Design „Buttony” (2026-12-31)

`MKTuKN2Vf`, ramka „Buttons” `nIye_EWX4`: same żywe instancje bez ramek (ciemna ramka tylko przy 3 jasnych przyciskach), 5 rzędów po maks. 5:
- Arrow Buttons `l2r5qafYs`: Drawn Arrow, Scroll Start, Scroll End, Outline, Plain
- External Links `OlZdq2c1g`: Title, Map Bubble
- Project Links `CA4rFhqXS`: Previous, Next, Back to Top
- Text Links `KkCaj7Z9B`: Nav Link × 2, pozycja menu, View Tab × 2
- Icon Buttons `yOCmEibgL`: Facebook, Instagram, Copy Email, menu plus i minus

Folder komponentów „Buttony” `RZE414gIS`. Szczegóły: decisions.md (2026-12-31).

## `/about` - oficjalne About (do 30.12 było to `/about-robocza`; nieopublikowane)

**30.12: ta strona jest oficjalnym About.** Stara strona `py5pHOe8e` usunięta (powrót: historia wersji Framera sprzed 30.12, 01:35). Starsze wpisy w dokumentach: „robocza About” = ta strona, „obecne About” (`py5pHOe8e`, breakpointy `wipvX4fZQ` / `PF3Ja7o5P` / `HQkBcs2hP`, kotwica `cS0CZh2Kp`) = usunięta.

Strona `udbQn9qUn`, szablon Navi-Footer `eXZyJj6ik`. Breakpointy: Desktop `LH5uL6AnE`, Tablet `D0sBPJ5bx`, Phone `ZJEvfrc_8`. Main `IKk4Em6J8`.

| Sekcja | Section | Wrapper | Ważne warstwy |
|---|---|---|---|
| Intro | `rfnYh_OGL` | `DDmSiT2Up` | jak na `/about` |
| Artist | `TmhBGgVWt` | `WWy9s1khW` | rząd `gIyXaiMER` |
| Materials | `GXOezIpH8` | `qIskABzWz` | rząd 1 `qIskABzWz`: zdjęcie `D1FLDcjKU` / `HgzxSUhIL`, tekst sticky `RrauSlQzk` / `DP4MrfdiC`; rząd 2 `p2ZoA4jVL`: Statement `XsMoQjgNR` (od 29.12 osobna sekcja `JixaDj5Ya`), śpiewacy `a2luhp19d` (jeden SVG `JcLc4l0oa`) |
| Media | `XsiNztoof` | `Bkr6o7sjy` | tekst `HVFnPLUhp`, zdjęcie `jG6nsee3D`; śpiewacy są w Statement |
| Biography | `qyoTWdcz_` | `bajpZtFLy` | portret `voa1lqFli`, tekst `f87HaNPbV` |
| Recognition | `uIxZap3sx` | `JIaeTRUsX` | `Q0YCtspmO` = lista `H3m5PKXNj` + wolne miejsce `a37zWiUcc` z Rain Dance `aI39HhP0x` (SVG `g4uNx46Q0`); kreska `UNtEZFZsG`, kropka `Kp2DUWdNh` |

Od 2.01.2027 w ED nowy roboczy obraz każdego zdjęcia siedzi w warstwie `image` w ramce `photo`: `JHXGhrYON` (Artist), `TNeSy90Qr` (Materials), `uzz_32oVc` (Media), `fxl4TTFxW` (Biography). W ED Official tak samo, ID: `tHDIXMsZd`, `E1zSXDdav`, `hm4hBYbLq`, `Vpl6wdbnC` (ta sama kolejność). Spacerów `aUHSydwBp`, `b2ZsfIz42` i triggera `mlgmMWRUL` już nie ma w żadnym z projektów.

Kotwica contact `ysBip4qVg` jest na końcu main (triggery intro `eht9duDrU` usunięte 30.12, nic ich nie używało).

**Od 30.12, 14:45 zdjęcia są wprost na ramkach (kolumna „Obraz” w tabeli niżej nieaktualna, warstwy usunięte).**

Paralaksa zdjęć (29.12): ramka z przycinaniem i elementId `photo-<nazwa>`, w środku obraz (fill i alt są na nim, nie na ramce) oraz „trigger holder” z wyzwalaczem 100vh. Efekt: Scroll Transform, viewport end, y: start / pełne wejście / wyjście. Insety to góra/dół w px.

| Zdjęcie | Ramka | Obraz | Wyzwalacz końca | Insety D / T / P | y D | y T | y P |
|---|---|---|---|---|---|---|---|
| Artist | `sVOemVdl1` | `WAdpcFniF` | `aznXbVRpN` | 0/-22, 0/-14, 0/-14 | -21/-12/-4 | -13/-8/-3 | -13/-8/-3 |
| Studio | `HgzxSUhIL` | `E5lbcwQlH` | `XucM1xfzo` | -22, -14, -7 | -21/-5/21 | -13/-7/13 | -6/-3/6 |
| Herd | `vzXZsQq96` | `xeHDj9TKL` | `T5znmjpp1` | -15, -10, ukryte | -14/-5/14 | -9/-5/9 | - |
| Portret | `voa1lqFli` | `t8WX41IOm` | `nbnHNnpzC` | -22, -14, -14 | -21/-2/21 | -13/-3/13 | -13/-2/13 |
| Rain Dance (wyłączona, wartości 0) | `jG6nsee3D` | `k0TAt8zc8` | `o2g2Lgpwq` | 0 | 0 | 0 | 0 |

NIEAKTUALNE od 29.12, 23:42 (patrz „Środkowanie sekcji”): Ruch zdjęcia Rain Dance (stan 29.12 wieczorem, ustawiony przez Piotra, do zastąpienia nowym ruchem po akceptacji próby): Scroll Speed 120 na slocie `jAZaYrdzh` „Rain Dance - miejsce w układzie” (Phone bez efektu), zdjęcie `jG6nsee3D` absolute, 100%, Top 600 Desktop / 226 Tablet / 0 Phone.

Przeliczanie przy Scroll Speed: Top = (prędkość - 100) / 100 × scroll strony w chwili, gdy zdjęcie ma stać na swoim miejscu. „Materials text + photo” `RrauSlQzk` musi mieć na Phone wysokość Fit (auto), przy 1fr zdjęcie zakrywa tekst Materials.

**Druga runda ruchu na `/about-robocza` (29.12, 21:02-21:16), AKTUALNE wartości (Desktop / Tablet / Phone). Tam, gdzie akapity niżej podają co innego, obowiązuje ten:**
- **Intro** `DDmSiT2Up`: y koniec -332 / -302 / -63 (było -176 / -158 / -63, stały odstęp). Odstęp kreska-zdjęcie rośnie teraz od ok. 42 do 80 px na komputerze i od 43 do 69 px na tablecie.
- **The Artist**: sticky top `vdb4HR0K3` 40 / 40 / brak (było 68 / 72); dolny padding kolumny `wLhthsokt` 82 / 67 / 0 (było 80 / 64); trigger słów `cK7eZQPAt` top/bottom -16/216, -20/260, -44/244 (było -44/244, -52/292); `SI7muCe8j` wysokość 236 / 280 / 264 (było 264 / 312). Dolny padding sekcji `TmhBGgVWt` 220 / 132 / 164 (było 160 / 96 / 120). Triggery są we wrapperach, więc paddingu sekcji nie trzeba w nich przeliczać.
- **Materials** `GXOezIpH8` ma dwa rzędy. Rząd 1 `qIskABzWz`: „Materials photo” `D1FLDcjKU` (padding dolny 0, było 40 / 28) ze zdjęciem `HgzxSUhIL` y 64 → -103 / 64 → -90 / 24 → -37 (było -139 / -120 / -46) i „Kolumna tekstu” `RrauSlQzk` (start, gap 0, padding dolny 49 / 36 / 0; było space-between, gap 188 / 120 / 0) z „Tekst (sticky)” `DP4MrfdiC` (top 40 / 40, telefon Relative). Rząd 2 `p2ZoA4jVL` „Statement wrapper” (nowy; gap 40 / 24, telefon pion 0; padding górny 240 / 205 / 180): Statement `XsMoQjgNR` (jego padding górny teraz 0), ukryty `lPtX8rpHc`, dzik `vzXZsQq96` (szerokość 23,4% / 22,7%, było 73,3% / 60,1% kolumny; telefon ukryty; y 42 → -48 / 40 → -43, było 32 → -69 / 32 → -60) i trigger `sMqtbCHMC` „trigger parallax Statement” (Top i Bottom -800). Dolny padding sekcji na tablecie 208 (było 160).
- **Taniec deszczu, AKTUALNE położenie (30.12, 01:45):** desktop: na środku wolnego miejsca między końcem listy a prawą krawędzią kolumny (`Q0YCtspmO` poziomo, `a37zWiUcc` 1fr × 1fr, `aI39HhP0x` środek 50 % / 50 %). Tablet i telefon: pod listą, na środku kolumny, odstęp 80 (`Q0YCtspmO` pionowo; `a37zWiUcc` wysokość 245 / 161; sekcja na tablecie ma padding góra/dół 80).
- **Kłos w intro About (30.12):** instancja `VZAaMlhoJ` komponentu „Kłos (wdech z wiatrem)” `uoEHFJeND` (Start `T2_a6ugDr` -> Ruch `GjzLoA_Br` po 2,4 s) w ramce „ear and birches” `V37Vj0n76` (razem z brzozami, na środku stacka `qN7UJLmn6`). Kopia na „grafiki”: `vGuAmL1gz` w `leVfRECqZ` (stara `gnQDWFOka` ukryta).
- **Śpiewacy (30.12):** postacie i usta to jeden SVG `JcLc4l0oa` w `a2luhp19d`; dawny układ z osobnymi ustami `F6cQGiOJt` usunięty. Kopia na „grafiki” `tcFKp_vaZ`.
- **Taniec deszczu w Recognition (30.12, 02:00), wcześniejszy wpis:** ramka `aI39HhP0x` „Rain Dance (rysunek, taniec)” w `JIaeTRUsX`, w środku SVGNode `g4uNx46Q0` z animacją zapisaną w SVG (SMIL, bez kodu). Desktop 241×305, right 111, bottom -9; tablet 194×245, right -9, bottom -7; telefon 127×161, right -14, top -128. Generator: `tools/ruch-home/taniec.mjs` (`node taniec.mjs <px na jednostkę> <linia px> > plik.svg`; skale 2.68/1.5, 2.15/1.4, 1.41/1.4). Kopia na „grafiki”: `qk6KEEFnq`. Planetnik `O6CS9WxgA` ukryty na 3 breakpointach.
- **Recognition, kolejność (30.12, 02:00):** w `f71cxANV4` najpierw Award `WgJG2mBrc`, potem ENTRY `Lt0gYiJ7D`; kolumna roku `NLsPgfDBu` (1fr, end): kropka `Kp2DUWdNh` top 11/12/9, kreska `UNtEZFZsG` top 17/18/15 i bottom 37/34/30 (rozciąga się z wierszem), rok `oxHDsXZAD`. Appear: kropka i Award 0 s, kreska, 2018 i ENTRY 0,15 s, dalej 0,3/0,45/0,6. Poprzednio: kropka top 64/62/52, kreska top 37/35/31, wys. 28/27/21, maska `CZxRKNUrSPRSku78qdSsdg0lx0.svg` (nowa: `R3bRQdiYb3ex49ChNx9aD87v9W8.svg`).
- **Biography, max szerokość tekstu (30.12, 02:00):** nowa ramka `Q8Obp4PzD` „Biography treść” (1fr, max 840, gap 24) w `f87HaNPbV`, w niej nagłówek `TPOuDmwZw` i tekst `KCz99QuOT` (max 840 -> 680, ok. 85-88 znaków w wierszu; telefon bez limitu).
- **Paddingi zaokrąglone do wielokrotności 4 (30.12):** About `TmhBGgVWt` i Work `Ka5q2LxFK` na telefonie 57 -> 56. Pozostałe nowe wartości: `decisions.md`; przy różnicy ze starszym wpisem w tym pliku obowiązuje tamta tabela.
- **Odstęp kreska intro -> druga sekcja (30.12, 02:00):** padding-top: About `TmhBGgVWt` 0/0/47 -> 20/20/57; Work `Ka5q2LxFK` „work list” (Grid i List) 0/0/47/47 -> 20/20/57/57 (Desktop/Tablet/Mobile small/Mobile large). Widoczny odstęp na desktopie i tablecie ok. 40 -> 60 px.
- **Biography, odstęp jak w Materials (30.12, 01:05):** max szerokość `TPOuDmwZw` i `KCz99QuOT` 840 px (było 640; telefon bez
  limitu). 840 = max szerokość zdjęcia w Materials, więc odstęp obraz-tekst jest ten sam na każdej szerokości: 120 px do okna
  ok. 1560, 160 przy 1600, 240 od 1680 (1920 wyliczone, bo podgląd kończy się na 1687; tam zmierzone 231 i 232). Tablet 40.
  Zmieniając max w jednej sekcji (840 / 520 w Materials, 520 / 840 w Biography), trzeba poprawić drugą.
- **Recognition od najstarszego i większy tekst (30.12, 01:10):** kolejność w `H3m5PKXNj`: 2018 `HDa59U9W_`, 2020 `A9wQKNyp8`,
  2024 `DDBOlwDf5`, 2025 `FNt8hFkhM` (było odwrotnie). Lata i nazwy: Serif S `Q3bQosXBo` (tag p) na Desktop i Phone, było
  Serif XS `dF0AvVlI9`; Tablet zostaje Serif XS, żeby najdłuższy wiersz mieścił się w jednej linii obok Planetnika.
  Odstępy listy i `f71cxANV4`: 24 / 20 / 19 (było 20 / 20 / 16), szerokość listy Desktop 64% (było 57,44%).
  Kreska `UNtEZFZsG` left/top 17/37, 14/35, 14/31 (było 16/39, 14/35, 12/32); kropka `Kp2DUWdNh` 15/64, 12/62, 12/52
  (było 14/66, 12/62, 10/53). Opóźnienia Appear: 2018 + ENTRY 0, druga nagroda + kreska + kropka 0,15, 2020 0,3, 2024 0,45,
  2025 0,6 s (było: 2025 0, 2024 0,15, 2020 0,3, 2018 0,45, druga nagroda 0,6). Sprawdzone w podglądzie: 1200, 1600, 810, 390.
- **Biography, tekst do prawej krawędzi (30.12, 01:00):** `f87HaNPbV` padding-right 0 (było 32), bez max szerokości
  (było 556), wyrównanie warstw do prawej (`end`; telefon `start`); max 640 px mają teraz same teksty `TPOuDmwZw`
  i `KCz99QuOT` (telefon bez limitu). `bajpZtFLy` dystrybucja `start` jak wcześniej (`space-between` psuło 1200: portret
  rósł do 520 i tekst się z nim stykał). Portret `voa1lqFli` bez zmian (17.6fr, max 520/460). Twarde spacje w „Prof. A. J. Pastwa”.
  Odstęp portret-tekst: 1200 ok. 119 px, 1603 ok. 350 px. Sprawdzone w podglądzie: 1200, 1440, 1603, 810, 390.
- **Intro, pasek gradientu (30.12, 00:50-01:00, próba):** w `DDmSiT2Up` na końcu listy warstw „pasek gradientu (chowa tylko grafiki)” `tUPDRXbMx` (absolute, góra 0, wysokość od 2027-01-01 104vh / 100vh / 102vh = intro + 20vh; intro na Work `S26bLNKJM` i About do kreski: 84 / 80 / 82vh, pointer events none), w nim „gradient (sticky)” `Gn7tYIMXb` (sticky top 0, 100% x 20vh, biel 100% -> 0%; tło tej strony to Paper = biały, nie 240 jak w Locations). Bez z-index: leży nad grafikami `ILvxsWMIU` i kreską, a pod `IEzvABuTe` (podpis i nagłówek, z 1); sekcja The Artist jest później w kolejności, więc rysuje się nad paskiem. Nie dawać mu z-index ani Overflow Hidden na intro. Cofnięcie: usunąć `tUPDRXbMx`.
- **Biography odwrócona (30.12, 00:45-00:55), NAJNOWSZE dla Biography:** Desktop / Tablet, Phone bez zmian (0).
  - Portret `voa1lqFli` -109 -> 109 / -103 -> 103 (0,90x; było 87 -> -87 / 82 -> -82), tekst `f87HaNPbV` 87 -> -87 / 82 -> -82 (1,08x; było -109 -> 109 / -103 -> 103).
  - Padding `qyoTWdcz_` góra / dół 160 / 120 Desktop, 200 / 104 Tablet (było 80 / 80 i 80 / 56), bo wolniejszy portret wjeżdża wcześniej i zjeżdża później. Ramka 10vh / 5vh nad Biography bez zmian.
  - Odstępy wyliczone, okna 1440x900 / 1920x1080 / 2560x1440: Media-Biography 344 / 424 / 683, Biography-Recognition 351 / 437 / 679. Zmierzone w podglądzie 1603x779: ok. 298 i 322; 1200x779: ok. 356 i 320; tablet 810x779: ok. 365 i 318.
- **Odstępy, intro, sticky 120, Media (30.12, 00:36-00:50), Biography ZASTĄPIONA wyżej, reszta aktualna, zastępuje wartości niżej:** Desktop / Tablet, Phone bez zmian, chyba że podano.
  - **Odstęp rosnący z wysokością okna:** nowe puste ramki w sekcjach: `aUHSydwBp` „odstęp pod The Artist (rośnie z wysokością ekranu)” na końcu `TmhBGgVWt` i `b2ZsfIz42` „odstęp nad Biography (...)” na początku `qyoTWdcz_`, wysokość 10vh / 5vh, na Phone ukryte. Padding The Artist 120 / 132 / 164 (Piotra) bez zmian.
  - **Media, odwrócone:** zdjęcie `jG6nsee3D` 81 -> -81 / 76 -> -76 (1,08x; było -101 -> 101 / -95 -> 95), tekst `HVFnPLUhp` -101 -> 101 / -95 -> 95 (0,90x; było 81 -> -81 / 76 -> -76). Padding górny Biography `qyoTWdcz_` 80 / 80 (było 144 / 136).
  - **Telefon (30.12, 21:20), NAJNOWSZE:** wszystkie Scroll Transform na Phone `ZJEvfrc_8` mają y 0 -> 0 (Piotr: bez różnych prędkości scrolla). Wartości telefonu podane niżej i wyżej są nieaktualne; desktop i tablet bez zmian.
  - **Intro:** Scroll Transform zdjęty z `DDmSiT2Up` (było 0 -> -332 / -302 / -63, na desktopie w praktyce ok. 1,15x). Teraz mają go tylko grafiki `ILvxsWMIU` i kreska `gLHIqee8O`: 0 -> -176 / -158 / -63, ten sam cel `fWjlf7qBE` i te same wartości co zdjęcie `sVOemVdl1`, więc odstęp kreska-zdjęcie jest stały (ok. 42 px). Zmierzone przy 1200x779: grafiki ok. 1,075x, tekst 1,00x. Zmieniasz tempo `sVOemVdl1` = zmień oba. Appear na `ILvxsWMIU` działa jak dotąd. Tablet 810x779: jeden pień brzozy dotyka nagłówka już na starcie (tak było wcześniej), przy scrollu wchodzi ok. 16 px głębiej.
  - **The Artist, sticky top `vdb4HR0K3` 120 / 120** (było 80). Od 02.01.2027 tablet **sticky 146** + Scroll Transform na `lead words` `GdtsBTEi_` (0 → -50, cel `trigger text artist` `mlgmMWRUL`, tylko tablet), `cK7eZQPAt` -126 / 311, `SI7muCe8j` 331 (decisions.md, 2027-01-02); dalej wartości z 29.12. `wLhthsokt` padding dolny 74 / 61 (77 / 64), `cK7eZQPAt` top -96 / -100 (-56 / -60), bottom 327 / 335 (290 / 298), `SI7muCe8j` wysokość 347 / 355 (310 / 318). Wszystkie słowa ciemne przed ruszeniem tekstu.
  - **Widoczne odstępy, wyliczone (px), przed -> po, okna 1440x900 / 1920x1080 / 2560x1440:** The Artist-Materials 248 -> 336 / 310 -> 416 / 457 -> 598; Materials-Statement 367 / 502 / 803 bez zmian; Statement-Media 401 -> 481 / 538 -> 631 / 839 -> 957; Media-Biography 252 -> 354 / 334 -> 441 / 635 -> 790; Biography-Recognition 403 / 519 -> 496 / 864 -> 823. Zmierzone w podglądzie 1603x779: 323, -, 379, 303.
- **Prędkości sekcji na przemian (30.12, 00:25-00:40), Media i padding Biography ZASTĄPIONE wyżej:** Desktop / Tablet, Phone bez zmian (0). Szybciej = 1,08x (y a -> -a), wolniej = 0,90x (y -a -> a); przy y 0 środki tekstu i zdjęcia są równo na środku ekranu.
  - Materials: zdjęcie `HgzxSUhIL` -104 -> 104 / -96 -> 96 (było 83 -> -83 / 77 -> -77), tekst `DP4MrfdiC` 83 -> -83 / 77 -> -77 (było -104 -> 104 / -96 -> 96).
  - Media: zdjęcie `jG6nsee3D` -101 -> 101 / -95 -> 95 (było 81 -> -81 / 76 -> -76), tekst `HVFnPLUhp` 81 -> -81 / 76 -> -76 (było -101 -> 101 / -95 -> 95).
  - Biography: portret `voa1lqFli` 87 -> -87 / 82 -> -82, tekst `f87HaNPbV` -109 -> 109 / -103 -> 103 (powrót sprzed próby niżej).
  - Statement `JixaDj5Ya` min-height 100vh / 90vh (było 85vh / 70vh). Biography `qyoTWdcz_` padding góra / dół 144 / 80 i 136 / 56 (przed próbą 80 / 80 i 56 / 56). Powód: wolniejsze zdjęcia Materials i Media zjeżdżają później.
  - Odstęp zdjęcie Media -> portret w podglądzie (wysokość 779): 1200 ok. 253 px, 1440 ok. 219, 1687 ok. 222, tablet 810 ok. 260. Wyliczone: 1728x950 ok. 263, 1920x970 ok. 271.
  - Wyjątek (wyliczony): tablet poziomo 1024x779, przy Statement na środku widać jeszcze do 44 px zdjęcia Materials i do 20 px Rain Dance.
- **Biography, próba odwróconych prędkości (30.12, 00:20-00:30), ZASTĄPIONA wpisem wyżej:** Desktop / Tablet, Phone bez zmian (0).
  - Portret `voa1lqFli` 0,90x: y -109 -> 109 / -103 -> 103 (było 87 -> -87 / 82 -> -82, 1,08x). Tekst `f87HaNPbV` 1,08x: y 87 -> -87 / 82 -> -82 (było -109 -> 109 / -103 -> 103, 0,90x). Środki spotykają się na środku ekranu.
  - Padding góra / dół sekcji `qyoTWdcz_`: 168 / 96 Desktop, 240 / 72 Tablet (było 80 / 80 i 56 / 56). Powód: wolniejszy portret wjeżdża wcześniej i zjeżdża później, więc bez tego byłoby go widać, gdy Media lub Recognition są na środku.
  - Powrót: przywrócić obie pary y i oba paddingi.
- **The Artist w Serif L, sticky 80, śpiewacy w ruchu i w kolumnie zdjęcia (30.12, 00:15-00:35):** kolejno Desktop / Tablet / Phone.
  - **Słowa leadu:** komponent `GaHOswr6g` ma dwa nowe warianty na Serif L: „Jasne L” `srLa4JAv6` i „Czarne L” `n3uhaeVO1`. Używa ich tylko robocza; obecna /about dalej ma „Jasne” / „Czarne” (Serif M). Nowe słowo na roboczej: wariant `srLa4JAv6`, w Scroll Variant `n3uhaeVO1`. Zwykły „lead” `BeQc1mzZ9` (widoczny na Phone) też Serif L, tag p.
  - Max Width tekstu 694 / 540 / 675 (było 540 / 440 / 540), odstęp słów `GdtsBTEi_` 8 / 7 px (było 6). Przy 1200 i 810 szerokość i tak ogranicza kolumna (548 / 369 px).
  - Sticky top `vdb4HR0K3` 80 / 80 / relative (było 40 / 40). Padding dolny kolumny `wLhthsokt` 77 / 64 / 0 (było 82 / 67). Znaczniki słów `cK7eZQPAt` top -56 / -60, bottom 290 / 298 (było -16 / -20 i 216 / 260), koniec `SI7muCe8j` wysokość 310 / 318 (było 236 / 280). Wzór: tekst rusza, gdy dół rzędu jest (padding kolumny + wysokość ramki tekstu + sticky top) od góry okna; koniec ciemnienia ma być kilka px wcześniej.
  - Dolny padding The Artist Piotr sam zmienił na 120 / 132 / 164, nie cofać.
  - **Śpiewacy:** w `UfzJxGwv7` nowa ramka `a2luhp19d` „Singers from Cered (ruch jak na Home)”, w niej `F6cQGiOJt` (układ ramki z Home) > SVG postaci `JcLc4l0oa` i trzy ramki ust `DscPiqVaY`, `u81Q6xWXf`, `yHFqtJYQO`. Ruch przy scrollu zostaje na `UfzJxGwv7`. Stary nieruchomy rysunek `Q3UAXaJqH` ukryty jako zapas.
  - **Pozycja śpiewaków:** kolumna jak zdjęcie Rain Dance w Media, rysunek wyśrodkowany: `UfzJxGwv7` 9fr max 840 / 42fr max 600 / 100% do prawej, wrapper `p2ZoA4jVL` gap 120 / 89 / 80, tekst `XsMoQjgNR` 5fr / 23fr / 1fr. Zdanie `AlfZE11Gg` ma stałą szerokość 501 / 340 / 1fr i na desktopie celowo wystaje z kolumny. Poprzednio: `UfzJxGwv7` Fit, do prawej, gap 40 / 24, tekst 1fr.
  - **Usta (Home `JtAjf1_vO`, `cwv_j9ZBj`, `f_NbwbtQ8` i About):** zamiast Loop z Rotate X ruch jest w SVG (`<animate>` na `ry` elipsy), więc linia ma stałą grubość. Usta 15% mniejsze (rx 1,445, ry 1,955 -> 0,669). Kreska Home 0,704 / 0,704 / 0,806, About 0,356 / 0,492 / 0,555. Generator: `tools/ruch-home/usta.mjs`, tam też poprzednia wersja.
  - **Szerokość treści:** cała strona trzyma 1600 px. Zapis bywa różny: 1600 na wrapperze (robocza About, strona pracy, Locations) albo 1680 razem z paddingiem 40 (Home, Work, obecna About, stopka). Na roboczej nic nie trzeba było zmieniać.
- **Większe odstępy na dużych ekranach i niżsi śpiewacy (30.12, 00:02-00:15), uzupełnia punkt niżej:** kolejno Desktop / Tablet / Phone.
  - Max Width zdjęć (wcześniej brak): kolumna zdjęcia Materials `D1FLDcjKU` i Rain Dance `jAZaYrdzh` 840 / 600 / brak, portret `voa1lqFli` 520 / 460 / brak. Teksty: Materials `DP4MrfdiC` i Media `JFeYLx4xP` 520 / 520 / brak, Biography `f87HaNPbV` 556 / 556 / brak. Max Width nie przyjmuje vh.
  - Padding góra/dół sekcji Materials, Statement, Media, Biography: 80 / 56 / bez zmian (wcześniej 0 na Desktop i Tablet). Recognition bez zmian.
  - Śpiewacy `UfzJxGwv7`: tor niżej o 40 / 27 / 0 px, czyli y 113 -> -33 / 97 -> -43 / 0 (wcześniej 73 -> -73 / 70 -> -70). Tempo 1,08x bez zmian. Równo z tekstem są w górnej części ekranu, na środku ekranu są niżej o 40 px (celowo).
  - Najmniejsza przerwa zdjęcie-zdjęcie to zawsze Rain Dance -> portret. Preview, wysokość 779: ok. 260 px przy 1200, ok. 219 przy 1440 i przy 1687. Policzone: 1728x950 ok. 268, 1920x970 ok. 285.
- **Pięć sekcji z własnym momentem na ekranie (29.12, 23:55-00:10), zastępuje odstępy, paddingi i sticky niżej:** Materials `GXOezIpH8`, **Statement `JixaDj5Ya` (nowa, osobna sekcja w Main, w środku wrapper `p2ZoA4jVL`)**, Media `XsiNztoof`, Biography `qyoTWdcz_`, Recognition `uIxZap3sx`: wysokość Fit + **Min Height 85vh Desktop / 70vh Tablet** (Recognition 100vh, żeby stopka nie wchodziła), rozkład Center, padding góra/dół 0. Dlaczego 85, a nie 100: zdjęcia jadą 1,08×, więc sąsiad i tak jest poza ekranem, gdy sekcja jest na środku, a przerwy są krótsze. Telefon: bez min. wysokości, odstępy 180 (Statement 180 / 180, Media dół 180, Biography dół 46, Recognition 135 / 195).
  - Statement: y tekst `XsMoQjgNR` -92 → 92 / -88 → 88, śpiewacy `UfzJxGwv7` 73 → -73 / 70 → -70 (wrapper bez paddingu, trigger liczony od wrappera, więc vh nie zmienia ruchu).
  - Biography: sticky zdjęty, wrapper `bajpZtFLy` Align Center, trigger `q2Qy7YBSi`; portret `voa1lqFli` „Parallax - portret Ewy” 87 → -87 / 82 → -82, tekst `f87HaNPbV` „Parallax - tekst Biography” -109 → 109 / -103 → 103, telefon 0. Obraz `t8WX41IOm` nie rusza się już w ramce (top/bottom 0).
  - **Powrót (Desktop / Tablet / Phone):** padding dolny Materials 240 / 208 / 120, górny Statement wrapper `p2ZoA4jVL` 240 / 205 / 180, Media dół 280 / 176 / 120 i tekst Media góra na telefonie 120, Biography dół 200 / 136 / 46, Recognition dół 140 / 96 / 195; Statement y -116 → 92 / -108 → 88, śpiewacy 93 → -73 / 87 → -70. Biography: tekst sticky top 84 (D/T), wrapper Align Start; `t8WX41IOm` top/bottom -22 / -14 / -14, viewport end, y -21, -2 (cel `voa1lqFli`), 21 (cel `nbnHNnpzC`) / -13, -3, 13 / -13, -2, 13.
  - Suma pięciu sekcji na desktopie (szac.): przy oknie 779 px ok. 3130 → 3430 px, przy 1100 px ok. 3130 → 4840 px. Pod The Artist zostaje 320 px, razem z nową wysokością Materials ok. 410 px pustego przy 779 px (propozycja: 230).
- **Mniejszy portret w Biography, tylko desktop (Piotr 29.12, 22:48 UTC):** `voa1lqFli` 23fr → 17.6fr, czyli przy 1200 px 548 × 685 → 466 × 582 (-15 %), proporcje 0.8 i lewa krawędź bez zmian; tekst `f87HaNPbV` 19fr, padding prawy 0 → 32 px (żeby „Prof.” nie zostawało na końcu wersu). Tablet 23fr / 22fr i telefon bez zmian. Powrót: 23fr i padding 0.
- **Środkowanie sekcji (29.12, 23:42), NAJNOWSZE, zastępuje wszystkie wartości Materials / Statement / Media niżej:** środek tekstu = środek obrazu obok, gdy ten środek jest na środku ekranu. W układzie środki są równe na stałe (bez paddingów): `RrauSlQzk` rozkład Center, padding 0; `p2ZoA4jVL` i `Bkr6o7sjy` Align Center; `XsMoQjgNR`, `UfzJxGwv7`, `HVFnPLUhp` padding górny 0. Telefon: jak było (start, 48 / 120). Scroll Transform, viewport middle, obrazy 1,08×, teksty 0,90×, y Desktop / Tablet (telefon 0, zdjęcie Materials 24 → -37):
  - Materials (cel `x_5cU2oA4`): zdjęcie `HgzxSUhIL` 83 → -83 / 77 → -77; tekst `DP4MrfdiC` -104 → 104 / -96 → 96.
  - Statement (cel `sMqtbCHMC`): tekst `XsMoQjgNR` -116 → 92 / -108 → 88; śpiewacy `UfzJxGwv7` 93 → -73 / 87 → -70.
  - Media (nowy trigger `QesFbl6rB` „trigger parallax Media”, w `Bkr6o7sjy`, Top/Bottom -800): zdjęcie `jG6nsee3D` „Parallax - zdjęcie Rain Dance” 81 → -81 / 76 → -76, Top 0; tekst `HVFnPLUhp` „Parallax - tekst Media” -101 → 101 / -95 → 95.
  - Liczenie: start = s × (c + 800), koniec = -s × (h + 800 - c); h = wysokość wrappera, c = środek treści w wrapperze, s = 0,08 obraz / -0,10 tekst. Zmiana wysokości zdjęcia lub paddingu 240 / 205 nad Statement = policzyć od nowa.
  - **Powrót starego Media:** Scroll Speed 120 na `jAZaYrdzh` (D/T), Top zdjęcia 600 / 226, padding tekstu 120, Align Start.
- **Śpiewacy zamiast dzika (Piotr 29.12, 22:38):** `UfzJxGwv7` „Parallax - rysunek śpiewacy (Singers)” przeniesiony z Media do `p2ZoA4jVL`, widoczny wszędzie; rysunek `Q3UAXaJqH` 340×234 / 230×158 / 204×140 (maski `Xa5buYg4PiA1PFaRmb0r7TTUHpA.svg` / `Eh0TeYm2qocovjwanQ392Fuj4.svg` / `B9VSLn5T2aptA6iXxqXdouVIvI.svg`, kreska 1,5 / 1,4 / 1,4 px). Dzik `vzXZsQq96` ukryty, nie usuwać. Telefoniczny rysunek w Media `b5STRFxDZ` ukryty, dolny padding Media na telefonie 120 (było 59).
- **Recognition, wiersze po kolei (Piotr 29.12, 22:40):** Appear skopiowany z wierszy Media / Themes / Materials na `/about` (`BTFDkXL16`): In View, próg 0,4, raz, opacity 0 i y 32, 1,1 s, ease 0.16, 1, 0.3, 1. Opóźnienia: `FNt8hFkhM` 0, `DDBOlwDf5` 0,15, `A9wQKNyp8` 0,3, „2018” `oxHDsXZAD` + ENTRY `Lt0gYiJ7D` 0,45, druga nagroda `WgJG2mBrc` + kreska `UNtEZFZsG` + kropka `Kp2DUWdNh` 0,6 s.
- **Ręczne zmiany na desktopie zastane 29.12 ok. 23:40 (padding 320 aktualny, nie nadpisywać; oba paddingi 80 zastąpione środkowaniem, patrz wyżej):** dolny padding The Artist `TmhBGgVWt` 320 (było 220), górny padding 80 (było 0) w `RrauSlQzk` (tekst Materials) i `XsMoQjgNR` (Statement). Tablet i telefon mają dalej 132 / 164 i 0. Teksty stoją przez to na desktopie 80 px niżej niż góra zdjęcia, gdy mijają środek ekranu. Zapytać Piotra, czy przenieść na tablet.
- **Nazwy warstw uporządkowane (Piotr 29.12, „ok”):** zdjęcia, które nie ruszają się już w ramce, to „obraz”: `E5lbcwQlH` (pracownia), `xeHDj9TKL` (dzik), `k0TAt8zc8` (Rain Dance) oraz „obraz - Zdjęcie Ewy” `WAdpcFniF`. Ramki: „Parallax - zdjęcie pracownia” `HgzxSUhIL` (bez „tymczasowe”; zdjęcie dalej jest po Gemini i czeka na oryginał od Ewy) i „Parallax - zdjęcie dzik (Herd)” `vzXZsQq96`. Z `k0TAt8zc8` zdjęty pusty Scroll Transform (same zera na trzech breakpointach). „obraz (paralaksa)” `t8WX41IOm` w Biography zostaje, bo portret dalej rusza się w ramce.
- **Różnica prędkości zamiast sticky (29.12, 21:26-21:28), NAJNOWSZE, zastępuje wartości wyżej i niżej:** sticky tylko w The Artist. Materials `DP4MrfdiC` „Parallax - tekst Materials”: Relative, Scroll Transform 0,90×, cel `x_5cU2oA4`, y -80 → 129 / -80 → 113 / 0. Statement `XsMoQjgNR` „Parallax - Statement”: wysokość Fit, 0,90×, cel `sMqtbCHMC`, y -105 → 120 / -100 → 107 / 0; tekst `AlfZE11Gg` Relative. Padding dolny `RrauSlQzk` i `XsMoQjgNR` 0. Zdjęcia bez zmian (1,08×). Wzór ten sam co dla zdjęć, s = -0,10; układ z makiety wypada, gdy góra tekstu jest na środku ekranu. Dla 0,94× było -48 → 77 / -48 → 68 i -63 → 72 / -60 → 64.
- **Wersja ze sticky (odrzucona przez Piotra 29.12, zostaje jako zapis; dzik 1,08× z niej obowiązuje dalej):** „Tekst (sticky)” `DP4MrfdiC` top 380 / 380 (było 40 / 40), padding dolny `RrauSlQzk` 24 / 11 / 0 (było 49 / 36 / 0). Statement: kolumna `XsMoQjgNR` „Statement (kolumna)” wysokość 1fr, padding dolny 17 / 10 / 0 (było Fit i 0), tekst `AlfZE11Gg` Sticky top 380 / 380, telefon Relative. Dzik `vzXZsQq96` 1,08×: y 84 → -96 / 80 → -86 / 0 (było 42 → -48 / 40 → -43). Sticky przyjmuje tylko px; 380 to połowa okna ok. 760 px. Postój w px scrolla: Materials ok. 285 / 125, Statement ok. 210 / 160 (wyliczone). Padding kolumny = o ile zdjęcie wyprzedza układ, gdy tekst rusza; po zmianie top, wysokości tekstu lub zdjęcia przeliczyć: p = 0,08 × (połowa okna - top - wysokość tekstu + wysokość zdjęcia) / 1,08 (dla rzędu 2 z poprawką na punkt odniesienia dzika).
- **Cofnięcie układu Materials:** `XsMoQjgNR` i `lPtX8rpHc` z powrotem do `D1FLDcjKU` (pozycje 1 i 2), `vzXZsQq96` do `RrauSlQzk` (pozycja 1), wartości z „było”, usunąć `p2ZoA4jVL`.
- **Opisy:** Materials `U1JQNmXSh` i Media `JFeYLx4xP` mają styl Serif XS `dF0AvVlI9`, jak Biography (było Sans Buttons `hlV5_YYPM`). Rysunek Singers `UfzJxGwv7` na tablecie: bottom -37 (było -1), bo tekst Media ma linijkę więcej.
- Preview potrafi pokazać poprzednią wersję: otworzyć adres podglądu od nowa i przeładować.

**Nowy ruch, próba w Materials (29.12, wartości poprawione wieczorem po uwadze Piotra):** jeden trigger `x_5cU2oA4` „trigger parallax Materials” w wrapperze `qIskABzWz` (absolute, 1 px, Top -800, Bottom -800, `trigger-parallax-materials`). Scroll Transform → Section in View, viewport **middle**, dwa kroki: y start → y koniec (cel: trigger), Transition spring 0,2 s, bounce 0. Układ z makiety (y = 0) wypada dla wszystkich elementów w jednym momencie: gdy **górna krawędź napisu „Materials” jest na środku ekranu**, przy każdej wysokości okna. Wzór: s = prędkość - 1, h = wysokość wrappera (936 / 705 / 733), c = punkt wrappera, który ma być wtedy na środku ekranu (teraz 0 = góra wrappera); start = s × (c + 800), koniec = -s × (h + 800 - c). „Parallax - zdjęcie pracownia” `HgzxSUhIL`: 1,08×, 64 → -139 Desktop, 64 → -120 Tablet; 1,03×, 24 → -46 Phone (wolniej, bo między tekstem a zdjęciem jest tylko ok. 33 px). „Parallax - zdjęcie Herd” `vzXZsQq96`: 1,04×, 32 → -69 Desktop, 32 → -60 Tablet, 0 Phone (ukryte). Pozycja wyjściowa dzika jest o 40 / 28 px niżej niż na makiecie: robi to dolny padding lewej kolumny `D1FLDcjKU` „Materials photo + statement” (40 Desktop, 28 Tablet, 0 Phone), który wydłuża sekcję, a dzik stoi przy dole prawej kolumny. Po zmianie wysokości treści w Materials przeliczyć. Herd znów jest zwykłym dzieckiem kolumny (73,3% / 60,1%), slot `dRg5eP5i6` i wyzwalacze `XucM1xfzo`, `T5znmjpp1` usunięte.

**Nowy ruch, próba w The Artist (29.12, wieczór):** zdjęcie `sVOemVdl1` ma Scroll Transform → Section in View, viewport **start**, spring 0,2 s, bounce 0, cel: trigger `fWjlf7qBE` „trigger parallax Artist” we wrapperze `WWy9s1khW` (absolute, 1 × 3600 px, Bottom -800, `trigger-parallax-artist`). Trigger zaczyna się nad początkiem strony, a Framer liczy wtedy postęp od scrolla 0, więc pierwszy krok = stan po otwarciu strony. Wartości y: 0 → -176 Desktop, 0 → -158 Tablet (ok. 1,08× przy oknie 779 px), 12 → -51 Phone (1,03×). Sticky: nowa ramka `wLhthsokt` „Kolumna tekstu” (wysokość 1fr, dolny padding 80 / 64 / 0) trzyma „Tekst (sticky)” `vdb4HR0K3` (top 68 / 72); padding sprawia, że tekst rusza wcześniej, akurat gdy szybsze zdjęcie zrówna się z nim dołem. Dolny padding sekcji `TmhBGgVWt`: 160 / 96 (Phone 120 bez zmian). Appear z opóźnieniem 1,1 s zostaje na rzędzie `gIyXaiMER`, ruch jest na ramce zdjęcia, więc się nie kłócą. Sticky ustawione bezpośrednio na warstwie „lead” nie działa (widoczny lead to `GdtsBTEi_`, słowa).

**Intro na `/about-robocza` w tempie zdjęcia (29.12, 20:51):** jeden Scroll Transform na `DDmSiT2Up` „Intro wrapper” (nagłówek, grafiki, kreska `fTFaFzdAK`): Section in View, viewport start, spring 0,2 s, bounce 0, cel `fWjlf7qBE` (ten sam trigger co zdjęcie). y: 0 → -176 Desktop, 0 → -158 Tablet, 0 → -63 Phone. Zmieniasz tempo zdjęcia `sVOemVdl1` = zmień też intro, bo inaczej odstęp zdjęcia od kreski przestanie być stały. Appear 1,1 s zostaje na `ILvxsWMIU`. Do cofnięcia: wcześniej osobny efekt onScroll (viewport start, bez transition, y 0 → -160 przez całą stronę, trzy breakpointy) na `emtnUZrVK` „1 - Image Left”, `qN7UJLmn6` „3 - Image Right” i `gLHIqee8O` „bar-line”.

**Powrót do poprzedniej wersji The Artist:** usunąć efekt z `sVOemVdl1`; `vdb4HR0K3` z powrotem wprost w rzędzie `gIyXaiMER`; padding sekcji 240 / 160; obraz `WAdpcFniF`: bottom -22 / -14 / -14, Scroll Transform Section in View, viewport end, bez Transition, y -21 → -12 (cel `sVOemVdl1`) → -4 (cel `aznXbVRpN`) Desktop, -13 → -8 → -3 Tablet i Phone. Stary znacznik `aznXbVRpN` zostaje do akceptacji.

**Powrót do stanu sprzed próby (Materials):** slot `Herd - miejsce w układzie` (relative, 73,3% / 60,1%, proporcje 0,65, Scroll Speed 120), w nim zdjęcie absolute Top 220 / 167; paralaksa w ramce (Scroll Transform, viewport end, kroki: start, ramka, trigger 100vh pod zdjęciem): pracownia obraz ±22/14/7 px poza ramkę, y -21/-5/21 · -13/-7/13 · -6/-3/6; Herd obraz ±15/10/10 px, y -14/-5/14 · -9/-5/9.

## Nazwy warstw intro (ED Official, 2026-12-29)

Na obu stronach te same nazwy; przy nowym intro użyć ich ponownie. Od 2027-01-01 bez „intro hero” i „text wrapper”; na Work sekcja pod intro `Ka5q2LxFK` ma wrapper `NKvZSmf2K`, a w nim `switch mobile` `q9XDYDKID` (tylko telefony).

| Warstwa | Work | About `/about` |
|---|---|---|
| intro section | `S26bLNKJM` | `rfnYh_OGL` |
| wrapper (max 1600) | `qAQdiN2pn` | `DDmSiT2Up` |
| switch (komputer, tablet) | `zJWrx6eck` | brak |
| intro text | `KeeLMyGQQ` | `zO2OSY8DD` |
| mask | `ehQPJfg71` | `bX615DCdk` |
| statement | `OCc_sbdHV` | `HZQY2OrNg` |
| images | `DBzEnhWhR` | `ILvxsWMIU` |
| image left | `tbakCbl6v` | `emtnUZrVK` |
| image right | `SwOJwnbpp` | `qN7UJLmn6` |
| bar line | `WFixoUnFc` | `gLHIqee8O` |
