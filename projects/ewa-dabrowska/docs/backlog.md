# Backlog

> Wyniki audytu z 2026-11-14 + plan rozbudowy. P0 = blokuje publikację, P1 = ważne, P2 = później.
> Odhaczaj `[x]` i dopisuj datę.
>
> **[KLIKA]** = punkt wymagany do zaliczenia kursu KLIKA — pełna lista i statusy: `docs/zaliczenie-klika.md`.

## Na 2 stycznia 2027 (odłożone przez Piotra 1.01 wieczorem)

- [ ] 🟡 **About, nowy układ na tablet (ED nowy roboczy):** przewinąć w Preview 820x1180 i 1180x820 (długość sticky, ciemnienie słów), potem ocena Piotra i dopiero na jego słowo przeniesienie do ED Official (usunąć tam też `trigger text artist` `mlgmMWRUL`). Szczegóły: decisions.md, 2027-01-02.
- [ ] 🟡 **About, wspólny charakter komputera, tabletu i telefonu (Piotr 2.01, 02:00 UTC), czeka na wybór, we Framerze nic nie zmienione.** Obrazek: pliki projektu `ewa-dabrowska/about-tablet/about-komputer-propozycja.jpg`. Komputer jak tablet: The Artist zdjęcie 57 % x 760 (max 90vh); Materials tekst nad zdjęciem, 57 % od prawej, zdjęcie 100 % x 680 (max 80vh, kadr Y 80 %); Media zdjęcie 100 % x 680 (kadr Y 100 %), tekst pod nim 47 %; Biography kolumny 1:1, zdjęcie 640, gap 40; sekcje padding 80/80, bez min. wysokości i spacerów; bez paralaksy. Druga opcja: tablet w zygzak ze zdjęciami ok. 70 % szerokości.
- [x] ✅ 2.01 Piotr „Ok”: About, komputer, dwa mniejsze odstępy w ED nowy roboczy (decisions.md, 2027-01-02). Do przewinięcia w Preview.
- [ ] **Home, hero na tablecie (ED Official): „Explore Works” wchodzi na grzywę stwora** (ok. 30 px na iPadzie w pionie). Nic nie zmieniać bez wyboru Piotra. Opcje: sam napis ok. 76 px w prawo, pod literę „S” (polecane); stwór ok. 36 px w lewo; cały tekst ok. 36 px w prawo. Symulacje: folder projektu `ewa-dabrowska/hero-tablet/`.
- [ ] **Home, druga sekcja na iPadzie: obrazy skaczą przy scrollu (ED Official).** Piotr sprawdza najpierw po wyłączeniu trybu niskiego zużycia energii. Jeśli dalej skacze, wybór poprawki A lub B; przyczyna i opis: decisions.md 2027-01-01. 2.01: wygładzenie ruchu wypróbowane i cofnięte (rozjeżdżało układ przy scrollu). Następna opcja, do decyzji Piotra: ukryć blade zdjęcia w tle na tablecie.
- [ ] **Home, druga sekcja na tablecie wydaje się dłuższa (pytanie Piotra 1.01).** Piotr 2.01, 00:12: skrócić na tablecie „jutro”, czyli 2.01 w ciągu dnia. `scroll track` `KWZ3Trn6Y` ma wszędzie 330vh, ale iPad w pionie jest wysoki: ok. 3890 px scrolla (ekran 1180) wobec 2640 (komputer 800) i 2430 (telefon 735). Droga zdjęć jest stała w px, więc przednie jadą ok. 0,9 px na 1 px scrolla (komputer 1,33, telefon 1,22). Propozycja: ok. 280vh tylko na Tablet; razem z tym przeliczyć `trigger photos pinned` `Gzw5d78js` (230vh → 180vh) i `trigger photos exit` `v2ApLIm7d` (115,15 %), sprawdzić też iPada poziomo. Od 2.01 front 2 jest na tablecie ukryte, więc końcówka sekcji jest prawie pusta: sprawdzić, czy 280vh wystarczy.

## Po porządkach w nazwach (31.12)

- [x] Nazwy warstw po angielsku, zbędne triggery i Scroll Section usunięte (decisions.md 2026-12-31).
- [x] ✅ 31.12 Preview, komputer: animacje przy scrollu na Home, Work, stronie pracy i About działają.
- [ ] Po publikacji, telefon, strona pracy: otworzyć Specifications, potem Press. Strona ma wrócić do początku zakładek, nie na samą górę (w Preview skacze na górę, linki do sekcji tam nie działają).
- [x] Ukryte pozostałości listy na Work usunięte 31.12.
- [x] Usunąć komponenty Row Hover Old i Row Curtain razem ze stroną Mobile Bar Test.

## About: przegląd zbędnych warstw i układu (30.12; Piotr 14:44 „Tak” na A, zdjęcia i nazwy; reszta C po 31.12)

**A. Do usunięcia (nic z tego nie korzysta, sprawdzone w całym projekcie):**
- [x] ✅ 30.12 `BBmnQHjWT` „Phone” obok strony: stara kopia strony pracy, 107 warstw, nie renderuje się
- [x] ✅ 30.12 `p1gyit0Pu` „Stado” i `PYMHpTI7A` „Kłos” obok strony: luźne instancje (komponenty `w9ssB21Sv`, `sqDUJloxZ` zostają, są na „grafiki”, Stado też na Work)
- [x] ✅ 30.12 `sOzy0dxTQ` nieruchomy Kłos w intro, ukryty na 3 breakpointach (zastąpiony przez `VZAaMlhoJ`)
- [x] ✅ 30.12 12 ukrytych gałązek w brzozach `vXB33q4DY`, `MeCt7yK6e`, `vGrzVT_CS`, `HfGbEw9aN` (niewidoczne na 3 breakpointach)
- [x] ✅ 30.12 w komponencie `s6HLGVkdg`: 8 nieużywanych wariantów A1a-A7b; potem `GgzfjtINm` „Brzoza 4” i `plIUnxd1e` „Krzew 2” (ukryte w Obecny i Variant 10). Używany jest tylko Variant 10 (About, „grafiki”); „Obecny” to wariant główny, musi zostać

**B. Wygląda na zbędne, ale potrzebne:** wszystkie triggery (14 słów + lead end + 5 paralaks, każdy jest celem efektu); `BeQc1mzZ9` lead (telefon) i `GdtsBTEi_` słowa (desktop/tablet); `tRXgxf0vr` i ukryte kreski Ewy w Variant 10 (powrót do wersji bez ruchu głowy); `k0Nf83t64` pusty środek intro; `aUHSydwBp`, `b2ZsfIz42` odstępy; `ysBip4qVg` kotwica contact; `tUPDRXbMx` pasek gradientu (próba, czeka na ocenę Piotra).

**C. Uproszczenia układu (wygląd bez zmian):**
- [x] ✅ 30.12 zdjęcia: `WAdpcFniF`, `E5lbcwQlH`, `k0TAt8zc8`, `t8WX41IOm` „obraz” nie ruszają się już w ramkach (wszystkie krawędzie 0), więc fill i alt mogą przejść na ramkę: -4 warstwy, ryzyko małe
- [ ] `jAZaYrdzh` „Rain Dance - miejsce w układzie”: pozostałość po Scroll Speed; `D1FLDcjKU` „Materials photo”: ramka na jedną warstwę. Ryzyko średnie (szerokości na 3 breakpointach i paralaksa), po 31.12
- [ ] `L0FGva3Pn` + `zO2OSY8DD` w intro to dwa stacki o tej samej roli: połączyć, ryzyko małe, po 31.12
- [x] ✅ 30.12 nazwy po starych funkcjach (`vdb4HR0K3` „Tekst (sticky)” zostaje, bo sticky działa): `sVOemVdl1` „przycina tylko z lewej”, `a2luhp19d` „ruch jak na Home”; Scroll Section `photo-artist`, `photo-studio`, `photo-rain-dance`, `photo-portrait`, `rain-dance-slot` niczego nie obsługują
Struktura main > section > wrapper zgodna z kursem we wszystkich 7 sekcjach.

## Home: przegląd zbędnych warstw i audyt z kursem (30.12, A, D i E zrobione za zgodą Piotra; nieopublikowane)

Pełny audyt: https://claude.ai/artifact/LypuoKT2N7Ri6Ru8bjeRuX. Obrazek rzeczy obok strony: pliki projektu `ewa-dabrowska/home-przeglad/smieci-obok-strony.png`. Szczegóły zmian: decisions.md 2026-12-30.

**A. Do usunięcia (nic z tego nie korzysta):**
- [x] obok strony: `ncAV3y8gs` (z `dLud0gun1`), `Vtct7aCcQ`, `Y5qcuTtCO` „fcsef”; nad stroną: `G_rqs_NjS` „nav-bar-scroll” z gradientem `w0JTswmlR` (top -729, tag header)
- [x] ukryte na 3 breakpointach, zastąpione linkiem ze strzałką `wci2F3QUS`: `eBvZBRowr`, `FkWyMEgp5`, `W74JUWfVp`; `dFlKp6nsT`, `uQzebqCsa`, `zVbjLx00C`

**B. Usunięte za zgodą Piotra (30.12):** ukryte paski `ZdUJ_Njfj` Explore bar i `ajV8mxNu0` About bar oraz `ZUgX9K6iw` „trigger bar hide”.

**C. Potrzebne, nie usuwać:** `yyaPbmokz` Back 1 (tylko telefon); `VUAx8N174`, `r0up37TxB`, `v6ihzv4kH`, numery 01-04 (ukryte tylko na telefonie); wszystkie pozostałe triggery, anchory i spacery.

**D. Zgodność z kursem, bez zmiany wyglądu:**
- [x] tagi: `s4sW0h3St` main, `m7co9cwAL` i `dQYZirZP5` section; `vpPlstIgh` H1 na P; `k_RGUPMD5` H3 na H2
- [x] podwójny link: zdjąć z ramki `TKyIamanV` (zostaje na `FmsctfxQ7`); podpisy zdjęć na wysokość Fit; rysunki Practice Aria Hidden
- [x] paddingi do wielokrotności 4: `iRHoJAOY3` (D 19,8 / T 14,2, 15, 239,04 / P 16,4, 8,4), `WBZmTzWqw` T 250, gap `rcotfbjpO` P 47. Wyjątki: 1-8 px przy rysunkach Practice, right 43 w `jmG4wNrd5`

**E. Struktura (osobna zgoda, potem Preview):**
- [x] usunąć `aQvhOQl2i` footer-reveal-wrap i ramkę bez nazwy `a75O809_M` (na telefonie przycina zdjęcie 311 do 276 px)
- [x] `cMqXr8Vbj` jako section (padding 40 / 24 / 16), `rcotfbjpO` jako wrapper (max 1600); max width z `m7co9cwAL`

**F. Później:** wiersze Practice i zdjęcia z podpisem jako komponenty; podpisy zdjęć po angielsku (teraz 3 PL + Herd); linki ze zdjęć do stron prac.

## ⚠ NAJPIERW, PRZED PUBLIKACJĄ (2026-12-28)
- [x] Home, About: dłuższy sticky cytatu przeniesiony na Home (30.12, nieopublikowane).
- [x] Usunąć stronę próbną `/home-about-proba` (usunięta 2026-12-31).
- [x] ✅ 29.12 na żywo nie zachodzi (obecne i robocze About). About na tablecie (ok. 814 px): pień drzewa po lewej zachodzi na nagłówek „A Sculptor Working…” (Preview 28.12).
- [ ] Pasek nawigacji przy szerokości 320 px (najwęższe telefony): „Contact” wychodzi poza ekran (widać w Preview na stronie pracy, 28.12).
- [x] ✅ 29.12 naprawione, nieopublikowane (link `/#page-top`). Kliknięcie logo na przewiniętej Home nie wraca na górę strony (Preview i żywa strona, 1200 px, 29.12; link `/#hero`).
- [ ] (30.12 Piotr przyjął wygląd i ruch, zostaje tylko Safari) Practice na Home: obejrzeć w Preview i w Safari ruch śpiewaczek i dzika (animacja w SVG, `decisions.md` 28.12).
- [ ] (30.12 Piotr przyjął ruch postaci, zostaje tylko Safari) Work, intro: ruch większej świnki - sprawdzenie w Safari (`decisions.md` 30.12).
- [ ] Nowa skala Serif (M, S, L) wprowadzona na próbę: Piotr ogląda. Sprawdzić w Preview ciemniejący lead na About i start animacji nazwy pracy na tablecie.
- [x] Dwa style miały nazwę „Serif XL”: styl hero (132 px) to od 28.12 Serif XXL.

## Po publikacji 29.12
Opublikowane za zgodą Piotra, wyniki w `decisions.md` (2026-12-29).
- [x] ✅ 29.12 Druga publikacja: poprawka uciętej litery w „Drawing & Stop-Motion” na telefonie i nowszy ruch Materials na roboczej About.
- [ ] Safari i iPhone Piotra: białe paski, przewijanie, filmy, płynność animacji.
- [ ] Work, tablet ok. 814 px: mały dzik po prawej lekko wychodzi za margines.
- [ ] Przy podpinaniu własnej domeny: sprawdzić widoczność w wyszukiwarkach (adres framer.app ma `noindex`).

### Do potwierdzenia przez Ewę (teksty są już na żywo)
- [x] Pełzacze: wersja `1221:2` wstawiona wszędzie we Framerze (hover, strona pracy, Locations, archiwum, „grafiki”), nieopublikowana (`decisions.md` 30.12).
- [ ] 20 opisów prac: Rain Dance, Herd, All-Nourisher, Planetnik, Little Flames, Animal, Leaves, Crawlers, Reconstruction of a Tree, Nursing Mother, Whirling, Micro voyagers, Singers from Cered, Trace, Owl Spirit, Kropemann, To Myself, Mr and Mrs Sponge, Billboard, New Species. Do przejrzenia PL / EN: https://claude.ai/artifact/Rh3HedY8xfe4oAywHPyiQD
- [ ] Czy All-Nourisher należy do „Nourbody”.
- [ ] Solar Creature: opis, role partnerów (Organiser / Organiser / Partner), zgoda na logotyp Centrum Myśli Jana Pawła II.
- [ ] Robocza About: angielskie bio, ENTRY (nagroda czy stypendium), La Forêt Monumentale (udział w konkursie, nie nagroda), zdjęcie z pracowni.
- [x] Ear of Grain: miejsce to Stary Bubel (Piotr, 30.12); „Bug Meadow” zostaje w Locations.

