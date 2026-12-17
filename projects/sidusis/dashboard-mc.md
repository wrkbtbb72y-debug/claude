# Dashboard Ministerstwa Cyfryzacji (MC) - zebrane wymagania

Drugi dashboard (obok dashboardu operatora, „Desktop Large” `9433:1034`) dla użytkownika z roli
**Ministerstwo Cyfryzacji**. Stan: **pierwsza wersja Desktop 1440** w Figmie (2026-12-08).

## Źródła

- Wątek na Slacku (Ania, 2026-12-08) - lista raportów, liczniki, statusy, pola formularza weryfikacji.
- Screen modala „Zmiana statusu” weryfikacji (statusy z systemu).
- Użytkownik (2026-12-08): korekty mają 4 statusy.

## Treść

### Raporty (linki z karty „Raporty”)

1. Lista (raportów)
2. Statystyki instytucji
3. Niedopełnienie obowiązków
4. Statystyki podłączenia
5. Wysycenie hurtowe (w Figmie jest strona „Raport wysycenia zasięgów hurtowych” `6319:10496`)
6. Opcjonalnie: punkty adresowe

### Liczniki (KPI)

- Liczba weryfikacji: wszystkich / w ostatnich 5 dniach
- Liczba korekt: wszystkich / w ostatnich 5 dniach
- Weryfikacje i zgłoszenia z podziałem na statusy

### Statusy

- **Weryfikacje** (potwierdzone screenem): Nowe, W weryfikacji, Zamknięte.
  Zmiana statusu wysyła e-mail do autora zgłoszenia.
- **Korekty** (wg użytkownika): Nowe, Odebrane, W toku, Zamknięte (od 2026-12-17 liczba mnoga; wcześniej Nowa, Odebrana, Zamknięta).

### Możliwe dodatkowe statystyki z weryfikacji (propozycja Ani, „może?”)

- „Czy informacje widoczne na internet.gov.pl są poprawne?” - tak / nie / nie wiem
- „Czego dotyczy weryfikacja danych”:
  - niepoprawne dane adresowe lub zła lokalizacja adresu na mapie
  - niepoprawna informacja o dostępie do Internetu
  - dostawca usług odmówił podłączenia do Internetu
  - inna sprawa
- (pomysł Claude) formularz ma pole „Wybierz dostawcę usług” - możliwy ranking operatorów wg liczby weryfikacji.

## Odpowiedzi użytkownika (2026-12-08)

- Kolejność statusów korekt: Nowa → Odebrana → W toku → Zamknięta - OK.
- „Ostatnie 5 dni” (kalendarzowe/robocze) i to, czy MC obsługuje weryfikacje - nieistotne dla makiety.
- Statystyki z pól weryfikacji (poprawność, kategoria) - **tak**, bez rankingu operatorów.
- Punkty adresowe - **tak**. „Niedopełnienie obowiązków” - **sam link** do raportu.
- Filtry - **nie**. Kolory - do zaproponowania przez Claude. Miejsce: strona „dashboard”, na razie **tylko desktop 1440**.
- Bez odpowiedzi: czy „zgłoszenia” = weryfikacje - przyjęto, że tak (modal „Zmiana statusu” mówi o „autorze zgłoszenia”).

## Wersja 1 w Figmie (2026-12-08)

Ramka **„Desktop Large - Ministerstwo Cyfryzacji”** `9464:166` na stronie „dashboard” (x 12675, y -29962), kopia
„Desktop Large” operatora `9433:1034` (nagłówek, tło, stopka bez zmian). Treść `9464:207`, siatka `9464:360`:

- Kolumny 1-2 `9464:361`:
  - Sekcja **„Weryfikacje danych”** `9464:362` (ikona `clipboard-check`, niebieski `#0052A5` / `#DCECFB`):
    „Liczba weryfikacji” (wszystkich / w ostatnich 5 dniach), „Statusy weryfikacji” (lista z kropkami),
    „Poprawność informacji” (pasek proporcji tak/nie/nie wiem + legenda z liczbą i %),
    „Czego dotyczy weryfikacja” (4 kategorie jako paski poziome, malejąco, „Inna sprawa” na końcu).
  - Sekcja **„Korekty danych”** `9464:452` (ikona `pen-to-square`, morski `#00786B` / `#DDF1EE`):
    „Liczba korekt”, „Statusy korekt” (4).
- Kolumna 3 `9464:495`: sekcja **„Raporty”** (ikona `file-lines`), karta „Dostępne raporty” `9464:501` - 6 instancji
  „Dashboard / Wiersz raportu” `9359:343` (wysokość Fill, równe wiersze).

