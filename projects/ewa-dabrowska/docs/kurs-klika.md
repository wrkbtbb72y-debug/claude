# Kurs Klika: wszystkie zasady w skrócie (z numerami lekcji)

> Przeczytane w całości 2026-12-24 (4 moduły, 31 rozdziałów). **Czytaj, zanim powiesz Piotrowi, jak coś zrobić we Framerze, co mówi kurs albo że czegoś „nie da się”.**
>
> - Oryginał (Claude Doc, tylko do czytania): https://claude.ai/artifact/VWG8zyNKEQGnmn3cgT1CQV
> - Pełny tekst do szukania (stan 24.12): `/mnt/project-files/ewa-dabrowska/kurs-klika/notatki-klika-pelne-2026-12-24.md` (np. `grep -n "6.05"`). Skrót nie wystarcza przy budowaniu: otwórz tam całą lekcję.
> - Numer: **M3 6.05** = moduł 3, rozdział 6, lekcja 5. Sam numer „7.07” jest niejednoznaczny (jest w M1 i w M3), więc zawsze podawaj moduł.
> - Nie powtarzam tu: struktury strony i wrappera (`zasady-klika-struktura.md`), warunków zaliczenia (`zaliczenie-klika.md`), przycisków i linków (`design-system.md` → „Przyciski i linki - zasady”).
> - Gdy kurs różni się od decyzji Piotra, wygrywa Piotr. Różnice: sekcja „Kurs a nasze ustalenia” na końcu.

## Układ i skalowanie
- Tylko frame'y i stacki, bez grup (M1 4.02). Stack: szerokość Fill, wysokość Fit; dziecko Fill nie może siedzieć w rodzicu Fit (M1 rozdz. 8-9).
- 80-90% układu na Fill / Fit, nie Fixed (M1 5.02, M4 6.01). Wysokość sekcji wynika z treści i paddingów, vh głównie dla hero (M1 9.03). Hero 90-100 vh, minimum 85 (M4 6.01).
- Najpierw Desktop, potem Tablet i Phone; 3 breakpointy wystarczą w ok. 90% przypadków (M1 3.04, M2 6.02). Jak najmniej nadpisań na breakpointach: zmianę niewidoczną gdzie indziej rób na Desktopie (M1 10.02, M2 rozdz. 6).
- Padding boczny na telefonie 16-20 px (M2 6.05, M4 6.01). Test od 2400 do 320 px albo przynajmniej na 1920 (M4 6.01).
- Fixed działa tylko jako bezpośrednie dziecko breakpointu (M1 4.07). Nawigacja z-index ok. 10, zostawiać luki w numerach (M1 4.08, M3 6.03).
- **Sticky nie działa, gdy rodzic ma Overflow Hidden.** Clip jest domyślny i działa ze sticky, lepszy niż Visible; Overflow X i Y można ustawić osobno (M3 3.09).
- Opacity 0 zostawia miejsce, Visible No je usuwa (M1 6.02). Triggery scrolla ukrywać przez opacity 0 i pointer events none, nie przez Visible No (M3 rozdz. 3).
- Centrowanie bez absolute: niewidoczny spacer 1 × 1 px w stacku space-between (M3 6.01).
- Grid tylko, gdy potrzebne są obie osie; na telefonie 1 kolumna (M2 rozdz. 8).
- Półprzezroczystość na kolorze wypełnienia, nie na opacity warstwy (M1 6.04, M3 6.05).

## Tekst
- Bez twardych enterów: łamanie z szerokości wrappera, twarda spacja, Balance w nagłówkach (po polsku ostrożnie) (M1 7.01, 7.05, 9.03, 9.05).
- Tekst na szerokości Fill, wysokość Fit (M1 7.01, M4 6.01). Odstępy między akapitami przez Paragraph spacing, wielkie litery przez Transform (M1 7.05). Interlinia ok. 1,1-1,5, w em (M1 7.03).
- Style tekstowe z rozmiarami na breakpointy, jak najmniej, osobny na przyciski; dokładnie jeden H1, a numer nagłówka nie zależy od wielkości (M1 7.06, 7.08, M2 6.03).
- Ucięte ogonki liter = Overflow Hidden na ramce tekstu, ustawić Visible (M3 7.03).
- Style kolorów nazwane według funkcji, z odcieniami; szary jako pełny kolor, nie czerń z opacity (M1 6.05, M3 5.11, M4 6.02).

