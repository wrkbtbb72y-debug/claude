# Zasady treści

## Język

- ✅ **Ustalone (2026-11-14):** projekt powstaje **najpierw po angielsku**; wersja **polska**
  dochodzi pod koniec prac jako druga wersja językowa z przełącznikiem (lokalizacja Framera).
- Na tym etapie piszemy i redagujemy copy po angielsku. Teksty polskie zbieramy w `content/`
  (`description_pl`, `bio.md`), ale nie wstawiamy ich na stronę przed etapem PL.
- Tytuły prac: oryginalny polski tytuł jest nadrzędny (np. „Słoneczny Stwór”); w wersji EN
  pokazujemy tytuł angielski, a polski oryginał jako podtytuł/w opisie — _do potwierdzenia
  w projekcie_.
- Nazwy w menu są robocze, po angielsku: Work · Exhibitions · Film / Performance ·
  Publications / Press · About · Contact. („Where to see” usunięte 2026-11-20 — mapa w Exhibitions.)

## Ton

- Uważny, poetycki, konkretny. Krótkie zdania. Zero marketingowego żargonu
  („innowacyjny”, „unikalny”, „pasja”).
- Głos artystki w 1. osobie w sekcji About („My Journey”); opisy prac — rzeczowo, w 3. osobie
  lub bezosobowo. _Potwierdzić z artystką._

## Długość tekstów na stronie pracy (2026-12-28, 🟡 propozycja)

- **Description:** do ok. 420 znaków ze spacjami, najwyżej 2 akapity (wzór: Solar Creature). Bez minimum.
- **Short text:** jedno lub dwa krótkie zdania, do ok. 115 znaków.
- Opis nie powtarza tego, co mówi Short text na tej samej stronie.

## Typografia w tekstach

- Cudzysłowy: EN “…” ‘…’, PL „…” ‚…’. Apostrof: ’ (nie ').
- Zakresy lat: półpauza bez spacji — 2019–2021. Myślnik w zdaniu: spacja – spacja (PL) / em dash — (EN).
- Wielkie litery w tytułach EN: Title Case tylko dla nazw sekcji; tytuły prac w oryginalnej pisowni.

## Nazewnictwo prac (spójne z `content/works.csv`)

- Wystawa „Żywiciało” (Orońsko 2024): w tekstach angielskich zawsze **Nourbody** (Piotr, 2026-12-28). Adresów linków nie zmieniać.
- **Kropemann** to oficjalna nazwa pracy, po polsku i po angielsku (Piotr, 2026-12-29). Nie pisać Kroppemaan ani Kroppemann; wyjątek: cytat ze źródła.
- `title_pl` — tytuł oryginalny (nadrzędny), `title_en` — tłumaczenie.
- `slug` — z tytułu oryginalnego, bez polskich znaków, kebab-case: `sloneczny-stwor`.
- Kategoria — dokładnie jedna z 4 z sekcji Practice:
  `Land Art & Happenings` · `Sculpture` · `Drawing & stop-motion` · `Sound`.

## Alt-teksty (obowiązkowe)

Wzór: **[Tytuł], [rok] — [co widać / materiał / kontekst].** Max ~125 znaków.

- ✅ „Słoneczny Stwór — postać ze słomy z twarzą słońca na tle drzew”
- ✅ „Herd (Dziki) — rzeźby dzików z patyków ustawione w lesie”
- ❌ „zdjęcie”, „IMG_2034”, „rzeźba”

Zdjęcia czysto dekoracyjne (tekstury, tła) — alt pusty, ale świadomie.

## Zdjęcia na liście prac (/prace, widok List)

- **Maksymalnie 3 zdjęcia w wierszu** (zasada Piotra, 2026-12-10): okładka (Cover image) + 2 pierwsze zdjęcia z pola Gallery. Limit ustawiony we Framerze (Repeat Gallery, limit 2), więc dalsze zdjęcia z galerii są tylko na stronie projektu. **Wyjątek (2026-12-11): pierwszy wiersz listy** ma okładkę + 1 szerokie zdjęcie (1. z Gallery, szerokość 2 kafelków + gap).
- Które zdjęcia trafią na listę, decyduje **kolejność w Gallery** - ważne kadry dawaj na pozycje 1-2.

## Autorzy zdjęć

Każde zdjęcie pracy ma podanego autora (`photo_credit` w `works.csv`), np. „fot. Kaja Tarłowska”.
Na stronie projektu — pod galerią lub w metadanych pracy. Brak autora → pytamy, nie zgadujemy.

## Fakty

Nie wymyślamy dat, materiałów, wymiarów, miejsc, nagród, wystaw. Brak danych → `TODO`
w `content/` i pytanie do Piotra/artystki.

## Lokalizacja pracy (pole CMS Location, 2026-12-15)
Zapis „miejscowość, KOD” - dwuliterowy kod kraju ISO wielkimi literami (PL, DE, FR, SK, HU, AM). Wyjątek: „Private Collection” bez kodu. Bez nazw instytucji (np. samo „Warsaw, PL”, nie „ASP, Warsaw”).