Kolory statusów (wspólne dla weryfikacji i korekt): Nowe/Nowa `#0052A5`, W weryfikacji/W toku `#D07816`,
Odebrana `#6E4BB5`, Zamknięte/Zamknięta `#A7B1BC` (od 2026-12-08, było `#6C757D` - za ciężkie w wykresach kołowych).
Poprawność: tak `#4C9F6B`, nie `#D96A98` (róż), nie wiem `#B8C2CC` (od 2026-12-08, było zielony `#027D06` / czerwony `#C4161C`).
Kolor sekcji wg wzoru z dashboardu operatora (niebieski = pierwsza sekcja, morski = druga).

Liczby są **przykładowe** (spójne sumy: weryfikacje 12 486, korekty 3 742). Opisy raportów - robocze, do potwierdzenia.
Statusy korekt (2026-12-08, suma % = 100): Nowa 58 (2%), Odebrana 74 (2%), W toku 129 (3%), Zamknięta 3 481 (93%) - we wszystkich ramkach.
Poprawność w wariancie „sekcje pod sobą” (`9470:1126`, 2026-12-08): tak 5 993 (48%), nie 6 010 (48%), nie wiem 483 (4%). Pozostałe ramki mają jeszcze 17 / 79 / 4.
Kolor statusu „W weryfikacji / W toku”: `#B86E00` → **`#D07816`** (jaśniejszy, bardziej pomarańczowy; kontrast z bielą ok. 3,3:1), 2026-12-08, wszystkie ramki MC.
Statusy korekt w wariancie „sekcje pod sobą” (`9495:239`, 2026-12-08): Nowa 524 (14%), Odebrana 449 (12%), W toku 748 (20%), Zamknięta 2 021 (54%); legenda przebudowana od nowa (`9501:238`). Pierwszy dashboard ma jeszcze 58 / 74 / 129 / 3 481.
Opis „Niedopełnienie obowiązków” zatwierdzony (2026-12-08): „Podmioty bez wymaganego sprawozdania” (w obu dashboardach MC).
Nagłówek listy kategorii „Czego dotyczy weryfikacja” → **„Powody weryfikacji”** (2026-12-08, wszystkie ramki MC i plansze).
Lista powodów (wszystkie ramki MC i plansze, 2026-12-08): zamiast „liczba · %” dwie kolumny jak w legendach statusów - liczba
Lato Bold 14 `#052C65`, % Regular 14 `#495057` wyrównany do prawej (szer. 36, odstęp 8); wiersze bez pasków: padding 8/8.
Śródtytuły w kartach (np. „Poprawność danych w Internet.gov.pl”, „Powody weryfikacji” pod tytułem karty): Lato Bold **15/22** (było 14/20), 2026-12-08.
Wariant C, poprawność (tak / nie / nie wiem, `9478:390`): liczby jak w legendzie statusów - liczba Bold 16/24 `#052C65`, obok % Regular 14/20 `#495057` (odstęp 8, linia bazowa), 2026-12-08.

## Zmiany wg uwag Ani (2026-12-08)

- Poprawność tak/nie: bez czerwonego („wali po oczach”) - „nie” różowe, kolory złagodzone.
- Statusy weryfikacji i korekt: wykres kołowy (donut 136 px, otwór 68%, suma w środku) + legenda z liczbą i %.
  Ania prosiła o korekty; weryfikacje zmienione tak samo dla spójności.
- „W ostatnich 5 dniach” (obie karty liczników): pod liczbą pasek skumulowany ze statusami + legenda z liczbami
  (przykład: weryfikacje 118 / 71 / 25, korekty 41 / 22 / 25 / 8). Karty liczników mają wysokość Hug.
- Statusy weryfikacji - nowe proporcje (prośba użytkownika): Nowe 3 022 (24%), W weryfikacji 3 246 (26%), Zamknięte 6 218 (50%).
- Zgłoszenia: brak danych - prawdopodobnie to te same weryfikacje (strony Figmy „Zarządzanie zgłoszeniem weryfikacji danych”).
  Osobna sekcja dopiero po informacji, czym jest zgłoszenie, jakie ma statusy i pola.

- Plansza porównawcza `9468:202` (x 14315, y -29962, na prawo od dashboardu MC): karta „Liczba weryfikacji”
  A - jeden pasek skumulowany (obecny), B - 5 słupków dzień po dniu (26.11-30.11), każdy podzielony na statusy,
  suma nad słupkiem, data pod nim (dane przykładowe zgodne z 118 / 71 / 25). Wybrany **B** (2026-12-08) - wdrożony w obu kartach liczników na dashboardzie
  (weryfikacje: Nowe / W weryfikacji / Zamknięte od dołu; korekty: Nowa / Odebrana / W toku / Zamknięta od dołu,
  dni korekt 22 / 20 / 20 / 18 / 16 = 96). Skala słupków osobna dla każdej karty (najwyższy dzień = 80 px).

