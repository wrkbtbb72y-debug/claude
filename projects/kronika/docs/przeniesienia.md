# Kronika - lista przeniesień (kopia robocza → oryginał w Figmie)

Zasada opisana w `../CLAUDE.md` (sekcja „Figma - praca na KOPII ROBOCZEJ”). W Figmie zmian nie oznaczamy
(bez sekcji „🟡 DO PRZENIESIENIA”) - ta lista jest jedynym zapisem. Claude dopisuje tu każdą zmianę
zrobioną w kopii roboczej. Użytkownik przenosi ją do oryginału (kopiuj / wklej) i mówi „przeniesione”, wtedy
pozycja dostaje `[x]`.

- **Kopia robocza:** https://www.figma.com/design/Ny00AAfscH6AZAkTyKeqMM/KRONIKA--Copy- (utworzona: 2026-12-01)
- **Oryginał:** https://www.figma.com/design/XvZvAuEpnnShbbxSqZoseo/KRONIKA

## Do przeniesienia

<!-- Wzór wpisu:
- [ ] 2026-12-01 - Krótki opis zmiany.
      Kopia: strona „…”, ramka „…” `ID`. Oryginał: strona „…”, wstawić / zastąpić `ID`.
      Uwagi: np. nowe komponenty, które trzeba przenieść razem z makietą.
-->

- [ ] 2026-12-17 - **Kontakt - aktualna wersja (4 breakpointy)** do oryginału.
      Kopia: strona „Kontakt” `12173:3`, sekcja „KONTAKT - AKTUALNA WERSJA (wszystkie breakpointy)” `12306:9562`
      (DL `12299:2`, DS `12302:1537`, T `12302:2707`, M `12302:3803`). Oryginał: strona „4. O Nas/Kontakt” `10925:60652`
      (pusta w dniu wpisu) - wkleić całą sekcję.
      Uwagi: po wklejeniu sprawdzić, czy instancje (Navi, gov_top_bar, Section heading, Breadcrumbs, stopka, ikony lucide,
      przycisk Kopiuj) i style tekstu wskazują na oryginał. Przycisk „Przycisk Kopiuj (ikona)” `12229:3870` jest nowy -
      przenieść też do tabeli „Nowe przyciski” na stronie Buttons.


- [ ] 2026-12-01 - **Makiety strony głównej zsynchronizowane z Framerem (4 breakpointy)**: odstępy, paddingi,
      wymiary kart, kolumn i kafelków, tytuły sekcji, kolory tekstów (szczegóły w `../CLAUDE.md`, wpis 2026-12-01).
      Kopia: strona „1. Główna 2.0”, ramka „Frame 427319918” `10388:87095` z 4 makietami (Desktop Large `7373:100781`,
      Desktop Small `7399:252`, Tablet `7373:101588`, Mobile `7373:102357`).
      Oryginał: ta sama strona i te same ID - **zastąpić całą ramkę `10388:87095`** (zmiany są we wszystkich sekcjach).
      Uwagi: w ramce są instancje komponentów (Section heading, Toolbar, Category label, Przycisk Dodaj do kolekcji,
      Navi, stopka). Po wklejeniu sprawdzić, czy wskazują na komponenty oryginału (pierwsze przeniesienie - test
      z `../CLAUDE.md`). Ukryte (nie usunięte) instancje „Przełącznik Polecane / Najnowsze” w 4 makietach.

- [ ] 2026-12-01 - **Propozycja przycisku „Wyczyść filtry”** (do akceptacji przez użytkownika, potem przenieść).
      Kopia: strona „Buttons”, ramka „Propozycja - Wyczyść filtry” `12017:2882` z zestawem komponentów
      „Przycisk Wyczyść filtry” `12017:2881` (Stan=Domyślny / Hover / Nieaktywny): ikona lucide/filter-x 18 px
      (obrys 1,5) + tekst styl Button, #173EA3, odstęp 6. Oryginał: strona „Buttons”, tabela „Nowe przyciski” (`8988:324`),
      sekcja strony, na której przycisk się pojawi (zasada „Przyciski w Figmie”).
      Uwagi: ikona w kopii jest kopią komponentu z biblioteki (w kopii nie ma lokalnych wzorców Lucide) - w oryginale
      podmienić na lokalny `lucide/filter-x`.

- [ ] 2026-12-01 - **Makiety Home: „Zobacz wszystkie” w nagłówkach sekcji #173EA3** (12 tekstów w instancjach
      „Section heading”, były #1A1A1A z komponentu). Kopia: ramka `10388:87095`. Oryginał: ta sama ramka - przenosi się
      razem z pierwszym wpisem (zastąpienie całej ramki). „Czytaj więcej” i „zobacz na mapie” już były #173EA3.

- [ ] 2026-12-01 - **Makiety Home, wszystkie 4 breakpointy: uporządkowane warstwy kolumn „Kategorie”** (DS `7399:974`,
      DL `7373:101469`, Tablet `7373:102239`, Mobile `7373:102703`; na DL poprawiona 3 px szczelina między paskiem
      a zdjęciem, na Mobile zdjęcia przesunięte o 14 px w dół i wiersze nazwane wg kategorii): każda
      kolumna = ramka (przycinanie) > [ramka zdjęcia (przycinanie, Stretch/Center) > prostokąt ze zdjęciem] + „top bar” >
      jeden tekst (nazwa = treść); usunięte ukryte stare teksty „Heading 3 …”. Przenosi się z całą ramką `10388:87095`.

- [ ] 2026-12-01 - **Makiety Home: etykiety kategorii na kartach na Tablecie i Mobile 13 px** (zresetowane nadpisanie
      12 px w instancjach „Category label” `10394:7610`, `10394:7617`, `10394:7635`). Przenosi się z całą ramką `10388:87095`.

- [ ] 2026-12-01 - **Makiety Home: tekst „Dostęp do ponad 19 milionów obiektów…” (bez stylu) grubość 300 → 350**
      (jak Body 1). Teksty `7652:1608` / `1613` / `1618` / `1623`. Przenosi się z całą ramką `10388:87095`.

## Przeniesione

- [x] 2026-12-11 - **„Pole formularza”, wariant „Typ=Hasło, Stan=Błąd”: ikona błędu (lucide/circle-alert) przeniesiona
      na prawo od ikony oka** (decyzja użytkownika: wykrzyknik przy prawej krawędzi, oko zostaje po lewej od niego).
      Kopia: strona „alerty, pole formularza” (`12098:1408`), zestaw „Pole formularza” `12100:3684`, ramka „Pole” `12100:3823`
      (kolejność: Wartość, eye-off, circle-alert). Oryginał: strona „alerty, pole formularza” (`11257:68971`), ramka
      „Pole formularza” `11243:47824` > „Komponent” - w tym samym wariancie przesunąć ikonę błędu za oko (zmiana kolejności
      warstw). Instancja w makiecie „Kontekst komunikatów - Rejestracja” zmienia się sama.
      **Tak samo wariant „Typ=Hasło, Stan=Poprawne”** (2026-12-11, decyzja użytkownika): zielona ikona lucide/check za okiem
      (ramka „Pole” `12100:3837`, kolejność: Wartość, eye-off, check).
      **Przeniesione 2026-12-11 przez Claude** (prośba użytkownika: „podmień w oryginale, by było jak w kopii”) - wzornik
      `11243:47824` w oryginale porównany odciskami z kopią: zgodny (poza pozycją na kanwie).

- [x] 2026-12-11 - **„Pole formularza”: gwiazdka „wymagane” w przykładach tylko przy czerwonych polach (stan Błąd)**
      (decyzja użytkownika, wariant A - makiety bez zmian). Kopia: strona „alerty, pole formularza” (`12098:1408`):
      zestaw „Pole formularza” `12100:3684` - właściwość „Wymagane” domyślnie **false**; w wariantach „Typ=Tekst, Stan=Błąd”
      i „Typ=Hasło, Stan=Błąd” tekst „Wymagane” (`12100:3730`, `12100:3820`) **odpięty od właściwości i zawsze widoczny**;
      instancje w makietach „Kontekst komunikatów” mają jawnie ustawione dotychczasowe wartości (wygląd bez zmian);
      19 instancji w „Przypadkach użycia” i ukrytych „Stanach” (poza stanem Błąd) - Wymagane = false; w „Przypadkach
      użycia” ukryte 4 osobne teksty „*” (`12100:3890`, `3898`, `3911`, `3921`).
      Oryginał: strona „alerty, pole formularza” (`11257:68971`), ramka „Pole formularza” `11243:47824` - te same zmiany.
      Uwaga: przy zmianie domyślnej wartości instancje bez własnego ustawienia tracą gwiazdkę - w oryginale przed zmianą
      zapisać wartości „Wymagane” instancji (także na innych stronach, np. „1. formularz rejestracyjny”) i przywrócić je.
      **Przeniesione 2026-12-11 przez Claude** (prośba użytkownika: „podmień w oryginale, by było jak w kopii”) - wzornik
      `11243:47824` w oryginale porównany odciskami z kopią: zgodny (poza pozycją na kanwie).

