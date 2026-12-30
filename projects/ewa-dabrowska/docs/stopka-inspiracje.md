# Sposoby wjeżdżania wysokiej stopki - przykłady (2026-12-27)

Prośba Piotra: przykłady stron z różnymi sposobami wjeżdżania stopki wysokiej na cały ekran lub jego część.
Sprawdzone na żywo przy 1200 × 750 i 390 × 780. Zrzuty: pliki projektu, `ewa-dabrowska/stopka-wjazd/`. Wybór sposobu: Piotr (jeszcze nie zdecydował).

| Ruch | Przykłady | Telefon | Framer bez kodu |
|---|---|---|---|
| 1. Odsłonięcie (stopka stoi, strona odjeżdża) | nueve.gr, soul-kabarza.webflow.io, seabrook.studio (widziane tylko na telefonie), obecna `/work` | Nueve tak samo; Soul Church na telefonie ma zwykłą stopkę (jest wyższa niż ekran) | tak, działa na `/work`; stopka musi mieścić się na ekranie |
| 2. Nakrycie (strona stoi, stopka wjeżdża na nią) | próba na Work (usunięta 28.12); zewnętrznego przykładu nie znaleziono | tak samo | tak, działa na próbie |
| 3. Paralaksa treści + rozjaśnianie | 1stdecember.com/about, codebyjesse.com | tak samo | tak, **wybrane 28.12, na wszystkich stronach ED Official** (stopka jedzie za stroną) |
| 4. Animowany wielki napis | footer.learnframer.site, letude.group, noxediem.ch/en | tak samo | „CONTACT” tak (wg framer.university); reszta niesprawdzona |
| 5. Kształt (malejące koła) | footer-scroll-animation.learnframer.site | tak samo | tak (wg framer.university) |
| 6. Długa scena wyższa niż ekran | elef.studio | tak, ale stopka ma ponad 2 ekrany | raczej tak, niesprawdzone |

Rekomendacja Claude'a: ruch 2 na `/work` (mapa zostaje w miejscu), ewentualnie z delikatnym rozjaśnianiem z ruchu 3. Napisy i koła (4, 5) za głośne do spokojnej strony galeryjnej.

Decyzja Piotra (28.12): nie nakrycie (ruch 2). Locations ma odjeżdżać do góry; ruch 3 przyjęty i wdrożony na wszystkich stronach.
