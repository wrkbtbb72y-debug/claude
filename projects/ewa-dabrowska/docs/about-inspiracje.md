# About - inspiracje i warianty (2026-12-16)

> **2026-12-19:** warianty A-D poniżej są nieaktualne - strona About powstała we Framerze (ED Official). W Figmie leżą w ramce „Nieaktualne” `946:2`; aktualne makiety strony: Desktop `950:194`, Tablet `950:494`, Phone `950:814` (strona About `822:2`).

Przegląd stron About artystów (land art, rzeźba) i studiów designu, zebrany do projektu podstrony About.
Linki prowadzą bezpośrednio na podstronę About / Biography (sprawdzone 2026-12-16).
**Zrzuty całych stron w 1200 px (2026-12-19):** pliki projektu `ewa-dabrowska/about-przyklady-1200/` (01-13, w kolejności jak niżej + Annie Downing). Faye Toogood bez zdjęcia (host obrazków niedostępny w środowisku).

**Wnioski dla bio / osi czasu (2026-12-19):** nikt nie robi graficznej osi czasu - wszędzie zwykła lista: wąska kolumna z rokiem po lewej, wpis po prawej, cienkie kreski (Faye Toogood, Nils-Udo, Wolfgang Buttress, Sabine Marcelis - tabela nagród). Najpierw krótka proza (urodzenie, studia, gdzie pracuje), potem osobne listy: edukacja, wystawy, nagrody, granty - od najnowszych. Długie listy zwinięte (Chris Drury - akordeony) albo „selected”. Dla Ewy (dyplom 2018, 3 nagrody, 3 granty) wystarczy jedna krótka lista rok | wpis, bez zwijania.

## Typy układów

**1. Krótki biogram + długie listy CV na jednej stronie**
- Faye Toogood - https://fayetoogood.com/about - krótkie intro, portret, potem listy: wystawy, nagrody, monografie, kontakt.
- Sabine Marcelis - https://sabinemarcelis.com/about - dwa akapity, potem kontakt, zespół, galerie, kolekcje muzeów, tabela nagród.
- Formafantasma - https://formafantasma.com/studio - intro studia, profil w 3 akapitach, listy klientów, nagród, współpracowników, adresy.
- Nils-Udo - https://www.nils-udo.com/biography-2/?lang=en - sam nagłówek „Biography” i chronologiczne listy wystaw i publikacji, bez zdjęcia.
- Chris Drury (podstrona Biography) - https://chrisdrury.co.uk/about/biography/ - krótkie intro z datami, potem listy rok po roku.

**2. Opowieść / esej (długa proza, mało grafiki)**
- Olafur Eliasson - https://olafureliasson.net/biography/ - ok. 10 akapitów chronologicznie, CV jako PDF.
- Magdalena Abakanowicz - https://abakanowicz.art.pl/en/biografia-en.php - długa narracja, osobne podstrony: wystawy, kolekcje, nagrody.
- Thomas Dambo - https://www.thomasdambo.com/about - nagłówek-hasło „Waste No More”, 5 akapitów, zdjęcie artysty dopiero na końcu.

**3. Strona-magazyn: zdjęcia + kilka sekcji**
- Martin Hill - https://martinhill.squarespace.com/about - sekcje (współpraca, praktyka, wystawy, biografia) przeplatane zdjęciami i portretami.
- Studio Tomás Saraceno - https://studiotomassaraceno.org/about/ - zdjęcie pod nagłówkiem, bio, projekty, zespół, galerie, kontakt.
- Wolfgang Buttress - https://www.wolfgangbuttress.com/studio - jednozdaniowe bio, zdjęcia pracowni, zespół, oś czasu projektów, nagrody.

**4. Krótkie intro + odsyłacze do podstron**
- Chris Drury - https://chrisdrury.co.uk/about/ - dwa akapity, linki do Biography i Bibliography, zdjęcie.

## Warianty w Figmie