- [x] 2026-12-11 - **„Pole formularza” > „Przypadki użycia”: 4 nowe przypadki** (z analizy makiet oryginału: Moje konto,
      Zmiana hasła, Zmiana e-mail, rejestracja): „Powtórzenie wartości” (nowy adres e-mail + powtórz, stan Błąd „Adresy
      e-mail nie są takie same.”), „Wymagania do wpisania” (Alert Informacja neutralna z zasadami hasła - tekst jak w „Zmiana
      hasła” + pole hasła), „Pola tylko do odczytu obok edytowalnych” (Imię i Adres e-mail tylko do odczytu, Nazwa
      użytkownika edytowalna, pod e-mailem komponent „Link” „Zmień adres e-mail”), „Aktualna wartość i nowa wartość”
      (aktualny adres e-mail tylko do odczytu + nowy). Wiersze to klony wiersza „Pytanie nad polem”, instancje 400 px.
      Kopia: strona „alerty, pole formularza” (`12098:1408`), sekcja „Przypadki użycia” `12100:3864`, wiersze
      `12125:7678`, `12125:7705`, `12125:7743`, `12125:7801` (na końcu sekcji). Oryginał: ta sama sekcja w ramce
      „Pole formularza” `11243:47824` - wkleić 4 wiersze na końcu.
      Uwagi: instancje „Pole formularza”, „Alert” i „Link” - po wklejeniu sprawdzić, czy wskazują na komponenty oryginału.
      W kopii zostały tylko 2 z 4 (użytkownik usunął „Pola tylko do odczytu…” i „Aktualna wartość…”) - przeniesione te 2.
      **Przeniesione 2026-12-11 przez Claude** (prośba użytkownika: „podmień w oryginale, by było jak w kopii”) - wzornik
      `11243:47824` w oryginale porównany odciskami z kopią: zgodny (poza pozycją na kanwie).

- [x] 2026-12-11 - **„Pole formularza”: etykiety stanów nad wariantami** (prośba użytkownika). W zestawie
      `12100:3684` padding górny 48 → 64, odstęp między rzędami wariantów 56 → 80. Etykiety nie mogą leżeć w zestawie
      wariantów, więc w ramce „Komponent” `12100:3680` jest nowa ramka **„Etykiety stanów”** `12126:7749` (pozycja
      absolutna, nałożona na zestaw, bez przycinania) z 16 tekstami: nazwa stanu z wariantu (Domyślny, Hover, Focus,
      Wypełnione, Błąd, Poprawne, Tylko do odczytu, Nieaktywne) 16 px nad każdym wariantem; styl „Uppercase S”, #656766
      (jak „PRZYPADEK” w „Przypadkach użycia”). Kopia: strona „alerty, pole formularza” (`12098:1408`). Oryginał: ta sama
      ramka „Komponent” w „Pole formularza” `11243:47824` - ustawić padding i odstęp zestawu, wkleić ramkę etykiet
      w tym samym miejscu. Uwaga: przy przesunięciu lub zmianie wariantów zestawu etykiety trzeba poprawić ręcznie.
      **Zmiana tego samego dnia** (użytkownik: rzędy Hasło powtarzały informacje z rzędów Tekst): w zestawie **ukryte**
      (nie usunięte) warianty Hasło: Hover `12100:3782`, Focus `12100:3793`, Wypełnione `12100:3806`, Tylko do odczytu
      `12100:3843`, Nieaktywne `12100:3853`. Widoczne Hasło: Domyślny, Błąd, Poprawne (jeden rząd). Ukryte warianty
      zostają, bo używa ich 6 instancji: sekcja „Stany” (5) i makieta „Dane osobowe” (Wypełnione `12100:4030`);
      instancje dalej widoczne. Etykiety stanów przebudowane (11 tekstów), zestaw 1800 × 540.
      **Tytuł „Pole z ikoną”** (prośba użytkownika; najpierw „Input z ikoną”, zmienione dla spójności z polskimi nazwami) nad rzędem Hasło: tekst `12128:7746` w ramce „Etykiety stanów”, styl
      „Body 4 Bold” (jak tytuły przypadków użycia), 24 px nad etykietami stanów. Żeby zrobić miejsce, zestaw ma
      **wyłączony auto layout** (pozycje ręczne: kolumny x 49 / 481 / 913 / 1345, rzędy y 65 / 215 / 441), rząd Hasło
      niżej o 48 px, zestaw 1800 × 588. Ukryte warianty Hasło leżą pod rzędem Hasło (x 1345).
      **Przeniesione 2026-12-11 przez Claude** (prośba użytkownika: „podmień w oryginale, by było jak w kopii”) - wzornik
      `11243:47824` w oryginale porównany odciskami z kopią: zgodny (poza pozycją na kanwie).

- [x] 2026-12-11 - **„Pole formularza”: „Przypadki użycia” jako siatka w 3 rzędach + niższy „Komponent główny”** (prośba
      użytkownika: „poukładaj bardziej efektywnie, w kilku rzędach”; „Komponent główny mniej wysoki”). Ramka `12100:3677`
      2316 → 1733 px.
      (1) Sekcja „Przypadki użycia” `12100:3864`: tabela (1 przypadek = 1 wiersz) → ramka **„Siatka przypadków”** `12167:7710`
      (auto layout poziomy z zawijaniem, odstęp 48, między rzędami 56, padding górny 32). 7 wierszy-przypadków to teraz karty
      pionowe (linia na górze jak wcześniej, padding górny 24, tytuł nad przykładem, odstęp 20), szerokość 568 = 1/3 sekcji;
      „Szerokość pola wg liczby znaków” 1184 (2 kolumny). Rzędy: (1) Pytanie nad polem, Szerokość pola; (2) Pytanie
      z podpowiedzią, Pole z jednostką, Prefiksy i sufiksy; (3) Powtórzenie wartości, Wymagania do wpisania. Usunięty nagłówek
      kolumn „PRZYPADEK / PRZYKŁAD” (`12100:3868`). Sekcja 1323 → ok. 800 px.
      (2) „Komponent główny”: zestaw „Pole formularza” `12100:3684` 588 → **532** px (bez auto layoutu): rzędy wariantów
      y 65 / 215 / 441 → **53 / 192 / 394**; etykiety stanów w „Etykiety stanów” `12126:7749` przesunięte razem z nimi
      (y 24 / 163 / 365, nadal 16 px nad wariantem), tytuł „Pole z ikoną” y 318 (24 px nad etykietami). Ukryte warianty Hasło
      przesunięte z rzędem Hasło. Kolumny i szerokości bez zmian (4 × 384 to maksimum w 1800 px, więc 3 rzędy zostają).
      Kopia: strona „alerty, pole formularza” (`12098:1408`). Oryginał: wzornik „Pole formularza” `11243:47824` - te same
      zmiany w sekcji „Przypadki użycia” i w zestawie `10365:1726` + ramce etykiet stanów.
      **Przeniesione 2026-12-11 przez Claude** (prośba użytkownika: „podmień w oryginale, by było jak w kopii”) - wzornik
      `11243:47824` w oryginale porównany odciskami z kopią: zgodny (poza pozycją na kanwie).

- [x] 2026-12-07 - **Rejestracja krok 1 „Formularz rejestracyjny”: Desktop Small, Tablet i Mobile** (kopie makiety
      Desktop Large `12034:7923`). Kopia: strona „formularz rejestracyjny” (`12034:7878`), ramki „Desktop Small” `12047:5526`,
      „Tablet” `12047:6779`, „Mobile” `12047:8010` (w rzędzie na prawo od Desktop Large, odstęp 48).
      Oryginał: strona „formularz rejestracyjny” (`10327:55568`), wkleić obok makiety kroku 1 Desktop Large.
      Uwagi: instancje „Podwójna nawigacja”, „Section heading”, „Footer desktop”, „Pole formularza”, „Przycisk CTA 46 px”
      i ikon lucide - po wklejeniu sprawdzić, czy wskazują na komponenty oryginału.
      **W oryginale (sprawdzone odczytem 2026-12-09):** makiety są na stronie „1. formularz rejestracyjny” (wszystkie breakpointy).

