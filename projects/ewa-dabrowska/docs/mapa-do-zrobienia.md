# Mapa: co zostało do zrobienia (ED Official)

> **Wersja graficzna (2026-12-23): https://claude.ai/artifact/GpWN34QkuKtWvtEXSjPLKx** - naczynia połączone, etapy, najbliższe kroki, 21 warunków kursu.
> Po zmianie punktu popraw listę niżej oraz dane w `tools/mapa/build.py` (`AREAS`, `STAGES`, `TERAZ`, `KURS`, `STAN`), uruchom `python3 build.py plik.html` (obrazek na telefon: `node obrazek.js plik.html obraz.png`)
> i zaktualizuj ten sam artefakt (slug `801b21ea-881b-456f-93b8-680f47db03a7`).
>
> Stan 2026-12-24 (strona pracy i favicon odświeżone). Zebrane z rozmowy z Piotrem 22.12, `backlog.md`, `decisions.md`, pamięci projektu i planu z 19.12.
> Rzeczy zrobione pominięte. Szczegóły punktów są w `backlog.md`. To materiał do wykresu / tabeli, o którą prosił Piotr.
> Podział na „31.12” i „później” to propozycja Claude tam, gdzie Piotr nie podał terminu.
> **[K nr]** = warunek zaliczenia KLIKA (`zaliczenie-klika.md`). **(st.)** = temat ze starszej listy, przypomniany 22.12.

## Home
| Co | Kiedy |
|---|---|
| Sekcja About: urozmaicone wiersze Practice | 31.12 |
| Sekcja About: obejrzeć w Preview sticky cytat ze słowami po kolei (zrobiony 22.12) | 31.12 |
| **Kluczowe:** grafiki liniowe na Home, bez przeładowania - cztery warianty na kopiach Home we Framerze (`/home-test-a`, `-b`, `-c`, `-d`, usunąć przed publikacją), Claude poleca D (4 kolumny Practice wjeżdżające od dołu), czeka na wybór Piotra; wybór zamyka też wiersze Practice | 31.12 |
| Przegląd całej strony i „latających kafelków”, korekta mentorki | 31.12 |
| „Read more” bez linku → `/about` | 31.12 |
| Oznaczenia sekcji: przywrócić czy usunąć ukryte paski | decyzja, nie na teraz |
| (st.) Tablet: „& Sculpture” wchodzi na rzeźbę, „Explore Works” słabo widać | 31.12, sprawdzić w podglądzie |
| (st.) Sekcja z logotypami instytucji (wybór logotypów od Ewy) | później |

## Work (lista prac)
| Co | Kiedy |
|---|---|
| (st.) Locations na telefonie: grafika nachodzi na tekst, brak układu mobilnego | 31.12 |
| (st.) Kłos bez roku: samotna kropka na liście | 31.12, dane od Ewy |
| Hover w widoku List: obejrzeć nową wersję na `/work` w Preview, usunąć 9 stron testowych i komponenty „test hover” | 31.12 |
| Intro na telefonie jak na About: Piotr wybiera wariant E, F, G lub H (`decisions.md` 2026-12-26), potem przenieść na `/work` i usunąć szkice | 31.12, decyzja Piotra |
| (st.) Hover kafelków w widoku Grid | później |
| (st.) Dymek obok kursora na kafelku, 1-2 animacje poklatkowe zamiast zdjęć | później |

## Strona pojedynczej pracy
| Co | Kiedy |
|---|---|
| Zatwierdzić **robocza 4** w Preview (`/sun-creature-robocza-4`: nowy układ na 3 rozmiarach, galeria pozioma, zakładki, Previous / Next nad niższą stopką) | 31.12, decyzja |
| Szerokie zdjęcia: osobny kadr albo inne zdjęcie na telefon (Piotr: „później wrócimy”) | później |
| Przenieść zatwierdzony układ na `/work/:slug` (szablon `gPOasLPSY`) | 31.12 |
| Zakładki Słonecznego Stwora: klient (potwierdzić Centrum Myśli Jana Pawła II), wymiary, artykuły | 31.12, od Ewy |
| Zleceniodawca do każdej pracy (zakładka Client, z logotypem) | od Ewy |
| Sekcja o lokalizacji na 4 stronach (Herd, Słoneczny Stwór, Pełzacze, Kłos) | 31.12 |
| Opisy prac: w Official puste (teksty są w ED robocze, czekają na akceptację Ewy) **[K 3]** | 31.12 |
| Krótkie teksty: brak w 4 pracach, Słoneczny Stwór ma tekst Płanetnika **[K 3]** | 31.12 |
| (st.) 10 widocznych prac bez galerii, większość bez pionowego zdjęcia | 31.12: ukryć puste miejsca; zdjęcia później |
| (st.) Autorzy zdjęć: podpisani tylko przy Stadzie i Homo Empathicus | zebrać od Ewy |
| (st.) Filmy na stronach prac, animacja poklatkowa, znaczek kategorii, zdjęcie na hover przy Previous / Next, płynne przejście do kolejnej pracy | później |
| Previous / Next project: po najechaniu zdjęcie pracy w okienku (Piotr 24.12, „może”) | później, do decyzji |
| Na końcu strony projektu przy scrollu powoli, samo otwiera się kolejny projekt (Piotr 24.12, do przemyślenia jak) | później |