## Zdjęcia, SVG, wideo
- Zdjęcie: typ Fill, nie Stretch (M1 5.03). Wgrywać w najlepszej jakości, Framer sam robi AVIF (M1 6.06). Na darmowym planie do 5 MB na plik (M3 5.12). Ciężkie pliki widać w Settings → Usage (M4 2.02).
- SVG najlepiej jako maska na ramce, kolor przez Fill (M1 6.07-6.09).
- Film z YouTube / Vimeo oszczędza transfer (M4 2.01). Animacja wektorowa: Lottie, np. z Jittera, lżejsza niż wideo; tempo i pętla w Properties (M3 8.04).

## Komponenty
- Co się powtarza, jest komponentem ze zmiennymi (M2 rozdz. 4, M4 6.02). Automatyczne stany: **Hover i Pressed** (Pressed = reakcja na dotyk) (M2 4.07). **Focus** z klawiatury (Tab) daje przeglądarka (M4 1.04); własny wygląd focus kurs pokazuje tylko dla pól formularza (M3 7.03, 7.06).
- Wszystkie warianty mają te same warstwy; animować opacity, kolor i położenie, nie Visible. Cecha, która ma się animować, musi istnieć w wariancie wyjściowym jako niewidoczna (kolor 0%) (M2 4.09, M3 7.06).
- Przejście ustawia się na wariancie docelowym (M2 7.04). Instancja, która zmienia wysokość, musi być na Fit (M3 6.04).
- Nie klika się / nie ma hovera: coś zasłania. Warstwie na wierzchu dać pointer events none, przyciskowi w środku auto (M3 2.10, 8.07, M4 1.03).
- Brak łapki nad przyciskiem: Cursor → Pointer w komponencie. Etykieta przycisku: User Select None (M4 1.03, 1.04).

## Nawigacja, stopka, Layout Template
- Pasek i stopka to komponenty z wariantami Tablet / Phone, umieszczone w Layout Template (M3 rozdz. 6, M4 6.02). Odstęp w szablonie 0; paddingi treści ustawia strona (M3 6.02).
- **Tag `header` / `nav` / `footer` nadaje się wewnątrz komponentu, na wariancie**, nie na instancji (M2 6.09, M4 1.02).
- **Linki w pasku nawigacji: komponenty z hoverem, nie zwykłe linki ze stylem** (M3 6.02).
- Tło paska jako osobna warstwa sterowana wariantem; szkło = fill ok. 75% + BG blur 9 (M3 6.03, 6.05).
- **Zmiana koloru paska nad sekcją, natywnie:** w szablonie Scroll Variant → Section in view, sekcja wyciągnięta jako zmienna i wskazana na każdej stronie; na Tablet i Phone wybrać ich warianty (M3 6.05). Wariant startowy też jako zmienna szablonu (M3 6.06).
- Menu telefonu: warianty open / close, hamburger to dwie kreski obracane o 45°, otwarte ma min. 100vh (M2 6.07, 6.08, M3 6.03). Menu pełnoekranowe lepiej jako wariant komponentu niż overlay (M3 rozdz. 4).
- **Blokady przewijania pod otwartym menu Framer nie ma**, potrzebny gotowy komponent z Framer University (M2 6.09).
- Kotwice: Smooth Scroll na linku do sekcji (M3 2.11).

