# Jak zrobić paski Safari w kolorze sekcji (Framer, bez kodu)

Instrukcja dla Piotra (2026-12-16). Tak jest zrobione w ED Official na Home i Projects - szczegóły i ID w `decisions.md`.

## Jak działa Safari (iOS 26)

Safari nie czyta już ustawienia „theme color”. Kolor paska u góry i u dołu bierze z **elementu przyklejonego do krawędzi ekranu**
(position fixed albo sticky, prawie na całą szerokość, pełny kolor - bez przezroczystości). Liczy się tylko tło samego elementu, nie jego dzieci.
Jak takiego elementu nie ma, bierze tło strony. Wniosek: wystarczy cienki, przyklejony pasek, który zmienia kolor razem z sekcją.

## Krok po kroku (sposób, który działa)

1. **Kolor bazowy.** Do breakpointu strony (nie do sekcji) wstaw zwykłą ramkę: Position **Fixed**, przypięta do góry, szerokość 100 %,
   wysokość **12 px**, wypełnienie w kolorze tła strony, Pointer events: None, z-index 9. Drugą taką samą przypnij do dołu.
   Daj im Appear (jak w kroku 4) z celem = cały `main` strony - wtedy chowają się, gdy odsłania się stopka.
   **Nie używaj komponentu** - Framer wkłada go w niewidoczną ramkę bez tła i Safari koloru nie widzi.
   Ramki pokazuj tylko na breakpoincie telefonu (na Desktopie ukryte, na Phone widoczne).
2. **Kolor sekcji.** Dla sekcji o innym tle dodaj kolejną parę ramek (góra i dół) w jej kolorze, z-index wyżej (10). Kolor pełny, bez
   przezroczystości (dla tła półprzezroczystego wpisz kolor, jaki wychodzi na tle strony).
3. **Scroll Section.** Na tej sekcji włącz w prawym panelu Scroll Section (cel scrolla).
4. **Appear.** Na ramkach sekcji dodaj efekt **Appear**, trigger **Scroll Section** = ta sekcja, włącz **Replay**. Stan schowany:
   **przesunięcie poza ekran** (górna ramka Y −60, dolna Y +60), opacity zostaw 1, czas bardzo krótki. **Nie chowaj przez opacity** -
   Safari bierze kolor z najwyższej ramki przy krawędzi, a gdy ta jest przezroczysta, rezygnuje i pokazuje biały.
   Próg (Threshold) **0** na obu ramkach. Próg to część sekcji, która musi być na ekranie (1 = cała) - przy dużej sekcji 1 nigdy nie zadziała.
5. **Stopka.** W szablonie są dwie szare ramki (góra, dół) bez efektu, z-index 8 - niżej niż ramki strony. Gdy ramki strony się schowają
   (odsłania się stopka), Safari widzi szare. Uwaga: cele scrolla z szablonu nie działają na stronie - cele dawaj zawsze na stronie.
6. **Sprawdzenie.** Tylko na iPhonie po publikacji. Na canvasie widać wszystkie paski naraz - to normalne, Appear działa dopiero na stronie.

## Na co uważać

- Duże elementy sticky / fixed z własnym tłem (np. stopka odsłaniana spod treści) też zmieniają kolor pasków, nawet gdy ich nie widać.
  Takiemu elementowi zdejmij tło, a kolor daj ramce w środku.
- Nowa sekcja o innym tle = nowa para ramek z Appear na tę sekcję.
