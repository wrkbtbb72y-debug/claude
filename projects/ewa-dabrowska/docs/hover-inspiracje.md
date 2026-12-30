# Hover na liście projektów (widok Grid) - inspiracje (2026-12-17)

Prośba Piotra: inny efekt hover dla kafelków na `/projects` (widok Grid, 4 kolumny z paralaksą, komponent
**work-image-reveal** `mgqTauKA6`). Obecny efekt: okienko zdjęcia rośnie o 6 px i odsłania przycięte krawędzie,
podpis przesuwa się o 6 px w lewo (szczegóły w `framer-map.md`). Wzorzec układu: Oraiste „Uneven Portfolio”.

Ocena „natywnie” = da się zrobić wariantem Hover w komponencie (skala, przesunięcie, krycie, filtry, 3D, rozmycie
tła), bez komponentów kodowych i code overrides (zasada Piotra; kurs Klika kodu nie zabrania, zob. `kurs-klika.md`).
✅ natywnie · 🟡 natywnie z ograniczeniem · ❌ wymaga kodu.

## Gdzie podejrzeć kilka efektów naraz

- **Oraiste - typy hover** (ten sam motyw co wzór układu, 5 efektów na osobnych stronach):
  Bottom Info https://oraiste.qodeinteractive.com/bottom-info/ ·
  Zoom https://oraiste.qodeinteractive.com/zoom/ ·
  Info Overlay https://oraiste.qodeinteractive.com/info-overlay/ ·
  Tooltip Info https://oraiste.qodeinteractive.com/tooltip-info/ ·
  Info Below Tilt https://oraiste.qodeinteractive.com/info-below-tilt/
- **Oraiste - inne listy:** Pinterest https://oraiste.qodeinteractive.com/portfolio/pinterest/ ·
  Interactive Follow https://oraiste.qodeinteractive.com/portfolio/interactive-follow/
- **Zbiory hoverów z prawdziwych stron:** https://www.regards.design/website-animations/hover-effects ·
  https://save.design/elements/hover-effects

## Efekty

| # | Efekt | Przykład | Natywnie? | Jak we Framerze |
|---|---|---|---|---|
| 1 | Powolny zoom zdjęcia w stałej ramce | Oraiste Zoom (skala 1,05) | ✅ | image scale 1,03-1,05, okienko clip, przejście 0,6-0,8 s |
| 2 | „Passe-partout” - zdjęcie cofa się w ramce, wokół pojawia się margines | Qode „hover inset” (przycięcie o 13 px) | ✅ | odwrotność obecnego: okienko zmniejsza się o 8-12 px z każdej strony, tło karty widać jak paspartu |
| 3 | Czarno-białe → kolor | https://vercel.com/customers; komponent https://motionblurportfoliocard.framer.website/ | ✅ | filtr Grayscale 100 % w Rest, 0 % w Hover |
| 4 | Przyciemnienie / szkło + tytuł na zdjęciu | https://yiannifive.com; Oraiste Info Overlay | ✅ | nakładka (czarna 30-40 % albo Backdrop blur) i tytuł: krycie 0 → 1 |
| 5 | Podpis wjeżdża lub podmienia się (np. tytuł → miejsce i rok) | Oraiste Bottom Info; https://fluid-card.learnframer.site | ✅ | y + krycie tekstów; ⚠ ramka tekstu z clip nie może ucinać ogonków (zasada z głównego CLAUDE.md) |
| 6 | Drugie zdjęcie / krótki film zamiast okładki | https://further.group (filmik na hover) | ✅ | druga warstwa obrazu (pole CMS, np. Portrait image albo zdjęcie z galerii) krycie 0 → 1; film - natywny Video |
| 7 | Rozmycie ruchu (directional blur) | https://motionblurportfoliocard.framer.website/ | ✅ | filtr Blur + lekki obrót i powiększenie, żeby nie było pustych rogów |
| 8 | Pochylenie 3D | Oraiste Info Below Tilt; lekcja https://framer.university/lessons/3d-reveal | 🟡 | stałe pochylenie (Rotate X/Y w 3D) - natywnie; pochylenie podążające za kursorem - ❌ kod |
| 9 | Napis przy kursorze | Oraiste Tooltip Info; https://velvele.studio (podgląd przy kursorze) | 🟡 | natywny Cursor we Framerze ze stałym napisem (np. „View”) - tak; tytuł lub zdjęcie konkretnej pracy: dla stałych linków natywnie (Custom Cursor jako zmienna komponentu, kurs M3 4.04 i 4.08), dla kafelków z CMS do sprawdzenia próbą (poprawka 2026-12-24, wcześniej „raczej ❌”) |
| 10 | Karta rośnie i odpycha sąsiadów | https://dmcg.co | 🟡 | w kolumnie (stack) karta zwiększa wysokość / gap podpisu i spycha karty niżej; przy paralaksie może szarpać - sprawdzić w Preview |
| 11 | Pozostałe karty bledną, aktywna zostaje | szablon Framera https://imprint-portfolio.framer.website/ | ❌ | przy listach CMS sterowanie sąsiadami wymaga code override |
| 12 | Atrament, WebGL, zniekształcenia | https://adrienquechon.com, https://productionportugal.com | ❌ | tylko kod |

## Propozycje pod klimat strony (ciemny, galeryjny, akcent przez zdjęcia)

- **2 + 5:** paspartu (zdjęcie cofa się o kilka px) + pod spodem pojawia się miejsce i rok. Spokojne, „muzealne”.
- **3:** zdjęcia w czerni i bieli, kolor wraca na hover - mocny efekt przy zdjęciach land-artu, ale zmienia
  wygląd całej listy w spoczynku (do decyzji).
- **6:** na hover drugie ujęcie pracy (np. detal) - pokazuje więcej, ale wymaga drugiego zdjęcia w CMS przy
  każdej pracy (wiele prac ma tylko okładkę - zob. backlog „Gallery”).

Decyzja Piotra - TODO.