Plik „E.D. Web”, strona **About** `822:2` (Desktop 1200). Wspólne: nawigacja, wyśrodkowany nagłówek jak na `/projects`
(etykieta ABOUT + zdanie Body 3 48 px), zdjęcie Ewy z sekcji About na Home, stopka jako szara zaślepka.
- **A - klasyczny** `823:4` (typ 1): szerokie zdjęcie, cytat obok biogramu, Practice 01-04, CV w wierszach z kreskami.
- **B - esej** `824:4` (typ 2): mniejsze zdjęcie na środku, wąska kolumna tekstu 640 px, duży cytat, CV w 3 kolumnach, lista wystaw.
- **C - podział + fakty** `825:4` (typ 1 + 3): pionowy kadr portretu (sticky), tabela faktów, biogram, nagrody; ciemny pas z cytatem.
- **D - tekst + zdjęcie** `906:138` (2026-12-18, na bazie C): po lewej sam tekst opisowy, po prawej zdjęcie na początku kolumny, pod nim fakty i nagrody. Jako jedyny ma prawdziwą nawigację (`906:139`) i stopkę (`906:222`) odwzorowane z ED Official (szablon Navi-Footer, Desktop).

Teksty: robocze, z portfolio (`content/bio.md`, `content/awards-press.md`), po angielsku; nagłówki-hasła wymyślone na próbę.
Autor zdjęcia: TODO.

## Nowy układ treści About - sekcja 2 i dalsze (2026-12-18, propozycje, nic nie wdrożone)

Powód (Piotr): obecna sekcja 2 (tekst sticky + duże zdjęcie) jest za szeroka, zdjęcie za duże, a przy scrollu uwaga kończy na butach Ewy.
Kierunek: sekcje treści węższe niż reszta strony (większe paddingi), układ nieregularny (tekst na środku, tekst z lewej, zdjęcie lekko z prawej,
niżej 3 kolumny z kategoriami). Inspiracja klimatu, nie kopia: https://anniedowning.com/about/ (duże zdanie + portret, numerowane kroki 01-02 na zmianę,
szerokie zdjęcie, siatka). Obejrzana 2026-12-18 (host dopuszczony przez Piotra w środowisku Default). Co z niej bierzemy: duże zdanie szeryfem na środku, małe zdjęcie nachodzące na tekst, elementy przesunięte względem siebie, wielkie numery „01.”, luźno rozrzucone rysunki liniowe (u nas ikony prac z `content/ikony/`), siatka 3 kolumn: tytuł szeryfem + etykieta wersalikami + drobny szary tekst.

**Kategorie treści (wyłącznie fakty z `content/bio.md` i `content/awards-press.md`):**
Lead (kim jest) · Practice / Themes (kondycja planety, stosunek do środowiska i istot żywych, muzyka + rzeźba) · Materials · Forms (dziedziny) ·
Places (Europa / 8 krajów) · Education (dyplom 2018) · Awards (3) · Grants (3) · Cytat z wiersza z portfolio (tłumaczenie EN robocze, do akceptacji) ·
ewentualnie Selected exhibitions (link do Exhibitions) i współpraca z Janem Sajdakiem.

**Makiety (obrazki, Desktop 1200)** w plikach projektu `ewa-dabrowska/about-uklad/`:
1. Nieregularny: lead na środku, tekst z lewej, zdjęcie z prawej, 3 kolumny Materials / Forms / Themes (maks. 880 px).
2. Schodki 01-03: lead + małe zdjęcie, kategorie numerowane na zmianę z lewej i prawej, cytat (920 px).
3. Małe zdjęcie w środku, teksty wokół, lead pod spodem, 3 kolumny (960 px).
4. Wąski esej: jedna kolumna 640 px, zdjęcie poziome, cytat, fakty w wierszach.
5. Indeks: lead + małe zdjęcie, niżej etykiety z lewej i treść w wierszach z kreskami (960 px).
6. Cytat na start, zdjęcie i tekst obok siebie, fakty w 3 kolumnach (900 px).
Warianty 1-3 w klimacie inspiracji (po obejrzeniu strony przerysowane: zdjęcie nachodzi na tekst, duże numery, ikony prac), 4-6 inne. Tytuły kolumn („Light, found matter” itd.) i tłumaczenie cytatu są robocze. Wybór: czeka na Piotra.

### Runda 2 makiet (2026-12-18, późno) - ustalenia Piotra co do treści

