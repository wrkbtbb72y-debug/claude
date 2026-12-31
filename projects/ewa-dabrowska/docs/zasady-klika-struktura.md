# Zasady kursu Klika: struktura strony i koncept wrappera

Źródło: notatki kursu Klika (moduł 2, rozdz. 3, lekcja 3.03 „Budowa sekcji i koncept wrappera”;
moduł 3, rozdz. 5 CMS, lekcje o Detail Page). Schemat z lekcji: `img/klika-schemat-wrapper.jpg`.
Obowiązuje przy budowie każdej strony w ED Official, w tym strony projektu (CMS) `/projects/:slug`.

![Schemat: struktura strony i sekcja z wrapperem](img/klika-schemat-wrapper.jpg)

## Struktura warstw (zawsze)

```
Desktop (breakpoint, stack pionowy)
├─ nav            (tag nav)
├─ main           (tag main) stack pionowy, Fill × Fit, gap 0, BEZ paddingu - tylko ramka
│  ├─ section     (pierwsza może mieć tag header) Fill, stack, paddingi boczne D 40 / T 24 / P 16
│  │  ├─ [tło / dekoracja / zdjęcie tła - absolute 0/0/0/0, rodzeństwo wrappera]
│  │  └─ wrapper  Fill × Fit, max width (np. 1200-1400), treść informacyjna
│  ├─ section ...
└─ footer         (tag footer)
```

- **Wrażeniowe w sekcji, informacyjne we wrapperze**: sekcja niesie tło i ozdoby (pełna szerokość),
  wrapper trzyma teksty, zdjęcia i fakty.
- Margines treści od krawędzi ekranu = padding sekcji (nie wrappera, nie main).
- Max width ustawia się wrapperowi, nie pojedynczemu zdjęciu czy tekstowi.
- Łamanie tekstu wynika z szerokości wrappera, nie z twardego entera.
- Tagi: Properties → Accessibility → Tag (nav / main / header / section / footer).
- Warstwy i sekcje nazywać opisowo (np. „hero”, „details”, „gallery”, „wrapper”).
- Nagłówki: jeden H1 na stronę, bez przeskoków poziomów; ozdobne teksty jako P.

## Nazwy warstw (Piotr, 2026-12-31)

- Po angielsku, jak najkrócej, terminy z kursu (main, section, wrapper, trigger, anchor). Bez opisów w nawiasach i bez dopisków, co warstwa robi.
- **Warstwy:** małe litery i spacje („hero section”, „photo wrapper”). **Komponenty i warianty:** Wielkie Litery („Work Tile”, „Default”). Breakpointy zostają (Desktop, Tablet, Phone).
- „sticky” w nazwie tylko, gdy warstwa naprawdę się przykleja.
- Scroll Section tylko tam, gdzie używa go efekt albo link; nazwa z łącznikami.

## Nazwy triggerów i anchorów (Piotr, 2026-12-28: „ujednolić teraz”)

Zawsze po angielsku i małymi literami, na każdej stronie ED Official.

- **`trigger …`**: niewidoczny frame, którego położenie i wysokość sterują animacją innej warstwy (kurs: moduł 2, lekcja 7.08; moduł 3, lekcja 3.03). Np. „trigger gallery start”. Scroll Section tak samo z łącznikami: `trigger-gallery-start`.
- **`trigger group …`**: stack lub frame z kilkoma triggerami. **`trigger holder …`**: pomocniczy frame, który tylko trzyma trigger w miejscu.
- **`anchor …`**: cel linku. Np. „anchor contact”. Jego Scroll Section to adres (`contact`), więc nie zmieniać go bez poprawienia linków.
- Prawdziwe sekcje zachowują swoje nazwy i Scroll Section, nawet jeśli sterują animacją.
- Nie używać: „kotwica”, „znacznik”, „marker”, „range”, „zaczep”.

## Strona CMS (Detail Page)