## About
| Co | Kiedy |
|---|---|
| Media / Themes / Materials i zakończenie strony (pusto pod Materials) | 31.12 |
| Przegląd wg zasad kursu | 31.12 |
| (st.) Ostateczny tekst bio i autor zdjęcia Ewy **[K 3]** | 31.12, od Ewy |
| (st.) Telefon: duży tekst wyśrodkowany, reszta do lewej | 31.12 |
| (st.) Zamknąć próby: trawa, ikonki, układ drzew, odręczne logo w pasku | decyzja |
| Sekcja Publications (układ do wyboru, potrzebne linki) | termin otwarty |
| (st.) Oś czasu bio (propozycja w Figmie) | decyzja |
| Mruganie Ewy zamiast machania (szkic do oceny) i animacja grafik w intro | później |

## Stopka
| Co | Kiedy |
|---|---|
| Instagram / Facebook: napisy czy ikony, prawdziwe linki | 31.12, linki od Ewy |
| Prawdziwy e-mail (dwa miejsca: tekst i przycisk kopiowania) | 31.12, od Ewy |
| (st.) „Site credits” bez linku; Privacy Policy: czy potrzebna | 31.12 |

## Nawigacja
| Co | Kiedy |
|---|---|
| Hover na linkach Work / About / Contact **[K 12]** | 31.12 |
| Układ linków: po prawej, panel czy „talerzyk” na dole; telefon | ważne, nie na teraz |
| (st.) Ekran menu z hamburgera i blokada przewijania | po decyzji o układzie |

## Przyciski i linki (osobny temat, Piotr 2026-12-24)
> Zasada Piotra: przyciski i linki w miarę możliwości mają spójny wygląd oraz spójne zachowanie na hover i klik, ze stanami default, hover, focus i pressed. Mało różnych stylów tekstowych.
> Przegląd wszystkich przycisków: strona Design „Buttony” w ED Official. Kurs i spis stanów: wątek o komponentach (decisions.md, backlog.md).
| Co | Kiedy |
|---|---|
| Wspólny wygląd, także ramka przy Go Back i View selected works | 31.12, decyzja (Piotr chce uporządkować sam) |
| Previous / Next: co jest klikalne | 31.12, decyzja |
| Osobny styl tekstowy przycisków | 31.12 |
| Spójny hover i klik **[K 12]** (kurs wymaga hover) | 31.12 |
| Komplet stanów: default, hover, focus, pressed | 31.12 (propozycja Claude) |
| Luźne linki zamienić w komponenty; strzałka przy View selected works (na razie bez zmian) | później |

## Tematy ogólne
| Co | Kiedy |
|---|---|
| **Przed publikacją:** usunąć strony testowe. Strony `/sun-creature-robocza` do `-4` (1 i 2 sprawdzone, 3 i 4 do sprawdzenia) NIE są szkicami (draft), więc weszłyby do publikacji | 31.12 |
| Obraz do udostępniania **[K 17]** (favicon ✅ 25.12, 6b-12) | 31.12 |
| Tytuły i opisy podstron **[K 16]** | 31.12 |
| Struktura i nazwy warstw: znaczniki, wrappery, kolory ze stylów, stopka jako komponent **[K 5, 6, 10, 11, 18, 19]** | 31.12, na koniec |
| Test 1920 → 390 i pełny przegląd w podglądzie **[K 7]** | 31.12, na koniec |
| Jednolita animacja tekstów przy scrollu | ustalić razem z sekcją About na Home |
| Domena, publikacja, (st.) sprawdzenie pasków Safari na iPhonie | 31.12, na koniec |
| (st.) Strona 404: jest w ED robocze, w Official jej nie ma | później |
| Język polski (dodatkowa wersja językowa we Framerze: ok. 78 zł/mies., kurs M4 4.05) | na sam koniec |
| **Do decyzji:** kiedy przebudować grafiki liniowe na dwie wspólne grubości i jeden kolor, zmieniane w jednym miejscu (opcje w backlog.md, „P2 - później”) | później (Piotr 26.12) |
| (st.) Własny kursor, przejścia między stronami | później |
| (st.) Analityka, dane dla wyszukiwarek, szybkość ładowania, press kit | później |

## Czeka na Ewę
E-mail, linki Instagram / Facebook, akceptacja opisów prac i bio, rok Kłosa, dane Słonecznego Stwora i Wszechkarmicielki,
autorzy zdjęć, lista publikacji, potwierdzenie nagród (czy są inne niż Do siebie i Herd; Entry: nagroda czy stypendium; patron: Karol czy Stanisław Stryjeński), animacja poklatkowa, logotypy, (st.) akceptacja podpisu-logo i angielskich tytułów.
