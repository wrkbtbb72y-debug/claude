# Modale - propozycja systemu (2026-12-21, do akceptacji)

Figma (oryginał): strona „Modale” `11969:53922`. Na górze ramka „Screeny istniejących modali (kronika-dev)” `12077:79`
(kolekcja użytkownika: 3 screeny od Michała S. z 11.12 + 7 od Dominika G. z 30.12; screeny przycięte do modalu z marginesem tła 24 px, nad każdym nazwa i miejsce występowania, rzędy: Zgłoszenia, Wnioski i instytucje, Obiekty, Menu),
pod nią „Propozycja systemu modali” `11976:2`.

## Inwentarz (lista Dominika G., Slack 30.12)
Sidebar: Menu 2 - hamburger (menu mobilne). Popover: Menu 2 - zmiana języka po zalogowaniu.
Modale (w nawiasie: jest screen w Figmie):
- Użytkownicy /admin/users: Usuń konto użytkownika; Wyproś z jednostki (po rozsunięciu wiersza)
- Edycja uprawnień użytkownika: Wyproś z jednostki
- Członkowie jednostki /institution/users: Usuń członka z jednostki; edycja uprawnień członka: Wyproś z jednostki
- Zaproszenia jednostki: Wyślij zaproszenie ponownie; Anuluj zaproszenie
- Instytucje /admin/institutions: Opublikuj dane; Ukryj dane; Zablokuj instytucję (screen); Odblokuj instytucję
- Zarządzanie zgłoszeniami /admin/cases: Podejmij (screen); Akceptuj (screen); Odrzuć (screen)
- Wnioski o rejestrację (lista i szczegóły): Zaakceptuj wniosek (screen); Odrzuć wniosek
- Źródła danych (lista i szczegóły): Usuń źródło danych
- Zarządzanie obiektami /admin/objects i Obiekty instytucji: Usuń, Publikuj, Cofnij publikację (screeny - zaślepki)
- Moje zgłoszenia: Szczegóły zgłoszenia; Anuluj zgłoszenie; Dodaj zgłoszenie
- Moje adnotacje: Usuń adnotację
- Profil: Usuwanie konta („Tak, usuń konto”); Wyloguj mnie ze wszystkich urządzeń
Źródło: wątek ze Slacka (Michał: kolory przycisków w modalach, przyciski po prawej, padding, osobne zadanie na modale).

## Co jest nie tak w obecnych modalach (screeny)
- 3 różne układy stopki: przycisk na białym (Zablokuj), na białym z kreską (Zaakceptuj), szara stopka z Anuluj + akcja (Akceptuj zgłoszenie).
- „Anuluj” jest tylko w jednym modalu; w pozostałych tylko X.
- Pytanie „Czy na pewno…” raz pomarańczowe (spoza palety), raz czarne; raz nad kreską, raz pod.
- Kolory akcji: czerwony #9A1C31 (OK), zielony z obwódką focus (wygląda jak stan focus na stałe), czarny.
- Pola: textarea z systemową ramką (inset), inne pola płaskie; różne paddingi (ok. 24-40).

## Propozycja
**4 typy:** 1. Potwierdzenie (480) · 2. Formularz (640) · 3. Akcja nieodwracalna (640) · 4. Informacja (480).

**Budowa (zawsze ta sama):** Nagłówek (tytuł H4, przycisk X 44×44 z ikoną lucide/x 24) → Treść → Stopka.
- Stopka zawsze szara #F6F6F6 z kreską u góry 1 px #1A1A1A 10 %, przyciski **po prawej**, kolejność: Anuluj (Secondary) → akcja (Primary). Typ 4: jeden przycisk „Zamknij”.
- Pytanie „Czy na pewno…” to **ostatni akapit treści** (Body 3, czarny), nie w stopce - rozwiązuje problem „tekstu nad przyciskami”. W typie 3 pytanie czerwone #9A1C31 z ikoną lucide/triangle-alert 20.
- Przyciski: komponent „Przycisk CTA 46 px” (Hug). Jeden wypełniony przycisk na modal.
- **Etykieta przycisku akcji = sam czasownik** (decyzja użytkownika 2026-12-30): „Zaakceptuj”, „Zablokuj”, „Usuń” - nie „Tak, zaakceptuj wniosek”.
- **Kolor przycisku akcji:** czarny #1A1A1A = domyślny/neutralny; zielony #15682D = **każda akceptacja** („Akceptuj”, „Zaakceptuj” - decyzja użytkownika 2026-12-30); czerwony #9A1C31 = usunięcie/blokada (nieodwracalne). Hover jak w palecie (#333333 / #115525 / #7E1728). Bez stałej obwódki focus.
- Bez zaokrągleń, cień 0/8/32 czarny 16 %, nakładka #1A1A1A 50 %.

**Odstępy:**
| | Desktop Large / Small / Tablet | Mobile |
|---|---|---|
| szerokość | 480 (typ 1, 4) / 640 (typ 2, 3) | 358 (ekran − 2×16) |
| padding boczny | 32 | 20 |
| nagłówek (góra) | 22 (X 44 px z prawej, padding 20) | 14 (padding prawy 8) |
| tytuł → treść | 16 | 12 |
| odstęp w treści | 24 | 24 |
| treść → stopka (dół) | 32 | 24 |
| stopka góra/dół | 20 | 16 |
| przyciski | obok siebie, odstęp 12 | jeden pod drugim, Fill, akcja na górze |

## Do zrobienia, jeśli propozycja przejdzie
- Na makietach kolor zielony/czerwony to nadpisanie wypełnienia instancji CTA 46 - komponent na „Buttons” potrzebuje właściwości Kolor (Czarny/Zielony/Czerwony) i stanów hover.
- Komponent „Modal” (warianty typów i Mobile) na stronie „Buttons” lub „Modale”.
- Brak komponentów: checkbox i pole wielowierszowe (textarea) - w makiecie checkbox to ramka, „Komentarz” to zwykłe pole.
