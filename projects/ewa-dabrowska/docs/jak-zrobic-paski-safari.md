# Jak zrobić paski Safari w kolorze sekcji (Framer, bez kodu)

Instrukcja dla Piotra (2026-12-16). Tak jest zrobione w ED Official na Home i Projects - szczegóły i ID w `decisions.md`.

## Jak działa Safari (iOS 26)

Safari nie czyta już ustawienia „theme color”. Kolor paska u góry i u dołu bierze z **elementu przyklejonego do krawędzi ekranu**
(position fixed albo sticky, prawie na całą szerokość, pełny kolor - bez przezroczystości). Liczy się tylko tło samego elementu, nie jego dzieci.
Jak takiego elementu nie ma, bierze tło strony. Wniosek: wystarczy cienki, przyklejony pasek, który zmienia kolor razem z sekcją.

## Ważne (poprawka 2026-12-16)

**Nie używaj komponentu.** Framer wkłada instancję komponentu w niewidoczną ramkę bez tła i to ona jest „fixed” - Safari jej kolor pomija.
Działający sposób: dla każdego koloru osobna **zwykła ramka** fixed (12 px, kolor na samej ramce), a dodatkowe kolory pokazuj efektem
**Appear** z triggerem **Scroll Section** (sekcja), stan schowany = opacity 0, Replay włączony. Safari pomija ramki z opacity mniejszym niż 1.
Opis z komponentem niżej zostawiony jako historia - nie działa w Safari.

## Krok po kroku (wersja z komponentem - NIE działa w Safari)

1. **Komponent z kolorami.** Zrób ramkę 390 × 6 px i zamień ją w komponent (np. „Safari edge”). Pierwszy wariant: bez wypełnienia
   (Safari go pomija). Kolejne warianty: po jednym na każdy kolor tła sekcji (Night, Paper, beż Locations, szary stopki). Kolor musi być
   **pełny**, bez przezroczystości - jeśli sekcja ma tło półprzezroczyste (Locations: 40 %), wpisz kolor, jaki wychodzi na białym tle.
2. **Dwie instancje na stronie.** Wstaw komponent dwa razy do breakpointu strony (nie do sekcji): Position **Fixed**, szerokość 100 %,
   wysokość 6 px; jedna przypięta do **góry**, druga do **dołu**. Z-index wysoko (np. 9), Pointer events: None. Tablet i Phone dziedziczą to z Desktopu.
3. **Sekcje jako cele scrolla.** Na każdej sekcji, przy której kolor ma się zmienić, włącz w prawym panelu **Scroll Section** (cel scrolla, z nazwą / ID).
   Na końcu treści (dół `main`, tuż nad stopką) dodaj niewidoczny znacznik: ramka 1 × 1 px, Absolute, przypięta do dołu, też jako Scroll Section.
4. **Przełączanie wariantów scrollem.** Zaznacz instancję i w Effects dodaj **Scroll Variant** z triggerem **Scroll Section / Scroll Target**:
   lista „sekcja → wariant” (np. Intro → Paper, Locations → beż, znacznik końca → szary). Włącz **Replay**, żeby wracało przy scrollu w górę.
5. **Próg (Threshold).** Górna instancja: **0** - zmienia kolor, gdy sekcja dojdzie do góry ekranu. Dolna: **1** - gdy sekcja wejdzie od dołu ekranu.
   Dzięki temu każdy pasek zmienia się dokładnie wtedy, gdy przy jego krawędzi zaczyna się nowa sekcja.
6. **Sprawdzenie.** Tylko na iPhonie po publikacji (podgląd Framera i Chrome nie pokazują pasków Safari). Jeśli pasek nie łapie koloru,
   zwiększ wysokość w komponencie do 12 px.

## Na co uważać

- Duże elementy sticky / fixed z własnym tłem (np. stopka odsłaniana spod treści) też zmieniają kolor pasków, nawet gdy ich nie widać.
  Takiemu elementowi zdejmij tło, a kolor daj ramce w środku.
- Nowa sekcja o innym tle = nowy cel na liście w obu instancjach (i ewentualnie nowy wariant koloru).