- Tworzenie: Pages → + → New CMS Page → kolekcja → Detail. Adres = slug.
- Szablon ma tę samą strukturę section → wrapper; elementy w środku na Fill.
- H1 = tytuł pracy.
- Puste pola ukrywać warunkiem widoczności „is set” (np. brak galerii, filmu, linku).
- Link powrotu do listy prac.
- Cała karta na liście linkuje do `/projects/:slug`.
- Poprzednia / następna praca jako automatyczne linki z CMS; „inne prace”: ta sama kolekcja, Limit, Start at.
- Spójne nazwy warstw i pól kolekcji; etykiety neutralne.

## Audyt ED Official (2026-12-19, tylko odczyt, nic nie zmienione)

Zgodne wszędzie: `main` bez paddingu, gap 0, Fit; paddingi sekcji 40 / 24 / 16 na Desktop / Tablet / Phone.
Strona projektu `/projects/:slug` pominięta (buduje ją osobny wątek).

| Strona | Niezgodność | Propozycja (czeka na zgodę Piotra) |
|---|---|---|
| Szablon Navi-Footer | ramka „Footer” bez tagu `footer` | dodać tag `footer` |
| Home `/` | „Main” `s4sW0h3St` bez tagu `main`; sekcje (Hero, Explore bar, Projects, footer-reveal-wrap) bez tagu `section` | dodać tagi (bez zmian układu) |
| Home | dwa H1: „Land-Art” `tzLoNX_Bq` i „& Sculpture” `vpPlstIgh` | „& Sculpture” → P z tym samym wyglądem (albo jeden H1 z dwiema liniami) |
| Home | max width na wrapperach, nie na sekcjach (Hero `m7co9cwAL`, About `cMqXr8Vbj`) | ✅ poprawione 2026-12-30 za zgodą Piotra |
| Projects `/projects` (teraz `/work`) - ✅ 21.12: H1 to napis `kmO2Y0n7v`, etykieta to P | brak H1 - „Projects” `pgBCekDg0` jest H2 | zmienić na H1 (wygląd bez zmian) |
| Projects | sekcje Intro-section i Projects mają max width 1680 na sobie, treść bez wrappera; sekcja „Projects” `Ka5q2LxFK` bez tagu `section` | max width przenieść na nowy „wrapper” w sekcji; tag `section` |
| Projects | wrapper w Locations `aYLp96gD_` bez nazwy | nazwać „wrapper” |
| About `/about` | nagłówki: H2 „About” nad H1, potem H4 (przeskok H2 → H4) | „About” → P (etykieta), H4 → H3 |
| About | Intro-section i Section 2 mają max width 1680 na sobie; „Intro kompozycja” i „Treść…” pełnią rolę wrappera bez max width | max width przenieść na te ramki i nazwać je „wrapper” |
| About | nazwy „Section 2”, „Section 3 (pusta, na później)” (ukryta, pusta) | nazwać opisowo (np. „bio”); pustą sekcję usunąć albo zostawić ukrytą |

### About `/about` - ponowne sprawdzenie (2026-12-22, tylko odczyt, nic nie zmienione)

Piotr chce przejrzeć tę stronę pod kątem zasad kursu, po dopracowaniu wyglądu (końcówka Media / Themes / Materials).

- **Zgodne:** tag `main` (bez paddingu, gap 0, Fit), tagi `section`, paddingi 40 / 24 / 16, jeden H1, wszystkie teksty na Desktop w stylach, alt-text zdjęcia Ewy, 3 breakpointy. Przeskoku H2 → H4 już nie ma.
- **Do poprawy, bez zmiany wyglądu:** max width 1680 siedzi na sekcjach `fNRC4CKvW` i `sO7OTbyM1` zamiast na wrapperach (`QA6Kweq5F`, `PptwEq4DA`); etykieta „About” `QsYIyes8a` jest H2 nad H1 (→ P); nazwa „Section 2” (→ „bio”); ukryta pusta sekcja `Nhg7RsXEU` do usunięcia; grafika `yW_kYintS` bez nazwy; brak własnego title i description; „Footer” w szablonie bez tagu `footer`.
- **Niesprawdzone:** szerokości od 1920 do 390 px, animacje w Preview, alt-text / ukrycie grafik liniowych.
