# Mapa: co zostało do zrobienia (ED Official)

> **Wersja graficzna (2026-12-23): https://claude.ai/artifact/GpWN34QkuKtWvtEXSjPLKx** - naczynia połączone, etapy, najbliższe kroki, 21 warunków kursu.
> Po zmianie punktu popraw listę niżej oraz dane w `tools/mapa/build.py` (`AREAS`, `STAGES`, `TERAZ`, `KURS`, `STAN`), uruchom `python3 build.py plik.html` (obrazek na telefon: `node obrazek.js plik.html obraz.png`)
> i zaktualizuj ten sam artefakt (slug `801b21ea-881b-456f-93b8-680f47db03a7`).
>
> Stan 2026-12-30: 64 z 88 gotowe, zostało 24 (9 Piotr, w tym 1 odłożony, 10 Claude, 5 Ewa). Od 28.12 wykreślone 12 z 35 punktów, doszło 7 nowych.
> Zebrane z rozmowy z Piotrem 22.12, `backlog.md`, `decisions.md`, pamięci projektu i planu z 19.12.
> Rzeczy zrobione pominięte. Szczegóły punktów są w `backlog.md`. To materiał do wykresu / tabeli, o którą prosił Piotr.
> Podział na „31.12” i „później” to propozycja Claude tam, gdzie Piotr nie podał terminu.
> **[K nr]** = warunek zaliczenia KLIKA (`zaliczenie-klika.md`). **(st.)** = temat ze starszej listy, przypomniany 22.12.

## Najważniejsze przed końcem 31.12 (stan 31.12)
- **Piotr:** obejrzeć nową About i logo w pasku (na żywo wersja z 30.12, 22:32); zgoda na ostatnią publikację późniejszych zmian; potem iPhone.
- **Claude:** znaczniki paska i stopki, stopka jako komponent, wrappery, ostatnie kolory, nazwy warstw, hover na pozostałych przyciskach (warunki: `zaliczenie-klika.md`, 14 z 21 spełnione). Test 1920-390 zrobiony automatycznie 31.12.
- **Ewa:** e-mail, zgoda na bio i opisy. Wiadomość do Ewy przygotowana 28.12, nie wiadomo, czy wysłana.

## Wykreślone od 28.12
Cytat na Home; „Read more” do About; zdjęcia z Dysku Ewy; animacje strony pracy sprawdzone w Preview; lista podpunktów na About (nowy układ); próby na About; zakończenie About; wyrównanie tekstu na telefonie; Previous / Next klikalne w całości; plan Basic i publikacja (29.12); linki do Instagrama i Facebooka (30.12).

## Nowe od 28.12
Practice (rysunek do Land Art, śpiewaczki; ✅ 30.12 Piotr: „Zostają, jest ok”); ocena Pełzaczy i intro na Work (✅ 30.12 Piotr: „Jest ok”); przegląd 20 opisów; ocena nowej About; tekst Themes; zgoda na kolejną publikację; iPhone / Safari.

## Home
| Co | Kiedy |
|---|---|
| ✅ Przypięty cytat, animacja słów usunięta 28.12 | 31.12 |
| ✅ Grafiki liniowe na Home i wiersze Practice: wybrany wariant A, opublikowane 27.12 | 31.12 |
| Przegląd całej strony i „latających kafelków”, korekta mentorki | 31.12 |
| ✅ „Read more” → `/about` | 31.12 |
| Oznaczenia sekcji: ukryte paski | usunięte 30.12 (zgoda Piotra) |
| ✅ Tablet: „Explore Works” wyrównane 28.12; zdjęcie zasłania „&” i tak zostaje (Piotr 30.12) | 31.12 |
| (st.) Sekcja z logotypami instytucji (wybór logotypów od Ewy) | później |
| ✅ Telefon: ucięta litera w „Drawing & Stop-Motion” poprawiona i opublikowana 29.12 | 31.12 |

## Work (lista prac)
| Co | Kiedy |
|---|---|
| ✅ Locations na telefonie: układ mobilny gotowy i opublikowany 27.12 | 31.12 |
| ✅ Nowy ruch stopki (paralaksa) na wszystkich stronach, próby usunięte 28.12; czeka na publikację | 31.12 |
| ✅ 30.12 Kłos ma rok 2026 (od Piotra) | 31.12 |
| ✅ Hover w widoku List: ostateczna wersja opublikowana, komponenty „test hover” usunięte 27.12 | 31.12 |
| (st.) Hover kafelków w widoku Grid | później |
| (st.) Dymek obok kursora na kafelku, 1-2 animacje poklatkowe zamiast zdjęć | później |

