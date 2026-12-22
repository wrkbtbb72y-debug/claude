# SIDUSIS (internet.gov.pl)

<!-- Utworzone 2026-12-03. Projekt prowadzony w Figmie (bez Framera). Pola TODO uzupełnić
     z użytkownikiem - nie zgadywać. -->

Zasady wspólne (definition of done, zasady treści) są w głównym `CLAUDE.md` repozytorium.
Ścieżki w tym pliku są względem tego folderu.

- **Figma:** https://www.figma.com/design/i5w6fdlbLByrCk2tOplDOO/SIDUSIS (fileKey `i5w6fdlbLByrCk2tOplDOO`)
- **Framer:** brak (projekt tylko w Figmie)
- **Produkcja / domena:** https://internet.gov.pl
- **Klient / termin:** _TODO_

## O projekcie

SIDUSIS - serwis internet.gov.pl (sprawdzanie dostępu do szerokopasmowego internetu pod adresem).
Serwis jest **wdrożony i działa** pod https://internet.gov.pl/. Obecny etap: użytkownik
doprojektowuje w Figmie nowe ekrany i nowe funkcjonalności do istniejącego serwisu - nowe
projekty mają pasować do tego, co już jest na produkcji i w pliku Figmy.

## Ikony

- Źródło: **Font Awesome, tylko ikony bezpłatne (Free)** - https://fontawesome.com/search
  (filtr „Free”). Nie używać ikon Pro.
- Nazwa warstwy w Figmie = nazwa ikony z Font Awesome (np. `circle-info`).

## Mapa Figmy

Strony pliku (sprawdzone 2026-12-03, kolejność jak w Figmie; separatory `____`/`---` pominięte):

| Strona | ID |
|---|---|
| dashboard | `9356:2` |
| **Sekcja „NOWY INTERNET”:** | |
| 0.0 LANDING PAGE - niezalogowani | `7106:16182` |
| 1.0 Panel koordynatora | `7690:463` |
| Wybór koordynatora | `7955:2114` |
| 2.0 STATYSTYKI | `7216:61187` |
| 4.0 LOGOWANIE | `7216:63233` |
| 5.0 Nowe komunikaty | `7574:18822` |
| 6.0 Historyczność danych | `7723:424` |
| **Sekcja „2026”:** | |
| 1.0. Materiały informacyjne - AKTUALNE | `8345:18896` |
| 2026 Materiały informacyjne- NIEAKTUALNE 2 | `9225:631` |
| 3.0 PYTANIA I ODPOWIEDZI | `7226:76628` |
| marzec 2026 Raport o przedsiębiorcy | `8630:170` |
| 7.0 Mapa 2026 + Aktualna Legenda kwiecień | `8083:16241` |
| Zobacz na mapie | `8606:17147` |
| 8.0 Raporty 2026 | `8108:22965` |
| 22.04.2026 Podgląd wiadomości na mapie | `8865:16103` |
| 2026 dialog box | `8218:17569` |
| 2026 granulacja | `8313:1504` |
| Page 41 | `7830:225` |
| 2026 Szablon e-mail | `2558:9619` |
| **Starsze / pomocnicze:** | |
| Raport wysycenia zasięgów hurtowych | `6319:10496` |
| design system | `200:6073` |
| Page 24 | `6979:848` |
| sidusis | `0:1` |
| strona główna 2 | `5049:16929` |
| AUDYT | `6991:15803` |
| zasięgi mobilne 2025 lipiec | `4726:16355` |
| ikona | `4396:11872` |
| zadanie, hist. danych, zarz. zgłoszeniem | `4321:11624` |
| zarządzanie | `4436:23667` |
| Instrukcje | `2580:8709` |
| statystyki | `2796:9218` |
| Obszary | `3708:12846` |
| Co nowego | `2539:10269` |
| ankieta | `4292:11125` |
| statystyki ankiet | `5252:8813` |
| strony błędów | `1828:13201` |
| logo design process | `1614:8886` |
| 4.0 LOGOWANIE 2 | `7289:233` |
| 2025 sist | `6804:1981` |
| 2025 Zarządzanie zgłoszeniem weryfikacji danych | `6651:20267` |
| 2025 Promień obszaru świadczenia usług | `6688:22053` |
| 2025 REDESIGN 2 + stare wersje | `7216:56692` |
| 2025 REDESIGN 1 | `6550:4876` |
| 2025 REDESIGN | `6211:192698` |
| trash | `334:6598` |

Ważne węzły (ID) dopisywać tutaj, gdy zaczniemy pracę na konkretnej stronie.

### Strona „0.0 LANDING PAGE - niezalogowani” (`7106:16182`)

| Węzeł | Co to |
|---|---|
| `7724:3740` | „landing - verified” - landing po zalogowaniu |
| `7724:3961` | kafelek powitalny „Witaj ponownie, …” (1200 × 235) z grafiką kuli ziemskiej i koperty po prawej - wzór dla banera „Miło Cię widzieć” z produkcji (2026-12-10) |

### Strona „dashboard” (`9356:2`)

