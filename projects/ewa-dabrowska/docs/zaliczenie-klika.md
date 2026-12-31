# Zaliczenie kursu KLIKA — lista wymagań

> Ta strona jest jednocześnie **projektem końcowym kursu KLIKA**. Żeby dostać zaliczenie,
> muszą być spełnione **wszystkie** poniższe punkty („Upewnij się, że projekt końcowy spełnia
> wszystkie poniższe założenia”).
>
> - **Wytyczne (źródło):** https://woolen-bit-4cb.notion.site/Projekt-ko-cowy-1d9dbf94db1080b68090ec7b99369b7a
>   — przepisane dosłownie ze screena strony (2026-11-15). Jeśli wytyczne się zmienią, zaktualizuj ten plik.
> - **Termin:** cel Piotra - strona gotowa do publikacji i wysłania na zaliczenie **do 31.12.2026** (2026-12-19). Oficjalnie (portal, sprawdzone 2026-12-31): **31.12 do 23:59**, żeby mieć szansę na wyróżnienie na webinarze 6.01; sam certyfikat bez ostatecznego terminu, najbliższe wydania 15.01, 15.03, 15.05.
> - **Sposób oddania:** nowy post w https://portal.klika.digital/c/zadanie-koncowe, tytuł „Nazwa marki - w kilku słowach, o czym jest strona”, w treści link do wdrożenia i link do remixu (Framer: File → Copy Remix Link), okładka mile widziana. Instruktor odpisuje listą ✔/❌, poprawki wysyła się w komentarzu z nowym remixem. Portal działa zalogowany w Chrome Piotra, nie w przeglądarce wbudowanej.
> - **Szkic posta:** `docs/post-zaliczenie.md`.

## Jak sprawdzić, co zostało

Napisz do Claude: **„Co mi zostało do zaliczenia KLIKA?”** — Claude przeczyta ten plik,
sprawdzi stan strony we Framerze (tylko odczyt), zaktualizuje statusy i poda listę.
Albo otwórz ten plik — **Podsumowanie** i **Do zrobienia** są na górze.

**Legenda:** ✅ spełnione · 🟡 częściowo / do dokończenia · ⬜ nie zaczęte · ❓ niesprawdzone — trzeba zajrzeć do Framera

## Podsumowanie (stan: 2026-12-31, ED Official, sprawdzone we Framerze tylko do odczytu + test szerokości na żywej stronie)

| ✅ Spełnione | 🟡 Częściowo | ⬜ Nie zaczęte | ❓ Do sprawdzenia | Razem |
|---|---|---|---|---|
| 20 | 1 | 0 | 0 | 21 |

> Sprawdzony układ warstw i ustawienia, nie wygląd w podglądzie. Lista warunków pochodzi ze screena z 2026-11-15;
> 22.12 nie dało się otworzyć strony Notion, żeby sprawdzić, czy coś się zmieniło.

### Do zrobienia

1. Obejrzeć w Preview: stopka, pasek nad stopką, Contact, Back to top, hover przycisków, menu telefonu (31.12 niesprawdzone w Preview).
2. Opublikowane 31.12 o 14:03; Contact, Back to top, pasek i Locations sprawdzone na żywo na 1200 px.
3. Oddanie: post na portalu do 31.12, 23:59 (szczegóły wyżej), wysyła Piotr.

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
| 5 | Strona oparta jest na strukturze: Header, Main, Section, Footer. | ✅ | 2026-12-31: header (Navi Top), `main`, `section`, footer (Site Footer) na wszystkich stronach | - |
| 6 | Sekcje zawierają Wrappery z Max Width, które ograniczają skalowanie contentu na szerokim viewporcie. | ✅ | 2026-12-31: wrapper 1600 px także w Work intro section `qAQdiN2pn` i w stopce | - |
| 7 | Strona jest w pełni responsywna, przetestowana na rozdzielczości od 1920px do 390px. | ✅ | 2026-12-31: automatyczny test na żywej wersji z 30.12: Home, Work, About w 12 szerokościach, strona Kropemann w 8, od 1920 do 390 px, bez przewijania w bok | Wyglądu nie oceniano; po publikacji obejrzeć na komputerze i iPhonie (Safari niesprawdzone) |
| 8 | Strona zawiera conajmniej 3 breakpointy. | ✅ | Desktop 1200 · Tablet 810 · Phone 390 (`framer-map.md`) | Nowe podstrony też z 3 breakpointami |
| 9 | Utworzone są responsywne style tekstowe, pod które podpięte są warstwy tekstowe. | ✅ | ED Official: 8 stylów z rozmiarami D / T / P, wszystkie teksty podpięte (21.12, `design-system.md`) | Nowe teksty tylko z tych 8 stylów |
| 10 | Utworzone są style kolorystyczne, pod które podpięte są warstwy wykorzystujące kolor. | 🟡 | 2026-12-31: większość pod stylami, biel w komponentach = Paper | Ręcznie: tło Locations, kafelki Locations, linie Practice (nowe style nie działały w Preview, cofnięte), gradienty, rysunki SVG |
| 11 | Projekt musi zawierać komponenty – top-bar i footer, ujęte w Layout template. Więcej komponentów jest mile widziane. | ✅ | 2026-12-31: pasek `kXt1_NbzS` i stopka „Site Footer” `pMQ_N0CpX` w szablonie Navi-Footer | - |