## Wariant „sekcje pod sobą” (2026-12-08)

Ramka **„Desktop Large - Ministerstwo Cyfryzacji - sekcje pod sobą”** `9472:202` (x 15475, y -29962) - kopia `9464:166`.
Sekcje jedna pod drugą na pełną szerokość: Weryfikacje danych → Korekty danych → Raporty (na końcu).
- Weryfikacje w jednym rzędzie 3 kart (`9472:255`): „Liczba weryfikacji”, „Statusy weryfikacji”, nowa karta
  **„Poprawność i zakres weryfikacji”** `9472:369` = dawne 2 karty w jednej: pytanie „Czy informacje na internet.gov.pl są
  poprawne?” (pasek + legenda w linii), separator, „Czego dotyczy weryfikacja” (4 paski). Ta karta (Hug) wyznacza wysokość rzędu.
- „Czego dotyczy weryfikacja” (`9472:371`) bez pasków (prośba użytkownika, 2026-12-08): lista z kreskami `#D7D7D7` między
  wierszami, padding 10/10; nazwa + „liczba · %”. Etykiety skrócone ręcznie przez użytkownika.
- 2026-12-08 - rząd weryfikacji przełożony dla równomiernego wypełnienia (prośba użytkownika): 1 **„Wszystkie weryfikacje”**
  `9472:319` = wykres kołowy statusów + kreska + „Czy informacje na internet.gov.pl są poprawne?” (pasek + legenda w 3 wierszach
  jak przy statusach); 2 **„Ostatnie 5 dni”** `9472:256` = 214 + większy wykres słupkowy na całą szerokość karty (słupki 44 px,
  max 112 px); 3 **„Czego dotyczy weryfikacja”** `9472:369` = sama lista (padding wierszy 14). Usunięty osobny licznik
  „12 486 wszystkich weryfikacji” - suma jest w środku wykresu kołowego. Najwyższa karta (1) Hug, pozostałe Fill.
- Plansza `9477:238` (x 17115, na prawo od wariantu) - porównanie rzędu weryfikacji: „Poprzednio” (odtworzony) i „Teraz” (kopia).
- Na planszy `9477:238` wariant C (rząd `9478:241`): 1 „Wszystkie weryfikacje” = tylko statusy - wykres kołowy 184 px
  (suma 28/36 w środku), legenda pod spodem jako lista z kreskami (16/24); 2 bez zmian; 3 **„Odpowiedzi w zgłoszeniach”** =
  poprawność (pasek + 3 kolumny: etykieta, % Bold 20, liczba 12) + kreska + „Czego dotyczy weryfikacja”. Wybór - TODO.
- Korekty: 2 karty w siatce 3 kolumn (trzecie miejsce puste).
- Raporty: jedna karta na pełną szerokość, 6 wierszy w 2 rzędach po 3 (szer. 392, równa wysokość 109, auto layout z zawijaniem).

## Alternatywy dla wykresu kołowego (2026-12-08)

Plansza `9486:238` (pod planszą `9477:238`): karta „Wszystkie weryfikacje” w 4 wersjach, każda z sumą 12 486 (Bold 32/40) na górze:
A - gruby pasek proporcji (16 px) + legenda-lista; B - osobny pasek dla każdego statusu; C - siatka 10 × 10 (1 kwadrat = 1%)
+ legenda obok; D - etapy procesu (3 kafelki ze strzałkami) + cienki pasek proporcji; E (`9490:238`) - półokrąg 280 × 140
(otwór 66%, suma w środku u dołu) + legenda-lista. Wybór - TODO.

## Korekty dopasowane do weryfikacji (2026-12-08, wariant „sekcje pod sobą”)

Użytkownik sam przebudował rząd weryfikacji (`9470:1040`): półokrąg „Wszystkie weryfikacje”, „Ostatnie 5 dni”, „Zgłoszenia”
(poprawność + powody). Sekcja korekt (`9472:396`) przebudowana z kopii tych kart - nowy rząd `9495:238`:
„Wszystkie korekty” `9495:239` (półokrąg, 4 statusy, „3 742 korekt łącznie”, legenda-lista) i „Ostatnie 5 dni” `9495:266`
(ikona w kolorach sekcji `#00786B` / `#DDF1EE`, 96 korekt, słupki z 4 statusami, legenda w linii). Trzecie miejsce puste.
„Wszystkie korekty” - zamiast półokręgu styl wariantu A z planszy `9486:238` (decyzja użytkownika, paski per wiersz cofnięte):
suma 3 742 Bold 32/40, jeden pasek proporcji 16 px (promień 8, odstęp 2, min. 4 px na segment), legenda-lista z kreskami.

## Pastelowe kolory wykresów - propozycje (2026-12-08)