| Węzeł | Co to |
|---|---|
| `9356:21285` | **zrzut strony dev** (sidusis-dev01, dashboard po zalogowaniu): desktop `9356:20363`, tablet `9356:20652`, mobile `9356:21072` - **główny wzór stylu** |
| `9356:20211` | „wzornik” - wzór stylu: landing + dashboard gminy (`9356:1867`) |
| `9356:19913` | „1440” - **dashboard operatora**, Desktop 1440 (2026-12-03, ze szkicu użytkownika) |
| `9356:22196` | ramka z wariantem 3 kolumn w trzech breakpointach: 1440, 810 (tablet), 390 (mobile) |
| `9363:394` | „1440 - wariant 3 kolumny” (2026-12-03) - kopia dashboardu operatora: siatka 3 × 413 px, sprawozdawczość na 2 kolumnach, „Raporty” na 1 - x 12476 |
| `9366:448` | „810 - wariant 3 kolumny (tablet)” (2026-12-03) - margines 56, karty po 2 w rzędzie (341 px), „Raporty” pod spodem na całą szerokość |
| `9366:703` | „390 - wariant 3 kolumny (mobile)” (2026-12-03) - margines 16, wszystkie karty w jednej kolumnie, powitanie 28 px |
| `9359:351` | treść dashboardu operatora: lewa kolumna (sekcje „Zasięgi sieci”, „Planowane inwestycje”, po 4 karty), prawa - karta „Raporty” |
| `9389:1013` | „1440 - wariant 3 kolumny - Redesigned” (2026-12-03) - kopia `9356:22239` z poprawkami UX/WCAG/siatki (x 11548, y -25627). Treść w auto layoucie „Treść” `9389:1242` |
| `9398:838` | „810 - wariant 3 kolumny - Redesigned (tablet)” (2026-12-03) - margines 56, karty po 2 w rzędzie, karta raportów pod każdą sekcją na całą szerokość. Treść `9398:869` |
| `9398:1045` | „390 - wariant 3 kolumny - Redesigned (mobile)” (2026-12-03) - margines 16, jedna kolumna, odstępy 16, powitanie 28/36. Treść `9398:1076` |
| `9381:23429` | „Dashboard 2.0” - ramka, do której użytkownik przeniósł Redesigned (2026-12-04): „Desktop Large” `9389:1013`, „Tablet” `9398:838`, „Mobile” `9398:1045` |
| `9407:946` | „Desktop Large - kolor” (dawniej „… Redesigned - kolor”, przeniesione przez użytkownika na (0, 1948)) - opcje kolorystyczne A + C |
| `9411:1031` | „kolory3” (wcześniej „kolory2”, „… Redesigned - wariant B+D”, użytkownik przeniósł na (0, 3888)) - wariant B+D |
| `9415:1088` | „Porównanie - tło karty „Przekazane dane”” (1640, 4202) - 5 wariantów tła karty na tle strony |
| `9411:1000` | „Komponenty - wariant B+D” (1640, 3888, na prawo od „kolory2”): ikony FA Free `fa-solid / …` (6 szt.) i „Dashboard / Wiersz raportu z ikoną” `9411:1020` (instance swap „Ikona”) |
| `9433:1034` | „Desktop Large” operatora (stan 2026-12-08; strona przebudowana przez użytkownika - część starszych ID z tej tabeli już nie istnieje), Tablet `9398:838`, Mobile `9398:1045` |
| `9464:166` | „Desktop Large - Ministerstwo Cyfryzacji” (2026-12-08) - dashboard MC, szczegóły w `dashboard-mc.md` |
| `9472:202` | „Desktop Large - Ministerstwo Cyfryzacji - sekcje pod sobą” (2026-12-08) - wariant dashboardu MC, szczegóły w `dashboard-mc.md` |
| `9509:238` | „DL” - dashboard MC (pastel A, ujednolicony z operatorem); tablet „Tablet - MC” `9521:310`, mobile „Mobile - MC” `9521:767` (2026-12-08) |
| `9359:338` | „Komponenty - dashboard operatora” (pod ekranem, y ≈ 3500): „Dashboard / Skrót” `9359:339`, „Dashboard / Wiersz raportu” `9359:343` |

### Strona „dashboardy porównanie” (`9715:418`, 2026-12-22)

Analiza ujednolicenia dashboardów (prośba użytkownika). Od góry:

| Węzeł | Co to |
|---|---|
| `9722:583` | podsumowanie i wnioski |
| `9715:419` | zrzut internet.gov.pl/stats 1440 (produkcja); 810 `9715:420`, 390 `9715:421` |
| `9715:423` / `9715:930` | kopie makiet Statystyk: „1440w default” (oryginał `7579:5016`) i „1440 new” (`7511:4474`), strona `7216:61187` |
| `9715:1364` | kopia dashboardu JST (oryginał `7963:1370`, strona panelu koordynatora `7690:463`) |
| `9715:1686` / `9715:1959` / `9715:2135` | kopie Dashboardu 2.0: desktop, tablet, mobile |
| `9715:422` | zrzut strony głównej internet.gov.pl 1440 + notatki o kafelkach |
| `9716:564` | **tabela różnic** (siatka, karta, typografia, kolory, format) z kolumną rekomendacji |
| `9717:564` | **plansza kolorów**: teraz / wariant A (lekka korekta, rekomendacja) / wariant B (kolory Dashboardu 2.0) |
| `9720:2592` / `9720:3099` | przed / **propozycja Statystyk po ujednoliceniu** (desktop 1440); lista zmian `9722:567` |
| sekcja 7 (y 25166) | **edytowalne makiety** produkcja / propozycja Statystyk: 1440 `9728:241` / `9728:933`, 810 `9728:1610` / `9728:2266`, 390 `9728:2917` / `9728:3570` |
| sekcja 6 (y 20645) | **produkcja vs propozycja**: internet.gov.pl/stats obok tej samej strony z nowymi stylami, 1440 `9727:655`, 810 `9727:656`, 390 `9727:657` |
| sekcja 5 (y 13000) | **kandydaci do ujednolicenia**: kopie Raport instytucji `9725:566`, Panel koordynatora `9725:981`, Lista raportów `9725:1262`, Materiały informacyjne `9725:1557`, Dashboard powiatu `9725:1676`, Dashboard MC `9725:2115`; tabela z priorytetami `9725:2442` |