## Animacje i efekty (wszystkie natywne, jeśli nie napisano inaczej)
- Umiar: krótki dystans, dłuższy czas, jedna krzywa w całym projekcie, bounce do 0,1, bez Linear, nie wszystko naraz (M2 7.01-7.07).
- Appear, Scroll Animation, Scroll Transform (Section in View + Transition), Scroll Variant (M2 7.01-7.11). Słowa rozjaśniające się po kolei: Scroll Transform z 20 na 100% (M3 rozdz. 3).
- **Hover tylko na tym, co klikalne** (M2 7.12).
- **Własny kursor** = dowolny komponent (Replace / Follow) (M2 7.13). **Inny obrazek przy kursorze dla każdego linku:** Custom Cursor wyciągnięty jako zmienna komponentu (M3 4.04); działa też wewnątrz komponentu, choć Claude twierdził, że nie (M3 4.08).
- **Rysowanie się linii:** Vector Set → efekt Stroke; działa na obrysie, nie na wypełnieniu; start przy scrollu przez komponent i Scroll Variant (M2 7.14, 7.15).
- **Powiększanie zdjęcia:** natywny Lightbox (M2 7.16). Pasek przesuwany: Ticker (M2 7.17). Rozwijane wiersze: efekt Flow na wszystkich rodzicach (M2 7.18).
- **Przejścia między stronami:** Page Effects, jeden styl dla wszystkich stron, ustawiany na Home (M2 7.19).
- Poziomy scroll natywnie: wysoki kontener, sticky, trigger (M3 3.06, 3.07). Rotacja 3D zawsze z Perspective (M3 2.09).
- Napis „scroll down” autor usuwa: lepiej, gdy wystaje kawałek następnego zdjęcia (M3 3.02).
- Preloader: razem ok. 4 s; tylko raz na sesję = code override (M3 2.06-2.14).
- Efekt sterowany kursorem musi mieć wersję na dotyk (M3 4.09).
- Overlay / modal: otwierany kliknięciem, zawsze widoczne zamknięcie; tooltip na telefonie działa na tapnięcie (M3 rozdz. 1).

## CMS
- Kolekcja / wpis / pole / referencja; na scenie projektuje się jeden wpis, reszta dziedziczy (M3 5.14). Kartę zaprojektować poza CMS, potem podpiąć pola (M3 5.14).
- Krótkie pola jako Plain Text, Formatted tylko przy dłuższym tekście; stały zestaw wartości jako Option (M3 5.12, 5.13).
- Puste pole ukryć warunkiem „is set” (M3 5.15). Wybór na stronę główną: Toggle + Filter, domyślnie No (M3 5.17).
- Różny wygląd kart: pole Option → wariant komponentu (M3 5.18); wyróżnienie według kolejności: zmienna Index (M3 5.21). Szerokości nie da się podpiąć pod zmienną: obejście spacerami (M3 5.19).
- „Inne prace”: ta sama kolekcja, Limit 2, Start at 1 (M3 5.20). Previous / Next z automatu na Detail Page (M3 5.16).
- Alt-text osobno przy każdym zdjęciu w CMS (M4 1.04).

## Kod w kursie
- Zasada: najpierw natywnie, prompt „tylko natywne rozwiązania, unikaj custom kodu” (M3 6.07). Ale gdy opcji brakuje, kurs wprost poleca gotowe komponenty, code components i code overrides, także pisane z AI (M3 8.06-8.10), np. Smooth Scroll z małą intensywnością (M3 8.08).

## Przed publikacją
- Strony testowe: Draft (nie publikuje się) albo usunąć; nazwa strony = adres (M4 1.02). Design Page nie publikuje się nigdy (M1 2.08).
- Tagi main, section, header, nav, footer; sensowne nazwy warstw, bo trafiają do kodu (M4 1.02, 6.03).
- Kliknąć każdy przycisk w podglądzie (M4 1.03). Alt-text wszędzie, aria-label na linkach bez tekstu (M4 1.04).
- Settings: tytuł, opis, **język strony**, favicon 64 × 64 (jasna i ciemna), Social Preview 1200 × 630 (M4 1.05, 6.03). Osobny tytuł i opis ważnych podstron. Reduced motion włączyć (M4 2.02).
- **Strona 404 zawsze** (M4 5.09). Adres e-mail: kopiowanie zamiast mailto (M4 5.02).
- Na koniec audyt z AI, najpierw raport, potem zmiany (M4 1.06).

