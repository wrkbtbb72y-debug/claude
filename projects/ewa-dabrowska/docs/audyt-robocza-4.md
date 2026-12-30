# Audyt strony robocza 4: warstwy, Assets, typografia, odstępy (2026-12-28)

> Robocza 4 usunięta 2026-12-30. Audyt zostaje jako historia; strona pracy to teraz `/work/:slug`.

Status: Piotr wybrał „Porządki i style tekstu” (2026-12-28). **Zrobione (nieopublikowane): A1, A3-A7, C1-C4.** A2 wycofane, C5, B i D niezrobione. Szczegóły: `decisions.md`, wpis z 2026-12-28.
Tabele niżej to stan sprzed zmian.
Sprawdzone: `/sun-creature-robocza-4` (3 breakpointy), komponenty zakładek, użycie stylów, szablonów i komponentów w całym ED Official. Preview nieoglądane.
Pasek i kreska (`zTQKmaoIC`, `LkB2eNS7J`, `FooterReveal.tsx`) pominięte: pracują nad nimi inne wątki.

## A. Bez zmiany wyglądu

| # | Co | Gdzie | Uwagi |
|---|---|---|---|
| A1 | Usunąć stack „tor napisów”, paddingi przenieść na sekcję | `ZnD2LbTpL` → `RoGdgo7Lo` | został po starym ruchu stopki; układ znów section → wrapper |
| A2 ❌ | (nie robić, zob. decisions.md) Usunąć stack „kolumna opisu (tor dla sticky)” | `fHQUCRMeU`, opis `adZLA93va` prosto do wrappera `Myy1UPk31` | szerokość 2fr (telefon 1fr) na opis; przyklejanie sprawdzić w Preview |
| A3 | „Warsaw, Poland” i „2026”: token Night → Text Black | `DL6YheCVv`, `DoOJYy2MW` | ta sama wartość koloru |
| A4 | Tytuły w Previous / Next: H2 → P | `PYqjmk9EZ`, `DxPGNFI2b` | to linki, nie nagłówki tej strony |
| A5 | Usunąć szablony „robocza 2” i „robocza 3” | `ZHcRxIssE`, `N_JvsmWJG` | żadna strona ich nie używa |
| A6 | Usunąć styl tekstu „Sans Link 2” | `QpbxdT3t6` | zero użyć w projekcie; nie ma go w notatkach, mógł go zrobić Piotr |
| A7 | Usunąć pole „Maks. szerokość tytułu” | komponent `qlfkiMeCo` | niepodpięte pod nic |

## B. Pozostałości, które wymagają decyzji

- Szablon „robocza 4” `gPOasLPSY`: nieużywany od 28.12, zostawiony jako zapas po zmianie stopki. Usunąć, gdy Piotr zaakceptuje nowy ruch stopki.
- Układ „Lista” w `JXG_7P92N` (warstwy `xNumFbOLY`, `quXbfsyEn`, pole „Układ mobilny”): używa go tylko tablica Buttony (stary wygląd zakładki). Usunąć razem z aktualizacją tablicy.
- Styl linku „Sans Link Underline” `HRmu0PwHt`: tylko szablon robocza 3 i tablica Buttony.
- Tokeny Paper i Night są w Assets podwójnie, z tą samą wartością (`qchUt9AVM` / `y2ty1fQ3X`, `qx5IP1e3g` / `y6um7al0w`). Używane na wielu stronach, więc łączyć osobno, po 31.12.
- `withFooterReveal` w `FooterReveal.tsx`: nieużywany; ruszać dopiero, gdy wątki paska skończą.

## C. Typografia

Wszystkie teksty (strony, szablony, komponenty, 3 breakpointy) mają styl, żaden nie ma ręcznych nadpisań. Stylów jest 14, po zmianach C1-C3 i A6 byłoby 10.

| # | Propozycja | Zmiana wyglądu |
|---|---|---|
| C1 | „Serif Place” (32/28/28) → „Serif Statement” (32/28/22) | tylko telefon: nazwa miejsca 28 → 22 |
| C2 | „Sans Breadcrumb” (15/15/14) → „Sans” (16/16/14) | okruszki +1 px na komputerze i tablecie |
| C3 | „Serif L 2” (42/36/32) → „Serif M” (36/32/30), jak nazwy zakładek | nazwa pracy w Details -6 / -4 / -2 px. Rozmiar 42 prawdopodobnie ustawił Piotr. Po zmianie przeliczyć `scrollMarginTop` nazwy (start animacji) |
| C4 | „2026” i „Warsaw, Poland” w jednym stylu Sans | rok przestaje być grubszy; na telefonie znika różnica 14 / 15 px |
| C5 | Serif M: interlinia na tablecie 140% → 120% | styl globalny, zmienia też Home, Work, About, stopkę |

- „Serif XS robocze” (opis pracy) zostaje: jedyny styl szeryfowy do dłuższego czytania.
- Serif Statement jest też na About, więc „(roboczy)” w nazwie i folder „fonty robocze” są nieaktualne.

## D. Odstępy (zmieniają wygląd)

| # | Gdzie | Teraz (D / T / P) | Propozycja |
|---|---|---|---|
| D1 | Tablet, galeria: pusto nad zdjęciami i pod paskiem postępu | ok. 330 px z każdej strony (okno 1080) | ok. połowa; próba w Preview, bo od wysokości zależy przesuw |
| D2 | Pod Previous / Next | 80 / 120 / 96 | 80 / 72 / 64, jak pod tytułem na górze |
| D3 | Między drugim zdjęciem a opisem | 200 / 160 / 104 | 160 / 120 / 80, jak przed zakładkami |
| D4 | Ekrany szersze niż 1680 px: dwa szerokie zdjęcia | bez limitu, tekst i zakładki do 1600 | Max Width 1600 na `IxbJJnMId` i `VwVocFS5J` |

## Zostawić, choć wygląda na nadmiar

- Kotwice: wszystkie używane (paralaksa, galeria, animacja tekstów, link Contact, zakładki).
- Maski tytułów (wjazd tekstu), „nagłówek” i „podpis” (inne odstępy, wspólna animacja).
- Galeria: szeroki wrapper i duże paddingi liczą drogę przesuwu niezależnie od szerokości okna.
- Podwójne „press (komputer i tablet)” / „press (telefon)” i dwa linki mapy: osobne warstwy dla innej liczby kolumn i kolejności.