## Styl - wg strony dev (zrzut `9356:20363`), obowiązuje od 2026-12-03

- Font **Lato** wszędzie (nie Roboto). Kolor główny tekstu `#052C65`, podtytuł `#212529`, linki stopki `#0562AF`.
- Kontener 1272 px (x 84 przy 1440). Siatka: karty 306 / 628, odstęp poziomy 16, pionowy 20.
- Karta: biel 80%, promień 20, padding 28; tytuł Lato Bold 20 / 30, odstęp tytuł-treść 16.
- Powitanie Lato Bold 32 `#052C65`; podtytuł Lato Regular 16.
- Wiersz raportu: obrys `#D7D7D7`, promień 8, padding 17, tytuł Lato Bold 18 / 27, opis Lato Regular 14 / 21, odstęp 16.
- Przycisk: biały, obrys `#052C65`, promień 34, padding 11/28, Lato Bold 16.
- Alerty: biel 50%, promień 4, obrys `#0052A5` (info) albo `#FFC22B` (ostrzeżenie).

### Starszy wzór (dashboard gminy, `9356:1867`) - Roboto, tylko pomocniczo

- Karta: biel 80%, promień 20, padding 28, odstęp między kartami 24; tytuł karty Roboto Medium 20 `#061E49`.
- Powitanie Lato SemiBold 32 `#010856`; nagłówek sekcji Lato SemiBold 24 `#010856`.
- Liczba Roboto Bold 32 `#010856`; etykieta Roboto Regular 14-16 `#333333`/`#061E49`.
- Przycisk drugorzędny: biały, obrys 1 `#061E49`, promień 34, padding 12/18, Roboto Medium 16 `#03295F`.
- Wiersz raportu: biały, obrys `#061E49` 20%, promień 8, padding 16; strzałka = komponent `7322:20380`.
- Alerty: info `#DCECFB`/`#0052A5`, sukces `#E6F2E6`/`#027D06`, Lato 14; błąd (dodany) `#FBE8E8`/`#C4161C`.

## Ustalenia i decyzje

- 2026-12-03 - dodano projekt do bazy.
- 2026-12-03 - ikony tylko z Font Awesome Free (prośba użytkownika).
- 2026-12-03 - dashboard operatora (Desktop 1440): poprawki względem szkicu - jeden kolor nagłówków
  sekcji, każda karta ma tytuł, „Koniec za” → „Do końca okresu”, daty okresu jako zakres,
  status z ikoną i kolorem, „Zaktualizuj dane” jako link w alercie, literówka „infrastuktury”.
- 2026-12-03 - dashboard operatora przestylowany wg strony dev (Lato, `#052C65`, kontener 1272, odstępy 16/20,
  alert ostrzegawczy żółty jak na stronie). Nagłówek/nawigacja ekranu bazowego nie ruszone (różni się od dev).
- 2026-12-03 - karty „Przekazane dane” (oba warianty dashboardu operatora, 4 karty): frame „Statystyki” wyśrodkowany
  pionowo między dolną krawędzią tytułu a dolną krawędzią karty - gap karty 0, „Statystyki” wypełnia wysokość
  (Fill, wyrównanie do środka) i ma padding górny = padding dolny karty, więc odstęp nad i pod treścią jest równy.
- 2026-12-03 - breakpointy tablet 810 i mobile 390 dla „1440 - wariant 3 kolumny”, wzorowane na zrzucie strony dev
  (tablet `9356:20652`, mobile `9356:21072`): nagłówek = logo + dzwonek + przycisk menu (ikona FA `bars`), menu
  i nawigacja schowane pod przyciskiem; „Okres sprawozdawczy” - etykieta nad datami (inaczej zakres dat się nie mieści);
  stopka - linki łamane do kolejnych wierszy, pod kreską logotypy (na mobile też łamane).

- 2026-12-03 - „1440 - wariant 3 kolumny - Redesigned” (`9389:1013`): cała treść w auto layoucie (Treść → Sekcja → Siatka 3 kolumny),
  kolumny 408 px, odstępy 24, padding kart 24 (zamiast 24/28), interlinie na siatce 4 pt (32/40, 24/32, 20/28, 18/24, 16/24, 14/20),
  nawigacja i stopka z Roboto na Lato, wiersze raportów jako instancje komponentu `9359:343` (były odłączone ramki),
  liczby w kartach (KPI) jednolicie 24/32, „1 000 m”, alert z jasnożółtym tłem i ciemniejszą ikoną (kontrast ≥ 3:1),
  link „Zaktualizuj dane” podkreślony, nr wersji w stopce `#595959` i bez łamania, stopka podciągnięta pod treść.
  Oryginał `9356:22239` nietknięty.
