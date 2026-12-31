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

## Podsumowanie (stan: 2026-12-31, ED Official, sprawdzone we Framerze tylko do odczytu + test szerokości na żywej stronie)

| ✅ Spełnione | 🟡 Częściowo | ⬜ Nie zaczęte | ❓ Do sprawdzenia | Razem |
|---|---|---|---|---|
| 14 | 7 | 0 | 0 | 21 |

> Sprawdzony układ warstw i ustawienia, nie wygląd w podglądzie. Lista warunków pochodzi ze screena z 2026-11-15;
> 22.12 nie dało się otworzyć strony Notion, żeby sprawdzić, czy coś się zmieniło.

### Do zrobienia

1. Znaczniki: górny pasek (`header` / `nav`) i stopka (`footer`) w szablonie Navi-Footer (#5, #19).
2. Stopka `Ov5Codofq` jako komponent (#11).
3. Wrapper z max width: Work, `Intro section` `S26bLNKJM`, oraz `footer-top` i `footer-bottom [B]` w stopce (#6).
4. Kolory ręczne pod style (#10).
5. Hover na ikonach social w stopce i przegląd reszty (#12), wątek o przyciskach.
6. Nazwy warstw (#18), osobny wątek 31.12.
7. Na koniec: publikacja (tylko na polecenie Piotra; na żywo wersja z 30.12, 22:32) i oddanie. Sposób i godzina oddania nieznane, sprawdza Piotr.

Nie blokuje: akceptacja tekstów przez Ewę, własne tytuły i opisy Work i About, mail w stopce (e.dabrowska@mail.com).

## Wymagania

### Temat projektu i zawartość strony

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 1 | Wybierz dowolny temat projektu, który ma sens. Może to być działający biznes twój lub twoich znajomych, własne portfolio, lub wymyślony przez ciebie projekt nieistniejącej inicjatywy (jak wszystkie nasze pliki robocze). | ✅ | Prawdziwa klientka — oficjalna strona artystki (`brief.md`) | — |
| 2 | Zgromadź content wizualny. Jeśli takowego nie posiadasz, polecamy korzystać z narzędzi AI – Midjourney bądź ChatGPT 4o. | ✅ | 2026-12-22: zdjęcia i okładki w CMS, rysunki prac, zdjęcia Ewy | Uzupełniać galerie (10 widocznych prac bez galerii) - nie blokuje |
| 3 | Zredaguj teksty do strony. | ✅ | 2026-12-31: teksty są na wszystkich stronach i w CMS | Nie blokuje: akceptacja Ewy; brak Short text w Girl with a Bun i Mr and Mrs Sponge |
| 4 | Zaprojektuj minimum stronę główną i jedną dodatkową podstronę, którą zalinkuj. (Podstron może być więcej). | ✅ | 2026-12-22: `/work`, `/about`, `/work/:slug`, linki w menu | - |

### Design zgodny z dobrymi praktykami

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 5 | Strona oparta jest na strukturze: Header, Main, Section, Footer. | 🟡 | 2026-12-31: `main` i `section` na Home, Work, About i stronie pracy | Górny pasek bez `header` / `nav`, stopka bez `footer` (szablon) |
| 6 | Sekcje zawierają Wrappery z Max Width, które ograniczają skalowanie contentu na szerokim viewporcie. | 🟡 | 2026-12-31: wrappery na Home, About, stronie pracy i w Locations | Max width na sekcji: Work Intro section oraz obie części stopki |
| 7 | Strona jest w pełni responsywna, przetestowana na rozdzielczości od 1920px do 390px. | ✅ | 2026-12-31: automatyczny test na żywej wersji z 30.12: Home, Work, About w 12 szerokościach, strona Kropemann w 8, od 1920 do 390 px, bez przewijania w bok | Wyglądu nie oceniano; po publikacji obejrzeć na komputerze i iPhonie (Safari niesprawdzone) |
| 8 | Strona zawiera conajmniej 3 breakpointy. | ✅ | Desktop 1200 · Tablet 810 · Phone 390 (`framer-map.md`) | Nowe podstrony też z 3 breakpointami |
| 9 | Utworzone są responsywne style tekstowe, pod które podpięte są warstwy tekstowe. | ✅ | ED Official: 8 stylów z rozmiarami D / T / P, wszystkie teksty podpięte (21.12, `design-system.md`) | Nowe teksty tylko z tych 8 stylów |
| 10 | Utworzone są style kolorystyczne, pod które podpięte są warstwy wykorzystujące kolor. | 🟡 | 2026-12-31: większość podpięta | Ręcznie: tło Locations `sB2PiVwIF` i `Zpxg5FjrB`, linie `practice-row` na Home, biel w 11 komponentach (m.in. menu telefonu, hover listy, Grid/List) |
| 11 | Projekt musi zawierać komponenty – top-bar i footer, ujęte w Layout template. Więcej komponentów jest mile widziane. | 🟡 | 2026-12-31: pasek jest komponentem `kXt1_NbzS`, szablon na wszystkich stronach | Stopka `Ov5Codofq` jest ramką w szablonie, zamienić na komponent |

### Efekty i animacje

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 12 | Wszystkie przyciski mają mikrointerakcję na hover. | 🟡 | 2026-12-31: hover mają menu, linki ze strzałką, Grid/List, kopiowanie maila, Back to top, ikony social na Home | Ikony social w stopce (`Ql98d2pri`, `vLnP2vZwM`) bez hovera; resztę sprawdza wątek o przyciskach |
| 13 | Zastosuj przynajmniej jedną animację typu Appear. | ✅ | 14 × Appear na Home Desktop (`framer-map.md`) | — |
| 14 | Zastosuj przynajmniej jedną animację typu Scroll Animate lub Scroll Transform. | ✅ | 14 × Scroll Transform + triggery scrolla na Home | — |
| 15 | Więcej animacji mile widziane. Tylko nie przedawkuj. | ✅ | Efekty scrolla w Projects, nav zmieniający wariant, footer reveal | Opcjonalne — nie dokładać na siłę |

### Ustawienia strony, dostępność i SEO

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 16 | Strona ma wypełnione pole Title i Description w Settings. | ✅ | 2026-12-31: tytuł i opis całej strony są, strona pracy ma własne z CMS | Zalecane: własny tytuł i opis Work i About. Na żywo strona Kropemann miała opis ogólny, sprawdzić po publikacji |
| 17 | Dodana jest favikona i Social Image. | ✅ | 2026-12-22: brak obu; 2026-12-25: favicon 6b-12 wgrany (jasny i ciemny), Social Image dalej brak; 2026-12-30: Social Image wgrany (złota twarz) | Pojawi się po publikacji |
| 18 | Warstwy są ponazywane. | 🟡 | 2026-12-31: na stronach prawie wszystkie nazwane (Work: 1 ukryta bez nazwy) | Kilka ramek bez nazwy w komponentach (Footer Bar, hover ostateczny); osobny wątek 31.12 |
| 19 | Ustawione są znaczniki elementów header, nav, main, section, footer. | 🟡 | 2026-12-31: zob. #5 | Szablon: `header` / `nav`, `footer` |
| 20 | Wszystkie obrazy mają swój alt-text. | ✅ | 2026-12-22: wszystkie zdjęcia w CMS Works i zdjęcie Ewy | Nowe zdjęcia z opisem; ikony i kreski dekoracyjne bez opisu |
| 21 | Wszystkie elementy linkujące bez etykiety tekstowej mają swój aria-label. | ✅ | 2026-12-22: logo, mapy i kopiowanie maila mają etykiety; brak linków bez etykiety | Ikony Instagram / Facebook mają etykiety i linki (30.12) |

## Zasady aktualizacji

- Status zmieniaj tylko po **sprawdzeniu** (Framer, pliki w repo), nie z pamięci.
- Przy zmianie statusu dopisz datę w kolumnie „Dowód”, np. „✅ 2026-11-20 — favicon ustawiony”,
  i przelicz **Podsumowanie** (zmień też datę „stan:”).
- Punkty wymagające pracy na stronie są też w `docs/backlog.md` z dopiskiem **[KLIKA]**.
- Zaliczenie ma pierwszeństwo przy planowaniu: punkty ⬜ / 🟡 z tej listy to warunek oddania.
