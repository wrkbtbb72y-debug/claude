# Zaliczenie kursu KLIKA — lista wymagań

> Ta strona jest jednocześnie **projektem końcowym kursu KLIKA**. Żeby dostać zaliczenie,
> muszą być spełnione **wszystkie** poniższe punkty („Upewnij się, że projekt końcowy spełnia
> wszystkie poniższe założenia”).
>
> - **Wytyczne (źródło):** https://woolen-bit-4cb.notion.site/Projekt-ko-cowy-1d9dbf94db1080b68090ec7b99369b7a
>   — przepisane dosłownie ze screena strony (2026-11-15). Jeśli wytyczne się zmienią, zaktualizuj ten plik.
> - **Termin:** cel Piotra - strona gotowa do publikacji i wysłania na zaliczenie **do 31.12.2026** (2026-12-19). Oficjalny termin i sposób oddania z kursu: _TODO_.

## Jak sprawdzić, co zostało

Napisz do Claude: **„Co mi zostało do zaliczenia KLIKA?”** — Claude przeczyta ten plik,
sprawdzi stan strony we Framerze (tylko odczyt), zaktualizuje statusy i poda listę.
Albo otwórz ten plik — **Podsumowanie** i **Do zrobienia** są na górze.

**Legenda:** ✅ spełnione · 🟡 częściowo / do dokończenia · ⬜ nie zaczęte · ❓ niesprawdzone — trzeba zajrzeć do Framera

## Podsumowanie (stan: 2026-12-22, ED Official, sprawdzone we Framerze tylko do odczytu)

| ✅ Spełnione | 🟡 Częściowo | ⬜ Nie zaczęte | ❓ Do sprawdzenia | Razem |
|---|---|---|---|---|
| 10 | 9 | 1 | 1 | 21 |

> Sprawdzony układ warstw i ustawienia, nie wygląd w podglądzie. Lista warunków pochodzi ze screena z 2026-11-15;
> 22.12 nie dało się otworzyć strony Notion, żeby sprawdzić, czy coś się zmieniło.

### Do zrobienia

