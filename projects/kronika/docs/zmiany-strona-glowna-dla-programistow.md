# Aktualizacja wyglądu strony głównej - opis dla programistów

<!-- 2026-11-30: tekst użytkownika uporządkowany i uzupełniony na podstawie projektu Home we Framerze.
Implementacji (kronika-dev.itl.waw.pl) nie dało się otworzyć z sesji Claude (serwer niedostępny z internetu),
więc punkty dopisane przez Claude trzeba porównać z implementacją i usunąć te, które już są zrobione. -->

Kolejność sekcji: Hero → Aktualności → Nasze Zasoby → Dołącz do Nas → Kategorie → Polskie Zasoby Cyfrowe →
Instytucje Partnerskie. Breakpointy: duży desktop ≥ 1440 px, mały desktop 1024–1439 px, tablet 810–1023 px,
mobile < 810 px.

## Zmiany ogólne (cała strona główna)

- Maksymalna szerokość kontentu 1600 px (wyśrodkowany). Tła sekcji (hero, „Dołącz do Nas”) zostają na całą
  szerokość ekranu. Treść stopki wyrównana do tej samej kolumny 1600 px.
- Paddingi boczne sekcji: duży desktop 60 px, mały desktop 36 px, tablet 24 px, mobile 16 px.
- Odstęp pionowy między sekcjami 120 px (pod sekcją „Nasze Zasoby” 100 px).
- Tytuły sekcji - każdy wyraz z wielkiej litery (krótkie słowa jak „do”, „i” małą literą), np. „Nasze Zasoby”,
  „Dołącz do Nas”, „Instytucje Partnerskie”.
- Kreska pod tytułami sekcji - 1 px, kolor #333333, opacity 80%; odstęp tytuł - kreska 12 px.
- Odległość od kreski do zawartości sekcji 40 px.
- Kolory tekstu: ciemny #1A1A1A, szary #656766; linki „Czytaj więcej” i „Zobacz wszystkie” #173EA3.
- Pasek gov.pl - wysokość zmniejszona do 60 px (mobile 56 px), orzełek i napis „gov.pl” z 22 na 20 px.
  Nawigacja i hero zaczynają się bezpośrednio pod paskiem (bez przerwy).

## Zmiany w sekcjach

### 1. Hero

- Treść H1 „Otwarte Zasoby Polskiej Nauki i Kultury” - każdy wyraz z wielkiej litery.
- W lewym dolnym rogu zostaje tylko przycisk „Wyszukiwanie zaawansowane” (tekst ze strzałką ↗) bez ramki;
  „Jak korzystać z portalu” usunięty.
- Hero ma wysokość widocznej części ekranu: `height: 100svh` (fallback `100vh`), żeby na iPhone / iPad dół hero
  z „Wyszukiwanie zaawansowane” nie chował się pod paskami Safari.

### 2. Aktualności

- Bez zmian poza zmianami ogólnymi (kreska pod tytułem, 40 px do treści, paddingi).

### 3. Nasze Zasoby (nowa sekcja w miejscu „Polecane”)

- Tytuł „Nasze Zasoby” (mobile: „Zasoby”).
- Po prawej stronie wiersza tytułu przełącznik „Polecane / Najnowsze” (ramka 1 px #E5E5E5, padding 4 px,
  aktywna zakładka na białym tle); strzałki karuzeli usunięte. Na mobile przełącznik obok tytułu.
- Karta: zdjęcie 16:9 (kadr przycinany, bez ściskania), pod nim białe pole z paddingiem 16 / 16 / 24 / 16 px:
  - u góry wiersz z etykietą kategorii (kolory jak w sekcji Kategorie) i przyciskiem „Dodaj do kolekcji”
    (36 × 36 px, białe tło, ramka #193680 / 40%, ikona folder-plus #193680, hover tło #193680 / 6%),
  - 28 px niżej tytuł, pod nim (4 px) autor i rok.
- Liczba kart w rzędzie jak na makietach (duży desktop 4, mały desktop 3, mobile 1).
- Pod listą link „Pokaż więcej” z ikoną plus.

### 4. Dołącz do Nas

- Tytuł „Dołącz do Nas” (wielka litera w „Nas”).

### 5. Kategorie

- Liczba kategorii: duży desktop 5, mały desktop 4, tablet 4, mobile 3.
- Zdjęcia w kolumnach (desktop i tablet) mają stałą wysokość 580 px i szerokość kolumny; przy zwężaniu ekranu
  obraz jest wyśrodkowany i przycinany z boków. Mobile bez zmian (wiersze z małym zdjęciem).

### 6. Polskie Zasoby Cyfrowe (dawniej „O Portalu”)

- Nowy tytuł sekcji „Polskie Zasoby Cyfrowe” i nowy wygląd - jak na makietach: ilustracja po lewej, po prawej
  tekst i link „Czytaj więcej”. Mobile: ilustracja na całą szerokość, pod nią tekst i link.
- Tekst: „Dostęp do ponad **19 milionów obiektów** cyfrowego dziedzictwa narodowego.” - pogrubienie
  font-weight 600; fraza „19 milionów obiektów” nie może się łamać (twarde spacje), „ponad” zostaje w pierwszej linii.
- Licznik „19 mln zgromadzonych obiektów” usunięty.

### 7. Instytucje Partnerskie

- Tytuł „Instytucje Partnerskie” (mobile: „Instytucje”), „Zobacz wszystkie” w wierszu tytułu.
- Logotypy w białych kartach: desktop 4 w rzędzie, mobile 2 × 2.