## Zdjęcia do wszystkich prac (2026-12-29)
**Jedna lista: `lista-zdjec.md`** (podmienić, dodać, znaleźć, podpisy). Nowe braki dopisywać tam. Wybór zdjęć i grafik: `content/wybor-zdjec-i-grafik.json`.
- [ ] Poprosić Ewę o oryginały zdjęć z listy.
- [x] Zgody na zdjęcia: Piotr ma wszystkie (29.12). Zostają podpisy z końca listy: Kaja Tarłowska, A. Aubry.
- [x] Folder wetransfer/images: dodane Kłos, Pełzacze, Herd, 2 zdjęcia Kai Tarłowskiej i ukryta Obsesja (`decisions.md` 28.12).
- [ ] Powtórki i drobne błędy zdjęć w CMS (Rzeźby kameralne, Słoneczny Stwór, obrócone zdjęcie Państwa Gąbczaków): Piotr jeszcze nie zdecydował.
- [ ] Obsesja (ukryta, Draft): rok 2014 czy 2015, tytuł angielski, opis, wymiary, miejsce, podpis zdjęć.

## Home, wiersze Practice (2026-12-28)
- [x] (2027-01-01) numerki 01-04 wyłączone na wszystkich szerokościach (`decisions.md` 2027-01-01).
- [x] ✅ 2026-12-28 Sculpture: wersja A na Home.
- [x] ✅ 30.12 Piotr: rysunek w wierszu Land Art zostaje taki, jaki jest. Wcześniej: wybór rysunku do Land Art (D-G); animacja ślimaka zrobiona 28.12 (H, rysowanie); wysokość wierszy na komputerze i tablecie ustawił sam (ok. 109 px); potem wdrożyć i sprawdzić w Preview. Szczegóły: `decisions.md` 2026-12-28.
- [x] ✅ 30.12 Piotr: zostają bez kręgów. Śpiewaczki z samym ruchem ust są na Home: Piotr ogląda w Preview i decyduje, czy zostają tak, czy z kręgami (J-L).

## Przed publikacją: adresy stron (2026-12-28)
- [x] ✅ 29.12 `/work` i `/about` przywrócone i opublikowane (`decisions.md`).

## Jedna rysowana strzałka (2026-12-28)
- [x] Hover „Explore Works”: grot jedzie do przodu, ogonek lekko się skraca (komponent `wci2F3QUS`).
- [x] ✅ 30.12 Piotr: „Jest dobrze, jak jest.” Home, tablet: zdjęcie w Hero zasłania „&”, zostaje bez zmian.
- [ ] Po obejrzeniu przez Piotra w Preview: usunąć ukryte `eBvZBRowr`, `W74JUWfVp`; podmienić przykład na „Buttony”. Ten sam hover dla „Read more” i „View selected works”: zrobione 2026-12-28.
- [x] „Explore Works” i „Read more” na Home.
- [x] „View selected works” i przykłady na stronie Design „Buttony”.
- [ ] Po akceptacji strzałki usunąć ukryte: `FkWyMEgp5` (stara strzałka), `uQzebqCsa` (podkreślenie Read more). Sprawdzić w Preview.

## PRZEGLĄD TEMATÓW - ED Official (2026-12-19, lista Piotra)