## Strona pojedynczej pracy
| Co | Kiedy |
|---|---|
| ✅ Podpunkty: zakładki Partners, Specifications, Press, Location w układach wybranych przez Piotra (28.12), czeka na publikację | 31.12 |
| ✅ Dopracować do końca **robocza 4**: docelowo wzór (szablon) stron wszystkich prac (Piotr 27.12) (`/sun-creature-robocza-4`: nowy układ na 3 rozmiarach, galeria pozioma, zakładki, Previous / Next odjeżdża z treścią, pełna stopka) | 31.12, decyzja |
| Szerokie zdjęcia: osobny kadr albo inne zdjęcie na telefon (Piotr: „później wrócimy”) | później |
| ✅ 28.12, czeka na publikację: Gdy robocza 4 będzie gotowa: przepiąć ją jako wzór podstron wszystkich prac w CMS, `/work/:slug` (Piotr 27.12; od 28.12 wspólny szablon `eXZyJj6ik`) | 31.12, po dopracowaniu |
| Zakładki Słonecznego Stwora: klient (potwierdzić Centrum Myśli Jana Pawła II), wymiary, artykuły | 31.12, od Ewy |
| Zleceniodawca do każdej pracy (zakładka Partners, z logotypem) | od Ewy |
| Sekcja o lokalizacji na 4 stronach (Herd, Słoneczny Stwór, Pełzacze, Kłos) | 31.12 |
| Opisy prac: 28.12 w CMS propozycje po angielsku w 20 pracach (z portfolio, do 420 znaków), czekają na Piotra i zgodę Ewy; 30.12 doszedł Kłos (zaakceptowany przez Piotra); przegląd 20 opisów Piotr odłożył na później (30.12); Rzeźby kameralne: opis z tekstu Piotra wpisany do CMS (zaakceptowany 30.12) **[K 3]** | 31.12 |
| Krótkie teksty: brak w 1 pracy (Państwo Gąbczakowie) **[K 3]** | 31.12 |
| (st.) 10 widocznych prac bez galerii, większość bez pionowego zdjęcia | 31.12: ukryć puste miejsca; zdjęcia później |
| (st.) Autorzy zdjęć: podpisani tylko przy Stadzie i Homo Empathicus | zebrać od Ewy |
| (st.) Filmy na stronach prac, animacja poklatkowa, znaczek kategorii, zdjęcie na hover przy Previous / Next | później |
| Previous / Next project: po najechaniu zdjęcie pracy w okienku (Piotr 24.12, „może”) | później, do decyzji |

## About
| Co | Kiedy |
|---|---|
| ✅ 30.12 (nowy układ About; otwarty tylko tekst Themes) **Dopracować listę podpunktów** (Piotr 27.12): wiersze Media / Themes / Materials. Robi Piotr | 31.12 |
| ✅ Zakończenie strony (Recognition i Taniec deszczu, 30.12) | 31.12 |
| Przegląd wg zasad kursu | 31.12 |
| (st.) Ostateczny tekst bio i autor zdjęcia Ewy **[K 3]** | 31.12, od Ewy |
| ✅ 30.12 (st.) Telefon: duży tekst wyśrodkowany | 31.12 |
| ✅ (st.) Zamknąć próby: trawa, ikonki, układ drzew (logo: zob. Nawigacja) | decyzja |
| Sekcja Publications (układ do wyboru, potrzebne linki) | termin otwarty |
| (st.) Oś czasu bio (propozycja w Figmie) | decyzja |
| ✅ 30.12 Głowa Ewy za kursorem i oddech Kłosa w intro, czeka na ocenę Piotra | 31.12 |

## Stopka
| Co | Kiedy |
|---|---|
| ✅ Prawdziwe linki do Instagrama i Facebooka, podpięte 30.12 | 31.12 |
| Instagram / Facebook: napisy czy ikony | decyzja |
| Prawdziwy e-mail (dwa miejsca: tekst i przycisk kopiowania) | 31.12, od Ewy |
| (st.) „Site credits” bez linku; Privacy Policy: czy potrzebna | 31.12 |

## Nawigacja
| Co | Kiedy |
|---|---|
| **Dopracować logo Ewy Dąbrowskiej w pasku nawigacji** (Piotr 28.12). Nowe logo wstawione 29.12, czeka na ocenę Piotra | 31.12 |
| ✅ Hover na linkach Work / About / Contact (komponent `Nav link`, 25.12) **[K 12]** | 31.12 |
| Najwęższe telefony (320 px): „Contact” ucięte w menu | 31.12 |
| Układ linków: po prawej, panel czy „talerzyk” na dole; telefon | ważne, nie na teraz |
| (st.) Ekran menu z hamburgera i blokada przewijania | po decyzji o układzie |

## Przyciski i linki (osobny temat, Piotr 2026-12-24)
> Zasada Piotra: przyciski i linki w miarę możliwości mają spójny wygląd oraz spójne zachowanie na hover i klik, ze stanami default, hover, focus i pressed. Mało różnych stylów tekstowych.
> Przegląd wszystkich przycisków: strona Design „Buttony” w ED Official. Kurs i spis stanów: wątek o komponentach (decisions.md, backlog.md).
| Co | Kiedy |
|---|---|
| Wspólny wygląd, także ramka przy Go Back i View selected works | 31.12, decyzja (Piotr chce uporządkować sam) |
| ✅ Previous / Next: klikalna cała ramka | 31.12, decyzja |
| Osobny styl tekstowy przycisków | 31.12 |
| Spójny hover i klik **[K 12]** (kurs wymaga hover) | 31.12 |
| Komplet stanów: default, hover, focus, pressed | 31.12 (propozycja Claude) |
| Luźne linki zamienić w komponenty; strzałka przy View selected works (na razie bez zmian) | później |

## Tematy ogólne
| Co | Kiedy |
|---|---|
| ✅ Plan Basic, dwie publikacje 29.12 | 31.12 |
| Ostatnia publikacja: na żywo jest wersja z 30.12, 11:31; późniejsze zmiany czekają na „tak” Piotra | decyzja, przed 31.12 |
| ✅ 30.12, czeka na publikację: strony testowe usunięte (robocze 1-4 Solar Creature, kopie Home, `/work-archive`) | 31.12 |
| ✅ Obraz do udostępniania **[K 17]** (30.12, złota twarz; favicon 25.12), czeka na publikację | 31.12 |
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
E-mail, akceptacja opisów prac i bio, dane Słonecznego Stwora i Wszechkarmicielki,
autorzy zdjęć, lista publikacji, potwierdzenie nagród (czy są inne niż Do siebie i Herd; Entry: nagroda czy stypendium; patron: Karol czy Stanisław Stryjeński), animacja poklatkowa, logotypy, (st.) akceptacja podpisu-logo i angielskich tytułów.