- 2026-12-03 - komponent „Dashboard / Wiersz raportu” (`9359:343`): padding 17 → 16 (siatka 8 pt, zgoda użytkownika) -
  zmienia wszystkie instancje w pliku. W Redesigned karty „Raporty” przemianowane na „Raporty o zasięgach”
  i „Raporty o inwestycjach” (rozróżnienie dwóch kart o tej samej nazwie).
- 2026-12-03 - Redesigned: w kartach raportów lista i wiersze mają wysokość Fill - wiersze dzielą wysokość karty po równo,
  pod ostatnim wierszem zostaje tylko padding karty (24), bez pustego pasa.
- 2026-12-03 - Redesigned: karty „Obowiązek sprawozdawczy” (obie sekcje) dostały ten sam układ co „Przekazane dane” -
  tytuł zostaje na górze, blok treści (Fill, wyrównanie do środka, padding górny 24 = padding dolny karty) wyśrodkowany
  w pionie między tytułem a dolną krawędzią. Poprawiony też „Przekazane dane” w „Planowanych inwestycjach” (było 24/46, jest 35/35).
- 2026-12-03 - breakpointy Redesigned (tablet `9398:838`, mobile `9398:1045`): treść to kopia „Treść” z desktopu przełożona
  w układ pionowy; nagłówek (logo + dzwonek + menu) i stopka skopiowane ze starych wariantów 810/390 i przestawione na Lato.
  Każda sekcja zachowuje własną kartę raportów („Raporty o zasięgach” / „o inwestycjach”) pod kartami sekcji - inaczej niż
  w starym wariancie tabletu (jedna wspólna karta „Raporty” na dole), żeby raporty zostały przy swoim kontekście.
  „Okres sprawozdawczy” - etykieta nad datami. Tablet: odstępy 24, sekcje co 48; mobile: odstępy 16, sekcje co 40.
- 2026-12-04 - Redesigned (1440/810/390): w karcie „Zapotrzebowanie” przywrócony przycisk „Zmień ustawienia” pod promieniem
  świadczonego zasięgu (był w starszych wariantach, brakowało go w ramce `9356:22239`, z której powstał Redesigned).
  Stopki przesunięte pod wydłużoną treść.
- 2026-12-04 - „Zmień ustawienia” zmienione z przycisku na link w stylu „Zaktualizuj dane” (Lato Bold 14/20, `#0562AF`,
  podkreślenie) - prośba użytkownika.
- 2026-12-04 - wariant „Redesigned - kolor” (`9407:946`, tylko desktop), opcje A + C z propozycji:
  A - kolor sekcji: „Zasięgi sieci” `#0052A5` (tło ikon `#DCECFB`), „Planowane inwestycje” `#00786B` (tło ikon `#DDF1EE`);
  belka 4 × 24 przy nagłówku sekcji, ikony statystyk i strzałki w wierszach raportów w kolorze sekcji (override instancji).
  C - karta „Obowiązek sprawozdawczy” wg statusu: „Nie” tło `#FDF0F0` + pasek 6 px `#C4161C`, „Tak” tło `#EEF7EE` + pasek `#027D06`;
  „Do końca okresu” jako plakietka - ≤ 7 dni czerwona `#C4161C` z białym tekstem, więcej - neutralna `#DCECFB`.
  Odrzucone na razie: B (granatowa karta KPI - konkuruje ze statusem), D (ikony przy raportach).
- 2026-12-04 - „wariant B+D” (`9411:1031`, tylko desktop) - alternatywa dla „kolor” (A + C):
  B - karty „Przekazane dane” z gradientem `#052C65` → `#0052A5`, liczby i tytuł białe, podpisy `#DCECFB`, kółka ikon biel 15%.
  D - wiersze raportów z ikoną po lewej (kółko 40 px `#DCECFB`, ikona `#0052A5`): Lista raportów `list`, Adresy niezgodne
  `map-location-dot`, Infrastruktura obca `tower-cell`, Potencjał `chart-line`, Nowe adresy `house-circle-check`,
  Pustostany `house-circle-xmark`. Nowy komponent zamiast zmiany istniejącego `9359:343`.
- 2026-12-04 - poprawki B+D (uwagi użytkownika): granatowy gradient był za ciężki i spoza systemu → karty „Przekazane dane”
  na tle `#DCECFB` (kolor info z systemu), tekst `#052C65`, kółka ikon białe, ikony `#0052A5`. Ikony w wierszach raportów
  zabierały miejsce na tekst → ikona 20 px bez kółka, w jednym wierszu z tytułem (odstęp 8), opis na pełną szerokość.
- 2026-12-04 - B+D, kolejne uwagi: tło `#DCECFB` ginęło na tle strony → karty „Przekazane dane” białe jak inne karty,
  kolor w pełnych kółkach ikon `#0052A5` (ikona biała) i w liczbach `#0052A5`. Wiersz raportu: ikona w osobnej kolumnie
  (padding górny 4), tytuł i opis zaczynają się w jednej linii (wiszące wcięcie).
- 2026-12-04 - B+D: karty „Przekazane dane” na tle szałwiowym `#E3F2EF` (inny odcień niż niebieskie tło strony, więc nie ginie;
  odrzucone: błękity - giną na mapie, żółć/krem - kojarzą się z ostrzeżeniem, jasna zieleń - ze statusem „Tak”).
  Tekst `#052C65`, kółka ikon białe, ikony `#00786B`.