- [x] 2026-12-04 - **Rejestracja: makiety kroku 2 „Aktywacja konta” i kroku 3 „Gotowe” (Desktop Large)**.
      Kopia: strona „formularz rejestracyjny” (`12034:7878`), sekcja „🟡 DO PRZENIESIENIA - rejestracja krok 2 i 3”
      `12041:2913` z ramkami „Desktop Large - Krok 2 Aktywacja konta” `12041:1605` i „Desktop Large - Krok 3 Gotowe”
      `12041:2247` (na prawo od kroku 1 `12034:7923`). Oryginał: strona „formularz rejestracyjny” (`10327:55568`),
      wkleić obok makiety kroku 1.
      Uwagi: instancje „Przycisk CTA 46 px”, „Section heading”, „Podwójna nawigacja”, „Footer desktop” i ikon lucide
      (mail-check, circle-check, check, chevron-right - w kopii z biblioteki) - po wklejeniu sprawdzić, czy wskazują
      na komponenty oryginału.
      **W oryginale (sprawdzone odczytem 2026-12-09):** makiety są na stronie „1. formularz rejestracyjny” (wszystkie breakpointy).

- [x] 2026-12-09 - **Nowy zestaw „Link w stopce”** (linki do podstron w stopce; Domyślny / Hover - podkreślenie /
      Focus - pierścień 2 px #173EA3 outside; Body 3, #1A1A1A; właściwość „Tekst”).
      Kopia: strona „Buttons”, ramka „Propozycja - Link w stopce” `12097:1403`, zestaw `12097:1412`.
      Oryginał: strona „Buttons”, „Specyfikacja przycisków” → sekcja „Linki” (`8578:129398`) - dodać trzecią grupę
      „W stopce - na jasnym tle” (opis grupy + zestaw + podpisy stanów, jak grupy „Link” i „Link zewnętrzny z ikoną”).
      Uwagi: potem w stopce (`3380:47610`) podmienić 4 linki z kolumny „Informacje” na instancje, a w kolumnie
      „Kontakt” rozdzielić „Infolinia: +48 222 500 110” na tekst „Infolinia:” + instancję z numerem (odstęp 4; wzór:
      przykład „Kontakt” `12099:1408` w ramce kopii). Styl tekstu w zestawie:
      Body 3 z grupy „Duży desktop” - na Tablecie i Mobile w instancjach ustawić Body 3 z grupy breakpointu.
      **Przeniesione 2026-12-09 przez Claude (odbudowane w oryginale, prośba użytkownika):** sekcja „Linki”, nowa grupa
      „W stopce - komponent „Link w stopce”” `11337:1407` z zestawem `11337:1430` (Domyślny `11337:1424` / Hover
      `11337:1426` / Focus `11337:1428`). Podmiana linków w stopce - osobny punkt w „Do zrobienia” (`../CLAUDE.md`).
      Ramka propozycji w kopii zostaje.

- [x] 2026-12-09 - **„Pole formularza”, stan Błąd (Tekst i Hasło): ikona wykrzyknika w polu po prawej** (jak ikona check
      w stanie Poprawne): lucide/circle-alert 16 → 20 px, w ramce „Pole” po wartości (w Haśle przed ikoną oka). Komunikat
      błędu pod polem już bez ikony, tekst Fill. Opis w ukrytej sekcji „Stany” (`12082:223`) zaktualizowany.
      Kopia: strona „Page 9”, zestaw `12082:12`, warianty `12082:55` i `12082:145`. Oryginał: zestaw `10365:1726`
      (ramka `11243:47824` na „7. Moje konto”), warianty „Typ=Tekst, Stan=Błąd” i „Typ=Hasło, Stan=Błąd” - powtórzyć
      ręcznie (podmiana zestawu zerwałaby instancje na makietach rejestracji i logowania).
      **Przeniesione 2026-12-09 przez Claude** (zmiana zrobiona w komponencie oryginału, prośba użytkownika).

- [x] 2026-12-09 - **Wzornik „Pole formularza”: nowa sekcja „Przypadki użycia (na wzór GOV.UK)”** (5 przypadków:
      pytanie nad polem - pytanie w stylu Body 4 Thin (decyzja użytkownika, propozycje A/B usunięte); szerokość pola wg liczby znaków 20/10/5/4/3/2 - pola w stanie Wypełnione z przykładami „PL 12 1020 1026 0000”,
      „2024-05-12”, „12,50”, „2024”, „125”, „12” (dopisane 2026-12-09);
      podpisy wariantów w „Prefiksy i sufiksy” w stylu Body 4 Thin (prośba użytkownika);
      kolumna opisów („Kiedy używać i jak wygląda”) usunięta - zostały kolumny Przypadek i Przykład (prośba użytkownika);
      przykłady w wierszach obok siebie (szerokości: 6 pól w rzędzie, odstęp 32; prefiksy: 2 przykłady, odstęp 64);
      pytanie z podpowiedzią; pole z jednostką „cm”; prefiks „+48” oraz prefiks + sufiks „co … dni”).
      Kopia: strona „Page 9” (`12082:2`), ramka „Pole formularza - wzornik” `12082:4`, sekcja „Przypadki użycia” `12084:14`
      (między „Komponent” a ukrytą sekcją „Stany”). Oryginał: strona „7. Moje konto”, ramka `11243:47824` - wkleić sekcję
      w to samo miejsce (przed „Stany” `11243:47832`).
      Uwagi: przykłady to instancje „Pole formularza” (w kopii zestaw `12082:12`) - po wklejeniu sprawdzić, czy wskazują na
      zestaw oryginału `10365:1726`. Bloki prefiksu/sufiksu to zwykłe ramki (nie komponent) - do decyzji po akceptacji.
      **Przeniesione 2026-12-09 przez Claude (odbudowane w oryginale, prośba użytkownika):** sekcja „Przypadki użycia”
      `11261:14662` we wzorniku `11243:47824` (przed „Stany”), instancje zestawu oryginału `10365:1726`.

- [x] 2026-12-11 - **Nowy przycisk „Usuń z jednostki”** (prośba użytkownika): zestaw komponentów „Przycisk Usuń z jednostki”
      `12132:1444`, właściwości **Typ** = Z tekstem / Sama ikona, **Stan** = Domyślny / Hover, właściwość tekstowa „Etykieta”.
      Z tekstem: 44 px, ikona lucide/user-minus 20 px po lewej, padding 12 / 4 / 16, tekst Button #9A1C31, szerokość Hug.
      Sama ikona: 36 × 36, ikona 18 px (jak „Wyproś z jednostki”). Ramka 1 px #9A1C31 80 %, białe tło, hover tło #9A1C31 6 %.
      Kopia: strona „Buttons”, ramka „Nowe przyciski” `12101:5543` > „Tabela”, na końcu: wiersz sekcji „Strona: Użytkownicy”
      `12132:1407` + wiersz „Przycisk Usuń z jednostki” `12132:1410`. Oryginał: strona „Buttons”, tabela „Nowe przyciski”
      (`8988:324`), w sekcji strony, na której przycisk się pojawi.
      Uwagi: sekcja „Strona: Użytkownicy” (ustalone 2026-12-11 z makiety Użytkownicy). Ikona w kopii to kopia ramki
      (w kopii nie ma komponentu lucide/user-minus) - w oryginale podmienić na lokalny `lucide/user-minus`.

- [ ] 2026-12-11 - **Nowa makieta „Użytkownicy - 1440”** (prośba użytkownika, wg screena z działającego widoku; wzór: makieta
      „Zmiana hasła - 1441” `12133:18403`). Kopia: strona „zarz userami” (`12133:18008`), ramka `12135:820` (x 5856, y 1445 -
      na prawo od „image 1”, bo bezpośrednio obok wzorca nachodziłaby na ten obraz). Okruszki = instancja „Breadcrumbs”
      (Jasne) ze strony Buttons, tytuł „Użytkownicy”, bez „Powrót”; pasek „Filtry”; tabela bez kolumny ID: Imię i nazwisko /
      E-mail / Status (kolor: Zablokowany #9A1C31, Aktywny #15682D, Zanonimizowany #656766, styl Uppercase S) / Data utworzenia /
      Data modyfikacji / Akcje / rozwiń; rozwinięte wiersze (Jan Kowalski, Adam Nowak) z panelem „Jednostki użytkownika …”:
      etykieta typu (Nadzorcza #193680, Partnerska #15682D, Obserwująca #3A3A3A, styl Badge) + nazwa + instancja „Przycisk Usuń
      z jednostki” (Sama ikona). Paginacja = instancja „Pagination” (Desktop), 50 / 75 / 100, tło instancji usunięte.
      Oryginał: strona do ustalenia (w oryginale strona „zarz userami” może nie istnieć) - wkleić całą ramkę.
      Uwagi: **przyciski akcji (Usuń, Edytuj, Edytuj uprawnienia) to kopie ramek** z tabeli przycisków ikonowych na Buttons
      (nie są komponentami); pasek „Filtry” i etykiety typu jednostki zbudowane ręcznie (brak komponentów na Buttons).
      Przycisk „rozwiń” = instancja „Button / Toggle (rozwiń szczegóły)”, w rozwiniętych wierszach obrócona o 180°.
      Dane testowe ze screena; „Adam Nowakd” poprawione na „Adam Nowak”.
      2026-12-11: w karcie „Ministerstwo Cyfryzacji” przycisk „Usuń z jednostki” (ramka `12133:19919`, wariant z tekstem bez
      ramki - zmiana użytkownika) dostał ikonę **lucide/user-x** (instancja z biblioteki Lucide, 18 px, #9A1C31) zamiast user-round-x.

- [ ] 2026-12-11 - **Stan hover przycisku „Usuń z jednostki” (wersja bez ramki, z tłem)** (prośba użytkownika). Domyślny (ramka
      użytkownika `12133:19941`): tło #9A1C31 6 %, tekst i ikona lucide/user-x #9A1C31. **Hover: tło #9A1C31 12 %** (propozycja
      Claude - w systemie brak wzoru dla przycisku z tłem bez ramki; reszta bez zmian). Kopia: strona „zarz userami”, karta
      „Jednostka – Ministerstwo Cyfryzacji – hover” `12141:2765` (24 px pod kartą `12133:19936`), przycisk `12141:2766`.
      Oryginał: do ustalenia razem z makietą Użytkownicy; docelowo jako wariant komponentu na „Buttons”.

- [x] 2026-12-11 - **„Przycisk Usuń z jednostki” `12132:1444`: nowa właściwość Styl i 5 stanów** (prośba użytkownika). Właściwości:
      Typ (Z tekstem / Sama ikona), **Styl (Ramka / Tło)**, **Stan (Domyślny / Hover / Focus / Wciśnięty / Nieaktywny** - jak tabela
      stanów przycisków ikonowych: Regular / Hover / Focus / Down / Disabled). 15 wariantów w siatce: wiersze Z tekstem-Ramka,
      Z tekstem-Tło, Sama ikona-Ramka; kolumny stany. Styl=Tło = wersja użytkownika z makiety Użytkownicy (40 px, bez ramki, ikona
      lucide/user-x 18, tło 6 %, hover 12 %). Focus: prostokąt „Focus ring” 2 px #9A1C31, 4 px od krawędzi (jak w innych zestawach).
      Wciśnięty: tło (i ramka) #9A1C31, tekst i ikona białe. Nieaktywny: krycie 50 %. Opis wiersza w tabeli „Nowe przyciski” zaktualizowany.
      Kopia: strona „Buttons”, wiersz `12132:1410`. Oryginał: przenieść razem z wpisem o nowym przycisku (zastąpić cały zestaw).
      Uwaga: Ramka używa ikony user-minus, Tło - user-x (do ujednolicenia, jeśli użytkownik zdecyduje).
      2026-12-11 (później): **usunięty rząd Typ=Z tekstem, Styl=Ramka** (prośba użytkownika) - zestaw ma 10 wariantów: Z tekstem-Tło
      i Sama ikona-Ramka × 5 stanów. Luźna instancja dawnego wariantu Ramka/Hover na stronie „zarz userami” (`12133:19923`)
      straciła komponent główny (wygląd bez zmian). Opis wiersza w tabeli (drugi tekst w „Opis”) usunął użytkownik - nie odtwarzano.

      **Przeniesione 2026-12-11 (Claude, na prośbę użytkownika):** zestaw zbudowany w oryginale od nowa (10 wariantów, jak w kopii)
      jako „Przycisk Usuń z jednostki” `11589:1450` na stronie „Buttons” > „Specyfikacja Przycisków” > „Przyciski – specyfikacja” >
      „Wiersz – Linki, nawigacja i stany” > „Grupa – Stany” `11579:63808` (nagłówek grupy: „Buttony w tabelach - same ikony + tekst”),
      **w miejscu usuniętej ramki „Karty” `11579:63811`** (sekcja „Disabled”: Edytuj, Dodaj obiekt, A+, kontrast z kryciem 50 % -
      usunięta na polecenie użytkownika). Ikony: user-x = instancja z biblioteki Lucide, user-minus = kopia ramki z „Button – Usuń
      członka” (w oryginale nie ma komponentu user-minus). Nie w tabeli „Nowe przyciski”.

- [ ] 2026-12-11 - **Nowy styl tekstowy „Button S”** (wybór użytkownika): „Text Styles/Wszystkie breakpointy/Button S” - Aspekta 450,
      14 px, interlinia 14 px (100 %), odstęp liter 0 (Button zmniejszony o 1 px). Kopia: styl dodany zaraz po „Button”; ustawiony
      we wszystkich wariantach z tekstem zestawu „Przycisk Usuń z jednostki” `12132:1444` (szerokość 162 → 155) i w 3 przyciskach
      „Usuń z jednostki” na makiecie „Użytkownicy - 1440” `12135:820` (wcześniej Button, jeden Button Thin).
      Oryginał: utworzyć styl „Button S” w grupie „Wszystkie breakpointy”, ustawić go w zestawie `11589:1450` (5 wariantów z tekstem)
      i **dopisać wiersz do tabeli styli** `10479:95423` (grupa „Przyciski”) - przed zmianą tabeli zapytać użytkownika.

- [x] 2026-12-14 - **„Przycisk Usuń z jednostki” `11589:1450`: nowa właściwość Kolor** (prośba użytkownika, wg nagrania; zmiana
      od razu w ORYGINALE, w tabeli „Grupa – Stany” `11579:63808`). Kolor = Czerwony #9A1C31 (dotychczasowe warianty, domyślny),
      Granatowy #292E7C, Zielony #15682D (zmienna „OK”), Czarny #1A1A1A, Szary #656766 (zmienna „Kronika-gray”) × 5 stanów
      (Domyślny / Hover / Focus / Wciśnięty / Nieaktywny) - 20 nowych wariantów, rzędy pod czerwonym, zasady stanów jak w czerwonym.
      Granatowy odczytany z nagrania (brak zmiennej w pliku) - do potwierdzenia. Na nagraniu ikona to user-minus; zostawiono
      user-x jak w istniejącym zestawie. Do przeniesienia: nic (kopia nie ma tego zestawu).

- [x] 2026-12-14 - **Nowy styl tekstowy „Button Small” w ORYGINALE** (prośba użytkownika): „Text Styles/Wszystkie breakpointy/Button Small”
      - Aspekta 450, 14 px, interlinia 14 px, odstęp liter 0 (jak Button, 1 px mniej), zaraz po „Button”. Ustawiony we wszystkich
      25 wariantach zestawu „Przycisk Usuń z jednostki” `11589:1450` (szerokość 162 → 155). To odpowiednik stylu „Button S” z kopii
      (pozycja z 2026-12-11 wyżej): w oryginale nazwa „Button Small”. Wiersz dopisany (zgoda użytkownika) w tabeli „przyciski fonty” `10519:20187` (strona „Buttons”) jako `11668:1434`, pod „Button”;
      zebra wierszy poniżej przestawiona (#FFFFFF / #F7F8FA na zmianę).

- [x] 2026-12-14 - **ORYGINAŁ, „Buttons” > „Anatomia – tekst + ikona” `8454:171`, tekst „Zasada” `8454:193`** (prośba użytkownika, wg
      screenów): po „Dla wybranych przycisków w czarnej ramce:” dopisane etykiety: „Jak zarejestrować instytucję”, „Czytaj więcej”,
      „Pomoc”, „Zobacz zbiory”, „Powrót”, „Zmień hasło”, „Usuń konto”, „Zmień adres e-mail”. Ramka `11651:22061` wyższa (17 → 34).

- [x] 2026-12-14 - **ORYGINAŁ, „Przycisk Usuń z jednostki” `11589:1450`: odstęp ikona-tekst 6 → 8 px** we wszystkich 25 wariantach
      (prośba użytkownika; szerokość 155 → 157). Przycisk w tabelach - poza ogólną zasadą 16 / 4 / 12.

- [x] 2026-12-14 - **ORYGINAŁ, „Przycisk Usuń z jednostki” `11589:1450`: kolor Granatowy #292E7C → Niebieski #193680** (decyzja
      użytkownika; wartość właściwości Kolor przemianowana na „Niebieski”, opis zestawu zaktualizowany; brak zmiennej z tym kolorem w pliku).

- [ ] 2026-12-14 - **KOPIA, „1. Główna 2.0” (`10388:87095`): „Czytaj więcej” i „Zobacz wszystkie” podkreślone** (20 tekstów,
      kolor #173EA3 już był poprawny). Wyłączone przycinanie ramek, które ucinały podkreślenie: „Link wrapper” / „Actions”
      w „Section heading” (`8876:4319`, `8877:8472`, `8876:4308`, `8877:8471`, `8876:4297`, `8877:8470`, `8876:4286`, `8877:8469`)
      i „Tekst” (`8881:4694`, `4622`, `4550`, `4478`); Mobile „Tekst” `8881:4694` padding dolny 4. W ORYGINALE (strona
      „0. Główna 2.0”) to samo już zrobione: komponenty podkreślone, te same ramki bez przycinania, `8881:4694` padding 4 -
      do sprawdzenia przy przenoszeniu tylko ramki „Tekst” `8881:4622` / `4550` / `4478` (w oryginale nie ruszane).

- [ ] 2026-12-14 - **Nowe makiety strony Kontakt (4 breakpointy)** (prośba użytkownika; treść z kronika.gov.pl/kontakt).
      Kopia: strona „Kontakt” `12173:3`, ramki „Kontakt - Desktop Large” `12179:4`, „- Desktop Small” `12179:2492`,
      „- Tablet” `12179:4967`, „- Mobile” `12179:7403` (x 0 / 1488 / 2560 / 3418, odstęp 48).
      Oryginał: strona „4. O Nas/Kontakt” `10925:60652` (pusta) - wkleić 4 ramki.
      Układ: Podwójna nawigacja → ciemne hero 340 (kopia hero „Instytucje” z „1. Główna 2.0”, okruszki = instancja
      „Breadcrumbs” Tło=Ciemne „KRONIK@ / Kontakt”, H1 „Kontakt” + lead Body 2 „Krajowe Repozytorium Obiektów Nauki
      i Kultury”; grafika: DL/DS po prawej, Tablet/Mobile ukryta jak w „O Portalu”) → sekcja „Dane adresowe” (padding
      góra/dół 140/140/120/100, Section heading, odstęp 40/40/36/32) z 2 białymi kafelkami (4 kolumny siatki; Mobile
      pod sobą): lucide/map-pin + H4 „Ministerstwo Cyfryzacji” + Body 3 adres; lucide/mail + H4 „Adres e-mail” +
      instancja „Link” (mailto, nadpisane podkreślenie) → Footer desktop. Tło strony #F6F6F6, siatka kolumn ręcznie.
      Grafika w hero (zmiana użytkownika, 14.12): „Grafika / Kontakt” (kopia ramki „kontakt” `12182:3806`, kobieta
      z telefonem), wysokość 311, 60 px od prawej krawędzi, wyśrodkowana w pionie; na Tablecie i Mobile ukryta.
      Miejsce na mapę (prośba użytkownika, 14.12; grafika w przygotowaniu): ramka „Mapa (miejsce na grafikę)”
      #E3E3E3, proporcje 500:373 jak mapa na kronika.gov.pl/kontakt, w ramce „Treść kontaktu”. DL/DS: kafelki pod sobą
      w lewej kolumnie (6 kolumn siatki), mapa po prawej (6 kolumn: DL 650×485, DS 466×348); Tablet: kafelki obok
      siebie, mapa pod nimi 778×580; Mobile: mapa pod kafelkami 358×267 (odstęp 20 / 16).
      Uwagi: komponent „Link” w kopii nie ma podkreślenia (zasada z 14.12) - podkreślenie jest nadpisaniem
      w instancji; w oryginale użyć aktualnego komponentu linku.

- [ ] 2026-12-14 - **Kontakt: 5 propozycji układu z panoramą Warszawy** (prośba użytkownika; do wyboru, potem dopracować
      wybraną na 4 breakpointy i przenieść). Kopia: strona „Kontakt”, rząd pod obecnymi makietami (y 2500), tylko Desktop
      Large: „Wariant A - Pas panoramy” `12193:3819`, „B - Tekst obok obrazu” `12193:4329` (jak „Dowiedz się więcej”
      z „O Portalu”), „C - Obraz z kartą” `12193:4839` (jak „Cyfrowa archiwizacja”), „D - Panorama nad stopką”
      `12193:5350`, „E - Panorama pod hero” `12193:6061`. Obraz = wypełnienie z „kronika kontakt 1” `12190:3819`,
      przycięty od góry (pusty skrawek nieba). Obecne makiety `12179:*` bez zmian.

- [ ] 2026-12-15 - **Kontakt: 4 układy z oknem Google Maps i grafiką liniową w tle** (prośba użytkownika; do wyboru). Kopia:
      strona „Kontakt”, rząd y 8000 od x −2179, Desktop Large, kopie makiety użytkownika `12190:6571`: „Mapa A - panorama
      w tle sekcji” `12214:7120`, „Mapa B - mapa na grafice” `12214:7632`, „Mapa C - karta na grafice” `12214:8144`,
      „Mapa D - mapa po lewej” `12214:8657`. Okno mapy = ramka „Okno Google Maps” z grafiką `12210:14984` (miejsce na
      osadzenie), ramka 1 px #1A1A1A 20 %. Grafika liniowa = obraz z „kronika kontakt 3” (tło obrazu #F6F6F6 = tło strony).
      2026-12-15 dodany wariant wg opisu użytkownika: „Mapa E - trzy kafelki” `12215:9324` (x 3773, y 8000) - 3 białe
      kafelki po 4 kolumny, 427×318 (Adres, E-mail, okno mapy na całą powierzchnię kafelka), pod sekcją grafika liniowa
      1440 na całą szerokość, tuż nad stopką (dolny padding sekcji 60).
      2026-12-15: kafelek danych w wariancie E (`12215:9472`, adres + e-mail w jednym kafelku - zmiana użytkownika)
      ostylowany na prośbę użytkownika: padding 40, etykiety „ADRES” / „E-MAIL” (styl Uppercase S, #656766, ikona Lucide
      20 px #656766, odstęp 8), pod etykietą 12, H4 + Body 3 (odstęp 6), między grupami 28 + linia 1 px #1A1A1A 12 %.
      2026-12-15: mapa w wariancie E („kronika mapa 1” `12223:25509` w ramce `12223:25508`) przesunięta o 40 px w górę
      (y −109 → −149), żeby biały kafelek wyszukiwarki Google Maps nie był widoczny (prośba użytkownika).

- [ ] 2026-12-15 - **Kontakt: przycisk kopiowania adresu e-mail** (prośba użytkownika, wzór ze screena, ramka w stylu Kroniki).
      Nowy zestaw komponentów **„Przycisk Kopiuj (ikona)”** `12229:3870` (Stan=Domyślny / Hover): 36×36, białe tło, ramka
      1 px #1A1A1A 80 %, narożniki 0, hover tło #1A1A1A 6 %, ikona lucide/copy 18 px #1A1A1A. Kopia: strona „Buttons”,
      tabela „Nowe przyciski” - nowa sekcja „Strona: Kontakt” + wiersz „Przycisk Kopiuj (ikona)”. Na aktualnej makiecie
      Kontakt `12223:26236` instancja obok linku e-mail (ramka „E-mail + kopiuj” `12229:3871`, odstęp 12, wyśrodkowane).
      Oryginał: przenieść zestaw do tabeli „Nowe przyciski” na „Buttons”, potem makietę.
      2026-12-15: obraz „kronika mapa 2” `12235:27009` - zasłonięty kafelek adresu Google Maps („2225 Alpine Blvd”):
      nowa grupa „kronika mapa 2” `12241:11` = oryginalny obraz + nałożony retusz „Retusz (bez kafelka Google)” (323×150,
      lewy górny róg, odtworzone ścieżki parku). Przy przenoszeniu kopiować całą grupę.

- 2026-12-15, Kontakt (`12223:26236`): nad długim budynkiem na grafice liniowej (`12235:27016`) dodana pinezka z ikoną lucide/landmark i etykietą „Ministerstwo Cyfryzacji” (ramka `12243:979`, pozycja absolutna w `12223:26402`). Pinezka #173EA3, ikona biała 20 px, etykieta biała z cieniem, Body 3 #1A1A1A.
- 2026-12-15, Kontakt (`12223:26236`): etykieta nad pinezką (`12243:979`) zastąpiona linkiem „Jak dojechać?” na prawo od pinezki (`12252:3`): Body 3, #173EA3, podkreślenie, ikona lucide/external-link 16 px (link do Google Maps). Pod linkiem tło #F6F6F6 (padding 4/8), żeby tekst był czytelny na grafice liniowej. Kolor pinezki użytkownik zmienił ręcznie na czarny.

- [ ] 2026-12-15 - **Nowa strona Aktualności - 4 warianty, tylko Desktop Large** (prośba użytkownika; do wyboru, potem
      dopracować wybrany na 4 breakpointy i przenieść). Kopia: strona „Aktualności” `12173:2`, rząd y 0, odstęp 200:
      „Wariant A - Lista z miniaturami” `12254:967` (x 0, jak si2pem.gov.pl/blog: zdjęcie 4 kolumny + tekst, linie,
      „Pokaż więcej”), „B - Wyróżniona i siatka” `12255:1521` (x 1640: najnowsza 650×366 jak sekcja na Głównej + siatka
      3 białych kart + Pagination), „C - Wyszukiwarka i filtry” `12255:2212` (x 3280: Pasek wyszukiwarki + 2× Sortowanie
      jako filtry „Wszystkie kategorie” / „Od najnowszych”, licznik, białe karty poziome, Pagination), „D - Oś czasu”
      `12255:2915` (x 4920: grupy miesięcy, data 2 kolumny / tekst 7 / miniatura 3).
      Wspólne: Podwójna nawigacja, ciemne hero jak Kontakt (bez grafiki; okruszki „KRONIK@ / Aktualności”, H1, lead),
      sekcja 140/60/140/60, Section heading, Footer desktop, siatka 12 kolumn. Karta: kategoria Uppercase S + data
      Table Thin (#656766), tytuł H3/H4, zajawka Body 3, „Czytaj więcej” (instancja, nadpisany kolor #173EA3 +
      podkreślenie). Zdjęcia = obrazy z „1. Główna 2.0” (lupa = pierwsza aktualność z oryginału `7373:101071`).
      Treść aktualności 2-8 wymyślona (przykładowa). Oryginał: strona „3. O Nas/Aktualności”.

- [ ] 2026-12-15 - **Aktualności: wybrany wariant B na 4 breakpointy** (wybór użytkownika). Kopia: strona „Aktualności”,
      rząd y 3800 (odstęp 48): DL `12257:12748` (x 0), DS `12258:10440` (x 1488), Tablet `12258:11271` (x 2560), Mobile
      `12258:12027` (x 3418). Nawigacja, hero i stopka z makiet Kontakt danego breakpointu (grafika hero usunięta).
      Nazwy sekcji z kreską zmienione (prośba „dopracować nazwy sekcji z kreską”): „Najnowsza aktualność” → „Polecamy”,
      „Wcześniejsze aktualności” → „Wszystkie aktualności” (w wariancie B z rzędu wariantów zostały stare nazwy).
      Sekcja 140/140/120/100, odstęp między grupami 100/100/80/60. Wyróżniona: DL 650×366 i DS 466×262 obok tekstu,
      Tablet 778×438 i Mobile 358×201 nad tekstem. Karty: 3 / 3 / 2 / 1 w rzędzie (DL 427, DS 304, T 381, M 358; zdjęcie
      16:9), Pagination: DL/DS „Desktop Large i Small”, T/M „Tablet i Mobile”. Mobile: lead hero na szerokość (Fill).
      2026-12-15: nowa wersja DL z jedną sekcją z kreską „Najnowsze aktualności” (prośba użytkownika):
      „Aktualności - Desktop Large - jedna sekcja” `12259:6244` (x 4008, y 3800) - wyróżniona jako szeroki biały kafelek
      (zdjęcie 650×366 + tekst, padding 40) na górze siatki, pod nim karty po 3. Poprzednia wersja DL `12257:12748` bez zmian.
      2026-12-15: kopia bez białego tła kafelków (prośba użytkownika): „Aktualności - Desktop Large - jedna sekcja, bez tła
      kafelków” `12260:6828` (x 5648, y 3800) - karty i kafelek wyróżniony bez tła i paddingów (tekst 20 pod zdjęciem,
      wyróżniona: odstęp zdjęcie-tekst 20), odstęp między rzędami kart 48.
      2026-12-15 (ta sama ramka `12260:6828`, prośby użytkownika): pod wyróżnioną odstęp 60 + kreska 1 px #1A1A1A 20 %
      + 60 do kart (rzędy kart co 60); paginacja zastąpiona przyciskiem „Zobacz więcej” na środku (instancja „Przycisk
      CTA 46 px”, Styl=Secondary, odstęp 40 nad przyciskiem). W oryginale nie ma przycisku „Zobacz/Pokaż więcej” - jest
      tylko link „Zobacz wszystkie”, więc użyty istniejący przycisk drugorzędny (jak „Anuluj” w rejestracji).
      2026-12-15: nad „Zobacz więcej” taka sama kreska (prośba użytkownika): karty → 60 → kreska → 40 → przycisk
      (ramka „Zobacz więcej” `12262:7412`: obrys górny 1 px, padding górny 40; „Siatka kart” padding dolny 20).

- [ ] 2026-12-15 - **Aktualności - wersja końcowa na 4 breakpointy** (prośby użytkownika z rozmowy; poprzednie wersje zostają
      wyżej jako historia). Kopia: strona „Aktualności”, rząd y 8000: DL `12264:7383` (x 0), DS `12265:7968` (x 1488),
      Tablet `12265:8657` (x 2560), Mobile `12265:9319` (x 3418). Układ: hero → jedna sekcja „Najnowsze aktualności”
      (Section heading) → wyróżniona (DL/DS zdjęcie obok tekstu, T/M nad tekstem) → odstęp + kreska 1 px #1A1A1A 20 % +
      odstęp (DL/DS 60, T 48, M 40; ten sam odstęp między rzędami kart) → karty bez tła i paddingów (tekst 20 pod
      zdjęciem, M 16; 3/3/2/1 w rzędzie) → 40 → „Zobacz więcej” (Przycisk CTA 46 px, Secondary; Mobile Fill) → 40 →
      kreska → 40 → Pagination (DL/DS „Desktop Large i Small”, T/M „Tablet i Mobile”, „z 2”).
      2026-12-15: paginacja usunięta z wersji końcowej na 4 breakpointach (decyzja użytkownika: „bez paginacji”) -
      na końcu listy zostaje „Zobacz więcej” i kreska pod nim.
      2026-12-16: kreska przeniesiona nad „Zobacz więcej” (prośba użytkownika), 4 breakpointy: karty → odstęp jak pod
      wyróżnioną (60 / 60 / 48 / 40) → kreska → 40 → przycisk; pod przyciskiem bez kreski.
- 2026-12-16, Kontakt (`12223:26236`): pinezka na mapie w kafelku (`12284:35104`) zmieniona z kształtu kropli na koło 31 px (#1A1A1A, ikona landmark wyśrodkowana), w stylu ikon miejsc w Google Maps.
      2026-12-16: zajawki kart (szary tekst Body 3) skrócone do maks. **150 znaków** ze spacjami (prośba użytkownika: na
      Desktop Large maks. 3 linie; przy szerokości karty 427 px linia mieści ok. 55 znaków, 165+ znaków dawało 4 linie).
      Nowe teksty 126–143 znaki, te same na 4 breakpointach (na DS przy węższej karcie mogą zająć 4 linie).
      2026-12-16: wersja końcowa (4 makiety) przeniesiona na samą górę strony „Aktualności” (y −5543) i oznaczona etykietą
      „AKTUALNE” `12297:9554` (zielony napis 48 px + gruba zielona kreska 16 px nad całym rzędem) - prośba użytkownika,
      żeby było widać, która wersja jest najnowsza. Etykieta tylko w kopii roboczej, do oryginału jej nie przenosić.

### 2026-12-17 - Aktualności: strzałki przy tekstach bez stylu tekstowego (tylko kopia)
- Na stronie „Aktualności” (`12173:2`) przy makietach „AKTUALNE” dodana grupa „Strzałki - teksty bez stylu tekstowego” (`12300:10704`, 39 czerwonych strzałek). Labelka „AKTUALNE” przesunięta 220 px wyżej, żeby zrobić miejsce na strzałki.
- Wszystkie teksty bez stylu siedzą w komponentach „Podwójna nawigacja” (gov.pl, Serwis RP, Mój Gov, menu, A+, EN, Zaloguj się) i „Footer desktop” na DS/T/M (nagłówki kolumn i teksty prawne). Treść strony ma style wszędzie.
- Strzałki to znacznik roboczy - nie przenosić do oryginału.
- 2026-12-17, Kontakt (strona `12173:3`), grafika miasta niższa (szefowa: za wysoka), dwie wersje na kopiach `12223:26236`:
  - wersja 1 `12299:2`: odstęp kafelki → grafika 200 → 80, dół grafiki wygaszony maską z gradientem (ramka 430 px, „Maska - wygaszenie dołu”);
  - wersja 2 `12299:187`: bez maski, kreski drzew skrócone od dołu o ok. 70 px (retusz nałożony na obraz, grupa „Grafika liniowa - skrócone kreski”), ramka przycięta do 490 px.
- 2026-12-17, Kontakt układ Mapa E na pozostałych breakpointach (na bazie wersji 1): Desktop Small `12302:1537` (kafelki 1fr + mapa 2fr), Tablet `12302:2707` (kafelki obok siebie, mapa pod nimi), Mobile `12302:3803` (wszystko w kolumnie, mapa 300 px, grafika przycięta do środka). Style tekstu przełączone na grupy breakpointu. Nawigacja, hero i stopka z ramek `12179:*`.
- 2026-12-17, czerwone strzałki (grupy „Teksty bez stylu - …”) przy tekstach bez stylu tekstowego na makietach Kontakt: teksty w kafelkach (nazwa, adres, „Adres e-mail”) oraz teksty w komponentach nawigacji gov.pl/Kronika i stopki.
- Uwaga techniczna: `clone()` i `currentPage` w Figma MCP potrafią trafić na stronę otwartą przez inny wątek. Po utworzeniu węzła sprawdzaj jego stronę i przenoś na właściwą.
- 2026-12-17, Kontakt: użytkownik wybrał wersję 1 grafiki (maska). Aktualne 4 breakpointy leżą obok siebie w sekcji „KONTAKT - AKTUALNA WERSJA (wszystkie breakpointy)” `12306:9562` (strona Kontakt, pod resztą ramek, jasnozielone tło, zielony pasek i etykieta nad każdą ramką): Desktop Large `12299:2`, Desktop Small `12302:1537`, Tablet `12302:2707`, Mobile `12302:3803`. Strzałki przy tekstach bez stylu tylko dla tekstów w kafelkach (nawigacja i stopka bez strzałek).
- 2026-12-17, Kontakt, sekcja aktualnej wersji `12306:9562`: nagłówki kafelków („Ministerstwo Cyfryzacji”, „Adres e-mail”) mają styl „H4 - Nagłówki” z grupy breakpointu (20/18/18/18 px), adres ma styl „Wszystkie breakpointy/Body 4 Thin” (15 px, 400). Czerwone strzałki w sekcji usunięte, bo nic już nie jest bez stylu.
- 2026-12-17, Kontakt, grid kafelków: kolumna kafelków = 4 kolumny gridu, mapa = 8 kolumn. Desktop Large 426,67 + 20 + 873,33 (wcześniej 429 + 873, czyli 2 px poza gridem), Desktop Small 304 + 20 + 628 (wcześniej 311 + 621). Tablet (2 × 4 kolumny) i Mobile były zgodne. Ramka Desktop Large dostała grid 12 kolumn (margines 60, odstęp 20) jak pozostałe.
- 2026-12-17, Kontakt Mobile: grupa pinezki `12302:4918` naprawiona (usunięta zagnieżdżona ramka z pozycją absolutną). Teraz auto layout pionowy, wyśrodkowany: link „Zobacz jak dojechać” nad pinezką, odstęp 6, ostrze pinezki w tym samym miejscu na grafice.
- 2026-12-17, Kontakt (4 breakpointy w sekcji `12306:9562`): link „Zobacz jak dojechać” ma styl „Wszystkie breakpointy/Button” (15 px, 450). Styl jest jeden dla wszystkich breakpointów, podkreślenie zostawione jako nadpisanie (zasada: linki zawsze podkreślone).
- 2026-12-17, Kontakt (4 breakpointy): pole linku „Zobacz jak dojechać” ma padding 10 góra/dół (było 6), boki 16, wysokość 36.
- 2026-12-17, Kontakt, sekcja `12306:9562`: odstęp między makietami breakpointów 48 px (zasada projektu), sekcja zwężona do 4208 px.
- 2026-12-17 (później): strzałki usunięte na prośbę użytkownika, labelka „AKTUALNE” wróciła na poprzednie miejsce.

### 2026-12-17 - Aktualności w oryginale: bez kategorii w metadanych
- Od 17.12 Aktualności są w oryginale (`XvZvAuEpnnShbbxSqZoseo`, strona „3. O Nas/Aktualności”, ramki DL `11799:9043`, DS `11799:8738`, T `11799:8838`, M `11799:8939`) i tam trwa praca.
- Z ramek „Meta” we wszystkich artykułach (także wyróżnionym) usunięte etykiety kategorii i kropka; zostaje sama data.
- 2026-12-17, wyróżniona aktualność, ramka „Tekst”: na DS, Tablecie i Mobile ta sama struktura co na DL (`11799:9063`): „Meta” + „Frame 2” (bez auto layoutu) z „Frame 1” (auto layout pionowy: tytuł + zajawka, teksty o stałej szerokości) i „Czytaj więcej” pod spodem. Odstępy bez zmian (DS 20, T 16, M 12), wygląd identyczny. Nowe ramki: DS `11822:3831`/`11822:3832`, T `11822:3833`/`11822:3834`, M `11822:3835`/`11822:3836`.
- 2026-12-17 (później, prośba użytkownika „takie same gapy”): w tej ramce na DS, Tablecie i Mobile odstępy jak na DL: „Tekst” 16, „Frame 1” 16, „Czytaj więcej” 20 pod zajawką. Ramka „Tekst” na DS niższa o 8 px, na Tablecie wyższa o 4 px, na Mobile o 16 px.
- 2026-12-17, karty w siatce Aktualności (24 karty, 4 breakpointy): ramka „Treść” podzielona jak „Tekst” w wyróżnionej aktualności: „Meta” + „Frame 2” (bez auto layoutu) z „Frame 1” (tytuł + zajawka, odstęp 16) i „Czytaj więcej” 20 pod zajawką; odstęp w „Treści” 16 (było 12). Ramka „Link” (padding 8/4) usunięta. „Czytaj więcej” przepięte na ten sam komponent co w wyróżnionej (`8911:29361`, wcześniej `11799:8717`). Padding górny „Treści” bez zmian (20, Mobile 16).
- 2026-12-17, wyróżniona aktualność (4 breakpointy): tytuł ze stylu „H2 - Nazwy sekcji” na „H4 - Nagłówki” z grupy breakpointu (jak tytuły kart; prośba użytkownika). „Czytaj więcej” w „Frame 2” przesunięte, żeby zostało 20 pod zajawką.
- 2026-12-17, karta „Jak szybko znaleźć obiekt?” (4 breakpointy): tytuł skrócony do „Jak szybko znaleźć obiekt? Przewodnik po wyszukiwarce” (bez „zaawansowanej”), żeby na DS mieścił się w 2 linijkach. We Framerze (CMS Aktualności) tytuł nadal stary.
- 2026-12-17 (prośba użytkownika): „Czytaj więcej” 12 px pod zajawką wszędzie (wyróżniona + 24 karty, 4 breakpointy; było 20).
- 2026-12-17 (prośba użytkownika): odstęp data → tytuł 12 px wszędzie (odstęp w „Tekst” / „Treść”, wyróżniona + 24 karty, 4 breakpointy; było 16). Teraz: data → tytuł 12, tytuł → zajawka 16, zajawka → „Czytaj więcej” 12.
- 2026-12-17: zajawka wyróżnionej aktualności na chwilę zmieniona na „Body 3”, potem cofnięte (prośba użytkownika) - zostaje „Body 2” z grupy breakpointu.
- 2026-12-17 (prośba użytkownika „na autolayoucie”): „Frame 2” w wyróżnionej i we wszystkich kartach (28 ramek, 4 breakpointy) ma auto layout pionowy, gap 12, szerokość stała, wysokość Hug. Wcześniej w wyróżnionej na DL i DS odstęp do „Czytaj więcej” rozjechał się (39 i 16) - teraz wszędzie 12. Odstępy: data → tytuł 12 („Tekst”/„Treść”), tytuł → zajawka 16 („Frame 1”), zajawka → „Czytaj więcej” 12 („Frame 2”).
- 2026-12-17, Kontakt (4 breakpointy): link e-mail „kronik@cyfra.gov.pl” (instancje „Link e-mail”, np. DL `11799:5953`) ma styl „Wszystkie breakpointy/Button Thin” (400) zamiast „Button” (450). Podkreślenie i kolor zostawione. Komponent główny bez zmian.

- 17.12 (oryginał, strona 4. O Nas/Kontakt): pod każdą makietą Kontaktu (48 px niżej, wyrównane do miejsca grafiki w makiecie) leży spłaszczony PNG grafiki miasta bez tła i bez pinezki, z wtopionym zanikaniem u dołu: DL `11857:732` 1320×430, DS `11857:1454` 952×310, T `11857:2150` 778×253, M `11857:2830` 358×235. Makiety bez zmian. Plik pełnej grafiki: project-files `kontakt/grafika-miasta-kontakt-2x.png`.
- 2026-12-17, Aktualności (oryginał): sekcja „WARIANT - wyróżniona aktualność: A) H4 + Body 3, B) H3 + Body 3” `11860:3826` pod makietami - kopie DL i DS z innym stylem tytułu i zajawki wyróżnionej aktualności (A: DL `11860:3827`, DS `11860:4266`; B: DL `11860:4700`, DS `11860:5139`). Makiety oryginalne bez zmian; czeka na decyzję użytkownika. Kontekst: na innych podstronach pod nagłówkiem zawsze Body 3 (O Portalu H4 + Body 3).
- 2026-12-17, linki wg zasad z „Buttons” (zgoda użytkownika; zmiany w ORYGINALE, w komponentach):
  - „Footer desktop” `3380:47610` (strona „- KOMPONENTY - nowe (robocze)”, 4 warianty): linki „Mapa strony”, „Regulamin”, „Polityka prywatności”, „Deklaracja dostępności” podkreślone; „zobacz na mapie” ze stylu Body 3 na „Wszystkie breakpointy/Button” (15/450, jak wzór linku zewnętrznego `10830:1405`), ramka „Link / Show on map” bez przycinania (interlinia 15 px, ogonki).
  - Okruszek „KRONIK@” (Poziom 1) podkreślony: w zestawie „Breadcrumbs” `10954:1660` (oba warianty) i we wszystkich instancjach w pliku (74 instancje lokalnego zestawu + 13 instancji bibliotecznej kopii zestawu `11584:65202`, używanej m.in. w Aktualnościach i Kontakcie; jej wzorca nie da się zmienić z tego pliku). Poziomy 2-3 okruszków (też linki) bez zmian - do decyzji.
  - Zostaje: „Creative Commons Uznanie Autorstwa 3.0 Polska” w stopce jest podkreślone tylko na Tablecie/Mobile.
  - (później, zgoda użytkownika) Okruszki: podkreślone wszystkie poziomy-linki, czyli każdy widoczny poziom poza ostatnim (bieżąca strona). W zestawie „Breadcrumbs” Poziom 2 podkreślony; w instancjach (lokalnych i bibliotecznych, 87 w pliku) podkreślone 33 środkowe poziomy. Sprawdzone: w żadnej instancji ostatni poziom nie jest podkreślony.
  - „Creative Commons Uznanie Autorstwa 3.0 Polska” w stopce podkreślone wszędzie (komponent już miał; 35 instancji miało nadpisanie bez podkreślenia - poprawione).
- 2026-12-17, Kontakt (4 breakpointy, oryginał, zgoda użytkownika): w ramce „Link - Jak dojechać?” (białe pole, padding 10/12/10/16) tekst i ikona zastąpione instancją „Link zewnętrzny z ikoną / Stan=Domyślny” (`10830:1405`, strona Buttons) z tekstem „Zobacz jak dojechać”. Wygląd bez zmian (położenie co do piksela). Instancje: DL `11865:3831`, DS `11865:3835`, T `11865:3839`, M `11865:3843`.
- 2026-12-17, porządki w oryginale (prośba użytkownika, nic nie usunięte): strony przemianowane na „3. O Nas/Aktualności” i „4. O Nas/Kontakt” (bez 🚧 ⚠️, jak inne strony publiczne). Kontakt: luźne elementy (4× „Grafika miasta - PNG”, „Link zewnętrzny z ikoną” + etykieta „Strona instytucji”) przeniesione do sekcji „Elementy pomocnicze - grafika miasta (PNG) i link zewnętrzny” `11866:8220` pod makietami; tytuł „Kontakt - aktualna wersja” podniesiony nad etykiety breakpointów. Aktualności już uporządkowane (rząd „AKTUALNE”, pod nim sekcja wariantów `11860:3826`); makiety na obu stronach co 48 px.
- 2026-12-17, decyzja użytkownika: wyróżniona aktualność = wariant B. Na 4 aktualnych makietach tytuł „H3 - Wypoczynek”, zajawka „Body 3” z grupy breakpointu (DL/DS 22/16, T 20/15, M 18/15), kolor zajawki bez zmian; odstępy 12/16/12 na auto layoucie bez zmian. Sekcja wariantów `11860:3826` zostaje na stronie.

## 2026-12-17 - Aktualności: wariant typografii kart (propozycja)
- Na stronie „3. O Nas/Aktualności” sekcja „WARIANT - typografia kart” (Figma 11876:6036) z kopiami 4 makiet (DL 11876:6037, DS 11876:6685, T 11876:7328, M 11876:7959). Oryginały bez zmian.
- Zmiany w kopiach: data→tytuł 8, tytuł→zajawka 12, zajawka→„Czytaj więcej” 20 (auto layout); „Czytaj więcej” wyrównane do dołu kart w rzędzie (najwyższa karta hug, pozostałe fill + space-between); tytuły łamane ręcznie (bez wdów i jednoliterowych spójników na końcu linii).
- Zajawka wyróżnionej aktualności bez zmian szerokości (na DL już ok. 600 px, ok. 75 znaków).
- Zrzut: /mnt/project-files/kronika-aktualnosci/Aktualnosci-wariant-typografia-wszystkie-breakpointy.png. Czeka na decyzję użytkownika.

## 2026-12-17 - Aktualności: wariant typografii kart przyjęty jako aktualny
- Użytkownik zatwierdził wariant typografii kart. Kopie przeniesione pod etykietę „AKTUALNE” jako „Aktualności - <bp> (wersja końcowa)”: DL 11876:6037, DS 11876:6685, T 11876:7328, M 11876:7959.
- Poprzednie makiety (11799:9043, 8738, 8838, 8939) w sekcji 11876:6036 „ARCHIWUM - Aktualności przed zmianą typografii kart (17.12)”. Nic nie usunięto.
- Uwaga: stare ID z wcześniejszych notatek (np. 11799:9061, 11822:3831) dotyczą teraz wersji archiwalnej.

## 2026-12-18 - Aktualności: grafika linearna w hero (jak na „8. Pomoc”)
- W „Section / Hero” makiet „wersja końcowa” (oryginał) dodana ramka „Grafika hero” z tą samą grafiką co „Hero2” na stronie Pomoc (obraz, krycie 50 %, 457×325, nad tłem, pod okruszkami; pozycja absolutna, przyklejona do prawej): DL `11908:12949` (x 923, y 7), DS `11908:12950` (x 507, y 7), Tablet `11908:12951` (x 428, y 98 - dół przycięty przez hero, jak w Pomocy).
- Mobile bez grafiki, bo na Pomocy Mobile jej nie ma (do decyzji użytkownika).
- 2026-12-18 (prośba użytkownika „popraw układ na tablet”): na Tablecie grafika zmniejszona do 340×242 (jak na Pomocy „Instrukcje obsługi” Tablet) i cała mieści się w hero: x 454 (16 px od prawej), y 90 (8 px od dołu).
- 2026-12-18: limity długości zajawki (zmierzone w Figmie, Body 3 DL 16/24, maks. 3 linie na Desktop Large): karta w siatce (427 px) **150 znaków** ze spacjami, wyróżniona aktualność (598 px) **210 znaków**. Opis strony do zadania w GitLabie: project-files `kronika-aktualnosci/opis-gitlab-aktualnosci.md`.
