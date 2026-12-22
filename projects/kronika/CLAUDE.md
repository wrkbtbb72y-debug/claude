# Kronika

<!-- Utworzone 2026-11-14 z szablonu. Pola TODO uzupełnić z użytkownikiem — nie zgadywać. -->

Zasady wspólne (praca z Framerem, definition of done) są w głównym `CLAUDE.md` repozytorium.
Ścieżki w tym pliku są względem tego folderu.

- **Framer:** https://framer.com/projects/Kronika--0h5pA6cwUCiyjVB0qFni-1oD05
  (project ID `0h5pA6cwUCiyjVB0qFni`)
- **Figma - praca na KOPII ROBOCZEJ (stała zasada użytkownika, 2026-12-01):** inni użytkownicy pliku
  KRONIKA widzą, gdy Claude w nim pracuje, a użytkownik tego nie chce. Plan Figmy (Starter/Pro) nie ma branchy.
  Dlatego:
  - **Wszystkie edycje Claude robi w kopii roboczej** w prywatnych Draftach użytkownika:
    **https://www.figma.com/design/Ny00AAfscH6AZAkTyKeqMM/KRONIKA--Copy-** (file key `Ny00AAfscH6AZAkTyKeqMM`,
    utworzona 2026-12-01; ID stron i węzłów takie jak w oryginale w dniu duplikacji).
    Kopia leży poza prywatnymi Draftami (decyzja użytkownika 2026-12-01: „na razie niech będzie tutaj”) - nie
    przypominaj o przenoszeniu, chyba że użytkownik zapyta.
    **Zawartość kopii (użytkownik przyciął ją 2026-12-01):** tylko strony „📝 NOTATKI”, „Buttons”, „- Typography”,
    „- ICONS LUCIDE” i **„1. Główna 2.0” (strona robocza)** + separatory „---”. Później doszły (2026-12-07…11): „formularz rejestracyjny” `12034:7878`, „alerty, pole formularza”
    `12098:1408` (zsynchronizowana z oryginałem 2026-12-11), „sidusis” `12104:1407` i „zarz userami” `12133:18008` (makieta „Użytkownicy - 1440” `12135:820`, 2026-12-11); „Aktualności” `12173:2` (4 warianty strony Aktualności, Desktop Large, 2026-12-15; `docs/przeniesienia.md`); „Kontakt” `12173:3` z makietami strony Kontakt (DL `12179:4`, DS `12179:2492`, T `12179:4967`, M `12179:7403`, 2026-12-14; szczegóły w `docs/przeniesienia.md`). Pozostałe strony (m.in.
    „- KOMPONENTY - nowe (robocze)”, „NAWIGACJA II”, „3. Zasoby/…”) są tylko w oryginale. Na inną stronę
    przejdziemy, gdy użytkownik ją skopiuje. Oryginał (link niżej) tylko czytamy (np. do sprawdzenia przeniesień).
  - Wyjątek tylko na wyraźną prośbę użytkownika w danej sesji (np. krótka zmiana komponentu na „Buttons”
    w oryginale, gdy przeniesienie komponentów z kopii psuje powiązania instancji).
  - **Każda zmiana w kopii → wpis w `docs/przeniesienia.md`** (data, opis, gdzie w kopii, dokąd w oryginale,
    status). **W Figmie nic nie oznaczamy** - bez sekcji „🟡 DO PRZENIESIENIA” ani innych znaczników (decyzja użytkownika
    2026-12-07: „nie oznaczaj sekcją, pamiętaj po prostu”); jedynym zapisem jest `docs/przeniesienia.md`.
  - **Na początku każdej sesji o Kronice** pokaż użytkownikowi listę pozycji „do przeniesienia”. Gdy użytkownik
    powie „przeniesione” (albo sprawdzisz odczytem oryginału, że jest), odhacz pozycję.
  - **Nową kopię robimy tylko, gdy lista jest pusta** (oryginał zmieniają inni, kopia się starzeje). Po
    zrobieniu nowej kopii podmień link wyżej i ID węzłów (kopia ma te same ID co oryginał w chwili duplikacji;
    różnice zapisuj w `docs/przeniesienia.md`).
  - Do sprawdzenia przy pierwszym przeniesieniu: czy wklejone do oryginału instancje zostają podpięte pod
    komponenty z kopii zamiast z oryginalnej strony „Buttons” (wynik zapisz tutaj).
  - ID węzłów w notatkach niżej dotyczą oryginału (i kopii w chwili duplikacji).
- **Figma (projekt graficzny, ORYGINAŁ - tylko odczyt):** https://www.figma.com/design/XvZvAuEpnnShbbxSqZoseo/KRONIKA
  — komponenty robocze na stronie „- KOMPONENTY - nowe (robocze)”, przyciski na stronie „BUTTONS”.
  2026-12-14: strony publiczne w oryginale przenumerowane na 1–8 (na prośbę użytkownika, zmiana w oryginale):
  „1. Główna 2.0”, „2. O Nas/O Portalu”, „3. O Nas/Aktualności”, „4. O Nas/Kontakt”, „5. Zasoby/Obiekty”,
  „6. Zasoby/Kolekcje”, „7. Instytucje”, „8. Pomoc”. Starsze nazwy stron w notatkach niżej mogą mieć dawne numery.
- **Figma (makiety):** https://www.figma.com/design/XvZvAuEpnnShbbxSqZoseo/KRONIKA — strona
  „1. Główna 2.0”, ramka `8867:13877` z 4 makietami Home: 1440 `7373:100781`, Desktop Primary
  1024 `7399:252`, Tablet 810 `7373:101588`, Mobile 390 `7373:102357`.
  Strona „3. Zasoby/Obiekty - TBC”: **„Lista obiektów”** — oficjalna makieta Desktop Large
  (1440): widok kafelków **„Desktop Large - Cards”** `8670:4812`, obok po prawej widok listy
  **„Desktop Large - Lista”** `8970:7119` (x 5639), dalej „audyt”. **Wyniki wyszukiwania** —
  rząd 4 makiet (y −47876): Desktop Large `8949:9184` (x 5639), Desktop Small `9173:12149`,
  Tablet `9173:15859`, Mobile `9173:16891`; pod nim **brak wyników** (y −39090): Desktop Large
  `9015:7886`, Desktop Small `9173:18307`, Tablet `9173:19085`, Mobile `9173:19850`; kopia zapasowa
  sprzed zmian 2026-11-16: „Lista obiektów - kopia zapasowa” `8911:31206` (karty odłączone
  od komponentu). **Nowe komponenty** tych makiet (wzorce) leżą w opisanej ramce
  **„Lista obiektów – nowe komponenty”** `8983:7846` na prawo od makiety wyników
  (x 10777): Przełącznik Obiekty / Kolekcje, Przełącznik widoku, Przycisk Dodaj do kolekcji
  (te trzy jako **kopie** — wzorce przeniesione na stronę BUTTONS do tabeli „Nowe przyciski”,
  sekcja „Strona: Zasoby · Lista obiektów”), Object row (wzorzec) — każdy z nagłówkiem
  i opisem; na dole notka o zmienionych „Object tile”
  i „Category label” (te zostały na swoich miejscach). Wcześniej podane pozycje x/y tych
  komponentów są nieaktualne. Stara wersja przełącznika widoku („– kwadraty (poprzednia
  wersja)” `8951:7085`) nie jest używana i została obok makiety kart.
- **Figma - archiwum (2026-12-01):** https://www.figma.com/design/hlUex4ZQTC5EI87Kqw3L4L/KRONIKA-Archiwum - tylko
  14 nieaktualnych stron (od „👇 NIEAKTUALNE👇” do „6. Pomoc - TBC”, w tym „NAWIGACJA II 2”, „4. Zasoby/Kolekcje 2”,
  „3. Zasoby/Obiekty - OLD” i strony „❌ 🚫 …”), ID węzłów jak w oryginale. W oryginale te strony **usunięte**. Przed
  usunięciem wzorce komponentów używane na aktualnych stronach przeniesione na „- KOMPONENTY - nowe (robocze)” (po prawej
  od dotychczasowej zawartości): **„Category label”** `8675:4398`, **„Badge / Status”** `4927:6298`, „Frame”
  `4963:102306`, „Navi FAQ” `2329:64` - instancje bez zmian. W archiwum instancje komponentów z usuniętych tam stron
  wyświetlają się normalnie, ale nie mają wzorców.
- **Tabela styli tekstowych (stała zasada użytkownika, 2026-12-01):** komponent „Tabela fontów — tokeny KRONIKA2”
  `10479:95423` na stronie „- Typography” (oryginał: https://www.figma.com/design/XvZvAuEpnnShbbxSqZoseo/KRONIKA?node-id=10479-95423 ;
  w kopii roboczej jej nie ma - tabela jest tylko w oryginale) opisuje style tekstowe Figmy i trafi do programistów - **ma być zawsze zgodna z ustawieniami
  styli tekstowych w Figmie**. Każda zmiana stylu tekstowego w Figmie (rozmiar, grubość, interlinia, odstęp liter, nowy
  lub usunięty styl) → odpowiednia zmiana w tabeli. **Przed każdą zmianą w tabeli zapytaj użytkownika** (powiedz, co i
  w którym wierszu chcesz zmienić). Tabelę zmieniaj w oryginale (to wyjątek od pracy na kopii).
  2026-12-01: **tabela przebudowana w stylu „B - kompaktowa zebra”** (wybór użytkownika z 3 propozycji; propozycje
  usunięte). W komponencie `10479:95423`: nagłówek „Tabela fontów” `7192:86332` + nowa ramka **„Tabela”** `10579:596`
  (auto layout): ciemny nagłówek kolumn #1E2340 (Token 300, Zastosowanie 380, Grubość 96, Interlinia 96, DL/DS/T/M po 96
  z zakresem szerokości, Podgląd 800), wiersze grup #3A3F4B (Nagłówki, Tekst, Tabele i etykiety, Uppercase, Przyciski),
  wiersze na przemian #FFFFFF / #F7F8FA, pionowe linie #E3E6EC przed Grubością, DL i Podglądem. Rozmiary zawsze liczbami:
  pogrubione #1A1A1A = ustawione, szare #B0B5BF 400 = odziedziczone; LS jako znacznik przy nazwie; podgląd ma przypisany
  styl Figmy; na dole legenda. Teksty opisów i podglądów jak w starej tabeli. Stara tabela (z ukrytymi wierszami
  „Zlikwidowany”) zostaje **ukryta** w komponencie jako „Poprzednia wersja tabeli (ukryta)” `7192:86335`.
  **Nowe / zmienione wiersze** dodawać, klonując wiersz z tej samej grupy w ramce „Tabela”.
  2026-12-01 (audyt typografii, punkty 5-7 zatwierdzone): w tabeli długie myślniki → „-”, „08:15-16:15” → „08:15–16:15”,
  „charles ross - 1994” / „Charles Ross - 1994” → „Charles Ross, 1994”; preset Framera „Body 3 - typowy 16\15” →
  „Body 3 - typowy 16/15”; etykiety kategorii na kartach („Badge”) na Tablecie i Mobile z powrotem **13 px** (usunięte
  ręczne 12 px - Framer: nadpisania w Nasze Zasoby; Figma kopia: instancje „Category label” zresetowane).
  2026-12-01: **interlinie nagłówków ujednolicone na 1.2 (120 %)** (prośba użytkownika): Figma (oryginał i kopia) style
  H1 - Nagłówek stron, H3 - Wypoczynek, H4 - Nagłówki we wszystkich 4 grupach (H2 już 1.2); Framer presety „Nagłówek
  stron”, „Wypoczynek”, „Nagłówki”, „Nagłówki podkreślone” (wszystkie sloty breakpointów). Tabela styli zaktualizowana
  (wiersze H1, H3, H4: interlinia 1.2).
  2026-12-01: **styl Body 4 Thin 2 usunięty, zastąpiony Body 4 Thin** (decyzja użytkownika; różnica była tylko 14 px na
  Tablecie i Mobile - teraz 15 px). Figma oryginał: 32 teksty przepięte na „Wszystkie breakpointy/Body 4 Thin”, 4 style
  usunięte; kopia: 1 tekst, style usunięte. Framer: 38 węzłów (z wariantami) przepiętych na preset „Body 4 Thin”
  (`HxlIJh1ij`), preset `nVkmt_N4u` usunięty (m.in. stopka „Czynna w dni robocze…” - na Mobile teraz 3 linie, Moje konto,
  Pomoc). Tabela: wiersz usunięty, zastosowania dopisane w wierszu Body 4 Thin.
  2026-12-01: **Body 4 Thin grubość 450 → 400** (decyzja użytkownika): Figma oryginał i kopia; Framer preset
  `HxlIJh1ij` był już 400 (zmienił użytkownik). Tabela zaktualizowana (400).
  2026-12-01: **H4 - Nagłówki grubość 500 → 450** (decyzja użytkownika): Figma oryginał i kopia (4 grupy); Framer preset
  „Nagłówki” był już 450 (zmienił użytkownik), „Nagłówki podkreślone” 500 → 450 dla spójności. Tabela zaktualizowana (450).
  2026-12-01: **Body 1 i Body 2 grubość 300 → 350** (decyzja użytkownika): Figma oryginał i kopia (4 grupy); Framer
  presety już 350 (zmienił użytkownik); tekst „Opis portalu” `TrlUpls2C` (odpięty od Body 1, wartości ręczne) 300 → 350
  na 4 breakpointach; w kopii Figmy teksty „Opis” w „Polskie Zbiory Cyfrowe” (bez stylu) 300 → 350. Tabela zaktualizowana (350).
  2026-12-01: **styl „Links” usunięty wszędzie** (decyzja użytkownika): wiersz z tabeli; Figma oryginał - 3 teksty
  („Regulamin”, „Zasady RODO” na „Buttons”, „Strona instytucji” w ukrytej starej tabeli) przepięte na Table Thin (te same
  parametry 400/14/1.4), styl usunięty; kopia - 2 teksty przepięte, styl usunięty; Framer - „Regulamin” i „Zasady RODO”
  w /moje-konto (Mobile) przepięte na preset „Table Thin” + kolor #173EA3, preset `EXzGGhY4d` usunięty.
  2026-12-01: tabela - wiersz Body 4 Bold: nowy opis zastosowań wg rzeczywistych użyć w Figmie (podpowiedzi
  wyszukiwania, liczba obiektów na kartach kolekcji, stepper, stany pól formularza, „Czego szukasz?”), podgląd
  „Czy chodziło Ci o?”.
  **Otwarte z audytu (do decyzji):** granica breakpointów tekstu 768 px vs strony Framera 810 px; Body 1 22 px > H4 20 px; interlinia 1 w Badge/Uppercase/Pagination; za dużo
  grubości (300-600 co 50); nieregularna skala rozmiarów; zdublowane style; nazewnictwo; brak styli formularzy, kolorów
  tekstu jako tokenów, zasad akapitu i polskich zasad łamania w dokumentacji.
  2026-12-01: letter spacing w tabeli jako szary znacznik „Letter spacing −0.02em” (tło #EEF1F6, promień 4, 14 px)
  w wierszu nazwy tokenu, zamiast różowych prostokątów (prośba użytkownika; H1, Body 6 Footer, 3× Uppercase).
  2026-12-01: usunięty wiersz „Metric” (`7198:1523`, styl usunięty); usunięta kolumna „#” (prośba użytkownika;
  komórki przesunięte w lewo, tabela węższa o 90 px - 3367 px). Porównanie tabeli ze stylami Figmy (2026-12-01) -
  różnice: H1 (interlinia 1.4) i Body 1 (grubość 300) - tabelę poprawił użytkownik; zdublowany styl „Body 6 Footer”
  poza grupami usunięty w oryginale i w kopii (nie miał użyć). Na dole tabeli dopisana sekcja **„Przyciski”**
  (`10497:592`, kopia nagłówka „Uppercase”) z wierszami (kopie wiersza „Body 4 Thin”): Button `10497:595`, Button Thin
  `10497:618`, Button Active `10497:641`, Pagination Bold `10497:664`, Pagination Thin `10497:687`, Links `10497:710`,
  Breadcrumbs `10497:733` - wartości ze styli Figmy, podgląd w danym stylu; opisy w kolumnie „Zastosowanie” napisane
  przez Claude (do sprawdzenia przez użytkownika); pod nazwą stylu nic nie dopisujemy (decyzja użytkownika).
  2026-12-01: styl Figmy **„Pagination Bold” 600 → 550** (oryginał i kopia) + wiersz w tabeli. We Framerze preset
  „Pagination Bold” (`e8mFWkna3`) też 550 (zmienił użytkownik).
  2026-12-01: **porównanie styli Figma ↔ Framer** i decyzje użytkownika: „Button Active” **500 wszędzie** (Figma oryginał
  i kopia 550 → 500, tabela 500; Framer już 500); „Table Bold” interlinia **1.4 wszędzie** (Framer `UO7WQte4E` 150 % →
  140 %; Figma i tabela już 1.4); preset Framera „Bredcrumbs” → **„Breadcrumbs”** (`FGfuPgB_w`); preset Framera
  **„Nagłówki podkreślone”** (`bvuaUfzng`) zostaje **tylko we Framerze** (bez odpowiednika w Figmie i w tabeli).
  Pozostałe style zgodne.
- **Przyciski w Figmie — zasada (użytkownik, 2026-11-16):** strona „BUTTONS” to oficjalny
  zbiór wszystkich przycisków serwisu. **Każdy nowy przycisk** powstały podczas pracy: jego
  **komponent główny (wzorzec)** umieść w tabeli **„Nowe przyciski”** (`8988:324`, w ramce
  „Buttons Kronika” `8578:129844`, na prawo od tabeli „Przyciski – przegląd” `8347:118328`),
  w sekcji strony, na której się pojawia (wiersz: opis po lewej, wzorzec w „Podglądzie”).
  Na makietach na innych stronach używaj **wyłącznie kopii (instancji)** tych komponentów.
  Styl tabeli = kopia wierszy z „Przyciski – przegląd” (nagłówek „KRONIK@ · …” #9A1C31,
  tytuł 40 px, tło #EFEFEF, wiersz kolumn #F7F8FA, wiersz sekcji 20/500, opis 14/500
  + notka 12/450 #646A74). Nowe wiersze dodawaj, klonując istniejący wiersz tej tabeli.
  **Potwierdzone 2026-11-24 (użytkownik):** każdy przycisk (także dropdown / „Dymek”, pole Select) na makietach
  ma być **instancją komponentu głównego ze strony „Buttons”** - nie zwykłą ramką, nie odłączoną kopią i nie
  instancją usuniętego lub innego komponentu. Po zmianach w komponentach na „Buttons” (np. gdy zestaw dostanie
  nowe ID) sprawdzić, czy instancje na makietach nadal wskazują na „Buttons”, i w razie potrzeby przepiąć je
  (`swapComponent` + ponowne ustawienie właściwości).
  **Wymiary z treści (użytkownik, 2026-12-09):** komponenty przycisków mają szerokość i wysokość **Hug** - instancja
  ustawiona w auto layoucie na Hug dostaje poprawne wymiary z paddingów ze „Specyfikacji przycisków” (46 px: padding 32
  po bokach; 44 px z ikoną: 16 / 4 / 12). W makietach nie nadawać instancjom stałej szerokości; wyjątek: Mobile - Fill.
  **Paddingi przycisków z tekstem i ikoną (użytkownik, 2026-12-11; zasada opisana na „Buttons” w tekście `8454:193`):**
  od strony tekstu 16, odstęp tekst-ikona 4, od strony ikony 12 (ikona po prawej: 16 / 4 / 12; po lewej: 12 / 4 / 16).
  **Nie dotyczy** przycisków o wyraźnie innych proporcjach - szerokich z treścią na środku (np. „Przycisk konta (menu
  boczne)”: Moje konto / Wyloguj się); nie zmieniać ich bez prośby. Poza zasadą zostają też (do decyzji): „Pobierz
  instrukcję PDF” (16 / 0 / 14, decyzja użytkownika 2026-12-11: nie zmieniać), przełącznik Kafelki / Lista, pola wyboru
  (Sortowanie, Wybierz jednostkę, SFR), menu główne (O nas, Zasoby) i linki tekstowe bez ramki (padding 0).
  2026-12-11 - **audyt i poprawki w ORYGINALE** (zgoda użytkownika w sesji), strona „Buttons” (bez ramki „nieaktualne”):
  ikona po lewej 14 / 4 / 18 → 12 / 4 / 16 - Edytuj, Publikuj, Cofnij publikację, Usuń, Dodaj obiekt w sekcjach
  Primary, Secondary, Disabled, „Wysokość 44 px” i w „Przyciski – przegląd” (22 ramki; ramki o stałej szerokości węższe
  o 4 px); „Przyciski dodawania” `8578:129878` (6 ramek) 16 / 8 / 18 → 12 / 4 / 16; „Zalogowany” (Anna Sobczak)
  w przeglądzie `8347:118417` 18 / 4 / 14 → 16 / 4 / 12 i szerokość Hug (146). To zwykłe ramki, nie komponenty -
  makiet nie zmieniało.
- **Breadcrumbs (okruszki) w Figmie - zasada (użytkownik, 2026-12-07):** zestaw komponentów **„Breadcrumbs”**
  `10954:1660` (oryginał, strona „Buttons”, „Specyfikacja przycisków” → „Sekcja – Breadcrumbs” → „Grupa - Komponent
  Breadcrumbs” `10954:1650`), właściwość **Tło = Jasne** `10941:44992` / **Ciemne** `10954:1652`. **Na wszystkich
  makietach okruszki = instancja tego zestawu** (nie zwykła ramka z tekstami), z treścią dopasowaną do makiety:
  właściwości tekstowe „Poziom 1-4”, przełączniki „Pokaż poziom 3” (domyślnie wł.) i „Pokaż poziom 4” (wył.).
  Styl tekstu wszystkich tekstów instancji = „Breadcrumbs” z grupy breakpointu (Duży desktop / Desktop 1024 - 15 px,
  Tablet / Mobile - 14 px). Wygląd: odstęp 8, „/” jako tekst, 400; Jasne: „KRONIK@” #656766, reszta #1A1A1A;
  Ciemne (na zdjęciu / ciemnym tle, hero): wszystko #FFFFFF.
  **Położenie (użytkownik, 2026-12-07):** okruszki zawsze **na górze swojej sekcji**. **Jasne: 20 px** od górnej
  krawędzi sekcji - sekcja zaczyna się tuż pod nawigacją (odstęp 0), a 20 px to jej padding górny (jak „Section /
  Login”). **Ciemne: 24 px** od góry sekcji hero (wzór: hero „Przeglądaj kolekcje”). Wszystkie makiety i breakpointy.
  Zestaw na stronie Buttons ma tło dzielone (góra biała, dół #222222, gradient z twardym przejściem) tylko po to, żeby
  oba warianty były widoczne - tło nie jest częścią komponentu.
  Makiety w kopii roboczej (np. rejestracja) mają jeszcze okruszki jako ramki - po przeniesieniu do oryginału podmienić.
- **Modale (2026-12-21, propozycja do akceptacji):** strona „Modale” `11969:53922` w oryginale; system opisany w `docs/modale.md`.
- **Ikony w Figmie:** wszystkie ikony w przyciskach bierz **wyłącznie** z kolekcji na stronie
  „- ICONS LUCIDE” (`31:782`, ramka „Lucide Icons” `39:784`, nazwy `lucide/<nazwa>`) —
  polecenie użytkownika, 2026-11-16.
- **Produkcja / domena:** _TODO_
- **Materiały od klienta:** _TODO (np. link do Google Drive)_
- **Język treści na stronie:** _TODO (PL / EN / oba)_
- **Termin:** _TODO_
- **Branche we Framerze:** w tym projekcie edycje AI **nie tworzą brancha** (sprawdzone
  2026-11-15, trzy razy) — zmiany idą od razu do głównej wersji (`main`), nieopublikowane.

## O projekcie (brief w skrócie)

- **Klient:** kim jest, czym się zajmuje.
- **Cel strony:** _TODO_
- **Odbiorcy:** _TODO_
- **Ton / klimat:** _TODO_

## Struktura strony

- **Home** (`augiA20Il`) — breakpointy: **Desktop Primary** `d0VxK3QJN` (1024, primary,
  1024–1439 px), **Tablet** `hzEqmNBoY` (810, 810–1023 px), **Duzy desktop** `XjMbofAH4`
  (1440, ≥1440 px), **Mobile** `YLBtCSeLh` (390, <810 px). Uwaga: primary to 1024, nie 1200.
- Sekcja „O Portalu‑section 4” (`XQ6Ofe1Rp`, w środku `About_wrapper` `tTtyi3gJx`) —
  „Otwarte zasoby nauki i kultury”, nad „Instytucje Partnerskie”. Desktop Primary, Tablet
  i Duży desktop: ilustracja „tablet i książki” (`XTasEtfqG`) po lewej + tekst „Zapewniamy
  bezpłatny dostęp…” z „Czytaj więcej” (`OJuh71bfJ`) po prawej; „Czytaj więcej” w wierszu
  tytułu (`FXesmdTxZ`) ukryte. Licznik „19mln zgromadzonych obiektów” (`uXWoz4CPW`,
  `B22SY_ZNm`) ukryty na wszystkich breakpointach. Mobile: układ jak „Aktualności-section”
  (`K4Yhx9QyY`) na Mobile — tytuł + linia, ilustracja na całą szerokość, pod nią tekst
  (odstęp 28 px) i „Czytaj więcej” (gap 20 px, wariant przycisku jak w Aktualnościach),
  odstęp tytuł–treść 32 px.
- **Kolekcje** (`TaU5NR1T7`, `/kolekcje`) — breakpointy: **Desktop Large** `yL7U5Ca6k` (primary, ≥1440),
  **Desktop Small** `wGZ1SNtqa` (1024–1439), **Tablet** `s9pVODhJU` (768–1023), **Mobile** `LPOTrtJ2n` (<768).
  Układ wg makiet Figmy „4. Zasoby/Kolekcje”, rząd aktualny (`9725:19869`, od 2026-11-22): hero (`nhd7zbaRB`,
  okruszki `MD_Oaspc6`, ramka „text” `WEiUJ9hAP` z tytułem `g84TAGEBn` „Przeglądaj kolekcje” i wyszukiwarką
  „search” `gAvqbQX8m`); wiersz pod hero `C3RRpKDkJ` (przełącznik „Obiekty / Kolekcje” `E0XHTw2QL` + ramka
  informacyjna `wa_CqtzF1` z linkiem „Zarejestruj konto” `muxmYNClL` → `/moje-konto`); „main” `zOmqRBR29`
  (nagłówek „Kolekcje publiczne” = instancja „tytuł sekcji”); „Pasek wyników” `LdQyL8mYK` (licznik, „Sortowanie”
  `LktU3No1N`, „Przełącznik widoku” `xrG4ybpUO` krycie 50 %); siatka CMS „Collections grid” `AIctD0gIv`
  (kolekcja `ieFZEvO29`; 4 / 3 / 2 / 1 kolumny, odstęp 16); „Pagination section”. Zmienna strony „Stan
  Wyszukiwania” (`RzifO176z`): 0 = przed wyszukaniem (start), 1 = po wyszukaniu (blok „Wynik wyszukiwania”
  `gX5UFBu0f` i tytuł „Pozostałe”).
- **Obiekty** (`KvesRcQtm`, `/obiekty`, 2026-12-21) - zbudowana z makiet Figmy „Lista obiektów” Cards (ramka `11969:52877`: DL `8670:4812`,
  DS `9044:8436`, T `9044:10606`, M `9044:12750`; widok przed wyszukaniem) jako kopia /kolekcje, z ustaleniami Framera (paddingi 72/60/32/16,
  hero 380, H1 „Nagłówek stron”). Breakpointy: **Desktop Large** `EmLPHDfxc` (primary), **Desktop Small** `mMNvTCCbn`, **Tablet** `QSKqbZEXI`,
  **Mobile** `P9MPa2HeN`. Hero: okruszki „KRONIK@ / Zasoby / Obiekty”, „Przeglądaj obiekty”, wyszukiwarka „Wyszukaj z ponad 19 milionów zbiorów”
  (bez pola sortowania z /kolekcje). Przełącznik `EMZG5f92N`: aktywne „Obiekty” `vYBne7EZI`, „Kolekcje” `Y1iY0emox` → `/kolekcje` (na /kolekcje
  zakładka „Obiekty” `ocd7iSu0F` → `/obiekty`). Baner „Zarejestruj konto” ukryty (brak w makiecie). „tytuł sekcji” `MqysXmxml` „Lista obiektów”,
  pod nim „Filtry” `K97EJqU79` (siatka 5 / 5 / 3 / 2 kolumny, odstęp 8; pola Kategoria, Instytucja, Autor, Data publikacji, Więcej - tylko wizualne:
  etykieta Uppercase S #1A1A1A, wartość Button Thin, ikona Chevron Down, białe tło, ramka 1 px #E5E5E5). Pasek wyników „16 683 572 obiektów”.
  Siatka CMS „Objects grid” `IahXDPJof` (4 / 3 / 2 / 1 kolumny, odstęp 16), karta „Object tile” `eYk2fIxEx` jak w Figmie: zdjęcie 3:2, etykieta
  kategorii (preset Badge, kolor tła z CMS), „Przycisk Dodaj do kolekcji” `l7zOX8ZyX`, tytuł „Nagłówki” (h3), autor Body 4 Thin, kreska, instytucja
  z ikoną Landmark (Table Thin). Karty bez linku (brak strony obiektu). Paginacja = komponent „Pagination section” (jak /kolekcje).
- **Kolekcja CMS „Obiekty”** (`zk221QK6b`): Tytuł, Slug, Autor, Kategoria (wielkimi literami w treści), Kolor kategorii (Sztuki wizualne
  rgb(242,239,225), Film rgb(195,217,230), Tekst rgb(214,218,223)), Instytucja, Zdjęcie (z alt). 12 obiektów z makiety, w kolejności makiety;
  zdjęcia = te same pliki co okładki kolekcji; instytucja wszędzie „Muzeum Wojska Polskiego” (jak w makiecie - placeholder).
- **Formularz rejestracyjny - krok 1** (`kkxZgyyC9`, `/form-rejestracyjny`, szkic/draft) - przeniesiony z Figmy
  2026-12-07 (makiety oryginału: DL `10925:72022`, DS `10925:72442`, Tablet `10925:72532`, Mobile `10925:72622`).
  Breakpointy: **Desktop Large** `guf2H9ij8` (primary, ≥1440), **Desktop Small** `aaGOxvvO_` (1024-1439), **Tablet**
  `gdb5X2Sxj` (810-1023), **Mobile** `H5_cuACY1` (<810). Układ: „Pasek gov.pl” `rCydBXRcm` + „Navi” `qeZLWlYhT` (White BG)
  → sekcja „Section / Rejestracja” `ZueiB1EIv` (tło #F6F6F6) z ramką „Rejestracja / zawartość” `uv_YmIBsz` (maks. 1720,
  padding 20/60/140/60, DS 36/140, T 16/120, M 16/100; odstęp nagłówek → treść 60/60/48/40) → „Footer desktop” `h3nZgxbBo`.
  „Nagłówek strony” `vpu0Dxyq1` (odstęp 80, T/M 60): okruszki „Strona główna / Rejestracja” (preset Breadcrumbs, link „/”
  z nowym presetem linku **„Breadcrumbs link”** `BmDFMKITm`: #656766, hover #1A1A1A + podkreślenie) + instancja „tytuł sekcji”
  `Kphr6TQjb` („Zarejestruj się”, bez „Zobacz wszystkie”; wariant 1440 / Tablet / Phone). „Treść” `MmxFp3nPG` (poziomo,
  odstęp 80/48; T/M pionowo 40/32): „Kroki rejestracji” `Zl6mhefzb` (320 / 260 / pełna szerokość; stepper pionowy na
  wszystkich breakpointach) i karta „Formularz” `bxnxy5NBH` (biała, ramka 1 px #1A1A1A 20 %, padding 64/48/40/24, odstęp
  56/48/48/40): grupy „Dane osobowe” / „Dane kontaktowe” (śródtytuł H3 = preset „Wypoczynek” + kreska 1 px #1A1A1A,
  „* Pole obowiązkowe” Body 6 Footer), pola 2 kolumny (na Mobile 1 kolumna, „Pusta kolumna” ukryta), zgody (checkboksy
  20 px), przyciski. **Pola i checkboksy to ramki (makieta), nie działające pola formularza** - jak w /moje-konto.
  Etykiety Table Bold, pole 48 px (ramka #E5E5E5, placeholder Button Thin #656766), ikony Lucide („Info”, „Eye Off”).
  Linki „Zaloguj się”, „Regulaminem”, „zasady RODO” → `/moje-konto` (tymczasowo, jak inne linki logowania; brak stron
  logowania / regulaminu / RODO), preset „In-body Link”.
- **Aktualności** (`SeyISiW2H`, `/aktualnosci`) - przeniesione z Figmy 2026-12-16 (makiety „AKTUALNE”: DL `12264:7383`,
  DS `12265:7968`, Tablet `12265:8657`, Mobile `12265:9319`). Kopia układu „O portalu”. Breakpointy: **Desktop Large**
  `WnrAdN_6l` (primary, ≥1440), **Desktop Small** `fvGRKZA8W`, **Tablet** `uueEygk6C` (768-1023), **Mobile** `prTjTNGAc`.
  Hero (tło z Figmy, okruszki „KRONIK@ / Aktualności”) → „Section / Aktualności” `hXedRHcf2` („tytuł sekcji” „Najnowsze
  aktualności”, odstęp do treści 40/40/36/32, padding 60/36/16/16) → „Aktualności / treść” `aes0izvJS`: lista CMS
  „Wyróżniona aktualność” `yKdV2aNhe` (1 wpis, najnowszy; DL/DS zdjęcie obok tekstu, T/M nad tekstem; kreska 1 px
  #1A1A1A 20 %), siatka CMS „Siatka aktualności” `ouOiy9vHX` (od 2. wpisu; 3/3/2/1 kolumny, odstępy 60×20 / T 48×16 /
  M 40), „Zobacz więcej” `dxFfjpLJs` (kreska + 40 + Przycisk CTA Secondary, na Mobile Fill). „Zobacz więcej” na razie
  bez akcji (po wyróżnionym jest tylko 6 wpisów, wszystkie widoczne).
- **Kolekcja CMS „Aktualności”** (`K89nhV_N5`): Tytuł, Slug, Kategoria (tekst, wielkie litery robi preset), Data
  (data, wyświetlana jako dd.mm.rrrr), Zajawka, Zdjęcie (z alt). 7 wpisów z makiety. Sortowanie po dacie malejąco.
- **Aktualność - strona wpisu** (`c6TLSg9xy`, `/aktualnosci/:K89nhV_N5`): hero z tytułem wpisu, okruszek „Aktualności”
  → `/aktualnosci` (preset Link White), „Artykuł” `B1cJXRGhe` (maks. 870: kategoria · data, zdjęcie, zajawka) i przycisk
  „Wróć do aktualności” (ramka z linkiem `OkEYhiJQ0`). Makiety strony wpisu w Figmie nie ma - układ roboczy Claude.
- Nowy preset linku **„In-body Link + hover”** `nff77b6iB` (jak In-body Link + hover #193680) - linki „Czytaj więcej”.
- **Komponent „Przycisk CTA 46 px”** (`bT8q02SAV`, Framer, 2026-12-07; odpowiednik Figmy `10090:448`): warianty
  **Primary** `FSVM0NTh_` (#1A1A1A, tekst biały) i **Secondary** `X7KKMspUI` (białe, ramka 1 px #1A1A1A) + hover
  (Primary #333333, Secondary #F6F6F6 - kolory hover dobrane przez Claude, do akceptacji); 46 px, padding 0/32
  (Figma od 2026-12-09: Hug, padding 15,5/32 - instancje bez stałej szerokości, poza Mobile),
  preset Button, właściwość tekstowa „Etykieta” (`ajNnhJcjL`). Użyty na rejestracji („Anuluj” / „Dalej”, 200 px;
  na Mobile po połowie szerokości).
- Presety tekstu są responsywne (sloty `medium` ≥1024, `small` ≥768): np. „Nazwy sekcji”
  `onFkvs54B` 28→26 px, „Body 1 - tekst długi L” `qho9AhWr_` 20→18 px na tablecie.

## Stałe zasady projektowe (Figma)

- **Ogonki liter nie mogą być przycinane (stała zasada użytkownika, 2026-12-09; zasada ogólna w głównym `CLAUDE.md`):** ramka z tekstem nie może mieć włączonego
  „Clip content”, jeśli dolne ogonki (ę, j, y, p, g) wychodzą poza nią. Dotyczy zwłaszcza komponentu „Link” (styl Button Thin,
  interlinia 15 px przy 15 px - ogonki wystają ok. 2 px poniżej ramki tekstu). Przy nowych ramkach z tekstem wyłączać przycinanie
  albo dać tekstowi interlinię ≥ 120 %; po zmianie sprawdzać screenshotem w powiększeniu.
- **Zawsze 4 breakpointy (stała zasada użytkownika, 2026-11-26):** każdą makietę w tym projekcie robimy
  w czterech wersjach - **Desktop Large (1440)**, **Desktop Small (1024)**, **Tablet (810)** i **Mobile (390)**.
  Gdy użytkownik da makietę jednego breakpointu, pozostałe robimy jako kopie obok (w rzędzie na prawo, w kolejności DL, DS, Tablet, Mobile, wyrównane do góry,
  **odstęp 48 px** - stała zasada użytkownika 2026-12-07, wcześniej 100)
  z wariantami komponentów danego breakpointu („Podwójna nawigacja” Breakpoint, „Footer desktop” Property 1,
  „Section heading” Property 1), stylami tekstu z grupy breakpointu („Desktop 1024–1439” / „Tablet 768–1023” /
  „Mobile ≤767”).
- **Paddingi boczne - zawsze (stała zasada użytkownika, 2026-11-26):** Desktop Large **60 px**, Desktop Small
  **36 px**, Tablet **24 px** (zmiana 2026-12-18, zasada użytkownika: „tablet niech ma na wszystkich stronach 24px padding
  boczny”; wcześniej 16), Mobile **16 px** (lewy i prawy, w każdej sekcji z treścią na każdej makiecie i stronie Framera). **Framer od 2026-12-21: 72 / 60 / 32 / 16** (DL / DS / T / M, decyzja użytkownika); Figma jeszcze nie dostosowana.
  Starsze makiety i strony z Tabletem 16 px trzeba będzie przestawić (jeszcze nie zrobione).
- **Siatka kolumn - zawsze (stała zasada użytkownika, 2026-12-07):** szerokości elementów układamy na siatce:
  Desktop Large **12 kolumn**, odstęp **20**, margines 60 (kolumna 91,67 px w treści 1320); Desktop Small **12 kolumn**,
  odstęp **20**, margines 36 (kolumna 61 px w treści 952); Tablet **8 kolumn**, odstęp **16**, margines **24** (od 2026-12-18; kolumna 81,25 px w treści 762); Mobile
  **4 kolumny**, odstęp **16**, margines 16. Style siatek w Figmie (oryginał): „Siatka/Desktop Large - 12 kolumn”,
  „Siatka/Desktop Small - 12 kolumn”, „Siatka/Tablet - 8 kolumn”, „Siatka/Mobile - 4 kolumny” - przypisywać do ramki
  makiety (kolor kolumn czerwony, krycie 2 % - zmiany użytkownika: 8 → 4 % 2026-12-07, 4 → 2 % 2026-12-08). Szerokość elementu = n kolumn + (n − 1) odstępów (np. DL 3 kolumny = 315, DS 3 kolumny = 223, DS 4 = 304).
  **Układ „nawigacja boczna + treść”** (np. stepper rejestracji): nawigacja **3 kolumny**, treść **9 kolumn**, między
  nimi zwykły odstęp siatki **20** (DL 315 / 20 / 985; DS 223 / 20 / 709); ramka nawigacji bez prawego paddingu,
  elementy w środku Fill; na Tablecie i Mobile nawigacja nad treścią, treść na całą szerokość. (2026-12-07 sprawdzone
  po kolei 3 + 1 pusta + 8, 3 + 9, 4 + 8 z zawartością na 3 kolumny - ostatecznie użytkownik: **3 + 9**.)
  **Starsze makiety z odstępem 16 na desktopach (2026-12-17, do decyzji):** siatki kafelków na „5. Zasoby/Obiekty” i
  „6. Zasoby/Kolekcje” mają odstęp 16 (kafelki DL 318, DS 307). Warianty z odstępem 20 (kafelki DL 315, DS 304) są w oryginale
  w sekcjach „WARIANT - odstęp siatki 20 px (desktop)” na prawo od makiet: Obiekty `11813:22183`, Kolekcje `11813:28091`
  (kopie DL/DS widoku przed wyszukaniem i wyników; oryginalne makiety bez zmian).
- **Odstęp ostatniej sekcji od stopki - zawsze (stała zasada użytkownika, 2026-11-26):** od dolnej krawędzi treści
  ostatniej sekcji strony do stopki: Desktop Large **140 px**, Desktop Small **140 px**, Tablet **120 px**,
  Mobile **100 px** (w makietach = dolny padding ostatniej sekcji, stopka bez odstępu nad sobą).
- **Okruszki (breadcrumbs) - zawsze (stała zasada użytkownika, 2026-12-07):** na górze swojej sekcji, jako instancja
  zestawu „Breadcrumbs” `10954:1660`, na wszystkich makietach i breakpointach. Odstęp górnej krawędzi okruszków od
  górnej krawędzi sekcji: **Tło=Jasne - 20 px** (sekcja tuż pod nawigacją, odstęp 0; 20 px = padding górny sekcji),
  **Tło=Ciemne (na zdjęciu / ciemnym tle, hero) - 24 px**. Szczegóły komponentu: zasada „Breadcrumbs (okruszki)
  w Figmie” wyżej.
- **Odstęp okruszków od nagłówka strony - zawsze (stała zasada użytkownika, 2026-12-07):** od dolnej krawędzi
  okruszków do górnej krawędzi nagłówka (tytuł strony lub tytuł sekcji z kreską pod spodem, np. „Nagłówek” na
  logowaniu `10249:39769`): Desktop Large i Desktop Small **80 px**, Tablet i Mobile **60 px** (w makietach = odstęp
  auto layoutu między okruszkami a nagłówkiem). Zastępuje wcześniejsze 48 px na Mobile.
- **Odstęp kreski „Section heading” od treści pod nią - zawsze (stała zasada użytkownika, 2026-12-07):** od kreski
  pod tytułem sekcji / strony do górnej krawędzi następnego elementu: Desktop Large i Desktop Small **40 px**, Tablet
  **36 px**, Mobile **32 px** (w makietach = odstęp auto layoutu po „Section heading”, a gdy nagłówek kończy sekcję -
  dolny padding tej sekcji).
  **To samo pod „Section subheading”** (użytkownik, 2026-12-07): kreska śródtytułu → następny element 40 / 40 / 36 / 32.
- **Odstęp nad przyciskiem - zawsze 40 px (stała zasada użytkownika, 2026-12-07):** między dowolnym elementem (tekst,
  lista, link, pola, kreska) a przyciskiem pod nim **40 px** na wszystkich breakpointach.
- **Nagłówek strony / sekcji z kreską - zawsze instancja (stała zasada użytkownika, 2026-12-07):** każdy tytuł strony
  lub sekcji z kreską pod spodem (wzór: „Wybierz sposób logowania” na logowaniu `10249:39769`) = **instancja zestawu
  „Section heading”** `3350:38625` (strona „- KOMPONENTY - nowe (robocze)”), nigdy ręczna ramka tekst + linia. Wariant
  „Property 1” wg breakpointu (Desktop Large `3350:38624` / Desktop Small `3350:38637` / Tablet `3350:38626` / Mobile
  `3350:38634`), szerokość Fill, treść = tytuł makiety (nadpisanie tekstu „Heading / …”); opcjonalnie „Link tekstowy”
  („Zobacz wszystkie”) i „Strzałki”. Styl tytułu z komponentu (H2 - Nazwy sekcji danego breakpointu).
  **Nagłówek drugiego rzędu (śródtytuł z kreską)** = zestaw **„Section subheading”** `11016:20254` (ta sama strona,
  pod „Section heading”; użytkownik, 2026-12-07): kopia budowy „Section heading” (link tekstowy / strzałki, odstęp 8,
  kreska), tytuł w stylu **„H3 - Wypoczynek”** breakpointu (22 / 22 / 20 / 18 px); warianty DL `11016:20255`, DS
  `11016:20263`, Tablet `11016:20271`, Mobile `11016:20279`.

- **Stan Disabled / nieaktywny przycisku = krycie 50 %** całego elementu (bez zmiany kolorów).
  Dotyczy wszystkich przycisków, także przełączników (np. „Przełącznik widoku” Kafelki / Lista).
  Zmiana z 40 % na 50 % — decyzja użytkownika 2026-11-22 (wcześniej 40 %, potwierdzone 2026-11-17 i 2026-11-20).

- **Kolory tekstu (Framer, od 2026-11-24, decyzja użytkownika):** tylko dwa neutralne kolory tekstu na jasnym tle -
  **ciemny #1A1A1A** (`rgb(26, 26, 26)`) i **szary #656766** (`rgb(101, 103, 102)`). Nowe teksty i presety tylko
  w tych kolorach (plus biały na ciemnym tle i kolory akcentów: niebieskie linki, czerwony / zielony w akcjach).
- **Niebieskie przyciski tekstowe = #173EA3 (decyzja użytkownika, 2026-12-01):** wszystkie przyciski i linki
  złożone tylko z tekstu i ikony (bez tła i bez ramki), które są niebieskie, mają tekst i ikonę **#173EA3** - w Figmie
  i we Framerze. Zmienione 2026-12-01: Framer - teksty i ikony w odcieniach #0052A5, #064F99, #2248A5, #234FBF → #173EA3
  (m.in. stopka „zobacz na mapie” + ikona, „Przycisk tekstowy” / „Strona instytucji”, „In-body link z strzałką v2”,
  „Zaloguj się lub zarejestruj”, „Strona obiektu”, „Regulamin / Zasady RODO”, „40 / 60” w paginacji), preset tekstu
  „Links” (`EXzGGhY4d`) i styl linku „In-body Link” → #173EA3. Figma (oryginał): komponenty „Link” `7110:79296`,
  „Przycisk Dodaj do kolekcji / Styl=Bez ramki” `8975:7830`, „Footer desktop” (link + ikona) oraz nadpisania w kopiach
  na stronach Buttons, Panel logowania, O Portalu, Instytucje, Kolekcje, Moje konto, Zarządzanie obiektami, linki
  i tertiary, KOMPONENTY, NAWIGACJA I (ok. 130 tekstów, 15 ikon); kopia robocza - teksty linków na „1. Główna 2.0”
  i „Buttons”. **Nie zmieniano:** elementy z tłem lub ramką (paginacja #193680, „Dodaj do kolekcji” w ramce, przyciski
  Secondary), stany hover (np. „Tabela - domyślny i hover / Hover” #1B3B8A), logotypy i ikony gov.pl.
- **Linki „Czytaj więcej” / „Zobacz wszystkie” (od 2026-11-24, decyzja użytkownika): kolor #173EA3**
  (`rgb(23, 62, 163)`; najpierw było #234FBF, użytkownik zmienił na #173EA3). Komponent „Przycisk tekstowy” (`n3Zd34m52`) ma kolor tekstu podpięty pod właściwość
  „Color 3” (`dppKln7gC`, domyślnie #1A1A1A) - w instancjach ustawiamy kolor: „Czytaj więcej” / „Zobacz
  wszystkie” = #173EA3, „Strona instytucji” = #1A1A1A. „Zobacz wszystkie” w komponencie „tytuł sekcji”
  (`Ry_ugVwNR` + warianty) ma #173EA3 wpisany w tekst. Wariant hover „Mobile” zostaje z tokenem „Kronika Blue Hover”.
- **Strony-nagłówki kategorii w panelu „Pages” (decyzja użytkownika, 2026-12-09):** Figma nie pozwala stylować
  nazw stron, więc nagłówek = kreska „▍” + pogrubione litery Unicode (Mathematical Sans-Serif Bold, U+1D5D4…;
  „Ó” = pogrubione O + U+0301, „Ł” zostaje zwykłe - brak pogrubionego odpowiednika). Pierwsza: oryginał
  `10925:60649` „▍𝗦𝗧𝗥𝗢𝗡𝗬 𝗣𝗨𝗕𝗟𝗜𝗖𝗭𝗡𝗘 𝗚Ł𝗢́𝗪𝗡𝗘 - 𝗖𝗜𝗘𝗠𝗡𝗬 𝗛𝗘𝗔𝗗𝗘𝗥” (zmiana w oryginale na prośbę użytkownika).
  Druga: `11257:59176` „▍𝗦𝗧𝗥𝗢𝗡𝗬 𝗣𝗨𝗕𝗟𝗜𝗖𝗭𝗡𝗘 𝗣𝗢𝗕𝗢𝗖𝗭𝗡𝗘” (było „STRONY PUBLICZNE poboczne”, ujednolicone do
  wersalików). Wada: wyszukiwarka stron nie znajdzie ich po zwykłym tekście.

## Ustalenia i decyzje

- 2026-12-21 - Nowa strona /obiekty we Framerze z makiet Figmy (prośba użytkownika: według makiet, ale z ustaleniami Framera - paddingi, wysokość ciemnego headera itd.). Odstępy pionowe jak na /kolekcje (np. nagłówek sekcji → wyniki 80), nie z Figmy. Strona nieopublikowana, zmiany od razu w `main`.
- 2026-12-21 - Usunięte strony robocze wariantów hero /robocze-hero-a … -g (prośba użytkownika). „Home - obecna wersja” (/home-obecna-wersja) zostaje.
- 2026-12-21 (później) - Cofnięcie wspólnego stylu: nowy preset „Podtytuł hero” (TYbcJx9s3, 20 / 18 / 17 / 16 px, 350, interlinia 150 %) tylko dla podtytułu na Home (FRR2WSVjj). „Body 2 - pod H1” (gHM2ei7YH) przywrócony do 18 / 18 / 16 / 16 px na podstronach. Powód: na podstronach 20 px było za duże (decyzja użytkownika). Warianty robocze A-G zostają na „Body 2 - pod H1”.
- 2026-12-21 - Hero Home: „H1_text wrapper” i „Search_group” w jednym stacku „Treść hero” (suWQAHq2I, gap 120 / 120 / 96 / 80 px DL / DS / T / M), wyśrodkowanym w pionie w Search_section (od dolnej krawędzi nawigacji do dołu hero). Zastępuje zasadę odstępów 1 : 1 : 1,5 (spacery usunięte). Etykieta nad wyszukiwarką ukryta na wszystkich breakpointach.
- 2026-12-21 - Styl tekstu „Body 2 - pod H1” (Framer, gHM2ei7YH) zmieniony na 20 / 18 / 17 / 16 px (DL / DS / T / M), interlinia 150 % bez zmian. Decyzja użytkownika: jeden styl we wszystkich ok. 20 miejscach (nagłówki podstron, Home, warianty robocze), bez nowego presetu. Figma bez zmian.
- **2026-12-21 - Framer: paddingi boczne 72 / 60 / 32 / 16 (DL / DS / T / M) na wszystkich stronach** (decyzja użytkownika po próbie na Home i /kolekcje; Figma bez zmian, dopóki użytkownik nie poprosi). Zmienione sekcje (lewy/prawy padding we wszystkich breakpointach): /o-portalu `MLvQTY5XU`, `HxnHSX2vO`, `IoaTRC3uh`, `Mm3xRNzW0` + okruszki `xh7BKapsl` (left); /instytucje `iNhNTcDyx`, `gyk6ukAKi`; /moje-konto `yNyxbg9sI`, `wKPBcDlZi`; /zarządzanie-obiektami `gHychkJq3`, `cX0wwa0nZ`, `HCvJ23zu1`, `XHL_WnzXA`; usuwanie konta `SxxbKSLnd`, `SVfa6T4IN`; /pomoc `U81EgqIMR`, `OURbMmZc5`; filmy `XQmRRu2_7`, `TSsiqpJa_`; instrukcje `pyaWtHqau`, `mUf1Gyav8`; /form-rejestracyjny `uv_YmIBsz`; /aktualnosci `EVNXD15V0`, `hXedRHcf2` + okruszki `VI323oh4P`; wpis `aHjJ9eOC9`, `eyw5x_p3J` + okruszki `xY4TNZ641`. Nawigacja „Navi” i stopka na Tablecie 32 (DL/DS nawigacji zostają 60/36 - jak było na Home). /instytucje: rzędy przycisków w kartach („Actions”, 19 szt.) width 1fr + zawijanie, odstęp 12/28, bez przycinania - „Strona instytucji” przechodzi pod „Zobacz zbiory”, gdy brak miejsca. Stopka Tablet: rząd logotypów `gvDBM3OS3pt3eiuOtW` rozkład space-between (logo „MC” było ucięte przy 768). Robocze kopie stron usunięte. Znane, niezmienione: na /instytucje Desktop Small nawigacja ma wariant „Desktop Large White BG” (przycisk „Zaloguj się” dochodzi do krawędzi przy 1024).
- **2026-12-21 - „Wyszukiwanie zaawansowane” wyrównane do lewej** (prośba użytkownika): wrapper paska i linku `cr661aJmZ` ma stackAlignment start na wszystkich breakpointach (na Desktop Small/Tablet/Mobile był center, link wychodził wyśrodkowany).
- **2026-12-21 - Miganie paska przy zmianie breakpointu (Framer).** Wszystkie warianty Navi mają przejście spring 0,4 s, więc przy zmianie breakpointu (np. Desktop Large -> Desktop Small) pasek animował się między wariantami i napisy przez chwilę „przelewały się” w stronę logo. Poprawka w `NaviScrollReveal.tsx`: `withScrollVariant` (Home) ma `props.variant` w kluczu, a nowy override `withInstantBreakpoint` (klucz = wariant) jest ustawiony na wszystkich instancjach Navi bez override'u (podstrony). Zmiana breakpointu podmienia pasek od razu; wewnętrzne animacje (otwieranie menu) bez zmian. Nowe instancje Navi: ustawić `withInstantBreakpoint` (albo `withScrollVariant` na Home).

- **2026-12-21 - PRÓBA (Framer): nawigacja i stopka na Tablecie 32 px** (zgoda użytkownika). Komponent „Navi” `SWJhT9Gb9` warianty Tablet (`dbGnM2M7a`, `fdtc6rXLK`, `yHoVeIVZ5`, `AAZsnJMBM`) i „Footer desktop” `C2z0HEoS0` wariant Tablet `gvDBM3OS3`: 24 → 32. Kreska pod nawigacją na Home (Tablet) wróciła do 0/4. Zmiana jest globalna: na Tablecie logo/stopka zgadzają się z treścią tylko na Home i /kolekcje (32); pozostałe strony mają treść 24 (/o-portalu, /instytucje, /moje-konto, /zarządzanie-obiektami, /pomoc/filmy-instruktazowe, /pomoc/instrukcje, usuwanie konta) albo 16/24 (/pomoc, /aktualnosci i wpis, /form-rejestracyjny).
- **2026-12-21 - Większe odstępy między linkami w nawigacji (tylko Framer, decyzja użytkownika).** Widoczna przerwa między napisami O NAS / ZASOBY / INSTYTUCJE / POMOC: Desktop Large 32 px, Desktop Small 28 px (było ok. 23-26 px). Figma celowo bez zmian - tu Framer odbiega od makiety. Realizacja w Navi: linki siedzą w dwóch stosach (`q2GapG2v8` = O NAS, ZASOBY, INSTYTUCJE; `EWfMoUp8s` = ta grupa + POMOC), a strzałki dropdownów dokładają własne światło, więc gapy są różne, żeby przerwy wyszły równe: DL `q2GapG2v8` 6 px / `EWfMoUp8s` 9 px, DS 2 px / 5 px; Tablet i Mobile 0 (linki tam ukryte). Sprawdzone pikselowo: 32/32/32 i 28/28/28.

- **2026-12-21 - PRÓBA (Framer): paddingi boczne 72 / 60 / 32 / 16 (DL / DS / T / M) na Home i /kolekcje** (prośba użytkownika; Tablet 32 to test, stała zasada w CLAUDE.md nadal 24). Home Tablet: sekcje `RH_NmA3yK`, `K4Yhx9QyY`, `HeiDxdDYL`, `iIiDAKgru`, `OWTaE_RTm`, `jMzOO2AMF`, `dcEZNYV1I`, `XQ6Ofe1Rp`, `U1Fxkv3fn` → 32 (wcześniej mieszane 16/24/36), lewy padding `ZAUTjaZd2` i `y9pabiZMI` → 32, link `WLBy6NnXY` left 32, kreska pod nawigacją `zjhZAk_iv` Tablet left/right 0/4 → -8/-4 (żeby dalej trzymała się paska). DL/DS na Home już były 72/60. /kolekcje: `TO6NnIH3K`, `lNQ_e1F87`, `C3RRpKDkJ`, `zOmqRBR29` → 72/60/32/16 (Mobile „inside” było 12); na DS min. szerokość kolumn siatki `AIctD0gIv` i `HbosYAMh6` 300 → 0 (inaczej siatka wychodziła za margines). Nawigacja i stopka (komponenty) bez zmian, więc na Tablecie treść jest 8 px dalej od krawędzi niż logo (24). Bez publikacji.
- **2026-12-21 - Limit środkowego odstępu w hero Home** (zgoda użytkownika): „Odstęp środkowy” `x2eUUlxIg` (1fr) ma maxHeight 120 px na Desktop Large i Small, 96 px na Tablecie, 80 px na Mobile. Nadwyżka przechodzi na odstęp górny i dolny (1 : 1,5). Na wysokich oknach nagłówek przysuwa się do wyszukiwarki; na niskich bez zmian.
- **2026-12-21 - Analiza: paddingi boczne z Home (72 / 60 / 24 / 16) na podstronach (bez zmian na stronach).** Szerokość kafelków DS 1024 spada o ok. 16 px (np. 307 → 291), DL o 6-8 px, Tablet o 8 px; liczba kolumn bez zmian. Problemy przy DS 60 px: /kolekcje „Collections grid” `AIctD0gIv` ma 3 kolumny z min. szerokością 300 px, więc przy 1024-1051 px siatka wychodzi za prawy margines (trzeba zdjąć min. 300 albo dać min. ok. 280); /instytucje drugi przycisk w karcie („Strona instytucji”) już teraz ucięty, po zmianie bardziej. Tablet na Home jest niespójny (sekcje 16 / 24 / 36 px), a /kolekcje i /aktualnosci (sekcja treści) mają na Tablecie 16 zamiast 24. Robocze kopie (draft) do podglądu: `/robocze-paddingi-kolekcje` `bXYxtAeDa`, `/robocze-paddingi-aktualnosci` `HTBXDM2WB`, `/robocze-paddingi-instytucje` `g9n0Xi23Q` - do usunięcia po decyzji.
- **2026-12-21 - Preset „Nagłówek stron” (`xWRm1h_av`, H1 szarych nagłówków podstron) uproszczony: 38 / 38 / 34 / 30 px** (≥1440 / ≥1024 / ≥768 / mniej; wcześniej 38 / 36 / 34 / 30; decyzja użytkownika). Zmienił się tylko slot `medium` (Desktop Small 36 → 38). Łamanie sprawdzone screenshotami (kolekcje, aktualności, instytucje, najdłuższy tytuł wpisu aktualności na DS i Mobile): bez dzielenia słów, więc Mobile zostaje 30 px (opcja 28 px niepotrzebna). Zmiana od razu w `main`, nieopublikowana. Figma: styl „H1 - Nagłówek stron” w grupie Desktop 1024 nadal 36 px i tabela fontów - do aktualizacji po zgodzie użytkownika.
- **2026-12-21 - Kreska pod nawigacją na Home wyrównana do treści paska (Framer).** „Kreska pod nawigacją” (`zjhZAk_iv`, w hero Home) brała szerokość z kontenera hero, który ma inne marginesy niż pasek. Ustawione przypięcia lewo/prawo, tak żeby zaczynała się przy lewej krawędzi logo i kończyła przy prawej krawędzi „Zaloguj się”/hamburgera: Duży desktop -8/-8 px, Desktop Small -24/-20 px, Tablet 0/4 px, Mobile 0/4 px. Sprawdzone pikselowo: 64-1376, 36-984, 24-782, 16-370. Hero i pasek mają tę samą maksymalną szerokość na każdym breakpoincie (1720 / 1872), więc wyrównanie trzyma się też na szerszych ekranach. Uwaga: przy zmianie marginesów paska albo hero trzeba poprawić te przypięcia.

- **2026-12-21 - Nazwy breakpointów: „Desktop Large” i „Desktop Small”** (prośba użytkownika). Na Home (`XjMbofAH4` „Duzy desktop” → Desktop Large, `d0VxK3QJN` „Desktop Primary” → Desktop Small) i na `/home-obecna-wersja` (`Xn1_e9yTN`, `RFw8jdd7v`). Reszta stron już miała te nazwy; Tablet/Mobile bez zmian. Strony robocze mają jeden breakpoint „Desktop” (bez zmian). W dokumentach „DL/DS” nadal oznaczają Desktop Large/Small.
- **2026-12-21 - Zasada pionowego układu hero Home: odstępy 1 : 1 : 1,5** (prośba użytkownika: nagłówek niżej, wyszukiwarka mniej więcej w tym samym miejscu, wszystko według zasady). Wolne miejsce w ciemnym tle pod nawigacją dzieli się na odstęp nad nagłówkiem (1fr), odstęp między tekstem a wyszukiwarką (1fr) i odstęp pod wyszukiwarką (1,5fr). `Search_section` `KM9YQPE6j`: padding-top = dół Navi (DL 158, DS/T 152, M 140), gap 0, dzieci: „Odstęp górny (1fr)” `wh93N7W9N`, `GBODUX4te`, „Odstęp środkowy (1fr)” `x2eUUlxIg`, `Search_group` (height auto), „Odstęp dolny (1,5fr)” `ZiF1_KOyf`. Zastępuje wcześniejsze „nagłówek 48 px pod nawigacją + wyszukiwarka wyśrodkowana pod podtytułem”.
- **2026-12-21 - Zasada szerokości paska wyszukiwarki w hero Home** (wybór użytkownika): na desktopach 8 z 12 kolumn (66,67 % kolumny treści) z max-width 680 px. Wrapper `cr661aJmZ`: DL i DS width 66.67 %, maxWidth 680 px (wynik: DL 680 px, bo 8/12 to 864; DS ok. 603 px). Tablet bez zmian 75 % (ok. 572 px; 8/12 ucinałoby placeholder), Mobile 100 %.
- **2026-12-21 - Nagłówek hero „Odkryj nasze zbiory” na wszystkich breakpointach Home** (prośba użytkownika). H1 `HSEELVM2q` (DS/T/M, DL już miał) - tekst zmieniony, maxWidth usunięty (mieści się w jednej linii). To samo w roboczych wariantach C i F.
- **2026-12-21 - Pasek gov.pl na Home na całą szerokość (Framer).** Na Home (`augiA20Il`) ramka `DECzMPjEO` w „navi-wrapper” miała stałe 678 px (Desktop Small, Tablet, Mobile), więc pasek „Pasek gov.pl” (`Ic8CIX6K5`, przycisk „Mój Gov”) nie wypełniał ekranu. Ustawione 1fr. Na Dużym desktopie instancja miała przezroczystość 0,21 i wariant „Desktop big” - zmienione na 1 i wariant „Desktop”, jak na podstronach.

- **2026-12-21 - Warianty hero rozdzielone na osobne strony robocze** (prośba użytkownika: każdy wariant osobno w podglądzie, na pełną wysokość ekranu). Strona „Robocze - Hero warianty” `STs7YsEew` usunięta. Teraz 7 stron draft (jeden breakpoint 1440, tło #111): `/robocze-hero-a` `XodFygfeW` (obecny), `-b` `ZycvdJGyw` (wyśrodkowany), `-c` `BV4eCjvv0` (treść przy dolnej krawędzi), `-d` `AW23t_QhG` (z kategoriami), `-e` `liXK4KAE1` (ciemny panel), `-f` `DhTqPK6cE` (jeden rząd), `-g` `Gy0NXo7Gv` (karta). Ramka wariantu: width 100 %, height 100vh, min 720 px; hero, kontener i Search_section height 100 %. Bez podpisów (nazwa strony mówi, który to wariant).
- **2026-12-19 - Strona robocza „Robocze - Hero warianty”** `STs7YsEew` (`/robocze-hero`, draft, jeden breakpoint 1440, prośba użytkownika: 6-8 wariantów hero na ciemnym tle z oboma górnymi paskami). Każdy wariant to ramka 1440×800 z kopią hero (bez code override `withVisibleViewportHeight`, bez elementId), kopią `navi-wrapper` (pasek gov.pl na całą szerokość, wariant jak na DL, pełna widoczność) i kopią „Navi Kronika” (wariant DL `ZSUKrGPol`, bez code override). Podpisy nad wariantami. Warianty: A obecny `a6ZRC9Hu1`, B wyśrodkowany `CZxrk9vsn`, C treść przy dolnej krawędzi (tekst lewo, wyszukiwarka prawo) `s_rUGCK9l`, D wyszukiwarka z kategoriami (Teksty, Muzealia, Dzieła sztuki, Filmy, Muzyka) `CCW2gEL5Y`, E ciemny panel z lewej + zdjęcie z prawej `Gw9m8lGK6`, F tekst i wyszukiwarka w jednym rzędzie `hwTW4izt4`, G karta z wyszukiwarką `DIndFMxOd`. Home bez zmian. Czeka na wybór użytkownika. Uwaga techniczna: `api.tree.duplicate` kopiuje węzeł obok oryginału (na Home), potem trzeba go przenieść `api.tree.move(id, parentId)`.
- **2026-12-18 - Home hero: układ Search_section i szerokość wyszukiwarki** (prośby użytkownika). `Search_section` `KM9YQPE6j`: height 100 %, rozkład start, gap 0, padding-top = dół Navi Kronika + 48 px (DL 206, DS/T 200, M 188; `RH_NmA3yK` padding-top 0). `H1_text wrapper` `GBODUX4te` w przepływie na górze. `Search_group` `CxITyK0hd`: width 100 %, height 1fr, rozkład center - wyszukiwarka jest wyśrodkowana w miejscu między podtytułem a dołem hero (tak chciał użytkownik; środek całego tła lub tła pod nawigacją był za wysoko). Nigdy nie nachodzi na nagłówek. Wrapper paska i linku `cr661aJmZ`: DL 60 %, DS 70 %, T 75 % szerokości kolumny (75 % wszędzie było za szeroko, 60 % na DS/T ucinało placeholder), Searchbar 100 % wrappera; Mobile: wrapper 100 %. Kreska pod H1 `A3_H1Nw82` ukryta na wszystkich breakpointach (użytkownik: niepotrzebna). Nowa kreska pod Navi Kronika `zjhZAk_iv` („Kreska pod nawigacją”): absolutna w `Search_section`, top = dół nawigacji (DL 158, DS/T 152, M 140), width 100 % kolumny (z paddingami), 1 px, biel 40 %. Komponent nawigacji bez zmian.
- **2026-12-18 - Home hero: kreska między H1 a podtytułem + kreska pod paskiem gov.pl (DL)** (prośby użytkownika). Kreska `A3_H1Nw82` (1 px, biel 40 %) w `GBODUX4te` między H1 a podtytułem, na pełną szerokość treści (między paddingami); `KM9YQPE6j` i `GBODUX4te` mają teraz width 100 % (Mobile 1fr), gap w `GBODUX4te` 16. Na Dużym desktopie ramka paska gov.pl `DECzMPjEO` ma paddingBottom 1 px (kreska pod paskiem nie chowa się), druga nawigacja `HvuB1ukJ_` top 61, sticky `AfmwaXWuF` top -61. Na Dużym desktopie użytkownik ręcznie zmienił H1 na „Odkryj nasze zbiory”.

- **2026-12-18 - Home hero: etykieta nad paskiem wyszukiwarki** (prośba użytkownika, wzór Wellcome). Nowa ramka `CxITyK0hd` „Search_group” (pionowy stack, gap 12) w `KM9YQPE6j`, w niej etykieta `Fk2Oo3A6q` i przeniesiony pasek `m7QfL64bS` (szerokości 638/620/600/1fr zachowane; Mobile grupa 1fr). Pod paskiem w tej grupie link „Wyszukiwanie zaawansowane” `DEm9teB1b` (przeniesiony z absolutnej ramki „bottom buttons” `WLBy6NnXY`, która została z drugim, ukrytym linkiem). Tekst: „Szukaj tekstów, muzealiów, dzieł sztuki, filmów, muzyki i nie tylko” (kategorie z sekcji Kategorie). Nowy preset „Etykieta wyszukiwarki” `Q5uSSIKJF`: Aspekta 500, 130 %, biały, 16/16/15/15 px (≥1440/≥1024/≥768/mniej).

- **2026-12-18 - Home hero: podtytuł pod H1 i większy odstęp do wyszukiwarki** (prośba użytkownika). Nowy RichText `FRR2WSVjj` „Podtytuł hero” w `GBODUX4te` (pod H1, gap 12), preset „Body 2 - pod H1” `gHM2ei7YH` (istniejący), maxWidth 560, twarda spacja „w\u00A0jednym”. Tekst: „Ponad 19 milionów obiektów nauki i kultury w jednym miejscu.” (liczba z placeholdera wyszukiwarki). Gap `KM9YQPE6j` (blok tekstu -> pasek) 40/40/32/28 -> 56/56/44/36. Pasek na Dużym desktopie 638 px (= szerokość zdjęcia w Aktualnościach, prośba użytkownika).

- **2026-12-18 - Home: nagłówek hero „Odkrywaj zbiory polskich instytucji”** (wybór użytkownika; po teście „Zajrzyj do zbiorów polskich instytucji” - „zajrzyj” nie pasowało) (użytkownik: „Odkryj polskie zasoby nauki i kultury” w jednej linii za długie, a łamanie 5 słów słabe; tekst ma się łamać na 2 linie). Łamanie po „zbiory”: maxWidth `HSEELVM2q` 380/330/297/248 (DL/DS/T/M).

- **2026-12-18 - Home: nagłówek hero zmieniony na „Odkryj polskie zasoby nauki i kultury”** (decyzja użytkownika, wzór: Wellcome Collection; wcześniej „Otwarte Zasoby Polskiej Nauki i Kultury”). Tekst podmieniony na wszystkich 4 breakpointach (repliki mają własny tekst). Łamanie (prośba użytkownika: 5 słów źle się łamało): desktopy i Tablet w jednej linii (bez maxWidth, szerokość ≈ wyszukiwarka), Mobile maxWidth 274 px -> „Odkryj polskie / zasoby nauki i kultury” (okno działa tylko ok. 271–279 px). Pełną starą nazwę warto zostawić w tytule strony/SEO. Propozycja podtytułu (niewdrożona): „Ponad 19 milionów obiektów z muzeów, bibliotek i archiwów w jednym miejscu.”

- **2026-12-18 - Home: padding boczny 72 px (Duży desktop ≥1440) i 60 px (Desktop Small 1024–1439)** (prośba użytkownika, dotyczy tej strony). Zmienione we Framerze: treść hero `RH_NmA3yK`, link „Wyszukiwanie zaawansowane” `WLBy6NnXY` (left) i wszystkie sekcje w `Main` (Aktualności, Polecane, Nasze Zasoby, Dołącz do Nas - lewy padding, Kategorie, O Portalu ×5). Tablet 24 / Mobile 16 bez zmian. Nawigacja i stopka to komponenty wspólne z innymi stronami - nie ruszane.

- **2026-12-18 - Szare nagłówki podstron 380 px (Framer).** Prośba użytkownika: wszystkie szare hero na podstronach mają 380 px na Desktop Large, Desktop Small i Tablet; Mobile bez zmian (420/340/280). Ustawione na: /o-portalu `RdZOxDIg1` (wewnętrzny `MLvQTY5XU` 1fr), /instytucje `T2t2s4Qn1`, /pomoc `LworG7Q_N`, /pomoc/filmy-instruktazowe `Rd92RntVb` (też dodatkowy breakpoint `keR43jyQ5`), /pomoc/instrukcje `j4frnnfVu`, /aktualnosci `qMf2BSoXh`, /aktualnosci/:slug `MK5wEiZ2O`; /kolekcje `nhd7zbaRB` już miało 380. Absolutne tła 340 w środku -> 100 %. Uwaga: zmiana na ID głównym przechodzi na Mobile, jeśli nie ma własnej wartości - Mobile /instytucje cofnięte ręcznie do 340. Zasada: Tablet ma 24 px paddingu bocznego na wszystkich stronach.

- 2026-12-18 - **Framer, Home: hero - większy nagłówek i mniejszy odstęp do wyszukiwarki** (prośba użytkownika; z 4 propozycji
  zaakceptowane punkty 1 i 2, makiety przed/po w plikach projektu `hero-strona-glowna/`). Nowy preset tekstu **„Nagłówek hero”**
  `r1CshVsYF` (Aspekta 400, interlinia 120 % (wcześniej 115 %; użytkownik 18.12: duży tekst = 120 %), -0.02em, biały, h1): **46 / 40 / 36 / 30 px** (najpierw 52 / 44 / 38 / 32 - użytkownik: „tekst za duży”) (≥1440 / ≥1024 / ≥768 / mniej);
  „Nagłówek stron” (`xWRm1h_av`) bez zmian, bo używają go inne podstrony. Tytuł hero `HSEELVM2q` podpięty na 4 breakpointach,
  maxWidth (łamanie po „Zasoby”) 453 / 394 / 355 / 309 px. Odstęp tytuł - wyszukiwarka (`KM9YQPE6j`) 60 / 60 / 60 / 48 →
  **40 / 40 / 32 / 28**. Tablet hero zostaje z paddingiem 24 (nowa zasada). Niezaakceptowane na razie: szerokość/wysokość
  wyszukiwarki (762 / 709 / 679, 64 px na desktopach) i przeniesienie „Wyszukiwanie zaawansowane” pod pole. Zmiana od razu w `main`,
  nieopublikowana. Do zrobienia w Figmie: makiety Home (styl + odstęp).

- 2026-12-18 - **Framer: komponent „Navi” (`SWJhT9Gb9`) dopasowany co do piksela do Figmy** (prośba użytkownika; wzór: zestaw
  „Navi Kronika ” `6075:40683` w oryginale, 9 wariantów). Zmiany na wszystkich 13 wariantach (pary Translucent / White BG mają
  identyczny układ, żeby przełączanie przy przewijaniu nie skakało):
  - Linki: piguły hover mają padding 10 po bokach (rozwijane „Przycisk nav rozwijany” `Wh6ZYci5u`: 13,5/10, odstęp tekst-ikona 2;
    „Instytucje”/„Pomoc”: 14,5/10), odstępy między nimi 0 - teksty stoją jak w Figmie (odstęp 20). Wszystkie piguły 43 px.
  - DL (Translucent, White BG, zalogowany): wys. 97, „Logo+Navi” padding 3/4/3/4, linki → kreska 42 (od krawędzi piguły),
    kreska 21 px, A+ 18 px / 600, przełącznik koloru 20 px (padding 1, SVG 18), odstępy w „accessibility” 23.
  - DS (1024): wys. 92, wyrównanie do góry jak w Figmie: wariant padding góra 16,5, ramka „Logo” padding góra 7,5,
    odstęp linki → hamburger 110. Uwaga: DS Translucent to wariant główny - zmiany tylko dla DS trzeba zerować w pozostałych.
  - Tablet: padding boczny 16 → **24** (jak w Figmie), Mobile 12 → **16** (też w wariantach Open).
  - White BG: tło #F6F6F6 → **#FFFFFF**, teksty #1A1A1A → **#000000** (jak w Figmie).
  - „Przycisk konta” (`Ciul4n55V`): Zaloguj 111×43 (padding 19), ramka biała 80 % / #222 60 %, tekst White BG #222;
    Zalogowany 154×43 (padding 21/18, odstęp 2). Zmiana widoczna też w „Menu boczne (Tablet)” i „Przyciski – przegląd”.
  Sprawdzone pikselowo na zrzutach wariantów i strony Home (DL/DS/T/M): położenia zgodne z Figmą ±1 px. Zmiana od razu w `main`,
  nieopublikowana.

- 2026-12-16 - Strona /aktualnosci przeniesiona z Figmy do Framera (prośba użytkownika): wpisy w nowej kolekcji CMS,
  „Czytaj więcej” prowadzi do prostej strony wpisu. Hover linków przez nowy preset „In-body Link + hover”, bez zmiany
  istniejącego „In-body Link”. Strony nie są szkicami, ale nic nie opublikowano (zmiany w `main`, Framer bez branchy).

- 2026-11-15 — Sekcja „O Portalu‑section 4” na Tablecie ma wyglądać jak na Desktop Primary:
  zresetowano wszystkie nadpisania tabletu w tej sekcji (szerokość bloku licznika 527→468 px,
  kolor tytułu, wariant przycisku „Czytaj więcej”, padding pod tytułem 12→9 px, overflow).
  Presetów tekstu nie ruszano (różnica rozmiaru fontu 28/26 i 20/18 px zostaje) — zmiana presetów wpłynęłaby na całą stronę, czeka na decyzję
  użytkownika. Uwaga: zmiana trafiła bezpośrednio do `main` we Framerze (nie utworzył się
  branch), strona nieopublikowana.

- 2026-11-15 — Ta sama sekcja na Desktop Primary i Tablecie pokazuje te same elementy co na
  Dużym desktopie (ilustracja + opis zamiast licznika „19mln”) — prośba użytkownika. Zmiana
  na Desktop Primary (dziedziczy Tablet); Mobile celowo bez zmian. Znów bezpośrednio w `main`
  we Framerze, nieopublikowane.

- 2026-11-15 — Mobile tej sekcji zrobiony na wzór sekcji Aktualności na Mobile (prośba
  użytkownika: obie sekcje mają podobny układ, więc na Mobile mają wyglądać podobnie).

- 2026-11-15 — **Figma:** komponent „Section heading” (`3350:38625`, 4 warianty: Dekstop Large /
  Desktop Small / Tablet / Mobile) dostał dwa przełączniki: **„Link tekstowy”** (instancja
  „Zobacz wszystkie” `8867:14967`) i **„Strzałki”** (instancja „arrows navi” `8867:14958`),
  domyślnie wyłączone — dotychczasowe użycia wyglądają bez zmian. Układ wzorowany na roboczych
  frame’ach `8867:14979`: w każdym wariancie nagłówek siedzi w „Heading row” (space-between),
  po prawej kontener „Actions” (gap 24) z „Link wrapper” (link wyrównany do dołu nagłówka)
  i strzałkami (wyśrodkowane w pionie). Oba naraz: link po lewej, strzałki przy krawędzi.
  Na Tablecie/Mobile włączone strzałki (32 px) podnoszą wysokość bloku o 1–3 px.

- 2026-11-15 — Makiety w Figmie zsynchronizowane z Framerem dla sekcji „Otwarte zasoby nauki
  i kultury” (ramki „O Portalu — Integrujemy zasoby” `7636:83155` / `:83162` / `:83169` /
  `:83176`): przebudowane na auto‑layout — tytuł + linia, ilustracja + opis z pogrubionym
  „19 milionów obiektów” + „Czytaj więcej”; licznik „19mln” usunięty. Ilustracja to kopia
  ramki „Ilustracja 07b” (`8833:7645`, wskazana przez użytkownika) ze strony „1. Główna 2.0”,
  przeskalowana do rozmiarów z Framera (652×373 / 468×267 / 361×206 / 358×205).

- 2026-11-15 — **Figma:** na makietach Desktop Small, Tablet i Mobile (strona „1. Główna 2.0”)
  wszystkie tytuły sekcji (ramki tytuł + kreska) zastąpione instancjami „Section heading”
  w wariancie danego breakpointu, jak na Desktop Large. Przełączniki jak na Desktop Large:
  Polecane — „Strzałki”, Wybrane kategorie i Instytucje — „Link tekstowy”, Aktualności
  i Otwarte zasoby — bez dodatków. Teksty tytułów zostały bez zmian (na Mobile „Instytucje”,
  nie „Instytucje Partnerskie”). Instancje mają szerokość „Fill”.

- 2026-11-15 — **Figma:** teksty na 4 makietach Home (poza instancjami komponentów: nawigacja,
  stopka, Section heading itp.) dostały style tekstowe odpowiadające presetom z Framera.
  Mapowanie preset Framera → styl Figmy (grupa breakpointu: „Duży desktop ≥1440” /
  „Desktop 1024–1439” / „Tablet 768–1023” / „Mobile ≤767”, albo „Wszystkie breakpointy”):
  Nazwy sekcji → H2 - Nazwy sekcji; Nagłówki → H4 - Nagłówki; Body 1 - tekst długi L → Body 1;
  Nagłówek stron → H1; Body 4 Thin, Button, Button Thin, Uppercase S → odpowiedniki
  z „Wszystkie breakpointy”. „Czytaj więcej”, „Jak zarejestrować instytucję”, „Wyszukiwanie
  zaawansowane”, „Wszystkie instytucje” → Button (we Framerze to komponenty z presetem Button).
  Pogrubienie „19 milionów obiektów” zostawione jako nadpisanie. Ukryte procenty w kategoriach
  pominięte (we Framerze bez presetu).
  Uwaga: placeholder wyszukiwarki we Framerze ma różne style na breakpointach (Duży desktop:
  Button Thin, Desktop Primary: Body 4 Thin, Tablet: jak Button Thin bez presetu, Mobile: jak
  Button bez presetu) — w Figmie odwzorowane 1:1, do ujednolicenia, jeśli to niezamierzone.

- 2026-11-15 — **Figma, Desktop Large, sekcja Polecane:** 3 karty jak we Framerze (Duży
  desktop). Czwarta karta („Polecane_card 4” `7658:1935`) ukryta, nie usunięta. Karty 1–3
  mają szerokość „Fill” (429 px), obrazki 429×241 (proporcja 1,78 jak we Framerze), karta
  429×358.

- 2026-11-16 — **Figma, „Ilustracja 07b” (`8911:27037`) → „Kompozycja” (`8911:27061`):** tablet
  z efektem 3D (ramka „Tablet – perspektywa” `8911:27095`: perspektywa 500 na ramce + obrót 3D
  tabletu) spłaszczony na prośbę użytkownika — bez żadnego efektu 3D, wygląd 1:1 z wersją 3D.
  Nowa ramka „Tablet (spłaszczony)” (`8936:4629`, x 134 / y 17,75 w „Kompozycja”):
  **„Korpus”** (`8936:4630`) — edytowalny wektor z wypełnieniem (kolor + gradient, cień jak
  w oryginale); **„Ekran – Kronika polska”** (`8936:4631`) — wektor z wypełnieniem obrazem
  (zdjęcie ekranu w perspektywie, PNG 4×); **„Linia”** (`8936:4636`) — białe obrysy jako wektory
  (obrys tabletu, ekranu, przycisku, lewa krawędź; stroke 1,14 px). Oryginał 3D zostawiony
  **ukryty** jako kopia zapasowa („… (oryginał 3D, ukryty)”) — można go usunąć.
  Wcześniejsza wersja (cały tablet jako jedna bitmapa) odrzucona — użytkownik chce wektorów.
  **Jak spłaszczać 3D (lekcje):**
  - `exportAsync`/`screenshot` we wtyczce (use_figma) renderują perspektywę **źle**; prawidłowy
    render daje `get_screenshot` (serwer) — tylko nim porównywać.
  - Wektory: rzutować punkty ścieżek (także punkty kontrolne) modelem CSS: punkt w układzie
    lokalnym węzła − transformOrigin → rotateZ, potem Y, potem X (konwencja CSS) → + origin,
    + translateZ → transformacja 2D węzła do rodzica → perspektywa d/(d − z) względem środka
    ramki ze `scene3d`. Zgodność konturu z renderem serwera: 99,2%.
  - Bitmapy (zdjęcie ekranu): kopia ramki `rescale(4)` (perspektywa, translateZ, transformOrigin
    w px ×4) w tymczasowej ramce → `get_screenshot` → przycięcie do bboxa wektora → `upload_assets`
    z `nodeIds` (wymaga hosta `mcp.figma.com`, dodanego do środowiska 2026-11-16). Przezroczystość
    w renderze serwera: dwa rendery (czarne i białe tło), alfa = 1 − (biały − czarny)/255.

- 2026-11-16 — **Figma, strona „BUTTONS”, tabela przycisków (ramka `8911:29360`):** komponenty
  linków tekstowych „Czytaj więcej” i „Zobacz wszystkie” zamienione na zestawy wariantów
  (`8921:328` i `8921:333`) z właściwością **„Stan”**: `Domyślny` (dotychczasowy komponent,
  ID bez zmian: `8911:29361` / `8867:14967`) i `Hover` (`8921:326` / `8921:331`) — po prawej,
  ten sam styl „Button” + podkreślenie tekstu. Nad wariantami etykiety „Desktop” / „Hover”.
  Zestawy i warianty mają wyłączone przycinanie (inaczej podkreślenie pod 15‑px linią tekstu
  było ucięte). Istniejące instancje (np. w „Section heading”) zostały podpięte i dalej
  pokazują stan domyślny.

- 2026-11-16 — **Figma, sekcja „Polecane” na 4 makietach Home** (`7373:101080` / `7399:581` /
  `7373:101889` / `7373:102651`): warstwy uporządkowane i ujednolicone, wygląd i wymiary bez
  zmian. Wszędzie ta sama struktura, całość na auto‑layoucie:
  `Recommended` → `Section heading` (Fill) + `Cards` → `Card N` (Fill) → `Image` (prostokąt
  ze zdjęciem, Fill × stała wysokość) + `Content` → `Title` + `Meta` → `Author`, `Separator`
  (`Dot`), `Year`. Usunięte zbędne ramki‑pośredniki (ramka wokół zdjęcia, dwie puste ramki
  wokół tekstów — 27 warstw) i ukryta 4. karta na Desktop Large (`7658:1935`). Nazwy proste,
  po angielsku jak reszta pliku, bez kresek, slashy i podkreśleń. Różnice między breakpointami
  zostały tylko w wartościach (odstępy, paddingi, wysokość zdjęcia, liczba kart: 3 / 3 / 2 / 1).
  Odstęp tytuł–podpis w `Content` (gap): 8 px na wszystkich breakpointach (wcześniej 12, na Mobile 10;
  prośba użytkownika). Padding `Content`: góra 24 px, dół 0 na wszystkich breakpointach (wcześniej
  Desktop Large 20/36, pozostałe 16/0; prawy 16 i lewy 0 bez zmian). We Framerze nie zmieniano.

- 2026-11-16 — **Figma, makiety Home (sekcja „Otwarte zasoby nauki i kultury”):** wyeksportowany
  obrazek (prostokąt z JPG) zastąpiony na wszystkich 4 makietach **instancją komponentu
  „Ilustracja 07b”** (`8911:29497`, 630×360, strona „1. Główna 2.0”), przeskalowaną proporcjonalnie
  do szerokości dawnego obrazka: Desktop Large 652 px (`8937:4629`), Desktop Small 468
  (`8937:4689`), Tablet 361 (`8937:4749`), Mobile 358 (`8937:4809`). Wysokości wynikają z proporcji
  komponentu (372,6 / 267,4 / 206,3 / 204,6 — o ułamek px mniej niż stare obrazki). Zmiany
  w komponencie przenoszą się teraz automatycznie na wszystkie makiety.

- 2026-11-16 — **Figma, „Lista obiektów” (Desktop Large `8670:4812`):**
  - **Przełącznik Obiekty / Kolekcje** (dawniej ramka `8701:4842`, teraz instancja
    komponentu — niżej) przeniesiony z hero na górę sekcji listy,
    tuż pod hero (padding sekcji u góry 120 → 24 px; 40 px do tytułu „Lista obiektów”).
    Kolory pod jasne tło: aktywny #121212 + kreska 3 px, nieaktywny #6C6C6C; style tekstu
    Button Active / Button Thin. Hero zostaje 380 px — tytuł „Przeglądaj obiekty”
    z wyszukiwarką wyśrodkowany w pionie między okruszkami a dolną krawędzią hero (prośba
    użytkownika). Sekcja listy ma teraz wysokość „Hug” (wcześniej stała 1777 px).
    **Linia bazowa** (prośba użytkownika): pod oboma opcjami cienka linia 1 px #D6D6D6
    („Linia bazowa”, prostokąt absolutny, rozciągany na szerokość przełącznika, pod opcjami);
    gruba kreska aktywnej opcji (3 px #121212, obrys „Inside”) leży na niej, wyrównana do
    dołu. Obie opcje mają stałą wysokość 32 px (padding 4/4), żeby teksty były w jednej linii.
    To samo w ramce wyników wyszukiwania.
    **Komponent** (prośba użytkownika): „Przełącznik Obiekty / Kolekcje” (`8967:7106`, obok
    makiety, x 3689 / y −28300), warianty **Aktywny=Obiekty** `8967:7099` / **Aktywny=Kolekcje**
    `8967:7100`, właściwości tekstowe „Obiekty” i „Kolekcje”. Obie opcje mają **jednakową
    szerokość podkreślenia** — równą dłuższej etykiecie (61 px dla „Obiekty” / „Kolekcje”
    w pogrubieniu) + **padding 4 px po bokach** (prośba użytkownika), czyli 69 px:
    komponent ma stałą szerokość 158 px, opcje „Fill” (dzielą po równo, odstęp 20), tekst
    wyśrodkowany. Przy dłuższych etykietach poszerza się całą instancję:
    2 × (szersza etykieta + 8) + 20. Instancje: lista `8967:7107` (158 px), wyniki
    wyszukiwania `8967:7113` (240 px, opcje po 110 px, „Obiekty (1 248)” / „Kolekcje (3)”).
    Stare ramki usunięte. **Kreski (zmiana użytkownika):** gruba kreska aktywnej opcji
    (3 px) **stoi na** szarej linii bazowej (1 px) — komponent ma 33 px wysokości, opcje 32 px
    (wyrównane do góry), linia bazowa na samym dole (y 32), ciągła pod obiema opcjami.
  - **Karta „Object tile”** (komponent `8669:3701`): marginesy 16 px ze wszystkich stron
    (ikona „Dodaj do kolekcji” 20 px dosunięta do prawej krawędzi przycisku 32 px, więc
    wizualnie też 16 px), rytm pionowy: zdjęcie –16– kategoria –16– tytuł –4– autor –24–
    kreska –16– muzeum –16– dół karty. Style tekstu: tytuł → H4 - Nagłówki (Duży desktop,
    20/500, wcześniej 18/500 bez stylu), autor i muzeum → Table Thin (14/400). Karta urosła
    383 → 397 px. Zmiana w komponencie — dotyczy też ramki „Obiekty - propozycja”;
    kopia zapasowa zamrożona (instancje odłączone).
    **Przycisk „Dodaj do kolekcji” powiększony** (uwaga użytkownika: „trochę za mały”):
    pole 32 → 40×40 px, ikona lucide/folder-plus 20 → 24 px (natywny rozmiar Lucide, obrys
    1,5 px bez zmian), dosunięta do prawej krawędzi przycisku — dalej 16 px od krawędzi karty.
    Wiersz z kategorią ma teraz 40 px, karta 397 → 405 px.
    **Przycisk w ramce (próba, prośba użytkownika):** nowy komponent „Przycisk Dodaj do
    kolekcji” (`8975:7834`, obok makiety, x 3689 / y −28124) z wariantami **Styl=Bez ramki**
    `8975:7830` (dotychczasowy wygląd: ikona dosunięta do prawej) i **Styl=W ramce**
    `8975:7831` (40×40, białe tło, ramka 1 px #E5E5E5 jak sortowanie i filtry, ikona 24 px
    wyśrodkowana). W „Object tile” i „Object row” wstawiony wariant **W ramce** — powrót do
    poprzedniego wyglądu = przełączenie wariantu w komponentach.
    **Styl wg tabeli stanów** (prośba użytkownika, wzór: strona „BUTTONS”, wiersz „Niebieski”
    `8578:129283`): wariant W ramce ma teraz 36×36, białe tło, ramkę 1 px #193680 / 40 %,
    ikonę folder-plus 18 px z linią 1,5 px #193680. Nowa właściwość **Stan**: Domyślny,
    Hover (tło #193680 / 6 %), Focus (pierścień 2 px #193680 z 2 px odstępu — warstwa
    „Focus ring” 44×44), Wciśnięty (tło #193680, ikona biała), Nieaktywny (krycie 35 %).
    „Bez ramki” ma tylko stan Domyślny. Karta: 405 → 401 px.
    **Porządek warstw i auto layoutu (2026-11-17, prośba użytkownika):** usunięta ramka
    „Top content” (miała stałą wysokość 389 px i przycinała stopkę — dolny padding 16 px był
    niewidoczny, a w kartach z wyższym zdjęciem znikał cały wiersz muzeum) i „Divider wrapper”.
    Struktura teraz: **Object tile** (pionowo, gap 16, padding dół 16, szer. stała, wys. hug) →
    `Cover image` (214, fill) · `Content` (padding boki 16, gap 20: `Meta row`, `Title block`)
    · `Footer` (padding boki 16, gap 16: `Divider` 1 px, `Institution row`). ID warstw bez zmian,
    nadpisania instancji (zdjęcia, teksty, kategorie) zachowane. Wygląd bez zmian poza widocznym
    dołem: karta 321 px ma 405 px. Uwaga: makieta „Mobile – wyniki wyszukiwania” `9173:16891`
    ma stałą wysokość 5010 px i już wcześniej ucinała treść (stopka strony od y 7124).
  - **Etykieta kategorii „Tekst”:** komponent „Category label” (`8675:4398`), wariant
    Kategoria=Tekst (`8675:4388`) — tło zmienione #F4EDDA → **#D6DADF** (polecenie
    użytkownika; wariant nie był wcześniej nigdzie użyty). Karta „Maria Skłodowska-Curie”
    (tytuł poprawiony z „Skłodowskiej”) na obu makietach ma teraz kategorię „Tekst”
    (wcześniej „Sztuki wizualne”) i stoi w 2. rzędzie, 3. miejscu (zamieniona miejscami
    z „Portret Elizy Orzeszkowej”).
    Kolory pozostałych kategorii: Muzealia #EAE4DD, Muzyka #DFEBE2, Sztuki wizualne #F8F6EF,
    Film #D4E4ED.
  - **Przełącznik widoku** — nowy komponent „Przełącznik widoku” (`8949:6740`, warianty
    Widok=Kafelki `8949:6726` / Widok=Lista `8949:6733`): dwa kwadratowe przyciski 48×48
    (wysokość jak sortowanie), ikony lucide/layout-grid i lucide/layout-list, aktywny tło
    #F1F1F1 + ikona #121212, nieaktywny białe + #6C6C6C, ramka #E5E5E5. Instancja na prawo
    od sortowania (`8949:6741`).
  - **Przełącznik widoku — wersja 2** (tego samego dnia, prośba użytkownika: „jak shadcn Tabs
    z ikonami, w stylu Kroniki”): komponent `8949:6740` przebudowany na segmentowany
    przełącznik — szyna #E5E5E5 (padding 4, wysokość 48 jak sortowanie, kąty proste),
    segmenty 40 px z ikoną 20 px + podpisem „Kafelki” / „Lista” (gap 8, padding 16).
    Aktywny: białe tło + cień 0/1/3 rgba(0,0,0,.08), #121212, styl Button Active;
    nieaktywny: bez tła, #6C6C6C, styl Button. Warianty w zestawie ułożone pionowo
    (zestaw stoi obok makiety, x 3689). Wzór w kodzie: shadcn Toggle Group (`type="single"`)
    lub Tabs. Poprzednia wersja (dwa kwadraty 48×48) zachowana bez zmian jako osobny zestaw
    „Przełącznik widoku – kwadraty (poprzednia wersja)” `8951:7085`.
    **Poprawka:** szare tło szyny nie pasowało do stylu strony (uwaga użytkownika) — szyna
    jest teraz biała z ramką 1 px #E5E5E5 (jak przycisk sortowania obok), aktywny segment
    ma tło #F1F1F1 (jak aktywne „20” w „Pokaż na stronie”), bez cienia.
  - **Wyniki wyszukiwania** — propozycja w osobnej ramce `8949:9184`: fraza w wyszukiwarce,
    zakładki z liczbami („Obiekty (1 248)”, „Kolekcje (3)”), tytuł sekcji „Wyniki
    wyszukiwania”, licznik „Znaleziono 1 248 obiektów dla „…””, sortowanie „Trafność”,
    paginacja „z 63”. Czeka na akceptację.
  - Audyt stylów tekstu na makiecie: bez stylu były m.in. przełącznik, filtry (etykiety
    12/600 i wartości 15/500), licznik wyników (15/450), sortowanie oraz teksty kart.
    Przełącznik i karta mają już style; filtry/licznik/sortowanie — do decyzji (etykiety
    filtrów 12/600 nie mają odpowiednika w stylach).
  - **Widok „Lista”** (prośba użytkownika): makieta „Desktop Large - Lista” `8970:7119` —
    kopia widoku kafelków z przełącznikiem widoku na „Lista” i 10 obiektami jeden pod drugim
    (lista pionowa, odstęp 12, pełna szerokość kolumny 1320). Nowy komponent **„Object row”**
    `8970:7103` (stoi nad makietą, y ≈ −30165): po lewej zdjęcie **523,2×348,8** — szerokość
    dwóch boksów filtrów nad listą (2 × 257,6 + odstęp 8; prośba użytkownika), proporcje 3:2
    i kadr jak na karcie; prawa krawędź zdjęcia równo z prawą krawędzią boksu „Instytucja”.
    Po prawej treść z paddingiem 24 (góra/dół) i 24 (boki): u góry grupa „Top” (etykieta
    kategorii + „Dodaj do kolekcji” 40×40, pod nią tytuł H4 + autor Table Thin, odstęp 16),
    na dole instytucja z ikoną. Właściwości tekstowe: Tytuł, Autor, Instytucja; zdjęcie
    i kategoria jako nadpisania w instancji. Wiersz: 1320 × ~349 (Hug), ramka #E5E5E5.
    Makieta listy ma przez to ~5520 px wysokości.
    **Opis obiektu** (prośba użytkownika): między „Top” a „Institution row” tekst „Opis”
    — styl **Body 3** (Duży desktop, 16/350, interlinia 150%), kolor #333333, maks. szerokość
    640 px (2–3 linie), właściwość tekstowa „Opis”. Treść `Content`: wyrównanie do góry,
    odstęp 16; opis wypełnia wolną wysokość, więc instytucja zostaje na dole. Opisy na
    makiecie są **zmyślone** (wypełniacz do makiety) — przed wdrożeniem podmienić na prawdziwe
    z danych KRONIK@.
    „Wycieczka statkiem” ma wariant etykiety **Film** — także na kartach w „Desktop Large -
    Cards” i w wynikach wyszukiwania (wcześniej był tam wariant „Sztuki wizualne” z ręcznie
    zmienionym tekstem „FILM” i kolorem; poprawione, wygląd bez zmian). W kopii zapasowej
    zostało po staremu.
  - **Podpowiedzi wyszukiwania** (prośba użytkownika, wzór: screen z obecnego serwisu):
    na makiecie wyników `8949:9184` między przełącznikiem Obiekty / Kolekcje a tytułem
    „Wyniki wyszukiwania” blok „Podpowiedzi wyszukiwania” (`9002:8224`): „Czy chodziło Ci o?”
    i „Możesz obejrzeć także” (etykiety Body 4 Bold), pod nimi zawijane rzędy podpowiedzi
    (odstęp 8). Treści przykładowe. Na stronie BUTTONS nie było pasującego elementu —
    najbliżej klasa „B · Outline button 1 px (kompaktowy)” (44–46 px, z ikoną), więc
    powstał nowy przycisk **„Podpowiedź wyszukiwania”** (`9002:341`, w tabeli „Nowe
    przyciski”): bez ikony, 36 px, padding 0/14, tekst Button 15/450 #222222, ramka 1 px
    #222222, białe tło; Stan = Domyślny / Hover (#F3F3F3) / Focus (pierścień 2 px);
    długi tekst ucinany wielokropkiem (maks. 640 px); właściwość „Etykieta”.
    Uwaga: odstęp w grupie nad listą to 100 px (zmiana użytkownika) — działa też nad
    i pod blokiem podpowiedzi.
    **Białe tło na całą szerokość** (prośba użytkownika): blok stoi pod przełącznikiem
    Obiekty / Kolekcje; treść w kolumnie 1320, białe tło jak niżej. Ramka-rodzic `8949:9452` ma wyłączone przycinanie. We Framerze zrobić
    to jako osobną sekcję na pełną szerokość z białym tłem i kontenerem o szerokości kolumny.
    (Próba z podpowiedziami bezpośrednio pod hero i przełącznikiem pod nimi — cofnięta na
    prośbę użytkownika.) Przełącznik i podpowiedzi są w ramce „Przełącznik + podpowiedzi”
    (`9009:7886`, gap 24); od niej do tytułu „Wyniki wyszukiwania” zostaje 100 px.
    **Białe tło od krawędzi hero** (próba, prośba użytkownika): absolutny prostokąt
    „Tło – białe, pełna szerokość” (`9010:7888`) w tej ramce — od dolnej krawędzi hero
    (sięga w górny padding sekcji, 24 px) do końca podpowiedzi, 1440 px; obejmuje przełącznik.
    Między przełącznikiem a „Czy chodziło Ci o?” **szara kreska 1 px #E5E5E5 na szerokość
    kolumny** (z bocznymi marginesami 60 px, jak tytuł i filtry; początkowo była na całą
    szerokość — zmiana użytkownika; „Linia – pełna szerokość”, `9010:7887`): 24 px pod przełącznikiem, 40 px nad
    podpowiedziami; pod podpowiedziami 40 px do końca białego pasa (padding bloku 16/40).
  - **Brak wyników** (prośba użytkownika): makieta **„Desktop Large – brak wyników”**
    `9015:7886` (kopia makiety wyników; położenie — patrz góra pliku). Fraza z literówką „Muzeum Wojska Polskeigo”,
    przełącznik „Obiekty (0)” / „Kolekcje (0)”, pierwsza podpowiedź „Czy chodziło Ci o?” =
    poprawna fraza; grupa „Możesz obejrzeć także” usunięta (przy braku wyników tylko
    „Czy chodziło Ci o?” — decyzja użytkownika). Pasek wyników, siatka kart i paginacja usunięte; w ich miejscu blok
    „Brak wyników” (`9015:9141`, wyśrodkowany, padding 120 góra/dół): napis **„Brak wyników”**
    w stylu **H2 - Nazwy sekcji** (Duży desktop, 28/450, czarny — ten sam co tytuł „Wyniki
    wyszukiwania”; decyzja użytkownika, wcześniej H1 38/400) + zdanie pomocy w Body 3
    #333333 (maks. 640 px). Tytuł sekcji i filtry zostają.
  - **Wyniki wyszukiwania — pogrubiona liczba wyników:** w „Znaleziono 336 obiektów” liczba
    w Aspekta 600, reszta zdania bez zmian (15/450).
  - We Framerze nic nie zmieniano.

- 2026-11-17 — **Figma, strona „BUTTONS”, komponent „Pagination”** (`9037:21913`, wariant
  „Desktop Large i Small” `9037:21912`): „Page change” (strzałki + numer strony) jest zawsze
  **wyśrodkowany względem całej szerokości komponentu**, także po rozciągnięciu instancji
  (prośba użytkownika; sprawdzone przy 900 / 1024 / 1320 / 1440 px). Ramka „pagination buttons”
  (`9037:21848`) była stała (740 px, bez auto‑layoutu, dosunięta do prawej) — teraz to poziomy
  auto‑layout na całą szerokość („Fill”) z trzema elementami: pusta „Lewa kolumna (odstęp)”
  (`9071:334`, Fill) · „Page change” (Hug) · „Prawa kolumna” (`9071:335`, Fill, wyrównanie do
  prawej) z „Pokaż na stronie”. Obie boczne kolumny dzielą wolne miejsce po równo, więc środek
  zawsze wypada na środku komponentu. Działa, dopóki „Pokaż na stronie” (246 px) mieści się
  w połowie wolnego miejsca (komponent ≥ ~660 px). We Framerze: ten sam układ (stack poziomy,
  dwie kolumny 1fr po bokach) albo grid 1fr / auto / 1fr. Wariant „Tablet i Mobile” bez zmian
  (tam „Page change” już był wyśrodkowany).

- 2026-11-17 — **Figma, „3. Zasoby/Obiekty”: paginacja = komponent „Pagination”** (`9037:21913`,
  ten sam co na nowych makietach „4. Zasoby/Kolekcje”, ramka `9037:16516`). Odłączone ramki
  „Pagination section” zastąpione instancjami (szerokość „Fill”): wariant „Desktop Large
  i Small” na Desktop Large - Cards (`9074:18271`), Desktop Small - Cards (`9074:18302`),
  Desktop Large - Lista (`9074:18365`) i wynikach wyszukiwania (`9074:18396`, nadpisanie „z 63”);
  wariant „Tablet i Mobile” na Tablet (`9074:18333`) i Mobile (`9074:18349`) — jak w Kolekcjach,
  tam **bez „Pokaż na stronie”** (wcześniej na Mobile było pod numerami stron).
  Kopie zapasowe i starsze propozycje bez zmian.

- 2026-11-17 — **Figma: nowy przycisk „Sortowanie”** (prośba użytkownika) — zestaw komponentów
  `9078:20251` w tabeli „Nowe przyciski” (wiersz „Sortowanie (lista rozwijana)” `9078:20214`,
  sekcja „Strona: Zasoby · Lista obiektów”). Zrobiony z przycisku z makiety (wygląd 1:1:
  48 px, padding 14/20/13/20, białe tło 90 %, ramka 1 px #E5E5E5 60 %); własna strzałka
  zamieniona na **lucide/chevron-down** 16 px (linia 1,5 px #7D7D7D) zgodnie z zasadą ikon.
  Właściwości: **Stan** = Domyślny `9078:20235` / Hover `9078:20238` (tło #F3F3F3) / Focus
  `9078:20244` (pierścień 2 px #222222 z 2 px odstępu — jak „Podpowiedź wyszukiwania”),
  teksty **Etykieta** („Sortuj: ”) i **Wartość**. Teksty nadal bez stylu tekstu (jak było —
  punkt w „Do zrobienia”). Instancje na makietach Obiektów: Desktop Large - Cards, Desktop
  Small, Tablet, Mobile, Lista i wyniki wyszukiwania (tam Wartość = „Trafność”); szerokość
  249 → 250 px. Kopia zapasowa i „Obiekty - propozycja” bez zmian. Kolekcje mają inny, starszy
  przycisk „Sortuj według” — nie ruszany.

- 2026-11-17 — **Figma, „Lista obiektów” — 4 makiety Cards** (ramka `9037:22307`: Desktop Large
  `8670:4812`, Desktop Small `9044:8436`, Tablet `9044:10606`, Mobile `9044:12750`): audyt
  stylów tekstu z wersjami na breakpointy (H1–H4, Body 1–3, Body 4 Thin 2, Metric, Breadcrumbs)
  — prośba użytkownika. Na Desktop Small / Tablecie / Mobile 42 teksty miały style „Duży
  desktop ≥1440” i dostały odpowiedniki swojego breakpointu: tytuł hero „Przeglądaj obiekty”
  (H1: 36 / 34 / 30 px), tytuły kart „Object tile” (H4: 20 → 18 px), „Czynna w dni robocze…”
  w stopce (Body 4 Thin 2: 15 / 14 / 14 px). Wszystkie trzy były **nadpisaniami w instancjach**
  (komponenty „Header Text”, „Footer desktop” i „Object tile” same nie mają tych stylów), więc
  poprawione w instancjach, komponenty bez zmian. Makiety niższe o 12 / 18 / 40 px (tytuły
  kart 18 px). Desktop Large, okruszki i „Lista obiektów” (H2) były już poprawne.
  **Bez stylu tekstu** (poza zakresem — nie mają wersji na breakpointy w systemie): filtry
  (12/600 i 15/500), licznik wyników, „Sortowanie”, część stopki (adres/kontakt 16/15/14 px
  — rozmiar zmienia się z breakpointem, ale bez stylu) i pasek gov.pl.
  Uwaga: „Object tile” nie ma wariantów na breakpointy — styl tytułu na mniejszych
  breakpointach trzyma się na nadpisaniu w instancji (nowe karty wstawiane z komponentu mają H4
  Dużego desktopu; trzeba przełączyć ręcznie albo dodać warianty).

- 2026-11-17 — **Figma: usunięty komponent „Header Text”** (`3380:50356`, strona „- KOMPONENTY -
  nowe (robocze)”; tytuł + podtytuł w hero, warianty D Large Default / D Small / Tablet / Mobile)
  — zbędny i nieaktualny (decyzja użytkownika). Wszystkie **71 kopii odłączono** (decyzja
  użytkownika: „odłączyć i usunąć”) — są teraz zwykłymi ramkami „Header Text” z tym samym tekstem
  i stylem, wygląd makiet bez zmian (m.in. hero na Obiektach, Kolekcjach, Instytucjach,
  O Portalu, Głównej 2.0, Typography, NAWIGACJA I i na stronach „❌ nieaktualne”). Style H1
  na 4 makietach „Lista obiektów – Cards” sprawdzone po odłączeniu (38 / 36 / 34 / 30 px).

- 2026-11-17 — **Figma, pasek wyszukiwarki „Toolbar”** (`9096:32681`, strona BUTTONS),
  wariant **Mobile** (`9096:32682`): wysokość 56 → **52 px** (prośba użytkownika), padding
  góra/dół 5 → 3 (jak z prawej: 3 px odstępu wokół czerwonego przycisku). Czerwony przycisk
  „Search_button” (`9096:32694`) przebudowany na auto‑layout: czerwone tło na samej ramce
  (usunięty czerwony prostokąt‑wektor), ikona lucide/search wyśrodkowana, wysokość „Fill”
  + **zablokowane proporcje 1:1** — przycisk sam dopasowuje się do wysokości paska (52 → 46×46;
  sprawdzone na kopii: 48 → 42, 60 → 54). Kontenery „3” i „Frame 427320017” też „Fill” w pionie.
  Wariant Default (56 px, 16 kopii) bez zmian; wariant Mobile nie miał jeszcze kopii.

- 2026-11-17 — **Figma, strona „BUTTONS”: audyt i ujednolicenie kolorów przycisków**
  (decyzje użytkownika; ramka „nieaktualne” pominięta na jego prośbę):
  - **Jeden zielony przycisków: #15682D, hover #115525.** Było też #1A7936 (hover #14602B)
    w secondary „Publikuj” (Specyfikacja, sekcja 44 px, tabela przeglądu), w hoverze zielonego
    wiersza tabeli stanów i w „Przyciskach dodawania” (`8578:129878`) — poprawione.
    Zmienna **`mode/OK`** (oba tryby) też zmieniona #1A7936 → **#15682D** (wpływa na cały plik).
  - **Ramki w kolorze akcji zawsze z kryciem 80 %** — także przyciski z samą ikoną (były 40 %,
    neutralny 30 %): tabela stanów `8578:129228`, „Same ikony” w Specyfikacji, komponent
    „Przycisk Dodaj do kolekcji” wariant W ramce (`8975:7834`, zmiana idzie do instancji).
  - **Stan nieaktywny = krycie 40 %** (tabela stanów i „Dodaj do kolekcji” miały 35 %).
  - Próbka palety „Kronika Blue Hover” → **#142C69** (odłączona od starego stylu #163F7D);
    „Cofnij publikację” w sekcji 44 px: #4B5563 → czarny secondary (tekst #1A1A1A, ramka
    #333333); nazwy warstw: próbki „Kronika Green” / „Kronika Red”, przycisk „Przycisk/Green”.
  - Zostało (nie ruszane, do decyzji): style kolorów w pliku są nieaktualne („Kronika Blue”
    #1C4F9C, „Kronika Blue Hover” #163F7D), zmienne palety nie zgadzają się z przyciskami
    (`palette/KRONIKA` #134571, `palette/RED KRONIKA` #BF1F39, `Kronika-black` #000000),
    kolory przycisków są wpisane na sztywno; sekcja „Linki” w Specyfikacji to kopia „Disabled”;
    w tabeli ok. 8 różnych prawie-czarnych (#1A1A1A, #121212, #111214, #0A0A0A, #000000…).
  - Ramka „Kolory podstawowe” → „Paleta Kronika”: Blue, Green, Black i Red ułożone w kolumny
    jak w sekcji „Primary” Specyfikacji — kolor podstawowy na górze, hover pod spodem
    (Blue hover #142C69, Green hover #115525, Black hover #333333, Red hover #7E1728;
    kolumny `9126:352` / `9126:353` / `9126:356` / `9126:359`). Podpis „RED #9A1C31” → „Red · #9A1C31”.
    Szarości i biały bez hoveru, w tym samym rzędzie.
    W każdej kolumnie trzecia próbka **hover Secondary** (białe tło + kolor akcji 6 %, ramka
    80 % — czarny #333333 100 %, tekst w kolorze akcji); podpisy „X · hover Primary · #…” /
    „X · hover Secondary · #… 6%”, pod paletą opis obu zasad hoveru (warstwa „Opis hover”).
    **Aktualny układ (prośba użytkownika):** w każdej kolumnie 4 próbki — kolor podstawowy ·
    Primary tło hover · **Secondary ramka 1 px** (białe tło, kolor akcji 80 %, czarny #333333
    100 %) · **Secondary tło hover** (kolor akcji 6 % na bieli; ramka i tekst bez zmian).
    Po lewej kolumna podpisów wierszy „Opis wierszy” (`9132:377`). Opis „Opis hover” pod
    paletą użytkownik usunął — nie przywracać.
    Nazwy kolorów (Blue, Green, Black, Red, Biały) są **nagłówkami kolumn** (12/450 #737373,
    jak hexy w sekcji Primary); w podpisach próbek już bez nazwy koloru (np. „Primary · tło
    hover · #142C69”). Biały w osobnej kolumnie; w kolumnie podpisów wierszy pusty odstęp
    16 px, żeby wiersze się zgadzały. Użytkownik sam przeniósł Dark gray do drugiego rzędu
    („Kolory użyte w niektórych przyciskach”), usunął „Ramkę przycisku” i ramkę z próbek
    „tło hover Secondary”.
  - Usunięte podpisy „domyślny · tło strony #F3F3F3” (3×: dwa wiersze „Pasek wyszukiwarki”,
    „Paginacja”) — tło tych wierszy to w rzeczywistości #F6F6F6; podpięte do stylu
    **Background Gray** (`8378:125152`, `8414:151`, `8347:118795`, `8362:121286`). #F3F3F3 zostaje
    tylko jako tło hover („Anuluj”, „Podpowiedź wyszukiwania”, „Sortowanie”) — do decyzji.
  - **Linki = #193680** (jak Kronika Blue; prośba użytkownika). Na stronie BUTTONS #2248A5 →
    #193680: próbka „Link” w palecie, „Strona instytucji”, „Regulamin”, „Zasady RODO”,
    „Strona obiektu” (+ ikona), „40” / „60” w „Pokaż na stronie” (też w komponencie
    Pagination), ikona wariantu „Bez ramki” przycisku „Dodaj do kolekcji”. Czarne podkreślone
    „Czytaj więcej” / „Zobacz wszystkie” (#1A1A1A) bez zmian.
  - **Czarna ramka przycisków secondary = #1A1A1A z kryciem 80 %** (prośba użytkownika; najpierw
    ustawione 60 %, potem zmienione na 80 % — tak jak ramki kolorowe; było
    #333333 100 %, #333333/80 przy A+ i English, #1A1A1A/80 przy ikonach, #222222 przy
    „Podpowiedzi wyszukiwania”). Zmienione na BUTTONS: wszystkie przyciski outline 44/46 px,
    Anuluj (wszystkie stany), Secondary/Black, Zaloguj się (jasne tło), Zalogowany, strzałki
    ← →, A+ / kontrast / English (stan domyślny), neutralne przyciski z ikoną (tabela stanów,
    „Same ikony”), „Podpowiedź wyszukiwania” (3 stany), ilustracje „Anatomia”, próbki
    w palecie i podpisy/opisy w Specyfikacji. **Nie ruszane:** stany wciśnięte z ramką 2 px
    (A+, kontrast, English), pierścienie focus, przyciski „down” z czarnym tłem.
  - **Szarości:** Dark gray **#656766** (zmienna `palette/Kronika-gray`) = **help text / tekst
    szary** (placeholdery wyszukiwarki, „Wybierz jednostkę”, „Sortuj:”, odpowiedź FAQ) — tak
    podpisany w palecie. **Light gray #8A8A8A usunięty** (decyzja użytkownika): próbka skasowana,
    na stronie BUTTONS zastąpiony #656766 (nagłówki grup w „Przycisku Panel”, podpisy stanów
    w wierszu „Anuluj · Zapisz”). Makiet stron nie sprawdzano — mogą mieć stare kolory.

- 2026-11-17 — **Figma, nowy komponent „Pasek wyszukiwarki”** (`9147:381`, strona BUTTONS,
  tam, gdzie leżały dwie ramki „Toolbar” od użytkownika — pusta ramka‑opakowanie usunięta).
  Zrobiony z tych ramek (prośba użytkownika). Właściwości: **Breakpoint** = Desktop (660×56)
  / Mobile (358×52, czerwony przycisk Fill + proporcje 1:1) i **Stan** = Pusty (placeholder
  #656766, Button Thin) / **Wypełniony** — „po wpisaniu treści”: tekst czarny #0A0A0A
  (przykład „Wypoczynek w czasach PRL”) + ikona **lucide/x** 18 px („Wyczyść”, jak w ramce
  „Po wpisaniu treści” `9096:35460`), 12 px przed przyciskiem szukania. Warianty: Desktop
  Pusty `9147:377` / Wypełniony `9147:378`, Mobile Pusty `9147:379` / Wypełniony `9147:380`.
  Warstwa „Wyczyść” jest we wszystkich wariantach (w Pustym ukryta), pole tekstu „Fill”,
  długi tekst ucinany wielokropkiem. Stary komponent „Toolbar” (`9096:32681`, 16 kopii na
  makietach) **bez zmian** — kopie nie są podmienione (do decyzji użytkownika).

- 2026-11-17 — **Figma: „Przełącznik widoku” — wariant mobilny bez tekstu** (prośba użytkownika).
  Zestaw `8949:6740` (tabela „Nowe przyciski”) ma nową właściwość **Urządzenie = Desktop /
  Mobile**. Mobile: `Widok=Kafelki` `9156:339`, `Widok=Lista` `9156:348` — same ikony
  (layout-grid / layout-list), segmenty 40×40, całość 92×48; ramka, kolory i aktywny segment
  jak w Desktop. Dotychczasowe warianty → `Urządzenie=Desktop`; 8 kopii na stronie „3. Zasoby/
  Obiekty” bez zmian (Desktop). Opis wiersza w tabeli uzupełniony.

- 2026-11-17 — **Figma: „Sortowanie” — wariant mobilny bez etykiety „Sortuj:”** (prośba
  użytkownika). Zestaw `9078:20251` ma nową właściwość **Urządzenie = Desktop / Mobile**.
  Mobile dla każdego stanu: Domyślny `9164:343`, Hover `9164:350`, Focus `9164:357` (pierścień
  focus dopasowany do szerokości) — sama wartość + chevron, szerokość Hug (~201 px), wysokość
  48 px, reszta jak Desktop. Warianty Mobile w drugim rzędzie zestawu. 6 kopii na „3. Zasoby/
  Obiekty” bez zmian (Desktop). Opis wiersza w tabeli uzupełniony.

- 2026-11-17 — **Figma, „Nowe przyciski” (`8988:324`): kolory ujednolicone z systemem przycisków**
  (prośba użytkownika). W komponentach z kolumny „Podgląd”: czarny tekst/kreska/ikony
  #121212 i #222222 → **#1A1A1A**; szary nieaktywny #6C6C6C i strzałka sortowania #7D7D7D →
  **#656766**; tło hover „Podpowiedzi wyszukiwania” i „Sortowania” #F3F3F3 → **białe + #1A1A1A
  6 %** (zasada hover secondary); pierścienie focus #222222 → #1A1A1A; ramka „Sortowania”
  #E5E5E5 60 % → **100 %**, tło białe 90 % → 100 %; linia bazowa przełącznika Obiekty / Kolekcje
  #D6D6D6 → #E5E5E5; usunięta niewidoczna biała ramka 31 % z jego wariantów. Po zmianie
  w podglądach tylko: #193680 (100/80/6 %), #1A1A1A (100/80/6 %), #656766, #E5E5E5,
  #F1F1F1 (aktywny segment), #FFFFFF. „Dodaj do kolekcji” był już zgodny.
  Poza ramką: „Wybierz jednostkę” na BUTTONS nadal ma ramkę #E5E5E5 60 % — do decyzji.

- 2026-11-17 — **Figma, „Wyniki wyszukiwania” i „Brak wyników” — pozostałe 3 breakpointy**
  (prośba użytkownika). Każda nowa makieta to **kopia odpowiedniej makiety „Cards”** (ramka
  `9096:35581`) — nawigacja, hero, filtry, karty, paginacja, stopka, paddingi i style tekstu
  dokładnie jak w Cards danego breakpointu — z elementami wyników przeniesionymi z Desktop Large:
  pasek wyszukiwarki w stanie **Wypełniony** („Muzeum Wojska Polskiego”; Tablet — wariant Desktop
  584 px, Mobile — wariant Mobile, jak w Cards), blok „Przełącznik + podpowiedzi” (białe tło na
  całą szerokość makiety, od dolnej krawędzi hero), tytuł „Wyniki wyszukiwania” (H2 danego
  breakpointu), „Znaleziono **336** obiektów”, sortowanie „Trafność”, paginacja „z 63”; odstępy
  sekcji jak w Desktop Large (wyniki 80/80, brak wyników 120/80). Długa podpowiedź „Katalog
  zbiorów Muzeum Wojska Polskiego…” **usunięta ze wszystkich 8 makiet** (decyzja użytkownika,
  tego samego dnia); białe tło bloku podpowiedzi dopasowane. Uwaga na przyszłość: w komponencie
  „Podpowiedź wyszukiwania” nie da się nadpisać maks. szerokości (640 px) w instancji — na Mobile
  długą etykietę trzeba ograniczać stałą szerokością instancji + tekst „Fill”.
  Brak wyników: blok „Brak wyników” z H2 i Body 3 danego breakpointu.
  Makieta „Desktop Large – brak wyników” **przesunięta niżej** (y −43826 → −39090), bo wysoka
  makieta Mobile wyników zachodziła na jej rząd.
  W nowych makietach „Section heading” ma szerokość „Fill” — w Cards Desktop Small i Tablet ma
  stałe 1320 px (kreska pod „Lista obiektów” wychodzi poza kolumnę) — **w Cards nie poprawiano**.
  Celowo **jak w Cards, nie jak w Desktop Large wyników** (rozbieżności w samych makietach DL,
  do decyzji): kolejność filtrów (Cards: Kategoria, Instytucja, Autor, Data publikacji, Więcej;
  wyniki DL: …Data publikacji, Autor…), odstępy w hero (Cards: gap 28 + 20 px pod paskiem; wyniki
  DL: gap 32, bez dolnego paddingu), sortowanie na Mobile w wariancie Desktop (z „Sortuj:”).
  Uwaga: w „brak wyników” pasek wyszukiwarki pokazuje „Muzeum Wojska Polskiego”, a opis frazę
  z literówką „Polskeigo” — skopiowane 1:1 z Desktop Large, do decyzji.

- 2026-11-17 — **Figma, makieta „Kolekcje” Desktop Large** (`9186:39665`, strona „3. Zasoby/Obiekty
  - TBC”; prośba użytkownika):
  - **Hero = jak w „Desktop Large - Cards”:** wysokość 340 → **380 px** (tło „tło” i ramki w nim
    380, tekstura i grafika „Group 5879S” ustawione jak w Cards). „Header Text Container” jak
    w Cards (Fill × Fill, wyśrodkowany w pionie, gap 28); w nim nowa ramka **„Tytuł i wyszukiwarka”**
    (`9192:17776`, kopia ramki z Cards: gap 28, dół 20) — tytuł „Kolekcje” (dotychczasowy
    „Header Text”) + **instancja „Pasek wyszukiwarki”** Desktop / Pusty (`9192:17780`, placeholder
    jak w Cards: „Wyszukaj z ponad 19 milionów zbiorów”). Opis „Przeglądaj publiczne kolekcje
    obiektów nauki i kultury” **ukryty** (nie usunięty — jak w Cards). Pasek wypada w tym samym
    miejscu co w Cards (132,5 px od góry hero).
  - **Usunięty stary pasek „Toolbar”** (z „Sortuj według”) spod nagłówka „Kolekcje publiczne”.
  - **Siatka kolekcji: 4 w rzędzie** zamiast 3 — kafelki „Collection tile” (wariant Desktop 1440)
    432 → **321 px** (jak „Object tile” w Cards, odstęp 12), 3 rzędy po 4; „Meta row” w kafelkach
    przestawiony na „Fill” (miał stałe 406 px i wychodził poza kafelek).
  - **Okładki = jak w Obiektach: 321×214, skalowanie „Fill” (bez zniekształceń)** — prośba
    użytkownika. Wysokości „Cover image” nie da się nadpisać w instancji, więc w komponencie
    „Collection tile - framer”, wariant Desktop 1440 (`6354:3841`), okładka (`6354:3843`) ma
    **zablokowane proporcje 3:2** (432×288) — wysokość wynika z szerokości. Pozostałe 85 kopii
    tego wariantu (wszystkie 432 px: Obiekty, „4. Zasoby/Kolekcje”, Instytucje) bez zmian
    (sprawdzone: 432×288). **Obrazki podmienione na odpowiedniki z „Desktop Large - Cards”**
    (te same pliki obrazów co „Object tile”, skalowanie Fill): Historia Wojska Polskiego ← Anioł
    przy poległym rycerzu, Jan Stanisławski ← Błonia pod lasem, Spacer po Warszawie ← Centrum
    Warszawy, Wirtualny spacer po muzeach ← Dziewczęce popiersie, Niezbędnik maturzysty ← Kobieta
    w chuście, Eliza Orzeszkowa ← Portret Elizy Orzeszkowej, Dzień dziecka ← Przy furtce ogrodu,
    Mikołaj Kopernik ← Wizerunek Mikołaja Kopernika, WIOSNA ← Wiosna, Wielkanoc ← Wołanie dzwonu,
    Maria Skłodowska-Curie ← Maria Skłodowska-Curie, Wakacje ← Wycieczka statkiem.
  - Makieta niższa: 3678 → 2938 px.
  - **Placeholder paska: „Wyszukaj w kolekcjach”** (decyzja użytkownika) — na wszystkich 4 makietach.
  - **Pozostałe breakpointy** (prośba użytkownika): **kopie** makiet ze strony „4. Zasoby/Kolekcje”
    (`8175:8159` / `8175:9268` / `8175:10363` — oryginały tam **bez zmian**) postawione obok Desktop
    Large na stronie „3. Zasoby/Obiekty - TBC”: **Desktop Small `9197:24055`**, **Tablet
    `9197:24360`**, **Mobile `9197:24671`**. Na każdej: hero = **kopia hero z Cards danego
    breakpointu** (380 px, pasek wyszukiwarki — Desktop na DS i Tablecie, Mobile na Mobile;
    teksty zmienione na „KRONIK@ / Kolekcje / Kolekcje publiczne” i tytuł „Kolekcje”), usunięta
    stara wyszukiwarka spod „Kolekcje publiczne” (DS „Input wrapper”, Tablet „Toolbar”, Mobile
    „Search bar”), **obrazki podmienione** na odpowiedniki z Obiektów (to samo przypisanie co
    w Desktop Large, skalowanie Fill). Liczba kolumn i wymiary okładek były już jak w Cards:
    DS 3 × 309×206, Tablet 2 × 383×255, Mobile 1 × 366×244.
  - **Rząd 4 makiet Kolekcji przesunięty wyżej** (y −60688 → **−64327**, x jak kolumny Cards:
    5909 / 7499 / 8673 / 9633), żeby wysoka makieta Mobile nie nachodziła na „Cards” (y −56855).

- 2026-11-17 — **Figma, strona „3. Zasoby/Obiekty”** (`6885:93257`, nazwa już bez „- TBC”; makiety
  leżą teraz w ramce „Frame 427320022” `9228:96066`): wszystkie **12 nagłówków sekcji z kreską**
  (odłączone ramki „Section heading”: tytuł + kreska 1 px #333) zastąpione **instancjami komponentu
  „Section heading”** (`3350:38625`) w wariancie breakpointu (prośba użytkownika): 4 × Cards
  („Lista obiektów”), 4 × wyniki i 4 × brak wyników („Wyniki wyszukiwania”). Teksty bez zmian,
  przełączniki „Link tekstowy” i „Strzałki” wyłączone (jak było), nazwa warstwy „Section heading”,
  to samo miejsce w „nagłówek i filtry”. Szerokość jak w oryginałach: Desktop Large — stałe 1320 px
  (rodzic „nagłówek i filtry” ma tam szerokość Hug), pozostałe — „Fill”. Wymiary 1:1 z oryginałami,
  nic się nie przesunęło. Pominięty tytuł ramki opisowej „Lista obiektów – nowe komponenty”
  (`8983:7847`) — to nagłówek dokumentacji, nie sekcja makiety.

- 2026-11-17 — **Figma, strona „4. Zasoby/Kolekcje”** (`6335:42234`; prośba użytkownika): to samo.
  Nagłówki „Kolekcje publiczne” były tu instancjami **starej lokalnej kopii** „Section heading”
  (`6415:32201`, warianty z literówką „Dekstop Large”) — ten komponent nie leży już na żadnej
  stronie (osierocony). Wszystkie **14** takich instancji (makiety „Kolekcje publiczne - kafelki”
  Desktop 1444/1445/1446/1024/Tablet/Mobile, stary rząd Desktop Large/Small/Tablet/Mobile
  `8175:…` i nowy rząd `9199:…`) + **1 odłączona ramka** („Wyniki wyszukiwania” w „Desktop Large –
  wyniki wyszukiwania” `9199:34164`) zastąpione instancjami „Section heading” `3350:38625`
  w wariancie breakpointu. Teksty, szerokości (Fill / stałe — jak w oryginałach; Desktop Small
  ma stałe 952 px) i wysokości bez zmian. Nie ruszane: „Wynik wyszukiwania” (H3 w „Heading row /
  Learn more”, bez kreski) — to nie nagłówek sekcji.

- 2026-11-18 — **Figma, strona „tabele - robocze”** (`9258:24783`), makieta „Zmiana hasła - 1441”:
  tabela `9258:25269` (dawniej „Tabela / Użytkownicy”, teraz **„Tabela / Zaproszenia”**)
  przerobiona wg zrzutu od użytkownika (prośba użytkownika). Kolumny: E-mail (Fill) · Data
  utworzenia 190 · Data ważności 190 · Status 170 (wyśrodkowany) · Członek jednostki 180 ·
  Akcje 130 (wyśrodkowane). Ramki tabeli, nagłówka i wierszy (ID, tła, kreski) bez zmian,
  komórki zbudowane od nowa na auto‑layoucie; wiersze min. 88 px. **Style tekstu
  (istniejące):** nagłówki → Table Bold (14/500; wcześniej 14/600 bez stylu), treść → Table
  Thin, status → Uppercase S (Wysłane #FB7321, Zaakceptowane #0F793B), data akceptacji pod
  statusem → Body 6 Footer #737373, członek jednostki → Links #2A307D. Kolory statusów i linku
  wzięte ze zrzutu — w pliku nie ma dla nich stylów kolorów. Akcje (tylko przy „Wysłane”):
  przyciski 44×44 jak wcześniej w tabeli, ikony Lucide `refresh-cw` („Wyślij ponownie”)
  i `square-x` („Anuluj zaproszenie”), 20 px. Paginacja pod tabelą bez zmian (20/40/60;
  na zrzucie 50/75/100 — do decyzji).

- 2026-11-18 — **Figma, strona „3. Zasoby/Obiekty”** (`6885:93257`): nad rzędami makiet stoją
  **zielone etykiety „aktualne”** (tekst Aspekta 500 / 88 px #135530 + zielona belka #088540,
  szerokość 4114 px = rząd 4 makiet). Wszystkie trzy miały skopiowany tekst „Widok przed
  wyszukaniem kolekcji” — poprawione wg tego, co pokazują makiety (prośba użytkownika):
  `9317:45054` (x 5909, nad Cards) → „Widok przed wyszukaniem obiektów”, `9317:45058`
  (x 11158) → „Wyniki wyszukiwania obiektów”, `9317:45061` (x 16382) → „Brak wyników
  wyszukiwania obiektów”. Nazwy warstw tekstu = treść. Rząd pod „brak wyników”
  (`9299:43811`, wyniki z 2 obiektami, y −48074) nie ma etykiety — nie dodawano.

- 2026-11-19 — **Figma, menu boczne po zalogowaniu** (strona „NAWIGACJA I”, makieta „Tablet -
  zwinięte” `9403:42446`, „Drawer 580 (zwinięte)” `9403:43715`; prośba użytkownika):
  - **Nowy przycisk „Przycisk konta (menu boczne)”** — zestaw `9414:389` w tabeli „Nowe przyciski”,
    nowa sekcja **„Nawigacja · Menu boczne (tablet i mobile)”** (`9414:346`, wiersz `9414:348`).
    Właściwości: **Akcja** = Moje konto / Wyloguj się, **Stan** = Domyślny / Hover / Focus.
    64 px wysokości (jak „Zaloguj się lub zarejestruj konto” w menu wylogowanym i „English”),
    padding boki 16, treść wyśrodkowana, ikona 20 px przed tekstem, odstęp 8, tekst styl
    **Button** (15/450). **Moje konto** = Primary czarny (#1A1A1A, hover #333333, tekst i ikona
    białe, ikona **lucide/user**) — w tym samym miejscu co przycisk logowania w stanie
    wylogowanym. **Wyloguj się** = Secondary outline (białe tło, ramka 1 px #1A1A1A 80 %,
    hover + #1A1A1A 6 %, ikona **lucide/log-out**). Focus: pierścień 2 px #1A1A1A z 2 px odstępu.
    Ikony = instancje z kolekcji „Lucide Icons”, przeskalowane 24 → 20 px, linia 1,5.
    Warianty: Moje konto `9414:363` / `9414:367` / `9414:371`, Wyloguj się `9414:376` /
    `9414:380` / `9414:384`.
  - **Blok „Konto”** w menu (`9403:44319`, dawniej „Frame 427320014”): pionowy auto‑layout,
    odstęp **16 px**: „Imię i nazwisko” (`9403:43723`) w stylu **H4 - Nagłówki (Tablet)**
    (18/500, interlinia 130 %, #1A1A1A; wcześniej 15/450 bez stylu, przyklejone do przycisków)
    + „Przyciski konta” (`9403:44320`, poziomo, odstęp 16) z dwoma instancjami, szerokość Fill.
    Odstępy wokół bez zmian: 60 px od logo, 40 px do nawigacji. Literówka „Wylloguj się”
    poprawiona na „Wyloguj się”. We Framerze nic nie zmieniano.
  - **Zmiana użytkownika (później tego dnia):** blok „Konto” ma odstęp 40 px, imię i nazwisko
    („Adrianna Wysoczyńska”) w ramce „Frame 427320016” (`9403:46775`) z ukrytą kreską; obok stoi
    jego kopia makiety `9403:46776` (x −22).
  - **3 warianty stylu imienia i nazwiska do wyboru** (prośba użytkownika: „szlachetnie,
    minimalistycznie”; oryginał `9403:42446` bez zmian) — kopie makiety na prawo, y −1154,
    z podpisem nad każdą (H3 Tablet):
    **Wariant 1** `9420:3856` (x 900) — etykieta „ZALOGOWANO JAKO” (Uppercase S 13/450, #656766)
    + imię i nazwisko H3 Tablet (20/450), odstęp 8; 24 px do przycisków.
    **Wariant 2** `9420:5734` (x 1810) — monogram „AW” w kwadracie 52×52 (ramka 1 px #1A1A1A 80 %,
    jak A+ / kontrast; Aspekta 500 17, ls 4 %) + obok etykieta „ZALOGOWANO JAKO” i imię H4 Tablet
    (18/500), odstęp 16 / 6; 24 px do przycisków.
    **Wariant 3** `9420:7615` (x 2720) — jak wariant 1, ale cały blok konta (etykieta, imię,
    przyciski) to panel na tle **Background Gray** z paddingiem 24.
    **Wersje mobilne wariantów 1 i 3** (prośba użytkownika; baza: instancja komponentu
    „Mobile — zwinięte” `9403:50941` → komponent `9403:50940`, oba bez zmian): kopie odłączone
    od komponentu, stoją pod tabletowymi wariantami (y 304): **Wariant 1 — mobile** `9422:5690`
    (x jak `9420:3856`), **Wariant 3 — mobile** `9422:5922` (x jak `9420:7615`). Przycisk
    „Zaloguj się lub zarejestruj konto” zastąpiony blokiem „Konto” (gap 24): etykieta Uppercase S
    + imię **H3 Mobile** (18/450), przyciski konta obok siebie (Fill, odstęp 16 → ok. 171 px;
    w panelu 151 px). Panel w wariancie 3 na mobile ma padding **20** (na tablecie 24). Odstępy
    jak w bazie: 48 px od logo, 40 px do nawigacji.
    **Etykieta „Zalogowano jako” usunięta** (uwaga użytkownika: „mało zręczna”; jego pomysł:
    ikona po lewej, imię i nazwisko po prawej) — we wszystkich 4 kopiach (warianty 1 i 3,
    tablet i mobile) ramka „Użytkownik” jest teraz pozioma: **lucide/circle-user** 24 px
    (linia 1,5, #1A1A1A; inna niż lucide/user w „Moje konto”) + imię, odstęp 12, wyśrodkowane
    w pionie. Podpisy: „Wariant 1 — ikona + imię i nazwisko”, „Wariant 3 — ikona + imię
    i nazwisko na panelu (Background Gray)”. Wariant 2 (monogram) nadal ma starą etykietę.
    Czeka na wybór
    użytkownika — po wyborze przenieść do makiety głównej i usunąć pozostałe kopie.

- 2026-11-19 — **Figma: „Sortowanie” — ikona zamiast etykiety „Sortuj:”** (prośba użytkownika,
  „na wszystkich breakpointach”). W zestawie `9078:20251` (strona BUTTONS) we **wszystkich
  6 wariantach** (Desktop i Mobile × Domyślny/Hover/Focus) usunięty tekst „Sortuj: ”, a na
  początku ramki „Row” wstawiona ikona **lucide/arrow-up-down** (z kolekcji „Lucide Icons”,
  ogólna ikona sortowania; inne opcje w kolekcji: arrow-down-wide-narrow, arrow-down-a-z)
  **18 px, linia 1,5 px #656766** (jak chevron); odstępy w „Row” 8 px. Właściwość tekstowa
  **Etykieta usunięta** (została Wartość). Szerokość z wartością „Alfabetycznie (A–Z)” 250 → 227 px,
  pierścienie focus dopasowały się same. Desktop i Mobile wyglądają teraz identycznie (właściwość
  Urządzenie zostaje, żeby nie psuć kopii). Zmiana objęła wszystkie kopie: „3. Zasoby/Obiekty”
  (Cards 4 breakpointy, wyniki wyszukiwania), „4. Zasoby/Kolekcje” i „3. Zasoby/Obiekty - OLD”.
  Poprawka w „Mobile – wyniki wyszukiwania” (`9173:17255`): kopia miała nadpisane rozłożenie
  „space-between”, przez co ikona odjechała od tekstu — teraz stała szerokość 201 px, ikona +
  wartość po lewej (wartość „Fill”), chevron przy prawej krawędzi. Opis komponentu i wiersza tabeli
  zaktualizowane (z notką: w kodzie przycisk potrzebuje aria-label „Sortuj: <wartość>”).
  **Tego samego dnia warianty Desktop i Mobile połączone** (prośba użytkownika): usunięte warianty
  Urządzenie=Mobile (`9164:343`, `9164:350`, `9164:357`) i właściwość **Urządzenie**; zestaw ma teraz
  tylko **Stan** = Domyślny `9078:20235` / Hover `9078:20238` / Focus `9078:20244` + tekst Wartość.
  Dwie kopie z wariantu Mobile („Mobile - Cards” `9078:20275`, „Mobile – wyniki wyszukiwania”
  `9173:17255`) przełączone na Stan=Domyślny z zachowaniem wartości i układu (wyniki: nadal 201 px,
  chevron przy prawej krawędzi). Wszystkie 13 kopii w pliku podpięte do nowego zestawu.

- 2026-11-19 — **Figma: podpowiedzi wyszukiwania pod wynikami** (prośba użytkownika) — tylko makieta
  **„Desktop Large – wyniki wyszukiwania” `9439:24776`** (strona „3. Zasoby/Obiekty”; nowsza kopia,
  obok starszej `8949:9184`, której nie ruszano). Ramka „Podpowiedzi wyszukiwania” `9439:25049`
  („Czy chodziło Ci o?” + „Możesz obejrzeć także”) przeniesiona z bloku pod hero na **koniec sekcji
  „Section / Wyniki wyszukiwania”** — pod paginacją (odstęp 80 jak między pozostałymi częściami
  sekcji, padding ramki 16/28 → 0/0, pod nią dolny padding sekcji 140). **Przełącznik Obiekty /
  Kolekcje zostaje na swoim miejscu** (blok „Przełącznik + podpowiedzi” `9439:25046`, nazwa bez
  zmian); białe tło bloku (prostokąt rozciągany) skurczyło się samo do wysokości przełącznika
  (56 px od hero). **Potem użytkownik poprawił odstępy na DL** (ręcznie): przełącznik → nagłówek
  „Wyniki wyszukiwania” 80 → **100**; wyniki + podpowiedzi w nowej ramce `9439:26003` z odstępem
  **120** (paginacja → podpowiedzi); między grupami „Czy chodziło Ci o?” / „Możesz obejrzeć także”
  28 → **60**; etykieta → przyciski 8 → **12**.
  **Te same zmiany przeniesione na pozostałe breakpointy wyników** (prośba użytkownika, ten sam dzień):
  Desktop Small `9173:12149`, Tablet `9173:15859`, Mobile `9173:16891` — przełącznik zostaje u góry,
  podpowiedzi pod paginacją, w nowych ramkach **„Wyniki i podpowiedzi”** (DS `9483:10884`, Tablet
  `9483:10885`, Mobile `9483:10886`), odstępy 100 / 120 / 60 / 12 jak na DL (na Mobile też — bez
  skalowania). **Mobile:** ramka makiety miała stałą wysokość 5010 px i ucinała treść (część kart,
  paginację, stopkę) — ustawiona na „Hug”, teraz ok. 8297 px; nic pod nią nie nachodzi.
  Uwaga: rząd wyników to teraz DL `9439:24776` + DS/Tablet/Mobile jak wyżej (x 11158–15272,
  y −56855); druga makieta „Desktop Large – wyniki wyszukiwania” `9299:43811` (x 16382, y −53287,
  pod etykietą „aktualne”) i makiety „brak wyników” — bez zmian.

- 2026-11-20 — **Figma: hover linków „Członek jednostki”** (prośba użytkownika) — strona
  „tabele - robocze”, makieta „Zmiana hasła - 1441” `9258:25170`, tabela „Tabela / Zaproszenia”
  `9258:25269`. Pięć linków z imieniem i strzałką (dotąd luźne ramki „See_more_button”) zamienione
  na kopie nowego zestawu wariantów **„Link z ikoną”** `9520:2026` (leży pod makietą, x 1640, y 120):
  właściwości **Stan** = Domyślny `9520:2021` / Hover `9520:2022` (**podkreślenie tekstu**, kolor bez
  zmian — jak „Czytaj więcej” / „Zobacz wszystkie” na BUTTONS) + tekst **Tekst**. Wariant Domyślny ma
  interakcję prototypu **While hovering → Change to Hover** (Dissolve 150 ms), więc w trybie
  prezentacji linki podkreślają się po najechaniu. Nowe ID kopii w tabeli: `9520:2030`, `9520:2035`,
  `9520:2040`, `9520:2045`, `9520:2050` (warstwa „Link” w ramkach „akcje”). Wygląd tabeli bez zmian.
  Zestaw nie został przeniesiony na stronę BUTTONS — do decyzji.
  **Kursor „łapka”** (prośba użytkownika, ten sam dzień): Figma pokazuje łapkę w prezentacji tylko
  nad elementami z interakcją kliknięcia, więc **oba warianty** dostały **On click → Navigate to
  „Zmiana hasła - 1441”** (ta sama makieta, bez animacji, z zachowaniem przewinięcia — kliknięcie
  praktycznie nic nie robi). Docelowa akcja kliknięcia (profil członka?) — do ustalenia; użyty na
  innej makiecie komponent przeniesie do tej. W kodzie: `cursor: pointer` + podkreślenie na `:hover`.
  **Ciemniejszy kolor w hoverze** (prośba użytkownika, ten sam dzień): w wariancie Hover tekst
  i strzałka #2350BF → najpierw #142C69 (Blue hover z palety) — użytkownik: „trochę za ciemne” →
  **#1C3E94** (środek między #2350BF a #142C69, bez stylu w pliku). Uwaga: kolor domyślny tych
  linków (#2350BF) nie jest systemowym kolorem linku #193680 — do decyzji, czy ujednolicić.

- 2026-11-20 — **Figma: podpowiedzi wyszukiwania na dole — pozostałe makiety strony „3. Zasoby/Obiekty”**
  (prośba użytkownika, wzór: rząd wyników `9439:24776` + DS/Tablet/Mobile z 2026-11-19). Zmienione
  makiety: druga **„Desktop Large – wyniki wyszukiwania” `9299:43811`** (2 obiekty) i cały rząd
  **„brak wyników”**: DL `9015:7886`, DS `9173:18307`, Tablet `9173:19085`, Mobile `9173:19850`.
  W każdej: przełącznik Obiekty / Kolekcje zostaje u góry (blok „Przełącznik + podpowiedzi”, nazwa bez
  zmian), odstęp przełącznik → „Wyniki wyszukiwania” 80 → **100**; „Podpowiedzi wyszukiwania” przeniesione
  do nowej ramki pod treścią: **„Wyniki i podpowiedzi”** `9539:10884` (w `9299:43811`, odstęp 120) oraz
  **„Brak wyników i podpowiedzi”** — DL `9539:10885`, DS `9539:10886` (odstęp 120), Tablet `9539:10887`,
  Mobile `9539:10888` (odstęp 100, jak we wzorcu na tych breakpointach). Podpowiedzi: padding 0, odstęp
  między grupami 40, etykieta → przyciski 12 (jak we wzorcu). Sekcja: odstęp 80 (było 120 w „brak
  wyników”), dolny padding **60** (było 140/140/120/100); blok „Brak wyników” — dolny padding 60 → 0
  (odstęp do podpowiedzi daje ramka). Makiety „brak wyników” są ok. 100 px niższe, `9299:43811` o 12 px
  wyższa — nic nie nachodzi. Uwaga (bez zmian, było wcześniej): w `9299:43811` przełącznik „Obiekty (2) /
  Kolekcje (0)” łamie liczby do drugiej linii.
  **„Pasek wyników” także w „brak wyników”** (prośba użytkownika, ten sam dzień; wzór `9439:25153`):
  kopia paska danego breakpointu (licznik + Sortowanie „Trafność” + Przełącznik widoku; na Mobile układ
  pionowy jak w wynikach) z licznikiem **„Znaleziono 0 obiektów”** (pogrubione „0”). Pasek i blok „Brak
  wyników” w nowej ramce **„Pasek wyników + brak wyników”** (odstęp **80**) na początku ramki „Brak
  wyników i podpowiedzi”: DL `9539:10889` (pasek `9539:10890`), DS `9539:10895` (`9539:10896`), Tablet
  `9539:10901` (`9539:10902`), Mobile `9539:10907` (`9539:10908`). Makiety wyższe o 25 px (Mobile 81 px),
  nic nie nachodzi. Odstęp 80 między paskiem a komunikatem — moja propozycja, do akceptacji.
  **Poprawka (ten sam dzień):** użytkownik zgłosił ucięte od dołu przyciski podpowiedzi w „brak wyników”.
  W 5 zmienionych makietach (`9299:44084`, `9015:8171`, `9173:19063`, `9173:19828`, `9173:20584`
  i ich grupy „Czy chodziło Ci o?” / „Możesz obejrzeć także”) wyłączone przycinanie treści
  i wymuszone ponowne „Hug” wysokości — grupy miały clip, a po zmianie odstępu 8 → 12 przez API
  wysokość u użytkownika się nie przeliczyła (API pokazywało 71 px).

- 2026-11-20 — **Figma: cień na hover kafelka „Object tile”** (prośba użytkownika, wzór: zrzut obecnego
  serwisu — karta z miękkim cieniem). Komponent `8669:3701` (strona „3. Zasoby/Obiekty - OLD”, x 23062 /
  y 17681) zamieniony w **zestaw wariantów „Object tile” `9545:8118`** z właściwością **Stan**:
  **Domyślny** `8669:3701` (bez zmian; to ten sam węzeł, więc wszystkie 122 kopie zostały podpięte
  z nadpisaniami tekstów i zdjęć) i **Hover** `9545:8119` — styl efektu **„hover-shadow”** z pliku
  (cień 0/0, rozmycie 12, rozszerzenie 7, czarny 10 %; ramka 1 px #E5E5E5 zostaje). Wariant Domyślny
  ma interakcję **While hovering → Change to Hover** (Dissolve 150 ms), jak „Link z ikoną”. Opis
  komponentu przeniesiony na zestaw i uzupełniony o stany. Właściwości tekstowe „Nazwa obiektu”
  i „Autor” zostały (nowe sufiksy ID). Kursor „łapka” w prezentacji wymagałby interakcji kliknięcia
  (docelowo: strona obiektu) — nie dodano, do decyzji.

- 2026-11-20 — **Figma: „Pasek wyników” nad listą kolekcji** (prośba użytkownika) — strona „4. Zasoby/
  Kolekcje” (`6335:42234`), makieta **Desktop Large `9199:29821`** (w ramce `9602:42101`, rząd „aktualne”:
  DL / DS `9199:30131` / Tablet `9199:30429` / Mobile `9199:30727`). Kopia paska `9536:33793` z „Desktop
  Large - Cards” tej strony (licznik + Sortowanie „Alfabetycznie (A–Z)” + Przełącznik widoku Kafelki /
  Lista) wstawiona nad siatkę: nowa ramka **„Pasek wyników + lista kolekcji”** `9612:18417` (odstęp 16 jak
  w Cards) w „Section / Kolekcje publiczne” `9199:30099`, w niej pasek `9612:18418` i dotychczasowa lista
  `9199:30102`. Licznik: **„12 kolekcji”** (12 kafelków, paginacja „1 z 1”; bez pogrubienia jak w Cards).
  Makieta wyższa o 64 px, nic nie nachodzi. **Pozostałe 3 breakpointy** (prośba użytkownika, ten sam
  dzień): to samo z kopią paska danego breakpointu z Cards tej strony (DS `9536:34186`, Tablet
  `9536:34579`, Mobile `9536:34972` — na Mobile układ pionowy: licznik nad sortowaniem i przełącznikiem
  widoku). Nowe ramki „Pasek wyników + lista kolekcji” (odstęp 16): DS `9617:18432` (pasek `9617:18433`),
  Tablet `9617:18438` (`9617:18439`), Mobile `9617:18444` (`9617:18445`); licznik „12 kolekcji” (na
  każdej 12 kafelków). Makiety wyższe o 64 px (Mobile 101 px), nic nie nachodzi. Te 3 breakpointy nadal
  nie mają przełącznika Obiekty / Kolekcje (jest tylko na DL). Prośba o dodanie go na DS / Tablet /
  Mobile — przerwana, potem wznowiona i **zrobiona** (wpis niżej).
  **Przełącznik Obiekty / Kolekcje na DS / Tablet / Mobile** (prośba użytkownika, ten sam dzień; wzór:
  DL `9536:33427`, który użytkownik przełączył na **Aktywny = Kolekcje**, i Cards tej strony): w „Section /
  Kolekcje publiczne” nowa ramka **„Przełącznik + nagłówek”** (odstęp **100**, jak w Cards) — instancja
  wariantu **Aktywny = Kolekcje** (`8967:7100`, 150×33, teksty „Obiekty” / „Kolekcje”) nad dotychczasową
  ramką z nagłówkiem. DS `9629:18475` (przełącznik `9629:18476`), Tablet `9629:18482` (`9629:18483`),
  Mobile `9629:18489` (`9629:18490`). Górny padding sekcji 120 / 100 / 80 → **24** (jak w Cards; na DL
  16 + 8 przesunięcia przełącznika = 24). Makiety wyższe o 37 / 57 / 77 px, nic nie nachodzi. Ramka
  informacyjna „Zarejestruj konto i twórz własne kolekcje” (na DL po prawej obok przełącznika) — **nie
  dodana** na pozostałych breakpointach (nie było prośby).
  **Zastąpione tego samego dnia** (prośba użytkownika: „ten design i ta struktura warstw”, wzór DL
  `9536:38176`): moje ramki „Przełącznik + nagłówek” (i w nich przełączniki `9629:…`) usunięte, w ich
  miejsce **kopie ramki DL „Frame 427320023”** (odstęp 100) → „Frame 427320024” (bez auto layoutu:
  przełącznik Aktywny = Kolekcje + ramka „main” z „Zarejestruj konto ↗ i twórz własne kolekcje.”) →
  „Frame 427319994” z **nagłówkiem sekcji danego breakpointu** (przeniesione instancje `9241:13424` /
  `9241:13431` / `9241:13438`; stare ramki „Frame 427319977” usunięte). Górny padding sekcji **16**
  (jak DL). DS `9631:18490` (wiersz `9631:18491`, „main” `9631:18493` przy prawej krawędzi, x 589,
  ograniczenie poziome Right), Tablet `9631:18515` (`9631:18516`, „main” `9631:18518`, x 415, Right),
  **Mobile** `9631:18540` — przełącznik i ramka obok siebie się nie mieszczą (366 px), więc **ramka
  „main” pod przełącznikiem** (odstęp 16, x 0; wiersz `9631:18541` ma 98 px; ramka ma 363 px — Hug,
  nie pełna szerokość). Makiety: DS 3327, Tablet 4427, Mobile 7243 px; nic nie nachodzi. Uwaga: w ramce
  „main” (też na DL) leży ikona **lucide/x** z pozycją absolutną x 1400 — poza ramką, niewidoczna
  (makiety przycinają treść); pewnie przycisk zamknięcia do ustawienia — nie ruszano.

- 2026-11-20 — **Figma: „Przełącznik widoku” Kafelki / Lista wygaszony (stan Disabled, krycie 40 %)**
  (prośba użytkownika) — strona „3. Zasoby/Obiekty” (`6885:93257`), wszystkie **13 kopii w makietach**:
  Cards DL `9439:24731` / DS `9044:8807` / Tablet `9044:10977` / Mobile `9044:13121`; wyniki DL
  `9439:25157`, DL (2 obiekty) `9299:44192`, DS `9173:12514`, Tablet `9173:16224`, Mobile `9173:17256`;
  brak wyników DL `9539:10894`, DS `9539:10900`, Tablet `9539:10906`, Mobile `9539:10912`. Krycie
  ustawione na instancjach (komponent bez zmian). Nie ruszano 2 wzorców w ramce dokumentacji „Lista
  obiektów - komponenty” (`8988:8238`, `8988:8247`) ani przełączników na stronie „4. Zasoby/Kolekcje”. Uwaga (bez zmian): przełącznik w DL `9536:33427` ma aktywne
  „Obiekty”, choć to strona Kolekcji.

- 2026-11-22 — **Figma: okruszki na makietach Kolekcji — „Kolekcje” → „Zasoby”** (prośba użytkownika) —
  strona „4. Zasoby/Kolekcje” (`6335:42234`): we wszystkich **16** okruszkach „KRONIK@ / Kolekcje / Kolekcje
  publiczne” drugi element zmieniony na **„Zasoby”** (teraz „KRONIK@ / Zasoby / Kolekcje publiczne”, jak
  „KRONIK@ / Zasoby / Obiekty” w Obiektach). Makiety: „Kolekcje publiczne - kafelki” Desktop 1445 / 1446 /
  1447 / 1448, ramka „Frame 427320025” `9602:42100` (8 starszych makiet, m.in. rząd `8175:…`) i rząd aktualny
  DL `9199:29821` / DS `9199:30131` / Tablet `9199:30429` / Mobile `9199:30727`. Zmieniony tylko tekst
  (styl bez zmian; okruszek węższy o ok. 10 px). Na stronie „3. Zasoby/Obiekty” nie ma już okruszków
  z „Kolekcje”. Uwaga: na DL w hero leży czerwona strzałka-adnotacja wskazująca ten element — nie ruszana.

- 2026-11-22 — **Figma: padding boczny 16 px na makietach Mobile** (prośba użytkownika) — strona
  „3. Zasoby/Obiekty” (`6885:93257`), 3 makiety Mobile: Cards `9044:12750`, wyniki wyszukiwania
  `9173:16891`, brak wyników `9173:19850`. W „Section / Hero” (`9044:12752` / `9173:16893` / `9173:19852`)
  i sekcji treści („Section / Lista obiektów” `9044:13017`, „Section / Wyniki wyszukiwania” `9173:17159`
  / `9173:20118`) padding lewy/prawy **12 → 16** (kolumna treści 366 → **358 px**; nawigacja i stopka
  miały już 16). Skutki:
  - **„Object tile”** (12 na Cards, 12 na wynikach) miały stałe 366 px — teraz stałe **358** (okładka
    358×239, Fill bez zniekształceń). Nie „Fill”: lista „Objects list” to poziomy układ z zawijaniem,
    „Fill” dzieliłby rząd między kafelki.
  - **Filtry** („Filtry / pasek (wariant 3)”, 5 pól) 179 → **175 px**, żeby nadal stały po dwa w rzędzie
    (175 + 8 + 175 = 358); przy 179 łamały się po jednym.
  - Wysokości: Cards 7775 → 7711, wyniki 8217 → 8153, brak wyników bez zmian (2790).
  - Pasek kategorii („Zakładka / …”) nadal celowo wystaje w prawo (przewijany) — bez zmian.
  - Nie ruszano makiet Mobile na innych stronach (np. „4. Zasoby/Kolekcje” `9199:30727` ma nadal 12).

- 2026-11-22 — **Figma: odstępy między kafelkami 16 px** (prośba użytkownika) — strona „3. Zasoby/Obiekty”
  (`6885:93257`), wszystkie **9** list „Objects list” (poziomy układ z zawijaniem): Cards DL `8670:5146` /
  DS `9044:8822` / Tablet `9044:10992` / Mobile `9044:13136`; wyniki DL `9439:25172`, DL (2 obiekty)
  `9299:44207`, DS `9173:12529`, Tablet `9173:16239`, Mobile `9173:17271`. Odstęp poziomy i pionowy
  **12 → 16**. Szerokość „Object tile” (stała, przeliczona tak, by liczba kolumn została ta sama):
  DL 4 kol. 321 → **318**, DS 3 kol. 309 → **306,666** (952 nie dzieli się równo), Tablet 2 kol.
  383 → **381**, Mobile 1 kol. **358** (bez zmian). Okładki trzymają proporcje 3:2 (318×212, 306,67×204,44,
  381×254, 358×238,67). Wysokość kafelków Hug. Makiety nie nachodzą na sąsiednie. Nie ruszano: kopii
  zapasowej (odłączone karty) ani list kolekcji na stronie „4. Zasoby/Kolekcje” (tam nadal 12).

- 2026-11-22 — **Figma: odstępy między kafelkami 16 px — także w Kolekcjach** (prośba użytkownika) — strona
  „4. Zasoby/Kolekcje” (`6335:42234`), wszystkie **20** list (12 → **16** w poziomie i pionie):
  - **15 list „Collection tile”**: rząd aktualny DL `9199:30116` (4 kol., 321 → **318**), DS `9199:30414`
    (3 kol., 309,33 → **306,666**), Tablet `9199:30712` (2 kol., 383 → **381**), Mobile `9199:31015`
    (pionowa lista, kafelki Fill 366 — tylko odstęp); stary rząd `8175:4930` / `8175:8483` / `8175:9591` /
    `8175:10446`; „Kolekcje publiczne - kafelki” 1444 `6335:42571`, 1446 `9228:100615`, 1024 `6335:43060`,
    Tablet 810 `6335:43439`, Mobile 390 `6335:43672`; ramki „Frame 427319993” `9228:101444` i `9317:45404`
    (2 kafelki). Listy 3-kolumnowe na 1320: 432 → **429,333**.
  - **5 list „Object tile”** (kopie makiet Obiektów na tej stronie): wyniki DL `9199:34562`, Cards DL
    `9536:33812` (318), DS `9536:34205` (306,666), Tablet `9536:34598` (381), Mobile `9536:34991` (366,
    tylko odstęp — kolumna na tej stronie nadal 366, padding Mobile tu 12).
  - Liczba kolumn bez zmian, okładki bez zniekształceń, kafelki Hug w pionie; 20 makiet nie nachodzi na siebie.

- 2026-11-22 — **Figma: „Przełącznik widoku” krycie 40 % na stronie „4. Zasoby/Kolekcje”** (`6335:42234`;
  prośba użytkownika; to samo co 2026-11-20 na Obiektach). Na stronie jest **14** instancji; 6 miało już
  40 % (m.in. nowe makiety użytkownika „Kolekcje publiczne - kafelki - Desktop 1449” `9657:63377`, DS
  `9657:64762`, Tablet `9657:65068`, Mobile `9657:65374`, „Desktop Large – wyniki wyszukiwania” `9657:58553`),
  pozostałe **8** ustawione na 40 %: Desktop 1447 `9317:45390`, rząd aktualny DL `9612:18422` / DS
  `9617:18437` / Tablet `9617:18443` / Mobile `9617:18449`, oraz DS `9657:55650`, Tablet `9657:55956`,
  Mobile `9657:56016`. Krycie na instancjach, komponent bez zmian. Kopie makiet Obiektów (`9536:…`) nie
  leżą już na tej stronie (usunięte przez użytkownika).

- 2026-11-22 — **Framer: strona „Kolekcje” (`TaU5NR1T7`) zaktualizowana wg makiet Figmy** (prośba użytkownika;
  wzór: rząd aktualny na „4. Zasoby/Kolekcje”, ramka `9725:19869`, 4 breakpointy). Zmiany od razu w `main`
  (bez brancha), **strona nieopublikowana**. Co zmieniono:
  - Okruszki „KRONIK@ / **Zasoby** / Kolekcje publiczne” (Tablet i Mobile miały własną kopię tekstu —
    poprawione osobno). Tytuł hero **„Przeglądaj kolekcje”**, opis pod tytułem ukryty.
  - **Wyszukiwarka przeniesiona do hero** pod tytuł (odstęp 24): szerokość 652 / 629 / 584 px / pełna
    (Mobile, wys. 52), placeholder „Wyszukaj w kolekcjach” (#656766), pole „Sortuj według” 203 px, przycisk
    lupy 50 px (Mobile 46, samo „v” bez napisu). Stara siatka „wyszukiwarka + wypełniacz” `SbLNRBp1Y` ukryta.
  - **Pod hero** (wiersz `C3RRpKDkJ`, góra 12): nowy **przełącznik „Obiekty / Kolekcje”** (zwykłe ramki,
    nie komponent: zakładki 69×32, aktywna „Kolekcje” z kreską 3 px #1A1A1A, linia bazowa 1 px #999; presety
    „Button Thin” / „Button Active”; „Obiekty” **bez linku** — brak strony Obiektów we Framerze) + **ramka
    informacyjna** po prawej (Hug, padding 12/16, tło białe 80 %, ramka #E5E5E5, bez zaokrągleń, przycisk „×”
    ukryty jak w makiecie). Komponent „In-body link z strzałką v2” (tekst „Zaloguj się lub zarejestruj”, użyty
    też na „Przyciski – przegląd”) **nie zmieniany** — w ramce ukryty, a w jego miejsce lokalny link
    **„Zarejestruj konto” ↗** (ten sam cel `/moje-konto`). Mobile: przełącznik nad ramką (odstęp 16), ramka
    z paddingiem 12, by tekst zmieścił się w jednej linii.
  - **Pasek wyników** nad siatką (odstęp 16): „12 kolekcji” (statyczny tekst), „Sortowanie” 48 px (ikony Lucide
    Arrow Up Down / Chevron Down, „Alfabetycznie (A–Z)” preset „Body 4 Bold” #1A1A1A), „Przełącznik widoku”
    Kafelki / Lista krycie 40 %. Mobile: przełącznik (same ikony, 40×40) nad sortowaniem, licznik po lewej na dole.
  - **Siatka kolekcji**: Desktop Large **4 kolumny** (było 3), odstępy **16** na wszystkich breakpointach.
  - Odstępy: hero→wiersz 12, wiersz→„Kolekcje publiczne” 100, nagłówek→pasek wyników 80 (Mobile 60),
    lista→stopka 140 / 140 / 120 / 100.
  - **Stan startowy = przed wyszukaniem** (zmienna „Stan Wyszukiwania” 1 → **0**); blok „Wynik wyszukiwania”
    i tytuł „Pozostałe” widoczne tylko przy stanie 1 (wcześniej blok był widoczny zawsze, a „Pozostałe”
    przy stanie 0). Przełączniki stanu leżą w ukrytym „Search row” — prototyp wyszukiwania na widocznej
    stronie nic nie przełącza.
  - Diagnostyki, które **były wcześniej** i nie są ruszane: akcje „Set Variable” w ukrytym „Search row”
    odwołują się do usuniętej zmiennej `RAB75BF1M`; „tytuł sekcji” na Tablecie i Mobile ma wariant „1440”
    (linter sugeruje Tablet / Phone); nakładanie się ramek na canvasie.

- 2026-11-22 — **Przyciski nieaktywne: krycie 40 % → 50 %** w Figmie i we Framerze (prośba użytkownika; zasada
  w „Stałe zasady projektowe” zaktualizowana). Przeszukane wszystkie bieżące strony Figmy (bez stron ❌ i spod
  „NIEAKTUALNE”, bez stron ikon / grafik / e-maili). Zmienione **50** elementów w Figmie:
  - „Buttons” (`5360:39838`): „Button – disabled” ×4, „para” (Anuluj / Zapisz), przykłady w „Specyfikacja
    przycisków” (Edytuj, Dodaj obiekt, Rozmiar czcionki), wzorzec „Przycisk Dodaj do kolekcji” Styl=W ramce,
    Stan=Nieaktywny (`8981:8170`);
  - „linki i tertiary” (`9258:24783`): Usuń / Publikuj / Ukryj (3);
  - „3. Zasoby/Obiekty”: 13 × „Przełącznik widoku” + instancja „Dodaj do kolekcji” w ramce komponentów
    (`8988:8273`, krycie przejęła ze wzorca);
  - „4. Zasoby/Kolekcje”: 12 × „Przełącznik widoku”;
  - „9. Zarządzanie obiektami” (`5239:35351`): Usuń / Publikuj / Ukryj ×4 (12).
  Pominięte: ramka „OLD MOBILE” (`1132:8612`, „7. Moje konto”) — to nie przycisk. Framer: „Przełącznik widoku”
  na stronie „Kolekcje” (`xrG4ybpUO`, wszystkie breakpointy) — jedyny element z kryciem 40 % w projekcie.

- 2026-11-23 — **Figma: propozycje podziału dropdownów w pasku „Subnav”** (prośba użytkownika) — strona
  „NAWIGACJA II” (`6785:11870`), pasek `9767:25074` w „Navi II - Desktop Large” (`9767:24513`; „Edycja treści”,
  „Zarządzanie”, „Pozyskiwanie zasobów”, „Moja instytucja”). **Oryginał bez zmian.** Pod nim ramka
  **„Pasek – propozycje podziału dropdownów (do wyboru)”** `9779:5969` (x −1383, y −10400) z kopiami paska
  (zwykłe ramki): **0** obecnie · **A** pionowe kreski 1×20 px (#1A1A1A 20 %, odstęp 20) · **B** osobne
  ramki Secondary (biel, ramka #1A1A1A 80 %, 46 px, padding 16, odstęp 8) · **C** osobne jasne ramki
  (biel, ramka #E5E5E5, jak pole „Wybierz jednostkę”) · **D** jedna biała grupa #E5E5E5 z przegródkami
  na pełną wysokość (segmenty, jak „Przełącznik widoku”) · **E** ikony Lucide 18 px przed nazwami
  (file-pen-line, settings, folder-input, building-2), odstęp 36. Czeka na wybór użytkownika.
  Użytkownik sam wprowadził wariant **E (ikony)** w pasku — teraz to **Subnav `9767:33573`** (Container `9767:33574`).

- 2026-11-23 — **Figma: „Subnav” — dopracowanie odstępów i stylu** (prośba użytkownika: „spacing niedopracowany”).
  Oryginał `9767:33573` **bez zmian**; na lewo od „Navi II - Desktop Large” ramka **„Subnav — dopracowanie odstępów
  (przed / po)”** `9789:6055` (x −3023, y −10904): „Przed” = kopia obecnego, „Po” = kopia dopracowana `9789:6103`.
  W „Po”: pasek 72 px (padding 12 + kontrolki 48, jak „Sortowanie” / „Przełącznik widoku”); pole „Wybierz jednostkę”
  260 × 48, padding 0/16 wyśrodkowany, biel 100 %, ramka #E5E5E5 100 %, placeholder styl **Button Thin** #656766;
  pozycje — styl **Button**, ikona–tekst 8, tekst–strzałka 4, **między pozycjami 40** (było 28), ikony i strzałki
  #1A1A1A, wszystko wyśrodkowane w pionie (bez paddingu 2 px w „Chevron wrap”), pole klikalne pozycji na pełną
  wysokość 48 (niewidoczne). Prawa krawędź równa z „Anna Sobczak”. Czeka na akceptację.

- 2026-11-23 — **Figma: menu konta „Anna Sobczak” — stan otwarty** (prośba użytkownika) — strona „NAWIGACJA II”,
  instancja **„Navi Kronika”** `9767:33430` (x −1343, y −11662). W tej instancji (override, komponent bez zmian)
  przycisk „Anna Sobczak” (`I9767:33430;7724:24882`) dostał stan otwarty: tło biel + #1A1A1A 6 % (zasada hover
  secondary), strzałka podmieniona na **lucide/chevron-up**. Pod przyciskiem (4 px niżej, wyrównana do jego prawej
  krawędzi) ramka **„Menu konta – rozwinięte (Anna Sobczak)”** `9796:7538` (na stronie, nie w instancji) — styl jak
  „Dymek” z wzorców dropdownów (`9767:33921`): 260 px, biel, ramka #E5E5E5, zaokrąglenie 4, cień 0/0/3 czarny 20 %,
  pozycje 38 px (padding 11/8/12/12, styl **Button**), separatory #E5E5E5 (padding 4/6) na pełną szerokość.
  Kolejność (zmieniona względem listy użytkownika — „Wyloguj się” na końcu, jak zwykle w menu konta):
  Moje konto · Moje zgłoszenia · Moje kolekcje · Moje adnotacje | Rejestracja instytucji | Wyloguj się.
  **Poprawka tego samego dnia** (użytkownik: „odrobinę ściśnięte w pionie”): pozycje 38 → **44 px** (padding
  14/15 zamiast 11/12, cel kliknięcia ≥ 44), separatory padding 4/6 → **8/8**; lista ma teraz 316 px wysokości.
  Uwaga: wzorcowe „Dymki” (`9767:33921`) nadal mają 38 px — do ujednolicenia, jeśli 44 zostaje.
  **Druga poprawka** (użytkownik: 44 „za bardzo, coś pomiędzy”): pozycje **40 px** (padding 12/13), separatory
  **6/6**; lista 284 px. Aktualne wartości = te.
  **Treść (prośba użytkownika):** pierwsza grupa ma nagłówek kategorii **„Moje konto”** (14/500 #656766, bez stylu
  tekstu — jak etykiety grup w „Dymku” mobilnym; ramka „Label Moje konto” `9799:6066`, padding 8/8/4/12), pod nim
  **Ustawienia konta · Zgłoszenia · Kolekcje · Adnotacje**; dalej Rejestracja instytucji | **Wyloguj się na czerwono
  #9A1C31** (Kronika Red). Lista 310 px. Na stronie leży też kopia użytkownika `9767:33963` (stara treść) — nie ruszana.
  **Wersja aktualna = kopia użytkownika `9767:33983`** w „Navi II - Desktop Large” (`9767:24513`), z jego poprawkami
  (kreska pod „Moje konto”, inne paddingi). Na jego prośbę **dwie dolne kreski jak ta pod „Moje konto”**: wcięte
  15 px z obu stron (szer. 228, #E5E5E5) — padding L/P 15 w „Separator” `9767:33995` i `9767:34000`. Moja wersja
  `9796:7538` (przy instancji `9767:33430`) jest starsza i nie ma tych zmian.
  **Nagłówek kategorii „Moje konto” (`9767:33986`) → styl „Uppercase S”** (13/450, wersaliki, tracking 2 %), kolor
  #656766 (prośba użytkownika: ma wyglądać jak nazwa kategorii, nie link). Uwaga: górna nawigacja też ma wersaliki
  (14/450, czarne, klikalne) — od linków odróżnia go mniejszy rozmiar i szary kolor.
  **Kreska pod „Ustawienia konta”** (prośba użytkownika): „Separator” `9805:6066` (kopia dolnego separatora, padding
  6/6, kreska 228 px #E5E5E5 w tym samym miejscu co pozostałe). Lista 342 px. Użytkownik sam dodał kreskę nad
  „MOJE KONTO” (`9767:34014`) — nie ruszana.
  **Porządki w warstwach (prośba użytkownika; treść i układ wg jego wersji — bez nagłówka „MOJE KONTO”, pozycje
  „Moje zgłoszenia / kolekcje / adnotacje”):** jednolity auto‑layout: ramka menu (V, padding 12/8/12/8, gap 0) →
  „Grupa – Konto” / „Grupa – Moje zasoby” / „Grupa – Instytucja” / „Grupa – Wylogowanie” (V, bez paddingu) →
  „Pozycja – <nazwa>” (H, padding 10/8/10/12, wys. 35, bez tła) → tekst (styl Button). Między grupami „Separator”
  (V, padding 2/7/2/7, kreska 228 × 1 #E5E5E5, x 16). Usunięte zbędne ramki („Moje”, „Frame 427320025”,
  „Instytucja”, „Wyloguj”) i białe tła wewnętrznych ramek. **Odstęp tekst–kreska i kreska–tekst = 12 px przy
  każdej kresce** (wcześniej przy ostatniej 12/14); margines góra/dół menu do tekstu 23/23. Menu 260 × 251.

- 2026-11-23 — **Figma: menu boczne Mobile — gdzie dać linki konta** (prośba użytkownika: Moje zgłoszenia, Moje
  kolekcje, Moje adnotacje, Rejestracja instytucji; „Ustawienia konta” = obecny czarny przycisk „Moje konto”).
  Strona „NAWIGACJA II”, ramka **„Menu boczne Mobile — gdzie dać linki konta (propozycje)”** `9816:6120`
  (x −1343, y −8700, pod ramką z makietami Tablet/Mobile `9767:36131`). Kopie „Mobile - zalogowany” (`9767:35466`,
  oryginał bez zmian; w kopiach „Drawer Mobile (zwinięte)” przestawiony z Absolute do układu, ramki wysokie na
  treść, czerwona linia = dół ekranu 844): **Teraz** `9816:6129` · **A** lista „MOJE ZASOBY” (Uppercase S #656766)
  pod przyciskami konta, wiersze jak pod‑lista „O nas” `9816:6201` · **B** rozwijana pozycja „MOJE ZASOBY” jako
  pierwsza w nawigacji (kopia akordeonu „O nas”, stan rozwinięty) `9816:6353` · **C** imię i nazwisko ze strzałką
  rozwija to samo menu co desktop (Ustawienia konta | Moje… ×3 | Rejestracja | Wyloguj się czerwony), przyciski konta
  ukryte, stan rozwinięty `9816:6509`. Rekomendacja Claude: C (spójne z desktopem, zwinięte najkrótsze), alternatywa B.
  Czeka na wybór; potem Tablet (drawer 580).

- 2026-11-23 — **Figma: rozwinięte sekcje paska „Subnav”** (prośba użytkownika, lista pozycji od niego). Wzór:
  „Navi II - Desktop Large” `9767:37402` (x −3501, y −10945; z „Subnav — dopracowany”) — **bez zmian**. Pod nim
  (odstęp 80) **4 kopie 1440 × 700**, w każdej jedna sekcja otwarta (strzałka w górę, lista 4 px pod polem klikalnym,
  kolumna tekstu wyrównana do ikony; ostatnia dosunięta do prawej krawędzi treści 1380):
  „… — Edycja treści (rozwinięte)” `9830:7044` · „… — Zarządzanie” `9830:7444` · „… — Pozyskiwanie zasobów” `9830:7839`
  · „… — Moja instytucja” `9830:8228`. Listy = styl menu konta: 260 px, padding 12/8, biel, ramka #E5E5E5, r 4, cień
  0/0/3 20 %, pozycje 35 px (10/8/10/12, styl Button), separator 2/7/2/7. Pozycje:
  Edycja treści — O portalu, Aktualności, Pomoc, Instytucje, Kontakt | Regulamin, Polityka prywatności i RODO
  (nazwa robocza), Deklaracja dostępności; Zarządzanie — Użytkownicy, Zgłoszenia, Instytucje, Wnioski o rejestrację,
  Słowniki, Kolekcje, Statystyki; Pozyskiwanie zasobów — Obiekty cyfrowe, Źródła danych, Lista migracji, Manager
  plików; Moja instytucja — Dane instytucji, Obiekty instytucji, Migracje, Użytkownicy. Uwagi z listy (do dopytania
  MC, dubel „Instytucje”, znaczenie „Użytkownicy”) jako żółte notatki obok list. Menu konta użytkownika `9767:33983`
  już nie istnieje na stronie — listy zbudowane od zera według jego wymiarów.

- 2026-11-23 — **Figma: drugi pasek „Subnav” — instytucja partnerska** (prośba użytkownika: „drugi pasek dla innego
  usera”). Kopia wzoru `9767:37402` pod czterema makietami rozwiniętych sekcji: **„Navi II - Desktop Large — instytucja
  partnerska — Zarządzanie (rozwinięte)”** `9835:9490` (x −3501, y −7288, 1440 × 457). Sekcje z ikonami Lucide 18 px:
  **Obiekty instytucji** (lucide/images) i **Migracje** (lucide/arrow-right-left) — zwykłe linki, bez strzałki;
  **Zarządzanie** (settings) — jedyny dropdown, pokazany rozwinięty: Dane instytucji, Użytkownicy (lista `9835:9871`,
  ten sam styl co pozostałe, dosunięta do prawej krawędzi 1380). Żółta notatka: wg notatki „DLA PARTNERSKICH” na
  stronie „Zarządzanie” tylko dla administratorów lokalnych; ikony do akceptacji.

- 2026-11-23 — **Figma: stan aktywny (otwarty) pozycji „Subnav”** wg wzoru użytkownika „Makieta” `9767:39134`
  (stary przycisk „Zarządzanie”): tło **#E6E6E6**, ramka **1 px #D4D4D4** (inside), wysokość **34**, 12 px poza
  treść pozycji z każdej strony, bez zaokrągleń. Dodane we **wszystkich 5** makietach rozwiniętych sekcji
  (`9830:7044`, `9830:7444`, `9830:7839`, `9830:8228`, `9835:9490`) jako prostokąt „Tło – aktywny” (Absolute, pod
  treścią pozycji — układ paska bez zmian). Lista przesunięta **4 px pod ramkę** i wyrównana do jej lewej krawędzi
  (przy ostatniej pozycji — do prawej). We wdrożeniu: padding 0/12 na każdej pozycji, tło tylko w stanie otwartym.
  Poprawka: ramka była **ucinana** (przycinanie treści w „Nav2 links”, „Container” i „Subnav — dopracowany”) —
  w tych 5 makietach „Clip content” wyłączone, ramka widoczna w całości.

- 2026-11-23 - Prośba użytkownika: bez długich myślników „—” w tekstach Claude (zasada w głównym `CLAUDE.md`).
  W Figmie (strona „NAWIGACJA II”) w ramkach od Claude zamienione „—” → „-”: 8 tekstów i 19 nazw warstw
  (ramki `9779:5969`, `9830:7044`, `9830:7444`, `9830:7839`, `9830:8228`, `9835:9490`, `9796:7538`). Ramek
  `9789:6055` (Subnav przed/po) i `9816:6120` (menu boczne Mobile - propozycje) już nie ma na stronie.

- 2026-11-23 - **Figma: „Wzór zachowania paska” (MC) zaktualizowany** (prośba użytkownika) - strona „NAWIGACJA II”,
  ramka `9767:39525` (x 1600, y −8170). Kopia zapasowa starej wersji: **„Wzór zachowania paska - stara wersja (kopia
  zapasowa 2026-11-23)”** `9846:9844` (x 6030, y −8170). Instancje komponentu „Subnav” (`8088:5007`, komponent bez
  zmian) zastąpione kopiami „Subnav - dopracowany” (zwykłe ramki, 72 px, przycinanie wyłączone):
  - **Desktop Large 1440** `9846:9919`: jak wzór - 4 sekcje z ikonami (Edycja treści, Zarządzanie, Pozyskiwanie
    zasobów, Moja instytucja), odstęp 40, pole jednostki 260.
  - **Desktop Small 1024** `9846:9960`: padding 36, pole jednostki **220**, odstęp między sekcjami **24** (całość
    933 z 952 px; przy 260 / 40 by się nie zmieściło).
  - **Tablet 810** `9846:10001`: 4 sekcje się nie mieszczą → pole jednostki 260 + czarny okrągły przycisk „⋮” (jak
    na Mobile) po prawej, padding 24.
  - **Mobile 390** `9846:10047`: pole jednostki na całą szerokość (Fill) + przycisk „⋮”, odstęp 12, padding 16.
  - **Mobile - menu rozwinięte** (`7741:9623`): pasek `9846:10093`; stary „Dymek” (Użytkownicy / Zarządzanie / Moje
    zasoby) usunięty, nowy **akordeon „Menu sekcji - rozwinięte”** `9846:11814` (358 px, 4 px pod polem jednostki,
    styl jak listy desktop): 4 nagłówki sekcji z ikoną i strzałką (kopie pozycji paska, padding 10/8/10/12),
    separatory między sekcjami; rozwinięte „Zarządzanie” - pozycje wcięte 38 px (tekst w linii z nazwą sekcji).

- 2026-11-23 - **Figma: menu sekcji na Mobile jako panel boczny** (prośba użytkownika) - makieta „Navi II - Mobile -
  menu rozwinięte” `9767:41642` (x 5440, y −7181). Dymek-akordeon pod paskiem (`9767:41657`) zamieniony na **panel
  boczny z prawej na całą wysokość ekranu**: „Panel boczny - menu sekcji” `9856:10211` (320 × 800, biel, padding
  20/8/16/8, odstęp 24) - u góry przycisk zamknięcia lucide/x 28 px (jak w menu głównym), pod nim „Lista sekcji”
  `9856:10215` (te same sekcje, nagłówki, pozycje i kreski co w dymku; „Zarządzanie” rozwinięte). Pod panelem
  **„Scrim”** (czarny 44 %, jak w menu bocznym na Tablet) na całej makiecie; ramka makiety przycina zawartość.

- 2026-11-24 - **Figma: paddingi list dropdown ujednolicone + komponent „Dymek”** (prośba użytkownika).
  - Strona „NAWIGACJA II”: wzór = „Dropdown – Edycja treści” `9830:7421` (padding listy **8/8/8/8**, pozycje 35 px
    10/8/10/12, separator 4/7/4/7). Pozostałe listy miały padding 12/8 → 8/8: „Dropdown – Zarządzanie” `9830:7821`,
    „Dropdown – Pozyskiwanie zasobów” `9830:8216`, „Dropdown – Moja instytucja” `9830:8605`, „Dropdown – Zarządzanie”
    (instytucja partnerska) `9835:9871`. Lista pola „Wybierz jednostkę” w instancji „Select - 1 Domyślny” `9767:41214`:
    **nadpisania w instancji** (komponent `9767:41209` na stronie Buttons bez zmian) - padding 4 → 8, pozycje
    11/8/12/14 → 10/8/10/12 (pozycja z ikoną check ma 36 px).
  - Strona „Buttons”, tabela „Przyciski – przegląd”, wiersz „Linki rozwijane: Użytkownicy · Zarządzanie · Moje
    zasoby”: stara ramka „Nav - 2 Otwarty” (`8378:124736`) **usunięta**, w jej miejscu **komponent główny „Dymek”**
    `9908:5221` (zestaw wariantów, właściwość **Stan = Domyślny / Hover**: `9908:5199` / `9908:5200`). Budowa jak wzór
    `9830:7421` (treść „Edycji treści”: 2 grupy po 4 pozycje + separator); Hover = tło pozycji „Aktualności” #F6F6F6
    (kolor hover ze starej ramki). Na makietach dropdowny nadal są zwykłymi ramkami - nie podmienione na instancje.

- 2026-11-24 - **Figma: komponent „Przycisk paska Subnav”** (prośba użytkownika) - strona „Buttons”, ten sam wiersz
  tabeli („Linki rozwijane…”): stara ramka „hover zarządzanie” z trzema szarymi przyciskami (`8347:118514`)
  **usunięta**, w jej miejscu zestaw **„Przycisk paska Subnav”** `9915:378` (nad „Dymkiem”). Wzór = pozycje paska
  z ikonami w „Navi II - Desktop Large - Edycja treści (rozwinięte)” (`9830:7050`). Warianty **Stan = Domyślny**
  `9915:363` / **Otwarty** `9915:370`. Budowa: padding 8/12, wys. 34, ikona Lucide 18 px (kreska 1,5) + tekst
  (styl Button), odstęp 8, strzałka **lucide/chevron-down / chevron-up** 16 px (kreska 1,33, #1A1A1A), odstęp 4.
  Otwarty: tło #E6E6E6, ramka 1 px #D4D4D4 inside (nie wlicza się do układu - oba warianty 157 × 34). Właściwości:
  **Etykieta** (tekst), **Ikona** (podmiana instancji), **Strzałka** (wł./wył. - zwykłe linki bez listy, np.
  „Obiekty instytucji”). Przy wstawianiu do paska odstęp między przyciskami **16** zamiast 40 (padding 12 + 12
  jest już w przycisku). Makiety na „NAWIGACJA II” nadal mają zwykłe ramki - nie podmienione.

- 2026-11-24 - **Figma: makiety „NAWIGACJA II” na kopiach komponentów** (prośba użytkownika). Przyciski paska
  (ramki „Nav item / …” / „Pozycja - …”) zastąpione instancjami **„Przycisk paska Subnav”** (`9915:378`, nazwy
  „Przycisk - <etykieta>”, etykieta/ikona/strzałka ustawione właściwościami; otwarta sekcja = wariant Otwarty,
  prostokąty „Tło – aktywny” zniknęły razem ze starymi ramkami) w 8 paskach: „Navi II - Desktop Large” `9767:37402`,
  5 makiet rozwiniętych (`9830:7044`, `9830:7444`, `9830:7839`, `9830:8228`, `9835:9490`) i we „Wzorze zachowania
  paska” Desktop Large `9846:9919` + Desktop Small `9846:9960`. Odstęp w „Nav2 links”: 40 → **16** (Desktop Small
  24 → **0**), bo padding 12 jest w przycisku - odległości między treściami bez zmian. Skutek: cała grupa
  przesunęła się o 12 px w lewo; zamknięta ostatnia sekcja kończy się 12 px przed krawędzią 1380, a tło otwartej
  sekcji sięga do 1380 (równo z „Anna Sobczak”).
  Listy rozwinięte zastąpione instancjami **„Dymek”** (Stan Domyślny; `9926:5436`, `9926:5457`, `9926:5478`,
  `9926:5499`, `9926:5520`, stare nazwy „Dropdown – …”): teksty pozycji nadpisane, zbędne pozycje / druga grupa /
  separator ukryte (Zarządzanie 7 pozycji = grupa 1 + 3 z grupy 2 bez separatora). Listy i żółte notatki
  przesunięte o −12 px (lista 4 px pod przyciskiem, wyrównana do jego lewej krawędzi, przy ostatniej sekcji do prawej).
  Bez zmian: paski Tablet / Mobile (tylko pole jednostki + „⋮”), panel boczny menu sekcji na Mobile, stary
  komponent „Subnav” `8088:5007`, lista pola „Wybierz jednostkę” (osobny komponent Select).

- 2026-11-24 - **Figma: strzałka ostatniej sekcji paska równo z „Anna Sobczak” + ta sama strzałka w menu konta**
  (prośba użytkownika).
  - 8 pasków Subnav (te same co wyżej): padding prawy ramki „Subnav…” 60 → **48** (Desktop Small 36 → **24**), lewy
    bez zmian. Prawa krawędź rysunku strzałki ostatniej sekcji = prawa krawędź ramki „Anna Sobczak” (sprawdzone
    pomiarem; tło otwartej ostatniej sekcji wystaje 16 px poza tę krawędź). Listy „Dymek” i żółte notatki w 5
    makietach rozwiniętych przesunięte o +12 px (dalej 4 px pod przyciskiem, wyrównane jak wcześniej).
  - **Komponent „Navi Kronika”** (`6075:40683`, wariant **Zalogowany** `7724:24804`, strona „- KOMPONENTY - nowe
    (robocze)”): strzałka przy „Anna Sobczak” (`7724:24885`) podmieniona z lokalnej lucide/chevron-down 18 px
    (kreska 2, #222) na **tę samą co w „Przycisk paska Subnav”**: lucide/chevron-down z biblioteki, 16 px, kreska
    1,33, #1A1A1A. Zmiana w komponencie głównym - dotyczy wszystkich 21 kopii (NAWIGACJA I / II / II 2, Lista
    Instytucji, 9. Zarządzanie obiektami, 3. Zasoby/Obiekty - OLD, linki i tertiary); żadna nie miała własnej
    strzałki (sprawdzone). Przycisk węższy o 2 px (156 → 154).

- 2026-11-24 - **Figma: stan Hover w „Przycisk paska Subnav”** (prośba użytkownika: spójny z podobnymi przyciskami
  na „Buttons”). Hovery na „Buttons”: przyciski Secondary/pola (Sortowanie, Podpowiedź wyszukiwania, Wyloguj się)
  = **nakładka #1A1A1A 6 %** na tło, ramka bez zmian; „Dodaj do kolekcji” = to samo w granacie (#193680 6 %); linki
  tekstowe (Czytaj więcej, Zobacz wszystkie, Tabela) = podkreślenie; pozycja „Dymka” = tło #F6F6F6; czarny „Moje
  konto” = #333. Wybrane: **Hover = tło #1A1A1A 6 %, bez ramki** (reszta jak Domyślny). Na pasku #F4F4F4 daje to
  ok. #E7E7E7 - prawie ton stanu Otwarty (#E6E6E6); Otwarty różni się ramką #D4D4D4 i strzałką w górę.
  Zestaw na „Buttons” ma teraz ID **`9891:51708`** (Domyślny `9891:51709`, **Hover `9938:361`**, Otwarty
  `9891:51714`; tło zestawu #F6F6F6, r 5, ikona krycie 80 % - zmiany użytkownika), w ramce `9923:51730` z podpisami
  Domyślny / Hover / Wybrany (podpisy w ramkach 197 px = rozstaw wariantów). Zestaw `9915:378` z poprzedniej wersji
  **nie istnieje** - 31 przycisków na makietach „NAWIGACJA II” wskazuje na usunięty komponent (nie dostaną hovera,
  dopóki nie zostaną przepięte na `9891:51708`).

- 2026-11-24 - **Figma: przyciski paska na makietach przepięte na komponent z „Buttons”** (prośba użytkownika).
  31 instancji „Przycisk - …” na „NAWIGACJA II” (8 pasków) wskazywało na usunięty zestaw `9915:378` - podmienione
  na „Przycisk paska Subnav” `9891:51708` (Domyślny / Otwarty jak wcześniej), etykiety, ikony i strzałki
  przeniesione właściwościami (sprawdzone wszystkie 31). Wygląd bez zmian poza kryciem ikon 80 % (z komponentu).
  Audyt strony: instancje ze strony „Buttons” = Przycisk paska Subnav ×31, Dymek ×5, Select ×1; pozostałe
  instancje to komponenty z „- KOMPONENTY - nowe (robocze)” (Navi Kronika ×7, gov_top_bar ×7, Podwójna nawigacja ×4)
  i ikony Lucide z biblioteki.

- 2026-11-24 - **Figma: komponent „Przycisk Panel” (okrągły „⋮”)** (prośba użytkownika) - strona „Buttons”, wiersz
  tabeli „Przycisk Panel” (`8347:118486`): ramki „Default” / „Open” zastąpione zestawem **„Przycisk Panel”**
  `9945:13664` (w ramce „Przycisk Panel - warianty” `9945:13654` z podpisami): **Stan = Domyślny** `9945:13658`
  (biel, ramka 1 px #E1E1E1, ikona lucide/ellipsis-vertical 22 px #1A1A1A) / **Otwarty** `9945:13661` (tło #0A0A0A,
  ikona biała); 40 × 40, r 20. Tło zestawu #F6F6F6, r 5 (jak „Przycisk paska Subnav”). Kolumna „Podgląd” w tym
  wierszu miała stałe 163 px i ucinała zestaw - teraz „Fill” jak w innych wierszach.
  Makiety „NAWIGACJA II” - 3 przyciski zamienione na instancje: pasek Tablet `9945:13669` i Mobile `9945:13672`
  („Wzór zachowania paska”, Domyślny) oraz „Navi II - Mobile - menu rozwinięte” `9945:13675` (Otwarty; wcześniej
  kropki z elips, teraz ikona Lucide). Stary komponent „Subnav” `8088:5007` ma własny przycisk - bez zmian.
  Na stronie „NAWIGACJA II 2” jest jeszcze 7 takich przycisków jako zwykłe ramki - nie ruszane.

- 2026-11-24 - **Framer: stopka na szerokich ekranach** (prośba użytkownika, Home „Duży desktop”) - komponent
  „Footer desktop” (`C2z0HEoS0`), ramka „Frame 427319873” (`I8xVLP_7s`, w wariancie „Primary Large”, dziedziczą
  pozostałe warianty): maks. szerokość **1800 → 1600 px**. Sekcje strony głównej mają maks. 1720 px i padding 60
  (kolumna treści 1600 px, wyśrodkowana), a stopka ma padding 60 - teraz treść stopki zaczyna się przy tej samej
  lewej krawędzi co treść strony także powyżej 1720 px (sprawdzone: 2200 px → 300 px, 3000 px → 700 px; wcześniej
  przy 2200 px było 200 px). Do 1720 px wygląd bez zmian. Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer: jedna szerokość kolumny treści na szerokich ekranach** (decyzja użytkownika: ujednolicić) -
  zasada: sekcje / ramki z treścią mają **maks. 1720 px + padding 60** (kolumna 1600 px), jak Home, Instytucje,
  Moje konto i stopka. Zmienione 1920 → 1720 px (w głównym breakpoincie, pozostałe dziedziczą):
  „O portalu” (Desktop Large) - „Section / Portal overview” `HxnHSX2vO`, „Section / Safety and archiving” `IoaTRC3uh`,
  „Section / Learn more” `Mm3xRNzW0`, plus treść hero „inside” `MLvQTY5XU` (wcześniej bez limitu); „Kolekcje”
  (Desktop Large) - hero „inside” `TO6NnIH3K`, wiersz pod hero `C3RRpKDkJ`, „main” `zOmqRBR29`. Tła (hero, belki)
  zostają na całą szerokość. Przy 1440 px i węższych wygląd bez zmian (zrzuty sprawdzone). Nie ruszano ukrytego
  „Notice banner” `lNQ_e1F87` w „Kolekcjach” (padding 60, bez limitu). Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer: nawigacja nie skacze na boki przy zmianie tła** (prośba użytkownika, nagranie ekranu) -
  komponent „Navi” (`SWJhT9Gb9`): przy przewijaniu na górę wariant „Desktop Large White BG” (`Mymr8EEp_`) zmienia
  się w „Desktop Large Translucent” (`ZSUKrGPol`) i linki „O NAS … POMOC” + kreska przesuwały się o ok. 80 px.
  Powód: w białym wariancie linki to instancje „Przycisk nav rozwijany” (`Wh6ZYci5u`, padding 12/8/12/12) i ramki
  „… (hover)” (padding 12) z odstępem 4 px, a odstęp przed kreską 79 px; w przezroczystym zwykłe teksty z odstępami
  20/22 px i 52 px. Poprawka **tylko w wariancie Translucent** (biały bez zmian, jego odstępy wynikają z tła hover):
  grupa linków `q2GapG2v8` odstęp 20 → **24**, „navi_links” `EWfMoUp8s` odstęp 22 → **28** + padding prawy **12**,
  „navi-right” `z7DF8rOdH` odstęp 52 → **79**. Teraz teksty i kreska stoją w obu wariantach w tych samych miejscach
  (zrzuty: O NAS 579, ZASOBY 667, INSTYTUCJE 770, POMOC 886, kreska 1031 px przy 1440). Para wariantów 1024
  („Desktop Small Translucent” / „Desktop White BG”) nie miała różnic. Zasada: przy zmianie odstępów w jednym
  wariancie nawigacji poprawić drugi tak, by położenie tekstów się zgadzało. Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer: lista „Wybór instytucji” na Home zamknięta na canvasie** (prośba użytkownika: nie chce
  widzieć rozwiniętej listy w przestrzeni roboczej). Instancja komponentu „Wybór instytucji” (`LR_e0lpcL`, warianty
  „Zamknięty” `zrmunORyP` / „Otwarty” `hV15UgTcR`) w wyszukiwarce hero na Home, breakpoint „Duży desktop”
  (`XjMbofAH4B48TPUa6Q`), miała nadpisany wariant „Otwarty” - na stronie ≥ 1440 px lista byłaby rozwinięta od razu
  po wejściu. Ustawiony „Zamknięty” jak na pozostałych breakpointach. Zasada: instancje list rozwijanych na stronach
  zawsze w wariancie zamkniętym (stan otwarty tylko w komponencie). Na stronie projektowej „Design” (`G3pEUaHiE`,
  ramka „Duzy desktop”) jest jeszcze instancja `GD9OeDtos` w wariancie „Otwarty” - nie ruszana (do decyzji).
  Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer, Home: tekst w „Otwarte zasoby nauki i kultury”** (prośba użytkownika: pogrubiona fraza nie
  może łamać się na dwie linie). Tekst `TrlUpls2C` („Opis portalu”, preset „Body 1 - tekst długi L”) zmieniony z
  „Zapewniamy bezpłatny dostęp do ponad **19 milionów obiektów** cyfrowego dziedzictwa narodowego.” na
  „**Ponad 19 milionów obiektów** cyfrowego dziedzictwa narodowego udostępniamy bezpłatnie.” - pogrubienie na
  początku, więc zawsze w pierwszej linii (wcześniej łamało się po „19” na Desktop 1024 i Mobile). Sprawdzone
  na zrzutach wszystkich 4 breakpointów. Zmiana od razu w `main`, nieopublikowana.
  **Zmiana 2026-11-24 (użytkownik: „udostępniamy bezpłatnie” na końcu źle brzmi):** obecny tekst „Bezpłatny dostęp do
  ponad **19 milionów obiektów** cyfrowego dziedzictwa narodowego.” („ponad” bez pogrubienia i zwykła spacja po nim -
  prośba użytkownika: „ponad” zostaje w pierwszej linii) - pogrubiona fraza sklejona twardymi spacjami,
  więc nigdy się nie łamie, tylko przechodzi w całości do następnej linii (Desktop 1024 / Tablet / Mobile: 3 linie,
  Duży desktop: 2 linie). Sprawdzone na zrzutach.

- 2026-11-24 - **Audyt wizualny / typograficzny Home** (wyniki, nic poza tekstem wyżej nie zmieniano):
  wszystkie widoczne teksty na stronie (20) mają preset tekstu, font wszędzie Aspekta; nagłówki sekcji, nawigacja
  i stopka w komponentach. Znalezione niekonsekwencje - lista w „Do zrobienia” (punkt „Audyt Home”).

- 2026-11-24 - **Framer: poprawki z audytu Home (punkty 4, 5, 7)** (decyzja użytkownika):
  - Nagłówki jak w zdaniu: „Dołącz do nas” (`wYthHJl_L` + jego repliki na Tablet / Duży desktop / Mobile - każda ma
    własny tekst, trzeba poprawiać osobno) i „Instytucje partnerskie” (instancja „tytuł sekcji” `FYQppVYVS`,
    właściwość `sxiPZlvCS`; Mobile zostaje „Instytucje”). Zasada: nagłówki sekcji zapisujemy jak zdanie (wielka
    litera tylko na początku). Nie ruszano: „Dołącz do Nas” w luźnych ramkach na stronie „O portalu” (`HNdg05rg4`,
    `xruOJLRST`, nie są breakpointami) i na stronie „Design”.
  - Stopka (komponent „Footer desktop”, tekst `Aqi8SsrEm` - każdy z 4 wariantów ma własną kopię tekstu): „w godzinach
    08:15-16:15” → „w godzinach 08:15–16:15” z półpauzą otoczoną niewidocznym znakiem łączącym (U+2060), żeby zakres
    godzin się nie łamał, i twardą spacją po „w” (bez samotnego „w” na końcu linii). Wynik: Tablet / Mobile 2 linie,
    Desktop 1024 / Duży desktop 3 linie („Czynna w dni robocze / w godzinach / 08:15–16:15”), nigdzie nie rozdziela
    zakresu. Stopka jest wspólna, więc zmiana działa na wszystkich stronach.
  - Usunięte ukryte (na wszystkich breakpointach) stare sekcje Home: „Polecane-section” `MoQkF82Y4`, 4× „O Portalu-
    section” (`muYP6A_iR`, `DfdiIM49B`, `ya9WCCmx9`, `eeUkB49Cy`), „Footer wrapper” `hHA1xEUSH` (nic do nich nie
    linkowało). Zostały pojedyncze ukryte elementy w widocznych sekcjach (np. licznik „19 mln”, ukryty celowo).
  Zrzuty wszystkich 4 breakpointów sprawdzone. Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer: ujednolicone kolory tekstu w całym projekcie** (prośba użytkownika): wszystkie neutralne
  ciemne / czarne teksty → **#1A1A1A**, szare → **#656766**. Podział: neutralne (różnica kanałów RGB ≤ 30), średnia
  jasność ≤ 72 (do ok. #484848, w tym #000, #121212, #1B1B1B, #222, #333, #3C3C3C, #464646, czarny 80 %) = ciemne;
  73-170 (#4E4D4D, #505755, #595959, #5A5852, #696969, #6C6C6C, #757575, #787878, #A0A0A0 itd.) = szare. Bez zmian:
  biały, białe półprzezroczyste, kolorowe (niebieskie linki, czerwone „Usuń” / gwiazdki, zielone „Publikuj”,
  zielony „Badge”). Zakres: style tekstu (presety), style linków, wszystkie strony (wszystkie breakpointy, także
  luźne ramki na canvasie stron) i komponenty (wszystkie warianty); pominięte robocze strony projektowe („Design”).
  Uwaga techniczna: repliki (breakpointy / warianty) mają własne kopie koloru - trzeba je zmieniać osobno.
  Zrzuty Home (4 breakpointy) i Kolekcje sprawdzone. Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer: „Przycisk tekstowy” bez przycinania** (zgłoszenie użytkownika: ucięty ogonek „ę” w „Czytaj
  więcej”). Styl „Button” ma wysokość linii = rozmiar fontu (15/15 px), więc ogonki liter wystają poza ramkę.
  Zamiast zmieniać styl (używany w innych przyciskach) wszystkie warianty komponentu `n3Zd34m52` mają
  overflow „visible”. Uwaga na przyszłość: tekst w stylu z interlinią 1em / 15px w ramce z przycinaniem obetnie
  ogonki (ą, ę, j, g, y).
  Uzupełnienie (2026-11-24): drugie „Czytaj więcej” (sekcja „Otwarte zasoby”) było dalej ucięte przez ramki strony -
  „text” `OJuh71bfJ` oraz `Rb27y1mLb` i `wLr81XRsH` (przycinanie, wysokość auto, bez dolnego odstępu); ustawione
  overflow „visible” na wszystkich breakpointach. To samo dla ramki `y9pabiZMI` nad nagłówkiem „Dołącz do nas”
  (ogonek „ą” na krawędzi). Zasada: ramka z przycinaniem, w której tekst stoi przy dolnej krawędzi, utnie ogonki -
  przycinanie zostawiać tylko tam, gdzie jest potrzebne (zdjęcia, karty z zaokrągleniem).

- 2026-11-24 - **Framer, Home: zdjęcia w sekcji Kategorie** (prośba użytkownika): na Desktop 1024, Tablet i Dużym
  desktopie zdjęcia kart (`ZCeVMb3Ep`, `AXS5iNPbX`, `pGY1aLyOj`, `bVo5OY940`, ukryte `Hj4LtSHRW`) mają wysokość
  **580 px** (wcześniej 419 / 380 / 600 px, zdjęte min./maks. 419 px), szerokość = szerokość kolumny, obraz
  wyśrodkowany i przycinany z boków przy zwężaniu ekranu. Mobile bez zmian (inny układ: wiersze z małym zdjęciem).
  Zmiana od razu w `main`, nieopublikowana.

- 2026-11-24 - **Framer, Home: zdjęcia w sekcji Polecane w proporcji 3:2** (szerokość 3, wysokość 2; prośba
  użytkownika) - ramki zdjęć kart `GkISoYpGq`, `Pj9fpvgGP`, `vnbLbbCks`, `Jj_ckQFsI` (ostatnia karta ukryta):
  proporcja 1,78 (16:9) → **1,5** na wszystkich breakpointach; szerokość = szerokość karty, wysokość wynika z proporcji
  (np. 429 × 286 px na Dużym desktopie, 358 × 239 px na Mobile). Zmiana od razu w `main`, nieopublikowana.

- 2026-11-29 - **Framer, Home: zdjęcia w sekcji Polecane z powrotem w proporcji 16:9** (prośba użytkownika; zastępuje
  wpis o 3:2 powyżej) - te same ramki zdjęć (`GkISoYpGq`, `Pj9fpvgGP`, `vnbLbbCks`, `Jj_ckQFsI`): proporcja **16/9** na
  wszystkich breakpointach (Duży desktop miał własne nadpisanie 1,5 - usunięte przez ustawienie 16/9), `overflow: clip`.
  Metoda: sama ramka z wypełnieniem obrazem działa jak kadr (obraz w trybie „cover”, wyśrodkowany) - zdjęcie nigdy nie
  jest ściskane, tylko przycinane; dodatkowe ramki-maski niepotrzebne. Wymiary: 304 × 171 (Desktop 1024), 373 × 209
  (Tablet), 427 × 240 (Duży desktop), 358 × 201 (Mobile). Pliki zdjęć są już ok. 16:9, więc przycięcie jest minimalne.
  Zmiana od razu w `main`, nieopublikowana.

- 2026-11-29 - **Framer, Home: nowa sekcja „Nasze Zasoby” zamiast „Polecane”** (prośba użytkownika). „Polecane-section”
  `HeiDxdDYL` **ukryta** (nie usunięta) na wszystkich breakpointach; tuż pod nią kopia **„Nasze Zasoby-section”**
  `iIiDAKgru`. Zmiany w kopii: tytuł „Nasze Zasoby”; karty - pole pod zdjęciem („card-text”, dawniej „museums-text”)
  ma **białe tło i padding 16 px**, nad tytułem **„Meta row”** (badge kategorii + przycisk „Dodaj do kolekcji”, wg
  karty „Object tile” z Figmy `8670:6115`), odstęp meta-tytuł 20 px. Kategorie kart to **robocze przypisania do
  potwierdzenia**: Model domu Erdley = MUZEALIA, Harry Everett Smith = SZTUKI WIZUALNE, Król Tańca w Ogniu = FILM
  (kolory badge jak w sekcji Kategorie). Tytuł i zakładki w ramce „Nagłówek sekcji” `fV4ydJxX3`; przełącznik
  kategorii „Przełącznik kategorii” `LIkTWb9VC` (Wszystkie / Polecane przez nas / Ostatnio dodane, **tylko wizualny**,
  aktywna #173EA3 z kreską 3 px, linia bazowa jak linia tytułów sekcji); strzałki ukryte. Pod listą wycentrowany
  przycisk **„Zobacz wszystkie”** `TZOMN9jAb` (obrys 1 px #1A1A1A, 40 px, jak „Jak zarejestrować instytucję”),
  link tymczasowo `/kolekcje` (do potwierdzenia). Mobile: zakładki przewijane poziomo.
  Nowy komponent **„Przycisk Dodaj do kolekcji”** `l7zOX8ZyX` (36×36, białe tło, ramka #193680 / 40 %, ikona
  lucide/folder-plus 18 px jako SVG #193680, hover tło #193680 / 6 %) - jak w Figmie.
  **Strona robocza z wariantami:** „Robocze - Nasze Zasoby warianty” `ofSxcexRd` (`/robocze-nasze-zasoby`, draft,
  jeden breakpoint 1440): Wariant A `OvnuThBOA` (jak na Home - zakładki na całą szerokość pod tytułem, bez strzałek),
  B `jO51jW9H5` (zakładki w wierszu tytułu po prawej, bez strzałek), C `UNmTLBUIj` (kategorie jako przyciski pod
  tytułem, aktywny czarny, strzałki zostają), D `g0eqf7gEG` (przełącznik segmentowy szary w wierszu tytułu obok
  strzałek). Czeka na wybór użytkownika. Zmiana od razu w `main`, nieopublikowana.
  **Tego samego dnia: użytkownik wybrał Wariant C** - na Home przełącznik `LIkTWb9VC` to teraz przyciski pod tytułem
  (aktywny tło #1A1A1A + biały tekst, nieaktywne białe z ramką 1 px #E5E5E5, padding 9/16, odstęp 8), strzałki
  `bsJyWg0TA` znów widoczne, wiersz tytułu `smIGcd8ph` z linią 1 px jak inne sekcje (padding dół 12). Strona robocza
  z wariantami zostaje do decyzji użytkownika o usunięciu.
  **Zmiana decyzji (ten sam dzień): na Home przełącznik z Wariantu D** - przełącznik segmentowy `LIkTWb9VC` przeniesiony
  do wiersza tytułu (`rFsk5lGX7`: tytuł 1fr, przełącznik, strzałki; start, odstęp 24, wyrównanie do dołu). Szyna
  #E5E5E5, padding 3, **wysokość 33 px = wysokość przycisków strzałek**; aktywna zakładka białe tło + „Button Active”
  #1A1A1A, nieaktywne bez tła + „Button” #656766, padding boków 14. Etykieta „Polecane przez nas” → **„Polecane”**
  (jak użytkownik poprawił w wariancie D). Mobile: wiersz tytułu z zawijaniem (space-between, góra) - tytuł i strzałki
  w 1. linii, przełącznik w 2. (strzałki mają dolny padding 16). Usunięte stare nadpisania tekstu zakładek
  na breakpointach (na Dużym desktopie „Polecane” było ciemne).
  **Przełącznik klikalny (ten sam dzień, prośba użytkownika):** ramka zamieniona w komponent **„Przełącznik
  kategorii”** `vT0MVvJDS` z wariantami **Wszystkie** `KzMwIn43u` (główny), **Polecane** `IYNvUXzXf`, **Ostatnio
  dodane** `qGdfqmYeY` - różnią się tylko aktywną zakładką (białe tło, „Button Active”, aria-selected). Każda zakładka
  ma klik → SET_VARIANT na swój wariant. **Lista kart celowo się nie zmienia** (decyzja użytkownika). Instancja na Home
  `zIRp805ZS` (domyślnie Wszystkie, na wszystkich breakpointach).
  **Usunięta opcja „Wszystkie”** (prośba użytkownika, ten sam dzień): zostały dwie zakładki - **Polecane** (wariant
  główny `KzMwIn43u`, domyślny na Home) i **Ostatnio dodane** `qGdfqmYeY`; stary wariant „Polecane” `IYNvUXzXf`
  usunięty (zbędny).
  **Propozycje innego stylu przełącznika** (użytkownikowi nie pasuje szary segmentowy obok strzałek) - na stronie
  roboczej `ofSxcexRd`, blok „Przełącznik - propozycje stylu” `K_y1E4bgc` (pod opisem strony, nad wariantami A-D),
  każda jako kopia wiersza tytułu z Home ze statycznym przełącznikiem: **1** `nP4npWTV3` - podkreślenie jak
  „Przełącznik Obiekty / Kolekcje” z Figmy `8967:7107` (zakładki 32 px, padding 4, odstęp 12, aktywna „Button Active”
  + kreska 3 px #1A1A1A na linii 1 px #999, nieaktywna „Button Thin” #656766); **2** `lV8vFODmN` - tekst z ukośnikiem
  („Polecane / Ostatnio dodane”, separator #999); **3** `IzxHMSk27` - przyciski z obramowaniem 1 px #333 i wysokością
  33 px jak strzałki, aktywny wypełniony #1A1A1A z białym tekstem. Na Home nadal segmentowy - czeka na wybór.
  **Wybrana Propozycja 1** (ten sam dzień): komponent „Przełącznik kategorii” `vT0MVvJDS` przestylowany - bez tła,
  linia 1 px #999 pod spodem, odstęp 12, zakładki 32 px z paddingiem 4; aktywna „Button Active” #1A1A1A + kreska
  3 px #1A1A1A, nieaktywna „Button Thin” #656766. Oba warianty (Polecane / Ostatnio dodane) i klikanie bez zmian;
  instancja na Home `zIRp805ZS` ma wysokość auto. Tło komponentu celowo przezroczyste (stoi na tle sekcji).
  **Zmiana: Propozycja 2 z podkreśleniem** (ten sam dzień, prośba użytkownika): bez szarej linii bazowej; między
  zakładkami separator „/” (#999, „Button Thin”, ramka „Separator” `kYVoiwVSw` 32 px), odstęp 10; zakładki 32 px,
  padding 4/0 (kreska na szerokość tekstu), aktywna ma kreskę 3 px #1A1A1A pod tekstem, nieaktywna przezroczystą
  (żeby wysokości się zgadzały). Teksty jak w Propozycji 1 (aktywna „Button Active”, nieaktywna „Button Thin” #656766).
  **Przycisk pod listą** (zmiana użytkownika na canvasie): teraz tekst **„Pokaż więcej”** z ikoną `yNxzqfsdo`. Na prośbę
  użytkownika ikona to **plus** - w zestawie ikon „ikony buttonów” `HGfys0xyI` nie było plusa, dodana ikona **„Plus”**
  `B5_gA4TH7` (kopia „Arrow Left”: 24×24, dwie linie 14 px, obrys 1,2 px rgb(51,51,51) jak reszta zestawu).
  **Przełącznik zamiast strzałek, w stylu strzałek** (prośba użytkownika, wzór: przełącznik segmentowy z wariantu D):
  komponent `vT0MVvJDS` - ramka 1,14 px rgb(51,51,51) jak „Przycisk strzałki”, bez tła, padding 3, wysokość 33,
  bez separatora; aktywna zakładka tło rgb(51,51,51) + „Button Active” biały, nieaktywna bez tła + „Button” rgb(51,51,51),
  hover nieaktywnej tło #F3F3F3 (jak hover strzałek). **Strzałki `bsJyWg0TA` ukryte** na wszystkich breakpointach.
  Mobile: wiersz tytułu start + odstęp 16 z zawijaniem (przełącznik pod tytułem).
  **Uszlachetnienie (prośba: „ui-owo bardzo lekki i szlachetny”)** - na Home komponent ma teraz styl **A**: ramka 1 px
  rgba(26,26,26,0.12), padding 2, odstęp 2, aktywny segment białe tło + bardzo delikatny cień, „Button Active” #1A1A1A,
  nieaktywny bez tła „Button Thin” #656766, hover rgba(26,26,26,0.03), przejście 0,2 s. Druga zakładka nazywa się teraz
  **„Najnowsze”** (zmiana użytkownika). Na stronie roboczej `ofSxcexRd` blok „Przełącznik segmentowy - propozycje
  (lekkie)” `wa3GaVby7` z 5 statycznymi propozycjami: **A** (jak na Home), **B** jasnoszara szyna 5 % bez ramki + biały
  aktywny, **C** same obrysy (aktywny w ramce 1 px #1A1A1A), **D** cienka ramka z kreską podziału, aktywny tylko
  pogrubionym tekstem, **E** zaokrąglona pigułka (jak A, promień 999). Czeka na wybór użytkownika.
  **Tytuły kart „Nasze Zasoby” (Duży desktop):** użytkownik zmienił na canvasie 2. kartę (tytuł „Motyle w Ogniu”, autor
  „Henry Everett Smith”); na prośbę o inny tytuł (powtarzało się „w Ogniu” z 3. kartą) → **„Portret z motylem”** (roboczy,
  `XjMbofAH4qLXqd9k2m`). Na Desktop 1024 / Tablecie / Mobile ta karta ma nadal stary tytuł „Harry Everett Smith”.
  **Odstępy w białym polu kart ujednolicone wg Dużego desktopu** (prośba użytkownika): „card-text” padding
  **16 / 16 / 24 / 16**, odstęp Meta row - tytuł **28 px**, tytuł - autor **4 px** - ustawione w primary (wszystkie
  breakpointy); usunięte nadpisanie 1. karty na Mobile (było 32 px z góry i 8 px pod tytułem).

- 2026-11-29 - **Framer: nawigacja „skakała” przy powrocie na górę strony** (zgłoszenie użytkownika z nagraniem).
  Przyczyna: override `NaviScrollReveal.tsx` (`withScrollReveal` na „Nawigacja sticky”, `withScrollVariant` na „Navi
  Kronika”) przełącza komponent „Navi” `SWJhT9Gb9` między wariantem przezroczystym a „White BG”; te warianty mają
  **różne warstwy** (np. na Dużym desktopie rozwijane „O NAS”/„ZASOBY”, inne odstępy), a przejście spring z odbiciem
  „przelewało” jedne w drugie - napisy jechały w bok i w górę. W spoczynku oba warianty stoją identycznie (sprawdzone).
  Poprawka w kodzie: przy zmianie przypięty / góra komponent dostaje nowy `key` - przełączenie bez animacji
  przejścia; próg „na górze” 68 → **60 px** (Mobile < 810 px: 56) po zmniejszeniu paska gov.pl. Strona projektowa
  „Design” (`G3pEUaHiE`, używa tego samego kodu) wyrównana do 60 px (sticky top −60, Navi i gradient hero top 60).
  Do sprawdzenia przez użytkownika w podglądzie (przewijanie nie działa na canvasie).

- 2026-11-30 - **Figma: makiety Home zsynchronizowane z Framerem** (prośba użytkownika) - strona „1. Główna 2.0”,
  ramka `10388:87095` z 4 makietami: Desktop Large `7373:100781`, Desktop Small `7399:252`, Tablet `7373:101588`,
  Mobile `7373:102357`. **Kopia zapasowa sprzed zmian:** `10393:4962` („Home - kopia zapasowa sprzed synchronizacji
  z Framerem (2026-11-30)”, ta sama strona, x 14942 / y 18134). Zmiany:
  - Hero: tytuł „Otwarte Zasoby / Polskiej Nauki i Kultury” (na DL/DS/T z łamaniem po „Zasoby”, Mobile bez).
  - Aktualności: tekst jak we Framerze (DL „…i udostępniania swoich zbiorów szerokiemu gronu odbiorców.”, reszta
    „…oraz dzielenia się swoim dorobkiem.”); „Czytaj więcej” #173EA3 (też w „Polskie Zasoby Cyfrowe”).
  - „Polecane” → **„Nasze Zasoby”** (Mobile „Zasoby”): strzałki wyłączone w „Section heading”, w wierszu tytułu
    (absolutnie, prawy górny róg) nowy komponent **„Przełącznik Polecane / Najnowsze”** `10394:7520` (stoi obok ramki
    z makietami, x ≈ 19104; styl A z Framera: ramka 1 px #1A1A1A 12 %, padding 2, aktywny biały z cieniem „Button
    Active”, nieaktywny „Button Thin” #656766). Karty: białe pole treści (padding 16/16/24/16, odstęp 28), „Meta row”
    z „Category label” + „Przycisk Dodaj do kolekcji” (W ramce, Domyślny), „Title block” (tytuł + autor, odstęp 4),
    kropka i rok ukryte (autor „Charles Ross, 1994”). DL: **4 karty** po 318 px (4. = kopia 2., „Harry Everett Smith /
    Charles Ross”, 2. „Portret z motylem / Henry Everett Smith”). Pod kartami „Pokaż więcej” + plus (ramka „Lista”,
    odstęp 24).
  - Dołącz do Nas: „Udostępnij swoje zbiory i buduj z nami największe repozytorium nauki i kultury.”
  - „Wybrane kategorie” → **„Kategorie”**; DL **5 kolumn** po 251 px (dodana Muzyka, kolejność jak we Framerze, kolumny
    przycinają zawartość, zdjęcia na całą wysokość pod etykietą 251 × 520, „Fill”; zdjęcie statku powiększone
    335 × 565, żeby ukryć ciemny element przy prawej krawędzi); Mobile 3 wiersze (Film ukryty). Poprawka tego dnia:
    nowe ramki w „Nasze Zasoby” (Lista, Meta row, Title block, Pokaż więcej) miały domyślne białe tło - usunięte.
  - „Otwarte zasoby nauki i kultury” → **„Polskie Zasoby Cyfrowe”**, tekst „Dostęp do ponad **19 milionów obiektów**
    cyfrowego dziedzictwa narodowego.” (fragment Aspekta 600).
  - Instytucje: Mobile tytuł „Instytucje”, siatka **2 × 2** kafelków 173 × 173 (dodany UWr, logotypy max 136 px).
  - Odstępy między sekcjami **120 px** na wszystkich makietach (ramki „main”, „3”, „O Portalu + Instytucje”;
    stopka 120 px pod treścią na Tablet/Mobile).
  Nie ruszano: komponentu „Section heading” („Zobacz wszystkie” zostaje w kolorze z komponentu), nawigacji, stopki,
  hero (poza tytułem).

- 2026-12-01 - **Figma (KOPIA ROBOCZA): makiety Home zsynchronizowane z Framerem** (prośba użytkownika: szczegóły -
  paddingi, odstępy, style tekstu, grubości, różnice między breakpointami). Ramka `10388:87095` na „1. Główna 2.0”
  w kopii; do przeniesienia (`docs/przeniesienia.md`). Stan Framera 2026-12-01 i zmiany w makietach:
  - Hero: odstęp tytuł - wyszukiwarka 60 (Mobile 48); pole wyszukiwania 680 / 620 / 600 / 358 px, tło #F6F6F6 (DL)
    lub #EDEDED, bez ramki (nadpisanie instancji „Toolbar”); placeholder DS i Mobile grubość 450, DL i Tablet 400;
    Mobile tytuł łamie się po „Zasoby” (szer. 309 jak maxWidth we Framerze).
  - Odstęp tytuł sekcji - treść: DL i DS **40**, Tablet **36**, Mobile **32**. Kolumny / karty: DL i DS odstęp **20**,
    Tablet i Mobile **16**.
  - Aktualności: zdjęcie 650×366 (DL) / 466×262 (DS); tekst z paddingiem 2/24/0/4 (Tablet 2/40/0/4), tekst-link 20
    (DL, Tablet) / 16 (DS, Mobile); Mobile zdjęcie - tekst 32 + 2.
  - **Nasze Zasoby:** w nagłówku „Zobacz wszystkie” (właściwość „Link tekstowy”), przełącznik „Polecane / Najnowsze”
    **ukryty** (we Framerze go nie ma); Mobile tytuł „Nasze Zasoby” (było „Zasoby”); karty 315 (DL, 4 szt.) / 304 (DS) px,
    zdjęcia 16:9; etykieta kategorii na Tablecie i Mobile 12 px; **odstęp do „Dołącz do Nas” 100 px** (w ramce „3”
    odstęp 0, „Recommended” dół 100, „Categories_wrapper” góra 120).
  - Dołącz do Nas: tytuł 80 px od góry sekcji, karta 20 px pod tytułem, sekcja kończy się 60 px pod kartą; karta:
    DL 710 px, padding 52/40/44/60, tło **#F6F6F6** (jak we Framerze), tekst maks. 496 px, tekst - przycisk 28;
    DS 484 px, 52/40/44/36, odstęp 24; Tablet 397 px, 40/40/36/24; Mobile 374 px, 40/40/36/16 (karty to teraz auto layout).
  - Kategorie: kolumny DL 248, DS 223 px, zdjęcia **520 px** (DS było 419), Tablet zdjęcia **440 px** (było 380),
    Mobile wiersze **140 px** z odstępem 16 (było 112 / 12); etykiety: tekst 12 px od lewej.
  - **„Polskie Zasoby Cyfrowe” → „Polskie Zbiory Cyfrowe”** (tak jest teraz we Framerze); ilustracja 650×371 / 466×267 /
    359×205; tekst z paddingiem 0/24/0/4, DS szer. 394; Tablet odstęp tytuł - treść 36, Mobile tekst - link 16.
  - **„Instytucje Partnerskie” → „Instytucje”** (wszystkie breakpointy); kafelki 315×279 (DL), 223×197 (DS),
    Mobile 171×171 z odstępem 16.
  - Kolory tekstów jak we Framerze: treść #1A1A1A (było #333333), tytuły kart i etykiety kategorii #1A1A1A (było #000),
    autor #656766 (było #6C6C6C).
  **Grubość tytułów kart = 500 wszędzie (decyzja użytkownika, 2026-12-01):** najpierw styl Figmy „H4 - Nagłówki”
  zmieniono na 550 (jak Framer), potem użytkownik zdecydował **500 wszędzie**: styl Figmy „H4 - Nagłówki” (4 grupy
  breakpointów) z powrotem **500** w oryginale i w kopii, a we Framerze preset **„Nagłówki”** (`fhuCpM_06`) 550 → **500**
  (zmiana presetu obejmuje cały projekt Framera; od razu w `main`, nieopublikowane). Zrzuty „Nasze Zasoby” na 4
  breakpointach sprawdzone.
  **Nie zmieniono (do decyzji):** pasek gov.pl w Figmie 76 px, we Framerze 60 px (komponent); we Framerze sekcja „Polskie Zbiory
  Cyfrowe” ma krycie 90 % na DL, Tablecie i Mobile (chyba przypadkiem); Tablet we Framerze ma paddingi boczne 24
  („Polskie Zbiory Cyfrowe” 36), a stała zasada Figmy mówi 16 - makiety zostały przy 24 / 36 jak Framer.

- 2026-12-01 - **Usunięty styl „Metric” wszędzie** (decyzja użytkownika - nieużywany): Figma - 4 style
  „Text Styles/<breakpoint>/Metric” usunięte w oryginale i w kopii (nie miały użyć); Framer - preset „Metric”
  (`WXp32JtBx`) usunięty razem z 8 ukrytymi licznikami „19mln / zgromadzonych obiektów” (Home: ramki `OMSbHUf8r`,
  `gaOok1TzY`, `fhcR7YFNv` w ukrytych starych sekcjach i teksty `uXWoz4CPW`, `B22SY_ZNm` w „O Portalu-section 4”;
  strona „Design”: `KcJMS6TMx`, `HJaXVXwG1`, `pOnEWTafU`, `LbhKbII0t`, `CcuoM4cog`). Wygląd strony bez zmian
  (zrzuty „Polskie Zbiory Cyfrowe” na 4 breakpointach). Od razu w `main`, nieopublikowane.

- 2026-12-01 - **Stopka: teksty adresu, kontaktu i linków mają styl „Body 3”** (decyzja użytkownika; wcześniej bez
  stylu: Aspekta 400, 16 / 15 px, interlinia 152 %). Teksty: „Ministerstwo Cyfryzacji”, „ul. Królewska 27”,
  „00-060 Warszawa”, „zobacz na mapie” (kolor #0052A5 + w Figmie podkreślenie zostają), „Infolinia…”, „e-mail…”,
  „Mapa strony”, „Regulamin”, „Polityka prywatności”, „Deklaracja dostępności”. Figma (oryginał): komponent „Footer desktop”
  `3380:47610` („- KOMPONENTY - nowe (robocze)”), 4 warianty, styl Body 3 z grupy danego breakpointu. Framer: komponent
  „Footer desktop” `C2z0HEoS0`, preset „Body 3 - typowy 16\15” (`dorR1v_qF`); w wariantach Mobile i Tablet (i dla
  „zobacz na mapie” w Desktop 1024) zresetowane nadpisania typografii (Mobile zachowuje „Zobacz na mapie”). Grubość
  stopki 400 → 350. **Do decyzji:** „Czynna w dni robocze…” - Figma bez stylu (400, 15 px), Framer „Body 4 Thin 2”.

- 2026-12-01 - **Figma „Buttons”, sekcja „Linki”** (`10193:29998` w „Sekcja – Przyciski secondary”): „Zobacz na mapie”
  dostał po prawej ikonę **lucide/external-link** (instancja `1:71`, 16×16, obrys #173EA3 1,25 px, odstęp 6 px) - obie
  w nowej ramce auto layout „Link / Show on map” `10538:2869` (prośba użytkownika, wzór ze zrzutu). Tylko w oryginale.
  **Ta sama ikona w stopce** przy „zobacz na mapie”: Figma (oryginał) - komponent „Footer desktop” `3380:47610`, 4 warianty,
  ramki „Link / Show on map” (`10539:4254` / `4257` / `4260` / `4263`), ikona 16 px w kolorze linku #0052A5, obrys 1,25,
  odstęp 6. Framer - komponent „Footer desktop”: ramka „Link / Show on map row” `dPdlH7OyT` (poziomo, odstęp 6, środek)
  z tekstem `LXUfex6XQ` (szerokość auto) i ikoną Lucide „External Link” `H06k6xY6p` (16 px, #0052A5, grubość 1,25);
  zestaw ikon „Lucide” `Y7SpbVH16cWqMhj75z1M` zainstalowany w projekcie. Zrzuty 4 wariantów sprawdzone.
  Framer: „zobacz na mapie” **podkreślony** (prośba użytkownika) - preset blokuje `textDecoration` na całym tekście, więc
  podkreślenie ustawione na fragmencie tekstu (TextRun) w każdym wariancie (Primary Large, Desktop 1024, Tablet, Mobile).

- 2026-11-30 - **Framer, Home, Mobile: równe kafelki „Instytucje Partnerskie”** (sekcja `U1Fxkv3fn`, siatka
  „Institutions” `pmIjgKUxG`, 2 kolumny, odstęp 12; prośba użytkownika - kafelki miały różne rozmiary). Tylko nadpisania
  Mobile: karty `qdoBYkjY8`, `zlYcqXTUV`, `LyUwj2TLz`, `WZXP_qV01` (i ukryta `zofBIhnJU`) - szerokość 1fr, proporcja
  **1:1**, padding 0, logo wyśrodkowane (karta 1 dostała układ stack, wcześniej logo było przypięte). Wszystkie ok.
  173 × 173 px. Logotypy zmniejszone, żeby nie wychodziły poza kafelek: BN 136 × 42, Archiwa 136 × 28, UWr 130 × 42
  (MNK bez zmian). Inne breakpointy bez zmian.

- 2026-11-30 - **Framer, Home, „Nasze Zasoby” (`iIiDAKgru`): zdjęcia kart w proporcji 3:2** (prośba użytkownika,
  jak okładki „Object tile” w Figmie) - ramki zdjęć `bjRNydswh`, `HDMtE3W0b`, `er4x3RKjL`, `XdDM18AG_`: proporcja
  1,78 (16:9) → **1,5** na wszystkich 4 breakpointach (szerokość = karta, kadr „cover”, overflow clip). Wymiary ze
  screenshotów: ok. 304 × 203 (Desktop 1024), 373 × 249 (Tablet), 315 × 210 (Duży desktop), 358 × 239 (Mobile).
  Ukryta sekcja „Polecane” bez zmian (16:9). Bezpośrednio w `main`, nieopublikowane.
  **COFNIĘTE tego samego dnia** (prośba użytkownika): wszystkie 4 ramki na wszystkich breakpointach z powrotem
  **1,78 (16:9)**. Obowiązuje 16:9.

- 2026-11-30 - **Framer, Home, „Polskie Zasoby Cyfrowe” (`XQ6Ofe1Rp`): tekst „Opis portalu” (`TrlUpls2C`) odpięty od
  stylu „Body 1 - tekst długi L”** (decyzja użytkownika), żeby fragment „19 milionów obiektów” miał grubość **600**
  zamiast domyślnego pogrubienia (700). Przy przypisanym stylu Framer nie pozwala ustawić grubości fragmentu (ani
  w panelu, ani przez API - zmiana się nie zapisuje). Wartości wpisane ręcznie jak w stylu: Aspekta 300, interlinia 150 %,
  kolor #1A1A1A, rozmiar per breakpoint: Duży desktop 22, Desktop Primary 20, Tablet 18, Mobile 18 px. Uwaga: zmiany
  stylu „Body 1 - tekst długi L” nie obejmą już tego tekstu.

- 2026-11-30 - **Framer, Home, Tablet (`hzEqmNBoY`): pionowe paddingi sekcji 160 → 140 px** (prośba użytkownika).
  Zmienione tylko nadpisania Tabletu (górny i dolny padding, boczne bez zmian): Aktualności `K4Yhx9QyY` (góra i dół),
  dół w: Nasze Zasoby `iIiDAKgru`, Dołącz do nas `mcLYc56hW`, Kategorie `OWTaE_RTm`, O Portalu-section 4 `XQ6Ofe1Rp`,
  O Portalu-section 4 `B3g1ctEiU` (ukryta na Tablecie), O Portalu-section 2 `U1Fxkv3fn`. Duży desktop i Mobile
  bez zmian. Bezpośrednio w `main`, nieopublikowane.
  Tego samego dnia to samo na **Desktop Primary** (`d0VxK3QJN`, primary): te same 7 sekcji 160 → 140 px. Żeby Duży
  desktop i Mobile nie przejęły zmiany przez dziedziczenie, `B3g1ctEiU` dostała na nich jawne nadpisanie dołu 160 px
  (pozostałe sekcje miały tam już własne wartości). Na obu desktopach i Tablecie pionowe paddingi sekcji Home = 140 px.
  **Zaraz potem (2026-11-30) decyzja użytkownika: na wszystkich 4 breakpointach 120 px.** W tych 7 sekcjach każdy
  niezerowy górny / dolny padding = **120 px** (Desktop Primary, Tablet, Duży desktop, Mobile). Duży desktop miał
  wcześniej różne wartości (Aktualności 180/160, Nasze Zasoby i O Portalu-section 2 dół 200, Dołącz do nas 200,
  Kategorie i O Portalu-section 4 180), Mobile już miał 120. Zerowe paddingi górne bez zmian. Odbiega to od zasady
  z Figmy „odstęp ostatniej sekcji od stopki” (140 / 140 / 120 / 100) - na Home we Framerze teraz wszędzie 120.

- 2026-11-30 - **Framer, Home: hero mieści się w całości na ekranie iPhone/iPad** (prośba użytkownika - dół hero
  z „Wyszukiwanie zaawansowane” chował się pod paskami Safari). Przyczyna: hero `D6q0P436A` ma wysokość **100vh**, a Safari
  na iOS/iPadOS liczy 100vh tak, jakby paski przeglądarki były schowane. Framer w polu wysokości przyjmuje tylko `vh`,
  więc dodany override w kodzie **`WysokoscEkranu.tsx` → `withVisibleViewportHeight`** (ustawia `height: 100svh` -
  wysokość ekranu przy widocznych paskach; przeglądarki bez obsługi `svh` zostają przy 100vh z canvasu), podpięty na
  hero (override działa na wszystkich breakpointach; na komputerze svh = vh, bez zmian). Na **Mobile** treść hero
  `YLBtCSeLhRH_NmA3yK` miała osobno 100vh → **100%** (jak na Tablecie), żeby dolne przyciski szły za hero.
  Na canvasie bez zmian (override działa tylko w podglądzie / na stronie). Zmiana od razu w `main`, nieopublikowana.
  Do sprawdzenia przez użytkownika na telefonie/tablecie w podglądzie. Gdy paski Safari schowają się przy przewijaniu,
  pod hero może być widoczny pasek następnej sekcji - to celowe (alternatywa `100dvh` skakałaby przy przewijaniu).

- 2026-11-29 - **Framer, Home: hero dopasowane do paska gov.pl 60 px** (użytkownik zmniejszył pasek „Pasek gov.pl”
  `Dv7HrsC6v` do 60 px; między paskiem a ciemnym hero była przerwa). Na Desktop 1024, Tablecie i Dużym desktopie
  68 → **60 px**: górny gradient hero `qj8QmI0tY` (top), treść hero `RH_NmA3yK` (padding góra), „Nawigacja sticky”
  `AfmwaXWuF` (top / sticky top −60) i „Navi Kronika” `HvuB1ukJ_` (top). Mobile bez zmian (pasek 56 px, wartości 56).
  Strona „Design” ma jeszcze stare 68 px (nie ruszana). Przy okazji: na Tablecie sekcja „Nasze Zasoby” `iIiDAKgru`
  była na końcu strony - przesunięta pod „Aktualności” jak na pozostałych breakpointach.

- 2026-11-24 - **Framer, Home: sekcja „Dołącz do nas” - szare tło na całą szerokość ekranu** (prośba użytkownika, ze
  szkicem). Tło (obraz z gradientem „Join us_img” `PmkHCtL7D`) było w ramce „Join_us_wrapper” `OxTlhbxd8` (na Dużym
  desktopie maks. 1720 px) i miało stałe 1440 px - na szerokich ekranach się kończyło. Przeniesione o poziom wyżej,
  do samej sekcji `mcLYc56hW` (pełna szerokość), jako pierwsze dziecko (pod treścią); dół przypięty do dolnego
  odstępu sekcji: Desktop 200, Tablet 180, Duży desktop 200, Mobile 159,5 px. Na **Dużym desktopie** tło przypięte
  do lewej i prawej krawędzi (szerokość 100 %); na Desktop / Tablet / Mobile bez zmian (1440 px, Mobile przesunięte
  -200 px jak wcześniej). Treść bez zmian: biała karta zaczyna się 60 px na lewo od tekstu, tekst i nagłówek w linii
  z kolumną (Polecane, Kategorie) - sprawdzone przy 1928 px (karta 104, tekst 164 px = lewa krawędź Kategorii).
  Ilustracja (jeźdźcy) nadal w ramce 1720 px. Zmiana od razu w `main`, nieopublikowana.

- 2026-11-25 - **Figma, strona „Buttons”: nowa tabela „Przyciski ikonowe – opisy”** (`10033:363`, prośba
  użytkownika) - osobny wiersz w ramce „Tabela” (`8347:118332`) zaraz pod „Stanami przycisków” (`8578:129228`).
  Tabela `10033:368`: 12 przycisków z kolumny „Przyciski” tabeli stanów, **jeden pod drugim**; kolumny: Przycisk
  (kopia ramki, nie instancja - oryginały też są zwykłymi ramkami), Tytuł (tooltip / aria-label = nazwa warstwy
  „Button – …”), Co robi, Kolor (próbka + hex), Ikona (Lucide). Styl jak tabela stanów (Aspekta 500 / Aspekta
  Variable, nagłówek #F7F7F7, linie #E5E5E5). Tabela stanów bez zmian. **Opisy działania napisane przez Claude
  na podstawie nazw - do weryfikacji.** Dwa przyciski mają tę samą nazwę „Szczegóły” (eye i file-search) - TODO.
  **Później użytkownik przebudował ją ręcznie:** ramka `10033:363` ma teraz dwie tabele obok siebie (kolumny
  Przycisk / Tytuł / Ikona, bez opisu i koloru): po lewej „Buttony - same ikony” `10028:60207` (12 istniejących
  przycisków), po prawej **„nowe”** `10033:368` - tu dodajemy nowe przyciski ikonowe (wiersz = klon istniejącego wiersza).
- 2026-11-25 - **Figma, Buttons, tabela „nowe” (`10033:368`): 3 nowe przyciski ikonowe** (prośba użytkownika, kolory
  i ikony zaproponował Claude): **Edytuj dane instytucji** - niebieski #193680, `lucide/file-pen-line` (miało być inne niż
  square-pen); **Opublikuj dane** - zielony #15682D, `lucide/globe` (zielony jak „Publikuj” w przeglądzie; oko zajęte
  przez „Szczegóły”); **Ukryj dane** - neutralny #1A1A1A, `lucide/eye-off` (jak „Cofnij publikację” w przeglądzie).
  Przyciski = kopie ramek przycisków danego koloru, ikony = instancje z kolekcji Lucide (18 px, linia 1,5). Wiersz
  wzorcowy „Szczegóły” w tej tabeli zastąpiony nowymi. Do akceptacji użytkownika.
  Dodane też (ta sama sesja): **Wyślij ponownie zaproszenie** - niebieski #193680, `lucide/rotate-cw` (wybór użytkownika; wcześniej `send`, potem `mails`); użytkownik zmienił tytuł na „Wyślij zaproszenie ponownie” i sam dodał wiersz **„Wyproś z jednostki”** (czerwony, `lucide/user-minus`, notka „jak Usuń członka”); **Anuluj zaproszenie**
  - czerwony #9A1C31, `lucide/mail-x` (para do „Anuluj zgłoszenie” = file-x). Uwaga: na makiecie „Tabela / Zaproszenia”
  (2026-11-18) te akcje miały ikony `refresh-cw` i `square-x` - do ujednolicenia po akceptacji nowych.

- 2026-11-25 - **Figma, Buttons: blok „Propozycje ikon: CMS”** (`10050:1837`, prośba użytkownika) - pod tabelami
  w ramce „Przyciski ikonowe – opisy” (`10033:363`; użytkownik przeniósł ją z ramki „Tabela” bezpośrednio na stronę,
  bez auto-layoutu - blok ustawiony ręcznie, ramka wydłużona do 1524 px). 23 niebieskie przyciski z ikonami Lucide
  kojarzącymi się z CMS (brak ikony „CMS” w Lucide): layout-dashboard, layout-template, panels-top-left, app-window,
  database, file-cog, newspaper i in.; potem na prośbę użytkownika dodane highlighter, crown, combine, megaphone
  (razem 27). Pod nim blok **„Propozycje ikon: Anuluj zaproszenie”** (`10057:406`, czerwony): trash-2 (obecna), mail-x,
  circle-x, x, square-x, ban, circle-slash, mail-minus, user-x, ticket-x. Ramka `10033:363` ma teraz 1936 px. Do wyboru przez użytkownika (nie wiadomo jeszcze, czy to ikona dla „Edytuj dane
  instytucji”, czy osobny przycisk). Stan tabeli „nowe” w tym momencie: „Anuluj zaproszenie” użytkownik zmienił sam
  na `trash-2`; „Edytuj dane instytucji” (`file-pen-line`) i „Opublikuj dane” (`globe`) - użytkownik prosił o inne
  ikony, propozycje pokazane w rozmowie, czeka na wybór.

- 2026-11-25 - **Figma, Buttons: „Lista przycisków (propozycje ikon, bez zastosowania)”** (`10059:414`, tabela
  `10059:416`; prośba użytkownika) - jedna pionowa lista (przycisk pod przyciskiem, kolumny Przycisk / Ikona, bez
  kolumny tytułu), na prawo od ramki „Frame 427320042” (`10028:62403`, x 10964). 38 przycisków bez powtórzeń, kolejno:
  krótka lista użytkownika (`10028:60758`, 9 szt.), reszta „Propozycji ikon: CMS”, potem czerwone z „Anuluj
  zaproszenie”. Styl = klon tabeli „nowe”. Bloki porównań (CMS, Anuluj zaproszenie) zostały na miejscu - użytkownik
  przeniósł je wcześniej do ramki `10028:62403`.

- 2026-11-25 - **Figma, Buttons: „Przyciski ikonowe - wg koloru”** (`10061:406`, prośba użytkownika) - osobna lista
  na prawo od ramki `10033:363` (x 12167, y 10757). 18 przycisków z obu tabel („Buttony - same ikony” + „nowe”)
  w 4 kolumnach wg koloru: Neutralny (3), Niebieski (5), Czerwony (7), Zielony (3); każdy: przycisk (kopia z tabeli),
  tytuł, opis działania, nazwa ikony. Opisy napisał Claude - do weryfikacji. Stan tabeli „nowe” w tym momencie
  (zmiany użytkownika): Edytuj dane instytucji = `file-cog`, Anuluj zaproszenie = `circle-x`.

- 2026-11-25 - **Figma, „0. Panel logowania”: propozycja układu 3 kolumn (Desktop Large)** (prośba użytkownika) -
  nowa ramka **„Panel logowania - Desktop Large - 3 kolumny (propozycja)”** `10092:4517` (x -65, y 4170, pod
  „Panel logowania - Desktop 1445” `6132:86618`, który został bez zmian; nad nią podpis `10092:4670`). Kopia
  ramki 1445 (nawigacja, okruszki i stopka bez zmian), w „Section / Login” nowa ramka „Login / content”
  `10092:5004` (gap 48): nagłówek **H1 „Zaloguj się lub załóż konto”** (H1 Duży desktop 38/400) + lead Body 2
  #656766 („Wybierz sposób logowania albo załóż nowe konto w portalu KRONIK@.”) + kreska 1 px #1A1A1A 20 %;
  rząd **3 kolumn** `10092:5009` (gap 24, równe szerokości i wysokości, przycisk zawsze na dole kolumny):
  1) **Login.gov.pl** - białe tło, ramka 1 px #1A1A1A 20 % + **kreska 3 px #1A1A1A u góry** (wyróżnienie), logo
  Login (kopia z „Moje konto”) + lucide/info po prawej, etykieta Uppercase S „Sposób 1”, tytuł H3 (22/450),
  3 akapity Body 3 #656766 (treść ze screenu gov), przycisk **Primary „Zaloguj się przez Login.gov.pl”**;
  2) **Formularz** - jak 1 bez kreski, ikona lucide/key-round, „Sposób 2”, 2 akapity, przycisk **Secondary
  „Zaloguj się loginem i hasłem”**; 3) **Rejestracja** - tło #F6F6F6 bez ramki, lucide/user-round-plus,
  „Nowe konto”, „Nie masz jeszcze konta?”, przycisk **Secondary „Zarejestruj się”**. Pod rzędem linia
  „Problem z logowaniem? Przejdź do Pomocy” (Body 3, link #173EA3 podkreślony). Decyzje użytkownika: w kolumnie 2
  **opis + przycisk** (formularz login/hasło na osobnym widoku, nie w kolumnie); na przyciskach **konkretne akcje**
  zamiast „Wybieram”. W treściach nazwa portalu „KRONIK@” (jak na screenie).
  **Nowy komponent „Przycisk CTA 46 px”** `10090:448` na „Buttons”, tabela „Nowe przyciski”, nowa sekcja
  „Strona: Panel logowania” (`10090:411`, wiersz `10090:414`): Styl = Primary / Secondary, Stan = Domyślny / Hover
  (warianty `10090:440` / `10090:442` / `10090:444` / `10090:446`), wysokość 46, padding 0 32, styl Button,
  właściwość tekstowa „Etykieta” (`Etykieta#10090:0`); przyciski w makiecie to jego instancje (szerokość Fill).
  Tylko Desktop Large; pozostałe breakpointy po akceptacji.

- 2026-11-25 - **Figma, panel logowania - wersja użytkownika 2 kolumny: wyrównanie kart + belka rejestracji**
  (prośba użytkownika). Użytkownik przerobił propozycję ręcznie (ramka `10116:85095`, tytuł „Logowanie
  i Rejestracja”, szare tło sekcji, 2 karty: Login.gov.pl i Formularz; kolumna Rejestracja usunięta).
  Zmiany w „Login / 3 kolumny” `10116:85107`: obie karty **ta sama budowa i rozmiar** (650 × 448, Fill, równa
  wysokość, odstęp 20): padding 56 ze wszystkich stron, treść wyrównana do lewej na całą szerokość karty
  (wcześniej kolumna 380 px na środku i różne paddingi 40/80); kolejno: Grafika (32 px) · 32 · etykieta
  Uppercase S · 12 · tytuł H3 · 16 · opis (akapity co 8) · odstęp elastyczny (min. 48) · przycisk 340 × 46
  (przyciski obu kart na tej samej wysokości). Usunięte puste ramki-owijki („Frame 427320006”, „Treść”).
  **Nad kartami belka „Belka / Rejestracja”** (`10120:5213`, szerokość obu kart 1320, w nowej ramce „Logowanie
  i rejestracja / opcje” `10120:5212`, odstęp 20 do kart): białe tło, ramka 1 px #1A1A1A 20 %, padding 28/56;
  ikona lucide/user-round-plus w kole 56 px #F6F6F6, tytuł „Nie masz jeszcze konta?” (H4 20/500), opis Body 3
  #656766, po prawej „Przycisk CTA 46 px” Secondary „Zarejestruj się” (240 px).

- 2026-11-25 - **Figma, panel logowania (2 karty): treść wyśrodkowana, poprawiony auto-layout** (prośba
  użytkownika: wcześniej tekst był przycinany, a treść wyrównana do lewej). W każdej karcie nowa ramka
  **„Zawartość”** (`10122:5556` / `10122:5557`, stała szerokość 460, wyśrodkowana w karcie): grafika (logo / ikona,
  wysokość 40, na środku) · 32 · etykieta + tytuł (12) · 16 · akapity (8); **wszystkie teksty wyśrodkowane**.
  Karta: padding 56 góra/dół, 48 boki, odstęp elastyczny (min. 40) i przycisk 340 × 46 na środku, przyciski obu
  kart na tej samej wysokości; karty 650 × 456. Ikona info Login.gov.pl przeniesiona do prawego górnego rogu
  karty 1 (pozycja absolutna, 24 px od krawędzi). Wyłączone przycinanie (clip) w kartach, ramkach treści, belce
  i grupie. Odstępy: tytuł strony → belka **56** (było 80), belka → karty 20, karty → „Problem z logowaniem?” 40.

- 2026-11-25 - **Figma, panel logowania - wariant użytkownika z blokiem „Nie masz konta?” nad kartami**
  (ramka `10116:86529`): dwie karty **połączone w jeden panel na całą szerokość** (prośba użytkownika) -
  „Panel logowania (2 kolumny)” `10116:86554` (1320 × 470): białe tło, ramka 1 px #1A1A1A 20 %, kreska 3 px
  #1A1A1A u góry całego panelu, padding 64 góra/dół; w środku 2 kolumny (Fill, po 659 px, padding boczny 64)
  rozdzielone pionową linią 1 px #1A1A1A 20 % (`10125:5557`). W kolumnie ramka „Zawartość” 440 px, wszystko
  wyśrodkowane: logo / ikona (40 px; ikona info obok logo Login, odstęp 12) · 32 · etykieta + tytuł · 16 ·
  akapity; odstęp elastyczny (min. 40) i przycisk 340 × 46 - przyciski obu kolumn w jednej linii.

- 2026-11-25 - **Figma, panel logowania - wersja użytkownika „2” (`10129:88541`, w ramce `10116:86529`):
  treść wyrównana do lewej** (prośba użytkownika). Prawa kolumna „4” (`10129:88220`, Formularz) była
  wyśrodkowana - teraz wszystkie ramki i teksty do lewej, jak lewa kolumna „2” (`10129:88201`). Odstępy prawej
  kolumny zrównane z lewą (treść → przycisk 40, tytuł → opis 24), więc przyciski obu kolumn stoją na tej samej
  wysokości (y 248).

- 2026-11-26 - **Figma, „0. Panel logowania”: Desktop Small / Tablet / Mobile dla makiety „Desktop Large”**
  (`10116:86529`, prośba użytkownika). Trzy kopie w rzędzie na prawo (y -5424, odstęp 100): **„Desktop Small”**
  `10206:5921` (x 1398), **„Tablet”** `10206:7008` (x 2522), **„Mobile”** `10206:8073` (x 3432). Nawigacja
  i „Section heading” w wariancie breakpointu; zamiast odłączonej ramki „Section / Footer” z DL - instancja
  „Footer desktop” danego breakpointu. Style tekstu (H3, Body 2, Body 3) z grupy breakpointu; okruszki 15 → 14 px
  na Tablecie i Mobile. „Section / Login”: padding boki 36 / 16 / 16, dół 140 / 120 / 100 (zasada odstępu do stopki;
  na DL użytkownik sam ustawił 140 i wstawił instancję „Footer desktop”), odstęp main → „Pomoc”
  80 / 60 / 48; okruszki → tytuł 80 / 60 / 48; logowanie → „Nie masz jeszcze konta?” 120 / 100 / 80.
  Dwie kolumny logowania: DS i Tablet obok siebie (odstęp 60 / 40, linia pionowa na całą wysokość, kolumny Fill,
  równa wysokość, przycisk na dole - przyciski obu kolumn w jednej linii, treść → przycisk min. 40); Mobile -
  kolumny jedna pod drugą (odstęp 40, linia pozioma 1 px, treść → przycisk 32). Przyciski logowania Fill
  szerokości kolumny; „Zarejestruj się” 240 px, na Mobile na całą szerokość. Makieta DL bez zmian.

- 2026-11-30 - **Figma, strona „formularz rejestracyjny” (`10327:55568`): makieta Desktop Large** (prośba
  użytkownika; treść ze zrzutu formularza gov.pl - zrzuty „image 1-4” na tej stronie). W ramce **„Desktop Large”**
  `10327:59459` (nawigacja i stopka użytkownika bez zmian, stopka przesunięta pod sekcję, ramka 1440 × 2493) nowa
  sekcja **„Section / Rejestracja”** `10349:956` (tło #F6F6F6, padding 20/60/140/60, odstęp 60 - jak panel logowania):
  okruszki „Strona główna / Rejestracja” + „Section heading” (Desktop Large) „Zarejestruj się” (odstęp 80); pod nimi
  rząd „Treść” (odstęp 80): **po lewej kolumna „Kroki rejestracji”** `10349:970` (320 px): „KROK 1 Z 3” (Uppercase S
  #656766), pionowy stepper - kwadraty 32 px z numerem (aktywny czarny, pozostałe białe z ramką 20 %), łączniki 1 px,
  etykiety Body 4 Bold / Thin; kreska; „Masz już konto?” + link „Zaloguj się” (#173EA3, podkreślony - dodany przez
  Claude, do akceptacji). **Po prawej karta „Formularz”** `10349:993` (biała, ramka 1 px #1A1A1A 20 %, padding 64,
  odstęp 56): grupy „Dane osobowe” i „Dane kontaktowe” (tytuł H3 + kreska 1 px 20 % + „* Pole obowiązkowe”
  Body 6 Footer), pola w 2 kolumnach (odstęp 24): etykieta Table Bold 14/500 + czerwona gwiazdka, pole 48 px (ramka
  1 px 20 %, placeholder Body 3 #656766); hasła z ikoną lucide/eye-off; przy „Nazwa użytkownika” lucide/info; pod
  hasłami szara ramka z wymaganiami hasła (treść z makiety „Zmiana hasła” w „7. Moje konto”); „Adres e-mail”
  nieaktywny (tło #EFEFEF). Zgody - 3 checkboksy 20 px (linki Regulamin / zasady RODO #173EA3), przyciski „Przycisk
  CTA 46 px” Secondary „Anuluj” + Primary „Dalej” (200 px), zgody i przyciski oddzielone kreskami. Gwiazdka #9A1C31
  (czerwień KRONIK@ - do potwierdzenia). Pola i checkboksy to zwykłe ramki (w projekcie nie ma komponentu pola
  formularza). Tylko Desktop Large; pozostałe breakpointy po akceptacji.

- 2026-11-30 - **Figma, wzornik „Pole formularza” (komponent input)** (prośba użytkownika: design system stanów pola).
  Strona „formularz rejestracyjny”, ramka dokumentacji **„Pole formularza - wzornik”** `10366:1527` (x 2916, y -5168,
  na prawo od makiet; użytkownik w międzyczasie przesunął „Desktop Large” `10327:59459` na x 1276 i dodał drugą ramkę
  „Desktop Large” `10327:77662` - nie ruszana). W niej **zestaw komponentów „Pole formularza”** `10365:1726`:
  **Typ** = Tekst / Hasło × **Stan** = Domyślny / Hover / Focus / Wypełnione / Błąd / Poprawne / Tylko do odczytu /
  Nieaktywne (16 wariantów, szer. 384, w makietach Fill). Właściwości: Etykieta, Wymagane (gwiazdka), Ikona info,
  Placeholder, Wartość, Podpowiedź + Treść podpowiedzi, Komunikat błędu. Konwencje wzięte z istniejących pól
  (wyszukiwarka „Pasek wyszukiwarki”, „Sortowanie”, „Wybierz jednostkę”, „Zmiana hasła”): pole 48 px, padding 0/16,
  ramka 1 px **#E5E5E5**, bez zaokrągleń; Hover = nakładka #1A1A1A 6 %; Focus = pierścień 2 px #1A1A1A 2 px od pola
  (prostokąt „Focus ring” -4/-4 jak w „Sortowaniu”) + kursor; Błąd = ramka + komunikat ze zmiennej **„Kronika Red”**
  + lucide/circle-alert; Poprawne = ramka ze zmiennej **„OK”** + lucide/check; Tylko do odczytu = tło #F6F6F6, tekst
  #656766; Nieaktywne = krycie 50 %. **Style tekstu:** etykieta i gwiazdka Table Bold, tekst w polu Button Thin
  (placeholder #656766, wartość #1A1A1A), podpowiedź i błąd Table Thin. Pod zestawem tabela „Stany i zachowanie”
  (opis + instancje obu typów) i „Zasady” (wymiary, style, kolory, hasło, właściwości, dostępność).
  **Makieta rejestracji przepięta:** 9 pól w karcie „Formularz” to teraz instancje (`Pole formularza / <etykieta>`);
  „Adres e-mail” = Tylko do odczytu. Przez to placeholdery zmieniły się z Body 3 16 px na Button Thin 15 px, a ramki
  z #1A1A1A 20 % na #E5E5E5. Do decyzji: Hover (#F0F0F0) jest bardzo podobny do Tylko do odczytu (#F6F6F6);
  gdzie ma docelowo leżeć komponent (teraz obok makiety, nie na „Buttons” - to nie przycisk).

- 2026-11-30 - **Opis zmian strony głównej dla programistów** (prośba użytkownika): tekst użytkownika uporządkowany
  (zmiany ogólne, potem sekcje od Hero do Instytucji Partnerskich) i uzupełniony z Framera - plik
  `docs/zmiany-strona-glowna-dla-programistow.md`. Implementacja `kronika-dev.itl.waw.pl` jest niedostępna z sesji
  Claude (serwer poza publicznym internetem, adres dodany do sieci środowiska, ale proxy go nie osiąga) - porównanie
  z implementacją robi użytkownik. **Zmiana zasady nagłówków:** tytuły sekcji Home teraz **każdy wyraz z wielkiej
  litery** („Nasze Zasoby”, „Dołącz do Nas”, „Instytucje Partnerskie”) - zastępuje zasadę „jak zdanie” z 2026-11-24.
  Zauważone we Framerze (bez zmian): turkusowy prostokąt `E5YdT_NZS` (125 × 43, absolutny) w sekcji Instytucji
  widoczny na wszystkich breakpointach; na Tablecie „Polskie Zasoby Cyfrowe” ma paddingi boczne 36 px, pozostałe
  sekcje 24 px.
  **Wersja robocza opisu jest teraz w edytowalnym dokumencie Claude** „Kronika - aktualizacja wyglądu strony głównej”
  (https://claude.ai/artifact/4gjNEafMTbC2HMQEkWqVKQ) - użytkownik go poprawia; plik `.md` i `.docx` w `docs/` są
  nieaktualne. Opis = zmiany od obecnej implementacji do stanu docelowego we Framerze.
  **Stan Framera 2026-11-30: zdjęcia w sekcji Kategorie** mają wysokość **520 px** (Duży desktop i Desktop 1024) i
  **440 px** (Tablet) - wpis z 2026-11-24 o 580 px jest nieaktualny.

- 2026-12-04 - **Figma (ORYGINAŁ, wyjątek od pracy na kopii - zgoda użytkownika w tej sesji): strona „Buttons”,
  sekcja „Tertiary”** (`8578:129042`, w „Przyciski – specyfikacja”) uporządkowana i uzupełniona o **stany Focus**
  (prośba użytkownika). Powód wyjątku: w kopii roboczej ta sekcja była nieaktualna (bez „Wyczyść filtry”), a Focus to nowe
  warianty zestawów - przenoszenie z kopii dałoby duplikaty komponentów. Nic do przeniesienia.
  - Układ: kolumna „Opis” + ramka **„Warianty”** `10824:1464` z trzema grupami jedna pod drugą (odstęp 40): tytuł grupy
    13/500 #1A1A1A + font + kolor (12/450 #737373), zestaw komponentów (fioletowa przerywana ramka #9647FF, padding 16/24,
    odstęp 40), pod wariantami podpisy stanów 12/450 #737373. Stara ramka `10748:79877` (z podpisami „Home”, „font:…”) usunięta.
  - **„Wyszukiwanie zaawansowane”** (dół Hero) - dawna zwykła ramka zamieniona na zestaw **„Przycisk Wyszukiwanie
    zaawansowane”** `10824:1449` (Stan = Domyślny `10824:1448` / Hover `10827:1403` / Focus `10824:1450`), bez własnego tła. Zestaw leży
    w ciemnym panelu „Tło strony (Hero) - nie część przycisku” (#222222, padding 20/32/32/32) z podpisem „Tło strony #222222
    (sekcja Hero) - przycisk nie ma własnego tła” (#A3A3A3) - żeby było widać, że ciemne tło to tło strony. Instancje na makietach Home nie są podpięte pod ten komponent
    (do przepięcia - punkt w „Do zrobienia”).
  - **„Przycisk Wyczyść filtry”** `10559:20342`: nowy wariant Focus `10824:1455`. **„Tabela - domyślny, hover i focus”**
    (zmieniona nazwa, `10182:15268`): nowy wariant Focus `10824:1459`. Opisy zestawów uzupełnione.
  - **Focus przycisków tekstowych (zasada):** prostokąt „Focus ring” (absolutny, **-2/-2, wymiar +4, obrys 2 px OUTSIDE**,
    bez zaokrągleń; prośba użytkownika, ten sam dzień - wcześniej inside -4/+8, wygląd identyczny, ale outside = CSS
    `outline: 2px` + `outline-offset: 2px`) = 2 px odstępu od przycisku; na ciemnym tle strony **#FFFFFF**, na jasnym
    tle **#173EA3** (Claude ustawił #1A1A1A, kolor zmieniony w Figmie przez użytkownika). Pozostałe pierścienie focus
    na „Buttons” (Dodaj do kolekcji, Podpowiedź wyszukiwania, Sortowanie, Przycisk konta) nadal inside -4/+8.
  - Ten sam dzień: **„Wyszukiwanie zaawansowane” dostał stan Hover** `10827:1403` (podkreślenie tekstu, kolor bez zmian,
    jak w innych tertiary); kolejność Domyślny / Hover / Focus. Hover w „Tabela…” stracił podkreślenie (zmiana w Figmie
    poza Claude) - **przywrócone na prośbę użytkownika** (`10182:15274`). Zauważone przy tym: stan Domyślny `10182:15270`
    też ma teraz podkreślenie (wcześniej nie miał; nie ruszano) - Domyślny i Hover wyglądają tak samo, do decyzji.
  - Opis sekcji „Aktualnie tylko na dole Hero strony głównej” zostawiony bez zmian, choć sekcja obejmuje już filtry i tabele.

- 2026-12-04 - **Figma (ORYGINAŁ, zgoda użytkownika w sesji): strona „Buttons”, sekcja „Linki”** (`8578:129398`)
  przebudowana jak „Tertiary” (prośba użytkownika): ramka „Warianty” z dwoma rzędami jeden pod drugim, w każdym zestaw
  Domyślny / Hover / Focus + podpisy stanów. Szara ramka „Container” `10182:15286` (#EBEBEB) usunięta.
  - **„Link zewnętrzny z ikoną”** `10830:1406` (dawna ramka „Zobacz na mapie”): Domyślny `10830:1405`, Hover `10830:1407`
    (tekst i ikona #193680), Focus `10830:1411`.
  - **„Link”** `10830:1415` - dotychczasowy komponent `7110:79296` (leżał w ramce „nieaktualne”, a ma **68 instancji**:
    „5. Instytucje” 44, „NAWIGACJA I” 24) zamieniony w zestaw i przeniesiony do sekcji; jest teraz wariantem
    Stan=Domyślny, instancje bez zmian. Nowe: Hover `10830:1416` (#193680), Focus `10830:1418`.
  - Focus linków: pierścień 2 px **#173EA3**, obrys outside, -2/-2, +4 (jak w „Tertiary” na jasnym tle).
  - Ten sam dzień: w zestawie **„Link”** użytkownik zdjął podkreślenie ze stanów Domyślny i Focus (w Figmie) - teraz
    **Domyślny i Focus bez podkreślenia, Hover podkreślony** (#193680; podkreślenie Hover dodane przez Claude na prośbę
    użytkownika, `10830:1417`). Dotyczy też 68 instancji na „5. Instytucje” i „NAWIGACJA I”. Zasada: Focus = stan
    Domyślny + pierścień. „Link zewnętrzny z ikoną” nadal podkreślony we wszystkich stanach.

- 2026-12-07 - **Figma (ORYGINAŁ, prośba użytkownika z linkiem do oryginału): strona „Buttons”, ramka „breadcrumbs”**
  `10925:31045` (3 wiersze: nagłówek grupy „Breadcrumbs”, „Breadcrumbs na zdjęciu (hero)”, „Breadcrumbs na jasnym tle”)
  **przeniesiona z tabeli „Przyciski – przegląd”** (`8347:118332`, była między „Przycisk Panel” a „Strona: Home · hero”)
  **na koniec listy „Przyciski – specyfikacja”** (`8475:125989`, w ramce „Specyfikacja przycisków” `8578:129842`), po
  „Sekcja – Fonty”, z nowym szarym separatorem `10937:1405`. Ramka dostała pionowy auto layout (odstęp 0) i szerokość
  Fill (1173 px). Nic do przeniesienia (ramki nie ma w kopii roboczej).
  Ten sam dzień (prośba użytkownika): **przebudowana na wzór reszty listy** (jak sekcja „Linki”) i przemianowana na
  **„Sekcja – Breadcrumbs”** `10925:31045` (poziomy auto layout, odstęp 48): „Opis” `10938:1405` (240 px, odstęp 8) -
  tytuł „Breadcrumbs” 20/500 #1A1A1A + opis 13/450 #737373 „Ścieżka nad nagłówkiem strony. Dwa warianty: na zdjęciu
  (hero) i na jasnym tle.”; „Warianty” `10938:1407` (odstęp 40) z grupami „Na zdjęciu (hero)” `10938:1408` i „Na jasnym
  tle” `10938:1410` (tytuł grupy 13/500 #1A1A1A, odstęp 8, pod nim dotychczasowy podgląd: `8347:118584`, `8347:118627`,
  bez zmian w środku). Stare wiersze tabeli (`8347:118564`, `8347:118566`, `8347:118621`) usunięte.

- 2026-12-07 - **Figma (ORYGINAŁ, prośba użytkownika): komponent „Breadcrumbs” `10941:44992` i podmiana okruszków na
  makietach** (zasada „Breadcrumbs (okruszki) w Figmie” wyżej). Komponent zrobiony z ramki `8351:120641` (podgląd
  „Na jasnym tle” w „Sekcja – Breadcrumbs”, miejsce bez zmian): warstwy „Poziom 1-4” / „Separator 2-4”, dodany ukryty
  4. poziom, „/” dostały styl Breadcrumbs (wygląd bez zmian). **35 okruszków na jasnym tle zamienionych na instancje**
  (te same teksty, styl tekstu wg breakpointu): „7. Moje konto” 16, „9. Zarządzanie obiektami” 7, „8. Zarządzanie
  użytkownikami” 1, „0. Panel logowania” 9 (w tym 5 w ramce „robocze”), „formularz rejestracyjny” 2. Zmiana wyglądu
  przy okazji: wcześniej odstęp 6 i pierwszy poziom #767676; na logowaniu i rejestracji („Strona główna / …”) było
  500, odstęp 8, #767676 / #222222 - teraz wszędzie wygląd komponentu.
  **Nie ruszane** (inny wygląd - białe na zdjęciu/ciemnym tle): „4. Zasoby/Kolekcje” 12 (ramki „Breadcrumb”, ukośniki
  jako wektory, odstęp 4) i „Pomoc Nowe” 12 (białe teksty, odstęp 6). Nie przeszukiwano starych stron („16.07 - Mockups
  - All”, „1. Main - …”, „1. Główna - testy 2”). Na stronach „1. Główna 2.0”, „2. O Portalu”, „3. Zasoby/Obiekty”,
  „5. Instytucje”, „NAWIGACJA I/II” okruszków nie ma.

- 2026-12-07 - **Figma (ORYGINAŁ, prośba użytkownika): okruszki 20 px od góry sekcji** - wszystkie 35 instancji
  „Breadcrumbs”. Było: „Content wrapper” bez paddingu i odstęp 24 px (Moje konto: zmiana hasła / e-mail, usuwanie
  konta; Zarządzanie użytkownikami) lub 20 px (Moje konto - główna, Zarządzanie obiektami, „Moje konto” na stronie
  logowania) od ramki z nawigacją; Mobile - padding 16; „Section / Login” w „robocze” - padding 48. Teraz: odstęp
  między nawigacją a sekcją 0, padding górny sekcji 20 (makiety z odstępem 24 / 16 / 48 przesunęły się w górę o 4 / -4 /
  28 px). Logowanie (aktualne 4 breakpointy) i rejestracja miały już 20 - bez zmian.
- 2026-12-07 - **Figma (ORYGINAŁ): ciemne okruszki 24 px od góry hero** (zasada wyżej). „4. Zasoby/Kolekcje” - wszystkie
  12 już miały 24 (padding „Section / Hero”). „Pomoc Nowe” - 9 miało 24; 3 tablety (ramki „inside” `7893:2935`,
  `7896:5673`, `7897:7777`) padding 32 → 24. Hero ma stałą wysokość i treść wyśrodkowaną w pionie, więc tytuł
  i opis na tych tabletach przesunęły się o ok. 4 px w górę.
- 2026-12-07 - **Figma (ORYGINAŁ, prośba użytkownika): wariant ciemny okruszków i podmiana 24 białych okruszków.**
  Komponent „Breadcrumbs” zamieniony w zestaw `10954:1660` (Tło=Jasne `10941:44992` - 35 dotychczasowych instancji
  zostało podpiętych z treścią; Tło=Ciemne `10954:1652` - kopia z białymi tekstami). W „Sekcja – Breadcrumbs” stare
  podglądy (grupy „Na zdjęciu (hero)” i „Na jasnym tle”, z podpisami „breadcrumbs” / „Zarządzanie obiektami”) usunięte;
  zamiast nich grupa z zestawem i podpisem; opis sekcji: „Ścieżka na górze sekcji strony. Dwa warianty: na jasnym tle
  i na zdjęciu / ciemnym tle (hero).” Instancje Tło=Ciemne: „4. Zasoby/Kolekcje” 12 („KRONIK@ / Zasoby / Kolekcje
  publiczne”; wcześniej ramki „Breadcrumb” z ukośnikami-wektorami 18 px i odstępem 4) i „Pomoc Nowe” 12 („KRONIK@ /
  Pomoc”; wcześniej odstęp 6). Odstęp od góry hero 24 px bez zmian.
- 2026-12-07 - **Figma (ORYGINAŁ): odstęp okruszki → nagłówek 80 / 80 / 60 / 60** (zasada w „Stałe zasady
  projektowe”). Sprawdzone wszystkie 35 jasnych okruszków. Poprawione: „0. Panel logowania” Mobile (`10249:39941`)
  48 → 60; „9. Zarządzanie obiektami” Tablet (`7716:16453`) 80 → 60. Reszta już zgodna (Moje konto - główna, Zarządzanie
  obiektami, logowanie, rejestracja). Pominięta robocza makieta logowania (`6132:86620`, nagłówek w karcie, bez kreski).
  **Do decyzji:** 13 podstron z przyciskiem „Powrót” między okruszkami a tytułem (Moje konto: zmiana hasła / e-mail,
  usuwanie konta - 12; Zarządzanie użytkownikami - 1): okruszki → „Powrót” 28 px (Usuwanie konta DL 40), „Powrót” →
  tytuł 52 px, czyli okruszki → tytuł ok. 116-128 px. Nie ruszane.
- 2026-12-07 - **Figma (ORYGINAŁ): ręczne nagłówki z kreską → instancje „Section heading”** (zasada wyżej). Zamienione
  **29** tytułów stron (tekst 24-32 px + linia): „7. Moje konto” 17 (zmiana hasła / e-mail, usuwanie konta - 4 breakpointy
  + dodatkowa makieta „Usuwanie konta”; „Moje konto” - 4 breakpointy), „0. Panel logowania” 1 („Moje konto” DL),
  „8. Zarządzanie użytkownikami” 1, „9. Zarządzanie obiektami” 3 (DL), „O Portalu” 6 (Tablet / Mobile: „Portal
  KRONIK@”, „Cyfrowa archiwizacja”, „Dowiedz się więcej”), „Instytucje” 1 (Tablet „Instytucje partnerskie”). Zmiana
  wyglądu: na Desktop Large tytuł 32 → 28 px (styl H2 komponentu), Mobile 26 → 24 px; wysokość nagłówka mniejsza o 5-11 px.
  **Nie ruszane (do decyzji):** (1) „Zarządzanie obiektami” DS / Tablet / Mobile / DL `7904:49600` - w wierszu tytułu
  jest przycisk „Dodaj obiekt”, którego komponent nie obsługuje; (2) śródtytuły 20-24 px z kreską (m.in. „Dane
  użytkownika”, „Zmiana hasła” na Mojim koncie, „Nie masz jeszcze konta?” na roboczym logowaniu); (3) nagłówki grup
  H3 w formularzu rejestracji („Dane osobowe”, „Dane kontaktowe”) i we wzorniku pola formularza; (4) „Wynik
  wyszukiwania” na Instytucjach (22 px, 3 elementy); (5) stare makiety (OLD MOBILE / OLD TABLET, 1920, „Group …”).
  Decyzja użytkownika (ten sam dzień): **stare makiety pomijamy** (nie podmieniamy); punkty 1-4 - wrócić później.
- 2026-12-07 - **Figma (ORYGINAŁ): nowy zestaw „Section subheading”** `11016:20254` (prośba użytkownika: nagłówek
  drugiego rzędu, podobny do „Section heading”) - klon „Section heading” `3350:38625` na „- KOMPONENTY - nowe
  (robocze)”, ramka „komponenty”, x 8974, y 2935 (pod „Section heading”, poniżej luźnych „Zobacz wszystkie” / „arrows
  navi”). Zmienione tylko: nazwa, opis, styl tytułu (H3 zamiast H2), przykładowy tekst „Dane użytkownika”. Instancji na
  makietach jeszcze nie ma - śródtytuły (Moje konto 20 px bez stylu; rejestracja „Dane osobowe” H3 + „Pole obowiązkowe”)
  do podmiany później (punkty 2-3 wyżej).
- 2026-12-07 - **Audyt zasad na makietach rejestracji i logowania** (ORYGINAŁ, ramka `10925:78361` na „formularz
  rejestracyjny”, 10 makiet). Zgodne: marginesy, nav/stopka, okruszki 20 px od góry sekcji, tytuły jako „Section heading”,
  style tekstu, przyciski CTA, ikony lucide. **Poprawione od razu** (zgoda użytkownika): 10 ręcznych okruszków zamienionych
  na instancje „Breadcrumbs” (Jasne; treść „Strona główna / Rejestracja” lub „/ Logowanie”, styl tekstu wg breakpointu;
  nowe ID 11024:8723-8795) i odstęp okruszki → tytuł na Mobile 48 → 60 (rejestracja `10925:72626`, logowanie
  `10925:72387`). **Zostaje do decyzji:** kroki 2 i 3 tylko w DL; śródtytuły „Dane osobowe” / „Dane kontaktowe” i nagłówki
  kroków 2-3 ręczne zamiast „Section subheading”; tekst „Na Twój adres e-mail…” (krok 2) bez stylu; 36 instancji „Pole
  formularza” podpiętych do komponentu z kopii roboczej (zdalnego), nie do lokalnego `10365:1726`; „Section heading” ma
  kolor tytułu #000000 zamiast #1A1A1A (uwaga do komponentu).
- 2026-12-07 - **Rejestracja/logowanie, ciąg dalszy** (prośba użytkownika: „zrób też 4. i 5.”). (a) 10 śródtytułów zamienionych
  na instancje „Section subheading” (wariant wg breakpointu, Fill): „Dane osobowe” / „Dane kontaktowe” w krokach 1 DL/DS/T/M
  (ramka „Nagłówek grupy” zostaje, w niej instancja + „Pole obowiązkowe”) oraz nagłówki kroków 2 i 3 (cała ramka → instancja);
  nowe ID 11025:8569-8632. Odstęp tytuł → kreska teraz 8 px z komponentu (wcześniej ręcznie 12). (b) Tekst „Na Twój adres
  e-mail…” (krok 2): cały w stylu „Body 3” (DL); adres e-mail stracił pogrubienie 500 (nie ma stylu 16 px / 500).
  (c) **Komponent „Section subheading”**: tekst tytułu Fill + zawijanie (był Hug i długi tytuł kroku 3 wychodził poza ramkę).
  (d) Okruszki z poprzedniego wpisu: styl „Breadcrumbs” wg breakpointu faktycznie przypisany dopiero teraz (pierwsza próba
  z ID stylu bez końcowego przecinka zdejmowała styl). **Uwaga techniczna:** ID stylu brać z `getLocalTextStylesAsync()`
  (`style.id` ma na końcu „,”), nie wpisywać ręcznie.
- 2026-12-07 - **Rejestracja/logowanie: „Pole formularza” podpięte pod lokalny komponent** (prośba użytkownika, punkt 6
  audytu). 36 instancji w ramce `10925:78361` (24 Tekst/Domyślny, 8 Hasło/Domyślny, 4 Tekst/Tylko do odczytu) przełączone
  z komponentu z kopii roboczej (zdalnego) na lokalny zestaw „Pole formularza” `10365:1726` (ramka „Pole formularza -
  wzornik” `10366:1527`) tym samym wariantem; właściwości (etykiety, placeholdery, wymagane, ikona info) i wysokości bez
  zmian, sprawdzone automatycznie i na screenshotach. Zdalnych „Pole formularza” w tej ramce już nie ma.
- 2026-12-07 - **Kolor w „Section heading” `3350:38625` i „Section subheading” `11016:20254`** (prośba użytkownika): tekst
  tytułu i kreska we wszystkich 4 wariantach obu zestawów = #1A1A1A (wcześniej tytuł #000000 poza DL headingu, kreska
  #333333 poza DL headingu). 123 instancje bez nadpisanego koloru - przejęły zmianę. Brak zmiennej/stylu koloru #1A1A1A
  w pliku - kolor wpisany wprost.
- 2026-12-07 - **Rejestracja: kroki 2 i 3 w Desktop Small / Tablet / Mobile** (prośba użytkownika, punkt 3 audytu; ORYGINAŁ,
  ramka `10925:78361`). 6 nowych makiet w rzędach kroków DL (krok 3: y 0, krok 2: y 2483; x 1488 / 2560 / 3418):
  DS krok 2 `11037:8001`, T krok 2 `11037:9164`, M krok 2 `11037:10298`, DS krok 3 `11037:11424`, T krok 3 `11037:12579`,
  M krok 3 `11037:13721`. Zbudowane z DL danego kroku; nawigacja, stopka, marginesy i odstępy sekcji, układ „Treść”
  (DS obok siebie, gap 48, kroki 260 px; T/M jedno pod drugim, gap 40/32) wzięte z kroku 1 tego breakpointu. Karta:
  padding 48/40/24, gap 40/40/32. Warianty „Section heading” / „Section subheading” i style tekstu wg breakpointu;
  na Mobile przycisk na całą szerokość. Okruszki 20 px od góry, okruszki → tytuł 80/60. Na Mobile kroku 3 długi tytuł
  strony zawija się (nadpisanie w instancji: tekst Fill + zawijanie) - komponent „Section heading” ma tekst Hug i długie
  tytuły wychodzą poza ramkę; do decyzji, czy poprawić w komponencie (jak w „Section subheading”).
- 2026-12-07 - **Rejestracja: bez przerwy między treścią a stopką** (zgłoszenie użytkownika: zbędne 23 / 13 / 1 px).
  12 makiet rejestracji (kroki 1-3 × 4 breakpointy) miało stopkę ustawioną ręcznie (bez auto layoutu) z przerwą
  23 (DL krok 1), 9 (DL kroki 2-3), 13 (DS, Tablet), 1 px (Mobile). Teraz jak logowanie: pionowy auto layout,
  kolejność nawigacja → sekcja → stopka, odstęp 0, wysokość Hug - przerwa nie wróci po zmianach treści. Makiety
  logowania były już poprawne. Uwaga: ramki `10925:78361` już nie ma (makiety leżą wprost na stronie
  „formularz rejestracyjny”).
- 2026-12-07 - **Rejestracja krok 1: odstęp między zgodami (checkboxy) 16 px** (prośba użytkownika). Ramka „Zgody”
  DL `10925:72091` 20 → 16; DS `10925:72511`, Tablet `10925:72601`, Mobile `10925:72691` miały już 16.
- 2026-12-07 - **Rejestracja krok 1: tekst w infoboksie „Podpowiedź / Hasło” w stylu „Body 4 Thin”** (prośba
  użytkownika; 15 px / 400 / 150 %, kolor #656766 bez zmian). DL `10925:72079` już miał ten styl; DS `10925:72499`,
  Tablet `10925:72589`, Mobile `10925:72679` - zmiana z „Body 6 Footer” (13 px). Infoboksy wyższe (makiety Hug).
- 2026-12-07 - **Rejestracja: cyfry w kwadratach steppera (ramki „Znacznik”) w stylu „Table Bold”** (14 px / 500;
  prośba użytkownika, wzór `10925:72037`). Wszystkie 20 cyfr na stronie „formularz rejestracyjny” (krok 1 i krok 2,
  4 breakpointy; krok 3 ma same ikony check) - zmiana z „Body 4 Bold” (15 px). Kwadraty bez zmian (32 × 32).
- 2026-12-07 - **Rejestracja: infoboks hasła - tekst #1A1A1A** (zgłoszenie użytkownika: za mały kontrast; wybrana
  propozycja 1 z 3). Tekst „Hasło musi składać się…” na 4 breakpointach (`10925:72079`, `72499`, `72589`, `72679`)
  #656766 → **#1A1A1A** na tle #F6F6F6: kontrast 5,4:1 → ok. 16:1. Tło bez zmian (biel dałaby tylko 5,8:1).
  Odrzucone: białe tło + ramka (za podobne do pól), niebieskie tło #EAF0FB + #173EA3 (nowy kolor spoza palety).
- 2026-12-07 - **Rejestracja: checkboxy zgód wg wzoru użytkownika** `11052:82072` (luźna ramka „checkbox” na stronie
  „formularz rejestracyjny”): kwadrat 20 × 20, białe tło, ramka **1 px #A6A6A6** (inside, było #1A1A1A 60 %), etykieta
  **„Body 4 Thin”** (15 px / 400, było Body 3 16 px; na DS/T/M styl zdalny z kopii), odstęp 12, wyśrodkowanie w pionie.
  Zmienione wszystkie 12 ramek „Zgoda / …” (13 lat, Regulamin, RODO × 4 breakpointy). Kolory bez zmian: tekst #1A1A1A
  (we wzorze #1B1B1B - zostawione #1A1A1A wg zasady kolorów), linki #173EA3 z podkreśleniem, gwiazdka #9A1C31.
  Checkbox nie jest komponentem (ani wzór, ani makiety) - do decyzji, czy zrobić komponent ze stanami.
- 2026-12-07 - **Rejestracja krok 1: odstęp poziomy między polami formularza 24 → 20 px** (prośba użytkownika). Ramki
  „Wiersz / …” (Imię i nazwisko, Nazwa użytkownika z „Pustą kolumną”, Email, Hasło, Kontakt) na DL, DS i Tablecie -
  15 wierszy; pola Fill, więc szersze o 2 px (DL 385, DS 263, Tablet 338). Mobile bez zmian (pola jedno pod drugim,
  odstęp pionowy 24); wzornik „Pole formularza - wzornik” (48) bez zmian.
- 2026-12-07 - **Rejestracja krok 1: odstęp pionowy między rzędami pól 24 → 28 px** (prośba użytkownika). Na DL
  użytkownik sam owinął 4 rzędy „Dane osobowe” w ramkę „Frame 427320013” `11052:82080`
  (w „Pola”, nad infoboksem) - tej ramce odstęp 28; taka sama ramka dodana na DS `11072:10699`, Tablecie `11072:10700`
  i Mobile `11072:10701`. Odstęp rzędy → infoboks hasła zostaje **24** („Pola” g24). „Pola” w „Dane kontaktowe”
  (1 rząd) 28. Mobile: pola jedno pod drugim w rzędzie też 28 (każde pole to osobny „rząd”).
- 2026-12-07 - **Rejestracja krok 3: nowy tekst karty** (prośba użytkownika, ze zrzutu; na DL zmienił sam): śródtytuł
  „Witamy w portalu KRONIK@”, lista w trybie rozkazującym („Twórz kolekcje…”, „Dodawaj interesujące adnotacje…”,
  „Poznawaj bliżej zasoby…”, „Miej wpływ na rozwój portalu…”). Przeniesione 1:1 z DL na DS / Tablet / Mobile.
- 2026-12-07 - **Siatka kolumn wprowadzona** (pytanie użytkownika o 320 / 260 px steppera; propozycja Claude
  zaakceptowana: 12 / 12 / 8 / 4 kolumny, odstęp 20 / 20 / 16 / 16, układ boczny 3 + 1 + 8 - zasada w „Stałe zasady
  projektowe”). Uzasadnienie: Home już pasuje (karty „Nasze Zasoby” DL 315 = 3 kol., DS 304 = 4 kol., kafelki DS 223 =
  3 kol.). W Figmie (oryginał) 4 nowe style siatek (ID: DL `S:af15e833…`, DS `S:ae7e92a7…`, T `S:94e77725…`,
  M `S:bf03db11…`), przypisane do 16 makiet strony „formularz rejestracyjny” (rejestracja i logowanie). Rejestracja
  kroki 1-3: DL stepper 320 → **315**, odstęp 80 → **131,67**, karta 920 → **873,33**; DS stepper 260 → **223**,
  odstęp 48 → **101**, karta 644 → **628**. Przy okazji: ramka rzędów „Frame 427320013” na DL miała szerokość Hug
  (790) i wystawała z karty - teraz Fill. Wcześniejsze 320 / 260 nie wynikały z żadnej zasady (ustawione na oko).
- 2026-12-07 - **Rejestracja: układ 3 + 9 zamiast 3 + 1 + 8** (użytkownik: odstęp nawigacja boczna → treść za duży;
  wybrany wariant A z trzech: A 3 + 9, B 4 + 8, odstęp spoza siatki). Kroki 1-3 DL i DS: odstęp **20**, karta DL
  **985**, DS **709** (stepper bez zmian 315 / 223). Zasada w „Stałe zasady projektowe” zaktualizowana.
- 2026-12-07 - **Rejestracja: ostatecznie układ 4 + 8** (użytkownik po obejrzeniu 3 + 9: „to już lepiej 4 + 8”). Kroki
  1-3 DL i DS: stepper DL **426,67**, DS **304**; odstęp **20**; karta DL **873,33**, DS **628**. Zasada zaktualizowana.
  Tego samego dnia (prośba użytkownika): zawartość „Kroki rejestracji” (stepper, kreska, „Masz już konto?”) na szerokość
  **3 kolumn** - prawy padding ramki DL 111,67 / DS 81; kreska pod stepperem DL 315, DS 223.
- 2026-12-07 - **Rejestracja: nawigacja boczna na 3 kolumny** (użytkownik: „nie na cztery, a na trzy kolumny”).
  „Kroki rejestracji” w krokach 1-3: DL 426,67 → **315** (`10925:72033`, `10925:72123`, `10925:72162`), DS 304 → **223**
  (`10925:72453`, `11037:8009`, `11037:11432`), prawy padding → 0; karta (Fill) DL **985**, DS **709**. Zasada zaktualizowana.
- 2026-12-07 - **Rejestracja: teksty opisowe w nawigacji bocznej = Body 3 breakpointu** (prośba użytkownika, wzór
  `10925:72035`). W 12 ramkach „Kroki rejestracji” etykiety kroków oraz „Masz już konto?” / „Zaloguj się” (44 teksty) →
  „Body 3” z grupy breakpointu (DL/DS 16, T/M 15, 350); kolory i podkreślenie linku zachowane. Aktywny krok nie jest już
  pogrubiony (było Body 4 Bold) - wyróżnia go czarny kwadrat z cyfrą i ciemny kolor (jak w wersji użytkownika na DL).
  Bez zmian: „KROK X Z 3” (Uppercase S) i cyfry (Table Bold).
- 2026-12-07 - **„KROK X z 3” - małe „z”** (prośba użytkownika). W 12 tekstach licznika kroków litera „z” ma
  nadpisaną wielkość liter „oryginalna” (reszta tekstu dalej w stylu „Uppercase S”, wersaliki). Uwaga: Figma odpina
  styl od samej litery „z” (parametry fontu te same); ponowne przypięcie stylu przywróci wielkie „Z”.
- 2026-12-07 - **Rejestracja: padding białej karty na DL 64 → 48** (użytkownik: „64 wydaje się za duży”). Karty kroków
  1-3 na Desktop Large (`10925:72056`, `10925:72142`, `10925:72181`) mają teraz 48 ze wszystkich stron, jak na Desktop
  Small. Pozostałe bez zmian: DS 48, Tablet 40, Mobile 24.
- 2026-12-07 - **Rejestracja: ikony w kartach kroków 2 i 3: 40 → 32 px** (prośba użytkownika). lucide/mail-check
  (krok 2) i lucide/circle-check (krok 3) na wszystkich 4 breakpointach (8 ikon); grubość linii bez zmian (2).
- 2026-12-07 - **Rejestracja Mobile krok 3: tytuł „Twoje konto / zostało aktywowane!”** (prośba użytkownika: „zostało”
  w drugiej linii). W instancji „Section heading” makiety `11037:13721` spacja po „konto” zamieniona na twarde łamanie
  linii (U+2028). We Framerze przy wdrożeniu: łamanie tylko na Mobile (np. `<br>` widoczny < 810 px).
- 2026-12-07 - **Logowanie: dwie opcje logowania na siatce** (prośba użytkownika, sekcja `10925:72218`). Układ
  **5 + 2 + 5** na desktopach (opcje po 5 kolumn, linia podziału w środku odstępu między kolumną 6 i 7) i **3 + 2 + 3** na
  Tablecie (linia między kolumną 4 i 5): kolumny opcji Fill, odstęp wiersza = połowa wolnego miejsca. DL 538,33 / 121,17 /
  linia / 121,17 / 538,33, przyciski **4 kolumny = 406,67**; DS 385 / 90,5 / linia / 90,5 / 385, przyciski Fill; Tablet
  281,75 / 106,75 / linia / 106,75 / 281,75, przyciski Fill. Mobile bez zmian (opcje jedna pod drugą na pełne 4 kolumny).
  Wiersze: DL `10925:72218`, DS `10925:72277`, Tablet `10925:72336`.
- 2026-12-07 - **Nowy widok: „Logowanie formularzem”** (prośba użytkownika; odpowiednik https://kronika.gov.pl/login/form:
  „Zaloguj się”, „* Pole obowiązkowe”, Nazwa użytkownika *, Hasło * z ikoną oka, „Zapomniałeś hasła?”, przycisk „Zaloguj
  się”). Rząd 4 makiet pod logowaniem (y 260): DL `11097:10699`, DS `11097:11130`, Tablet `11097:11556`, Mobile
  `11097:11969` - kopie makiet logowania; okruszki „Strona główna / Logowanie / Formularz”, tytuł „Zaloguj się przez
  formularz” (jak opcja na ekranie wyboru), zamiast dwóch opcji biała karta **„Formularz logowania”** (styl karty
  rejestracji, padding 48/48/40/24, odstęp 24) na siatce: DL **6 kolumn = 650**, DS **6 = 486**, Tablet **6 z 8 = 579,5**,
  Mobile pełna szerokość. W karcie: „Pole obowiązkowe”, pola = instancje „Pole formularza” z rejestracji (odstęp 28, przy
  nazwie użytkownika bez ikony info), link „Zapomniałeś hasła?” (kopia stylu linku „Regulaminem”), przycisk CTA Primary
  „Zaloguj się” (200 px, Mobile Fill; padding nad 16). Sekcja „Nie masz jeszcze konta?” zostawiona jak na logowaniu.
  Do decyzji: „Zapomniałeś hasła?” (forma męska z obecnej strony) → np. „Nie pamiętasz hasła?”. Literówka „w pełnim”
  w „Nie masz jeszcze konta?” **poprawiona na „w pełni”** (prośba użytkownika, 8 tekstów: logowanie i logowanie
  formularzem, 4 breakpointy).
- 2026-12-07 - **„Krok X z 3” zwykłą pisownią** (użytkownik: „KROK - pisz wszędzie normalnie Krok”). 12 liczników kroków:
  tekst „Krok 1 z 3” itd., styl „Uppercase S” (wersaliki) → **„Table Thin”** (14/400), kolor #656766 bez zmian. Zastępuje
  wcześniejsze nadpisanie małego „z”.
- 2026-12-07 - **Nawigacja boczna: licznik „Krok X z 3” → stepper odstęp 20** (prośba użytkownika, wzór jego ramki
  `11052:82737` na DL krok 1). Wszystkie 12 makiet: kroki 2-3 (ramka „Kroki rejestracji”, 32 → 20), DS krok 1
  `11052:82738` (była bez auto layoutu - teraz pionowy, gap 20), Mobile krok 1 - nowa ramka „Licznik i stepper”
  `11116:12934` (gap 20; odstęp do „Masz już konto?” zostaje 32); DL / Tablet krok 1 miały już 20.
- 2026-12-07 - **Karta obok nawigacji bocznej odsunięta 20 px od góry (DL i DS)** (prośba użytkownika, wzór jego ramki
  `11113:84991` na DL krok 1). Karty kroków 1-3 na DL/DS w ramkach „Karta - odsunięcie 20” (padding góra 20, Fill):
  DS krok 1 `11117:12934`, DL krok 2 `11117:12935`, DS krok 2 `11117:12936`, DL krok 3 `11117:12937`, DS krok 3
  `11117:12938`. Tablet i Mobile bez zmian (tam nawigacja nad treścią).
- 2026-12-07 - **Odstęp pod „Section subheading” 40 / 40 / 36 / 32** (prośba użytkownika: jak pod Section heading).
  16 śródtytułów na stronie „formularz rejestracyjny”: „Dane osobowe” / „Dane kontaktowe” → „* Pole obowiązkowe”
  (było 12; odstęp „Pole obowiązkowe” → pola zostaje 32), „Dziękujemy za rejestrację” / „Witamy w portalu KRONIK@” →
  treść (było 24).
- 2026-12-07 - **Ikony nad „Section subheading” w kartach kroków 2 i 3: krycie 80 %** (prośba użytkownika; 8 ikon
  lucide/mail-check i lucide/circle-check, 4 breakpointy; krycie na instancji).
- 2026-12-07 - **Nowa zasada: element → przycisk 40 px** zastosowana na stronie „formularz rejestracyjny”: karty kroków 2
  i 3 (ramki użytkownika „Frame 4273200xx” `11052:82740`-`82747` - część była bez auto layoutu - teraz pionowe, gap 40);
  „Nie masz jeszcze konta?” tekst → „Zarejestruj się” 32 → 40 (logowanie i logowanie formularzem, 8×); DS opcja
  „Zaloguj się przez formularz” `10925:72307` - było rozłożenie space-between (przycisk na dole, 65 px), teraz do góry,
  40 px (przyciski obu opcji na DS nie są już w jednej linii). Bez zmian (już 40): opcje logowania, link „Zapomniałeś
  hasła?” → „Zaloguj się”, kreska nad „Anuluj / Dalej” w rejestracji (padding 40).
- 2026-12-07 - **„Masz już konto? Zaloguj się” w jednej linii tylko na Tablecie i Mobile** (prośba użytkownika).
  Rejestracja krok 1: Tablet `10925:72563`, Mobile `10925:72653` - ramka pozioma, **odstęp 12** (użytkownik: „jak w jednej
  linii, to gap 12”), wyrównanie do linii bazowej.
  DL `10925:72053` i DS `10925:72473` - pytanie i link jeden pod drugim (odstęp 4), jak wcześniej.
- 2026-12-07 - **Białe karty na Tablecie: padding 32 ze wszystkich stron** (najpierw boczny 28, potem decyzja użytkownika:
  32 wszędzie; skala kart DL/DS 48 → Tablet 32 → Mobile 24). Rejestracja krok 1 `10925:72566`, krok 2 `11037:9191`,
  krok 3 `11037:12606`, logowanie formularzem `11097:11940`.
  **Tego samego dnia: białe tło formularza na całą szerokość** (prośba użytkownika). Makiety mają teraz 3 sekcje pod
  nawigacją: „Section / Login” (szara, okruszki + tytuł, dół 60), **„Section / Formularz logowania”** (biała, pełna szerokość,
  padding boczny jak strona, góra/dół 60 / 60 / 48 / 40; DL `11101:12934`, DS `11101:12936`, T `11101:12938`, M
  `11101:12940`) z formularzem bez ramki i tła (szerokość na siatce jak wyżej, padding 0) oraz **„Section / Nie masz
  konta”** (szara, góra 120 / 120 / 100 / 80, dół 140 / 140 / 120 / 100; `11101:12935` / `12937` / `12939` / `12941`).
  **Poprawka (użytkownik: „minus paddingi”):** białe tło nie od krawędzi do krawędzi, tylko **na szerokość kolumny treści**
  (bez paddingów bocznych strony: 1320 / 952 / 778 / 358). Sekcja „Formularz logowania” szara, bez paddingu góra/dół;
  w niej biała karta „Formularz logowania” Fill, bez ramki, padding 48 / 48 / 40 / 24; pola i przycisk w karcie mają
  szerokość z siatki (650 / 486 / 579,5; Mobile Fill).
  **Potem (prośba użytkownika): na desktopach białe tło na 8 kolumn** - karta DL **873,33**, DS **628** (wyrównana do
  lewej); pola i przycisk w środku bez zmian (650 / 486). Tablet i Mobile: tło na całą kolumnę treści (778 / 358).
- 2026-12-07 - **Nowa zasada: kreska „Section heading” → następny element 40 / 40 / 36 / 32** (użytkownik). Zastosowana
  na wszystkich 28 nagłówkach makiet strony „formularz rejestracyjny” (rejestracja kroki 1-3, logowanie, logowanie
  formularzem): było 60 (tytuły stron DL/DS i wszędzie na logowaniu), 48 (Tablet rejestracja), 40 („Nie masz jeszcze
  konta?” i Mobile rejestracja). Logowanie formularzem: odstęp = dolny padding „Section / Login”.

- 2026-12-07 - **Framer: rejestracja krok 1 przeniesiona z Figmy (4 breakpointy)** (prośba użytkownika; makieta
  oryginału `10925:72022` + DS/Tablet/Mobile z tej samej strony). Strona `kkxZgyyC9` (`/form-rejestracyjny`, była pusta,
  1 breakpoint 1200) - szczegóły i ID w „Struktura strony”. Nowe elementy systemu: komponent „Przycisk CTA 46 px”
  i preset linku „Breadcrumbs link”. Nawigacja / stopka / tytuł jako instancje istniejących komponentów. Zmiany od
  razu w głównej wersji Framera (bez brancha), strona nieopublikowana.

- 2026-12-04 - **Audyt kontrastu Hero (kopia robocza, tylko odczyt)**: biały nagłówek „Otwarte Zasoby Polskiej Nauki
  i Kultury” (30-38 px/400 = duży tekst, próg AA 3:1, AAA 4,5:1) i „Wyszukiwanie zaawansowane” (15 px/450 = zwykły tekst,
  AA 4,5:1, AAA 7:1) na zdjęciu bez nakładki. Pomiar tła pod tekstem (kratki 2-4 px): Desktop Large i Tablet - najgorzej
  ok. 11:1 (OK z zapasem). **Desktop Small** - nagłówek średnio ok. 11:1, ale koniec 2. linii („Kultury”) wchodzi na
  jasną część zdjęcia: najgorzej 2,5:1 (ok. 1,4 % tła < 3:1, 14 % < 4,5:1); przycisk najgorzej ok. 5:1. **Mobile** -
  nagłówek najgorzej 3,2:1 (AA tak, AAA nie wszędzie), przycisk średnio ok. 9:1. Rekomendacja (do decyzji): gradient
  przyciemniający po lewej stronie zdjęcia, ciemny kolor tła pod zdjęciem (gdy obraz się nie wczyta), test w szerokościach
  pośrednich (zdjęcie „cover” przesuwa się pod tekstem), cel kliknięcia „Wyszukiwanie zaawansowane” min. 24 px wysokości.

- 2026-12-04 - **Figma (kopia robocza), rejestracja: kroki 2 „Aktywacja konta” i 3 „Gotowe” - Desktop Large**
  (prośba użytkownika; treść ze zrzutów gov.pl „image 3” i „image 5” w ramce `12034:9864`). Strona „formularz
  rejestracyjny” (`12034:7878`), w sekcji „🟡 DO PRZENIESIENIA…” `12041:2913`: **krok 2** `12041:1605`, **krok 3**
  `12041:2247` - kopie kroku 1 `12034:7923` (ta sama nawigacja, okruszki, stopka, układ: stepper po lewej 320 px,
  biała karta po prawej, padding 64, odstęp 40). Nagłówek strony („Section heading”) zmienia się z krokiem:
  „Aktywuj konto” / „Twoje konto zostało aktywowane!”. **Stepper - stany:** ukończony = czarny kwadrat z białym
  lucide/check 18 px, etykieta Body 4 Thin #1A1A1A; aktywny = czarny z numerem, Body 4 Bold; następny = biały
  z ramką 20 %, Body 4 Thin #656766; łącznik między ukończonymi krokami #1A1A1A 100 % (dalej 20 %). Na kroku 3
  wszystkie kroki ukończone, „Gotowe” pogrubione. Blok „Masz już konto? Zaloguj się” usunięty na krokach 2-3
  (konto już istnieje). **Karta kroku 2:** lucide/mail-check 40 px · tytuł H3 „Dziękujemy za rejestrację
  w serwisie KRONIK@” + kreska 20 % · Body 3 „Na Twój adres e-mail **gcsmd@mail.com** został wysłany link do
  aktywacji konta. Sprawdź także folder Spam.” (adres pogrubiony 500, przykładowy) · „Przycisk CTA 46 px”
  Secondary „Wyślij ponownie link weryfikacyjny” (340). **Karta kroku 3:** lucide/circle-check 40 px · H3 „Od teraz
  możesz korzystać z dodatkowych funkcjonalności w portalu KRONIK@” + kreska · lista 4 pozycji (lucide/chevron-right
  20 px + Body 3, odstęp 12) · Primary „Przejdź do portalu KRONIK@” (340). Poprawki treści względem zrzutu (do
  akceptacji): „Twój”, „e-mail”, „kolekcje” małą literą, kropki zamiast średników, przecinek przed „zgłaszając”,
  ostatnie zdanie jako 4. punkt listy (na zrzucie bez strzałki). Tylko Desktop Large, jak krok 1 - pozostałe
  breakpointy po akceptacji.

- 2026-12-07 - **Figma (kopia robocza), rejestracja krok 1: Desktop Small / Tablet / Mobile** (prośba użytkownika,
  makieta Desktop Large `12034:7923`). Strona „formularz rejestracyjny” (`12034:7878`), luzem na stronie (sekcja-znacznik usunięta
  na prośbę użytkownika): **Desktop Small** `12047:5526` (x 3548), **Tablet** `12047:6779` (x 4620),
  **Mobile** `12047:8010` (x 5478; odstępy 48), y −8082. Nawigacja, „Section heading” i „Footer desktop” w wariancie breakpointu,
  style H3 / Body 3 z grupy breakpointu, okruszki 15 / 14 / 14 px, stopka bez odstępu nad sobą (na DL jest 10 px - nie
  ruszano). „Section / Rejestracja”: padding 20/36/140/36, 20/16/120/16, 20/16/100/16; odstęp nagłówek → treść
  60 / 48 / 40; okruszki → tytuł 80 / 60 / 48. **Desktop Small:** układ jak DL (stepper po lewej **260 px**, odstęp
  48), karta formularza padding 48, odstęp grup 48, pola w 2 kolumnach. **Tablet:** stepper i „Masz już konto?” nad
  kartą (odstęp 40), karta na całą szerokość, padding 40, pola w 2 kolumnach. **Mobile:** jak Tablet, odstęp 32, karta
  padding 24, odstęp grup 40, **pola w 1 kolumnie** (wiersze pionowe, odstęp 24, „Pusta kolumna” ukryta), „Anuluj”
  i „Dalej” obok siebie po połowie szerokości. Stepper na Tablecie i Mobile był na chwilę poziomy (najpierw w linii,
  potem z etykietami pod znacznikami wg zrzutu użytkownika), ale **ostatecznie decyzja użytkownika: pionowo, jak na
  desktopie** (Stepper Tablet `12053:7313`, Mobile `12053:7330` - kopie z Desktop Small). Zasada na kolejne kroki
  rejestracji: stepper pionowy na wszystkich breakpointach. Uwaga: sekcji „🟡 DO PRZENIESIENIA - rejestracja krok 2 i 3” `12041:2913`
  już nie ma na stronie (ramki kroków 2 i 3 leżą luzem nad krokiem 1) - zmienił użytkownik. Kroki 2 i 3 nadal tylko DL.

- 2026-12-07 - **Komponenty w kopii roboczej - stan (odczyt)**: na stronie „formularz rejestracyjny” w kopii instancje
  wskazują na **komponenty zdalne** (np. „Section heading” `12031:5647`, „Podwójna nawigacja” `12034:7880`, „Footer
  desktop” `12031:3791`, „Przycisk CTA 46 px” `12034:7898`, ikony lucide) albo na **wzorce z usuniętych stron**
  (np. „Section heading” `3350:38625`, „Category label” `8675:4398`, „Footer desktop” `3380:47610`). Lokalne są tylko
  „Pole formularza” i część przycisków na „Buttons”. Użytkownik chce w kopii te same komponenty co w oryginale
  (strona „- KOMPONENTY - nowe (robocze)” `5892:42898`). **Ograniczenie:** API Figmy nie kopiuje węzłów między
  plikami, a komponenty oryginału są nieopublikowane (np. „Section heading” `UNPUBLISHED`), więc import po kluczu
  nie działa - stronę kopiuje użytkownik ręcznie (Ctrl+C / Ctrl+V), potem Claude przepina instancje na makietach kopii
  na wklejone wzorce (`swapComponent` po nazwie zestawu i wariancie).

- 2026-12-08 - **Strona „- KOMPONENTY - nowe (robocze)” `5892:42898` uporządkowana w ORYGINALE** (wyjątek od pracy na
  kopii - zgoda użytkownika w sesji; strony nie ma w kopii). Komponenty i instancje bez zmian (tylko przeniesione).
  Stara ramka „komponenty” `10925:41068`, ramka stopki `11201:4271` i stare napisy / paski (PASEK GOV, NAWIGACJA KRONIK@,
  TOOLTIPS, FOOTER, „baza - puste breakpointy”, „nagłówki sekcji”) usunięte. Teraz 6 ramek grup (biała karta, tytuł
  96 px + opis, każda pozycja z etykietą: nazwa 32 px + opis 20 px, Aspekta, bez styli), w 2 kolumnach (odstęp 240):
  **lewa** - „1. Nawigacja” `11204:4106` (Podwójna nawigacja, Navi Kronika, gov_top_bar, logo Kronika, menu),
  „2. Nagłówki sekcji” `11204:4125` (Section heading, Section subheading, luźne instancje „Zobacz wszystkie” i „arrows
  navi”), „4. Etykiety, statusy i drobne elementy” `11204:4156` (Category label, Badge / Status, „Frame” = checkbox,
  przykład tooltipa); **prawa** - „3. Stopka” `11204:4134` (Footer desktop), „5. Szablony stron - puste breakpointy”
  `11204:4166` (4 ramki „Baza”), „6. Do sprawdzenia - możliwie nieaktualne” `11204:4189` (tło #FFF8E6): „Navi” `228:15765`,
  „Navi FAQ” `2329:64`, 4 luźne ramki „Pagination section”, luźna instancja Navi Kronika `6791:39708`, ramka „Anna
  Sobczak” `7724:24876`, ikony „Creative Commons” / „Attribution”. Nowe komponenty dokładać do właściwej grupy jako
  „Pozycja - <nazwa>” (etykieta + komponent).

- 2026-12-08 - **Figma (ORYGINAŁ, prośba użytkownika z linkami do oryginału): wzornik „Alerty i powiadomienia”**
  `11227:14594` na stronie „formularz rejestracyjny” (x 3761, y 7139 - pod „Pole formularza - wzornik” `10366:1527`, ten sam
  styl ramki: biała, padding 80, odstęp 64, nagłówek H1, sekcje H3 + kreska, zestawy w fioletowej przerywanej ramce).
  Status w ramce: „Propozycja do akceptacji”. Zawartość: (1) zestaw **„Alert”** `11227:14668` - Typ = Neutralny / Informacja /
  Sukces / Ostrzeżenie / Błąd (720 px, w makietach Fill), właściwości Tytuł, Treść, Pokaż tytuł / akcję / zamknięcie, akcja =
  instancja „Link” `7110:79296` (wystawiona); (2) **„Baner systemowy”** `11228:14652` - Informacja / Ostrzeżenie / Błąd (1440,
  padding 14/60, dolna kreska w kolorze typu); (3) **„Toast”** `11228:14687` - Sukces / Informacja / Błąd (400, tło #1A1A1A,
  biały tekst i ikony, cień 0/8/24 16 %); (4) tabela „Typy alertu - kiedy używać” (kolory, ikona, kiedy / kiedy nie, przykład
  jako instancja); (5) „Zasady” (anatomia, wymiary, kolory, typografia i ikony, zachowanie, dostępność, treść, który komponent,
  mapowanie istniejących elementów).
  **Charakter:** płaskie, bez zaokrągleń i cienia (jak pola formularza), pasek 3 px po lewej + tło 6 % koloru typu, tekst zawsze
  #1A1A1A, kolor tylko w pasku i ikonie. Styl: tytuł Body 4 Bold, treść Body 4 Thin (wszystkie breakpointy). Padding 16/16/16/20,
  ikona → treść 12, tytuł → treść 4, treść → akcja 8. Ikony Lucide: info (Neutralny, Informacja), circle-check, triangle-alert,
  circle-alert. **Kolory:** Neutralny #1A1A1A / #F6F6F6, Informacja #173EA3 / #F1F3F9, Sukces #15682D (zmienna „OK”, podpięta) /
  #F1F6F2, Ostrzeżenie **#9A5200** (nowy - #E38519 z makiety ma kontrast 2,8:1) / #F9F5F0, Błąd #9A1C31 (zmienna „Kronika Red”,
  podpięta) / #F9F1F3. Pozostałe kolory wpisane wprost (brak zmiennych - do decyzji).
  Uwaga techniczna: domyślna wartość właściwości tekstowej jest wspólna dla całego zestawu - różne treści przykładowe tylko
  w instancjach.
  **Ramka zbiorcza alertów użytkownika** `11217:37982` (ta sama strona, x 2650): dodana kopia niebieskiego infoboksu wymagań hasła
  z „7. Moje konto” (`3971:41081`, biała, ramka #B0D0F9, ikona #2E7DD1) jako `11225:14589`. Przeszukane strony: Moje konto,
  Zarządzanie obiektami / użytkownikami, Kolekcje, Obiekty, Instytucje, Pomoc, Panel logowania, formularz rejestracyjny, Główna 2.0,
  KOMPONENTY, Buttons, O Portalu, ERROR PAGES - innych alertów nie ma (poza „Footer legal / notice block” w stopce i komunikatami
  pól formularza). We Framerze jest ramka informacyjna „Zarejestruj konto” na Kolekcjach (`wa_CqtzF1`) - kandydat na Alert Informacja.
  Nic do przeniesienia (praca w oryginale).

- 2026-12-09 - **Figma (ORYGINAŁ, link użytkownika do oryginału): pola tekstowe 48 → 42 px** (prośba użytkownika). Wzornik
  „Pole formularza - wzornik” leży teraz na stronie **„7. Moje konto”** jako ramka `11243:47824` (w kopii roboczej go nie ma).
  W zestawie „Pole formularza” `10365:1726` (16 wariantów: Tekst / Hasło × 8 stanów) ramka „Pole” (FIXED) 48 → **42**;
  komponenty 76 → 70 (Błąd 104 → 98). 60 instancji przejęło zmianę (rejestracja krok 1 × 4 breakpointy, logowanie
  formularzem × 4, przykłady we wzorniku); makiety Hug, więc niższe. Nadpisań wysokości „Pole” w instancjach nie było.
  Napis „46 px wysokości” na górze wzornika (`11243:47825`) bez zmian - do decyzji użytkownika.
  Nic do przeniesienia (praca w oryginale).

- 2026-12-09 - **Figma (kopia robocza): wzornik „Pole formularza” - sekcja „Przypadki użycia (na wzór GOV.UK)”** (prośba
  użytkownika: porównanie z GOV.UK Design System + nowe przypadki). Użytkownik wkleił wzornik do kopii na stronę „Page 9”
  (`12082:2`, ramka `12082:4`, zestaw `12082:12`; sekcja „Stany” ukryta). Nowa sekcja `12084:14` przed „Stany”, w stylu
  tabeli „Stany” (przypadek / opis / przykład): (1) **pytanie nad polem** - obecna etykieta Table Bold 14 vs propozycja A
  **H4 - Nagłówki** vs B **Body 2** (do decyzji); (2) **szerokość wg liczby znaków** - szerokość = n × 9,1 px (cyfra
  Button Thin) + 32 px: 20 → 214, 10 → 123, 5 → 78, 4 → 69, 3 → 60, 2 → 51; (3) **pytanie z podpowiedzią** - podpowiedź
  Body 4 Thin #656766 między pytaniem a polem (odstępy 4 / 8); (4) **pole z jednostką** i (5) **prefiks / sufiks** - szary
  blok #F6F6F6, ramka #E5E5E5, Button Thin, padding 0/12, 42 px, wspólna krawędź z polem (odstęp −1). Przykłady to
  instancje komponentu (bez placeholderów, jak GOV.UK). Wpis w `docs/przeniesienia.md`.
  Do decyzji: styl pytania (A/B), czy tekst pomocniczy w komponencie przenieść nad pole, czy prefiks/sufiks zrobić komponentem.
- 2026-12-09 - **Figma (kopia robocza): „Pole formularza” - ikona błędu w polu po prawej** (prośba użytkownika, wzór ze
  zrzutu: ikona w środku pola). Warianty Błąd (Tekst `12082:55`, Hasło `12082:145`): lucide/circle-alert przeniesiona
  z komunikatu do ramki „Pole”, 20 px (jak check w Poprawne), w Haśle przed okiem; komunikat pod polem sam tekst.
  Wpis w `docs/przeniesienia.md`.
- 2026-12-09 - **Decyzja użytkownika: pytanie nad polem (etykieta jako pełne pytanie) w stylu „Body 4 Thin”** (15 px / 400,
  #1A1A1A, gwiazdka Kronika Red). W kopii wiersz „Pytanie nad polem” `12084:64`: jeden przykład, propozycje A (H4) i B (Body 2)
  usunięte, opis zaktualizowany. Wiersz „Pytanie z podpowiedzią” `12084:192` ma jeszcze pytanie w H4 - do ujednolicenia, jeśli
  użytkownik potwierdzi.
- 2026-12-09 - Sekcja „Przypadki użycia” `12084:14` (kopia): **kolumna opisów usunięta** (prośba użytkownika) - zostały
  kolumny Przypadek i Przykład. Specyfikacja przypadków (wymiary, kolory, odstępy) jest tylko w notatkach wyżej.
- 2026-12-09 - **Figma (ORYGINAŁ, prośba użytkownika z linkiem do oryginału): „Pole formularza - przypadki użycia”**
  `11261:14657` na stronie „formularz rejestracyjny” (x 5841, y 8438; na prawo od wzornika alertów `11227:14594`, pod ramką
  „stara kronika” - na wysokości alertów nie było miejsca). Ramka w stylu wzorników (biała, padding 80, odstęp 64, status
  „Propozycja do akceptacji”, H1 + opis), w środku sekcja „Przypadki użycia” odbudowana 1:1 z kopii (API nie kopiuje między
  plikami) na instancjach zestawu oryginału `10365:1726`. Ikona błędu w polu (zmiana z kopii) w oryginale jeszcze nie zrobiona.
- 2026-12-09 - **Figma (ORYGINAŁ): wzornik „Pole formularza” `11243:47824` przeniesiony z „7. Moje konto” na stronę
  „formularz rejestracyjny”** (decyzja użytkownika: „całe przenieś”, obok wzornika alertów) - x 5841, y 8438 (na prawo od
  alertów `11227:14594`, pod „stara kronika”). Wzornik = kopia robocza: ikona błędu w polu (warianty Błąd zestawu `10365:1726`),
  sekcja „Przypadki użycia” `11261:14662` przed ukrytą „Stany” (osobna ramka `11261:14657` usunięta), opis Błędu w „Stany”.
  71 instancji zestawu nadal podpiętych (27 we wzorniku, 36 rejestracja, 8 logowanie).
- 2026-12-09 - **Kopia robocza: wzornik „Pole formularza” `12082:4` usunięty** (prośba użytkownika - przeniesiony do
  oryginału). Pusta strona „Page 9” (`12082:2`) też usunięta (prośba użytkownika). Instancji tego zestawu poza wzornikiem w kopii nie było.
- 2026-12-09 - **Figma (ORYGINAŁ): „Alert” `11227:14668` - warianty 720 → 760 px** (prośba użytkownika: przykładowa treść
  „Treść komunikatu: jedno lub dwa krótkie zdania…” w jednej linii; tekst 631 px, pole treści teraz 657). Warianty 132 → 109 px
  wysokości. 5 instancji w tabeli „Typy” (`11229:14640` itd.) ma nadpisaną szerokość 720 i własne treści - bez zmian.
- 2026-12-09 - **Figma (ORYGINAŁ): „Baner systemowy” `11228:14652` - 1440 → 1320 px (szerokość kolumny treści DL),
  padding boczny 60 → 16** (prośba użytkownika: „za szerokie, padding za duży - standardowy”; 16 jak w „Alercie”, góra/dół
  14 bez zmian). Instancji brak.
- 2026-12-09 - **Figma (ORYGINAŁ): 2 makiety „Kontekst komunikatów”** (prośba użytkownika: zobaczyć alerty w kontekście),
  strona „formularz rejestracyjny”, y 10700, pod wzornikiem pola formularza, z opisem nad każdą:
  (1) `11266:14732` (x 5841) - kopia rejestracji krok 1 DL `10925:72022`: **baner systemowy Informacja** pod nawigacją
  (pierwszy w „Section / Rejestracja”, Fill 1320), **Alert Błąd** na górze karty formularza („Popraw 2 pola w formularzu”, bez
  akcji i zamknięcia, Fill), pola wypełnione, „Powtórz email” i „Hasło” w stanie Błąd; (2) `11266:15339` (x 7401) - kopia
  logowania formularzem DL `11097:10699`: **Alert Sukces** nad polami („Konto zostało aktywowane”, z zamknięciem, odstęp 24)
  + **Toast Informacja** „Wylogowano z konta.” (absolutnie, prawy dolny róg pierwszego ekranu: 60 od prawej, 24 od dołu 900 px).
  Oryginalne makiety bez zmian. Uwaga: w rejestracji alert ma nad sobą odstęp karty 56 (reguła mówi 24) - do decyzji.
- 2026-12-09 - **Figma (ORYGINAŁ): ikona zamykania lucide/x 20 → 16 px** we wszystkich wariantach „Alert” (5), „Baner
  systemowy” (3) i „Toast” (3) - prośba użytkownika („za duża, zmień wszędzie”). Ramka „Zamknij” zostaje 20 × 22 (ikona
  wyśrodkowana), obrys 2. Instancje przejęły zmianę; tekst „Anatomia” w „Zasadach” zaktualizowany.
- 2026-12-09 - **Figma (ORYGINAŁ): infoboks hasła w rejestracji → instancja „Alert” Neutralny** (prośba użytkownika; zgodnie
  z „Zasadami” wzornika alertów). Ramki „Podpowiedź / Hasło” zastąpione instancjami „Alert / Hasło” (bez tytułu, akcji
  i zamknięcia, ta sama treść, Fill): DL `11269:15982`, DS `11269:15995`, Tablet `11269:16008`, Mobile `11269:16021`
  i makieta kontekstu `11269:16034`. Stara ramka w zbiorczej „Frame 427320026” (`11216:23177`) zostawiona jako „przed”.
  Kopia robocza nadal ma stary infoboks (komponentu Alert w kopii nie ma) - przy przenoszeniu rejestracji z kopii podmienić.
- 2026-12-09 - **Figma (ORYGINAŁ): przycięte ogonki w linkach komunikatów** (zgłoszenie użytkownika: „Więcej informacji”).
  „Clip content” wyłączone w ramkach „Akcja” wszystkich wariantów „Alert” (5) i „Baner systemowy” (3) oraz w „Nagłówek” wzornika
  pola formularza `11243:47826`. Audyt strony „formularz rejestracyjny” (1476 tekstów): innych przypadków z ciasną interlinią brak;
  graniczne (ok. 0,5 px, interlinia 120 %) w „Heading row” komponentów „Section heading” / „Section subheading” - nie ruszane.
  Duże ramki „Content wrapper” w „Moje konto” (Tablet `11113:90613`, DS `11113:91056`) - link „Zasady RODO” (14/16) przy dolnej
  krawędzi, możliwe przycięcie ok. 0,7 px; nie zmieniane (wyłączenie przycinania całej ramki mogłoby odsłonić inne elementy).
- 2026-12-09 - **Figma (ORYGINAŁ): „3a. Toast - propozycje alternatywnego wyglądu (do wyboru)”** `11274:16017` we wzorniku
  alertów `11227:14594`, pod sekcją „Toast” (prośba użytkownika). Zwykłe ramki (nie komponenty), po 3 typy (Sukces, Informacja,
  Błąd) z treściami pasującymi do typu: **A** jasny z paskiem jak Alert (biel, cień, pasek 3 px + ikona w kolorze typu, akcja
  link #173EA3); **B** ciemny w jednej linii (#1A1A1A, ikony w jaśniejszych odcieniach #6CCB8A / #9DB2F2 / #FF8FA0, akcja
  w linii + separator); **C** pełne tło w kolorze typu, biały tekst. Komponent „Toast” `11228:14687` bez zmian - po wyborze
  przebudować go wg wybranej propozycji.
- 2026-12-09 - Użytkownikowi podoba się **oryginalny czarny toast**, ale jest za bardzo podobny do czarnego przycisku CTA.
  Dodana sekcja **„3b. Toast ciemny - jak odróżnić go od przycisku”** `11287:18578` (pod 3a). Każda wersja stoi obok przycisku
  „Zaloguj się” (`10090:440`), po 3 typy. Wersje: **0** obecny; **D1** pasek 4 px z lewej + ikona w jaśniejszym odcieniu koloru typu
  (#6CCB8A / #9DB2F2 / #FF8FA0) - rekomendacja; **D2** etykieta Uppercase S z nazwą typu nad treścią; **D3** pasek czasu 3 px na dole;
  **D4** grafit #2E2E2E + rogi 6 px (mniej spójne, bo w systemie wszystko ma ostre rogi). Czeka na wybór. Przy okazji wyłączone
  przycinanie ramek „Treść” w komponencie „Toast” (`11228:14661` / `14671` / `14681`), zgodnie z zasadą o ogonkach.
- 2026-12-09 - **Decyzja: Toast zostaje w obecnym wyglądzie** (czarne tło #1A1A1A, biała ikona i tekst, cień) - decyzja
  użytkownika. Sekcje propozycji 3a `11274:16017` i 3b `11287:18578` usunięte ze wzornika alertów. Komponent `11228:14687`
  bez zmian (poza wyłączonym przycinaniem ramek „Treść”).
- 2026-12-09 - **Audyt kontrastu WCAG 2.2 AA: Alert, Baner, Toast** - wszystko spełnia wymagania. Tekst #1A1A1A na tłach
  alertów 15,7-16,1:1, link #173EA3 8,4-8,6:1 (wymóg 4,5:1). Ikony i paski typu (wymóg 3:1): Informacja 8,4, Sukces 6,3,
  Ostrzeżenie #9A5200 5,4 (najniższy), Błąd 7,3. Toast: biel na #1A1A1A 17,4:1. Uwagi bez niezgodności: przycisk „X” 20×22
  (przy wdrożeniu obszar kliknięcia ≥ 24×24); link akcji bez podkreślenia (OK, bo stoi osobno, nie w zdaniu);
  akcja w toaście („Cofnij”) różni się od treści tylko grubością; toast błędu nie powinien znikać sam (WCAG 2.2.1).
- 2026-12-09 - **Obszar kliknięcia „X” 24×24** (WCAG 2.5.8) we wszystkich wariantach Alert, Baner i Toast: ramka „Zamknij”
  24×24 (było 20×22), ikona lucide/x 16 px wyśrodkowana. Baner: dolny padding 14 → 13, żeby wysokość została 52 px
  (tekst bez przesunięcia). Wysokości Alertu (109) i Toastu (86) bez zmian.

- 2026-12-09 - **Figma (ORYGINAŁ, link użytkownika do oryginału): przyciski na stronie „1. formularz rejestracyjny”
  zgodne ze stroną „Buttons”** (prośba użytkownika: „padding boczny za duży”; instancje z Hug mają same dostawać
  poprawne wymiary). (1) Zestaw **„Przycisk CTA 46 px”** `10090:448` (4 warianty): szerokość i wysokość **Hug**, padding
  **15,5 / 32** (wysokość 46 z treści, jak „Anuluj / Zapisz” w „Specyfikacji przycisków” - 46 px, padding 32), ramka
  Secondary poza layoutem (`strokesIncludedInLayout` wył., było 48 px przy Hug). Opis w tabeli „Nowe przyciski” i opis
  zestawu zaktualizowane. Wcześniej warianty miały stałe 280 px, a instancje ręczne 200 / 240 / 340 / 407 px lub Fill.
  (2) **41 instancji** na stronie: na makietach DL / DS / Tablet (rejestracja kroki 1-3, logowanie, logowanie formularzem,
  2 makiety „Kontekst komunikatów”, luźna instancja `11257:60126`) szerokość **Hug**; na **Mobile zostaje Fill** (decyzja
  z 2026-12-07: przyciski na pełną szerokość / po połowie) - 4 instancje Mobile z logowania straciły Fill przy zmianie
  komponentu, przywrócone. (3) Nowy zestaw **„Przycisk z ikoną 44 px”** `11287:18952` (Stan = Domyślny `11287:18927` /
  Hover `11287:18931`; wzór: „Zmień hasło” w „Specyfikacji przycisków” → Wysokość 44 px): Secondary, białe tło, ramka 1 px
  #1A1A1A 80 %, hover tło #1A1A1A 6 %, styl Button, ikona lucide/arrow-up-right 20 px (z biblioteki, jak ikony na
  „- ICONS LUCIDE”), padding 12 / 12 / 12 / 16, odstęp 4, Hug; właściwość tekstowa „Etykieta”. Leży w tabeli „Nowe
  przyciski” w nowej sekcji **„Strona: Moje konto”** (`11287:18935`, wiersz `11287:18938`). (4) Makiety **„Moje konto”**
  na tej stronie (DL `11113:91260`, DS `11113:90710`, Tablet `11113:90598`, Mobile `11113:91152`): 20 zwykłych ramek →
  instancje: „ANULUJ” / „ZAPISZ” (40 px, wersaliki) → CTA 46 px Secondary „Anuluj” / Primary „Zapisz”; „Zmień hasło”,
  „Usuń konto”, „Zmień adres e-mail” (41 px) → „Przycisk z ikoną 44 px”.
  **Nie zmieniane:** luźna ramka „Primary” „Usuń konto” `11257:60123` obok luźnej instancji CTA (wygląda na roboczy wzór
  użytkownika); linki w treści zdań („Zaloguj się”, „Regulaminem”, „zasady RODO”) i samodzielne linki „Zapomniałeś hasła?”,
  „Regulamin” / „Zasady RODO” (Moje konto) - zwykłe teksty, nie instancje „Link”; propozycje toastów (zwykłe ramki
  z założenia); przyciski wewnątrz komponentów (nawigacja, stopka). Framer bez zmian (komponent `bT8q02SAV` ma stałe
  200 px). Nic do przeniesienia (praca w oryginale).

- 2026-12-09 - **Linki w stopce (kolumna „Informacje”: Mapa strony, Regulamin, Polityka prywatności, Deklaracja
  dostępności) - decyzja użytkownika:** to linki nawigacyjne (`<a>`), nie przyciski tertiary, ale stany działają jak
  w Tertiary. **Domyślny:** Body 3, #1A1A1A, bez podkreślenia (jak teraz). **Hover:** podkreślenie, kolor bez zmian.
  **Focus:** Domyślny + pierścień 2 px #173EA3, obrys outside, -2/-2, +4. Bez niebieskiego i bez stałego podkreślenia
  (w kolumnie z nagłówkiem widać, że to linki; „zobacz na mapie” zostaje jedynym niebieskim linkiem w stopce).
  Kopia robocza, strona „Buttons”: ramka **„Propozycja - Link w stopce”** `12097:1403` (pod „Propozycja - Wyczyść
  filtry”) z zestawem **„Link w stopce”** `12097:1412` (Domyślny `12097:1406` / Hover `12097:1408` / Focus `12097:1410`),
  właściwość tekstowa „Tekst”, podpisy stanów i przykład kolumny z 4 instancjami. Pozycja w `docs/przeniesienia.md`.
  **Uwaga techniczna (Figma):** właściwość tekstowa podpięta pod kilka wariantów przenosi też podkreślenie na wszystkie
  podpięte warianty - dlatego „Tekst” jest podpięty tylko pod Domyślny i Focus, Hover bez podpięcia (tak samo jest
  w zestawie „Link” `10830:1415` w oryginale). Stopka (`3380:47610`, „- KOMPONENTY - nowe (robocze)”) jest tylko
  w oryginale - teksty linków podpiąć pod zestaw po przeniesieniu.
  Ten sam dzień (decyzja użytkownika): **numer infolinii „+48 222 500 110” też jest „Linkiem w stopce”** (link `tel:`).
  Linkiem jest sam numer, „Infolinia:” zostaje zwykłym tekstem (Body 3, #1A1A1A), odstęp 4. W kopii przykład dostał
  kolumnę „Kontakt” (`12099:1408`, instancja numeru `12099:1412`) obok „Informacji” (ramka „Przykład - stopka” `12099:1407`).
  W oryginale tekst „Infolinia: +48 222 500 110” (`6545:44599`) to jeden tekst - po przeniesieniu rozdzielić na tekst
  + instancję.
  Ten sam dzień: **zestaw przeniesiony do ORYGINAŁU** (prośba użytkownika): strona „Buttons”, „Specyfikacja przycisków”
  → sekcja „Linki” (`8578:129398`), trzecia grupa **„W stopce - komponent „Link w stopce””** `11337:1407` (opis grupy:
  font Body 3, kolor #1A1A1A, hover: podkreślenie) z zestawem **„Link w stopce”** `11337:1430` (Domyślny `11337:1424`,
  Hover `11337:1426`, Focus `11337:1428`; właściwość „Tekst” tylko w Domyślny i Focus). Opis sekcji „Przekierowanie
  na zewnętrzne strony” bez zmian (sekcja obejmuje teraz też linki wewnętrzne - do decyzji).

- 2026-12-09 - **Figma (ORYGINAŁ, link użytkownika do oryginału): rejestracja, strona „1. formularz rejestracyjny”**
  (`10327:55568`), uwagi użytkownika:
  - **Krok 1 (4 breakpointy):** usunięte pole **„Nazwa użytkownika”** (wiersze `10925:72068`, `72488`, `72578`, `72668`)
    i cała grupa **„Dane kontaktowe”** (adres e-mail nieedytowalny + numer telefonu; `10925:72080`, `72500`, `72590`,
    `72680`). Zostały: Imię, Nazwisko, Email + Powtórz, Hasło + Powtórz, alert o haśle, zgody, przyciski.
  - **Krok 2 „Aktywacja konta” (4 breakpointy):** tekst → „Na Twój adres e-mail … został wysłany link do aktywacji
    konta. Wiadomość może dotrzeć w ciągu 15 minut. Jeśli jej nie widzisz, sprawdź folder Spam.” Nowa makieta stanu
    **„Desktop Large - Krok 2 Aktywacja konta - po ponownym wysłaniu”** `11357:14051` (na prawo od Mobile kroku 2):
    przycisk „Wyślij ponownie link weryfikacyjny” nieaktywny + pod nim komunikat Body 4 Thin #656766 „Wysłaliśmy nowy
    link. Kolejny możesz wysłać za 45 s.” (ramka „Przyciski” pionowa, odstęp 12); nad makietą notatka dla programistów
    `11357:14645`: blokada **60 s** (zakres 30-60 s od użytkownika - wybrane 60), licznik z `aria-live="polite"`.
  - **Zestaw „Przycisk CTA 46 px”** `10090:448` (Buttons): nowe warianty **Stan=Nieaktywny** dla Primary `11357:14006`
    i Secondary `11357:14008` (kopie Domyślnych, krycie 50 %, bez interakcji; właściwość „Etykieta” podpięta). Opis
    zestawu uzupełniony.
  - **Krok 3 „Gotowe” (4 breakpointy):** przycisk „Przejdź do portalu KRONIK@” → **„Zaloguj się w portalu KRONIK@”**
    (instancje `10925:72205`, `11037:11473`, `11037:12628`, `11037:13770`). Luźna instancja `11257:60126` bez zmian.

- 2026-12-10 - **Figma (ORYGINAŁ): typ alertu „Neutralny” usunięty** (decyzja użytkownika: czarne alerty Neutralny usunąć,
  te na makietach zrobić jak Informacja; powód - tło #F6F6F6 to też kolor hover / pola „Tylko do odczytu” / szarych sekcji).
  Zestaw „Alert” `11227:14668` ma teraz 4 typy: **Informacja** (także podpowiedzi) / Sukces / Ostrzeżenie / Błąd; wariant
  `11227:14603` i wiersz „Wiersz / Neutralny” w tabeli typów usunięte, opis wiersza Informacja: „Informacja lub podpowiedź
  ważna w kontekście strony, czasem z zachętą do działania”, opis zestawu zaktualizowany. **9 instancji „Alert / Hasło”
  przełączonych na Typ=Informacja** (treść, ukryty tytuł / akcja / zamknięcie i Fill zachowane, wysokości bez zmian):
  „1. formularz rejestracyjny” DL `11269:15982`, DS `11269:15995`, T `11269:16008`, M `11269:16021`; „1. formularz
  rejestracyjny 2” `11316:96270`, `11316:96668`, `11316:96752`, `11316:96836`; makieta kontekstu na „alerty, pole
  formularza” `11269:16034`. Uwaga: wzornik alertów leży teraz na stronie **„alerty, pole formularza”** `11257:68971`
  (przeniósł użytkownik). Nie ruszane: niebieskie „Password requirements” na „7. Moje konto” (zwykłe ramki, nie instancje).

- 2026-12-10 - **Typ „Informacja” → „Informacja neutralna”** (decyzja użytkownika) w zestawach „Alert” `11227:14668`, „Baner
  systemowy” `11228:14652` i „Toast” `11228:14687` (warianty `11227:14616`, `11228:14613`, `11228:14667` - zmiana nazwy, wygląd
  bez zmian, 12 instancji podpiętych dalej). Zaktualizowane: nazwa w tabeli typów, opisy zestawów, opisy 2 makiet kontekstu.

- 2026-12-10 - **Figma (ORYGINAŁ): „7. Moje konto” - niebieskie infoboksy hasła → instancje „Alert” Informacja neutralna**
  (prośba użytkownika). 4 ramki „Password requirements” (biała, ramka #B0D0F9, ikona #2E7DD1) w makietach „Zmiana hasła” 1440 /
  1024 / 810 / 390 zastąpione instancjami „Alert / Hasło” (bez tytułu, akcji i zamknięcia, ta sama treść, szerokość stała jak
  wcześniej 620 / 620 / 620 / 358): `11454:14896`, `11454:14912`, `11454:14925`, `11454:14938`. Wysokość 72 → 101 (Mobile
  116 → 147). Pomarańczowy „Password requirements” (`6557:85296`, ostrzeżenie o wylogowaniu, tylko 1440) bez zmian - kandydat
  na „Alert” Ostrzeżenie.

- **2026-12-10 - komunikaty bez przycinania tekstu** (prośba użytkownika: „nie dawać clip content we frameach w tych komunikatach”, przycięte „j” w „Zarejestruj konto”). Wyłączone `clipsContent` w ramkach „Treść” wariantów Alert (4: `11227:14620`, `:14633`, `:14646`, `:14659`) i Baner systemowy (3: `11228:14617`, `:14630`, `:14643`); Toast i Link już bez przycinania, 21 instancji bez nadpisań. Zasada: w alertach/banerach/toastach żadna ramka z tekstem nie przycina treści.

- 2026-12-10 - **Figma (ORYGINAŁ, link użytkownika do oryginału): „Specyfikacja przycisków” `8578:129842` na stronie „Buttons”
  przebudowana na układ poziomy w grupach** (prośba użytkownika: specyfikacja ma opisywać typy, kategorie i budowę
  przycisków, nie być wykazem wszystkich przycisków; układ mniej pionowy). Komponentów i instancji **nie zmieniano**
  (zasada użytkownika z tej sesji: „nie zmieniaj nic w samych komponentach przycisków”) - tylko ramki-kontenery.
  - Ramka 1343 → **2568 px** szerokości (prawa krawędź bez zmian, x 5678), wysokość 3945 → ok. 3100. Biały panel
    „Przyciski – specyfikacja” `8475:125989`: padding 40, odstęp grup 80; separatory i stary nagłówek „Rodzaje
    buttonów” `8489:185` usunięte.
  - Grupy (nagłówek = kopia dawnego „Rodzaje”: 24/500, kreska 2 px pod spodem; pod nim wiersz kart, odstęp 80):
    **Podstawy** `11461:1407` (kolumna „Kolory i ikony” `11461:1411` + Fonty), **Budowa przycisku** `11461:1412`
    (Wysokość 46 px, Wysokość 44 px, Anatomia, Same ikony), **Rodzaje przycisków** `11461:1416` (Primary, Secondary,
    Tertiary), wiersz `11461:1420` z grupami **Linki i nawigacja** `11461:1421` (Linki, Breadcrumbs) i **Stany**
    `11461:1425` (Disabled).
  - Każda sekcja jest teraz kartą pionową (opis maks. 480 px nad przykładami, odstęp 24, bez przycinania) o stałej
    szerokości: 46 px 540, 44 px 620, Anatomia 580, Same ikony 380, Primary 620, Secondary 580, Tertiary 900, Linki 560,
    Breadcrumbs 800, Disabled 420, Fonty 910. Nazwy warstw poprawione (było kilka „Sekcja – Przyciski secondary”):
    „Sekcja – Primary / Secondary / Tertiary / Linki / Same ikony / Disabled”.
  - **„Kolory podstawowe”** `8434:125525` (1370 px) i **„Ikony”** `8434:125565` (760 px) **przeniesione z „Przyciski –
    przegląd”** do grupy Podstawy (bez białego tła, ramki i paddingu, jak inne karty).
  - Nic do przeniesienia (zmiana w oryginale). Punktu w historii wersji nie dało się zapisać z API - cofnięcie przez
    historię wersji Figmy (stan sprzed 2026-12-10 popołudnia).

- **2026-12-10 - wypis „przyciski fonty” (`10519:20187`, strona Buttons) uzupełniony o Uppercase L** (nowy wiersz `11474:1407`: 450 / 14 / LH 1 / LS 2%, wersaliki, wszystkie breakpointy; menu główne, podmenu, „EN”). Przy okazji wiersz Breadcrumbs przesunięty o 8 px (nachodził na Pagination Thin). Inne kroje w przyciskach bez stylu tekstu (do decyzji): 550/15 LS 2% i 350/15 LS 1% w Drawer Mobile, 500/15 LH 20 („Szczegóły”, „Edytuj”), 600/18 „A+”, Inter Semi Bold ~10 px w liczniku „Adnotacje”.

- **2026-12-10 - licznik „Adnotacje” (Badge / Notification) z Inter Semi Bold na Aspekta 600 / 10 px / LH 100%**, wyśrodkowany w kółku 16 px. Poprawione 11 aktywnych wystąpień: Buttons `8351:120901`, linki i tertiary `9258:26323`, 9. Zarządzanie obiektami (9×). Ramki „nieaktualne” i pinezki mapy (Inter Bold 13) bez zmian.

- **2026-12-10 - numery na pinezkach mapy z Inter Bold 13 na Aspekta 700 13** (20 tekstów w ramkach „badge” 30×30): strona „1. Main - Pinezki” (`1536:2298`, ramki „nowe” `2472:9117` i `8053:14294`) oraz „16.07 - Mockups - All” (`6761:3231`). Rozmiar, kolory i wyśrodkowanie bez zmian.

- **2026-12-10 - wypis „przyciski fonty” (`10519:20187`, Buttons) ostylowany jak „Tabela fontów” (`10479:95423`, Typography)**: wiersze to kopie wierszy wzoru (Nagłówek kolumn, Legenda, Grupa - Przyciski, Button…Breadcrumbs, Uppercase L ze zmienionym „Zastosowaniem”), ramka 2060 px z obrysem #D9D9DE 2 px. Stare wiersze w ukrytej ramce „Poprzednia wersja (ukryta)” `11483:2001`. Zmiana danych stylu = popraw w obu tabelach.

- **2026-12-11 - kopia robocza: strona „alerty, pole formularza” (`12098:1408`) zsynchronizowana z oryginałem**
  (`11257:68971`) na prośbę użytkownika („przekopiuj tę stronę do Kronika (copy)”). Wtyczka Figmy (use_figma) **nie umie
  kopiować węzłów między plikami** - sposób: porównanie stron odciskami (hash właściwości węzłów) w obu plikach i
  odtworzenie tylko różnic w kopii. Zmiany w kopii: w zestawach „Baner systemowy” i „Alert” wyłączone przycinanie ramek
  „Treść” (jak w oryginale); w „Toast” usunięte teksty „Akcja” z 3 wariantów (właściwość „Akcja” w zestawie została, jak
  w oryginale); tytuł sekcji „Główne komponenty (do celu tworzenia makiet)”; nowa szara ramka „Frame 427320027” `12117:1826`
  między sekcjami Toast i Alert; usunięty „Opis makiety” rejestracji (w oryginale go nie ma); dodane „Question block”
  `12117:1827`, „checkbox” `12117:1834`, „Nagłówek” `12117:1837` („Przykład zastosowania (komunikaty zmyślone)”) i grupa
  „Group 427320029” `12117:1842` („Robocze” + ciemny pasek); wszystkie ramki na współrzędnych z oryginału. Wynik:
  1930 warstw jak w oryginale, wszystkie ramki zgodne poza 2 szarymi paskami (kolor różni się o ułamek - API zaokrągla
  do pełnego RGB, różnica niewidoczna). Nic do przeniesienia (to kopia stanu oryginału).

- **2026-12-11 - pola formularza: ikona błędu (wykrzyknik) zawsze przy prawej krawędzi, za istniejącą ikoną** (np. za
  okiem w polu hasła; decyzja użytkownika po przejrzeniu MUI i shadcn - żaden system nie ma gotowego wzoru, Material na
  Androidzie chowa oko w czasie błędu). Kopia: wariant „Typ=Hasło, Stan=Błąd” (ramka „Pole” `12100:3823`) - wpis
  w `docs/przeniesienia.md`. To samo dla ikony stanu „Poprawne” (zielony check za okiem, ramka `12100:3837`) - zasada: ikona stanu zawsze przy
  prawej krawędzi.

- **2026-12-11 - gwiazdka „wymagane” w przykładach „Pole formularza” tylko przy stanie Błąd** (decyzja użytkownika,
  wariant A: dotyczy strony z przykładami, nie makiet - w makietach wymagane pola mają gwiazdkę jak dotąd). Skutek
  w komponencie: „Wymagane” domyślnie false; w wariantach Błąd gwiazdka zawsze widoczna (odpięta od właściwości - pola
  opcjonalnego w stanie Błąd nie da się pokazać bez gwiazdki; przy potrzebie wrócić do tematu). Szczegóły
  w `docs/przeniesienia.md`.

- **2026-12-11 - przegląd ORYGINAŁU: gdzie są / mogą być pola tekstowe** (odczyt, komponent „Pole formularza” `10365:1726`):
  - **Używają komponentu:** „1. formularz rejestracyjny” (32 instancje: rejestracja i logowanie, 4 breakpointy),
    „1. formularz rejestracyjny 2” (44), „alerty, pole formularza” (38: przykłady + 2 makiety kontekstu).
  - **Pola rysowane ręcznie (ramki „Input”) - kandydaci do podmiany na komponent:** „7. Moje konto” - 88 ramek:
    „Zmiana hasła” (pola hasła), „Zmiana e-mail”, „Moje konto” (imię, nazwisko, nazwa użytkownika, e-mail), 4 breakpointy,
    plus 49 w ramce „robocze”.
  - **Wyszukiwarki (inny typ pola):** „4. Zasoby/Obiekty” (komponent „Pasek wyszukiwarki” ×13 + „Podpowiedź wyszukiwania”),
    „6. Instytucje” („Search bar” ×5), „5. Zasoby/Kolekcje” („Tytuł i wyszukiwarka” ×3), „9. Zarządzanie obiektami”
    („Input wrapper” ×8: „Wpisz szukane słowo lub frazę” + lista „Wszystko”), „NAWIGACJA I” (Search bar, Tablet ×4).
  - **Bez pól:** Główna 2.0, O Portalu, Aktualności, Kontakt, Pomoc, Zarządzanie użytkownikami, NAWIGACJA II, ERROR PAGES,
    KOMPONENTY robocze. Nie przeglądane: strony archiwalne/robocze (16.07 Mockups, Main Landing, Pinezki, testy 2,
    Lista Instytucji, buttony akcji, linki i tertiary, E-MAIL TEMPLATES, NOTATKI).

- **2026-12-11 - „Pole formularza” (kopia robocza): „Przypadki użycia” jako siatka kart w 3 rzędach** (3 kolumny po 568 px,
  „Szerokość pola” na 2 kolumny, bez nagłówka kolumn), a **„Komponent główny” niższy** (zestaw 588 → 532: mniejsze odstępy
  między rzędami wariantów). Więcej niż 4 warianty po 384 px w rzędzie się nie zmieści - dalsze obniżenie wymagałoby węższych
  wariantów (zmiana komponentu, wpływa na instancje). Szczegóły i ID w `docs/przeniesienia.md`.

- **2026-12-11 - ORYGINAŁ: wzornik „Pole formularza” `11243:47824` zsynchronizowany z kopią** (prośba użytkownika, zakres
  „wszystko, też komponent”). Przeniesione: gwiazdka tylko przy Błędzie (zestaw `10365:1726`: „Wymagane” domyślnie false,
  tekst „Wymagane” w wariantach Błąd `10365:1566` / `10365:1673` odpięty i zawsze widoczny; przed zmianą zapisane wartości
  wszystkich 70 instancji i przywrócone - 43 instancje w makietach bez zmian, 31 gwiazdek jak było), ikony za okiem
  (Hasło Błąd / Poprawne), zestaw bez auto layoutu 1800 × 532 z 5 ukrytymi wariantami Hasło, ramka „Etykiety stanów”
  `11606:2073`, tytuł „Komponent główny”, podtytuł przypadków, „Siatka przypadków” `11606:2086` + 2 nowe przypadki
  (`11606:2088`, `11606:2126`). Weryfikacja: odciski wszystkich warstw wzornika zgodne z kopią. Strona „1. formularz
  rejestracyjny 2” nie ma już instancji tego zestawu (wg przeglądu z rana miała 44).

- **2026-12-11 - ORYGINAŁ (link użytkownika): tła „Alert” i „Baner systemowy” = ciemny kolor typu z kryciem 6 %** (prośba
  użytkownika). Dotąd tła były „spłaszczone” na białym (#F1F3F9, #F1F6F2, #F9F5F0, #F9F1F3 - to dokładnie 6 % ciemnego
  koloru na bieli, więc na białym wygląd bez zmian); teraz #173EA3 / #15682D / #9A5200 / #9A1C31 przy 6 %, Sukces i Błąd
  przypięte do tych samych zmiennych co pasek. 7 wariantów (Alert `11227:14668` ×4, Baner `11228:14652` ×3); Toast
  (#1A1A1A) bez zmian. 4 instancje z nadpisanym tłem (tabela „Typy” i makiety kontekstu) dostały to samo tło. Legenda
  w tabeli „Typy alertów”: „Tło #… , krycie 6 %” + próbki kolorów. Uwaga na przyszłość: `setBoundVariableForPaint`
  zeruje krycie farby do 100 % - ustawić krycie po przypięciu zmiennej. Nic do przeniesienia (praca w oryginale).

- **2026-12-14 - ORYGINAŁ (prośba użytkownika): zalążki brakujących typów pól pod wzornikiem „Pole formularza”.**
  Przegląd wzornika `11243:47824`: są typy Tekst i Hasło i wszystkie stany (Domyślny, Hover, Focus, Wypełnione, Błąd,
  Tylko do odczytu, Nieaktywne + Poprawne); brak select, textarea, checkbox, radio. Pod wzornikiem (120 px niżej, ta sama
  szerokość 1960) nowa ramka **„Zalążki pól - select, checkbox, radio (kopie)”** `11654:2` z **instancjami** istniejących
  komponentów (wzorce bez zmian): „Sortowanie” `9078:20251` (Domyślny / Hover / Focus) i „Select - 1 Domyślny”
  `9767:41209` z „Buttons”; „Select” `1:1931`, „Checkboxes” `1:1619`, „Radio_group” `1:1646` (default / open) z „- COMPONENTS
  LUCIDE”. Textarea nie ma w pliku żadnego zalążka. Nic do przeniesienia (praca w oryginale).

- **2026-12-14 - ORYGINAŁ (decyzja użytkownika): zasada podkreśleń linków i przycisków tekstowych.** **Link** (przenosi
  na inną stronę, w Kronice lub zewnętrzną; w kodzie `<a>`) ma podkreślenie **zawsze**, we wszystkich stanach; hover = zmiana
  koloru (#173EA3 → #193680, w stopce #1A1A1A → **#656766** - odcień dobrany przez Claude). **Przycisk** (akcja na tej stronie,
  np. „Wyczyść filtry”; `<button>`) **nigdy** nie ma podkreślenia; hover = zmiana koloru. Zastępuje decyzję z 2026-12-09
  (stopka bez stałego podkreślenia) i stan „Link” z 2026-12-04 (podkreślenie tylko na hover). Strona „Buttons”:
  „Przycisk Wyczyść filtry” `10559:20342` - Hover bez podkreślenia; „Tabela…” `10182:15268` - Hover tekst #193680, Focus
  podkreślony; „Link w stopce” `11337:1430` - wszystkie stany podkreślone, Hover #656766; „Link” `10830:1415` - Domyślny
  i Focus podkreślone. Właściwości tekstowe („Tekst” / „Label”) podpięte teraz pod wszystkie warianty (podkreślenie wszędzie
  takie samo). Opisy grup zaktualizowane; krótka notatka „Zasada podkreśleń” w opisach sekcji „Tertiary” (`11681:1434`) i „Linki
  zewnętrzne” (`11681:1435`): „Linki są zawsze podkreślone, przyciski nigdy. Link zewnętrzny ma ikonę po prawej.”
  **Opisy w Figmie (stała zasada użytkownika, 2026-12-14): nie dodawaj opisów / podpisów objaśniających bez prośby; jeśli już, to krótkie, zwięzłe i ludzkie** - bez kodów hex, nawiasów i dat. Usunięty na tej podstawie podpis pod komponentem „Breadcrumbs” (`11651:25699`, „Góra: Tło=Jasne…”). **88 instancji „Link”** miało nadpisane „bez podkreślenia” - ustawione na podkreślenie
  („Strona instytucji” na „6. Instytucje”, „NAWIGACJA I”, „16.07 - Mockups”; linki akcji w alertach); pominięte „Przejdź do
  pierwszego błędu” (przewija do pola na tej samej stronie = akcja). „Wyszukiwanie zaawansowane” `10824:1449` (Hero) to link wewnętrzny
  (decyzja użytkownika): wszystkie stany podkreślone, Hover tekst i ikona #CCCCCC (odcień dobrany przez Claude); opis grupy
  „kolor #FFFFFF, hover #CCCCCC”. Zestaw nie ma instancji (Home ma własne ramki - do przepięcia). Nie ruszane: stopka `3380:47610` (teksty, nie
  instancje). Nic do przeniesienia (praca w oryginale).

- **2026-12-14 - ORYGINAŁ (stała zasada użytkownika): link zewnętrzny = ikona lucide/external-link po prawej stronie
  tekstu** (wzór: „Zobacz na mapie” `10830:1405`), w kolorze tekstu, 16 px, obrys 1,25, odstęp 6. Linki wewnętrzne bez
  ikony. Ujęte w notatkach „Zasada podkreśleń”. Komponent **„Link”** `10830:1415`: nowa
  właściwość logiczna **„Ikona zewnętrzna”** (domyślnie wył.; ikona `11680:1442` / `1444` / `1446` w wariantach, pierścień
  focus rozciąga się z ramką); grupa na „Buttons” przemianowana na „Komponent „Link””. Włączona w **79 instancjach
  „Strona instytucji”** (6. Instytucje, NAWIGACJA I, 16.07 - Mockups); linki w alertach (wewnętrzne) bez ikony.

- **2026-12-14 - ORYGINAŁ (prośba użytkownika): nowa sekcja „Linki wewnętrzne”** `11683:1434` na „Buttons” (w ramce „Karty”
  `11461:1424`, na lewo od „Linki zewnętrzne”; kopia jej budowy, sam tytuł bez opisu). Przeniesione do niej z „Tertiary”
  grupy „W tabelach / na listach” `10824:1484` i „W stopce - komponent „Link w stopce”” `11337:1407`. W „Tertiary” zostały
  „Wyszukiwanie zaawansowane” i „Wyczyść filtry” (ramka `11651:25693`). Opisy grup skrócone do „kolor …, hover …”.

- **2026-12-14 - ORYGINAŁ (prośba użytkownika): wiersz „Linki, nawigacja i stany”** `11461:1420` na „Buttons” uporządkowany
  w auto layoutach: 3 kolumny (Linki wewnętrzne `11683:1434`, Linki zewnętrzne `8578:129398`, Breadcrumbs `10925:31045`) po
  **560 px**, odstęp 80; grupa „Linki i nawigacja” Hug (1840), odstęp 120 do „Stany” (Fill, 398). Wszystkie „Opis” na pełną
  szerokość kolumny, odstęp 16, bez przycinania; w „Linki zewnętrzne” teksty ułożone pionowo jak w „Linki wewnętrzne”
  (pusta ramka `11651:25696` usunięta). Wcześniej Breadcrumbs (800 px) wychodził poza grupę na kolumnę „Stany”.

- **2026-12-14 - ORYGINAŁ (prośba użytkownika): tabele „Przyciski – przegląd” i „Nowe przyciski” sprawdzone pod zasadę
  linków.** Poprawione w „Przyciski – przegląd”: „Wyszukiwanie zaawansowane” (komponent `8889:15613`, 2 instancje na Home)
  podkreślony; „Czytaj więcej” (`8911:29361`, 5 instancji) i „Zobacz wszystkie” (`8867:14967`, m.in. w „Section heading”)
  podkreślone, kolor jak inne linki: #173EA3, Hover (`8921:326`, `8921:331`) #193680 (poprawka użytkownika - najpierw było
  #1A1A1A / #656766) (2 instancje z nadpisanym „bez
  podkreślenia” poprawione); „Regulamin” / „Zasady RODO” (`8359:121168`, `8359:121169`) podkreślone; „Strona instytucji”
  w „Zobacz zbiory” (był tekstem #193680) → instancja „Link” `11688:1448` z ikoną zewnętrzną. „Nowe przyciski” - bez
  linków tekstowych, nic do zmiany. Do decyzji: „Strona obiektu” (szare tło + strzałka), „Powrót” (outline), przełącznik
  „Obiekty / Kolekcje” (zakładki).

- **2026-12-15 - ORYGINAŁ (link użytkownika do strony „- E-MAIL TEMPLATES” `766:7344`, której nie ma w kopii): dwa
  nowe szablony e-mail** jako propozycja, na prawo od „9. Wygaśnięcie migracji”: **„10. Wniosek zaakceptowany”**
  `11733:2` (x 13546) i **„11. Wniosek odrzucony”** `11733:128` (x 14966). Kopie szablonu „7. Instytucja zablokowana”
  (ten sam układ, logo, stopka z logotypami, przycisk „PRZEJDŹ DO SERWISU”); ilustracja budynku z szarym kółkiem
  z ptaszkiem / krzyżykiem (geometria lucide circle-check / circle-x) zamiast kłódki. Treść od użytkownika, zmienne
  `{{ NAZWA_INSTYTUCJI }}` i `{{ POWÓD_ODRZUCENIA }}` pogrubione (Inter Medium, jak dane w innych szablonach); powód
  odrzucenia jako osobny akapit (odstęp 12, jak w szablonie 9). Uwaga: numer w nagłówku szablonu 7 był listą numerowaną
  Figmy - w kopiach wyłączona, numer wpisany ręcznie.
  Tego samego dnia (prośba użytkownika): tablica **„Propozycje ilustracji - wniosek zaakceptowany / odrzucony”** `11734:2`
  pod szablonami (x 13546, y −11836), w stylu ilustracji z szablonu 9 (szara linia #A3A4A3 1,5, wypełnienia #D2D2D2 /
  białe, znaczek w kółku w prawym dolnym rogu): **A** - dokument wniosku z budynkiem i znaczkiem ✓ / ✕ (`11734:8`,
  `11734:20`), **B** - budynek instytucji ze znaczkiem w rogu (`11734:35`, `11734:50`). Podgląd 2×, w e-mailu 125 × 120.
  **Użytkownik wybrał wariant A** - wstawiony do szablonów 10 i 11 (ramki `11733:31`, `11733:157`, 125 × 120), tablica
  propozycji usunięta.
  Kolory (prośba użytkownika): znaczek ✓ zielony jak ikona w „8. Instytucja odblokowana” (`1275:5918`: wypełnienie
  #75B16E przy kryciu 42 %, linia #9CC698) - w znaczku pełne #C5DEC2 (żeby nie prześwitywał dokument), obwódki #9CC698,
  ptaszek #75B16E. Czerwień dobrana do tej zieleni: **#C9696F** (wypełnienie 42 %, w znaczku pełne #E8C0C3) i linia
  **#E09A9E** - znaczek ✕ w szablonie 11 oraz kłódka w „7. Instytucja zablokowana” (`1275:5930` i druga wersja
  `2247:15612`), wcześniej szara.
- **2026-12-22 - ORYGINAŁ, „- E-MAIL TEMPLATES”: szablony „12. Dostęp do konta zablokowany”** `12017:2` (x 16386) i
  **„13. Dostęp do konta odblokowany”** `12017:137` (x 17806) - kopie szablonu 10, treść od użytkownika. Ilustracja
  (wariant A, wstawiony): karta konta z awatarem i znaczkiem z kłódką (czerwony zamknięta / zielony otwarta, kolory jak
  w szablonach 10-11). Pod spodem tablica **„Propozycje ilustracji - dostęp do konta”** `12017:272` z wariantami A i B
  (B: sylwetka użytkownika ze znaczkiem) - czeka na wybór; po wyborze usunąć tablicę.

- **2026-12-15 - ORYGINAŁ (prośba użytkownika): stany checkboxa.** W ramce „Zalążki pól…” `11654:2` (użytkownik ją
  przerobił: zostały grupy Sortowanie i Select - 1 Domyślny + 2 jego ramki „checkbox section”) pod jego checkboxem
  `11651:20726` nowa ramka **„Checkbox - stany”** `11744:1481` (zawijany rząd, klony jego ramki, pole 20 px jako ramka
  „Pole”): Domyślny, Hover (nakładka #1A1A1A 6 %), Focus (pierścień 2 px #1A1A1A, 2 px od pola), Zaznaczony (tło
  #1A1A1A + biały lucide/check 14 px), Błąd (ramka Kronika Red, gwiazdka, komunikat Table Thin „Zaznacz to pole, aby
  przejść dalej.” - treść wymyślona, do akceptacji), Tylko do odczytu (tło #F6F6F6, zaznaczony, check i etykieta #656766),
  Nieaktywne (krycie 50 %). Konwencje jak w „Pole formularza”. Zwykłe ramki, nie komponent.
  Potem (prośba użytkownika): jego 2 ramki „checkbox section” (`11651:20720` duży nagłówek H3, `11651:20726` mały - Table
  Bold) w jednym rzędzie **„Checkbox - warianty nagłówka”** `11745:2` z podpisami „Duży nagłówek” / „Mały nagłówek”, nad
  „Checkbox - stany”.
  Potem (prośba użytkownika): wszystko przeniesione do **„Przypadki użycia”** `11261:14662` we wzorniku i pogrupowane po
  typie - pod nagłówkiem sekcji instancje „Section subheading” (Desktop Large) **„Pole tekstowe”** (nad dotychczasową
  „Siatką przypadków” `11606:2087`), **„Select”** (siatka „Siatka przypadków / Select”: przypadki „Sortowanie”, „Lista
  rozwijana (Wybierz jednostkę)”) i **„Checkbox”** („Siatka przypadków / Checkbox”: „Warianty nagłówka” `11745:2`, „Stany”
  `11744:1481`). Nowe przypadki z kreską u góry jak dotychczasowe; siatki z dolnym paddingiem 80, nagłówek sekcji padding
  dolny 8 → 40. Pusta ramka „Zalążki pól…” `11654:2` usunięta.

- **2026-12-17 - ORYGINAŁ (prośba użytkownika, wybór „Przypisz wszystkie style”): style tekstowe na makietach „2. O Nas/O Portalu”** (`514:9098`; makiety DL `3971:53575`, DS `3971:54346`, T `3971:52341`, M `3971:53091`). Żaden tekst nie miał stylu; przypisane 92 teksty wg presetów strony O portalu we Framerze (`MREPYZ1D5`), style z grupy breakpointu: okruszki → Breadcrumbs, tytuł → H1, lead → Body 2, „Portal KRONIK@” / „Cyfrowa archiwizacja” / „Dowiedz się więcej” → H2, nagłówki kart i „Zintegrowana wyszukiwarka…” → H4, opisy kart i 3 akapity → Body 3, „Skorzystaj z bazy wiedzy…” → Body 1, przycisk „Pomoc” → Button. Wygląd części tekstów się zmienił (H1 42 → 38, H2 DL 32 → 28, interlinie 140/172 → 120/150 %) - świadoma decyzja użytkownika. Menu, stopka i pasek gov.pl bez zmian (bez styli, jak we Framerze).
## Do zrobienia

- [ ] „Specyfikacja przycisków” (2026-12-10, nowy układ w grupach): kolejne kroki do uzgodnienia z użytkownikiem -
      w sekcjach „Wysokość 46 px” / „Wysokość 44 px” zamiast wykazu konkretnych przycisków („Jak zarejestrować
      instytucję”, „Zmień hasło”…) pokazać typy (tekst, tekst + ikona po prawej / po lewej, sama ikona) z wymiarami;
      Tertiary - czy przykłady „Filtry / Tabele / Stopka” zostają; wspólna sekcja „Stany” (domyślny / hover / focus /
      nieaktywny) zamiast stanów rozproszonych po kartach; pusta przestrzeń pod „Ikony lucide”.

- [ ] Figma, „1. formularz rejestracyjny” (2026-12-09): do decyzji - samodzielne linki „Zapomniałeś hasła?” (logowanie
      formularzem ×4 + „Kontekst komunikatów” ×1) zamienić na instancje „Link” `10830:1415`?; usunąć luźną ramkę
      „Primary” `11257:60123` i instancję `11257:60126`?; Framer - „Przycisk CTA 46 px” (`bT8q02SAV`) też na szerokość
      z treści (padding 32) zamiast 200 px? (Makiety „Moje konto” użytkownik usunął z tej strony 2026-12-09 - komponent
      „Przycisk z ikoną 44 px” `11287:18952` nie ma teraz instancji.)

- [ ] Wzornik „Alerty i powiadomienia” (`11227:14594`, 2026-12-08): akceptacja zakresu typów i stylu. Do decyzji: kolor
      Ostrzeżenia #9A5200; zmienne kolorów (np. „Feedback/<typ>/Akcent” i „…/Tło”) zamiast wpisanych wartości; czy toast ma mieć
      kolorowy akcent; miejsce komponentów w pliku (strona „- KOMPONENTY - nowe (robocze)”?); potem podmiana istniejących
      infoboksów (rejestracja, Moje konto - 2 warianty „Password requirements”) na instancje „Alert” i wdrożenie we Framerze.

- [ ] „- KOMPONENTY - nowe (robocze)”, grupa „6. Do sprawdzenia” (2026-12-08) - decyzje użytkownika: stara „Navi”
      `228:15765` nadal użyta na „7. Moje konto” (17) i „formularz rejestracyjny” (2) - przepiąć na Navi Kronika /
      Podwójną nawigację?; „Navi FAQ” tylko na „16.07 - Mockups - All” - usunąć?; luźne ramki paginacji, instancja Navi
      Kronika, ramka „Anna Sobczak”, ikony CC - usunąć?; nazwa komponentu „Frame” (checkbox, wariant „Variant2”
      nieużywany) do poprawy; „logo Kronika” wariant „Default” nieużywany.

- [ ] Framer, rejestracja krok 1 (`kkxZgyyC9`): akceptacja; do decyzji - kolory hover „Przycisk CTA 46 px”, cele linków
      „Zaloguj się” / „Regulaminem” / „zasady RODO” (teraz `/moje-konto`), czy pola mają być prawdziwym formularzem
      (inputy Framera), nazwa strony (teraz „Page”) i adres (`/form-rejestracyjny` vs np. `/rejestracja`).
      Potem kroki 2 i 3. W tekście podpowiedzi hasła dodany przecinek przed „jak i” (w Figmie go nie ma).

- [ ] Kopia robocza: po wklejeniu przez użytkownika strony „- KOMPONENTY - nowe (robocze)” przepiąć instancje na
      makietach kopii (zdalne i z usuniętych stron) na wklejone wzorce; sprawdzić zrzuty.

- [ ] Rejestracja krok 2 (`12041:1605`) i krok 3 (`12041:2247`): akceptacja makiet i poprawek treści; potem
      Desktop Small / Tablet / Mobile (razem z krokiem 1). Do decyzji: czy nagłówek strony ma się zmieniać z krokiem
      (teraz tak, jak na zrzutach), stan przycisku „Wyślij ponownie…” po kliknięciu (komunikat / odliczanie),
      dokąd prowadzi „Przejdź do portalu KRONIK@” (strona główna? Moje konto?).

- [ ] Wzornik „Pole formularza” (`10365:1726`): akceptacja stanów; rozróżnienie Hover vs Tylko do odczytu; miejsce
      komponentu w pliku; ewentualnie warianty Mobile / Select / Textarea i komponent „Checkbox”.

- [ ] Formularz rejestracyjny (`10327:59459`): akceptacja makiety Desktop Large; potem Desktop Small /
      Tablet / Mobile. Do decyzji: kolor gwiazdki pola wymaganego, link „Masz już konto? Zaloguj się”, treść dymku
      przy „Nazwa użytkownika”, czy „Adres e-mail” w danych kontaktowych ma się wypełniać sam; czy zrobić komponenty
      „Pole formularza” i „Checkbox”.

- [ ] Panel logowania (propozycja `10092:4517`, wersja użytkownika 2 kolumny + belka `10116:85095`): akceptacja; (Desktop Small / Tablet / Mobile dla wersji `10116:86529` - zrobione 2026-11-26),
      stan Focus dla „Przycisk CTA 46 px”, treść dymku pod ikoną info (Login.gov.pl) i widok formularza
      login + hasło (dokąd prowadzi „Zaloguj się loginem i hasłem”).

- [ ] Figma „Buttons”, tabela „Przyciski ikonowe – opisy” (`10033:368`): sprawdzić opisy działania przycisków;
      ustalić, czym różnią się dwa przyciski „Szczegóły” (lucide/eye vs lucide/file-search) i nadać drugiemu inną nazwę.
- [ ] **Audyt Home (2026-11-24) - do decyzji użytkownika:**
      1) placeholder wyszukiwarki `w7UXI65fG`: Mobile „Szukaj w naszych zbiorach”, reszta „Wyszukaj z ponad 19 milionów
      zbiorów”; style różne na każdym breakpoincie (Body 4 Thin / Button Thin na Dużym desktopie / ręczne 15 px 400
      na Tablecie / 15 px 450 na Mobile), kolor #757575 vs #6B6B6B na Dużym desktopie;
      2) Aktualności `FvqGRkPEb`: Duży desktop ma inny tekst („…zasobów. Dołącz do nas i udostępnij swoje unikatowe
      zbiory szerokiemu gronu odbiorców.”) niż pozostałe („…oraz dzielenia się swoim dorobkiem.”);
      3) ~~ręczny kolor „Podziel się…” na Tablecie~~ - zdjęty 2026-11-24 (preset ma ten sam #333333, wygląd bez zmian);
      4) ~~wielkie litery w nagłówkach~~ - zrobione 2026-11-24 (Home: „Dołącz do nas”, „Instytucje partnerskie”);
      5) ~~stopka 08:15-16:15~~ - zrobione 2026-11-24 (półpauza + niełamliwe połączenie);
      6) ~~linia 1 px pod stopką („Recommended_h2” `h93FmTSH9`)~~ - zmienił użytkownik ręcznie (2026-11-24);
      7) ~~ukryte stare kopie sekcji~~ - usunięte 2026-11-24 za zgodą użytkownika;
      8) „Body 1 - tekst długi L” ma grubość 250 + szary kolor - cienki tekst, warto sprawdzić czytelność / kontrast;
      9) etykiety kategorii w źródle różną wielkością liter („tekst”, „Muzealia”, „film”) - na stronie wielkie przez preset.

- [x] Framer: „O portalu” i „Kolekcje” ujednolicone do maks. 1720 px jak Home i stopka (2026-11-24).
- [ ] Framer Home „Nasze Zasoby”: ~~wybrać wariant przełącznika~~ (wybrany C, 2026-11-29), potwierdzić kategorie kart i cel linku „Zobacz wszystkie”; usunąć stronę roboczą `ofSxcexRd`, gdy użytkownik zgodzi się (2026-11-29).

- [x] „NAWIGACJA II”: 31 instancji „Przycisk - …” przepięte z usuniętego zestawu `9915:378` na
      „Przycisk paska Subnav” `9891:51708` (2026-11-24).
- [ ] „NAWIGACJA II”: przyciski / pola, które nie są instancjami komponentów z „Buttons”: pola „Wybierz jednostkę”
      w paskach (zwykłe ramki), przycisk „Anna Sobczak” i reszta menu (w komponencie
      „Navi Kronika” na „- KOMPONENTY - nowe (robocze)”), pozycje panelu bocznego na Mobile - do decyzji użytkownika.

- [ ] Menu boczne Mobile/Tablet: wybrać wariant linków konta (A/B/C w ramce `9816:6120`), dopracować go i zrobić
      wersję Tablet.

- [ ] „Subnav” (NAWIGACJA II): akceptacja wersji „Po” (`9789:6103` w ramce `9789:6055`) → przenieść do oryginału
      `9767:33573`, potem pozostałe breakpointy (Desktop Small / Tablet / Mobile).

- [ ] Framer „Kolekcje”: do decyzji — link zakładki „Obiekty” (gdy powstanie strona Obiektów), licznik
      „12 kolekcji” powiązany z CMS zamiast tekstu, wariant „tytuł sekcji” Tablet / Phone na mniejszych
      breakpointach, usunięcie martwych akcji (`RAB75BF1M`) w ukrytym „Search row”, „Pokaż na stronie”
      w paginacji na Mobile (w makiecie go nie ma).

- [ ] Wyniki / brak wyników — ujednolicić z Cards: kolejność filtrów i odstępy w hero na Desktop
      Large; fraza w pasku „brak wyników” (z literówką czy bez?). („Section heading” w Cards — już instancje z „Fill”, 2026-11-17.)

- [ ] Placeholder wyszukiwarki — ujednolicić styl między breakpointami (Framer i Figma)?

- [ ] Zdecydować, czy na tablecie tytuł sekcji i opis mają mieć te same rozmiary fontu co na
      Desktop Primary (28/20 px zamiast 26/18 px — wymaga zmiany presetów, wpływa na całą stronę).
- [ ] Uzupełnić brief (pola TODO powyżej).
- [ ] Figma: komponent „Checkbox” ze stanami (pusty, zaznaczony, błąd, nieaktywny) wg wzoru `11052:82072` i podmiana 12 zgód w rejestracji na instancje - użytkownik: „tak, później” (2026-12-07).
- [ ] Figma: „Section heading” - tekst tytułu Hug (długie tytuły wychodzą poza ramkę na Mobile); poprawić w komponencie na Fill + zawijanie? (wpis 2026-12-07)
- [ ] Figma: nagłówki z kreską nieobjęte podmianą na „Section heading” (wpis 2026-12-07, punkty 1-4; stare makiety pomijamy) - wrócić później.
- [ ] Figma: podstrony z przyciskiem „Powrót” między okruszkami a tytułem (13 makiet, wpis 2026-12-07) - jak
      stosować zasadę okruszki → nagłówek 80 / 60. Propozycja Claude: usunąć „Powrót” (dubluje okruszki i „Anuluj”)
      i dać okruszki → tytuł 80 / 60; alternatywa: okruszki → 20 → „Powrót” → 80 / 60 → tytuł. Wrócić później (użytkownik).
- [ ] „Lista obiektów”: ustalić kolejność filtrów (obecnie Kategoria, Instytucja, Data
      publikacji, Autor, Więcej).
- [ ] „Lista obiektów”: akceptacja makiety Desktop Large i wariantu wyników wyszukiwania;
      potem przycisk „×” do czyszczenia frazy w wyszukiwarce (komponent „Toolbar”).
- [ ] „Lista obiektów”: style tekstu dla filtrów, licznika i sortowania (etykiety 12/600 —
      nowy styl czy Uppercase S 13/450?).
- [ ] „Lista obiektów”: **po akceptacji makiety w Figmie** przenieść projekt strony do Framera
      (nie wcześniej — wymóg użytkownika). Potem pozostałe 3 breakpointy.
- [ ] Wyniki wyszukiwania — do decyzji, czy dodać: opcje wyszukiwania (checkboxy „Szukaj
      z warstwą tekstową OCR”, „Szukaj tylko w tytułach” z ikoną informacji), pasek aktywnych
      filtrów z „×” i „Wyczyść filtry”, wyróżnienie frazy w wynikach.
      (Pogrubiona liczba wyników i makieta „brak wyników” — zrobione 2026-11-16.)
- [ ] „Tabela / Zaproszenia” (`9258:25269`): czy zmienić opcje „Pokaż na stronie” na 50/75/100
      jak na zrzucie? Status pogrubiony jak na zrzucie — nowy styl czy zostaje Uppercase S?
- [ ] Figma: makiety Home - przycisk „Wyszukiwanie zaawansowane” podmienić na instancję zestawu `10824:1449` ze strony
      „Buttons” (zasada „Przyciski w Figmie”). Do decyzji: opis sekcji „Tertiary”
      („Aktualnie tylko na dole Hero…”) - zaktualizować, bo sekcja obejmuje też filtry i tabele?
- [ ] Figma: stopka „Footer desktop” (`3380:47610`) - zestaw „Link w stopce” (`11337:1430`) już w oryginale; podmienić 4 linki
      z kolumny „Informacje” i numer infolinii (rozdzielić „Infolinia:” + instancja z numerem) na instancje (wszystkie
      warianty stopki). Do decyzji: czy „e-mail: kronik@…” też ma być linkiem (mailto:) z tymi samymi stanami.
- [ ] Figma, logowanie (strona „1. formularz rejestracyjny”): rejestracja nie zbiera już nazwy użytkownika, a
      „Wybierz sposób logowania” ma tekst „Wymagane podanie nazwy użytkownika i hasła.” + przycisk „Zaloguj się loginem
      i hasłem”, a „Logowanie formularzem” pole „Nazwa użytkownika” (4 breakpointy) - zmienić na e-mail? (pytanie z 2026-12-09)
- [ ] Figma: stan „po ponownym wysłaniu” (krok 2 rejestracji) jest tylko na Desktop Large - dorobić pozostałe breakpointy?

- **Grafiki (`assets/`):** `panorama-warszawy.svg` - wektor (potrace) z rysunku panoramy Warszawy z Affinity, 2026-12-16. Zrobiony ze screena 2000 px; z oryginalnego PNG 2880 px wyjdzie dokładniej. Same czarne wypełnione kontury, bez obrysów (stroke).