- 2026-12-04 - „Desktop Large - kolor” (`9407:946`): przed tytułami sekcji ikony FA Free w kółku 40 px w kolorze sekcji -
  „Zasięgi sieci” `tower-broadcast` (`#0052A5` na `#DCECFB`), „Planowane inwestycje” `person-digging` (`#00786B` na `#DDF1EE`),
  odstęp 12. Pionowe belki akcentu przy nagłówkach usunął wcześniej użytkownik.
- 2026-12-04 - „kolory3”, karta „Przekazane dane” `9403:23714` (tło `#C9DDF5` + mapa wstawiona przez użytkownika): ciemne kształty
  mapy (budynki) zamienione na białe. Figma nie ma filtra „odwróć”, więc: ramka `9417:1034` = maska luminancji `9417:1035`
  (mapa: nasycenie -1, kontrast +1; nad nią biel w trybie Difference = odwrócenie; szarość 80% w trybie Color Dodge = wzmocnienie)
  + biały prostokąt `9417:1037` widoczny tam, gdzie maska jasna. Siłę bieli reguluje szarość „Wzmocnienie” (0,8) albo krycie „Biel”.
- 2026-12-04 - zasada wysokości w siatce 3 kolumn (Desktop Large, sprawdzone): rzędy kart Hug, karty w rzędzie Fill →
  wyższa karta narzuca wysokość niższej; kolumny 1-2 Hug, karta raportów Fill → dziedziczy wysokość dwóch rzędów + odstęp 24;
  lista i wiersze raportów Fill → równe wiersze do paddingu karty. Uwaga: zależność działa tylko w jedną stronę - gdy treść
  raportów jest wyższa niż kolumny obok (więcej wierszy, wąski ekran), karta NIE rośnie, wiersze się ściskają i tekst nachodzi
  (test na kopii: 6 wierszy → po 50 px). Zabezpieczenie: min. wysokość wierszy - do decyzji użytkownika.
- 2026-12-04 - plansza porównawcza `9415:1088`: 1 błękit `#C9DDF5`, 2 szałwia `#E3F2EF` (obecny), 3 ciepła szarość `#F1EFEA`,
  4 biel + pas `#C9DDF5` pod tytułem, 5 biel + lewy pas 6 px `#00786B` i pełne kółka ikon. Wybór - TODO (użytkownik).

- 2026-12-10 - „Desktop Large” `9539:472`, sekcja „Zasięgi sieci”, karta „Na skróty” `9539:543` - wg screena użytkownika:
  pytanie „Nie świadczysz usług stacjonarnego szerokopasmowego dostępu do Internetu?” (Lato Regular 16/26 `#212529`, `9540:526`),
  skróty „Złóż oświadczenie” (instancja `9539:546` z override: tło i obrys `#052C65`, tekst i strzałka białe) - „lub”
  (`9540:527`, wyśrodkowane, odstęp 8) - „Przekaż dane” (`9539:547`, bez zmian koloru). Komponent `9359:339` nie ruszony.
- 2026-12-10 - „Złóż oświadczenie” przekolorowany na bardziej wyróżniający się (prośba użytkownika): tło i obrys żółte `#FFC22B`
  (kolor ostrzeżenia z systemu), tekst i strzałka `#052C65` (kontrast ok. 10:1). Alternatywy do rozważenia: zieleń `#027D06`, błękit `#0562AF`.
- 2026-12-10 - żółty odrzucony (za „groźny”) → „Złóż oświadczenie” niebieski `#0562AF` (kolor linków z systemu), tekst i strzałka białe.
  Skróty w tej karcie (tylko Desktop Large) szerokie na 260 px: ramka „Skróty” `9539:545` stała szerokość 260, przyciski i „lub” Fill.
- 2026-12-10 - niebieski odrzucony (za mało się wyróżnia). Na ekranie tymczasowo morska zieleń `#00786B`. Plansza porównawcza
  `9545:526` (na prawo od ekranów): 1 morska zieleń `#00786B`, 2 zieleń `#027D06`, 3 fiolet `#5B3E96`, 4 śliwka `#8E2A6E`,
  5 pomarańcz `#B85000`, 6 grafit `#3D4651` - wszystkie z białym tekstem, kontrast ≥ 5:1. Wybór - TODO (użytkownik).
  Kopie makiety „Desktop Large” z wariantami 1-3 (na prawo od planszy, y -29962): morska zieleń `9546:562`, zieleń `9546:761`,
  fiolet `9546:960`. Po wyborze: przenieść kolor na oryginał `9539:472`, kopie i planszę usunąć.
- 2026-12-10 - szerokość skrótów w karcie „Na skróty” = 75% szerokości treści karty (408 - 2 × 24 = 360 → 270 px), na oryginale
  i trzech kopiach. Figma nie ma szerokości w %, więc stałe 270 - przy zmianie szerokości karty przeliczyć. Kopia `9546:562` ma
  własną przebudowę użytkownika (ramka `9547:926` z pytaniem i skrótami, przyciski Fixed) - zachowana.