- Początek jak w wariancie 2: etykieta **„The Artist”** (na razie) nad dużym zdaniem „Ewa Dąbrowska is a sculptor…”, zdjęcie po prawej, **zdjęcie zaczyna się wyżej niż tekst**.
- Potem trzy kategorie w kolejności: **Media** (wyliczenie dziedzin, wcześniej „Forms”), **Themes**, **Materials**. To ustalenie dotyczy kolejności treści, nie wyglądu.
- Piotrowi podoba się rysunek liniowy dzika (ikona `content/ikony/herd.svg`) - używać w części wariantów.
- Makiety w plikach projektu `ewa-dabrowska/about-uklad/runda-2/`: A schodki 01-03 (jak dawny wariant 2), B trzy kolumny pod kreską, C wiersze (duża nazwa z lewej, treść z prawej), D duże zdania szeryfem różnie wyrównane, E Media jako lista słów + Themes i Materials obok. Wybór układu kategorii: czeka na Piotra.
- Dodany wariant **F** (prośba Piotra): początek jak w dawnym wariancie 1 - duże zdanie wyśrodkowane, zdjęcie obok, lekko nachodzi; niżej trzy kategorie w kolumnach ustawionych schodkowo, z rysunkiem dzika.

## 6 wariantów 2026-12-29 (Figma, strona About `822:2`, Desktop 1200) - czeka na wybór Piotra

Nad starszymi makietami (x od -1415, y -20200). Intro i sekcja „The Artist” wszędzie takie same (lead 28 px jak we Framerze). Bez kodu do zrobienia we Framerze.

| Wariant | ID | Co pod spodem | Zyskuje | Traci |
|---|---|---|---|---|
| 1 Jak strona projektu | `1150:2` | zdanie z rysunkiem stojącym na zdjęciu, bio + portret, zakładki z pionowymi kreskami | wspólny język z Work, gotowe klocki | najmniej zaskakuje |
| 2 Procesja rysunków | `1151:2` | 5 rysunków na jednej linii = Media, duże zdania, zdjęcie na całą szerokość, materiały w kolumnach | nawiązuje do intro | trudny rząd na telefonie |
| 3 Zielnik materiałów | `1151:461` | siatka 3 × 2 zdjęć prac w rysowanych ramkach | materiały widać na pracach | powtarza trochę Work |
| 4 Przyklejony portret | `1151:888` | portret sticky z lewej, bio i kategorie z prawej | najczytelniejszy | spokojny, efekt dopiero w ruchu |
| 5 Trzy sceny | `1151:1313` | 3 zdjęcia 1200 × 800 z białym tekstem na dole, bio na środku | najmocniejszy obraz | tekst na zdjęciach, ciężkie pliki |
| 6 Spacer | `1151:1682` | rozsypane zdjęcia, teksty i rysunki | swobodny rytm jak Home | najwięcej pracy na tablet i telefon |

- Zrzuty: pliki projektu `ewa-dabrowska/about-warianty-2026-12-29/`.
- Zdjęcie z pracowni w Orońsku jest tymczasowe (po Gemini), podmienić na oryginał.
- Uwaga do wariantu 3: Obsesja i Girl with a Bun są ukryte na Work; Obsesja bez zatwierdzonego tytułu angielskiego (Piotr 28.12: na razie nie pokazywać na widocznej stronie). Planetnik ma tylko małe zdjęcie (601 × 801).
- Uwaga do wariantu 2: przypisanie Singers from Cered do „Music and singing” to pomysł Claude (w bazie to land art), do potwierdzenia u Ewy.

### Wariant 6: wersje 6A-6D (2026-12-29) - czeka na wybór Piotra

Na prawo od wariantu 6. Wspólne: siatka 12 kolumn (odstęp 24, boki 40, zapisana w ramkach, ukryta), 140 px między sekcjami, 24 px nagłówek - tekst. Zmierzone: nic nie wychodzi poza 40-1160 px.

