# Dashboard Ministerstwa Cyfryzacji (MC) - zebrane wymagania

Drugi dashboard (obok dashboardu operatora, „Dashboard 2.0” `9381:23429`) dla użytkownika z roli
**Ministerstwo Cyfryzacji**. Stan: **zbieranie ustaleń** (2026-12-08), nic jeszcze nie zrobione w Figmie.

## Źródła

- Wątek na Slacku (Ania, 2026-12-08) - lista raportów, liczniki, statusy, pola formularza weryfikacji.
- Screen modala „Zmiana statusu” weryfikacji (statusy z systemu).
- Użytkownik (2026-12-08): korekty mają 4 statusy.

## Treść

### Raporty (linki z karty „Raporty”)

1. Lista (raportów)
2. Statystyki instytucji
3. Niedopełnienie obowiązków
4. Statystyki podłączenia
5. Wysycenie hurtowe (w Figmie jest strona „Raport wysycenia zasięgów hurtowych” `6319:10496`)
6. Opcjonalnie: punkty adresowe

### Liczniki (KPI)

- Liczba weryfikacji: wszystkich / w ostatnich 5 dniach
- Liczba korekt: wszystkich / w ostatnich 5 dniach
- Weryfikacje i zgłoszenia z podziałem na statusy

### Statusy

- **Weryfikacje** (potwierdzone screenem): Nowe, W weryfikacji, Zamknięte.
  Zmiana statusu wysyła e-mail do autora zgłoszenia.
- **Korekty** (wg użytkownika): Nowa, Odebrana, W toku, Zamknięta. Kolejność przejść - TODO.

### Możliwe dodatkowe statystyki z weryfikacji (propozycja Ani, „może?”)

- „Czy informacje widoczne na internet.gov.pl są poprawne?” - tak / nie / nie wiem
- „Czego dotyczy weryfikacja danych”:
  - niepoprawne dane adresowe lub zła lokalizacja adresu na mapie
  - niepoprawna informacja o dostępie do Internetu
  - dostawca usług odmówił podłączenia do Internetu
  - inna sprawa
- (pomysł Claude) formularz ma pole „Wybierz dostawcę usług” - możliwy ranking operatorów wg liczby weryfikacji.

## Otwarte pytania (TODO)

1. „Zgłoszenia” = weryfikacje (modal mówi „autor zgłoszenia”), czy osobny obiekt?
2. Korekty - kto je składa i kto zmienia status; kolejność statusów.
3. „Ostatnie 5 dni” - kalendarzowe czy robocze; stałe czy z wyborem okresu?
4. Statystyki z pól weryfikacji (poprawność, kategoria) - wchodzą?
5. Punkty adresowe - wchodzą?
6. „Niedopełnienie obowiązków” - tylko link do raportu, czy też licznik na dashboardzie (np. liczba operatorów bez sprawozdania)?
7. Czy MC tylko przegląda, czy też obsługuje weryfikacje (kolejka „do obsłużenia”, skróty)?
8. Filtry (województwo / gmina / operator / okres)?
9. Kierunek kolorystyczny - ten sam co dla operatora (wybór „kolor” A + C vs „B+D” wciąż otwarty)?
10. Miejsce w Figmie i breakpointy (domyślnie strona „dashboard”, 1440 / 810 / 390).