- 2026-12-10 - plansza „Propozycje - kafelek „Na skróty”” `9551:616` (x 14591, y -27838), przyciski na pełną szerokość, główny `#00786B`,
  ikony FA Free `file-signature` / `file-arrow-up` / `circle-check` / `arrow-right` (wektory z pakietu `@fortawesome/free-solid-svg-icons` 6.7.2):
  A - dwie ścieżki z własnymi pytaniami (pytanie Lato Bold 16/24), linia zamiast „lub” - rekomendacja; B - pytanie jako nagłówek
  (Lato Bold 18/26) + separator „lub” na całą szerokość; C - A + pasek 6 px u góry i tytuł „Dopełnij obowiązek sprawozdawczy”;
  D - stan po złożeniu oświadczenia (data przykładowa - TODO). Etykieta „Na skróty” Lato Bold 14/20 `#0562AF`.
  Copy „Świadczysz takie usługi?” - propozycja do akceptacji. Wybór wariantu - TODO (użytkownik).

- 2026-12-10 - „Dashboard 2.0”, kafelek `9556:1996` (kopia banera powitalnego z landingu, w „Treść” `9556:1777`) - nowa treść:
  tytuł „Obowiązek sprawozdawczy dopełniony” (`9556:1997`, Lato SemiBold 32/44, szer. 620), opis „Przekazano oświadczenie
  o nieświadczeniu usług … i nieplanowaniu inwestycji.” (`9556:1999`, Roboto 16/24, szer. 620), „Jeśli sytuacja się zmieniła …,
  ponownie złóż oświadczenie.” (`9556:1998`, szer. 570, „oświadczenie” jako link Roboto Bold `#0562AF` z podkreśleniem).
  Teksty leżą pod grafiką (poświata od x ≈ 690) - akapity nie mogą być szersze niż ~620, inaczej giną pod bielą. Blok wyśrodkowany w pionie.
- 2026-12-10 - ten sam kafelek, tekst zredagowany (roboczy „nie brzmiał”): „Twoje oświadczenie zostało przekazane: nie świadczysz usług
  stacjonarnego szerokopasmowego dostępu do Internetu i nie planujesz inwestycji.” + „Jeśli Twoja sytuacja się zmieni, złóż nowe
  oświadczenie.” (link na całym „złóż nowe oświadczenie”). Forma „Ty”, bez rodzaju gramatycznego; „dopełniony” jak „Dopełnienie obowiązku” na dashboardzie.
- 2026-12-10 - ostatnie zdanie: „Zaczynasz świadczyć usługi lub planujesz inwestycje? Złóż nowe oświadczenie.” (link na „Złóż nowe
  oświadczenie”) - mówi wprost, kiedy złożyć nowe. Użytkownik w międzyczasie sam zmienił tytuł na „Twoje oświadczenie jest aktualne”
  (mniejszy) i opis na „Nie świadczysz usług … i nie planujesz inwestycji.” - zachowane.
- 2026-12-10 - kafelek `9556:1996` uporządkowany (po przebudowie użytkownika): „Kafelek - Oświadczenie aktualne”, auto layout poziomy,
  padding 32/28, wysokość Hug (208), szerokość Fill, obrys poza layoutem. Grafika `9556:2081` „Grafika (absolutnie, do prawej)” - pozycja
  absolutna, przypięta do prawej, pod tekstem. „Treść kafelka” `9556:2082` (stała szer. 577, gap 24): „Tytuł” `9556:2086` (Lato Bold 24),
  „Opis i link” `9556:2085` (gap 12): „Opis” `9556:2065`, „Link - Złóż nowe oświadczenie” `9556:2041` (Hug). Teksty bez zmian.
- 2026-12-10 - plansza `9568:634` pod makietą `9556:1736` (x 25409, y -28046): 5 kopii kafelka z innym tytułem i odstępami
  (obecnie tytuł 24/32, tytuł → opis 24, opis → link 12): A zwarty 20/28, 12, 8; B zrównoważony 24/32, 16, 12 (rekomendacja);
  C wyrazisty 28/36, 16, 16; D jak powitanie 32/40, 20, 16; E para tytuł+opis 24/32, 8, 20. Wybór - TODO (użytkownik).
  Wysokość kafelka może się różnić między wariantami (użytkownik) → margines góra/dół: A 24, B 32, C 40, D 48, E 36 (poziomy 28 bez zmian,
  żeby tekst trzymał linię z innymi kartami). Wysokości: A 172, B 200, C 224, D 248, E 208.
  F `9570:651` - standard kart dashboardu `9539:472` (sprawdzony): padding 24 wszędzie, tytuł Lato Bold 20/28 `#052C65`, tytuł → opis 16,
  opis Lato Regular 16/26 `#212529`, opis → link 8, link Lato Bold 14/20 `#0562AF` + podkreślenie (jak „Zmień ustawienia”). Wysokość 172.

