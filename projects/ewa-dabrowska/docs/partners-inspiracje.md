# Zakładka Partners - układy i inspiracje (2026-12-27)

Prośba Piotra: kilka (ok. 6) układów otwartej zakładki Partners na Desktop, w tym trzy kolumny, oraz przykłady z sieci. Wybór: czeka na Piotra.

## Układy w Figmie
Plik „E.D. Web”, strona „Strona wybranego projektu”, kolumna na lewo od „Solar Creature - Desktop 1200” (x -3291, od wysokości sekcji Partners w dół). Aktualna makieta i Framer bez zmian.
Zrzut: pliki projektu `ewa-dabrowska/partners-uklady/partners-6-ukladow-desktop.png`.

| Układ | ID |
|---|---|
| 1. Trzy kolumny, nazwa pod logotypem | `1086:3` |
| 2. Trzy kolumny, nazwa obok logotypu | `1086:46` |
| 3. Trzy kolumny wyśrodkowane | `1086:86` |
| 4. Trzy kolumny, nazwa nad logotypem | `1086:129` |
| 5. Lista, jeden partner w wierszu | `1086:172` |
| 6. Podział według roli (Organisers / Partner / Co-funded by) | `1087:3` |

Treść ta sama co na stronie (role nadal do potwierdzenia przez Ewę). W 1, 3 i 4 logotypy są o 20 % większe niż na stronie. „Co-funded by” nie ma logotypów, więc w 1-5 stoi osobno pod partnerami.
Uwaga: dwa logotypy (JP2, Zarząd Zieleni) zawierają już nazwę, więc nazwa obok się powtarza; przy JP2 tekst jest po angielsku, a logo po polsku.

## Przykłady z sieci
| Strona | Układ | Sprawdzone |
|---|---|---|
| Marshmallow Laser Feast https://marshmallowlaserfeast.com/project/works-of-nature/ | Cztery kolumny: rola, cienka linia, nazwa (m.in. „Commissioner”) | obejrzane, 1200 px |
| Biennale of Sydney https://www.biennaleofsydney.art/get-involved/partners/ | Partnerzy pogrupowani według roli | tylko treść strony |
| Bienal de São Paulo https://bienal.org.br/en/partners/ | Partnerzy pogrupowani według roli | tylko treść strony |
| Offform https://maxibestof.one/sections/offform-section-partners-zs0zq3 | Dwie kolumny, numerowana lista partnerów | tylko opis w katalogu |
| New Inc Demo2023 https://maxibestof.one/sections/new-inc-demo2023-section-customer-logo-strip-w2izuq | Siatka logotypów w ramkach, trzy rzędy | tylko opis w katalogu |
| Kaiko https://maxibestof.one/sections/kaiko-section-customer-logo-strip-eiqarb | Nagłówek i cztery logotypy w ramkach | tylko opis w katalogu |

Więcej: https://maxibestof.one/sections/partners. Tych stron poza pierwszą nie da się otworzyć w przeglądarce środowiska (sieć je blokuje).

## Druga runda (2026-12-27, wieczorem)
Piotr: treść ma być estetyczna i uporządkowana mimo różnych kształtów logotypów; można usunąć zbędne nagłówki i powtórzone nazwy, rozważyć pionowe kreski; logotypy zostają. Chciał też pomysłów z sieci i podglądu na kopii całej strony.

Zasady układów: równe pola, znaki na jednej osi poziomej, podobna wielkość optyczna. Nazwy pisane usunięte (są w logotypach; mają zostać w alt-tekstach), rola zostaje. Wybór: czeka na Piotra; Claude poleca 8.

| Układ | Sekcja (x -4691) | Cała strona (y -6466) |
|---|---|---|
| 7. Trzy równe pola, pionowe kreski, same logotypy | `1088:3` | `1088:137` |
| 8. Cztery pola do lewej, współfinansowanie w czwartym | `1088:42` | `1088:375` |
| 9. Same znaki i nazwy fontem strony (przycina logotypy, więc wymagałoby sprawdzenia zasad ich użycia) | `1088:84` | brak |
| 10. Ramki o równej wielkości | `1089:3` | `1089:42` |
| 11. Tabela w kolumnach jak Specifications | `1089:282` | `1089:322` |