| Wersja | ID | Motyw | Siatka | Telefon |
|---|---|---|---|---|
| 6A Ścieżka | `1154:2` | zdjęcia zakosami; tekst równo z górą zdjęcia, rysunek równo z dołem | 7 + 4, kolumna przerwy | jedna kolumna: zdjęcie, nagłówek, tekst, rysunek |
| 6B Linia ziemi | `1154:494` | zdjęcia i rysunki stoją na wspólnej linii, słowa pod nią | 7 + 4 na zmianę | na linii zdjęcie, rysunek na własnej krótkiej linii |
| 6C Pień | `1154:1002` | pionowa kreska w środku, rysunek otwiera rozdział | 5 + 2 + 5, 48 px nad i pod rysunkiem | rysunek na środku, pod nim zdjęcie i tekst |
| 6D Coraz bliżej | `1154:1488` | zdjęcia rosną od stada w lesie po twarz Ewy | zdjęcie 4 / 6 / 8 / 12, tekst od lewej | pełna szerokość, rośnie wysokość |
| 6E Linia nad zdjęciem | `1156:2` | zdjęcie wisi na linii; tytuł, tekst i stojący na linii rysunek razem obok zdjęcia, na zmianę z prawej i z lewej | 7 + 4 na zmianę, 200 px między sekcjami, 24 px nad i pod linią oraz pod tytułem | rysunek na linii, tytuł, tekst, zdjęcie |
| 6C2 Pień, dopracowany | `1160:2` | ciągły pień do linii ziemi; z pnia wyrasta gałąź, nad nią rysunek, pod nią tytuł i tekst, zdjęcie po drugiej stronie; Recognition: lata z lewej, nagrody z prawej na gałązkach | 5 + pień 2 + 5, 200 px między rozdziałami, 24 px nad i pod gałęzią | pień przy lewej krawędzi, wszystko w jednej kolumnie |
| 6F Spacer z marginesami | `1164:2` | rozsypane zdjęcia z wariantu 6 (te same, ta sama kolejność i rozmiary) na siatce; nagłówki z tekstem zawsze po lewej, po prawej zdania bez nagłówków | zdjęcia na 3, 6, 7 i 8 kolumn; 200 px między sekcjami, 24 px od rysunku do zdjęcia, 48 px od tekstu do zdjęcia pod nim | nagłówek, tekst, zdjęcia pod spodem: duże na całą szerokość, małe na pół ekranu |

Zrzuty: pliki projektu `ewa-dabrowska/about-warianty-6-2026-12-29/`.

**Siatka wariantu 6 (`1146:1799`, 1200 px).** Kolumna 71,33 px; początki kolumn: 40, 135, 231, 326, 421, 517, 612, 707, 803, 898, 993, 1089.
1. 12 kolumn, odstęp 24, boki 40. Każdy element zaczyna się od krawędzi kolumny.
2. Teksty zaczynają się w kolumnie 1 albo z prawej: Materials w 9, Biography w 8 (decyzja Piotra 29.12), tak żeby od zdjęcia po lewej było zawsze 119 px. W makiecie `1182:2` lata nagród zaczynają się w kolumnie 6, nazwy w 7. Nagłówek równo z górą zdjęcia lub listy obok.
3. Zdjęcia mają 3, 6 albo 7 kolumn i nie wychodzą poza boki.
4. 140 px między sekcjami, 24 px od rysunku do zdjęcia i od nagłówka do tekstu.
5. Rysunek stoi nad zdjęciem albo pod tekstem, wtedy równo z dołem zdjęcia lub listy obok.
Zdanie „Art that asks…” stoi w połowie wysokości między pracownią a Media.

**Ruch w 6C2 (propozycje, natywnie, bez kodu; nic nie wdrożone).** Podgląd: https://claude.ai/artifact/WgHyQUwGuhwX24qbjMMtp8, pliki `ewa-dabrowska/about-6c2-ruch/`.
1. Pień i gałąź rysują się, gdy rozdział wjeżdża na ekran: Vector Set → Stroke w komponencie, start przez Scroll Variant (M2 7.14, 7.15). Pień w odcinkach, po jednym na rozdział. Polecane.
2. Po gałęzi rysuje się rysunek, potem wchodzą tytuł i tekst, a zdjęcie wysuwa się od strony pnia: opóźnienia w tym samym komponencie, Appear (M2 7.01-7.11). Polecane.
3. W Recognition lata zapalają się po kolei (Scroll Transform 20 → 100%, M3 rozdz. 3). Po 31.12.
4. Hover na zdjęciu porusza rysunek i przyciemnia gałąź; tylko gdy zdjęcie jest linkiem do pracy (M2 7.12), jeden komponent na rozdział. Po 31.12, na telefonie go nie ma.
Reduced motion włączyć (M4 2.02). Scroll Transform bywał w tym projekcie skokowy, dlatego pień na Scroll Variant.
