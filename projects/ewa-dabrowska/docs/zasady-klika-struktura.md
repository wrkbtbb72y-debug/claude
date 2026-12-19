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

## Strona CMS (Detail Page)

- Tworzenie: Pages → + → New CMS Page → kolekcja → Detail. Adres = slug.
- Szablon ma tę samą strukturę section → wrapper; elementy w środku na Fill.
- H1 = tytuł pracy.
- Puste pola ukrywać warunkiem widoczności „is set” (np. brak galerii, filmu, linku).
- Link powrotu do listy prac.
- Cała karta na liście linkuje do `/projects/:slug`.
- Poprzednia / następna praca jako automatyczne linki z CMS; „inne prace”: ta sama kolekcja, Limit, Start at.
- Spójne nazwy warstw i pól kolekcji; etykiety neutralne.