Dwie kopie `9472:202` (na prawo od dotychczasowych ramek), zmienione tylko kolory wykresów (kropki, paski, słupki, łuki):

| Rola | Obecny | Pastel A (jasny) `9509:238` | Pastel B (średni) `9509:599` |
|---|---|---|---|
| Nowe / Nowa | `#0052A5` | `#7FA8DB` | `#5B8FD6` |
| W weryfikacji / W toku | `#D07816` | `#F2B26B` | `#EE9B45` |
| Odebrana | `#6E4BB5` | `#A99BD8` | `#9580D0` |
| Zamknięte / Zamknięta | `#A7B1BC` | `#D5DBE2` | `#C3CBD4` |
| tak | `#4C9F6B` | `#93CFA5` | `#6DBB86` |
| nie | `#D96A98` | `#F0A3C0` | `#E688AE` |
| nie wiem | `#B8C2CC` | `#E1E5EA` | `#CDD4DB` |

Uwaga: pastele mają kontrast z bielą poniżej 3:1 - akceptowalne, bo każda wartość ma etykietę z liczbą. Wybór - TODO.

## Spójność z dashboardem operatora (2026-12-08, na `9509:238`)

Ujednolicone z „Desktop Large” operatora `9433:1034`:
- Etykiety legend (wykresy 5 dni, korekty): Regular 15/16 → Regular 14/20.
- Liczby poprawności (tak/nie/nie wiem): Bold 14/24 → Bold 16/24, jak pozostałe liczby w legendach.
- Śródtytuły („Poprawność danych…”, „Powody weryfikacji”): Bold 15/22 → Bold 16/24 (styl operatora; cofa wcześniejsze 15 px).
- Podtytuł powitania: „Ministerstwo Cyfryzacji” Bold, reszta Regular 16/24 - jak u operatora.
- Ramki „Statystyki” `9509:319`, `9509:469`: padding górny 32 → 24, odstęp 26 → 24.
- Ramki `9509:292`, `9509:375`: SPACE_BETWEEN → wyrównanie do góry (stałe odstępy).
- Lista raportów: odstępy 20 → 16 (poziomo i pionowo), kafelki równej szerokości.
Świadomie zostaje: daty na osi 12/16 (brak odpowiednika u operatora), szary `#495057` dla procentów (tekst drugorzędny).
Pozostałe ramki MC (`9472:202`, `9509:599`, `9464:166`) - bez tych poprawek.

## Tablet 810 i mobile 390 (2026-12-08, z „DL” `9509:238`)

- „Tablet - MC” `9521:310` (x 11253, dolna krawędź równo z „DL”), „Mobile - MC” `9521:767` (x 12085).
- Nagłówek (logo + dzwonek + menu) i stopka skopiowane z tabletu/mobile operatora (`9398:838`, `9398:1045`).
- Tablet: margines 56, karty po 2 w rzędzie (337), karta „Statystyki” pod nimi na całą szerokość - poprawność i powody
  obok siebie; korekty 2 karty w rzędzie; raporty po 2 w rzędzie. Sekcje co 48, stopka 80 pod treścią.
- Mobile: margines 16, wszystkie karty w jednej kolumnie (odstęp 16), sekcje co 16 jak u operatora, powitanie 28/36,
  raporty w jednej kolumnie. Legendy wykresów 5 dni zawijane (korekty: „Zamknięte” w drugiej linii).
- Paski proporcji przeskalowane do nowej szerokości (stałe szerokości segmentów).

Powód „Błędne dane o dostępie do Internetu” skrócony do „Błędne dane o dostępie” (2026-12-08, wszystkie ramki).

Statusy korekt w liczbie mnogiej, jak weryfikacje: **Nowe, Odebrane, W toku, Zamknięte** (było Nowa / Odebrana / Zamknięta).
2026-12-17, uwaga p.bender w Figmie, zaakceptowana przez użytkownika. Zmienione w ramce „mc” `9634:310` (DL `9634:311`,
Tablet `9634:638`, Mobile `9634:939`): teksty legend i nazwy warstw w kartach „Wszystkie korekty” i „Ostatnie 5 dni (korekty)”.
Tak samo w starszej ramce „mc” `9511:1735` (DL `9509:238`, Tablet `9521:310`, Mobile `9521:767`).

## Otwarte pytania (TODO)

1. Nawigacja w nagłówku skopiowana od operatora („Dla Operatora” itd.) - jakie menu ma rola MC?
2. Opisy raportów (szczególnie „Statystyki instytucji”, „Punkty adresowe”) - do potwierdzenia.
3. Tablet 810 i mobile 390 - zrobione dla „DL” (pastel A), patrz wyżej.
4. Zgłoszenia - czym są, statusy, pola (do osobnej sekcji?).