## Koszty, domena, analityka, języki (ceny z października 2026, sprawdzić przed zakupem)
- Free: bez własnej domeny. **Basic 39 zł/mies. przy płatności rocznej:** własna domena, 30 stron, 2 kolekcje CMS, bez przekierowań. Pro 117 zł/mies.: 10 kolekcji, przekierowania, branche (M4 2.01). Student: Basic za darmo (M1 2.11).
- **Każda wersja językowa: 78 zł/mies. (936 zł/rok).** Testować można bez publikacji (M4 4.05).
- Domena: 2 rekordy A + CNAME www; poczta osobno, najlepiej Google Workspace (M4 2.03-2.06).
- **Analityka Framera nie wymaga bannera cookie;** Google Analytics wymaga, razem z Tag Managerem (M4 3.01-3.04). O filmach z YouTube a cookies kurs nie mówi.
- Przekazanie strony klientce: Transfer project albo remix link; plan i domenę kupuje klient (M4 5.05).

## Kurs a nasze ustalenia (porównanie 2026-12-24)

Strona we Framerze nie była przy tym sprawdzana ani zmieniana.

| Nasze ustalenie | Co mówi kurs | Co z tym |
|---|---|---|
| „Bez kodu, bo projekt na zaliczenie” (16.12) | Kurs nie zabrania kodu (M3 8.06-8.10), nie ma tego też w 21 warunkach | Zasada zostaje jako wybór Piotra, ale powód był błędny. Zmiana tylko decyzją Piotra |
| „Zdjęcie lub tytuł konkretnej pracy przy kursorze raczej wymaga kodu” (17.12, `hover-inspiracje.md` nr 9) | Da się natywnie dla stałych linków (M3 4.04, 4.08). Dla kafelków z CMS kurs tego nie pokazuje | Poprawione w pliku. Zdjęcie przy Previous / Next i kafelki z CMS: sprawdzić próbą, zanim powiemy „potrzebny kod” |
| „O focus i pressed w kursie nic nie ma, notatki kończą się na M2” (24.12) | Pressed: M2 4.07, M3 6.03. Focus: M4 1.04, M3 7.06 | Poprawione w `decisions.md` |
| Menu Work / About / Contact jako styl linku (propozycja 24.12) | Linki w pasku lepiej jako komponenty z hoverem (M3 6.02) | Podział w `design-system.md` poprawiony, czeka na Piotra |
| Max width 1680 na sekcji (18.12) | Max width na wrapperze (M2 3.03, 3.04) | Zastąpione zasadą z 19.12; Home, Work i About jeszcze po staremu (Home: minimum zmian) |
| Rysowanie grafik intro tylko komponentem kodowym (19.12) | Samo rysowanie linii natywnie (M2 7.14, 7.15); wodzenie wzrokiem za kursorem w kursie nie jest pokazane | Najpierw próbować natywnie |
| Tag `footer` na ramce w szablonie (audyt 19.12) | Stopka jako komponent, tag w środku (M2 6.09, M4 1.02) | Zrobić przy zamianie stopki na komponent |
| Strona 404 „później” | 404 zawsze (M4 5.09) | Nie jest warunkiem zaliczenia; decyzja Piotra |
| „Zmienna szablonu typu sekcja odrzucana” (stary wpis o pasku stopki) | Działa (M3 6.05); u nas też już używana | Stary wpis nieaktualny. Override `withNaviReveal` na pasku to dalej kod |

Braki, a nie sprzeczności: koszt wersji polskiej (78 zł/mies.) i to, że Works + Exhibitions wyczerpują limit 2 kolekcji w Basic, nie były nigdzie zapisane.
Zgodne z kursem: paddingi 40 / 24 / 16, `main` bez paddingu, mało stylów tekstowych, Lenis, kopiowanie maila, twarde spacje, nieprzycinane ogonki.
