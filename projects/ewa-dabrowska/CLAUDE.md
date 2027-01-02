# Ewa Dąbrowska — oficjalna strona artystki

Ten folder (`projects/ewa-dabrowska/`) jest **bazą wiedzy projektu** strony Ewy Dąbrowskiej
(land-art, rzeźba, rysunek i stop-motion, dźwięk). Sama strona (wygląd, layout, CMS) żyje we
**Framerze** — tutaj trzymamy wszystko, czego Framer nie pamięta: brief, ustalenia, system
projektowy, mapę projektu, treści, bazę prac i backlog.

Zasady wspólne dla wszystkich projektów (praca z Framerem, definition of done, utrzymanie
wiedzy) są w głównym `CLAUDE.md` repozytorium. **Ścieżki w tym pliku i w `docs/` / `content/`
są względem tego folderu** (np. `docs/brief.md` = `projects/ewa-dabrowska/docs/brief.md`).

- **Framer - oficjalny i roboczy** (ustalenie Piotra, 2026-12-12; nowy roboczy od 2027-01-01):
  - **ED Official** (oficjalny, „na porządnie”): https://framer.com/projects/ED-Official--1pgu05VffCG4txkvvbcD
    (project ID `1pgu05VffCG4txkvvbcD`; dawniej „Heavy Professionals”, ID węzłów w `docs/decisions.md` pod tą nazwą).
  - **ED nowy roboczy** (od 2027-01-01 tu robimy robocze zmiany i próby): https://framer.com/projects/ED-nowy-roboczy--iZU1nJWS9HImTmXLK83g
    (project ID `iZU1nJWS9HImTmXLK83g`). Ma te same ID stron, szablonu i kolekcji Works co ED Official, więc przed każdą zmianą sprawdź `api.tree.title`, żeby nie pomylić projektów.
  - **ED robocze** - poprzedni projekt roboczy, nie używać do nowych zmian (zostaje, nie usuwać): https://framer.com/projects/ED-robocze--gMKkn1ektXgFZXROgJCy
    (project ID `gMKkn1ektXgFZXROgJCy`; dawniej „Ewa Dąbrowska Official” - większość ID w `docs/framer-map.md` dotyczy tego projektu).
  - Jeśli Piotr nie powie, w którym projekcie pracujemy - zapytaj.
  - **Przenoszenie z roboczego do Official (zasada Piotra, 2026-12-12):** każdy przeniesiony preset tekstu („font”) trafia tymczasowo do folderu
    **fonty robocze** w Assets → Text Styles (`cMbWcaX_C`), a przeniesione komponenty do folderu w Assets → Components (np. „Projects”).
- **Figma „E.D. Web”** (makiety, logo, grafiki): https://www.figma.com/design/vsT7YlvsonKK7PozxBOnsw/E.D.-Web (file key `vsT7YlvsonKK7PozxBOnsw`). Strona „Work & About official” (`1020:524`): makiety `/work` (Grid) i `/about` na 1200 / 810 / 390, stan z 25.12. Strona „Strona Główna” (`1047:2310`): makiety Home na 1200 / 810 / 390 i sekcja About z home-test-a / b / c, stan z 27.12. Strona „Strona wybranego projektu” (`961:3`): na samej górze sekcja „AKTUALNE” `1096:632` z makietami strony projektu (robocza 4, „Solar Creature”) Desktop `1068:904`, Tablet `1068:1216`, Phone `1068:1528`, stan z 27.12; niżej starsze: makieta 1200 z 23.12 i 5 wariantów strony projektu (A `972:2`, B `972:197`, C `972:382`, D `974:2`, E `981:2`).
  Strony m.in.: `stopka` (605:2), **`footer`** (818:2, 2026-12-16: odwzorowanie obecnej stopki + warianty mobile), **`About`** (822:2: od 2026-12-19 aktualne makiety strony About z ED Official - Desktop `950:194`, Tablet `950:494`, Phone `950:814`; na samej górze 6 wariantów układu z 29.12 do wyboru; stare warianty A-D w ramce „Nieaktualne” `946:2`, opis w `docs/about-inspiracje.md`), `logo`, `grafiki`, `Aktualna strona`, **`buttons`** (1132:2313, od 2026-12-28: przyciski ze strony, na razie „Explore Works” `1136:3`), **`Sekcje z rzędami - porównanie`** (1142:2, 2026-12-28: about-text, Zakładki pracy i Kategorie (wiersze) obok siebie + tabela różnic).
