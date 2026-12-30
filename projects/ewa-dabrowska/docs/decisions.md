# Log decyzji

Format: data · decyzja · powód · status. Najnowsze na górze.
Status: ✅ przyjęte · 🟡 propozycja (czeka na akceptację) · ❌ odrzucone.

---

## 2026-12-30 - Work (Grid): The Nursing Mother o 24 px niższa na tablecie i telefonie

- **Piotr (18:50, 18:51):** skrócić kafelek o 24 px łącznie, od góry i od dołu, na tablecie i tak samo na mobile. Desktop bez zmian.
- Tablet (`SYGompCql`): `HPuGQ5xjj4e0rR4H9nuRAHEJ5M.jpg`, 1440×2012; przy 810 px kafelek ma 334 px zamiast 358.
- Telefon (`MlbTshKKU`): `c3S0eTH97NAZCqquwmQ5qAFa0cM.jpg`, 1440×1947; przy 390 px kafelek ma 224 px zamiast 248.
  To samo zdjęcie służy obu mobile, więc na szerszym (500-809 px) ucina się proporcjonalnie więcej, np. ok. 40 px przy 600 px.
- Wcześniej oba pola były puste (zwykła okładka `ENeVKrdEC`); wyczyszczenie pola przywraca poprzedni wygląd. Rzeźba w całości, pełna szerokość zdjęcia.
- Podgląd 810, 600 i 390 px: OK. Nieopublikowane.

---

## 2026-12-30 - Work (Grid): Whirling niższy na tablecie, osobne zdjęcia kafelków na tablet i telefon

- **Piotr (18:46):** kafelek Whirling przyciąć trochę od góry i od dołu, tylko na tablecie. Przycięte po 9% z każdej strony: zdjęcie `WZTtDBPDbAWlXaS4ZhRHTB8YaWg.jpg` (769×656, wcześniej 769×800).
- Wysokość kafelka bierze się ze zdjęcia, a film w środku kadruje się sam (cover), po równo z góry i z dołu. Głowa mieści się przez cały film (sprawdzone klatki co 0,5 s).
- **Zmiana w CMS Works:** tablet ma własne pole **„Cover image (tablet)”** `SYGompCql`. Dotychczasowe `MlbTshKKU` nazywa się teraz **„Cover image (phone)”** i działa na obu mobile.
  Puste pole (każde z osobna) = zwykła okładka. Zdjęcia z `MlbTshKKU` skopiowane do nowego pola w 8 pracach, więc inne kafelki wyglądają tak samo.
- **Uwaga na przyszłość:** nowe zdjęcie kafelka na tablet i telefon trzeba wstawić w dwa pola.
- Na stronie Work, na Tablet, zmienna komponentu `lR_oq7h7a` („Image (tablet, phone)”) jest podpięta do `SYGompCql`, na mobile do `MlbTshKKU`. Komponent bez zmian. Kopie robocze Work niesprawdzone.
- Podgląd: 810 px kafelek 204 px (było ok. 248), 390 px bez zmian; desktop nie używa tych pól. Nieopublikowane.

---

## 2026-12-30 - Work (Grid): Small-Scale Sculptures z powrotem w poprzedniej wysokości

- **Piotr (18:41):** przywrócić poprzednią wysokość kafelka, bez ucinania boków. Cofa skrócenie do 2:1 z wpisu „krótsza 4. kolumna”; Owl Spirit zostaje skrócony.
- Nowe zdjęcie: `oVym3UFw17ujzejOp0As7Frj8rs.jpg`, 1800×1321 (proporcje jak przed skróceniem), z wersji z dorobionym ciemnym tłem u góry i na dole. Rzeźba w całości.
- Wstawione w obu polach kafelka (`ENeVKrdEC` i `MlbTshKKU`), więc też na tablecie i telefonie: wysokość ta sama, boki już nieucięte. Hover listy i strona pracy bez zmian.
- Podgląd 1512 (kafelek 247 px, tyle co Solar Creature), 810 i 390 px: OK. Nieopublikowane.
- Końce kolumn zależą od przewinięcia, bo kolumny mają Parallax 88 / 92 / 96 / 100. W oknie 1512×723 kolumna 4 kończy się teraz mniej więcej równo z kolumnami 2 i 3
  (kilkanaście px wyżej na końcu sekcji). Wcześniejsze „80 px niżej” było z okna 1512×801; przyczyna różnicy niesprawdzona.

---

## 2026-12-30 - Home: usunięte śmieci, poprawki i układ warstw według kursu - ✅ (Piotr wybrał „Wszystko, razem z układem”), NIEOPUBLIKOWANE

- **Usunięte (10):** `ncAV3y8gs`, `Vtct7aCcQ`, `Y5qcuTtCO` „fcsef”, `G_rqs_NjS` nav-bar-scroll; ukryte `eBvZBRowr`, `FkWyMEgp5`, `W74JUWfVp`, `dFlKp6nsT`, `uQzebqCsa`, `zVbjLx00C`.
- **Usunięte zbędne stacki:** `aQvhOQl2i` footer-reveal-wrap (About jest teraz wprost w Main) i ramka bez nazwy `a75O809_M` (zdjęcie `A0349sym6` jest wprost w `Us4hnHVYo`).
- **About:** sekcja `cMqXr8Vbj` „About” (tag section, clip, padding 220 40 200 / 280 24 200 / 220 16 80), w niej wrapper `rcotfbjpO` (div, max 1600, bez paddingu, gap telefon 47 → 48). Cel koloru paska dalej `cMqXr8Vbj`.
- **Hero `m7co9cwAL`:** bez max width. `jmG4wNrd5` bottom elements: środek 50 %, szerokość 100 %, max 1680, padding 0 44 0 40 / 0 24 / 0 16 (było: left 40, right 43).
- **Znaczniki:** Main = main, Hero i Work = section; „& Sculpture” `vpPlstIgh` H1 → P (jeden H1: „Land-Art”), „Practice” H3 → H2; rysunki Practice Aria Hidden.
- **Link:** zdjęty z ramki `TKyIamanV`, zostaje na `FmsctfxQ7`.
- **Podpisy zdjęć:** wysokość Fit. Wyższe o 3-7 px, więc bottom zdjęć `YtgxInlFG` i `v6ihzv4kH` zmniejszone o tyle samo i zdjęcia stoją jak wcześniej.
- **Paddingi nagłówka (zastępuje wcześniejszy wyjątek „nie zaokrąglać”):** `iRHoJAOY3` 20 / 20, tablet 16 / 16 / 240, telefon 16 / 8; `WBZmTzWqw` tablet 252. „&” i „Explore Works” dalej równo, wiersze na tablecie przesunięte o 1-3 px.
- **Zdjęcie Słonecznego Stwora na telefonie:** kadr bez zmian. Zapowiedź na karcie, że będzie większe o ok. 35 px, była błędna: bez ramki wyszłoby poza ekran, więc ma od razu 276 × 316.
- **Ukryte paski usunięte (zgoda Piotra 30.12, 19:36):** `ZdUJ_Njfj` Explore bar i `ajV8mxNu0` About bar, razem z `ZUgX9K6iw` „trigger bar hide”, który służył tylko im. Nic się nie przesunęło na 3 szerokościach. Kopie pasków są jeszcze na `/home-about-proba`.
- **Sprawdzone:** pozycje warstw przed i po na 3 szerokościach; Preview 1200, 1900, 825 i 390 (ruch zdjęć, przyklejony cytat, kolor paska, link do Work). Strona próbna `/home-about-proba` ma jeszcze stary układ warstw.

---

## 2026-12-30 - Work (Grid): krótsza 4. kolumna na komputerze

Piotr chciał skrócić 4. kolumnę kafelków na komputerze i wybrał dwa kafelki (Nursing Mother bez zmian):

| Praca | Nowe zdjęcie kafelka (`ENeVKrdEC`) | Poprzednie, dziś w polu „Cover image (tablet, phone)” (`MlbTshKKU`) |
|---|---|---|
| Small-Scale Sculptures | `azVd9YCIsuZwt2sEdSy5tff5Ec.jpg`, 1600×800 (2:1, pełna szerokość, ucięte tylko czarne tło) | `qqXAad38c5n4JDU2BGvXANqhLA.jpg` |
| Owl Spirit | `hWfwMi6EB6cGFZXemJ7xHUV38xc.jpg`, 1025×1281 (4:5, ucięty dół) | `YFnNyJ8AQXa03hz2AZueTbvqdY.jpg` |

- Tablet i telefon, strony prac i hover listy bez zmian.
- Na ekranie 1512 px kafelki są niższe łącznie o ok. 190 px (z proporcji zdjęć); w podglądzie kolumna 4 kończy się ok. 80 px niżej niż kolumny 2 i 3.
  Zastępuje to wcześniejszy zapis „ok. 90 px” z wpisu o 4 kafelkach.
- Podgląd sprawdzony na 1512 i 810 px; na 390 px obejrzane Small-Scale Sculptures, Owl Spirit nie.
- Nieopublikowane.

---

## 2026-12-30 - Work (Grid): nowe zdjęcia w 4 kafelkach, Kropemann ma slajder - ✅ sprawdzone w Preview, NIEOPUBLIKOWANE

Prośby Piotra (18:05-18:20). W kafelkach zmienione tylko pola Cover image `ENeVKrdEC` i Cover image (tablet, phone) `MlbTshKKU` (ten sam plik), z nowym altem po angielsku. Zdjęcia na stronach prac i hover listy `owi2IsC9a` bez zmian. Kopia Work „Robocza - pasek telefon (próba)” bierze te same pola.

| Praca | Teraz | Było |
|---|---|---|
| Little Flames `hi63Mr6_q` | `W3ZYwGkO` 1440×1440, całe zdjęcie | `xnkBCy5OOwMAgQe37gEw0Mqw` 740×629 |
| Ear of Grain `pkiJgE0Ya` | `Tx73fh9l` 1077×1368, kadr z `oW2XDSPv`, cały kłos na środku, ok. 80% wysokości | `qJZR3JZ0RmiwFrFNtL3ctta9HQ` 2969×4216 |
| Crawlers `jTrgPBpAh` | `hEJ7l59v` 1035×760, kadr z `1N31cM6z`, największa rzeźba na środku, dwie mniejsze też całe | `mNtdClcX9YvZFkpYvsfvkMtTiZI` 1471×1080 |
| Trace `WcE7DIeyp` | `VCxdRNwb` 1080×1144, całe zdjęcie, bez kadrowania | `k9FdLPsWj5kVQHyPDuIpsjvrk` 783×575 |

- **Kolumny:** proporcje kadru kłosa (1,27) dobrane tak, żeby wyrównać wyższy kafelek Little Flames w tej samej kolumnie. Trace jest wyższy, więc przy 1512 kolumna 4 kończy się ok. 90 px niżej niż pozostałe (Piotr widział montaż z przesunięciem i napisał „ok”).
- **Sprawdzone:** 1512, 810 i 390 (Crawlers na 390 widoczny tylko fragment).
- **Kropemann `PC9Kixkxd`:** do Project page gallery `LQu8DwI5z` doszło czwarte zdjęcie, zbliżenie głowy `XHy4SKN4` (to samo co Portrait image), bo slajder działa od 4 zdjęć. Sprawdzone na 1512, 810 i 390.

---

## 2026-12-30 - Work (Grid), The All-Nourisher: film w kafelku bez pierwszej sceny - ✅, NIEOPUBLIKOWANE

Piotr: animacja w kafelku ma się zaczynać od drugiej sceny. Opis pierwszej sceny (szeroki, jasny widok oranżerii, 0-6,5 s) potwierdził przed zmianą.

- **CMS Works `HyQHTegat`:** film `i9vBMSApT` = `3EShDgD4KxOS5ryrQHuIeDxvA.mp4` (od 6,5 s oryginału do końca, trwa 6,5 s, 0,69 MB, bez dźwięku), pierwszy kadr `OTMlk9dK7` = `mFTxEdTusnwYtHTVHMXgXEMC9ag.jpg` z nowym alt. Dalej gra w pętli.
- **Stopka bez zmian:** ma cały film (13 s). Kafelek i stopka używają teraz dwóch różnych plików, więc na Work pobierają się oba.
- **Powrót:** film `XiCzw1IX39UEvP11vGxlZgNf8Sg.mp4`, kadr `kUUiz59GSynnBQxtshfJzk2RIZs.jpg`.
- **Sprawdzone w Preview (Chrome):** 1200, 810, 600 i 390: tylko druga i trzecia scena, film wraca do początku. Niesprawdzone: Safari i prawdziwy telefon.

---

## 2026-12-30 - Home, sekcja About: dłuższy sticky cytatu, wersja próbna - 🟡 CZEKA NA OCENĘ PIOTRA, NIEOPUBLIKOWANE

**Zmiana 20:41 (zrzut Piotra), aktualna:** cały dwuwierszowy cytat zatrzymuje się wyśrodkowany w pionie względem napisu „Land Art & Happenings” (pierwszy wiersz nad jego środkiem, drugi pod). Tylko gap w `about-quote` `V4o9i3HtP` na Desktop: **207**. Wcześniejsze próby, odrzucone: 184 (góra cytatu do kreski, opis niżej) i 226 (pierwszy wiersz na linii pisma napisu). Sprawdzone w Preview na 1200, 1500 i 1920: środki się zgadzają, cytat na nic nie nachodzi. Zmiana wysokości wiersza listy lub odstępu nad Practice = poprawić 207.

Piotr (18:31): na boku alternatywna wersja, w której cytat „Every blade of grass…” jedzie nie do dolnej krawędzi zdjęcia, tylko do chwili, gdy jego górna krawędź zrówna się z pierwszą kreską listy Practice.

- **Osobna strona `/home-about-proba`** `XSTs4AZ7j` w ED Official: pełna kopia Home, wersja robocza (Draft), bez linku w menu. Oryginalna Home bez zmian.
- **Tylko Desktop (od 1200 px).** Tablet i telefon jak na Home, bo tam cytat stoi nad zdjęciem i nie jest przyklejony.
- **Budowa:** `about-quote` `V4o9i3HtP` ma wysokość auto (było: proporcje 1,5) i gap 184; pod `quote-sticky` `StKUgViCp` nowa pusta ramka `quote-track (wysokość zdjęcia)` `qxUN7s5t3` (proporcje 1,5, ukryta na Tablet i Phone, gdzie gap 14).
- **Skąd 184:** od dołu zdjęcia do kreski jest 192 px (160 + 20 + 12), minus 8 px, o które litery zaczynają się niżej niż ramka tekstu. Zmiana odstępu nad Practice = ta sama zmiana gap.
- **Sprawdzone:** pozycja końcowa na zrzucie z canvasu przy 1200 (góra „E” na wysokości kreski, różnica 1 px); model układu w zwykłej przeglądarce przy 1200, 1440 i 1920 daje to samo. Cytat na nic nie nachodzi. Preview nie: komputer Piotra był offline.
- **Jeśli tak:** przenieść te same ustawienia na Home (`Gao9VgtXv`, jedna nowa ramka) i usunąć stronę próbną. Jeśli nie: tylko usunąć stronę.

---

## 2026-12-30 - Rzeźby kameralne: szersze i większe zdjęcia w slajderze - ✅ sprawdzone w Preview, NIEOPUBLIKOWANE

Piotr (15:12): na komputerze i tablecie dać więcej tła po bokach, żeby zdjęcia wyglądały na szersze; zdjęcia są nieostre, poprawić jakość.

- Project page gallery `LQu8DwI5z`, pliki złożone od nowa z oryginałów z folderu Piotra bez zmniejszania, proporcje 2:1 (były 3:2): `cB9x7P0d` (głowa olmecka), `9dZ1DE9g` (głowa z kokiem), `TsvxDXZC` (długa twarz na wprost), `62zdxjpL` (długa twarz z boku). 4800×2400, a `TsvxDXZC` 3742×1871, bo tyle ma oryginał. Były: `QPmaYz19`, `qw4ZEqSq`, `hZ8xTht5`, `JI1qiJJA` (2400×1600). Telefon bez zmian.
- **Nieostrość, przyczyna znaleziona:** oryginały i pliki są ostre. Framer liczył rozmiar zdjęć w slajderze z małych liczb pomocniczych w szablonie (86%, miara 112,6 px), więc w `sizes` wpisywał ok. 170 px, a przeglądarka brała kopię 512 px i rozciągała ją do ok. 1000 px. Odczytane z opublikowanej strony The All-Nourisher (tam działa ten sam slajder). Dotyczy slajderów wszystkich prac.
- **Poprawka w szablonie (działa, dotyczy slajderów wszystkich prac):** „miejsce na zdjęcie” `zBnjrWXWe` ma Min Height 520 px na Desktop i 320 px na Tablet, na Phone bez. Framer liczy `sizes` osobno dla każdego zdjęcia, a wysokość w % zamienia na 86 px; minimalna wysokość daje mu prawdziwą skalę. Jest zawsze mniejsza od rzeczywistej wysokości (529 px przy 1200, 326 px przy 810), więc układ się nie zmienia. **Nie usuwać i nie zwiększać; nie dawać w vh** (w wysokim oknie powiększyłaby zdjęcia). Wcześniejsza próba z ukrytą warstwą „ostrość” `zKA3JZDVn` nie działała i jest usunięta.
- **Złoty środek wagi (prośba Piotra 15:27: ostre, ale maksymalnie lekkie):** w CMS pliki 2800×1400, czyli tyle, ile slajder pokazuje na ekranie Retina przy ok. 1440 px. Cztery zdjęcia ważą razem ok. 460 KB; kopie 4096 px ważyły ok. 1,3 MB, a 2048 px ok. 260 KB, ale były trochę bardziej miękkie. Pliki: `jebruMXI`, `lG6c36vd`, `6lkwmVZN`, `hOxVycWO` (zastąpiły `cB9x7P0d`, `9dZ1DE9g`, `TsvxDXZC`, `62zdxjpL`). Zasada na przyszłość: zdjęcia do slajdera o wysokości ok. 1400 px, nie większe.
- Sprawdzone w Preview (30.12 wieczorem): 1512 i 810 ostre, The All-Nourisher na 1512 też. Przy 1512 ostatnie zdjęcie 2:1 kończy się ok. 77 px za prawym marginesem (ok. 37 px za krawędzią okna), rzeźba widoczna w całości. To znane ograniczenie miary, dokładnej przy 1350 px; koniec rzędu na 810 nieoglądany.

---

## 2026-12-30 - Rzeźby kameralne: w slajderze ciemne tło, na telefonie pionowe oryginały - NIEOPUBLIKOWANE

Piotr (15:03): „Zrób tak, ale to rozwiązanie na razie zastosujmy tylko na tej stronie Wybranego projektu.” Na inne prace nie rozszerzać bez jego prośby.

- **Komputer i tablet:** pole Project page gallery `LQu8DwI5z` ma 4 pliki 2400×1600, pionowe zdjęcie z dodanym ciemnym tłem po bokach: `QPmaYz19` (głowa olmecka), `qw4ZEqSq` (głowa z kokiem z boku), `hZ8xTht5` (długa twarz na wprost), `JI1qiJJA` (długa twarz z boku). Były: `mH1tqDQ3`, `3MAFYofs`, `2I2RIM4f`, `X8WoxbID`.
- **Telefon:** nowe pole CMS **Project page gallery (phone)** `zXHYPZnk_` (obrazek `meK_jemcv`), te same ujęcia w pionie: `WUIT3HpG`, `Sg2W9e8H`, `Moq1oWsJ`, `lVVzS1tb`. Wypełnione tylko w tej pracy.
- **Szablon `U0KYpEZeK`:** w `fKsVgOpXJ` nowa ramka „zdjęcia na telefon (z CMS, tylko Phone)” `Gi3mdWaOd` ze zdjęciem `GELRW_Y1O`. Widoczna tylko na Phone i tylko, gdy pole jest wypełnione; wtedy zwykły „ekran” `Ps2q9cA6s` jest na Phone ukryty. Puste pole = wszystko jak dotąd.
- Ograniczenie: działa w pracach, które mają w slajderze co najmniej 4 zdjęcia (rząd 1-3 zdjęć `kobXYFhuE` nie ma tej wersji).
- Sprawdzone w Preview: 1512, 810, 390. Inne prace na 390: The All-Nourisher (slajder, 5 swoich zdjęć) i Planetnik (bez slajdera), bez zmian.

---

## 2026-12-30 - Rzeźby kameralne: warianty slajdera z pionowymi zdjęciami - wybrane i zrobione (wpis wyżej)

Piotr (14:49): prawie wszystkie zdjęcia tej pracy są pionowe, a slajder pokazuje poziome wycinki; prosi o warianty. Strona bez zmian, obrazki: `/mnt/project-files/ewa-dabrowska/slajder-pionowe-warianty/`.

- **A (rekomendacja):** całe pionowe oryginały 2:3. Bez zmiany szablonu (pionowe są już w slajderach All-Nourisher i Kłos). Potrzeba 5 zdjęć: przy 1440 rząd przesuwa się wtedy o ok. 670 px, przy 4 tylko o ok. 260 px. Na telefonie kolumna ma ok. 2750 px zamiast ok. 1000.
- **B:** pionowe na ciemnym tle w pliku 3:2. Bez zmiany szablonu, przeróbka każdego pliku. Nie pasuje do zbliżenia płaskorzeźby (KPO_3), które wychodzi poza kadr.
- **C:** dwa pionowe sklejone w jeden plik. Bez zmiany szablonu, ale slajder działa od 4 plików, więc potrzeba wszystkich 8 pionowych zdjęć (także głowy z kokiem, która jest już w Details).
- Liczby dla A-C policzone z ustawień szablonu, nie sprawdzone w Preview.

---

## 2026-12-30 - Rzeźby kameralne: nowe zdjęcie w Details i pełna szerokość pierwszego zdjęcia

Prośby Piotra (14:34 i 14:35). CMS ED Official, praca `SMqnlHaFC`, nieopublikowane.

- **Details (pionowe):** głowa z kokiem, `9wzKFKXzlPEkhRhMbRi8UnA6w5E.jpg` (KPO_1). Było: `kO6QeKt4iL4fP2UZLUobIFZA.jpg` (bogini od strony głowy), zostaje w Gallery.
- **Photo 1 (pierwsze duże):** `MXiHKAwDreUwZygQXvpxtuHQs.jpg` (2400×2000). Było: plik o początku nazwy `qqXAad38c5n4JDU2BGvXANqhLA.jpg`, przycięty po bokach o ok. 6% z lewej i 4% z prawej względem oryginału.
- Oryginał (bogini KPO_1, 3:2) ma pełną szerokość, ale ramka na tablecie i telefonie jest wyższa niż 3:2 i znów cięłaby boki. Dlatego do pliku dodano u góry i u dołu po 200 px ciemnego tła (odbicie lustrzane brzegu zdjęcia). Samo zdjęcie w środku bez zmian.
- Sprawdzone w Preview: 1512, 810, 390.
- **Photo 2 (drugie duże, prośba Piotra 14:40):** bogini od tyłu (KPO_2), `t2bS5BCOgGyX1UvG6R8SThr2l5E.jpg` (2400×2000), z takimi samymi pasami tła u góry i u dołu. Było: `aIHsE2BJpQHI8qpQe2lVi8f92M.jpg` (bogini z bliska), dopisane na koniec Gallery. Sprawdzone w Preview: 1512, 810, 390.
- Slajder: zbliżenie głowy z kokiem powtarzało ujęcie z Details tuż nad nim, więc przeszło na koniec. Nowa kolejność: głowa olmecka (`mH1tqDQ3`), głowa z kokiem z boku (`3MAFYofs`), relief z bliska (`2I2RIM4f`), zbliżenie głowy z kokiem (`X8WoxbID`). Była: `X8WoxbID`, `2I2RIM4f`, `mH1tqDQ3`, `3MAFYofs`. Zmiana zaproponowana przez Claude, Piotr jeszcze jej nie potwierdził. Sprawdzona w Preview na 1512.

---

## 2026-12-30 - Rzeźby kameralne: 6 małych zdjęć w polu Gallery podmienionych na duże - NIEOPUBLIKOWANE

- Piotr: „Zobacz, które z tego folderu można podmienić” (folder `wetransfer/images/Rzeźby kameralne`, 10 plików KPO). Praca `SMqnlHaFC`, pole Gallery `FWmJ_rvoi` (niewidoczne na stronie). Kolejność i alty bez zmian.
- Było → jest: `vqvIVgmP` → `9wzKFKXz` (panna z kokiem KPO_1), `zP0Afu2c` → `DJF8auW5` (panna KPO_2), `r1czlr4h` → `WE07JrMF` (płaskorzeźba KPO_2), `8W6CSGC8` → `92DQH93o` (głowa olmecka KPO_1), `NnYc0p6J` → `IGxMYUZM` (olmecka KPO_2), `KkD0WUK4` → `TURtBLsdb536vmCv4QRU0Kzi3w.jpg` (bogini od tyłu KPO_2, 2400 x 1600, nowy plik). Pięć pierwszych dużych plików było już w CMS przy ukrytych pracach.
- Nie podmienione: `UaR431MJ` (bogini od strony głowy), bo duża wersja `kO6QeKt4` już jest w tej galerii.
- Brak dużych plików: `Gwc2NQtH` (głowa z jesionu z przodu), `Z2ilzsFI` (jej profil), `N2hlGl4c` (sosnowa głowa z sękami). Piotr ma podesłać, jeśli je ma.
- Zdjęcia widoczne na stronie pracy są zrobione z plików z tego folderu, wystarczą.

---

## 2026-12-30 - Podkreślenie linków Instagram i Facebook w stopce: kolor tekstu, 1 px niżej - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** podkreślenie na hover ma być tego samego koloru co tekst linków i jeden piksel niżej.
- Nowy styl linku „Footer Social Link” (`KtRbtOFk8`), tylko dla `fn5hDUUXT` i `ryraGTSmK`: kopia „Breadcrumb Link”, na hover podkreślenie w Text Black (`2f9d9b90…`, jak tekst), offset 2 px (domyślny „auto” wypadał ok. 1 px).
- Osobny styl, bo „Breadcrumb Link” (`JTNd8ETKs`) mają też okruszki „All Works” na stronie pracy i w archiwum; tam bez zmian.
- Zmierzone w Preview (974 px): linia zeszła o ok. 1 px, kolor równy tekstowi (#1B1B1B). Przed zmianą kolor też był praktycznie ten sam, teraz jest ustawiony na stałe.
- Preview nie pokazuje zmian stylu linku na bieżąco: trzeba kliknąć odświeżenie w podglądzie.

## 2026-12-30 - Rzeźby kameralne: roboczy opis po angielsku - ✅ w CMS (Piotr: „Tak”), NIEOPUBLIKOWANE
- **Piotr** przysłał polski tekst (wcześniej tego dnia odłożony): `content/sources/rzezby-kameralne-opis-2026-12-30.md`. Praca w CMS: `SMqnlHaFC`.
- **Description (407 znaków, 2 akapity; oryginał w pierwszej osobie, tu w trzeciej jak w innych pracach):**
  - This series centres on the human head and draws on early art and the forms of Olmec culture. What interests the artist is a compact, simplified form and its expressive power.
  - Most of the sculptures are made of wood, others of bronze and acrylic resin. Some begin without a 3D model. The series is still open: more heads and fragments of the body are planned, some of them more abstract, in various materials.
- **Short text (89 znaków):** An ongoing series of heads, where the material sometimes leads the way to the final form.
- **Różnice z CMS:** Materials „lime wood” i Material (project page) „Lime wood”, a tekst podaje głównie drewno oraz brąz i żywicę akrylową; zmienione za zgodą Piotra na „wood, bronze, acrylic resin” / „Wood, bronze, acrylic resin”. Rok w CMS 2025, a rzeźby w portfolio mają lata 2020-2025 i cykl trwa: rok do potwierdzenia, na razie bez zmian. W portfolio jest żywica, brązu nie ma. Na zdjęciach w galerii samo drewno.
- Zrzuty canvasu w 3 szerokościach bez zastrzeżeń, Preview niesprawdzone. Zdanie o głowach stoi między dwoma zdjęciami leżącej bogini (Photo 1 i 2); zmiana zdjęć do decyzji Piotra.

## 2026-12-30 - Zdjęcie w Materials na About: podmienione na oryginał

- Piotr poprosił o odszukanie odpowiednika zdjęcia z sekcji Materials (węzeł `HgzxSUhIL`) w folderze na jego komputerze
  `Downloads/wetransfer_20240122_175545-jpg_2026-12-29_2124`. To ten sam kadr: `20240209_164704.jpg`, 4032 x 3024 (oryginał z telefonu).
- Obecne zdjęcie na stronie (2304 x 1728) różni się od oryginału w szczegółach: inna twarz Ewy, na kalendarzu 2022 zamiast 2023,
  brak pierścionka i szwów na prosiakach. Wygląda na wersję powiększoną przez AI (wniosek z porównania, nie potwierdzony).
- Rekomendacja: podmienić na oryginał, zmniejszony przed wgraniem. Piotr: „podmien na 20240209_164704” (30.12).
- **Zrobione:** `HgzxSUhIL` ma `h0SoOdNnmmSZSOej0eqVSsEo.jpg` (2400 x 1800, ok. 0,5 MB); kadr, alt i ruch przy scrollu bez zmian.
  Poprzednie zdjęcie: `CTAIV60uTLPMK0K0cnZT9MZ4jI.jpg`. Nieopublikowane.
- Ta sama seria: `20240209_164707`, `164710` (podobne kadry), `164735`, `164748` (widok z góry na całą pracę).

---

## 2026-12-30 - Work: Kłos wyżej tylko w widoku List - ✅ (Piotr), NIEOPUBLIKOWANE
- **Piotr:** kafelki nie odzwierciedlają chronologii, więc Kłosa przenieść tylko w widoku List, a w układzie kafelkowym zostawić.
- Lista `uUEzf1run` sortuje teraz po polu CMS **Order** `u1mk5_i6Y` rosnąco (wcześniej brała ręczną kolejność z CMS). Kafelki dalej biorą ręczną kolejność wierszy w CMS i Works column. **Zasada: kolejność na liście = pole Order, kolejność kafelków = kolejność wierszy w CMS.**
- Order i ukryte Works no.: Kłos 4 (za Herd), prace z dawnych miejsc 4-23 o jeden dalej. `works.csv` tak samo.
- Previous / Next bez zmian: Kłos dalej między To Myself i Mr and Mrs Sponge (jak w kafelkach).
- Zrzuty canvasu: lista na komputerze, tablecie i telefonie, kafelki na komputerze bez zmian. Hover w Preview na szerokości tabletu (974 px) zgodny z zasadą z 25.12: Kłos (4.) pokazuje zdjęcie pod wierszem, Small-Scale Sculptures (5.) nad wierszem. Na szerokości komputera nieobejrzany (okno było za wąskie); warunek jest ten sam.
- **New Species** (2018) też przeniesiony tylko na liście, zaraz za To Myself (Piotr: „Tak, tak”): Order 25, dalej Mr and Mrs Sponge 26, Billboard 27, ukryta Obsesja 28. Kafelki bez zmian.

## 2026-12-30 - Kłos (Ear of Grain): rok 2026 - ✅ (Piotr), NIEOPUBLIKOWANE
- **Piotr:** „Przy Kłosie rok 2026”. CMS `pkiJgE0Ya`, Year `M2WFSGrF4` = 2026 (było puste). Rok widoczny na stronie pracy pod miejscem, sprawdzone na zrzutach canvasu w trzech szerokościach.
- Lista na Work skraca kraje (Poland -> PL) z ręcznej listy miejsc. Dopisane „Stary Bubel, Poland” -> „Stary Bubel, PL” w 5 miejscach (`UhwwNQLsn`, `Vrx8uPONV`, `U4igR1g1e`, `GDnz7L5mr`, `ls3BbgQ4Z`). Każde nowe miejsce w CMS trzeba tam dopisać.

## 2026-12-30 - Strona pracy: paralaksa dużych zdjęć w połowie drogi - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr** po zmniejszeniu o połowę: „jakby w ogóle nie było tej paralaksy”; ma być trochę większa, ale nie taka jak pierwotnie. Zastępuje wartości ruchu z wpisu „mniejsza paralaksa” (niżej), ramka na komputerze zostaje 1.65.
- `Et3tfBPC8` i `wbIWmbn_h` (szablon `U0KYpEZeK`, wszystkie prace), pierwotnie → teraz:
  - Desktop: -56 / -15 / 28 → -33 / -5 / 28 px, zdjęcie 1.5. To maksimum przy tej ramce na 1200 px (zapas 33,9 px z każdej strony); większy ruch wymaga wyższego zdjęcia, np. 1.45.
  - Tablet: -17 / 3 / 17 → -12 / 0 / 12 px, zdjęcie 1.43.
  - Telefon: -6 / 2 / 6 → -4 / 0 / 4 px, zdjęcie 1.2.
- Sprawdzone w Preview na Kłosie: 1200 / 810 / 390, bez pustych krawędzi, cały czubek widoczny.

## 2026-12-30 - Strona pracy: mniejsza paralaksa dwóch dużych zdjęć, mniej ucinania - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** „delikatnie mniejszy ten paralaks. Bo te zdjęcia często są za bardzo ucięte”. Dotyczy szablonu `U0KYpEZeK`, więc wszystkich prac. Sam mniejszy ruch nie pokazuje więcej zdjęcia, dlatego ramka na komputerze jest też trochę wyższa.
- Photo 1: ramka `g4IWnZW93`, zdjęcie `Et3tfBPC8`; Photo 2: ramka `dSj3dUK7Z`, zdjęcie `wbIWmbn_h`. Wartości przed → po:
  - Desktop: ruch -56 / -15 / 28 px → -28 / -8 / 14 px; ramka 1.78 → 1.65; zdjęcie 1.5 bez zmian. Ze zdjęcia 3:2 widać ok. 91% wysokości zamiast 84%.
  - Tablet: ruch -17 / 3 / 17 px → -8 / 1 / 8 px; zdjęcie 1.4 → 1.45; ramka 1.5 bez zmian.
  - Telefon: ruch -6 / 2 / 6 px → -3 / 1 / 3 px; zdjęcie 1.18 → 1.21; ramka 1.25 bez zmian.
- Zapas zdjęcia musi być większy niż ruch, inaczej widać puste krawędzie. Wersja „cały dół zdjęcia” (`Nag6UegRV`) i ramka wideo (`G5hJMhtbc`) bez zmian.
- **Kłos, Photo 2:** to samo zdjęcie z pełnego oryginału Piotra (`DSC02949.JPG`), z większym zapasem nieba: `oW2XDSPvodWqmE8k4T9gZXccyQ.jpg`, 2400 × 1600 (było 1528 × 1025, `FT5xTgR3GBAfD5PfWsywb9Vb0g.jpg`). Cały czubek widoczny na każdej szerokości.
- Preview: Kłos na 1568 / 810 / 390, Solar Creature i The All-Nourisher na 1568. Pustych krawędzi brak.

## 2026-12-30 - Kłos: dwa duże zdjęcia zamienione miejscami - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- CMS `pkiJgE0Ya`: Photo 1 `zi0ZrPu1i` = Kłos na środku, łąka i drzewa (`eJLY6YFVRzUIEnZsu7JZDkFckQ.jpg`); Photo 2 `Tv8ln7Dgq` = Kłos z bliska na tle nieba (`FT5xTgR3GBAfD5PfWsywb9Vb0g.jpg`, 1528 × 1025). Szablon i slajder bez zmian. Zastępuje układ Photo 2 z wpisu niżej.
- Preview 1514 / 1200 / 850 / 390: Photo 1 pokazuje całego Kłosa. Photo 2 na komputerze (kadr 16:9) ucina kawałek cienkiego czubka u góry; na tablecie czubek widoczny w całości, na telefonie też.

## 2026-12-30 - Kłos: drugie duże zdjęcie z całym Kłosem - ✅ (Piotr: „Ono jest super, ja bym je zostawił”), NIEOPUBLIKOWANE
- **Piotr:** Kłos na drugim dużym zdjęciu był ucięty; wolał inne zdjęcie niż zmianę kadru. Ucięty był już w samym pliku, więc kadr by nie pomógł.
- CMS `pkiJgE0Ya`, Photo 2 `Tv8ln7Dgq` = Kłos na środku, łąka i drzewa (`klos-meadow-trees.jpg`, 2048 × 1365). To samo zdjęcie jest też drugie w slajderze (slajder działa od 4 zdjęć).
- Poprzednie Photo 2 (`gLLmq7015PEU1DXuntXdJnuFHh8.jpg`, 2800 × 1866) zachowane w polu Gallery `FWmJ_rvoi`. Szablon bez zmian. Cały Kłos widoczny w Preview na 1568, 850 i 390 px.

## 2026-12-30 - Ear of Grain (Kłos), Partners: Landart Festiwal - ✅ (prośba Piotra), NIEOPUBLIKOWANE; Sami Swoi ✅ placeholder z nazwą, 🟡 logotyp do podmiany

- **Landart Festiwal:** Partner 1 w `pkiJgE0Ya`, rola „Partner” (nie „Organiser”: organizatorem festiwalu jest Fundacja Latająca Ryba i Urząd Marszałkowski Woj. Lubelskiego). Logotyp czarny, wektor z oficjalnego pliku dla prasy: https://landart.lubelskie.pl/for-press/ (`Landart_Festiwal_logo.pdf`), przycięty do krawędzi znaku; kopia w plikach projektu `ewa-dabrowska/partners-klos/`.
- **Agroturystyka Sami Swoi:** Partner 2, rola „Partner” (rola do potwierdzenia przez Ewę). Właściwa strona (link od Piotra): https://noclegi.xn--janw-sqa.com.pl/ (Bubel-Łukowiska, potwierdzone adresem podstrony Kontakt i telefonem 513 530 964 z katalogu noclegów). Pierwszy link, agroturystyka-samiswoi.pl, to inne miejsce koło Iławy.
- **Placeholder zamiast logotypu (prośba Piotra):** strona agroturystyki nie ma logotypu, tylko nazwę zwykłym tekstem. W polu Partner 2 logo `CI0npfeuQ` jest nazwa „Sami Swoi” złożona krojem strony (Instrument Serif 36 px, SVG 66 px wysokości, #1a1a1a, alt „Agroturystyka Sami Swoi”); to nie jest ich znak. Plik: `partners-klos/sami-swoi-name.svg`. Podmiana: wgrać logotyp w to samo pole CMS i zmienić alt.
- **Dwóch partnerów:** komponent już to obsługuje, dwie równe ramki obok siebie (na telefonie jedna pod drugą). Logo 1 ma stałą wysokość 57 px, logo 2 66, logo 3 82; zakładka pokazuje się tylko, gdy jest logo 1.
- Preview: komputer, tablet, telefon.

## 2026-12-30 - Kłos (Ear of Grain): cztery zdjęcia w slajderze - ✅ (Piotr: „Tak”), NIEOPUBLIKOWANE
- CMS `pkiJgE0Ya`, Project page gallery `LQu8DwI5z` (była pusta): osoba na ławce, łąka i drzewa, osoba z uniesionymi rękami (trzy nowe od Piotra), widok z daleka. To ostatnie Piotr przysłał też sam; to samo ujęcie było już w polu Gallery (`klos-meadow.jpg`), więc użyty jest plik z CMS. Reszta pól bez zmian.
- Zdjęcie z ławką ma prawie białe niebo, więc jego góra zlewa się z białym tłem strony.
- Preview 1514, 850 i 390 px. Po zmianie szerokości podglądu z tabletu na telefon w trakcie ruchu slajdera zdjęcia stały przesunięte w prawo; po przeładowaniu podglądu na 390 stoją równo.

## 2026-12-30 - Kłos: opis po angielsku i poprawki danych - ✅ w CMS (Piotr: „Tak”), NIEOPUBLIKOWANE
- **Wpisane w `pkiJgE0Ya`:** Description i Short text (niżej), Location „Stary Bubel, Poland” (było „Zawoja, Poland”), Artists „Ewa Dąbrowska, Jan Sajdak” (było „Ewa Dąbrowska”), Collaborators „Jan Sajdak” (było puste), Dimensions „over 7.5 m tall” (było puste). Zrzuty na canvasie w 3 szerokościach bez zastrzeżeń; Preview niesprawdzone. Rok i Context dalej puste.
- **Źródło:** pełny polski tekst od Piotra: `content/sources/klos-opis-2026-12-30.md`.
- **Description (413 znaków, 2 akapity):**
  - Ear of Grain is like a plant flame, bursting out where the earth meets the sun’s rays and feeding us all. This simple wicker spindle, over 7.5 metres tall, was made with Jan Sajdak for the Land Art Festival in Stary Bubel.
  - It is meant to be seen from afar, as one small part of the landscape: a meadow of rust-red sorrel, hop-covered bushes and tall willows. A bench marks the best place to take in the whole view.
- **Short text (93 znaki):** A simple, slender form that acts as a totem: a single focal point for a monumental landscape.
- **Różnice z CMS przed zmianą:** Location „Zawoja, Poland” (tekst: Stary Bubel nad Bugiem; Location place „Bug Meadow” pasuje); Artists tylko Ewa Dąbrowska, Collaborators puste (tekst: razem z Janem Sajdakiem); Dimensions puste (tekst: ponad 7,5 m); Context puste (tekst: festiwal land art). Materiał „Willow” zgodny z wikliną. Roku nie ma ani w CMS, ani w tekście; szybkie szukanie w sieci też go nie dało.

## 2026-12-30 - Strona pracy: usunięte trzy stare, ukryte slajdery - ✅ (prośba Piotra), NIEOPUBLIKOWANE

- **Usunięte z `U0KYpEZeK`:** `O0sT1rw3z` (stałe ramki 3:2), `dWVOC4Yms` (bez ruchu w ramkach), `u95fXe12X` (dziwny początek). Razem 52 ze 146 warstw. Powrót tylko przez historię wersji Framera; opisy „Zapas / Powrót” w starszych wpisach są nieaktualne.
- **Zostają (używane):** slajder `fKsVgOpXJ` (4+ zdjęć), rząd `kobXYFhuE` (1-3 zdjęcia), warstwy zależne od pól CMS i wszystkie „trigger”.
- Porównanie przed / po: pozostałe warstwy na 3 szerokościach bez zmian. Preview na komputerze: Solar Creature, The All-Nourisher (5 zdjęć), Owl Spirit (3 zdjęcia).

## 2026-12-30 - Paddingi są wielokrotnością 4 (ED Official) - ✅ (zasada Piotra), NIEOPUBLIKOWANE
- **Piotr:** paddingi „na tej stronie i innych” bez przypadkowych wartości typu 13, 17, 21; „wszędzie, gdzie się da i nie rozwali to czegoś” wielokrotność 4. Zasada w `design-system.md`.
- **Zmienione (przed → po; żeby cofnąć, wpisać wartość „przed”):**

| Gdzie | Warstwa | Przed → po |
|---|---|---|
| Strona pracy, Desktop i Tablet | Statement section `pX0dicp1E`, dół | 13 → 12 (Phone już 12) |
| Home, Phone | heading-01 `VmutxADdi`, lewy | 13 → 12 |
| Home, Phone | wiersze Practice `T72Oxn46J`, `cJC7aZvDb`, `JgaBe5rtS`, `t1gG2KnR5`, góra i dół | 26 → 28 |
| Work, oba Mobile | Intro `xgvf_nXYu`, dół | 198 → 200 |
| Work, oba Mobile | work list `Ka5q2LxFK`, góra | 57 → 56 |
| Work, Mobile small | tło tytułu Locations `Zpxg5FjrB`, dół | 6 → 8 |
| About, wszystkie | Intro wrapper `DDmSiT2Up`, dół | 81 → 80 |
| About, Phone | Artist `TmhBGgVWt`, góra | 57 → 56 |
| About, Phone | Biography `qyoTWdcz_`, dół | 46 → 48 |
| About, Phone | Recognition `uIxZap3sx`, góra / dół | 135 / 195 → 136 / 196 |
| Stopka, Phone S | mobile-meta `u_V3Ao59G`, góra | 14 → 16 |
| Stopka | dymek „copied” `WNLtL7R_V`, góra-dół / boki | 6 / 10 → 8 / 12 |
| Zakładka (akordeon) `JXG_7P92N` | `quXbfsyEn`, `xNumFbOLY` | 3 / 39 → 4 / 40 |
| Zakładka (akordeon) | `NhA9lM1Gm`, `p3bJ7u9hN` | 8 / 39 → 8 / 40 |
| Zakładka (akordeon) | zmienna `ebDJY3oOE`, domyślna (i nieużywane wartości na 3 instancjach) | 23 → 24 |
| Zakładki pracy `wI8ReI3Da`, Partners | logo `LdSinz7Nu` (D / T / P) | 46 / 19 / 20 → 48 / 20 / 20 |
| Zakładki pracy, Partners | rola `Ho_IEyzHW` (D / T / P) | 20 / 13 / 13 → 20 / 12 / 12 |
| Zakładki pracy, Specifications | kolumny `ebDJY3oOE` (D / T / P) | 25 / 16 / 17 → 24 / 16 / 16 |
| Press - pozycja `QWksBOS9e` | pole źródła `o3B7kdVY3` | 19 / 14 / 14 → 20 / 12 / 12 |
| Location `WpO_XwqYO`, Phone | tekst i link `DkEtvw9hC`, dół | 6 → 8 |

- **Zostawione celowo (nie zaokrąglać):**
  - Home: heading-02 `iRHoJAOY3` i podtytuł na tablecie `WBZmTzWqw` (równanie nagłówka), rysunki Practice `DYf_JZBK6`, `jaPxe80yL`, `qFg0hhhyh`, `sDQSi1P2m` (wyśrodkowanie między kreskami).
  - Work: `f221NCSB3` 114 i `xvrSBsd1Q` 178 (wyliczone z wysokości nagłówka); zakładka Grid / List `FqrLWyQt0` 6 (miejsce na rysowane podkreślenie).
  - About: `wLhthsokt` 74 / 61 (wyliczenie efektu przy scrollu).
  - Strzałki przy wierszach `h9NJvw6ak`, `QoT_M69ju`, `yZ59Dx5Si` 6, przycisk maila na tablecie 3,48, hamburger 1, kreska 8,4 (równanie rysunku do tekstu).
  - Akordeon, wiersz `LsKFh5nZt` 40 / 38 (38 + 2 px zamkniętej treści = 40); ramka mapy na telefonie `lAdKNH005` 10 (kadr i pinezka).
  - Dymki na mapie `R9mXNEqJ8` i przycisk „See the work” `LYr1HoRY6` 10 / 12 / 10 / 16: Piotr ustawił je równo 21.12, a dymki są wyśrodkowane do pinezki. Możliwe tylko razem z przesunięciem dymków.
  - Ukryte warstwy zapasowe, nieużywane zmienne i strony Design.
- **Odstępy (gap) i pozycje bez zmian**, tylko policzone: 70 ustawień gap (najczęściej 10 px × 29 i 6 px × 19) i 89 warstw z pozycją spoza wielokrotności 4.
- **Sprawdzone:** Preview na 390 px: Home, Work, About i Solar Creature; Solar Creature też na 974 px (cztery zakładki). Desktop 1200 tylko na canvasie (About). Work w Preview nie miał zrzutu „przed” (porównany z canvasem).

## 2026-12-30 - The All-Nourisher: pięć zdjęć w slajderze, nowe zdjęcie w Details - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** do slajdera dodać oba duże zdjęcia ze strony (zostają też na pełnej szerokości) i dwa nowe; nowe pionowe ma też zastąpić zdjęcie w Details section.
- **CMS `HyQHTegat`:** Project page gallery `LQu8DwI5z`, kolejno: prosięta przy maciorze, Photo 1, siedząca postać z prosiakiem (853 × 1280), cała leżąca maciora (1280 × 853), Photo 2. Portrait `P_XvYd11f` = siedząca postać; w szablonie i na Work to pole zasila tylko Details section.
- **Poprzednie zdjęcie z Details:** głowa maciory, 740 × 1080, `6zPCU0EtOgW6BaQIHM8A1s481w4.jpg`, zachowane jako ostatnie w polu Gallery `FWmJ_rvoi`.
- **Szablon:** limit zdjęć w slajderze `fKsVgOpXJ` z 4 na 5 w dwóch miejscach: `zBnjrWXWe` i miara `g3ANCh4hU` (zawsze zmieniać oba). Długość przesuwu i pasek dopasowują się same.
- **Inne prace bez zmian na stronie:** tylko Animal i New Species miały więcej niż 4 zdjęcia, więc ich niewidoczne (Animal 1, New Species 2) przeniesione z `LQu8DwI5z` do Gallery `FWmJ_rvoi`. Powrót: przenieść z powrotem na koniec galerii strony (pokaże się wtedy piąte).
- **Preview:** The All-Nourisher na 1249, 850 i 390 px; Animal 1249 px. Ostatnie zdjęcie kończy się ok. 50 px (komputer) i 70 px (tablet) przed prawym marginesem; przy 4 zdjęciach było 10-45 px. New Species nieoglądane, sprawdzone tylko dane.

## 2026-12-30 - Wszechkarmicielka: ładniejsze zdanie w opisie (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Piotr:** zamiast „It was shown at the…” coś ładniejszego, np. „Presented at…”.
- CMS Works `HyQHTegat`, pole Description. Przed: „It was shown at the Centre of Polish Sculpture in Orońsko in 2024.” Po: „In 2024, it was presented at the Centre of Polish Sculpture in Orońsko.”
- W opisach innych prac tego zwrotu nie ma. Obejrzane na canvasie na 3 szerokościach.

## 2026-12-30 - Strona pracy: rysunek linearny 8 px wyżej nad zdjęciem - ✅ (prośba Piotra), NIEOPUBLIKOWANE

- Statement section `pX0dicp1E`: dolny padding 5/5/4 → 13/13/12 px (komputer / tablet / telefon).
- Padding zostaje na sekcji, nie na wrapperze: sekcja trzyma marginesy, wrapper tylko szerokość i treść (kurs), a odstęp do zdjęcia już tam był.
- Sprawdzone: Solar Creature w Preview na 3 szerokościach, Herd w Preview na komputerze; na canvasie Pełzacze (tablet), Herd (telefon), Kłos (komputer).

## 2026-12-30 - Decyzje Piotra z mapy, punkt po punkcie
- **Practice na Home:** rysunek w wierszu Land Art i ruch śpiewaczek (same usta, bez kręgów) zostają. Piotr: „Zostają, jest ok.”
- **Home, tablet:** zdjęcie na górze zasłania „&” w „Land-Art & Sculpture” i tak zostaje. Piotr: „Jest dobrze, jak jest.” Nie poprawiać.
- **Work, intro:** ruch postaci (Słoneczny Stwór za kursorem po zmniejszeniu obrotu w prawo, większa świnka) przyjęty. Piotr: „Jest ok.” Rysunek Pełzaczy wybrany wcześniej tego dnia.
- **Strony prac:** przejrzane, uwagi wprowadzone (osobne wpisy z 30.12), Piotr przeszedł do kolejnego punktu („Przejdźmy”). Prawdziwy iPhone to osobny punkt.
- **20 angielskich opisów:** przegląd odłożony. Piotr: „Ok, to te opisy to później.” Punkt zostaje otwarty.

## 2026-12-30 - Usunięte strony: robocza 4 i `/work-archive` - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** „stronę sun-creature-robocza-4 chyba już można usunąć”, „Tak samo. work-archive”. Usunięte z ED Official: `l1K1vu7_z` (`/sun-creature-robocza-4`) i `oVFwZQrX5` (`/work-archive/:slug`, stary szablon prac, razem z leżącą obok kopią strony pracy `cLRAZWo8c`).
- **Sprawdzone przed usunięciem:** teksty, zdjęcia, rysunki, Partners, Specifications, Press i Location z roboczej 4 są we wpisie Słoneczny Stwór w CMS. Żadna z dwóch stron nie miała tekstu, zdjęcia ani komponentu, którego nie ma gdzie indziej. Nie linkowała do nich żadna widoczna strona. Przepadł tylko sam stary układ szablonu.
- **CMS przed i po bez różnic:** 28 prac, 99 pól, 50 linków do `/work/:slug`. Jedyna strona pracy to teraz „Work detail” `U0KYpEZeK`.
- Kopia strony pracy leżąca na płótnie obok About (`BBmnQHjWT`, „Phone”) zostaje; miała link do roboczej 4, teraz pusty. Nie jest częścią strony.
- **Na żywo** `/sun-creature-robocza-4` zniknie dopiero po publikacji. **Powrót:** historia wersji Framera sprzed 30.12, 12:30.

## 2026-12-30 - Home, hero: strzałka w dół w kółku porusza się jak w ED robocze, ale o połowę niżej - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** animacja „tak, jak jest to zrobione” w ED robocze, „ale żeby ta strzałka nie schodziła aż tak nisko”.
- Ikona `Z_u9WrR25` w kółku `n938il7Qq` (ED Official) ma Loop: y **3 px** (w robocze `fYi_YuEj7`: 6 px), reszta jak we wzorze: mirror, 0,4 s, ease [0.42,0,0.58,1], przerwa 0,6 s, pauza poza ekranem. Kółko stoi. Bez kodu, tablet i telefon dziedziczą z Desktop. ED robocze bez zmian.
- 3 px to wybór Claude (połowa ruchu); do dolnej krawędzi kółka zostaje ok. 7 px zamiast 4 px. Zmiana: warstwa hero-scroll-arrow-icon → Effects → Loop → Offset Y.
- Sprawdzone w Preview na 1200, 974 i 390.

## 2026-12-30 - Ikony social w hero Home robią się białe po najechaniu - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr:** „Te ikony na hover niech się robią białe.”
- Facebook `oqScNSEwq` i Instagram `S3IIJtek2`: natywny Hover, wypełnienie z Text Grey na Paper (biały), tween 0,3 s. Bez kodu, linki bez zmian.
- Instagram jest teraz ramką z maską, tak jak Facebook (kolor = Fill), bo koloru gotowej ikony nie da się płynnie zmienić hoverem. Ten sam kształt, kreska 1,5 i rozmiar 22 px; plik `content/ikony/instagram-hero.svg`. Dawna ikona `aiq7rcXLI` usunięta.
- Ikony w stopce na telefonie bez zmian: stoją na jasnoszarym tle, biel byłaby słabo widoczna.
- Sprawdzone w Preview (974 px): obie ikony bieleją, link do Instagrama działa.

## 2026-12-30 - Linki do Instagrama i Facebooka Ewy - ✅ podpięte w ED Official, NIEOPUBLIKOWANE
- **Adresy od Piotra:** Instagram https://www.instagram.com/ewa_barylajt/ · Facebook https://www.facebook.com/ewa.dabrowska.3344. Otwierają się w nowej karcie.
- **Hero na Home:** Facebook `oqScNSEwq`, Instagram w nowej ramce z linkiem `S3IIJtek2` (ikona `aiq7rcXLI` w środku). Wygląd bez zmian.
- **Stopka (szablon Navi-Footer, wszystkie strony):** napisy `fn5hDUUXT` / `ryraGTSmK` (desktop, tablet) i ikony `Ql98d2pri` / `vLnP2vZwM` (telefon). Napisy mają istniejący styl linku „Breadcrumb Link”: po najechaniu podkreślenie. Ikony na razie bez hovera.
- W menu nie ma ikon social. Przeszukany cały projekt: nie ma innych linków do Instagrama / Facebooka ani zastępczych; kopie na stronie „Buttony” (przegląd, nie strona www) bez linków.
- Zostaje pytanie: napisy czy ikony w stopce (backlog 3ab).

## 2026-12-30 - Obrazek do udostępniania (Social Image): złota twarz Słonecznego Stwora - ✅ wybór Piotra, wgrana, NIEOPUBLIKOWANE
- 1: ciemne tło i wycięty Słoneczny Stwór z hero Home; 2: złota twarz z bliska (rekomendacja Claude, najczytelniejsza w małym rozmiarze); 3: Stado w lesie; 4: grafiki liniowe na białym tle (kreska pogrubiona do 3,2 px, żeby była widoczna w miniaturze).
- 1200 x 630, Instrument Serif, tekst „Ewa Dąbrowska” i „Land-Art & Sculpture” (2 bez podpisu). Rzeźbę bogini pominięto: akt może być problemem w podglądach na Facebooku i LinkedInie (ocena Claude, niesprawdzona).
- PNG i plansza: folder projektu `ewa-dabrowska/social-image-2026-12-30/`. Skrypty: `tools/social-image/` (zdjęcia z Framera: `sun2` = `31w7UqUoXKOGNIm9733Q7S2UPqc.jpg`, `herd` = `CJNQrtswyzWnXRznGpfOxz7fo.jpg`, `hero` = `AWVde0NbOwwzXUbyfJy2L1BAmA.png`).
- **Ostatecznie (Piotr 30.12, 11:40):** „2. ale dodaj Land Art and Sculpture”: złota twarz z podpisem „Land-Art & Sculpture” (62 px) pod nazwiskiem, plik `2-zlota-twarz-v2.jpg`. Zastąpiła Stado, wgrane kilka minut wcześniej.
- **Wcześniej (Piotr 30.12, 11:34), zastąpione:** „3. ale dodaj Land Art and Sculpture”. Podpis „Land-Art & Sculpture” (pisownia jak w hero na Home) był mały po prawej, teraz jest duży pod nazwiskiem (68 px). Plik `3-stado-v2.jpg`.
- **Makieta do kadrowania przez Piotra (30.12):** Figma „E.D. Web”, strona „pełzacze grafiki + obrazek social media” (`1211:32`), ramka `1215:2` (1200 x 630, przycina). Warstwy: całe zdjęcie `1215:3`, przyciemnienie `1215:4` (zablokowane), teksty `1215:5` i `1215:6`. Gdy Piotr powie, że kadr gotowy: wyeksportować ramkę w 1200 x 630 i podmienić obrazek w ED Official.
- Wgrane w ustawieniach całej strony ED Official (`metadata.socialImage` na root); żadna podstrona nie ma własnego obrazka, więc wszystkie biorą ten. Na żywo dopiero po publikacji.

## 2026-12-30 - Slajder na stronie pracy: zdjęcia stoją na miejscu, w bok ruszają dopiero po dojechaniu - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Piotr (Solar Creature):** „Czemu […] slider rozpoczyna się tak dziwnie, a nie po prostu zaczyna się przesuwać w momencie, jak się do niego dojedzie.”
- **Przyczyna:** ruch był liczony od KOŃCA sekcji, ze stałym zasięgiem 2400 px scrolla. Przyklejenie trwa krócej (ok. 900-1750 px, zależnie od zdjęć), więc rząd jechał z prawej już przy wjeżdżaniu na ekran.
- **Zmiana w `fKsVgOpXJ` (bez kodu):** ruch liczony od POCZĄTKU przyklejenia. Rząd `yx2oP40vJ` wyrównany do lewej (Distribute Start), x 0 → −4500 na triggerze `bS76MTkLI` (3600 px, zaczyna się po jednym ekranie sekcji; tempo 1,25 bez zmian). Nowa warstwa `S8I24vOnz` „zatrzymanie na końcu” wokół rzędu: x 0 → 3000 na `kGPzSZPU7` (2400 px pod końcem sekcji), znosi ruch po odklejeniu.
- Ruch zdjęć w ramkach (±34 / ±21 px) ma teraz trigger `KvSSCYqji`, jak pasek: trwa dokładnie tyle, co przyklejenie. Miara na komputerze: zdjęcia 112,6 px, okno 254 px (dokładnie przy szerokości 1350).
- **Ograniczenie:** początek jest równy z lewym marginesem zawsze, a na końcu ostatnie zdjęcie może minąć prawy margines o ok. 10-45 px (Framer nie przyjmuje vw na ramkach). Przy szerokościach ponad 1512 różnica rośnie, niesprawdzone.
- **Zapas:** poprzednia wersja `u95fXe12X` „ZAPAS slider, dziwny początek (ukryty)”, ukryta na wszystkich breakpointach.
- Preview: 1200 px Solar Creature, Small-Scale, Little Flames, Animal, New Species; 1440 px Singers i Trace (Trace na 1440 tylko koniec); 850 i 390 px Solar Creature i Trace (najszerszy i jeden z najwęższych rzędów). Telefon bez zmian (zdjęcia jedno pod drugim).

## 2026-12-30 - Hero na Home: ta sama ikona Facebooka co w stopce - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- W `socials` `BPIYdvKE_` ikona z zestawu (`B3rx02Stn`, samo „f” bez ramki) zastąpiona ramką `oqScNSEwq` z maską jak w stopce (`content/ikony/facebook-stopka.svg`). Rozmiar 22 × 22 px, kolor (biel 50%), odstęp i animacja wejścia bez zmian. Kolor zmienia się w polu Fill.
- Stara warstwa usunięta z Home; jej kopia została na stronie „Buttony” (`gvbXfMmiP`).
- Sprawdzone w Preview na 974 i 390 px oraz na zrzutach 1200 / 810 / 390. Bez linku, jak dotąd.

## 2026-12-30 - Home, Practice: rysunki dokładnie na środku między kreskami (Piotr)

- „Te grafiki na wszystkich breakpointach ustaw tak, żeby były umieszczone na środku pomiędzy kreską na ich górze i na ich dole.” Zastępuje cofnięte wyśrodkowanie z 28.12.
- Liczy się widoczny rysunek w spoczynku, nie ramka SVG. Ramki `DYf_JZBK6`, `jaPxe80yL`, `qFg0hhhyh`, `sDQSi1P2m`: Align Center zamiast End, a padding wyrównuje pusty margines w SVG:
  świnka dół 6 (telefon 4), głowa góra 1, ślimak dół 1, śpiewacy dół 8 (telefon 5). Po zmianie wielkości lub kształtu rysunku przeliczyć padding.
- Odstępy góra / dół po zmianie (px, desktop · tablet · telefon): świnka 27/26 · 25/25 · 17/16; głowa 27/27 · 26/25 · 17/18; ślimak 28/28 · 27/27 · 18/19; śpiewacy 20/20 · 19/19 · 15/15. Przed: np. świnka 42/10.
- Wielkość, położenie w poziomie, wysokość wierszy i tekst bez zmian. Sprawdzone w Preview na 1200, 974 i 390: odstępy równe, ruch nie dotyka kresek (świnka uniesiona: do górnej kreski ok. 14 px na telefonie, ponad 20 px na tablecie i komputerze). Nieopublikowane.

## 2026-12-30 - Ikona Facebooka w stopce: „f” dalej od prawej krawędzi ramki - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- Litera „f” przesunięta w lewo o 1 px przy 20 px (1,2 w siatce 24). Kształt i wielkość litery, ramka i kolor bez zmian. Plik: `content/ikony/facebook-stopka.svg`.
- Podmieniona maska w `vLnP2vZwM` (szablon Navi-Footer, repliki dziedziczą). Ikona jest w stopce na telefonie, a od tego samego dnia też w hero na Home (wpis wyżej).
- Sprawdzone w Preview na 390 px. Powrót: maska `TxrxzflbGLrBFQqmOQ5CV1t0k.svg`.

## 2026-12-30 - Pasek nawigacji: Work, About i logo otwierają stronę od razu od góry, bez przewijania - ✅ (prośba Piotra), NIEOPUBLIKOWANE
- **Prośba:** po Contact (przewinięcie do stopki) klik w inny link paska ma po prostu pokazać stronę, bez przesuwania w górę. Zastępuje „płynny powrót na górę” w pasku z 25.12 i „logo płynnie wraca na górę” z 29.12.
- **Przyczyna:** linki prowadziły do kotwic na górze stron (`/work#work-intro`, `/about#about-intro`, `/#page-top`) z włączonym Smooth Scroll, więc nowa strona otwierała się przewinięta w dół i jechała w górę ok. 1,3 s. Na tej samej stronie przewija dodatkowo Lenis: łapie każdy link zaczynający się od `#`, także przy wyłączonym Smooth Scroll.
- **Zmiana (natywnie):** Work → `/work`, About → `/about`, logo → `/` (navi-top `kXt1_NbzS`, wszystkie warianty), Smooth Scroll wyłączony. W `Nav link` `NPrBuaq0c` nowa zmienna „Smooth scroll” `gYJaIDorH` (domyślnie nie; tak tylko w Contact `kZ7U22Yud`).
- **Zasada:** link paska do strony ma być bez kotwicy, inaczej wróci przewijanie. Contact i Back to Top bez zmian (płynne).
- **Dotyczy każdego kliknięcia w pasku**, nie tylko po Contact: Framer bez kodu nie rozróżnia, skąd ktoś kliknął. Na bieżącej stronie: natychmiastowy skok na górę, bez ponownego ładowania i animacji wejścia.
- **Sprawdzone:** pomiar pozycji scrolla na obecnej żywej stronie z podmienionymi w locie linkami (1200 i 390): Work, About i logo, z innej i z tej samej strony, bez animacji. Podgląd Framera (974): About z przewiniętej About oraz Work i logo z innej strony od razu od góry. Telefonu i desktopu w podglądzie nie oglądano (te same ustawienia). Contact działa w podglądzie tylko czasami, także na starych ustawieniach. **Po publikacji:** kliknąć raz Contact, potem Work.
- **Powrót:** poprzednie adresy z kotwicami i „Smooth scroll” = tak.
- Kotwica `page-top` `b7Jg4KaC8` na Home nie jest już używana przez logo (zostaje).

## 2026-12-30 - Work, intro: większa świnka zwraca głowę i macha ogonkiem - ✅ we Framerze, NIEOPUBLIKOWANE, czeka na ocenę Piotra
- **Prośba Piotra:** osobna animacja większej świnki na Work, taka jak na Home, tylko bez podnoszenia nóg.
- **Zrobione:** ten sam ruch i rytm co na Home (cykl 6 s: obrót głowy do widza, trzy machnięcia ogonkiem, powrót). Pominięte unoszenie tułowia, bo to ono wydłużało nogi na Home. Tułów i nogi stoją. Pierwszy obrót ok. 2,9 s po wejściu, po pojawieniu się grafik intro. Świnka na Home i mała świnka bez zmian.
- **Gdzie:** `PdV0Rkkmu` (SVGNode, animacja SMIL w środku, bez komponentu kodowego) w Stadzie `tXRDEnB9y`: left 1, top 12, 165 × 114. Rozmiar, miejsce i grubość linii jak wcześniej. Komputer i tablet; na obu mobile ukryta, bo tam intro nie pokazuje świnek.
- **Powrót:** ukryć `PdV0Rkkmu`, pokazać `I3BnvmrSE` (stary rysunek, ukryty) na Desktop i Tablet.
- **Strona „grafiki”:** nieruchoma `OrC3a9AqG`, nowa `Tw08poh5C`, pod kopią dzika z Home.
- **Kolor:** wpisany w SVG `#1B1B1B`, nie idzie za tokenem „Grafiki liniowe”; przy zmianie tokenu zmienić też tu.
- **Generator:** `node tools/ruch-home/swinka-work.mjs <plik.svg>`.
- **Sprawdzone w Preview:** 1200, 974 i 390. **Niesprawdzone:** Safari.

## 2026-12-30 - Pełzacze: rysunek w hoverze listy na Work według zdjęcia, od 12:21 nowa wersja wszędzie - ✅ we Framerze, NIEOPUBLIKOWANE
- **Prośba Piotra:** grafika liniowa Pełzaczy ma trochę bardziej przypominać kształt ze zdjęcia (okładka pracy).
- **Zmiana:** sylwetki obrysowane ze zdjęcia: haczyk w lewo, gruby grzbiet, długi cienki ogon po ziemi w prawo, patyki biegną łukiem od czubka do ogona. Zostają trzy postacie, góry w tle, ramka 376 × 356, szerokość rysunku, kolor, grubości i krycia kresek. Rysunek jest niższy (ok. 125 zamiast 151 j.), bo rzeźby są niskie.
- **Gdzie:** tylko CMS Works, pole „Graphic centred (list hover)” `bN1VRZ1JI`, praca `jTrgPBpAh`: `PX6btHUKHhW5wa0a97gONsHyp7o.svg`. Powrót: `cHpnRqC8GkTzxSKpNIWb4WuYGr0.svg`.
- **(cd., Piotr 02:15) „Nowe lepsze, tylko trochę mniej kresek w środku”:** duży Pełzacz 8 → 5 kresek, małe 4 → 3, kontury bez zmian. Aktualny plik w CMS i na „grafiki” (`dWTYnib4y`): `S77hDCTVYk7ZUcuI6jkzkb242U.svg` (gęstsza wersja: `PX6btHUKHhW5wa0a97gONsHyp7o.svg`). Sprawdzone w Preview na 1200 px.
- **(cd., Piotr 11:34) Czubki mniej spiczaste i trochę krótsze, kilka wariantów:** 4 warianty czekają na wybór, we Framerze nic niepodmienione. 1 lekko krótsze, 2 krótsze i zaokrąglone (polecany), 3 najkrótsze i tępe, 4 krótsze i opadające. Pliki: project-files `ewa-dabrowska/pelzacze/czubki-2026-12-30/`, generator `tools/pelzacze-czubki-warianty.py` (tworzy `v0`-`v4.svg`; przed wgraniem zmniejszyć liczbę punktów, teraz ok. 70 KB). Ogony po prawej bez zmian.
- **(cd., Piotr 11:39) Wszystkie wersje w Figmie:** plik „E.D. Web”, strona „pełzacze grafiki” (`1211:32`), rząd `1214:297`: 13 rysunków od najstarszego do wariantów 1-4, z podpisami, edytowalne kreski (stroke). Rysunki powiększone do wspólnej szerokości 320, więc kreski ikony i niskiej wersji są grubsze niż na stronie. Pominięte kopie różniące się tylko rozmiarem (Statement tablet i telefon, kafelki z przyciętą ramką) i ryciny map. Lekkie SVG (1-8 KB, warianty też do wgrania do Framera po dopasowaniu ramki 376 × 356): `content/grafiki/pelzacze-wszystkie-wersje/`.
- **(cd., Piotr 11:55) Uproszczone, spiczaste Pełzacze na kopii grafiki ze strony pracy:** w Figmie „E.D. Web”, strona `1211:32`, na prawo od jego grafiki `1211:52` (nietknięta) 6 kopii `1217:79`, `1217:96`, `1217:113`, `1217:130`, `1217:147`, `1217:164`: sam kontur, jedna kreska, dwie kreski, większe, jeden duży, ostre łuki. Góra i zbocze bez zmian, kopczyki zamienione na Pełzacze, edytowalne kreski. Czeka na wybór, we Framerze nic niezmienione. Pliki: `content/grafiki/pelzacze-uproszczone/`, generator `tools/pelzacze-uproszczone.py`.
- **(cd., Piotr 12:13) Obrysy Pełzaczy według jego wzoru:** Piotr obrysował trzy Pełzacze na zdjęciu (Figma `1211:442`) i prosi o przeniesienie tych obrysów na `1211:443` (jego układ: duży w środku). Obok, na prawo, dwie kopie: `1219:2` (ten sam układ i dwie kreski, kształty z jego obrysów) i `1219:36` (rozmiary i odstępy jak na zdjęciu, bez kresek w środku). Każdy Pełzacz to jedna ciągła linia; grubość i kolor jak w górze. Wzór i `1211:443` nietknięte, we Framerze nic. Czeka na wybór. Pliki: `content/grafiki/pelzacze-obrys-piotra/`, generator `tools/pelzacze-obrys-piotra.py`.
- **(cd., Piotr 12:17) „Fajne, tylko środkowy ma być największy”:** nowa kopia w Figmie `1220:2` (z `1219:36`, bez kresek w środku): środkowy ok. dwa razy wyższy od bocznych, grubość linii bez zmian. Poprzednie wersje zostają, we Framerze nic. Plik `content/grafiki/pelzacze-obrys-piotra/c-srodkowy-najwiekszy.svg`. Czeka na akceptację.
- **(cd., Piotr 12:19) Kreski w środku:** do wersji `1220:2` dwie szare kreski w środkowym (według jego zrzutu) i po jednej w bocznych. Nowa kopia w Figmie `1221:2`, `1220:2` zostaje. We Framerze nic; pytanie o wstawienie na stronę pracy bez odpowiedzi. Plik `content/grafiki/pelzacze-obrys-piotra/d-srodkowy-najwiekszy-z-kreskami.svg`.
- **(cd., Piotr 12:21) „Wstaw tę wersję we Framerze wszędzie, w tym na kafelkach w Locations” - ✅ ZROBIONE, NIEOPUBLIKOWANE.** Wersja z Figmy `1221:2`. Podmienione w ED Official (w nawiasie poprzedni plik, do powrotu):
  - CMS Works, praca `jTrgPBpAh`: hover listy `bN1VRZ1JI` (`S77hDCTVYk7ZUcuI6jkzkb242U.svg`), Statement graphic `mrBOKZsDQ` (`mJWaVDqVvty69u4RfdAHQZgNiM.svg`), tablet `XmcRSkPCC` (`ChDGbWUiNHc7OXSUtAb5aDbJrk.svg`), phone `bEnwfbQAj` (`aWXtYxvW8HQM6cljBEuVviFm8Ok.svg`), Graphic `GrAph1cLn` dla `/work-archive` (`OWBmqurQwGsSDJuXpBHvyI83rpw.svg`).
  - Kafelek Locations, `tile graphic` `ToV51AwcH`, maska warstwy `alZ8MvF7n`: warianty Pełzacze `RL4Y7lpMY` i Tablet `VTGWjZds0` (`pDROsbIKYM9G4Kuif8KT59KuUw.svg`), Phone `mE9oewmsA` (`HtgIFvac3ZNCdqOTIjpgIoWUkM.svg`). Ramka i miejsce bez zmian.
  - Strona „grafiki”: oryginał 320 × 195 w `Qy0dYlfPe` (left 1700, top 112); starsze wersje zostają.
  - Grubości kresek jak u sąsiednich grafik w każdym miejscu. Pliki w `content/grafiki/` (stare z dopiskiem `-stary-2026-12-30`), generator `tools/pelzacze-do-framera.py`.
  - Preview: hover na 1200 px; kafelek Locations i strona Crawlers na 1200, 810 i 390 px. Nieoglądane w Preview: `/work-archive`. Bez zmian: rycina mapy, stara ikona w komponencie „Grafika · Pełzacze” (używana tylko na „grafiki”).
- **Strona „grafiki”:** poprzednia wersja `xX_Gun1Fw`, nowa `dWTYnib4y`; Rekonstrukcja drzewa i Homo empathicus przesunięte w prawo (left 1440 i 1600).
- **(Nieaktualne od 12:21, patrz wyżej) Bez zmian, inny rysunek (niskie kopczyki z górą):** strona pracy (Statement graphic, 3 pliki), kafelek w Locations (`tile graphic`), stary szablon `/work-archive` (Graphic). Rycina mapy też bez zmian. Do decyzji Piotra, czy tam też nowe sylwetki.
- **Sprawdzone w Preview:** Work, List, 1200 px. Przy tej szerokości prawy brzeg rysunku zachodzi na kolumnę z miejscami; szerokość jest taka jak poprzednio, więc to nie skutek zmiany. Tablet nieoglądany.
- **Pliki:** `content/grafiki/hover-lista/pelzacze.svg` (stary: `pelzacze-stary-2026-12-22.svg`), generator `tools/pelzacze-hover.py`.

## 2026-12-30 - Intro About: Kłos bierze wdech, gdy się pochyla na wietrze - ✅ we Framerze, NIEOPUBLIKOWANE
- **Piotr:** kilka rodzajów animacji Kłosa do pokazania; jedna obowiązkowa: Kłos w najszerszym miejscu cyklicznie rozszerza się i zwęża, jakby coś w środku oddychało. Mruganie Ewy wdraża osobny wątek.
- **Podgląd:** https://claude.ai/artifact/CZyqRj13abGGZjme5cEqMi (kopia: project-files `ewa-dabrowska/klos-ruch/index.html`). Aktualny rysunek `klos-about-na-kresce-v2.svg`, skala 1:1, z drzewami i kreską; u góry całe intro z mrugającą Ewą.
- **Warianty:** Oddychanie (5,6 s, polecane przez Claude), Fala oddechu (6 s), Wiatr (10 s), Światło (5,6 s), Obrót (16 s). Grubość linii stała, podstawa stoi.
- **Druga runda (Piotr, 30.12, 02:14):** oddychanie z trochę mniejszym rozszerzeniem (`lekki`, 27 % zamiast 42 %, 5,6 s) i osobno to samo połączone z wiatrem (`lekkiwiatr`, wspólna pętla 11,2 s). Dodane na początku tej samej strony podglądu, czekają na wybór.
- **Trzecia runda (Piotr, 30.12, 02:27):** wdech, gdy Kłos się pochyla, wydech, gdy się prostuje (`razem`). Rozszerzenie dalej 27 %, wychylenie trochę większe (czubek 2,9 zamiast 2,1 jednostki rysunku, co drugie 2,4). Jeden oddech 6,4 s, pętla 12,8 s. Pierwszy na stronie podglądu, czeka na akceptację przed wstawieniem do Framera.
- **Wybór Piotra (30.12, 02:30):** „Wdech z wiatrem” (`razem`). Pozostałe warianty zostają tylko na stronie podglądu.
- **Poprawka (Piotr, 30.12, 02:34):** oddech delikatniejszy, rozszerzenie 27 % -> 19 %. Ruch startuje 1,5 s po zakończeniu wejścia grafik (wcześniej od razu). Wychylenie (2,9 / 2,4) i tempo (6,4 s na oddech) bez zmian.
- **Gdzie:** komponent bez kodu „Kłos (wdech z wiatrem)” `uoEHFJeND`: wariant Start `T2_a6ugDr` (nieruchomy) po Appear z opóźnieniem 3,2 s przełącza się na Ruch `GjzLoA_Br`; przejście natychmiastowe, obie pozycje identyczne, więc bez skoku. 3,2 = 1,1 opóźnienia + 0,6 wejścia „Images Absolute” `ILvxsWMIU` + 1,5. Po zmianie tamtego Appear policzyć od nowa.
- **Na About:** instancja `VZAaMlhoJ` w `qN7UJLmn6`, 158 × 376, right 119,5, bottom -19. „grafiki”: `vGuAmL1gz` w `leVfRECqZ` (sam rysunek z ruchem, bez opóźnienia). Plik: `node tools/klos-ruch/klos.mjs razem`.
- **Dlaczego komponent, a nie samo `begin` w SVG:** Framer trzyma rysunek SVG w pamięci strony jeszcze 5 s po wyjściu. Przy szybkim powrocie zegar SVG leciałby dalej i Kłos wchodziłby już w ruchu (zmierzone na żywej stronie na innych rysunkach).
- **Powrót:** ukryć nowe, pokazać nieruchome maski `sOzy0dxTQ` (About) i `gnQDWFOka` (grafiki); są ukryte jako zapas.
- **Kolor** wpisany w SVG (`#1B1B1B`), nie idzie za tokenem „Grafiki liniowe”.
- **Preview (Chrome):** pierwsza wersja sprawdzona na 1200, 900 i 390 (na telefonie Kłosa nie ma, jak dotąd). Poprawka z 02:34 tylko na zrzutach z canvasu, Preview DO SPRAWDZENIA (komputer Piotra był niedostępny). Niesprawdzone: Safari.
- **Sprawdzone:** klatki ruchu w Chromium. **Niesprawdzone:** Safari i Preview Framera.

## 2026-12-30 - Wirowanie (Whirling): film na stronie pracy i na kafelku Work (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Prośba Piotra:** film `WIROWANIE 1.mp4` jako pierwszy szeroki kadr na stronie pracy, na szerokość kolumny; na kafelku Work (Grid) zamiast zdjęcia ok. 20 s od 0:55. Oryginał (164 MB, 4:30, z dźwiękiem) nieruszony.
- **Strona pracy, natywnie z CMS:** nowe pola Works „Photo 1 video” `nZZrZM2uH`, „Photo 1 video first frame” `oXKCqWxSH`, „Photo 1 video description” `pMaWXsIbt`. Wypełnione wideo przykrywa zdjęcie 1; puste = zdjęcie jak dotąd. Wypełnione tylko w Wirowaniu. Warstwa `HOjc6az9B` (Video `lfcLSHeU3`) leży na zdjęciu w `g4IWnZW93`, więc nie działa z włączonym „show whole bottom” `bHN3myB4c`. Photo 1 musi być wypełnione (od niego zależy widoczność sekcji).
- **Photo 1 było w Wirowaniu puste** (sekcji nie było widać). Wstawiony kadr z filmu (zwierzę z odwróconą głową, 141,5 s), ten sam jest obrazem zastępczym. Zdjęcie w galerii na dole bez zmian.
- **Plik:** 1280 × 850, bez dźwięku, 12,6 MB, sekundy 0,95-260,8. Wycięte czarne pasy z boków i napisy końcowe (muzyka i realizacja animacji: Ewa Dąbrowska; ożywianie plasteliny: Jan Sajdak; miks i efekty dźwiękowe: Paweł Kreis; dofinansowanie MKiDN „Kultura w sieci”). Film zaczyna się i kończy czernią, więc pętla nie ma przeskoku.
- **Kadr:** komputer 16:9 (ucięta głównie podłoga; ok. 3:48 czubki uniesionych dłoni przy samej krawędzi), tablet cały kadr 3:2, telefon 5:4 (lekko ucięte boki). Gra samo, w pętli, bez dźwięku i przycisków (przyjęte domyślnie).
- **Kafelek Work:** pola `i9vBMSApT` i `OTMlk9dK7`, ten sam mechanizm co Herd. Fragment 0:55-1:15 (głowa z plasteliny), 20 s, 720 × 750, 1 MB, zbliżenie na głowę; koniec przenika w początek przez 0,6 s. Okładka, widok List i Home bez zmian (Home nie używa tego komponentu).
- **Powrót:** wyczyścić pole wideo w CMS (osobno strona pracy i kafelek).
- Sprawdzone w Preview (Chrome): strona pracy 1200 / 974 / 390, kafelek 1200 / 1000 / 390; przy 600 widać tylko górę kafelka. Całego filmu w podglądzie, Safari i prawdziwego telefonu nie sprawdzono.
- **Do decyzji Piotra:** czy film ma mieć dźwięk (np. przyciski odtwarzania) i czy dopisać twórców z napisów końcowych.

## 2026-12-29 - Home: kliknięcie logo płynnie wraca na górę - ✅ naprawione, nieopublikowane
- **Usterka:** logo prowadziło do `/#hero`, a Hero jest sticky, więc na przewiniętej Home nic się nie działo (na żywo też). Sekcja sticky nie nadaje się na cel przewijania.
- **Poprawka (natywnie):** na Home w `Main` pusta warstwa 1 × 1 px **anchor page-top** `b7Jg4KaC8` (absolute, góra, id `page-top`, jak istniejąca „anchor contact”); link logo w navi-top (`Nav-logo` `xeSFL77uw`, wszystkie warianty) `/#hero` → `/#page-top`, Smooth Scroll bez zmian. Wygląd bez zmian. Zastępuje ustalenie „logo → /#hero” z 25.12.
- **Sprawdzone w Preview (1200 i 390):** z przewiniętej Home płynnie na samą górę, z Work na początek Home. Tablet nieoglądany (te same ustawienia).
- **Powrót:** link z powrotem na `/#hero`, usunąć `b7Jg4KaC8`.

## 2026-12-29 - Nowe logo „Ewa Dąbrowska” w pasku nawigacji - 🟡 zrobione na prośbę Piotra, nieopublikowane, czeka na jego ocenę
- **Piotr:** przysłał obrazek podpisu: zamienić na SVG i podmienić w górnym pasku „w tych samych rozmiarach, co jest obecnie”.
- **Zmiana:** komponent navi-top `kXt1_NbzS`, warstwa `logo` `CyqmIFAYB`: tylko nowa maska `SIXiKVQsIL1HaO6msCYYScdXrE.svg`. Wymiary, położenie, kolory wariantów, link i Logo scale bez zmian. Warianty mają własne nadpisania maski, więc podmieniona osobno w Navi white, Navi black, Navi grey (Locations) i Navi footer. Nieużywany „Navi black - logo odręczne” `WyPiokuKx` nietknięty.
- **Rozmiar:** szerokość napisu identyczna jak poprzednio, wysokość niższa o ok. 1 % (nowy podpis ma minimalnie inne proporcje). Różnica w rysunku: „ą” ma wyraźny ogonek pod literą.
- **Powrót:** poprzednia maska `EBdQgE6F20IGx6oXJRTSRTfgY.svg` (kopia `content/logo/logo-navi-poprzednie.svg`) w tych samych 4 wariantach.
- **Pliki:** `content/logo/ewa-dabrowska-logo.svg` (samo logo, przycięte), `content/logo/logo-navi-2026-12-29.svg` (wersja do paska, viewBox 5,5 : 1).
- **Sprawdzone na zrzutach z canvasu:** 1200 / 900 / 810 / telefon, jasne i ciemne tło. 
- **Sprawdzone w Preview:** Home 1200 i 390 oraz Work 1200 i 390: logo białe na ciemnej górze Home, ciemne na jasnym, „ą” z ogonkiem, linki obok się mieszczą. Kliknięcie logo na Work prowadzi na Home. Menu na telefonie to te same trzy linki w pasku (osobnego ekranu menu nie ma).
- **Starsze usterki, niezwiązane z podmianą:** kliknięcie logo na przewiniętej Home nie wracało na górę (naprawione, wpis wyżej; tak samo na żywej stronie z poprzednim logo; link `/#hero`, sekcja hero jest prawdopodobnie przyklejona, więc nie ma dokąd przewinąć). Tuż po zjechaniu z ciemnej góry Home pasek jest jeszcze przez chwilę biały na białym tle.

## 2026-12-29 - Druga sekcja na Work i About: krótszy, spokojniejszy wjazd - ✅ przyjęte przez Piotra, nieopublikowane
- **Przyjęte wartości (Piotr 29.12: „ta prędkość pojawiania się tych drugich sekcji przy zmianie strony jest ok”):** start 1,1 s, droga 30 px, czas 0,9 s, krzywa [0.33,1,0.68,1]. Nie zmieniać bez prośby.
- **Piotr:** druga sekcja po wczytaniu strony pokonuje za długą drogę i ruch jest za gwałtowny; skrócić, żeby był bardziej „szlachetny”.
- **Appear na Work `Ka5q2LxFK`, About `Zl7x1yq0C`, roboczej About `gIyXaiMER` (wszystkie breakpointy):** droga 60 → 30 px, czas 1,6 → 1,8 → **0,9 s** (Piotr o 1,8 s: „strasznie wolny”), krzywa [0.16,1,0.3,1] → [0.33,1,0.68,1] (stara robiła prawie całą drogę w pierwszej chwili, stąd szarpnięcie). Start 1,1 s i kolejność z wariantu B bez zmian.
- **Przełączanie Grid / List** (`c71iNjLDr`, `uUEzf1run`): od 29.12 (Piotr głosem: „tak”) ten sam wjazd, 60 → 30 px, 1,6 → 0,9 s, ta sama krzywa, **start od razu (delay 0)**, wszystkie 4 breakpointy. Do oceny Piotra. Uwaga: `uUEzf1run` ma własny Appear na każdym breakpoincie, więc zmieniać go osobno na każdym. Sprawdzone w Preview na 1200 i 390.
- **Sprawdzone w Preview na zrzutach w trakcie ruchu:** Work i About 1200 i 390, robocza About 1200 i 850. Na roboczej 1200 zdjęcie stoi pod linią intro, a tekst dalej się zatrzymuje. **Nieoglądane:** Work i About na tablecie, robocza na telefonie (te same ustawienia). Wersja 0,9 s obejrzana tylko na 1200 (trzy strony).

## 2026-12-29 - Adresy `/work` i `/about` przywrócone, druga publikacja - ✅ wybór Piotra na karcie, opublikowane
- **Zmiana:** `/2.-work` → `/work`, `/2.-work/:slug` → `/work/:slug`, `/3.-about` → `/about`. Starsze wpisy z adresami `/2.-work` i `/3.-about` dotyczą tych samych stron. Nazwy stron w panelu mogą mieć numer, ale **pola adresu (path) nie numerować**.
- **Opublikowane ok. 21:42**, wersja `5517cc95d`, 5 zmienionych stron. Razem z tym na żywo: poprawka „Drawing & Stop-Motion” na telefonie i wolniejszy ruch Materials na roboczej About (Piotr go jeszcze nie ocenił).
- **Sprawdzone na żywo:** `/work`, `/about` i 22 strony prac otwierają się, menu i kafelek pracy prowadzą pod nowe adresy, na telefonie 390 px napis jest cały. Adresy z numerami dają 404 (bez przekierowań, nikt ich nie używał).

## 2026-12-29 - Publikacja ED Official i sprawdzenie zaległości na żywo - ✅ opublikowane (zgoda Piotra na tę jedną publikację)
- **Piotr:** „możesz spokojnie teraz opublikować i sobie posprawdzać”; „Wszystko możesz publikować, tak? Na tej stronie nikt na razie nie będzie widział.” Zgoda jest jednorazowa, każda następna publikacja wymaga jego „tak”.
- **Opublikowane ok. 21:32**, wersja `b15d8a637`, 61 zmian, 0 błędów. Wpisy z 28-29.12 z dopiskiem „nieopublikowane” sprzed tej godziny są już na żywo, także `/about-robocza` i `/sun-creature-robocza-4`. Nie są publiczne szkice: archiwum `/work-archive` i prace w Draft (Obsesja, Relief, Olmec Head, Heads and Busts).
- **Działa (Chromium, zrzuty; 1200 i 390, większość też 1920):** układ stron, brak poziomego przewijania 320-1920, zakładki na stronie pracy (1200 / 810 / 390, jedna otwarta naraz), Contact i Back to Top, slajder na Trace od pierwszego do ostatniego zdjęcia z paskiem postępu, kolejność przejść Work i About, na tablecie (814) drzewo nie zachodzi na nagłówek About.
- **Slajder, zdjęcia w dwóch rozmiarach:** na Trace jedno zdjęcie pobrało się w dwóch rozmiarach, reszta w jednym. Przyczyna nieustalona.
- **Poprawione po tej publikacji (na żywo od drugiej publikacji, wpis wyżej):** Home na telefonie, Practice: „Drawing & Stop-Motion” (197 px) miało uciętą ostatnią literę w ramce 190 px. Cztery ramki „text row 01-04” na Phone: 190 → 200 px (rysunki przesunęły się o 5 px, dalej w jednej kolumnie). Komputer i tablet bez zmian. Obejrzane na zrzutach z canvasu, 3 szerokości.
- **Adresy:** `/work` i `/about` dawały 404, przywrócone (wpis wyżej). **Do zrobienia:** przy 320 px „Contact” wychodzi 27 px poza ekran; od 360 px się mieści.
- **Wyszukiwarki:** adres framer.app wysyła nagłówek `noindex`, więc strona nie powinna się pokazywać w wyszukiwarce, ale każdy z linkiem ją otworzy. W ustawieniach projektu wyłączenia nie ma: przy własnej domenie sprawdzić ponownie. Niczego nie zmieniano.
- **Transfer (limit 50 GB, plan Basic):** 29.12 przed publikacją 0,003 GB, po testach 0,013 GB; grudzień razem ok. 5,1 GB. Odczyt Framera może się jeszcze uzupełnić.
- **Niesprawdzone:** Safari i prawdziwy iPhone, odtwarzanie filmów (zablokowane dla transferu), płynność ruchu, przewijanie stron na tablecie.
- **Na żywo, ale niepotwierdzone przez Ewę:** lista w `backlog.md`, „Do potwierdzenia przez Ewę”.

## 2026-12-29 - Przejście Work i About: wdrożony wariant B (najpierw tekst, potem cała reszta) - ✅ wybór Piotra, nieopublikowane
- **Piotr:** „ja bym chciał ten wariant B”. Zastępuje opóźnienia „napisy po rysunkach” z wcześniejszego wpisu z 29.12.
- **Start (Appear, Work, About `/3.-about`, robocza About, wszystkie breakpointy):** podpis 0,3 s, nagłówek 0,4 s, rysunki i druga sekcja razem 1,1 s. Czasy trwania, droga i krzywe bez zmian. Linia ziemi jest od razu.
- **Work:** opóźnienie drugiej sekcji jest na ramce `Ka5q2LxFK` „work list” (nowy Appear 1,1 s / 1,6 s / y 60; później 0,9 s / y 30, patrz wpis „krótszy, spokojniejszy wjazd”). `c71iNjLDr` i `uUEzf1run` zostały z delay 0, żeby przełączanie Grid / List nie czekało. **Tych dwóch nie opóźniać.** Przełącznik `zJWrx6eck` ma nowy Appear 1,1 s / 0,6 s (samo opacity) i wchodzi z rysunkami.
- **Nagłówek:** warianty „(po rysunkach)” w `zZDztY6c6` mają teraz delay 0,4 s. Nazwa wariantów jest myląca (dziś są przed rysunkami), ale nie zmieniana.
- **Powrót:** podpis 0,6, nagłówek 0,75, rysunki 0,3, druga sekcja About 0; na Work usunąć Appear z `Ka5q2LxFK` i `zJWrx6eck`.
- **Sprawdzone w Preview na zrzutach w trakcie ruchu:** Work i About 1200, 974 i 390, robocza About 974; na Work także przełączenie Grid na List i obrazek przy hoverze listy (1200). **Nieoglądane w ruchu:** robocza About 1200 i 390, Work Mobile large (te same ustawienia, odczytane), Safari.

## 2026-12-29 - Przejście Work i About: warianty „najpierw tekst” - ✅ Piotr wybrał B (wpis wyżej)
- **Piotr:** kolejność mu nie pasuje; na Home pierwszy jest napis, a na Work i About odwrotnie. Chce zobaczyć wariant: najpierw podpis i nagłówek, potem cała reszta. To odwraca wcześniejszą zgodę z 29.12 (napisy po rysunkach), ale wdrożenie dopiero po wyborze.
- **Przyczyna:** nie tylko intro. Druga sekcja (Work `c71iNjLDr` / `uUEzf1run`, About `Zl7x1yq0C`) ma Appear bez opóźnienia, więc rusza jako pierwsza; potem rysunki 0,3 s, podpis 0,6 s, nagłówek 0,75 s.
- **Podgląd:** https://claude.ai/artifact/6yDwbeg4DRWFDW8VvgZCMv, film i pliki strony: project-files `ewa-dabrowska/przejscie-work-about/`.
- **Warianty (start, w sekundach):** wspólnie podpis 0,3 i nagłówek 0,4. **A (rekomendacja):** rysunki 0,9, druga sekcja 1,15. **B:** rysunki i druga sekcja 1,1. **C (czasy z Home):** nagłówek 0,4 / 0,52 (trwa 1,4), reszta 1,6 (rysunki trwają 1,5). Page Effect 0,3 s i linia ziemi bez zmian; Grid / List na Work wchodzi z rysunkami.
- **Przy wdrożeniu (natywnie, efekt Appear):** na Work nie opóźniać `c71iNjLDr` i `uUEzf1run`, bo ten sam efekt działa pewnie przy przełączaniu Grid / List i przełącznik by się opóźnił; opóźnienie dać na ramkę nad nimi, `Ka5q2LxFK` „work list” (sprawdzić w Preview). Nagłówek: warianty „(po rysunkach)” w `zZDztY6c6`. Dotyczy Work, About i roboczej About (tę równolegle zmienia inny wątek).

## 2026-12-29 - Intro na Work i About: te same nazwy warstw, napisy po rysunkach - ✅ prośba Piotra, nieopublikowane
- **Nazwy (Work, About `/3.-about`, robocza About), wszystkie breakpointy, sam układ bez zmian:** Intro section → Intro hero → Intro text (maska: label → label, statement) oraz Images Absolute (1 - Image Left, 2 - Space Middle, 3 - Image Right); linia ziemi = bar-line. Co jest na rysunku, mówi warstwa w środku kolumny.
  Dawniej: Work „Intro wrapper”, „1 - Solar Creature”, „3 - Herd”; About „Intro kompozycja”, „Tekst (wrapper)”, „Tekst”, „Eyebrow (About)”, „1 - Ewa i brzoza”, „3 - Kłos”, „bar-line (ziemia)”.
- **Różnice, które zostały (wynikają z budowy):** na obu About jest dodatkowa ramka „Intro text wrapper” nad „Intro text”; robocza About ma jeszcze „Intro wrapper” (max 1600, struktura Klika) między sekcją a hero; na Work bar-line jest w „view-switch-bar”.
- **Nowe intro = te same nazwy.**
- **Opóźnienie napisów (zgoda Piotra: „tak”):** wcześniej napisy (0,2 / 0,28 s) ruszały przed rysunkami (0,3 s). Teraz: rysunki 0,3 s, mały napis 0,6 s, nagłówek 0,75 s. Czas 0,95 s, droga i krzywa bez zmian. Zastępuje opóźnienia z 28.12 na tych trzech stronach.
- **Jak:** mały napis = delay w Appear; nagłówek = nowe warianty „(po rysunkach)” w komponencie `zZDztY6c6`: Desktop `OJSbvYc0u`, Tablet `bl5a94JA1`, Phone `wvp80YVQB`. Strony prac z CMS dalej na starych wariantach (0,28 s), bo nie mają rysunków w intro. **Zmiana tempa nagłówka: poprawić 4 warstwy „linijka: ruch” w każdym z tych trzech wariantów.**
- **Powrót:** mały napis delay 0,2 s, w instancjach nagłówka warianty Desktop / Tablet / Phone.
- **Sprawdzone w Preview klatka po klatce:** robocza About 1200 / 850 / 390, Work 1200 i 390, obecne About 1200. **Nieoglądane w ruchu:** Work na tablecie i dużym telefonie, obecne About na tablecie i telefonie (te same ustawienia, sprawdzone odczytem), Safari.

## 2026-12-29 - Slajder: zdjęcia znów przesuwają się w ramkach - ✅ zrobione, nieopublikowane, Piotr jeszcze nie ocenił
- **Piotr:** „a nie da sie zrobic tak, by jednak sie przesuwały wewnatrz ramek?”. Da się, bez kodu. W szablonie `U0KYpEZeK` działa teraz sekcja `fKsVgOpXJ`, szerokość ramki dalej wynika ze zdjęcia.
- **Budowa:** niewidoczne zdjęcie `zBnjrWXWe` (Fit Image, wysokość 86 %) daje szerokość; na nim ramka `NsKfiwQNb` (116,28 % wysokości, Overflow: Clip, nie Hidden, bo Hidden psuje sticky), w niej obraz `zHWXQNwqA` (116,28 % szerokości) z efektem scroll x od -34 do 34 px (tablet od -21 do 21), cel `hZupDg_xH`. Alt ma tylko zdjęcie dające szerokość.
- **Koszt:** w każdej chwili schowane jest ok. 14 % szerokości zdjęcia (część boków odsłania się przy ruchu), z góry i z dołu nic. Na telefonie zdjęcia stoją całe, jedno pod drugim, bez ruchu.
- **Zapas:** `dWVOC4Yms` (bez ruchu, całe zdjęcia) ukryty. Powrót: włączyć go warunkiem „Project page gallery > 3” i ukryć `fKsVgOpXJ`.
- **Sprawdzone w Preview:** 7 prac ze slajderem na 1200 (Trace i Singers na 1440), 850 i 390. **Niesprawdzone:** okna szersze niż 1440 oraz to, czy przeglądarka pobiera to samo zdjęcie w dwóch rozmiarach (w Preview nie da się tego odczytać; sprawdzić po publikacji).

## 2026-12-29 - Nowe About zbudowane we Framerze na stronie roboczej - 🟡 nieopublikowane, Preview sprawdzone, Piotr jeszcze nie ocenił
- **Zgoda Piotra („ok”, 29.12):** trzy poprawki na makiecie telefonu i budowa na osobnej stronie. Strona `/about-robocza` (`udbQn9qUn`) w ED Official, kopia `/3.-about`. Obecne About `py5pHOe8e` bez zmian (porównane przed i po). Bez kodu.
- **Poprawki makiety telefonu `1194:361`, w nawiasie poprzednie wartości:** wysokość 5393 (5497, biel pod stopką usunięta); prawa krawędź rysunków 374, czyli margines 16 px (All-Nourisher 351, Singers 358, Planetnik 345); odstęp tekst - zdjęcie w Media 32 px (29).
- **Przeniesione z obecnego About:** intro z animacjami, tekst Artist zapalany przy scrollu (cele animacji wskazują na nowe triggery), wjazd zdjęcia, kotwice Back to Top i Contact (ustawione na nowy adres). Nowe bloki mają ten sam efekt pojawiania co dawne wiersze Media / Themes / Materials (od dołu 32 px, 1,1 s).
- **Nie przeniesione, bo nie ma ich na makietach (Piotr decyduje):** Themes z tekstem, ikony i kreski przy wierszach Media / Themes / Materials.
- **Struktura:** maksymalna szerokość 1600 px na wrapperach (wcześniej 1680 na sekcjach), „About” nad nagłówkiem jest teraz akapitem (było H2), jeden H1. Statement: styl Serif XL, akapit. Nagroda z 2018 to jeden wiersz z dwiema pozycjami, kreska i kropka Absolute w kolumnie roku.
- **Różnica od ustaleń:** Singers na telefonie to osobna kopia (tak jak All-Nourisher), bo Framer nie zmienia Absolute na Relative w jednym breakpoincie.
- **Pułapki:** SVG z Figmy (download_assets) ma w środku tło makiety, przed użyciem jako maska usunąć `<rect>`. Procentowe szerokości Framer zaokrągla do pełnych, dlatego kolumny są w fr (9:5, 23:19).
- **Sprawdzone:** zrzuty z canvasu 1200 / 810 / 390 obok makiet. Preview w Chrome Piotra (zalogowany do Framera) na 1200, 850 i 390: cała strona przewinięta, animacje, przyklejony tekst Artist i stopka działają; linki Contact i Back to Top kliknięte tylko na 1200. **Niesprawdzone:** okna szersze niż 1200, Safari, prawdziwy telefon.
- **Uwagi z Preview (nic nie zmieniane):** na tablecie brzoza z intro dotyka początku „with the Forest Floor” (tak samo jest w obecnym About, punkt w backlogu); na komputerze i tablecie tekst Artist na końcu przyklejenia staje ok. 20 px nad rysunkiem The All-Nourisher (nie nachodzi).
- **Biography: tekst sticky względem zdjęcia (prośba Piotra, 29.12, zrobione):** „Biography text” `f87HaNPbV` Sticky, Top 84 px na komputerze i tablecie, na telefonie Relative, tak jak w Artist. Tekst Artist staje na tej samej wysokości (Top 68 + padding 16, tablet 72 + 12); w Biography bez paddingu, żeby nagłówek dalej był równo z górą zdjęcia. Kończy się na dolnej krawędzi zdjęcia. Preview 1200 / 810 / 390 sprawdzone. Nieopublikowane.
- Paralaksa zdjęć (prośba Piotra 29.12: tam, gdzie ma sens, spójnie ze stroną wybranego projektu). Metoda i kierunek jak w `/work/:slug`, wartości portretu dokładnie jak pionowe zdjęcie obok przyklejonego opisu w szablonie. Mają ją: portret w Biography, pracownia, rzeźba przy Materials (Herd, mniejszy ruch, bo zdjęcie małe) i Ewa w lesie w Artist (słabszy ruch, bo pełny ucinał buty). Bez paralaksy: Rain Dance przy Media (pod stopami rzeźby jest tylko wąski pas śniegu, ruch je ucinał), rysunki. Ukryta część wysokości zdjęcia: Artist ok. 3%, portret ok. 6%, pracownia ok. 8% (telefon 5%), Herd ok. 7%. Preview 1200/810/390 sprawdzone: brak pustych krawędzi, głowy i buty całe, przyklejone teksty bez zmian. Cofnięcie: y i insety na 0 (tabela w framer-map.md). Nieopublikowane.
- Zdjęcia dzika (Herd, przy Materials) i Rain Dance (przy Media) na `/about-robocza`: ruch robi natywny **Scroll Speed 110** (pomysł i wartość Piotra, 29.12), czyli stałe 1,1× prędkości strony na komputerze i tablecie. Zastąpił Scroll Transform z wyzwalaczami (1,3× / 1,2×): prostszy, bez początku i końca ruchu. Wymaganie Piotra bez zmian: zdjęcie wjeżdża niżej i jest mniej więcej na swoim miejscu, gdy tekst obok dochodzi do góry ekranu. Oba zdjęcia bez efektu pojawiania (Piotr zdjął go z dzika; Rain Dance zrównane). Telefon: dzika nie ma, Rain Dance stoi w miejscu.
- Scroll Speed liczy przesunięcie od góry strony (10% przewiniętej drogi przy 110), dlatego zdjęcia mają w slocie ustawione Top, które to wyrównuje. Na canvasie stoją przez to niżej niż w Preview (na Tablecie Rain Dance zachodzi na nagłówek Biography tylko na canvasie). To nie błąd, nie poprawiać.
- Efekt pojawiania (Appear: opacity 0 → 1 i wjazd od dołu) na `/about-robocza` zostaje **tylko** w intro i w ramce „The Artist - tekst + zdjęcie” `gIyXaiMER` (prośba Piotra 29.12; od 29.12 wieczorem: 30 px, 0,9 s, start 1,1 s). Z reszty strony zdjęty na wszystkich breakpointach, także z rysunku All-Nourisher pod The Artist; nie dodawać go do nowych elementów. Paralaksy, Scroll Speed, sticky i zapalający się tekst bez zmian.
- **Nowy ruch przy scrollu na `/about-robocza`: próba na sekcji Materials (Piotr 29.12, rozmowa głosowa „Okej, to zróbmy tak”), czeka na ocenę Piotra.** Zasada na całą stronę: teksty bez dodatkowego ruchu, zdjęcia lekko (duże 1,08×, mniejsze 1,04×, na telefonie 1,03×). Elementy mijają pozycję z makiety w jednym wspólnym momencie i jadą dalej; początku i końca ruchu nie widać. Jeden trigger na sekcję, bez paralaksy wewnątrz ramek zdjęć, które same się ruszają. Piotr nie chce wielu triggerów i warstw, w których się potem nie połapie. Intro zmienione tego samego wieczoru, patrz niżej. Po akceptacji: Media (Rain Dance ma jeszcze Scroll Speed), Biography, Recognition. Zgodnie z kursem (M2 7.08) efekt ma Transition (spring 0,2 s, bounce 0), jeden trigger na sekcję i umiarkowane przesunięcie; Scroll Speed kurs poleca tylko wysoko na stronie (M2 7.06). **Poprawka po uwadze Piotra (29.12):** tempo i brak widocznego początku mu pasują, ale układ z makiety wypadał dopiero przy górnej krawędzi, bo liczył się od środka całej wysokiej sekcji. **Druga poprawka (Piotr 29.12, 20:19-20:21):** układ z makiety ma wypadać wcześniej, gdy górna krawędź napisu „Materials” dochodzi do środka ekranu, wspólnie dla tekstów i obu zdjęć. Zdjęcie dzika rusza się wolniej niż duże zdjęcie z pracowni (paralaksa między nimi) i startuje z mniejszym przesunięciem (64 zamiast 120 px). Na oknie o wysokości 779 px dzik jest w tym momencie jeszcze pod dolną krawędzią, a gdy się pojawia, układ odbiega od makiety o kilka-kilkanaście px. **Zasada robocza:** większe elementy wydają się bliżej, więc ruszają się szybciej, mniejsze (tekst) wolniej, jak w sekcji 2 na Home. Rysunki dostałyby wtedy tempo między tekstem a zdjęciami (propozycja, do potwierdzenia przy kolejnych sekcjach). Prędkości są wartościami próbnymi dobranymi przez Claude; Scroll Transform ustawia start i koniec przesunięcia, a tempo z nich wynika. **Trzecia poprawka (Piotr 29.12, 20:34-20:36):** ruch był za szybki względem nieruchomych tekstów, więc duże zdjęcie ma 1,08× zamiast 1,15×, a dzik 1,04× zamiast 1,08×, przy tym samym momencie zgodności. Dzik stoi w układzie „troszkę” niżej niż na makiecie (40 px komputer, 28 px tablet). Nie musi równać się z dołem tekstu „Work that examines…”, ale ma być widoczny na ekranie, dopóki widać ten tekst (też w niskim oknie, 700 px).
- **The Artist na `/about-robocza`: zdjęcie w tempie dużego zdjęcia z Materials (Piotr 29.12, 20:43-20:44, „Tak”), próba, czeka na ocenę.** Tekst dalej się zatrzymuje, zdjęcie jedzie obok 1,08× (telefon 1,03×, bez sticky), bez ruchu wewnątrz ramki. Dolne krawędzie zdjęcia i tekstu zrównują się, gdy tekst znowu rusza; po otwarciu strony zdjęcie stoi tam, gdzie stało. Wartości i powrót: `framer-map.md`.
- **Intro na `/about-robocza` jedzie razem ze zdjęciem z The Artist (pomysł Piotra 29.12, 20:51), czeka na ocenę.** Szybsze zdjęcie podjeżdżało pod kreskę podłogi (odstęp malał z ok. 42 do 24 px). Całe intro (nagłówek, grafiki, kreska) ma teraz jeden wspólny ruch w tempie zdjęcia, więc odstęp jest stały. Sprawdzone w podglądzie w dół i w górę: Desktop, Tablet, Phone. Nieopublikowane. Wartości i cofnięcie: `framer-map.md`.
- **Druga runda uwag do ruchu na `/about-robocza` (Piotr 29.12, 21:02-21:16, rozmowa głosowa), zrobione, czeka na ocenę, nieopublikowane.** Wartości i cofnięcie: `framer-map.md`, „Druga runda ruchu”.
  - Odstęp między kreską intro a zdjęciem The Artist ma lekko **rosnąć** przy scrollu („był w miarę spoko”), nigdy maleć. Zastępuje stały odstęp z 20:51.
  - Tekst The Artist zatrzymuje się na top 40 (było 68). Biography zostaje na 84, ujednolicenie do decyzji.
  - Nagłówek i opis Materials są sticky: stoją, aż zdjęcie obok zjedzie z ekranu. Dzik przeniesiony niżej, obok „Work that examines…”.
  - Opisy w Materials, Media i Biography mają jeden styl: Serif XS.
  - Dolny padding The Artist 220 na desktopie (najpierw 200, potem „nawet 220”), tablet 132, telefon 164 (×1,375).
- **Robocza About jest oficjalną stroną About (polecenie Piotra, 30.12).** Strona `udbQn9qUn` ma nazwę „About” i adres `/about`; stara `py5pHOe8e` usunięta. Opisu SEO, obrazu ani efektów przejścia żadna z nich nie miała, szablon i jego ustawienia te same. Link About w menu (`UijgVUvAT`, wszystkie warianty) i „Read more” na Home (`GBFmPrYAV`) ustawione na nową stronę (usunięcie strony kasuje linki, trzeba je wpisać ponownie). Nieopublikowane: na żywo dalej stara. **Powrót do starej:** historia wersji Framera sprzed 30.12, 01:35.
  - Tylko na starej były: Themes („The condition of the planet. How people treat the environment and other living beings. Music and sculpture as one process.”) i trzy ikonki (Media, Themes, Materials). Ikonki zachowane na „grafiki”: `urciXn05v`, `SdXDtBELV`, `NiJUcs6va`. Kopia strony pracy leżąca obok starej About (`cLRAZWo8c`, desktop) przeniesiona obok strony archiwum `oVFwZQrX5`.
  - Zdanie „Work that examines…” ma teraz tag h2 (był drugi H1; wygląd bez zmian).
- **Porządki na About (Piotr, 30.12), usunięte warstwy:** stary układ śpiewaków `F6cQGiOJt`; druga ziemia `fTFaFzdAK` (kopia rysunku na „grafiki” `jVcTaH2ct`); ukryty podpis `zf7y9md1B`; All-Nourisher `PS1CJ6KKO` i `lPtX8rpHc` (oryginał „grafiki” `lC3dER_H1`); zdjęcie Herd `vzXZsQq96` (jest w galerii pracy Herd w CMS); śpiewacy bez ruchu `Q3UAXaJqH` i `b5STRFxDZ` (oryginały `OxMDWX57A`, `q1yub43De`); nieużywane wyzwalacze `s8oI_B36J`, `VsEKkWBe5`, `kKfIklVv3`, `eht9duDrU`. Planetnika usunął wcześniej sam Piotr. **Zostawione, bo nie wiadomo, czy potrzebne** (leżą obok strony, nie są jej częścią): `p1gyit0Pu` „Stado”, `PYMHpTI7A` „Kłos”, `BBmnQHjWT` „Phone” (kopia strony pracy).
- **Usta śpiewaków na szyjach (telefon, zgłosił Piotr 30.12):** postacie i usta były osobnymi warstwami, a na telefonie postacie miały własne położenie, o 13 px za wysoko. Teraz jeden rysunek, więc usta nie mogą się rozjechać. Na Home położenie jest w procentach jednej ramki i było dobre.
- **Ewa mruga w intro About (Piotr, 30.12: „dodaj mruganie na stronę”).** Zrobione natywnie, bez komponentu kodowego: ruch zapisany w SVG, jak na Home.
  - Warstwa „Oczy (mruganie)” `tRXgxf0vr` w komponencie `s6HLGVkdg`, w tym samym układzie co „Ewa” `cjO5Z2q8J` (left +72, bottom +284). Po przesunięciu Ewy w wariancie przesunąć też oczy.
  - Stare oczy (`M93hiicWN`, `ty5MkDOAw`, `cGRNuViUj`, `xQZs_krGS`) mają krycie 0, nie usunięte. Powrót: krycie 1 i usunięcie `tRXgxf0vr`.
  - Pętla 22 s, mrugnięcia w 3 / 5,9 / 11,2 / 14 + 14,38 (podwójne) / 18,9 s, jedno trwa 0,26 s. Losowych odstępów SVG nie umie, stąd nierówna pętla. Liczby: `tools/ewa-machanie/mruganie-svg.mjs`.
  - „Ogranicz ruch”: styl w SVG pokazuje nieruchome, otwarte oczy (sprawdzone w Chromium poza Framerem, nie w Preview).
  - Preview: mrugnięcie i twarz z bliska na trzech szerokościach, start po animacji wejścia (sprawdzone na tablecie). Kopia na „grafiki”: `WVAlz4jI9` (instancja komponentu). Nieopublikowane.
- **Link „Contact” nie przewija w Preview: ograniczenie podglądu, nie usterka (sprawdzone 30.12).** Na żywej (starszej) About klik przewija do stopki. We Framerze każda strona ma kotwicę `contact` na dole main i link do niej (Home, Work, About, `/work/:slug`), nic nie zniknęło. Nic nie zmieniano; po publikacji kliknąć raz na nowej wersji.
- **Recognition: większy odstęp między wierszami (Piotr, 30.12).** Desktop 24 -> 31, tablet 20 -> 26, telefon 19 -> 24 px (`H3m5PKXNj` i `f71cxANV4`, zawsze ta sama wartość). Kreska do 2018 wydłuża się sama.
- **Śpiewacy na About, tylko desktop: 10 % mniejsi (Piotr, 30.12).** `JcLc4l0oa` 409 -> 368 px szerokości, środek i ramka `a2luhp19d` bez zmian, grubość kreski na ekranie ta sama. Tablet, telefon i Home bez zmian.
- **Porządki na About, druga runda (Piotr, 30.12, 14:44: „Tak”, nieopublikowane).** Usunięte: `BBmnQHjWT` (kopia strony pracy), luźne `p1gyit0Pu` i `PYMHpTI7A`, nieruchomy Kłos `sOzy0dxTQ`, 12 ukrytych gałązek w brzozach po prawej.
  Zdjęcia siedzą teraz wprost na ramkach `sVOemVdl1`, `HgzxSUhIL`, `jG6nsee3D`, `voa1lqFli` (fill i alt przeniesione; warstwy „obraz” `WAdpcFniF`, `E5lbcwQlH`, `k0TAt8zc8`, `t8WX41IOm` usunięte). Podmiana zdjęcia = fill na tej ramce.
  Wygląd bez zmian, sprawdzone w Preview na trzech szerokościach. Powrót: historia wersji Framera sprzed 30.12, 14:44.
  Komponent `s6HLGVkdg` (14:50): usunięte warianty A1a-A7b oraz ukryte „Brzoza 4” i „Krzew 2”. Zostały „Obecny” (główny) i Variant 10 (używany). Ruch głowy sprawdzony w Preview.
- **About, tekst w Media (Piotr, 30.12, 15:21, nieopublikowane):** „Installations, happenings, sculpture, drawing, land-art, music and stop-motion animation.” (było „…land art, music and singing, stop-motion animation.”).
  Max width `JFeYLx4xP` na komputerze 432 px (było 520), żeby pierwszy wiersz kończył się na „land-art,”; działa od okna ok. 1360 px. Po myślniku w „land-art” jest niewidoczny znak U+2060, który nie pozwala rozdzielić słowa.
- **About, łamanie Biography (Piotr, 30.12, 15:22, nieopublikowane):** „in” przechodzi do drugiego wiersza razem z „Warsaw” (twarda spacja, wszystkie szerokości). Max width `KCz99QuOT` na komputerze 636 px (było 660), żeby „performance-based” też nie dzieliło się na końcu wiersza. Lewa krawędź bez zmian.
- **About, druga sekcja: słowa przed zaczernieniem mają opacity 10% (Piotr, 30.12, 15:11; było 25%, nieopublikowane).** Warianty „Jasne L” `srLa4JAv6` i nieużywany „Jasne” `SXlCI_LA_` w `GaHOswr6g`, na telefonie Text Effect tekstu „lead” `BeQc1mzZ9`. Kolor bez zmian (Text Black).
- **About, odstęp tekst - zdjęcie na komputerze 120 px (było 119) (Piotr, 30.12, nieopublikowane).** Media `Bkr6o7sjy`, Materials `qIskABzWz`, Biography `bajpZtFLy`, a dla równej osi też Statement `p2ZoA4jVL`. Tablet bez zmian (89 / 40).
- **About, tekst Biography i lewa krawędź zdjęcia w Media (Piotr, 30.12: na szerokich ekranach mają być równo).** Tak jest od okna 1560 px, zmierzone przy 1560 i 2000 (różnica 0); nic nie zmieniane.
  Reguła: oba wrappery max 1600, a zdjęcie `jAZaYrdzh` i „Biography treść” `Q8Obp4PzD` mają to samo max 840 i stoją przy prawej krawędzi. Zmieniając 840 w jednym, zmienić w drugim.
  Poniżej 1560 tekst jest bardziej w prawo (1440: 77 px, 1200: 124 px), bo portret 520 + 120 odstępu zajmuje to miejsce.
- **Recognition: kreska „ciąg dalszy” pod 2025 (Piotr, 30.12, nieopublikowane).** Symbolizuje, że lista będzie miała dalszy ciąg.
  Wersja 2 (Piotr, 30.12, 14:55): dłuższy odcinek ciągły i widoczniejsze kawałki, kreska „rozpływa się”. Ciągła 22 px (telefon 16; było 16 / 10),
  potem kawałki 4, 3, 2 px z przerwami 4, 5, 6 px (było trzy po 2 px), razem 46 px (telefon 40; było 28 / 22). Kawałek 6 px usunięty na prośbę Piotra (15:06, „jedna kreska za dużo”). Maska kawałków `center`, bo `top` je ścieniał;
  grubość, kolor i krycie jak kreska nad 2018. Ramka `nvaqTuC8n` w „year” `zZ_jIWQqn` (absolute, układ listy bez zmian).
  Gdy dojdzie nowszy rok, przenieść kreskę do ostatniego wiersza. Preview sprawdzone na trzech szerokościach.
- **Taniec deszczu większy o 18% (Piotr, 30.12: „możesz trochę powiększyć”).** Ramka `aI39HhP0x` i rysunek `g4uNx46Q0`: desktop 241 × 305 → 284 × 360, tablet 194 × 245 → 229 × 290, telefon 127 × 161 → 150 × 190. Grubości w SVG podzielone przez tę samą skalę, więc kreska na ekranie bez zmian (kontur 1,5 / 1,4 / 1,4 px). Położenie według zasady niżej. Sprawdzone w Preview na trzech szerokościach, nieopublikowane.
- **Taniec deszczu (Piotr, 30.12):** desktop: środek między końcem listy a prawą krawędzią kolumny. Tablet i telefon: pod listą, na środku.
- **About, duży tekst Artist i „Work that examines…”: wyśrodkowane tylko na telefonie (Piotr, 30.12).** Na tablecie próba środka cofnięta na jego prośbę, oba teksty stoją przy lewej krawędzi jak wcześniej (kolumny 23fr / 42fr, odstęp 89). Desktop bez zmian, czeka na odpowiedź.
- **Intro About (Piotr, 30.12):** pierwsze drzewo od prawej przy Ewie (`F3vEgu3Au` w wariancie 10) i pierwsze od lewej przy Kłosie (`vXB33q4DY`, oryginał „grafiki” `ZiLraDgZ1`) krótsze o 20 px od góry, gałązki 20 px niżej. Na tablecie drzewo `vXB33q4DY` ukryte.
  - ⚠ W wariancie komponentu `s6HLGVkdg` ukrycie (visible: false) nacięć na korze sprawiło, że całe drzewo znikało w Preview, choć canvas je pokazywał. Obejście: krycie 0.
- **Work, oba telefony: Grid / List na środku między kreską a następną sekcją (Piotr, 30.12).** `p9JAqmb4w` odstęp 25, `uUEzf1run` padding góra 0 (lista zaczyna się teraz na wysokości kafelków). Na desktopie i tablecie przełącznik stoi nad kreską, bez zmian.
- **`/about-robocza` i `/work`: +20 px od kreski w intro do drugiej sekcji (Piotr, 30.12).** Desktop i tablet ok. 40 -> 60 px, telefony +10 px (miały już większy odstęp). Publiczna `/about` nietknięta. Sprawdzone w Preview: desktop, tablet, telefony, Grid i List.
- **`/about-robocza`, Recognition: Taniec deszczu zamiast Planetnika (Piotr, 30.12).** Ruch taki jak na 404, ale tam był w komponencie kodowym, więc przeniesiony do natywnego SVG z animacją (bez kodu). Planetnik ukryty, nie usunięty.
- **`/about-robocza`, Recognition: pierwszy wiersz z kropką (Award of the Society...), pod nim 2018 ENTRY (Piotr, 30.12).** Kreska biegnie od kropki w dół do roku.
- **`/about-robocza`, Biography: tekst ma maksymalną szerokość 680 px, nie dochodzi do prawej krawędzi na szerokich ekranach (Piotr, 30.12).** Zastępuje ustalenie z 29.12, że wiersze sięgają prawej krawędzi. Propozycja większego kroju (Serif M) odpadła.
- **`/about-robocza`, Recognition: lata od najstarszego (2018) do najnowszego (2025), większy tekst (Piotr, 30.12).**
  Serif XS -> Serif S (22 -> 24 px na desktopie), lata tak samo, żeby stały na jednej linii z nazwami. Nieopublikowane.
- **`/about-robocza`, Biography: odstęp od portretu do tekstu taki sam jak w Materials (Piotr, 30.12).** Tekst poszerzony do
  max 840 px. Skutek uboczny: na oknach od ok. 1500 px pierwszy wiersz ma ok. 108 znaków (wygodnie do ok. 90).
  Propozycja dla Piotra: większy styl tekstu (Serif M) w Biography. Nieopublikowane.
- **`/about-robocza`, Biography: tekst sięga prawej krawędzi treści (Piotr, 30.12).** Padding 32 px z prawej służył tylko temu,
  żeby „Prof.” nie zostawało samo na końcu wiersza; zastąpiły go twarde spacje. Wielkości portretu nie zmieniał.
  Na szerokich oknach kolumna tekstu (max 640 px) stoi przy prawej krawędzi, więc odstęp od portretu rośnie. Nieopublikowane.
- **`/about-robocza`, intro, na próbę: pasek z gradientem w kolorze tła u góry ekranu, pod którym chowa się tylko grafika (pomysł Piotra 30.12, 00:47, wzór: Locations na Work).** Tekst intro i sekcja The Artist nie są przygaszane. Czeka na ocenę, nieopublikowane.
- **`/about-robocza`, intro: szybszy ruch mają tylko grafiki z kreską, tekst jedzie ze stroną (Piotr 30.12, 00:37).** Powód: całe intro uciekało za szybko (na komputerze ok. 1,15x, nie 1,08x). Nieopublikowane.
- **`/about-robocza`, The Artist: sticky top 120 zamiast 80 (Piotr 30.12, 00:39).** Nieopublikowane.
- **`/about-robocza`: odstęp pod The Artist i nad Biography rośnie z wysokością ekranu (Piotr 30.12, 00:35: na dużym monitorze „za mała odległość”).** Cel: przerwa między zdjęciami ok. 35-40% wysokości okna, najmniej ok. 300 px na komputerze. Nieopublikowane.
- **`/about-robocza`, prędkości tekstu i zdjęcia (Piotr 30.12, 00:22, zmienione 00:40 i 00:44).** Na przemian: Materials wolniejsze zdjęcie i szybszy tekst, Media szybsze zdjęcie i wolniejszy tekst, Biography wolniejszy portret i szybszy tekst. The Artist, Statement i Recognition bez zmian. W Materials, Media i Biography tekst i zdjęcie spotykają się na środku ekranu. Telefon bez zmian (Media i Biography stoją, w Materials zdjęcie ma mały ruch). Nieopublikowane. Wartości: framer-map.md.
- (Zastąpione wpisem wyżej) **`/about-robocza`, Biography: na próbę odwrócone prędkości, tekst szybszy (1,08x), portret wolniejszy (0,90x) (Piotr 30.12, 00:17).** Oba spotykają się na środku ekranu. Pozostałe sekcje dalej: zdjęcie szybsze, tekst wolniejszy. Czeka na ocenę, nieopublikowane.
- **`/about-robocza`, The Artist: tekst w Serif L zamiast Serif M (Piotr 30.12: „tak”, na próbę) i sticky top 80 zamiast 40 (Piotr: „40 pikseli to chyba trochę za mało”; 80 wybrał koordynator).** Obecna /about bez zmian. Nieopublikowane.
- **Śpiewacy na roboczej About mają tę samą animację co na Home (Piotr 30.12).** Stoją w kolumnie zdjęcia Rain Dance, wyśrodkowani, bo Piotr nie chce ich przy prawej krawędzi. Ta pozycja to propozycja, czeka na ocenę. Nieopublikowane.
- **Usta śpiewaków: 15% mniejsze i o stałej grubości linii, na Home i roboczej About (Piotr 30.12).** Ruch ust jest teraz w SVG, nie w efekcie Loop. Nieopublikowane.
- **Sekcje mają mieć tę samą szerokość maksymalną co reszta strony (Piotr 30.12):** treść 1600 px, paddingi 40 / 24 / 16. Robocza About już tak miała.
- **`/about-robocza`: na dużych ekranach zdjęcia mają górną granicę rozmiaru, a sekcje stały minimalny odstęp (Piotr 29.12, 23:01 UTC: „odległość między tymi zdjęciami robi się za mała”).** Powód: zdjęcia rosły z szerokością okna i wypełniały całą sekcję. Portret ma teraz najwyżej 520x650 px. Czeka na ocenę, nieopublikowane. Wartości: framer-map.md.
- **`/about-robocza`: rysunek śpiewaków w Statement jest niżej (Piotr 29.12, 23:04 UTC: „w górnej części ekranu są już odrobinę za wysoko”).** Świadomy wyjątek od zasady równych środków na środku ekranu.
- **`/about-robocza`: każda sekcja ma moment, w którym jest sama na ekranie (Piotr 29.12, 22:54-22:55).** Dotyczy Materials, Statement (teraz osobna sekcja), Media, Biography, Recognition. Min. wysokość w vh, treść na środku. W Biography zdjęte sticky (Piotr tego osobno nie potwierdził). Sprawdzone w Preview: desktop 660 i 779 px, tablet 779, telefon; 850 i 1100 px tylko policzone, bo okno podglądu nie było wyższe. Czeka na ocenę, nieopublikowane.
- **`/about-robocza`: portret Ewy w Biography mniejszy o 15 % na desktopie (Piotr 29.12: „trochę mniejsze?”),** czeka na ocenę. Tablet i telefon bez zmian.
- **Zasada układu (Piotr 29.12, 22:42):** „sekcje znajdując się na środku ekranu były względem siebie w poziomie w miarę możliwości wyśrodkowane”. Rozumiemy: gdy sekcja jest na środku ekranu, tekst i obraz obok mają środki na jednej poziomej osi. Zastępuje „równo u góry”. Zrobione w Materials, Statement ze śpiewakami i Media (desktop, tablet), Media dostało ten sam ruch co Materials (Scroll Speed 120 zdjęty). Nie dotyczy The Artist i Biography, bo tam tekst jest na sticky. Sprawdzone w Preview: desktop 620 i 779 px wysokości, tablet; telefon bez zmian. Czeka na ocenę, nieopublikowane.
- **Recognition na `/about-robocza` (Piotr 29.12, 22:40):** wiersze pojawiają się jeden po drugim, ustawienia skopiowane 1:1 z wierszy Media / Themes / Materials na obecnym `/about`.
- **Śpiewacy zamiast dzika (Piotr 29.12, 22:38):** rysunek liniowy śpiewaków przeniesiony z Media obok „Work that examines…”; dzik ukryty, do ewentualnego powrotu. Na telefonie śpiewacy też są pod tym zdaniem.
- **`/about-robocza`: sticky tylko w The Artist, dalej różnica prędkości (Piotr 29.12, 21:26-21:28, rozmowa głosowa), zrobione, czeka na ocenę, nieopublikowane.** Wymiana tekstów na sticky „nie jest dobra”. W Materials i przy „Work that examines…” tekst jedzie 0,90×, a zdjęcie obok 1,08×. Liczy się różnica względem zdjęcia, przy którym tekst stoi. Telefon: teksty bez ruchu. Media i niżej bez zmian do akceptacji.
- **ODRZUCONE 29.12, 21:26: teksty na `/about-robocza` wymieniają się przy scrollu (Piotr 29.12, 21:19-21:20).** Kolejno: The Artist, Materials, „Work that examines…”. Materials i Statement stają mniej więcej w połowie ekranu (top 380), każdy odjeżdża razem ze zdjęciem obok. Sekcje nie są ze sobą powiązane. Dzik ma to samo tempo co pozostałe zdjęcia (1,08×). Zastępuje zatrzymanie Materials na 40 px. Telefon bez sticky.
- **Testowanie (Piotr 29.12, 20:46-20:47):** Piotr ogląda na razie tylko desktop i jego uwagi dotyczą desktopu, ale każdą zmianę wprowadzać od razu też na tablecie i telefonie, według własnego uznania, żeby breakpointy się nie rozjechały.
- Rysunek świni z prosiętami (All-Nourisher) ukryty na `/about-robocza` na wszystkich breakpointach (Piotr 29.12): przyklejony tekst The Artist zjeżdżał za blisko niego. Warstwy zostają, nowe miejsce do ustalenia (`backlog.md`). Odstępy po ukryciu: pod The Artist 314 → 240 (komputer), 234 → 160 (tablet); pod Materials na telefonie 56 → 120.
- **Kłos z brzozami w intro About poprawiony „wszędzie” (Piotr 29.12, rozmowa głosowa):** robocza About, obecna About i oryginał na „grafiki” (`leVfRECqZ`, zmieniony w miejscu, bez kopii starej wersji), wszystkie breakpointy; na telefonie Kłosa nie widać (jak dotąd). Linki kończą się na krawędzi Kłosa: nowa maska `klos-about-na-kresce-v2.svg` (asset `N0OyB9yO2ASOymwm6MRvU5Z2Rxc.svg`, poprzednia `K95NfP1X4PNFXiV1YZsnPzf31L0.svg`). Trzecie drzewo od lewej (Brzoza 3) 4 px w prawo (Right 103 → 99). Skrajne prawe (Brzoza 4) niższe o 12 px, skrajne lewe (Brzoza 1) o 8 px: skrócone od góry, podstawa na linii ziemi, gałązki zeszły o tyle samo. Mały Kłos z kafelków (komponent „Grafika · Kłos” `sqDUJloxZ`) i makiety w Figmie bez zmian.
- Do wymiany lub potwierdzenia przez Ewę: zdjęcie z pracowni (przerobione w Gemini), angielskie bio (szkic), ENTRY: nagroda czy stypendium, La Forêt Monumentale: udział w konkursie, nie nagroda.

## 2026-12-29 - About: podział makiet na sekcje + telefon Piotra (Figma) - ✅ przyjęty przez Piotra („TAK”), budowa: wpis wyżej
- **Podział (`1187:2`, `1194:2`, `1194:361`), wygląd identyczny co do piksela:** każda sekcja to teraz „X section” (pełna szerokość, bez tła) → „X wrapper” (dawna ramka Piotra 1120 / 762 / 358) → treść. Sekcje stykają się, odstęp do następnej sekcji to dolny padding. Intro i menu dalej luzem.
- **Materials + Statement = jedna Materials section:** Materials left (zdjęcie z pracowni + zdanie Statement), Materials right (nagłówek z tekstem + Herd). Pusta ramka „Statement section” i ramka „Frame 8” na telefonie zniknęły, treść została. Na tablecie ramka Artist text skrócona z 716 do 482 px (niewidoczne).
- **Telefon `1194:361` po zmianach Piotra (obowiązuje, nie cofać):** bez zdjęcia Herd; The All-Nourisher pod zdaniem Statement, z prawej (było pod zdjęciem w Artist); Singers z prawej pod zdjęciem Media; Planetnik z prawej obok nagłówka Recognition (był pod listą); zmienione odstępy między sekcjami.
- **Grafiki na telefonie (propozycja):** The All-Nourisher i Singers - Relative, do prawej, bo mają własne miejsce w kolumnie. Planetnik - Absolute w Recognition wrapper, bo stoi obok nagłówka; wrapper potrzebuje górnego paddingu 135 px. Na desktopie i tablecie wszystkie Absolute.
- **Pułapka Framera:** The All-Nourisher na D/T jest w Artist, na telefonie w Materials. Warstwa nie zmienia rodzica między breakpointami, więc potrzebne dwie kopie: jedna ukryta na telefonie, druga widoczna tylko tam. Herd: ukryty na telefonie. Na telefonie w Materials i Biography tekst przed zdjęciem (odwrócona kolejność kolumn).
- **Do potwierdzenia przez Piotra, nie poprawiane:** 107 px bieli pod stopką (makieta 5497, stopka kończy się na 5390); prawe krawędzie rysunków 23 / 16 / 29 px od marginesu (Nourisher / Singers / Planetnik); tekst - zdjęcie w Media 29 px, w Materials i Biography 32; odstępy między sekcjami: przed Materials 120, przed Media 56, przed Biography 59, nad Planetnikiem 78, przed stopką 195. Style tekstu bez odstępstw.

## 2026-12-29 - About: teksty na makietach zgodne ze stylami Framera (Figma)
- Pytanie Piotra, czy makiety używają jego stylów. Wartości sprawdzone na `1187:2`, `1194:2`, `1194:361`: zgodne, poza trzema miejscami. W Figmie wpisane ręcznie (plik nie ma stylów tekstowych), style podpinamy przy budowie we Framerze. Nowy styl niepotrzebny.
- **Przypisanie:** Serif XL - nagłówek intro, Statement; Serif L - nagłówki sekcji, mail; Serif M - tekst Artist; Serif XS - Biography, lista Recognition; Sans Buttons - opisy, menu, linki stopki, „/ PL”; Sans S - About, Get in touch, Site credits, copyright; Sans Link - EN.
- **Poprawione (decyzja Claude, Piotr jeszcze nie potwierdził), w nawiasie poprzednie wartości do cofnięcia:** lista Recognition interlinia 150 % (130 %), odstęp wierszy 20 / 20 / 16 px (24 / 24 / 20); Biography odstęp akapitów 12 px (16); „/ PL” w stopce na tablecie 15 px (16).
- Skutek: sekcja Recognition +4 px na desktopie i tablecie, +16 px na telefonie; sekcja Biography na telefonie -4 px; stopka przesunięta o tyle samo.

## 2026-12-29 - Slajder: całe zdjęcia zamiast kadrów 3:2 - 🟡 zrobione, nieopublikowane, Piotr jeszcze nie ocenił
- Decyzja koordynatora (nie Piotra), łatwa do cofnięcia. Project page gallery `LQu8DwI5z`: Trace 3 i 4, Singers from Cered 2-4, New Species 1-4. Kolejność, alty, kafelki i duże zdjęcia bez zmian (Photo 2 w Trace dalej jest kadrem).
- **Przycięte wersje:** pliki projektu, `/mnt/project-files/ewa-dabrowska/slajder-2026-12-29/przyciete-3x2/` (9 plików); są też nadal w zasobach Framera.
- Sprawdzone w Preview 1440 i 390 px: nic nie jest ucięte, pionowe zdjęcie ścieżki w Trace wygląda dobrze, ostatnie zdjęcie kończy równo z marginesem (na 1440 obejrzane w Trace i New Species).

## 2026-12-29 - Slajder na stronie pracy: szerokość ramki ze zdjęcia - ✅ zrobione, nieopublikowane
- **Piotr:** miejsce na zdjęcie ma się samo dopasować do jego szerokości, bez białych boków. Zrobione natywnie, bez kodu, w szablonie `U0KYpEZeK`: sekcja `dWVOC4Yms`. Wysokość wszystkich zdjęć i odstęp (24 px) są stałe, szerokość wynika ze zdjęcia (Width: Fit Image).
- **Stary slider** `O0sT1rw3z` (stałe ramki 3:2 z paralaksą) zostaje ukryty jako zapas. Powrót: włączyć go warunkiem „Project page gallery > 3” i ukryć nowy. W nowym nie ma paralaksy wewnątrz zdjęć.
- **Jak działa:** pasek `HIafirKWq` jest dosunięty do prawej, więc ostatnie zdjęcie zawsze kończy równo z marginesem. Niewidoczna miniatura 1:5 `TSskGp4Si` z tymi samymi zdjęciami ustala długość scrolla. Trigger `fq0bgiuqv` daje stałe tempo. Wysokość sekcji musi być Auto na każdym breakpoincie (sztywne 350vh na tablecie psuło start).
- **Ograniczenia:** na starcie pierwsze zdjęcie może stać do ok. 35 px obok marginesu, zależnie od szerokości okna (Płomyki, same kwadraty: do ok. 100 px przy 1920). Suma proporcji czterech zdjęć do ok. 6,3; cztery panoramy wymagałyby dłuższego triggera.
- **Więcej niż 4 zdjęcia:** da się, trzeba podnieść limit w `tDzBDF9OV` i `e3YDM24Qu` oraz wydłużyć trigger. Na razie niewdrożone.
- **Sprawdzone w Preview:** Trace, Singers, New Species, Little Flames, Animal, Solar Creature, Small-Scale Sculptures przy 1192 px; Trace też w układzie komputerowym (ok. 1230 px) i na telefonie, Little Flames na tablecie 850 i telefonie 390. Szersze ekrany tylko policzone.
- **Trace:** zdjęcie z białymi bokami zastąpione oryginałem 1080 × 1144.

## 2026-12-29 - Trace: dwa szerokie zdjęcia; Singers from Cered: 3 zdjęcia w galerii - ✅ zrobione, nieopublikowane
- **Trace (Piotr):** Photo 1 = „Ślad_02” z włączonym „show whole bottom”, Photo 2 = kadr ścieżki popiołu (to samo zdjęcie jest też trzecie w galerii). Oba mają 1067 px, więc są próbne.
- **Singers from Cered (Piotr):** z czterech dodane trzy: maska z bliska, ciemna głowa, ciemna postać nad stawem; do podmiany. Pominięte trzy postaci na łące, prawie identyczne z dotychczasowym. Nie wiadomo na pewno, czy ciemna postać to ta praca: zapytać Ewę.

## 2026-12-29 - About: główna makieta + tablet i telefon (Figma) - 🟡 tablet i telefon czekają na ocenę Piotra
- **Główna makieta About: `1187:2` „About - Desktop 1200”.** Piotr sam podzielił ją na sekcje; ramki nazwane: Artist / Materials / Statement / Media / Biography / Recognition section, w nich „... text”, Recognition list, Footer. Układ bez zmian.
- **Tablet 810 `1194:2`, Phone 390 `1194:361`** (obok, te same nazwy ramek). Padding 24 / 16, style tekstowe z ED Official (Serif XL 40 / 36, L 32 / 30, M 26 / 24, XS 20 / 18, Sans Buttons 15 / 14, Sans S 14 / 13).
- Tablet: układ jak na desktopie, odstępy ok. 70 %. Phone: jedna kolumna, zawsze nagłówek i tekst nad zdjęciem; Herd w połowie szerokości z prawej.
- **Grafiki liniowe we Framerze: Absolute (Piotr).** Wyjątek proponowany na Phone: The All-Nourisher, Singers from Cered i Planetnik w zwykłym układzie (Relative), bo w jednej kolumnie nie ma dla nich wolnego miejsca i przy dłuższym tekście Absolute by na niego nachodził.
- **Do budowy we Framerze (propozycje, czekają na Piotra):** (1) Materials i Statement jako jedna sekcja z dwiema kolumnami, bo zdjęcie Herd wystaje 160 px w górę ponad ramkę Statement; (2) ramki Piotra mają 1120 px, czyli są wrapperami; section dochodzi wokół, na całą szerokość, z paddingiem; (3) wiersze Recognition jako stacki, żeby zawijały się na telefonie, kreska z kropką Absolute.
- Zrzut: `about-warianty-6-2026-12-29/about-trzy-szerokosci.jpg`. We Framerze nic nie zmieniono.

## 2026-12-29 - Owl Spirit: polska nazwa „Duch Sowy” i 2 zdjęcia w galerii - ✅ zrobione, nieopublikowane
- **Nazwa (Piotr):** „Nazwę polską tego projektu ustaw na Duch Sowy”. Praca `LoOLLOTyE`: pole Title `W9dTpoMPQ` „Owl Spirit” → „Duch Sowy” (to ono stoi nad angielskim nagłówkiem na stronie pracy), pole Original title `MAbF_B5jn` „Duch sowy” → „Duch Sowy”; tak samo alt okładki, alt zdjęcia w widoku List i alt „Back 6” (`r0up37TxB`). Angielska nazwa „Owl Spirit” i adres `duch-sowy` bez zmian. W plikach źródłowych (`content/sources/`) zostaje stara pisownia, bo to zapis portfolio.
- **Zdjęcia (Piotr):** z trzech przysłanych dodane dwa do Project page gallery `LQu8DwI5z`: sowa i osoba na gałęzi, sowa z bliska i nieostra osoba w czapce. Oba przycięte przed wgraniem do 3:2 (1080 × 720). Są do podmiany.
- **Pominięte:** całe drzewo z rzeźbą (1080 × 1350) to to samo ujęcie, które już jest pierwsze w galerii. Zdjęć jest więc 3, czyli rząd, nie slajder (ten działa od 4).

## 2026-12-29 - Trace (Ślad): 3 zdjęcia w galerii - ✅ zrobione, nieopublikowane
- **Piotr:** z czterech zdjęć dodać te, które się nie powtarzają; są do podmiany. Project page gallery `LQu8DwI5z` w `WcE7DIeyp`: dotychczasowe + obie postaci z bliska, ścieżka popiołu, widok pod słońce = 4, więc działa slajder i widać wszystkie.
- **Pominięte:** „Ślad_02” (1067 × 575), prawie identyczne z dotychczasowym. Widok pod słońce ma podobny układ, ale inne światło i niebo, więc stoi na końcu, z dala od pierwszego.
- **Obie postaci z bliska** nie mieszczą się w kadrze 3:2 bez ucięcia nóg, więc plik ma białe boki (1716 × 1144). W slajderze wygląda jak zdjęcie pionowe. Sprawdzone w Preview 1192 i 390 px.

## 2026-12-29 - Kropemann: 3 zdjęcia w galerii; New Species: nowe zdjęcie w widoku List - ✅ zrobione, nieopublikowane
- **Kropemann (Piotr):** dodać trzy zdjęcia i zapamiętać, że są do podmiany. Project page gallery `LQu8DwI5z` w `PC9Kixkxd` było puste; teraz 3 zdjęcia, więc na stronie pracy jest rząd 3:2 (na telefonie jedno pod drugim), nie slajder (ten działa od 4). Kwadratowe przycięte przed wgraniem do 3:2: rzeźba cała, ucięte tylko końcówki najcieńszych gałązek na górze.
- **New Species (Piotr):** „Cover for list hover” `owi2IsC9a` = kadr 1338 × 900 z szerokiego zdjęcia, proporcje okienka 1,486, oba ptaki w całości. Sprawdzone w Preview 1192 px; komputer ma te same proporcje okienka.

## 2026-12-29 - Praca nazywa się „Kropemann”, wszędzie tak samo (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Piotr:** „Kropemann - to jest oficjalna, poprawna nazwa tego projektu”, „upewnij się, że wszędzie na stronie”. Wcześniej było „Kroppemann” (Title) i „Kroppemaan” (Title EN, opis, alty).
- **Zmienione w CMS Works `PC9Kixkxd`:** Title, Original title, Title (EN), Description, wszystkie alty (10), pole Key oraz slug `kroppemann` → **`kropemann`**. Zmienione też nazwy warstw `HuUzEpzlF` i `sRNpiAFws`.
- **Linki:** Work, Previous / Next i tytuł strony w przeglądarce biorą nazwę i adres z CMS, ręcznie wpisanych linków do starego adresu nie ma. Po publikacji stary adres `…/kroppemann` przestanie działać; przekierowania nie dodano.
- **Przeszukany cały ED Official** (strony ze wszystkimi szerokościami, komponenty, CMS, tytuły stron): stara pisownia została tylko w nazwach 6 plików SVG (`kroppemaan-*.svg`, strona Design), niewidocznych na stronie.
- **W repo zostaje stara pisownia:** transkrypcja portfolio, stare wpisy w tym pliku i kopia CMS z 28.12. ED robocze bez zmian.
- Obejrzane na canvasie: strona pracy i Work (Grid) na wszystkich szerokościach, Next project na Owl Spirit na komputerze. Preview niesprawdzone.

## 2026-12-29 - New Species: nowa kolejność slajdera i nowy kafelek Grid - ✅ zrobione, nieopublikowane
- **Slajder (Piotr):** usunięte pierwsze zdjęcie (dawna okładka), jako ostatnie mężczyzna z rzeźbą na ścieżce. Galeria `LQu8DwI5z` ma 6 zdjęć: obie rzeźby, grzebień, dziób, mężczyzna na ścieżce, dalej niewidoczne: gałęzie, mężczyzna z bliska. Zdjęcie mężczyzny to kadr 3:2 od dołu z pliku już wgranego (nie z nowego załącznika, prośba Piotra).
- **Kafelek Grid na Work (Piotr):** kadr z pierwszego szerokiego zdjęcia, oba ptaki na środku w poziomie, proporcje jak dotąd (1240 × 1017). Pola Cover image `ENeVKrdEC` oraz Cover image (tablet, phone) `MlbTshKKU` (ten sam plik), bo zwykłe pole ucina 6 px z dołu i na telefonie zniknęłyby stopy.
- Cover image działa tylko w Grid (i w archiwalnym szablonie). Hover listy prac ma osobne pole `owi2IsC9a` i zostaje ze starym zdjęciem.
- **Uwaga techniczna:** `tree.patch` nie skraca tablicy w CMS; najpierw ustawić `[]`, potem nową listę.

## 2026-12-29 - New Species: pierwsze szerokie zdjęcie bez ucinania dołu, zgody na zdjęcia - ✅ zrobione, nieopublikowane
- **Piotr:** nie ucinać tego zdjęcia od dołu; ma zgody na wszystkie zdjęcia. Dopiski o zgodach, autorach i AI usunięte z listy, nie wracać do tego.
- Nowe pole CMS „Photo 1: show whole bottom (no parallax)” `bHN3myB4c` (domyślnie wyłączone, włączone tylko w New Species). Włączone pokazuje drugi wrapper `Nag6UegRV` ze zdjęciem `rJYAtVS1K` dosuniętym do dołu, bez paralaksy; zwykły wrapper `g4IWnZW93` jest wtedy ukryty. Inne prace bez zmian.
- Komputer: całe zdjęcie. Tablet i telefon: ucięte tylko boki. Sprawdzone w Preview 1200 / 1000 / 390.

## 2026-12-29 - New Species: pierwsze szerokie zdjęcie od Piotra - ✅ zrobione, nieopublikowane
- **Piotr:** wstawić załączony obrazek jako pierwszy duży. Photo 1 `zi0ZrPu1i` w `vsIgbPNUX` = `fhvUwTx1t12vWPgJdxyNbH9Zm8.jpg` (2688 × 1512, oryginalny plik bez zmniejszania); zastąpił próbne. Photo 2 i slajder bez zmian.
- Preview 1200 / 1000 / 390: głowy i boki rzeźb w całości, końce nóg lekko ucięte przez paralaksę szablonu. Szablonu nie zmieniano (dotyczy wszystkich prac); wyjście: plik z ok. 200 px trawy więcej na dole.

## 2026-12-29 - Work (Grid): filmy w kafelkach grają w pętli, bez powrotu do zdjęcia (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- Dotyczy The All-Nourisher i Herd oraz każdej pracy, w której w CMS wypełni się film kafelka. Zastępuje „film raz, potem zdjęcie” z 28.12. Start (połowa kafelka na ekranie), brak dźwięku i kadr bez zmian.
- **Komponent `mgqTauKA6`:** w Video `U4Fd5Xrt6` Loop włączony, akcja onEnd usunięta. Warianty nazywają się teraz „Video 2: gra w pętli” i „Video 3: zdjęcie, gdy film nie ruszy”; pole CMS `i9vBMSApT`: „Grid video (loops)”.
- **Zdjęcie zostaje tylko jako zabezpieczenie:** gdy film nie ruszy w 4 s (np. bardzo wolny internet, iPhone w trybie oszczędzania energii).
- Raz rozpoczęty film gra dalej także poza ekranem.
- Sprawdzone w Preview (Chrome) na 1242, 1192, 810, 600 i 390 px: pętla wraca do początku. Przy pierwszym otwarciu podglądu Herd raz przeszedł na zdjęcie; w kolejnych próbach, także po twardym odświeżeniu, już nie. Prawdopodobnie podgląd wczytał starą wersję, niepotwierdzone. Safari, prawdziwy telefon i zabezpieczenie 4 s niesprawdzone.

## 2026-12-29 - New Species: dwa szerokie zdjęcia na próbę - ✅ zrobione, nieopublikowane, czeka na ocenę Piotra
- **Piotr:** na podglądzie nie widzi dwóch szerokich zdjęć. Powód: pola Photo 1 `zi0ZrPu1i` i Photo 2 `Tv8ln7Dgq` były puste, a szablon chowa wtedy sekcje. To nie błąd, szablon bez zmian.
- Wstawione próbnie: Photo 1 = obie rzeźby w lesie, Photo 2 = zbliżenie na czerwone gałęzie (nie ma go w widocznej części slajdera). Pliki 1416 px, do podmiany. Sprawdzone w Preview 1192 i 390 px.
- Kolejność i długość slajdera na razie bez zmian. Lista prac bez szerokich zdjęć: `lista-zdjec.md`.

## 2026-12-29 - New Species (Nowy gatunek): 6 zdjęć w galerii - ✅ zrobione, nieopublikowane
- **Piotr:** dodać sześć zdjęć i zapamiętać, że są do podmiany. Project page gallery `LQu8DwI5z` w `vsIgbPNUX`: dotychczasowe zdjęcie + 6 nowych = 7. Reszta pól bez zmian.
- **Kolejność:** slajder pokazuje 4 pierwsze: dotychczasowe, obie rzeźby, głowa z grzebieniem, głowa z dziobem. Nie widać: zbliżenia na gałęzie i dwóch zdjęć z mężczyzną (brak zgody).
- Trzy widoczne nowe zdjęcia przycięte przed wgraniem do 3:2 (1416 × 944), bo środkowy kadr strony uciąłby nogi, grzebień i dziób. Oryginały ma Piotr.
- **Slajder na więcej niż 4 zdjęcia:** nie zmieniany. Każde zdjęcie to osobna ramka, a droga przesuwu jest stała, na 4. Natywnie do zrobienia jako osobny, dłuższy slajder dla prac z większą liczbą zdjęć (widoczność według liczby zdjęć); niesprawdzone. Czeka na decyzję Piotra.
- Zapisane w `lista-zdjec.md`; prac z jednym małym zdjęciem zostało 6 (bez ukrytych).

## 2026-12-29 - Little Flames (Płomyki): 3 zdjęcia w galerii - ✅ zrobione, nieopublikowane
- **Piotr:** dodać trzy zdjęcia i zapamiętać, że są do podmiany. Project page gallery `LQu8DwI5z` w `hi63Mr6_q`: dotychczasowe zdjęcie + 3 nowe = 4, więc na stronie pracy jest slajder i widać wszystkie. Reszta pól bez zmian.
- Zapisane w `lista-zdjec.md`; prac z jednym małym zdjęciem zostało 7 (bez ukrytych).

## 2026-12-29 - Leaves: 3 zdjęcia w galerii - ✅ zrobione, nieopublikowane
- **Piotr:** dodać trzy zdjęcia do Leaves i zapamiętać, że są do podmiany. Pole Project page gallery `LQu8DwI5z` w `gGrYOV1x9` było puste; teraz 3 zdjęcia, więc na stronie pracy jest zwykły rząd 3:2 (na telefonie jedno pod drugim). Reszta pól bez zmian.
- Zapisane w `lista-zdjec.md`; prac z jednym małym zdjęciem zostało 8 (bez ukrytych).

## 2026-12-29 - Animal: 4 zdjęcia w galerii + jedna lista zdjęć dla wszystkich prac - ✅ zrobione, nieopublikowane
- **Piotr:** dodać cztery zdjęcia do Animal, zapamiętać, że są słabej jakości i do podmiany, i prowadzić jedną listę zdjęć do podmiany, dodania i znalezienia dla wszystkich prac.
- **CMS:** Animal `yNUF1oKTo`, pole Project page gallery `LQu8DwI5z`, po dotychczasowym zdjęciu; razem 5, więc na stronie pracy działa slajder. Alty po angielsku. Reszta pól bez zmian.
- **Kolejność:** zdjęcie z czterema osobami jest ostatnie (piąte), bo slajder pokazuje 4 pierwsze, a zgody tych osób jeszcze nie ma. Sprawdzone w Preview (1192 px) i na zrzutach trzech breakpointów.
- **Lista:** `docs/lista-zdjec.md`; zastępuje rozproszone punkty w `backlog.md`.

## 2026-12-29 - About: Recognition w układzie Piotra + 4 poprawki (Figma) - 🟡 czeka na „tak” Piotra
- **Piotr** sam ułożył Recognition w `1182:2`: nagłówek i lista z lewej (kolumny 1-7), Planetnik z prawej. To jest kierunek, warianty A-I odpadają.
- **Kopia z poprawkami `1187:2`** (makieta `1182:2` bez zmian): Planetnik 308 px (było 148), od góry nagłówka do końca listy, na środku kolumny tekstu Biography, kreska 1,3 px bez zmian; lista 24 px pod nagłówkiem (było 49); rok 2018 raz; 140 px do stopki (było 575); pusta ramka pod stopką ucięta.
- Zrzut: `about-warianty-6-2026-12-29/recognition-przed-i-po.jpg`.
- **Kreska pod 2018** (pomysł Piotra: ma być widać, że obie ostatnie nagrody są z 2018): w `1187:2` pionowa rysowana kreska w kolorze roku, 1,3 px, od roku do poziomu drugiej nagrody (`1188:19`). Alternatywa z zakrętem do tekstu: `1188:2`. Polecana pionowa. Zrzut: `recognition-kreska-2018.png`.
- **Kropka na końcu kreski** (Piotr, zostaje kreska pionowa): `1189:2`, 7 px, w kolorze kreski (szarość roku, krycie 50 %, ustawione przez Piotra), na osi kreski, środek na środku liter drugiej nagrody. Kreska kończy się na kropce. Zrzut: `recognition-kropka-2018.png`.

## 2026-12-29 - About: Recognition bez zdjęć, warianty E-I (Figma) - odrzucone, Piotr ułożył sekcję sam
- **Piotr:** w Recognition żadnych zdjęć i bez łączenia z Biography (A i C odpadają). Do tego wariant, w którym obecna sekcja jest tylko lekko dopracowana.
- **E `1186:2`** wiersze z rysowanymi kreskami, blok wielkości zdjęcia Rain Dance. **F `1186:43`** nazwy 28 px na całą szerokość. **G `1186:61`** brzozy na linii ziemi, im starsza pozycja, tym wyższe drzewo. **H `1186:178`** schodki co dwie kolumny + Herd. **I `1186:210` (polecany)** obecny układ: nazwy w kolumnie 8, równo z tekstem Biography, lata w 7, rok 2018 raz, rysunek 200 px równo z dołem listy.
- Stoją pod wariantami A-D; makieta `1182:2` bez zmian. Zrzut: `about-warianty-6-2026-12-29/recognition-warianty-E-I.jpg`.

## 2026-12-29 - About: 4 warianty sekcji Recognition (Figma) - A i C odrzucone, dalej warianty E-I
- **Piotr:** Recognition nadal nie pasuje do sekcji nad nią. Warianty pokazane razem z Biography, na prawo od makiety `1182:2` (bez zmian).
- **A `1185:2` (polecany):** układ jak Media, lista z lewej, z prawej zdjęcie Herd w lesie 548 × 411 (Herd to praca z La Forêt Monumentale z listy). **B `1185:21`:** układ jak Biography, z lewej duży rysunek Planetnika. **C `1185:44`:** Recognition pod tekstem Biography, obok portretu, koniec równo z dołem zdjęcia. **D `1185:62`:** lata 48 px w czterech kolumnach.
- Siatka i odstępy bez zmian (140 między sekcjami, 119 od tekstu do zdjęcia). Zrzut: pliki projektu `about-warianty-6-2026-12-29/recognition-4-warianty.jpg`.

## 2026-12-29 - About: nagłówek zostaje „Recognition” - ✅ decyzja Piotra
- Piotr rozważał „Awards”. Zostaje „Recognition”, bo lista obejmuje nagrody, stypendia i konkurs, a „Awards” znaczy tylko nagrody (nie wiadomo też jeszcze, czy ENTRY to nagroda, czy stypendium).

## 2026-12-29 - About: propozycja Biography i Recognition `1182:2` (Figma) - 🟡 czeka na wybór Piotra
- **Piotr:** w kopii jego makiety zdjęcie w Biography do lewej krawędzi, Recognition dopasowane do layoutu. Kopia stoi na prawo od jego `1180:2` (bez zmian), elementy luzem.
- Portret x 40 (był 135), 548 × 685 bez zmian. Biography (nagłówek i tekst) od kolumny 8, x 707, szerokość 453 (5 kolumn): decyzja Piotra 29.12, świadomie o kolumnę w lewo od Materials (803), żeby odstęp od zdjęcia był taki sam jak w Materials, 119 px. Recognition ma układ Media: nagłówek i rysunek z lewej (rysunek na 134, jak śpiewacy), lata od 517 (lewa krawędź Rain Dance), nagrody od 612, każda w jednym wierszu.
- Strony zmieniają się na przemian: zdjęcie z lewej (Materials, Biography), nagłówek z lewej (Media, Recognition).
- Piotr w `1180:2` sam zmienił m.in. zdanie na „Work that examines the state of the biosphere and shared cohabitation.” i usunął rysunek tancerza.

## 2026-12-29 - About: kopia wariantu 6 z luźnymi elementami `1180:2` (Figma)
- **Piotr:** chce sam dowolnie przestawiać elementy, bez ramek i auto layoutu. Kopia stoi na prawo od `1146:1799`; oryginał bez zmian.
- Jedna ramka strony, w niej 64 luźne elementy z opisowymi nazwami. Każdy rysunek liniowy to jedna grupa. Piotr będzie ją zmieniał ręcznie, więc przed pracą nad About odczytać jej aktualny stan i zapytać, która makieta obowiązuje.

## 2026-12-29 - About: wysokości zdjęć w pełnych liczbach, wariant 6 na siatce `1146:1799` (Figma)
- **Piotr:** wysokości zdjęć bez ułamków, szerokości bez zmian, zdjęcia można przycinać.
- Ewa z dzikiem 716, pracownia 482, Herd 403, Rain Dance 428, portret 685, kadr wideo w stopce 373. Odstępy w pionie też całkowite. We Framerze nic nie zmienione.
- Odstęp pod portretem Ewy (do Recognition): 140 px (prośba Piotra, było 172). Nad portretem zostaje 160 px, tak jak ustawił Piotr (reguła z siatki mówi 140).

## 2026-12-29 - About: wariant 6 na siatce, kopia Piotra `1146:1799` (Figma) - 🟡 czeka na akceptację Piotra
- **Piotr:** Materials i Biography zrównać do jednej lewej krawędzi, Recognition dopasować do górnej części strony i ustawić równo z Media, a całość oprzeć na siatce z regułami, z jak najmniejszymi zmianami układu.
- Siatka jest ustawiona na ramce (12 kolumn, odstęp 24, boki 40). Reguły: `about-inspiracje.md` → „Siatka wariantu 6”. Stan sprzed poprawek: kopia obok.
- Materials x 803 (było 803), Biography 803 (było 773), Recognition 40, tak samo jak Media (oba były na 40). Nazwy nagród zaczynają się na 803, pod Biography; lista 22 px zamiast 24; dodany rysunek Planetnika pod nagłówkiem, jak śpiewacy w Media.
- Rain Dance wsunięty w margines (do 1160 zamiast 1200), pracownia 643 zamiast 696 px. We Framerze nic nie zmienione.

## 2026-12-29 - About: nowy wariant 6F „Spacer z marginesami” (Figma) - 🟡 czeka na wybór Piotra
- **Piotr:** w wariancie 6 podobają mu się bardzo różne rozmiary i wymiary zdjęć. Chce to zachować, ale z paddingami bocznymi, dopracowanymi odstępami i tekstami po lewej i prawej; Materials, Media, Biography i Recognition razem z tekstem zawsze po lewej.
- **Poprawka Piotra (ten sam dzień):** rozkład zdjęć ma być podobny jak w wariancie 6, bo ten mu się podobał.
- **6F `1164:2`** (osobna ramka; 6, 6E, 6C2 bez zmian): te same 5 zdjęć co w 6, w tej samej kolejności i prawie tych samych rozmiarach. Pracownia i Rain Dance wsunięte w marginesy 40 px, zdjęcie w The Artist wisi na linii intro (548 × 660). Materials i Biography stoją z lewej nad zdjęciem, Media obok.
- Po prawej teksty bez nagłówka: „Art that asks…” (36 px zamiast 48, nad Herd) i zdanie o muzyce i rzeźbie. Doszły podpisy Herd i Rain Dance. We Framerze nic nie zmienione.

## 2026-12-29 - About: sekcja „The Artist” dopasowana do reszty w 6E i 6C2 (Figma) - 🟡 czeka na wybór Piotra
- **Piotr:** druga sekcja nie pasuje do reszty strony pod nią, można ją zmienić.
- **6E `1156:2`:** zdjęcie wisi na linii ziemi z intro (osobnej kreski nie ma), po lewej tytuł „The Artist” i lead. Kadr 643 × 643 bez butów. **6C2 `1160:2`:** od tej samej linii zaczyna się pień; tytuł i lead z lewej, zdjęcie 453 × 566 z prawej.
- Intro skończone na linii ziemi: 704 → 663 px (znika 41 px pustego miejsca pod linią). Lead 28 px bez zmian treści, słowa ciemniejące przy scrollu da się zostawić. Dochodzi tytuł H2 „The Artist”.
- Podgląd ruchu 6C2 zaktualizowany (ten sam link). We Framerze nic nie zmienione.

## 2026-12-29 - About: więcej oddechu w 6E, dopracowana 6C2 i podgląd ruchu (Figma) - 🟡 czeka na wybór Piotra
- **Piotr o 6E:** rysunki liniowe za blisko linii, sekcje potrzebują oddechu i świadomej pustej przestrzeni (napisał „6N”, odczytane jako 6E). Zmienione w samej 6E `1156:2`: rysunek - linia 0 → 24 px, między sekcjami 140 → 200 px. Pod linią i pod tytułem 24 px bez zmian.
- **Piotr o 6C:** poprosił o dopracowany wariant; Recognition nie pasowało do reszty. Nowa ramka 6C2 `1160:2`, stara 6C bez zmian. Te same odstępy 24 / 200.
- **Animacje 6C2:** pomysły i lekcje kursu w `about-inspiracje.md`; podgląd: https://claude.ai/artifact/WgHyQUwGuhwX24qbjMMtp8. We Framerze nic nie zmienione.

## 2026-12-29 - About: wersja 6E, linia nad zdjęciem (prośba Piotra, Figma) - 🟡 czeka na wybór Piotra
- **Piotr:** na bazie 6B: kreska równo z górną krawędzią zdjęcia, tekst obok zdjęcia pod kreską (z prawej lub z lewej), tytuły do uznania Claude.
- **Zrobione:** `1156:2`, obok kopii 6B Piotra (`1146:900`, bez zmian). Jedna zasada: tytuł, tekst i rysunek trzymają się razem w kolumnie obok zdjęcia, na zmianę z prawej i z lewej; rysunek stoi na linii, tytuł i tekst są pod nią.
- **Piotr o 6B:** „super”, ale nagłówki pod obrazkami są kontrintuicyjne, bo nie wiadomo, do której części należą; wszystkie nad obrazkami i z lewej strony byłyby ciężkie.
- We Framerze nic nie zmienione.

## 2026-12-29 - About: Piotr poszedł w wariant 6, 4 jego wersje 6A-6D (Figma) - 🟡 czeka na wybór Piotra
- **Piotr:** elementy muszą trzymać boczne paddingi strony, sensowne odległości między sekcjami i wokół grafik liniowych, a rozmieszczenie ma organizować motyw layoutu. Druga sekcja nie musi być identyczna jak obecna, ale może.
- Opis, siatka i ID: `about-inspiracje.md` → „Wariant 6: wersje 6A-6D”. Druga sekcja została bez zmian. We Framerze nic nie zmienione.
- **Rekomendacja Claude:** 6B „Linia ziemi” (powtarza zasadę z intro).

## 2026-12-29 - About: 6 wariantów układu pod dwiema pierwszymi sekcjami (Figma) - 🟡 czeka na wybór Piotra
- **Prośba Piotra:** intro i sekcja z tekstem i zdjęciem bez zmian, pod spodem coś nowego w charakterze strony wybranego projektu; treść z Media / Themes / Materials, nowe zdjęcia i nowy tekst.
- Figma, strona About `822:2`, Desktop 1200. Opis, ID i zalety / wady: `about-inspiracje.md` → „6 wariantów 2026-12-29”. We Framerze nic nie zmienione.
- **Rekomendacja Claude:** wariant 1 (te same klocki co strona projektu, najmniej pracy przed 31.12). Ewentualnie z rzędem rysunków z wariantu 2.

## 2026-12-28 - Wystawa „Żywiciało” po angielsku nazywa się „Nourbody” (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Piotr:** „Nazwa żywiciało po angielsku zamień wszędzie na Nourbody”.
- **Zmienione w CMS Works, The All-Nourisher `HyQHTegat`:** opis (The exhibition “Nourbody” speaks about us…) i tytuł pierwszej pozycji Press `IdmqaTfjH`. Przeszukany cały ED Official (strony, komponenty, CMS, alty): więcej wystąpień nie ma.
- **Bez zmian:** link `rzezba-oronsko.pl/wystawy/zywicialo/`, tytuł artykułu Radia UWM FM i polska nazwa „Żywiciało” w polskich notatkach oraz w portfolio.
- **Cofnięcie:** w obu miejscach wpisać „Żywiciało”.

## 2026-12-28 - Dodane zdjęcia wybrane przez Piotra i ukryta praca Obsesja w CMS (Piotr) - NIEOPUBLIKOWANE
- **Piotr:** „c - dodaj, kłos - dodaj, pełzacze - dodaj, herd - dodaj, obsesja - dodaj ale nie robimy na razie tego na widocznej stronie”.
- **Na koniec Gallery `FWmJ_rvoi`:** Kłos DSC03288, Pełzacze 6, Herd fot. A. Aubry, Wszechkarmicielka fot. Kaja Tarłowska 2 i 6. Alty po angielsku, stare wpisy i kolejność bez zmian.
- **⚠ Przed publikacją / pokazaniem na stronie:** zgoda i podpis Kai Tarłowskiej do potwierdzenia u Ewy. Podpis A. Aubry przy Herd też (backlog, podpisy zdjęć).
- **Obsesja** `yaPJS5Fct` (slug `obsesja`, Order 27): **Draft** + Show on Works = Off, bez poprzedniej / następnej pracy; żadna inna praca do niej nie prowadzi. Okładka + 4 zdjęcia w Gallery (wybór okładki: Claude). Kategoria Sculpture, materiał „paper, yarn”, link do Dysku.
  Brakuje: rok (portfolio 2014, nazwy plików 2015), tytuł angielski, opis, wymiary, miejsce, podpis zdjęć, zdjęcia poziome i grafika. Żeby ją pokazać: uzupełnić, wyłączyć Draft, włączyć Show on Works, ustawić kolumny, Works no. oraz Previous / Next.
- **Sprawdzone w Preview (1200 px):** nie ma jej w Grid, List ani w Previous / Next przy Billboard; Locations i Home nie korzystają z listy prac CMS. Adresu `/2.-work/obsesja` nie sprawdzono, bo to wymaga publikacji (pozycje Draft nie wchodzą do publikacji).
- **Sprostowanie:** stare miniatury z Gallery na liście Work są ukryte na wszystkich breakpointach, więc obecnie Gallery nie widać nigdzie na stronie.
- **Niedodane:** dłoń „Do siebie” i „stwór 1” (grupa A), 2 podobne „Do siebie” (grupa B). Piotr o nich nie napisał.

## 2026-12-28 - Work (Grid): Herd, próba z początkiem `dziki1.MP4` zamiast dziki3 (Piotr) - 🟡 we Framerze, czeka na wybór Piotra, NIEOPUBLIKOWANE
- **Od 2026-12-29 film gra w pętli i nie zamienia się w zdjęcie** (wpis z 29.12). Opis przejścia na zdjęcie po filmie jest nieaktualny.
- Teraz w kafelku: sekundy 0-10 z `dziki1.MP4`, kadr pionowy 720 × 968, bez dźwięku, 0,76 MB. Dzik z boku; koniec tułowia i mały dzik poza kadrem. Mechanizm i strona pracy Herd bez zmian.
- **Powrót do dziki3** (wpis niżej): w CMS Herd wpisać z powrotem film `https://framerusercontent.com/assets/ZirpJXj9CC5vgEK57EP7YzcSMgs.mp4` (`i9vBMSApT`) i pierwszy kadr `https://framerusercontent.com/images/2PhRzGb20leRDuElKBoE2ZL7hk.jpg` (`OTMlk9dK7`, alt „Herd, close-up of the eye of a boar made of branches”).
- Zdanie Claude: dziki1 lepszy (dzik czytelny od pierwszej klatki, patrzy w tę samą stronę i ma podobne kolory co zdjęcie po filmie); dziki3 ma więcej ruchu, ale zaczyna się nieczytelnym zbliżeniem.
- Sprawdzone w Preview (Chrome) na 1200, 810, 600 i 390. Safari i prawdziwy telefon nie.

## 2026-12-28 - Work (Grid): Herd najpierw gra film, potem zostaje zdjęcie (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Od 2026-12-29 film gra w pętli i nie zamienia się w zdjęcie** (wpis z 29.12). Opis przejścia na zdjęcie po filmie jest nieaktualny.
- Ten sam mechanizm co The All-Nourisher (wpis niżej); wypełnione tylko pola CMS `i9vBMSApT` i `OTMlk9dK7` w Herd. Komponent bez zmian.
- Plik Piotra `dziki3 zbliżenie.MP4` (27,8 s, 269 MB) → fragment 6-17 s (**11 s**, od zbliżenia na oko do całej głowy dzika), pionowy kadr 720 × 968 jak zdjęcie okładki, 25 kl./s, bez dźwięku, **0,85 MB**. Kadr przesuwa się lekko za dzikiem. Wybór fragmentu przez Claude, do oceny Piotra.
- Zmiana okładki Herd na inne proporcje = film będzie przycięty, wtedy przygotować nowy kadr.
- Jasne niebo filmu zlewa się z białym tłem strony; na brzegu kafelka widać wtedy cienką, jasnoszarą linię.
- Sprawdzone w Preview (Chrome) na 1200, 810, 600 i 390: film, potem zdjęcie. All-Nourisher dalej działa. Safari i prawdziwy telefon nie.

## 2026-12-28 - Zdjęcia z folderu wetransfer/images porównane z CMS, 12 dopisanych do starego pola Gallery (Piotr) - NIEOPUBLIKOWANE
- **Prośba:** sprawdzić, czy wszystkie zdjęcia z folderu na komputerze Piotra (78) są w CMS Works przy swoich pracach, bez duplikatów pod inną nazwą lub w innym kadrze.
- **Wynik:** 52 już są (także inny kadr, rozmiar lub kolor), 12 dodanych, 9 czeka na decyzję Piotra, 5 z pracy Obsesja, której w CMS nie ma.
- **Dodane na koniec Gallery `FWmJ_rvoi`:** Do siebie 9 (warstwy 1, 2, 3 i profil twarzy), Państwo Gąbczakowie 1 (dłoń), Wszechkarmicielka 1 (cała maciora, pion), Rzeźby kameralne 1 (płaskorzeźba z przodu). Alty po angielsku. Okładki, kolejność i pozostałe pola bez zmian.
- **Nie widać ich na stronie:** Gallery nie jest dziś nigdzie wyświetlana (miniatury na liście Work są ukryte, patrz wpis wyżej). Strona pracy bierze zdjęcia z Photo 1, Photo 2 i Project page gallery `LQu8DwI5z` (przy 4+ slajder pokazuje tylko 4 pierwsze, kadr 3:2).
- **Niedodane, zdjęte 09.12 na prośbę Piotra:** Do siebie dłoń, Pełzacze 6, Herd fot. A. Aubry, Kłos DSC03288, Słoneczny Stwór „stwór 1”. Pliki są w zasobach Framera (nazwy: wpis z 09.12).
- **Niedodane, bardzo podobne do dodanych:** Do siebie „2warstwa…rzeźba” i „3warstwa…całość” (to osobne ujęcia, nie kadry tego samego zdjęcia).
- **Niedodane, zgoda:** Wszechkarmicielka, fot. Kaja Tarłowska 2 i 6.
- **Powtórki, które już były w CMS (nieusuwane):** Rzeźby kameralne, bogini od strony głowy dwa razy (`kO6QeKt4`, `UaR431MJ`); Słoneczny Stwór, to samo ujęcie w dwóch kadrach (`32Ajszwd` w Gallery, `phAlVVob` w Photo 1) oraz `upB90nOT` jako Photo 2 i w galerii strony pracy. Państwo Gąbczakowie: `I85fr5xi` w Gallery leży na boku. Bogini od tyłu jest tylko jako mały plik 598 × 413 (w folderze jest 2400 × 1600).
- **Sprawdzone:** porównanie punktów obrazu (SIFT, też odbicia) i obejrzenie wszystkich zdjęć; po zapisie liczby zdjęć, brak powtórzeń, stare wpisy bez zmian. Podgląd: pliki projektu, `ewa-dabrowska/zdjecia-cms/zdjecia-do-decyzji.jpg`.

## 2026-12-28 - Strona pracy Herd: wideo zamiast drugiego szerokiego zdjęcia (Piotr) - we Framerze, NIEOPUBLIKOWANE
- Plik Piotra `dziki1.MP4` (1920 × 1080, 50 kl./s, 30 s, 269 MB) zmniejszony do 1600 × 900, 25 kl./s, bez dźwięku, **5,0 MB** (limit transferu). Oryginał na komputerze Piotra nieruszony.
- **Natywnie, z CMS:** nowe pola Works „Photo 2 video”, „Photo 2 video first frame”, „Photo 2 video description”. Pole wideo wypełnione = wideo zamiast zdjęcia 2; puste = zdjęcie jak dotąd. Wypełnione tylko w Herd. Powrót do zdjęcia: wyczyścić pole wideo (Photo 2 w Herd zostało w CMS).
- **Przyjęte przez Claude, do oceny Piotra:** gra samo, w pętli, bez dźwięku i przycisków; bez paralaksy (obcinałaby pysk dzika); tablet 16:9 zamiast 3:2, żeby było widać oba dziki. Telefon 5:4 jak zdjęcia, kadr przesunięty w lewo na dużego dzika, mały wychodzi poza kadr.
- Pętla ma widoczny przeskok (kamera na końcu stoi inaczej niż na początku).
- Obejrzane w Preview: gra na 1200, 810 (tylko górny pas wideo) i 390 px. Inna praca (zdjęcie 2) na canvasie w 3 szerokościach bez zmian. Prawdziwy telefon i Safari nie.

## 2026-12-28 - Work (Grid): The All-Nourisher najpierw gra film poklatkowy, potem zostaje zdjęcie (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- **Od 2026-12-29 film gra w pętli i nie zamienia się w zdjęcie** (wpis z 29.12). Opis przejścia na zdjęcie po filmie jest nieaktualny.
- Film ze stopki (ten sam plik, 13 s, 1,26 MB) gra raz, bez dźwięku, gdy połowa kafelka jest na ekranie. Po prawdziwym końcu filmu (zdarzenie onEnd komponentu Video, nie ustawiony czas) zdjęcie wyłania się w 0,6 s. Powtórka dopiero po ponownym wejściu na stronę. Bez kodu.
- **Komponent work-image-reveal `mgqTauKA6`:** warstwa `FXeLch8X3` (film `U4Fd5Xrt6`, Fit cover, pointer events none) w `zI81K29yG`; warianty Static `lGKF24aRz` → „Video 1: start” `KJi40TZx_` → „Video 2: gra” `zAEnZBKqX` (onPlay) → „Video 3: koniec, zdjęcie” `IVWTj1MoR` (onEnd). Zmienne Video `XlqdPVmz4` i pierwszy kadr `GIQ5HdH0L`.
- **Zabezpieczenie:** jeśli film nie ruszy w 4 s (np. iPhone w trybie oszczędzania energii), kafelek sam przechodzi na zdjęcie.
- **CMS Works:** pola „Grid video (plays once, then cover)” `i9vBMSApT` i „Grid video first frame” `OTMlk9dK7`. Inna praca z filmem = wypełnić oba pola; puste = zwykłe zdjęcie. Zmiana filmu = zmień też pierwszy kadr.
- 4 instancje w kolumnach Work: Scroll Variant onInView (próg 0,5, bez powtórki) Static → Video 1. Nie usuwać, uruchamia film.
- Film ma proporcje 3:2, więc boki są lekko przycięte do kadru zdjęcia. Widok List i stopka bez zmian.
- Sprawdzone w Preview (Chrome) na 1200, 810, 600 i 390. Zabezpieczenia i Safari / iPhone nie sprawdzono.
- **Transfer:** w grudniu ten plik zużył 1,88 GB z 5 GB. Stopka używa tego samego pliku, więc przeglądarka zwykle nie pobiera go drugi raz.

## 2026-12-28 - Home, Practice: świnka po obrocie głowy macha ogonkiem (Piotr)
- Trzy machnięcia (2,1-3,7 s cyklu 6 s), gdy świnka patrzy na widza; potem głowa wraca do profilu. Do 38 stopni na zewnątrz i tylko 8 w stronę tułowia, żeby ogonek nie wchodził w kontur. Reszta ruchu bez zmian.
- Ogonek jest osobną ścieżką w SVG (`TAIL`, `WAG` w `tools/ruch-home/generate.mjs`). Wgrane w `ylZjdNRp7` na 3 szerokościach i w kopii `GpyEXcoqz` na „grafiki”. Nieopublikowane.

## 2026-12-28 - Home, Practice: ślimak rysuje się raz przy scrollu i potem się kołysze, uszy głowy olmeckiej się obracają (Piotr)
- **Ślimak:** nowy komponent „Practice Snail” `gssVUZztv` zamiast warstwy `mARQUQmlg` (usunięta). Warianty: Drawn `xAavMoiL7`, Hidden `a9ZFnsKG6`, Drawn phone `vm3wMcqqA` (grubsza kreska).
  Na Home instancja `CQOr8PBBg` w `qFg0hhhyh`, Scroll Variant onInView (próg 0, bez powtórki) Hidden -> Drawn; telefon: Hidden -> Drawn phone. Bez kodu.
  W wariancie Hidden rysunku nie ma, więc zegar animacji w SVG rusza dopiero przy wjeździe na ekran. Sprawdzone w kodzie Framera na opublikowanej stronie i na próbie w Chromium, nie w Preview.
- Rysowanie raz: 0,4-4,2 s. Potem bez końca kołyszą się różki i ogon (6-8 stopni, cykl 5 s z krótką pauzą), muszla stoi. Ruch wybrał Claude. Wartości: `SNAIL`, `sway` w `tools/ruch-home/generate.mjs`.
- **Uwaga:** zrzut z Framera łapie początek rysowania, więc ślimaka na nim nie widać. To nie błąd. Kopia na „grafiki”: `aBBoMrC_H`.
- **Głowa olmecka:** przy obrocie lewe ucho zwęża się o połowę, prawe poszerza o ok. 1/3 (`earL`, `earR`). Czasy bez zmian. Zmieniać osobno na Desktop, Tablet, Phone i w kopii `SdPq97hFE`.
- Nieopublikowane.

## 2026-12-28 - Home, Practice: ślimak rysuje się kreska po kresce, głowa olmecka lekko się obraca (Piotr)
- **Ślimak** (`mARQUQmlg`, Drawing & Stop-Motion) nie miał wcześniej animacji. Piotr poprosił o ruch; Claude wybrał rysowanie, bo Piotr mówił wcześniej, że ślimak ma być czytelny jako coś rysowanego (wariant H).
  Cykl 8 s: cały rysunek, 0,5 s znika, 3,8 s rysuje się od nowa (muszla, łuki w środku, kolce, ogon), potem 3,6 s stoi cały. Kształt i grubość linii bez zmian.
  Nowa kopia na „grafiki”: `aBBoMrC_H` (svg `eBxG6ZoiF`). Generator: `snail`, czasy w tablicy `SNAIL`.
- **Głowa olmecka** (`nqnrtfiS9`, kopia `SdPq97hFE`): za spojrzeniem w lewo głowa lekko obraca się w lewo (ok. 8 stopni, 0,6 s), zostaje tak ok. 1,1 s i wraca. Podstawa stoi.
  Cykl 6,5 s (było 6), oczy zamknięte 2,3 s. Wartości: `ANGLE`, `frames3`, `BLINK`. Zastępuje „Głowa się nie rusza” z wpisu niżej.
- Wgrane osobno na Desktop, Tablet i Phone. Sprawdzone w Chromium w czasie rzeczywistym, nie w Preview. Nieopublikowane.

## 2026-12-28 - Stopka na telefonie: nowa ikona Facebooka (Piotr) - ✅ we Framerze, NIEOPUBLIKOWANE
- Ikona z obrazka Piotra przerysowana do SVG (`content/ikony/facebook-stopka.svg`, siatka 24): kwadrat z obrysem, pełne „f” z prawej, sięga dolnej krawędzi.
- Podmieniona tylko maska w `vLnP2vZwM` (szablon Navi-Footer, widoczne na telefonie, ≤ 809 px). Ramka 20 × 20 px, zewnętrzny wymiar kwadratu (20,6 / 24), kolor (Text Black) i aria-label bez zmian. Linku i hovera nie miała i nie ma.
- „Mniejsza stopka” = stopka na telefonie: tylko tam jest ikona, na komputerze i tablecie jest napis „Facebook”.
- Ikona Facebooka w hero na Home (`B3rx02Stn`) i jej kopia na stronie „Buttony” zostały stare. Instagram bez zmian (narożniki kwadratu ma trochę bardziej zaokrąglone).
- Powrót: poprzednia maska `GMZG2EYOvIIlZFCARfTi6M0KJE.svg`.
- Sprawdzone na zrzucie z Framera; Preview niesprawdzone.

## 2026-12-28 - Stopka: hover „Back to Top”: strzałka rusza w górę - ✅ wybór Piotra, wdrożone, NIEOPUBLIKOWANE
- Ruch jak w Explore Works: grot 4 px w górę, ogonek skraca się o tyle samo, 0,35 s, krzywa 0.22, 1, 0.36, 1. Kolor bez zmian (Text Black).
- Komponent **„Back to Top (hover)” `ymgrea87s`** (Assets → Components → Buttony): Default `aEZqJ0_tR`, hover `UhxLv_1Nk`, zmienne Label i Link. W stopce Navi-Footer instancja `O6Jgony5u` zamiast ramki `axbVNZODY` (usunięta); link dalej ze zmiennej szablonu Back to top link. Płynne przewijanie jest w komponencie.
- Strzałka to osobne SVG: grot `l2Yb9Fz1K` i linia `VWNgcFS3Y` w masce `aBgcKkF53`. Maska ma przycinać (nie wyłączać). Na telefonie przycisk nadal ukryty.
- Tablica Design „Buttony”: żywa instancja zamiast kopii.
- Sprawdzone w Preview (komputer, About): hover, powrót i kliknięcie, które przewija na górę. Tablet tylko na zrzutach.
- Odrzucone: B kreska pod napisem, C strzałka przelatuje. Podgląd: https://claude.ai/artifact/HnXcdXwRM797fnaLKTsFHu.

## 2026-12-28 - Home, Practice: głowa olmecka patrzy w lewo i krócej ma zamknięte oczy (Piotr)
- Oczy zamknięte 2,2 s (było 3,4 s), otwarte razem z ruchem powiek 3,8 s (było 2,6 s). Cały cykl dalej 6 s, pierwsze otwarcie dalej 4,6 s po starcie.
- Po otwarciu 0,5 s patrzy prosto, potem źrenice idą w lewo (lewa strona ekranu) i zostają tam 1 s, wracają na środek i oczy się zamykają. Głowa się nie rusza.
- Wartości: `LIDS`, `BLINK`, `step(...)` w `tools/ruch-home/generate.mjs`. Wgrane w `nqnrtfiS9` na 3 szerokościach i w kopii `SdPq97hFE` na „grafiki”. Nieopublikowane.

## 2026-12-28 - Home, Practice: świnka częściej rusza głową (Piotr)
- Zwrot głowy co 6 s zamiast co 12 s, więc przerwa między ruchami to 2,9 s (było 8,9 s). Głowa rusza się teraz przy każdym uniesieniu tułowia (było co drugie).
- Tempo i zakres ruchu bez zmian. Od wpisu wyżej (spojrzenie w lewo) zwrot częściowo nakłada się na otwarte oczy głowy olmeckiej (też co 6 s).
- Wartość: `LONG` w `tools/ruch-home/generate.mjs`. Wgrane na 3 szerokościach i w kopii na „grafiki” (`GpyEXcoqz`). Nieopublikowane.

## 2026-12-28 - Przejścia między stronami: najpierw znika stara strona, potem pojawiają się rysunki - ✅ decyzja Piotra („tak jest dobrze”), NIEOPUBLIKOWANE
- **Prośba:** łagodniejsza zmiana stron; dotąd rysunki dwóch stron (Ewa i lew) przez chwilę nakładały się na siebie.
- **Jest:** Page Effect na Home (Desktop `WQLkyLRf1`, All Pages): tylko Enter, opacity 0, **0,3 s**, delay 0, krzywa 0.27, 0, 0.51, 1.
  Do tego nowy efekt Appear (on mount, opacity 0, **0,6 s, delay 0,3 s**, krzywa 0.44, 0, 0.56, 1) na ramkach rysunków: Work `DBzEnhWhR` (komputer, tablet) i `eC6DtYEe1` (telefony), About `tlQJg0rqY`. Linia ziemi bez efektu, więc stoi w miejscu.
- **Powrót do poprzedniego:** Page Effect Enter opacity 0, **0,2 s**, delay 0, ta sama krzywa, bez Exit; usunąć Appear z trzech ramek powyżej (wcześniej go nie miały).
- **Dlaczego bez Exit:** Page Effect obejmuje całą stronę razem z paskiem nawigacji. Exit + opóźniony Enter wygasiłby też pasek. Przy samym Enter stara strona leży pod spodem, a pasek jest na obu w tym samym miejscu, więc stoi (zmierzone klatka po klatce na nagraniu Piotra, ten sam mechanizm). Nie dodawać Exit.
- **Skutek uboczny:** rysunki pojawiają się tak samo przy pierwszym wejściu i odświeżeniu strony.
- Napisy w intro (delay 0,2 / 0,28 s) i Home bez zmian; strony prac mają tylko nowy czas Page Effect.
- Sprawdzone w Preview (tablet, Chrome): kolejność na próbie zwolnionej 8 razy (Work, About), a w docelowym tempie stan końcowy Home → Work → About. Samej płynności w docelowym tempie, telefonu, komputera i Safari nie oglądano w ruchu.

## 2026-12-28 - Home, Hero: link „Explore Works” działa (prośba Piotra), hover: wydłuża się strzałka
- **Link do Work był ustawiony, ale nie dało się w niego kliknąć:** przezroczysta ramka zdjęcia `pGkiHBdZx` „photo wrapper” leży nad napisem i łapała kliknięcia i hover. Ustawione na niej **Pointer events: none** (3 szerokości), wygląd bez zmian. Nie przywracać auto.
- Sprawdzone na opublikowanej stronie w oknie 1024 px: przed zmianą kursor trafia w „photo wrapper”, po wyłączeniu w tej ramce trafia w link. We Framerze na canvasie; Preview nie. Strzałka sama nie jest klikalna. Nieopublikowane.
- **Hover, pierwszy wybór Piotra (zastąpiony tego samego dnia, niżej):** A „Strzałka rusza do przodu”, cała strzałka jechała 6 px w prawo i 2 px w górę (z trzech: https://claude.ai/artifact/FDroyuk3hRBwukDTWqPYgB).
- **Wdrożone:** komponent „Link ze strzałką (hover)” `wci2F3QUS` (Default `oAi0P23FG`, hover `sHfP0nQS_`, zmienne Label i Link), na Home instancja `Fbcd_RtFK` w `SFF_NibSK`, z tą samą animacją wejścia. Cały przycisk ze strzałką jest klikalny (przezroczyste „pole klikania”).
- Szary strzałki = biały SVG z kryciem 0,74 (daje 196 na tle Night), żeby rozjaśniał się płynnie. Na tablecie strzałka jest 7 px, a na telefonie 5 px bliżej napisu niż wcześniej, bo położenie jest teraz w komponencie (zakładka 14 px jak na komputerze).
- **Hover - ✅ Piotr wybrał „Wydłuża się strzałka” (jego pomysł, 28.12), wdrożone:** koniec ogonka stoi, grot jedzie do przodu, linia wydłuża się za nim. Piotr: „Może skróć odrobinę wydłużenie”, więc z 8 px (jak w podglądzie https://claude.ai/artifact/7eFtDNkPbQuZHBVvFG9rJf) na ok. 6 px, potem ok. 5 (niżej, ruch po okręgu). Jaśnienie do bieli i 0,35 s bez zmian.
- **Ogonek skraca się na hover (prośba Piotra, 28.12):** koniec ogonka cofa się w prawo o ok. 6 px (kolejne prośby: 3, +2, +1), równo z ruchem grotu. Strzałka na hover ma więc prawie tę samą długość co w spoczynku. Wcześniej stał w miejscu.
- **Ruch po okręgu (prośba Piotra, 28.12: „jakby ogonek strzałki szedł po jakimś niewidocznym okręgu”):** linia strzałki to prawie idealny łuk (promień ok. 56 px, środek w układzie strzałki 0.32, −45.53, odchyłka do 0,12 px). Czubek grotu jedzie teraz po tym łuku o 5°: 3,9 px w prawo i 2,9 w górę (było 5 i 3, schodził z łuku o 0,6 px). Grot obraca się przy tym o −5°, a dorysowany odcinek linii jest łukiem, nie prostą.
- **Budowa bez kodu:** `lcxjbJWuf` „grot” (24 × 17; right −19 → −23, top 7 → 5, rotation 0 → −5), `h0nT_Il5Z` „linia (maska)” z Overflow: Clip (szerokość 30, right −16 → −23; jej lewa krawędź ucina ogonek), w niej `LORRsEgmV` „linia” (left −8 → −15), z dorysowanym łukiem do (33.359, −0.243). Framer zaokrągla pozycje do całych px, dlatego ramka grotu ma taki rozmiar: przy obrocie wokół jej środka całe px trafiają w łuk. Nie zmieniać jej rozmiaru bez przeliczenia.
- `rotation` jest tu tylko w stanie hover, bo to ruch. W spoczynku kształt bez obrotu, zgodnie z zasadą Piotra.
- Skrócenie ogonka: maska na hover jedzie dalej w prawo (`right`), a `left` linii o tyle samo w lewo; węziej niż 30 px się nie da, bo utnie ogonek w spoczynku.
- Sprawdzone: wygenerowany kod komponentu uruchomiony w Chromium (atrapa biblioteki Framera, prawdziwe framer-motion): linia się nie przesuwa, czubek grotu trzyma się łuku. Canvas D / T / P w spoczynku bez zmian. Preview Framera nie.
- Do decyzji Piotra: na tablecie (810) zdjęcie zasłania „&” i „Explore” (na canvasie; „photo wrapper” leży nad napisami). Nieruszane.
- Dawne warstwy `eBvZBRowr` i `W74JUWfVp` **ukryte, nie usunięte**. Powrót: pokazać je, ukryć `Fbcd_RtFK`.
- Wariantu pressed nie ma.
- ⚠ Adresy stron we Framerze to teraz `/2.-work`, `/2.-work/:slug` i `/3.-about` (było `/work`, `/about`). Nie wiadomo, kto zmienił. Nic nie ruszane; wyjaśnić z Piotrem przed publikacją.

## 2026-12-28 - Home, Hero: ikony social w jednej linii z „Contact” na każdej szerokości desktop (Piotr)
- Punkt odniesienia: prawa krawędź linku „Contact” w nawigacji (nawigacja bez zmian).
- Powód błędu: `bottom elements` (`jmG4wNrd5`) miał max width 1520 px, a nawigacja 1600 px, więc od 1600 px szerokości okna ikony zostawały w lewo.
  Max width usunięty (szerokość ogranicza sam Hero, 1680 px).
- Desktop: `right` 43 px zamiast 40 (rząd nawigacji ma 4 px paddingu, ikona ok. 1 px pustego brzegu). Strzałka po lewej, tablet i telefon bez zmian.
- Sprawdzone w Preview: 1200, 1645, 1920, 2560 px. Nieopublikowane.

## 2026-12-28 - Home, Sound: kreski korpusu śpiewaków ok. 10% dłuższe w dół (Piotr)
- Końce wszystkich kresek 3,5 j. niżej (ok. 4 px na komputerze i tablecie, 3 px na telefonie). Głowy, usta, szerokość ciał i grubość linii bez zmian.
- Obrót 0,24 -> 0,217 (`ROT`), żeby przy dłuższych kreskach końce rozchylały się tak samo szeroko jak przedtem.
- Telefon: cały rysunek 3 px wyżej (dolny padding `sDQSi1P2m` 6 -> 9), bo przy pełnym rozchyleniu kreski prawie dotykały linii wiersza.
- Tablet ma własny SVG śpiewaków (`pQ60RKsXodGTycSu2L`), nie dziedziczy z Desktopu: zmieniać osobno. Kopia na „grafiki” (`tEBWecwoh`) zaktualizowana. Nieopublikowane.

## 2026-12-28 - Home, Practice: poprawiona świnka - ✅ Piotr wybrał B (3 rzędy równych, szerszych falek)
- **Wdrożone** na 3 szerokościach (`ylZjdNRp7`, telefon ma własny SVG `lMfzssFrBylZjdNRp7`) i w kopii na „grafiki” (`GpyEXcoqz`). Ruch, grubość linii i krycie 50% bez zmian. Nieopublikowane.
- **Wzór:** mała świnka w intro na Work (`kp_KWRP8Q`, grupa „Dzik mały” `aw61uUq3Y`, 91 px): ucho kończy się na konturze, 7 kresek szczeciny,
  3 rzędy fal (6 + 10 + 7). Duża (150 px): 9 kresek, 4 rzędy (9 + 11 + 10 + 10). 14.12 obie miały po 24 ścieżki, dziś mała ma 20, duża 23.
- Świnka na Home (100 px) ma gęstość dużej, 10 kresek (pierwsza wchodzi w ucho), a ucho wchodzi w ciało.
- **Propozycje:** A = układ małej świnki 1:1; B = 3 rzędy z równymi, szerszymi falkami (6 + 8 + 7), polecana. W obu szczecina zaczyna się na konturze,
  a kreski na nogach dochodzą do boków. Uszy w ruchu: we wszystkich 120 klatkach na konturze (odstęp do 0,01 j.; obecnie do 1,95 j.).
- Pliki: `tools/ruch-home/generate.mjs` tworzy `boar-*` (B, na stronie), `propozycja-boar-wzor-*` (A, odrzucona) i `stary-boar-*` (poprzednia).

## 2026-12-28 - Home, Sound: głowy śpiewaków 10% większe (Piotr)
- Głowy, oczy i usta, skalowane od dołu głowy, więc szyja dalej łączy się z ciałem. Ciała, grubość linii i ruch bez zmian.
- Usta to osobne warstwy: ramki 6,6% x 12,1% (było 6 x 11), wyżej o ok. 0,75 p.p.; kreska ust 0,704, telefon 0,806 (na ekranie ta sama grubość).
- Kopia na „grafiki” (`CUKZVg3na`) zaktualizowana. „Singers from Cered” na Work bez zmian. Nieopublikowane.

## 2026-12-28 - Home, Practice: kontur rysunków 1 px (komputer, tablet) i 0,8 px (telefon) (Piotr)
- Było 1,25 / 1,25 / ok. 1,06 px faktycznej grubości na ekranie. Linie wewnętrzne pocienione w tej samej proporcji.
  Najcieńsze są kreski w ciałach śpiewaczek: ok. 0,78 px, telefon 0,63 px.
- Wartości `stroke-width` w SVG różnią się, bo każdy rysunek ma inną skalę (są w `tools/ruch-home/generate.mjs`; ślimak `mARQUQmlg`
  0,946 / 0,871, telefon 0,976 / 0,9; usta śpiewaczek 0,774, telefon 0,887).
- Kopie ruchu na „grafiki” (śpiewaczki, dzik, głowa) też pocienione. Oryginały bez zmian. Opacity 50% i animacje bez zmian. Nieopublikowane.

## 2026-12-28 - Home, Practice: rysunki opacity 50% zamiast 70% (Piotr)
- Wszystkie cztery rysunki na 3 szerokościach. Nieopublikowane.

## 2026-12-28 - Home, About: odstęp między zdjęciem a „Practice” 160 / 160 / 120 px (Piotr)
- `photo-block` (`c6JZzpI9i`): gap 160 na komputerze i tablecie, 120 na telefonie (było 140 / 80 / 80).
- Telefon: ramka zdjęcia miała stałe 300 px, więc nad i pod zdjęciem było po ok. 31 px pustego miejsca. Teraz wysokość „fit image”,
  a gap w `About-wrapper` 47 zamiast 16, żeby odległość cytatu od zdjęcia się nie zmieniła. Nieopublikowane.

## 2026-12-28 - Work: dwa breakpointy na telefon, Mobile large i Mobile small (prośba Piotra) - ✅
- **Prośba:** strona ma wyglądać tak samo na obu, poza sekcją Locations, która na Mobile large ma być zbudowana jak na tablecie. Powód: przy ok. 804 px kafelki były za długie, a rysunek wychodził za krawędź.
- **Granica 500 px** (wybór Claude): układ telefonowy jest dobry do ok. 480 px, przy 520 lew dochodzi do górnej krawędzi. Mobile small = dawny Phone `oDR5W1m24` (do 499), Mobile large = nowy `iAPKsH3K5` (500-809), kopia ustawień telefonu.
- **Odstępstwa od tabletu w Locations:** kafelki stałe 368 px zamiast 76 % kolumny (przy wąskich ekranach przycisk wchodził na rysunek); nagłówek na warstwie nad kafelkami jak na telefonie (przy 500-650 px kafelek przejeżdżał po tytule). Kafelek znika więc miękko pod nagłówkiem na całym Mobile large.
- Sprawdzone w Preview: 438, 500, 520, 650, 804 px i telefon poziomo 740 × 390 (cały kafelek nie mieści się tam naraz, tytuł nie wchodzi pod nawigację). Tabletu nie zmieniano.
- Nieopublikowane.

## 2026-12-28 - Assets: nieużywane style tekstu (prośba Piotra) - ✅ wszystkie 10 używane, usunięte tylko resztki
- Sprawdzone użycie wszystkich 10 stylów tekstu w całym ED Official (strony, szablon, komponenty z wariantami, 3 szerokości, CMS, kod): każdy jest w widocznym tekście na stronach docelowych, a nie tylko na roboczej 4, w archiwum czy na „Buttony”. Żaden styl nie został usunięty.
- Najrzadsze: Serif XS (tylko opis na stronie pracy, `/work/:slug` i robocza 4), Serif XXL (tylko hasło na Home), Sans Medium (tylko Work).
- Usunięty pusty wpis po Serif Statement (`entity-ref-rUQ4NsN7M`) w folderze Assets „fonty robocze”. Puste wpisy po trzech usuniętych szablonach (`gPOasLPSY`, `N8_0UP9CT`, `mpHE4oUxu`) zostały.
- Usunięte też 35 wpisów bez nazwy w Assets: resztki tabletowych i telefonowych rozmiarów po stylach usuniętych dawniej (style główne już nie istniały, nic ich nie używało). Same dane tych rozmiarów zostają ukryte w projekcie, Framer nie pozwala ich usunąć przez API („A text style breakpoint cannot be removed on its own”); nie próbować ponownie. Po zmianie: 1258 przypisań stylu w tekstach, wszystkie poprawne; 10 stylów bez zmian; Home i strona pracy obejrzane na 3 szerokościach. Nieopublikowane.
  - Zapis (ID stylu głównego: rozmiary px): `IEICTtYkw` 92 / 56, 110% · `tLQzcbNsH` 16, 140% · `kcoxwaSwM` 16 / 16, 100%, 0.02em · `aeeNpzBDf` 40 / 32 · `XuT79LtD0` 12 / 11 · `B1A7GIm58` 28 / 24 · `LGS6bhelZ` 15 / 14 · `fl31KKH4U` 14 / 14 · `YBxvviJTj` 12 / 11 · `OKDL7wDij` 46 / 32 · `dLjCxsBfF` 15 / 15 · `U4oNHXQUs` 15 / 14 · `geEDsquVL` 15 / 14, 140% · `gkI_aML8x` 15 / 14, 140% · `ZqAUi0g_P` 20 / 18, 130% · `QpbxdT3t6` 14 / 14, 140% · `N0e6F5vrK` 36 / 32 · `Gb6x2WXFS` 28 / 28.
- Folder „fonty robocze” w Assets jest teraz pusty, został.
- Style linków, nic nie zmienione: „Sans Link Underline” `HRmu0PwHt` jest tylko na „Buttony”, „Back Link” `d0WMtOXWj` tylko na „Buttony” i w archiwum `/work-archive`.

## 2026-12-28 - Home, Practice: poprawki ruchu po obejrzeniu w podglądzie (Piotr)
- Dzik: nogi stoją nieruchomo (kopytka, boki, kreski na nogach), unosi się tylko tułów, 3 j. zamiast 5. Zwrot głowy bez zmian.
- Głowa olmecka: oczy co 6 s (pierwszy raz 4,6 s po załadowaniu), otwarte szerzej, 2,7 s razem z ruchem. Poprzednio co 12 s,
  pierwszy raz po 7 s, i Piotr tego nie zauważył. Pętla działa (sprawdzona w Chromium). Nie nakłada się na zwrot głowy dzika.
- Śpiewaczki: usta ok. 40% wolniej (0,92 / 1,17 / 1,03 s w jedną stronę zamiast 0,55 / 0,7 / 0,62), ciała bez zmian.
- Śpiewaczki: kreski wewnątrz ciał 15% cieńsze (0,823; telefon 0,998). Zewnętrzne linie i głowy bez zmian.
- Nieopublikowane.

## 2026-12-28 - Home, Practice: dzik zwraca głowę do widza, głowa olmecka uchyla oczy (Piotr)
- Dzik (`ylZjdNRp7`): cykl 12 s, przy co drugim uniesieniu głowa obraca się w 0,6 s w stronę widza (ryj okrągły z dziurkami,
  drugie oko, drugie ucho), zostaje ok. 2 s i wraca do profilu. Grubość linii i ruch góra-dół bez zmian.
- Głowa olmecka (`nqnrtfiS9`): cykl 12 s, oczy uchylają się w 7,2-8,1 s i zamykają w 9,6-10,5 s, czyli nie w chwili zwrotu dzika.
  W spoczynku rysunek identyczny jak wcześniej (porównany piksel w piksel w Chromium).
- Animacja w samym SVG, bez kodu. Telefon ma osobne SVG (grubsze linie): przy zmianie poprawiać też `lMfzssFrB…`.
  Generator: `tools/ruch-home/generate.mjs`. Kopie na „grafiki”: `XdNpCODrt` (dzik), `kmPd3qxKY` (głowa).
- Nieopublikowane. Do obejrzenia w podglądzie Framera i w Safari.

### 2026-12-29 - Press: podkreślenie ze stylu tekstowego i ikona przy pierwszej linijce (ED Official, nieopublikowane)
- **Piotr:** podkreślenie ma iść ze stylu tekstowego, pod każdą linijką i bliżej liter. Ikona ma stać na wysokości pierwszej linijki tytułu (zastępuje „na środku” z wpisu niżej).
- Komponent „Link z ikoną (Press)” `qlfkiMeCo`, wspólny dla `/work/:slug`, roboczej 4 i „See on map”.
- **Podkreślenie:** nowy styl **Serif S Link** `ekwNwRWgZ` (Serif S + underline 1 px, offset 4 px, kreska 80 %). Odległość od linii pisma: było ok. 7 px, jest 4 px. Stara ramka-kreska usunięta.
- Budowa: warstwa „podkreślenie (styl Serif S Link)” `BRutVjnGo` to ten sam tytuł z tej samej zmiennej, z przezroczystymi literami, leży absolutnie na tytule i na hover ma opacity 0 → 1 (0,25 s). Powód: styl trzyma podkreślenie na sztywno, więc sama zamiana stylu pokazałaby je skokowo. Ukryta dla czytników (aria-hidden).
- **Ikona:** stack poziomy, wyrównanie do góry, odstęp 8. Ramka ikony `puE1z948i` ma wysokość Fit: trzyma ją pusta linia tekstu w stylu Serif S `EZk93xF0a`, więc sama ma 28,8 / 26,4 / 24 px. Strzałka jest w niej wyśrodkowana; na hover przesuwa się przez transform 2 px w górę i w prawo.
- Sprawdzone w Preview na Herd: 1, 2 i 3 linie, 1200 / 810 / 390, „See on map” na 810. Robocza 4 używa tego samego komponentu, osobno nieoglądana.
- Inne przyciski bez zmian: Explore Works, Read more i View selected works mają rysowaną strzałkę zamiast podkreślenia.

### 2026-12-29 - Press: ikona na środku wysokości tytułu (ED Official, nieopublikowane)
- Prośba Piotra: przy tytułach w kilku liniach strzałka ma stać na środku wysokości całego tytułu, nie przy ostatniej linii.
- Komponent „Link z ikoną (Press)” `qlfkiMeCo`: wyrównanie stacka end → **center** (oba warianty). Wspólny dla `/work/:slug`, roboczej 4 i linku „See on map”.
- Tytuły w jednej linii: przesunięcie najwyżej 2 px (telefon), na komputerze niewidoczne.
- Sprawdzone w Preview na Herd: 1, 2 i 3 linie, 1200 / 810 / 390.

### 2026-12-28 - Solar Creature, Location: pinezka przesunięta w prawo (ED Official, nieopublikowane)
- Prośba Piotra (zrzut z czerwoną kropką): czubek pinezki z 21,51 % / 44,76 % na **26,17 % / 44,43 %** ryciny. Komputer, tablet i telefon ten sam punkt mapy.
- W komponencie „Location - miejsce i mapa” `WpO_XwqYO` są teraz dwie pinezki: `hAsfjG4Uq` (tylko Słoneczny Stwór) i `ouHDxOezx`
  (pozostałe prace, bez zmian). Przełącza je warunek: Miejsce = „Łąki Golędzinowskie”. Działa na stronie z CMS i na roboczej 4.
- ⚠ Po zmianie tego tekstu w CMS (Location place) lub na roboczej 4 trzeba poprawić warunek przy obu pinezkach, inaczej wróci stare miejsce.
- Mapa Locations na Work bez zmian (tam nadal 21,51 % / 44,76 %), więc zastępuje to wpis „ten sam punkt co na Work”.

### 2026-12-28 - Krótsza droga napisów w górę (ED Official, nieopublikowane)
- Decyzja Piotra: „skróć na początek zapas”, bez opacity. Czas, opóźnienie i krzywa bez zmian.
- Przesunięcie startowe y (Desktop / Tablet / Phone): duży nagłówek (Work, About, strony projektów) 52 / 44 / 40 px (było 60);
  teksty na Home 39 / 35 / 33 px (było 60); mały napis nad nagłówkiem 20 px (było 40).
- To prawie minimum: przy 50 px na komputerze wystawał już 1 px czubków liter. Jeszcze krócej tylko razem z opacity 0-100
  (np. ok. 28 px). Zmiana stylu lub rozmiaru tekstu albo nagłówek z Ś/Ż/Ó: zmierzyć ponownie, zwykle ok. 5 px więcej.

### 2026-12-28 · Napisy w intro: krótszy delay - ✅ decyzja Piotra (NIEOPUBLIKOWANE)
- Work, About i strony prac, wszystkie szerokości: mały napis delay 0,2 s (było 0,4), ruch 0,95 s (było 1,1); nagłówek (komponent `zZDztY6c6`) delay 0,28 s (było 0,48), ruch 0,95 s. Krzywa bez zmian: 0.22, 1, 0.36, 1. Home bez zmian (start przy scrollu, bez delay).
- Kurs: tekst 1 s i delay 0,2 s (M2 7.09); przy wjeździe spod krawędzi delay nie może być zerowy, bo animacja się nie odtwarza (M3 2.07). **Nie schodzić poniżej 0,2 s.**
- Preview (szerokość tabletu): startuje po odświeżeniu i po przejściu z innej strony.

### 2026-12-28 · Próba opacity 0 → 100 w napisach na About - ❌ cofnięta (decyzja Piotra)
- Zostaje samo wysuwanie linijek, takie jak na pozostałych stronach. Próbne warianty „z opacity” usunięte z komponentu `zZDztY6c6`.

### 2026-12-28 · Duże napisy: każda linijka wyjeżdża osobno, wszystkie naraz - ✅ prośba Piotra (NIEOPUBLIKOWANE)
- Dotyczy: Work, About, nazwy prac (strona z CMS), Home (Work text i cytat). Czas bez zmian (0,95 s), bez opóźnień między linijkami, bez kodu.
- Framer nie ma natywnej maski na linijkę, więc zrobione dwoma wspólnymi komponentami: niewidoczny prawdziwy tekst (trzyma wysokość, nagłówek dla czytników) + 4 maski po jednej linijce, w każdej kopia tekstu przesunięta o swoją linijkę.
  - **Nagłówek po linijkach (przy ładowaniu)** `zZDztY6c6` (Serif XL, H1): Work `OCc_sbdHV`, About `VT5erw5uo`, CMS `s8hbRkuPq` (Text = Title (EN)).
  - **Napis po linijkach (przy scrollu)** `v_7vbcR4R` (Serif L, p; warianty wyśrodkowane i „do lewej”): Home `gZC7g15ZV` i cytat `F0xroavgI`.
- **Tekst zmienia się w polu Text instancji.** Wariant Desktop / Tablet / Phone ustawiony na każdym breakpoincie.
- **Limity:** najwyżej 4 linijki; zmiana rozmiaru lub interlinii Serif XL / L wymaga poprawy wysokości masek w komponencie (XL 57,6 / 48 / 43,2 px; L 43,2 / 38,4 / 36 px).
- Start na Home: osobne znaczniki, bo scrollMarginTop nie działa, gdy cel idzie przez zmienną komponentu: „trigger main text slide” `va0i3twlJ` (top 0 / 0 / 148), „trigger quote slide” `WX5uCNX1C` (126 / 117 / 148). Cel ustawia pole Start target; przez API wartość `{target: "<id>"}`.
- Komponenty nie mogą mieć tła (na Home tryb difference zrobiłby czarny prostokąt).
- Preview obejrzane: Home (komputer, telefon; tablet tylko pierwszy napis), Work (komputer), About (telefon), strona pracy (320 px, dwie linijki). Po zmianie na canvasie Preview potrafi pokazać poprzednią wersję: przeładować kartę dwa razy.

### 2026-12-28 · Ta sama animacja napisów na Work, About i Home co na stronie pracy z CMS - ✅ prośba Piotra (NIEOPUBLIKOWANE)
- Ruch: napis wysuwa się od dołu zza niewidocznej krawędzi (ramka „maska” z Clip), krzywa 0.22, 1, 0.36, 1. Mały napis 1,1 s (start po 0,4 s), nagłówek 0,95 s (start po 0,48 s). Zmiana tempa = zmienić na wszystkich stronach razem.
- **Work** (4 breakpointy): „Selected Works” `pgBCekDg0` w nowej masce `ehQPJfg71`, H1 `kmO2Y0n7v` w masce `y8uJX8ltH`. **About** (3): „About” `QsYIyes8a` w dawnej ramce `JLrHYFpNf` (teraz Clip), H1 `ZGuGpUgzZ` w masce `RzUlS57VW`. Start przy ładowaniu. Nagłówki jadą 134 px (na stronie pracy 76), bo mają 2-3 wiersze i muszą się całe schować.
- **Home**, start przy scrollu, raz, bez opóźnienia, 0,95 s (Section in View, próg 1, ujemny scrollMarginTop = wysokość napisu + 40, żeby ruszało, gdy cały napis jest na ekranie):
  - „A multidisciplinary art…” `uhIbD45Iz`: maską jest ramka „Main text” `BecTYsL8P`. **Difference i Scroll Transform przeniesione z tekstu na tę ramkę** (wartości bez zmian). Cel: `NIDGqjSho` (#main-text).
  - Cytat `qt9sZsl_v`: w `about-quote` `Gao9VgtXv` (#about-quote, cel) nowa ramka `quote-sticky` `JQKnxVS5y` (przejęła sticky top 84 i wysokość 76), w niej `maska: quote-text` `B5KRUyucm`. Dwie ramki, bo przy 76 px Clip uciąłby ogonki.
- Nie zmniejszać wysokości masek: muszą być Fit, inaczej utną ogonki. Sprawdzone w Preview: Home desktop i telefon, Work i About desktop; reszta na canvasie.

### 2026-12-28 · Strona pracy z CMS: krótsza animacja nazwy przy ładowaniu - ✅ prośba Piotra („odrobinę krótsza”; NIEOPUBLIKOWANE)
- „Work detail” `U0KYpEZeK`, 3 szerokości: polska nazwa `j9Iqb_Eux` 1,4 → 1,1 s, nagłówek H1 `JHTwsyo1K` 1,2 → 0,95 s (ok. 20 %, wartość dobrał Claude). Opóźnienie startu (0,4 i 0,48 s), kierunek i krzywa bez zmian. Robocza 4 bez zmian. Nie oglądane w Preview.

### 2026-12-28 · „Chamber Sculptures” → „Small-Scale Sculptures” - ✅ decyzja Piotra (rozmowa głosowa; w CMS ED Official, NIEOPUBLIKOWANE)
- Praca „Rzeźby kameralne” `SMqnlHaFC`: Title (EN) i 12 tekstów alternatywnych (zdjęcia, rysunki, galeria strony pracy). Polska nazwa i slug `rzezby-kameralne` bez zmian. Łącznik i wielkie litery dobrał Claude, jak w innych tytułach.
- Tytuł w przeglądarce, okruszki, nagłówek i Previous / Next biorą nazwę z CMS. Sprawdzone na canvasie: kafelki, lista na Work, strona pracy, Previous / Next (3 szerokości); wszędzie jedna linia, tylko Next na telefonie w dwóch, jak wcześniej.

### 2026-12-28 · Śpiewaczki na Home: linie w ciele równo rozstawione przy pełnym rozchyleniu - 🟡 prośba Piotra, do obejrzenia w Preview (we Framerze, NIEOPUBLIKOWANE)
- Linie wewnętrzne obracają się mocniej (inaczej niż na 404): przy maksymalnym rozchyleniu ich końce stoją w równych odstępach między zewnętrznymi bokami (`TURN` w `tools/ruch-home/generate.mjs`). Boki dalej ok. 14°, reszta ruchu i pozycja spoczynkowa bez zmian. Kopia `CUKZVg3na` też zmieniona.

### 2026-12-28 · Home, cytat: animacja słów usunięta - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- „Every blade of grass…” jest od razu biały na 3 szerokościach. Jeden zwykły tekst `qt9sZsl_v` w `about-quote` `Gao9VgtXv`; zmiana treści cytatu = tylko ten tekst.
- **Zostaje (Piotr o tym nie mówił):** na komputerze cytat dalej jest przypięty i jedzie obok zdjęcia. Sticky top 84 i wysokość 76 px (do linii bazowej 2. wiersza, ogonki wystają, nic nie przycina) są teraz na `qt9sZsl_v`, proporcje 1,5 na `about-quote`. Tablet i telefon: relative, wysokość auto.
- **Usunięte:** stack słów `ag6D4yGhE` (11 instancji), znaczniki `jm6NZqkg5` (11) i `eaTdblo8K`, komponent „Słowo cytatu Home” `P64NhqemE` z wpisem w Assets, Text Effect na tablecie i telefonie. Nic innego ich nie używało. Animacja słów na About (`GaHOswr6g`) bez zmian.
- **Gdyby przywracać:** znaczniki, tempo i komponent opisują dwa wpisy z 2026-12-22. Każde słowo N miało Scroll Variant (On Scroll Target, replay, threshold 0) na wariant Białe dla znaczników od N do 11 i końcowego; przejście tween 0,35 s. Tablet / telefon: Text Effect po słowach, on in view, threshold 1, opacity 0,25, tween 0,5 s, delay 0,09 s.

### 2026-12-28 · Śpiewaczki na Home: mniejsze rozchylenie, bez dodatkowych linii - 🟡 prośba Piotra, do obejrzenia w Preview (we Framerze, NIEOPUBLIKOWANE)
- Zmienia wpis niżej: wychylenie boków 0,30 → 0,24 rad (ok. 17° → 14°), łuk w tej samej proporcji. Usunięte cienkie kopie boków, które na 404 wysuwają się z zewnętrznej linii i wypełniają lukę. Drżenie, tempo, usta i dzik bez zmian. Kopia na „grafiki” `CUKZVg3na` też zmieniona.

### 2026-12-28 · Rysunki w Practice: opacity 70% - ✅ prośba Piotra, wartość wybrał koordynator (we Framerze, NIEOPUBLIKOWANE)
- `ylZjdNRp7`, `nqnrtfiS9`, `mARQUQmlg`, `sjsE845Xr`: 1 → 0,7 na 3 szerokościach. Ustawione na całej warstwie rysunku (u śpiewaczek na ramce z ustami), więc przecięcia linii nie są jaśniejsze ani ciemniejsze.

### 2026-12-28 · Practice na telefonie: numerki 01-04 ukryte - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- Tylko Phone: `o_S4co8OV`, `lcB6cSSaF`, `x6UmL5DiC`, `M3VqiU8j9` mają Visible: No. Stacki z tekstem 222 → 190 px, tytuły od lewej krawędzi, rysunki dalej równo pod sobą, wiersze bez zmian (81 px). Powrót: Visible: Yes i 222 px.

### 2026-12-28 · Style Serif: oryginalne kolory przywrócone, próbne zapisane - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- 6 stylów i 93 pozycje warstw mają oryginalny `textColor`; porównane z plikiem, w całym projekcie nie ma żadnego koloru próbnego. Zrzuty: Home, Work, About, robocza 4 (Desktop), Home i About (Phone).
- **Piotr chce jeszcze wrócić do kolorów próbnych.** Pełny zestaw: `docs/kolory-serif-probne.json` (`probny` / `oryginal` dla stylów i warstw, w środku instrukcja). Gdy są włączone, nie publikować.
- Pułapka: `u9xSzeUF_fcweGxiW8` (słowo leadu, wariant Czarne) nie wraca razem z warstwą główną, ustawić osobno.

### 2026-12-28 · Practice na Home: ruch ciał śpiewaczek i unoszenie dzika jak na 404 - 🟡 prośba Piotra, do obejrzenia w Preview (we Framerze, NIEOPUBLIKOWANE)
- **Bez komponentu kodowego i bez nowych warstw:** ruch jest zapisany w samym pliku SVG (znaczniki `animate`), w tych samych warstwach. Wartości wzięte z `ArtworkMorph404.tsx` w ED robocze (tylko odczyt).
- **Śpiewaczki `dGTycSu2L`:** cykl 4 s, 10 klatek/s, wachlarz, łuk i wydłużanie linii jak na 404. Na prośbę Piotra spokojniej: wychylenie 0,36 → 0,30 rad (ok. 21° → 17°), łuk w tej samej proporcji, drżenie 75% wartości z 404. Głowy nieruchome, usta bez zmian. Warstwa 125,26% ramki, wyśrodkowana, żeby rozchylone boki nie były ucięte; skala rysunku i grubość linii bez zmian.
- **Dzik `ylZjdNRp7`:** jak na 404: cykl 6 s, w górę 0,5-1,1 s, w górze do 3,0 s, w dół do 3,6 s, 5 jednostek (ok. 5 px, telefon 4 px). Stopy stoją, wydłużają się nogi. Ogonek i głowa się nie ruszają (na 404 się ruszają; Piotr prosił tylko o górę i dół). Warstwa wyższa u góry (68 → 74, telefon 52 → 57), wysokość wiersza bez zmian.
- **Zmiana liczb:** `tools/ruch-home/generate.mjs` (`ROT`, `TREMBLE`, `LIFT`, `PERIOD`), wynik wkleić w pole SVG; telefon ma osobny SVG z grubszą kreską. Kopie na „grafiki”: `CUKZVg3na`, `XdNpCODrt`. Nieruchomy oryginał śpiewaczek: `q1yub43De`.
- **Sprawdzone:** klatki ruchu i odtwarzanie w Chromium poza Framerem, spoczynek na canvasie w 3 szerokościach. **Nie sprawdzone:** Preview Framera (brak logowania w przeglądarce) i Safari. SVG nie reaguje na ustawienie „ogranicz ruch” w systemie.

### 2026-12-28 · Sculpture w Practice: głowa olmecka zamiast leżącej bogini - 🟡 prośba Piotra („może”), do obejrzenia (we Framerze, NIEOPUBLIKOWANE)
- Gotowy rysunek C ze strony „grafiki” (`KznGilOBN`), wg rzeźby Ewy (lipa, 2024). Podmieniony SVG w tej samej warstwie `nqnrtfiS9` (teraz „rysunek · Głowa olmecka”): 66 × 64 px, telefon 51 × 49. `stroke-width` 1.25 / 1.152, telefon 1.371 / 1.264 (na ekranie 1,25 i 1,05 jak reszta).
- **Powrót do bogini:** kształt na „grafiki” `V41qJPhtQ` (wersja A), warstwa 118 × 40, telefon 91 × 31, `stroke-width` z tabeli niżej.
- Dolny padding `graphic row` Piotr ustawia sam (28.12 było 8 / 8 / 16 / 16, telefon 6); nie nadpisywać.

### 2026-12-28 · Rysunki w Practice: cieńsze linie - 🟡 do obejrzenia przez Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Prośby Piotra:** „mają trochę za grube linie”. Wyśrodkowanie na wysokość wypróbowane i **cofnięte** na prośbę Piotra: rysunki stoją na kreskach.
- **Grubość na ekranie:** kontur 1,25 px na komputerze i tablecie, 1,05 px na telefonie (wartości wybrał Claude), detale × 0,92. Było ok. 1,53 (śpiewaczki 1,70 po powiększeniu ramki do 113 × 78) i ok. 1,17 na telefonie.
- Telefon ma **własny SVG** (nadpisanie), bo rysunek jest tam mniejszy. Przy zmianie rysunku podmienić go w obu miejscach, a po zmianie rozmiaru przeliczyć `stroke-width` (px na ekranie : skala).

| `stroke-width` w SVG (kontur / detal) | Było wszędzie | Komputer, tablet | Telefon |
|---|---|---|---|
| Dzik `ylZjdNRp7` | 1.544 / 1.423 | 1.262 / 1.163 | 1.383 / 1.275 |
| Bogini `nqnrtfiS9` | 12.19 / 11.23 | 9.958 / 9.177 | 10.846 / 9.996 |
| Ślimak `mARQUQmlg` | 1.446 / 1.333 | 1.182 / 1.089 | 1.296 / 1.195 |
| Śpiewaczki `dGTycSu2L` | 1.432 / 1.319 | 1.051 / 0.968 | 1.274 / 1.174 |
| Usta `iFqni9z7u`, `af_6UsazU`, `tTD5S6QlW` | 1.319 | 0.968 | 1.174 |

- **Położenie:** `graphic row 01-04`: Distribute Center, Align End, dolny padding według Piotra (patrz wpis wyżej), lewy 40 px (telefon 0). (Nieaktualne od 30.12: Piotr chce rysunki na środku między kreskami, patrz wpis 2026-12-30.) Wysokości wierszy i ruch ust bez zmian.
- Zrzuty canvasu w 3 szerokościach; Preview nie.

### 2026-12-28 · Nazwy na kafelkach miejsc (Work): Serif M zamiast Serif L - ✅ Piotr (we Framerze, NIEOPUBLIKOWANE)
- **Powód:** kafelki miały ten sam styl co nagłówek sekcji „Discover the art on site”. Komponent Locations tile, warstwa `Y27yp0ON4` (3 warianty): 36 / 32 / 30 → 28 / 26 / 22 px, tag p bez zmian. Wysokość kafelków stała, bez zmian. Kolor próbny zielony; oryginalny kolor w `kolory-serif-oryginaly.json` bez zmian.

### 2026-12-28 · Numerki 01-04 w Practice: szerokość 20 px - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- `o_S4co8OV`, `lcB6cSSaF`, `x6UmL5DiC`, `M3VqiU8j9`: 32 → 20 px na 3 szerokościach. Tytuły 12 px bliżej numerka; `text row` 280 / 264 / 246 i rysunki bez zmian. Stała szerokość zostaje, bo cyfry mają różną szerokość, a tytuły mają stać w jednej linii.

### 2026-12-28 · Nowa skala Serif i Statement połączony z Serif M - 🟡 próba, Piotr ogląda (we Framerze, NIEOPUBLIKOWANE)
- **Pomysł Piotra:** teksty z Serif Statement przechodzą na Serif M, Statement zostanie usunięty. Zgoda na próbę („ok”), potem „usun statement”: **styl Statement `rUQ4NsN7M` usunięty 28.12**, po sprawdzeniu, że żaden tekst go nie używa. Jego wartości: Instrument Serif 400, 32 / 28 / 22 px, 140%, tag p, wyśrodkowany, kolor `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)`.
- Zastępuje rozmiary Statement z propozycji niżej.

| Styl | Było D / T / P | Jest |
|---|---|---|
| Serif M `z2K7O_qxH` | 28 / 24 / 20, 120% | 28 / 26 / 22, 130% (telefon 24 → 22 po uwadze Piotra 28.12: „trochę za duży”; 22 wybrał Claude) |
| Serif S `Q3bQosXBo` | 24 / 24 / 22, 120% (dwa progi: 810 i 0) | 24 / 22 / 20, 120% (trzy progi) |
| Serif L `XPPeAIioJ` | 36 / 32 / 30, 120 / 140 / 120% | te same rozmiary, 120% wszędzie |

- **Przepięte ze Statement na Serif M** (wszystkie breakpointy / warianty): lead na About `N6gdawDie` i słowa `fcweGxiW8`; zdanie na stronie pracy `uz0uHBhO4` i roboczej 4 `sHMbGknbc`; nazwa miejsca w Location `uELETuAPQ`. Tagi (p, p, p, p, h3) i wyrównanie zostają jak były; Statement był wyśrodkowany w samym stylu, więc na `uz0uHBhO4` i `sHMbGknbc` wyśrodkowanie trafia na warstwę.
- **Miejsca zależne od wysokości tekstu, poprzednie wartości:** `text row` Practice 280 / 246 / 230 px (telefon ustawiony na 214); `scrollMarginTop` nazwy pracy `ndUCVYkpc` i `gtjOA8qZZ` -83 / -85 / -76; padding-bottom wiersza About `Zl7x1yq0C` 11 / 12 / 0 px.
- **Nowe wartości:** `text row` 280 / 264 / 222 (telefon 246 przy 24 px); `scrollMarginTop` na tablecie -78 (reszta bez zmian); padding `Zl7x1yq0C` 10 / 9 / 0; odstęp słów leadu `t9yR2kN9M` „0px 6px” (było 8 px na komputerze, 6 px na tablecie, także między wierszami, przez co interlinia była większa niż w stylu). Wysokość wierszy Practice: 116 / 114 / 81.
- Sprawdzone na zrzutach canvasu: Practice, About, Location i strona pracy w 3 szerokościach, Work na tablecie i telefonie, robocza 4 na telefonie. Ruch przy scrollu niesprawdzony w Preview.
- Podpisy na Home mają dalej stałą wysokość (22,4 / 21 px), więc zdjęcia się nie przesunęły.
- **Kolory próbne:** przepięte teksty zielone jak Serif M. Przy przywracaniu kolorów `N6gdawDie` i `fcweGxiW8` wracają do wartości z `kolory-serif-oryginaly.json`, pozostałe biorą kolor ze stylu Serif M.

### 2026-12-28 · Skala stylów Serif na trzech szerokościach - 🟡 propozycja, czeka na Piotra (nic nie zmienione)
- **Pytanie Piotra:** czy rozmiary są dobre na każdym breakpoincie i proporcjonalne do siebie.
- Obejrzane na zrzutach canvasu Home, Work, About, `/work/:slug` (Tablet: bez Work). Proponowane rozmiary policzone, nie wypróbowane.

| Styl | Teraz D / T / P | Propozycja |
|---|---|---|
| Serif XXL (hero) `M58DMX1xc` | 132 / 100 / 56 | bez zmian |
| Serif XL `SMF_u1Uak` | 48 / 40 / 36 | bez zmian |
| Serif L `XPPeAIioJ` | 36 / 32 / 30, tablet 140% | rozmiar bez zmian, tablet 120% (audyt C5) |
| Serif Statement `rUQ4NsN7M` | 32 / 28 / 22 | 32 / 28 / **24** |
| Serif M `z2K7O_qxH` | 28 / 24 / 20 | 28 / **26** / **24** |
| Serif S `Q3bQosXBo` | 24 / 24 / 22 | 24 / **22** / **20** (dochodzi trzeci breakpoint) |
| Serif XS `dF0AvVlI9` | 22 / 20 / 18 | bez zmian |

- **Błąd w obecnej skali:** Serif M równy Serif S na tablecie i mniejszy od niego na telefonie. Po zmianie kroki S → M → L → XL: tablet 1,18 / 1,23 / 1,25, telefon 1,2 / 1,25 / 1,2 (kurs M1 7.08 proponuje skalę 1,25); komputer 1,17 / 1,29 / 1,33.
- **Przy wdrożeniu:** `text row` w Practice ok. 262 px na tablecie i 246 px na telefonie; stałe wysokości podpisów na Home (Serif S, decyzja z 21.12) i `scrollMarginTop` nazwy pracy na tablecie (Serif L) przeliczyć.

### 2026-12-28 · Style Serif: tymczasowe kolory do podglądu - przywrócone 28.12 (wpis wyżej)
- **Prośba Piotra:** każdy styl Serif na próbę w innym kolorze, żeby było widać, który tekst z którego korzysta; potem powrót do poprzednich kolorów.
- Zmieniony tylko `textColor` stylów (jeden kolor na wszystkie breakpointy), warstwy bez zmian. **Oryginały do przywrócenia, dosłownie:**

| Styl (nazwa z 28.12) | ID | Oryginalny `textColor` | Tymczasowy |
|---|---|---|---|
| Serif XXL (132 px, hero) | `M58DMX1xc` | `rgb(255, 255, 255)` | czerwony `rgb(230, 0, 0)` |
| Serif XL (48 px) | `SMF_u1Uak` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | pomarańczowy `rgb(255, 122, 0)` |
| Serif L | `XPPeAIioJ` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | niebieski `rgb(0, 80, 255)` |
| Serif M (nowy) | `z2K7O_qxH` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | zielony `rgb(0, 150, 50)` |
| Serif S | `Q3bQosXBo` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | fioletowy `rgb(130, 0, 210)` |
| Serif Statement (USUNIĘTY 28.12, nie przywracać) | `rUQ4NsN7M` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | złoty `rgb(166, 124, 0)` |
| Serif XS robocze | `dF0AvVlI9` | `var(--token-2f9d9b90-2398-41eb-84b8-65541b7b1da3)` | różowy `rgb(255, 70, 175)` |

- Wdrożone; sprawdzone na zrzutach canvasu Desktop: Home, Work, About, `/work/:slug`, robocza 4.
- **Zmiana kolorów próbnych (28.12, prośba Piotra: proste, łatwe do nazwania):** kolory w tabeli to już nowa wersja, ta sama na 93 warstwach. Oryginały bez zmian. Zrzuty Desktop: Home, Work, `/work/:slug`.
- **Nie zmieniają koloru (własny kolor na warstwie):** 48 px: tytuły Work i About, tytuł pracy u góry strony. Serif L: zdanie pod hero i cytat na Home, Media / Themes / Materials, mail w stopce, „Discover the art on site” i nazwy na kafelkach miejsc, nazwa pracy w Details. Serif M: 4 tytuły Practice (jedyne użycie). Serif S: nazwy w widoku List i dymkach. Statement: lead na About. XS: opis na roboczej 4.
- **Te warstwy też pokolorowane na próbę** (decyzja koordynatora, 28.12). Oryginalne kolory każdej warstwy, breakpointu i wariantu: `docs/kolory-serif-oryginaly.json`. Przywracanie: najpierw wiersz z samym ID warstwy, potem jej wersje breakpointów / wariantów, na końcu porównać wszystkie z plikiem.
- Wyjątek: zdanie pod hero (`uhIbD45Iz`, tryb Difference) dostało kolor odwrócony `rgb(255, 175, 0)`, żeby na białym tle wyglądało na niebieskie.
- Wdrożone i sprawdzone: 93 pozycje mają kolor próbny; zrzuty Home, Work, About, `/work/:slug` (Desktop) oraz Home i About (Phone). `wlasne_nadpisanie: true` = wersja miała własny kolor i trzeba ją przywrócić osobno; pozostałe wracają razem z warstwą główną.
- Opis pracy z CMS (`oj_RvS8MK`) bierze kolor ze stylu XS, więc warstwy nie ruszano.
- Bez zmian: strona Design „Buttony” (tylko warstwy z własnym kolorem).

### 2026-12-28 · Practice na Home: tytuły w nowym Serif M - 🟡 próba, ocenia Piotr (we Framerze, NIEOPUBLIKOWANE)
- **Prośba Piotra:** tytuły są za małe; dodał pośredni styl Serif M (`z2K7O_qxH`, 28 / 24 / 20, 120%, h3) i przemianował pozostałe (aktualne nazwy: `design-system.md`).
- Tytuły `eQnp7iU3E`, `L4WzE34CX`, `Iq9fCk4PE`, `zmFpg1F1q`: Serif S → Serif M, kolor na warstwie bez zmian. Szerokość `text row`: 280 / 246 / 214 px (było 246 / 246 / 230). Wiersze 113-114 / 109 / 76 (było 109 / 109 / 79). Cofnięcie: Serif S `Q3bQosXBo` i dawne szerokości.
- **Ocena:** na komputerze lepiej, cytat obok (36 px) dalej wyraźnie większy. Na tablecie bez różnicy (24 = 24). Na telefonie tytuły **mniejsze** niż przedtem (20 zamiast 22).
- **Propozycja, czeka na Piotra:** Serif M 28 / 26 / 24; potem `text row` ok. 262 / 246 na tablecie i telefonie. Stylu sam nie zmieniałem.
- Zrzuty: `/mnt/project-files/ewa-dabrowska/practice-serif-m/`. Preview niesprawdzone.

### 2026-12-28 · Figma: porównanie trzech sekcji z rzędami - 🟡 do obejrzenia przez Piotra (we Framerze nic nie zmienione)
- **Prośba Piotra:** porównać w Figmie „about-text” (Home), „Zakładki pracy” (strona pracy) i „Kategorie (wiersze)” (About).
- Nowa strona „Sekcje z rzędami - porównanie” (`1142:2`) w pliku E.D. Web, plansza `1142:3`: edytowalne makiety 1:1 na 1200 / 810 / 390 z wysokościami wierszy i tabela różnic `1142:457`. Zakładki pokazane zamknięte (treść z roboczej 4).
- **Główne różnice:** tytuł Serif S (24 / 24 / 22) w about-text, Serif M (36 / 32 / 30) w dwóch pozostałych; wysokość wiersza 109 / 109 / 79, 126 / 128 / 119, 182-204 / 227 / 184-204; trzy różne kreski (prosta biała 20%, rysowana ok. 18%, prosta czarna 100%); Zakładki nie mają kreski nad pierwszym wierszem, Kategorie pod ostatnim.
- Ujednolicenie: brak decyzji.

### 2026-12-28 · Wiersze Practice na Home: stack tekstu + stack grafiki - ✅ układ Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Prośba Piotra:** tekst w stacku stałej szerokości (`text row 01-04`, zrobił sam), po prawej stack na resztę szerokości z grafiką na środku, żeby grafiki były równo pod sobą przy każdej szerokości.
- Nowe `graphic row 01-04`: `DYf_JZBK6`, `jaPxe80yL`, `qFg0hhhyh`, `sDQSi1P2m` (szerokość i wysokość Fill, Distribute Center, Align End). Rysunki są w nich relative, już nie absolute. Odstęp od linii na dole = dolny padding tego stacka (3 / 3 / 3 / 6 px, telefon 0).
- Szerokość tekstu: 246 px na komputerze i tablecie, **230 px na telefonie** (najdłuższy tytuł zajmuje 228).
- ⚠ Pionowy padding (40, telefon 26) przeniesiony z `practice-row` na `text row`, bo inaczej grafika podniosłaby wiersz. Wysokości bez zmian: 109 / 109 / 79. Wysokość wiersza zmienia się teraz paddingiem `text row`.
- Sprawdzone na zrzutach canvasu i w wymiarach w 3 szerokościach. Preview nie. Na ekranach węższych niż ok. 337 px bogini jest szersza niż jej stack i lekko z niego wystaje.

### 2026-12-28 · Śpiewaczki na Home: sam ruch ust, bez kręgów - 🟡 do obejrzenia przez Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Prośba Piotra:** pokazać na stronie śpiewaczki z samym ruchem ust.
- Wiersz Sound: ramka `sjsE845Xr` „rysunek · Singers from Cered (usta w ruchu)” w miejscu i rozmiarze dawnego rysunku. W środku `dGTycSu2L` (postacie bez ust) i trzy małe ramki z ustami: `JtAjf1_vO` lewa, `cwv_j9ZBj` środkowa, `f_NbwbtQ8` prawa.
- Ruch natywny, bez kodu: efekt Loop, Mirror, Rotate X 70 (usta spłaszczają się i otwierają), czasy 0,55 / 0,7 / 0,62 s, opóźnienia 0 / 0,25 / 0,1 s, stop poza ekranem. Tempo zmienia się w Loop → Transition.
- Cofnięcie do nieruchomych: usunąć Loop z trzech ramek ust.
- Sprawdzone na zrzutach canvasu w 3 szerokościach (wygląd jak przed zmianą). **Ruch niesprawdzony w Preview** (przeglądarka niezalogowana do Framera).

### 2026-12-28 · Jedna strzałka na całej stronie, dodana też przy „Read more” na Home - ✅ zasada Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Zasada Piotra:** wszędzie, gdzie pojawia się rysowana strzałka tego typu, ma być jednakowa. Wzór i kod SVG: `design-system.md` → „Rysowana strzałka”.
- **„Read more” (Home, About):** nowa warstwa SVG `zVbjLx00C` „read-more-arrow” w `rjtIbkVxZ`, 33 × 12, biała jak tekst, left 65 / 65 / 60, top 16. Rysowane podkreślenie `uQzebqCsa` **ukryte, nie usunięte** (nachodziłoby na ogonek; decyzja Claude). Powrót: pokazać `uQzebqCsa`, ukryć `zVbjLx00C`. Link do `/about` nadal niepodpięty.
- **„View selected works” (Home) - ✅ zamienione, wybór Piotra 28.12** (zmienia ustalenie z 24.12): komponent Intro Subtext `vTPnZsDE8`, SVG `G2iXyB9XD` 33 × 12, wariant 2: right −19, bottom −2, krycie 1. Było: 46 × 15, right −21, bottom −4,5, krycie 0,8. Na telefonie zakładka na tekst 14 px, nie 9 (pozycja jest w komponencie).
- Strona Design „Buttony”: przykłady Explore Works, View selected works i Read more mają nową strzałkę.
- **Inny typ, bez zmian:** pionowa „Back to Top” w stopce, proste → w hoverach listy prac, „See the work”, Previous / Next, link zewnętrzny (Press, mapa), strzałka w dół w hero.
- Sprawdzone na zrzutach canvasu D / T / P; Preview nie.

### 2026-12-28 · Strona pracy `/work/:slug` sprawdzona w Preview, 3 poprawki - ✅ (NIEOPUBLIKOWANE)
- **Sprawdzone w Preview (okno 782 px):** Słoneczny Stwór 1200 i 390, Herd 820 i 390, Rzeźby kameralne 820. Działa: chowanie menu, galeria przesuwana scrollem, galeria w kolumnie na telefonie, Previous / Next, odsłanianie stopki, otwieranie zakładek (Partners, Specifications, Press, Location). Nowe angielskie opisy mieszczą się; Animal i Kłos sprawdzone tylko na canvasie. Nie sprawdzone: prawdziwy telefon, Safari.
- **Schowane menu łapało kliknięcia (błąd na wszystkich stronach):** górne 60 px ekranu było niewidoczną, klikalną ramką, np. zakładka Partners pod nią się nie otwierała. Natywnie: szablon Navi-Footer, `top-bar` `k71iw8WZV` → Pointer events: none (widoczne menu włącza klikanie samo, w `withNaviReveal`). Nie przestawiać na auto.
- **Specifications na telefonie, trzy kolumny:** „Dąbrowska” łamała się na „Dąbrowsk / a”. Wartości w `JXG_7P92N` (`uoic3FcjF`, `zYfmb818p`, `l4gsNcbOQ`, `qAKcfR5Zv`, `rXWgJUHAG`) mają min. szerokość 100 px. Słowo dłuższe niż ok. 100 px znów by się złamało.
- **Opis pracy** `oj_RvS8MK`: max 880 → 640 px, bo bez pionowego zdjęcia wiersze były za długie.
- ⚠ **Linki przewijające (Contact, Back to Top) nie ruszają strony w Preview**, także na About i roboczej 4 (Back to Top sprawdzony tylko na stronie pracy). Nie wiadomo, czy to Preview, czy błąd: sprawdzić po publikacji.
- ⚠ Po zmianie w szablonie lub komponencie odświeżyć całą kartę Framera; samo wyjście i wejście do Preview pokazuje starą wersję.

### 2026-12-28 · Opisy prac po angielsku z portfolio, z limitem długości - 🟡 propozycja, czeka na Piotra i zgodę Ewy (w CMS ED Official, NIEOPUBLIKOWANE)
- **Prośba Piotra:** wziąć teksty z portfolio, przetłumaczyć i zaproponować na liście CMS i podstronach prac; narzucić im maksymalną wielkość, żeby pasowały do układu strony.
- **Limit (przyjęty przez Claude):** Description do ok. 420 znaków i 2 akapitów (wzór: Solar Creature, 422), Short text do ok. 115 znaków. Minimum nie ma. Style tekstu bez zmian.
- **Wpisane:** Description w 20 pracach (w tym ukryta Micro voyagers); Short text nowy w Wszechkarmicielce i Micro voyagers, skrócony w Billboardzie. Polski obok angielskiego: https://claude.ai/artifact/Rh3HedY8xfe4oAywHPyiQD
- **Skrócone względem portfolio:** herd, liscie, karmiaca, do-siebie, slad, billboard, micro-voyagers, wirowanie, kroppemann.
- **Bez opisu (portfolio nic nie ma):** klos, rzezby-kameralne i ukryte: panna-z-kokiem, plaskorzezba, glowa-olmecka, glowy-i-popiersia. Panstwo-gabczakowie: tylko materiał, bez Short text.
- **Do potwierdzenia u Ewy:** Wszechkarmicielka ma tekst wystawy „Żywiciało”; portfolio nie wymienia tam tytułu Wszechkarmicielka.
- **Cofnięcie:** stare wartości w `content/cms-kopia-2026-12-28.md`.
- Sprawdzone na zrzutach z canvasu: Karmiąca, Liście i Pełzacze w 3 szerokościach, inne wyrywkowo. **Preview niesprawdzone.**

### 2026-12-28 · Home, Sculpture: nowa leżąca bogini (wersja A, bez stolika) - ✅ decyzja Piotra (we Framerze, NIEOPUBLIKOWANE)
- `nqnrtfiS9` ma nowy SVG 118 × 40 (telefon 91 × 31), linie 1,53 / 1,41 px. Środek rysunku tam, gdzie był środek starej: left 393 → 383. Stara bogini zostaje na stronie „grafiki” (`pja6E5oR3`).
- **Piotr sam zmienił układ na Home (komputer i tablet), nie cofać:** rysunki stoją bliżej tytułów (left ok. 387-401 zamiast right 16), trochę nad kreską, śpiewaczki większe (113 × 78), padding wierszy 34 → 40 (wiersz ok. 109 px).
- **Telefon:** po tym przesunięciu wszystkie cztery rysunki wypadły poza ekran (odziedziczone left). Naprawione: na telefonie left puste, right 4, bottom -1, jak wcześniej.
- Pozostałe warianty (Land Art, ślimak, animacje) nadal czekają na wybór Piotra.

### 2026-12-28 · Home, wiersze Practice: rysunki pasujące do znaczenia wierszy - 🟡 propozycje, czeka na wybór Piotra (NIEOPUBLIKOWANE)
- **Prośby Piotra (rozmowa głosowa):** Sculpture dopracować; Sound z otwartymi ustami, a docelowo animacja śpiewu z kręgami dźwięku wokół głów; do Land Art kilka niskich wersji obok dzika („te grafiki nie mogą być za wysokie”), dzik na razie zostaje; ślimak ma być czytelny jako coś rysowanego (rysuje się kreska po kresce); sprawdzić, czy wiersze nie powinny być wyższe.
- **Zrobione na Home (3 szerokości):** Sound `dGTycSu2L` = kopia śpiewaczek z otwartymi ustami (głowy trochę większe, żeby usta były czytelne na telefonie). Oryginał bez zmian: komponent `OxMDWX57A` na stronie „grafiki”. Pozostałe trzy rysunki na Home bez zmian.
- **Strona do wyboru:** „Rysunki przy Practice”, link w wątku „Dodaj grafiki liniowe na Home”; pliki na dysku projektu: `ewa-dabrowska/home-grafiki-liniowe/practice-2026-12-28/`.
- **Warianty:** Sculpture A leżąca bogini wg zdjęcia rzeźby, B ta sama na stoliku, C głowa olmecka. Land Art D Pełzacze (praca Ewy), E spirala z kamieni, F gniazdo, G rząd patyków (E-G to nie prace Ewy). Drawing H rysowanie, I z ołówkiem. Sound J chór, K po kolei, L spokojne fale.
- **Rekomendacja Claude:** A, D, H, K i wyższe wiersze.
- **Strona „grafiki” `qrXREeJez`, nowe wektory obok starszych wersji:** A `V41qJPhtQ`, B `zLGwUjwKu`, C `KznGilOBN`, D `CU2UMIHDJ`, E `li9NLqd10`, F `HGL5HSXVd`, G `qpY7tKdn5`, ślimak z ołówkiem `npzJNtlGH`, śpiewaczki z otwartymi ustami `q1yub43De`. Reszta rzędów y 0 i y 320 przesunięta w prawo (także rysunek maski Piotra 1440 → 2560).
- **Bez kodu:** kręgi i usta efektem Loop (skala, krycie, opóźnienie), rysowanie linii efektem Stroke w Vector Set (M2 7.14-7.15). To z dokumentacji i kursu, nie sprawdzone jeszcze próbą. Ołówek idący dokładnie za linią (I) prawdopodobnie wymaga kodu, a zgoda na kod z 19.12 dotyczy tylko intro About i Work.
- **Wysokość wierszy (komputer / tablet / telefon):** Practice 97 / 97 / 79; lista na Work 77 / 77 / telefon niezmierzony; zakładki na stronie pracy 126 / 128 / 119; wiersze na About 183 / 228 / 185. Propozycja 120 / 120 / 100. Nic nie zmienione.

### 2026-12-28 · Home, rysunki przy wierszach Practice: grubość linii jak w intro Work i About - ✅ prośba Piotra (rozmowa głosowa; we Framerze, NIEOPUBLIKOWANE)
- Było na ekranie: kontur ok. 1,60 px (oczy dzika i twarze śpiewaczek 1,83), detale od 1,02 do 1,37. Jest: **kontur 1,53, detale 1,41** (komputer i tablet), jak Stwór, Stado i brzozy.
- Telefon: SVG skaluje się z ramką, wychodzi ok. 1,17 / 1,08, czyli jak brzozy z About na telefonie (1,15 / 1,06). Stwór na Work na telefonie ma trochę cieńsze: 1,01 / 0,92.
- Zmienione tylko `stroke-width` w SVG `ylZjdNRp7`, `nqnrtfiS9`, `mARQUQmlg`, `dGTycSu2L`; kształt, rozmiar i położenie bez zmian. Zmiana rozmiaru ramki zmieni też grubość.
- **Wyrównane potem też krycie i śpiewaczki przy Sound** (decyzja koordynatora, nie Piotra; NIEOPUBLIKOWANE, można cofnąć): wszystkie kreski mają krycie 100 %, a trzy śpiewaczki stoją na kresce wiersza (dół figur na y 74 w SVG).
- **Cofnięcie, krycie** (`opacity` ścieżek w SVG; reszta miała 1): dzik `ylZjdNRp7` szczecina (ścieżka 6) 0,7, fale i paski na nogach (ścieżka 7) 0,8; bogini `nqnrtfiS9` ścieżka 2: 0,7, ścieżka 3: 0,55; ślimak `mARQUQmlg` ścieżka 2: 0,7; śpiewaczki `dGTycSu2L` linie sukien (ścieżka 3): 0,7.
- **Cofnięcie, śpiewaczki** `dGTycSu2L`: lewa figura (x < 40) wszystkie y o 4 mniej (głowa wraca z `M24 26` na `M24 22`), prawa (x > 75) o 6 mniej (z `M86.5 20` na `M86.5 14`); środkowa bez zmian.
- Kolor biały wpisany w SVG, nie z tokenu „Grafiki liniowe” (ten jest ciemny).
- Obejrzane na canvasie na trzech szerokościach.

### 2026-12-28 · Zdjęcia i rysunki do stron wszystkich prac - 🟡 wybór Claude, czeka na obejrzenie przez Piotra (NIEOPUBLIKOWANE)
- **Prośba Piotra:** do każdej pracy 2 zdjęcia poziome (początek strony), 1 pionowe (Details) i rysunek liniowy (Statement).
- **Pełna lista:** `content/wybor-zdjec-i-grafik.json` (plik Framera, alt po angielsku, rysunki na 3 szerokości). Do CMS wpisuje ją wątek „Podepnij stronę projektu pod CMS”. Focal wszędzie 50% 50%.
- **Komplet:** Słoneczny Stwór, Taniec deszczu, Herd, Rzeźby kameralne, Wszechkarmicielka, Pełzacze, Homo empathicus (karmiaca), Kłos, ukryta Panna z kokiem. Część ujęć to wycinki większych zdjęć z CMS (np. drugie poziome Herd, Homo empathicus i Kłosa z okładek).
- **Zasada:** zdjęcia za małe na całą szerokość (711-904 px) nie są wstawiane, pole zostaje puste. Braki: `backlog.md`.
- **Rysunki:** 22 istniejące z CMS przycięte ciasno, kreska 1,4 / 1,4 / 1,3 px jak u Stwora, mieszczą się w 300×215 / 260×188 / 220×160 px; pliki `content/grafiki/statement/<slug>-{desktop,tablet,phone}.svg`. Rzeźby kameralne: rysunek maski (rysunek Piotra).
- **Nowe rysunki** Micro voyagers `IKmyNbPS3` i Panna z kokiem `wieP4vBDr`, narysowane ze zdjęć prac, są też na stronie „grafiki” `qrXREeJez`.
- **Dysk Ewy:** 15 zdjęć „Do siebie” wgranych do plików ED Official, nigdzie niewstawione. O użycie 5 zdjęć z Dysku Piotr jest pytany na karcie.

### 2026-12-28 · Robocza 4 przepięta jako strona każdej pracy z CMS - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Nowa strona „Work detail” `U0KYpEZeK`, `/work/:slug`**: kopia roboczej 4 z treścią z kolekcji Works. **Robocza 4 zostaje** (prośba Piotra), stary szablon też: `oVFwZQrX5` „Work detail (archive, old template)”, `/work-archive/:slug`, draft. Powrót: zamienić ścieżki. Wszystkie linki do prac w projekcie prowadzą na nową stronę.
- **Kolekcja Works, nowe pola** (bez nowej kolekcji, bo plan Basic ma dwie): Photo 1 i 2 (horizontal), Statement graphic (komputer / tablet / telefon), Artists, Material (project page), Status, Partner 1-3 (logo, rola) + dopisek, Location (place, description, map), Press 1-4 (tytuł, tytuł w dwóch liniach, link, rodzaj, źródło, data). ID: `framer-map.md`.
- **Materiał w dwóch polach:** strona pracy bierze „Material (project page)” (Solar Creature: Metal, straw, reed), kafelek na Work dalej „Materials” (Reed).
- **Puste = ukryte:** Partners, Press, Location, zdjęcia 1 i 2, pionowe, grafika. Location mają tylko Herd, Słoneczny Stwór, Pełzacze, Kłos (decyduje pole Location place). Galeria (nowe pole **Project page gallery** `LQu8DwI5z`): od 4 zdjęć przesuwana, przy 1-3 zwykły rząd (zdjęcie max 800 px), przy 0 znika. **Starego pola Gallery nie ruszać:** pierwsze 2 zdjęcia pokazuje hover listy na Work.
- **Zdjęcia i rysunki** wpisane według wyboru z wątku „Dobierz zdjęcia i grafiki do prac” (lista: `content/zdjecia-do-prac.json`). Komplet zdjęć: 8 widocznych prac i ukryta Panna z kokiem. Prace z jednym małym zdjęciem mają je w galerii pod zakładkami. Rysunek ma każda praca.
- **Szerokie rysunki** (niższe niż 213 px przy szerokości 300) mają w CMS włączone „Statement graphic is wide” `W5S7QWtSQ`; bez tego byłyby za duże.
- **Specifications bez Status:** trzy równe kolumny (zmiana we wspólnym komponencie `JXG_7P92N`; wersja z 4 wartościami bez zmian).
- **Previous / Next:** pełna pętla 22 widocznych prac według Works no.
- **Długie tytuły Press** łamane ręcznie w polach CMS (karta nie zawija sama i tytuł wychodził poza ramkę): do 46 znaków w linii na komputerze, do 33 w polu „two-line title” (tablet, telefon). Nowe długie tytuły wpisywać tak samo.
- **Słoneczny Stwór:** zdjęcia na stronie pracy, alty, opis i artykuły w CMS takie jak na roboczej 4. Stare wartości: `content/cms-kopia-2026-12-28.md`.
- Dwa szerokie zdjęcia mają na nowej stronie max 1600 px (D4 z audytu), robocza 4 bez zmian. Zdanie pod zdjęciem: łamanie „balance”. Tytuł strony w przeglądarce: „Title (EN) | Ewa Dąbrowska”, opis = Short text.
- Sprawdzone na zrzutach z canvasu w 3 szerokościach (Słoneczny Stwór, Herd, Pełzacze, Kłos i inne, otwarte zakładki). **Preview niesprawdzone** (komputer Piotra offline).

### 2026-12-28 · Jednolite nazwy triggerów i anchorów w ED Official - ✅ prośba Piotra („ujednolić teraz”) (we Framerze, NIEOPUBLIKOWANE)
- Home, Work, About, `/work/:slug`, robocza 4: „Trigger · …”, „znacznik …”, „…-marker”, „… range”, „kotwica: …” → „trigger …” (animacja) albo „anchor …” (cel linku). Zasada: `zasady-klika-struktura.md`, lista ze starymi i nowymi nazwami: `framer-map.md`.
- Zmienione tylko nazwy warstw i Scroll Section triggerów. `contact` i Scroll Section sekcji bez zmian.
- Sprawdzone: 3938 warstw stron i szablonów porównanych przed / po (wszystkie ustawienia i kolejność poza nazwami), różnic zero; nazwy Scroll Section bez powtórzeń. Preview nieoglądane.

### 2026-12-28 · Białe logo i linki w pasku na roboczej 4 - ✅ naprawione (we Framerze, NIEOPUBLIKOWANE)
- **Zgłoszenie Piotra:** na roboczej 4 pasek „ustawił się biały” (logo, linki, napisy). Na canvasie to samo było na Work i About, więc usterka była wspólna.
- **Co się działo:** strony miały dobre ustawienie „Navi variant” (Navi black), ale pokazywała się wartość domyślna szablonu Navi-Footer `eXZyJj6ik`, czyli Navi white. Zaczęło się po dodaniu nowej zmiennej w szablonie; że to ona była przyczyną, to przypuszczenie.
- **Poprawka natywna:** domyślny „Navi variant” `KHTnUqNBl` w szablonie to teraz **Navi black** `X9aezXAzQ` (wcześniej Navi white). Home ma jawnie Navi white `UM2pca82o`. Wartości stron ustawione na nowo, żeby się odświeżyły.
- Zmienna szablonu „Navi linia na stopce (krycie)” `EEf_DqcWd` usunięta przy szukaniu przyczyny. Kreska nad stopką ma w `top-bar` na stałe 0,2, tyle co dotąd na każdej stronie. Zmienna komponentu `lekDJrRV0` zostaje.
- ⚠ Po każdej zmianie zmiennych w tym szablonie sprawdzić pasek na wszystkich stronach. Zmiana wartości domyślnej potrafi przestawić stronę, która miała tę samą wartość (Home zmienił się wtedy na czarny i trzeba go było ustawić ponownie).
- ⚠ Preview otwierać przyciskiem play z canvasu. Po wejściu linkiem z `view=preview` strony biorą wartości domyślne szablonu, więc teraz Home ma tam ciemny, niewidoczny pasek.
- Sprawdzone w Preview: robocza 4 na 1200 / 820 / 390 (też powrót w górę i stopka na 820), Home na 1200 / 820 / 390, Work, About i strona pracy z CMS na 1200. Work i About na tablecie i telefonie tylko na canvasie.
- **Białe napisy w pasku nad ciemnym zdjęciem: na razie nie robimy** (Piotr, 2026-12-28). Pasek zostaje ciemny; wracamy do tego tylko, gdy Piotr sam o to poprosi.

### 2026-12-28 · Robocza 4: porządki i mniej stylów tekstu - ✅ wybór Piotra na karcie (we Framerze, NIEOPUBLIKOWANE)
- Zakres z `audyt-robocza-4.md`: A1, A3-A7, C1-C4. Zrzuty z canvasu 3 szerokości porównane przed / po: wysokość strony ta sama na Desktop i Tablet, na Phone -4 px. **Preview niesprawdzone** (przeglądarka na komputerze Piotra niezalogowana do Framera).
- **Warstwy:** usunięty stack „tor napisów” `ZnD2LbTpL`; jego paddingi (160 / 40 / 80, 120 / 24 / 120, 80 / 16 / 96) są na sekcji `RoGdgo7Lo`, wrapper `FFhiuqHjS` leży prosto w sekcji.
- **„kolumna opisu (tor dla sticky)” musi zostać.** Próba usunięcia zmieniała wygląd: prawy padding opisu liczył się do podziału szerokości i zdjęcie zwężało się z 438 do 398 px. Stack odtworzony z tymi samymi ustawieniami, nowe ID `qRa0o9ZDE` (było `fHQUCRMeU`). Nie usuwać go ponownie.
- **Style tekstu 14 → 10.** Usunięte: Serif Place `Gb6x2WXFS`, Sans Breadcrumb `geEDsquVL`, Serif L 2 `N0e6F5vrK`, Sans Link 2 `QpbxdT3t6`.
  - nazwa pracy `ndUCVYkpc`: Serif M (42 / 36 / 32 → 36 / 32 / 30); `scrollMarginTop` -91 / -84 / -79 → -83 / -85 / -76 (wysokość nazwy + 40). Zastępuje zasadę z 27.12, żeby rozmiarów nie ruszać.
  - nazwa miejsca w Location `uELETuAPQ`: Serif Statement (telefon 28 → 22, interlinia 120 → 140 %). Styl jest wyśrodkowany, więc na warstwie jest ręczne wyrównanie do lewej; tag h3 bez zmian.
  - okruszki: Sans (15 → 16 px na Desktop i Tablet), także na tablicy Buttony. Rok „2026”: Sans zamiast Sans Medium.
- „Warsaw, Poland” i „2026” mają token Text Black. Tytuły Previous / Next mają tag p (zostaje jeden H1 i jeden H2 na stronie, bez nagłówków zakładek).
- **Assets:** usunięte szablony robocza 2 `ZHcRxIssE` i robocza 3 `N_JvsmWJG` oraz pole „Maks. szerokość tytułu” w `qlfkiMeCo`. Przed usunięciem sprawdzone: zero użyć.
- Niezrobione: C5 (interlinia Serif M na tablecie), bo zmienia też Home, Work i About, a karta tego nie mówiła; B i D czekają.

### 2026-12-28 · Robocza 4: materiał, pinezka i artykuły - ✅ decyzje Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Materiał:** „Reed” → „Metal, straw, reed” w Specifications (pole Material instancji `sejZ8ScYX`, wpisane na stronie, nie z CMS). Mieści się w jednej linii na 3 szerokościach. W CMS Works (pole Materials, m.in. strona Work) nic nie zmieniane; do uzgodnienia przy przepinaniu szablonu na CMS.
- **Pinezka w Location** ma wskazywać ten sam punkt ryciny co na Work. Sprawdzone: ta sama rycina i 21,51 % / 44,76 % na komputerze, tablecie i telefonie, tak samo we wszystkich wariantach map frame `R9mXNEqJ8`. Nic nie trzeba było zmieniać; położenie nie jest już otwartym pytaniem.
- **Press:** cztery artykuły zostają.

### 2026-12-28 · Robocza 4, telefon: niższe zdjęcie pionowe - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- „na mobile chcę, żeby to zdjęcie nie było takie wysokie”. Ramka `eWAghR3bO` tylko na Phone: proporcja 0.57 → 0.71 (ok. 5:7). Przy szerokości 342 px wysokość ok. 600 → 482 px. Komputer i tablet bez zmian. Wysokość zaproponował Claude, Piotr jej nie podał.
- Obraz `ZV7cdXhVS` na Phone: boki -10 → 0 (mniejsze przybliżenie), kadr w pionie 58 %. Głowa Stwora i stopy Ewy mają po ok. 22 px zapasu, paralaksa ±13 px bez zmian. Niższej ramki nie da się zrobić bez ucinania głowy lub stóp przy tej paralaksie.

### 2026-12-28 · Robocza 4: opis pracy bez zdania o organizatorach - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- Usunięty ostatni akapit „The project is organised by Centrum Myśli Jana Pawła II and Dzielnica Wisła.” w „opis pracy” `rbuJh9V3y` (tekst wpisany na stronie, nie w CMS). Pozostałe dwa akapity i zakładka Partners bez zmian.

### 2026-12-28 · Robocza 4: każda kreska Previous / Next w stacku swojej pracy - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- „lepiej i logicznie byłoby, gdyby każda z tych dwóch kresek była w stacku przynależnym do siebie”. Wrapper `FFhiuqHjS` jest teraz poziomy i ma dwa stacki 1fr: „poprzednia praca (kreska + link)” `k37misFZl` (linia lewa + link `jhXdjN9KJ`) i „następna praca (kreska + link)” `OTJ9j4Spj` (linia prawa + link `Ai4GYPw6G`). W każdym odstęp 24 px między kreską a linkiem.
- Przerwa między stackami 40 px: taka była na stronie w chwili zmiany (wcześniejszy wpis mówi 24), zostawiona bez zmian.
- Usunięte puste stacki „dwie kreski” `V2toqUVrd` i „poprzednia / następna” `ecFXZnBlZ`. Wygląd na zrzutach z canvasu 3 szerokości bez zmian, linki na miejscu. Preview niesprawdzone.

### 2026-12-28 · Nowy ruch stopki na wszystkich stronach, robocza 4 na wspólnym szablonie - ✅ prośby Piotra (we Framerze, NIEOPUBLIKOWANE)
- Piotr o próbie 2: „super to wygląda z tą paralaksą i odkryciem stopki. Chciałbym taki efekt zastosować na wszystkich stronach”. Ostatnia sekcja odjeżdża do góry, stopka jedzie za nią, jej treść z paralaksą i rozjaśnianiem.
- **Wspólny szablon `eXZyJj6ik`** (Home, Work, About, `/work/:slug`): stopka `Ov5Codofq` sticky → **relative**; nowa warstwa `tOo7MRerk` „footer-content (paralaksa)” wokół footer-top i footer-bottom. Efekt natywny Scroll Transform (onInView, koniec ekranu): krycie 0,3 → 1, Y -140 → 0 (Desktop, Tablet landscape), -80 → 0 (Tablet, Phone). Tło i pasek stopki poza tą warstwą.
- **Robocza 4** („stopka taka jak na pozostałych stronach, bez previous/next która zostaje na górze ekranu” i „usuń efekt, w którym pasek nawigacji na początku scrolla jest przez chwilę przypięty”): przepięta z `gPOasLPSY` na wspólny `eXZyJj6ik`. Pasek chowa się od razu przy scrollu w dół i wraca przy scrollu w górę. Previous / Next odjeżdża z treścią: wrapper `FFhiuqHjS` relative, sekcja `RoGdgo7Lo` Fit, odstęp `C16vigL5O` usunięty, dolny padding toru `ZnD2LbTpL` 160 / 120 / 96 px (jak górny na Desktop i Tablet).
- Przy okazji: „Back to Top” na roboczej 4 nie działał (pusty link), ustawiony na `#intro`.
- Usunięte: strony `/work-proba-stopka` i `/work-proba-stopka-paralaksa` z szablonami `N8_0UP9CT` i `mpHE4oUxu`. Szablon `gPOasLPSY` nieużywany, zostaje.
- Sprawdzone w Preview (okno 782 px): Work i Home 1200 / 820 / 390 (na Home przy 820 i 390 sam ruch, nie koniec strony), About i robocza 4 1200 / 1024 / 820 / 390. Niesprawdzone: prawdziwy telefon, Safari, `/work/:slug`.
- ⚠ Pasek bez tła na roboczej 4 przy scrollu w górę nad ciemnym zdjęciem: czarne „Work / About / Contact” prawie niewidoczne. Piotr 2026-12-28: białych napisów na razie nie robimy.
- Zastępuje: „nie używać wspólnego szablonu na stronie pracy, tylko `gPOasLPSY`” (starsze wpisy).

### 2026-12-28 · Robocza 4: zakładka Location z mapą (wariant 3) - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- „sekcja location - wdróż opcje 3”: tekst z lewej, mapa z prawej, link „See on map”. Na telefonie: tekst, mapa, link pod spodem.
- **Budowa:** nowy komponent „Location - miejsce i mapa” `WpO_XwqYO` (warianty Komputer `E4NioL1gD`, Tablet `LRoSKMfSy`, Telefon `LxOvHPZ3L`). Siatka 3 kolumn z tym samym odstępem co ramki Partners, mapa zajmuje dwie. W „Zakładka (akordeon)” nowe opcje „Układ treści”: Location (komputer) / (tablet) / (telefon), instancja `iZ5zwG0eE`. Link to ten sam komponent co tytuły w Press (`qlfkiMeCo`).
- **Treść** w panelu „Zakładki pracy” `sejZ8ScYX`: Location: miejsce / opis / link do mapy / rycina mapy. Puste miejsce chowa zakładkę, pusta rycina chowa ramkę, pusty link chowa „See on map”.
- **Link od Piotra:** https://maps.app.goo.gl/Db7wt9xoohFNDSPW6 prowadzi do Łąk Golędzinowskich (52,2697625; 21,0106149; sprawdzone po adresie przekierowania). To punkt całych łąk, nie samej pracy.
- **Pinezka** jest na sztywno w 21,51 % / 44,76 % ryciny, tak jak na Work (wszystkie 4 ryciny są tam zgrane do tego punktu). Położenie wobec pracy umowne.
- Nowy styl tekstu „Serif Place (roboczy)” `Gb6x2WXFS` (32 / 28 / 28 px).
- ⚠ Po dodaniu pól do „Zakładki pracy” Tablet i Phone miały wartości z Desktopu („Szerokość ekranu” i link telefonu). Przywrócone. Po każdej zmianie pól tego komponentu sprawdzić: Tablet = Tablet, Phone = Telefon + link `/sun-creature-robocza-4#zakladki`.
- Sprawdzone: canvas w 3 szerokościach, lokalny test kodu komponentu 360-1600 px (otwieranie, zwijanie Press, hover, nowa karta). Cała strona w Preview niesprawdzona.

### 2026-12-28 · Zakładka Location: 4 układy z mapą na pełnych makietach Desktop w Figmie - ✅ Piotr wybrał układ 3 („wdróż opcje 3”)

- Sekcja `1114:2`, na prawo od aktualnych makiet (sekcję `1096:632` Piotr sam przeniósł wyżej, na y -26741). 1. panorama i trzy kolumny `1114:4`; 2. mapa w rysowanej ramce `1114:285` (polecana); 3. tekst z lewej, mapa z prawej `1114:561`; 4. mapa od krawędzi do krawędzi z kafelkiem `1114:837`.
- **Mapa:** ta sama rycina i pinezka co w Locations na Work (makieta Work `1025:306`, `1025:307`). Położenie pinezki jest umowne, niepotwierdzone (framer-map.md).
- **Link „See on map” (od Piotra, 28.12):** https://maps.app.goo.gl/Db7wt9xoohFNDSPW6 - podpięty w trzech aktualnych makietach. Claude go nie otwierał (blokada sieci), cel do kliknięcia przez Piotra.
- **Układ 3 w aktualnych makietach:** Desktop `1115:2`, Tablet `1115:15`, Mobile `1115:28`. Tekst z lewej, mapa w rysowanej ramce z prawej; na telefonie mapa pod tekstem, powiększona i ucięta z prawej, link pod mapą. Framer wdraża wątek „Zbuduj czystą wersję Sun Creature (robocza 4)”. Przed zmianą: historia wersji Figmy, „Przed wstawieniem układu 3 Location”.

### 2026-12-27 · Robocza 4: Stwór pod cytatem, Press w ramkach, bez „All works”, bez postoju Details - ✅ prośby Piotra (we Framerze, NIEOPUBLIKOWANE)
- **Postój Details Section cofnięty** („jednak tego nie chcę”). Wyższe zdjęcie, przyklejony opis i animacja tekstów zostają.
- **„All works” między Previous i Next usunięte** („usun przycisk all works”) we Framerze i w makietach Desktop i Tablet (na telefonie w makiecie go nie było). Okruszek All Works u góry strony zostaje.
- **Stwór:** „grafika pracy (rysunek liniowy)” `XbMTjqeDm` w wrapperze `AQBBTY9DQ`, wymiary i odstępy z makiety. Trzy pliki SVG z różną grubością kreski: `content/grafiki/statement/`. Bez animacji. Sekcja ma nadal wysokość 76 / 60 / 56 vh, treść stoi teraz przy dole (End, padding dolny 5 / 5 / 4), więc na wyższym ekranie rośnie odstęp nad cytatem, a Stwór zawsze stoi tuż nad zdjęciem.
- **Press:** komponenty „Link z ikoną (Press)” `qlfkiMeCo` (hover: podkreślenie 1 px i strzałka 2 px w górę i w prawo, klikany tytuł z ikoną) oraz „Press - pozycja (ramka)” `QWksBOS9e` (warianty Ramka A i B różnią się tylko rysunkiem linii). W „Zakładka (akordeon)” nowe opcje kontrolki „Układ treści”: Press (komputer) / (tablet) / (telefon).
- **Treść Press** wpisuje się w panelu instancji „Zakładki pracy” `sejZ8ScYX`: miejsce na 6 pozycji, po 6 pól (tytuł, tytuł w dwóch liniach, link, rodzaj, źródło, data). Pusty tytuł chowa ramkę, pusty tytuł 1 chowa całą zakładkę. Dawne pola „Press: etykieta / treść” usunięte.
- **Tytuł nie łamie się sam** (Framer nie umie wtedy trzymać ikony przy tekście). Długie tytuły, od ok. 32 znaków, wpisać z ręcznym podziałem linii w polu „tytuł w dwóch liniach (tablet i telefon)”; na komputerze jedna linia mieści ok. 55 znaków.
- Wstawione cztery pozycje z makiety z prawdziwymi linkami (`content/awards-press.md`), w nowej karcie. Filmu nikt nie obejrzał, jego daty nie znamy.
- Sprawdzone: canvas w 3 szerokościach i lokalny test kodu komponentu (360-1600 px: otwieranie, hover, nowa karta, zwijanie). Cała strona w Preview niesprawdzona.

### 2026-12-27 · Robocza 4: dwie kreski nad Previous / Next zamiast jednej - ✅ prośba Piotra (we Framerze i w Figmie, NIEOPUBLIKOWANE)
- „długą kreskę na całą szerokość kolumny przedziel na dwie kreski, każda po pół szerokości głównej kolumny, z gapem po środku”. Przerwa 24 px, jak między kolumnami w Details section, na komputerze, tablecie i telefonie.
- Framer: stack „dwie kreski” `V2toqUVrd` (gap 24) → „linia lewa” `qmeMxtMCQ` i „linia prawa” `O8qPhTwOs`. Ten sam rysunek, przyłożony do lewej i do prawej, więc kreski nie są identyczne. Grubość i krycie 40 % bez zmian.
- Figma, aktualne makiety: Desktop `1096:181` + `1109:62`, Tablet `1096:393` + `1109:65`, Phone `1096:597` + `1109:68`.

### 2026-12-27 · Statement section: Stwór pod cytatem, na środku, nad zdjęciem - ✅ ułożenie Piotra („takie ulozenie grafiki jak zrobilem na wariancie 2”); we Framerze zrobione 2026-12-27 (wpis wyżej)

- Piotr sam przestawił grafikę w wariancie 2 (`1108:265`, grafika `1108:507`). To wzór, nie nadpisywać.
- **Aktualne makiety:** grafika Desktop `1109:2`, Tablet `1109:22`, Mobile `1109:42`. Wysokość rysunku 215 / 188 / 160 px, kreska 1,4 / 1,4 / 1,3 px, odstęp od tekstu 69 / 60 / 48 px, od zdjęcia 5 / 5 / 4 px (tak ustawił Piotr na komputerze), odstęp nad tekstem 229 / 229 / 168 px.
- Wysokość sekcji: 608 / 561 / 473 px. Tablet był 648, skrócony, żeby odstępy były jak na komputerze. Tablet i telefon to dopasowanie Claude, do oceny Piotra.
- Przed zmianą: historia wersji Figmy, „Przed wstawieniem Stwora pod cytatem”.

### 2026-12-27 · Robocza 4: Details Section stoi przez 300 px scrolla po dojechaniu do dołu zdjęcia - ❌ COFNIĘTE tego samego dnia (Piotr: „jednak tego nie chcę”), warstwy usunięte
- Tylko komputer (od 1200 px), natywnie, bez kodu. Tablet i telefon wyglądają jak wcześniej.
- Dlaczego nie „sticky na całej sekcji”: wysokość zdjęcia zależy od szerokości okna (768 px przy 1200, 1104 px od 1680), a Top przyjmuje tylko stałe px, więc postój wypadałby w różnych miejscach. Zamiast tego przykleja się dolna krawędź zdjęcia.
- Budowa w wrapperze `Myy1UPk31`: „kolumna zdjęcia (tor dla sticky)” `pqaCb6Neo` → „rozpórka (wysokość zdjęcia)” `w9gjNrRVU` (proporcja 0,57, musi być taka sama jak ramki zdjęcia) · „zaczep zdjęcia (sticky)” `IQfQRJsHw` (1 px, Top 526, wyrównany do dołu, więc ramka `eWAghR3bO` wystaje z niego w górę) · „postój sekcji (długość scrolla)” `u84tMxtj1` (300 px). Na Tablet i Phone rozpórka i postój ukryte, zaczep zwykły (relative, auto).
- **Zmiana długości postoju:** tylko wysokość `u84tMxtj1`. **Top 526** = 100 (Top opisu) + 426 (wysokość opisu). Przy innej długości opisu (kolejne prace, CMS) trzeba go przeliczyć.
- Opis ma 492 px przy 1200, 426 przy 1280-1440 i 393 od 1470. Dlatego równo z dołem tekstu jest przy 1280-1440; od 1470 px zdjęcie staje 33 px niżej niż koniec tekstu, a przy 1200 ok. 66 px wyżej (tam tekst rusza pod koniec postoju). Po postoju wszystko się wyrównuje.
- Sprawdzone lokalnie na kodzie wygenerowanym przez Framera z kopii samej sekcji (kopia usunięta), okna od 1200 × 900 do 2560 × 1300 oraz niskie 1366 × 650 i 1280 × 560: postój, sticky opisu, trzy teksty po kolei, paralaksa bez pustych krawędzi. Cele animacji podpięte w teście ręcznie. Cała strona w Preview niesprawdzona. Zdjęcie w ramce przesuwa się podczas postoju jeszcze o maks. ok. 8 px (paralaksa).

### 2026-12-27 · Statement section: 5 pomysłów na grafikę Słonecznego Stwora przy cytacie, Desktop w Figmie - ✅ wybrany 2 w ułożeniu Piotra (wpis wyżej)

- Prośba Piotra. Sekcja `1108:2`, na prawo od aktualnych makiet (propozycje Press i Specifications przesunięte dalej w prawo), pełne strony: 1. znak nad cytatem `1108:4`; 2. stoi na zdjęciu `1108:265` (polecany); 3. wschód zza zdjęcia `1108:526`; 4. cytat w grzywie `1108:777`; 5. pasterz chmur `1108:1023` (chmury i deszcz dorysował Claude).
- Wysokość sekcji: 1 i 2 bez zmian (608), 3: 800, 4: 880, 5: 760. Rysunek z `content/grafiki/kafelki-locations/sloneczny-stwor.svg`, kreska 1,2-1,5 px niezależnie od skali.
- Wcześniej (24.12) Piotr prosił o inne miejsce rysunku niż pod wyśrodkowanym tekstem; pomysł 3 jest najbliżej tamtego układu.
- To szablon dla wszystkich prac: 1 i 2 da się powtórzyć z rysunkiem każdej pracy, 3-5 wymagają osobnego rysowania. Aktualne makiety i Framer bez zmian.

### 2026-12-27 · Zakładka Press: układ 2 (ramki), tytuł jest linkiem z ikoną - ✅ decyzja Piotra („press - wariant 2 ale tytuł musi być linkiem i miec przy sobie ikonę”); we Framerze zrobione 2026-12-27 (wpis wyżej)

- **W trzech aktualnych makietach:** Desktop `1106:2`, Tablet `1106:35`, Mobile `1106:72`. Komputer i tablet dwie ramki w rzędzie, telefon jedna pod drugą. Tytuł szeryfem 24 / 24 / 22 px (Serif S), pod kreską źródło, rodzaj i data 14 / 14 / 13 px (na tablecie i telefonie w dwóch liniach).
- **Ikona (wybór Claude, do oceny Piotra):** jedna dla wszystkich materiałów, strzałka ukośna Lucide arrow-up-right. Piotr: „ikona musi być trochę większa”, więc powiększona z 18 na 24 px (sama strzałka 10,5 px, kreska 1,2 px). Odstęp: auto layout z **gap 8 px** między tytułem a ikoną 24 px, tak jak Piotr sam ustawił w `1106:5` („gap miedzy tytulem a strzałką 8px”); widoczna przerwa to ok. 15 px, bo ikona ma własny margines. Przy tytule w dwóch liniach stoi przy ostatniej.
- **Hover (propozycja Claude):** podkreślenie tytułu 1 px przez opacity i strzałka 2 px w górę i w prawo. Plansza stanów `1106:109`. We Framerze to komponent, bo styl linku nie zmienia ikony (design-system.md).
- Artykuły nadal przykładowe, niezatwierdzone. Stary wygląd: historia wersji Figmy, „Przed wstawieniem układu 2 Press”.

### 2026-12-27 · Zakładka Press: 4 układy na pełnych makietach Desktop w Figmie - ✅ wybrany układ 2 (wpis wyżej)

- Sekcja `1104:2`, na prawo od aktualnych makiet (propozycje Specifications przesunięte dalej w prawo). 1. cztery kolumny z pionowymi kreskami `1104:4`; 2. ramki jak w Partners, dwie w rzędzie `1104:233`; 3. lista wierszy na całą szerokość `1104:463` (polecana: długie tytuły i dowolna liczba pozycji); 4. dwie kolumny do lewej `1104:696`.
- **Treść jest przykładowa**, Piotr jej nie zatwierdził: cztery pozycje z `content/awards-press.md`. Film nie ma daty, bo jej nie znamy. Tytuły zostały po polsku, rodzaj i data po angielsku.

### 2026-12-27 · Nie publikować, dopóki Piotr sam nie poprosi - ✅ decyzja Piotra
- „no i oczywiscie nie publikuj juz”. Odwołuje stałą zgodę z 2026-12-25 na publikowanie ED Official po każdej zmianie. Dotyczy też ED robocze. Zasada zapisana w `CLAUDE.md` projektu.

### 2026-12-27 · Robocza 4: nowe zdjęcie pionowe obok opisu - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)
- `ZV7cdXhVS`: nowy plik „stwór 3 pion dlugi.jpg” (ta sama scena, więcej nieba i trawy), zmniejszony do 2400 × 4213 px. Alt bez zmian.
- Ramka `eWAghR3bO`: proporcja 0,67 → 0,57 na wszystkich szerokościach. Powód: w ramce 2:3 nowe zdjęcie byłoby przycięte prawie do starego kadru. Wybór Claude, do oceny Piotra; cofnięcie = `aspectRatio` 0.67. Paralaksa i przypięty opis bez zmian w ustawieniach.
- Stare zdjęcie (`xGfcckXogOhxgWxjRnWInwI0hX4.jpg`) zostało w CMS Works, praca Słoneczny Stwór, pole `P_XvYd11f`. Celowo nie ruszone.
- Sprawdzone na zrzutach z canvasu (komputer, tablet, telefon); paralaksa nie była oglądana w Preview.

### 2026-12-27 · Otwarcie jednej zakładki zwija poprzednią, robocza 4 - ✅ prośba Piotra („zrób”); 🟡 NIEOPUBLIKOWANE (limit transferu)

- **Nowy komponent „Zakładki pracy” `wI8ReI3Da`**, natywnie, bez kodu. Zawiera cztery instancje „Zakładka (akordeon)” `JXG_7P92N` i dolną kreskę. Na stronie jedna instancja `sejZ8ScYX` w wrapperze `BF7KwJrQK` (Tabs section `xUq0l0Ony`); stare osobne zakładki `hbd3l2Vm0`, `cULFz9ZPK`, `A_hq0hehp`, `WnJSlvMqj` i linia `I_1TuAFNb` usunięte ze strony.
- **Warianty:** Wszystko zamknięte `FF9KSj0kc`, Otwarte: Partners `XHlmrzfUq`, Specifications `pJnmzSnCE`, Press `IJKoMIEsx`, Location `a55Oc1Xfr`. Klik w nagłówek przełącza cały komponent na wariant tej zakładki, klik w otwartą wraca do zamkniętych. Nowa zakładka = nowa instancja w środku + nowy wariant.
- W `JXG_7P92N` wiersz ma teraz dwie akcje: własne przełączanie (dla starych stron, np. robocza 3) i zdarzenie „Klik” `AgbZULCpD` dla komponentu nadrzędnego. Nie usuwać żadnej.
- **Treść (szablon, CMS):** wszystkie logotypy, role i teksty to kontrolki instancji `sejZ8ScYX`, do podpięcia pod CMS. Puste pole chowa zakładkę: Partners bez logo 1, Specifications bez wartości 1, Press / Location bez treści. Loga nie mają wartości domyślnej, bo puste pole pokazywałoby logo z tej pracy.
- **„Szerokość ekranu” `NLae6c7HO`** (Komputer / Tablet / Telefon) ustawia naraz odstępy ramek i kolumn oraz układ 2 × 2. Na każdym breakpoincie musi być ustawiona właściwa.
- Bez zmian: pojawianie się zakładek po kolei (Appear), brak kreski nad Partners, przejście 0,5 s, Flow na wrapperze, sekcji i main.
- **Sprawdzone:** wygląd na zrzutach z Framera (3 szerokości) oraz klikanie w prawdziwym kodzie komponentu uruchomionym lokalnie (bez żywej strony): zawsze najwyżej jedna otwarta, zwijanie i rozwijanie idą równocześnie. Sposób na test bez transferu: `api.components.url(id)` → pobrać moduł, zbudować z paczką `unframer`. Na całej stronie sprawdzić po publikacji.
- **Kliknięty nagłówek zostaje na ekranie (telefon)** - 🟡 próba, decyzja koordynatora, do oceny Piotra. Bez tego po zwinięciu wyższej zakładki nagłówek uciekał o ok. 670 px do góry (komputer 330, tablet 450; tam zostawione bez zmian). Teraz, tylko gdy zwija się zakładka powyżej klikniętej, strona płynnie przewija się do początku listy zakładek.
  - Natywnie: zwykły link Framera do sekcji. Wrapper `BF7KwJrQK` ma ID `zakladki` i na telefonie Scroll Margin 60 px (wysokość górnego paska). Link płynie: instancja `sejZ8ScYX` „Telefon: link do początku zakładek” `ng0wVfreN` (ustawiony tylko na Phone) → „Link nagłówka” `WY35qJzI2` w `JXG_7P92N`, podpięty tylko w wariantach, w których otwarta jest zakładka powyżej.
  - Celem jest początek listy, a nie kliknięty nagłówek, bo ten jest w trakcie animacji i przewijanie trafiałoby w stare miejsce.
  - Skutki uboczne: adres dostaje końcówkę `#zakladki`; nagłówek w trakcie ruchu najpierw lekko opada, potem wraca do góry.
  - Cofnięcie: wyczyścić to jedno pole na Phone. **Na nowej stronie (szablon, CMS) ustawić link na jej własną sekcję `zakladki`.**
  - Sprawdzone lokalnie w kodzie komponentu z routerem Framera (390 x 844, Chromium): otwarty nagłówek był widoczny w każdej próbie. Nie sprawdzone w Safari na iPhonie ani na całej stronie.

### 2026-12-27 · Partners bez górnej kreski, robocza 4 - 🟡 próba na prośbę Piotra („może bez górnej kreski w sekcji partners”), czeka na ocenę; NIEOPUBLIKOWANE

- Zniknęła pozioma kreska na samej górze listy zakładek, nad „Partners”, na trzech szerokościach. Kreski między zakładkami, ramki i kreska nad rolą bez zmian. Rozumienie „górnej kreski” jest nasze, Piotr może mieć na myśli inną.
- Komponent `JXG_7P92N`: nowa kontrolka „Kreska na górze” `jCHtF_Z0z` (domyślnie włączona), w Partners wyłączona. Powrót: włączyć ją.
- Aktualne makiety w Figmie: ukryte warstwy `1096:83` / `1096:295` / `1096:506`.

### 2026-12-27 · Specifications w układzie 2 (cztery kolumny) we Framerze, robocza 4 - ✅ prośba Piotra („wdróż propozycję numer 2”); 🟡 NIEOPUBLIKOWANE (limit transferu)

- Komputer i tablet: cztery kolumny z pionowymi, rysowanymi kreskami. Telefon: 2 × 2 (Artists, Material / Year, Status). Makiety w Figmie: `1101:26` / `1101:38` / `1101:53`. Sprawdzone na zrzutach z projektu (otwarta zakładka, 3 szerokości); klik na żywo do sprawdzenia po publikacji.
- **Świadoma różnica względem makiety:** wartość ma istniejący styl Serif S (24 / 24 / 22) zamiast 26 / 22 / 22, żeby nie dodawać nowego stylu.
- **Komponent `JXG_7P92N`, natywnie:** nowa kontrolka **„Układ treści”** `Uf71L_j4U`: Lista (domyślnie) / Ramki (partnerzy) / 4 kolumny / Kolumny 2 × 2 (telefon). To ona włącza teraz ramki partnerów, a nie samo Logo 1 (nazwa kontrolki skrócona do „Logo 1”). Partners ma „Ramki”, Press i Location „Lista”.
- Nowa warstwa „kolumny” `p3bJ7u9hN` w „treść”: „para 1” `ViD27LRaR` i „para 2” `I4kKbopMs`, a między nimi „nowy rząd (tylko 2 × 2)” `OSCMg7xan`, który na telefonie zrzuca drugą parę niżej. Kierunek stacka sterowany zmienną nie działa (sprawdzone znowu), stąd ta warstwa. Mała warstwa „odstęp (centruje wartość)” w każdej kolumnie trzyma jednolinijkową wartość na środku, a etykiety w jednej linii.
- Liczba „Kolumny: odstęp wokół wartości” `ebDJY3oOE`: 25 / 16 / 17. „Układ mobilny” przy kolumnach włączony na każdej szerokości (chowa pustą lewą połowę). Wartość ma maks. szerokość 160 px; imiona i nazwiska z twardą spacją.
- Pusta wartość chowa kolumnę. Układ jest pomyślany na cztery informacje; przy trzech ostatnia zajmie połowę szerokości.

### 2026-12-27 · Solar Creature robocza 4, Specifications: Status zamiast Dimensions - ✅ prośba Piotra (we Framerze, NIEOPUBLIKOWANE)

- Wiersz Dimensions usunięty (Piotr: niektóre rzeźby ciężko zmierzyć). W jego miejsce „Status: Permanent installation” (Piotr: „Na stałe”, „dawaj permanent installation”). Kolejność: Artists, Material, Year, Status. Dotyczy też innych prac: bez Dimensions, ze Statusem.
- Czeka na publikację razem z ramkami Partners (limit transferu w ED Official). Po publikacji sprawdzić zakładkę.
- Katalog wystawy i strona Centrum nie podają, jak długo praca stoi. Wstęp katalogu mówi jednak o „założonej zmienności i efemeryczności prac” - zgłoszone Piotrowi.
- Materiał w katalogu: konstrukcja spawana z prętów i profili metalowych, wiązki słomy i trzciny, maska. Na stronie było tylko „Reed”; Piotr 28.12: „Metal, straw, reed”.
- Zakładka Location (Piotr, 27.12, na rozmowie): na razie tylko dla 4 prac, które mają lokalizację w terenie.

### 2026-12-27 · Figma: aktualne makiety strony projektu osobno na górze i 4 propozycje Specifications - ✅ Piotr wybrał układ 2 (cztery kolumny z pionowymi kreskami)
- **Aktualne makiety** (prośba Piotra): sekcja „AKTUALNE - strona projektu” `1096:632` na samej górze strony `961:3`, od lewej Desktop `1068:904`, Tablet `1068:1216`, Mobile `1068:1528` (te same ID co wcześniej). Mają układ Partners 10B i w Specifications „Status: Permanent installation” w miejscu Dimensions. Wszystko niżej, pod napisem „STARSZE MAKIETY I PROPOZYCJE (nieaktualne)”, to archiwum; nic nie usunięto.
- **Propozycje Specifications, Desktop** (sekcja `1096:638`, na prawo od aktualnych), każda z otwartą zakładką Partners u góry i Specifications pod nią (kolejność jak w aktualnych makietach, poprawka Piotra: „partners jest nad specifications”): 1. ramki jak w Partners `1096:703`; 2. cztery kolumny z pionowymi kreskami `1096:764`; 3. trzy kolumny równo pod ramkami Partners `1096:823` (polecana; materiał i rok razem: „Reed, 2026”); 4. cztery kolumny do lewej `1096:885`. Piątą (wiersze na całą szerokość) Piotr kazał usunąć. **Pełne makiety Desktop** obok, od lewej: 1 `1096:1222`, 2 `1098:2`, 3 `1096:953`, 4 `1098:273`.
- **Kolejność zakładek bez zmian: Partners, Specifications, Press, Location.**
- **Wybrany układ 2 jest w trzech aktualnych makietach** (treść: Desktop `1101:26`, Tablet `1101:38`, Mobile `1101:53`): komputer i tablet cztery kolumny, telefon 2 × 2 (Artists, Material / Year, Status) z pionową kreską w każdym rzędzie. Wartość szeryfem 26 / 22 / 22 px, etykieta 14 / 14 / 13 px. Framer wdraża wątek „Zbuduj czystą wersję Sun Creature (robocza 4)”. Stary wygląd makiet: historia wersji Figmy, „Przed wstawieniem układu 2 Specifications”.

### 2026-12-27 · Partners z ramkami (10B) we Framerze, robocza 4 - ✅ zgoda Piotra („tak”); 🟡 NIEOPUBLIKOWANE, publikacja zablokowana limitem transferu

- **Blokada publikacji ED Official:** darmowy plan ma 5 GB transferu na miesiąc, zużyte 5,105 GB (3,9 GB tylko 27.12). Ok. 4,8 GB to automatyczne przeglądarki Claude (HeadlessChrome) na żywej stronie, najwięcej film `XiCzw1IX…mp4` (1,9 GB). Odblokowanie: plan Basic (50 GB) albo 1 stycznia. Przekroczenie dwa miesiące z rzędu wyłącza stronę (https://www.framer.com/help/articles/understanding-bandwidth-usage/). Czeka na decyzję Piotra.
- **Zasada dla wątków:** sprawdzać na screenshotach z Framera; żywą stronę otwierać automatem jak najrzadziej i z zablokowanymi filmami i zdjęciami.
- **Komponent `JXG_7P92N`, natywnie:** nowa warstwa „partnerzy (ramki)” `NhA9lM1Gm` w „treść”, w niej „ramki” `d7DJvMjAM` (poziomy stack z Wrap) i ramki 1-3 `gPqjULcMQ` / `o867pdhhR` / `OoM9Y2667` (1fr, min. 236 px). Dzięki temu trzy stoją obok siebie na komputerze i tablecie, jedna pod drugą na telefonie, a jedna sama zajmuje całą szerokość. Dwie dzielą szerokość na pół (układ dla 2 nieomówiony z Piotrem).
- **Ramka:** cztery osobne linie SVG (18 %), które się przycinają, a nie rozciągają, więc grubość jest zawsze ta sama. Kreska nad rolą 0,75 px, 13 %.
- **Kontrolki:** „Logo 1 (włącza ramki)” `R0N75jbZd`, Logo 2, Logo 3; role = Etykieta 1-3; pod ramkami Etykieta 4 / Wartość 4 („Co-funded by”). Nowe liczby: skala logo `eeOBF8Wak` (1 / 0,79 / 0,86), odstęp wokół logo `LdSinz7Nu` (46 / 19 / 20), wokół roli `Ho_IEyzHW` (20 / 13 / 13), między ramkami `KQpZKR1cl` (24 / 16 / 12). Przy ramkach „Układ mobilny” ma być włączony na każdej szerokości (chowa pustą lewą połowę). Padding i gap przyjmują tylko zmienne typu liczba.
- **Wysokość logotypów jest stała dla miejsca:** 57 / 66 / 82 px. Przy szablonie CMS trzeba przygotować pliki logo pod te wysokości.
- Usunięte jako nieużywane: stare warstwy logotypów `Zvsz3fz2i`, `BQJg6CyiA`, `z9lGRHfix` i pole „Logo na telefonie” `A5WIWcCDA`. Specifications, Press i Location bez zmian. Sprawdzone na canvasie (3 szerokości, zamknięte i otwarte, 1, 2 i 3 partnerów); klik na żywo do sprawdzenia po publikacji.

### 2026-12-27 · Zakładka Partners: wybrany układ 10B (rysowane ramki, rola pod logotypem) - ✅ decyzja Piotra
- Trzy ramki 3:2 kreską jak rysowana ręcznie, w środku logotyp, delikatna kreska i pod nią rola. Bez pisanych nazw instytucji. Figma: `1090:276`, cała strona `1090:312`; szczegóły w `partners-inspiracje.md`.
- Desktop zaakceptowany (22:26). Tablet (`1094:2`), telefon (`1094:239`) i wersja z jednym partnerem są w Figmie, czekają na ocenę Piotra. Framer jeszcze niezrobiony.
- **Różna liczba partnerów (Piotr):** jeden partner = jedna ramka na szerokość wszystkich trzech. Czy treść w niej do lewej, czy na środku: do ustalenia.

### 2026-12-27 · Zakładka Partners: układ 10 z rysowanymi ramkami (10A, 10B) - ✅ wybrane 10B (wpis wyżej)
- Prośba Piotra: lepsze proporcje ramek (3:2), kreska jak rysowana ręcznie, podpis roli w środku nad (10A) lub pod (10B) logotypem. ID: `partners-inspiracje.md`. Framer i aktualna makieta bez zmian.

### 2026-12-27 · Zakładka Partners: druga runda układów (7-11) i podgląd na całej stronie - 🟡 czeka na wybór Piotra
- Bez pisanych nazw instytucji (są w logotypach), równe pola, pionowe kreski lub ramki. Cztery układy wstawione do kopii całej strony Desktop w Figmie. ID: `partners-inspiracje.md`. Framer i aktualna makieta bez zmian.

### 2026-12-27 · Zakładka Partners: 6 układów na Desktop w Figmie - 🟡 czeka na wybór Piotra
- Na lewo od makiety Desktop strony projektu; ID, opis i przykłady z sieci: `partners-inspiracje.md`. Framer i aktualne makiety bez zmian. Tablet i telefon dopiero po wyborze.

### 2026-12-27 · Solar Creature robocza 4: nazwa pracy w stylu „Serif L 2” - naprawiony drugi H1 (opublikowane, wersja `11f058965`)

- Nowy styl „Serif L 2” `N0e6F5vrK` (42 / 36 / 32, 120%), najpewniej zrobiony przez Piotra, użyty tylko w „nazwa pracy” `ndUCVYkpc`. Rozmiarów i nazwy nie ruszać.
- Styl miał tag h1, więc na stronie były dwa H1. Zmienione na h2 w stylu i w warstwie. Na żywo znów jeden H1.
- Start animacji zależy od wysokości nazwy (wysokość + 40 px): `scrollMarginTop` nazwy -98 / -88 / -84 → -91 / -84 / -79. Przy każdej zmianie rozmiaru nazwy przeliczyć ponownie.

### 2026-12-27 · Solar Creature robocza 4: opis pracy 22 / 20 / 18 px, interlinia 150% - ✅ prośba Piotra (opublikowane, wersja `f1594f952`)

- Styl „Serif XS robocze” `dF0AvVlI9`: komputer 20 → 22, tablet 18 → 20, telefon 18 bez zmian; interlinia 140% → 150% wszędzie. Odstęp akapitów 12 i Max Width 800 / 800 / 340 bez zmian.
- Piotr zgodził się na 22 px i 150% na komputerze i zapytał o pozostałe rozmiary; tablet i telefon dobrał Claude. Powód: strony z szeryfowym opisem mają 19-30 px i 140-160% (`opis-pracy-inspiracje.md`), a Instrument Serif jest wąski i wygląda na mniejszy.

### 2026-12-27 · Solar Creature robocza 4: pod nazwą miejsce i rok, autorzy w Specifications - ✅ prośba Piotra (opublikowane, wersja `277e1f453`)

- Wzór: przykład 2 (Thomas Dambo). „podpis” `QcP6FOB9v`: linia 1 „lokalizacja” `DL6YheCVv` „Warsaw, Poland” (styl Sans), linia 2 „rok” `DoOJYy2MW` „2026” (styl Sans Medium, grubość 500). Zastępuje układ „2026 · Warsaw, Poland” z tego samego dnia. Miejsce przeszło ze stylu Sans Breadcrumb (15) na Sans (16), żeby obie linie były tej samej wielkości; na telefonie 14 i 15.
- Warstwa „autorzy” usunięta spod nazwy (Piotr: „nie dawajmy tych autorów”). Autorzy są w zakładce Specifications jako pierwszy wiersz: Artists - Ewa Dąbrowska, Jan Sajdak (Piotr: „Możesz przenieść”). Potem Material, Year, Dimensions jak dotąd.
- Komponent „Zakładka (akordeon)” `JXG_7P92N` ma teraz 4 wiersze: nowe pola „Etykieta 4” `bfbCuTxDI` i „Wartość 4” `jaNqzwSvc`, warstwa „wiersz 4” `r5UbAshaF`. Pusta wartość = wiersz ukryty, więc inne zakładki bez zmian.

### 2026-12-27 · Robocza 4, zakładka Partners: bez znaku „instytucja kultury m.st. Warszawy” - ✅ decyzja Piotra
- Zostają tylko trzy logotypy: Centrum Myśli Jana Pawła II, Dzielnica Wisła, Zarząd Zieleni. Zastępuje wcześniejsze „znak zostaje”. Wiersz tekstu „Co-funded by: City of Warsaw…” bez zmian.
- Nowy plik `content/logo/klienci/cmjp2-black.svg`: ta sama grafika, wycięta tylko część JP2. Stary `cmjp2-warszawa-black.svg` zostaje w repo, na stronie nieużywany.
- Komponent `JXG_7P92N`: szerokość pierwszego logo 280 → 152 px (`Zvsz3fz2i`), na telefonie 260 → 138 px (`fMN8AWJHm`). Dzięki temu trzy logotypy stoją w jednym rzędzie na komputerze, tablecie i telefonie; dopiero przy 360 px przechodzą do dwóch rzędów.

### 2026-12-27 · Solar Creature robocza 4: w podpisie najpierw rok, potem miejsce - ✅ prośba Piotra (opublikowane, wersja `ad2ad3380`)

- „Warsaw, Poland · 2026” → „2026 · Warsaw, Poland”, wszystkie breakpointy. Warstwa `DL6YheCVv` nazywa się teraz „rok · miejsce”. Ta sama kropka; spacja włosowa (U+200A) przeszła na lewą stronę kropki, żeby odstępy wyglądały równo.
- **Stan zastany na canvasie (zmienione poza tym wątkiem, najpewniej ręcznie przez Piotra):** „Serif XS robocze” 20 / 18 / 18, odstęp akapitów 12 na wszystkich, Max Width opisu 800 / 800 / 340. Nie przywracać starszych wartości (22 / 20 / 18, 40 / 40 / 24, 560).

### 2026-12-27 · Robocza 4: zakładka „Client” nazywa się „Partners” - ✅ decyzja Piotra
- Nagłówek i nazwa warstwy: „zakładka: Partners” (`hbd3l2Vm0`), na wszystkich rozmiarach; opublikowane i sprawdzone na żywo. Starsze wpisy mówią jeszcze „zakładka Client”, chodzi o tę samą.
- **Maila do Zarządu Zieleni o akceptację logotypu nie przygotowujemy** (Piotr: „Nie przygotowuj mi żadnego maila”). Nie wracać do tego bez jego prośby.

### 2026-12-27 · Praca nazywa się po angielsku „Solar Creature” (dawniej „Sun Creature”) i ma nowy opis - ✅ prośba Piotra (opublikowane, wersja `45a53aa49`)

- **Nazwa:** w całym ED Official „Sun Creature” → „Solar Creature”: robocza 4 (H1, breadcrumb, nazwa w Details, alt zdjęcia), Work (Grid, List, dymki na mapie w „map frame”), `/work-proba-stopka`, CMS (Title (EN) i alty rysunków). Polska nazwa „Słoneczny Stwór” bez zmian. Starsze wpisy w tym pliku mówią jeszcze „Sun Creature” - to ta sama praca.
- **Bez zmian celowo:** adres `/sun-creature-robocza-4` (Piotr go używa; docelowy adres będzie z CMS, slug `sloneczny-stwor`). ED robocze nietknięte.
- **Opis w Details** (`rbuJh9V3y`, warstwa nazywa się teraz „opis pracy”): trzy akapity w miejsce tekstu roboczego. Styl „Serif XS robocze” bez zmian. Zawijanie „balance” → „pretty” (balance działa tylko na krótkich tekstach), twarde spacje po krótkich słowach. Telefon miał własną kopię tekstu - zdjęta, teraz bierze tekst z desktopu (zostało tylko Max Width 340).
- **Odstęp akapitów na telefonie:** „Serif XS robocze” 0 → 24 px, bo trzy akapity zlewały się w jeden blok (wybór roboczy Claude, Piotr jeszcze nie potwierdził; wersja `409b75b24`). Komputer i tablet zostają na 40 px.

- **Sprawdzone na żywo:** starej nazwy nie ma nigdzie (Home, Work, About, robocza 4; 4 szerokości), tytuł w 1 linii od 320 px, trzy teksty pojawiają się po kolei i zostają. Sticky: na komputerze opis (ok. 517 px + 100 od góry) mieści się od wysokości okna ok. 620 px; niżej dół widać dopiero pod koniec sekcji. Na tablecie 810 opis (538 px) jest wyższy niż zdjęcie (442 px), więc tam praktycznie się nie przykleja.

Tekst Piotra (oryginał):

> One of six installations created for “Changes Happen in Silence and Light. New Art by the Vistula”. Located at Łąki Golędzinowskie near Pawilon Edukacyjny Kamień.
>
> Conceived as a site-specific work, the installation exists in direct relation to the riverside landscape. Within the project, the Vistula is treated not simply as a background but as an active component, while weather and natural processes become part of how the works are experienced.
>
> The project is organised by Centrum Myśli Jana Pawła II and Dzielnica Wisła.

Tekst na stronie (wygładzony; ostatnie zdanie usunięte 2026-12-28):

> One of six installations created for “Changes Happen in Silence and Light. New Art by the Vistula”, set in the riverside meadows of Łąki Golędzinowskie, near Pawilon Edukacyjny Kamień.
>
> The work was conceived for this site and exists in direct relation to the river landscape. Here the Vistula is not a backdrop but an active part of the project, and weather and natural processes shape how the installation is experienced.
>
> The project is organised by Centrum Myśli Jana Pawła II and Dzielnica Wisła.

### 2026-12-27 · Robocza 4, zakładka Client: trzy logotypy - ✅ prośba Piotra; 🟡 role instytucji do potwierdzenia przez Ewę
- **Piotr:** trzej partnerzy: Centrum Myśli Jana Pawła II, Dzielnica Wisła, Zarząd Zieleni m.st. Warszawy. To jego słowa, Ewa jeszcze nie potwierdziła. Waha się, czy nazwać zakładkę „Partners” zamiast „Client”; na razie bez zmian (później tego dnia zdecydował: Partners, wpis wyżej).
- **Pliki** w `content/logo/klienci/`, wszystkie #000, bez tła:
  - `cmjp2-warszawa-black.svg`: ten sam oficjalny wektor co wcześniej, tylko kolor #231F20 → #000, żeby wszystkie trzy były równo czarne. Piotr przysłał PNG 300 x 82 z tym samym znakiem JP2, ale napisał, że lepszy ma zostać. Znak „instytucja kultury m.st. Warszawy” zostaje.
  - `dzielnica-wisla-black.svg`: przerysowane z PNG Piotra (256 x 256), litery z fontu Ubuntu Bold zamienione na krzywe, ramka jest częścią znaku. Zgodność sprawdzona nakładaniem. To nie jest oficjalny plik.
  - `zarzad-zieleni-warszawa-black.svg`: wersja 03 (czarna, pełna tarcza, na jasne tło), wycięta z oficjalnej księgi znaku: https://zzw.waw.pl/wp-content/uploads/2025/11/KSIEGA-ZNAKU-ZZW-2025.pdf.
- **Księga Zarządu Zieleni prosi, żeby materiały partnerów z ich logotypem wysłać wcześniej do akceptacji: grafika@zzw.waw.pl.** Piotr zdecydował, że maila nie przygotowujemy. Zasad dla znaku Dzielnica Wisła księga nie podaje.
- **Komponent `JXG_7P92N`:** nowe zmienne „Logo 2” `A8nTLQVdX` i „Logo 3” `zjU2kfs3y` (puste = nic się nie pokazuje). Wspólne dla obu układów, ustawia się raz. „lewa połowa (logo)” `quXbfsyEn` i „logo na telefonie” `z9lGRHfix` to teraz poziome stacki z Wrap, gap 24 / 32 px. Logo 2 i 3 są w ramkach `BQJg6CyiA` / `bjlCl6cIJ`, żeby przechodziły do drugiego rzędu razem.
- **Wielkości:** wysokość na komputerze i tablecie 61 / 56 / 61 px, na telefonie 57 / 52 / 57 px. Tarcze z syrenką mają ten sam rozmiar, Wisła jest niższa, bo gruba ramka optycznie ją powiększa.
- Wiersze tekstu: „Organisers: The Centre for the Thought of John Paul II, Dzielnica Wisła” i „Partner: Zarząd Zieleni m.st. Warszawy”. Zgodnie z opisem pracy od Piotra (27.12): „organised by Centrum Myśli Jana Pawła II and Dzielnica Wisła”.

### 2026-12-27 · Figma: aktualne makiety strony projektu (robocza 4) na 1200 / 810 / 390 - ✅ prośba Piotra
- **Gdzie:** plik „E.D. Web”, strona „Strona wybranego projektu” (`961:3`), na samej górze (y -6466), obok siebie: „Solar Creature - Desktop 1200” `1068:904`, „- Tablet 810” `1068:1216`, „- Phone 390” `1068:1528`. Żadna wcześniejsza makieta nie była aktualna (wszystkie tylko Desktop). Starsze zostały niżej, nietknięte.
- **Źródło:** żywa strona `/sun-creature-robocza-4`, nie notatki. Wszystkie zakładki (Client, Specifications, Press, Location) otwarte. Teksty edytowalne, grafiki wektorowe, zdjęcia jako wypełnienia.
- **Stan zatrzymany w makiecie:** animacje zakończone, zdjęcia wyśrodkowane w kadrach, galeria na początku i bez drogi scrolla (350vh → jeden ekran), Previous / Next tuż nad stopką, film w stopce jako klatka. Dlatego makieta jest krótsza niż strona.
- **Aktualizacja 27.12, 21:20:** nowy opis pracy (trzy akapity) i gotowa zakładka Client z logotypami przeniesione z żywej strony do tych samych ramek (ID bez zmian).
- **Aktualizacja 27.12, 21:30:** makiety zrównane z żywą stroną: Partners z trzema logotypami w jednym rzędzie (bez znaku „Instytucja kultury m.st. Warszawy”), podpis „2026 · Warsaw, Poland”, opis 20 / 18 / 18 px z odstępem akapitów 12 px. ID ramek bez zmian.
- **Aktualizacja 27.12, 21:40:** podpis pod nazwą to „Warsaw, Poland”, niżej „2026” grubszym fontem (Medium), bez autorów; autorzy w Specifications jako „Artists”. Przeniesione z żywej strony do tych samych ramek.
- **Aktualizacja 27.12, 21:45:** opis pracy 22 / 20 / 18 px z interlinią 150 %, nazwa pracy w Details 42 / 36 / 32 px, jak na żywej stronie.
- **Zakładka „Client” nazywa się w makietach „Partners”** (Piotr, 27.12: „Tak, zmieni na Partners”), na wszystkich trzech szerokościach.
- **Nazwa:** Piotr: „Sun Creature to się jednak nazywa Solar Creature”. W nowych makietach oraz w aktualnych makietach Home (`1058:32` / `181` / `327`) i Work (`1025:8` / `411` / `814` i kafelki Locations 02 `1025:301` / `701` / `1081`) podpis to „Solar Creature” (było „Słoneczny Stwór”). Inne prace mają tam nadal polskie podpisy. Starsze makiety, kopia „Work - Phone 391” i makiety 404 na stronie „grafiki” bez zmian.

### 2026-12-27 · Sun Creature robocza 4: teksty w Details ruszają razem, po kolei - ✅ prośba Piotra (opublikowane, wersja `249419b85`)
- **Piotr:** gdy zacznie się pojawiać „Sun Creature”, podpis i opis mają iść za nim jeden po drugim, niezależnie od scrolla, i zostać.
- **Błąd (odtworzony):** każdy tekst miał własny Appear On in View z progiem 1, czyli czekał, aż sam będzie w całości na ekranie. Przy wolnym scrollu na telefonie podpis czasem nie pojawiał się wcale, w niskim oknie to samo działo się z opisem.
- **Teraz:** nazwa `ndUCVYkpc`, podpis `QcP6FOB9v` i opis `rbuJh9V3y` mają Appear z wyzwalaczem **Section in View**, wszystkie wskazują na nazwę (`#nazwa-pracy`), próg 1, bez Replay, **bez efektu Exit**. Opóźnienia 0 / 0,25 / 0,5 s, czas 1,6 s i ruch 40 px bez zmian.
- **Uwaga:** przy Section in View efekt Exit musi być usunięty, inaczej teksty znikają po przewinięciu sekcji (tak było na żywo przez kilka minut w wersji `a4c0e7e6b`).
- Scroll margin top nazwy -98 / -88 / -84 px (Desktop / Tablet / Phone) ustawia start w tym samym miejscu co wcześniej: wysokość jednej linii nazwy + 40 px. **Przy zmianie rozmiaru nazwy przeliczyć.**
- Sprawdzone na żywo: 6 rozmiarów okna, 6 sposobów (wolno, szybko, skok, stop po starcie nazwy, od dołu, odświeżenie), do tego góra i dół w kółko. Teksty zawsze są i nie znikają. Przy wejściu od dołu animacja kończy się, zanim teksty wjadą na ekran.
- Ten sam próg 1 ma jeszcze zdanie w Statement `sHMbGknbc` (efekt linia po linii), nie zmieniane.
- **Nazwa pracy:** Piotr dał jej styl Serif L `SMF_u1Uak` (48 / 40 / 36), który ma tag h1. Tag w warstwie ustawiony na h2, żeby na stronie był jeden H1. Wygląd bez zmian.
- **Styl „Serif XS robocze” `dF0AvVlI9`:** interlinia 140% wszędzie (Piotr: „Tak”; poprzednio 130 / 130 / 120%), rozmiary Piotra 22 / 20 / 18 px.

### 2026-12-27 · Sun Creature robocza 4: opis pracy jest paragrafem, nie H3 - ✅ prośba Piotra (opublikowane, wersja `59f50d534`)
- Styl „Serif XS robocze” `dF0AvVlI9`: tag **p** (poprzednio h3). Używa go tylko opis `rbuJh9V3y` w Details; tag zmieniony też w warstwie, bo zmiana w samym stylu do niej nie przeszła. Wygląd bez zmian.
- Na żywo na 1440 / 810 / 390 opis to P; nagłówki: H1 nazwa, dalej H2.
- Piotr sam przypiął `dF0AvVlI9` także na Phone (wcześniej był tam `rUQ4NsN7M`, 22 px), więc opis ma jeden styl: 20 / 18 / 16 px. Sprawdzone na żywo.

### 2026-12-27 · Sun Creature robocza 4: dwa szerokie zdjęcia na telefonie 5:4 - ✅ Piotr: „Okay”, zostaje (opublikowane, wersja `f27740094`)
- Piotr: „Na urządzeniach mobilnych te pierwsze dwa zdjęcia szerokie są trochę za niskie.” Tylko Phone; Tablet 3:2 i Desktop 16:9 bez zmian.
- Ramki `IxbJJnMId` / `VwVocFS5J` na Phone: **1,25** (poprzednio 1,5). Obrazy `E3NTm2lhV` / `KtEwCtgEr` na Phone: **1,18** (poprzednio 1,4). Ruch paralaksy ±6 px i ostrość 50 % bez zmian. Na 390 px wysokość 286 zamiast 239.
- Sprawdzone na żywo na 320, 390 i 600 px: bez pustych krawędzi, Stwór cały na obu zdjęciach, po bokach widać ok. 79 % szerokości zdjęcia.
- Dla wariantu 1:1: ramka 1, obraz ok. 0,95. Porównanie: `/mnt/project-files/sun-creature-robocza-4/telefon-zdjecia-3x2-5x4-1x1.jpg`.

### 2026-12-27 · Sun Creature robocza 4: Statement - nowy tekst, twarde spacje, limit na wrapperze - ✅ prośby Piotra (opublikowane, wersja `73ef6ae69`); treść 🟡 czeka na Ewę
- **Nowy tekst `sHMbGknbc` (ROBOCZY, do akceptacji Ewy):** „A shepherd of clouds stands in the meadows by the Vistula, calling the rain to dry land.” Piotr chciał tekst bliższy rzeźbie, krótszy, na telefonie najwyżej 4 linie. Napisany przez Claude na podstawie opisu pracy i lokalizacji ze strony.
- **Poprzedni tekst:** „The sculpture is a homage to agriculture, using red and blue light waves to enhance plant growth and celebrate farming innovation.”
- **Twarde spacje** po krótkich słowach (a, of, the, to), żeby nie wisiały na końcu linii. **Uwaga:** efekt „linia po linii” Framera przecina w środku słowa grupy sklejone twardymi spacjami, gdy grupa ma ponad 12 znaków, więc grupy muszą mieć najwyżej 12. Dlatego „in” i „by” zostają niesklejone, a „in” na telefonie stoi na końcu pierwszej linii. Zmiana tekstu na Desktop nie przeszła na Tablet i Phone, trzeba ją wpisać na 3 rozmiarach.
- **Limit szerokości na wrapperze `AQBBTY9DQ`:** Max Width 652 / 572 / 320 px, tekst bez limitu. Poprzednio wrapper 1600 wszędzie, tekst 653 / 572 / 653. Wrappery w innych sekcjach zostają na 1600.
- **Styl `rUQ4NsN7M`, telefon:** 22 px, zmienione ręcznie przez Piotra (poprzednio 24). Piotr zastanawia się nad rozmiarem; dostał porównanie 24 i 22, decyzja jego.
- **Sprawdzone na żywo:** 23 szerokości 320-1920, żadne słowo nie jest przecięte; 2 linie od 810 px, 3 linie na telefonie (także przy 24 px na 320). Sekcja nadal 76 / 60 / 56 vh, tekst w połowie między zdjęciami, animacja kończy się poprawnie.

### 2026-12-27 · Zakładki: pionowa kreska plusa znika od góry do dołu - ✅ prośba Piotra (opublikowane, wersja `5d7632d6c`)
- **Piotr (głosowo):** po kliknięciu plusa pionowa kreska znika od góry do dołu, po kliknięciu minusa pojawia się od dołu do góry. Pozioma stoi. Zastępuje obrót pionowej o 90°.
- **Wykonanie:** komponent `JXG_7P92N`, natywnie. Ikona `fdw2QEqu0` (18 x 18) ma Overflow Clip, a pionowa kreska `DJ84nyhdZ` (2 x 18, wyśrodkowana w poziomie) zjeżdża w dół poza ramkę: Top 0 w Zamkniętej, 19 px w Otwartej. Wygląda to jak znikanie od góry. 19 zamiast 18, żeby na dole nie został włosek. Przejście bez zmian: 0,5 s, ease [0.25, 0.1, 0.25, 1].
- **Poprzednio (do powrotu):** ikona bez Clip, kreska wyśrodkowana 50% / 50%, obrót 0° w Zamkniętej i 90° w Otwartej.
- Rozwijanie treści bez zmian. Komponent jest użyty na roboczej 4 (4 zakładki) i na stronie Design „Buttony”; roboczej 3 już go nie ma.
- **Sprawdzone** na opublikowanej roboczej 4 (1200 / 810 / 390): otwieranie, zwijanie i szybkie klikanie (kreska zawraca z miejsca, w którym jest, i kończy we właściwym stanie).

### 2026-12-27 · Sun Creature robocza 4: Statement section w vh, rozmiary tekstu, koniec szarego tła - ✅ prośby Piotra (opublikowane, wersja `7020f872a`)
- **Wysokość Statement `z1TtDPScI`:** 76 / 60 / 56 vh (Desktop / Tablet / Phone; Piotr chciał vh i wielokrotności 4, tablet wizualnie zbliżony do komputera). We Framerze: Height Fit + **Min Height w vh** + równe minimalne paddingi góra i dół 120 / 96 / 72 px, więc dłuższy opis powiększa sekcję, zamiast wyjść na zdjęcia. Tekst dokładnie w połowie między zdjęciami.
- Poprzednio: Desktop 100vh z paddingiem 0 / 33; Tablet Fit 105 / 144; Phone Fit 47 / 70. Nierówność wyrównywała dolny padding Photo 1 section `keC9I_Bji` (Tablet 40, Phone 24); teraz ma on 0 jak na Desktop.
- Wychodzi: 1440 x 900 684 px (po 280 px nad i pod tekstem), 810 x 1080 648 (288), 390 x 844 473 (174). Animacja tekstu i paralaksa zdjęć sprawdzone, bez pustych krawędzi.
- **Styl „Serif Statement (roboczy)” `rUQ4NsN7M`:** 32 / 28 / 24 px, interlinia 130% wszędzie (poprzednio 28 / 32 / 24, Tablet 140%). Użyty tylko w tym zdaniu. Łamie się na 3 / 2 / 4 linie.
- **Szare tło #F0F0F0 od Details do Previous / Next usunięte** (Piotr: „jednak mi nie pasuje”): `r1aEWvhdK`, `xUq0l0Ony`, `Wm397mmk2`, `RoGdgo7Lo`, `ZnD2LbTpL` mają Paper `qchUt9AVM` jak sekcje wyżej (własne tło jest potrzebne, bo pod treścią leży stopka sticky). Token Background Grey `SZKik_9V3` usunięty, nic innego go nie używało.

### 2026-12-27 · Sun Creature robocza 4: paddingi intro w proporcji 3 : 1 - ✅ zgoda Piotra („Tak”, opublikowane, wersja `9e2c8e3e1`)
- Piotr chce, żeby proporcja odstępu nad i pod tytułami była na każdym ekranie jak na komputerze. Wrapper `qWMig0Oqw`, góra / dół: Desktop 240 / 80 (bez zmian), Tablet **216 / 72** (poprzednio 216 / 112), Phone **192 / 64** (poprzednio 192 / 88).
- Strefa menu w szablonie `eq6pxx7GK`: 405.2 / **363.6 / 363.6 / 325.4** px (poprzednio 405.2 / 403.6 / 403.6 / 349.4). Na żywo w 7 rozmiarach okna menu odjeżdża dokładnie ze zdjęciem.
- Tytuł EN zostaje na Fill z Balance (temat Fit zamknięty; Piotr: „zróbmy po prostu tak, żeby on się dobrze łamał, i tyle”).

### 2026-12-27 · Sun Creature robocza 4: okrągłe paddingi intro - ✅ prośba Piotra („No to dawaj, zmień”, opublikowane, wersja `b29e67ac6`)
- Wrapper `qWMig0Oqw`, góra / dół: Desktop **240 / 80** (poprzednio 241 / 81), Tablet **216 / 112** (215 / 110), Phone **192 / 88** (190 / 86). Desktop podał Piotr, tablet i telefon to najbliższe wielokrotności 8.
- Strefa menu w szablonie `eq6pxx7GK`: **405.2 / 403.6 / 403.6 / 349.4** px (poprzednio 407.2 / 400.6 / 400.6 / 345.4). Okruszki bez zmian. Na żywo sprawdzone w 7 rozmiarach okna: menu odjeżdża dokładnie ze zdjęciem.

### 2026-12-27 · Sun Creature robocza 4: tytuły intro na Fit z Max Width 100% - ❌ sprawdzone, nie działa (nic nie zmienione na stronie)
- Piotr chciał stack „tytuły (PL + EN)” i tytuł EN na Fit z Max Width 100% i bez Balance. Próba na osobnej, usuniętej już tablicy, tytuł „Reconstruction of a Tree”, szerokości jak komputer / 390 / 320.
- Wszystko Fit + Max Width (100% albo px): tekst łamie się **po każdej literze**, także na komputerze; z Balance po słowie. Rodzic Fit bierze szerokość z tekstu, a tekst z Max Width może się łamać, więc ściskają się nawzajem.
- Wszystko Fit bez Max Width i Balance: 1 linia, ale przy 320 px tytuł jest ucięty z obu stron.
- **Działa:** stack i maska Fill, sam tytuł Fit + Max Width 100% bez Balance (1 linia, przy 320 px 2 linie: „Reconstruction of a / Tree”). Obecny stan (wszystko Fill, Balance) łamie równiej. Zostaje obecny stan (wpis wyżej).

### 2026-12-27 · Sun Creature robocza 4: oba tytuły intro w jednym stacku - ✅ prośba Piotra (opublikowane, wersja `c3f082b01`)
- Piotr chciał, żeby „maska: tytuł PL” i „maska: tytuł EN” były w jednym stacku. Nowy stack „tytuły (PL + EN)” `AyqgTYSqP` we wrapperze `qWMig0Oqw`: szerokość Fill, wysokość Fit, wyśrodkowany, **gap 8 px (odstęp PL - EN zmieniać tutaj)**. Okruszki zostały poza nim. Gap wrappera 0 (poprzednio 8, już nic nie rozdziela).
- Na żywo 390 / 810 / 1200 / 1920: obraz identyczny co do piksela z wersją sprzed zmiany, animacja wysuwania i odjazd menu działają jak wcześniej.
- Blokada (Lock) warstwy „Strefa navi” w szablonie, żeby dało się klikać warstwy intro na canvasie: narzędzia Claude nie mają tej opcji, Piotr ma włączyć sam (⌘L). 🟡 Nie wiadomo jeszcze, czy pomaga.

### 2026-12-27 · Serif L na telefonie: 32 → 36 px - ✅ zgoda Piotra („Tak”, opublikowane, wersja `60c50205e`)
- Powód: Piotr zastanawia się, czy tytuł EN na robocza 4 nie jest „trochę za mały na urządzenia mobilne”. Styl Serif L (`SMF_u1Uak`) ma na telefonie 32 px.
- Na telefonie na żywo widać go w 4 miejscach: nagłówek Work, nagłówek About, tytuł EN na robocza 4, tytuł na obecnych stronach prac `/work/:slug`. Poza tym: opublikowana próba `/work-proba-stopka`, nieużywany szablon „robocza 3” (Previous / Next, na telefonie ukryte) i tablica „Buttony”.
- Próba 36 px (podmiana CSS na żywej stronie, 390 i 320 px): Work i About dalej po 2 linie. Wszystkie tytuły prac w 1 linii, wyjątek „Reconstruction of a Tree” przy 320 px (2 linie; ma 293 px, miejsca jest 288).
- **Zrobione:** styl na telefonie 36 px (poprzednio 32), strefa menu na telefonie `NhdZ2lI5Jeq6pxx7GK` 345.4 px (poprzednio 340.6, bo tytuł jest wyższy o 4,8 px). Sprawdzone na żywo na 320, 390, 810 i 1200: intro i strefa równe, tablet i komputer bez zmian. Tablica „Fonty” poprawiona. Przy 320 px nagłówek Work i About zbliża się do brzozy o ok. 5 px, nie dotyka jej.
- **Tytuł EN na robocza 4 na Fill** (decyzja Claude, nie Piotra; opublikowane, wersja `f95d1de7e`): maska `gtGj1nKlJ` i tytuł `tQY4eYMKt` mają szerokość 1fr na 3 breakpointach. **Poprzednio:** oba Fit (auto). Powód: przy Fit tytuły ze zwykłą spacją łamały się prawie po każdym słowie („Sun Creature” ma twardą spację, więc nie było tego widać). Na żywo „Sun Creature” stoi w tym samym miejscu, animacja wysuwania działa, dłuższe tytuły w 1 linii (2 tylko „Reconstruction of a Tree” przy 320 px). Szablonu nie ruszano.
- Porównania: pliki projektu `ewa-dabrowska/serif-l-telefon/`.

### 2026-12-27 · Sun Creature robocza 4: wysokość intro z odstępów nad i pod tytułami (Fit content) - ✅ prośba Piotra (opublikowane, wersja `f45b8dde5`)
- Piotr: „chciałbym, żeby ta wysokość tej sekcji intro wynikała właśnie z tych ustawionych odstępów nad i pod tym (...) tekstem po polsku i po angielsku”, odległości „bazując na tym, co było przed” (wzór: estudioniksen.com, sekcja bez ustawionej wysokości). Bez vh, bez stałej i minimalnej wysokości.
- Sekcja `AQnHdzQc2` i wrapper `qWMig0Oqw`: Fit. O wysokości decyduje tylko padding wrappera, góra / dół: Desktop **241 / 81**, Tablet **215 / 110**, Phone **190 / 86** px. Górny liczy się od góry ekranu (okruszki leżą w nim na 92 / 84 / 84 px, absolute). Odstęp okruszki - tytuł PL: 128 / 110 / 86 px. Sekcja nie ma już paddingu dolnego (było 20).
- Wychodzi 407 / 401 / 341 px, czyli różnica do 1 px względem 408 / 400 / 340. Takie samo w każdej wysokości okna.
- Strefa menu w szablonie `eq6pxx7GK`: 407.2 / 400.6 / 400.6 / 345.4 px (telefon do 27.12: 340.6). **Zmiana paddingu = zmienić też strefę** (padding góra + dół + teksty 85.2 / 75.6 / 69.4).
- Tytuł na kilka linii powiększa sekcję, odstępy zostają. Szablon nie zna jednak wysokości tytułu, więc przy takim tytule menu odjeżdża wcześniej, zanim dojedzie do niego zdjęcie (backlog).
- **Poprzednie wartości:** próba vh = wpis niżej; przed próbami sekcja 408 / 400 / 340 px z paddingiem dolnym 20, wrapper 1fr z paddingiem górnym 180 / 125 / 124.

### 2026-12-27 · Sun Creature robocza 4: wysokość intro w vh, 52 / 40 / 46 - ❌ zastąpiona tego samego dnia przez Fit content (wpis wyżej)
- Piotr chciał wysokości w vh, podobnych do dotychczasowych. Sekcja `AQnHdzQc2`: Desktop 52vh (min 344 px), Tablet 40vh (min 280), Phone 46vh (min 280). Paddingi, odstępy i wyrównanie tytułów bez zmian. To nie jest ustawienie tytułów jak na Work (tamta próba cofnięta).
- Strefa menu w szablonie `eq6pxx7GK` ma te same wartości (Tablet landscape jak Tablet). Zmieniać razem.
- Zmierzone na żywo: 1440×780 = 406 px, 810×1010 = 404, 390×745 = 343; niskie okna 1440×500 = 344, 375×553 = 280; wysokie 1920×1200 = 624, 820×1366 = 546; tablet poziomo 1024×768 = 307. Tytuły nigdzie nie wchodzą na okruszki ani zdjęcie, menu odjeżdża razem ze zdjęciem.
- **Poprzednie wartości:** 408 / 400 / 340 px, bez minimum (sekcja i strefa menu).

### 2026-12-27 · Sun Creature robocza 4: tytuły w tym samym miejscu co na Work i About - ❌ próba cofnięta tego samego dnia (Piotr: „cofnij na razie te zmiany.”)
- **Cofnięte 27.12:** intro i strefa menu mają znów „Poprzednie wartości” z listy niżej, „blok tytułów” i odstęp w strefie usunięte. Zostają: maski bez paddingu (gap wrappera 8) i zdjęcia 3:2. Piotr w rozmowie głosowej: zmiana wysokości na vh była niepotrzebna. Opis niżej = próba (wersja `46ed9bc42`).
- Piotr: „Spróbujmy dać te dwa teksty tak, żeby one stały w identycznym miejscu, co na stronach takich jak About i Work.” Na Work i About miejsce zależy od wysokości okna (intro 88vh / 85vh, środek), więc na roboczej 4 też teraz zależy.
- Budowa: wrapper `qWMig0Oqw` ma 44vh (Phone 42.5vh; min 232 / 215 / 282 px, żeby tytuł nie wszedł na okruszki), treść do dołu. W nim nowa ramka „blok tytułów” `ib1DE3kCY` o stałej wysokości 95 / 85.5 / 162 px, tytuły od góry, odstęp 12 / 12 / 8. Dzięki temu dłuższy, dwuliniowy tytuł zaczyna się w tym samym miejscu. Sekcja `AQnHdzQc2` auto, padding dolny 76 / 104 / 0.
- Zmiana intro na Work lub About = policzyć te liczby od nowa.
- Strefa menu w szablonie (`eq6pxx7GK`) ma tę samą wysokość co Intro: Desktop i Tablet auto = pasek 60 + odstęp 16 / 44 + `DOT1ryJNZ` 44vh; Phone 42.5vh. Zmieniać razem.
- Zmierzone na żywo na 1920, 1200, 1000, 810, 390: zgodność z Work do 0,5 px (About różni się od Work o 1,2 px na komputerze i tablecie). Style i rozmiary tekstów te same. Przy oknie telefonu niższym niż 664 px tytuł stoi do 10 px niżej niż na Work.
- **Poprzednie wartości:** sekcja 408 / 400 / 340 px, padding dolny 20; wrapper 1fr, padding górny 180 / 125 / 124, gap 8, treść wyśrodkowana, bez „bloku tytułów”; strefa menu 408 / 400 / 340 px, gap 0.
- Wcześniej tego dnia: usunięty padding 4 px z masek `yliOdr0UD` i `gtGj1nKlJ` (Piotr: „tak”), animacja bez ucięć, tytuły wtedy nie drgnęły.

### 2026-12-27 · Sun Creature robocza 4: dwa szerokie zdjęcia 3:2 na tablecie i telefonie - 🟡 opublikowane, do oceny Piotra
- Piotr: „A nie lepiej byłoby zrobić na tej stronie pierwsze 2 szerokie zdjęcia na tablet i mobile ustawione na proporcję 3:2.” Desktop zostaje na 16:9. Powód: szablon dla wszystkich prac, stałe proporcje bez vh, kadr jak w oryginale.
- Ramki `IxbJJnMId` / `VwVocFS5J`: 1,5. Obrazy `E3NTm2lhV` / `KtEwCtgEr`: 1,4 (zapas na paralaksę), ostrość 50 / 50 %. W każdej chwili widać ok. 93 % szerokości i 93 % wysokości zdjęcia.
- Paralaksa zmniejszona, żeby mniej ucinać: Tablet Y -17 / 3 / 17, Phone -6 / 2 / 6.
- **Poprzednie wartości (do cofnięcia):** Tablet ramka 1,78, obraz 1,5, Y -38 / -3 / 21. Phone ramka 0,8, obraz 0,72, ostrość X 33 % (zdjęcie 1) i 55 % (zdjęcie 2), Y -18 / 0 / 8.
- Sprawdzone na żywo przy przewijaniu na 320, 390, 600, 810, 1100 i 1200: brak pustych krawędzi (najmniejszy zapas 0,9 px przy 320). Desktop bez zmian. Nie dawać na Phone ruchu większego niż ±6 px bez niższej proporcji obrazu.

### 2026-12-27 · Robocza 4 to przyszły szablon stron wszystkich prac - ✅ (Piotr, rozmowa głosowa)
- Piotr dopracowuje `/sun-creature-robocza-4` do końca, w tym listę podpunktów. Dopiero gotową trzeba przepiąć jako wzór dla podstron CMS (`/work/:slug`).
- Priorytet na 27.12 (Piotr): 1. strona pracy (robocza 4), 2. Work, 3. About.
- Podpunkty do dopracowania są też na `/about`. Przyjęte (bez potwierdzenia): na About to Media / Themes / Materials, na roboczej 4 Client / Specifications / Press / Location.

### 2026-12-27 · Brzozy: jeden kolor na wszystkie elementy - ✅ (Piotr; opublikowane, wersja `5e51d2f4c`)
- Prośba Piotra: każda brzoza w jednym kolorze, jak lewa brzoza przy Ewie (`VxbW3NPY5`). Wzór: token „Grafiki liniowe” + krycie 55 % na całej warstwie drzewa, nacięcia kory to samo wypełnienie bez obrysu.
- Pozostałe brzozy miały na nacięciach dodatkowy jaśniejszy obrys #AAA. Usunięty z 249 nacięć: About (Ewa i Kłos), Work na telefonie i oryginały na „grafiki”. Przez to nacięcia są o ok. 0,5 px mniejsze z każdej strony (Work na telefonie ok. 0,4), jak we wzorze. Pnie, gałązki i położenie bez zmian.
- Nieużywane warianty komponentu `s6HLGVkdg` też mają brzozy w kryciu 55 %. Nowa brzoza: bez obrysu na nacięciach. Makiet w Figmie nie zmieniano.

### 2026-12-27 · Sun Creature robocza 4: szare tło #F0F0F0 od Details w dół - ❌ cofnięte tego samego dnia (wpis wyżej)
- Details, Tabs, Gallery i Project navigation (z torem napisów `ZnD2LbTpL`) mają nowy kolor **Background Grey** `SZKik_9V3` (#F0F0F0) na Desktop, Tablet i Phone. Góra strony zostaje biała, stopka i szablon bez zmian. Koloru #F0F0F0 nie było w Assets.
- Na szarym wyszła biała kreska 3-4 px nad stopką (tor napisów był niższy od pustego paska w szablonie, 123 z 127 px). Dolny padding toru: Desktop 24 → 28, Tablet 40 → 44. Pozycja napisów bez zmian.
- Sprawdzone na żywo: 1200, 810 i 390 ze wszystkimi zakładkami otwartymi (logotypy bez białych ramek), koniec strony także na 1920 i 1000.
- Razem z tym wyszła niepublikowana zmiana na `/work` spoza tego wątku (canvas obejrzany przed publikacją, wyglądał na skończony).

### 2026-12-27 · Assets w ED Official: usunięte nieużywane pozycje - ✅ prośba Piotra
- Piotr: „usun we framerze wszystkie komponenty i assety ktore nie sa nigdzie juz wykorzystywane na stronie”. Użycie sprawdzone we wszystkich stronach, szablonach, stronach Design, CMS i innych komponentach.
- Usunięte komponenty (9): „test hover 1” do „test hover 8”, „Home test B - lista z rysunkiem”.
- Usunięte style tekstu (2): Serif XS `ZqAUi0g_P`, Sans Breadcrumb Medium `gkI_aML8x`. Kolory (2): Muted `QnKzT9KpQ`, drugi Line `Lgw6mIbcg` (zostaje używany Line `grRLMTkH4`, ta sama wartość). Podlinkowany z ED robocze Tile button (pill) `E7fEczoqfDCC5Tpc6Di6` (lokalny `LYr1HoRY6` zostaje).
- Usunięte puste foldery: Workspace oraz Footer w Text Styles.
- Zostawione, do decyzji Piotra: szablony „Navi-Footer (robocza 2)” `ZHcRxIssE` i „(robocza 3)” `N_JvsmWJG` (żadna strona ich nie używa).
- Zostawione celowo: komponenty „Grafika · …” (strona „grafiki”), warianty przycisków widoczne tylko na „Buttony”.
- Strony obejrzane na canvasie po usunięciu (3 szerokości), bez zmian. Nie opublikowane: na żywej stronie nic by się nie zmieniło, a na robocza 4 były w tym czasie niepublikowane zmiany Piotra. Cofnięcie: historia wersji Framera.

### 2026-12-27 · Home, grafiki liniowe: wariant A na prawdziwej Home - ✅ wybór Piotra (opublikowane, wersja `fff39beeb`)
- Piotr: „przenies te obrazki do oficjalnej strony home”, ze zrzutem `/home-test-a`. Zamyka wybór A / B / C / D z 22.12 i temat urozmaicenia wierszy Practice.
- ED Official, Home `augiA20Il`: po jednym SVG w istniejących wierszach `practice-row`, bez innych nowych warstw: dzik `ylZjdNRp7` (`XGAIvuQ9w`), leżąca bogini `nqnrtfiS9` (`ciV6C2k4m`), ślimak `mARQUQmlg` (`ghMBykLox`), Singers from Cered `dGTycSu2L` (`ZdBuDcrn9`).
- Absolute, bottom -1 (stoją na kresce), right 16; telefon right 4 i rozmiar ok. 77 %. Wartości jak na `/home-test-a`.
- Pionowy padding wierszy 20 → 34 (telefon 16 → 26), jak na stronie testowej: przy starej wysokości dzik i śpiewaczki dotykałyby górnej kreski. Sekcja About jest przez to wyższa o ok. 112 px (telefon ok. 80). Reszta sekcji bez zmian.
- Obejrzane na canvasie na trzech szerokościach. Stron `/home-test-b`, `-c`, `-d` i `/sun-creature-robocza`, `-2`, `-3` nie ma już w projekcie (27.12, usunięte poza tym wątkiem). Zniknęła też `/home-test-a`. Zdjęcie roboczych 1-3 z żywej strony potwierdził Piotr na karcie.
- Sprawdzone na żywej stronie na 1440 / 1200 / 810 / 390 / 320: rysunki stoją na kreskach. Na 320 px dzik i ślimak nachodzą na koniec tytułu (20 i 11 px); od ok. 345 px szerokości już nie (wyliczone).

### 2026-12-27 · Figma: Home (3 breakpointy) i sekcja About z home-test-a / b / c - 🟡 (do obejrzenia przez Piotra)
- Strona „Strona Główna” (`1047:2310`) w „E.D. Web”: Home Desktop `1058:32`, Tablet `1058:181`, Phone `1058:327` (y 0). Pod spodem 9 makiet samej sekcji About, rzędami: a `1058:470` / `1058:522` / `1058:574`, b `1058:626` / `1058:679` / `1058:732`, c `1058:785` / `1058:836` / `1058:887`.
- **Litery stron testowych się zmieniły** (Piotr przełożył strony we Framerze): a = rysunek przy wierszach, b = rysunki na wspólnej linii (dawne C), c = cztery kolumny Practice (dawne D). Dawnego B już nie ma. Starsze notatki używają starych liter.
- Źródło: strona na żywo (Home) i canvas Framera (strony testowe). Warstwy i nazwy jak we Framerze, teksty edytowalne, zdjęcia osobno, rysunki jako wektory. Stopka i menu skopiowane z makiet Work i porównane ze stroną.
- Zamrożone: zdjęcia w sekcji Work stoją jak na canvasie Framera (bez ruchu przy scrollu), cytat w pełni biały, menu tylko na górze, film w stopce jako kadr. Na telefonie napis „A multidisciplinary art…” leży na zdjęciu Stwora, tak samo jak na canvasie.
- Makiety nie aktualizują się same po zmianach we Framerze. We Framerze i na stronie „home old” nic nie zmienione.

### 2026-12-27 · Work, telefon: kreska pod Stworem nie znika przy scrollu, lewa brzoza +8 px - ✅ (Piotr; opublikowane, wersja `7ef386565`)
- Kreska `WFixoUnFc`: na Phone zdjęty efekt zmiany wariantu przy scrollu, więc jest widoczna cały czas (Grid i List). Desktop i Tablet bez zmian, tam nadal się chowa.
- Lewa brzoza z kępką trawy przy pniu przesunięta o 8 px w prawo w `jDlbP1HIm`, tak samo w oryginale na stronie „grafiki” (`HJQGReFMx`).
- Sprawdzone na żywo na 390 i 360 px przy kilku pozycjach scrolla.

### 2026-12-27 · Sun Creature robocza 4, galeria: wolniejszy ruch, 250vh → 350vh - ✅ (Piotr: „ok”, opublikowane, wersja `426f5544f`)
- Desktop i Tablet: sekcja `Wm397mmk2` 350vh, kotwica `kc0g2vWhg` 250vh (zawsze sekcja minus 100vh, zmieniać razem). Ruch około 40 % wolniejszy. Phone bez zmian.
- Przesuwy w px (rząd, pasek, paralaksa) bez zmian, bo zależą od drogi w bok, nie od wysokości.
- Sprawdzone na żywo na 1200, 1920 i 810: start po przyklejeniu, koniec na ostatnim zdjęciu, pasek równo z nimi, brak pustych krawędzi.
- W tej samej publikacji weszła zmiana nie z tego wątku (prawdopodobnie ręczna Piotra): zakładki `JXG_7P92N`, padding wiersza `LsKFh5nZt` 24 / 22 → 28 / 26 px.

### 2026-12-27 · Strona pracy, zakładki: dolna kreska odsłania i zakrywa treść - ✅ (opublikowane, wersja `9da5c6010`)
- Piotr: dolna kreska ma jechać i odsłaniać treść; teraz znikała i pojawiała się niżej. Jego pomysł („CHYBA”): pierwsza zakładka z kreską górną i dolną, pozostałe tylko z dolną.
- Przyczyna: komponent animował tylko siebie, a sąsiednie zakładki (z kreskami) i galeria przeskakiwały od razu. Samo przełożenie kresek by tego nie naprawiło, więc układ kresek został: każda zakładka ma górną, na końcu jest „linia (dół)”, dubli nie ma.
- Rozwiązanie natywne z kursu (M2 7.18): **efekt Flow** na wszystkich stackach-rodzicach: wrapper, Tabs section, main (robocza 3 i 4, wszystkie breakpointy). Przejście musi być takie samo jak w komponencie: 0,5 s [0.65, 0, 0.35, 1]. Kopiując zakładki na nową stronę, dodać tam Flow.
- Zwijanie: zamknięta „treść” `fL9J8WEIX` ma teraz **2 px zamiast 0**. Przy 0 treść gasła od razu na początku ruchu. Wyrównane tak: wiersz `LsKFh5nZt` padding 24 / 22, „lista” i „lewa połowa (logo)” padding góra 3, dół 39. Odstępy nagłówka od kresek bez zmian (34 / 34, 36 / 37, 32 / 32 px).
- Sprawdzone na żywo klatka po klatce, w obie strony, 1200 / 1000 / 810 / 390 (robocza 3 bez 1000): kreska i krawędź treści jadą razem (różnica do 1 px), galeria płynie z nimi. Plus i pojawianie się zakładek bez zmian. Niesprawdzone na prawdziwym telefonie.
- Pusty pasek stopki roboczej 4 (`cuSkggBP_`) dopasowany do nowych napisów Previous / Next (odstęp etykiety od tytułu teraz 20 px): Desktop 129 → **127**, Tablet i Tablet landscape 136 → **144 px**; Phone ukryty. Wzór: wysokość „tor napisów” minus wysokość sekcji (335 / 295). Zmiana odstępu o 1 px = pasek o 1 px.

### 2026-12-27 · Sun Creature robocza 4: paralaksa w pionowym zdjęciu Ewy ze Stworem - ✅ (opublikowane, wersja `c283dfe2d`)
- Prośba Piotra: „w tym też paralax”. Ruch w pionie jak w dwóch szerokich zdjęciach, na komputerze, tablecie i telefonie. Ramka i układ bez zmian, natywnie.
- Budowa: ramka `eWAghR3bO` (Clip, bez wypełnienia, proporcja 2:3, od 2026-12-27 0,57) → „obraz (paralaksa)” `ZV7cdXhVS` (zdjęcie i alt tutaj). Kotwice: ramka (`#zdjecie-pionowe`) i `eFfjcQDEM` (`#zdjecie-pionowe-koniec`, 100vh, w zaczepie `Z59CACf92` na dole sekcji).
- Y: Desktop -21 → -2 → 21, Tablet -13 → -3 → 13, Phone -13 → -2 → 13; zapas góra / dół 22 / 14 / 14 px. Razem 42 / 26 / 26 px. Mocniej się nie da bez ucięcia grzywy (zaczyna się na 6,9 % wysokości zdjęcia, kadr ucina najwyżej 6,1 %).
- Sprawdzone na żywo na 1200, 1440, 810 i 390: brak pustych krawędzi, głowa Stwora i stopy Ewy całe.

### 2026-12-27 · Strona pracy, zakładki: równe odstępy nagłówka od kresek - ✅ (opublikowane, wersja `c70c45461`)
- Piotr: odległość od nagłówków zakładek do górnej i dolnej kreski ma być równa. Było ok. 34 px u góry i 74 px na dole.
- Komponent `JXG_7P92N`: padding dolny 40 px przeniesiony z głównej ramki obu wariantów na „lista” `xNumFbOLY` i „lewa połowa (logo)” `quXbfsyEn` (w środku przycinanej „treści”). Dzięki temu zamknięta zakładka ma tylko 24 px paddingu wiersza z każdej strony, a otwarta nadal 40 px pod treścią. Nie dawać paddingu na „treść” `fL9J8WEIX`: zamknięta nie zeszłaby do 0. Zastępuje ustalenie o paddingu z 24.12.
- Zmierzone na żywo od liter (bez ogonka „p”) do kreski, góra / dół: komputer 34 / 34, tablet 36 / 37, telefon 32 / 32 px. Rozwijanie i zwijanie płynne, plus bez zmian. Dotyczy roboczej 3 i 4.
- Razem z tym weszły wcześniejsze zmiany na roboczej 4, nie z tego wątku (prawdopodobnie ręczne Piotra): górny padding Tabs section na komputerze 160 → 120 px; Previous / Next: odstęp etykiety od tytułu 8 → 24 px i mniejszy tytuł.

### 2026-12-27 · Sun Creature, galeria pozioma: paralaksa zdjęć w ramkach - ✅ (Piotr: „wstaw”, opublikowane na roboczej 4)
- Prośba Piotra: paralaksa w zdjęciach na poziomym scrollu; „ok” na delikatny ruch, zdjęcia większe o ok. 10%, komputer i tablet, telefon bez zmian.
- Najpierw próba na kopii strony, po „wstaw” przeniesione na robocza 4 z tymi samymi liczbami; strona próbna usunięta. Natywnie, bez kodu.
- Budowa: „ramka zdjęcia N” (Clip, bez wypełnienia) → „obraz N (paralaksa)” (absolute, wystaje 48 / 32 px Desktop, 30 / 20 px Tablet, 0 Phone; zdjęcie i alt są tutaj). Efekt Scroll Transform z tymi samymi kotwicami co rząd zdjęć.
- Przesuw X od → do: Desktop 0→195, -50→145, -144→51, -195→0 (7% drogi rzędu); Tablet 0→171, -49→122, -121→50, -171→0 (10%). Phone bez efektu. Duże wartości nie odsłaniają krawędzi, bo przypadają, gdy zdjęcie jest poza ekranem (policzone dla 810-1199 i 1200-2560 px).
- Sprawdzone w Preview Framera na 1200 i 810. Nagrania (symulacja na opublikowanej stronie z tymi samymi liczbami): `/mnt/project-files/ewa-dabrowska/galeria-paralaksa/`.
- Węzły: sekcja `Wm397mmk2`, ramki `HJYEKdb6A`, `jnWPeJtYI`, `o9Vq5kwr5`, `QuK5Fu2Lc` → obrazy `K8WJKZOD4`, `MtOgxmy5Z`, `A9I197c3Z`, `Qr5NrqgsO`. Podmiana zdjęcia i altu: na obrazie, nie na ramce. Zmiana przesuwu rzędu D = przeliczyć też przesuwy obrazów.
- Sprawdzone na żywo (emulacja 1200, 1199, 1920, 810): brak pustych krawędzi; 390 bez ruchu, jak było.

### 2026-12-26 · Work, obrazek Stwora tylko na telefon: brzozy, krzew i trawa z About - ✅ (wybrany wariant 2, opublikowane, wersja `d96824d97`)
- Piotr (głos): na telefonie obrazek „trochę pusty”; chce zobaczyć wariant z brzozami z rysunku Ewy na About po lewej i prawej stronie Stwora, jedną trochę za nim.
- **1** trzy brzozy; **2 (polecany)** brzozy, krzew i trawa; **3** sam Stwór z kreskami trzciny; **4** wszystko razem. Drzewa to te same rysunki co na About: szare (krycie 55 %), w tej samej wielkości i grubości. Pień za Stworem zasłania biały podkład pod jego sylwetką i przycięcie nad grzbietem.
- Tylko symulacja na opublikowanej stronie (390 × 844; wariant 2 także 360 × 800, 375 × 667, 320 × 568), we Framerze nic nie dodano. Bez przewijania w poziomie. Na 320 × 568 najwyższa brzoza jest 8 px pod nagłówkiem, a krzew wychodzi poza kreskę: przy wdrożeniu 1, 2 lub 4 skrócić brzozę albo zmniejszyć grupę.
- Plansza: `/mnt/project-files/ewa-dabrowska/work-podglad/stwor-telefon-brzozy-warianty-2026-12-26.png`, rysunki SVG: `/mnt/project-files/ewa-dabrowska/work-podglad/svg-brzozy/`.
- **Wdrożone 26.12 (wariant 2):** jeden wektor za Stworem, tylko na Phone; pień kończy się na linii grzbietu, więc biały podkład nie jest potrzebny. Oryginał na stronie „grafiki”. Żywa strona sprawdzona w emulacji: 390, 360, 320, tablet 810 i komputer 1200 (bez zmian), bez przewijania w poziomie. Niesprawdzone na prawdziwym telefonie.
- Na 320 px szerokości (najmniejsze telefony) najwyższa brzoza jest tuż pod nagłówkiem, a krzew lekko wychodzi za kreskę; „Contact” w menu jest tam też ucięte (wada wcześniejsza).

### 2026-12-26 · Work, intro na telefonie: wybrany wariant E (Grid / List pod kreską) - ✅ (opublikowane, wersja `69dd8cbba`)
- Piotr wybrał E: Stwór w zwykłych proporcjach na środku, bez świnki, kreska jak na About, Grid / List na środku pod kreską. Komputer i tablet bez zmian.
- **Odstępy (Piotr):** od kreski do przycisku tyle samo co od przycisku do listy. Zmierzone na żywej stronie: 24 i 25 px (390 i 360 px). Grid i List przełączają. Niesprawdzone na prawdziwym telefonie.
- A-D (dłuższy korpus), F, G i H odrzucone; szkice `/work-proba-telefon-1` do `-5` i rysunki A-D usunięte z Framera 26.12. Kopie SVG A-D: `/mnt/project-files/ewa-dabrowska/work-podglad/svg-odrzucone/`.

### 2026-12-26 · Work, intro na telefonie: Grid / List nad kreską, z boku Stwora (próby F, G i H) - ❌ (wybrany E, wpis wyżej)
- Piotr (głos) o wariantach A-D z dłuższym korpusem: „wyglądają trochę absurdalnie”. W E przeszkadza mu, że na telefonie napis byłby pod kreską, a na komputerze i tablecie jest nad nią. Poprosił o wariant z napisem nad kreską, z boku Stwora w zwykłych proporcjach.
- **F:** Stwór na środku, napis przy prawej krawędzi treści (margines 16 px). Odstęp od nogi 45 px przy 390, 30 px przy 360.
- **G:** Stwór 50 px w lewo, napis 28 px za nim; razem wyśrodkowani. Najbliżej About, gdzie Ewa stoi ok. 35 px na lewo od środka, a kadr równoważą brzozy po prawej. Wolne po bokach 83 px przy 390, 68 px przy 360.
- **H (na prośbę Piotra, 19:04; polecany):** Stwór na środku, napis przy lewej krawędzi treści (margines 16 px), równo z logo i zdjęciami. Odstęp od przedniej nogi 67 px przy 390, 52 px przy 360, czyli luźniej niż w F. Zrzut: `proba-stwor-telefon-napis-z-lewej-2026-12-26.png` w tym samym folderze co niżej.
- Wszystkie trzy: napis mieści się w jednej linii, Grid i List klikalne (symulacja na opublikowanej stronie, 390 × 844 i 360 × 800, bez zapisu). Kreska jak na About. Kopie we Framerze obejrzane na canvasie (telefon), nie testowane w Preview.
- Zrzut: `/mnt/project-files/ewa-dabrowska/work-podglad/proba-stwor-telefon-napis-z-boku-2026-12-26.png`.

### 2026-12-26 · Work, intro na telefonie jak na About: 5 prób na kopii - ✅ E, ❌ A-D (wpis wyżej)
- Prośba Piotra (głos): na telefonie sam Słoneczny Stwór na środku, bez świnki i bez pustej kolumny środkowej, kreska ziemi na tej samej wysokości co na About, Grid / List na środku. Komputer i tablet bez zmian.
- **Warianty (odstęp nogi od napisu z każdej strony):** A 12 px, grzbiet opada; B 18 px, prosty; **C 24 px, lekkie siodło i uniesiony zad (polecany)**; D 30 px, prosty, najdłuższy; E zwykłe proporcje Stwora, Grid / List 12 px pod kreską, prace zaczynają się ok. 39 px niżej. Odstęp i grzbiet można mieszać.
- Dlaczego C: na zdjęciu z boku rzeźba jest prawie tak szeroka jak wysoka, a C to ok. 213 × 212 px. Wada A-D: zmiana tekstu lub rozmiaru Grid / List może wymagać poprawki rysunku.
- We wszystkich próbach nagłówek podniesiony do wysokości z About (y 222,9 zamiast 308,4 przy ekranie 390 × 844); kreska y 694,4 jak dziś na obu stronach. Grubości linii takie, jakie dziś widać na telefonie (1,01 i 0,92 px).
- Sprawdzone w symulacji na opublikowanej stronie (390 × 844, bez zapisu): Grid i List klikalne we wszystkich pięciu. Kopie we Framerze obejrzane na canvasie, telefon i komputer; nie testowane w Preview.
- Gdzie: dwie strony-szkice (Draft) w ED Official, ID w `framer-map.md`. Zgoda na publikowanie po każdej zmianie nie obejmuje tej próby. Przed każdą publikacją ED Official sprawdzić, że wszystkie strony `/work-proba-telefon-…` nadal mają status Draft.
- Zrzuty: `/mnt/project-files/ewa-dabrowska/work-podglad/proba-stwor-telefon-warianty-2026-12-26.png`.

### 2026-12-26 · Wspólna grubość i kolor grafik liniowych: sprawdzenie i propozycja - 🟡 (decyzja odłożona przez Piotra na później, 26.12)
- Prośba Piotra: wszystkie grafiki na tych samych dwóch grubościach i jednym kolorze, zmiana wszędzie w jednym miejscu. Etap 1: tylko odczyt, we Framerze nic nie zmieniono.
- **Kolor:** intro na Work, Ewa, Kłos, ikony i komponenty „Grafika · …” biorą go z tokenu „Grafiki liniowe” `nsNStuS4a` (#1B1B1B). Odstają: kreski na korze brzóz (#AAA na sztywno), kafelki Locations (token Night, ten sam odcień, krycie 80 %), rysunki z CMS (kolor w pliku SVG), półprzezroczyste kreski Kłosa i większości rysunków z CMS.
- **Grubość (px):** Work intro i Ewa 1,53 / 1,41, promienie Stwora 1,79, kora 1; Kłos 1,53 / 0,93 / 0,73; ikony 1,41; kafelki 1,53 / 1,41 (Phone 1,26 / 1,15); linia ziemi na podstronie pracy i linia przełącznika na Work 1. Na Phone warstwy są skalowane (Work 0,8, About 0,75), więc linie chudną.
- **Rysunki prac z CMS** (22 na podstrony `GrAph1cLn`, 22 do hovera `bN1VRZ1JI`), sprawdzone pliki: 0,9 / 1 / 1,15 / 1,35 / 1,5 / 1,62 / 1,89 / 2,16, każdy ma od 2 do 5 grubości. Hover jest zmniejszany inaczej w wierszach 1-4 (ok. 0,71) niż od 5. (ok. 0,95), więc grubość na ekranie też się różni (wyliczone z rozmiarów).
- **Jak zrobić wspólne sterowanie bez kodu:** Vector Set ze zmiennymi „Kolor”, „Linia główna”, „Linia cienka” (kurs M2 4.11). Framer nie ma stylu liczbowego na cały projekt, tylko style kolorów. Rysunki muszą być ścieżkami, nie obrazkami SVG; pola obrazkowe w CMS trzeba zamienić na pola z ikoną z zestawu. Linie skalują się razem z rysunkiem, więc inne skale wymagają osobnej wersji rysunku lub wartości.
- **Niesprawdzone:** czy zmiana wartości domyślnej w zestawie przechodzi na wszystkie wstawione grafiki. Od tego trzeba zacząć (próba na jednej grafice).
- Propozycja: próba teraz, reszta grafik po 31.12. Piotr (26.12): decyzja na później, zapisana w backlog.md i mapa-do-zrobienia.md. Próby na razie nie robimy.

### 2026-12-26 · Figma: grafiki intro na „About” Desktop i Tablet jak w ED Official - ✅ (czeka na obejrzenie przez Piotra)
- Zgoda Piotra (rozmowa głosowa). Plik „E.D. Web”: Desktop `1031:242` i Tablet `1031:540`. Grupa „Ewa i brzozy” 3 px wyżej, prawa brzoza krótsza, nowa grupa „Kłos i brzozy” (Desktop `1037:86`, Tablet `1037:87`) z Kłosem i czterema brzozami. Porównane z opublikowaną `/about`.
- (cd. tego samego dnia) Po zmianie we Framerze naniesione też: Kłos większy o 12 % (grubości linii bez zmian), skrajna lewa brzoza o 16 px niższa, jej gałązki o 26 px niżej. Znów zgodne ze stroną.
- (cd. tego samego dnia, 2) Naniesione też na Desktop, Tablet, Phone 391 `1032:1711` i Phone 392 `1032:2014`: brzozy, krzew i trawa przy Ewie szare (krycie warstwy 55 %, kolory i grubości linii bez zmian); Ewa, Kłos i linia ziemi czarne. Desktop i Tablet: brzozy przy Kłosie też 55 %, obie lewe o 20 px niższe, nowe odstępy jak na stronie. Zgodne z opublikowaną `/about`; trawa w Figmie zmieniona równolegle ze zmianą we Framerze (wątek „Zbuduj stronę About”).
- Telefon: „About - Phone 390” `1031:835` już nie istnieje, na jego miejscu stoi „About - Phone 392” `1032:2014`, identyczna z poprawioną wcześniej „Phone 391” `1032:1711`. Bez zmian.

### 2026-12-26 · Figma: grafiki intro na „About - Phone 391” jak w ED Official - ✅ (czeka na obejrzenie przez Piotra)
- Prośba Piotra. Ramka `1032:1711` (kopia makiety telefonu, plik „E.D. Web”) dopasowana do opublikowanej `/about`; w projekcie nie było niepublikowanych zmian.
- Grupa „Ewa i brzozy” w skali 0,75 (kreski też cieńsze), x 94,5, y 421,89; linia ziemi 21 px niżej; prawa brzoza krótsza jak na stronie.
- Pozostałe makiety About: patrz wpis wyżej (zaktualizowane tego samego dnia).

### 2026-12-26 · Work, Grid: szersze zdjęcie „Do siebie” na tablecie i telefonie - ✅ opublikowane (wersja `8b2284d05`)
- Prośba Piotra: nowe, szersze zdjęcie, na tablecie i telefonie bez przycinania z żadnej strony, na komputerze kadr z taką samą wielkością i pozycją postaci jak dotąd. „Lista na stronie Work” = widok Grid (w widoku List na telefonie nie ma zdjęć).
- Nowy plik (1364 × 1818) to to samo ujęcie w tej samej skali co stare (1080 × 1920): szerzej o 142 px z każdej strony, ale o 102 px mniej tła u góry. Dlatego na komputerze zostaje dotychczasowy plik: daje dokładnie ten sam kadr, a z nowego zabrakłoby paska tła nad głową.
- Wykonanie (ED Official): nowe pole CMS Works **„Cover image (tablet, phone)”** `MlbTshKKU` i zmienna **Image (tablet, phone)** `lR_oq7h7a` w komponencie work-image-reveal `mgqTauKA6`, podpięta tylko na Tablet i Phone. Puste pole = zwykła okładka (Cover image), więc innych prac nie trzeba uzupełniać.
- W komponencie doszły warstwy `sizer (tablet, phone)` `aU8EwlFgO` i `photo (tablet, phone)` `KpMTXZTFZ` (piny 6 / 0 / 6 / 6, żeby okienko nie ucinało 6 px z boków i z dołu).
- Bez zmian: Home.
- (cd., prośba Piotra) **Widok List, zdjęcie po najechaniu:** też szersze zdjęcie, poziome okienko bez zmian. Pole CMS „Cover for list hover” `owi2IsC9a` = nowy plik, pozycja 50 % / 3 % (było 50 % / 12 % na starym). Widać więcej tła po bokach i więcej postaci, głowa w całości. Opublikowane, wersja `70eaafd76`.

### 2026-12-25 · Figma: makiety strony About na 1200 / 810 / 390, obok Work - ✅ (czeka na obejrzenie przez Piotra)
- Prośba Piotra. Plik „E.D. Web”, strona „Work official” (`1020:524`), na prawo od makiet Work: „About - Desktop 1200” `1031:242`, „About - Tablet 810” `1031:540`, „About - Phone 390” `1031:835`. Makiet Work nie zmieniano.
- Źródło: opublikowana `/about` z ED Official, stan z 25.12 wieczorem. Teksty edytowalne, rysunki jako wektory, bez auto layoutu. We Framerze nic nie zmieniono.
- Założenia: ekran 800 / 1080 / 844 px; zdanie „Sculptor and land artist…” od razu całe czarne, jako jeden tekst u góry sekcji (na stronie to osobne słowa, które ciemnieją i stoją przy przewijaniu); nawigacja tylko na górze; film w stopce jako kadr.

### 2026-12-25 · Stopka: nieruchomy kadr, gdy telefon nie odtwarza filmu - ✅ wdrożone, 🟡 do sprawdzenia na iPhonie Piotra
- Zgłoszenie Piotra: na iPhonie w stopce zamiast animacji poklatkowej puste szare tło.
- Ustalenia: plik (MP4 H.264, 1200×800, 13 s, 1,3 MB) i ustawienia (Muted, Playing, Loop, playsinline) są poprawne, w symulacji telefonu film gra. Najbardziej prawdopodobna przyczyna: tryb niskiego zużycia energii (żółta bateria na zrzucie), w którym iOS wstrzymuje autoodtwarzanie. Niepotwierdzone na iPhonie. Komponent nie miał obrazka zastępczego (Poster), więc nie było widać nic.
- Wykonanie (ED Official, natywnie): w komponencie Video włączony Poster = pierwszy kadr filmu, w czterech szablonach: Navi-Footer `In3hCanw3`, robocza 2 `yh03K2yEw`, robocza 3 `WNuW6lbC3`, robocza 4 `hP8VFAHyr` (breakpointy dziedziczą). Opublikowane, wersja `3f8054445`.
- Ograniczenie: poster nie uruchamia filmu w trybie oszczędzania, pokazuje tylko nieruchomy kadr. Gdyby animacja miała grać także wtedy: możliwość do sprawdzenia to animowany obraz (WebP / GIF) zamiast filmu.
- **Zmiana filmu w stopce = zmień też Poster na pierwszy kadr nowego filmu.**

### 2026-12-25 · Figma: makiety strony Work (Grid) na 1200 / 810 / 390 - ✅ (czeka na obejrzenie przez Piotra)
- Prośba Piotra: strona `/work` z ED Official przeniesiona do pliku „E.D. Web”, strona „Work official” (`1020:524`). Ramki: „Work - Desktop 1200” `1025:8`, „Work - Tablet 810” `1025:411`, „Work - Phone 390” `1025:814`.
- Źródło: opublikowana strona, stan z 25.12 wieczorem. Teksty edytowalne, zdjęcia osobno, rysunki jako wektory, bez auto layoutu. Nie synchronizuje się z Framerem; we Framerze nic nie zmieniono.
- Założenia: ekran 800 / 1080 / 844 px, kolumny prac bez paralaksy (stan przed przewinięciem), pasek nawigacji tylko na górze, film w stopce jako kadr z 8. sekundy.
- Locations przewija się przez 4 miejsca, więc w makiecie strony jest Herd, a Słoneczny Stwór, Pełzacze i Kłos stoją jako osobne ramki po prawej (po 3 na breakpoint).
- Widok List nie jest przeniesiony (Piotr nie wskazał widoku, zaczęliśmy od Grid).

### 2026-12-25 · Work, telefon: rysunki nad Grid / List mniejsze o 20% - ✅
- Prośba Piotra. ED Official, tylko Phone, oba rysunki w skali 0,8 (kreski też są cieńsze o 20%). Stopy, lewa krawędź Słonecznego Stwora i prawa krawędź dzika zostały w miejscu.
- Wykonanie: `WheF2hMkF` (Słoneczny Stwór) Scale 0,8; ramka ma teraz stały wymiar wektora 159,01 × 246,56, left -34, bottom -6,5 (wcześniej proporcje 0,65 i wysokość w %, przez co na canvasie rysunek stał gdzie indziej niż na stronie). `tXRDEnB9y` (Stado) Scale 0,8, a w krokach efektu scrolla skala zostaje 1 (na stronie obie skale się mnożą, więc 0,8 w obu miejscach daje 0,64).
- W projekcie zastane i opublikowane razem z tą zmianą (nie robił ich ten wątek, pewnie ręczne zmiany Piotra): `view-switch-bar` na Phone gap 8 i padding dolny 24 (było 12 i 28), styl Sans na telefonie 14 px (było 15), ciaśniejsze menu w szablonie na telefonie.

### 2026-12-25 · Work, telefon: odstęp od kreski do obrazków w Grid 28 px - ✅ (wartość Piotra, zastępuje 40 px)
- Wykonanie (ED Official, tylko Phone): `view-switch-bar` `p9JAqmb4w` padding dolny 28 (było 40), a `works-list` `uUEzf1run` padding górny 12, żeby widok List miał dalej 40 px. Desktop i Tablet bez zmian.
- Sekcja Intro ma stałe 85vh, więc przełącznik, kreska i rysunki stoją teraz 12 px niżej, a obrazki zostały w miejscu.

### 2026-12-25 · ED Official: publikacja po każdej zmianie, bez pytania - ✅
- Piotr: „Publikuj po zmianach”, a na pytanie, czy publikować samemu po każdej kolejnej zmianie bez pytania: „Tak”. Dotyczy tylko ED Official, nie ED robocze. Zasada w `CLAUDE.md` projektu.
- Opublikowane tego dnia (wersja `5c087dba4`): od poprzedniej publikacji zmieniła się tylko strona Work (kreska pod Grid / List i odstęp do obrazków na telefonie). Sprawdzone na żywo w rozmiarze telefonu, widoki Grid i List: kreska na tej samej wysokości w obu, odstęp od długiej kreski do obrazków 40 px.

### 2026-12-25 · Work, telefon: mniejszy odstęp od kreski do obrazków w widoku Grid - ✅ (obejrzane na canvasie, bez Preview)
- Prośba Piotra. Wartość dobrał Claude: od długiej kreski pod Grid / List do pierwszych obrazków 40 px (było 60).
- Wykonanie (ED Official, tylko Phone): `works-columns` `c71iNjLDr` padding górny 0 (było 20). Zostaje 40 px z paddingu dolnego `view-switch-bar` `p9JAqmb4w`, wspólnego z widokiem List, dlatego lista się nie przesunęła. Desktop i Tablet bez zmian.

### 2026-12-25 · Work, telefon: kreska pod Grid / List bliżej napisu - ✅ (obejrzane na canvasie, bez Preview)
- Prośba Piotra: na telefonie kreska pod aktywnym napisem trochę bliżej. Wartość dobrał Claude.
- Wykonanie (ED Official, tylko Phone): `active-underline` pod Grid `KLzatwPsr` i pod List `m7JJyr3cM` mają bottom 3 px (było 0), czyli kreska 3 px wyżej: ok. 4,5 px pod literami zamiast ok. 7,5 px. Desktop i Tablet bez zmian.

### 2026-12-25 · Favicona: 6b-12 wgrana do ED Official - ✅ decyzja
- Piotr wybrał 6b-12: biała zaokrąglona ramka, czarny kontur głowy z większymi falkami (obrys na zewnątrz), czarne rysy.
- Wgrana w ustawieniach strony ED Official (wersja główna) jako PNG 64 × 64, ten sam plik dla jasnej i ciemnej karty. Wcześniej favicony nie było. Na żywo pojawi się dopiero po publikacji.
- Źródło: `content/favicona/runda-5/6b-12.svg`. Osobnej ikony na ekran telefonu (Apple Touch Icon) nie ma.

### 2026-12-24 · Framer, robocza 4: zakładka Client z logotypem po lewej - ✅ zbudowana (25.12), 🟡 zleceniodawca do potwierdzenia u Ewy
- Prośba Piotra: Client to zleceniodawca pracy, po lewej stronie zakładki jego logotyp (najlepiej SVG). To początek dopracowania czterech zakładek (Client, Specifications, Press, Location), mają być atrakcyjne wizualnie.
- **Słoneczny Stwór:** organizatorem projektu „Zmiany zachodzą w ciszy i świetle. Nowa sztuka nad Wisłą” (2026) jest **Centrum Myśli Jana Pawła II**, a nie miasto. Współfinansowanie: m.st. Warszawa; dofinansowanie: MKiDN, Fundusz Promocji Kultury; Zarząd Zieleni to jeden z partnerów. Źródła: https://www.centrumjp2.pl/zmiany-zachodza-w-ciszy-i-swietle/ i https://waw4free.pl/informacja-2749-zmiany-zachodza-w-ciszy-i-swietle-nowa-sztuka-nad-wisla. Żadne nie mówi wprost „zleceniodawca”, dlatego na stronie jest „Organiser”. Potwierdza Ewa.
- Wpisane w zakładce: Organiser / Co-funded by / Partner (zamiast „[to be added]”).
- Komponent `JXG_7P92N`: nowe zmienne obrazka „Logo (po lewej)” `R0N75jbZd` (280 px) i „Logo na telefonie (nad tekstem)” `A5WIWcCDA` (260 px, ustawiać tylko na Phone). Puste = nic się nie pokazuje, więc pozostałe zakładki i robocza 3 wyglądają jak wcześniej. Kierunek układu sterowany zmienną nie działał na Phone, stąd dwie zmienne.
- Logotyp: czarna wersja SVG `content/logo/klienci/cmjp2-warszawa-black.svg`, wycięta z oficjalnej księgi znaku (paczka „organizator”, https://www.centrumjp2.pl/informacje_prasowe/). Bez dopisku „20 lat”. Księga (2.3) wymaga, żeby przy wydarzeniach organizowanych przez Centrum był obok znak „instytucja kultury m.st. Warszawy” z syrenką, minimum 1 cm wysokości; u nas ok. 61 / 57 px. Centrum udostępnia paczkę do materiałów projektów ze swoim udziałem; zgody na stronę artystki paczka wprost nie opisuje, więc przed publikacją warto, by Ewa zapytała Centrum. Nie brać logo z vectorseek.com: stary znak.
- Znak promocyjny Warszawy: gdyby był potrzebny, zasady użycia trzeba sprawdzić na um.warszawa.pl/waw/markawarszawa (strony nie dało się odczytać automatycznie).

### 2026-12-24 · Nagrody za prace: nazwa sekcji Publications na razie bez zmian - ✅ (Piotr)
- Piotr: sprawdzić, ile prac ma nagrody; jeśli dużo, kiedyś zmienić nazwę sekcji na „Awards and Publications” (woli ją od „Publications and Awards”). Na razie nie zmieniać.
- Wynik: 1 praca z nagrodą (Do siebie) i 1 wygrana w konkursie (Herd), do tego nagroda Entry za całokształt studiów. Źródła: `content/awards-press.md`.
- 🟡 Propozycja Claude: to za mało na zmianę nazwy. Nagrodę pokazać przy samej pracy, a zbiorczo jako krótką listę w bio na About. Framer bez zmian.

### 2026-12-24 · Favicona 6b z samym konturem (runda 5) - ✅ wybrane 6b-12 (2026-12-25)
- Piotr: białe tło, czarne rysy, a falki grzywy jako sam obrys tej samej grubości co rysy, na zewnątrz albo na środku krawędzi.
- Sprawdzone: obrys na środku (6b-11) prawie dotyka brwi i zlewa się z nimi w 16 px, więc lepszy jest obrys na zewnątrz.
- 6b-10 biała ramka, obrys na zewnątrz · 6b-11 to samo, obrys na środku · 6b-12 większe fale · 6b-13 bez ramki · 6b-14 bez ramki, większe fale · 6b-15 odwrócona (biały kontur na czerni).
- SVG: `content/favicona/runda-5/`, obrazek i PNG 64 px: folder projektu `ewa-dabrowska/favicona/runda-5-6b-kontur/`. Rekomendacja Claude: 6b-13 z wersji konturowych, 6b-2 ogółem. Nic nie wgrane do Framera.

### 2026-12-24 · Favicona: kierunek 6b, dziewięć wariantów (runda 4) - 🟡 Piotr wybiera
- Piotr wybrał kierunek 6b (twarz z falbanką grzywy) i poprosił o warianty: odwrócone kolory na czarnym tle, część w ramce z zaokrąglonymi rogami jak w 4a-5c.
- 6b-1 dotychczasowa bez ramki · 6b-2 biała głowa na czarnej ramce · 6b-3 czarna głowa, biała ramka z czarnym obrysem · 6b-4 czarna głowa na białej ramce · 6b-5 sam kontur · 6b-6 biała grzywa, czarna twarz · 6b-7 większe fale · 6b-8 zbliżenie zza rogu · 6b-9 głowa wschodząca od dołu.
- SVG: `content/favicona/runda-4/`, obrazek i PNG 64 px: folder projektu `ewa-dabrowska/favicona/runda-4-6b/`. Rekomendacja Claude: 6b-2. Nic nie wgrane do Framera.

### 2026-12-24 · Kurs Klika przeczytany w całości, skrót w `kurs-klika.md` - ✅ (prośba Piotra)
- Piotr: Claude ma znać cały kurs, żeby nie prostować później swoich odpowiedzi. Przed odpowiedzią „jak to zrobić we Framerze”, „co mówi kurs” albo „nie da się” sprawdzić `kurs-klika.md`, a przy budowaniu otworzyć całą lekcję.
- **Sprostowanie powodu zasady „bez kodu” (16.12):** kurs nie zabrania kodu (M3 8.06-8.10) i nie ma tego w 21 warunkach zaliczenia. Zasada dalej obowiązuje jako wybór Piotra, dopóki sam jej nie zmieni.
- Lista różnic między kursem a naszymi ustaleniami: `kurs-klika.md` → „Kurs a nasze ustalenia”. Strona we Framerze bez zmian.

### 2026-12-24 · Przyciski i linki: zasady z lekcji 7.07 i 7.08 obowiązują - ✅ przyjęte (Piotr), podział elementów 🟡 propozycja
- Piotr: zapamiętać wszystkie zasady z tych lekcji na czas robienia przycisków. Pełna lista i podział: `design-system.md`, sekcja „Przyciski i linki - zasady”.
- Propozycja: sam tekst dostaje styl linku, a tekst z ikoną, ramką lub kreską jest komponentem ze stylem „Button”. Razem 4 style tekstowe (Sans, Button, Serif M, Serif L); zastępuje propozycję 3 stylów z wpisu niżej. Na stronach nic nie zmienione.

### 2026-12-24 · Favicona tylko czarno-biała (runda 3) - ✅ zasada, 🟡 wybór wersji czeka
- Piotr: nie chce kolorów w wariantach favicony, ma być monochromatyczna, czarno-biała. Złote wersje z rund 1 i 2 odpadają.
- Wersje 4a-6c przerobione na czystą czerń i biel, numery te same. 4b i 5b to odwrócone 4a i 5a, 4c ma twarz bez obrysu (wyznaczają ją promienie). 6a, 6b, 6c mają osobny plik na ciemny motyw.
- SVG: `content/favicona/runda-3/`, PNG 64 px i obrazek: folder projektu `ewa-dabrowska/favicona/runda-3-czarno-biala/`. Rekomendacja Claude: 6b. Nic nie wgrane do Framera.

### 2026-12-24 · Przyciski i linki: spójne stany i mało stylów tekstowych - zasada (Piotr)
- Przyciski i linki mają w miarę możliwości zachowywać się tak samo na hover i na klik i mieć stany: **default, hover, focus, pressed**. Wygląd ujednolica Piotr sam; brakujących stanów na razie nie dodajemy.
- Kurs Klika, lekcja **7.08** („AI w pracy z typografią”): osobny styl tekstowy na etykiety przycisków to dobra praktyka (w lekcji nazywa się „Action”), a stylów ma być jak najmniej; różnicę, np. kolor, ustawia się na warstwie. Lekcja **7.07**: styl linku ma stany domyślny, hover i current. **Sprostowanie (24.12):** pressed jest w kursie w M2 4.07 i M3 6.03, focus w M4 1.04 (klawiatura) i M3 7.06 (pola formularza). Wcześniejsze zdanie, że nic o nich nie ma, było błędne.
- Framer: komponent ma natywnie warianty hover i pressed. Wariantu focus w komponencie nie ma (jest tylko w polach formularza), więc własny wygląd focus trzeba osobno przemyśleć (zasada „bez kodu”).
- Stan na 24.12: elementy klikalne używają 7 stylów (Sans, Sans Medium, Sans Link, Sans Breadcrumb, Sans S, Serif M, Serif L), żaden nie jest ustawiony ręcznie. **Propozycja, czeka na Piotra:** zejść do 3: nowy „Button” (16 px, telefon 15) na wszystkie etykiety, Serif M (mail, zakładki), Serif L (tytuł w Previous / Next).
- Hover mają: Explore Works, Go Back, okruszek All Works, All works, Tile button (bez wariantu „Bez ramki”), kopiowanie maila. Pressed ma tylko kopiowanie maila. Własnego focus nie ma nic.

### 2026-12-24 · Framer, ED Official: strona Design „Buttony” ułożona według wyglądu - ✅ zrobione (prośba Piotra)
- Strona `MKTuKN2Vf`, ramka `nIye_EWX4` (nagłówek „Linki i przyciski”). 8 sekcji: 1 nawigacja, 2 sam tekst, 3 tekst z odręcznym podkreśleniem, 4 tekst i ikona bez ramki, 5 rozwijany wiersz, 6 sama ikona, 7 ramka z samą ikoną, 8 ramka z ikoną i tekstem.
- Przy każdym elemencie: styl tekstowy, rozmiar, miejsce, stany (ma / brak) i komponent albo czerwony dopisek „Do zrobienia: komponent”. Zastępuje układ z wpisu niżej.
- Previous / Next: klikalna jest cała ramka (strzałka, napis i tytuł pracy), nie tylko strzałka.

### 2026-12-24 · Framer, ED Official: folder „Buttony” w Assets i strona Design „Buttony” - ✅ zrobione (prośba Piotra)
- Assets → Components → **Buttony** `RZE414gIS`: Tile button (pill) `LYr1HoRY6` (z folderu Work), Intro Subtext `vTPnZsDE8` (z folderu Home), Copy email button `pbBiJejav` (był luzem). Nowe komponenty przycisków dodawać tam. hamburger i navi-top zostają w Navigation.
- Strona Design **Buttony** `MKTuKN2Vf` (ramka `nIye_EWX4`, 1200 px, niewidoczna na opublikowanej stronie): wszystkie przyciski i linki. Komponenty to żywe instancje; stany hover to odłączone kopie z ustawionymi kolorami, bo instancja nie pokazuje wariantu hover; linki spoza komponentów (sekcja „Linki i przyciski, które nie są komponentami”) to kopie. Po zmianie na stronie kopie i stany hover trzeba poprawić ręcznie.
- Bez linku na 24.12: mail, Instagram, Facebook, EN / PL i Site credits w stopce, „Read more” i ikony social na Home.
- W folderze Assets → Workspace leży podlinkowany z ED robocze Tile button (pill) `E7fEczoqfDCC5Tpc6Di6`, bez żadnego użycia. Nie usunięty, do decyzji Piotra.

### 2026-12-24 · Framer, Home sekcja 2: strzałka przy „View selected works” zostaje bez zmian (decyzja Piotra)
- Piotr zauważył, że strzałka przesuwa się przy pojawianiu. W ustawieniach: wariant 2 (ze strzałką) włącza się od znacznika `Ll1pKa3l5`, zaraz po starcie, a cała instancja `FmsctfxQ7` jedzie z y 16 px do 0 i z krycia 0 do 1 w trakcie scrolla przez `fCvZbz_QZ` (20vh). Ustalone z ustawień, nieobejrzane w Preview.
- Propozycja (najpierw napis, potem strzałka w miejscu) odłożona: „na razie nie zmieniajmy nic w tej strzałce”.

### 2026-12-24 · Framer, robocza 4: przybliżenie drugiego zdjęcia na telefonie cofnięte - temat na później (decyzja Piotra)
- Piotr: „Nie przybliżaj na razie. Później wrócimy.” Phone `KtEwCtgEr` wróciło do 0,72, wyśrodkowane w pionie, ostrość X 55%; kadr 4:5 zostaje. Wpis niżej o przybliżeniu 1,5× nieaktualny. Temat jest w backlog.md.

### 2026-12-24 · Framer, robocza 4: drugie szerokie zdjęcie na telefonie bliżej, stwór wyżej - ✅ zbudowane (uwaga Piotra)
- Piotr: stwór był za nisko, za dużo nieba. W pliku pod stworem jest tylko wąski pas trawy, więc samo przesunięcie w górę odsłoniłoby pustkę; kadr jest 1,5 raza bliżej i ucina niebo.
- Tylko Phone, `KtEwCtgEr`: proporcja 0,48, przypięcie do dołu -24 px (zapas na paralaksę, ruch bez zmian), ostrość X 53%. Zastępuje 0,72 / 55% z wpisu niżej.
- Plik ma 2000×1333 px; na telefonach o ekranie 3x może być lekko miękki. Większy oryginał by pomógł.

### 2026-12-24 · Framer, robocza 4: wyższe kadry (4:5) dwóch szerokich zdjęć na telefonie - ✅ zbudowane (zgoda Piotra)
- Powód: kadr 16:9 był na telefonie za niski. Różne kadry tego samego zdjęcia na różnych ekranach są OK (art direction), bez nowych plików.
- Tylko Phone: wrappery `IxbJJnMId` i `VwVocFS5J` proporcja 0,8 (358 × 447 px zamiast 358 × 201). Desktop i Tablet bez zmian (16:9).
- Zdjęcia w środku mają proporcję 0,72, żeby został zapas na paralaksę (ok. 25 px z góry i z dołu; ruch -18 / 0 / 8 px bez zmian). Punkt ostrości w poziomie: zdjęcie 1 = 33%, zdjęcie 2 = 55%.
- Pliki we Framerze to pełne 3:2 (4445×2964 i 2000×1333), 16:9 robi tylko ramka. Do sprawdzenia w Preview: ruch paralaksy.

### 2026-12-24 · Framer, robocza 4: galeria na telefonie jedno zdjęcie pod drugim - ✅ zbudowane (decyzja Piotra)
- Piotr wolał zdjęcia jedno po drugim zamiast powiększania do pionowego kadru. Tylko Phone; Desktop i Tablet bez zmian (przewijanie w bok).
- Phone: 4 zdjęcia na całą szerokość kolumny (358 px przy ekranie 390), odstęp 16 px, bez przycinania (zdjęcie 4 ma własną proporcję 1,36, reszta 1,5). Odstęp od zakładek 80 px.
- Na Phone wyłączone: sticky, wysokość 210vh, przesuw w bok, pasek postępu i 2 kotwice (ukryte). Strona jest krótsza o ok. 730 px na canvasie.

### 2026-12-24 · Framer, robocza 4: przegląd Tablet i Phone - ✅ poprawki
- Zdanie pod pierwszym zdjęciem stało bliżej górnego zdjęcia (Tablet 96 / 193 px, Phone 56 / 85). Teraz równo: Tablet 145 / 144, Phone 71 / 70 (padding `z1TtDPScI` 105 / 144 i 47 / 70). Wysokość sekcji ta sama, więc paralaksa i galeria się nie przesunęły.
- Phone: napis „Next project” był wcięty względem tytułu; blok `Ai4GYPw6G` ma teraz wyrównanie do lewej jak Previous.
- Desktop bez zmian (porównany przed i po). Reszta układu na obu rozmiarach w porządku, animacji w Preview nie sprawdzono.
- Propozycja powiększenia zdjęć galerii do pionowego kadru na Phone odrzucona; Piotr wybrał zdjęcia jedno pod drugim (wpis wyżej).

### 2026-12-24 · Framer, nowy styl „Serif Statement (roboczy)” - ✅ (prośba Piotra)
- Styl `rUQ4NsN7M` z ustawień zdania pod pierwszym zdjęciem na robocza 4: Instrument Serif 28 / 32 / 24 px, interlinia 130 / 140 / 130%, wyśrodkowany, Text Black, tag p. Przypisany do `sHMbGknbc` na 3 rozmiarach, wygląd bez zmian.
- Leży w Assets → Text Styles → folder „fonty robocze” `cMbWcaX_C`. Dopisek „(roboczy)” na życzenie Piotra; po akceptacji zmienić nazwę i przenieść do Body.

### 2026-12-24 · Framer, robocza 4: luźniejsza interlinia zdania pod pierwszym zdjęciem - do oceny (prośba Piotra)
- Zdanie „The sculpture is a homage…” `sHMbGknbc`: Desktop (28 px) i Phone (24 px) 120% → **130%** (najpierw 135%, zmniejszone po porównaniu z innymi systemami: Carbon 1,29, GOV.UK 1,25). Tablet (32 px) miał już 140%, zostaje. Efekt linia po linii i rozmiary bez zmian.
- Tekst nie miał presetu (ustawienia na warstwie), więc zmiana jest tylko na robocza 4; robocza 2 i 3 mają nadal 120%. Rozmiary Tablet i Phone są jak w Serif M, różni się tylko Desktop (28 zamiast 36). Tekst ma teraz własny styl, patrz niżej.

### 2026-12-24 · Framer, zakładki odsłaniane dolną krawędzią - do oceny w Preview (prośba Piotra)
- Piotr: treść zakładki nie ma się „pojawiać”; dolna krawędź ma zsuwać się w dół i odsłaniać to, co już tam leży.
- Komponent „Zakładka (akordeon)” `JXG_7P92N`, natywnie: warianty Zamknięta `ZylExiuru` / Otwarta `iYH6xpwqH`. Ramka „treść” `fL9J8WEIX` ma w obu opacity 100% (było 0 w zamkniętej), Overflow Clip i treść wyrównaną do góry; różni się tylko wysokość: 0 / auto. Padding dolny 40 px przeniesiony z „treści” na główną ramkę wariantów, żeby zamknięta treść miała naprawdę 0 px (inaczej tekst wystawałby w paddingu). **Od 27.12 padding jest wewnątrz treści, patrz „równe odstępy nagłówka od kresek”.**
- Bez zmian: przejście 0,5 s [0.65, 0, 0.35, 1], ikona plus/minus, efekt wejścia zakładek przy scrollu.
- Komponent jest wspólny, więc zmiana działa na robocza 3 i robocza 4 (po 4 zakładki). Sprawdzone na screenach zamknięte i otwarte, 3 rozmiary; ruchu w Preview nie sprawdzono.

### 2026-12-24 · ED Official: robocza 4 - jedna para Previous / Next i niższa stopka - ✅ zbudowane, 🟡 ruch do sprawdzenia w Preview
- Piotr: Previous / Next w Preview się dublują (para ze strony jedzie w górę, spod spodu wychodzi druga ze stopki). Stopka na stronie projektu ma być niższa, ustawienia animacji poklatkowej bez zmian, obrazek ma po prostu mniej urosnąć. Prosił o pomoc w decyzji, czy Previous / Next mają być w stopce.
- Decyzja (Claude, za zgodą kierunku od koordynatora): Previous / Next tylko raz, w treści strony, nie w stopce. Robocza 3 i jej szablon bez zmian (tam dubel został).
- Nowy szablon tylko dla robocza 4: „Navi-Footer (robocza 4 - niższa stopka)” `gPOasLPSY` (kopia `N_JvsmWJG`; Desktop `kZmQjiWeq`, Tablet `fbLXgXRjK`, Tablet landscape `u9NLSvYa_`, Phone `NhdZ2lI5J`).
- Framer nie umie „100vh minus X”. Obejście: stopka `X1L72KaFM` dalej 100vh, ale jej góra to pusty pasek `cuSkggBP_` (145 px Desktop, 136 px Tablety, na telefonie ukryty). Na stronie sekcja `RoGdgo7Lo` ma stałą wysokość 335 / 295 px, a tor `ZnD2LbTpL` w środku jest wyższy i wystaje pod nią dokładnie o wysokość paska. Napisy (sticky) zatrzymują się 20 px od góry, biel dojeżdża do 40 px pod nimi i koniec, szara stopka zajmuje resztę ekranu.
- **Zależność:** wysokość paska = wysokość napisów (wrapper `FFhiuqHjS`) + 25 px. Zmiana wielkości napisów = poprawić pasek w szablonie. Wysokość sekcji = górny padding toru + 175 px.
- Obrazek: kontrolki komponentu wideo bez zmian. Ramka `cA9gB67T6` ma na Desktopie wysokość 45vh, a wideo `hP8VFAHyr` proporcje 3:2 i max 100% szerokości, więc w niskim oknie obrazek maleje w całości (bez przycięcia) i trzyma prawą krawędź. Min. wysokość stopki 725 px (Desktop, Tablet landscape), było 820.
- Telefon: bez zmian (zwykły układ, bez sticky).
- Sprawdzone: zrzuty szablonu (4 rozmiary) i strony (3), model końca strony w przeglądarce dla 1440×780, 1440×900, 1920×950. W oknie niższym niż 725 px napisy na samym końcu uciekają trochę ponad ekran. Niesprawdzone: Preview Framera (brak dostępu).

### 2026-12-24 · ED Official: Previous / Next przy stopce tylko na stronie pojedynczego projektu - ✅ zasada
- Piotr (rozmowa głosowa): „chcę mieć te previous i next w stopce, tylko i wyłącznie na tej stronie wybranego projektu”.
- **Zmiana tego samego dnia:** na robocza 4 Previous / Next są w treści strony, nad stopką, a nie w szablonie (wpis wyżej). Żadna stopka nie powinna ich mieć; zostają jeszcze tylko w szablonie robocza 3.
- Sprawdzone (stan przed zmianą): Previous / Next ma tylko szablon `N_JvsmWJG` (robocza 3 i 4). Home, About, Work, `/work/:slug`, strony testowe (`eXZyJj6ik`) i robocza 2 (`ZHcRxIssE`) mają stopkę bez nich.
- Jak pilnować: nie dodawać Previous / Next do wspólnego szablonu `eXZyJj6ik` i nie ustawiać `N_JvsmWJG` na innych stronach. Przy przenoszeniu gotowego układu na docelową stronę projektu (`/work/:slug`) użyć szablonu niższej stopki `gPOasLPSY`, a nie zmieniać wspólnego. Previous / Next są w treści strony, więc można je podpiąć pod CMS.

### 2026-12-24 · ED Official: Sun Creature robocza 4 (ta sama strona, czysta struktura) - ✅ zbudowana, 🟡 ruch do sprawdzenia w Preview
- Prośba Piotra: spojrzeć na stronę jak na płaski obrazek, zbudować ją logicznie od zera według kursu, bez zbędnych stacków i kolumn; wygląd i wszystkie efekty bez zmian. Nazwa od Piotra: robocza 4.
- Strona `/sun-creature-robocza-4` (`l1K1vu7_z`; Desktop `GZUDM37Ln`, Tablet `JtWn81hyr`, Phone `DLiWQQWz3`). Powstała z kopii robocza 3, przebudowanej według nowego planu, żeby ustawienia efektów przeszły bez przepisywania. Robocza 3 bez zmian. Drzewo i kotwice: `framer-map.md`.
- 70 warstw zamiast 176 (82 z nich to ścieżki ukrytej kreski ziemi, bez nich było 94); 0 ukrytych na Desktopie zamiast 87.
- Usunięte: trzy kolumny intro z ukrytym rysunkiem, rokiem i ziemią; podwójny stack i spacer przy zdaniu; kolumna i sticky wokół pionowego zdjęcia (nie dawały ruchu, bo zdjęcie wyznacza wysokość wiersza); zapasowe zdjęcie; stary licznik i odcinki karuzeli; osobna ramka linii postępu; osobna kotwica paralaksy zdjęcia 1 (celem jest teraz sama sekcja intro).
- Zostały celowo: kolumna opisu (Framer nie przyjmuje szerokości `fr` na warstwie sticky), 2 maski napisów intro, 3 kotwice scrolla, odstęp 160 px pod Previous / Next (droga sticky; padding by nie zadziałał).
- Tagi: jeden H1 w treści strony (tytuł EN). Tytuł PL, zdanie, opis i tytuły Previous / Next to P; wygląd bez zmian.
- Szablon wspólny z robocza 3 (`N_JvsmWJG`). Za zgodą Piotra (2026-12-24) tytuły w kopii Previous / Next w stopce zmienione z H1 na P, wygląd bez zmian: robocza 4 ma razem ze stopką jeden H1. W treści robocza 3 zostały dwa dodatkowe H1 (`Ros4doc1V`, `hKe4oF6Bf`), strona nieruszana jako wersja do porównania. Wysokość intro (408 / 400 / 340) dalej musi się zgadzać ze strefą navi w szablonie.
- Sprawdzone: zrzuty całej strony na 3 rozmiarach (Desktop identyczny co do piksela, na Tablecie i Phone tylko przesunięcia rzędu 1 px), porównanie ustawień efektów. Niesprawdzone: ruch na żywo i szerokości powyżej 1200.

### 2026-12-24 · ED Official: nowa strona Sun Creature robocza 3 (wariant E z Figmy) - ✅ (Preview do sprawdzenia)
- Piotr: „Wdróż wariant E do Framera jako osobną nową stronę”. Wzór: Figma E.D. Web, węzeł 981:2 (tylko Desktop 1200).
- Strona `/sun-creature-robocza-3` (`c71vWsLff`, „Sun Creature (robocza 3, wariant E, bez CMS)”) to kopia robocza 2 z własną kopią szablonu „Navi-Footer (robocza 3 - navi spychany zdjęciem)” (`N_JvsmWJG`). Robocza 1 i 2 bez zmian.
- Intro / strefa navi (`D8Kj7u6YQ`) / kotwica paralaksy (`K9R3KTZUA`): 80vh Desktop, 70vh Tablet i Phone (równe).
- Details: nagłówek (tytuł Serif S, h2; metryczka Sans) i opis przeniesione z drugiej sekcji Statement (usunięta) do kolumny informacji (sticky, top 100). Opis nowym stylem **Serif XS** 20/20/18 (Piotr wiedział, że dojdzie jeden styl). Padding sekcji 200 / 120 / 80 u góry.
- Tabs section `wBsb_Pnyr`: 4 instancje komponentu „Zakładka (akordeon)”: Client, Specifications (otwarta: Material Reed, Year 2026, Dimensions [to be added]), Press, Location (Łąki Golędzinowskie meadows by the Vistula, Warsaw). Brakujące dane jako „[to be added]”, nic nie wymyślone.
- Gallery `f1mehH7uG`: natywna karuzela (snap, bez pętli), 5 zdjęć 960×640 (T 600×400, P 300×200), wychodzi do prawej krawędzi ekranu. Pasek postępu: odręczna linia + odcinki z `carousel_dots` (aktywny ciemny), licznik `aktywna / wszystkie` ze zmiennych karuzeli. Na canvasie licznik pokazuje „1 /”, a odcinków 3 - liczba stron liczy się dopiero na żywo: sprawdzić w Preview.
- Project navigation `aOXDFuTbQ`: Previous project „To Myself” (Do siebie), All works (`/work`), Next project „Rain Dance” (Taniec deszczu) - z pól Previous / Next work w CMS, linki do stron prac. Zdjęcie na hover - nie (tylko pomysł).
- Bez kodu. Tekst opisu nadal roboczy (z Płanetnika), współautorstwo Jana Sajdaka niepotwierdzone.

### 2026-12-24 · Figma, wariant E: odstęp nad zakładkami i pasek postępu - ✅ (prośba Piotra)
- Tabs section: górny padding 160 zamiast 120 (tyle samo co nad galerią). Pasek postępu pod galerią na całą szerokość kolumny (1120 zamiast 910), licznik „1 / 5” pod paskiem.

### 2026-12-24 · Figma, wariant E: opis pracy szeryfem - 🟡 propozycja (rozmiar do potwierdzenia)
- Piotr: szeryf służy do opowiadania, więc opis w kolumnie sticky raczej w Instrument Serif. Opis `981:31`: Instrument Serif 20 / 130% zamiast Sans 16. Nazwa (Serif S 24) i metryczka (Sans 16) bez zmian.
- 24 px (Serif S) Piotr uznał wcześniej za za duże, a 20 px sam ustawił w swojej makiecie `961:366`. We Framerze nie ma stylu 20 px, więc po akceptacji potrzebny byłby nowy (zasada w `typografia.md`: Instrument Serif od ok. 22 px w górę).

### 2026-12-24 · Figma: wariant E strony projektu - 🟡 propozycja (czeka na ocenę Piotra)
- Prośba Piotra: przy opisie dyskretniejsza nazwa „Sun Creature” (kolejne powtórzenie), odrobinę większa niż tekst; w tej sekcji bez rysunku stwora, bo kolumna z tekstem będzie sticky; pod galerią pasek postępu z B.
- Ramka **E - Dyskretna nazwa** `981:2`, kopia D (D bez zmian): nazwa Serif S 24 zamiast Serif L 48, rysunek usunięty (nowe miejsce czeka na wybór z 5 pomysłów; pomysły 2 i 3 odpadają, bo są w tej sekcji), pasek postępu z B.
- **Sprostowanie:** pasek postępu da się zrobić bez kodu. Wbudowany efekt **Carousel** we Framerze udostępnia numer aktywnego zdjęcia i powtarzane znaczniki (przewodnik Framera „Carousel”, sprawdzony 24.12, jeszcze nie zbudowany). Pasek składa się wtedy z odcinków i przeskakuje zdjęcie po zdjęciu, nie płynnie. Wcześniejsza uwaga „wymagałyby kodu” (wariant D) jest nieaktualna co do paska.

### 2026-12-24 · Figma: 5 pomysłów na rysunek stwora na stronie projektu - 🟡 propozycja (Piotr wybiera)
- Fragmenty pod wariantami na stronie „projekty”, warianty A-D bez zmian: 1 Wschód zza zdjęcia `980:2`, 2 Grzywa w tle `980:19`, 3 Zza pionowego zdjęcia `980:53`, 4 Na linii zakładek `980:87`, 5 Na końcu galerii `980:144`. Zbiorczy zrzut: pliki projektu `ewa-dabrowska/makieta-sun-creature/stwor-5-pomyslow.png`.
- Rekomendacja Claude: 1. Wszystkie do zrobienia bez kodu; przy innej skali potrzebny osobny plik SVG z dopasowaną grubością kreski (Framer skaluje kreskę razem z grafiką), dla każdej pracy osobno.

### 2026-12-24 · Figma: wariant D strony projektu - 🟡 propozycja (czeka na ocenę Piotra)
- Prośba Piotra: zakładki oraz previous / next z A, zdjęcia w galerii z B, inne miejsce rysunku stwora niż pod wyśrodkowanym tekstem, mniejszy opis, inny odstęp po drugim szerokim zdjęciu, prostsze strzałki.
- Ramka **D - Rysunek przy opisie** `974:2` (strona „projekty”), kopia A; A, B, C bez zmian. Rysunek w lewej kolumnie pod opisem, stopy równo z dołem pionowego zdjęcia (skala 1,2). Opis: Sans 16 zamiast Serif S 24. Odstęp szerokie zdjęcie → tytuł: 200 zamiast 140. Galeria bez licznika i paska postępu (wymagałyby kodu). Strzałki z prostym ogonkiem.

### 2026-12-24 · Figma: 3 warianty strony projektu (Sun Creature 1200) - 🟡 propozycja (Piotr wybiera)
- Prośba Piotra: po drugim szerokim zdjęciu tytuł, autorzy, miejsce, rok i opis, po prawej pionowe zdjęcie; niżej otwierane zakładki Client, Specifications, Press, Location; galeria pozioma ze scrollem w prawo; na końcu poprzedni / następny projekt.
- Strona „projekty” (`961:3`), kopie ramki `961:366` (oryginał bez zmian), bez auto layoutu: **A - Spokojna lista** `972:2` (akordeon na całą szerokość, równe zdjęcia, duże linki), **B - Zakładki pod zdjęciem** `972:197` (akordeon w prawej kolumnie, tekst sticky, okładki), **C - Zakładki poziome** `972:382` (rząd zakładek, rytm pion-poziom, rysunki prac). Góra strony i stopka wspólne.
- Rekomendacja Claude: A (najprostszy do zbudowania bez kodu przed 31.12 i na telefonie).
- Dane z CMS: reed, 2026, Warsaw; poprzednia „To Myself”, następna „Rain Dance”. Brakuje (TODO od Ewy): klient, wymiary, prasa, link do mapy. W makiecie oznaczone szarym „[to be added]”.
- Screena ze stylem zakładek nie było w wiadomości ani w pliku; użyty akordeon z rysowanymi liniami ze stopki.

### 2026-12-23 · Sun Creature (robocza 2): pasek dopasowany do intro 80vh na Desktopie - ✅
- Piotr ręcznie zmienił intro `MKz6PLqVY` na Desktopie na 80vh. Strefa paska `d8XO0yf5e` (szablon, Desktop) i kotwica paralaksy `OU1xFvW0F` (Desktop) też 80vh, żeby pasek ruszał w górę dokładnie przy zetknięciu ze zdjęciem. Tablet, Tablet landscape i Phone dalej 70vh wszędzie.

### 2026-12-23 · Figma: statyczna makieta Sun Creature 1200 - ✅ (czeka na obejrzenie przez Piotra)
- Prośba Piotra: strona „Sun Creature (robocza 2, bez CMS)” z ED Official (`c1PyIzF6U`) przeniesiona do Figmy, strona „projekty” (`961:3`), ramka „Sun Creature - Desktop 1200” (`965:2`, 1200 x 7775). Teksty edytowalne, zdjęcia i rysunki jako osobne warstwy.
- Założenia: ekran 1200 x 800 (intro 640 = 80vh, Statement i stopka 800), zdjęcia z paralaksą w położeniu neutralnym, film w stopce jako pierwsza klatka.
- To zdjęcie stanu z 23.12: nie synchronizuje się z Framerem. We Framerze nic nie zmieniono.

### 2026-12-23 · Sun Creature (robocza 2): typografia sekcji Statement - ✅
- Piotr: nazwa projektu, informacje pod nią i opis mają mieć własne style. Użyte istniejące style, bez nowych: tytuł **Serif L** (48/40/32, tag h2, bo H1 jest w intro), metryczka (autorzy; miejsce · rok) **Sans** (16/16/15, p), opis **Serif M** (36/32/24, bez zmian).
- Układ w `JQIn93b8t`: nowa ramka „nagłówek (tytuł + metryczka)” `XYQvPjGdL` (odstęp 12, Phone 8) z ramką „metryczka” `bJKxyeW7h` (odstęp 2); odstęp nagłówek → opis 40 (Phone 32). Ręczne rozmiary 20/15 px w metryczce zastąpione stylem. Usunięta pusta ramka `nl8VuCJc3`. Treści i oryginał w Gallery bez zmian.

### 2026-12-23 · Sun Creature (robocza 2): miejsce i rok w Statement - ✅
- Piotr: w warstwie `hqKpikYJu` (sekcja Statement) po „Warsaw, Poland” kropka, a za nią 2026. Tekst: „Warsaw, Poland · 2026” (kropka w połowie wysokości, na stronie nie było innego separatora). Warstwa nie jest podpięta pod CMS. Tablet i Phone dziedziczą. Rok 2026 z CMS (pole Year).
- Wyszukane na prośbę Piotra: opis Słonecznego Stwora ze zrzutów to tylko zdanie z Locations „A work on the Łąki Golędzinowskie meadows by the Vistula in Warsaw.” (EN). Description w CMS pusty w Official i robocze. Statement na robocza 2 opiera się na tekście Płanetnika.

### 2026-12-23 · ED Official: pasek nawigacji znów chowa się przy scrollu w dół - ✅ (Preview do sprawdzenia)
- Piotr (rozmowa głosowa): górny pasek ma się chować w górę przy scrollu w dół i wracać przy scrollu w górę. Cofa decyzję z 2026-12-21.
- W `Overrides/FooterReveal.tsx` (`withNaviReveal`) przywrócona linia `else if (y > lastY + 1) setShown(false)`. Reszta bez zmian (na stopce pasek widoczny, wariant Navi footer).

### 2026-12-23 · Favicona, runda 2: numery 4, 5 i 6 - 🟡 propozycja (Piotr wybiera)
- Piotr z 10 propozycji wybrał do dopracowania numery 4, 5 i 6. Każdy ma teraz trzy wersje (a, b, c): mniej promieni, grubsze linie.
- Plansza: https://claude.ai/artifact/V2gGBTBJqi9c7MEEwUdjoB. SVG: `content/favicona/runda-2/`, PNG 64 px: folder projektu `ewa-dabrowska/favicona/runda-2/`.
- Rekomendacja Claude: 6b (twarz z pofalowanym brzegiem), a jeśli mają być promienie, to 5a. Nic nie wgrane do Framera.

### 2026-12-23 · Favicona z głową Słonecznego Stwora: 10 propozycji - 🟡 propozycja (Piotr wybiera)
- Piotr: ciekawie umieszczona głowa stwora, cała albo wycinek, mocno uproszczona, bo favicona jest malutka.
- Plansza: https://claude.ai/artifact/LFE5eSKwQsLQNX7uEGoxXs. Pliki SVG: `content/favicona/`, skrypty: `tools/favicona/`, PNG 64 px: folder projektu `ewa-dabrowska/favicona/pliki/`.
- Rekomendacja Claude: nr 6 „Sama twarz” (najczytelniejsza w 16 px), druga nr 5 „Wschód” (z grzywą).
- Rozmiary: karta przeglądarki 16 px (ostre ekrany 32 px); Framer zaleca PNG 64 × 64, można dodać osobną wersję na jasny i ciemny motyw (Site Settings → General).
- Nic nie wgrane do Framera. Po wyborze: dopracować jedną wersję i wgrać do ED Official.

### 2026-12-22 · Kopie Home A, B, C: ten sam sticky cytat - ✅ (czeka na obejrzenie w Preview)
- Piotr: „dodaj ten efekt sticky też na tych kopiach”. Ustawienia takie same jak na Home (dwa wpisy niżej), komponent słów `P64NhqemE` wspólny.
- Ramka cytatu / słowa (sticky) / znaczniki / koniec: A `b2LnoVrrs` / `x8ailkUv6` / `EOLFUdght` / `rONzhDpJm`; B `mA5aZfrTE` / `aagOv89u2` / `hidiGBOik` / `GZsZ9j26f`; C `vwxiJSX88` / `DoDXCrr78` / `bR4pVeuOx` / `H54u0LelM`.
- **B: cytat nie nachodzi na duży rysunek.** Przy szerokości 1200 kończy się na dole zdjęcia, do rysunku zostaje ok. 150 px (wyliczone z układu).
- Rysunki i wiersze bez zmian (zrzuty na trzech szerokościach). Pełnego scrolla w Preview nie sprawdzono, nic nie opublikowane.

### 2026-12-22 · Home, cytat: przypięcie kończy się na dole zdjęcia - ✅ (czeka na obejrzenie w Preview)
- Piotr: cytat jechał na sam dół całej sekcji, ma zatrzymać się przy zdjęciu. Na końcu dolna krawędź liter bez ogonków ma się zrównać z dolną krawędzią zdjęcia (prośba dotyczyła `/about`, na Home zrobione tak samo). **Zastępuje opis drogi sticky, znaczników i tempa we wpisie niżej.**
- `about-quote` `Gao9VgtXv` (komputer): już nie sticky, proporcje 1,5 (jak zdjęcie), więc ma zawsze wysokość zdjęcia. **Sticky (top 84) jest teraz stack słów `ag6D4yGhE`**, wysokość **76 px** = od góry tekstu do linii bazowej drugiego wiersza; ogonki wystają poza ramkę (overflow visible, nie przycinać).
- Znaczniki przeniesione do `about-quote`: `jm6NZqkg5` top -84, bottom 160 (= 76 + 84), ostatni slot 1.76fr, czyli ostatnie słowo startuje na 85 % drogi, jak na /about. Nowy `eaTdblo8K` (`quote-word-end`, bottom -20, wys. 180) trzyma słowa białe do końca.
- Inna wysokość tekstu lub kadr zdjęcia = poprawić 76 / 160 / 180 albo proporcje `about-quote`. Tablet i telefon bez zmian (proporcje wyłączone, wysokość auto).
- Odstępy: Piotr miał wrażenie, że urosły. Porównanie z kopiami `/home-test-a` i `-b`: odstępy i paddingi takie same na trzech szerokościach, wysokość sekcji jak przed zmianą (1404 / 1726 / 1106), więc nie było czego przywracać.
- **Wariant B rysunków:** cytat nie schodzi już poniżej zdjęcia, więc rysunek obok listy Practice (poniżej dołu zdjęcia) nie nachodzi na niego.

### 2026-12-22 · Home, cytat w ciemnej sekcji About: sticky + słowa po kolei - ✅ (czeka na obejrzenie w Preview)
- Piotr: cytat „Every blade of grass is worth attention. Every love needs courage.” ma zatrzymywać się u góry ekranu, a słowa mają się pojawiać po kolei, jak w drugiej sekcji `/about`. Zrobione na prawdziwej Home w ED Official, natywnie, bez kodu, nic nie opublikowane.
- **Komputer (od 1200 px):** ramka `about-quote` `Gao9VgtXv` jest sticky, `positionStickyTop` **84 px** (24 px pod paskiem 60 px, jak na /about). Słowa rozjaśniają się z 25 % do pełnej bieli.
  - Słowa: stack `ag6D4yGhE` „cytat - słowa (rozjaśniają się ze scrollem)” w `about-quote`, 11 instancji komponentu „Słowo cytatu Home (jasne / białe)” `P64NhqemE` (kopia `GaHOswr6g` z białym tekstem; warianty `eS0i3hPM_` / `Y1KOcY6PL`). Gap „0px 6px” = naturalna spacja, maxWidth 500 łamie cytat po „attention.”.
  - Znaczniki: `jm6NZqkg5` „znaczniki cytatu - droga sticky” w `photo-block` `c6JZzpI9i`, absolute, top **-84**, bottom 0, 11 slotów fr (`quote-word-1…11`), ostatni 18.9fr. Ostatnie słowo rozjaśnia się po ok. 335 px scrolla (okno 1200), gdy zdjęcie wyjeżdża z ekranu; tempo ok. 34 px na słowo.
  - Zmiana sticky top o X = top `jm6NZqkg5` o -X. Tempo = zmiana fr ostatniego slotu (większe = szybciej).
- **Gdzie kończy się przypięcie:** cytat odkleja się, gdy jego dół zrówna się z dołem prawej kolumny (dół „Read more”), czyli jedzie obok zdjęcia i całej listy Practice (ok. 800 px drogi przy oknie 1200).
  **Wariant B rysunków:** duży rysunek pod cytatem w lewej kolumnie nachodziłby na jadący cytat. Trzeba włożyć go do `about-quote` (jedzie razem z cytatem) albo skrócić drogę sticky tak, żeby kończyła się nad rysunkiem.
- **Tablet i telefon:** bez sticky, bo wszystko jest w jednej kolumnie i cytat wjechałby na zdjęcie. Zwykły tekst `qt9sZsl_v` z natywnym Text Effect (słowa po kolei przy wejściu na ekran), jak na /about na telefonie. Dawne wjeżdżanie całego cytatu od dołu (appear) usunięte, żeby efekty się nie nakładały.
- Zmiana treści cytatu = zmienić `qt9sZsl_v` (tablet, telefon) i instancje słów (komputer).
- Układ obejrzany na canvasie na trzech rozmiarach. Zrzut z Framera w pozycji przewiniętej pokazał 3 pierwsze słowa jasne, zgodnie z wyliczeniem. **Pełnego scrolla w Preview nie sprawdzono** (przeglądarka Claude nie jest zalogowana do Framera).
- Kopie `/home-test-a, -b, -c`: efekt dodany później tego samego dnia (wpis wyżej).

### 2026-12-22 · Ewa na About: mruganie zamiast machania ręką - 🟡 propozycja
- Piotr: „zamiast machania ręką zrób, żeby co jakiś czas mrugała naturalnie oczami”.
- Szkic: `tools/ewa-machanie/mruganie.html` (podgląd: https://claude.ai/artifact/PQ1rkMLywJe3k5TxfFnbKy). Ręka na biodrze jak na stronie.
  Mrugnięcie ok. 0,25 s (powieka opada 0,07 s, przerwa 0,04 s, podnosi się 0,15 s), odstępy losowe 2,5-6 s, co piąte podwójne.
- Machanie (wariant C2) zostaje w repo jako odłożone. Strona i komponent we Framerze bez zmian.

### 2026-12-22 · Podkreślenia linków 80%, odstęp do ikony w dymkach 8 px - ✅
- Piotr: tam, gdzie linki są podkreślone, sama kreska ma krycie 80% (tekst bez zmian); w dymkach przy pineskach odstęp tekst-ikona 8 px zamiast 6.
- ED Official: styl Sans Link ma `textDecorationColor` rgba(27, 27, 27, 0.8) (miejsca w kafelkach i dymkach, aktywny język w stopce).
  Kolor kreski jest wpisany na stałe: link w innym kolorze (np. biały na ciemnym tle) musi dostać własny kolor kreski.
- Kreski rysowane, opacity 0.8: Grid / List na /work, „Get in touch” w stopce, „Read more” na Home.
- Dymki: wszystkie 4 miejsca we wszystkich 10 wariantach `map frame`. Część wariantów miała własny odstęp, więc przy zmianach poprawiać też warianty.
- Bez zmian: strzałki rysowane pod „Explore Works” i „View selected works” oraz strzałka w przycisku „See the work” (6 px, to przycisk).

### 2026-12-22 · Home, grafiki liniowe w ciemnej sekcji About: trzy szkice - 🟡 (czeka na wybór Piotra)
- Piotr zgodził się na szkice (pierwszy ekran i latające kafelki bez grafik).
- Szkice (komputer, telefon, cała strona Home): https://claude.ai/artifact/VX7TjHtae4G8rhyjQdVqPf; kopia w plikach projektu `ewa-dabrowska/home-grafiki-liniowe/`.
  - **A:** mały biały rysunek przy każdym wierszu Practice, stoi na kresce wiersza. Wiersze 96 px zamiast 69 (telefon 78 zamiast 58). Rekomendacja Claude: bez nowej animacji i załatwia też urozmaicenie wierszy.
  - **B:** jeden duży rysunek w pustej lewej kolumnie pod cytatem, zmienia się po najechaniu na wiersz; na telefonie stały. Sticky cytat musi zatrzymać się nad rysunkiem.
  - **C:** cztery rysunki na wspólnej linii ziemi pod całą treścią, przed stopką. Wiersze bez zmian. Sekcja ok. 110 px dłuższa.
- Rysunki z `content/ikony/`: herd (Land Art), lezaca-bogini (Sculpture), wirowanie (Drawing & stop-motion), singers-from-cered (Sound). Do Sound brakuje własnego rysunku: Singers from Cered to w bazie Land Art, użyte zastępczo.
- Przy wdrożeniu: wektory Framera, kreski białe (token Paper), kontur ok. 1,6 px, bez własnej linii ziemi (jest nią kreska wiersza).
- **Kopie w ED Official (22.12, prośba Piotra „pokaz kazdy na kopii strony home”).** Prawdziwa Home bez zmian, nic nie opublikowane. Trzy strony robocze (draft):
  - `/home-test-a` `SwS7N2FTV`: rysunki SVG w wierszach, padding wierszy 34 (telefon 26).
  - `/home-test-b` `tfPoltmG2`: lista Practice jako osobny komponent „Home test B - lista z rysunkiem” `FbCsNSJWn` (6 wariantów: 01-04 zmieniane przez Mouse Enter na wierszu, Tablet, Telefon bez hovera). Ostatni najechany rysunek zostaje. Na tablecie i telefonie stały rysunek nad Practice (`uoPEMGTJy`).
  - `/home-test-c` `NMd2fVzcP`: ramka „rysunki na linii ziemi” `HVIW5PIrA`, większy dolny padding sekcji.
  - Obejrzane na canvasie (komputer, tablet, telefon). **Hover i scroll niesprawdzone w Preview** (przeglądarka Claude nie jest zalogowana do Framera). Kopie mają ten sam sticky cytat co prawdziwa Home (dodany później, 22.12). Wdrażać na aktualnej Home, nie podmieniać jej kopią. Cytat kończy przypięcie na dolnej krawędzi zdjęcia, więc rysunek w B (stoi niżej, przy liście Practice) na niego nie nachodzi.
- **D, czwarty wariant (22.12, prośba Piotra na bazie C):** `/home-test-d` `Z7aw4yPZB`. Practice jako cztery kolumny na całą szerokość: duży numer z kropką (Serif XL), tytuł (Serif S), pod nim rysunek na kresce. Rekomendacja Claude: teraz D zamiast A.
  - About-wrapper `YfJmDqPhK` jest pionowy: ramka „cytat i zdjęcie” `qUws5Q6lm`, pod nią `practice` `OznDEwoxD` (siatka `rmNy3RFUS`: komputer i tablet 4 kolumny, telefon 2 x 2) i „Read more”.
  - Kolumny pojawiają się po kolei: Appear Effect na Scroll Target, znaczniki „znacznik kolumny 01…04” w `practice` (co 100 px na komputerze, 90 na tablecie). Większy odstęp znaczników = kolejna kolumna później.
    Na prośbę Piotra (22.12) kolumny wjeżdżają od dołu ekranu: start y 400 px, bez zanikania, 1,4 s, opóźnienie 0 / 0,15 / 0,3 / 0,45 s. About-wrapper musi mieć przycinanie (clip), bo chowa kolumny przed wjazdem.
  - Singers from Cered: boczne postacie obniżone w SVG, żeby wszystkie trzy stały na kresce (w C dwie wiszą).
  - Obejrzane na canvasie, **scroll niesprawdzony w Preview**.
- Po wyborze: wdrożyć na prawdziwej Home, potem usunąć cztery kopie i komponent testowy.

### 2026-12-21 · Machanie: kierunek = wariant C, poza jak na szkicu Piotra - ✅
- Piotr: „C jest chyba najbliżej”, ale moment machania ma wyglądać jak na jego szkicu: ramię (3) przy ciele, łokieć nisko
  (na wysokości dołu kurtki), przedramię (2) pionowo w górę, otwarta dłoń (1) od wewnątrz z rozstawionymi palcami
  na wysokości twarzy, po bokach dłoni krótkie kreski ruchu.
- Zrobione jako wariant C2 w `tools/ewa-machanie/` (dłoń przy podnoszeniu podmienia się z profilu na otwartą).
  Następny krok: dopracowanie C2, potem komponent kodowy z kontrolkami.
- 2026-12-22 Piotr: przedramię (2) zgina się w drugą stronę, czyli do środka, i idzie w górę przed ciałem, a ramię (3) przy machaniu
  przybliża się do linii torsu. Poprawione w C2 (łokieć przechodzi przez pełne zgięcie, przedramię rysowane przed ramieniem).
- 2026-12-22 Piotr: to nie obrót jak wskazówka zegara, tylko obrót połączony z lekką rotacją ramienia; dłoń nie musi iść tak wysoko.
  Poprawione: przedramię najpierw idzie do przodu (skraca się), potem w górę; ramię lekko odchyla się i wraca; dłoń na wysokości brody.
- 2026-12-22 Piotr: górna linia ramienia (3), od barku do łokcia, za mało opadała. Ramię w pozie machania opuszczone mocniej (bliżej pionu).
- 2026-12-22 Piotr doprecyzował: rotacja dotyczy przedramienia (2). Dodany skręt przedramienia wokół własnej osi w trakcie unoszenia
  (zwęża się i kreski przesuwają się w poprzek), skręt ramienia (3) zmniejszony.
- 2026-12-22 Piotr: obrót dłoni (1) przy samym pasie był niepoprawny (dłoń zaginała się w dół). Teraz nadgarstek obraca się razem
  z przedramieniem: dłoń odrywa się od biodra palcami do przodu i dopiero potem obraca się wnętrzem do patrzącego.
- 2026-12-22 Piotr: bez obrotu dłoni na końcu przy linii pasa. Przy opuszczaniu dłoń obraca się jeszcze na wysokości klatki,
  a od brzucha do biodra tylko dojeżdża, z palcami cały czas skierowanymi w bok.

### 2026-12-21 · ED Official `/work`: numery prac ukryte (Grid i List) - ✅
- Piotr: „numeracja na liście jest już niepotrzebna”, w kafelkach i na liście też. Numery tylko ukryte (visible false), nie usunięte: List `eXFwda7xu` (D/T/P), Grid `ttbJ9smC3` w 3 wariantach work-image-reveal. Pole CMS Works no. i podpięcia zostają, więc łatwo przywrócić.

### 2026-12-21 · ED Official: menu zostaje w Sans Medium - ✅ (bez zmian)
- Piotrowi menu wydało się za grube. Po liście miejsc z tym samym stylem (nazwy prac, numery, Grid / List) zdecydował: „Zostawiamy”.

### 2026-12-21 · ED Official `/work`, Grid: nazwy prac tym samym szeryfem co na liście - ✅ (bez publikacji)
- Piotr: nazwy w kafelkach i na liście „muszą być pisane tym samym fontem, bo to byłaby duża niekonsekwencja”.
- Komponent work-image-reveal: tytuł `ZozyjWv8S` na Serif S, tag p. Numer `ttbJ9smC3` zostaje Sans Medium, wysokość 28px i wyrównanie tekstu do środka, żeby stał w linii z nazwą także przy nazwie w dwóch wierszach (telefon).
- ✅ Home: 4 nazwy pod zdjęciami (`r8ch3aLFh`, `YHfuqJGDs`, `RucdMe4HQ`, `lJuMJJDg5`) też Serif S (zgoda Piotra). Warunek Piotra: zdjęcia nie mogą się przesunąć. Dlatego podpisy mają **stałą wysokość 22.4px (Phone 21px)**, jak przed zmianą; tekst wystaje kilka px w dół, bez przycinania. Nie zmieniać na auto: część ramek jest przypięta do dołu i zdjęcia przesuną się o ok. 6px. Pozycje przed i po identyczne na D / T / P; Preview jeszcze nie.

### 2026-12-21 · ED Official `/work`, List: nazwy prac szeryfem - ✅ (bez publikacji)
- Piotr po analizie 11 stron (`typografia.md`): „na liście ja też chcę mieć nazwy prac szeryfem pisane”.
- Tytuł `hpqjD0NJd`: Serif S `Q3bQosXBo` (24 / 24 / 22), tag p. Numer, lokalizacja i rok bez zmian (sans).
- Wiersz `r4inptKm3` i info `QwMIvc487` na Desktop/Tablet: wyrównanie do środka (było do góry), żeby szeryf i sans stały na jednej linii. Phone: do góry. Wiersz ok. 70 → 77px.
- Sprawdzone na zrzutach D / T / P, w Preview jeszcze nie.

### 2026-12-21 · ED Official: 8 stylów tekstu, nigdzie wielkich liter - ✅ (wdrożone, bez publikacji)
- Piotr czuł, że traci kontrolę nad fontami, i pytał, czy gdziekolwiek mają być wielkie litery. Z dwóch wersji (A nigdzie, B tylko w etykiecie nad nagłówkiem) wybrał **A**.
- Te same dwa kroje, 8 stylów zamiast 22, wszystkie teksty podpięte. Lista i ID: `design-system.md`; mapowanie, tagi i drobne zmiany tekstów: `typografia.md`.
- Powód: odręczne logo i szeryf są miękkie, wersaliki konkurowały z pracami; mniej wyjątków do pilnowania.

### 2026-12-21 · ED Official `/work`: nazwy prac wersalikami (Grid i List) - ❌ cofnięte tego samego wieczoru (Piotrowi nie pasowało; wrócił zwykły zapis, preset `U4oNHXQUs` usunięty, Grid znów na Caption big, `LJseoCv22` bez uppercase)
- Piotr: nazwy projektów na liście w obu widokach pisane wielkimi literami. Tylko wygląd (textTransform uppercase), teksty w CMS bez zmian (dalej „Taniec Deszczu” itd.).
- List: preset Caption big L (lista) `LJseoCv22` dostał uppercase. Grid: nowy preset **Caption big Upper (tytuł Grid)** `U4oNHXQUs` (kopia Caption big 15/15/14 + uppercase) na tytule `ZozyjWv8S` w 3 wariantach work-image-reveal. Caption big `LGS6bhelZ` bez zmian, bo używają go też Home, stopka i lokalizacje.

### 2026-12-21 · ED Official `/work`, List: równiejsze odstępy między kolumnami - ✅
- Piotr: odstęp między kolumną lat a strzałkami był nieproporcjonalnie duży; wyrównać bez ruszania odstępu numer-nazwa (8px).
- Szerokości kolumn Desktop/Tablet: numer+nazwa `QwMIvc487` 2fr, lokalizacja `cq4sXRKa4` 2fr, rok `Joc0JAvEg` 1fr (było 1fr / 1fr / 1fr), strzałka 64px. Puste miejsce między kolumnami wyszło podobne (Desktop ok. 210-270px). Phone bez zmian.

### 2026-12-21 · ED Official `/work`, List: wyższe wiersze - ✅
- Piotr: „każdy wiersz na widoku list trochę wyższy”. Padding wiersza `r4inptKm3` góra/dół: Desktop/Tablet 16 → 24px (wiersz ok. 54 → 70px), Phone 16 → 20px (ok. 82 → 90px; rok `Joc0JAvEg` absolute top 20 → 24).

### 2026-12-21 · ED Official `/work`, List: numer-nazwa stałe 8px jak w Grid - ✅
- Piotr: „daj tyle samo, ile na widoku grid”. Numer `eXFwda7xu` przeniesiony do info `QwMIvc487` (pierwsze dziecko), szerokość auto; info na Desktop/Tablet poziome z gap 8px, na Phone pionowe (numer tam ukryty). Nazwy nie stoją już w równej kolumnie: każda zaczyna się 8px za swoim numerem (świadomie, decyzja Piotra). Zastępuje wcześniejszą stałą kolumnę numeru (64 → 40 → 32px).

### 2026-12-21 · ED Official `/work`, List: mniejszy odstęp numer-nazwa - ✅
- Prośba Piotra: „zmniejsz odległość od numerka do nazwy projektu”. Kolumna numeru `eXFwda7xu` 64px → 40px, potem na prośbę Piotra („daj 12”) → **32px** (Desktop i Tablet): za najszerszym numerem (np. „02.”) ok. 12px wolnego miejsca, przy wąskich („11.”) trochę więcej, bo nazwy stoją w równej kolumnie.

### 2026-12-21 · ED Official `/work`, Grid: odstęp zdjęcie-podpis 10px - ✅
- Prośba Piotra: odległość od nazwy do obrazka kafelka z 8 na 10 px. Gap wariantów komponentu work-image-reveal (`KiyCdCMQm`, `QId4wbNB4`, `lGKF24aRz`) = 10px.

### 2026-12-21 · Nazwy prac: każde słowo wielką literą - ✅ (zasada stała)
- Piotr: „nazwy projektów, jeśli składają się z dwóch słów, to każde słowo powinno się zaczynać od wielkiej litery”.
- Zmienione w CMS Works (pole Title), więc działa na całej stronie: Taniec Deszczu, Rzeźby Kameralne, Rekonstrukcja Drzewa, Homo Empathicus, Do Siebie, Nowy Gatunek oraz ukryte: Panna z Kokiem, Głowa Olmecka, Głowy i Popiersia, Micro Voyagers.
- Krótkie spójniki i przyimki (z, i, from) zostają małą literą, np. Singers from Cered, Panna z Kokiem (potwierdził Piotr 21.12). Slugi (adresy stron) bez zmian. Pole „Original title” nieruszane.
- Nowe prace dodawać już w tej formie.

### 2026-12-21 · ED Official `/work`, widok List: nazwa i numer o stopień większe - ✅
- Prośba Piotra: „powiększ [nazwę pracy na liście] o jedną wartość”.
- Nowy preset **Caption big L (lista)** `LJseoCv22`: kopia Caption big (Instrument Sans 500), 16 / 16 / 15 px (było 15 / 15 / 14). Dostały go tytuł `hpqjD0NJd` i numer `eXFwda7xu` w liście, żeby numer i nazwa dalej miały ten sam styl. Grid zostaje na Caption big (15 px).

### 2026-12-21 · ED Official `/work`, widok List: lokalizacja znów osobną kolumną - ✅
- Prośba Piotra: „na liście zrób z lokalizacji osobną kolumnę na prawo od nazwy pracy”.
- Desktop / Tablet: numer | tytuł | lokalizacja (skrót państwa) | rok | strzałka. Technicznie: meta pod tytułem (`xs1PkgvUY`) ukryta, kolumna side (`cq4sXRKa4`, Location `Vrx8uPONV`) widoczna.
- Phone bez zmian: lokalizacja pod tytułem, rok po prawej.

### 2026-12-21 · ED Official `/work`: aktywna pozycja przełącznika Grid / List grubsza + numer widoczny w komponencie - ✅
- Prośba Piotra: „zaznaczona pozycja niech ma font o jeden stopień grubszy”. Nowy preset **Button Medium (aktywny)** `dLjCxsBfF` (kopia „Button”, Instrument Sans 15px, waga 500 zamiast 400). Każda etykieta przełącznika ma dwie wersje: „label (active, medium)” (`v97J11Kcw` Grid, `SPhftXLJD` List) i „label (inactive)” (`KkzAOajDP`, `xwoIjN8ck`); widoczność zależy od zmiennej View.
- Piotr: „na komponencie kafelka nie ma numerku”. Kontrolka Number w work-image-reveal ma teraz domyślnie „01.” (podgląd na canvasie komponentu); instancje na `/work` i tak biorą numer z CMS.
- Odstęp numer-tytuł: Grid 8px (gap captionu; Piotr zmienił z 12 na 8); List: kolumna numeru 64px + gap wiersza 4px.

### 2026-12-21 · ED Official `/work`: numery z kropką, w foncie i kolorze tytułu - ✅
- Prośba Piotra: „dodaj kropkę po każdym numerku i daj numeracji ten sam font co nazwie projektu”.
- Format „01.”, „02.”… (transform suffix „.”) w List (`eXFwda7xu`) i Grid (kontrolka Number 4 instancji). Numer: preset `LGS6bhelZ` i Text Black - jak tytuł (wcześniej Text Grey).

### 2026-12-21 · ED Official `/work`: ten sam numer pracy w Grid i List + tytuł listy fontem z Grid - ✅
- Prośby Piotra: „na widoku grid na lewo od nazwy projektu dodaj ten sam numerek co na liście” i „font nazwy projektu w widoku list taki sam jak w widoku grid”.
- Grid ma 4 osobne listy CMS (kolumny), więc automatyczny numer pozycji byłby w każdej kolumnie inny. Dlatego nowe pole CMS **Works no.** (liczba) wypełnione 1-22 wg obecnej kolejności prac w CMS; z niego biorą numer obie wersje (format 01, 02…).
- **Uwaga:** po zmianie kolejności prac w CMS albo dodaniu nowej pracy trzeba poprawić Works no. (numery nie przeliczą się same) - poprosić Claude.
- Grid: komponent work-image-reveal dostał kontrolkę Number i szary numer (Text Grey) na lewo od tytułu; puste pole = brak numeru.
- Lista: tytuł pracy presetem `LGS6bhelZ` (ten sam co tytuł w Grid), kolor Text Black; wcześniej duży szeryfowy preset.

### 2026-12-21 · ED Official `/work`, widok List: numer | tytuł z lokalizacją | rok | strzałka - ✅ (Preview do sprawdzenia przez Piotra)
- Prośba Piotra: „kolumnę z lokalizacją daj w tej samej kolumnie co tytuł pracy, pod tytułem. Zamiast kolumny z lokalizacją daj kolumnę z rokiem. Zamiast pierwszej kolumny z rokiem daj kolumnę z numeracją od 01 do tyle, ile jest prac”.
- Desktop / Tablet: 01, 02… (numer pozycji na liście, liczony automatycznie - po zmianie kolejności w CMS numery same się przesuną) | tytuł, pod nim lokalizacja ze skrótem państwa | rok | strzałka.
- Phone: tytuł, pod nim lokalizacja (teraz też ze skrótem państwa), rok po prawej; bez numeru i strzałki.

### 2026-12-21 · ED Official `/work`, widok List: rok na początku, strzałka na końcu - ✅ (Preview do sprawdzenia przez Piotra)
- Prośba Piotra (zrzut cienkich długich strzałek →): „kolumnę z latami daj jako pierwszą od lewej, a ostatnią od prawej daj kolumnę ze strzałkami”.
- Desktop / Tablet: rok | tytuł | lokalizacja | strzałka. Strzałka to cienka długa „→” (SVG 44 × 12, potem na prośbę Piotra „ogonek trochę krótszy” 32 × 12, kreska 1 px w kolorze Text Black #1B1B1B), dekoracyjna (ariaHidden), cały wiersz dalej jest linkiem.
- Phone bez zmian (tytuł, pod nim lokalizacja, rok po prawej; strzałka ukryta, bo brak miejsca).
- Kolor strzałki wpisany w SVG (#1B1B1B), bo SVG nie bierze tokenu - przy zmianie Text Black trzeba zmienić też tu.

### 2026-12-21 · ED Official `/work`, widok List: skróty państw w kolumnie lokalizacji - ✅
- Prośba Piotra: „tutaj skrótowo pisz nazwy państw” (kolumna lokalizacji, Desktop / Tablet).
- Kody ISO: Poland → PL, France → FR, Slovakia → SK, Germany → DE, Hungary → HU, Armenia → AM (np. „Warsaw, PL”). „Private Collection” bez zmian.
- Zrobione bez zmiany CMS: tekst `Vrx8uPONV` zamienia całe znane wartości pola Location (transform convertFromString, 12 wartości). **Uwaga:** nowa praca z nową lokalizacją pokaże pełną nazwę kraju, dopóki nie dopisze się jej do listy zamian. Lokalizacja na Phone (pod tytułem) i na stronie pracy - pełna nazwa, bez zmian.

### 2026-12-21 · ED Official `/work`, widok List: kolumna lokalizacji zamiast kategorii - ✅ (Preview do sprawdzenia przez Piotra)
- Prośba Piotra (zrzut kolumny kategorii): „zamiast tej kolumny daj kolumnę lokalizacji”.
- Desktop / Tablet: w środkowej kolumnie lokalizacja (`Vrx8uPONV`) zamiast kategorii; pod tytułem już nic (lokalizacja nie powtarza się), więc wiersze są niższe. Układ: tytuł | lokalizacja | rok.
- Phone: bez zmian w wyglądzie - lokalizacja pod tytułem, rok po prawej (środkowej kolumny na telefonie nie ma).
- Kategoria tylko ukryta (można przywrócić). Cofnięcie: historia wersji Framera.

### 2026-12-21 · ED Official `/work`, widok List: bez zdjęć, w ich miejscu rok - ✅ (Preview do sprawdzenia przez Piotra)
- Prośba Piotra: „na liście w widoku list ukryj zdjęcia i w ich miejsce daj rok”.
- Zdjęcia (`rARqY8Wli`) ukryte na Desktop / Tablet / Phone. Po prawej nowy tekst z rokiem `Joc0JAvEg` (stała szerokość 64 px, wyrównany do prawej), więc kategorie w środku stoją w jednej kolumnie także wtedy, gdy praca nie ma roku.
- Pod tytułem zostało samo miejsce (rok i kropka w meta ukryte, żeby rok nie był dwa razy).
- Phone: rok w prawym górnym rogu wiersza (tam, gdzie było zdjęcie), wiersz niższy (bez minHeight 124).
- **TODO:** praca **Kłos** nie ma roku w CMS - do uzupełnienia od Ewy.
- Wiersz CMS i linki bez zmian. Cofnięcie: historia wersji Framera.

### 2026-12-21 · ED Official: pasek nawigacji nie chowa się przy scrollu w dół - ✅ (Preview do sprawdzenia)
- Prośba Piotra: „Nie chowaj paska nawigacyjnego podczas scroll w dół.”
- Override `withNaviReveal` (`Overrides/FooterReveal.tsx`, na `top-bar` `k71iw8WZV` w szablonie Navi-Footer, wszystkie breakpointy): usunięta linia chowająca pasek przy scrollu w dół. Pasek jest zawsze widoczny na każdej stronie z szablonem. Reszta bez zmian: kolor biały/czarny od sekcji, na stopce wariant Navi black.
- Powrót: przywrócić w override linię `else if (y > lastY + 1) setShown(false)` (komentarz w kodzie) albo historia wersji Framera.

### 2026-12-21 · ED Official `/work`, widok List: jasne tło hover tylko na szerokość kreski - ✅ (Preview do sprawdzenia przez Piotra)
- Prośby Piotra: „kolor rozwija się tylko na szerokość taką jak kreska” i „ładny jasny kolor, żeby nie zmieniać koloru fontu”.
- Kurtyna hover `VQeNYxDrF` (D/T/P): left/right −3000 → **0 px** - tło kończy się tam, gdzie kreska między wierszami (paddingi sekcji 40 / 24 px), a nie na krawędziach ekranu.
- Kolor kurtyny (wipe `FuZYSfLNQ` w komponencie `work-row curtain`): Night → nowy token **Row Hover** `s0h658AY7` **#F0EFEB** (ciepła, bardzo jasna szarość).
- Teksty wiersza: wyłączony blend Difference (był potrzebny tylko do jaśnienia napisów na czarnym tle). Tytuł `hpqjD0NJd`: ręczny rgb(228,228,228) → token **Text Black**; miejsce, rok, kategoria: token Text Grey (bez zmian; bez blendu wyglądają o odcień ciemniej niż wcześniej, zgodnie z tokenem).
- Ruch bez zmian (wjazd od dołu, 0,45 s). Preview nie sprawdzony przez Claude - przeglądarka Claude nie jest zalogowana do Framera. Cofnięcie: historia wersji Framera.

### 2026-12-21 · Słowo „Work” zamiast „Projects” na całej stronie - ✅ (teksty widoczne: po kolei, za zgodą Piotra)
- Ustalenie Piotra (rozmowa głosowa): wszędzie używamy słowa **„work”** w różnych odmianach (Work, works, Selected Works), **nigdzie „projects”**. Dotyczy ED Official.
- **Mały nagłówek w intro `/projects`** (`pgBCekDg0`, Heading 2, D/T/P): „Projects” → **„Selected Works”** (zgoda Piotra 21.12).
  **Wersja polska:** w tym miejscu musi się pojawić **„Wybrane prace”** (słowo „praca”) - ustalenie Piotra 21.12.
- Nazwy warstw zmienione od razu (porządek): Home `dQYZirZP5` „Work”, `NIDGqjSho` „Work text”, `TKyIamanV` „Button Work”; strona `/projects` „Work”, sekcja `Ka5q2LxFK` „work list”; strona CMS `/projects/:slug` „Work detail”; navi-top `R8FL3377K` „nav-link Work”, `vhC2TL65T` „Work”; presety „Work Title” `OKDL7wDij`, „Work Label” `UUGsMB4w5`; folder komponentów „Work” `NXOT5LX6e`.
- Tego samego dnia (zgoda Piotra „Tak”): menu navi-top „Projects” → **„Work”**; pasek na Home „Explore projects” → **„Explore Works”**; ukryty napis `AU0dkQtXN` obok strony → „Selected Works”. „project” w opisach dwóch prac w CMS (Magic Forest, OPWA - nazwy cudzych projektów) zostaje.
- **Adresy:** `/projects` → **`/work`**, strona pracy `/projects/:slug` → **`/work/:slug`** (Framer sam poprawił wszystkie linki: Hero, menu, Go Back, kafelki i wiersze). Kotwice: `projects-intro` → **`work-intro`**, `projects-bar-hide` → **`work-bar-hide`** (Home; efekty scrolla wskazują węzeł, nie nazwę - bez wpływu). Back to top na `/work` = `/work#work-intro`.
- Sprawdzone na screenach canvasu; Preview nie sprawdzony (przeglądarka w aplikacji Claude niedostępna w tym wątku). Strona nieopublikowana, więc przekierowanie ze starego adresu niepotrzebne.

### 2026-12-20 · ED Official: powrót do poprzedniego logo w pasku nawigacji - ✅
- Prośba Piotra: przywrócić poprzednie logo „Ewa Dąbrowska” zamiast odręcznego napisu.
- `/projects` i `/about`: Navi variant z powrotem = **Navi black** `X9aezXAzQ` (logo uproszczone SVG). Wariant „Navi black - logo odręczne” `WyPiokuKx` został w komponencie jako zapas, nic go nie używa - można go usunąć.
- Sprawdzone na screenach z canvasu (Desktop `/projects`, Phone `/about`); Preview nie sprawdzony - przeglądarka na komputerze Piotra nie była podłączona.

### 2026-12-20 · Strona projektu (ED Official): intro jak na About - ✅
- Prośba Piotra (rozmowa głosowa): materiał (np. „REED”) nad tytułem, tym samym stylem co „ABOUT” na About (Heading 2), a mały i duży napis ustawione w tym samym miejscu co w intro About (88vh, te same marginesy, wyśrodkowane). „Go Back” zostaje u góry po lewej.
- Tego samego dnia (prośba Piotra): nad tytułem **lokalizacja** z CMS zamiast materiału.
- Przy różnej długości tytułu mały napis przesuwa się o kilkadziesiąt px (wyśrodkowanie). Tytuł ma czcionkę nagłówka About (Body 3, 48 px) - zgoda Piotra 2026-12-20.
- Skróty krajów w CMS (Warsaw, PL) i lokalizacja w faktach zostają - „na razie nie zmieniaj i nie usuwaj” (Piotr, 2026-12-20).
- Górny pasek nawigacji na stronie projektu jak na About (zmienne szablonu). Grafiki prac: ta sama grubość linii i kolor (token „Grafiki liniowe”) co na About i Projects - używać wektorów, nie komponentów „Grafika · …” skalowanych w górę.
- Pierwsza sekcja na Projects, About i stronie projektu nazywa się jednakowo **„Intro section”** (bez myślnika, section małą literą) (prośba Piotra; wcześniej „Intro-section” i „hero”). Wysokość wszędzie ta sama: 88vh / Phone 85vh.
- Audyt struktury strony projektu wg Klika (2026-12-20): main bez paddingu → 3 sekcje (Intro / Details / Gallery section) z paddingami → w każdej wrapper; jeden H1 (tytuł). Poprawki: nazwy sekcji, Intro section jako `<section>`. Kreska podłogi i rysunek są absolute poza wrapperem, jak na About.
- Grafika pracy w Intro section wyśrodkowana w lewej kolumnie, nieprzypięta do krawędzi - jak Słoneczny Stwór na Projects (prośba Piotra 2026-12-21). Na telefonie na środku ekranu.
- Details section: podział kolumn 2/3 (opis) + 1/3 (zdjęcie), gap 24 - jak druga sekcja na About (prośba Piotra). Na telefonie bez zmian (kolumny jedna pod drugą).
- W Intro section strony projektu kreska podłogi jak na About (prośba Piotra). Mały napis stoi ok. 28 px niżej niż na About/Projects, bo tytuł ma jedną linię (kompozycja wyśrodkowana).
- Pierwszy tekst w sekcji opisu (Short text) wielkości leadu z About (Body 1, 36 px) - prośba Piotra.
- Grafika (rysunek) pracy w intro, w tym samym miejscu co Ewa na About; na start Słoneczny Stwór. Na telefonie rysunek lekko przesunięty, by nie był ucięty.

### 2026-12-19 · Strona projektu (ED Official) zbudowana; kafelki i wiersze /projects linkują do niej - ✅
- Nowe presety: **Project Title** `OKDL7wDij`, **Project Label** `UUGsMB4w5`, link preset **Back Link** `d0WMtOXWj`. Szczegóły i ID: `framer-map.md`.
- CMS: w Official są wszystkie zdjęcia z robocze (okładki, portret, galerie - sprawdzone 2026-12-19). Short text Słonecznego Stwora to tekst Płanetnika (błąd treści, do poprawy).

### 2026-12-19 · Struktura z kursu Klika obowiązuje na wszystkich stronach i jest sprawdzana przy każdej zmianie - ✅
- Prośba Piotra (rozmowa głosowa): zapisać zasadę w instrukcjach projektu i pilnować jej na wszystkich stronach.
- Pierwszy audyt ED Official (bez zmian): `zasady-klika-struktura.md` → „Audyt ED Official”. Poprawki czekają na zgodę.

### 2026-12-19 · Strony w ED Official budujemy wg struktury z kursu Klika (koncept wrappera) - ✅
- Prośba Piotra: strona projektu (CMS) i kolejne strony mają mieć strukturę warstw z kursu.
- main bez paddingu (tylko ramka, gap 0) → section (pełna szerokość, paddingi 40/24/16, tła) → wrapper (max width, treść).
- Szczegóły i schemat: `zasady-klika-struktura.md`, `img/klika-schemat-wrapper.jpg`.


### 2026-12-19 · ED Official, strona projektu (CMS): zdjęcie po prawej, opis po lewej - ✅
- Ustalenie Piotra (rozmowa głosowa) przy planowaniu strony pojedynczego projektu w ED Official (wzór: `/prace/:slug` w ED robocze, gdzie zdjęcie jest po lewej).
- W sekcji „zdjęcie + informacje” pionowe (przyklejone przy przewijaniu) zdjęcie ma być w **prawej** kolumnie, a opis i fakty (rok, miejsce, materiał) w **lewej**.
- Wzór z robocze: tytuł i materiał w nagłówku wyśrodkowane (preset „Project Title”, Instrument Serif 56 / 46 / 32 px; materiał „tytuły stron małe”, Instrument Sans 18 px). Budowa jeszcze nie ruszyła (czeka na zgodę Piotra).
- Pod sekcją z dwiema kolumnami ma być **galeria** - jej rodzaj jeszcze nieustalony (otwarte pytanie w backlog.md).
- W galerii ma zostać **duży napis (cytat) między zdjęciami**, jak w ED robocze (pole CMS Short text pod pierwszym szerokim zdjęciem) - jako przerwa w rytmie zdjęć.

### 2026-12-19 · Machanie ręką Ewy (About): nazwy części ręki i 4 warianty - 🟡 propozycja
- Nazwy do rozmowy o ruchu (propozycja dla Piotra): **1 dłoń**, **2 przedramię** (dłoń-łokieć), **3 ramię** (łokieć-bark);
  stawy: nadgarstek, łokieć, bark; **4 kreska pachy kurtki** (kreska od łokcia do dołu kurtki, „zwisająca pacha”).
- Ręka machająca: lewa patrząc na Ewę (jej prawa). Szkic na boku, strona i komponent `s6HLGVkdg` bez zmian (polecenie Piotra).
- Warianty: A przechył z ręką nisko (przedramię idzie do patrzącego, dłoń macha przy pasie), B sama dłoń,
  C „cześć” przy ramieniu, D ręka wysoko. Kreska pachy reaguje: wydłuża się, spłaszcza, zwisa, lekko się spóźnia.
- Kod i podgląd: `tools/ewa-machanie/`. Czeka na wybór wariantu przez Piotra.
- Propozycja kontrolek do komponentu kodowego (do budowy później): wariant ruchu, wysokość uniesienia ramienia,
  zgięcie łokcia, liczba machnięć, tempo machania, zakres ruchu dłoni, przerwa między machaniami (s),
  reakcja kreski pachy (zwis, opóźnienie), start: sam co X s / po najechaniu / po wejściu sekcji w ekran.

### 2026-12-19 · Animacja grafik intro (About, Projects): wolno użyć kodu - ✅ wyjątek
- Decyzja Piotra (rozmowa głosowa): „Tutaj jak najbardziej. Będziemy mogli korzystać z elementów kodowych, które będziesz mógł zrobić.”
- Wyjątek od zasady „bez kodowych overridów / komponentów” (2026-12-05) tylko dla animacji grafik w sekcjach intro na `/about` i `/projects`
  w ED Official - na wzór komponentu `ArtworkMorph404` ze strony 404 w ED robocze. Reszta strony nadal natywnie.

### 2026-12-19 · Bez strony Exhibitions; menu z 3 pozycjami - ✅
- Decyzja Piotra (rozmowa głosowa): podstrony Exhibitions nie robimy.
- Menu hamburgera w ED Official: 3 pozycje - Projects (lub Work, nazwa do pytania Ewy), About, Contact (przewija do stopki).
- Z podstron do zrobienia zostaje tylko strona pojedynczego projektu (priorytet nr 1).

### 2026-12-19 · Bez strony Press z formularzem dla prasy - ✅
- Decyzja Piotra (rozmowa głosowa): osobnego formularza kontaktowego dla prasy (strona Press) nie robimy.
- Otwarte na później: gdzie umieścić publikacje / artykuły o Ewie (backlog.md).

### 2026-12-19 · Bez strony Film / Performance - filmy na stronach projektów - ✅
- Decyzja Piotra (rozmowa głosowa): strony Film nie robimy. Filmy z YouTube lub od Ewy osadzamy na wybranych stronach projektów.
- Animacje poklatkowe: na stronie projektu, którego dotyczą; 1-2 zamiast zdjęć w kafelkach listy projektów (widok Grid). Szczegóły w backlog.md.

### 2026-12-19 · Bez osobnej strony Contact - link przewija do stopki - ✅
- Decyzja Piotra (rozmowa głosowa, zgoda: „Dobrze, to tak zróbmy”). Osobnej podstrony Contact nie robimy.
- Link Contact w menu hamburgera (ED Official) przewija do stopki **na tej samej stronie, na której jest użytkownik** (nie przenosi na stronę główną). Kontakt (e-mail z kopiowaniem) jest w stopce każdej strony.
- Odchodzi formularz kontaktowy z ustaleń v3 - do sprawdzenia, czy strona Privacy Policy jest nadal potrzebna (była wymagana właśnie przez formularz).

### 2026-12-19 · Figma About: sekcja Biography (oś czasu) - 🟡 propozycja
- Prośba Piotra (rozmowa głosowa): na About brakuje bio - edukacja, dyplom i obrona (promotor), potem najważniejsze dokonania; forma osi czasu: rok po lewej, jedna linijka po prawej. Na razie tylko w Figmie, **Framera nie ruszać**, dopóki nie ustali wyglądu.
- Dodane w aktualnych makietach About (strona `822:2`) pod wierszem Materials, przed stopką: Desktop `951:2`, Tablet `951:46`, Phone `951:90`. Styl jak wiersze Media / Themes / Materials (czarna kreska, ikona, tytuł „Biography” w Instrument Serif), lista: rok Instrument Serif, opis Instrument Sans 16/24, jasne kreski między pozycjami; na Desktop/Tablet opis od 1/3 szerokości, na Phone 64 px od lewej.
- Treść prawdziwa, z `content/bio.md` i `content/awards-press.md` (dyplom 2018 u prof. A.J. Pastwy, nagrody 2018, wybrane wystawy i stypendia 2020-2025), po angielsku. Wybór pozycji i pisownia do sprawdzenia z artystką. Zrzuty: pliki projektu `ewa-dabrowska/about-bio/`.

### 2026-12-19 · Figma: aktualne makiety About z ED Official, stare warianty w archiwum - ✅
- Prośba Piotra: makiety About w Figmie są nieaktualne, bo strona About powstała już we Framerze. Stare warianty zamknąć w jednej ramce „nieaktualny”, nic nie usuwać; nad nią zrobić aktualne makiety wg Framera na breakpointy 1200 / 810 / 390.
- Figma „E.D. Web”, strona About `822:2`: ramka **Nieaktualne** `946:2` - w niej warianty A `823:4`, B `824:4`, C `825:4`, D `906:138` z opisami i materiałami (nic nie usunięte). Wybór wariantu i wersje Tablet/Phone wariantów - odpadają.
- Nad nią aktualne makiety (odwzorowanie opublikowanej strony `/about` z ED Official, stan 19.12.2026): **Desktop 1200** `950:194`, **Tablet 810** `950:494`, **Phone 390** `950:814`, nagłówek `950:1140`.
- Edytowalne warstwy: teksty w Instrument Serif / Instrument Sans (rozmiary jak we Framerze), ikony Media / Themes / Materials i grafika „Ewa i drzewa” (wariant 10 komponentu) jako wektory z Framera, linia ziemi, zdjęcie Ewy, odręczne logo w nawigacji. Stopki to kopie `608:2` (Desktop), `818:4` (Tablet), `826:79` (Phone).
- Lead na Desktop i Tablet pokazany w stanie wyjściowym (szary); na stronie słowa ciemnieją przy scrollu. Wysokość intro (vh) dobrana do zrzutów z canvasu Framera.

### 2026-12-19 · Strzałka ↗ przy „See the work” - bez zmian - ✅
- Decyzja Piotra (rozmowa głosowa): „nie trzeba - wystarczy kliknąć na kafelek, na jego nazwę, żeby przejść na stronę projektu”.
  Punkt z backlogu (zmiana ikony / dodawanie strzałki) zamknięty.

### 2026-12-19 · Termin: strona gotowa do 31.12.2026 - ✅
- Prośba Piotra: do 31 grudnia 2026 strona skończona albo przynajmniej w formie, która pozwala ją opublikować i wysłać na zaliczenie kursu KLIKA.
- Po 31.12 możliwe dalsze zmiany. Przy planowaniu prac najpierw to, co blokuje publikację i zaliczenie (backlog P0 i [KLIKA]).

### 2026-12-19 · ED Official: próba odręcznego logo w pasku nawigacji (wariant „Navi black - logo odręczne”) - ❌ cofnięte 2026-12-20
- Prośba Piotra: zobaczyć na stronie odręczny napis „ewa dąbrowska” (plik `content/logo/ewa-dabrowska-napis-odreczny.svg`, viewBox 1882 × 265) zamiast obecnego logo, z łatwym powrotem.
- Komponent navi-top `kXt1_NbzS`: nowy wariant **Navi black - logo odręczne** `WyPiokuKx` (kopia Navi black). Różni się tylko logo: maska ramki `logo` = asset `7PR9t3Bj8n6P2A0iHK5Ixwgj9Y.svg`, ramka 168 × 23,66 px (proporcja 7,1, wyśrodkowana w pionie), `Nav-logo` 168 px. Kolor jak w Navi black (token Text Black). Warianty Navi white i Navi black bez zmian.
- Rozmiar: 168 px szerokości (obecne logo 151) - napis ma podobną wysokość liter; 180 px na telefonie prawie dotykało linku „Projects”.
- Włączone na `/projects` i `/about`: ustawienie strony (szablon Navi-Footer) **Navi variant** = „Navi black - logo odręczne” (było Navi black). Home bez zmian (po przewinięciu dalej przełącza się na zwykłe Navi black).
- **Cofnięcie:** na `/projects` i `/about` w ustawieniach szablonu przestawić Navi variant z powrotem na **Navi black**. Wariant można potem usunąć z komponentu (nic innego go nie używa).

### 2026-12-18 · ED Official Home: przycisk „Explore Works” ze strzałką - ✅
Wybór Piotra po 2 rundach propozycji (`explore-works/runda-2/`, wariant C + kolor z D, strzałka 4 px niżej). Zgodnie z zasadą „minimum zmian w strukturze Home”: bez przebudowy, doszła tylko ramka **hero-explore-arrow** `FkWyMEgp5` (absolute, 34 × 9, `pointerEvents: none`, ten sam efekt pojawiania co tekst) z SVG `yoY9cEqCH` w środku, w istniejącej ramce subtext `WBZmTzWqw`. Ramka jest potrzebna, bo SVG nie przyjmuje przesunięcia ani efektu pojawiania.
- Odstęp od „& Sculpture”: subtext padding top 8 → **24** (Desktop, Tablet); padding bottom 4 → **8** (wszystkie breakpointy), żeby ogonek strzałki nie był przycinany (ramka ma overflow clip - maska animacji tekstu). Phone: padding top bez zmian (20).
- Tekst `eBvZBRowr`: kolor Text Grey → token **Line** (196), link **/projects**, nowy preset linku **Hero CTA Link** `yoqWV7iY_` (Line, hover Paper/biały, bez podkreślenia). Strzałka ma ten sam kolor wpisany w SVG (rgb 196).
- Strzałka = odręczna strzałka z „View selected works” w 34 px, ogonek 14 px pod końcem „Works”. Pozycja: Desktop i Tablet `centerAnchorX 50%` + translateX (Desktop −36, Tablet +34 - tekst stoi w stałej odległości od środka ramki), top 37; Phone left 102, top 33. **Jeśli zmieni się padding-left subtextu lub szerokość tekstu, trzeba przeliczyć translateX.**
- Przy okazji: Piotr zmienił Desktop na min-width 1200 (Tablet 810-1199).
- Niesprawdzone w Preview - przeglądarka Claude nie była zalogowana do Framera. Cofnięcie: historia wersji Framera.

### 2026-12-18 · ED Official `/projects`: przełącznik Grid / List (view-switch-bar) w sekcji Intro - ✅
- Prośba Piotra: view-switch-bar `p9JAqmb4w` ma być w sekcji Intro, a nie w sekcji Projects; wygląd strony bez zmian.
- Zrobione: w Intro-section `S26bLNKJM` nowa ramka **Intro hero (80vh)** `xgvf_nXYu` (stack pionowy, środek, gap 16, wys. 80vh; Phone padding dolny 140) - do niej przeniesione grafiki `DBzEnhWhR`, napisy `KeeLMyGQQ` i ukryta ramka `OtSxet19v`. Pod nią view-switch-bar. Sekcja ma teraz wys. auto (80vh + pasek), gap 0, Phone padding dolny 0 (przeniesiony do hero).
- Dlaczego tak, a nie przez zmianę vh sekcji i przesuwanie grafik: część 80vh zostaje dokładnie taka sama, a pasek ma stałą wysokość - zmiana vh dawałaby inny wynik przy każdej wysokości okna.
- Grafiki (absolute) przypięte do hero: left/right Desktop i Tablet 0 (było 40 / 24 = padding sekcji), Phone 24 (było 40). `OtSxet19v` right 0 na Tablet/Phone.
- **Poprawka tego samego dnia (prośba Piotra):** wysokość w vh ma być na Intro-section, nie na hero. Teraz Intro-section **85vh** (D/T/P; było 80vh bez paska), Intro hero wys. **1fr** (wypełnia sekcję nad paskiem, ok. 40 px). 85vh zamiast 80vh, żeby zmieścić pasek - przy typowych wysokościach okna grafiki i napisy stoją prawie tam, gdzie wcześniej (różnica kilka px). Zmiana wysokości sekcji = zmiana tylko na Intro-section.
- Screeny Desktop / Tablet / Phone: wygląd jak przed zmianą. Kotwica `projects-intro` i cele scrolla bez zmian. Projekt bez branchy - zmiana od razu w głównej wersji (cofnięcie w historii wersji Framera). Do sprawdzenia w Preview: kreska pod przełącznikiem i efekty scrolla.

### 2026-12-18 · ED Official /about: krótka linia ziemi na Desktop i Tablet - ✅
- Prośba Piotra (podgląd `about-ziemia-krotka-v2.png`, zatwierdzony): linia ziemi zaczyna się **180 px przed lewą krawędzią pnia** i kończy **120 px za butem Ewy po prawej stronie ekranu** (anatomicznie jej lewy but).
- Nowa ramka **Ziemia krótka** `wZDKkDWCW` w `Brzoza i Ewa` `i3pP5QGYM` (pierwsze dziecko): absolute, left **-160 px**, right **-65 px**, bottom -1,3 px, wys. 15,6, overflow clip; w środku kopia kształtu ziemi z trawą `YdYlA8qD4` (do lewej). Linia jest przypięta do grupy brzoza+Ewa, więc idzie razem z nią. Zmiana odstępu pnia albo szerokości Ewy = przeliczyć left/right.
- Stara linia na szerokość kolumny `kc3MFFlN1` ukryta na Desktop i Tablet, **widoczna tylko na Phone** (tam oba odstępy wychodzą poza ekran, więc linia dalej idzie od krawędzi do krawędzi treści). Krótka ukryta na Phone.

### 2026-12-18 · ED Official: pierwsza sekcja na /about i /projects - wysokość 80vh - ✅
- Prośba Piotra (próba): Intro-section na `/about` `fNRC4CKvW` i na `/projects` `S26bLNKJM` 85vh → **80vh** na Desktop i Tablet (Phone na `/projects` miał już 80vh; na `/about` Phone też 80vh). Screeny wszystkich breakpointów OK, nic się nie rozjechało. Wcześniejsze wpisy z „85vh” są nieaktualne.

### 2026-12-18 · ED Official /about: brzoza wyrasta z ziemi (wariant 2) - ✅
- Prośba Piotra: styk pnia z ziemią ma nie wyglądać jak wbity słup. Wybrany wariant 2 z obrazka `brzoza-nasada-warianty.png`: obie linie pnia przy ziemi delikatnie się rozchylają (lewa do ok. 5 px, prawa ok. 5 px na zewnątrz) + kępka trawy po każdej stronie (dwie kreski jak na linii ziemi, 1,41 px, token Grafiki liniowe).
- Brzoza `xKaK4bjH9`: szerokość 32 → **49 px**, wszystkie ścieżki przesunięte o 17 px w prawo (Framer przycina wektory poza ramką, a lewa nasada i kępka wychodziły w lewo). Kępki: `k4zWLi12w`, `PUfc_E7jd` (lewa), `VAvdjiNTZ`, `Xoo4goVju` (prawa).
- Żeby nic się nie przesunęło: gap `Tekst i grafika (stack)` `Rx4SJMEK8` 41,4 → **24,4** (Desktop i Tablet), a na Phone `Brzoza i Ewa` padding prawy **17** (grupa zostaje wyśrodkowana jak wcześniej). Symetria tekst-pień-ręka bez zmian.

### 2026-12-18 · ED Official: linki About i Projects w pasku nawigacji - ✅
- Prośba Piotra: na lewo od hamburgera dwa linki, About → `/about`, Projects → `/projects`.
- Komponent navi-top `kXt1_NbzS`, w `hamburger-wrapper` `Ir4TLi2E5` przed hamburgerem: **nav-links** `X8S4AIqjW` (stack poziomy, bez paddingu) z ramkami-linkami `PahSkIvHN` (About) i `R8FL3377K` (Projects). Link jest na ramce, nie na tekście, żeby link style nie nadpisywał koloru wariantów.
- Teksty `NYAiQO8T1` / `vhC2TL65T`: preset **Footer CAPI** `ru57XDykO` (Instrument Sans 14, 0,06 em, jak linki w stopce). Kolor: Navi white = zmienna Bar color (jak hamburger), Navi black = token `qx5IP1e3g` (jak hamburger).
- Bez hovera i bez stanu „aktywna strona” (na razie).
- Logo już linkuje do `/` w obu wariantach (sprawdzone, bez zmian).
- Odstępy przez zmienne komponentu: **Links gap** `VyGydYDfE` (gap między linkami, domyślnie 32) i **Links-hamburger gap** `vb3meuboG` (gap `hamburger-wrapper`, domyślnie 24). Na Phone S (instancja `top-bar` `WqXfnilYrk71iw8WZV`) obie = **18** - decyzja Piotra: na telefonie zostawić, ale ciaśniej (ok. 20 px od logo). Zmienna „Links padding” `XYVWdtE4n` nieużywana (Framer nie podpiął jej pod padding; API nie pozwala jej usunąć - można skasować ręcznie).

### 2026-12-18 · Zasada: szerokość sekcji na Desktopie (ED Official)
- Zasada Piotra: na breakpoincie Desktop każda sekcja ma **max width 1680 px** i **padding boczny 40 px**, więc treść w sekcji ma maksymalnie **1600 px**. Ustawiać tak przy każdej nowej sekcji.
- Padding boczny sekcji (Piotr 18.12): **Desktop 40 px, Tablet 24 px, Phone 16 px**.
- Stan 18.12: na `/projects` spełnione (Intro i Projects, wszystkie breakpointy). Na `/about`: max width obu sekcji zmieniony na 1680 (18.12, zgoda Piotra, zrobione); paddingi poprawione 18.12 (zgoda Piotra): Tablet obie sekcje 24, Phone Section 2 16 (Intro już miało 16). About spełnia zasadę.

### 2026-12-18 · Framer ED Official: /about - sekcja Intro jak na /projects
- Prośba Piotra: pierwsza sekcja About taka jak Intro na `/projects` (`S26bLNKJM`): mały napis „About”, duży „A Sculptor Working with the Forest Floor”.
- Strona About `py5pHOe8e` (draft, szablon Navi-Footer, na razie tylko breakpoint Desktop): `Main` `Iew9J7iGT` > `Intro-section` `fNRC4CKvW` (85vh, max 1520, padding 40, elementId `about-intro`) > wrapper `m6OCgPfPT` z `label` `QsYIyes8a` (preset XuT79LtD0, h2) i `statement` `ZGuGpUgzZ` (preset SMF_u1Uak, h1, max 417 px, balance). Bez grafik prac z Projects - miejsce na grafikę Ewy z brzozą.
- Pod nią pusta sekcja **Section 2** `sO7OTbyM1` (800 px, max 1520, padding 40) - wypełniacz na prośbę Piotra, do zastąpienia treścią.
- Ustawienia szablonu Navi-Footer na About jak na Projects: naviVariant `X9aezXAzQ` (ciemny pasek na jasnym tle; był `UM2pca82o` - jasny, niewidoczny na białym), tło strony token `qchUt9AVM` (było Night), backToTopLink `/about#about-intro`. Nowa strona z szablonem dostaje domyślnie jasny pasek - trzeba to przestawić.
- Grafika Ewy z brzozą w Intro (wg Figmy `914:769`): ramka absolute `XZ1tdgag4` 1120 × 371, środek X 50 %, Y 54,6 %, wypełnienie obrazem SVG `content/grafiki/ewa-brzoza-intro.svg` (wycinek wersji szerokiej, brzoza ~ x 710), alt-text, pod tekstem (zIndex 0). Duży napis jak w Figmie: wyrównany do prawej, 378 px, prawa krawędź tuż przed brzozą - wiersz `WZddDpn9t` 1120 px, padding prawy 442. Etykieta „About” dalej na środku.
- Grafika przebudowana (prośba Piotra: osobno ziemia, drzewo, postać; przesuwanie i zmiana grubości linii we Framerze): w ramce `XZ1tdgag4` (bez wypełnienia obrazem) 3 natywne wektory jak przy grafikach prac - `Ziemia z trawą` `hrLy2zxhl`, `Brzoza` `xKaK4bjH9`, `Ewa` `BjxA2B3Vf`; każda kreska to osobna ścieżka (kolor token Night `qx5IP1e3g`, okrągłe końce; grubości jak w Intro na `/projects` Desktop (prośba Piotra 18.12): kontury 1,53 px, detale i kreskowanie 1,41 px (jak fale na Stadzie); wszystkie linie i plamki w pełni kryjące (opacity 1) i w jednym kolorze - token **Grafiki liniowe** `nsNStuS4a` (#1B1B1B, osobny kolor dla grafik, prośba Piotra 18.12; podpięty też do wszystkich grafik liniowych: wektory Intro na `/projects`, domyślny „Kolor” 22 komponentów „Grafika · …” i ich instancje - zmiana tokena, np. krycia, zmienia wszystkie naraz), jak na Projects (decyzja Piotra 18.12; wcześniej kreskowanie z kryciem). Grubość: zaznacz ścieżki w wektorze i zmień Stroke. Plik SVG `content/grafiki/ewa-brzoza-intro.svg` zostaje jako źródło.
- Ewa przesunięta o 40 px w prawo od brzozy (left 757,1). Breakpointy About (🟡 propozycja): **Tablet** `PF3Ja7o5P` 810 - grafika przesunięta (środek X 51,5 %), brzoza i Ewa po prawej, napis do prawej z paddingiem 230 przed brzozą; **Phone** `HQkBcs2hP` 390 - napis na środku u góry (wrapper translateY -120), grafika przypięta do dołu (bottom 24, środek X -13,1 %), brzoza i Ewa w środku ekranu, ziemia ucięta po bokach.
- **Przebudowa Intro (18.12, prośba Piotra, zastępuje ramkę `XZ1tdgag4`, usuniętą):** tekst, brzoza i Ewa w jednym stacku, wyśrodkowanym na Desktop i Tablet, żeby ich relacja była stała na każdej szerokości. `Intro kompozycja` `QA6Kweq5F` (1fr, stack poziomy, środek, wyrównanie do dołu, padding-top 62 px - pozycja w pionie jak wcześniej) > `Tekst i grafika (stack)` `Rx4SJMEK8` (gap 41,4 px, padding-left 281 px na Desktop - eyebrow wypada na środku strony; 0 na Tablet/Phone) > `Tekst` `xh5ieXUgA` (378 px, padding-bottom 143 px; napis `ZGuGpUgzZ` do prawej) + `Brzoza i Ewa` `i3pP5QGYM` (gap 24,7 px). Eyebrow „About” `QsYIyes8a` absolute w kompozycji, środek X 50 % (top 142,5 / Tablet 161,7 / Phone 0).
  - Symetria (Piotr): odstęp prawa krawędź głównego napisu → pień = prawa krawędź pnia → ręka Ewy (ok. 43,7 px), stąd gap 41,4 px.
  - Ziemia: dorysowana szeroka linia z trawą co 90 px, 1801 px (więcej niż max kolumny 1600 px na Projects, sekcja 1680 - 2×40), nie rozciąga się i nie ściska, tylko jest przycinana: ramka `Ziemia (na szerokość kolumny)` `kc3MFFlN1` absolute left/right 0 (= kolumna między paddingami), overflowX clip, wektor `DE9hM31K_` wyśrodkowany. Stary wektor `hrLy2zxhl` usunięty. Uwaga: nowy ShapeContainer dostaje domyślnie wypełnienie #FFF - trzeba je zdjąć, bo zasłania dół rysunku.
  - Max width głównego napisu `ZGuGpUgzZ` (18.12, prośba Piotra): pole tak szerokie jak dolna linijka „with the Forest Floor”, żeby nie było pustej przerwy z lewej. Desktop **334 px** (linijka 332 px przy 48 px), Tablet **279 px** (277 px przy 40 px), Phone bez zmian (340 px). Prawa krawędź bez zmian (kolumna `Tekst` wyrównana do prawej).
  - Szerokość napisu stała (Desktop 334 px, Tablet 279 px), a kolumna `Tekst` na Fit (zmiana Piotra). Nie ustawiać napisu na Fit wewnątrz kolumny Fit: Framer liczy wtedy najwęższą szerokość (najdłuższe słowo) i napis łamie się po jednym słowie w linijce (tak było na Tablecie, naprawione 18.12).
  - Eyebrow „About” (18.12, prośba Piotra): już nie absolute - jest w kolumnie `Tekst` nad głównym napisem (gap 12 px), we własnym stacku `Eyebrow (About)` `JLrHYFpNf` z paddingiem prawym 40 px (najpierw 24, Piotr zmienił na 40), wyrównany do prawej krawędzi napisu (Desktop, Tablet). Phone: padding 0, wyśrodkowany nad napisem.
  - **Zasada:** przy każdej zmianie rozmiaru lub kroju głównego napisu Intro na About dopasować jego max width osobno na Desktop i Tablet do nowej szerokości dolnej linijki (+2 px zapasu, żeby linia się nie łamała).
  - Stan 18.12 wieczorem: na Desktopie stack `Rx4SJMEK8` ma padding-left 0 (zmiana Piotra na canvasie), więc cały element jest wyśrodkowany w kolumnie.
  - Phone: tekst nad grafiką (stack pionowy, gap 89 px - napisy mniej więcej w połowie między navbarem a czubkiem brzozy), sekcja wyrównana do dołu z padding-bottom 30 px (ziemia jak wcześniej przy dole sekcji); układ brzozy i Ewy jak wcześniej.
- Projekt bez branchy: zmiana od razu w głównej wersji, nieopublikowana.

### 2026-12-18 · Grafiki liniowe Ewy (do About) - 🟡 propozycja
- Prośba Piotra: dwie grafiki liniowe Ewy na podstawie zdjęć z wernisażu „Słonecznego Stwora”, w stylu rysunków 404 i grafik Intro na `/projects`; na obu uśmiechnięta i patrzy na wprost.
- Pliki: `content/grafiki/ewa-linia-1-bukiet.svg` (bukiet stokrotek, ręka przy uchu, fartuch i torba) i `ewa-linia-2-rece-na-biodrach.svg` (ręce na biodrach, brzoza z lewej). Kopie SVG + PNG (960 × 1760, przezroczyste tło) w plikach projektu `ewa-dabrowska/grafiki-ewa-liniowe/`.
- Styl jak ikony prac: tusz #1F1F1F, zaokrąglone końce, kontur 1,6-1,7, kreskowanie 0,8-1,0 z kryciem 0,5-0,75, faliste „plisy” bluzki jak fale na Słonecznym Stworze, linia gruntu. Rysowane ręcznie jako ścieżki SVG (viewBox 120 × 220). Nie wstawione jeszcze do Figmy ani Framera.
- **v2 (18.12, po uwadze Piotra „bardziej wiernie oddaj wygląd i pozę”):** kontury odrysowane wprost ze zdjęć (zdjęcie jako podkład, viewBox w pikselach zdjęcia). Twarz nadal na wprost i uśmiechnięta. Bukiet jako chmura drobnych kwiatków, linie bluzki za bukietem ukryte maską; fig. 2: szerokie rękawy-nietoperze z miękkimi fałdami, szeroki rozkrok, brzoza z ciemnymi plamkami. PNG szer. 1000 px, przezroczyste tło.
- **Wybór (18.12):** Piotr wybrał grafikę 2 (z brzozą). Wersja `content/grafiki/ewa-linia-2-szeroka.svg`: brzoza trochę wyższa (sięga ponad głowę), linia ziemi bardzo szeroka - SVG 2540 × 1340, wstawiany na ~95 % szerokości ekranu, postać i drzewo na środku. PNG 2540 px w plikach projektu.

### 2026-12-18 · Figma: strona About - wariant D (tekst po lewej, zdjęcie po prawej) - 🟡 propozycja
- Prośba Piotra: nowy wariant na bazie C - to samo zdjęcie w prawej kolumnie na początku, po lewej sam tekst opisowy; nawigacja i stopka jak aktualnie we Framerze.
- Figma „E.D. Web”, strona About `822:2`, ramka **D** `906:138` (obok C). Lewa kolumna: zdanie wstępne (Instrument Serif 26 / 125 %) + 4 akapity biogramu (Instrument Serif 19 / 145 %) - zmniejszone 18.12 na prośbę Piotra (było 32 i 24 px, „tekst za duży”). Prawa: zdjęcie Ewy, podpis, tabela faktów, nagrody i stypendia. Cytat, wystawy - jak w C.
- Nawigacja `906:139`: ciemne logo (wektor z `818:6`) + hamburger, 68 px, paddingi 40 - jak `/projects` w ED Official. Stopka `906:222`: odwzorowanie szablonu Navi-Footer (Desktop 1200, 1000 px, tło Line, wideo 560 × 373 - kadr ze stopki Tablet, przycięty trochę inaczej niż we Framerze). Stan z 18.12.2026.
- Teksty robocze z portfolio, EN. Framer bez zmian.

### 2026-12-18 · ED Official `/projects`: grafiki Intro na Tablecie z tą samą grubością linii co Desktop - ✅
- Prośba Piotra. Na Tablecie zostały stare override'y grubości z 2026-12-15 (1,8 / 1,66 px), więc pocienienie z 2026-12-17 (×0,85) nie objęło Tabletu.
- 60 ścieżek w Słonecznym Stworze `FsIqu9jCc` i Stadzie `kp_KWRP8Q` (repliki `eVsIWaTfQ<id>`) ma teraz grubość jak Desktop: 1,53 / 1,79 / 1,41 px. Rozmiar grafik na Tablecie = Desktop, więc linie wyglądają identycznie. Desktop i Phone bez zmian.
- Wpis z 2026-12-15 (osobne grubości na Tablecie) jest nieaktualny. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-17 · ED robocze `/prace`: podkreślenie tytułu kafelka na hover - ✅ do sprawdzenia w Preview
- Prośba Piotra: podkreślenie wjeżdża od lewej do prawej na hover, po zjechaniu wyjeżdża od prawej do lewej. Natywnie.
- work-image-reveal `JdB4oBX5E`: Title `sRhF6RjZR` (szerokość auto) przeniesiony do nowej ramki **title + underline** `rbLYDWOzl` (stack pionowy, gap 2 px, szerokość auto), pod nim **underline** `kmf_neYhW` (0,8 px jak kreska wektora Read More Underline `KuMTn25HX`, kolor Ink z opacity 0,8 jak strzałka „View selected works” - prośba Piotra; przejście 0,4 s). Rest: szerokość 0 px; wszystkie warianty Tilt i nowy **Hover caption** `VSG0e8v3k`: **33 px** (od 2026-12-18 na prośbę Piotra, wcześniej 100 % = długość tytułu). Linia rośnie od lewej i chowa się w lewo.
- Podpis `Q2xrulhUm` ma Mouse Enter → Hover caption (podkreślenie bez przechyłu zdjęcia). Mouse Leave przeniesiony z `media` na cały wariant Rest `CrL47b_tc` - kafelek wraca do spoczynku po zjechaniu z całości (zdjęcie + podpis).
- Uwaga: `scaleX` nie jest dostępne w API, dlatego animowana jest szerokość.

### 2026-12-17 · ED robocze `/prace`: hover kafelków = przechył 3D z 9 strefami (bez kodu) - ✅ do sprawdzenia w Preview
- Prośba Piotra (nagranie z efektem „kartki” za kursorem, wybór wersji z 9 strefami, projekt ED robocze). Natywnie, bez komponentów kodowych.
- Komponent **work-image-reveal** `JdB4oBX5E`: w `media` nowa warstwa **hover-zones (9 stref)** `M0QsAfK3t` (absolute, piny 0, siatka 3×3, zIndex 2, przezroczysta). Każda strefa (`zone TL…BR`) ma Mouse Enter → Set Variant na swój wariant **Tilt TL…BR**. `media` ma Mouse Leave → Rest.
- 9 nowych wariantów (Tilt TL `XkhB3oj97`, TC `DG7U1rW9Q`, TR `dxtvBlpfF`, ML `aDzBXKiZp`, MC `i42dKhZZ6`, MR `WTaWRZdnK`, BL `T07GlApza`, BC `P3ZYiY7sY`, BR `oK9ZaA4bB`): okienko `wZbDNpTba` ma perspektywę 1200 px, w wariancie rotateX ±4° (góra/dół) i rotateY ±4° (lewo/prawo; zmniejszone z 8° przez 5° do 4° na prośbę Piotra) - strona pod kursorem odchodzi w głąb, środek tylko scale 1.02. Przejście: sprężyna na okienku i wariancie Rest - od 2026-12-17 wieczorem łagodniejsza (stiffness 120, damping 24, mass 1,2; ok. 0,7 s; było 260/26), żeby przy szybkim ruchu myszki zdjęcie płynnie dojeżdżało.
- **Stary hover (gest) `IWTWSFIQt` usunięty**, bo kolidował z przechyłem. Miał: okienko boki i dół −6 px, image scale 1.01, podpis translateX −6 px, 0,3 s. Cofnięcie całości: historia wersji Framera.
- Uwaga: na dotyku stuknięcie może zostawić przechył do kolejnego stuknięcia obok. ED Official bez zmian (tam hover usunięty, wariant Static).
- Preview nie sprawdzony przez Claude (przeglądarka Claude nie jest zalogowana do Framera) - sprawdza Piotr.

### 2026-12-17 · ED Official `/projects`: lista w widoku Grid bez efektu hover - ✅ (do sprawdzenia w Preview)
Prośba Piotra: „usuń obecny efekt na hover na liście w widoku kafelkowym”. 4 instancje **work-image-reveal** w kolumnach Grid (`cgODXPdx0`, `L4o0WtZ42`, `IlN1Oz2E0`, `fc9vCf4cs`) przełączone na Desktop na wariant **Static (bez hover)** `lGKF24aRz` (Tablet dziedziczy, Phone miał go już od 15.12). Komponent bez zmian - wariant Rest z hoverem `QId4wbNB4` zostaje do ewentualnego nowego efektu (inspiracje: `docs/hover-inspiracje.md`). Wygląd w spoczynku identyczny. Widok List (kurtyna hover) bez zmian. Cofnięcie: wariant Rest na tych 4 instancjach albo historia wersji Framera. Preview nie sprawdzony przez Claude - przeglądarka Claude nie jest zalogowana do Framera.

### 2026-12-17 · ED Official `/projects`: cieńsze linie w grafikach Intro (Słoneczny Stwór, Stado) - ✅
- Prośba Piotra: „odrobinę mniejsza grubość linii” w grafikach liniowych Intro-section `S26bLNKJM`.
- Wszystkie ścieżki w wektorach `FsIqu9jCc` (Słoneczny Stwór) i `kp_KWRP8Q` (Stado) pocienione ×0,85. Desktop (Tablet dziedziczy): 1,8 → 1,53, 2,1 → 1,79, 1,66 → 1,41 px. Phone ma własne grubości (override), też ×0,85: 1,48 → 1,26, 1,35 → 1,15, 2,3 → 1,95, 2 → 1,7 px. Kolor, kształty i rozmiary bez zmian. Ukryta ramka `OtSxet19v` (instancja Stado) nie ruszana.
- Sprawdzone w Preview (Desktop 1200, Phone 390) i na screenshotach wszystkich breakpointów. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-17 · ED Official: pasek nawigacji 68 px na wszystkich breakpointach - ✅ do sprawdzenia w Preview
- Prośba Piotra. Szablon Navi-Footer: instancja `top-bar` (`k71iw8WZV` i jej odpowiedniki na Tablet, Tablet landscape, Phone S) ma wysokość **68 px** wszędzie (Desktop i oba Tablety: było auto = 80 px z komponentu). Komponent navi-top bez zmian (80 px domyślnie).
- Pasek jest `fixed`, nad treścią, więc nie zmienia układu stron: mapa w Locations (sticky `xvrSBsd1Q`, padding górny 100 px na D/T) stoi tam, gdzie stała. Pod paskiem jest teraz o 12 px więcej wolnego miejsca.
- Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-17 · ED Official `/projects`: Pełzacze v10 na stronie - ✅ (do sprawdzenia w Preview)
Piotr: „podmień”. Plik `content/mapy/location-pelz-v10-map.webp` wgrany jako `Adl7drgpP5YIn2XrY0avgp66n0.webp`. Warstwa „4 Pełzacze” `J0UKK4bEs` w map frame `R9mXNEqJ8` - fill podmieniony we **wszystkich 10 wariantach** (Variant 1-4, Start i kopie Phone). Wymiary warstwy, alt-text i pinezka `Z3e7CfwP6` bez zmian (v10 ma ten sam kadr co v9, pinezka w tym samym punkcie rysunku - sprawdzone screenshotem Variant 4 i Variant 4 (Phone)). Poprzedni fill: `N5jfgai5MWqt8FXJn1c9Nb8XzI` (v9). Cofnięcie: historia wersji Framera.

### 2026-12-17 · Figma: Pełzacze v10 - dorysowany dół i cieńsze linie (kopia) - 🟡
Prośba Piotra: kopia ryciny Pełzaczy (Figma „E.D. Web”, strona logo, ramka porównania `855:454`, oryginał `857:17` bez zmian) z dorysowanym dołem, żeby rysunek kończył się na równi z Kłosem, i cieńszymi liniami jak w pozostałych 3 rycinach. Kopia: ramka **`867:2`** (obraz `867:5`), na prawo od oryginału. Jak: dół dorysowany z fragmentów łąki z tej samej ryciny (trawy, kreski, krzewinka, kamienie; większa skala bliżej widza), łączonych po szwach omijających kreski; rysunek kończy się ok. 1853 px (Kłos 1862 px) postrzępionym zanikiem. Potem całość pocieniona (szerokie kreski o ok. 2 px, cienkie o ok. 1 px; mediana grubości ok. 4 → 2,8 px, Kłos / Herd 2-2,8 px). Reszta rysunku nie przesunięta, więc pinezka byłaby w tym samym miejscu. Plik `content/mapy/location-pelz-v10-map.webp`, skrypty `rozszerzenia-skrypty/pelz_v10_extend.py` i `pelz_v10_thin.py`. Framer: podmienione 2026-12-17 (wpis wyżej).

### 2026-12-16 · ED Official: paski Safari zmieniające kolor - wycofane, paski zawsze białe - ✅ (decyzja Piotra)
- Piotr: „nie działa, usuń to wszystko i zrób tak, by te paski były zawsze białe”.
- Usunięte wszystkie ramki Safari (szablon i strony) i cele scrolla na `main` (Home `s4sW0h3St`, Projects `xOk9Itpre`). Zostaje stopka bez własnego tła (`footer-bg` `GkfSMSAFU`, wpis o stopce niżej) - inaczej paski byłyby szare.
- Zmienna szablonu **tło strony** `yXDZGbUSD` (tło `body`) na Home i Projects = **Paper** (było Night). Safari bierze z niej kolor pasków, gdy przy krawędzi nie ma elementu fixed/sticky z tłem. Widać ją tylko przy przeciągnięciu strony za koniec.
- Uwaga: przyklejone elementy z własnym tłem na Home (np. pasek About `ajV8mxNu0` - Night) mogą nadal chwilowo przyciemnić górny pasek, gdy są przy krawędzi.
- Wpisy wyżej o ramkach Safari są historią; instrukcja `jak-zrobic-paski-safari.md` usunięta.

### 2026-12-16 · ED Official: dolny pasek Safari cały czas szary - próg 1 → 0 - 🟡 do sprawdzenia na iPhonie
- Piotr: górny pasek zmienia się dobrze, dolny cały czas szary.
- Przyczyna: próg (threshold) w Appear „Scroll Section” to część celu, która musi być na ekranie (0 = dowolny kawałek, 1 = cały). `main` nigdy nie mieści się cały na ekranie, więc dolne ramki nigdy się nie pokazywały. Moje założenie „1 = dół ekranu” było błędne.
- Poprawka: dolne ramki (`LwuVupJEB`, `Cm5GBOQqA`, `cnTuqL8sT`, `i796UaRFY`) mają próg 0, jak górne.

### 2026-12-16 · ED Official: logo w pasku nawigacji = uproszczone SVG z Figmy - ✅
- Prośba Piotra: podmienić logo we Framerze na wersję z Figmy „E.D. Web” ramka `834:426` (uproszczone ścieżki, litery osobno, z poprawkami Piotra: mniejsze E i D, nowe „o”, ogonek ą).
- Komponent navi-top `kXt1_NbzS`: maska ramki `logo` w obu wariantach (`CyqmIFAYB`, `X9aezXAzQCyqmIFAYB`) = nowy asset **`EBdQgE6F20IGx6oXJRTSRTfgY.svg`** („Ewa Dabrowska logo navi uproszczone.svg”). Plik w repo: `content/logo/ewa-dabrowska-logo-navi-uproszczone.svg`.
- SVG ma viewBox 88 × 16 (proporcja 5,5 jak poprzednia maska), bez przycinania - końcówki kresek E i ostatniego „a” nie są ucinane (w eksporcie z Figmy ramka 87 × 14 ucinała je o ok. 0,3 jednostki). Rozmiar, kolor (zmienna wypełnienia), link i Logo scale 0,96 na telefonie bez zmian.
- Poprzednia maska: `5r9O4FjRm503l5MEon5W96m3tY.svg` (v2.2). Bez publikacji; cofnięcie w historii wersji Framera.
- Uwaga: ramka w Figmie ma włączone przycinanie (Clip content) i krawędzie kresek lekko wychodzą poza nią.

### 2026-12-16 · ED Official: paski Safari przy stopce + tylko na telefonie - 🟡 do sprawdzenia na iPhonie
- Piotr: działa wszędzie poza stopką (przy stopce białe paski). Prośba: ukryć paski na innych breakpointach.
- Przyczyny: (1) Framer nie wypisuje ID celów scrolla z szablonu (`#footer-zone` nie było w HTML), więc szare ramki się nie pokazywały; (2) białe ramki bazowe stron były zawsze widoczne i leżały nad stopką (widać było białe paski 12 px).
- Poprawka: ramki bazowe (Projects Paper `AwzSoxzIP`/`LwuVupJEB`, Home Night `yBQcvohvy`/`cnTuqL8sT`) mają Appear na całym `main` strony (Projects `#main` `xOk9Itpre`, Home `#home-main` `s4sW0h3St`; góra próg 0, dół 1, chowanie przesunięciem). Gdy `main` zjeżdża z krawędzi (odsłania się stopka), ramka się chowa i spod spodu wychodzi szara ramka szablonu (`rZkZ_n4F_`/`u2_vC49jU`, zawsze widoczna, z-index 8, bez efektu). Znacznik `ntWvrGSLT` usunięty.
- Wszystkie ramki Safari widoczne tylko na telefonie (szablon: Phone S; strony: Phone), ukryte na Desktop i tabletach.
- **Zasada:** cele scrolla dla efektów dawać na stronie, nie w szablonie (szablon używa zmiennych typu sekcja).

### 2026-12-16 · ED Official: paski Safari - chowanie przesunięciem zamiast przezroczystości - 🟡 do sprawdzenia na iPhonie
- Piotr po publikacji: wszędzie białe paski (także Home przy ciemnym Hero i przy stopce).
- Wniosek: Safari bierze kolor z **najwyższego** elementu fixed przy krawędzi. Jeśli on jest przezroczysty (opacity 0), Safari nie schodzi niżej, tylko rezygnuje (biały). Szare ramki stopki (z 11, schowane opacity 0) były na wierzchu na każdej stronie - stąd biel wszędzie. Wcześniej na Projects biały wynikał z tego samego, a nie z białej ramki.
- Poprawka: 6 ramek z Appear (Projects Locations `KqnWWlAK0`/`Cm5GBOQqA`, Home Paper `nhnsMZ7Ol`/`i796UaRFY`, szablon Line `rZkZ_n4F_`/`u2_vC49jU`) chowa się teraz **przesunięciem poza ekran** (góra y −60, dół y +60, opacity 1, 0,01 s), a nie przezroczystością.
- **Zasada:** ramek dla Safari nie chować przez opacity - zawsze przesunięciem poza ekran.

### 2026-12-16 · Figma: logo navi - ścieżki uproszczone (mniej punktów) - 🟡 do akceptacji
- Prośba Piotra: ścieżki SVG logo „Ewa Dąbrowska” (Figma „E.D. Web”, strona `logo`, ramka `834:426`) z jak najmniejszą liczbą punktów.
- Wynik: **329 → 89 punktów** (3 wektory: 134 → 35, 123 → 35, 72 → 19). Krzywe dopasowane na nowo (Bézier), końce kresek bez zmian, odchylenie maks. ok. 0,15 jednostki (ok. ¼ grubości kreski 0,65) - na oko nie do odróżnienia. Grubość, zaokrąglone końce i łączenia jak w oryginale.
- Oryginał zostaje obok jako kopia zapasowa: ramka `839:2` „… - oryginał (kopia zapasowa)”. Porównanie: `/mnt/project-files/logo/logo-navi-uproszczone-porownanie.png`.
- Pliki SVG logo w Framerze i w `/mnt/project-files/logo/` nie były zmieniane.
- Potem (prośba Piotra): **każda litera osobnym kształtem** - 12 wektorów w ramce `834:426`, nazwanych literami: E `841:2`, w `841:3`, a `841:4`, D `841:5`, ą `841:6` (z ogonkiem), b `841:7`, r `841:8`, o `841:9`, w `841:10`, s `841:11`, k `841:12`, a `841:13`. Kreski łączące litery zostały przy literze, z której wychodzą (np. wyjście „w” do „s”). Dawne 3 wektory usunięte. Podgląd: `/mnt/project-files/logo/logo-navi-litery-osobno.png`.

### 2026-12-16 · ED Official: paski Safari - szary przy stopce, Home przerobione na ramki - 🟡 do sprawdzenia na iPhonie
- Piotr po publikacji: na Projects działa, tylko na stopce paski zostają białe.
- Szablon Navi-Footer (wszystkie breakpointy): znacznik **footer-zone** `ntWvrGSLT` (absolute, dół, 1 px × 100vh = miejsce stopki, Scroll Section `#footer-zone`) + szare ramki fixed 12 px, kolor Line, z-index 11: góra `rZkZ_n4F_` (Appear na footer-zone, próg 0), dół `u2_vC49jU` (próg 1). Działa na każdej stronie z szablonem.
- Home: ramki Night (zawsze, z 9) góra `yBQcvohvy` / dół `cnTuqL8sT` i Paper (Appear na Scroll runway `KWZ3Trn6Y`, z 10) góra `nhnsMZ7Ol` / dół `i796UaRFY`.
- Usunięte: instancje komponentu na Home, znaczniki `#content-end` (Home, Projects) i komponent Safari edge `iuDLCYsIJ`.
- Na canvasie wszystkie paski widać naraz (Appear działa dopiero w podglądzie / na stronie) - to normalne.

### 2026-12-16 · ED Official: paski Safari - komponent nie działał, Projects przerobione na zwykłe ramki - 🟡 do sprawdzenia na iPhonie
- Piotr po publikacji (iPhone, /projects): paski cały czas szare. Wersja z komponentem Safari edge była opublikowana (sprawdzone w HTML strony).
- Przyczyna: Framer opakowuje każdą instancję komponentu w ramkę `…-container`. To ona jest `position: fixed`, ale nie ma tła - kolor ma dopiero jej dziecko. Safari czyta tylko tło samego elementu fixed, więc komponent pomijało i brało kolor skądinąd (najpewniej z szarej stopki sticky).
- Poprawka na Projects (natywnie): instancje `zo2mDOBIs`, `gY1uMwDcE` usunięte. Zamiast nich zwykłe ramki fixed, 100 % × 12 px, z kolorem na samej ramce: góra Paper `AwzSoxzIP` (z 9) + Locations `KqnWWlAK0` (z 10, rgb 243 241 237); dół Paper `LwuVupJEB` + Locations `Cm5GBOQqA`. Beżowe mają Appear „Scroll Section” na Locations `sB2PiVwIF` (góra próg 0, dół próg 1, replay, schowane = opacity 0, 0,15 s). Safari pomija elementy z opacity < 1, więc liczy się zawsze ta widoczna.
- Przy stopce na Projects paski zostaną białe (bez szarego) - świadome uproszczenie na próbę.
- Home ma jeszcze stare instancje komponentu (`D0Drp5MFM`, `sE17Zi2x_`) - nie działają w Safari, ale nic nie psują. Po udanej próbie na Projects przerobić Home tak samo i usunąć komponent `iuDLCYsIJ`.
- **Zasada:** element, od którego Safari ma brać kolor, musi być zwykłą ramką fixed z wypełnieniem na sobie - nie instancją komponentu.

### 2026-12-16 · ED Official: logo w pasku nawigacji na Phone 145 px szerokości - ✅
- Prośba Piotra: logo na telefonie węższe, 145 px, wysokość proporcjonalnie. Komponent navi-top `kXt1_NbzS`: nowa zmienna **Logo scale** `Sc8xjDeeB` (liczba, domyślnie 1) podpięta pod skalę ramki `Nav-logo` `xeSFL77uw` (oba warianty), punkt zaczepienia skali lewo / środek, żeby logo zostało przy lewej krawędzi. W szablonie Navi-Footer instancja `top-bar` na Phone S `WqXfnilYrk71iw8WZV`: Logo scale **0,96** (151 × 27 → ok. 145 × 26 px). Desktop / Tablet: 1, bez zmian. Pasek dalej 68 px.
- Dlaczego skala, a nie szerokość: Framer nie pozwala podpiąć zmiennej pod szerokość / wysokość ramki („Expected a CSS size”). Skala nie zmienia miejsca zajmowanego w układzie, ale logo stoi samo przy lewej krawędzi, więc nic się nie przesuwa.
- Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-16 · Figma: strona About - 3 warianty Desktop 1200 - 🟡 propozycja
- Prośba Piotra: wstępna propozycja podstrony About w Figmie, kilka wariantów; start od wyśrodkowanego tekstu jak na `/projects`, potem zdjęcie Ewy z sekcji About na Home, potem tekst o niej.
- Figma „E.D. Web”, nowa strona **About** `822:2`: A klasyczny `823:4`, B esej `824:4`, C podział + fakty `825:4`. Opis i przegląd 12 stron About innych artystów: `docs/about-inspiracje.md`.
- Teksty robocze z portfolio (bio.md, awards-press.md), EN; nagłówki-hasła na próbę. Autor zdjęcia: TODO. Framer bez zmian. Czeka na wybór Piotra.

### 2026-12-16 · ED Official: paski Safari zmieniają kolor razem z tłem sekcji (Home, Projects) - 🟡 do sprawdzenia na iPhonie
- Piotr się zgodził („to zróbmy tak”). Natywnie, bez kodu. Zastępuje rozwiązanie z szablonu z wpisu niżej (instancja `uBd4H7b__` i znaczniki `LDiiiwTcx`, `VKalGbj_d` usunięte).
- Komponent **Safari edge** `iuDLCYsIJ` (6 px wysokości): warianty Brak `j48yH7474` (przezroczysty), Line `D6LYxcaiZ`, **Night** `dH04BCMxx`, **Paper** `OGIXGtXy6`, **Locations** `JlXwwisLc` (rgb 243 241 237 = beż sekcji Locations rgba(224,219,210,0,4) na białym, bo Safari pomija półprzezroczyste tła).
- Na każdej stronie (breakpoint Desktop, Tablet/Phone dziedziczą) dwie instancje fixed, 100 % × 6 px, z-index 9, pointer events none, Scroll Variant (Scroll Target, replay): **góra** (threshold 0 = sekcja dochodzi do góry ekranu) i **dół** (threshold 1 = sekcja wchodzi od dołu ekranu). Znacznik końca treści: absolute 1 px na dole main (`#content-end`) → Line (stopka).
  - Home: góra `D0Drp5MFM`, dół `sE17Zi2x_`; Hero `m7co9cwAL` → Night, Scroll runway `KWZ3Trn6Y` → Paper, About `cMqXr8Vbj` → Night, koniec `do8NAihLk` → Line.
  - Projects: góra `zo2mDOBIs`, dół `gY1uMwDcE`; Intro `S26bLNKJM` → Paper, Locations `sB2PiVwIF` → Locations, koniec `f55JhkIZo` → Line.
- Wysokość 6 px: Safari podobno wymaga min. 3-6 px (12 px uznawane za pewne). Jeśli paski nie łapią koloru - podnieść do 12 px w komponencie. Pasek ma kolor sekcji pod nim, więc widać go tylko na zdjęciu przy samej krawędzi.
- Nowa strona lub nowa sekcja o innym tle: dodać jej cel do Scroll Variant obu instancji (i ewentualnie wariant koloru).
- Próg: 0 = góra ekranu, 1 = dół (jak „Align to Viewport” w mapie, framer-map). Sprawdzalne tylko na iPhonie po publikacji.

### 2026-12-16 · Zasada: tylko natywne narzędzia Framera, bez kodu (projekt na zaliczenie kursu) - ✅
- Piotr: w tym projekcie unikamy komponentów kodowych, code overrides i custom code, bo strona idzie na zaliczenie kursu KLIKA, który ma swoje wymagania. Wszystko robimy natywnie we Framerze.
- Jeśli coś naprawdę nie da się zrobić bez kodu - **najpierw powiedzieć Piotrowi i zapytać, zanim zaczniemy**. (Istniejące wyjątki z wcześniejszych wpisów, np. `withNaviReveal`, zostają do decyzji Piotra.)

### 2026-12-16 · ED Official: ciemny pasek pod stopką na iPhonie - szary pasek Safari, gdy widać stopkę - 🟡 do sprawdzenia na iPhonie
- Uwaga Piotra po publikacji: na Home, gdy jest na stopce i przesunie ją w górę, między stopką a dolnym paskiem iPhone'a prześwituje ciemne tło strony.
- Przyczyna: skutek uboczny wpisu niżej (stopka bez tła). Gdy widać stopkę, Safari bierze kolor dolnego paska i obszaru „odbicia” przy przewinięciu za koniec z tła strony (`body`), a na Home to ciemne Night (zmienna szablonu „tło strony”). Wcześniej robiła to szara stopka - ale wtedy szaro było na całej stronie.
- Zmiana (natywnie, bez kodu): nowy komponent **Safari edge (kolor paska iPhone)** `iuDLCYsIJ`, warianty **Brak** `j48yH7474` (bez tła - Safari go pomija) i **Line (stopka)** `D6LYxcaiZ` (szare tło Line). W szablonie Navi-Footer (wszystkie breakpointy): instancja **safari-edge-bottom** `uBd4H7b__` (fixed, dół, 100 % × 12 px, z-index 9, pointer events none) z Scroll Variant (Scroll Target, threshold 0, replay): znacznik **safari-edge-off** `LDiiiwTcx` (absolute, góra strony, 1 px) → Brak; znacznik **safari-edge-footer** `VKalGbj_d` (absolute, dół strony, wysokość 200vh, czyli jego góra jest ekran przed końcem treści) → Line. Efekt: pasek 12 px jest szary tylko wtedy, gdy stopka zaczyna wychodzić od dołu; leży na szarym dole stopki, więc go nie widać.
- Ryzyka: moment przełączenia zależy od tego, jak Framer liczy Scroll Target (próg 0 = góra ekranu, jak przy top-barze); przy stopce niższej niż ekran (min 670 px) może przełączyć trochę za wcześnie lub za późno. Sprawdzić na iPhonie po publikacji. Cofnięcie: usunąć `uBd4H7b__`, `LDiiiwTcx`, `VKalGbj_d` i komponent `iuDLCYsIJ`, albo historia wersji Framera.
- **Paski zmieniające kolor razem z tłem przy scrollu (ocena, nie zrobione):** da się natywnie tym samym sposobem - dodać do komponentu warianty Night i Paper, dać drugi pasek u góry i przełączać oba od sekcji (zmienne szablonu typu sekcja, jak „Navi czarny/biały od sekcji” przy top-barze). Koszt: u góry i u dołu ekranu jest pasek 12 px w pełnym kolorze sekcji, który zasłania zdjęcia przewijane pod nim; Safari czasem zmienia kolor z opóźnieniem. Czeka na decyzję Piotra.

### 2026-12-16 · Figma: stopka na mobile - odwzorowanie obecnej i 4 warianty - 🟡 propozycja
- Prośba Piotra: na telefonie i małym tablecie wideo w stopce zajmuje za dużo wysokości i elementy się nie mieszczą. Inspiracja: stopka Carolyn Lee (footer.design, kategoria Photographic).
- Figma „E.D. Web”, nowa strona **footer** `818:2`: odwzorowanie obecnej stopki z ED Official - Tablet 810 `818:4`, Phone 390 `818:69` (ze screenów, wartości przybliżone) oraz warianty Phone 390:
  A `818:134` wideo na dole na całą szerokość bez paddingów, paski (linki, meta) nad nim; B `819:4` dwie kolumny linków (Pages / Say hi) + wideo na dole;
  C `819:80` wideo jako tło całej stopki, biały tekst; D `819:148` jak desktop: mniejsze wideo 4:5 obok linków. Plusy i minusy opisane pod każdą ramką.
- Framer bez zmian. Czeka na wybór Piotra.
- Ten sam dzień (prośba Piotra): w ramce Phone 390 `826:79` (pasek `826:130`) zamiast napisów INSTAGRAM / FACEBOOK ikony 20×20 px `827:2` / `827:4` - pełny zaokrąglony kwadrat z wyciętym wzorem (Instagram jak na screenie Piotra, Facebook dobrany w tym samym stylu), kolor #121212. Układ paska: EN / PL po lewej, Back to top na środku, obie ikony obok siebie po prawej (odstęp 16).

### 2026-12-16 · ED Official: token Text Grey ciemniejszy - #8E8E8E → #707070 - ✅
- Piotr: „Text Grey jest trochę za jasny”, zaakceptował #707070. Zmieniona wartość samego tokenu `ddd15e2b-5a19-4c64-b16d-584d754d4ba3`, więc wszystkie wyszarzone teksty (presety, strony, komponenty) ciemnieją naraz. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-16 · ED Official: pasek nawigacji na Phone 68 px (było 80) - ✅ do sprawdzenia w Preview
- Prośba Piotra. Szablon Navi-Footer `eXZyJj6ik`, breakpoint Phone S: instancja `top-bar` `WqXfnilYrk71iw8WZV` wysokość auto → **68 px** (komponent navi-top `kXt1_NbzS` ma 80 px; Desktop / Tablet / Tablet landscape bez zmian, 80 px). Działa na każdej stronie z szablonem. Boczny padding 16 px bez zmian.
- Override `withNaviReveal` (`Overrides/FooterReveal.tsx`) owijał pasek w `motion.div` bez wysokości, więc przy stałej wysokości instancji pasek znikał (wysokość 0). Poprawka: `height: "100%"` w stylu tego `motion.div`. Przy wysokości auto (D/T) bez różnicy.
- Nie sprawdzone w Preview (przeglądarka w aplikacji Claude nie była zalogowana do Framera). Cofnięcie: historia wersji Framera.

### 2026-12-16 · ED Official: boczny padding na Phone z powrotem 16 px - ✅ do sprawdzenia w Preview
Decyzja Piotra: „zmieńmy jednak wszędzie na mobile padding boczny strony: 16 px” (cofa próbę z 15.12, niżej). Na Phone 12 → 16 w tych samych miejscach: Home (Hero, v, Scroll runway, About + sticky-scope, piny „bottom elements” i bar-line), `/projects` (Intro-section, Projects, Locations, ukryta ramka `OtSxet19v`), szablon Navi-Footer Phone S (footer-top, footer-bottom, top-bar paddingNavi) i Footer Bar (warianty Phone: text&icon, bar-line). Ramka footer-bg (absolute 100 %) i kafelki Locations nie mają bocznych paddingów strony - bez zmian. Ramka „status” w `/projects` zostaje 12 (to wewnętrzny odstęp, był 12 przed próbą).

### 2026-12-16 · ED Official: stopka na telefonie - ikony social zamiast Back to top - ✅
- Prośba Piotra: „ikony social mediów na mobile zamiast przycisku back to top, na ich miejsce na dole niech się przesunie site credits”. W szablonie Navi-Footer (tylko Phone S): ikony `XfZKHVaOd` przeniesione do wiersza mobile-links `jeUm22ALF` (EN / PL lewo, ikony prawo), Back to top `luGec0hKl` ukryty (nie usunięty), w mobile-meta `u_V3Ao59G` zostały ©2026 (lewo) i Site credits (prawo). Desktop / tablety bez zmian. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-16 · ED Official: ikony Instagram / Facebook w stopce na telefonie - styl outlined - ✅
- Prośba Piotra („te ikony bardziej w stylu outlined”). Ikony `Ql98d2pri` / `vLnP2vZwM` (mobile-meta, szablon Navi-Footer, widoczne tylko na Phone S): podmieniona tylko maska SVG - zamiast pełnego zaokrąglonego kwadratu z wyciętym wzorem jest sam obrys (kwadrat r 5,5, kreska 1,6 w siatce 24, czyli ok. 1,3 px przy 20 px). Instagram: kwadrat + kółko + kropka; Facebook: kwadrat + litera f z kresek. Kolor bez zmian (Fill = token Text Black), rozmiar 20×20, aria-label bez zmian. Natywnie, bez kodu. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-16 · ED Official: dolny pas stopki na telefonie wg makiety Figma - ✅
- Prośba Piotra: na mobile wiersz „↑ Back to top” + EN / PL, linia, wiersz ©2026 · SITE CREDITS · ikony Instagram i Facebook (makieta E.D. Web, node 826:79). Zrobione osobnymi wierszami widocznymi tylko na Phone S, bo repliki breakpointów nie pozwalają przenosić warstw. Ikony na razie bez linków (brak adresów profili). ID: framer-map.md.

### 2026-12-16 · ED Official: przełącznik języków w kolejności EN / PL - ✅
- Prośba Piotra: najpierw EN (aktywny, strona jest najpierw po angielsku), potem PL. Zmieniona kolejność w language-links `Nf50TIfo2` stopki szablonu Navi-Footer: EN `EDsAPgCO8` → „/” `OzS48b9TA` → PL `DrgnK7imY`, na wszystkich breakpointach. To jedyny przełącznik języków w projekcie (stan na 2026-12-16).

### 2026-12-16 · ED Official: stopka na Desktop - PL / EN równo z dołem zdjęcia, mail na środku zdjęcia - ✅
- Prośba Piotra: na Desktop przełącznik języków ma stać przy dolnej krawędzi zdjęcia (w lewej kolumnie), a stack „Get in touch” + mail ma być wyśrodkowany pionowo względem zdjęcia po prawej.
- Zmiana (szablon Navi-Footer, tylko Desktop): wiersz i kolumna wideo mają wysokość zdjęcia (auto), lewa kolumna 100 % tej wysokości, PL / EN na jej dole, mail wyśrodkowany (padding górny 32 px w info-center równoważy przełącznik). Tablet i telefony bez zmian. Tablet landscape (druga prośba Piotra): tylko mail wyśrodkowany względem zdjęcia, PL / EN zostaje na dole stopki. Szczegóły i ID: framer-map.md.
- Próba z przełącznikiem `absolute` odrzucona: repliki breakpointów renderowały go jako absolute mimo nadpisania na relative.

### 2026-12-16 · ED Official: paski Safari na iPhonie w kolorze tła strony (stopka bez własnego tła) - 🟡 do sprawdzenia na iPhonie
- Prośba Piotra: na iPhonie (Safari) paski nad i pod stroną były szare, w kolorze stopki, zamiast w kolorze tła strony.
- Przyczyna: Safari 26 (iOS 26) nie czyta już `theme-color`. Kolor pasków bierze z tła elementu `fixed`/`sticky` dotykającego krawędzi ekranu (liczy się tylko tło samego elementu, nie dzieci), a dopiero potem z tła `body` (= tło breakpointu strony: /projects Paper, Home Ink). Stopka szablonu Navi-Footer `Ov5Codofq` jest sticky, 100vh, przyklejona pod treścią - zajmuje cały ekran, więc Safari brało jej szare tło (Line) na górę i dół, mimo że jej nie widać.
- Zmiana (natywnie, bez kodu): `Ov5Codofq` bez wypełnienia (wszystkie breakpointy szablonu), a szare tło Line daje nowa ramka **footer-bg** `GkfSMSAFU` w stopce (absolute, 100 % × 100 %, z-index 0, pointer events none). Wygląd stopki bez zmian (screenshoty Desktop / Tablet / Phone L).
- Spodziewany efekt: paski w kolorze tła strony (/projects biały, Home czarny). Elementy sticky z tłem na Home (np. Pinned stage `xp4Beghb6` biały, About bar `ajV8mxNu0`) nadal mogą zmieniać kolor pasków, gdy są na ekranie - to tło aktualnej sekcji, więc zgodne z celem.
- Sprawdzenie możliwe tylko na prawdziwym iPhonie po publikacji (podgląd we Framerze i Chrome nie pokazują pasków Safari). Cofnięcie: przywrócić fill Line na `Ov5Codofq` i usunąć `GkfSMSAFU`, albo historia wersji Framera.
- **Zasada na przyszłość:** duże elementy sticky/fixed (np. stopka z odsłanianiem) nie powinny mieć własnego tła innego niż tło strony - tło dawać ramce w środku.

### 2026-12-16 · ED Official: Phone - pinezki obracają się w 3D zamiast spadać - 🟡 (do sprawdzenia w Preview)
Prośba Piotra: „na mobile ... niech pinezka obraca się w trójwymiarze wokół własnej osi na każdą zmianę obrazka”. Tylko warianty „(Phone)” map frame `R9mXNEqJ8` (Start `aU7KIMRa7`, 1 `qoYNEe1zT`, 2 `wdLSLHbSx`, 3 `aqMSMwmKQ`, 4 `HY6a_7d30`); Desktop / Tablet bez zmian (dalej spadanie). Każda pinezka (Herd `mKOdqZRCM`, Słoneczny `LaV5DKJaj`, Kłos `rLVHG2MJR`, Pełzacze `Z3e7CfwP6`): ta sama pozycja w stanie ukrytym i widocznym (bez spadania: Y 55,06 %, Pełzacze 53,76 %), perspective 120 px, obrót rotateY **0° gdy ukryta, 360° gdy widoczna**, przejście widocznej pinezki tween 0,9 s, opóźnienie 0,2 s. Przy każdej zmianie ryciny nowa pinezka robi pełny obrót wokół pionowej osi. Natywnie, bez kodu. **Poprawka (Piotr: „pinezka robi kilka obrotów na raz”):** wszystkie pinezki stoją w tym samym punkcie ekranu, więc znikająca pinezka kręciła się w tył (360° → 0° w 0,1 s) na tle nowej. Teraz w wariantach Phone ukryte pinezki mają przejście natychmiastowe (bez animacji), więc znikają od razu bez obrotu; kręci się tylko nowa. Perspective 120 → 400 px (mniej zniekształceń). **Poprawka 2 (Piotr, nagranie: „ciągle robi sporo obrotów”):** z nagrania - każda zmiana to jeden obrót 360°, ale pinezka staje dwa razy bokiem, więc wygląda na kilka obrotów. Teraz **pół obrotu**: ukryta -180°, widoczna 0°, przejście 0,6 s (opóźnienie 0,2 s). Pinezka jest symetryczna, więc po obrocie wygląda jak przed. Nie sprawdzone na żywo (Preview niedostępny z API) - jeśli obrót się nie animuje, plan B: obrót na samej ikonie SVG w pinezce. Cofnięcie: historia wersji Framera.

### 2026-12-16 · ED Official: pinezka Pełzaczy w tym samym miejscu co na innych mapach - ✅ (do sprawdzenia w Preview)
Zgłoszenie Piotra: na Pełzaczach pinezka spada w innym miejscu niż na pozostałych obrazkach (wszystkie breakpointy). Przyczyna: pinezka Pełzaczy stała 48 px w lewo i 10 px wyżej niż pinezki Herd / Słonecznego / Kłosa (te stoją w tym samym punkcie ekranu, 29,73 % / 55,06 %), a w wariantach ukrytych nie była podniesiona, więc nie „spadała”. Zmiana w map frame `R9mXNEqJ8`, wszystkie 10 wariantów (Start, 1-4 i kopie Phone): warstwa „4 Pełzacze” `J0UKK4bEs` powiększona, żeby ten sam punkt rysunku wypadł w miejscu pozostałych pinezek - **width 186 %, height 171,27 % (było 162,9 % / 150 %), translateY 6 px**, lewa krawędź rysunku dalej przy krawędzi ramki. Pinezka `Z3e7CfwP6`: centerAnchorX 26,04 % bez zmian, centerAnchorY 53,76 % w Variant 4 i 4 (Phone), **50,6 % w pozostałych** (spada ok. 24 px jak inne). Cofnięcie: historia wersji Framera.

### 2026-12-16 · ED Official: Pełzacze przedostatnie w Locations - ✅ (do sprawdzenia w Preview)
Prośba Piotra: „niech pełzacze będą wszędzie przedostatnie w sekcji location”. Nowa kolejność kafelków: Herd · Słoneczny Stwór · **Pełzacze · Kłos** (D/T/P). Zrobione przez zamianę treści instancji Locations tile (materiał, tytuł, miejsce, link do mapy, grafika) - ramki tile 3 `NBaJwlsrV` / tile 4 `QMnQqNo52` i numery „03 / 04”, „04 / 04” bez zmian. Instancja `dU6cgQFwd` = teraz „tile 03 - Pełzacze”, `WBzJCjg2z` = „tile 04 - Kłos”. Mapa (Scroll Variant, D/T i Phone) przestawiona tak, żeby ryciny szły za kafelkami: tile2 → wariant 4 Pełzacze (Phone `HY6a_7d30`), tile3 i tile4 → wariant 3 Kłos (Phone `aqMSMwmKQ`). Warianty map frame bez zmian (Variant 3 = Kłos, Variant 4 = Pełzacze). Cofnięcie: historia wersji Framera.

### 2026-12-16 · ED Official: poprawka warstwy nagłówka Locations (nagranie Piotra) - ✅
Na nagraniu z telefonu nagłówek po przyklejeniu mapy jeszcze podjeżdżał w górę. Przyczyna: w kopii ramki sticky miejsce mapy trzymała pusta ramka, która na stronie miała stałe 450 px wysokości zamiast proporcji mapy, więc układ kopii różnił się od oryginału. Zastąpiona niewidoczną kopią samej mapy (ten sam komponent i rozmiar, bez efektów). Dodatkowo mapa ma efekt pojawiania się (wjazd 40 px z dołu, 0,8 s) - nagłówek go nie ma, więc przez chwilę przy pierwszym pokazaniu odstęp się zmienia; do decyzji Piotra, czy zostawić.

### 2026-12-16 · ED Official: Phone - stały odstęp nagłówek–mapa w Locations - ✅
Piotr: na telefonie przy scrollu zmienia się odstęp między nagłówkiem a mapą. Przyczyna: tytuł był liczony jako środek przestrzeni nad mapą (wysokości 1fr), a na telefonie wysokość ekranu rośnie i maleje, gdy przeglądarka chowa pasek adresu. Teraz: mapa nadal na środku ekranu, nagłówek stale 80 px nad ramką mapy (rycina wystaje ponad ramkę, więc mniejszy odstęp nachodził na tytuł). Zmienione w obu ramkach sticky (oryginał i kopia z nagłówkiem).

### 2026-12-16 · ED Official: kafelki Locations przejeżdżają pod nagłówkiem, nad mapą - ✅
Prośba Piotra: kafelki mają lecieć pod „Discover the art on site”. Na pytanie, czy też pod mapą, Piotr wybrał „tylko pod nagłówkiem”. Nagłówek i mapa były w jednej ramce sticky, więc warstw nie dało się rozdzielić - nagłówek przeniesiony do osobnej warstwy (kopia układu ramki sticky w absolutnej ramce z z-index 3, bez wpływu na wysokość sekcji i moment zmiany map). Oryginalny nagłówek niewidoczny (krycie 0, aria-hidden). Koszt: odstępy w sticky trzeba zmieniać w dwóch ramkach (szczegóły w framer-map.md). Do sprawdzenia w Preview. Cofnięcie: usunąć ramkę „title layer” i przywrócić krycie 1 ramce `EmsiUsbHd` na D/T/P.

### 2026-12-16 · ED Official: Locations na Phone - mapa na środku ekranu, tytuł nad nią - ✅
Prośba Piotra: na telefonie mapa wyśrodkowana względem wysokości ekranu, a „Discover the art on site” na środku odcinka od góry ekranu do górnej krawędzi mapy. Ramka sticky na Phone: padding 0, gap 0; ramka tytułu i spacer pod mapą mają wysokość 1fr (dzielą wolne miejsce po równo). Działa przy każdej wysokości ekranu. Desktop i Tablet bez zmian (tytuł 120 px od góry).

### 2026-12-16 · ED Official: szybsza zmiana map na Phone - ✅
Prośba Piotra („na mobile zmiana obrazków z trochę szybszą tranzycją”). Przejście w komponencie map frame jest ustawione w wariantach i nie da się go zmienić osobno dla breakpointu, więc powstało 5 wariantów „(Phone)” z przejściem 0,8 s / opóźnienie 0,1 s (zamiast 1,2 s / 0,2 s), a instancja mapy na Phone przełącza się między nimi. Desktop i Tablet bez zmian. Koszt: zmiany rycin i pinezek trzeba robić w obu zestawach. Do sprawdzenia w Preview.

### 2026-12-16 · ED Official: nagłówek Locations w stałej odległości od góry ekranu - 🟡 (na próbę)
Prośba Piotra: „Discover the art on site” zawsze w tej samej odległości od górnej krawędzi ekranu. Ramka sticky `xvrSBsd1Q`: wyrównanie zawartości do góry zamiast do środka, padding górny 120 px (D/T/P; wcześniej 40 i centrowanie, mapa ok. 20 px poniżej środka ekranu). Mapa stoi 40 px pod nagłówkiem. Piotr: „zobaczmy jak to wyjdzie” - do oceny w Preview (także moment wjazdu kafelków względem mapy). Cofnięcie: distribution center + padding górny 40.

### 2026-12-16 · ED Official: mapa Locations na środku, kafelki na przemian lewo / prawo - ✅
Prośba Piotra: ramka komponentu map frame wyśrodkowana względem rycin (nie przy ich lewej krawędzi), mapa na środku sekcji, kafelki na przemian w lewej i prawej kolumnie. Zrobione: ryciny w komponencie `R9mXNEqJ8` wyśrodkowane w poziomie (centerAnchorX 50 % we wszystkich wariantach Start i 1-4 - najpierw tylko w Variant 1, poprawka po uwadze Piotra; dotyczy wszystkich breakpointów - na Phone widać teraz środek rysunku, pinezka bliżej lewej krawędzi, ok. 17 % szerokości), sticky `xvrSBsd1Q` wyrównanie do środka (Desktop, Tablet), kafelki 1 i 3 po lewej, 2 i 4 po prawej (Desktop 38 %, Tablet 53 % szerokości). Technicznie: zamiast przenosić kafelki do „column 1” ukryta pusta kolumna, a „column 2” ma pełną szerokość - ramki tile 1-4 (cele scrolla) bez zmian. Phone bez zmian - do decyzji Piotra. Cofnięcie: historia wersji Framera.
**Tego samego dnia (Piotr):** kafelki przywrócone do poprzedniego układu (wszystkie w prawej kolumnie, Desktop 76 %, Tablet 80 %, column 1 znów widoczna na D/T); potem też wyśrodkowanie map cofnięte (ryciny we wszystkich wariantach znów left 0, sticky wyrównanie do lewej) - **zostaje tylko**: nagłówek sekcji „Discover the art on site” przy lewej krawędzi (D/T/P).

### 2026-12-16 · ED Official: Locations tile - warianty Desktop / Tablet / Phone - ✅
Prośba Piotra: edytować wygląd kafelków w jednym miejscu, osobno na każdym breakpoincie. Komponent **Locations tile** `U5tFslXt5`: wariant Default przemianowany na **Desktop** `DIpVA1LJK`, nowe **Tablet** `ZjpzlqB7o` i **Phone** `fLsQZm3mo`. 4 kafelki w sekcji Locations mają na Desktop / Tablet / Phone odpowiedni wariant, a nadpisania wyglądu (padding, krycie grafiki, odstęp tytuł-adres, wariant przycisku) usunięte z instancji. Instancje trzymają tylko treść (numer, materiał, tytuł, miejsce, linki, wybór grafiki) i rozmiar w kolumnie (szerokość, proporcja).
Wartości: Desktop i Tablet padding 24, krycie grafiki 0,8, przycisk Outline; odstęp tytuł-adres Desktop 12, Tablet 8. Phone: padding 16, odstęp 8, wysokość 217, przycisk „Bez ramki”. Przed zmianą kafelki różniły się między sobą (Tablet: Herd odstęp 8, reszta 12; Phone: Herd wysokość 217 i odstęp 8, reszta 349 i 12, Pełzacze padding 24) - przyjęte wartości Herd (kafelek 01).
**Zasada:** wygląd kafelków zmieniaj w komponencie (wariant danego breakpointu), nie w pojedynczym kafelku na stronie. Wariant „No border” `sOO6Gp3fz` został (używa go luźny kafelek poza breakpointami).

### 2026-12-16 · ED Official: „See the work” bez ramki na Phone - ✅
Prośba Piotra („na mobile chce by ten przycisk był bez ramki”). Tile button (pill) `LYr1HoRY6`: nowy wariant **Bez ramki** `J9oUM7eXP` (kopia Outline bez ramki, padding 10 / 0, żeby napis równał się z tekstem kafelka). Locations tile `U5tFslXt5`: nowa kontrolka **Przycisk** `qUaq2T2Sv` (wybór wariantu przycisku, domyślnie Outline). Na Phone 4 kafelki w sekcji Locations mają ustawione „Bez ramki”; Desktop i Tablet bez zmian (Outline z ramką).

### 2026-12-16 · ED Official: przycisk „See the work” odłączony od ED robocze - ✅
Piotr zgłosił „problem” z przyciskiem w kafelku Locations. Przyczyna: komponent **Tile button (pill)** był w Official tylko podlinkowany z ED robocze (`ek4jHcxpT`), więc Framer nie pozwalał go edytować. Decyzja Piotra: „Unlink & replace all” (kliknął sam, bo narzędzie AI nie umiało odłączyć - przy okazji powstały 2 nieużywane kopie, skasowane). Teraz lokalny komponent **Tile button (pill)** `LYr1HoRY6` w Assets → Components → Projects; oba użycia (Locations tile `rnow3FHeK` i stara ramka `jgDwHdJ6C`) na nim. Zmiany przycisku w robocze nie trafiają już do Official.
Po odłączeniu zniknęła strzałka (zestaw ikon robocze „Icon Set” nie istnieje w Official) - nowa ikona `be1h2vw7L`: Lucide **Arrow Right** 16 px, grubość 1,5, bez obrotu (→, jak przed odłączeniem); kolor biały, w wariancie Outline token jak napis (`y6um7al0w`), Outline hover biały. Warianty komponentu rozsunięte na canvasie (nachodziły na siebie).

### 2026-12-15 · ED Official: adres w kafelkach Locations podkreślony - ✅
Prośba Piotra („adres w kafelkach podkreślony”). Komponent **Locations tile** `U5tFslXt5`, „place text” `g_6SbkYc0` (link do mapy) dostał nowy preset **Caption big Underline** `fl31KKH4U` = kopia „Caption big” `LGS6bhelZ` + podkreślenie (offset 3 px, grubość 0,05 em, kolor tekstu). Caption big bez zmian (używany w 10 miejscach). Preset w tym samym folderze Assets co Caption big. Wariant „No border” dziedziczy. W komponencie leży też luźna stara ramka `top` `jgDwHdJ6C` (poza wariantami) - do skasowania ręcznie, jeśli niepotrzebna.

### 2026-12-15 · ED Official `/projects`: nowa mapa Pełzaczy od Piotra (v9) - ✅ do sprawdzenia w Preview
Piotr przysłał „4 pelzacze.png” (3230 × 1930, przezroczyste pasy u góry i dołu) do podmiany. Webp q85 (3,3 MB) w repo: `content/mapy/location-pelz-v9-map.webp`, we Framerze `N5jfgai5MWqt8FXJn1c9Nb8XzI.webp`. Warstwa „4 Pełzacze” `J0UKK4bEs`, wszystkie 5 wariantów: fill podmieniony, wymiary jak pozostałe mapy 3230 px - **width 162,9 %, centerAnchorX 81,45 %** (było 186 % / 93 %), height 150 % bez zmian (translateY 20 px potem cofnięty do 0). Pinezka `Z3e7CfwP6` (wszystkie warianty): ten sam punkt rysunku, przeliczony dopasowaniem obrazów (SIFT): nowy = stary × 0,868 + 161 px w pionie → **centerAnchorX 26,04 % (bez zmian), centerAnchorY 51,9 → 53,76 %**. Poprzedni fill: `b9IQrDsFZuOcjLcmSMdsp3DzXY` (v7c).

### 2026-12-15 · ED Official `/projects`: płynniejsze przejście między mapami - ✅ do sprawdzenia w Preview
Prośba Piotra: przejście między obrazkami mapy odrobinę dłuższe, bardziej „seamless”. Map frame `R9mXNEqJ8`, transition wszystkich 5 wariantów (warstwy map go dziedziczą): spring 0,8 s / bounce 0,1 → **tween 1,2 s, ease-in-out (0.45, 0, 0.55, 1)**, opóźnienie 0,2 s bez zmian. Pinezki bez zmian (pojawiają się 0,5 s po 0,2 s - jeśli wyskakują za wcześnie na półprzezroczystej mapie, wydłużyć ich opóźnienie).

### 2026-12-15 · ED Official `/projects`: mapa Pełzaczy 20 px niżej - ❌ cofnięte (Piotr, po wgraniu v9: translateY z powrotem 0 px we wszystkich 5 wariantach)
Prośba Piotra: grafika Pełzaczy ma się wyświetlać 20 px niżej, pinezka ma zostać w tym samym miejscu rysunku. Warstwa „4 Pełzacze” `J0UKK4bEs` w map frame `R9mXNEqJ8`: **translateY 20 px** we wszystkich 5 wariantach (Variant 1-4 i Start; ta sama wartość wszędzie, więc nic nie animuje się przy zmianie wariantu). Pinezka `Z3e7CfwP6` jest dzieckiem warstwy, więc przesuwa się razem z nią. Warstwa jest wyśrodkowana przez stack rodzica (bez pinów), dlatego przesunięcie przez translateY.

### 2026-12-15 · ED Official `/projects`, Phone: mapa przycięta tylko z prawej - ✅ do sprawdzenia w Preview
Prośba Piotra: na telefonie map frame ma mieć przycinanie od prawej, ale nie od dołu. Instancja komponentu nie przyjmuje osobnego przycinania w poziomie i pionie, a zmienna Overflow komponentu ma jedną wartość dla obu osi. Dlatego ustawione na rodzicu mapy, tylko na Phone: „sticky (title + image)” `oDR5W1m24xvrSBsd1Q` - **overflowX clip, overflowY visible** (rodzic nie ma bocznych paddingów, więc jego prawa krawędź = prawa krawędź mapy; clip nie psuje sticky). Desktop i Tablet bez zmian.

### 2026-12-15 · ED Official `/projects`: pinezki znikają szybciej - ✅ do sprawdzenia w Preview
Prośba Piotra („niech pinezki znikają szybciej”). Map frame `R9mXNEqJ8`: w każdym wariancie pinezki ukryte (opacity 0) mają transition tween **0,25 → 0,1 s** (ease bez zmian). Pojawianie się bez zmian (0,5 s, w wariantach 2-4 opóźnienie 0,2 s). Zasada: czas znikania pinezki = transition pinezki w wariancie, do którego mapa przechodzi.

### 2026-12-15 · ED Official `/projects`: kreska pod przełącznikiem nie znika w widoku List + Phone: jedno kwadratowe zdjęcie po prawej w liście - ✅ do sprawdzenia w Preview
Prośby Piotra: „bar-line nie ma znikać podczas scrolla, gdy lista projektów jest w widoku list” i „na mobile w widoku list tylko jeden obrazek dla każdego projektu, każdy kwadratowy”.
- Kreska: oryginał `bar-line` `WFixoUnFc` (efekt Scroll Variant, znika po 30 px) widoczny tylko gdy View ≠ list. Obok nowa instancja **`bar-line (list, static)`** `om5ycbTjT` (ten sam komponent, wariant Visible, bez efektu scrolla) widoczna tylko gdy View = list. Na Phone oryginał miał nadpisane `visible: true` - ustawione to samo wiązanie z View. Powód: Framer nie pozwala uzależnić samego efektu scrolla od zmiennej, więc dwie instancje przełączane widocznością (bez kodu).
- Phone, wiersz listy `r4inptKm3`: ukryte kafelki galerii `lcKPX0T4x` i `WJRS6rDUQ` - zostaje sama okładka (thumb `OU2Gwmczb`, 76 × 76 px, kwadrat). Desktop/Tablet bez zmian.
- Phone, układ wiersza (kolejna prośba Piotra: „tekst po lewej w jednej kolumnie, pod sobą, obrazki po prawej”): wiersz pionowy z paddingiem `20 88 20 0`, gap 8 - tytuł, miejsce · rok i kategoria pod sobą po lewej; ramka zdjęć `rARqY8Wli` absolutna 76 × 76 px, top 20, right 0 (przy prawej krawędzi, na wysokości tytułu). Przy więcej niż jednym zdjęciu trzeba poszerzyć tę ramkę i prawy padding wiersza.
- Phone, bez kategorii (prośba Piotra „na mobile bez kategorii w widoku list”): ukryta ramka `side` `cq4sXRKa4` (kategoria + ukryte status/strzałka). Wiersz dostał minHeight 116 px (20 + zdjęcie 76 + 20), żeby zdjęcie nie dotykało linii następnego wiersza.
- Phone, bez kropki i roku (prośba Piotra): ukryte separator `fLwEHBEw7` i Year `hUJD5oSux` - pod tytułem zostaje samo miejsce.
- **Wszystkie breakpointy: jedno zdjęcie 3:2** (prośba Piotra: „na każdym breakpoincie w widoku list jedno zdjęcie o tej samej wysokości, proporcja 3:2”). Kafelki galerii `lcKPX0T4x` / `WJRS6rDUQ` ukryte na D/T/P, zostaje okładka `OU2Gwmczb`: Desktop 180 × 120, Tablet i Phone 114 × 76 (wysokości bez zmian względem poprzednich miniatur). Ramka `rARqY8Wli` szer. auto (D/T), na Phone 114 px; prawy padding wiersza na Phone 126 px. Jeśli „ta sama wysokość” ma znaczyć jedną wysokość na wszystkich breakpointach - do zmiany.
  - Korekta Piotra: wysokość zdjęcia **Desktop 132 px (198 × 132), Tablet i Phone 80 px (120 × 80)**. Padding górny i dolny wiersza listy **16 px** na D/T/P (było 20). Phone: wiersz `16 132 16 0`, minHeight 112, zdjęcie top 16.
  - Korekta Piotra 2: **Tablet też 132 px (198 × 132)**; Phone zostaje 120 × 80.
  - Korekta Piotra 3: **Phone 92 px (138 × 92)**; wiersz `16 150 16 0`, minHeight 124.
- Tablet, kolumna kategorii (prośba Piotra „ładnie umieść kolumnę z kategorią, na wzór desktopa”): ramka `side` `cq4sXRKa4` na Tablecie szer. 150 px → **1fr** jak na Desktopie - kategoria zaczyna się w połowie wiersza zamiast tuż przy zdjęciu.
- CMS Works, pole Location (prośba Piotra, zrzut z listy: „tutaj samo Warsaw i rok”): Rekonstrukcja drzewa „Wola Culture Centre, Warsaw” → „Warsaw”, Homo empathicus „Galeria Promocyjna, Warsaw” → „Warsaw”. Nazwy miejsc zapisane tu na wypadek, gdyby były potrzebne np. na stronie pracy. Do siebie „ASP, Warsaw” → „Warsaw” (Piotr: „tu też”). Nowy gatunek „Chłopków, Podlasie” → „Chłopków, Poland” (Piotr). Billboard „Orońsko Sculpture Centre” → „Orońsko, Poland” (Piotr).
- **Zasada zapisu lokalizacji (Piotr, 2026-12-15): „miejscowość, KOD”** - po każdej lokalizacji przecinek i dwuliterowy kod kraju wielkimi literami (PL, DE, FR, SK, HU, AM), oprócz „Private Collection”. Kod wzięty z pola CMS Country (Slovakia → SK, ARM → AM wg ISO). Zmienione 19 prac, np. Warsaw, PL · Rouen, FR · Oravská Polhora, SK · Gyux Tandzaver, AM · Zawoja, PL.
Preview niesprawdzony (przeglądarka w aplikacji Claude nie jest zalogowana do Framera). Cofnięcie: historia wersji Framera.

### 2026-12-15 · ED Official: boczny padding na Phone 16 → 12 px - ✅ do sprawdzenia w Preview
Prośba Piotra: „padding boczny na mobile 12 px, sprawdź frame'y wewnątrz sekcji”. Zmienione na Phone (wszystkie miejsca, gdzie było 16):
- Home: Hero `m7co9cwAL` (60 12 0 12), `v` `ZdUJ_Njfj`, Scroll runway `KWZ3Trn6Y`, About + sticky-scope `cMqXr8Vbj`; piny L/R 12 w „bottom elements” `jmG4wNrd5` i bar-line `D23WtL5gY`.
- `/projects`: Intro-section `S26bLNKJM` (0 12 60 12), Projects `Ka5q2LxFK`, Locations `sB2PiVwIF`; ukryta ramka absolute `OtSxet19v` w intro: right 12.
- Szablon Navi-Footer (Phone L i Phone S): footer-top `ekyIQWupZ`, footer-bottom `sjVIpcWj4`, top-bar kontrolka paddingNavi `0 12 0 12`.
- Komponent Footer Bar `nF0tJCDj3`, warianty Phone Hidden / Phone Visible: text&icon padding 12, bar-line piny 12.
Bez zmian: wewnętrzne paddingi elementów (np. heading-01/02 i subtext w Hero - prawy padding to łamanie tekstu, status 12, kafelki Locations padding 28), Desktop i Tablet. Wewnątrz navi-top `navi-row` ma własne 4 px, więc logo i hamburger stoją 16 px od krawędzi (tak samo jak na D/T: 40+4, 24+4). Cofnięcie: historia wersji Framera.

### 2026-12-15 · ED Official: grubsze kreski hamburgera - ✅ do sprawdzenia w Preview
Prośba Piotra („odrobinę grubsze”). Komponent **hamburger** `nK1yvWkfg`: obie kreski `Navi-line` (`y72Km2TyD`, `YBIMvmGYo`) 3 → **4 px** wysokości. Kreska to ramka z maską SVG (odręczna linia, dopasowanie „cover”), więc wyższa ramka = grubsza kreska (ok. ×1,33). Zmiana w komponencie, czyli wszędzie, gdzie jest hamburger. Cofnięcie: z powrotem 3 px.

### 2026-12-15 · ED Official: przy stopce wysuwa się pasek nawigacji (top-bar) zamiast Footer Bara - 🟡 do sprawdzenia w Preview
- Prośba Piotra: na stopce nie wysuwa się pasek „FORM FOLLOWS WORDS” (Footer Bar), tylko pasek nawigacji; po wysunięciu, przy scrollu w górę pasek zostaje na miejscu (bez ponownego wysuwania).
- Szablon Navi-Footer `eXZyJj6ik`: `footer-bar` `DzU_jFctR` bez override'u `withFooterReveal` (zostaje w wariancie Hidden, czyli niewidoczny; jego 68 px na górze stopki zostaje jako miejsce pod nawigację).
- `top-bar` `k71iw8WZV` (wszystkie breakpointy szablonu): usunięty Appear „Scroll Direction”, zamiast niego **code override `withNaviReveal`** w tym samym pliku `Overrides/FooterReveal.tsx`: chowa się przy scrollu w dół (Y −40 px + opacity 0, 0,4 s, ease 0.44/0/0.56/1 - jak wcześniej), wraca przy scrollu w górę i na samej górze, a gdy do końca strony zostają ≤ 4 px (stopka odsłonięta) wysuwa się i zostaje. Na stopce wymusza wariant **Navi black** `X9aezXAzQ` (ciemny napis na jasnej stopce); poza stopką wariant jak dotąd z efektu scrolla (czarny/biały od sekcji).
- Dlaczego kod: wbudowany Appear „Scroll Direction” nie da się połączyć z warunkiem „koniec strony”. Ten sam plik override'u już obsługiwał pasek stopki (wpis o `withFooterReveal`), więc to rozszerzenie istniejącego wyjątku od zasady „bez kodu”.
- **Poprawka (tego samego dnia, Piotr: „nie chowa się podczas scrolla w dół”):** styl (opacity/transform) przekazany wprost do instancji był ignorowany. Teraz override owija instancję w `motion.div` i animuje ją (`animate` opacity + y). Zasada: w override na instancji komponentu animować ramkę-opakowanie, nie `style` instancji.
- Funkcja `withFooterReveal` zostaje w pliku (nieużywana) - powrót: przypiąć ją znów do `footer-bar`, a z `top-bar` zdjąć `withNaviReveal` i przywrócić Appear „Scroll Direction”. Albo historia wersji Framera.

### 2026-12-15 · ED Official `/projects`: Słoneczny Stwór w intro zmniejszony do 230 px - 🟢
Wektor `FsIqu9jCc` (w ramce `WheF2hMkF`, Desktop) 247 × 383 → 230 × 356,64 px; ramka `WheF2hMkF` ta sama wielkość (dół zostaje przypięty). Ścieżki przeskalowane współrzędnymi (×230/247), grubość linii bez zmian (2,3 / 2,1 px). Zmiana w głównej wersji (bez brancha) - Tablet i Phone dziedziczą (Phone dalej skala 0,42). Cofnięcie: historia wersji Framera.

### 2026-12-15 · Pełzacze v8 - ciemne plamy zamienione na ukośny szraf - 🟡
Tylko podgląd, Framer bez zmian (dalej v7c). Szerokie ciemne plamy (otwarcie 9 px) zastąpione równoległymi kreskami pod -45°, gęstość wg ciemności: co 16 / 8 / 4 px; cienkie kreski rysunku zostają. Całość nieco jaśniejsza od v7c (średnia 222 vs 215). Plik `content/mapy/testy/location-pelz-v8-map-hatch.webp`, skrypt `rozszerzenia-skrypty/pelz_hatchfill.py`.

### 2026-12-15 · ED Official `/projects`: Phone - kolumny 3 i 4 jako ciąg dalszy kolumn 1 i 2 - ✅
Prośba Piotra: na telefonie kolumna 3 ma być naturalną kontynuacją kolumny 1, a 4 kolumny 2 (wcześniej siatka 2 × 2 robiła dużą dziurę, bo kolumny 3-4 zaczynały się dopiero pod dłuższą z kolumn 1-2). Tylko na Phone: kolumny 3 `QWE0OrqFt` i 4 `M_65dwicC` ukryte; kolumna 1 `F3hhrDhwL` filtruje Works column = 1 **lub** 3 (filtr „convertFromOption” → true dla obu opcji), kolumna 2 `Akx3aOsV0` = 2 lub 4. Sortowanie po polu Works column: kolumna 1 **malejąco**, kolumna 2 **rosnąco** - Framer sortuje po wewnętrznym ID opcji (`EoCvA5_90` < `eg_5MpcMi`), więc kierunki są różne, żeby najpierw szły prace z 1/2, potem z 3/4. W obrębie kolumny zostaje kolejność z CMS. Desktop i Tablet bez zmian. Po dodaniu nowej opcji kolumny w CMS sprawdzić kolejność na Phone.

### 2026-12-15 · ED Official `/projects`: na telefonie lista projektów bez efektu hover - ✅ do sprawdzenia w Preview
Prośba Piotra: „na mobile wyłącz efekt hover na liście projektów”. W komponencie **work-image-reveal** `mgqTauKA6` dodany wariant **Static (bez hover)** `lGKF24aRz` - kopia Rest bez gestu Hover (wygląd identyczny jak Rest). Na Phone 4 instancje w kolumnach Grid (`oDR5W1m24cgODXPdx0`, `…L4o0WtZ42`, `…IlN1Oz2E0`, `…fc9vCf4cs`) przełączone na ten wariant; Desktop i Tablet dalej Rest z hoverem. Widok List: kurtyna hover `VQeNYxDrF` była już ukryta na Phone. Komponent poza tym bez zmian. Przy nowych instancjach na Phone ustawiać wariant Static.

### 2026-12-15 · Pełzacze v7c we Framerze (ED robocze i ED Official) - 🟢
Piotr: „jest dobrze, podmień we Framerze”. Plik `location-pelz-v7-map-hatch.webp` (3720 × 1944) wgrany jako `b9IQrDsFZuOcjLcmSMdsp3DzXY.webp`. **ED robocze:** warstwa `MEAXbgXa5` we wszystkich 8 wariantach (poprzednio `DMKJhpPHdaeHE1VTV4JJ4Luo41c` - rysunek piórkiem v4); wymiary 186 % / 93 % bez zmian. **ED Official:** warstwa `J0UKK4bEs` w map frame `R9mXNEqJ8`, 4 warianty (poprzednio `2NppDRUUpYUp9fcIvXkC38bQbB4` - „4 pelza” 3230 × 1930); wymiary wróciły z 162,9 % / 81,45 % na **186 % / 93 %**, bo nowy plik jest szerszy (prostokąt warstwy x = 0, 1484 × 775,5 przy ramce 798 px). Alt: „Hand-drawn ink illustration of the Pełzacze site in Zawoja: mountain ridge, wooded hill, meadow with a road and shrubs”. Bez publikacji; cofnięcie w historii wersji Framera.

### 2026-12-15 · Pełzacze v7c - jaśniejsze drzewa za wzgórzem - 🟡
Prośba Piotra: „ciemne drzewa za tym wzgórzem trochę jaśniej”. `pelz_lighten.py` (siła 0,32) rozjaśnia gęste ciemne kępy na zboczu nad zalesionym wzgórzem i na lewo od niego; cienkie kreski i obrysy zostają ciemne, wzgórze bez zmian. Nadpisuje `content/mapy/testy/location-pelz-v7-map-hatch.webp`. Framer bez zmian.

### 2026-12-15 · Pełzacze v7b - las w kresce reszty rysunku - 🟡
Uwaga Piotra do v7 (korony z kratką): „za bardzo odróżnia się stylem od reszty obrazka”. Próby z osobnymi koronami (kratka, szare korony z obrysem) wyglądały jak bruk/łuski. Nowa wersja `pelz_forest.py`: układ jasnych i ciemnych miejsc z oryginału, wygładzony (bez kwadratów z JPG), brzegi plam falują wokół drobnych koron, plamy obrysowane ciemną falistą kreską i wypełnione szarością/tuszem - jak liście na zboczu po lewej. Nadpisuje plik `content/mapy/testy/location-pelz-v7-map-hatch.webp`. Framer bez zmian.

### 2026-12-15 · Pełzacze v7 - wzgórze z koron drzew zamiast plam - 🟡
Uwaga Piotra do v6: zalesione wzgórze „za bardzo w postaci plam, powinno być bardziej szczegółowo rozrysowane”. `pelz_forest.py` (na wyniku v6) zastępuje plamy wewnątrz obrysu wzgórza rysunkiem ~900 pojedynczych koron: górna krawędź korony obrysowana, cień z prawej-dołu szrafowany (w ciemnych partiach krzyżowo), przerwy między koronami ciemne, polanki jasne. Układ jasnych i ciemnych miejsc wzięty z oryginału; średnia jasność wzgórza jak w v6 (154 vs 150), czyli nie jaśniej. Plik: `content/mapy/testy/location-pelz-v7-map-hatch.webp`. Framer bez zmian (tylko podgląd).

### 2026-12-15 · Pełzacze v6 - szczegółowiej i ciemniej - 🟡
Uwaga Piotra do v5: „bardziej szczegółowo i dokładnie, nie jaśniej - obrazki we Framerze też są ciemne”. W `pelz_restyle.py` (v5 zostaje jako `pelz_restyle_v5.py` w scratchpadzie) cały rysunek zostaje bez wycinania faktury, kreska ciemna (czerń ~40, jak tusz), do wyniku AI domieszane delikatne kreski z oryginału (min z 70 % oryginału), prawie bez rozmycia (0,35); szraf '\' co ~6 px i płaska szarość cieni dokładane tylko w jasnych przerwach zacienionych kształtów. Plik: `content/mapy/testy/location-pelz-v6-map-hatch.webp`. Framer bez zmian.

### 2026-12-15 · /prace Locations: Pełzacze - nowy rysunek przerobiony na kreskowanie pozostałych map - 🟡
Piotr przysłał drugi rysunek Pełzaczy (`content/mapy/zrodla/pelz-rysunek-2-oryginal.jpg`, 2000 × 1195) z prośbą o dopasowanie stylu kreskowania; wybrał: jak Herd / Słoneczny / Kłos, na razie tylko podgląd. Kadr przycięty do 1,914 (wiersze 128-1173, bez bladej sygnatury i znaku z lewej), powiększony Real-ESRGAN x4plus do 3720 × 1944, potem `pelz_restyle.py`: szare linie (obrysy ~130, faktura ~170), w zakreskowanych kształtach zamiast gęstej faktury ukośny szraf '\' co ~6,5 px, najciemniejsze cienie płaska jasna szarość, blady szraf terenu, papier i zanik krawędzi jak w v3 (prawa krawędź tylko ostatnie 380 px). Plik: `content/mapy/testy/location-pelz-v5-map-hatch.webp`. **Framer bez zmian** - czeka na decyzję (obecnie we Framerze rysunek piórkiem v4).

### 2026-12-15 · ED Official `/projects`: pinezki od nowa - pinezka 1 (Herd) - ✅ do sprawdzenia w Preview
Ustalenia Piotra: pinezka ma delikatnie spadać z góry, od opacity 0 do 100, bez odbicia; na wszystkich breakpointach; znaczniki pomocnicze OK. **Pinezka 1 niezależnie od reszty:** ma się pojawić, gdy mapa przy scrollu zatrzyma się na sticky. Sticky `xvrSBsd1Q` (top 0) staje, gdy górna krawędź sekcji Locations `sB2PiVwIF` dojdzie do góry ekranu.
Zrobione: wariant **Start** `lUwdp6Vsq` (kopia Variant 1, pinezka Herd opacity 0, translateY -40 px) jest domyślnym wariantem instancji `sfWs_OIYt` (D/T/P); w Scroll variant na początku listy dodane **sekcja Locations (`#locations-start`) → Variant 1**. Pinezka Herd `mKOdqZRCM`: transition tween 0,6 s, ease-out (0, 0, 0,2, 1), bez opóźnienia. Reszta listy Piotra bez zmian (zawiera zdublowany wpis #tile4 - do decyzji). **Poprawka (Piotr: pinezka już stoi, gdy dojeżdża się do mapy):** Framer pokazuje wariant pierwszej pozycji listy także zanim jej cel dojdzie do góry ekranu, więc Start nigdy się nie pokazywał. Na początek listy dodane **Intro-section `S26bLNKJM` (`#projects-intro`) → Start** - od góry strony do sekcji Locations mapa jest w Start, a Locations → Variant 1 zrzuca pinezkę. Zasada: wariant „przed” musi mieć własną, wcześniejszą pozycję na liście. **Poprawka 2 (Piotr: pinezka pojawia się w złym miejscu i bez ruchu w dół):** w Variant 1 pinezka miała translateY puste (brak wartości), a w Start -40 px - Framer nie animował przesunięcia do „pustej” wartości i pinezka zostawała 40 px wyżej. Ustawione jawnie **translateY 0 px** w Variant 1. Zasada: przy animacji między wariantami obie strony muszą mieć wpisaną wartość. **Poprawka 3 (Piotr: dalej bez ruchu):** przesunięcie (translateY) najwyraźniej nie jest animowane przy zmianie wariantu. Teraz w Start pinezka jest podniesiona **pozycją**: centerAnchorY **49,9 %** zamiast 55,06 % (~40 px wyżej), translateY 0 w obu wariantach - zmianę pozycji Framer animuje przejściem wariantu. Nie sprawdzone na żywo (strona nieopublikowana, Preview niedostępny z API).
Jak działa Scroll variant („Section in view”, Viewport: góra): przełącza wariant, gdy wskazana ramka zaczyna zakrywać górną krawędź ekranu = poprzednia ramka zjeżdża za górę (ramki kafelków stykają się). Kafelek jest wtedy ~600 px pod górą ekranu (padding ramek tile2-4).
Próba bez wariantu (appear pinezki z celem „scroll target” przez zmienną komponentu typu scroll section) odrzucona - instancja nie przyjęła wartości zmiennej przez API.
Pinezki 2-4: czekają na odpowiedzi (linia 20% od dołu = 80% od góry? przenieść zmianę obrazka na tę linię? znikanie przy scrollu w górę?).

### 2026-12-15 · ED Official `/projects`: animacja opadania pinezek USUNIĘTA - do zrobienia od nowa
Piotr: „Efekt animacji pinezek trzeba zrobić od początku - usuń go na początku”. Cofnięte wszystko z wpisu niżej: wariant Start usunięty, instancje map frame (D/T/P) znów startują od Variant 1, Scroll Variant znów tylko tile1-4 → Variant 1-4, sekcja `sB2PiVwIF` bez elementId / scroll target, pinezki we wszystkich wariantach opacity 1 bez przesunięcia, transition jak wcześniej (tween 0,3 s). **Zostaje:** appear „layer in view” na map frame i procentowe przypięcie pinezek. Nowej animacji nie robić, dopóki Piotr nie opisze, jak ma wyglądać. Wpis niżej zostaje jako historia (wnioski: pierwszy cel Scroll Variant nie przełącza wariantu).

### 2026-12-15 · ED Official `/projects`: animacja opadania pinezek - ❌ cofnięta (wpis wyżej)
Prośba Piotra: każda pinezka ma opadać osobno, bez dokładania wielu elementów; pierwsza w momencie, gdy pierwszy kafelek jest już trochę widoczny, pozostałe z lekkim opóźnieniem po pokazaniu się mapy. Rozwiązanie wyłącznie stanami wariantów (zero nowych warstw):
- w każdym wariancie pinezka aktywnej mapy ma opacity 1 / translateY 0, pozostałe opacity 0 / **translateY -40 px** (podniesione);
- wszystkie 4 pinezki mają własny transition: **spring 0,6 s, bounce 0,35, delay 0,6 s** (mapa przenika się springiem 0,8 s z delay 0,2 s, więc pinezka spada chwilę po pokazaniu się obrazka);
- nowy wariant **Start** `Y_vX7uHDl` (kopia Variant 1 = mapa Herd, ale pinezka Herd podniesiona/ukryta) jest domyślnym wariantem instancji `sfWs_OIYt` na Desktop, Tablet i Phone. Scroll Variant bez zmian: gdy cel tile1 (padding górny 600) minie górę ekranu, mapa przechodzi Start → Variant 1 i pinezka Herd opada - wtedy kafelek Herd jest już częściowo widoczny.
Strojenie: wysokość opadania = translateY pinezek (-40 px), tempo/opóźnienie = transition pinezek.
**Poprawka po nagraniu Piotra (2026-12-15):** pierwsza pinezka spadała dopiero przy wjeździe kafelka 2, a zaraz po niej druga. Z klatek nagrania: przejście Start → Variant 1 w ogóle się nie odpaliło - Framer nie przełącza wariantu dla pierwszej sekcji listy Scroll Variant (traktuje ją jako stan startowy). Poprawka: na początku listy dodana sekcja `sB2PiVwIF` (sekcja Locations, nadane elementId `locations-start` + scroll target) → wariant Start; dopiero potem tile1 → Variant 1 itd. (Desktop, Tablet, Phone). Pinezka Herd ma krótsze opóźnienie (delay **0,2 s**), bo jej mapa jest już widoczna; pozostałe zostają na 0,6 s. Do sprawdzenia w Preview.
**Appear mapy (prośba Piotra, 2026-12-15):** instancja map frame `sfWs_OIYt` ma Appear „layer in view” (próg 0,3, bez replay): wjeżdża z opacity 0 i y +40 px, tween 0,8 s. Appear i spadanie pinezki to osobne mechanizmy Framera (appear nie może przełączyć wariantu), więc pinezka Herd dalej spada od celu tile1 - kolejność: mapa się pojawia → po chwili scrolla, gdy kafelek Herd wjeżdża, spada pinezka.

### 2026-12-15 · ED Official `/projects`: pinezki przypięte procentowo (nie w px) - ✅
Piotr zauważył, że na realnym podglądzie pinezka Herd nie stoi tam, gdzie powinna (górna polana w kształcie łzy pod drogą). Przyczyna: pinezka miała stałą pozycję w px (left 386), a warstwa mapy skaluje się procentowo z szerokością ekranu, więc na innych szerokościach pinezka „odjeżdżała” od rysunku. Poprawka we wszystkich 4 pinezkach (`mKOdqZRCM`, `LaV5DKJaj`, `rLVHG2MJR`, `Z3e7CfwP6`) i ich replikach: ramka pinezki ma **height 0, width 25, centerAnchorX 29,73 %, centerAnchorY 55,06 %** warstwy (= czubek pinezki w punkcie rysunku 386,5 × 427 px przy warstwie 1300 × 775,5), a SVG w środku jest przypięte **bottom 0, centerAnchorX 50 %** - czubek zawsze trafia w ten sam punkt rysunku, niezależnie od rozmiaru mapy. Sprawdzone na Desktop i Tablet. Przesunięcie pinezki = zmień tylko centerAnchorX / centerAnchorY (w %).

### 2026-12-14 · ED Official `/projects`: pinezka na każdej mapie - ✅
Na prośbę Piotra każda warstwa mapy w **map frame** `R9mXNEqJ8` ma pinezkę w tym samym miejscu co Herd (left 386 px, ten sam rozmiar 25 × 34 i animacja; warstwy mają identyczne wymiary, więc pozycja jest ta sama): Herd `mKOdqZRCM` (przemianowana z „pin: Pełzacze” na „pin: Herd”), Słoneczny Stwór `LaV5DKJaj`, Kłos `rLVHG2MJR`, Pełzacze `Z3e7CfwP6`. Pinezki są dziećmi warstw, więc pojawiają się i znikają razem z mapą.

### 2026-12-14 · ED Official `/projects`: nowa rycina Pełzacze - ✅
Na prośbę Piotra warstwa „4 Pełzacze” `J0UKK4bEs` w **map frame** `R9mXNEqJ8` dostała nowy rysunek (3230 × 1930, webp q85, 1,3 MB; asset `oJV7svMlidYeDUyBa8nYtrQXvhM`) zamiast rysunku piórkiem 3720 px (`DMKJhpPHdaeHE1VTV4JJ4Luo41c`) - we wszystkich 4 wariantach. Nowy plik ma te same proporcje co pozostałe mapy, więc warstwa dostała ich wymiary: width **162,9 %**, centerAnchorX **81,45 %** (wcześniej 186 % / 93 %), w primary i we wszystkich replikach (wariant 4 miał własne nadpisanie pozycji). Teraz wszystkie 4 warstwy mają identyczny rozmiar i położenie. **Zmiana tego samego wieczoru:** Piotr wybrał jednak inny rysunek („4 pelza”, 3230 × 1930, webp q85, 1,5 MB; asset `2NppDRUUpYUp9fcIvXkC38bQbB4`) - podmieniony we wszystkich 4 wariantach, `oJV7svMlidYeDUyBa8nYtrQXvhM` usunięty z warstw.

### 2026-12-14 · ED Official `/projects`: nowa rycina Herd („1 stado”) - ✅
Na prośbę Piotra warstwa „1 Herd” `S2VlwTTIX` w **map frame** `R9mXNEqJ8` dostała kolejny rysunek „1 stado” (3230 × 1930, webp q85, 2,7 MB; asset `9OLBS7tTMFde7Cf7Xw1kmq3o5QU`) zamiast herd3 (`H3OrOaJTd7ReebEzUriCnqeiZOg`) - we wszystkich 4 wariantach; stary asset nie występuje już w projekcie. Wymiary warstwy, alt-text i pinezka (left 386, wypada na polanie) bez zmian.

### 2026-12-14 · ED Official `/projects`: nowa rycina Kłos - ✅
Na prośbę Piotra warstwa „3 Kłos” `mjOuugfHX` w komponencie **map frame** `R9mXNEqJ8` dostała nowy rysunek (3230 × 1930, webp q85, 2,2 MB; asset `Oagm9sWrV0zyh2fBIPNyz7quBww`) - we wszystkich 4 wariantach; stary asset `hLH4LjVqI8o2A0arZSOIxwa5bs` nie występuje już w projekcie. Wymiary warstwy i alt-text bez zmian.

### 2026-12-14 · ED Official `/projects`: nowa rycina Słoneczny Stwór - ✅
Na prośbę Piotra warstwa „2 Słoneczny Stwór” `pKef2m0UT` w komponencie **map frame** `R9mXNEqJ8` dostała nowy rysunek (3230 × 1930, webp q85, 2,5 MB; asset `ManWzAxLyxAqfCnLY9AFjfR4Psw`) - we wszystkich 4 wariantach (primary + repliki `de3w75rSp…`, `cl6EQHV9i…`, `OGy6dXwMU…`), stary asset `15EcHZiN2gtWFHzbkGM4vX2x9nc` nie występuje już w projekcie. Wymiary warstwy i alt-text bez zmian.

### 2026-12-14 · ED Official `/projects`: nowa rycina Herd (herd3) - ✅
Na prośbę Piotra w komponencie **map frame** `R9mXNEqJ8`, Variant 1, warstwa „1 Herd” `S2VlwTTIX` dostała nowy fill: rysunek z ciemnymi liniami **herd3** (2745 × 1623, webp q85, 1,56 MB; asset `H3OrOaJTd7ReebEzUriCnqeiZOg`, oryginał PNG 4,9 MB od Piotra). Wymiary warstwy (162,9 % × 150 %), alt-text i pinezka `mKOdqZRCM` (left 386) bez zmian - pinezka wypada na polanie przy drodze. Pozostałe warianty i Scroll Variant (tile1-4 → Variant 1-4) bez zmian, sprawdzone screenshotami. Poprzedni fill Herd: `iAGLP2Ww03RTQRTe1gaot4xfZA`. **Poprawka (tego samego dnia):** warianty 2-4 miały własny (nadpisany) fill warstwy Herd, więc przy przejściu na mapę 2 przez chwilę migała stara rycina - fill podmieniony też w `de3w75rSpS2VlwTTIX`, `cl6EQHV9iS2VlwTTIX`, `OGy6dXwMUS2VlwTTIX`. **Zasada:** przy podmianie ryciny w map frame zmieniaj fill tej warstwy we wszystkich 4 wariantach (repliki mają nadpisania). Wgranie wymagało dostępu do `mcp.framer.com` w sieci środowiska (wcześniej zablokowane).

### 2026-12-14 · ED Official `/projects`: nowe mapy Locations przeniesione z ED robocze - ✅
Piotr zauważył, że w Framerze (ED Official) nie ma nowych map - wszystkie poszerzenia szły tylko do ED robocze. W ED Official komponent **map frame** `R9mXNEqJ8` (4 warianty: `pojk_CzV9`, `de3w75rSp`, `cl6EQHV9i`, `OGy6dXwMU`; w każdym 4 warstwy przełączane opacity, pinezka `mKOdqZRCM` w warstwie Herd, left 386 px) dostał te same pliki co ED robocze: Herd `S2VlwTTIX`, Słoneczny `pKef2m0UT`, Kłos `mjOuugfHX` - 3258 px, width **162,9 %**, centerAnchorX **81,45 %**; Pełzacze `J0UKK4bEs` - rysunek piórkiem 3720 px, width **186 %**, centerAnchorX **93 %**; height 150 % bez zmian. Lewa krawędź zostaje na 0, więc pinezka nie przesunęła się. ID assetów w Official są inne niż w robocze (kopie): Herd `iAGLP2Ww03RTQRTe1gaot4xfZA`, Słoneczny `15EcHZiN2gtWFHzbkGM4vX2x9nc`, Kłos `hLH4LjVqI8o2A0arZSOIxwa5bs`, Pełzacze `DMKJhpPHdaeHE1VTV4JJ4Luo41c`. Poprzednie (2600 px, width 130 %): Herd `HiosuW3qcfkPGJKfTASpbgEDvM`, Słoneczny `xE418wsb7UJoOJ8FlOnwyU0gQJA`, Kłos `sterTmvyFcWX9fH25J49z5vJrk`, Pełzacze `BZsuPF51ZLgMKyAtzpdXlROekE`.

### 2026-12-13 · /prace Locations: Pełzacze - nowa mapa z rysunku piórkiem - ✅
Prośba Piotra: dać jego rysunek piórkiem (1408 × 735, ten sam kadr co mapa) jako nową mapę Pełzaczy, w wyższej rozdzielczości, wyglądającą tak samo; poprzedniej nie kasować. Powiększenie: Real-ESRGAN x4plus (`pelz_upscale.py`), zmieszane z oryginałem (minimum z 70 % oryginału), żeby zostały drobne szrafy; poziomy, biel → przezroczystość. Wynik 3720 × 1944 = rozmiar v3, więc warstwa `MEAXbgXa5` (186 % / 93 %) i pinezka 26,88 % bez zmian. Fill we wszystkich 8 wariantach: `DMKJhpPHdaeHE1VTV4JJ4Luo41c.webp`. Poprzednia mapa zostaje: `content/mapy/location-pelz-v3-map-extended.webp`, we Framerze `YjqAlW2O6dxUIbwQZr52w0ijhk.webp`. Wcześniejszy test liniowy (`testy/pelz-liniowy-test.png`) nieużyty.

### 2026-12-13 · ED Official `/projects`: nagłówek intro „Forms Shaped by Landscape and Nature” - ✅
Decyzja Piotra: z nagłówka strony Projects (`kmO2Y0n7v`) usunięte słowo „Timeless” - było „Timeless Forms Shaped by Landscape and Nature”. Rozważane też „Objects Shaped…”, ostatecznie samo „Forms”. Tekst występował tylko w tym jednym miejscu (Tablet/Phone dziedziczą; w CMS i SEO go nie było).

### 2026-12-13 · /prace Locations v3: Słoneczny Stwór - linia horyzontu z wymyślonymi budynkami - ✅
Prośba Piotra: dopracować linię horyzontu na prawo od miasta („możesz wymyślać”). W `slon_photo_compose.py` (po łączeniu, przed upraszczaniem): cienka linia horyzontu od narysowanej (y ~442) do budynków ze zdjęcia (x 1690-2290, wygasa dalej), a na niej grupy po 2-6 niskich budynków w stylu miasta z rysunku - zaokrąglone górne rogi, ciemna prawa i górna krawędź, jasna lewa, delikatny pionowy szraf po stronie cienia, lekko „ręcznie” falujący kontur; co któryś wyższa wieża, w prawo niżej i rzadziej, między grupami płaski horyzont. Budynki są wymyślone (nie z danych).

### 2026-12-13 · /prace Locations v3: Pełzacze - linia grzbietu jak na zdjęciu - ✅
Piotr pokazał na zestawieniu (`content/mapy/zrodla/pelz-google-maps-grzbiet.webp`; dopasowanie: płótno = (1349; 387,6) + 1,64 × px, korelacja 0,95), że górna linia szczytów ma od rysunku płynnie opadać w grzbiet ze zdjęcia, a potem przejść w drugie wzgórze. Wcześniej grzbiet zdjęcia był podniesiony do płaskiego grzbietu starego przedłużenia (y ~708). Teraz (`pelz_photo_compose.py`) zdjęcie zostaje bez zmian (grzbiet zgodny z zestawieniem co do ~1 px), a stare płótno na prawo od x 2050 jest zgięte w dół krzywą Hermite’a od narysowanego grzbietu (x 2050) do grzbietu zdjęcia (x 2333); zgięcie słabnie do zera 350 px pod grzbietem, więc łąki i drzewa zostają na miejscu.

### 2026-12-13 · /prace Locations v3: Pełzacze - poszerzone do prawej krawędzi zdjęcia (3720 px) - ✅
Uwaga Piotra: dodane było dużo mniej w prawo, niż było na zdjęciu. Zdjęcie sięga na płótnie do x ~3720, a obraz był ucięty na 3258 i zanikał już od 2500. Teraz obraz ma 3720 × 1944, zanik w prawo od 3060 do 3700, widać też drugie wzgórze po prawej. Framer: warstwa `MEAXbgXa5` width 186 %, centerAnchorX 93 %, pinezka `hfpEGIZpC` X 26,88 %, wszystkie 8 wariantów; kadr i pinezka bez zmian (sprawdzone screenem). Pozostałe trzy mapy zostają 3258 px.

### 2026-12-13 · /prace Locations v3: Słoneczny Stwór - wypełnione „dziury”; Kłos - prawa część z charakterem lewej - ✅
Prośba Piotra (screeny): w Słonecznym dwie puste plamy, w Kłosie prawa część wyglądała jak inny rodzaj krajobrazu.
- **Słoneczny** (`slon_photo_compose.py`, przed łączeniem): (1) dalszy las na prawo od miasta (x 1690-2400, y 448-640) dostał fakturę pasa tuż obok miasta (x 1310-1690), dwie przesunięte kopie bez lustrzanej osi, nałożone „ciemniejsze wygrywa”, lekko rozjaśnione; (2) pusta łąka (x ~1500-2300, y ~1180-1650): szraf „\\” co 4,4 px jak na łące po lewej (zmierzony) + 9 drzew skopiowanych z lewej łąki (odbicia, skala wg głębi, min. 150 px odstępu).
- **Kłos** (`klos_photo.py`, `klos_photo_compose.py`): pola po prawej mają szraf „\\” co 3,4 px jak lewe pola (zmierzony; wcześniej białe z pionowymi kreskami), kępy mają teksturę żywopłotów z rysunku (dalsze rzędy z y 525-565, przedni pas z y 730-820, kafelkowanie z innym przesunięciem dla każdej kępy) zamiast płaskiego szarego wypełnienia; upraszczanie w prawo częściowo przez rozmycie zamiast „closing”, żeby szraf pól nie znikał, tylko łagodnie bladł.

### 2026-12-13 · /prace Locations v3: Pełzacze poszerzone w prawo na podstawie zdjęcia z Google Maps - ✅
Prośba Piotra: rozszerzyć obraz gór o zdjęcie dołożone obok rysunku (zestawienie w `content/mapy/zrodla/pelz-google-maps-zestawienie.webp`; dopasowanie: płótno = (807; 417) + 1,54 × px, korelacja 0,92). Styl Pełzaczy (`pelz_photo.py`): las = drobne białe komórki z szarym obrysem na szarym tle (ok. 6,5 px przy grzbiecie, większe z przodu), najciemniejszy las = ciemne plamy; łąki białe z pojedynczymi koronami (obrys + szary cień); grzbiet = cienka podwójna linia; podpis „Image © Airbus” usunięty (inpaint). Łączenie (`pelz_photo_compose.py`): grzbiet ze zdjęcia był ok. 30 px niżej niż narysowany, więc nowa część jest przy cięciu podniesiona (korekta zanika do x 2750); cięcie w x 2290-2450 z nieregularnym przenikaniem tekstur; ton lasu przy cięciu dopasowany do starego (zanika na 600 px); wewnętrzna linia grzbietu z rysunku przedłużona i wygaszona; niżej łąka z rysunku wchodzi w nowy las nieregularnymi językami z obrysem (zamiast pionowej krawędzi). Szerokość 3258 jak pozostałe (warstwa `MEAXbgXa5` width 162,9 %, centerAnchorX 81,45 %, pinezka `hfpEGIZpC` X 30,69 %, wszystkie 8 wariantów). Białe plamy w lewym górnym rogu grzbietu są w obrazie od wcześniej (bez zmian).

### 2026-12-13 · /prace Locations v3: Herd - prawa część lżejsza, „niedorysowana” - ✅
Prośba Piotra: w prawej (dalszej) części mniej detalu, mniej kresek, jaśniej - jak zasada, że dalszych planów nie opracowuje się tak dokładnie. `herd_sketchout.py` (po `herd_photo_compose.py`): od x 2000 do 2700 rosnąco (mocniej wyżej, czyli dalej) losowo wypadają całe kreski, cienkie linie są upraszczane, szare wypełnienia i całość rozjaśnione. Pierwsza próba (nieregularne „wymazane” plamy) wyglądała jak rozmyte chmury - odrzucona. Potem (prośba Piotra, screen środkowej górnej części x 1280-2490) druga, łagodna strefa: x 1250-2000, tylko górna (dalsza) część do y ~1250 - przerzedzone cienkie szrafy i drobne kreski, część kresek wypada; drogi i główne kształty zostają.

### 2026-12-13 · /prace Locations v3: Kłos - łagodniejsze łączenie w dolnej części - ✅
Prośba Piotra: widać jeszcze linię łączenia starego z nowym (dolny pas lasu). W `klos_photo_compose.py` poniżej y ~840 zamiast ostrego cięcia faktura starego rysunku zanika w nowy teren nieregularnymi plamami na ok. 200 px (kończy się przed x 2580, bo tam kończy się stare płótno). Górne pasy bez zmian.

### 2026-12-13 · /prace Locations v3: Słoneczny Stwór poszerzony w prawo i w dół na podstawie zdjęcia z Google Maps - ✅
Prośba Piotra: rozszerzyć mapę Słonecznego o kolorową część dołożoną obok i pod rysunkiem (zestawienie w `content/mapy/zrodla/slon-google-maps-zestawienie.webp`; dopasowanie: płótno = (812; 267,2) + 1,464 × px, czyste zdjęcie na prawo od x ~2200 i pod oryginałem). Ta sama metoda co w Herdzie i Kłosie, styl Słonecznego (`slon_photo.py`): rzeka = delikatne faliste poziome linie co 10 px (jak w oryginale), łąki = drobny szraf „\\” (3,5 px), drzewa = białe korony z cienkim obrysem (w dalszym planie jaśniejszym), ciemne plamy = szraf „/”, miasto na horyzoncie = same kontury. Łączenie (`slon_photo_compose.py`): z prawej cięcie w x 2215-2380, od dołu w y 1650-1760 (po lewej od x ~1420 dół bez zmian), oba falujące; niebo z oryginalnego pasa. Szerokość 3258 jak Herd i Kłos (warstwa `ODIugjGRo` width 162,9 %, centerAnchorX 81,45 %, pinezka `hDImHvpuL` X 30,69 %, wszystkie 8 wariantów). Upraszczanie w prawo od x 2100, zanik w prawo od 2500 do 3220. Dolny pas ze zdjęcia leży głównie w strefie zaniku, więc na stronie widać go słabo. Uwaga o licencji zdjęcia Google Maps jak przy Herdzie.

### 2026-12-13 · /prace Locations v3: Kłos poszerzony w prawo na podstawie zdjęcia z Google Maps - ✅
Prośba Piotra: kontynuacja mapy Kłos po prawej, na podstawie zdjęcia wklejonego obok rysunku (zestawienie w `content/mapy/zrodla/klos-google-maps-zestawienie.webp`; dopasowanie: płótno = (1007; 249,8) + 1,34 × px, czyste zdjęcie od x ~2213). Ta sama metoda co w Herdzie, styl Kłosa (`klos_photo.py`): kępy krzewów i drzew = obrysowane grupy małych koron z pionowym szrafem w cieniu (5,5 px), łąki jasne z delikatnymi pionowymi kreskami (4,75 px) i kropkami, pola przy horyzoncie w poziome linie (11 px); przyciski Google Maps usunięte (inpaint). Łączenie (`klos_photo_compose.py`): cięcie w x 2265-2420 (tam zdjęcie jest już czyste), falujące jak skraj lasu; kępy z rysunku dochodzące do cięcia dostają obrys jako zakończenie. Szerokość 3258 jak Herd (te same ustawienia warstwy i pinezki). Stopniowe upraszczanie w prawo od x 2050 do 3258, zanik w prawo od 2500 do 3220.

### 2026-12-13 · /prace Locations v3: Herd poszerzony w prawo na podstawie zdjęcia z Google Maps - ✅
Prośba Piotra: dodać więcej z prawej strony na podstawie zdjęcia (widok z Google Maps, zapisany w `content/mapy/zrodla/herd-google-maps-widok.webp`), tak żeby łączenie nie było widoczne. Rysunek Herd jest kalką tego samego widoku (zdjęcie dopasowane do płótna: (636,6; 257) + 1,3133 × px). Prawa część zdjęcia przerobiona filtrem na kreskę w stylu oryginału (`herd_photo2.py`: plamy z mean-shift, kontury, szrafy zmierzone z oryginału - pionowe co 5,3 px przy horyzoncie, „/” co 3,75 px w środku, „\\” co 5,6 px w pierwszym planie; zieleń biała, cienie szrafowane; rozmyte fragmenty lasu jako zachodzące korony). Łączenie (`herd_photo_compose.py`): ścieżka najmniejszej różnicy w x 1960-2230, w górnej części szerokie, nieregularne przejście; białe korony z rysunku zostają w całości, więc granica idzie po ich obrysach; odcinek drogi spod korony bez zmian. Obraz szerszy: 3258 × 1944 (wcześniej 2600), bo w starym wymiarze nowa część znikała w zanikaniu. Framer: warstwa width 162,9 %, centerAnchorX 81,45 %, pinezka X 30,69 %, wszystkie 8 wariantów; tablet i telefon (stara sekcja) bez zmian. Stopniowe rozjaśnianie w prawo i jaśniejszy górny róg przeniesione na nową szerokość. Uwaga: to praca na zdjęciu z Google Maps - przy publicznej stronie warto mieć pewność co do licencji.

### 2026-12-12 · ED Official: tablica Fonty bez stylów tekstowych - ✅
- Prośba Piotra: na design page Fonty nie używać żadnych stylów tekstowych. 70 tekstów tablicy `I5wfzkoxQ` odłączonych od presetów,
  z tymi samymi wartościami wpisanymi ręcznie (próbki w rozmiarze Desktop; Footer CAPI Active z podkreśleniem jak w presecie).
- Koszt: próbki nie aktualizują się już same po zmianie presetu - trzeba je poprawiać ręcznie.
- Etykiety Heading 1 / 2 / 3 na tablicy (15 px, 500, czerwone) były już ustawione ręcznie przez Piotra - nie ruszane.

### 2026-12-12 · ED Official: ABC Diatype Trial → Instrument Sans - ✅
- Prośba Piotra. 5 presetów (Heading 2, Heading 3, Caption, Footer CAPI, Footer CAPI Active, z breakpointami) i 7 tekstów z fontem ustawionym
  ręcznie (numery 01-04 w Practice na Home, „Reach out” w Footer Bar, etykieta w Intro Subtext, tytuł w work-image-reveal) mają Instrument Sans.
- Wagi 300 → 400 (Instrument Sans zaczyna się od 400): Caption, Footer CAPI, etykieta Intro Subtext; 400 bez zmian. Rozmiary, interlinie, odstępy bez zmian.
- Tak samo jak w ED robocze 2026-12-09. **ED Official nie używa już żadnego fontu Trial.** Tablica Fonty `I5wfzkoxQ` zaktualizowana.

### 2026-12-12 · ED Official: ABC Arizona Mix Condensed → Instrument Serif - ✅
- Prośba Piotra. Presety Body 1 `XPPeAIioJ` i Body 2 `Q3bQosXBo` (z breakpointami) mają Instrument Serif 400 zamiast ABC Arizona 300
  (Instrument Serif ma tylko 400 i italic); rozmiary, interlinie i odstępy bez zmian. Innych tekstów z Arizoną nie było.
- Tak samo jak w ED robocze 2026-12-09. Znika licencja Trial dla Arizony; zostaje ABC Diatype Trial.
- Tablica Fonty `I5wfzkoxQ`: usunięta karta Arizony, opisy Body 1 / Body 2 i karta Instrument Serif zaktualizowane.

### 2026-12-12 · ED Official: tablica typografii na design page „Fonty” - ✅
- Prośba Piotra: mały design system fontów stosowanych w projekcie. Ramka `I5wfzkoxQ` na design page Fonty `hGGeRWpBi` (szczegóły w design-system.md).
- Próbki używają samych presetów, więc tablica nie rozjedzie się z presetami; opisy (rozmiary, miejsca użycia) są tekstem - do odświeżenia po zmianach.

### 2026-12-12 · ED Official: 2 presety bez nazwy zdjęte z listy Assets - ✅
- Prośba Piotra: usunąć presety bez nazwy `DRIPPfta_` (92 px) i `Cw3wzWJqd` (56 px), nieużywane.
- To osierocone breakpointy presetu `IEICTtYkw`, którego już nie ma. Framer nie pozwala usunąć breakpointu osobno (tylko przez preset główny),
  więc usunięte zostały ich wpisy z panelu Assets; same węzły zostają w danych projektu, niewidoczne i nieużywane.

### 2026-12-12 · ED Official: przeniesione fonty do folderu „fonty robocze” - ✅
- Prośba Piotra: presety tekstu przeniesione z robocze idą tymczasowo do folderu **fonty robocze** (Assets → Text Styles, `cMbWcaX_C`, folder założył Piotr).
- Przeniesiony tam **Works List Title** `B1A7GIm58`. Przy okazji 3 komponenty z robocze trafiły do nowego folderu Components → **Projects** `NXOT5LX6e`.

### 2026-12-12 · ED Official: lista prac z robocze na stronie Projects - ✅
- Prośba Piotra: sekcja „projects list” z ED robocze (Works, wersja Desktop Large) w miejsce stacka „next section” `JKqjfxS79` na `/projects`.
- Wybór Piotra: **pełne przeniesienie** - kolekcja Works (27 prac, 53 zdjęcia z alt-tekstami, referencje Previous / Next), 3 komponenty
  (work-image-reveal, bar-line (switch), work-row curtain), przełącznik Grid / List z kreską sterowaną scrollem, 4 kolumny z paralaksą, widok listy.
- Fonty i kolory na systemie Official: Instrument Sans → ABC Diatype Trial; przełącznik Heading 2 `XuT79LtD0` (zamiast Heading 3 i
  „tytuły stron małe” z robocze - na każdym breakpoincie ten sam), podpisy Caption `LGS6bhelZ`, tag kategorii Heading 3 `DjDtRUwix`
  (prawie to samo co „Works List Tag”, więc bez duplikatu), nowy preset **Works List Title** `B1A7GIm58` (Instrument Serif 28 / 110%, Night, h3).
- Bez linków do stron prac - w Official nie ma `/prace/:slug` (do zrobienia, backlog).
- Phone: kolumny w siatce mają szerokość 100% zamiast 1fr (z 1fr zwężały się do kilku px) i nie mają paralaksy (jak w robocze).
- Zmiany poszły od razu do głównej wersji (plan bez branchy); cofnięcie w historii wersji Framera. Strona nieopublikowana.

### 2026-12-12 · ED Official: kreski równo z treścią (40 / 24 / 16) - ✅
- Prośba Piotra („wyrównaj”): kreski nie wystają już poza treść.
- navi-top `kXt1_NbzS`: `navi-line-wrap` `ErEdWOD9N` padding 24 → 0, rozpórki 1 px `bwOVhbEb2` / `YsaC8QhzR` po bokach kreski, gap podpięty
  pod nową zmienną liczbową **Line inset** `dw49snJXC` (domyślnie 23 = 24 px). Instancje w szablonie: Desktop 39, Tablet / Tablet landscape 23,
  Phone L / S 15. Zmienna paddingu się nie podpinała („Expected a variable resolving to number”), a rozpórki 0 px dają ostrzeżenie lintera - stąd 1 px.
- Home: bar-line w pasku „Explore projects” `D23WtL5gY` L/R 24 → **40 / 24 / 16**, w pasku „My Journey” `oOnsCDydb` Desktop 16 → **40** (T/P w stacku z paddingiem).
- Footer Bar `nF0tJCDj3`: bar-line `F52GXtHl6` 16 → **40** (Desktop), **24** (Tablet), 16 (Phone).

### 2026-12-12 · ED Official: boczne paddingi 40 / 24 / 16 na wszystkich stronach, w nawigacji i stopce - ✅
- Prośba Piotra, ma obowiązywać na każdej podstronie (zasada w `CLAUDE.md` projektu i `design-system.md`).
- Ustalenie: oficjalny projekt to **ED Official** `1pgu05VffCG4txkvvbcD` (dawne „Heavy Professionals”), robocze rzeczy w **ED robocze** `gMKkn1ektXgFZXROgJCy`.
- Szablon Navi-Footer `eXZyJj6ik`: navi-top `k71iw8WZV` Navi-main-padding Desktop 56 → **36** (treść 60 → 40), Tablet / Tablet landscape 24 → **20**
  (28 → 24), Phone L / S 16 → **12** (20 → 16); footer-top `ekyIQWupZ` i footer-bottom [B] `sjVIpcWj4` Desktop 60 → **40** (T/P już 24 / 16).
- Komponent Footer Bar `nF0tJCDj3`: text&icon `Xoz1LOJlD` warianty Desktop 60 → **40** (T/P już 24 / 16).
- Home `augiA20Il`: Hero `m7co9cwAL` Tablet 40 → **24**; bottom elements `jmG4wNrd5` (absolute) L/R 60 → **40 / 24 / 16**; Content-wrappery
  `C9Lm4Kt5r`, `L3ltpStgn` i About-wrapper `rcotfbjpO` Desktop 60 → **40**; Scroll runway `KWZ3Trn6Y` Desktop 32 → **40**, Tablet 32 → **24**.
- Projects `Fpug2BJ7t`: Intro-section `S26bLNKJM` Desktop 60 → **40**, Tablet / Phone 60 → **0** (ramka main daje 24 / 16; wcześniej sumowało się do 84 / 76).
- Bez zmian: wewnętrzne odstępy elementów (kreski wyrównane osobno, wpis wyżej). Plan bez branchy - zmiana od razu w głównej wersji, cofnięcie w historii wersji Framera.

### 2026-12-12 · /prace Locations v3: mapy także jako PNG bez strat - ✅
Prośba Piotra: mapy w najlepszej jakości, bez strat. W repo `content/mapy/png/` (4 pliki PNG z przezroczystością, opis w README tam). Skrypty puszczone jeszcze raz z zapisem PNG na każdym kroku; w Herdzie i Kłosie w dorysowanych prawych fragmentach wstawione piksele z zatwierdzonej wersji WebP, żeby wygląd był 1:1. Framer dalej używa WebP.

### 2026-12-12 · /prace Locations v3: Herd - jaśniejszy prawy górny róg - ✅
Prośba Piotra: w prawym górnym rogu za dużo detali i za ciemno. Dodatkowy krok `herd_corner.py` po `herd_road.py`: od x 1700 do 2300 (płynnie) i powyżej y ~820-1010 (wieś i pola nad linią białych koron) cienkie kreski znikają (domknięcie okrągłym elementem r 2 → 4, rozmycie), a ciemne plamy jaśnieją do 72 %. Korony i droga na dole bez zmian. Plik we Framerze `HiosuW3qcfkPGJKfTASpbgEDvM.webp`, wszystkie 8 wariantów.

### 2026-12-12 · /prace Locations v3: Pełzacze - górny pas zbocza opada dalej - ✅
- Piotr: górny pas zbocza za mało idzie w dół w stosunku do krawędzi zbocza pod nim (grzbiet za oryginałem prawie się wypłaszczał).
- Zrobione: od x 1994 pas ściągnięty w dół tak, że grzbiet trzyma nachylenie oryginału (0,125); przesunięcie pełne na grzbiecie, do 0 przy
  krawędzi zbocza pod spodem (ta bez zmian). Przy x 2350 grzbiet ok. 24 px niżej.

### 2026-12-12 · /prace Locations v3: Kłos - pasy tła po prawej mniej powtarzalne - ✅
- Piotr: fragment z rzędami drzew i pól po prawej (góra mapy) za bardzo powtarzalny - był złożony z jednego wycinka oryginału 300 px
  (kępy wracały co ok. 130 px). Teraz paski o różnej szerokości z różnych miejsc oryginału, szwy zszyte; rzędy kęp przerzedzone w prawo.
- Poprawka (Piotr: im dalej w prawo, tym trochę mniej drzew i detali): kępy w polach rzedną mocniej w prawo, a pasy tła i las od x ok. 1850
  coraz prostsze i jaśniejsze (jak rozjaśnienie w Herdzie).

### 2026-12-12 · /prace Locations v3: dorysowane pasy map zanikają wcześniej - ✅
- Piotr: na stronie za dużo widać dorobionych fragmentów - niech zanikają w ustalonych kierunkach trochę wcześniej (albo propozycja).
- Zrobione na 4 mapach (Herd, Słoneczny, Kłos, Pełzacze): zanik kosinusowy kończy się na 60 % szerokości dorysowanego pasa zamiast na krawędzi
  (góra i dół ok. 194 px z 324, prawo 360 px z 600); oryginalny kadr bez zmian. Porównanie przed / po pokazane Piotrowi.
- Alternatywa, gdyby to było za mało: zmniejszyć warstwy map we Framerze (dziś 130 % × 150 %) albo włączyć clip na ramce map frame `ygIO4y0ID`.

### 2026-12-12 · /prace Locations v3: Herd - droga pojawia się znowu za drzewami - ✅
- Piotr: droga po lewej, która chowa się za drzewami, ma po jakimś odcinku znów wyjść zza drzewa bardziej z prawej i biec dalej w prawo.
- Zrobione: dorysowany odcinek tej samej drogi (szerokość, obrys, szraf pod spodem jak w oryginale), ok. 150 px na prawo od miejsca, gdzie znika;
  wychodzi zza korony i chowa się za kolejną, przed koroną dalej od kamery. Próby z dorysowanymi małymi koronami na końcach odrzucone (wyglądały na doklejone).
- Poprawka (Piotr: pojawia się za szybko i wygląda, jakby była w koronach drzew, a nie na ziemi): droga wraca dopiero ok. 700 px dalej (x ok. 2110-2290,
  w dorysowanej części) i jest rysowana tylko w prześwitach między koronami - korony ją zasłaniają, nie leży na nich. Przesieki wycinane w koronach odrzucone
  (nie łączyły się z obrysami koron).
- Poprawka (Piotr: dalej wygląda, jakby szła na wysokości koron, i ma pojawiać się trochę wcześniej): poprzedni odcinek leżał w ukośnym pasie szrafu
  (promień światła na koronach). Teraz droga wraca w prawdziwym prześwicie do ziemi, otoczonym obrysami koron z góry i z dołu, niżej w kadrze
  (x ok. 1730-1880 zamiast 2110-2290), z cieniem pod koronami nad nią.
- Poprawka (Piotr: to nie wygląda jak naturalna kontynuacja, droga jest za bardzo w dół): odcinek przeniesiony dokładnie na przedłużenie linii drogi
  sprzed drzew (nachylenie 0,16), w prześwit na tej linii (x ok. 1690-1825); lewy koniec zamknięty łukiem krawędzi korony.
- Poprawka (Piotr: odcinek ma zaczynać się tam, gdzie się kończył, a na początku drzewo przy krawędzi drogi - droga wychodzi spod korony,
  widać dół pnia, żeby było jasne, że to poziom gruntu): droga od x ok. 1825 do 2060, wychodzi spod korony drzewa, którego pień stoi na bliższej
  krawędzi drogi; dalej biegnie w przesiece przez korony i chowa się pod kolejną. Pas drogi przeniesiony z oryginału wzdłuż jej linii (ten sam styl).
- Poprawka (Piotr: odcinek ok. 20 % dłuższy): widoczna droga ok. 1840-2090 zamiast 1840-2045 (za x 1900 powtórzone 48 px zwykłej drogi).
- Prawa strona (Piotr: mniej białych drzew, więcej zabudowy z góry, bez powielania układu drogi): pas z prawej był kopią sąsiedniego
  (powtarzał skrzyżowanie dróg). Teraz zabudowa z fragmentów oryginału bez dróg, sięga niżej (linia koron opada w prawo), korony dopiero pod nią.
- Piotr: delikatnie i stopniowo rozjaśnić ciemniejsze elementy im bardziej w prawo, przez zmniejszenie detali rysunku (fragment zabudowy
  po prawej). Zrobione: od x ok. 1850 coraz mniej cienkich kresek i jaśniejsze ciemne plamy, najmocniej przy prawej krawędzi.
- Piotr narysował granicę białych drzew (czerwona linia) i prosił, żeby drzewa naturalnie się na niej kończyły. Zrobione: zabudowa do tej linii,
  korony pod nią z nierównym obrysem (płaty wystają lekko nad linię), korony oryginału wystające ponad linię zastąpione zabudową;
  okrągła dorysowana korona na styku usunięta (linia przez nią przechodziła).
- Piotr: dopracować styk pod linią (rozmazany szraf, ciemna plama, urwane obrysy). Malowane proceduralnie korony wyglądały sztucznie
  (odrzucone), więc wstawione prawdziwe korony z oryginału z sąsiedniego pasa, z miękkim przejściem.

### 2026-12-12 · /prace Locations v3: Słoneczny Stwór - prawa strona bez lustra - ✅
- Piotr: w drugim zdjęciu nie robić lustrzanego odbicia prawej części, tylko naturalną kontynuację (lustro dawało „motyla” z dalszego brzegu i lasu).
- Zrobione: dalszy brzeg z lasem łagodnie opada dalej w prawo, bliski las idzie dalej po skosie w dół, rzeka między nimi się poszerza (perspektywa),
  łąka z drzewami pod lasem; fragmenty z prawej części oryginału przesuwane wzdłuż nachylenia brzegów (`slon_ext.py`). Dół bez zmian.
- Poprawka (Piotr: dół - powtórzone słupy i przesunięta droga z kopii dolnego pasa): dół jako przedłużenie w perspektywie - oryginał powiększony
  względem punktu zbiegu drogi, więc droga i nasyp z drzewami idą dalej w tym samym kierunku, a bliżej kamery stoi kolejna para słupów (większa);
  szraf i kontrast dopasowane do dołu oryginału (miękkie przejście).
- Poprawka (Piotr: kształty niepotrzebnie powielone w prawie tej samej formie - para słupów z kępami drzew): z powiększenia zostały tylko droga
  i nasyp z drzewami; las na lewo od nasypu i łąka na prawo od drogi poniżej łączenia dorysowane z fragmentów lasu / łąki bez słupów i bez drzew
  (linia słupów kończy się na krawędzi oryginału).

### 2026-12-11 · /prace Locations v3: Kłos - prawa strona bez powtórzonej rzeki - ✅
- Piotr: w trzecim zdjęciu (Kłos) nie robić lustrzanego odbicia rzeki po prawej (była tam kopia sąsiedniego pasa: druga rzeka z mierzeją).
- Zrobione: rzeka nie jest powtórzona; prawy brzeg ciągnie się dalej jako zalesiony ląd, linia brzegu od czubka przy krawędzi łagodnie w dół z zatokami,
  poniżej woda z liniami przedłużonymi z oryginału; pasy tła i las na horyzoncie przedłużone kawałkami tego samego pasa (bez rzeki), styki zszyte LaMa.
  Lewa i dolna część rozszerzenia bez zmian.
- Poprawka (Piotr: rzeka nie powinna nagle rozlewać się w prawo, prawy brzeg ma iść dalej w stronę kamery): linia prawego brzegu od czubka
  przy krawędzi biegnie w dół do dolnej krawędzi, lekko w prawo (perspektywa jak lewy brzeg); usunięta kopia czubka brzegu pływająca na wodzie.
- Poprawka (Piotr: „niepotrzebnie tu się rozszerza” - przy czubku brzeg skręcał w prawo i robił zatokę): brzeg prowadzony prosto dalej linią
  oryginalnego brzegu (od x ~1955, y ~1020), czubek przy krawędzi oryginału (ok. 40 × 270 px) zastąpiony dorysowanym lądem.
- Poprawka (Piotr: „tu jest przesunięcie i niedopracowanie” - dół był kopią dolnego pasa z rozmytym szwem, przesunięte drogi i brzeg):
  dół od nowa jako naturalne przedłużenie - łąka i las z fragmentów oryginału (quilting, bez powtórzonych zacienionych plam), lewy brzeg rzeki
  dalej w stronę kamery ze skarpą i linią brzegu, linie wody przedłużone; droga na łące (w oryginale urwana na krawędzi) dorysowana dalej, skręca łagodnie w dół.
- Poprawka (Piotr: „urwanie brzegu” na dole): pas lewego brzegu (skarpa, cienie drzew, krzewy, linia brzegu) przedłużony wzdłuż linii brzegu
  fragmentami tego samego pasa z oryginału (w układzie względem brzegu, ok. 15 % większy w stronę kamery, styki min-cut), bez urwania na krawędzi oryginału.
- Poprawka (Piotr: zachować przebieg brzegów, ale dodać lekkie nieregularności, część w stylu cypelka z prawego brzegu): oba brzegi w dorysowanej części
  mają łagodne zatoczki i wybrzuszenia (kilka-kilkanaście px, rosnące w stronę kamery), do tego 3 małe cypelki (2 na prawym, 1 na lewym brzegu):
  wąski język lądu z szrafem, ciemny krzak na czubku, szyja otwarta do lądu jak w oryginalnym cypelku.
- Poprawka (Piotr: wypustki nie wyglądają dobrze, sama linia brzegu ma być bardziej nieregularna): cypelki usunięte; nieregularność linii brzegu
  zwiększona (prawy brzeg do ok. 17 px z drobniejszymi falami, lewy do ok. 14 px, łagodniej, bo pas skarpy jest wzdłuż niej wyginany).

### 2026-12-11 · /prace Locations v3: Pełzacze - rozszerzenie bez lustra, naturalne przedłużenie wzgórz i drzew - ✅
- Piotr: z prawej nie lustro, tylko naturalne przedłużenie wzgórza; linie wzgórza 1. i 2. planu dalej w dół, na końcu odrobinę w górę.
  Od dołu nie kopia dolnego pasa, tylko naturalne przedłużenie drzew i krzewów.
- Zrobione: prawo = pasy tekstury wzgórz z prawego brzegu ryciny, wygięte pionowo pod nowe linie grzbietów (spadek, wypłaszczenie, lekkie wzniesienie),
  łączone szwem najmniejszej różnicy (bez widocznych powtórek lustra); las 1. planu przechodzi w łąkę (LaMa). Dół = kępy drzew przecięte krawędzią
  domknięte dorysowanymi koronami w stylu ryciny (obrys, przerywane granice koron, cień), reszta łąka z kilkoma krzakami. Pozostałe 3 ryciny bez zmian (czekają).
- Poprawka (Piotr: „wygładź ciągłość tych dwóch krawędzi w prawym górnym rogu”): horyzont i linia wzgórza 1. planu na styku z oryginałem płynne -
  linie śledzone wg rzeczywistego przebiegu, pasy źródłowe z gęstej części lasu (kol. 1830-1989), horyzont bez podgięcia z ostatnich ~35 px oryginału.
- Poprawka (Piotr: dolna kępa „za symetryczna, niech drzewa mają nierówne skupisko”): kępa przebudowana asymetrycznie - długi płat w lewo-dół,
  płytkie wcięcie w środku, krótszy prawy bok, korony różnej wielkości, kilka odłączonych drzewek; korony przenikają się z oryginałem nad krawędzią.

### 2026-12-11 · /prace Locations v3: ryciny mapy rozszerzone w górę, w dół i w prawo, z zanikaniem - ✅
- Piotr: ryciny w ramce o dawnym rozmiarze bez clip content; obrazki absolute, w tym samym miejscu, dorysowane w górę / dół / prawo i zanikające do tła.
  Clip content na ramce = dawny wygląd. Wybory Piotra: dorysowanie AI, 25 % w górę i w dół, 30 % w prawo, zanikanie przezroczystością, lewa krawędź prosta, wszystkie 4 ryciny.
- AI: generator obrazów w Figmie robi tylko obrazy z tekstu (nie rozszerza istniejących), więc użyty lokalnie model **LaMa** (inpainting). Sam LaMa na szerokich
  pasach dawał szarą smugę - dlatego kopie / lustra pasów ryciny + LaMa tylko do zszycia styków. Brzegi oryginałów: ostatnie 1 px (Słoneczny) / 7 px (Pełzacze)
  zastąpione lustrem (ok. 1-3 px na ekranie), bo dawały jasną / ciemną kreskę na styku. Widoczne kompromisy: powtórzone motywy (droga w Herdzie, mierzeja w Kłosie),
  lustrzane „V” przy styku w Słonecznym i Pełzaczach - przy zanikaniu słabo widoczne.
- Warianty komponentu: wyłączony clip i białe tło (inaczej prostokąt za zanikającymi brzegami). Pinezki przeliczone na nowy rozmiar warstw.

### 2026-12-11 · /prace Locations v3: kafelki bez cienia, ramka jak kreska listy prac - ✅
- Piotr: kafelki bez cienia, stroke jak linia na liście projektów (widok List). Ramka 1 px tokenem **Line** `Lgw6mIbcg` (ten sam co top-line wiersza listy), cień usunięty. Desktop i DL.

### 2026-12-11 · /prace Locations v3: przycisk „See the work” w stacku top, top = space-between, overline 41 px - ✅
- Piotr: w każdym kafelku przycisk do stacka top, top na Space Between, overline 41 px wysokości. Top dostał wysokość 1fr (wypełnia kafelek),
  żeby space-between rozkładał overline / heading / przycisk; gap 66 przestaje działać (Framer nie stosuje gapu przy space-between).
- Skutek na Desktopie (280 px): tytuł i miejsce o ~16 px wyżej; głowa Słonecznego Stwora nachodzi na „ó” w „Stwór”.

### 2026-12-11 · /prace Locations v3: kafelki na Desktopie 280 px wysokości (DL bez zmian 349) - ✅
- Piotr: wysokość kafelków na Desktopie 280 px, na Desktop Large bez zmian. DL dostał jawne nadpisanie 349 (żeby nie dziedziczył zmiany), slot kafelka 04: 140 / 174,5.
- Znaczniki Desktopu przeliczone (P = 280 + 517 = 797): spadanie 359 + 797·i, znikanie / rycina 680 + 797·i. DL bez zmian.
- Na 280 px grafiki dochodzą do tekstu: głowa Słonecznego Stwora do „Stwór”, ryjek Herda blisko „France”, wzgórza Pełzaczy do przycisku.

### 2026-12-11 · /prace Locations v3: kafelki = 76 % szerokości kolumny - ✅
- Piotr: 76 % (po próbie 70 %). 410 px na 1200, 502 na 1440, 562 od 1600. Herd i Słoneczny Stwór mieszczą się bez kolizji;
  w Pełzaczach na 1200 px dolna linia wzgórz dochodzi do prawej krawędzi przycisku „See the work”.

### 2026-12-11 · /prace Locations v3: kafelki = 70 % szerokości kolumny - ✅ (zastąpione: 76 %)
- Piotr: kafelki na 70 % kolumny (wcześniej 80 %). 378 px na 1200, 462 na 1440, 518 od 1600. Grafiki bez zmian.
- Na Desktopie (378 px) grafiki Herd i Pełzacze dochodzą do tekstu / przycisku - do decyzji, czy je zmniejszyć.

### 2026-12-11 · /prace Locations v3: pinezka przy znikaniu unosi się o połowę mniej - ✅
- Piotr: przy znikaniu pinezka ma się przesuwać trochę mniej w górę. Cel znikania = 48,5 % (3 pkt % nad miejscem 51,5 %, wcześniej 45,5 % = 6 pkt).
- Spadanie bez zmian: start z 45,5 % w wariancie „no pin” danej pracy. Przy scrollu w górę (powrót) pinezka spada z 48,5 % - krótszy ruch.

### 2026-12-11 · /prace Locations v3: pinezka spada na 40 % wysokości mapy - ✅
- Piotr: pinezka spada, gdy góra kafelka dojdzie do 40 % wysokości obrazka (od dołu; wcześniej 25 %). Znikanie i zmiana ryciny bez zmian (dół kafelka na połowie mapy).
- Pinezka widoczna 390 px scrolla (DL 398); rycina bez pinezki przed nią 476 px (DL 546).

### 2026-12-11 · /prace Locations v3: rycina zmienia się razem ze zniknięciem pinezki - ✅
- Piotr: obrazek ma zmieniać się w momencie zniknięcia pinezki (dół kafelka na połowie wysokości mapy). Stany „pin off” usunięte, znaczniki 11 → 8.
- Rycina kolejnej pracy stoi bez pinezki ~416 px scrolla (DL 472), potem spada jej pinezka (góra kafelka na 25 % od dołu).

### 2026-12-11 · /prace Locations v3: pinezka znika, gdy dół kafelka dojdzie do połowy wysokości mapy - ✅
- Piotr: znikanie na połowie mapy zamiast 75 %. Spadanie bez zmian (góra kafelka na 25 % od dołu), rycina bez zmian (dół kafelka przy górze mapy).
- Pinezka widoczna 450 px scrolla (DL 472), potem ~200 px (DL ~250) rycina bez pinezki przed zmianą.

### 2026-12-11 · /prace Locations v3: pinezka spada na 25 %, znika na 75 % wysokości mapy - ✅ (znikanie zastąpione: połowa mapy)
- Piotr: pinezka spada, gdy góra kafelka dojdzie do 25 % wysokości obrazka, znika, gdy dół kafelka dojdzie do 75 %. Przyjęte: procenty od dołu mapy
  (kafelek jedzie z dołu do góry; przy liczeniu od góry pinezka byłaby widoczna tylko ~150 px scrolla).
- Rycina zmienia się jak dotąd: dół kafelka przy górze mapy. Między zniknięciem pinezki a zmianą ryciny ~100 px (stan „pin off”, 3 nowe znaczniki).

### 2026-12-11 · /prace Locations v3: pinezka spada, gdy góra kafelka dojdzie do połowy wysokości mapy - ✅ (zastąpione: 25 / 75 %)
- Piotr: „może niech pinezka spadnie, gdy kafelek górną krawędzią dojedzie do środka wysokości obrazka”. Znikanie i zmiana ryciny bez zmian (dół kafelka przy górze mapy).
- Znaczniki: spadanie Desktop 400 + 866·i, DL 400 + 944·i; rycina kolejnej pracy ~300 px scrolla przed jej pinezką.

### 2026-12-11 · /prace Locations v3: pinezka spada, gdy góra kafelka dojdzie do dołu mapy - ✅ (zastąpione: połowa mapy)
- Piotr: pinezka spada, gdy kafelek górną krawędzią dojedzie do dolnej krawędzi mapy (wcześniej: gdy był na środku), znika, gdy dolną krawędzią dojedzie do górnej (bez zmian).
- Rycina kolejnej pracy pojawia się ~100 px scrolla przed spadnięciem jej pinezki. Znaczniki przeliczone (Desktop: spadanie 197 + 866·i, DL 154 + 944·i).

### 2026-12-11 · /prace Locations v3: rycina zmienia się, gdy dół kafelka dojdzie do góry mapy - ✅
- Piotr: obrazek mapy ma zmieniać się na następny, gdy kafelek dolną krawędzią dojedzie do górnej krawędzi mapy (wcześniej: gdy kolejny kafelek wjechał 60 px na mapę).
- W tym samym momencie znika pinezka poprzedniej pracy (stan „pin off” z tą samą ryciną usunięty). Znaczniki: 11 → 8. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: pinezka spada, gdy kafelek jest na środku mapy, znika, gdy kafelek opuszcza mapę - ✅
- Piotr: pinezka ma spadać, gdy kafelek jest wyśrodkowany z mapą; dla kafelków 1-3 ma znikać, gdy dolna krawędź kafelka dojdzie do górnej krawędzi mapy.
- Rozwiązanie: 4 nowe warianty komponentu „bez pinezki” + 11 znaczników scrolla (rycina bez pinezki → pinezka → bez pinezki → następna rycina).
  Rycina zmienia się jak dotąd (kafelek ok. 60 px na mapie). Opóźnienie spadania 0,35 s usunięte - stany „bez pinezki” same rozdzielają starą i nową pinezkę.
  Znaczniki liczone dla ekranu ~800 px (jak wcześniej). Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: ostatni kafelek (Pełzacze) zatrzymuje się środkiem na środku mapy - ✅
- Piotr: na koniec scrolla Pełzacze mają się wyrównać środkiem ze środkiem mapy. Wcześniej padding 220 pod kolumną dawał to tylko przy oknie ~790 px wysokości.
- Teraz: kafelek 04 w slocie o połowie jego wysokości (174,5 px, overflow visible), padding kolumny 0, pod tiles row spacer 50vh →
  w chwili puszczenia sticky środek kafelka = 50vh = środek mapy, przy każdej wysokości okna. Ujemny gap nie działa (API go odrzuca).
  Znaczniki mapy bez zmian. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: mapa = 56 % szerokości stage content (po próbach 60 % i 50 %) - ✅
- Piotr: „może 56 %”. Mapa 627 × 406 (1200), 762 × 493 (1440), 851 × 551 (1520); wchodzi trochę w kolumnę kafelków (jak przy 60 %).
  Znaczniki: Desktop 1123 / 1989 / 2855, DL 1157 / 2101 / 3045. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: mapa = 50 % szerokości stage content (próba po 60 %) - ✅ (zastąpione przez 56 %)
- Piotr: „spróbujmy 50 %”. Instancja `lO2Mg03qu` width 60 % → **50 %**. Mapa 560 × 363 (1200), 680 × 441 (1440), 760 × 492 (1520);
  prawa krawędź 20 px za połową stacka, 20 px przed kolumną kafelków. Znaczniki: Desktop 1145 / 2011 / 2877, DL 1184 / 2128 / 3072.
  Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: mapa = stałe 60 % szerokości stage content - ✅ (zastąpione przez 50 %)
- Prośba Piotra. Wcześniej szerokość mapy = połowa stacka − 20 + 139 px (61 % przy 1200, 59 % przy 1440, 58 % przy 1520).
- Instancja `lO2Mg03qu` przeniesiona z map cell do `RWqZaJV62` (absolute, left 0, width 60 %, środek w pionie, Scroll Variant zachowany);
  map cell `STXQrL5vU` został pustą rozpórką kolumny. Mapa: 672 × 436 (1200), 816 × 530 (1440), 912 × 591 (1520 - wystaje ok. 37 px ponad
  i pod komórkę 517, bez znaczenia w 100vh scenie). Znaczniki przeliczone: Desktop 1108 / 1974 / 2840, DL 1139 / 2083 / 3027.
  Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: kafelki = 80 % szerokości kolumny - ✅
- Prośba Piotra („spróbujmy”). Kafelki width 100 % + maxWidth 560 → **width 80 %, bez maxWidth** (Desktop ok. 432 px, DL ok. 528, przy 1520 ok. 592).
  Naprzemienność (01/03 lewo, 02/04 prawo) widoczna teraz na wszystkich szerokościach. Grafiki (−20 %) nie nachodzą na tekst, ale przy 432 px
  dzik i lew stoją blisko tekstu (ok. 20-30 px). Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: maks. szerokość treści 1520 px jak sekcja powyżej - ✅
- Prośba Piotra. Sekcja wyżej (works-main) = padding 40 + Content maxWidth 1520. W Locations: heading row i tiles row maxWidth **1600**
  (padding 40 → treść 1520), w sticky scenie nowa ramka `RWqZaJV62` „stage content (max 1520)” z map cell i right cell (scena: rozkład center),
  żeby topografia w tle dalej szła na całą szerokość. Poniżej 1600 px bez zmian; limit działa dopiero na szerszych ekranach (nie da się tego
  obejrzeć na canvasie - DL ma 1440). Znaczniki mapy bez zmian (przy > 1600 px mapa już nie rośnie). Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: padding boczny 40 / 24 / 16 - ✅
- Prośba Piotra. Ramki heading row `quYyWD1cl`, stage `ndtLQtVpn`, tiles row `B0xDV6tH5`: Desktop i DL 60 → **40**, Tablet **24**, Phone **16**
  (sekcja na T/P jest ukryta, wartości gotowe na później; stara sekcja Locations v2 dla T/P już nie istnieje na /prace).
- Kolumny szersze o 20 px → mapa trochę większa (Desktop 440, DL 518 px wys.), więc znaczniki zmiany mapy przeliczone (dalej ok. 60 px od dołu mapy):
  Desktop 1106 / 1972 / 2838, DL 1145 / 2089 / 3033. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · Mapa Słonecznego Stwora: usunięta biała kreska na horyzoncie - ✅
- Zgłoszenie Piotra (screenshot). Pod linią zabudowy Warszawy biegł jasny pas ok. 2-5 px (wiersze ok. 117-127 pliku, x ok. 200-1650).
- Poprawka w pliku: pas wypełniony teksturą ziemi z wierszy tuż pod nim (tylko tam, gdzie był wyraźnie jaśniejszy od ziemi), reszta bez zmian.
  Nowy plik `content/mapy/location-sloneczny-v3-map-mono.jpg` podmieniony we wszystkich 9 warstwach (stara mapa `z992V9brE` + warianty,
  nowa `ODIugjGRo` + warianty); kadr i alt-teksty bez zmian. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · Pasek nawigacji w szablonie: logo i hamburger równo z krawędziami kreski - ✅
- Prośba Piotra. Szablon Navi-Footer, instancja `ivAe2vpXt`: Navi-main-padding Desktop 56 → **20** (treść 60 → 24 px od krawędzi),
  Phone 16 → **12** (20 → 16 px). Tablet już był równo (24). Kreska bez zmian (Line inset 24 / 16).
- Tego samego dnia także **Home** `OIeRrf3DF` (Desktop 56 → 20, Phone 16 → 12). Zastępuje zasadę z 2026-11-30 (pasek równo z paskami sekcji, 60 px):
  pasek nawigacji wszędzie równo z własną kreską (24 / 16 px). Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: mapa zmienia się, gdy kafelek wjedzie ok. 60 px na mapę - ✅
- Prośba Piotra. Znaczniki scrolla przeliczone wzorem vh/2 − H/2 + 60 + (349 + gap)·k (vh ~800, H = nowa wysokość mapy 428 / 505 po zmniejszeniu mapy).
  Desktop: slon 1112, klos 1978, pelz 2844 (herd −800 … 1112); DL: 1152, 2096, 3040. Wcześniej znaczniki liczone dla starej mapy 517 / 595,
  więc po zmniejszeniu mapy zmiana szła ok. 45 px przed jej dolną krawędzią. Dokładne przy ekranie ~800 px wysokości, tylko do oceny w Preview.

### 2026-12-11 · /prace Locations v3: zanikanie topografii w samym SVG, warstwa fade usunięta - ✅
- Prośba Piotra: usunąć `background: fade towards bottom` `UWbE5SxDM`, efekt dać samej topografii `kmq2B3Yes`.
- Framer nie ma maski gradientowej dla warstwy, więc zanikanie wpisane w plik: kreska warstwic = linearGradient biel 1 → 0 na górnych 60 % pliku
  (`topography-fade-v2.svg`). Pierwsza wersja z `<mask>` działała tak samo, ale prostszy gradient kreski wystarcza.
- Desktop 1200: jasność linii 1:1 ze starym efektem (pomiar na screenshotach). DL 1440: linie gasną trochę szybciej, bo stary gradient liczył się od
  wysokości ekranu (100vh), nowy od wysokości obrazka. Uwaga: stary fade był nieprzezroczysty od 60 % w dół i zakrywał wszystko pod nim w scenie.
  Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: nagłówek „Discover the art on site” zamiast paska IN SITU - ✅
- Prośba Piotra. Pasek `Fx0smUF13` (w sticky scenie) najpierw ukryty, potem usunięty z canvasu (stan sprawdzony 2026-12-11). Nowy nagłówek `N6WCSDMZQ` (h2, Intro Quote 34 px) w ramce `quYyWD1cl`
  nad scroll body: przy lewej krawędzi kolumny strony (padding 60), przewija się razem ze stroną (nie sticky).
  Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: wolniejsze spadanie pinezek, stara znika przed nową - ✅
- Zgłoszenie Piotra: animacja za szybka, stara pinezka nie zdąży zniknąć, zanim pojawi się nowa. Pinezki miały wspólne przejście wariantu (0,6 s).
- Decyzja: przejścia per warstwa w każdym wariancie komponentu `nOWlx9rUb`. Odchodząca pinezka: 0,3 s, ease-in, bez opóźnienia.
  Przychodząca: start po 0,35 s (stara już zniknęła), spadanie 0,8 s z wyhamowaniem (ease-out). Mapa dalej przenika się 0,6 s.
  Ocena tylko w Preview (canvas nie animuje). Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: pinezki lądują w tym samym miejscu - ✅
- Prośba Piotra. Wszystkie 4 pinezki komponentu `nOWlx9rUb` mają pozycję docelową **50 / 51,5 %** (jak Herd), nieaktywne 50 / 45,5 %, opacity 0.
  Zastępuje rozrzut ±1 % z 2026-12-09. Animacja bez zmian: stara pinezka unosi się i gaśnie, nowa spada w to samo miejsce. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: grafiki w kafelkach mniejsze o 20 % (najpierw 30 %) - ✅
- Prośba Piotra. Wszystkie 4 grafiki prac przeskalowane × 0,7 (proporcje zachowane, zaczepione w prawym dolnym rogu jak wcześniej):
  Herd 289 × 210 → 202 × 147, Słoneczny Stwór 130 × 210 → 91 × 147, Kłos 97 × 242 → 68 × 169, Pełzacze 278 × 182 → 195 × 127.
  Kafelki zostają maks. 560 px. Zmiana od razu w głównej wersji Framera.
- Po obejrzeniu Piotr wybrał **20 %** (× 0,8): Herd 231 × 168, Słoneczny Stwór 104 × 168, Kłos 78 × 194, Pełzacze 222 × 146.

### 2026-12-11 · /prace Locations v3: kafelki maks. 440 px - ❌ cofnięte
- Prośba Piotra, żeby naprzemienność kafelków była widać też na 1200 px. maxWidth 560 → **440** (Desktop przesunięcie ok. 80 px, DL ok. 200 px).
- Grafiki prac zachodziły na tekst przy 440 px → proporcjonalnie pomniejszone: Herd 289 × 210 → 217 × 158, Słoneczny Stwór 130 × 210 → 110 × 178
  (odsunięty w prawo), Pełzacze 278 × 182 → 236 × 155; Kłos bez zmian. Zmiana od razu w głównej wersji Framera.
- **Cofnięte tego samego dnia** na prośbę Piotra: maxWidth znów 560, grafiki w pierwotnych wymiarach. Naprzemienność kafelków zostaje.

### 2026-12-11 · /prace Locations v3: kafelki naprzemiennie lewo / prawo - ✅
- Prośba Piotra. Kolumna `hWdJcIKQC` zamieniona ze stacka na grid 1-kolumnowy (wiersze fit, gap 517 / DL 595 bez zmian), bo stack
  nie pozwala wyrównać pojedynczego dziecka. Kafelki width 100 % + maxWidth 560; 01 i 03 do lewej, 02 i 04 do prawej (`gridItemHorizontalAlignment`).
- Na Desktop 1200 kolumna ma 520 px = szerokość kafelka, więc przesunięcia nie widać; na DL 1440 przesunięcie ok. 80 px.
  Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: mapa przy lewej krawędzi kolumny, trochę mniejsza - ✅
- Prośba Piotra. Instancja mapy `lO2Mg03qu`: left −139 → **0** (right −139 bez zmian, proporcje 1.54 zachowane).
  Mapa zaczyna się na x 60 (jak „IN SITU”), Desktop 798 × 517 → ok. 659 × 428 (−17 %), DL ok. 779 × 505.
  Gap kolumny kafelków (517 / 595 = dawna wysokość mapy) bez zmian. Zmiana od razu w głównej wersji Framera.

### 2026-12-11 · /prace Locations v3: kafelki i mapa bez zaokrągleń - ✅
- Prośba Piotra. Radius 16 → 0 na kafelkach `OFWM_G5PP`, `Ok0CGBP_X`, `k6o6N8HPx`, `ULOW6nQPs` i na wariantach mapy
  `nOWlx9rUb` (`Fm7Vb_6Df`, `Aw0L7tnbE`, `TAjUnv7z2`, `HiDpOiqJt`). Zgodne z zasadą marki „brak zaokrągleń”. Cień kafelków bez zmian.
  Zmiana od razu w głównej wersji Framera (plan bez branchy).

### 2026-12-11 · /prace Locations v3: kafelki maks. 560 px, przy lewej krawędzi kolumny - ✅
- Prośba Piotra: kafelek nie powinien rosnąć bez końca z szerokością ekranu. Kafelki `OFWM_G5PP`, `Ok0CGBP_X`, `k6o6N8HPx`, `ULOW6nQPs`:
  width 1fr + **maxWidth 560 px**; kolumna `hWdJcIKQC` już miała wyrównanie do lewej. Desktop 1200: 520 px (bez zmian), DL 1440: 560 zamiast ok. 640.
- Odstęp między mapą a kafelkami na razie zostaje (Piotr). Zmiana od razu w głównej wersji Framera (plan bez branchy).

### 2026-12-11 · Figma: widoki Locations 01-04 z bocznym marginesem 40 px - ✅
- Prośba Piotra. Ramka `773:1048` (strona „Locations - works”), widoki `773:599`, `773:712`, `773:824`, `773:930`: margines boczny 60 → 40 px
  (zgodnie z marginesem sekcji na Desktop od 2026-12-10). Pasek IN SITU 40-1160 (szer. 1120), lewa kolumna z mapą od x 40, kafelek
  dosunięty do prawej krawędzi (640-1160). Szerokości mapy i kafelka bez zmian (520), więc odstęp między nimi urósł z 40 do 80 px.

### 2026-12-11 · Hero strony głównej przeniesiony do Figmy (Desktop 1200) - ✅
- Prośba Piotra. Figma „E.D. Web”, strona „Aktualna strona” (`405:2`), ramka **Hero - Desktop 1200 (z Framera, 2026-12-11)** `777:2`
  (1200 × 800, x 7450 / y −4912, na prawo od ramki „stare”). Stan jak we Framerze 2026-12-11, pozycje z `getRect` (canvas 800 px wysokości).
- Edytowalne warstwy: tło Night `#1B1B1B`; „Land-Art” (Instrument Serif 132 / 80%) i „& Sculpture” (132 / 110%); przycisk „See the works”
  (auto layout, padding 0 22, gap 12, radius 14, Instrument Sans 14 / 145%, odręczna ramka = ten sam SVG co we Framerze, strzałka →);
  zdjęcie Słonecznego Stwora (oryginalny wycięty PNG z Framera, 356 × 740); dół: strzałka w kółku + Facebook / Instagram (biel 50%,
  ikony skopiowane ze starego przechwycenia `407:16`); nawigacja: logo (oryginalny SVG, ×1,73), hamburger z dwóch kresek, odręczna linia
  (oryginalny SVG, 15%).
- Strzałka „→” w przycisku narysowana jako prosty wektor (ikona Framera `arrow-right-condensed` nie daje się wyeksportować).

### 2026-12-11 · Hero CTA „See the works”: odręczna ramka zamiast pigułki - ✅
- Prośba Piotra (szkic: zaokrąglony kwadrat rysowany ręką). Border 1 px biel 50% i radius 999 usunięte; w przycisku `QTyYgpL81`
  absolutna warstwa SVG `UgJGszPY1` „hero-cta-sketch-frame” (inset 0): falista ścieżka zaokrąglonego prostokąta, biel 55%, kreska 1,4 px,
  `preserveAspectRatio="none"` + `non-scaling-stroke`, więc rozciąga się do szerokości przycisku na każdym breakpoincie (161 / 162 / 155 × 44).
- Radius przycisku 14 px - tło hovera (biel 8%) pokrywa się z kształtem ramki. Wyjątek od zasady „brak zaokrągleń” na prośbę Piotra.
- Zmiana poszła od razu do głównej wersji (plan bez branchy); cofnięcie w historii wersji Framera.

### 2026-12-10 · /prace: alternatywna sekcja Locations z kafelkami (tylko desktop) - 🟡
- Prośba Piotra: zbudować we Framerze wersję z makiet Figma `758:594` pod obecną sekcją, starą tymczasowo ukryć; na razie tylko desktop;
  kafelki wjeżdżają od dołu i znikają za górną krawędzią, mapa po lewej zmienia się na tę od widocznego kafelka; tylko natywne funkcje Framera.
- Zrobione: sticky scena 100vh (tło-topografia, pasek IN SITU, mapa) + kolumna kafelków w normalnym przepływie nad sceną; mapa = nowy komponent
  z 4 wariantami przełączany Scroll Variantem po znacznikach. Stara sekcja ukryta na Desktop/DL, widoczna na Tablet/Phone.
- Przyjęte bez makiety (do oceny w Preview): odstęp między kafelkami 240 px; scena puszcza, gdy ostatni kafelek jest na środku (potem całość
  odjeżdża w górę); mapa zmienia się w połowie drogi między kafelkami (liczone dla ekranu ~800 px).
- Odstępstwo od reguł marki (bez zaokrągleń i cieni): kafelki, mapa i przycisk mają zaokrąglenia i cień, bo tak jest w makiecie Piotra.
- Brak w nowej wersji (bo brak w makiecie): nagłówek „Discover the art on site”, pasek postępu, opisy prac.
- Dodane pinezki na mapach (prośba Piotra): te same pozycje i animacja co w starej sekcji (spadają z góry z przenikaniem),
  wielkość 25 × 34 bez zmian, choć mapa jest większa (798 zamiast 600 px).
- Odstęp między kafelkami = wysokość mapy (Desktop 517, DL 595; było 240) - prośba Piotra: kolejny kafelek dotyka dołu mapy w chwili,
  gdy poprzedni dotyka jej góry. Mapa zmienia się dokładnie w tej chwili (znaczniki przeliczone, ekran ~800 px). Dokładne przy 1200 / 1440 px.

### 2026-12-10 · Pełzacze: rycina mapy przerysowana wektorowo (ostra, SVG) - ✅
- Prośba Piotra: „obraz mapy - Pełzacze (Zawoja)” był nieostry (miękki w 1:1, plik 408 KB przy ~1 MB innych map). Przerysować tak,
  by wyglądał tak samo, był ostry i dało się go wyeksportować do SVG; wstawić we Framerze i Figmie tak jak pozostałe mapy.
- Zrobione wektoryzacją wersji Piotra (`location-pelzacze-v2-map-mono-no-fade.jpg`, nienadpisana): `tools/map-vectorize.py`
  (2× + wyostrzenie, 10 poziomów szarości, vtracer). Wynik: `content/mapy/location-pelzacze-v3-map-vector.svg` (13,7 MB, ~50 tys.
  ścieżek, viewBox 4000 × 2592, wyświetlany 2000 × 1296) i raster z SVG `location-pelzacze-v3-map-vector@2x.jpg` (4000 × 2592, 1,3 MB).
- Framer: wypełnienie warstwy `rmK4CRaPb` (komponent locations-map, wszystkie warianty) = raster @2x; pinezka `W2rgbbXDI` bez zmian.
  Figma: wypełnienie (FILL) prostokątów `760:149` i `762:585`. Wszędzie raster, jak przy pozostałych mapach; SVG to plik źródłowy do eksportu.
- Kompromis: tony ryciny są teraz schodkowe (10 poziomów zamiast płynnych przejść) - w skali strony niewidoczne.

### 2026-12-10 · Figma: kafelki Locations 01-04 w stylu kafelka-wzoru - ✅
- Prośba Piotra: kafelki w widokach 01-04 (strona „Locations - works” `695:2`, ramki `762:135`, `762:260`, `762:384`, `762:502`)
  jak kafelek-wzór `758:546` (ramka `758:461`), z poprawnym auto layoutem, bez zmiany odległości.
- Układ kafelka: pionowy auto layout, padding 28, Space between → **top** (gap 66: overline + **heading** gap 16: tytuł Instrument Serif 46
  i miejsce Instrument Sans 18 z podkreśleniem) i przycisk na dole; grafika pracy absolute, wys. 210 px, 28 px od prawej, góra 121, krycie 0,2.
  Pozycje zgodne ze wzorem co do piksela (tytuł 111, miejsce 180, przycisk 282).
- Nadlinia po prawej = materiał z CMS Works: alder branches (jak we wzorze), reed, willow (tymczasowy w CMS), sticks from sawmill.
- Opisy prac usunięte z kafelków (wzór nie ma opisu; prośba Piotra). Kafelek-wzór zostawiony bez zmian.

### 2026-12-10 · Phone: boczny padding 16 px na całej stronie - ✅
- Prośba Piotra: na mobile wszędzie boczny padding 16 px (wcześniej 20 / 60, a Home już 16).
- Zmienione na Phone: /prace works-main `W2sobAmNN` (20 → 16) i locations `uUDtekXyR` (60 → 16; góra/dół 100/120 bez zmian);
  strona pracy main `JnW2jOBtL` (20 → 16); szablon Navi-Footer footer-top `M_fSPXRNs` i footer-bottom B `ekLgvhKcb` (20 → 16),
  ukryty footer-bottom A (60 → 16); Footer Bar warianty Phone (60 → 16); navi-top na Phone (Home i szablon) naviMainPadding 12 → **12 16**,
  żeby logo stało w linii z treścią.
- Bez zmian: wewnętrzne paddingi elementów (panele Locations, przyciski, back link), szkice `/home-white`, `/home-alt-hero`.
- Znany problem (sprzed zmiany): Locations na Phone to nadal grid 2 kolumny - panele wychodzą poza prawą krawędź ekranu.

### 2026-12-10 · Boczne marginesy: Desktop 40 px (było 60), Tablet 24 px (było 32) - ✅
- Prośba Piotra: wszędzie, gdzie padding boczny na Desktop był 60, ma być 40; na Tablet 32 → 24.
- Desktop (i Desktop Large /prace) → 40: Home content-wrappery `B6HXQBGBX`, `euq1Rn0pR`, `qSgkvVUBV`, footer-top `MHdT4Wq2n`,
  footer-bottom A/B `mmWFoUaUR`/`GNJ6uSyjs`; /prace works-main `W2sobAmNN` i locations `uUDtekXyR`; strona pracy main `JnW2jOBtL`;
  szablon Navi-Footer footer-top `M_fSPXRNs`, footer-bottom A/B `VVDISh2W7`/`ekLgvhKcb`; komponent Footer Bar `CZImlwXQG` (warianty Desktop).
- Tablet → 24: Home Scroll runway, /prace works-main, strona pracy main, szablon footer-top i footer-bottom B.
- Bez zmian: Phone; Scroll runway na Desktop (32); szkice `/home-white`, `/home-alt-hero` (draft); ramki „Menu” na Home.
  Locations `uUDtekXyR`: Tablet 24 (prośba Piotra, 2026-12-10), Phone zostaje 60. Footer-bottom A na T/P i Footer Bar Phone dziedziczyły 60 - przypięte na 60.

### 2026-12-10 · Figma: rysunki ze strony 404 w stanie przed ruchem - ✅
- Prośba Piotra: w Figmie „E.D. Web” (plik `vsT7YlvsonKK7PozxBOnsw`), strona „grafiki” (`549:220`) mają być wszystkie grafiki
  prac w wersji ze strony 404, sprzed animacji (bez tańca, mrugania, uniesionej ręki, kropli deszczu itd.).
- Nowa ramka **„Grafiki 404 - stan przed ruchem”** `728:2` (x 0, y 720, pod „Ikony prac (SVG)” `551:2`): 22 rysunki z tablicy
  `DRAWINGS` w `ArtworkMorph404.tsx` 1:1 (te same ścieżki, grubości i krycia), tusz #1F1F1F, zaokrąglone końce, układ
  i nazwy warstw jak w ramce ikon. Zgodność sprawdzona sumą kontrolną każdego rysunku (kod Framera vs import w Figmie).
- Różnice względem ikon `551:2`: m.in. Herd (trzy stworzenia), Wszechkarmicielka (wymiona i prosięta z ogonkami), Kłos (totem
  w lesie), Do siebie (dłuższe nogi). Przy kolejnych zmianach rysunków 404 ramkę trzeba zaktualizować ręcznie.

### 2026-12-09 · Locations: mniejsza pinezka na Tablet i Phone - ✅
- Prośba Piotra. Pinezka miała stałe 36 × 49 px, a mapa na Tablet ma ok. 326 px, na Phone ok. 112 px szerokości, więc zasłaniała dużą część ryciny.
- Decyzja: zmienna komponentu locations-map **Pin scale** (scale ramek pinezek, punkt odniesienia dół-środek, więc grot się nie przesuwa).
  Tablet 0,65 (ok. 23 × 32 px - ta sama proporcja do mapy co na Desktop), Phone 0,45 (ok. 16 × 22 px - mniej by było nieczytelne). Desktop i DL bez zmian.
- Uwaga: na Phone sekcja IN SITU nadal ma dwie kolumny, więc mapa jest bardzo mała (ok. 112 px) - do osobnego zajęcia się układem.

### 2026-12-09 · Locations: pinezki znikają i pojawiają się razem z ryciną (naprawa błędów) - ✅
- Zgłoszenie Piotra (nagranie): przy przejściu Herd ↔ Słoneczny Stwór pojawiała się druga pinezka, obraz „podskakiwał”, pinezka nie zachowywała się jak część obrazka.
- Przyczyny w komponencie locations-map `zr0N96A40`: (1) w wariancie Słoneczny Stwór warstwa Herda `eGJ5ubBK1` miała stare nadpisanie - rycinę v2 **z wtopioną pinezką**
  (`location-herd-v2-final-map.jpg`, kadr 51% / 44%), więc przy przenikaniu widać było drugą pinezkę i przesunięty kadr; (2) w wariancie Herd ramki pinezek miały szer. 28 zamiast 36;
  (3) pinezki były osobnymi warstwami z własną opacity w każdym wariancie.
- Decyzja: nadpisanie warstwy Herda w wariancie Słoneczny zresetowane (dziedziczy v4 bez pinezki, 50% / 50%); pinezki przeniesione do środka swoich rycin
  (`HOYy3U6RO` → `eGJ5ubBK1`, `kcVMlwNRw` → `z992V9brE`), opacity 1 wszędzie, nadpisania w replikach wyczyszczone. Pozycja i wielkość bez zmian. Cofnięcie: historia wersji Framera.

### 2026-12-09 · Pinezki na mapach /prace: „wbicie” zamiast skoku w bok - ✅
- Problem (Piotr): przy zmianie zdjęcia pinezka skacze na boki (przez 0,6 s widać dwie w różnych miejscach), a stała pozycja wyglądałaby,
  jakby się nie zmieniała. Wybrana opcja 1 z mniejszym rozrzutem.
- Decyzja: stara pinezka unosi się i gaśnie, nowa spada z góry na swoje miejsce. Wariantami komponentu locations-map, bez kodu: w Europe
  (podstawowy) wszystkie pinezki uniesione o 6% i opacity 0, w swoim wariancie pozycja docelowa i opacity 1. Pozycje: Herd 50 / 51,5%,
  Słoneczny 52 / 50%, Kłos 48 / 53%, Pełzacze 52 / 53,5% (wcześniej do ±4%). Zastępuje zasadę „pinezki bez nadpisań w wariantach”.
  Ocena ruchu tylko w Preview (canvas nie animuje).
- Piotr: niech spadają bliżej siebie -> rozrzut ±1%: Herd 50 / 51,5%, Słoneczny 51 / 50,5%, Kłos 49 / 52,5%, Pełzacze 51 / 52,5%.

### 2026-12-09 · Słoneczny Stwór: ciemniejsze kontury wieżowców na rycinie - ✅
- Prośba Piotra: wieżowce na horyzoncie trochę ciemniej. Maska sylwetek nad linią horyzontu (y ≤ 121; obrysy domknięte, niebo
  wypełnione od góry; prawe wieże po kolumnach), w niej ton -22% i kreska dodatkowo -18%. Plik `content/mapy/location-sloneczny-v2-map-mono.jpg`
  nadpisany i wstawiony do Framera w warstwę `z992V9brE` (warianty Herd / Słoneczny / Kłos / Pełzacze miały nadpisanie fill starą grafiką -
  podmienione we wszystkich). Cofnięcie: historia wersji Framera / git.
- Piotr: ciemniej same kontury -> obrys sylwetek (pas ±2-3 px przy brzegu maski, tylko kreska) -55%; linia horyzontu między
  budynkami bez zmian. Podmienione we Framerze we wszystkich wariantach.
- Piotr: z dodatków tylko kontury, bez nowego wypełnienia -> od oryginału ryciny (commit fb02291) przyciemniony sam obrys
  (-68% na kresce przy brzegu sylwetek), wnętrza budynków jak w oryginale. Podmienione we Framerze we wszystkich wariantach.

### 2026-12-09 · Pinezki na wszystkich mapach /prace: mniejsze i ciemniejsze - ✅
- Prośba Piotra: pinezka na każdym obrazku, ok. 30% mniejsza i trochę ciemniejsza, na każdym obrazku w trochę innym miejscu środka kadru;
  pinezki przy podkreślonych miejscach w prawej kolumnie w tym samym kolorze.
- Decyzja: ramki pinezek 36 × 49 -> 25 × 34, kolor #6A2210 -> #4F190C. Herd 50% / 51,5% (prawdziwe miejsce), Słoneczny 53% / 48,5%,
  nowe: Kłos `ihdOIUCxC` 46% / 53%, Pełzacze `W2rgbbXDI` 54% / 55% (duplikaty pinezki Herda w swoich rycinach, scale ze zmiennej Pin scale).
  Miejsca Słonecznego, Kłosa i Pełzaczy umowne - do potwierdzenia. Pinezki w wierszach tytułów (4 SVG, wszystkie breakpointy) w kolorze #4F190C.
  Zmiana w głównej wersji (plan bez branchy), cofnięcie: historia wersji Framera.

### 2026-12-09 · Pełzacze: rycina gór (z zrzutu Google Earth) - ✅ (wstawiona do Framera)
- Prośba Piotra: z jego zrzutu (góry, hala z drogą, Google Earth) usunąć wszystkie napisy i znaczniki mapy: kompas i suwaki,
  zegar „1985”, „Image © 2026 Airbus / Landsat / Copernicus”, logo Google Earth, data i wysokość punktu widzenia, ramka okna.
  Niebo wypełnione gładko (inpaint), trawa i las klonowane z sąsiedztwa, żeby nie było rozmytych plam.
  Plik `content/mapy/masks/pelzacze-src.jpg` (2000 × 1124). Założenie: to następna sekcja, Pełzacze - do potwierdzenia.
- Baza 3D (prośba Piotra, jak przy Kłosie): `tools/map-pseudo3d.py` z profilem `gory` (6. argument; horyzont_y = 430 = podnóże
  gór): bez wody i napisów, niebo po kolorze, kępy drzew na hali wyciągnięte w górę z cieniem w prawo-dół, na zboczach rzeźba
  terenu ze zdjęcia zostaje (korony tylko jako faktura), przy dolnej krawędzi kadru wierzchy koron zamiast pasów podstaw.
  Wynik `content/mapy/masks/pelzacze-base-3d.jpg` + maski `pelzacze-trees.png`, `pelzacze-shadow.png`.
- Dalsza praca na grafice Piotra (`pelzacze-base-3d-piotr.jpg`, 2000 × 1296 - jego wersja bazy). Poprawka Piotra: wzgórze na
  pierwszym planie (pod jego czerwoną linią = górny obrys zbocza, maska `pelzacze-hill.png`) jaśniejsze niż zadrzewione pasmo
  w tle: krzywa rozjaśniająca cienie (gamma 0,72) głównie na ciemnym lesie, łąki prawie bez zmian, krawędź miękka 3 px.
  Mediana jasności tuż pod linią 47 -> 76 (pasmo nad linią 42). Wynik nadpisał `pelzacze-base-3d.jpg`. Maski drzew/cieni
  były z mojej bazy 2000 × 1124 - przeliczone przy rycinie (niżej).
- Rycina (prośba Piotra, styl jak poprzednie): `map-engrave-v2.py` z presetem `pelzacze` (6. argument `nofocus` = bez znikania).
  Maski drzew i cieni przeliczone z mojej bazy na grafikę Piotra (skala 1,061 × 1,201 + przesunięcie, dopasowanie SIFT),
  niebo z maski `pelzacze-sky.png` (ciemny błękit - progi jasności go nie łapią, nowa opcja `sky_mask`). Pasmo gór w tle
  (`pelzacze-mount.png` = nad linią Piotra, na lewo od niej po krawędzi ciemnego lasu) jako las z gęsto upakowanych koron
  jak daleki las Kłosa, ale ciemniejszy, z rzeźbą zboczy z bazy i bez prześwitu (`ff_gap=0`, `ff_relief`, `ff_tmin`, `ff_ink`);
  wzgórze i las na pierwszym planie jasne, korony z obrysem. Polna droga przez halę z presetu (`ROADS_PELZACZE`, dociągnięta do
  jasnej linii). Pliki: `content/mapy/location-pelzacze-v2-map-mono-no-fade.jpg` (główny) i `...-map-mono.jpg` (ze znikaniem
  ku brzegom; pasmo gór nie znika). Jeszcze nie we Framerze.
- Poprawka Piotra: za duża różnica między ciemnym tłem a jasnym przodem -> stopniowe przejście rysunkiem: dolny skraj pasma
  jaśnieje na ok. 90 px (`ff_basefade`), las przed pasmem ma kreskowane cieniowane strony koron i szczeliny, najmocniej tuż pod
  pasmem i coraz słabiej ku widzowi (`depthforest`: zanik na ok. 650 px od dolnej krawędzi pasma), łąki pod pasmem z delikatnym,
  też gasnącym tonem kreskowania.
- Poprawki Piotra: odsłonięta skała na najwyższym szczycie (lewy górny róg) widoczna - maska `pelzacze-rock.png` (brunatne
  plamy ze zdjęcia), odsłonięte zbocze bez drzew trochę większe niż na zdjęciu (`pelzacze-bare.png`: skały połączone + pas pod
  grzbietem, postrzępiony brzeg); skała kreskowana z obrysem, reszta jasna z rzadkimi kreskami. Ciemniej za najwyższą częścią
  wzgórza z przodu, przyciemnienie gaśnie w górę od jego krawędzi (`ff_behind=(420, 0.6, 690)`; zastąpiło rozjaśnianie dolnego
  skraju pasma `ff_basefade`).
- Piotr: poprzedni wariant (jaśniejszy skraj pasma nad wzgórzem) lepszy -> `ff_behind` wycofane, wraca `ff_basefade=90`; skała
  na szczycie zostaje. Więcej miejscowych przyciemnień na wzgórzu z przodu: `depthforest` mocniejszy (k 1,25, ciemne korony
  od niższego progu `tone0=0.18`, szersze szczeliny `close=6`).
- Piotr: trochę za mocne -> złagodzone (k 1,05, `tone0=0.24`, `close=5`).
- Piotr dopracował rycinę u siebie i to jest wersja docelowa: `content/mapy/location-pelzacze-v2-map-mono-no-fade.jpg` = jego
  plik (nie nadpisywać renderem ze skryptu; skrypt daje tylko punkt wyjścia).
- Piotr: ciemne pasmo w tle miejscowo ciemniejsze (jedne miejsca w cieniu, inne nie, jak plamy na wzgórzu z przodu) ->
  nakładka na jego plik `tools/map-mount-shade.py` (siła 0,40): nieregularne plamy cienia tylko w masce pasma (bez odsłoniętego
  zbocza), układ z ciemniejszych miejsc zdjęcia + szum, ciemnieje głównie kreska (faktura koron zostaje). Oryginał Piotra
  zachowany: `content/mapy/masks/pelzacze-final-piotr.jpg`; wynik nadpisał `location-pelzacze-v2-map-mono-no-fade.jpg`.
- Piotr: plamy po lewej za przypadkowe, mają podkreślać układ wzgórz -> skrypt przepisany bez losowego szumu: cienie z dużych form
  terenu ze zdjęcia (jasność w skali stoków 20 px minus tło 110 px, liczona tylko w paśmie), ciemniej w żlebach i pod grzbietami
  (siła 0,42), grzbiety lekko rozjaśnione (0,12).
- Piotr przysłał swoją poprawioną wersję -> zapisana jako `location-pelzacze-v2-map-mono-no-fade.jpg` (docelowa) i wstawiona do
  Framera w warstwę Pełzaczy `rmK4CRaPb` komponentu locations-map (zamiast placeholdera Herd, kadr 50% / 50%; pinezka 54% / 55% na hali
  przy drodze). Zmiana w głównej wersji, cofnięcie: historia wersji Framera.
- Piotr przysłał kolejną wersję (jaśniejszy przód, delikatniej znika ku brzegom) -> nadpisała `location-pelzacze-v2-map-mono-no-fade.jpg`
  i podmieniona we Framerze w warstwie `rmK4CRaPb` (wszystkie warianty).

### 2026-12-09 · Kłos: baza 3D i rycina (pogranicze, Bug) - ✅ (wariant bez znikania wstawiony do Framera)
- Prośba Piotra: obrazek do następnej sekcji (Kłos). Jego zrzut to płaska mapa satelitarna nałożona na perspektywę, nie model 3D,
  więc przed ryciną trzeba odtworzyć trójwymiarowość jak w poprzednich ujęciach z Google 3D.
- Nowy skrypt `tools/map-pseudo3d.py`: maski wody i drzew; drzewa wyciągnięte w górę zgodnie z perspektywą (wysokość rośnie ku dołowi
  kadru, wąskie krzaki niższe), zaokrąglone korony z fakturą liści, światło z lewej-góry, cień rzucony w prawo-dół, skarpy dalekich
  brzegów nad wodą, napisy Google wymazane, korekta niebieskiej dominanty. Źródło `content/mapy/masks/klos-src.jpg`,
  baza `content/mapy/masks/klos-base-3d.jpg`. Następny krok: rycina z bazy (`map-engrave-v2.py`).
- Poprawka Piotra: pełne koryto Bugu zaznaczone przez niego na czerwono -> maska `content/mapy/masks/klos-water.png` (wyspa
  między ramionami zostaje lądem). Rzeka jasna (blady chłodny szary) i w pełni widoczna, także cienka nitka przy horyzoncie:
  korony, cienie i skarpy jej nie zasłaniają (skarpa rysowana po stronie lądu). Użycie: `map-pseudo3d.py src out maska.png`.
- Rycina (Piotr zaakceptował bazę): `map-engrave-v2.py` z presetem `klos` - klasy terenu wprost z bazy (maski `klos-trees.png`,
  `klos-shadow.png`, `klos-water-full.png` zapisuje `map-pseudo3d.py`), bo po kolorze łąki brały się za las; bez zabudowy (różowe pola
  to nie dachy); wygląd jak Słoneczny Stwór (retusz Piotra, znikanie ku brzegom); rzeka jasna z ciągłym brzegiem na całej długości,
  poza znikaniem (`river_full`), bez obrysu wzdłuż krawędzi kadru. Plik `content/mapy/location-klos-v2-map-mono.jpg` (2000 × 1296),
  jeszcze nie we Framerze.
- Na prośbę Piotra wariant bez znikania ku brzegom: `content/mapy/location-klos-v2-map-mono-no-fade.jpg`
  (6. argument skryptu `nofocus`). Do wyboru przez Piotra, który idzie do Framera.
- Poprawka Piotra (wariant bez znikania): ciemny las tuż pod horyzontem (pas na prawie całą szerokość, zaznaczony przez Piotra)
  ma być ciemniejszym obszarem, nie jasnym - maska `content/mapy/masks/klos-farforest.png`, gęste krzyżowe kreskowanie
  po perspektywie powietrznej (`farforest` w EXTRA). Wersja ze znikaniem ku brzegom bez tej zmiany.
- Poprawka Piotra (wariant bez znikania): wydeptane ścieżki w lewym dolnym obszarze mają być lepiej widoczne. Ścieżki
  wpisane do presetu `klos` (ROADS: polilinie dosunięte do jasnych grzbietów na zdjęciu) - 5 wyraźnych dróg poszerzonych i 5 słabych
  ścieżek na łące dodanych; rysowane jako jasny pas z cienkimi brzegami. Droga wzdłuż lasu była zasłonięta przez korony: maska
  `content/mapy/masks/klos-paths.png` jako 5. argument `map-pseudo3d.py` obniża drzewa tuż pod ścieżką (baza i maski odświeżone).
- Poprawka Piotra: ciemny pas lasu pod horyzontem nie jako plama kreskowania, tylko z koron - w masce `klos-farforest.png`
  gęsto upakowane korony (mniejsze ku horyzontowi, bliższe zasłaniają dalsze), z obrysem, oświetlone z lewej-góry, cieniowana
  strona i szczeliny między koronami kreskowane gęsto. Korony z bazy 3D zostają na wierzchu.
- Poprawki Piotra: między horyzontem a dalekim lasem jasny prześwit (u góry pasa tylko sylwetka koron, `GAP` w bloku
  `farforest`); wąski, prawie poziomy odcinek rzeki przy horyzoncie poszerzony ok. 2× w `klos-water.png` (rzędy 150-200,
  x < 1010) i połączony w miejscu przerwy; baza 3D i maski odświeżone.
- Poprawka Piotra: dolna krawędź dalekiego lasu w środkowej, najwyższej części podniesiona (maska `klos-farforest.png` ucięta
  na y ≈ 139 ± 3 zamiast 149).
- Poprawka Piotra: las nad rzeką w środkowej części kadru (po obu brzegach i na wyspie) ciemniejszy w stylu dalekiego lasu -
  dodatkowe kreskowanie cieniowanych stron koron i szczelin między nimi, jasne wierzchy zostają (`midforest=(150, 470, 620)`:
  pełna siła y 150-470, zanik do 620, do ok. 750 px od rzeki).
- Poprawka Piotra: las pod horyzontem trochę rozjaśniony (siła tuszu 0.85 -> 0.62), żeby był jaśniejszy od lasu nad rzeką niżej.
- Wstawione do Framera (prośba Piotra): wariant bez znikania jako fill warstwy `Njz9HZH4f` (komponent locations-map, wszystkie
  warianty). Pinezki brak - miejsce pracy nieznane (TODO: zapytać Piotra). Wersja ze znikaniem nie ma późniejszych poprawek (ścieżki, las, rzeka).

### 2026-12-09 · Rycina Słonecznego Stwora v2 w stylu Herda v4 - ✅ (wstawiona do Framera)
- Prośba Piotra: z jego zrzutu 3D (Łąki Golędzinowskie, Wisła, panorama Warszawy) rycina na tej samej zasadzie i w tym samym
  stylu co Herd (wersja po jego retuszu, `location-herd-v4-map-no-pin.jpg`).
- Skrypt `tools/map-engrave-v2.py`, preset `sloneczny2` + dodatki: Wisła z maski (`content/mapy/masks/sloneczny2-water.png`)
  poziomymi przerywanymi kreskami, sucha skoszona łąka i zielony wał jako pola (tylko na prawo od muru wału - działki po lewej
  zostają lasem), samotne drzewa na łące z osobnym cieniem rzuconym (gęsta kreska, bez obrysu), ścieżka na wale czysto biała,
  słupy energetyczne wymazane ze zdjęcia i narysowane kratownicą nad koronami, niebo wykrywane na surowych kolorach.
- Wygląd jak po retuszu Piotra: miękkie rozjaśnienia koron od światła, lekki szary cień w najciemniejszych miejscach, drogi białe.
- Plik `content/mapy/location-sloneczny-v2-map-mono.jpg` (2000 × 1296 jak Herd v4), bez pinezki.
- Poprawka Piotra: jaśniejsze tło rzeki - kreski wody rzadsze (okres 6-14 px zamiast 3,4-9) i jaśniejsze (ok. połowa tuszu).
- Poprawka Piotra: horyzont nie idzie po szczytach wieżowców - linia na wysokości niskiej zabudowy (max z szerokim oknem + wygładzenie),
  przerwana za budynkami; wieżowce wystające ponad nią mają własny obrys i delikatną pionową kreskę elewacji (`skyline` w EXTRA).
- Poprawka Piotra: horyzont nie przecina wieżowców (biała przerwa u ich podstawy), Wisła jeszcze jaśniejsza (okres kresek 10-22 px).
- Poprawka Piotra: szczegółowość maleje od środka ku krawędziom i narożnikom (jak w szkicu odręcznym - ważne miejsce dopracowane,
  dalsze mniej): środek bez zmian, od ok. 60 % promienia kreskowanie i obrysy coraz rzadsze, z ostrymi końcami (`focus` w EXTRA).
- Poprawka Piotra: mocniejsze, stopniowe znikanie ku brzegom (od ok. 55 % promienia; kreski urywają się drobnymi przerwami
  i jaśnieją, szary cień też znika), najmocniej w lewym i prawym dolnym rogu - tam rysunek przechodzi w biel.
- Wstawiona do Framera (prośba Piotra): fill warstwy `z992V9brE` w komponencie locations-map (primary + 4 repliki, punkt 50% / 50%).
  Cofnięcie w historii wersji Framera.
- Pinezka jak przy Herdzie (prośba Piotra): duplikat ramki `HOYy3U6RO` → `kcVMlwNRw` (#6A2210, bez animacji, ta sama pozycja
  50% / 51,5%, grot w środku kadru na łące), widoczna tylko w wariancie Słoneczny Stwór. Dokładne miejsce pracy nieznane - do potwierdzenia.

### 2026-12-09 · Locations: pinezka Herda bez animacji pojawiania się - ✅
- Prośba Piotra: „na razie bez animacji”. Appear effect (spadanie po 0,5 s) usunięty z ramki `HOYy3U6RO`. Pinezka zmienia się tak jak
  obrazek: przenika przy zmianie wariantu (0,6 s ease-in-out). Zastępuje wpis niżej o spadającej pinezce.

### 2026-12-09 · Locations: pinezka Herda osobno nad obrazkiem, spada 0,5 s po pojawieniu się mapy - ✅ (do sprawdzenia w Preview)
- Prośba Piotra: rycina Herda bez pinezki (`location-herd-v4-map-no-pin.jpg`), znacznik #6A2210 jako osobna warstwa nad nią,
  pojawia się 0,5 s po wejściu mapy (najpierw było 2 s, Piotr skrócił) w viewport i lekko spada na miejsce (appear effect: y −28 → 0, spring z lekkim odbiciem).
- Tylko wariant Herd pokazuje pinezkę (w innych opacity 0, znika razem z przenikaniem 0,6 s). Ponowne wejście mapy w viewport
  odtwarza animację (replay). Powrót do Herda scrollem w obrębie sekcji pokazuje pinezkę przenikaniem, bez spadania.

### 2026-12-09 · Locations: nowa grafika Herda (pierwsza mapa sekcji) - ✅
- Prośba Piotra: podmiana grafiki w warstwie `eGJ5ubBK1` (komponent locations-map, wariant Herd) na jego nowy plik z czerwoną pinezką.
- Plik `content/mapy/location-herd-v3-final-map.jpg` (2000 × 1296), punkt kadru 50% / 50% (pinezka). Cofnięcie: historia wersji Framera.

### 2026-12-08 · /prace IN SITU: opóźnienie Herda 100 → 200 px (oba breakpointy) - ✅
- Prośba Piotra: większy odstęp między górą mapy a górą wiersza „Rouen, France” (panel Herd), żeby przy scrollu w dół panel
  musiał pokonać dłuższą drogę, zanim się zatrzyma. Opóźnienie Herda +100 px wg wzoru z `framer-map.md` (tory, R, komórka,
  tor paska i kroki przesunięte o 100; travel paneli bez zmian). Cofnięcie: historia wersji Framera albo −100 tymi samymi wzorami.

### 2026-12-08 · Herd v2 (wersja Piotra 2000 × 1296) - cienie w środku kadru wzdłuż jego czerwonych pociągnięć
- Na obrazie przysłanym przez Piotra (jego wersja ryciny) dodane cienie: drogi pod drzewami, wyspy ronda, wiadukt, tory.
  Pierwsza wersja (cień dokładnie wzdłuż pociągnięć) odrzucona - „nie dokładnie tak jak namazałem, ma wyglądać naturalnie”.
  Teraz: pociągnięcia = tylko okolica; kształt cienia = sylweta dużych kęp koron przesunięta od światła (lewa-góra, jak
  cieniowanie koron), pada tylko na ziemię obok (droga, wyspy, tory), wygasa ku końcowi i poza wskazaną okolicą.
  Maska koron z `DUMP=cu.npy python3 -I tools/map-engrave-v2.py ...`.
  Kreska cieni w tym samym kierunku co cieniowanie koron w okolicy („\\”, zmierzone na obrazie), bez krzyżówki - głębiej = grubsza linia.
- Skrypt `tools/map-add-shadows.py`, maska `content/mapy/masks/herd2-edit-shadow-strokes.png`; pliki
  `content/mapy/location-herd-v2-edit-shadows.png` i `-layer.png` (same cienie, przezroczyste tło).

### 2026-12-08 · Herd v2 - osobna warstwa „same cienie koron” (kreski) - na prośbę Piotra
- `LAYER=tree-shadows python3 -I tools/map-engrave-v2.py ...` -> tylko kreski cienia na koronach drzew, ten sam kadr.
- Pliki: `content/mapy/location-herd-v2-tree-shadows.png` (1500 × 972), `@2x` (3000 × 1944), `-transparent@2x` (przezroczyste tło).

### 2026-12-08 · Rycina Herd v2 (pełny kadr) - poprawki Piotra (4 obszary + korony, fasady) - 🟡 (czeka na ocenę, nie we Framerze)
- Trawniki wokół domów: żółtozielona, jasna zieleń przy zabudowie = trawa (korony w zrzucie są niebieskozielone, ciemniejsze).
- Domy: próba ze „znakami domów” (jednolity symbol domu w miejscu każdego wykrytego) **odrzucona przez Piotra** - „wcześniej były
  lepsze”. Zostaje rysowanie płaszczyznami ze zdjęcia (felzenszwalb, cienki obrys); dodane tylko białe fasady.
- Prawa wieś: próba z 27 domami odrysowanymi ręcznie (wielokąty ścian i połaci) **odrzucona przez Piotra** („nie rysuj odręcznie
  tych domów”) - lista `TRACED_HOUSES` wyczyszczona, domy znów z płaszczyzn zdjęcia.
- Korony (prośba Piotra): nieregularny zarys (losowe harmoniczne + drobne kłaczki liści), korony zlewają się w kępy - wspólny
  obrys kępy, granice między koronami tylko przerywane (w dali rzadziej), obrys grubszy bliżej widza.
- Korony większe (przy dolnej krawędzi ok. 4x), na pierwszym planie (dolne ~60% lądu) prześwity między drzewami domknięte.
- Las zaznaczony przez Piotra na czerwono (maska `content/mapy/masks/herd2-forest.png`, lewy i prawy masyw): korony w stylu
  pierwszego planu w całym obszarze - z tyłu tylko odrobinę mniejsze (ok. 3/4) i odrobinę cieńszą kreską, bez prześwitów.
  W masce las wszędzie (też jasne polany w lewym górnym rogu).
- Obrys koron cieńszy płynnie (nie skokami): ok. 4 px z przodu -> ok. 2,2 px z tyłu (@2x), linie między koronami proporcjonalnie;
  im dalej, tym jaśniejszy obrys i tym więcej tonalnego kreskowania ze zdjęcia w koronach - korony przechodzą płynnie w krajobraz.
- (Cofnięte na prośbę Piotra - wszystkie dodatkowe cienie usunięte, wersja sprzed cieni.) Głębokie cienie: miejsca jak najciemniejsze ~12% lądu na zdjęciu, ale wpisane w rysunek - w każdej koronie
  tylko jej strona w cieniu (granica po kształcie korony, im ciemniej, tym większa część, nigdy cała), w lukach między koronami
  do samych obrysów; kreska w kierunku cieniowania koron, gęstsza i grubsza, krzyżówka tylko w najgłębszych. Bez dróg, domów, torów.
  (Pierwsza wersja - plamy krzyżówki w poprzek koron - odrzucona: „muszą naturalnie pasować do układu elementów”.)
- (Cofnięte na prośbę Piotra - zostaje wersja „cienie wpisane w kształty koron”.) Cienie stopniowane: ton cienia ciągły - kreska grubieje płynnie od jasnej strony korony do zacienionej,
  ciemność mieszana z sąsiednimi koronami (bez skoków jasna / ciemna korona), krzyżówka narasta tylko w najgłębszych;
  obszar cieni trochę większy (~17% najciemniejszego lądu), obrysy koron zawsze nad cieniem.
- Domy w oddali (9): miejsca odczytane ze zrzutu (`FAR_HOUSES`), w ich okienkach te same płaszczyzny ze zdjęcia, tło dali bez zmian.
- Wiadukt: droga NAD torami - pomost z krawędziami i ścianą czołową rysowany na końcu, tory pod spodem (preset herd2).
- Korony: im bliżej, tym większe - przy dolnej krawędzi ok. 3x (wygładzanie i odstęp wierzchołków rosną z odległością).

### 2026-12-08 · Rycina Herd v2 (pełny kadr) - domy z uliczkami czytelne - 🟡 (czeka na ocenę Piotra, nie wstawiona do Framera)
- Piotr przysłał bliższy zrzut - to **wycinek tego samego zdjęcia** (nie nowy widok), pokazujący, gdzie mają być widać domy
  razem z drogami przy nich. Wycinek = oryginał od (171, 1) w skali 0,642 (dopasowanie wzorcem).
- `tools/map-engrave-v2.py`: „strefa zabudowy” (domy + ogródki) bez stempli koron - zdjęcie dzielone na płaszczyzny (ściany,
  połacie, ogródki) rysowane płaskim tonem kreskowania z obrysem; uliczki obu wsi odrysowane ze zrzutu (kolorem nie da się ich
  odróżnić od szarych dachów) jako czyste pasy z krawędziami, zasłaniane przez drzewa; trawa rozpoznawana po nasyceniu.
- Pliki `content/mapy/location-herd-v2-full-map-mono.png` i `@2x` podmienione. Preset `herd3` w skrypcie zostaje
  (render samego wycinka), ale jego pliki usunięte - to było nieporozumienie.

### 2026-12-08 · Rycina Herd v2 - pełny kadr, wierna zdjęciu (nowy skrypt) - 🟡 (czeka na ocenę Piotra, nie wstawiona do Framera)
- Uwaga Piotra do pierwszej wersji: nie odwzorowuje kształtów i topografii, ucina widok. Ma mieć wymiary zrzutu, bez przycinania,
  z niebem, horyzontem, wzgórzami, polami, domami, mniejszymi drogami i czytelną linią kolejową częściowo zasłoniętą drzewami.
- Nowy skrypt `tools/map-engrave-v2.py`: korony drzew w miejscu i wielkości prawdziwych koron (watershed), domy i drogi z masek
  koloru, pola pasami, niebo kreskami + linia horyzontu, tory rysowane z linii prowadzącej odczytanej ze zrzutu, pod koronami.
- Pliki: `content/mapy/location-herd-v2-full-map-mono.png` (1500 × 972) i `@2x` (3000 × 1944). We Framerze nadal pierwsza wersja.

### 2026-12-08 · Locations: placeholder Pełzaczy = drugie ujęcie miejsca Herd, bez znacznika - ✅
- Prośba Piotra: nowa rycina z jego zrzutu 3D Google Maps (to samo miejsce co Herd, Pont de la Mort, inne ujęcie) w stylu
  „map image (zoomed)”, na razie bez znaczników. Podmieniona na warstwie `rmK4CRaPb` (Pełzacze), punkt 50% / 45%.
- Plik `content/mapy/location-herd-v2-map-mono@2x.jpg`, skrypt `tools/map-engrave.py` (nowe opcje: bez znacznika, maska zabudowy
  `content/mapy/masks/herd2-village.png` - domy obrysowane, ogródki jako trawa). Zrzut z niebieskim odcieniem - balans bieli przed skryptem.
- Ujęcie jest szersze niż pierwsze, więc domy są mniejsze i mniej czytelne niż na rycinie Herd.

### 2026-12-05 · Locations: „See the work” widoczny, ale nieaktywny - ✅
- Prośba Piotra („pokaż przycisk, ale niech nie działa”): w każdym panelu oba przyciski. „See the work” bez linku (zwykły element,
  nie link) i z aria-disabled, do czasu podstron prac. Wygląd hover zostaje (jest w komponencie). Zmienia wcześniejszą decyzję o ukryciu.

### 2026-12-05 · Locations: nowy układ treści paneli (tytuł → miejsce → opis → przyciski) - ✅
- Prośba Piotra: w nagłówku sam tytuł, pod nim krótki opis, miejsce i dwa przyciski. Pokazane warianty na obrazkach; Piotr wybrał
  swój szkic dopracowany pod odstępy, **bez kreski** między opisem a przyciskami.
- Odstępy (siatka 4 px): nagłówek → miejsce 24 (padding body), miejsce → opis 12, opis → przyciski 32. Miejsce = pinezka + Caption
  (Muted). Opis nowym presetem **Location Description** (22/28, maks. 520 px) - Piotr wybrał większy opis niż 18 px.
- Przyciski: nowy komponent **Panel button** (Primary pełny Night / Secondary z ramką, wys. 40, padding 0 20, strzałki → i ↗).
  Teksty „See the work →” i „Open in Maps ↗”. Stary See on Map button i „See more” ukryte (nie usunięte).
- „See the work” **ukryty** do czasu podstron prac (decyzja Piotra) - dziś nie ma dokąd prowadzić. Słoneczny Stwór bez przycisku mapy
  (brak potwierdzonego linku). Numery 01-04 i fakty (Place, Year, Context, Material) ukryte na obu breakpointach.

### 2026-12-05 · Locations (DL): wszystkie panele jak Herd - ✅; zdjęcie pracy pod opisem - ❌ usunięte (Piotr: „usuń jednak te zdjęcia”)
- Prośba Piotra (screen panelu Herd, który sam przestylował): pozostałe panele tak samo - odstęp 20 px nad opisem, fakty tylko Place
  i Material. Pod krótkim opisem zdjęcie pracy (okładka z CMS Works, 160 px wys., kadr dobrany na rzeźbę). Tylko Desktop Large -
  na Desktopie panele mają pełne fakty i zdjęcie by się nie zmieściło w 400 px.

### 2026-12-05 · Przycisk „See on Map” bez ramki i paddingu - ✅
- Prośba Piotra. Ramka i padding usunięte; tło przezroczyste (wcześniej domyślne białe). Hover z ciemnym tłem bez paddingu wyglądałby
  jak zaznaczenie, więc zamieniony na przygaszenie (opacity 0,6). Title row DL nadal 53 px.

### 2026-12-05 · Przycisk „See on Map”: font jak „See more” + strzałka → - ✅
- Prośba Piotra. Preset links zamiast Footer Label (bez wersalików), po prawej cienka strzałka `arrow-right` z istniejącego zestawu ikon.
  Padding pionowy 6 → 4, żeby title row na DL został 53 px (inaczej trzeba by przeliczyć zakładkę 52 i tory).

### 2026-12-05 · Locations: przycisk „See on Map” zamiast miejsca w wierszu tytułu - ✅
- Prośba Piotra: w każdym panelu zamiast „place (baseline pad)” przycisk „See on Map”. Nowy komponent See on Map button
  (obrysowany, płaski, bez zaokrągleń - zgodnie z marką; hover odwraca kolory). Gotowy „Nav bar button outlined” ma wpisane na stałe
  „Contact”, więc się nie nadawał. Linki - te same mapy co „See more”. Słoneczny Stwór bez linku (kandydat w works.csv niepotwierdzony).

### 2026-12-05 · Locations v2 (DL): panele dokują kreska na kresce - ✅
- Prośba Piotra: niższy panel ma się zatrzymać tak, by jego line top była w tym samym miejscu co line bottom wyższego.
  Zakładka 48 → 52 px (wys. title row 53 − 1), sticky 209/261/313/365; tory i komórki przeliczone, sekcja nadal odjeżdża równo.
  Tylko Desktop Large (na Desktopie title row nie ma tych kresek).

### 2026-12-05 · Locations v2: kreski w title row jako ramki z wypełnieniem (DL) - ✅
- Prośba Piotra: kreski nad i pod wierszem tytułu w każdym panelu zamiast bordera mają być ramkami 1 px z wypełnieniem
  (ten sam kolor Night 35%). Wygląd bez zmian. Dotyczy Desktop Large - tylko tam title row miał border; na Desktopie kreska
  jest borderem panelu (do zmiany, jeśli Piotr zechce).

### 2026-12-05 · Locations v2: prawa kolumna startuje 250 px niżej (zamiast 100) - ✅
- Doprecyzowanie Piotra (screen ze strzałką nad Herdem): tylko prawa sekcja niżej, wyraźniej - opóźnienie 150 → **250 px**
  (+150 względem stanu sprzed zmian). Topy torów 324/…, komórki 2084, kroki +100, tor paska 1609. Lewa kolumna bez zmian.

### 2026-12-05 · Locations v2: prawa kolumna startuje 150 px niżej (zamiast 100) - zastąpione wpisem wyżej
- Prośba Piotra: prawa sekcja (panele) ma się pojawiać ok. 150 px niżej. Opóźnienie Herda względem napisu 100 → 150 px
  (D = 46 + 28 + 150 = 224): topy torów +50, komórki 1934 → 1984, kroki scrolla +50, tor paska 1459 → 1509. Oba breakpointy.
  Panele nadal stają na 209/257/305/353, a na końcu cała sekcja odjeżdża równo (wysokości torów bez zmian).

### 2026-12-05 · Locations v2: dogonienie Scroll Transformem, start poza ekranem - ❌ wycofane (Piotr: wróć do poprzedniego stanu)
- Piotr: prawa kolumna ma zaczynać ruch, zanim pojawi się na ekranie, żeby nie było widać startu. To wymaga ruchu innego niż
  scroll, więc (bez kodu) Scroll Transform na prawej kolumnie: y 100 → 0 w 10 krokach po 10 px, od ok. 960 px przed chwilą
  przyklejenia napisu do tej chwili. Panele wróciły do startu 74 px (Herd staje razem z napisem, równo z obrazkiem).
- Ryzyko: wcześniej Scroll Transform w tym projekcie bywał skokowy - małe kroki (10 px) + tween mają to wygładzić.

### 2026-12-05 · Locations v2: Herd staje 100 px scrolla po napisie (wariant 2) - ✅ (obecny stan, przywrócony)
- Wybór Piotra spośród opcji bez kodu (Scroll Speed odrzucony: działa bez końca, więc przyklejone panele dalej by się przesuwały).
- Panele startują 100 px pod górną krawędzią obrazka; napis z mapą stają pierwsze, Herd dojeżdża jeszcze 100 px scrolla i staje
  równo z obrazkiem. Czysto sticky, płynnie; komórki 1934, reszta wzorów w framer-map.md.

### 2026-12-05 · Locations v2: prawa kolumna dogania lewą (override) - ❌ wycofane
- Nagranie Piotra: kreska Herda cały czas równo z obrazkiem. Przyczyna: napis, obrazek i panele jadą razem ze scrollem, więc samo
  sticky nie zmieni odległości między nimi. Potrzebny ruch szybszy niż scroll.
- Scroll Transform w tym projekcie działa skokowo (zob. wcześniejsze wpisy), więc mały override kodu: prawa kolumna startuje 100 px
  niżej i płynnie dojeżdża w ostatnich 400 px przed przyklejeniem napisu. Ustawienie 74 px w panelach zostaje (to punkt docelowy).
- **Piotr: nie chce żadnych kodowych overridów** - override i plik `LocationsCatchUp.tsx` usunięte tego samego dnia. Kreska Herda
  znów jedzie równo z górną krawędzią obrazka. Efekt „dogonienia” bez kodu wymagałby Scroll Transform (wbudowany efekt Framera).

### 2026-12-05 · Locations v2: kreska Herda niżej, staje równo z obrazkiem mapy - ✅
- Piotr: zanim napis się zatrzyma, kreska Herda (i wszystko pod nią) ma być ok. 100 px niżej, a w chwili zatrzymania napisu -
  równo z górną krawędzią obrazka. Oba warunki naraz spełnia przesunięcie o dokładnie wys. nagłówka + odstęp = 74 px
  (przy 100 px kreska stanęłaby pod krawędzią obrazka). Nagłówek dostał stałą wys. 46 px, żeby to wyrównanie było identyczne
  na Desktop i DL. Panele wróciły do sticky 209/257/305/353 jak w v1.

### 2026-12-05 · Locations: wersja 2 - nagłówek i mapa po lewej, panele po prawej - ✅ (do oceny)
- Prośba Piotra: alternatywa, w której nagłówek stoi normalnie po lewej, pod nim mapa, a po prawej 4 panele.
- Wybory Piotra: kopia sekcji, stara ukryta (do przywrócenia); lewa kolumna (nagłówek + mapa + pasek postępu) przyklejona,
  panele nachodzą w zakładki jak dotąd; pasek postępu pod mapą.
- Sticky top 135 dobrany tak, by lewa kolumna (ok. 618 px) kończyła się na tej samej linii 753 px co wcześniej (mieści się na
  ekranie ok. 800 px). Szczegóły i wzory w framer-map.md.

### 2026-12-05 · Locations: w panelach jedno krótkie zdanie opisu - ✅
- Prośba Piotra: zamiast długich opisów w każdym panelu jedno krótkie zdanie, wpisane ręcznie (nie z CMS). Oba breakpointy.
  - Herd: „A herd of nine wild boars twisted from branches for La Forêt Monumentale in Rouen.”
  - Słoneczny Stwór: „A work on the Łąki Golędzinowskie meadows by the Vistula in Warsaw.”
  - Kłos: „A work on a riverside meadow by the Bug, on the Polish-Belarusian border.”
  - Pełzacze: „Abstract forms of sawmill offcut sticks crawling down the slopes of Babia Góra.”
- Zdania o Słonecznym Stworze i Kłosie opisują tylko miejsce (ze zrzutów map Piotra) - brak danych od artystki; do podmiany, gdy będą.
- Dawne teksty (archiwum): Herd „A herd of wild boars – four adults and five young – twisted from branches for the La Forêt
  Monumentale festival.” · Słoneczny i Kłos „TODO: short description of the work (from the artist).” · Pełzacze „A group of abstract
  forms crawling down the mountain slopes towards the village of Zawoja, with the Babia Góra range in the background. Made of sticks –
  offcuts from a local sawmill – during the Land Art Festival in Zawoja.”

### 2026-12-05 · Locations: odstęp napis ↔ kreska Herda 28 px - ✅
- Prośba Piotra (było 40). Na Desktopie gap paneli 40 nie pozwalał zejść niżej, więc gap 0 jak na DL; 28 px daje padding dolny intro.
  Teraz oba breakpointy mają te same liczby (komórka 1980, kroki, tory).

### 2026-12-05 · Locations: na końcu cała sekcja odjeżdża w górę równo - ✅
- Piotr: po ostatnim panelu cała sekcja ma iść w górę równo (wcześniej pasek, napis, mapa i panele odklejały się w różnych chwilach).
- Sticky odkleja się, gdy koniec rodzica dojdzie do dołu elementu - więc każdy element dostał własny tor zakończony tak, by
  wszystkie doły wypadały na wspólnej linii 753 px. Natywnie, bez efektów scrolla.

### 2026-12-05 · Locations: stały odstęp 40 px między napisem a Herdem - ✅
- Piotr: gdy Herd dojedzie na 40 px do „Discover the art on site”, odstęp ma się już nie zmieniać.
- Przyczyna: na DL gap paneli zmieniony na 0, a przyklejanie liczone dla 40 - napis stawał za wcześnie. Teraz padding dolny intro
  dopełnia gap do 40, a sticky top uwzględnia gap; przeliczone kroki i map cell na DL.

### 2026-12-05 · Locations: grafika lokalizacji Kłosa - ✅
- Ze zrzutu Piotra (łąka nad Bugiem, granica PL-BY). Bug ma kolor jak łąki, więc rzeka z maski (floodFill + korytarz), zapisanej w repo.
- Skrypt: gładkie powierzchnie bez faktury = pola/łąki (pasy), drzewa tylko tam, gdzie jest faktura. Znacznik wypada ok. 1/3 od lewej
  (kadr nie może iść dalej w lewo, a rzeka - ważny kontekst - jest po prawej).

### 2026-12-05 · Locations: grafika lokalizacji Słonecznego Stwora - ✅
- Ze zrzutu widoku 3D Google Maps od Piotra (Łąki Golędzinowskie, Warszawa) tym samym skryptem rycinowym co Herd.
- Skrypt `tools/map-engrave.py` rozszerzony: kadr, znacznik i obszary do wymazania jako argumenty; rozpoznaje wodę (Wisła - poziome
  kreski jak morze na mapie Europy) i suchą łąkę (pasy).

### 2026-12-05 · Locations: intro uproszczone do ramki + napisu - ✅
- Piotr: usunąć zbędne warstwy i ułożyć intro tak, by łatwo zmieniać odstęp do Herda bez psucia scrolla.
- Ramka intro → sam napis (sticky). Odstęp do Herda = padding dolny ramki (wysokość ramki stała, więc nic się nie przesuwa).
  Napis zmieniony na h2 (nagłówek sekcji; stary h2 jest ukryty). Copy „Across Europe” przeniesione do framer-map.md.

### 2026-12-05 · Locations: bez mapy Europy - od razu zdjęcie pierwszej pracy - ✅
- Piotr: nie pokazywać mapy Europy, zaczynać od zdjęcia Herda. Wariant Europa zostaje w komponencie (nieużywany).

### 2026-12-05 · Locations: Desktop dopasowany do Desktop Large - ✅
- Piotr: mniejszy Desktop ma wyglądać jak większy (panele po lewej, mapa po prawej, „Discover the art on site” zamiast nagłówka i intro).
- Ramka intro skrócona przez Piotra do 220 px - przeliczony sticky top (−51), żeby napis dalej zatrzymywał się razem z Herdem, oraz kroki scrolla.

### 2026-12-05 · Locations: wiersz tytułu „etykieta z mapy” we wszystkich panelach - ✅
- Piotr: miejsce na prawo od tytułu w każdym panelu (jak w Herd), ale ładniej. Wybrał wariant „Etykieta z mapy”: numer 01-04 +
  tytuł po lewej, miejsce wersalikami z rozstrzeleniem po prawej - jak podpisy krajów na rycinie mapy. Wszystko na jednej linii bazowej.
- Bez nowego presetu: numer i miejsce = Footer Label (Diatype 12, wersaliki, 0,1em), tytuł = Intro Quote 2 Piotra; tytuł wrócił do h3 na DL.
- Odrzucone: spis treści z kropkami, miejsce + współrzędne.

### 2026-12-05 · Locations (Desktop Large): napis „Discover the art on site” pchany przez Herd - ✅
- Piotr: napis ma ruszyć w górę razem z panelem Herd, gdy ten podjedzie na ok. 40 px, i zatrzymać się razem z nim (zamiast być zakrywany).
- Sposób natywny: intro w sticky ramce o ujemnym top - koniec ramki pcha napis, a sama ramka dokuje w chwili, gdy Herd dokuje.
  Tylko DL (Desktop zachowuje się jak dotąd). Kroki scrolla DL przeliczone (gap 40) - przy okazji naprawia przesunięcie o jeden panel.

### 2026-12-05 · Locations: pasek postępu pod mapą zamiast linku do Google Maps - ✅
- Piotr: zamiast „Open all locations in Google Maps ↗” pasek postępu jak w komponencie Sticky Scroll (ShowcaseProgress).
- 4 odcinki = 4 prace (intro „Across Europe” to pusty pasek), wypełnienie liczone od kroków scrolla, więc pasek i mapa zmieniają się razem.
- Uwaga: na Desktop Large Piotr przebudował sekcję ręcznie (nagłówek „Discover the art on site”, mapa po prawej, intro ukryte).
  Kroki scrolla są tam nadal liczone z panelem intro, więc mapa i pasek mogą przełączać się o jeden panel później - do sprawdzenia w Preview.

### 2026-12-04 · Locations v2: panele wjeżdżające na siebie zamiast rozwijanych rzędów - ✅
- Piotr: przełączanie rzędów scrollem było nieintuicyjne (scroll nic nie przesuwał, a coś się nagle rozwijało). Zasada: tekst
  przesuwa się ze scrollem 1:1, mapa zmienia się jako skutek.
- Teraz: mapa przyklejona po lewej; po prawej panele, wszystkie otwarte, sticky - każdy kolejny wjeżdża na poprzedni i zatrzymuje się
  48 px niżej, więc z poprzednich zostaje kreska + tytuł (zakładki). Na końcu widać listę 4 tytułów nad Pełzaczami, potem odjazd i stopka.
- Bez rozwijania i bez klikania w zakładki (decyzja Piotra). Link „Open all locations” przeniesiony pod mapę.
- Na start panel „Across Europe” z tekstem o pracach w różnych miejscach Europy (pomysł Piotra) przy mapie Europy; Herd zakrywa go w całości.
  Copy wprowadzenia to propozycja - do akceptacji Piotra / artystki.
- Mapa: przenikanie + lekki zoom (scale 1,5 → 1,35) przy zmianie wariantu.
- Poprawka (Piotr: „obrazki z mapą uciekają ku górze”): komórka mapy ma stałą wysokość równą kolumnie paneli (przy 1fr się nie rozciągała).
- Nagłówek „Explore the locations of the works in person” też zatrzymuje się na ekranie (sticky pod paskiem), z większym
  oddechem: 64 px nad i 48 px pod (prośba Piotra). Panele i mapa dokują teraz na 209 px, panele skrócone z 440 do 400 px,
  żeby cały stos (4 zakładki + Pełzacze) mieścił się na ekranie ok. 800 px.

### 2026-12-04 · Works `/prace`: sekcja Locations przebudowana na mapę + 4 rozwijane rzędy - ✅
- Prośba Piotra (makieta „pasek view-switch-bar → napis → dwie kolumny”). Zamiast 4 przyklejanych kart IN SITU: nagłówek
  „Explore the locations of the works in person”, po lewej mapa, po prawej 4 rzędy (tytuł + miejsce + strzałka) z dropdownem.
- (Zastąpione wersją 2 - patrz wpis wyżej.) Decyzje Piotra (pytania przed zmianą): start = mapa Europy, rzędy zwinięte; otwarty tylko jeden rząd, ponowny klik wraca do Europy;
  **scroll przełącza projekty** podczas przyklejenia (Europa → Herd → Słoneczny Stwór → Kłos → Pełzacze, ok. 2000 px scrolla);
  w dropdownie treść z dawnych kart (opis, fakty, See more), karty usunięte; pod rzędami link „Open all locations in Google Maps”.
- Miejsca: Słoneczny Stwór „Warsaw, Poland”, Kłos „Polish-Belarusian border” (podane przez Piotra 2026-12-04).
- Mapa Europy narysowana od zera z Natural Earth (domena publiczna) w stylu ryciny jak „map image (zoomed)” - nie kopia zrzutu
  Google (prawa autorskie). Grafiki lokalizacji prac na razie = placeholder Herd.
- Tylko natywne funkcje Framera: komponent z wariantami + Set Variant + Scroll Variant (onScrollTarget) + sticky.
- ⚠ Do sprawdzenia w Preview: moment przełączania wariantów przy scrollu (canvas nie pokazuje sticky ani scrolla).
- Cofnięcie: historia wersji Framera (plan bez branchy).

### 2026-12-04 · Works `/prace`: breakpoint Desktop wygląda jak Desktop Large Primary - ✅
- Prośba Piotra: Desktop `tGNBX0wX_` (≤ 1439 px, primary, 1200 px) dostosować do Desktop Large Primary `VtETNlscV` (≥ 1440 px):
  te same paddingi, odstępy i ustawienia stacków, włączyć elementy widoczne tylko na Desktop Large.
- Wartości z Desktop Large przeniesione na Desktop (primary): works-main padding 0/60 + center; Content gap 0, center, max 1520;
  intro padding-top 80, max 1400; etykieta „Projects” preset Heading 3, gap 12; zdanie intro max 773; ramka `US1iUm93C` gap 60,
  overflow visible; view-switch-bar gap 24, center, 1fr; works-columns gap 40, padding-bottom 240, bez max-width;
  kolumny gap 120 (kolumna 2 bez górnego paddingu 20); karty IN SITU (inner) gap 40.
- Włączone na Desktop: navi `Cxpmcf8o_`, sekcja **locations / IN SITU** `zkj25_yK3`, bar-line `lCdx85ZNZ`, ramka `kOSJ_20T5`.
- Nadpisania na Desktop Large zostały (mają teraz te same wartości) - przy kolejnych zmianach warto zmieniać primary.
- Cofnięcie: historia wersji Framera (projekt bez branchy).

### 2026-12-02 · Strona 404: rysunek „Herd” - jedno duże stworzenie i dwa małe - ✅
- Prośba Piotra: na rysunku Herd było tylko jedno stworzenie. W `ArtworkMorph404.tsx` (wpis `herd`, ramka 110 × 100) są teraz
  trzy kopie tego samego rysunku: duże (skala 0,72) z tyłu po prawej i dwa małe (0,40 i 0,36) z przodu, wszystkie patrzą w lewo.
- Zmiana: cały rysunek odbity lustrzanie (x -> 110 - x), stworzenia patrzą w prawo; duże jest teraz po lewej z tyłu.
- Animacja (faza „hold”): ogonki (kreska sw 1.5) kołyszą się ±16° wokół nasady, takt 0,8 s, każde zwierzę w innej fazie.
  Głowa dużego (x > 55, y < 55, szyja w (57, 44)): 0,5-1,1 s zwraca się ku lewemu małemu (skrót w poziomie do 80% = obrót
  do widza + 5° w dół), 1,8-2,4 s ku prawemu małemu (12° w dół, pysk w prawo w dół), 3,0-3,6 s wraca.
- Małe odwzajemniają spojrzenie w tym samym czasie: lewe (szyja 51,5/85,9) przy pierwszym zwrocie, prawe (szyja 96/84,6)
  przy drugim - głowa unosi się o 10° i skraca do 85% (zwrot w górę w lewo, ku dużemu).
- **Zmiana (zastępuje zwroty głów powyżej - wyglądały źle):** wszystkie trzy świnki co 6 s unoszą się o 3 j. (skala rysunku
  źródłowego; 0,5-1,1 s w górę, do 3,0 s w górze, 3,6 s z powrotem), stopy zostają w miejscu, nogi się wydłużają
  (punkty od y 56 do 70 źródła przesuwają się proporcjonalnie). Ogonki bez zmian.
- Przywrócone ruchy głów (Piotr chciał je zachować; źle wyglądał tylko skrót w poziomie), teraz bez skrótu, razem
  z unoszeniem: duża pochyla pysk w dół o 6° (ku lewemu małemu, 0,5-1,8 s), potem o 12° (ku prawemu, 1,8-3,0 s);
  lewe małe unosi głowę o 10° przy pierwszym, prawe przy drugim; powrót do 3,6 s. Pola: `hr` unoszenie, `ha`/`hb` głowy.
- Wyjście z Herd (splot do kolejnej pracy, np. po kliknięciu The All-Nourisher): kształt przesuwa się w prawo (do ok. 5 j.
  w 1/3 splotu, potem wraca) z drobnymi podskokami kroków - wygląda, jakby stado ruszyło w prawo. `memory.slug` pamięta
  poprzednią pracę.
- Ikona w repo (`content/ikony/herd.svg`) i w Figmie nadal ma jedno stworzenie - rysunek na 404 celowo się różni.

### 2026-12-02 · Strona 404: osobne duże nagłówki dla każdej pracy - ✅
- Teksty od Piotra (warstwy „headline - <tytuł>” w `wajfB1Psj`, preset 404 Headline), `\n` = złamanie wiersza:
  Sun Creature „Darkness aside, / *Sun Creature* shows the way” (bez zmian); Rain Dance „Reed-woven beast, / One drop of
  rain.”; Herd „A pack of timber boars / crosses your path”; The All-Nourisher „The Mother – / wise, calm and kind”;
  Singers from Cered „Mythical Creatures / flow in the wind”; Owl Spirit „You’re close, / the wise owl calls”;
  Ear of Grain „The totem is the sign / of your place in time”; To Myself „At last, / you found yourself.”
- Kursywa tylko w Sun Creature (jak w makiecie). Myślnik w The All-Nourisher jako półpauza „–”; końcowe przecinki
  z listy (1., 3.) pominięte. Tekst zmienia się przez `tree.patch(id, { text })` - „\n” tworzy TextLineBreak.

### 2026-12-02 · Strona 404: pokaz skrócony do 8 prac - ✅
- Wyłączona New Species (`nowy-gatunek`, zostaje w CMS, usunięta warstwa nagłówka). Kolejność 1-8: Sun Creature, Rain Dance,
  Herd, The All-Nourisher, Singers from Cered, Owl Spirit, Ear of Grain, To Myself (w kółko). Licznik „01 / 08”.

### 2026-12-02 · Strona 404: wszystkie animacje rysunków w pętli - ✅
- `ArtworkMorph404.tsx`: animacje fazy „hold” liczą czas od osobnego zegara `a0` (start pracy), a nie od `t0` (zegar
  autoplay, który przy najechaniu kursorem stoi). Dzięki temu przy pauzie (hover) i przy dłuższym „Hold” wszystko się
  powtarza: Singers (oddech), Owl (przechył + mrugnięcie + otrzepanie, 4 s), Sun (spojrzenie, 4,4 s), To Myself (5 s),
  Rain Dance (2 takty + 3 s przerwy, 6,2 s), Herd (ogonki ciągle, spojrzenia co 6 s), The All-Nourisher (prosięta
  podchodzą i wracają, 8 s). Wygaszanie tańca/ogonków przed przejściem liczone od zegara autoplay.

### 2026-12-02 · Strona 404: The All-Nourisher - wymiona - ✅
- W rysunku `wszechkarmicielka` w `ArtworkMorph404.tsx` falista kreska przez środek brzucha (y 26) zastąpiona wymionami:
  6 zaokrąglonych płatów wzdłuż dolnej części brzucha (x 29-77, y 33-36,6), każdy z krótkim sutkiem (do y 37,9).
- Korekta: wymiona 1,5 j. wyżej (y 31,5-35,1, sutki do 36,4). Prosięta dostały malutkie zakręcone ogonki po lewej, na środku wysokości owalnego tułowia
  (osobna ścieżka sw 1.35). Animacja (bez powtarzania): od 1,6 s prosięta idą do wymion w trzech krokach (po 0,45 s, co
  0,6 s, z małym podskokiem) i zostają tam do przejścia. Każde po swojej linii (`PIGLETS` [x, y, dx, dy]): dwa lewe w górę
  i lekko w prawo (+4, +2), środkowe prosto w górę, dwa prawe w górę i lekko w lewo (-2, -4); dy -4. Wcześniejsze wersje
  (wydłużone nogi; pętla 8 s) odrzucone.
  Ikona w repo (`content/ikony/wszechkarmicielka.svg`) i w Figmie bez zmian.

### 2026-12-02 · Strona 404: Rain Dance tańczy - ✅
- `ArtworkMorph404.tsx` (stała `DANCE`): w fazie „hold” ręce i nogi (kontury + ich kreskowanie) kołyszą się wokół stawów
  w takt 1,6 s: ręce do ±12° (unoszą się i opadają razem), nogi do ±6° (w przeciwfazie do rąk). Taniec wchodzi przez 0,6 s
  i wygasa w ostatnich 0,5 s przed kolejną pracą. Przy stawie obrót słabnie, żeby kończyny nie odrywały się od tułowia.
  Konczyny rozpoznawane po punkcie startu konturu, kreskowanie po obszarze. Wyłączone przy reduced motion.
- Korekta: taniec w pętli 6,2 s (start po 0,3 s) = 2 takty po 1,6 s ruchu, potem 3 s przerwy (wcześniej ruch ciągły,
  ok. 3 powtórzenia na pokaz). Wejście i wyjście z ruchu wygładzone (0,3 s).
- Podczas tańca z góry spadają krople deszczu: 14 krótkich skośnych kresek (krycie 0,55, x 18-105 w viewBox), pojawiają się
  i gasną razem z ruchem (0,4 s). Rysowane osobno, poza splotem - nie biorą udziału w przejściach.

### 2026-12-02 · Strona 404: To Myself wskazuje „Go Home” - ✅
- `ArtworkMorph404.tsx` (stała `POINT`): jej prawa ręka (po lewej patrząc od frontu) w fazie „hold” unosi się o 120° wokół
  barku (15, 32) i wskazuje lewy górny róg (0,6-1,2 s), trzyma do 3,2 s, opada do 3,8 s. Przy barku obrót słabnie, żeby ręka
  nie odrywała się od tułowia. W pętli co 5 s (ręka + podkreślenie, potem 1,2 s przerwy).
- Korekta: pierwsza wersja robiła nienaturalne wgniecenie przy barku. Teraz obrót wokół (15, 30): ręka obraca się sztywno,
  łuk barku stopniowo (do 85%, żeby bark się unosił), a bok tułowia pod pachą lekko podąża (do 35%). Wariant sprawdzony
  w lokalnym renderze SVG (te same próbki co komponent). Drobna kreska na wskazującej ręce znika, gdy ręka się unosi
  (wzór od Piotra: podniesiona ręka gładka, spód płynnie przechodzi w bok tułowia). Warianty 135° i mocniejsze podążanie
  boku dawały garb na tułowiu - odrzucone.
- Gdy ręka wskaże, pod tekstem „Go Home” rysuje się od lewej do prawej linia 1 px (1,2-1,7 s), znika przy opuszczaniu ręki.
  Komponent sam znajduje na stronie element z tekstem dokładnie „Go Home” i ustawia mu `background-image` (gradient) -
  **zmiana tekstu przycisku zepsuje to powiązanie** (trzeba poprawić `goHomeText()`). Wyłączone przy reduced motion.

### 2026-12-02 · Strona 404: Sun Creature spogląda w prawy dolny róg - ✅
- `ArtworkMorph404.tsx` (stała `LOOK`): w fazie „hold” (własny cykl 4,4 s = 2 s ruchu + 2,4 s przerwy; pierwszy ruch po 2 s od wejścia, żeby zmieścił się przed przejściem przy „Hold” 4 s) głowa-słońce (kontury z y <= 46) obraca się
  o 7° zgodnie z ruchem wskazówek wokół szyi (26, 42), a twarz (elementy w środkowym kole) dodatkowo przesuwa się o
  (1,3; 1,1) w prawo w dół, jak spojrzenie. Obrót 0,5 s, przytrzymanie 1 s (wcześniej 1,5 s), powrót 0,5 s. Wyłączone przy reduced motion.
- Dopisane: gdy głowa dojdzie do końca obrotu, przycisk następnej pracy (warstwa **`next`** `j8Lq4KEXz` w 404-bar - tytuł +
  strzałka) na 0,6 s powiększa się do ~110% (scale 1.096; wcześniej 1.12) (CSS transition 0,3 s, od prawej krawędzi). Komponent szuka go po
  `data-framer-name="next"` - **nie zmieniaj nazwy tej warstwy**.
- Korekta: puls spokojniejszy i dłuższy - CSS transition 0,7 s (cubic-bezier 0.45, 0, 0.25, 1), powiększony od 0,4 do 1,5 s
  cyklu (wcześniej 0,3 s / 0,6 s). Na powiększeniu pod tytułem rysuje się linia 1 px od lewej do prawej, przy pomniejszaniu
  znika od prawej do lewej (background-size na tekście w warstwie `next`).

### 2026-12-02 · Strona 404: Owl Spirit mruga, To Myself na końcu - ✅
- `ArtworkMorph404.tsx` (stała `BLINK`): oczy sowy (małe zamknięte kontury, wys. < 8) w fazie „hold” co ok. 2,6 s mrugają -
  przez 0,3 s spłaszczają się do kreski i otwierają. Wyłączone przy `prefers-reduced-motion`. Widać tylko w Preview / na stronie.
- Dopisane: przed mrugnięciem głowa (kontury nad szyją) przechyla się w lewo o 10° wokół szyi (35, 47). Cykl 4 s (wcześniej 3,4 s - przerwa za krótka), start po 0,6 s:
  przechył 0-0,4 s, mrugnięcie 0,7-1,0 s (z przechyloną głową), powrót 1,0-1,4 s. Przy „Hold” 4 s wypada jeden taki cykl na pokaz.
- Dopisane: po powrocie głowy (2,0-2,9 s cyklu) sowa „otrzepuje piórka” - tułów (bez głowy i linii ziemi) lekko ściska się
  do środka (max 4%) i drobno drży (max 0,35 j., kreski piór naprzemiennie); stopy zostają w miejscu, efekt rośnie ku górze.
- Korekta: drżenie do 0,5 j.; kontur brzucha przy ściśnięciu spłaszcza owalne boki (najmocniej w połowie wysokości, do 9%);
  kreski piór „gotują się” słabiej (15% boil i wobble - najpierw 40%, nadal za dużo), żeby mniej się wiły.
- Kolejność pokazu 1-9: Sun Creature, Rain Dance, Herd, The All-Nourisher, Singers from Cered, Owl Spirit, Ear of Grain,
  New Species, To Myself (w kółko).

### 2026-12-02 · Strona 404: Singers from Cered - ruchome tułowie („ręce”) - ✅
- W `ArtworkMorph404.tsx` (stała `BREATHE`) trójkątne tułowie śpiewaków w fazie „hold” płynnie unoszą i opuszczają boki
  (ok. 3 s na cykl, zawsze wraca do kształtu wyjściowego przed przejściem do następnej pracy). Ruch = obrót wokół czubka pod
  głową: zewnętrzne boki (grubsza kreska) o `ROT` = 0,7 rad (ok. 40°) w górę na boki, jak ręce; linie wewnętrzne obracają się
  proporcjonalnie do swojego kąta (wachlarz), więc zostają proste i wychodzą z tego samego punktu. Linie tułowia nie mają
  „gotowania” (boil), żeby się nie wiły. Wyłączone przy `prefers-reduced-motion`. Widać tylko w Preview / na stronie.
- Pierwsza wersja (skalowanie +30% w poziomie) była za słaba, a linie wewnętrzne za bardzo drgały - zmienione na prośbę Piotra.
- Korekta: `ROT` zmniejszony do 0,45 rad (ok. 26°) - 0,7 szło za bardzo na boki. Linie wewnętrzne nie są już idealnie
  proste: w ruchu lekko gną się w łuk (do 2,2 j., jakby nie nadążały za rękami) i delikatnie drżą (60% boil, słabnie przy
  czubku). Zewnętrzne boki dalej bez drżenia.
- Korekta 2: `ROT` = 0,36 rad (ok. 21°, o 20% mniej). Linie wewnętrzne przy rozchyleniu subtelnie się wydłużają i wracają
  do pierwotnej długości przy zwężaniu: środkowa o 10%, kolejne coraz mniej, skrajne o ok. 4%.
- Korekta 3: przy pełnym rozchyleniu robiła się pusta luka między bokiem a najbliższą linią wewnętrzną. Każdy bok ma teraz
  ukrytą pod sobą cienką kopię (`anc[2] = 2`), która przy rozchylaniu wysuwa się z krawędzi do środka (obrót 75% zamachu
  boku) i chowa się z powrotem przy zwężaniu. Długość: 98% boku w spoczynku, rośnie do 104% w szczycie (wcześniej stałe 94% - za krótkie).

### 2026-12-02 · Strona 404: pokaz skrócony do 9 prac - ✅
- Wyłączone dodatkowo: Crawlers (`pelzacze`) i The Nursing Mother (`karmiaca`) - zostają w CMS, usunięte ich warstwy nagłówka.
  Kolejność 1-9: Sun Creature, Rain Dance, Herd, The All-Nourisher, Singers from Cered, Owl Spirit, To Myself, Ear of Grain,
  New Species (w kółko). Licznik „01 / 09” (suffix z zerem wiodącym, jak numer bieżącej pracy). Cel „ok. 10 prac” osiągnięty.

### 2026-12-02 · Strona 404: pokaz skrócony do 11 prac - ✅
- Wyłączony dodatkowo Billboard (zostaje w CMS, usunięta też jego warstwa nagłówka). Kolejność 1-11: Sun Creature,
  Rain Dance, Herd, The All-Nourisher, Crawlers, The Nursing Mother, Singers from Cered, Owl Spirit, To Myself, Ear of Grain,
  New Species (w kółko). Licznik „01 / 11”.

### 2026-12-02 · Strona 404: pokaz skrócony do 12 prac - ✅
- Wyłączona dodatkowo Reclining Goddess (zostaje w CMS, usunięta też jej warstwa nagłówka). Kolejność 1-12: Sun Creature,
  Rain Dance, Herd, The All-Nourisher, Crawlers, The Nursing Mother, Singers from Cered, Owl Spirit, To Myself, Ear of Grain,
  Billboard, New Species (w kółko). Licznik „01 / 12”.

### 2026-12-02 · Strona 404: pokaz skrócony do 13 prac - ✅
- Wyłączone dodatkowo: Trace, Kroppemaan, Mr and Mrs Sponge (zostają w CMS). Kolejność 1-13: Sun Creature, Rain Dance, Herd,
  Reclining Goddess, The All-Nourisher, Crawlers, The Nursing Mother, Singers from Cered, Owl Spirit, To Myself, Ear of Grain,
  Billboard, New Species (w kółko). Licznik „01 / 13”.

### 2026-12-02 · Strona 404: pokaz skrócony z 22 do 16 prac - ✅
- Piotr chce ok. 10 prac w pokazie 404. Wyłączone (nie usunięte z CMS): Planetnik, Little Flames, Animal, Leaves,
  Reconstruction of a Tree, Whirling - pole „404 no.” = 0, puste Previous / Next, usunięte ich warstwy w 404 headlines.
- Nowa kolejność 1-16: Sun Creature, Rain Dance, Herd, Reclining Goddess, The All-Nourisher, Crawlers, The Nursing Mother,
  Singers from Cered, Trace, Owl Spirit, Kroppemaan, To Myself, Ear of Grain, Mr and Mrs Sponge, Billboard, New Species
  (w kółko). Licznik „01 / 16”. Trace zostaje do decyzji Piotra.
- Jak wyłączyć kolejną pracę: w CMS „404 no.” = 0 i wyczyścić jej Previous / Next, przepiąć Next poprzedniej i Previous
  następnej, przenumerować, zmienić sufiks licznika (`CuqR7Lmf7`), usunąć warstwę w 404 headlines.

### 2026-12-02 · Strona 404: duże zdanie jako zwykły tekst, nie z CMS - ✅ (zastępuje część wpisu niżej o polu CMS)
- Piotr: w CMS kursywa wychodziła złym fontem (Framer nie pozwala nadać fontu fragmentowi tekstu z CMS) - zdanie ma być zwykłym
  tekstem pisanym ręcznie, osobnym dla każdej pracy.
- Ramka **404 headlines** `wajfB1Psj` w elemencie listy: 22 warstwy tekstu, każda widoczna przy swojej pracy (Current work = slug).
  Na start wszędzie „Darkness aside, *Sun Creature* shows the way”. Kursywa to fragment z fontem Instrument Serif Italic.
- Usunięte: pole CMS „404 headline”, warstwa związana z CMS i własny kod z obejściem kursywy.

### 2026-12-02 · Strona 404: układ przeniesiony z makiety Figmy (`570:346`) - ✅
- Prośba Piotra: 404 ma wyglądać jak makieta „Frame 1” w Figmie „E.D. Web”. Zrobione: duże, prawie niewidoczne „404” w tle
  (biel 4%), „PAGE NOT FOUND” na środku paska u góry (h1), duże zdanie po lewej na środku wysokości, pod tytułem pracy krótka
  kreska i jedna linia meta (rok · miejsce · materiał). Wymiary przeskalowane z makiety 1440 na breakpoint 1200 (×0,83).
- **Duże zdanie jest polem CMS „404 headline”** (formatted text), bo Piotr chce mieć inne zdanie dla każdej pracy. Na razie we
  wszystkich 27 pracach ten sam tekst „Darkness aside, *Sun Creature* shows the way” (kursywa = znacznik italic).
- Opis pracy (Short text) ukryty, bo nie ma go w makiecie (pole w CMS zostaje). Hamburger w pasku został (komponent navi-top).
- Kursywa w polu CMS renderowała się zastępczym groteskiem (także w Preview - screen Piotra). Framer nie pozwala nadać fontu
  fragmentowi tekstu z CMS, a preset nie ma ustawienia kursywy. **Obejście:** 404 headline ma Element ID `headline-404`, a własny
  kod strony **„404: kursywa w 404 headline”** `W5j5XItDl` (Head End, tylko `/404`) ładuje kursywę Instrument Serif z Google Fonts
  i ustawia ją dla `em`/`i` w tym elemencie. Działa tylko w Preview / na opublikowanej stronie, na canvasie nadal widać zły font.

### 2026-12-02 · Strona 404: nowy układ sekcji z pracą - makieta w Figmie - 🟡 (do przeniesienia do Framera)
- Piotr wybrał układ (na bazie propozycji A-E): nagłówek „404” obok „PAGE NOT FOUND” w poziomie; pod spodem tytuł pracy
  (Instrument Serif ~40 px), miejsce wersalikami (szare), opis (Diatype 16 px, prawie biały); **bez tabeli** i bez tytułu PL.
- Makieta 1440 × 900: Figma „E.D. Web”, strona „grafiki”, ramka **404 - Desktop 1440** `570:221`
  (Inter zamiast ABC Diatype, bo Diatype nie ma w Figmie; logo z `545:2`, rysunek z „Ikony prac (SVG)” `551:3`).

### 2026-12-02 · Strona 404: uproszczona struktura warstw - ✅
- Piotr: poprzednia struktura była nielogiczna (7 poziomów, dwie listy CMS, puste ramki). Nowa: jedna lista CMS, której jedyny
  element wypełnia ekran; w nim stack: nagłówek → 404-info (tytuł, opis, tabela; 1fr, wyśrodkowany między nagłówkiem a paskiem);
  rysunek i pasek jako absolute w tym samym elemencie (te same dane, bez drugiej listy). Szczegóły i ID w framer-map.md.
- Decyzje Piotra: tytuł = środek między nagłówkiem a paskiem; rysunek skaluje się z wysokością okna (68vh, prawa połowa);
  polski tytuł usunięty z układu (zostaje w CMS); na telefonie tabela ukryta, kolejność nagłówek → rysunek → tytuł i opis → pasek.
- Usunięte: 404-stage, 404-row, caption space, space above title, ramki bez nazw, osobny pasek telefonu, druga lista paska,
  zmienna Leaving work.

### 2026-12-02 · Strona 404: pasek 404-bar jako element absolute poza elementem listy - ✅
- Piotr wyniósł 404-bar poza 404-work (bezpośrednio w 404-main) i ustawił absolute (dół, 24 px po bokach). Poza listą CMS pasek
  tracił dane („Text”, „NAN / 22”) i akcje.
- **Rozwiązanie:** pasek jest elementem własnej listy CMS **404-bar-list (absolute)** `u9GYs3Dbr` (Works, limit 1, filtr Key =
  Current work); to lista jest absolute (left/right 24, bottom 0, z-index 1). Teksty, licznik i akcje przepięte na tę listę.
  Obie listy słuchają tej samej zmiennej strony, więc zmieniają się razem. Na telefonie lista ukryta (tam działa pasek pod podpisem).
- 404-stage ma dolny odstęp 138 px (miejsce po pasku), więc rysunek zachował rozmiar.
- Przy okazji: na telefonie ramka z tytułem i opisem (nowa, 1fr) zwijała się do 0 - ustawiona na wysokość auto. Nagłówek
  „404 / Page not found” jest teraz w „space above title”, które na telefonie jest ukryte (do decyzji Piotra).

### 2026-12-02 · Strona 404: linie 404-bar tej samej długości co kreska nawigacji - ✅
- Navi-line w navi-top jest absolute z odstępem **24 px** od krawędzi na każdym breakpoincie; linie paska kończyły się na krawędzi
  treści (56 / 20 / 12 px).
- Desktop: 404-work padding boczny 24, a nagłówek, row i teksty paska mają po 32 px wewnątrz (treść dalej na 56 px, linie od 24 px).
  Tablet: wszystko na 24 px (treść przesunięta o 4 px, równo z logo). Telefon: pasek w ramce **404-bar (phone) wrap** `uk9Uir7ID`
  z odstępem 12 px (linie 24 px od krawędzi).

### 2026-12-02 · Strona 404: tytuł pracy zawsze na środku wysokości ekranu (wariant 1 „scena na cały ekran”) - ✅
- Prośba Piotra: stack z tytułem (`titles` `bk02zcm9H`) zawsze w połowie wysokości ekranu; rysunek ma zostać tej samej wielkości;
  na telefonie układ jak na jego szkicu (jeden ekran: nagłówek, rysunek, wyśrodkowany tytuł i opis, pasek na dole).
- **Desktop / tablet:** odstępy przeniesione z 404-main na element listy (404-work: 136/56/24/56, tablet 120/20/40/20).
  W 404-work: nagłówek → **404-stage** `v2m9t5hbP` (row + pasek, gap 60 jak wcześniej, więc rysunek bez zmian; w row pusta
  kolumna **caption space** `zg0iqOvzc` w miejscu podpisu) → **404-caption** jako kolumna absolute na całą wysokość ekranu
  (left 56 / tablet 20, szer. 544 / 300, bez kliknięć). W środku: **space above title** `Ee_KUxL2J` (1fr) · titles ·
  **below title** `Ji_oEExSG` (1fr, padding góra 60, w nim opis i tabela). Równe 1fr nad i pod = tytuł na osi ekranu.
- **Telefon:** 404-main 100vh; kolejność: nagłówek → rysunek (wypełnia) → tytuł i opis wyśrodkowane (oryginał i tabela ukryte)
  → pasek (phone) na dole.

### 2026-12-02 · Materiały „Kłosa” i „Państwa Gąbczaków” w CMS są tymczasowe - ✅
- Piotr: materiały wpisane w CMS „Works” (pole Materials) dla tych dwóch prac są robocze, do podmiany na dane od artystki.
- Nie traktować ich jako potwierdzonych faktów (np. w alt-tekstach, opisach, tłumaczeniu PL). Wpis w backlogu i w `content/works.csv` (notes).
- Przy okazji: projekt nie ma jeszcze wersji językowej PL we Framerze; „Materials” jest tylko po angielsku.

### 2026-12-01 · Strona 404: poprawka mignięcia rysunku przy zmianie pracy - ✅
- Nagranie Piotra: po kliknięciu „następna” rysunek na chwilę znikał / pokazywał inny kształt i dopiero potem się przekształcał.
- Przyczyna: element listy CMS tworzy się od nowa, a nowa kopia komponentu przez pierwszą klatkę brała nieaktualny kształt
  (zapamiętywany dopiero przy usuwaniu starej kopii, czyli za późno) albo gotowy rysunek docelowy.
- Poprawka w `ArtworkMorph404.tsx`: kształt na ekranie zapisywany w każdej klatce; przy pierwszym wejściu na stronę rysunek
  od razu stoi (bez wyrastania z ziemi).

### 2026-12-01 · Strona 404: zwykłe przenikanie podpisu zamiast animacji wysuwania - ✅ (zastępuje 3 poprzednie wpisy o animacji tekstów)
- Piotr: animacja wysuwania (maski, komponent 404 Caption z wariantami, zegar w kodzie) „wszystko popsuła” - usunięta w całości
  (komponent 404 Caption, zmienne Caption phase / Next tick / Prev tick, zdarzenia Text out / Swap / Text in).
- **Teraz:** standardowe przenikanie. Podpis bieżącej pracy (`content` `R11PtPCV8`) ma Appear on mount: opacity 0 → 1.
  Nad nim nakładka **404-caption (previous, fades out)** `G2QGDxOlO` (lista CMS, filtr Key = **Leaving work**) z podpisem
  poprzedniej pracy: opacity 1 → 0. Oba: tween 0,7 s, krzywa [0.4, 0, 0.2, 1], bez przesuwania.
  Aktualizacja (prośba Piotra): pojawianie się podpisu wydłużone do 1,1 s. Nakładkę z poprzednim podpisem Piotr usunął ręcznie
  we Framerze - zostaje samo płynne pojawianie się nowego podpisu (zmienna Leaving work jest nadal ustawiana, ale nieużywana).
- Kliknięcia w pasku i zdarzenia rysunku (Next / Previous) od razu: Leaving work ← Key bieżącej pracy, Current work ← Key sąsiedniej.
- Komponent rysunku wrócił do prostej wersji (zdarzenia Next / Previous, postój 4 s).

### 2026-12-01 · Strona 404: zegar sekwencji tekstów w komponencie rysunku - ✅ (poprawka)
- Piotr: tekst zmieniał się bez animacji. Przyczyna: opóźnienia (`delay`) w natywnych akcjach Set Variable nie działały -
  out / below / in wykonywały się naraz.
- **Teraz:** przyciski paska natywnie przełączają zmienne strony **Next tick** / **Prev tick** (negacja). Komponent
  ArtworkMorph404 widzi zmianę (kontrolki Next tick / Prev tick) i odmierza czas: zdarzenie **Text out** (od razu) →
  **Swap next / Swap prev** po „Text out (s)” = 0,8 s (Current work ← Key sąsiedniej pracy + Caption phase = below) →
  **Text in** po „Text in delay” = 0,08 s od pojawienia się nowej pracy (Caption phase = in). Te same zdarzenia dla autoplay,
  kliknięcia rysunku i klawiszy ← →. Czas postoju pracy podniesiony do 4,5 s (sekwencja jest dłuższa).
- Animacje wariantów 404 Caption (In / Out / Below) bez zmian - nadal natywne.

### 2026-12-01 · Strona 404: animacja tekstów przebudowana na komponent z wariantami - ✅ (zastępuje wpis o nakładce „Leaving work”)
- Nagranie Piotra pokazało, że wersja z nakładką (stare i nowe teksty animowane jednocześnie) nachodziła na siebie
  przy różnym układzie wierszy i trwała ok. 0,5 s - za szybko.
- **Teraz:** komponent **404 Caption** `PAzMoN4Mt` (warianty **In** `EzW0jXRfs`, **Out** `BRQxni2gZ`, **Below** `rVYMYVEqk`;
  dane z CMS przez zmienne komponentu). Wariant zależy od zmiennej strony **Caption phase** (in / out / below).
- **Sekwencja akcji** (pasek prev/next i zdarzenia rysunku): Caption phase = out → po 0,75 s Current work = następna/poprzednia
  praca + Caption phase = below (bez animacji, teksty schowane) → po 0,82 s Caption phase = in.
- **Ruch:** Out = tween 0,7 s, [0.65, 0, 0.35, 1], opóźnienia 0-0,20 s; In = tween 1,2 s, [0.22, 1, 0.36, 1], opóźnienia
  0,10-0,48 s; Below = natychmiast. Przesunięcia w maskach: tytuł 72 px, oryginał 32, opis 96, wartości 48.
- Zmienna „Leaving work” i nakładka usunięte. Linter: „brak tła wariantu” i „rodzeństwo za blisko (-400)” to fałszywe alarmy
  (tło celowo przezroczyste, pomiar wierszy z widocznością zależną od zmiennych).

### 2026-12-01 · Strona 404: animacja tekstów podpisu przy zmianie pracy (natywnie) - ✅
- Prośba Piotra: stare teksty chowają się do góry w swojej ramce, nowe wysuwają się od dołu z tej samej ramki; ruch spokojny,
  bez spring, tylko natywne funkcje Framera.
- **Wejście:** każdy tekst (tytuł, oryginał, opis, wartości Year / Material / Place) siedzi w ramce-masce (overflow clip) i ma
  Appear „on mount”: z dołu o wysokość linii (64 / 28 / 30 / 22 px) + przenikanie, tween 0,9 s, krzywa [0.16, 1, 0.3, 1]
  (łagodne wyhamowanie), opóźnienia 0,30-0,66 s co ok. 0,07 s (najpierw tytuł, potem kolejne wiersze).
- **Wyjście:** druga zmienna strony **Leaving work** + nakładka `404-caption (leaving)` (lista CMS z poprzednią pracą, absolutnie
  nad podpisem, bez kliknięć, aria-hidden). Jej teksty mają stan bazowy „u góry, niewidoczne”, a Appear startuje z miejsca:
  odjeżdżają do góry maski i gasną, tween 0,55 s, krzywa [0.65, 0, 0.35, 1], opóźnienia 0-0,18 s.
- Akcje w pasku i zdarzenia rysunku: najpierw Leaving work ← Key bieżącej pracy, potem Current work ← Key następnej / poprzedniej.
- Etykiety i linie tabeli stoją w miejscu (animują się tylko treści). Linter zgłasza niski kontrast tekstów nakładki - to celowe
  (opacity 0 w spoczynku).

### 2026-12-01 · Strona 404: podpis i pasek z natywnych warstw Framera + CMS - ✅
- **Prośba Piotra:** pasek i część opisowa mają być natywne (edytowalne na canvasie), nie w kodzie.
- **Jak:** zmienna strony **Current work** (string, start `sloneczny-stwor`) → lista CMS Works (limit 1, filtr Key = Current work)
  z natywnym podpisem (tytuł EN, oryginał, Year / Material / Place, opis) i paskiem (poprzednia · licznik · następna).
  Kliknięcia w pasku to natywna akcja **Set Variable** (Key poprzedniej / następnej pracy z referencji CMS).
- Komponent kodowy **ArtworkMorph404** rysuje już tylko rysunek wskazanej pracy (kontrolka Work slug = pole Key) i zgłasza
  zdarzenia **Next** / **Previous** (autoplay, kliknięcie rysunku, klawisze ← →), podpięte do tej samej akcji Set Variable.
  Ostatni kształt trzyma w pamięci modułu, więc nowa praca nadal „splata się” z poprzedniej mimo wymiany elementu listy.
- Pole **Slug** nie działa w filtrach ani w Set Variable (typ slug) - dlatego dodane zwykłe pole tekstowe **Key** (= slug).
- Treści podpisów są teraz w CMS (nowe pola), nie w kodzie. Materiały i miejsca biorą się z istniejących pól CMS (małe litery
  w materiałach jak w CMS).

### 2026-12-01 · Strona 404: pokaz rysunków prac z przejściem „Splot” - ✅
- **Decyzja:** `/404` (`nmeRmMMOt`) bez zdjęcia w tle. Na czarnym tle: nagłówek „Page not found” (h1) +
  „This page doesn’t exist. These works did.” oraz komponent kodowy **ArtworkMorph404** - 22 liniowe rysunki prac
  (źródło: Figma „E.D. Web”, ramka „Ikony prac (SVG)”, node `551:2`) pokazywane jeden po drugim.
- **Przejście „Splot”:** kreski jednej pracy przeplatają się w kreski następnej (pary kresek dobierane po położeniu
  i długości, nadmiarowe wsiąkają w ziemię, brakujące z niej wyrastają). Animacja w rytmie stop-motion
  (10 klatek/s, drżenie linii), nawiązanie do „Drawing & stop-motion”. Inspiracja: species-in-pieces.com
  (tamtego przejścia nie da się użyć, bo grafiki są z kresek, nie z trójkątów).
- **Podpis jak na species-in-pieces:** numer „07 / 22”, duży tytuł EN, oryginalny tytuł PL kursywą, wiersze
  Year / Material / Place (puste pola ukryte; wiersz Practice usunięty 2026-12-01 na prośbę Piotra), 1-2 zdania opisu z portfolio artystki.
- **Tytuły angielskie:** brakujące to **propozycje tłumaczeń** (prośba Piotra) - do akceptacji artystki, lista w backlogu.
- Najechanie myszą wstrzymuje pokaz; przy `prefers-reduced-motion` prace zmieniają się bez animacji.
- **Ręczne przełączanie (2026-12-01, prośba Piotra):** kliknięcie rysunku = następna praca; strzałki ← → przy liczniku
  (przyciski z aria-label „Previous work” / „Next work”); klawisze ← → na klawiaturze. Przejście startuje od kształtu,
  który jest akurat na ekranie (także w połowie animacji), a potem pokaz dalej przewija się sam.
- **Pasek nawigacji (2026-12-01, wybór Piotra z makiet):** strzałki przy liczniku zastąpione paskiem „D” - tytuły
  poprzedniej i następnej pracy kursywą („← New Species · 01 / 22 · Rain Dance →”) między dwiema liniami, na całą szerokość
  na dole (wariant „3 - listwa”). Na telefonie pasek stoi pod rysunkiem, nad tytułem. Odrzucone: tekst Prev/Next, duży numer,
  kreski-szrafura, kwadratowe przyciski, pasek postępu; miejsca: pod rysunkiem, pod podpisem, góra po prawej.
### 2026-12-01 · Ikony kreskowe dla wszystkich prac z listy CMS na `/prace` - 🟡 do akceptacji
- Prośba Piotra: grafika w stylu ikony „Słonecznego Stwora” (ikona paska „Explore projects” na Home, `KctcvVuYe`)
  dla każdej pracy pokazywanej na liście CMS strony Prace (filtr „Show on Works” = 22 prace).
- Pliki: `content/ikony/<slug>.svg` (tusz #1f1f1f, zaokrąglone końce, kontur 1,89, detale i falki z opacity jak w oryginale)
  + `podglad.png` (wszystkie 22). Rysowane na podstawie okładek z CMS (sylwetka pracy, bez tła zdjęcia).
- Kłos poprawiony: to wysokie wrzeciono z wikliny na tyczce (wg okładki), a nie kłos zboża jak w pierwszej wersji.
- Prace ukryte na `/prace` (Panna z kokiem, Płaskorzeźba, Głowa olmecka, Głowy i popiersia, Micro voyagers) - bez ikon.
- Jeszcze nie we Framerze - do wstawienia po akceptacji (np. jako pole CMS „Icon”).
- Wgrane do Figmy „E.D. Web” (plik `vsT7YlvsonKK7PozxBOnsw`), strona „grafiki” (`549:220`), ramka „Ikony prac (SVG)” `551:2`
  - 22 warstwy wektorowe nazwane tytułami prac (zaimportowane z SVG 1:1).

### 2026-12-01 · `/prace`: pasek „IN SITU” w stylu paska „MY JOURNEY” z Home - ✅
- Prośba Piotra: nagłówek sekcji kart ma wyglądać jak pasek „MY JOURNEY”. Wybory Piotra: **jasna, odwrócona wersja**
  (ciemny napis, ikona i kreska na białym tle) i **ta sama ikona** ścieżki z flagą.
- Napis „IN SITU” przeszedł z Intro Quote (duży szeryf, środek) na Heading 3 (mały grotesk, wersaliki, z lewej), ikona z prawej.
- Kreska pod paskiem była na Desktop Large ukryta (ręcznie) - włączona, bo jest częścią wzoru. Sticky i wysokość paska bez zmian.
- Ten sam dzień (prośba Piotra): pasek tej samej wysokości co na Home - **59 px** (było 106), kreska absolute tuż pod paskiem.
  Sticky top kart przesunięte o −44 px: **92 / 124 / 156 / 188** (odstęp kreska → karta 1 nadal ok. 30 px; spychanie bez zmian,
  bo zależy tylko od różnic między kartami).
- Ten sam dzień (prośba Piotra): na końcu sekcji karty mają odjeżdżać **razem z paskiem**, a nie wjeżdżać pod niego.
  Pasek i stos w ramce o stałej wysokości kończącej się 669 px przed końcem stosu (sticky paska kończy się z ramką) +
  pusty odstęp pod nią, żeby nie zmienić długości strony. Liczby i wzór w framer-map.md.
- Ten sam dzień (Piotr: karty nie muszą być tak szerokie i wysokie): szerokości 74 / 76 / 80 / 82%, mapy 280 px,
  padding 44 i gapy 40; wysokości 536 / 504 / 528 / 520 (te same zależności spychania), ramka sticky 2218 px, spacer 449 px.
- Ten sam dzień: **układ kart pod siatkę listy prac (wariant A z 4 propozycji, wybór Piotra)** - dwa stosy po 2 kolumny:
  karta 1 kolumny 1-2, karta 2 obok w kolumnach 3-4 (prawy stos zaczyna 350 px niżej), karta 3 na karcie 1, karta 4 na
  karcie 2. Karty węższe (2 kolumny), równe 580 px, mapa w węższej ramce 240 × 300 i powiększona 1,35×. Szczegóły w framer-map.md.
  Odrzucone na razie: B (krzyżowo), C (karta 3 na środku), D (karty na 3 kolumny przesunięte o jedną).
- Ten sam dzień, później (Piotr zmienił zdanie po wariancie A): karty **na szerokość treści strony (cała szerokość minus
  boczne paddingi), niskie (420 px), tekst z lewej, mapa z prawej**, fakty w 2 × 2. Krótko była wersja od krawędzi do
  krawędzi ekranu (z przeniesieniem marginesów strony) - cofnięta, struktura strony jak pierwotnie.
- Ten sam dzień (prośba Piotra): karty bez ramek, z delikatnym tłem - karta 1 szarość ze stopki (Line #C4C4C4), dla 2-4 Piotr
  wybrał z 3 propozycji **zestaw B - ciepłe szarości z materiałów prac**: słoma #D3CDC2, porost #C9CDC3, glina #D2C9C3 (nowe
  tokeny Card Straw / Lichen / Clay; dopisane też do skilla ewa-brand). Kreski faktów Night 20%, bo Line znikał na tle Line.
  Do decyzji: etykiety faktów (Muted) mają na tych tłach kontrast ok. 2,5 : 1 - propozycja Night 60%.
- Ten sam dzień (prośba Piotra): przy spychaniu sekcji stała odległość ostatniej karty od dołu sekcji ok. 28 px. Screen Piotra
  pokazał 0 px (karta dochodziła do krawędzi stopki), więc tail spacer 333 → 361 px. Wyliczenie z modelu (120 px) było błędne.
- Ten sam dzień (prośba Piotra): karty węższe o 60 px z każdej strony (padding boczny stosu 60 px; pasek IN SITU bez zmian).
- Ten sam dzień (Piotr: kolory ładne, ale odrobinę jaśniejsze): rozjaśnione o ok. 12-16 jednostek - Card Straw #E0DBD2,
  Card Lichen #D8DBD3, Card Clay #DFD8D3; karta 1 dostała nowy token **Card Stone** #D4D4D3 (Line zostaje bez zmian dla stopki).
- Ten sam dzień (prośba Piotra): kreska zaczyna znikać **dopiero po dojechaniu karty 1** - dwa niewidoczne znaczniki w stosie
  (start = moment przyklejenia karty 1, koniec +300 px scrolla, przed wjazdem karty 2), viewport start.
  Poprawka (Piotr: znikała nagle): znaczniki przeniesione do ramki scope z dodatnim top (87 / 387 px; wcześniej top −92 w stosie,
  prawdopodobna przyczyna skoku), wygładzenie 0,3 → 0,6 s. 🟡 do sprawdzenia w Preview.
  Druga poprawka (Piotr: nadal nagle): „onScrollTarget” przeskakuje między stanami, więc znikanie rozbite na **6 kroków**
  (znaczniki co 85 px, od przyklejenia karty 1 do przyklejenia karty 2, ok. 510 px), wygładzenie 0,6 s łączy kroki.
- Ten sam dzień, później (prośba Piotra): animacja kreski **odwrócona** - na początku cała, przy scrollu znika od lewej do
  prawej (punkt odniesienia prawa krawędź, skala 1 → 0, ten sam odcinek scrolla).
- Ten sam dzień (prośba Piotra): kreska pojawia się stopniowo od lewej do prawej podczas scrolla (Scroll Transform,
  skala 0 → 1 od wejścia sekcji na ekran do wejścia kart, ok. 300 px scrolla). 🟡 do sprawdzenia w Preview - wcześniej
  „onScrollTarget” w sekcji lokalizacji przeskakiwał zamiast płynąć; kreska Gallery z tym samym ustawieniem działa.

### 2026-12-01 · Strona błędu 404 (`/404`): pasek bez kreski + zdjęcie na cały ekran - ✅
- Prośba Piotra: osobna strona 404, bez przewijania, na wysokość ekranu; u góry pasek nawigacji bez kreski,
  pod nim na całą szerokość i wysokość ekranu zdjęcie od Piotra (słomiana figura konia na łące).
- Strona bez Layout Template (bez stopki, żeby nie było czego przewijać): sekcja 100vh + `overflow clip` na breakpoincie.
- Kreska: do `navi-top` dodana zmienna **Line opacity** `GtlTTBMmi` (liczba, domyślnie **0,1** = dotychczasowa
  przezroczystość kreski w wariancie menu-closed), więc Home i `/prace` wyglądają jak wcześniej. Na `/404` = 0.
- Bez tekstu „Page not found” - Piotr o niego nie prosił. TODO: zapytać, czy dodać komunikat i link „Back to home”.
- Nie wiemy, czy zdjęcie przedstawia pracę Ewy - alt-text opisuje tylko to, co widać (bez tytułu pracy).

### 2026-12-01 · `/prace` IN SITU: kafelki lokalizacji nachodzące na siebie przy scrollu (sticky stack) - 🟡 do oceny w Preview
- Prośba Piotra (wzór: nagranie strony studia - karty przyklejają się jedna na drugiej, każda kolejna trochę niżej
  i szersza). Docelowo 4 lokalizacje, na razie 2: **Herd** i **Słoneczny Stwór** (wybór Piotra).
- Układ karty jak na screenie wzoru: tytuł pracy (Intro Quote) | opis; mapa | fakty (Place, Year, Context, Material) + See more.
- Wybory Piotra: karty **białe z ramką 1 px Line** (zasady marki: bez kolorów, cieni, zaokrągleń); mapa w drugiej karcie
  **tymczasowo ta sama co Herd**; stary rząd Herd **zastąpiony** kartami (cofnięcie: historia wersji Framera).
- Ruch natywnie: karty `position: sticky` w jednym kontenerze (top 136 / 160 px), druga szersza (90% / 94%).
- Ten sam dzień (prośba Piotra): nagłówek „IN SITU” z kreską też sticky (top 32 px, nad kartami). Kreska była
  niewidoczna - miała skopiowany z paska Gallery efekt zwijania do zera przy scrollu; efekt usunięty. Karty przesunięte
  ze 120 / 144 na 136 / 160 px, żeby zostało ok. 30 px między kreską a kartą.
  Sekcja `locations` dostała overflow visible (clip mógłby blokować sticky).
- Ten sam dzień: **4 karty** - dodane **Kłos** (3.) i **Pełzacze** (4.) (wybór Piotra). Rytm: sticky top 136 / 168 / 200 / 232 px
  (krok 32 px wg screena Piotra), szerokość 88 / 92 / 96 / 100%. Kłos: w CMS tylko link do mapy - reszta TODO. Pełzacze:
  opis przetłumaczony z portfolio (słowa artystki), fakty z CMS. Mapy kart 2-4 tymczasowo rycina Herd.
  ⚠ Czwarta karta kończy się ok. 880 px od góry ekranu - na niskich ekranach (< 900 px) jej dół może być ucięty.
- Ten sam dzień (prośba Piotra, drugie nagranie wzoru): karta 1 też podjeżdża do kreski (odstęp nagłówek → karty 60 → 200 px);
  karta 4 na chwilę staje (ramka z pustym odstępem 160 px), potem jedzie w górę i przykrywa karty 1-3, które stoją
  jeszcze chwilę, a potem wszystko odjeżdża razem (usunięty dolny padding stosu, bo sticky i tak liczy się do treści rodzica).
- Poprawka (Piotr: karta 4 wjeżdżała na pozostałe zamiast je spychać jak na nagraniu): stałe wysokości kart
  644 / 636 / 628 / 620 px - przy kroku sticky 32 px każda karta odkleja się, gdy następna dojedzie na 8 px pod nią,
  więc karta 4 pcha stos w górę (odstępy ściskają się z 32 do 8 px, jak na nagraniu). Mapy 400 → 360 px, żeby stos
  mieścił się na ekranie ok. 900 px.
- Ten sam dzień (prośba Piotra): przy spychaniu **pominąć kartę 2** - karty 3-4 ją zasłaniają, spychają kartę 1.
  Wysokości: karta 1 644 → 636, karta 2 636 → 604 (odkleja się razem z kartą 1, już schowana).
- Ten sam dzień (prośba Piotra): karty nachodzą nieregularnie - 1 środek, 2 w lewo (−56 px), 3 środek, 4 w prawo
  (+48 px, translateX); szerokości 88 / 90 / 94 / 96% (karta 4 zwężona ze 100%, żeby miała miejsce na przesunięcie).
- Słoneczny Stwór: w CMS tylko „Warsaw” i 2026 - opis, kontekst, materiał, mapa i link = TODO (dane od artystki).
- ⚠ Sticky nie widać na screenshotach - sprawdzić w Preview (Desktop Large; na Desktop sekcja jest ukryta).

### 2026-12-01 · `/prace`: nagłówek sekcji lokalizacji „LOCATIONS” → „IN SITU” - ✅
- Prośba Piotra: nagłówek w duchu „zobacz na własne oczy”. Z propozycji (See them in person, In situ, Where they stand…)
  wybrał **IN SITU** - termin z land artu (praca w miejscu, dla którego powstała), krótki i galeryjny.
- Zmieniony tylko tekst; elementId `locations` (kotwica) bez zmian.

### 2026-12-01 · `/prace`: przetasowanie prac w kolumnach, żeby dolne krawędzie zrównały się na końcu scrolla - 🟡 do oceny w Preview
- Prośba Piotra: pod koniec listy dolne krawędzie 4 kolumn mają wypaść w jednej linii, bez zmiany stanu początkowego
  i (najlepiej) bez zmiany prędkości paralaksy.
- Mechanizm: paralaksa przesuwa kolumnę w dół o (100 − prędkość)% przewiniętej drogi, więc przy 88 / 92 / 96 / 100
  i ok. 2300 px scrolla (Desktop) kolumny zjeżdżają o ok. 276 / 184 / 92 / 0 px. Każda kolumna musi być o ok. 4%
  drogi scrolla (ok. 90 px na Desktop) dłuższa od kolumny po lewej. Było odwrotnie: kolumna 4 najkrótsza, 3 najdłuższa
  - rozrzut dolnych krawędzi ok. 450 px (Desktop) / 620 px (Desktop Large), wg modelu (przybliżonego) zgodnego ze screenem Piotra.
- Zmiana (pole **Works column**, wariant 1 z 4 propozycji): Rekonstrukcja drzewa 3 → **1**, Wirowanie 1 → **3**,
  Ślad 3 → **4**. Pierwsze dwa rzędy i prędkości bez zmian. Szacowany rozrzut: ok. 100 px (Desktop) / 130 px (Desktop Large).
- Ten sam dzień: na próbę prędkości 89 / 93 / 95 / 100 - **Piotrowi bardziej pasowały poprzednie, wrócono do 88 / 92 / 96 / 100**.
- **Zamiast tego delikatne przycięcie 8 niższych okładek** (pliki przycięte poza Framerem, wgrane jako nowe, alt-teksty
  bez zmian; proporcje wys./szer.): kolumna 1 krócej - Kroppemaan i Billboard 0,734 → 0,66 (cięcie góra/dół);
  kolumna 2 krócej - Singers from Cered 0,734 → 0,66 (głównie z dołu, trawa), Do siebie 1,778 → 1,67 (**cofnięte tego samego dnia** - ucinało stopy postaci, a kolumna 2 i tak kończyła się
  odrobinę wyżej; przywrócony oryginał 1080 × 1920, kolumna 2 dłuższa o ok. 22 px na Desktop / 33 px na Desktop Large); kolumna 3
  wyżej - Kłos 1,343 → 1,42, Państwo Gąbczakowie 1,494 → 1,58 (cięcie boków); kolumna 4 wyżej - Owl Spirit 1,5 → 1,58,
  Nowy gatunek 0,734 → 0,82. Cięcia 5-10%, rzeźby całe.
- ⚠ Pomiar na screenshocie canvasu po zmianie: kolumna 3 wyszła krótsza, niż zakładał model (podpisy z lokalizacją
  mają dodatkową linię, więc liczba prac waży więcej). Szacunek: kolumna 3 kończy się na końcu scrolla ok. 100 px
  wyżej niż pozostałe - **do sprawdzenia w Preview** i ewentualnej dalszej korekty.
- **Ten sam dzień (prośba Piotra): Płomyki wyższe** - kolumna 3 na końcu scrolla była nadal za wysoko. Nowy kadr
  z szerokiego oryginału (1067 × 629) → 740 × 629 (proporcje 0,734 → 0,85), cięcie z lewej, trzy formy blisko środka.
  Kolumna 3 dłuższa o ok. 22 px na Desktop / 35 px na Desktop Large. Poprzedni kadr: `zULBertGo1ehqxiEkT0dNdDBqHM`.
- Oryginały okładek (cofnięcie, `framerusercontent.com/images/<hash>.jpg`): Kroppemaan `c4tOOvyOhkxBzNZ8rqrerTDWuo`,
  Billboard `1V2i5Y0xQxAiLC08pjlBUKxGtyQ`, Singers from Cered `kjI5KK8SaGVU8Fi9y27LoPgk`, Do siebie
  `h8wFmBAhbHpJNEkjD5OLTL71Go`, Kłos `rGJokKHCurodTGk30aSK64Owsc`, Państwo Gąbczakowie `EdMCWGAZIQll8mOMRLY9gzfyvo`,
  Owl Spirit `vFRxUG1HBZShAEXoNfMXIHGeaNs`, Nowy gatunek `VZdnrGSOnkl3H8hU0tyL6x8uE`.
- Zasada na przyszłość: kolumna 4 ma mieć najwięcej wysokich zdjęć, kolumna 1 najwięcej poziomych. Pionowe zamiast
  poziomego = ok. +130-160 px (Desktop), praca więcej = ok. +260 / +390 px, 1 pkt prędkości = ok. 23 px.
- Cofnięcie: przywrócić poprzednie kolumny tych 3 prac (3 / 1 / 3) albo historia wersji Framera.

### 2026-12-01 · Podpis „Ewa Dabrowska” v2.2 - większe małe litery + 4 alternatywy - ✅
- **Problem (Piotr):** w pasku podpis wygląda dobrze, ale małe litery są nieproporcjonalne (ok. 3 z 15 jednostek
  wysokości, czyli 20% wysokości wielkich liter) i przy stroke 0,5 (ok. 0,8 px w pasku) za słabo widoczne.
- **Jak:** ścieżki z ramki `533:2` przekształcone płynnym „wypaczeniem” płaszczyzny - tylko w strefach małych
  liter: wysokość x 1,7× (ok. 33-38% wysokości wielkich), szerokość 1,15×, +0,9 odstępu między „D” a „a”. Wielkie
  „E” i „D” oraz wysokość laseczek „b” i „k” bez zmian; połączenia kresek zostają, bo przekształcenie jest ciągłe.
- **v2.1 (ten sam dzień, prośba Piotra):** małe litery wyrównane do jednej dolnej linii - oprócz wielkich „E” i „D”,
  które zostały bez zmian. Przesunięte były głównie „b”, „r”, „k” i końcowe „a” (wisiały wyżej) oraz „s” (wystawało
  w dół). Górna krawędź liter została, dół dociągnięty do linii, więc „ka” ma teraz pełną wysokość. Odchyłka dołów
  liter: ok. 0,3 jednostki (wcześniej do 2,5).
- **v2.2 (ten sam dzień, prośba Piotra):** małe litery wyrównane także do górnej krawędzi - między dwiema
  prowadnicami, które Piotr narysował na ramce `542:2` (w układzie podpisu: góra y = 6,4, dół y = 10,9; wysokość
  małych liter 4,5 z ok. 15 wysokości wielkich). Każda mała litera jest rozciągnięta lub ściśnięta w pionie do tych
  linii; laseczki „b” i „k” (do góry) oraz dolne końcówki zostały na swoich wysokościach. „E” i „D” bez zmian.
- **Figma (plik E.D. Web, strona `logo`):** ramka „Podpis - warianty v2.2 (2026-12-01, małe litery między prowadnicami)” (`542:2`, czarne tło) z 5 wersjami:
  1. **dopracowany** (`545:2`, stroke 0,65) - propozycja główna,
  2. **mocniejszy** (`545:27`, stroke 0,8) - najlepiej czytelny w pasku 30 px,
  3. **z ogonkiem** (`545:52`) - poprawna pisownia „Dąbrowska”,
  4. **z podkreśleniem** (`545:78`) - swash pod nazwiskiem,
  5. **E. Dąbrowska** (`545:104`) - skrót imienia, krótszy (72 × 16).
  Oryginały (`533:2`, `530:49`) bez zmian.
- **Pliki:** `content/logo/podpis-v2-*.svg` (białe, stroke) + podgląd `content/logo/podpis-v2-podglad.png`.
- **Framer (2026-12-01, wybór Piotra):** wersja **dopracowany** (`545:2`) jest maską logo w `navi-top` (`ue2xEXXLt`, oba
  warianty), logo 151 × 27,5 px - ta sama skala co wcześniej, więc wielkie litery bez zmian, a całość ok. 23 px szersza.
  Sprawdzone na Home: Desktop, Tablet, Phone.

### 2026-12-01 · Mapa lokalizacji jako rycina wygenerowana ze zrzutu Google Maps - 🟡
- **Decyzja:** podgląd miejsca pracy w sekcji Locations to grafika w stylu ryciny (papier, szare kreskowanie, korony drzew,
  tarcza-znacznik), przerobiona automatycznie ze zrzutu widoku 3D Google Maps (`tools/map-engrave.py`).
  Od 2026-12-01 w palecie strony (prawie biały papier, tusz Night) zamiast sepii - prośba Piotra, żeby pasowała do czerni i bieli.
- **Powód:** prośba Piotra - styl jak mapa na chartogne-taillet.com, ale z prawdziwym układem dróg i lasu w miejscu pracy.
- **Do sprawdzenia:** zrzut pochodzi z Google Maps, a grafika jest jego przeróbką - warunki Google mogą wymagać atrybucji
  lub nie pozwalać na publikację. Przed publikacją rozważyć podpis „Map data: Google” albo grafikę z otwartych danych (OpenStreetMap).

### 2026-11-30 · Sygnet-podpis „Ewa Dabrowska” w Figmie przerobiony na stroke - ✅
- **Decyzja:** W pliku Figma „E.D. Web” (strona `logo`) podpis „Ewa Dabrowska” odtworzono z samych
  otwartych ścieżek ze stroke (biały, 0,5, zaokrąglone końce i łączenia) zamiast obrysowanych
  (wypełnionych) konturów. Nowa wersja: ramka `Ewa Dabrowska (stroke)` (`533:2`, 23 wektory),
  30 px pod oryginałem; oryginał `Union` (`530:49`) zostawiony bez zmian do porównania.
- **Jak:** linie środkowe wyznaczone automatycznie ze szkieletu wyrenderowanych konturów,
  wygładzone do krzywych Béziera; grubość 0,5 zmierzona z oryginału (zgodna z elementem
  wzorcowym „Vector 4” `530:60`, który skopiowano bez zmian).
- **Powód:** prośba Piotra - stroke pozwala zmieniać grubość linii i animować rysowanie podpisu.
- **Framer (2026-11-30):** eksport tej wersji (`Ewa Dabrowska (stroke).svg`) jest maską logo w pasku `navi-top`
  (`ue2xEXXLt`), zamiast `logo2ed.svg`.
- **Do decyzji:** czy usunąć stary `Union` (`530:49`) po akceptacji.

### 2026-11-30 · Górny pasek 80 px zamiast 100 px, logo proporcjonalnie mniejsze — ✅
- Prośba Piotra. Wysokość paska (wariant navi-closed i ramka navi) 100 → 80 px, panel menu schowany 80 px nad dołem,
  logo 160,5 × 38 → 128 × 30,4 px (ta sama skala 0,8). Logo i hamburger mają wspólny środek w pionie (39,5 px),
  kreska leży na dole paska. Odstępy od krawędzi bez zmian (60 / 24 / 16 px).

### 2026-11-30 · Górny pasek (navi-top) wyrównany do pasków sekcji — ✅
- Prośba Piotra: logo „Ewa Dąbrowska” i hamburger w tej samej linii (lewej i prawej) co napis i ikona w paskach sekcji.
- Wcześniej pasek miał 24 / 24 / 20 px od krawędzi, paski sekcji 60 / 24 / 16 px. Teraz zgodne na Desktop, Tablet i Phone
  (zmienna Navi-main-padding na instancjach + maxWidth 1408 px wiersza w komponencie, żeby na szerokich ekranach
  pasek centrował się jak sekcje z maxWidth 1520).
- Poprawka Piotra (tego samego dnia): wiersz paska **maxWidth 1600 px**; kreska pod paskiem zawsze na całą szerokość
  ekranu z odstępem **24 px** z obu stron (przypięta absolutnie, niezależna od paddingu paska) - na każdym breakpoincie.
- Uwaga: na `/prace` treść nie ma maxWidth 1520, więc na ekranach szerszych niż ok. 1520 px logo będzie bardziej
  wcięte niż napis „Projects” (np. przy 1920 px: 260 px vs 60 px). Do decyzji, czy `/prace` też ma się zwężać.

### 2026-11-30 · `/prace`: jedno wejście całej listy zamiast każdej karty osobno — 🟡 do sprawdzenia w podglądzie
- Prośba Piotra: bez pojawiania się każdej pracy z osobna przy scrollu; zostaje jedno wejście listy po załadowaniu
  strony - górny rząd zdjęć wjeżdża od dołu i pojawia się jednocześnie.
- Usunięte Appear (In View) z 4 kart w listach CMS; ten sam ruch (opacity + 24 px w górę, 0,8 s) dany raz na ramkę
  works-columns z wyzwalaczem On Mount. Niżej położone prace są widoczne od razu, bez animacji.

### 2026-11-30 · `/prace`: przełącznik Gallery / List - kreska i podkreślenie aktywnego widoku — 🟡 do sprawdzenia w podglądzie
- Prośba Piotra: pod dodanym przez niego przełącznikiem „Gallery / List” kreska na całą szerokość kolumny jak na Home,
  znikająca od prawej do lewej przy rozpoczęciu scrolla (natywnie), oraz podkreślenie pod „Gallery” jako znak wybranego widoku.
  Przełącznik na razie nic nie robi; docelowo ma przełączać widok galerii na listę prac jedna pod drugą.
- Kreska: kopia `bar-line` z Home (3 px, Night, maska SVG, 36%). Znikanie: Scroll Transform (ten sam typ co na Home,
  „Scroll Section”) - skala 1 → 0 z punktem odniesienia na lewej krawędzi, od góry strony do chwili, gdy intro dojedzie
  do góry ekranu (ok. 160 px scrolla na Desktop). Skala zmniejsza też wysokość kreski, ale przy 3 px tego nie widać.
- Podkreślenie: kształt z „Read more” (Home), ale jako własny węzeł SVG w kolorze Night - wektor z zestawu Read More
  Underline ma białą kreskę (pod ciemne tło Home) i ikonie nie da się zmienić koloru.

### 2026-11-30 · `/prace`: poziome zdjęcia przycięte do jednych proporcji (1,362 : 1) — ✅
- Prośba Piotra: poziome okładki (CMS Works, pole Cover image) mają mieć te same proporcje co ręcznie wykadrowane
  przez niego „Słoneczny Stwór” i „Leżąca bogini” (5743 × 4216 px = 1,362 : 1), z zachowaniem kompozycji.
- Przycięto 11 okładek (pliki przycięte poza Framerem i wgrane jako nowe obrazy, alt-teksty bez zmian). Zwykle obcięte
  boki; Kroppemaan (był 4:3, węższy od wzorca) - 23 px z dołu. Kadr przesunięty tam, gdzie środek ucinał obiekt:
  Wszechkarmicielka (w lewo, postać przy stołku), Płomyki (w prawo, ku formom), Animal (łeb konia w kadrze, tył małego
  zwierzęcia przy prawej krawędzi lekko ucięty - całości się nie da zmieścić), Pełzacze (osoba z lewej i prawa fala
  w kadrze, oba blisko krawędzi), Rekonstrukcja drzewa (lekko w lewo), Kłos (lekko w prawo).
- Pominięte: zdjęcia pionowe oraz „Wirowanie” (769 × 800, prawie kwadrat, pionowe). Prace z Show on Works = Off bez zmian.
- Cofnięcie: oryginały zostały w zasobach Framera (`framerusercontent.com/images/<hash>.jpg`): Wszechkarmicielka
  `cB9wBAXRJJhTFWXY8qU0w4YL0g`, Płomyki `Sclq36ytAuTTv1b4sV5Cf6N58w`, Animal `5yQt88jfHswbJIrtHBi9jyRXi0`,
  Pełzacze `QUfausdkl7SwFbJCBKdNQm12YM`, Rekonstrukcja drzewa `2yqJoqj7Kn68MfQFLZb0U6rhO8Q`, Singers from Cered
  `C3s2HFgK1mF1mt46URPrJsgRWok`, Ślad `JGSdDc5P8K6s9cuwRsq11ndqSpY`, Kroppemaan `2GGiEOZSuWCGnQSF79pITAiqFKk`,
  Nowy gatunek `c6l7QkBpWoYFxq9zegNNQ9r6Kw`, Billboard `k3RFKUbAQdzrrvKOnh7aiQUM4k`, Kłos `YypXHaaGhwOwC9cGbXOQhT54jJk`.
- Nowe poziome okładki: kadruj do 1,362 : 1 (np. 1471 × 1080), żeby lista na `/prace` trzymała rytm.

### 2026-11-30 · `/prace`: uproszczone wejście kart — ✅
- Prośba Piotra: wejście „zacina stronę i wprowadza przesycenie”. Było: 3 efekty na kartę (ramka y 48 px 1,4 s,
  zoom zdjęcia 1,08 → 1 1,6 s, podpis z opóźnieniem 0,25 s). Najbardziej obciążał zoom dużych zdjęć.
- Jest: jeden Appear na całą kartę - opacity + 24 px w górę, 0,8 s, bez skalowania. Paralaksa kolumn i hover bez zmian.

### 2026-11-30 · `/prace`: paralaksa v2 - łuk prędkości, głębia w kadrze, spokojne wejście — 🟡 do oceny w podglądzie
- Prośba Piotra: efekt „bardziej wysmakowany, elegancki, monumentalny i luksusowy”, tylko natywne funkcje Framera.
  Wcześniej 100 / 93 / 105 / 96 - oko widziało dwie pary prędkości (1 = 3, 2 = 4).
- 2026-11-30, później: na prośbę Piotra **do porównania podmieniony rytm na falę** 100 / 82 / 94 / 76
  (łuk: 100 / 86 / 78 / 94 - powrót = te wartości), potem na **schody** 100 / 92 / 84 / 76, potem **schody odwrócone** 76 / 84 / 92 / 100
  (prędkość maleje od prawej do lewej), potem krok zmniejszony z 8 do 4: **88 / 92 / 96 / 100** (stan obecny).
  Decyzja, który zostaje, czeka na Piotra.
- Wybory Piotra: **łuk asymetryczny**, **wyraźny, ale wolny** (100 / 86 / 78 / 94), **głębia w kadrze** + **wejście
  (odsłonięcie + zoom)**, **Lenis na obu breakpointach**. Bez kaskadowego opóźnienia kolumn.
- Głębia w kadrze kosztuje lekkie przycięcie boków zdjęć; zapas zmniejszony z 40 do 24 px, Scroll Speed zdjęcia 97.
- **Głębia w kadrze usunięta (2026-11-30)** - Piotr zauważył duże puste pole nad zdjęciami niżej na liście. Przyczyna:
  natywny Scroll Speed liczy przesunięcie od góry strony, nie od pozycji na ekranie, więc im niżej praca, tym dalej
  zdjęcie ucieka z okienka. Framer nie ma natywnego ruchu „w kadrze” względem ekranu. Zdjęcie wróciło do
  pierwotnych pinów; wejście (odsłonięcie + zoom 1,08 → 1) i paralaksa kolumn zostają.
- Druga próba tego samego dnia: Scroll Transforms → Scroll Section z 10 wspólnymi triggerami (CMS zostaje). Wycofana -
  API Framera nie ustawia pól Scroll Section na instancjach, a Piotr nie chce wybierać ich ręcznie. Ruchu w kadrze nie ma.
- Ruchu przy przewijaniu nie widać na screenshotach - wymaga sprawdzenia w podglądzie (zwłaszcza czy przy brzegach
  ekranu nie pojawia się pusty pasek w kadrze i czy kolumny przy stopce nie kończą się zbyt nierówno).

### 2026-11-30 · `/prace`: usunięte featured-tiles i works-grid, kolumny z paralaksą wszędzie — ✅
- Prośba Piotra: usunąć sekcje **featured-tiles** (kafelki „Latest project” i „Projects map”) i **works-grid** (siatka 4 kolumny).
- Siatka była jedyną listą prac na Desktop (do 1472 px), więc na wybór Piotra **works-columns (parallax)** `AxDnxynVv`
  jest teraz widoczne także na Desktop (wcześniej tylko Desktop Large). Na Desktop odstęp intro → kolumny = 40 px
  (na Desktop Large 180 px).
- Cofnięcie: historia wersji Framera.

### 2026-11-30 · `/prace`: stopka z Home przez Layout Template, z odsłanianiem i Footer Barem — ✅
- Prośba Piotra: na stronie prac taka sama stopka jak na Home. Wybory Piotra: **Layout Template** (nie komponent ani
  kopia na stronie), **efekt odsłaniania jak na Home**, **razem z Footer Barem**.
- Szablon **Strona ze stopką** `S7IqzysRp` podpięty tylko pod `/prace` (Home nie, bo ma triggery scrolla i własną stopkę).
  Szczegóły i ID w `framer-map.md`.
- Treść `/prace` owinięta w ramkę **works-main** `W2sobAmNN` (Paper, z-index 5) - przejęła padding breakpointu,
  który przy szablonie należy do szablonu; dzięki niej stopka chowa się pod treścią i wyłania na końcu.
- „Back to top” w kopii stopki prowadził na Home (`/`) - zmieniony na `/prace#footer-bar-hide`.
- Stopka w szablonie to kopia ramki z Home, nie komponent: zmiany (np. prawdziwy e-mail) trzeba robić w dwóch miejscach,
  dopóki stopka nie zostanie komponentem (KLIKA #11 i tak tego wymaga).

### 2026-11-29 · Works: pod tytułem lokalizacja, pod nią rok — ✅
- Prośba Piotra. Na liście `/works` każda karta: tytuł → **Location** (pole CMS `CkNmLthkp`) → **Year** (`q0COQSAiL`),
  oba w presecie Caption (14 px, Muted), znikają, gdy pole jest puste. Bez kraju (osobne pole Country) - do decyzji.
- Puste dane w CMS: lokalizacji brak przy Słonecznym Stworze, Pannie z kokiem, Płaskorzeźbie, Leżącej bogini, Głowie
  olmeckiej, Głowach i popiersiach, Wirowaniu, Śladzie, Państwie Gąbczakach, Obsesji i Kłosie; roku brak przy Słonecznym
  Stworze i Kłosie. Nie uzupełniać z głowy - dane od artystki.
- `/works-2` bez zmian (tytuły ukryte).

### 2026-11-29 · CMS Works: pole „Show on Works” decyduje, co jest na `/works` — ✅
- Prośba Piotra. Nowe pole Toggle **Show on Works** `c4VVHNZrN` (za „Featured on Home”), domyślnie On, włączone
  we wszystkich 28 pracach. Filtr „Show on Works is On” na liście `works-grid` `Wh3PMAP_y` i w kafelku „Latest project”
  `T5hvTE5Mc` (pokazuje najnowszą z zaznaczonych). Kafelek dostał Empty State („No projects to show yet.”).
- Sprawdzone: po wyłączeniu pola przy „Słonecznym Stworze” kafelek pokazał „Taniec deszczu”; pole przywrócone.
- Draft nadal ukrywa pracę wszędzie. Tego samego dnia filtr dodany też na `/works-2` (obie listy w komponencie
  `works-columns`: `zsMcZqnHX` lewa, `e2abxzGp4` prawa - Column AND Show on Works); sprawdzone tym samym testem.
- Obsługa: CMS → Works → praca → przełącznik „Show on Works”.

### 2026-11-29 · Works: intro na obu breakpointach + dwa kafelki nad listą (najnowszy projekt, mapa) — 🟡 teksty i grafika do dopracowania
- Prośba Piotra: sekcję intro z Desktop Large („Projects” + „My projects reflect my dedication to timelessness…”) włączyć
  wszędzie; pod nią, nad listą prac, dwa kafelki w rzędzie na całą szerokość treści.
- Intro: na Desktop wartości ustawione jak na Desktop Large i nadpisania Desktop Large zresetowane (jedno źródło).
  Strona Works ma tylko 2 breakpointy (Desktop ≤ 1472 i Desktop Large) - Tablet / Phone nie istnieją.
  Zdanie intro dostało tag **h1** (strona nie miała h1 po zmianie „Works” → „Projects”).
- ⚠ Zmiana presetu **Body** `nwB15h86E` (używany tylko tu): poniżej 1473 px miał 106 px (przy 48 px powyżej) - ustawione
  **40 px**, inaczej zdanie byłoby ogromne na Desktop.
- Kafelek 1: lista CMS z limitem 1 → zawsze pierwsza praca z ręcznej kolejności (teraz „Słoneczny Stwór”), sam się
  zaktualizuje po zmianie kolejności. Kafelek 2: szary placeholder grafiki (Piotr jeszcze nie wie jaka).
- Teksty (propozycja, spójne z resztą: pierwsza osoba artystki, mała etykieta + szeryfowy tytuł jak w Practice):
  „Latest project” / tytuł pracy; „Projects map” / „Where to see my works”. Do akceptacji - alternatywy w odpowiedzi.
- Kafelki bez linków (brak strony projektu i mapy).

### 2026-11-29 · Kolejność Work: pozostałe prace od najnowszych — ✅
- Prośba Piotra. Pierwsze trzy bez zmian (Słoneczny Stwór, Taniec deszczu, Herd), dalej wg roku z CMS malejąco;
  przy tym samym roku zachowana dotychczasowa kolejność, zakres lat liczony po roku końcowym („Głowy i popiersia”
  2020–2023 → 2023). **„Kłos” nie ma roku - na końcu** (TODO: rok od artystki, wtedy przestawić).
- Kolejność: 4 Panna z kokiem, 5 Płaskorzeźba, 6 Leżąca bogini (2025) · 7 Wszechkarmicielka, 8 Głowa olmecka (2024) ·
  9 Płanetnik, 10 Głowy i popiersia (2023) · 11 Płomyki, 12 Animal, 13 Liście (2022) · 14 Pełzacze, 15 Rekonstrukcja drzewa
  (2021) · 16 Homo empathicus / Karmiąca, 17 Wirowanie, 18 Micro voyagers (2020) · 19 Singers from Cered, 20 Ślad,
  21 Owl Spirit, 22 Kroppemaan (2019) · 23 Do siebie, 24 Nowy gatunek (2018) · 25 Państwo Gąbczakowie, 26 Billboard,
  27 Obsesja (2014) · 28 Kłos (?).
- Framer: ręczna kolejność kolekcji Works + pole Order 1–28; `content/works.csv`: kolumna order i kolejność wierszy.
- Uwaga: w CMS „Wszechkarmicielka” ma rok 2024, a w `works.csv` TODO - rok wzięty z CMS.

### 2026-11-29 · Kolejność Work: „Taniec deszczu” na 2. miejscu (jako „Tancerz”) — ✅ (do potwierdzenia u artystki)
- Ewa (7.10.2026) chciała: 1. „Słoneczny Stwór”, 2. „Tancerz”, 3. „Dziki” (= „Herd”). Pracy „Tancerz” nie ma w portfolio
  ani na Dysku; Piotr uznał, że to **„Taniec deszczu”** (2026, Siennica Różana, postać w tanecznej pozie) - założenie,
  nie potwierdzone przez artystkę (warto dopytać).
- Zmiana: w CMS Works „Taniec deszczu” przesunięty na 2. pozycję (kolejność ręczna kolekcji - listy nie mają sortowania)
  i pole Order = 2; w `content/works.csv` order = 2 i wiersz po „Słonecznym Stworze”. Kolejność: Słoneczny Stwór,
  Taniec deszczu, Herd, dalej bez zmian. Dotyczy też `/works-2` (te same pozycje kolekcji).

### 2026-11-29 · Home: przycisk „Subtext” (Intro Subtext) nie przenosił na /works — ✅
- Instancja `pky5JYXw5` (komponent **Intro Subtext** `dLnxv11ux`) miała poprawny link `/works` (zmienna Link
  `ZlZ4qlIVb`), ale jej rodzic `Subtext` `bbLHRjnOg` ma **pointer events: none** (żeby nie blokował zdjęć pod spodem),
  a „none” dziedziczą dzieci - przycisk nie dostawał kliknięć.
- Poprawka: na instancji `pky5JYXw5` pointer events **auto** + kursor pointer (rodzic zostaje „none”). Przy okazji
  usunięte puste akcje Click → Set Variant (bez wariantu) z obu wariantów komponentu (`mh6qd8ke_`, `rp3HkalbK`).
- Zasada: element klikalny wewnątrz ramki z pointer events „none” musi mieć sam ustawione „auto”.

### 2026-11-29 · Works: bez szarości na hover, lista CMS z powrotem bez komponentu — ✅
- Prośba Piotra: usunąć efekt przyciemniania (szarości) zdjęć na hover na `/works`; komponent zlikwidować, jeśli zbędny.
- Komponent `works-grid` `Z8nODCpnU` istniał tylko dla gestu Hover, więc: instancja odłączona (Detach) → zwykła lista
  CMS `Wh3PMAP_y` na stronie; usunięta kolorowa kopia zdjęcia i pointer events „none”; komponent usunięty.
  Wygląd siatki bez zmian (gap 60 / 70 px przywrócony na Desktop Large, bo Detach go wyzerował).
- `/works-2` (komponent `works-columns` z tym samym hoverem) **bez zmian** - prośba dotyczyła `/works`.
- Wpisy z 2026-11-28 / 29 o szarości na `/works` są nieaktualne.

### 2026-11-29 · Hover w menu: napis znów dzieli się kolorem na krawędzi pasa (2. raz) — ✅
- Problem (nagranie Piotra): po najechaniu napis zmieniał kolor płynnie cały naraz.
- Przyczyna: przy przenoszeniu kolorów na zmienne (2026-11-29, navi-top) kopia napisu w `wipe` dostała kolor
  **Text color** w stanie spoczynku i **Hover text color** tylko w stanie hover, więc przy zmianie wariantu Framer
  animował jej kolor (ciemny → jasny) na całej wysokości naraz.
- Poprawka: kopia ma **Hover text color we wszystkich wariantach** - `nav-primary-button` `VW0f6LmAa` (zmienna
  `KQrW0LFJK`) i `work` `QWpzGeI7u` (zmienna `lvOOiQAf6`, też w TextBlock/TextRun). Kopia jest widoczna tylko przez
  przycięty `wipe`, więc w spoczynku jej nie widać. Test: czerwona kopia bez tła pokrywa oryginał co do piksela
  (także po podniesieniu napisów o 4 px), pas 50% pokazuje podział koloru na krawędzi.
- Zasada: **kolor kopii w `wipe` nie może się zmieniać między wariantami** - zmienia się tylko wysokość `wipe`.

### 2026-11-29 · Otwarte menu: napisy linków 4 px wyżej nad kreską — ✅
- Prośba Piotra (screen menu: Work / Exhibitions / About / Contact). W `nav-primary-button` `pB54bUj0P` i `work`
  `GEthf1YJG`, we wszystkich wariantach: `text-mask` padding dolny 0 → 4 px, a odstęp nad napisem 48 → 44 px
  (`row` paddingTop / gap w `line above + text`), więc wysokość wierszy i rozstaw kresek się nie zmieniły.
  Napis hover w `wipe` też podniesiony o 4 px (bottom 2,5 → 6,5 / 1,5 → 5,5 / 3 → 7).

### 2026-11-29 · navi-top: wysokość paska 74 → 80 → 100 px — ✅
- Prośba Piotra (najpierw 80 px, tego samego dnia 100 px). Zmienione w komponencie `navi-top` `TResx8GqO`: pasek `kNqO7Bcte` (oba warianty), wariant
  **navi-closed** `lmfEqZApa` oraz `Bottom` panelu menu `OPG86_Pmg` w navi-closed (musi być równy wysokości paska).
  Dotyczy wszystkich instancji (Home, Works i kopie Home).

### 2026-11-29 · Hero: przy scrollu napis i rzeźba lekko ciemnieją i zjeżdżają 40 px w dół — ✅
- Prośba Piotra: tytuł „Land-Art / & Sculpture”, podtytuł i wycięta rzeźba po rozpoczęciu scrolla lekko ciemnieją
  i obniżają się o 80 px (efekt był wcześniej, ale zniknął - prawdopodobnie razem ze starym Hero `MbHe0i_sG`).
- **Rozwiązanie (wzór od Piotra: projekt „Wild Slider copy”, `hero-composition` `qbeIFS7Cg`):** efekt **Appear**
  z wyzwalaczem **Scroll Direction** na `wrapper` `ORa68RRJe` (zawiera `typo` i `photo wrapper`): opacity **0,6** (najpierw 0,8 - Piotr chciał mocniej),
  y **+40 px** (najpierw 80, Piotr zmniejszył do 40 tego samego dnia), tween 0,8 s (ease 0.44/0/0.56/1), replay.
  Przewinięcie w dół = zjazd i przyciemnienie, powrót w górę = wraca. Dziedziczone na Tablet / Phone. Strzałka i ikony social stoją w miejscu.
- ❌ Nie zadziałało (ten sam dzień), 3 podejścia ze **Scroll Transform** (`styleTransformEffect`, Scroll Target):
  (1) start od kotwicy `hero` - Hero jest sticky, nie działa jako cel; (2) pierwszy krok bez celu + `depth-entry-range`
  - działało tylko na Phone; (3) viewport end, `depth-entry-range` → `outro-text-start` - nie działało nigdzie.
  Wniosek: na tym Hero używać Appear / Scroll Direction, nie Scroll Transform.

### 2026-11-29 · navi-top: kolory na zmiennych - na Works ciemny pasek i ciemne menu — ✅
- Prośba Piotra: na `/works` (jasne tło) elementy paska w kolorze Night, a rozwinięte menu odwrotnie niż na Home
  (tło Night, białe napisy i kreski). Bez nowych wariantów - przez zmienne komponentu.
- `navi-top` ma 3 zmienne koloru: **Bar color** `IBnJLnl5N` (logo, linia i hamburger w zamkniętym pasku; domyślnie Paper),
  **Menu background** `hrxgmkT0G` (tło `menu-panel` + kolor napisu na hover; domyślnie Paper),
  **Menu color** `ZiFaCaRP9` (napisy, kreski, EN / PL, stopka menu, hamburger w otwartym; domyślnie Night).
- Zagnieżdżone komponenty dostały własne zmienne, podpięte w navi-top pod powyższe: `hamburger` `iC5Uupw39` -
  „Lines color (open)” `XADV2rb_n` (Paper) i „Lines color (closed)” `hlPacFUPv` (Night), osobno dla jego wariantów;
  `nav-primary-button` - „Text color” `FxCbXoZnI` (Night) i „Hover text color” `KQrW0LFJK` (Paper);
  `work` - „Text color” `xovFTNj4n` i „Hover text color” `lvOOiQAf6`. Wartości domyślne = dotychczasowy wygląd,
  więc Home i inne instancje się nie zmieniły.
- Instancja na Works `Cxpmcf8o_`: Bar color = Night, Menu background = Night, Menu color = Paper.
- Przy okazji: stopka menu (Instagram, Facebook, ©) była biała na białym tle - teraz bierze Menu color (na Home ciemna).
- ⚠ Kontrolki nowych zmiennych dało się ustawić na instancjach dopiero w kolejnym programie (w tym samym - błąd „Cannot apply”).

### 2026-11-29 · Works (Desktop Large): paralaksa - 4 kolumny przesuwają się względem siebie — 🟡 do oceny w Preview
- Prośba Piotra: ciekawa paralaksa kolumn listy projektów. Z 3 propozycji wybrał **wariant 1**: cztery niezależne listy CMS
  (pole **Works column**) z natywnym efektem Parallax o różnych prędkościach: 100 / 85 / 110 / 92%.
- Odrzucone: przesuwanie pojedynczych kafli (to nie kolumny) i CSS z animacją sterowaną scrollem (kod poza canvasem,
  brak efektu w Firefoksie).
- Koszt: na Desktop Large nie ma już rzędów, więc Works offset i „pierwszy rząd równo” tam nie działają.
  Stara siatka zostaje ukryta na Desktop Large (do porównania / powrotu) i bez zmian na Desktop.
- Poprawka (Piotr: „za mocno się ruszają”): różnice prędkości o połowę mniejsze - **100 / 93 / 105 / 96**.

### 2026-11-29 · Works: odsłanianie przyciętych krawędzi zdjęcia na hover — 🟡 do sprawdzenia w podglądzie
- Wzór: nagranie Piotra (okienko zdjęcia rośnie, zdjęcie się nie powiększa - widać więcej kadru). Ruch w bok i napis z
  nagrania pominięte (prośba Piotra).
- Odpowiedzi Piotra: `/works`, oba breakpointy; okienko rośnie **w przerwę** (siatka i sąsiedzi stoją); ok. 3% = **9 px**
  z każdej strony; **bez** efektu czarno-białego.
- Rozwiązanie natywne: komponent **work-image-reveal** z gestem Hover - zdjęcie jest o 9 px większe od okienka i
  przycięte; na hover okienko powiększa się o 9 px, a zdjęcie zostaje w miejscu. Przejście 0,4 s jak inne efekty.
- Poprawka (Piotr): **górna krawędź bez przycięcia i bez odsłaniania** - okienko rośnie tylko w boki i w dół. Wielkość zmniejszona do **6 px** (Piotr).
- Kolejna poprawka (Piotr): szybciej - **0,3 s** zamiast 0,4 s; zdjęcie na hover powiększa się o **1%** (od górnej krawędzi,
  żeby góra dalej nie była przycinana).
- Kolejna poprawka (Piotr): **podpis przesuwa się w lewo o 6 px** na hover, razem z lewą krawędzią ramki. Podpisy
  przeniesione do komponentu (inaczej nie reagują na jego hover); skutek: najechanie na podpis też uruchamia efekt.
- Hovera nie da się sprawdzić screenshotem - do potwierdzenia w Preview.

### 2026-11-29 · Works (Desktop Large): nierówna siatka wg zasad z Oraiste — 🟡 do oceny przez Piotra
- Prośba Piotra: zastosować na liście prac zasady z https://oraiste.qodeinteractive.com/uneven-portfolio/ (rozpisane w
  bibliotece inspiracji).
- Przeniesione: stałe przerwy w px (powyżej 1440 px = 80 px w poziomie i pionie) + ręczne przesunięcie zdjęcia w dół komórki
  na jedną z kilku pozycji (Top 0 / Nudge 24 / Middle 64 / Bottom 152 px ≈ 0 / 8 / 22 / 55% szer. kolumny).
- Sterowanie nowym polem CMS **Works offset** - Piotr może zmienić pozycję każdej pracy. Rozdanie startowe: piony u góry,
  poziome na zmianę góra / środek / dół. Tylko breakpoint Desktop Large; Desktop bez zmian (można przenieść z przerwą 70 px).
- Poprawka tego samego dnia (Piotr): **pierwszy rząd ma górne krawędzie zdjęć w jednej linii** (wszystkie Top), żeby siatka
  zaczynała się równo. Dodana też pozycja **Slight** (14 px ≈ 5%) do drobnych korekt.
- Przesunięcie przez gap karty + rozpórkę 1 px (padding nie da się podpiąć do pola CMS), jak w `/works-2`.

### 2026-11-29 · Works: szarość tylko po najechaniu na zdjęcie, nie na całą siatkę — 🟡 do sprawdzenia w podglądzie
- Problem (Piotr): zdjęcia robiły się czarno-białe, gdy kursor był gdziekolwiek nad komponentem (przerwy, podpisy),
  czyli praktycznie cały czas. Ma być: szarość tylko, gdy kursor jest nad którymś zdjęciem; ono jedno zostaje kolorowe.
- Przyczyna: gest Hover obejmuje cały obszar komponentu.
- Rozwiązanie (natywne): instancje `works-grid` (`/works`) i `works-columns` (`/works-2`) mają **pointer events: none**,
  a ramki `media` ze zdjęciami **auto**. Hover komponentu włącza się więc tylko, gdy kursor wejdzie na zdjęcie.
  Na samym wariancie komponentu Framer nie pozwala tego ustawić, stąd ustawienie na instancji.
- Nie da się sprawdzić hovera screenshotem - do potwierdzenia w podglądzie (Preview).

### 2026-11-28 · Kopia Works w dwóch kolumnach z mieszanymi rozmiarami zdjęć (`/works-2`) — 🟡 do oceny przez Piotra
- Prośba Piotra: dwie kolumny wyśrodkowane, lewa wyrównana do prawej krawędzi, prawa do lewej, przerwa 8 px; rozmiary
  mieszane; tytuł w lewej kolumnie pod lewą krawędzią zdjęcia, w prawej pod prawą.
- Rozmiar sterowany nowym polem CMS **Grid size** (Large / Medium / Small) - Piotr może go zmieniać per praca. Na start
  rozmiary rozdane na przemian (wzór L, S, M, L, S, M, M, S, L, M, S, L).
- Oryginalna strona `/works` i jej komponent bez zmian.
- Poprawka tego samego dnia (Piotr): zamiast rzędów - **dwie niezależne kolumny z równym odstępem w pionie** (dwie listy
  CMS filtrowane nowym polem **Column** Left / Right), węższe (max 880 px), podpisy na razie ukryte. Komponent
  `works-columns` z gestem Hover zastąpił `works-grid-2col`.

### 2026-11-28 · Works: po najechaniu na zdjęcie pozostałe robią się czarno-białe (natywnie) — 🟡 do sprawdzenia w podglądzie
- Wzór: nagranie Piotra (strona Teri Sanders). Tylko natywne funkcje Framera, bez komponentów kodowych.
- Wersja 1 (zmienna strony „Gallery hover” + Set Variable na Mouse Enter / Leave, Grayscale podpięte do zmiennej)
  **nie zadziałała w podglądzie** - usunięta.
- Wersja 2: lista CMS zamieniona w komponent **works-grid** z gestem **Hover** (Grayscale 100% na zdjęciach, przejście
  0,4 s); najechane zdjęcie pokazuje kolorową kopię (Hover → opacity 1). Kopia jest obok zdjęcia, nie w nim, bo filtr
  działa też na dzieci. Sprawdzone screenami: szarość działa, kopia przywraca kolor. Szczegóły: `framer-map.md`.

### 2026-11-28 · Hover w menu: napis znów dzieli się kolorem na krawędzi pasa — ✅
- Problem (Piotr): po najechaniu tekst zmieniał kolor „cały naraz” zamiast dzielić się na krawędzi wjeżdżającego pasa.
- Przyczyna: biała kopia napisu w `wipe` nie leżała na oryginale. W `nav-primary-button` była przypięta w Variant 1 / Hidden
  Top −82 px, a w Active Bottom 13 px (ok. 10 px wyżej niż oryginał); w `work` w Variant 2 Bottom 13 px przy 3 px w pozostałych.
- Poprawka: kopia przypięta zawsze od dołu, tak by pokrywała oryginał w każdym wariancie:
  `nav-primary-button` `VW0f6LmAa` Bottom **2,5 px** (Variant 1 / Hidden, `wipe` Bottom −1 px) i **1,5 px** w Active (`wipe` Bottom 0);
  `work` `QWpzGeI7u` Bottom **3 px** we wszystkich wariantach. Sprawdzone screenem: kopia na czerwono bez tła pokrywa
  czarny oryginał co do piksela; stan „w połowie” (pas 50%) pokazuje podział koloru na krawędzi.
- Zasada: kopia napisu w `wipe` musi mieć w każdym wariancie to samo położenie względem `row` co oryginał - przy zmianie
  paddingu, kreski lub presetu tekstu sprawdzić to tym samym testem (czerwona kopia, `wipe` bez tła).

### 2026-11-28 · navi-top wysuwa się tylko na samej górze strony — ✅
- Piotr: pasek górny wysuwał się dopiero na samej górze ekranu, a zaczął się pokazywać dużo wcześniej. Instancja
  `OIeRrf3DF` była **fixed** z appear **Scroll Direction** (pokazuje się przy każdym przewinięciu w górę, w dowolnym miejscu).
- Rozwiązanie (wzór: dawny `nav-bar-scroll`): pasek **absolute** na górze strony (piny L/R/T = 0, szerokość 100%,
  z-index 10) + appear **In View**, próg 0, replay; stan schowany Y −40 px + opacity 0, 0,4 s.
  ⚠ Z Y −74 px (cała wysokość paska) pasek się nie pokazywał: schowany był w całości nad ekranem, więc In View
  nigdy nie zaskakiwał. Przesunięcie musi zostawić część paska w kadrze (jak w dawnym `nav-bar-scroll`). Pasek przewija się razem ze stroną
  i wjeżdża ponownie dopiero, gdy wrócimy na samą górę. Dziedziczone na Tablet / Phone.
- ❌ Nie zadziałało (tego samego dnia): appear **Scroll Target** na Hero (Hero jest sticky, więc pasek byłby widoczny za
  długo) ani na niewidocznym znaczniku 160 px u góry strony (pasek w ogóle się nie pokazywał). Znacznik usunięty.
- Konsekwencja: otwarte menu (roleta) też jest przypięte do góry strony, nie do ekranu. Ponieważ pasek jest dostępny
  tylko na górze, menu otwiera się zawsze z góry strony; przewijanie z otwartym menu do sprawdzenia w podglądzie.

### 2026-11-28 · Ręcznie rysowane kreski: przezroczystość w opacity warstwy, nie w masce — ✅
- Piotr pytał, czemu kreski hamburgera są szarawe. Przyczyna: maska SVG wszystkich ręcznie rysowanych kresek
  (`bar-line`, `Navi-line`) miała w pliku `opacity=".45"`, a maska w trybie Alpha przepuszcza tylko 45% koloru.
- Zmiana: nowa maska bez opacity (asset `DbLHd9RVP9FabMlwOttH2pGtT4E.svg`, 1169×3, ta sama linia), podmieniona we
  wszystkich 115 kreskach; opacity każdej kreski pomnożone ×0,45, więc kolor na stronie bez zmian
  (80% → 36%, 100% → 45%, warianty z własnym opacity: 60% → 27%, 100% → 45%; 0 zostaje 0).
- Od teraz jasność kreski ustawia się zwykłym **opacity warstwy** kreski. Nowe kreski z tą maską bez obniżonego
  opacity będą w pełni białe/czarne.

### 2026-11-28 · Menu: ciemny pas na hover ma szerokość kreski — ✅
- Problem (screen Piotra): w otwartym menu tło hover (`wipe`) było szersze od kreski pod linkiem. Przyczyna: `wipe` jest
  Absolute z pinami L/R = 0, a elementy absolutne ignorują padding rodzica; kreska (w stacku) była wcięta o 80 px
  z paddingu instancji w navi-top, więc pas wychodził 80 px poza kreskę z każdej strony.
- Rozwiązanie: w `nav-primary-button` i `work` napis, kreska i `wipe` siedzą we wspólnej ramce `row`; boczne wcięcie
  zostaje na korzeniu (zmienna „Padding navi links”, teraz tylko boki), górne 48 px przeniesione do `row` (stałe), żeby pas
  dalej sięgał do kreski wyżej. Instancje poza menu (Home, „navi - logo center”) wyglądają jak wcześniej.
- Framer API nie pozwolił podpiąć nowej zmiennej paddingu do ramki („Expected a variable resolving to number”), stąd
  stałe 48 px zamiast osobnej zmiennej.
- Cienka linia w `wipe` wariantu Active (`zAtYvoa7K`, Top 85 px, przecina napis) **zostaje bez zmian** - decyzja Piotra (2026-11-28): „nie ruszaj linii”.

### 2026-11-21 · navi-top: menu otwiera się jak „roleta” (wzór: benjamin-nespoulous.com) — 🟡 w toku
- Wzór z nagrania Piotra: cały panel w kolorze tła **zjeżdża z góry** z treścią (stopka jedzie na krawędzi),
  ostra krawędź, bez przenikania koloru. Ruch: wolny start, mocne przyspieszenie, miękkie hamowanie
  (~0,8 s otwieranie, ~0,55 s zamykanie). Linki wysuwają się spod maski od dołu, po kolei, gdy panel prawie dojechał.
- Kroki 1–5 zrobił Piotr: `menu-panel` (`OPG86_Pmg`, Absolute, piny L/R/B, 100vh, Night, z-index 0; w navi-closed
  **Bottom 74 px** = panel schowany nad paskiem), pusta rozpórka `100vh` (`rYB7_toMi`) trzyma wysokość otwartego
  menu, tło usunięte z wariantów. Przejścia: navi-open Bezier `0.8, 0, 0.2, 1` 0,8 s; navi-closed ta sama krzywa 0,55 s.
- Krok 6 (Claude): **napis wysuwa się spod swojej kreski, kreski stoją**. Ruch jest w komponentach linków:
  `nav-primary-button` i `work` dostały ramkę `text-mask` (Overflow Clip) wokół napisu i wariant **Hidden**
  (`TUbLR9wld`, `b6EX11KgP`: napis Offset Y 110 px). W `navi-top` → navi-closed instancje linków mają wariant
  Hidden, w navi-open domyślny. Przejścia na napisie: wejście Ease Out `0.22, 1, 0.36, 1` 0,45 s, opóźnienie
  **0,6 s** (`work`) / **0,65 s** (pozostałe); wyjście (Hidden) Ease In `0.5, 0, 0.75, 0` 0,25 s bez opóźnienia.
- Pierwsza wersja kroku 6 (maski wokół całych instancji w `navi-top`) nie działała — napisy w ogóle się nie
  pojawiały: w navi-open nie było zapisanej wartości Offset Y, więc Framer nie miał do czego wracać (ta sama
  pułapka co „0 → 0,01 px”). Zasada: wartość docelową przesunięcia zawsze wpisuj jawnie (0,01 px).
- Ograniczenie Framera: przejścia nie da się podpiąć pod zmienną komponentu, więc każdy link z osobna nie może
  mieć innego opóźnienia (stagger tylko `work` vs reszta). Pełny stagger = osobne warianty, na razie zbędne
  (na nagraniu odstępy są minimalne).

### 2026-11-21 · Logo jako jeden plik SVG (kopia w navi-top) — ✅
- Na prośbę Piotra luźna kopia logo w komponencie `navi-top` (ramka `Nav-logo` z 12 literami Mansalva, `sP1ezmbA0`)
  zamieniona na **jeden kształt SVG**: ramka `Nav-logo` (`F5MtxN40v`, link „/”, aria-label „Ewa Dąbrowska, home”)
  → w środku `logo-mask` (`WKt631F5Z`, 160,27×24,04 px): ramka z wypełnieniem **Paper** i logo SVG jako **maską**
  (kolor logo zmienia się wypełnieniem/tokenem). Wcześniejszy węzeł SVG `PJH3rc6S2` usunięty. Kształty liter wzięte z fontu Mansalva (OFL) z dokładnie tymi samymi
  obrotami, skalami, przesunięciami i pochyleniem −8° co w ramce; odchyłki < 1 px.
- Plik źródłowy: `content/logo/ewa-dabrowska-logo-white.svg` (biały, 160×24 px).
- Logo w wariantach paska (`fk9xGa13z`) nadal jest z liter — tej zamiany nie robiliśmy.

### 2026-11-21 · navi-top: Contact ↔ EN / PL zamieniają się płynnie przy otwieraniu menu — ❌ wycofane
- **Wycofane tego samego dnia na prośbę Piotra** (robi własne zmiany): przywrócony stan sprzed animacji —
  Contact i EN / PL znów tylko ukrywane (`visible`), bez przesunięć i własnych przejść; Contact w zamkniętym
  pasku znów ma Pointer Events: none. Poniżej opis wycofanej wersji (do ewentualnego powrotu).
- Inspiracja: nagranie Piotra (logo ↔ FR / EN: element wychodzący blednie i zjeżdża w dół, wchodzący po chwili
  pojawia się z góry).
- `nav-contact` i `nav-lang` (to samo miejsce po prawej) nie są już ukrywane (`visible`), tylko animowane:
  navi-open → Contact opacity 0 / Offset Y +10 px, EN / PL opacity 1 / 0; navi-closed → Contact opacity 1 / 0,
  EN / PL opacity 0 / Offset Y −10 px. Przejścia na warstwach: Ease Out 0,3 s; element wchodzący z opóźnieniem 0,15 s.
- Niewidoczny element ma Pointer Events: none (żeby nie łapał kliknięć). Contact w menu zamkniętym ma teraz
  Pointer Events: auto (wcześniej none — nie dało się go kliknąć).
- ⚠ Pułapka Framera: wartość **0** nadpisana w wariancie podrzędnym (navi-closed) bywa gubiona — Contact dziedziczył
  przesunięcie +10 px z navi-open i był przesunięty w dół w zamkniętym pasku. Dlatego w navi-closed Contact ma
  Offset Y **0,01 px** (niewidoczne). Nie zmieniać na 0.
- Przy zamykaniu ruch jest odwrócony (EN / PL odjeżdża w górę, Contact podjeżdża z dołu) — wersja „zawsze w dół”
  wymagałaby dodatkowych wariantów.

### 2026-11-21 · Linki w menu: hover z „wjeżdżającym” tłem i dzielonym kolorem tekstu — ✅
- Komponent `nav-primary-button` (`pB54bUj0P`, instancja w `navi-top` → `navi-open`): na najechanie od dołu wjeżdża
  ramka `wipe` (Paper, Absolute, pin L/R/B = 0, Overflow Clip, wysokość 0% → 100%), a w niej kopia tekstu (Night,
  pin Bottom 3 px, środek). Tekst zmienia kolor dokładnie na krawędzi tła (inspiracja: nagranie Piotra).
- Warianty: **Variant 1** (Mouse Enter → Active) i **Active** (Mouse Leave → Variant 1), przejście Ease 0,4 s.
  Gesture-variant Hover zastąpiony interakcjami, bo tło nie zjeżdżało płynnie.
- Instancja w menu ma własny efekt Hover (opacity 50%), który prawdopodobnie koliduje z wariantami (tło nie zjeżdża
  płynnie) — Piotr usuwa go sam (2026-11-21).
- Tekst „Work” jest na sztywno w obu kopiach; przy kolejnych linkach dodać zmienną String `Title` podpiętą do obu.

### 2026-11-20 · Logo identyczne we wszystkich wariantach paska — ✅
- Problem: litery logo „rozlatywały się” przy wejściu paska (zmiana wariantu). Wzorzec = logo Piotra w wariancie
  Desktop White (`iyXc2Haid`: ramka 203×38 px, litery ułożone swobodnie, pochylenie −8°) — **nie zmieniać**.
  Pozostałe warianty miały stare nadpisania rozmiaru (auto), więc Framer animował różnicę.
- Rozwiązanie: nadpisania logo w wariantach zresetowane (zostały tylko: opacity 0 + brak klikania w Open,
  ciemny preset liter w Black). Litery mają zawsze 29 px (presety Logo Script / Dark bez zmian rozmiaru na
  tablecie i telefonie), a na telefonie całe logo jest pomniejszone skalą 0,8 — litery się nie rozsuwają.
- Zasada: logo zmieniamy tylko w wariancie Desktop White; w innych wariantach nie nadpisywać jego rozmiaru
  ani pozycji liter.

### 2026-11-20 · Pasek nawigacji: stabilny układ i przenikanie zamiast znikania — ✅
- Problem (nagranie Piotra): przy otwieraniu menu linia pod paskiem przesuwała się w górę, a EN / PL wjeżdżał
  z prawej. Przyczyna: logo i Contact były w wariantach Open **ukrywane** (`visible: false`), więc wiersz
  zmieniał wysokość, a EN / PL pojawiał się w układzie dopiero przy przełączeniu.
- Rozwiązanie / zasada: elementy paska są zawsze w układzie, warianty zmieniają tylko **opacity** i
  `pointerEvents`; EN / PL leży absolutnie w miejscu Contact. Hamburger dostał obszar kliknięcia 44×44 px
  (padding wiersza zmniejszony, by pasek miał tę samą wysokość). Usunięty nieużywany ukryty tekst logo.

### 2026-11-20 · Hero: kolejność wejścia elementów w „typo” — ✅
- Poprawka Piotra: najpierw hasło (0,3 s, linia po linii, z lekkim rozmyciem), a mały napis i linia pojawiają
  się **razem z paskiem nawigacji (1,6 s)**. (Pierwsza wersja szła z góry na dół: napis → linia → hasło.)
- Hasło używa Text Effect (podział na linie) zamiast przesuwania całego bloku o 200 px.

### 2026-11-20 · Logo bardziej autorskie i nieregularne — ✅
- Piotr: logo może być mniej czytelne, bardziej autorskie. Zostaje Mansalva, ale każda litera jest osobną
  warstwą z lekko innym obrotem (±3–8°), przesunięciem w pionie (±3 px) i wielkością (0,9–1,22; większe E i D)
  — efekt ręcznego podpisu. Całość pochylona −8°. Litery mają `ariaHidden`, nazwę czyta aria-label linku.
- Zmiana fontu/rozmiaru nadal przez presety Logo Script / Logo Script Dark; „charakter pisma” — przez obroty
  i przesunięcia liter (warstwy logo-E, logo-w, …).

### 2026-11-20 · Logo: **Mansalva** (suchy pędzel) z lekkim pochyleniem — ✅
- Piotr: zachować charakter Rock Salt, ale „odrobinę” bardziej jak pisane piórem / pędzlem (wzór: logo
  talkingwalls.co.il — pochylona, pędzlowa kreska). Wybrany **Mansalva** (suchy pędzel, zmienna grubość kreski),
  pochylenie −8° na węźle tekstu `kAw3N4j00`, kontur 0,3. Rozmiar 29 / 27 / 21 px. Próbki: ramka
  „Logo — próbki: pióro / pędzel”. Mocniejszy krok w stronę pędzla: Kaushan Script.

### 2026-11-20 · Hero: hasło wybrane przez Piotra — ✅
- **„Land art, sculpture, and sound — a tender look at the Earth”** (z listy propozycji opartych na słowach
  artystki; „tender” ← „czułość” z opisu pracy „Mama”). Nad nim mały napis — **roboczy**: „Ewa Dąbrowska ·
  sculptor & land artist” (do podmiany, gdy będzie lepszy).

### 2026-11-20 · Hero: nowe hasło, wyśrodkowane (wzór: talkingwalls.co.il/gallery) — zastąpione (wyżej)
- „Land art, sculpture and sound — on humans, animals and the Earth” — rozwinięcie tematu z briefu
  („Land-Art & Sculpture on Humans, Animals and the Earth”) + „sound” (Piotr dopisał je w hero). Bez nowych faktów.
- Wersaliki Instrument Serif 52 / 44 / 32 px, środek ekranu, 2–3 linie (jak na stronie-wzorze).
- Do akceptacji Piotra / artystki. Alternatywy: „Sculpture and land art shaped by nature — on humans, animals
  and the Earth”, „Land art, sculpture and sound — works on humans, animals and the Earth”.

### 2026-11-20 · Logo: **Rock Salt** — surowe, szkicowe pismo — ✅
- Mr Dafoe „trochę za grzeczne” (Piotr). Wybrany **Rock Salt** z 40 próbek ekspresyjnych (ramka „Logo — próbki:
  ekspresyjne”) — wygląda jak pisane patykiem / węglem, pasuje do land artu. Rozmiar 26 / 24 / 19 px (font jest
  szeroki; na telefonie musi zmieścić się między hamburgerem a Contact).
- Poprawka tego samego dnia: napis **−20%** (20,8 / 19,2 / 15,2 px) i **grubsza kreska** przez kontur 0,6 w kolorze
  tekstu (Rock Salt ma tylko jedną grubość). Kontur da się ustawić tylko w presecie, więc warianty Black
  (jasne tło) używają osobnego presetu **Logo Script Dark**.
- Grubsze alternatywy na wypadek dalszych poprawek: Knewave, Sedgwick Ave Display, Permanent Marker, Mrs Sheppards.

### 2026-11-20 · Logo: zmiana na grubszy, „artystyczny” font — **Mr Dafoe** — zastąpione (wyżej)
- Piotr chciał bardziej kreatywnego stylu i grubszej kreski niż Parisienne. Wybrany **Mr Dafoe** (pędzelkowy
  podpis) z 31 próbek (ramka „Logo — próbki: grubsza kreska”). Rozmiar 36 / 32 / 28 px. Zmiana tylko w presecie
  Logo Script. Inne mocne kandydatury: Kaushan Script, Yesteryear, Mrs Sheppards, Damion.

### 2026-11-20 · Logo w pasku: „Ewa Dąbrowska” pismem odręcznym (Parisienne) — zastąpione (wyżej)
- Na prośbę Piotra logotyp SVG zastąpiony tekstem w foncie **Parisienne** (preset Logo Script). Wybrany z 18
  próbek (ramka na stronie „Robocze”) — czytelny w małym rozmiarze, poprawne „ą”, darmowa licencja (OFL).
  Odpadły m.in. Mrs Saint Delafield, Herr Von Muellerhoff, Monsieur La Doulaise — brak „ą”.
- Zmiana fontu = zmiana fontu w presecie Logo Script. Miejsce na własny znak artystki nadal aktualne.

### 2026-11-20 · Hero: zdjęcie na całą sekcję + przyciemnienie, tekst na dole po lewej — ✅
- Zdjęcie „Stwór 6” (dodane przez Piotra) wypełnia całe hero na każdej szerokości (wcześniej miało stały
  rozmiar 1482×988 i na telefonie pokazywało same drzewa). Nad nim osobna warstwa **photo-dim** (Ink, 40%).
- Napis „Land Art / & Sculpture” przeniesiony na dół, do lewej, nad trawą pod rzeźbą (druga linia z wcięciem),
  żeby nie zasłaniał twarzy rzeźby.
- Ograniczenie: Framer nie przyjął punktu ostrości zdjęcia (image position) — kadr jest wyśrodkowany.
- Uwaga: tło breakpointów Home jest teraz puste (ręczna zmiana) — Framer zgłasza błąd „breakpoint musi mieć
  nieprzezroczyste tło”; do decyzji Piotra.

### 2026-11-20 · Otwarte menu wg szkicu Piotra (`JfmuN1_YU`, strona „Robocze”) — ✅
- Jedna wyśrodkowana kolumna wersalikami: Work · Exhibitions · About · Contact · Publications, pod każdą
  pozycją ręcznie rysowana linia na całą szerokość. **Performance pominięte.**
- U góry tylko kreska zamykania (lewo) i EN / PL (prawo) — logo i przycisk Contact ukryte w otwartym menu.
- Na dole: Instagram · Facebook (lewo) i „© 2026 Ewa Dąbrowska. All rights reserved.” (prawo) zamiast
  drugiego przełącznika EN / PL ze szkicu.

### 2026-11-20 · Układ paska: hamburger po lewej, logo na środku, Contact po prawej — ✅
- Na prośbę Piotra, we wszystkich 9 wariantach Nav Bar (też w otwartym menu). Contact = istniejący
  komponent „Nav bar button outlined”. Logo jest wyśrodkowane dzięki dwóm bocznym kolumnom o równej szerokości.
- Pasek urósł o ok. 10 px (przycisk Contact ma 34,5 px wysokości).

### 2026-11-20 · Menu nawigacji: hamburger → pełny ekran w komponencie Nav Bar — ✅
- Pasek = tylko logo + hamburger na wszystkich szerokościach. Klik otwiera wariant **Open** tego samego
  komponentu (tło Night #1B1B1B, min. 100vh) — **bez overlay i custom code** (wymóg Piotra).
- Kolumna 1 (duży Instrument Serif): Work · Exhibitions · About · Contact. Kolumna 2 (mniejszy):
  Publications · Performance, pod nimi EN / PL, potem Instagram · Facebook. Hamburger w Open = jedna kreska.
- Osobne warianty dla Desktop / Tablet / Phone (zamknięte White/Black + Open), żeby zamknięcie wracało do
  właściwego rozmiaru. Tablet dostał własne warianty (wcześniej używał mobilnych).
- Pasek zostaje u góry strony (absolute), nie przyklejony — żeby nie kolidował ze sticky paskami sekcji.
- **Linki na razie bez `href`** (podstrony wstrzymane); social bez URL — brak adresów od artystki.
- Ograniczenie: Framer bez overlay nie blokuje przewijania strony pod otwartym menu.

### 2026-11-20 · Kolejność warstw: Nav Bar > Footer Bar > Main — ✅
- Footer Bar przestał się wysuwać: `footer-bar-fixed` i `Main` miały ten sam z-index (9), a Main leży
  dalej w kolejności warstw, więc przykrywał pasek. **Main obniżony do 8** (Footer Bar 9, Nav 10).
- Zasada: nav-bar-scroll > footer-bar-fixed > Main. Nie wyrównywać tych wartości.

### 2026-11-20 · „Where to see” znika z menu — będzie częścią Exhibitions — ✅
- **Decyzja (Piotr):** usuwamy osobną pozycję menu i podstronę **Where to see** (`/where-to-see`).
  Mapa prac i lista miejsc trafią na podstronę **Exhibitions**.
- **Menu (6 pozycji):** Work · Exhibitions · Film / Performance · Publications / Press · About · Contact
  (+ przełącznik EN / PL).
- **Powód:** treść „gdzie zobaczyć prace” pasuje do Exhibitions; lżejszy pasek nawigacji.
- 🟡 **Otwarte:** czy na Home zostaje trzeci przycisk „Gdzie zobaczyć moje prace” (prowadziłby do
  Exhibitions); czy blok „Gdzie zobaczyć” na stronach projektów zostaje (zakładamy, że tak).
  Mapa to pomysł artystki — przekazać jej zmianę w kolejnej wersji dokumentu ustaleń.

### 2026-11-15 · Strona = projekt zaliczeniowy kursu KLIKA — ✅
- Strona Ewy jest jednocześnie projektem końcowym kursu KLIKA. Wymagania (21 punktów z Notion, przepisane
  dosłownie) i ich statusy są w `docs/zaliczenie-klika.md`; punkty wymagające pracy oznaczone w backlogu **[KLIKA]**.
- Osobny plik, a nie sekcja backlogu: to stała lista wymagań z zewnątrz, którą sprawdza się w całości
  przed oddaniem, a backlog to bieżący plan prac klientki.
- Konsekwencja: wstrzymane podstrony i Layout Template są **wymagane do zaliczenia** (min. 1 zalinkowana
  podstrona) — do decyzji Piotra, kiedy je odblokować.

### 2026-11-15 · Prace we Framerze bez brancha; podstrony wstrzymane — ✅
- **Plan Framera tego projektu nie obejmuje branchy** („Branching is not included in this project’s plan”).
  Zmiany AI trafiają od razu do głównej wersji. Bezpiecznik: strona nie jest opublikowana, a każda zmiana
  jest w historii wersji Framera. Zmiany w istniejących elementach (np. Home) zawsze ze screenshotami.
- **Podstrony i szablon stron wstrzymane** na prośbę Piotra — menu ma docelowe pozycje, ale bez linków.
- **Na tablecie (810 px) pasek nawigacji używa wariantów mobilnych** (logo, EN / PL, hamburger), jak na
  telefonie — pełne menu z 7 pozycjami nie mieści się w 810 px. (Od 2026-11-20 pozycji jest 6.)
- **Przełącznik EN / PL** jest na razie tylko wizualny (EN aktywny, PL wyszarzony).
- **Dane w CMS po angielsku:** materiały, miejsca i kontekst prac przetłumaczone z portfolio wiernie, bez
  dodawania faktów; tytuły prac zostają oryginalne (pole *Original title* = polski tytuł).
- **Typ wystawy** w CMS ustawiony tylko tam, gdzie portfolio go podaje (indywidualna / zbiorowa itd.).

### 2026-11-14 · Repozytorium wieloprojektowe — ✅
- Repo przestaje być tylko bazą wiedzy Ewy: każdy projekt (także krótkie) dostaje folder
  `projects/<nazwa>/`; ten projekt przeniesiony do `projects/ewa-dabrowska/` (historia gita zachowana).
- Główny `CLAUDE.md` = spis projektów + zasady wspólne (Framer, definition of done); `CLAUDE.md`
  tego folderu = tylko specyfika Ewy. Skille `/add-work` i `/framer-audit` żyją w
  `projects/ewa-dabrowska/.claude/skills/`.
- **Powód:** użytkownik prowadzi wiele projektów, część krótkich — osobne repo dla każdego to
  za dużo zachodu, a wspólny główny `CLAUDE.md` mieszałby kontekst Ewy z innymi projektami.

### 2026-11-14 · Footer Bar — wysuwanie z góry przy stopce — ✅
- Komponent **Footer Bar** (`CZImlwXQG`) przełącza się Hidden → Visible, gdy znacznik `footer-revealed`
  (`mHZutgMyh`) wjedzie w widok. Warianty Visible miały opacity 0 (pasek się nie pokazywał) — ustawiono 1.
- **Wysuwanie z góry:** w Hidden zawartość (`xLBQXSdqJ` rząd + `QyRvqp2GG` linia) ma `translateY −59px`,
  w Visible **`0.01px`**. Nie zmieniać na `0px`: Framer traktuje 0 w wariancie-replice jak brak
  nadpisania i dziedziczy −59px z Hidden (pasek znika). Korzenia wariantu nie da się przesunąć.
- Animacja: tween 1 s, ease (0.22, 1, 0.36, 1), w Visible opóźnienie 0,25 s.

### 2026-11-14 · Przełącznik języków, e-mail, materiały źródłowe — ✅
- **Przełącznik języków EN/PL w pasku nawigacyjnym.** Strona powstaje po angielsku, wersja polska
  dojdzie później — ale miejsce na przełącznik (EN / PL) projektujemy w Nav Bar **od razu**, na
  desktopie i w menu mobilnym, żeby nie przebudowywać nawigacji na końcu.
- **E-mail `e.dabrowska@mail.com` jest przykładowy (placeholder).** Nie traktować jako prawdziwego;
  prawdziwy adres przekaże artystka. Do tego czasu nie podpinać `mailto:` ani formularza do niego.
- **Materiały źródłowe na Google Drive** (portfolio PDF, zdjęcia Ewy, zdjęcia prac):
  https://drive.google.com/drive/folders/1ODdjKarffSbNv4YrUwelKkm0PLBD317T — portfolio przepisane do
  `content/sources/portfolio-2026-09.md`; baza `content/works.csv` zbudowana z portfolio (31 prac).

### 2026-11-14 · Kolejność prac i logo (wiadomości od artystki z 7.10.2026) — ✅
Zapisane w `docs/ustalenia/ustalenia-strony-v3.pdf` (pkt 7 i 8).
- **Kolejność prac (Work):** od najnowszych, ręcznie: 1. „Słoneczny Stwór”, 2. „Tancerz”,
  3. „Dziki” (z patyków); dalej wg wyczucia projektanta. Propozycja na Home: te same trzy
  (+ ew. 1–2 kolejne). ✅ Potwierdzone: „Dziki” = praca podpisana na stronie jako „Herd” (slug `herd`; tytuł w portfolio „Herd”, folder na Dysku „Stado”).
- **Logo:** start z logotypem — imię i nazwisko ładnym fontem (artystce bardzo się podoba).
  Własny znak: artystka spróbuje naszkicować (w podróży, bez terminu) — zostawiamy na niego
  miejsce, potem ewentualnie motyw przewodni strony. Strona nie czeka na znak.

### 2026-11-14 · Ustalenia z klientką (dokument „Ustalenia strony”, v2) — ✅
Źródło: komentarze artystki do v1 dokumentu ustaleń → podsumowanie w `docs/ustalenia/ustalenia-strony-v2.pdf`
(źródło HTML obok; PDF generowany z HTML przez Chromium/Playwright).
- **Cele i odbiorcy:** zaakceptowane wszystkie propozycje (wizytówka dla instytucji, galeria
  pod współprace, marka własna; wspierająco: media, archiwum sztuki efemerycznej, warsztaty).
  Główna persona: osoby decyzyjne z budżetem.
- **CTA:** dwa równorzędne przyciski „Zobacz realizacje” i „Kontakt”. ❌ Kup / Zapytaj o
  współpracę / Napisz do mnie / Zobacz terminy.
- **Nowe (pomysł artystki):** „Gdzie zobaczyć moje prace” — podstrona z mapą prac (PL + Europa),
  pinezka → zdjęcie, tytuł, rok, miejsce + „Otwórz w Mapach Google”; lista miejsc pod mapą;
  blok „Gdzie zobaczyć” na stronie projektu; trzeci, spokojniejszy przycisk na Home.
  🟡 Otwarte: prace efemeryczne (pomijać / oznaczać), lokalizacje prywatne.
- **Kontakt:** widoczny adres e-mail (podstrona Contact + stopka) + formularz jako uzupełnienie.
  ❌ telefon, ❌ newsletter.
- **Home:** wybrane projekty (3–5), krótko o artystce, logotypy instytucji.
  ❌ belka „Nowości” (powód: rzadkie aktualizacje), ❌ sekcja „Featured”.
- **Menu (nazwy robocze):** Work · Where to see _(usunięte 2026-11-20 → Exhibitions)_ · Exhibitions (jedna lista, bez podziału na
  nadchodzące/aktualne/archiwalne) · Film / Performance (YouTube) · Publications / Press · About · Contact.
  ❌ News, ❌ Creative Process.
- **Wciąż otwarte:** strony-inspiracje. (Kolejność projektów i logo — ustalone, wpis wyżej.)

### 2026-11-14 · Język strony — ✅
- **Decyzja:** najpierw wersja EN, wersja PL dodana pod koniec prac (przełącznik języków,
  lokalizacja Framera) — tak zakomunikowano klientce w dokumencie ustaleń.

### 2026-11-14 · Źródło prawdy dla prac: `content/works.csv` → Framer CMS — 🟡
- **Decyzja:** Dane o pracach (tytuły, lata, materiały, opisy) edytujemy najpierw w
  `content/works.csv` w repo; Claude synchronizuje je do kolekcji CMS „Works” we Framerze.
  Zdjęcia żyją we Framerze (asset store), w CSV trzymamy ich nazwy/URL.
- **Powód:** historia zmian w git, możliwość masowych poprawek i generowania tekstów
  (opisy, alt-teksty, PL/EN) przez Claude, jedna kanoniczna lista do wniosków grantowych/CV.
- **Alternatywa:** CMS we Framerze jako jedyne źródło (prościej, jeśli treści będzie
  edytować artystka sama w Framerze) — wtedy CSV tylko jako okresowy eksport.

### 2026-11-14 · Repo jako baza wiedzy, Framer jako źródło prawdy dla wyglądu — ✅
- **Decyzja:** Wygląd, layout i komponenty utrzymujemy wyłącznie we Framerze. Repo zawiera
  wiedzę, ustalenia, treści i dane. `docs/design-system.md` i `docs/framer-map.md` to
  mapy/snapshoty, aktualizowane po zmianach.
- **Powód:** Framer nie ma pamięci kontekstu między sesjami AI; repo daje Claude stały kontekst.

### (wcześniej) · Kierunek wizualny: ciemna galeria + duży szeryf + efekty scrolla — ✅
- Odtworzone ze stanu projektu. Powody/inspiracje: _TODO — dopisać, jeśli były ustalenia_.

## 2026-12-02 - 404: nagłówki 2-8 w jednej linii
- Decyzja: nagłówki wszystkich prac oprócz Sun Creature są jednolinijkowe (Desktop i Tablet: szerokość wg treści, bez maxWidth). Ramka „404 headlines” (`wajfB1Psj`) ma stałą wysokość dwóch linii (Desktop 100px, Tablet 84px) i wyśrodkowanie w pionie, więc jedna linia stoi na środku dwulinijkowego nagłówka Sun Creature. Na Phone teksty łamią się do szerokości ekranu (w jednej linii by się nie zmieściły).
- Powód: prośba użytkownika.

## 2026-12-02 - 404: ostatni krok ma przyciski „Go Home” i „Start Again”
- Decyzja: na kroku 08/08 (To Myself) lewy przycisk paska 404 mówi „Go Home” i prowadzi na stronę główną (ten sam adres co „Go Home” w nagłówku), a prawy mówi „Start Again” (dalej prowadzi do Sun Creature). Zrobione w kodzie `ArtworkMorph404.tsx` (`barLabels`, `LAST_SLUG = "do-siebie"`), bez zmian w CMS. Działa w podglądzie i na stronie; canvas Framera pokazuje tytuły z CMS. Strzałka w lewo na klawiaturze nadal cofa do Ear of Grain.
- Powód: prośba użytkownika.

## 2026-12-02 - 404: wejście dużych napisów słowo po słowie
- Decyzja: wszystkie 8 nagłówków 404 mają natywny Text Effect Framera: trigger „On Mount” (odpala się przy każdej zmianie pracy), podział na słowa, start 0,15 s, każde słowo z przezroczystości, 14 px niżej i rozmycia 6 px, tween 0,7 s, kolejne słowa co 0,1 s. Ustawione na warstwach głównych, Tablet i Phone dziedziczą.
- Powód: prośba użytkownika o bardziej atrakcyjne wejście napisów.

## 2026-12-02 - 404: tytuł i linia we wspólnym stacku
- Decyzja: Title (EN) i line są w nowym stacku `title-line` (`UmRjS2eQ8`, gap 18 px) wewnątrz `title-meta`. Gap `title-line` = odstęp tytuł–linia, gap `title-meta` = odstęp linia–meta; można je ustawiać niezależnie. Wygląd bez zmian.
- Powód: prośba użytkownika.

## 2026-12-02 - 404: tytuł pracy zawsze na tej samej wysokości
- Decyzja: meta (`vY9f7hX52`) ma min. wysokość 46 px (dwie linie) i wyrównanie do góry, więc zawijanie meta do drugiej linii nie podnosi już tytułu i kreski. Na Desktop meta mieści się w jednej linii, więc dolny padding 404-info zmniejszony z 48 do 19 px (Tablet 48 bez zmian) - tytuły na Desktop zostały tam, gdzie były. Na Tablet tytuły stoją teraz tam, gdzie wcześniej stały prace z dwulinijkową meta.
- Powód: prośba użytkownika (tytuły prac mają być zawsze w jednej linii poziomej).

## 2026-12-02 - 404 To Myself: podniesiona ręka według wzoru
- Decyzja: zamiast obrotu ręki z wagami kontur ma zdefiniowany kształt docelowy (`ARM_RK` / `armUp()` w `ArtworkMorph404.tsx`): prosta ręka w górę-w lewo, zaokrąglona dłoń, wcięcie przy szyi, łuk pod pachą przechodzący w bok tułowia - wg rysunku od Piotra. Ruch: każdy punkt konturu idzie po łuku wokół barku (15, 30), interpolując kąt i odległość. Odcinki konturu w spoczynku przypisane do odcinków kształtu docelowego (`ARM_AK` ↔ `ARM_RK`), żeby ręka przy unoszeniu nie zmieniała kształtu. Kreska na ręce dalej obraca się i znika.
- Powód: prośba użytkownika (podniesiona ręka ma wyglądać jak na rysunku).

## 2026-12-02 - 404 To Myself: linia naprowadzająca na „Go Home” i naprawa podkreślenia
- Naprawa: od zmiany przycisków ostatniego kroku (lewy przycisk paska też mówi „Go Home”) kod podkreślał napis w pasku zamiast w nagłówku. `goHomeText()` pomija teraz warstwę `prev`.
- Decyzja: po podniesieniu ręki od okolic dłoni do przycisku „Go Home” biegnie delikatna (1 px, maks. 65% krycia), lekko wygięta w łuk i falująca linia (`makeGuide()`, warstwa fixed nad stroną, bez klikania). Głowa linii 1,0–1,7 s cyklu, ogon zanika od strony dłoni 1,25–1,95 s (jasność rośnie ku głowie). Podkreślenie „Go Home” rysuje się, gdy linia dochodzi do przycisku (1,55–2,05 s), znika jak dotąd przy opuszczaniu ręki.
- Powód: prośba użytkownika.

## 2026-12-02 - 404 The All-Nourisher: prosięta podchodzą bliżej i wcześniej
- Decyzja: przesunięcia prosiąt (`PIGLETS` [dx, dy]) zwiększone z ok. 4 do 8,5–11 j. w górę (uszy kończą ok. 3 j. pod brzuchem matki), w poziomie bez zmian: 4, 2, 0, -2, -4 (skrajne ku środkowi, środkowe prosto). Trzy kroki startują po 0,5 s zamiast 1,6 s; dalej bez powtarzania.
- Powód: prośba użytkownika (większe przesunięcia w stronę matki, wcześniejszy start).

## 2026-12-02 - 404 Herd: unoszenie z wydłużeniem samych nóg
- Decyzja: przy unoszeniu (`frame.hr`) wszystko nad górną krawędzią nóg (y ≤ 60,3 w rysunku źródłowym: tułów, brzuch, łuki między nogami) idzie w górę w całości, a przesunięcie maleje liniowo do zera przy stopach (y 67,4). Rozciągają się więc tylko pionowe odcinki nóg, stopy zostają. Wcześniej waga malała już od y 56, przez co dół tułowia i łuki między nogami się wyginały.
- Powód: prośba użytkownika.

## 2026-12-02 - 404: kreska pod tytułem na Tablet równo z pozostałymi
- Decyzja: na Tablet kreska `BgHbKluTq` bez przesunięcia (translateX 0 zamiast −24 px), więc zaczyna się na 24 px, równo z kreskami nawigacji i paska 404. Desktop bez zmian (−32 px).
- Powód: prośba użytkownika.

## 2026-12-03 - 404 Herd: wyraźniejsze unoszenie
- Decyzja: świnki unoszą się o 5 j. rysunku źródłowego zamiast 3 (wg rysunku od Piotra: tułów, brzuch i łuki między nogami idą w górę, piony nóg się wydłużają, stopy na ziemi).
- Powód: prośba użytkownika.

## 2026-12-03 - 404 Herd: prawa mała świnka bez ruchu głowy
- Decyzja: usunięty obrót głowy prawej małej świnki (unoszenie głowy o 10° ku dużej przy `hb`) - zniekształcał jej pysk. Duża świnka nadal kieruje głowę ku obu małym, lewa mała dalej unosi głowę; unoszenie całego stada i ogonki bez zmian.
- Powód: prośba użytkownika.

## 2026-12-03 - navi-top: na Phone pasek 68 px
- Decyzja: wysokość górnego paska `navi-top` liczona z paddingu zamiast stałych 80 px: `navi` (`kNqO7Bcte`) i `navi-row` (`SEi4l600t`) mają wysokość auto, a pionowy padding pochodzi ze zmiennej Navi-main-padding (domyślnie „18px 0 18px 0”). Wszystkie instancje dostały pionowe 18 px (Desktop/Tablet, pasek 80 px), instancje na Phone 12 px (pasek 68 px); poziome wartości bez zmian. Framer nie pozwala podpiąć wysokości pod zmienną liczbową, dlatego padding. Po drodze na chwilę (jedna próba) paski miały 44 px - naprawione w tej samej sesji.
- Powód: prośba użytkownika (Navi na mobile 68 px).

## 2026-12-03 - navi-top: kreska na Phone 16 px od krawędzi
- Decyzja: Navi-line przeniesiona do wrappera `navi-line-wrap` (poziomy stack ze spacerami); odstęp od krawędzi = gap podpięty pod nową zmienną komponentu Line inset (domyślnie 24 px, na Phone 16 px - równo z marginesem strony). Piny i padding nie dają się podpiąć pod zmienną, gap tak.
- Powód: prośba użytkownika (kreska na mobile ma dochodzić do marginesu 16 px).

## 2026-12-03 - 404: kreska dolnego paska równo z kreską nawigacji (Desktop)
- Decyzja: na Desktopie kreska nad 404-bar to osobna warstwa `404-bar line (Desktop)` w breakpoincie (left/right 24 px, bottom 69 px), a border paska jest przezroczysty. Na Tablet/Phone bez zmian (border paska). Powód techniczny: 404-bar siedzi w Main (maxWidth 1600) i w liście CMS (potrzebuje referencji prev/next), a Framer nie pozwala na position fixed poza bezpośrednim dzieckiem breakpointu.
- Powód: prośba użytkownika - na szerokich ekranach dolna kreska była węższa niż górna.

## 2026-12-03 - Herd: prawa mała świnka bez ruchu głowy (poprawka)
- Decyzja: w `ArtworkMorph404.tsx` obszar obrotu głowy lewej małej świnki dostał prawą granicę (x ≤ 62). Wcześniej sięgał w prawo bez ograniczenia i łapał górę prawej małej świnki (szczecina i grzbiet obracały się, a punkty tuż nad linią 72 nie) - stąd ukośne kreski i zniekształcenie, mimo usunięcia jej własnego ruchu głowy.
- Powód: zgłoszenie użytkownika („prawa mała świnka ciągle ma ten ruch”).

## 2026-12-03 - 404: dolny „Go Home” (ostatni krok) naprawiony
- Decyzja: w `ArtworkMorph404.tsx` obsługa kliknięcia lewego przycisku paska na kroku To Myself nasłuchuje teraz na całym oknie (faza capture) i sprawdza, czy klik był w `prev` - zamiast przypinać się do konkretnego elementu. Lista CMS po zmianie Current work podmieniała element `prev` na nowy, więc wcześniejsze nasłuchy zostawały na starym elemencie i klik nie przenosił na stronę główną. Dodana też obsługa Enter/spacji. Cel: adres linku „Go Home” z górnej nawigacji (`/`).
- Powód: zgłoszenie użytkownika (dolny „Go Home” nie działał).

## 2026-12-03 - 404: totem (Ear of Grain / klos) w lesie
- Decyzja: rysunek `klos` w `ArtworkMorph404.tsx` poszerzony z 40 do 110 j. (totem przesunięty o +35, bez zmiany skali). Dookoła 4 jodły z pni i daszków gałęzi (dwie bliższe: grubość 1,35 / krycie 0,4; dwie dalsze, niższe: 1,15 / 0,3), linia gruntu po bokach i kępki trawy u stóp totemu i drzew (1,15 / 0,5). Kontur totemu ma 1,89 / 1, więc las jest cieńszy i bardziej przezroczysty - tło, nie konkurencja.
- Powód: prośba użytkownika (kreski sugerujące las i trawę u stóp totemu).

## 2026-12-03 - 404: lewy przycisk paska na kroku To Myself znów = poprzednia praca
- Decyzja: wycofana zmiana etykiety lewego przycisku na „Go Home” (i jego przekierowanie na stronę główną) na ostatnim kroku. Lewy przycisk zawsze prowadzi do poprzedniej pracy (Ear of Grain); prawy na tym kroku nadal „Start Again”. Linia naprowadzająca i podkreślenie przy podniesionej ręce wskazują górny „Go Home” w nawigacji.
- Powód: prośba użytkownika.

## 2026-12-03 - 404: bez hamburgera
- Decyzja: nowa zmienna komponentu navi-top „Hamburger visible” (domyślnie tak) steruje widocznością hamburgera; na `/404` ustawiona na nie (wszystkie breakpointy). `navi-row` dostał minHeight 44 px (dotąd wysokość rzędu wyznaczał hamburger), żeby pasek nie zmalał.
- Powód: prośba użytkownika.

## 2026-12-03 - 404: dolny pasek jako osobna lista CMS (kreska znów częścią paska)
- Decyzja: zamiast osobnej warstwy kreski (`404-bar line (Desktop)`, usunięta) cały dolny pasek przeniesiony z listy `404-work-list` (która siedzi w Main, max. 1600 px) do nowej listy CMS `404-bar-list` bezpośrednio w breakpoincie (ten sam filtr Key = Current work, limit 1). Kreska to znów border-top paska, zawsze 24 px (P 16 px) od krawędzi ekranu - jak w navi-top; przyciski w wewnętrznym rzędzie max. 1552 px, więc na szerokich ekranach trzymają się treści. Na Phone pasek przestał być w przepływie - 404-work dostał padding dolny 109 px, układ bez zmian. Szerokość w `vw` (kreska w pasku, ale szersza od niego) Framer odrzuca.
- Powód: prośba użytkownika - kreska ma być w tym samym stacku co pasek.

## 2026-12-03 - Numer pracy przed tytułem na 404

- Decyzja: przed Title (EN) na 404 stoi numer „1.”–„8.” z pola CMS 404 no. (`QxpxN6Wd9`, liczba + sufiks „.”), w nowym wierszu `title-row` `mtrvDkwKW` (gap 10). Na Phone wiersz wyśrodkowany, tytuł szerokość auto.
- Powód: prośba użytkownika; numer zgodny z licznikiem w dolnym pasku (01 / 08) i nie trzeba go wpisywać ręcznie.

## 2026-12-03 - Krótszy ogonek strzałki „Go Home”

- Decyzja: strzałka w navi-top (`BwLaXhweS`) ma ogonek ok. 30% krótszy i łagodniej wznoszący się (nowe SVG 20 × 13 px zamiast 27 × 13). Grot bez zmian; tekst przesunął się o 7 px w lewo.
- Powód: prośba użytkownika.

## 2026-12-03 - Mniejsza strzałka „Go Home” na Phone

- Decyzja: na Phone strzałka w navi-top jest o 30% mniejsza (zmienna Arrow scale = 0,7, Back gap = 2). Szerokości nie da się podpiąć pod zmienną, więc użyta skala + kompensacja gapu.
- Powód: prośba użytkownika.

## 2026-12-03 - Licznik 404 na Phone bez zer wiodących

- Decyzja: na Phone licznik w dolnym pasku 404 pokazuje „1 / 8” (min. cyfr 1, sufiks „ / 8”); Desktop/Tablet bez zmian „01 / 08”.
- Powód: prośba użytkownika.

## 2026-12-03 - Płaski ogonek strzałki „Go Home”

- Decyzja: ogonek strzałki w navi-top przerysowany wg szkicu użytkownika - prawie poziomy, lekki łuk opadający na końcu (`arrow-left-flat.svg`, 20 × 13). Grot i rozmiar bez zmian.
- Powód: prośba użytkownika.

## 2026-12-03 - To Myself (404): dłuższe nogi

- Decyzja: w `ArtworkMorph404.tsx` rysunek `do-siebie` ma nogi wydłużone o 5% poniżej krocza (y > 64): stopy z 94 na 95,5 j., bliżej linii ziemi (97). Kreski na udach przesunięte proporcjonalnie.
- Powód: prośba użytkownika - stopy były za wysoko nad ziemią.

## 2026-12-03 - All-Nourisher (404): czwarty krok prosiąt

- Decyzja: w `ArtworkMorph404.tsx` (`pgStep`) prosięta robią 4 kroki zamiast 3 (start 0,5 s, krok 0,45 s, co 0,6 s - czwarty kończy się ok. 2,75 s). Każdy krok to nadal 1/3 linii z `PIGLETS`, więc czwarty dodatkowo przybliża je do matki (łącznie 4/3 dawnej drogi, uszy tuż pod brzuchem).
- Powód: prośba użytkownika.

## 2026-12-03 - Stopka przeniesiona do Figmy (Desktop 1200)

- Decyzja: stopka z Framera (Home `NMyUr1YCD`, stan jak w szablonie „Strona ze stopką”) odtworzona jako edytowalne warstwy w Figmie „E.D. Web”, strona `stopka`, ramka **Footer - Desktop 1200** `605:6` (1200 × 1000, auto layout: footer-top 816 + footer-bottom 184).
- Wartości z presetów Framera dla 1200 px (zakres „medium”): Get in touch 16 px, e-mail Instrument Serif 36 / 115%, linki 14 px Light, „footer small” 13 px Light 80%, nagłówki kolumn 14 / 19 px. Tło = token Line `#C4C4C4`.
- ABC Diatype nie jest dostępny w Figmie - zastąpiony **Inter** (Regular / Light), tak jak na makiecie 404. Odręczne linie i strzałka to oryginalne SVG z Framera (odwrócone na czarno). Ikona kopiowania odtworzona jako zwykły wektor.
- W miejscu wideo „Wszechkarmicielka” jest kadr z tego pliku (0,5 s), bo Figma nie odtwarza wideo.
- Powód: prośba Piotra (praca nad stopką w Figmie).

## 2026-12-03 - Stopka, wariant B dolnej części (Figma) - 🟡 propozycja

- Kopia stopki w Figmie „E.D. Web”, strona `stopka`: **Footer - Desktop 1200 - wariant B (dół)** `608:2` (obok oryginału `605:6`). Wzór: stopka studia wnętrz ze screena Piotra (pasy między liniami, linki w wersalikach).
- Dół: odręczna linia → pas z linkami (lewo: INSTAGRAM, FACEBOOK - Instrument Serif 20 px, wersaliki; środek: strzałka + BACK TO TOP - Inter 14 px, wersaliki, rozstrzelenie 8%; prawo: PRIVACY POLICY) → druga linia → Site credits (lewo) i © 2026 (prawo), 13 px Light. Kolumny Menu / Contact / Legal z dawnego dołu usunięte.
- Lewy dolny róg `top 1` (`footer-columns`, ok. 48 px wysokości): dwie grupy obok siebie (odstęp 72 px), w każdej nagłówek nad rzędem linków. **SITE** - Works · Info · Awards · Contact (14 px Light, 85%, odstęp 24 px); **LANGUAGE** - PL / EN (PL 55%, ukośnik 35%, EN aktywny: Regular, podkreślenie 1 px z odstępem 4 px). Nagłówki 12 px, wersaliki, rozstrzelenie 10%. Wcześniejsze wersje (pionowe kolumny 128 px, potem wiersze „etykieta + linki”) odrzucone przez Piotra. Blok „Get in touch” wyśrodkowany w pozostałej wysokości (`info-center`), więc podniósł się o ok. 50 px.
- Status: propozycja do oceny, we Framerze nic nie zmienione.

## 2026-12-03 - Stopka we Framerze zmieniona na wariant B (z Figmy `608:2`) - ✅

- Decyzja: stopka na Home i w szablonie „Strona ze stopką” wygląda jak wariant B z Figmy: blok LANGUAGE (PL / EN, EN aktywny)
  w lewym dolnym rogu `top 1`, nowy dół: odręczna linia, pas INSTAGRAM · ↑ BACK TO TOP · FACEBOOK, linia, Site credits i ©.
- Łatwy powrót: zamiast komponentu z wariantami (stopka ma osobne ustawienia na Tablet/Phone, które komponent by zgubił)
  oba wygląda siedzą w tej samej ramce - klasyczny dół jest ukryty („footer-bottom [A klasyczna]”), nowe warstwy mają
  w nazwie „[B]”. Instrukcja przełączenia w `framer-map.md`, sekcja „Stopka: wariant B”.
- Nowe presety: Footer Serif Link, Footer Label, Footer CTA, Footer Lang, Footer Lang Active (`design-system.md`).
- Footer Bar i znaczniki scrolla bez zmian - wysuwany pasek działa jak wcześniej.
- TODO: Instagram / Facebook w dolnym pasie i PL / EN nie mają jeszcze linków (brak adresów profili, brak wersji PL).
- Powód: prośba Piotra.

## 2026-12-05 - Locations v2: pasek postępu zgrany z panelami (wariant A) - ✅

- Decyzja: każdy z 4 odcinków paska pod mapą zapełnia się dokładnie wtedy, gdy jego panel jest na wierzchu, i kończy w chwili,
  gdy przykrywa go następny. Pierwszy odcinek rusza od razu, gdy sekcja staje na ekranie. Mapa przełącza wariant w tych samych momentach.
- Jak: nowe topy i wysokości kroków scrolla (liczone z momentów dokowania paneli), pasek wyrównany do góry ekranu (Align 0 zamiast 50),
  próg przełączania mapy 0 zamiast 0,5. Liczby w `framer-map.md` („PASEK POSTĘPU = PANELE”).
- Wcześniej: pierwsze ok. 260 px pasek był pusty, każdy odcinek spóźniał się o 60-110 px, a odcinek Pełzaczy zapełniał się dopiero po zniknięciu sekcji.
- Odrzucone: wariant B (dłuższy postój Pełzaczy o 188 px, żeby ostatni odcinek był dłuższy).
- Sprawdzone przez Piotra w Preview (2026-12-06): działa, mapa zmienia się razem z paskiem.
- Powód: prośba Piotra („pierwszy pasek powinien się zapełniać od samego początku, muszą korespondować z sekcjami”).

## 2026-12-06 - Locations v2: zatrzymania paneli dopasowane do wyższych nagłówków (DL) - ✅

- Piotr zwiększył padding nagłówków paneli na Desktop Large (12 → 14 px, nagłówek 57 px). Kolejne panele zatrzymują się teraz
  co 56 px (kreska na kresce), komórki skrócone do 2060 px, tory i kroki paska postępu przeliczone, żeby pasek i mapa nadal
  przełączały się w chwili dokowania. Liczby w `framer-map.md`. Desktop (< 1440) bez zmian.
- Do sprawdzenia w Preview.

## 2026-12-06 - Locations v2: opis prac groteskiem zamiast szeryfu - ✅

- Decyzja: preset **Location Description** `wBoR1y4qZ` zmieniony z Instrument Serif 22/28 na **ABC Diatype 400, 16/24**
  (odstęp liter 0). Szeryf zostaje tylko w tytułach paneli, więc opis nie konkuruje z tytułem.
- Na Desktop Large opisy miały preset „Body 2 Instrument” `pHLTmOCkW` (ustawiony ręcznie przez Piotra) - przełączone na
  Location Description; skrócone teksty Piotra na DL bez zmian. Sam preset Body 2 Instrument nie ruszany.
- Powód: uwaga Piotra („opis prac chyba nie powinien być szeryfowy”).

## 2026-12-06 - Locations v2: miejsce pracy wyraźniejsze (wariant B) - ✅

- Decyzja: miejsce pod tytułem panelu (np. „Zawoja, Poland”) presetem **Footer Label** `kR_5Nins1` (12 px, wersaliki,
  rozstrzelenie 0,1em) w kolorze **Night 75%** `rgba(27,27,27,0.75)`; pinezka wypełniona tym samym kolorem (z białym środkiem).
  Oba breakpointy. Wcześniej: Caption 14 px w kolorze Muted - za słabo widoczne.
- Odrzucone: A (tylko ciemniejszy kolor), C (plakietka z ramką).
- Powód: uwaga Piotra („ten element jest za słabo widoczny”); Piotr wybrał B, ale w kolorze Night 75% zamiast pełnej czerni.

## 2026-12-06 - Locations v2: zdjęcia w lewej kolumnie przenikają się tylko na opacity - ✅

- Decyzja: w komponencie locations-map `zr0N96A40` wszystkie warstwy rycin mają stałe scale 1,35 (kadr jak dotąd), zmienia się
  tylko opacity. Przejście między wariantami: tween 0,6 s ease-in-out [0.45, 0, 0.55, 1] (było 0,7 s z mocnym wyhamowaniem
  i zoomem 1,5 → 1,35).
- Powód: Piotrowi nie podobało się dotychczasowe przenikanie („standardowe przenikanie na opacity”).

## 2026-12-06 - Locations v2: mapa przełącza się wcześniej niż pasek - ✅

- Problem (nagranie Piotra): ryciny zmieniały się dopiero po pełnym zadokowaniu panelu, a w połowie przenikania prześwitywała
  mapa Europy (fill komponentu), więc czysta nowa rycina była widoczna jeszcze później.
- Decyzja: mapa dostała własne kroki scrolla (`map-step-*`) - przełącza się w połowie drogi nadjeżdżającego panelu (ok. 175 px
  wcześniej). Pasek postępu bez zmian (zostaje zgrany z dokowaniem, jak zatwierdził Piotr). W komponencie locations-map pod
  rycinami biała warstwa underlay, żeby przy przenikaniu nie było widać mapy Europy.
- Powód: Piotr („zdjęcia zmieniają się za późno”).

## 2026-12-06 - `/prace`: Footer Bar przeniesiony z szablonu na stronę - ✅ (Piotr sprawdził w Preview: pasek się wysuwa)

- Problem: wysuwany pasek (footer-bar-fixed) nie pokazywał się na `/prace` przy stopce, choć jego ustawienia w szablonie
  „Strona ze stopką” były takie jak na Home.
- Decyzja: pasek w szablonie ukryty, nowa instancja na stronie `/prace` (jak na Home: obok treści, z-index 9), z własnymi
  znacznikami na górze i dole works-main. Szczegóły i ID w `framer-map.md`.
- Powód: prośba Piotra („brakuje footer-bar-fixed w stopce, z zachowaniem jak na stronie głównej”).

## 2026-12-06 - Locations v2: sekcja zatrzymuje się 80 px niżej - ✅

- Decyzja: nagłówek „Discover the art on site” z mapą staje 215 px od góry ekranu (było 135); panele, pasek view-switch-bar,
  kroki paska postępu i mapy przesunięte zgodnie (liczby w `framer-map.md`).
- Uwaga: dół mapy z paskiem postępu jest teraz 833 px od góry ekranu - na ekranach niższych niż ok. 840 px pasek jest niewidoczny.
- Powód: prośba Piotra.

## 2026-12-06 - Locations v2: zawartość sekcji wyśrodkowana w pionie na ekranie - 🟡 do sprawdzenia w Preview

- Decyzja: nagłówek z mapą i panele po przyklejeniu są wyśrodkowane względem wysokości ekranu (zastępuje „80 px niżej”).
  Framer nie przyjmuje sticky top w vh, więc każdy przyklejany element jest w przezroczystej ramce 100vh przyklejonej do góry,
  z treścią na środku; panele przesunięte w ramce paddingiem, żeby dokowały kreska na kresce. Liczby i wzory w `framer-map.md`.
- Momenty przełączania paska postępu i mapy zostały takie same względem przewijania i nie zależą od wysokości ekranu.
- Koszt: przed przyklejeniem i po odklejeniu jest więcej pustego miejsca (pół ekranu minus ok. 309 px).
- Powód: prośba Piotra („cała zawartość sekcji wyśrodkowana względem wysokości ekranu”).

## 2026-12-06 - Locations v2: wyśrodkowanie według szkicu (kreska Herda ↔ przyciski Pełzaczy) - 🟡 do sprawdzenia w Preview

- Doprecyzowanie Piotra (szkic z czerwonymi kreskami): po zadokowaniu wszystkich paneli odstęp od linii pod „IN SITU” do kreski
  Herda ma być równy odstępowi od dołu przycisków Pełzaczy do dołu ekranu. Całość (z nagłówkiem i mapą) przesunięta w dół
  o 82 px (Desktop) / 68 px (DL) względem poprzedniego wyśrodkowania; działa na każdej wysokości ekranu. Liczby w `framer-map.md`.

## 2026-12-06 - Górny pasek navi-top w szablonie „Strona ze stopką”
- Decyzja: do Layout Template **Strona ze stopką** `S7IqzysRp` dodana instancja komponentu navi-top `ivAe2vpXt` (pierwsza warstwa breakpointu Desktop `s0jbmt45R`, absolute top/left/right 0, z-index 10). Ustawienia skopiowane 1:1 z paska, który leżał na `/prace` (`Cxpmcf8o_`: ciemne kolory Night / Night / Paper, padding 18 56, Line opacity 0,1, appear In View jak na Home). Pasek na stronie `/prace` usunięty, żeby nie było dwóch.
- Powód: wymaganie KLIKA nr 11 (top-bar i footer w Layout Template) i jeden pasek dla kolejnych podstron.
- Uwaga: szablon ma tylko breakpoint Desktop i ustawienia dla jasnych stron. Strona z ciemnym tłem albo Tablet / Phone będzie wymagać zmiennych szablonu lub breakpointów.

## 2026-12-06 - Kopia strony Home w nowym projekcie Framer „Heavy Professionals”
- Decyzja: strona Home (Desktop / Tablet / Phone) odbudowana 1:1 w osobnym projekcie Framer
  https://framer.com/projects/Heavy-Professionals--1pgu05VffCG4txkvvbcD-HjCEN (strona Home `augiA20Il`;
  breakpointy Desktop `WQLkyLRf1`, Tablet `pQ60RKsXo`, Phone `lMfzssFrB`). Projekt źródłowy bez zmian.
- Przeniesione: 11 tokenów kolorów i 18 presetów tekstu (z progami breakpointów), wszystkie węzły z efektami
  (appear, scroll transform, scroll variant), kotwice, alt-teksty, zdjęcia, custom code (overscroll), tytuł i opis SEO.
  Komponenty navi-top, Footer Bar, Intro Subtext i Read More Underline są **lokalnymi kopiami** (nie linkami do projektu
  źródłowego), Lenis i Video jako moduły zewnętrzne.
- Framer nie ma kopiowania stron między projektami - kopia zrobiona skryptem (serializacja źródła + odbudowa węzeł po węźle),
  więc ID węzłów w nowym projekcie są inne niż w `framer-map.md`.
- Znane różnice do sprawdzenia w Preview: pasek „Explore projects” na canvasie nowego projektu jest czarny (w źródle biały,
  choć żaden atrybut nie ma białego tła); na Phone cytat i „A multidisciplinary art…” mają 24 px z presetu zamiast 28 px
  (Framer nie pozwala nadpisać rozmiaru przy presecie).

## 2026-12-06 - Heavy Professionals: porządek w panelu Assets
- Foldery: **Components** (Navigation: navi-top, hamburger, nav-primary-button, work · Home: Intro Subtext, Read More Underline ·
  Footer: Footer Bar · Smooth scroll & Video: Lenis, Video), **Text Styles** (Headings · Body · About · Footer), **Link Styles**,
  **Colors** (Ink, Paper, Night, Line, Muted), **Icons**.
- Usunięte jako nieużywane: kolory Black, Card Straw / Lichen / Clay / Stone, 404 black; style tekstu „Heading 1” i „Heading 1b”
  (przyszły razem z komponentami); linki do 4 komponentów ze starego projektu, które zastąpiły lokalne kopie; puste foldery
  Framer, darkroom.engineering i Workspace.
- hamburger, nav-primary-button i work (wewnątrz navi-top) zostają linkami do projektu źródłowego - Framer nie pozwala
  odłączyć instancji zagnieżdżonych w komponencie. Odłączyć można ręcznie w edytorze (Unlink), jeśli projekt ma być w pełni niezależny.

## 2026-12-06 - Heavy Professionals: top-bar bez rozwijanego menu

- **Decyzja:** w projekcie „Heavy Professionals” komponent navi-top (`kXt1_NbzS`) ma jeden wariant „default” (`UM2pca82o`): tylko logo Ewa Dąbrowska i ikona hamburgera (zamknięta, bez akcji po kliknięciu).
- **Usunięte:** wariant menu-closed, panel menu (work, nav-primary-button), przełącznik EN/PL, przycisk Go Back, warstwa 100vh, cienka linia pod paskiem, luźne szkice w komponencie, nieużywane zmienne (zostały: Navi-main-padding, Bar color, Menu color) oraz moduły work i nav-primary-button z Assets.
- **Powód:** prośba użytkownika - na razie bez rozwijanego menu.

## 2026-12-06 - Heavy Professionals: poprawki dołu hero i paska „Explore projects”

- **Decyzja:** pasek „Explore projects” (`ZdUJ_Njfj`) dostał jawne tło `Paper` (w źródle nie ma tła, a mimo to na canvasie jest biały). Ikony w dole hero (strzałka w kółku, Facebook, Instagram) mają z powrotem kolor biały i grubość linii 1.5, a ikona Copy grubość 1.5, jak w źródle.
- **Powód:** przy kopiowaniu ikony straciły ustawienia (były czarne, grubość 2), a pasek był czarny. Wcześniej opisana różnica „czarny pasek” jest tym samym zamknięta.

## 2026-12-06 - Heavy Professionals: usunięte pozostałości menu z Assets

- **Decyzja:** usunięte nieużywane lokalne komponenty `work` i `nav-primary-button` oraz podlinkowany ze starego projektu `hamburger` (`bzEcPehYt9tzTo2NMJwx`). navi-top używa teraz lokalnego komponentu `hamburger` (`nK1yvWkfg`, folder Components/Navigation).
- Lokalny hamburger uproszczony: jeden wariant „default” (`fEJ8oBQyR`, dwie kreski), bez akcji kliknięcia, jedna zmienna „Lines color” (domyślnie Paper, w navi-top podpięta pod „Bar color”). Wariant „closed” (kreski zlane w jedną) usunięty. Ze zmiennych navi-top usunięty „Menu color”; zostały Navi-main-padding i Bar color.
- Nieużywane moduły zewnętrzne „Video” (`yqETfAXHEk5IGikEXGg0`, duplikat) i „Vector” (`wAW1a7NrlsyV2uBl0hxu`) usunięte na prośbę użytkownika. Wideo w stopce używa drugiego modułu Video (`lRDHiNWNVWmE0lqtoVHP`, folder „Smooth scroll & Video”) i działa dalej.
- **Powód:** prośba użytkownika - bez pozostałości rozwijanego menu i z uporządkowanym panelem Assets.

## 2026-12-06 - Heavy Professionals: jeden styl H1 w hero

- **Decyzja:** oba wiersze hasła hero („Land-Art” i „& Sculpture”) używają jednego stylu **Heading 1** (`M58DMX1xc`, dawniej „Heading 1 Narrow”: Instrument Serif 132 / 100 / 56, interlinia 80%). Styl „Heading 1 Wide” (`IEICTtYkw`, interlinia 110%, tablet 92 px) usunięty - nic go już nie używało.
- **Jak zachowany wygląd:** różnicę interlinii wyrównuje padding ramki heading-02 (`iRHoJAOY3`): Desktop 27,8 / dół 19,8 px, Phone 16,4 / 8,4 px. Na Tablecie (styl daje 100 px zamiast 92) ramka heading-02 ma skalę 0,92 (origin 50% / 100%), padding 14,2 / 15 / lewy 239,04 px, a animacja wejścia „& Sculpture” na Tablecie ma y 217,39 zamiast 200 (po skali daje te same 200 px ruchu). Położenie, odstęp między wierszami, opóźnienia (0,4 s / 0,52 s) i maska wysuwu bez zmian - sprawdzone na screenshotach i wymiarach wszystkich breakpointów.
- **Uwaga:** zmieniając rozmiar Heading 1 na Tablecie, popraw też skalę heading-02 (rozmiar docelowy / rozmiar stylu).
- **Powód:** prośba użytkownika - na Home ma być tylko jeden styl H1.

## 2026-12-06 - Heavy Professionals: bez nadpisań rozmiaru tekstu

- **Decyzja:** usunięte ręcznie wpisane rozmiary (28 px) na Phone w cytacie About (`quote-text`) i w tekście intro („A multidisciplinary art…”, `Main text · difference`). Oba biorą teraz rozmiar z presetu Intro Quote (Phone 24 px). W projekcie nie ma już żadnego nadpisania rozmiaru na tekście z presetem.
- Zostały celowe nadpisania koloru (stopka na jasnym tle, „My Journey”, „Practice”) i 9 warstw bez presetu (01-04, Menu / Contact / Legal, „Form follows words”, „View selected works”) - do decyzji Piotra.
- **Powód:** prośba użytkownika - style mają działać na wszystkich breakpointach.

## 2026-12-06 - Heavy Professionals: Heading 3 → Heading 2, Heading 4 → Heading 3

- **Decyzja:** preset „Heading 3” (`XuT79LtD0`, Diatype 14 wersaliki: „Explore projects”, „My Journey”, „Back to top”) ma teraz tag **h2** i nazwę **Heading 2**. Preset „Heading 4” (`DjDtRUwix`, Diatype 12 wersaliki: „Practice”, „get in touch”, „Language”) ma tag **h3** i nazwę **Heading 3**. Warstwy tekstu dostały te same tagi na wszystkich breakpointach (18 warstw). Wygląd bez zmian.
- Hierarchia nagłówków na Home: h1 → h2 → h3, bez przeskoku poziomu.
- **Powód:** prośba użytkownika.

## 2026-12-06 - Heavy Professionals: Back 6 „zjeżdżał w dół” przy scrollu - trigger „photos exit” na pinie procentowym

- **Problem:** w kopii mały obrazek Back 6 (Duch sowy) w Pinned stage przy scrollu zostawał w tyle i zjeżdżał w dół względem tekstu; w oryginale nie.
- **Przyczyna:** Back 6 i jego efekt Scroll Transform są w obu projektach identyczne. Różnił się trigger **„Trigger · photos exit”** (`v2ApLIm7d`, `depth-exit-range`): w oryginale (`hQgWpsbXb`) ma pin środkowy w procentach (API go nie pokazuje), więc zawsze leży tuż za końcem runwaya (330vh). Skrypt kopiujący wpisał `top: 2640px` (pomiar przy oknie 800 px). Przy wyższym oknie faza „exit” zaczynała się za wcześnie i nachodziła na fazę „pinned”, a w niej tylne zdjęcia jadą w dół (y z -1791 do -1296 px) - widać to na Back 6, bo jest wtedy jedynym widocznym.
- **Decyzja:** w kopii trigger dostał `centerAnchorY: 115.15%` (bez top/bottom) - przy 800 px wygląda tak samo, a przy innej wysokości okna skaluje się jak w oryginale. Back 6 bez zmian. Projekt źródłowy nietknięty.
- **Do sprawdzenia:** inne warstwy, które w oryginale nie mają pinu góra/dół (np. Back 5, Front 1, trigger „photos entry”), w kopii mają stałe px - przy oknie innym niż 800 px mogą lekko odbiegać od oryginału.

## 2026-12-06 - `/prace`: działający przełącznik Gallery / List (wzór: Jacky Winter Gallery, widok listy) - 🟡 do sprawdzenia w Preview

- **Decyzja:** przełączanie natywnie, bez kodu: zmienna strony **View** (parametr adresu `view`) + akcja Set Variable na zakładkach
  + widoczność warstw z warunku. Jedna strona, więc intro, pasek i mapa zostają wspólne; lista ma własny adres `/prace?view=list`.
- **Wiersz (wybór Piotra: „bogaty wiersz”):** miniatura 3:2 z lewej, tytuł Instrument Serif 28, pod nim miejsce · rok, z prawej kategoria
  praktyki, status „Can visit” i kwadrat ze strzałką ↗ (jak u Jacky Winter). Kolejność jak w galerii (ręczna z CMS).
- Odstępstwa od wzoru zgodne z marką: kreski w kolorze Line zamiast czarnych, status w prostokątnej ramce zamiast zaokrąglonej
  szarej pigułki (bez zaokrągleń), strzałka w ramce 1 px zamiast szarego tła.
- Status ukryty: pole Can visit jest puste we wszystkich pracach, a Framer pokazywał wtedy „On view” - nie pokazujemy niepewnych danych.
- Strzałka na razie bez linku (wybór Piotra) - prace nie mają jeszcze podstron.

## 2026-12-06 - `/prace` widok List: pierwszy wiersz bez górnej kreski - ✅
- **Decyzja:** obramowanie górne wiersza zamienione na osobną warstwę 1 px (`uJiwaRaKP`) z widocznością z warunku Item Index > 1
  (zmienna listy CMS `s3ZAx8Q9h`). Samego obramowania nie da się podpiąć pod warunek, warstwę tak.
- ⚠ Item Index we Framerze liczy od **1** (warunek > 0 nie ukrywał pierwszej kreski - sprawdzone zrzutem).
- **Powód:** prośba Piotra - po usunięciu odstępu pod przełącznikiem pierwsza kreska dublowała się z kreską paska.

## 2026-12-06 - `/prace`: kreska pod przełącznikiem znika w czasie, a nie z postępem scrolla - 🟡 do sprawdzenia w Preview
- **Decyzja:** zamiast Scroll Transform (wartość skali zależna od przewiniętej odległości) kreska jest komponentem z wariantami
  Visible / Hidden, a efekt Scroll Variant przełącza je znacznikami. Moment startu bez zmian (pierwsze px scrolla), wygląd bez zmian
  (zwijanie od prawej do lewej), czas stały **0,6 s** → **0,9 s** (Piotr: „odrobinę wolniej”, ten sam dzień; Piotr potwierdził, że chowanie działa).
- ❌ Pierwsza wersja nie działała (Piotr: „kreska nie zmienia się”): znacznik „hide” miał 1 px i leżał pod pierwszym ekranem.
  **Scroll Variant z progiem 0 traktuje znacznik jak zakres** - wariant jest aktywny, gdy górna krawędź ekranu jest wewnątrz
  znacznika (tak działają kroki mapy IN SITU), a nie gdy znacznik wejdzie w ekran. Poprawka: „show” = zakres 0-4 px,
  „hide” = zakres od 4 px do końca works-main (top 4, bottom 0).
- Skali nie da się ustawić na samym wariancie komponentu - dlatego kreska siedzi w warstwie „stroke”.
- **Powód:** prośba Piotra - efekt ma trwać określony czas, a nie zależeć od scrolla.
- Poprawka (ten sam dzień, Piotr: „kreska pojawia się ponownie z lekkim opóźnieniem”): zakres „show” 4 px → **30 px** (hide od 30 px).
  Przy 4 px wariant Visible włączał się dopiero na samym końcu wyhamowania płynnego scrolla (Lenis), stąd opóźnienie.

## 2026-12-06 - Locations v2: +40 px między panelami w prawej kolumnie
- **Decyzja:** odstęp między panelami Herd · Słoneczny Stwór · Kłos · Pełzacze zwiększony o 40 px (Desktop i DL). Przeliczone
  tory, travel, lewa kolumna, tor paska view-switch-bar oraz kroki paska postępu i mapy, żeby momenty przełączania dalej
  odpowiadały dokowaniu paneli. Pełzacze nadal stoją 160 px, wszystko odkleja się razem. Liczby w `framer-map.md`.
- **Powód:** prośba Piotra - więcej powietrza między sekcjami w prawej kolumnie.

## 2026-12-07 - /prace: wspólny stack main dla works-main i locations v2
- **Decyzja:** locations v2 wyjęte z Content/works-main. Nowa ramka **main** `Oy88vd5im` (`<main>`) przejęła boczny padding 60,
  tło, z-index 5 i overflow clip, a w środku stoją obok siebie works-main i locations v2 (obie `<section>`). Znaczniki stopki i kreski
  view-switch-bar przeniesione do main, żeby dalej obejmowały całość. Wygląd bez zmian (zrzut przed i po).
- **Powód:** prośba Piotra - sekcje mają być osobnymi stackami; przy okazji jeden `<main>` na stronie i sekcje jako `<section>` (KLIKA #19).

## 2026-12-07 - Locations v2: pasek postępu bez własnych odstępów, padding na stacku
- **Decyzja:** instancja ShowcaseProgress siedzi w slocie 3 px (absolute, wyśrodkowana na slocie) wewnątrz stacku z paddingiem 10/11 px.
  Wygląd i wysokość „map + progress” bez zmian (zrzuty przed/po, pasek w tym samym miejscu co do piksela).
- **Powód:** prośba Piotra - odstępy nad i pod paskiem mają należeć do osobnego stacku, nie do komponentu. Komponent jest zewnętrzny
  i ma `minHeight: 24` w kodzie, więc bez edycji kodu (zasada: bez kodu) jedyna droga to slot o wysokości paska.

## 2026-12-07 - Locations v2 (Desktop Large): równe odcinki pasek → lewa kolumna → Herd
- **Decyzja:** Piotr zmniejszył padding górny scope na DL do 100 px (napis z mapą staje 100 px scrolla po pasku view-switch-bar).
  Opóźnienie Herda względem lewej kolumny skrócone z 250 do 100 px, żeby oba odcinki były równe. Pozostałe panele przesunięte razem
  z Herdem, postoje paneli bez zmian, wszystko dalej odkleja się razem (przeliczone travel lewej kolumny, panels cell, tor paska
  i kroki paska postępu i mapy; liczby w `framer-map.md`). Tor paska poprawiony też pod nowy padding (wcześniej liczony dla 219).
  Desktop bez zmian (219 / 250).
- **Powód:** prośba Piotra - ten sam dystans między zatrzymaniem paska i lewej kolumny oraz lewej i prawej kolumny.

## 2026-12-07 - Locations v2 (Desktop Large): efekt schodkowy wjazdu sekcji
- **Decyzja:** padding górny sekcji `locations v2` na DL 0 → 100 px. Tło sekcji dojeżdża do góry ekranu, potem po 100 px pasek
  view-switch-bar (jedzie razem z sekcją) staje, po kolejnych 100 px staje lewa kolumna, po kolejnych 100 px Herd. Bez kodu, tylko padding.
- **Powód:** prośba Piotra - schodkowe dojeżdżanie elementów sekcji z równym odcinkiem X.

## 2026-12-07 - Locations v2: kolejne +40 px między panelami (Desktop i DL)
- **Decyzja:** odstęp (i scroll) między dokowaniem kolejnych paneli w prawej kolumnie +40 px na obu breakpointach. Przeliczone tory,
  travel, lewa kolumna, panels cell, tor paska oraz kroki paska postępu i mapy; Pełzacze dalej stoją 160 px, wszystko odkleja się razem.
- **Powód:** prośba Piotra - większy odstęp/tor między elementami w prawej kolumnie.

## 2026-12-07 - Locations v2: jeszcze +20 px między panelami (Desktop i DL)
- **Decyzja:** odstęp/scroll między dokowaniem paneli kolejne +20 px (razem +60 px tego dnia). Przeliczenie jak wyżej, liczby w `framer-map.md`.
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2: Desktop dostosowany do Desktop Large (schodki)
- **Decyzja:** na Desktop to samo co na DL: tło sekcji (Card Straw 40%) na całą szerokość (boczne 60 px przeniesione z `main` do sekcji),
  padding sekcji 100, padding scope 100, opóźnienie Herda 100 (było 250), przeliczone tory, tor paska, kroki paska postępu i mapy.
  Pasek bez tła, panele w kolorze tła jak na DL (inaczej na nowym tle widać było białe prostokąty). Wygląd paneli (kreski, fakty) bez zmian.
- **Powód:** prośba Piotra - „dostosuj do zmian breakpoint Desktop”.

## 2026-12-07 - Locations v2: porządki w warstwach
- **Decyzja:** usunięte warstwy ukryte na obu breakpointach (Sticky Scroll pod sekcją; w panelach numer, See on Map, fakty, See more)
  i zbędna ramka „index + title”. Wygląd bez zmian (zrzuty przed/po Desktop i DL). Treść faktów zapisana w `framer-map.md`.
- **Powód:** prośba Piotra - usunąć stare i zdublowane warstwy z sekcji Locations.

## 2026-12-07 - Locations v2: jeszcze +40 px między panelami (Desktop i DL)
- **Decyzja:** odstęp/scroll między dokowaniem paneli kolejne +40 px (razem +100 px tego dnia). Liczby w `framer-map.md`.
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2 (DL): title row padding 14 → 16
- **Decyzja:** padding górny i dolny title row w panelach na Desktop Large 16 px. Zakładka 56 → 60 px, przeliczone paddingi boxów
  (lewy 120, panele 50/170/290/410), żeby dokowanie kreska na kresce i wyśrodkowanie według szkicu się utrzymały. Desktop bez zmian (0).
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2 (DL): dokowanie paneli pod nową wysokością nagłówka
- **Decyzja:** kolejne panele stają co 57,4 px (title row 58,4 px = 16 + 26,4 + 16, kreska na kresce), paddingi boxów 50 / 164,8 / 279,6 / 394,4.
  Poprzednie przeliczenie zakładało title row 61 px (nieaktualny rozmiar tytułu w notatkach).
- **Powód:** prośba Piotra - miejsce zatrzymania paneli dopasowane do nowej wysokości nagłówków.

## 2026-12-07 - Panel button: wariant Secondary („Open in Maps”) bez tła
- **Decyzja:** w komponencie Panel button `B9bIeqbcp` wariant Secondary `jSgQVP0Op` ma przezroczyste tło (było Paper); ramka Night 1 px
  i hover (tło Night, napis Paper) bez zmian. Wariant używany tylko przez 4 przyciski „Open in Maps” w sekcji Locations.
- **Powód:** prośba Piotra - na tle sekcji (Card Straw 40%) przyciski miały białe prostokąty.

## 2026-12-07 - Locations v2 (Desktop): title row padding 16
- **Decyzja:** title row na Desktop padding 16 (jak DL). Zakładka 48 → 69,8 px, paddingi boxów przeliczone wzorem wyśrodkowania
  (lewy 66,6; panele Herd z paddingiem dolnym 3,4, dalej 136,2 / 275,8 / 415,4). Liczby w `framer-map.md`.
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2: panele na Desktop jak na DL, bez dolnej kreski
- **Decyzja:** panele na Desktop dostały wygląd z DL (kreska u góry title row zamiast ramki panelu, bez paddingu 6, body 40, gap 16).
  Dolna kreska title row ukryta na obu breakpointach. Desktop: przeliczone paddingi boxów (lewy 77,6; panele 7,6 / 131,2 / 254,8 / 378,4).
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2: jeszcze +20 px między panelami (Desktop i DL)
- **Decyzja:** odstęp/scroll między dokowaniem paneli kolejne +20 px (razem +120 px tego dnia). Liczby w `framer-map.md`.
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2: body panelu 16, place + description gap 24
- **Decyzja:** w każdym panelu (Desktop i DL) body padding górny 16, gap miejsca i opisu 24; paddingi boxów +16, żeby blok został wyśrodkowany.
- **Powód:** prośba Piotra.

## 2026-12-07 - Locations v2: panele dojeżdżają o 50% wolniej (Scroll Transform) - ❌ wycofane
- **Decyzja:** zamiast przebudowy torów kompensujący Scroll Transform na każdym panelu: y −700 → 0 na ostatnich 1400 px scrolla
  przed dokowaniem (znaczniki `slow-start-*` / `slow-end-*`). Dokowanie, mapa i pasek postępu bez zmian; obecny mechanizm sticky zostaje,
  więc wycofanie = usunięcie efektu i znaczników.
- **Powód:** prośba Piotra (wariant 2, „wolniej o 50%”). Scroll Speed odrzucony (działa też po zadokowaniu).
- **Ryzyko:** Scroll Transform na `/prace` bywał wcześniej skokowy; na Home (ten sam typ, znaczniki + interpolacja) działa płynnie.
  Przy bardzo wysokim oknie (> ok. 1100 px) panel może wjechać na dół ekranu jeszcze z pełną prędkością i zwolnić dopiero w kadrze.
- **Wynik (nagranie Piotra, ten sam dzień):** nie działa - kolejność paneli się rozsypała (np. Słoneczny Stwór pojawiał się nad Herdem
  i wjeżdżał od góry). Przyczyna: przesunięcie −700 px jest większe niż odstęp między dokowaniami (512 / 504 px), więc każdy
  kolejny panel, zanim zaczął zwalniać, wisiał **nad** poprzednim. Efekt i znaczniki usunięte, stan sprzed zmiany przywrócony.
- **Wniosek:** spowolnienie bez kodu przy zachowaniu kolejności wymaga, żeby przesunięcie było mniejsze od odstępu między panelami,
  a panel był poza ekranem przed startem zwalniania. Przy 50% i oknie ~900 px to odstęp ok. 1150 px między panelami (zamiast 512),
  czyli sekcja dłuższa o ok. 1900 px scrolla. Przy obecnych odstępach żaden stopień spowolnienia tym sposobem nie zadziała czysto.

## 2026-12-07 - Locations v2: kreski nad tytułami paneli jak kreska paska nawigacji
- **Decyzja:** górne kreski title row w 4 panelach (Desktop i DL): kolor Night, krycie 10% (było Night 35% w kolorze).
- **Powód:** prośba Piotra - ten sam odcień co kreska paska navi-top.

## 2026-12-07 - `/prace`: przełącznik „Grid / List” zamiast „Gallery / List”
- **Decyzja:** etykieta „Gallery” → „Grid” (równa długość nazw, symetryczny przełącznik). Kreska pod aktywną opcją = szerokość napisu
  (na DL usunięta stała szerokość 58,5 px tekstu „List”). Zmienna View dalej przyjmuje „gallery” / „list” (`?view=list` działa).
- **Powód:** prośba Piotra.

## 2026-12-07 - Heavy Professionals: nowa podstrona `/projects` z samym intro

- **Decyzja:** w projekcie „Heavy Professionals” powstała strona **Projects** (`Fpug2BJ7t`, ścieżka `/projects`; breakpointy Desktop `ZjEaaStc1`, Tablet `eVsIWaTfQ`, Phone `oDR5W1m24`). Na razie ma tylko intro przeniesione ze strony Works w Ewa Dąbrowska Official (węzeł `Ygbxur3Y3`): etykieta „Projects” + zdanie „My projects reflect my dedication to timelessness, beauty and the enrichment of everyday life.”. Projekt źródłowy tylko czytany, bez zmian.
- **Budowa:** `main` (`xOk9Itpre`, padding boczny 60 / 24 / 16) → `intro` (`S26bLNKJM`, section, 70vh, na Phone 60vh, padding górny 80, max 1400, kotwica `projects-intro`) → `intro-text` (gap 12) → label (preset **Heading 2** `XuT79LtD0`, kolor Night) i statement (h1, nowy preset **Intro Statement** `aeeNpzBDf`: Instrument Serif 48 / 40 / 32 px, interlinia 120%, max 773 px, wyśrodkowany, kolor Night). Tło strony Paper.
- Nowy preset, bo w tym projekcie nie ma odpowiednika presetu „Body” ze źródła (Instrument Serif 48/40). Na Desktopie (1200) zdanie łamie się na 3 linie, w źródle (40 px przy szerokości < 1473) na 2.
- **Do zrobienia:** strona nie ma jeszcze top-bara ani stopki (prośba: „na razie samo intro”) i nie jest podlinkowana z Home.
- **Powód:** prośba Piotra.

## 2026-12-07 - Heavy Professionals: wariant „Navi black” paska górnego

- **Decyzja:** komponent navi-top (`kXt1_NbzS`) ma drugi wariant **Navi black** (`X9aezXAzQ`, obok wariantu głównego „Navi white” `UM2pca82o`). Różni się tylko kolorem: logo (`X9aezXAzQCyqmIFAYB`) i kreski hamburgera (`X9aezXAzQM6zZu2sto`, zmienna „Lines color”) mają kolor **Night** (#1B1B1B) zamiast zmiennej „Bar color”. Układ, padding i animacja wejścia dziedziczone z „Navi white”.
- Uwaga: w wariancie Navi black właściwość „Bar color” instancji nie zmienia koloru (kolor jest wpisany na stałe w wariancie).
- **Powód:** prośba Piotra - pasek na jasne strony (np. `/projects`). Na razie żadna instancja nie używa tego wariantu.

## 2026-12-07 - Heavy Professionals: kreska pod paskiem navi-top wraca (oba warianty)

- **Decyzja:** w komponencie navi-top (`kXt1_NbzS`) dodana dolna kreska jak w Ewa Dąbrowska Official (wariant menu-closed, `navi-line-wrap`): ramka `navi-line-wrap` (`ErEdWOD9N`, absolute na dole ramki `navi`, padding boczny 24 px) z kreską `Navi-line` (`nfJXqgJk7`, 3 px, maska z odręcznie rysowanej linii SVG skopiowanej ze źródła). Kolor: w „Navi white” zmienna **Bar color**, w „Navi black” stały **Night** (`X9aezXAzQnfJXqgJk7`). Krycie z nowej zmiennej komponentu **Line opacity** (domyślnie 0,1, jak w źródle).
- Różnica wobec źródła: zamiast dwóch pustych ramek o szerokości 0 i zmiennej „Line inset” jest zwykły padding 24 px (Framer zgłaszał ostrzeżenia o zerowej szerokości). Wygląd ten sam.
- Odwraca to częściowo decyzję „top-bar bez rozwijanego menu” (2026-12-06), w której cienką linię pod paskiem usunięto.
- **Powód:** prośba Piotra.

## 2026-12-07 - Heavy Professionals: pasek Navi black na `/projects`

- **Decyzja:** na stronie `/projects` (`Fpug2BJ7t`) dodana instancja navi-top **top-bar** (`wKkClCKKJ`, wariant „Navi black” `X9aezXAzQ`): pierwsza warstwa breakpointu Desktop, absolute top/left/right 0, z-index 10. Padding jak na Home: Desktop 18 / 56, Tablet 18 / 20, Phone 12. Animacja wejścia jak na Home (In View, y −40, 0,4 s, także przy wyjściu).
- Pasek leży bezpośrednio na stronie (jak na Home), nie w Layout Template - w tym projekcie szablonów jeszcze nie ma.
- **Powód:** prośba Piotra.

## 2026-12-07 - Heavy Professionals: wysuwanie paska tylko na Home

- **Decyzja:** animacja wysuwania paska po załadowaniu strony ma działać tylko na Home. Wariant **Navi white** (`UM2pca82o`, używany na Home) zachowuje efekt Appear „On Load” (y −60, 1 s, opóźnienie 1,6 s - zgrane z hasłem hero). Z wariantu **Navi black** (`X9aezXAzQ`) ten efekt usunięty, a pasek na `/projects` (`wKkClCKKJ`) nie ma już własnego efektu „In View”.
- **Zasada:** Home = „Navi white” z animacją; podstrony = „Navi black”, bez animacji. Gdyby podstrona potrzebowała jasnego paska, wysunie się (bo „Navi white” ma animację) - wtedy trzeba dodać trzeci wariant bez efektu.
- **Powód:** prośba Piotra.

## 2026-12-07 - Heavy Professionals: pasek stopki w stacku stopki (Home)

- **Decyzja:** pasek stopki (komponent Footer Bar `nF0tJCDj3`) nie jest już przypięty `fixed` do góry okna z efektem przewijania (zmiana wariantu Hidden/Visible na znaczniku `footer-revealed-marker`). Nowa instancja `footer-bar` (`DzU_jFctR`) jest pierwszym dzieckiem sekcji `Footer` (`Ov5Codofq`), nad `footer-top`, i odsłania się razem ze stopką. Warianty: Desktop/Tablet „Desktop Visible”, Phone „Phone Visible”. Stary `footer-bar-fixed` (`PXEcU5ZrW`) usunięty.
- **Korekta układu:** padding górny `footer-top` zmniejszony o wysokość paska: Desktop 120 → 52, Tablet 60 → 24, Phone 64 → 16.
- **Animacja (dopisane tego samego dnia):** `footer-bar` dostał z powrotem efekt przewijania z tymi samymi celami co stary pasek: na sekcji About (`rcotfbjpO`) wariant „Hidden”, na znaczniku `footer-revealed-marker` (`joioBQhKQ`) wariant „Visible” (Phone: „Phone Hidden”/„Phone Visible”). Pasek wysuwa się z górnej krawędzi stopki (1 s, opóźnienie 0,25 s), gdy stopka jest w pełni odsłonięta. Appear „In View” odpadł, bo stopka leży pod About i jest „w widoku”, zanim ją widać - animacja odegrałaby się niewidocznie. Warianty Hidden i znacznik są więc nadal potrzebne - nie usuwać.
- **Bez powrotu (dopisane tego samego dnia):** w efekcie przewijania wyłączone „Replay” (`replay: false`) - pasek wysuwa się raz i nie chowa przy przewijaniu w górę. Powód: prośba Piotra.
- **Poprawka Tablet/Phone (dopisane tego samego dnia):** pasek był ucięty u góry (na Phone czasem niewidoczny), bo stopka była wyższa niż ekran (Tablet min. 860 px, Phone min. 105vh), a jest przyklejona do dołu - jej góra wystawała nad ekran. Teraz min. wysokość stopki: Tablet 670 px (jak Desktop), Phone brak (stopka = 100vh). Zasada: stopka nie może być wyższa niż ekran, inaczej pasek na jej górze się chowa.
- **Ponowne wysuwanie (dopisane tego samego dnia, zastępuje „Bez powrotu”):** Replay znów włączone, a wariant „Hidden” przełącza się na sekcji **Projects** (`dQYZirZP5`, włączony scroll target) zamiast na About. Pasek nie chowa się przy lekkim przewinięciu w górę (stopka jest wtedy pod About), chowa się dopiero przy Projects, gdy stopki dawno nie widać, i przy kolejnym zjeździe w dół wysuwa się od nowa. Do sprawdzenia w podglądzie.
- **Opóźnione chowanie (dopisane tego samego dnia, zastępuje punkt wyżej):** test pokazał, że Framer bierze ostatni minięty cel przewijania, więc przy scrollu w górę pasek chował się od razu - reakcji zależnej od kierunku scrolla nie da się tak ustawić. Rozwiązanie: Hidden z powrotem na About (`rcotfbjpO`), Projects bez scroll targetu, a w wariantach **Desktop Hidden** i **Phone Hidden** komponentu transition 0,3 s z opóźnieniem 0,8 s (było 1 s bez opóźnienia). Przy scrollu w górę pasek znika dopiero, gdy jest już pod About; po powrocie w dół w ciągu 0,8 s zostaje, później wysuwa się od nowa. Wada: po lekkim scrollu w górę i zatrzymaniu pasek zniknie po 0,8 s na oczach.
- **Powód:** prośba Piotra - prostsza konstrukcja, pasek związany z sekcją.

## 2026-12-07 - Heavy Professionals: stopka w szablonie „Navi-Footer”, działa na każdej stronie

- **Decyzja:** sekcja `Footer` (`Ov5Codofq`, z paskiem `footer-bar` `DzU_jFctR`) przeniesiona z Home do szablonu układu **Navi-Footer** (`eXZyJj6ik`), pod miejsce na treść strony. Efekt odsłaniania (stopka przyklejona do dołu, treść strony przesuwa się nad nią) działa na wszystkich stronach z tym szablonem.
- **Wyzwalacz paska stopki - uniwersalny:** dwa niewidoczne znaczniki w szablonie: `footer-hide-marker` (`B46I6veIi`, na samej górze strony, absolutny) → wariant Hidden; `footer-reveal-marker` (`xfdIBTeRH`, 1 px tuż nad stopką) → wariant Visible. Na Phone warianty Phone Hidden/Visible. Stary znacznik w About (`joioBQhKQ`) usunięty. Opóźnione chowanie (0,8 s) bez zmian.
- **Szablon dostał breakpointy** Tablet (`HP104kvZB`) i Phone (`t7lbln2xD`). Nadpisania stopki z Home (paddingi, układ, rozmiary wideo itd.) przeniesione ręcznie. Padding paska górnego: Tablet 18 20, Phone 12.
- **Kolor paska górnego per strona:** zmienna szablonu **Navi variant** (`KHTnUqNBl`, domyślnie Navi black od 2026-12-28, wcześniej Navi white) podpięta pod `top-bar` w szablonie (`k71iw8WZV`). Na `/projects` ustawione Navi black; zdublowany pasek tej strony (`wKkClCKKJ`) usunięty.
- **Wymóg dla każdej strony z tym szablonem:** główny kontener treści musi mieć pełne tło, `position: relative` i `zIndex` 8 (wyżej niż stopka - 4), inaczej stopka prześwituje. Ustawione: Home `Main` (`s4sW0h3St`) tło Ink, `/projects` `main` (`xOk9Itpre`) tło Paper + zIndex 8. Szablon ma tło Ink, więc strona bez własnego tła treści będzie czarna.
- **Do sprawdzenia w podglądzie:** na screenshotach stron z canvasu w miejscu stopki widać czarny obszar (canvas nie renderuje przyklejonej stopki z szablonu); sam szablon pokazuje stopkę poprawnie.
- **Powód:** prośba Piotra - stopka uniwersalna dla wszystkich stron.
- **Poprawka (tego samego dnia):** w podglądzie pasek stopki się nie wysuwał. 1-px znacznik `footer-reveal-marker` zastąpiony strefą `footer-reveal-zone` (`ynT8ZuSzj`): absolutna, wysokość 100vh, `bottom: 20px` - pokrywa ostatni ekran strony, więc aktywuje się ~20 px przed końcem przewijania. Hipoteza: 1-px znacznik przy maksymalnym scrollu stał dokładnie na krawędzi ekranu i nie łapał się jako „minięty”. Jeśli to nie pomoże, druga możliwość: cele przewijania w szablonie nie działają w opublikowanej stronie - wtedy znaczniki muszą być na każdej stronie.
- **Rozwiązanie końcowe (tego samego dnia) - pasek stopki przez override kodowy:** strefa/znaczniki nie zadziałały. Ustalone na opublikowanej stronie: węzły w szablonie renderują się bez `id`, a efekt „scroll do celu” w szablonie wskazujący węzeł strony Framer przyjmuje, ale przy publikacji pomija (w kodzie strony brak sekcji). Zmienna szablonu typu scroll section też odrzucana. (Nieaktualne, 24.12: zmienna sekcji w szablonie działa, kurs M3 6.05, u nas „Navi biały od sekcji”.) Dlatego `footer-bar` (`DzU_jFctR`, wszystkie breakpointy) ma teraz **code override `withFooterReveal`** (plik `Overrides/FooterReveal.tsx`) zamiast efektu scrolla: gdy do końca strony zostaje ≤ 120 px, przełącza wariant Hidden → Visible (Desktop i Phone); dalej w górę wraca Hidden. Animacja i opóźnione chowanie (0,8 s) zostają z przejść wariantów komponentu. Nie potrzeba żadnych znaczników na stronach - działa na każdej stronie z szablonem. Znaczniki stron i szablonu usunięte; nieużywana zmienna szablonu „Footer trigger” (`btjw9EtZ_`) do skasowania ręcznie. Sprawdzone Playwrightem na żywej stronie: `/` i `/projects`, 1440/810/390 - wysuwa się na dole, nie chowa przy krótkim powrocie, chowa po dłuższym, wysuwa ponownie.
- **Publikacja:** Piotr pozwolił publikować Heavy Professionals bez pytania („możesz publikować do woli”, 2026-12-07) - do testów na żywej stronie.

## 2026-12-07 - Herd: opis miejsca podkreślony i klikalny (Google Maps)
- **Decyzja:** w panelu Herd (`/prace`) cały wiersz „place + description” (`tk7EylrgV`) jest linkiem do Google Maps (maps.app.goo.gl/Hge4oNXQEpN2Xp3t6, nowa karta, aria-label „Open Herd location in Google Maps (opens in a new tab)”). Tekst („Open field in Rouen, France”; na Desktop Large nadpisany zdaniem „A herd of nine wild boars…”) podkreślony nowym presetem Location Description Underline `tdp5QUrnQ` (podkreślenie 1 px, odstęp 4 px) - preset bazowy blokuje podkreślenie inline.
- **Powód:** prośba Piotra. Pozostałe panele bez zmian (do decyzji, czy zrobić tak samo).

## 2026-12-07 - Usunięte przyciski „Open in Maps” w panelach Locations
- **Decyzja:** przyciski „Open in Maps” (Panel button Secondary) usunięte ze wszystkich paneli na `/prace` (Herd, Słoneczny Stwór - był ukryty, Kłos, Pełzacze), oba breakpointy. Zostaje „See the work”.
- **Powód:** prośba Piotra. Herd prowadzi do mapy przez podkreślony opis miejsca; Kłos i Pełzacze na razie bez linku do mapy (adresy w `content/works.csv`).
- **Poprawka (tego samego dnia, Piotr: „wysuwa się bez wcześniejszego opóźnienia”):** próg override'u 120 px → **4 px** od końca strony. Przy 120 px animacja startowała jeszcze w trakcie przewijania, za treścią strony. Teraz rusza dopiero na samym dole, z opóźnieniem 0,25 s z wariantu Visible (sprawdzone na żywej stronie).
- **Marginesy paska stopki (tego samego dnia, Piotr: „jak górny pasek - 24 tablet, 16 mobile”):** `text&icon` w Footer Bar: Desktop 60 px, **Tablet 24 px, Phone 16 px**. Zmienna padding w komponencie nie dała się podpiąć przez API (błąd „expected number”), więc dodane warianty **Tablet Hidden** (`uaSA1UpX1`) i **Tablet Visible** (`qH4bm73LU`) - kopie Desktop z paddingiem 24; instancja Tablet w szablonie używa Tablet Hidden, override `withFooterReveal` zna nową parę. W komponencie zostały 2 nieużywane zmienne („Side padding”, „Side margin”) do skasowania ręcznie.
- **Video w stopce na Tablet/Phone + tablet poziomy (2026-12-07, Heavy Professionals):** Piotr: video na Tablet/Phone ma być całe, na pełną szerokość kolumny, w proporcjach; tablet poziomy ma mieć stopkę z Desktopu.
  - Szablon Navi-Footer dostał breakpoint **„Tablet landscape”** (`JtKXhT5kR`, 1000 px): 1000–1199 px stopka jak Desktop, Tablet w szablonie to teraz 810–999 px. Strony mają nadal swoje Tablet 810–1199. W tym breakpoincie `top-bar` ma padding Tablet (18/24), bo treść strony jest tam tabletowa.
  - Tablet (810–999) i Phone: ramka `top 2 video` (`Q0Moqf32B`) z proporcjami **16:9**, overflow clip, video wypełnia ramkę (cover). Proporcje ustawione na ramce, nie na instancji Video - na instancji Framer ich nie trzymał (wysokość brała się z pliku 3:2).
  - Sprawdzone na żywej stronie: 1024×768, 1180×820, 820×1180, 810×1080, 390×844, 375×667 - stopka mieści się w wysokości ekranu, nic nie nachodzi.
- **Stopka Tablet / Phone L / Phone S (2026-12-07, Heavy Professionals):** Piotr dodał w szablonie breakpointy Phone L (500–809, `t7lbln2xD`) i Phone S (≤499, `WqXfnilYr`). Na Tablet, Phone L i Phone S: `footer top` pionowy, wysokość 1fr; `top 2 video` na pełną szerokość, 16:9 (proporcje na ramce, video wypełnia, cover); `top 1` wysokość 1fr - zajmuje resztę miejsca, a treść jest w nim wyśrodkowana w pionie (pionowy stack: rozkład center; poziomy stack Tablet/Phone L: wyrównanie center, więc PL/EN stoi na środku wysokości bloku z mailem, a nie przy jego dole). Sprawdzone na żywej stronie: 810×1080, 600×960, 430×932, 375×667 (na 375×667 stopka o 3 px wyższa niż ekran).
- **PL/EN przy dole bloku z mailem (Tablet, Phone L):** w `top 1` dodana ramka **`top 1 row`** (`tkssleGjp`) z `info-center` i `footer-language [B]` w środku (przeniesienie zachowało nadpisania breakpointów). Desktop / Tablet landscape / Phone S: ramka pionowa, wypełnia wysokość (wygląd bez zmian). Tablet i Phone L: `top 1` pionowy z rozkładem center (wyśrodkowanie w pionie), `top 1 row` poziomy z wyrównaniem do dołu (end), gap 24 / 12. Sprawdzone na żywej stronie: dół PL/EN = dół `info-center`, blok wyśrodkowany w wolnej wysokości.
- **Phone S - video w oryginalnych proporcjach:** `top 2 video` na Phone S (`WqXfnilYrQ0Moqf32B`) proporcje 16:9 → **3:2** (oryginał pliku 1200×800), bez przycinania. Tablet i Phone L zostają 16:9. Sprawdzone: 430×932, 390×844, 375×667 - mieści się (375×667: stopka 3 px wyższa niż ekran, jak wcześniej).
- **Uzupełnienie (2026-12-07):** na Desktop Large opis Herda zmieniony z „A herd of nine wild boars twisted from branches.” na „Open field in Rouen, France” - tak jak na Desktopie (prośba Piotra).

## 2026-12-08 - Makieta sekcji Locations w Figmie (2 stany, Desktop 1200)

- **Gdzie:** Figma „E.D. Web”, strona **Projekty** (`695:2`): „Locations - stan 1 (Herd → Słoneczny Stwór)” `697:15`
  i „Locations - stan 2 (lista, Pełzacze)” `697:69`; lokalne komponenty w ramce „Locations - komponenty” `697:2`
  (Panel button / Primary `697:9`, Location row / Collapsed `697:13`, ikony pinezek).
- **Skąd:** odtworzone ze screenów strony od Piotra (Framer był w tej sesji nieosiągalny przez MCP).
- **Zastępstwa:** fonty ABC (Diatype, Arizona Mix Condensed) nie są dostępne dla API Figmy - w makiecie
  Instrument Sans (zamiast Diatype) i Instrument Serif (zamiast Arizona). Podmiana: Figma desktop → Replace fonts.
  Mapa Herd wycięta ze screena (niska rozdzielczość) - do podmiany na `location-herd` z Framera.
- **Uzupełnienie (2026-12-08):** przycisk to teraz zestaw wariantów **Panel button** `703:42`: Type=Primary `697:9` (czarne tło)
  i Type=Secondary `703:38` (ramka 1 px Night, bez tła, tekst i strzałka Night). Przycisk w panelu Pełzacze (`698:62`, ramka `698:21`) = Secondary.
- **Framer wg makiety (2026-12-08):** kolumna paneli (`tqTgTFNJP`) przebudowana według Figma `698:50` na Desktop i Desktop Large:
  w wierszu tytułu pinezka + podkreślone miejsce, pod nim tytuł, krótki opis i przycisk Secondary. Miejsca i opis Pełzaczy z makiety;
  krótsze opisy pozostałych prac do akceptacji Piotra. Herd dostał z powrotem opis „A herd of nine wild boars twisted from branches.”.
  Offsety sticky przeliczone (z 63,2). Szczegóły i ID: framer-map.md.
- **Uzupełnienie (2026-12-08):** title row paneli - boczne paddingi 16 px (było 12). Zatwierdzone krótkie opisy (oba breakpointy):
  Herd „Wild boars twisted from branches in an open field.”, Słoneczny Stwór „A work on the meadows by the Vistula river.”,
  Kłos „A work on a riverside meadow by the Bug.”.
- **2026-12-08 - mapa Herd w sekcji Locations:** warstwa `eGJ5ubBK1` (komponent mapy, wariant Herd) dostała finalną grafikę Piotra z czerwoną pinezką (`content/mapy/location-herd-v2-final-map.jpg`, 2000 × 1296), punkt odniesienia 51% / 44% (środek pinezki). Pozostałe warstwy bez zmian.
- **2026-12-08 - poprawka:** wariant Słoneczny Stwór miał własne nadpisanie warstwy Herd (`z5ApnhHfueGJ5ubBK1`) ze starą ryciną, więc przy przejściu Herd → Słoneczny przez chwilę migała stara mapa. Nadpisanie ustawione na finalną grafikę i punkt 51% / 44%. Uwaga: 4 mapy w panelach strony Works (`ekSignJUL`, `pj0oKAJlb`, `rzsF0Wgm7`, `mMwyGN2Kh`) nadal mają starą rycinę Herd.
- **2026-12-08:** body paneli na /prace (4 panele, oba breakpointy) - lewy padding 20 (było 16), prośba Piotra.
- **2026-12-08 - lista prac (/prace, widok List):** układ wiersza wg inspiracji Piotra: tytuł + miejsce + rok, potem kategoria, na końcu zdjęcia w jednakowych kwadratach (okładka + do 3 z pola Gallery). Strzałka ukryta (w inspiracji jej nie ma). Gallery w CMS jest puste - TODO: uzupełnić zdjęcia prac, żeby pokazywały się 3-4.
- **2026-12-08 - Gallery w CMS Works:** uzupełnione zdjęciami z Google Drive (oryginały, 26 zdjęć w 14 pracach, max 3 na pracę), alt po angielsku: „Tytuł, co widać + materiał”. Zdjęcia identyczne z okładką pominięte, żeby wiersz listy nie powtarzał kadru. Uwaga techniczna: patch tablicy krótszą listą łączy elementy po indeksie (zostają stare) - przy zmianie Gallery najpierw ustaw pole na `null`, potem zapisz nową listę.
- **2026-12-08 - Gallery Słoneczny Stwór** (`A_kzXA4h5`): 6 zdjęć przesłanych przez Piotra w czacie (pliki na Drive > 10 MB); kadr identyczny z okładką pominięty.
- **2026-12-08 - Gallery Kłos** (`jbrRFqDQn`): 3 zdjęcia z czatu (pliki na Drive > 10 MB); ujęcie z kobietą wskazującą rzeźbę pominięte - okładka to jego kadr.
- **2026-12-09 - /prace: breakpointy Tablet (810) i Phone (390)** na stronie i w szablonie „Strona ze stopką” (prośba Piotra). Na Phone paralaksa kolumn wyłączona i siatka 2-kolumnowa (4 kolumny przy 390 px były nieczytelne, a paralaksa przy innej kolejności kolumn powodowałaby nachodzenie). Pasek i stopka - wartości jak na Home. Locations na Phone zostaje do decyzji (wymaga osobnego układu).
- **2026-12-09 - Gallery w CMS Works: usunięte zdjęcia** (prośba Piotra, ze screena listy na `/prace`): Słoneczny Stwór - widok z boku wśród sosen (`h5ih8eRM9Rr4drxLNWzfu7qbkhY.jpg`); Stado - dzik na pierwszym planie na leśnej ścieżce (`wb2ekgC6pfjh8L6vPGj8gSRusc.jpg`, fot. A. Aubry); Leżąca bogini - figura od tyłu (`tur6ZrmTrNZEAHTE7hfpjRjGLQ.jpg`); Pełzacze - ostatnie (`4gdYktLrTr1e2e3ztyPg8ojrG7Y.jpg`); Do siebie - ostatnie, zbliżenie dłoni i biodra (`ypyRVWheHZKRgPRGPLP9lJKVE.jpg`); Kłos - 2 ostatnie (`jvHpcjRB2sBHVOmQPPwaJcWL4.jpg`, `lsmM6t5HiBGGNLWT1dniy1q5N0U.jpg`). Pliki zostają w zasobach Framera (do przywrócenia po nazwie). Słoneczny Stwór ma w Gallery jeszcze 5 zdjęć, więc w liście na 4. miejsce weszło kolejne (kobieta idąca przez łąkę).
- **2026-12-09 - Tytuł „Homo empathicus / Karmiąca” → „Homo empathicus”** (prośba Piotra): w CMS Works (`jqBlA2800`) pola Title i Original title oraz alt-teksty okładki i Gallery; w `content/works.csv`. Slug `karmiaca` bez zmian.
- **2026-12-09 - Lista prac: kategorie w jednej linii** (prośba Piotra): kategoria zmieniała położenie, bo ramka zdjęć miała szerokość „auto” (1-4 kafelki), a info i kategoria dzieliły resztę (1fr). Ramka zdjęć ma teraz stałą szerokość na 4 kafelki (wyrównanie do prawej). Tablet: kafelki 76 px, żeby tytuły („Wszechkarmicielka”) nie łamały się w środku słowa. Sprawdzone na zrzutach D / DL / T / P (widok List włączony tymczasowo przez wartość startową zmiennej View i przywrócony na „gallery”).
- **2026-12-09 - Lista prac: hover wiersza jak w menu („kurtyna” od dołu)** (prośba Piotra): tło Ink wjeżdża od dołu (0,6 s, ta sama krzywa co hover linków w menu), napisy zmieniają kolor na krawędzi tła. Zrobione bez kodu: komponent `work-row curtain` z wariantami Rest / Active (Mouse Enter / Leave, jak `nav-primary-button`) + teksty wiersza w trybie mieszania Difference (zamiast kopii napisów, których w liście CMS nie da się nałożyć jak w menu). Kolor Ink zamiast Night, bo szary podpis (Muted) na Night byłby za słabo czytelny. Na Phone wyłączone (brak hovera na dotyku). Szczegóły i ID: framer-map.md.
- **2026-12-09 - Kurtyna listy: kolor Night i pełna szerokość** (prośba Piotra, zastępuje „Kolor Ink zamiast Night” wyżej): tło kurtyny = Night jak w menu (szare podpisy na Night są ciemniejsze, ale Piotr wybrał zgodność z menu). Kurtyna wychodzi na boczne paddingi strony (−60 px Desktop / Desktop Large, −32 px Tablet), więc pas zajmuje całą szerokość ekranu; treść wiersza i kreski bez zmian.
- **2026-12-09 - Lista prac: wiersz 160 px na Desktop i Desktop Large** (prośba Piotra): miniatury 120 × 120 (było 128 na Desktop, 144 na Desktop Large), padding wiersza bez zmian (20 / 20), ramka zdjęć 504 px. Tablet (116 px) i Phone bez zmian.
- **2026-12-09 - Kurtyna listy szybsza** (prośba Piotra): czas przejścia 0,6 → 0,45 s (oba warianty `work-row curtain`), krzywa bez zmian.
- **2026-12-09 - Kurtyna listy do krawędzi ekranu przy każdej szerokości** (prośba Piotra): instancja `X8jdinKBP` lewo/prawo −60 / −32 → −3000 px (D, DL, T). Powód: Content ma maxWidth 1520 px, więc przy oknie szerszym niż ok. 1640 px kurtyna kończyła się przed krawędzią; nadmiar przycina overflow clip works-main / main.
- **2026-12-09 - Strona projektu: jeden szablon CMS `/prace/:slug`** (prośba Piotra, inspiracja: strona wystawy z 2 kolumnami): hero jak intro `/prace` (ta sama wysokość 70vh, wyśrodkowany duży napis, bez eyebrow) z tytułem **angielskim** (Title (EN)) i materiałem szarym pod spodem; pod nim 2 równe kolumny - pionowe zdjęcie sticky po lewej, tekst i fakty po prawej; dalej galeria (1 szerokie, 2 obok siebie z gapem 24, rząd 4 wybierany w CMS: para bez gapu albo jedno szerokie, potem 2 z gapem). Wszystko natywnie (sticky, Repeat z offset/limit, warunki widoczności), bez kodu. Decyzje Piotra: rząd 2 obok siebie; rząd 4 = nowe pole CMS „Gallery row 4” (domyślnie Pair); pionowe zdjęcie = nowe pole „Portrait image” (puste → Cover przycięty do 4:5). Moje: prawa kolumna = Description (gdy pusty: Short text) + fakty (oryginalny polski tytuł, rok, miejsce, materiał, wymiary, kontekst, współpraca - ukryte gdy puste) + przyciski Panel button Secondary do Google Maps / wideo + „Photography”. Rzędy z parą zdjęć jako siatki 2-kolumnowe, żeby pojedyncze zdjęcie nie rozciągało się na całą szerokość.
- **2026-12-09 - Strzałka scrolla w hero: szara i animowana** (uwaga mentorki KLIKA, Misja 8): ramka i ikona biel 50% zamiast pełnej bieli (mniej nachalna niż nagłówek), ikona porusza się w pętli 5 px w dół i z powrotem, żeby nadal zachęcać do przewijania. Efekt Loop wbudowany we Framer, bez kodu.
- **2026-12-09 - „Back to top” na Home przewija płynnie** (uwaga mentorki KLIKA, Misja 8): link zmieniony z `/` (natychmiastowy skok) na `/#page-top` z płynnym przewijaniem. Cel to nowy znacznik `page-top` na górze Main, bo Hero jest sticky i jako cel przewijania nie zadziałałby.
- **2026-12-09 - „See the work” w Locations → strony projektów** (prośba Piotra): przyciski linkują do `/prace/:slug` danej pracy. Wariant Secondary komponentu Panel button otwierał każdy link w nowej karcie (był robiony pod Google Maps), więc dodana kontrolka **New tab** (domyślnie On, więc pozostałe przyciski działają jak dotąd); w „See the work” Off - strona projektu w tej samej karcie. Wygląd bez zmian (decyzja Piotra zamiast zmiany na wariant Primary).
- **2026-12-09 - Opisy prac (Description) i wcięcie kolumny tekstu** (prośba Piotra): 27 prac dostało angielski opis (1-2 akapity) napisany przez Claude wyłącznie z faktów w `content/sources/portfolio-2026-09.md` i CMS - wersja robocza do akceptacji artystki. Kolumna info na stronie projektu ma padding lewy 140 px (Desktop) / 100 px (Tablet) / 0 (Phone, kolumny jedna pod drugą), żeby tekst odsunąć od zdjęcia.
- **2026-12-09 - Ruch strzałki w hero wg karolinahess.com** (prośba Piotra, zastępuje wcześniejszą płynną pętlę 1,1 s): strzałka stoi ok. 0,6 s, w 0,4 s zjeżdża w dół, stoi i wraca (cykl ok. 2 s). Wzór zmierzony w przeglądarce na karolinahess.com: przesunięcie ok. 18% średnicy kółka (10,5 px przy 60 px), więc u nas 6 px przy kółku 36 px.
- **2026-12-09 - Ikony Facebook / Instagram w hero w kolorze strzałki** (prośba Piotra): biel 50% zamiast pełnej bieli na wszystkich breakpointach, żeby dolne elementy hero były spójne i nie konkurowały z nagłówkiem.
- **2026-12-09 - Padding kolumny tekstu w wewnętrznej ramce** (uwaga Piotra): padding na kolumnie 1fr poszerzał ją kosztem zdjęcia. Kolumna info jest teraz bez paddingu, a treść siedzi w ramce „info content” z paddingiem lewym, więc obie kolumny mają równą szerokość.
- **2026-12-09 - Wejście tytułu na stronie projektu jak na tux.co/en/work** (prośba Piotra, nagranie): litery tytułu pojawiają się po kolei, skokowo (Text Effect na litery, bez przenikania). Różnice wobec wzoru: Framer natywnie nie losuje kolejności liter (idą od lewej), a „glitchujący” podgląd zdjęcia z kursora nie ma odpowiednika - nasza lista nie ma podglądu przy kursorze. Przejście między stronami bez zmian (globalne przenikanie 0,2 s z Home).
- **2026-12-09 - Wysuwanie paska navi po załadowaniu tylko na Home** (prośba Piotra): usunięty Appear z navi-top w szablonie Navi-Footer `ivAe2vpXt` (wszystkie breakpointy), więc na `/prace` i stronach projektów pasek stoi od razu. Na Home `OIeRrf3DF` bez zmian. Robocze warianty Home (`/home-white`, `/home-alt-hero`, `/home-w`) nietknięte.
- **2026-12-09 - Słoneczny Stwór: pierwsze zdjęcie strony projektu = „stwór 3”** (prośba Piotra): plik `stwór 3.JPG` z folderu Drive „słoneczny stwór - selekcja” wpisany do pola Portrait image (2400 × 3600, alt opisuje kobietę z ziołami przed stworem). Sposób importu z Drive bez pobierania pliku: `tree.assetReference("https://lh3.googleusercontent.com/d/<fileId>=w2400")` - działa dla plików udostępnionych przez link.
- **2026-12-09 - Opisy prac ok. 2× dłuższe** (prośba Piotra): każdy Description rozbudowany do 3-4 akapitów. Źródła: pełne teksty z portfolio (np. Homo empathicus, Liście, Do siebie), lista realizacji (współprace z Janem Sajdakiem, rok 2019 za granicą), tabela rzeźb w drewnie (skład serii Heads and Busts), biogram (dyplom ASP 2018). Przy pracach bez opisu w portfolio dopisane tylko zdania o materiale i praktyce artystki, bez nowych dat, miejsc i wymiarów.
- **2026-12-09 - Rząd 4 galerii (Pair) z gapem** (prośba Piotra): para zdjęć 4-5 ma teraz gap 24 (Phone 16) jak pozostałe rzędy - pomysł pary „bez przerwy” porzucony.
- **2026-12-09 - Zdjęcie główne strony projektu bez przycinania; napisy hero wysuwane spod krawędzi** (prośba Piotra): Portrait image ma wysokość Fit Image (całe zdjęcie, np. 2:3 dla Słonecznego Stwora; na niskich ekranach dół zdjęcia sticky może wychodzić poza ekran, aż kolumny pojadą razem). Tytuł i materiał zamiast liter wskakujących po kolei wysuwają się z dołu z masek (ramki z overflow clip i paddingiem na ogonki).
- **2026-12-09 - Większy tytuł na stronie projektu** (prośba Piotra): tytuł z presetu Body (48 px) na **Heading 1 Wide** (132 / 92 / 56 px, Instrument Serif, ten sam co hero Home) - bez zmiany presetów. Maska tytułu szersza (1200 px), padding 16 na ogonki, wysuw z 320 px (dwie linie). Dłuższe tytuły łamią się na 2 linie.
- **2026-12-09 - Większe teksty w kolumnie info strony projektu** (prośba Piotra, wzór: strona wystawy ok. 20/24 px): nowe presety **Project Body** (20/26, Phone 18/24) i **Project Label** (14/18, wersaliki) zamiast Location Description 16/24 i Footer Label 12/16 - stare presety bez zmian, bo używają ich panele Locations. Etykiety celowo mniejsze niż we wzorze (tam pogrubione w rozmiarze wartości), żeby zachować wersaliki marki. Odstępy faktów 32 / 4.
- **2026-12-09 - Galeria: ostatnie pojedyncze zdjęcie na całą szerokość; Słoneczny Stwór bez powtórki** (prośba Piotra): z Gallery Słonecznego Stwora usunięte `sloneczny-stwor-5.jpg` (ten sam kadr co Portrait). Gdy w ostatnim rzędzie-parze zostaje jedno zdjęcie, zamiast połowy szerokości pokazuje się na całą szerokość (3:2) - na stronach wszystkich prac, natywnie przez warunki widoczności (liczba zdjęć w Gallery).
- **2026-12-09 - Osobny styl tytułu strony projektu** (prośba Piotra: 132 px za duże): nowy preset **Project Title** `o7_U9tmEL` (Instrument Serif, h1, 88 / 68 / 44 px, 110%) - pośrodku między Body 48 a Heading 1 Wide 132. Heading 1 Wide bez zmian (używa go Home).
- **2026-12-09 - Wolniejsze wejście siatki po przełączeniu List → Grid na /prace** (prośba Piotra): Appear works-columns y 24 → 60 px, czas 0,8 s → 1,6 s (DL 1,4 → 1,6 s), ease bez zmian. Ten sam efekt działa też przy wejściu na /prace. Lista (works-list) bez zmian.
- **2026-12-09 - Krzywa wejścia siatki i listy na /prace** (prośba Piotra: start za szybki, koniec za długi): ease [0.16, 1, 0.3, 1] (ostry start, długi ogon) → [0.45, 0, 0.15, 1] (łagodny start, krótszy ogon), czas 1,4 s - dla works-columns i works-list, żeby przełącznik Grid/List działał tak samo w obie strony.
- **2026-12-09 - Cofnięta krzywa [0.45, 0, 0.15, 1]** (Piotr: „było lepiej wcześniej”): siatka wraca do ease [0.16, 1, 0.3, 1] i 1,6 s (y 60), lista do 0,8 s z tą samą krzywą.
- **2026-12-09 - Lista wchodzi jak siatka** (prośba Piotra): Appear works-list = ten sam co works-columns (opacity 0 → 1, y 60 px, 1,6 s, ease [0.16, 1, 0.3, 1]) na D, DL, T, P - przejście Grid → List wygląda tak samo jak List → Grid. Na DL lista wcześniej nie miała animacji.
- **2026-12-09 - Przycisk „Back” na /prace** (prośba Piotra): w lewym górnym rogu intro, pod paskiem nawigacji (top 104 px, równo z logo), strzałka w lewo + „Back” w presecie links (jak „Back to top”). Prowadzi na Home - do potwierdzenia, czy to właściwy cel.
- **2026-12-09 - Strzałka „Back” w stylu ręcznej strzałki** (prośba Piotra, wzór: strzałka przy „Selected works”): cienka, lekko wygięta, prawie pozioma kreska z otwartym grotem w lewo; ogonek wchodzi pod początek napisu. Na Desktop Large tekst to „Go Back” (zmiana Piotra na canvasie, zostawiona).
- **2026-12-09 - Przycisk „Back” na stronach projektów** (prośba Piotra): ten sam co na /prace (ręczna strzałka + „Back”, top 104 px pod paskiem nawigacji), ale prowadzi do listy projektów /prace.
- **2026-12-09 - Krótszy ogonek strzałki „Back”** (prośba Piotra): SVG 52 → 44 px szerokości, ogonek wchodzi pod napis ok. 9 px zamiast 17. Na /prace i na stronach projektów.
- **2026-12-09 - „Back”: napis równo z kolumną, font 15** (prośba Piotra): lewa krawędź napisu = lewa krawędź kolumny, strzałka wystaje w lewo w margines strony (left −34; na T −28 i P −16 z mniejszą strzałką, bo margines strony ma tam 32 / 20 px). Nowy preset Back link 15 px (links bez zmian - używa go Back to top). Na /prace przycisk przeniesiony z intro do Content, bo intro przycina zawartość. Na DL usunięte przesunięcie strzałki left 14.
- **2026-12-09 - Strzałka „Back” trochę w prawo** (prośba Piotra): strzałka przesunięta o 6 px (T 5, P 4), napis bez zmian. Na /prace i stronach projektów.

- **2026-12-09 - Ogonek strzałki „Back” o 30% krótszy** (prośba Piotra): grot w tym samym miejscu, trzon krótszy - SVG 44 → 32 px (T 38 → 28, P 28 → 20).
- **2026-12-09 - Pasek navi nie wysuwa się już na Works i stronach projektów** (prośba Piotra): wysuwanie po załadowaniu siedziało w samym komponencie navi-top (wariant menu-closed `lmfEqZApa`, On Load y −60, 1 s, opóźnienie 1,6 s), więc działało na każdej stronie z paskiem. Efekt usunięty z wariantu i przeniesiony na nową ramkę `TRBJ2F7uj` owijającą pasek tylko na Home - tam wygląda jak dotąd. Robocze warianty Home (`/home-white` itd.) tracą wysuwanie po załadowaniu.
- **2026-12-09 - Strzałka „Back” jako wektor Framera** (Piotr nie mógł zmienić koloru): wklejony kod SVG ma kolor na stałe, więc strzałka przerobiona na natywny wektor (2 ścieżki z obrysem 1 px, token Night) w ramce absolute - kolor zmienia się teraz w panelu (Stroke ścieżek shaft i head). Wygląd bez zmian. Uwaga: wektor nie skaluje się z ramką, na Tablet i Phone ścieżki mają własne, przeskalowane `d`.
- **2026-12-09 - work-image-reveal: domyślne wartości jak na stronie** (prośba Piotra: komponent pokazywał Title / Location / Year, a na /prace jest sam tytuł): Location opacity 1 → 0, Show year on → off, Caption gap 10 → 24. Zmienne i pola zostają (można je włączyć na instancji). Instancje na /prace mają te wartości ustawione jawnie, więc strona bez zmian.
- **2026-12-09 - Położenie i kolor strzałki „Back” jak na Desktop Large** (prośba Piotra, jego ustawienie na DL): wektor w ramce przesunięty o 10 px w prawo i 2 px w dół, obrys Night z przezroczystością 80% (rgba 27,27,27,0.8) - na D, DL, T (pełny rozmiar jak Desktop) i P (mniejsza strzałka, przesunięcie 1/1), na /prace i stronach projektów.
- **2026-12-09 - Przejście lista → strona projektu jak na tux.co** (prośba Piotra, nagranie): po kliknięciu pracy na /prace nowa strona wjeżdża od dołu jak kurtyna (1,1 s, miękki start i hamowanie), lista w tle lekko się cofa i blednie (scale 0,96, opacity 0,4) - Framer nie ma rozmycia w przejściach, więc to zamiast blur. Tytuł i materiał na stronie projektu wysuwają się później (opóźnienie 0,8 / 1 s), żeby ruch napisu był widoczny po dojechaniu strony, jak na tux.co. Przy wejściu bezpośrednim (z linku) tytuł też startuje po 0,8 s.
- **2026-12-09 - ABC Arizona Mix Condensed → Instrument Serif** (prośba Piotra): presety Intro Quote `DNPvqvyeg`, Intro Quote 2 `mVilCLhVZ` i Practice Title `oiJIGsspQ` mają teraz Instrument Serif 400 (Arizona był 300, Instrument ma tylko 400 i italic); rozmiary i interlinie bez zmian. Podmienione też 11 tekstów z fontem ustawionym bezpośrednio w roboczych kopiach (scope „Robocze”). Pominięta tablica „Fonty - propozycje zamienników” (`wPbX4L8da`), bo pokazuje porównanie fontów. Przy okazji znika problem licencji Trial dla Arizony.
- **2026-12-09 - ABC Diatype Trial → Instrument Sans** (prośba Piotra): 23 presety (m.in. links, Caption, Meta, Heading 2–4, Footer *, Hero Eyebrow, Location *, Project Body / Label, Back link, Works List Tag, 404 *) i 220 tekstów z fontem ustawionym bezpośrednio (robocze kopie, Home-kopie, Navi-Footer, 404, work-image-reveal, Nav bar button) mają teraz Instrument Sans. Wagi: 300 → 400 (Instrument Sans zaczyna się od 400), 400 i 500 bez zmian; rozmiary, interlinie i odstępy liter bez zmian. Pominięta tablica „Fonty - propozycje zamienników” (`dh9zViEQS`). Strona nie używa już żadnego fontu Trial.
- **2026-12-09 - Strzałka „Back” niżej i odrobinę w lewo** (prośba Piotra, jego ustawienie na DL): wektor w ramce left 10 / top 2 → **left 9 / top 4** na D, DL (nadpisanie DL zresetowane, dziedziczy z D) i T; Phone proporcjonalnie 1 / 1 → 0 / 2. Na /prace (`AtOPCa0Gu`) i na stronie projektu (`De3Kr1X74`).
- **2026-12-09 - Heading 3 przywrócony** (Piotr poprawiał preset ręcznie i poprosił o powrót): rozmiar 13 → **14 px**; reszta (Instrument Sans 400, wersaliki, interlinia 130%, h3) była bez zmian. Tabela w design-system.md poprawiona (miała nieaktualne 15 / 140%).
- **2026-12-09 - „Get in touch” w stopce jak w Heavy Professionals** (prośba Piotra): etykieta była Heading 2 (18 px, bez wersalików) na Home i Heading 3 (14 px) w szablonie; teraz nowy preset **Footer Get in touch** `eXP5KgFQR` (Instrument Sans 12 px, wersaliki, interlinia 140%, rgb(31,31,31) - odpowiednik Heading 3 z referencji, gdzie był ABC Diatype) na Home `XX1mW0A7e` i w Navi-Footer `C1piT0kqO`; rysowane podkreślenie 80 px na wszystkich breakpointach (było 100/89/85 na Home, 88 w szablonie); zdjęte `textWrap: pretty`. Nowy preset zamiast zmiany Heading 3, bo ten jest używany w etykietach sekcji.
- **2026-12-09 - Ciemna kurtyna, przejście powrotne i „Go Back”** (prośba Piotra): (1) Strona projektu ma ciemną kurtynę (kolor Night) - przy wejściu z listy wjeżdża od dołu razem ze stroną, zasłania ekran i po 0,8 s odjeżdża w górę, odsłaniając pracę; tytuł i materiał wysuwają się po 1,3 / 1,5 s. Przy wejściu z linku widać ok. 0,8 s ciemnego ekranu - świadomie, jak ekran ładowania. (2) Powrót ze strony projektu na /prace: lista wjeżdża z góry, strona projektu się cofa i blednie (lustro przejścia w przód). (3) Napis w przyciskach powrotu: „Go Back” na wszystkich breakpointach (wcześniej tylko DL).
- **2026-12-09 - Strona projektu: pasek w stopce i mniejsze fonty** (prośba Piotra): (1) Brakowało wysuwanego paska stopki (Instagram / Back to top / Facebook) - na /prace i Home jest to osobna instancja Footer Bar na stronie ze zmianą wariantu przy przewijaniu do markerów; dodana tak samo na stronie projektu. (2) Fonty dopasowane do reszty serwisu: Project Body 20/18 → 16 px (jak Location Description na /prace), Project Label 14 → 12 px (jak etykiety stopki / tagi listy), Project Title 72 / 58 / 36 → 56 / 46 / 32 px.
- **2026-12-09 - Kolumna tekstu na stronie projektu sticky** (prośba Piotra): na D i T info content `Znra4WYkQ` jest sticky (100 px od góry), a kolumna info `NArklHyna` ma wysokość 100% wiersza - tekst stoi, aż dolna krawędź zdjęcia dojedzie do dolnej krawędzi tekstu. Zdjęcie zostaje sticky jak dotąd, więc przy długim opisie (tekst wyższy niż zdjęcie) to zdjęcie stoi, a tekst się przewija. Phone bez zmian (kolumny jedna pod drugą).
- **2026-12-09 - Poprawka sticky na stronie projektu** (Piotr: przewija się normalnie): kolumny media `k6NEuoSOd` i info `NArklHyna` miały wysokość 100% w wierszu o wysokości auto - w przeglądarce to zwykłe auto, więc kolumna była tak wysoka jak jej treść i sticky nie miało gdzie się zatrzymać (to samo blokowało wcześniejsze sticky zdjęcia). Teraz wysokość 1fr (Fill) na D/T. Dodatkowo main `JnW2jOBtL` na D/T bez przycinania (overflow visible; P zostaje clip), bo przycinający rodzic potrafi wyłączyć sticky. Uwaga: przy „Sun Creature” zdjęcie jest wyższe od tekstu tylko o ok. 110 px, więc postój tekstu jest krótki.
- **2026-12-09 - Strona projektu bez „Original title”** (prośba Piotra): wiersz faktu `xxOjQLt_X` usunięty z szablonu strony projektu (wszystkie projekty, wszystkie breakpointy). Pole CMS Original title `y44E_IcMd` zostaje w kolekcji (dane nieusunięte).
- **2026-12-09 - Etykiety faktów pogrubione** (prośba Piotra: nagłówki grube, tekst cienki): Project Label `MR1vctVxN` 400 → 600. Wartości zostają Project Body 400 - to najcieńsza grubość Instrument Sans (brak 300); cieńszy tekst wymagałby innego fontu.
- **2026-12-09 - Mniejszy odstęp nad stopką na stronie projektu** (Piotr: biały odstęp 2× za wysoki): dolny padding galerii `wTZSs5_Jr` 200 / T 160 / P 120 → 100 / 80 / 60 px.
- **2026-12-09 - „Go Back” na stronie projektu równo z treścią na dużych ekranach** (zgłoszenie Piotra): hero `hFsFyiCrl` miał maxWidth 1400, a Content 1520, więc powyżej ok. 1520 px przycisk (absolute w hero) przesuwał się w prawo względem zdjęć i logo. Usunięty maxWidth hero - szerokość ogranicza Content; tytuł i materiał mają własne maxWidth (1200 / 900) i są wyśrodkowane, więc wygląd hero bez zmian.
- **2026-12-09 - Miejsca w panelach Locations o 1 px mniejsze** (prośba Piotra): preset Location Place Link `WzheUA53C` 18 → 17 px (Rouen, France · Warsaw, Poland · Bug Meadow, Poland · Zawoja, Poland na /prace, wszystkie breakpointy; preset używany tylko tam).
- **2026-12-09 - Sticky tekst kończy się równo ze zdjęciem** (Piotr: dolna krawędź zdjęcia ma się zrównać z „reed”): pod faktami była pusta ramka linków (Open in Maps / Watch the video ukryte, ale sama ramka widoczna), która przez gap 56 px wydłużała kolumnę tekstu. Rozdzielona na dwie ramki z widocznością zależną od pola CMS (Google Maps / Video). W CMS żaden projekt nie ma obu linków naraz; gdyby miał, odstęp między przyciskami wyniesie 56 zamiast 12 px.
- **2026-12-09 - Większy odstęp między opisem a galerią** (prośba Piotra): górny padding galerii `wTZSs5_Jr` 160 / T 120 / P 100 → 240 / 180 / 140 px.
- **2026-12-09 - Duży tekst pod pierwszym zdjęciem galerii** (prośba Piotra: tekst w prawej kolumnie, na całą jej szerokość, 2-3 linie): nowy wiersz `Sdb9H9ANT` z polem CMS **Short text** (istniejące pole; na stronie projektu było widoczne tylko, gdy brak Description, a wszystkie prace mają Description - więc nie dubluje się), preset Intro Quote (Instrument Serif 34 / T 30 / P 24). Bez nowego pola i bez wymyślonej treści; wiersz znika, gdy Short text pusty (9 z 28 prac). Desktop 2 linie, Phone 3, Tablet 4 (węższa kolumna). Do sprawdzenia: Short text „Słonecznego Stwora” mówi o duchu pogody i Janie Sajdaku - wygląda na tekst z innej pracy (Płanetnik?).
- **2026-12-09 - Tekst Short text 16 px pod zdjęciem** (prośba Piotra): szerokie zdjęcie i tekst w nowej ramce `BNRxKx2ez` z odstępem 16 px (wcześniej 24 gap galerii + 56 padding = 80 px). Odstęp pod tekstem bez zmian.
- **2026-12-09 - Korekta odstępów tekstu w galerii** (prośba Piotra): zdjęcie → tekst 24 px (zamiast 16), pod tekstem 144 / T 108 / P 84 px (zamiast 96 / 72 / 56) + 24 gap galerii.
- **2026-12-10 - CTA w hero: sam „See the works”** (wybór Piotra spośród wariantów na design page `SoriN1W93`): przycisk z wariantu „Inquiries 4”, ale tylko lewy - napis (preset links) + strzałka, zaokrąglona ramka 1 px biel 50% (jak strzałka scrolla), wysokość 44, link `/prace`, hover tło biel 8%, pojawia się jak podtytuł z opóźnieniem 1,8 s. Bez drugiego przycisku (kontakt jest w stopce). Podtytuł i przycisk są w nowej ramce `pyZh13nG4` (zIndex 3, nad rzeźbą); na Tablecie ramka ma 56% szerokości (jak wcześniej podtytuł), na Phone padding subtextu 20/203/0/0, a podtytuł stałe 116 px (to samo łamanie). Na Desktopie blok nagłówka przesunął się ok. 36 px w górę (jest wyśrodkowany pionowo).
- **2026-12-10 - Usunięty podtytuł „on Humans, Animals and the Earth”** (prośba Piotra), nagłówek hero w tym samym miejscu co przed dodaniem przycisku: ramka subtext `QFf3pVhP7` ma stałą wysokość równą dawnej (D/T 33 px, Phone 65 px), przycisk wystaje pod nią (overflow visible na subtext i typo `OtWRtM33I`; nagłówki mają własne przycinanie). Przycisk zaczyna się tam, gdzie zaczynał się podtytuł (D: ramka 214 px, T: 56%, Phone: lewa krawędź), 16 px pod nagłówkiem (Phone 21 px).
- **2026-12-10 - Lista prac: maks. 3 zdjęcia w wierszu** (prośba Piotra, przy „Słonecznym Stworze” były 4): Repeat Gallery `xr54_1UhG` limit 3 → 2 (okładka + 2 z galerii) na wszystkich breakpointach. Żeby zniknęło akurat 3. zdjęcie (sloneczny-stwor-2, widok od tyłu), a 4. zostało, w CMS zamieniona kolejność Gallery „Słonecznego Stwora”: pozycje 2 i 3 (zdjęcie od tyłu jest teraz 3. w galerii, nadal na stronie projektu). Zasada dopisana w content-guidelines.md, framer-map.md i skillu `ewa-brand`.
- **2026-12-11 - Lista prac: pierwszy wiersz z jednym szerokim zdjęciem** (prośba Piotra, przy „Słonecznym Stworze”): w pierwszym wierszu listy na /prace zamiast 2 kwadratów z Gallery jest jedno zdjęcie (1. z Gallery) o szerokości 2 kafelków + gap (D/DL 248 × 120, T/P 160 × 76), więc wiersz zajmuje tę samą szerokość co wcześniej. Nowa warstwa `UEpKondT1` widoczna, gdy Item Index = 1; reszta wierszy bez zmian. Warunek po pozycji (tak sformułowana prośba: „pierwszy projekt na liście”) - po zmianie kolejności w CMS efekt przejdzie na nową pierwszą pracę.
- **2026-12-11 - Szerokie zdjęcie w 1. wierszu listy nie przycinane od dołu** (prośba Piotra): warstwa `UEpKondT1` ma pozycję obrazu „bottom” (wcześniej środek), więc przy kadrze 248 × 120 obcinana jest tylko góra zdjęcia (niebo), a dół (trawa, podstawa rzeźby) zostaje w całości. Wszystkie breakpointy.
- **2026-12-11 - Szerokie zdjęcie w 1. wierszu listy powiększone** (prośba Piotra: stwór trochę większy, dół można lekko przyciąć): Framer nie skaluje wypełnienia, więc kafelek `UEpKondT1` jest teraz ramką z przycinaniem, a zdjęcie siedzi w ramce `y80W90Tuu` o rozmiarze 130 % (wyśrodkowanej, wysuniętej 8 px pod dolną krawędź, na T/P 5 px). Stwór ok. 1,3× większy, widoczny w całości.
- **2026-12-12 - Tile button: warianty Outline i Filled** (prośba Piotra, wzór: ramka `jrXC9achw` na canvasie Works): w komponencie `ek4jHcxpT` dwa nowe warianty bez zaokrągleń (zgodnie z zasadą marki „no rounded corners”) - Outline (ramka Night, bez tła) i Filled (tło Night). Pigułka Default zostaje, bo używa jej /prace. Na Works do porównania 01/03 Outline, 02/04 Filled - do wyboru jednej wersji. Strzałka: zamiast `arrow-right small` ze wzoru użyta `arrow-right-condensed` (obrót 45°), bo `arrow-right small` ma kolor wpisany na stałe i w Filled zostawała czarna.
- **2026-12-12 - Kafelki Works: przycisk Outline na wszystkich** (wybór Piotra po porównaniu z Filled): 4 instancje „See the work” na Works mają wariant Outline. Wariant Filled zostaje w komponencie (nieużywany).
- **2026-12-12 - Pinezki w kafelkach Works w kolorze pinezki z mapy** (prośba Piotra): 4 pinezki przy miejscu (ramki `pin` z obrazkiem SVG) dostały nowy plik SVG: ten sam kształt co pinezka na mapie `locations-map (tiles)`, kolor #4F190C (było czarne). Rozmiar 10,8 × 14,4 bez zmian.
- **2026-12-12 - ED Official: preset Heading 4 z tagiem h4** (prośba Piotra): preset `tLQzcbNsH` (dawniej Body 3) i jego wariant mają tag h4 zamiast p; podtytuł hero Home „on Humans, Animals and the Earth” jest teraz h4 na wszystkich breakpointach. Wygląd bez zmian. Na tablicy Fonty etykieta „Body 3” → „Heading 4”, „<p>” → „<h4>”. Uwaga: podtytuł jako nagłówek jest semantycznie dyskusyjny (wraca przy porządkowaniu heading/body).
- **2026-12-12 - ED Official: osobny preset tekstu na przyciski „Button”** (prośba Piotra): nowy preset `hlV5_YYPM` (Instrument Sans 400, 14 px, 145 %, biel, p) z wartościami, które „View selected works” miał wpisane ręcznie - wygląd bez zmian. Podpięty w obu wariantach komponentu Intro Subtext. Przy podpinaniu trzeba było usunąć ręczny font z samego tekstu (inaczej zmiana kroju w presecie nie działała).
- **2026-12-12 - ED Official: „Read more” na presecie Button** (prośba Piotra: w tym samym stylu co przyciski): link „Read more” w About na Home (`dFlKp6nsT` + repliki T/P) przeszedł z Caption na Button - różnica tylko w interlinii (140 → 145 %) i odstępie liter (-0.02em → 0).
- **2026-12-12 - ED Official: preset Button 14 → 15 px** (prośba Piotra): sprawdzone na D/T/P w „View selected works” i „Read more” - nic się nie rozjechało (ramka label-wrap 24 px mieści tekst 21,75 px, ramka Read more 126 × 29 px mieści tekst 74 × 22 px). Podkreślenie „Read more” (stałe 76 px) nadal pokrywa tekst, ale wystaje już tylko 2 px zamiast 7.
- **2026-12-12 - ED Official: kolory tekstu tylko z tokenów Text Black / Text Grey** (prośba Piotra, stała zasada): czarne teksty (rgb 0/27/31, Night, czarny 80 %) → Text Black; wyszarzone (rgb 133, czarny 35-60 %, Night 60 %, biel 50 % w presecie Heading 4) → Text Grey. 10 presetów + 84 teksty, 0 ręcznych kolorów po skanie. Widoczne zmiany niewielkie: PL w stopce trochę jaśniejszy, „/” trochę ciemniejszy, meta prac na Projects o odcień jaśniejsze, Caption ciemniejszy (z 80 % czerni do Text Black). Pominięte: biel, czerwone etykiety Piotra na tablicy Fonty, pusty tekst Title rgb(228) w work-image-reveal (jasnoszary na zdjęciu, to nie jest „wyszarzony czarny”). Preset Caption ma teraz nazwę „Caption big”, jest też nowy „Caption small” `NPt4njGbH` (zmiany Piotra).
- **2026-12-12 - ED Official: podkreślenia i ikony przy czarnym tekście w kolorze Text Black** (prośba Piotra, rozszerzenie zasady kolorów): 3 linie-ramki dostały token Text Black. 6 ikon i linii z obrazków SVG dostało nowy plik z kolorem rgb(27,27,27) zamiast białego z filtrem Invert (albo #000 / #1f1f1f). Tokenu nie da się podpiąć do SVG we Framerze (test z var() w kodzie SVG nie zadziałał). Wygląd prawie bez zmian (czerń 0 → 27). Przy okazji zauważone: Body 1 ma teraz 36 px na Desktopie (zmiana Piotra, potwierdzona - zostaje; tablica Fonty poprawiona).
- **2026-12-12 - ED Official: podtytuł hero Home → „Explore Works”** (prośba Piotra: ten sam punkt startu od lewej). Warstwa `eBvZBRowr` (preset Button, Text Grey). Żeby lewa krawędź nie uciekła przy krótszym tekście: Desktop szerokość auto → stała 236 px (ramka wyśrodkowana w `subtext` `WBZmTzWqw`), Phone auto → 116 px (ramka wyrównana do prawej); Tablet bez zmian (56 %). Lewa krawędź: D 408 / T 335 / P 0 px w ramce subtext, jak wcześniej. Ramka subtext przycina zawartość (animacja wjazdu od dołu o 60 px), a nowy tekst ma ogonek „p” - dostała padding dolny 4 px na D/T/P, ogonek widoczny w całości. Stan zastany: na Tablecie początek tekstu jest pod zdjęciem rzeźby (tak było też ze starym podtytułem).
- **2026-12-12 - ED Official: „Explore Works” wyrównane do lewej krawędzi „& Sculpture”** (prośba Piotra; zastępuje stałe szerokości 236/116 px z wpisu wyżej). Ramka `subtext` `WBZmTzWqw` powtarza regułę ramki `heading-02` `iRHoJAOY3`: Desktop poziomy stos, środek, padding lewy 220 px, pole tekstu 498 px; Tablet to samo z paddingiem 239,04 px i polem 377 px; Phone wyrównanie do prawej, padding prawy 135 px, pole 215 px (bez max-width). Pole tekstu = szerokość tekstu „& Sculpture”, więc krawędzie zgadzają się przy każdej szerokości okna. **Po zmianie rozmiaru Heading 1 lub tekstu „& Sculpture” trzeba poprawić te szerokości.** Krawędź od strony: D 461 / T 336 / P 24 px. Na Tablecie „Explore” chowa się pod rzeźbą (tak samo jak „&”).
- **2026-12-12 - ED Official: lista na `/projects` (Grid i List) trzyma boczne paddingi przy skalowaniu - sprawdzone, bez zmian** (prośba Piotra). Test: chwilowa zmiana szerokości ramek breakpointów (Desktop 1700 / 1200, Tablet 1199 / 810, Phone 320) i screenshoty obu widoków, potem przywrócenie (1200 / 810 / 390, widok Grid). Wynik: szerokości płynne (1fr / 100 %), padding Desktop 40 px w sekcji `Ka5q2LxFK`, Tablet 24 i Phone 16 px w ramce `main`. Powyżej 1520 px sekcja ma limit szerokości 1520 px i jest wyśrodkowana - tak samo jak nawigacja (`navi-row`), intro i stopka, więc lista trzyma tę samą siatkę co reszta strony. Do sprawdzenia na podglądzie opublikowanej strony: zasłona hover w wierszu listy (`VQeNYxDrF`) wystaje 3000 px w obie strony i żaden rodzic jej nie przycina - jeśli na telefonie pojawi się przewijanie w bok, przyciąć `main` w poziomie.

- **2026-12-12 - ED Official: siatka na `/projects` na Tablecie ma 3 kolumny** (prośba Piotra). Prace są przypisane do kolumn polem CMS „Works column” (1-4), więc samo ukrycie 4. kolumny zgubiłoby jej prace. Nowe pole CMS **Works column (tablet)** `qpj73toNT` (1/2/3): prace z kolumn 1-3 zostały w swoich kolumnach, 6 prac z kolumny 4 rozdzielone po kolei (wg Order): Leżąca bogini → 1, Zwierzę → 2, Homo empathicus → 3, Ślad → 1, Owl Spirit → 2, Nowy gatunek → 3. Wynik 8 / 7 / 7 prac. Na Tablecie kolumna 4 ukryta, kolumny 1-3 filtrują po nowym polu; Desktop i Phone bez zmian. Kolejność na Tablecie można zmieniać w CMS w polu „Works column (tablet)”. Uwaga: nowa praca musi mieć ustawione oba pola kolumn (domyślnie tablet = 1). Screenshoty 810 i 1199 px OK.
- **2026-12-12 - ED Official: tymczasowa zasada maksymalnej szerokości treści 1600 px, na razie tylko w pasku nawigacji** (prośba Piotra). Wcześniej rząd z logo i hamburgerem miał max 1520 px, a kreska pod paskiem szła przez całą szerokość okna. Przez to na szerokich ekranach logo i hamburger były cofnięte względem kreski. Teraz w komponencie navi-top (oba warianty): `navi-row` max 1608 px (1600 + 2 × 4 px paddingu), kreska max 1600 px, wyśrodkowana w `navi-line-wrap`. Logo, hamburger i kreska mają wspólne krawędzie. Sprawdzone na Desktop 1200 (bez zmian, 40 px), 1700 (50 px) i 2000 px (200 px). Tablet i Phone bez zmian. Pozostałe sekcje (lista prac 1520 px itd.) jeszcze nie dostały tej zasady.
- **2026-12-12 - ED robocze: menu w navi-top - „Exhibitions” → „About”, „About” → „Press”** (prośba Piotra). Zmieniona kontrolka Button-label w instancjach nav-primary-button w komponencie navi-top `TResx8GqO`: `irKeFJFBu` (było Exhibitions) i `HjwH49EAE` (było About); wariant navi-closed przejął zmianę. Menu: Work · About · Press · Contact. Linki (kontrolka Link) nadal puste - podstrony About i Press jeszcze nie istnieją. Press zgodne z ustaleniami v3 („Publications / Press - publikacje i materiały prasowe”).
- **2026-12-12 - ED Official: strona projektowa „grafiki” `qrXREeJez` - 22 rysunki prac ze strony 404** (prośba Piotra). Źródło: tablica `DRAWINGS` w komponencie kodowym `ArtworkMorph404.tsx` w ED robocze (stan bazowy, bez animacji: tańca, mrugania, kropli itd.), te same ścieżki, grubości i krycia kresek. Każdy rysunek = ramka w wymiarach rysunku (np. Słoneczny Stwór 62 × 100, Stado 110 × 100), wypełnienie token **Night**, Styles → **Mask** z plikiem SVG (tryb alpha, contain). Kolor zmienia się więc samym wypełnieniem ramki. Nazwy ramek = tytuły z CMS Works (pole Title). Układ 6 w rzędzie, co 160 px. Przy zmianie rysunków w kodzie 404 ramki trzeba podmienić ręcznie.
  - **Poprawka (2026-12-12):** w pierwszej wersji kreski na krawędziach były przycięte (np. Słoneczny Stwór u góry i dołu), bo ramka = viewBox z kodu, a kreska wychodzi poza ścieżkę o pół grubości. Nowe SVG mają ciasny viewBox liczony z punktów ścieżek + pół grubości kreski + 0,6 px zapasu; ramki dostały nowe wymiary (np. Słoneczny Stwór 63 × 105, Stado 107 × 79, Kłos 110 × 101). Przy dodawaniu kolejnych rysunków liczyć margines tak samo.
- **2026-12-12 - ED Official: top-bar chowa się przy scrollu w dół i wraca przy scrollu w górę** (prośba Piotra). Instancja navi-top „top-bar” w szablonie Navi-Footer (`k71iw8WZV` + repliki na 4 pozostałych breakpointach szablonu): **absolute → fixed** (piny T/L/R = 0, 100 %, z-index 10), Appear **In View → Scroll Direction** (`onScrollDirection`, replay). Wygląd chowania bez zmian: Y −40 px + opacity 0, 0,4 s, ease 0.44/0/0.56/1. Wcześniej pasek przewijał się ze stroną i wracał dopiero na samej górze. Canvas sprawdzony; test przewijania na żywej stronie czeka na publikację. Do obserwacji: pasek nie ma tła, więc w połowie strony pojawi się nad treścią (zdjęciami) - może być potrzebne tło.
- **2026-12-12 - ED Official: kolor top-bara zależny od sekcji (w toku, do dokończenia w UI).** Prośba Piotra: na ciemnych sekcjach (Hero, About) logo i hamburger białe (wariant **Navi white** `UM2pca82o`), na jasnych czarne (**Navi black** `X9aezXAzQ`). Top-bar siedzi w szablonie **Navi-Footer** (`eXZyJj6ik`), więc cele scrolla muszą być zmiennymi szablonu. Dodane: zmienne szablonu typu Scroll Section **„Navi czarny od sekcji”** `XduP5DTch` i **„Navi biały od sekcji”** `rLcI9sQ1s`; na Home `About + sticky-scope` (`cMqXr8Vbj`) dostał ID `about-scope` i scroll target. API Framera nie pozwala wpiąć zmiennej szablonu jako celu efektu „scroll variant” ani ustawić wartości Scroll Section na stronie, więc sam efekt Piotr ustawia ręcznie (top-bar → Effects → Variant, trigger Scroll Section; na Home: czarny od `work` / Scroll runway, biały od `about-scope`). Stopka (szary token Line) - do decyzji, czy też czarny wariant.
  - **Aktualizacja (2026-12-12):** Piotr ustawił efekt ręcznie w UI - działa. Przejście między wariantami navi-top (Navi white ↔ Navi black) zmienione z tween 1,2 s (ease 0.8,0,0.2,1, wyglądało jak opóźnienie) na **natychmiastowe** (`transition: { type: false }` na obu wariantach).
- **2026-12-12 - ED Official: grafiki 404 jako komponenty z przełącznikiem grubości linii** (prośba Piotra). 22 ramki na stronie „grafiki” `qrXREeJez` zamienione na instancje 22 komponentów **„Grafika · <tytuł>”** (np. Słoneczny Stwór `ObQX77MSU`). Każdy komponent ma warianty **50% / 75% / 100% / 150% / 200% / 300%** = jeden przełącznik (Variant) zmienia grubość wszystkich kresek proporcjonalnie (każda kreska × ten sam mnożnik), oraz zmienną **Kolor** (domyślnie token Night) pod wypełnieniem. Technika: ramka z wypełnieniem + Styles → Mask z SVG; każdy wariant ma własny SVG z przemnożonymi `stroke-width`. Wspólny viewBox dla wszystkich wariantów z marginesem pod 300% (żeby nic się nie przycinało i grafika nie skakała przy zmianie), więc przy 100% wokół rysunku jest kilka px więcej powietrza niż wcześniej. Dlaczego nie suwak: Framer pozwala podpiąć grubość kreski tylko 1:1 do zmiennej (bez mnożenia), a kreski w rysunkach mają różne grubości - suwak by je wyrównał.
- **2026-12-12 - ED Official: „Grafika · Singers from Cered” bez linii ziemi** (prośba Piotra). Usunięta kreska pod postaciami we wszystkich 6 wariantach grubości; viewBox przycięty do samych postaci (rozmiar 114 × 73 → 98 × 70, instancja na stronie „grafiki” też). Rysunek w kodzie 404 w ED robocze bez zmian (nadal z linią).
- **2026-12-13 - ED Official: „Grafika · Stado” w nowym układzie** (prośba Piotra, wg screena). Duży dzik po lewej, dwa małe po prawej w rzędzie, stopy na jednej linii, bez kreski ziemi. Wszystkie 6 wariantów grubości podmienione; rozmiar 113 × 85 → 179 × 56. Na stronie „grafiki” Leżąca bogini, Wszechkarmicielka i Płanetnik przesunięte o 80 px w prawo, żeby nie nachodziły na szersze Stado. Rysunek w kodzie 404 w ED robocze bez zmian.
  - **Poprawka (2026-12-13):** każdy dzik odbity lustrzanie, więc stado idzie w lewo (ryjkiem w lewo); układ, rozmiar i odstępy bez zmian.
- **2026-12-13 - ED Official `/projects`: nowa sekcja „Locations”** `sB2PiVwIF` pod listą projektów (prośba Piotra): `<section>`, szerokość fill, wysokość 100vh, tło `rgba(224, 219, 210, 0.4)` (#E0DBD2 40 %, kolor wpisany ręcznie - w projekcie nie ma takiego tokenu). Na Tablet/Phone tło jest wcięte o 24 / 16 px, bo boczny padding daje tam kontener `main`, nie sekcje.
- **2026-12-13 - zasada: `main` bez paddingów** (Piotr). Na `/projects` w ED Official `main` (`xOk9Itpre`) miał na Tablet/Phone padding 24 / 16 - usunięty; paddingi przeniesione do sekcji: Intro-section `80px 24px 0 24px` / `80px 16px 0 16px`, Projects i Locations `0 24px` / `0 16px` (Desktop bez zmian, 40). Tło Locations idzie teraz od krawędzi do krawędzi na wszystkich breakpointach. Grafiki w intro (Słoneczny Stwór, Stado) są pozycjonowane absolutnie, więc po zmianie dostały piny lewy / prawy 24 (Tablet) i 16 (Phone), żeby zostały tam, gdzie były. Home `main` (`s4sW0h3St`) już miał 0.
- **2026-12-13 - ED Official: „Grafika · Słoneczny Stwór” z mniejszym marginesem góra/dół** (prośba Piotra: ok. 12 px). viewBox we wszystkich 6 wariantach `-4 -5 69 111` → `-4 -3.2 69 107` (szerokość bez zmian); rozmiar komponentu 69 × 111 → 69 × 107. Instancja w intro `/projects` (`yOAI03oU_`, wariant 50 %) 247 × 402 → 247 × 383: margines ok. 12,5 px u góry i 13 px u dołu. Przy 300 % obrys grzywy dochodzi prawie do krawędzi, ale się nie przycina.
- **2026-12-13 - ED Official `/projects`: znaczniki scrolla w grupie** (prośba Piotra). Ramki `switch-line-show` i `switch-line-hide` (cele efektu kreski `bar-line` pod przełącznikiem widoku) przeniesione do nowej ramki `scroll-markers` `OiIJwYL_Y` w `main` (absolutna, góra/dół 0, szer. 1 px, ukryta, bez kliknięć). ID znaczników bez zmian, efekt nadal na nie wskazuje, pozycje identyczne na D/T/P.
- **2026-12-13 - ED robocze `/prace` (Locations v3): animacje pinezek TYMCZASOWO wyłączone** (prośba Piotra; poprzednia sesja zaczęła i nie skończyła - w projekcie nic nie było jeszcze zmienione). W komponencie **locations-map (tiles)** `nOWlx9rUb` wszystkie 32 ramki `pin: …` (4 pinezki × 8 wariantów) mają transition **Instant**: pinezka pojawia się i znika od razu, bez spadania i unoszenia. Pozycje (Y 47 / 49 / 51 %) i opacity zostały, więc po przywróceniu ruch wróci taki jak był. Reszta wariantu (przenikanie rycin, tween 0,6 s) bez zmian.
  - **Jak przywrócić:** w 4 wariantach „z pinezką” pinezka własnej pracy (opacity 1) - tween **0,8 s**, ease **[0.22, 1, 0.36, 1]**, delay 0: Herd `Sov9wX1QJ`, Słoneczny Stwór `Aw0L7tnbEhDImHvpuL`, Kłos `TAjUnv7z2n65MaSiYR`, Pełzacze `HiDpOiqJthfpEGIZpC`. **Wszystkie pozostałe 28** ramek `pin: …` - tween **0,3 s**, ease-in **[0.4, 0, 1, 1]**, delay 0. Najpierw 4 pinezki w wariancie Herd (primary: `Sov9wX1QJ`, `hDImHvpuL`, `n65MaSiYR`, `hfpEGIZpC`), potem nadpisania w replikach.
  - **Przywrócone (2026-12-13, prośba Piotra „ok przywróć”):** wszystkie 32 ramki `pin: …` mają znów dawne przejścia - 4 pinezki własnej pracy tween 0,8 s [0.22, 1, 0.36, 1], pozostałe 28 tween 0,3 s [0.4, 0, 1, 1]. Stan jak przed wyłączeniem.
- **2026-12-13 - ED Official `/projects`: komponent kafelka „Locations tile” `U5tFslXt5`** (prośba Piotra). 4 kafelki ułożone przez Piotra luzem na canvasie strony Projects (poza breakpointami: Herd, Słoneczny Stwór, Kłos, Pełzacze) zamienione na instancje jednego komponentu, wygląd bez zmian (sprawdzone na screenie). Zmienne: Number `wTFB7IRSf`, Material `g9OUfquZf`, Title `zY9AxGHVS`, Location `QpjR4sT0o`, Location link `SyrjXMX0W` (link, nowa karta; puste = bez linku, np. Słoneczny Stwór), See the work link `zQJ_q4MXD` (przekazany do kontrolki Link przycisku Tile button), Graphic `y4ZzCEdfM` (obraz). aria-label linku lokalizacji liczony z tytułu: „Open <Title> location in Google Maps (opens in a new tab)”. Warianty: **Default** `DIpVA1LJK` (ramka 1 px token Line, padding 28) i **No border** `sOO6Gp3fz` (bez ramki, padding dolny 36) - tak był zrobiony kafelek Herd. Grafika: rysunki miały różne rozmiary i miejsca, więc każdy dostał nowy plik SVG 502 × 349 (cały kafelek) z rysunkiem w dawnym miejscu; warstwa grafiki jest przypięta do prawego górnego rogu. **Nowa grafika do kafelka = SVG 502 × 349 z rysunkiem po prawej**, inaczej się rozciągnie lub przytnie. Komponent w Assets → Components → Projects.
- **2026-12-13 - ED Official `/projects`, Locations: diagnoza „mapa nie zmienia się przy wjeździe tile 2”** (pytanie Piotra; tylko diagnoza, nic nie zmienione).
  Ustawienia są poprawne (tile2 → Variant 2, warianty mapy się różnią, ramki mają elementId i scroll target). Przyczyna to **moment** przełączenia:
  przy Scroll Variant „on scroll target” z **progiem 0** cel staje się aktywny dopiero, gdy jego **górna krawędź dojdzie do górnej krawędzi ekranu**,
  i jest aktywny tylko, dopóki zasłania tę linię (tak samo liczyliśmy znaczniki w ED robocze, zob. framer-map.md). Kafelek wjeżdża od dołu ekranu,
  więc mapa zmienia się dopiero ok. jeden ekran później, gdy kafelek prawie wyjeżdża górą - i tylko na 349 px scrolla. Potem jest 600 px przerwy (gap),
  której żaden cel nie pokrywa, więc mapa wraca do wariantu domyślnego (Variant 1, Herd). Efekt: wygląda, jakby przy wjeździe tile 2 nic się nie działo.
  **Propozycja poprawki (czeka na zgodę Piotra):** cele bez przerw i zaczynające się wcześniej - gap ramki tiles 600 → 0, a ramki tile 2-4 dostają
  padding górny 600 (wys. auto), więc każda ramka zaczyna się 600 px nad swoim kafelkiem i styka z poprzednią; dopisać tile1 → Variant 1. Mapa zmieni się,
  gdy kafelek jest ok. 600 px pod górą ekranu (przy typowym ekranie ok. 900 px: w dolnej części ekranu, zaraz po wjeździe), i zostanie do następnego kafelka.
  Wygląd kafelków bez zmian. Alternatywa: osobne niewidoczne znaczniki (jak w ED robocze), jeśli moment ma być dokładnie dostrojony.
- **2026-12-13 - ED Official `/projects`, Locations: tytuł sticky nad mapą + poprawka momentu zmiany mapy** (zgoda Piotra „tak”). Tytuł i image w jednej ramce
  sticky `xvrSBsd1Q` (100vh): image 80 %, tytuł wypełnia resztę; mapa wyśrodkowana w pionie (piny top 142 / bottom 141 przycinałyby ją przy 80 %).
  Scroll: gap tiles 600 → 0, tile 2-4 padding górny 600, dopisane tile1 → Variant 1. Piotr w międzyczasie ustawił próg efektu na 1 - przywrócony **0**,
  bo na nim opiera się wyliczenie paddingu (zachowanie przy 0 sprawdzone wcześniej w ED robocze). Do sprawdzenia w Preview przez Piotra.
- **2026-12-13 - ED Official `/projects`, Locations: mapa na środku ekranu, tytuł 60 px nad nią** (prośba Piotra: mapa wyśrodkowana względem całego ekranu,
  tytuł podąża za jej górną krawędzią przy skalowaniu). Tytuł przeniesiony do ramki image (stos pionowy, środek, gap 60) nad mapę, pod mapą pusty spacer 48 px
  (= wysokość tytułu) - dzięki niemu środek mapy = środek ekranu. image na 100 % ramki sticky; pusta ramka „section heading” usunięta. Zastępuje układ 80 / 20.
- **2026-12-13 - ED Official `/projects`, Locations: usunięta ramka „title + image”** (zgoda Piotra). Była zbędna po rezygnacji z układu 80 / 20. Jej ustawienia
  (stos pionowy, środek, do lewej, gap 40) przeszły na ramkę sticky `xvrSBsd1Q`; tytuł, map frame i spacer są bezpośrednio w niej. Działanie bez zmian.
  Uwaga: ryciny w komponencie map frame mają 130 % × 150 % i komponent nie przycina zawartości, więc miękkie brzegi rycin wychodzą poza ramkę mapy
  (to nie wynik usunięcia ramki - przycinanie rodzica tego nie zmienia, sprawdzone).
- **2026-12-13 - Locations tile bez ramek** (prośba Piotra: „kafelki w sekcji locations bez ciemnych ramek”; kafelki są już w sekcji Locations `sB2PiVwIF` na D/T/P). Usunięta ramka 1 px (token Line) z wariantu Default `DIpVA1LJK`, więc żaden kafelek nie ma ramki. Warianty Default i No border różnią się teraz tylko dolnym paddingiem (28 / 36 px). Przy okazji: warstwa grafiki `Jp1TJqwEc` była odpięta od zmiennej Graphic (wszystkie kafelki pokazywały Kłos) - podpięta z powrotem, każdy kafelek ma znowu swój rysunek.
- **2026-12-13 - ED Official `/projects`, Locations: mapa 20 px poniżej środka ekranu** (prośba Piotra). Ramka sticky `xvrSBsd1Q` dostała padding górny 40 px
  (stos wyśrodkowany, więc 40 px u góry = przesunięcie o 20 px w dół). Tytuł dalej 40 px (gap) nad mapą. Inne przesunięcie = padding górny 2 × tyle px.
- **2026-12-13 - ED Official: logo w pasku navi-top linkuje do strony głównej** (prośba Piotra). Ramka `Nav-logo` (`xeSFL77uw`) w komponencie navi-top (`kXt1_NbzS`) miała tylko aria-label „Ewa Dąbrowska, home”, bez linku. Dostała link `/` i kursor „pointer” w wariancie Navi white; Navi black (`X9aezXAzQxeSFL77uw`) dziedziczy. Jedyna instancja paska to `top-bar` w szablonie Navi-Footer, więc działa na każdej stronie i breakpoincie. Wygląd bez zmian (screenshoty 5 breakpointów szablonu).
- **2026-12-13 - ED Official, Home: tło po bokach hero = kolor hero** (zgłoszenie Piotra, poprawił sam we Framerze). Na szerokich ekranach hero `m7co9cwAL` (maxWidth 1680, bez własnego wypełnienia) nie wypełnia całej szerokości, więc po bokach widać tło pod spodem. Ma być ten sam szary co hero: token **Night** (#1B1B1B) na kontenerze Main `s4sW0h3St` (stan odczytany 13.12), nie czarny Ink. Zasada: tła za sekcjami o ograniczonej szerokości z tokenu sekcji, nie wpisane ręcznie.
- **2026-12-14 - ED Official: „Grafika · Słoneczny Stwór” - cieńszy zewnętrzny obrys grzywy** (prośba Piotra: „najgrubsza kreska” ma być jak okoliczne). Falisty obrys grzywy miał 2,7 (przy 100 %), teraz **1,62** = jak wewnętrzny okrąg grzywy obok. Podmienione maski SVG we wszystkich 6 wariantach (proporcjonalnie: 50 % 0,81 · 75 % 1,215 · 100 % 1,62 · 150 % 2,43 · 200 % 3,24 · 300 % 4,86), reszta kresek i viewBox bez zmian. Zmiana widoczna we wszystkich instancjach (m.in. intro `/projects` `yOAI03oU_`). Rysunek w kodzie 404 w ED robocze bez zmian.
- **2026-12-14 - ED Official `/projects`, intro: Słoneczny Stwór i Stado jako edytowalne wektory** (prośba Piotra: „w edytowalnym SVG”). Instancje komponentów „Grafika · Słoneczny Stwór” (`yOAI03oU_`) i „Grafika · Stado” (`N99T2itDc`) - obrazki z maską SVG - usunięte ze strony, w ich miejscu natywne wektory Framera (każda kreska to osobna ścieżka z obrysem, kolor token **Night**, końcówki zaokrąglone): ramka **Słoneczny Stwór** `WheF2hMkF` z wektorem `FsIqu9jCc` (247 × 383, 37 ścieżek z nazwami: obrys grzywy, promienie, okrąg, twarz, oczy, nos, usta, tułów, fale) i ramka **Stado** `tXRDEnB9y` z wektorem `kp_KWRP8Q` (345 × 112, grupy „Dzik duży”, „Dzik mały 1”, „Dzik mały 2”, po 24 ścieżki). Ramki mają te same piny co dawne instancje (absolutne, bottom / center), więc grafiki są w tym samym miejscu; wygląd i grubości kresek = dawny wariant 50 % (z cieńszym obrysem grzywy z tego samego dnia). Wektor Framera nie skaluje się z ramką i nie przyjmuje `scale`, więc na **Phone** ramka Słonecznego Stwora ma skalę 0,42 (punkt odniesienia: dół, środek) zamiast mniejszego rozmiaru; Tablet: ramka 244 px, wektor 247 px. Komponenty „Grafika · …” zostają w Assets (używane na stronie „grafiki”). Uwaga: na Phone duży dzik nachodzi na Słonecznego Stwora - tak było też przed zmianą.

## 2026-12-15 - Pinezki 2–4 spadają chwilę po zmianie obrazka

- Decyzja Piotra: obrazki zmieniają się jak dotąd (Scroll variant), pinezka spada chwilę po zmianie.
- Realizacja (bez nowych elementów): pinezki Słoneczny `LaV5DKJaj`, Kłos `rLVHG2MJR`, Pełzacze `Z3e7CfwP6` w wariantach przed swoim obrazkiem mają opacity 0 i centerAnchorY 49.9% (uniesione), od swojego wariantu w górę 1 i 55.06%. Przejście: tween ease [0,0,0.2,1], 0.6 s, opóźnienie 0.3 s.
- Przy scrollu w górę pinezka znika razem ze swoim obrazkiem. Do sprawdzenia w podglądzie (wymaga zalogowania Piotra w przeglądarce Claude).

## 2026-12-15 - Łagodniejsza zmiana obrazków mapy

- Piotr: zmiana obrazków była za szybka i gwałtowna. Przejście wariantów map frame zmienione ze spring 0.8 s (bounce 0.1, opóźnienie 0.2 s) na tween ease-in-out [0.45,0,0.55,1], 1.4 s, bez opóźnienia (we wszystkich 5 wariantach).
- Pinezki 2–4 dopasowane: 0.7 s, opóźnienie 0.9 s, żeby spadały, gdy nowy obrazek jest już prawie widoczny.

## 2026-12-15 - Pinezki znikają szybciej niż obrazek

- Piotr: pinezki mają zanikać trochę szybciej niż obrazek mapy. Każda pinezka jest widoczna tylko w swoim wariancie; w pozostałych ma opacity 0 i przejście 0.5 s bez opóźnienia (obrazek przenika się 1.4 s).
- Przed swoim wariantem pinezka jest uniesiona (centerAnchorY 49.9%), po nim zostaje na miejscu (55.06%) i tylko gaśnie. Pojawienie: pinezka 1 - 0.6 s bez opóźnienia, pinezki 2–4 - 0.7 s z opóźnieniem 0.9 s.

## 2026-12-15 - Ostatni kafelek kończy się na środku ekranu

- Piotr wybrał wersję dokładną (50vh). Mapa jest sticky do końca sekcji, więc o miejscu ostatniego kafelka decyduje odstęp pod nim.
- tile 4 `QMnQqNo52`: padding 600/0/0/0, wysokość stała 774.5 px (600 + pół kafelka 174.5), wyrównanie do góry, overflow visible - środek kafelka wypada na dolnej krawędzi ramki. Pod nią spacer `Of71Gj26a` o wysokości 50vh (Framer nie przyjmuje calc). Efekt: środek kafelka na środku ekranu przy każdej wysokości ekranu, na wszystkich breakpointach. Wcześniej dolny padding 340 px.
- (2026-12-15, cd.) Piotr: pinezki mają znikać wcześniej. Zanikanie skrócone do 0.25 s z ease-out [0,0,0.2,1] (wcześniej 0.5 s ease-in), więc pinezka gaśnie od razu na początku zmiany obrazka. Jeszcze wcześniej (przed zmianą obrazka) wymagałoby osobnego wyzwalacza scrolla.

## 2026-12-15 - Zatrzymanie sekcji po ostatnim kafelku

- Piotr: po dojechaniu ostatniego kafelka sekcja ma jeszcze chwilę stać w miejscu podczas scrolla.
- Kafelek Pełzacze przeniesiony do ramki `fxEDoUXzu` (100vh, sticky top 0, kafelek wyśrodkowany) w tile 4; pod nią `c9ZHhaq5e` 300 px = długość zatrzymania (zmień wysokość, by wydłużyć/skrócić). Spacer 50vh `Of71Gj26a` usunięty - sekcja kończy się razem z zatrzymaniem. tile 4: stos pionowy, padding góra 175 (odstęp od Kłosa ok. 600 px przy typowym ekranie, na wyższych ekranach trochę większy).
- Framer przyjmuje sticky top tylko w px, dlatego środek ekranu daje ramka 100vh.
- Żeby sticky działał, ramki `tiles` `sAbBP7wMc` i `text` `TaKRtC7tX` mają overflow visible (wcześniej clip).
- (2026-12-15, cd.) Piotr: mniejsze opóźnienie pojawiania się pinezek 2–4 - z 0.9 s na 0.4 s (spadanie 0.7 s bez zmian).
- (2026-12-15, cd.) Piotr: odstęp między kafelkami 1000 px (wcześniej 600). tile 2 i tile 3 padding góra 1000, tile 4 575 (+ wyśrodkowanie w ramce 100vh ≈ 1000 przy typowym ekranie). Skutek: zmiana mapy i pinezki następuje, gdy kolejny kafelek jest ok. 1000 px pod górą ekranu, czyli zwykle zanim wjedzie na ekran.
- (2026-12-15, cd.) Piotr: każda ramka tile ma 100vh, a pusta przestrzeń jest pod kafelkiem, nie nad nim (wzór: projekt „M02 G 63 Effects copy”, ramka text - tylko podgląd, bez zmian). tile 1–3: height 100vh, padding 0, stackAlignment start. tile 4: padding 0, zostaje ramka sticky 100vh z kafelkiem na środku + 300 px zatrzymania. Ramka `tiles` `sAbBP7wMc` miała na Desktopie stałą wysokość 5022 px (kafelki się przesuwały) - ustawiona na auto.
- (2026-12-15, cd.) Piotr: obrazek mapy (i pinezka) zmienia się, gdy kafelek wjeżdża od dołu. Lista Scroll variant przesunięta: tile1→V2, tile2→V3, tile3→V4 na wszystkich breakpointach.
- (2026-12-15, cd.) Piotr: prędkość przejścia między obrazkami jak we wzorze „M02 G 63 Effects copy” (komponent image): spring 0.8 s, bounce 0.1, opóźnienie 0.2 s we wszystkich 5 wariantach map frame (zastępuje tween 1.4 s). Różnica wobec wzoru: we wzorze nowy obrazek nakłada się na poprzedni (stare warstwy zostają widoczne), u nas poprzedni jednocześnie gaśnie.
- (2026-12-15, cd.) Piotr: grafiki w kafelkach Locations za jasne. W SVG (kreska #1F1F1F) przezroczystość grupy podniesiona z 0.2 na 0.35 - nowe pliki wgrane i ustawione w kontrolce Graphic 4 kafelków na wszystkich breakpointach (komponent bez zmian). Stare pliki do ewentualnego cofnięcia: Herd 969u2WoN6wpYoTF7OzVcLBln6UE, Słoneczny TpTQlp6pTDRsjcXQSmMKByif3I0, Kłos rbwF87PNoEkasfYsf0H5bzU2IE, Pełzacze xWHbeqydjft0lzO1SP6RX0Kyr7k. Nowe: DbhmF8gL6qg7fGUDlxVaMA2M0, DmXJMoYicEtxMcHMMQAsncQ5M, 3v37xi9CZge322272TapWsiZY, 4k0kk6fV0G4S6sT28zBFGzy8aM.

## 2026-12-15 - Grafiki kafelków jako komponent SVG z wariantami

- Piotr: grafika w każdym kafelku ma być komponentem SVG z wariantami (każdy wariant inna grafika), ułożonym absolutnie na kafelku.
- Nowy komponent **tile graphic** `ToV51AwcH` (502 × 349): warianty Herd `vKL7bIgqM`, Słoneczny Stwór `ANohPeMnl`, Kłos `GJBbadbYk`, Pełzacze `RL4Y7lpMY`. W środku 4 warstwy SVG (krycie kreski 35%), w każdym wariancie widoczna jedna.
- W komponencie Locations tile `U5tFslXt5` dodana instancja `sopXkqx8f` (absolute, prawy górny róg, 502 × 349, pod treścią) i kontrolka **Grafika** `EiGaaPBIj` (wybór wariantu). Kafelki 01–04 mają ustawione swoje warianty na wszystkich breakpointach.
- Stara ramka „work graphic” `Jp1TJqwEc` (obrazek z kontrolki Graphic) ukryta, nie usunięta; kontrolka Graphic została, ale nie jest używana.

## 2026-12-15 - Kafelki skalują się proporcjonalnie

- Zasada (zgoda Piotra): o rozmiarze kafelka decyduje tylko szerokość, reszta skaluje się w proporcji.
- Instancje kafelków 01–04 (Desktop i Tablet): aspectRatio 1.438 (502:349) zamiast stałej wysokości. Na Phone proporcja wyłączona (stałe 349 px), bo kolumna kafelków ma tam tylko ok. 155 px - do rozwiązania osobno.
- Komponent tile graphic: warianty 274 × 349 px (Piotr przyciął do prawej części; 274 zamiast 268, żeby nie uciąć pyska dzika). SVG przycięte viewBox="228 0 274 349", warstwy SVG 100% × 100%.
- Instancja grafiki w kafelku `sopXkqx8f`: absolute, prawy dolny róg, szerokość 54.6% kafelka, aspectRatio 0.785 - zmniejsza się razem z kafelkiem bez zniekształceń.
- (2026-12-15, cd.) Piotr: górny rząd kafelka („01 / 04” i materiał) nie dopasowywał się do szerokości. Ramka „top” `MOBOElp5g` w komponencie Locations tile miała stałe 446 px - teraz 100% (w obu wariantach), rząd space-between rozciąga się na całą szerokość kafelka.
- (2026-12-15, cd.) Piotr: pinezki - opóźnienie 2–4 z 0.4 na 0.2 s, spadanie wszystkich z 0.6/0.7 na 0.5 s, wysokość spadania mniejsza: pozycja uniesiona centerAnchorY 51.9% (ok. 25 px nad miejscem, wcześniej 49.9% ≈ 40 px).
- (2026-12-15, cd.) Pinezka na mapie Pełzacze lądowała w innym miejscu, bo warstwa „4 Pełzacze" ma teraz szerokość 186% (Piotr), a nie 162.9%. Pinezka `Z3e7CfwP6` dostała centerAnchorX 26.04% (= 29.73% × 162.9/186) we wszystkich wariantach - na ekranie ląduje w tym samym miejscu co pozostałe. Przy zmianie szerokości warstwy trzeba przeliczyć ten procent.

## 2026-12-15 - Sekcja rusza, gdy ostatni kafelek zniknie

- Piotr: zamiast zatrzymania ostatniego kafelka na środku sekcja Locations ma ruszyć dopiero, gdy ostatni kafelek zniknie za górną krawędzią ekranu.
- Usunięte ramki `fxEDoUXzu` (sticky 100vh) i `c9ZHhaq5e` (300 px zatrzymania). Kafelek Pełzacze wrócił do tile 4 (szerokość 76% / Tablet 100%), pod nim spacer `Z9WQGTWHJ` 100vh. Mapa jest sticky do końca kolumny, więc puszcza dokładnie wtedy, gdy dolna krawędź kafelka minie górę ekranu.
- `tiles` i `text` z powrotem overflow clip (sticky kafelka już niepotrzebny).

- 2026-12-15 - Kafelki Locations: proporcja 3 : 2 (aspectRatio 1.5, było 1.44) na Desktop i Tablet; Phone bez zmian (stała wysokość 349px, układ telefonu do ustalenia). Grafika w komponencie Locations tile: szerokość 52.3% (= 0.785 / 1.5), żeby przy wysokości 100% trzymała proporcje. Powód: prośba Piotra o ładniejsze proporcje.

- 2026-12-15 - Grafiki w kafelkach Locations w kolorze stylu „Colors/Night” (qx5IP1e3g) z regulowanym kryciem. Framer nie pozwala przekolorować warstwy SVG stylem koloru, więc w komponencie „tile graphic” jest teraz jedna ramka „graphic” (alZ8MvF7n): wypełnienie Night + maska z pliku SVG grafiki (osobny plik w każdym wariancie, maska alpha). Stare warstwy SVG (BCkcXoRt6, o5LDd_LpY, plOCWe2Hv, b0SKOhQxy) są ukryte. Krycie: zmienna „Opacity” w „tile graphic” (gbLLnPIPp, domyślnie 0.35) i zmienna „Krycie grafiki” w „Locations tile” (QxWpwYc7n, domyślnie 0.35) - można je zmieniać w każdym kafelku osobno albo zmienić wartość domyślną dla wszystkich. Powód: prośba Piotra.

## 2026-12-15 - ED Official `/projects`, intro (Tablet): cieńsze linie wektorów
- Decyzja (prośba Piotra): na breakpoincie Tablet grubość linii w Słonecznym Stworze i Stadzie: 2.3 px → 1.8 px (37 ścieżek Stwora), 2 px → 1.66 px (23 ścieżki Stada). Ścieżki 2.1 px bez zmian. Desktop (2.3 / 2.1 / 2) i Phone bez zmian.
- Zmiana tylko jako override replik Tablet (`eVsIWaTfQ<id ścieżki>`).

## 2026-12-15 - ED Official, Home hero (Phone): napisy wyrównane do lewej
- Decyzja (prośba Piotra): na Phone „Land-Art”, „& Sculpture” i „Explore Works” nie przesuwają się przy zmianie szerokości ekranu. Ich stacki (`heading-01` `VmutxADdi`, `heading-02` `iRHoJAOY3`, `subtext` `WBZmTzWqw` w `typo` `tDQIwBjha`) miały rozkład „end” z prawym paddingiem (181 / 135 / 135) i min/max szerokości 358-400 px, więc tekst jechał razem z prawą krawędzią. Teraz: rozkład „start”, lewy padding 13 / 16 / 16 px, bez prawego paddingu i bez min/max szerokości.
- Przy 390 px wygląd bez zmian (te same pozycje). Sprawdzone przy 340 / 390 / 500 px - pozycje stałe. Desktop i Tablet bez zmian (tylko override replik Phone).

## 2026-12-15 - ED Official: „Back to top” na `/projects` przewija na górę strony zamiast przenosić na Home
- Problem (zgłoszenie Piotra): przycisk w stopce szablonu Navi-Footer miał na sztywno link `/`, więc na `/projects` przenosił na Home.
- Decyzja: nowa zmienna szablonu **Back to top link** (`FBzsbSnLS`, typ link), przycisk `axbVNZODY` (wszystkie breakpointy szablonu) bierze z niej link, z płynnym przewijaniem. Wartości na stronach: Home `/`, Projects `/projects#projects-intro` (górna sekcja Intro).
- Każda nowa strona na tym szablonie musi mieć ustawioną tę zmienną (Strona → ustawienia szablonu → Back to top link).
- Bez kodu. Do sprawdzenia w Preview przez Piotra (przeglądarka Claude nie była zalogowana do Framera).

## 2026-12-15 - ED Official `/projects`, intro (Desktop): grubości linii jak na Tablet
- Decyzja (prośba Piotra): Desktop ma te same grubości co Tablet - Słoneczny Stwór 1.8 px, Stado 1.66 px i 2.1 px. Zmienione wartości główne (Desktop), Tablet dziedziczy te same. Phone bez zmian (jego dotychczasowe grubości przypięte jako override).

## 2026-12-16 - ED Official `/projects`, Locations: limit rozmiaru mapy na szerokich ekranach
- Decyzja (prośba Piotra): mapa (instancja `sfWs_OIYt`) nie rośnie powyżej **740 px szerokości** (ok. 480 px wysokości przy proporcji 1,54). Ustawione jako maxWidth na Desktop; szerokość dalej 56 %, więc do ok. 1400 px ekranu nic się nie zmienia, a powyżej mapa zostaje w tym rozmiarze.
- Powód: na 1600 px mapa (z wystającymi rycinami) sięgała prawie do dolnej krawędzi ekranu; 1400 px wyglądało dobrze, więc limit = rozmiar mapy przy 1400 px.
- Phone: limit zdjęty (override), żeby nie zwężał mapy na szerokich telefonach. Tablet i tak nie dochodzi do 740 px. Pinezki są w komponencie przypięte procentowo, więc zostają w tych samych miejscach rysunków.
- Zmiana limitu: Framer → Projects → Locations → map frame → Max Width.

## 2026-12-16 - ED Official, Locations: pinezka obraca się na wszystkich breakpointach
- Decyzja (Piotr: „pinezka wszedzie obrot”): w komponencie map frame `R9mXNEqJ8` pinezki w wariantach Desktop/Tablet (Start, V1–V4) dostały tę samą animację co na Phone: obrót wokół osi pionowej (perspektywa 400 px, ukryta -180°, opacity 0, bez przejścia przy chowaniu; pokazana 0°, 0,6 s, opóźnienie 0,2 s). Zniknął stary „spadek” pinezki z góry.
- Położenie mapy i nagłówka zostaje jak jest (Piotr): nagłówek i mapa przy lewej krawędzi; na Phone układ pionowy jak dotąd.
- Tempo zmiany map (Phone 0,8 s, reszta 1,2 s) - jeszcze nieustalone.

## 2026-12-16 - Figma: ryciny map Locations do porównania
- Na prośbę Piotra w Figmie „E.D. Web”, strona `logo`, ramka `855:454` („Ryciny map Locations - porównanie (PNG, 1:1)”) leżą 4 ryciny map jako PNG w oryginalnych wymiarach (wszystkie 3230 × 1930, te same co na stronie), z podpisami: Herd, Słoneczny Stwór, Kłos, Pełzacze (`mapa-4-pelzacze-v9`).
- `herd3` (2745 × 1623, stara wersja Herd) i Pełzacze 3720 × 1944 (`mapa-4-pelzacze.webp`) usunięte z ramki i z plików projektu (Piotr, 2026-12-16) - strona używa `mapa-1-herd` 3230 × 1930.
- Sprawdzone: we Framerze (ED Official, komponent map frame) Herd, Słoneczny Stwór i Kłos to piksel w piksel te same pliki co w `/mnt/project-files/locations-mapa/`. Pełzacze we Framerze to inny plik: `mapa-4-pelzacze-v9.webp`, 3230 × 1930 - ten sam rozmiar co pozostałe. `mapa-4-pelzacze.webp` i `pelzacze-mapa-framer.webp` (3720 × 1944) mają identyczne piksele.

## 2026-12-16 - ED Official, Locations: ramka map frame = wymiar rycin
- Decyzja (Piotr, dla łatwiejszej pracy we Framerze): ramka komponentu map frame `R9mXNEqJ8` ma teraz wymiar rycin (wszystkie 3230 × 1930). Warianty 1300 × 775,5 px, ryciny 100 %, Pełzacze 114,18 % (zostaje powiększona dla pinezki). Instancja na stronie i niewidoczna kopia: 91,224 % / maxWidth 1205,5 px na D/T, 162,9 % na Phone, proporcje 1,67 - ryciny w tym samym miejscu i rozmiarze, skalują się jak wcześniej.
- Phone (wybór Piotra na karcie „Ramka = ryciny, telefon wyżej”): ramka jest wyższa, więc wyśrodkowany w pionie blok nagłówek + mapa podjechał ok. 58 px w górę (przy 390 px). Teraz środkowana jest prawdziwa rycina, nie mniejsza ramka.

## 2026-12-16 - ED Official, Locations: niższy limit mapy na dużych ekranach
- Zgłoszenie Piotra: na dużych ekranach ryciny wystają poza dolną krawędź ekranu. Limit szerokości mapy (instancja `sfWs_OIYt` i kopia `Xz6xhrCud`, D/T) zmniejszony z 1205,5 px (= dawne 740 px ramki) do **1040 px** szerokości ryciny (ok. 620 px wysokości, Pełzacze ok. 710). Przy nagłówku 120 px od góry najniższa rycina kończy się ok. 920 px od góry, czyli mieści się w oknie przeglądarki na ekranie 1920 × 1080.
- Do ok. 1240 px szerokości ekranu nic się nie zmienia; powyżej mapa zostaje w tym rozmiarze. Framer nie pozwala ustawić limitu zależnego od wysokości ekranu (maxWidth przyjmuje tylko px i %), więc na niskich ekranach (np. laptop 1440 × 900) ryciny mogą dalej sięgać dołu.

## 2026-12-17 - ED Official, Locations (Phone): nagłówek przestał „latać”
- Zgłoszenie Piotra (nagranie): na telefonie nagłówek „Discover the art on site” przesuwał się względem mapy przy scrollu. Przyczyna: Wrapper `pLJXWn4ta` ma na Phone padding górny 120 px, a ramka z nagłówkiem nad kafelkami (title layer `yJ0fsTUQF`) była przypięta 200 px od góry (wartość z Desktop). Kopia sticky z nagłówkiem zaczynała się więc 80 px niżej niż sticky z mapą i odklejała się w innym momencie. Poprawka: `yJ0fsTUQF` na Phone top **120 px** (D/T dalej 200).
- Zasada: top ramki `yJ0fsTUQF` = padding górny Wrappera na danym breakpoincie.
- Ramka map frame na Phone jest szersza od ekranu (162,9 %), bo ryciny na telefonie zawsze wystawały w prawo (widać ok. 61 % ryciny). Na D/T ramka mieści się w szerokości strony - stąd inny wygląd ramki w edytorze.

## 2026-12-17 - ED Official, Locations: ryciny bez pustego pasa u góry, mapa na środku ekranu
- Decyzja (Piotr): z rycin usunięty pusty pas nad rysunkiem, jedną wspólną linią cięcia (378 px z 1930, tam zaczyna się najwyższa - Słoneczny Stwór), żeby ryciny były równej wysokości i nakładały się przy przejściach. Nowe pliki 3230 × 1552: `stado-herd-ciete.webp`, `sloneczny-stwor-ciete.webp`, `klos-ciete.webp`; Pełzacze `mapa-4-pelzacze-v10-ciete.webp` 3230 × 1612 (cięte 318 px, bo wyświetlana o 14 % większa). Kopie: project-files `ewa-dabrowska/mapa-przyciecie/`.
- Map frame `R9mXNEqJ8`: warianty 1300 × 623,6 px (górna krawędź = góra rysunku), Pełzacze wys. 118,57 %, pinezki Y 44,12 % (Pełzacze 44,64 %) - te same miejsca na rysunkach. Instancje i kopia `Xz6xhrCud`: proporcje 2,08.
- Mapa wyśrodkowana względem wysokości ekranu na D/T/P (Piotr: „obrazek wyśrodkowany względem wysokości ekranu”): ramki sticky `xvrSBsd1Q` i kopia `xqzW9nrhj` na D/T distribution center, padding 0 (wcześniej start + 120 px od góry); spacer = wysokość tytułu równoważy nagłówek, więc na środku jest sama rycina. Nagłówek 40 px nad mapą (Phone 80 px), jak dotąd.

## 2026-12-17 - ED Official, Locations: Pełzacze bez powiększenia o 14 %
- Decyzja (Piotr: „tak, ale niech pinezka się nie ruszy”): rycina Pełzaczy ma ten sam rozmiar co pozostałe (warstwa 100 % × 100 %, bez przesunięcia 6 px). Pinezka stoi w tym samym miejscu rysunku (przeliczona).
- Przy okazji wszystkie 4 ryciny przycięte jeszcze raz wspólną linią **360 px** (zamiast 378), bo bez powiększenia rysunek Pełzaczy zaczyna się najwyżej (grzbiet gór). Pliki `*-ciete2.webp`, 3230 × 1570 (kopie w project-files `ewa-dabrowska/mapa-przyciecie/`). Warianty map frame 1300 × 631,9 px, pinezki Y 44,76 % (Pełzacze 43,16 %), instancje proporcje 2,06.

## 2026-12-17 - ED Official, Locations: szersza mapa na dużych ekranach, środek pod menu
- Decyzja (Piotr, karta „Środek pod menu, 1280 px”): limit szerokości mapy (instancja `sfWs_OIYt` i kopia `Xz6xhrCud`, D/T) **1280 px** (wcześniej 1040). Żeby nagłówek nie wjeżdżał pod menu z logo, ramki sticky `xvrSBsd1Q` i `xqzW9nrhj` na D/T mają padding górny **100 px** (miejsce na menu) - mapa jest wyśrodkowana w przestrzeni pod menu, nie na całej wysokości ekranu. Phone bez zmian.

## 2026-12-17 - Figma: ryciny z Framera do dorysowania z prawej
- Prośba Piotra: ryciny mają być dorysowane z prawej, żeby mogły iść na całą szerokość ekranu przy tej samej wysokości. W Figmie „E.D. Web”, strona `logo`, ramka `880:6` (nad `855:454`): 4 ryciny PNG dokładnie z ED Official (`*-ciete2` / `mapa-4-pelzacze-v10-ciete2`, 3230 × 1570), a obok każdej czerwony prostokąt **311 × 1570 px** = brakujące 8,8 % (mapa ma 91,224 % szerokości, 3230 × 8,776 / 91,224 ≈ 311).
- Uwaga: powyżej ok. 1403 px szerokości okna mapa ma limit 1280 px, więc pas po prawej jest tam szerszy niż 8,8 %.
- (cd., 2026-12-17) Prośba Piotra: wersje poszerzone o **450 px** (3680 × 1570) na prawo od obecnych w tej samej ramce `880:6` (obrazy `883:2`-`883:5`). Jak: zamiast doklejać kopie (dawały widoczne klony domów, ludzi, budynków), w prawej części ryciny (x 1400-3230) wstawione 450 pionowych „szwów” przechodzących przez puste miejsca między kreskami - rysunek rozsuwa się w poziomie, kreski zostają nietknięte, linie i brzegi idą ciągle. Lewa część (do x 1400) bez zmian; rzeczy po prawej przesunięte w prawo (do 450 px przy krawędzi), więc **pinezka po prawej stronie ryciny po podmianie wymagałaby przeliczenia**. Skrypt `content/mapy/rozszerzenia-skrypty/szersze_450_seams.py`, pliki w project-files `ewa-dabrowska/ryciny-png-poszerzone-450/`. Framer bez zmian.
- (cd., 2026-12-17) Piotr: w poszerzonym Kłosie rzeka zrobiła się za szeroka (szwy szły przez pustą wodę). Kłos zrobiony jeszcze raz z szwami tylko na prawo od prawego brzegu (x 2050-3230) - rzeka ma oryginalną szerokość. Obraz `883:4` w Figmie podmieniony. Zasada: przy rozsuwaniu szwami wykluczać duże puste płaszczyzny (woda, niebo), bo to one rosną.

## 2026-12-17 - ED Official, Locations: szerokie ryciny od Piotra (3540 × 1570)
- Piotr przygotował szersze ryciny „na całą szerokość” (proporcje ok. 2,25 : 1): `1_herd-szerokie.webp`, `2_sloneczny-szerokie.webp`, `3_klos-szerokie.webp`, `4_pelzacze-szerokie.webp` (kopie w project-files `ewa-dabrowska/mapa-przyciecie/`). Herd, Słoneczny i Kłos mają względem poprzednich obcięte 124 px z lewej i dorysowaną prawą część; Pełzacze bez przesunięcia.
- Map frame `R9mXNEqJ8`: warianty 1424,8 × 631,9 px (wysokość bez zmian). Pinezki X: Herd/Słoneczny/Kłos **23,62 %**, Pełzacze **23,76 %** (Y bez zmian 44,76 / 43,16 %) - te same miejsca rysunku. Instancja i kopia `Xz6xhrCud`: D/T szer. **100 %**, maxWidth **1403 px**, proporcje 2,25; Phone **178,5 %**. Wysokość mapy taka jak wcześniej, szerokość wypełnia sekcję (do limitu).

## 2026-12-17 - ED Official, Locations: nowa rycina Herd („1 herd 2”)
- Piotr podmienił pierwszą rycinę: `1_herd-2.webp` (3540 × 1570, kopia w project-files `ewa-dabrowska/mapa-przyciecie/`). Rysunek przesunięty o 44 px w lewo względem poprzedniego szerokiego pliku, więc pinezka Herd `mKOdqZRCM` X **22,38 %** (Y bez zmian 44,76 %) - to samo miejsce rysunku, wszystkie 10 wariantów.
- Przy okazji rozstawione warianty map frame na canvasie komponentu (co 1524 px, Phone w drugim rzędzie, top 800), bo po poszerzeniu nachodziły na siebie.

## 2026-12-17 - ED Official, Locations: zanik dolnej krawędzi ryciny Pełzaczy
- Prośba Piotra: dół czwartej ryciny ma łagodnie zanikać na całej szerokości, jak w Słonecznym Stworze. Zrobione w pliku: przezroczystość maleje płynnie od wys. 1000 px do 1500 px (z 1570), krzywa dobrana do zaniku Słonecznego. Plik `4_pelzacze-zanik.webp` (kopia i podgląd w project-files `ewa-dabrowska/mapa-przyciecie/`), podmieniony we wszystkich 10 wariantach map frame. Pinezka bez zmian.

## 2026-12-17 - ED Official, Locations: odstęp na końcu sekcji
- Zgłoszenie Piotra (nagranie): na końcu sekcji stopka podjeżdżała pod ostatnią rycinę i ją przycinała. Wrapper `pLJXWn4ta` dostał padding dolny **160 px** (D/T) / **120 px** (Phone), więc mapa odkleja się wcześniej i pod nią zostaje wolne miejsce przed stopką.
- Ramka z nagłówkiem nad kafelkami `yJ0fsTUQF`: bottom = ten sam padding (160 / 120), żeby nagłówek odklejał się razem z mapą. Zasada: top i bottom `yJ0fsTUQF` = padding górny i dolny Wrappera na danym breakpoincie.

## 2026-12-17 - ED Official, Locations: pinezki 30 px w lewo
- Prośba Piotra: wszystkie 4 pinezki przesunięte o 30 px w lewo (liczone w komponencie map frame, szer. 1424,8 px = 2,11 %; na stronie przesunięcie skaluje się z mapą). Nowe X: Herd **20,27 %**, Słoneczny i Kłos **21,51 %**, Pełzacze **21,65 %**, we wszystkich 10 wariantach.

## 2026-12-17 - ED Official, Locations: pinezki w jednym miejscu na wszystkich mapach
- Zgłoszenie Piotra: „na każdym obrazku pinezki są w innym miejscu”. Po podmianie na szerokie ryciny pinezki były przeliczane osobno pod każdy rysunek, więc na ekranie stały w różnych miejscach. Teraz wszystkie 4 mają tę samą pozycję: X **21,51 %**, Y **44,76 %** (pozycja Słonecznego i Kłosa), we wszystkich 10 wariantach. Herd przesunął się o ok. 18 px w prawo, Pełzacze o ok. 10 px w dół (w skali komponentu).

## 2026-12-17 - ED Official, Locations: zanik dołu Kłosa, słabszy zanik Pełzaczy
- Korekta Piotra: zanik dołu miał dostać Kłos (czwarta mapa w obecnej kolejności). Kłos: `3_klos-zanik.webp`, przezroczystość maleje od 1000 do 1500 px (z 1570), jak w Słonecznym Stworze.
- Pełzacze: zanik zostaje, ale słabszy - `4_pelzacze-zanik2.webp`, zaczyna się dopiero od 1200 px i łagodniej schodzi do dolnej krawędzi. Oba pliki we wszystkich 10 wariantach; kopie i podgląd w project-files `ewa-dabrowska/mapa-przyciecie/`.

## 2026-12-17 - ED Official, Locations: mniejsza pinezka na telefonie
- Wybór Piotra (karta): na Phone pinezka **20 × 27 px** (wcześniej 25 × 34, Desktop/Tablet bez zmian). Zmienione w 5 wariantach „(Phone)” map frame: ramka pinezki szer. 20 px, SVG 20 × 27 px (przypięte do dołu, więc czubek zostaje w tym samym miejscu).

## 2026-12-17 - ED Official, Locations (Phone): koniec sekcji w połowie odstępu pod mapą
- Prośba Piotra: na telefonie na koniec scrolla sekcji tło poniżej ma podjechać do połowy odległości między dolną krawędzią ryciny a dolną krawędzią ekranu (mapa jeszcze stoi). Rozwiązanie bez kodu: ramki sticky `oDR5W1m24xvrSBsd1Q` i kopia `oDR5W1m24xqzW9nrhj` mają na Phone wysokość **85vh** i padding górny **104 px** (mapa dalej mniej więcej na środku ekranu), Wrapper bez dolnego paddingu, `yJ0fsTUQF` bottom 0. Sekcja kończy się więc na 85 % wysokości ekranu, a mapa zaczyna odjeżdżać dopiero wtedy.
- Przybliżenie: dokładne „pół odstępu” zależy od proporcji ekranu (Framer nie liczy wzorów); dobrane pod typowy telefon ok. 390 × 750, na bardzo wysokich ekranach różnica do ok. 25 px.

## 2026-12-18 - ED Official, Locations (D/T): większy odstęp na końcu sekcji
- Zgłoszenie Piotra (nagranie, Desktop, niskie okno): przy końcu strony i scrollu w górę dolny pasek stopki zasłaniał dół ryciny. Pasek wysuwa się na końcu strony i chowa z opóźnieniem 0,8 s (override `withFooterReveal`), więc przez chwilę leży na mapie. Wrapper `pLJXWn4ta` na D/T: padding dolny **320 px** (wcześniej 160), `yJ0fsTUQF` bottom 320 - mapa odjeżdża w górę wcześniej i zostaje wolne tło nad stopką. Phone bez zmian (85vh, wpis z 2026-12-17).

## 2026-12-18 - ED Official, Home (Phone): tekst „A multidisciplinary art…” skakał przy scrollu - zastąpione wpisem niżej
- Zgłoszenie Piotra (nagranie, Phone): tekst intro w sekcji Projects przy przyklejaniu sceny podskakiwał w górę (wychodził za pasek „Explore projects”) i wracał.
- Przyczyna: na Phone Scroll Transform tekstu (`lMfzssFrBuhIbD45Iz`, viewport start) zaczynał się od znacznika `intro-drift-start` `nrVv4bzW4`, który siedzi wewnątrz sticky „Pinned stage”. Cel w ramce sticky zmienia położenie w trakcie przyklejania (ta sama lekcja co przy Hero 2026-11-29).
- Poprawka: nowy znacznik **`intro-drift-start-phone`** `EPV5gjzSB` (1 px, absolute, top 0) bezpośrednio w Scroll runway (nie sticky). Na Phone pierwszy krok efektu celuje w niego (y −340 px), drugi bez zmian (`depth-entry-range`, y 0). Desktop / Tablet bez zmian (dalej `nrVv4bzW4` → `intro-drift-range`). Cofnięcie: historia wersji Framera.

## 2026-12-18 - ED Official, Locations: naprawa początku sekcji (ucięty nagłówek)
- Zgłoszenie Piotra (nagranie): po zwiększeniu dolnego odstępu do 320 px popsuł się scroll górnej części sekcji - nagłówek wchodził schowany pod poprzednią sekcję. Przyczyna: ramka `aYLp96gD_` (w „Locations section background”) miała stałą wysokość **4600 px**, wyśrodkowanie i przycinanie; Wrapper urósł ponad 4600 px, więc wystawał równo górą i dołem, a górna część była obcinana.
- Poprawka: `aYLp96gD_` wysokość **auto** na D/T/P (sekcja dopasowuje się do treści, teraz ok. 5050 px na Desktop). Zasada: nie dawać tej ramce stałej wysokości.

## 2026-12-18 - ED Official, Home (Phone): tekst „A multidisciplinary art…” stoi w miejscu - 🟡 do sprawdzenia w Preview
- Drugie nagranie Piotra (po poprawce wyżej): skok zniknął, ale tekst dalej jechał z góry sceny na środek. To był zaprojektowany „dryf”: Scroll Transform zaczyna od y −340 px (tekst tuż pod paskiem „Explore projects”) i dojeżdża do y 0, kiedy wchodzą zdjęcia. Piotr chce, żeby tekst stał.
- Decyzja: na Phone oba kroki efektu mają **y 0** (`lMfzssFrBuhIbD45Iz`), więc tekst wjeżdża razem ze sceną i stoi na środku. Efekt i znacznik `EPV5gjzSB` zostają (łatwo przywrócić dryf, wpisując −340 w pierwszy krok). Desktop / Tablet bez zmian (tam dryf kończy się w ~80 px scrolla, zanim scena się przyklei).

## 2026-12-18 - ED Official, About: druga sekcja (tekst sticky + pionowe zdjęcie Ewy) - 🟡 scroll do sprawdzenia w Preview
- Opis Piotra (głosowo): dwie kolumny. Lewa: tekst na kilka linijek, maks. 2-3 style, sticky. Prawa: wyższe zdjęcie Ewy na całą kolumnę. Przy scrollu tekst stoi, zdjęcie jedzie, aż jego dolna krawędź zrówna się z dołem tekstu; potem obie kolumny jadą razem.
- Budowa (natywnie, bez kodu), `Section 2` `sO7OTbyM1`: stack poziomy, wyrównanie do góry, gap 40, padding 120/40, overflow visible (konieczne dla sticky). Tablet: gap 24, padding 96/24. Phone: stack pionowy (tekst nad zdjęciem, bez sticky), gap 40, padding 64/16.
- `Kolumna tekstu` `w3n1ApjW1` (1fr × 1fr, relative) > `Tekst (sticky)` `lbBjgSq6I` (sticky, top 120 / Tablet 96, szer. 100%, gap 24, padding-right 80 / Tablet 24 / Phone 0). Zasada: ramka sticky nie może mieć szerokości 1fr, dlatego siedzi w zwykłej kolumnie.
- Teksty (3 style): etykieta „Biography” `hfDp1fDum` (Heading 2), lead `N6gdawDie` (Body 2, kolor ustawiony ręcznie na Text Black, bo preset jest domyślnie biały), dwa akapity `W8cKobBEW`, `SjW000TfW` (Heading 4). **Tekst roboczy** po angielsku, fakty tylko z `content/bio.md`. TODO: ostateczna treść od Piotra / Ewy.
- `Zdjęcie Ewy` `cBNhnxdUx`: 1fr, wysokość „fit image”, plik `ewa-portret-pionowy-stado-las.jpg`, alt „Ewa Dąbrowska standing in a forest among the sculptures of her work Herd”. TODO: autor zdjęcia.
- Sprawdzone na screenshotach D/T/P (układ, ogonki). Samego przyklejania nie widać na screenshotach - Piotr sprawdza w Preview. Zmiany w głównej wersji (brak branchy), nieopublikowane.

## 2026-12-18 - ED Official, About: pierwsza sekcja ułożona jak intro na Projects
- Prośba Piotra (głosowo): „About” i tekst „A Sculptor Working with the Forest Floor” mają być sformatowane tak samo jak analogiczne teksty na Projects; grafika ma nie być częścią stacka z tekstem, tylko osobno, absolute, niżej - linia podłogi na tej samej wysokości co kreska pod grafikami na Projects.
- Tekst: wyśrodkowany jak na Projects (te same presety co wcześniej: Heading 2 + statement `SMF_u1Uak`; statement szer. 1fr, max 417 px, gap 12 / Phone 8). `Intro kompozycja` `QA6Kweq5F`: wysokość 1fr, stack pionowy, środek, padding-top 40 (Phone: padding-bottom 140) - kopia ustawień „Intro hero” z Projects. Sekcja `fNRC4CKvW`: padding-bottom 69 px (tyle zajmuje na Projects pasek Grid / List), gap 0; Phone 85vh jak Projects (D/T 88vh).
- Grafika `Brzoza i Ewa` `i3pP5QGYM` przeniesiona bezpośrednio do sekcji: absolute, bottom 26,5 px (Phone 27), wyśrodkowana (centerAnchorX 50 %), szerokość 1120 px (Tablet 746 px, Phone 100 %) - tak jak kontener grafik na Projects - a brzoza i Ewa odsunięte paddingiem z lewej: 180,9 px (Tablet 112,9, Phone 66,9). Dzięki temu **pień brzozy wypada w przerwie między nogami Słonecznego Stwora** z Projects (prośba Piotra: przy przejściu Projects -> About drzewo pojawia się na środku stwora). Zmierzone na screenshotach: pień x = 246,5 / 170,5 / 92,5 px (D 1200 / T 810 / P 390), przerwa między nogami 246,3 / 170,3 / 92,3. Krótka ziemia `wZDKkDWCW`: left 20,9 px, szer. 454,8 (Tablet: left -8, szer. 415,7, żeby zaczynała się na marginesie strony). Długa ziemia `kc3MFFlN1` (tylko Phone) też w sekcji: bottom o 1,3 px mniej, left/right = margines strony. Dawny stack `Rx4SJMEK8` to teraz „Tekst (wrapper)”.
- Linia podłogi zmierzona na screenshotach względem kreski `bar-line` na Projects (D/T/P) - ta sama wysokość, o ile obie sekcje mają tę samą wysokość vh. Zasada: zmiana wysokości intro na jednej stronie = ta sama zmiana na drugiej.
- Zasada: przesunięcie stwora na Projects = to samo przesunięcie paddingu grafiki na About. Wcześniejsze ustalenia o układzie „tekst do prawej + grafika w jednym stacku” i padding 62 px są nieaktualne.

## 2026-12-18 - ED Official, About: linia podłogi od lewego marginesu strony
- Prośba Piotra: kreska podłogi ma sięgać do lewej krawędzi ekranu minus padding boczny (zamiast 180 px przed pniem). Prawy koniec bez zmian (65 px za butem Ewy).
- Budowa: ramka `kc3MFFlN1` „Ziemia (od lewego marginesu)” w sekcji - absolute, left 40 px (Tablet 24), szerokość 50 %, bottom 25,2 px, stack poziomy z padding-right 124,3 px (Tablet 0). W środku krótka ziemia `wZDKkDWCW` (relative, 1fr, przycinana). Dzięki temu lewy koniec trzyma margines strony, a prawy trzyma się grafiki przy każdej szerokości okna. Na Tablecie prawy koniec wypada ok. 54 px za butem (Framer nie przyjmuje tu ujemnego paddingu ani pozycji w %).
- Phone bez zmian: ta sama ramka, left/right 16 px, widoczna długa ziemia `DE9hM31K_`, krótka ukryta. Wpis wyżej o `wZDKkDWCW` (left 20,9 / szer. 454,8) jest nieaktualny.

## 2026-12-18 - ED Official, About: linia podłogi nie przesuwa się przy zmianie szerokości okna
- Prośba Piotra: linia z kreskami trawy ma stać w miejscu (względem drzewa i Ewy), a przy poszerzaniu okna ma się tylko odsłaniać jej ucięta część z lewej.
- Zmiana: w ramce przycinającej `wZDKkDWCW` kształt ziemi (1801 px) jest dosunięty do prawej (distribution end) na Desktop i Tablet. Prawy koniec linii jest związany ze środkiem strony tak jak grafika, lewy jest ucinany na marginesie strony. Phone: kształt dosunięty do lewej (grafika też trzyma się lewej krawędzi).
- Stan canvasu po ręcznych zmianach Piotra w tej samej chwili (nie ruszać bez pytania): w `i3pP5QGYM` kolejność to teraz **Ewa, potem Brzoza**, a padding-left na Desktopie = 60 px. Pień nie wypada już w przerwie między nogami stwora z Projects (Desktop ok. 306 px zamiast 246). Prawy koniec linii kończy się ok. 186 px za pniem (Desktop). Do ustalenia z Piotrem.

## 2026-12-18 - ED Official, Projects: kreska pod grafikami w kolorze linii ziemi z About
- Prośba Piotra: kreska w intro na Projects ma mieć ten sam kolor co linia ziemi na About.
- Zmiana: w komponencie „bar-line (switch)” `njZpInVQw` wypełnienie kreski (`zY2DMM6gd`, oba warianty) = token „Grafiki liniowe” `nsNStuS4a` (było Text Black). Obie instancje na Projects (`WFixoUnFc`, `om5ycbTjT`) mają krycie 100 % zamiast 36 % na D/T/P - to krycie robiło szary kolor. Komponent jest używany tylko na Projects. Grubość kreski (3 px, maska) bez zmian.

## 2026-12-18 - ED Official, About: trawa na ziemi tymczasowo ukryta
- Prośba Piotra: ukryć tymczasowo trawę na ziemi na About.
- Ukryte (visible = false, nic nie usunięte): wszystkie ścieżki kępek w kształtach ziemi `YdYlA8qD4` i `DE9hM31K_` (wszystkie dzieci poza pierwszą ścieżką, czyli samą linią) oraz 4 kępki u nasady brzozy (`k4zWLi12w`, `PUfc_E7jd`, `VAvdjiNTZ`, `Xoo4goVju`). Przywrócenie: włączyć widoczność tych ścieżek.

## 2026-12-18 - ED Official, About: Ewa + brzoza jako jedna grupa absolute, w miejscu Słonecznego Stwora
- Prośby Piotra: (1) grupa Ewa + drzewo ma stać mniej więcej tam, gdzie Słoneczny Stwór w intro na Projects; (2) ma to być jedna grupa kształtów wypozycjonowana absolutnie. Kolejność w grupie ustawił sam Piotr: **Ewa, potem brzoza**. To zastępuje wcześniejsze ustalenie „pień w przerwie między nogami stwora”.
- Budowa: nowa ramka `tlQJg0rqY` „Pozycja grafiki (jak kontener grafik na Projects)” w sekcji `fNRC4CKvW`: absolute, wyśrodkowana, 1120 × 1 px (Tablet 746 px, Phone 100 %), bottom 26,5 px (Phone 27). W niej grupa `i3pP5QGYM` „Ewa i brzoza (grupa)”: absolute, szerokość auto, bez paddingu, bottom 0, left 72 px (Tablet 6,7, Phone 14). Lewa krawędź grupy = lewa krawędź stwora na Projects (grupa ma 229,8 px, stwór 230 px), przy każdej szerokości okna. Na Phone left 14, żeby but Ewy nie wychodził przed początek linii ziemi.
- Linia ziemi `kc3MFFlN1`: padding-right 233,2 px (Tablet 95,5), czyli kończy się 65 px za brzozą.
- Uzupełnienie (prośba Piotra, ta sama rozmowa): grupa `i3pP5QGYM` ma odpięte przypięcia do lewej, prawej i góry - trzyma tylko dół (bottom 0) i środek w poziomie: centerAnchorX 16,69 % kontenera 1120 px (Tablet 16,3 % z 746 px). To te same ustawienia co Słoneczny Stwór na Projects, więc przy zmianie szerokości okna przesuwa się identycznie. Phone: zostaje left 14 px, bo stwór na Phone też trzyma się lewej krawędzi.

## 2026-12-18 - ED Official: kreska na Projects = ta sama linia co ziemia na About
- Prośba Piotra: kreska na Projects ma być rysowana identycznie jak linia ziemi na About (ten sam kształt; na About jest tylko ucięta z prawej). Długość na Projects bez zmian. Efekty kreski mają zostać.
- Zmiana w komponencie „bar-line (switch)” `njZpInVQw`: ramka `zY2DMM6gd` „stroke” nie ma już wypełnienia ani maski SVG. Jest ramką przycinającą (wys. 24 px, padding-bottom 8,4 px, stack od lewej), a w niej kształt `WFCISJvn6` ze ścieżką `MW1z7WwjH` - kopia ścieżki linii ziemi z About (`mIey9nvc8`: ten sam rysunek, grubość 1,53 px, token `nsNStuS4a`). Wysokość i padding dobrane tak, żeby linia leżała na tej samej wysokości co linia na About (zmierzone na screenshotach D/T/P).
- Efekty nietknięte: warianty Visible / Hidden (skala 0, przejście 0,9 s), efekt scrolla na instancji `WFixoUnFc` (widok Grid) i statyczna instancja `om5ycbTjT` (widok List) oraz ich warunki widoczności.
- About: kształt ziemi w `wZDKkDWCW` znów dosunięty do lewej (distribution start), żeby linia zaczynała się tym samym fragmentem rysunku co na Projects - przy przejściu między stronami linia się nie zmienia. Uwaga: gdyby trawa wróciła, kępki będą się przesuwać względem Ewy przy zmianie szerokości okna (to zastępuje wpis „linia nie przesuwa się…”).
- Uwaga: ścieżka jest skopiowana, nie współdzielona. Zmiana rysunku linii na jednej stronie = ta sama zmiana na drugiej.

## 2026-12-18 - About: linia podłogi sięga 20 px za lewą krawędź zdjęcia w sekcji 2
- Decyzja (Piotr): kreska podłogi w intro About ma kończyć się odrobinę dalej niż lewa krawędź zdjęcia w sekcji 2.
- Wykonanie: ramka „Ziemia (od lewego marginesu)” `kc3MFFlN1` - padding-right 233.2 (Desktop) / 95.5 (Tablet) zmieniony na 0. Ramka ma left = margines strony i szerokość 50%, więc koniec linii = środek strony + margines; zdjęcie zaczyna się w środku + pół odstępu kolumn. Wynik: Desktop 20 px za krawędź zdjęcia, Tablet 12 px, przy każdej szerokości okna. Phone bez zmian (linia na całą szerokość, układ pionowy).
- Uwaga: jeśli zmieni się margines lub odstęp kolumn sekcji 2, zapas zmieni się razem z nimi (margines - pół odstępu).

## 2026-12-18 - Linia podłogi (Projects i About): wypłaszczone najwyższe falki
- Decyzja (Piotr): linia jest ok, ale najwyższe falki w górę i w dół mają być odrobinę wypłaszczone (płynnie, bez płaskich odcięć); najbardziej raziła falka w okolicy przełącznika Grid/List.
- Wykonanie: ta sama nowa ścieżka `d` w trzech miejscach: Projects `MW1z7WwjH` (komponent bar-line), About `mIey9nvc8` oraz About Phone `FwDVdveYP`. Szczyt przy x≈712 obniżony z 9.6 do 10.6 i dołek za nim złagodzony (12.4 → 11.9, przesunięty na x≈783); pozostałe skrajne falki ściśnięte (dołki 12.4 → 12.22, szczyty 10.2 → 10.38). Rozpiętość falowania: ok. 3 px → ok. 1.8 px. Początek linii (y 11.3) bez zmian, więc wysokość linii na obu stronach została ta sama.
- Zasada: linia na Projects i About ma mieć zawsze identyczną ścieżkę - zmiana kształtu = patch wszystkich trzech węzłów.
- Dopisek (Piotr, ten sam dzień): „wypłaszcz jeszcze z 10%”. Wszystkie odchylenia ścieżki od poziomu 11.3 pomnożone przez 0.9 (dołki 12.22 → 12.13, szczyty 10.38 → 10.47; rozpiętość ok. 1.65 px). Te same trzy węzły.

## 2026-12-18 - Projects: grafiki w intro 10 px niżej
- Decyzja (Piotr): Słoneczny Stwór przypięty do dołu -42 (było -32.5), Stado -37 (było -27.5).
- Wykonanie: `WheF2hMkF` bottom -42 (Desktop), `tXRDEnB9y` bottom -37 (Desktop; Tablet dziedziczy). Tablet miał własną wartość stwora (-33), więc dla spójności ze Stadem też przesunięty o 10: -43. Phone bez zmian (stwór -34, stado 12.5 - inny układ, grafiki nad przełącznikiem Grid/List).

## 2026-12-18 - About intro: grafiki w trzech kolumnach jak na Projects
- Decyzja (Piotr): grafiki w intro About mają się przesuwać przy skalowaniu tak samo jak na Projects, więc ten sam podział na 3 kolumny. Ewa z brzozą w kolumnie 1, kolumna 3 na coś później.
- Wykonanie: ramka `tlQJg0rqY` przemianowana na „Images Absolute”: absolute, stack poziomy, left/right 40 (Tablet 24, Phone 40 = margines 16 + 24 jak na Projects), bottom 26.5 (Phone 27), wysokość 1 px. Kolumny 1fr: `FXZCkmLaG` „1 - Ewa i brzoza”, `AOOexWtKP` „2 - Space Middle”, `cpFshhLvo` „3 - (puste, na później)”.
- Grupa `i3pP5QGYM` w kolumnie 1, przypięcia jak Słoneczny Stwór: Desktop środek kolumny (centerAnchorX 50%), Tablet right 9.5 (stwór ma right 12), Phone left -26 (stwór left -52.5). Pozycje przy 1200/810/390 praktycznie bez zmian (do 3 px).

## 2026-12-18 - About: sekcja 2 - sticky, padding tekstu, pusta sekcja 3
- Zgłoszenie (Piotr): sticky tekstu w sekcji 2 nie działa w Preview. Sprawdzone: struktura poprawna (kolumna tekstu ma pełną wysokość zdjęcia, „Tekst (sticky)” position sticky). Poprawki: Main `Iew9J7iGT` overflow ustawiony jawnie na visible; pod sekcją 2 dodana pusta „Section 3” `Nhg7RsXEU` (600 px, Tablet 480, Phone 320), żeby strona miała dokąd się przewijać. Działania sticky nie da się potwierdzić na zrzutach - do sprawdzenia w Preview.
- Decyzja (Piotr): +40 px górnego paddingu dla grupy tekstu w lewej kolumnie. `lbBjgSq6I` padding-top 40 (Desktop, Tablet); sticky top zmniejszony o 40 (120 → 80, Tablet 96 → 56), żeby przyklejony tekst stał w tym samym miejscu ekranu co wcześniej. Phone bez paddingu (układ pionowy).

## 2026-12-18 - Lenis na każdej stronie; dodany na About
- Decyzja (Piotr): komponent Lenis (smooth scroll) ma być na wszystkich stronach projektu, ustawiony jak na Projects.
- Wykonanie: na About dodana instancja `M7tS7BLk4` jako pierwsze dziecko breakpointu, nad „Main”: absolute, top 0 (+ left 0, bo API wymaga pinu poziomego), zIndex 1, smooth on, intensity 10, infinite off. Zasada dopisana do CLAUDE.md projektu.
- Do zrobienia: sprawdzić pozostałe strony (Home, strony prac itd.), czy mają Lenis - zob. backlog.

## 2026-12-18 - Projects: padding pod kreską 28 → 40; About dopasowane
- Decyzja (Piotr): dolny padding pod kreską na Projects 40 px (było 28); grafika na About ma pójść za tym, bo kreski muszą być w tym samym miejscu.
- Wykonanie Projects: `p9JAqmb4w` „view-switch-bar” padding-bottom 40 (wszystkie breakpointy dziedziczą).
- Wykonanie About (wszystko +12 px): ziemia `kc3MFFlN1` bottom 37.2 (Phone 37.7), „Images Absolute” `tlQJg0rqY` bottom 38.5 (Phone 39), padding-bottom sekcji intro `fNRC4CKvW` 69 → 81 (żeby tekst intro też został na wysokości tekstu z Projects).
- Zasada: zmiana wysokości/paddingu paska z kreską na Projects = ta sama poprawka trzech wartości na About.

## 2026-12-18 - About sekcja 2: prawdziwa przyczyna niedziałającego sticky
- Przyczyna: „Tekst (sticky)” `lbBjgSq6I` miał `position: sticky`, ale odstęp był wpisany jako zwykły pin `top`, który Framer przy sticky ignoruje. Sticky potrzebuje osobnej właściwości `positionStickyTop` (w panelu: Position → Sticky → Top). Bez niej element się nie przykleja. Stopka w szablonie działa, bo ma `positionStickyBottom: 0`.
- Naprawa: `positionStickyTop` 80 px (Desktop), 56 px (Tablet), pin `top` usunięty. Phone bez sticky (układ pionowy). Po zmianie zrzut samej sekcji pokazuje tekst odsunięty o 80 px od góry widoku, czyli sticky jest aktywne; pełne przewijanie do potwierdzenia w Preview.
- Zasada dla API Framera: sticky = `position: "sticky"` + `positionStickyTop/Bottom/Left/Right`, nigdy `top/bottom`.
- Wcześniejsze próby (overflow visible na Main, pusta sekcja 3) nie były przyczyną; zostają, bo nie szkodzą, a sekcja 3 jest potrzebna jako wypełniacz.

## 2026-12-18 - About: kurtka Ewy z wypełnieniem, Ewa nad brzozą
- Stan po ręcznych zmianach Piotra: grupa `i3pP5QGYM` nie jest już stackiem (230 × 365.5 px), Ewa `BjxA2B3Vf` left 9 / bottom -0.5, Brzoza `xKaK4bjH9` right 58 - pień wchodzi za prawe ramię Ewy. „Images Absolute” ma wysokość 200 px i wyrównanie end, kolumna 1 wysokość 1 px.
- Decyzja (Piotr): kurtka (tułów + ramiona) ma mieć wypełnienie i zasłaniać drzewo; cała Ewa nad drzewem.
- Wykonanie: w wektorze Ewy nowa ścieżka `lQCeVuaZz` „Kurtka - wypełnienie (zasłania drzewo)” jako najniższa warstwa: zamknięty obrys złożony z istniejących linii kurtki (zewnętrzne krawędzie rękawów, mankiety, wewnętrzne krawędzie przedramion, boki tułowia, dół, kołnierz), fill = token tła strony `qchUt9AVM`, bez obrysu. Szczeliny między przedramieniem a tułowiem i dekolt bez wypełnienia. Linie bez zmian. Kolejność w grupie: Brzoza, potem Ewa (Ewa na wierzchu).
- Poprawka przy okazji: repliki grupy na Tablecie i Phone miały szerokość auto (pozostałość po stacku) i grafika się rozjechała - ustawione 230 px jak na Desktopie.
- Uwaga: dłonie, spodnie i głowa nie mają wypełnienia; jeśli drzewo trafi za nie, będzie prześwitywać.

## 2026-12-18 - About: dwie dodatkowe brzozy i krzew
- Decyzja (Piotr): po prawej od brzozy dodać dwa drzewa (jedno prawie takie samo, jedno mniejsze) i krzew do kolan. Dłoni Ewy nie wypełniać.
- Wykonanie (w grupie `i3pP5QGYM`, wszystko przypięte left + bottom, bez wypełnienia kontenera):
  - `sYvpSR9N3` „Brzoza 2”: kopia ścieżek brzozy w skali 0.94, odbita w poziomie; left 205, bottom 0.2.
  - `hZ7q_pkRk` „Brzoza 3 (mniejsza)”: kopia w skali 0.6; left 262, bottom 1.2.
  - `gHae9avB5` „Krzew (do kolan)”: nowy rysunek 56 × 90 px (5 łodyg + 7 gałązek, stroke 1.53 / 1.41, token `nsNStuS4a`); left 298, bottom 0.9.
- Uwagi z API: nowy ShapeContainerNode dostaje domyślnie biały fill (zasłania linię ziemi) - trzeba ustawić `fill: null`; pin `bottom` działa dopiero po `top: null`. Nowa PathNode z fill dostaje domyślny obrys #AAA - ustawić `strokeColor: null`.
- Elementy wystają w prawo poza ramkę grupy (230 px) - celowo, żeby nie zmieniać przypięcia grupy. Phone: krzew kończy się ok. 22 px przed prawą krawędzią.

## 2026-12-18 - About: sylwetka Ewy, pełna kreska, sticky wyżej, propozycje drzew (ED Official)
- Ewa `BjxA2B3Vf`: nowa ścieżka `Y0JdXZSIK` „Sylwetka - wypełnienie (zasłania drzewa)” jako najniższe dziecko - zamknięty obrys całej postaci (głowa, kurtka, dłonie, spodnie, buty) z wypełnieniem kolorem tła, bez obrysu. Dzięki temu Ewa zasłania drzewa w każdym położeniu. Przerwa między nogami zostaje pusta. Stare wypełnienie kurtki `lQCeVuaZz` zostało (nie przeszkadza).
- Kreska ziemi `kc3MFFlN1`: pełna długość jak na Projects - left/right 40 (Tablet 24), szerokość 100 px przy obu pinach (tak jak Phone). Uwaga: `width: auto` chowa kreskę, `width: null` jest odrzucane.
- Sticky tekstu w sekcji 2 `lbBjgSq6I`: `positionStickyTop` 80 -> 56 (Tablet 56 -> 40), żeby tekst zatrzymywał się wyżej.
- Propozycje kompozycji drzew wokół Ewy: 8 wariantów jako obrazki (bez zmian we Framerze), w dwóch seriach: A z kreską ziemi, B bez kreski z samą trawą. Głębia tylko w wariantach 3, 5 i 7. Pliki: `/mnt/project-files/ewa-dabrowska/about-propozycje-A-kreska.png` i `about-propozycje-B-trawa.png`. Czekamy na wybór Piotra.

## 2026-12-18 - About sekcja 2: zdjęcie Ewy w ramce, przycięte tylko z lewej (ED Official)
- Zdjęcie `cBNhnxdUx` włożone w nowy stack `pFjenpbkA` „Zdjęcie Ewy - ramka (przycina tylko z lewej)”: szerokość 1fr, wysokość auto (fit), stack poziomy z rozkładem „end”, overflow hidden.
- Zdjęcie: szerokość 107,5 %, wysokość fit-image. Dzięki wyrównaniu do prawej nadmiar ucinany jest tylko z lewej (ok. 7 % szerokości), dół, góra i prawa strona zostają całe. Dłoń Ewy nieprzycięta (zapas ok. 15-20 px na Desktop). Nie zwiększać powyżej ok. 108,5 %, bo utnie dłoń.
- Zdjęcie jest przez to wyższe (Desktop ok. 875 zamiast 810 px) - Piotr to akceptuje, dłuższy efekt sticky tekstu.
- `aspectRatio` na ramce z wysokością auto jest odrzucane przez Framera.

## 2026-12-18 - About: druga runda propozycji drzew
- Piotr odrzucił głębię (drzewa w tle) i świerki. Zostają tylko istniejące brzozy i istniejący krzew, w jednym planie, różnie ułożone po bokach Ewy.
- Nowe 8 propozycji (obrazki, bez zmian we Framerze): `/mnt/project-files/ewa-dabrowska/about-propozycje-2-A-kreska.png` (z kreską) i `about-propozycje-2-B-trawa.png` (bez kreski, z trawą). Czekamy na wybór.
- Trzecia runda (2026-12-18): Piotrowi najbliższy jest obecny układ (Ewa przed trzema brzozami + krzew), ale „czegoś brakuje”. 8 iteracji tego układu: `/mnt/project-files/ewa-dabrowska/about-propozycje-3-A-kreska.png` i `about-propozycje-3-B-trawa.png`. Świerki (dawny wariant A6) odrzucone na stałe.
- Czwarta runda (2026-12-18), feedback Piotra do rundy trzeciej: odpadają 3, 4 i 8. Zostają 1, 2, 6, 7, każdy z poprawką: środkowa brzoza (druga od prawej) niższa (ok. 0,8) i lekko odsunięta; w 6 Ewa bardziej w prawo, mała brzoza wygląda zza niej; w 7 drzewa bliżej siebie. Pary oryginał/poprawiony: `/mnt/project-files/ewa-dabrowska/about-propozycje-4-A-kreska.png` i `about-propozycje-4-B-trawa.png`. Czekamy na wybór.
- 2026-12-18: sticky tekstu w sekcji 2 About `lbBjgSq6I` jeszcze wyżej: `positionStickyTop` 56 -> 32 (Tablet 40 -> 24). Ramka ma też 40 px górnego paddingu, więc etykieta staje 72 px (Tablet 64 px) od góry okna.
- 2026-12-18: ramka tekstu sticky `lbBjgSq6I` - górny padding 40 -> 12 px (Desktop i Tablet). Etykieta „Biography” staje teraz 44 px od góry okna (Tablet 36 px). Skutek uboczny: w spoczynku tekst zaczyna się 28 px wyżej, bliżej górnej krawędzi zdjęcia.
- 2026-12-18: usunięta etykieta „Biography” (`hfDp1fDum`) z tekstu w lewej kolumnie sekcji 2 About (prośba Piotra). Tekst zaczyna się od akapitu wstępnego.

## 2026-12-18 - ED Official: cieńsza kreska ziemi, kolejność i odstęp linków w nawigacji
- Kreska ziemi 1,53 -> 1,2 px na About (`mIey9nvc8`, `FwDVdveYP`) i Projects (`MW1z7WwjH`), wszystkie breakpointy (prośba Piotra: kreska wyglądała nierówno).
- navi-top (`kXt1_NbzS`), ramka `nav-links` `X8S4AIqjW`: kolejność linków zamieniona na Projects, About (oba warianty Navi white / Navi black).
- Odstęp linków od hamburgera (zmienna komponentu „Links-hamburger gap” `vb3meuboG`) na instancji top-bar w szablonie Navi-Footer: 24 -> 144 px na Desktop `k71iw8WZV`, Tablet landscape `JtKXhT5kRk71iw8WZV` i Tablet `HP104kvZBk71iw8WZV`. Phone `WqXfnilYrk71iw8WZV` bez zmian (18 px).
- Do obserwacji: pasek nawigacji jest fixed (68 px) i wraca przy scrollu w górę, a tekst sticky w sekcji 2 About staje 44 px od góry - może wtedy wchodzić pod logo.
- 2026-12-18, układ drzew na About, piąta runda: Piotr odrzucił 7a, 7b, 6b i 2b. W grze zostają 1a (obecny układ), 1b, 2a i 6a: `/mnt/project-files/ewa-dabrowska/about-propozycje-5-A-kreska.png` i `about-propozycje-5-B-trawa.png`. Czekamy na wybór.
- 2026-12-18: z akapitu wstępnego bio na About (`N6gdawDie`) usunięte „(b. 1989, Warsaw)” (prośba Piotra). Piotr chce skrócić tekst do dwóch akapitów i sam wskaże, co wyciąć - czekamy na jego wskazanie (teraz są trzy: lead, body 1 `W8cKobBEW`, body 2 `SjW000TfW`).
- 2026-12-18: bio na About, body 1 `W8cKobBEW`: lista państw zastąpiona przez „have been made in places across Europe.” (prośba Piotra). Uwaga: na dawnej liście była Armenia, którą nie zawsze zalicza się do Europy. Dalej trzy akapity, Piotr dyktuje kolejne skróty.
- 2026-12-18: poprawka brzmienia w body 1 `W8cKobBEW`: „have been made in various places around Europe.” (wersja wybrana przez Piotra).
- 2026-12-18: bio na About skrócone do dwóch akapitów (dyktował Piotr). Usunięte zdanie o studiach („She graduated with honours in 2018… Prof. A.J. Pastwa.”), zdanie „Her installations… in various places around Europe.” dopisane do leadu `N6gdawDie`, węzeł body 1 `W8cKobBEW` usunięty. Zostają: lead `N6gdawDie` i body 2 `SjW000TfW`. Piotr rozważa jeden font dla całego tekstu, fontu jeszcze nie wybrał.
- 2026-12-18: oba akapity bio na About (`N6gdawDie`, `SjW000TfW`) mają maksymalną szerokość 560 px (szerokość 1fr bez zmian). Na oknie 1200 px kolumna ma 460 px, więc limit działa dopiero na szerszych ekranach.
- 2026-12-18: nawigacja, Desktop `k71iw8WZV`: „Links-hamburger gap” 144 -> 204 px (kolejne +60 px). Tablety 144, Phone 18 bez zmian. Odstęp między linkami („Links gap”) to nadal 32 px - Piotr prosił o „zwiększenie do 24”, co się wyklucza, czekamy na doprecyzowanie.
- 2026-12-18: nawigacja, Desktop `k71iw8WZV`: odstęp między linkami Projects i About („Links gap” `VyGydYDfE`) 32 -> 40 px (decyzja Piotra). Tablety 32, Phone 18 bez zmian.

## 2026-12-18 - About: grafika z Ewą i drzewami jako komponent z wariantami (ED Official)

- Grupa „Ewa i brzoza” na stronie About to teraz natywny komponent Framera „About - grafika (Ewa i drzewa)” (`s6HLGVkdg`), instancja na stronie: `yW_kYintS` (repliki Tablet/Phone zachowały swoje pozycje). Bez kodu.
- Warianty: „Obecny” (`jhdhrSHOT`, układ sprzed zamiany), A1a `H5Sj3ajto`, A1b `bY1NKFlvj`, A2a `eGNuM8XNP`, A2b `E9VjFsy0_`, A6a `JiPjpHZMm`, A6b `sgoLr9A9N`, A7a `esBNysRE5`, A7b `D4HFv2RXE` (z ostatniej serii propozycji A).
- Na stronie wybrany na razie wariant **A6b** (wszystkie breakpointy). Ostateczny wybór nadal otwarty.
- Kreska ziemi nie jest częścią komponentu (jest wspólna dla wszystkich wariantów, zostaje osobnym elementem strony).
- Technicznie: w wariancie głównym są dwa ukryte elementy zapasowe (Brzoza 4, Krzew 2), pokazywane w wariantach A2 i A7. Rysunek drzewa nie skaluje się sam ze zmianą rozmiaru ramki - inny rozmiar drzewa w wariancie = nadpisane ścieżki `d` (przeliczone współrzędne) + rozmiar ramki. Ewa jest najwyżej w kolejności warstw (zasłania drzewa).
- Pozycje w wariantach A: x lokalny = x z makiety - 133 (na Desktopie układ pokrywa się z propozycjami). W A2 i A7 elementy z lewej wychodzą poza lewą krawędź na Phone - do poprawy, jeśli któryś z nich zostanie wybrany.

## 2026-12-18 (późno) - About: prześwity pod pachami Ewy, wariant 10 (ED Official)

- Wypełnienie sylwetki Ewy (`WFQukdqi0` w komponencie `s6HLGVkdg`) nie zakrywa już prześwitów między rękami a tułowiem (prośba Piotra) - widać przez nie drzewa. Framer przyjmuje tylko jedną zamkniętą ścieżkę na warstwę, więc wycięcia są zrobione „szczeliną”: obrys wchodzi do prześwitu od łokcia i wraca tą samą drogą (punkty `10.5 96.75` i `152 93.5`).
- Piotr sam dodał wariant „Variant 10” (`VxbW3NPY5`). Na jego prośbę, bez zmiany pozycji pni: najmniejsza brzoza (Brzoza 2) skrócona z 212 do 175 px, żeby czubek nie chował się za łokciem; ostatnia brzoza z prawej (Brzoza 3) skrócona o 40 px (351 → 311 px).
- Przypomnienie: zmiana wysokości drzewa w wariancie = przeliczone ścieżki `d` + rozmiar ramki (sama zmiana rozmiaru ramki przycina rysunek).

## 2026-12-19 - About: wariant 10 na stronie, znikająca mała brzoza (ED Official)

- Piotr ustawił na stronie About wariant „Variant 10” (`VxbW3NPY5`) na wszystkich breakpointach.
- Mała brzoza nie była widoczna na stronie, bo wariant 10 ma szerokość 275 px, instancja na stronie 230 px, a brzozy i krzew były w nim przypięte do prawej krawędzi - na stronie przesuwały się o 45 px w lewo i mała brzoza chowała się za nogą Ewy. Naprawa: w wariancie 10 elementy przypięte do lewej (te same pozycje co na canvasie komponentu).
- Zasada dla tego komponentu: elementy w wariantach przypinać do lewej i do dołu, nie do prawej - wtedy strona wygląda tak samo jak canvas komponentu, niezależnie od szerokości ramki wariantu.

## 2026-12-19 - About: sekcja 2 przebudowana wg makiety C z rundy 2 (ED Official)

- Decyzja Piotra: wariant C, bez numerków przy kategoriach; duży tekst z etykietą „The Artist” trochę wyżej niż w makiecie (padding górny kolumny tekstu 80 px zamiast 150; zdjęcie nadal zaczyna się wyżej).
- Sekcja 2 `sO7OTbyM1`: stack pionowy, wyśrodkowany, padding 120 / 40 / 140 / 40 (Tablet 96 / 24, Phone 64 / 16 - bez zmian). W środku „Treść (wąska, maks. 920)” `PptwEq4DA` (gap 120 / 96 / 64):
  - wiersz „The Artist” `Zl7x1yq0C`: kolumna tekstu `ORiib6YUZ` (maks. 540, Tablet 440) z etykietą `Y9DGd1fO7` (preset Heading 2) i leadem `N6gdawDie` (preset Body 1, 36 px); zdjęcie w ramce `pFjenpbkA` 270 × 345 (Tablet i Phone 240 × 306), kadr od góry, dół przycięty. Na Phone tekst nad zdjęciem.
  - „Kategorie (wiersze)” `qQJeHEu18`: Media `BTFDkXL16`, Themes `Ixa5Auf6g`, Materials `MZr2ix3zl` - kreska 1 px, tytuł (Body 1, h3, szer. 360 / 240, na Phone nad opisem) i opis (Heading 4, kolor Night).
- Usunięte: efekt sticky i stara kolumna tekstu; z leada zdanie „Her installations, happenings, sculptures, drawings and land art have been made in various places around Europe.”; akapit „Her work invites reflection on the condition of the planet and on how we treat the environment and other living beings. She looks for ways to bring her two main fields, music and sculpture, into one creative process.” (treść jest teraz w wierszach Media i Themes; zdania zachowane tutaj, gdyby miały wrócić).
- Sekcja 3 „pusta, na później” `Nhg7RsXEU` ukryta (nie usunięta).
- W makiecie lead miał 46 px, a opisy bezszeryfowe 16 px; na stronie użyte istniejące presety (36 px szeryf, 18 px szeryf). Do decyzji Piotra, czy robić nowe presety.

## 2026-12-19 - About: sekcja 2 szersza (podział 2/3 + 1/3), teksty ręczne, noga i uśmiech Ewy (ED Official)

- **Szerokość i podział:** wrapper `PptwEq4DA` maks. 1120 px (cała szerokość treści przy 1200, było 920). Jedna oś pionowa na 2/3 szerokości:
  zdjęcie zajmuje prawą 1/3 (360 × 460, Tablet 254 × 325, Phone 280 × 358), a opisy kategorii zaczynają się dokładnie na lewej krawędzi zdjęcia
  (tytuły kategorii mają szerokość 736 px Desktop / 484 px Tablet, opis = reszta). Kolumna leadu maks. 620 px. Powód: Piotr - kolumna za wąska, zdjęcie za małe,
  ma być proporcjonalnie i z wyraźnym podziałem.
- **Teksty jak na makiecie C bez nowych stylów (prośba Piotra):** lead, tytuły i opisy kategorii NIE mają presetu (`textStylePreset: null`), wartości ręczne:
  lead Instrument Serif 46 / 36 / 28 px, interlinia 1.08; tytuły Instrument Serif 44 / 34 / 28 px, interlinia 1.1; opisy Instrument Sans 400 16 px / 24 px.
  Label „The Artist” zostaje na Heading 2. Do uporządkowania przy porządkach typografii (backlog).
- **Lewa noga Ewy** (komponent `s6HLGVkdg`): ścieżki lewej nogi i buta przesunięte w dół (do 3,2 px, płynnie od biodra), obie podeszwy na y 312,8 - but dotyka ziemi.
- **Uśmiech** `R1_z4FsQe`: jedna łagodniejsza krzywa, kreska 1,41 px; dwie kreski kącików usunięte.
- **Lekcja:** kontener kształtu z nadpisanym rozmiarem w wariancie potrafi pokazywać stary render po zmianie ścieżek w wariancie głównym; pomaga minimalna zmiana
  rozmiaru (np. szerokość 157 -> 156,5).

## 2026-12-19 - About: sekcja 2 na pełną szerokość jak Intro, podział 2/3 + 1/3 płynny (ED Official)

- Piotr: sekcje pod Intro nie mogą być węższe niż Intro (w podglądzie na ok. 1678 px było widać węższą kolumnę 1120). **Zasada: sekcje About mają tę samą
  szerokość co Intro** (padding boczny 40 / 24 / 16, maks. 1680), bez własnego węższego `maxWidth`.
- Wrapper `PptwEq4DA` bez `maxWidth`. Podział zrobiony proporcjami zamiast pikseli: kolumna tekstu i tytuły kategorii `2fr`, zdjęcie i opisy `1fr`, odstęp 24 px
  (Desktop i Tablet; Phone bez zmian, w pionie). Limit szerokości leadu przeniesiony na sam tekst (`N6gdawDie` maks. 620 px, Tablet 440).
- Zdjęcie `pFjenpbkA`: szerokość `1fr`, wysokość auto - pokazuje cały kadr 2:3 (wcześniej przycięte do 360 × 460). Na bardzo szerokim ekranie rośnie razem z kolumną
  (ok. 525 px szerokości przy 1680).
- Nie sprawdzone w Preview powyżej 1200 (zrzuty tylko 1200 i 810).

## 2026-12-19 - About: label „Ewa Dąbrowska” i nowy początek leadu (ED Official)

- Label `Y9DGd1fO7`: „The Artist” -> „Ewa Dąbrowska”. Lead `N6gdawDie`: „Sculptor and land artist working with light, found materials: paper, old upholstery foam
  and sticks gathered from the forest floor.” (bez „Ewa Dąbrowska is a”). Decyzja Piotra.
- **Uwaga techniczna:** lead ma osobne kopie tekstu na Tablet i Phone (skutek ręcznych rozmiarów na breakpointach) - przy zmianie treści poprawiać wszystkie trzy
  (`N6gdawDie`, `PF3Ja7o5PN6gdawDie`, `HQkBcs2hPN6gdawDie`) i sprawdzać.

## 2026-12-19 - About sekcja 2: tekst sticky przy zdjęciu (ED Official)

- Prośba Piotra: tekst (label + lead) stoi, zdjęcie się przewija, „tak jak wcześniej”; tekst ma się zatrzymać, gdy jego górna krawędź dojedzie do górnej krawędzi
  (zdjęcia). Moja interpretacja (do potwierdzenia przez Piotra w Preview): górna krawędź tekstu zatrzymuje się 44 px od góry okna, czyli tam, gdzie wcześniej ustalony postój.
- Kolumna `ORiib6YUZ` „Tekst (sticky)”: `position: sticky`, `positionStickyTop` **-36 px** (Tablet **-24 px**), bo kolumna ma górny padding 80 / 60 px
  (80 − 36 = 44; 60 − 24 = 36). Phone: relative, bez sticky. Droga postoju = wysokość zdjęcia minus wysokość kolumny tekstu.
- Zdjęcia nie poszerzano - Piotr jeszcze nie wybrał sposobu (szerszy oryginał / Generative Expand / inne przycięcie).
- Nie sprawdzone w Preview ze scrollem (brak takiego narzędzia w wątku).

## 2026-12-19 - About sekcja 2: wiersze Media / Themes / Materials pojawiają się przy scrollu (ED Official)

- Prośba Piotra: natywnie, bez kodu, wiersze mają się pojawiać jeden po drugim podczas przewijania.
- Na wierszach `BTFDkXL16`, `Ixa5Auf6g`, `MZr2ix3zl` natywny **Appear** (`appearEffect`): trigger `onInView`, próg 0,4, bez powtórki; start opacity 0 i y +32 px;
  tween 1,1 s, ease [0.16, 1, 0.3, 1]; opóźnienie 0 / 0,15 / 0,3 s (żeby wchodziły po kolei także wtedy, gdy wszystkie trzy są w oknie naraz).
  Dziedziczone na Tablet i Phone. Kreska nad wierszem wjeżdża razem z wierszem.
- Nie sprawdzone w Preview ze scrollem.

## 2026-12-21 - ED Official: etykiety Explore Projects i My Journey ukryte (na razie)

- Prośba Piotra (głosowo): wyłączyć na razie widoczność tych kafelków na Home.
- `C9Lm4Kt5r` i `L3ltpStgn` (wszystkie breakpointy): visible false. Nic nie usunięte. Same paski `ZdUJ_Njfj` / `ajV8mxNu0` (sticky, 68 px) zostają, więc w ich miejscu jest puste miejsce.
- Przywrócenie: włączyć widoczność tych dwóch warstw.
- Tego samego wieczoru, na prośbę Piotra („na razie tak”): ukryte też całe paski `ZdUJ_Njfj` (Explore bar) i `ajV8mxNu0` (About bar), wszystkie breakpointy, visible false. Puste miejsce zniknęło. Przywrócenie: włączyć widoczność pasków i etykiet.

## 2026-12-21 - ED Official: etykiety Explore Projects i My Journey kwadratowe, delikatniejszy cień

- Prośba Piotra: „nie z zaokrągleniem, tylko kwadratowe” i „cień pod nimi trochę delikatniejszy”.
- `C9Lm4Kt5r` (Explore) i `L3ltpStgn` (My Journey), wszystkie breakpointy: radius 999px → 0px.
- Cień Explore: było `0 1px 2px rgba(0,0,0,.1)`, `0 4px 14px rgba(0,0,0,.08)`; jest `0 1px 2px rgba(0,0,0,.05)`, `0 2px 8px rgba(0,0,0,.04)`. My Journey nadal bez cienia.
- Reszta wariantu D2 (rozmycie, półprzezroczystość, ramki) bez zmian.

## 2026-12-19 - ED Official: paski sekcji na Home jako szklane pigułki (wariant D2, na próbę)
- **Prośba Piotra:** paski „Explore bar” `ZdUJ_Njfj` i „About bar” `ajV8mxNu0` za bardzo przypominały nawigację, a przy scrollu w górę logo zasłaniało napisy. Wybrany wariant D2 (obrazek `paski-sekcji/D2-szklana-pigulka-ramka.png`), wprowadzony na próbę.
- **Zasada:** zmiany tylko wewnątrz stacków. Sticky (top 0), wysokość 68 px, z-index i efekty stacków bez zmian.
- **Co zmienione (D / T / P):** ramki „Content-wrapper” (`C9Lm4Kt5r`, `L3ltpStgn`, nazwy bez zmian) są teraz pigułkami: szer. auto, wys. 42, padding 8/12/8/20, gap 12, środek, radius 999, overflow visible, Background Blur 14 px. Explore: fill biel 55 %, ramka 1 px rgba(27,27,27,0,1) (Text Black 10 %), cień 0 1 2 / 0 4 14 (jak wariant B), zIndex 1. About: fill rgba(40,40,40,0,55), ramka 1 px biel 14 %. Ikony: Explore 16×26, My Journey 22×22. Kreski `bar-line` (`D23WtL5gY`, `oOnsCDydb`) ukryte (nie usunięte). Stacki bez tła (fill usunięty); About bar rozkład center.
- **Nowa warstwa `bar-bg` `LiPR87xT4`** (pierwsze dziecko Explore bar, absolute, piny 0, Paper, bez kliknięć): Main ma ciemne tło (Night), więc bez niej między hero a Projects był ciemny pas 68 px. Scroll Transform: krycie 1 na start, 0 od znacznika `dVDQYPoId` („Trigger · subtext start”, 160 px po przyklejeniu paska), tween 0,4 s - po przyklejeniu tło znika i pod pigułką widać rozmyte zdjęcia.
- Cofnięcie: historia wersji Framera (stan sprzed 2026-12-19 00:00 UTC).

## 2026-12-19 - About sekcja 2: label nad leadem ukryty (ED Official)

- Piotr: usunąć nagłówek „Ewa Dąbrowska” nad dużym tekstem. Label `Y9DGd1fO7` ukryty (`visible: false`, nie skasowany) na wszystkich breakpointach.
  Lead zaczyna się teraz w miejscu labela, więc sticky bez zmian (górna krawędź tekstu staje 44 px od góry okna, Tablet 36).
- Zdjęcie bez zmian - Piotr: „Nic na razie ze zdjęciem na About. Jest okej.”
- 2026-12-19: większy odstęp między kreskami w wierszach Media / Themes / Materials (prośba Piotra; animacja Appear potwierdzona w Preview jako działająca).
  Padding treści wierszy (`feZ2D3Cqi`, `NRBtBL7rt`, `R6NboXjEB`): 26/34 -> **40/56 px** (Desktop, Tablet), Phone 20/28 -> **28/40 px**.

## 2026-12-19 - About intro: grafika wyśrodkowana na Phone (ED Official)

- Prośba Piotra: na mobile grafika (Ewa i drzewa, wariant 10) w intro ma być na środku. Instancja `HQkBcs2hPyW_kYintS`: `left` -26 -> **24 px** (szer. 230 bez zmian).
  Rysunek zajmuje teraz ok. 72-326 px z 390, drzewa mieszczą się w ekranie. Desktop (left 113) i Tablet (right 9,5) bez zmian.
- Ograniczenie: to pin w pikselach, więc idealny środek jest przy 390 px; na węższych / szerszych telefonach przesunięcie o połowę różnicy szerokości.
  Próba z `centerAnchorX` 50% nie zadziałała przez API (instancja zostaje bez pinu poziomego) - prawdziwe centrowanie do ustawienia ręcznie w panelu (pin środkowy).
- 2026-12-19, Phone: lead sekcji 2 wyśrodkowany (`HQkBcs2hPN6gdawDie` `textAlignment: center`) i zdjęcie pod nim na środku (`HQkBcs2hPZl7x1yq0C` `stackAlignment: center`). Prośba Piotra, tylko mobile; Desktop i Tablet bez zmian.
- 2026-12-19, Phone, About sekcja 2 - rytm pionowy (prośba Piotra o dopracowanie odstępów na mobile), siatka co 8 px: lead -> zdjęcie 32 -> **40**;
  zdjęcie -> pierwsza kreska 64 -> **72**; wiersze kategorii padding 28/40 -> **32/40**, tytuł -> opis 10 -> **12**; dół sekcji 64 -> **72**; góra sekcji 64 bez zmian.
  Intro na Phone bez zmian. Desktop i Tablet bez zmian.

## 2026-12-19 - About intro: trawa na ziemi znów widoczna (ED Official)

- Prośba Piotra: pokazać trawę na ziemi w intro. Włączona widoczność 40 ścieżek kępek w obu kształtach ziemi (`YdYlA8qD4` i `DE9hM31K_`; sam kształt `DE9hM31K_` nadal ukryty jak wcześniej).
  Dawne 4 kępki u nasady brzozy już nie istnieją (grafika jest teraz komponentem `s6HLGVkdg`).
- Uwaga: kępki są przypięte do linii, nie do grafiki - pojedyncza kępka wypada tuż przy butach Ewy i przesuwa się względem niej przy zmianie szerokości okna.

## 2026-12-19 - About intro: trawa jako część grafiki, gęsta przy Ewie, rzednie na boki (ED Official)

- Uwagi Piotra: (1) trawa nie może się przesuwać względem grafiki przy zmianie szerokości okna; (2) ma być jej najwięcej przy Ewie i drzewach, potem szybko coraz mniej,
  tylko trochę poza grupę, na pewno nie na całą szerokość ekranu.
- Kępki na linii ziemi (`YdYlA8qD4`, `DE9hM31K_`) znów ukryte - zostaje sama linia. To zastępuje wpis z tego samego dnia o przywróceniu trawy na linii.
- Nowy kształt **„Trawa”** `R50udZi92` w komponencie `s6HLGVkdg` (wariant główny, dziedziczony przez wszystkie warianty; pod Ewą w kolejności warstw): 16 kępek
  (36 kresek, kreska 1,41 px, kolor linii), left −70, bottom 1,5, 410 × 12 px, **fill musi być null** (domyślnie API daje biały i zasłania linię), `top` musi być null.
  Kępki od −62 do 330 px względem lewej krawędzi komponentu; odstępy rosną na boki (14 -> 22 px), wysokość maleje. Pozycje dobrane pod wariant 10;
  w innych wariantach nie sprawdzane.
- Tablet: instancja grafiki przypięta teraz do lewej (`left` 14,5 px zamiast `right` 9,5) - wcześniej przesuwała się o 1/3 zmiany szerokości okna względem linii.
  Na Desktop i Phone grafika i linia były już przypięte do lewej.
- Znane: na Tablet i Phone skrajne lewe kępki wychodzą poza początek linii ziemi (linia zaczyna się na marginesie strony).
- 2026-12-19: trawa `R50udZi92` przerzedzona (Piotr: kępki za gęsto) z 16 do **8 kępek** (19 kresek): pozycje −8, 70, 122, 166, 229, 258, 288, 330 px względem lewej
  krawędzi komponentu. Lewy skraj skrócony do −8 px, więc na Tablet i Phone żadna kępka nie wychodzi przed początek linii ziemi.

## 2026-12-19 - About sekcja 2: mniejszy górny padding, zdjęcie wygląda zza dolnej krawędzi ekranu (ED Official)

- Prośba Piotra: po załadowaniu strony góra zdjęcia ma lekko wystawać nad dolną krawędź okna. Intro ma 88vh (Phone 85vh), więc pod nim zostaje 12 % wysokości okna.
- Górny padding `sO7OTbyM1`: Desktop 120 -> **40 px**, Tablet 96 -> **48 px**, Phone 64 -> **40 px**. Wyliczenie (nie sprawdzone w Preview): okno 800 px - widać ok. 56 px zdjęcia,
  900 px - ok. 68 px, tablet 1080 px - ok. 82 px. Okno niższe niż ok. 340 px (Desktop) nie pokaże zdjęcia. Na Phone pod intro jest najpierw duży tekst, więc
  wystaje tekst (ok. 85 px przy 844 px), nie zdjęcie.

## 2026-12-19 - About sekcja 2: jeszcze większe odstępy wierszy i ikonki przy nagłówkach (ED Official)

- Odstępy między kreskami (druga prośba Piotra o zwiększenie): padding treści wierszy 40/56 -> **56/80 px** (Desktop, Tablet), Phone 32/40 -> **40/56 px**.
- **Ikonki kreskowe przy Media / Themes / Materials** (prośba Piotra: mała grafika przy każdym nagłówku): natywne kształty wektorowe 36 × 36 px, kreska 1,41 px,
  kolor linii, fill null. Media = ołówek z kreską `kNvzmpz5z`, Themes = kiełek `QqTjFPFvQ`, Materials = wiązka patyków `xT8KPYrDp`.
  Tytuł i ikona siedzą w nowej ramce „nagłówek (ikona + tytuł)” (`ujY6WPLco`, `NUgqovurV`, `tt3pY8taF`): stack poziomy, gap 16 (Phone 12), szerokość 2fr (Phone 1fr);
  tytuły mają teraz szerokość 1fr wewnątrz tej ramki. Oś 2/3 + 1/3 bez zmian.
- Motywy ikon to moja propozycja - do akceptacji Piotra.
- 2026-12-19: Piotr - zdjęcie jeszcze trochę wyżej i tekst wyżej, żeby po załadowaniu strony wystawał też kawałek tekstu. Górny padding sekcji `sO7OTbyM1`
  40 -> **24 px** (Tablet 48 -> **32**; Phone 40 bez zmian). Kolumna tekstu `ORiib6YUZ`: górny padding 80 -> **32 px** (Tablet 60 -> 32), a `positionStickyTop`
  −36 -> **12 px** (Tablet −24 -> **4 px**), żeby postój sticky został 44 / 36 px od góry okna. Wyliczenie dla okna 800 px: widać ok. 72 px zdjęcia i ok. 40 px tekstu
  (pierwsza linijka prawie cała); 900 px: 84 / 52 px. Nie sprawdzone w Preview.
- 2026-12-19: lead sekcji 2 About - wybór Piotra (żeby nie powtarzać „working with” z nagłówka intro; „making work” odrzucone): **„Sculptor and land artist drawing on
  light and found materials: paper, old upholstery foam and sticks gathered from the forest floor.”** Zmienione na wszystkich trzech kopiach tekstu (D / T / P).
  Uwaga: „light and found materials” (z „and”) czyta się jako „światło i materiały znalezione”, wcześniej „light, found” znaczyło „lekkie, znalezione” - zgłoszone Piotrowi.
- 2026-12-19: Piotr potwierdził, że „light” w leadzie About znaczy **lekkie materiały** („Zmieńmy na light materials, czyli lekkie materiały”). Lead wraca do przecinka:
  **„Sculptor and land artist drawing on light, found materials: paper, old upholstery foam and sticks gathered from the forest floor.”** (D / T / P).
  Słowo „found” zostawione (moja decyzja - Piotr powiedział tylko „light materials”; zgłoszone mu do potwierdzenia).

## 2026-12-19 - About sekcja 2: lead bez „found”, próba efektu „słowo po słowie” (ED Official)

- Lead `N6gdawDie` (D / T / P), decyzja Piotra: **„Sculptor and land artist drawing on light materials: paper, old upholstery foam and sticks gathered from the forest floor.”**
- **Efekt tekstu (próba, natywny Text Effect):** `textEffect` na leadzie - słowo po słowie (`tokenization: word`), start opacity 0,25, każde słowo dochodzi do pełnej czerni
  (tween 0,5 s, kolejne słowa co 0,09 s, całość ok. 2 s), trigger `onInView` z progiem 1 (cały tekst w oknie), bez powtórki. Dziedziczone na Tablet i Phone.
- **Ograniczenie natywne:** Text Effect przyjmuje tylko triggery `onInView`, `onMount`, `onScrollTarget` - animacja biegnie w czasie, NIE da się jej powiązać z postępem scrolla
  (słowo ciemnieje dokładnie wraz z przewijaniem). Wersja „przyklejona do scrolla” wymagałaby osobnej warstwy na każde słowo ze Scroll Transform albo kodu - nie robione.
- Stan zastany: Piotr sam przywrócił leadowi preset Body 1 `XPPeAIioJ` (maks. szer. 540, Tablet 440) i zmienił górny padding kolumny tekstu na 40 px - zostawione bez zmian.
  Poprzedni wpis o ręcznych rozmiarach leadu (46 / 36 / 28) jest więc nieaktualny dla leadu.

## 2026-12-19 - About: grubszy kok Ewy z białym środkiem (ED Official)

- Prośba Piotra: warianty fryzury A-E odrzucone; zamiast tego mała poprawka obecnej głowy - kok wystający z lewej grubszy, z bielą w środku (wcześniej obie kreski prawie się pokrywały). Wybrany wariant 1 z `ewa-dabrowska/glowa-ewy-wlosy/kok-grubszy-propozycje.png` (ok. +2 px szerokości).
- Komponent `s6HLGVkdg`, Ewa `cjO5Z2q8J` (wariant główny, dziedziczą wszystkie warianty): ścieżki `ltib2v9zT` „Kok - zewnętrzna kreska” i `g007fQ6VM` „Kok - wewnętrzna kreska” mają nowe `d` (obie kończą się w 67.7 30.8 i 66.4 50.2, więc kok jest zamknięty).
- Nowa ścieżka `v_Ruft5Aa` „Kok - wypełnienie (biały środek)”: zamknięty kształt koka, fill token tła `qchUt9AVM`, bez obrysu, tuż nad wypełnieniem sylwetki (indeks 1) - zasłania drzewa za kokiem tam, gdzie kok wychodzi poza sylwetkę; ucho i kolczyk są rysowane nad kokiem.
- Nie sprawdzone w Preview (statyczna grafika, brak animacji); zrzuty canvasu D / T / P bez problemów, kształt potwierdzony w SVG komponentu.

## 2026-12-21 - About: kok niżej + porządek kresek głowy Ewy (ED Official)

- Prośba Piotra: kok o ok. 2 px krótszy, żeby nie dotykał barku; kreski nie mogą wchodzić jedna na drugą (szyja w brodę, uszy w głowę), a nakładające się kreski nie mogą dawać wrażenia grubszej linii.
- `cjO5Z2q8J` (wariant główny): kok (`ltib2v9zT`, `g007fQ6VM`, wypełnienie `v_Ruft5Aa`) kończy się na y 48.2 zamiast 50.2 (odstęp od linii marynarki), zaczyna się pod uchem (66.9 33.6) zamiast przechodzić przez ucho; szerokość bez zmian (do x ok. 60.8).
- Szyja `cYowYWhB5` / `wJycSV6cV` zaczyna się na linii brody (y 44.55), uszy `eFkSkpW6K` / `IzbsvbVMM` zaczynają się na linii twarzy (y 28.3).
- Czepek włosów `k921OrQxN` kończy się na linii twarzy (y 26) zamiast biec równolegle wewnątrz niej. Krótkie pasma `MJ1hP58mm` i `aN5fgOshk` (dublowały kontur twarzy) ukryte (`visible: false`, do przywrócenia).
- Kolczyki `GKb0rZuuR` / `vsA1ndlLA` mają białe wypełnienie (token tła), żeby kreska koka nie prześwitywała.
- Wariant 10 (używany na stronie) ma własne, wcześniejsze poprawki uszu i szyi (bardzo podobne) - zostawione bez zmian; kok, czepek, pasma i kolczyki dziedziczy z głównego.
- Porównanie: `ewa-dabrowska/glowa-ewy-wlosy/przed-po-2026-12-21.png` w plikach projektu. Nie sprawdzone w Preview (brak dostępu do przeglądarki); weryfikacja przez SVG komponentu.

## 2026-12-19 - About, sekcja 2: lead ciemniejący słowo po słowie ze scrollem (metoda Piotra)

- **Decyzja:** efekt zbudowany natywnie, bez kodu, sposobem podanym przez Piotra: każde słowo to instancja komponentu z dwoma wariantami, a wariant przełącza scroll section.
- **Komponent:** „Słowo leadu (jasne / czarne)” `GaHOswr6g`, zmienna tekstowa „Słowo” `VuneOzuL0`, warianty „Jasne” `SXlCI_LA_` (opacity 0.25) i „Czarne” `u9xSzeUF_` (opacity 1), przejście tween 0.35 s, tekst na presecie Body 1 `XPPeAIioJ`.
- **Na stronie:** stack `t9yR2kN9M` „lead - słowa (ciemnieją ze scrollem)” w kolumnie sticky `ORiib6YUZ` (wrap, gap 8, Tablet 6, maxWidth 540 / 440), 19 instancji. Każda ma `scrollVariantEffect` (onScrollTarget, threshold 0, replay) wskazujący własny znacznik i wariant „Czarne”.
- **Znaczniki:** 19 ramek 1 px w sekcji `sO7OTbyM1`, absolutne, `elementId` `lead-word-0…18`, top `k*18` px (Tablet `k*10` px), bottom 0. Krok to szacunek drogi sticky - do dostrojenia po obejrzeniu w Preview.
- **Phone:** stack słów ukryty, zostaje zwykły lead `N6gdawDie` (wyśrodkowany, z natywnym Text Effect). Na Desktop i Tablet zwykły lead jest ukryty (`visible:false`), nie usunięty.
- **Uwaga przy zmianie treści leadu:** tekst trzeba zmienić w trzech kopiach `N6gdawDie` (Phone) i w instancjach słów (Desktop, Tablet).
- **Ograniczenia:** odstępy między słowami to gap stacka, nie naturalna spacja; efekt niesprawdzony w przewijanym Preview (tu się nie da) - do potwierdzenia przez Piotra.
- 2026-12-19 (poprawka): Piotr - wariant 1 jeszcze o 2 px grubszy. Zewnętrzna kreska `ltib2v9zT` i wypełnienie `v_Ruft5Aa` przesunięte na zewnątrz (najdalszy punkt x 60.8 zamiast 62.8); wewnętrzna kreska bez zmian. Podgląd: `ewa-dabrowska/glowa-ewy-wlosy/kok-wdrozony.png`.

## 2026-12-19 - ED Official, Locations: dymki z lokalizacją przy pinezkach
- Prośba Piotra (rozmowa głosowa): po prawej stronie każdej pinezki na mapie dymek z nazwą lokalizacji, a za nią ikona „external link” (ta sama co w przyciskach zewnętrznych w Kronice: Lucide **External Link**, kwadrat ze strzałką w prawy górny róg).
- Pinezki są osobnymi warstwami w komponencie map frame `R9mXNEqJ8`, więc dymki to zwykłe warstwy natywne (bez kodu). Każdy dymek siedzi **w ramce swojej pinezki**, więc pojawia się i znika razem z nią (ten sam obrót i przejście).
- Dymki (w wariancie głównym Variant 1, reszta dziedziczy): Herd `PxXmE8sci` „Rouen, France”, Słoneczny Stwór `p7x6Db1yG` „Warsaw, Poland”, Pełzacze `wWlU4Cs6H` „Zawoja, Poland”, Kłos `gIzFXZDXH` „Bug Meadow, Poland”. Teksty i linki Google Maps wzięte z kafelków Locations tile.
- Wygląd: absolute, left 33 px (pinezka 25 + 8), bottom 8 px, stos poziomy gap 6, padding 5/10, tło Paper, delikatny cień, bez zaokrągleń (jak kafelki). Tekst preset **Caption big Underline** `fl31KKH4U` (od 2026-12-21; wcześniej Caption big `LGS6bhelZ`), ikona Lucide 14 px, kolor Text Black, grubość 1,5. Cały dymek jest linkiem do Google Maps (nowa karta, aria-label „… - open in Google Maps”).
- Phone (5 wariantów „(Phone)”, pinezka 20 px): left 27, bottom 6, padding 4/8, gap 5.
- **Warsaw bez linku i bez ikony** - kafelek Słonecznego Stwora nie ma linku do Map (TODO: link od Piotra).
- Zmiana nazwy miejsca = zmień tekst w dymku (komponent map frame) i w kafelku.

## 2026-12-19 - Kopiowanie maila w stopce (ED Official)
- Piotr chciał, żeby przycisk z ikoną obok maila w stopce kopiował adres do schowka, z wyglądem dokładnie jak teraz.
- Framer nie ma natywnej akcji „kopiuj do schowka”. Piotr zgodził się na **gotowy komponent Framera Copy Clipboard** (menu Insert) jako wyjątek od zasady „bez kodu” - nie piszemy kodu.
- Wdrożenie: niewidoczna instancja `cHDd3U0I3` nałożona na Email-button `F94DteMKJ` w szablonie Navi-Footer (szczegóły w framer-map.md). Nie zmieniono wyglądu ani struktury przycisku.
- Projekt Karoliny Hess (wzór od Piotra) nie był dostępny na koncie Framera - do ewentualnego porównania później.
- Pole success komponentu puste (jego wbudowany napis zmieniałby wygląd przycisku). Zamiast tego, na prośbę Piotra, **natywny dymek „Copied to clipboard”** (Relative Overlay nad przyciskiem, znika po 1,5 s) - Piotr chce sam dopracować jego wygląd i zachowanie, więc to zwykłe warstwy Framera (szczegóły w framer-map.md).
- 2026-12-22: Piotr sprawdził w Preview - kopiowanie i dymek działają.
- 2026-12-22: Prośba Piotra: hover przycisku - tło ciemne (Night, jak pod About na Home), ikona jasna (Paper). Zrobione natywnie: komponent „Copy email button” z wariantami Hover i Pressed (Pressed, żeby na telefonie przy dotyku też było widać stan). Ciemne tło przycięte maską do odręcznej ramki, żeby nie wychodziło poza nią. Odstęp maila od przycisku zmieniony z 24 na 16 px (prośba Piotra).
- 2026-12-22: Według nagrania Piotra: po kliknięciu ikona kopiowania zamienia się w wysuwający się ptaszek na ciemnym tle, po 1,5 s powrót. Dymek „Copied to clipboard” usunięty, bo ptaszek go zastępuje (decyzja Piotra). Przycisk zmniejszony do rozmiaru narysowanej ramki, wygląd bez zmian.


## 2026-12-21 - ED Official, Locations: dymki niżej + link dla Warszawy
- Prośba Piotra: dymki wyśrodkowane względem białego kółka w pinesce. Środek kółka jest 22 px nad czubkiem pineski (Phone 17,5 px), więc dymki: bottom **6 px** (było 8), w wariantach „(Phone)” **4 px** (było 6).
- Prośba Piotra: „Warsaw, Poland” prowadzi do Łąk Golędzinowskich - link Google Maps (wyszukiwanie „Łąki Golędzinowskie, Warszawa”) w dymku `p7x6Db1yG` (dodana ikona External Link `rmHVlb1J1`) i w kafelku Słonecznego Stwora `Ytv86yZmw` (pole locationLink). Teraz wszystkie 4 dymki mają link i ikonę.
- (cd., 2026-12-21) Prośba Piotra: nazwa miejsca w dymku podkreślona. Tekst dymków ma teraz preset **Caption big Underline** `fl31KKH4U` (ten sam co nazwa miejsca w kafelkach), zamiast Caption big. Dzięki temu wielkość tekstu zmienia się z breakpointami presetu (15 / 14 / 14 px).
- (cd., 2026-12-21) Prośba Piotra: osobny styl tekstowy na linki. Nowy preset **Links** `DqNWHRW9F` (folder Text Styles › Body): Instrument Sans 400, 15 px Desktop / 14 px Tablet i Phone, interlinia 140 %, -0,02 em, podkreślenie (offset 3 px, 0,05 em), kolor Text Black. Przypisany do tekstów 4 dymków (zamiast Caption big Underline). Do użycia przy kolejnych linkach tekstowych.
- (cd., 2026-12-21) Prośba Piotra: dymek nie może się obracać razem z pineską. Dymki wyjęte z ramek pinesek do własnych ramek **„dymek (bez obrotu)”** w warstwie ryciny (Herd `HcwNfU0ve`, Słoneczny `M08C_DpMq`, Pełzacze `rczi8oXtu`, Kłos `dbUxNb46R`): absolute, ten sam punkt co pineska (21,51 % / 44,76 %), 25 × 1 px (Phone 20 px), bez obrotu. Widoczność jak pineska w danym wariancie: pokazany = opacity 1, samo rozjaśnienie tween **0,4 s z opóźnieniem 0,6 s** (po obrocie pineski); schowany = opacity 0 bez przejścia. Położenie dymka w ramce bez zmian (left 33 / bottom 6, Phone 27 / 4). **Zmiana widoczności pineski w wariancie = zmień też jej ramkę dymka.**

## 2026-12-21 - About, sekcja 2: nowe, wyższe zdjęcie Ewy

- **Decyzja:** Piotr przysłał wyższą wersję zdjęcia Ewy („ewa about photo .jpg”, 1067 × 1952 px, więcej lasu u góry i buty u dołu) i kazał podmienić. Podmienione w ED Official w `cBNhnxdUx` (asset `LZ88cYkhq91IhYtjVsGJoukdCuc.jpg`), alt-text bez zmian.
- Poprzednie zdjęcie (1067 × 1600, asset `lwptAGCCDi3JWlQsyGf9c79wrA.jpg`) zostaje w plikach projektu: `about-zdjecie/ewa-dabrowska-about-oryginal.jpg`.
- Desktop i Tablet pokazują całe zdjęcie (ramka `pFjenpbkA` ma wysokość auto, więc jest teraz wyższa). Phone bez zmian: ramka 280 × 358 przycina kadr.
- (cd., 2026-12-21) Prośba Piotra: dymek bez opóźnienia względem pineski. Ramki „dymek (bez obrotu)” mają teraz to samo przejście co pineska (tween 0,6 s, opóźnienie 0,2 s) - dymek rozjaśnia się równo z obrotem pineski (wcześniej 0,4 s po 0,6 s).
- (cd., 2026-12-21) Prośba Piotra: większy padding góra/dół w dymkach. Desktop/Tablet padding **7 / 10** (było 5 / 10), bottom **4 px** (było 6, żeby środek dymka został na wysokości kółka pineski); Phone padding **6 / 8** (było 4 / 8), bottom **2 px** (było 4). Ikona External Link: grubość kreski 1,5 (w skali ikony Lucide 24 px; przy 14 px wygląda na ok. 0,9 px).
- (cd., 2026-12-21) Prośba Piotra: ikona External Link w dymkach grubsza - kreska **1,7** (było 1,5), we wszystkich 4 dymkach.

## 2026-12-21 - About, intro: linia ziemi ze Scroll Transform jak grafika Ewy

- **Decyzja (Piotr):** kreska pod Ewą (`kc3MFFlN1` „Ziemia”) dostała ten sam Scroll Transform co ramka grafiki `FXZCkmLaG` „1 - Ewa i brzoza”: onScroll, viewport start, y 0 → -160 px. Dzięki temu linia i grafika jadą razem. Wszystkie trzy breakpointy.
- Niesprawdzone w przewijanym Preview (tu się nie da); statyczne zrzuty bez zmian.
- (cd., 2026-12-21) Prośba Piotra: dymek wyśrodkowany względem **całej wysokości pineski** (nie kółka). Desktop/Tablet bottom **0 px** (było 4), Phone **-2 px** (było 2).

## 2026-12-21 - About, intro: kreska znika ze scrollem jak na Projects (+ Scroll Transform zostaje)

- **Decyzja (Piotr):** kreska pod Ewą ma ten sam efekt co kreska na Projects (zwija się od prawej do lewej przy scrollu w dół, wraca od lewej do prawej przy scrollu w górę) i dodatkowo zachowuje Scroll Transform y 0 → -160 px. To zastępuje wpis wyżej o samym Scroll Transform.
- **Wykonanie:** w sekcji `fNRC4CKvW` nowa instancja komponentu „bar-line (switch)” `njZpInVQw`: `vW3PYzC3E` „bar-line (ziemia, znika ze scrollem)” - absolute, left/right 40 (Tablet 24, Phone 16), bottom 40.3 (Phone 40.8), wysokość 3, width 100px przy obu pinach (auto dawało 200 px). Ma `scrollVariantEffect` (Visible `bMvGiCha0` / Hidden `Gw1NccVAS`) i `styleTransformEffect` skopiowany z `FXZCkmLaG`.
- **Znaczniki:** w `Main` `Iew9J7iGT` ramka `VIImChjV9` „scroll-markers (kreska intro)” z `s_y0n2sHS` (`about-line-show`, 0-30 px) i `RVD9GwAb5` (`about-line-hide`, od 30 px do końca). Nie usuwać.
- **Stara ziemia** `kc3MFFlN1` ukryta (`visible:false`) na D/T/P, nie usunięta; jej Scroll Transform zdjęty. Nowa kreska leży w tym samym miejscu (zmierzone na zrzutach, ten sam kształt ścieżki).
- Kępki trawy są częścią grafiki Ewy (`R50udZi92`), więc nie znikają razem z kreską.
- Niesprawdzone w przewijanym Preview.

## 2026-12-21 - About, sekcja 2: kolejne zdjęcie Ewy i podział pół na pół

- **Decyzja (Piotr):** nowe zdjęcie (szerszy kadr, 1413 × 1847 px, asset `uUkpXBPAOk6D31DNYDxXymMrgU.jpg`) w `cBNhnxdUx`; tekst i zdjęcie mają równe kolumny (było 2fr + 1fr). Zastępuje zdjęcie 1067 × 1952 z rana.
- **Wykonanie:** Framer odrzuca zmianę szerokości fr na kolumnie sticky `ORiib6YUZ`, więc została 2fr, a ramka zdjęcia `pFjenpbkA` dostała 2fr (Desktop, Tablet) - efekt to równe połowy. W panelu widać „2fr / 2fr”, nie „1fr / 1fr”. Phone bez zmian (ramka 280 × 358).
- Wiersze Media / Themes / Materials dalej 2fr + 1fr (Piotr mówił tylko o tekście i zdjęciu).

## 2026-12-21 - About, sekcja 2: podział tekst 1,5 : zdjęcie 1

- **Decyzja (Piotr):** pół na pół dawało za szerokie zdjęcie; ma być tekst 1.5fr, zdjęcie 1fr.
- **Wykonanie:** kolumna sticky `ORiib6YUZ` zostaje 2fr (Framer nie pozwala zmienić), ramka zdjęcia `pFjenpbkA` = 1.33fr (Desktop, Tablet), czyli ta sama proporcja 1,5 : 1. Phone bez zmian.

## 2026-12-21 - About, sekcja 2: tempo ciemnienia leadu związane z drogą sticky przy zdjęciu

- **Decyzja (Piotr):** słowa leadu mają ciemnieć równo na całej drodze, którą tekst przejeżdża przy zdjęciu; ostatnie słowo ciemnieje chwilę przed dojechaniem tekstu do dolnej krawędzi zdjęcia.
- **Wykonanie (zastępuje znaczniki co 18 / 10 px):**
  - W wierszu `Zl7x1yq0C` ramka `hqKBeMT4B` „znaczniki leadu - droga sticky”: absolute, top 0, bottom 200 px (Tablet 240 px = wysokość tekstu), szer. 1 px, stack pionowy bez odstępów. Jej wysokość = droga sticky przy każdej szerokości okna.
  - 19 dotychczasowych znaczników (`lead-word-0…18`) przeniesionych do niej jako sloty: relative, wysokość 1fr, ostatni 3.18fr - ostatnie słowo startuje na 85 % drogi. Piny top w % Framer odrzuca, stąd sloty fr.
  - `hE8iPE1wl` „znacznik leadu - koniec” (`lead-word-end`) w wierszu: bottom 0, wysokość 220 (Tablet 260) - trzyma wszystkie słowa czarne do końca zdjęcia.
  - Każda instancja słowa k ma w `scrollVariantEffect` sekcje: sloty k…18 + `hE8iPE1wl`, wszystkie → wariant „Czarne” `u9xSzeUF_`.
- Zmiana wysokości tekstu (inna liczba linii, inny padding) = poprawić bottom `hqKBeMT4B` i wysokość `hE8iPE1wl`.
- Niesprawdzone w przewijanym Preview (możliwe mignięcie na styku slotów - do oceny Piotra).

## 2026-12-21 - Strona projektu: rysunek pracy z pola CMS

- **Decyzja (Piotr):** każda praca, która ma rysunek, pokazuje go w Intro section, w lewej kolumnie, wyśrodkowany jak Słoneczny Stwór na /projects; ta sama grubość linii i kolor co grafiki na About / Projects. Źródło: komponenty „Grafika · X” ze strony „grafiki” w Design.
- **Wykonanie:** nowe pole obrazka w CMS Works **„Graphic (line drawing)”** `GrAph1cLn` (po Portrait image), wypełnione dla 22 prac (alt „Line drawing of <tytuł EN>”). W szablonie ramka `sP6YgNy9d` 270 × 356 z wypełnieniem z tego pola; kontener `ZhRF37Mu4` widoczny tylko, gdy pole jest ustawione (prace bez rysunku: samo intro z kreską podłogi). Kontener obniżony o 10 px (bottom 28,5), żeby rysunki stały na kresce.
- **Pliki rysunków:** Framer usuwa z SVG `vector-effect`, więc każdy rysunek jest zapisany w stałym pudełku 270 × 356 (rysunek dosunięty do dołu, wyśrodkowany), z grubością linii już przeliczoną na ok. 1,35-2,2 px i kolorem #1B1B1B wpisanym w plik. Nowy rysunek trzeba przygotować tak samo (inaczej linie wyjdą grubsze / cieńsze).
- **Uwaga:** zmiana koloru tokenu „Grafiki liniowe” nie zmieni tych obrazków (kolor jest w pliku).
- Tego samego dnia: sekcja Details - kolumna zdjęcia 1.33fr jak na About; z info content usunięte rok / lokalizacja / materiały / linki / credits (Piotr umieści je gdzie indziej), został duży napis.

## 2026-12-21 - Taniec deszczu: 2 nowe zdjęcia w galerii CMS

- Piotr dodał 2 zdjęcia (DSC01167, DSC01149; zimą, wśród drzew). Wgrane w 2400 × 1600 px do pola Gallery pracy Taniec deszczu (ma teraz 3 zdjęcia), z alt-tekstami EN. W układzie galerii trafiają do pary pod cytatem, więc poziome kadry są przycięte do pionu.

## 2026-12-21 - Strona projektu: pełne nazwy krajów i rysunki bez linii ziemi

- **Lokalizacja (Piotr):** w polu CMS Location kraj pełną nazwą po angielsku zamiast skrótu („Warsaw, PL” → „Warsaw, Poland”), 20 prac. Pole pokazuje się też w widoku listy na /projects. Osobne pole Country (kody) bez zmian.
- **Rysunki w polu „Graphic (line drawing)” (Piotr):** bez narysowanej linii ziemi, bo stoją na kresce podłogi intro. Wyjątki z linią/terenem: Płomyki, Pełzacze, Ślad, Billboard. Linię usunięto w 14 rysunkach (Animal, Do siebie, Duch sowy, Karmiąca, Kłos, Kroppemann, Leżąca bogini, Liście, Nowy gatunek, Płanetnik, Rekonstrukcja drzewa, Taniec deszczu, Wirowanie, Wszechkarmicielka); kępki trawy przy Kłosie i korzenie Rekonstrukcji zostały. Dół rysunków wyrównany do 344 px w pudełku 270 × 356. Herd, Państwo Gąbczakowie, Singers from Cered i Słoneczny Stwór nie miały linii.

## 2026-12-21 - „Leżąca bogini” → „Rzeźby kameralne”

- **Decyzja (Piotr):** praca zmienia nazwę. W CMS: Title i Original title „Rzeźby kameralne”, Title (EN) „Chamber Sculptures” (od 2026-12-28 „Small-Scale Sculptures”), alt-teksty (Cover, Gallery, rysunek) poprawione. Slug i Key zmienione na `rzezby-kameralne` (adres /projects/rzezby-kameralne; decyzja Piotra na karcie).

## 2026-12-21 - Rzeźby kameralne: galeria z 10 zdjęciami małych rzeźb

- Piotr przysłał 10 zdjęć (Leżąca bogini 02/03, Głowa olmecka 01/02, Płaskorzeźba 02, Głowa jesion 01/02, Głowa sosna 01, Głowa gips 02, Popiersie I malowane 02). Wszystkie dodane do galerii „Rzeźby kameralne” (11 zdjęć) - praca zbiera kameralne rzeźby. Pliki małe (425-800 px szer.), na dużych ekranach mogą wyglądać miękko - lepiej dostać większe od Ewy.
- Pozycje CMS Płaskorzeźba, Głowa olmecka, Głowy i popiersia ukryte jako Draft (decyzja Piotra, nie usunięte; i tak miały „Show on Works” wyłączone). Ich strony nie wejdą do publikacji.
- 2026-12-21 (Piotr): Portrait image Rzeźb kameralnych = Leżąca bogini 03 (to samo zdjęcie jest też w galerii). Short text pusty, więc lewa kolumna sekcji Details jest pusta.
- 2026-12-21: nowy rysunek liniowy „Rzeźby kameralne” (maska z drewna, wg zdjęcia od Piotra), narysowany przez Claude w stylu pozostałych (linie 1,89 / 1,35 px, #1B1B1B, bez linii ziemi). Na stronie Design „grafiki” jako ramka `LR4kGIGtH` (60 × 100, left 640 / top 480) - zwykła ramka z SVG, nie komponent jak pozostałe. Wersja 270 × 356 do CMS gotowa w plikach projektu (`ewa-dabrowska/strona-projektu/grafika-rzezby-kameralne-270x356.svg`), do CMS jeszcze nie wstawiona - czeka na akceptację Piotra.
- 2026-12-21 (Piotr): do galerii Rzeźb kameralnych dodane 2 zdjęcia Panny z kokiem (01, 02) - galeria ma 13 zdjęć. Pozycja CMS „Panna z kokiem” bez zmian.
- 2026-12-21 (Piotr): rysunek maski na stronie „grafiki” ma być edytowalny - zamiast obrazka SVG jest natywny wektor Framera: ramka `gmLjFAN6E` „Rzeźby kameralne” (51 × 97, left 640 / top 480) → kontener wektora `eiipRTa9R` z 24 ścieżkami (nazwy po polsku: Obrys maski, Oko lewe - powieka górna… Broda), kolor token „Grafiki liniowe”, linie 1,89 px (główne) i 1,35 px z krycie 70 % (cienkie). Stara ramka-obrazek `LR4kGIGtH` usunięta. Uwaga: zmiany w wektorze nie przechodzą same do pliku 270 × 356 dla CMS - przed wstawieniem do CMS trzeba go wyeksportować / przygotować na nowo.
- 2026-12-21 (Piotr): z galerii Rzeźb kameralnych usunięte Głowa gips 02 i Popiersie I malowane 02 - galeria ma 11 zdjęć. Uwaga techniczna: patch tablicy Gallery w CMS potrafi scalać zamiast nadpisywać (powstały duplikaty) - przy usuwaniu najpierw ustawić pole na null, potem nową tablicę, i sprawdzić liczbę.
- 2026-12-21 (Piotr): maska - podbródek poprawiony (bruzda pod wargą + łuk podbródka odwrócony, wypukły ku górze); Piotr sam usunął linie policzków w wektorze. Galeria Rzeźb kameralnych: pierwsze (szerokie) zdjęcie to Panna z kokiem 01 (z przodu).

## 2026-12-21 - Rzeźby kameralne: zdjęcie głowy z sosny obrócone do pionu
- Zdjęcie Głowa_drewno_sosnowe_01 (głowa leżała na boku) obrócone o 90° do pionu (czubek u góry), podmienione w galerii na tym samym miejscu (10. z 11), nowy alt. Prośba Piotra.

## 2026-12-21 - Maska (Rzeźby kameralne): owal i oczy
- Owal twarzy przerysowany bliżej zdjęcia: szerokie, zaokrąglone czoło, proste boki, lekkie poszerzenie przy żuchwie (wcześniej kształt „ogórka”).
- Oczy po analizie zdjęcia: oczodoły to płaskie, wydłużone „poduszki” powiek otwarte od strony nosa (wcześniej pełne koła jak okulary); szpara prawie prosta z lekkim zagięciem w dół przy nosie; źrenica jako mała kropka w wewnętrznej połowie; brwi usunięte (łuk brwiowy to górna krawędź oczodołu); zmarszczki od kącików oczu zaczynają się pod oczodołami.
- Zmiany wprowadzone w edytowalnym wektorze na stronie „grafiki” (gmLjFAN6E / eiipRTa9R); usunięte warstwy Brew lewa/prawa. Do CMS (pole Graphic) trafi dopiero po akceptacji.

## 2026-12-21 - Maska (Rzeźby kameralne): wektor z rysunku Piotra
- Piotr narysował maskę sam (PNG); zwektoryzowana wiernie (linie środkowe, wygładzone krzywe) i podmieniona w miejsce mojej wersji na stronie „grafiki” (gmLjFAN6E / eiipRTa9R, teraz 48×98, 43 edytowalne ścieżki).
- Grubość jak w innych grafikach: obrys 1.89 px, linie wewnętrzne 1 px (proporcja jak w rysunku), kolor token nsNStuS4a, bez przezroczystości.
- Pliki: project-files/ewa-dabrowska/strona-projektu/grafika-rzezby-kameralne.svg i -270x356.svg. Do CMS (pole Graphic) po akceptacji.
- Uzupełnienie (prośba Piotra „po prostu przerób na svg i wstaw obok”): dodatkowo wersja 1:1 bez poprawek, w oryginalnym rozmiarze PNG (896×1139) i z oryginalnymi grubościami (obrys 5.6 px, linie 3.3 px), źrenice jak na rysunku (dwie kreski). Na stronie „grafiki” obok siatki: ramka jSyowutFh / wektor YEQMZrqXS (left 1040, top 0), 46 edytowalnych ścieżek. Wersja przeskalowana (gmLjFAN6E) zostaje. Plik: grafika-rzezby-kameralne-rysunek-1do1.svg.
- 2026-12-21 wieczorem: Piotr zaakceptował maskę - grafika z węzła gmLjFAN6E (z jego ręcznymi poprawkami, 32 ścieżki) wstawiona do CMS Rzeźb kameralnych (pole Graphic, ramka 270×356, skala 3.2, linie 0.59/0.31 jak w innych grafikach). Widoczna w sekcji intro strony projektu.

### 2026-12-21 · ED Official: pasek nawigacji przybiera kolor tła sekcji (natywnie) - 🟡 (Preview + jeden krok ręczny)
- Prośba Piotra: pasek zostaje na swojej wysokości i ma kolor tła sekcji, nad którą jest. Wybrana wersja natywna (efekt przewijania, bez nowego kodu).
- Komponent navi-top `kXt1_NbzS`: warianty dostały pełne tło - **Navi white** `UM2pca82o` = token Night (ciemne sekcje), **Navi black** `X9aezXAzQ` i `WyPiokuKx` = Paper. Nowe warianty: **Navi grey (Locations)** `D3PxXGqkj` (rgb 240, jak sekcja Locations na /work) i **Navi footer** `dXwdV8c94` (token Line, jak stopka). Przejście między wariantami natychmiastowe (jak dotąd). Kreska pod paskiem bez zmian.
- Przełączanie: istniejący efekt Scroll Variant na `top-bar` w szablonie Navi-Footer (zmienne „Navi czarny od sekcji” / „Navi biały od sekcji”). Nowa zmienna szablonu **„Navi szary od sekcji”** `G6SwUyytn`. Na /work ustawione: czarny od Intro `S26bLNKJM`, szary od Locations `sB2PiVwIF`.
- **Krok ręczny (API nie wpina zmiennej szablonu jako celu efektu):** w szablonie Navi-Footer → top-bar → Effects → Scroll Variant → dodać sekcję „Navi szary od sekcji” → wariant „Navi grey (Locations)” (na każdym breakpoincie, jeśli efekt nie jest wspólny).
- Stopka: w istniejącym override `withNaviReveal` zmieniona tylko stała wariantu na stopce (`X9aezXAzQ` → `dXwdV8c94`), żeby pasek miał szare tło stopki. Bez nowej logiki.
- Powrót: usunąć fill z wariantów / historia wersji Framera.

### 2026-12-21 · ED Official: pasek bez hamburgera, linki Work · About · Contact przy prawej krawędzi
- Prośba Piotra: „usuń ikonę hamburgera z paska i zostaw samo Work, About i Contact przy prawej krawędzi”. Wykonane na wszystkich breakpointach (komponent wspólny).
- navi-top `kXt1_NbzS`: hamburger `M6zZu2sto` ukryty (`visible: false`, nie usunięty - do powrotu, gdy powstanie ekran menu). Nowy link **nav-link Contact** `F8m4TlFiq` (tekst `Sk8wlHDiq`, preset jak Work/About) w `nav-links` `X8S4AIqjW`.
- Link Contact: zmienna komponentu „Contact link” `WpOIUvyhj` ← zmienna szablonu Navi-Footer „Contact link” `csj_2bsl2` (jak „Back to top link”). Wartości na stronach: `/#contact`, `/work#contact`, `/about#contact`, strona projektu `/work/:FFbJUpHDa#contact` (z bieżącą pracą). Cel: znacznik 1×1 px **contact-marker (link Contact)** (absolute, dół `main`, elementId `contact`) na każdej stronie: Home `tFoOI9hw4`, Work `PjL7zTIxE`, About `cS0CZh2Kp`, projekt `kPkqzIkCu`. Węzły szablonu nie mają id na opublikowanej stronie, więc znacznik jest na stronach, nie w stopce. Nowa strona = dodać znacznik i wartość zmiennej.
- Zmienna „Links-hamburger gap” nie ma już wpływu (hamburger ukryty).
- 2026-12-21 (poprawka): Piotr dodał ręcznie sekcję „Navi szary od sekcji” w efekcie top-bar. Zgłoszenie: na /work pod koniec listy pasek robił się ciemny (Navi white). Prawdopodobna przyczyna: zmienna „Navi biały od sekcji” bez wartości na /work. Ustawiona na znacznik `PjL7zTIxE` (sam dół main, praktycznie nieosiągalny; na stopce i tak rządzi override). Do sprawdzenia w Preview. Zasada: na stronie, która ustawia którąkolwiek zmienną „Navi … od sekcji”, ustaw wszystkie trzy.
- 2026-12-21 (poprawka 2): nad Locations pasek dalej nie szarzał. Wniosek: efekt Scroll Variant źle dobiera warianty, gdy któraś z trzech zmiennych „Navi … od sekcji” jest pusta albo cele nie idą w kolejności strony (wcześniej Locations dostało wariant z 2. pozycji = ciemny). **Zasada:** na stronie z efektem ustaw wszystkie trzy zmienne, w kolejności czarny ≤ biały ≤ szary w dół strony; niepotrzebny cel = ten sam co następny albo znacznik na końcu strony. /work: czarny = Intro, biały = szary = Locations `sB2PiVwIF`. Home: czarny = `work`, biały = `about-scope`, szary = znacznik końca `tFoOI9hw4`. Do sprawdzenia w Preview.
- 2026-12-21: logo w pasku mniejsze o ok. 10 % (Piotr): Logo scale na `top-bar` 1 → 0,9 (D, T, TL), Phone 0,96 → 0,86. Lewa krawędź logo bez zmian (skalowanie od lewej).

## 2026-12-21 - Work i About, intro: cieńsza linia pod grafikami

- **Decyzja (Piotr):** linia pod grafikami w intro była odrobinę za gruba. Grubość **1,2 -> 1 px** na `/work` i `/about`, wszystkie breakpointy.
- **Wykonanie:** jedna ścieżka `MW1z7WwjH` w komponencie „bar-line (switch)” `njZpInVQw` (wspólny dla obu stron, także linia w widoku List na `/work`). Grafiki bez zmian (1,41-1,79 px na Desktop), więc linia jest od nich lżejsza.
- Strona projektu `/work/:slug` (zgoda Piotra tego samego dnia): linia `dBilkSoWz` (osobna kopia, ścieżki `aM_13M3so` i `uHO1nzg8I`) też **1,2 -> 1 px**, wszystkie breakpointy. Zmiana grubości w przyszłości = poprawić oba miejsca.
- 2026-12-21: odstęp między linkami Work · About · Contact („Links gap” `VyGydYDfE` na `top-bar`) = **24 px na wszystkich breakpointach** (Piotr; było D 40, T 32, P 18).
- 2026-12-21: wysokość paska (`top-bar`, wszystkie breakpointy) 68 → **60 px** (Piotr: mniej paddingu góra/dół; treść wyśrodkowana, czyli po 4 px mniej z każdej strony). Zastępuje ustalenie 68 px. Do sprawdzenia: elementy sticky liczone od 68 px pod paskiem mają teraz 8 px więcej luzu.

## 2026-12-21 (wieczór) - About, sekcja 2: Desktop 1fr + 1fr

- **Decyzja (Piotr):** lewa kolumna 1fr i zdjęcie 1fr (było 2fr + 1.33fr), na desktopie.
- **Wykonanie:** `ORiib6YUZ` width 1fr, `pFjenpbkA` width 1fr (Desktop). Sposób na blokadę Framera: przełączyć kolumnę na `position: relative`, ustawić 1fr, przywrócić `sticky` + `positionStickyTop` 12 - wartość zostaje.
- Tablet zostawiony na 2fr + 1.33fr (60/40): przy 810 px połowa to ok. 369 px, lead (max 440) łamałby się gęściej. Phone bez zmian. Do decyzji Piotra, czy Tablet też pół na pół.

## 2026-12-21 (wieczór) - About, sekcja 2: sticky tekst zatrzymuje się pod paskiem nawigacji

- **Powód (Piotr):** pasek nawigacji ma teraz 60 px, ma tło i nie chowa się przy scrollu - góra leadu wchodziła pod niego.
- **Wykonanie:** `ORiib6YUZ` `positionStickyTop` 12 → 44 (Tablet 4 → 52). Z paddingiem kolumny (40 / 32) góra tekstu staje 84 px od góry ekranu, czyli 24 px pod paskiem.
- **Animacja słów przesunięta o tyle samo**, żeby zaczynała się w chwili zatrzymania tekstu: `hqKBeMT4B` top -44, bottom 244 (Tablet -52 / 292); `hE8iPE1wl` wysokość 264 (Tablet 312). Zasada: zmiana sticky top o X = top kontenera -X, bottom i wysokość znacznika końca +X.
- Niesprawdzone w przewijanym Preview.

## 2026-12-21 (wieczór) - About, sekcja 2: Tablet też 1fr + 1fr

- **Decyzja (Piotr):** na tablecie kolumny tak jak na desktopie, po 1fr. Wykonane na replikach `PF3Ja7o5PORiib6YUZ` i `PF3Ja7o5PpFjenpbkA` (ten sam sposób: relative → 1fr → sticky, top 52). Lead dalej w 4 liniach, więc znaczniki animacji bez zmian.
- (cd., 2026-12-21, wieczór) Prośba Piotra: większe paddingi wokół linku i ikony. Desktop/Tablet **9 / 14** (było 7 / 10), bottom **-2 px**; Phone **8 / 12** (było 6 / 8), bottom **-4 px** (dymek dalej wyśrodkowany do wysokości pineski). Odstęp pineska - dymek bez zmian: 8 px (Phone 7 px).
- (cd., 2026-12-21, wieczór) Piotr: paddingi dymka **takie same jak przycisk „See the work”** (komponent Tile button (pill), wariant Outline: 10 / 16 px, odstęp do ikony 6 px). Ustawione na wszystkich rozmiarach (też Phone). Bottom -4 px (Phone -6 px), żeby dymek został wyśrodkowany do wysokości pineski. Odstęp pineska - dymek bez zmian: 8 px (Phone 7 px).

## 2026-12-21 - Work, Locations: grubość linii w grafikach kafelków jak w intro

- **Decyzja (Piotr):** linie w grafikach na 4 kafelkach Locations mają mieć tę samą grubość co grafiki w intro na Work i About.
- **Przed (po przeskalowaniu na ekranie):** Desktop ok. 0,6-1,8 px, Tablet 0,6-1,7, Phone 0,5-1,4 - każda grafika inaczej, a grubość rosła z szerokością okna. **Po:** Desktop i Tablet kontury **1,53**, detale **1,41**; Phone **1,26 / 1,15** (jak intro Work na Phone; About na Phone ma 1,53 / 1,41).
- **Wykonanie:** komponent „tile graphic” `ToV51AwcH`, warstwa `alZ8MvF7n`: nowe maski SVG z `vector-effect="non-scaling-stroke"` - linia ma stałą grubość przy każdej szerokości okna. Wgrywane przez `create_upload_url` + `assetReference` Framer zachowuje ten atrybut (sprawdzone). Nowe warianty na telefon: Herd `MgjzKPJ47`, Słoneczny Stwór `fxgkyioWk`, Kłos `NZMS46Uki`, Pełzacze `mE9oewmsA`, ustawione w kafelkach na Phone (kontrolka Grafika).
- Detale nie są już półprzezroczyste, a w Słonecznym Stworze usunięte podwójne, blade obrysy twarzy i tułowia (jak w intro). Promienie grzywy 1,53 (w intro 1,79), bo rysunek jest mniejszy. Krycie całej grafiki 80 % (kontrolka „Krycie grafiki”) bez zmian, więc linie są odrobinę jaśniejsze niż w intro.
- Pliki: `content/grafiki/kafelki-locations/`. Sprawdzone na zrzutach z canvasu D/T/P, nie w Preview.
- (cd., 2026-12-21) **Herd i Słoneczny Stwór w kafelkach = ten sam rysunek co w intro na Work, tylko w innej skali** (Piotr). Kafelki miały starszą wersję: linie ucha świnki wystawały poza grzbiet, pierwsza szczecina dotykała ucha, a u Stwora fale przecinały szczeliny między nogami. Maski `alZ8MvF7n` w wariantach Herd, Słoneczny Stwór i ich wersjach Phone zrobione od nowa ze ścieżek intro (`I3BnvmrSE`, `FsIqu9jCc`); rozmiar, położenie i grubości linii w kafelku bez zmian. Zmiana rysunku w intro nie przenosi się sama do kafelków. Sprawdzone na canvasie D/T/P, nie w Preview.
- (cd., 2026-12-21, wieczór) **Wspólny wymiar dla dymków i przycisku „See the work”** (Piotr): padding góra/dół **10**, lewy **16**, prawy **12** px, odstęp tekst - ikona **6** px, ikona w ramce **16×16**. Dymki: wszystkie rozmiary (też Phone), bottom -4 px (Phone -6 px) dla wyśrodkowania do pineski. Komponent Tile button (pill) `LYr1HoRY6`: zmienione warianty Default i Outline/Filled z ich hoverami (było Default 10/18, odstęp 10; Outline/Filled 10/16), ikony 16×16 we wszystkich wariantach; „Bez ramki” bez paddingów bocznych (bez zmian).

- 2026-12-22 - ED Official: 8 propozycji hovera w widoku List jako osobne strony testowe (draft) `/test-hover-1` … `/test-hover-8` - kopie `/work` z widokiem List od wejścia (zmienna View = list). W każdej wierszu (CMS) siedzi instancja osobnego komponentu „test hover N” (warianty Rest/Active przez Mouse Enter/Leave, 0.5 s); stary wiersz zostaje na Phone. Propozycje: 1 okienko ze zdjęciem + tytuł 10 px w lewo; 2 okienko + cały wiersz w lewo, bez kresek; 3 kreska rysuje się pod wierszem + strzałka w prawo; 4 tytuł przechodzi w kursywę; 5 szary tekst w czarny (dla porównania); 6 okienko z taśmą zdjęć w pętli (okładka + 2 z Gallery); 7 okienko: grafika linearna przechodzi w zdjęcie, bez kresek; 8 zdjęcie z grafiką linearną na wierzchu (invert + difference). Strona `/work` bez zmian. Powód: Piotr chciał porównać efekty na widoku całej strony, bez kurtyny i bez polegania tylko na zmianie koloru (jasne tło).

## 2026-12-22 - Work, widok List: dziewiąty hover „hover ostateczny” (ED Official)

- **Decyzja (Piotr, rozmowa głosowa):** nowy wariant składany z elementów: tytuł w pierwszej kolumnie 10 px w lewo (jak „test hover 1”), okienko ze zdjęciem jak w „test hover 1”, tylko trochę większe. Okienko ma się nie pokazywać podczas przewijania strony. Kolejne elementy Piotr może jeszcze dodać.
- **Wykonanie:** komponent „hover ostateczny” `C4xY4LEcY` (Rest `Wxm10h_AG`, Active `vEl0BTgpx`), kopia „test hover 1”. Strona-szkic `/hover-ostateczny` `B1tBG5fBL` (kopia `/test-hover-1`), instancja w wierszu `YmfJXt_lJ`, na Phone ukryta (zostaje stary wiersz).
- Okienko `dq2SlDlMZ`: **240×161** (było 200×134), środek 63,5 % (było 65 %, inaczej przy 1200 px zachodziłoby na rok). Na Tablet okienko przykrywa rok tak samo jak w „test hover 1”.
- **Scroll:** natywnie nie da się wykryć, że strona się przewija. Zamiast tego okienko i zdjęcie w Active mają opóźnienie **0,2 s** (tytuł rusza od razu, znikanie bez opóźnienia). Przy wolnym przewijaniu, gdy kursor jest na wierszu dłużej niż 0,2 s, zdjęcie nadal się pojawi.
- (cd., Piotr) **Strzałka** w ostatniej kolumnie przesuwa się 8 px w prawo, tak jak w „test hover 3” (`h9NJvw6ak`, w Active translateX 8 px).
- (cd., Piotr) **Kolory** jak w „test hover 5”: wszystkie teksty wiersza w spoczynku Text Grey, na hover Text Black. **Strzałka też** szara → czarna (w „test hover 5” jest cały czas czarna). Kolor strzałki zrobiony kryciem SVG `PQM6xx2Xa` 0,63 → 1 (0,63 z #1B1B1B na bieli = Text Grey 112), żeby przejście było płynne; po zmianie tokenu Text Grey przeliczyć. Phone (stary wiersz) bez zmian: tytuły czarne.
- (cd., Piotr) **Opóźnienie zdjęcia 0,2 → 0,4 s** (okienko i zdjęcie w Active): przy 0,2 s zdjęcia pojawiały się przy dość wolnym przewijaniu.
- (cd., Piotr) **Jasnoszare tło wiersza na hover:** warstwa „row background” `bt7WgiiH6` (pierwsza w wierszu, krycie 0 → 1, 0,5 s, bez opóźnienia), kolor = nowy token **Row Hover Grey** `UQKPpH2Zd` #F5F5F5. Szersza od wiersza: 22 px z lewej (wysunięcie 10 + padding 12) i 20 px z prawej (8 + 12). Padding 12, bo na tablecie margines strony ma tylko 24 px.
- (cd., Piotr) **Grafika liniowa pracy na hover** (Desktop): na prawo od tytułu, wyśrodkowana do wysokości zdjęcia. Warstwa „line graphic” `uav3kOmjQ`: absolute, left 240 px, top 12 px, 122 × 161 px (ta sama wysokość co okienko), pojawia się razem ze zdjęciem (opóźnienie 0,4 s). Stałe miejsce w każdym wierszu, tuż za najdłuższym tytułem. Zmienne komponentu: Graphic `xwnDxs8LO`, Show graphic `sTXE3wbzG` (Tablet = nie, bo obok tytułu nie ma miejsca; Phone ma stary wiersz).
- **Nowe pole CMS „Graphic centred (list hover)”** `bN1VRZ1JI` (kolekcja prac, 22 prace): kopie rysunków z pola Graphic `GrAph1cLn` przesunięte na środek ramki 270 × 356, bo w oryginałach wiele rysunków stoi przy dolnej krawędzi (do intro na stronie pracy). Pole Graphic bez zmian. Po zmianie rysunku pracy zaktualizować oba pola.
- (cd., Piotr) **Zdjęcie i grafika nie zasłaniają wiersza:** w pierwszych 4 wierszach są **pod** wierszem, od 5. **nad** wierszem, odstęp 12 px (Desktop i Tablet). Budowa: dwie ramki w komponencie - „media below row” `lfshlQ0U2` (top 89 px; okienko `dq2SlDlMZ`, grafika `uav3kOmjQ`) i „media above row” `lM1gERlwe` (bottom 89 px; kopie `S4lAmb9Sd`, `h73EShCrE`) - widoczna jest jedna, zależnie od zmiennej „Media above row” `ncW7xMWnx`. Na stronie zmienna = numer pozycji na liście > 4 (Framer liczy od 1), więc działa też po zmianie kolejności prac. 89 px = wysokość wiersza 77 + 12: po zmianie wysokości wiersza poprawić. Zmiany wyglądu okienka lub grafiki robić w obu ramkach. Wcześniejsze pozycje (top 12 px) nieaktualne.
- (cd., Piotr) **Grafika Stada większa o 40 %** (wyglądała na mniejszą od reszty), grubość linii bez zmian. Wypełniała już całą szerokość, więc wszystkie 22 pliki w polu CMS „Graphic centred (list hover)” mają teraz szerszą ramkę **376 × 356** (rysunki w tym samym rozmiarze i miejscu), a warstwy „line graphic” (obie: pod i nad wierszem) 170 × 161 px, left 216 px (wcześniej 122 px, left 240). Nowe rysunki do tego pola robić w ramce 376 × 356.
- (cd., Piotr) **Nowe rysunki na hover (wg zdjęć):** Pełzacze - trzy wygięte, szpiczaste formy z patyków zamiast niskich zakreskowanych kopczyków, w tle linia gór; Państwo Gąbczakowie - usunięty „garb” za głową, w to miejsce uniesiona ręka z dłonią na czole. Pliki: `content/grafiki/hover-lista/`. Podmienione **tylko** w polu „Graphic centred (list hover)”; pole Graphic (intro strony pracy), kafelek Pełzaczy w Locations i strona „grafiki” mają nadal stare wersje - do decyzji Piotra.
- (cd., Piotr) **Kadr zdjęć na hover:** Stado i Płanetnik ucięte od góry, nie od dołu. Nowe pole CMS **„Cover for list hover”** `owi2IsC9a` (kopia Cover image, te same pliki): Stado pozycja Y 100 %, Płanetnik 75 % (przy 100 % ucinało głowę). Osobne pole, żeby nie zmieniać kadru na `/work`. Nowa praca = uzupełnić też to pole.
- (cd., Piotr) Kadr na hover: **Homo Empathicus** (pozycja Y 14 %) i **Owl Spirit** (0 %) ucięte od dołu, głowy widoczne w całości. To samo pole „Cover for list hover”.
- (cd., Piotr) Kadr na hover: **Do Siebie** (pozycja Y 12 %) ucięte od dołu, głowa w całości. **Państwo Gąbczakowie** (10 %): widać całą górę głowy i dłoń na czole, broda jest ucięta. **Kłos:** okładka jest pionowa i w okienku ucinało rzeźbę z góry i z dołu, więc w polu „Cover for list hover” jest inne, poziome zdjęcie (`jvHpcjRB2sBHVOmQPPwaJcWL4.jpg`, cały Kłos na tle drzew i nieba; wybór Piotra). Okładka w Grid bez zmian.
- (cd., Piotr) **Kłos** na hover przybliżony 1,3×: do pola „Cover for list hover” wgrana przycięta kopia zdjęcia nr 3 (`klos-list-hover.jpg`), dolna krawędź zdjęcia zachowana, ucięte góra i boki, czubek rzeźby widoczny. Framer nie ma przybliżania zdjęcia w polu CMS, stąd kopia.
- ✅ **Wdrożone na `/work`, widok List (decyzja Piotra, 2026-12-22 po południu).** W wierszu `r4inptKm3` instancja komponentu „hover ostateczny” `U4igR1g1e` (te same pola CMS co na szkicu, Tablet bez grafiki). Dawne elementy wiersza (kurtyna, info, side, rok, strzałka) na Desktop i Tablet **ukryte, nie usunięte**; padding wiersza 0 (ma go komponent). **Phone bez zmian:** stary wiersz, instancja ukryta. Skutek: na D/T nie widać już szarych kresek między wierszami (zakrywa je tło komponentu, tak samo jak na szkicu), a teksty w spoczynku są szare. Widok Grid bez zmian. Preview do sprawdzenia przez Piotra, strona nieopublikowana.
- (cd., Piotr) **Lista na `/work` zostaje bez szarych kresek** między wierszami na Desktop i Tablet. Phone ma kreski jak dotąd.
- (cd., Piotr zgodził się na próbę) **Zdjęcie i grafika chowały się pod nawigacją, gdy najechany wiersz był blisko górnej krawędzi ekranu.** Próba tylko na szkicu `/hover-ostateczny`, `/work` bez zmian, czeka na ocenę Piotra. Kopia komponentu „hover ostateczny (auto)” `cAdTYz5rJ`, instancja w wierszu `jCf8QTKPA` (stara `YmfJXt_lJ` ukryta). Zdjęcie i grafika to natywne Relative Overlay z wykrywaniem kolizji: domyślnie POD wierszem, nad wiersz przeskakują same, gdy pod spodem brakuje miejsca. Zasada „wiersze 1-4 pod, 5+ nad” w tej wersji nie obowiązuje.
  - Dlaczego domyślnie „pod”: Overlay przerzuca się dopiero przy krawędzi okna, nie zna wysokości nawigacji (60 px), a „Collision padding” tylko przesuwa, nie przerzuca.
  - Budowa: overlay ma 1 px szerokości i jest odsunięty o -20000 px (treść wraca o +20000), żeby jego niewidoczne pole nie blokowało sąsiednich wierszy. Jeden trigger otwiera tylko jeden overlay, więc grafikę otwiera osobna przezroczysta warstwa „graphic trigger” `j4x5AmxFJ`. Treść overlayów widoczna tylko w Active. `onMouseLeave` jest też w Rest, bo inaczej przy szybkim ruchu wiersz potrafił zostać podświetlony (komponent na `/work` ma leave tylko w Active).
  - Pozycja zdjęcia: zmienna „Image shift (px)” od środka wiersza (Desktop 20151, Tablet 20103); na ekranach szerszych niż 1200 zdjęcie stoi do ok. 65 px bardziej w lewo niż na `/work`.
  - Sprawdzone na skompilowanym komponencie z Framera w lokalnej stronie testowej (1200 i 810 px: pod nav, środek, dół, szybki przejazd, scroll bez ruchu myszy, klik). Preview we Framerze NIE sprawdzony. Strona wybrana po najechaniu nie zmienia się w trakcie samego scrolla.
- (cd., Piotr, 2026-12-22 wieczorem) **Większe zdjęcie i grafika na hover, tylko Desktop:** zdjęcie 240×161 → 320×215, grafika 170×161 → 227×215 (left 216 → 204). Rozmiar dobrał Claude. Zmienione na `/work` (zrzut Piotra był z Work) i tak samo na szkicu `/hover-ostateczny`. Tablet bez zmian (240×161): ma osobne warianty w obu komponentach, `C4xY4LEcY` „Rest tablet” `yyOLI6glY` / „Active tablet” `ngNGxoTqK`, `cAdTYz5rJ` `Lp9qkVX1G` / `HqDjZsrdI`; wybrane w instancji na Tablecie. W oknie węższym niż ok. 1370 px zdjęcie zachodzi na rok w sąsiednich wierszach (do ok. 28 px przy 1200). Szkic „(auto)” sprawdzony po zmianie na stronie testowej (1200, 1650, 810 px): nie wchodzi pod nawigację, mieści się przy dole. Na `/work` nadal chowa się pod nawigacją, do czasu przeniesienia wersji „(auto)”; Piotr jeszcze nie zdecydował.
- (cd., Piotr, 2026-12-25) **Lista na Work: strona zdjęcia zależy od miejsca na ekranie.** Zasada w `design-system.md` („Zasady przy rozbudowie”). Wdrożone na `/work` i na szkicu `/hover-ostateczny`, zastępuje pytanie o przeniesienie wersji „(auto)”.
  - Dwa komponenty w wierszu, widoczność według numeru wiersza: 1-4 „hover ostateczny (auto)” `cAdTYz5rJ` (`/work` `GDnz7L5mr`, szkic `jCf8QTKPA`), od 5 „hover ostateczny (auto, nad wierszem)” `lR3o7bmaK` (`/work` `ls3BbgQ4Z`, szkic `d_h3W0AmC`). Na Phone oba ukryte. Stary `U4igR1g1e` na `/work` ukryty, nie usunięty.
  - **Zmiana wyglądu wiersza (tekst, kolory, tło, strzałka) musi trafić do OBU komponentów.**
  - Jak działa zapas na nawigację: Overlay przerzuca się dopiero przy krawędzi okna i nie zna paska 60 px. Dlatego w `lR3o7bmaK` overlay jest wyższy (299 px, Tablet 224) i ma Scale 0,72, czyli na ekranie widać 215 / 161 px. Framer skaluje go od strony wiersza, więc odstęp 12 px zostaje, a nad zdjęciem jest niewidoczny zapas ok. 84 / 63 px. Nie zmieniać Scale ani wysokości osobno. „Image shift (px)” jest tu dzielony przez 0,72 (27988, Tablet 27921).
  - Sprawdzone na skompilowanych komponentach na stronie testowej (1200, 1650, 810 px): pod nav, środek, dół, wiersz częściowo u dołu, szybki przejazd, scroll bez ruchu myszy, klik. Wiersze 1-4 przy samym dole ekranu przeskakują nad wiersz. Preview i opublikowana strona NIE sprawdzone; nic nie opublikowano.
- **Poprawka 2026-12-25 (obrazki na hover niewidoczne na opublikowanej stronie):** Overlay miał Z Index 3, a ramka Main na `/work` ma Z Index 8 i białe tło, więc obrazki otwierały się pod stroną. Wszystkie 4 Overlaye (`snoMHatzS`, `jDYZtxEAF`, `dxO9FE17P`, `fkxmHZDaW`) mają teraz Z Index **9** (nad Main 8, pod nawigacją 10). Sprawdzone na opublikowanej `/work` z wymuszonym Z Index 9, z prawdziwymi zdjęciami: 1440 i 1024 px. Sama poprawka czeka na publikację Piotra. Wbudowana przeglądarka Claude otwiera opublikowany adres (z listy domen projektu), więc hovery sprawdzać na prawdziwej stronie, nie na stronie testowej.
- **2026-12-26 (Piotr): większe zdjęcia i grafiki na hover, Desktop i Tablet.** Rozmiar dobrał Claude (+ok. 18 %). Desktop: zdjęcie 320×215 → **376×253**, grafika 227×215 → **267×253**; Tablet: zdjęcie 240×161 → **282×190** (grafiki na tablecie nadal nie ma). Prawa krawędź zdjęcia bez zmian, urosło w lewo i w dół/górę. „Image shift (px)”: `cAdTYz5rJ` 20123 / tablet 20082, `lR3o7bmaK` 26831 / tablet 26776. W `lR3o7bmaK` Scale Overlayów 0,72 → **0,75** (też w efekcie), a wymiary w środku dzielone przez 0,75; dzięki temu zapas na nawigację został jak był. Zmienione na `/work` i szkicu. Sprawdzone: zachowanie na stronie testowej (1200, 1440, 810), wygląd na opublikowanej `/work` z podstawionymi rozmiarami (1440, 834). Przy dolnej krawędzi ekranu wiersze 1-4 pokazują obrazki nad wierszem, gdy pod nim się nie mieszczą (tak samo jak wcześniej). **Opublikowane 2026-12-26 (wersja `3a4951b74`)** i obejrzane na żywo (1440 i 834 px): rozmiary i strony się zgadzają, wszystkie 22 zdjęcia i grafiki się wczytują.
- **2026-12-26 (Piotr): zdjęcia na hover trochę bardziej na prawo, Desktop i Tablet.** Przesunięcie o **28 px** (wartość Claude), grafika bez zmian. „Image shift (px)”: `cAdTYz5rJ` **20151** / tablet **20110**, `lR3o7bmaK` **26868** / tablet **26813** (zastępuje wartości z wpisu wyżej). Przy oknie 1440 zdjęcie kończy się 11 px przed latami; w węższych oknach i na tablecie zasłania lata w sąsiednich wierszach. Opublikowane (wersja `441705aff`), sprawdzone na żywo 1440 i 834 px.
- 2026-12-27 (Piotr): **hover listy Work - zdjęcia jeszcze bardziej w prawo, grafiki w lewo.** Zdjęcie: komputer +130 px, tablet +75 px;
  grafika liniowa: komputer -48 px (na tablecie grafiki nie ma). „Image shift (px)” (`/work` i szkic): A komputer **20281**, A tablet **20185**,
  B komputer **27041**, B tablet **26913**; pozycja grafiki od lewej: A **20152 px**, B **26869.3 px**. Zastępuje wcześniejsze wartości.
  Skutek: na komputerze zdjęcie zasłania lata w sąsiednich wierszach, strzałki i lokalizacje zostają widoczne. Zasada wiersze 1-4 pod / 5+ nad bez zmian.
  Opublikowane (`2e9362c6e`), sprawdzone na żywo: 1200, 1280, 1920 i 834 px.
- 2026-12-27 (Piotr): **lista Work na telefonie ma górną kreskę nad pierwszym wierszem.** Warstwa `top-line` w wierszu jest na telefonie
  zawsze widoczna (komputer i tablet: dalej ukryta w pierwszym wierszu), więc kreska zostaje też po zmianie kolejności prac. Opublikowane (`8af6e3d0c`).
- 2026-12-28 (Piotr: „przesun troche w prawo moze 40px”): **hover listy Work, tylko komputer - zdjęcia 40 px w prawo**, przy wszystkich pracach.
  „Image shift (px)” na `/work`: A **20321** (było 20281), B **27094** (było 27041, bo skala 0,75: 40 / 0,75 = 53). Tablet (20185 / 26913),
  telefon i grafiki liniowe bez zmian. Z wyliczenia (pomiary z 27.12): przy oknie 1200 px od zdjęcia do strzałek zostaje ok. 12 px, przy 1440 ok. 130 px;
  bardziej w prawo przy 1200 już się nie zmieści. **NIEOPUBLIKOWANE**, hover niesprawdzony w Preview (przeglądarka Claude niezalogowana do Framera).
- 2026-12-28 (Piotr): **hover listy Work - zdjęcia i grafiki 24 px dalej od wiersza**, odstęp 12 → **36 px**, komputer i tablet, pod i nad wierszem.
  Overlay Offset Y w `cAdTYz5rJ` (`snoMHatzS`, `jDYZtxEAF`): 36, w `lR3o7bmaK` (`dxO9FE17P`, `fkxmHZDaW`): -36. Zasada z 25.12 działa dalej:
  gdy zdjęcie nad wierszem zaczynałoby się wyżej niż ok. 84 px od góry okna, pokazuje się pod wierszem, też 36 px od niego.
  Sprawdzone lokalnym testem na komponentach pobranych z Framera (1200, 1920, 810 px). **NIEOPUBLIKOWANE**, w Preview niesprawdzone.
- 2026-12-28 (Piotr): **hover listy Work - odstęp zdjęć i grafik od wiersza 36 → 28 px**, żeby zdjęcie zasłaniało cały rok w sąsiednim wierszu
  zamiast go przecinać. Overlay Offset Y: `cAdTYz5rJ` 28, `lR3o7bmaK` -28 (komputer i tablet). Zastępuje 36 px z tego samego dnia.
  Obie krawędzie zdjęcia mijają cyfry o co najmniej 4 px (tablet 3 px), pod i nad wierszem; test lokalny: 810, 1100, 1200, 1440, 1920 px.
  Uwaga: przy zmianie wysokości wiersza (Serif S, padding), zdjęcia albo odstępu policzyć to od nowa. W dopuszczalnym zakresie jest ok. 22-32 px.
  Przy najszerszym tablecie (ok. 1190-1199 px) prawa krawędź zdjęcia wypada równo z końcem roku. **NIEOPUBLIKOWANE**, w Preview niesprawdzone.
- 2026-12-28 (Piotr, rozmowa głosowa: „trochę w prawo”): **hover listy Work - wszystkie grafiki liniowe 32 px w prawo, tylko komputer.**
  Left warstwy „line graphic”: `cAdTYz5rJ` `Cneiz70M8` 20152 → **20184**, `lR3o7bmaK` `y0deUq831` 26869,3 → **26912** (32 / 0,75).
  Uwaga: warianty Active (`mz310D2zu…`, `nEc9giQDr…`) mają własną wartość, zmieniać oba. Wartość dobrał Claude: przy 40 px rysunki dotykałyby
  kolumny z miejscem w oknie 1200 px. Wyjątek: Herd (najszerszy) w oknach węższych niż ok. 1280 px lekko dotyka tej kolumny nogami ostatniego prosiaka.
  Zdjęcia i odstęp 28 px bez zmian. Test lokalny na komponentach (1200-1920 px). **NIEOPUBLIKOWANE**, w Preview niesprawdzone.
- 2026-12-28 (Piotr: „jeszcze 40 px w prawo”): **hover listy Work - grafiki liniowe kolejne 40 px w prawo, tylko komputer** (razem 72 px tego dnia).
  Left „line graphic” (Rest i Active): `cAdTYz5rJ` **20224**, `lR3o7bmaK` **26965,3**. Tablet i zdjęcia bez zmian.
  Skutek w wąskich oknach: Herd zachodzi na nazwy miejsc do ok. 1340-1355 px szerokości, a do ok. 1280 px także m.in. Crawlers, Little Flames,
  Billboard, Singers from Cered. Szerzej nic nie zachodzi. Propozycja (niewdrożona, decyzja Piotra): mniejsze przesunięcie tylko
  w oknach 1200-1360 px, przez dodatkowy breakpoint i wariant. **NIEOPUBLIKOWANE**, w Preview niesprawdzone.
- Stan szkicu przed wdrożeniem: `/work` i strony `/test-hover-1` … `8` bez zmian. Sprawdzone na canvasie D/T/P; Preview niesprawdzony (przeglądarka Claude nie jest zalogowana do Framera).

## 2026-12-22 - Home, „Discover the art on site”: ostatnia pineska znika, gdy sekcja wyjeżdża
- Prośba Piotra: kiedy cała sekcja zaczyna wyjeżdżać do góry, ostatnia pineska (Kłos, „Bug Meadow, Poland”) razem z dymkiem zanika do 0 %. Przy przewijaniu w górę wracają.
- **Wykonanie (natywnie):** w map frame `R9mXNEqJ8` nowe warianty **„Variant 3 - koniec (bez pinezki)”** `Fbc9OsgnS` (Desktop/Tablet) i **„… (Phone)”** `GCSA5_KtC` = kopie Variant 3 / Variant 3 (Phone), w których pineska Kłos i jej ramka dymka mają opacity 0, przejście tween 0,4 s bez opóźnienia, a dymek ma wyłączone kliknięcia (pointer events: none), żeby niewidoczny link nie działał.
- Cel scrolla: spacer `Z9WQGTWHJ` w tile 4 (100vh, elementId `locations-koniec`). Jego góra mija górę ekranu dokładnie wtedy, gdy kończy się przypięcie sekcji. W Scroll Variant instancji mapy (Desktop `sfWs_OIYt`, Tablet `eVsIWaTfQsfWs_OIYt`, Phone `oDR5W1m24sfWs_OIYt`) ostatnia pozycja (wcześniej zdublowany tile4 → V3) to teraz spacer → nowy wariant.
- Do sprawdzenia w Preview: czy moment zanikania zgadza się z początkiem wyjeżdżania sekcji.

## 2026-12-22 - About, sekcja 2: sticky lead kończy na linii bazowej = dół zdjęcia

- **Decyzja (Piotr):** na koniec przypięcia dolna krawędź liter bez ogonków w ostatnim wierszu leadu ma leżeć równo z dolną krawędzią zdjęcia; ogonki (g, p) schodzą niżej. Sposób: „najprościej, najlogiczniej, zgodnie z dobrymi praktykami”.
- **Wykonanie:** wiersz `Zl7x1yq0C` „The Artist - tekst + zdjęcie” dostał padding-bottom 11 px (Tablet 12 px, Phone 0). Sticky kończy się na dolnej krawędzi wiersza, więc tekst zjeżdża o tyle niżej niż zdjęcie - dokładnie o odstęp między linią bazową a dołem ramki tekstu (zmierzone na zrzutach: Desktop 10,6 px przy 36 px / 120 %, Tablet 12,2 px przy 32 px / 140 %).
- Bez transformacji, bez stałych wysokości, bez zmian w tekście i w znacznikach animacji (ich piny liczą się od dołu wiersza). Pozycja startowa tekstu bez zmian. Nic nie przycina ogonków (wiersz i kolumna mają overflow visible). Skutek uboczny: odstęp pod zdjęciem do wierszy Media większy o 11 / 12 px.
- Zmiana wielkości lub interlinii stylu „Serif M” = przeliczyć ten padding.
- Niesprawdzone w przewijanym Preview.

## 2026-12-22 - Work, widok List: linia ziemi pod grafikami chowa się jak w Grid

- **Decyzja (Piotr):** linia w intro ma się chować przy scrollu tak samo w obu widokach. Zastępuje decyzję z 2026-12-15 („bar-line nie ma znikać w widoku List”).
- **Wykonanie:** jedna linia dla obu widoków: `WFixoUnFc` widoczna zawsze (D/T/P, wcześniej tylko gdy View ≠ list), jej efekt scrolla bez zmian (znika po 30 px, wraca na górze). Osobna, stała linia listy `om5ycbTjT` ukryta, nieusunięta. Krótkie podkreślenie pod Grid / List bez zmian.
- Sprawdzone: ustawienia warstw i zrzuty intro w widoku Grid na D/T/P. Ruch w widoku List do sprawdzenia w Preview.

## 2026-12-23 - Robocza strona Sun Creature bez CMS (ED Official)
- Nowa strona /sun-creature-robocza („Sun Creature (robocza, bez CMS)”, id LW0SfS6lT, layout Navi-Footer): kopia strony Work detail z treścią Słonecznego Stwora wpisaną na sztywno (teksty, grafika, zdjęcia, 4 zdjęcia galerii bez powtórzeń z listy CMS). Breakpointy Desktop/Tablet/Phone z tymi samymi nadpisaniami co szablon. Strona CMS bez zmian. Prośba Piotra - miejsce do eksperymentów z układem strony pracy.
- Tło sekcji intro: zdjęcie Słonecznego Stwora na tle drzew (9RUMSngN8e8B3glL99Flo5tZ5M.jpg, to samo co na Home), na całą szerokość, także pod paskiem nawigacji (pasek jest fixed). Do decyzji: czytelność tytułu i rysunku na zdjęciu.
- Pasek nawigacji na tej stronie: nowy roboczy wariant komponentu navi-top „Navi przezroczysty (robocza)” (aGdmyu3q8, kopia „Navi white” z przezroczystym tłem, elementy białe), wybrany tylko na /sun-creature-robocza przez kontrolkę szablonu „Navi variant”. Inne strony bez zmian. Tło strony ustawione jak w szablonie CMS (token qchUt9AVM). Uwaga: biały pasek zniknie nad białymi sekcjami przy scrollu - do decyzji.
- Zmiana tła intro (prośba Piotra): zamiast zbliżenia zdjęcie całej postaci na łące przed drzewami (32AjszwdfG1kJ9Lik4qM8sN8Vc.jpg, 2. zdjęcie galerii). Lokalizacja „Warsaw, Poland” i tytuł „Sun Creature” na biało (token qchUt9AVM) - tylko na tej stronie.

- 2026-12-23 - Robocza strona Sun Creature: sekcja intro ma wysokość 200vh (2x ekran, wszystkie breakpointy), zdjęcie tła wypełnia całą sekcję. Tytuł i lokalizacja zostają na tej samej wysokości (wrapper ma stałą wysokość 88vh / 85vh na telefonie, sekcja układa od góry). Rysunek stwora z ziemią zostaje przy dolnej krawędzi sekcji. Powód: prośba Piotra.
- 2026-12-23 - Robocza strona Sun Creature: tło intro podmienione na zdjęcie od Piotra „stwór 6” w pełnej rozdzielczości (4445×2964, poprzednie miało 1500×1000 i było nieostre przy 200vh). Kadr: położenie obrazu 38% / 50%, żeby stwór był na środku także na telefonie. Alt-text dodany.
- 2026-12-23 - Robocza strona Sun Creature: tło intro jako sticky (wzór: nagranie Piotra). Sekcja intro 200vh bez własnego tła; w niej warstwa „Tło (sticky, robocze)” (absolute, 300vh, sięga 100vh w sekcję Details), a w niej „Zdjęcie tła (sticky)” 100vh, sticky top 0. Efekt natywny Framera (Scroll transform, onScrollTarget, viewport end, cel = sekcja Details `szczegoly`): zdjęcie przesuwa się o -60px, warstwa „Przyciemnienie” (czarna) od 0 do 50% krycia, do chwili gdy Details wjeżdża od dołu. Details ma białe tło, żeby przykrywać zdjęcie. Bez kodu.
- 2026-12-23 - Robocza strona Sun Creature: stałe lekkie przyciemnienie zdjęcia tła - frame „Przyciemnienie stałe” (czarny, opacity 20%) w „Zdjęcie tła (sticky)”, pod przyciemnieniem przy scrollu.
- 2026-12-23 - Druga robocza strona Sun Creature: `jhCGEAfr1` „Sun Creature (robocza 2, bez CMS)”, adres /sun-creature-robocza-2 (Desktop `c1PyIzF6U`, Tablet `A6J19mBo4`, Phone `a_ijbPOYL`). Wygląda jak oryginał z CMS (bez zdjęcia w tle, czarny pasek Navi black, ciemne teksty, intro 88vh/85vh). Na prośbę Piotra dalsze poprawki idą na tę kopię; pierwsza robocza (/sun-creature-robocza) i oryginał bez zmian.
- 2026-12-23 - Robocza 2 Sun Creature: intro 40vh (najpierw 25vh, Piotr: „więcej, jakieś 40”) na wszystkich breakpointach, tytuł z lokalizacją wyśrodkowany w pionie i poziomie (paddingi pionowe sekcji i wrappera wyzerowane). Rysunek stwora („Grafika pracy (absolute)” `gJMUQbZJO`) ukryty (visible: false), bo nie mieścił się i nachodził na tytuł; nie usunięty. „Go Back” i linia ziemi zostały.
- 2026-12-23 - Robocza 2 Sun Creature: linia ziemi w intro leży na dolnej krawędzi sekcji (odstęp 0). Kontener „Ziemia (kreska podłogi)” `dAp2fmw8C` ma bottom -3px na wszystkich breakpointach, bo sama kreska siedzi ok. 3 px nad dołem swojej ramki.
- 2026-12-23 - Robocza 2 Sun Creature: nowa sekcja „Zdjęcie na pełną szerokość (robocze)” `CbkOWRd90` między intro a Details. Zdjęcie „stwór 6” (pełna rozdzielczość) na całą szerokość minus paddingi strony (40/24/16 px), wysokość wg proporcji zdjęcia (fit-image), odstęp 40 px nad i pod (24 px na telefonie). Bez przyciemnienia i efektów. Alt-text dodany.
- 2026-12-23 - Robocza 2 Sun Creature, próba (zgoda Piotra w rozmowie głosowej): zdjęcie w sekcji `CbkOWRd90` rośnie przy scrollu. Sekcja bez paddingów bocznych (zdjęcie docelowo od krawędzi do krawędzi ekranu), na starcie skala 0,93 (wygląda jak szerokość minus marginesy), skala 1 gdy górna krawędź sekcji dojdzie do góry ekranu. Natywny Scroll transform (onScrollTarget, viewport start, cel = ta sekcja, elementId `zdjecie-pelne`). Bez kodu.
- 2026-12-23 - Robocza 2 Sun Creature: linia ziemi w intro (`dAp2fmw8C`) ukryta (visible: false), nie usunięta. Piotr: zbędna, gdy pod nią jest zdjęcie na pełną szerokość; może do niej wrócić.
- 2026-12-23 - Robocza 2 Sun Creature, zmiana rosnącego zdjęcia (Piotr): na starcie mniejsze (skala 0,8), rośnie najwyżej do szerokości kolumny, czyli do marginesów strony (sekcja `CbkOWRd90` znów ma paddingi boczne 40/24/16 px). Pełny rozmiar osiąga, gdy górna krawędź sekcji dojdzie do góry ekranu.
- 2026-12-23 - Robocza 2 Sun Creature: linia ziemi w intro (`dAp2fmw8C`) przywrócona na prośbę Piotra (znów widoczna, na dolnej krawędzi sekcji).
- 2026-12-23 - Robocza 2 Sun Creature: pod linią ziemi podpis „2026, Warsaw, Poland, reed” (rok, miejsce i materiał z CMS: Year, Location, Materials), styl Sans S (14 px), kolor jak lokalizacja, wyrównany do lewego marginesu. Osobna ramka „Podpis pracy (robocze)” `qbe7903t5` między intro a sekcją zdjęcia, padding górny 8 px (odstęp od kreski). Osobno, a nie w sekcji zdjęcia, żeby nie przesunąć momentu, w którym zdjęcie osiąga pełną szerokość.
- 2026-12-23 - Robocza 2 Sun Creature: startowa skala rosnącego zdjęcia 0,92 (było 0,8), na prośbę Piotra. Szerokość końcowa i moment jej osiągnięcia bez zmian.
- 2026-12-23 - Robocza 2 Sun Creature, poprawka momentu pełnej szerokości zdjęcia: Piotr zobaczył w Preview, że zdjęcie dochodzi do pełnej szerokości dopiero, gdy znika za ekranem. Wniosek: Scroll transform (onScrollTarget, viewport start) dochodzi do klatki docelowej, gdy KONIEC sekcji-celu mija górę ekranu, a nie jej początek. Cel zmieniony na sekcję intro `MKz6PLqVY` (elementId `intro`), padding górny sekcji zdjęcia 32 px (wszystkie breakpointy), żeby pełna szerokość wypadła, gdy góra zdjęcia jest 60 px od góry ekranu, czyli przy dolnej krawędzi paska (60 px). Do potwierdzenia w Preview.
- 2026-12-23 - Robocza 2 Sun Creature: podpis „2026, Warsaw, Poland, reed” (`Y43Jd7jkY`) przeniesiony do Intro section (prośba Piotra): absolute, przy lewym marginesie (40/24/16 px), bottom 0. Linia ziemi podniesiona (bottom 25px), odstęp kreska-podpis 8 px. Pusta ramka „Podpis pracy (robocze)” usunięta. Sekcja zdjęcia ma padding górny 60 px, żeby przy celu efektu = intro pełna szerokość wypadała, gdy góra zdjęcia dotyka dołu paska (60 px).
- 2026-12-23 - Robocza 2 Sun Creature: intro 50vh. Zamiast podpisu po przecinkach „Metryczka pracy (robocze)” `PIJU2uNmM` (wg screena Piotra): 3 równe kolumny, etykiety nad kreską (Year / Location / Material, Sans Medium), wartości pod kreską (2026 / Warsaw, Poland / reed, Sans), każda para równo do lewej krawędzi kolumny. Linia ziemi przeniesiona do metryczki (między wiersze). Absolute na dole intro, marginesy 40/24/16 px, odstęp między kolumnami 16 px (8 px na telefonie, żeby „Warsaw, Poland” mieściło się w jednej linii). Bez wielkich liter i tylko style z systemu. Moment pełnej szerokości zdjęcia bez zmian (metryczka jest w intro).
- 2026-12-23 - Robocza 2 Sun Creature, metryczka: 3 kolumny równej szerokości zajmują razem lewą połowę szerokości (wiersze etykiet i wartości width 50% na Desktop i Tablet), tekst do lewej krawędzi kolumny; kreska nadal na całą szerokość. Phone: 100% (w połowie 390 px „Warsaw, Poland” się nie mieści). Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: intro 60vh (zamiast 50vh) na wszystkich breakpointach. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: usunięte etykiety Year / Location / Material nad kreską (wiersz kB6RAtjHW). Wartości pod kreską w 3 równych kolumnach zostają. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: nad tytułem zamiast „Warsaw, Poland” polska nazwa „Słoneczny Stwór” (ten sam styl). Pod kreską usunięty materiał „reed”; zostają 2026 i Warsaw, Poland na dotychczasowych miejscach (trzecia kolumna to pusta ramka, żeby szerokość kolumn się nie zmieniła). Prośby Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: podpis pod kreską bez kolumn. „2026” i „Warsaw, Poland” obok siebie od lewego marginesu, stały odstęp 40 px (wiersz NZ2GocEj2: width auto, gap 40), na wszystkich breakpointach. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: zdjęcie pod intro startuje ze skali 96% (zamiast 92%), koniec 100% i moment (target intro) bez zmian. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: „2026” pod kreską w stylu Sans Medium (grubszy, ten sam rozmiar), „Warsaw, Poland” zostaje Sans. Prośba Piotra. Prośba o usunięcie powiększania zdjęcia na hover: na stronie nie ma żadnego efektu hover, jest tylko rośnięcie przy scrollu (96% → 100%), zostawione do decyzji Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: usunięty efekt rośnięcia dużego zdjęcia przy scrollu (styleTransformEffect na Ac6Abr6Jo, wszystkie breakpointy). Zdjęcie ma stałą szerokość do marginesów. Odstęp 60 px nad zdjęciem zostawiony (był pod efekt, do ewentualnej zmiany). Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: zamiast „Go Back” okruszki „All Works / Sun Creature” (ramka KffbNZeVZ, gap 8). „All Works” to link do /work (styl linku jak Go Back), separator i „Sun Creature” (bieżąca strona, bez linku) w stylu Sans, ciemny token. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: w okruszkach ukośnik zastąpiony ikoną chevron w prawo (SVG 12×12, kreska 1,2, ciemna; S9vnVdEeb), wyśrodkowana w pionie. Prośba Piotra.
- 2026-12-23 - Nowy preset linku „Breadcrumb Link” (JTNd8ETKs): jak Back Link (szary, na hover ciemny) + podkreślenie na hover. Użyty w „All Works” w okruszkach na robocza 2. Back Link bez zmian (używany na innych stronach). Prośba Piotra.
- 2026-12-23 - Okruszki robocza 2: kolory odwrócone. „All Works” (preset Breadcrumb Link) ciemne zawsze, na hover tylko podkreślenie; „Sun Creature” szare (token ddd15e2b). Prośba Piotra.
- 2026-12-23 - Pasek nawigacji: odstęp między linkami Work / About / Contact („Links gap”) zwiększony z 24 do 32 px na desktopie i obu tabletach (jednakowo, prośba Piotra). Telefon bez zmian 24 px. Wariant „Navi przezroczysty (robocza)” korzysta z tej samej zmiennej, więc ma ten sam odstęp.
- 2026-12-23 - Pasek nawigacji: odstęp między linkami poprawiony z 32 na 36 px na desktopie i obu tabletach (Piotr wybrał 36 z 36/40). Telefon nadal 24 px.
- 2026-12-23 - Robocza 2 Sun Creature: linia ziemi w intro (dAp2fmw8C) ukryta na wszystkich breakpointach (nie usunięta). Podpis 2026 / Warsaw, Poland na dole intro bez zmian. Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: „2026” nad „Warsaw, Poland” (pionowo, gap 4 px), przy lewym marginesie, na dole intro. Górny padding sekcji zdjęcia 60 → 24 px na wszystkich breakpointach, więc od dołu podpisu do górnej krawędzi zdjęcia jest 24 px (od kreski ogonka przecinka ok. 28 px). Prośba Piotra.
- 2026-12-23 - Robocza 2 Sun Creature: przywrócony rysunek stwora (gJMUQbZJO) w lewym dolnym rogu intro, nad podpisem (bottom 66 px). Rozmiar rysunku: Desktop 212×280, Tablet 270×356, Phone 106×140 (na telefonie wypada pod tytułem, bez nachodzenia).
- 2026-12-23 - Layout template Navi-Footer: nowa zmienna strony „Navi linia (krycie)” (lineNavOp, domyślnie 0 = bez zmian na innych stronach), podpięta pod „Line opacity” komponentu navi-top we wszystkich breakpointach (wcześniej na sztywno 0). Na robocza 2 ustawiona na 0,2 (domyślna wartość komponentu), więc dolna linia paska nawigacji jest widoczna tylko tam. Canvas jej nie pokazuje; do sprawdzenia w Preview.
- 2026-12-23 - Linia pod paskiem navi na robocza 2 nie była widoczna: dolna linia (ELZCLCOFm) w wariancie „Navi black” komponentu navi-top nie miała wypełnienia. Dodane wypełnienie token qx5IP1e3g (jak górna linia). Na innych stronach linia dalej niewidoczna, bo zmienna szablonu „Navi linia (krycie)” ma tam 0. Na robocza 2 krycie podniesione z 0,2 do 1, żeby linia była wyraźna.
- 2026-12-23 - Robocza 2: odstęp od podpisu (2026 / Warsaw, Poland) do zdjęcia 24 → 12 px (górny padding sekcji zdjęcia 12 px na wszystkich breakpointach). Prośba Piotra.
- 2026-12-23 - Pasek nawigacji: linki Work / About / Contact cieńsze, styl Sans Medium (500) zamieniony na istniejący styl Sans (400, te same rozmiary 16/16/15). Nowy styl niepotrzebny: 400 to najcieńsza grubość Instrument Sans. Zmienione we wszystkich wariantach komponentu navi-top, kolory bez zmian. Prośba Piotra.
- 2026-12-23 - Robocza 2: rysunek stwora wrócił nad podpis (bottom 66 px na wszystkich breakpointach), po tym jak był przesunięty w dół (bottom ok. -29 px). Prośba Piotra.
- 2026-12-23 - Robocza 2: rysunek stwora obniżony tak, że dół stóp jest na linii dołu liter „Warsaw, Poland” (bottom: Desktop -5 px, Tablet -8 px, Phone 0 px; zmierzone na zrzutach). Prośba Piotra.
- 2026-12-23 - Robocza 2: okruszki 40 px pod dolną krawędzią paska navi (60 px), czyli top 100 px na wszystkich breakpointach. Prośba Piotra.
- 2026-12-23 - Robocza 2: rysunek stwora na Desktop przesunięty 24 px w prawo (ramka left 64, right 16), żeby nie stał tuż przy „Poland”. Tablet i Phone bez zmian (tam odstęp był wystarczający, a na tablecie przesunięcie zbliżało głowę do tytułu).
- 2026-12-23 - Linia pod paskiem navi na robocza 2: krycie z powrotem 0,2 (przy 1 była za ciemna i za gruba, uwaga Piotra).
- 2026-12-23 - Robocza 2: rysunek stwora na Tablet w tym samym rozmiarze co Desktop (212×280), bottom -5 px, żeby stopy dalej były na linii dołu „Warsaw, Poland”. Prośba Piotra.
- 2026-12-23: Sun Creature robocza 2 - ramka „Grafika pracy” `gJMUQbZJO` przebudowana na 5 kolumn (Piotr): 1 metryczka (0.5fr, `JmJIAEgD2`, w środku `PIJU2uNmM` już nie absolute), 2 Słoneczny Stwór (1fr), 3 środkowa pusta (1fr), 4 pusta (1fr), 5 pusta (0.5fr, `EvEewBKdt`). Odczytanie: „boczne” = skrajne. Stwór bez zmiany wielkości, stopy na linii dołu liter „Warsaw, Poland” (bottom -7/-5 + padding dołu metryczki). Telefon: metryczka i stwór po 1fr, kolumny 3-5 ukryte (5 kolumn się nie mieści). Okruszki 24 px pod nawigacją (top 84).
- 2026-12-23: Sun Creature robocza 2 - szerokości 5 kolumn zmienione (Piotr): kolumna 1 (metryczka) na fit, kolumny 2-4 na fill (1fr, zawsze równe), kolumna 5 zawsze tej samej szerokości co 1. Framer nie umie natywnie powiązać szerokości dwóch kolumn, więc w kolumnie 5 jest niewidoczna kopia metryczki (`x6oFshTUi`, opacity 0), która trzyma szerokość. Przy zmianie tekstu metryczki trzeba zmienić też kopię (albo podpiąć obie pod to samo pole CMS).
- 2026-12-23: Sun Creature robocza 2 - Słoneczny Stwór 4 px niżej na wszystkich breakpointach (ramka bottom -11/-9/-4, padding dołu kolumn 1 i 5 tyle samo, więc metryczka stoi w miejscu) i wyśrodkowany w swojej kolumnie (Piotr).
- 2026-12-23: Sun Creature robocza 2 - kolumna 3 (środkowa) na fit, szerokość równa tytułowi „Sun Creature”; kolumny 2 i 4 na fill (Piotr). Bo układ jest symetryczny (1 = 5, 2 = 4), kolumna 3 leży dokładnie pod tytułem. Szerokość trzyma niewidoczna kopia tytułu (`XftRmQMDQ`, opacity 0, tag zmieniony z h1 na p, żeby na stronie był jeden H1). Przy zmianie tytułu zmienić też kopię (albo podpiąć obie pod to samo pole CMS).
- 2026-12-23: Sun Creature robocza 2 - pierwsza sekcja (Intro `MKz6PLqVY`) ma 70vh zamiast 60vh na wszystkich breakpointach (Piotr).
- 2026-12-23: Sun Creature robocza 2 - górny padding sekcji „Zdjęcie na pełną szerokość (robocze)” `CbkOWRd90` 20 px (było 12) na wszystkich breakpointach (Piotr).
- 2026-12-23: Sun Creature robocza 2 - grafika pracy przebudowana na 3 kolumny (Piotr), zastępuje układ 5-kolumnowy: 1 Słoneczny Stwór (fill, wyśrodkowany), 2 środkowa (fit = szerokość tytułu, niewidoczna kopia `XftRmQMDQ`), 3 metryczka (fill, tekst w prawym dolnym rogu, wyrównany do prawej, na tej samej wysokości co wcześniej). Usunięte puste kolumny 4 i 5 razem z niewidoczną kopią metryczki. Ten sam układ na tablecie i telefonie.
- 2026-12-23: Sun Creature robocza 2 - metryczka w jednej linii: „**2026**, Warsaw, Poland” (Piotr). 2026 dalej Sans Medium, reszta Sans; stack „Wartości” `NZ2GocEj2` poziomy, gap 0, przecinek na początku tekstu `FDza49K21` („, Warsaw, Poland”). Linia stoi tam, gdzie wcześniej „Warsaw, Poland”.
- 2026-12-23: Sun Creature robocza 2 - prawdziwy tytuł (eyebrow „Słoneczny Stwór” h2 + „Sun Creature” h1) przeniesiony do środkowej kolumny grafiki pracy `cidniBqf3` (Piotr: logiczniejsza konstrukcja). Usunięta niewidoczna kopia tytułu i stary „title block”. Ramka kolumn `gJMUQbZJO` ma teraz wysokość 100% intro (bottom -11), kolumna tytułu wyśrodkowuje go w pionie (padding-top 38, żeby tytuł został na dawnej wysokości). W tytule twarda spacja („Sun Creature” z nbsp), bo Framer w kolumnie „fit” łamał tytuł na dwie linie. Na stronie z CMS trzeba to rozwiązać inaczej. Metryczka zmierzona: dół liter na tej samej wysokości co wcześniej „Warsaw, Poland”.
- 2026-12-23: Sun Creature robocza 2 - duże zdjęcie `Ac6Abr6Jo` ma maksymalną wysokość ≈ ekran minus pasek nawigacji (60 px) (Piotr). Framer nie przyjmuje calc(), więc przybliżenie per breakpoint: Desktop 93vh, Tablet 94vh, Phone 92vh (dobrane do typowych wysokości ekranów). Po osiągnięciu limitu zdjęcie przycina się od góry: kadr przyczepiony do dołu (fillImagePositionY 100%).
- 2026-12-23: Nowy, 9. styl tekstu „Sans Breadcrumb” `geEDsquVL` (Instrument Sans 400, 15/15/14 px, interlinia 140%) dla okruszków (Piotr: 15 px na komputerze i tablecie, 14 na telefonie; żaden z 8 stylów nie pasował). Użyty w „All Works” i „Sun Creature” w okruszkach na Sun Creature robocza 2; kolory i link preset bez zmian.
- 2026-12-23: Metryczka na Sun Creature robocza 2 w tym samym rozmiarze co okruszki (Piotr): „, Warsaw, Poland” = Sans Breadcrumb, „2026” = nowy styl Sans Breadcrumb Medium `gkI_aML8x` (15/15/14, grubość 500), żeby rok został pogrubiony. Stylów jest teraz 10.
- 2026-12-23: Sun Creature robocza 2 - maks. wysokość dużego zdjęcia `Ac6Abr6Jo` zmieniona na 96vh na wszystkich breakpointach (Piotr; zastępuje 93/94/92vh). Przycinanie od góry bez zmian.
- 2026-12-23: Sun Creature robocza 2 - stack „Grafika pracy (3 kolumny)” `gJMUQbZJO` przeniesiony do „wrapper” `b91mN6ofa` i już nie jest absolute (Piotr): relative, width 1fr, height 1fr. Absolute zostały tylko okruszki i sama grafika stwora `vxeoBfVmN` (w swojej kolumnie, wyśrodkowana, bottom -11/-9/-4, żeby stopy były jak wcześniej). Kolumna tytułu ma padding-top 0/56/46, żeby tytuł został na tej samej wysokości. Wygląd bez zmian na wszystkich breakpointach.
- 2026-12-23: Sun Creature robocza 2 - grafika Słonecznego Stwora o ~10% większa (Piotr): 233×308 na komputerze i tablecie, 117×154 na telefonie (było 212×280 / 106×140). Dół grafiki przypięty jak wcześniej (bottom -11/-9/-4), więc stopy zostały w tym samym miejscu, rośnie w górę.
- 2026-12-23: Strona robocza Sun Creature: kolumny w stacku „Grafika pracy” (stwór, tytuł, metryczka) mają wysokość 100% zamiast 1fr na wszystkich breakpointach. Powód: na desktopie panel Framera pokazywał u kolumny tytułu 115fr i tytuł znikał, choć API zwracało 1fr; przyczyny nie dało się ustalić. Wygląd bez zmian.
- 2026-12-23: Poprawka do wpisu wyżej: kolumny intro wróciły do 1fr (Fill). Przyczyna 115: w kolumnie tytułu zostawała ukryta liczba 115 (zapewne stara wysokość w px), a zmiana samej jednostki przez API jej nie nadpisywała (1fr dawało 115fr, 100% dawało 11500%). Obejście: najpierw ustawić wysokość w px (1px), potem 1fr.
- 2026-12-23: Strona robocza Sun Creature: wrapper w intro ma na wszystkich breakpointach padding-top 60 px (wcześniej tylko desktop; tablet i telefon miały 0 i nadrabiały paddingiem 56/46 w kolumnie tytułu, który usunięto). Grafika pracy wszędzie zaczyna się pod paskiem nawigacji. Tytuł na tablecie niżej o ok. 2 px, na telefonie o ok. 7 px. Wysokość kolumny tytułu na desktopie poprawił ręcznie Piotr (problem 115fr).
- 2026-12-23: Strona robocza Sun Creature: z dużego zdjęcia w drugiej sekcji zdjęty limit 96vh na wszystkich breakpointach (Piotr: zdjęcie ma się nie przycinać). Zdjęcie zawsze w całości, w oryginalnych proporcjach, na szerokość między marginesami; na niskich ekranach może być wyższe niż ekran.
- 2026-12-23: Strona robocza Sun Creature: pierwsza sekcja (Intro) sticky, top 0, z-index 0; sekcje zdjęcie, Details i Gallery mają z-index 1 i tło (token tła strony), więc przy scrollu zdjęcie wjeżdża na stojącą sekcję intro (Piotr). Natywnie, bez kodu. Ruch do sprawdzenia w Preview.
- 2026-12-23: Sticky intro na stronie roboczej 2: sticky na samej Intro section (bezpośrednio w main) w Preview nie działało, przyczyny nie ustalono. Przebudowa na wzór pierwszej kopii: Intro section relative 70vh, w niej absolutna ramka „Tło intro (sticky, robocze)” WOoITok99 (200vh, padding 0 40/24/16), a w niej wrapper sticky top 0, 70vh, 100%. Sekcje niżej mają z-index 1 i tło. Do sprawdzenia w Preview.
- 2026-12-23: Przyczyna niedziałającego sticky na stronie roboczej 2: przez API ustawiałem pin `top`, a Framer bierze odstęp sticky z osobnego pola `positionStickyTop` (wszystkie działające sticky w projekcie mają positionStickyTop). Poprawka: Intro section znowu bezpośrednio w main, sticky z positionStickyTop 0px, z-index 0; ramka „Tło intro (sticky)” 200vh usunięta, wrapper wrócił do relative 1fr. Zasada na przyszłość: sticky przez API = position sticky + positionStickyTop.
- 2026-12-23: Strona robocza Sun Creature: duże zdjęcie w drugiej sekcji ma ramkę o stałych proporcjach 16:9 (aspectRatio 1.78) na wszystkich breakpointach, fill, kadr przypięty do dołu (przycina się góra), bez Max Height. Wzór: Estudio Niksen (plik 3:2, ramka 16:9). Plik bez zmian; stwór się mieści.
- 2026-12-23: Duże zdjęcie (ramka 16:9) na stronie roboczej 2: kadr wyśrodkowany w pionie (fillImagePositionY 50%), przycina się po równo góra i dół (Piotr). Stwór ze stopami widoczny na wszystkich breakpointach.
- 2026-12-23: Paralaksa dużego zdjęcia (strona robocza 2, na prośbę Piotra): ramka Ac6Abr6Jo „Ramka zdjęcia 16:9 (paralaksa)” bez wypełnienia, overflow clip; w niej zdjęcie Pf8PR40D2 (absolute, 100% szerokości, proporcje 3:2, wyśrodkowane w pionie, alt-text przeniesiony). Natywny scroll transform: onScrollTarget, viewport end, od wejścia sekcji ze zdjęciem (y -40) do wejścia Details (y +40); tablet ±27 px, telefon ±13 px, żeby stwór ze stopami zawsze się mieścił. Sticky intro bez zmian.
- 2026-12-23: Paralaksa dużego zdjęcia, poprawka (Piotr nie widział ruchu): prawdopodobna przyczyna - onScrollTarget dochodzi do klatki, gdy KONIEC sekcji-celu mija krawędź ekranu, więc ruch zaczynał się dopiero przy całym zdjęciu na ekranie i ciągnął się do końca Details (większość poza ekranem). Teraz: viewport start, klatka 1 bez celu (start strony), klatka 2 cel = sekcja zdjęcia CbkOWRd90 (koniec sekcji mija górę ekranu = zdjęcie znika). Ruch asymetryczny, bo stopy stwora są blisko dołu: desktop -56 → +36 px, tablet -39 → +26, telefon -19 → +11. Większy ruch wymagałby ucięcia stóp albo pustych pasków.
- 2026-12-23: Paralaksa dużego zdjęcia, start od pierwszego piksela scrolla (Piotr): ruch ruszał dopiero, gdy góra zdjęcia doszła do góry ekranu, bo przy onScrollTarget (viewport start) Framer przesuwa wartość, gdy sekcja-cel przejeżdża przez górę ekranu (od jej góry do jej końca), a przed pierwszym celem stoi. Dodana niewidoczna kotwica OU1xFvW0F „Kotwica paralaksy (0-70vh, robocze)” w main (absolute, top 0, 70vh, bez tła, pointer-events none, elementId kotwica-paralaksy) - nie sticky, więc pomiar się nie przesuwa. Klatki: start -56 → kotwica -12 → sekcja zdjęcia +36 (tablet -39/1/26, telefon -19/2/11). Ruch od 0 do ok. 70vh + wysokość sekcji zdjęcia.
- 2026-12-23: Paralaksa dużego zdjęcia (robocza 2) potwierdzona przez Piotra w Preview, ruch zmniejszony o ok. 1/3. DZIAŁAJĄCY PRZEPIS (natywnie, bez kodu):
  - Ramka Ac6Abr6Jo: proporcje 16:9 (aspectRatio 1.78), bez tła, overflow clip.
  - W niej zdjęcie Pf8PR40D2: absolute, left 0, width 100%, centerAnchorY 50%, aspectRatio 1.5 (pełne 3:2), fill obraz, kadr 50%/50%, alt-text.
  - Kotwica OU1xFvW0F w main: absolute, top 0, 70vh, bez tła, pointer-events none, elementId kotwica-paralaksy (nie może być sticky).
  - Na zdjęciu styleTransformEffect: trigger onScrollTarget, viewport start, klatki: [bez celu] → [cel kotwica] → [cel sekcja zdjęcia CbkOWRd90]. Wartości y: desktop -40 / -11 / 20 px (60 px łącznie), tablet -28 / -2 / 15, telefon -14 / 0 / 6.
  - Zasada Framera: przy onScrollTarget + viewport start wartość zmienia się, gdy sekcja-cel przejeżdża przez górę ekranu (od jej góry do jej końca); przed pierwszym celem stoi. Przy zmianie targetów przez API patchuj każde pole klatki osobno (sections.N.target), bo patch całego obiektu nie czyści starych targetów w replikach.
- 2026-12-23: Robocza 2: 20 px odstępu nad dużym zdjęciem przeniesione z sekcji zdjęcia (padding-top 0) do Intro section (padding-bottom 20) na wszystkich breakpointach (Piotr), żeby przy najeżdżaniu zdjęcia na sticky intro nie było pustego paska tła. Intro dalej 70vh; stwór, metryczka i tytuł podniesione razem z dołem treści (stwór i metryczka o 20 px, tytuł o 10 px), okruszki bez zmian. Odstęp metryczka-zdjęcie nadal 20 px.
- 2026-12-23: robocza 2 - nowa sekcja „Statement section (robocze)” (bYxqJSElb) między dużym zdjęciem a Details: section (padding boczny jak Gallery 40/24/16, tło token, z-index 1) → wrapper (max 1600, gap 24/16) → kopia „statement (Short text)” z Gallery (FEHytYJUL, oryginał bez zmian; kopia JQIn93b8t). Style identyczne (Serif M, h2, spacer lewej kolumny, na telefonie spacer ukryty), tylko dolny padding: 160/160/85 zamiast 120/120/64 (Piotr: 160; telefon proporcjonalnie). Paralaksa bez zmian (cel końca to sekcja zdjęcia).
- 2026-12-23: Statement pod zdjęciem (robocza 2, warstwa qBydIqgCI): na prośbę Piotra wymyślony dłuższy TEKST ROBOCZY (6 linijek na desktopie): „A weather spirit from old local beliefs, a shepherd of clouds who brings the rain. Sun Creature watches over the fields, gathering the clouds and leading them to where the earth is dry. Half figure, half weather. Made with Jan Sajdak.” Ewa musi zatwierdzić lub podmienić.
- 2026-12-23: robocza 2 - kolejność: Intro → „sekcja 2” (nazwa nadana przez Piotra, CbkOWRd90) → Statement → „sekcja 4 - zdjęcie na pełną szerokość (kopia, robocze)” (OKhMpyQTF, elementId zdjecie-pelne-2, to samo zdjęcie/ramka 16:9) → Details → Gallery. Paralaksa kopii (jbVxdLrRZ) ma własny zakres: viewport END, sekcje [start, cel = sama sekcja 4, cel = znacznik ZrJVMxfiT w Details (absolute, top 0, 100vh)], więc ruch trwa od wejścia zdjęcia dołem ekranu do wyjścia górą; wartości y jak w oryginale (D -40/-11/20, T -28/-2/15, P -14/0/6). Paralaksa sekcji 2 bez zmian.
- 2026-12-23: robocza 2 - blok tytułu (Słoneczny Stwór + Sun Creature) wyśrodkowany w pionie między dołem okruszków a górą dużego zdjęcia: padding-top kolumny tytułu cidniBqf3 65/65/64 (dół 0), wysokość 1fr bez zmian. Wyliczenie: okruszki absolute top 84 + linia 21 px (15 px × 140%; telefon 19,6) = dół 105/105/104; kolumna zaczyna się na 60 (padding wrappera), kończy 20 px nad zdjęciem; środek treści = połowa gdy padTop − padBottom = dół okruszków − 40. Działa przy każdej wysokości ekranu.
- 2026-12-23: robocza 2 - pasek nawigacji nie chowa się, stoi do chwili, gdy góra zdjęcia z sekcji 2 dojedzie do jego dołu, potem zdjęcie go spycha (natywnie, bez kodu). Zrobione na KOPII szablonu: „Navi-Footer (robocza 2 - navi spychany zdjęciem)” (ZHcRxIssE); tylko ta strona go używa, oryginał Navi-Footer (eXZyJj6ik, z override withNaviReveal) bez zmian dla innych stron. W kopii: top-bar (dDyb4OpbH) w ramce „Strefa navi” (d8XO0yf5e: absolute, top 0, 100% × 70vh = wysokość intro, pointerEvents none, z 10); top-bar sticky + positionStickyTop 0, pointerEvents auto, bez code override (więc też bez zmiany wariantu przy stopce). Wartości zmiennych strony (wariant navi, linia 0.2, kolor tła, link Contact) zachowane. Uwaga: zmiany w Navi-Footer nie przechodzą na tę kopię; przy zmianie wysokości intro zmienić też 70vh w strefie.
- 2026-12-23: robocza 2 - pasek ruszał za późno, bo Piotr zmienił ręcznie wysokość intro na desktopie na 50vh (tablet/telefon 70vh), a strefa navi w kopii szablonu miała 70vh. Strefa d8XO0yf5e: Desktop 50vh, Tablet/Tablet landscape/Phone 70vh. Framer nie pozwala powiązać wysokości ramki szablonu z sekcją strony, więc przy każdej zmianie wysokości intro trzeba zmienić strefę. Kotwica paralaksy OU1xFvW0F nadal 70vh na desktopie (nie zmieniana, różni się od intro 50vh).
- 2026-12-23: robocza 2 - Intro na desktopie 60vh (prośba Piotra, zamiast ręcznych 50vh); tablet/telefon 70vh. ZASADA: trzy wartości zawsze równe i zmieniane razem, na każdym breakpoincie: wysokość Intro (MKz6PLqVY), strefa navi w kopii szablonu (d8XO0yf5e) i kotwica paralaksy (OU1xFvW0F). Teraz: D 60/60/60, T i P 70/70/70. Nazwy warstw strefy i kotwicy to przypominają. Wyśrodkowanie tytułu nie zależy od wysokości intro (padding 65/65/64 bez zmian), koniec paralaksy = sekcja 2 (bez zmian).
- 2026-12-23: robocza 2 - Intro, strefa navi i kotwica paralaksy: 60vh na WSZYSTKICH breakpointach (Piotr: „Tak”). Na telefonie stwór i tytuł blisko siebie (bez nachodzenia na canvasie); na niskich telefonach może się ścisnąć - do sprawdzenia w Preview.
- 2026-12-23: robocza 2 - stack „Wartości” (NZ2GocEj2: 2026, Warsaw, Poland) przeniesiony z metryczki do kolumny stwora j06EIgvfg, absolute left 0 / bottom 0 (lewy dolny róg). Na tablecie i telefonie tekst nachodzi na nogi stwora (grafika wyśrodkowana) - do decyzji Piotra.
- 2026-12-23: robocza 2 - Intro, strefa navi i kotwica paralaksy z powrotem na 70vh na wszystkich breakpointach (Piotr: „Intro 70 VH”, odczytane jako 70vh wszędzie).
- 2026-12-23: robocza 2 - sekcja 4: zdjęcie podmienione na to z warstwy sqJI5MhHm (stwór w trawie pod niebem z chmurami, 2000×1333, proporcje 1,5 jak poprzednie), alt-text skopiowany ze źródła. Ramka 16:9, kadr i paralaksa bez zmian; sekcja 2 bez zmian.
- 2026-12-23: robocza 2 - „Wartości” (NZ2GocEj2) jednak w środkowej kolumnie „2 - Tytuł (fit)” (cidniBqf3): absolute, bottom 0, centerAnchorX 50% (dół kolumny, wyśrodkowane). Absolute, więc wyśrodkowanie tytułu bez zmian; stwór na miejscu, nic nie nachodzi na żadnym breakpoincie.
- 2026-12-23: robocza 2 - „Wartości” (NZ2GocEj2) na razie ukryte na wszystkich breakpointach (Piotr). Warstwa zostaje w kolumnie tytułu, gotowa do włączenia.

## 2026-12-24 - Robocza 3: niższe intro bez stwora, animacja zakładek
- Intro na robocza 3 bez grafiki Słonecznego Stwora (w wariancie E w Figmie go nie ma; grafika tylko ukryta, nie usunięta).
- Wysokość intro wg Figmy (zdjęcie sekcji 2 zaczyna się na 408 px): Desktop 408 px, Tablet 400 px, Phone 340 px. Strefa navi w szablonie i kotwica parallaxu zmienione razem z intro (te same wartości).
- Zakładki (komponent Zakładka/akordeon): rozwijanie przez płynną zmianę wysokości treści z 0 do auto i pojawianie się (opacity), plus obraca się o 90° w minus (pionowa kreska kładzie się na poziomą). Przejście 0,5 s, ease-in-out [0.65, 0, 0.35, 1]. Natywnie, bez kodu. Do oceny przez Piotra w Preview. **Od 2026-12-24 (później) bez opacity, patrz „zakładki odsłaniane dolną krawędzią”.**
- Puste miejsce pod „Next project” na zrzutach to stopka (sticky, 100vh, odsłania się przy scrollu); w edytorze jej nie widać. To nie błąd.
- Wszystkie zakładki, także Specifications, po załadowaniu strony są zwinięte, na każdym rozmiarze ekranu (Piotr, 2026-12-24).

## 2026-12-24 - Robocza 3: galeria na sticky z poziomym scrollem (Piotr)
- Zamiast karuzeli: sekcja galerii `f1mehH7uG` ma wysokość 300vh (telefon 250vh), w środku ekran `rY01CVd3e` na sticky (top 0, 100vh). Przy scrollu w dół pasek zdjęć `TChs3RAl7` jedzie w lewo (efekt Scroll Transform, wyzwalany kotwicami `vvO8vQgES` „galeria-start” i `uZlbnzwYZ` „galeria-koniec”). Strona rusza dalej dopiero po pokazaniu ostatniego zdjęcia. Natywnie, bez kodu.
- Przesunięcie paska w px: Desktop -3776, Tablet -2334, Phone -1238. Przy zmianie liczby albo rozmiaru zdjęć trzeba je przeliczyć. Na ekranach szerszych niż 1200 px po ostatnim zdjęciu zostaje trochę pustego miejsca z prawej.
- Pasek postępu: odcinek `no18t9cup` (1/5 szerokości) jedzie po linii razem ze scrollem. Linia ma stałą szerokość: 1120 / 762 / 358 px.
- Licznik „1 / 5” ukryty (`ptAfYpVS8`): bez karuzeli Framer nie daje numeru zdjęcia. Do decyzji Piotra.

## 2026-12-24 - Robocza 3: dopracowana kolumna z opisem (Details)
- Autorzy i „miejsce · rok” w kolorze Text Grey (jak na liście prac), tytuł i opis zostają czarne. Style bez zmian.
- Odstępy: tytuł - metryczka 6 px (było 8), nagłówek - opis 40 px (telefon 32).
- Opis: maxWidth 420 px (było 440) i równoważenie wersów (text wrap: balance), żeby ostatni wers nie był sierotą.
- Plus w minus (Piotr, 2026-12-24, zamiast obrotu o 90°): pionowa kreska plusa skraca się równo z góry i z dołu do środka (18 px do 1,5 px), aż chowa się za poziomą. Przy zwijaniu odwrotnie. To samo przejście co rozsuwanie treści (0,5 s).
- Kropka w „Warsaw, Poland · 2026” (Piotr, 2026-12-24): po obu stronach spacja półfiretowa niełamliwa (U+2002), z prawej dodatkowo spacja włosowa (U+200A), żeby odstęp był optycznie równy. Zwykłe spacje przeglądarka zlewała w jedną.
- Zakładki pojawiają się przy scrollu jedna po drugiej (Piotr, 2026-12-24): efekt Appear (in view, próg 0,3, jednorazowo) na 4 instancjach i dolnej linii: z przezroczystości i 24 px niżej, 0,9 s, ease-out, opóźnienia 0 / 0,12 / 0,24 / 0,36 / 0,48 s. Wszystkie rozmiary ekranu.
- Poprawka galerii (Piotr zgłosił 2026-12-24, że ruch szedł dopiero po odklejeniu): efekt Scroll Transform „onScrollTarget” liczy ruch w trakcie przewijania przez kotwicę (od jej górnej do dolnej krawędzi przy górze okna), a nie w punkcie. Kotwica końca `uZlbnzwYZ` ma teraz top 0 i wysokość = wysokość sekcji - 100vh (200vh / 200vh / 150vh), czyli dokładnie zakres, w którym ekran galerii jest przyklejony. Przy zmianie wysokości sekcji trzeba zmienić też tę kotwicę.

## 2026-12-24 - Robocza 3: koniec strony - Previous / Next zatrzymuje się nad stopką (eksperyment Piotra)
- Cel: na końcu scrolla nad stopką zostaje Previous / Next, teksty ok. 20 px od góry ekranu, pod nimi 40 px bieli.
- Framer nie umie wysokości „100vh minus X”, więc zrobione tak: w kopii szablonu robocza 3 (`N_JvsmWJG`, tylko ta strona) stopka zostaje 100vh, ale na jej górze jest biały pasek z kopią nawigacji projektów `ukt4RJGIz` (padding 20 / 40, linki te same). Na stronie wrapper nawigacji `kqXdgDqTX` jest sticky (top -15 px, czyli teksty 20 px od góry), pod nim odstęp `dQo8r7gg0` 160 px, sekcja ma dolny padding 40. Teksty stoją, biel jedzie w górę i odsłania stopkę, a pod spodem w tym samym miejscu są już identyczne teksty ze stopki.
- Przy zmianie linków prev/next na stronie trzeba je zmienić też w kopii w stopce.
- Tablet: tak samo (padding 24). Telefon: zwykły układ (kopia ukryta, bez sticky).
- Min. wysokość stopki 820 px na komputerze i tablecie (treść musi się zmieścić z białym paskiem), telefon 670 bez zmian.

## 2026-12-24 - Robocza 3: paralaksa drugiego szerokiego zdjęcia (sekcja 4)
- Zdjęcie `jU4ioutel` miało już efekt jak pierwsze (y -40 / -11 / 20 px, telefon -14 / 0 / 6), ale znacznik końca `am4k2cc3_` nie był włączony jako cel scrolla (brak elementId i scrollTargetEnabled), więc ruch najpewniej nie działał. Włączone (elementId „znacznik-sekcji-4”). Zasada: każdy znacznik użyty jako target efektu scroll musi mieć elementId i scrollTargetEnabled.

## 2026-12-24 - Robocza 3: zdanie na środku wypływa linia po linii (Piotr wybrał efekt „Lines”)
- Tekst `trcqDWKFi`: natywny efekt tekstu Framera, podział na linie, każda wers wjeżdża 40 px od dołu i z przezroczystości, 1 s, miękkie wyhamowanie, kolejne linie co 0,12 s, start gdy połowa tekstu jest na ekranie, jednorazowo. Wszystkie rozmiary.
- Różnica względem wzoru: we wzorze wersy wysuwają się zza niewidocznej krawędzi (maska), bez przezroczystości. Natywnie maska per wers wymagałaby ręcznego podziału tekstu na osobne wersy dla każdego rozmiaru ekranu (psuje się przy każdej zmianie tekstu). Do decyzji Piotra.
- Galeria: usunięte zdjęcie 2 (stwór przodem na tle drzew, Piotr 2026-12-24), zostały 4. Przeliczone przy tym samym tempie: wysokość sekcji 250 / 250 / 210vh, kotwica zakresu 150 / 150 / 110vh, przesuw paska zdjęć -2792 / -1710 / -914 px, odcinek postępu 1/4 linii (280 / 190 / 90 px, przesuw 840 / 572 / 268 px).

## 2026-12-24 - Robocza 3: napisy w intro wysuwają się jak Hero na Home (Piotr)
- „Słoneczny Stwór” i „Sun Creature” w ramkach-maskach (overflow clip, padding 4 px góra/dół na ogonki i akcenty; gap rodzica 0, więc odstęp bez zmian). Ustawienia skopiowane z „Land-Art & Sculpture” na Home: appear przy wczytaniu, wjazd od dołu bez przezroczystości, tween 1,4 s, krzywa [0.22, 1, 0.36, 1], opóźnienia 0,4 s i 0,52 s. Przesunięcie dopasowane do mniejszego tekstu: 40 px i 100 px (na Home 200 px). Wszystkie rozmiary.
- Korekta (Piotr, 2026-12-24): „Sun Creature” wysuwał się za długo względem małego napisu. Teraz przesunięcie 76 px (było 100, napis z maską ma ok. 66 px, więc dalej startuje w całości schowany), czas 1,2 s (było 1,4), opóźnienie 0,48 s (było 0,52). Kończy ok. 1,68 s, mały ok. 1,8 s. Mały bez zmian.
- Korekta (Piotr, 2026-12-24, „za szybko”): czas wjazdu wersu 1,6 s (było 1 s), odstęp między wersami 0,25 s (było 0,12), start dopiero gdy cały tekst jest na ekranie (próg 1, było 0,5). Przesunięcie 40 px i krzywa bez zmian.
- Kolumna opisu (Details) też wypływa linia po linii (Piotr, 2026-12-24): ten sam efekt co zdanie na środku (40 px, 1,6 s, 0,25 s między wersami, gdy tekst cały na ekranie), po kolei z opóźnieniem startu: nazwa 0 s, autorzy 0,25 s, miejsce · rok 0,45 s, opis 0,7 s. Style i kolory tekstów zmienione wcześniej przez Piotra zostały bez zmian. Uwaga: każdy tekst ma własny wyzwalacz (Framer nie ma jednego wspólnego), więc start zależy od tego, kiedy dany tekst cały wejdzie na ekran.
- Korekta kolumny opisu (Piotr, 2026-12-24): zamiast linii trzy bloki z efektem Appear (40 px od dołu, z przezroczystości, 1,6 s, gdy blok cały na ekranie, raz): nazwa `v74J2x8wU` 0 s, metryczka `XXtYbeamu` (obie linijki razem) 0,25 s, cały opis `vmQBtxImw` 0,5 s. Efekty tekstu linia po linii zdjęte z tych tekstów.
- Galeria skaluje się z szerokością ekranu (Piotr, 2026-12-24; pomysł koordynatora). Przesuw scrolla Framer przyjmuje tylko w px, więc rząd ma zawsze szerokość „kolumna + przesuw”: grupa `wAIrd1wKc` jest absolutna w ekranie sticky, przypięta lewa 40 / prawa -2752 px (Tablet 24 / -1686, Phone 16 / -898), wyśrodkowana w pionie. Zdjęcia 1fr, proporcje 3:2, więc rosną z ekranem. Pasek postępu ma prawy padding równy przesuwowi (2792 / 1710 / 914 px), czyli zawsze szerokość kolumny. Odcinek `no18t9cup` przypięty lewa 0 / prawa 840 (572 / 268) px, jedzie o tyle samo, więc zawsze kończy na prawym końcu (na szerszych ekranach jest dłuższy niż 1/4).
- Przy zmianie liczby zdjęć: przesuw D = 3 × (szer. zdjęcia + 24) przy najmniejszej szerokości breakpointu, i ta sama liczba w: przesuwie rzędu, prawym przypięciu grupy (padding boczny - D), prawym paddingu paska.
- Paralaksa obu szerokich zdjęć mocniejsza (Piotr, 2026-12-24): y Desktop -56 / -15 / 28 px (było -40 / -11 / 20), Tablet -38 / -3 / 21 (było -28 / -2 / 15), Phone -18 / 0 / 8 (było -14 / 0 / 6). Więcej się nie da bez odsłaniania krawędzi: zapas zdjęcia 3:2 w ramce 16:9 to ok. 5% szerokości na stronę (59 / 40 / 19 px przy najwęższym ekranie).
- Plus w minus, wersja ostateczna na razie (Piotr, 2026-12-24, wybrał wariant 1 z nagrania 6 wersji): w komponencie „Zakładka (akordeon)” `JXG_7P92N` po otwarciu cała ikona `fdw2QEqu0` obraca się o 180°, pionowa kreska skraca się do 1,5 px (chowa się za poziomą), a pozioma `DoZdwzOHv` lekko się wydłuża z 18 do 21 px (wyraźnie mniej niż w wariancie 2). Ikona i obie kreski mają własne przejście 0,35 s, ease [0.65,0,0.35,1], czyli szybsze niż zmiana wysokości zakładki (0,5 s, bez zmian). Działa na roboczej 3 i 4 (wspólny komponent). Nagranie: project-files ewa-dabrowska/robocza-3/plus-w-minus-wariant-1.mp4. Do sprawdzenia w Preview, czy Framer respektuje osobny czas warstw.

- Podkreślenie bieżącej strony w górnej nawigacji (Piotr, 2026-12-25): natywny styl linku `Nav Link Current` `GAy8YyGbg` ze stanem Current (lekcja Klika 7.07). Linki Work i About przeniesione z ramek `R8FL3377K` / `PahSkIvHN` na teksty `vhC2TL65T` / `NYAiQO8T1`. Styl nie ma koloru, więc kolor tekstu dalej daje wariant paska (biały/czarny/szary). Framer zaznacza tylko dokładną stronę: na /work i /about tak, na stronach pojedynczych prac (/work/...) Work nie jest podkreślony. Do sprawdzenia w Preview.

## 2026-12-25 - ED Official, Locations (Work): zanik dołu ryciny Herd
- Prośba Piotra: dół mapy Herd ma płynnie zanikać jak u Słonecznego Stwora. Robić **edycją samego pliku grafiki**, nie warstwami / maskami we Framerze, i zachować oryginał.
- Oryginał (plik z Framera, `vrKVQX9Gy8DXTA19IchyZhnIlD0.webp`): project-files `ewa-dabrowska/mapa-przyciecie/oryginaly/herd-oryginal-przed-zanikiem-2026-12-25.webp`.
- Nowy plik `1_herd-zanik.webp` (3540 × 1570, ten sam folder): przezroczystość maleje od ok. 850 px do zera przy ok. 1520 px, krzywa zmierzona ze Słonecznego Stwora (ok. 65 % przy 1075, 36 % przy 1275, 15 % przy 1425). Powyżej 790 px bez zmian. Podgląd: `herd-zanik-podglad-2026-12-25.png`.
- Piotr (po podglądzie): „jest dobrze, tylko odrobinę mocniej, ale nie na większym obszarze”. Ten sam obszar, krzywa podniesiona do potęgi 1,35: plik **`1_herd-zanik2.webp`** (podgląd `herd-zanik2-podglad-2026-12-25.png`).
- **Podmienione w ED Official** (`2Y5QAMcFC1AfpZezdjMHDwWAZM.webp`): warstwa „1 Herd” `S2VlwTTIX`, wszystkie 12 wariantów map frame `R9mXNEqJ8`. Alt-text, kadr i pinezka bez zmian. Nieopublikowane.
- Poprawka podkreślenia w nawigacji (Piotr, 2026-12-25): pierwsza wersja (styl linku ze stanem Current na tekście) nie działała w Preview, więc wycofana: linki wróciły na ramki, styl `Nav Link Current` usunięty. Teraz podkreślenie to osobna linia 1 px w komponencie navi-top, włączana zmienną szablonu na danej stronie (Work na /work i stronach prac, About na /about). Nowa strona, która ma podkreślać link, wymaga ustawienia tej zmiennej w ustawieniach strony. Podkreślenia tekstu przez textDecoration nie da się użyć, bo kontroluje je styl tekstu Sans.
- Link w nawigacji jako komponent z wariantem podkreślonym (Piotr, 2026-12-25): komponent `Nav link` zamiast ramek z linią. Klik w link bieżącej strony: płynny powrót na górę (Piotr wybrał zamiast przeładowania, którego Framer bez kodu nie umie): Work → /work#work-intro, About → /about#about-intro, logo → /#hero.

## 2026-12-25 - ED Official, Locations (Work): zanik dołu rycin Pełzacze i Kłos jak w Herd
- Prośba Piotra: ten sam efekt co w Herd, też edycją samych plików. Ta sama krzywa co `1_herd-zanik2.webp` (start ok. 850 px, zero przy ok. 1500 px), liczona od rycin bez zaniku (`4_pelzacze-szerokie`, `3_klos-szerokie`); nigdzie nie ciemniej niż przed zmianą.
- Nowe pliki w project-files `ewa-dabrowska/mapa-przyciecie/`: `4_pelzacze-zanik3.webp`, `3_klos-zanik2.webp`, podgląd `pelzacze-klos-zanik-podglad-2026-12-25.png`. Poprzednie wersje z Framera: `oryginaly/pelzacze-przed-mocniejszym-zanikiem-2026-12-25.webp`, `oryginaly/klos-przed-mocniejszym-zanikiem-2026-12-25.webp`.
- Podmienione w map frame `R9mXNEqJ8` we wszystkich 12 wariantach: „4 Pełzacze” `J0UKK4bEs` (`0oBOubszcCH9OQhWXt2brKm0eLM.webp`), „3 Kłos” `mjOuugfHX` (`KrJ3Q4Cy0CuBtJhegvIcrP0v2dw.webp`). Pinezki, kadr i alt-teksty bez zmian. Nieopublikowane.
- (cd.) Piotr: „pełzacze ok, kłos trochę mocniej”. Kłos: ten sam obszar, krzywa bazowa do potęgi 2,0 (było 1,35) - plik `3_klos-zanik3.webp`, podgląd `klos-zanik3-podglad-2026-12-25.png`, w Framerze `PIYJuWcAxlHImZf5ocQI9ySg.webp` (12 wariantów). Pełzacze zaakceptowane.

## 2026-12-25 - ED Official, Locations (Work): przejście między mapami 1 s
- Prośba Piotra: czas przenikania map 1,2 s → **1 s** na Desktop/Tablet (6 wariantów map frame `R9mXNEqJ8` bez „(Phone)”). Opóźnienie 0,2 s i krzywa 0.45, 0, 0.55, 1 bez zmian. Phone bez zmian: 0,8 s, opóźnienie 0,1 s. Pinezki i dymki bez zmian.

## 2026-12-25 - ED Official, Locations (Work): Tablet - mapy wyższe, przycięte po bokach
- Prośba Piotra: na tablecie ryciny przycięte z lewej i z prawej, żeby zajmowały więcej wysokości ekranu; pinezka w tym samym miejscu rysunku, ale mniej więcej na środku pierwszej kolumny z works-columns.
- Tablet: mapa ma **70vh** wysokości (wcześniej ok. 339 px przy szer. 810) i boczne marginesy 24 px (Piotr: „Chce marginesy/paddingi boczne”; pierwsza wersja sięgała do krawędzi ekranu). Pinezka na 10,7 % szerokości treści = **1/3 szerokości kolumny 1** od lewej (Piotr, późniejsza zmiana; wcześniej środek kolumny). Desktop i Phone wyglądają jak dotąd.
- Budowa: w sticky `xvrSBsd1Q` nowa ramka **„map position”** `f221NCSB3` (100 %) → **„map size”** `NOH91HC_L` (D 100 %, max 1403, proporcje 2,25; P od wpisu niżej: 100 % × 50vh; T 100 % × 70vh, overflow clip) → instancja map frame `sfWs_OIYt` (absolute, 100 % × 100 %; T szer. 114 %, środek X 43,18 %, dzięki czemu pinezka 21,51 % wypada na 10,7 % szerokości). **Rozmiar mapy zmieniaj w „map size”, nie w instancji.**
- W map frame `R9mXNEqJ8` cztery ryciny (12 wariantów) mają punkt kadru **21,51 % / 44,76 %** = pozycja pinezki. Dzięki temu pinezka trafia w to samo miejsce rysunku przy każdym przycięciu. **Zmiana pozycji pinezki = zmień też punkt kadru.**
- Sprawdzone na canvasie: 4 mapy na 810, dwie mapy w poziomie 1180. Preview nie sprawdzone. Nieopublikowane.

## 2026-12-25 - ED Official, Locations (Work): Phone - mapy wyższe, przycięte jak na tablecie
- Prośba Piotra: „na mobile zrób podobnie z obrazkami mapy”. Phone: mapa **50vh** (min. 260 px; wcześniej ok. 284 px przy szer. 390), marginesy boczne 16 px, pinezka w 1/3 szerokości pierwszej z 2 kolumn works-columns (16,1 % szerokości treści).
- „map size” `NOH91HC_L` na P: 100 % × 50vh, min. wys. 260 px, overflow clip; instancja `sfWs_OIYt`: szer. 108 %, środek X 46,9 %.
- Żeby nagłówek „Discover the art on site” nie wjeżdżał pod menu na niższych ekranach: sticky `xvrSBsd1Q` na P padding górny **60 px** (było 104), spacer `L8AIoLqmI` ukryty na P. Odstęp nagłówek - mapa dalej 80 px, wysokość sticky dalej 85vh.
- Sprawdzone na canvasie: 4 mapy na 390, jedna na 360. Preview nie sprawdzone. Nieopublikowane.
- Dolna linia paska nad stopką (Piotr, 2026-12-25): w wariancie „Navi footer” `dXwdV8c94` (pokazywany nad odsłoniętą stopką przez override withNaviReveal) odręczna linia Navi-line `ELZCLCOFm` ma krycie 0,2 (jak na roboczych stronach Sun Creature 2-4; najpierw 1, Piotr: za ciemna) i kolor Night. W pozostałych wariantach bez zmian (krycie ze zmiennej Line opacity).

## 2026-12-25 - ED Official, Work (Phone): paralaksa kolumn prac włączona - 🟡 do oceny w Preview
- Prośba Piotra: „włącz paralakse na mobile”. Phone: column 1 `F3hhrDhwL` **92**, column 2 `Akx3aOsV0` **100** (propozycja z czatu). Desktop i Tablet bez zmian (88 / 92 / 96 / 100).
- Dlaczego wcześniej była wyłączona (2026-12-09): 4 kolumny w siatce 2 × 2 nachodziłyby na siebie. Od 2026-12-15 na telefonie są tylko dwie kolumny obok siebie, więc ten powód odpadł.
- Kolumna 1 zjeżdża na końcu listy o ok. 230-300 px, więc works-columns `c71iNjLDr` na Phone ma dolny padding **240 px** (było 120, teraz jak D/T), żeby ostatnia praca nie weszła na sekcję Locations.
- (cd.) Piotr: „może 92 dla I a 98 dla drugiej na mobile” - column 2 **98** (było 100). Szacunek: gdy koniec listy wjeżdża na ekran, kolumna 1 kończy się ok. 20 px niżej niż kolumna 2, potem różnica rośnie do ok. 80 px. Padding 240 wystarcza. Nieopublikowane.

## 2026-12-25 - ED Official, Locations (Work, Phone): pinezka na środku ekranu, dymek nad nią
- Prośba Piotra: na telefonie pinezka na środku szerokości ekranu, a dymek z lokalizacją nad nią, wycentrowany względem pinezki. Zastępuje pinezkę w 1/3 pierwszej kolumny (tylko Phone; Tablet zostaje w 1/3, Desktop bez zmian).
- Instancja map frame `sfWs_OIYt` na P: szer. **233 %**, środek X **116,38 %** (pinezka 21,51 % wypada na 50 %). Mniejsza szerokość odsłoniłaby puste miejsce z lewej.
- Dymki w 6 wariantach „(Phone)” map frame: środek X 50 %, bottom **35 px** (8 px nad pinezką 27 px); wcześniej left 27, bottom -6.
- „map size” `NOH91HC_L` na P: min. wysokość **370 px** (było 260), żeby na niskich telefonach nie ucinało góry rysunku. Wysokość 50vh i marginesy 16 px bez zmian.
- Sprawdzone na canvasie: 4 mapy na 390. Preview nie sprawdzone. Nieopublikowane.

## 2026-12-25 - ED Official, Work (iPhone): „strona przesuwa się na boki” - ✅ zamknięte
- Zgłoszenie (Piotr, nagranie z iPhone'a, opublikowana strona): /work daje się lekko przesunąć w lewo i prawo.
- Pomiar nagrania: cały widok, razem z przypiętym paskiem nawigacji i przyciskiem edycji, przeskakuje o ok. 1,3 px, a treść jest o ok. 0,3-0,4 % większa niż powinna. To wygląda na minimalnie powiększony widok w Safari (np. po niedokończonym geście dwoma palcami), a nie na element wystający poza ekran.
- Pomiar opublikowanej strony (Chromium, szer. 390 / 393 / 402 / 430, góra strony i Locations): szerokość strony = szerokość ekranu, przewijanie w bok 0 px. Grafiki Stado i Słoneczny Stwór oraz mapa wychodzą poza swoje ramki, ale są przycinane (clip). W Safari nie sprawdzone.
- We Framerze nic nie zmienione. Próba: nowa karta prywatna, /work, przesunąć jednym palcem w bok. Jeśli dalej się rusza, szukać dalej po stronie Safari. Nie blokować powiększania strony (dostępność).
- (cd.) Piotr, 2026-12-25: „Już jest ok”. Bez zmian we Framerze.

## 2026-12-25 - ED Official, Locations (Work, Phone): większa pinezka, nagłówek na środku
- Prośba Piotra: na telefonie pinezka trochę większa, a „Discover the art on site” wyśrodkowany względem szerokości.
- Pinezka w 6 wariantach „(Phone)” map frame: **26 × 35 px** (było 20 × 27), przypięta czubkiem, więc wskazuje to samo miejsce. Ramki pinezki i dymka szer. 26, dymek bottom **43 px** (dalej 8 px nad pinezką).
- Nagłówek: ramka `EmsiUsbHd` na P wyrównanie **center** (D/T dalej do lewej).
- Opublikowane i sprawdzone na żywo (393 × 745, wszystkie 4 mapy): pinezka, dymek i nagłówek na środku ekranu, brak przewijania w bok.
- Podkreślenie w Nav link bliżej tekstu (Piotr, 2026-12-25): bottom -6 px → 0 px, na wszystkich breakpointach (jeden komponent), też w hoverze. Opublikowane.

## 2026-12-25 - ED Official, Work, Locations: rozmiar rysunków Herd i Słoneczny Stwór na kafelkach
- Prośba Piotra: na kafelkach Herd trochę za duży, Słoneczny Stwór trochę za mały. Zmienione na Desktop, Tablet i Phone.
- **Herd -13 %** (w pliku 274 × 349: 206 × 135 → 179 × 118), **Słoneczny Stwór +15 %** (98 × 166 → 113 × 190, wysokość jak Kłos). Linia nóg, środek w poziomie i grubość linii bez zmian. Pełzacze i Kłos bez zmian.
- Nowe maski w „tile graphic” `ToV51AwcH`, warstwa `alZ8MvF7n` (4 warianty, pliki `kafelek-*-v3.svg`); źródła w `content/grafiki/kafelki-locations/`, poprzednie wersje w historii repo.
- Opublikowane i sprawdzone na żywo (1280, 820, 393).

## 2026-12-25 - ED Official, Work, Locations: grafiki na kafelkach do ręcznego przesuwania
- Prośba Piotra: ramka każdej grafiki w rozmiarze samej grafiki i ręczne ustawianie położenia osobno dla każdego kafelka. Wcześniej ramka była wielkości pola 274 × 349, a miejsce rysunku było zaszyte w pliku SVG.
- Teraz w komponencie „tile graphic” `ToV51AwcH` warstwa „graphic” `alZ8MvF7n` ma w każdym wariancie rozmiar rysunku i położenie w % (centerAnchorX/Y). Przesunięcie lub zmiana rozmiaru tej warstwy działa od razu na stronie; grubość linii się nie skaluje.
- 12 niezależnych wariantów: rząd 1 komputer (Herd, Słoneczny Stwór, Kłos, Pełzacze), rząd 2 „(Tablet)” (nowe: `SXE79RHWI`, `G5KbOPbrm`, `F_WwMyFxu`, `VTGWjZds0`), rząd 3 „(Phone)”. Kafelki na Work mają na tablecie ustawione warianty „(Tablet)”.
- **Nie nadpisywać położeń ani rozmiarów z pamięci** - Piotr ustawia je ręcznie, zawsze najpierw odczytać stan.
- Herd (komputer) to wariant główny: Tablet i Phone mają celowo wartości różne o 0,01 %, żeby nie dziedziczyły jego przesunięć.
- Maski przycięte do rysunku: `content/grafiki/kafelki-locations/ramka/` (pliki bez „ramka” to wersje z pełnym polem 274 × 349).
- Wygląd bez zmian (porównanie na żywo przed/po: 1280, 820, 393). Opublikowane.

## 2026-12-25 - About, intro, Phone: grafika Ewy zmniejszona do 75 %

- **Powód (Piotr, zrzut z iPhone'a):** na telefonie lewa brzoza wchodziła na nagłówek „A Sculptor Working with the Forest Floor”.
- **Wykonanie:** instancja grafiki na Phone `HQkBcs2hPyW_kYintS` dostała `scale` 0.75 z punktem odniesienia dół-środek (`transformOriginX` 50 %, `transformOriginY` 100 %). Było 230 × 365,5 px, jest na ekranie ok. 173 × 274 px. Stopy zostają na linii ziemi, bo skalowanie idzie od dołu. Kreski grafiki są przez to cieńsze (1,41 → ok. 1,06 px), linia ziemi bez zmian (1,2 px). Desktop i Tablet bez zmian.
- Najpierw 0.82 - na opublikowanej stronie przy ekranie 390 × 664 brzoza dalej prawie dotykała nagłówka, stąd 0.75 (odstęp ok. 30 px przy 664 px wysokości; na wyższych ekranach większy).
- Sprawdzone na opublikowanej stronie (emulacja iPhone 14). Opublikowane - stała zgoda Piotra z 2026-12-25 na publikację ED Official po każdej skończonej zmianie.
- **Znalezione, niezmieniane:** znaczki na korze dwóch prawych brzóz mają na stałe kolor `#AAA` i kreskę 1 px (51 ścieżek w wariancie „Variant 10”), a lewa brzoza używa tokenu „Grafiki liniowe” (czarny). To nie błąd wyświetlania, tylko różnica w rysunku. Do decyzji Piotra, czy ujednolicić.

## 2026-12-26 - Kreska pod grafikami intro: usunięte białe tło komponentu
- **Decyzja:** w komponencie „bar-line (switch)” (`njZpInVQw`) oba warianty (Visible `bMvGiCha0`, Hidden `Gw1NccVAS`) mają teraz `fill` pusty zamiast `#FFFFFF`.
- **Powód:** po schowaniu kreski zostawał biały pasek 3 px, który przecinał rysunek (stopy, brzozy, trawa na `/about`) - zgłoszenie Piotra ze screenem z telefonu.
- **Zakres:** jeden komponent, więc poprawka działa wszędzie, gdzie jest użyty: About (kreska-ziemia) i Work (kreski intro i listy, też strony testowe hover). Home nie ma tego komponentu. W projekcie nie ma innych cienkich białych ramek tego typu.
- **Sprawdzone:** strona na żywo po publikacji, About po przewinięciu (telefon, tablet, komputer) - rysunek cały, bez białego paska; Work bez zmian w wyglądzie. Opublikowane.

## 2026-12-26 - About, grafika intro: prawa brzoza skrócona od góry o ok. 9%
- **Decyzja:** w wariancie 10 (`VxbW3NPY5`) komponentu grafiki `s6HLGVkdg` prawa brzoza „Brzoza 3 (mniejsza)” (`VxbW3NPY5F3vEgu3Au`) zaczyna się teraz na y = 30,5 zamiast 2,55 (krótsza o 28 px z 306). Podstawa na linii ziemi bez zmian.
- **Jak:** zmienione ścieżki obu linii pnia (`…ZLbaFDDys`, `…rAwB6g_oY`); najwyższe znamię kory `…D8omK2rjw` ukryte (`visible:false`, nie usunięte), kolejne `…ZfTgKu6Za` przesunięte o 5 px w dół, żeby nie stało przy samym czubku. Tylko wariant 10, inne warianty grafiki bez zmian.
- **Powód:** prośba Piotra ze zrzutem (czerwony prostokąt przy czubku prawego drzewa).
- **Sprawdzone:** opublikowana strona `/about` na telefonie, tablecie i komputerze. Opublikowane.

## 2026-12-26 - About, intro: rysunek Kłosa w kolumnie 3 (Desktop i Tablet)
- **Decyzja:** w kolumnie 3 intro (`cpFshhLvo`, nazwa zmieniona na „3 - Kłos”) jest ramka `Z1Z0SGa7U` „Kłos (rysunek, maska SVG)”: 365 × 336 px, absolutna, `right: 0`, `bottom: -14` (podstawa Kłosa stoi na linii ziemi), wypełnienie tokenem koloru linii + maska SVG. Tablet: `scale` 0,75 od prawego dolnego rogu, `bottom: -10`. Telefon: kolumna 3 jest ukryta, bez zmian.
- **Rysunek:** ten sam co komponent „Grafika · Kłos” (`sqDUJloxZ`), ale osobny plik `klos-about.svg` (asset `aMab2Az2TPgBRgRBxWFkqp0GU.svg`): grubość linii przeliczona tak, żeby po powiększeniu 3,2× główna linia miała ok. 1,5 px jak w grafice Ewy; usunięte szare odcinki ziemi z rysunku, bo ziemię robi wspólna kreska intro (która znika przy scrollu).
- **Wielkość:** Kłos z czubkiem mniej więcej na wysokości lewej brzozy, żeby obie grafiki ważyły podobnie po dwóch stronach nagłówka. To wybór Claude, Piotr nie podał wymiaru.
- **Ruch:** kolumna 3 ma ten sam scroll transform co kolumna 1 (y 0 → -160 px).
- **Sprawdzone:** opublikowana strona, komputer 1280 i tablet 810; telefon bez zmian. Opublikowane.

## 2026-12-26 - About, intro: Kłos na tablecie tej samej wielkości co na komputerze
- **Decyzja:** replika Tablet `PF3Ja7o5PZ1Z0SGa7U` ma `scale` 1 i `bottom: -14` (było 0,75 i -10). Kłos ma 365 × 336 px na obu breakpointach.
- **Powód:** Piotr: „nie zmniejszaj grafiki kłosa na tablet względem desktopa”.
- **Sprawdzone:** zrzut sekcji intro na tablecie 810 - Kłos nie dotyka nagłówka ani prawej brzozy. Opublikowane.

## 2026-12-26 - About, intro: osobna grafika Kłosa z brzozami (zamiast świerków)
- **Decyzja (Piotr):** na About Kłos ma własną wersję rysunku: zamiast świerków brzozy takie jak przy Ewie, w tych samych miejscach co świerki w poprzedniej wersji; bez krótkiej kreski podłogi pod Kłosem. Komponent „Grafika · Kłos” (`sqDUJloxZ`, lista prac) bez zmian.
- **Budowa w kolumnie 3 (`cpFshhLvo`):**
  - `Z1Z0SGa7U` „Kłos (rysunek, maska SVG)”: 141 × 336, `right: 112`, `bottom: -17`; maska `klos-about-bez-podlogi.svg` (asset `AwPXHlcrQL2m2uaWiOBnFzQRQ4Q.svg`): sam Kłos z odciągami i trawą, bez kreski podstawy i bez świerków. Łodyga dochodzi do wspólnej linii ziemi.
  - 4 natywne brzozy (ShapeContainer, skopiowane ścieżki z wariantu 10 grafiki Ewy, edytowalne): `XrYPLI8u0` średnia `right: 294`, `E0pQL3_I9` mała `right: 247`, `yY7wJ2lEm` mała `right: 87`, `qJ2tJQ6Vq` średnia `right: 25`; `bottom` 0 (małe 1).
- Tablet: te same wymiary i pozycje co Desktop (Piotr: nie zmniejszać). Telefon: kolumna ukryta.
- Stare pliki SVG z poprzednich prób (`klos-about.svg`, `klos-about-sam.svg`) nie są już używane.
- **Sprawdzone:** opublikowana strona, komputer 1280 i tablet 810. Opublikowane.

## 2026-12-26 - Strona „grafiki”: oryginał nowego Kłosa (z brzozami) + stała zasada
- **Zasada (Piotr):** „zawsze jak robisz nowe grafiki tego typu to ich oryginał umieszczaj na tej stronie” - dopisane do `CLAUDE.md` projektu (sekcja o Framerze).
- **Zrobione:** na stronie `grafiki` (`qrXREeJez`) ramka `leVfRECqZ` „Kłos (About, z brzozami)” 365 × 336 na pozycji 160 / 480, na prawo od starego Kłosa (`mSirYIlcc`). W środku kopia maski Kłosa i 4 natywnych brzóz. To kopia, nie komponent: zmiana na About nie zmienia jej sama (i odwrotnie).
- **Przesunięte o 400 px w prawo, żeby nic się nie nakładało:** Państwo Gąbczakowie (560), Billboard (720), Nowy gatunek (880), dwie ramki „Rzeźby kameralne” (1040, 1138) oraz duża ramka „Rzeźby kameralne - rysunek Piotra (1:1)” (1440).

## 2026-12-26 - Kłos z brzozami: drzewa w parach różnią się od siebie
- **Decyzja (Piotr):** dwa niższe drzewa mają się trochę różnić, dwa wyższe też; z niższych lewe ma być trochę niższe od prawego. Miejsca drzew bez zmian.
- **Zrobione (About `cpFshhLvo` i kopia na stronie „grafiki” `leVfRECqZ`):**
  - mała lewa (`E0pQL3_I9` / `tovkMb1lT`): krótsza od góry o 24 px, trzy najwyższe znamiona ukryte;
  - mała prawa (`yY7wJ2lEm` / `YZUJqi1Tg`): pełna wysokość, ukryta dłuższa gałązka (zostaje krótka);
  - wysoka lewa (`XrYPLI8u0` / `ZiLraDgZ1`): bez zmian;
  - wysoka prawa (`qJ2tJQ6Vq` / `ZnV7B_HDI`): wyższa o 14 px, ukryta krótka gałązka.
- Elementy ukryte przez `visible:false`, nie usunięte. Opublikowane.

## 2026-12-26 - Kłos z brzozami: skrajna lewa brzoza niższa, gałązki po lewej
- **Decyzja (Piotr):** ostatnie drzewo po lewej jeszcze trochę niższe, a gałązki mają wystawać po lewej stronie pnia, nie po prawej.
- **Zrobione (About `XrYPLI8u0` i kopia na stronie „grafiki” `ZiLraDgZ1`):** czubek obniżony o kolejne 16 px (pień zaczyna się na y = 46,5; teraz jest o 30 px niższa od prawej wysokiej), dwa najwyższe znamiona ukryte, obie gałązki odbite lustrzanie na lewą stronę pnia. Opublikowane.

## 2026-12-26 - Kłos z brzozami: wyższy Kłos, skrajna lewa brzoza jeszcze niższa
- **Decyzja (Piotr, głosowo):** Kłos odrobinę większy, żeby był wyższy; pierwsza brzoza z lewej jeszcze trochę niższa, jej gałązki niżej na pniu.
- **Kłos:** ramka `Z1Z0SGa7U` 158 × 376 (było 141 × 336, +12%), `right: 103,5`, `bottom: -19`; środek i podstawa w tym samym miejscu. Sam Kłos ma ok. 340 px od ziemi do czubka (było 304). Nowa maska `klos-about-wyzszy.svg` (asset `ndILaxLTPiai1NKhsFQWEdIMfA.svg`) z przeliczoną grubością linii, żeby została taka sama. Desktop i Tablet jednakowo.
- **Brzoza `XrYPLI8u0`:** czubek niżej o kolejne 16 px (pień od y = 62,5), gałązki przesunięte o 26 px w dół, jedno znamię ukryte.
- **Strona „grafiki”:** to samo w kopii (`gnQDWFOka`, `ZiLraDgZ1`); ramka `leVfRECqZ` ma teraz 365 × 376, `top: 440`.
- **Grubości linii w intro About (stan):** Ewa z drzewami: 1,53 px (pnie, część konturów), 1,41 px (większość rysunku), 1 px (szare znamiona kory). Kłos: 1,53 px (kontur, łodyga), ok. 0,93 px (trawa), ok. 0,73 px (poprzeczki, odciągi; szare przez przezroczystość). Linia ziemi 1 px.

## 2026-12-26 - Kłos z brzozami: obie lewe brzozy niższe o 20 px i 20 px w lewo
- **Decyzja (Piotr, głosowo):** obie brzozy po lewej stronie Kłosa skrócić mniej więcej o tyle samo; przesunąć je razem trochę w lewo, dalej od Kłosa.
- **Zrobione (About i kopia na stronie „grafiki”):** wysoka lewa (`XrYPLI8u0` / `ZiLraDgZ1`) pień od y = 82,5, `right: 314` (było 294); mała lewa (`E0pQL3_I9` / `tovkMb1lT`) pień od y = 45,5, `right: 267` (było 247). Gałązki obu przesunięte o 20 px w dół, znamiona przy nowym czubku ukryte. Odstęp między nimi bez zmian. Na tablecie 810 do brzozy przy Ewie zostaje ok. 150 px.

## 2026-12-26 - Kłos z brzozami: skrajna prawa brzoza 8 px w prawo, reszta 16 px w lewo
- **Decyzja (Piotr, głosowo):** skrajne prawe drzewo ok. 8 px w prawo; dwie lewe brzozy, Kłos i niższa prawa brzoza ok. 16 px w lewo.
- **Zrobione (About i kopia na stronie „grafiki”), wartości `right`:** wysoka prawa `qJ2tJQ6Vq` 17 (było 25); wysoka lewa `XrYPLI8u0` 330; mała lewa `E0pQL3_I9` 283; Kłos `Z1Z0SGa7U` 119,5; mała prawa `yY7wJ2lEm` 103. Ramka oryginału `leVfRECqZ` poszerzona do 380 px (`left: 145`), żeby mieściła lewą brzozę.

## 2026-12-26 - Kłos z brzozami: próba z szarymi brzozami (tylko kopie, strona bez zmian)
- **Tło (Piotr, głosowo):** Kłos za mało odróżnia się od brzóz, bo rysowany jest taką samą linią; nie chce nowych rodzajów linii.
- **Próby na stronie „grafiki” (rząd `top: 880`), opublikowana strona About bez zmian:**
  - A `jHNLPkTeS` (left 145): brzozy szare (krycie 55%, jak szare linie Kłosa) i cienkie (0,73 px, jak poprzeczki Kłosa);
  - B `zK6YRJGRc` (left 585): brzozy szare (krycie 55%), grubość bez zmian (1,53 / 1,41 px).
- **Podglądy całego intro** (wyrenderowane na opublikowanej stronie przez podmianę stylów w przeglądarce, bez zapisu): `about-podglad/proba-klos-A-…` i `proba-klos-B-…` dla 1200 i 810.
- **Status:** czeka na wybór Piotra (A, B albo zostaje czarne). Po wyborze przenieść na About (`cpFshhLvo`) i do oryginału `leVfRECqZ`, kopie prób usunąć.

## 2026-12-26 - Kłos i Ewa: próba C, wszystkie brzozy szare (tylko podgląd)
- **Piotr (głosowo):** grubość linii zostaje obecna (wariant A z cienkimi odpada); otwarty jest tylko kolor. Chce zobaczyć wersję, w której brzozy przy Ewie i przy Kłosie mają ten sam kolor.
- **Podgląd C:** wszystkie 7 brzóz szare (krycie 55%), Ewa, Kłos, krzew i trawa czarne. Pliki `about-podglad/proba-klos-C-wszystkie-brzozy-szare-…` (1200 i 810), wyrenderowane w przeglądarce bez zapisu. Strona i canvas About bez zmian.
- **Status:** czeka na wybór: B (szare tylko przy Kłosie), C (wszystkie szare) albo czarne jak teraz. Przy wdrożeniu C: krycie 0,55 na kontenerach brzóz w wariancie 10 grafiki Ewy (`VxbW3NPY5uhFr6uOMA`, `…t8KVNsa8A`, `…F3vEgu3Au`; w pierwszym są też 4 kępki trawy, które zszarzeją razem z nim) i na 4 brzozach w `cpFshhLvo`.

## 2026-12-26 - About intro: brzozy i krzew szare (wdrożone, opublikowane)
- **Piotr (głosowo):** „Wstaw, ale ten taki krzew przy jej prawej nodze to też byś zrób szarym”. Wybrany wariant C: wszystkie brzozy szare, obecna grubość linii.
- **Wykonanie:** krycie 0,55 na kontenerach brzóz i krzewów w wariancie 10 grafiki Ewy (`VxbW3NPY5` + `uhFr6uOMA`, `t8KVNsa8A`, `GgzfjtINm`, `F3vEgu3Au`, `eupXNC2iK`, `plIUnxd1e`) oraz na 4 brzozach przy Kłosie w `cpFshhLvo`. Ewa, Kłos i trawa czarne. Działa na komputerze, tablecie i telefonie (ten sam wariant).
- **Strona „grafiki”:** oryginał `leVfRECqZ` ma brzozy z tym samym kryciem; kopie prób A i B usunięte.
- **Sprawdzone** na opublikowanej stronie (1200 / 810 / 390): zrzuty `about-podglad/about-intro-szare-brzozy-…-2026-12-26.png`.
- Szarość to krycie, nie osobny kolor: gdyby kiedyś brzozy nachodziły na inne linie, będą przez nie prześwitywać.

## 2026-12-26 - About intro: trawa przy Ewie też szara (opublikowane)
- **Piotr (głosowo):** „też te liście traw musi być zmienione na szare”. Kontener trawy w wariancie 10 grafiki Ewy (`VxbW3NPY5R50udZi92`) dostał krycie 0,55, jak brzozy i krzew. Linia ziemi czarna.
- Trawa przy Kłosie jest częścią maski SVG i ma tam już krycie 0,5 - zostawiona bez zmian (różnica niewidoczna).
- Figmę (makiety About) aktualizuje osobny wątek.

## 2026-12-27 - About intro: kreska ziemi już się nie chowa (opublikowane)
- **Piotr:** „usuń chowanie kreski w sekcji intro na stronie about”.
- **Wykonanie:** z instancji `vW3PYzC3E` („bar-line (ziemia)”, wcześniej „…znika ze scrollem”) usunięty efekt przełączania wariantu przy scrollu (Visible → Hidden przy sekcji `RVD9GwAb5`). Kreska zostaje w wariancie Visible na wszystkich breakpointach. Efekt przesuwania przy scrollu (y 0 → -160) bez zmian. Komponent „bar-line (switch)” i strona Work nietknięte.
- **Sprawdzone** na opublikowanej stronie (1200 / 810 / 390): po przewinięciu o 300 i 1800 px kreska ma pełną szerokość.

## 2026-12-27 - Zakładki na stronie pracy: nowy ruch plusa w minus (opublikowane)
- **Piotr:** wskazał efekt https://codepen.io/axe312/pen/RNzZXE, po obejrzeniu podglądu: „ok zrobmy tak”. Zastępuje wersję z 2026-12-24 (obrót całej ikony i kurczenie pionowej kreski).
- **Wykonanie:** komponent „Zakładka (akordeon)” `JXG_7P92N`, natywnie. W wariancie Otwarta pozioma kreska `DoZdwzOHv` obrócona o 180°, pionowa `DJ84nyhdZ` o 90°, obie zostają 18 px; cała ikona `fdw2QEqu0` się nie obraca. Przejście 0,5 s, ease [0.25, 0.1, 0.25, 1].
- Grubość kresek wpisana jako 2 px (było 1,5): przeglądarka i tak pokazywała 2 px, a przy 1,5 kreski w minusie nie nakładały się idealnie i na tablecie minus był grubszy. Nie wracać do 1,5 px.
- **Sprawdzone** na opublikowanej stronie robocza 4 (1200 / 810 / 390): kąty w trakcie ruchu i końcowy minus. Podgląd: project-files `ewa-dabrowska/plus-w-minus/plus-w-minus-efekt-z-linku.mp4`.
- **Zmiana tego samego dnia (Piotr: „animacja plusa bez ruchu poziomej kreski”, opublikowane):** pozioma kreska stoi, obraca się tylko pionowa o 90° i nakłada się na poziomą; przy zwijaniu wraca. W wariancie Otwarta `DoZdwzOHv` ma obrót 0° (było 180°). Czas, krzywa i wymiary bez zmian. Sprawdzone na opublikowanej roboczej 4 (1200 / 810 / 390), otwieranie i zwijanie.

## 2026-12-27 - Sun Creature robocza 4: pusty pasek stopki 129 px na Desktop (opublikowane)
- **Piotr:** zmienił dolny padding „toru napisów” `ZnD2LbTpL` (Desktop 40 → 24 px) i poprosił o dopasowanie wysokości stopki. Napisał „na about”, ale warstwa o tej nazwie jest tylko na stronie Sun Creature robocza 4 (`l1K1vu7_z`); na About nic nie zmieniono.
- **Wykonanie:** pusty pasek `cuSkggBP_` w szablonie `gPOasLPSY` (tylko ta strona): Desktop 145 → **129 px** (tor 464 px - sekcja 335 px). Tablet i Tablet landscape bez zmian (padding toru dalej 40 px, pasek 136 px). Phone: pasek ukryty.
- Zasada: wysokość paska = wysokość toru minus wysokość sekcji `RoGdgo7Lo`. Zmiana paddingu toru = zmienić pasek o tyle samo.

## 2026-12-27 - Work, Locations: w dymkach przy pinezkach nazwa projektu zamiast lokalizacji
- **NIEAKTUALNE od 2026-12-28** (zob. wpis „w dymkach znów lokalizacja, kafelki bez pineski”).
- Prośba Piotra: przy pinezkach nie lokalizacja, tylko nazwa projektu (jak tytuł na kafelku): Herd, Słoneczny Stwór, Pełzacze, Kłos. Lokalizacja zostaje na kafelkach.
- Teksty dymków (`z9hJ2FSrF`, `UuUUIrjkt`, `lTEW9UfPM`, `uOSOnCsP8`, warstwy „project name”) zmienione we wszystkich wariantach map frame `R9mXNEqJ8` (też Phone i „koniec (bez pinezki)”). Link do Google Maps i ikona bez zmian; aria-label np. „Herd - Rouen, France, open in Google Maps”. Dymek ma szerokość auto, więc dopasował się do nazwy.
- Opublikowane (stała zgoda Piotra z 25.12 na publikowanie ED Official po zmianach).

## 2026-12-27 - ED Official, Work, Locations (telefon): kafelki chowają się pod nagłówkiem - PRÓBA
- Prośba Piotra: na telefonie kafelki jadące w górę mają chować się za stackiem z nagłówkiem „Discover the art on site” i nie pokazywać się nad nim.
- Kolejność warstw na telefonie: mapa (z-index 1), kafelki „text” `TaKRtC7tX` (2), nagłówek z tłem (3). Sam z-index nagłówka nie wystarczał, bo leżał w sticky razem z mapą.
- Nowe w Wrapper `pLJXWn4ta`: „title layer (phone) - over tiles” `lJJI6Vcxt` (absolute, na całą wysokość, top 120 px = górny padding Wrappera na telefonie, pointer-events none) > „sticky (title)” `rzojI16J3` (sticky 0, 85vh jak sticky mapy) > „title + background (hides tiles)” `Zpxg5FjrB` (tło 240, padding 100 / 0 / 16 / 0) > tekst `MqTbS0Dhd`. Widoczne tylko na telefonie.
- Na telefonie stary stack nagłówka `EmsiUsbHd` jest ukryty, a padding górny „sticky (title + image)” `xvrSBsd1Q` ma 174 px zamiast 100 (100 + nagłówek 34 + odstęp 40), więc mapa stoi tam, gdzie stała.
- **Uwaga:** tekst nagłówka jest teraz w dwóch warstwach (telefon osobno). Zmiana treści = zmiana w obu. Zmiana wysokości sticky mapy (85vh) lub paddingu Wrappera (120) na telefonie = ta sama zmiana w nowej warstwie.
- **Cofnięcie:** usunąć `lJJI6Vcxt`, na telefonie pokazać `EmsiUsbHd` i ustawić padding górny `xvrSBsd1Q` na 100 px.
- Sprawdzone na żywo: 393 i 360 px; tablet 820 i komputer 1280 bez żadnej różnicy względem stanu sprzed zmiany. Opublikowane.

## 2026-12-27 - ED Official, Work, Locations (telefon): nagłówek wyżej, mapa na środku
- Prośba Piotra: nagłówek trochę wyżej, mapa wyśrodkowana między dolną krawędzią nagłówka a dołem ekranu.
- Nagłówek 100 → 80 px od góry ekranu (nawigacja ma 60 px): padding „title + background (hides tiles)” `Zpxg5FjrB` 80 / 0 / 16 / 0.
- „map position” `f221NCSB3` na telefonie: wysokość 100vh, padding górny 114 px (80 + nagłówek 34), rozkład Center; padding „sticky (title + image)” `xvrSBsd1Q` = 0. Sticky dalej ma 85vh, więc droga scrolla i kafelki bez zmian.
- Na ekranie 393 × 745 nad i pod mapą jest po ok. 119 px (wcześniej 40 nad i 198 pod).
- **Zmiana wysokości nagłówka na telefonie = ta sama zmiana paddingu w `f221NCSB3`.**
- **Cofnięcie samej tej zmiany:** `Zpxg5FjrB` padding górny 100, `f221NCSB3` wysokość auto, padding 0, rozkład Start, `xvrSBsd1Q` padding górny 174. Pełne cofnięcie próby z wpisu wyżej: dodatkowo jak opisano tam (`xvrSBsd1Q` = 100).
- Sprawdzone na żywo 393 i 360 px; tablet i komputer bez zmian. Opublikowane.

## 2026-12-27 - ED Official, Work, Locations (telefon): gradient pod nagłówkiem
- Prośba Piotra: kafelki mają znikać pod nagłówkiem płynnie, bez ostrej linii.
- Nowa warstwa „fade (tiles disappear softly)” `Jkcy1xkZL` w „sticky (title)” `rzojI16J3`, zaraz pod nagłówkiem: 60 px, gradient z rgb(240, 240, 240) do tego samego koloru z kryciem 0, pointer-events none (kafelki pod nią są klikalne).
- Dolny padding `Zpxg5FjrB` 16 → 6 px, gradient zaczyna się tuż pod nagłówkiem (120-180 px od góry ekranu) i kończy nad mapą.
- **Cofnięcie:** usunąć `Jkcy1xkZL`, dolny padding `Zpxg5FjrB` = 16 px. Zmiana tła sekcji = zmiana koloru także w `Zpxg5FjrB` i w gradiencie.
- Sprawdzone na żywo 393 i 360 px; na tablecie i komputerze warstwy nie widać. Opublikowane.

### 2026-12-27 · ED Official Home: strzałka „Explore Works” przypięta do tekstu - ✅
- Zgłoszenie Piotra: strzałka przesuwa się przy skalowaniu okna i znika.
- Przyczyna: strzałka była przypięta do ramki „subtext” (`WBZmTzWqw`, prawa krawędź 542 px + przesunięcie), a tekst jest wyśrodkowany w tej ramce. Przy innej szerokości okna i na Tablecie strzałka odjeżdżała od napisu (na Tablecie była ok. 120 px na lewo od tekstu), a na Phone miała zniekształconą szerokość (23 px, dwa piny).
- Poprawka (jedna nowa warstwa): ramka „hero-explore-link” `SFF_NibSK` w „subtext”, stack poziomy, szerokość jak dawniej tekst (498 / 377 / 215 px), overflow visible. W środku tekst `eBvZBRowr` (szerokość auto) i strzałka `FkWyMEgp5` (absolute, left 86 px, top 14 px; Phone left 76, top 13). Strzałka liczy pozycję od początku napisu, więc nie zależy od szerokości okna. Link /work i hover bez zmian.
- Sprawdzone na opublikowanej stronie: 390, 600, 809, 810, 1000, 1199, 1200, 1440, 1920 px - ogonek zawsze ok. 20 px pod końcem „Works”, strzałka widoczna po animacji. Opublikowane.
- Uwaga: na canvasie Tablet (810) zdjęcie zasłania początek „Explore Works” i „&” - to stan sprzed zmiany, nie ruszane.

## 2026-12-27 - Locations: mniejsza pinezka na telefonie
- Prośba Piotra: pinezka na mapach na telefonie szer. **22 px**, wysokość proporcjonalnie (było 26 × 35) → **22 × 30 px**. Zmienione we wszystkich 6 wariantach „(Phone)” map frame `R9mXNEqJ8` (ramka pinezki, SVG, ramka „dymek (bez obrotu)” szer. 22). Czubek w tym samym punkcie mapy. Dymek nad pinezką: bottom 43 → **38 px** (odstęp 8 px bez zmian). Komputer i tablet bez zmian (25 × 34). Opublikowane.

## 2026-12-27 - ED Official, Work, Locations (telefon): mapy z pinezkami 60 px wyżej
- Prośba Piotra. „map position” `f221NCSB3` na telefonie: padding dolny 0 → **120 px** (mapa jest wyśrodkowana, więc 120 px na dole = 60 px w górę); góra dalej 114 px. Dymki i pinezki jadą razem z mapą. Zastępuje „mapa na środku” z wpisu wyżej.
- Na ekranie 393 × 745 nic nie zasłania mapy. Na niskich ekranach (360 × 640) gradient pod nagłówkiem rozjaśnia górne ok. 45 px mapy; pinezki i dymki są odsłonięte.
- **Cofnięcie:** padding dolny `f221NCSB3` = 0.
- Przed tą publikacją na żywej stronie na telefonie nie było nagłówka „Discover the art on site” (warstwy `lJJI6Vcxt` nie było w opublikowanej wersji, choć we Framerze była włączona). Po publikacji jest. Razem z tym poszła czekająca zmiana na Home (telefon): strzałka przy „Explore Works” ok. 14 px w prawo.

## 2026-12-27 - Locations: angielskie nazwy prac w dymkach i na kafelkach
- Prośba Piotra: nad pinezkami i na kafelkach angielskie nazwy: Słoneczny Stwór → **Sun Creature**, Pełzacze → **Crawlers**, Kłos → **Ear of Grain** (Herd bez zmian). Zmienione: teksty dymków we wszystkich wariantach map frame `R9mXNEqJ8` + aria-label, tytuł (kontrolka `zY9AxGHVS`) kafelków na /work `Ytv86yZmw`, `dU6cgQFwd`, `WBzJCjg2z` i ich replik Tablet/Phone (miały własne nadpisania). Kopie kafelków na stronach testowych nieruszane.
- CMS Works: pole **Title** jest po polsku dla wszystkich prac (Herd = „Stado”), angielskie nazwy już są w **Title (EN)**. Lista/siatka/hover na /work pokazują Title, strona pracy pokazuje Title (EN). Slugi (sloneczny-stwor, pelzacze, klos) i Key nie zależą od zmiany. Decyzja Piotra co do CMS - w toku.
- Opublikowane 27.12 razem z porządkami warstw sekcji Locations (inny wątek).

## 2026-12-27 - ED Official, Work, Locations: porządki w warstwach (zgoda Piotra „ok”)
- **Błędy:** dymki przy wszystkich pinezkach są klikalne (wcześniej tylko Herd na początku). „See the work” na 4 kafelkach (zmienna `zQJ_q4MXD`) prowadzi do stron prac: herd, sloneczny-stwor, pelzacze, klos. Nagłówek jest H2 i nie jest ukryty przed czytnikami.
- **Usunięte:** 8 luźnych elementów na canvasie Work, w Locations tile dwie martwe warstwy, wariant No border i zmienne Graphic, Font Size, Gap, Fill, w map frame zmienna Overflow.
- **Układ:** sekcja ma 5 warstw mniej, aktualna budowa w framer-map.md. Kafelki szersze o 9 px (komputer) i 10 px (tablet), telefon bez zmian.
- **Wpadka:** usunięcie zmiennej Fill zabrało białe tło kafelków na telefonie; przez kilka minut było to na żywej stronie. Przywrócone (biel 85 %). Wniosek: przed usunięciem zmiennej sprawdzić ją w każdym wariancie, a po zmianie porównywać też obraz, nie tylko położenie.
- Sprawdzone na opublikowanej stronie przy 1920, 1280, 820 i 393: zmiana map, chowanie kafelków, dymki, linki. Na telefonie zrzuty jak sprzed zmian. Na telefonie dymek nie działa tylko wtedy, gdy zasłania go sam kafelek.
- Opublikowane razem z angielskimi nazwami prac (wpis wyżej). Strony robocze `/test-hover-1…8` i `/hover-ostateczny` zniknęły z projektu w trakcie prac, nie usuwał ich ten wątek.

## 2026-12-27 - Work: nazwy prac z pola Title (EN)
- Wybór Piotra (karta): lista, siatka i hover na /work pokazują **Title (EN)** zamiast polskiego Title, dla wszystkich prac. Przełączone powiązania: siatka work-image-reveal (4 kolumny, kontrolka `MFsmkcAJT`), tytuł wiersza listy `hpqjD0NJd`, trzy komponenty hover wiersza (`qwpSe323q`), na Desktop, Tablet i Phone. CMS bez zmian. Opublikowane.
- **Pole Title (polskie nazwy) zostaje w CMS** (Piotr): na docelowej stronie projektu polska nazwa (Title, mała bezszeryfowa) stoi **nad nagłówkiem**, a nagłówkiem jest Title (EN) szeryfem, np. „Słoneczny Stwór” nad „Sun Creature”. Strona projektu jeszcze nie przebudowana.
- Braki polskich nazw w Title (stan 27.12): Title = angielska nazwa przy **Singers from Cered** (Original title: „Śpiewacze z Cered”), **Owl Spirit** (od 2026-12-29 w CMS: „Duch Sowy”), **Billboard** („Bilbord”), **Micro Voyagers** („Micro voyagers (Palukańczycy)”); „Homo Empathicus” i „Kroppemann” takie same w obu językach. Do decyzji Piotra/Ewy, nic nie zmienione. W Title (EN): „Kroppemaan” (w Title „Kroppemann”) i „Micro voyagers” małą literą - do sprawdzenia.

## 2026-12-27 - ED Official: próba „stopka nakrywa mapę” na kopii strony Work
- Pytanie Piotra („na próbę”). Kopia strony `/work-proba-stopka` (`F20MaSfns`) z kopią szablonu (`N8_0UP9CT`): stopka absolute, dół 0, z-index 9 (było sticky, 4); spacer po ostatnim kafelku 200vh (było 100vh). Bez nowych warstw i bez nowego kodu. Decyzja, czy przenieść na /work - Piotr.
- Szczegóły i sposób wycofania: backlog.md → „stopka najeżdża na nieruchomą sekcję Locations”.

## 2026-12-27 - About: lead „Sculptor and land artist…” w stylu Serif Statement (opublikowane)
- **Piotr (głosowo):** tekst w sekcji „The Artist - tekst + zdjęcie” jest błędnie w stylu nagłówkowym.
- **Było:** styl **Serif M** `XPPeAIioJ` (tag stylu h2; 36 / 32 / 28 px, interlinia 120 / 140 / 120 %). **Jest:** **Serif Statement (roboczy)** `rUQ4NsN7M` (32 / 28 / 22 px, interlinia 130 %), rozmiarów stylu nie zmieniano.
- **Zmienione warstwy:** tekst „słowo” `fcweGxiW8` w komponencie „Słowo leadu (jasne / czarne)” `GaHOswr6g` (oba warianty; 19 instancji tylko na About, Desktop i Tablet) oraz zwykły „lead” `N6gdawDie` (widoczny na Phone) na wszystkich breakpointach. Styl Statement jest wyśrodkowany, więc wyrównanie wpisane ręcznie: Desktop / Tablet do lewej, Phone do środka (jak było). Max width (540 / 440 px), odstępy i znaczniki słów bez zmian.
- **Sprawdzone** na opublikowanej stronie (1200 / 810 / 390): 3 / 4 / 3 linie (było 3 / 4 / 4), słowa dalej ciemnieją ze scrollem, zdjęcie i wiersze kategorii na miejscu. Zrzuty: `about-podglad/about-lead-styl-przed-po-…-2026-12-27.png`.
- Tytuły wierszy Media / Themes / Materials dalej używają Serif M (to nagłówki). Nazwa „(roboczy)” przestaje pasować, bo styl jest już na dwóch stronach - propozycja: „Serif Statement”; nazwy nie zmieniono.

## 2026-12-28 - Pasek nawigacji bez tła podczas scrolla w górę

- **Piotr:** „ukryj jakiekolwiek tło w pasku gornym navi podczas scrolla w góre”.
- **Zrobione** w istniejącym override `withNaviReveal` (`Overrides/FooterReveal.tsx`, na `top-bar` `k71iw8WZV` w szablonie Navi-Footer, wszystkie strony i szerokości). Natywnie się nie da: efekt scrolla na pasku jest już zajęty przez kolor od sekcji, a kierunek scrolla i tak wykrywa ten override (istniejący wyjątek od „bez kodu”).
- **Jak działa:** gdy pasek wraca przy scrollu w górę, znika kolor tła wariantu (warstwy o nazwie „Navi …”) i odręczna kreska „Navi-line”, z przejściem 0,3 s. Logo, linki i podkreślenie aktywnego linku zostają. Na samej górze strony i nad odsłoniętą stopką tło jak dotąd. Chowanie przy scrollu w dół bez zmian. Hamburgera w pasku nie ma, więc go to nie dotyczy.
- **Poprzedni stan (do przywrócenia):** tła wariantów navi-top `kXt1_NbzS`: Navi white `UM2pca82o` var(--token-qx5IP1e3g), Navi black `X9aezXAzQ` i Navi black - logo odręczne `WyPiokuKx` var(--token-qchUt9AVM), Navi grey `D3PxXGqkj` rgb(240,240,240), Navi footer `dXwdV8c94` var(--token-grRLMTkH4), Navi przezroczysty `aGdmyu3q8` rgba(0,0,0,0). Bez rozmycia tła i cieni. Kreska `ELZCLCOFm`: krycie ze zmiennej Line opacity (0 / 0,2), w Navi footer 0,2. Komponentu nie zmieniano, zmienił się tylko override: powrót = usunąć `NAVI_CLEAR_CSS` i `setClear` z pliku (albo historia wersji Framera).
- **Ryzyko czytelności:** bez tła czarne / białe logo i linki leżą bezpośrednio na treści, np. na zdjęciach i kafelkach prac (Home, Work, strona projektu) i na tekstach przewijanych pod paskiem. Do sprawdzenia w Preview przez Piotra; niczego nie publikowano.

## 2026-12-28 - Locations: odstęp pinezka - dymek 12 px
- Prośba Piotra: odstęp między pinezką a dymkiem 8 → **12 px** na wszystkich mapach i rozmiarach. Desktop/Tablet: dymek left 33 → **37 px** (pinezka 25 + 12). Phone (dymek nad pinezką): bottom 38 → **42 px** (pinezka 30 + 12). Wszystkie warianty map frame `R9mXNEqJ8`, też „koniec (bez pinezki)”. Odstęp tekst - ikona w dymku bez zmian (8 px). Bez publikacji (publikowanie zablokowane limitem transferu, Piotr nie chce teraz publikować).

## 2026-12-29 - Locations: „Solar Creature” w jednej linii na kafelku
- Piotr: nazwa łamała się na dwie linie (na komputerze i tablecie, mimo wolnego miejsca). Przyczyna: tytuł i ramka „heading” miały szerokość auto w komponencie Locations tile `U5tFslXt5`, a Framer liczył ją za wąsko. Zmiana: „heading” `HRl59oURh` i „title” `Y27yp0ON4` szerokość **100%** (warianty Desktop/Tablet/Phone). Najwęższy kafelek (Mobile small) ma ok. 250 px treści, nazwa przy 22 px ok. 110 px, więc mieści się wszędzie. Bez publikacji.

## 2026-12-28 - Locations: mniejszy odstęp nazwa pracy - lokalizacja na kafelkach
- Piotr: zmniejszyć odstęp między nazwą pracy a lokalizacją (wartość dobrana przez Claude). Komponent Locations tile `U5tFslXt5`, ramka „heading” `HRl59oURh`: Desktop przez zmienną „Gap title-subtitle” `cklIUYLoy` 12 → **6 px** (ustawione na 16 instancjach kafelków, wszystkie breakpointy); Tablet i Phone (stała wartość w wariancie) 8 → **4 px**. Bez publikacji.

## 2026-12-28 - Locations: w dymkach znów lokalizacja, kafelki bez pineski
- Piotr: niekonsekwencja - przy pinezce na mapie była nazwa pracy (link do Map), a przy pinezce na kafelku lokalizacja. Wybrał opcję 1: napis mówi, dokąd prowadzi link.
- **Dymki** (map frame `R9mXNEqJ8`, wszystkie 12 wariantów, też Phone i „koniec”): tekst = lokalizacja, identyczna jak na kafelku: Rouen, France · Warsaw, Poland · Zawoja, Poland · Bug Meadow, Poland. Link do Google Maps, ikona i odstępy bez zmian. Warstwy tekstu nazwane „location”, dymki „dymek: <miejsce>”, aria-label np. „Rouen, France - location of Herd, open in Google Maps”.
- **Kafelki** (komponent Locations tile `U5tFslXt5`, warianty Desktop/Tablet/Phone): ramka „place” `V91CqfOxK` bez linku i aria-label, pineska `SqbzrApU1` ukryta (nie usunięta), tekst `g_6SbkYc0` presetem Sans `hlV5_YYPM` zamiast Sans Link (bez podkreślenia). Nazwa pracy i „See the work” bez zmian. Kontrolka z adresem Map (`SyrjXMX0W`) została w komponencie, nieużywana.
- Bez publikacji.

## 2026-12-28 - Locations: odstęp pinezka - dymek 16 px w rzędzie
- Prośba Piotra: tam, gdzie dymek stoi obok pinezki (Desktop, Tablet i Mobile large 500-809 px, który korzysta z wariantów desktopowych), odstęp 12 → **16 px**: dymek left 37 → **41 px** (pinezka 25 + 16), 24 dymki we wszystkich 6 wariantach desktopowych map frame `R9mXNEqJ8`, też „koniec”. Pinezki bez zmian, więc czubek stoi w tym samym punkcie. Mobile small (dymek nad pinezką): zostaje 12 px (bottom 42). Ear of Grain mieści się też przy 500 px (prawa krawędź dymka ok. 220 px z 468 px widocznej mapy). Bez publikacji.

## 2026-12-28 - Work: próba 2, stopka nakrywa mapę + paralaksa treści stopki (na kopii)
- **Piotr:** „tak” na próbę paralaksy treści stopki połączonej z nakryciem, bez kodu i bez publikacji. Która wersja trafi na /work (obecna, samo nakrycie, nakrycie + paralaksa): decyzja Piotra.
- **Gdzie:** ED Official, strona `OACWuIbBf` „Work (PRÓBA 2 - nakrycie + paralaksa)”, `/work-proba-stopka-paralaksa`, **Draft** (nie publikuje się); szablon `mpHE4oUxu` „Navi-Footer (PRÓBA 2 - nakrycie + paralaksa)”. Kopie próby 1 (`F20MaSfns`, `N8_0UP9CT`); /work, próba 1 i wspólny szablon bez zmian.
- **Budowa:** w stopce `v6UrP3oJK` (Clip) nowa warstwa `aeEc2ioXh` „footer-content (paralaksa)” (1fr × 1fr, z-index 3) obejmuje footer-top i footer-bottom. Tło stopki i footer-bar są poza nią, więc się nie przesuwają. Końcowy układ stopki taki sam jak w próbie 1.
- **Efekt:** natywny Scroll Transform, trigger `onInView` (Layer in View), viewport end: krycie 0,3 → 1 i y -140 → 0 px (Desktop, Tablet landscape), -80 → 0 px (Tablet, Phone S). Przy -140 na pionowym tablecie górna krawędź stopki ucinała na początku „Get in touch”, stąd -80.
- **Sprawdzone w Preview** (okno 782 px wysokości; 1200, 1024, 820, 390): ruch działa, na końcu strony treść jest na swoim miejscu i ma pełne krycie. Niesprawdzone: prawdziwy telefon, Safari. Uwaga: po zmianie efektu Preview trzeba odświeżyć, bo pokazuje starą wartość.

## 2026-12-28 - Work: nakrycie odrzucone, próba 2 przerobiona (Locations odjeżdża do góry + paralaksa stopki)
- **Piotr:** „Chcę nie nakrycie, tylko to, żeby jednak ta sekcja locations odjeżdżała też do góry.” Przyjęte odczytanie: Locations i stopka jadą razem do góry, a treść stopki jedzie wolniej i nabiera krycia (paralaksa zostaje).
- **Zmiana na próbie 2** (`OACWuIbBf`, `/work-proba-stopka-paralaksa`, Draft; szablon `mpHE4oUxu`): stopka `v6UrP3oJK` z absolute (z 9) na **relative, z 4**, czyli zwykła kolejność za stroną; spacer `uVVtuE6AX` 200vh → **100vh** (jak na /work). Replikom trzeba było ustawić to osobno. Efekt paralaksy `aeEc2ioXh` bez zmian.
- Różnica od obecnego /work: tam stopka jest sticky i stoi pod stroną (odsłonięcie), tu wjeżdża od dołu razem z ruchem strony.
- Sprawdzone w Preview: 1200, 1024, 820, 390 (okno 782 px). /work, wspólny szablon i próba 1 bez zmian, nic nie opublikowane. Czeka na ocenę Piotra.
- **Pułapka Preview:** otwarte bezpośrednio linkiem z `view=preview` pokazuje pasek z domyślnym (ciemnym) wariantem szablonu. Otwierać przyciskiem play z canvasu.

- **Poprawka tego samego dnia (Piotr: „Przecież tu chodzi tylko o ukrycie koloru tła”):** dopisek w override cofnięty, `withNaviReveal` jest jak przed 28.12 (samo chowanie przy scrollu w dół, wariant Navi footer na stopce). Zamiast tego natywnie: **wypełnienie usunięte (fill null) w wariantach navi-top** Navi white, Navi black, Navi black - logo odręczne, Navi grey (Locations) i Navi footer. Pasek jest teraz przezroczysty zawsze, ale widać go tylko na górze strony (tam kolor sekcji = dawny kolor paska), przy scrollu w górę i nad stopką. Kolory logo i linków dalej zmieniają się od sekcji (warianty zostały). Kreska Navi-line bez zmian (0 / 0,2, w Navi footer 0,2). Robocza 4 ma własny szablon (gPOasLPSY, pasek sticky, bez override), ale używa tego samego komponentu navi-top, więc też jest bez tła. Hamburgera nie ma. Canvas Home / Work / About / robocza 4 (Desktop) i Home (Phone): góra strony wygląda tak samo jak przed zmianą. Poprzednie kolory tła - lista wyżej.

## 2026-12-28 - Robocza 4: kreska pod paskiem tylko na górze strony i nad stopką

- **Piotr:** „Żeby na roboczo 4 kreska w pasku nawigacyjnym pojawiała się tylko na samej górze ekranu” + „i na stopce”.
- **Natywnie:** na stronie /sun-creature-robocza-4 (`l1K1vu7_z`) zmienna szablonu „Navi linia (krycie)” = 0, więc kreska w pasku nie pokazuje się, gdy pasek wraca przy scrollu w górę. Zamiast niej w `main` (`x6eNt3Oet`) ta sama kreska jako warstwa strony: „Navi-line (góra strony, zamiast kreski w pasku)” `fDiMAKcJV` (absolute, top 57 px, left/right 40 / 24 / 16 px jak padding paska, 3 px, Night, krycie 0,2, ta sama maska SVG, z-index 9). Odjeżdża razem z treścią.
- **Stopka:** kreska nad stopką zostaje (wariant Navi footer). Przy okazji jej krycie jest teraz zmienną: w navi-top „Line opacity (stopka)” `lekDJrRV0` (domyślnie 0,2), wystawioną w szablonie Navi-Footer jako „Navi linia na stopce (krycie)” `EEf_DqcWd` (domyślnie 0,2). Wszystkie strony mają 0,2 jak dotąd. (Zmienna szablonu usunięta tego samego dnia, patrz „Białe logo i linki w pasku”.)
- Home, Work i About bez zmian. Sprawdzone na canvasie (1200 / 810 / 390): kreska na górze strony na swoim miejscu. Bez publikacji.
- **Poprawka (Piotr 28.12: „niech się pojawia po dojechaniu do góry ekranu. Po załadowaniu strony natomiast niech się pojawia razem z nawigacją”):** kreska nie jedzie już z treścią. Teraz jest to warstwa **fixed** na breakpoincie: „Navi-line na górze strony (pokazuje się tylko na samej górze)” `zTQKmaoIC` (top 57 px, left/right 40 / 24 / 16 px), z Appear „Scroll target” do kotwicy `LkB2eNS7J` („kotwica: góra strony”, absolute w main, top 0, 10 px, id `gora-strony`), replay, fade 0,3 s. W środku kreska `fDiMAKcJV` z Appear on mount jak pasek (y −60, opacity 0, 1 s, opóźnienie 1,6 s). Natywnie. Ruch do sprawdzenia w Preview.
- **Poprawka (Piotr 28.12: „Po załadowaniu strony paska nie widać”):** Appear „Scroll target” warstwy `zTQKmaoIC` miał threshold 0,5 (linia na środku ekranu), więc mała kotwica nigdy jej nie przecinała. Teraz threshold 0 (górna krawędź ekranu), kotwica `LkB2eNS7J` top −10 px, wysokość 20 px. Sprawdzone w Preview (1200 / 820 / 390, wątek stopki): po załadowaniu kreska jest razem z paskiem, w środku strony przy powrocie paska jej nie ma, na samej górze wraca, nad stopką kreska z paska jest. Zmienna szablonu „Navi linia na stopce (krycie)” usunięta przez wątek stopki (krycie 0,2 na stałe w top-bar).

## 2026-12-28 - Kreska na roboczej 4: wejście bez opóźnienia, wyjście razem z paskiem; sprzątanie

- **Piotr:** kreska po załadowaniu ma się pojawić na miejscu, bez zjeżdżania i bez opóźnienia względem paska; przy scrollu w dół ma odjechać do góry razem z paskiem. Zrobione natywnie: z kreski `fDiMAKcJV` usunięty Appear on mount (był y −60, 1 s, opóźnienie 1,6 s). Warstwa `zTQKmaoIC`: enter samo krycie 0,05 s bez opóźnienia (najpierw 0,3 s; po wyjściu kreska wracała z y −40 i przecinała logo), exit y −40 + krycie 0, 0,4 s, ease 0.44/0/0.56/1 (jak `withNaviReveal`). Kotwica `LkB2eNS7J` (teraz „trigger page-top”) 12 px wysokości, top −10 px. Preview (wątek stopki): wejście razem z paskiem, scroll w dół - kreska i pasek przesunięte o tyle samo (±1 px), środek strony bez kreski, na górze wraca.
- **Sprzątanie (Piotr: „usuń pozostałości dawnego zachowania”).** Usunięte, bo nieużywane nigdzie:
  - zmienna navi-top „Line opacity (stopka)” `lekDJrRV0` (krycie kreski w wariancie Navi footer znów wpisane na stałe 0,2; wartości 0,2 w instancjach usunięte);
  - wariant navi-top „Navi przezroczysty (robocza)” `aGdmyu3q8` (fill rgba(0,0,0,0), appear on mount y −60 1 s / 1,6 s, left 6500; żadna strona go nie wybierała, a teraz wszystkie warianty są bez tła);
  - szablon „Navi-Footer (robocza 4)” `gPOasLPSY` (żadna strona go nie używała; miał pasek `PjBPV9tWc` sticky w „Strefa navi” `eq6pxx7GK` absolute, stopkę `X1L72KaFM`, zmienne jak Navi-Footer; robocza 4 jest na wspólnym Navi-Footer);
  - z `Overrides/FooterReveal.tsx` funkcja `withFooterReveal` i mapa `SHOW` (od dawna nieprzypięte do żadnej warstwy). `withNaviReveal` bez zmian.
  - Powrót: historia wersji Framera.
- **Zostawione, do decyzji Piotra:** wariant „Navi black - logo odręczne” `WyPiokuKx` (nieużywany, ale to próba odręcznego logo); ukryta kreska „Navi-line” `nfJXqgJk7` (krycie 0 we wszystkich wariantach); zmienna szablonu „Navi linia (krycie)” (wszystkie strony mają teraz 0, więc kreska w pasku widać tylko nad stopką); dwa egzemplarze paska na stronie Design „Buttony”.

### 2026-12-28 · Figma „E.D. Web”: przycisk „Explore Works” na stronie `buttons` - ✅
- Prośba Piotra: przenieść przycisk z hero na Home (ED Official) do Figmy, strzałka jako edytowalny wektor.
- Ramka `1136:2` (ciemne tło #1B1B1B, tylko podkład), w niej przycisk `1136:3`: tekst Instrument Sans Regular 16 px / 140 % i „Strzałka” `1136:5` (jeden wektor, 5 punktów, 34 × 9 px, kreska 0,73 px, left 86, top 14). Kolor obu: 196/196/196 (token Line). Wymiary jak we Framerze na Desktopie. We Framerze nic nie zmieniono.

### 2026-12-28 · ED Official Home: próba nowej strzałki w „Explore Works” - 🟡 czeka na ocenę Piotra
- Prośba Piotra: wypróbować strzałkę, którą sam poprawił w Figmie (`1136:5` w ramce `1136:2`): krótszy ogonek, 27 × 9 px, lekko obrócona, trochę niżej.
- Nowa ramka **hero-explore-arrow-v2** `W74JUWfVp` (SVG `pQONyGL_3`, 29 × 11, kolor 196/196/196, ten sam efekt pojawiania) w `SFF_NibSK`: left 92, top 15; Phone left 89, top 14 (ogonek zaczyna się tam, gdzie w starej strzałce).
- Stara strzałka `FkWyMEgp5` **ukryta na wszystkich breakpointach, nie usunięta**. Powrót: pokazać `FkWyMEgp5`, ukryć `W74JUWfVp`. Po akceptacji: usunąć starą.
- **Poprawka tego samego dnia:** Piotr sam przesunął strzałkę na Desktopie (left 97, top 14; Tablet dziedziczy). Na jego prośbę ogonek dłuższy o 2 px w lewo, grot bez ruchu: ramka i SVG 31 × 11, left Desktop / Tablet **95**, Phone **87**, top 14.
- **Druga poprawka (Piotr: „jeszcze 2px”, „uaktualnij w figmie”):** ogonek o kolejne 2 px dłuższy (razem 4), grot bez ruchu: ramka i SVG **33 × 11**, left Desktop / Tablet **93**, Phone **85**, top 14. Strzałka w Figmie `1136:5` ma teraz ten sam kształt i położenie co Desktop we Framerze.
- **Trzecia poprawka:** Piotr obrócił strzałkę w Figmie (ok. 5°, grot wyżej) i chciał we Framerze nową grafikę, **bez efektu obrotu (rotation)**. SVG w `pQONyGL_3` podmienione na wersję z obrotem wpisanym w kształt; ramka i SVG **33 × 12**, left 93 / 93 / 85 i top 14 bez zmian. Zasada: obrót grafiki = nowy SVG, nie rotation.
- Hover i link bez zmian. Sprawdzone na zrzutach D / T / P; Preview nie (przeglądarka Claude niezalogowana do Framera). Nieopublikowane.

## 2026-12-28 - Linki w górnej nawigacji: kreska na hover rysuje się i znika w prawo

- Prośba Piotra (nagranie z ekranu): kreska pod Work / About / Contact na hover rysuje się od lewej do prawej, po zjechaniu kursora znika w prawo (lewy koniec dogania prawy). Z klatek nagrania: wejście ok. 0,5 s, wyjście ok. 0,42 s, oba z wygaszeniem na końcu.
- Zrobione natywnie w komponencie Nav link `NPrBuaq0c` (bez kodu):
  - Usunięty wariant gestu hover `iHpoWf_4h` (kreska pojawiała się przez opacity).
  - Zwykły `n4Ke_B5xJ`: kreska `q9oL4CWzb` przypięta do lewej, szerokość 0 px; przejście natychmiastowe; Mouse Enter → wariant „Hover (kreska rysuje się)” `fn0FjvUMJ`, Mouse Leave → „Po hover (kreska znika w prawo)” `y5b5qfElU`.
  - Hover `fn0FjvUMJ`: kreska na całą szerokość, przejście 0,5 s, ease [0.22,1,0.36,1].
  - Po hover `y5b5qfElU`: kreska przypięta do prawej, szerokość 0 px, przejście 0,45 s; po 0,5 s (Appear z opóźnieniem) wraca do Zwykły bez animacji, żeby kolejne najechanie znów rysowało od lewej.
  - Podkreślony `n2Rw9aHSJ` (aktywna strona): bez interakcji, stała kreska, jak dotąd.
- Styl tekstu linków: „Sans Buttons” `hlV5_YYPM` (dawny „Sans”, przemianowany przez Piotra) - już był używany, bez zmian.
- Nieopublikowane.
- Poprawka (28.12, wieczorem): szybkie ponowne najechanie w trakcie znikania rysowało kreskę od prawej. Dodany przejściowy wariant „Start (kreska od lewej, przejściowy)” `OUQ3_yRSh` (kreska z lewej, szerokość 0, przejście Instant, Appear → Hover po 0,05 s); „Po hover” na Mouse Enter przełącza na „Start”. Opóźnienie w akcji Mouse Enter (Zwykły, potem Hover po 0,03 s) nie działa we Framerze: opóźniona akcja przepada przy zmianie wariantu. Sprawdzone w Preview (1200, Home i /work): wejście od lewej, wyjście w prawo, szybki powrót od lewej, aktywna strona ze stałą kreską, kolory bez zmian.
- Poprawka 2 (28.12, wieczorem): Piotr zauważył, że po zjechaniu kreska znikała nagle. Przyczyna: Framer nie animuje zmiany zaczepienia (lewy → prawy pin) ani zmiany rozmiaru do 0 (także 0,1%). Rozwiązanie: kreska `q9oL4CWzb` w torze „podkreślenie tor” `cWOR593Ul` (absolute, 1 px, Overflow Clip), zawsze pełnej szerokości; zmienia się tylko położenie przez piny: Zwykły i Start lewy -64 / prawy 64 px, Hover i Podkreślony 0 / 0, Po hover 64 / -64 px. Kreska wjeżdża od lewej i ucieka w prawo, a przycięcie daje wygląd rysowania i znikania. Uwaga: 64 px wystarcza dla Work / About / Contact przy obecnym stylu; dłuższy napis lub większy tekst wymaga większej wartości. Sprawdzone w Preview (1200, Home i /work).
- Poprawka 3 (28.12): Piotr - znikanie za szybkie. „Po hover” ma teraz przejście 0,6 s (było 0,45 s), powrót do „Zwykły” po 0,65 s. Najechanie bez zmian (0,5 s). Sprawdzone w Preview, także szybki powrót kursora.
- Poprawka 4 (28.12): Piotr - kreska ma odcinać się od koloru tekstu linku. Kreska `q9oL4CWzb` ma opacity 50% we wszystkich wariantach Nav link (także Podkreślony, czyli aktywna strona). Kolor dalej z tej samej zmiennej co tekst.

## 2026-12-28 - About: odstęp kreska → „The Artist - tekst + zdjęcie” jak na Work (nieopublikowane)
- **Piotr:** odległość sekcji „The Artist - tekst + zdjęcie” od kreski nad nią ma być taka sama jak sekcji „works-columns (parallax)” od kreski na Work. Wzorzec = Work, nie zmieniany.
- **Work (odczyt z canvasu, od dolnej krawędzi `bar-line` do góry kolumn):** Desktop i Tablet 40 px (dolny padding `view-switch-bar`), Mobile large i Mobile small 67 px (20 px odstępu w pasku + 47 px górnego paddingu `work list`; w tym odstępie stoi Grid / List). Oba mobile mają to samo.
- **About:** zmieniony tylko górny padding „Section 2” `sO7OTbyM1`: Desktop 24 → 0, Tablet 32 → 0, Phone 40 → 47. Odstęp od kreski: Desktop 64 → 40, Tablet 72 → 40, Phone 60 → 67 px (na D/T dokładnie 40,3, bo kreska stoi 40,3 px nad dołem intro). Kreski, intro i napisów w intro nie ruszano.
- Liczone z wartości warstw, bez Preview. **Nie opublikowano** (Piotr 28.12: nie publikować).
- Poprawka 5 (28.12): Piotr - kreska 2 px wyżej, bliżej napisu. Tor `cWOR593Ul` ma bottom 2 px (było 0) we wszystkich wariantach.
- Poprawka 6 (28.12): Piotr - kreska 1 px niżej. Tor `cWOR593Ul` ma bottom 1 px.

## 2026-12-28 - Przełącznik Grid / List na Work: kreska jak w nawigacji

- Prośba Piotra: taka sama odległość kreski od liter jak w linkach nawigacji i taka sama animacja na hover.
- Nowy komponent „Zakładka widoku (Grid/List)” `FqrLWyQt0` (zmienna Label `HBWRSVFpk`). Warianty: Nieaktywna `jtF7clgtv` (Sans Buttons), Hover `ezqL3AUZj` (0,5 s), Po hover `H4aZSa2Rg` (0,6 s, po 0,65 s wraca do Nieaktywnej), Start `B9SK8kiGc` (przejściowy, po 0,05 s Hover), Aktywna `Q4SOH3Exo` (Sans Medium, stała kreska, bez interakcji). Mechanika jak w Nav link: rysowana kreska (SVG, opacity 0.8) przesuwana w przyciętym torze (tor bottom 5,5 px, wys. 4 px), piny -34 / 34 px, 0 / 0, 34 / -34 px. 34 px wystarcza dla „Grid” i „List”; dłuższy napis wymaga więcej.
- Na Work w gallery-tab `w78pDJNZW` i list-tab `klgXCk_om` są po dwie instancje (aktywna i nieaktywna), widoczność ze zmiennej strony `yCNS6gv4T` jak wcześniej; kliknięcie dalej na ramce zakładki. Stare etykiety i SVG usunięte, padding zakładek 0. Kopia na stronie Design „Buttony” bez zmian.
- Sprawdzone w Preview (1200 / 810 / 390): odległość od liter zgodna z nawigacją do ok. 0,5 px, animacja i przełączanie działają, nic nie przycięte. Nieopublikowane.
- 28.12, później: kreska pod linkami nawigacji (Nav link) ma opacity 60% (było 50%), we wszystkich stanach (Piotr). Grid / List bez zmian (rysowana kreska, opacity 80%).

## 2026-12-28 - Jedna strzałka-komponent w Explore Works, Read more i View selected works (NIEOPUBLIKOWANE)
- **Prośba Piotra:** przyciski z „kreską” jak Explore Works mają mieć jednakową odległość kreski od prawego dolnego rogu napisu i to samo zachowanie na hover; najlepiej jeden komponent kreski z animacją w środku. „Kreska” zrozumiana jako rysowana strzałka (te przyciski nie mają podkreślenia).
- Nowy komponent „Strzałka rysowana (kreska)” `E6xhKWwGt`: Spoczynek `fgMfWanRJ`, Hover `Vc3ybBiw8` (kształt, ruch po łuku i 0,35 s przeniesione bez zmian z `wci2F3QUS`; grot `FyrWjt0pO`, maska `ERrvU2Yaa`, linia `oRCqCBRLi`). ID `lcxjbJWuf`, `h0nT_Il5Z`, `LORRsEgmV`, `G2iXyB9XD` z wcześniejszych wpisów już nie istnieją.
- **Odległość:** right −19, bottom −4 od napisu we wszystkich trzech i na każdej szerokości. Wcześniej pozycja była liczona od góry napisu, a w Read more od lewej, więc na mniejszych szerokościach odległości się różniły. Desktop: ok. 0,4 px niżej niż było, telefon: ok. 2 px bliżej napisu.
- **Explore Works** `Fbcd_RtFK`: strzałka `aQYxlQUAo` w komponencie `wci2F3QUS`, nowe zmienne Kolor napisu `OjxjzvJUw` i Krycie strzałki `T3BdNdeFr`. Wygląd i jaśnienie bez zmian.
- **Read more:** instancja `wci2F3QUS` = `GBFmPrYAV` w `rjtIbkVxZ` (początkowo biała także w spoczynku, tego samego dnia zmienione, patrz wpis „Read more: krycie jak Explore Works”). Stare `dFlKp6nsT` i `zVbjLx00C` ukryte, nie usunięte.
- **View selected works:** strzałka `ZVB3xz_sG` w Intro Subtext, nowy stan hover `uT3QZEeIO` dla wariantu 2, pole najechania `Z4uU6ZXyj` obejmuje strzałkę.
- Sprawdzone w Preview: 1200 px hover we wszystkich trzech, powrót w View selected works i Read more (w Explore Works nie uchwycony); 390 px tylko wygląd Read more. Tablet tylko na canvasie (Read more).
- Linki Read more i View selected works: patrz wpis „Linki Read more i View selected works”.

## 2026-12-28 - About: lead w „The Artist” wyżej na Desktop i Tablet (nieopublikowane)
- **Piotr:** „desktop i tablet, ten tekst trochę wyżej” (zrzut leadu „Sculptor and land artist…”).
- **Wykonanie:** „Tekst (sticky)” `ORiib6YUZ`: górny padding Desktop 40 → 16 px, Tablet 32 → 12 px (tekst 24 / 20 px wyżej względem góry zdjęcia). Żeby tekst po przyklejeniu stał w tym samym miejscu ekranu co dotąd (84 px od góry, pod nawigacją), sticky top podniesiony o tyle samo: 44 → 68 i 52 → 72 px. Phone bez zmian. Zdjęcie, odstęp od kreski (40 px) i znaczniki słów nietknięte.
- Nie sprawdzano w Preview, nie opublikowano.

## 2026-12-28 - Read more: krycie jak Explore Works (NIEOPUBLIKOWANE)
- **Prośba Piotra:** Read more na Home ma mieć to samo opacity w spoczynku i na hover co Explore Works w hero oraz ten sam styl tekstu.
- **Zmiana:** `GBFmPrYAV`: Kolor napisu Paper → **Line** `rgb(196,196,196)`, Krycie strzałki 1 → **0,74**. Na hover: napis biały, strzałka 1, 0,35 s. Dotyczy wszystkich szerokości. Explore Works bez zmian.
- Szarość napisu to kolor, a nie krycie warstwy (krycie warstw w obu = 1).
- **Styl tekstu** był już wspólny: „Sans Buttons” `hlV5_YYPM` (16 / 15 / 14 px).
- **View selected works** (bez zmian): ten sam styl, ale pełny kolor i strzałka 1 także w spoczynku, więc na hover rusza się tylko strzałka.
- Sprawdzone: wartości na Desktop / Tablet / Phone; Preview 1200 px spoczynek, hover i powrót. Tablet i telefon tylko na canvasie.

## 2026-12-28 - Linki Read more i View selected works na Home (NIEOPUBLIKOWANE)
- **Piotr:** „tak” na pytanie, czy podpiąć Read more do About, a View selected works do Work.
- Read more `GBFmPrYAV` → `/3.-about`, View selected works `FmsctfxQ7` → `/2.-work` (ten sam adres co Explore Works). Tablet i Phone dziedziczą linki. Otwierają się w tej samej karcie.
- Sprawdzone kliknięciem w Preview na 1200 px; Tablet i Phone tylko wartości linków.

## 2026-12-28 - About: zdjęcie Ewy na Phone na całą szerokość kolumny (nieopublikowane)
- **Piotr:** „Na mobile to zdjęcie na całą szerokość kolumny”.
- **Wykonanie:** ramka zdjęcia `pFjenpbkA` na Phone: szerokość 280 px → Fill (1fr), wysokość 358 px → Auto, bez sztywnej proporcji (jak na Desktop i Tablet; zdjęcie w środku ma wysokość z proporcji pliku). Przy 390 px: 358 × ok. 467 px (było 280 × 358). Desktop i Tablet bez zmian.
- Uwaga: breakpoint Phone na About sięga do 809 px, więc na szerokich telefonach / małych tabletach zdjęcie rośnie razem z kolumną (do ok. 777 px szerokości).
- Sprawdzone na zrzucie z canvasu (390 px): wiersze kategorii pod zdjęciem na miejscu. Bez Preview, nie opublikowano.

## 2026-12-28 - Home, Tablet: „Explore Works” równo z „& Sculpture” (NIEOPUBLIKOWANE)
- **Prośba Piotra:** lewa krawędź „Explore Works” na tablecie ma się zgadzać z „& Sculpture”, jak na desktopie. Było ok. 5,5 px za bardzo w lewo, bo nagłówek ma na Tablecie skalę 0,92, a przycisk nie.
- **Zmiana:** `subtext` `WBZmTzWqw`, tylko Tablet: lewy padding 239,04 → **250 px** (treść jest wyśrodkowana, więc przesunięcie to połowa różnicy). Zastępuje wartość dla Tabletu z wpisu 2026-12-12. Przesunięcie nagłówka nie zależy od szerokości okna, więc krawędzie zgadzają się na całym zakresie Tabletu.
- Zmieniając skalę lub tekst heading-02, przelicz ten padding. Desktop i Phone bez zmian.
- Sprawdzone: Preview 810 × 779. Na wysokim ekranie (canvas 810 × 1080) rzeźba nadal zasłania „&” i słowo „Explore” (znane od 2026-12-12, nieruszane).

## 2026-12-28 - About intro: trawa, odciągi i brzozy przy Kłosie zaczynają się na kresce ziemi (nieopublikowane)
- **Piotr:** trawa i dwa odciągi Kłosa mają zaczynać się od poziomu kreski ziemi; brzozy wokół Kłosa delikatnie w górę, też od linii ziemi; „Kłos na tablecie źle się spozycjonował”.
- **Maska Kłosa:** nowy plik `klos-about-na-kresce.svg` (asset `K95NfP1X4PNFXiV1YZsnPzf31L0.svg`) na `Z1Z0SGa7U` (Desktop i Tablet) i na oryginale `gnQDWFOka` na stronie „grafiki”. Źdźbła przesunięte w górę o ok. 4 px (podstawy na wysokości końca masztu), końce odciągów i źdźbeł ścięte płasko; lewa strona 0,5 px wyżej, prawa 0,5 px niżej, bo kreska w tym miejscu lekko opada w prawo. Poprzednia maska: `ndILaxLTPiai1NKhsFQWEdIMfA.svg`.
- **Brzozy w `cpFshhLvo`:** `bottom` +1 px (wysokie 0 → 1, małe 1 → 2), tak samo kopie na „grafiki” (17 / 18 → 18 / 19).
- **Pozycja Kłosa:** ramka miała ręcznie `left: 74`, `top: -159` zamiast przypięcia do prawej (zmiana z 28.12, nie z tego wątku) - na komputerze wyglądało to tak samo, na tablecie Kłos lądował przy prawej krawędzi. Przywrócone `right: 119.5`, bez `left` / `top`. `bottom` na Desktop −17 → −19 (jak Tablet), bo przy −17 maszt kończył się 2 px nad kreską.
- **Sprawdzone:** nową maskę i brzozy +1 px przymierzone w przeglądarce na opublikowanej stronie (tam układ z przypięciem do prawej) przy 810, 1000, 1200 i 1440 px w powiększeniu 4× - wszystko stoi na kresce; zrzuty canvasu Desktop i Tablet po zmianie. Kreska jest odręczna i jej kształt pod Kłosem zależy od szerokości okna, więc dopasowanie jest co do ok. 0,5 px. Bez Preview, nie opublikowano. Zrzut: `about-podglad/about-klos-podstawa-przed-po-2026-12-28.png`.

## 2026-12-29 - ED Official, Work, Locations: gradienty przy górnej i dolnej krawędzi ekranu
- Prośba Piotra: kafelki mają wyjeżdżać spod miękkiego paska w kolorze tła przy dole ekranu i chować się pod takim samym u góry.
- Nowa warstwa „edge fades” `kh5kHNXRM` w sekcji `sB2PiVwIF` (absolute 0/0/0/0, z-index 3, pointer-events none, aria-hidden), w niej dwa paski: „fade top” `eLr10pzEb` (sticky, góra 0) i „fade bottom” `Kja2ZdJLe` (sticky, dół 0). Wysokość 12vh, gradient rgb(240, 240, 240) z krycia 100 % do 0. Natywnie, bez kodu. Paski nie wychodzą poza sekcję.
- Górny pasek ma szerokość kolumny kafelków (Desktop 50 %, Tablet 66,67 %, przy prawej krawędzi), żeby na niskich ekranach nie rozjaśniał nagłówka. Tło ma ten sam kolor, więc różnicy nie widać. Dolny ma 100 %.
- Mobile large i small: górny pasek ukryty, bo tam kafelki już znikają w gradiencie pod nagłówkiem (`Jkcy1xkZL`). Dolny działa.
- Zmiana tła sekcji = zmiana koloru także w obu gradientach. **Cofnięcie:** usunąć `kh5kHNXRM`.
- **Tego samego dnia: wysokość obu pasków 12vh → 20vh** (Piotr: „daj 20”), na wszystkich breakpointach.
- Sprawdzone: screenshoty 4 breakpointów z Framera oraz próba przewijania: te same paski dołożone tymczasowo do kopii żywej strony otwartej w przeglądarce (1280 × 800, 1280 × 680, 1024 × 768, 820, 600, 390). Preview we Framerze nieobejrzany. Nieopublikowane.
## 2026-12-30 - Głowa za kursorem: Ewa (About) i Słoneczny Stwór (Work), szkic 🟡
- Prośba Piotra: „Pokaż jeszcze animację ruchu głowy Ewy podążającą za pozycją kursora” oraz to samo dla Słonecznego Stwora na Work. Tylko podgląd, we Framerze nic nie zmienione.
- Szkic: `tools/ewa-machanie/glowa-kursor.html` (+ `glowa.js` wspólny silnik, `stwor-data.js`, tła `tlo-*.jpg` = zrzuty intro z 30.12). Podgląd: https://claude.ai/artifact/EUaWbzFB3Pbo1ESm5Vwhbr, filmy: /mnt/project-files/ewa-dabrowska/glowa-kursor/.
- Zasada wspólna dla obu postaci: rysy twarzy przesuwają się mocniej niż obrys (obrót „na kuli”), lekkie przechylenie, sprężyny z opóźnieniem (głowa W 7, części spóźnione W 4,5, oczy W 16), szyja/górny tułów płynnie przechodzą w nieruchome ciało. Kursor poza oknem → powrót do pozycji wyjściowej; bez kursora (telefon, tablet) tylko mruganie / Stwór stoi.
- Ewa: ruszają się twarz, włosy, uszy, kolczyki (z opóźnieniem), kok (z opóźnieniem), szyja; jest też wariant „same oczy” (głowa stoi, ruszają się źrenice). Stwór: twarz najmocniej, grzywa (promienie, okrąg, obrys) z opóźnieniem, górna część tułowia i fal dochodzi do grzywy.
- Natywnie się nie da (Framer nie śledzi kursora w sposób ciągły ani nie wygina ścieżek). Na stronę: jeden wspólny komponent kodowy dla obu postaci (mieści się w zgodzie z 19.12 na animacje grafik intro About i Projects/Work). Mruganie na About jest już natywne (animowany SVG „Oczy (mruganie)” w komponencie), komponent musiałby je przejąć.
- Poprawki Piotra 30.12: (1) „linie oczu, nosa i ust też powinny się trochę zmieniać… tak jakby w perspektywie” - rysy obu postaci rzutowane na kulę (dalsze oko się zwęża, nos wygina, czubek nosa wysunięty). (2) U Stwora okręgi grzywy i falowany obrys nie mogą jechać osobno - cała głowa to jedno pole odkształceń (bliżej środka przesuwa się mocniej, po stronie obrotu ściska, po drugiej rozciąga, brzeg grzywy lekko się spóźnia). (3) Nowy wariant: Stwór otwiera oczy, gdy kursor jest na stronie (czasem mrugnie), i zamyka je, gdy kursor wyjdzie; przełącznik w podglądzie.
- **Na stronie (Piotr 30.12, 02:21: „Umieść na razie stwora podążającego za kursorem na stronie z zamkniętymi oczami”):** ED Official, Work, intro: komponent kodowy `Intro/SlonecznyStworKursor.tsx` (instancja `QnIgMiySr` „Słoneczny Stwór (za kursorem)” w ramce `WheF2hMkF`, obok wektora). Oryginalny wektor `FsIqu9jCc` ukryty na wszystkich breakpointach (zapas, nie usunięty). Rozmiary jak wektor: Desktop/Tablet 230 x 356,64 (Tablet 356,5), Mobile 159,01 x 246,56; grubości linii w kontrolkach (Desktop 1,53 / promienie 1,79; Mobile 1,82 / 1,66, bo komponent skaluje rysunek). Kolor = token „Grafiki liniowe”. Bez myszy, z „ogranicz ruch” i na canvasie stoi nieruchomo. Nieopublikowane (plan bez branchy, zmiana od razu w głównej wersji). Kopia kodu: `tools/ewa-machanie/framer-SlonecznyStworKursor.tsx`. Cofnięcie: usunąć instancję i włączyć widoczność wektora.
- Poprawka Piotra 30.12, 02:23 (szkic Ewy): oczy i nos były w niektórych pozycjach zniekształcone, nos tylko się przesuwał, najgorzej prawe oko. Teraz oko, brew i nos to sztywne elementy z punktem zaczepienia na kuli, a kształt zmienia się tylko o lokalne skrócenie (`ewaAffine`, łagodzone `featureSoft` 0,55), więc oko nie wykrzywia się w środku. Nos: grzbiet na twarzy, czubek wysunięty (`EWA_NOSE`), więc przy obrocie linia nosa się wygina i obraca. Siatka 9 pozycji: /mnt/project-files/ewa-dabrowska/glowa-kursor/ewa-pozycje-glowy.png.
- Piotr 30.12, 02:33, przysłał 9 rysunków wzorcowych („po odwróceniu w każdym z tych kierunków głowa ma wyglądać raczej tak”): /mnt/project-files/ewa-dabrowska/glowa-kursor/ewa-pozycje-wzor-piotra.png. Ruch Ewy przebudowany (`EWA_POSE` w glowa.js): rysy przesuwają się mocno w stronę obrotu (5,2 / 3,4), owal twarzy mniej (1,8 / 1,2), włosy najmniej; nos w prawo „>” (haczyk odwraca się w lewo), w lewo skośny z haczykiem w prawo, w górę krótki łuk (spód nosa) i linia pod brodą, w dół dłuższy i opadające powieki (tylko na wprost, na skosach oczy otwarte). Zasada na przyszłość: Piotr woli wyraźny, „rysunkowy” obrót głowy niż delikatną perspektywę.
- **Ewa na stronie (Piotr 30.12, „tak” na pytanie „Czy wstawić na About ruch głowy Ewy według Twoich 9 rysunków?”):** ED Official, About, intro: komponent kodowy `Intro/EwaGlowaKursor.tsx` (instancja `XNdxuI6GA` „Ewa - głowa (za kursorem)” w komponencie „About - grafika (Ewa i drzewa)” `s6HLGVkdg`). Dodana w wariancie „Obecny” `jhdhrSHOT` jako ukryta, widoczna tylko w Variant 10 (`VxbW3NPY5XNdxuI6GA`, left 7, bottom -1, 156,5 x 316 = dokładnie warstwa „Ewa”). Rysuje tylko ruchome części głowy (owal, włosy, uszy, kolczyki, kok z wypełnieniem, brwi, oczy z powiekami, nos, usta, szyja, linia pod brodą); w Variant 10 ukryte odpowiadające im kreski wektora „Ewa” i animowany SVG „Oczy (mruganie)” `tRXgxf0vr` (komponent sam mruga w tym samym rytmie). Kolor = token „Grafiki liniowe”, wypełnienia = token białego. Bez myszy (telefon, tablet): tylko mruganie; „ogranicz ruch” i canvas: nieruchomo. W spoczynku identyczna z oryginałem (sprawdzone na zrzutach 3 breakpointów). Nieopublikowane (plan bez branchy, zmiana od razu w głównej wersji). Kopia kodu: `tools/ewa-machanie/framer-EwaGlowaKursor.tsx`. Cofnięcie: w Variant 10 ukryć `XNdxuI6GA` i włączyć widoczność ukrytych kresek oraz `tRXgxf0vr`.
- **Nos dokładnie jak na rysunkach (Piotr 30.12, 10:12: „Odwzoruj dokładnie wygląd nosa w tych wszystkich pozycjach … nie robił dziwnych obrotów, tylko naturalnie zmieniał kształt”):** kształt nosa zmierzony z 9 rysunków Piotra (szkielet kreski, względem brwi, poziomo względem oczu) i zapisany jako 9 kluczy po 14 punktów (`EWA_NOSE_KEYS` w glowa.js, `NOSE_KEYS` w komponencie). Środek = oryginalny nos. Między kluczami punkty mieszają się liniowo (morfing, nic się nie obraca); patrząc w górę dochodzi drugie ramię „^” i pionowy grzbiet od brwi. Nos jedzie razem z brwiami. Przy połowie zwrotu w bok stopka nosa na chwilę się skraca (przechodzi z prawej na lewą stronę). Zmienione w szkicu i w komponencie na About (nieopublikowane).
- **Poprawka nosa (Piotr 30.12, 10:22, prawy górny róg na nagraniu nie wyglądał jak na rysunku):** w połowie zwrotu nos był mieszanką kształtów (wyglądał jak prosta kreska). Teraz kształt z rysunku jest osiągany już przy ok. 60% zwrotu (przejście tylko blisko pozycji na wprost), róg nosa mniej wygładzony, a nosy w bocznych pozycjach większe o 10% (na rysunkach Piotra oczy w zwrocie są bliżej siebie, więc nos względem oczu jest większy). Szkic i komponent na About (nieopublikowane).
- **Sposób przejścia nosa (Piotr 30.12, 10:38, „Lepsza była poprzednia wersja”):** porównane 3 wersje (film ewa-nos-3-wersje.mp4): 1 obecna (róg nosa się przesuwa, stopka skraca się i odrasta), 2 przelewanie (punkty równo po długości), 3 przenikanie (stary rysunek znika, nowy się pojawia). Zostaje 1. Tryby 2 i 3 są tylko w szkicu (`window.__noseMode('A'|'B')`), komponent na About bez zmian.
- **Piotr 30.12, 11:23-11:24:** nos w pozycjach góra-lewo i góra-prawo zmieniony na kształt z jego dwóch zrzutów (mniej spiczasty, zaokrąglony; odczytany z obrazka względem brwi). Linia pod brodą przy głowie zwróconej w górę usunięta. Szkic i komponent na About (nieopublikowane).
- **Publikacja (Piotr 30.12, 11:30: „opublikuj to na stronie”):** ED Official opublikowane o 11:31 (wersja 329c7e22a, https://heavy-professionals-102233.framer.app). Publikacja objęła wszystkie czekające zmiany (10 pozycji: Navi-Footer, Home, /about, /work, /work/:slug, grafika About, Kłos, Nav link, navi-top, element CMS pelzacze). Bez błędów. Sprawdzone na żywo: Ewa na /about obraca głowę za kursorem. Poprzednia wersja do przywrócenia: 410ebfa81.
- **Piotr 30.12, 12:21:** nos przy głowie prosto w górę jak na jego grafice („<” z krótką stopką w prawo, od wysokości oczu) zamiast „^” z grzbietem. Pozostałe pozycje bez zmian. Szkic i komponent na About; NIEOPUBLIKOWANE (zgoda z 11:30 dotyczyła poprzedniej wersji).
- **Stwór na Work, obrót w prawo słabszy (Piotr 30.12, 12:43, rozmowa: przy „Contact” i świnkach głowa szła za bardzo w prawo):** w `Intro/SlonecznyStworKursor.tsx` stała `RIGHT = 0.72`, mnożona przez obrót, gdy kursor jest po prawej. Przy „Contact” obrót spada z ok. 96% do ok. 70% maksimum, przy świnkach z ok. 90% do ok. 65%. W lewo i tempo bez zmian. Nieopublikowane.
- **About, intro: drzewa i trawa na kresce podłogi (Piotr 30.12, ok. 13:40, rozmowa):** w komponencie „About - grafika (Ewa i drzewa)” `s6HLGVkdg`, tylko w Variant 10 (`VxbW3NPY5…`), dół warstw obniżony: Brzoza `uhFr6uOMA` 0 → -2,5 px, Brzoza 2 `t8KVNsa8A` 1 → -1,5, Brzoza 3 `F3vEgu3Au` 0 → -2,5, Krzew `eupXNC2iK` 1 → -1,5, Trawa `R50udZi92` 1,5 → -2. Ewa `cjO5Z2q8J` i głowa `XNdxuI6GA` bez zmian (left 7, bottom -1). Na Desktop i Tablet stykają się teraz z kreską; na Phone (Piotr: tam już było dobrze) trawa wchodzi ok. 1-2 px w kreskę, na zrzucie niewidoczne (warianty są wspólne dla breakpointów, osobnego ustawienia dla telefonu nie ma).
  - Środkowe małe drzewko (Brzoza 2): krótsze o 16 px od góry (ścieżki pnia `LzLO7V2k6`, `XUVSootBS` zaczynają się na y 17,44), najwyższa kreska kory `Gix77q8eq` ukryta, gałązki z lewej (`aZaeuMHfL`, `sAJhvTldQ`) 8 px niżej.
  - Drzewo pierwsze od prawej (Brzoza 3): krótsze o 16 px od góry (`ZLbaFDDys`, `rAwB6g_oY` od y 66,5), kreski kory nad nowym czubkiem ukryte (`ZfTgKu6Za`, `SpnTS7AS9`, `zaj_xr8LD`), gałązki z prawej (`BbvnUXmDE`, `AW14IH_Wx`) 12 px niżej. Nieopublikowane.
  - Lewe drzewo za Ewą (Brzoza `uhFr6uOMA`, Variant 10) 8 px w lewo: left 15 → 7 px (Piotr 30.12, 13:50). Kawałek pnia widoczny pod ręką Ewy to ten sam pień (nie osobna warstwa), więc przesunął się razem z drzewem i teraz chowa się za rękawem. Ewa i głowa bez zmian. Nieopublikowane.

## 2026-12-30 - Górny pasek: bez stałego podkreślenia linku bieżącej strony

- Piotr: nie robimy stałego podkreślenia linku bieżącej strony (np. Work na /work). Kreska tylko na hover.
- Instancje Work `KrWWx0PoC` i About `UijgVUvAT` w navi-top `kXt1_NbzS` mają teraz zawsze wariant Zwykły `n4Ke_B5xJ` (wcześniej wariant zależał od zmiennych `mA6kZD9vq` / `ItyQbQ2SQ`: prawda = Podkreślony). Zmienne i wariant Podkreślony `n2Rw9aHSJ` zostały w projekcie, nieużywane (do ewentualnego usunięcia przy porządkach).
- Sprawdzone w Preview (1200 i 390, /work, /about, strona pracy): brak kreski w spoczynku, hover działa jak wcześniej. Nieopublikowane.

## 2026-12-30 - Pasek nawigacji przy 3 linkach: przegląd i warianty (do decyzji Piotra)
- **Prośba Piotra:** przy trzech linkach trudno uzasadnić wysuwane menu na komputerze i tablecie; na telefonie linki się nie mieszczą (na 320 px „Contact” wychodzi poza ekran). Przegląd stron z małą liczbą linków z wcześniejszych list inspiracji, nowe przykłady (portfolio, agencje, artyści) i ok. 8 wariantów paska, najważniejszy telefon. Rozważał też pływające menu na dole, ale ma wątpliwości (charakter, zasłanianie treści).
- **Wynik:** strona przeglądu https://claude.ai/artifact/FdKSkhkejBX7trRspd8nZ5 (16 stron z list ze zrzutami 1200 / 810 / 390 i otwartym menu, 3 nowe bez zrzutów, pełna lista inspiracji, 9 wariantów dla Ewy na 1200 / 810 / 390 / 320).
- **Wnioski:** przy 2-4 linkach strony zostawiają je odsłonięte na komputerze; na telefonie najczęściej „Menu” + pełny ekran, rzadziej drugi rząd linków (Formafantasma). Pływającego paska na dole nie ma żadna strona z list.
- **Rekomendacja Claude:** komputer i tablet bez zmian; telefon: wariant 2 (linki w drugim rzędzie pod logo). Alternatywy w jednym rzędzie: wariant 1 (mniejsze logo i linki 14 px) lub 6 (na telefonie tylko Work i About). Wariant 3 („Menu” + ekran) wymagałby gotowego komponentu kodowego do blokady przewijania (Klika M2 6.09). Decyzja Piotra: _czeka_. Nic we Framerze nie zmieniano.

## 2026-12-30 - Próbny pasek na telefonie (wariant 2) na osobnej stronie

- Piotr: na razie nie na prawdziwą stronę, tylko próbna wersja do podglądu.
- ED Official, strona „Robocza - pasek telefon (próba)”, adres `/robocza-pasek-telefon` (kopia Work, id COw38zaPa), bez linku w menu, nieopublikowana.
- Strona używa kopii szablonu: „Navi-Footer (próba paska telefon)” (Jsc7TjAjk). W breakpoincie Phone S kopii stary top-bar ukryty, widoczna instancja coz5n6pyt nowego komponentu.
- Komponent „navi-top telefon (próba)” (UmvXYLdqL): wariant „Pełny” (qRDhNlFwH, 96 px, logo na środku u góry, pod nim Work / About / Contact na środku, odstęp 40 px) i „Kompaktowy” (lw1m0JLGZ, 52 px, logo znika, linki podjeżdżają do góry). Przejście 0,7 s, ease (0.645, 0.045, 0.355, 1), jak Formafantasma.
- Ruch natywnie, bez kodu: Scroll Variant „scroll direction” (przewijanie w dół → Kompaktowy, w górę → powrót).
- Oryginalny navi-top, szablon Navi-Footer i prawdziwe strony bez zmian. Komputer i tablet na stronie próbnej mają stary pasek.
- Do sprawdzenia w Preview na telefonie. Gdy Piotr zdecyduje, przenieść na prawdziwy szablon albo usunąć stronę, szablon i komponent próbny.

## 2026-12-30 - Odstęp między linkami w pasku: 44 px na komputerze i tablecie

- Piotr: „daj 44” na desktopie, potem „też daj” na tablecie. „Links gap” na instancji top-bar w szablonie Navi-Footer: Desktop, Tablet i Tablet landscape 36 → 44 px. Phone S bez zmian (24 px).
- To samo w próbnym szablonie „Navi-Footer (próba paska telefon)”. Nieopublikowane.

## 2026-12-30 - Kropki przed linkami w pasku na tablecie i telefonie

- Piotr: na tablecie i mobile po lewej każdego linku mała czarna kropka. Na komputerze bez kropek.
- Komponent Nav link (NPrBuaq0c): nowa zmienna „Kropka” (boolean, domyślnie wył.) i warstwa „kropka (tablet i telefon)”, 4 × 4 px, koło, położona absolutnie 10 px na lewo od tekstu (nie dodaje szerokości). Kolor = kolor tekstu linku, więc nad ciemnymi sekcjami kropka robi się jasna razem z linkiem (założenie Claude, do potwierdzenia przez Piotra).
- navi-top (kXt1_NbzS): zmienna „Kropki przy linkach” podpięta pod 3 linki. W szablonie Navi-Footer: Desktop wył., Tablet, Tablet landscape i Phone S wł. To samo w szablonie próbnym (na jego telefonie jest próbny pasek bez kropek).
- Szerokość: przy 390 px między logo a kropką przed Work ok. 38 px, przy 375 px ok. 23 px. Przy 320 px pasek dalej się nie mieści (znany problem z 28.12), kropka nic tu nie zmienia w układzie.

- Poprawka (Piotr 30.12, 19:04): „nie na tablet i mobile, ale na desktop i tablet”. Kropki: Desktop, Tablet i Tablet landscape wł., Phone S wył. (oba szablony). Uwaga o szerokości przy 320-390 px nieaktualna, bo na telefonie kropek nie ma.
- Poprawka (Piotr 30.12, 19:05): odstęp kropka-napis 8 px (kropka left -12 px, we wszystkich wariantach Nav link). Warstwa nazywa się teraz „kropka (komputer i tablet)”.
- Poprawka (Piotr 30.12, 19:05): kropki mają krycie 60% (we wszystkich stanach linku), napisy bez zmian.
- Zmiana (Piotr 30.12, 19:07): zamiast kropek ręcznie rysowany ukośnik jak między Grid / List (komputer i tablet). Warstwa „ukośnik (komputer i tablet)” w Nav link: 6 × 14 px, 8 px przed napisem, ramka z maską SVG (lekko wygięta kreska, zaokrąglone końce), kolor = kolor tekstu linku, krycie 100% jak ukośnik Grid / List. Zmienne dalej nazywają się „Kropka” (Nav link) i „Kropki przy linkach” (navi-top).
- Poprawka (Piotr 30.12, 19:08): odstęp ukośnik-napis 6 px (left -12 px). Ukośnik Grid / List bez zmian.
- Poprawka (Piotr 30.12, 19:09): ukośniki w pasku mają krycie 60% (wartość przyjęta jak przy kropkach, Piotr nie podał liczby).
- Porządek nazw (30.12): zmienne nazywają się teraz „Ukośnik” (Nav link, e0_zALcOs) i „Ukośniki przy linkach” (navi-top, fD3o4J8Mn), domyślnie wył.; włączone w szablonie Navi-Footer na Desktop i obu tabletach, dlatego na stronie komponentu ukośników nie widać.

## 2026-12-30 - Usunięte nieużywane warianty navi-top

- Piotr: „Usuń wszystkie nieużywane, stare warianty paska nawigacyjnego.”
- Sprawdzone w całym projekcie (instancje, breakpointy, Scroll Variant, zmienne szablonów, ustawienia stron, strona Podgląd): nieużywane były „Navi black - logo odręczne” (WyPiokuKx) i „Navi footer” (dXwdV8c94). Oba usunięte.
- Zostały: Navi white, Navi black, Navi grey (Locations), wszystkie używane przez szablon Navi-Footer przy scrollu.
- Odręczne logo z usuniętego wariantu zapisane: `assets/logo/logo-odreczne-navi-wariant-usuniety-2026-12-30.svg` (temat odręcznego logo dalej otwarty).
- Inne komponenty paska: tylko „navi-top telefon (próba)” (czeka na decyzję, nie ruszany) i „Nav link”.
- Zmiana (Piotr 30.12, 19:12): ukośnik w Nav link jest zwykłym elementem stacka (relative), nie absolute. Wariant linku: [ukośnik 6 × 14] + [„napis” = Label + podkreślenie], gap 6 px; podkreślenie zostaje tylko pod napisem. „Links gap” na Desktop i obu tabletach 44 → 32 px (oba szablony), żeby wygląd się nie zmienił (zrzut przed i po identyczny). Telefon: ukośnik ukryty, bez pustego miejsca, odstęp 24 px.
- Zmiana (Piotr 30.12, 19:13): podkreślenie zaczyna się od górnego końca ukośnika (7 px przed napisem). W Nav link są teraz dwa tory podkreślenia: „z ukośnikiem” na poziomie wariantu (left 5 px, widoczny, gdy Ukośnik wł.) i „bez ukośnika” w ramce napisu (left 0, widoczny, gdy Ukośnik wył., czyli na telefonie). Oba z tą samą animacją we wszystkich wariantach.
- Poprawka (Piotr 30.12, 19:15): podkreślenie zaczyna się 5 px przed napisem (tor „z ukośnikiem” left 7 px).
- Poprawka (Piotr 30.12, 19:15): „Links gap” 40 px na Desktop i obu tabletach (oba szablony), telefon 24 px. Przy okazji: kreska podkreślenia w stanach ukrytych odsunięta o 96 px zamiast 64 px (przy Contact wystawał 1 px po wydłużeniu toru).
- Poprawka (Piotr 30.12, 19:16): ukośnik ma krycie 50%, a po najechaniu (wariant Hover) 100%; płynnie razem z rysowaniem podkreślenia, po zjechaniu wraca do 50%. Link aktywnej strony (Podkreślony) nie ma hovera, zostaje 50%.
- Poprawka (Piotr 30.12, 19:27): ukośnik zostaje na 50% także po najechaniu (bez 100% na hover).

## 2026-12-30 - Menu na telefonie: plus / minus i wysuwany pasek z linkami

- Piotr: na telefonie zamiast linków ręcznie rysowany plus; po kliknięciu minus i z góry wysuwa się pasek z linkami Home, Work, About, Contact, przedzielonymi rysowanymi kreskami; tło paska i menu białe. Wzór działania (nie wyglądu): Annie Downing Interiors (zrzut Piotra).
- Odpowiedzi Piotra (19:29): 1. menu tylko na wysokość linków, pod nim widać stronę; 2. strona pod otwartym menu może się przewijać (bez blokady); 3. Contact przewija do stopki i zamyka menu; 4. logo po lewej, plus po prawej.
- Zasady z kursu: menu jako warianty komponentu (M3 6.03, M2 6.07), ikona jako osobny komponent z 2 wariantami, tło jako osobna warstwa „background” z opacity (M3 6.03), z-index z lukami (linki 6, góra/ikona 8), blokady przewijania brak natywnie (M2 6.09).
- Zbudowane (ED Official, nieopublikowane):
  - Komponent „ikona plus-minus (rysowana)” (QhCkBhsaZ): warianty Plus (dELlBA_1S) i Minus (RuupiYk0c); dwie kreski z maską SVG, kolor ze zmiennej „Kolor”; w Minus pionowa kreska obraca się do poziomu i znika (0,5 s).
  - Komponent „menu telefonu” (zhZCbbdVq): warianty Zamknięte (z77y0FS7R) i Otwarte (LX6DbSTkl). Warstwy: background (biały, 0 → 100%), góra (logo + przycisk menu z ikoną), linki (wysokość 0 → auto, Home / Work / About / Contact, Serif XL, kreski SVG). Zmienne: „Kolor ikony” (logo i plus w stanie zamkniętym), „Contact link”. Kliknięcie linku też zamyka menu.
  - navi-top: zmienna „Menu telefonu” (EcFvwC9hi). Gdy wł.: zwykłe logo i linki ukryte, widoczne menu telefonu (absolute, na górze, z-index 10). Kolor ikony: Navi white = Bar color, Navi black / grey = ciemny. Overflow wariantów navi-top i ramki navi zmieniony na visible, żeby otwarte menu nie było ucięte.
  - Szablon Navi-Footer: „Menu telefonu” wł. tylko na Phone S. Szablon próbny: wył. (tam na telefonie jest próbny pasek).
- Do sprawdzenia w Preview na telefonie: czy menu zostaje otwarte przy przewijaniu, gdy pasek zmienia kolor na granicy sekcji (stan menu jest w osobnym komponencie, więc powinien zostać, ale niesprawdzone), oraz jak zachowuje się kod `withNaviReveal` (chowanie paska przy przewijaniu w dół).

## 2026-12-30 - Menu na telefonie: tempo i sposób wysuwania jak na nagraniu Piotra

Piotr przysłał nagranie menu wzorcowej strony (Annie Downing Interiors) i chce takiej samej prędkości i sposobu animacji.
- Pomiar z klatek nagrania (znaczniki czasu, 2 próby): wysuwanie ok. 0,30 s, szybki start i łagodne hamowanie; wsuwanie ok. 0,19 s, szybciej, przyspiesza do końca. Cały pasek z linkami zjeżdża z góry jak jedna płachta (linki jadą razem z tłem, dolny link widać pierwszy).
- We Framerze (ED Official, komponent „menu telefonu” zhZCbbdVq, nieopublikowane): przejście do Otwarte (LX6DbSTkl) tween 0,35 s ease [0.33,1,0.68,1]; do Zamknięte (z77y0FS7R) tween 0,2 s ease [0.4,0,0.9,1]. Ramka „linki” (Zg0L9qdXM) ma białe tło i rozkład „end”, więc treść jest przyklejona do dolnej krawędzi i zjeżdża razem z nią. Tło (ednvte8S0) tylko pod górnym rzędem, 60 px. Ikona plus/minus ma te same czasy.
- Nie da się 1:1: ikona na wzorcu to inna, animowana grafika; zostaje nasz rysowany plus/minus.

## 2026-12-30 - Naprawa: pasek nad stopką wysuwał się biały zamiast czarnego

- Zgłoszenie Piotra: na stopce pasek nawigacji wysuwa się biały, a nie czarny.
- Przyczyna (mój błąd z tego samego dnia): przy usuwaniu „nieużywanych” wariantów navi-top usunąłem „Navi footer” (dXwdV8c94). Był używany, tylko nie na canvasie: ustawia go override `withNaviReveal` (Overrides/FooterReveal.tsx, stała NAVI_ON_FOOTER), gdy stopka jest odsłonięta. Bez niego komponent brał wariant główny Navi white (białe logo i linki).
- Naprawa: odtworzony wariant „Navi footer” jako kopia Navi black (ciemne logo i linki, bez tła), kreska Navi-line ELZCLCOFm z kryciem 0,2 jak dawniej. Nowe ID `ruXG2MEsM` (starego nie da się przywrócić). W override zmieniona tylko ta jedna stała na nowe ID, logika bez zmian.
- Lekcja: przed usunięciem wariantu sprawdzić też pliki kodu (overrides) pod kątem jego ID.
- Do sprawdzenia w Preview na wszystkich szerokościach.