- 2026-12-10 - makieta „… „Złóż oświadczenie” 1 morska zieleń” (desktop `9556:1736`, 1440 × 1080, powitanie + kafelek
  „Oświadczenie aktualne - B” `9565:2088`) dostała breakpointy, na prawo od niej (y -31437):
  Tablet `9572:634` (810 × 1080, z klonu „Tablet” `9453:167` bez sekcji; kafelek `9572:788`: tekst w kolumnie 360, grafika
  przeskalowana ×0,6 i przypięta do prawego dolnego rogu - jak na desktopie), Mobile `9572:802` (390 × 875, z klonu „Mobile” `9453:321`;
  kafelek `9572:956`: padding 24 i tytuł 20/28 jak karty mobile, tekst na całą szerokość, grafika ukryta - zasłaniałaby tekst).
  Nazwy skrócone (prośba użytkownika): „Desktop Large - Złóż oświadczenie”, „Tablet - Złóż oświadczenie”, „Mobile - Złóż oświadczenie”.
  Jasny pasek u góry tabletu/mobile: nakładka „Rectangle 3847” (`#A7C6F5` 15%) zaczynała się od y 24, a nagłówek tabletu/mobile
  jest przezroczysty (na desktopie zasłania to biały nagłówek) → nakładka od y 0 do stopki (`9572:636`, `9572:804`). Uwaga przy nowych
  klonach z „Tablet” `9453:167` / „Mobile” `9453:321` - mają ten sam błąd.

- 2026-12-11 - kafelek „Oświadczenie aktualne - B” `9565:2088`: z grafiki usunięta okrągła ikona koperty (lewy górny róg kuli).
  Cała grafika (poświaty + kula z rastra po retuszu) złożona jako SVG i wyrenderowana do PNG 3× (2124 × 1779):
  `grafiki/kafelek-kula-bez-koperty.svg` i `grafiki/kafelek-kula-bez-koperty@3x.png`. W Figmie prostokąt
  „Grafika PNG (absolutnie, do prawej)” `9592:310` - 708 × 593, x 570, y -118, przypięty do prawej (jak oryginał).
  Oryginalna grafika `9565:2089` usunięta (2026-12-11, po akceptacji użytkownika).