1. Social Image (#17); favicon gotowy 2026-12-25.
2. Tytuły i opisy podstron (#16).
3. Hover na wszystkich przyciskach (#12): menu, „View selected works” i „Back to top” już mają (28.12).
4. Teksty: opisy prac, bio (#3).
5. Na koniec porządki w warstwach: znaczniki (#5, #19), wrappery (#6), kolory (#10), stopka jako komponent (#11), nazwy (#18).
6. Test szerokości 1920 → 390 (#7).

## Wymagania

### Temat projektu i zawartość strony

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 1 | Wybierz dowolny temat projektu, który ma sens. Może to być działający biznes twój lub twoich znajomych, własne portfolio, lub wymyślony przez ciebie projekt nieistniejącej inicjatywy (jak wszystkie nasze pliki robocze). | ✅ | Prawdziwa klientka — oficjalna strona artystki (`brief.md`) | — |
| 2 | Zgromadź content wizualny. Jeśli takowego nie posiadasz, polecamy korzystać z narzędzi AI – Midjourney bądź ChatGPT 4o. | ✅ | 2026-12-22: zdjęcia i okładki w CMS, rysunki prac, zdjęcia Ewy | Uzupełniać galerie (10 widocznych prac bez galerii) - nie blokuje |
| 3 | Zredaguj teksty do strony. | 🟡 | 2026-12-22: Home i About mają teksty | Opisy prac puste w Official, brak Short text w 4 pracach, bio do akceptacji Ewy |
| 4 | Zaprojektuj minimum stronę główną i jedną dodatkową podstronę, którą zalinkuj. (Podstron może być więcej). | ✅ | 2026-12-22: `/work`, `/about`, `/work/:slug`, linki w menu | - |

### Design zgodny z dobrymi praktykami

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 5 | Strona oparta jest na strukturze: Header, Main, Section, Footer. | 🟡 | 2026-12-22: `main` i `section` na Work, About i stronie pracy | Home bez `main`; górny pasek w szablonie bez `header`, stopka bez `footer` |
| 6 | Sekcje zawierają Wrappery z Max Width, które ograniczają skalowanie contentu na szerokim viewporcie. | 🟡 | 2026-12-22: wrappery 1600 px na stronie pracy; Home, Work i About mają max width na sekcjach | Przenieść max width na wrappery (Home: minimum zmian) |
| 7 | Strona jest w pełni responsywna, przetestowana na rozdzielczości od 1920px do 390px. | ❓ | 3 breakpointy; test szerokości nie był robiony | Test 1920 / 1440 / 1200 / 810 / 390 w podglądzie |
| 8 | Strona zawiera conajmniej 3 breakpointy. | ✅ | Desktop 1200 · Tablet 810 · Phone 390 (`framer-map.md`) | Nowe podstrony też z 3 breakpointami |
| 9 | Utworzone są responsywne style tekstowe, pod które podpięte są warstwy tekstowe. | ✅ | ED Official: 8 stylów z rozmiarami D / T / P, wszystkie teksty podpięte (21.12, `design-system.md`) | Nowe teksty tylko z tych 8 stylów |
| 10 | Utworzone są style kolorystyczne, pod które podpięte są warstwy wykorzystujące kolor. | 🟡 | 2026-12-22: są style kolorów, większość podpięta | Kolory wpisane ręcznie, m.in. białe teksty na Home i tło Locations |
| 11 | Projekt musi zawierać komponenty – top-bar i footer, ujęte w Layout template. Więcej komponentów jest mile widziane. | 🟡 | 2026-12-22: szablon Navi-Footer na wszystkich stronach; górny pasek jest komponentem | Stopka jest ramką w szablonie, nie komponentem - zamienić |

### Efekty i animacje

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 12 | Wszystkie przyciski mają mikrointerakcję na hover. | 🟡 | 2026-12-22: hover mają Explore Works, Go Back, kopiowanie maila | 2026-12-28: menu, View selected works i Back to top mają już hover; pozostałe przyciski do przejrzenia |
| 13 | Zastosuj przynajmniej jedną animację typu Appear. | ✅ | 14 × Appear na Home Desktop (`framer-map.md`) | — |
| 14 | Zastosuj przynajmniej jedną animację typu Scroll Animate lub Scroll Transform. | ✅ | 14 × Scroll Transform + triggery scrolla na Home | — |
| 15 | Więcej animacji mile widziane. Tylko nie przedawkuj. | ✅ | Efekty scrolla w Projects, nav zmieniający wariant, footer reveal | Opcjonalne — nie dokładać na siłę |

### Ustawienia strony, dostępność i SEO

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 16 | Strona ma wypełnione pole Title i Description w Settings. | 🟡 | 2026-12-22: tytuł i opis całej strony są | Work, About i strona pracy bez własnego tytułu i opisu |
| 17 | Dodana jest favikona i Social Image. | ⬜ | 2026-12-22: brak obu; 2026-12-25: favicon 6b-12 wgrany (jasny i ciemny), Social Image dalej brak | Przygotować Social Image |
| 18 | Warstwy są ponazywane. | 🟡 | 2026-12-22: większość nazwana | Kilkanaście ramek bez nazwy albo „Image”, „Section 2” (Home, Work, About) |
| 19 | Ustawione są znaczniki elementów header, nav, main, section, footer. | 🟡 | 2026-12-22: zob. #5 | Home: `main` i `section`; szablon: `header` / `nav`, `footer` |
| 20 | Wszystkie obrazy mają swój alt-text. | ✅ | 2026-12-22: wszystkie zdjęcia w CMS Works i zdjęcie Ewy | Nowe zdjęcia z opisem; ikony i kreski dekoracyjne bez opisu |
| 21 | Wszystkie elementy linkujące bez etykiety tekstowej mają swój aria-label. | ✅ | 2026-12-22: logo, mapy i kopiowanie maila mają etykiety; brak linków bez etykiety | Ikony Instagram / Facebook mają etykiety, ale nie mają jeszcze linków |

## Zasady aktualizacji

- Status zmieniaj tylko po **sprawdzeniu** (Framer, pliki w repo), nie z pamięci.
- Przy zmianie statusu dopisz datę w kolumnie „Dowód”, np. „✅ 2026-11-20 — favicon ustawiony”,
  i przelicz **Podsumowanie** (zmień też datę „stan:”).
- Punkty wymagające pracy na stronie są też w `docs/backlog.md` z dopiskiem **[KLIKA]**.
- Zaliczenie ma pierwszeństwo przy planowaniu: punkty ⬜ / 🟡 z tej listy to warunek oddania.