- **Termin (priorytet przy planowaniu prac):** **do 31.12.2026** strona skończona albo przynajmniej gotowa do publikacji i wysłania na zaliczenie kursu KLIKA (Piotr, 2026-12-19); po 31.12 możliwe dalsze zmiany.
- **Produkcja:** ED Official jest opublikowany pod https://heavy-professionals-102233.framer.app (adres Framera); własna domena: `ewadabrowska.art` (wybrana 2027-01-02, jeszcze niekupiona i niepodłączona, `docs/domena.md`)
- **Materiały od artystki (Google Drive):** portfolio PDF, zdjęcia Ewy, zdjęcia prac —
  https://drive.google.com/drive/folders/1ODdjKarffSbNv4YrUwelKkm0PLBD317T
- **Język rozmowy z Claude:** polski. **Język treści na stronie:** patrz `docs/content-guidelines.md`.

## Mapa folderu

| Plik | Po co | Kiedy czytać |
|---|---|---|
| `docs/audyt-robocza-4.md` | Audyt roboczej 4 (28.12): co uprościć w warstwach, pozostałości w Assets, łączenie stylów, odstępy | Przed porządkami na roboczej 4 lub w Assets |
| `docs/brief.md` | Kim jest artystka, cel strony, odbiorcy, ton | Przed każdą zmianą treści lub nową sekcją |
| `docs/design-system.md` | Kolory, typografia (ID presetów), komponenty, ruch | Przed każdą zmianą wizualną |
| `docs/typografia.md` | System 8 stylów (bez wielkich liter), mapowanie starych, audyt, inspiracje | Przed zmianą stylów tekstu |
| `docs/framer-map.md` | Strony, sekcje, ID węzłów, kotwice, triggery scrolla | Przed edycją we Framerze |
| `docs/content-guidelines.md` | Język PL/EN, ton, alt-teksty, nazewnictwo prac | Przy pisaniu copy |
| `docs/galeria-inspiracje.md` | 8 przykładów galerii ze stron projektów artystów (zrzuty 1200 px, ocena natywności) + propozycja układu | Przy projektowaniu galerii na stronie projektu |
| `docs/intro-projektu-inspiracje.md` | 12 stron projektów z krótkim intro: co jest pod nagłówkiem | Przy projektowaniu góry strony projektu |
| `docs/opis-pracy-inspiracje.md` | Wzory bloku tytuł, autor, rok, miejsce, opis + 3 wersje dla Solar Creature | Przy formatowaniu opisu pracy |
| `docs/partners-inspiracje.md` | 6 układów otwartej zakładki Partners (Figma, Desktop) + przykłady z sieci | Przy zmianie układu zakładki Partners |
| `docs/hover-inspiracje.md` | Przykłady hover dla kafelków listy projektów (z oceną, czy natywnie we Framerze) | Przy zmianie hovera na `/projects` |
| `docs/animacje-tekstu-inspiracje.md` | Przykłady animacji wyśrodkowanego tekstu (z oceną, czy natywnie we Framerze) | Przy animowaniu zdań na środku ekranu |
| `docs/stopka-inspiracje.md` | 6 sposobów wjeżdżania wysokiej stopki z przykładami (telefon, czy natywnie we Framerze) | Przy zmianie ruchu stopki |
| `docs/domena.md` | Wolne i zajęte adresy, ceny, podłączenie do Framera | Przy wyborze i zakupie domeny |
| `docs/decisions.md` | Log decyzji (co, dlaczego, kiedy) | Gdy coś wydaje się „dziwne” — może było celowe |
| `docs/ustalenia/` | Dokument ustaleń z klientką (HTML → PDF, najnowsza wersja = najwyższy numer) | Gdy trzeba wysłać artystce aktualny stan ustaleń |
| `docs/backlog.md` | Znane problemy i plan prac z priorytetami | Na start sesji roboczej |
| `docs/lista-zdjec.md` | Zdjęcia do podmiany, dodania i znalezienia dla wszystkich prac + zgody | Przy zdjęciach prac i przed publikacją |
| `docs/zaliczenie-klika.md` | **Wymagania zaliczenia kursu KLIKA** (21 punktów) ze statusami ✅ / 🟡 / ⬜ / ❓ | Gdy Piotr pyta, co zostało do zaliczenia; przy planowaniu prac; po każdej zmianie we Framerze, która spełnia punkt |
| `docs/kurs-klika.md` | **Cały kurs Klika w skrócie** (zasady z numerami lekcji) + różnice względem naszych ustaleń | **Zawsze**, zanim powiesz, jak coś zrobić we Framerze, co mówi kurs albo że czegoś „nie da się” |
| `docs/mapa-do-zrobienia.md` | **Mapa tego, co zostało** (wersja graficzna: https://claude.ai/artifact/GpWN34QkuKtWvtEXSjPLKx, dane w `tools/mapa/build.py`): punkty według stron i tematów ogólnych, z terminem (31.12 / później / decyzja) | Gdy Piotr pyta, co zostało; po zamknięciu lub dodaniu punktu |
| `content/works.csv` | Baza prac — źródło prawdy dla przyszłego CMS „Works” | Przy dodawaniu/edycji prac |
| `content/bio.md`, `content/awards-press.md` | Biogram/CV; wystawy, nagrody, filmy, kandydaci na logotypy | Przy About / Exhibitions / Film / Press |
| `content/press-prace.md` | Sprawdzone artykuły do sekcji Press dla każdej pracy + lista prac bez artykułów | Przy sekcji Press na stronach prac i w CMS |
| `content/sources/` | Przepisane materiały źródłowe (portfolio) — słowa artystki, nie edytować | Gdy potrzebny opis pracy lub fakt |

Skille projektu (`.claude/skills/` w tym folderze): **`/framer-audit`** — audyt przed
publikacją, **`/add-work`** — dodanie nowej pracy do bazy (i do CMS, gdy powstanie).

## Specyfika Framera w tym projekcie

- **Boczne paddingi stron (stała zasada Piotra, 2026-12-12; potwierdzone 2026-12-16 po próbie z 12 px): Desktop 40 px, Tablet 24 px, Phone 16 px** - na każdej podstronie,
  także w pasku nawigacji i stopce. Nowa strona / sekcja / zmiana w szablonie ma od razu te wartości. Szczegóły: `docs/design-system.md`.
- **Kontener `main` nigdy nie ma paddingów (stała zasada Piotra, 2026-12-13)** - na żadnym breakpoincie. Boczne paddingi (40 / 24 / 16) ustawiamy na sekcjach wewnątrz `main`, dzięki temu tła sekcji mogą iść od krawędzi do krawędzi.
- **Kolory tekstu (stała zasada Piotra, 2026-12-12, ED Official):** czarny tekst = token **Text Black**, wyszarzony = token **Text Grey** - w presetach,
  tekstach i komponentach, na każdym breakpoincie. Nigdy kolor tekstu wpisany ręcznie. Szczegóły: `docs/design-system.md` → Kolory.
  To samo dotyczy elementów przy czarnym tekście (podkreślenia, strzałki, ikony, linie pod paskami) - kolor Text Black (2026-12-12).
- **Home: minimum zmian w układzie i strukturze warstw (stała zasada Piotra, 2026-12-18).** Nie przebudowuj układu ani drzewa warstw strony Home (nie przenoś, nie owijaj w nowe ramki, nie zmieniaj nazw) - Piotr musi się w niej dalej łatwo odnaleźć. Zmiany rób na istniejących warstwach; jeśli trzeba coś dodać, to jak najmniej nowych warstw, w miejscu, gdzie logicznie pasują. Większą zmianę struktury najpierw opisz Piotrowi i poczekaj na zgodę.
- Strona Home ma rozbudowane triggery scrolla — po każdej zmianie sprawdź, czy kotwice
  z `docs/framer-map.md` nadal istnieją.
- **Limit transferu (2026-12-29):** ED Official ma plan Basic, 50 GB miesięcznie (wcześniej darmowe 5 GB, wyczerpane przez automatyczne testy). Dalej nie testuj masowo na żywej stronie: sprawdzaj na screenshotach z Framera, żywą otwieraj rzadko, z zablokowanymi filmami i pamięcią podręczną.
- **Plan Framera nie obejmuje branchy** — każda zmiana trafia od razu do głównej wersji projektu.
  Przed zmianą istniejących elementów zrób screenshot „przed”, po zmianie
  „po”, i powiedz Piotrowi, że cofnięcie jest w historii wersji Framera.
- CMS: kolekcje **Works** (28 prac) i **Exhibitions** (18 wystaw) — ID pól w `docs/framer-map.md`.
  Prace na Home są nadal wpięte ręcznie na canvasie (nie z CMS).
- **Zrzuty całej strony dla Piotra: ciemne tło naokoło strony** (stała zasada, 2026-12-24). Strona jest biała i zlewa się z tłem, więc przed wysłaniem dodaj ciemny margines ze wszystkich stron (np. Pillow: płótno `#1B1B1B`, ok. 80 px przy szerokości 1200). Samej strony we Framerze nie zmieniaj. Stopkę Framer pokazuje osobno (szablon), więc doklej ją na dole zrzutu.
- **Animacje i efekty scrolla sprawdzaj zawsze w podglądzie (Preview), nie tylko na canvasie** (stała zasada Piotra, 2026-12-15). Screenshoty z canvasu nie pokazują animacji ani efektów scrolla. Sposób: przeglądarka w aplikacji Claude na komputerze Piotra (narzędzia `Claude_Browser`) - otwórz projekt we Framerze, uruchom Preview, przewiń i nagraj/obejrzyj klatki. Wymaga zalogowania Piotra do Framera w tej przeglądarce. Po publikacji ED Official można też sprawdzić opublikowaną stronę przeglądarką w chmurze.
- **NIE publikuj ani ED Official, ani projektów roboczych (ED nowy roboczy, ED robocze), dopóki Piotr sam o to nie poprosi** (Piotr, 2026-12-27: „no i oczywiscie nie publikuj juz”). Odwołuje to stałą zgodę z 2026-12-25 na publikowanie po każdej zmianie; starsze wpisy w `decisions.md`, które się na nią powołują, są historyczne. Zmiany zostają we Framerze, a w odpowiedzi napisz, że są nieopublikowane. Gdy Piotr poprosi o publikację: obejmuje ona cały projekt, więc najpierw sprawdź listę zmian (`api.publishing.status()`) i napisz mu, jeśli jest tam coś niedokończonego.
- **Bez kodu: tylko natywne narzędzia Framera** (prośba Piotra, 2026-12-05; potwierdzone 2026-12-16; to wybór Piotra, kurs KLIKA kodu nie zabrania, zob. `docs/kurs-klika.md`) - bez komponentów kodowych, code overrides i custom code. Jeśli czegoś naprawdę nie da się zrobić natywnie, **najpierw powiedz Piotrowi, zanim zaczniesz**.
  Wyjątki (2026-12-19, decisions.md): gotowy komponent Copy Clipboard przy mailu w stopce oraz komponenty kodowe do animacji grafik intro na `/about` i `/projects`.
  **Wyjątek (zgoda Piotra, 2026-12-19):** gotowy komponent Framera **Copy Clipboard** (z menu Insert, bez pisania kodu) - przycisk kopiowania maila w stopce.
- Skill Framera **`ewa-brand`** trzyma zasady marki dla AI we Framerze — aktualizuj go razem z design-system.md.
- **Oryginały grafik liniowych na stronie „grafiki” (stała zasada Piotra, 2026-12-26):** każdą nową grafikę tego typu (rysunek liniowy pracy, nowa wersja istniejącego rysunku) umieszczaj w oryginale na stronie `grafiki` w sekcji Design w ED Official (`qrXREeJez`), obok jej starszej wersji, jeśli taka jest (nowa na prawo od starej; resztę rzędu przesuń, żeby nic się nie nakładało).

## Kluczowe fakty (skrót — szczegóły w docs/)

- **Projekt zaliczeniowy kursu KLIKA** — strona musi spełnić wszystkie wymagania z
  `docs/zaliczenie-klika.md` (m.in. min. 1 zalinkowana podstrona, Layout Template, favicon + Social
  Image, znaczniki HTML, aria-label). Po zmianie we Framerze, która spełnia punkt, **zaktualizuj jego status**.
- **Klimat:** ciemny, galeryjny, dużo powietrza; czerń `#000` + biel, akcent przez zdjęcia,
  nie przez kolor. Duża szeryfowa typografia (Instrument Serif) + techniczny grotesk
  (Instrument Sans, do 2026-12-09 ABC Diatype) do UI.
- **Struktura Home:** Hero „Land-Art & Sculpture” → pasek „Explore projects” (sticky) →
  Projects (rozsypane zdjęcia z efektami scrolla) → My Journey / About (cytat, portret,
  Practice, 4 obszary bez numerków) → footer reveal (kontakt, e-mail).
- **Practice (4 obszary = kategorie prac):** Land Art & Happenings · Sculpture ·
  Drawing & stop-motion · Sound.
- **Zewnętrzne moduły:** Lenis (smooth scroll), Video, override `withLinksAfterSection`.
- **Lenis na każdej stronie** (zasada Piotra, 2026-12-18): każda strona projektu ma instancję komponentu „Lenis” jako pierwsze dziecko breakpointu Desktop, nad stackiem „Main” - position absolute, top 0, zIndex 1, smooth włączony, intensity 10, infinite wyłączony (wzór: Projects `h8TRcVQHk`, About `M7tS7BLk4`). To istniejący moduł Piotra, wyjątek od zasady „bez kodu”. Nowa strona = od razu dodaj Lenis.
- **Ustalenia z artystką (v3, 2026-11-14)** — `docs/ustalenia/ustalenia-strony-v3.pdf`, streszczone
  w `docs/brief.md` i `docs/decisions.md`: najpierw EN (PL później), CTA „Zobacz realizacje” +
  „Kontakt” (+ „Gdzie zobaczyć moje prace”), docelowe menu Work · Exhibitions ·
  Film / Performance · Publications / Press · About · Contact („Where to see” usunięte 2026-11-20 — mapa
  prac będzie w Exhibitions). Nav Bar ma już docelowe pozycje (2026-11-15), ale „Where to see” trzeba
  jeszcze z niego usunąć, a linki czekają na podstrony. W nawigacji musi się zmieścić
  **przełącznik języków EN / PL**.
- **E-mail na stronie (`e.dabrowska@mail.com`) jest przykładowy** — prawdziwy poda artystka.

## Zasady treści (specyficzne dla tego projektu)

- Każde zdjęcie pracy ma **alt-text** (tytuł + materiał + co widać) — zob. content-guidelines.
- Tytuły prac: oryginalny polski tytuł jest nadrzędny; angielski jako tłumaczenie.
- Nie wymyślaj faktów o artystce (dat, nagród, wystaw, materiałów). Brak danych → `TODO`
  i pytanie do użytkownika.

**Struktura stron (kurs Klika):** każdą stronę buduj wg `docs/zasady-klika-struktura.md`
(main bez paddingu → section z paddingami i tłem → wrapper z max width i treścią).
**Stała zasada Piotra (2026-12-19): przestrzegaj tej struktury na wszystkich stronach i sprawdzaj ją przy każdej zmianie** (main: bez paddingu, gap 0, Fit;
section: pełna szerokość, paddingi 40 / 24 / 16, tło i ozdoby; wrapper: max width, treść; jeden H1; opisowe nazwy warstw).
Na Home tylko poprawki bez przebudowy układu (zasada niżej). Wynik ostatniego audytu: `docs/zasady-klika-struktura.md` → „Audyt ED Official”.