- 2026-12-11 - **plik tymczasowy** „KRONIKA (Copy)” (https://www.figma.com/design/Ny00AAfscH6AZAkTyKeqMM, strona „sidusis”):
  użytkownik przeniósł tam dashboard operatora - na razie pracujemy w nim (prośba użytkownika). Desktop „Desktop Large - „Złóż oświadczenie”
  1 morska zieleń #00786B” `12104:1730`, breakpointy w ramce `12104:2102`: Tablet `12104:1422`, Mobile `12104:1576`.
  Kafelek „Na skróty” w sekcji „Zasięgi sieci” na tablecie (`12104:1449`) i mobile (`12104:1603`) dostał nowy wygląd z desktopu
  (kopia ramki `12104:1803`, nazwa „Pytanie i skróty”, szerokość Fill): pytanie, „Złóż oświadczenie” `#00786B`, separator „lub”,
  „Przekaż dane”. Karta wysokość Hug (tablet 326 - karta „Obowiązek sprawozdawczy” obok rośnie razem z nią, mobile 300);
  stopki i tła przesunięte/wydłużone (tablet +132, mobile +106). Drugi „Na skróty” (Planowane inwestycje) bez zmian, jak na desktopie.

- 2026-12-11 - „KRONIKA (Copy)”: karty „Obowiązek sprawozdawczy” na tablecie (`12104:1434`, `12104:1493`) i mobile (`12104:1588`, `12104:1647`)
  ujednolicone z desktopem (`12104:1784`, `12104:1868`): tło `#FDF0F0` + pasek 6 px `#C4161C` („Nie”) / `#EEF7EE` + `#027D06` („Tak”),
  „Do końca okresu” jako plakietka (kopia z desktopu, także treść: „Upływa dzisiaj” czerwona, „10 dni” `#DCECFB`), wiersz wyrównany do środka.
  Daty okresu pod etykietą zostają (inaczej się nie mieszczą).

- 2026-12-11 - „KRONIKA (Copy)”, karty „Obowiązek sprawozdawczy” - naprawiony auto layout: „Szczegóły okresu” było Fill w karcie Hug (mobile)
  albo w rzędzie, gdzie obie karty były Fill (tablet „Planowane inwestycje”), więc ramka miała stałe 118 px, a treść (137-145) wychodziła
  na paddingi (ok. 10 px zamiast 24). Teraz na mobile (`12104:1588`, `12104:1647`) i tablecie (`12104:1493`): „Szczegóły okresu” Hug,
  wyrównanie do góry, padding górny 16 (tytuł → treść jak w „Na skróty”), odstęp 12; karta Hug, padding 24/24 (213 px).
  Tablet, rząd „Planowane inwestycje”: „Na skróty” `12104:1508` zmienione na Fill (dziedziczy wysokość karty statusu).
  Tablet „Zasięgi sieci” `12104:1434` bez zmian (Fill obok wyższego „Na skróty”, treść wyśrodkowana, mieści się).
  Zasada: w rzędzie zawsze jedna karta Hug (ta z wyższą treścią), druga Fill; nigdy Fill w rodzicu Hug. Stopki przesunięte (tablet +19, mobile +38).

- 2026-12-22 - porównanie dashboardów (strona „dashboardy porównanie” `9715:418`). Zmierzone na internet.gov.pl/stats (Playwright):
  karta biała, obrys 2 px `#D8D8D8`, promień 16, padding 16 (+2 obrysu), odstęp 20, tło strony `#E7EEF9`, kontener 1296 (margines 72);
  tablet 2 × 338, margines 57; mobile margines 12, odstęp między kartami 40. Tytuł karty Lato Medium 20/24 (mobile 16/19), liczba Bold 32/46,
  opis 16/24 `#052C65`; wykresy Highcharts w Lucida Grande 11-12; ułamki z kropką („85.2%”). Paleta wykresów `#5D69B6` / `#9DA9DE` / `#EBD0DD`
  (JST dodatkowo `#DC97DA`), jasne serie 1,4-2,3:1 z bielą. Strona główna: kafelki promień 24, padding 36/24/24.
  Rekomendacja: standard kart Dashboardu 2.0 (promień 20, padding 24, odstęp 24 / mobile 16, kontener 1272, tylko Lato, tytuł Bold 20/28,
  liczba Bold 32/40 `#052C65`, opis 16/24 `#212529`) i **lekka korekta kolorów wykresów - wariant A**: `#5D69B6`→`#386DB2`,
  `#9DA9DE`→`#7EA2D6`, `#EBD0DD`→`#D3A6BE`, `#DC97DA`→`#B884C0`; osie `#666666`→`#595959`. Wariant B (kolory 2.0): `#0052A5`, `#84B3E8`,
  `#00786B`, `#5CB8AB`. Propozycja wykonana na kopii „1440w default” (`9720:3099`), tylko desktop.

- 2026-12-22 - przegląd wszystkich stron pliku pod kątem kafelków do ujednolicenia (sekcja 5 na „dashboardy porównanie”).
  Priorytet wysoki: Raport „Statystyki instytucji” („marzec 2026 Raport o przedsiębiorcy” `8711:19530` + ok. 12 kopii, promień 8, obrys
  `#D8D8D8`) i Panel koordynatora JST (`7791:3119` i in., promień 20 OK, ale Roboto/Inter i padding 28). Średni: Lista raportów (`8108:23196`),
  Materiały informacyjne - AKTUALNE (`9127:17656`), kopie Statystyk „1440 new” na innych stronach. Niski: Dashboard powiatu (strona
  „NIEAKTUALNE 2” - TODO: czy jeszcze potrzebny), Dashboard MC (już w standardzie), landing (promień 24 zostaje). Strony 2025 przejrzane pobieżnie.

- 2026-12-22 - propozycja Statystyk pokazana na produkcji: skrypt Playwright `statystyki-propozycja/restyle-stats.js` nakłada CSS
  (karty, siatka, typografia, filtr daty) na internet.gov.pl/stats i podmienia kolory SVG wykresów (paleta A) i kropki w ułamkach na przecinki.
  Highcharts nie jest globalny, więc kolory zmieniane w DOM po przeliczeniu wykresów (zmiana szerokości okna). Mobile: nie zmieniać `ul.list`
  na grid (karty mają `grid-area` i nachodzą na siebie) - tylko margines li 16. Zrzuty w Figmie, sekcja 6 strony „dashboardy porównanie”.

- 2026-12-22 - edytowalne makiety Statystyk (produkcja i propozycja, 3 breakpointy): skrypt `statystyki-propozycja/snapshot-to-figma.js`
  zapisuje stronę jako samodzielny HTML (style z pasujących media queries, obrazy jako data URI), import przez `html_to_figma`.
  Po imporcie: ramki tablet/mobile wchodzą jako 1280 szerokości (przyciąć `resizeWithoutConstraints` do 810/390), a etykiety
  wykresów Highcharts wchodzą jako biały tekst z białym obrysem (usunąć duplikaty z `\u200b`, nadać kolor, zdjąć obrys).

- 2026-12-22 - w propozycjach Statystyk (sekcja 7) pasek nawigacji podmieniony na nagłówek z makiet: desktop klon `9726:1700`
  (makieta DL, dwa rzędy: logo + menu + powiadomienia + „Urszula”, niżej menu zalogowanego), tablet/mobile klony nagłówków
  Dashboard 2.0 (`9715:2124`, `9715:2300`). Oryginalna „Navigation” z importu ukryta, nie usunięta.

- 2026-12-22 - makiety MC na stronie „dashboardy porównanie” (DL `9726:659`, Tablet - MC `9726:986`, Mobile - MC `9726:1287`):
  usunięte kreski między wierszami legend (dolne obrysy ramek „Legenda - …”), prośba użytkownika. Odstępy wierszy bez zmian.
  To samo w oryginałach na stronie „Dashboard 2.1 MC” (`9356:2`), ramka „mc” `9511:1735` (DL `9509:238`, Tablet - MC `9521:310`, Mobile - MC `9521:767`), 15 wierszy.
  Wiersze pionowych legend („Legenda - …” w ramce „Legenda”, karty „Wszystkie weryfikacje/korekty”): padding góra i dół 4 px (wcześniej mieszane 8/8, 4/4, 4/0, 8/0), w oryginałach i kopiach.
  Lista „Powody weryfikacji” (ramka „Kategorie”, DL `9509:407`, Tablet `9521:592`, Mobile `9521:1049` + kopie): odstęp między wierszami 10 → 6 px.

## Do zrobienia

- Statystyki: decyzja o kierunku (wariant A/B kolorów, tło jednolite czy z mapą), potem propozycja na tablet 810 i mobile 390 (strona `9715:418`).
- Dashboard Ministerstwa Cyfryzacji - desktop, tablet i mobile gotowe („DL” `9509:238`), otwarte pytania w `dashboard-mc.md`.
- Wybrać kierunek kolorystyczny („kolor” A + C albo „B+D”), potem przenieść na tablet 810 i mobile 390.