### Efekty i animacje

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 12 | Wszystkie przyciski mają mikrointerakcję na hover. | ✅ | 2026-12-31: przyciski uporządkowane w komponenty z hoverem (wątek o przyciskach), ikony social w stopce też | Obejrzeć hover w Preview |
| 13 | Zastosuj przynajmniej jedną animację typu Appear. | ✅ | 14 × Appear na Home Desktop (`framer-map.md`) | — |
| 14 | Zastosuj przynajmniej jedną animację typu Scroll Animate lub Scroll Transform. | ✅ | 14 × Scroll Transform + triggery scrolla na Home | — |
| 15 | Więcej animacji mile widziane. Tylko nie przedawkuj. | ✅ | Efekty scrolla w Projects, nav zmieniający wariant, footer reveal | Opcjonalne — nie dokładać na siłę |

### Ustawienia strony, dostępność i SEO

| # | Wymaganie (dosłownie) | Stan | Dowód / gdzie to jest | Co jeszcze zrobić |
|---|---|---|---|---|
| 16 | Strona ma wypełnione pole Title i Description w Settings. | ✅ | 2026-12-31: tytuł i opis całej strony są, strona pracy ma własne z CMS | Zalecane: własny tytuł i opis Work i About. Na żywo strona Kropemann miała opis ogólny, sprawdzić po publikacji |
| 17 | Dodana jest favikona i Social Image. | ✅ | 2026-12-22: brak obu; 2026-12-25: favicon 6b-12 wgrany (jasny i ciemny), Social Image dalej brak; 2026-12-30: Social Image wgrany (złota twarz) | Pojawi się po publikacji |
| 18 | Warstwy są ponazywane. | ✅ | 2026-12-31: strony, komponenty i szablony nazwane po angielsku (decisions.md) | Bez nazw tylko pojedyncze kreski w rysunkach i pola tekstowe |
| 19 | Ustawione są znaczniki elementów header, nav, main, section, footer. | ✅ | 2026-12-31: `header` i `nav` w Navi Top, `nav` w Mobile Menu, `footer` w Site Footer | - |
| 20 | Wszystkie obrazy mają swój alt-text. | ✅ | 2026-12-22: wszystkie zdjęcia w CMS Works i zdjęcie Ewy | Nowe zdjęcia z opisem; ikony i kreski dekoracyjne bez opisu |
| 21 | Wszystkie elementy linkujące bez etykiety tekstowej mają swój aria-label. | ✅ | 2026-12-22: logo, mapy i kopiowanie maila mają etykiety; brak linków bez etykiety | Ikony Instagram / Facebook mają etykiety i linki (30.12) |

## Lista sprawdzająca instruktora (Kamil Leśniak) - stosować przy każdej zmianie

Źródło: jego pierwszy komentarz pod https://portal.klika.digital/c/zadanie-koncowe/surplus-magazine (23 czerwca), przepisany 2026-12-31 na prośbę Piotra. Tę samą listę wkleja pod innymi projektami. Stan Ewy: ED Official i żywa strona, 2026-12-31, tylko odczyt, **18 z 21** (ocena Claude). Nic nie poprawiano.