> **Skrót według stron i terminów: `mapa-do-zrobienia.md`, [mapa graficzna](https://claude.ai/artifact/GpWN34QkuKtWvtEXSjPLKx) (2026-12-23).** Nowe punkty dopisuj w obu miejscach.

> Skrót wszystkich otwartych wątków, pogrupowany tematycznie. Szczegóły w sekcjach niżej. Termin: do 31.12.2026 strona gotowa do publikacji i zaliczenia.

**1. Strony**
- **Strona pojedynczego projektu - PRIORYTET NR 1** (klik w kafelek / nazwę na `/projects`). Jedyna brakująca podstrona.
- Wygląd listy projektów w widoku List na `/projects` - w tym przemyśleć animację po najechaniu na wiersz (teraz wysuwa się czarne tło; Piotr nie jest pewien, czy to najlepsze rozwiązanie, 2026-12-19).
- Nie robimy: Contact (link przewija do stopki), Press, Film / Performance, Exhibitions.

- [x] ✅ 2026-12-26 Intro Work na telefonie: wariant E wdrożony i opublikowany, szkice usunięte (`decisions.md`).
- [x] ✅ 2026-12-26 Obrazek Stwora na telefon: brzozy, krzew i trawa z About, opublikowane (`decisions.md`).
- [ ] Najmniejsze telefony (320 px): „Contact” w menu ucięte; na Work brzoza tuż pod nagłówkiem, krzew lekko za kreską.

**2. Nawigacja (menu)**
- [ ] **Dopracować logo Ewy Dąbrowskiej w pasku nawigacji** (Piotr, 2026-12-28, rozmowa głosowa). 29.12: nowe logo od Piotra wstawione do paska, nieopublikowane, czeka na jego ocenę. Powiązane: nieużywany wariant paska „Navi black - logo odręczne” `WyPiokuKx`, zostawiony do jego decyzji; nie usuwać przed zamknięciem tematu.
  - 2026-12-31: obecne logo z paska wstawione do Figmy jako edytowalne krzywe: strona `buttons`, ramka „logo Ewa Dąbrowska (do poprawek)” `1223:2` (krzywe `1223:3`), na prawo od makiety „nowe” `1222:10`. Piotr sam wprowadza drobne korekty. **Gdy powie, że skończył:** wyeksportować SVG z Figmy, przygotować wersję do paska w proporcji 5,5 : 1 (wzór: `content/logo/logo-navi-2026-12-29.svg`) i podmienić maskę `SIXiKVQsIL1HaO6msCYYScdXrE.svg` w ED Official: Navi Top `CyqmIFAYB` (każdy wariant osobno) oraz Mobile Menu `pd_YS2gVy` i `qbA_QVJUr`. Wcześniej we Framerze nic nie zmieniać.
  - 2026-12-31 (prośba Piotra: logo „w kreskach”, z regulowaną grubością): pod wersją z krzywych ramka „logo Ewa Dąbrowska - linie” `1224:2`, 17 linii (stroke 13, zaokrąglone końce), kopia `content/logo/ewa-dabrowska-logo-linie.svg`. Linie idą środkiem obecnych liter (różnica od obecnego logo do ok. 1 px przy szerokości 1863 px). Do podmiany na stronie wziąć tę ramkę, którą Piotr poprawi (najpewniej linie); przy wersji z linii eksport SVG może zostać na stroke, maska we Framerze działa tak samo (tak było w `logo-navi-poprzednie.svg`).
  - 2026-12-31, 16:37 (Piotr): podmiana logo w nawigacji na jego wersję `1222:12` **zatrzymana i cofnięta** („zatrzymaj to, co robisz i usuń”). W ED Official jest poprzednie logo (maska SVG), nic nie opublikowane.
  - 2026-12-31 (prośba Piotra): **nowy napis z obrazka** `1222:35` przerysowany na linie: ramka „logo Ewa Dąbrowska - linie z obrazka” `1227:2` na prawo od obrazka (strona `buttons`), 18 linii, stroke 12,3, zaokrąglone końce; różnica od obrazka do ok. 1 px przy szerokości 1813 px. Kopia: `content/logo/ewa-dabrowska-logo-linie-z-obrazka-2026-12-31.svg`. ✅ 31.12 wstawione do nawigacji na prośbę Piotra (nieopublikowane, czeka na jego ocenę; `decisions.md`).
  - Logo ustalone (Piotr 31.12), w pasku jako maska SVG. Zmiana grubości linii: opis w `docs/design-system.md`.
  - [x] Porządki w ED Official: nieużywane rzeczy usunięte 31.12 za zgodą Piotra (`docs/decisions.md`, 2026-12-31, „Logo jako maska”).
- Ekran menu po kliknięciu w hamburgera - 3 pozycje: Projects (lub Work) · About · Contact (→ stopka bieżącej strony).
- Przy menu: blokada przewijania strony, gdy menu jest otwarte.
- Uwagi mentorki KLIKA: nawigacja dostępna przez cały scroll; pasek „Explore projects” nie może wyglądać jak nieklikalny przycisk.
- 21.12 Piotr: wszędzie „Work”, nigdzie „Projects” (decisions.md 2026-12-21). Zrobione: „Selected Works”, menu „Work”, „Explore Works”, nazwy warstw, adres /work i kotwice. Do zrobienia: sprawdzić w Preview.
- **Układ linków w nawigacji - ważne, nie na teraz** (Piotr, 2026-12-22, rozmowa głosowa): zostawić trzy linki po prawej, zrobić wsuwany panel, czy „talerzyk” z trzema linkami na środku dolnej krawędzi ekranu jak na carolinahess.com. Jeśli ta ostatnia wersja, najpierw poszukać inspiracji bliższych tej stronie. Na telefonie linki słabo się mieszczą - sprawdzić.

**3. Treści i multimedia**
- Filmy (YouTube / od Ewy) na wybranych stronach projektów.
- Animacja poklatkowa na stronie projektu, którego dotyczy; 1-2 animacje zamiast zdjęć w kafelkach (widok Grid).
- Publikacje / artykuły o Ewie - jako sekcja Publications na `/about` (Piotr, 2026-12-22, zob. 3a); osobna podstrona nie teraz.
- CMS: opisy prac do akceptacji Ewy, brak zdjęć pionowych i galerii w części prac.

**3a. About**
- [ ] **Dopracować listę podpunktów** (Piotr, 2026-12-27, rozmowa głosowa). Przyjęte: chodzi o wiersze Media / Themes / Materials. Pracuje nad tym Piotr.
- [x] ✅ 2026-12-29 Układ About wybrany i zbudowany na `/about-robocza` (`udbQn9qUn`, `decisions.md`).
- [x] ✅ 30.12 Nowe About jest oficjalną stroną `/about` (stara usunięta).
- [ ] About: czy wyśrodkować duże teksty i przenieść Taniec deszczu pod listę także na desktopie (pytanie do Piotra 30.12).
- [ ] About po publikacji: sprawdzić link Contact (w Preview nie przewija, na żywej starszej wersji działa; ustawienia poprawne).
- [ ] About: decyzja o Themes (tekst w decisions.md, 30.12) i o trzech kopiach obok strony (Stado, Kłos, Phone).
- [ ] About: znaleźć nowe miejsce dla rysunku świni z prosiętami (All-Nourisher, ukryty 29.12: `PS1CJ6KKO` komputer i tablet, `lPtX8rpHc` telefon).
- [ ] About: Piotr ocenia nowy ruch na próbie w Materials; potem Media, Biography, Recognition (`decisions.md` 29.12).
- [ ] Kłos: mały rysunek na kafelkach (`sqDUJloxZ`) ma linki wchodzące do środka; zapytać Piotra, czy też poprawić. Makiety w Figmie (`1037:86`, `1037:87`) mają stare linki i brzozy.
- [ ] About, do Ewy: akceptacja angielskiego szkicu bio (`content/bio.md`) i pytania o nazwy nagród; oryginał zdjęcia z pracowni w Orońsku (obecne jest przerobione w Gemini) i autorzy obu nowych zdjęć.
- Oś czasu bio w Figmie - do akceptacji; przejrzeć przykłady stron About.
- **Przed publikacją / 31.12** (Piotr, 2026-12-22; wcześniej „na później”): urozmaicić trzy wiersze z kreskami Media / Themes / Materials na `/about`. Pomysł do ustalenia, we Framerze nic nie zmieniać bez zgody.
- Przejrzeć `/about` pod kątem zasad kursu, lista w `zasady-klika-struktura.md` (Piotr, 2026-12-22).
- Sprawdzić w podglądzie: ciemniejące słowa przy scrollu (tempo), kok Ewy, tekst „drawing on light materials”.
- Próby do decyzji: odręczne logo w nawigacji, trawa, ikonki, szklane etykiety.
- Pod Materials za dużo pustego miejsca; na telefonie wyrównanie dużego tekstu.
- **Sekcja Publications na `/about`** (Piotr, 2026-12-22, rozmowa głosowa): dodać sekcję z linkami do artykułów, wywiadów i filmów z Ewą. Układ otwarty, Piotr się zastanawia. Propozycja Claude (bez zgody Piotra): lista wierszy jak widok listy na `/work` (rok, tytuł, źródło, typ, strzałka z linkiem) z jednej kolekcji CMS; przed budową sprawdzić limit kolekcji w planie Framera. Termin otwarty (przed publikacją czy po 31.12 - czeka na odpowiedź Piotra). Potrzebna lista materiałów z linkami (w `content/awards-press.md` jej nie ma), nic nie wymyślać. We Framerze nic nie zmienione.
  - 2026-12-24: nazwa zostaje „Publications”; „Awards and Publications” to pomysł na później, gdyby nagród było dużo (dziś 2 prace, decisions.md). Kandydaci na linki: `content/awards-press.md` → Prasa.
  - 2026-12-22: Piotr wstępnie zgodził się na kierunek listy, ale chciał zobaczyć układ. Szkice do wyboru: „jeden pod drugim” (wiersze: rok, tytuł, źródło, typ, strzałka) i „trzy w rzędzie” (kafelki ze zdjęciem), komputer i telefon, w `/mnt/project-files/ewa-dabrowska/publications/`. Teksty przykładowe. Rekomendacja Claude: jeden pod drugim (nie wymaga zdjęć, krótszy na telefonie). **Czeka na wybór Piotra.**
  - 2026-12-22: na prośbę Piotra trzeci wariant, „dwa w rzędzie” (kafelki jak w „trzy w rzędzie”, większe zdjęcia; kolumny równe z tekstem i zdjęciem Ewy wyżej). Wszystkie trzy na całej stronie About: https://claude.ai/artifact/NcXkmmiBAcpxxenMYCPESR. Linki do publikacji Piotr ma i prześle później.
  - 2026-12-22: pomysł Piotra: dwa w rzędzie, trzy rzędy, w drugim rzędzie pierwsza kolumna pusta, a w niej ewentualnie grafika liniowa stwora (do zastanowienia). Zrobione dwa szkice (puste miejsce oraz Słoneczny Stwór na cienkiej linii ziemi, kreski ok. 2 px), na tej samej stronie z porównaniem. Rekomendacja Claude: ze stworem. We Framerze nic nie zmienione.

**3aa. Home, sekcja About (Piotr, 2026-12-22) - jeszcze nic nie wdrożone**
- ✅ (27.12: rysunki przy wierszach, wariant A) Urozmaicić wiersze rozdzielone kreskami pod zdjęciem Ewy (Practice 01-04). To osobna rzecz niż Media / Themes / Materials na `/about`.
- [x] **Zrobione 2026-12-22, animacja słów usunięta 2026-12-28, przywrócona 2027-01-01 z nowym tekstem, obie na prośbę Piotra** (decisions.md). Tekst sekcji („Every blade of grass is worth attention…”) zatrzymuje się u góry ekranu (sticky), a jego słowa animują się jedno po drugim, tak jak w drugiej sekcji `/about` (komponent „Słowo leadu (jasne / czarne)” `GaHOswr6g`). Pamiętać: Home minimum zmian w układzie i warstwach.

**3aaa. Home, przegląd całości (Piotr, 2026-12-22)**
- ✅ **27.12: wybrany wariant A, rysunki wstawione na prawdziwej Home (decisions.md).** KLUCZOWE, przed publikacją (Piotr, 2026-12-22, rozmowa głosowa): grafiki liniowe na Home. Ten motyw definiuje charakter strony i jest na innych podstronach, a na głównej go nie ma, bo pojawił się później. Musi się tam znaleźć, ładnie wkomponowany. Obawa Piotra: Home ma już dużo atrakcji przy scrollu, łatwo przesadzić. Propozycja Claude (bez decyzji Piotra): połączyć to z urozmaiceniem czterech wierszy Practice w sekcji About, zamiast dokładać nowe miejsce. Pamiętać: Home minimum zmian w układzie i warstwach. **22.12: trzy szkice gotowe (https://claude.ai/artifact/VX7TjHtae4G8rhyjQdVqPf), czeka na wybór Piotra** (opis w decisions.md). Każdy wariant jest też na kopii Home w ED Official: `/home-test-a`, `/home-test-b`, `/home-test-c`, `/home-test-d`.
- Przejrzeć całą stronę pod kątem poprawności wykonania.
- Przejrzeć strukturę „latających kafelków” w drugiej sekcji (Projects, rozsypane zdjęcia ze scrollem). Pamiętać: Home minimum zmian w warstwach.
- Przejrzeć korektę strony z kursu. Założenie: chodzi o korektę mentorki, spisaną niżej („Korekta mentorki KLIKA - Misja 8”); nieodhaczone są tam nawigacja widoczna przez cały scroll i pasek „Explore projects” (dziś ukryty) - sprawdzić, czy to już nieaktualne.
- **Oznaczenia sekcji na Home - zamknięte 30.12: Piotr zgodził się usunąć ukryte paski z Home.** Historia: (Piotr, 2026-12-22): czy użytkownik widzi, na jaką sekcję wjeżdża. Stan (sprawdzony tylko do odczytu 22.12): „Explore bar” i „About bar” („My Journey”) ukryte na wszystkich breakpointach, sekcja About bez widocznej etykiety (tylko małe „Practice” nad listą). Do decyzji: przywrócić oznaczenia (u góry albo z boku) czy usunąć ukryte paski. Do tej decyzji pasków nie usuwać.

**3aab. Strona pojedynczej pracy `/work/:slug` - do dopracowania (Piotr, 2026-12-22, rozmowa głosowa)**
- [x] ✅ 28.12: wszystkie cztery zakładki w układach wybranych przez Piotra (decisions.md). **Dopracować listę podpunktów na robocza 4** (Piotr, 2026-12-27, rozmowa głosowa). Przyjęte: chodzi o rozwijane Client / Specifications / Press / Location. Pracuje nad tym Piotr. **Stan 2026-12-28:** Location z mapą zrobione we Framerze (decisions.md), nieopublikowane.
- [x] ✅ 28.12 (decisions.md) **Robocza 4 będzie szablonem stron wszystkich prac** (Piotr, 2026-12-27). Gdy Piotr ją dopracuje do końca: przepiąć ją jako wzór podstron CMS `/work/:slug`. Nie wcześniej.
- Osobny temat, strona ogólnie jeszcze niedopracowana. Galeria: komponenty z wariantami, gdzie każdy wariant to jeden układ wiersza (ustalenie z 21.12).
- Pomysł do przemyślenia: czasem wyśrodkowany tekst, sam w wierszu, między zdjęciami albo na początku. Wypowiedź urwana, Piotr może dopowiedzieć. Punkt odniesienia: w ED robocze pod pierwszym zdjęciem był duży tekst z pola Short text (`Sdb9H9ANT`, decisions.md 2026-12-09).
- Na końcu strony: tabelka w 3 kolumnach. Część kolumn to suche fakty o pracy (rok, lokalizacja, materiał), pozostałe to dodatkowe teksty opisowe. Piotr powiedział „na końcu strony About”; założenie: chodzi o koniec strony pojedynczej pracy (do poprawienia, jeśli źle). Fakty brać z CMS Works, braków nie wymyślać (np. Kłos bez roku).
- **Ważne (Piotr: „muszą mieć”):** strony 4 prac z sekcji Locations na `/work` (Herd, Słoneczny Stwór, Pełzacze, Kłos) dostają dedykowaną sekcję o lokalizacji, rozwinięcie Locations: obrazek mapy z pineską, a obok na początek krótki tekst o miejscu i link do Map Google (Piotr zgodził się 22.12 na to jako wstępną wersję; robimy dopiero przy stronach tych prac). U pozostałych prac sekcja się nie pokazuje (np. warunek widoczności w szablonie CMS).

**3ab. Stopka, dolny pas (Piotr, 2026-12-22) - do doprecyzowania**
- Instagram / Facebook: Piotr chce lepszego rozwiązania. Stan sprawdzony 22.12: Desktop i Tablet = napisy (zwykły zapis, bez wielkich liter), Phone = ikony; na Home w hero też ikony. ✅ Linki podpięte 30.12 (decisions.md).
- Propozycja Claude (czeka na decyzję): w stopce napisy na każdym ekranie, na Phone obok siebie w miejscu ikon.

**3ac. Przyciski w ramce (Piotr, 2026-12-22) - propozycja, czeka na decyzję**
- Hover przycisku kopiowania w stopce już jest (komponent „Copy email button” `pbBiJejav`), nie robić od nowa. Podgląd stanów i szkic Go Back: `/mnt/project-files/stopka/przycisk/przycisk-w-ramce-2026-12-22.png` (rysunek, nie zrzut z Framera).
- Kurs Klika: moduł 2, rozdział 4 „Components cz. 1”: 4.06 Variants, 4.07 Interakcje między wariantami (hover / pressed, jasny przycisk na hover ciemnieje), 4.09 Interaktywny komponent cz. 2 (warstwa tła w każdym wariancie). Element Copy do maila: moduł 2, lekcja 1.07. Kontrola przed publikacją: moduł 4, lekcja 1.03 „Zadbanie o przyciski”. Nasz przycisk jest zbudowany tak samo; różnica: ciemne tło pojawia się płynnie w miejscu, zamiast wjeżdżać od dołu, a dochodzi czwarty wariant Copied.
- Propozycja Claude: w ramce tylko „Go Back” `S4FEtybGJ` (ze strzałką, strona pracy) i „View selected works” `TKyIamanV` (Home). Reszta zostaje tekstem.
- ✅ „Read more” na Home (teraz `GBFmPrYAV`) prowadzi do About (2026-12-28).
- Strzałka przy „View selected works” (Home, sekcja 2): Piotr 2026-12-24 „na razie nie zmieniajmy”. Pomysł na później: najpierw napis, potem strzałka bez przesuwania (decisions.md).
- [x] (31.12: komponenty z wariantami i strona „Buttony” gotowe, zob. decisions.md) Przyciski i linki (osobny temat): Piotr ujednolica wygląd; styl tekstowy „Button”, 7 stylów do 4 (propozycja; zasady i podział: design-system.md „Przyciski i linki - zasady”), stany default / hover / focus / pressed, komponenty z elementów z czerwonym dopiskiem na stronie Design „Buttony”. Zob. decisions.md 2026-12-24, lekcja Klika 7.08.
- [ ] Przyciski, do sprawdzenia w Preview: hover, pressed, strzałka przy View selected works po scrollu, klikalność dymków na mapie. Także: płynne podkreślenie linków (All Works, Instagram i Facebook w stopce) i pressed w Grid / List (zrobione 31.12). Do rozważenia: link pod EN / PL.
- Do decyzji: usunąć nieużywany, podlinkowany Tile button (pill) z Assets → Workspace.

**3ad. Tematy ogólne, cała strona (Piotr, 2026-12-22, rozmowa głosowa) - nic nie wdrożone**
- **Jednolita animacja tekstów przy scrollu:** teksty na wszystkich stronach mają się zachowywać podobnie. Najpierw spisać, jakie efekty mają teraz, potem wybrać jedno rozwiązanie.
- **Język polski - na sam koniec**, gdy cała reszta (układ i teksty angielskie) jest gotowa. Wbudowana lokalizacja Framera obejmuje też CMS: polski tekst wpisuje się jako tłumaczenie istniejących pól, **bez dodatkowych kolumn** w Works.
  - Koszt wg cennika Framera (sprawdzone 22.12.2026): dodatek 20 USD miesięcznie za język w planach Basic i Pro; w darmowym jeden język na próbę. Plan ED Official nie sprawdzony.
  - Do sprawdzenia przy wdrażaniu: czy dłuższe polskie teksty mieszczą się w układzie (nagłówki, przyciski, menu, kafelki, telefon), ogonki i polskie znaki, podpięcie przełącznika EN / PL w stopce, adresy podstron.

**3b. Do sprawdzenia w podglądzie**
- Dymki przy pinezkach w Locations (link do Map dla Warszawy), kopiowanie maila i komunikat „Copied to clipboard”.

**3c. Na później**
- Animacja grafik w sekcjach intro na `/about` i `/projects` (Piotr, 2026-12-19) - do zaprojektowania, na wzór animacji grafik na stronie 404
  w ED robocze. Tamta animacja to komponent kodowy (`ArtworkMorph404.tsx`) - **tu wolno użyć komponentów kodowych**
  (wyjątek od „bez kodu”, decyzja Piotra 2026-12-19, decisions.md).
  Pomysł na własny ruch (niezależny od kursora): postać Ewy w pierwszej sekcji `/about` co jakiś czas delikatnie macha ręką.
  Szkic wariantów w `tools/ewa-machanie/`; wybrany kierunek C, poprawiony jako C2 według szkicu Piotra (2026-12-21). 2026-12-22 Piotr: zamiast machania mruganie oczami (szkic `mruganie.html`). ✅ 30.12 wdrożone natywnie, bez kodu (decisions.md), nieopublikowane.
  2026-12-30: szkic „głowa za kursorem” dla Ewy i Słonecznego Stwora (`tools/ewa-machanie/glowa-kursor.html`), czeka na ocenę Piotra; na stronę tylko jako wspólny komponent kodowy.
  Oprócz własnego ruchu: interaktywność na kursor - postać podąża za kursorem wzrokiem albo ręką (do ustalenia później).
- ✅ Łagodniejsze przejścia między stronami (28.12): Piotr zaakceptował, nieopublikowane (decisions.md). Rysowanie kreski (punkt niżej) to możliwy kolejny krok.
- Animacja ładowania stron / podstron (Piotr, 2026-12-21): przy przejściu między stronami (np. z Projects na About) najpierw rysuje się kreska od lewej do prawej, a dopiero po niej pojawia się grafika. Na razie tylko zapisane - nic nie wdrażać; sposób (natywnie czy komponent) do ustalenia.
- Własny kursor (custom cursor) na stronie (Piotr, 2026-12-19) - wygląd do ustalenia.
- Pomysł do rozważenia (Piotr, 2026-12-19): po najechaniu na kafelek projektu (widok Grid na `/projects`) dymek rozwijający się na prawo od kursora; łączy się z custom cursorem.

**4. Porządki**
- ✅ (21.12) Style tekstowe: 8 stylów, wszystkie teksty podpięte (`typografia.md`).

**5. Publikacja i zaliczenie KLIKA**
- Obraz do udostępniania (OG): ✅ 2026-12-30 wgrany (złota twarz), czeka na publikację. Favicon ✅ 2026-12-25 (6b-12).
- Linki w menu i stopce (+ aria-label przy ikonach), SEO tytuł / opis podstron.
- Prawdziwy e-mail zamiast przykładowego.
- Privacy Policy - otwarte pytanie, czy prawo UE / RODO jej wymaga (YouTube, cookies, analityka).
- Domena i pierwsza publikacja.

**6. Czeka na Ewę**
- Przypomnieć: jeszcze jedna animacja poklatkowa.
- Nazwa strony z pracami: Projects czy Work? Projekty czy Prace?
- Potwierdzić nagrody (2026-12-24): czy są inne nagrodzone prace niż „Do siebie” i „Herd”; Inicjatywa Entry to nagroda czy stypendium; patron nagrody TP ASP: Karol (wg ASP) czy Stanisław (wg portfolio) Stryjeński.
- Prawdziwy e-mail. (✅ Linki Instagram / Facebook są od 30.12.)
- Dane Słonecznego Stwora, Kłosa, Wszechkarmicielki; akceptacja tytułów EN i opisów prac.

## ED Official: strona projektu `/projects/:slug` (2026-12-19/20)
- [x] Budowa wg struktury Klika: nagłówek, zdjęcie + opis, galeria z dużym napisem
- [x] Kafelki i wiersze na /projects linkują do strony projektu
- [x] Intro jak na About: materiał nad tytułem (styl „ABOUT”), to samo ustawienie (2026-12-20)
- [x] Tytuł czcionką nagłówka About (Body 3, 48 px) (2026-12-20)
- [ ] Rodzaj galerii - nieustalony (na razie: szerokie zdjęcie → napis → pary)
- [x] ✅ 28.12 Zmienna szablonu „Back to top link” i metadata title dla strony projektu
- [ ] Treść: Short text Słonecznego Stwora to tekst Płanetnika; puste Description w Official
- [ ] Ewentualnie: link do poprzedniej / następnej pracy
- [x] ❌ Nie robimy (Piotr, 2026-12-30, usunięte z listy). Pomysł z 2026-12-24: jak zrobić, żeby podczas scrolla, przy dojściu do końca strony projektu, powoli i samoczynnie otwierał się kolejny projekt. Na razie nic nie projektować ani nie zmieniać we Framerze.
- [ ] **Na później, do decyzji (Piotr, 2026-12-24):** sekcja Previous / Next project - po najechaniu pokazuje się zdjęcie danej pracy w wyskakującym okienku (pop-up). Piotr: „może bym chciał”, bez projektu na razie.
- [ ] **Na później (Piotr, 2026-12-21):** badge kategorii na każdej stronie projektu - jakie kategorie i wygląd do ustalenia (w CMS jest pole Category).
- [x] Nad tytułem lokalizacja (Location) zamiast materiału (2026-12-20, prośba Piotra)
- [x] Skróty krajów i lokalizacja w faktach zostają na razie (Piotr, 2026-12-20)
- [ ] **Cel (Piotr, 2026-12-20):** przy większości projektów grafika (rysunek) danej pracy, np. rysunek Słonecznego Stwora. Miejsce: intro, jak Ewa na About. [x] Słoneczny Stwór (2026-12-20). [x] 22 prace z rysunkiem - pole CMS „Graphic (line drawing)” (2026-12-21). [ ] Brak rysunku: panna-z-kokiem, plaskorzezba, glowa-olmecka, glowy-i-popiersia, micro-voyagers.

## ED Official: poprawki struktury warstw wg Klika (2026-12-19)
- [ ] **NA KONIEC (decyzja Piotra 19.12: teraz nic nie poprawiać):** sprawdzić tagi i strukturę na wszystkich stronach
  (też na nowej stronie projektu) i poprawić wg listy w `zasady-klika-struktura.md` → „Audyt ED Official”:
  tagi main/section/footer, jeden H1 na Home i Projects, kolejność nagłówków na About, max width na wrapperach, nazwy warstw.

## ED Official, Work, Locations: gradienty przy krawędziach (2026-12-29)
- [x] Paski dodane we Framerze (nieopublikowane, decisions.md 2026-12-29).
- [ ] Piotr: obejrzeć w Preview i powiedzieć, czy wysokość pasków (20 % ekranu, zmienione z 12) pasuje.

## ED Official, Work, Locations: przegląd warstw (2026-12-27) - zrobione i opublikowane
**Wykonane 2026-12-27 (zgoda Piotra „ok”), opis w decisions.md.** Niżej lista z przeglądu. Uwaga: zmienna Fill jednak coś zmieniała (białe tło kafelków na telefonie), przywrócone.

Sekcja `sB2PiVwIF` miała 27 warstw, da się zejść do ok. 22 bez zmiany działania. Sprawdzone na opublikowanej stronie (1920, 1280, 820, 393), próby tylko w przeglądarce.

**Błędy znalezione przy okazji**
- [x] **Dymki przy pinezkach: klikalny tylko Herd, na początku sekcji.** Potem stos kafelków („text” `TaKRtC7tX`, na telefonie ramki tile) zasłania mapę, a w samym map frame niewidoczne ryciny i dymki leżą na widocznym. Naprawa (sprawdzona próbą): pointer events none na „text”, „column 2”, ramkach tile 1-4 i spacerze, auto na samych kafelkach; w map frame none na rycinach i ukrytych dymkach, auto na widocznym dymku (12 wariantów). Kurs M4 1.03.
- [x] **„See the work” na 4 kafelkach nie ma linku** (zmienna `zQJ_q4MXD` pusta; punkt odhaczony 09.12 dotyczył ED robocze). Podpiąć strony prac.
- [x] **Nagłówek „Discover the art on site” ukryty przed czytnikami** (aria-hidden na `EmsiUsbHd` i `Zpxg5FjrB`), na komputerze i tablecie ma tag P. Ma być H2 bez aria-hidden. Pozostałość po kopii nagłówka z 16.12.

**Uproszczenia sekcji (układ bez zmian)**
- [x] `aYLp96gD_` (bez nazwy) + „Wrapper” `pLJXWn4ta` → jeden „wrapper”: paddingi 40 / 24 / 16 na sekcję, max width 1600 (1680 minus paddingi), zachować padding górny T 200 / P 120 i clip. Kurs M2 3.03.
- [x] „column 1” `EiNm3UDQT` (pusta) usunąć, „text” i „column 2” połączyć w „tiles” (z-index 2, do prawej, D 50 %, T 66 %, P 100 %). Kafelki szersze o ok. 9 px (D) i 4 px (T).
- [x] spacer `L8AIoLqmI` usunąć, w zamian padding dolny 88 px w sticky `xvrSBsd1Q` na D/T (mapa stoi co do piksela tak samo).
- [x] ramka `EmsiUsbHd` wokół jednego tekstu: tekst wprost w sticky (na telefonie ukryty).

**Do usunięcia (nie widać na stronie)**
- [x] Luzem na canvasie Work: kafelki `aQ0xjeyzh`, `HzIxPxGhj`, `ujoc3CVyY`, `qh3HM8b4D`, `JnBMwXZXY`, `YPMoVPX3H`, mapa `WxOVALLZ7`, nagłówek `CxDveno_1`. Obrazki „Image” i wektor Stwora obok nie należą do Locations.
- [x] Locations tile `U5tFslXt5`: luźna ramka „top” `jgDwHdJ6C`, ukryta „work graphic” `Jp1TJqwEc`, zmienne Graphic, Font Size, Gap i Fill (nic nie zmieniają), wariant „No border” `sOO6Gp3fz` (używają go tylko luźne kafelki i szkice test-hover).
- [x] map frame `R9mXNEqJ8`: zmienna Overflow `Xm8HeSE1A` (nigdzie nie ustawiana).

**Zostawić:** „map position” i „map size” (kadr i środek mapy na telefonie), „title layer (phone)” z gradientem, ramki tile 1-4 i spacer 100vh (cele zmiany map i zniknięcia pinezki), ramki „dymek (bez obrotu)” (pinezka się obraca), 12 wariantów mapy.

## ED Official, Work: stopka najeżdża na nieruchomą sekcję Locations (2026-12-27) - próba na kopii
- [x] **Próba 1 (nakrycie, 2026-12-27) odrzucona przez Piotra 28.12; strona i szablon do usunięcia razem z próbą 2:** https://heavy-professionals-102233.framer.app/work-proba-stopka
  - Strona `F20MaSfns` „Work (PRÓBA - stopka nakrywa mapę)”, szablon `N8_0UP9CT` „Navi-Footer (PRÓBA - stopka nakrywa mapę)”, stopka `zmrXrcore`, spacer `AV9P22qo1`. Obecny /work i wspólny szablon nieruszone.
  - **Odrzucona:** usunąć stronę i szablon próbny. **Przyjęta:** przenieść zmiany na /work (spacer 200vh + szablon), usunąć stronę próbną. **Przed zaliczeniem kursu strony próbnej nie może być na żywo** (jest w mapie strony).
  - Sprawdzone przy 1920, 1280, 820 i 393: mapa stoi, stopka ją nakrywa, link Contact, linki w stopce (komputer).
- [x] **PRZYJĘTA 28.12 i przeniesiona na wszystkie strony, obie próby usunięte (decisions.md, 2026-12-28).** Próba 2: Locations odjeżdża do góry, stopka jedzie za nią, treść stopki z paralaksą. Samo nakrycie Piotr odrzucił. Strona `OACWuIbBf` `/work-proba-stopka-paralaksa` (Draft), szablon `mpHE4oUxu`, warstwa z efektem `aeEc2ioXh`. Szczegóły: decisions.md, 2026-12-28.
  - **Przyjęta:** na /work podpiąć szablon próby 2 (spacer 100vh bez zmian), potem usunąć obie strony próbne i szablon próby 1. **Odrzucona:** usunąć też szablon próby 2.
- [ ] ⏸ Robocza 4: pasek nawigacji bez tła jest nieczytelny nad ciemnymi zdjęciami przy scrollu w górę. Odłożone: białych napisów na razie nie robimy (Piotr 2026-12-28), nie pytać ponownie.
- [x] ✅ 28.12 `/work/:slug`: „Back to Top” ma pusty link; ustawić przy przepinaniu roboczej 4 na wzór prac.
- Ocena przed próbą: da się natywnie. Symulacja w przeglądarce na /work (1280, 820, 393, 375 × 600) działa: mapa stoi, stopka wjeżdża od dołu, długość strony, nawigacja nad stopką i link Contact bez zmian.
  - Szablon: „Footer” `Ov5Codofq` ze sticky bottom na **absolute, dół 0, z-index 9** (main ma 8). Tylko w kopii szablonu Navi-Footer, bo oryginał mają Home, About i strony prac.
  - Strona: spacer `Z9WQGTWHJ` ze 100vh na **200vh** (najpierw odjeżdża ostatni kafelek, potem wjeżdża stopka). Nowych warstw 0.
  - Koszt na stałe: dwa szablony = zmiany w stopce i nawigacji robić dwa razy, chyba że stopka zostanie komponentem (i tak zalecane, M3 rozdz. 6).
  - Do sprawdzenia w próbie: moment zniknięcia ostatniej pinezki, prawdziwy iPhone (pasek przeglądarki, Safari).
  - Podgląd: pliki projektu `ewa-dabrowska/locations/stopka-na-mapie-symulacja-2026-12-27.jpg`.

## ED Official, Locations: dymki przy pinezkach (2026-12-19)
- [x] Dymek z nazwą miejsca + ikona external link przy każdej pinezce (map frame `R9mXNEqJ8`).
- [x] Link Google Maps dla „Warsaw, Poland” (Łąki Golędzinowskie, 2026-12-21) - w dymku i w kafelku.
- [x] Sprawdzić dymki (scroll, klikanie, Phone) - 2026-12-27 na opublikowanej stronie.

## Analiza i plan na 2026-12-19 / 20 (bez zmian we Framerze)
Pełny dokument: `docs/analiza-i-plan-2026-12-19.md` (kopia w plikach projektu `ewa-dabrowska/`).
- [x] ✅ 2026-12-19 wdrożony wariant 1 (decisions.md). **About - głowa Ewy - kok (2026-12-19, Piotr):** warianty A-E odrzucone. Zamiast tego mała poprawka obecnej głowy: kok wystający z lewej (ścieżki `ltib2v9zT`, `g007fQ6VM`) grubszy i puszystszy, z białym środkiem (dziś obie kreski się pokrywają). Propozycje 1-3: `ewa-dabrowska/glowa-ewy-wlosy/kok-grubszy-propozycje.png`, skrypt `tools/glowa-ewy-kok.py`. Czeka na wybór; Framera nie zmieniać przed akceptacją. Przy wdrożeniu: kok za uchem i kolczykiem, poszerzyć wypełnienie sylwetki `WFQukdqi0` po lewej.
- [x] ~~**About - głowa Ewy:** włosy wyglądają jak czapka (pozioma linia nad czołem `b_r4RAq8Y`, „szwy”, dwa kosmyki). Propozycje A-E (kok, bob z grzywką, długie, warkocz, wyraźna czapka) w `ewa-dabrowska/glowa-ewy-wlosy/propozycje-fryzury.png`, skrypt `tools/glowa-ewy-fryzury.py`. Rekomendacja: A lub E. Odrzucone przez Piotra 2026-12-19.~~
- [ ] About Phone: lead sekcji 2 wyśrodkowany, reszta do lewej - ujednolicić.
- [ ] 🟡 About: sekcja **Biography** (oś czasu: rok + jedna linijka) - propozycja w Figmie `951:2` / `951:46` / `951:90` (2026-12-19). Czeka na akceptację Piotra; potem wdrożenie we Framerze i potwierdzenie listy z artystką.
- [ ] About: pusta przestrzeń pod „Materials” (Section 3 ukryta) - zaprojektować domknięcie przed stopką.
- [ ] Home: `Main` `s4sW0h3St` bez znacznika `main` (Projects i About mają) - KLIKA #19.
- [ ] Home Tablet: nagłówek hero na rzeźbie, „Explore Works” prawie niewidoczne - sprawdzić w Preview 1024 / 1200.
- [x] ✅ 2026-12-22 zaktualizowane. `zaliczenie-klika.md` nieaktualne: szablon „Navi-Footer” (top-bar + stopka) jest na Home, Projects i About (#11), About to zalinkowana podstrona (#4) - zaktualizować po sprawdzeniu.
- [ ] Sesja w Preview: lista 7 punktów w dokumencie analizy (pigułki D2, Explore Works, pasek przy stopce, sticky About, koniec About, Locations T/P, Back to top).

## ED Official: paski sekcji „Explore bar” i „About bar” na Home (2026-12-18)
- [x] ✅ 2026-12-18 wdrożone (decisions.md). Propozycje A-D (obrazki w plikach projektu: `ewa-dabrowska/paski-sekcji/`) - czekają na wybór Piotra. Problem: paski na całą szerokość wyglądają jak druga nawigacja, a przy scrollu w górę (nawigacja wraca) logo „Ewa Dąbrowska” zasłania „Explore projects” / „My Journey”.
  - **Wytyczne Piotra:** zamiast paska - etykieta (napis + ikona blisko siebie, w ramce), na środku ekranu; bez tła i kreski na całą szerokość. **Zmiany tylko wewnątrz** stacków Explore bar `ZdUJ_Njfj` i About bar `ajV8mxNu0` - same stacki i ich sticky (top 0, wys. 68, z-index) bez zmian. Struktura Home jak najmniej ruszana.
  - A: pigułka z obrysem na środku pasa; B: pigułka z cieniem zsunięta 84 px w dół, pod nawigację; C: prostokątna etykieta „galeryjna” z pionową kreską między napisem a ikoną; D: półprzezroczysta pigułka z Background Blur. Obrazki to rekonstrukcja (nie zrzut z Framera).
  - **Uwagi Piotra (2026-12-18), kierunek D:** podoba mu się rozmycie zdjęcia pod ciemną pigułką My Journey i jej jasna ramka. Jasne pigułki mają mieć odpowiednik: delikatną ciemną ramkę w kolorze z wariantu B (1 px, Text Black ok. 10 %, z cieniem jak w B) i też być półprzezroczyste z rozmyciem (biel ok. 55 %, blur ok. 14 px). Obrazek: `paski-sekcji/D2-szklana-pigulka-ramka.png`. **Wprowadzone na próbę 2026-12-19** (opis w decisions.md). Do sprawdzenia w Preview (wymaga zalogowania Piotra do Framera w przeglądarce Claude): rozmycie pod pigułkami przy scrollu w górę, zanikanie białego tła Explore bar, Tablet / Phone. Do decyzji Piotra: zostawić czy cofnąć. **2026-12-21:** etykiety kwadratowe (bez zaokrąglenia) i z delikatniejszym cieniem, na prośbę Piotra. **2026-12-21 wieczorem:** etykiety ukryte na razie (visible false), potem ukryte też całe paski (visible false). Do sprawdzenia w Preview, czy animacje scrolla na Home dalej działają dobrze.

## ED Official: linki About / Projects w pasku na telefonie - tymczasowe (2026-12-18)
- [ ] Linki About i Projects w pasku na Phone S są **rozwiązaniem tymczasowym** (zmienne Links gap / Links-hamburger gap = 18 na instancji `top-bar` `WqXfnilYrk71iw8WZV`). Piotr sam je potem usunie z telefonu - nie traktować jako docelowego układu. Szczegóły: decisions.md, 2026-12-18.

## ED Official: przycisk „Explore Works” w hero na Home (2026-12-18)
- [ ] 🟡 Propozycje A-D (obrazki w plikach projektu: `ewa-dabrowska/explore-works/`) - czekają na wybór Piotra. Stan teraz: zwykły szary tekst `eBvZBRowr` (preset `hlV5_YYPM`, Text Grey) w ramce `WBZmTzWqw`, 8 px pod „& Sculpture”, **bez linku**; na Desktopie słowo „Explore” chowa się za rzeźbą. Wszystkie warianty: większy odstęp (24-36 px), wyrównanie do litery „S” w „Sculpture”, odręczna strzałka z „View selected works” (komponent Intro Subtext `vTPnZsDE8`, SVG `G2iXyB9XD`, 46 px) zmniejszona do 20-40 px. A: szary + strzałka 24 px; B: jaśniejszy + 34 px; C: biały z podkreśleniem + 40 px; D: odręczna ramka + 26 px. Po wyborze: podpiąć link (np. /projects) i sprawdzić Tablet / Phone.
- [x] ✅ wybrany C + kolor z D. **Runda 2 (2026-12-18, `explore-works/runda-2/`)** - wytyczne Piotra: widok Desktop 1200 px (w Framerze to breakpoint Tablet 810-1439), przycisk **zostaje dokładnie w obecnym miejscu** (bez przesuwania w bok), strzałka **34 px** (jak B z rundy 1), jej ogonek lekko wchodzi pod słowo „Works”. Warianty: A odstęp bez zmian (8 px), B 16 px, C 24 px, D 16 px + jaśniejszy tekst i strzałka. Obrazki to rekonstrukcja (nie zrzut z Framera).
- [x] Sprawdzić „Explore Works” w Preview (animacja pojawiania strzałki razem z tekstem, hover).
- [x] 2026-12-27: strzałka przesuwała się przy zmianie szerokości okna i znikała - poprawione (ramka „hero-explore-link”), sprawdzone na żywo 390-1920 px.

## Strona projektu `/prace/:slug` (2026-12-09)

- [ ] Uzupełnić w CMS: **Portrait image** (pionowe zdjęcie; ma tylko Słoneczny Stwór - stwór 3, reszta pokazuje Cover przycięty do 4:5), **Gallery** (12 prac bez zdjęć - galeria się nie pokazuje; pełny układ potrzebuje 6-7 zdjęć), wybrać **Gallery row 4** (Pair / Wide).
- [ ] **Description** - wypełnione 2026-12-09 dla 27 prac (EN, napisane przez Claude z portfolio; tego samego dnia wydłużone ok. 2× - dopisane tylko fakty z portfolio, biogramu i listy realizacji oraz ogólne zdania o materiale/praktyce) - **do akceptacji artystki**. Wszechkarmicielka ma teraz opis wystawy „Żywiciało” (Oranżeria, Orońsko 2024) - potwierdzić, że to ta praca. Wątpliwe: Sun Creature (Short text w CMS to kopia tekstu Płanetnika), All-Nourisher (locha z młodymi wywnioskowana z nazw plików; 6,5 m, Orońsko 2024; związek z „Żywiciało” niepotwierdzony), Kłos (CMS: Zawoja, Locations: łąka nad Bugiem - opis bez miejsca), mało danych: Wood carvings, Mr and Mrs Sponge, New Species, Singers from Cered. Pusta pozycja `aWQUVd5p6` bez opisu.
- [ ] Sprawdzić w Preview: sticky zdjęcia, odsłanianie stopki, alt-teksty zdjęć z galerii (pochodzą z CMS).
- [ ] SEO strony: tytuł / opis z pól CMS (Settings strony) - KLIKA #16 dla podstron.
- [x] ~~Podpiąć „See the work” w panelach Locations~~ (2026-12-09).
- [ ] Strona 404 → strony projektów; ewentualnie nawigacja Previous / Next.
- [x] ~~„See the work” ma strzałkę ↗ - do decyzji, czy zmienić ikonę~~ - zamknięte 2026-12-19: nie trzeba, do strony projektu prowadzi klik w kafelek / jego nazwę (decisions.md).
- [ ] Rozważyć pasek stopki (footer-bar-fixed) jak na `/prace`.
- [ ] Opis (Description, rich text): brak stylu dla H1/H2 w tekście - dodać, gdy opisy będą miały nagłówki.

## ED Official: paski Safari na iPhonie (2026-12-16)

- [ ] Po publikacji sprawdzić na iPhonie: paski zawsze białe (Home, Projects, stopka).

## ED Official: pasek nawigacji przy scrollu (2026-12-21, zmiana 2026-12-23)

- [x] ~~Pasek zawsze widoczny~~ - cofnięte 2026-12-23 na prośbę Piotra.
- [ ] Sprawdzić w Preview (D / T / P): pasek chowa się w górę przy scrollu w dół, wraca przy scrollu w górę, kolor zmienia się od sekcji, na stopce widoczny.
- [ ] (2026-12-21) Preview: link Contact w pasku przewija do stopki na Home, /work, /about i stronie projektu.
- [ ] (2026-12-21) Pasek z tłem sekcji: Piotr dodaje ręcznie w top-bar → Effects sekcję „Navi szary od sekcji” → „Navi grey (Locations)”; potem Preview na Home (Night → Paper → Night → stopka), /work (Paper → szary), /about i stronie projektu.

## ED Official: pasek nawigacji przy stopce (2026-12-15)

- [ ] Sprawdzić w Preview (Home i /projects, Desktop / Tablet / Phone): na stopce wysuwa się top-bar (ciemny), Footer Bar się nie pokazuje, przy scrollu w górę pasek zostaje; czy przełączenie wariantu biały/czarny nie odpala ponownie animacji wejścia (load-in) - szczegóły w decisions.md.
- [ ] Po akceptacji: skasować nieużywaną funkcję `withFooterReveal` i ewentualnie sam komponent Footer Bar ze stopki.

## ED Official: strona Projects (2026-12-12)

- [x] Lista prac z robocze (Grid / List, CMS Works) w miejsce „next section” (2026-12-12).
- [x] Phone: lista projektów bez efektu hover (wariant Static work-image-reveal, 2026-12-15) - sprawdzić w Preview.
- [ ] Obecny hover kafelków Grid usunięty 2026-12-17 (wariant Static na D/T/P). Nowy efekt hover kafelków w widoku Grid - inspiracje i ocena „natywnie / kod” w `docs/hover-inspiracje.md` (2026-12-17). Decyzja Piotra - TODO.
- [x] ED robocze `/prace`: przechył 3D z 9 strefami - przeniesiony do ED Official 2027-01-01 (Work Tile, warianty Tilt; decisions.md).
- [ ] **PRIORYTET NR 1 (Piotr, 2026-12-19):** strona pojedynczego projektu `/prace/:slug` (lub `/projects/:slug`) w Official i linki z kafelków / wierszy listy.
  - Układ (2026-12-19): zdjęcie pionowe po prawej, opis i fakty po lewej (decisions.md). ❓ **Otwarte:** jaka galeria pod sekcją z dwiema kolumnami - Piotr jeszcze nie wie. Przykłady i propozycja (2026-12-20): `docs/galeria-inspiracje.md`.
    Pewne: w galerii duży cytat (Short text) między zdjęciami, jak w ED robocze.
  Start po zamknięciu bieżących wątków. Do strony prowadzi klik w kafelek / nazwę projektu.
- [ ] **Filmy i animacje poklatkowe (Piotr, 2026-12-19):**
  - Filmy (YouTube lub pliki od Ewy) osadzić na wybranych stronach projektów (zamiast strony Film). YouTube = cookies → wiąże się z pytaniem o Privacy Policy.
  - Animacja poklatkowa (ma przyjść od Ewy) na stronie projektu, którego dotyczy.
  - 1-2 animacje poklatkowe zamiast zdjęć w kafelkach listy projektów (widok Grid na `/projects`). Pierwsza zrobiona 2026-12-28: The All-Nourisher, druga: Herd (od 2026-12-29 oba filmy w pętli; od 2026-12-30 All-Nourisher bez pierwszej sceny), nieopublikowane. Trzecia: Whirling (2026-12-30), razem z całym filmem na stronie pracy.
  - [ ] Wirowanie: decyzja Piotra o dźwięku filmu i o dopisaniu twórców (Jan Sajdak, Paweł Kreis).
  - **Przypomnieć Ewie**, żeby wysłała jeszcze jedną animację poklatkową (czeka na artystkę).
- [ ] **Publikacje o Ewie - gdzie je umieścić? (Piotr, 2026-12-19, na później):** są artykuły o Ewie, część ciekawa i jest ich sporo.
  Do zastanowienia, gdzie je dać na stronie (osobnej strony Press z formularzem dla prasy nie robimy).
  Możliwe w przyszłości: nowa podstrona **Publications** - ale nie teraz (Piotr, 2026-12-19).
- [ ] **Pytanie do Ewy (na później, 2026-12-19):** jak woli nazwać stronę z pracami - „Projects” czy „Work”? A po polsku: „Projekty” czy „Prace”? (dziś w Official: Projects `/projects`)
  Potem **ujednolicić na całej stronie** (Piotr, 2026-12-19: teraz raz jest „work”, raz „project”) - teksty, przyciski
  (np. „Explore Works”, „See the work”), menu, adresy stron (`/projects`, `/prace`).
- [ ] **Wygląd listy projektów w widoku List** na `/projects` (prośba Piotra, 2026-12-19) - opracować projekt wyglądu.
  - 2026-12-22: zrobione 8 stron testowych z efektami najechania (draft, ścieżki `/test-hover-1` … `/test-hover-8`, widok List od wejścia). Czeka na wybór Piotra. Strony testowe i komponenty „test hover …” usunięte (27.12). Film Wszechkarmicielki w okienku: na razie nie (Piotr, 2026-12-22).
  - 2026-12-22: dziewiąty wariant „hover ostateczny” (`/hover-ostateczny`, szkic) - składany na życzenie Piotra. Do sprawdzenia w Preview: czy opóźnienie 0,4 s (wcześniej 0,2 s, za mało) wystarcza, żeby zdjęcia nie migały przy przewijaniu. Do decyzji: czy nowe rysunki Pełzaczy i Państwa Gąbczakowie wstawić też na strony tych prac (pole Graphic) i do kafelka Pełzaczy w Locations. ✅ Przeniesione na `/work` 2026-12-22 (Preview do sprawdzenia przez Piotra; bez kresek między wierszami - decyzja Piotra). Strony-szkice do usunięcia po zgodzie Piotra; **komponentu „hover ostateczny” NIE usuwać**, używa go `/work`.
  - [x] 2026-12-25: wersja „(auto)” na `/work` z zasadą Piotra: wiersze 1-4 pod, od 5 nad, a przy górze ekranu pod (design-system, decisions).
  - [x] 2026-12-25: naprawione niewidoczne obrazki na hover (Z Index Overlayów 3 → 9). Opublikowane 2026-12-26.
  - [ ] 2026-12-26: większe zdjęcia i grafiki na hover listy (Desktop i Tablet), opublikowane. Piotr: ocenić rozmiar.
  - [ ] Piotr sprawdza to w Preview na `/work` i publikuje.
  Przemyśleć też animację po najechaniu na wiersz (teraz wysuwa się czarne tło).
- [ ] Intro-section i lista: sprawdzić odstępy na Tablet / Phone w Preview (intro ma własny padding 40 + main 24 / 16).
- [x] (30.12: rok 2026 od Piotra) Kłos nie ma roku - w liście zostaje samotna kropka „·” po miejscu (też w robocze); uzupełnić rok albo ukrywać kropkę.
- [ ] **Brakujące podstrony w ED Official (przegląd ustaleń v3, 2026-12-19):** są Home, `/projects`, `/about`. Brakuje: strona projektu
  (`/projects/:slug`, linki z listy i z Home). ~~Exhibitions~~ (nie robimy, 2026-12-19),
  ~~Publications / Press~~ (bez formularza dla prasy; gdzie dać artykuły o Ewie - otwarte, 2026-12-19),
  ~~Film / Performance~~ (nie robimy - filmy na stronach projektów, 2026-12-19),
  Privacy Policy (na razie nie robimy - otwarte pytanie, czy wymagana prawnie; punkt w P0).
  ~~Contact~~ - nie robimy osobnej strony (2026-12-19, decisions.md): link Contact w menu przewija do stopki na bieżącej stronie. Menu w ED robocze: Work · About · Press · Contact. Kolejność - do decyzji Piotra.
- [ ] **Ekran menu po kliknięciu w ikonę hamburgera** (prośba Piotra, 2026-12-19) - w ED Official menu jeszcze nie ma. Przy budowie
  wrócić do: blokady scrolla przy otwartym menu i pozycji menu (np. czy „Awards”).
  Menu ma 3 pozycje (2026-12-19): **Projects / Work · About · Contact** (Contact → stopka).
  Pamiętać (decyzja 2026-12-19): link **Contact** w menu przewija do stopki na bieżącej stronie (bez osobnej strony Contact).
  Na razie nie budujemy - najpierw musi powstać samo menu.

- [x] ~~Komponent kafelka Locations~~ (2026-12-13) - **Locations tile** `U5tFslXt5`, 4 instancje na canvasie Projects. Do zrobienia:
  - [x] ~~Wstawić kafelki do sekcji Locations `sB2PiVwIF`~~ (Piotr, 2026-12-13). Tablet / Phone - do sprawdzenia.
  - [x] ~~**Mapa przełącza się za późno**~~ (poprawione 2026-12-13; sprawdzić w Preview) (tile 2 wjeżdża, mapa dalej Herd) - przyczyna i propozycja poprawki w decisions.md (2026-12-13); czeka na zgodę Piotra.
  - [x] ~~**Tytuł sticky nad mapą**~~ (zrobione 2026-12-13) (prośba Piotra, 2026-12-13): Piotr dodał „section heading” `OI6w7GG5B` (tytuł `tBi7njlhK`) nad image. Propozycja: owinąć section heading + image w nową ramkę (pion, wys. 100vh, sticky top 0, z 1); tytuł wypełnia resztę (1fr), image 80 % i bez własnego sticky; mapę w image wyśrodkować w pionie (teraz piny top 142 / bottom 141). 
  - [x] ~~Ramki~~ - wszystkie kafelki bez ramki (2026-12-13). Herd nadal ma dolny padding 36 zamiast 28 (wariant No border).
  - [ ] Tablet / Phone: grafika (502 px, przypięta z prawej) nachodzi na tekst w węższych kafelkach - dobrać rozmiar grafiki na mniejsze ekrany.
  - [ ] Podpiąć „See the work link”, gdy będą strony prac; dodać link lokalizacji Słonecznego Stwora.
  - [ ] Kolory tekstu w kafelku: numer i materiał rgba(27,27,27,0.6), tytuł i miejsce token Night - wg zasady powinny być Text Grey / Text Black (nie zmienione, bo to zmienia wygląd).

## P0 — przed publikacją

- [x] Szablony „Navi-Footer (robocza 2)” i „(robocza 3)” usunięte (28.12, wybór Piotra).
- [ ] Robocza 4: sprawdzić w Preview przyklejanie opisu i start animacji nazwy pracy po porządkach z 28.12.
- [ ] Robocza 4: odstępy (część D w `audyt-robocza-4.md`) i interlinia Serif M na tablecie (C5), do decyzji Piotra.
- [x] Usunąć kopie Home (27.12, nie ma już żadnej). Komponent „Home test B - lista z rysunkiem” usunięty z Assets 27.12.
- [ ] **Link do mapy Słonecznego Stwora** - przycisk „See on Map” (`SrR4aksza`) i „See more” w panelu Locations nie mają linku.
      Kandydat z works.csv: https://maps.app.goo.gl/QPedJZPHeYAULs4K9 - do potwierdzenia przez Piotra / artystkę.
- [x] **Licencje fontów.** Zamknięte 2026-12-09: ABC Diatype → Instrument Sans, ABC Arizona Mix Condensed → Instrument Serif (oba Google Fonts). Fonty Trial zostają tylko na tablicy „Fonty - propozycje zamienników”.
- [x] **SEO / metadane** — tytuł „Ewa Dąbrowska · Land Art & Sculpture” i opis ustawione (2026-11-15).
- [ ] **[KLIKA]** **Obraz społecznościowy (OG)** - do dodania (potrzebny wybór zdjęcia). Favicon ✅ 2026-12-25: 6b-12 wgrana do ED Official.
- [x] **Alt-teksty** — 13 zdjęć prac i portret na Home mają opisy (2026-11-15); 6 grafik dekoracyjnych
      (ikony, kreski) celowo bez opisu.
- [ ] **[KLIKA]** **Nawigacja i linki:** nie wykryto `href` w Nav Bar (Works / Info / Awards / Contact)
      ani w kolumnach stopki (Menu, Instagram, Facebook, E-mail, Privacy Policy, Site credits).
      Do weryfikacji i podpięcia (kotwice `#work`, `#about`, mailto:, profile social).
      KLIKA: linki bez tekstu (logo, ikony social, „Back to top”) muszą mieć **aria-label**.
      ⚠ Pozycje menu zmienią się wg nowej architektury (P1) — linki podpinać już do docelowych podstron.
      ✅ 2026-12-30: Instagram / Facebook mają linki (hero i stopka).
      🟡 2026-12-03: stopka B - Instagram / Facebook (dolny pas) i PL / EN bez linków; Privacy Policy nie ma
      w stopce B (jest tylko w ukrytym klasycznym dole) - do decyzji, gdzie ją dać.
      ➡ 2026-11-15: menu ma już docelowe pozycje (Work, Where to see — do usunięcia 2026-11-20, Exhibitions, Film / Performance,
      Publications / Press, About + Contact + EN / PL); logo prowadzi do `/`. **Linki pozycji menu
      czekają na utworzenie podstron** (wstrzymane na prośbę Piotra).
- [ ] **E-mail kontaktowy:** `e.dabrowska@mail.com` to **adres przykładowy** (potwierdzone 2026-11-14) —
      podmienić na prawdziwy, gdy artystka go poda (stopka, Contact, `mailto:`, odbiorca formularza).
      **Uwaga:** adres jest też w polu „content” komponentu Copy Clipboard `cHDd3U0I3` (przycisk kopiowania w stopce) - zmień w obu miejscach.
- [ ] **Privacy Policy - otwarte pytanie na później (Piotr, 2026-12-19):** na razie strony nie robimy (formularz kontaktowy odpadł razem
      ze stroną Contact). Do sprawdzenia: czy prawo UE / RODO wymaga jej na tej stronie (np. przy analityce, cookies, osadzonych
      filmach YouTube - planowane na stronach projektów, mapach). Wcześniej: podstrona `/privacy` uznana za wymaganą przez formularz.
- [x] **Usunięto draft `/home`** (`PkrJvvJdu`, 2026-11-15) — w razie potrzeby do odzyskania z historii wersji Framera.
- [ ] Domena i pierwsza publikacja.
- [x] **Footer Bar nie pojawiał się przy stopce** — warianty *Desktop Visible* / *Phone Visible*
      (`CZImlwXQG`) miały opacity 0 jak *Hidden*; ustawiono 1 i przywrócono wysuwanie z góry
      (szczegóły w decisions.md, 2026-11-14).
- [ ] **[KLIKA]** **Szare paski po bokach sekcji About** — prześwituje stopka (`NMyUr1YCD`, z-index 4, sticky
      bottom), bo „About + sticky-scope” (`hVUwmnJJl`) nie ma z-indexu, a jego dzieci zaczynają się
      za paddingiem 60px. Proponowana poprawka: Z Index = 5 na `hVUwmnJJl` (powyżej stopki 4 i
      Projects 2–3).

- [ ] Home Tablet/Phone: efekty scrolla zdjęć w Projects (np. `Back 2`–`Back 7`, `Middle`, `Front` w replikach) mają
  pierwszy krok z celem `MbHe0i_sG` (stary Hero, którego już nie ma) - sprawdzić w podglądzie i podmienić na `tkpbRnmVq`
  (wykryte 2026-11-29).
- [x] Hero: lekkie przyciemnienie + zjazd 80 px przy scrollu przywrócone (2026-11-29, decisions.md).

- [ ] **NIEAKTUALNE (Piotr, 2026-12-19) - nie przypominać:** dotyczy tylko menu w ED robocze; w ED Official menu jeszcze nie ma,
  więc blokada scrolla nie jest teraz potrzebna. Wrócić do tematu, gdy powstanie menu w Official.
  ~~ODŁOŻONE przez Piotra (2026-11-29)~~ - blokada scrolla strony, gdy otwarte
  jest menu navi-top (roleta). Framer nie ma natywnej blokady scrolla dla komponentu z wariantami (menu = wariant
  navi-open komponentu `TResx8GqO`); natywnie scroll blokuje tylko **Overlay** (Fixed Overlay → Backdrop → Scroll: Block).
  Opcje: (a) mały **code override** (nie komponent kodowy) na warstwie widocznej tylko w navi-open - po otwarciu blokuje
  przewijanie (`overflow: hidden` na `html`/`body` + zatrzymanie Lenis), po zamknięciu odblokowuje; menu i roleta bez zmian;
  (b) przebudowa menu na Fixed Overlay z Scroll: Block - tylko natywnie, ale duża zmiana i łamie zasadę „menu jako
  komponent”. Czeka na decyzję Piotra.

- [x] ~~Works, kafelek „Projects map”~~ (kafelek usunięty 2026-11-30): wybrać grafikę zamiast placeholdera `lK_rOjCYQ`, zatwierdzić teksty, podpiąć link,
  gdy powstanie mapa / Exhibitions (2026-11-29).

## P1 — fundamenty pod rozbudowę

### Korekta mentorki KLIKA - Misja 8 (nagranie z 2026-12-04, spisane 2026-12-09)

Źródło: https://supercut.ai/share/klika-digital-supercut/tZL3jDQBZLYB8v4KL2UjzD (7:37; od 1:00 ogólne uwagi do całej strony).
Pochwały: układ, animacje z lekkim opóźnieniem, efekt na typografii, relacja zdjęć z typografią, rysowane strzałki
i podkreślenia (spójne), interakcja „classy”; 404 bez uwag.

- [ ] **Nawigacja widoczna przez cały scroll** (3:53-6:23, najważniejsza uwaga). Nav Bar znika przy scrollu i zastępuje go
      pasek „Explore projects” - nie wiadomo, czy to nowa nawigacja / hamburger; nie da się przejść na podstronę ani
      do kontaktu bez zjeżdżania na sam dół. Główna akcja (Contact) musi być dostępna w każdym momencie scrolla.
- [ ] **Pasek „Explore projects” wygląda jak przycisk, a nie jest klikalny** (4:35-5:41). Albo zmienić wygląd (nie jak
      przycisk), albo zrobić z niego wskaźnik sekcji, np. z boku: lista sekcji (Explore projects · My Journey …) z mikro
      scrollbarem, podświetla bieżącą sekcję, klik przewija do sekcji.
- [x] **CTA w hero** (3:08-3:49). ✅ 2026-12-10: wdrożony jeden przycisk „See the works →” w zaokrąglonej ramce (biel 50%; od 2026-12-11 odręczna ramka SVG) pod podtytułem, link /prace (`QTyYgpL81`). Wcześniej: 🟡 2026-12-09: 4 propozycje (A-D) na design page „CTA w hero - propozycje” (`SoriN1W93`, usunięta 2026-12-10); 2026-12-09 dodane 5 wariantów z dwoma przyciskami „See the works” + „Inquiries” (Inquiries 1-5, ta sama strona) - czeka na wybór Piotra. Dodać przycisk pod nagłówkiem / tekstem hero (np. „See works” lub „Contact”), najlepiej
      dwa: jeden w nawigacji (zostaje przez cały scroll), drugi w hero. Zgodne z ustaleniami (CTA „Zobacz realizacje” + „Kontakt”).
- [x] **Strzałka scrolla w hero** (2:27-2:58) ✅ 2026-12-09: biel 50% + pętla ruchu w dół (framer-map.md): animowana (np. delikatne pulsowanie / ruch w dół) i mniej biała (szara),
      bo teraz ma tę samą biel co nagłówek - mniej „in your face”, ale ruchem nadal zachęca do scrollowania.
- [x] **„Back to top” - płynne przewinięcie** (1:50-2:20) ✅ 2026-12-09: link `/#page-top` z płynnym przewijaniem; sprawdzić w Preview / po publikacji, czy działa razem z Lenisem zamiast natychmiastowego skoku: szybkie, ale widoczne
      przewinięcie całej strony, żeby było jasne, że wróciło się na górę. Bez kodowych overridów (ustawienie linku / Lenis).
- [ ] (opcjonalnie, z części o 404, 0:20) Solar Creature na 404 mógłby reagować na kursor (np. patrzeć za myszą).

- [ ] **Widok List na `/prace` (2026-12-06):** uzupełnić w CMS pole **Can visit** we wszystkich pracach i wtedy włączyć
      status w wierszu (`AtjQe7jTl`, teraz ukryty). Strzałka ↗ w wierszu (`UST2pXncf`) jest na razie ozdobą - podpiąć link,
      gdy powstaną podstrony prac. Sprawdzić przełączanie Gallery / List w Preview.

- [ ] **Locations (/prace):** grafiki lokalizacji dla ~~Słonecznego Stwora~~, ~~Kłosa~~ (✅ 2026-12-05) i Pełzaczy (teraz placeholder: drugie ujęcie Herd bez znacznika, 2026-12-08) - podmienić fill
  warstw „map image (zoomed)” w komponencie locations-map.
- [x] ~~**Locations:** link „Open all locations in Google Maps”~~ - zastąpiony paskiem postępu (2026-12-05). Mapa My Maps (`content/mapa-prac.kml`) może wrócić gdzie indziej, np. w Exhibitions.
- [x] ~~**Locations v3 - kafelki we Framerze (Desktop + DL)**~~ (2026-12-10) - sekcja `w0o7TOk6H`, opis w framer-map.md. Do zrobienia:
  - [ ] Sprawdzić w Preview: tempo kafelków, moment zmiany mapy, koniec sekcji (różne wysokości okna).
  - [ ] Decyzja: zostaje v3 czy wraca v2 → usunąć nieużywaną sekcję (i jej komponenty).
  - [ ] Wersja Tablet / Phone dla v3 (teraz tam widoczna stara v2).
  - [ ] Link Maps dla „Warsaw, Poland” (Słoneczny Stwór) - brak też w v2.
  - [ ] Kotwica `#locations` jest na ukrytej starej sekcji - jeśli coś do niej linkuje na desktopie, przenieść `elementId` na v3.
- [ ] **Locations - kafelki zamiast paneli (pomysł Piotra, 2026-12-10):** w Figmie „E.D. Web”, strona „Locations - works”, sekcja
  „Locations - kafelki nachodzące na siebie - 10 wariantów” (`736:41`) - 10 kopii makiety „stan 2 (Pełzacze)” z różną treścią kafelka
  (zdjęcie na górze, etykieta muzealna, grafika w tle, grafika z boku, cytat artystki, pasek kadrów, pełne zdjęcie, praktycznie, pocztówka, trasa).
  Do wyboru przez Piotra. Wymyślone na potrzeby makiety (do potwierdzenia, jeśli wejdą na stronę): dane praktyczne w wariancie 08
  (dostęp, status, sezon, czas dojścia), współrzędne w wariancie 10, kadry w wariancie 06 (jedno zdjęcie w różnych przycięciach).
  Wariant 03 ma od 2026-12-10 tło całej sekcji: białe warstwice terenu (SVG 1200 × 762, najniższa warstwa, zablokowana) -
  plik `content/mapy/topografia-tlo.svg` (wygenerowany skryptem, linie grubsze co 5. poziom, część przerywana).
  **Mapa dopasowana do kafelka (2026-12-10, wszystkie 10 wariantów):** góra mapy = góra aktywnego kafelka (y 237, stos kafelków przesunięty
  o 35 px w dół), wysokość mapy = wysokość kafelka (315-483 px, szer. 520 - zdjęcie mapy 810 × 505 w trybie Fill przycina boki),
  narożniki 16 jak kafelki, pinezka przeliczona na ten sam punkt mapy. Pasek postępu 28 px pod mapą. Wariant 01 ma ramkę 799 px (kafelek 483).
  Do przeniesienia na stronę: mapa w Framerze musi wtedy zmieniać wysokość razem z kafelkiem (albo kafelki o stałej wysokości).
  **Seria „wariant 03 - układ mapy i kafelków” (2026-12-10):** sekcja `743:79` (pod sekcją 10 wariantów treści), 10 wariantów
  na bazie poprzedniego wyglądu wariantu 03 (`742:77`): 01 oryginał, 02 mapa = kafelek 349, 03 kafelek 324 = mapa, 04-05 i 09 pełna
  szerokość z mapą w kafelku, 06 zakładki z nazwami poprzednich prac, 07 kolumny zamienione, 08 mapa = kafelek 440, 10 lista prac
  + mapa w kafelku. W 02-10 nagłówek 44 px (było 60) i kolorowe kafelki pod spodem - propozycje kolorów spoza tokenów
  (od 2026-12-10 jaśniejsze: Herd #DDD4C8, Słoneczny Stwór #EFE6CC, Kłos #DCE1D4; wcześniej #C8BBA8 / #E6D3A3 / #C9D0BC;
  tokeny Card Stone/Straw/Lichen były prawie niewidoczne). Do wyboru przez Piotra.
  Poprawki tego samego dnia (wszystkie 10): nagłówek „Discover the art on site” 36 px pod paskiem (padding intro 101 → 36),
  warstwice zanikają gradientem (maska alfa: pełne do 25 % wysokości ramki, znikają przy 55 %); 04, 05, 09: kafelek 480 px (był 360/324/380),
  stos od y 200.
  **Seria „wariant 02 (mapa i kafelek 349)” (2026-12-10):** sekcja `751:99` (pod serią 743:79), 8 wariantów na bazie 743:201.
  Warstwice: maska alfa pełna do 30 % wysokości ramki, znikają przy 50 %. Grafiki prac mniejsze i cieńsze (linie ×0,45-0,6).
  1 dopracowany układ (pasek z segmentami 01-04), 2 wszystkie kafelki białe (ciemny przycisk, kropki), 3 kolory z prac
  (link z podkreśleniem, cienki pasek z nazwą), 4 kafelki lecą do góry i znikają pod górnym paskiem (bez stosu, kroki z nazwami;
  opis Kłosa = TODO), 5 mniejsza grafika (para przycisków + „Directions”), 6 grafika jako znak w rogu (duży licznik „04”),
  7 przycisk jako stopka kafelka (podziałka), 8 białe kafelki z kolorowym paskiem (kolorowe segmenty). Do wyboru przez Piotra.
  Kopia Piotra `755:133` (02 białe, bez nagłówka i stosu): mapa 520 × 600 od y 81, bez paska postępu, kafelek wyśrodkowany
  w pionie względem mapy (y 207). Zdjęcie mapy 810 × 505 jest tu powiększone ×1,19 - na stronę potrzebny większy plik mapy.
  Pod nią ramka `760:137`: 4 obrazy map z Framera (komponent „Europe”, 2000 × 1296, bez pinezek) - Herd `eGJ5ubBK1`,
  Słoneczny Stwór `z992V9brE`, Kłos `Njz9HZH4f`, Pełzacze `rmK4CRaPb` (ID ramek we Framerze). Ta rozdzielczość wystarcza na mapę 600 px.
  Widoki dla każdej pracy w układzie Piotra z 755:133 (mapa wychodzi za lewą krawędź, kafelek na mapie), y 17334: 01 Herd `762:135`,
  02 Słoneczny Stwór `762:260`, 03 Kłos `762:384`, 04 Pełzacze `762:502`. Teksty jak na stronie we Framerze; rok i kategoria
  Słonecznego Stwora i Kłosa = TODO (brak w works.csv). Bez pinezek (jak w makiecie Piotra).
- [x] ~~**Locations v3 (ED robocze): przywrócić animacje pinezek**~~ - wyłączone i przywrócone 2026-12-13.
- [ ] **Locations:** sprawdzić w Preview wjeżdżanie paneli, zakładki 48 px i moment zmiany mapy (kroki scrolla).
- [ ] **Locations:** zaakceptować copy panelu „Across Europe” (propozycja).
- [ ] **Locations:** Słoneczny Stwór - opis, Context, Material, link See more; Kłos - opis, rok, Context, Material (od artystki).
- [ ] **Locations - przyciski (2026-12-05):** „See the work” jest widoczny, ale bez linku (nic nie robi) - podpiąć, gdy powstaną
      podstrony prac, i zdjąć aria-disabled. **[2026-12-09: See the work podpięte]** Słoneczny Stwór: przycisk „Open in Maps” `D8gjC9XXP` ukryty - czeka na potwierdzony link mapy.

- [ ] **Strona 404 - do akceptacji artystki (2026-12-01).** Podpisy są w CMS Works (pola „Title (EN)”,
      „Short text”). Proponowane tytuły EN: Solar Creature (Słoneczny Stwór), Rain Dance (Taniec deszczu),
      Reclining Goddess (Leżąca bogini), The All-Nourisher (Wszechkarmicielka), Little Flames (Płomyki), Leaves (Liście),
      Crawlers (Pełzacze), Reconstruction of a Tree (Rekonstrukcja drzewa), The Nursing Mother (Homo empathicus / Karmiąca),
      Whirling (Wirowanie), Trace (Ślad), To Myself (Do siebie), Ear of Grain (Kłos), Mr and Mrs Sponge (Państwo Gąbczakowie),
      New Species (Nowy gatunek); prace ukryte na `/prace`: Girl with a Bun (Panna z kokiem), Relief (Płaskorzeźba),
      Olmec Head (Głowa olmecka), Heads and Busts (Głowy i popiersia); Micro voyagers bez zmian (oficjalny tytuł). Braki danych: **Kłos** (rok, materiał, miejsce, opis), **Słoneczny Stwór** (praktyka,
      materiał, opis), **Wszechkarmicielka** (praktyka, opis). Po akceptacji poprawić pola w CMS.
- [x] Strona 404 - **docelowo ok. 10 prac** (zrobione: 8 prac, 2026-12-02) (decyzja Piotra).
- [x] Strona 404 - **inne duże zdanie dla każdej pracy** - wpisane 2026-12-02 (teksty od Piotra, patrz decisions.md).
- [x] **Strona 404 wg makiety Figma `570:346`** (2026-12-02): tło „404”, PAGE NOT FOUND w pasku, duże zdanie z CMS, kreska + meta.
- [ ] Strona 404: **Autoplay wyłączony tymczasowo** (2026-12-02, prośba Piotra) - instancja ArtworkMorph404 (drawing) `uSspJhrOV`,
      kontrolka Autoplay. Włączyć z powrotem, gdy Piotr skończy testy.
- [ ] Strona `/404-2` (`HPrdZ1W2H`) - stara wersja 404? Do usunięcia albo wyjaśnienia (pytanie do Piotra).
- [x] **Strona 404** (2026-12-01): `/404` - pasek `navi-top` bez kreski + zdjęcie na cały ekran, bez przewijania.
- [x] **Strona 404 - komunikat** (2026-12-01): dodany napis „Page not found”; zdjęcie zastąpione pokazem rysunków prac (ArtworkMorph404). Link „Back to home” - Piotr nie wybrał (powrót przez logo w pasku).
- [x] **Przełącznik języków EN / PL w Nav Bar** — dodany wizualnie we wszystkich 4 wariantach (2026-11-15);
      **aktywować** (podpiąć pod lokalizację Framera) na etapie wersji PL.
- [ ] **[KLIKA]** **Podstrony + szablon (Layout Template) z nawigacją i stopką** — Work, Exhibitions (z mapą prac),
      Film / Performance, Publications / Press, About, Contact. **Wstrzymane na prośbę Piotra (2026-11-15).**
      KLIKA wymaga min. 1 zalinkowanej podstrony i Layout Template z top-barem i stopką.
      Gdy ruszą: podpiąć linki w menu, Contact → `/contact` („Read more” → About zrobione 2026-12-28).
- [x] **„Where to see” zniknęło z Nav Bar** (2026-11-20, sprawdzone we Framerze — zmienione ręcznie: ten węzeł to teraz „Awards”).
- [ ] **Ustalić widoczne pozycje menu** — na canvasie: Work · About · Awards (Exhibitions, Film / Performance,
      Publications / Press ukryte); ustalone menu: Work · Exhibitions · Film / Performance · Publications / Press ·
      About · Contact. Czy „Awards” wraca do menu? (pytanie do Piotra, 2026-11-20)
      ⚠ 2026-12-19: to dotyczy menu w ED robocze; w ED Official menu jeszcze nie ma - wrócić przy budowie menu w Official.
- [ ] **Podstrona Exhibitions** — dane gotowe w CMS „Exhibitions” (18 wystaw); zostaje zbudować stronę z listą
      **+ mapa prac i lista miejsc** (dawne „Where to see”, 2026-11-20).
- [x] **Menu (hamburger)** — działa na desktopie, tablecie i telefonie jako wariant Open komponentu Nav Bar
      (2026-11-20, framer-map.md). Do zrobienia: podpiąć `href` linków, gdy powstaną podstrony; URL-e
      Instagram / Facebook (od artystki); link przycisku Contact (`eVB1wQuPY`) — czeka na podstronę Contact; sprawdzić w podglądzie zachowanie przy przewijaniu z otwartym menu.
      Performance nie ma w menu (2026-11-20) — gdy powstanie podstrona, zdecydować, skąd będzie dostępna.
- [x] **Opisy prac po angielsku** — Description wypełnione 2026-12-09 (do akceptacji artystki, zob. sekcja „Strona projektu”).
- [x] **Okładki w CMS** — wszystkie 28 prac ma okładkę z alt-tekstem (2026-11-28; Liście i Płanetnik po obróceniu zdjęć).
      Okładki z `zdjecia_pogrupowane` są małe (ok. 550-1070 px, Micro voyagers 711×400) - przy lepszych plikach podmienić.
      Sposób: folder na Dysku udostępniony przez link, Framer pobiera zdjęcie sam przez `tree.assetReference(...)`
      z adresu pobierania Dysku (z kontenera Dysk i CDN Framera są zablokowane).
- [x] **CMS Works i `content/works.csv` mają po 28 prac** — Tancerz, Żywiciało i Homo empathicus usunięte z obu (2026-11-28, decyzja Piotra).
- [ ] **[KLIKA] Sprawdzić we Framerze** (brak danych w dokumentacji): wrappery z Max Width w sekcjach,
      hover na wszystkich przyciskach, znaczniki HTML (header / nav / main / section / footer),
      nazwy wszystkich warstw, presety na wszystkich tekstach, test 1920 → 390 px.
- [ ] **Przycisk Contact w wariantach Black** paska (Desktop/Tablet/Phone Black) jest niewidoczny — biały na białym.
      Od 2026-11-20 Contact jest w pasku na stałe (prawa strona); potrzebny ciemny wariant przycisku `flntBxkgE`.
- [ ] **Pytania do artystki po lekturze portfolio** (szczegóły w kolumnie `notes` w `content/works.csv`):
      „Słoneczny Stwór”, „Kłos”, „Wszechkarmicielka” — brak w portfolio (dane?); czy „Tancerz” =
      „Taniec deszczu”? (Piotr przyjął, że tak - 2026-11-29; potwierdzić u artystki); „Wszechkarmicielka” — część „Żywiciała”?; rok „Państwa Gąbczaków” i
      „Obsesji” (portfolio 2014, pliki 2015); zdjęcia Ewy — które na About.
- [ ] **Zdjęcia:** zmniejszyć pliki z aparatu (10–31 MB) przed Framerem; brakuje folderów zdjęć dla
      części prac z portfolio (lista w `works.csv` → `notes`).
- [ ] **Autorzy zdjęć** (A. Aubry, Kaja Tarłowska, …) — podpisywać na stronach prac; zebrać brakujące.
- [x] Baza prac zbudowana z portfolio (31 pozycji), lista wystaw/nagród/filmów i biogram (2026-11-14).

- [ ] **Nowa architektura wg ustaleń z 2026-11-14** (decisions.md): menu Work ·
      Exhibitions · Film / Performance · Publications / Press · About · Contact; obecny Nav Bar
      (Works / Info / Awards / Contact) do zmiany.
- [ ] **Mapa prac (na podstronie Exhibitions, dawne „Where to see”):** mapa + lista miejsc — po decyzji artystki, co z pracami
      efemerycznymi i prywatnymi (pola w `works.csv` już są).
      **Szkic (2026-11-30):** `content/mapa-prac.kml` - 17 znaczników do importu w Google My Maps (2 dokładne z linków Google:
      Herd, Kłos; 5 adresów instytucji; 10 przybliżonych - środek miejscowości, współrzędne z OpenStreetMap). Pominięte bez
      miejsca: Ślad (prawdop. Podlaski Przełom Bugu - potwierdzić), Wirowanie (tylko „Polska”) i prace bez danych.
      Do potwierdzenia z Ewą: dokładne punkty, które prace nadal stoją (`can_visit`), Galeria Promocyjna (adres).
- [ ] **Home:** dodać sekcję logotypów instytucji + przyciski „Zobacz realizacje” / „Kontakt” /
      „Gdzie zobaczyć moje prace” (ten trzeci — do ustalenia, czy zostaje; prowadziłby do Exhibitions).
- [x] ~~**Contact:** podstrona z widocznym e-mailem + formularzem~~ - 2026-12-19: bez osobnej strony; Contact w menu przewija do stopki na bieżącej stronie (decisions.md).
- [ ] `/prace` IN SITU: dane od artystki - „Słoneczny Stwór” (opis, kontekst, materiał, link) i „Kłos” (wszystko poza linkiem);
      mapy dla Słonecznego Stwora, Kłosa i Pełzaczy (zrzut widoku 3D Google Maps → `tools/map-engrave.py`).
- [ ] **Materiały tymczasowe w CMS „Works” (Piotr, 2026-12-02):** „Kłos” i „Państwo Gąbczakowie” - wpisane materiały
      są robocze; podmienić na dane od artystki (i potem przetłumaczyć na PL).
- [ ] **Czekamy na artystkę:** inspiracje, lokalizacje prac do mapy, prawdziwy e-mail,
      wybór logotypów instytucji (kandydaci w `content/awards-press.md`), szkic znaku (bez terminu).
      Linki YouTube — 4 są w portfolio (`awards-press.md` → Filmy); zapytać o kolejne (np. „Spójnia”).
- [x] Kolejność prac i kierunek logo ustalone (2026-11-14, decisions.md).
- [ ] **Strona Works `/works`: brak breakpointów Tablet / Phone** (siatka 4 kolumny tylko na Desktop).
- [ ] **Prace „Tancerz” i „Dziki”** — uzupełnić dane w `content/works.csv` (skill `/add-work`).
      Wiersz „Tancerz” i kolumna `order` już są (2026-11-14). „Dziki” = „Herd” — potwierdzone.
- [x] Kolumny na mapę (`maps_url`, `can_visit`) dodane do `content/works.csv` (2026-11-14);
      współrzędne niepotrzebne, jeśli są linki z Map Google.
- [x] **Podpis-logo v2** (2026-12-01): wybrana wersja „dopracowany” (Figma `545:2`) podmieniona jako maska logo w `navi-top`;
      sprawdzone Desktop / Tablet / Phone.
- [x] **Logotyp:** font **Rock Salt** (Google Fonts, Apache 2.0) — 2026-11-20; do akceptacji artystki.

- [x] **CMS „Works”** (31 prac, 2026-11-15; strony listy i detail — jeszcze nie) wg schematu `content/works.csv` + strona listy `/work` i detail `/work/:slug` (zgodnie z brief.md).
- [ ] **[KLIKA]** **Layout Template** z Nav Bar i stopką — warunek przed dodaniem kolejnych stron.
      🟡 2026-11-30: jest szablon **Strona ze stopką** `S7IqzysRp` (stopka + Footer Bar) na `/prace`. Zostało:
      zamienić stopkę w komponent (teraz kopia ramki z Home), ~~dodać do szablonu navi-top~~ (✅ 2026-12-06: `ivAe2vpXt`,
      pasek ze strony `/prace` usunięty), ewentualnie Tablet / Phone w szablonie, podpiąć kolejne podstrony.
- [x] **Tokeny kolorów** Ink / Paper / Line / Muted — dodane i podpięte w miejsce identycznych wartości na Home
      i w komponentach (24 miejsca) oraz w presecie Caption (2026-11-15).
- [ ] **Strona Publications / Press** (ustalona nazwa; dawniej „Awards”).
- [ ] **[KLIKA]** **About** — osobna podstrona (ustalone 2026-11-14); „Read more” na Home ma do niej prowadzić.
      2026-12-18: druga sekcja zbudowana w ED Official (tekst sticky + pionowe zdjęcie, `sO7OTbyM1`) - czeka na sprawdzenie scrolla w Preview przez Piotra, ostateczny tekst bio i autora zdjęcia (decisions.md, 2026-12-18).
      2026-12-16: 3 warianty makiety w Figmie (strona About `822:2`, `docs/about-inspiracje.md`); 2026-12-18: wariant D `906:138`. **2026-12-19: warianty nieaktualne** (strona About zrobiona we Framerze; w Figmie w ramce „Nieaktualne” `946:2`, nad nią aktualne makiety 1200/810/390 `950:194` / `950:494` / `950:814`) - wybór wariantu odpada; na About prawdopodobnie pionowe zdjęcie Ewy (`content/README.md`, folder plików `ewa-dabrowska/zdjecia-ewy/`); potem tekst About z artystką i autor zdjęcia (TODO).
- [x] Decyzja PL/EN — najpierw EN, PL na końcu z przełącznikiem (2026-11-14).
- [ ] Ujednolicić `Copyright`: w stopce są dwa warianty („© 2026 Ewa Dąbrowska” i „… All rights reserved.”).

## P2 — później

- [ ] Press kit do pobrania (bio, zdjęcia hi-res, CV PDF).
- [ ] Analityka (Framer Analytics jest dostępne) — cele: klik w e-mail, wejścia w prace.
- [ ] Dane strukturalne JSON-LD (`Person`, `VisualArtwork`) dla SEO.
- [ ] Wydajność: rozmiary zdjęć i wideo (Bandwidth), `prefers-reduced-motion` dla efektów scrolla.
- [ ] Porządek w design page „Robocze”.
- [ ] **Decyzja do podjęcia później (Piotr, 2026-12-26; temat z 2026-12-18): kiedy przebudować grafiki liniowe** na dwie wspólne grubości i jeden kolor, zmieniane w jednym miejscu, natywnie, bez kodu. Do decyzji Piotra nic nie zmieniać we Framerze i nie robić próby.
  - Opcje: (1) próba na kopii jednej grafiki, reszta po 31.12 (polecane przez Claude); (2) wszystko przed 31.12: jednolite linie na zaliczenie, ale 44 pliki rysunków prac i animowane intro do przerobienia tuż przed terminem; (3) całość po 31.12.
  - Stan: grubości jest kilkanaście (intro na Work i About głównie 1,53 / 1,41 px, Kłos też 0,93 / 0,73, rysunki prac 0,9-2,16). Kolor wspólny (token „Grafiki liniowe” `nsNStuS4a`) tylko w części grafik; odstają kafelki Locations i rysunki prac z CMS.
  - Sposób: Vector Set (kurs M2 4.11). Do sprawdzenia próbą, czy jedna zmiana przechodzi na wszystkie wstawione grafiki. Pełne pomiary: decisions.md, 2026-12-26.
- [x] Framer project skill **`ewa-brand`** z zasadami marki i listą kotwic scrolla (2026-11-15).
- [x] Pole **Gallery** w CMS Works uzupełnione zdjęciami z Google Drive (2026-12-08, 26 zdjęć w 14 pracach, alt po angielsku, bez duplikatów okładki).
- [ ] Gallery - brak dodatkowych zdjęć: patrz `lista-zdjec.md`.
- [ ] /prace Phone: sekcja Locations (mapa + panele sticky) - osobny układ mobilny (np. mapa nad listą 4 kart, bez animacji). Na Tablet sprawdzić w Preview. (2026-12-09)
  - Research wzorców (2026-12-15): 3 sposoby spotykane na stronach - (A) mapa przyklejona u góry ekranu (ok. 40-50 % wysokości), kafelki przewijają się pod nią; (B) mapa na cały ekran w tle, kafelki jako półprzezroczyste karty przewijane po niej (wyśrodkowane - tak robi szablon Mapbox Storytelling poniżej 750 px); (C) bez sticky - każdy kafelek z własną mapą nad sobą. Odradzane: przełączanie kart klikaniem/swipe. Źródło: pudding.cool/process/responsive-scrollytelling. Decyzja Piotra - TODO.
  - Przykłady do podejrzenia (2026-12-15): darmowe komponenty Framera z układem Tablet/Phone - scrollytellingsplit.framer.website, scroll-synced-showcase.framer.website, webx-bodilum.framer.website/components/demo/sticky-editorial; mapa sticky z boku: nbcnews.com/specials/ukraine-attacked-sites-targeted-russia-invasion.

## ED Official, About: trawa na ziemi ukryta tymczasowo (2026-12-18)
- [ ] Trawa na linii ziemi i kępki przy brzozie są ukryte na prośbę Piotra - „tymczasowo”. Do decyzji: przywrócić czy usunąć (decisions.md, 2026-12-18).

- [ ] About: Section 3 jest pusta (wypełniacz) - do zaprojektowania; kolumna 3 w „Images Absolute” intro czeka na grafikę.
- [ ] About sekcja 2: potwierdzić w Preview, że sticky tekstu działa (naprawione 2026-12-18 przez positionStickyTop).
- [ ] Lenis: sprawdzić, czy jest na wszystkich pozostałych stronach (poza Projects i About), i dodać tam, gdzie brakuje.
- [ ] About: Piotr wybiera wariant układu drzew (serie A/B, 8 propozycji z 2026-12-18), potem wdrożyć we Framerze.
- [x] About: układ treści sekcji 2 - wybrany wariant C z rundy 2, wdrożony 2026-12-19 (ED Official).

- [x] **Porządki w typografii (na koniec projektu)** - słowa Piotra (2026-12-18, rozmowa głosowa): „na końcu będziemy musieli się poważnie zastanowić nad uporządkowaniem typografii… żeby był jakiś ciąg logiczny styli tekstowych… żeby one też nie były za dużo”. M.in. teksty sekcji 2 About są teraz ustawione ręcznie, bez presetów.
  Doprecyzowane 2026-12-19 (Piotr): przejrzeć ręcznie ustawione teksty (głównie na `/about` w ED Official) - które da się podpiąć
  pod istniejące style tekstowe, a dla których naprawdę trzeba dodać nowe style.
  2026-12-21: ✅ Piotr wybrał wersję bez wielkich liter, 8 stylów wdrożone w ED Official (`docs/typografia.md`). Zostało: obejrzeć w podglądzie.
  2026-12-21: ✅ nazwy prac na `/work` (List i Grid) i na Home szeryfem (Serif S). Zostało: obejrzeć w podglądzie.
- [ ] Ewa: zatwierdzić lub podmienić roboczy tekst Statement o Sun Creature (robocza 4, pod pierwszym zdjęciem): „A shepherd of clouds stands in the meadows by the Vistula, calling the rain to dry land.” (nowy z 2026-12-27; poprzedni w decisions.md).
- [ ] Piotr: rozmiar Statement na telefonie, 22 (teraz) czy 24 px.
- [x] Szerokie zdjęcia na telefonie (robocza 4): zostaje 5:4 (Piotr, 2026-12-27).
- [ ] **Partners, układ 10B:** gotowe we Framerze (robocza 4), NIEOPUBLIKOWANE (limit transferu; Piotr wybiera: plan Basic albo 1 stycznia). Po publikacji: sprawdzić klik na żywo, zaktualizować makiety w Figmie `1068:904` / `1068:1216` / `1068:1528`, dać znać wątkowi „Zbuduj czystą wersję Sun Creature (robocza 4)” (w tej samej publikacji wychodzi Specifications bez Dimensions).
- [ ] **Partners przy innej liczbie partnerów:** jeden = jedna szeroka ramka, treść na środku (zrobione we Framerze). Dwóch dzieli teraz szerokość na pół; układ dla 2 i dla 4+ ustalić z Piotrem.
- [ ] **Ewa: zleceniodawca do każdej pracy** (prośba Piotra, 2026-12-24), do zakładki Partners (dawniej Client). Przy Słonecznym Stworze potwierdzić: Centrum Myśli Jana Pawła II (źródła w decisions.md 2026-12-24).
- [x] Zakładka Client, Słoneczny Stwór: logotyp Centrum Myśli Jana Pawła II ze znakiem Warszawy wstawiony (2026-12-25).
- [ ] Ewa potwierdza role trzech instytucji przy Słonecznym Stworze (Centrum, Dzielnica Wisła, Zarząd Zieleni).
- [x] ~~Wysłać Zarządowi Zieleni stronę z ich logotypem do akceptacji~~ - Piotr zdecydował 27.12: maila nie przygotowujemy.
- [ ] Przed publikacją: Ewa pyta Centrum Myśli Jana Pawła II, czy możemy pokazać ich logotyp na jej stronie.
- [ ] Zakładki pracy: ✅ klikanie na żywo działa (29.12, 1200 / 810 / 390). Zostaje: przewijanie na iPhonie; ocena Piotra, czy przewijanie na telefonie zostaje (decisions.md 2026-12-27).
- [ ] Dopracować wizualnie ostatnią zakładkę na stronie pracy: Location (Piotr, 2026-12-24). Press gotowe we Framerze 2026-12-27 (ramki, nieopublikowane). Specifications gotowe we Framerze 2026-12-27 (układ 2, nieopublikowane; po publikacji sprawdzić klik na żywo).
  - 2026-12-27: 7 materiałów do Press o Słonecznym Stworze oraz wymiary i materiały z katalogu: `content/awards-press.md` → „Słoneczny Stwór (Solar Creature)”. Czeka na wybór Piotra.
- [x] Solar Creature, telefon: odstęp akapitów opisu ustawiony roboczo na 24 px (było 0) - Piotr ma potwierdzić. → w stylu jest teraz 12 px (27.12).
- [ ] Solar Creature robocza 4 (czysta struktura): Piotr porównuje w Preview z robocza 3 (paralaksa 2 zdjęć, galeria, sticky opisu, końcówka ze stopką) i wybiera, na której pracujemy dalej.
- [x] Paralaksa w galerii i w pionowym zdjęciu na robocza 4: wdrożone i opublikowane 27.12 (decisions.md).
- [ ] Robocza 4, koniec strony: Piotr sprawdza w Preview, czy Previous / Next jest raz, zatrzymuje się u góry i czy wysokość stopki pasuje.
- [ ] Robocza 4 jako szablon, długie tytuły: strefa menu w szablonie ma stałą wysokość dla tytułu w 1 linii, więc przy 2+ liniach menu znika za wcześnie. Łamanie tytułu EN po każdym słowie: naprawione 27.12 (szerokość Fill, decisions.md).
- [x] Serif L na telefonie 32 → 36 px, razem ze strefą menu 345.4 px (2026-12-27, opublikowane).
- [ ] Robocza 4 jako szablon: sprawdzić wjazd tytułu EN, gdy łamie się na 2 linie (przesuw startowy 76 px jest mniejszy niż wysokość 2 linii, więc początek tytułu może być widoczny przed animacją).
- [ ] **Wrócić (prośba Piotra, 2026-12-24):** robocza 4, te same dwa szerokie zdjęcia poziomo na komputerze i tablecie (16:9), a pionowo na telefonie (4:5). Drugie zdjęcie na telefonie: stwór za nisko, za dużo nieba. Pod stworem jest w pliku tylko wąski pas trawy, więc podnieść go można tylko przybliżeniem (próba 1,5×, cofnięta; ustawienia w decisions.md), innym zdjęciem albo osobnym pionowym kadrem. Piotr: prawdopodobnie trzeba będzie dać dwa różne zdjęcia, jedno na komputer i tablet, a na telefon być może inne. Pytanie do Piotra: czy jest oryginał większy niż 2000×1333 px? Od 2026-12-27 na próbę oba zdjęcia mają 3:2 na tablecie i telefonie; jeśli Piotr to przyjmie, sprawa pionowych kadrów może odpaść.
- [x] Szablon `N_JvsmWJG` (robocza 3 i 4): tytuły w kopii Previous / Next w stopce (`fnYAYFpvZ`, `SWztzuryy`) zmienione z H1 na P (2026-12-24, zgoda Piotra).

## Strona projektu z CMS (2026-12-28)
- [x] ✅ 28.12 Preview nowej strony `/work/:slug` na 3 szerokościach (decisions.md).
- [ ] Po publikacji: Contact, a potem Work / About / logo: strona ma się pojawić od góry bez przewijania (decisions.md 2026-12-30).
- [ ] Po publikacji: czy Contact w menu i „Back to Top” przewijają stronę (28.12 wieczorem Back to Top działa w Preview na About; Contact niesprawdzony).
- [x] Rysunki wszystkich prac i zdjęcia, które były w projekcie (28.12). Wybór czeka na ocenę Piotra.
- [ ] Większe zdjęcia od Ewy: patrz `lista-zdjec.md`.
- [ ] Piotr: przejrzeć 20 opisów po angielsku (https://claude.ai/artifact/Rh3HedY8xfe4oAywHPyiQD), potem zgoda Ewy na treść. Ewa: czy Wszechkarmicielka to praca z wystawy „Żywiciało”.
- [x] Rzeźby kameralne: opis, krótkie zdanie i materiały wpisane do CMS (Piotr 30.12, decisions.md). Rok 2025 bez zmian.
- [ ] Od Ewy: opisy (Description): szerszy dla panstwo-gabczakowie; Short text: panstwo-gabczakowie; status i partnerzy prac.
- [x] Kłos: miejsce w CMS poprawione z „Zawoja” na „Stary Bubel, Poland” (Piotr, 30.12).
- [x] ✅ 30.12: robocza 4 i stary szablon `/work-archive` usunięte (decisions.md), nieopublikowane.
- [ ] Partners przy 2 oraz 4 i więcej partnerach: układ do ustalenia.