Zrzuty: pliki projektu `ewa-dabrowska/partners-uklady/` (`partners-na-stronie-4-uklady.png`, `partners-uklad-8-cala-strona.png`).

Skąd zasady (przeczytany tekst stron, nie obejrzane):
- https://afnizarnur.com/writing/making-the-logo-grid-not-look-terrible - każde logo w polu tej samej wielkości i z tym samym obszarem w środku; równe są pola, nie logotypy.
- https://stephanieevergreen.com/arranging-logos-on-a-slide/ - wyrównywać na oko, nie automatem; jednolity kolor zmniejsza bałagan.
- https://www.shadcnblocks.com/block/logos35 - siatka równych pól z cienkimi liniami.

## Trzecia runda: układ 10 poprawiony (2026-12-27, ok. 22:15)
Piotr: ramki z 10 są za szerokie, mają być w stylu ręcznie rysowanych kresek strony, a „Organiser” / „Partner” w środku ramki, nad albo pod logotypem. Wybór: czeka na Piotra.

| Układ | Sekcja (x -4691) | Cała strona (y -6466) |
|---|---|---|
| 10A. Podpis nad logotypem | `1090:3` | `1090:39` |
| 10B. Podpis pod logotypem | `1090:276` | `1090:312` |

- Ramka 357 x 238 px (3:2, było 357 x 168), odstęp 24,5 px. Każda narysowana osobno, linie lekko falują i przecinają się w rogach; grubość 1 px, kolor i przezroczystość (18 %) jak linie między zakładkami.
- Sekcja jest o ok. 46 px wyższa niż w układzie 10 i o ok. 202 px wyższa niż w aktualnej makiecie.
- Zrzut: `ewa-dabrowska/partners-uklady/partners-10-rysowane-ramki.png` (pliki projektu).

**✅ Wybrane przez Piotra (27.12, 22:13): 10B, rola pod logotypem, z dodaną delikatną kreską nad rolą.** Dorysowana w `1090:276` i `1090:312`: warstwa „kreska nad rolą”, 309 px szerokości (24 px od boków ramki), 178 px od góry ramki, falująca jak ramka, ale na prośbę Piotra (22:25) jaśniejsza i cieńsza: 0,75 px, 13 % (ramka 1 px, 18 %). Logotyp wyśrodkowany nad kreską, rola między kreską a dołem ramki. Zrzut: `partners-10B-jasniejsza-kreska.png`.
Kreska zaakceptowana przez Piotra (22:26: „Jest okej”). Framer: zrobione 27.12 ok. 22:50, nieopublikowane (szczegóły w decisions.md).

### Różna liczba partnerów (zasada Piotra, 27.12, 22:14)
W różnych projektach będzie różna liczba partnerów i układ ma to obsłużyć. **Jeden partner = jedna ramka na łączną szerokość trzech obecnych ramek (1120 px na Desktop).**
Otwarte: położenie jednego partnera w szerokiej ramce (do lewej czy na środku; Claude poleca środek, tak jak w trzech ramkach). Dwóch, czterech i więcej partnerów Piotr jeszcze nie omówił. Rozstrzygnąć przed budową we Framerze.

### 10B na tablet, telefon i z jednym partnerem (27.12, ok. 22:30) - 🟡 czeka na ocenę Piotra
| Wersja | ID | Ramka |
|---|---|---|
| Tablet 810, cała strona | `1094:2` | trzy obok siebie, 243 x 166 px, odstęp 16 |
| Phone 390, cała strona | `1094:239` | trzy jedna pod drugą, 358 x 168 px, odstęp 12 |
| Jeden partner: Desktop / Tablet / Phone (same sekcje) | `1094:469` / `1094:558` / `1094:647` | 1120 x 238 / 762 x 166 / 358 x 168 px |

- Jeden partner: logotyp i rola na środku (propozycja Claude). Logotyp przykładowy, bez wiersza Co-funded by.
- Na telefonie otwarta zakładka jest o 428 px wyższa niż w aktualnej makiecie; „Co-funded by” wyśrodkowane, etykieta nad nazwami.
- Zrzuty: `partners-10B-tablet-telefon.png`, `partners-10B-jeden-partner.png` w `ewa-dabrowska/partners-uklady/`.