| Warunek (dosłownie) | Ewa | Uwagi |
|---|---|---|
| Content wizualny i tekstowy dobrany odpowiednio do tematyki projektu. | ✔ | |
| Projekt posiada przynajmniej jedną dodatkową podstronę | ✔ | |
| Poprawna struktura: header / main / section / footer. | ✔ | żadna sekcja nie leży poza main |
| Sekcje mają wrappery z max-width. | ✔ | |
| Prawidłowa struktura semantyczna (H1, H2, p, itd.). | ❌ | H1 na Home tylko „Land-Art” (`tzLoNX_Bq`), „& Sculpture” (`vpPlstIgh`) to p. Nagłówki bez treści pod spodem: External Link `L7BjRWJ99` (tytuły Press, „See on map”), Project Link `gJBLC1LKu`, Footer Bar `sFTQG3eDi`, Row Hover `j4dMI19VL` / `DIYty73hC` |
| Pełna responsywność 1920 → 390 px. | ✔ | 11 szerokości bez przewijania w bok; iPhone / Safari niesprawdzone |
| Zaaplikowane responsywne style tekstowe. | ✔ | każdy tekst ma styl |
| Zaaplikowane style kolorystyczne. | ❌ | 54 teksty bez nadpisanego koloru: Tab 24, Press Item 9, Site Footer 7, Home 6, strona pracy 2, Location 2, External Link 2, Location Tile 1, Work Tile 1. Poza paletą: Locations `rgb(240,240,240)`, Location Tile biel 95 %, biel w stylu Serif XXL, gradient na About |
| Komponenty top-bar i footer w Layout template. | ✔ | |
| Mikrointerakcje na hover dla buttonów. | ✔ | warianty hover w komponentach |
| Min. 1 animacja Appear. | ✔ | |
| Min. 1 animacja Scroll Animate / Scroll Transform. | ✔ | |
| Dodatkowe animacje. | ✔ | |
| Uzupełnione Title + Description. | ❌ | Work i About dziedziczą ogólne; „Mr and Mrs Sponge” bez Short text, więc bez opisu |
| Dodana favicon + social image. | ✔ | |
| Warstwy sensownie nazwane. | ✔ | |
| Poprawne znaczniki: header/nav/main/section/footer. | ✔ | |
| Wszystkie obrazy mają alt-text. | ✔ | bez opisu tylko ozdobne kreski i ikony |
| Linki bez tekstu mają zaaplikowany aria-label. | ✔ | ryzyko: Copy Clipboard ma etykietę na ramce, wewnętrzny button pustą |
| Content nie jest blokowany przed interakcją przez inne elementy | ✔ | test automatyczny linków, 1920 / 1200 / 390 |
| Warstwy tekstowe jeśli nie są ozdobnikami, są prawdziwym tekstem, nie płaskim obrazem | ✔ | |

**Nowe względem 21 warunków wyżej:** semantyka nagłówków, content nieblokowany, prawdziwy tekst.

**Jak Kamil ocenia:**
- H1 jest jeden i pierwszy, sekcje H2, podtytuły H3. Tekst bez treści pod spodem nie jest nagłówkiem.
- Kolor tekstu nadpisuje się na każdej warstwie, nawet gdy zgadza się ze stylem tekstowym. Kolory spoza palety: zaznacz breakpoint, lista kolorów jest na dole prawego panelu.
- Każda podstrona ma własny tytuł. Akapity mają max-width (ok. 10 słów w linii, 600-800 px przy 16 px).
- Listy elementów jako stack z wysokością Fit. Linki w menu telefonu na Fill, nie Fit.
- Punkty z ❌ poprawia się i wkleja nowy remix w komentarzu.

**Poza listą (31.12):** strona próbna `/robocza-pasek-telefon` jest publiczna i trafi do remixu; brak własnej strony 404 na żywo.

## Zasady aktualizacji

- Status zmieniaj tylko po **sprawdzeniu** (Framer, pliki w repo), nie z pamięci.
- Przy zmianie statusu dopisz datę w kolumnie „Dowód”, np. „✅ 2026-11-20 — favicon ustawiony”,
  i przelicz **Podsumowanie** (zmień też datę „stan:”).
- Punkty wymagające pracy na stronie są też w `docs/backlog.md` z dopiskiem **[KLIKA]**.
- Zaliczenie ma pierwszeństwo przy planowaniu: punkty ⬜ / 🟡 z tej listy to warunek oddania.
